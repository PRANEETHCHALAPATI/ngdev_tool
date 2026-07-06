import requests
from bs4 import BeautifulSoup
import json 
import re 

from services.csv_loader import get_WidgetFormat


def build_regex(format_string, widget):

    if widget.lower() in ["youtube", "youtube_tv","prime"]:
            
            pattern = re.escape(format_string)
            pattern = re.sub( r"\d+\\\.\d+\\\.\d+", lambda m: r"\d+\.\d+\.\d+", pattern)

            return f"^{pattern}$"
    else:
        
        format_string = re.sub(r"\d[\d\.]*\.wgt", "*.wgt", format_string)

        pattern = format_string.replace(".", r"\.")
        pattern = pattern.replace("*", r".*")

        return f"^{pattern}$"

def filter_widgets(results, row):

    filtered = {}

    for widget, paths in results.items():

        format_string = get_WidgetFormat(row, widget) 

        format_string = format_string.strip()
        
        regex_pattern = build_regex(format_string, widget)

        regex = re.compile(regex_pattern, re.IGNORECASE)

        valid = []

        for path in paths:
            
            if widget.lower() == "airplay":
                filename = path.split("/")[-2] + "/" + path.split("/")[-1]
                filename = filename.strip()
            else:
                filename = path.split("/")[-1]
                filename = filename.strip()

            if regex.match(filename): 

                valid.append(path)

        if valid:
            filtered[widget] = valid

    return filtered

def scan_jenkins(jenkins_url, user, token, widgets,logs,row): 

    url = jenkins_url.strip()
    
    print(f"Scanning Jenkins URL: {url}")
    logs.log(f"Scanning Jenkins URL: {url}")

    response = requests.get(url, auth=(user, token))
    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text()
    
    results = {w: [] for w in widgets} 

    for line in text.split("\n"):

        clean = line.strip()

        if not clean:
            continue

        for widget in widgets:
            
            if widget.lower() in clean.lower():
                
                if widget.lower() == "youtube" and "youtube_tv" in clean.lower():
                    continue  
                if widget.lower() == "airplay":
                    results[widget].append(clean[9:-13])
                else:
                    results[widget].append(clean[:-13])  
    
    results = filter_widgets(results, row)

    print(f"Scan complete. Found {sum(len(v) for v in results.values())} widgets.") 
    logs.log(f"Scan complete. Found {sum(len(v) for v in results.values())} widgets.")
    print(json.dumps(results, indent=2))
    logs.log(json.dumps(results, indent=2)) 

    
    return results