import requests


def main():
    res = requests.get('https://localhost:443')
    print(res)


main()
