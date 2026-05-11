#qno 4



username = input("Enter your username: ")
password = input("Enter your password: ")
if username == 'admin' and password == 'ad123':
    print("Access Granted: Faculty Dashboard. ")
elif username == 'student' and password == 'st2026':
    print("Access Granted: Notes and Practice Questions.")
else:
    print("Invalid Credentials. Please try again.")

#qno 5

print ("WELCOME TO SUPERMARKET!!!")
total_purchase_amount = int(input('Enter the amount:'))
if total_purchase_amount > 5000:
    membership_staus = input("Do you have a membership card?: ").lower()
    if membership_staus == 'yes':
        discount = total_purchase_amount * 0.3
        print(f'You get a discount of {discount}')
        after_discount = total_purchase_amount - discount
        print(f'You have saved: {discount}')
        print(f'Your final amount is: {after_discount}')
    else:
        print(total_purchase_amount)
else:
    print(total_purchase_amount)

#qno 6

print("Welcome to Magic Forest")
direction = input("Choose between north and south: ").lower()
if direction == 'north':
    1 == "Cross the River"
    2 == "Follow the path"
    path = int(input("Choose a path (1 or 2): "))
    if path ==1:
        print("Game Over")
    else:
        path == 2
        character = input("Choose a character fairy, ogre or elf: ").lower()
        if character == 'fairy' or character == 'ogre':
            print("Game over!!")
        else:
            print("You win!!")
elif direction == 'south':
    print("Game over")
else:
    print("Enter valid direction.")

#qno 10

weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))
BMI = weight / (height**2)
if BMI < 18.5:
    print("Underweight")
elif BMI >= 18.5 and BMI < 25:
    print("Normal weight")
elif BMI >= 25 and BMI < 30:
    print("Overweight")
else:
    print("Obese")

#qno 11

age = int(input("Enter your age: "))
if age < 12:
    print("Ticket is free.")
elif age >= 12 and age <= 60:
    membership_card = input("Do you have a membership card?: ").lower()
    if membership_card == 'yes':
        print("The ticket price is Rs.150.")
    else:
        print("The ticket costs Rs. 200")
else:
    print ("You get senior citizen discount. Yours ticket costs Rs. 100")

#qno 16

electricity_usage = int(input("Enter your electricity usage: "))
if electricity_usage < 100:
    unit = 5
    print(f'Total Rs.{electricity_usage*unit}')
elif electricity_usage >= 100 and electricity_usage <= 300:
    if electricity_usage >= 100:
        unit = 5
        print(f'Total Rs.{electricity_usage * unit}')
    else:
        unit = 8
        print(f'total rs. {(electricity_usage-100)*8}')
else:
    total_amount=100*5 + 200*8 + (electricity_usage-300)*10
    print(total_amount)

#qno 18

number = int(input("Enter a number: "))
if number >= 0:
    if number % 2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
else:
    print("Please enter a positive number.")


#qno 19
total_amount = int(input("Enter the purchase amount: "))
is_member = input("Are you a member? (yes/no): ").lower()
if total_amount > 1000 and is_member == 'yes':
    discount = total_amount * 0.2
    print(f'You get a discount of Rs.{discount}')
    final_amount = total_amount - discount
    print(f'Your final amount is Rs.{final_amount}')
elif total_amount > 1000 and is_member == 'no':
    discount = total_amount * 0.1
    print(f'You get a discount of Rs.{discount}')
    final_amount = total_amount - discount
    print(f'Your final amount is Rs.{final_amount}')
else:
    print(f'Your total amount is Rs.{total_amount}')

#qno 20

weight = float(input("Enter your weight in Earth: "))
planet = {1: 'Mercury', 2: 'Venus', 3: 'Mars', 4: 'Jupiter', 5: 'Saturn', 6: 'Uranus', 7: 'Neptune'}
planet = int(input("Choose a planet to calculate your weight on (1-7): "))
if planet == 1:
    weight_on_planet = weight * 0.38
    print(f'Your weight on Mercury is {weight_on_planet} kg.')
elif planet == 2:
    weight_on_planet = weight * 0.91
    print(f'Your weight on Venus is {weight_on_planet} kg.')
elif planet == 3:
    weight_on_planet = weight * 0.38
    print(f'Your weight on Mars is {weight_on_planet} kg.')
elif planet == 4:
    weight_on_planet = weight * 2.53
    print(f'Your weight on Jupiter is {weight_on_planet} kg.')
elif planet == 5:
    weight_on_planet = weight * 1.07
    print(f'Your weight on Saturn is {weight_on_planet} kg.')
elif planet == 6:
    weight_on_planet = weight * 0.89
    print(f'Your weight on Uranus is {weight_on_planet} kg.')
elif planet == 7:
    weight_on_planet = weight * 1.14
    print(f'Your weight on Neptune is {weight_on_planet} kg.')
else:
    print("Invalid planet selection.")



