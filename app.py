from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from docx import Document
import pypandoc

# Resume text in markdown
resume_md = """
# Gurucharan Pangala  
**React.js Frontend Developer | JavaScript | DSA**

**Phone:** +91 9346860132  
**Email:** pangalaguruyadav101@gmail.com  
**LinkedIn:** https://www.linkedin.com/in/p-gurucharan-072691248  
**Portfolio:** https://guru-portfolio-phi.vercel.app/  
**Location:** India  

## Professional Summary
Motivated and detail-oriented **Frontend Developer (React.js)** with strong knowledge of **JavaScript**, modern web development, and **DSA fundamentals**. Completed **Namaste JavaScript** and **Namaste React**. Built multiple full React applications and optimized UI performance.

## Skills
### Frontend
- HTML5, CSS3, JavaScript (ES6+), React.js  
- Hooks, Routing, Context API  
- TailwindCSS, Bootstrap, Responsive UI  

### Tools
- Git, GitHub, VS Code  
- Parcel, Webpack basics  

### DSA
- Arrays, Strings, Hash Maps  
- Recursion, Stacks, Queues  
- Time & Space Complexity  

## Projects
### Food Ordering App (React)
- Built complete food ordering UI with API integration, search and filters.

### YouTube Clone
- Responsive UI, video cards, search bar, routing, API calls.

### Swiggy Clone
- Restaurant listing, menu UI, filtering logic, live API integration.

### Weather App
- Real-time weather API with responsive UI.

### Portfolio Website
- Fully responsive personal portfolio deployed on Vercel.

## Certifications
- Namaste JavaScript – Akshay Saini  
- Namaste React – Akshay Saini  
- JavaScript Course – NamasteDev  
- Frontend Internship Certificate – Stnup Pvt Ltd  

## Education
**B.E – Electronics and Communication Engineering (2020–2024)**  
Siddharth Institute of Engineering and Technology

## Experience (Training & Projects)
- Built **4+ React apps** using hooks, routing and APIs.  
- Deep understanding of **Closures, Hoisting, Event Loop, Execution Context**.  
- Practiced DSA concepts to strengthen problem-solving.  
- Worked with Git and GitHub for version control and deployment.

"""

# ---- Create PDF ----
pdf_path = "/mnt/data/Gurucharan_React_Resume.pdf"
styles = getSampleStyleSheet()
doc = SimpleDocTemplate(pdf_path, pagesize=letter)
story = []

for line in resume_md.split("\n"):
    if line.strip():
        story.append(Paragraph(line, styles["Normal"]))
        story.append(Spacer(1, 0.15*inch))

doc.build(story)

# ---- Create DOCX ----
docx_path = "/mnt/data/Gurucharan_React_Resume.docx"
pypandoc.convert_text(resume_md, 'docx', format='md', outputfile=docx_path, extra_args=['--standalone'])

(pdf_path, docx_path)
