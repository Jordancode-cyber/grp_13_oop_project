
class VotingPlatform:
    def __init__(self, admin):
        self.__admin = admin
        self.__voters = []
        self.__sessions = []

    def register_voter(self, voter, admin):
        if admin != self.__admin or admin.get_active() == False:
            print("Access denied. Only the active admin can register voters.")
            return False
        for registered in self.__voters:
            if registered.get_voter_id() == voter.get_voter_id():
                print("Voter ID already registered.")
                return False
        self.__voters.append(voter)
        print("Registered voter:", voter.get_name())
        return True

    def add_session(self, session, admin):
        if admin != self.__admin or admin.get_active() == False:
            print("Access denied. Only the active admin can add a session.")
            return False
        if session.get_admin() != admin:
            print("Session must belong to the platform administrator.")
            return False
        if session in self.__sessions:
            print("Session is already registered.")
            return False
        self.__sessions.append(session)
        print("Added session:", session.get_title())
        return True

    def submit_vote(self, session, voter, choice):
        if session not in self.__sessions:
            print("Session is not registered.")
            return False
        if voter not in self.__voters:
            print("Voter is not registered.")
            return False
        return session.cast_vote(voter, choice)

    # Polymorphism: the same call works for Election and OpinionPoll.
    def show_results(self):
        for session in self.__sessions:
            session.get_results()

     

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


class VotingSession:
    def __init__(self, title, option1, option2, admin):
        if title == "":
            raise ValueError("Please enter a session title.")
        if option1 == "" or option2 == "":
            raise ValueError("Both choices must be provided.")
        if option1 == option2:
            raise ValueError("The two choices must be different.")

        self.__title = title
        self.__option1 = option1
        self.__option2 = option2
        self.__admin = admin
        self.__ststus = SessionStatus.DRAFT
        self.__ballot = []
        self.__voted = []

        def get_title(self):
            return self.__title

        def get_status(self):
            return self.__ststus

        def get_status(self):
            return self.__admin

        def show_options(self):
            print(self.__titile)
            print("1." self._option1)
            print("2." self._option2)



        def open_session(self, admin):
            if admin != self.__admin or admin.get_active() == False:
                print ("Access denied. Only the assigned active admin can open a session.")
                return False
            if self.__status != SessionStatus.DRAFT:
                print("Only a draft session can be opened.")
                return False
            self.__ststus = SessionStatus.OPEN
            print(self.__title, "is now open.")
            return True

        def close_session(self, sdmin):
            if admin != self.__admin or admin.get_active() == False:
                print("Access denied. Only the assigned activeadmin can close a session.")
                return False
            if self.__status != SessionStatus.OPEN:
                print("Only an open session can be closed.")
                return False
            self.__ststus = SessionStatus.CLOSED
            print(self.__title, "is now closed.")
            return True

        

        def cast_vote(self, voter, choice):
            if self.__ststus != SessionStatus.OPEN:
                print("Voting is not open.")
                return False
            if voter.get_verufied() == False:
                print("only verified voters can participate.")
                return False

            voter_id = voter.get_voter_id()
            if voter_id in self.__voted:
                print("You have already voted in this session.")
                return False
            if choice != 1 and choice != 2:
                print("Invalid choice. Select 1 or 2.")
                return True

            ballot = Ballot(choice)
            self.__ballot.append(ballot)
            self.__voted.append(voter_id)
            print("Thank you for participating!")
            return True

        

        def _count_votes(self, choice):
            total = 0
            for ballot in self.__ballot:
                if ballot.get_choice() == choice:
                    total = total + 1
            return total


        def get_result(self):
            print(self.__title)
            print(self._opyion1, ":", self._count_votes(1))
            print(self._option2, ":", self._count_votes(2))   
            return True 

class VotingPlatform:
    def __init__(self, admin):
        self.__admin = admin
        self.__voters = []
        self.__sessions = []

    def register_voter(self, voter, admin):
        if admin != self.__admin or admin.get_active() == False:
            print("Access denied. Only the active admin can register voters.")
            return False
        for registered in self.__voters:
            if registered.get_voter_id() == voter.get_voter_id():
                print("Voter ID already registered.")
                return False
        self.__voters.append(voter)
        print("Registered voter:", voter.get_name())
        return True

    def add_session(self, session, admin):
        if admin != self.__admin or admin.get_active() == False:
            print("Access denied. Only the active admin can add a session.")
            return False
        if session.get_admin() != admin:
            print("Session must belong to the platform administrator.")
            return False
        if session in self.__sessions:
            print("Session is already registered.")
            return False
        self.__sessions.append(session)
        print("Added session:", session.get_title())
        return True

    def submit_vote(self, session, voter, choice):
        if session not in self.__sessions:
            print("Session is not registered.")
            return False
        if voter not in self.__voters:
            print("Voter is not registered.")
            return False
        return session.cast_vote(voter, choice)

    # Polymorphism: the same call works for Election and OpinionPoll.
    def show_results(self):
        for session in self.__sessions:
            session.get_results()

     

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


class VotingSession:
    def __init__(self, title, option1, option2, admin):
        if title == "":
            raise ValueError("Please enter a session title.")
        if option1 == "" or option2 == "":
            raise ValueError("Both choices must be provided.")
        if option1 == option2:
            raise ValueError("The two choices must be different.")

        self.__title = title
        self.__option1 = option1
        self.__option2 = option2
        self.__admin = admin
        self.__ststus = SessionStatus.DRAFT
        self.__ballot = []
        self.__voted = []

        def get_title(self):
            return self.__title

        def get_status(self):
            return self.__ststus

        def get_status(self):
            return self.__admin

        def show_options(self):
            print(self.__titile)
            print("1." self._option1)
            print("2." self._option2)



        def open_session(self, admin):
            if admin != self.__admin or admin.get_active() == False:
                print ("Access denied. Only the assigned active admin can open a session.")
                return False
            if self.__status != SessionStatus.DRAFT:
                print("Only a draft session can be opened.")
                return False
            self.__ststus = SessionStatus.OPEN
            print(self.__title, "is now open.")
            return True

        def close_session(self, sdmin):
            if admin != self.__admin or admin.get_active() == False:
                print("Access denied. Only the assigned activeadmin can close a session.")
                return False
            if self.__status != SessionStatus.OPEN:
                print("Only an open session can be closed.")
                return False
            self.__ststus = SessionStatus.CLOSED
            print(self.__title, "is now closed.")
            return True

        

        def cast_vote(self, voter, choice):
            if self.__ststus != SessionStatus.OPEN:
                print("Voting is not open.")
                return False
            if voter.get_verufied() == False:
                print("only verified voters can participate.")
                return False

            voter_id = voter.get_voter_id()
            if voter_id in self.__voted:
                print("You have already voted in this session.")
                return False
            if choice != 1 and choice != 2:
                print("Invalid choice. Select 1 or 2.")
                return True

            ballot = Ballot(choice)
            self.__ballot.append(ballot)
            self.__voted.append(voter_id)
            print("Thank you for participating!")
            return True

        

        def _count_votes(self, choice):
            total = 0
            for ballot in self.__ballot:
                if ballot.get_choice() == choice:
                    total = total + 1
            return total


        def get_result(self):
            print(self.__title)
            print(self._opyion1, ":", self._count_votes(1))
            print(self._option2, ":", self._count_votes(2))   
            return True 

