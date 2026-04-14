import pandas as pd

data = pd.read_csv('bookToScrape.csv')

data["Price"] = data["Price"].str.replace("£","").astype(float)
ratingMap = {"One":1 , "Two":2 , "Three":3 , "Four":4 , "Five":5 }
data["Rating"] = data["Rating"].map(ratingMap)
print("data cleaned and saved to books_clean.xlsx")

data.to_excel('books_clean.xlsx',index=False)