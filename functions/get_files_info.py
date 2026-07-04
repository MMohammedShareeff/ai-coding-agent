import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        project_path = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, directory)
        normalized_path = os.path.abspath(full_path)

        valid = (
            os.path.commonpath([project_path, normalized_path]) == project_path
        )

        if not valid:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(normalized_path):
            return f'Error: "{directory}" is not a directory'
        
        file_info = []

        for item in os.listdir(normalized_path):
            item_path = os.path.join(normalized_path, item)
            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)

            file_info.append(
                f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(file_info)
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}