
import os
import toml
from dotenv import load_dotenv



def read_env_vars(file_path='.env'):
    """
    Load environment variables from a .env file.

    Args:
        file_path (str): Path to the .env file. Defaults to '.env'.

    Returns:
        dict: A dictionary containing the loaded environment variables.
    """

    load_dotenv(dotenv_path=file_path)
    env_vars = os.environ.copy()
    return {key: value for key, value in env_vars.items() if not key.startswith('PYTHON')}





def read_toml_file(file_path):
    """
    Read a TOML file and return its contents as a dictionary.

    Args:
        file_path (str): Path to the TOML file.

    Returns:
        dict: A dictionary containing the TOML file's contents.
    """
    try:
        with open(file_path, 'r') as file:
            toml_data = toml.load(file)
            return toml_data
    except Exception as e:
        print(f"Error reading TOML file: {e}")
        return {}



# Usage example
toml_file_contents = read_toml_file('path/to/example.toml')
print(toml_file_contents)


# Usage example
env_vars = read_env_vars()
print(env_vars['DATABASE_URL'])  # prints the value of DATABASE_URL from .env file


