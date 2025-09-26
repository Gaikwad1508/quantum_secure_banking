async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  const res = await fetch("/login", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password })
  });
  const data = await res.json();
  logMessage("Login", data);
}

async function getBalance() {
  const account_id = document.getElementById("account_id").value;
  const eve = document.getElementById("eve").checked;
  const intercept_prob = parseFloat(document.getElementById("intercept_prob").value) || 0;

  const res = await fetch("/balance", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ account_id, eve, eve_prob: intercept_prob })
  });
  const data = await res.json();
  logMessage("Balance Inquiry", data);
}

async function transfer() {
  const from_acc = document.getElementById("from_acc").value;
  const to_acc = document.getElementById("to_acc").value;
  const amount = parseFloat(document.getElementById("amount").value);
  const eve = document.getElementById("eve").checked;
  const intercept_prob = parseFloat(document.getElementById("intercept_prob").value) || 0;

  const res = await fetch("/transfer", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ from_acc, to_acc, amount, eve, eve_prob: intercept_prob })
  });
  const data = await res.json();
  logMessage("Transfer", data);
}

function logMessage(action, data) {
  const logsDiv = document.getElementById("logs");
  const entry = document.createElement("div");
  entry.innerHTML = `<strong>${action}:</strong> <pre>${JSON.stringify(data, null, 2)}</pre>`;
  logsDiv.appendChild(entry);
  logsDiv.scrollTop = logsDiv.scrollHeight;
}
