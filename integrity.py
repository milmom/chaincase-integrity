import hashlib
import json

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
  try:
    file_digest = hash_file(path)
    all_cases = baseline_hash.lower()
  except FileNotFoundError:
    return "UNAVAILABLE"
  except OSError:
    return "ERROR"
  if file_digest == all_cases:
    return('MATCH')
  else:
    return('MISMATCH')

def append_event(log, event):
  if not log:
    prev_hash = "0" * 64
  else:
    last_entry = log[-1]
    prev_hash = last_entry['hash']

  entry = {'event': event, 'prev_hash': prev_hash}
  text = json.dumps(entry, sort_keys=True)
  text_bytes = text.encode()
  entry_hash = hashlib.sha256(text_bytes).hexdigest()
  entry['hash'] = entry_hash
  log.append(entry)

  return entry

def verify_chain(log):
  for i in range(len(log)):
    entry = log[i]
    if i == 0:
      expected_prev = "0" * 64
    else:
      expected_prev = log[i - 1]['hash']

    if entry['prev_hash'] != expected_prev:
      return i

    dict_no_hash = {'event': entry['event'], 'prev_hash': entry['prev_hash']}
    text = json.dumps(dict_no_hash, sort_keys=True)
    text_bytes = text.encode()
    entry_hash = hashlib.sha256(text_bytes).hexdigest()
    if entry['hash'] != entry_hash:
      return i
  return None
      
    
  


    
  
