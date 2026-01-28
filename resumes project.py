# Sample resumes
resumes = {
    "resume1.txt": "Python, Machine Learning, Data Analysis, Pandas, NumPy",
    "resume2.txt": "Java, Spring, SQL, Hibernate, REST APIs",
    "resume3.txt": "Python, NLP, Resume Parsing, scikit-learn, TensorFlow"
}

# Job description
job_description = "Looking for a Python developer with experience in NLP and Machine Learning."

# Convert to lowercase and split into words
job_keywords = set(job_description.lower().replace(",", "").split())

# Rank resumes by number of matching keywords
ranking = []
for filename, content in resumes.items():
    resume_words = set(content.lower().replace(",", "").split())
    match_count = len(job_keywords.intersection(resume_words))
    ranking.append((filename, match_count))

# Sort resumes by match count (descending)
ranking.sort(key=lambda x: x[1], reverse=True)

# Print results
print("Ranked Resumes (by keyword match):")
for rank, (filename, score) in enumerate(ranking, start=1):
    print(f"{rank}. {filename} - Match Score: {score}")