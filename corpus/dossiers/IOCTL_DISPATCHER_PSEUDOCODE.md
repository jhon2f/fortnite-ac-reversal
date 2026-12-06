# EAC IOCTL Dispatcher — Recovered State-Transition Pseudocode

This is a readable reconstruction of the 26 classified operations in the current concrete path.

| Step | Operation | Immediate / State | Handler |
|---:|---|---|---|
| 0 | `sub` | `0x8686ba577ae3b6a8` | `0x140433822` |
| 1 | `add` | `0x17a38f7f1a2e7ede` | `0x141b8236c` |
| 2 | `calc_jmp` | `0x14044a070` | `0x14044a070` |
| 3 | `xor` | `0x4cacbe53c78b2e04` | `0x141f675f3` |
| 4 | `add` | `0x0` | `0x14038d51d` |
| 5 | `calc_jmp` | `0x14044a070` | `0x14043e891` |
| 6 | `add` | `0x8be71b9daafdf775` | `0x141d53128` |
| 7 | `calc_jmp` | `0x14044a070` | `0x14040772c` |
| 8 | `nor` | `0x76cfd15594b5ef2f` | `0x1414e8928` |
| 9 | `calc_jmp` | `0x14044a070` | `0x14042058d` |
| 10 | `xor` | `0xb1dc6536fabe2faf` | `0x1418a2371` |
| 11 | `sub` | `0xb1dc6536fabe2faf` | `0x1403a06c4` |
| 12 | `add` | `0x555cd441d06efa93` | `0x141d0e795` |
| 13 | `calc_jmp` | `0x14044a070` | `0x1403d8a26` |
| 14 | `nor` | `0x52242340cde7502a` | `0x140ea3788` |
| 15 | `sub` | `0x52242340cde7502a` | `0x14039ffcb` |
| 16 | `add` | `0x47318f6fcf6194e` | `0x1429de376` |
| 17 | `calc_jmp` | `0x14044a070` | `0x1403bb9af` |
| 18 | `xor` | `0x35234dedda15a275` | `0x140a984f5` |
| 19 | `sub` | `0x35234dedda15a275` | `0x14038d643` |
| 20 | `calc_jmp` | `0x14044a070` | `0x1403d18da` |
| 21 | `add` | `0x3c68f645c8fe8038` | `0x14021629d` |
| 22 | `calc_jmp` | `0x14044a070` | `0x14040cc9a` |
| 23 | `nor` | `0xb46d42f898c0f475` | `0x1415a8eec` |
| 24 | `fetch` | `0x14047fc63` | `0x14047fc5b` |
| 25 | `vmexit` | `0x14044a070` | `0x140001000` |

## C-like reconstruction

The operation stream is the VM's state machine, not ordinary x64. A close pseudocode rendering is:

```c
void ioctl_dispatcher_vm(void) {
    // step 0 @ 0x140433822
    state = state - 0x8686ba577ae3b6a8;
    // step 1 @ 0x141b8236c
    state = state + 0x17a38f7f1a2e7ede;
    // step 2 @ 0x14044a070
    // compute next handler from current state
    // step 3 @ 0x141f675f3
    state = state ^ 0x4cacbe53c78b2e04;
    // step 4 @ 0x14038d51d
    state = state + 0x0;
    // step 5 @ 0x14043e891
    // compute next handler from current state
    // step 6 @ 0x141d53128
    state = state + 0x8be71b9daafdf775;
    // step 7 @ 0x14040772c
    // compute next handler from current state
    // step 8 @ 0x1414e8928
    state = ~(state | 0x76cfd15594b5ef2f);
    // step 9 @ 0x14042058d
    // compute next handler from current state
    // step 10 @ 0x1418a2371
    state = state ^ 0xb1dc6536fabe2faf;
    // step 11 @ 0x1403a06c4
    state = state - 0xb1dc6536fabe2faf;
    // step 12 @ 0x141d0e795
    state = state + 0x555cd441d06efa93;
    // step 13 @ 0x1403d8a26
    // compute next handler from current state
    // step 14 @ 0x140ea3788
    state = ~(state | 0x52242340cde7502a);
    // step 15 @ 0x14039ffcb
    state = state - 0x52242340cde7502a;
    // step 16 @ 0x1429de376
    state = state + 0x47318f6fcf6194e;
    // step 17 @ 0x1403bb9af
    // compute next handler from current state
    // step 18 @ 0x140a984f5
    state = state ^ 0x35234dedda15a275;
    // step 19 @ 0x14038d643
    state = state - 0x35234dedda15a275;
    // step 20 @ 0x1403d18da
    // compute next handler from current state
    // step 21 @ 0x14021629d
    state = state + 0x3c68f645c8fe8038;
    // step 22 @ 0x14040cc9a
    // compute next handler from current state
    // step 23 @ 0x1415a8eec
    state = ~(state | 0xb46d42f898c0f475);
    // step 24 @ 0x14047fc5b
    // fetch immediate 0x14047fc63
    // step 25 @ 0x140001000
    return;
}
```

**Limit:** this is a single concrete path. It does not describe other IOCTL-specific inputs.