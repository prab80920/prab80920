#This is a password generator project

#1.CHARACTER SET

#Import the necessary module for picking random items
import random

#Define the lists of characters
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','%','&','(',')','*','+','@']
#Python trick:Create uppercase letters from lowercase list
capital_letters=[letter.upper()for letter in letters]
#Combine all lists into one master list
all_characters=letters+capital_letters+numbers+symbols
#optional:print to check the total available characters
#print(f"Total available characters:{len(all_characters)}")

#2.GENERATION FUNCTION

def generate_password(length, use_letters, use_capitals, use_numbers, use_symbols):
    pool = []
    password = []

    # Add chosen sets to pool + guarantee at least one from each
    if use_letters:
        pool += letters
        password.append(random.choice(letters))
    if use_capitals:
        pool += capital_letters
        password.append(random.choice(capital_letters))
    if use_numbers:
        pool += numbers
        password.append(random.choice(numbers))
    if use_symbols:
        pool += symbols
        password.append(random.choice(symbols))

    # Fill the rest randomly
    while len(password) < length:
        password.append(random.choice(pool))

    # Shuffle so guarantees aren’t always at the start
    random.shuffle(password)
    return "".join(password)


#3.STRENGTH CHECKER

def check_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    score = 0
    
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 3:
        return "Medium"
    else:
        return "Strong"

 #-------------------
 #4.MAIN PROGRAM EXECUTION
 #-------------------
print("Welcome to the AI Python Password Generator!")
#Get input from the user and handle potential errors
 #input() always returns text(a string)
try:
    length_str = input("How long should the password be?(Enter a number , 8-20 characters)\n")


    #we use int()to convert the text to a whole number(integer)
    password_length=int(length_str)
except ValueError:
    #if the user types 'five' instead of '5', a ValueError occurs
    print("\n[ERROR] INVALID INPUT PLEASE ENTER  NUMERICAL VALUE.")
    #stop the program if wrong input
    exit()

    #logic check(if/else)
if password_length<8:
    print("\n[WARNING] password length is too short for good security(min 8 recommended).")
    print("Please run the program again with a larger number.")
elif password_length>20:
    print("\n[WARNING] password length is excessively long (max 20).")
    print("Please run the program again with a lesser number.")    
    password_length=20
    exit()


   #5.password generation loop
while True:


      # Ask user which character sets to include
    use_letters = input("Include lowercase letters? (y/n): ").lower() == "y"
    use_capitals = input("Include uppercase letters? (y/n): ").lower() == "y"
    use_numbers = input("Include numbers? (y/n): ").lower() == "y"
    use_symbols = input("Include symbols? (y/n): ").lower() == "y"

    # Build final character set
    all_characters = []
    if use_letters:
        all_characters += letters
    if use_capitals:
        all_characters += capital_letters
    if use_numbers:
        all_characters += numbers
    if use_symbols:
        all_characters += symbols

    if not all_characters:  # If user selects nothing
        print("\n[ERROR] No character sets selected.")
        continue #restart loop to ask again

    #only run the generator if the input is reasonable
    #call the function 
    final_password = generate_password(password_length, use_letters, use_capitals, use_numbers, use_symbols)
        #print the final result
    print("\n---SUCCESSFULLY GENERATED PASSWORD---")
    print(final_password)
    print("Strength:", check_strength(final_password)) 
    print("-----------------------------------------------------\n")
    choice = input("Do you accept this password? (y/n): ").strip().lower()
    
    if choice == "y":
        print("\nPassword accepted ✅")

          #6. Save to file option
        save_choice = input("Do you want to save this password to a file? (y/n): ").strip().lower()
        if save_choice == "y":
            account = input("Enter a label for this password (e.g. Gmail, Facebook): ")
            with open("saved_passwords.txt", "a") as file:
                file.write(f"{account}: {final_password}\n")
            print("saving password...")    
            print("Password saved to saved_passwords.txt 💾")
            
        break
    elif choice == "n":
        print("Generating a new password...\n")
    else:
       print("invalid input")
       exit()