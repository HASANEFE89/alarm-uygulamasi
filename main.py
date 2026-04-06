from timer import start_timer


def main():
    
    seconds_input = input("How many seconds to wait? ")

    
    try:
        seconds = float(seconds_input)
    except ValueError:
        print("Error: Please enter a valid number.")
        return


    if seconds <= 0:
        print("Warning: Seconds must be greater than zero.")
        return

    
    message = input("What message should appear? ")

    print("Waiting...")

    
    start_timer(seconds, message)


if __name__ == "__main__":
    main()