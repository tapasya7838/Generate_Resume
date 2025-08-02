def beautify_skills(skills_text):
    skills_list = [s.strip() for s in skills_text.split(',')]
    return "I am proficient in a range of programming languages and technical skills, including " + ", ".join(skills_list[:-1]) + f", and {skills_list[-1]}. I have a strong understanding of core computer science concepts, which enable me to develop efficient and scalable solutions."

def beautify_experience(exp_text):
    if exp_text.strip() == "":
        return "I am looking forward to gaining industry experience."
    return "I gained practical experience through a " + exp_text.strip().lower().replace("i ", "I ") + ". These opportunities provided me with valuable hands-on experience in the field and deepened my understanding of real-world applications."

def beautify_education(edu_text):
    return f"I have completed my {edu_text.strip()}."

def get_resume_template(data):
    return f"""
==============================
          RESUME
==============================

Name: {data['name']}
Email: {data['email']}
Phone: {data['phone']}

Education:
{beautify_education(data['education'])}

Experience:
{beautify_experience(data['experience'])}

Skills:
{beautify_skills(data['skills'])}
"""

def get_cover_letter_template(data, job_description):
    return f"""
==============================
         COVER LETTER
==============================

Dear Hiring Manager,

I am excited to apply for the position described below:

"{job_description}"

{beautify_education(data['education'])}
{beautify_experience(data['experience'])}
{beautify_skills(data['skills'])}

I would be grateful for the opportunity to contribute to your organization.

Sincerely,  
{data['name']}
"""
