# test wrote by the ai agent to solve a bug in calculator.py

from pkg.calculator import Calculator
import sys

if __name__ == "__main__":
    expression = sys.argv[1]
    calculator = Calculator()
    result = calculator.evaluate(expression)
    print(result)
