# ATMoperation.py
from ATMexcept import DepositError,WithdrawError,InsufficientError
from ATMmenu import menu
bal=500 # global key word
def deposit():
    damt=float(input("enter ur deposit amount:")) # possibility of raising error
    if(damt<=0):
        raise DepositError
    else:
        global bal
        bal=bal+damt
        print("\t ur account xxxxxxxx123 credited with INR:{}".format(damt))
        print("\tNow current bal in account xxxxxxxx123 after deposit INR :{}".format(bal))
def withdraw():
    global bal
    want=float(input("enter withdraw amount:"))
    if(want<=0):
        raise WithdrawError
    elif((want+500)> bal):
        raise InsufficientError
    else:
        bal=bal-want
        print("\t ur Account xxxxxxxx123 debited with INR :{}".format(want))
        print("\t Now current bal in Account xxxxxxxx123 after withdraw INR:{}".format(bal))
def balenq():
    print("\t NOw current bal in account xxxxxxxx1233 INR :{}".format(bal))


