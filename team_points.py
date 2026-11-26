def points_by_team(scores, teams):
    totals = {}
    for team in teams:
        total = 0
        players = teams[team]
        for i in range(len(players)):
            player = players[i]
            total = total + scores[player]
        totals[team] = total
    return totals


def main():
    scores = {}
    teams = {}

    file = open("players.txt", "r")
    lines = file.readlines()
    file.close()

    for i in range(len(lines)):
        line = lines[i].strip()
        if line != "":
            parts = line.split()
            name = parts[0]
            points = int(parts[1])
            team = parts[2]

            scores[name] = points

            if team in teams:
                teams[team].append(name)
            else:
                teams[team] = [name]

    result = points_by_team(scores, teams)

    print("Scores:", scores)
    print("Teams:", teams)
    print("Points by team:", result)


main()