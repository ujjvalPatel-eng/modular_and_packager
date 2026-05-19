import datetime as dt
import time


def show_current_time():
    current_time = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\nCurrent Time:", current_time)


def stopwatch():
    print("\nPress Ctrl + C to stop the stopwatch.\n")

    start_time = time.time()

    try:
        while True:
            elapsed_time = time.time() - start_time

            mins, secs = divmod(elapsed_time, 60)
            hours, mins = divmod(mins, 60)

            timer = f"{int(hours):002}:{int(mins):02}:{int(secs):02}"

            print(f"\rStopwatch: {timer}", end="")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\n\nStopwatch stopped.")


def custom_date_formatter():
    current_date = dt.datetime.now()

    print("\nExamples of format codes:")
    print("%d = Day")
    print("%m = Month")
    print("%Y = Year")
    print("%H = Hour")
    print("%M = Minute")
    print("%S = Second")
    print("%A = Weekday")
    print("%B = Month Name")

    custom_format = input("\nEnter your custom date format: ")

    formatted_date = current_date.strftime(custom_format)

    print("\nFormatted Date:", formatted_date)


def date_difference():
    print("\nEnter dates in DD/MM/YYYY format")

    date1 = input("Enter first date: ")
    date2 = input("Enter second date: ")

    d1 = dt.datetime.strptime(date1, "%d/%m/%Y")
    d2 = dt.datetime.strptime(date2, "%d/%m/%Y")

    difference = abs(d2 - d1)

    print("\nDifference Between Dates:")
    print(f"Days: {difference.days}")
