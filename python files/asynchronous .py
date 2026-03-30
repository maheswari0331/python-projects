import asyncio
async def greet():
    print("hello")
    await asyncio.sleep(2)
    print("world")
asyncio.run(greet())

