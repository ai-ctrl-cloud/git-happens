import random

def roll_dice():
    """Simulates rolling a six-sided die and returns the result."""
    # randint() includes both the start and end points in the possible range
    roll_result = random.randint(1, 6)
    return roll_result

# Example usage:
result = roll_dice()
print(f"The die was rolled. Result: {result}")
