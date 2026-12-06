#!/usr/bin/env python3
"""Fuzz concrete VM-context bytes for the EAC IOCTL dispatcher VMENTER.

The stock emulator follows an all-zero symbolic-memory path that ends in a
spurious div-by-zero. Varying concrete fallback bytes explores other paths.
"""
import json
import random
from devirt_triton import Emulator, PEImage, HEAP_BASE, HEAP_SIZE, STACK_BASE, STACK_SIZE

DRIVER = r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.sys"
ENTRY = 0x140433822


def main():
    img = PEImage.load(DRIVER)
    results = []
    for seed in range(64):
        rng = random.Random(seed)
        emu = Emulator(img, step_limit=10000)
        heap = bytes(rng.randrange(256) for _ in range(HEAP_SIZE))
        emu.ctx.setConcreteMemoryAreaValue(HEAP_BASE, heap)
        result = emu.run(ENTRY)
        summary = {k: result[k] for k in ("halt_reason", "steps", "last_va", "wall_seconds")}
        summary["seed"] = seed
        results.append(summary)
        print(json.dumps(summary), flush=True)
    with open("extract/ioctl_path_fuzz.json", "w") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
