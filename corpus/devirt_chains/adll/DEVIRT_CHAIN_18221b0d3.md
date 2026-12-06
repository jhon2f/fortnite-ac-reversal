# Devirtualization FAILED — adll vmenter 0x18221b0d3

```
Traceback (most recent call last):
  File "C:\Users\user\Downloads\eac\extract\scale_devirt.py", line 147, in _worker_run_one
    opt_result = OP.optimize_trace(trace_path, md_path)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\opt_passes.py", line 853, in optimize_trace
    s.rhs = fold(s.rhs)
            ^^^^^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\opt_passes.py", line 214, in fold
    new_args.append(fold(a))
                    ^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\opt_passes.py", line 214, in fold
    new_args.append(fold(a))
                    ^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\opt_passes.py", line 214, in fold
    new_args.append(fold(a))
                    ^^^^^^^
  [Previous line repeated 33 more times]
SystemError: error return without exception set

```
