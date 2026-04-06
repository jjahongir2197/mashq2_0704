class Movie:
    def __init__(self, title):
        self.title = title
        self.ratings = []

    def add_rating(self, rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)

    def average_rating(self):
        if len(self.ratings) == 0:
            return 0
        return sum(self.ratings) / len(self.ratings)

    def get_info(self):
        return f"{self.title} | Reyting: {self.average_rating()}"


class Cinema:
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

    def show_movies(self):
        print("\nKinolar:")
        for m in self.movies:
            print(m.get_info())


def run_cinema():
    cinema = Cinema()

    m1 = Movie("Avatar")
    m2 = Movie("Titanic")

    cinema.add_movie(m1)
    cinema.add_movie(m2)

    m1.add_rating(5)
    m1.add_rating(4)

    m2.add_rating(3)
    m2.add_rating(5)

    cinema.show_movies()


run_cinema()
