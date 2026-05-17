from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # 1. Simulating dynamic user information data
    user_profile = {
        "name": "Alex Mercer",
        "role": "Full Stack Developer"
    }
    
    # 2. Simulating a dynamic array of items pulled from a database
    task_list = [
        {"title": "Setup PostgreSQL Database Connection", "completed": True},
        {"title": "Design REST API Endpoint for user authentication", "completed": False},
        {"title": "Implement Jinja2 Dynamic Template Layouts", "completed": False},
        {"title": "Write unit tests for checkout view pipeline", "completed": True}
    ]
    
    # 3. Passing the data directly to render_template
    return render_template(
        'index.html', 
        page_title="Dashboard | Task Manager", 
        user=user_profile, 
        tasks=task_list
    )

if __name__ == '__main__':
    # Runs a local development server at http://127.0.0.1:5000
    app.run(debug=True)