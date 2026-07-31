from abc import ABC, abstractmethod

class Session(ABC):
    def __init__(self, session_id, name, trainer, capacity):
        self.session_id = session_id
        self.name = name
        self.trainer = trainer
        self.capacity = capacity
        self.participants = []
    @abstractmethod
    def calculate_price(self):
        pass
    @abstractmethod
    def max_capacity(self):
        pass
    def __str__(self):
        return f"[{self.session_id}] {self.name} with {self.trainer} ({len(self.participants)}/{self.max_capacity()} booked)"
    def __eq__(self, other):
        if not isinstance(other, Session):
            return False
        return self.session_id == other.session_id
    def __len__(self):
        return len(self.participants)
class GroupClass(Session):
    def __init__(self, session_id, name, trainer, base_cost):
        super().__init__(session_id, name, trainer, capacity=self.max_capacity())
        self.base_cost = base_cost
    def max_capacity(self):
        return 15
    def calculate_price(self):
        if len(self.participants) == 0:
            return self.base_cost
        return self.base_cost / len(self.participants)

class PersonalTraining(Session):
    def __init__(self, session_id, name, trainer, hourly_rate):
        super().__init__(session_id, name, trainer, capacity=self.max_capacity())
        self.hourly_rate = hourly_rate
    def max_capacity(self):
        return 1
    def calculate_price(self):
        return self.hourly_rate
class Member:
    def __init__(self, name, member_id, age):
        self.name = name
        self.member_id = member_id
        self.age = age
        self.bookings = []
    def __len__(self):
        return len(self.bookings)
    def book(self, session):
        if session in self.bookings:
            print(f"{self.name} is already booked into {session.name}.")
            return False
        if len(session.participants) >= session.max_capacity():
            print(f"Sorry, {session.name} isfull.")
            return False
        session.participants.append(self)
        self.bookings.append(session)
        print(f"{self.name} successfully booked into {session.name}.")
        return True
    def cancel(self, session):
        if session not in self.bookings:
            print(f"{self.name} has no booking for {session.name}.")
            return False
        session.participants.remove(self)
        self.bookings.remove(session)
        print(f"{self.name} cancelled their booking for {session.name}.")
        return True
    def __str__(self):
        return f"{self.name} (ID: {self.member_id}, Age: {self.age})"
    def show_bookings(self):
        if not self.bookings:
            print(f"{self.name} has no bookings.")
            return
        print(f"{self.name}'s bookings:")
        for session in self.bookings:
            print(f"-{session.name}")
class Gym:
    total_bookings = 0
    def __init__(self):
        self.sessions = {}
        self.members = {}
    def register_member(self, member):
        if member.member_id in self.members:
            print(f"Member ID {member.member_id} already exists.")
            return False
        self.members[member.member_id] = member
        print(f"Registered {member.name}.")
        return True
    def add_session(self, session):
        if session.session_id in self.sessions:
            print(f"Session ID {session.session_id} already exists.")
            return False
        self.sessions[session.session_id] = session
        print(f"Added session {session.name}.")
        return True
    def book_session(self, member_id, session_id):
        member = self.members.get(member_id)
        session = self.sessions.get(session_id)
        if member is None:
            print("Member not found.")
            return False
        if session is None:
            print("Session not found.")
            return False
        success = member.book(session)
        if success:
            Gym.total_bookings += 1
            return success
    def search(self, **kwargs):
        results = list(self.sessions.values())
        if "trainer" in kwargs:
            results = [s for s in results if s.trainer.lower() == kwargs["trainer"].lower()]
        if "session_type" in kwargs:
            results = [s for s in results if type(s).__name__ == kwargs["session_type"]]
            return results
    def statistics(self):
        total_sessions = len(self.sessions)
        total_bookings = Gym.total_bookings
        if self.sessions:
                    most_popular = max(self.sessions.values(), key=lambda s: len(s))
        else:
            most_popular = None
        print(f"Total sessions: {total_sessions}")
        print(f"Total bookings made: {total_bookings}")
        if most_popular:
            print(f"Most popular sessions: {most_popular.name} ({len(most_popular)} bookings)")
    def search_sessions(self, keyword):
        found = False
        for session in self.sessions.values():
            if keyword.lower() in session.name.lower():
                print(session)
                found = True
        if not found:
            print("No matching session found.")
            print("\n--- Gym Statistics ---")
            print("Total members:", len(self.members))
            print("Total sessions:", len(self.sessions))
            total_bookings = 0
            for member in self.members.values():
                total_bookings += len(member.bookings)
            print("Total bookings:", total_bookings)
    def show_session_prices(self):
        print("\n--- Session Prices ---")

        for session in self.sessions.values():
            print(session.name, ":", session.calculate_price(), "DA")
