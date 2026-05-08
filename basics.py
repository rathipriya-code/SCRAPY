import requests, pandas
from bs4 import BeautifulSoup
import lxml
url = "https://www.scrapethissite.com/pages/simple/"
response = requests.get(url)
print(response.status_code)
soup = BeautifulSoup(response.content, 'lxml')
country_info = soup.find_all('div', class_='country')
countries = []
for country in country_info:
    name = country.find('h3', class_='country-name').text.strip()
    capital = country.find('span', class_='country-capital').text.strip()
    population = country.find('span', class_='country-population').text.strip()
    area = country.find('span', class_='country-area').text.strip()
    data = {'country-name': name, 'capital': capital, 'population': population, 'area': area}
    countries.append(data)
df = pandas.DataFrame(countries)
df.to_excel('countries-info.xlsx', index=False)