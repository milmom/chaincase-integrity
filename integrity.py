import hashlib

def hash_file(path):
  h = hashlib.sha256()
  with open(path, 'rb') as f:
    while True:
      chunk = f.read(65536)
      if not chunk:
        break

      h.update(chunk)
    digest = h.hexdigest()
  
  return digest

def verify_file(path, baseline_hash):
  file_digest = hash_file(path)
  if file_digest == baseline_hash:
    return('MATCH')
  else:
    return('MISMATCH')
  
