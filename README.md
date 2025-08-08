# Email Categorization Tool

A Python application that automatically categorizes Outlook emails based on sender information and assigns appropriate categories to help organize your inbox.

## Features

-   **Automatic Email Categorization**: Scans recent emails and assigns categories based on sender email addresses or names
    
-   **Outlook Integration**: Works directly with Microsoft Outlook using COM interface
    
-   **Configurable Processing**: Set the number of emails to process and repeat intervals
    
-   **YAML Logging**: Maintains detailed logs of all categorization activities
    
-   **Multi-Account Support**: Can process emails from multiple Outlook accounts
    
-   **Error Handling**: Robust error handling with detailed logging
    

## Requirements

-   Python 3.6+
    
-   Microsoft Outlook installed and configured
    
-   Windows OS (required for COM interface)
    
## Configuration
    
1.  **Set Environment Variable**:
    
    **IMPORTANT**: You must set the  `main_mail`  environment variable before running the application.
    
    
    **Windows PowerShell**:
    
    `$env:main_mail = "your-email@domain.com"` 
    
2.  **Configure Categories**:  
    Edit  `config.py`  to define your email categorization rules:
    
    `scopes =`<br>  `{ `<br>
    &emsp;&emsp;`"CategoryName1":  {"email1@domain.com",  "email2@domain.com"},`<br> 
    &emsp;&emsp;`"CategoryName2":  {"sender-name",  "another@email.com"},`<br> 
    `}` 
    


## Email Categories

Define your email categories in  `config.py`  by mapping sender information to category names:

`Canada =  {"sender1@company.com",  "sender2@company.com"}`<br> 
`Germany =  {"important@client.de",  "John Smith"}`<br>

`scopes =`<br>  `{`  
&emsp;&emsp;`"Work-Canada": Canada,`<br>
&emsp;&emsp;`"Work-Germany": Germany,`<br>
`}`

## Application Settings

Modify these variables in  `config.py`:

-   `emails_number`: Number of recent emails to process (default: 50)
    
-   `repeat_time`: Interval between scans in minutes (default: 15)


## How It Works

1.  **Email Scanning**: The tool scans your Outlook inbox for recent emails
    
2.  **Sender Matching**: Compares sender email addresses and names against your configuration
    
3.  **Category Assignment**: Assigns appropriate Outlook categories to matched emails
    
4.  **Logging**: Records all categorization activities with timestamps
    
5.  **Automated Processing**: Repeats the process at regular intervals
    

## Logging

All categorization activities are logged to  `Logs/EmailCategorizationLog.yaml`  including:

-   Timestamp of processing
    
-   Sender email and name
    
-   Email subject
    
-   Assigned category
    
-   Message received time
    

## Error Handling

The application includes comprehensive error handling for:

-   Outlook connection failures
    
-   Missing inbox folders
    
-   Email processing errors
    
-   YAML file operations
    
-   Environment variable validation
    


## Security Notes

-   The application only reads and categorizes emails; it doesn't access email content beyond headers
    
-   All processing is done locally on your machine
    
-   No email data is transmitted externally
    
-   Logs contain sender information and subjects but not email content
    

## License

This project is provided as-is. Please review and test thoroughly before using in production environments.
