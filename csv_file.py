import csv

File_Path = "news.csv"

def write_file(header, content, filepath=File_Path):
    """ write the content to csv file 
        as per the given path
    """
    try:
        with open(filepath, "w") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(content)
        print("file has been successfully written!")
    except Exception as e:
        print("something went wrong!")