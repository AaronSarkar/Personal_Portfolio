# Portfolio Website

A modern, responsive portfolio website built with Flask and Three.js, featuring interactive 3D CAD model visualization.

## Features

- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Interactive 3D Models**: Display CAD projects with fully interactive 3D viewers
- **Modern UI**: Clean, professional design with smooth animations
- **Project Categories**: Support for different project types (3D/CAD, Web, Data Science)
- **Easy Customization**: Simple data structure for adding/editing projects

## Getting Started

### Prerequisites
- Python 3.7+
- Flask (included in requirements.txt)

### Installation

1. Make sure your virtual environment is activated:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run the application:
   ```powershell
   flask run
   ```

4. Open your browser and go to `http://localhost:5000`

## Customizing Your Portfolio

### Adding Your Projects

Edit the `projects` list in `app.py` to add your actual projects:

```python
projects = [
    {
        'id': 1,
        'title': 'Your Project Name',
        'description': 'Project description here',
        'type': '3d',  # Options: '3d', 'web', 'data'
        'image': '/static/images/your_preview.jpg',
        'model': '/static/models/mte_380_project.glb',  # For 3D projects
        'technologies': ['SolidWorks', 'Python', 'etc'],
        'link': 'https://github.com/yourusername/project',
        'demo': 'https://your-live-demo.com'  # Optional
    }
]
```

### Adding 3D Models

1. Export your CAD models as `.glb` files (GLTF binary format)
   - From SolidWorks: Use SolidWorks Visualize or online converters
   - From Fusion 360: File > Export > select glTF format
   - From Blender: File > Export > glTF 2.0

2. Place your `.glb` files in the `static/models/` folder

3. Update the `model` field in your project data to point to your file

4. Uncomment the model loading section in `project_detail.html` (lines marked with comments)

### Adding Project Images

1. Add preview images to `static/images/`
2. Update the `image` field in your project data
3. Recommended image size: 800x600px or similar aspect ratio

### Customizing Personal Information

Update the following sections in `templates/index.html`:

1. **Hero Section**: Change the title and description
2. **About Section**: Update your bio and skills
3. **Contact Section**: Add your real email and social media links

Update the footer links in `templates/base.html`:
- GitHub profile
- LinkedIn profile
- Email address

### Styling Customization

The website uses Tailwind CSS for styling. You can:
- Modify colors by changing the gradient classes (`gradient-bg`)
- Update the color scheme in the project cards
- Customize the 3D viewer background in the CSS section

### Project Types

The portfolio supports three main project types:

1. **3D/CAD Projects** (`type: '3d'`):
   - Features interactive 3D model viewer
   - Perfect for mechanical designs, architecture, etc.

2. **Web Applications** (`type: 'web'`):
   - Can include demo links
   - Great for software projects

3. **Data Science Projects** (`type: 'data'`):
   - Ideal for analysis, ML, and visualization projects

## File Structure

```
Portfolio/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── templates/
│   ├── base.html                  # Base template with navigation
│   ├── index.html                 # Homepage
│   └── project_detail.html        # Individual project pages
└── static/
    ├── images/                    # Project preview images
    └── models/                    # 3D model files (.glb)
```

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **3D Graphics**: Three.js with GLTF loader
- **Icons**: Font Awesome
- **Responsive**: Mobile-first design

## Tips for Best Results

### 3D Models
- Keep file sizes under 10MB for good loading performance
- Use compressed textures when possible
- Test your models in the viewer to ensure proper scaling

### Images
- Optimize images for web (compress to reasonable file sizes)
- Use consistent aspect ratios for a clean grid layout
- Consider using WebP format for better compression

### Performance
- The 3D viewer automatically handles model scaling and centering
- Models are loaded asynchronously for better page performance
- Placeholder geometry is shown while models load

## Deployment

For production deployment, consider:
- Using a production WSGI server like Gunicorn
- Serving static files through a CDN or nginx
- Enabling GZIP compression for 3D models
- Adding SSL certificates for HTTPS

## Support

If you need help customizing your portfolio:
1. Check the comments in the code for guidance
2. Refer to the Flask and Three.js documentation
3. Test changes locally before deploying

## License

This portfolio template is free to use and modify for your personal projects.