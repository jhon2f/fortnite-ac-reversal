# Devirtualized pseudocode — chain driver_1403c4c45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4c45` |
| seed | `0x4cd6823b243306e` |
| insns_emulated | `659` |
| expected_insns | `515` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 552 |
| raw mem_writes | 1263 |
| stmts after lifting | 1815 |
| constant-only writes before fold | 1271 |
| constant-only writes after fold  | 1271 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 648 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3121 + v3191)
    t2 = (v4398 - v4400)
    t3 = (v4479 * v4486)
    t4 = (v4488 + v3191)
    t5 = (v3191 + v4486)
    t6 = concat(extract<63:8>(v4486), 0x59)
    t7 = concat(extract<63:8>(v4486), 0xa6)
    t8 = concat(extract<63:8>(v4486), 0xa7)
    t9 = (v4722 & v4718)
   t10 = (v4724 + v4724)
   t11 = (v4718 + v4720)
   t12 = (v4739 - v4731)
   t13 = (v4759 & v4757)
   t14 = (v4747 & v4757)
   t15 = (v4749 & v4757)
   t16 = (v4782 >> 0x24)
   t17 = (v4720 >> 0x23)
   t18 = zext<?>(v4798)
   t19 = concat(0x0, (((~(v4815) & ~(v4819)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v4823)
   t21 = zext<?>(v4935)
   t22 = zext<?>(v4955)
   t23 = zext<?>(v4964)
   t24 = (v4965 << 0x24)
   t25 = (v4973 | v4775)
   t26 = -(v4980)
   t27 = (v5023 * v5030)
   t28 = (v5032 + v5015)
   t29 = (v5015 + v5030)
   t30 = (v5394 * v5609)
   t31 = (v5615 >> 0x20)
   t32 = (v5624 >> 0x3c)
   t33 = (v5617 >> (zext<64>(extract<7:0>(v5626)) & 0x3f))
   t34 = (v5633 ^ v5611)
   t35 = (v5642 * v5609)
   t36 = (v5649 ^ v5605)
   t37 = (v5660 * v5653)
   t38 = (v5666 ^ v5662)
   t39 = concat(extract<63:8>(v5668), 0x0)
   t40 = concat(extract<63:8>(v5668), 0x8)
   t41 = extract<63:56>(v2048)
   t42 = extract<55:48>(v2048)
   t43 = extract<47:40>(v2048)
   t44 = extract<39:32>(v2048)
   t45 = extract<31:24>(v2048)
   t46 = extract<23:16>(v2048)
   t47 = extract<15:8>(v2048)
   t48 = extract<63:56>(v2050)
   t49 = extract<55:48>(v2050)
   t50 = extract<47:40>(v2050)
   t51 = extract<39:32>(v2050)
   t52 = extract<31:24>(v2050)
   t53 = extract<23:16>(v2050)
   t54 = extract<15:8>(v2050)
   t55 = extract<63:56>(v2054)
   t56 = extract<55:48>(v2054)
   t57 = extract<47:40>(v2054)
   t58 = extract<39:32>(v2054)
   t59 = extract<31:24>(v2054)
   t60 = extract<23:16>(v2054)
   t61 = extract<15:8>(v2054)
   t62 = extract<63:56>(v2058)
   t63 = extract<55:48>(v2058)
   t64 = extract<47:40>(v2058)
   t65 = extract<39:32>(v2058)
   t66 = extract<31:24>(v2058)
   t67 = extract<23:16>(v2058)
   t68 = extract<15:8>(v2058)
   t69 = extract<63:56>(v2056)
   t70 = extract<55:48>(v2056)
   t71 = extract<47:40>(v2056)
   t72 = extract<39:32>(v2056)
   t73 = extract<31:24>(v2056)
   t74 = extract<23:16>(v2056)
   t75 = extract<15:8>(v2056)
   t76 = extract<63:56>(v2051)
   t77 = extract<55:48>(v2051)
   t78 = extract<47:40>(v2051)
   t79 = extract<39:32>(v2051)
   t80 = extract<31:24>(v2051)
   t81 = extract<23:16>(v2051)
   t82 = extract<15:8>(v2051)
   t83 = extract<63:56>(v2053)
   t84 = extract<55:48>(v2053)
   t85 = extract<47:40>(v2053)
   t86 = extract<39:32>(v2053)
   t87 = extract<31:24>(v2053)
   t88 = extract<23:16>(v2053)
   t89 = extract<15:8>(v2053)
   t90 = extract<63:56>(v2055)
   t91 = extract<55:48>(v2055)
   t92 = extract<47:40>(v2055)
   t93 = extract<39:32>(v2055)
   t94 = extract<31:24>(v2055)
   t95 = extract<23:16>(v2055)
   t96 = extract<15:8>(v2055)
   t97 = extract<63:56>(v2057)
   t98 = extract<55:48>(v2057)
   t99 = extract<47:40>(v2057)
  t100 = extract<39:32>(v2057)
  t101 = extract<31:24>(v2057)
  t102 = extract<23:16>(v2057)
  t103 = extract<15:8>(v2057)
  t104 = extract<63:56>(v2403)
  t105 = extract<55:48>(v2403)
  t106 = extract<47:40>(v2403)
  t107 = extract<39:32>(v2403)
  t108 = extract<31:24>(v2403)
  t109 = extract<23:16>(v2403)
  t110 = extract<15:8>(v2403)
  t111 = extract<63:56>(v2059)
  t112 = extract<55:48>(v2059)
  t113 = extract<47:40>(v2059)
  t114 = extract<39:32>(v2059)
  t115 = extract<31:24>(v2059)
  t116 = extract<23:16>(v2059)
  t117 = extract<15:8>(v2059)
  t118 = extract<63:56>(v2049)
  t119 = extract<55:48>(v2049)
  t120 = extract<47:40>(v2049)
  t121 = extract<39:32>(v2049)
  t122 = extract<31:24>(v2049)
  t123 = extract<23:16>(v2049)
  t124 = extract<15:8>(v2049)
  t125 = extract<63:56>(v2978)
  t126 = extract<55:48>(v2978)
  t127 = extract<47:40>(v2978)
  t128 = extract<39:32>(v2978)
  t129 = extract<31:24>(v2978)
  t130 = extract<23:16>(v2978)
  t131 = extract<15:8>(v2978)
  t132 = extract<63:56>(v2991)
  t133 = extract<55:48>(v2991)
  t134 = extract<47:40>(v2991)
  t135 = extract<39:32>(v2991)
  t136 = extract<31:24>(v2991)
  t137 = extract<23:16>(v2991)
  t138 = extract<15:8>(v2991)
  t139 = extract<63:56>(v3004)
  t140 = extract<55:48>(v3004)
  t141 = extract<47:40>(v3004)
  t142 = extract<39:32>(v3004)
  t143 = extract<31:24>(v3004)
  t144 = extract<23:16>(v3004)
  t145 = extract<15:8>(v3004)
  t146 = extract<63:56>(v3019)
  t147 = extract<55:48>(v3019)
  t148 = extract<47:40>(v3019)
  t149 = extract<39:32>(v3019)
  t150 = extract<31:24>(v3019)
  t151 = extract<23:16>(v3019)
  t152 = extract<15:8>(v3019)
  t153 = extract<63:56>(v3032)
  t154 = extract<55:48>(v3032)
  t155 = extract<47:40>(v3032)
  t156 = extract<39:32>(v3032)
  t157 = extract<31:24>(v3032)
  t158 = extract<23:16>(v3032)
  t159 = extract<15:8>(v3032)
  t160 = extract<63:56>(v3071)
  t161 = extract<55:48>(v3071)
  t162 = extract<47:40>(v3071)
  t163 = extract<39:32>(v3071)
  t164 = extract<31:24>(v3071)
  t165 = extract<23:16>(v3071)
  t166 = extract<15:8>(v3071)
  t167 = extract<63:56>(v3199)
  t168 = extract<55:48>(v3199)
  t169 = extract<47:40>(v3199)
  t170 = extract<39:32>(v3199)
  t171 = extract<31:24>(v3199)
  t172 = extract<23:16>(v3199)
  t173 = extract<15:8>(v3199)
  t174 = extract<63:56>(v4434)
  t175 = extract<55:48>(v4434)
  t176 = extract<47:40>(v4434)
  t177 = extract<39:32>(v4434)
  t178 = extract<31:24>(v4434)
  t179 = extract<23:16>(v4434)
  t180 = extract<15:8>(v4434)
  t181 = (extract<31:0>(v4791) & 0x59d8c9a)
  t182 = (v4775 - v4768)
  t183 = (extract<31:0>(v4821) | v4798)
  t184 = (v4768 - v4761)
  t185 = extract<63:56>(v4889)
  t186 = extract<55:48>(v4889)
  t187 = extract<47:40>(v4889)
  t188 = extract<39:32>(v4889)
  t189 = extract<31:24>(v4889)
  t190 = extract<23:16>(v4889)
  t191 = extract<15:8>(v4889)
  t192 = extract<63:56>(v4640)
  t193 = extract<55:48>(v4640)
  t194 = extract<47:40>(v4640)
  t195 = extract<39:32>(v4640)
  t196 = extract<31:24>(v4640)
  t197 = extract<23:16>(v4640)
  t198 = extract<15:8>(v4640)
  t199 = (extract<31:0>(v4784) + zext<?>(v4833))
  t200 = (v4935 - v4823)
  t201 = (v4955 + 0xacec64d)
  t202 = extract<63:56>(v5080)
  t203 = extract<55:48>(v5080)
  t204 = extract<47:40>(v5080)
  t205 = extract<39:32>(v5080)
  t206 = extract<31:24>(v5080)
  t207 = extract<23:16>(v5080)
  t208 = extract<15:8>(v5080)
  t209 = extract<63:56>(v5350)
  t210 = extract<55:48>(v5350)
  t211 = extract<47:40>(v5350)
  t212 = extract<39:32>(v5350)
  t213 = extract<31:24>(v5350)
  t214 = extract<23:16>(v5350)
  t215 = extract<15:8>(v5350)
  t216 = extract<63:56>(v5372)
  t217 = extract<55:48>(v5372)
  t218 = extract<47:40>(v5372)
  t219 = extract<39:32>(v5372)
  t220 = extract<31:24>(v5372)
  t221 = extract<23:16>(v5372)
  t222 = extract<15:8>(v5372)
  t223 = extract<63:56>(v5358)
  t224 = extract<55:48>(v5358)
  t225 = extract<47:40>(v5358)
  t226 = extract<39:32>(v5358)
  t227 = extract<31:24>(v5358)
  t228 = extract<23:16>(v5358)
  t229 = extract<15:8>(v5358)
  t230 = extract<63:56>(v5390)
  t231 = extract<55:48>(v5390)
  t232 = extract<47:40>(v5390)
  t233 = extract<39:32>(v5390)
  t234 = extract<31:24>(v5390)
  t235 = extract<23:16>(v5390)
  t236 = extract<15:8>(v5390)
  t237 = extract<63:56>(v5388)
  t238 = extract<55:48>(v5388)
  t239 = extract<47:40>(v5388)
  t240 = extract<39:32>(v5388)
  t241 = extract<31:24>(v5388)
  t242 = extract<23:16>(v5388)
  t243 = extract<15:8>(v5388)
  t244 = (v5668 - 0x40)
  t245 = (v5668 - 0x320)
  t246 = extract<63:56>(v5668)
  t247 = extract<55:48>(v5668)
  t248 = extract<47:40>(v5668)
  t249 = extract<39:32>(v5668)
  t250 = extract<31:24>(v5668)
  t251 = extract<23:16>(v5668)
  t252 = extract<15:8>(v5668)
  t253 = extract<63:56>(v5605)
  t254 = extract<55:48>(v5605)
  t255 = extract<47:40>(v5605)
  t256 = extract<39:32>(v5605)
  t257 = extract<31:24>(v5605)
  t258 = extract<23:16>(v5605)
  t259 = extract<15:8>(v5605)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ada04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ccce3: mov rbp, rsp
    rbp = v2770;

    // 0x1410cccf6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410ccd07: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1410ccd0f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410ccd1e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1410ccd5f: mov rcx, rsi
    rcx = v2890;

    // 0x1410ccd80: add rax, rdx
    rax = v2924;

    // 0x1410ccda0: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1410ccda9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1410ccdb5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1410ccdc4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1410ccdcc: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1410ccddb: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1410cce08: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1410cce3c: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x1410cce59: mov rcx, rdi
    rcx = v3017;

    // 0x1410cce8c: add r10, r15
    r10 = t1;

    // 0x1410cce93: mov rax, rdi
    rax = v3017;

    // 0x1410ccea7: add r8, rax
    r8 = v3250;

    // 0x1410cceb4: mov r9, rdi
    r9 = v3017;

    // 0x1410cceb7: xor r9, rdx
    r9 = v3266;

    // 0x1410ccebe: mov rcx, r9
    rcx = v3277;

    // 0x1410ccec5: mov rax, r9
    rax = v3277;

    // 0x1410ccedc: mov r10, rdi
    r10 = v3017;

    // 0x1410ccedf: xor r10, r9
    r10 = v3313;

    // 0x1410ccee6: mov rcx, r10
    rcx = v3324;

    // 0x1410cceed: mov rbx, r10
    rbx = v3324;

    // 0x1410ccf0c: mov r9, rdi
    r9 = v3017;

    // 0x1410ccf0f: xor r9, rdx
    r9 = v3368;

    // 0x1410ccf16: mov rcx, r9
    rcx = v3379;

    // 0x1410ccf1d: mov r10, r9
    r10 = v3379;

    // 0x1410ccf3e: mov r14, rcx
    r14 = v3428;

    // 0x1410ccf4f: mov r9, rdi
    r9 = v3017;

    // 0x1410ccf52: xor r9, rdx
    r9 = v3448;

    // 0x1410ccf59: mov rcx, r9
    rcx = v3459;

    // 0x1410ccf60: mov r10, r9
    r10 = v3459;

    // 0x1410ccf67: shr r10, cl
    r10 = v3474;

    // 0x1410ccfb5: xor rdi, r10
    rdi = v3574;

    // 0x1410ccfbc: mov rcx, rdi
    rcx = v3583;

    // 0x1410ccfc3: mov rbx, rdi
    rbx = v3583;

    // 0x1410ccffd: mov rdi, r14
    rdi = v3612;

    // 0x1410cd000: xor rdi, rax
    rdi = v3661;

    // 0x1410cd007: mov rcx, rdi
    rcx = v3672;

    // 0x1410cd00e: mov rsi, rdi
    rsi = v3672;

    // 0x1410cd02c: mov rdx, r14
    rdx = v3612;

    // 0x1410cd02f: xor rdx, rax
    rdx = v3719;

    // 0x1410cd036: mov rcx, rdx
    rcx = v3730;

    // 0x1410cd03d: mov r8, rdx
    r8 = v3730;

    // 0x1410cd056: mov r10, r11
    r10 = v2888;

    // 0x1410cd06e: sub rdi, r9
    rdi = v3809;

    // 0x1410cd096: mov rdx, r14
    rdx = v3612;

    // 0x1410cd099: xor rdx, rax
    rdx = v3849;

    // 0x1410cd0a0: mov rcx, rdx
    rcx = v3860;

    // 0x1410cd0a7: mov r8, rdx
    r8 = v3860;

    // 0x1410cd0da: mov rdx, r14
    rdx = v3612;

    // 0x1410cd0dd: xor rdx, rax
    rdx = v3923;

    // 0x1410cd0e4: mov rcx, rdx
    rcx = v3934;

    // 0x1410cd0eb: mov r8, rdx
    r8 = v3934;

    // 0x1410cd124: mov r8, r14
    r8 = v3612;

    // 0x1410cd127: xor r8, r13
    r8 = v4016;

    // 0x1410cd12e: mov rcx, r8
    rcx = v4027;

    // 0x1410cd135: mov r10, r8
    r10 = v4027;

    // 0x1410cd149: mov rax, qword ptr [rbp - 0x40]
    rax = v2831;

    // 0x1410cd162: mov rsi, r10
    rsi = v4086;

    // 0x1410cd165: sub rsi, r9
    rsi = v4093;

    // 0x1410cd168: sub rsi, rdi
    rsi = v4095;

    // 0x1410cd178: add r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x1410cd17c: add r9, rdi
    r9 = v4121;

    // 0x1410cd197: add rsi, r8
    rsi = v4139;

    // 0x1410cd1c5: add rcx, r15
    rcx = v3191;

    // 0x1410cd1c8: sub rcx, rdi
    rcx = v4222;

    // 0x1410cd1cb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3791;

    // 0x1410cd1d3: mov rax, qword ptr [rbp - 0x10]
    rax = v3199;

    // 0x1410cd1d7: sub rax, rdi
    rax = v4244;

    // 0x1410cd1da: sub rax, rcx
    rax = v4246;

    // 0x1410cd1dd: add rdi, r9
    rdi = v4199;

    // 0x1410cd1e0: add rdi, rcx
    rdi = v4262;

    // 0x1410cd1e7: add rdi, rax
    rdi = v4270;

    // 0x1410cd1f9: mov r13, rsi
    r13 = v4238;

    // 0x1410cd1fc: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2818;

    // 0x1410cd200: mov rax, rbx
    rax = v4322;

    // 0x1410cd207: mov rsi, r11
    rsi = v4313;

    // 0x1410cd225: mov r11, qword ptr [rbp - 0x20]
    r11 = v2792;

    // 0x1410cd231: add r8, rdx
    r8 = v4341;

    // 0x1410cd234: add r8, rcx
    r8 = v4334;

    // 0x1410cd237: add rax, rbx
    rax = v4322;

    // 0x1410cd241: mov rax, qword ptr [rbp - 0x28]
    rax = v2978;

    // 0x1410cd245: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2991;

    // 0x1410cd24c: sub rax, rcx
    rax = t2;

    // 0x1410cd24f: mov rdx, r14
    rdx = v4149;

    // 0x1410cd252: or rdx, r13
    rdx = v4320;

    // 0x1410cd25d: add rax, rcx
    rax = v4400;

    // 0x1410cd26e: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x1410cd28a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3019;

    // 0x1410cd291: imul rax, rdx
    rax = t3;

    // 0x1410cd295: add rax, r15
    rax = t4;

    // 0x1410cd298: add r15, rdx
    r15 = t5;

    // 0x1410cd29f: sub rax, rcx
    rax = v4492;

    // 0x1410cd2a2: sub r15, rcx
    r15 = v4500;

    // 0x1410cd2a5: add rcx, r9
    rcx = v4199;

    // 0x1410cd2ac: sub r15, rax
    r15 = v4520;

    // 0x1410cd2af: add rcx, rax
    rcx = v4528;

    // 0x1410cd2ba: add rcx, r15
    rcx = v4548;

    // 0x1410cd2bd: mov rax, qword ptr [rbp - 0x70]
    rax = v3641;

    // 0x1410cd2c5: mov dl, byte ptr [rbp - 2]
    rdx = t6;

    // 0x1410cd2c8: not dl
    rdx = t7;

    // 0x1410cd2ca: or dl, byte ptr [rbp - 3]
    rdx = t8;

    // 0x1410cd2e9: imul rdx, rax
    rdx = v4624;

    // 0x1410cd2fa: imul r9, qword ptr [rbp - 0xa8]
    r9 = v3032;

    // 0x1410cd302: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3045;

    // 0x1410cd309: mov rax, r14
    rax = v4644;

    // 0x1410cd32f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3058;

    // 0x1410cd33e: add rbx, rdx
    rbx = v4672;

    // 0x1410cd341: add rbx, r15
    rbx = v4665;

    // 0x1410cd344: add rax, r14
    rax = v4644;

    // 0x1410cd354: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3004;

    // 0x1410cd35b: mov r13, r11
    r13 = v4720;

    // 0x1410cd35e: and r13, rdx
    r13 = t9;

    // 0x1410cd361: add r13, r13
    r13 = t10;

    // 0x1410cd364: add rdx, r11
    rdx = t11;

    // 0x1410cd367: mov r15, rdx
    r15 = v4739;

    // 0x1410cd36a: sub rdx, r13
    rdx = t12;

    // 0x1410cd377: mov r12, r11
    r12 = v4720;

    // 0x1410cd37a: and r12, r13
    r12 = t13;

    // 0x1410cd37d: and r15, r13
    r15 = t14;

    // 0x1410cd380: and rdx, r13
    rdx = t15;

    // 0x1410cd383: mov r13, r11
    r13 = v4720;

    // 0x1410cd386: shr r13, 0x24
    r13 = t16;

    // 0x1410cd38a: shr r11, 0x23
    r11 = t17;

    // 0x1410cd38e: and r11d, 0x59d8c9a
    r11 = t18;

    // 0x1410cd39b: seta r14b
    r14 = t19;

    // 0x1410cd39f: or r14d, r11d
    r14 = t20;

    // 0x1410cd3a5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1410cd3ac: mov r11, qword ptr [rbp - 0x68]
    r11 = v4160;

    // 0x1410cd3b9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4371;

    // 0x1410cd3c7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4434;

    // 0x1410cd3e8: adc r13d, 0
    r13 = t21;

    // 0x1410cd3f4: sub r13d, r14d
    r13 = t22;

    // 0x1410cd3f7: add r13d, 0xacec64d
    r13 = t23;

    // 0x1410cd3fe: shl r13, 0x24
    r13 = t24;

    // 0x1410cd402: or r13, rdx
    r13 = t25;

    // 0x1410cd405: mov r14, qword ptr [rbp - 0x60]
    r14 = v3701;

    // 0x1410cd409: mov rax, r14
    rax = v4987;

    // 0x1410cd42c: add rax, r13
    rax = v4980;

    // 0x1410cd42f: sub rcx, r13
    rcx = t26;

    // 0x1410cd435: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3071;

    // 0x1410cd43c: imul rdx, rsi
    rdx = t27;

    // 0x1410cd440: add rdx, rcx
    rdx = t28;

    // 0x1410cd443: add rcx, rsi
    rcx = t29;

    // 0x1410cd446: mov r15, qword ptr [rbp - 0x30]
    r15 = v3791;

    // 0x1410cd44e: add rax, rdx
    rax = v5007;

    // 0x1410cd451: sub rcx, rdx
    rcx = v5044;

    // 0x1410cd454: mov r9, qword ptr [rbp - 0x50]
    r9 = v4149;

    // 0x1410cd45c: add rcx, rax
    rcx = v5058;

    // 0x1410cd45f: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3084;

    // 0x1410cd466: mov rax, rbx
    rax = v5088;

    // 0x1410cd469: mov r13, qword ptr [rbp - 0x10]
    r13 = v4330;

    // 0x1410cd48c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3097;

    // 0x1410cd49b: add rdi, rdx
    rdi = v5107;

    // 0x1410cd49e: add rdi, rsi
    rdi = v5100;

    // 0x1410cd4a1: add rax, rbx
    rax = v5088;

    // 0x1410cd4c9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3530;

    // 0x1410cd4d7: add rax, rcx
    rax = v5188;

    // 0x1410cd4ff: add rdx, rcx
    rdx = v5242;

    // 0x1410cd50a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4412;

    // 0x1410cd50e: or rcx, r14
    rcx = v4987;

    // 0x1410cd51f: mov rcx, r11
    rcx = v4841;

    // 0x1410cd529: add rcx, rax
    rcx = v5286;

    // 0x1410cd540: pop rbp
    rbp = v2057;

    // 0x1403eb133: mov rsp, r12
    rsp = v4839;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4282;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4889;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v4571;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v4640;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5080;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v5344;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v5394;

    // 0x14001ac30: mov rdi, rcx
    rdi = v5338;

    // 0x14001ac3d: imul rdx, rax
    rdx = t30;

    // 0x14001ac41: mov r15, rdx
    r15 = v5611;

    // 0x14001ac44: shr r15, 0x20
    r15 = t31;

    // 0x14001ac48: mov rcx, rdx
    rcx = v5611;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t32;

    // 0x14001ac4f: shr r15, cl
    r15 = t33;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t34;

    // 0x14001ac5f: imul r15, rax
    r15 = t35;

    // 0x14001ac63: xor r15, rbx
    r15 = t36;

    // 0x14001ac70: imul rax, r15
    rax = t37;

    // 0x14001ac7e: xor r8, rax
    r8 = t38;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v5682;

    // 0x14027c200: mov rax, rcx
    rax = v5684;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t39;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t40;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t41;
    *(uint8_t*)0x7fff001fee4e = t42;
    *(uint8_t*)0x7fff001fee4d = t43;
    *(uint8_t*)0x7fff001fee4c = t44;
    *(uint8_t*)0x7fff001fee4b = t45;
    *(uint8_t*)0x7fff001fee4a = t46;
    *(uint8_t*)0x7fff001fee49 = t47;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t48;
    *(uint8_t*)0x7fff001fee76 = t49;
    *(uint8_t*)0x7fff001fee75 = t50;
    *(uint8_t*)0x7fff001fee74 = t51;
    *(uint8_t*)0x7fff001fee73 = t52;
    *(uint8_t*)0x7fff001fee72 = t53;
    *(uint8_t*)0x7fff001fee71 = t54;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t55;
    *(uint8_t*)0x7fff001fee96 = t56;
    *(uint8_t*)0x7fff001fee95 = t57;
    *(uint8_t*)0x7fff001fee94 = t58;
    *(uint8_t*)0x7fff001fee93 = t59;
    *(uint8_t*)0x7fff001fee92 = t60;
    *(uint8_t*)0x7fff001fee91 = t61;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t62;
    *(uint8_t*)0x7fff001feece = t63;
    *(uint8_t*)0x7fff001feecd = t64;
    *(uint8_t*)0x7fff001feecc = t65;
    *(uint8_t*)0x7fff001feecb = t66;
    *(uint8_t*)0x7fff001feeca = t67;
    *(uint8_t*)0x7fff001feec9 = t68;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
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

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t69;
    *(uint8_t*)0x7fff001fee26 = t70;
    *(uint8_t*)0x7fff001fee25 = t71;
    *(uint8_t*)0x7fff001fee24 = t72;
    *(uint8_t*)0x7fff001fee23 = t73;
    *(uint8_t*)0x7fff001fee22 = t74;
    *(uint8_t*)0x7fff001fee21 = t75;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t76;
    *(uint8_t*)0x7fff001fef2e = t77;
    *(uint8_t*)0x7fff001fef2d = t78;
    *(uint8_t*)0x7fff001fef2c = t79;
    *(uint8_t*)0x7fff001fef2b = t80;
    *(uint8_t*)0x7fff001fef2a = t81;
    *(uint8_t*)0x7fff001fef29 = t82;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t83;
    *(uint8_t*)0x7fff001fef3e = t84;
    *(uint8_t*)0x7fff001fef3d = t85;
    *(uint8_t*)0x7fff001fef3c = t86;
    *(uint8_t*)0x7fff001fef3b = t87;
    *(uint8_t*)0x7fff001fef3a = t88;
    *(uint8_t*)0x7fff001fef39 = t89;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t90;
    *(uint8_t*)0x7fff001fef46 = t91;
    *(uint8_t*)0x7fff001fef45 = t92;
    *(uint8_t*)0x7fff001fef44 = t93;
    *(uint8_t*)0x7fff001fef43 = t94;
    *(uint8_t*)0x7fff001fef42 = t95;
    *(uint8_t*)0x7fff001fef41 = t96;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t97;
    *(uint8_t*)0x7fff001fef66 = t98;
    *(uint8_t*)0x7fff001fef65 = t99;
    *(uint8_t*)0x7fff001fef64 = t100;
    *(uint8_t*)0x7fff001fef63 = t101;
    *(uint8_t*)0x7fff001fef62 = t102;
    *(uint8_t*)0x7fff001fef61 = t103;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t104;
    *(uint8_t*)0x7fff001fef96 = t105;
    *(uint8_t*)0x7fff001fef95 = t106;
    *(uint8_t*)0x7fff001fef94 = t107;
    *(uint8_t*)0x7fff001fef93 = t108;
    *(uint8_t*)0x7fff001fef92 = t109;
    *(uint8_t*)0x7fff001fef91 = t110;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t111;
    *(uint8_t*)0x7fff001fef9e = t112;
    *(uint8_t*)0x7fff001fef9d = t113;
    *(uint8_t*)0x7fff001fef9c = t114;
    *(uint8_t*)0x7fff001fef9b = t115;
    *(uint8_t*)0x7fff001fef9a = t116;
    *(uint8_t*)0x7fff001fef99 = t117;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t118;
    *(uint8_t*)0x7fff001fefb6 = t119;
    *(uint8_t*)0x7fff001fefb5 = t120;
    *(uint8_t*)0x7fff001fefb4 = t121;
    *(uint8_t*)0x7fff001fefb3 = t122;
    *(uint8_t*)0x7fff001fefb2 = t123;
    *(uint8_t*)0x7fff001fefb1 = t124;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c4c5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ada15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ada26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410ccce2: push rbp
    *(uint8_t*)0x7fff001fee37 = t97;
    *(uint8_t*)0x7fff001fee36 = t98;
    *(uint8_t*)0x7fff001fee35 = t99;
    *(uint8_t*)0x7fff001fee34 = t100;
    *(uint8_t*)0x7fff001fee33 = t101;
    *(uint8_t*)0x7fff001fee32 = t102;
    *(uint8_t*)0x7fff001fee31 = t103;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410cccf2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1410cccfa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x55;
    *(uint8_t*)0x7fff001fedee = 0xcf;
    *(uint8_t*)0x7fff001feded = 0xee;
    *(uint8_t*)0x7fff001fedec = 0x1e;
    *(uint8_t*)0x7fff001fedeb = 0xef;
    *(uint8_t*)0x7fff001fedea = 0x8d;
    *(uint8_t*)0x7fff001fede9 = 0xcc;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1410ccd03: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1410ccd17: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1410ccd3d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbad4364f525f3645;

    // 0x1410ccd51: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbad4364f525f3646;

    // 0x1410ccd7c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1410ccda5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t125;
    *(uint8_t*)0x7fff001fee0e = t126;
    *(uint8_t*)0x7fff001fee0d = t127;
    *(uint8_t*)0x7fff001fee0c = t128;
    *(uint8_t*)0x7fff001fee0b = t129;
    *(uint8_t*)0x7fff001fee0a = t130;
    *(uint8_t*)0x7fff001fee09 = t131;
    *(uint64_t*)0x7fff001fee08 = v2978;

    // 0x1410ccdae: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t132;
    *(uint8_t*)0x7fff001feda6 = t133;
    *(uint8_t*)0x7fff001feda5 = t134;
    *(uint8_t*)0x7fff001feda4 = t135;
    *(uint8_t*)0x7fff001feda3 = t136;
    *(uint8_t*)0x7fff001feda2 = t137;
    *(uint8_t*)0x7fff001feda1 = t138;
    *(uint64_t*)0x7fff001feda0 = v2991;

    // 0x1410ccdbd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t139;
    *(uint8_t*)0x7fff001fed7e = t140;
    *(uint8_t*)0x7fff001fed7d = t141;
    *(uint8_t*)0x7fff001fed7c = t142;
    *(uint8_t*)0x7fff001fed7b = t143;
    *(uint8_t*)0x7fff001fed7a = t144;
    *(uint8_t*)0x7fff001fed79 = t145;
    *(uint64_t*)0x7fff001fed78 = v3004;

    // 0x1410ccdd4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t146;
    *(uint8_t*)0x7fff001fed9e = t147;
    *(uint8_t*)0x7fff001fed9d = t148;
    *(uint8_t*)0x7fff001fed9c = t149;
    *(uint8_t*)0x7fff001fed9b = t150;
    *(uint8_t*)0x7fff001fed9a = t151;
    *(uint8_t*)0x7fff001fed99 = t152;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x1410ccde3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t153;
    *(uint8_t*)0x7fff001fed8e = t154;
    *(uint8_t*)0x7fff001fed8d = t155;
    *(uint8_t*)0x7fff001fed8c = t156;
    *(uint8_t*)0x7fff001fed8b = t157;
    *(uint8_t*)0x7fff001fed8a = t158;
    *(uint8_t*)0x7fff001fed89 = t159;
    *(uint64_t*)0x7fff001fed88 = v3032;

    // 0x1410ccdf2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3045;

    // 0x1410cce01: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3058;

    // 0x1410cce10: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t160;
    *(uint8_t*)0x7fff001fed66 = t161;
    *(uint8_t*)0x7fff001fed65 = t162;
    *(uint8_t*)0x7fff001fed64 = t163;
    *(uint8_t*)0x7fff001fed63 = t164;
    *(uint8_t*)0x7fff001fed62 = t165;
    *(uint8_t*)0x7fff001fed61 = t166;
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x1410cce1f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3084;

    // 0x1410cce2e: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1410cce35: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3097;

    // 0x1410cce4b: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v2970;

    // 0x1410cce73: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x7b;
    *(uint8_t*)0x7fff001fedfe = 0x77;
    *(uint8_t*)0x7fff001fedfd = 0x4c;
    *(uint8_t*)0x7fff001fedfc = 0x70;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0xf5;
    *(uint8_t*)0x7fff001fedf9 = 0x2f;
    *(uint64_t*)0x7fff001fedf8 = v3158;

    // 0x1410cce7b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x7b;
    *(uint8_t*)0x7fff001fedbe = 0x77;
    *(uint8_t*)0x7fff001fedbd = 0xcc;
    *(uint8_t*)0x7fff001fedbc = 0x6f;
    *(uint8_t*)0x7fff001fedbb = 0x2f;
    *(uint8_t*)0x7fff001fedba = 0x15;
    *(uint8_t*)0x7fff001fedb9 = 0x1f;
    *(uint64_t*)0x7fff001fedb8 = v3176;

    // 0x1410cce8f: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
    *(uint64_t*)0x7fff001fee20 = v3199;

    // 0x1410cce9a: cmp r8, rcx
    *(bytes<0>*)<sym> = v3149;

    // 0x1410ccf41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3;
    *(uint8_t*)0x7fff001fedb6 = 0x21;
    *(uint8_t*)0x7fff001fedb5 = 0x39;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0x1c;
    *(uint8_t*)0x7fff001fedb2 = 0xe6;
    *(uint8_t*)0x7fff001fedb1 = 0x59;
    *(uint64_t*)0x7fff001fedb0 = v3428;

    // 0x1410ccf81: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x4d;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0x2d;
    *(uint8_t*)0x7fff001fedab = 0xa5;
    *(uint8_t*)0x7fff001fedaa = 0xb1;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v3508;

    // 0x1410ccf8f: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x2e;
    *(uint8_t*)0x7fff001fed76 = 0xa9;
    *(uint8_t*)0x7fff001fed75 = 0xa3;
    *(uint8_t*)0x7fff001fed74 = 0x4c;
    *(uint8_t*)0x7fff001fed73 = 0x6e;
    *(uint8_t*)0x7fff001fed72 = 0x54;
    *(uint8_t*)0x7fff001fed71 = 0x14;
    *(uint64_t*)0x7fff001fed70 = v3530;

    // 0x1410ccfeb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x35;
    *(uint8_t*)0x7fff001fedc6 = 0xd6;
    *(uint8_t*)0x7fff001fedc5 = 0xb2;
    *(uint8_t*)0x7fff001fedc4 = 0x67;
    *(uint8_t*)0x7fff001fedc3 = 0x90;
    *(uint8_t*)0x7fff001fedc2 = 0x4f;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v3641;

    // 0x1410cd059: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2888;

    // 0x1410cd060: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3791;

    // 0x1410cd085: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4e12fa0a68d49c72;

    // 0x1410cd0c5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x617a85296e661c9;

    // 0x1410cd114: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1cd2ffc2ec686dca;

    // 0x1410cd19a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x6c;
    *(uint8_t*)0x7fff001fedce = 0xf3;
    *(uint8_t*)0x7fff001fedcd = 0x87;
    *(uint8_t*)0x7fff001fedcc = 0x14;
    *(uint8_t*)0x7fff001fedcb = 0x3f;
    *(uint8_t*)0x7fff001fedca = 0x8c;
    *(uint8_t*)0x7fff001fedc9 = 0x69;
    *(uint64_t*)0x7fff001fedc8 = v4160;

    // 0x1410cd1bd: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3701;

    // 0x1410cd23a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4371;

    // 0x1410cd255: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4412;

    // 0x1410cd260: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t174;
    *(uint8_t*)0x7fff001fee0e = t175;
    *(uint8_t*)0x7fff001fee0d = t176;
    *(uint8_t*)0x7fff001fee0c = t177;
    *(uint8_t*)0x7fff001fee0b = t178;
    *(uint8_t*)0x7fff001fee0a = t179;
    *(uint8_t*)0x7fff001fee09 = t180;
    *(uint64_t*)0x7fff001fee08 = v4434;

    // 0x1410cd2b2: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4149;

    // 0x1410cd30c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4330;

    // 0x1410cd38e: and r11d, 0x59d8c9a
    *(bytes<0>*)<sym> = t181;

    // 0x1410cd398: cmp rdx, r15
    *(bytes<0>*)<sym> = t182;

    // 0x1410cd39f: or r14d, r11d
    *(bytes<0>*)<sym> = t183;

    // 0x1410cd3a2: cmp r15, r12
    *(bytes<0>*)<sym> = t184;

    // 0x1410cd3b0: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0x87;
    *(uint8_t*)0x7fff001fee44 = 0x14;
    *(uint8_t*)0x7fff001fee43 = 0x3f;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x69;
    *(uint64_t*)0x7fff001fee40 = v4841;

    // 0x1410cd3b4: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v4282;

    // 0x1410cd3bd: mov qword ptr [r12 + 0x10], rdi
    *(uint64_t*)0x7fff001fee50 = v4865;

    // 0x1410cd3c2: mov qword ptr [r12 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v4390;

    // 0x1410cd3cb: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
    *(uint64_t*)0x7fff001fee70 = v4889;

    // 0x1410cd3d0: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v4571;

    // 0x1410cd3d8: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
    *(uint64_t*)0x7fff001fef60 = v4640;

    // 0x1410cd3e0: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v4702;

    // 0x1410cd3e8: adc r13d, 0
    *(bytes<0>*)<sym> = t199;

    // 0x1410cd3ec: mov qword ptr [r12 + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v4710;

    // 0x1410cd3f4: sub r13d, r14d
    *(bytes<0>*)<sym> = t200;

    // 0x1410cd3f7: add r13d, 0xacec64d
    *(bytes<0>*)<sym> = t201;

    // 0x1410cd4a7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
    *(uint64_t*)0x7fff001fefb0 = v5080;

    // 0x1410cd4af: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v5137;

    // 0x1410cd4b7: mov qword ptr [r12 + 0x180], rdi
    *(uint64_t*)0x7fff001fefc0 = v5145;

    // 0x1410cd502: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5250;

    // 0x1403eb136: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x1403eb13b;

    // 0x1403eb143: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x1403eb147;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v5374;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t209;
    *(uint8_t*)0x7fff001fefee = t210;
    *(uint8_t*)0x7fff001fefed = t211;
    *(uint8_t*)0x7fff001fefec = t212;
    *(uint8_t*)0x7fff001fefeb = t213;
    *(uint8_t*)0x7fff001fefea = t214;
    *(uint8_t*)0x7fff001fefe9 = t215;
    *(uint64_t*)0x7fff001fefe8 = v5350;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t216;
    *(uint8_t*)0x7fff001fefe6 = t217;
    *(uint8_t*)0x7fff001fefe5 = t218;
    *(uint8_t*)0x7fff001fefe4 = t219;
    *(uint8_t*)0x7fff001fefe3 = t220;
    *(uint8_t*)0x7fff001fefe2 = t221;
    *(uint8_t*)0x7fff001fefe1 = t222;
    *(uint64_t*)0x7fff001fefe0 = v5372;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5348;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t223;
    *(uint8_t*)0x7fff001fefd6 = t224;
    *(uint8_t*)0x7fff001fefd5 = t225;
    *(uint8_t*)0x7fff001fefd4 = t226;
    *(uint8_t*)0x7fff001fefd3 = t227;
    *(uint8_t*)0x7fff001fefd2 = t228;
    *(uint8_t*)0x7fff001fefd1 = t229;
    *(uint64_t*)0x7fff001fefd0 = v5358;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t230;
    *(uint8_t*)0x7fff001fefce = t231;
    *(uint8_t*)0x7fff001fefcd = t232;
    *(uint8_t*)0x7fff001fefcc = t233;
    *(uint8_t*)0x7fff001fefcb = t234;
    *(uint8_t*)0x7fff001fefca = t235;
    *(uint8_t*)0x7fff001fefc9 = t236;
    *(uint64_t*)0x7fff001fefc8 = v5390;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t237;
    *(uint8_t*)0x7fff001fefc6 = t238;
    *(uint8_t*)0x7fff001fefc5 = t239;
    *(uint8_t*)0x7fff001fefc4 = t240;
    *(uint8_t*)0x7fff001fefc3 = t241;
    *(uint8_t*)0x7fff001fefc2 = t242;
    *(uint8_t*)0x7fff001fefc1 = t243;
    *(uint64_t*)0x7fff001fefc0 = v5388;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t244;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t245;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v5607;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v5709;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t246;
    *(uint8_t*)0x7fff001fee7e = t247;
    *(uint8_t*)0x7fff001fee7d = t248;
    *(uint8_t*)0x7fff001fee7c = t249;
    *(uint8_t*)0x7fff001fee7b = t250;
    *(uint8_t*)0x7fff001fee7a = t251;
    *(uint8_t*)0x7fff001fee79 = t252;
    *(uint64_t*)0x7fff001fee78 = v5668;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5711;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v5684;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v5705;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
    *(uint64_t*)0x7fff001fee20 = v5605;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
