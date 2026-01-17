class Student:
    def __init__(self, student_id, name, skills):
        self.student_id = student_id
        self.name = name
        self.skills = skills

    def __str__(self):
        return f"Student {self.student_id}: {self.name}, skills: {','.join(self.skills)}"
    

class Company:
    def __init__(self, company_id, name, industry):
        self.company_id = company_id
        self.name = name
        self.industry = industry

    def __str__ (self):
        return f"Company {self.company_id}: {self.name} ({self.industry})"
    

class JobPosting:
    def __init__ (self, job_id, company, title, requirements):
        self.job_id = job_id
        self.company = company
        self.title = title
        self.requirements = requirements
    
    def __str__(self):
        return f"Job {self.job_id}: {self.title} at {self.company.name}, Req: {','.join(self.requirements)}"
    

class Application:
    def __init__(self, student, job, status='applied'):
        self.student = student
        self.job = job
        self.status = status

    def __str__(self):
        return f"Application: {self.student.name} for {self.job.title} - status: {self.status}"


class Placement:
    def __init__(self, student, company, job, date):
        self.student = student
        self.company = company
        self.job = job
        self.date = date

    def __str__(self):
        return f"Placement: {self.student.name} at {self.company.name} as {self.job.title} on {self.date}"
    