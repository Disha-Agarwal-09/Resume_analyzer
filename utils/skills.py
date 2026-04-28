import spacy

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

# Skill database (expanded)
skills_list = [
    "python", "java", "c++", "sql",
    "html", "css", "html5", "css3",
    "javascript", "bootstrap",
    "machine learning", "deep learning",
    "react", "node", "flask", "django",
    "tensorflow", "pytorch",
    "nlp", "data analysis"
]

# ✅ FINAL SKILL EXTRACTION (Hybrid approach)
def extract_skills(text):
    found_skills = set()
    text_lower = text.lower()

    # Direct keyword matching (most reliable)
    for skill in skills_list:
        if skill in text_lower:
            found_skills.add(skill)

    # Normalize variations
    if "html5" in text_lower:
        found_skills.add("html")

    if "css3" in text_lower:
        found_skills.add("css")

    return list(found_skills)


# ✅ CLEAN ENTITY EXTRACTION
def extract_entities(text):
    doc = nlp(text)
    entities = []

    for ent in doc.ents:
        # Only keep meaningful ones
        if ent.label_ in ["ORG", "DATE"]:
            entities.append((ent.text, ent.label_))

    return entities