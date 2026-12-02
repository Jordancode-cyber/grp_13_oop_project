# GROUP 13 — UCU CAMPUS VOTING AND POLLING SYSTEM

**Course:** CSC2105 Object Oriented Programming  
**Institution:** Uganda Christian University  
**Language:** Python 3  
**Implementation:** `group_13_voting_polling.py`

## 1. Project overview

This project is a simple object-oriented system for managing campus elections and opinion polls. An administrator registers voters and manages sessions. Registered, verified voters can select one of two options once in each open session. An election announces its outcome after closing, while a poll can display vote totals while open or after closing.

### Problem statement

Manual voting and polling can make it difficult to track participation, prevent repeated voting and count responses consistently. This academic prototype demonstrates how object-oriented design can organize these activities and enforce basic voting rules.

### Objectives

- Register voters and reject duplicate voter IDs.
- Allow only the assigned active administrator to manage sessions and registration.
- Open and close sessions in the correct order.
- Accept only valid selections from registered and verified voters through the platform.
- Prevent repeated voting within the same session.
- Count votes and display appropriate election and poll results.
- Demonstrate encapsulation, abstraction, inheritance, code reusability, polymorphism and testing using basic Python.

## 2. How to run

No external libraries, database or graphical interface are required. Install Python 3, place this README and `group_13_voting_polling.py` in the same project folder, and open that folder in VS Code or a terminal.

```bash
python group_13_voting_polling.py
```

On Windows, if `python` is not recognized, try `py group_13_voting_polling.py`. On systems using `python3`, use that command instead. The program runs the demonstration automatically using predefined test values; no keyboard input is necessary. `group_13_test_output.txt` is the sample output file if included in the repository.

## 3. Group member allocation

The examination defines **five milestones**, each worth 20 marks. Member numbers are not milestone numbers; Member 6 is a team allocation, not a sixth examination milestone.

| Member | Classes / responsibilities | Milestones demonstrated |
|---|---|---|
| 1 | `Admin`, `Voter` | 1, 2, 5 |
| 2 | `SessionStatus`, `Ballot` | 1, 2, 5 |
| 3 | `VotingSession` (parent class and shared voting rules) | 1, 2, 3, 4, 5 |
| 4 | `Election` (specialized child class) | 1, 2, 3, 4, 5 |
| 5 | `OpinionPoll` (specialized child class) | 1, 2, 3, 4, 5 |
| 6 | `VotingPlatform`, `check_result()` and `main()` | 1, 2, 4, 5 |

### Class responsibilities

| Class | Purpose |
|---|---|
| `Admin` | Holds an administrator's name and active status. |
| `Voter` | Holds a voter ID, name and verification status. |
| `SessionStatus` | Defines the shared DRAFT, OPEN and CLOSED constants. |
| `Ballot` | Stores a single accepted choice (1 or 2), without the voter's identity. |
| `VotingSession` | Defines common session information, lifecycle, vote validation, vote recording and counting. |
| `Election` | Adds an election position and determines the outcome after closing. |
| `OpinionPoll` | Adds a polling question and displays totals during or after polling. |
| `VotingPlatform` | Coordinates the administrator, registered voters and registered sessions. |

## 4. Milestone One — Object-Oriented Design and UML Modelling (20 marks)

### UML class diagram

The Mermaid diagram below is embedded in this Markdown file and renders on GitHub. The attributes use the names from the Python source. `+` means public, `-` means private and `#` means protected by convention. Constructors are shown as `__init__` and omit Python's implicit `self` parameter. Types are descriptive rather than Python-enforced type annotations.

