from config import main_mail, emails_number, repeat_time
from set_categories import set_categories
import time
from datetime import datetime, timedelta


def main():
    print(main_mail)
    start_time = datetime.now()
    end_time = start_time + timedelta(hours=1)

    while datetime.now() < end_time:
        set_categories(main_mail, emails_number)
        print(f"Executed at {datetime.now().strftime('%H:%M:%S')}")
        time.sleep(repeat_time * 60)


if __name__ == "__main__":
    main()