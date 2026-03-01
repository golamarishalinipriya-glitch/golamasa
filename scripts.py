import re
import socket
from collections import Counter

file1 = "/home/data/IF.txt"
file2 = "/home/data/AlwaysRememberUsThisWay.txt"
output_file = "/home/data/output/result.txt"

def process_file(path, split_contractions=False):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().lower()

    if split_contractions:
        # Split contractions (don't → don t)
        text = re.sub(r"'", " ", text)

    # Remove punctuation
    text = re.sub(r"[^a-z\s]", "", text)

    words = text.split()

    # REMOVE only fake contraction fragment "t"
    words = [word for word in words if word != "t"]

    return len(words), Counter(words)

# Process files
count1, counter1 = process_file(file1)
count2, counter2 = process_file(file2, split_contractions=True)

grand_total = count1 + count2

top3_file1 = counter1.most_common(3)
top3_file2 = counter2.most_common(3)

# Get container IP
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

# Write output
with open(output_file, "w") as f:
    f.write(f"Word count in IF.txt: {count1}\n\n")
    f.write(f"Word count in AlwaysRememberUsThisWay.txt: {count2}\n\n")
    f.write(f"Grand total words: {grand_total}\n\n\n")

    f.write("Top 3 words in IF.txt:\n\n")
    for word, count in top3_file1:
        f.write(f"{word}: {count}\n")

    f.write("\n\nTop 3 words in AlwaysRememberUsThisWay.txt:\n\n")
    for word, count in top3_file2:
        f.write(f"{word}: {count}\n")

    f.write(f"\n\nContainer IP Address: {ip_address}\n")

# Print before exit
with open(output_file, "r") as f:
    print(f.read())