import hashlib
import time
import uuid

# Wallet class
class Wallet:
    def __init__(self, name):
        self.name = name
        self.address = str(uuid.uuid4())[:10]
        self.balance = 0

# Block class
class Block:
    def __init__(self, index, previous_hash, transactions, miner):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = time.time()
        self.transactions = transactions
        self.miner = miner
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_content = str(self.index) + str(self.previous_hash) + str(self.nonce) + str(self.timestamp) + str(self.transactions)
        return hashlib.sha256(block_content.encode()).hexdigest()

    def mine_block(self):
        print(f"\n⛏️ Mining Block #{self.index} started by {self.miner.name}...")
        target_prefix = "00000"
        while True:
            hash_val = self.calculate_hash()
            if hash_val.startswith(target_prefix):
                print(f"✅ Block #{self.index} mined! Hash: {hash_val[:20]}...")
                return hash_val
            self.nonce += 1

# Blockchain class
class Blockchain:
    def __init__(self, totalsupply=21000000, reward=3):
        self.chain = [self.create_genesis_block()]
        self.pending_transactions = []
        self.total_supply = totalsupply
        self.reward = reward
        self.wallets = []

    def create_genesis_block(self):
        return Block(0, "0", "Genesis Block", Wallet("System"))

    def get_latest_block(self):
        return self.chain[-1]

    def create_wallet(self, name):
        wallet = Wallet(name)
        self.wallets.append(wallet)
        return wallet

    def add_transaction(self, sender, receiver, amount):
        if sender.balance >= amount:
            sender.balance -= amount
            receiver.balance += amount
            tx = {"from": sender.address, "to": receiver.address, "amount": amount}
            self.pending_transactions.append(tx)
            print(f"💸 Transaction: {amount} IFZ from {sender.name} to {receiver.name}")
        else:
            print("❌ Transaction failed: Insufficient balance")

    def mine_pending_transactions(self, miner):
        if self.total_supply <= 0:
            print("⚠️ No coins left to mine!")
            return

        block = Block(len(self.chain), self.get_latest_block().hash, self.pending_transactions, miner)
        self.chain.append(block)
        miner.balance += self.reward
        self.total_supply -= self.reward
        print(f"🏆 {miner.name} received {self.reward} IFZ (Block Reward)")
        self.pending_transactions = []

    def show_balances(self):
        print("\n💰 Wallet Balances")
        for w in self.wallets:
            print(f"{w.name} ({w.address}): {w.balance} IFZ")

# Test Run
chain = Blockchain()
rafay = chain.create_wallet("Rafay")
ali = chain.create_wallet("Ali")
ahmed = chain.create_wallet("Ahmed")

chain.mine_pending_transactions(rafay)
chain.show_balances()

chain.add_transaction(rafay, ali, 2)
chain.mine_pending_transactions(ahmed)
chain.show_balances()


                
       

