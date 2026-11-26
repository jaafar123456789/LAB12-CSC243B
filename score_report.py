def main():
    records = []
    file = open("scores.txt", "r")
    for line in file:
        line = line.strip()
        if line != "":
            parts = line.split(",")
            name = parts[0].strip()
            raw_score = parts[1].strip()
            if raw_score.isdigit():
                records.append([name, int(raw_score)])
    file.close()

    for record in records:
        if record[0] == "Karim":
            print(record[1])
            break

    print(len(records))

    updated_records = []
    for record in records:
        name = record[0]
        score = record[1]
        if name != "Nour":
            if name == "Maya":
                score = 88
            updated_records.append([name, score])

    file = open("scores.txt", "w")
    for record in updated_records:
        file.write(record[0] + ", " + str(record[1]) + "\n")
    file.close()

    file = open("pass.txt", "w")
    for record in updated_records:
        if record[1] >= 60:
            file.write(record[0] + "\n")
    file.close()


main()