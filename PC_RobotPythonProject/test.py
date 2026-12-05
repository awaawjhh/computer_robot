def decor_func(input_func):
     def outer_func():
         print(10*"-")
         input_func()
         print(10*"-")
     return outer_func
@decor_func
def cheque():
    print("C вас 7050 рублей")

cheque()