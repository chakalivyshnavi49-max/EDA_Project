import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt

# Empty list to store data
data = []

# Scrape multiple pages
for page in range(1, 11):
    url = f"http://quotes.toscrape.com/page/{page}/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text

        tags = quote.find_all("a", class_="tag")
        tag_list = [tag.text for tag in tags]

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tag_list)
        })

# Convert to DataFrame
df = pd.DataFrame(data)

# Check rows and columns
print(df.shape)

# Save to Excel
df.to_excel("quotes_data.xlsx", index=False)
print("Excel file saved successfully!")

# Count top 10 authors
author_counts = df["Author"].value_counts().head(10)

# Plot bar chart
author_counts.plot(kind="bar", figsize=(8, 5))
plt.title("Top 10 Authors")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()