# python modules 
# a module is a python file that contains code 
# it reusable and can be used in other files
# Example 1
# add two numbers
# method 1 
import lesson6a
# addition 
lesson6a.addition(500,600)
# subtraction 
lesson6a.subtraction(3343,978)
# multiplication 
lesson6a.multiplication(434,876)

# Method2 
from lesson6a import addition, subtraction,multiplication
addition(40,90)
subtraction(600,150)
multiplication(342,908)