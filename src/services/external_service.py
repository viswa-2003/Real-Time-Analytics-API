import random
import asyncio
import os

async def external_call():

    await asyncio.sleep(0.1)

    if random.random() < float(os.getenv("EXTERNAL_SERVICE_FAILURE_RATE", 0.5)):
        raise Exception("failure")

    return {"external": "success"}