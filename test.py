# variables
name = "Rujul"
age = 26
height_m = 1.76
is_learning_python = True

print(name)
print(age)
print(height_m)
print(is_learning_python)



# checking variable type
print(type(name)) # string
print(type(age)) # integer
print(type(height_m)) # float
print(type(is_learning_python)) # boolean



# operators
a = 15
b = 6

# arithmetic operators
print(a+b) # add
print(a-b) # subtract
print(a*b) # multiply
print(a/b) # divide (float)
print(a//b) # floor division (rounds down, drops remainder)
print(a%b) # modulo (remainder)
print(a**b) # exponent (a to the power of b)

# comparison operators
print(a>b) # greater than
print(a<b) # lesser than
print(a==b) # equal to (double equals)
print(a!=b) # not equal to



# control flow
temp = 30

if temp > 30 or temp == 30:
    print("It's hot")
elif temp > 24:
    print("It's warm")
elif temp > 16 and temp < 24:
    print("It's cool")
else:
    print("It's cold")



# functions
def describe_weather(temp):
    if temp >= 30:
        return "It's hot"
    elif temp >=24:
        return "It's warm"
    elif temp >=16:
        return "It's cool"
    elif temp >=12:
        return "It's cold"
    else:
        return "It's really cold"

result_1 = describe_weather(10)
result_2 = describe_weather(13)
result_3 = describe_weather(18)
result_4 = describe_weather(25)
result_5 = describe_weather(34)

print(result_1)
print(result_2)
print(result_3)
print(result_4)
print(result_5)



# lists
agents = ["Agent_1", "Agent_2", "Agent_3"]

print(agents)
print(agents[0])
print(agents[2])
print(len(agents))

agents.append("Agent_4")
print(agents)

# agents.remove("Agent_2")
# print(agents)

print(agents[-1])



# for loops
for agent in agents:
    print(agent)

for agent in agents:
    if agent == "Agent_4":
        print(agent, "is the newest")
    else:
        print(agent, "is an original")



# dictionaries
agent_1 = {"name": "Max", "status": "active", "task": "place_brick"}

print(agent_1)
print(agent_1["name"])
print(agent_1["status"])
print(agent_1["task"])

agent_1["status"] = "idle"
print(agent_1)

agent_1["battery"] = 87
print(agent_1)
print(agent_1["battery"])



# list of dictionaries
agents = [
    {"name": "A_1", "status": "active", "task": "mixing_mortar", "battery": 25},
    {"name": "A_2", "status": "idle", "task": "levelling_mortar", "battery": 45},
    {"name": "A_3", "status": "active", "task": "placing_brick", "battery": 82},
    {"name": "A_4", "status": "idle", "task": "levelling_brick", "battery": 96},
]

#for agent in agents:
#   if agent["status"] == "active" and agent["battery"] < 30:
#        print(agent["name"], "- needs recharge")
#    elif agent["status"] == "active":
#        print(agent["name"], "- currently active")
#    else:
#        print(agent["name"], "- currently idle")



# function processing a list 
def agent_status_report(agents):
    reports = []
    for agent in agents:
        if agent["status"] == "active" and agent["battery"] < 30:
            reports.append(agent["name"] + " - needs recharge")
        elif agent["status"] == "active":
            reports.append(agent["name"] + " - currently active")
        else:
            reports.append(agent["name"] + " - currently idle")
    return reports


results = agent_status_report(agents)
for r in results:
    print(r)



# # nested data structures
# bots = [
#     {'name': 'Bot_1',
#     'position': {'x': 3, 'y': 5},
#     'task_history': ['pickup', 'move', 'place'],
#     'battery': 56},
#     {'name': 'Bot_2',
#     'position': {'x': 6, 'y': 2},
#     'task_history': ['rotate', 'drop', 'turn']},
#     {'name': 'Bot_3',
#     'position': {'x': 4, 'y': 8},
#     'task_history': ['hold', 'extend_up', 'spin'],
#     'battery': 35},
#     {'name': 'Bot_4',
#     'position': {'x': 2, 'y': 6},
#     'battery': 97}
# ]

# def bot_status(bots):
#     bot_list = []
#     for bot in bots:
#         name = bot['name']
#         x = bot['position']['x']
#         y = bot['position']['y']
#         last_task = bot['task_history'][-1]
#         bot_list.append(f"{name} is at ({x}, {y}), last did: {last_task}")
#     return bot_list

# bots[1]['position']['x'] = 7
# bots[2]['position']['y'] = 3
# bots[0]['task_history'].append('lift')

# feedback = bot_status(bots)
# for f in feedback:
#     print(f)


# # try/except
# for bot in bots:
#     try:
#         print(bot['battery'])
#     except KeyError:
#         print(f"{bot['name']} has no battery info")



# try/except (exercise)
bots = [
    {'name': 'Bot_1',
    'position': {'x': 3, 'y': 5},
    'task_history': ['pickup', 'move', 'place'],
    'battery': 56},
    {'name': 'Bot_2',
    'position': {'x': 6, 'y': 2},
    'task_history': ['rotate', 'drop', 'turn']},
    {'name': 'Bot_3',
    'position': {'x': 4, 'y': 8},
    'task_history': ['hold', 'extend_up', 'spin'],
    'battery': 35},
    {'name': 'Bot_4',
    'position': {'x': 2, 'y': 6},
    'battery': 97}]


def previous_tasks(bots):
    task_list = []
    for bot in bots:
        identity = bot['name']
        try:
            ultimate_task = bot['task_history'][-1]
            task_list.append(f"{identity}'s last task is {ultimate_task}")
        except KeyError:
            task_list.append(f"{identity}'s last task is missing")
    return task_list

responsibilities = previous_tasks(bots)
for r in responsibilities:
    print(r)








