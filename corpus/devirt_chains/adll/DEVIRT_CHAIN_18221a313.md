# Devirtualized pseudocode — chain adll_18221a313

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a313` |
| seed | `0x1be0ec439e2cc53e` |
| insns_emulated | `1046` |
| expected_insns | `955` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 927 |
| raw mem_writes | 1171 |
| stmts after lifting | 2098 |
| constant-only writes before fold | 1412 |
| constant-only writes after fold  | 1412 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x4a775b0c20c51c94
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2911 - v2848)
    t2 = (v3487 - v2805)
    t3 = (v2909 - v2846)
    t4 = (v4118 - v4084)
    t5 = (v4163 + v4155)
    t6 = (v4084 + v2846)
    t7 = (v6191 - v6189)
    t8 = (v6193 - v6182)
    t9 = (v6209 + v6201)
   t10 = concat(extract<63:8>(v6201), 0x1)
   t11 = concat(extract<63:8>(v6201), 0x51)
   t12 = (v6286 + v6280)
   t13 = (v6315 - v6313)
   t14 = concat(extract<63:8>(v6294), 0x1)
   t15 = (v6444 - v6442)
   t16 = (v6532 - v6189)
   t17 = (v6534 - v6525)
   t18 = (v6552 + v6550)
   t19 = (v6562 + v6576)
   t20 = -(v6716)
   t21 = (v6576 - v6716)
   t22 = (v6716 + v6728)
   t23 = (v6742 - v6740)
   t24 = (v6758 - v6728)
   t25 = -(v6774)
   t26 = (v6869 - v6871)
   t27 = (v6873 + v6881)
   t28 = (v6945 + v6881)
   t29 = (v7094 - v7092)
   t30 = (v7092 + v7104)
   t31 = (v7116 - v7108)
   t32 = (v7140 - v7108)
   t33 = -(v7132)
   t34 = extract<63:0>(bvudiv(0x74a9065f4a775b0c20c51c94, zext<?>(v7693)))
   t35 = extract<63:0>(bvurem(0x74a9065f4a775b0c20c51c94, zext<?>(v7693)))
   t36 = extract<63:56>(v2056)
   t37 = extract<55:48>(v2056)
   t38 = extract<47:40>(v2056)
   t39 = extract<39:32>(v2056)
   t40 = extract<31:24>(v2056)
   t41 = extract<23:16>(v2056)
   t42 = extract<15:8>(v2056)
   t43 = extract<63:56>(v2055)
   t44 = extract<55:48>(v2055)
   t45 = extract<47:40>(v2055)
   t46 = extract<39:32>(v2055)
   t47 = extract<31:24>(v2055)
   t48 = extract<23:16>(v2055)
   t49 = extract<15:8>(v2055)
   t50 = extract<63:56>(v2049)
   t51 = extract<55:48>(v2049)
   t52 = extract<47:40>(v2049)
   t53 = extract<39:32>(v2049)
   t54 = extract<31:24>(v2049)
   t55 = extract<23:16>(v2049)
   t56 = extract<15:8>(v2049)
   t57 = extract<63:56>(v2053)
   t58 = extract<55:48>(v2053)
   t59 = extract<47:40>(v2053)
   t60 = extract<39:32>(v2053)
   t61 = extract<31:24>(v2053)
   t62 = extract<23:16>(v2053)
   t63 = extract<15:8>(v2053)
   t64 = extract<63:56>(v2054)
   t65 = extract<55:48>(v2054)
   t66 = extract<47:40>(v2054)
   t67 = extract<39:32>(v2054)
   t68 = extract<31:24>(v2054)
   t69 = extract<23:16>(v2054)
   t70 = extract<15:8>(v2054)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2059)
   t79 = extract<55:48>(v2059)
   t80 = extract<47:40>(v2059)
   t81 = extract<39:32>(v2059)
   t82 = extract<31:24>(v2059)
   t83 = extract<23:16>(v2059)
   t84 = extract<15:8>(v2059)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2057)
   t93 = extract<55:48>(v2057)
   t94 = extract<47:40>(v2057)
   t95 = extract<39:32>(v2057)
   t96 = extract<31:24>(v2057)
   t97 = extract<23:16>(v2057)
   t98 = extract<15:8>(v2057)
   t99 = extract<63:56>(v2048)
  t100 = extract<55:48>(v2048)
  t101 = extract<47:40>(v2048)
  t102 = extract<39:32>(v2048)
  t103 = extract<31:24>(v2048)
  t104 = extract<23:16>(v2048)
  t105 = extract<15:8>(v2048)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2820)
  t114 = extract<55:48>(v2820)
  t115 = extract<47:40>(v2820)
  t116 = extract<39:32>(v2820)
  t117 = extract<31:24>(v2820)
  t118 = extract<23:16>(v2820)
  t119 = extract<15:8>(v2820)
  t120 = extract<63:56>(v2833)
  t121 = extract<55:48>(v2833)
  t122 = extract<47:40>(v2833)
  t123 = extract<39:32>(v2833)
  t124 = extract<31:24>(v2833)
  t125 = extract<23:16>(v2833)
  t126 = extract<15:8>(v2833)
  t127 = extract<63:56>(v2848)
  t128 = extract<55:48>(v2848)
  t129 = extract<47:40>(v2848)
  t130 = extract<39:32>(v2848)
  t131 = extract<31:24>(v2848)
  t132 = extract<23:16>(v2848)
  t133 = extract<15:8>(v2848)
  t134 = extract<63:56>(v2927)
  t135 = extract<55:48>(v2927)
  t136 = extract<47:40>(v2927)
  t137 = extract<39:32>(v2927)
  t138 = extract<31:24>(v2927)
  t139 = extract<23:16>(v2927)
  t140 = extract<15:8>(v2927)
  t141 = extract<63:56>(v2940)
  t142 = extract<55:48>(v2940)
  t143 = extract<47:40>(v2940)
  t144 = extract<39:32>(v2940)
  t145 = extract<31:24>(v2940)
  t146 = extract<23:16>(v2940)
  t147 = extract<15:8>(v2940)
  t148 = extract<63:56>(v2953)
  t149 = extract<55:48>(v2953)
  t150 = extract<47:40>(v2953)
  t151 = extract<39:32>(v2953)
  t152 = extract<31:24>(v2953)
  t153 = extract<23:16>(v2953)
  t154 = extract<15:8>(v2953)
  t155 = extract<63:56>(v2966)
  t156 = extract<55:48>(v2966)
  t157 = extract<47:40>(v2966)
  t158 = extract<39:32>(v2966)
  t159 = extract<31:24>(v2966)
  t160 = extract<23:16>(v2966)
  t161 = extract<15:8>(v2966)
  t162 = extract<63:56>(v2992)
  t163 = extract<55:48>(v2992)
  t164 = extract<47:40>(v2992)
  t165 = extract<39:32>(v2992)
  t166 = extract<31:24>(v2992)
  t167 = extract<23:16>(v2992)
  t168 = extract<15:8>(v2992)
  t169 = extract<63:56>(v3005)
  t170 = extract<55:48>(v3005)
  t171 = extract<47:40>(v3005)
  t172 = extract<39:32>(v3005)
  t173 = extract<31:24>(v3005)
  t174 = extract<23:16>(v3005)
  t175 = extract<15:8>(v3005)
  t176 = extract<63:56>(v2805)
  t177 = extract<55:48>(v2805)
  t178 = extract<47:40>(v2805)
  t179 = extract<39:32>(v2805)
  t180 = extract<31:24>(v2805)
  t181 = extract<23:16>(v2805)
  t182 = extract<15:8>(v2805)
  t183 = extract<63:56>(v6294)
  t184 = extract<55:48>(v6294)
  t185 = extract<47:40>(v6294)
  t186 = extract<39:32>(v6294)
  t187 = extract<31:24>(v6294)
  t188 = extract<23:16>(v6294)
  t189 = extract<15:8>(v6294)
  t190 = extract<63:56>(v6584)
  t191 = extract<55:48>(v6584)
  t192 = extract<47:40>(v6584)
  t193 = extract<39:32>(v6584)
  t194 = extract<31:24>(v6584)
  t195 = extract<23:16>(v6584)
  t196 = extract<15:8>(v6584)
  t197 = extract<63:56>(v6850)
  t198 = extract<55:48>(v6850)
  t199 = extract<47:40>(v6850)
  t200 = extract<39:32>(v6850)
  t201 = extract<31:24>(v6850)
  t202 = extract<23:16>(v6850)
  t203 = extract<15:8>(v6850)
  t204 = extract<63:56>(v7232)
  t205 = extract<55:48>(v7232)
  t206 = extract<47:40>(v7232)
  t207 = extract<39:32>(v7232)
  t208 = extract<31:24>(v7232)
  t209 = extract<23:16>(v7232)
  t210 = extract<15:8>(v7232)
  t211 = extract<63:56>(v7719)
  t212 = extract<55:48>(v7719)
  t213 = extract<47:40>(v7719)
  t214 = extract<39:32>(v7719)
  t215 = extract<31:24>(v7719)
  t216 = extract<23:16>(v7719)
  t217 = extract<15:8>(v7719)
  t218 = extract<63:56>(v7709)
  t219 = extract<55:48>(v7709)
  t220 = extract<47:40>(v7709)
  t221 = extract<39:32>(v7709)
  t222 = extract<31:24>(v7709)
  t223 = extract<23:16>(v7709)
  t224 = extract<15:8>(v7709)
  t225 = extract<63:56>(v7675)
  t226 = extract<55:48>(v7675)
  t227 = extract<47:40>(v7675)
  t228 = extract<39:32>(v7675)
  t229 = extract<31:24>(v7675)
  t230 = extract<23:16>(v7675)
  t231 = extract<15:8>(v7675)
  t232 = (v7731 & v7850)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18226ebb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822c0f9c: mov rbp, rsp
    rbp = v2770;

    // 0x1822c0fa6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822c0fae: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x1822c0fbc: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822c0fc8: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822c0fd4: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x1822c0fd9: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822c0fe2: mov rdx, r12
    rdx = v2673;

    // 0x1822c0fec: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1822c101f: mov rax, rsi
    rax = v2909;

    // 0x1822c1022: sub rax, r9
    rax = t1;

    // 0x1822c1029: mov r8, rdi
    r8 = v2907;

    // 0x1822c102c: mov rdi, qword ptr [rdx + 0x68]
    rdi = v2050;

    // 0x1822c1037: mov rdi, qword ptr [rdx + 0xd8]
    rdi = v2059;

    // 0x1822c1045: mov rdi, qword ptr [rdx + 0x118]
    rdi = v2058;

    // 0x1822c1053: mov rdi, qword ptr [rdx + 0x130]
    rdi = v2057;

    // 0x1822c1061: mov rdi, qword ptr [rdx + 0x148]
    rdi = v2484;

    // 0x1822c106f: mov rdi, qword ptr [rdx + 0x160]
    rdi = v2048;

    // 0x1822c107d: mov rdi, qword ptr [rdx + 0x168]
    rdi = v2051;

    // 0x1822c108b: mov rdi, qword ptr [rdx + 0x188]
    rdi = v2598;

    // 0x1822c1096: mov r11, qword ptr [rdx + 0x190]
    r11 = v2652;

    // 0x1822c10ad: mov rdi, r9
    rdi = v3033;

    // 0x1822c10be: mov r10, rdi
    r10 = v3072;

    // 0x1822c10c5: or rdx, r10
    rdx = v3039;

    // 0x1822c10c8: mov r10, r9
    r10 = v3033;

    // 0x1822c10f3: or rdi, r14
    rdi = v3138;

    // 0x1822c1120: mov r10, r9
    r10 = v3033;

    // 0x1822c1132: mov r14, r10
    r14 = v3225;

    // 0x1822c1139: or rax, r14
    rax = v3192;

    // 0x1822c1165: or r9, r14
    r9 = v3289;

    // 0x1822c116f: mov rax, rsi
    rax = v2909;

    // 0x1822c1175: add rdi, r9
    rdi = v3152;

    // 0x1822c1178: sub rax, r9
    rax = v3324;

    // 0x1822c11b9: add r10, rbx
    r10 = v3394;

    // 0x1822c11ff: add rdi, r9
    rdi = v3467;

    // 0x1822c1202: mov rax, rsi
    rax = v2909;

    // 0x1822c1209: sub rax, r13
    rax = t2;

    // 0x1822c1242: mov rax, rsi
    rax = v2909;

    // 0x1822c1248: mov r10, rax
    r10 = v3565;

    // 0x1822c124e: sub r10, r9
    r10 = v3575;

    // 0x1822c1261: add rdi, r9
    rdi = v3601;

    // 0x1822c1268: add rdi, rbx
    rdi = v3609;

    // 0x1822c12a3: mov r9, rbx
    r9 = v3668;

    // 0x1822c12be: add r9, rbx
    r9 = v3695;

    // 0x1822c12fd: add r9, rdi
    r9 = v3737;

    // 0x1822c1354: sub r10, rdi
    r10 = v3856;

    // 0x1822c136e: add r9, rdi
    r9 = v3882;

    // 0x1822c1379: add r9, rbx
    r9 = v3901;

    // 0x1822c13a6: mov r13, qword ptr [rbp - 0x20]
    r13 = v3018;

    // 0x1822c13aa: mov rdi, r13
    rdi = v3968;

    // 0x1822c13b0: mov r14, rbx
    r14 = v3934;

    // 0x1822c13d2: mov rdi, rbx
    rdi = v3995;

    // 0x1822c13d5: sub rdi, r10
    rdi = v4018;

    // 0x1822c13f0: add r10, rbx
    r10 = v4034;

    // 0x1822c13f3: add r10, rdi
    r10 = v4053;

    // 0x1822c142e: sub rsi, rcx
    rsi = t3;

    // 0x1822c1435: mov r9, r8
    r9 = v2925;

    // 0x1822c1440: sub rsi, rdi
    rsi = t4;

    // 0x1822c1443: sub rsi, r10
    rsi = v4147;

    // 0x1822c1450: add rbx, rsi
    rbx = t5;

    // 0x1822c1453: mov rsi, qword ptr [r9 + rcx]
    rsi = v3479;

    // 0x1822c145e: add rdi, rcx
    rdi = t6;

    // 0x1822c1461: add rdi, r10
    rdi = v4186;

    // 0x1822c1468: add rdi, rbx
    rdi = v4194;

    // 0x1822c149e: imul rax, rcx
    rax = v4237;

    // 0x1822c14b9: mov rdi, rbx
    rdi = v4216;

    // 0x1822c14bc: xor rdi, rax
    rdi = v4287;

    // 0x1822c14c3: mov rcx, rdi
    rcx = v4298;

    // 0x1822c14ca: mov r11, rdi
    r11 = v4298;

    // 0x1822c14de: mov r10, rbx
    r10 = v4216;

    // 0x1822c14e1: xor r10, r9
    r10 = v4327;

    // 0x1822c14e8: mov rcx, r10
    rcx = v4338;

    // 0x1822c14ef: mov rsi, r10
    rsi = v4338;

    // 0x1822c1511: mov rdi, rbx
    rdi = v4216;

    // 0x1822c1514: xor rdi, rax
    rdi = v4389;

    // 0x1822c151b: mov rcx, rdi
    rcx = v4400;

    // 0x1822c1522: mov r9, rdi
    r9 = v4400;

    // 0x1822c1575: mov r11, rbx
    r11 = v4216;

    // 0x1822c157f: mov r10, rbx
    r10 = v4216;

    // 0x1822c1582: xor r10, r9
    r10 = v4514;

    // 0x1822c1589: mov rcx, r10
    rcx = v4538;

    // 0x1822c1590: mov rbx, r10
    rbx = v4538;

    // 0x1822c15da: mov r9, r11
    r9 = v4516;

    // 0x1822c15dd: xor r9, rdi
    r9 = v4633;

    // 0x1822c15e4: mov rcx, r9
    rcx = v4644;

    // 0x1822c15eb: mov r10, r9
    r10 = v4644;

    // 0x1822c162b: mov r10, r13
    r10 = v3968;

    // 0x1822c162e: xor r10, rdi
    r10 = v4737;

    // 0x1822c1635: mov rcx, r10
    rcx = v4748;

    // 0x1822c163c: mov r9, r10
    r9 = v4748;

    // 0x1822c1650: mov r14, r13
    r14 = v3968;

    // 0x1822c1653: xor r14, rbx
    r14 = v4777;

    // 0x1822c165a: mov rcx, r14
    rcx = v4788;

    // 0x1822c1661: mov rsi, r14
    rsi = v4788;

    // 0x1822c1668: shr rsi, cl
    rsi = v4803;

    // 0x1822c1693: mov r10, r13
    r10 = v3968;

    // 0x1822c1696: xor r10, r9
    r10 = v4855;

    // 0x1822c169d: mov rcx, r10
    rcx = v4866;

    // 0x1822c16a4: mov rbx, r10
    rbx = v4866;

    // 0x1822c16c5: mov r10, rcx
    r10 = v4915;

    // 0x1822c16f5: sub r9, rax
    r9 = v4981;

    // 0x1822c1713: mov r10, r13
    r10 = v3968;

    // 0x1822c1716: xor r10, rdi
    r10 = v5015;

    // 0x1822c171d: mov rcx, r10
    rcx = v5026;

    // 0x1822c1724: mov r14, r10
    r14 = v5026;

    // 0x1822c1751: mov r11, rcx
    r11 = v5107;

    // 0x1822c175e: mov r10, r13
    r10 = v3968;

    // 0x1822c1761: xor r10, rdi
    r10 = v5111;

    // 0x1822c1768: mov rcx, r10
    rcx = v5122;

    // 0x1822c176f: mov rbx, r10
    rbx = v5122;

    // 0x1822c1791: add r9, rax
    r9 = v4944;

    // 0x1822c1794: sub rbx, r9
    rbx = v5182;

    // 0x1822c17a8: add rsi, r9
    rsi = v5189;

    // 0x1822c17b5: mov rax, r13
    rax = v3968;

    // 0x1822c17b8: xor rax, rdi
    rax = v5227;

    // 0x1822c17bf: mov rcx, rax
    rcx = v5238;

    // 0x1822c17c6: mov rdx, rax
    rdx = v5238;

    // 0x1822c17dd: mov r10, r13
    r10 = v3968;

    // 0x1822c17e0: mov r15, r13
    r15 = v3968;

    // 0x1822c17e3: xor r10, r9
    r10 = v5274;

    // 0x1822c17ea: mov rcx, r10
    rcx = v5287;

    // 0x1822c17f1: mov rax, r10
    rax = v5287;

    // 0x1822c1813: mov r9, r13
    r9 = v3968;

    // 0x1822c1816: xor r9, rdi
    r9 = v5338;

    // 0x1822c181d: mov rcx, r9
    rcx = v5349;

    // 0x1822c1824: mov r10, r9
    r10 = v5349;

    // 0x1822c1855: mov r8, qword ptr [rbp - 0x10]
    r8 = v2925;

    // 0x1822c1866: sub rdi, rsi
    rdi = v5425;

    // 0x1822c188b: mov r9, r13
    r9 = v3968;

    // 0x1822c188e: xor r9, r8
    r9 = v5468;

    // 0x1822c1895: mov rcx, r9
    rcx = v5479;

    // 0x1822c189c: mov r10, r9
    r10 = v5479;

    // 0x1822c18c4: mov r11, r8
    r11 = v5543;

    // 0x1822c18d1: mov r9, r13
    r9 = v3968;

    // 0x1822c18d4: xor r9, r8
    r9 = v5547;

    // 0x1822c18db: mov rcx, r9
    rcx = v5558;

    // 0x1822c18e2: mov r10, r9
    r10 = v5558;

    // 0x1822c1907: mov rax, r10
    rax = v5618;

    // 0x1822c190a: sub rax, rsi
    rax = v5636;

    // 0x1822c190d: sub rax, rdi
    rax = v5638;

    // 0x1822c191a: mov r10, r13
    r10 = v3968;

    // 0x1822c191d: xor r10, r9
    r10 = v5654;

    // 0x1822c1924: mov rcx, r10
    rcx = v5665;

    // 0x1822c192b: mov rdx, r10
    rdx = v5665;

    // 0x1822c1953: mov r10, r13
    r10 = v3968;

    // 0x1822c1956: xor r10, r9
    r10 = v5715;

    // 0x1822c195d: mov rcx, r10
    rcx = v5726;

    // 0x1822c1964: mov rax, r10
    rax = v5726;

    // 0x1822c198f: mov r10, r13
    r10 = v3968;

    // 0x1822c1992: xor r10, rdx
    r10 = v5782;

    // 0x1822c1999: mov rcx, r10
    rcx = v5793;

    // 0x1822c19a0: mov rbx, r10
    rbx = v5793;

    // 0x1822c19c8: mov r14, qword ptr [rbp - 0x28]
    r14 = v3845;

    // 0x1822c19d3: add r13, rsi
    r13 = v5219;

    // 0x1822c19e0: sub rdx, r13
    rdx = v5874;

    // 0x1822c19ff: mov r11, r15
    r11 = v5278;

    // 0x1822c1a02: xor r11, r9
    r11 = v5910;

    // 0x1822c1a09: mov rcx, r11
    rcx = v5921;

    // 0x1822c1a10: mov r10, r11
    r10 = v5921;

    // 0x1822c1a17: shr r10, cl
    r10 = v5936;

    // 0x1822c1a3b: mov r14, r9
    r14 = v5992;

    // 0x1822c1a48: mov r9, r15
    r9 = v5278;

    // 0x1822c1a4b: xor r9, r10
    r9 = v5996;

    // 0x1822c1a52: mov rcx, r9
    rcx = v6007;

    // 0x1822c1a59: mov r11, r9
    r11 = v6007;

    // 0x1822c1a77: mov rax, r11
    rax = v6056;

    // 0x1822c1a7a: sub rax, rsi
    rax = v6074;

    // 0x1822c1a7d: sub rax, rdi
    rax = v6076;

    // 0x1822c1a80: sub rax, r8
    rax = v6084;

    // 0x1822c1a83: sub rax, rdx
    rax = v6092;

    // 0x1822c1a93: add r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1822c1a97: add r13, rdx
    r13 = v6118;

    // 0x1822c1aab: add rax, rcx
    rax = v6136;

    // 0x1822c1aae: mov rdi, rax
    rdi = v6148;

    // 0x1822c1ac6: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2979;

    // 0x1822c1acd: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1822c1ad1: sub rax, r11
    rax = t7;

    // 0x1822c1ad4: sub rax, rdx
    rax = t8;

    // 0x1822c1ae1: add rcx, rax
    rcx = t9;

    // 0x1822c1ae7: mov rsi, rdx
    rsi = v6219;

    // 0x1822c1aee: mov al, byte ptr [rbp - 2]
    rax = t10;

    // 0x1822c1af4: or al, bl
    rax = t11;

    // 0x1822c1afc: or rax, r14
    rax = v6253;

    // 0x1822c1aff: mov r15, r14
    r15 = v6038;

    // 0x1822c1b06: imul rcx, rax
    rcx = v6211;

    // 0x1822c1b17: add rdx, rcx
    rdx = t12;

    // 0x1822c1b22: mov r10, qword ptr [rbp - 0x38]
    r10 = v2807;

    // 0x1822c1b26: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2833;

    // 0x1822c1b2d: sub rbx, r10
    rbx = t13;

    // 0x1822c1b37: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5089;

    // 0x1822c1b4c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4268;

    // 0x1822c1b5b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x1822c1b6d: setne dl
    rdx = t14;

    // 0x1822c1b76: or dl, r14b
    rdx = t14;

    // 0x1822c1b84: mov r8, qword ptr [rbp - 0x68]
    r8 = v5589;

    // 0x1822c1b8b: mov rsi, rbx
    rsi = v6317;

    // 0x1822c1b92: mov rdx, r10
    rdx = v6313;

    // 0x1822c1b95: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2940;

    // 0x1822c1b9c: sub r10, rdx
    r10 = t15;

    // 0x1822c1b9f: add rdx, rcx
    rdx = v6442;

    // 0x1822c1ba2: sub r10, rcx
    r10 = v6446;

    // 0x1822c1ba5: sub rsi, rcx
    rsi = v6436;

    // 0x1822c1ba8: mov rcx, rsi
    rcx = v6470;

    // 0x1822c1bb0: add rdx, r10
    rdx = v6454;

    // 0x1822c1bb3: sub rcx, r10
    rcx = v6478;

    // 0x1822c1bba: add rcx, rdx
    rcx = v6484;

    // 0x1822c1bce: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2848;

    // 0x1822c1bd2: sub rdx, r11
    rdx = t16;

    // 0x1822c1bd5: sub rdx, rcx
    rdx = t17;

    // 0x1822c1bd8: mov rsi, rdx
    rsi = v6542;

    // 0x1822c1be5: add rdx, rsi
    rdx = t18;

    // 0x1822c1be8: imul rdx, rax
    rdx = v6554;

    // 0x1822c1bfc: add rdx, rbx
    rdx = t19;

    // 0x1822c1c03: mov rax, qword ptr [rbp - 0xa8]
    rax = v4602;

    // 0x1822c1c1b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4926;

    // 0x1822c1c2d: add rdi, rdx
    rdi = v6620;

    // 0x1822c1c30: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4963;

    // 0x1822c1c3f: sub rdx, rdi
    rdx = v6616;

    // 0x1822c1c4c: add rdi, rdx
    rdi = v6655;

    // 0x1822c1c4f: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5153;

    // 0x1822c1c5e: or r14, rcx
    r14 = v6630;

    // 0x1822c1c61: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4499;

    // 0x1822c1c65: or rdi, r14
    rdi = v6689;

    // 0x1822c1c6f: mov rax, qword ptr [rbp - 0x138]
    rax = v2927;

    // 0x1822c1c76: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4216;

    // 0x1822c1c7d: sub rcx, rax
    rcx = t20;

    // 0x1822c1c80: imul rcx, rdi
    rcx = v6720;

    // 0x1822c1c84: sub rbx, rax
    rbx = t21;

    // 0x1822c1c87: lea r10, [rax + rcx]
    r10 = t22;

    // 0x1822c1c8b: mov rax, qword ptr [rbp - 0x140]
    rax = v2953;

    // 0x1822c1c92: sub rax, r10
    rax = t23;

    // 0x1822c1c95: mov r9, qword ptr [rbp - 0x90]
    r9 = v5435;

    // 0x1822c1ca0: sub rbx, rax
    rbx = v6732;

    // 0x1822c1ca3: sub rbx, rcx
    rbx = t24;

    // 0x1822c1ca6: lea r15, [rcx + rax]
    r15 = v6728;

    // 0x1822c1caa: add rax, r10
    rax = v6740;

    // 0x1822c1cad: neg r15
    r15 = t25;

    // 0x1822c1cb0: mov r10, r15
    r10 = v6784;

    // 0x1822c1cb7: sub rbx, r10
    rbx = v6766;

    // 0x1822c1cba: sub r15, r10
    r15 = v6784;

    // 0x1822c1cbd: add rax, r10
    rax = v6776;

    // 0x1822c1cc0: mov r11, qword ptr [rbp - 0x10]
    r11 = v5884;

    // 0x1822c1cc8: sub r15, rbx
    r15 = v6806;

    // 0x1822c1ccb: add rax, rbx
    rax = v6814;

    // 0x1822c1cce: mov r12, qword ptr [rbp - 0x70]
    r12 = v6038;

    // 0x1822c1cd6: add rax, r15
    rax = v6836;

    // 0x1822c1cdd: mov r15, qword ptr [rbp - 0x148]
    r15 = v2992;

    // 0x1822c1ce4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3631;

    // 0x1822c1ceb: sub r15, rcx
    r15 = t26;

    // 0x1822c1cf8: lea rbx, [r15 + r10]
    rbx = t27;

    // 0x1822c1d00: mov rax, qword ptr [rbp - 0x128]
    rax = v3668;

    // 0x1822c1d07: sub rax, rbx
    rax = v6889;

    // 0x1822c1d0e: add rax, rbx
    rax = v6885;

    // 0x1822c1d11: lea rbx, [rax + rcx]
    rbx = v6871;

    // 0x1822c1d15: mov rsi, rcx
    rsi = v6871;

    // 0x1822c1d18: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6347;

    // 0x1822c1d26: sub r15, rax
    r15 = v6873;

    // 0x1822c1d29: sub r15, rcx
    r15 = v6937;

    // 0x1822c1d2c: add r15, r10
    r15 = t28;

    // 0x1822c1d2f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6219;

    // 0x1822c1d33: sub rdi, rax
    rdi = v6961;

    // 0x1822c1d39: mov r10, r15
    r10 = v6953;

    // 0x1822c1d3c: mov rsi, r8
    rsi = v6427;

    // 0x1822c1d43: sub rdi, rcx
    rdi = v6971;

    // 0x1822c1d46: sub rdi, r10
    rdi = v6987;

    // 0x1822c1d56: add rax, qword ptr [rbp - 0x130]
    rax = v3695;

    // 0x1822c1d5d: add rax, rcx
    rax = v7013;

    // 0x1822c1d60: sub r15, r10
    r15 = v6953;

    // 0x1822c1d63: add rax, r10
    rax = v7021;

    // 0x1822c1d6a: sub r15, rbx
    r15 = v7029;

    // 0x1822c1d6d: add rax, rbx
    rax = v7037;

    // 0x1822c1d70: mov rbx, r12
    rbx = v6844;

    // 0x1822c1d77: add rax, r15
    rax = v7057;

    // 0x1822c1d7a: mov r12, r13
    r12 = v6360;

    // 0x1822c1d84: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3005;

    // 0x1822c1d8b: mov rax, qword ptr [rbp - 0xe8]
    rax = v4173;

    // 0x1822c1d92: sub rax, rdi
    rax = t29;

    // 0x1822c1d95: imul rax, qword ptr [rbp - 0x48]
    rax = v7096;

    // 0x1822c1d9a: add rdi, rax
    rdi = t30;

    // 0x1822c1d9d: mov r8, qword ptr [rbp - 0x160]
    r8 = v2820;

    // 0x1822c1da4: sub r8, rdi
    r8 = t31;

    // 0x1822c1da7: mov r15, r9
    r15 = v6752;

    // 0x1822c1dae: add rax, r8
    rax = v7104;

    // 0x1822c1db1: mov r10, qword ptr [rbp - 0x158]
    r10 = v2966;

    // 0x1822c1db8: sub r10, rdi
    r10 = t32;

    // 0x1822c1dbb: sub r10, r8
    r10 = v7142;

    // 0x1822c1dbe: add r8, rdi
    r8 = v7108;

    // 0x1822c1dc1: neg rax
    rax = t33;

    // 0x1822c1dc4: mov rdi, rax
    rdi = v7166;

    // 0x1822c1dcb: mov rcx, rsi
    rcx = v6981;

    // 0x1822c1dce: sub r10, rdi
    r10 = v7150;

    // 0x1822c1dd1: sub rax, rdi
    rax = v7166;

    // 0x1822c1dd4: add r8, rdi
    r8 = v7158;

    // 0x1822c1ddb: sub rax, r10
    rax = v7190;

    // 0x1822c1dde: add r8, r10
    r8 = v7198;

    // 0x1822c1de5: mov r13, rbx
    r13 = v7065;

    // 0x1822c1de8: add r8, rax
    r8 = v7218;

    // 0x1822c1e12: mov r10, qword ptr [rbp - 0x58]
    r10 = v4926;

    // 0x1822c1e1a: mov rax, qword ptr [rbp - 0x110]
    rax = v3995;

    // 0x1822c1e25: sub r8, r10
    r8 = v7260;

    // 0x1822c1e39: mov r14, qword ptr [rbp - 0x38]
    r14 = v6667;

    // 0x1822c1e3d: sub rdx, r14
    rdx = v6647;

    // 0x1822c1e4a: add rsi, rdx
    rsi = v7314;

    // 0x1822c1e4d: mov r8, r9
    r8 = v6752;

    // 0x1822c1e54: or r8, r11
    r8 = v6822;

    // 0x1822c1e57: or r8, rcx
    r8 = v7180;

    // 0x1822c1e5a: or r8, r13
    r8 = v7230;

    // 0x1822c1e5d: sub rax, r10
    rax = v7276;

    // 0x1822c1e60: sub rax, rbx
    rax = v7351;

    // 0x1822c1e67: add r10, qword ptr [rbp - 0x118]
    r10 = v4034;

    // 0x1822c1e6e: add r10, rbx
    r10 = v7371;

    // 0x1822c1e71: add r10, rax
    r10 = v7379;

    // 0x1822c1e7c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4440;

    // 0x1822c1e83: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5618;

    // 0x1822c1e9e: mov r9, qword ptr [rbp - 0x28]
    r9 = v6056;

    // 0x1822c1ea5: sub r9, r8
    r9 = v7434;

    // 0x1822c1eb9: add rax, r8
    rax = v7460;

    // 0x1822c1ecd: add r8, r10
    r8 = v7478;

    // 0x1822c1ed8: sub rdx, rsi
    rdx = v7306;

    // 0x1822c1ee5: add r8, rdx
    r8 = v7517;

    // 0x1822c1eec: sub rdx, r8
    rdx = v7509;

    // 0x1822c1ef9: add r9, rdx
    r9 = v7539;

    // 0x1822c1f00: sub rdx, r9
    rdx = v7531;

    // 0x1822c1f0d: add r10, rdx
    r10 = v7561;

    // 0x1822c1f14: add rdi, qword ptr [rbp - 0x108]
    rdi = v3031;

    // 0x1822c1f1b: add rdi, qword ptr [rbp - 0x40]
    rdi = v7575;

    // 0x1822c1f1f: add rdi, r14
    rdi = v7583;

    // 0x1822c1f22: add rdi, rsi
    rdi = v7591;

    // 0x1822c1f25: add rdi, r8
    rdi = v7599;

    // 0x1822c1f28: add rdi, r9
    rdi = v7607;

    // 0x1822c1f2b: add rdi, r10
    rdi = v7615;

    // 0x1822c1f46: pop rbp
    rbp = v2057;

    // 0x1822230d8: mov rsp, r12
    rsp = v7079;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6294;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6504;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6584;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6850;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7071;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7232;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7387;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7729;

    // 0x18005c632: mov rsi, rdx
    rsi = v7683;

    // 0x18005c639: mov rax, rsi
    rax = v7795;

    // 0x18005c640: mov rcx, rsi
    rcx = v7795;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7850;

    // 0x18005c697: mov rax, r11
    rax = v7880;

    // 0x18005c69d: div r8
    rax = t34;
    rdx = t35;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t36;
    *(uint8_t*)0x7fff001fee4e = t37;
    *(uint8_t*)0x7fff001fee4d = t38;
    *(uint8_t*)0x7fff001fee4c = t39;
    *(uint8_t*)0x7fff001fee4b = t40;
    *(uint8_t*)0x7fff001fee4a = t41;
    *(uint8_t*)0x7fff001fee49 = t42;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t43;
    *(uint8_t*)0x7fff001fee6e = t44;
    *(uint8_t*)0x7fff001fee6d = t45;
    *(uint8_t*)0x7fff001fee6c = t46;
    *(uint8_t*)0x7fff001fee6b = t47;
    *(uint8_t*)0x7fff001fee6a = t48;
    *(uint8_t*)0x7fff001fee69 = t49;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t50;
    *(uint8_t*)0x7fff001fee76 = t51;
    *(uint8_t*)0x7fff001fee75 = t52;
    *(uint8_t*)0x7fff001fee74 = t53;
    *(uint8_t*)0x7fff001fee73 = t54;
    *(uint8_t*)0x7fff001fee72 = t55;
    *(uint8_t*)0x7fff001fee71 = t56;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t57;
    *(uint8_t*)0x7fff001fee7e = t58;
    *(uint8_t*)0x7fff001fee7d = t59;
    *(uint8_t*)0x7fff001fee7c = t60;
    *(uint8_t*)0x7fff001fee7b = t61;
    *(uint8_t*)0x7fff001fee7a = t62;
    *(uint8_t*)0x7fff001fee79 = t63;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t64;
    *(uint8_t*)0x7fff001fee96 = t65;
    *(uint8_t*)0x7fff001fee95 = t66;
    *(uint8_t*)0x7fff001fee94 = t67;
    *(uint8_t*)0x7fff001fee93 = t68;
    *(uint8_t*)0x7fff001fee92 = t69;
    *(uint8_t*)0x7fff001fee91 = t70;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t71;
    *(uint8_t*)0x7fff001feeae = t72;
    *(uint8_t*)0x7fff001feead = t73;
    *(uint8_t*)0x7fff001feeac = t74;
    *(uint8_t*)0x7fff001feeab = t75;
    *(uint8_t*)0x7fff001feeaa = t76;
    *(uint8_t*)0x7fff001feea9 = t77;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t78;
    *(uint8_t*)0x7fff001fef1e = t79;
    *(uint8_t*)0x7fff001fef1d = t80;
    *(uint8_t*)0x7fff001fef1c = t81;
    *(uint8_t*)0x7fff001fef1b = t82;
    *(uint8_t*)0x7fff001fef1a = t83;
    *(uint8_t*)0x7fff001fef19 = t84;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t85;
    *(uint8_t*)0x7fff001fef5e = t86;
    *(uint8_t*)0x7fff001fef5d = t87;
    *(uint8_t*)0x7fff001fef5c = t88;
    *(uint8_t*)0x7fff001fef5b = t89;
    *(uint8_t*)0x7fff001fef5a = t90;
    *(uint8_t*)0x7fff001fef59 = t91;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t92;
    *(uint8_t*)0x7fff001fef76 = t93;
    *(uint8_t*)0x7fff001fef75 = t94;
    *(uint8_t*)0x7fff001fef74 = t95;
    *(uint8_t*)0x7fff001fef73 = t96;
    *(uint8_t*)0x7fff001fef72 = t97;
    *(uint8_t*)0x7fff001fef71 = t98;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t99;
    *(uint8_t*)0x7fff001fefa6 = t100;
    *(uint8_t*)0x7fff001fefa5 = t101;
    *(uint8_t*)0x7fff001fefa4 = t102;
    *(uint8_t*)0x7fff001fefa3 = t103;
    *(uint8_t*)0x7fff001fefa2 = t104;
    *(uint8_t*)0x7fff001fefa1 = t105;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t106;
    *(uint8_t*)0x7fff001fefae = t107;
    *(uint8_t*)0x7fff001fefad = t108;
    *(uint8_t*)0x7fff001fefac = t109;
    *(uint8_t*)0x7fff001fefab = t110;
    *(uint8_t*)0x7fff001fefaa = t111;
    *(uint8_t*)0x7fff001fefa9 = t112;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t36;
    *(uint8_t*)0x7fff001fee26 = t37;
    *(uint8_t*)0x7fff001fee25 = t38;
    *(uint8_t*)0x7fff001fee24 = t39;
    *(uint8_t*)0x7fff001fee23 = t40;
    *(uint8_t*)0x7fff001fee22 = t41;
    *(uint8_t*)0x7fff001fee21 = t42;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221a32a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18226ebc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18226ebda: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822c0f9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t92;
    *(uint8_t*)0x7fff001fee36 = t93;
    *(uint8_t*)0x7fff001fee35 = t94;
    *(uint8_t*)0x7fff001fee34 = t95;
    *(uint8_t*)0x7fff001fee33 = t96;
    *(uint8_t*)0x7fff001fee32 = t97;
    *(uint8_t*)0x7fff001fee31 = t98;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822c0faa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xd6;
    *(uint8_t*)0x7fff001fedd6 = 0xb;
    *(uint8_t*)0x7fff001fedd5 = 0x37;
    *(uint8_t*)0x7fff001fedd4 = 0x8;
    *(uint8_t*)0x7fff001fedd3 = 0x74;
    *(uint8_t*)0x7fff001fedd2 = 0x55;
    *(uint8_t*)0x7fff001fedd1 = 0x60;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1822c0fb8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1822c0fc1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t113;
    *(uint8_t*)0x7fff001fecd6 = t114;
    *(uint8_t*)0x7fff001fecd5 = t115;
    *(uint8_t*)0x7fff001fecd4 = t116;
    *(uint8_t*)0x7fff001fecd3 = t117;
    *(uint8_t*)0x7fff001fecd2 = t118;
    *(uint8_t*)0x7fff001fecd1 = t119;
    *(uint64_t*)0x7fff001fecd0 = v2820;

    // 0x1822c0fcd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t120;
    *(uint8_t*)0x7fff001fed46 = t121;
    *(uint8_t*)0x7fff001fed45 = t122;
    *(uint8_t*)0x7fff001fed44 = t123;
    *(uint8_t*)0x7fff001fed43 = t124;
    *(uint8_t*)0x7fff001fed42 = t125;
    *(uint8_t*)0x7fff001fed41 = t126;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x1822c0fde: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t127;
    *(uint8_t*)0x7fff001fedf6 = t128;
    *(uint8_t*)0x7fff001fedf5 = t129;
    *(uint8_t*)0x7fff001fedf4 = t130;
    *(uint8_t*)0x7fff001fedf3 = t131;
    *(uint8_t*)0x7fff001fedf2 = t132;
    *(uint8_t*)0x7fff001fedf1 = t133;
    *(uint64_t*)0x7fff001fedf0 = v2848;

    // 0x1822c0fe5: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1822c0ffe: cmp r12, rax
    *(bytes<0>*)<sym> = 0x92624580df688507;

    // 0x1822c1011: cmp r12, rax
    *(bytes<0>*)<sym> = 0x92624580df688508;

    // 0x1822c1030: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t134;
    *(uint8_t*)0x7fff001fecfe = t135;
    *(uint8_t*)0x7fff001fecfd = t136;
    *(uint8_t*)0x7fff001fecfc = t137;
    *(uint8_t*)0x7fff001fecfb = t138;
    *(uint8_t*)0x7fff001fecfa = t139;
    *(uint8_t*)0x7fff001fecf9 = t140;
    *(uint64_t*)0x7fff001fecf8 = v2927;

    // 0x1822c103e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t141;
    *(uint8_t*)0x7fff001fed3e = t142;
    *(uint8_t*)0x7fff001fed3d = t143;
    *(uint8_t*)0x7fff001fed3c = t144;
    *(uint8_t*)0x7fff001fed3b = t145;
    *(uint8_t*)0x7fff001fed3a = t146;
    *(uint8_t*)0x7fff001fed39 = t147;
    *(uint64_t*)0x7fff001fed38 = v2940;

    // 0x1822c104c: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t148;
    *(uint8_t*)0x7fff001fecf6 = t149;
    *(uint8_t*)0x7fff001fecf5 = t150;
    *(uint8_t*)0x7fff001fecf4 = t151;
    *(uint8_t*)0x7fff001fecf3 = t152;
    *(uint8_t*)0x7fff001fecf2 = t153;
    *(uint8_t*)0x7fff001fecf1 = t154;
    *(uint64_t*)0x7fff001fecf0 = v2953;

    // 0x1822c105a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t155;
    *(uint8_t*)0x7fff001fecde = t156;
    *(uint8_t*)0x7fff001fecdd = t157;
    *(uint8_t*)0x7fff001fecdc = t158;
    *(uint8_t*)0x7fff001fecdb = t159;
    *(uint8_t*)0x7fff001fecda = t160;
    *(uint8_t*)0x7fff001fecd9 = t161;
    *(uint64_t*)0x7fff001fecd8 = v2966;

    // 0x1822c1068: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2979;

    // 0x1822c1076: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t162;
    *(uint8_t*)0x7fff001fecee = t163;
    *(uint8_t*)0x7fff001feced = t164;
    *(uint8_t*)0x7fff001fecec = t165;
    *(uint8_t*)0x7fff001feceb = t166;
    *(uint8_t*)0x7fff001fecea = t167;
    *(uint8_t*)0x7fff001fece9 = t168;
    *(uint64_t*)0x7fff001fece8 = v2992;

    // 0x1822c1084: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t169;
    *(uint8_t*)0x7fff001fece6 = t170;
    *(uint8_t*)0x7fff001fece5 = t171;
    *(uint8_t*)0x7fff001fece4 = t172;
    *(uint8_t*)0x7fff001fece3 = t173;
    *(uint8_t*)0x7fff001fece2 = t174;
    *(uint8_t*)0x7fff001fece1 = t175;
    *(uint64_t*)0x7fff001fece0 = v3005;

    // 0x1822c1092: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3018;

    // 0x1822c10b6: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c10d2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c1100: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xddaae84f1c0b5a3b;

    // 0x1822c1103: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1822c1114: cmp r12, r10
    *(bytes<0>*)<sym> = 0xddaae84f1c0b5a3c;

    // 0x1822c1129: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c1143: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822c11c0: mov qword ptr [rax + rdi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3406;

    // 0x1822c1205: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t176;
    *(uint8_t*)0x7fff001fee06 = t177;
    *(uint8_t*)0x7fff001fee05 = t178;
    *(uint8_t*)0x7fff001fee04 = t179;
    *(uint8_t*)0x7fff001fee03 = t180;
    *(uint8_t*)0x7fff001fee02 = t181;
    *(uint8_t*)0x7fff001fee01 = t182;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1822c1210: mov qword ptr [rax + r13], rdi
    *(uint8_t*)0x7 = 0x9;
    *(uint8_t*)0x6 = 0x77;
    *(uint8_t*)0x5 = 0x96;
    *(uint8_t*)0x4 = 0xfa;
    *(uint8_t*)0x3 = 0x4e;
    *(uint8_t*)0x2 = 0x14;
    *(uint8_t*)0x1 = 0x1d;
    *(uint64_t*)0x0 = v3479;

    // 0x1822c1278: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0x53;
    *(uint8_t*)0x7fff001fed15 = 0x15;
    *(uint8_t*)0x7fff001fed14 = 0xda;
    *(uint8_t*)0x7fff001fed13 = 0xc1;
    *(uint8_t*)0x7fff001fed12 = 0xa4;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v3631;

    // 0x1822c129c: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x5a;
    *(uint8_t*)0x7fff001fed0e = 0x41;
    *(uint8_t*)0x7fff001fed0d = 0xf9;
    *(uint8_t*)0x7fff001fed0c = 0x87;
    *(uint8_t*)0x7fff001fed0b = 0x3;
    *(uint8_t*)0x7fff001fed0a = 0x63;
    *(uint8_t*)0x7fff001fed09 = 0x1b;
    *(uint64_t*)0x7fff001fed08 = v3668;

    // 0x1822c12b7: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xd6;
    *(uint8_t*)0x7fff001fed02 = 0x69;
    *(uint8_t*)0x7fff001fed01 = 0x6c;
    *(uint64_t*)0x7fff001fed00 = v3695;

    // 0x1822c12cb: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x1821d3877 = 0x0;
    *(uint8_t*)0x1821d3876 = 0x0;
    *(uint8_t*)0x1821d3875 = 0x0;
    *(uint8_t*)0x1821d3874 = 0x0;
    *(uint8_t*)0x1821d3873 = 0xd6;
    *(uint8_t*)0x1821d3872 = 0x69;
    *(uint8_t*)0x1821d3871 = 0x6c;
    *(uint64_t*)0x1821d3870 = v3714;

    // 0x1822c132b: cmp r12, r10
    *(bytes<0>*)<sym> = 0x78b2101d57f2a351;

    // 0x1822c132e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1822c133e: cmp r12, r10
    *(bytes<0>*)<sym> = 0x78b2101d57f2a352;

    // 0x1822c1367: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xbd;
    *(uint64_t*)0x7fff001fed28 = v3031;

    // 0x1822c1375: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3845;

    // 0x1822c13b3: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x93;
    *(uint8_t*)0x7fff001fed36 = 0xd8;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xfe;
    *(uint8_t*)0x7fff001fed33 = 0x66;
    *(uint8_t*)0x7fff001fed32 = 0x31;
    *(uint8_t*)0x7fff001fed31 = 0x79;
    *(uint64_t*)0x7fff001fed30 = v3934;

    // 0x1822c13c7: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0x9d;
    *(uint8_t*)0x7fff001fed21 = 0x7c;
    *(uint64_t*)0x7fff001fed20 = v3995;

    // 0x1822c13e9: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0x83;
    *(uint64_t*)0x7fff001fed18 = v4034;

    // 0x1822c1400: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x1821d387f = 0x0;
    *(uint8_t*)0x1821d387e = 0x0;
    *(uint8_t*)0x1821d387d = 0x0;
    *(uint8_t*)0x1821d387c = 0x0;
    *(uint8_t*)0x1821d387b = 0xe4;
    *(uint8_t*)0x1821d387a = 0x62;
    *(uint8_t*)0x1821d3879 = 0x83;
    *(uint64_t*)0x1821d3878 = v4061;

    // 0x1822c1431: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x1822c1457: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x9;
    *(uint8_t*)0x7fff001fed4e = 0x77;
    *(uint8_t*)0x7fff001fed4d = 0x96;
    *(uint8_t*)0x7fff001fed4c = 0xfa;
    *(uint8_t*)0x7fff001fed4b = 0x4e;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x1d;
    *(uint64_t*)0x7fff001fed48 = v4173;

    // 0x1822c14a8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x5a;
    *(uint8_t*)0x7fff001fed86 = 0xd7;
    *(uint8_t*)0x7fff001fed85 = 0xce;
    *(uint8_t*)0x7fff001fed84 = 0xaa;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0x9a;
    *(uint8_t*)0x7fff001fed81 = 0x19;
    *(uint64_t*)0x7fff001fed80 = v4268;

    // 0x1822c1536: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x99;
    *(uint8_t*)0x7fff001fed5e = 0xb0;
    *(uint8_t*)0x7fff001fed5d = 0x53;
    *(uint8_t*)0x7fff001fed5c = 0x76;
    *(uint8_t*)0x7fff001fed5b = 0xee;
    *(uint8_t*)0x7fff001fed5a = 0x8c;
    *(uint8_t*)0x7fff001fed59 = 0x4a;
    *(uint64_t*)0x7fff001fed58 = v4440;

    // 0x1822c155c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xea749b1693dd5697;

    // 0x1822c1563: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4499;

    // 0x1822c1578: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4216;

    // 0x1822c15b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9d4d18bbc1c5bdc8;

    // 0x1822c15b8: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4602;

    // 0x1822c15cc: mov dword ptr [rbp - 0x50], r8d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1822c160d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe9dc333527adefb7;

    // 0x1822c1614: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4715;

    // 0x1822c161e: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1822c16cd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4926;

    // 0x1822c16db: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x1822c16e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4963;

    // 0x1822c16ff: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x8b;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x97;
    *(uint8_t*)0x7fff001fedac = 0xfe;
    *(uint8_t*)0x7fff001fedab = 0xd9;
    *(uint8_t*)0x7fff001fedaa = 0x6e;
    *(uint8_t*)0x7fff001feda9 = 0x6b;
    *(uint64_t*)0x7fff001feda8 = v4995;

    // 0x1822c174a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xf6;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0x91;
    *(uint8_t*)0x7fff001fedb4 = 0x96;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x62;
    *(uint8_t*)0x7fff001fedb1 = 0x52;
    *(uint64_t*)0x7fff001fedb0 = v5089;

    // 0x1822c1780: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5153;

    // 0x1822c186d: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5435;

    // 0x1822c18bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6e96d35f193c5dc0;

    // 0x1822c18f2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5589;

    // 0x1822c1900: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0xb4;
    *(uint8_t*)0x7fff001fed95 = 0x2;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x17;
    *(uint8_t*)0x7fff001fed92 = 0xbd;
    *(uint8_t*)0x7fff001fed91 = 0x1b;
    *(uint64_t*)0x7fff001fed90 = v5618;

    // 0x1822c19e7: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5884;

    // 0x1822c1a34: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3be3ace975fb35dd;

    // 0x1822c1a73: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xb1;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0xa7;
    *(uint8_t*)0x7fff001fee0c = 0x8e;
    *(uint8_t*)0x7fff001fee0b = 0x4e;
    *(uint8_t*)0x7fff001fee0a = 0x60;
    *(uint8_t*)0x7fff001fee09 = 0x5b;
    *(uint64_t*)0x7fff001fee08 = v6056;

    // 0x1822c1ab1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x98;
    *(uint8_t*)0x7fff001fee16 = 0x8b;
    *(uint8_t*)0x7fff001fee15 = 0xc6;
    *(uint8_t*)0x7fff001fee14 = 0x30;
    *(uint8_t*)0x7fff001fee13 = 0x96;
    *(uint8_t*)0x7fff001fee12 = 0x86;
    *(uint8_t*)0x7fff001fee11 = 0xe7;
    *(uint64_t*)0x7fff001fee10 = v6148;

    // 0x1822c1abf: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x36;
    *(uint8_t*)0x7fff001fedbe = 0x7e;
    *(uint8_t*)0x7fff001fedbd = 0xeb;
    *(uint8_t*)0x7fff001fedbc = 0x22;
    *(uint8_t*)0x7fff001fedbb = 0xfb;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0x1a;
    *(uint64_t*)0x7fff001fedb8 = v2874;

    // 0x1822c1aea: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xc5;
    *(uint8_t*)0x7fff001fee06 = 0x40;
    *(uint8_t*)0x7fff001fee05 = 0xc4;
    *(uint8_t*)0x7fff001fee04 = 0xd1;
    *(uint8_t*)0x7fff001fee03 = 0xaf;
    *(uint8_t*)0x7fff001fee02 = 0x66;
    *(uint8_t*)0x7fff001fee01 = 0xdd;
    *(uint64_t*)0x7fff001fee00 = v6219;

    // 0x1822c1b02: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6038;

    // 0x1822c1b57: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6347;

    // 0x1822c1b62: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0x8b;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x96;
    *(uint8_t*)0x7fff001fee42 = 0x86;
    *(uint8_t*)0x7fff001fee41 = 0xe7;
    *(uint64_t*)0x7fff001fee40 = v6156;

    // 0x1822c1b66: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
    *(uint64_t*)0x7fff001fee48 = v6294;

    // 0x1822c1bbd: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6504;

    // 0x1822c1bff: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
    *(uint64_t*)0x7fff001fee90 = v6584;

    // 0x1822c1c3b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6632;

    // 0x1822c1c5a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6667;

    // 0x1822c1c6b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6698;

    // 0x1822c1cd9: mov qword ptr [r13 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t197;
    *(uint8_t*)0x7fff001feeae = t198;
    *(uint8_t*)0x7fff001feead = t199;
    *(uint8_t*)0x7fff001feeac = t200;
    *(uint8_t*)0x7fff001feeab = t201;
    *(uint8_t*)0x7fff001feeaa = t202;
    *(uint8_t*)0x7fff001feea9 = t203;
    *(uint64_t*)0x7fff001feea8 = v6850;

    // 0x1822c1d7d: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0xd6;
    *(uint8_t*)0x7fff001fefa2 = 0x69;
    *(uint8_t*)0x7fff001fefa1 = 0x6c;
    *(uint64_t*)0x7fff001fefa0 = v7071;

    // 0x1822c1deb: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t204;
    *(uint8_t*)0x7fff001fefae = t205;
    *(uint8_t*)0x7fff001fefad = t206;
    *(uint8_t*)0x7fff001fefac = t207;
    *(uint8_t*)0x7fff001fefab = t208;
    *(uint8_t*)0x7fff001fefaa = t209;
    *(uint8_t*)0x7fff001fefa9 = t210;
    *(uint64_t*)0x7fff001fefa8 = v7232;

    // 0x1822c1e74: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe4;
    *(uint8_t*)0x7fff001fefca = 0x62;
    *(uint8_t*)0x7fff001fefc9 = 0x83;
    *(uint64_t*)0x7fff001fefc8 = v7387;

    // 0x1822c1ed0: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x35;
    *(uint8_t*)0x7fff001fefde = 0x67;
    *(uint8_t*)0x7fff001fefdd = 0xe6;
    *(uint8_t*)0x7fff001fefdc = 0xf3;
    *(uint8_t*)0x7fff001fefdb = 0x3f;
    *(uint8_t*)0x7fff001fefda = 0x28;
    *(uint8_t*)0x7fff001fefd9 = 0xbf;
    *(uint64_t*)0x7fff001fefd8 = v7490;

    // 0x1822230db: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1822230e0;

    // 0x1822230e8: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1822230ed;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t211;
    *(uint8_t*)0x7fff001feff6 = t212;
    *(uint8_t*)0x7fff001feff5 = t213;
    *(uint8_t*)0x7fff001feff4 = t214;
    *(uint8_t*)0x7fff001feff3 = t215;
    *(uint8_t*)0x7fff001feff2 = t216;
    *(uint8_t*)0x7fff001feff1 = t217;
    *(uint64_t*)0x7fff001feff0 = v7719;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t218;
    *(uint8_t*)0x7fff001fefee = t219;
    *(uint8_t*)0x7fff001fefed = t220;
    *(uint8_t*)0x7fff001fefec = t221;
    *(uint8_t*)0x7fff001fefeb = t222;
    *(uint8_t*)0x7fff001fefea = t223;
    *(uint8_t*)0x7fff001fefe9 = t224;
    *(uint64_t*)0x7fff001fefe8 = v7709;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t225;
    *(uint8_t*)0x7fff001fefe6 = t226;
    *(uint8_t*)0x7fff001fefe5 = t227;
    *(uint8_t*)0x7fff001fefe4 = t228;
    *(uint8_t*)0x7fff001fefe3 = t229;
    *(uint8_t*)0x7fff001fefe2 = t230;
    *(uint8_t*)0x7fff001fefe1 = t231;
    *(uint64_t*)0x7fff001fefe0 = v7675;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7731;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t232;
```
