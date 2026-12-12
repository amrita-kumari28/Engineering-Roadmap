environment={
    "temperature":32,
    "light_level":20,
    "occupied":True,
    "humidity":75
}

class SmartRoomAgent:
    def perceive(self,environment):
        return environment.copy()

    def decide(self,observation):
        actions=[]
        if not observation["occupied"]:
            return [
                "Turn OFF lights",
                "Turn OFF AC",
                "Turn OFF heater"
                "Turn OFF dehumidifier"
            ]

        if observation["temperature"]>30:
            actions.append("Turn ON AC")
            actions.append("Turn OFF heater")
        elif observation["temperature"]<20:
            actions.append("Turn ON heater")
            actions.append("Turn OFF AC")
        else:
            actions.append("Turn OFF AC")
            actions.append("Turn OFF heater")

        if observation["light_level"]<40:
            actions.append("Turn ON lights")
        else:
            actions.append("Turn OFF lights")

        if observation["humidity"]>70:
            actions.append("Turn ON dehumidifier")
        else:
            actions.append("Turn OFF dehumidifier")

        return actions

    def act(self,actions):
        for action in actions:
            print("Executing:",action)

    def run(self,environment):
        observation=self.perceive(environment)
        actions=self.decide(observation)
        self.act(actions)

        return actions

agent=SmartRoomAgent()
test_environments = [
    {
        "temperature": 18,
        "light_level": 80,
        "occupied": True,
        "humidity": 45
    },
    {
        "temperature": 35,
        "light_level": 10,
        "occupied": False,
        "humidity": 80
    },
    {
        "temperature": 25,
        "light_level": 60,
        "occupied": True,
        "humidity": 50
    }
]

for i, env in enumerate(test_environments):

    print(f"\nScenario {i + 1}")
    agent.run(env)