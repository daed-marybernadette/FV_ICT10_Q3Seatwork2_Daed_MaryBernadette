from pyscript import document

def intrams_checker(e):
    registration = document.querySelector('input[name="reg"]').value
    clearance = document.querySelector('input[name="med"]').value
    section = document.querySelector('input[name="section"]').value
    grade_level = document.querySelector('input[name="grade"]').value

    if registration != 'regyes':
        document.getElementById("result").innerText = "You haven't registered yet, Ask you PE Teacher on how to register."
    elif clearance != 'medyes':
        document.getElementById("result").innerText = "You haven't submitted your medical clearance, Ask the clinic for assistance."
    elif section == 'emerald' and clearance == 'medyes' and registration == 'regyes' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("result").innerText = "Congrats! You are in Red Bulldogs for Intrams 2026."
    elif section == 'ruby' and clearance == 'medyes' and registration == 'regyes' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("result").innerText = "Congrats! You are in Green Hornets for Intrams 2026."
    elif section == 'sapphire' and clearance == 'medyes' and registration == 'regyes' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("result").innerText = "Congrats! You are in Yellow Tigers for Intrams 2026."
    elif section == 'topaz' and clearance == 'medyes' and registration == 'regyes' or grade_level == '7' or grade_level == '8' or grade_level == '9' or grade_level == '10':
        document.getElementById("result").innerText = "Congrats! You are in Blue Bears for Intrams 2026."
    else:
        document.getElementById("result").innerText = "Invalid section selected."