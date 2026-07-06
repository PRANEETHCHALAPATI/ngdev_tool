import requests 

JIRA_URL = "https://www.stb.bskyb.com/jira" 

def get_widget_links(results,jenkins_url): 

    widget_links = []
    
    for app in list(results.keys()):

        widgets = results.get(app, [])

        if widgets: 

            widget = widgets[0]

            widget_name = widget.split("/")[-1]
            
            widget_link = jenkins_url + "download/" + widget 
                
            widget_links.append((widget_name, widget_link)) 
    return widget_links

        


def download_widget_file(widget_name,widget_link,user,token,save_path,logs):

    response = requests.get(widget_link,auth=(user,token),stream=True) 

    if response.status_code == 200: 

        print(f"\nDownloading {widget_name}...")
        logs.log(f"\nDownloading {widget_name}...")

        with open(save_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"\nFile downloaded successfully and saved to {save_path}")
        logs.log(f"\nFile downloaded successfully and saved to {save_path}")

        return True 
    
    else:

        print(f"\nFailed to download {widget_name}. Status code: {response.status_code}")
        logs.log(f"\nFailed to download {widget_name}. Status code: {response.status_code}")

        return False  

def attach_file_to_jira(session, issue_key, file_path,widget_name,logs):
    
    url = f"{JIRA_URL}/rest/api/2/issue/{issue_key}/attachments"   

    headers = {
        "X-Atlassian-Token": "no-check"
        }  
    
    files = {
        'file' : open(file_path, 'rb')
    } 

    print(f"\nAttaching file {widget_name}...")
    logs.log(f"\nAttaching file {widget_name}...")

    
    response = session.post(url, headers=headers, files=files)  

    if response.status_code == 200:

        print(f"\nFile {widget_name} attached successfully") 
        logs.log(f"\nFile {widget_name} attached successfully") 
    
    else:
        print(f"\nFailed to attach {widget_name} Status code: {response.status_code}")
        logs.log(f"\nFailed to attach {widget_name} Status code: {response.status_code}") 
    
    return response






