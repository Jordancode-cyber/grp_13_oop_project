class SessionStatus:
    DRAFT ="DRAFT"
    OPEN = "OPEN"
    CLOSED = "CLOSED"
class Ballot:
    def __init__(self, choice):
        if choice != 1 and choice != 2:
            raise ValueError("A ballot must contain choice 1 or 2")
        self.__choice = choice
    def get_choice(self):
        return self.__choice
