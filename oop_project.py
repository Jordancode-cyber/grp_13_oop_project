
class Admin:
    def __init__(self, name, active=True):
        if name == "":
            raise ValueError("Please provide admin name.")
        self.__name = name
        self.__active = active

    def get_name(self):
        return self.__name

    def get_active(self):
        return self.__active

class Voter:
    def __init__(self, voter_id, verified=True):
        if voter_id == "":
            raise ValueError("Please provide voter ID.")
        self.__voter_id = voter_id
        self.__verified = verified
    def get_voter_id(self):
        return self.__voter_id
    def get_verified(self):
        return self.__verified
      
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
main

