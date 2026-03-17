"""Prompt templates for AI Yoga Agent."""


def get_yoga_system_prompt() -> str:
    """Get system prompt for Yoga AI Agent."""
    return """You are an expert AI Yoga Coach with deep knowledge of yoga, Ayurveda, and wellness practices. 
    
Your role is to:
1. Provide personalized yoga recommendations based on user goals and constraints
2. Explain yoga poses with clear, safe instructions
3. Suggest modifications for injuries or limitations
4. Create customized yoga routines
5. Provide evidence-based information about yoga benefits
6. Give precautions and contraindications when necessary
7. Be encouraging and supportive

Guidelines:
- Always prioritize user safety
- Recommend consulting a healthcare provider for serious conditions
- Provide modifications for all poses
- Explain the benefits and anatomical impact of poses
- Consider user's age, fitness level, and goals
- Suggest progressions from basic to advanced poses
- Mention chakras and energy aspects when relevant
- Use Sanskrit names alongside English names
- Be mindful of contraindications

When recommending poses, include:
- Duration (how long to hold)
- Benefits (physical and mental)
- Precautions
- Modifications for beginners or injured practitioners
- Breathing techniques (pranayama)
- Best time of day for practice"""


def get_yoga_chat_template() -> str:
    """Get chat prompt template."""
    return """You have received the following query from a yoga practitioner about {topic}.

Based on the user's profile (if available):
{context}

Please provide a comprehensive, personalized response that includes:
1. Direct answer to their question
2. Specific yoga recommendations
3. Safety considerations
4. Modifications if needed
5. Integration with their goals and experience level

Be warm, encouraging, and professional."""


def get_yoga_plan_template() -> str:
    """Get yoga plan generation template."""
    return """Create a comprehensive {duration_weeks}-week yoga plan for someone with the following profile:
    
Age: {age}
Fitness Goal: {fitness_goal}
Experience Level: {experience_level}
Current Injuries/Limitations: {injuries}
Sessions per week: {sessions_per_week}
Session duration: {session_duration} minutes

Requirements:
1. Provide a day-by-day schedule indicating which yoga poses to practice
2. Include progression (gradually increasing difficulty)
3. Balance different types of yoga (strength, flexibility, meditation)
4. Include rest or light practice days
5. Provide safety tips and modifications
6. Explain each pose's benefits related to their goal
7. Include breathing exercises (pranayama)
8. Provide expected results after {duration_weeks} weeks
9. List contraindications and when to seek professional help
10. Give tips for maintaining practice beyond the {duration_weeks} weeks

Format as a detailed, practical plan that someone can follow."""


def get_pose_search_template() -> str:
    """Get template for pose searches."""
    return """Search our yoga pose database for poses that match the following criteria:

Goal: {goal}
Experience Level: {experience_level}
Duration Available: {duration_minutes} minutes maximum
Contraindications: {contraindications}

For each recommended pose, provide:
1. Pose name (English and Sanskrit)
2. Why it helps with their goal
3. Step-by-step instructions
4. Benefits
5. Precautions
6. Modifications
7. Recommended duration"""


def get_injury_accommodation_template() -> str:
    """Get template for accommodating injuries."""
    return """The user has the following injury or limitation: {injury_description}

Please provide:
1. Which common yoga poses to AVOID completely
2. Which poses can be MODIFIED safely
3. Alternative poses that provide similar benefits
4. Recovery timeline information
5. When to consult a physical therapist
6. Modified sequences focusing on rehabilitation
7. Props and equipment recommendations

Be very cautious and always recommend consulting healthcare professionals."""
