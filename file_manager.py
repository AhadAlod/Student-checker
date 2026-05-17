import os

def organize_report(filename, status):

    # Create main folder 
    base_dir = "reports"

    if not os.path.exists(base_dir):
        os.mkdir(base_dir)

    # Create status folder inside reports: 1-Excellent 2-Failed 3-Passed
    status_folder = os.path.join(base_dir, status)

    if not os.path.exists(status_folder):
        os.mkdir(status_folder)

    # New path for the file 
    new_path = os.path.join(status_folder, filename)

    # Read original file
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    # Write file into new location
    with open(new_path, "w", encoding="utf-8") as file:
        file.write(content)

    # Delete original file
    os.remove(filename)

    return f"File moved to {status_folder}"