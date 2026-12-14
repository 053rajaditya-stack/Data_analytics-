class InsufficientFundsError(Exception):
    pass

balance = 63249

print("===== Welcome to ABC Bank =====")
print("Available Balance: Rs.", balance)

try:
    amount = float(input("Enter amount to withdraw: Rs. "))

    if amount < 0:
        raise ValueError("Withdrawal amount cannot be negative.")

    if amount > balance:
        raise InsufficientFundsError(
            "Insufficient balance! Withdrawal not possible."
        )

except ValueError as e:
    print("Invalid Input:", e)

except InsufficientFundsError as e:
    print(e)

else:
    balance = balance - amount
    print("Withdrawal Successful!")
    print("Withdrawn Amount: Rs.", amount)
    print("Remaining Balance: Rs.", balance)

finally:
    print("Transaction complete.")
    print("Thank you for banking with us!")