import os
import config

def get_file_content(working_directory: str, file_path: str) -> str:
    try: 
        project_path = os.path.abspath(working_directory)
        full_path = os.path.join(project_path, file_path)
        normalized_path = os.path.abspath(full_path)

        valid = (
            os.path.commonpath([project_path, normalized_path]) == project_path
        )

        if not valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(normalized_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(normalized_path, "r", encoding="utf-8") as reader:
            content = reader.read(config.MAX_CHARS)
            if reader.read(1):
                content += f'[...File "{file_path}" truncated at{config.MAX_CHARS} characters]'
            return content
        
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "shows the content of a specific file relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the file that needs to be read, relative to the working directory",
                },
            },
            "required": ["file_path"]
        },
    },
}
