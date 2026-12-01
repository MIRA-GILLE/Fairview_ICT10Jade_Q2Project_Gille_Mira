
from pyscript import document

# List of registered Social Sciences Club members
members = [
    "Keisha Valiente",
    "Mira Gille",
    "Cameron Bufford",
    "Gian Ibit"
]

def CheckMem(e):
    # Get the first and last name entered by the user
    first = document.getElementById("firstName").value.strip()
    last = document.getElementById("lastName").value.strip()

    # Combine the first and last name
    fullName = first + " " + last

    # Check membership without considering capitalization
    result = fullName.casefold() in [member.casefold() for member in members]

    # Prepare the appropriate message
    message = (
        (not first or not last) and "Please enter both your first and last name."
        or result and f"Congratulations {fullName}! You are a member of the Social Sciences Club. See you there! :D"
        or f"Sorry {fullName}, you are not a member of the Social Sciences Club. Better luck next time! ;)"
    )

    # Display the result on the webpage
    document.getElementById("output1").innerText = message
