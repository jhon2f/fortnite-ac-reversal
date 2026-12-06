# Devirtualization FAILED — adll vmenter 0x182224110

```
Traceback (most recent call last):
  File "C:\Users\user\Downloads\eac\extract\scale_devirt.py", line 147, in _worker_run_one
    opt_result = OP.optimize_trace(trace_path, md_path)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\user\Downloads\eac\extract\opt_passes.py", line 853, in optimize_trace
    s.rhs = fold(s.rhs)
            ^^^^^^^^^^^
TypeError: parse_sexp.<locals>.read_expr() takes 0 positional arguments but 1 was given

```
