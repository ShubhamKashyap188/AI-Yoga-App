"""AI Yoga Coach API routes."""
import logging
from fastapi import APIRouter, HTTPException, status, WebSocket, WebSocketDisconnect, Depends
from app.ai.yoga_agent import YogaAIAgent
from pydantic import BaseModel
from app.api.dependencies import get_current_user_id

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/ai", tags=["AI Yoga Coach"])


class ChatMessage(BaseModel):
    """Chat message model."""
    message: str
    context: dict = {}


class AIResponse(BaseModel):
    """AI response model."""
    response: str
    follow_up_suggestions: list = []


yoga_agent = YogaAIAgent()


@router.post("/chat", response_model=AIResponse)
async def chat_with_yoga_coach(
    chat_msg: ChatMessage,
    current_user_id: str = Depends(get_current_user_id),
):
    """Chat with the AI Yoga Coach."""
    try:
        # Get response from AI agent
        response = await yoga_agent.chat(
            user_message=chat_msg.message,
            context=chat_msg.context,
        )

        # Generate follow-up suggestions
        follow_ups = [
            "Can you modify this for beginners?",
            "What are other poses with similar benefits?",
            "How long should I practice this?",
        ]

        return AIResponse(
            response=response,
            follow_up_suggestions=follow_ups,
        )

    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process your message",
        )


@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket endpoint for real-time chat."""
    await websocket.accept()
    try:
        while True:
            # Receive message
            data = await websocket.receive_json()
            user_message = data.get("message", "")
            context = data.get("context", {})

            if not user_message:
                await websocket.send_json({"error": "Message is required"})
                continue

            # Get response
            response = await yoga_agent.chat(
                user_message=user_message,
                context=context,
            )

            # Send response
            await websocket.send_json({
                "response": response,
                "timestamp": str(__import__("datetime").datetime.utcnow()),
            })

    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        try:
            await websocket.send_json({"error": "Internal server error"})
        except:
            pass


@router.get("/health")
async def health_check():
    """Health check for AI service."""
    return {
        "status": "healthy",
        "service": "AI Yoga Coach API",
        "version": "1.0.0",
    }
