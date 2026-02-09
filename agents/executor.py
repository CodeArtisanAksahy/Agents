from tools.file_tool import write_file, read_file

def executor_agent(task_list):
    results = []

    for task in task_list:
        if "save" in task.lower():
            results.append(write_file("data/output.txt", "Saved by agent"))
        else:
            results.append(f"Executed task: {task}")

    return results
