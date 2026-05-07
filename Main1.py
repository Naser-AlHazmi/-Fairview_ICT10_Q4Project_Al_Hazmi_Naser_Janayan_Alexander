from pyscript import display, document

class Classmate: # Classmate class to represent each classmate's information

    def __init__(self, name, section, favorite_subject): # Constructor to initialize the classmate's attributes

        self.name = name

        self.section = section

        self.favorite_subject = favorite_subject

    def introduce(self): # Method to return a formatted introduction string for the classmate

        return (

            f"Hello, my name is {self.name}. "

            f"I am in {self.section}, and my favorite subject is {self.favorite_subject}."

        )
    

classmates = [ # Predefined list of classmates with their information

    Classmate("Mustafa", "Emerald", "Mathematics"), # Each classmate is created using the Classmate class constructor

    Classmate("Ahmed", "Emerald", "Science"),

    Classmate("Abdulaziz", "Emerald", "English"),

    Classmate("Khalid", "Emerald", "Social Studies"),

    Classmate("Yasir", "Emerald", "Music"),

]


def list_classmates(event=None): # Function to list all classmates and their introductions ("event=None" allows this function to be called by a button click)

    introduction_lines = [f"<li>{classmate.introduce()}</li>" for classmate in classmates] # Create a list of introduction lines for each classmate

    output_html = ( # Format the output HTML to display the introductions in an ordered list

        "<ol>"

        + "".join(introduction_lines) # insertion of the data from the list of classmates into the HTML structure

        + "</ol>"

    )

    document.getElementById("output").innerHTML = output_html


def add_classmates(event=None): # Function to add a new classmate based on user input

    name = document.getElementById("name").value 

    section = document.getElementById("Section").value

    subject = document.getElementById("Subject").value

    if not name.strip() or not section.strip() or not subject.strip(): # Validate that all input fields are filled

        document.getElementById("output").innerHTML = (

            "<p style='color: #ffdddd;'>Please enter a valid name, section, and favorite subject.</p>"

        )

        return

    new_classmate = Classmate(name, section, subject) # Create a new Classmate object with the provided information

    classmates.append(new_classmate) # Add the new classmate to the list


    document.getElementById("name").value = "" # Clear the input fields after adding the classmate

    document.getElementById("Section").value = "" # Clear the section input field after adding the classmate

    document.getElementById("Subject").value = "" # Clear the subject input field after adding the classmate

    document.getElementById("output").innerHTML = "" # Clear the output field after adding the classmate

    document.getElementById("output").innerHTML = f"<p style='color: #bdf5bd;'>{name} added successfully!</p>" # Display a success message after adding the classmate