tasks = [
    {
        "id": 1,
        "title": "Complete ML Assignment",
        "deadline_days": 1,
        "importance": 5,
        "estimated_hours": 2,
        "completed": False
    },
    {
        "id": 2,
        "title": "Revise Java",
        "deadline_days": 3,
        "importance": 4,
        "estimated_hours": 1,
        "completed": False
    },
    {
        "id": 3,
        "title": "Complete Agentic AI",
        "deadline_days": 0,
        "importance": 5,
        "estimated_hours": 2,
        "completed": False
    },
    {
        "id": 4,
        "title": "Organize Notes",
        "deadline_days": 7,
        "importance": 2,
        "estimated_hours": 1,
        "completed": False
    },
    {
        "id": 5,
        "title": "TaskManager Refactoring",
        "deadline_days": 0,
        "importance": 5,
        "estimated_hours": 3,
        "completed": True
    }
]

class TaskPriorityAgent:

    def perceive(self, tasks):
        return tasks.copy()

    def calculate_urgency(self, deadline_days):
        if deadline_days<=0:
            return 5
        elif deadline_days==1:
            return 4
        elif deadline_days<=3:
            return 3
        elif deadline_days<=7:
            return 2
        else:
            return 1

    def calculate_score(self, task):
        importance=task["importance"]
        urgency=self.calculate_urgency(task["deadline_days"])
        score=3*importance+2*urgency
        return score

    def classify_priority(self, score):
        if score>=20:
            return "HIGH"
        elif score>=12:
            return "MEDIUM"
        else:
            return "LOW"

    def decide(self, tasks):
        ranked_tasks=[]
        for task in tasks:
            if task["completed"]:
                continue

            score=self.calculate_score(task)
            priority=self.classify_priority(score)
            task_info=task.copy()

            task_info["score"]=score
            task_info["priority"]=priority
            ranked_tasks.append(task_info)
        ranked_tasks.sort(key=lambda task:task["score"], reverse=True)
        return ranked_tasks

    def act(self, ranked_tasks):
        if not ranked_tasks:
            print("No pending tasks!")
            return

        print("Ranked Tasks")
        for rank,task in enumerate(ranked_tasks,start=1):
            print(rank, task["title"],"| Score: ",task["score"],"| Priority: ", task["priority"])

        print("\n Recommended Task:")
        print(ranked_tasks[0]["title"])

    def run(self, tasks):
        observations = self.perceive(tasks)
        ranked_tasks = self.decide(observations)
        self.act(ranked_tasks)
        return ranked_tasks

if __name__=="__main__":
    agent=TaskPriorityAgent()
    agent.run(tasks)
    print("\nTesting empty list:")
    agent.run([])

    print("\nTesting completed tasks:")
    agent.run([tasks[4]])

    assert agent.calculate_urgency(-2) == 5
    assert agent.calculate_urgency(10) == 1

    ranked = agent.decide(tasks)

    assert ranked[0]["id"] == 3

    print("\nAll tests passed!")