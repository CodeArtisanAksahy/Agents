import os 
def write_file(filename,content):
    with open(filename,'w') as f:
        f.write(content)
        return f"File {filename} has been written successfully."
def read_file(filename):
    if not os.path.exists(filename):
        return f"File {filename} does not exist"
    with open(filename , 'r') as f:
        content = f.read()
        return content
