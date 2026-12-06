# Devirtualized pseudocode — chain adll_18221e42e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e42e` |
| seed | `0x689c592c7a8189ef` |
| insns_emulated | `899` |
| expected_insns | `808` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 1062 |
| stmts after lifting | 1861 |
| constant-only writes before fold | 1156 |
| constant-only writes after fold  | 1156 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 532 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xb10e9545e924f33f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3266 - v2805)
    t3 = (v2837 - v3772)
    t4 = (v3774 - v3801)
    t5 = (v3816 + v3808)
    t6 = (v3801 + v3772)
    t7 = (v5179 ^ v5175)
    t8 = (v5181 * v5175)
    t9 = (v5192 >> 0x3c)
   t10 = (v5201 >> 0x20)
   t11 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t12 = (v5210 ^ v5188)
   t13 = (v5227 * v5175)
   t14 = (v5240 ^ v5238)
   t15 = (v5242 * v5238)
   t16 = (v5253 >> 0x3c)
   t17 = (v5262 >> 0x20)
   t18 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
   t19 = (v5271 ^ v5249)
   t20 = (v5278 * v5238)
   t21 = (v5285 ^ v5234)
   t22 = (v5296 ^ v5289)
   t23 = (v5307 ^ v5305)
   t24 = (v5309 * v5305)
   t25 = (v5320 >> 0x3c)
   t26 = (v5329 >> 0x20)
   t27 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t28 = (v5338 ^ v5316)
   t29 = (v5345 * v5305)
   t30 = (v5352 ^ v5234)
   t31 = (v5363 ^ v5356)
   t32 = (v5365 | v5298)
   t33 = concat(0x6dd30803f5ea92, ((v5429 == 1) ? 0x1 : 0x0))
   t34 = (v5435 ^ v5433)
   t35 = (v5437 * v5433)
   t36 = (v5448 >> 0x3c)
   t37 = (v5457 >> 0x20)
   t38 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
   t39 = (v5466 ^ v5444)
   t40 = (v5480 * v5433)
   t41 = (v5487 ^ v5234)
   t42 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
   t43 = (v5177 ^ v5540)
   t44 = (v5542 * v5540)
   t45 = (v5553 >> 0x3c)
   t46 = (v5562 >> 0x20)
   t47 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t48 = (v5571 ^ v5549)
   t49 = (v5587 * v5540)
   t50 = (v5594 ^ v5234)
   t51 = (v5598 - v4703)
   t52 = (v5605 - v4946)
   t53 = (v5637 + v5629)
   t54 = (v5722 - v5720)
   t55 = (v5724 - v5713)
   t56 = (v5740 + v5732)
   t57 = (v5808 - v5806)
   t58 = (v5824 - v5806)
   t59 = (v5826 - v5820)
   t60 = (v5806 + v5848)
   t61 = -(v5848)
   t62 = (v5901 + v5863)
   t63 = (v5933 - v5720)
   t64 = (v5935 - v5926)
   t65 = (v5953 + v5951)
   t66 = (v5999 + v6013)
   t67 = (v6013 - v6029)
   t68 = (v6029 + v6041)
   t69 = (v6053 - v6045)
   t70 = -(v6045)
   t71 = (v6075 + v6099)
   t72 = (v6091 + v6099)
   t73 = -(v6111)
   t74 = (v5995 + v5798)
   t75 = (v6183 - v6175)
   t76 = (v6273 - v6271)
   t77 = (v6271 + v6283)
   t78 = (v6297 - v6287)
   t79 = (v6311 - v6287)
   t80 = (v6333 + v6329)
   t81 = (v6341 + v6329)
   t82 = -(v6357)
   t83 = concat(extract<63:8>(v6021), 0x1)
   t84 = concat(extract<63:8>(v6021), 0x0)
   t85 = (v6940 * v6938)
   t86 = (v6946 >> 0x20)
   t87 = (v6955 >> 0x3c)
   t88 = (v6948 >> (zext<64>(extract<7:0>(v6957)) & 0x3f))
   t89 = (v6964 ^ v6942)
   t90 = (v6971 * v6938)
   t91 = (v6978 ^ v6830)
   t92 = (v6989 * v6982)
   t93 = (v6995 ^ v6991)
   t94 = (v6982 * v7012)
   t95 = (v7018 ^ v7014)
   t96 = (v7037 * v6936)
   t97 = extract<127:64>((zext<?>(v7037) * 0x8d363223))
   t98 = extract<63:0>(bvudiv(concat(v7040, v7039), zext<?>(v6840)))
   t99 = extract<63:0>(bvurem(concat(v7040, v7039), zext<?>(v6840)))
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2820)
  t178 = extract<55:48>(v2820)
  t179 = extract<47:40>(v2820)
  t180 = extract<39:32>(v2820)
  t181 = extract<31:24>(v2820)
  t182 = extract<23:16>(v2820)
  t183 = extract<15:8>(v2820)
  t184 = extract<63:56>(v2833)
  t185 = extract<55:48>(v2833)
  t186 = extract<47:40>(v2833)
  t187 = extract<39:32>(v2833)
  t188 = extract<31:24>(v2833)
  t189 = extract<23:16>(v2833)
  t190 = extract<15:8>(v2833)
  t191 = extract<63:56>(v2949)
  t192 = extract<55:48>(v2949)
  t193 = extract<47:40>(v2949)
  t194 = extract<39:32>(v2949)
  t195 = extract<31:24>(v2949)
  t196 = extract<23:16>(v2949)
  t197 = extract<15:8>(v2949)
  t198 = extract<63:56>(v2962)
  t199 = extract<55:48>(v2962)
  t200 = extract<47:40>(v2962)
  t201 = extract<39:32>(v2962)
  t202 = extract<31:24>(v2962)
  t203 = extract<23:16>(v2962)
  t204 = extract<15:8>(v2962)
  t205 = extract<63:56>(v2975)
  t206 = extract<55:48>(v2975)
  t207 = extract<47:40>(v2975)
  t208 = extract<39:32>(v2975)
  t209 = extract<31:24>(v2975)
  t210 = extract<23:16>(v2975)
  t211 = extract<15:8>(v2975)
  t212 = extract<63:56>(v2988)
  t213 = extract<55:48>(v2988)
  t214 = extract<47:40>(v2988)
  t215 = extract<39:32>(v2988)
  t216 = extract<31:24>(v2988)
  t217 = extract<23:16>(v2988)
  t218 = extract<15:8>(v2988)
  t219 = extract<63:56>(v3001)
  t220 = extract<55:48>(v3001)
  t221 = extract<47:40>(v3001)
  t222 = extract<39:32>(v3001)
  t223 = extract<31:24>(v3001)
  t224 = extract<23:16>(v3001)
  t225 = extract<15:8>(v3001)
  t226 = extract<63:56>(v3014)
  t227 = extract<55:48>(v3014)
  t228 = extract<47:40>(v3014)
  t229 = extract<39:32>(v3014)
  t230 = extract<31:24>(v3014)
  t231 = extract<23:16>(v3014)
  t232 = extract<15:8>(v3014)
  t233 = extract<63:56>(v3040)
  t234 = extract<55:48>(v3040)
  t235 = extract<47:40>(v3040)
  t236 = extract<39:32>(v3040)
  t237 = extract<31:24>(v3040)
  t238 = extract<23:16>(v3040)
  t239 = extract<15:8>(v3040)
  t240 = extract<63:56>(v3053)
  t241 = extract<55:48>(v3053)
  t242 = extract<47:40>(v3053)
  t243 = extract<39:32>(v3053)
  t244 = extract<31:24>(v3053)
  t245 = extract<23:16>(v3053)
  t246 = extract<15:8>(v3053)
  t247 = extract<63:56>(v2805)
  t248 = extract<55:48>(v2805)
  t249 = extract<47:40>(v2805)
  t250 = extract<39:32>(v2805)
  t251 = extract<31:24>(v2805)
  t252 = extract<23:16>(v2805)
  t253 = extract<15:8>(v2805)
  t254 = (v5491 - v5498)
  t255 = extract<63:56>(v5742)
  t256 = extract<55:48>(v5742)
  t257 = extract<47:40>(v5742)
  t258 = extract<39:32>(v5742)
  t259 = extract<31:24>(v5742)
  t260 = extract<23:16>(v5742)
  t261 = extract<15:8>(v5742)
  t262 = extract<63:56>(v5905)
  t263 = extract<55:48>(v5905)
  t264 = extract<47:40>(v5905)
  t265 = extract<39:32>(v5905)
  t266 = extract<31:24>(v5905)
  t267 = extract<23:16>(v5905)
  t268 = extract<15:8>(v5905)
  t269 = extract<63:56>(v6147)
  t270 = extract<55:48>(v6147)
  t271 = extract<47:40>(v6147)
  t272 = extract<39:32>(v6147)
  t273 = extract<31:24>(v6147)
  t274 = extract<23:16>(v6147)
  t275 = extract<15:8>(v6147)
  t276 = extract<63:56>(v6467)
  t277 = extract<55:48>(v6467)
  t278 = extract<47:40>(v6467)
  t279 = extract<39:32>(v6467)
  t280 = extract<31:24>(v6467)
  t281 = extract<23:16>(v6467)
  t282 = extract<15:8>(v6467)
  t283 = extract<63:56>(v6021)
  t284 = extract<55:48>(v6021)
  t285 = extract<47:40>(v6021)
  t286 = extract<39:32>(v6021)
  t287 = extract<31:24>(v6021)
  t288 = extract<23:16>(v6021)
  t289 = extract<15:8>(v6021)
  t290 = extract<63:56>(v6131)
  t291 = extract<55:48>(v6131)
  t292 = extract<47:40>(v6131)
  t293 = extract<39:32>(v6131)
  t294 = extract<31:24>(v6131)
  t295 = extract<23:16>(v6131)
  t296 = extract<15:8>(v6131)
  t297 = extract<63:56>(v6377)
  t298 = extract<55:48>(v6377)
  t299 = extract<47:40>(v6377)
  t300 = extract<39:32>(v6377)
  t301 = extract<31:24>(v6377)
  t302 = extract<23:16>(v6377)
  t303 = extract<15:8>(v6377)
  t304 = extract<63:56>(v6866)
  t305 = extract<55:48>(v6866)
  t306 = extract<47:40>(v6866)
  t307 = extract<39:32>(v6866)
  t308 = extract<31:24>(v6866)
  t309 = extract<23:16>(v6866)
  t310 = extract<15:8>(v6866)
  t311 = extract<63:56>(v6856)
  t312 = extract<55:48>(v6856)
  t313 = extract<47:40>(v6856)
  t314 = extract<39:32>(v6856)
  t315 = extract<31:24>(v6856)
  t316 = extract<23:16>(v6856)
  t317 = extract<15:8>(v6856)
  t318 = extract<63:56>(v6822)
  t319 = extract<55:48>(v6822)
  t320 = extract<47:40>(v6822)
  t321 = extract<39:32>(v6822)
  t322 = extract<31:24>(v6822)
  t323 = extract<23:16>(v6822)
  t324 = extract<15:8>(v6822)
  t325 = (v6878 & v6997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822a4cec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822e247a: mov rbp, rsp
    rbp = v2770;

    // 0x1822e2484: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822e248c: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x1822e249d: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822e24a9: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822e24ae: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1822e24bd: mov rax, rcx
    rax = v2837;

    // 0x1822e24c0: sub rax, rdi
    rax = t1;

    // 0x1822e2516: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2049;

    // 0x1822e251f: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2053;

    // 0x1822e2528: mov rsi, qword ptr [r12 + 0x68]
    rsi = v2050;

    // 0x1822e2534: mov rsi, qword ptr [r12 + 0xd8]
    rsi = v2059;

    // 0x1822e2543: mov rsi, qword ptr [r12 + 0x118]
    rsi = v2058;

    // 0x1822e2552: mov rsi, qword ptr [r12 + 0x130]
    rsi = v2057;

    // 0x1822e255e: mov rsi, qword ptr [r12 + 0x148]
    rsi = v2484;

    // 0x1822e256d: mov rsi, qword ptr [r12 + 0x160]
    rsi = v2048;

    // 0x1822e257c: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x1822e258b: mov r15, qword ptr [r12 + 0x188]
    r15 = v2598;

    // 0x1822e2593: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x1822e25ad: mov r8, rax
    r8 = v3070;

    // 0x1822e25c7: or rsi, r8
    rsi = v3085;

    // 0x1822e25e9: or rdi, rax
    rdi = v3172;

    // 0x1822e2609: mov rax, rcx
    rax = v2837;

    // 0x1822e2631: mov rax, rcx
    rax = v2837;

    // 0x1822e2638: sub rax, r13
    rax = t2;

    // 0x1822e2650: mov rsi, rcx
    rsi = v2837;

    // 0x1822e2656: mov rdi, rsi
    rdi = v3313;

    // 0x1822e2670: mov rbx, r10
    rbx = v3068;

    // 0x1822e2673: add rax, r8
    rax = v3345;

    // 0x1822e26fb: imul rdi, rax
    rdi = v3483;

    // 0x1822e271f: imul r9, r14
    r9 = v3522;

    // 0x1822e2750: mov r14, qword ptr [rbp - 0x18]
    r14 = v2877;

    // 0x1822e2758: add rdi, r10
    rdi = v3588;

    // 0x1822e2768: mov r9, r15
    r9 = v3066;

    // 0x1822e278c: add r9, r10
    r9 = v3641;

    // 0x1822e27ba: imul r8, rax
    r8 = v3693;

    // 0x1822e27e8: add rdi, r9
    rdi = v3748;

    // 0x1822e27f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v2962;

    // 0x1822e27fc: sub rcx, r8
    rcx = t3;

    // 0x1822e27ff: mov rsi, rdx
    rsi = v2943;

    // 0x1822e2817: sub rcx, r13
    rcx = t4;

    // 0x1822e2824: add rsi, rcx
    rsi = t5;

    // 0x1822e282b: add r13, r8
    r13 = t6;

    // 0x1822e282e: add r13, rsi
    r13 = v3830;

    // 0x1822e283b: mov rsi, rdi
    rsi = v3770;

    // 0x1822e283e: mov r8, rdi
    r8 = v3770;

    // 0x1822e2841: xor r8, rdx
    r8 = v3846;

    // 0x1822e2848: mov rcx, r8
    rcx = v3859;

    // 0x1822e284f: mov rdi, r8
    rdi = v3859;

    // 0x1822e2863: mov r10, rsi
    r10 = v3848;

    // 0x1822e2866: mov rbx, rsi
    rbx = v3848;

    // 0x1822e2869: xor r10, r9
    r10 = v3888;

    // 0x1822e2870: mov rcx, r10
    rcx = v3901;

    // 0x1822e2877: mov rsi, r10
    rsi = v3901;

    // 0x1822e28a9: mov r8, rbx
    r8 = v3892;

    // 0x1822e28ac: xor r8, rdi
    r8 = v3969;

    // 0x1822e28b3: mov rcx, r8
    rcx = v3980;

    // 0x1822e28ba: mov r9, r8
    r9 = v3980;

    // 0x1822e28e5: mov r9, rbx
    r9 = v3892;

    // 0x1822e28ef: xor r9, rdi
    r9 = v4036;

    // 0x1822e28f6: mov rcx, r9
    rcx = v4058;

    // 0x1822e28fd: mov r10, r9
    r10 = v4058;

    // 0x1822e2931: mov r9, rbx
    r9 = v3892;

    // 0x1822e2934: xor r9, r8
    r9 = v4130;

    // 0x1822e293b: mov rcx, r9
    rcx = v4141;

    // 0x1822e2942: mov r10, r9
    r10 = v4141;

    // 0x1822e2969: mov r10, rsi
    r10 = v4205;

    // 0x1822e2976: mov r8, r15
    r8 = v3066;

    // 0x1822e2979: xor r8, rsi
    r8 = v4209;

    // 0x1822e2980: mov rcx, r8
    rcx = v4220;

    // 0x1822e2987: mov r9, r8
    r9 = v4220;

    // 0x1822e2994: mov rbx, r10
    rbx = v4249;

    // 0x1822e29af: mov r8, r15
    r8 = v3066;

    // 0x1822e29b2: xor r8, rdi
    r8 = v4280;

    // 0x1822e29b9: mov rcx, r8
    rcx = v4291;

    // 0x1822e29c0: mov rsi, r8
    rsi = v4291;

    // 0x1822e29eb: mov r9, r15
    r9 = v3066;

    // 0x1822e29ee: xor r9, rdi
    r9 = v4347;

    // 0x1822e29f5: mov rcx, r9
    rcx = v4358;

    // 0x1822e29fc: mov r10, r9
    r10 = v4358;

    // 0x1822e2a30: sub rdi, rdx
    rdi = v4427;

    // 0x1822e2a3e: imul rdi, r9
    rdi = v4429;

    // 0x1822e2a54: mov r8, r15
    r8 = v3066;

    // 0x1822e2a57: xor r8, rax
    r8 = v4470;

    // 0x1822e2a5e: mov rcx, r8
    rcx = v4481;

    // 0x1822e2a65: mov r9, r8
    r9 = v4481;

    // 0x1822e2a6c: shr r9, cl
    r9 = v4496;

    // 0x1822e2a93: mov r10, rcx
    r10 = v4544;

    // 0x1822e2aa4: mov r8, r15
    r8 = v3066;

    // 0x1822e2aa7: xor r8, rax
    r8 = v4564;

    // 0x1822e2aae: mov rcx, r8
    rcx = v4575;

    // 0x1822e2ab5: mov r9, r8
    r9 = v4575;

    // 0x1822e2ac9: add rdi, rdx
    rdi = v4450;

    // 0x1822e2af1: mov rdx, r15
    rdx = v3066;

    // 0x1822e2af4: xor rdx, rax
    rdx = v4663;

    // 0x1822e2afb: mov rcx, rdx
    rcx = v4674;

    // 0x1822e2b02: mov rsi, rdx
    rsi = v4674;

    // 0x1822e2b0c: add r12, rdi
    r12 = v4622;

    // 0x1822e2b20: mov rdx, r15
    rdx = v3066;

    // 0x1822e2b23: mov r14, r15
    r14 = v3066;

    // 0x1822e2b26: xor rdx, rax
    rdx = v4722;

    // 0x1822e2b2d: mov rcx, rdx
    rcx = v4735;

    // 0x1822e2b34: mov rdi, rdx
    rdi = v4735;

    // 0x1822e2b55: mov r10, rax
    r10 = v4784;

    // 0x1822e2b69: mov rdx, r15
    rdx = v3066;

    // 0x1822e2b6c: xor rdx, rax
    rdx = v4804;

    // 0x1822e2b73: mov rcx, rdx
    rcx = v4815;

    // 0x1822e2b7a: mov rdi, rdx
    rdi = v4815;

    // 0x1822e2bad: mov r15, r11
    r15 = v2835;

    // 0x1822e2bb4: mov r8, qword ptr [rbp - 0x10]
    r8 = v2907;

    // 0x1822e2bcf: imul rdx, rax
    rdx = v4921;

    // 0x1822e2bd3: mov r9, rdx
    r9 = v4942;

    // 0x1822e2bd6: mov rax, r10
    rax = v4791;

    // 0x1822e2bed: mov rdi, r14
    rdi = v4726;

    // 0x1822e2bf0: xor rdi, rax
    rdi = v4959;

    // 0x1822e2bf7: mov rcx, rdi
    rcx = v4981;

    // 0x1822e2bfe: mov r10, rdi
    r10 = v4981;

    // 0x1822e2c2b: mov r8, rax
    r8 = v5062;

    // 0x1822e2c38: mov r10, r14
    r10 = v4726;

    // 0x1822e2c3b: xor r10, rdi
    r10 = v5066;

    // 0x1822e2c42: mov rcx, r10
    rcx = v5077;

    // 0x1822e2c49: mov rax, r10
    rax = v5077;

    // 0x1822e2c59: mov rbx, r8
    rbx = v5108;

    // 0x1822e2c70: mov r8, r9
    r8 = v4946;

    // 0x1822e2c81: mov r9, qword ptr [rbp - 0x60]
    r9 = v3014;

    // 0x1822e2c85: mov rsi, r9
    rsi = v5177;

    // 0x1822e2c88: xor rsi, rdx
    rsi = t7;

    // 0x1822e2c8b: imul rsi, rdx
    rsi = t8;

    // 0x1822e2c8f: mov rcx, rsi
    rcx = v5188;

    // 0x1822e2c92: shr rcx, 0x3c
    rcx = t9;

    // 0x1822e2c96: mov r11, rsi
    r11 = v5188;

    // 0x1822e2c99: shr r11, 0x20
    r11 = t10;

    // 0x1822e2c9d: shr r11, cl
    r11 = t11;

    // 0x1822e2cad: xor r11, rsi
    r11 = t12;

    // 0x1822e2cb0: imul r11, rdx
    r11 = t13;

    // 0x1822e2cbe: mov rdx, r9
    rdx = v5177;

    // 0x1822e2cc1: xor rdx, rax
    rdx = t14;

    // 0x1822e2cc4: imul rdx, rax
    rdx = t15;

    // 0x1822e2cc8: mov rcx, rdx
    rcx = v5249;

    // 0x1822e2ccb: shr rcx, 0x3c
    rcx = t16;

    // 0x1822e2ccf: mov rsi, rdx
    rsi = v5249;

    // 0x1822e2cd2: shr rsi, 0x20
    rsi = t17;

    // 0x1822e2cd6: shr rsi, cl
    rsi = t18;

    // 0x1822e2cd9: xor rsi, rdx
    rsi = t19;

    // 0x1822e2cdc: imul rsi, rax
    rsi = t20;

    // 0x1822e2ce0: xor rsi, r11
    rsi = t21;

    // 0x1822e2ced: xor r14, rsi
    r14 = t22;

    // 0x1822e2cfa: mov rsi, r9
    rsi = v5177;

    // 0x1822e2cfd: xor rsi, rax
    rsi = t23;

    // 0x1822e2d00: imul rsi, rax
    rsi = t24;

    // 0x1822e2d04: mov rcx, rsi
    rcx = v5316;

    // 0x1822e2d07: shr rcx, 0x3c
    rcx = t25;

    // 0x1822e2d0b: mov rdi, rsi
    rdi = v5316;

    // 0x1822e2d0e: shr rdi, 0x20
    rdi = t26;

    // 0x1822e2d12: shr rdi, cl
    rdi = t27;

    // 0x1822e2d15: xor rdi, rsi
    rdi = t28;

    // 0x1822e2d18: imul rdi, rax
    rdi = t29;

    // 0x1822e2d1c: xor rdi, r11
    rdi = t30;

    // 0x1822e2d29: xor rcx, rdi
    rcx = t31;

    // 0x1822e2d30: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2877;

    // 0x1822e2d39: lea rdi, [r8 + r10]
    rdi = v5162;

    // 0x1822e2d58: or rcx, r14
    rcx = t32;

    // 0x1822e2d5b: sete r8b
    r8 = t33;

    // 0x1822e2d69: mov r15, r9
    r15 = v5177;

    // 0x1822e2d6c: xor r15, rax
    r15 = t34;

    // 0x1822e2d6f: imul r15, rax
    r15 = t35;

    // 0x1822e2d73: mov rcx, r15
    rcx = v5444;

    // 0x1822e2d76: shr rcx, 0x3c
    rcx = t36;

    // 0x1822e2d7a: mov rbx, r15
    rbx = v5444;

    // 0x1822e2d7d: shr rbx, 0x20
    rbx = t37;

    // 0x1822e2d81: shr rbx, cl
    rbx = t38;

    // 0x1822e2d87: xor rbx, r15
    rbx = t39;

    // 0x1822e2d8a: imul rbx, rax
    rbx = t40;

    // 0x1822e2d8e: xor rbx, r11
    rbx = t41;

    // 0x1822e2da0: mov rax, qword ptr [rbp - 0x28]
    rax = v3784;

    // 0x1822e2da4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2962;

    // 0x1822e2da8: mov rax, qword ptr [rax + rcx]
    rax = v3258;

    // 0x1822e2dbe: sete dl
    rdx = t42;

    // 0x1822e2dc1: mov r14, rdx
    r14 = v5536;

    // 0x1822e2dce: xor r9, r13
    r9 = t43;

    // 0x1822e2dd1: imul r9, r13
    r9 = t44;

    // 0x1822e2dd5: mov rcx, r9
    rcx = v5549;

    // 0x1822e2dd8: shr rcx, 0x3c
    rcx = t45;

    // 0x1822e2ddc: mov rax, r9
    rax = v5549;

    // 0x1822e2ddf: shr rax, 0x20
    rax = t46;

    // 0x1822e2de3: shr rax, cl
    rax = t47;

    // 0x1822e2ded: xor rax, r9
    rax = t48;

    // 0x1822e2df0: imul rax, r13
    rax = t49;

    // 0x1822e2df4: xor rax, r11
    rax = t50;

    // 0x1822e2df7: sub rax, r12
    rax = t51;

    // 0x1822e2dfa: sub rax, qword ptr [rbp - 0x68]
    rax = t52;

    // 0x1822e2dfe: sub rax, r10
    rax = v5613;

    // 0x1822e2e01: sub rax, rsi
    rax = v5621;

    // 0x1822e2e0e: add rcx, rax
    rcx = t53;

    // 0x1822e2e15: add rdi, rsi
    rdi = v5647;

    // 0x1822e2e29: mov r13, r14
    r13 = v5580;

    // 0x1822e2e30: add rax, rcx
    rax = v5665;

    // 0x1822e2e41: mov r8, qword ptr [rbp - 0x48]
    r8 = v2835;

    // 0x1822e2e48: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3027;

    // 0x1822e2e4f: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1822e2e53: sub rax, r14
    rax = t54;

    // 0x1822e2e56: sub rax, rcx
    rax = t55;

    // 0x1822e2e63: add rdx, rax
    rdx = t56;

    // 0x1822e2e77: or r9, qword ptr [rbp - 0xb8]
    r9 = v3432;

    // 0x1822e2e8e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2807;

    // 0x1822e2e95: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2988;

    // 0x1822e2e9c: sub rdx, rsi
    rdx = t57;

    // 0x1822e2e9f: mov r15, qword ptr [rbp - 0x88]
    r15 = v4437;

    // 0x1822e2ea6: imul rdx, r15
    rdx = v5810;

    // 0x1822e2eaa: mov r12, qword ptr [rbp - 0x40]
    r12 = v2949;

    // 0x1822e2eae: sub r12, rsi
    r12 = t58;

    // 0x1822e2eb1: sub r12, rdx
    r12 = t59;

    // 0x1822e2eb4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4544;

    // 0x1822e2ebc: add r12, rdx
    r12 = v5820;

    // 0x1822e2ebf: or r13, qword ptr [rbp - 0x10]
    r13 = v5407;

    // 0x1822e2ec3: add rsi, r12
    rsi = t60;

    // 0x1822e2ec6: mov r11, qword ptr [rbp - 0x58]
    r11 = v4929;

    // 0x1822e2eca: mov r10, r11
    r10 = v5871;

    // 0x1822e2ecd: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5108;

    // 0x1822e2ed1: or r10, rdx
    r10 = v5873;

    // 0x1822e2ed4: mov rcx, r13
    rcx = v5856;

    // 0x1822e2ed7: or rcx, r10
    rcx = v5877;

    // 0x1822e2eda: neg r12
    r12 = t61;

    // 0x1822e2edd: imul r12, rcx
    r12 = v5893;

    // 0x1822e2ee1: add r12, rsi
    r12 = t62;

    // 0x1822e2ef5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2833;

    // 0x1822e2efc: sub rcx, r14
    rcx = t63;

    // 0x1822e2eff: sub rcx, rsi
    rcx = t64;

    // 0x1822e2f02: mov r8, rcx
    r8 = v5943;

    // 0x1822e2f0f: add rcx, r8
    rcx = t65;

    // 0x1822e2f12: or r9, r11
    r9 = v5871;

    // 0x1822e2f15: mov r11, rdi
    r11 = v5842;

    // 0x1822e2f18: or r9, rdi
    r9 = v5963;

    // 0x1822e2f1b: or r9, r13
    r9 = v5972;

    // 0x1822e2f1e: or r9, rdx
    r9 = v5979;

    // 0x1822e2f21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5742;

    // 0x1822e2f25: imul rdx, r9
    rdx = v5993;

    // 0x1822e2f29: imul rcx, r9
    rcx = v5955;

    // 0x1822e2f3d: add rcx, r8
    rcx = t66;

    // 0x1822e2f40: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3001;

    // 0x1822e2f47: sub r8, r9
    r8 = t67;

    // 0x1822e2f4a: mov rdi, r15
    rdi = v5818;

    // 0x1822e2f4d: imul r8, r15
    r8 = v6031;

    // 0x1822e2f51: add r9, r8
    r9 = t68;

    // 0x1822e2f54: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2975;

    // 0x1822e2f5b: sub r12, r9
    r12 = t69;

    // 0x1822e2f62: sub rbx, r9
    rbx = t70;

    // 0x1822e2f65: add r9, r12
    r9 = v6045;

    // 0x1822e2f68: sub rbx, r12
    rbx = v6067;

    // 0x1822e2f6b: add r12, r8
    r12 = v6041;

    // 0x1822e2f6e: imul rbx, r10
    rbx = v6083;

    // 0x1822e2f72: add r9, rbx
    r9 = t71;

    // 0x1822e2f75: add r12, rbx
    r12 = t72;

    // 0x1822e2f78: neg r12
    r12 = t73;

    // 0x1822e2f7f: add r12, r9
    r12 = v6103;

    // 0x1822e2f82: add rdx, rax
    rdx = t74;

    // 0x1822e2f85: mov r15, rdx
    r15 = v6139;

    // 0x1822e2f88: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3892;

    // 0x1822e2f8f: sub rax, rsi
    rax = v5798;

    // 0x1822e2f92: imul rax, rdi
    rax = v6151;

    // 0x1822e2f96: mov r8, rdi
    r8 = v6039;

    // 0x1822e2f99: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3374;

    // 0x1822e2fa0: sub rdi, rsi
    rdi = v6165;

    // 0x1822e2fa3: add rsi, rax
    rsi = v6159;

    // 0x1822e2fa6: mov r9, qword ptr [rbp - 0x100]
    r9 = v3040;

    // 0x1822e2fad: sub r9, rsi
    r9 = t75;

    // 0x1822e2fb4: add rsi, r9
    rsi = v6175;

    // 0x1822e2fba: sub rdi, r9
    rdi = v6205;

    // 0x1822e2fbd: add r9, rax
    r9 = v6159;

    // 0x1822e2fc0: imul rdi, r10
    rdi = v6213;

    // 0x1822e2fd1: add r9, rsi
    r9 = v6233;

    // 0x1822e2fd4: mov rsi, r9
    rsi = v6261;

    // 0x1822e2fd7: mov rax, qword ptr [rbp - 0x110]
    rax = v2820;

    // 0x1822e2fde: mov r9, qword ptr [rbp - 0x60]
    r9 = v3014;

    // 0x1822e2fe2: sub r9, rax
    r9 = t76;

    // 0x1822e2fe5: imul r9, r8
    r9 = v6275;

    // 0x1822e2fe9: add rax, r9
    rax = t77;

    // 0x1822e2fec: mov rbx, r9
    rbx = v6283;

    // 0x1822e2fef: mov r9, qword ptr [rbp - 0x108]
    r9 = v3053;

    // 0x1822e2ff6: sub r9, rax
    r9 = t78;

    // 0x1822e2ffd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5519;

    // 0x1822e3001: sub rdx, rax
    rdx = t79;

    // 0x1822e3004: sub rdx, r9
    rdx = v6313;

    // 0x1822e3007: imul rdx, r10
    rdx = v6321;

    // 0x1822e300b: add rax, r9
    rax = v6287;

    // 0x1822e300e: add r9, rbx
    r9 = v6295;

    // 0x1822e3011: add rax, rdx
    rax = t80;

    // 0x1822e3014: add r9, rdx
    r9 = t81;

    // 0x1822e3017: neg r9
    r9 = t82;

    // 0x1822e301e: add r9, rax
    r9 = v6349;

    // 0x1822e302f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4726;

    // 0x1822e3043: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5044;

    // 0x1822e3051: mov r10, qword ptr [rbp - 0x30]
    r10 = v5761;

    // 0x1822e305f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1822e3066: mov r14, qword ptr [rbp - 0x38]
    r14 = v5690;

    // 0x1822e3071: mov r15, qword ptr [rbp - 0x40]
    r15 = v5905;

    // 0x1822e308f: mov r12, rdi
    r12 = v6441;

    // 0x1822e3092: setne cl
    rcx = t83;

    // 0x1822e3095: or cl, bl
    rcx = t83;

    // 0x1822e3097: and cl, r10b
    rcx = t84;

    // 0x1822e309d: or rcx, r13
    rcx = v5856;

    // 0x1822e30b1: add rdx, rcx
    rdx = v6557;

    // 0x1822e30c5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4249;

    // 0x1822e30e8: add rcx, rdx
    rcx = v6598;

    // 0x1822e30eb: imul rcx, r8
    rcx = v6600;

    // 0x1822e3103: sub rdx, rsi
    rdx = v6612;

    // 0x1822e3113: imul rdi, qword ptr [rbp - 0x58]
    rdi = v6644;

    // 0x1822e312d: sub rdx, r8
    rdx = v6656;

    // 0x1822e3142: sub rdx, r9
    rdx = v6678;

    // 0x1822e3157: add rax, qword ptr [rbp - 0xe0]
    rax = v3353;

    // 0x1822e3161: add rax, rsi
    rax = v6730;

    // 0x1822e3167: add rax, r8
    rax = v6746;

    // 0x1822e316a: add rax, r9
    rax = v6754;

    // 0x1822e316d: add rax, r10
    rax = v6762;

    // 0x1822e3187: pop rbp
    rbp = v2057;

    // 0x18222443e: mov rsp, r12
    rsp = v6524;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6147;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6467;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6021;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6131;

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
    rcx = v6269;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6377;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6565;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v6876;

    // 0x18005c632: mov rsi, rdx
    rsi = v6830;

    // 0x18005c635: imul rsi, r11
    rsi = t85;

    // 0x18005c639: mov rax, rsi
    rax = v6942;

    // 0x18005c63c: shr rax, 0x20
    rax = t86;

    // 0x18005c640: mov rcx, rsi
    rcx = v6942;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t87;

    // 0x18005c647: shr rax, cl
    rax = t88;

    // 0x18005c64a: xor rax, rsi
    rax = t89;

    // 0x18005c64d: imul rax, r11
    rax = t90;

    // 0x18005c651: xor rax, rdx
    rax = t91;

    // 0x18005c65e: imul rdx, rax
    rdx = t92;

    // 0x18005c66c: xor rcx, rdx
    rcx = t93;

    // 0x18005c67e: imul rax, rdx
    rax = t94;

    // 0x18005c68c: xor rsi, rax
    rsi = t95;

    // 0x18005c68f: mov r11, rcx
    r11 = v6997;

    // 0x18005c697: mov rax, r11
    rax = v7027;

    // 0x18005c69a: mul r10
    rax = t96;
    rdx = t97;

    // 0x18005c69d: div r8
    rax = t98;
    rdx = t99;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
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
    *(uint8_t*)0x7fff001fee6f = t107;
    *(uint8_t*)0x7fff001fee6e = t108;
    *(uint8_t*)0x7fff001fee6d = t109;
    *(uint8_t*)0x7fff001fee6c = t110;
    *(uint8_t*)0x7fff001fee6b = t111;
    *(uint8_t*)0x7fff001fee6a = t112;
    *(uint8_t*)0x7fff001fee69 = t113;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feeaf = t135;
    *(uint8_t*)0x7fff001feeae = t136;
    *(uint8_t*)0x7fff001feead = t137;
    *(uint8_t*)0x7fff001feeac = t138;
    *(uint8_t*)0x7fff001feeab = t139;
    *(uint8_t*)0x7fff001feeaa = t140;
    *(uint8_t*)0x7fff001feea9 = t141;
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
    *(uint8_t*)0x7fff001fef1f = t142;
    *(uint8_t*)0x7fff001fef1e = t143;
    *(uint8_t*)0x7fff001fef1d = t144;
    *(uint8_t*)0x7fff001fef1c = t145;
    *(uint8_t*)0x7fff001fef1b = t146;
    *(uint8_t*)0x7fff001fef1a = t147;
    *(uint8_t*)0x7fff001fef19 = t148;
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
    *(uint8_t*)0x7fff001fef5f = t149;
    *(uint8_t*)0x7fff001fef5e = t150;
    *(uint8_t*)0x7fff001fef5d = t151;
    *(uint8_t*)0x7fff001fef5c = t152;
    *(uint8_t*)0x7fff001fef5b = t153;
    *(uint8_t*)0x7fff001fef5a = t154;
    *(uint8_t*)0x7fff001fef59 = t155;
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
    *(uint8_t*)0x7fff001fef77 = t156;
    *(uint8_t*)0x7fff001fef76 = t157;
    *(uint8_t*)0x7fff001fef75 = t158;
    *(uint8_t*)0x7fff001fef74 = t159;
    *(uint8_t*)0x7fff001fef73 = t160;
    *(uint8_t*)0x7fff001fef72 = t161;
    *(uint8_t*)0x7fff001fef71 = t162;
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
    *(uint8_t*)0x7fff001fefa7 = t163;
    *(uint8_t*)0x7fff001fefa6 = t164;
    *(uint8_t*)0x7fff001fefa5 = t165;
    *(uint8_t*)0x7fff001fefa4 = t166;
    *(uint8_t*)0x7fff001fefa3 = t167;
    *(uint8_t*)0x7fff001fefa2 = t168;
    *(uint8_t*)0x7fff001fefa1 = t169;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t170;
    *(uint8_t*)0x7fff001fefae = t171;
    *(uint8_t*)0x7fff001fefad = t172;
    *(uint8_t*)0x7fff001fefac = t173;
    *(uint8_t*)0x7fff001fefab = t174;
    *(uint8_t*)0x7fff001fefaa = t175;
    *(uint8_t*)0x7fff001fefa9 = t176;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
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

    // 0x18221e445: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822a4cfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822a4d0e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc3;
    *(uint8_t*)0x7fff001fefde = 0x95;
    *(uint8_t*)0x7fff001fefdd = 0x7e;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0x8c;
    *(uint8_t*)0x7fff001fefda = 0xe1;
    *(uint8_t*)0x7fff001fefd9 = 0x2;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822e2479: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822e2488: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1822e2496: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x1822e24a2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t177;
    *(uint8_t*)0x7fff001fed26 = t178;
    *(uint8_t*)0x7fff001fed25 = t179;
    *(uint8_t*)0x7fff001fed24 = t180;
    *(uint8_t*)0x7fff001fed23 = t181;
    *(uint8_t*)0x7fff001fed22 = t182;
    *(uint8_t*)0x7fff001fed21 = t183;
    *(uint64_t*)0x7fff001fed20 = v2820;

    // 0x1822e24c3: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t184;
    *(uint8_t*)0x7fff001fed5e = t185;
    *(uint8_t*)0x7fff001fed5d = t186;
    *(uint8_t*)0x7fff001fed5c = t187;
    *(uint8_t*)0x7fff001fed5b = t188;
    *(uint8_t*)0x7fff001fed5a = t189;
    *(uint8_t*)0x7fff001fed59 = t190;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x1822e24d6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe236449e961ab326;

    // 0x1822e24dd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x1822e24ee: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1bd22e0b173710e8;

    // 0x1822e24f5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x1822e2503: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1bd22e0b173710e7;

    // 0x1822e2509: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1822e251b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t191;
    *(uint8_t*)0x7fff001fedf6 = t192;
    *(uint8_t*)0x7fff001fedf5 = t193;
    *(uint8_t*)0x7fff001fedf4 = t194;
    *(uint8_t*)0x7fff001fedf3 = t195;
    *(uint8_t*)0x7fff001fedf2 = t196;
    *(uint8_t*)0x7fff001fedf1 = t197;
    *(uint64_t*)0x7fff001fedf0 = v2949;

    // 0x1822e2524: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t198;
    *(uint8_t*)0x7fff001fee16 = t199;
    *(uint8_t*)0x7fff001fee15 = t200;
    *(uint8_t*)0x7fff001fee14 = t201;
    *(uint8_t*)0x7fff001fee13 = t202;
    *(uint8_t*)0x7fff001fee12 = t203;
    *(uint8_t*)0x7fff001fee11 = t204;
    *(uint64_t*)0x7fff001fee10 = v2962;

    // 0x1822e252d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t205;
    *(uint8_t*)0x7fff001fed3e = t206;
    *(uint8_t*)0x7fff001fed3d = t207;
    *(uint8_t*)0x7fff001fed3c = t208;
    *(uint8_t*)0x7fff001fed3b = t209;
    *(uint8_t*)0x7fff001fed3a = t210;
    *(uint8_t*)0x7fff001fed39 = t211;
    *(uint64_t*)0x7fff001fed38 = v2975;

    // 0x1822e253c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t212;
    *(uint8_t*)0x7fff001fed66 = t213;
    *(uint8_t*)0x7fff001fed65 = t214;
    *(uint8_t*)0x7fff001fed64 = t215;
    *(uint8_t*)0x7fff001fed63 = t216;
    *(uint8_t*)0x7fff001fed62 = t217;
    *(uint8_t*)0x7fff001fed61 = t218;
    *(uint64_t*)0x7fff001fed60 = v2988;

    // 0x1822e254b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t219;
    *(uint8_t*)0x7fff001fed46 = t220;
    *(uint8_t*)0x7fff001fed45 = t221;
    *(uint8_t*)0x7fff001fed44 = t222;
    *(uint8_t*)0x7fff001fed43 = t223;
    *(uint8_t*)0x7fff001fed42 = t224;
    *(uint8_t*)0x7fff001fed41 = t225;
    *(uint64_t*)0x7fff001fed40 = v3001;

    // 0x1822e255a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t226;
    *(uint8_t*)0x7fff001fedd6 = t227;
    *(uint8_t*)0x7fff001fedd5 = t228;
    *(uint8_t*)0x7fff001fedd4 = t229;
    *(uint8_t*)0x7fff001fedd3 = t230;
    *(uint8_t*)0x7fff001fedd2 = t231;
    *(uint8_t*)0x7fff001fedd1 = t232;
    *(uint64_t*)0x7fff001fedd0 = v3014;

    // 0x1822e2566: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3027;

    // 0x1822e2575: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t233;
    *(uint8_t*)0x7fff001fed36 = t234;
    *(uint8_t*)0x7fff001fed35 = t235;
    *(uint8_t*)0x7fff001fed34 = t236;
    *(uint8_t*)0x7fff001fed33 = t237;
    *(uint8_t*)0x7fff001fed32 = t238;
    *(uint8_t*)0x7fff001fed31 = t239;
    *(uint64_t*)0x7fff001fed30 = v3040;

    // 0x1822e2584: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t240;
    *(uint8_t*)0x7fff001fed2e = t241;
    *(uint8_t*)0x7fff001fed2d = t242;
    *(uint8_t*)0x7fff001fed2c = t243;
    *(uint8_t*)0x7fff001fed2b = t244;
    *(uint8_t*)0x7fff001fed2a = t245;
    *(uint8_t*)0x7fff001fed29 = t246;
    *(uint64_t*)0x7fff001fed28 = v3053;

    // 0x1822e25ba: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822e25ce: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822e2613: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3214;

    // 0x1822e2634: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t247;
    *(uint8_t*)0x7fff001fee06 = t248;
    *(uint8_t*)0x7fff001fee05 = t249;
    *(uint8_t*)0x7fff001fee04 = t250;
    *(uint8_t*)0x7fff001fee03 = t251;
    *(uint8_t*)0x7fff001fee02 = t252;
    *(uint8_t*)0x7fff001fee01 = t253;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1822e263f: mov qword ptr [rax + r13], rsi
    *(uint8_t*)0x7 = 0x34;
    *(uint8_t*)0x6 = 0x17;
    *(uint8_t*)0x5 = 0xb7;
    *(uint8_t*)0x4 = 0x9c;
    *(uint8_t*)0x3 = 0xa9;
    *(uint8_t*)0x2 = 0x11;
    *(uint8_t*)0x1 = 0x9a;
    *(uint64_t*)0x0 = v3258;

    // 0x1822e2690: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x8d;
    *(uint8_t*)0x7fff001fed6a = 0x36;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v3374;

    // 0x1822e26a1: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x1821d38f7 = 0x0;
    *(uint8_t*)0x1821d38f6 = 0x0;
    *(uint8_t*)0x1821d38f5 = 0x0;
    *(uint8_t*)0x1821d38f4 = 0x0;
    *(uint8_t*)0x1821d38f3 = 0x8d;
    *(uint8_t*)0x1821d38f2 = 0x36;
    *(uint8_t*)0x1821d38f1 = 0x32;
    *(uint64_t*)0x1821d38f0 = v3374;

    // 0x1822e26be: cmp r11, rax
    *(bytes<0>*)<sym> = 0x51a08ceb27a28ba1;

    // 0x1822e26c5: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3432;

    // 0x1822e26d8: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x51a08ceb27a28ba2;

    // 0x1822e2743: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xbd;
    *(uint64_t*)0x7fff001fed50 = v3353;

    // 0x1822e2799: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1821d38ff = 0x0;
    *(uint8_t*)0x1821d38fe = 0x0;
    *(uint8_t*)0x1821d38fd = 0x0;
    *(uint8_t*)0x1821d38fc = 0x0;
    *(uint8_t*)0x1821d38fb = 0x69;
    *(uint8_t*)0x1821d38fa = 0x61;
    *(uint8_t*)0x1821d38f9 = 0x76;
    *(uint64_t*)0x1821d38f8 = v3653;

    // 0x1822e2806: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3784;

    // 0x1822e28e8: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3892;

    // 0x1822e2962: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x802b20c88751b9f9;

    // 0x1822e2997: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4249;

    // 0x1822e2a37: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4437;

    // 0x1822e2a83: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbe3644377a076c3b;

    // 0x1822e2a96: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4544;

    // 0x1822e2acf: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1822e2b58: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x34;
    *(uint8_t*)0x7fff001fed9e = 0xd1;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0x3d;
    *(uint8_t*)0x7fff001fed9b = 0xe1;
    *(uint8_t*)0x7fff001fed9a = 0xfc;
    *(uint8_t*)0x7fff001fed99 = 0x14;
    *(uint64_t*)0x7fff001fed98 = v4784;

    // 0x1822e2b9b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0x4f;
    *(uint8_t*)0x7fff001feda5 = 0xc3;
    *(uint8_t*)0x7fff001feda4 = 0x87;
    *(uint8_t*)0x7fff001feda3 = 0x1b;
    *(uint8_t*)0x7fff001feda2 = 0xea;
    *(uint8_t*)0x7fff001feda1 = 0xa6;
    *(uint64_t*)0x7fff001feda0 = v4864;

    // 0x1822e2ba7: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xcc;

    // 0x1822e2bb0: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0x95;
    *(uint8_t*)0x7fff001feded = 0x7e;
    *(uint8_t*)0x7fff001fedec = 0x94;
    *(uint8_t*)0x7fff001fedeb = 0x8c;
    *(uint8_t*)0x7fff001fedea = 0xe1;
    *(uint8_t*)0x7fff001fede9 = 0x2;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x1822e2bcb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4929;

    // 0x1822e2be9: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4726;

    // 0x1822e2c24: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x50;
    *(uint8_t*)0x7fff001fedb6 = 0x33;
    *(uint8_t*)0x7fff001fedb5 = 0xc7;
    *(uint8_t*)0x7fff001fedb4 = 0xa8;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0xe7;
    *(uint8_t*)0x7fff001fedb1 = 0x5a;
    *(uint64_t*)0x7fff001fedb0 = v5044;

    // 0x1822e2c5c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5108;

    // 0x1822e2c73: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x6d;
    *(uint8_t*)0x7fff001fedce = 0xd3;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0x3;
    *(uint8_t*)0x7fff001fedcb = 0xf5;
    *(uint8_t*)0x7fff001fedca = 0xea;
    *(uint8_t*)0x7fff001fedc9 = 0x92;
    *(uint64_t*)0x7fff001fedc8 = v4946;

    // 0x1822e2d50: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5407;

    // 0x1822e2d9d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t254;

    // 0x1822e2dac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x34;
    *(uint8_t*)0x7fff001fee16 = 0x17;
    *(uint8_t*)0x7fff001fee15 = 0xb7;
    *(uint8_t*)0x7fff001fee14 = 0x9c;
    *(uint8_t*)0x7fff001fee13 = 0xa9;
    *(uint8_t*)0x7fff001fee12 = 0x11;
    *(uint8_t*)0x7fff001fee11 = 0x9a;
    *(uint64_t*)0x7fff001fee10 = v5519;

    // 0x1822e2e2c: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5580;

    // 0x1822e2e33: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xc9;
    *(uint8_t*)0x7fff001fedfe = 0x60;
    *(uint8_t*)0x7fff001fedfd = 0xf8;
    *(uint8_t*)0x7fff001fedfc = 0xef;
    *(uint8_t*)0x7fff001fedfb = 0xba;
    *(uint8_t*)0x7fff001fedfa = 0xc0;
    *(uint8_t*)0x7fff001fedf9 = 0x7a;
    *(uint64_t*)0x7fff001fedf8 = v5690;

    // 0x1822e2e66: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t255;
    *(uint8_t*)0x7fff001fee0e = t256;
    *(uint8_t*)0x7fff001fee0d = t257;
    *(uint8_t*)0x7fff001fee0c = t258;
    *(uint8_t*)0x7fff001fee0b = t259;
    *(uint8_t*)0x7fff001fee0a = t260;
    *(uint8_t*)0x7fff001fee09 = t261;
    *(uint64_t*)0x7fff001fee08 = v5742;

    // 0x1822e2e6f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5761;

    // 0x1822e2ee4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t262;
    *(uint8_t*)0x7fff001fedf6 = t263;
    *(uint8_t*)0x7fff001fedf5 = t264;
    *(uint8_t*)0x7fff001fedf4 = t265;
    *(uint8_t*)0x7fff001fedf3 = t266;
    *(uint8_t*)0x7fff001fedf2 = t267;
    *(uint8_t*)0x7fff001fedf1 = t268;
    *(uint64_t*)0x7fff001fedf0 = v5905;

    // 0x1822e306a: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = 0xc9;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0xf8;
    *(uint8_t*)0x7fff001fee44 = 0xef;
    *(uint8_t*)0x7fff001fee43 = 0xba;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0x7a;
    *(uint64_t*)0x7fff001fee40 = v6443;

    // 0x1822e306d: mov qword ptr [rdi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
    *(uint64_t*)0x7fff001fee48 = v6147;

    // 0x1822e3075: mov qword ptr [rdi + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
    *(uint64_t*)0x7fff001fee70 = v6467;

    // 0x1822e3079: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
    *(uint64_t*)0x7fff001fee90 = v6021;

    // 0x1822e307d: mov qword ptr [rdi + 0x68], r12
    *(uint8_t*)0x7fff001feeaf = t290;
    *(uint8_t*)0x7fff001feeae = t291;
    *(uint8_t*)0x7fff001feead = t292;
    *(uint8_t*)0x7fff001feeac = t293;
    *(uint8_t*)0x7fff001feeab = t294;
    *(uint8_t*)0x7fff001feeaa = t295;
    *(uint8_t*)0x7fff001feea9 = t296;
    *(uint64_t*)0x7fff001feea8 = v6131;

    // 0x1822e3081: mov qword ptr [rdi + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x8d;
    *(uint8_t*)0x7fff001fefa2 = 0x36;
    *(uint8_t*)0x7fff001fefa1 = 0x32;
    *(uint64_t*)0x7fff001fefa0 = v6269;

    // 0x1822e3088: mov qword ptr [rdi + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t297;
    *(uint8_t*)0x7fff001fefae = t298;
    *(uint8_t*)0x7fff001fefad = t299;
    *(uint8_t*)0x7fff001fefac = t300;
    *(uint8_t*)0x7fff001fefab = t301;
    *(uint8_t*)0x7fff001fefaa = t302;
    *(uint8_t*)0x7fff001fefa9 = t303;
    *(uint64_t*)0x7fff001fefa8 = v6377;

    // 0x1822e30b4: mov qword ptr [rdi + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0xb6;
    *(uint8_t*)0x7fff001fefc9 = 0x46;
    *(uint64_t*)0x7fff001fefc8 = v6565;

    // 0x182224441: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x182224446;

    // 0x18222444e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x182224453;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t304;
    *(uint8_t*)0x7fff001feff6 = t305;
    *(uint8_t*)0x7fff001feff5 = t306;
    *(uint8_t*)0x7fff001feff4 = t307;
    *(uint8_t*)0x7fff001feff3 = t308;
    *(uint8_t*)0x7fff001feff2 = t309;
    *(uint8_t*)0x7fff001feff1 = t310;
    *(uint64_t*)0x7fff001feff0 = v6866;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t311;
    *(uint8_t*)0x7fff001fefee = t312;
    *(uint8_t*)0x7fff001fefed = t313;
    *(uint8_t*)0x7fff001fefec = t314;
    *(uint8_t*)0x7fff001fefeb = t315;
    *(uint8_t*)0x7fff001fefea = t316;
    *(uint8_t*)0x7fff001fefe9 = t317;
    *(uint64_t*)0x7fff001fefe8 = v6856;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t318;
    *(uint8_t*)0x7fff001fefe6 = t319;
    *(uint8_t*)0x7fff001fefe5 = t320;
    *(uint8_t*)0x7fff001fefe4 = t321;
    *(uint8_t*)0x7fff001fefe3 = t322;
    *(uint8_t*)0x7fff001fefe2 = t323;
    *(uint8_t*)0x7fff001fefe1 = t324;
    *(uint64_t*)0x7fff001fefe0 = v6822;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v6878;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t325;
```
