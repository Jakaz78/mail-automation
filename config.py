import os


Canada = {"test@mail.com", }

Germany = {"test1@mail.com", "test2@mail.com"}

Poland = {"John Burger"}

Spain = {"Mctest@mail.com"}

Sweden = {"kfc@mail.com"}

Norway = {"nic@test.pl"}

USA = {"t.mand@git.eu"}

scopes = {
    "Adam": Canada,
    "John": Germany | Poland,
    "Jacob": Spain,
    "Jean": Sweden,
    "Monica": Norway,
    "Robert": USA,
    }


dictionary = {email: name for name, email_set in scopes.items() for email in email_set}


base_dir = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(base_dir, "Logs", "EmailCategorizationLog.yaml")

emails_number = 50
repeat_time = 15 # minutes

main_mail = os.environ.get("main_mail")
