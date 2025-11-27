import os
import json
import multiprocessing as mp
from hash import HASH_FUNCS, apply_chain, apply_iter, apply_iter_chain

LINE_LENGTH = 80
REST_LEN = LINE_LENGTH - 1

ASCII7 = [chr(i) for i in range(128)]

def load_config():
    with open("config.json", "r") as f:
        return json.load(f)["hashes"]

def next_sequence(seq):
    seq = seq[:]
    i = len(seq) - 1
    while i >= 0:
        seq[i] += 1
        if seq[i] < 128:
            return seq
        seq[i] = 0
        i -= 1
    return None

def safe_read_last_line(path, expected_len):
    if not os.path.exists(path):
        return None

    size = os.path.getsize(path)
    if size < expected_len:
        return None

    with open(path, "rb") as f:
        offset = size - (size % expected_len)
        while offset >= expected_len:
            try:
                f.seek(offset - expected_len)
                chunk = f.read(expected_len)
                if len(chunk) == expected_len:
                    return chunk
            except:
                pass
            offset -= expected_len
    return None

def build_hash_filename(prefix_index, hash_cfg):
    if isinstance(hash_cfg, str):
        return f"dataset_part_{prefix_index:03d}.{hash_cfg}.txt"
    if "chain" in hash_cfg:
        name = "_".join(hash_cfg["chain"])
        return f"dataset_part_{prefix_index:03d}.chain_{name}.txt"
    if "iter" in hash_cfg:
        return f"dataset_part_{prefix_index:03d}.iter_{hash_cfg['iter']}_{hash_cfg['count']}.txt"
    if "iter_chain" in hash_cfg:
        name = "_".join(hash_cfg["iter_chain"])
        return f"dataset_part_{prefix_index:03d}.iter_chain_{name}_{hash_cfg['count']}.txt"

def apply_hash(data: bytes, cfg):
    if isinstance(cfg, str):
        return HASH_FUNCS[cfg](data)
    if "chain" in cfg:
        return apply_chain(data, cfg["chain"])
    if "iter" in cfg:
        return apply_iter(data, cfg["iter"], cfg["count"])
    if "iter_chain" in cfg:
        return apply_iter_chain(data, cfg["iter_chain"], cfg["count"])
    raise Exception("Configuración hash no reconocida")

def worker(prefix_index, hash_configs):
    prefix = ASCII7[prefix_index]
    main_file = f"dataset_part_{prefix_index:03d}.txt"

    last = safe_read_last_line(main_file, LINE_LENGTH)
    if last:
        seq = [ord(c) for c in last.decode("latin1")[1:]]
    else:
        seq = [0] * REST_LEN

    hash_files = {}
    for cfg in hash_configs:
        fname = build_hash_filename(prefix_index, cfg)
        key = str(cfg)
        hash_files[key] = fname

    files = {k: open(v, "ab") for k, v in hash_files.items()}
    fmain = open(main_file, "ab")

    while True:
        line = prefix + "".join(ASCII7[i] for i in seq)
        data = line.encode("latin1")

        fmain.write(data)

        for cfg in hash_configs:
            key = str(cfg)
            h = apply_hash(data, cfg)
            files[key].write(h.hex().encode("ascii") + b"\n")

        seq = next_sequence(seq)
        if seq is None:
            break

    fmain.close()
    for f in files.values():
        f.close()

def main():
    hash_configs = load_config()
    cpu = mp.cpu_count()
    with mp.Pool(cpu) as pool:
        pool.starmap(worker, [(i, hash_configs) for i in range(cpu)])

if __name__ == "__main__":
    main()
