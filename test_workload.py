from backend.utils import load_workload

workload = load_workload(
    "data/sample_workload.csv"
)

print(workload)