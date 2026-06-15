# AI Security Incident Analyzer

## Problem Statement

Organizations generate massive amounts of security logs every day. It is difficult to manually analyze suspicious activities and identify potential threats quickly.

This project combines Splunk and Gemini AI to automate security analysis and provide intelligent recommendations.

## Features

- Upload and analyze security logs using Splunk
- Visualize failed logins and suspicious activities
- AI-powered threat analysis
- Risk assessment generation
- Security recommendations

## Technologies Used

- Splunk Enterprise
- Python
- Streamlit
- Gemini AI API

## Dashboard Components

1. Failed Login Analysis
2. Activity by IP Address
3. Login Success vs Failed Login

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
streamlit run app.py
```

## Architecture

Sample Logs → Splunk → Dashboard → Gemini AI → Threat Analysis

## Future Improvements

- Live Splunk integration
- Automated alerts
- Email notifications
- Threat scoring system