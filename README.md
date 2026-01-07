# -Amazon-Price-Tracker-Python-Web-Scraping-
Amazon Price Tracker built using Python and BeautifulSoup. This project scrapes real-time product prices, cleans currency-formatted values, converts them to numeric data, and handles dynamic HTML changes safely. Designed with proper headers and error handling to avoid common scraping issues.


A Python-based Amazon Price Tracker that scrapes real-time product prices, cleans currency-formatted values, converts them into numeric data, and safely handles dynamic HTML structures using proper headers and error handling.

📌 Project Overview

This project demonstrates real-world web scraping by extracting product price data from Amazon product pages. Since Amazon pages are dynamic and frequently change, the project is designed with:

Browser-like request headers

Safe HTML element selection

Data cleaning for currency formats

Protection against NoneType errors

It can be extended into a price alert system, database-backed tracker, or email notification tool.

🚀 Features

🔍 Scrapes Amazon product prices using BeautifulSoup

🌐 Uses Requests with browser headers to avoid blocking

🧹 Cleans currency values (e.g. 54,790 → 54790)

⚠️ Handles missing HTML elements gracefully

📄 Beginner-friendly and well-structured code

🔧 Easily extendable for alerts or automation

🛠️ Tech Stack

Python 3

Requests

BeautifulSoup (bs4)

📂 Project Structure
amazon-price-tracker/
│
├── main.py              # Main scraping logic
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation

📦 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/amazon-price-tracker.git
cd amazon-price-tracker

2️⃣ Create a Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Usage

Open main.py

Replace the Amazon product URL with your desired product

Run the script:

python main.py


The script will:

Fetch the product page

Extract the price

Clean and convert it into a numeric format

🧠 Key Concepts Learned

Web scraping with BeautifulSoup

Using User-Agent headers to bypass bot protection

Handling dynamic HTML and missing elements

Cleaning and converting string data to numeric types

Debugging NoneType and encoding errors

⚠️ Common Issues & Solutions
❌ NoneType object has no attribute get_text

✔️ Amazon frequently changes HTML class names
✔️ Always check if an element exists before accessing .text

❌ UnicodeEncodeError

✔️ Use UTF-8 encoding when writing files
✔️ Avoid platform-specific default encodings

📌 Important Note

⚠️ This project is for educational purposes only.
Scraping Amazon may violate their Terms of Service if misused.
Avoid excessive requests and do not deploy this for commercial use.


⭐ If you found this project useful, feel free to star the repository!
