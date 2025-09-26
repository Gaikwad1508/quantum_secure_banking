# utils.py
from typing import List, Tuple

# ==========================
# User & account management
# ==========================
USERS = {
    "alice": "password123",
    "bob": "qbank!2025",
}

ACCOUNTS = {
    "A001": {"user": "alice", "balance": 1200.0},
    "A002": {"user": "alice", "balance": 450.0},
    "B001": {"user": "bob", "balance": 800.0},
}

CURRENT_USER = {"user": None}

def login(user_id: str, password: str) -> bool:
    if user_id in USERS and USERS[user_id] == password:
        CURRENT_USER["user"] = user_id
        return True
    return False

def balance_inquiry(account_id: str) -> Tuple[bool, float, str]:
    user = CURRENT_USER["user"]
    if user is None:
        return False, 0.0, "Not logged in"
    acct = ACCOUNTS.get(account_id)
    if acct is None:
        return False, 0.0, "Account not found"
    if acct["user"] != user:
        return False, 0.0, "Access denied: account does not belong to current user"
    return True, float(acct["balance"]), "OK"

def transfer(from_acc: str, to_acc: str, amount: float) -> Tuple[bool, str]:
    user = CURRENT_USER["user"]
    if user is None:
        return False, "Not logged in"
    a_from = ACCOUNTS.get(from_acc)
    a_to = ACCOUNTS.get(to_acc)
    if a_from is None or a_to is None:
        return False, "Invalid account"
    if a_from["user"] != user:
        return False, "Access denied: source account not owned by current user"
    if amount <= 0:
        return False, "Amount must be positive"
    if a_from["balance"] < amount:
        return False, "Insufficient funds"
    a_from["balance"] -= amount
    a_to["balance"] += amount
    return True, "Transfer successful"

# ==========================
# Bit/byte helpers
# ==========================
def bits_from_bytes(data: bytes) -> List[int]:
    bits: List[int] = []
    for byte in data:
        for i in range(8):
            bits.append((byte >> (7 - i)) & 1)
    return bits

def bytes_from_bits(bits: List[int]) -> bytes:
    if len(bits) % 8 != 0:
        bits += [0] * (8 - len(bits) % 8)
    out = bytearray()
    for i in range(0, len(bits), 8):
        val = 0
        for j in range(8):
            val = (val << 1) | bits[i + j]
        out.append(val)
    return bytes(out)
