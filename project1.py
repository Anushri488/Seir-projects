import sys
import requests
from bs4 import BeautifulSoup

if len(sys.argv) < 2:
    print("Please provide a URL.")
else:
    url = sys.argv[1]

    response = requests.get(url)
    html = response.text

    soup = BeautifulSoup(html, "html.parser")

    #Title 
    if soup.title:
        print(soup.title.get_text().strip())
    else:
        print("No title found")

    #  Body text 
    if soup.body:
        body_text = soup.body.get_text(separator="\n").strip()
        print(body_text)
    else:
        print("No body content found")

    # Links 
    links = soup.find_all("a")
    for link in links:
        href = link.get("href")
        if href:
            print(href)