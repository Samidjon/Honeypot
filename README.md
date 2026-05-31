# SSH Honeypot

A custom SSH/Telnet-style honeypot built with Python for cybersecurity learning and attack monitoring.

This project simulates a fake Linux server environment that captures login attempts, passwords, commands, and attacker behavior. It includes a fake shell, virtual filesystem, SQLite logging, and a Flask-based monitoring dashboard.

## Features

* Fake SSH/Telnet login system
* Credential capturing
* Command logging
* Virtual Linux shell
* Fake filesystem simulation
* SQLite database storage
* Flask web dashboard
* Attack monitoring and statistics
* Realistic Linux commands (`ls`, `pwd`, `cd`, `cat`, etc.)

## Technologies Used

* Python
* Socket Programming
* SQLite
* Flask
* TCP/IP Networking

## Educational Purpose

This project was created for educational and cybersecurity research purposes only. It is designed to help understand how honeypots work and how attackers interact with exposed systems.

## Future Improvements

* Real SSH support using Paramiko
* Docker deployment
* Advanced analytics dashboard
* Geolocation tracking
* Multi-session support
* SIEM-style monitoring
