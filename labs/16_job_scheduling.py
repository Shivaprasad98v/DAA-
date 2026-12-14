# Job Scheduling with Deadlines (Greedy)
# Each job is entered as: job_id deadline profit
n = int(input("Enter number of jobs: "))
jobs = []

for _ in range(n):
    job_id, deadline, profit = input(
        "Enter job_id deadline profit: ").split()
    jobs.append((job_id, int(deadline), int(profit)))

jobs.sort(key=lambda job: job[2], reverse=True)
max_deadline = max((job[1] for job in jobs), default=0)
slots = [None] * max_deadline
total_profit = 0

for job_id, deadline, profit in jobs:
    for slot in range(min(deadline, max_deadline) - 1, -1, -1):
        if slots[slot] is None:
            slots[slot] = job_id
            total_profit += profit
            break

print("Scheduled jobs:", [job for job in slots if job is not None])
print("Maximum profit:", total_profit)
