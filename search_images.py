import urllib.request
import json

def search_unsplash(query):
    url = f"https://unsplash.com/napi/search/photos?query={query}&per_page=1"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        response = urllib.request.urlopen(req)
        data = json.loads(response.read().decode('utf-8'))
        if data['results']:
            return data['results'][0]['id']
    except Exception as e:
        print(f"Error for {query}: {e}")
    return None

queries = [
    "web development", "ui ux design", "mobile app", "social media marketing",
    "music festival crowd", "modern luxury real estate", "modern hospital clinic",
    "healthy food delivery", "premium interior design", "truffle gourmet food",
    "commercial printing press"
]

for q in queries:
    print(f"{q}: {search_unsplash(q.replace(' ', '%20'))}")
