class Song:
    def __init__(self,performer,title,album,year):
        self.performer = performer
        self.title = title
        self.album = album
        self.year = year

    def __str__(self):
        return f"Performer: {self.performer} \n Title: {self.title} \n Album: {self.album} \n Year: {self.year} \n"

HDBAH = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)
Bohrhap = Song("Queen", "Bohemian Rhapsody", "A Night at the opera", 1975)

print(HDBAH)
print(Bohrhap)