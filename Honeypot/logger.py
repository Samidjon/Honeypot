import logging

logging.basicConfig(
    filename="logs/attacks.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_connection(ip):
    logging.info(f"Connection from {ip}")

def log_username(ip, username):
    logging.info(f"IP: {ip} | Username: {username}")

def log_password(ip, password):
    logging.info(f"IP: {ip} | Password: {password}")