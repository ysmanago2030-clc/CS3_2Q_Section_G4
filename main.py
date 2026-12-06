# Jonas C. Miranda of 9 - Arayat

from manago import Playlist
from maniquis import Song

playlist = Playlist("the playlist title doesn't get printed so i can type this here :)")
choice = ""
print("Welcome to your playlist!")
while True:
    choice = input("What would you like to do?\n(Add, Get by Title, Get All, Remove by Title, Exit, Count): ").lower().strip()
    if choice == "add":
        title = input("Title: ").strip()
        artist = input("Artist: ").strip()
        album = input("Album: ").strip()
        duration = input("Duration: ").strip()
        genre = input("Genre: ").strip()
        song = Song(title, artist, album, duration, genre)
        if playlist.add(song):
            print("Song added.")
        else:
            print("The song was not added due to error.")
        
    elif choice == "get by title":
        title = input("What song would you like to get: ").lower().strip()
        song = playlist.getByTitle(title)
        if song: print(song)
        else: print("That song isn't in the playlist.")
        
    elif choice == "get all":
        songs = playlist.getAll()
        if not songs: print("The playlist is empty.")
        else:
            for song in songs:
                print(song)
        
    elif choice == "remove by title":
        title = input("What song would you like to remove: ").strip()
        if playlist.removeByTitle(title):
            print("Song removed.")
        else: print("That song isn't in the playlist.")
        
    elif choice == "count":
        count = playlist.count()
        if count != 0:
            print(f"The playlist has {count} songs.")
        else: print("The playlist is empty.")
        
    elif choice == "exit":
        break
    else: print("Please input from the choices.")
