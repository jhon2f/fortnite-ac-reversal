# Devirtualization FAILED — bdll vmenter 0x1803927f0

```
Traceback (most recent call last):
  File "C:\Users\user\Downloads\eac\extract\scale_devirt.py", line 113, in _worker_run_one
    result = emu.run(vmenter)
             ^^^^^^^^^^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\devirt_triton.py", line 257, in run
    self._record(insn, section)
  File "C:\Users\user\Downloads\eac\extract\devirt_triton.py", line 317, in _record
    self.insn_log.append(entry)
MemoryError

```
