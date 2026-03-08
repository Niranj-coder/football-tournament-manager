from tournament import Tournament

t = Tournament()

def print_table(t):
    if not t.teams:
        print("No teams added yet.")
        return

    table = []
    for name, stats in t.teams.items():
        table.append({
            "team": name,
            "played": stats["played"],
            "wins": stats["wins"],
            "losses": stats["losses"],
            "points": stats["points"]
        })

    table.sort(key=lambda x: (x["points"], x["wins"]), reverse=True)

    print("\nLeague Table")
    print("-" * 50)
    print(f"{'Pos':<4} {'Team':<25} {'Played':<8} {'Wins':<6} {'Losses':<8} {'Points':<7}")
    print("-" * 50)

    for pos, row in enumerate(table, 1):
        print(f"{pos:<4} {row['team']:<25} {row['played']:<8} {row['wins']:<6} "
              f"{row['losses']:<8} {row['points']:<7}")
    print("-" * 50)

while True:
    print("\nFootball Tournament Manager")
    print("1. Add Team")
    print("2. Record Match Result")
    print("3. Show Table")
    print("4. Exit")

    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        name = input("Team name: ").strip()
        if name:
            t.add_team(name)
            print(f"Team '{name}' added.")
        else:
            print("Team name cannot be empty.")

    elif choice == "2":
        team1 = input("Team 1 name: ").strip()
        team2 = input("Team 2 name: ").strip()

        if team1 not in t.teams or team2 not in t.teams:
            print("Error: One or both teams not found.")
            continue
        if team1 == team2:
            print("Error: A team cannot play itself.")
            continue

        print("\nWho won?")
        print("1 -", team1, "won")
        print("2 -", team2, "won")
        print("3 - Draw")
        result = input("Choose (1/2/3): ").strip()

        if result not in ["1", "2", "3"]:
            print("Invalid choice. Match not recorded.")
            continue

        # Record the result (no goals needed)
        if result == "1":
            t.add_result(team1, team2, 1, 0)   # fake scores: team1 wins
        elif result == "2":
            t.add_result(team1, team2, 0, 1)   # fake scores: team2 wins
        else:  # draw
            t.add_result(team1, team2, 0, 0)

        if result == "1":
            winner = team1
        elif result == "2":
            winner = team2
        else:
            winner = "Draw"

        print(f"Result recorded: {team1} vs {team2} → {winner}")

    elif choice == "3":
        print_table(t)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try 1–4.")
