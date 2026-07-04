import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        project_path = os.path.abspath(working_directory)
        full_path = os.path.join(working_directory, file_path)
        normalized_path = os.path.abspath(full_path)

        valid = (
            os.path.commonpath([project_path, normalized_path]) == project_path
        )

        if not valid:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(normalized_path):
            return (
                f'Error: "{file_path}" does not exist or is not a regular file'
            )

        if not normalized_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", normalized_path]
        if args is not None:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=project_path,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output_parts = []

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file relative to the working directory and captures its output (stdout and stderr)",
        "parameters": {
            "type": "object",
            "item_list": {
                "type": "array",
                "items": {
                    "type": "string"
                },
                "description": "Optional list of string items to process",
            },
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The path to the Python file that needs to be executed, relative to the working directory",
                },
            },
            "required": ["file_path"]
        },
    },
}