```mermaid
classDiagram
    direction TB
    class Admin {
        -__name: str
        -__active: bool
        +__init__(name, active)
        +get_name() str
        +get_active() bool
    }
    class Voter {
        -__voter_id: str
        -__name: str
        -__verified: bool
        +__init__(voter_id, name, verified)
        +get_voter_id() str
        +get_name() str
        +get_verified() bool
        +set_name(name)
    }
    class SessionStatus {
        +DRAFT: str$
        +OPEN: str$
        +CLOSED: str$
    }
    class Ballot {
        -__choice: int
        +__init__(choice)
        +get_choice() int
    }
    class VotingSession {
        -__title: str
        #_option1: str
        #_option2: str
        -__admin: Admin
        -__status: str
        -__ballots: list
        -__voted: list
        +__init__(title, option1, option2, admin)
        +get_title() str
        +get_status() str
        +get_admin() Admin
        +show_options()
        +open_session(admin) bool
        +close_session(admin) bool
        +cast_vote(voter, choice) bool
        #_count_votes(choice) int
        +get_results() bool
    }
    class Election {
        -__position: str
        +__init__(title, option1, option2, admin, position)
        +get_position() str
        +get_results() bool
    }
    class OpinionPoll {
        -__question: str
        +__init__(title, option1, option2, admin, question)
        +get_question() str
        +get_results() bool
    }
    class VotingPlatform {
        -__admin: Admin
        -__voters: list
        -__sessions: list
        +__init__(admin)
        +register_voter(voter, admin) bool
        +add_session(session, admin) bool
        +submit_vote(session, voter, choice) bool
        +show_results()
    }
    VotingSession <|-- Election
    VotingSession <|-- OpinionPoll
    VotingPlatform --> "1" Admin : assigned administrator
    VotingPlatform o-- "0..*" Voter : registers
    VotingPlatform o-- "0..*" VotingSession : registers
    VotingSession "0..*" --> "1" Admin : assigned administrator
    VotingSession "1" *-- "0..*" Ballot : creates and stores
    VotingSession ..> SessionStatus : uses constants
    VotingSession ..> Voter : validates participant
```

Text view for Markdown editors without Mermaid rendering:

```text
                        VotingSession
                          /       \\
                         /         \\
                     Election    OpinionPoll

VotingPlatform ----> Admin (one assigned administrator)
VotingPlatform ----> Voter (zero or more registered voters)
VotingPlatform ----> VotingSession (zero or more registered sessions)
VotingSession -----> Admin (one assigned administrator)
VotingSession -----> Ballot (zero or more owned ballots)
VotingSession .....> SessionStatus (uses constants)
VotingSession .....> Voter (checks identity and verification)
```

### Relationships and multiplicity

| Relationship | Type | Explanation |
|---|---|---|
| Election / OpinionPoll → VotingSession | Inheritance | Each child IS A voting session. The hollow triangle points toward the parent. |
| VotingPlatform → Admin | Association | A platform stores one assigned administrator. |
| VotingPlatform → Voter | Aggregation | A platform holds zero or more existing voter objects. Voters can be created independently. |
| VotingPlatform → VotingSession | Aggregation | A platform holds zero or more session objects, created separately. |
| VotingSession → Admin | Association | Each session stores one assigned administrator; an administrator can manage many sessions. |
| VotingSession → Ballot | Composition | The session creates and owns its ballot records; zero or more ballots belong to a session in normal program use. |
| VotingSession → SessionStatus | Dependency | The session uses status constants; it does not create status objects. |
| VotingSession → Voter | Dependency | The voter is passed to `cast_vote()` for eligibility and ID checks. The session stores voter IDs separately from ballots. |

The diagram intentionally does not add a direct Voter–Ballot association because the current `Ballot` object does not store a voter reference or ID. The thank-you message is an operation output, not a separate class. The classes `BallotOption` and `VotingSystemError` are not part of this implementation.

## 5. Milestone Two — Encapsulation and Abstraction (20 marks)

Encapsulation keeps data and operations together and provides controlled access to the object's internal attributes. Python double underscores trigger name mangling (not absolute security). A single underscore indicates protected/internal use by convention.

```python
self.__voter_id = voter_id
self._option1 = option1

def get_voter_id(self):
    return self.__voter_id
```

