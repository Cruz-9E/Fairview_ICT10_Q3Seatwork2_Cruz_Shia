from pyscript import document

teams = ["Blue Bears", "Red Bulldogs", "Yellow Tigers", "Green Hornets"]

def sign_up(e):
    reg = document.querySelector('input[name="registration"]:checked')
    clearance = document.querySelector('input[name="clearance"]:checked')
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value
    
    output = document.getElementById("output")
    
    # Check registration and clearance status. If the value is not "yes", the user is not eligible.
    if not reg or reg.value != "yes":
        output.innerHTML = "Please register online."
    elif not clearance or clearance.value != "yes":
        output.innerHTML = "Please get medical clearance."
        
    # Randomize the team based on grade and section.
    else:
        section_values = {"emerald": 1, "ruby": 2, "sapphire": 3, "topaz": 4, "jade": 5}
        team_index = (int(grade) + section_values[section]) % 4
        team = teams[team_index]
        output.innerHTML = f"Congratulations! Your team: <strong>{team}</strong>" 
    # For example, 7-Emerald would be 7+1 = 8 % 4 = 0
    # This would result into 7-Emerald being placed into Blue Bears (as Blue Bears is index 0).
