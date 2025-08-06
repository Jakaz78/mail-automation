# \# Email Categorization Tool

# 

# A Python application that automatically categorizes Outlook emails based on sender information and assigns appropriate categories to help organize your inbox.

# 

# \## Features

# 

# \-   \*\*Automatic Email Categorization\*\*: Scans recent emails and assigns categories based on sender email addresses or names

# &nbsp;   

# \-   \*\*Outlook Integration\*\*: Works directly with Microsoft Outlook using COM interface

# &nbsp;   

# \-   \*\*Configurable Processing\*\*: Set the number of emails to process and repeat intervals

# &nbsp;   

# \-   \*\*YAML Logging\*\*: Maintains detailed logs of all categorization activities

# &nbsp;   

# \-   \*\*Multi-Account Support\*\*: Can process emails from multiple Outlook accounts

# &nbsp;   

# \-   \*\*Error Handling\*\*: Robust error handling with detailed logging

# &nbsp;   

# 

# \## Requirements

# 

# \-   Python 3.6+

# &nbsp;   

# \-   Microsoft Outlook installed and configured

# &nbsp;   

# \-   Windows OS (required for COM interface)

# &nbsp;   

# \## Configuration

# &nbsp;   

# 1\.  \*\*Set Environment Variable\*\*:

# &nbsp;   

# &nbsp;   \*\*IMPORTANT\*\*: You must set the  `main\_mail`  environment variable before running the application.

# &nbsp;   

# &nbsp;   

# &nbsp;   \*\*Windows PowerShell\*\*:

# &nbsp;   

# &nbsp;   `$env:main\_mail = "your-email@domain.com"` 

# &nbsp;   

# 2\.  \*\*Configure Categories\*\*:  

# &nbsp;   Edit  `config.py`  to define your email categorization rules:

# &nbsp;   

# &nbsp;   `scopes =  {   "CategoryName1":  {"email1@domain.com",  "email2@domain.com"}, "CategoryName2":  {"sender-name",  "another@email.com"}, # Add your categories here }` 

# &nbsp;   

# 

# 

# \## Email Categories

# 

# Define your email categories in  `config.py`  by mapping sender information to category names:

# 

# `Canada =  {"sender1@company.com",  "sender2@company.com"} Germany =  {"important@client.de",  "John Smith"} # ... add more categories   scopes =  {   "Work-Canada": Canada, "Work-Germany": Germany, # ... map categories to email sets }` 

# 

# \## Application Settings

# 

# Modify these variables in  `config.py`:

# 

# \-   `emails\_number`: Number of recent emails to process (default: 50)

# &nbsp;   

# \-   `repeat\_time`: Interval between scans in minutes (default: 15)

# 

# 

# \## How It Works

# 

# 1\.  \*\*Email Scanning\*\*: The tool scans your Outlook inbox for recent emails

# &nbsp;   

# 2\.  \*\*Sender Matching\*\*: Compares sender email addresses and names against your configuration

# &nbsp;   

# 3\.  \*\*Category Assignment\*\*: Assigns appropriate Outlook categories to matched emails

# &nbsp;   

# 4\.  \*\*Logging\*\*: Records all categorization activities with timestamps

# &nbsp;   

# 5\.  \*\*Automated Processing\*\*: Repeats the process at regular intervals

# &nbsp;   

# 

# \## Logging

# 

# All categorization activities are logged to  `Logs/EmailCategorizationLog.yaml`  including:

# 

# \-   Timestamp of processing

# &nbsp;   

# \-   Sender email and name

# &nbsp;   

# \-   Email subject

# &nbsp;   

# \-   Assigned category

# &nbsp;   

# \-   Message received time

# &nbsp;   

# 

# \## Error Handling

# 

# The application includes comprehensive error handling for:

# 

# \-   Outlook connection failures

# &nbsp;   

# \-   Missing inbox folders

# &nbsp;   

# \-   Email processing errors

# &nbsp;   

# \-   YAML file operations

# &nbsp;   

# \-   Environment variable validation

# &nbsp;   

# 

# 

# \## Security Notes

# 

# \-   The application only reads and categorizes emails; it doesn't access email content beyond headers

# &nbsp;   

# \-   All processing is done locally on your machine

# &nbsp;   

# \-   No email data is transmitted externally

# &nbsp;   

# \-   Logs contain sender information and subjects but not email content

# &nbsp;   

# 

# \## License

# 

# This project is provided as-is. Please review and test thoroughly before using in production environments.

