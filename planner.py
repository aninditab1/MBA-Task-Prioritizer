import csv

# A list of my tasks as an MBA student
tasks = [
    {"task": "Weekly assignments", "impact": 10, "deadline_days": 1},
    {"task": "Textbook readings", "impact": 10, "deadline_days": 2},
    {"task": "Planning for graduation", "impact": 9, "deadline_days": 3},
    {"task": "Brainstorming paper ideas", "impact": 8, "deadline_days": 1},
    {"task": "Collaborating with team members", "impact": 8, "deadline_days": 5}
]

print("--- MY MBA TASKS PRIORITY PLANNER ---")

# This creates the Excel-compatible file
with open('my_priority_plan.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Task", "Priority Status"]) 

    for item in tasks:
        # Simple Logic: Impact >= 8 and Deadline <= 2 days is CRITICAL
        if item["impact"] >= 8 and item["deadline_days"] <= 2:
            status = "CRITICAL: DO NOW"
        else:
            status = "Scheduled"
        
        print(f"{item['task']}: {status}")
        writer.writerow([item['task'], status])

print("--- Results now saved to my_priority_plan.csv ---")