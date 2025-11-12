import requests
import csv_file


def read_to_email(topic):
    """get news content from API end point"""

    url = f"https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey=c1716e221d2940dc80b2859a3f8565f4"
    response = requests.get(url=url, verify=False)
    response = response.json()

    body = ""

    if response["status"] == "ok":
        for article in response["articles"][:20]:
            if article["title"] and article["description"] :
                body += "Title: " + article["title"] + "\n" + "Description: " + article["description"] + 2*"\n"
        return body    


def read_to_web(topic):
    response = requests.get(url = f"https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey=c1716e221d2940dc80b2859a3f8565f4", verify=False)
    response = response.json()

    title = []; description = [];

    if response["status"] == "ok":
        for article in response["articles"][:3]:
            if article["title"] and article["description"]:
                title.append(article["title"])
                description.append(article["description"])
        print(f"read title are {title} \n read description are {description}")
    else:
        print(f"failed in reading the API with status code: {response.status_code}")
    return title, description


def read_to_csv(topic):
    """read the API news and write into csv file"""

    url = f"https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey=c1716e221d2940dc80b2859a3f8565f4"
    response = requests.get(url=url, verify=False)
    response = response.json()
    
    header = ["source.name", "author", "title", "description", "url", "urlToImage", "publishedAt"]
    data = []

    if response.get("status") == "ok":
        for article in response["articles"][:3]:
            row_data = []
            for column in header:
                if "." in column:
                    col1, col2 = column.split(".")
                    row_data.append(article[col1][col2])
                else:
                    row_data.append(article[column])
            data.append(row_data)
    
    print(data)
    result = csv_file.write_file(header=header, content=data)
    print(result)

def image_downloader(url):
    """downloads the image and write to the given location"""
    response = requests.get(url=url, verify=False)
    
    if response.status_code == 200:
        with open("Image.jpg", "wb") as file:
            file.write(response.content)
        print("wrote successfully")
    else:
        print(f"writing failed with status code: {response.status_code}")


if __name__ == "__main__":
    title, description = read_to_web("tesla")
    print(title)
    print(description)