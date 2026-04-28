from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_score(resume_text, job_desc):
    cv = CountVectorizer()
    matrix = cv.fit_transform([resume_text, job_desc])
    score = cosine_similarity(matrix)[0][1]
    return round(score * 100, 2)
def missing_skills(resume_skills, job_desc_skills):
    resume_set = set(resume_skills)
    job_set = set(job_desc_skills)

    missing = job_set - resume_set
    matched = resume_set & job_set

    return list(matched), list(missing)