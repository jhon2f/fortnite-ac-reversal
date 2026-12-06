# EAC driver — VM opcode classification

Byte-verified via chain-walking 9,191 VMENTER sites through 1 step,
reaching 5,007 unique step-1 handlers (the actual VM opcodes).

## Operation tag distribution

- `OTHER`: 2020
- `DEREF`: 927
- `SLOT_LOAD,DEREF`: 781
- `CAS128,CAS,LOCK,SLOT_LOAD,DEREF`: 194
- `CAS128,CAS,LOCK`: 190
- `CAS128,CAS,LOCK,DEREF`: 169
- `SLOT_LOAD`: 67
- `XCHG`: 53
- `XCHG,SLOT_LOAD,DEREF`: 50
- `CAS,LOCK,DEREF`: 49
- `LOCK,SLOT_LOAD,DEREF`: 46
- `LOCK,DEREF`: 45
- `CAS,LOCK`: 45
- `LOCK`: 45
- `XCHG,DEREF`: 44
- `CAS,LOCK,SLOT_LOAD,DEREF`: 36
- `WRMSR`: 25
- `CPUID`: 20
- `CPUID,SLOT_LOAD,DEREF`: 17
- `RDMSR`: 15
- `CPUID,DEREF`: 10
- `CAS128,CAS,LOCK,SLOT_LOAD`: 8
- `WRMSR,SLOT_LOAD,DEREF`: 8
- `INVLPG`: 7
- `WRMSR,DEREF`: 7
- `RDMSR,DEREF`: 7
- `CAS,XCHG,LOCK,SLOT_LOAD,DEREF`: 6
- `RDMSR,SLOT_LOAD,DEREF`: 5
- `RDMSR,CAS128,CAS,LOCK`: 5
- `CPUID,SLOT_LOAD`: 5
- `CPUID,CAS128,CAS,LOCK,SLOT_LOAD`: 4
- `INT3,DEREF`: 4
- `WRMSR,SLOT_LOAD`: 4
- `INT3`: 4
- `INVLPG,SLOT_LOAD,DEREF`: 4
- `WRMSR,CAS128,CAS,LOCK`: 3
- `IN,DEREF`: 3
- `OUT`: 3
- `WRMSR,CAS128,CAS,LOCK,DEREF`: 3
- `OUT,SLOT_LOAD,DEREF`: 3
- `CAS128,CAS,XCHG,LOCK,DEREF`: 3
- `INVLPG,DEREF`: 3
- `WRMSR,CAS128,CAS,XCHG,LOCK,SLOT_LOAD,DEREF`: 3
- `WRMSR,LOCK`: 3
- `XCHG,LOCK`: 3
- `CAS,XCHG,LOCK,DEREF`: 3
- `WRMSR,CAS,LOCK,DEREF`: 3
- `CPUID,WRMSR,DEREF`: 2
- `CAS128,CAS,XCHG,LOCK,SLOT_LOAD,DEREF`: 2
- `INT3,CAS128,CAS,XCHG,LOCK`: 2
- `RDMSR,CAS128,CAS,LOCK,SLOT_LOAD,DEREF`: 2
- `CAS,XCHG,LOCK`: 2
- `CPUID,CAS128,CAS,LOCK`: 2
- `CPUID,CAS128,CAS,LOCK,SLOT_LOAD,DEREF`: 2
- `WRMSR,XCHG`: 2
- `RDMSR,SLOT_LOAD`: 2
- `WRMSR,XCHG,DEREF`: 2
- `XCHG,LOCK,DEREF`: 2
- `CAS128,CAS,XCHG,LOCK`: 2
- `IN`: 1
- `CPUID,OUT`: 1
- `WRMSR,LOCK,DEREF`: 1
- `INVLPG,LOCK,DEREF`: 1
- `OUT,LOCK,SLOT_LOAD,DEREF`: 1
- `RDMSR,CAS128,CAS,LOCK,DEREF`: 1
- `OUT,DEREF`: 1
- `IN,SLOT_LOAD,DEREF`: 1
- `RDPMC,DEREF`: 1
- `INT3,SLOT_LOAD,DEREF`: 1
- `WRMSR,LOCK,SLOT_LOAD,DEREF`: 1
- `OUT,LOCK,DEREF`: 1
- `WRMSR,CAS,LOCK`: 1
- `WRMSR,LOCK,SLOT_LOAD`: 1
- `WRMSR,CAS128,CAS,LOCK,SLOT_LOAD,DEREF`: 1
- `RDMSR,XCHG`: 1
- `WRMSR,CAS128,CAS,XCHG,LOCK,DEREF`: 1
- `RDMSR,LOCK,SLOT_LOAD,DEREF`: 1
- `CPUID,IN,SLOT_LOAD,DEREF`: 1
- `RDPMC,SLOT_LOAD,DEREF`: 1
- `CPUID,IN,SLOT_LOAD`: 1

