"""
Meal Recommender

inputs:
what meal (breakfast, lunch, dinner)
budget (cheap, YOLO)
dietary restrictions (allergies: peanuts, gluten)
mood- good or bad
name

processes:
validate meal, budget, allergies, and mood
determine best meal option

output:
print "hello, name! we recommend _____" f-string

"""

name = input("What is your name? ")
meal_time = input("Breakfast, lunch, or dinner? " ).lower()
budget = input("Would you like a cheap meal or YOLO? ").lower()
allergy = input("Are you allergic to gluten, peanuts, or none? ").lower()
mood = input("Are you in a good or bad mood? ").lower()

valid_meal_time = ["breakfast", "lunch", "dinner"]
valid_budget = ["cheap", "yolo"]
valid_allergy = ["gluten", "peanuts", "none"]
valid_mood = ["good", "bad"]

if meal_time not in valid_meal_time:
    print("Please enter a valid meal time.")
elif budget not in valid_budget:
    print("Please enter a valid budget.")
elif allergy not in valid_allergy:
    print("Sorry, we don't have options for that allergy.")
elif mood not in valid_mood:
    print("That mood isn't on our list. Please try again.")



if mood == "bad":
    print(f"Hello, {name}! We recommend ice cream. Stat.")
elif budget == "cheap":
    print(f"Hello {name}! We recommend potatoes of some kind because they go with everything and are cheap.")
elif meal_time == "breakfast" and (allergy == "none" or allergy == "peanuts"):
    print(f"Hello {name}! For breakfast you should have waffles.")
elif meal_time == "breakfast" and allergy == "gluten":
    print(f"Hello {name}! For breakfast you should have a smoothie.")
elif meal_time == "lunch" and allergy == "none":
    print(f"Hello {name}! For lunch you should have a PB&J.")
elif meal_time == "lunch" and (allergy == "gluten" or allergy == "peanuts"):
    print(f"Hello {name}! For lunch you should have a broccoli and cheddar soup.")
elif meal_time == "dinner" and (allergy == "none" or allergy == "gluten"):
    print(f"Hello {name}! For dinner you should have massaman curry and rice.")
elif meal_time == "dinner" and allergy == "peanuts":
    print(f"Hello {name}! For dinner you should have a burger.")