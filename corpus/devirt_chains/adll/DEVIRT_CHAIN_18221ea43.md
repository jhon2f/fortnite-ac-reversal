# Devirtualized pseudocode — chain adll_18221ea43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221ea43` |
| seed | `0xf4f4be28545f0c9a` |
| insns_emulated | `832` |
| expected_insns | `741` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 734 |
| raw mem_writes | 1012 |
| stmts after lifting | 1746 |
| constant-only writes before fold | 1127 |
| constant-only writes after fold  | 1127 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 517 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x8ded0427bdddb45f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2865)
    t2 = (v2805 - v2865)
    t3 = (v2846 - v2865)
    t4 = (v3754 + v3716)
    t5 = (v3809 + v3761)
    t6 = (v5205 ^ v5201)
    t7 = (v5207 * v5201)
    t8 = (v5218 >> 0x3c)
    t9 = (v5227 >> 0x20)
   t10 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t11 = (v5245 ^ v5243)
   t12 = (v5247 * v5243)
   t13 = (v5258 >> 0x3c)
   t14 = (v5267 >> 0x20)
   t15 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
   t16 = (v5236 ^ v5214)
   t17 = (v5283 * v5201)
   t18 = (v5276 ^ v5254)
   t19 = (v5294 * v5243)
   t20 = (v5301 ^ v5290)
   t21 = (v5312 ^ v5305)
   t22 = (v5323 ^ v5321)
   t23 = (v5325 * v5321)
   t24 = (v5336 >> 0x3c)
   t25 = (v5345 >> 0x20)
   t26 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t27 = (v5354 ^ v5332)
   t28 = (v5361 * v5321)
   t29 = (v5368 ^ v5290)
   t30 = (v5379 ^ v5372)
   t31 = (v5381 | v5314)
   t32 = concat(extract<63:8>(v5314), ((v5443 == 1) ? 0x1 : 0x0))
   t33 = concat(extract<63:8>(v5314), (((v5443 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v5456 ^ v5454)
   t35 = (v5458 * v5454)
   t36 = (v5469 >> 0x3c)
   t37 = (v5478 >> 0x20)
   t38 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t39 = (v5487 ^ v5465)
   t40 = (v5494 * v5454)
   t41 = (v5501 ^ v5290)
   t42 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5532)
   t44 = zext<?>(v5535)
   t45 = (v5203 ^ v5543)
   t46 = (v5545 * v5543)
   t47 = (v5556 >> 0x3c)
   t48 = (v5565 >> 0x20)
   t49 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t50 = (v5574 ^ v5552)
   t51 = (v5581 * v5543)
   t52 = (v5588 ^ v5290)
   t53 = (v5592 - v4777)
   t54 = (v5599 - v4988)
   t55 = (v5615 - v5434)
   t56 = (v5631 + v5623)
   t57 = (v5633 * v5536)
   t58 = (v5659 + v5667)
   t59 = (v5688 - v5686)
   t60 = (v5698 | v5401)
   t61 = concat(extract<63:8>(v5747), 0x1)
   t62 = (v5807 | v5700)
   t63 = (v5814 * v5690)
   t64 = (v5821 + v5686)
   t65 = concat(extract<63:8>(v5825), 0xec)
   t66 = (v5907 - v5909)
   t67 = -(v5909)
   t68 = (v5948 * v5700)
   t69 = (v5956 + v5940)
   t70 = (v6013 * v5700)
   t71 = (v6046 - v6044)
   t72 = (v5745 - v6044)
   t73 = (v6076 * v5700)
   t74 = (v6084 + v6068)
   t75 = (v6111 * v5700)
   t76 = (v6331 * v5536)
   t77 = (v6383 + v6339)
   t78 = (v6399 + v6391)
   t79 = (v6401 + v5671)
   t80 = (v6561 * v6559)
   t81 = (v6567 >> 0x20)
   t82 = (v6576 >> 0x3c)
   t83 = (v6569 >> (zext<64>(extract<7:0>(v6578)) & 0x3f))
   t84 = (v6585 ^ v6563)
   t85 = (v6592 * v6559)
   t86 = (v6599 ^ v6451)
   t87 = (v6610 * v6603)
   t88 = (v6616 ^ v6612)
   t89 = (v6603 * v6633)
   t90 = (v6639 ^ v6635)
   t91 = (v6658 * v6557)
   t92 = extract<127:64>((zext<?>(v6658) * zext<?>(v6557)))
   t93 = extract<63:0>(bvudiv(concat(v6661, v6660), zext<?>(v6461)))
   t94 = extract<63:0>(bvurem(concat(v6661, v6660), zext<?>(v6461)))
   t95 = extract<63:56>(v2056)
   t96 = extract<55:48>(v2056)
   t97 = extract<47:40>(v2056)
   t98 = extract<39:32>(v2056)
   t99 = extract<31:24>(v2056)
  t100 = extract<23:16>(v2056)
  t101 = extract<15:8>(v2056)
  t102 = extract<63:56>(v2055)
  t103 = extract<55:48>(v2055)
  t104 = extract<47:40>(v2055)
  t105 = extract<39:32>(v2055)
  t106 = extract<31:24>(v2055)
  t107 = extract<23:16>(v2055)
  t108 = extract<15:8>(v2055)
  t109 = extract<63:56>(v2049)
  t110 = extract<55:48>(v2049)
  t111 = extract<47:40>(v2049)
  t112 = extract<39:32>(v2049)
  t113 = extract<31:24>(v2049)
  t114 = extract<23:16>(v2049)
  t115 = extract<15:8>(v2049)
  t116 = extract<63:56>(v2053)
  t117 = extract<55:48>(v2053)
  t118 = extract<47:40>(v2053)
  t119 = extract<39:32>(v2053)
  t120 = extract<31:24>(v2053)
  t121 = extract<23:16>(v2053)
  t122 = extract<15:8>(v2053)
  t123 = extract<63:56>(v2054)
  t124 = extract<55:48>(v2054)
  t125 = extract<47:40>(v2054)
  t126 = extract<39:32>(v2054)
  t127 = extract<31:24>(v2054)
  t128 = extract<23:16>(v2054)
  t129 = extract<15:8>(v2054)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2058)
  t145 = extract<55:48>(v2058)
  t146 = extract<47:40>(v2058)
  t147 = extract<39:32>(v2058)
  t148 = extract<31:24>(v2058)
  t149 = extract<23:16>(v2058)
  t150 = extract<15:8>(v2058)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2051)
  t166 = extract<55:48>(v2051)
  t167 = extract<47:40>(v2051)
  t168 = extract<39:32>(v2051)
  t169 = extract<31:24>(v2051)
  t170 = extract<23:16>(v2051)
  t171 = extract<15:8>(v2051)
  t172 = extract<63:56>(v2820)
  t173 = extract<55:48>(v2820)
  t174 = extract<47:40>(v2820)
  t175 = extract<39:32>(v2820)
  t176 = extract<31:24>(v2820)
  t177 = extract<23:16>(v2820)
  t178 = extract<15:8>(v2820)
  t179 = extract<63:56>(v2833)
  t180 = extract<55:48>(v2833)
  t181 = extract<47:40>(v2833)
  t182 = extract<39:32>(v2833)
  t183 = extract<31:24>(v2833)
  t184 = extract<23:16>(v2833)
  t185 = extract<15:8>(v2833)
  t186 = extract<63:56>(v2850)
  t187 = extract<55:48>(v2850)
  t188 = extract<47:40>(v2850)
  t189 = extract<39:32>(v2850)
  t190 = extract<31:24>(v2850)
  t191 = extract<23:16>(v2850)
  t192 = extract<15:8>(v2850)
  t193 = extract<63:56>(v2894)
  t194 = extract<55:48>(v2894)
  t195 = extract<47:40>(v2894)
  t196 = extract<39:32>(v2894)
  t197 = extract<31:24>(v2894)
  t198 = extract<23:16>(v2894)
  t199 = extract<15:8>(v2894)
  t200 = extract<63:56>(v2911)
  t201 = extract<55:48>(v2911)
  t202 = extract<47:40>(v2911)
  t203 = extract<39:32>(v2911)
  t204 = extract<31:24>(v2911)
  t205 = extract<23:16>(v2911)
  t206 = extract<15:8>(v2911)
  t207 = extract<63:56>(v2924)
  t208 = extract<55:48>(v2924)
  t209 = extract<47:40>(v2924)
  t210 = extract<39:32>(v2924)
  t211 = extract<31:24>(v2924)
  t212 = extract<23:16>(v2924)
  t213 = extract<15:8>(v2924)
  t214 = extract<63:56>(v2937)
  t215 = extract<55:48>(v2937)
  t216 = extract<47:40>(v2937)
  t217 = extract<39:32>(v2937)
  t218 = extract<31:24>(v2937)
  t219 = extract<23:16>(v2937)
  t220 = extract<15:8>(v2937)
  t221 = extract<63:56>(v3737)
  t222 = extract<55:48>(v3737)
  t223 = extract<47:40>(v3737)
  t224 = extract<39:32>(v3737)
  t225 = extract<31:24>(v3737)
  t226 = extract<23:16>(v3737)
  t227 = extract<15:8>(v3737)
  t228 = extract<63:56>(v3945)
  t229 = extract<55:48>(v3945)
  t230 = extract<47:40>(v3945)
  t231 = extract<39:32>(v3945)
  t232 = extract<31:24>(v3945)
  t233 = extract<23:16>(v3945)
  t234 = extract<15:8>(v3945)
  t235 = (v5505 - v5512)
  t236 = (((v5443 == 1) ? 0x1 : 0x0) & 0x1)
  t237 = zext<?>(v5531)
  t238 = (extract<31:0>(v5529) & v5532)
  t239 = extract<63:56>(v5671)
  t240 = extract<55:48>(v5671)
  t241 = extract<47:40>(v5671)
  t242 = extract<39:32>(v5671)
  t243 = extract<31:24>(v5671)
  t244 = extract<23:16>(v5671)
  t245 = extract<15:8>(v5671)
  t246 = extract<63:56>(v5825)
  t247 = extract<55:48>(v5825)
  t248 = extract<47:40>(v5825)
  t249 = extract<39:32>(v5825)
  t250 = extract<31:24>(v5825)
  t251 = extract<23:16>(v5825)
  t252 = extract<15:8>(v5825)
  t253 = extract<63:56>(v5960)
  t254 = extract<55:48>(v5960)
  t255 = extract<47:40>(v5960)
  t256 = extract<39:32>(v5960)
  t257 = extract<31:24>(v5960)
  t258 = extract<23:16>(v5960)
  t259 = extract<15:8>(v5960)
  t260 = extract<63:56>(v6025)
  t261 = extract<55:48>(v6025)
  t262 = extract<47:40>(v6025)
  t263 = extract<39:32>(v6025)
  t264 = extract<31:24>(v6025)
  t265 = extract<23:16>(v6025)
  t266 = extract<15:8>(v6025)
  t267 = extract<63:56>(v6088)
  t268 = extract<55:48>(v6088)
  t269 = extract<47:40>(v6088)
  t270 = extract<39:32>(v6088)
  t271 = extract<31:24>(v6088)
  t272 = extract<23:16>(v6088)
  t273 = extract<15:8>(v6088)
  t274 = extract<63:56>(v6123)
  t275 = extract<55:48>(v6123)
  t276 = extract<47:40>(v6123)
  t277 = extract<39:32>(v6123)
  t278 = extract<31:24>(v6123)
  t279 = extract<23:16>(v6123)
  t280 = extract<15:8>(v6123)
  t281 = extract<63:56>(v6487)
  t282 = extract<55:48>(v6487)
  t283 = extract<47:40>(v6487)
  t284 = extract<39:32>(v6487)
  t285 = extract<31:24>(v6487)
  t286 = extract<23:16>(v6487)
  t287 = extract<15:8>(v6487)
  t288 = extract<63:56>(v6477)
  t289 = extract<55:48>(v6477)
  t290 = extract<47:40>(v6477)
  t291 = extract<39:32>(v6477)
  t292 = extract<31:24>(v6477)
  t293 = extract<23:16>(v6477)
  t294 = extract<15:8>(v6477)
  t295 = extract<63:56>(v6443)
  t296 = extract<55:48>(v6443)
  t297 = extract<47:40>(v6443)
  t298 = extract<39:32>(v6443)
  t299 = extract<31:24>(v6443)
  t300 = extract<23:16>(v6443)
  t301 = extract<15:8>(v6443)
  t302 = (v6499 & v6618)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18227c5cc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182239a69: mov rbp, rsp
    rbp = v2770;

    // 0x182239a73: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182239a7b: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x182239a89: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x182239a95: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x182239aa1: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x182239aa6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x182239aab: mov rsi, qword ptr [r12 + 0x68]
    rsi = v2050;

    // 0x182239ab7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x182239ac6: sub rdx, r15
    rdx = t1;

    // 0x182239adb: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x182239aea: imul rdx, rcx
    rdx = v2867;

    // 0x182239aee: mov rdi, qword ptr [r12 + 0x130]
    rdi = v2057;

    // 0x182239afd: mov rdi, qword ptr [r12 + 0x160]
    rdi = v2048;

    // 0x182239b0c: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x182239b1b: mov rbx, qword ptr [r12 + 0x188]
    rbx = v2598;

    // 0x182239b23: mov r11, qword ptr [r12 + 0x190]
    r11 = v2652;

    // 0x182239b38: mov r9, rdi
    r9 = v2954;

    // 0x182239b4c: mov r10, r9
    r10 = v2991;

    // 0x182239b53: or rdx, r10
    rdx = v2958;

    // 0x182239b83: add rdi, rdx
    rdi = v3064;

    // 0x182239ba3: imul rdi, rcx
    rdi = v3072;

    // 0x182239bcc: sub rax, r15
    rax = t2;

    // 0x182239bcf: imul rax, rcx
    rax = v3152;

    // 0x182239be4: mov rdx, r11
    rdx = v2952;

    // 0x182239be7: mov r10, r11
    r10 = v2952;

    // 0x182239c17: mov r11, rdx
    r11 = v3225;

    // 0x182239c21: imul rdi, rcx
    rdi = v3206;

    // 0x182239c72: imul rdx, rax
    rdx = v3311;

    // 0x182239c76: mov r14, rax
    r14 = v3290;

    // 0x182239cc4: imul r8, rax
    r8 = v3407;

    // 0x182239cf2: imul r9, rcx
    r9 = v3457;

    // 0x182239d0d: sub rdi, rbx
    rdi = v3495;

    // 0x182239d1d: imul r8, rcx
    r8 = v3523;

    // 0x182239d21: add r8, rbx
    r8 = v3531;

    // 0x182239d5c: imul rdx, r14
    rdx = v3584;

    // 0x182239d80: imul r8, rax
    r8 = v3623;

    // 0x182239d84: mov rdi, r15
    rdi = v2865;

    // 0x182239daa: mov rax, rcx
    rax = v2892;

    // 0x182239dad: imul r9, rcx
    r9 = v3674;

    // 0x182239dc2: sub r13, r15
    r13 = t3;

    // 0x182239dc5: mov rdx, rcx
    rdx = v2892;

    // 0x182239dcf: imul rdx, r13
    rdx = v3716;

    // 0x182239de7: add rdi, r13
    rdi = t4;

    // 0x182239df4: mov r9, r14
    r9 = v3714;

    // 0x182239df7: xor r9, r8
    r9 = v3769;

    // 0x182239dfe: mov rcx, r9
    rcx = v3780;

    // 0x182239e05: mov rdx, r9
    rdx = v3780;

    // 0x182239e19: add rcx, rdi
    rcx = t5;

    // 0x182239e1c: mov r15, rcx
    r15 = v3811;

    // 0x182239e30: mov r8, r14
    r8 = v3714;

    // 0x182239e33: xor r8, rdi
    r8 = v3832;

    // 0x182239e3a: mov rcx, r8
    rcx = v3843;

    // 0x182239e48: mov rbx, r8
    rbx = v3843;

    // 0x182239e5c: mov r10, r14
    r10 = v3714;

    // 0x182239e5f: xor r10, r9
    r10 = v3883;

    // 0x182239e66: mov rcx, r10
    rcx = v3894;

    // 0x182239e6d: mov r11, r10
    r11 = v3894;

    // 0x182239e85: imul r15, rax
    r15 = v3819;

    // 0x182239ed0: mov r10, r14
    r10 = v3714;

    // 0x182239ed3: xor r10, r9
    r10 = v4030;

    // 0x182239eda: mov rcx, r10
    rcx = v4041;

    // 0x182239ee1: mov r11, r10
    r11 = v4041;

    // 0x182239ee8: shr r11, cl
    r11 = v4056;

    // 0x182239f1c: mov r10, r14
    r10 = v3714;

    // 0x182239f1f: xor r10, r9
    r10 = v4123;

    // 0x182239f26: mov rcx, r10
    rcx = v4134;

    // 0x182239f2d: mov r11, r10
    r11 = v4134;

    // 0x182239f74: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2807;

    // 0x182239f78: mov rdx, rbx
    rdx = v4243;

    // 0x182239f82: mov rcx, rdx
    rcx = v4254;

    // 0x182239f89: mov r8, rdx
    r8 = v4254;

    // 0x182239fa0: mov r11, rbx
    r11 = v4243;

    // 0x182239faa: mov rcx, r11
    rcx = v4301;

    // 0x182239fb1: mov rdx, r11
    rdx = v4301;

    // 0x182239fd3: mov r10, rbx
    r10 = v4243;

    // 0x182239fdd: mov rcx, r10
    rcx = v4363;

    // 0x182239fe4: mov r11, r10
    r11 = v4363;

    // 0x182239ffb: mov r13, rax
    r13 = v4394;

    // 0x18223a019: mov r11, rax
    r11 = v4434;

    // 0x18223a02a: mov r9, rbx
    r9 = v4243;

    // 0x18223a034: mov rcx, r9
    rcx = v4465;

    // 0x18223a03b: mov r10, r9
    r10 = v4465;

    // 0x18223a05c: mov r10, rax
    r10 = v4514;

    // 0x18223a07d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3290;

    // 0x18223a095: sub r9, rdi
    r9 = v4593;

    // 0x18223a098: imul r9, rax
    r9 = v4595;

    // 0x18223a09c: mov rcx, r11
    rcx = v4441;

    // 0x18223a0b0: mov r10, rax
    r10 = v4627;

    // 0x18223a0c1: mov r8, rbx
    r8 = v4243;

    // 0x18223a0cb: mov rcx, r8
    rcx = v4658;

    // 0x18223a0d2: mov r15, r8
    r15 = v4658;

    // 0x18223a0e6: add r9, rdi
    r9 = v4603;

    // 0x18223a0e9: mov rax, r15
    rax = v4698;

    // 0x18223a106: mov rdi, r14
    rdi = v3714;

    // 0x18223a109: xor rdi, rax
    rdi = v4733;

    // 0x18223a110: mov rcx, rdi
    rcx = v4744;

    // 0x18223a117: mov rdx, rdi
    rdx = v4744;

    // 0x18223a125: add r11, r9
    r11 = v4705;

    // 0x18223a139: mov r8, r14
    r8 = v3714;

    // 0x18223a13c: xor r8, rdi
    r8 = v4796;

    // 0x18223a143: mov rcx, r8
    rcx = v4807;

    // 0x18223a14a: mov rax, r8
    rax = v4807;

    // 0x18223a168: mov r8, r14
    r8 = v3714;

    // 0x18223a16b: xor r8, rdi
    r8 = v4854;

    // 0x18223a172: mov rcx, r8
    rcx = v4865;

    // 0x18223a179: mov r9, r8
    r9 = v4865;

    // 0x18223a190: mov rdx, rcx
    rdx = v4896;

    // 0x18223a1b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3367;

    // 0x18223a1cf: imul rbx, rcx
    rbx = v4967;

    // 0x18223a1d3: mov rcx, rdx
    rcx = v4903;

    // 0x18223a1e9: mov r9, r14
    r9 = v3714;

    // 0x18223a1f0: xor r14, rdi
    r14 = v5010;

    // 0x18223a1f7: mov rcx, r14
    rcx = v5032;

    // 0x18223a1fe: mov r8, r14
    r8 = v5032;

    // 0x18223a224: mov r10, rcx
    r10 = v5095;

    // 0x18223a231: xor r9, rdi
    r9 = v5099;

    // 0x18223a238: mov rcx, r9
    rcx = v5108;

    // 0x18223a23f: mov r8, r9
    r8 = v5108;

    // 0x18223a27a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2911;

    // 0x18223a281: mov rdi, r10
    rdi = v5203;

    // 0x18223a284: xor rdi, rdx
    rdi = t6;

    // 0x18223a287: imul rdi, rdx
    rdi = t7;

    // 0x18223a28b: mov rcx, rdi
    rcx = v5214;

    // 0x18223a28e: shr rcx, 0x3c
    rcx = t8;

    // 0x18223a292: mov rax, rdi
    rax = v5214;

    // 0x18223a295: shr rax, 0x20
    rax = t9;

    // 0x18223a299: shr rax, cl
    rax = t10;

    // 0x18223a2a6: mov r13, r10
    r13 = v5203;

    // 0x18223a2a9: xor r13, r8
    r13 = t11;

    // 0x18223a2ac: imul r13, r8
    r13 = t12;

    // 0x18223a2b0: mov rcx, r13
    rcx = v5254;

    // 0x18223a2b3: shr rcx, 0x3c
    rcx = t13;

    // 0x18223a2b7: mov r14, r13
    r14 = v5254;

    // 0x18223a2ba: shr r14, 0x20
    r14 = t14;

    // 0x18223a2be: shr r14, cl
    r14 = t15;

    // 0x18223a2c1: xor rax, rdi
    rax = t16;

    // 0x18223a2c4: imul rax, rdx
    rax = t17;

    // 0x18223a2c8: xor r14, r13
    r14 = t18;

    // 0x18223a2cb: imul r14, r8
    r14 = t19;

    // 0x18223a2cf: xor r14, rax
    r14 = t20;

    // 0x18223a2dc: xor rdi, r14
    rdi = t21;

    // 0x18223a2e9: mov r8, r10
    r8 = v5203;

    // 0x18223a2ec: xor r8, rdx
    r8 = t22;

    // 0x18223a2ef: imul r8, rdx
    r8 = t23;

    // 0x18223a2f3: mov rcx, r8
    rcx = v5332;

    // 0x18223a2f6: shr rcx, 0x3c
    rcx = t24;

    // 0x18223a2fa: mov r14, r8
    r14 = v5332;

    // 0x18223a2fd: shr r14, 0x20
    r14 = t25;

    // 0x18223a301: shr r14, cl
    r14 = t26;

    // 0x18223a304: xor r14, r8
    r14 = t27;

    // 0x18223a307: imul r14, rdx
    r14 = t28;

    // 0x18223a30b: xor r14, rax
    r14 = t29;

    // 0x18223a318: xor rcx, r14
    rcx = t30;

    // 0x18223a320: mov r8, qword ptr [rbp - 0x90]
    r8 = v2892;

    // 0x18223a332: lea rdx, [rbx + r9]
    rdx = v4988;

    // 0x18223a346: imul rsi, r14
    rsi = v5426;

    // 0x18223a34a: or rcx, rdi
    rcx = t31;

    // 0x18223a34d: sete dil
    rdi = t32;

    // 0x18223a351: and dil, r8b
    rdi = t33;

    // 0x18223a35e: mov r14, r10
    r14 = v5203;

    // 0x18223a361: xor r14, r8
    r14 = t34;

    // 0x18223a364: imul r14, r8
    r14 = t35;

    // 0x18223a368: mov rcx, r14
    rcx = v5465;

    // 0x18223a36b: shr rcx, 0x3c
    rcx = t36;

    // 0x18223a36f: mov r13, r14
    r13 = v5465;

    // 0x18223a372: shr r13, 0x20
    r13 = t37;

    // 0x18223a376: shr r13, cl
    r13 = t38;

    // 0x18223a379: xor r13, r14
    r13 = t39;

    // 0x18223a37c: imul r13, r8
    r13 = t40;

    // 0x18223a380: xor r13, rax
    r13 = t41;

    // 0x18223a393: sete r14b
    r14 = t42;

    // 0x18223a397: movzx ecx, dil
    rcx = t43;

    // 0x18223a39b: and r14d, ecx
    r14 = t44;

    // 0x18223a3a8: xor r10, rdi
    r10 = t45;

    // 0x18223a3ab: imul r10, rdi
    r10 = t46;

    // 0x18223a3af: mov rcx, r10
    rcx = v5552;

    // 0x18223a3b2: shr rcx, 0x3c
    rcx = t47;

    // 0x18223a3b6: mov r8, r10
    r8 = v5552;

    // 0x18223a3b9: shr r8, 0x20
    r8 = t48;

    // 0x18223a3bd: shr r8, cl
    r8 = t49;

    // 0x18223a3c0: xor r8, r10
    r8 = t50;

    // 0x18223a3c3: imul r8, rdi
    r8 = t51;

    // 0x18223a3c7: xor r8, rax
    r8 = t52;

    // 0x18223a3ca: sub r8, r11
    r8 = t53;

    // 0x18223a3cd: sub r8, rbx
    r8 = t54;

    // 0x18223a3d0: sub r8, r9
    r8 = v5607;

    // 0x18223a3d3: sub r8, rsi
    r8 = t55;

    // 0x18223a3e0: add rcx, r8
    rcx = t56;

    // 0x18223a3f7: imul rcx, r14
    rcx = t57;

    // 0x18223a3fb: add r13, rcx
    r13 = t58;

    // 0x18223a402: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2833;

    // 0x18223a409: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x18223a40d: sub rax, r10
    rax = t59;

    // 0x18223a410: mov rcx, r14
    rcx = v5536;

    // 0x18223a413: or rcx, qword ptr [rbp - 0x10]
    rcx = t60;

    // 0x18223a41f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4514;

    // 0x18223a438: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3737;

    // 0x18223a43f: mov rdx, qword ptr [rdx + rsi]
    rdx = v3133;

    // 0x18223a443: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3945;

    // 0x18223a44e: setne r8b
    r8 = t61;

    // 0x18223a45e: mov r9, qword ptr [rbp - 0x88]
    r9 = v4575;

    // 0x18223a46f: or r8b, r11b
    r8 = t61;

    // 0x18223a484: or rdi, rcx
    rdi = t62;

    // 0x18223a487: imul rdi, rax
    rdi = t63;

    // 0x18223a48b: add rdi, r10
    rdi = t64;

    // 0x18223a48e: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18223a49e: mov dil, byte ptr [rbp - 1]
    rdi = t65;

    // 0x18223a4a5: or dil, r11b
    rdi = t65;

    // 0x18223a4b4: mov r11, qword ptr [rbp - 0x68]
    r11 = v4627;

    // 0x18223a4c1: mov r10, qword ptr [rbp - 0x100]
    r10 = v2850;

    // 0x18223a4c8: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2894;

    // 0x18223a4cf: sub r10, r8
    r10 = t66;

    // 0x18223a4d2: mov rax, qword ptr [rbp - 0x38]
    rax = v5139;

    // 0x18223a4dc: sub rsi, r8
    rsi = t67;

    // 0x18223a4df: add r8, r10
    r8 = v5909;

    // 0x18223a4e2: sub rsi, r10
    rsi = v5932;

    // 0x18223a4e5: imul rsi, rcx
    rsi = t68;

    // 0x18223a4e9: add rsi, r8
    rsi = t69;

    // 0x18223a4f1: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2924;

    // 0x18223a4f8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3714;

    // 0x18223a4fc: sub r8, rsi
    r8 = v5979;

    // 0x18223a503: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3225;

    // 0x18223a50a: sub r10, rsi
    r10 = v5995;

    // 0x18223a50d: add rsi, r8
    rsi = v5991;

    // 0x18223a510: sub r10, r8
    r10 = v5997;

    // 0x18223a513: imul r10, rcx
    r10 = t70;

    // 0x18223a517: add r10, rsi
    r10 = v6021;

    // 0x18223a522: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2820;

    // 0x18223a529: mov r8, qword ptr [rbp - 0x108]
    r8 = v2937;

    // 0x18223a530: sub r8, rsi
    r8 = t71;

    // 0x18223a537: sub rdx, rsi
    rdx = t72;

    // 0x18223a53a: add rsi, r8
    rsi = v6044;

    // 0x18223a53d: sub rdx, r8
    rdx = v6060;

    // 0x18223a540: imul rdx, rcx
    rdx = t73;

    // 0x18223a544: add rdx, rsi
    rdx = t74;

    // 0x18223a54f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3133;

    // 0x18223a556: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2950;

    // 0x18223a55d: sub rdx, rsi
    rdx = v6107;

    // 0x18223a560: imul rdx, rcx
    rdx = t75;

    // 0x18223a564: add rdx, rsi
    rdx = v6119;

    // 0x18223a56f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3960;

    // 0x18223a58a: mov rsi, rdx
    rsi = v6162;

    // 0x18223a59e: add rdx, rcx
    rdx = v6174;

    // 0x18223a5b3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4536;

    // 0x18223a5d6: add rdx, rsi
    rdx = v6219;

    // 0x18223a5d9: imul rdx, r9
    rdx = v6221;

    // 0x18223a5f1: sub rsi, rdi
    rsi = v6233;

    // 0x18223a601: imul r8, qword ptr [rbp - 0x18]
    r8 = v6265;

    // 0x18223a61a: sub rsi, r9
    rsi = v6277;

    // 0x18223a62a: imul r10, qword ptr [rbp - 0x10]
    r10 = v6309;

    // 0x18223a63f: imul r11, r14
    r11 = t76;

    // 0x18223a643: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3186;

    // 0x18223a64d: add rcx, rdi
    rcx = v6351;

    // 0x18223a653: add rcx, r9
    rcx = v6367;

    // 0x18223a659: add rcx, r11
    rcx = t77;

    // 0x18223a666: add rdx, rcx
    rdx = t78;

    // 0x18223a669: add rdx, r13
    rdx = t79;

    // 0x18223a673: pop rbp
    rbp = v2057;

    // 0x18221b1c9: mov rsp, r12
    rsp = v5833;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v5825;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v5960;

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
    rcx = v6025;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6088;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6123;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6497;

    // 0x18005c632: mov rsi, rdx
    rsi = v6451;

    // 0x18005c635: imul rsi, r11
    rsi = t80;

    // 0x18005c639: mov rax, rsi
    rax = v6563;

    // 0x18005c63c: shr rax, 0x20
    rax = t81;

    // 0x18005c640: mov rcx, rsi
    rcx = v6563;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t82;

    // 0x18005c647: shr rax, cl
    rax = t83;

    // 0x18005c64a: xor rax, rsi
    rax = t84;

    // 0x18005c64d: imul rax, r11
    rax = t85;

    // 0x18005c651: xor rax, rdx
    rax = t86;

    // 0x18005c65e: imul rdx, rax
    rdx = t87;

    // 0x18005c66c: xor rcx, rdx
    rcx = t88;

    // 0x18005c67e: imul rax, rdx
    rax = t89;

    // 0x18005c68c: xor rsi, rax
    rsi = t90;

    // 0x18005c68f: mov r11, rcx
    r11 = v6618;

    // 0x18005c697: mov rax, r11
    rax = v6648;

    // 0x18005c69a: mul r10
    rax = t91;
    rdx = t92;

    // 0x18005c69d: div r8
    rax = t93;
    rdx = t94;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee6f = t102;
    *(uint8_t*)0x7fff001fee6e = t103;
    *(uint8_t*)0x7fff001fee6d = t104;
    *(uint8_t*)0x7fff001fee6c = t105;
    *(uint8_t*)0x7fff001fee6b = t106;
    *(uint8_t*)0x7fff001fee6a = t107;
    *(uint8_t*)0x7fff001fee69 = t108;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t109;
    *(uint8_t*)0x7fff001fee76 = t110;
    *(uint8_t*)0x7fff001fee75 = t111;
    *(uint8_t*)0x7fff001fee74 = t112;
    *(uint8_t*)0x7fff001fee73 = t113;
    *(uint8_t*)0x7fff001fee72 = t114;
    *(uint8_t*)0x7fff001fee71 = t115;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t116;
    *(uint8_t*)0x7fff001fee7e = t117;
    *(uint8_t*)0x7fff001fee7d = t118;
    *(uint8_t*)0x7fff001fee7c = t119;
    *(uint8_t*)0x7fff001fee7b = t120;
    *(uint8_t*)0x7fff001fee7a = t121;
    *(uint8_t*)0x7fff001fee79 = t122;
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
    *(uint8_t*)0x7fff001fee97 = t123;
    *(uint8_t*)0x7fff001fee96 = t124;
    *(uint8_t*)0x7fff001fee95 = t125;
    *(uint8_t*)0x7fff001fee94 = t126;
    *(uint8_t*)0x7fff001fee93 = t127;
    *(uint8_t*)0x7fff001fee92 = t128;
    *(uint8_t*)0x7fff001fee91 = t129;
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
    *(uint8_t*)0x7fff001feeaf = t130;
    *(uint8_t*)0x7fff001feeae = t131;
    *(uint8_t*)0x7fff001feead = t132;
    *(uint8_t*)0x7fff001feeac = t133;
    *(uint8_t*)0x7fff001feeab = t134;
    *(uint8_t*)0x7fff001feeaa = t135;
    *(uint8_t*)0x7fff001feea9 = t136;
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
    *(uint8_t*)0x7fff001fef1f = t137;
    *(uint8_t*)0x7fff001fef1e = t138;
    *(uint8_t*)0x7fff001fef1d = t139;
    *(uint8_t*)0x7fff001fef1c = t140;
    *(uint8_t*)0x7fff001fef1b = t141;
    *(uint8_t*)0x7fff001fef1a = t142;
    *(uint8_t*)0x7fff001fef19 = t143;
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
    *(uint8_t*)0x7fff001fef5f = t144;
    *(uint8_t*)0x7fff001fef5e = t145;
    *(uint8_t*)0x7fff001fef5d = t146;
    *(uint8_t*)0x7fff001fef5c = t147;
    *(uint8_t*)0x7fff001fef5b = t148;
    *(uint8_t*)0x7fff001fef5a = t149;
    *(uint8_t*)0x7fff001fef59 = t150;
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
    *(uint8_t*)0x7fff001fef77 = t151;
    *(uint8_t*)0x7fff001fef76 = t152;
    *(uint8_t*)0x7fff001fef75 = t153;
    *(uint8_t*)0x7fff001fef74 = t154;
    *(uint8_t*)0x7fff001fef73 = t155;
    *(uint8_t*)0x7fff001fef72 = t156;
    *(uint8_t*)0x7fff001fef71 = t157;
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
    *(uint8_t*)0x7fff001fefa7 = t158;
    *(uint8_t*)0x7fff001fefa6 = t159;
    *(uint8_t*)0x7fff001fefa5 = t160;
    *(uint8_t*)0x7fff001fefa4 = t161;
    *(uint8_t*)0x7fff001fefa3 = t162;
    *(uint8_t*)0x7fff001fefa2 = t163;
    *(uint8_t*)0x7fff001fefa1 = t164;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t165;
    *(uint8_t*)0x7fff001fefae = t166;
    *(uint8_t*)0x7fff001fefad = t167;
    *(uint8_t*)0x7fff001fefac = t168;
    *(uint8_t*)0x7fff001fefab = t169;
    *(uint8_t*)0x7fff001fefaa = t170;
    *(uint8_t*)0x7fff001fefa9 = t171;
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
    *(uint8_t*)0x7fff001fee27 = t95;
    *(uint8_t*)0x7fff001fee26 = t96;
    *(uint8_t*)0x7fff001fee25 = t97;
    *(uint8_t*)0x7fff001fee24 = t98;
    *(uint8_t*)0x7fff001fee23 = t99;
    *(uint8_t*)0x7fff001fee22 = t100;
    *(uint8_t*)0x7fff001fee21 = t101;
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

    // 0x18221ea5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18227c5dd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18227c5ee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182239a68: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182239a77: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x45;
    *(uint8_t*)0x7fff001fedee = 0x9a;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0xe1;
    *(uint8_t*)0x7fff001fedeb = 0xbe;
    *(uint8_t*)0x7fff001fedea = 0x1;
    *(uint8_t*)0x7fff001fede9 = 0x5c;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x182239a85: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x182239a8e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t172;
    *(uint8_t*)0x7fff001fed26 = t173;
    *(uint8_t*)0x7fff001fed25 = t174;
    *(uint8_t*)0x7fff001fed24 = t175;
    *(uint8_t*)0x7fff001fed23 = t176;
    *(uint8_t*)0x7fff001fed22 = t177;
    *(uint8_t*)0x7fff001fed21 = t178;
    *(uint64_t*)0x7fff001fed20 = v2820;

    // 0x182239a9a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t179;
    *(uint8_t*)0x7fff001fed56 = t180;
    *(uint8_t*)0x7fff001fed55 = t181;
    *(uint8_t*)0x7fff001fed54 = t182;
    *(uint8_t*)0x7fff001fed53 = t183;
    *(uint8_t*)0x7fff001fed52 = t184;
    *(uint8_t*)0x7fff001fed51 = t185;
    *(uint64_t*)0x7fff001fed50 = v2833;

    // 0x182239ab0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t186;
    *(uint8_t*)0x7fff001fed36 = t187;
    *(uint8_t*)0x7fff001fed35 = t188;
    *(uint8_t*)0x7fff001fed34 = t189;
    *(uint8_t*)0x7fff001fed33 = t190;
    *(uint8_t*)0x7fff001fed32 = t191;
    *(uint8_t*)0x7fff001fed31 = t192;
    *(uint64_t*)0x7fff001fed30 = v2850;

    // 0x182239ad5: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x899d5d440e9c0d8;

    // 0x182239ae3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t193;
    *(uint8_t*)0x7fff001fed46 = t194;
    *(uint8_t*)0x7fff001fed45 = t195;
    *(uint8_t*)0x7fff001fed44 = t196;
    *(uint8_t*)0x7fff001fed43 = t197;
    *(uint8_t*)0x7fff001fed42 = t198;
    *(uint8_t*)0x7fff001fed41 = t199;
    *(uint64_t*)0x7fff001fed40 = v2894;

    // 0x182239af6: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t200;
    *(uint8_t*)0x7fff001fed76 = t201;
    *(uint8_t*)0x7fff001fed75 = t202;
    *(uint8_t*)0x7fff001fed74 = t203;
    *(uint8_t*)0x7fff001fed73 = t204;
    *(uint8_t*)0x7fff001fed72 = t205;
    *(uint8_t*)0x7fff001fed71 = t206;
    *(uint64_t*)0x7fff001fed70 = v2911;

    // 0x182239b05: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t207;
    *(uint8_t*)0x7fff001fed3e = t208;
    *(uint8_t*)0x7fff001fed3d = t209;
    *(uint8_t*)0x7fff001fed3c = t210;
    *(uint8_t*)0x7fff001fed3b = t211;
    *(uint8_t*)0x7fff001fed3a = t212;
    *(uint8_t*)0x7fff001fed39 = t213;
    *(uint64_t*)0x7fff001fed38 = v2924;

    // 0x182239b14: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t214;
    *(uint8_t*)0x7fff001fed2e = t215;
    *(uint8_t*)0x7fff001fed2d = t216;
    *(uint8_t*)0x7fff001fed2c = t217;
    *(uint8_t*)0x7fff001fed2b = t218;
    *(uint8_t*)0x7fff001fed2a = t219;
    *(uint8_t*)0x7fff001fed29 = t220;
    *(uint64_t*)0x7fff001fed28 = v2937;

    // 0x182239b42: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182239b5a: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182239ba7: mov qword ptr [rdi + r15], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3099;

    // 0x182239bc5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xe0;
    *(uint8_t*)0x7fff001fed4e = 0xe6;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint8_t*)0x7fff001fed4c = 0x9c;
    *(uint8_t*)0x7fff001fed4b = 0x72;
    *(uint8_t*)0x7fff001fed4a = 0x18;
    *(uint8_t*)0x7fff001fed49 = 0xc5;
    *(uint64_t*)0x7fff001fed48 = v3133;

    // 0x182239bd3: mov qword ptr [rax + r15], rdi
    *(uint8_t*)0x7 = 0xe0;
    *(uint8_t*)0x6 = 0xe6;
    *(uint8_t*)0x5 = 0x4c;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0x72;
    *(uint8_t*)0x2 = 0x18;
    *(uint8_t*)0x1 = 0xc5;
    *(uint64_t*)0x0 = v3133;

    // 0x182239c1a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x7c;
    *(uint8_t*)0x7fff001fed62 = 0xb;
    *(uint8_t*)0x7fff001fed61 = 0x92;
    *(uint64_t*)0x7fff001fed60 = v3225;

    // 0x182239c3c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x73ad141d42947cb3;

    // 0x182239c3f: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x182239c4f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x73ad141d42947cb4;

    // 0x182239c79: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3290;

    // 0x182239c87: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x512301b7de6ea89b;

    // 0x182239c8a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x182239c9a: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x512301b7de6ea89c;

    // 0x182239ca0: mov qword ptr [rdi + r15], r11
    *(uint8_t*)0x1821d3757 = 0x0;
    *(uint8_t*)0x1821d3756 = 0x0;
    *(uint8_t*)0x1821d3755 = 0x0;
    *(uint8_t*)0x1821d3754 = 0x0;
    *(uint8_t*)0x1821d3753 = 0x7c;
    *(uint8_t*)0x1821d3752 = 0xb;
    *(uint8_t*)0x1821d3751 = 0x92;
    *(uint64_t*)0x1821d3750 = v3233;

    // 0x182239cc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3367;

    // 0x182239d06: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2950;

    // 0x182239d2e: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1821d375f = 0x0;
    *(uint8_t*)0x1821d375e = 0x0;
    *(uint8_t*)0x1821d375d = 0x0;
    *(uint8_t*)0x1821d375c = 0x0;
    *(uint8_t*)0x1821d375b = 0x61;
    *(uint8_t*)0x1821d375a = 0x8c;
    *(uint8_t*)0x1821d3759 = 0x13;
    *(uint64_t*)0x1821d3758 = v3535;

    // 0x182239d8a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v3186;

    // 0x182239dc8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2892;

    // 0x182239dd3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t221;
    *(uint8_t*)0x7fff001fed86 = t222;
    *(uint8_t*)0x7fff001fed85 = t223;
    *(uint8_t*)0x7fff001fed84 = t224;
    *(uint8_t*)0x7fff001fed83 = t225;
    *(uint8_t*)0x7fff001fed82 = t226;
    *(uint8_t*)0x7fff001fed81 = t227;
    *(uint64_t*)0x7fff001fed80 = v3737;

    // 0x182239e41: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x182239e89: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t228;
    *(uint8_t*)0x7fff001fed96 = t229;
    *(uint8_t*)0x7fff001fed95 = t230;
    *(uint8_t*)0x7fff001fed94 = t231;
    *(uint8_t*)0x7fff001fed93 = t232;
    *(uint8_t*)0x7fff001fed92 = t233;
    *(uint8_t*)0x7fff001fed91 = t234;
    *(uint64_t*)0x7fff001fed90 = v3945;

    // 0x182239e93: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0xc3;
    *(uint8_t*)0x7fff001fed7e = 0xfc;
    *(uint8_t*)0x7fff001fed7d = 0xdb;
    *(uint8_t*)0x7fff001fed7c = 0xe1;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0xb3;
    *(uint8_t*)0x7fff001fed79 = 0xc9;
    *(uint64_t*)0x7fff001fed78 = v3960;

    // 0x182239eb9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x26ff4f866d24f479;

    // 0x182239ebf: mov dword ptr [rbp - 0x2c], ebx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint32_t*)0x7fff001fee04 = 0x1;

    // 0x182239f04: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe549834a8a08ce6f;

    // 0x182239f0b: mov dword ptr [rbp - 0x28], r9d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x1;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x182239f3d: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint8_t*)0x7fff001fee10 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x182239f58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3c3a7b0c7ce420b;

    // 0x182239f5e: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint32_t*)0x7fff001fee0c = 0x1;

    // 0x182239f67: mov dword ptr [rbp - 0x1c], edx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x182239ffe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x19;
    *(uint8_t*)0x7fff001fedbe = 0x17;
    *(uint8_t*)0x7fff001fedbd = 0xce;
    *(uint8_t*)0x7fff001fedbc = 0xa3;
    *(uint8_t*)0x7fff001fedbb = 0x5e;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0x8e;
    *(uint64_t*)0x7fff001fedb8 = v4394;

    // 0x18223a01c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0x61;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0x7;
    *(uint8_t*)0x7fff001fedb3 = 0xd3;
    *(uint8_t*)0x7fff001fedb2 = 0x39;
    *(uint8_t*)0x7fff001fedb1 = 0x6f;
    *(uint64_t*)0x7fff001fedb0 = v4434;

    // 0x18223a05f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x18;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0xd;
    *(uint8_t*)0x7fff001fedc4 = 0xc4;
    *(uint8_t*)0x7fff001fedc3 = 0x41;
    *(uint8_t*)0x7fff001fedc2 = 0xfc;
    *(uint8_t*)0x7fff001fedc1 = 0xeb;
    *(uint64_t*)0x7fff001fedc0 = v4514;

    // 0x18223a069: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4536;

    // 0x18223a078: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xec;

    // 0x18223a084: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4575;

    // 0x18223a0b3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4627;

    // 0x18223a193: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb0;
    *(uint8_t*)0x7fff001fedde = 0x9a;
    *(uint8_t*)0x7fff001feddd = 0x95;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0xba;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0xd9;
    *(uint64_t*)0x7fff001fedd8 = v4896;

    // 0x18223a1ae: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xfa;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0xbc;
    *(uint8_t*)0x7fff001fede4 = 0x75;
    *(uint8_t*)0x7fff001fede3 = 0x4;
    *(uint8_t*)0x7fff001fede2 = 0x7b;
    *(uint8_t*)0x7fff001fede1 = 0x24;
    *(uint64_t*)0x7fff001fede0 = v4936;

    // 0x18223a1cb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4975;

    // 0x18223a1ec: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3714;

    // 0x18223a24f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5139;

    // 0x18223a32e: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5401;

    // 0x18223a390: cmp r13, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x18223a397: movzx ecx, dil
    *(bytes<0>*)<sym> = t236;
    *(bytes<0>*)<sym> = t237;

    // 0x18223a39b: and r14d, ecx
    *(bytes<0>*)<sym> = t238;

    // 0x18223a495: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t239;
    *(uint8_t*)0x7fff001fee46 = t240;
    *(uint8_t*)0x7fff001fee45 = t241;
    *(uint8_t*)0x7fff001fee44 = t242;
    *(uint8_t*)0x7fff001fee43 = t243;
    *(uint8_t*)0x7fff001fee42 = t244;
    *(uint8_t*)0x7fff001fee41 = t245;
    *(uint64_t*)0x7fff001fee40 = v5671;

    // 0x18223a499: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
    *(uint64_t*)0x7fff001fee70 = v5825;

    // 0x18223a4ec: mov qword ptr [r12 + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = t253;
    *(uint8_t*)0x7fff001feeae = t254;
    *(uint8_t*)0x7fff001feead = t255;
    *(uint8_t*)0x7fff001feeac = t256;
    *(uint8_t*)0x7fff001feeab = t257;
    *(uint8_t*)0x7fff001feeaa = t258;
    *(uint8_t*)0x7fff001feea9 = t259;
    *(uint64_t*)0x7fff001feea8 = v5960;

    // 0x18223a51a: mov qword ptr [r12 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = t260;
    *(uint8_t*)0x7fff001fefa6 = t261;
    *(uint8_t*)0x7fff001fefa5 = t262;
    *(uint8_t*)0x7fff001fefa4 = t263;
    *(uint8_t*)0x7fff001fefa3 = t264;
    *(uint8_t*)0x7fff001fefa2 = t265;
    *(uint8_t*)0x7fff001fefa1 = t266;
    *(uint64_t*)0x7fff001fefa0 = v6025;

    // 0x18223a547: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t267;
    *(uint8_t*)0x7fff001fefae = t268;
    *(uint8_t*)0x7fff001fefad = t269;
    *(uint8_t*)0x7fff001fefac = t270;
    *(uint8_t*)0x7fff001fefab = t271;
    *(uint8_t*)0x7fff001fefaa = t272;
    *(uint8_t*)0x7fff001fefa9 = t273;
    *(uint64_t*)0x7fff001fefa8 = v6088;

    // 0x18223a567: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t274;
    *(uint8_t*)0x7fff001fefce = t275;
    *(uint8_t*)0x7fff001fefcd = t276;
    *(uint8_t*)0x7fff001fefcc = t277;
    *(uint8_t*)0x7fff001fefcb = t278;
    *(uint8_t*)0x7fff001fefca = t279;
    *(uint8_t*)0x7fff001fefc9 = t280;
    *(uint64_t*)0x7fff001fefc8 = v6123;

    // 0x18223a5a1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0x55;
    *(uint8_t*)0x7fff001fefdc = 0x7;
    *(uint8_t*)0x7fff001fefdb = 0xeb;
    *(uint8_t*)0x7fff001fefda = 0x9f;
    *(uint8_t*)0x7fff001fefd9 = 0x2e;
    *(uint64_t*)0x7fff001fefd8 = v6186;

    // 0x18221b1cc: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x18221b1d1;

    // 0x18221b1d9: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xb1;
    *(uint64_t*)0x7fff001feff8 = 0x18221b1de;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t281;
    *(uint8_t*)0x7fff001feff6 = t282;
    *(uint8_t*)0x7fff001feff5 = t283;
    *(uint8_t*)0x7fff001feff4 = t284;
    *(uint8_t*)0x7fff001feff3 = t285;
    *(uint8_t*)0x7fff001feff2 = t286;
    *(uint8_t*)0x7fff001feff1 = t287;
    *(uint64_t*)0x7fff001feff0 = v6487;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t288;
    *(uint8_t*)0x7fff001fefee = t289;
    *(uint8_t*)0x7fff001fefed = t290;
    *(uint8_t*)0x7fff001fefec = t291;
    *(uint8_t*)0x7fff001fefeb = t292;
    *(uint8_t*)0x7fff001fefea = t293;
    *(uint8_t*)0x7fff001fefe9 = t294;
    *(uint64_t*)0x7fff001fefe8 = v6477;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t295;
    *(uint8_t*)0x7fff001fefe6 = t296;
    *(uint8_t*)0x7fff001fefe5 = t297;
    *(uint8_t*)0x7fff001fefe4 = t298;
    *(uint8_t*)0x7fff001fefe3 = t299;
    *(uint8_t*)0x7fff001fefe2 = t300;
    *(uint8_t*)0x7fff001fefe1 = t301;
    *(uint64_t*)0x7fff001fefe0 = v6443;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6499;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t302;
```
