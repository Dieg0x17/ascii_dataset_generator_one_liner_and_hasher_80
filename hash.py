import hashlib

HASH_FUNCS = {
    "sha256": lambda data: hashlib.sha256(data).digest(),
    "sha3_256": lambda data: hashlib.sha3_256(data).digest(),
    "blake2b": lambda data: hashlib.blake2b(data).digest(),
    "md5": lambda data: hashlib.md5(data).digest(),
}

def apply_chain(data: bytes, funcs):
    for f in funcs:
        data = HASH_FUNCS[f](data)
    return data

def apply_iter(data: bytes, func, count):
    fn = HASH_FUNCS[func]
    for _ in range(count):
        data = fn(data)
    return data

def apply_iter_chain(data: bytes, funcs, count):
    for _ in range(count):
        data = apply_chain(data, funcs)
    return data
