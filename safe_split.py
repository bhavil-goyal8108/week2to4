# ask for total amount in float
# ask total no of people in int
# how much each person owes two decimal
# valueError
# zerodivisionerror 
# main would be used with 3 helper functions


try:
    amount = float(input("enter the total amount of the bill: "))
    people = int(input("enter the total amount of people: "))
    
except ValueError:
    print("Invalid number entered")

else:
    if people <= 0 :
            print(f"Cannot Split Among {people} people")
    else:
        print(f"each person owes {(amount/people):.2f}")