class Kniha:
    def __init__(self, id_book, title, genre):
        self.id_book = id_book
        self.title = title
        self.genre = genre

    def __str__(self):
        return f"{self.title} ({self.genre})"