import os
import requests
from bs4 import BeautifulSoup
from smtplib import SMTP
from dotenv import load_dotenv; load_dotenv()


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
    "Accept-Language": "en-IN,en;q=0.9"
}



live_url = "https://www.amazon.in/Apple-iPhone-15-128-GB/dp/B0CHX1W1XY"
#practice_url = "https://appbrewery.github.io/instant_pot/"
response = requests.get(live_url, headers=headers)

soup = BeautifulSoup(response.content, "html.parser")

#price in text
price = soup.find("span", class_="a-price-whole").text

if not price:
    raise Exception("❌ Price not found — Amazon HTML changed or blocked")

#price into float
price_float = float(price.replace(",", ""))
#print(price_float)

title = soup.find(id="productTitle").get_text().strip()
#print(title)

#Sending email process
email = os.getenv("MY_EMAIL")
password = os.getenv("MY_PASS")
smtp_server = os.getenv("SMTP_ADDRESS")


content = (f"PRICE DROP ALERT! --> {title} is now priced at {price_float} only\n"
           f"Click here for more information -{live_url}")

if price_float < 55000:
    with SMTP(smtp_server, 587) as connection:
        connection.starttls()
        connection.login(user=email, password=password)

        connection.sendmail(to_addrs=email, from_addr=email,msg= f"Subject: Price drop\n"
                                                                 f"\n{content}")

        print("email sent")
        print(content)
