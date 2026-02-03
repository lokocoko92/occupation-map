from fastapi import FastAPI

app = FastAPI()

occupation_map = {
    "warehouse worker": [
        "Steel cap boots",
        "Hi-vis uniforms",
        "Car travel between sites",
        "Union fees"
    ],
    "software developer": [
        "WFH internet",
        "Equipment depreciation",
        "Self-education courses"
    ],
    "nurse": [
        "Uniform laundry",
        "Registration fees",
        "Overtime meals"
    ]
}

@app.get("/occupation/{job}")
def get_deductions(job: str):
    job = job.lower()
    return {"deductions": occupation_map.get(job, [])}
