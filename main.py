num = int(input("Enter a number between 1 to 10: "))
class IntegerToRoman:
    def __init__(self):
        self.value_map = [
            (1 , 'I'),
            (2 , 'II'),
            (3 , 'III'),
            (4 , 'IV'),
            (5 , 'V'),
            (6 , 'VI'),
            (7 , 'VII'),
            (8 , 'VIII'),
            (9 , 'IX'),
            (10 , 'X')
        ]

    def int_to_roman(self, num):
        for value, roman in self.value_map:
            if num == value:
                return roman
        return "Value is out of range.... Please enter a number b/w 1 to 10"
ob1 = IntegerToRoman()
print(ob1.int_to_roman(num))