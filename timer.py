import time


def start_timer(seconds, message):
    """Wait for the given number of seconds, then show the message."""

    time.sleep(seconds)

    print("Time is up!")
    print(message)