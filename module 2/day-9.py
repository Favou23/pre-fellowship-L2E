name = input ("what is your name ")
print (f"hello {name} you are welcome onboard ")


minutes  = int (input("how many minutes have you studied for?"))
arithmetic_logic  = minutes /60
print (f"you have spent {arithmetic_logic} hours to study, welldone ")

# knowlege check
"""the 90 entered initiall input counted as text because it was not declared as an integer in the definition, 
so its automaticaly regarded as text """

"""2. the program demonstrate calculation of real time vlues which are intigers
so in order to achieve a real value for hour or minutes, the inputs have to be declared 
as intigers """

#note
"""the above snippet demonstrates the a fictional study duration in minutes and 
the valid input is an intiger if otherwise, itll throw  a valueError """