The `Voter.set_name()` method validates a new name before storing it. `Ballot.get_choice()` permits reading a choice without providing a public setter. Abstraction is demonstrated when the caller uses `platform.submit_vote(election, v1, 1)` without needing to know how ballot records are stored or counted.

## 6. Member 3 — VotingSession (source lines 95–187)

This is the parent class and the shared voting engine. It covers all five milestones: class design, encapsulation/abstraction, code reusability, the common results interface and integrity rules.

### Constructor and attributes

`__init__(self, title, option1, option2, admin)` validates a nonempty title and two nonempty, distinct options. It stores the title, options and assigned administrator, sets the status to DRAFT and creates two empty lists for ballots and voter IDs. Every session gets its own lists, so voting in an election does not prevent the same voter from participating in a separate poll.

| Attribute | Meaning |
|---|---|
| `__title` | Name of the session. |
| `_option1`, `_option2` | The two available choices. Child classes may use them. |
| `__admin` | Administrator object assigned to this session. |
| `__status` | Current session state. |
| `__ballots` | Accepted Ballot objects used to count votes. |
| `__voted` | Voter IDs used to prevent duplicate participation. |

### Session lifecycle

```text
DRAFT -- open_session(admin) --> OPEN -- close_session(admin) --> CLOSED
```

Voting is accepted only in OPEN. A CLOSED session cannot be reopened by this program.

### Explaining `admin != self.__admin` and `close_session()`

```python
def close_session(self, admin):
    if admin != self.__admin or admin.get_active() == False:
        print("Access denied. Only the assigned active admin can close a session.")
        return False
    if self.__status != SessionStatus.OPEN:
        print("Only an open session can be closed.")
        return False
    self.__status = SessionStatus.CLOSED
    print(self.__title, "is now closed.")
    return True
```

- `self` refers to the session being closed; `admin` is the administrator object supplied by the caller.
- `self.__admin` is the administrator stored when that session was constructed.
- `!=` means **not equal to**. Since this Admin class does not override equality, different Admin objects compare as unequal even when their names match.
- `admin.get_active() == False` checks whether the supplied administrator is inactive.
- `or` means either condition is enough to deny access. If the first condition is True, Python does not evaluate the second condition (short-circuit evaluation).
- `return False` stops the method and tells the caller the operation failed. It does not close the session.
- The next condition checks that the session is OPEN. A DRAFT or CLOSED session cannot be closed.
- `self.__status = SessionStatus.CLOSED` assigns the new state. `=` assigns a value, while `==` compares equality.
- `return True` reports successful closing.

| Assigned admin? | Active? | Session OPEN? | Result |
|---|---|---|---|
| Yes | Yes | Yes | True; status changes to CLOSED |
| No | Yes | Yes | False; access denied |
| Yes | No | Yes | False; access denied |
| Yes | Yes | No | False; wrong session status |

`open_session()` uses the same authorization check but requires DRAFT and changes it to OPEN.

### Other methods in Member 3

| Method | Explanation |
|---|---|
| `get_title()` | Returns the stored title. |
| `get_status()` | Returns DRAFT, OPEN or CLOSED. |
| `get_admin()` | Returns the assigned administrator. |
| `show_options()` | Prints the title and numbered options. |
| `cast_vote(voter, choice)` | Checks the state, verification, duplicate voter ID and selection. If valid, creates a Ballot, stores it, records the voter ID and prints a thank-you message. Returns True or False. |
| `_count_votes(choice)` | Starts at zero and loops through the ballots, increasing the total by one for every matching choice. |
| `get_results()` | Displays the title and both vote totals. Child classes override it to enforce their different result rules. |

The voting check `if choice != 1 and choice != 2:` means both comparisons must be True for the choice to be invalid. The expression `voter_id in self.__voted` checks if that ID has already been recorded. `append()` adds an item to the end of a list.

## 7. Milestone Three — Inheritance and Code Reusability (20 marks)

