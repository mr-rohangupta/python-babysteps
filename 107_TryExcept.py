class TryExcept:

    def zeroDivision(self, num):
        try:
            number = int(num)
            print(f"Except Result : {number}")
        except ZeroDivisionError as Exception:
            print("Cannot Divide by Zero")
        except ValueError as err:
            print("Invalid Input Please Enter a Valid Number")

obj = TryExcept()

obj.zeroDivision(10)
obj.zeroDivision("RoganJosh")
        

    