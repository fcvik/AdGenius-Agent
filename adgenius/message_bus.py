import redis.asyncio as redis
from config.settings import REDIS_URL

class MessageBus:
    def __init__(self):
        self.redis = redis.from_url(REDIS_URL, decode_responses=True)
        self.streams = {
            "optimization_tasks": "stream:opt_tasks",
            "root_cause_results": "stream:rc_results",
            "creative_briefs": "stream:briefs",
            "generated_creatives": "stream:gen_creatives",
            "ab_test_results": "stream:ab_results"
        }

    async def publish(self, stream_key: str, message: dict):
        await self.redis.xadd(self.streams[stream_key], message)

    async def consume(self, stream_key: str, group: str, consumer: str, count: int = 1):
        messages = await self.redis.xread({self.streams[stream_key]: ">"}, count=count)
        return messages
