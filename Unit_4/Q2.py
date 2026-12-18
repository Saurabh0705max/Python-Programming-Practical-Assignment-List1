from datetime import datetime

messages = [
    "Server started",
    "User login",
    "Database connected",
    "File error",
    "Warning detected"
]

with open("server.log", "w") as f:

    for i in range(20):

        level = ["INFO", "WARNING", "ERROR"][i % 3]

        f.write(
            f"{datetime.now()} {level} {messages[i % 5]}\n"
        )


with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()

words = data.split()

print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", len(data))

print("INFO:", data.count("INFO"))
print("WARNING:", data.count("WARNING"))
print("ERROR:", data.count("ERROR"))

from collections import Counter

count = Counter(words)

print("Top 5 Words:", count.most_common(5))

with open("report.txt", "w") as f:

    f.write("SERVER LOG REPORT\n")
    f.write("Total Lines: " + str(len(lines)))
    f.write("\nTotal Words: " + str(len(words)))

with open("audit.txt", "a") as f:

    f.write("\nExecuted at: " + str(datetime.now()))

print("Report Generated Successfully")
