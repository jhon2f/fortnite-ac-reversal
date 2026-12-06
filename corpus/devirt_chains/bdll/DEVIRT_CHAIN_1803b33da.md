# Devirtualized pseudocode — chain bdll_1803b33da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b33da` |
| seed | `0x6f49519cc6411296` |
| insns_emulated | `4329` |
| expected_insns | `1806` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd5b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1704 |
| raw mem_writes | 6613 |
| stmts after lifting | 3575 |
| constant-only writes before fold | 2436 |
| constant-only writes after fold  | 2436 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1496 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd5b2
```

## CSE common sub-expressions

```
    t1 = (v7339 & v7341)
    t2 = (0x10 + v7337)
    t3 = (v7350 & v7341)
    t4 = (v7359 >> 0x2a)
    t5 = zext<?>(v7387)
    t6 = (v7388 << 0x2a)
    t7 = (v7396 | v7352)
    t8 = (v7421 - v7261)
    t9 = (v7442 - zext<?>(v7425))
   t10 = (v7444 - zext<?>(v7465))
   t11 = (v8837 ^ v8833)
   t12 = (v8839 * v8833)
   t13 = (v8850 >> 0x3c)
   t14 = (v8878 >> 0x12)
   t15 = zext<?>(v8889)
   t16 = (v8882 >> (zext<64>(extract<7:0>(v8852)) & 0x3f))
   t17 = (v8892 ^ v8846)
   t18 = (v8911 * v8833)
   t19 = (v8924 ^ v8922)
   t20 = (v8926 * v8922)
   t21 = (v8937 >> 0x3c)
   t22 = (v8946 >> 0x12)
   t23 = zext<?>(v8957)
   t24 = (v8950 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
   t25 = (v8960 ^ v8933)
   t26 = (v8967 * v8922)
   t27 = (v8974 ^ v8918)
   t28 = (v8985 ^ v8978)
   t29 = (v9009 ^ v9007)
   t30 = (v9011 * v9007)
   t31 = (v9022 >> 0x3c)
   t32 = (v9031 >> 0x12)
   t33 = zext<?>(v9042)
   t34 = (v9035 >> (zext<64>(extract<7:0>(v9024)) & 0x3f))
   t35 = (v9045 ^ v9018)
   t36 = (v9052 * v9007)
   t37 = (v9059 ^ v8918)
   t38 = (v9070 ^ v9063)
   t39 = (v9128 | v9072)
   t40 = concat(0x0, ((v9135 == 1) ? 0x1 : 0x0))
   t41 = (v9141 ^ v9139)
   t42 = (v9145 * v9139)
   t43 = (v9156 >> 0x3c)
   t44 = (v9165 >> 0x12)
   t45 = zext<?>(v9176)
   t46 = (v9169 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
   t47 = (v9179 ^ v9152)
   t48 = (v9203 * v9139)
   t49 = (v9210 ^ v8918)
   t50 = (v9228 ^ v9221)
   t51 = concat(0x0, ((v9242 == 1) ? 0x1 : 0x0))
   t52 = (v9261 ^ v9259)
   t53 = (v9263 * v9259)
   t54 = (v9274 >> 0x3c)
   t55 = (v9283 >> 0x12)
   t56 = zext<?>(v9294)
   t57 = (v9287 >> (zext<64>(extract<7:0>(v9276)) & 0x3f))
   t58 = (v9297 ^ v9270)
   t59 = (v9324 * v9259)
   t60 = (v9331 ^ v8918)
   t61 = (v9382 + v9374)
   t62 = (v9977 | v8987)
   t63 = (v9988 - v9986)
   t64 = (v9979 | v9072)
   t65 = concat(extract<63:8>(v10007), ((v10012 == 0) ? 0x1 : 0x0))
   t66 = concat(0x0, (0x1 | ((v10012 == 0) ? 0x1 : 0x0)))
   t67 = zext<?>(v10119)
   t68 = zext<?>(v10122)
   t69 = (v10130 * v9990)
   t70 = (v10137 + v9986)
   t71 = (v10160 - v10153)
   t72 = (v10170 + v10162)
   t73 = (v10478 - v10480)
   t74 = (v10504 + v10480)
   t75 = (v10884 + zext<?>(v10878))
   t76 = (v10886 - zext<?>(v10896))
   t77 = -(zext<?>(v11438))
   t78 = (v11446 - zext<?>(v11474))
   t79 = (v12139 * v12137)
   t80 = (v12145 >> 0x20)
   t81 = (v12154 >> 0x3c)
   t82 = (v12147 >> (zext<64>(extract<7:0>(v12156)) & 0x3f))
   t83 = (v12163 ^ v12141)
   t84 = (v12170 * v12137)
   t85 = (v12177 ^ v12135)
   t86 = (v12188 * v12181)
   t87 = -(v12190)
   t88 = (v12206 * v12181)
   t89 = -(v12208)
   t90 = (v12224 * v12181)
   t91 = -(v12226)
   t92 = (v12242 * v12181)
   t93 = -(v12244)
   t94 = (v12260 * v12181)
   t95 = (v12266 ^ v12135)
   t96 = (v12268 ^ v12262)
   t97 = (v12282 * v12181)
   t98 = (v12288 - v12284)
   t99 = extract<63:56>(v2059)
  t100 = extract<55:48>(v2059)
  t101 = extract<47:40>(v2059)
  t102 = extract<39:32>(v2059)
  t103 = extract<31:24>(v2059)
  t104 = extract<23:16>(v2059)
  t105 = extract<15:8>(v2059)
  t106 = extract<63:56>(v2050)
  t107 = extract<55:48>(v2050)
  t108 = extract<47:40>(v2050)
  t109 = extract<39:32>(v2050)
  t110 = extract<31:24>(v2050)
  t111 = extract<23:16>(v2050)
  t112 = extract<15:8>(v2050)
  t113 = extract<63:56>(v2056)
  t114 = extract<55:48>(v2056)
  t115 = extract<47:40>(v2056)
  t116 = extract<39:32>(v2056)
  t117 = extract<31:24>(v2056)
  t118 = extract<23:16>(v2056)
  t119 = extract<15:8>(v2056)
  t120 = extract<63:56>(v2048)
  t121 = extract<55:48>(v2048)
  t122 = extract<47:40>(v2048)
  t123 = extract<39:32>(v2048)
  t124 = extract<31:24>(v2048)
  t125 = extract<23:16>(v2048)
  t126 = extract<15:8>(v2048)
  t127 = extract<63:56>(v2049)
  t128 = extract<55:48>(v2049)
  t129 = extract<47:40>(v2049)
  t130 = extract<39:32>(v2049)
  t131 = extract<31:24>(v2049)
  t132 = extract<23:16>(v2049)
  t133 = extract<15:8>(v2049)
  t134 = extract<63:56>(v2055)
  t135 = extract<55:48>(v2055)
  t136 = extract<47:40>(v2055)
  t137 = extract<39:32>(v2055)
  t138 = extract<31:24>(v2055)
  t139 = extract<23:16>(v2055)
  t140 = extract<15:8>(v2055)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2247)
  t156 = extract<55:48>(v2247)
  t157 = extract<47:40>(v2247)
  t158 = extract<39:32>(v2247)
  t159 = extract<31:24>(v2247)
  t160 = extract<23:16>(v2247)
  t161 = extract<15:8>(v2247)
  t162 = extract<63:56>(v2058)
  t163 = extract<55:48>(v2058)
  t164 = extract<47:40>(v2058)
  t165 = extract<39:32>(v2058)
  t166 = extract<31:24>(v2058)
  t167 = extract<23:16>(v2058)
  t168 = extract<15:8>(v2058)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2057)
  t177 = extract<55:48>(v2057)
  t178 = extract<47:40>(v2057)
  t179 = extract<39:32>(v2057)
  t180 = extract<31:24>(v2057)
  t181 = extract<23:16>(v2057)
  t182 = extract<15:8>(v2057)
  t183 = extract<63:56>(v7337)
  t184 = extract<55:48>(v7337)
  t185 = extract<47:40>(v7337)
  t186 = extract<39:32>(v7337)
  t187 = extract<31:24>(v7337)
  t188 = extract<23:16>(v7337)
  t189 = extract<15:8>(v7337)
  t190 = (v7352 - v7343)
  t191 = (extract<31:0>(v7372) + zext<?>(v7381))
  t192 = extract<63:56>(v7403)
  t193 = extract<55:48>(v7403)
  t194 = extract<47:40>(v7403)
  t195 = extract<39:32>(v7403)
  t196 = extract<31:24>(v7403)
  t197 = extract<23:16>(v7403)
  t198 = extract<15:8>(v7403)
  t199 = extract<63:56>(v7423)
  t200 = extract<55:48>(v7423)
  t201 = extract<47:40>(v7423)
  t202 = extract<39:32>(v7423)
  t203 = extract<31:24>(v7423)
  t204 = extract<23:16>(v7423)
  t205 = extract<15:8>(v7423)
  t206 = extract<63:56>(v7444)
  t207 = extract<55:48>(v7444)
  t208 = extract<47:40>(v7444)
  t209 = extract<39:32>(v7444)
  t210 = extract<31:24>(v7444)
  t211 = extract<23:16>(v7444)
  t212 = extract<15:8>(v7444)
  t213 = extract<63:56>(v7636)
  t214 = extract<55:48>(v7636)
  t215 = extract<47:40>(v7636)
  t216 = extract<39:32>(v7636)
  t217 = extract<31:24>(v7636)
  t218 = extract<23:16>(v7636)
  t219 = extract<15:8>(v7636)
  t220 = extract<63:56>(v7649)
  t221 = extract<55:48>(v7649)
  t222 = extract<47:40>(v7649)
  t223 = extract<39:32>(v7649)
  t224 = extract<31:24>(v7649)
  t225 = extract<23:16>(v7649)
  t226 = extract<15:8>(v7649)
  t227 = extract<63:56>(v7662)
  t228 = extract<55:48>(v7662)
  t229 = extract<47:40>(v7662)
  t230 = extract<39:32>(v7662)
  t231 = extract<31:24>(v7662)
  t232 = extract<23:16>(v7662)
  t233 = extract<15:8>(v7662)
  t234 = extract<63:56>(v7701)
  t235 = extract<55:48>(v7701)
  t236 = extract<47:40>(v7701)
  t237 = extract<39:32>(v7701)
  t238 = extract<31:24>(v7701)
  t239 = extract<23:16>(v7701)
  t240 = extract<15:8>(v7701)
  t241 = extract<31:0>(v8852)
  t242 = extract<31:0>(v8939)
  t243 = extract<63:56>(v8987)
  t244 = extract<55:48>(v8987)
  t245 = extract<47:40>(v8987)
  t246 = extract<39:32>(v8987)
  t247 = extract<31:24>(v8987)
  t248 = extract<23:16>(v8987)
  t249 = extract<15:8>(v8987)
  t250 = extract<31:0>(v9024)
  t251 = extract<63:56>(v9072)
  t252 = extract<55:48>(v9072)
  t253 = extract<47:40>(v9072)
  t254 = extract<39:32>(v9072)
  t255 = extract<31:24>(v9072)
  t256 = extract<23:16>(v9072)
  t257 = extract<15:8>(v9072)
  t258 = extract<31:0>(v9158)
  t259 = extract<63:56>(v9237)
  t260 = extract<55:48>(v9237)
  t261 = extract<47:40>(v9237)
  t262 = extract<39:32>(v9237)
  t263 = extract<31:24>(v9237)
  t264 = extract<23:16>(v9237)
  t265 = extract<15:8>(v9237)
  t266 = extract<31:0>(v9276)
  t267 = (0x1 | ((v10012 == 0) ? 0x1 : 0x0))
  t268 = zext<?>(v10118)
  t269 = (v10119 & 0x1)
  t270 = extract<63:56>(v10141)
  t271 = extract<55:48>(v10141)
  t272 = extract<47:40>(v10141)
  t273 = extract<39:32>(v10141)
  t274 = extract<31:24>(v10141)
  t275 = extract<23:16>(v10141)
  t276 = extract<15:8>(v10141)
  t277 = extract<63:56>(v10508)
  t278 = extract<55:48>(v10508)
  t279 = extract<47:40>(v10508)
  t280 = extract<39:32>(v10508)
  t281 = extract<31:24>(v10508)
  t282 = extract<23:16>(v10508)
  t283 = extract<15:8>(v10508)
  t284 = extract<63:56>(v11997)
  t285 = extract<55:48>(v11997)
  t286 = extract<47:40>(v11997)
  t287 = extract<39:32>(v11997)
  t288 = extract<31:24>(v11997)
  t289 = extract<23:16>(v11997)
  t290 = extract<15:8>(v11997)
  t291 = extract<63:56>(v12001)
  t292 = extract<55:48>(v12001)
  t293 = extract<47:40>(v12001)
  t294 = extract<39:32>(v12001)
  t295 = extract<31:24>(v12001)
  t296 = extract<23:16>(v12001)
  t297 = extract<15:8>(v12001)
  t298 = extract<63:56>(v12017)
  t299 = extract<55:48>(v12017)
  t300 = extract<47:40>(v12017)
  t301 = extract<39:32>(v12017)
  t302 = extract<31:24>(v12017)
  t303 = extract<23:16>(v12017)
  t304 = extract<15:8>(v12017)
  t305 = extract<63:56>(v11975)
  t306 = extract<55:48>(v11975)
  t307 = extract<47:40>(v11975)
  t308 = extract<39:32>(v11975)
  t309 = extract<31:24>(v11975)
  t310 = extract<23:16>(v11975)
  t311 = extract<15:8>(v11975)
  t312 = extract<63:56>(v12009)
  t313 = extract<55:48>(v12009)
  t314 = extract<47:40>(v12009)
  t315 = extract<39:32>(v12009)
  t316 = extract<31:24>(v12009)
  t317 = extract<23:16>(v12009)
  t318 = extract<15:8>(v12009)
  t319 = extract<7:0>(v12284)
  t320 = (0x2 * extract<7:0>(v12284))
  t321 = (0x3 * extract<7:0>(v12284))
  t322 = (0x4 * extract<7:0>(v12284))
  t323 = (0x5 * extract<7:0>(v12284))
  t324 = (0x6 * extract<7:0>(v12284))
  t325 = (0x7 * extract<7:0>(v12284))
  t326 = (0x8 * extract<7:0>(v12284))
  t327 = (0x9 * extract<7:0>(v12284))
  t328 = (0xa * extract<7:0>(v12284))
  t329 = (0xb * extract<7:0>(v12284))
  t330 = (0xc * extract<7:0>(v12284))
  t331 = (0xd * extract<7:0>(v12284))
  t332 = (0xe * extract<7:0>(v12284))
  t333 = (0xf * extract<7:0>(v12284))
  t334 = (0x10 * extract<7:0>(v12284))
  t335 = (0x11 * extract<7:0>(v12284))
  t336 = (0x12 * extract<7:0>(v12284))
  t337 = (0x13 * extract<7:0>(v12284))
  t338 = (0x14 * extract<7:0>(v12284))
  t339 = (0x15 * extract<7:0>(v12284))
  t340 = (0x16 * extract<7:0>(v12284))
  t341 = (0x17 * extract<7:0>(v12284))
  t342 = (0x18 * extract<7:0>(v12284))
  t343 = (0x19 * extract<7:0>(v12284))
  t344 = (0x1a * extract<7:0>(v12284))
  t345 = (0x1b * extract<7:0>(v12284))
  t346 = (0x1c * extract<7:0>(v12284))
  t347 = (0x1d * extract<7:0>(v12284))
  t348 = (0x1e * extract<7:0>(v12284))
  t349 = (0x1f * extract<7:0>(v12284))
  t350 = (0x20 * extract<7:0>(v12284))
  t351 = (0x21 * extract<7:0>(v12284))
  t352 = (0x22 * extract<7:0>(v12284))
  t353 = (0x23 * extract<7:0>(v12284))
  t354 = (0x24 * extract<7:0>(v12284))
  t355 = (0x25 * extract<7:0>(v12284))
  t356 = (0x26 * extract<7:0>(v12284))
  t357 = (0x27 * extract<7:0>(v12284))
  t358 = (0x28 * extract<7:0>(v12284))
  t359 = (0x29 * extract<7:0>(v12284))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180131807: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b8fdfd: mov rbp, rsp
    rbp = v2770;

    // 0x180b8fe07: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b8fe2e: mov rcx, rsi
    rcx = v2792;

    // 0x180b8fe55: or rdx, rax
    rdx = v2829;

    // 0x180b8fe58: mov rax, rsi
    rax = v2792;

    // 0x180b8fe88: mov r10, rsi
    r10 = v2792;

    // 0x180b8fe8b: xor r10, r9
    r10 = v2969;

    // 0x180b8fe92: mov rax, r10
    rax = v2980;

    // 0x180b8fe99: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180b8feac: mov r8, r10
    r8 = v2980;

    // 0x180b8feb9: or rdx, r11
    rdx = v2962;

    // 0x180b8fec6: mov r14, rsi
    r14 = v2792;

    // 0x180b8fec9: xor r14, rbx
    r14 = v3039;

    // 0x180b8fed0: mov rax, r14
    rax = v3050;

    // 0x180b8fed7: mov r11, r14
    r11 = v3050;

    // 0x180b8feff: mov r10, rsi
    r10 = v2792;

    // 0x180b8ff02: xor r10, r9
    r10 = v3112;

    // 0x180b8ff09: mov rax, r10
    rax = v3123;

    // 0x180b8ff10: mov rbx, r10
    rbx = v3123;

    // 0x180b8ff54: or rcx, rax
    rcx = v3162;

    // 0x180b8ff64: mov r11, rsi
    r11 = v2792;

    // 0x180b8ff67: xor r11, r10
    r11 = v3222;

    // 0x180b8ff6e: mov rax, r11
    rax = v3233;

    // 0x180b8ff75: mov r14, r11
    r14 = v3233;

    // 0x180b8ffa7: imul r13, rax
    r13 = v3198;

    // 0x180b8ffcf: mov r9, r12
    r9 = v2993;

    // 0x180b8ffec: mov rax, rsi
    rax = v2792;

    // 0x180b8fff5: mov rdx, rax
    rdx = v3401;

    // 0x180b90010: mov r10, rcx
    r10 = v3454;

    // 0x180b90017: or r15, r10
    r15 = v3392;

    // 0x180b9001a: mov rdx, rsi
    rdx = v2792;

    // 0x180b90046: or r15, rax
    r15 = v3527;

    // 0x180b90053: mov r10, rsi
    r10 = v2792;

    // 0x180b90056: xor r10, rbx
    r10 = v3541;

    // 0x180b9005d: mov rax, r10
    rax = v3552;

    // 0x180b9006d: mov r11, r10
    r11 = v3552;

    // 0x180b90087: mov r12, rsi
    r12 = v2792;

    // 0x180b9008a: xor r12, r14
    r12 = v3609;

    // 0x180b90091: mov rax, r12
    rax = v3620;

    // 0x180b90098: mov r10, r12
    r10 = v3620;

    // 0x180b900bd: mov r14, rsi
    r14 = v2792;

    // 0x180b900c0: xor r14, rbx
    r14 = v3675;

    // 0x180b900c7: mov rax, r14
    rax = v3686;

    // 0x180b900ce: mov r12, r14
    r12 = v3686;

    // 0x180b90114: mov r14, rsi
    r14 = v2792;

    // 0x180b90117: xor r14, r11
    r14 = v3775;

    // 0x180b9011e: mov rax, r14
    rax = v3786;

    // 0x180b90125: mov r12, r14
    r12 = v3786;

    // 0x180b90168: add r15, rax
    r15 = v3883;

    // 0x180b901a8: sub r11, r15
    r11 = v3965;

    // 0x180b901af: lea rax, [r15 + r13]
    rax = v3320;

    // 0x180b901b3: add rax, r11
    rax = v3985;

    // 0x180b901cc: mov rdx, r9
    rdx = v3359;

    // 0x180b901e4: mov r9, rsi
    r9 = v2792;

    // 0x180b901e7: mov rcx, rsi
    rcx = v2792;

    // 0x180b901fb: mov rdi, rsi
    rdi = v2792;

    // 0x180b90216: mov r12, rsi
    r12 = v2792;

    // 0x180b90219: xor r12, r14
    r12 = v4118;

    // 0x180b90220: mov rax, r12
    rax = v4129;

    // 0x180b90231: mov rbx, r12
    rbx = v4129;

    // 0x180b90242: or rdi, r10
    rdi = v4075;

    // 0x180b90256: mov r12, r9
    r12 = v4051;

    // 0x180b90259: xor r12, r10
    r12 = v4204;

    // 0x180b90260: mov rax, r12
    rax = v4215;

    // 0x180b90267: mov r14, r12
    r14 = v4215;

    // 0x180b90295: mov rax, r9
    rax = v4051;

    // 0x180b90298: xor rax, r10
    rax = v4275;

    // 0x180b9029f: mov rdx, rax
    rdx = v4286;

    // 0x180b902a6: mov r14, rax
    r14 = v4286;

    // 0x180b902ef: mov rax, r9
    rax = v4051;

    // 0x180b902f2: xor rax, r8
    rax = v4376;

    // 0x180b902f9: mov rdx, rax
    rdx = v4387;

    // 0x180b90300: mov r12, rax
    r12 = v4387;

    // 0x180b90336: mov r8, rax
    r8 = v4452;

    // 0x180b9033d: add rdi, r10
    rdi = v4459;

    // 0x180b90340: sub rdi, r15
    rdi = v4484;

    // 0x180b90343: sub rdi, r11
    rdi = v4492;

    // 0x180b90346: mov r10, rdi
    r10 = v4500;

    // 0x180b90353: mov r13, qword ptr [rbp - 0x40]
    r13 = v3359;

    // 0x180b90377: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3361;

    // 0x180b9037f: add rsi, rax
    rsi = v4514;

    // 0x180b90382: mov r14, rsi
    r14 = v4554;

    // 0x180b90393: sub rdi, r9
    rdi = v4575;

    // 0x180b90396: mov r15, qword ptr [rbp - 0x20]
    r15 = v3298;

    // 0x180b9039a: mov rax, r15
    rax = v4585;

    // 0x180b9039d: imul rax, rdi
    rax = v4577;

    // 0x180b903a1: mov r12, qword ptr [rbp - 0x10]
    r12 = v3851;

    // 0x180b903a5: mov rcx, r12
    rcx = v4593;

    // 0x180b903b3: mov rsi, rdx
    rsi = v4548;

    // 0x180b903b6: add rcx, rax
    rcx = v4589;

    // 0x180b903ca: mov r8, r9
    r8 = v4051;

    // 0x180b903cd: add rcx, r9
    rcx = v4615;

    // 0x180b903d0: sub rax, r9
    rax = v4625;

    // 0x180b903d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3950;

    // 0x180b903db: add rcx, rax
    rcx = v4647;

    // 0x180b903e5: sub rdi, rax
    rdi = v4637;

    // 0x180b903e8: mov rbx, rdi
    rbx = v4688;

    // 0x180b90429: sub rcx, rdx
    rcx = v4747;

    // 0x180b90439: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x180b90440: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b9044e: add rax, rdx
    rax = v4788;

    // 0x180b9045e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4036;

    // 0x180b90466: add rcx, rdi
    rcx = v4806;

    // 0x180b9047b: mov rax, qword ptr [r9 + 0xc0]
    rax = v2398;

    // 0x180b904af: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2838;

    // 0x180b904b5: mov rdi, rdx
    rdi = v4922;

    // 0x180b904bc: or r9, rdi
    r9 = v4896;

    // 0x180b904cd: mov r14, qword ptr [rbp - 0x58]
    r14 = v2917;

    // 0x180b904e5: or r9, rdi
    r9 = v4988;

    // 0x180b904ef: mov rcx, r10
    rcx = v5002;

    // 0x180b904f5: imul rcx, r15
    rcx = v5006;

    // 0x180b9050b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3401;

    // 0x180b90511: mov r9, rdi
    r9 = v5054;

    // 0x180b90518: or rax, r9
    rax = v5028;

    // 0x180b9053d: or rax, rdx
    rax = v5113;

    // 0x180b90540: mov rdi, r10
    rdi = v5002;

    // 0x180b90543: mov rdx, r10
    rdx = v5002;

    // 0x180b90550: add rax, rdx
    rax = v5143;

    // 0x180b90553: mov rbx, rsi
    rbx = v4613;

    // 0x180b90564: sub r10, rax
    r10 = v5167;

    // 0x180b9056b: lea rdx, [rcx + rax]
    rdx = v5018;

    // 0x180b9056f: add rdx, r10
    rdx = v5187;

    // 0x180b9058e: mov r9, qword ptr [rbp - 0x78]
    r9 = v4084;

    // 0x180b9059a: or r9, rdx
    r9 = v5212;

    // 0x180b9059d: mov rdx, rdi
    rdx = v5127;

    // 0x180b905a0: mov r11, rdi
    r11 = v5127;

    // 0x180b905ae: add r9, rdx
    r9 = v5263;

    // 0x180b905b1: sub r9, rax
    r9 = v5275;

    // 0x180b905b4: sub r9, r10
    r9 = v5283;

    // 0x180b905b7: mov rsi, r9
    rsi = v5291;

    // 0x180b905ba: mov r12, r13
    r12 = v4512;

    // 0x180b905d6: mov r9, rbx
    r9 = v5159;

    // 0x180b905e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4036;

    // 0x180b905ff: mov r13, r8
    r13 = v4645;

    // 0x180b90613: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2838;

    // 0x180b90622: or r10, rcx
    r10 = v5435;

    // 0x180b90631: mov r8, r14
    r8 = v4969;

    // 0x180b9064f: or r10, rcx
    r10 = v5520;

    // 0x180b90659: mov rdx, r11
    rdx = v5253;

    // 0x180b9065f: mov r11, qword ptr [rbp - 0x20]
    r11 = v3298;

    // 0x180b90663: imul rdx, r11
    rdx = v5547;

    // 0x180b906b2: or r10, rcx
    r10 = v5633;

    // 0x180b906cb: or r10, rcx
    r10 = v5708;

    // 0x180b906d5: mov rcx, r14
    rcx = v5722;

    // 0x180b906db: imul rcx, r11
    rcx = v5726;

    // 0x180b906ef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3401;

    // 0x180b906fc: or rax, rdx
    rax = v5748;

    // 0x180b90707: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3474;

    // 0x180b90722: or rax, rdx
    rax = v5825;

    // 0x180b90725: mov rdx, r14
    rdx = v5722;

    // 0x180b90733: add rax, rdx
    rax = v5853;

    // 0x180b90741: mov rdx, r8
    rdx = v5873;

    // 0x180b90747: sub rdx, rax
    rdx = v5877;

    // 0x180b9074f: lea rdi, [rcx + rax]
    rdi = v5738;

    // 0x180b90753: add rdi, rdx
    rdi = v5897;

    // 0x180b90772: mov r10, qword ptr [rbp - 0x78]
    r10 = v4084;

    // 0x180b9077e: or r10, rdi
    r10 = v5922;

    // 0x180b90781: mov rdi, r14
    rdi = v5722;

    // 0x180b9078f: add r10, rdi
    r10 = v5971;

    // 0x180b90792: sub r10, rax
    r10 = v5983;

    // 0x180b90795: sub r10, rdx
    r10 = v5991;

    // 0x180b907b5: mov r11, r9
    r11 = v5358;

    // 0x180b907ce: mov rax, qword ptr [rbp - 0x70]
    rax = v4036;

    // 0x180b907ed: mov rdi, r13
    rdi = v5429;

    // 0x180b90800: mov r9, qword ptr [rbp - 0x38]
    r9 = v2838;

    // 0x180b90810: or rdx, rax
    rdx = v6139;

    // 0x180b90818: mov r14, qword ptr [rbp - 0x58]
    r14 = v2917;

    // 0x180b90837: or rdx, rax
    rdx = v6220;

    // 0x180b90851: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v4775;

    // 0x180b9086c: mov rax, r10
    rax = v6274;

    // 0x180b90876: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3298;

    // 0x180b9087a: imul rax, rsi
    rax = v6289;

    // 0x180b90892: mov r12, r11
    r12 = v6045;

    // 0x180b908a0: mov r15, rdi
    r15 = v6131;

    // 0x180b908bd: mov rcx, r9
    rcx = v6396;

    // 0x180b908c4: or rdx, rcx
    rdx = v6372;

    // 0x180b908e9: or rdx, rcx
    rdx = v6453;

    // 0x180b908ec: mov rax, r10
    rax = v6274;

    // 0x180b908f2: imul rax, rsi
    rax = v6476;

    // 0x180b90908: mov r11, qword ptr [rbp - 0x30]
    r11 = v3401;

    // 0x180b90910: mov rdi, rdx
    rdi = v6524;

    // 0x180b90917: or rbx, rdi
    rbx = v6498;

    // 0x180b90925: mov r14, qword ptr [rbp - 0x28]
    r14 = v3474;

    // 0x180b90940: or rbx, rcx
    rbx = v6579;

    // 0x180b9094a: mov rdx, r10
    rdx = v6274;

    // 0x180b90955: mov rcx, rbx
    rcx = v6586;

    // 0x180b9095b: add rcx, rdx
    rcx = v6620;

    // 0x180b9096c: sub rdx, rcx
    rdx = v6642;

    // 0x180b9096f: mov r9, qword ptr [rbp - 0x48]
    r9 = v3950;

    // 0x180b90977: lea rdi, [rax + rcx]
    rdi = v6488;

    // 0x180b9097b: add rdi, rdx
    rdi = v6664;

    // 0x180b9099d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4084;

    // 0x180b909a8: or rbx, rdi
    rbx = v6689;

    // 0x180b909af: mov rdi, r10
    rdi = v6274;

    // 0x180b909bd: add rbx, rdi
    rbx = v6753;

    // 0x180b909c0: sub rbx, rcx
    rbx = v6761;

    // 0x180b909c3: sub rbx, rdx
    rbx = v6769;

    // 0x180b909d0: mov r15, qword ptr [rbp - 0x40]
    r15 = v3359;

    // 0x180b90a08: sub rcx, rdx
    rcx = v6836;

    // 0x180b90a1b: add rax, rdx
    rax = v6862;

    // 0x180b90a2b: mov r13, qword ptr [rbp - 0x70]
    r13 = v4036;

    // 0x180b90a33: add rcx, rdi
    rcx = v6880;

    // 0x180b90a5c: mov rcx, r11
    rcx = v6954;

    // 0x180b90a63: or r8, rcx
    r8 = v6915;

    // 0x180b90a89: or r8, rax
    r8 = v7004;

    // 0x180b90ab2: sub rcx, r10
    rcx = v7072;

    // 0x180b90ab8: imul rcx, rax
    rcx = v7080;

    // 0x180b90b01: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4554;

    // 0x180b90b2c: mov r14, r9
    r14 = v6658;

    // 0x180b90b2f: sub rax, rdx
    rax = v7194;

    // 0x180b90b3f: add rdx, qword ptr [rbp - 0x178]
    rdx = v4856;

    // 0x180b90b4a: mov r9, r13
    r9 = v6888;

    // 0x180b90b4d: add rdx, rcx
    rdx = v7226;

    // 0x180b90b57: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6586;

    // 0x180b90b5e: mov r11, qword ptr [rbp - 0x60]
    r11 = v6227;

    // 0x180b90b6c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6131;

    // 0x180b90b73: mov rdx, r10
    rdx = v7282;

    // 0x180b90b76: sbb rdx, r10
    rdx = v7284;

    // 0x180b90b80: mov rax, qword ptr [rbp - 0x68]
    rax = v3361;

    // 0x180b90b8c: mov rax, rdi
    rax = v7311;

    // 0x180b90b8f: add rax, r11
    rax = v7261;

    // 0x180b90b92: mov rcx, rdx
    rcx = v7307;

    // 0x180b90b98: mov r8, qword ptr [rbp - 0x188]
    r8 = v2673;

    // 0x180b90b9f: mov r15, qword ptr [r8 + 0xb8]
    r15 = v2054;

    // 0x180b90ba6: mov rbx, r15
    rbx = v7337;

    // 0x180b90bb3: and rbx, rsi
    rbx = t1;

    // 0x180b90bb6: lea r13, [r15 + 0x10]
    r13 = t2;

    // 0x180b90bba: and r13, rsi
    r13 = t3;

    // 0x180b90bbd: mov rsi, r15
    rsi = v7337;

    // 0x180b90bc7: shr rsi, 0x2a
    rsi = t4;

    // 0x180b90bce: adc esi, 0
    rsi = t5;

    // 0x180b90bd1: shl rsi, 0x2a
    rsi = t6;

    // 0x180b90bd5: or rsi, r13
    rsi = t7;

    // 0x180b90bdf: mov rbx, rsi
    rbx = v7403;

    // 0x180b90be2: sub rbx, r11
    rbx = t8;

    // 0x180b90bec: mov r13, r15
    r13 = v7337;

    // 0x180b90bef: sbb r13, r10
    r13 = t9;

    // 0x180b90bf6: sub rbx, rdi
    rbx = v7423;

    // 0x180b90bf9: sbb r13, rdx
    r13 = t10;

    // 0x180b90c04: add rax, rbx
    rax = v7317;

    // 0x180b90c0a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6721;

    // 0x180b90c18: mov r15, r10
    r15 = v7282;

    // 0x180b90c1b: sbb r15, r10
    r15 = v7524;

    // 0x180b90c25: sub rsi, rdi
    rsi = v7505;

    // 0x180b90c28: sbb r15, rdx
    r15 = v7526;

    // 0x180b90c2b: sub rsi, rbx
    rsi = v7545;

    // 0x180b90c2e: sbb r15, r13
    r15 = v7553;

    // 0x180b90c39: add rsi, rax
    rsi = v7487;

    // 0x180b90c4d: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x180b90c57: mov rax, qword ptr [r8 + 0x78]
    rax = v2048;

    // 0x180b90c62: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x180b90c70: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x180b90c94: mov rax, qword ptr [r8 + 0x178]
    rax = v2057;

    // 0x180b90cb7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3987;

    // 0x180b90cbe: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4839;

    // 0x180b90cd3: mov rbx, r10
    rbx = v7282;

    // 0x180b90cd6: xor rbx, rdx
    rbx = v7744;

    // 0x180b90cdd: mov rax, rbx
    rax = v7755;

    // 0x180b90ce4: mov rdi, rbx
    rdi = v7755;

    // 0x180b90cf9: mov rax, qword ptr [rbp - 0x170]
    rax = v4669;

    // 0x180b90d00: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4820;

    // 0x180b90d07: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4875;

    // 0x180b90d12: mov rax, qword ptr [rbp - 0xf0]
    rax = v5189;

    // 0x180b90d1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5400;

    // 0x180b90d37: mov rsi, r10
    rsi = v7282;

    // 0x180b90d3a: xor rsi, rdx
    rsi = v7828;

    // 0x180b90d41: mov rax, rsi
    rax = v7839;

    // 0x180b90d48: mov r9, rsi
    r9 = v7839;

    // 0x180b90d5d: mov r11, r9
    r11 = v7879;

    // 0x180b90d6a: mov rsi, r10
    rsi = v7282;

    // 0x180b90d6d: xor rsi, rdx
    rsi = v7885;

    // 0x180b90d74: mov rax, rsi
    rax = v7896;

    // 0x180b90d7b: mov r9, rsi
    r9 = v7896;

    // 0x180b90d86: shr r9, cl
    r9 = v7913;

    // 0x180b90dbb: mov rax, qword ptr [rbp - 0xe0]
    rax = v5557;

    // 0x180b90dc2: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5527;

    // 0x180b90dd9: mov r8, rcx
    r8 = v8014;

    // 0x180b90dea: mov r11, r10
    r11 = v7282;

    // 0x180b90ded: xor r11, r9
    r11 = v8029;

    // 0x180b90df4: mov rax, r11
    rax = v8040;

    // 0x180b90dfb: mov rbx, r11
    rbx = v8040;

    // 0x180b90e09: mov rax, qword ptr [rbp - 0xe8]
    rax = v5590;

    // 0x180b90e48: mov r9, r10
    r9 = v7282;

    // 0x180b90e4b: xor r9, rsi
    r9 = v8134;

    // 0x180b90e52: mov rax, r9
    rax = v8145;

    // 0x180b90e59: mov r11, r9
    r11 = v8145;

    // 0x180b90e85: mov rax, qword ptr [rbp - 0xd0]
    rax = v6116;

    // 0x180b90e8c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6072;

    // 0x180b90eba: mov r13, r10
    r13 = v7282;

    // 0x180b90ebd: xor r10, r9
    r10 = v8253;

    // 0x180b90ec4: mov rax, r10
    rax = v8264;

    // 0x180b90ecb: mov rsi, r10
    rsi = v8264;

    // 0x180b90eee: mov r10, r13
    r10 = v8255;

    // 0x180b90ef1: xor r10, r9
    r10 = v8310;

    // 0x180b90ef8: mov rax, r10
    rax = v8321;

    // 0x180b90eff: mov r11, r10
    r11 = v8321;

    // 0x180b90f22: mov rax, qword ptr [rbp - 0x40]
    rax = v3359;

    // 0x180b90f3b: sub r9, rdx
    r9 = v8404;

    // 0x180b90f40: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3361;

    // 0x180b90f7d: mov r11, r13
    r11 = v8255;

    // 0x180b90f80: xor r11, r10
    r11 = v8485;

    // 0x180b90f87: mov rax, r11
    rax = v8496;

    // 0x180b90f8e: mov r14, r11
    r14 = v8496;

    // 0x180b90fd2: mov r11, r13
    r11 = v8255;

    // 0x180b90fd5: mov r8, r13
    r8 = v8255;

    // 0x180b90fd8: xor r11, r10
    r11 = v8592;

    // 0x180b90fdf: mov rax, r11
    rax = v8605;

    // 0x180b90fe6: mov r14, r11
    r14 = v8605;

    // 0x180b90ff4: mov rax, qword ptr [rbp - 0x100]
    rax = v5899;

    // 0x180b90ffb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6093;

    // 0x180b9103b: xor r8, rdi
    r8 = v8705;

    // 0x180b91042: mov rax, r8
    rax = v8714;

    // 0x180b91049: mov r10, r8
    r10 = v8714;

    // 0x180b9105f: mov rbx, rax
    rbx = v8756;

    // 0x180b91077: add r9, rdx
    r9 = v8385;

    // 0x180b9107a: mov rax, r10
    rax = v8787;

    // 0x180b9107d: sub rax, r9
    rax = v8813;

    // 0x180b91097: mov r11, qword ptr [rbp - 0x90]
    r11 = v7337;

    // 0x180b9109e: mov r10, r11
    r10 = v8835;

    // 0x180b910a1: xor r10, r8
    r10 = t11;

    // 0x180b910a4: imul r10, r8
    r10 = t12;

    // 0x180b910a8: mov rsi, r10
    rsi = v8846;

    // 0x180b910ab: shr rsi, 0x3c
    rsi = t13;

    // 0x180b910af: mov r14, qword ptr [rbp - 0x40]
    r14 = v3359;

    // 0x180b910ba: mov rdx, r10
    rdx = v8846;

    // 0x180b910bf: shr rdx, cl
    rdx = t14;

    // 0x180b910c2: mov ecx, esi
    rcx = t15;

    // 0x180b910c4: shr rdx, cl
    rdx = t16;

    // 0x180b910cb: add r13, r9
    r13 = v8805;

    // 0x180b910ce: xor rdx, r10
    rdx = t17;

    // 0x180b910d1: imul rdx, r8
    rdx = t18;

    // 0x180b910df: mov r9, r11
    r9 = v8835;

    // 0x180b910e2: xor r9, r8
    r9 = t19;

    // 0x180b910e5: imul r9, r8
    r9 = t20;

    // 0x180b910e9: mov rsi, r9
    rsi = v8933;

    // 0x180b910ec: shr rsi, 0x3c
    rsi = t21;

    // 0x180b910f0: mov r10, r9
    r10 = v8933;

    // 0x180b910f5: shr r10, cl
    r10 = t22;

    // 0x180b910f8: mov ecx, esi
    rcx = t23;

    // 0x180b910fa: shr r10, cl
    r10 = t24;

    // 0x180b910fd: xor r10, r9
    r10 = t25;

    // 0x180b91100: imul r10, r8
    r10 = t26;

    // 0x180b91104: xor r10, rdx
    r10 = t27;

    // 0x180b91111: xor rcx, r10
    rcx = t28;

    // 0x180b91114: mov rdi, rcx
    rdi = v8987;

    // 0x180b91128: mov r9, r11
    r9 = v8835;

    // 0x180b9112b: xor r9, r8
    r9 = t29;

    // 0x180b9112e: imul r9, r8
    r9 = t30;

    // 0x180b91132: mov rsi, r9
    rsi = v9018;

    // 0x180b91135: shr rsi, 0x3c
    rsi = t31;

    // 0x180b91139: mov r10, r9
    r10 = v9018;

    // 0x180b9113e: shr r10, cl
    r10 = t32;

    // 0x180b91141: mov ecx, esi
    rcx = t33;

    // 0x180b91143: shr r10, cl
    r10 = t34;

    // 0x180b91146: xor r10, r9
    r10 = t35;

    // 0x180b91149: imul r10, r8
    r10 = t36;

    // 0x180b9114d: xor r10, rdx
    r10 = t37;

    // 0x180b9115a: xor rsi, r10
    rsi = t38;

    // 0x180b91167: mov r14, qword ptr [rbp - 0x48]
    r14 = v3950;

    // 0x180b91178: sub r8, r13
    r8 = v9101;

    // 0x180b91189: mov rcx, rdi
    rcx = v8994;

    // 0x180b9118c: or rcx, rsi
    rcx = t39;

    // 0x180b9118f: sete bl
    rbx = t40;

    // 0x180b9119c: mov r10, r11
    r10 = v8835;

    // 0x180b9119f: mov r12, r11
    r12 = v8835;

    // 0x180b911a2: xor r10, r9
    r10 = t41;

    // 0x180b911a5: imul r10, r9
    r10 = t42;

    // 0x180b911a9: mov rsi, r10
    rsi = v9152;

    // 0x180b911ac: shr rsi, 0x3c
    rsi = t43;

    // 0x180b911b0: mov r11, r10
    r11 = v9152;

    // 0x180b911b5: shr r11, cl
    r11 = t44;

    // 0x180b911b8: mov ecx, esi
    rcx = t45;

    // 0x180b911ba: shr r11, cl
    r11 = t46;

    // 0x180b911bd: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6255;

    // 0x180b911c4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6319;

    // 0x180b911cb: mov r15, qword ptr [rbp - 0x118]
    r15 = v6338;

    // 0x180b911d6: xor r11, r10
    r11 = t47;

    // 0x180b911d9: imul r11, r9
    r11 = t48;

    // 0x180b911e0: xor r11, rdx
    r11 = t49;

    // 0x180b911ef: xor rsi, r11
    rsi = t50;

    // 0x180b911f9: sete cl
    rcx = t51;

    // 0x180b911fc: mov r9, rcx
    r9 = v9255;

    // 0x180b91209: mov r11, r12
    r11 = v9143;

    // 0x180b9120c: xor r11, r10
    r11 = t52;

    // 0x180b9120f: imul r11, r10
    r11 = t53;

    // 0x180b91213: mov rsi, r11
    rsi = v9270;

    // 0x180b91216: shr rsi, 0x3c
    rsi = t54;

    // 0x180b9121a: mov r12, r11
    r12 = v9270;

    // 0x180b9121f: shr r12, cl
    r12 = t55;

    // 0x180b91222: mov ecx, esi
    rcx = t56;

    // 0x180b91224: shr r12, cl
    r12 = t57;

    // 0x180b91231: xor r12, r11
    r12 = t58;

    // 0x180b91234: imul r12, r10
    r12 = t59;

    // 0x180b91238: xor r12, rdx
    r12 = t60;

    // 0x180b9123b: sub r12, r13
    r12 = v9335;

    // 0x180b91245: mov r15, r8
    r15 = v9124;

    // 0x180b9124f: sub r12, r8
    r12 = v9342;

    // 0x180b9125c: add r8, r12
    r8 = t61;

    // 0x180b91269: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6131;

    // 0x180b91270: mov r11, rsi
    r11 = v9394;

    // 0x180b91273: xor r11, r10
    r11 = v9392;

    // 0x180b9127a: mov rax, r11
    rax = v9405;

    // 0x180b91281: mov rdx, r11
    rdx = v9405;

    // 0x180b912a3: mov rbx, rsi
    rbx = v9394;

    // 0x180b912a6: xor rbx, r11
    rbx = v9447;

    // 0x180b912ad: mov rax, rbx
    rax = v9458;

    // 0x180b912b4: mov r12, rbx
    r12 = v9458;

    // 0x180b912d1: mov rax, qword ptr [rbp - 0x40]
    rax = v3359;

    // 0x180b912d5: mov r9, qword ptr [rbp - 0x70]
    r9 = v4036;

    // 0x180b912e0: add r11, r13
    r11 = v8903;

    // 0x180b912ed: sub r13, r11
    r13 = v9531;

    // 0x180b91326: mov rbx, rsi
    rbx = v9394;

    // 0x180b91329: xor rbx, r10
    rbx = v9593;

    // 0x180b91330: mov rax, rbx
    rax = v9604;

    // 0x180b91337: mov r12, rbx
    r12 = v9604;

    // 0x180b91378: mov rax, rsi
    rax = v9394;

    // 0x180b9137b: xor rax, r10
    rax = v9690;

    // 0x180b91382: mov r9, rax
    r9 = v9701;

    // 0x180b91389: mov r12, rax
    r12 = v9701;

    // 0x180b91398: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6666;

    // 0x180b9139f: mov r9, qword ptr [rbp - 0x138]
    r9 = v6894;

    // 0x180b913a6: mov r15, qword ptr [rbp - 0x130]
    r15 = v6922;

    // 0x180b913e0: xor rsi, r9
    rsi = v9797;

    // 0x180b913e7: mov rax, rsi
    rax = v9806;

    // 0x180b913ee: mov r12, rsi
    r12 = v9806;

    // 0x180b91403: mov rcx, rax
    rcx = v9848;

    // 0x180b91410: sub r12, qword ptr [rbp - 0x1c0]
    r12 = v9868;

    // 0x180b91417: sub r12, qword ptr [rbp - 0x1c8]
    r12 = v9875;

    // 0x180b9141e: sub r12, r8
    r12 = v9883;

    // 0x180b91421: sub r12, r13
    r12 = v9891;

    // 0x180b91431: add r11, qword ptr [rbp - 0xa8]
    r11 = v7623;

    // 0x180b91438: add r11, r13
    r11 = v9917;

    // 0x180b91453: add rdx, rax
    rdx = v9935;

    // 0x180b9145d: mov rax, qword ptr [rbp - 0x118]
    rax = v9237;

    // 0x180b91464: or rax, qword ptr [rbp - 0x1d0]
    rax = t62;

    // 0x180b9146b: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v7636;

    // 0x180b91472: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v7662;

    // 0x180b91479: sub rdi, rsi
    rdi = t63;

    // 0x180b9147c: or rcx, qword ptr [rbp - 0xa0]
    rcx = v9541;

    // 0x180b91483: mov r15, rcx
    r15 = v9998;

    // 0x180b91486: or rax, qword ptr [rbp - 0xc0]
    rax = t64;

    // 0x180b9148d: setne al
    rax = t65;

    // 0x180b91499: mov r9, qword ptr [rbp - 0x10]
    r9 = v8418;

    // 0x180b914aa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8563;

    // 0x180b914b8: mov r14, qword ptr [rbp - 0x240]
    r14 = v3920;

    // 0x180b914c2: or cl, al
    rcx = t66;

    // 0x180b914cb: mov rax, qword ptr [rbp - 0x158]
    rax = v7020;

    // 0x180b914d2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7046;

    // 0x180b914d9: lea rax, [rdx + rax]
    rax = v10072;

    // 0x180b914f7: mov r10, qword ptr [rbp - 0x88]
    r10 = v9111;

    // 0x180b91501: movzx r11d, cl
    r11 = t67;

    // 0x180b91505: and r11d, eax
    r11 = t68;

    // 0x180b91508: or r11, r15
    r11 = v10123;

    // 0x180b9150b: imul r11, rdi
    r11 = t69;

    // 0x180b9150f: add r11, rsi
    r11 = t70;

    // 0x180b9151c: mov r12, qword ptr [rbp - 0x40]
    r12 = v3359;

    // 0x180b91523: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v7649;

    // 0x180b9152a: sub rsi, rcx
    rsi = t71;

    // 0x180b91537: add rax, rsi
    rax = t72;

    // 0x180b9153a: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8367;

    // 0x180b9154f: add rcx, rdi
    rcx = v10153;

    // 0x180b91566: add rdi, rsi
    rdi = v10221;

    // 0x180b91569: sub rax, rdi
    rax = v10172;

    // 0x180b9156c: mov rdi, rax
    rdi = v10233;

    // 0x180b91584: sub r9, rsi
    r9 = v10256;

    // 0x180b91587: sub r9, rdi
    r9 = v10264;

    // 0x180b9159b: sub rax, rdi
    rax = v10233;

    // 0x180b9159e: sub rax, r8
    rax = v10294;

    // 0x180b915a1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9306;

    // 0x180b915b9: sub r9, rsi
    r9 = v10325;

    // 0x180b915bc: sub r9, rdi
    r9 = v10333;

    // 0x180b915bf: sub r9, r8
    r9 = v10341;

    // 0x180b915c2: sub r9, rax
    r9 = v10349;

    // 0x180b915d2: add rsi, rcx
    rsi = v10195;

    // 0x180b915d5: add rsi, rdi
    rsi = v10375;

    // 0x180b915d8: add rsi, r8
    rsi = v10383;

    // 0x180b915db: add rsi, rax
    rsi = v10391;

    // 0x180b915f6: add rax, rbx
    rax = v10409;

    // 0x180b91613: or r9, r14
    r9 = v10054;

    // 0x180b91616: mov rax, qword ptr [rbp - 0x90]
    rax = v7337;

    // 0x180b9161d: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v7403;

    // 0x180b91624: sub rax, rcx
    rax = t73;

    // 0x180b91627: or r9, r15
    r9 = v10471;

    // 0x180b9162a: or r9, rdx
    r9 = v10490;

    // 0x180b9162d: imul r9, rax
    r9 = v10482;

    // 0x180b91631: add r9, rcx
    r9 = t74;

    // 0x180b91643: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8014;

    // 0x180b9164d: mov rax, qword ptr [rbp - 0x60]
    rax = v6227;

    // 0x180b91651: mov r10, qword ptr [rbp - 0x28]
    r10 = v7688;

    // 0x180b91658: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6131;

    // 0x180b9165f: mov r8, qword ptr [rbp - 0x30]
    r8 = v7675;

    // 0x180b9166e: mov rsi, rdi
    rsi = v10529;

    // 0x180b91679: mov r14, rdi
    r14 = v10579;

    // 0x180b9167c: add r14, rax
    r14 = v10547;

    // 0x180b9167f: mov r13, rsi
    r13 = v10575;

    // 0x180b91685: mov rdx, rdi
    rdx = v10579;

    // 0x180b91690: sbb rcx, rsi
    rcx = v10613;

    // 0x180b91693: mov rax, qword ptr [rbp - 0x208]
    rax = v7263;

    // 0x180b9169a: sub rax, rdi
    rax = v10623;

    // 0x180b9169d: mov rdi, qword ptr [rbp - 0x210]
    rdi = v7286;

    // 0x180b916a4: sbb rdi, rsi
    rdi = v10633;

    // 0x180b916aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8418;

    // 0x180b916b6: add r14, rax
    r14 = v10585;

    // 0x180b916b9: mov rsi, rax
    rsi = v10651;

    // 0x180b916bf: mov rax, qword ptr [rbp - 0x238]
    rax = v7090;

    // 0x180b916c6: mov rbx, qword ptr [rbp - 0x150]
    rbx = v10076;

    // 0x180b916e6: sub rdx, rsi
    rdx = v10605;

    // 0x180b916e9: sbb rcx, rdi
    rcx = v10615;

    // 0x180b916f4: mov rax, r10
    rax = v10551;

    // 0x180b916f7: add rax, rdx
    rax = v10739;

    // 0x180b916fe: mov r10, r8
    r10 = v10563;

    // 0x180b91701: adc r10, rcx
    r10 = v10760;

    // 0x180b91718: mov r8, rax
    r8 = v10741;

    // 0x180b9171f: add r14, r8
    r14 = v10655;

    // 0x180b91728: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3950;

    // 0x180b9172f: mov rdi, r8
    rdi = v10800;

    // 0x180b9173a: sbb rsi, r10
    rsi = v10841;

    // 0x180b91747: mov rax, qword ptr [rbp - 0x228]
    rax = v7240;

    // 0x180b91753: mov r12, qword ptr [rbp - 0x218]
    r12 = v7423;

    // 0x180b9175a: add r12, rdx
    r12 = v10874;

    // 0x180b9175d: mov r15, qword ptr [rbp - 0x38]
    r15 = v7444;

    // 0x180b91761: adc r15, rcx
    r15 = t75;

    // 0x180b91764: sub r12, r8
    r12 = v10876;

    // 0x180b91767: sbb r15, r10
    r15 = t76;

    // 0x180b9177a: add r14, r12
    r14 = v10804;

    // 0x180b91780: mov rax, qword ptr [rbp - 0x188]
    rax = v2673;

    // 0x180b91787: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9958;

    // 0x180b91791: sub rdi, r12
    rdi = v10833;

    // 0x180b91794: sbb rsi, r15
    rsi = v10843;

    // 0x180b9179b: add rdi, qword ptr [rbp - 0x28]
    rdi = v10741;

    // 0x180b9179f: adc rsi, qword ptr [rbp - 0x30]
    rsi = v10762;

    // 0x180b917a3: mov r11, qword ptr [rbp - 0x148]
    r11 = v10432;

    // 0x180b917b1: mov r11, qword ptr [rbp - 0x80]
    r11 = v9306;

    // 0x180b917bd: add r14, rdi
    r14 = v10940;

    // 0x180b917c3: mov r11, qword ptr [rbp - 0x70]
    r11 = v4036;

    // 0x180b917ec: add rdx, qword ptr [rbp - 0x168]
    rdx = v7505;

    // 0x180b91801: sub rdx, r8
    rdx = v11096;

    // 0x180b91804: sbb rcx, r10
    rcx = v11104;

    // 0x180b91807: sub rdx, r12
    rdx = v11123;

    // 0x180b9180a: sbb rcx, qword ptr [rbp - 0x38]
    rcx = v11131;

    // 0x180b9180e: sub rdx, rdi
    rdx = v11139;

    // 0x180b91811: sbb rcx, rsi
    rcx = v11147;

    // 0x180b9181c: add rdx, r14
    rdx = v11037;

    // 0x180b91830: mov r12, rax
    r12 = v10956;

    // 0x180b91833: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6131;

    // 0x180b9183a: mov rax, rsi
    rax = v11219;

    // 0x180b9183d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6227;

    // 0x180b91844: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8367;

    // 0x180b9184c: add rdx, rcx
    rdx = v11223;

    // 0x180b9184f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6586;

    // 0x180b9185e: add rcx, r14
    rcx = v11257;

    // 0x180b91861: sub rax, rcx
    rax = v11225;

    // 0x180b91864: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8756;

    // 0x180b91868: or rcx, qword ptr [rbp - 0x88]
    rcx = v9111;

    // 0x180b9186f: mov r10, qword ptr [rbp - 0x80]
    r10 = v9306;

    // 0x180b91873: or rcx, r10
    rcx = v11286;

    // 0x180b9187a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6721;

    // 0x180b91881: sub rcx, r14
    rcx = v11301;

    // 0x180b91884: sub rcx, rax
    rcx = v11309;

    // 0x180b9188f: add r14, rdx
    r14 = v11239;

    // 0x180b91892: add r14, rax
    r14 = v11329;

    // 0x180b91895: add r14, rcx
    r14 = v11337;

    // 0x180b91898: mov r9, qword ptr [rbp - 0x178]
    r9 = v7716;

    // 0x180b9189f: mov rcx, rsi
    rcx = v11219;

    // 0x180b918a2: sub r9, rsi
    r9 = v11353;

    // 0x180b918ab: mov r13, qword ptr [rbp - 0x180]
    r13 = v7703;

    // 0x180b918b2: sbb r13, r11
    r13 = v11367;

    // 0x180b918b5: mov rax, qword ptr [rbp - 0x158]
    rax = v10451;

    // 0x180b918c8: mov rdi, rsi
    rdi = v11395;

    // 0x180b918d3: mov rax, rsi
    rax = v11408;

    // 0x180b918d6: add rax, rcx
    rax = v11355;

    // 0x180b918d9: mov rdx, rcx
    rdx = v11355;

    // 0x180b918dc: mov rcx, rdi
    rcx = v11404;

    // 0x180b918e2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7337;

    // 0x180b918e9: sub rbx, rdx
    rbx = v11434;

    // 0x180b918f2: sbb r8, r8
    r8 = t77;

    // 0x180b918f5: mov rdx, rsi
    rdx = v11408;

    // 0x180b918fb: sbb r11, rdi
    r11 = v11365;

    // 0x180b918fe: sub rbx, rsi
    rbx = v11436;

    // 0x180b91901: sbb r8, rdi
    r8 = t78;

    // 0x180b91904: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10824;

    // 0x180b91910: add rax, rbx
    rax = v11494;

    // 0x180b9191e: sub rdx, rbx
    rdx = v11456;

    // 0x180b91921: mov rsi, r11
    rsi = v11464;

    // 0x180b91924: sbb rsi, r8
    rsi = v11533;

    // 0x180b91927: mov r8, r9
    r8 = v11357;

    // 0x180b9192a: add r8, rdx
    r8 = v11525;

    // 0x180b9192d: mov rdi, r13
    rdi = v11369;

    // 0x180b9193b: add rax, r8
    rax = v11567;

    // 0x180b91941: sub rdx, r8
    rdx = v11525;

    // 0x180b91944: sbb rsi, rdi
    rsi = v11535;

    // 0x180b9194f: add rdx, rax
    rdx = v11571;

    // 0x180b91965: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7623;

    // 0x180b9196c: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7940;

    // 0x180b91983: mov rsi, rcx
    rsi = v11653;

    // 0x180b91993: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8756;

    // 0x180b9199b: add rcx, rax
    rcx = v11675;

    // 0x180b919cc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8367;

    // 0x180b919ec: add rcx, rdx
    rcx = v11751;

    // 0x180b919f4: sub rdx, rcx
    rdx = v11747;

    // 0x180b91a01: add rsi, rdx
    rsi = v11773;

    // 0x180b91a08: sub rdx, rsi
    rdx = v11765;

    // 0x180b91a15: add rdi, rdx
    rdi = v11795;

    // 0x180b91a20: sub rdx, rdi
    rdx = v11787;

    // 0x180b91a2d: add r8, rdx
    r8 = v11817;

    // 0x180b91a34: sub rdx, r8
    rdx = v11809;

    // 0x180b91a41: add r9, rdx
    r9 = v11839;

    // 0x180b91a4c: sub rdx, r9
    rdx = v11831;

    // 0x180b91a59: add r10, rdx
    r10 = v11861;

    // 0x180b91a64: add rax, qword ptr [rbp - 0x1b8]
    rax = v4775;

    // 0x180b91a6b: add rax, rcx
    rax = v11875;

    // 0x180b91a6e: add rax, rsi
    rax = v11883;

    // 0x180b91a71: add rax, rdi
    rax = v11891;

    // 0x180b91a74: add rax, r8
    rax = v11899;

    // 0x180b91a77: add rax, r9
    rax = v11907;

    // 0x180b91a7a: add rax, r10
    rax = v11915;

    // 0x180b91a98: pop rbp
    rbp = v2057;

    // 0x18039f0f7: mov rsp, r12
    rsp = v11217;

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
    rcx = v10141;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11014;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10508;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11345;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11991;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11989;

    // 0x180185aad: mov rdx, rcx
    rdx = v11989;

    // 0x180185ab0: imul rdx, rax
    rdx = t79;

    // 0x180185ab4: mov r15, rdx
    r15 = v12141;

    // 0x180185ab7: shr r15, 0x20
    r15 = t80;

    // 0x180185abb: mov rcx, rdx
    rcx = v12141;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t81;

    // 0x180185ac2: shr r15, cl
    r15 = t82;

    // 0x180185ac5: xor r15, rdx
    r15 = t83;

    // 0x180185ac8: imul r15, rax
    r15 = t84;

    // 0x180185acc: xor r15, rbx
    r15 = t85;

    // 0x180185ad9: imul rax, r15
    rax = t86;

    // 0x180185ae4: neg rax
    rax = t87;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t88;

    // 0x180185b00: neg rax
    rax = t89;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t90;

    // 0x180185b1c: neg rax
    rax = t91;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t92;

    // 0x180185b38: neg rax
    rax = t93;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t94;

    // 0x180185b57: xor r8, rbx
    r8 = t95;

    // 0x180185b5a: xor r8, rax
    r8 = t96;

    // 0x180185b67: imul rax, r15
    rax = t97;

    // 0x180185b72: sub r9, rax
    r9 = t98;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t99;
    *(uint8_t*)0x7fff001fee4e = t100;
    *(uint8_t*)0x7fff001fee4d = t101;
    *(uint8_t*)0x7fff001fee4c = t102;
    *(uint8_t*)0x7fff001fee4b = t103;
    *(uint8_t*)0x7fff001fee4a = t104;
    *(uint8_t*)0x7fff001fee49 = t105;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t106;
    *(uint8_t*)0x7fff001fee7e = t107;
    *(uint8_t*)0x7fff001fee7d = t108;
    *(uint8_t*)0x7fff001fee7c = t109;
    *(uint8_t*)0x7fff001fee7b = t110;
    *(uint8_t*)0x7fff001fee7a = t111;
    *(uint8_t*)0x7fff001fee79 = t112;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t113;
    *(uint8_t*)0x7fff001fee26 = t114;
    *(uint8_t*)0x7fff001fee25 = t115;
    *(uint8_t*)0x7fff001fee24 = t116;
    *(uint8_t*)0x7fff001fee23 = t117;
    *(uint8_t*)0x7fff001fee22 = t118;
    *(uint8_t*)0x7fff001fee21 = t119;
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
    *(uint8_t*)0x7fff001feebf = t120;
    *(uint8_t*)0x7fff001feebe = t121;
    *(uint8_t*)0x7fff001feebd = t122;
    *(uint8_t*)0x7fff001feebc = t123;
    *(uint8_t*)0x7fff001feebb = t124;
    *(uint8_t*)0x7fff001feeba = t125;
    *(uint8_t*)0x7fff001feeb9 = t126;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t127;
    *(uint8_t*)0x7fff001feec6 = t128;
    *(uint8_t*)0x7fff001feec5 = t129;
    *(uint8_t*)0x7fff001feec4 = t130;
    *(uint8_t*)0x7fff001feec3 = t131;
    *(uint8_t*)0x7fff001feec2 = t132;
    *(uint8_t*)0x7fff001feec1 = t133;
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
    *(uint8_t*)0x7fff001feee7 = t134;
    *(uint8_t*)0x7fff001feee6 = t135;
    *(uint8_t*)0x7fff001feee5 = t136;
    *(uint8_t*)0x7fff001feee4 = t137;
    *(uint8_t*)0x7fff001feee3 = t138;
    *(uint8_t*)0x7fff001feee2 = t139;
    *(uint8_t*)0x7fff001feee1 = t140;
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
    *(uint8_t*)0x7fff001feeff = t141;
    *(uint8_t*)0x7fff001feefe = t142;
    *(uint8_t*)0x7fff001feefd = t143;
    *(uint8_t*)0x7fff001feefc = t144;
    *(uint8_t*)0x7fff001feefb = t145;
    *(uint8_t*)0x7fff001feefa = t146;
    *(uint8_t*)0x7fff001feef9 = t147;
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
    *(uint8_t*)0x7fff001fef0f = t148;
    *(uint8_t*)0x7fff001fef0e = t149;
    *(uint8_t*)0x7fff001fef0d = t150;
    *(uint8_t*)0x7fff001fef0c = t151;
    *(uint8_t*)0x7fff001fef0b = t152;
    *(uint8_t*)0x7fff001fef0a = t153;
    *(uint8_t*)0x7fff001fef09 = t154;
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
    *(uint8_t*)0x7fff001fef37 = t155;
    *(uint8_t*)0x7fff001fef36 = t156;
    *(uint8_t*)0x7fff001fef35 = t157;
    *(uint8_t*)0x7fff001fef34 = t158;
    *(uint8_t*)0x7fff001fef33 = t159;
    *(uint8_t*)0x7fff001fef32 = t160;
    *(uint8_t*)0x7fff001fef31 = t161;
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
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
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
    *(uint8_t*)0x7fff001fef7f = t169;
    *(uint8_t*)0x7fff001fef7e = t170;
    *(uint8_t*)0x7fff001fef7d = t171;
    *(uint8_t*)0x7fff001fef7c = t172;
    *(uint8_t*)0x7fff001fef7b = t173;
    *(uint8_t*)0x7fff001fef7a = t174;
    *(uint8_t*)0x7fff001fef79 = t175;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t176;
    *(uint8_t*)0x7fff001fefbe = t177;
    *(uint8_t*)0x7fff001fefbd = t178;
    *(uint8_t*)0x7fff001fefbc = t179;
    *(uint8_t*)0x7fff001fefbb = t180;
    *(uint8_t*)0x7fff001fefba = t181;
    *(uint8_t*)0x7fff001fefb9 = t182;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b33f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180131818: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180131829: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b8fdfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t176;
    *(uint8_t*)0x7fff001fee36 = t177;
    *(uint8_t*)0x7fff001fee35 = t178;
    *(uint8_t*)0x7fff001fee34 = t179;
    *(uint8_t*)0x7fff001fee33 = t180;
    *(uint8_t*)0x7fff001fee32 = t181;
    *(uint8_t*)0x7fff001fee31 = t182;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b8fe0f: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x180b8fe22: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180b8fe35: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2838;

    // 0x180b8fe3f: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180b8fe45: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180b8fe5f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2917;

    // 0x180b8fe63: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8ff96: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b8ffa3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3298;

    // 0x180b8ffb8: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe4920e7dfad6a52b;

    // 0x180b8ffbb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180b8ffcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe4920e7dfad6a52c;

    // 0x180b8ffd6: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x180b8ffe3: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x180b8fff8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3401;

    // 0x180b8fffe: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180b90006: cmp r15d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90021: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3474;

    // 0x180b90025: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90146: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfc13fa562510b731;

    // 0x180b90153: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3851;

    // 0x180b9017b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa48934f973806a29;

    // 0x180b90181: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3920;

    // 0x180b90194: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa48934f973806a2a;

    // 0x180b9019a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3950;

    // 0x180b901b6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3987;

    // 0x180b901c9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5bce2ae10b716486;

    // 0x180b901cf: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x2e;
    *(uint8_t*)0x7fff001fedf6 = 0x79;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x9f;
    *(uint8_t*)0x7fff001fedf3 = 0x78;
    *(uint8_t*)0x7fff001fedf2 = 0xd0;
    *(uint8_t*)0x7fff001fedf1 = 0xd5;
    *(uint64_t*)0x7fff001fedf0 = v3359;

    // 0x180b901d6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4036;

    // 0x180b901ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4055;

    // 0x180b90202: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4084;

    // 0x180b90206: cmp r10, rcx
    *(bytes<0>*)<sym> = v4075;

    // 0x180b90321: cmp r12, rax
    *(bytes<0>*)<sym> = 0x74622d26eb92ebee;

    // 0x180b90339: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4452;

    // 0x180b90385: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v4554;

    // 0x180b903de: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4669;

    // 0x180b90444: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xb6;
    *(uint64_t*)0x7fff001fec78 = v4775;

    // 0x180b90469: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4820;

    // 0x180b90474: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4839;

    // 0x180b90485: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4856;

    // 0x180b90490: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4875;

    // 0x180b904a8: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b904c1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90505: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9051b: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90572: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v5189;

    // 0x180b9058a: cmp rdx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b905ee: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5400;

    // 0x180b90610: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b9062e: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90652: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5527;

    // 0x180b90667: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v5557;

    // 0x180b9067f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5590;

    // 0x180b906a4: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x28;

    // 0x180b906b7: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b906e9: cmp eax, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180b90701: cmp edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90756: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5899;

    // 0x180b9076e: cmp rdi, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b907c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6072;

    // 0x180b907d6: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v6093;

    // 0x180b907e6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6116;

    // 0x180b907fd: cmp edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b90815: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9085e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint64_t*)0x7fff001fed08 = v6255;

    // 0x180b9086f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6227;

    // 0x180b90887: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v6319;

    // 0x180b90895: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v6338;

    // 0x180b908a3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6131;

    // 0x180b908b4: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b908c9: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90902: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b9091a: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90943: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6586;

    // 0x180b9097e: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v6666;

    // 0x180b90996: cmp rdi, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = v6689;

    // 0x180b909ab: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6721;

    // 0x180b90a36: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v6894;

    // 0x180b90a49: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6922;

    // 0x180b90a52: cmp r8d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a66: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b90a8f: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v7020;

    // 0x180b90a9b: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v7046;

    // 0x180b90abc: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xec;
    *(uint64_t*)0x7fff001febf8 = v7090;

    // 0x180b90add: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v7116;

    // 0x180b90aed: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0xff;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0xff;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0xff;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xff;
    *(uint64_t*)0x7fff001fec10 = v7137;

    // 0x180b90b50: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x69;
    *(uint8_t*)0x7fff001fec0e = 0xce;
    *(uint8_t*)0x7fff001fec0d = 0x3;
    *(uint8_t*)0x7fff001fec0c = 0xe4;
    *(uint8_t*)0x7fff001fec0b = 0xdc;
    *(uint8_t*)0x7fff001fec0a = 0x6e;
    *(uint8_t*)0x7fff001fec09 = 0x47;
    *(uint64_t*)0x7fff001fec08 = v7240;

    // 0x180b90b65: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v7263;

    // 0x180b90b79: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7286;

    // 0x180b90bc0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t183;
    *(uint8_t*)0x7fff001feda6 = t184;
    *(uint8_t*)0x7fff001feda5 = t185;
    *(uint8_t*)0x7fff001feda4 = t186;
    *(uint8_t*)0x7fff001feda3 = t187;
    *(uint8_t*)0x7fff001feda2 = t188;
    *(uint8_t*)0x7fff001feda1 = t189;
    *(uint64_t*)0x7fff001feda0 = v7337;

    // 0x180b90bcb: cmp r13, rbx
    *(bytes<0>*)<sym> = t190;

    // 0x180b90bce: adc esi, 0
    *(bytes<0>*)<sym> = t191;

    // 0x180b90bd8: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t192;
    *(uint8_t*)0x7fff001fec46 = t193;
    *(uint8_t*)0x7fff001fec45 = t194;
    *(uint8_t*)0x7fff001fec44 = t195;
    *(uint8_t*)0x7fff001fec43 = t196;
    *(uint8_t*)0x7fff001fec42 = t197;
    *(uint8_t*)0x7fff001fec41 = t198;
    *(uint64_t*)0x7fff001fec40 = v7403;

    // 0x180b90be5: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = t199;
    *(uint8_t*)0x7fff001fec1e = t200;
    *(uint8_t*)0x7fff001fec1d = t201;
    *(uint8_t*)0x7fff001fec1c = t202;
    *(uint8_t*)0x7fff001fec1b = t203;
    *(uint8_t*)0x7fff001fec1a = t204;
    *(uint8_t*)0x7fff001fec19 = t205;
    *(uint64_t*)0x7fff001fec18 = v7423;

    // 0x180b90bf2: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t206;
    *(uint8_t*)0x7fff001fedfe = t207;
    *(uint8_t*)0x7fff001fedfd = t208;
    *(uint8_t*)0x7fff001fedfc = t209;
    *(uint8_t*)0x7fff001fedfb = t210;
    *(uint8_t*)0x7fff001fedfa = t211;
    *(uint8_t*)0x7fff001fedf9 = t212;
    *(uint64_t*)0x7fff001fedf8 = v7444;

    // 0x180b90c11: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7505;

    // 0x180b90c1e: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7526;

    // 0x180b90c3c: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7585;

    // 0x180b90c46: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v7604;

    // 0x180b90c50: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x55;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x61;
    *(uint8_t*)0x7fff001fed89 = 0x7a;
    *(uint64_t*)0x7fff001fed88 = v7623;

    // 0x180b90c5b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t213;
    *(uint8_t*)0x7fff001fec56 = t214;
    *(uint8_t*)0x7fff001fec55 = t215;
    *(uint8_t*)0x7fff001fec54 = t216;
    *(uint8_t*)0x7fff001fec53 = t217;
    *(uint8_t*)0x7fff001fec52 = t218;
    *(uint8_t*)0x7fff001fec51 = t219;
    *(uint64_t*)0x7fff001fec50 = v7636;

    // 0x180b90c69: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t220;
    *(uint8_t*)0x7fff001fec4e = t221;
    *(uint8_t*)0x7fff001fec4d = t222;
    *(uint8_t*)0x7fff001fec4c = t223;
    *(uint8_t*)0x7fff001fec4b = t224;
    *(uint8_t*)0x7fff001fec4a = t225;
    *(uint8_t*)0x7fff001fec49 = t226;
    *(uint64_t*)0x7fff001fec48 = v7649;

    // 0x180b90c77: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t227;
    *(uint8_t*)0x7fff001fec5e = t228;
    *(uint8_t*)0x7fff001fec5d = t229;
    *(uint8_t*)0x7fff001fec5c = t230;
    *(uint8_t*)0x7fff001fec5b = t231;
    *(uint8_t*)0x7fff001fec5a = t232;
    *(uint8_t*)0x7fff001fec59 = t233;
    *(uint64_t*)0x7fff001fec58 = v7662;

    // 0x180b90c85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7675;

    // 0x180b90c90: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7688;

    // 0x180b90ca2: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7703;

    // 0x180b90cb0: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7716;

    // 0x180b90cc5: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec97 = t234;
    *(uint8_t*)0x7fff001fec96 = t235;
    *(uint8_t*)0x7fff001fec95 = t236;
    *(uint8_t*)0x7fff001fec94 = t237;
    *(uint8_t*)0x7fff001fec93 = t238;
    *(uint8_t*)0x7fff001fec92 = t239;
    *(uint8_t*)0x7fff001fec91 = t240;
    *(uint64_t*)0x7fff001fec90 = v7701;

    // 0x180b90d0e: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fec90 = v7792;

    // 0x180b90d93: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x89;
    *(uint8_t*)0x7fff001fecc6 = 0x7a;
    *(uint8_t*)0x7fff001fecc5 = 0x8e;
    *(uint8_t*)0x7fff001fecc4 = 0x70;
    *(uint8_t*)0x7fff001fecc3 = 0x90;
    *(uint8_t*)0x7fff001fecc2 = 0xa8;
    *(uint8_t*)0x7fff001fecc1 = 0x82;
    *(uint64_t*)0x7fff001fecc0 = v7940;

    // 0x180b90db8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfdb590d24e71997;

    // 0x180b90dd0: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x180b90ddc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8014;

    // 0x180b90e2c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9133ade8d0a86094;

    // 0x180b90e32: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x180b90e82: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa6e2e7625f39faf;

    // 0x180b90e9e: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x180b90eaa: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180b90f1a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8367;

    // 0x180b90f46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8418;

    // 0x180b90f60: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xfc;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xef;
    *(uint8_t*)0x7fff001fed64 = 0x58;
    *(uint8_t*)0x7fff001fed63 = 0x84;
    *(uint8_t*)0x7fff001fed62 = 0xc5;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v8456;

    // 0x180b90f6d: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180b90fb8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xd8;
    *(uint8_t*)0x7fff001fed6e = 0xaf;
    *(uint8_t*)0x7fff001fed6d = 0xa;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x6f;
    *(uint8_t*)0x7fff001fed6a = 0x8f;
    *(uint8_t*)0x7fff001fed69 = 0x50;
    *(uint64_t*)0x7fff001fed68 = v8563;

    // 0x180b90fc5: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180b91002: mov dword ptr [rcx + rax], edi
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180b9101e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xaa;
    *(uint8_t*)0x7fff001fed3e = 0x8a;
    *(uint8_t*)0x7fff001fed3d = 0xe;
    *(uint8_t*)0x7fff001fed3c = 0x13;
    *(uint8_t*)0x7fff001fed3b = 0xbe;
    *(uint8_t*)0x7fff001fed3a = 0xab;
    *(uint8_t*)0x7fff001fed39 = 0xd1;
    *(uint64_t*)0x7fff001fed38 = v8676;

    // 0x180b9102b: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180b91062: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8756;

    // 0x180b91070: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x1b;
    *(uint8_t*)0x7fff001fecf6 = 0x88;
    *(uint8_t*)0x7fff001fecf5 = 0xe;
    *(uint8_t*)0x7fff001fecf4 = 0x6e;
    *(uint8_t*)0x7fff001fecf3 = 0xad;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0x91;
    *(uint64_t*)0x7fff001fecf0 = v8787;

    // 0x180b910c2: mov ecx, esi
    *(bytes<0>*)<sym> = t241;

    // 0x180b910f8: mov ecx, esi
    *(bytes<0>*)<sym> = t242;

    // 0x180b91117: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t243;
    *(uint8_t*)0x7fff001fec66 = t244;
    *(uint8_t*)0x7fff001fec65 = t245;
    *(uint8_t*)0x7fff001fec64 = t246;
    *(uint8_t*)0x7fff001fec63 = t247;
    *(uint8_t*)0x7fff001fec62 = t248;
    *(uint8_t*)0x7fff001fec61 = t249;
    *(uint64_t*)0x7fff001fec60 = v8987;

    // 0x180b91141: mov ecx, esi
    *(bytes<0>*)<sym> = t250;

    // 0x180b9115d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t251;
    *(uint8_t*)0x7fff001fed76 = t252;
    *(uint8_t*)0x7fff001fed75 = t253;
    *(uint8_t*)0x7fff001fed74 = t254;
    *(uint8_t*)0x7fff001fed73 = t255;
    *(uint8_t*)0x7fff001fed72 = t256;
    *(uint8_t*)0x7fff001fed71 = t257;
    *(uint64_t*)0x7fff001fed70 = v9072;

    // 0x180b9117e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9111;

    // 0x180b911b8: mov ecx, esi
    *(bytes<0>*)<sym> = t258;

    // 0x180b911d2: mov qword ptr [r15 + rsi], rcx
    *(uint64_t*)0x7fff001fec90 = v9186;

    // 0x180b911f2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t259;
    *(uint8_t*)0x7fff001fed1e = t260;
    *(uint8_t*)0x7fff001fed1d = t261;
    *(uint8_t*)0x7fff001fed1c = t262;
    *(uint8_t*)0x7fff001fed1b = t263;
    *(uint8_t*)0x7fff001fed1a = t264;
    *(uint8_t*)0x7fff001fed19 = t265;
    *(uint64_t*)0x7fff001fed18 = v9237;

    // 0x180b91222: mov ecx, esi
    *(bytes<0>*)<sym> = t266;

    // 0x180b9122d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9306;

    // 0x180b9123e: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8903;

    // 0x180b91248: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9124;

    // 0x180b912f3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9541;

    // 0x180b9130d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x380256ae49564b59;

    // 0x180b91316: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180b91361: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe92c14b8a38417d5;

    // 0x180b91368: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180b913ad: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x80;
    *(uint8_t*)0x7fff001fec92 = 0x2e;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v9736;

    // 0x180b913c7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc106787897a021a2;

    // 0x180b913d0: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180b91448: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9855;

    // 0x180b91456: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0x42;
    *(uint8_t*)0x7fff001fed9d = 0x8d;
    *(uint8_t*)0x7fff001fed9c = 0xb2;
    *(uint8_t*)0x7fff001fed9b = 0x61;
    *(uint8_t*)0x7fff001fed9a = 0xf9;
    *(uint8_t*)0x7fff001fed99 = 0xa4;
    *(uint64_t*)0x7fff001fed98 = v9958;

    // 0x180b914dd: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10076;

    // 0x180b91501: movzx r11d, cl
    *(bytes<0>*)<sym> = t267;
    *(bytes<0>*)<sym> = t268;

    // 0x180b91505: and r11d, eax
    *(bytes<0>*)<sym> = t269;

    // 0x180b915eb: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10005;

    // 0x180b915f9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10432;

    // 0x180b91608: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10451;

    // 0x180b91649: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10529;

    // 0x180b916cd: movups xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0x98;
    *(uint8_t*)0x7fff001fec86 = 0x95;
    *(uint8_t*)0x7fff001fec85 = 0x8a;
    *(uint8_t*)0x7fff001fec84 = 0x8a;
    *(uint8_t*)0x7fff001fec83 = 0x8a;
    *(uint8_t*)0x7fff001fec82 = 0xd4;
    *(uint8_t*)0x7fff001fec81 = 0x5e;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff98958a8a8ad45efc;

    // 0x180b916fa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v10741;

    // 0x180b91704: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v10762;

    // 0x180b91710: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10714;

    // 0x180b9174e: movups xmmword ptr [r12 + rax], xmm1
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint8_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint128_t*)0x7fff001ff160 = 0x10;

    // 0x180b9176a: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10824;

    // 0x180b91772: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10921;

    // 0x180b9178e: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0x61;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0xa4;
    *(uint64_t*)0x7fff001fee40 = v10958;

    // 0x180b91797: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v10141;

    // 0x180b917aa: mov qword ptr [rax + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11014;

    // 0x180b917fa: mov qword ptr [rax + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t277;
    *(uint8_t*)0x7fff001feefe = t278;
    *(uint8_t*)0x7fff001feefd = t279;
    *(uint8_t*)0x7fff001feefc = t280;
    *(uint8_t*)0x7fff001feefb = t281;
    *(uint8_t*)0x7fff001feefa = t282;
    *(uint8_t*)0x7fff001feef9 = t283;
    *(uint64_t*)0x7fff001feef8 = v10508;

    // 0x180b91822: mov qword ptr [rax + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11187;

    // 0x180b91829: mov qword ptr [rax + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11179;

    // 0x180b91916: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11345;

    // 0x180b91955: mov qword ptr [r12 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v11619;

    // 0x180b9195d: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11611;

    // 0x180b9199e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11689;

    // 0x180b919ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11718;

    // 0x18039f0fa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18039f0ff;

    // 0x18039f107: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x18039f10c;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t284;
    *(uint8_t*)0x7fff001feff6 = t285;
    *(uint8_t*)0x7fff001feff5 = t286;
    *(uint8_t*)0x7fff001feff4 = t287;
    *(uint8_t*)0x7fff001feff3 = t288;
    *(uint8_t*)0x7fff001feff2 = t289;
    *(uint8_t*)0x7fff001feff1 = t290;
    *(uint64_t*)0x7fff001feff0 = v11997;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t291;
    *(uint8_t*)0x7fff001fefee = t292;
    *(uint8_t*)0x7fff001fefed = t293;
    *(uint8_t*)0x7fff001fefec = t294;
    *(uint8_t*)0x7fff001fefeb = t295;
    *(uint8_t*)0x7fff001fefea = t296;
    *(uint8_t*)0x7fff001fefe9 = t297;
    *(uint64_t*)0x7fff001fefe8 = v12001;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12011;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t298;
    *(uint8_t*)0x7fff001fefde = t299;
    *(uint8_t*)0x7fff001fefdd = t300;
    *(uint8_t*)0x7fff001fefdc = t301;
    *(uint8_t*)0x7fff001fefdb = t302;
    *(uint8_t*)0x7fff001fefda = t303;
    *(uint8_t*)0x7fff001fefd9 = t304;
    *(uint64_t*)0x7fff001fefd8 = v12017;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t305;
    *(uint8_t*)0x7fff001fefd6 = t306;
    *(uint8_t*)0x7fff001fefd5 = t307;
    *(uint8_t*)0x7fff001fefd4 = t308;
    *(uint8_t*)0x7fff001fefd3 = t309;
    *(uint8_t*)0x7fff001fefd2 = t310;
    *(uint8_t*)0x7fff001fefd1 = t311;
    *(uint64_t*)0x7fff001fefd0 = v11975;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t312;
    *(uint8_t*)0x7fff001fefce = t313;
    *(uint8_t*)0x7fff001fefcd = t314;
    *(uint8_t*)0x7fff001fefcc = t315;
    *(uint8_t*)0x7fff001fefcb = t316;
    *(uint8_t*)0x7fff001fefca = t317;
    *(uint8_t*)0x7fff001fefc9 = t318;
    *(uint64_t*)0x7fff001fefc8 = v12009;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;
```
