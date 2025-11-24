from pyscript import display, document

dance_info = {
    'Name': 'Dance Club',
    'Description': 'Dancing, choreography, and performances.',
    'Meeting_Time': 'Wednesdays 3:30–5:00 PM',
    'Location': 'Room 405',
    'Advisor': 'Mr. Marutani',
    'Category': 'Dancing, freestyle, hip-hop'
}

glee_info = {
    'Name': 'Glee Club',
    'Description': 'Singing, and performing for fun and competitions.',
    'Meeting_Time': 'Mondays 4:00–5:00 PM',
    'Location': 'Room 210',
    'Advisor': 'Ms. Loyola',
    'Category': 'Singing'
}

science_info = {
    'Name': 'Science Club',
    'Description': 'Hands-on experiments and science fairs.',
    'Meeting_Time': 'Fridays 2:30–4:00 PM',
    'Location': 'Lab 2',
    'Advisor': 'Sr. Castano/Calpo',
    'Category': 'Academics'
}

math_info = {
    'Name': 'Math Club',
    'Description': 'Exploring advanced math topics and competitions.',
    'Meeting_Time': 'Tuesdays 3:30–6:00 PM',
    'Location': 'Room 308',
    'Advisor': 'Mr. Ferma',
    'Category': 'Academics'
}

CLUBS = {
    'dance': dance_info,
    'glee': glee_info,
    'science': science_info,
    'math': math_info
}

def show_club(e):
    sel = document.getElementById("club_select")
    key = sel.value
    club = CLUBS[key]
    out = document.getElementById("club_info")

    html = f"""
    <h5>{club['Name']}</h5>
    <p><strong>Description:</strong> {club['Description']}</p>
    <p><strong>Meeting Time:</strong> {club['Meeting_Time']}</p>
    <p><strong>Location:</strong> {club['Location']}</p>
    <p><strong>Advisor:</strong> {club['Advisor']}</p>
    <p><strong>Category:</strong> {club['Category']}</p>
    """

    out.innerHTML = html
