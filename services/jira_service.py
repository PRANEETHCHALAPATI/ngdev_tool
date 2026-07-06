import requests
import json
import time
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager



JIRA_URL = "https://www.stb.bskyb.com/jira" 


# Required Jira fields extracted from template ticket
TEMPLATE_FIELDS = {
    "project": {"key": "NGDEV"},
    "issuetype": {"id": "3"},
    "components": [{"id": "16270"}],   # Widget Publish
    "priority": {"id": "5"}            # Very High
}



def generate_due_date():

    due = datetime.today()
    return due.strftime("%Y-%m-%d")



def login(logs):

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.get(JIRA_URL)

    print("\nJIRA Login through SSO")
    logs.log("\nJIRA Login through SSO")

    while "Dashboard" not in driver.title:
        time.sleep(2)

    return driver


def create_session(driver):

    session = requests.Session()

    for cookie in driver.get_cookies():
        session.cookies.set(
            cookie["name"],
            cookie["value"],
            domain=cookie.get("domain"),
            path=cookie.get("path")
        )

    return session 

def build_summary(devices, catalog, widgets):

    return (
        f"[RDK-E ][{', '.join(devices)}] Release {', '.join(widgets)} on "
        f"{catalog} catalogue"
    )


def create_jira_ticket(session, description,logs,summary):


    due_date = generate_due_date() 

    #assignee_mailid = assignee + "@apac.comcast.com"

    payload = {
        "fields": {
            **TEMPLATE_FIELDS,
            "summary": summary,
            "description": description,
            "duedate": due_date,
            "labels": ["ngdevautomationtool"],
            #"assignee": {"name": assignee_mailid}  # Jira Assignee field
        }
    } 

    headers = {
        "Content-Type": "application/json",
        "X-Atlassian-Token": "no-check"
    }

    print("\nCreating Jira ticket...")
    logs.log("\nCreating Jira ticket...")
    response = session.post(
        f"{JIRA_URL}/rest/api/2/issue",
        headers=headers,
        json=payload
    )

    print("\nCreate Status:", response.status_code)
    logs.log(f"\nCreate Status: {response.status_code}")

    try:
        print(json.dumps(response.json(), indent=2))
        logs.log(f"\n{json.dumps(response.json(), indent=2)}")

    except:
        print(response.text)
        logs.log(f"\n{response.text}")
    return response