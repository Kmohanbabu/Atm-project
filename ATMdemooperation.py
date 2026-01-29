# ATMoperationdemo.py
from ATMexcept import DepositError, WithdrawError, InsufficientError
from ATMmenu import menu
from ATMoperation import deposit, withdraw, balenq

while True:
    menu()
    try:
        ch = int(input("Enter your choice: "))
        match ch:
            case 1:
                try:
                    deposit()
                except DepositError:
                    print("\tDon't try to deposit -ve/zero values — try again")
                except ValueError:
                    print("\tDon't try to deposit alphabets, strings, or symbols")

            case 2:
                try:
                    withdraw()
                except WithdrawError:
                    print("\tDon't try to withdraw -ve/zero values — try again")
                except InsufficientError:
                    print("\tYou don't have enough balance — try again")
                except ValueError:
                    print("\tDon't try to withdraw alphabets, strings, or symbols")

            case 3:
                balenq()
            case 4:
                print("Thanks for using our ATM—Visit again!")
                break
            case _:
                print("Invalid choice — try again")
    except ValueError:
        print("\tPlease enter only numeric choices")
