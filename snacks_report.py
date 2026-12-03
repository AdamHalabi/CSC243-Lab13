def main():
    rows = []
    sold = {}
    kinds = {}
    try:
        with open("snacks.txt") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                try:
                    amount = int(fields[2])
                except (ValueError, IndexError):
                    continue
                rows.append([fields[0], fields[1], amount])
    except FileNotFoundError:
        print("File not found.")
        return

    for name, snack, amount in rows:
        sold[name] = amount
        if snack not in kinds:
            kinds[snack] = []
        kinds[snack].append(name)

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]) if "chips" in kinds else 0)

    with open("big.txt", "w") as out:
        for name, snack, amount in rows:
            if amount >= 3:
                out.write(name + "\n")


main()
