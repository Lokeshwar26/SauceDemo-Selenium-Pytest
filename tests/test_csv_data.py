import csv
from pathlib import Path

file_path=Path(__file__).parent/"login_data.csv"
print(file_path)
def test_csv_file_path():
    print(file_path)
    assert file_path.exists()
def test_read_csv_as_dictionary():
    with open(file_path, "r") as file:
        data = csv.DictReader(file)

        for row in data:
            print(row["username"])
            print(row["password"])
            print(row["expected_result"])