Inheritance allows a child class to reuse behavior defined in a parent class. This system demonstrates **hierarchical inheritance** because `Election` and `OpinionPoll` both inherit from `VotingSession`.

```python
class Election(VotingSession):
    def __init__(self, title, option1, option2, admin, position):
        super().__init__(title, option1, option2, admin)
        if position == "":
            raise ValueError("The election position cannot be empty.")
        self.__position = position

class OpinionPoll(VotingSession):
    def __init__(self, title, option1, option2, admin, question):
        super().__init__(title, option1, option2, admin)
        if question == "":
            raise ValueError("Please provide a polling question.")
        self.__question = question
```

`super().__init__()` calls the parent's initialization method. The child only adds its specialized attribute. Both subclasses reuse `open_session()`, `close_session()`, `cast_vote()`, `show_options()`, getters and `_count_votes()` without rewriting them. They also call `super().get_results()` within their overriding methods to reuse common vote display.

```python
election.open_session(admin)
poll.open_session(admin)
```

The IS-A relationship is meaningful: an Election is a VotingSession, and an OpinionPoll is a VotingSession. A VotingPlatform HAS voting sessions; it does not inherit from them.

**Design risk and mitigation:** If election-specific restrictions (such as hiding results until closing) were placed in shared voting behavior, polls could inherit rules they do not need. The design keeps lifecycle and voting operations in the parent, while each child implements its own result policy. This avoids unnecessary duplication and inappropriate inherited rules. The base class is concrete, not a formal abstract base class; normal use creates only its two specialized subclasses.

## 8. Milestone Four — Polymorphism and Flexible Behavior (20 marks)

Polymorphism allows different objects to respond differently to the same method call. `Election.get_results()` checks that the session is CLOSED, displays vote totals, then determines a winner, tie or no-vote outcome. `OpinionPoll.get_results()` blocks results only during DRAFT and otherwise displays the question and vote totals. Both methods override the parent `get_results()` and reuse its display through `super()`.

Member 6 demonstrates polymorphism by looping through sessions:

```python
def show_results(self):
    for session in self.__sessions:
        session.get_results()
```

The same statement calls the appropriate result method depending on whether the session object is an Election or OpinionPoll. A new subclass with its own `get_results()` can be added without changing this loop.

## 9. Member 6 — VotingPlatform and testing (source lines 267–412)

This is the coordinator class, not a child of VotingSession. It demonstrates Milestones 1 (relationships), 2 (abstraction and encapsulation), 4 (polymorphic reporting) and 5 (registration and testing). It also uses inherited voting methods indirectly.

### Constructor

```python
def __init__(self, admin):
    self.__admin = admin
    self.__voters = []
    self.__sessions = []
```

It remembers the assigned administrator and creates empty lists for registered voters and sessions.

### Registration

```python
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
```

The first condition checks administrator access. The `for` loop compares the proposed voter ID with each already registered voter ID. If one matches, the method stops. Otherwise, `append()` registers the new voter. Registration and verification are different: an unverified voter may be registered but cannot vote.

### Adding sessions and submitting votes

`add_session(session, admin)` checks the administrator, verifies that the session belongs to that administrator, rejects the same session object if already stored, then appends it to the list. It does not enforce unique session titles or session IDs.

```python
def submit_vote(self, session, voter, choice):
    if session not in self.__sessions:
        print("Session is not registered.")
        return False
    if voter not in self.__voters:
        print("Voter is not registered.")
        return False
    return session.cast_vote(voter, choice)
```

`not in` checks that the object is not in the list. After both registration checks pass, the platform delegates voting to the session's inherited `cast_vote()` method and returns its True/False outcome. This avoids repeating the voting logic in the platform.

Example: `platform.submit_vote(election, v1, 1)` → checks registration → calls `election.cast_vote(v1, 1)` → validates state, voter and choice → records a Ballot → returns True.

`show_results()` uses the polymorphic loop explained in Milestone Four. The main program creates objects, registers them, opens sessions, casts sample votes, tests invalid actions, closes sessions and displays results.

