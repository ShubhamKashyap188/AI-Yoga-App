"""Seed sample yoga data for local development/demo environments."""

import asyncio
from datetime import datetime

from app.database.mongo import connect_to_mongo, close_mongo_connection, get_database


POSES = [
    {
        "name": "Surya Namaskar",
        "sanskrit_name": "Surya Namaskara",
        "description": "A dynamic sequence to warm up the full body and improve circulation.",
        "difficulty_level": "beginner",
        "benefits": ["Improves flexibility", "Boosts energy", "Enhances focus"],
        "precautions": ["Move slowly if you have wrist pain"],
        "duration_seconds": 300,
        "instructions": [
            {"step": 1, "description": "Start in prayer pose and inhale deeply."},
            {"step": 2, "description": "Raise arms overhead and fold forward."},
            {"step": 3, "description": "Step back and transition through plank to cobra."},
        ],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
    {
        "name": "Bhujangasana",
        "sanskrit_name": "Cobra Pose",
        "description": "Backbend posture that opens the chest and strengthens the spine.",
        "difficulty_level": "beginner",
        "benefits": ["Strengthens back", "Opens chest", "Improves posture"],
        "precautions": ["Avoid deep bend with severe lower back injury"],
        "duration_seconds": 60,
        "instructions": [
            {"step": 1, "description": "Lie on your stomach, palms under shoulders."},
            {"step": 2, "description": "Press into palms and lift chest gently."},
            {"step": 3, "description": "Keep shoulders relaxed and breathe."},
        ],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
    {
        "name": "Balasana",
        "sanskrit_name": "Child's Pose",
        "description": "A restorative pose that relaxes the spine and calms the nervous system.",
        "difficulty_level": "beginner",
        "benefits": ["Relieves stress", "Calms mind", "Stretches hips"],
        "precautions": ["Use support under knees if needed"],
        "duration_seconds": 90,
        "instructions": [
            {"step": 1, "description": "Kneel and sit back on your heels."},
            {"step": 2, "description": "Fold forward with arms extended."},
            {"step": 3, "description": "Relax and breathe steadily."},
        ],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
    {
        "name": "Vrikshasana",
        "sanskrit_name": "Tree Pose",
        "description": "A standing balance pose to improve concentration and stability.",
        "difficulty_level": "intermediate",
        "benefits": ["Builds balance", "Strengthens legs", "Improves focus"],
        "precautions": ["Use wall support if balance is challenging"],
        "duration_seconds": 60,
        "instructions": [
            {"step": 1, "description": "Stand tall and shift weight to one leg."},
            {"step": 2, "description": "Place opposite foot on inner calf or thigh."},
            {"step": 3, "description": "Bring palms together at chest and hold."},
        ],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
]


INSTRUCTORS = [
    {
        "name": "Aarav Sharma",
        "email": "aarav@yogaflow.com",
        "bio": "Certified Vinyasa and mobility coach with 8 years of experience.",
        "specializations": ["vinyasa", "strength", "beginner"],
        "experience_years": 8,
        "hourly_rate": 30,
        "rating": 4.9,
        "total_sessions": 320,
        "created_at": datetime.utcnow(),
    },
    {
        "name": "Meera Iyer",
        "email": "meera@yogaflow.com",
        "bio": "Meditation and restorative yoga expert focused on stress management.",
        "specializations": ["meditation", "restorative", "stress_relief"],
        "experience_years": 10,
        "hourly_rate": 35,
        "rating": 4.95,
        "total_sessions": 410,
        "created_at": datetime.utcnow(),
    },
]


PROGRAMS = [
    {
        "name": "Beginner Yoga",
        "description": "Foundational yoga classes for new practitioners.",
        "difficulty_level": "beginner",
        "category": "wellness",
        "duration_days": 14,
        "sessions_per_week": 4,
        "total_sessions": 8,
        "poses": ["Surya Namaskar", "Balasana"],
        "benefits": ["Mobility", "Consistency", "Stress reduction"],
        "price": 49,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
    {
        "name": "Morning Flow",
        "description": "Energizing flow to start the day with focus and strength.",
        "difficulty_level": "intermediate",
        "category": "strength",
        "duration_days": 21,
        "sessions_per_week": 5,
        "total_sessions": 15,
        "poses": ["Surya Namaskar", "Vrikshasana", "Bhujangasana"],
        "benefits": ["Energy", "Balance", "Core strength"],
        "price": 69,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
    {
        "name": "Meditation Session",
        "description": "Guided breath and mindfulness sessions for daily calm.",
        "difficulty_level": "beginner",
        "category": "meditation",
        "duration_days": 10,
        "sessions_per_week": 5,
        "total_sessions": 10,
        "poses": ["Balasana"],
        "benefits": ["Focus", "Calm", "Emotional balance"],
        "price": 39,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow(),
    },
]


async def seed_data():
    await connect_to_mongo()
    db = get_database()
    if db is None:
        raise RuntimeError("Database connection not initialized")

    poses_collection = db.get_collection("yoga_poses")
    programs_collection = db.get_collection("yoga_programs")
    instructors_collection = db.get_collection("instructors")

    if await poses_collection.count_documents({}) == 0:
        await poses_collection.insert_many(POSES)
        print("Seeded yoga poses")

    if await instructors_collection.count_documents({}) == 0:
        await instructors_collection.insert_many(INSTRUCTORS)
        print("Seeded instructors")

    if await programs_collection.count_documents({}) == 0:
        await programs_collection.insert_many(PROGRAMS)
        print("Seeded yoga programs")

    await close_mongo_connection()


if __name__ == "__main__":
    asyncio.run(seed_data())
