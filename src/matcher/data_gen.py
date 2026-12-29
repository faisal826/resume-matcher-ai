
import json
import random
from pathlib import Path
from datetime import datetime, timedelta


# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

SEED = 42

# Find the main project directory automatically
PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "synthetic"

START_DATE = datetime(2025, 1, 1)
END_DATE = START_DATE + timedelta(days=179)


# ==========================================
# 2. DATA OPTIONS
# ==========================================

CITIES = [
    "Lahore",
    "Karachi",
    "Islamabad",
    "Rawalpindi",
    "Multan",
    "Faisalabad"
]

SKILLS = [
    "Python",
    "python ",
    "PYTHON",
    "SQL",
    "sql ",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Power BI",
    "Excel",
    "Node.js",
    "NodeJS",
    "JavaScript",
    "React",
    "FastAPI",
    "TensorFlow",
    "Scikit-learn",
    "Data Analysis"
]

JOB_TITLES = [
    "Data Analyst",
    "Data Scientist",
    "Python Developer",
    "AI Engineer",
    "Machine Learning Engineer",
    "Backend Developer",
    "BI Analyst",
    "Junior Data Scientist"
]


# ==========================================
# 3. SAVE DATA IN JSONL FORMAT
# ==========================================

def write_jsonl(filename, records):

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    file_path = OUTPUT_DIR / filename

    with file_path.open(
        "w",
        encoding="utf-8",
        newline="\n"
    ) as file:

        for record in records:

            line = json.dumps(
                record,
                ensure_ascii=False
            )

            file.write(line + "\n")


# ==========================================
# 4. GENERATE 300 CANDIDATES
# ==========================================

def generate_candidates(rng):

    candidates = []

    for i in range(1, 301):

        # More fresh graduates and fewer senior profiles
        years_exp = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[30, 20, 15, 12, 8, 7, 5, 3]
        )[0]

        # Some candidates have fewer skills
        number_of_skills = rng.randint(1, 6)

        raw_skills = rng.sample(
            SKILLS,
            number_of_skills
        )

        candidate = {
            "candidate_id": f"C{i:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": (
                f"Candidate with {years_exp} years of "
                f"experience. Skilled in "
                f"{', '.join(raw_skills)}."
            )
        }

        candidates.append(candidate)

    return candidates


# ==========================================
# 5. GENERATE 60 JOB POSTINGS
# ==========================================

def generate_jobs(rng):

    jobs = []

    for i in range(1, 61):

        required_skills = rng.sample(
            SKILLS,
            3
        )

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_skills = rng.sample(
            remaining_skills,
            2
        )

        created_at = START_DATE + timedelta(
            days=rng.randint(0, 179)
        )

        job = {
            "job_id": f"J{i:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": created_at.isoformat()
        }

        jobs.append(job)

    return jobs


# ==========================================
# 6. GENERATE 1,200 APPLICATION OUTCOMES
# ==========================================

def generate_outcomes(rng, candidates, jobs):

    outcomes = []

    # Create all possible candidate-job combinations
    all_pairs = [
        (candidate["candidate_id"], job["job_id"])
        for candidate in candidates
        for job in jobs
    ]

    # Select 1,200 unique combinations
    selected_pairs = rng.sample(
        all_pairs,
        1200
    )

    # Look up job creation dates
    job_dates = {
        job["job_id"]: datetime.fromisoformat(
            job["created_at"]
        )
        for job in jobs
    }

    for candidate_id, job_id in selected_pairs:

        job_created = job_dates[job_id]

        # Application must occur after job creation
        days_available = (
            END_DATE - job_created
        ).days

        applied_at = job_created + timedelta(
            days=rng.randint(0, days_available),
            hours=rng.randint(0, 23)
        )

        outcome = {
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_at.isoformat(),
            "shortlisted": rng.choices(
                [0, 1],
                weights=[70, 30]
            )[0]
        }

        outcomes.append(outcome)

    return outcomes


# ==========================================
# 7. MAIN DATASET GENERATOR
# ==========================================

def generate_dataset(seed=SEED):

    rng = random.Random(seed)

    print("Generating synthetic datasets...")

    candidates = generate_candidates(rng)

    jobs = generate_jobs(rng)

    outcomes = generate_outcomes(
        rng,
        candidates,
        jobs
    )

    write_jsonl(
        "candidates.jsonl",
        candidates
    )

    write_jsonl(
        "jobs.jsonl",
        jobs
    )

    write_jsonl(
        "outcomes.jsonl",
        outcomes
    )

    print("\nDataset generation completed!")

    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(outcomes)}")

    print(f"\nFiles saved in: {OUTPUT_DIR}")


# ==========================================
# 8. RUN PROGRAM
# ==========================================

if __name__ == "__main__":

    generate_dataset()
