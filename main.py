import requests
from bs4 import BeautifulSoup

URL = "https://www.narohaz.top/"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    response = requests.get(url=URL, headers=headers)
    html = response.text
    with open('html.html', 'wb') as f:
        f.write(response.content)
    print(html)
    soup = BeautifulSoup(html, 'lxml')
    urls = soup.find_all('a')
    # for url in urls:
    #     print(url['href'])