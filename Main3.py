from pyscript import display, document

# Define class activities data with captions and descriptions
class_activities = [
    {
        "title": "Mathematics Lesson",
        "description": "Interactive problem-solving session focusing on algebraic concepts",
        "image": "math_lesson.jpg"
    },
    {
        "title": "Science Experiment",
        "description": "Hands-on laboratory activity demonstrating chemical reactions",
        "image": "science_experiment.jpg"
    },
    {
        "title": "Group Discussion",
        "description": "Collaborative learning where students share ideas and perspectives",
        "image": "group_discussion.jpg"
    },
    {
        "title": "English Presentation",
        "description": "Student presentations showcasing literature analysis and communication skills",
        "image": "english_presentation.jpg"
    },
    {
        "title": "Class Project",
        "description": "Team-based project combining creativity and technical skills",
        "image": "class_project.jpg"
    },
    {
        "title": "Computer Lab",
        "description": "Coding and technology session where students develop practical skills",
        "image": "computer_lab.jpg"
    },
    {
        "title": "Field Trip",
        "description": "Educational excursion enhancing real-world learning experience",
        "image": "field_trip.jpg"
    },
    {
        "title": "Class Assembly",
        "description": "School-wide gathering featuring student performances and announcements",
        "image": "class_assembly.jpg"
    }
]

def generate_gallery():
    """Generate HTML for the photo gallery with image placeholders"""
    gallery_html = ""
    
    for activity in class_activities:
        # Create a gallery item for each activity with image placeholder
        item_html = f"""
        <div class="gallery-item">
            <div class="gallery-image">
                <img src="{activity['image']}" alt="{activity['title']}" onerror="this.parentElement.innerHTML='<div style=\'display: flex; align-items: center; justify-content: center; height: 100%; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; font-size: 14px; text-align: center; padding: 10px;\'>Click to add image file<br><strong>{activity['image']}</strong></div>'">
            </div>
            <div class="gallery-caption">
                {activity['title']}
            </div>
            <div class="gallery-description">
                {activity['description']}
            </div>
        </div>
        """
        gallery_html += item_html
    
    # Insert the gallery HTML into the page
    gallery_container = document.getElementById("gallery")
    gallery_container.innerHTML = gallery_html

# Call the function to generate the gallery when the page loads
generate_gallery()
