#Yuan Miguel S. Manago of 9 - Arayat


class Playlist:

    def __init__(self, name: str):
        self.__name = name
        self.__songs = []

    @property
    def name(self):
        return self.__name

    @property
    def songs(self):
        return list(self.__songs)

    def add(self, song):
        self.__songs.append(song)

    def getByTitle(self, title: str):
        for song in self.__songs:
            if song.title.strip().lower() == title.strip().lower():
                return song
        return None

    def getAll(self):
        return list(self.__songs)

    def removeByTitle(self, title: str):
        for song in self.__songs:
            if song.title.strip().lower() == title.strip().lower():
                self.__songs.remove(song)
                return True
        return False

    def count(self):
        return len(self.__songs)
