#!/usr/bin/env python3
 #Esther Paul
# CIS261
# August 9, 2025

def get_price():
    """Get and validate a price from user input"""
    while True:
        try:
            price=float(input("Enter Price: "))
            return price
        except ValueError:
            print("Incorrect decimal number! Please try again! ")
  
def get_quantity():
    """Get and validate a quantity from user input"""
    while True:
        try:
            quantity=int(input("Enter quantity: "))
            return quantity
        except ValueError:
            print("Invalid integer number. Try again!")
    
def main():
    print("The Invoice Line Item Calculator\n")

    while True:
        # try:
        price=get_price()
        quantity=get_quantity()
        total=price*quantity

        print(f"PRICE   : {price}")
        print(f"QUANTITY: {quantity}")
        print(f"TOTAL   : {total}")

        choice=input("Enter another line of item y/n: ").strip().lower()
        if choice=="n":
            break

    print("Bye!")

if __name__ == "__main__":
    main()