## Special x86-system opcodes identified in VM

### VM opcode: `CAS` (742 handler VAs)

- `0x1403ba9c7` (called from 3 VMENTER sites)
- `0x140435298` (called from 2 VMENTER sites)
- `0x14040d2e6` (called from 3 VMENTER sites)
- `0x14039f6bf` (called from 2 VMENTER sites)
- `0x1403e362b` (called from 2 VMENTER sites)
- `0x1403d2c82` (called from 3 VMENTER sites)
- `0x140441cdf` (called from 2 VMENTER sites)
- `0x14045c4fd` (called from 2 VMENTER sites)
- `0x14039da15` (called from 1 VMENTER sites)
- `0x140402bfd` (called from 3 VMENTER sites)
- `0x14042a5b9` (called from 2 VMENTER sites)
- `0x1403edf19` (called from 2 VMENTER sites)
- `0x140423221` (called from 1 VMENTER sites)
- `0x1403d8ac1` (called from 2 VMENTER sites)
- `0x1403c3753` (called from 2 VMENTER sites)
- `0x1403d98cb` (called from 3 VMENTER sites)
- `0x14047fd7a` (called from 1 VMENTER sites)
- `0x14041732f` (called from 3 VMENTER sites)
- `0x140438f61` (called from 1 VMENTER sites)
- `0x14039d454` (called from 2 VMENTER sites)

### VM opcode: `CAS128` (597 handler VAs)

- `0x1403ba9c7` (called from 3 VMENTER sites)
- `0x140435298` (called from 2 VMENTER sites)
- `0x14040d2e6` (called from 3 VMENTER sites)
- `0x14039f6bf` (called from 2 VMENTER sites)
- `0x1403e362b` (called from 2 VMENTER sites)
- `0x14045c4fd` (called from 2 VMENTER sites)
- `0x14039da15` (called from 1 VMENTER sites)
- `0x140402bfd` (called from 3 VMENTER sites)
- `0x14042a5b9` (called from 2 VMENTER sites)
- `0x140423221` (called from 1 VMENTER sites)
- `0x1403d8ac1` (called from 2 VMENTER sites)
- `0x1403d98cb` (called from 3 VMENTER sites)
- `0x14047fd7a` (called from 1 VMENTER sites)
- `0x140438f61` (called from 1 VMENTER sites)
- `0x14039d454` (called from 2 VMENTER sites)
- `0x1403bde3a` (called from 2 VMENTER sites)
- `0x140395855` (called from 2 VMENTER sites)
- `0x1403e40c2` (called from 2 VMENTER sites)
- `0x14042fc42` (called from 3 VMENTER sites)
- `0x14049c031` (called from 2 VMENTER sites)

### VM opcode: `WRMSR` (71 handler VAs)

- `0x1403d8ac1` (called from 2 VMENTER sites)
- `0x140490a5d` (called from 2 VMENTER sites)
- `0x14043e803` (called from 4 VMENTER sites)
- `0x14039a891` (called from 3 VMENTER sites)
- `0x14047e86c` (called from 2 VMENTER sites)
- `0x140485f0f` (called from 1 VMENTER sites)
- `0x1403d8a26` (called from 1 VMENTER sites)
- `0x14047e858` (called from 3 VMENTER sites)
- `0x1403addcb` (called from 4 VMENTER sites)
- `0x14049eaa6` (called from 4 VMENTER sites)
- `0x1403b5b40` (called from 2 VMENTER sites)
- `0x1403bd3c6` (called from 3 VMENTER sites)
- `0x140453b65` (called from 2 VMENTER sites)
- `0x140453c5c` (called from 2 VMENTER sites)
- `0x1403bed4b` (called from 1 VMENTER sites)
- `0x1404485eb` (called from 2 VMENTER sites)
- `0x1403add8a` (called from 4 VMENTER sites)
- `0x1403daa1c` (called from 1 VMENTER sites)
- `0x14046d217` (called from 2 VMENTER sites)
- `0x14042e7d6` (called from 1 VMENTER sites)

### VM opcode: `CPUID` (65 handler VAs)

