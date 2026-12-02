
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def display(self):
        print("Movie Name:", self.movie_name)
        print("Theatre:", self.theatre)
        print("Seat Number:", self.seat_number)
        print()


ticket1 = MovieTicket("Avatar", "PVR", "A1")
ticket2 = MovieTicket("Leo", "INOX", "B2")
ticket3 = MovieTicket("Pushpa 2", "Cinepolis", "C3")

print("Ticket 1")
ticket1.display()

print("Ticket 2")
ticket2.display()

print("Ticket 3")
ticket3.display()
