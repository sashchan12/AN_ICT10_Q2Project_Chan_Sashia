from pyscript import document

# Predefined club sets
varsity = {"Joe Kerr", "Sheldon Cooper", "Billy Sparks"}
science_club = {"Alice Blue", "Anita Bath", "Ella Vator", "Eileen Dover"}
computer_club = {"Tam Nguyen", "Juanito Lakarin", "Francisco Portero", "Justin Case"}
math_club = {"Ligaya Anonuevo", "Restituto Fruto", "Paige Turner"}


def format_members(member_set):
    """Sorts the names of the members"""
    lines = ""
    for person in sorted(member_set):
        lines += f"<p class='mb-1'>• {person}</p>"
    return lines


def show_clubs():
    """Update all four club cards on the page"""

    document.getElementById("members-varsity").innerHTML = format_members(varsity)
    document.getElementById("members-science").innerHTML = format_members(science_club)
    document.getElementById("members-computer").innerHTML = format_members(computer_club)
    document.getElementById("members-math").innerHTML = format_members(math_club)


def add_member(event):
    """Gets the user input of the first and last names"""

    first = document.getElementById("first-name").value.strip()
    last = document.getElementById("last-name").value.strip()
    status = document.getElementById("status_message")

    # Stop if either name field is empty
    if first == "" or last == "":
        status.textContent = "Please enter both first and last names."
        return

    full_name = f"{first} {last}"
    selected_club = document.querySelector('input[name="club"]:checked').value

    # Add member to the selected club set
    if selected_club == "varsity":
        varsity.add(full_name)
    elif selected_club == "science":
        science_club.add(full_name)
    elif selected_club == "computer":
        computer_club.add(full_name)
    elif selected_club == "math":
        math_club.add(full_name)

    # Clear inputs, show status message, and refresh display
    document.getElementById("first-name").value = ""
    document.getElementById("last-name").value = ""
    status.textContent = f"{full_name} has been added!"
    show_clubs()


# Show initial club lists when the page loads
show_clubs()