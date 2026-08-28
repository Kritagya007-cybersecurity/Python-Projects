# Python Tools for Cybersecurity 🛠️
This repository is a collection of tools that I've built during my Cybersecurity Journey. More tools will be coming up as I continue to my journey and make more advanced tools

### General Setup & Requirements
Before running any of the tools in this repository, ensure your environment meets these requirements:
- **Python 3.10+**: All scripts are written for Python 3.(if not download it from `https://www.python.org/downloads/`)
```bash
Check your version with `python --version`.
```
- **Terminal/Command Line**: You must be comfortable with the terminal of your Operating System to navigate between files.

### Installation & Setup
To clone the repository and download all the files at once, run:
- Cloning the repos: To get all the files at once, use:
```bash
git clone https://github.com/Kritagya007-cybersecurity/Python-Projects.git
```
(to run this command you must have Git in your system)
 
## 🛠️ Project 1: Basic Port Scanner
A Python script which checks for open ports on a target IP Address using `socket` library.

### What to learn in this
- How TCP/IP interact with each other.
- Working with Python's `socket` library to initiate connections.
- Handling connection timeouts and errors.

### How to use?
Open Your terminal, navigate to the folder containing the script, and run the following command:
- For Linux/Mac users:
```bash
 python3 PortScanner.py [target IP]
```
- For Windows users:
```bash
python PortScanner.py [target IP]
```
### Expected Output
```text
_________________________________________
Scanning target: 192.168.1.1
Scanning started at: 2026-08-29 10:02:56
_________________________________________
Port 22: OPEN
Port 80: OPEN
```
### ⚠️ Disclaimer
Use this tools only on the networks or devices you have explicit permission to test. Unauthorised scanning or testing is illegal.
