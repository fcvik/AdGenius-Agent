import asyncio
from adgenius.agents.base import BaseAgent
from adgenius.models import CreativeBrief, GeneratedCreative
from utils.aigc_mock import generate_mock_creatives

class MultimodalGenAgent(BaseAgent):
    def __init__(self, bus):
        super().__init__("MultimodalGenAgent", bus)

    async def run(self):
        self.logger.info("MultimodalGenAgent 启动")
        while True:
            messages = await self.bus.consume("creative_briefs", "gen", "gen1")
            if not messages:
                await asyncio.sleep(0.5)
                continue
            for stream, msgs in messages:
                for msg_id, data in msgs:
                    brief = CreativeBrief(**data)
                    gen_result = await generate_mock_creatives(brief)
                    await self.bus.publish("generated_creatives", gen_result.dict())
            await asyncio.sleep(0.5)
