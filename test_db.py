from backend.database import *

initialize_database()

save_result(
    "RR",
    0,
    12.5,
    0.92,
    3.1,
    150,
    4
)

print(get_results())