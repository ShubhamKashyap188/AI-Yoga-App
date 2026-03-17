"""Yoga API routes."""
import logging
from typing import List
from fastapi import APIRouter, HTTPException, status, Query
from app.schemas.yoga_schema import (
    YogaPose,
    PoseCreate,
    YogaProgram,
    ProgramCreate,
    AIYogaPlanRequest,
    AIYogaPlan,
)
from app.services.yoga_service import YogaService
from app.ai.yoga_agent import YogaAIAgent
from app.ai.rag_pipeline import YogaRAGPipeline

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/yoga", tags=["Yoga"])
yoga_service = YogaService()


# ========== Yoga Poses ==========

@router.get("/poses", response_model=List[YogaPose])
async def get_all_poses(
    difficulty: str = Query(None, description="Filter by difficulty level"),
    limit: int = Query(100, ge=1, le=500),
):
    """Get all yoga poses with optional filtering."""
    try:
        poses = await yoga_service.get_all_poses(difficulty=difficulty, limit=limit)
        return poses
    except Exception as e:
        logger.error(f"Error getting poses: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get poses",
        )


@router.get("/poses/search")
async def search_poses(q: str = Query(..., min_length=2), limit: int = 10):
    """Search for yoga poses."""
    try:
        results = await yoga_service.search_poses(q, limit=limit)
        return {"results": results, "count": len(results)}
    except Exception as e:
        logger.error(f"Error searching poses: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to search poses",
        )


@router.get("/poses/{pose_id}", response_model=YogaPose)
async def get_pose(pose_id: str):
    """Get a specific yoga pose."""
    try:
        pose = await yoga_service.get_pose(pose_id)
        if not pose:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pose not found",
            )
        return pose
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting pose: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get pose",
        )


@router.post("/poses", response_model=dict)
async def create_pose(pose_data: PoseCreate):
    """Create a new yoga pose (admin only)."""
    try:
        pose_id = await yoga_service.create_pose(pose_data)
        return {"id": pose_id, "message": "Pose created successfully"}
    except Exception as e:
        logger.error(f"Error creating pose: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create pose",
        )


# ========== Yoga Programs ==========

@router.get("/programs", response_model=List[YogaProgram])
async def get_programs(
    category: str = Query(None),
    limit: int = Query(20, ge=1, le=100),
):
    """Get yoga programs."""
    try:
        programs = await yoga_service.get_all_programs(category=category, limit=limit)
        return programs
    except Exception as e:
        logger.error(f"Error getting programs: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get programs",
        )


@router.get("/programs/{program_id}", response_model=YogaProgram)
async def get_program(program_id: str):
    """Get a specific yoga program."""
    try:
        program = await yoga_service.get_program(program_id)
        if not program:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Program not found",
            )
        return program
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting program: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get program",
        )


@router.post("/programs", response_model=dict)
async def create_program(program_data: ProgramCreate):
    """Create a new yoga program (admin only)."""
    try:
        program_id = await yoga_service.create_program(program_data)
        return {"id": program_id, "message": "Program created successfully"}
    except Exception as e:
        logger.error(f"Error creating program: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create program",
        )


# ========== AI Yoga Plans ==========

@router.post("/generate-plan", response_model=AIYogaPlan)
async def generate_yoga_plan(plan_request: AIYogaPlanRequest):
    """Generate a personalized yoga plan using AI."""
    try:
        agent = YogaAIAgent()
        plan = await agent.generate_yoga_plan(
            age=plan_request.age,
            fitness_goal=plan_request.fitness_goal,
            experience_level=plan_request.experience_level,
            injuries=plan_request.injuries,
            duration_weeks=plan_request.duration_weeks,
            sessions_per_week=plan_request.sessions_per_week,
        )
        
        return AIYogaPlan(
            goal=plan["goal"],
            experience_level=plan["experience_level"],
            duration_weeks=plan["duration_weeks"],
            sessions_per_week=plan["sessions_per_week"],
            weekly_schedule=[{"plan": plan["plan"]}],
            safety_tips=plan.get("safety_tips", []),
            progress_tips=[],
            modifications=plan.get("modifications", []),
            estimated_results="",
        )

    except Exception as e:
        logger.error(f"Error generating yoga plan: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate yoga plan",
        )


# ========== RAG Knowledge Base ==========

@router.get("/knowledge/search")
async def search_knowledge_base(
    q: str = Query(..., min_length=2),
    top_k: int = Query(5, ge=1, le=20),
):
    """Search yoga knowledge base."""
    try:
        rag_pipeline = YogaRAGPipeline()
        results = await rag_pipeline.search_knowledge_base(q, top_k=top_k)
        return {"results": results, "count": len(results)}
    except Exception as e:
        logger.error(f"Error searching knowledge base: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to search knowledge base",
        )


@router.get("/knowledge/poses-for-goal")
async def get_poses_for_goal(
    goal: str = Query(..., min_length=2),
    difficulty: str = Query(None),
    limit: int = 10,
):
    """Find yoga poses for a specific goal."""
    try:
        rag_pipeline = YogaRAGPipeline()
        results = await rag_pipeline.find_poses_for_goal(
            goal=goal,
            difficulty_level=difficulty,
            limit=limit,
        )
        return {"results": results, "count": len(results)}
    except Exception as e:
        logger.error(f"Error finding poses: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to find poses",
        )
