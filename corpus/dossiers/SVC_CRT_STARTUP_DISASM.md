# svc.exe CRT startup (from EntryPoint 0x483840)

## Entry @ 0x483840

```
0x483840: call 0x48384a   # __security_init_cookie
0x483845: jmp  0x4836b2   # CRT startup
```

## CRT startup @ 0x4836b2

```
4836b2: push     0x14
4836b4: push     0x4d0808
4836b9: call     0x46a620
4836be: push     1
4836c0: call     0x44cab4
4836c5: pop      ecx
4836c6: test     al, al
4836c8: je       0x483821
4836ce: xor      bl, bl
4836d0: mov      byte ptr [ebp - 0x19], bl
4836d3: mov      dword ptr [ebp - 4], 0
4836da: call     0x44ca65
4836df: mov      byte ptr [ebp - 0x24], al
4836e2: mov      eax, dword ptr [0x4d4904]
4836e7: xor      ecx, ecx
4836e9: inc      ecx
4836ea: cmp      eax, ecx
4836ec: je       0x483821
4836f2: test     eax, eax
4836f4: jne      0x48373f
4836f6: mov      dword ptr [0x4d4904], ecx
4836fc: push     0x4cba44
483701: push     0x4cba20
483706: call     0x495ebc
48370b: pop      ecx
48370c: pop      ecx
48370d: test     eax, eax
48370f: je       0x483722
483711: mov      dword ptr [ebp - 4], 0xfffffffe
483718: mov      eax, 0xff
48371d: jmp      0x483811
483722: push     0x4cba1c
483727: push     0x4cb9e0
48372c: call     0x495e91
483731: pop      ecx
483732: pop      ecx
483733: mov      dword ptr [0x4d4904], 2
48373d: jmp      0x483744
48373f: mov      bl, cl
483741: mov      byte ptr [ebp - 0x19], bl
483744: push     dword ptr [ebp - 0x24]
483747: call     0x44ca97
48374c: pop      ecx
48374d: call     0x48393e
483752: mov      esi, eax
483754: xor      edi, edi
483756: cmp      dword ptr [esi], edi
483758: je       0x483775
48375a: push     esi
48375b: call     0x44c9ce
483760: pop      ecx
483761: test     al, al
483763: je       0x483775
483765: mov      esi, dword ptr [esi]
483767: push     edi
483768: push     2
48376a: push     edi
48376b: mov      ecx, esi
48376d: call     dword ptr [0x4cb9d8]
483773: call     esi
483775: call     0x483944
48377a: mov      esi, eax
48377c: cmp      dword ptr [esi], edi
48377e: je       0x483793
483780: push     esi
483781: call     0x44c9ce
483786: pop      ecx
483787: test     al, al
483789: je       0x483793
48378b: push     dword ptr [esi]
48378d: call     0x4926ff
483792: pop      ecx
483793: call     0x4958f9
483798: mov      edi, eax
48379a: call     0x488df2
48379f: mov      esi, dword ptr [eax]
4837a1: call     0x488dec
4837a6: push     edi
4837a7: push     esi
4837a8: push     dword ptr [eax]
4837aa: call     0x42ae10
4837af: add      esp, 0xc
4837b2: mov      esi, eax
4837b4: call     0x46a458
4837b9: test     al, al
4837bb: je       0x483828
4837bd: test     bl, bl
4837bf: jne      0x4837c6
4837c1: call     0x4926e1
4837c6: push     0
4837c8: push     1
4837ca: call     0x44caed
4837cf: pop      ecx
4837d0: pop      ecx
4837d1: mov      dword ptr [ebp - 4], 0xfffffffe
4837d8: mov      eax, esi
4837da: jmp      0x483811
4837dc: mov      ecx, dword ptr [ebp - 0x14]
4837df: mov      eax, dword ptr [ecx]
4837e1: mov      eax, dword ptr [eax]
4837e3: mov      dword ptr [ebp - 0x20], eax
4837e6: push     ecx
4837e7: push     eax
4837e8: call     0x496bb2
4837ed: pop      ecx
4837ee: pop      ecx
4837ef: ret      
```

## Direct calls from CRT startup

- `0x4836b9` → `0x46a620`
- `0x4836c0` → `0x44cab4`
- `0x4836da` → `0x44ca65`
- `0x483706` → `0x495ebc`
- `0x48372c` → `0x495e91`
- `0x483747` → `0x44ca97`
- `0x48374d` → `0x48393e`
- `0x48375b` → `0x44c9ce`
- `0x483775` → `0x483944`
- `0x483781` → `0x44c9ce`
- `0x48378d` → `0x4926ff`
- `0x483793` → `0x4958f9`
- `0x48379a` → `0x488df2`
- `0x4837a1` → `0x488dec`
- `0x4837aa` → `0x42ae10`
