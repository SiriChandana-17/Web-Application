from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus.tables import Table, TableStyle
from reportlab.platypus.flowables import HRFlowable
from reportlab.platypus.doctemplate import PageTemplate
from reportlab.platypus.frames import Frame
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from reportlab.platypus import Image
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.graphics import renderPDF

pdf_path = "/mnt/data/task_management_web_application.pdf"

doc = SimpleDocTemplate(
    pdf_path,
    pagesize=letter,
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=30
)

styles = getSampleStyleSheet()
story = []

title = "Task Management Web Application"
story.append(Paragraph(title, styles['Title']))
story.append(Spacer(1, 12))

intro = """
This document presents the design and development overview of a Task Management Web Application.
The application allows users to create, update, delete, and track tasks efficiently through a modern web interface.
"""
story.append(Paragraph(intro, styles['BodyText']))
story.append(Spacer(1, 12))

# Features
story.append(Paragraph("Core Features", styles['Heading1']))

features = [
    ["Feature", "Description"],
    ["User Authentication", "Register and login securely."],
    ["Create Tasks", "Add new tasks with title, description, due date, and priority."],
    ["Update Tasks", "Edit task details and change status."],
    ["Delete Tasks", "Remove unnecessary tasks."],
    ["Track Progress", "Mark tasks as Pending, In Progress, or Completed."],
    ["Dashboard", "View task statistics and summaries."],
    ["Responsive Design", "Works on mobile and desktop devices."]
]

table = Table(features, colWidths=[180, 320])
table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#4F81BD")),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('GRID', (0,0), (-1,-1), 1, colors.black),
    ('BACKGROUND', (0,1), (-1,-1), colors.beige),
    ('BOTTOMPADDING', (0,0), (-1,0), 10),
]))
story.append(table)
story.append(Spacer(1, 16))

# Tech stack
story.append(Paragraph("Suggested Technology Stack", styles['Heading1']))

stack_text = """
<b>Frontend:</b> HTML, CSS, JavaScript, React.js<br/>
<b>Backend:</b> Node.js with Express.js<br/>
<b>Database:</b> MongoDB<br/>
<b>Authentication:</b> JWT (JSON Web Tokens)<br/>
<b>Deployment:</b> Vercel / Render / Netlify
"""
story.append(Paragraph(stack_text, styles['BodyText']))
story.append(Spacer(1, 12))

# Architecture
story.append(Paragraph("Application Workflow", styles['Heading1']))

workflow = """
1. User registers or logs into the application.<br/>
2. The dashboard displays all tasks and their status.<br/>
3. Users can add new tasks using a form.<br/>
4. Tasks can be updated, deleted, or marked complete.<br/>
5. Task information is stored in the database and updated in real-time.
"""
story.append(Paragraph(workflow, styles['BodyText']))
story.append(Spacer(1, 12))

# Sample UI description
story.append(Paragraph("User Interface Modules", styles['Heading1']))

ui_text = """
• Login Page<br/>
• Registration Page<br/>
• Dashboard Page<br/>
• Task Creation Form<br/>
• Task List View<br/>
• Task Detail / Edit Page
"""
story.append(Paragraph(ui_text, styles['BodyText']))
story.append(Spacer(1, 12))

# Sample code snippets
story.append(Paragraph("Sample Backend API (Node.js + Express)", styles['Heading1']))

backend_code = """
app.post('/tasks', async (req, res) => {
    const task = new Task(req.body);
    await task.save();
    res.status(201).send(task);
});

app.get('/tasks', async (req, res) => {
    const tasks = await Task.find();
    res.send(tasks);
});
"""

story.append(Preformatted(backend_code, styles['Code']))
story.append(Spacer(1, 12))

story.append(Paragraph("Sample React Component", styles['Heading1']))

react_code = """
function TaskCard({ task }) {
    return (
        <div className="task-card">
            <h3>{task.title}</h3>
            <p>{task.description}</p>
            <span>{task.status}</span>
        </div>
    );
}
"""

story.append(Preformatted(react_code, styles['Code']))
story.append(Spacer(1, 12))

# Database schema
story.append(Paragraph("Database Schema Example", styles['Heading1']))

schema_code = """
{
    title: String,
    description: String,
    status: String,
    priority: String,
    dueDate: Date,
    createdAt: Date
}
"""

story.append(Preformatted(schema_code, styles['Code']))
story.append(Spacer(1, 12))

# Conclusion
story.append(Paragraph("Conclusion", styles['Heading1']))

conclusion = """
The Task Management Web Application improves productivity by helping users organize and monitor their daily activities.
The application is scalable, user-friendly, and suitable for students, teams, and organizations.
"""
story.append(Paragraph(conclusion, styles['BodyText']))
story.append(Spacer(1, 20))

story.append(HRFlowable(width="100%"))
story.append(Spacer(1, 8))
story.append(Paragraph("Prepared using Python and ReportLab.", styles['Italic']))

doc.build(story)

print(f"PDF generated successfully at: {pdf_path}")