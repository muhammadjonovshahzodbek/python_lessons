meals = ["pizza", "burger", "salad", "pasta", "sushi"]
meal = input("What meal would you like to eat? ")
if meal in meals:
    print( "Great choice! Enjoy your " + meal + "!")
else:
    print("Sorry, we don't have that meal available.")
    