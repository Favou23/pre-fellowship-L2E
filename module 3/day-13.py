# making decesions with if 
minutes  = 30
target = 60
if minutes ==0:
    print ("not started")
elif minutes >= target:
    print ("completed")
else:
    print ("in progress")
    
#knowlege check
"1.why is cecking minutes >=0 first too broad "
# Because all three examples (0, 30 and 75) satisfy that condition.
#If you put it first, Python executes that branch and skips the remaining conditions.
"2.Which branch should run for exactly the target? "
#The elif minutes >= target branch.


# EVIDNECCE
"WHEN the minutes is at 0 and the target remans 60, the expected result is not started"
"when the minutes is 30 and the target remains 60, the sxpected result is in progress"
"when the minutesis 75 and the target remains 60, te expected result is completed "