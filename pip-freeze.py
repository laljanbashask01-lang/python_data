import subprocess

# Run pip freeze
result = subprocess.run(['pip', 'freeze'], capture_output=True, text=True)

# Print the output
print(result.stdout)
