# EAC Custom 0xFF Body — Recovered State-Transition Pseudocode

This is a readable reconstruction of the 17 classified operations in the current concrete path.

| Step | Operation | Immediate / State | Handler |
|---:|---|---|---|
| 0 | `sub` | `0xc16b54338d570354` | `0x14038d940` |
| 1 | `add` | `0x19ad8989ef850a3a` | `0x14000b51a` |
| 2 | `calc_jmp` | `0x1403cad20` | `0x1403cad20` |
| 3 | `nor` | `0x78b8c5dfdb37e7c2` | `0x140212761` |
| 4 | `add` | `0x0` | `0x14038d51d` |
| 5 | `calc_jmp` | `0x1403cad20` | `0x1403beeee` |
| 6 | `add` | `0x19ad8989ef850a3a` | `0x1401837a4` |
| 7 | `calc_jmp` | `0x1403cad20` | `0x1403cad20` |
| 8 | `nor` | `0x5b770b14dedde899` | `0x140212761` |
| 9 | `sub` | `0x5b770b14dedde899` | `0x14038d51d` |
| 10 | `calc_jmp` | `0x1403cad20` | `0x1403c80ab` |
| 11 | `add` | `0x19ad8989ef850a3a` | `0x1401be276` |
| 12 | `calc_jmp` | `0x1403cad20` | `0x1403cad20` |
| 13 | `nor` | `0xe702e38d93a1279f` | `0x140212761` |
| 14 | `fetch` | `0x140440c8e` | `0x140440c86` |
| 15 | `xor` | `0x0` | `0x140220a91` |
| 16 | `vmexit` | `0x1403cad20` | `0x140001000` |

## C-like reconstruction

The operation stream is the VM's state machine, not ordinary x64. A close pseudocode rendering is:

```c
void ioctl_dispatcher_vm(void) {
    // step 0 @ 0x14038d940
    state = state - 0xc16b54338d570354;
    // step 1 @ 0x14000b51a
    state = state + 0x19ad8989ef850a3a;
    // step 2 @ 0x1403cad20
    // compute next handler from current state
    // step 3 @ 0x140212761
    state = ~(state | 0x78b8c5dfdb37e7c2);
    // step 4 @ 0x14038d51d
    state = state + 0x0;
    // step 5 @ 0x1403beeee
    // compute next handler from current state
    // step 6 @ 0x1401837a4
    state = state + 0x19ad8989ef850a3a;
    // step 7 @ 0x1403cad20
    // compute next handler from current state
    // step 8 @ 0x140212761
    state = ~(state | 0x5b770b14dedde899);
    // step 9 @ 0x14038d51d
    state = state - 0x5b770b14dedde899;
    // step 10 @ 0x1403c80ab
    // compute next handler from current state
    // step 11 @ 0x1401be276
    state = state + 0x19ad8989ef850a3a;
    // step 12 @ 0x1403cad20
    // compute next handler from current state
    // step 13 @ 0x140212761
    state = ~(state | 0xe702e38d93a1279f);
    // step 14 @ 0x140440c86
    // fetch immediate 0x140440c8e
    // step 15 @ 0x140220a91
    state = state ^ 0x0;
    // step 16 @ 0x140001000
    return;
}
```

**Limit:** this is a single concrete path. It does not describe other IOCTL-specific inputs.