# College Placement Management System

A Flask-based web application for managing student placements, job postings, and company information.

## Features

- **Add Students**: Register students with their skills
- **Add Companies**: Register companies with industry information
- **Post Jobs**: Companies can post job openings
- **Apply for Jobs**: Students can apply for available positions
- **Record Placements**: Track student placements with companies
- **View Placements**: View all recorded placements

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3
- **Data Storage**: In-memory (session-based)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/college-placement-system.git
cd college-placement-system
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install flask
```

## Usage

Run the application:
```bash
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

## Project Structure

```
college-placement-system/
├── app.py                 # Main Flask application
├── models.py             # Data models
├── templates/            # HTML templates
│   ├── index.html
│   ├── add_student.html
│   ├── add_company.html
│   ├── post_job.html
│   ├── apply_job.html
│   ├── record_placement.html
│   ├── view_placements.html
│   └── static/
│       └── style.css    # Styling
└── README.md
```

## Future Enhancements

- Add database persistence (SQLite/PostgreSQL)
- User authentication & authorization
- Improved search & filtering
- Email notifications
- Dashboard with statistics

## License

MIT License

## Author

Your Name
