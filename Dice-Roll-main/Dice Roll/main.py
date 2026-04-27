# main.py
import dice_logic

def start_roll():
    print("--- Virtual Dice Roller ---")
    
    while True:
        user_input = input("\nPress 'Enter' to roll the dice (or type 'exit' to stop): ").lower()

        if user_input == 'exit':
            print("Goodbye! Thanks for rolling.")
            break
        
        result = dice_logic.roll_dice()
        
        print(f"--- [ {result} ] ---")
        
        if result == 6:
            print("Great roll! You got a 6!")

start_roll()