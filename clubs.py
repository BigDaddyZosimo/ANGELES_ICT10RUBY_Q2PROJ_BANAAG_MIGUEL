from pyscript import document

club_rosters = {
    "Robotics Club": ["Lara", "Kenji", "Sofia", "Mika"],
    "Varsity Basketball": ["Miguel", "Dwight", "Kenji", "Sofia"],
    "Glee Club": ["Mar", "Bea", "Chloe", "Hannah"],
    "Science Club": ["Gabriel", "Ethan", "Lara", "Rina"]
}


def display_members(event):
    selected_club = document.querySelector("#club_select").value
    output = document.querySelector("#members_result")

    members = club_rosters.get(selected_club)

    if members:
        member_items = ""
        for person in members:
            member_items += "<li>" + person + "</li>"

        output.innerHTML = (
            "<b>" + selected_club + " Members (" + str(len(members)) + "):</b>"
            "<ul class='mb-0 mt-2'>" + member_items + "</ul>"
        )
    else:
        output.innerHTML = "No members found for this club."