### Testing helper

```python
def check_result(test_name, actual, expected):
    if actual == expected:
        print("PASS:", test_name)
    else:
        print("FAIL:", test_name, "Expected:", expected, "Actual:", actual)
```

The helper compares what the program returned with the expected value. It prints PASS or FAIL; it does not stop execution or set a failing process exit status. `if __name__ == "__main__": main()` runs the demo when the file is executed directly, but not when imported by another Python file.

## 10. Milestone Five — Testing, Data Integrity and Presentation (20 marks)

### Sample data in main()

| Voter ID | Name | Verified | Registered? |
|---|---|---|---|
| V01 | Alice | Yes | Yes |
| V02 | Brian | Yes | Yes |
| V03 | Carol | No | Yes |
| V04 | David | Yes | Yes |
| V05 | Esther | Yes | No |
| V01 | Grace | Yes | No — duplicate ID |

Assigned admin: Election Officer. Other admin: Another Officer. Election: Guild Election, President, 1 = Sarah, 2 = John. Poll: Sports Poll, question “Which sport do you prefer?”, 1 = Football, 2 = Netball.

### Selected automated test cases

| Test | Expected |
|---|---|
| Register Alice | True |
| Register Grace with Alice's ID | False |
| Other administrator registers a voter | False |
| Add the same poll twice | False |
| Vote before opening | False |
| Close a draft session | False |
| Other administrator opens or closes session | False |
| Open valid draft session | True |
| Open already open session | False |
| Vote for option 1 in open session | True |
| Vote twice in same session | False |
| Select option 3 | False |
| Unverified Carol votes | False |
| Unregistered Esther votes | False |
| Alice votes in a different open session | True |
| Display election results while OPEN | False |
| Display poll results while OPEN | True |
| Close open sessions | True |
| Vote after closing or reopen closed session | False |
| Count Sarah / John votes | 2 / 1 |
| Count Football / Netball votes | 2 / 1 |

Verification: the current Python file was executed when preparing this README. It printed **37 PASS and 0 FAIL** messages. Three additional constructor examples are commented out in `main()`; run them individually to see the expected `ValueError`. They are not counted among the 37 checks.

```text
Guild Election
Sarah : 2
John : 1
Position: President
Winner: Sarah
Question: Which sport do you prefer?
Sports Poll
Football : 2
Netball : 1
```

### Presentation guide

Explain the problem and classes, show the UML and multiplicities, demonstrate private attributes and public methods, explain hierarchical inheritance and the design risk, demonstrate polymorphism with live poll versus sealed election results, then run the tests and interpret the output. Each member should be able to explain their own class and how it interacts with other members' code.

## 11. Design assumptions and limitations

- Each session has exactly two distinct options and one selection per registered verified voter. One assigned active administrator manages the platform.
- Data exists only in memory. No database, login/authentication, cryptography, interactive menu or persistent audit trail is implemented.
- Empty-string validation does not reject whitespace-only inputs or enforce every possible input type. Admin and voter status values are expected to be Boolean.
- The platform checks registration. Calling `VotingSession.cast_vote()` directly bypasses that platform check; the intended public entry point is `VotingPlatform.submit_vote()`.
- The program is not a secure election product. Keeping ballots and voter IDs in separate lists is a basic separation of records, not a guarantee of anonymity or security. The election subclass blocks its normal result method before closing, not all possible access to Python internals.
- The UML documents the existing implementation and does not introduce new classes. The source code was not modified for this README. The examination also requires presentation and project documentation; prepare and submit those according to the lecturer's instructions.

## 12. Conclusion

The project uses a simple campus scenario to illustrate how classes, object relationships, encapsulation, abstraction, inheritance, polymorphism and basic integrity checks work together. `VotingSession` provides reusable behavior, `Election` and `OpinionPoll` specialize it, and `VotingPlatform` coordinates the system.



