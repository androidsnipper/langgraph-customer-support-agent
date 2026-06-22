from database import save_history,get_history

save_history(
    "user1",
    "password issue",
    "resolved"
)

print(get_history("user1"))