from ollama import chat
from tools import list_files, read_file

# Get all files
files = list_files()

content = ""

# Read files
for file in files:
    try:
        if file.endswith((".txt", ".md", ".py", ".json")):
            file_content = read_file(file)

            content += f"\n\nFILE: {file}\n"
            content += file_content

    except Exception as e:
        print(f"Skipping {file}: {e}")

# AI Prompt
prompt = f"""
Read the following application files and convert them into a clear use case story.

Application Files:
{content}
"""

# Run local AI model
response = chat(
    model="llama3",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Print result
print("\n===== GENERATED USE CASE STORY =====\n")
print(response["message"]["content"])