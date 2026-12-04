#First thing we need to do is open the input.txt file in the same directory as our program.
from pathlib import Path

# Get the directory where this script is located
script_dir = Path(__file__).resolve().parent

# Combine it with your target filename
file_path = script_dir / "input.txt"

# We need to cycle through a sequence of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
colors = ["r", "o", "y", "g", "b", "v"]

# Keep track of which color we are on. Start on red (index 0)
current_color_index = 0
# The initial distance travelled is 0
distance_travelled = 0

# Read the input file
with open(file_path, "r") as f:
    program = f.read().strip()

    # We need to figure out which of the characters in the program will allow us to move the largest distance.
    # Don't just read the next character. Rearrange the instructions to always choose the one that
    #  moves the robot the furthest.
    # make a copy of program called sorted_program that maximizes the distance travelled, and
    # then use sorted_program to calculate the total distance travelled.
    # Initialize the sorted program list
    sorted_program = []
    program = list(program)
    while program:
        best_distance = -1
        best_index = -1
        for i, instruction in enumerate(program):
            distance = (colors.index(instruction) - current_color_index) % 6 + 1
            if distance > best_distance:
                best_distance = distance
                best_index = i

        sorted_program.append(program.pop(best_index))
        distance_travelled += best_distance
        current_color_index = (current_color_index + best_distance) % 6

print("Total distance travelled:", distance_travelled)