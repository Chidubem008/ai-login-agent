#!/usr/bin/env python3

logins = [
    "IP: FAILED",
    "IP: FAILED",
    "IP: FAILED",
    "IP: SUCCESS"
]

def plan(task):
    if task == "no of attempts":
        return "The Goal is to check the number of times people tried to login"
    return "No Available Task"

def action(logins):
    count = 0
    for x in logins:
        if "IP" in x:
            count += 1
    return count

def evaluate(result):
    if not result:
        return "The task was unsuccessful"
    return "The number of logins was: {}".format(result)

def agent(task, logins):
    print("PLAN")
    print(plan(task))

    print("\nACTION")
    if task == "no of attempts":
        result = action(logins)
        print("No of attempts = {}".format(result))
    else:
        print("Task couldn't run")
        return

    print("\nEVALUATION")
    print(evaluate(result))

# Running Task
task = "no of attempts"
agent(task, logins)
