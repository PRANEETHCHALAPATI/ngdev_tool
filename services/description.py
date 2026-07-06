

def build_description(RESULTS, DEVICE, CATALOG_NAMES, CATALOG_URLS, JENKINS_URL):
    description = ""

    # Netflix widget 

    netflix_widgets = RESULTS.get("Netflix", [])

    if netflix_widgets:

        widget = netflix_widgets[0]
        widget_name = widget.split("/")[-1]
        widget_link = JENKINS_URL + "download/" + widget

        description += "|Application|*Netflix*|\n"
        description += f"|Device|{DEVICE}|\n"

        catalog_entries = []
        for catalog_name, catalog_url in zip(CATALOG_NAMES, CATALOG_URLS):
            catalog_entries.append(f"  [{catalog_name}|{catalog_url}]")

        catalog_cell = " \\\\ ".join(catalog_entries)
        
        description += f"|Catalog & Region|{catalog_cell}|\n"
        description += f"|Widget version|[{widget_name}|{widget_link}]|\n"
        description += "|Is this widget Dunfell/Kirkstone|*KIRKSTONE*|\n" 
        description += f"|Link to the widget|{widget_link}|\n\n\n"
        description += "\n\n\n\n\n"


    # Runtime widget (Cobalt)

    cobalt_widgets = RESULTS.get("Cobalt", [])

    if cobalt_widgets:

        widget = cobalt_widgets[0]
        widget_name = widget.split("/")[-1]
        widget_link = JENKINS_URL + "download/" + widget

        description += "Runtime widget\n\n"
        description += "|Application|*com.sky.cobalt*|\n"
        description += f"|Device|{DEVICE}|\n"

        catalog_entries = []
        for catalog_name, catalog_url in zip(CATALOG_NAMES, CATALOG_URLS):
            catalog_entries.append(f"  [{catalog_name}|{catalog_url}]")

        catalog_cell = " \\\\ ".join(catalog_entries)

        description += f"|Catalog & Region|{catalog_cell}|\n"
        description += f"|Widget version|[{widget_name}|{widget_link}]|\n"
        description += "|Is this widget Morty/Dunfell|*KIRKSTONE*|\n"
        description += f"|Link to the widget|{widget_link}|\n\n\n" 
        description += "\n\n\n\n\n"


    # Airplay  

    airplay_widgets = RESULTS.get("Airplay", [])

    if airplay_widgets:

        widget = airplay_widgets[0] 
        widget_name = widget.split("/")[-2]+"/"+widget.split("/")[-1]
        widget_link = JENKINS_URL + "download/" + widget

        description += "Airplay\n\n"
        description += "|Application|*Airplay*|\n"
        description += f"|Device|{DEVICE}|\n"

        catalog_entries = []
        for catalog_name, catalog_url in zip(CATALOG_NAMES, CATALOG_URLS):
            catalog_entries.append(f"  [{catalog_name}|{catalog_url}]")

        catalog_cell = " \\\\ ".join(catalog_entries)

        description += f"|Catalog & Region|{catalog_cell}|\n"
        description += f"|Widget version|[{widget_name}|{widget_link}]|\n"
        description += "|Is this widget Dunfell/Kirkstone|*KIRKSTONE*|\n"
        description += f"|Link to the widget|{widget_link}|\n"   


    # Application widgets
    for app in ["Prime", "Youtube_TV", "Youtube"]:

        widgets = RESULTS.get(app,[])
        if widgets:
            description += "Application widget\n\n"
            break 
        else:
            continue
    

    for app in ["Prime", "Youtube_TV", "Youtube"]:

        widgets = RESULTS.get(app, [])

        if widgets:
 
            widget = widgets[0]
            widget_name = widget.split("/")[-1]
            widget_link = JENKINS_URL + "download/" + widget

            description += f"|Application|*{app}*|\n"
            description += f"|Device|{DEVICE}|\n"

            catalog_entries = []
            for catalog_name, catalog_url in zip(CATALOG_NAMES, CATALOG_URLS):
                 catalog_entries.append(f"  [{catalog_name}|{catalog_url}]")

            catalog_cell = " \\\\ ".join(catalog_entries)

            description += f"|Catalog & Region|{catalog_cell}|\n"
            description += f"|Widget version|[{widget_name}|{widget_link}]|\n"
            description += "|Is this widget Dunfell/Kirkstone|*KIRKSTONE*|\n"
            description += f"|Link to the widget|{widget_link}|\n\n"

        description += "\n\n\n\n\n"
    
    return description