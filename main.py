from agents.planner import planner_agent
from agents.executor import executor_agent
def main():
    user_query = input("Enter your goal:")
    tasks=planner_agent(user_query)
    task_list = eval(tasks)
    result = executor_agent(task_list)

    print("\nExecutor Output:")
    for r in result:
        print("-", r)

if __name__ == "__main__":
    main()
