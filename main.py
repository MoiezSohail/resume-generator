from fpdf import FPDF

def generate_dummy_resume():
    return """John Doe
Email: john.doe@example.com
Phone: +123456789

Professional Summary:
Motivated Mechatronics Engineer with 6 months of experience in BMS installation and commissioning. Passionate about automation, AI integration, and systems optimization. Seeking to apply technical skills to AI-driven smart building solutions.

Education:
BSc in Mechatronics Engineering, XYZ University, 2023

Skills:
- Python Automation
- Building Management Systems (BMS)
- IoT and Embedded Systems
- Data Analysis with Pandas
- Basic AI Concepts

Experience:
BMS Technician - ABC Solutions
- Installed and commissioned BMS for residential buildings
- Configured HVAC systems and integrated smart controls

Projects:
- Python script for automating sensor data logs
- AI model concept for predictive maintenance alerts

Languages:
English (Fluent), Urdu (Native)

Certifications:
Introduction to AI - Coursera
Python for Everybody - University of Michigan
"""

def save_to_pdf(text, filename="resume.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", size=12)

    # Replace fancy dashes or characters
    text = text.replace("–", "-").replace("•", "-")

    for line in text.split('\n'):
        pdf.multi_cell(0, 10, line)

    pdf.output(filename)
    print(f"✅ Resume saved as {filename}")

if __name__ == "__main__":
    print("Generating resume without OpenAI...")
    resume_text = generate_dummy_resume()
    save_to_pdf(resume_text)
