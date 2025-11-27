# COMRADE_PORT_SCANNER


COMRADE_PORT_SCANNER is a **simple CLI port scanner** written in Python....It involves  
Scanning a range of ports on any IP address with a clean ASCII banner and colored output...
It allows security enthusiasts, network administrators, and developers to quickly scan IP addresses 
for open and closed ports, helping to identify potential vulnerabilities or network issues.

(It is a **lightweight, fast, and easy-to-use command-line port scanner** written in Python.)

---

## Features

- Scan any IP address for open and closed ports
- Specify start and end ports
- CLI interface with intuitive arguments
- Colored output for easy readability
- ASCII art banner for style points 😎

 
## Installation

   # Create a virtual environment
     python3 -m venv ~/comrade_env

   # Activate it
     source ~/comrade_env/bin/activate

   # Upgrade pip
      pip install --upgrade pip

   # Install the package
      pip install git+https://github.com/Comrade-P/COMRADE_PORT_SCANNER.git

   # Run the CLI
      comrade_port_scanner -i 127.0.0.1 -s 1 -e 100
