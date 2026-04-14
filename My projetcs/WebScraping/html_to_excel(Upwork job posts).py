from bs4 import BeautifulSoup
import pandas 
import argparse

parse = argparse.ArgumentParser(description="Scrape Upwork job listings from saved HTML files.")
parse.add_argument("--u" , type= str, required= True,  help="Enter url or filname to be scraped")
parse.add_argument("--p", type=int, default= 1, help= "Enter the number of pages to be scraped")
parse.add_argument("--o",type=str,default="output.xlsx",help="Enter the name of file to output to")
args = parse.parse_args()


dickList = []
try:
    # parsing code
    for i in range(1, args.p + 1):
        with open(args.u, 'r',encoding='utf-8-sig') as f:
            html = f.read()

        soup = BeautifulSoup(html, 'lxml')
        jobs = soup.find_all('article', class_="job-tile")
        jobType = None   # default value
        level = None  
        EstBudget = None
        estTime = None  # default value
            
        for job in jobs:
            jobDesc = job.find('p',class_='mb-0').get_text(separator=" ",strip=True)
            jobTitles = job.select("div.job-tile-header  a.air3-link")
            jobType = job.find('li',attrs={"data-test":"job-type-label"}).get_text(separator=" ",strip=True)
            level = job.find('li',          attrs={"data-test":"experience-level"}).get_text(separator=" ",strip=True)
            publisheDdate = job.find('small',attrs={"data-test":"job-pubilshed-date"}).get_text(separator=" ",strip=True )
            if jobType == "Fixed price":
                EstBudget = job.find('li',attrs={'data-test':'is-fixed-price'})
                if EstBudget != None:
                    EstBudget = EstBudget.get_text(separator=" ",strip=True)

            else:
                estTime = job.find('li',attrs={'data-test':'duration-label'})
                if estTime != None:
                    estTime = estTime.get_text(separator=" ",strip=True)

            dickList.append({
                "publisheDdate":publisheDdate,
                'jobTitles':jobTitles[0].get_text(separator=" ",strip=True),
                'jobType' : jobType,
                'level' : level,
                'EstBudget' : EstBudget,
                'estTime' : estTime,
                'JobDesc' : jobDesc
            })
            jobType = None   # default value
            level = None  
            EstBudget = None
            estTime = None 
except Exception as e:
    print(f"An error occurred: {e}")    
    raise

df = pandas.DataFrame(dickList)
import os
print(f"Saving file to: {os.path.abspath(args.o)}")
df.to_excel(args.o, index=False)
print("File saved successfully!")
