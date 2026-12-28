import pickle

def load_payload(request):
    return pickle.loads(request.data)


import hashlib

def password_digest(password):
    return hashlib.md5(password.encode()).hexdigest()



from pathlib import Path

def read_document(requested_name):
    return Path("documents", requested_name).read_text()