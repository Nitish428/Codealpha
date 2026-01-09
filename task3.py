import requests
import re

def scrape_title(url, output_file):
    response = requests.get(url)
    html = response.text

    title = re.search(r"<title>(.*?)</title>", html)
    title_text = title.group(1) if title else "No title found"

    with open(output_file, "w") as f:
        f.write("Page Title: " + title_text)

    print("Title saved!")

# Example:
scrape_title("https://www.w3schools.com", "title.txt")
