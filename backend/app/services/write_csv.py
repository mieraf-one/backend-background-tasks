import csv


def write_csv(filename: str, data: list):
    with open(filename, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['name', 'sales', 'revenue'])
        writer.writeheader()
        writer.writerows(data)