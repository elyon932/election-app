import matplotlib.pyplot as plt

# Base class representing a condominium resident 
class Resident:
    def __init__(self, name, apartment):
        self.name = name
        self.apartment = apartment

    # Returns textual representation of the resident 
    def __str__(self):
        return f"{self.name} (Apt: {self.apartment.number})"

# Candidate class inherits from Resident and has number and vote count 
class Candidate(Resident):
    def __init__(self, name, apartment):
        super().__init__(name, apartment)
        self.number = 0
        self.votes = 0

    # Sets the candidate number in the ballot box 
    def set_number(self, number):
        self.number = number

    # Increments a vote for this candidate 
    def receive_vote(self):
        self.votes += 1

    # Returns textual representation of the candidate 
    def __str__(self):
        return f"[Candidate {self.number}] {self.name}"

# Class that aggregates residents and controls the unit's voting status 
class Apartment:
    def __init__(self, number):
        self.number = number
        self.residents = []
        self.has_voted = False

    # Adds a new resident to the apartment list 
    def add_resident(self, resident):
        self.residents.append(resident)

    # Registers that the apartment has cast its single vote 
    def register_vote(self):
        self.has_voted = True

    # Textual representation of the apartment 
    def __str__(self):
        status = "Voted" if self.has_voted else "Pending"
        return f"Apt {self.number} - {status} ({len(self.residents)} residents)"

# Main class managing election logic and security 
class BallotBox:
    def __init__(self):
        self.apartments = {}
        self.candidates = {}
        self.total_votes_computed = 0

    # Registers an apartment in the ballot box if it doesn't exist yet 
    def register_apartment(self, apt_obj):
        if apt_obj.number not in self.apartments:
            self.apartments[apt_obj.number] = apt_obj

    # Registers a candidate and generates a unique sequential number for them 
    def register_candidate(self, candidate_obj):
        new_number = 100 + len(self.candidates)
        candidate_obj.set_number(new_number)
        self.candidates[new_number] = candidate_obj
        
        # Ensures the candidate's apartment is also registered
        self.register_apartment(candidate_obj.apartment)

    # Processes the vote verifying business rules and security 
    def compute_vote(self, apt_number, candidate_number):
        if apt_number not in self.apartments:
            raise ValueError("Apartment not found.")
        
        apartment = self.apartments[apt_number]

        if apartment.has_voted:
            raise PermissionError("This apartment has already voted. Vote refused.")

        if candidate_number not in self.candidates:
            raise ValueError("Invalid candidate number.")

        # Vote execution
        candidate = self.candidates[candidate_number]
        candidate.receive_vote()
        apartment.register_vote()
        self.total_votes_computed += 1
        
        return f"Vote from Apt {apt_number} computed for {candidate.name}."

    # Checks if all registered apartments have already voted 
    def voting_closed(self):
        if not self.apartments:
            return False
        return all(apt.has_voted for apt in self.apartments.values())

    # Prepares data for chart generation 
    def get_result_data(self):
        names = [c.name for c in self.candidates.values()]
        votes = [c.votes for c in self.candidates.values()]
        numbers = [str(c.number) for c in self.candidates.values()]
        labels = [f"{n} - {nom}" for n, nom in zip(numbers, names)]
        return labels, votes