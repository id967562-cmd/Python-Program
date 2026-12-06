#Synchronous Programming
import time
def task1():
    print("Task 1 started")
    time.sleep(3)
    print("Task 1 finished")

def task2():
    print("Task 2 started")
    print("Task 2 finished")

task1()
task2()

#Asynchronous Programming
import asyncio
async def greet():
    print("Hello")

async def main():
    await greet()

asyncio.run(main())


import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(3)
    print("Task 1 finished")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("Task 2 finished")

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())



import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 finished")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 finished")

async def main():
    t1 = asyncio.create_task(task1())
    t2 = asyncio.create_task(task2())

    await t1
    await t2

asyncio.run(main())