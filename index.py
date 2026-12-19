import os
# Confirm index.html exists and check size
print("index.html exists:", os.path.exists("index.html"), "size:", os.path.getsize("index.html") if os.path.exists("index.html") else 0)