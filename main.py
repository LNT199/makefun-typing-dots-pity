entry = "Priya, I told the waiter you were 'just parking' when your dots appeared. They stopped — he's brought two menus and one pity breadstick."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
