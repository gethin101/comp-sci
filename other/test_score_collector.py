highest = 0
valid_scores_count = 0

while True:
    user_input = int(input("Enter a test score between 0 and 50: "))
    if user_input == -1:
        print(f"\nHighest valid score: {highest} ")
        print(f"There were {valid_scores_count} valid scores! ")
        break
        
    while user_input < 0 or user_input > 50:
        user_input = int(input("Invalid score! Enter a test score between 0 and 50: "))
        
    if user_input > highest:
        highest = user_input
        
    valid_scores_count += 1
    
