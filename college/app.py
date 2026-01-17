from flask import Flask, render_template, request, redirect, url_for
from models import Student, Company, JobPosting, Application, Placement
import datetime

app = Flask(__name__, static_folder='templates/static', static_url_path='/static')

students = []
companies = []
jobs = []
applications = []
placements = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        student_id = request.form['student_id']
        name = request.form['name']
        skills = request.form['skills'].split(',')
        students.append(Student(student_id, name, [s.strip()for s in skills]))
        return redirect(url_for('index'))
    return render_template('add_student.html')

@app.route('/add_company', methods=['GET', 'POST'])
def add_company():
    if request.method == 'POST':
        company_id = request.form['company_id']
        name = request.form['name']
        industry = request.form['industry']
        companies.append(Company(company_id, name, industry))
        return redirect(url_for('index'))
    return render_template('add_company.html')

@app.route('/post_job', methods=['GET', 'POST'])
def post_job():
    if request.method == 'POST':
        job_id = request.form['job_id']
        company_id = request.form['company_id']
        company = next((c for c in companies if c.company_id == company_id), None)
        if not company:
            return "Company not found!!", 400
        title = request.form['title']
        requirements = request.form['requirements'].split(',')
        jobs.append(JobPosting(job_id, company, title, [r.strip() for r in requirements]))
        return redirect(url_for('index'))
    return render_template('post_job.html', companies=companies)

@app.route('/apply_job', methods=['GET', 'POST'])
def apply_jobs():
    if request.method == 'POST':
        student_id = request.form['student_id']
        job_id = request.form['job_id']
        student = next((s for s in students if s.student_id == student_id), None)
        job = next ((j for j in jobs if j.job_id == job_id), None)
        if not student or not job:
            return "Student or job not found!", 400
        applications.append(Application(student, job))
        return redirect(url_for('index'))
    return render_template('apply_job.html', students = students, jobs = jobs)

@app.route('/record_placement', methods=['GET', 'POST'])
def record_placement():
    if request.method == 'POST':
        student_id = request.form['student_id']
        company_id = request.form['company_id']
        job_id = request.form['job_id']
        date = request.form['date']
        student = next((s for s in students if s.student_id == student_id), None)
        company = next((c for c in companies if c.company_id == company_id), None)
        job = next((j for j in jobs if j.job_id == job_id), None)
        if not student or not company or not job:
            return "Invalid Ids!!", 400
        placements.append(Placement(student, company, job, date))
        return redirect(url_for('index'))
    return render_template('record_placement.html', students = students, companies = companies, jobs = jobs)

@app.route('/view_placements')
def view_placements():
    return render_template('view_placements.html', placements = placements)

if __name__ == '__main__':
    app.run(debug=True)