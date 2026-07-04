import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        project_path = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, file_path)
        normalized_path = os.path.abspath(full_path)

        valid = (
            os.path.commonpath([project_path, normalized_path]) == project_path
        )

        if not valid:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(normalized_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        parent_dir = os.path.dirname(normalized_path)
        os.makedirs(parent_dir, exist_ok=True)

        with open(normalized_path, "w", encoding="utf-8") as writer:
            writer.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"
    
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "write file function",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "lablablab",
                },
                "content": {
                    "type": "string",
                    "description": "The raw text content to write into the file"
                },
            },
            "required": ["file_path", "content"],
        },
    },
}