- `0x1404021fe` (called from 4 VMENTER sites)
- `0x140435298` (called from 2 VMENTER sites)
- `0x14039cbe2` (called from 2 VMENTER sites)
- `0x140490a5d` (called from 2 VMENTER sites)
- `0x1403e40c2` (called from 2 VMENTER sites)
- `0x140467b46` (called from 3 VMENTER sites)
- `0x1403fe7f5` (called from 1 VMENTER sites)
- `0x14044a3af` (called from 4 VMENTER sites)
- `0x1403ef628` (called from 1 VMENTER sites)
- `0x1403f4b01` (called from 1 VMENTER sites)
- `0x14044dc40` (called from 1 VMENTER sites)
- `0x1403ddb2f` (called from 3 VMENTER sites)
- `0x1403ffaae` (called from 2 VMENTER sites)
- `0x14044dd1c` (called from 1 VMENTER sites)
- `0x1403b88e2` (called from 3 VMENTER sites)
- `0x1403ddc23` (called from 2 VMENTER sites)
- `0x1403e5dc3` (called from 3 VMENTER sites)
- `0x14047cecf` (called from 3 VMENTER sites)
- `0x14049aa60` (called from 1 VMENTER sites)
- `0x140435197` (called from 3 VMENTER sites)

### VM opcode: `RDMSR` (39 handler VAs)

- `0x1403eaa80` (called from 3 VMENTER sites)
- `0x1403af797` (called from 2 VMENTER sites)
- `0x14043fc8e` (called from 4 VMENTER sites)
- `0x14043fc5b` (called from 2 VMENTER sites)
- `0x1403eaa7b` (called from 1 VMENTER sites)
- `0x1404041f3` (called from 2 VMENTER sites)
- `0x1403da917` (called from 1 VMENTER sites)
- `0x1404647cb` (called from 3 VMENTER sites)
- `0x14040712c` (called from 2 VMENTER sites)
- `0x140482d4f` (called from 2 VMENTER sites)
- `0x1403ae177` (called from 2 VMENTER sites)
- `0x1403ae24e` (called from 1 VMENTER sites)
- `0x1403af63e` (called from 1 VMENTER sites)
- `0x1403af6d4` (called from 1 VMENTER sites)
- `0x14043fbb0` (called from 1 VMENTER sites)
- `0x140484af2` (called from 1 VMENTER sites)
- `0x1403da87f` (called from 1 VMENTER sites)
- `0x1403da96c` (called from 4 VMENTER sites)
- `0x1403ae18b` (called from 1 VMENTER sites)
- `0x14043fca7` (called from 1 VMENTER sites)

### VM opcode: `INVLPG` (15 handler VAs)

- `0x1403efb55` (called from 2 VMENTER sites)
- `0x1403b43cf` (called from 1 VMENTER sites)
- `0x1403c090b` (called from 1 VMENTER sites)
- `0x1403c09ef` (called from 2 VMENTER sites)
- `0x1403efbeb` (called from 2 VMENTER sites)
- `0x1403b4267` (called from 2 VMENTER sites)
- `0x1403c0910` (called from 3 VMENTER sites)
- `0x140475caa` (called from 1 VMENTER sites)
- `0x14042a051` (called from 1 VMENTER sites)
- `0x1403efb0a` (called from 2 VMENTER sites)
- `0x140475b64` (called from 3 VMENTER sites)
- `0x1403f2e76` (called from 1 VMENTER sites)
- `0x1403c0901` (called from 1 VMENTER sites)
- `0x1403efbe1` (called from 2 VMENTER sites)
- `0x1403efb0f` (called from 2 VMENTER sites)

### VM opcode: `OUT` (10 handler VAs)

- `0x1403f4b01` (called from 1 VMENTER sites)
- `0x1403af1d4` (called from 3 VMENTER sites)
- `0x14040fce6` (called from 3 VMENTER sites)
- `0x140399571` (called from 1 VMENTER sites)
- `0x14040fc9b` (called from 3 VMENTER sites)
- `0x140399502` (called from 2 VMENTER sites)
- `0x14040fceb` (called from 1 VMENTER sites)
- `0x140452922` (called from 2 VMENTER sites)
- `0x1403af21f` (called from 2 VMENTER sites)
- `0x1403996b4` (called from 1 VMENTER sites)

### VM opcode: `IN` (7 handler VAs)

- `0x1403a4ee1` (called from 2 VMENTER sites)
- `0x1403a4f4f` (called from 3 VMENTER sites)
- `0x1403a4f6d` (called from 3 VMENTER sites)
- `0x140433a99` (called from 1 VMENTER sites)
- `0x1403a4f45` (called from 2 VMENTER sites)
- `0x1403e906f` (called from 3 VMENTER sites)
- `0x1403e915a` (called from 1 VMENTER sites)

