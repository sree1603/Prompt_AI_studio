import json

from pathlib import Path

from config import MEMORY_FILE

from models import UserPreferences


class MemoryManager:

    def __init__(self):

        self.file = Path(MEMORY_FILE)

        self.initialize()

    ##################################################

    def initialize(self):

        self.file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.file.exists():

            self.save(
                UserPreferences()
            )

    ##################################################

    def load(self):

        with open(self.file, "r") as file:

            data = json.load(file)

        return UserPreferences(**data)

    ##################################################

    def save(
            self,
            preferences: UserPreferences
    ):

        with open(self.file, "w") as file:

            json.dump(

                preferences.to_dict(),

                file,

                indent=4

            )

    ##################################################

    def update(self,
               **kwargs):

        prefs = self.load()

        for key, value in kwargs.items():

            if hasattr(prefs, key):

                setattr(

                    prefs,

                    key,

                    value

                )

        self.save(prefs)

    ##################################################

    def reset(self):

        self.save(
            UserPreferences()
        )