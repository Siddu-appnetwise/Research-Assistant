import requests

def search_web(query):
    url = f"https://api.duckduckgo.com/?q={query}&format=json"
    response = requests.get(url)
    data = response.json()
    return data.get("AbstractText", "No results found.")

def save_to_file(filename, content):
    with open(f"output/{filename}", "w", encoding="utf-8") as f:
        f.write(content)
    return "File saved successfully."
