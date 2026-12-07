"""Voting Management System on a Simple Blockchain (menu-driven console app)."""
import hashlib
import json
import time


class Voter:
    def __init__(self, voter_id, name):
        self.voter_id = voter_id
        self.name = name
        self.has_voted = False


class Candidate:
    def __init__(self, candidate_id, name):
        self.candidate_id = candidate_id
        self.name = name


class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        data = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "transactions": self.transactions,
                "previous_hash": self.previous_hash,
            },
            sort_keys=True,
        )
        return hashlib.sha256(data.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = [Block(0, ["Genesis Block"], "0")]

    def add_block(self, transactions):
        block = Block(len(self.chain), transactions, self.chain[-1].hash)
        self.chain.append(block)
        return block

    def is_valid(self):
        for i in range(1, len(self.chain)):
            cur, prev = self.chain[i], self.chain[i - 1]
            if cur.hash != cur.compute_hash():
                return False, f"Block {i} data has been tampered."
            if cur.previous_hash != prev.hash:
                return False, f"Block {i} is not linked to Block {i - 1}."
        return True, "Blockchain is valid."

    def print_chain(self):
        for b in self.chain:
            print("-" * 60)
            print(f"Block #{b.index}")
            print(f"Timestamp    : {b.timestamp}")
            print(f"Transactions : {b.transactions}")
            print(f"Previous Hash: {b.previous_hash}")
            print(f"Hash         : {b.hash}")
        print("-" * 60)


class VotingSystem:
    def __init__(self):
        self.blockchain = Blockchain()
        self.voters = {}
        self.candidates = {}

    def add_candidate(self, candidate_id, name):
        if candidate_id in self.candidates:
            print("Error: Candidate ID already exists.")
            return
        self.candidates[candidate_id] = Candidate(candidate_id, name)
        self.blockchain.add_block([f"Candidate added: {candidate_id} - {name}"])
        print(f"Candidate '{name}' added.")

    def add_voter(self, voter_id, name):
        if voter_id in self.voters:
            print("Error: Voter ID already exists.")
            return
        self.voters[voter_id] = Voter(voter_id, name)
        self.blockchain.add_block([f"Voter added: {voter_id} - {name}"])
        print(f"Voter '{name}' added.")

    def cast_vote(self, voter_id, candidate_id):
        voter = self.voters.get(voter_id)
        if voter is None:
            print("Error: Voter not found.")
            return
        if candidate_id not in self.candidates:
            print("Error: Candidate not found.")
            return
        if voter.has_voted:
            print("Error: This voter has already voted (double-voting not allowed).")
            return
        voter.has_voted = True
        self.blockchain.add_block([f"Vote: voter {voter_id} -> candidate {candidate_id}"])
        print("Vote cast successfully.")


def show_menu():
    print("\n===== Voting System (Blockchain) =====")
    print("1. Add Candidate")
    print("2. Add Voter")
    print("3. Cast Vote")
    print("4. Print Blockchain")
    print("5. Validate Chain")
    print("6. Exit")


def main():
    system = VotingSystem()
    while True:
        show_menu()
        choice = input("Enter choice: ").strip()
        if choice == "1":
            cid = input("Candidate ID: ").strip()
            name = input("Candidate name: ").strip()
            if cid and name:
                system.add_candidate(cid, name)
            else:
                print("Error: ID and name cannot be empty.")
        elif choice == "2":
            vid = input("Voter ID: ").strip()
            name = input("Voter name: ").strip()
            if vid and name:
                system.add_voter(vid, name)
            else:
                print("Error: ID and name cannot be empty.")
        elif choice == "3":
            vid = input("Voter ID: ").strip()
            cid = input("Candidate ID: ").strip()
            system.cast_vote(vid, cid)
        elif choice == "4":
            system.blockchain.print_chain()
        elif choice == "5":
            ok, msg = system.blockchain.is_valid()
            print(("VALID: " if ok else "INVALID: ") + msg)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
