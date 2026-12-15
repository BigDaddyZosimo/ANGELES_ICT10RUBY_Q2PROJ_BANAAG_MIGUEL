from pyscript import document

robotics_club = {"Lara", "Kenji", "Sofia", "Mika"}
varsity_club = {"Kenji", "Miguel", "Dwight", "Sofia"}


def check_member(event):
    raw_name = document.querySelector("#student_name").value.strip()
    name = raw_name.capitalize()
    output = document.querySelector("#member_result")

    if raw_name == "":
        output.innerHTML = "Please enter a student name."
        return

    in_robotics = name in robotics_club
    in_varsity = name in varsity_club

    if in_robotics and in_varsity:
        output.innerHTML = "<b>" + name + "</b> is a member of <b>BOTH</b> Robotics Club and Varsity!"
    elif in_robotics:
        output.innerHTML = "<b>" + name + "</b> is an official member of the <b>Robotics Club</b>."
    elif in_varsity:
        output.innerHTML = "<b>" + name + "</b> is an official member of the <b>Varsity Club</b>."
    else:
        output.innerHTML = "<b>" + raw_name + "</b> is not registered in any club yet."
