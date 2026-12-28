bill = 5000

try :
    payment = float(input("Enter payment amount:"))

    if payment <= 0:
        raise ValueError("Payment must be greater than zero")

    if payment < bill:
        raise Exception("Insufficient payment")
    
    change = payment - bill

    print("Payment Successfull")
    print("Total bill :", bill)
    print("Amount Paid:", payment)

except ValueError as e:
    print("Invalid input:", e)

except Exception as e:
    print("Payment Failed:", e)

finally:
    print("Thank you for shopping")

    
