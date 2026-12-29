
import json

from matcher.data_gen import generate_dataset


def read_jsonl(file_path):
    """Read a JSONL file and return Python dictionaries."""

    with file_path.open("r", encoding="utf-8") as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


# TEST 1: Check reproducibility
def test_dataset_is_reproducible(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    # First execution
    generate_dataset(seed=42)

    first_run = {
        file.name: file.read_bytes()
        for file in tmp_path.glob("*.jsonl")
    }

    # Second execution
    generate_dataset(seed=42)

    second_run = {
        file.name: file.read_bytes()
        for file in tmp_path.glob("*.jsonl")
    }

    # Compare exact file contents
    assert first_run == second_run


# TEST 2: Check dataset counts
def test_dataset_record_counts(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    generate_dataset(seed=42)

    expected_counts = {
        "candidates.jsonl": 300,
        "jobs.jsonl": 60,
        "outcomes.jsonl": 1200
    }

    for filename, expected_count in expected_counts.items():

        records = read_jsonl(tmp_path / filename)

        assert len(records) == expected_count


# TEST 3: Check candidate IDs
def test_candidate_ids_are_unique(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    generate_dataset(seed=42)

    candidates = read_jsonl(
        tmp_path / "candidates.jsonl"
    )

    candidate_ids = [
        candidate["candidate_id"]
        for candidate in candidates
    ]

    assert len(candidate_ids) == len(set(candidate_ids))


# TEST 4: Check job IDs
def test_job_ids_are_unique(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    generate_dataset(seed=42)

    jobs = read_jsonl(
        tmp_path / "jobs.jsonl"
    )

    job_ids = [
        job["job_id"]
        for job in jobs
    ]

    assert len(job_ids) == len(set(job_ids))


# TEST 5: Check application outcomes
def test_application_data_is_valid(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    generate_dataset(seed=42)

    outcomes = read_jsonl(
        tmp_path / "outcomes.jsonl"
    )

    for outcome in outcomes:

        assert outcome["shortlisted"] in [0, 1]

        assert outcome["candidate_id"].startswith("C")

        assert outcome["job_id"].startswith("J")


# TEST 6: Check unique applications
def test_application_pairs_are_unique(tmp_path, monkeypatch):

    monkeypatch.setattr(
        "matcher.data_gen.OUTPUT_DIR",
        tmp_path
    )

    generate_dataset(seed=42)

    outcomes = read_jsonl(
        tmp_path / "outcomes.jsonl"
    )

    pairs = [
        (
            outcome["candidate_id"],
            outcome["job_id"]
        )
        for outcome in outcomes
    ]

    assert len(pairs) == len(set(pairs))
