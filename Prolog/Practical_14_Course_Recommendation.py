# Practical 14: Recommend elective courses based on interests and skills

student_interests = ["AI", "Data Science"]
student_skills = ["Python", "Mathematics"]

courses = {
    "Machine Learning": (["AI"], ["Python", "Mathematics"]),
    "Data Mining": (["Data Science"], ["Python"]),
    "Web Development": (["Web"], ["HTML", "CSS"])
}

print("Recommended elective courses:")
for course, (interests, skills) in courses.items():
    if any(item in student_interests for item in interests) and \
       any(item in student_skills for item in skills):
        print("-", course)
