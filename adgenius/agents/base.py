import logging

class BaseAgent:
    def __init__(self, name: str, bus):
        self.name = name
        self.bus = bus
        self.logger = logging.getLogger(name)

    async def run(self):
        raise NotImplementedError
