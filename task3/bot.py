"""
Task 3 - NorgesGruppen Grocery Bot (skeleton)
Details revealed at kickoff: March 19, 2026 18:00 CET
"""
import asyncio
import websockets
import json
import logging

logger = logging.getLogger(__name__)

WS_URL = ""  # To be filled after kickoff

async def connect_and_run():
    logger.info(f"Connecting to {WS_URL}...")
    async with websockets.connect(WS_URL) as ws:
        logger.info("Connected!")
        async for message in ws:
            data = json.loads(message)
            logger.info(f"Received: {data}")
            # TODO: handle orders after kickoff

if __name__ == "__main__":
    asyncio.run(connect_and_run())
