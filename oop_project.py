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

class VotingSession:
    def __init__(self, title, option1, option2, admin):
        if title == "":
            raise ValueError("Please enter a session title.")
        if option1 == "" or option2 == "":
            raise ValueError("Both choices must be provided.")
        if option1 == option2:
            raise ValueError("The two choices must be different.")

        self.__title = title
        self._option1 = option1
        self._option2 = option2
        self.__admin = admin
        self.__status = SessionStatus.DRAFT
        self.__ballots = []
        self.__voted = []

    def get_title(self):
            return self.__title

    def get_status(self):
            return self.__status

    def get_admin(self):
            return self.__admin

    def show_options(self):
            print(self.__title)
            print("1.", self._option1)
            print("2.", self._option2)


    def open_session(self, admin):
        if admin != self.__admin or admin.get_active() == False:
                print ("Access denied. Only the assigned active admin can open a session.")
                return False
        if self.__status != SessionStatus.DRAFT:
                print("Only a draft session can be opened.")
                return False
        self.__status = SessionStatus.OPEN
        print(self.__title, "is now open.")
        return True

    def close_session(self, admin):
        if admin != self.__admin or admin.get_active() == False:
            print("Access denied. Only the assigned activeadmin can close a session.")
            return False
        if self.__status != SessionStatus.OPEN:
            print("Only an open session can be closed.")
            return False
        self.__status = SessionStatus.CLOSED
        print(self.__title, "is now closed.")
        return True      

    def cast_vote(self, voter, choice):
        if self.__status != SessionStatus.OPEN:
            print("Voting is not open.")
            return False
        if voter.get_verified() == False:
            print("Only verified voters can participate.")
            return False

        voter_id = voter.get_voter_id()
        if voter_id in self.__voted:
            print("You have already voted in this session.")
            return False
        if choice != 1 and choice != 2:
            print("Invalid choice. Select 1 or 2.")
            return False

        ballot = Ballot(choice)
        self.__ballots.append(ballot)
        self.__voted.append(voter_id)
        print("Thank you for participating!")
        return True

    def _count_votes(self, choice):
        total = 0
        for ballot in self.__ballots:
            if ballot.get_choice() == choice:
                total = total + 1
        return total

    def get_results(self):
        print(self.__title)
        print(self._option1, ":", self._count_votes(1))
        print(self._option2, ":", self._count_votes(2))
        return True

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

class OpinionPoll(VotingSession):
    def __init__(self, title, option1, option2, admin, question):
        super().__init__(title, option1, option2, admin)
        if question == "":
            raise ValueError("Please provide a polling question.")
        self.__question = question

    def get_question(self):
        return self.__question
    
    def get_results(self):
        if self.get_status() == SessionStatus.DRAFT:
            print("Poll has not yet started.")
            return False
        print("Question:", self.__question)
        super().get_results()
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
    
def check_result(test_name, actual, expected):
    if actual == expected:
        print("PASS:", test_name)
    else:
        print("FAIL:", test_name, "Expected:", expected, "Actual:", actual)


def main():
    print("GROUP 13 - CAMPUS VOTING AND POLLING SYSTEM")

    admin = Admin("Election Officer")
    other_admin = Admin("Another Officer")
    inactive_admin = Admin("Suspended Officer", active=False)
    platform = VotingPlatform(admin)

    # Tuned to match Voter(voter_id, verified=True)
    v1 = Voter("V01", verified=True)
    v2 = Voter("V02", verified=True)
    v3 = Voter("V03", verified=False)
    v4 = Voter("V04", verified=True)
    outsider = Voter("V05", verified=True)
    duplicate = Voter("V01", verified=True)

    election = Election("Guild Election", "Sarah", "John", admin, "President")
    poll = OpinionPoll(
        "Sports Poll", "Football", "Netball", admin, "Which sport do you prefer?"
    )
    rogue_election = Election("Chairman Election", "Fred", "Bosco", other_admin, "Chair")

