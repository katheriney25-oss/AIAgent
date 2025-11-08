import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
	abs_working_dir = os.path.abspath(working_directory)
	abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

	if not abs_file_path.startswith(abs_working_dir):
		return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

	if not os.path.exists(abs_file_path):
		return f'Error: File "{file_path}" not found.'

	if not file_path.endswith(".py"):
		return f'Error: "{file_path}" is not a Python file.'

	try:
		cmd = ["python", abs_file_path]
		if args:
			cmd.extend(args)

		completed_process = subprocess.run(
			cmd, 
			capture_output=True, 
			text=True,
			timeout=30, 
			cwd=abs_working_dir,
		)
		output = []

		if completed_process.stdout:
			output.append(f"STDOUT:\n{completed_process.stdout}")

		if completed_process.stderr:
			output.append(f"STDERR:\n{completed_process.stderr}")

		if completed_process.returncode != 0:
			output.append(f"Process exited with code {completed_process.returncode}")
	
		return "\n".join(output) if output else "No output produced."

	except Exception as e:
		return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python script located within the working directory. Executes with a timeout and returns the captured output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the Python script.",
                items=types.Schema(type=types.Type.STRING),
                nullable=True,
            ),
        },
        required=["file_path"],
    ),
)
