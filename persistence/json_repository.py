import json


class JsonRepository:
    def __init__(self, file_path: str):
        self._file_path = file_path

    def save(self, house):
        with open(self._file_path, "w") as file:
            json.dump(house.to_dict(), file, indent=4)

    def load(self):
        with open(self._file_path, "r") as file:
            return json.load(file)