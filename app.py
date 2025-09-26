from flask import Flask, request, jsonify, render_template
from quantum import secure_exchange
from utils import login, balance_inquiry, transfer
import time

app = Flask(__name__, static_folder="static", template_folder="templates")

# ==========================
# Routes
# ==========================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def api_login():
    payload = request.get_json(force=True)
    username = payload.get("username", "")  # match app.js
    password = payload.get("password", "")  # match app.js
    eve_present = bool(payload.get("eve", False))
    eve_prob = float(payload.get("eve_prob", 0.2))

    ok = login(username, password)
    logs = [f"Login attempt for '{username}': {'OK' if ok else 'FAILED'}"]

    if ok:
        message = f"LOGIN:{username}:{int(time.time())}"
        _, _, sec_logs = secure_exchange(message, eve_present=eve_present, eve_intercept_prob=eve_prob)
        logs.extend(["[Login Secure Exchange]"] + sec_logs)

    return jsonify({"ok": ok, "logs": logs})


@app.route("/balance", methods=["POST"])
def api_balance():
    payload = request.get_json(force=True)
    account = payload.get("account_id", "")  # match app.js
    eve_present = bool(payload.get("eve", False))
    eve_prob = float(payload.get("eve_prob", 0.2))

    ok, bal, msg = balance_inquiry(account)
    logs = []

    if ok:
        logs.append(f"[Balance] {account} = {bal:.2f}")
        message = f"BALANCE_REQUEST:{account}:{int(time.time())}"
        _, _, sec_logs = secure_exchange(message, eve_present=eve_present, eve_intercept_prob=eve_prob)
        logs.extend(["[Balance Secure Exchange]"] + sec_logs)
        status = f"Balance of {account}: {bal:.2f}"
    else:
        logs.append(f"[Balance] Error: {msg}")
        status = msg

    return jsonify({"ok": ok, "balance": bal, "status": status, "logs": logs})


@app.route("/transfer", methods=["POST"])
def api_transfer():
    payload = request.get_json(force=True)
    from_acc = payload.get("from_acc", "")
    to_acc = payload.get("to_acc", "")
    amount = float(payload.get("amount", 0))
    eve_present = bool(payload.get("eve", False))
    eve_prob = float(payload.get("eve_prob", 0.2))

    ok, msg = transfer(from_acc, to_acc, amount)
    logs = []

    if ok:
        logs.append(f"[Transfer] {msg} ({from_acc} -> {to_acc}: {amount:.2f})")
        message = f"TRANSFER:{from_acc}->{to_acc}:{amount:.2f}:{int(time.time())}"
        _, _, sec_logs = secure_exchange(message, eve_present=eve_present, eve_intercept_prob=eve_prob)
        logs.extend(["[Transfer Secure Exchange]"] + sec_logs)
        status = f"{msg} ({from_acc} -> {to_acc}: {amount:.2f})"
    else:
        logs.append(f"[Transfer] Error: {msg}")
        status = msg

    return jsonify({"ok": ok, "status": status, "logs": logs})


# ==========================
# Run server
# ==========================

if __name__ == "__main__":
    app.run(debug=True)
