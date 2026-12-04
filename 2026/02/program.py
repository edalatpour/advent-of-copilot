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

# Open and read the file
with file_path.open("r", encoding="utf-8") as f:

    # Read one character at a time to get our next instruction
    while True:
        char = f.read(1)
        if not char:
            break
        # Process the character here
        print(char, end="")

        if char in colors:
            # Find the next occurence in colors of the current character
            next_color_index = colors.index(char)
            # if the next color index is greater than the current color index, then add the difference to distance_travelled
            if next_color_index > current_color_index:
                distance_travelled += next_color_index - current_color_index
            else:
                # if the next color index is less than or equal to the current color index, do nothing
                # we have gone all the way around the "color wheel" and need to figure out how many spaces we have moved.
                distance_travelled += len(colors) - current_color_index + next_color_index
            current_color_index = next_color_index

print("\nTotal distance travelled:", distance_travelled)