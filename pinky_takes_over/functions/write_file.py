import os
from google.genai import types

def write_file(working_directory, file_path, content):
	try:
		abs_working_dir = os.path.abspath(working_directory)
		abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

		if not abs_file_path.startswith(abs_working_dir + os.sep):
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

		os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)

		with open(abs_file_path, 'w', encoding='utf-8') as f:
			written = f.write(content)

		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

	except Exception as e:
		return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description=(
        "Writes text content to a file within the permitted working directory. "
        "Creates directories and the file if they do not already exist. "
        "Returns a success message including file path and number of characters written, "
        "or an error message if the operation fails."
    ),
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description=(
                    "The path of the file to write to, relative to the working directory. "
                    "If the file does not exist, it will be created."
                ),
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)
