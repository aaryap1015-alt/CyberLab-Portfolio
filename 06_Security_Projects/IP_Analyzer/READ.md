# Advanced IP Location Analyzer

## Project Overview
A Python-based cybersecurity utility that validates an IP address and retrieves approximate geolocation and network information for publicly routable IP addresses using the ipwho.is API.

## Features
- IPv4 and IPv6 address validation
- Public and non-public IP classification
- Country, region and city lookup
- Postal code retrieval
- ISP and organization identification
- Approximate latitude and longitude
- Timezone information
- Google Maps coordinate link
- Error handling for invalid addresses and API failures

## Technologies Used
- Python 3
- Requests library
- IPaddress module
- ipwho.is Geolocation API

## Installation
Install the required dependency:

```powershell
py -m pip install requests
```

## How to Run
```powershell
python ip_analyzer.py
```

Enter a publicly routable IPv4 or IPv6 address when prompted.

## Project Structure
```text
IP_Analyzer/
├── ip_analyzer.py
└── README.md
```

## Limitations
- Geolocation is approximate, not exact device tracking.
- Private IP addresses cannot be geolocated through this public-IP API.
- Results depend on the external API and internet connectivity.
- ISP and VPN routing can affect location accuracy.

## Ethical Use
Use this tool only for legitimate educational, defensive and authorised network analysis. Do not use its output to identify or track individuals.

## Learning Outcomes
- Python IP address validation
- IPv4 and IPv6 concepts
- API integration
- Exception handling
- Basic network intelligence analysis
