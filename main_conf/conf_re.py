import re

# read input from a text file
with open("input.txt", "r", encoding="utf-8") as f:
    data = f.readlines()

result = []
for line in data[:10]:
    # remove the number in parentheses
    line = re.sub(r"\(\d+\)", "", line)
    # remove special characters (anything not a-z, A-Z, 0-9, or space)
    line = re.sub(r"[^a-zA-Z0-9 ]", "", line)
    # lowercase and remove spaces
    word = line.lower().replace(" ", "")
    if word:  # avoid empty
        result.append(word)

# write results as one line separated by spaces
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(result))

print("Processing complete! Results saved in output.txt")
