import requests
from bs4 import BeautifulSoup
import pandas
from urllib.parse import urljoin
from TeamSeason import TeamSeason

#Request the site, and error out if not available
home_url = "https://www.scrapethissite.com/pages/forms/"
response = requests.get(home_url, timeout=10)
response.raise_for_status()

#Convert the HTML isnto a searchable Beautiful Soup object
soup = BeautifulSoup(response.text, "html.parser")

#Empty list to eventually store books in
teams = []

#Find all the books on the current page
book_cards = soup.select("article.product_pod")

#Go through each card in the list
for card in book_cards:
    title_link = card.select_one("h3 a")
    title = title_link["title"]
        
    price_text = card.select_one("p.price_color").get_text(strip=True)
    price = float(price_text.replace("Â£", ""))
        
    availability = card.select_one("p.instock.availability").get_text(" ", strip=True)
        
    book_url = urljoin(home_url, title_link["href"])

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