from js import document

# class being classmates -- new lesson topic
class Classmate:
    def __init__(self, name, sect, fabsub):
        self.name = name
        self.sect = sect
        self.fabsub = fabsub

    def introduce(self):
        return f"What is up!!! My name is {self.name} from {self.sect}. My favorite subject is {self.fabsub}!!!."


# list of preexisting classmates
classmates = [
    Classmate("Jairo", "Emerald", "Math"),
    Classmate("Jason", "Emerald", "Eating"),

    Classmate("Jean", "Emerald", "ICT"),

    Classmate("billyboy", "Opal", "CAT"),

    Classmate("Arlo", "Opalite", "Social Studies")
]


# add classmates through here which will be inputted via the index
def add_classmate(event):
    name = document.getElementById("name").value
    sect = document.getElementById("sect").value
    fabsub = document.getElementById("fabsub").value

    new_student = Classmate(name, sect, fabsub)
    classmates.append(new_student) #previous leesson, appends the new students to the list

    document.getElementById("resulta").innerHTML = "Classmate added"


# shows classmate list, and if added someone, that will also appear to the list
def show_list(event):
    output_text = "<b> Classmate List:</b><br><br>"

# loop here to determine classmate list
    for student in classmates:
        output_text += student.introduce() + "<br>"

    document.getElementById("resulta").innerHTML = output_text