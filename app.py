import customtkinter as ctk
import os

from ui.login_page import LoginPage
from ui.main_page import MainPage
from ui.logs_page import LogsPage

from services.csv_loader import load_mapping, get_row, build_catalog_url, get_device ,get_applicable_widgets ,get_applicable_devices,get_builds,get_build_name,get_available_catalogs
from services.jenkins_scanner import scan_jenkins
from services.description import build_description
from services.jira_service import login, create_session, create_jira_ticket , build_summary 

from services.attach_files import get_widget_links, download_widget_file, attach_file_to_jira 

current_dir = os.getcwd()

class App(ctk.CTk):

    def __init__(self):

        super().__init__()
        self.geometry("1000x700")
        self.title("NGDEV Automation Tool") 
        self.show_login()

    def clear(self):

        for w in self.winfo_children():
            w.destroy()

    def show_login(self):

        self.clear()
        LoginPage(self, self.login_done)

    def login_done(self, user, token):

        self.user = user
        self.token = token
        self.show_main()

    def show_main(self):

        self.clear()

        df  = load_mapping()

        builds = get_builds(df)

        catalogs = get_available_catalogs(df)

        widgets = ["Youtube_TV", "Netflix", "Prime", "Cobalt", "Youtube", "Airplay" , "Miracast"]

        MainPage(self, builds, catalogs, widgets,self.run)

    def run(self, builds, catalogs, widgets_selected, attach_widgets):

        self.clear()
        logs = LogsPage(self)

        self.all_tickets = []

        df = load_mapping()
        driver = login(logs)
        session = create_session(driver)

        for build, number in builds:

            row = get_row(df, build) 

            build_name = get_build_name(row)

            device = get_device(row) 

            applicable_widgets = get_applicable_widgets(row) 

            widgets = [w for w in widgets_selected if w in applicable_widgets]

            devices = get_applicable_devices(row)

            url = "https://rdkjenkins-e.stb.r53.xcal.tv/jenkins/job/"+ build_name.strip() +"/"+number.strip()+"/s3/"
     
            results = scan_jenkins(url, self.user, self.token, widgets,logs,row) 

            widget_links = get_widget_links(results, url)

            for catalog in catalogs:

                print(f"\nProcessing {build_name} {catalog}...")
                logs.log(f"\nProcessing {build_name} {catalog}...")

                catalog_urls = build_catalog_url(row, catalog)  

                if catalog_urls == "NA":
                    print(f"\nNo catalog URLS for {catalog} in build {build_name}. Skipping...")
                    logs.log(f"\nNo catalog URLS for {catalog} in build {build_name}. Skipping...")
                    continue

                catalog_names = [url.split("/")[-2] for url in catalog_urls]

                description = build_description(
                    results,
                    device,
                    catalog_names,
                    catalog_urls,
                    url
                )
                
                summary = build_summary(devices, catalog, widgets)
                
                response = create_jira_ticket(session,description,logs,summary) 

                jira_ticket = "https://www.stb.bskyb.com/jira/browse/"+response.json().get("key")

                self.all_tickets.append(jira_ticket) 

                print(f"\nCreated Jira ticket: {jira_ticket}") 
                logs.log(f"\nCreated Jira ticket: {jira_ticket}")  

                if attach_widgets:
                    
                    print(f"\nAttaching files to {jira_ticket}...") 
                    logs.log(f"\nAttaching files to {jira_ticket}...") 

                    for widget_name, widget_link in widget_links:
                        
                        save_path = os.path.join(current_dir, widget_name)

                        if download_widget_file(widget_name,widget_link, self.user, self.token, save_path,logs):
                            
                            attach_file_to_jira(session, response.json().get("id"), save_path, widget_name, logs)

                            os.remove(save_path)

        
        logs.log("\n\n\nAll done! Created tickets:")
        print("\n\n\nAll done! Created tickets:")
        
        for ticket in self.all_tickets:
            logs.log(f"{ticket}")
            logs.add_ticket_link(ticket)
            print(f"{ticket}")
        driver.quit()

if __name__ == "__main__":


    app = App()
    app.mainloop()
