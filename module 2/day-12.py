#checkpoint: fare calculator 
fare = 200
passengers  = int(input("how many passengers have you got ?"))
total_fees = fare* passengers
if passengers < 0:
    print ("input cannot be less than 0")
elif passengers == 0:
    print ("input cannot be 0")
else:
    print (f"the total fees is {total_fees}")
    
    
#knowlege check
"1. name the invalid-input rule"
# passengers represent real people travelling and cannot be negative
"2. can another learner explian your code from the variable name alone ?"
# yeah, another learner can explian my code from the variable names alone 




