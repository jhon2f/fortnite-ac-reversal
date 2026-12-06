# Devirtualization FAILED — adll vmenter 0x18221b1de

```
Traceback (most recent call last):
  File "C:\Users\user\Downloads\eac\extract\scale_devirt.py", line 112, in _worker_run_one
    emu = DT.Emulator(_WORKER_IMG, step_limit=STEP_LIMIT)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\devirt_triton.py", line 132, in __init__
    self._map_stack_and_heap()
  File "C:\Users\user\Downloads\eac\extract\devirt_triton.py", line 143, in _map_stack_and_heap
    self.ctx.setConcreteMemoryAreaValue(HEAP_BASE,  b"\x00" * HEAP_SIZE)
                                                    ~~~~~~~~^~~~~~~~~~~
MemoryError

```
