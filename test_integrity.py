from integrity import hash_file, verify_file, append_event

def test_hash_file():
  assert hash_file('abc.txt') == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'

def test_hash_file_on_empty_file():
  assert hash_file('empty.txt') == 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'

def test_verify_file_MATCH():
  assert verify_file('abc.txt', 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad' ) == 'MATCH'

def test_verify_file_MISMATCH():
  assert verify_file('abc.txt', 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015a' ) == 'MISMATCH'

def test_verify_file_UPPER():
  assert verify_file('abc.txt', 'BA7816BF8F01CFEA414140DE5DAE2223B00361A396177A9CB410FF61F20015AD') == 'MATCH'

def test_verify_file_no_file():
  assert verify_file('missing.txt', 'eome') == "UNAVAILABLE"

def test_verify_file_folder_input():
  assert verify_file('.', 'eome') == "ERROR"

def test_append_event():
  log = []
  upload = append_event(log, "upload")
  transfer = append_event(log, "transfer")

  assert len(log) == 2
  assert upload['prev_hash'] == "0" * 64
  assert upload['hash'] == transfer['prev_hash']
  
  
  
