import requests
from bs4 import BeautifulSoup

def main():
    url = input('Please give copy and paste the url link here: ')
    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')

    for link in soup.find_all('a'):
        print(link.get('href'))


if __name__ == '__main__':
    main()


