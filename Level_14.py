import requests
from bs4 import BeautifulSoup
import pandas
from urllib.parse import urljoin
from TeamSeason import TeamSeason

#Request the site, and error out if not available
home_url = "https://www.scrapethissite.com/pages/forms/"

#Empty list to eventually store teams in
teams = []
page = 1

while True:
    response = requests.get(home_url, params={"page_num": page}, timeout=10)
    response.raise_for_status()

    #Convert the HTML into a searchable Beautiful Soup object
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.select_one("table.table")
    rows = table.select("tr.team") if table else []

    #If there are no more rows, move one
    if not rows:
        break

    #Go through each row in the list
    for row in rows:
        name = row.select_one("td.name").get_text(strip=True)
        year = int(row.select_one("td.year").get_text(strip=True))
        wins = int(row.select_one("td.wins").get_text(strip=True))
        losses = int(row.select_one("td.losses").get_text(strip=True))
        ot_text = row.select_one("td.ot-losses").get_text(strip=True)
        ot_losses = int(ot_text) if ot_text else None
        win_perc = float(row.select_one("td.pct").get_text(strip=True))
        goals_f = int(row.select_one("td.gf").get_text(strip=True))
        goals_a = int(row.select_one("td.ga").get_text(strip=True))
        

        team = TeamSeason(
            name,
            year,
            wins,
            losses,
            ot_losses,
            win_perc,
            goals_f,
            goals_a
        )
            
        teams.append(team)

    page += 1


winning_teams = [t for t in teams if t.has_winning_record()]
best_diff = max(teams, key=lambda t: t.goal_differential())
worst_diff = min(teams, key=lambda t: t.goal_differential())

#Print out the desired stats
print(f"Total team seasons scraped: {len(teams)}")
print(f"Seasons with a winning record: {len(winning_teams)}")
print(f"Best goal differential: {best_diff}")
print(f"Worst goal differential: {worst_diff}")

#Move everything to a CSV file with Pandas
records = [t.to_dict() for t in teams]
df = pandas.DataFrame(records)
df.to_csv("hockey_team_statistics.csv", index=False)
print("Saved hockey_team_statistics.csv")