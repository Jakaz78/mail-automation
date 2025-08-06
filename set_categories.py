
import win32com.client
import traceback
from datetime import datetime
from config import dictionary, log_path
from yaml_append import append_to_yaml_log


def set_categories(email_address, emails_number):

    """
        Scans the latest emails and assigns categories based on the sender.

        Parameters:
        -----------
        email_address : string
            Main mail for searching
        emails_number : int
            The number of most recent emails to process.

        Functionality:
        --------------
        - Retrieves the specified number of recent emails.
        - Skips reminder emails, calendar invites, and automated notifications.
        - Assigns a category to each email based on the sender's address or domain.
    """
    try:
        outlook = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")
    except Exception as e:
        print(f"Outlook connection error: {e}")
        return

    for folder in outlook.Folders:
        if email_address.lower() in folder.Name.lower():
            print(f"Checking mail {folder.Name}")

            inbox = None
            for f in folder.Folders:
                if f.Name.lower() == "inbox":
                    inbox = f
                    break

            if not inbox:
                print(f"'Inbox' folder not found in {folder.Name}")
                continue

            messages = inbox.Items
            messages.Sort("[ReceivedTime]", True)

            if not messages or len(messages) == 0:
                print(f"No messages found in {folder.Name}")
                continue

            for i in range(min(emails_number, len(messages))):
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                message = messages[i]
                if message.Class == 43 and message.Categories == "":
                    try:

                        category = "out of scope"
                        sender_email = message.SenderEmailAddress.lower()
                        sender_name = message.SenderName.lower()

                        for key in dictionary:
                            key_lower = key.lower()
                            if key_lower in sender_email or key_lower in sender_name:
                                category = dictionary[key]
                                break

                        message.Categories = category
                        message.Save()
                        print(f"'{category}' set for message from {message.SenderEmailAddress}")

                        entry_data = {
                            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "sender_email": message.SenderEmailAddress,
                            "sender_name": message.SenderName,
                            "subject": message.Subject,
                            "category": category,
                            "message_timestamp": message.ReceivedTime.strftime("%Y-%m-%d %H:%M:%S")
                        }
                        append_to_yaml_log(log_path, entry_data)

                    except Exception as e:
                        print("Error:", e)
                        traceback.print_exc()
                        error_entry = f"[{timestamp}] Error in message processing: {e}\n"
                        with open(log_path, "a", encoding="utf-8") as log_file:
                            log_file.write(error_entry)

