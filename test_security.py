# test_security.py
import pickle
import os

# This should trigger SEC-001 (hardcoded secret)
API_KEY = "sk-1234567890abcdef"

# This should trigger SEC-003 (SQL injection)
def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return query

# This should trigger SEC-004 (command injection)
def run_command(cmd):
    os.system(cmd)

# This should trigger SEC-005 (insecure deserialization)
def load_data(data):
    return pickle.loads(data)
