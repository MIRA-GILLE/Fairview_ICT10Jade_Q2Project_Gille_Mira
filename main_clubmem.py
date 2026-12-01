
from pyscript import display, document

# Initial club members
members = {'Alice', 'Bob', 'Charlie'}


def add_member(e):
    # Get the input values
    input_first_name = document.getElementById("input1").value.strip()
    input_last_name = document.getElementById("input2").value.strip()

    # Check if both fields are filled
    if not input_first_name or not input_last_name:
        document.getElementById("output2").innerText = "Please enter both names."
        return

    # Create a set for the new member
    new_member_set = {f"{input_last_name} {input_first_name}"}

    # Combine the existing members and new member
    all_members = members | new_member_set

    # Update the member set
    members.update(new_member_set)

    # Count all members
    total_members = len(all_members)

    # Sort members alphabetically
    member_list = "<br>".join(sorted(all_members))

    # Display the members
    document.getElementById("output1").innerHTML = (
        f"All Members:<br>{member_list}"
    )

    # Display the total
    document.getElementById("output2").innerText = (
        f"Total Members: {total_members}"
    )

    # Clear the input fields
    document.getElementById("input1").value = ""
    document.getElementById("input2").value = ""
