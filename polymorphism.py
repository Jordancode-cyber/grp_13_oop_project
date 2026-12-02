class Election(VotingSession):
    def __init__(self, title, option1, option2, admin, position):
        super().__init__(title, option1, option2, admin)
        if position == "":
            raise ValueError("The election position cannot be empty.")
        self.__position = position

    def get_position(self):
        return self.__position

#Method overriding: results are available only after closing.
    def get_results(self):
        if self.get_status() != SessionStatus.CLOSED:
            print("Election results will be available after closing.")
            return False

        super().get_results()
        print("Position:", self.__position)

        votes1 = self._count_votes(1)
        votes2 = self._count_votes(2)

        if votes1 == 0 and votes2 == 0:
            print("No votes were cast.")
        elif votes1 > votes2: 
            print("Winner.", self._option1)
        else:
            print("Winner:", self._option2)


        return True
        