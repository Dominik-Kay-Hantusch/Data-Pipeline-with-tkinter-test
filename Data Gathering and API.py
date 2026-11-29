import pandas as pd
import os
import requests
import sys
from bs4 import BeautifulSoup
from IPython.display import display
import subprocess

target_ordner = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(target_ordner, "staedte.csv")
script2_path = os.path.join(target_ordner, "wetter_api.py")

while True:
    print()
    print("Please enter a german cities name (or just write 'exit'):" )
    print()
    cities_1 = input()
    cities_1 = cities_1.capitalize()


#Duplicate Protection
    if os.path.exists(file_path):
      vorhandene_df = pd.read_csv(file_path)
      if cities_1.lower() in vorhandene_df["city"].str.lower().values:
        print(f"{cities_1} is already logged. Try again.")
        continue


#Loop-break
    if cities_1.lower() == "exit":
     break

    url = f"https://de.wikipedia.org/wiki/{cities_1}"
    lat = "NULL"
    lon = "NULL"

    headers = {"User-Agent": "Chrome/126.0.0.0"}
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")


#latitude & longitude
        lat_tag = soup.find("span", class_="latitude")
        lon_tag = soup.find("span", class_="longitude")
        if lat_tag and lon_tag:
            lat = lat_tag.text
            lon = lon_tag.text

    if lat == "NULL" or lon == "NULL":
       print()
       print("Something went wrong. Couldn't gather the latitude and/or longitude of target city.")
       print()
       print("Please try again.")
       print()
       continue

    print()
    print(lat)
    print(lon)
    print()

    latlon = pd.DataFrame(
                            {
                                "city": [cities_1],
                                "latitude": [lat], 
                                "longitude": [lon]
                            }
    )   

    display(latlon)

#CSV Creation/Edit
    os.path.exists(file_path)
    if os.path.exists(file_path) == True:
       latlon.to_csv(file_path, mode = "a", index = False, encoding = "utf-8", header = False) 
       print(f"Aktueller Speicherort: {file_path}")
    elif os.path.exists(file_path) == False:
       latlon.to_csv(file_path, mode = "a", index = False, encoding = "utf-8", header = True) 
       print(f"Aktueller Speicherort: {file_path}")
    else:
       print("Failure. Error regarding functionality of staedte.csv. Please check manually!")
       print(f"Aktueller Speicherort: {file_path}")
       continue
    
#Subprocess Execution
    if lat != "NULL" and lon != "NULL":
        subprocess.run([sys.executable, script2_path, cities_1, str(lat), str(lon)], check=True)
    else:
       print()
       print("Something went wrong. Couldn't gather the latitude and/or longitude of target city.")
       print()
       print("Please try again.")
       print()
       continue