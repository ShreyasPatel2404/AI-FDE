import os

print("hello world")
app_env_from_linux = os.getenv("APP_ENV")
temp = os.getenv("TEMP")
print(app_env_from_linux)
print(temp)