if __name__ == "__main__":
    gym = Gym()
    yoga = GroupClass("G1", "Yoga", "Alex", base_cost=90)
    pt = PersonalTraining("P1", "1-on-1 Boxing", "Sam", hourly_rate=50)
    gym.add_session(yoga)
    gym.add_session(pt)
    alice = Member("Alice", "M1", 25)
    bob = Member("Bob", "M2", 17)
    gym.register_member(alice)
    gym.register_member(bob)
    gym.book_session("M1", "G1")
    gym.book_session("M2", "G1")
    gym.statistics()
    alice.cancel(yoga)
    gym.statistics()
    gym.search(trainer="Alex")
    bob.show_bookings()
    alice.show_bookings()
    print()
    print("Session prices:")
    print(f"Yoga:{yoga.calculate_price()} DA")
    print(f"1-on-1 Boxing: {pt.calculate_price()}DA")

    gym = Gym()

    while True:
        print("\n========== FitZone Gym===========")
        print("1. Register Member")
        print("2. Add Group Class")
        print("3. Add Personal Training")
        print("4. Book Session")
        print("5. Cancel Booking")
        print("6. Search Sessions")
        print("7. show Member Bookings")
        print("8. Show Statistics")
        print("9. Show session Prices")
        print("0. Exit")

        choice = input("choose an option: ")
        if choice == "1":
            name = input("Enter member name: ")
            member_id = input("Enter member ID: ")
            age = int(input("Enter age: "))
            member = Member(name, member_id, age)
            gym.register_member(member)
        elif choice == "2":
            session_id = input("Enter session ID: ")
            name = input("Enter session name: ")
            trainer = input("Enter trainer name: ")
            base_cost = float(input("Enter session price: "))
            session = GroupClass(session_id, name, trainer, base_cost)
            gym.add_session(session)
        elif choice == "3":
            session_id = input("Enter session ID: ")
            name = input("Enter session name: ")
            trainer = input("Enter trainer name: ")
            hourly_rate = float(input("Enter hourly rate: "))
            session = PersonalTraining(session_id, name, trainer, hourly_rate)
            gym.add_session(session)
        elif choice == "4":
            member_id = input("Enter member ID: ")
            session_id = input("Enter session ID: ")
            gym.book_session(member_id,session_id)
        elif choice == "5":
            member_id = input("Enter member ID: ")
            session_id = input("Enter session ID: ")
            if member_id in gym.members and session_id in gym.sessions:
                member = gym.members[member_id]
                session = gym.sessions[session_id]
                member.cancel(session)
            else:
                print("Member or session not found.")
        elif choice == "6":
            keyword = input("Enter session name to search: ")
            gym.search_sessions(keyword)
        elif choice == "7":
            member_id = input("Enter member ID: ")
            if member_id in gym.members:
                member = gym.members[member_id]
                member.show_bookings()
            else:
                print("Member not found.")
        elif choice == "8":
            gym.statistics()
        elif choice == "9":
            gym.show_session_prices()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")