#VOTER REGISTRATION
    print("\n Voter regitration and creation of voting sessions")
    check_result("Register V01", platform.register_voter(v1, admin), True)
    check_result("Register V02", platform.register_voter(v2, admin), True)
    check_result("Register V03 (unverified)", platform.register_voter(v3, admin), True)
    check_result("Register V04", platform.register_voter(v4, admin), True)
    check_result("Duplicate voter ID", platform.register_voter(duplicate, admin), False)
    check_result("Unauthorized registration", platform.register_voter(outsider, other_admin), False)
    check_result("Inactive admin registration", platform.register_voter(outsider, inactive_admin), False)
    check_result("Register election", platform.add_session(election, admin), True)
    check_result("Register poll", platform.add_session(poll, admin), True)
    check_result("Duplicate session", platform.add_session(poll, admin), False)
    check_result("Session owned by wrong admin", platform.add_session(rogue_election, admin), False)

#SESSION STATUS CHECKS
    print("\n Checks session status")
    check_result("New session is draft", election.get_status(), SessionStatus.DRAFT)
    check_result("Vote before opening", platform.submit_vote(election, v1, 1), False)
    check_result("Cannot close draft", election.close_session(admin), False)
    check_result("Unauthorized opening", election.open_session(other_admin), False)
    check_result("Poll results before opening", poll.get_results(), False)
    check_result("Open election", election.open_session(admin), True)
    check_result("Open poll", poll.open_session(admin), True)
    check_result("Cannot open twice", election.open_session(admin), False)
    check_result("Election is open", election.get_status(), SessionStatus.OPEN)

#VOTING AND POLLING SESSIONS
    print("\n Available voting and polling sessions")
    election.show_options()
    poll.show_options()

#VOTING DEMONSTRATION
    print("\n Voting Demonstration")
    check_result("V01 votes for Sarah", platform.submit_vote(election, v1, 1), True)
    check_result("Duplicate vote", platform.submit_vote(election, v1, 2), False)
    check_result("Invalid choice", platform.submit_vote(election, v2, 3), False)
    check_result("Unverified voter", platform.submit_vote(election, v3, 1), False)
    check_result("Unregistered voter", platform.submit_vote(election, outsider, 1), False)
    check_result("V02 votes for Sarah", platform.submit_vote(election, v2, 1), True)
    check_result("V04 votes for John", platform.submit_vote(election, v4, 2), True)
    check_result("V01 votes in poll (Netball)", platform.submit_vote(poll, v1, 2), True)
    check_result("V02 votes in poll (Football)", platform.submit_vote(poll, v2, 1), True)
    check_result("V04 votes in poll (Football)", platform.submit_vote(poll, v4, 1), True)

#LIVE DEMONSTRATION OF RESULTS
    print("\n Live results are now active")
    check_result("Election results hidden while open", election.get_results(), False)
    check_result("Poll results visible while open", poll.get_results(), True)

#CLOSING VOTING SESSIONS
    print("\n Closing voting Sessions")
    check_result("Unauthorized closing", election.close_session(other_admin), False)
    check_result("Close election", election.close_session(admin), True)
    check_result("Close poll", poll.close_session(admin), True)
    check_result("Election is closed", election.get_status(), SessionStatus.CLOSED)
    check_result("Cannot vote after closing", platform.submit_vote(election, v2, 2), False)
    check_result("Cannot reopen closed election", election.open_session(admin), False)

#DISPLAYING FINAL RESULTS
    print("\n Final voting results")
    platform.show_results()
    check_result("Sarah's votes", election._count_votes(1), 2)
    check_result("John's votes", election._count_votes(2), 1)
    check_result("Football votes", poll._count_votes(1), 2)
    check_result("Netball votes", poll._count_votes(2), 1)

#TESTING INVALID INPUTS
    print("\n Testing invalid inputs")
    for label, fn in [
        ("Empty Voter ID", lambda: Voter("")),
        ("Empty Admin Name", lambda: Admin("")),
        ("Invalid Ballot Choice", lambda: Ballot(3)),
        ("Identical Election Options", lambda: Election("Tie", "Same", "Same", admin, "VP")),
    ]:
        try:
            fn()
            check_result(label + " raises ValueError", False, True)
        except ValueError:
            check_result(label + " raises ValueError", True, True)


if __name__ == "__main__":
    main()

