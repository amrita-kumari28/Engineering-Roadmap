class GoalBasedAgent:

    def __init__(self, goal):
        self.goal = goal

    def perceive(self, position):
        return position

    def decide(self, observation):

        if observation < self.goal:
            return "MOVE_RIGHT"

        elif observation > self.goal:
            return "MOVE_LEFT"

        else:
            return "STOP"

    def act(self, position, action):

        if action == "MOVE_RIGHT":
            return position + 1

        elif action == "MOVE_LEFT":
            return position - 1

        return position

    def run(self, position, max_steps=10):

        steps = 0

        while steps < max_steps:

            observation = self.perceive(position)

            action = self.decide(observation)

            if action == "STOP":
                break

            position = self.act(position, action)

            steps += 1

            print(
                f"Step {steps}: "
                f"{action}, Position = {position}"
            )

        if position == self.goal:
            print("Goal achieved!")
        else:
            print("Execution limit reached.")

        return position

agent = GoalBasedAgent(goal=10)

agent.run(position=0, max_steps=3)