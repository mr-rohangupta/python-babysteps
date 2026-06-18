class division:

    def __init__(self, a,b):
        self.numerator = a
        self.denominator = b

    def divide(self):
        return self.numerator/self.denominator
    
class modulus:
    def __init__(self,a,b):
        self.numerator = a
        self.denominator = b

    def mod_divide(self):
        return self.numerator%self.denominator
    
class div_mod(division,modulus):
    def __init__(self, a, b):
       self.numerator = a
       self.denominator = b

    def div_and_mod(self):
        divval = division.divide(self)
        modval = modulus.mod_divide(self)
        return(divval,modval)
    
obj = div_mod(10,3)
print(obj.div_and_mod())