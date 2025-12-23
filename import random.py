import random

def display_status(pet):
    """Displays the current status of the pet."""
    print(f"\n--- {pet['name']}'s Status ---")
    print(f"Happiness: {pet['happiness']}/100")
    print(f"Hunger:    {pet['hunger']}/100")

def feed_pet(pet):
    """Decreases hunger significantly, slightly decreases happiness."""
    print(f"\nYou fed {pet['name']}.")
    pet['hunger'] = max(0, pet['hunger'] - 20)
    pet['happiness'] = max(0, pet['happiness'] - 5)

def play_with_pet(pet):
    """Increases happiness significantly, slightly increases hunger."""
    print(f"\nYou played with {pet['name']}!")
    pet['happiness'] = min(100, pet['happiness'] + 20)
    pet['hunger'] = min(100, pet['hunger'] + 10)

def pass_time(pet):
    """Simulates the passage of time: hunger rises, happiness falls."""
    pet['hunger'] = min(100, pet['hunger'] + 5)
    pet['happiness'] = max(0, pet['happiness'] - 5)
    
    # Check if pet is too hungry and becomes sad
    if pet['hunger'] > 80:
        print(f"Warning: {pet['name']} is very hungry and getting sadder!")
        pet['happiness'] = max(0, pet['happiness'] - 10)

def check_game_over(pet):
    """Checks if game over conditions are met."""
    if pet['hunger'] >= 100:
        print(f"\nGAME OVER: {pet['name']} starved!")
        return True
    if pet['happiness'] <= 0:
        print(f"\nGAME OVER: {pet['name']} ran away out of sadness!")
        return True
    return False

def main():
    print("--- Virtual Pet Simulator ---")
    name = input("Enter a name for your pet: ")
    
    # Using a dictionary for pet attributes as requested
    pet = {
        "name": name,
        "happiness": 50,
        "hunger": 50
    }
    
    turn_counter = 0
    
    while True:
        display_status(pet)
        print("\nMenu:")
        print("1. Feed Pet")
        print("2. Play with Pet")
        print("3. Do Nothing (Wait)")
        print("4. Quit")
        
        choice = input("Choose an action (1-4): ")
        
        if choice == '1':
            feed_pet(pet)
        elif choice == '2':
            play_with_pet(pet)
        elif choice == '3':
            print(f"\n{pet['name']} waits patiently...")
        elif choice == '4':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice.")
            continue
        
        # Automatic changes over time
        pass_time(pet)
        turn_counter += 1
        
        # Check Game Over conditions
        if check_game_over(pet):
            break

if __name__ == "__main__":
    main()