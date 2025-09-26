CURRENT_USER = {"user": None}

USERS = {
    "alice": "password123",
    "bob": "qbank!2025",
}

ACCOUNTS = {
    "A001": {"user": "alice", "balance": 1200.0},
    "A002": {"user": "alice", "balance": 450.0},
    "B001": {"user": "bob", "balance": 800.0},
}

def login(user_id, password):
    if user_id in USERS and USERS[user_id] == password:
        CURRENT_USER["user"] = user_id
        return True
    return False

def balance_inquiry(account_id):
    user = CURRENT_USER["user"]
    if user is None:
        return False, 0, "Not logged in"
    acct = ACCOUNTS.get(account_id)
    if not acct:
        return False, 0, "Account not found"
    if acct["user"] != user:
        return False, 0, "Access denied"
    return True, acct["balance"], "OK"

def transfer(from_acc, to_acc, amount):
    user = CURRENT_USER["user"]
    if user is None:
        return False, "Not logged in"
    a_from = ACCOUNTS.get(from_acc)
    a_to = ACCOUNTS.get(to_acc)
    if not a_from or not a_to:
        return False, "Invalid account"
    if a_from["user"] != user:
        return False, "Access denied"
    if amount <= 0 or a_from["balance"] < amount:
        return False, "Invalid amount"
    a_from["balance"] -= amount
    a_to["balance"] += amount
    return True, "Transfer successful"
