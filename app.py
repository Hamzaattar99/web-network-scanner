from flask import Flask, render_template, request, jsonify
import ipaddress
import socket
from scanner import scan_ports
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan():
    target = request.json.get("target").strip()

    # تحقق من صحة IP أو Domain
    valid_target = True
    try:
        ipaddress.ip_address(target)  # تحقق من IP
    except ValueError:
        # إذا لم يكن IP، حاول كـ domain
        try:
            socket.gethostbyname(target)
        except socket.gaierror:
            valid_target = False

    if not valid_target:
        return jsonify({"error": f"'{target}' is not a valid IP or domain"})

    # فحص البورتات
    scan_results = scan_ports(target, start_port=1, end_port=1024)
    results = []
    for port, (status, service) in scan_results.items():
        line = f"Port {port} -> {'Open' if status else 'Closed'}"
        if service:
            line += f" ({service})"
        results.append(line)
    
    results.append("Scan completed")
    return jsonify({"results": results})
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))