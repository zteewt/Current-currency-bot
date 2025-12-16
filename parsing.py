import requests
from bs4 import BeautifulSoup

def parsing():
    response = requests.get("https://www.cbr.ru/currency_base/daily/")

    soup = BeautifulSoup(response.text, 'html.parser')

    currency = 5
    currencys = soup.find_all(name='td')
    buf = [currencys[i:i + currency] for i in range(0, len(currencys), currency)]

    currency_arr = []
    for sublist in buf:
        text_sublist = [str(element.text.strip()) for element in sublist]
        currency_arr.append(text_sublist)

    return currency_arr

if __name__ == "__main__":
    print(parsing())