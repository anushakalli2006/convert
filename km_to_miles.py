import sys

def km_to_miles(km):
    return km * 0.621371

if __name__ == "__main__":
    try:
        km = float(sys.argv[1])
    except IndexError:
        km = float(input("Enter kilometers: "))
    except ValueError:
        print("Please enter a valid number.")
        sys.exit(1)

    print("Miles:", km_to_miles(km))

