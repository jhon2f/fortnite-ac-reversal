# Devirtualized pseudocode — chain bdll_1803f9157

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9157` |
| seed | `0x950b74a551765aca` |
| insns_emulated | `4000` |
| expected_insns | `1211` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x154e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1128 |
| raw mem_writes | 6695 |
| stmts after lifting | 7823 |
| constant-only writes before fold | 7154 |
| constant-only writes after fold  | 7154 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 6295 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1550
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2831)
    t2 = (v2921 - v2831)
    t3 = (v6017 ^ v6013)
    t4 = (v6019 * v6013)
    t5 = (v6030 >> 0x3c)
    t6 = (v6039 >> 0x20)
    t7 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
    t8 = (v6057 ^ v6055)
    t9 = (v6059 * v6055)
   t10 = (v6070 >> 0x3c)
   t11 = (v6079 >> 0x20)
   t12 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t13 = (v6015 ^ v6095)
   t14 = (v6097 * v6095)
   t15 = (v6108 >> 0x3c)
   t16 = (v6117 >> 0x20)
   t17 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
   t18 = (v6048 ^ v6026)
   t19 = (v6279 * v6286)
   t20 = (v6088 ^ v6066)
   t21 = (v6292 * v6299)
   t22 = (v6301 ^ v6288)
   t23 = (v6312 ^ v6305)
   t24 = (v6126 ^ v6104)
   t25 = (v6321 * v6095)
   t26 = (v6328 ^ v6288)
   t27 = (v6339 ^ v6332)
   t28 = (v6341 | v6314)
   t29 = concat(extract<63:8>(v6026), ((v6392 == 1) ? 0x1 : 0x0))
   t30 = (v6398 ^ v6394)
   t31 = (v6402 * v6394)
   t32 = (v6413 >> 0x3c)
   t33 = (v6422 >> 0x20)
   t34 = (v6424 >> (zext<64>(extract<7:0>(v6415)) & 0x3f))
   t35 = (v6431 ^ v6409)
   t36 = (v6445 * v6394)
   t37 = (v6452 ^ v6288)
   t38 = concat(0x0, ((v6478 == 1) ? 0x1 : 0x0))
   t39 = (v6484 ^ v6482)
   t40 = (v6486 * v6482)
   t41 = (v6508 >> 0x3c)
   t42 = (v6517 >> 0x20)
   t43 = (v6519 >> (zext<64>(extract<7:0>(v6510)) & 0x3f))
   t44 = (v6526 ^ v6493)
   t45 = (v7149 * v7156)
   t46 = (v7158 ^ v6288)
   t47 = (v7191 + v7162)
   t48 = (v7264 + v7256)
   t49 = (v7484 & 0xffffffffffffff00)
   t50 = (v7136 | v7486)
   t51 = (v7493 - v7477)
   t52 = (v7500 + v7517)
   t53 = (v7486 + v7728)
   t54 = (v7736 - v7477)
   t55 = (v7726 + v7744)
   t56 = (v7767 + v7744)
   t57 = (v7785 + v7744)
   t58 = (v7810 + v7744)
   t59 = (v7835 + v7744)
   t60 = (v7500 + v7728)
   t61 = (v7728 + v3016)
   t62 = (v7853 - v7477)
   t63 = extract<63:56>(v2059)
   t64 = extract<55:48>(v2059)
   t65 = extract<47:40>(v2059)
   t66 = extract<39:32>(v2059)
   t67 = extract<31:24>(v2059)
   t68 = extract<23:16>(v2059)
   t69 = extract<15:8>(v2059)
   t70 = extract<63:56>(v2050)
   t71 = extract<55:48>(v2050)
   t72 = extract<47:40>(v2050)
   t73 = extract<39:32>(v2050)
   t74 = extract<31:24>(v2050)
   t75 = extract<23:16>(v2050)
   t76 = extract<15:8>(v2050)
   t77 = extract<63:56>(v2056)
   t78 = extract<55:48>(v2056)
   t79 = extract<47:40>(v2056)
   t80 = extract<39:32>(v2056)
   t81 = extract<31:24>(v2056)
   t82 = extract<23:16>(v2056)
   t83 = extract<15:8>(v2056)
   t84 = extract<63:56>(v2048)
   t85 = extract<55:48>(v2048)
   t86 = extract<47:40>(v2048)
   t87 = extract<39:32>(v2048)
   t88 = extract<31:24>(v2048)
   t89 = extract<23:16>(v2048)
   t90 = extract<15:8>(v2048)
   t91 = extract<63:56>(v2049)
   t92 = extract<55:48>(v2049)
   t93 = extract<47:40>(v2049)
   t94 = extract<39:32>(v2049)
   t95 = extract<31:24>(v2049)
   t96 = extract<23:16>(v2049)
   t97 = extract<15:8>(v2049)
   t98 = extract<63:56>(v2055)
   t99 = extract<55:48>(v2055)
  t100 = extract<47:40>(v2055)
  t101 = extract<39:32>(v2055)
  t102 = extract<31:24>(v2055)
  t103 = extract<23:16>(v2055)
  t104 = extract<15:8>(v2055)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2247)
  t120 = extract<55:48>(v2247)
  t121 = extract<47:40>(v2247)
  t122 = extract<39:32>(v2247)
  t123 = extract<31:24>(v2247)
  t124 = extract<23:16>(v2247)
  t125 = extract<15:8>(v2247)
  t126 = extract<63:56>(v2058)
  t127 = extract<55:48>(v2058)
  t128 = extract<47:40>(v2058)
  t129 = extract<39:32>(v2058)
  t130 = extract<31:24>(v2058)
  t131 = extract<23:16>(v2058)
  t132 = extract<15:8>(v2058)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2057)
  t141 = extract<55:48>(v2057)
  t142 = extract<47:40>(v2057)
  t143 = extract<39:32>(v2057)
  t144 = extract<31:24>(v2057)
  t145 = extract<23:16>(v2057)
  t146 = extract<15:8>(v2057)
  t147 = extract<63:56>(v2831)
  t148 = extract<55:48>(v2831)
  t149 = extract<47:40>(v2831)
  t150 = extract<39:32>(v2831)
  t151 = extract<31:24>(v2831)
  t152 = extract<23:16>(v2831)
  t153 = extract<15:8>(v2831)
  t154 = extract<63:56>(v3003)
  t155 = extract<55:48>(v3003)
  t156 = extract<47:40>(v3003)
  t157 = extract<39:32>(v3003)
  t158 = extract<31:24>(v3003)
  t159 = extract<23:16>(v3003)
  t160 = extract<15:8>(v3003)
  t161 = extract<63:56>(v3016)
  t162 = extract<55:48>(v3016)
  t163 = extract<47:40>(v3016)
  t164 = extract<39:32>(v3016)
  t165 = extract<31:24>(v3016)
  t166 = extract<23:16>(v3016)
  t167 = extract<15:8>(v3016)
  t168 = (v6456 - v6463)
  t169 = extract<63:56>(v6493)
  t170 = extract<55:48>(v6493)
  t171 = extract<47:40>(v6493)
  t172 = extract<39:32>(v6493)
  t173 = extract<31:24>(v6493)
  t174 = extract<23:16>(v6493)
  t175 = extract<15:8>(v6493)
  t176 = extract<63:56>(v7199)
  t177 = extract<55:48>(v7199)
  t178 = extract<47:40>(v7199)
  t179 = extract<39:32>(v7199)
  t180 = extract<31:24>(v7199)
  t181 = extract<23:16>(v7199)
  t182 = extract<15:8>(v7199)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18121d84d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18154f8fe: mov rbp, rsp
    rbp = v2783;

    // 0x18154f908: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18154f913: mov rax, qword ptr [r12 + 0x10]
    rax = v2109;

    // 0x18154f91c: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x18154f924: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18154f92c: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x18154f93f: sub rcx, r8
    rcx = t1;

    // 0x18154f974: mov rsi, rdx
    rsi = v2913;

    // 0x18154f977: lea rax, [rcx + r8]
    rax = v2831;

    // 0x18154f982: mov rdx, r11
    rdx = v2919;

    // 0x18154f985: sub rdx, r8
    rdx = t2;

    // 0x18154f988: sub rdx, rcx
    rdx = v2923;

    // 0x18154f98f: mov r8, rsi
    r8 = v2915;

    // 0x18154f9b6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18154f9c2: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18154f9cb: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18154f9da: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x18154fa0a: mov rax, r11
    rax = v2919;

    // 0x18154fa21: mov r14, r8
    r14 = v2943;

    // 0x18154fa28: add rcx, rsi
    rcx = v2974;

    // 0x18154fa4a: mov rsi, r15
    rsi = v2833;

    // 0x18154fa4d: xor rsi, rax
    rsi = v3132;

    // 0x18154fa54: mov rcx, rsi
    rcx = v3143;

    // 0x18154fa5b: mov r9, rsi
    r9 = v3143;

    // 0x18154fa62: shr r9, cl
    r9 = v3158;

    // 0x18154fa6f: mov r8, r15
    r8 = v2833;

    // 0x18154fa72: xor r8, rdi
    r8 = v3172;

    // 0x18154fa79: mov rcx, r8
    rcx = v3183;

    // 0x18154fa80: mov rdx, r8
    rdx = v3183;

    // 0x18154faa2: mov rdi, r15
    rdi = v2833;

    // 0x18154faa5: xor rdi, rsi
    rdi = v3234;

    // 0x18154faac: mov rcx, rdi
    rcx = v3245;

    // 0x18154fab3: mov rax, rdi
    rax = v3245;

    // 0x18154fad1: mov rdi, r15
    rdi = v2833;

    // 0x18154fad4: xor rdi, rsi
    rdi = v3292;

    // 0x18154fadb: mov rcx, rdi
    rcx = v3303;

    // 0x18154fae2: mov r8, rdi
    r8 = v3303;

    // 0x18154faf9: mov r10, rcx
    r10 = v3334;

    // 0x18154fb21: sub r11, rbx
    r11 = v2919;

    // 0x18154fb59: mov r8, r15
    r8 = v2833;

    // 0x18154fb5c: xor r8, rdi
    r8 = v3459;

    // 0x18154fb63: mov rcx, r8
    rcx = v3470;

    // 0x18154fb6a: mov r9, r8
    r9 = v3470;

    // 0x18154fb9c: mov r11, rcx
    r11 = v3541;

    // 0x18154fbb3: mov r8, rax
    r8 = v3561;

    // 0x18154fbb6: xor r8, rsi
    r8 = v3563;

    // 0x18154fbbd: mov rcx, r8
    rcx = v3574;

    // 0x18154fbc4: mov rdi, r8
    rdi = v3574;

    // 0x18154fbd8: mov r10, rax
    r10 = v3561;

    // 0x18154fbdb: xor r10, r9
    r10 = v3603;

    // 0x18154fbe2: mov rcx, r10
    rcx = v3614;

    // 0x18154fbe9: mov rdx, r10
    rdx = v3614;

    // 0x18154fc29: mov r8, rax
    r8 = v3561;

    // 0x18154fc2c: xor r8, rdi
    r8 = v3699;

    // 0x18154fc33: mov rcx, r8
    rcx = v3710;

    // 0x18154fc3a: mov r9, r8
    r9 = v3710;

    // 0x18154fc72: mov r9, rax
    r9 = v3561;

    // 0x18154fc75: xor r9, r8
    r9 = v3787;

    // 0x18154fc7c: mov rcx, r9
    rcx = v3798;

    // 0x18154fc83: mov r10, r9
    r10 = v3798;

    // 0x18154fcb9: mov r9, rax
    r9 = v3561;

    // 0x18154fcbc: xor r9, r8
    r9 = v3868;

    // 0x18154fcc3: mov rcx, r9
    rcx = v3879;

    // 0x18154fcca: mov r10, r9
    r10 = v3879;

    // 0x18154fcda: mov rbx, r11
    rbx = v3915;

    // 0x18154fcee: sub r10, r14
    r10 = v3946;

    // 0x18154fd08: mov r8, rax
    r8 = v3561;

    // 0x18154fd0b: xor r8, rsi
    r8 = v3971;

    // 0x18154fd12: mov rcx, r8
    rcx = v3982;

    // 0x18154fd19: mov rdi, r8
    rdi = v3982;

    // 0x18154fd2d: mov r10, rax
    r10 = v3561;

    // 0x18154fd30: xor r10, r9
    r10 = v4011;

    // 0x18154fd37: mov rcx, r10
    rcx = v4022;

    // 0x18154fd3e: mov r11, r10
    r11 = v4022;

    // 0x18154fd45: shr r11, cl
    r11 = v4037;

    // 0x18154fd7d: mov r8, rax
    r8 = v3561;

    // 0x18154fd80: xor r8, rsi
    r8 = v4107;

    // 0x18154fd87: mov rcx, r8
    rcx = v4118;

    // 0x18154fd8e: mov r9, r8
    r9 = v4118;

    // 0x18154fdc7: mov r10, rax
    r10 = v3561;

    // 0x18154fdca: xor r10, r9
    r10 = v4195;

    // 0x18154fdd1: mov rcx, r10
    rcx = v4206;

    // 0x18154fdd8: mov rsi, r10
    rsi = v4206;

    // 0x18154fde9: mov rcx, rdi
    rcx = v4058;

    // 0x18154fe0b: mov r10, rcx
    r10 = v4273;

    // 0x18154fe18: mov r9, rax
    r9 = v3561;

    // 0x18154fe1b: xor r9, r8
    r9 = v4282;

    // 0x18154fe22: mov rcx, r9
    rcx = v4293;

    // 0x18154fe29: mov r11, r9
    r11 = v4293;

    // 0x18154fe36: mov rbx, r10
    rbx = v4322;

    // 0x18154fe4e: add rdx, r14
    rdx = v3665;

    // 0x18154fe54: sub rdi, rdx
    rdi = v4372;

    // 0x18154fe6e: mov r9, rax
    r9 = v3561;

    // 0x18154fe71: xor r9, r8
    r9 = v4397;

    // 0x18154fe78: mov rcx, r9
    rcx = v4408;

    // 0x18154fe7f: mov rdi, r9
    rdi = v4408;

    // 0x18154fe93: mov r11, rax
    r11 = v3561;

    // 0x18154fe96: xor r11, r10
    r11 = v4437;

    // 0x18154fe9d: mov rcx, r11
    rcx = v4448;

    // 0x18154fea4: mov r14, r11
    r14 = v4448;

    // 0x18154fee3: mov r9, rax
    r9 = v3561;

    // 0x18154fee6: xor r9, r8
    r9 = v4533;

    // 0x18154feed: mov rcx, r9
    rcx = v4544;

    // 0x18154fef4: mov r10, r9
    r10 = v4544;

    // 0x18154ff2d: mov r10, rax
    r10 = v3561;

    // 0x18154ff30: xor r10, r9
    r10 = v4621;

    // 0x18154ff37: mov rcx, r10
    rcx = v4632;

    // 0x18154ff3e: mov r11, r10
    r11 = v4632;

    // 0x18154ff7a: add r12, rdx
    r12 = v4364;

    // 0x18154ff7d: sub rdi, r12
    rdi = v4722;

    // 0x18154ff91: mov r11, rdx
    r11 = v4755;

    // 0x18154ffe5: mov rdx, rax
    rdx = v3561;

    // 0x18154ffe8: xor rdx, rdi
    rdx = v4879;

    // 0x18154ffef: mov rcx, rdx
    rcx = v4890;

    // 0x18154fff6: mov rsi, rdx
    rsi = v4890;

    // 0x18155000d: mov r9, rax
    r9 = v3561;

    // 0x181550010: mov r14, rax
    r14 = v3561;

    // 0x181550013: xor r9, r8
    r9 = v4926;

    // 0x18155001a: mov rcx, r9
    rcx = v4939;

    // 0x181550021: mov rdx, r9
    rdx = v4939;

    // 0x181550043: mov r8, rax
    r8 = v3561;

    // 0x181550046: xor r8, rdi
    r8 = v4990;

    // 0x18155004d: mov rcx, r8
    rcx = v5001;

    // 0x181550054: mov r9, r8
    r9 = v5001;

    // 0x18155008f: mov r8, rax
    r8 = v3561;

    // 0x181550092: xor r8, rdi
    r8 = v5073;

    // 0x181550099: mov rcx, r8
    rcx = v5084;

    // 0x1815500a0: mov r9, r8
    r9 = v5084;

    // 0x1815500d5: mov rsi, rax
    rsi = v3561;

    // 0x1815500d8: xor rsi, rdx
    rsi = v5153;

    // 0x1815500df: mov rcx, rsi
    rcx = v5164;

    // 0x1815500e6: mov rdi, rsi
    rdi = v5164;

    // 0x1815500f0: mov r8, r11
    r8 = v4759;

    // 0x1815500f3: add r8, r12
    r8 = v4729;

    // 0x181550107: mov rsi, r14
    rsi = v4930;

    // 0x18155010a: xor rsi, rax
    rsi = v5214;

    // 0x181550111: mov rcx, rsi
    rcx = v5225;

    // 0x181550118: mov rdx, rsi
    rdx = v5225;

    // 0x181550132: mov r13, r8
    r13 = v5195;

    // 0x181550135: mov r11, r8
    r11 = v5195;

    // 0x18155013f: mov rcx, r13
    rcx = v5296;

    // 0x181550146: mov r15, rcx
    r15 = v5306;

    // 0x18155014d: mov r10, rax
    r10 = v5274;

    // 0x181550178: mov rdi, r14
    rdi = v4930;

    // 0x18155017b: xor rdi, rax
    rdi = v5366;

    // 0x181550182: mov rcx, rdi
    rcx = v5377;

    // 0x181550189: mov r8, rdi
    r8 = v5377;

    // 0x1815501be: mov r8, r14
    r8 = v4930;

    // 0x1815501c1: xor r8, rax
    r8 = v5447;

    // 0x1815501c8: mov rcx, r8
    rcx = v5458;

    // 0x1815501cf: mov r9, r8
    r9 = v5458;

    // 0x181550205: mov rsi, r14
    rsi = v4930;

    // 0x181550208: xor rsi, rax
    rsi = v5535;

    // 0x18155020f: mov rcx, rsi
    rcx = v5546;

    // 0x181550216: mov r8, rsi
    r8 = v5546;

    // 0x18155021d: shr r8, cl
    r8 = v5561;

    // 0x18155022c: sub r8, r11
    r8 = v5593;

    // 0x18155022f: sub r8, r15
    r8 = v5600;

    // 0x18155023f: mov r11, rax
    r11 = v5618;

    // 0x18155024c: mov rdi, r14
    rdi = v4930;

    // 0x18155024f: xor rdi, rdx
    rdi = v5628;

    // 0x181550256: mov rcx, rdi
    rcx = v5639;

    // 0x18155025d: mov rax, rdi
    rax = v5639;

    // 0x181550271: mov r9, r14
    r9 = v4930;

    // 0x181550274: xor r9, r8
    r9 = v5668;

    // 0x18155027b: mov rcx, r9
    rcx = v5679;

    // 0x181550282: mov rsi, r9
    rsi = v5679;

    // 0x181550289: shr rsi, cl
    rsi = v5694;

    // 0x1815502d2: mov rdx, r14
    rdx = v4930;

    // 0x1815502d5: xor rdx, rax
    rdx = v5800;

    // 0x1815502dc: mov rcx, rdx
    rcx = v5811;

    // 0x1815502e3: mov r8, rdx
    r8 = v5811;

    // 0x181550315: mov rdx, r14
    rdx = v4930;

    // 0x181550318: mov r9, r14
    r9 = v4930;

    // 0x181550323: xor rdx, rax
    rdx = v5877;

    // 0x18155032a: mov rcx, rdx
    rcx = v5905;

    // 0x181550331: mov r8, rdx
    r8 = v5905;

    // 0x181550366: xor r9, rax
    r9 = v5971;

    // 0x18155036d: mov rcx, r9
    rcx = v5984;

    // 0x181550374: mov r10, r9
    r10 = v5984;

    // 0x181550388: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2831;

    // 0x18155038c: mov rbx, rdx
    rbx = v6015;

    // 0x18155038f: xor rbx, rax
    rbx = t3;

    // 0x181550392: imul rbx, rax
    rbx = t4;

    // 0x181550396: mov rcx, rbx
    rcx = v6026;

    // 0x181550399: shr rcx, 0x3c
    rcx = t5;

    // 0x18155039d: mov r8, rbx
    r8 = v6026;

    // 0x1815503a0: shr r8, 0x20
    r8 = t6;

    // 0x1815503a4: shr r8, cl
    r8 = t7;

    // 0x1815503b1: mov r15, rdx
    r15 = v6015;

    // 0x1815503b4: xor r15, rax
    r15 = t8;

    // 0x1815503b7: imul r15, rax
    r15 = t9;

    // 0x1815503bb: mov rcx, r15
    rcx = v6066;

    // 0x1815503be: shr rcx, 0x3c
    rcx = t10;

    // 0x1815503c2: mov r12, r15
    r12 = v6066;

    // 0x1815503c5: shr r12, 0x20
    r12 = t11;

    // 0x1815503c9: shr r12, cl
    r12 = t12;

    // 0x1815503d6: xor rdx, r14
    rdx = t13;

    // 0x1815503d9: imul rdx, r14
    rdx = t14;

    // 0x1815503dd: mov rcx, rdx
    rcx = v6104;

    // 0x1815503e0: shr rcx, 0x3c
    rcx = t15;

    // 0x1815503e4: mov rax, rdx
    rax = v6104;

    // 0x1815503e7: shr rax, 0x20
    rax = t16;

    // 0x1815503eb: shr rax, cl
    rax = t17;

    // 0x181550409: sub r10, qword ptr [rbp - 0x78]
    r10 = v6160;

    // 0x18155040d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5306;

    // 0x181550411: sub r10, rcx
    r10 = v6167;

    // 0x181550414: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5748;

    // 0x181550418: sub r10, rsi
    r10 = v6177;

    // 0x181550448: sub r13, rdi
    r13 = v5296;

    // 0x18155044b: sub r13, r9
    r13 = v6251;

    // 0x181550458: add rcx, r13
    rcx = v6267;

    // 0x18155045b: mov rsi, rcx
    rsi = v6269;

    // 0x18155045e: xor r8, rbx
    r8 = t18;

    // 0x18155046b: imul r8, rcx
    r8 = t19;

    // 0x18155046f: xor r12, r15
    r12 = t20;

    // 0x18155047c: imul r12, rcx
    r12 = t21;

    // 0x181550480: xor r12, r8
    r12 = t22;

    // 0x18155048d: xor rcx, r12
    rcx = t23;

    // 0x181550490: xor rax, rdx
    rax = t24;

    // 0x181550493: imul rax, r14
    rax = t25;

    // 0x181550497: xor rax, r8
    rax = t26;

    // 0x1815504a4: xor rdx, rax
    rdx = t27;

    // 0x1815504a7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2835;

    // 0x1815504ad: mov r13, qword ptr [rbp - 0x40]
    r13 = v2943;

    // 0x1815504c3: or rdx, rcx
    rdx = t28;

    // 0x1815504d0: mov r9, qword ptr [rbp - 0x18]
    r9 = v2831;

    // 0x1815504d4: mov rdx, r9
    rdx = v6396;

    // 0x1815504d7: sete bl
    rbx = t29;

    // 0x1815504da: xor rdx, rax
    rdx = t30;

    // 0x1815504dd: imul rdx, rax
    rdx = t31;

    // 0x1815504e1: mov rcx, rdx
    rcx = v6409;

    // 0x1815504e4: shr rcx, 0x3c
    rcx = t32;

    // 0x1815504e8: mov rsi, rdx
    rsi = v6409;

    // 0x1815504eb: shr rsi, 0x20
    rsi = t33;

    // 0x1815504ef: shr rsi, cl
    rsi = t34;

    // 0x1815504f5: xor rsi, rdx
    rsi = t35;

    // 0x1815504f8: imul rsi, rax
    rsi = t36;

    // 0x1815504fc: xor rsi, r8
    rsi = t37;

    // 0x18155050f: sete r10b
    r10 = t38;

    // 0x18155051d: mov rdx, r9
    rdx = v6396;

    // 0x181550520: xor rdx, rax
    rdx = t39;

    // 0x181550523: imul rdx, rax
    rdx = t40;

    // 0x18155052b: mov rcx, rdx
    rcx = v6493;

    // 0x18155052e: shr rcx, 0x3c
    rcx = t41;

    // 0x181550532: mov rax, rdx
    rax = v6493;

    // 0x181550535: shr rax, 0x20
    rax = t42;

    // 0x181550539: shr rax, cl
    rax = t43;

    // 0x181550546: mov r9, qword ptr [rbp - 0x48]
    r9 = v4930;

    // 0x18155054a: mov rdx, r9
    rdx = v6535;

    // 0x18155054d: xor rdx, rcx
    rdx = v6533;

    // 0x181550558: mov rcx, rdx
    rcx = v6546;

    // 0x181550577: mov r15, r9
    r15 = v6535;

    // 0x18155057a: xor r15, rcx
    r15 = v6595;

    // 0x181550581: mov rcx, r15
    rcx = v6606;

    // 0x181550588: mov rdx, r15
    rdx = v6606;

    // 0x1815505a3: mov rdx, r9
    rdx = v6535;

    // 0x1815505a6: xor rdx, rcx
    rdx = v6646;

    // 0x1815505b4: mov rcx, rdx
    rcx = v6657;

    // 0x1815505d3: mov rbx, r9
    rbx = v6535;

    // 0x1815505d6: xor rbx, rcx
    rbx = v6706;

    // 0x1815505dd: mov rcx, rbx
    rcx = v6717;

    // 0x1815505e4: mov rdx, rbx
    rdx = v6717;

    // 0x1815505ff: mov r12, r9
    r12 = v6535;

    // 0x181550602: xor r12, rcx
    r12 = v6757;

    // 0x181550609: mov rcx, r12
    rcx = v6768;

    // 0x181550610: mov rdx, r12
    rdx = v6768;

    // 0x18155062b: mov rdx, r9
    rdx = v6535;

    // 0x18155062e: xor rdx, rcx
    rdx = v6808;

    // 0x18155063c: mov rcx, rdx
    rcx = v6819;

    // 0x18155065b: mov r14, r9
    r14 = v6535;

    // 0x18155065e: xor r14, rcx
    r14 = v6868;

    // 0x181550665: mov rcx, r14
    rcx = v6879;

    // 0x18155066c: mov rdx, r14
    rdx = v6879;

    // 0x181550687: mov r11, r9
    r11 = v6535;

    // 0x18155068a: xor r11, rcx
    r11 = v6919;

    // 0x181550691: mov rcx, r11
    rcx = v6930;

    // 0x181550698: mov rdx, r11
    rdx = v6930;

    // 0x1815506a9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x1815506b0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3029;

    // 0x1815506e0: xor r9, rcx
    r9 = v7037;

    // 0x1815506eb: mov rcx, r9
    rcx = v7046;

    // 0x18155071d: mov r13, r10
    r13 = v6480;

    // 0x181550723: xor rax, qword ptr [rbp - 0x18]
    rax = t44;

    // 0x181550731: imul rax, rcx
    rax = t45;

    // 0x181550735: xor rax, r8
    rax = t46;

    // 0x181550742: mov r10, qword ptr [rbp - 0x30]
    r10 = v6354;

    // 0x181550746: mov rcx, r10
    rcx = v7171;

    // 0x18155074d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2805;

    // 0x181550754: add rcx, rdx
    rcx = v7179;

    // 0x181550764: add rsi, rax
    rsi = t47;

    // 0x18155076e: mov r8, qword ptr [rbp - 0x78]
    r8 = v5195;

    // 0x181550772: sub rax, r8
    rax = v7162;

    // 0x181550775: sub rax, qword ptr [rbp - 0x68]
    rax = v7220;

    // 0x181550779: sub rax, qword ptr [rbp - 0x70]
    rax = v7228;

    // 0x18155077d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6223;

    // 0x181550784: sub rax, rsi
    rax = v7236;

    // 0x181550787: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6372;

    // 0x18155078e: sub rax, rdi
    rax = v7246;

    // 0x18155079b: add rcx, rax
    rcx = t48;

    // 0x18155079e: add r8, rdx
    r8 = v7179;

    // 0x1815507a1: add r8, qword ptr [rbp - 0x138]
    r8 = v7274;

    // 0x1815507a8: add r8, rsi
    r8 = v7282;

    // 0x1815507ab: add r8, rdi
    r8 = v7290;

    // 0x1815507c3: add rsi, rcx
    rsi = v7308;

    // 0x1815507ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2818;

    // 0x1815507ce: mov rax, rcx
    rax = v7350;

    // 0x1815507d5: add rax, qword ptr [rbp - 0xc8]
    rax = v7013;

    // 0x1815507df: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7095;

    // 0x1815507e6: or rsi, r13
    rsi = v7379;

    // 0x1815507ed: add rsi, rax
    rsi = v7361;

    // 0x1815507f4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3119;

    // 0x1815507fb: mov rax, qword ptr [rbp - 0x168]
    rax = v3400;

    // 0x18155080a: mov rax, qword ptr [rbp - 0x60]
    rax = v3003;

    // 0x18155080e: sub rax, rcx
    rax = v7433;

    // 0x181550811: or r13, r10
    r13 = v7171;

    // 0x181550818: add rax, rcx
    rax = v7416;

    // 0x181550829: mov r8, qword ptr [rbp - 0x58]
    r8 = v2835;

    // 0x181550830: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3016;

    // 0x181550837: and rsi, 0xffffffffffffff00
    rsi = t49;

    // 0x18155083e: or r9, rsi
    r9 = t50;

    // 0x181550841: sub r9, r10
    r9 = t51;

    // 0x181550844: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3541;

    // 0x18155084b: or rdx, qword ptr [rbp - 0x80]
    rdx = v2871;

    // 0x181550859: lea rax, [r9 + rcx]
    rax = t52;

    // 0x181550861: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6546;

    // 0x181550890: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6657;

    // 0x1815508db: mov rax, r8
    rax = v7475;

    // 0x1815508e7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6819;

    // 0x18155092e: mov rax, qword ptr [rbp - 0x48]
    rax = v7046;

    // 0x181550948: mov rdi, rax
    rdi = v7702;

    // 0x181550957: sub rcx, rdx
    rcx = v7517;

    // 0x18155095a: add rsi, rcx
    rsi = t53;

    // 0x18155095d: sub rsi, r10
    rsi = t54;

    // 0x181550960: add rax, rsi
    rax = t55;

    // 0x18155096a: add r15, rsi
    r15 = t56;

    // 0x181550975: add rbx, rsi
    rbx = t57;

    // 0x181550984: add r8, rsi
    r8 = t58;

    // 0x181550993: add r11, rsi
    r11 = t59;

    // 0x181550996: add r9, rcx
    r9 = t60;

    // 0x181550999: add rcx, qword ptr [rbp - 0xb8]
    rcx = t61;

    // 0x1815509a0: sub rcx, r10
    rcx = t62;

    // 0x1815509a3: add rdx, r10
    rdx = v7477;

    // 0x1815509ae: sub r15, rax
    r15 = v7769;

    // 0x1815509b1: sub rbx, rax
    rbx = v7787;

    // 0x1815509b4: sub r9, rax
    r9 = v7845;

    // 0x1815509b7: sub r8, rax
    r8 = v7812;

    // 0x1815509ba: sub r11, rax
    r11 = v7837;

    // 0x1815509bd: sub rcx, rax
    rcx = v7861;

    // 0x1815509c0: add rdx, rax
    rdx = v7869;

    // 0x1815509cb: sub rbx, r15
    rbx = v7889;

    // 0x1815509ce: sub r9, r15
    r9 = v7897;

    // 0x1815509d1: sub r8, r15
    r8 = v7905;

    // 0x1815509d4: sub r11, r15
    r11 = v7913;

    // 0x1815509d7: sub rcx, r15
    rcx = v7921;

    // 0x1815509da: add rdx, r15
    rdx = v7929;

    // 0x1815509e5: sub r9, rbx
    r9 = v7949;

    // 0x1815509e8: sub r8, rbx
    r8 = v7957;

    // 0x1815509eb: sub r11, rbx
    r11 = v7965;

    // 0x1815509ee: sub rcx, rbx
    rcx = v7973;

    // 0x1815509f1: add rdx, rbx
    rdx = v7981;

    // 0x1815509f4: mov r15, qword ptr [rbp - 0x50]
    r15 = v5274;

    // 0x1815509fc: sub r8, r9
    r8 = v8001;

    // 0x1815509ff: sub r11, r9
    r11 = v8009;

    // 0x181550a02: sub rcx, r9
    rcx = v8017;

    // 0x181550a05: add rdx, r9
    rdx = v8025;

    // 0x181550a08: mov r15, qword ptr [rbp - 0x148]
    r15 = v5730;

    // 0x181550a13: sub r11, r8
    r11 = v8047;

    // 0x181550a16: sub rcx, r8
    rcx = v8055;

    // 0x181550a19: add rdx, r8
    rdx = v8063;

    // 0x181550a1c: mov r14, qword ptr [rbp - 0x140]
    r14 = v6205;

    // 0x181550a27: sub rcx, r11
    rcx = v8085;

    // 0x181550a2a: add rdx, r11
    rdx = v8093;

    // 0x181550a3e: add rdi, rcx
    rdi = v8133;

    // 0x181550a41: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2871;

    // 0x181550a75: mov rsi, rcx
    rsi = v8147;

    // 0x181550ab6: or rax, r13
    rax = v7443;

    // 0x181550ab9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2833;

    // 0x181550ac0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7420;

    // 0x181550acb: add rax, rdx
    rax = v8351;

    // 0x181550ad8: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3042;

    // 0x181550adf: add rsi, rcx
    rsi = v8373;

    // 0x181550ae2: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6354;

    // 0x181550aea: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3029;

    // 0x181550af1: sub rdx, rsi
    rdx = v8391;

    // 0x181550b01: add rcx, rsi
    rcx = v8409;

    // 0x181550b04: mov r8, qword ptr [rbp - 0x28]
    r8 = v7142;

    // 0x181550b0c: add rcx, rdx
    rcx = v8411;

    // 0x181550b27: add rsi, rdx
    rsi = v8439;

    // 0x181550b2a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7199;

    // 0x181550b35: add rsi, rdx
    rsi = v8441;

    // 0x181550b38: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3415;

    // 0x181550b3f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2805;

    // 0x181550b49: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3055;

    // 0x181550b53: mov r9, rdx
    r9 = v8467;

    // 0x181550b74: add r8, rdx
    r8 = v8499;

    // 0x181550b77: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v2990;

    // 0x181550b8e: mov r11, qword ptr [rbp - 0x178]
    r11 = v3519;

    // 0x181550ba6: mov r11, qword ptr [rbp - 0x150]
    r11 = v2673;

    // 0x181550bad: mov r13, qword ptr [rbp - 0x18]
    r13 = v7331;

    // 0x181550bb4: mov r12, qword ptr [rbp - 0x20]
    r12 = v7397;

    // 0x181550bbc: mov r12, qword ptr [rbp - 0x60]
    r12 = v7454;

    // 0x181550bfd: or r9, qword ptr [rbp - 0x98]
    r9 = v8680;

    // 0x181550c04: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4322;

    // 0x181550c0b: or rcx, qword ptr [rbp - 0x88]
    rcx = v4704;

    // 0x181550c12: or rcx, r9
    rcx = v8682;

    // 0x181550c15: or rcx, qword ptr [rbp - 0x50]
    rcx = v8698;

    // 0x181550c19: or rcx, r14
    rcx = v8705;

    // 0x181550c1c: or rcx, r15
    rcx = v8712;

    // 0x181550c29: imul rax, rcx
    rax = v8726;

    // 0x181550c2d: mov rdx, rcx
    rdx = v8719;

    // 0x181550c3a: imul rcx, rdx
    rcx = v8734;

    // 0x181550c4f: sub rcx, rdx
    rcx = v8736;

    // 0x181550c67: add rax, rdx
    rax = v8776;

    // 0x181550c6a: add rax, rsi
    rax = v8784;

    // 0x181550c7d: mov r12, r11
    r12 = v8562;

    // 0x181550c87: pop rbp
    rbp = v2057;

    // 0x1803982d5: mov rsp, r12
    rsp = v8818;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8590;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v2049;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8137;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8365;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803982e5: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t63;
    *(uint8_t*)0x7fff001fee4e = t64;
    *(uint8_t*)0x7fff001fee4d = t65;
    *(uint8_t*)0x7fff001fee4c = t66;
    *(uint8_t*)0x7fff001fee4b = t67;
    *(uint8_t*)0x7fff001fee4a = t68;
    *(uint8_t*)0x7fff001fee49 = t69;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t70;
    *(uint8_t*)0x7fff001fee7e = t71;
    *(uint8_t*)0x7fff001fee7d = t72;
    *(uint8_t*)0x7fff001fee7c = t73;
    *(uint8_t*)0x7fff001fee7b = t74;
    *(uint8_t*)0x7fff001fee7a = t75;
    *(uint8_t*)0x7fff001fee79 = t76;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t77;
    *(uint8_t*)0x7fff001fee26 = t78;
    *(uint8_t*)0x7fff001fee25 = t79;
    *(uint8_t*)0x7fff001fee24 = t80;
    *(uint8_t*)0x7fff001fee23 = t81;
    *(uint8_t*)0x7fff001fee22 = t82;
    *(uint8_t*)0x7fff001fee21 = t83;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t84;
    *(uint8_t*)0x7fff001feebe = t85;
    *(uint8_t*)0x7fff001feebd = t86;
    *(uint8_t*)0x7fff001feebc = t87;
    *(uint8_t*)0x7fff001feebb = t88;
    *(uint8_t*)0x7fff001feeba = t89;
    *(uint8_t*)0x7fff001feeb9 = t90;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t91;
    *(uint8_t*)0x7fff001feec6 = t92;
    *(uint8_t*)0x7fff001feec5 = t93;
    *(uint8_t*)0x7fff001feec4 = t94;
    *(uint8_t*)0x7fff001feec3 = t95;
    *(uint8_t*)0x7fff001feec2 = t96;
    *(uint8_t*)0x7fff001feec1 = t97;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t98;
    *(uint8_t*)0x7fff001feee6 = t99;
    *(uint8_t*)0x7fff001feee5 = t100;
    *(uint8_t*)0x7fff001feee4 = t101;
    *(uint8_t*)0x7fff001feee3 = t102;
    *(uint8_t*)0x7fff001feee2 = t103;
    *(uint8_t*)0x7fff001feee1 = t104;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t105;
    *(uint8_t*)0x7fff001feefe = t106;
    *(uint8_t*)0x7fff001feefd = t107;
    *(uint8_t*)0x7fff001feefc = t108;
    *(uint8_t*)0x7fff001feefb = t109;
    *(uint8_t*)0x7fff001feefa = t110;
    *(uint8_t*)0x7fff001feef9 = t111;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t112;
    *(uint8_t*)0x7fff001fef0e = t113;
    *(uint8_t*)0x7fff001fef0d = t114;
    *(uint8_t*)0x7fff001fef0c = t115;
    *(uint8_t*)0x7fff001fef0b = t116;
    *(uint8_t*)0x7fff001fef0a = t117;
    *(uint8_t*)0x7fff001fef09 = t118;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t119;
    *(uint8_t*)0x7fff001fef36 = t120;
    *(uint8_t*)0x7fff001fef35 = t121;
    *(uint8_t*)0x7fff001fef34 = t122;
    *(uint8_t*)0x7fff001fef33 = t123;
    *(uint8_t*)0x7fff001fef32 = t124;
    *(uint8_t*)0x7fff001fef31 = t125;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t126;
    *(uint8_t*)0x7fff001fef66 = t127;
    *(uint8_t*)0x7fff001fef65 = t128;
    *(uint8_t*)0x7fff001fef64 = t129;
    *(uint8_t*)0x7fff001fef63 = t130;
    *(uint8_t*)0x7fff001fef62 = t131;
    *(uint8_t*)0x7fff001fef61 = t132;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t133;
    *(uint8_t*)0x7fff001fef7e = t134;
    *(uint8_t*)0x7fff001fef7d = t135;
    *(uint8_t*)0x7fff001fef7c = t136;
    *(uint8_t*)0x7fff001fef7b = t137;
    *(uint8_t*)0x7fff001fef7a = t138;
    *(uint8_t*)0x7fff001fef79 = t139;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t140;
    *(uint8_t*)0x7fff001fefbe = t141;
    *(uint8_t*)0x7fff001fefbd = t142;
    *(uint8_t*)0x7fff001fefbc = t143;
    *(uint8_t*)0x7fff001fefbb = t144;
    *(uint8_t*)0x7fff001fefba = t145;
    *(uint8_t*)0x7fff001fefb9 = t146;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f916e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18121d85e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18121d86c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18121d881: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18154f8fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t140;
    *(uint8_t*)0x7fff001fee36 = t141;
    *(uint8_t*)0x7fff001fee35 = t142;
    *(uint8_t*)0x7fff001fee34 = t143;
    *(uint8_t*)0x7fff001fee33 = t144;
    *(uint8_t*)0x7fff001fee32 = t145;
    *(uint8_t*)0x7fff001fee31 = t146;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18154f90c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x32;
    *(uint8_t*)0x7fff001fed86 = 0xdf;
    *(uint8_t*)0x7fff001fed85 = 0xc5;
    *(uint8_t*)0x7fff001fed84 = 0xae;
    *(uint8_t*)0x7fff001fed83 = 0xce;
    *(uint8_t*)0x7fff001fed82 = 0x6a;
    *(uint8_t*)0x7fff001fed81 = 0xd8;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x18154f918: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x18154f934: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x70;
    *(uint8_t*)0x7fff001fedde = 0x31;
    *(uint8_t*)0x7fff001feddd = 0x71;
    *(uint8_t*)0x7fff001feddc = 0xf0;
    *(uint8_t*)0x7fff001feddb = 0x93;
    *(uint8_t*)0x7fff001fedda = 0x83;
    *(uint8_t*)0x7fff001fedd9 = 0x82;
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x18154f942: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t147;
    *(uint8_t*)0x7fff001fee1e = t148;
    *(uint8_t*)0x7fff001fee1d = t149;
    *(uint8_t*)0x7fff001fee1c = t150;
    *(uint8_t*)0x7fff001fee1b = t151;
    *(uint8_t*)0x7fff001fee1a = t152;
    *(uint8_t*)0x7fff001fee19 = t153;
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x18154f95b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe4b61e1b64f6fc93;

    // 0x18154f96e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe4b61e1b64f6fc94;

    // 0x18154f9a4: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x18154f9bb: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v2990;

    // 0x18154f9c7: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t154;
    *(uint8_t*)0x7fff001fedd6 = t155;
    *(uint8_t*)0x7fff001fedd5 = t156;
    *(uint8_t*)0x7fff001fedd4 = t157;
    *(uint8_t*)0x7fff001fedd3 = t158;
    *(uint8_t*)0x7fff001fedd2 = t159;
    *(uint8_t*)0x7fff001fedd1 = t160;
    *(uint64_t*)0x7fff001fedd0 = v3003;

    // 0x18154f9d3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t161;
    *(uint8_t*)0x7fff001fed7e = t162;
    *(uint8_t*)0x7fff001fed7d = t163;
    *(uint8_t*)0x7fff001fed7c = t164;
    *(uint8_t*)0x7fff001fed7b = t165;
    *(uint8_t*)0x7fff001fed7a = t166;
    *(uint8_t*)0x7fff001fed79 = t167;
    *(uint64_t*)0x7fff001fed78 = v3016;

    // 0x18154f9e2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x1e;
    *(uint8_t*)0x7fff001fed96 = 0xb0;
    *(uint8_t*)0x7fff001fed95 = 0x10;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0x4;
    *(uint8_t*)0x7fff001fed92 = 0xaa;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v3029;

    // 0x18154f9f1: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3042;

    // 0x18154fa00: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3055;

    // 0x18154fa07: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x0 = 0x1;

    // 0x18154fa24: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2943;

    // 0x18154fa39: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3119;

    // 0x18154fafc: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xee;
    *(uint8_t*)0x7fff001fecae = 0xbb;
    *(uint8_t*)0x7fff001fecad = 0xaf;
    *(uint8_t*)0x7fff001fecac = 0x7e;
    *(uint8_t*)0x7fff001fecab = 0x89;
    *(uint8_t*)0x7fff001fecaa = 0x27;
    *(uint8_t*)0x7fff001feca9 = 0x59;
    *(uint64_t*)0x7fff001feca8 = v3334;

    // 0x18154fb1a: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xbe;
    *(uint8_t*)0x7fff001feca6 = 0xfe;
    *(uint8_t*)0x7fff001feca5 = 0xf;
    *(uint8_t*)0x7fff001feca4 = 0xbb;
    *(uint8_t*)0x7fff001feca3 = 0xd9;
    *(uint8_t*)0x7fff001feca2 = 0xf7;
    *(uint8_t*)0x7fff001feca1 = 0x2b;
    *(uint64_t*)0x7fff001feca0 = v3374;

    // 0x18154fb28: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3400;

    // 0x18154fb32: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0xc4;
    *(uint8_t*)0x7fff001fecb6 = 0x30;
    *(uint8_t*)0x7fff001fecb5 = 0xc5;
    *(uint8_t*)0x7fff001fecb4 = 0x94;
    *(uint8_t*)0x7fff001fecb3 = 0xaa;
    *(uint8_t*)0x7fff001fecb2 = 0x22;
    *(uint8_t*)0x7fff001fecb1 = 0xc6;
    *(uint64_t*)0x7fff001fecb0 = v3415;

    // 0x18154fb8b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x39;
    *(uint8_t*)0x7fff001fecbe = 0x43;
    *(uint8_t*)0x7fff001fecbd = 0xc0;
    *(uint8_t*)0x7fff001fecbc = 0xcb;
    *(uint8_t*)0x7fff001fecbb = 0xf3;
    *(uint8_t*)0x7fff001fecba = 0x6d;
    *(uint8_t*)0x7fff001fecb9 = 0xf6;
    *(uint64_t*)0x7fff001fecb8 = v3519;

    // 0x18154fb9f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3541;

    // 0x18154fc14: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4364592425d50f45;

    // 0x18154fc5d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x96cc9ab67c08a069;

    // 0x18154fc64: setne byte ptr [rbp - 0xf]
    *(uint8_t*)0x7fff001fee21 = 0x1;

    // 0x18154fca4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xadba000208846d68;

    // 0x18154fcab: setne byte ptr [rbp - 0xe]
    *(uint8_t*)0x7fff001fee22 = 0x1;

    // 0x18154fcdd: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3915;

    // 0x18154fd69: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6972184455d7a3;

    // 0x18154fdb2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x242586d410ef6c14;

    // 0x18154fdb9: setne byte ptr [rbp - 0xd]
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x18154fdf9: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x6a927d57c6574cf7;

    // 0x18154fe39: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4322;

    // 0x18154fe47: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xd3;
    *(uint8_t*)0x7fff001fecd6 = 0xc3;
    *(uint8_t*)0x7fff001fecd5 = 0xca;
    *(uint8_t*)0x7fff001fecd4 = 0x40;
    *(uint8_t*)0x7fff001fecd3 = 0xdb;
    *(uint8_t*)0x7fff001fecd2 = 0xb0;
    *(uint8_t*)0x7fff001fecd1 = 0x28;
    *(uint64_t*)0x7fff001fecd0 = v4349;

    // 0x18154fecf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3621b78715066b1f;

    // 0x18154fed5: setne byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x18154ff18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x503554b0c7371584;

    // 0x18154ff1f: setne byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x18154ff5c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd0b7c4e2a43cc98c;

    // 0x18154ff67: setne byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x18154ff70: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4704;

    // 0x18154ff94: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2833;

    // 0x18154ffb0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18154ffcb: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2871;

    // 0x1815500c7: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x181550138: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5195;

    // 0x181550149: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5306;

    // 0x181550150: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5274;

    // 0x181550163: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x495bcc84002f6f24;

    // 0x18155016a: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1815501a9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc074b213f715cf76;

    // 0x1815501b0: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1815501ef: cmp r9, rax
    *(bytes<0>*)<sym> = 0x83a6be2f77963d82;

    // 0x1815501f5: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x18155029d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5730;

    // 0x1815502a8: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5748;

    // 0x1815502bb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x84a452a86292b135;

    // 0x1815502c1: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1815502c4: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x181550304: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3427fbd9dda690f8;

    // 0x18155031b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4930;

    // 0x18155031f: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181550351: cmp r8, rax
    *(bytes<0>*)<sym> = 0x613a7a8862648a9e;

    // 0x181550362: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18155042b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6205;

    // 0x181550436: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6223;

    // 0x181550441: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6238;

    // 0x1815504b4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6354;

    // 0x1815504bc: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6372;

    // 0x18155050c: cmp rsi, rax
    *(bytes<0>*)<sym> = t168;

    // 0x181550527: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t169;
    *(uint8_t*)0x7fff001fee1e = t170;
    *(uint8_t*)0x7fff001fee1d = t171;
    *(uint8_t*)0x7fff001fee1c = t172;
    *(uint8_t*)0x7fff001fee1b = t173;
    *(uint8_t*)0x7fff001fee1a = t174;
    *(uint8_t*)0x7fff001fee19 = t175;
    *(uint64_t*)0x7fff001fee18 = v6493;

    // 0x181550554: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0xcf;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x9;
    *(uint8_t*)0x7fff001fedf3 = 0xa5;
    *(uint8_t*)0x7fff001fedf2 = 0xb6;
    *(uint8_t*)0x7fff001fedf1 = 0x88;
    *(uint64_t*)0x7fff001fedf0 = v6546;

    // 0x181550566: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0xcc;
    *(uint64_t*)0x7fff001fed10 = v6577;

    // 0x181550592: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x87;
    *(uint8_t*)0x7fff001fed19 = 0xd5;
    *(uint64_t*)0x7fff001fed18 = v6628;

    // 0x1815505ad: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x61;
    *(uint8_t*)0x7fff001fed26 = 0x65;
    *(uint8_t*)0x7fff001fed25 = 0x21;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x92;
    *(uint8_t*)0x7fff001fed22 = 0x6;
    *(uint8_t*)0x7fff001fed21 = 0xda;
    *(uint64_t*)0x7fff001fed20 = v6657;

    // 0x1815505c2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x1;
    *(uint8_t*)0x7fff001fed2a = 0x85;
    *(uint8_t*)0x7fff001fed29 = 0x94;
    *(uint64_t*)0x7fff001fed28 = v6688;

    // 0x1815505ee: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x17;
    *(uint8_t*)0x7fff001fed31 = 0x2b;
    *(uint64_t*)0x7fff001fed30 = v6739;

    // 0x18155061a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0xfe;
    *(uint8_t*)0x7fff001fed39 = 0x9e;
    *(uint64_t*)0x7fff001fed38 = v6790;

    // 0x181550635: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0xbb;
    *(uint8_t*)0x7fff001fed45 = 0xe8;
    *(uint8_t*)0x7fff001fed44 = 0x9f;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xf3;
    *(uint8_t*)0x7fff001fed41 = 0x52;
    *(uint64_t*)0x7fff001fed40 = v6819;

    // 0x18155064a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x1;
    *(uint8_t*)0x7fff001fed4a = 0xba;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v6850;

    // 0x181550676: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x1;
    *(uint8_t*)0x7fff001fed52 = 0xae;
    *(uint8_t*)0x7fff001fed51 = 0xc6;
    *(uint64_t*)0x7fff001fed50 = v6901;

    // 0x1815506a2: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v6952;

    // 0x1815506c8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7013;

    // 0x1815506e7: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x9e;
    *(uint8_t*)0x7fff001fedee = 0x5c;
    *(uint8_t*)0x7fff001feded = 0xc0;
    *(uint8_t*)0x7fff001fedec = 0xa1;
    *(uint8_t*)0x7fff001fedeb = 0x3f;
    *(uint8_t*)0x7fff001fedea = 0x9;
    *(uint8_t*)0x7fff001fede9 = 0x62;
    *(uint64_t*)0x7fff001fede8 = v7046;

    // 0x1815506f9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0x2e;
    *(uint64_t*)0x7fff001fed60 = v7077;

    // 0x181550703: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7095;

    // 0x18155070a: or byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181550767: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t176;
    *(uint8_t*)0x7fff001fed76 = t177;
    *(uint8_t*)0x7fff001fed75 = t178;
    *(uint8_t*)0x7fff001fed74 = t179;
    *(uint8_t*)0x7fff001fed73 = t180;
    *(uint8_t*)0x7fff001fed72 = t181;
    *(uint8_t*)0x7fff001fed71 = t182;
    *(uint64_t*)0x7fff001fed70 = v7199;

    // 0x1815507bb: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7142;

    // 0x1815507c6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x8f;
    *(uint8_t*)0x7fff001fee1e = 0x39;
    *(uint8_t*)0x7fff001fee1d = 0x55;
    *(uint8_t*)0x7fff001fee1c = 0x71;
    *(uint8_t*)0x7fff001fee1b = 0xe9;
    *(uint8_t*)0x7fff001fee1a = 0xbb;
    *(uint8_t*)0x7fff001fee19 = 0x8e;
    *(uint64_t*)0x7fff001fee18 = v7331;

    // 0x1815507f0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7397;

    // 0x181550806: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7420;

    // 0x18155081b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7454;

    // 0x181550bb1: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = 0x8f;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0x55;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0xe9;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0x8e;
    *(uint64_t*)0x7fff001fee40 = v8564;

    // 0x181550bb8: mov qword ptr [r11 + 0x10], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8577;

    // 0x181550bc0: mov qword ptr [r11 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8590;

    // 0x181550bc4: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8137;

    // 0x181550bcb: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8365;

    // 0x181550bd2: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0xfd;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0xf7;
    *(uint64_t*)0x7fff001fefd8 = v8425;

    // 0x181550bd9: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0xdc;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v8455;

    // 0x181550be0: mov qword ptr [r11 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0xfd;
    *(uint8_t*)0x7fff001fefee = 0xfa;
    *(uint8_t*)0x7fff001fefed = 0xc6;
    *(uint8_t*)0x7fff001fefec = 0xe4;
    *(uint8_t*)0x7fff001fefeb = 0xe2;
    *(uint8_t*)0x7fff001fefea = 0xb8;
    *(uint8_t*)0x7fff001fefe9 = 0x48;
    *(uint64_t*)0x7fff001fefe8 = v8511;

    // 0x181550be7: mov qword ptr [r11 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x181550bf2: mov qword ptr [r11 + 0x1b8], rdx
    *(uint64_t*)0x7fff001feff8 = v8531;

    // 0x1803982d8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1803982dd;

    // 0x1803982e5: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x1803982e8;

    // 0x0: add dword ptr [rax], eax
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint32_t*)0x1 = 0x1;

    // 0x154e: add byte ptr [rax], al
    *(uint8_t*)0x1 = 0xa8;
```
