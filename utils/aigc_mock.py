from adgenius.models import CreativeBrief, GeneratedCreative

async def generate_mock_creatives(brief: CreativeBrief) -> GeneratedCreative:
    variants = [
        {"url": "https://cdn.example.com/gen_001.mp4", "format": "竖版9:16", "duration": 15},
        {"url": "https://cdn.example.com/gen_002.mp4", "format": "横版16:9", "duration": 15}
    ]
    return GeneratedCreative(brief=brief, variants=variants)
