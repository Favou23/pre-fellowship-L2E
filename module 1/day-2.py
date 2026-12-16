# PRACTICE:

# For a transport-fare calculator, list the inputs, expected output and three rules, 
# including what should happen with an invalid passenger count.

def calculate_total(price_per_person, no_of_passengers):
    if price_per_person <= 0:
        return "number cannot be leser than 0"
    elif no_of_passengers < 0 or not isinstance(no_of_passengers, int):
        return "number cannot be negative, and use a whole number "
    else:
        return price_per_person * no_of_passengers
  
outputs= calculate_total(1500, 10)



"KNOWLEGE CHECK"
1. # inputs are the passenger values and the price
    # the outputs is the multiplication of the price and the passengers 
2. #  -2 is not  normal input because passengers represent real people travellling 


"Fare per person	      Passengers	     Expected output"
# 1500                        10                   15,000
# 1500                         5                    7,500
# 1500                         -2                    error
 
 


  
    
    