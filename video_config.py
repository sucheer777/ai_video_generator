"""
Video configuration presets for different lengths and detail levels
"""

VIDEO_CONFIGS = {
    "short": {
        "name": "Short & Fast",
        "duration": 35,
        "num_scenes": 5,
        "scene_duration": 7,
        "detail_level": "basic",
        "description": "Quick overview - 30-40 seconds"
    },
    
    "medium": {
        "name": "Medium Length",
        "duration": 75,
        "num_scenes": 10,
        "scene_duration": 7.5,
        "detail_level": "moderate",
        "description": "Balanced explanation - 60-90 seconds"
    },
    
    "long": {
        "name": "Detailed & Comprehensive",
        "duration": 150,
        "num_scenes": 18,
        "scene_duration": 8,
        "detail_level": "detailed",
        "description": "Full explanation - 2-3 minutes"
    },
    
    "ultra": {
        "name": "Ultra Detailed",
        "duration": 240,
        "num_scenes": 25,
        "scene_duration": 9,
        "detail_level": "comprehensive",
        "description": "Deep dive - 4 minutes"
    }
}

def get_config(length="medium"):
    """Get video configuration by length"""
    return VIDEO_CONFIGS.get(length, VIDEO_CONFIGS["medium"])

def get_prompt_instructions(config):
    """Generate AI prompt instructions based on config"""
    
    if config["detail_level"] == "basic":
        return """
- Focus on core concepts only
- Keep explanations brief and simple
- 1-2 sentences per scene
- High-level overview
"""
    
    elif config["detail_level"] == "moderate":
        return """
- Cover key concepts with examples
- 2-3 sentences per scene
- Include practical applications
- Balance breadth and depth
"""
    
    elif config["detail_level"] == "detailed":
        return """
- Comprehensive explanation of concepts
- 3-4 sentences per scene
- Include examples, applications, and edge cases
- Show relationships between concepts
- Add technical details
"""
    
    elif config["detail_level"] == "comprehensive":
        return """
- In-depth explanation with multiple examples
- 4-5 sentences per scene
- Cover theory, applications, and real-world usage
- Include comparisons and alternatives
- Technical depth with practical insights
- Show advanced concepts
"""
    
    return ""
