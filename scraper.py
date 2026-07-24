import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json



BASE_URL = "https://safexsolutions.com/"



visited = set()

pages = []



def clean_text(text):

    return " ".join(
        text.split()
    )



def get_links(url):

    links = []


    try:

        response = requests.get(
            url,
            timeout=10
        )


        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )


        for a in soup.find_all(
            "a",
            href=True
        ):

            link = urljoin(
                BASE_URL,
                a["href"]
            )


            if urlparse(link).netloc == urlparse(BASE_URL).netloc:

                if link not in visited:

                    links.append(link)



    except Exception as e:

        print(
            "Link error:",
            e
        )


    return links





def crawl(url):

    if url in visited:

        return



    visited.add(url)


    print(
        "Scraping:",
        url
    )


    try:


        response = requests.get(
            url,
            timeout=10
        )


        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )



        for tag in soup(
            [
                "script",
                "style",
                "header",
                "footer",
                "nav"
            ]
        ):

            tag.decompose()



        text = clean_text(
            soup.get_text()
        )



        if len(text) > 100:


            pages.append(
                {
                    "url": url,
                    "content": text
                }
            )



        for link in get_links(url):

            crawl(link)



    except Exception as e:

        print(
            "Error:",
            e
        )





crawl(
    BASE_URL
)



with open(
    "data/safex_data.json",
    "w",
    encoding="utf-8"
) as file:


    json.dump(
        pages,
        file,
        indent=4,
        ensure_ascii=False
    )



print("===================")

print(
    "Scraping completed"
)

print(
    "Pages collected:",
    len(pages)
)

print("===================")