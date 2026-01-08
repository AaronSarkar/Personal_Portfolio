from flask import Flask, render_template

app = Flask(__name__)

# Sample project data - you can modify this with your actual projects
projects = [
    {
        'id': 1,
        'title': 'Line Following Robot With Camera',
        'description': 'A detailed 3D mechanical design showcasing advanced CAD modeling techniques.',
        'description_long': 'This mechatronics project involved designing and building an autonomous line-following robot equipped with computer vision capabilities. The objective of the robot was to pick up and rescue a lego figure situated on an obstacle course. The robot uses a Raspberry Pi for processing, OpenCV for image recognition, and custom mechanical components designed in SolidWorks. The system demonstrates integration of mechanical design, embedded programming, and computer vision algorithms to create a fully autonomous navigation system.',
        'type': 'mechatronics',
        'image': '/static/images/mte_380_image.jpg',
        'gallery': ['/static/images/mte_380_image.jpg'],
        'model': '/static/models/mte_380_project.glb',
        'technologies': ['SolidWorks', 'RaspBerry PI', 'OpenCV'],
        'link': 'https://github.com/yourusername/cad-project-1'
    },
    {
        'id': 2,
        'title': 'NBA Scores Prediction',
        'description': 'A full-stack web application built with modern technologies.',
        'type': 'data',
        'image': '/static/images/NBA_image.jpg',
        'gallery': ['/static/images/NBA_image.jpg'],
        'technologies': ['Python', 'Raspberry PI', 'JavaScript', 'HTML/CSS'],
        'link': 'https://github.com/AaronSarkar/NBAStatGuesser'
    },
    {
        'id': 3,
        'title': 'Plant Box',
        'description': 'Complex assembly design with multiple components and advanced surfacing.',
        'type': 'mechatronics',
        'image': '/static/images/plant_box_image.jpg',
        'gallery': ['/static/images/plant_box_image.jpg'],
        'model': '/static/models/plant_box_project.glb',
        'technologies': ['SolidWorks', 'ESP32'],
        # 'link': 'https://github.com/yourusername/cad-project-2'
    },
    {
        'id': 4,
        'title': 'PCA Analysis on Student Portuguese Scores',
        'description': 'Machine learning project analyzing complex datasets with visualization.',
        'type': 'data',
        'image': '/static/images/data_science_one.jpg',
        'gallery': ['/static/images/data_science_one.jpg'],
        'technologies': ['Python', 'Pandas', 'Scikit-learn', 'Matplotlib', 'NumPy'],
        'link': 'https://github.com/AaronSarkar/portuguese_student_score_analysis'
    },
    {
        'id': 5,
        'title': '3D Printer Web Scraper',
        'description': 'Dimensionality reduction study performed on a portugeuse scores dataset.',
        'type': 'data',
        'image': '/static/images/printer_image.jpg',
        'gallery': ['/static/images/printer_image.jpg'],
        'technologies': ['Python', 'OpenAI', 'Selenium', 'Pandas'],
        'link': 'https://github.com/AaronSarkar/3D_Printer_Webscrape'
    },
    {
        'id': 6,
        'title': 'IronBot',
        'description': 'A 2 wheel balancing robot that can be operated with an iron man glove and by voice.',
        'type': 'mechatronics',
        'image': '/static/images/ironbot_1.jpg',
        'gallery': ['/static/images/ironbot_1.jpg', '/static/images/ironbot_2.jpg','/static/images/ironbot_3.jpg'],
        'technologies': ['Python', 'ESP32', 'Electrical Soldering', 'SolidWorks'],
        'link': 'https://github.com/maminsed/ironBot'
    },
    {
        'id': 7,
        'title': 'Convolutional Neural Network from Scratch',
        'description': 'A Convolutional neural network developed from scratch, performing each mathematical operation individually',
        'type': 'data',
        'image': '/static/images/convolution_1.jpg',
        'gallery': ['/static/images/convolution_1.jpg', '/static/images/convolution_2.jpg'],
        'technologies': ['Python', 'NumPy', 'Pandas', 'Keras', 'SciPy'],
        'link': 'https://github.com/AaronSarkar/Convolutional-Neural-Network'
    },
    {
        'id': 8,
        'title': 'Neural Network from Scratch',
        'description': 'A Convolutional neural network developed from scratch, performing each mathematical operation individually',
        'type': 'data',
        'image': '/static/images/neural_image.jpg',
        'gallery': ['/static/images/neural_image.jpg', '/static/images/neural_image_1.jpg'],
        'technologies': ['Keras', 'NumPy'],
        'link': 'https://github.com/AaronSarkar/Neural-Network'
    }
]

@app.route('/')
def index():
    return render_template('index.html', projects=projects)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    project = next((p for p in projects if p['id'] == project_id), None)
    if not project:
        return "Project not found", 404
    return render_template('project_detail.html', project=project)

@app.route('/test-models')
def test_models():
    return render_template('model_test.html')

@app.route('/simple-test')
def simple_test():
    return render_template('simple_test.html')

@app.route('/gallery-debug')
def gallery_debug():
    return render_template('gallery_debug.html')

@app.route('/gallery-debug-7')
def gallery_debug_7():
    return render_template('gallery_debug_7.html')

@app.route('/3d-debug')
def debug_3d():
    return render_template('3d_debug.html')

@app.route('/debug')
def debug():
    import os
    models_dir = os.path.join(app.static_folder, 'models')
    files = []
    if os.path.exists(models_dir):
        for f in os.listdir(models_dir):
            if f.endswith('.glb'):
                path = os.path.join(models_dir, f)
                size = os.path.getsize(path)
                files.append(f"{f} ({size} bytes)")
    else:
        files = ["Models directory not found"]
    
    return f"<h1>Debug Info</h1><h2>Model Files:</h2><ul>{''.join(['<li>' + f + '</li>' for f in files])}</ul><p><a href='/test-models'>Test Models</a></p>"

if __name__ == '__main__':
    app.run(debug=True)