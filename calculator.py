class BodmasCalculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        # if b == 0:
        #     raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, a, b):
        return a ** b

    def calculate(self, a, b, operator):
        if operator == '+':
            return self.add(a, b)
        elif operator == '-':
            return self.subtract(a, b)
        elif operator == '*':
            return self.multiply(a, b)
        elif operator == '/':
            return self.divide(a, b)
        elif operator == '**':
            return self.power(a, b)
        else:
            raise ValueError(f"Invalid operator: {operator}")
        # BUG 2: invalid operator not handled (returns None)

    def bodmas_simple(self, a, b, c):
        # Should be: a + (b * c)
        return a + (b * c)   # BUG 3: wrong BODMAS order