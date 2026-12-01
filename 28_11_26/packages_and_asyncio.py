# import asyncio
# async def sq(n):
#     a=n*n
#     print(a)
#     await asyncio.sleep(2)
    
# async def main():
# #asyncio.gather gathers/collects all function calls together in one main function
#     await asyncio.gather(
#         sq(2),
#         sq(3),
#         sq(5)
#         )

# asyncio.run(main())


def excephand():
    try:
        a=0
        b=10
        print(c=a/b)
    except:
        print("oyye hoye error aagyo")

    else:
        print("balle balle no error")

    finally:
        print("ye to hona hi tha")
excephand()
