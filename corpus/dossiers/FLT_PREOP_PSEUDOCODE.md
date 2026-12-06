# EAC FLT PreOperation — Recovered State-Transition Pseudocode

This is a readable reconstruction of the 20 classified operations in the current concrete path.

| Step | Operation | Immediate / State | Handler |
|---:|---|---|---|
| 0 | `sub` | `0x374acc68cabbc9c5` | `0x1403f55b7` |
| 1 | `add` | `0xf09ddf0a3cf9a05a` | `0x1412724ad` |
| 2 | `calc_jmp` | `0x14046cb11` | `0x14046cb11` |
| 3 | `nor` | `0x835e0bd003d59f79` | `0x1424adfaa` |
| 4 | `add` | `0x0` | `0x14038d51d` |
| 5 | `calc_jmp` | `0x14046cb11` | `0x14043d84b` |
| 6 | `add` | `0xf09ddf0a3cf9a05a` | `0x141d27858` |
| 7 | `calc_jmp` | `0x14046cb11` | `0x14046cb11` |
| 8 | `nor` | `0x6e60c8ee2cc4edb7` | `0x1424adfaa` |
| 9 | `sub` | `0x6e60c8ee2cc4edb7` | `0x14043fa3d` |
| 10 | `add` | `0xf09ddf0a3cf9a05a` | `0x141998833` |
| 11 | `calc_jmp` | `0x14046cb11` | `0x14046cb11` |
| 12 | `nor` | `0x15a519b23fa5e0f` | `0x1424adfaa` |
| 13 | `sub` | `0x15a519b23fa5e0f` | `0x14038d51d` |
| 14 | `calc_jmp` | `0x14046cb11` | `0x1403b2d4c` |
| 15 | `add` | `0xf09ddf0a3cf9a05a` | `0x14013395e` |
| 16 | `calc_jmp` | `0x14046cb11` | `0x14046cb11` |
| 17 | `nor` | `0xbe6ace29dfb631c4` | `0x1424adfaa` |
| 18 | `fetch` | `0x1403a9a48` | `0x1403a9a40` |
| 19 | `vmexit` | `0x14046cb11` | `0x140001000` |

## C-like reconstruction

The operation stream is the VM's state machine, not ordinary x64. A close pseudocode rendering is:

```c
void ioctl_dispatcher_vm(void) {
    // step 0 @ 0x1403f55b7
    state = state - 0x374acc68cabbc9c5;
    // step 1 @ 0x1412724ad
    state = state + 0xf09ddf0a3cf9a05a;
    // step 2 @ 0x14046cb11
    // compute next handler from current state
    // step 3 @ 0x1424adfaa
    state = ~(state | 0x835e0bd003d59f79);
    // step 4 @ 0x14038d51d
    state = state + 0x0;
    // step 5 @ 0x14043d84b
    // compute next handler from current state
    // step 6 @ 0x141d27858
    state = state + 0xf09ddf0a3cf9a05a;
    // step 7 @ 0x14046cb11
    // compute next handler from current state
    // step 8 @ 0x1424adfaa
    state = ~(state | 0x6e60c8ee2cc4edb7);
    // step 9 @ 0x14043fa3d
    state = state - 0x6e60c8ee2cc4edb7;
    // step 10 @ 0x141998833
    state = state + 0xf09ddf0a3cf9a05a;
    // step 11 @ 0x14046cb11
    // compute next handler from current state
    // step 12 @ 0x1424adfaa
    state = ~(state | 0x15a519b23fa5e0f);
    // step 13 @ 0x14038d51d
    state = state - 0x15a519b23fa5e0f;
    // step 14 @ 0x1403b2d4c
    // compute next handler from current state
    // step 15 @ 0x14013395e
    state = state + 0xf09ddf0a3cf9a05a;
    // step 16 @ 0x14046cb11
    // compute next handler from current state
    // step 17 @ 0x1424adfaa
    state = ~(state | 0xbe6ace29dfb631c4);
    // step 18 @ 0x1403a9a40
    // fetch immediate 0x1403a9a48
    // step 19 @ 0x140001000
    return;
}
```

**Limit:** this is a single concrete path. It does not describe other IOCTL-specific inputs.