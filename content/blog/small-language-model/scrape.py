from bs4 import BeautifulSoup
import requests

def scrape(url, sub):
    page = requests.get(url+sub)
    if page.status_code != 200:
        raise("error, bad status code")
    soup = BeautifulSoup(page.text, 'html.parser')
    pages = [x['href'] for x in soup.find_all('a') if len(x['href']) > len(sub) and x['href'][0:len(sub)] == sub]
    print(pages)

if __name__ == "__main__":
    scrape("http://robbielyman.com", "/blog/")
