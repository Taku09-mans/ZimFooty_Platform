import requests
from bs4 import BeautifulSoup
import csv  # NEW: Bring in the tool to write files

print("Starting the ZimFooty Scraper...")

url = "https://en.wikipedia.org/wiki/Zimbabwe_Premier_Soccer_League"

headers = {
    "User-Agent": "ZimFooty_Data_Platform/1.0 (Takunda Mandizvidza; University of Zimbabwe Research; takunda@student.uz.ac.zw) based on Python/Requests"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print("Successfully connected! Hunting for tables...\n")
    soup = BeautifulSoup(response.text, 'html.parser')

    # 1. Find the first main data table on the page (Wikipedia uses the class 'wikitable')
    target_table = soup.find('table', class_='wikitable')

    # 2. Prepare to open a new file called 'zpsl_history.csv' in 'write' mode ('w')
    # newline='' prevents weird blank lines between our data
    with open('zpsl_history.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)

        # 3. Get all the rows (<tr> stands for Table Row) in that table
        rows = target_table.find_all('tr')

        # 4. Loop through every row
        for row in rows:
            # Inside each row, find all the headers (<th>) OR data cells (<td>)
            cells = row.find_all(['th', 'td'])

            # Clean up the text for each cell and put it in a list
            clean_row_data = [cell.text.strip() for cell in cells]

            # Write that cleaned list directly into our new CSV file
            writer.writerow(clean_row_data)

    print("SUCCESS! Data has been extracted and saved to 'zpsl_history.csv'")

else:
    print(f"Failed to connect. Error {response.status_code}")