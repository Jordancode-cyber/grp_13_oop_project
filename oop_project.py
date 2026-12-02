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