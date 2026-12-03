#Open the input file

from pathlib import Path

# Get the directory where this script is located
script_dir = Path(__file__).resolve().parent

# Combine it with your target filename
file_path = script_dir / "input.txt"

unsorted_list = {}

# Open and read the file
with file_path.open("r", encoding="utf-8") as f:

    # Do this as long as we haven't gotten to the end of the file:
    for line in f:

        id = line.strip()

        if(id in unsorted_list):
            unsorted_list[id] = unsorted_list[id] + 1
        else:
            unsorted_list[id] = 1

top_three = sorted(
    unsorted_list.items(),
    key=lambda item: item[1],
    reverse=True,
)[:3]

bottom_three = sorted(
    unsorted_list.items(),
    key=lambda item: item[1],
    reverse=True,
)[:-4:-1]

top_product = 1
for bin_id, count in top_three:
    # print(f"ID {bin_id}: {count} bins")
    top_product = top_product * int(bin_id)

print("Top 3 Product: " + str(top_product))

bottom_product = 1
for bin_id, count in bottom_three:
    # print(f"ID {bin_id}: {count} bins")
    bottom_product = bottom_product * int(bin_id)

print("Bottom 3 Product: " + str(bottom_product))