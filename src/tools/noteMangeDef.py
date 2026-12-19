import json
def load_notes():
    try:
        with open('notes.txt', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def show_all_notes(notes):
    # print(notes)
    return notes

def add_new_notes(note):
    pass

def update_note(note):
    pass

def delete_note(note):
    pass