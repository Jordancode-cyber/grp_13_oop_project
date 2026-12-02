




































































class OpinionPoll(VotingSession):
    def __init__(self, title, option1, option2, admin, question):
        super().__init__(title, option1, option2, admin)
        if question == "":
            raise ValueError("Please provide a polling question.")
        self.__question = question

    def get_question(self):
        return self.__question
    def get_poll_results(self):
        if self.get_status() == SessionStatus.DRAFT:
            print("Poll has not yet started.")
            return False
        print("Question:", self.__question)
        super().get_poll_results()
        return True