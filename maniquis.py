#Francio Xian G. Maniquis from 9-Arayat
class Song:
    def __init__(self, title: str, artist: str, album: str, duration: str, genre: str):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.genre = genre

    def __str__(self):
        return f"{self.title} - {self.artist} ({self.album}, {self.duration}, {self.genre})"

