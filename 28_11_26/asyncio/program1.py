# import asyncio

# async def greet():
#     print("Hey Sid Bhai !")
#     await asyncio.sleep(2)
#     print("This is after the 2s sleep")
# asyncio.run(greet())








# #Q2 print in three lines this is , asynchronous programming , and multi-threading
# import asyncio

# async def fn():
#     print("This is ")
#     await asyncio.sleep(1)
#     print("asynchronous programming")
#     await asyncio.sleep(2)
#     print("and not multi-threading")

# asyncio.run(fn())







#Q3 print : task started , task completed

# import asyncio

# async def example():
#     print("Task started")
#     await asyncio.sleep(2)
#     print("task completed")

# asyncio.run(example())




# synchronous execution

# import time

# def task(name):
#     print(f"{name} started")
#     time.sleep(2)
#     print(f"{name} completed")

# task("Task1")
# task("Task2")
# task("Task3")




#asynchronious execution

# import asyncio
# async def task(name):
#     print(f"{name} started")
#     await asyncio.sleep(3)
#     print(f"{name} completed")

# async def main():
#     await asyncio.gather(
#         task("Task1"),
#         task("Task2"),
#         task("Task3")
#     )
# asyncio.run(main())



# Print results after gathering all 

# import asyncio
# async def square(n):
#     await asyncio.sleep(2)
#     return n*n

# async def main():
#     results = await asyncio.gather(
#         square(2),
#         square(3),
#         square(4)
#     )
#     print(results)
# asyncio.run(main())



# Student attendance system

# import asyncio
# async def mark_attendance(student):
#     print(f"Marking Attendance for {student}")
#     await asyncio.sleep(2)
#     print(f"{student} completed")
# async def main():
#     await asyncio.gather(
#         mark_attendance("A"),
#         mark_attendance("B"),
#         mark_attendance("C")
#     )
# asyncio.run(main())

#Example 3

# import asyncio

# async def main():
#     print("one")
#     await asyncio.sleep(1)
#     await fn2()
#     print("four")
#     await asyncio.sleep(1)
#     print("five")
#     await asyncio.sleep(1)

# async def fn2():
#     await asyncio.sleep(1)
#     print("two")
#     await asyncio.sleep(2)
#     print("Three")
    
# asyncio.run(main())





#Create Task

# import asyncio
# async def main():
#     task = asyncio.create_task(fn2())
#     print("One")
#     print('four')
#     await asyncio.sleep(3)
#     print("five")
#     await asyncio.sleep(1)

# async def fn2():
#     await asyncio.sleep(1)
#     print("two")
#     await asyncio.sleep(2)
#     print("three")
# asyncio.run(main())







# I/O bound task using asyncio.sleep

import asyncio

async def func1():
    print("Function 1 started...")
    await asyncio.sleep(2)
    print("Function 1 Ended")

async def func2():
    print("Function 2 Started...")
    await asyncio.sleep(2)
    print("Function 2 Ended") 

async def func3():
    print("Function 3 Started...")
    await asyncio.sleep(2)
    print("Function 3 Ended")

async def main():
    L = await asyncio.gather(
        func1(),
        func2(),
        func3()
    )
    print("Main Ended..")

asyncio.run(main())