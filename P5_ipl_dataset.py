import pandas as pd

# Read CSV files
matches = pd.read_csv("P5_IPL/matches.csv")
deliveries = pd.read_csv("P5_IPL/deliveries.csv")

while True:

    print("\n===== IPL DATA ANALYSIS =====")
    print("1. Highest Scores")
    print("2. Most Wickets")
    print("3. Team Wins")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        highest_score = deliveries.groupby("batter")["batsman_runs"].sum()
        highest_score = highest_score.sort_values(ascending=False)

        print("\nTop 10 Highest Run Scorers")
        print(highest_score.head(10))

    elif choice == "2":

        wickets = deliveries["bowler"].value_counts()

        print("\nTop 10 Wicket Takers")
        print(wickets.head(10))

    elif choice == "3":

        wins = matches["winner"].value_counts()

        print("\nTeam Wins")
        print(wins)

    elif choice == "4":

        print("Thank You!")
        break

    else:

        print("Invalid Choice")