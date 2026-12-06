# adll — static .data vs runtime dump byte-diff

Static `.data` size: 34,672,320 bytes (padded from 34,396,672 raw + bss to 34,672,320 virt)
Runtime dump size: 34,672,320 bytes
Static `.data` VA: `0x180103000`

**Changed 8-byte qwords**: 2,049 (0% of 34672320 bytes)

## Classification of runtime-written values

| kind | count |
|---|---:|
| user-space hi (kernel32/ntdll range) | 1,626 |
| other | 417 |
| low-dword only | 3 |
| small-integer | 3 |

## First 100 CODE-POINTER-SHAPED runtime writes

| off in .data | runtime VA | kind |
|---|---|---|
| `0x20cd500` (VA `0x1821d0500`) | `0x7ffd94b80718` | usermode_hi |
| `0x20cd508` (VA `0x1821d0508`) | `0x7ffd94b80738` | usermode_hi |
| `0x20cd510` (VA `0x1821d0510`) | `0x7ffd94b80760` | usermode_hi |
| `0x20cd518` (VA `0x1821d0518`) | `0x7ffd94b80780` | usermode_hi |
| `0x20cd520` (VA `0x1821d0520`) | `0x7ffd94b80624` | usermode_hi |
| `0x20cd528` (VA `0x1821d0528`) | `0x7ffd94b806a0` | usermode_hi |
| `0x20cd530` (VA `0x1821d0530`) | `0x7ffd94b80690` | usermode_hi |
| `0x20cd538` (VA `0x1821d0538`) | `0x7ffd94b805f0` | usermode_hi |
| `0x20cd540` (VA `0x1821d0540`) | `0x7ffd94b80618` | usermode_hi |
| `0x20cd548` (VA `0x1821d0548`) | `0x7ffd94b80790` | usermode_hi |
| `0x20cd550` (VA `0x1821d0550`) | `0x7ffd94b80770` | usermode_hi |
| `0x20cd558` (VA `0x1821d0558`) | `0x7ffd94b80748` | usermode_hi |
| `0x20cd560` (VA `0x1821d0560`) | `0x7ffd94b80728` | usermode_hi |
| `0x20cd568` (VA `0x1821d0568`) | `0x7ffd94b80708` | usermode_hi |
| `0x20cd570` (VA `0x1821d0570`) | `0x7ffd94b806d0` | usermode_hi |
| `0x20cd580` (VA `0x1821d0580`) | `0x7ffd94b8065c` | usermode_hi |
| `0x20cd588` (VA `0x1821d0588`) | `0x7ffd94b80648` | usermode_hi |
| `0x20cd590` (VA `0x1821d0590`) | `0x7ffd94b80660` | usermode_hi |
| `0x20cd598` (VA `0x1821d0598`) | `0x7ffd94b80624` | usermode_hi |
| `0x20cd5a0` (VA `0x1821d05a0`) | `0x7ffd94b80674` | usermode_hi |
| `0x20cd5a8` (VA `0x1821d05a8`) | `0x7ffd94b80650` | usermode_hi |
| `0x20cd5b0` (VA `0x1821d05b0`) | `0x7ffd94b80668` | usermode_hi |
| `0x20cd5b8` (VA `0x1821d05b8`) | `0x7ffd94b8066c` | usermode_hi |
| `0x20cd5c0` (VA `0x1821d05c0`) | `0x7ffd94b80600` | usermode_hi |
| `0x20cd5c8` (VA `0x1821d05c8`) | `0x7ffd94b80700` | usermode_hi |
| `0x20cd5d0` (VA `0x1821d05d0`) | `0x7ffd94b806b8` | usermode_hi |
| `0x20cd5d8` (VA `0x1821d05d8`) | `0x7ffd94b8062c` | usermode_hi |
| `0x20cd5e0` (VA `0x1821d05e0`) | `0x7ffd94b80640` | usermode_hi |
| `0x20cd5e8` (VA `0x1821d05e8`) | `0x7ffd94b806c0` | usermode_hi |
| `0x20cd5f0` (VA `0x1821d05f0`) | `0x7ffd94b806b0` | usermode_hi |
| `0x20cd5f8` (VA `0x1821d05f8`) | `0x7ffd94b806f8` | usermode_hi |
| `0x20cd600` (VA `0x1821d0600`) | `0x7ffd94b80610` | usermode_hi |
| `0x20cd608` (VA `0x1821d0608`) | `0x7ffd94b806e8` | usermode_hi |
| `0x20cd668` (VA `0x1821d0668`) | `0x7ffd94b4ab80` | usermode_hi |
| `0x20cd670` (VA `0x1821d0670`) | `0x7ffd94b4abe0` | usermode_hi |
| `0x20cd678` (VA `0x1821d0678`) | `0x7ffd94b4ac70` | usermode_hi |
| `0x20cd680` (VA `0x1821d0680`) | `0x7ffd94b4ac20` | usermode_hi |
| `0x20cd688` (VA `0x1821d0688`) | `0x7ffd94b4acc0` | usermode_hi |
| `0x20cd690` (VA `0x1821d0690`) | `0x7ffd94b4ace0` | usermode_hi |
| `0x20cd698` (VA `0x1821d0698`) | `0x7ffd94b8063c` | usermode_hi |
| `0x20cd6a0` (VA `0x1821d06a0`) | `0x7ffd94b805ec` | usermode_hi |
| `0x20cd6a8` (VA `0x1821d06a8`) | `0x7ffd94b80634` | usermode_hi |
| `0x20cd6b0` (VA `0x1821d06b0`) | `0x7ffd94b80758` | usermode_hi |
| `0x20cd6b8` (VA `0x1821d06b8`) | `0x7ffd94b8067c` | usermode_hi |
| `0x20cd6c0` (VA `0x1821d06c0`) | `0x7ffd94b806e0` | usermode_hi |
| `0x20d0e08` (VA `0x1821d3e08`) | `0x7ffe9dd9cdb0` | usermode_hi |
| `0x20d0e70` (VA `0x1821d3e70`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0e88` (VA `0x1821d3e88`) | `0x7ffd96c57420` | usermode_hi |
| `0x20d0ea0` (VA `0x1821d3ea0`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0ea8` (VA `0x1821d3ea8`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0eb0` (VA `0x1821d3eb0`) | `0x7ffd96c54000` | usermode_hi |
| `0x20d0eb8` (VA `0x1821d3eb8`) | `0x7ffd96c53f20` | usermode_hi |
| `0x20d0ec0` (VA `0x1821d3ec0`) | `0x7ffd96c53fc0` | usermode_hi |
| `0x20d0ec8` (VA `0x1821d3ec8`) | `0x7ffd96c53fc0` | usermode_hi |
| `0x20d0ed0` (VA `0x1821d3ed0`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0ed8` (VA `0x1821d3ed8`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0ee0` (VA `0x1821d3ee0`) | `0x7ffd96c53f40` | usermode_hi |
| `0x20d0ee8` (VA `0x1821d3ee8`) | `0x7ffd96c53f40` | usermode_hi |
| `0x20d0ef0` (VA `0x1821d3ef0`) | `0x7ffd96c53fa0` | usermode_hi |
| `0x20d0ef8` (VA `0x1821d3ef8`) | `0x7ffd96c53f60` | usermode_hi |
| `0x20d0f00` (VA `0x1821d3f00`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0f08` (VA `0x1821d3f08`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d0f10` (VA `0x1821d3f10`) | `0x7ffd96c53fe0` | usermode_hi |
| `0x20d0f18` (VA `0x1821d3f18`) | `0x7ffd96c53fe0` | usermode_hi |
| `0x20d0f20` (VA `0x1821d3f20`) | `0x7ffd96c57280` | usermode_hi |
| `0x20d0f28` (VA `0x1821d3f28`) | `0x7ffd96c54520` | usermode_hi |
| `0x20d0f38` (VA `0x1821d3f38`) | `0x7ffd96c534e0` | usermode_hi |
| `0x20d0f40` (VA `0x1821d3f40`) | `0x7ffd96c54740` | usermode_hi |
| `0x20d0f48` (VA `0x1821d3f48`) | `0x7ffd96c57280` | usermode_hi |
| `0x20d0f58` (VA `0x1821d3f58`) | `0x7ffd96c534f0` | usermode_hi |
| `0x20d0f60` (VA `0x1821d3f60`) | `0x7ffd96c53f80` | usermode_hi |
| `0x20d0f68` (VA `0x1821d3f68`) | `0x7ffd96c545c0` | usermode_hi |
| `0x20d0f78` (VA `0x1821d3f78`) | `0x7ffd96c53500` | usermode_hi |
| `0x20d0f80` (VA `0x1821d3f80`) | `0x7ffd96c57140` | usermode_hi |
| `0x20d0f88` (VA `0x1821d3f88`) | `0x7ffd96c53f60` | usermode_hi |
| `0x20d0f98` (VA `0x1821d3f98`) | `0x7ffd96c53510` | usermode_hi |
| `0x20d0fa0` (VA `0x1821d3fa0`) | `0x7ffd96c54840` | usermode_hi |
| `0x20d0fa8` (VA `0x1821d3fa8`) | `0x7ffd96c54740` | usermode_hi |
| `0x20d0fb8` (VA `0x1821d3fb8`) | `0x7ffd96c53520` | usermode_hi |
| `0x20d0fc0` (VA `0x1821d3fc0`) | `0x7ffd96c54a40` | usermode_hi |
| `0x20d0fc8` (VA `0x1821d3fc8`) | `0x7ffd96c57140` | usermode_hi |
| `0x20d0fd8` (VA `0x1821d3fd8`) | `0x7ffd96c53530` | usermode_hi |
| `0x20d0fe0` (VA `0x1821d3fe0`) | `0x7ffd96c54020` | usermode_hi |
| `0x20d0fe8` (VA `0x1821d3fe8`) | `0x7ffd96c54a40` | usermode_hi |
| `0x20d0ff8` (VA `0x1821d3ff8`) | `0x7ffd96c53540` | usermode_hi |
| `0x20d1000` (VA `0x1821d4000`) | `0x7ffd96c54520` | usermode_hi |
| `0x20d1008` (VA `0x1821d4008`) | `0x7ffd96c54480` | usermode_hi |
| `0x20d1018` (VA `0x1821d4018`) | `0x7ffd96c53550` | usermode_hi |
| `0x20d1020` (VA `0x1821d4020`) | `0x7ffd96c54440` | usermode_hi |
| `0x20d1028` (VA `0x1821d4028`) | `0x7ffd96c53fe0` | usermode_hi |
| `0x20d1038` (VA `0x1821d4038`) | `0x7ffd96c53560` | usermode_hi |
| `0x20d1040` (VA `0x1821d4040`) | `0x7ffd96c54b00` | usermode_hi |
| `0x20d1048` (VA `0x1821d4048`) | `0x7ffd96c549e0` | usermode_hi |
| `0x20d1050` (VA `0x1821d4050`) | `0x7ffd96c54520` | usermode_hi |
| `0x20d1058` (VA `0x1821d4058`) | `0x7ffd96c53f20` | usermode_hi |
| `0x20d1060` (VA `0x1821d4060`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d1068` (VA `0x1821d4068`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d1070` (VA `0x1821d4070`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d1078` (VA `0x1821d4078`) | `0x7ffd96c53e80` | usermode_hi |
| `0x20d1080` (VA `0x1821d4080`) | `0x7ffd96c54620` | usermode_hi |

_(...+1526 more pointer writes)_

