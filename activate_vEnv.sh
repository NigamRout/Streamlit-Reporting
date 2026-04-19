#!/bin/bash

# python -m venv .vEnv 

# Specify the path to the virtual environment directory
VENV_PATH="./.vEnv"

# Check if virtual environment is activated already
if [ -n "$VIRTUAL_ENV" ]; then
  echo "Virtual environment already activated."
else
  # Activate virtual environment using Bash command
  source $VENV_PATH/bin/activate
fi


# Verify that virtual environment was successfully activated
if [ -n "$VIRTUAL_ENV" ]; then
  echo "Virtual environment activated successfully!"
else
  echo "Error activating virtual environment. Please try again."
fi
