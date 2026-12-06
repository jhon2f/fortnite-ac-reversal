# Devirtualized pseudocode — chain driver_1403e4956

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e4956` |
| seed | `0x61bc15c69fbf6e44` |
| insns_emulated | `3462` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 6141 |
| stmts after lifting | 2330 |
| constant-only writes before fold | 1460 |
| constant-only writes after fold  | 1460 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2820)
    t2 = (v2848 * v2821)
    t3 = (v2901 - v2850)
    t4 = (v2917 + v2850)
    t5 = (v3200 * v2821)
    t6 = (v3208 - v3204)
    t7 = (v3224 + v3204)
    t8 = (v3282 * v3202)
    t9 = (v3288 - v3284)
   t10 = (v3304 + v3284)
   t11 = (v3351 * v3202)
   t12 = (v3334 + v3353)
   t13 = (v3359 - v3366)
   t14 = (v3382 + v3374)
   t15 = (v3433 - v3353)
   t16 = (v3366 + v2794)
   t17 = (v3606 * v3202)
   t18 = (v3629 + v3614)
   t19 = (v3659 + v3651)
   t20 = concat(extract<63:8>(v3614), 0x1)
   t21 = (v4097 * v3202)
   t22 = (v4115 + v4123)
   t23 = (v6237 - v6239)
   t24 = (v6369 + v6239)
   t25 = (v6690 - v6681)
   t26 = (v6702 & v6700)
   t27 = (v6711 & v6700)
   t28 = (v6729 >> 0x24)
   t29 = zext<?>(v6740)
   t30 = zext<?>(v6756)
   t31 = (v6700 & v6692)
   t32 = zext<?>(v6780)
   t33 = (v6781 << 0x24)
   t34 = (v6789 | v6765)
   t35 = (v6803 - v6796)
   t36 = (v6688 & v6817)
   t37 = (v6835 >> 0x22)
   t38 = zext<?>(v6853)
   t39 = zext<?>(v6869)
   t40 = (v6692 & v6817)
   t41 = zext<?>(v6893)
   t42 = (v6894 << 0x22)
   t43 = (v6902 | v6878)
   t44 = (v6916 - v6796)
   t45 = -(v6679)
   t46 = (v6909 - v7122)
   t47 = concat(extract<63:8>(v6979), ~(extract<7:0>(v2820)))
   t48 = concat(extract<63:8>(v6979), (~(extract<7:0>(v2820)) | 0x1))
   t49 = zext<?>(v7217)
   t50 = -(v7305)
   t51 = (v7315 + v7305)
   t52 = (v7834 * v7832)
   t53 = (v7840 >> 0x20)
   t54 = (v7849 >> 0x3c)
   t55 = (v7842 >> (zext<64>(extract<7:0>(v7851)) & 0x3f))
   t56 = (v7858 ^ v7836)
   t57 = (v7867 * v7832)
   t58 = (v7874 ^ v7828)
   t59 = (v7899 * v7878)
   t60 = -(v7901)
   t61 = (v7917 * v7878)
   t62 = (v7923 ^ v7828)
   t63 = (v7925 ^ v7919)
   t64 = (v7939 * v7878)
   t65 = (v7945 - v7941)
   t66 = extract<63:56>(v2048)
   t67 = extract<55:48>(v2048)
   t68 = extract<47:40>(v2048)
   t69 = extract<39:32>(v2048)
   t70 = extract<31:24>(v2048)
   t71 = extract<23:16>(v2048)
   t72 = extract<15:8>(v2048)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2054)
   t81 = extract<55:48>(v2054)
   t82 = extract<47:40>(v2054)
   t83 = extract<39:32>(v2054)
   t84 = extract<31:24>(v2054)
   t85 = extract<23:16>(v2054)
   t86 = extract<15:8>(v2054)
   t87 = extract<63:56>(v2058)
   t88 = extract<55:48>(v2058)
   t89 = extract<47:40>(v2058)
   t90 = extract<39:32>(v2058)
   t91 = extract<31:24>(v2058)
   t92 = extract<23:16>(v2058)
   t93 = extract<15:8>(v2058)
   t94 = extract<63:56>(v2056)
   t95 = extract<55:48>(v2056)
   t96 = extract<47:40>(v2056)
   t97 = extract<39:32>(v2056)
   t98 = extract<31:24>(v2056)
   t99 = extract<23:16>(v2056)
  t100 = extract<15:8>(v2056)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2053)
  t109 = extract<55:48>(v2053)
  t110 = extract<47:40>(v2053)
  t111 = extract<39:32>(v2053)
  t112 = extract<31:24>(v2053)
  t113 = extract<23:16>(v2053)
  t114 = extract<15:8>(v2053)
  t115 = extract<63:56>(v2055)
  t116 = extract<55:48>(v2055)
  t117 = extract<47:40>(v2055)
  t118 = extract<39:32>(v2055)
  t119 = extract<31:24>(v2055)
  t120 = extract<23:16>(v2055)
  t121 = extract<15:8>(v2055)
  t122 = extract<63:56>(v2057)
  t123 = extract<55:48>(v2057)
  t124 = extract<47:40>(v2057)
  t125 = extract<39:32>(v2057)
  t126 = extract<31:24>(v2057)
  t127 = extract<23:16>(v2057)
  t128 = extract<15:8>(v2057)
  t129 = extract<63:56>(v2403)
  t130 = extract<55:48>(v2403)
  t131 = extract<47:40>(v2403)
  t132 = extract<39:32>(v2403)
  t133 = extract<31:24>(v2403)
  t134 = extract<23:16>(v2403)
  t135 = extract<15:8>(v2403)
  t136 = extract<63:56>(v2059)
  t137 = extract<55:48>(v2059)
  t138 = extract<47:40>(v2059)
  t139 = extract<39:32>(v2059)
  t140 = extract<31:24>(v2059)
  t141 = extract<23:16>(v2059)
  t142 = extract<15:8>(v2059)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = extract<63:56>(v2796)
  t151 = extract<55:48>(v2796)
  t152 = extract<47:40>(v2796)
  t153 = extract<39:32>(v2796)
  t154 = extract<31:24>(v2796)
  t155 = extract<23:16>(v2796)
  t156 = extract<15:8>(v2796)
  t157 = (extract<31:0>(v2796) >> 0x1f)
  t158 = extract<63:56>(v2969)
  t159 = extract<55:48>(v2969)
  t160 = extract<47:40>(v2969)
  t161 = extract<39:32>(v2969)
  t162 = extract<31:24>(v2969)
  t163 = extract<23:16>(v2969)
  t164 = extract<15:8>(v2969)
  t165 = extract<63:56>(v2982)
  t166 = extract<55:48>(v2982)
  t167 = extract<47:40>(v2982)
  t168 = extract<39:32>(v2982)
  t169 = extract<31:24>(v2982)
  t170 = extract<23:16>(v2982)
  t171 = extract<15:8>(v2982)
  t172 = extract<63:56>(v3008)
  t173 = extract<55:48>(v3008)
  t174 = extract<47:40>(v3008)
  t175 = extract<39:32>(v3008)
  t176 = extract<31:24>(v3008)
  t177 = extract<23:16>(v3008)
  t178 = extract<15:8>(v3008)
  t179 = extract<63:56>(v3021)
  t180 = extract<55:48>(v3021)
  t181 = extract<47:40>(v3021)
  t182 = extract<39:32>(v3021)
  t183 = extract<31:24>(v3021)
  t184 = extract<23:16>(v3021)
  t185 = extract<15:8>(v3021)
  t186 = extract<63:56>(v3073)
  t187 = extract<55:48>(v3073)
  t188 = extract<47:40>(v3073)
  t189 = extract<39:32>(v3073)
  t190 = extract<31:24>(v3073)
  t191 = extract<23:16>(v3073)
  t192 = extract<15:8>(v3073)
  t193 = extract<63:56>(v3099)
  t194 = extract<55:48>(v3099)
  t195 = extract<47:40>(v3099)
  t196 = extract<39:32>(v3099)
  t197 = extract<31:24>(v3099)
  t198 = extract<23:16>(v3099)
  t199 = extract<15:8>(v3099)
  t200 = extract<63:56>(v3112)
  t201 = extract<55:48>(v3112)
  t202 = extract<47:40>(v3112)
  t203 = extract<39:32>(v3112)
  t204 = extract<31:24>(v3112)
  t205 = extract<23:16>(v3112)
  t206 = extract<15:8>(v3112)
  t207 = extract<63:56>(v3125)
  t208 = extract<55:48>(v3125)
  t209 = extract<47:40>(v3125)
  t210 = extract<39:32>(v3125)
  t211 = extract<31:24>(v3125)
  t212 = extract<23:16>(v3125)
  t213 = extract<15:8>(v3125)
  t214 = extract<63:56>(v3164)
  t215 = extract<55:48>(v3164)
  t216 = extract<47:40>(v3164)
  t217 = extract<39:32>(v3164)
  t218 = extract<31:24>(v3164)
  t219 = extract<23:16>(v3164)
  t220 = extract<15:8>(v3164)
  t221 = extract<63:56>(v3202)
  t222 = extract<55:48>(v3202)
  t223 = extract<47:40>(v3202)
  t224 = extract<39:32>(v3202)
  t225 = extract<31:24>(v2820)
  t226 = extract<23:16>(v2820)
  t227 = extract<15:8>(v2820)
  t228 = extract<63:56>(v6373)
  t229 = extract<55:48>(v6373)
  t230 = extract<47:40>(v6373)
  t231 = extract<39:32>(v6373)
  t232 = extract<31:24>(v6373)
  t233 = extract<23:16>(v6373)
  t234 = extract<15:8>(v6373)
  t235 = extract<63:56>(v6450)
  t236 = extract<55:48>(v6450)
  t237 = extract<47:40>(v6450)
  t238 = extract<39:32>(v6450)
  t239 = extract<31:24>(v6450)
  t240 = extract<23:16>(v6450)
  t241 = extract<15:8>(v6450)
  t242 = extract<63:56>(v6485)
  t243 = extract<55:48>(v6485)
  t244 = extract<47:40>(v6485)
  t245 = extract<39:32>(v6485)
  t246 = extract<31:24>(v6485)
  t247 = extract<23:16>(v6485)
  t248 = extract<15:8>(v6485)
  t249 = extract<31:0>(v6731)
  t250 = (v6713 - v6704)
  t251 = (extract<31:0>(v6731) + zext<?>(v6750))
  t252 = (v6713 - v6765)
  t253 = (v6756 - (v6740 + zext<?>(v6774)))
  t254 = extract<31:0>(v6837)
  t255 = (extract<31:0>(v6837) + zext<?>(v6863))
  t256 = (v6828 - v6878)
  t257 = (v6869 - (v6853 + zext<?>(v6887)))
  t258 = extract<63:56>(v6948)
  t259 = extract<55:48>(v6948)
  t260 = extract<47:40>(v6948)
  t261 = extract<39:32>(v6948)
  t262 = extract<31:24>(v6948)
  t263 = extract<23:16>(v6948)
  t264 = extract<15:8>(v6948)
  t265 = extract<63:56>(v7054)
  t266 = extract<55:48>(v7054)
  t267 = extract<47:40>(v7054)
  t268 = extract<39:32>(v7054)
  t269 = extract<31:24>(v7054)
  t270 = extract<23:16>(v7054)
  t271 = extract<15:8>(v7054)
  t272 = extract<63:56>(v7089)
  t273 = extract<55:48>(v7089)
  t274 = extract<47:40>(v7089)
  t275 = extract<39:32>(v7089)
  t276 = extract<31:24>(v7089)
  t277 = extract<23:16>(v7089)
  t278 = extract<15:8>(v7089)
  t279 = extract<63:56>(v7142)
  t280 = extract<55:48>(v7142)
  t281 = extract<47:40>(v7142)
  t282 = extract<39:32>(v7142)
  t283 = extract<31:24>(v7142)
  t284 = extract<23:16>(v7142)
  t285 = extract<15:8>(v7142)
  t286 = (~(extract<7:0>(v2820)) | 0x1)
  t287 = zext<?>(v7216)
  t288 = extract<63:56>(v7166)
  t289 = extract<55:48>(v7166)
  t290 = extract<47:40>(v7166)
  t291 = extract<39:32>(v7166)
  t292 = extract<31:24>(v7166)
  t293 = extract<23:16>(v7166)
  t294 = extract<15:8>(v7166)
  t295 = extract<63:56>(v7319)
  t296 = extract<55:48>(v7319)
  t297 = extract<47:40>(v7319)
  t298 = extract<39:32>(v7319)
  t299 = extract<31:24>(v7319)
  t300 = extract<23:16>(v7319)
  t301 = extract<15:8>(v7319)
  t302 = extract<63:56>(v7706)
  t303 = extract<55:48>(v7706)
  t304 = extract<47:40>(v7706)
  t305 = extract<39:32>(v7706)
  t306 = extract<31:24>(v7706)
  t307 = extract<23:16>(v7706)
  t308 = extract<15:8>(v7706)
  t309 = extract<63:56>(v7714)
  t310 = extract<55:48>(v7714)
  t311 = extract<47:40>(v7714)
  t312 = extract<39:32>(v7714)
  t313 = extract<31:24>(v7714)
  t314 = extract<23:16>(v7714)
  t315 = extract<15:8>(v7714)
  t316 = extract<63:56>(v7746)
  t317 = extract<55:48>(v7746)
  t318 = extract<47:40>(v7746)
  t319 = extract<39:32>(v7746)
  t320 = extract<31:24>(v7746)
  t321 = extract<23:16>(v7746)
  t322 = extract<15:8>(v7746)
  t323 = extract<63:56>(v7744)
  t324 = extract<55:48>(v7744)
  t325 = extract<47:40>(v7744)
  t326 = extract<39:32>(v7744)
  t327 = extract<31:24>(v7744)
  t328 = extract<23:16>(v7744)
  t329 = extract<15:8>(v7744)
  t330 = extract<7:0>(v7892)
  t331 = (0x2 * extract<7:0>(v7892))
  t332 = (0x3 * extract<7:0>(v7892))
  t333 = (0x4 * extract<7:0>(v7892))
  t334 = (0x5 * extract<7:0>(v7892))
  t335 = (0x6 * extract<7:0>(v7892))
  t336 = (0x7 * extract<7:0>(v7892))
  t337 = (0x8 * extract<7:0>(v7892))
  t338 = (0x9 * extract<7:0>(v7892))
  t339 = (0xa * extract<7:0>(v7892))
  t340 = (0xb * extract<7:0>(v7892))
  t341 = (0xc * extract<7:0>(v7892))
  t342 = (0xd * extract<7:0>(v7892))
  t343 = (0xe * extract<7:0>(v7892))
  t344 = (0xf * extract<7:0>(v7892))
  t345 = (0x10 * extract<7:0>(v7892))
  t346 = (0x11 * extract<7:0>(v7892))
  t347 = (0x12 * extract<7:0>(v7892))
  t348 = (0x13 * extract<7:0>(v7892))
  t349 = (0x14 * extract<7:0>(v7892))
  t350 = (0x15 * extract<7:0>(v7892))
  t351 = (0x16 * extract<7:0>(v7892))
  t352 = (0x17 * extract<7:0>(v7892))
  t353 = (0x18 * extract<7:0>(v7892))
  t354 = (0x19 * extract<7:0>(v7892))
  t355 = (0x1a * extract<7:0>(v7892))
  t356 = (0x1b * extract<7:0>(v7892))
  t357 = (0x1c * extract<7:0>(v7892))
  t358 = (0x1d * extract<7:0>(v7892))
  t359 = (0x1e * extract<7:0>(v7892))
  t360 = (0x1f * extract<7:0>(v7892))
  t361 = (0x20 * extract<7:0>(v7892))
  t362 = (0x21 * extract<7:0>(v7892))
  t363 = (0x22 * extract<7:0>(v7892))
  t364 = (0x23 * extract<7:0>(v7892))
  t365 = (0x24 * extract<7:0>(v7892))
  t366 = (0x25 * extract<7:0>(v7892))
  t367 = (0x26 * extract<7:0>(v7892))
  t368 = (0x27 * extract<7:0>(v7892))
  t369 = (0x28 * extract<7:0>(v7892))
  t370 = (0x29 * extract<7:0>(v7892))
  t371 = (0x2a * extract<7:0>(v7892))
  t372 = (0x2b * extract<7:0>(v7892))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411530fe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14276c14c: mov rbp, rsp
    rbp = v2770;

    // 0x14276c156: mov r10, r12
    r10 = v2673;

    // 0x14276c159: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14276c161: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14276c170: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14276c185: shr eax, 0x1f
    rax = t1;

    // 0x14276c1a3: imul r9, rax
    r9 = t2;

    // 0x14276c1ca: mov r14, rdx
    r14 = v2885;

    // 0x14276c1d4: mov r12, rcx
    r12 = v2889;

    // 0x14276c1dd: sub r8, r9
    r8 = t3;

    // 0x14276c1e3: add rdi, r9
    rdi = t4;

    // 0x14276c1e6: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x14276c1f4: add rdi, r8
    rdi = v2925;

    // 0x14276c1fe: mov rdx, qword ptr [r10 + 8]
    rdx = v2048;

    // 0x14276c206: mov rdx, qword ptr [r10 + 0x30]
    rdx = v2050;

    // 0x14276c21c: mov rdx, qword ptr [r10 + 0x50]
    rdx = v2054;

    // 0x14276c227: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x14276c232: mov rdx, qword ptr [r10 + 0xc0]
    rdx = v2390;

    // 0x14276c25c: mov r8, qword ptr [r10 + 0xe8]
    r8 = v2051;

    // 0x14276c26a: mov rdx, qword ptr [r10 + 0xf0]
    rdx = v2406;

    // 0x14276c275: mov r8, qword ptr [r10 + 0x120]
    r8 = v2057;

    // 0x14276c283: mov rdx, qword ptr [r10 + 0x150]
    rdx = v2403;

    // 0x14276c291: mov r8, qword ptr [r10 + 0x158]
    r8 = v2059;

    // 0x14276c2bb: mov r8, qword ptr [r10 + 0x170]
    r8 = v2049;

    // 0x14276c2f5: mov rdx, rax
    rdx = v2821;

    // 0x14276c2f8: imul r10, rax
    r10 = t5;

    // 0x14276c2ff: sub r9, r10
    r9 = t6;

    // 0x14276c305: add r8, r10
    r8 = t7;

    // 0x14276c308: mov rax, r14
    rax = v2887;

    // 0x14276c30f: add r8, r9
    r8 = v3232;

    // 0x14276c33e: imul r9, rdx
    r9 = t8;

    // 0x14276c345: sub rdi, r9
    rdi = t9;

    // 0x14276c34b: add r8, r9
    r8 = t10;

    // 0x14276c352: add r8, rdi
    r8 = v3312;

    // 0x14276c373: imul r10, rdx
    r10 = t11;

    // 0x14276c384: add rdi, r10
    rdi = t12;

    // 0x14276c387: sub rbx, rdi
    rbx = t13;

    // 0x14276c394: add r14, rbx
    r14 = t14;

    // 0x14276c3d1: sub r9, r10
    r9 = t15;

    // 0x14276c3d4: sub r9, r14
    r9 = v3441;

    // 0x14276c3d7: add rdi, rsi
    rdi = t16;

    // 0x14276c3da: add rdi, r14
    rdi = v3457;

    // 0x14276c3e1: add rdi, r9
    rdi = v3465;

    // 0x14276c3f8: sub r8, rbx
    r8 = v3487;

    // 0x14276c40c: add r9, rbx
    r9 = v3431;

    // 0x14276c41d: mov rdi, rsi
    rdi = v2794;

    // 0x14276c44d: mov r10, r15
    r10 = v2830;

    // 0x14276c460: imul rbx, rdx
    rbx = t17;

    // 0x14276c46e: add r9, rbx
    r9 = t18;

    // 0x14276c475: mov r14, rax
    r14 = v3240;

    // 0x14276c478: sub r9, r8
    r9 = v3637;

    // 0x14276c485: add r10, r9
    r10 = t19;

    // 0x14276c488: add r8, rcx
    r8 = v2889;

    // 0x14276c4a2: mov r8, r12
    r8 = v2893;

    // 0x14276c4b8: mov bl, byte ptr [rbp - 0x18]
    rbx = t20;

    // 0x14276c4bb: or bl, r13b
    rbx = t20;

    // 0x14276c4c2: imul r10, r8
    r10 = v3704;

    // 0x14276c4eb: mov r10, r12
    r10 = v2893;

    // 0x14276c501: imul rbx, r8
    rbx = v3779;

    // 0x14276c52a: mov r10, r12
    r10 = v2893;

    // 0x14276c540: imul rbx, r8
    rbx = v3843;

    // 0x14276c569: mov r10, r12
    r10 = v2893;

    // 0x14276c57f: imul rbx, r8
    rbx = v3907;

    // 0x14276c5a5: mov r10, r12
    r10 = v2893;

    // 0x14276c5bb: imul rbx, r8
    rbx = v3971;

    // 0x14276c5e4: mov r10, r12
    r10 = v2893;

    // 0x14276c5f7: imul rbx, r8
    rbx = v4035;

    // 0x14276c643: imul r9, rdx
    r9 = t21;

    // 0x14276c647: add rax, r9
    rax = t22;

    // 0x14276c663: mov rbx, rax
    rbx = v4160;

    // 0x14276c686: mov r10, qword ptr [rbp - 0x88]
    r10 = v3034;

    // 0x14276c6c4: sub rdi, r8
    rdi = v4269;

    // 0x14276c6d7: add rax, r8
    rax = v4295;

    // 0x14276c6de: add rax, r9
    rax = v4303;

    // 0x14276c730: sub rax, rsi
    rax = v4384;

    // 0x14276c743: add r8, rsi
    r8 = v4410;

    // 0x14276c74a: add r8, r9
    r8 = v4418;

    // 0x14276c75e: sub rdx, rax
    rdx = v4186;

    // 0x14276c76e: add rbx, rax
    rbx = v4194;

    // 0x14276c779: add rbx, rcx
    rbx = v4470;

    // 0x14276c7be: add rcx, rdx
    rcx = v4558;

    // 0x14276c7cf: mov rsi, r15
    rsi = v4325;

    // 0x14276c7d2: xor rsi, rax
    rsi = v4589;

    // 0x14276c7d9: mov rcx, rsi
    rcx = v4600;

    // 0x14276c7e0: mov rdx, rsi
    rdx = v4600;

    // 0x14276c7f7: mov r9, r15
    r9 = v4325;

    // 0x14276c7fa: xor r9, rsi
    r9 = v4636;

    // 0x14276c801: mov rcx, r9
    rcx = v4647;

    // 0x14276c808: mov rdi, r9
    rdi = v4647;

    // 0x14276c827: mov rsi, r15
    rsi = v4325;

    // 0x14276c82a: xor rsi, rax
    rsi = v4691;

    // 0x14276c831: mov rcx, rsi
    rcx = v4702;

    // 0x14276c838: mov r10, rsi
    r10 = v4702;

    // 0x14276c863: mov rsi, r15
    rsi = v4325;

    // 0x14276c866: xor rsi, rax
    rsi = v4758;

    // 0x14276c86d: mov rcx, rsi
    rcx = v4769;

    // 0x14276c874: mov r10, rsi
    r10 = v4769;

    // 0x14276c8c5: mov r10, r15
    r10 = v4325;

    // 0x14276c8c8: xor r10, r9
    r10 = v4880;

    // 0x14276c8cf: mov rcx, r10
    rcx = v4891;

    // 0x14276c8d6: mov rbx, r10
    rbx = v4891;

    // 0x14276c908: mov r13, rcx
    r13 = v4962;

    // 0x14276c919: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3937;

    // 0x14276c91d: mov rdx, rdi
    rdx = v4984;

    // 0x14276c920: xor rdx, r9
    rdx = v4982;

    // 0x14276c927: mov rcx, rdx
    rcx = v4995;

    // 0x14276c92e: mov rax, rdx
    rax = v4995;

    // 0x14276c945: mov rbx, rdi
    rbx = v4984;

    // 0x14276c948: xor rbx, r10
    rbx = v5031;

    // 0x14276c94f: mov rcx, rbx
    rcx = v5042;

    // 0x14276c956: mov rdx, rbx
    rdx = v5042;

    // 0x14276c97f: mov rbx, r14
    rbx = v3649;

    // 0x14276c992: sub r9, rsi
    r9 = v5136;

    // 0x14276c999: mov r13, r9
    r13 = v5146;

    // 0x14276c9ba: mov r10, rdi
    r10 = v4984;

    // 0x14276c9bd: xor r10, rax
    r10 = v5172;

    // 0x14276c9c4: mov rcx, r10
    rcx = v5183;

    // 0x14276c9cb: mov r14, r10
    r14 = v5183;

    // 0x14276ca00: mov r10, rdi
    r10 = v4984;

    // 0x14276ca03: mov r11, rdi
    r11 = v4984;

    // 0x14276ca06: xor r10, r9
    r10 = v5252;

    // 0x14276ca0d: mov rcx, r10
    rcx = v5265;

    // 0x14276ca14: mov r14, r10
    r14 = v5265;

    // 0x14276ca3c: mov rdi, rcx
    rdi = v5336;

    // 0x14276ca4d: mov r9, r11
    r9 = v5256;

    // 0x14276ca50: xor r9, rax
    r9 = v5344;

    // 0x14276ca57: mov rcx, r9
    rcx = v5355;

    // 0x14276ca5e: mov r10, r9
    r10 = v5355;

    // 0x14276ca82: add r13, rsi
    r13 = v5086;

    // 0x14276ca85: mov rax, r10
    rax = v5415;

    // 0x14276ca88: sub rax, r13
    rax = v5441;

    // 0x14276caaa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3086;

    // 0x14276caae: mov rsi, rdi
    rsi = v5478;

    // 0x14276cab1: xor rsi, rdx
    rsi = v5476;

    // 0x14276cab8: mov rcx, rsi
    rcx = v5489;

    // 0x14276cabf: mov rax, rsi
    rax = v5489;

    // 0x14276cad3: sub r14, r13
    r14 = v5518;

    // 0x14276cad6: sub r14, r12
    r14 = v5520;

    // 0x14276caea: mov rsi, rdi
    rsi = v5478;

    // 0x14276caed: xor rsi, rdx
    rsi = v5547;

    // 0x14276caf4: mov rcx, rsi
    rcx = v5558;

    // 0x14276cafb: mov r13, rsi
    r13 = v5558;

    // 0x14276cb0c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2809;

    // 0x14276cb10: mov r9, qword ptr [rbp - 0x68]
    r9 = v3427;

    // 0x14276cb1a: mov r11, r9
    r11 = v5600;

    // 0x14276cb52: mov r9, rdx
    r9 = v5685;

    // 0x14276cb63: mov rdx, rdi
    rdx = v5478;

    // 0x14276cb66: xor rdx, rax
    rdx = v5700;

    // 0x14276cb6d: mov rcx, rdx
    rcx = v5711;

    // 0x14276cb74: mov rsi, rdx
    rsi = v5711;

    // 0x14276cb7b: shr rsi, cl
    rsi = v5726;

    // 0x14276cba5: mov rdx, rdi
    rdx = v5478;

    // 0x14276cba8: mov r10, rdi
    r10 = v5478;

    // 0x14276cbab: xor rdx, rax
    rdx = v5774;

    // 0x14276cbb2: mov rcx, rdx
    rcx = v5787;

    // 0x14276cbb9: mov rsi, rdx
    rsi = v5787;

    // 0x14276cc06: xor r10, r8
    r10 = v5884;

    // 0x14276cc0d: mov rcx, r10
    rcx = v5893;

    // 0x14276cc14: mov r11, r10
    r11 = v5893;

    // 0x14276cc28: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4493;

    // 0x14276cc2c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4570;

    // 0x14276cc3e: mov rcx, r11
    rcx = v5950;

    // 0x14276cc41: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5433;

    // 0x14276cc45: sub rcx, rsi
    rcx = v5957;

    // 0x14276cc48: sub rcx, r12
    rcx = v5961;

    // 0x14276cc4b: sub rcx, r14
    rcx = v5969;

    // 0x14276cc5b: mov rcx, rsi
    rcx = v5959;

    // 0x14276cc5e: add rcx, qword ptr [rbp - 0x98]
    rcx = v2933;

    // 0x14276cc65: add rcx, r12
    rcx = v5997;

    // 0x14276cc68: add rcx, r14
    rcx = v6005;

    // 0x14276cc74: mov rbx, rax
    rbx = v6023;

    // 0x14276cc88: add rcx, r8
    rcx = v6049;

    // 0x14276cc8b: mov r10, rcx
    r10 = v6057;

    // 0x14276cc92: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2809;

    // 0x14276cc9e: mov rax, r15
    rax = v4325;

    // 0x14276cca4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2969;

    // 0x14276cca8: sub rcx, rax
    rcx = v6106;

    // 0x14276ccab: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5118;

    // 0x14276ccaf: or rsi, qword ptr [rbp - 0x78]
    rsi = v5386;

    // 0x14276ccb7: or rsi, qword ptr [rbp - 0x60]
    rsi = v4962;

    // 0x14276ccc3: mov rsi, rcx
    rsi = v6154;

    // 0x14276ccc8: mov r14, rdi
    r14 = v6078;

    // 0x14276ccd1: mov r8, r15
    r8 = v4325;

    // 0x14276ccd7: sub r8, rax
    r8 = v6181;

    // 0x14276ccda: add rax, rsi
    rax = v6158;

    // 0x14276ccdd: sub r8, rsi
    r8 = v6188;

    // 0x14276cce0: mov rcx, rbx
    rcx = v6034;

    // 0x14276cce3: or rcx, qword ptr [rbp - 0x70]
    rcx = v5644;

    // 0x14276cceb: mov r13, rcx
    r13 = v6214;

    // 0x14276ccee: add r8, rax
    r8 = v6196;

    // 0x14276ccf1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3008;

    // 0x14276ccf8: mov rcx, rsi
    rcx = v6235;

    // 0x14276ccfb: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2982;

    // 0x14276cd02: sub rcx, rdi
    rcx = t23;

    // 0x14276cd05: mov rax, qword ptr [rbp - 0xb8]
    rax = v4940;

    // 0x14276cd13: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x14276cd53: or r8, r13
    r8 = v6338;

    // 0x14276cd5a: imul rcx, r8
    rcx = v6241;

    // 0x14276cd5e: add rcx, rdi
    rcx = t24;

    // 0x14276cd66: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2995;

    // 0x14276cd6d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4001;

    // 0x14276cd74: sub rcx, rdi
    rcx = v6392;

    // 0x14276cd77: mov rbx, rax
    rbx = v6329;

    // 0x14276cd7a: or rbx, r13
    rbx = v6404;

    // 0x14276cd7d: imul rcx, rbx
    rcx = v6396;

    // 0x14276cd81: add rcx, rdi
    rcx = v6413;

    // 0x14276cd89: mov rcx, rsi
    rcx = v6235;

    // 0x14276cd8c: sub rcx, r15
    rcx = v6436;

    // 0x14276cd8f: imul rcx, rbx
    rcx = v6438;

    // 0x14276cd93: add rcx, r15
    rcx = v6446;

    // 0x14276cd9b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3021;

    // 0x14276cd9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3937;

    // 0x14276cda3: sub rcx, rsi
    rcx = v6469;

    // 0x14276cda6: imul rcx, rbx
    rcx = v6473;

    // 0x14276cdaa: add rcx, rsi
    rcx = v6481;

    // 0x14276cdb7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3060;

    // 0x14276cdbe: sub rsi, r8
    rsi = v6497;

    // 0x14276cdca: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3047;

    // 0x14276cdd1: sbb rdi, r13
    rdi = v6520;

    // 0x14276cddf: mov r10, qword ptr [rbp - 0x68]
    r10 = v3427;

    // 0x14276cde9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5685;

    // 0x14276cdfe: or rcx, r10
    rcx = v6579;

    // 0x14276ce01: or rdx, rcx
    rdx = v6599;

    // 0x14276ce04: or rax, rdx
    rax = v6329;

    // 0x14276ce07: mov rcx, rdi
    rcx = v6522;

    // 0x14276ce11: add rdx, rcx
    rdx = v6622;

    // 0x14276ce14: add rax, r8
    rax = v6495;

    // 0x14276ce2a: mov rdx, r15
    rdx = v4325;

    // 0x14276ce2d: mov r14, qword ptr [rbp - 0x130]
    r14 = v3112;

    // 0x14276ce34: or rdx, r14
    rdx = v6679;

    // 0x14276ce37: lea r10, [r15 + r14]
    r10 = v6679;

    // 0x14276ce3b: mov r9, r10
    r9 = v6688;

    // 0x14276ce3e: sub r9, rdx
    r9 = t25;

    // 0x14276ce4b: mov r8, r14
    r8 = v6679;

    // 0x14276ce4e: and r8, rcx
    r8 = t26;

    // 0x14276ce51: mov rdi, r10
    rdi = v6688;

    // 0x14276ce54: and rdi, rcx
    rdi = t27;

    // 0x14276ce57: mov rdx, r15
    rdx = v4325;

    // 0x14276ce5e: mov rax, r14
    rax = v6679;

    // 0x14276ce61: shr rax, 0x24
    rax = t28;

    // 0x14276ce67: or esi, eax
    rsi = t29;

    // 0x14276ce6c: adc edx, eax
    rdx = t30;

    // 0x14276ce6e: and rcx, r9
    rcx = t31;

    // 0x14276ce74: sbb edx, esi
    rdx = t32;

    // 0x14276ce76: shl rdx, 0x24
    rdx = t33;

    // 0x14276ce7a: or rdx, rcx
    rdx = t34;

    // 0x14276ce7d: mov r8, qword ptr [rbp - 0x138]
    r8 = v3073;

    // 0x14276ce84: sub r8, rdx
    r8 = t35;

    // 0x14276ce96: mov rcx, r15
    rcx = v4325;

    // 0x14276ce9c: and r10, rax
    r10 = t36;

    // 0x14276ce9f: mov rsi, r14
    rsi = v6679;

    // 0x14276cea2: shr rsi, 0x22
    rsi = t37;

    // 0x14276cead: or edi, esi
    rdi = t38;

    // 0x14276ceb2: adc r15d, esi
    r15 = t39;

    // 0x14276ceb5: and r9, rax
    r9 = t40;

    // 0x14276cebb: sbb r15d, edi
    r15 = t41;

    // 0x14276cebe: shl r15, 0x22
    r15 = t42;

    // 0x14276cec2: or r15, r9
    r15 = t43;

    // 0x14276cec5: mov rax, r15
    rax = v6909;

    // 0x14276cec8: sub rax, rdx
    rax = t44;

    // 0x14276cecb: sub rax, r8
    rax = v6918;

    // 0x14276cece: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6225;

    // 0x14276ced6: add rax, r8
    rax = v6813;

    // 0x14276ced9: add rax, rdx
    rax = v6796;

    // 0x14276cee4: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3431;

    // 0x14276ceeb: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3086;

    // 0x14276ceef: sub rdx, rcx
    rdx = v6969;

    // 0x14276cef2: mov rax, qword ptr [rbp - 0x90]
    rax = v3202;

    // 0x14276cef9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5624;

    // 0x14276cf00: or rsi, rax
    rsi = v6979;

    // 0x14276cf03: mov r9, qword ptr [rbp - 0x28]
    r9 = v6023;

    // 0x14276cf07: or rsi, r9
    rsi = v6983;

    // 0x14276cf0a: mov r10, qword ptr [rbp - 0x50]
    r10 = v6118;

    // 0x14276cf0e: or rsi, r10
    rsi = v6992;

    // 0x14276cf11: or rsi, qword ptr [rbp - 0x60]
    rsi = v7001;

    // 0x14276cf19: add rsi, rcx
    rsi = v6967;

    // 0x14276cf24: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2796;

    // 0x14276cf2b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4065;

    // 0x14276cf32: sub rcx, rdx
    rcx = v7038;

    // 0x14276cf35: imul rcx, rbx
    rcx = v7042;

    // 0x14276cf39: add rcx, rdx
    rcx = v7050;

    // 0x14276cf44: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3099;

    // 0x14276cf4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3809;

    // 0x14276cf52: sub rcx, rdx
    rcx = v7073;

    // 0x14276cf55: imul rcx, rbx
    rcx = v7077;

    // 0x14276cf59: add rcx, rdx
    rcx = v7085;

    // 0x14276cf64: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3745;

    // 0x14276cf6b: sub rcx, r14
    rcx = t45;

    // 0x14276cf72: add rcx, r14
    rcx = v6679;

    // 0x14276cf75: sub r15, rcx
    r15 = t46;

    // 0x14276cf7c: add r15, rcx
    r15 = v7122;

    // 0x14276cf7f: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3125;

    // 0x14276cf86: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3873;

    // 0x14276cf8d: sub rsi, rcx
    rsi = v7150;

    // 0x14276cf90: imul rsi, rbx
    rsi = v7154;

    // 0x14276cf94: add rsi, rcx
    rsi = v7162;

    // 0x14276cf97: mov r8, qword ptr [rbp - 0x150]
    r8 = v3151;

    // 0x14276cf9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6495;

    // 0x14276cfa2: sub rdx, r8
    rdx = v7176;

    // 0x14276cfa5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3138;

    // 0x14276cfac: sbb r13, rdi
    r13 = v6518;

    // 0x14276cfb7: not al
    rax = t47;

    // 0x14276cfb9: or al, byte ptr [rbp - 7]
    rax = t48;

    // 0x14276cfbc: movzx ecx, al
    rcx = t49;

    // 0x14276cfc9: mov rax, rdx
    rax = v7178;

    // 0x14276cfcf: or rdx, r13
    rdx = v7234;

    // 0x14276cfd2: add rax, r8
    rax = v7174;

    // 0x14276cff0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5869;

    // 0x14276cff7: mov rax, rsi
    rax = v7301;

    // 0x14276cffa: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3164;

    // 0x14276d001: sub rax, rcx
    rax = t50;

    // 0x14276d004: imul rax, qword ptr [rbp - 0x18]
    rax = v7307;

    // 0x14276d009: add rax, rcx
    rax = t51;

    // 0x14276d014: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2933;

    // 0x14276d01b: mov rax, rsi
    rax = v7301;

    // 0x14276d021: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4825;

    // 0x14276d02b: mov rcx, rax
    rcx = v7352;

    // 0x14276d042: sub r11, rax
    r11 = v7376;

    // 0x14276d055: add rsi, rax
    rsi = v7402;

    // 0x14276d069: add rax, rcx
    rax = v7420;

    // 0x14276d0ad: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3034;

    // 0x14276d0c4: add rcx, rax
    rcx = v7507;

    // 0x14276d0e0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4962;

    // 0x14276d100: add rcx, rax
    rcx = v7556;

    // 0x14276d107: sub rax, rcx
    rax = v7552;

    // 0x14276d114: add rdx, rax
    rdx = v7578;

    // 0x14276d11c: sub rax, rdx
    rax = v7570;

    // 0x14276d129: add rsi, rax
    rsi = v7600;

    // 0x14276d130: mov rax, r8
    rax = v7546;

    // 0x14276d133: add rax, rdi
    rax = v7495;

    // 0x14276d136: add rax, rcx
    rax = v7616;

    // 0x14276d139: add rax, rdx
    rax = v7624;

    // 0x14276d13c: add rax, rsi
    rax = v7632;

    // 0x14276d13f: mov rcx, rax
    rcx = v7640;

    // 0x14276d15a: pop rbp
    rbp = v2057;

    // 0x1403d7646: mov rsp, r12
    rsp = v6258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6227;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6373;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6417;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6450;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6485;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6948;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7019;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7054;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7089;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7142;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7166;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7319;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7700;

    // 0x14014ff7b: mov rax, rcx
    rax = v7694;

    // 0x14014ff88: mov r10, rsi
    r10 = v7828;

    // 0x14014ff8b: imul r10, r8
    r10 = t52;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7836;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t53;

    // 0x14014ff96: mov rcx, r10
    rcx = v7836;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t54;

    // 0x14014ff9d: shr rbx, cl
    rbx = t55;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7750;

    // 0x14014ffa3: xor rbx, r10
    rbx = t56;

    // 0x14014ffa6: imul rbx, r8
    rbx = t57;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t58;

    // 0x14014ffb1: or rax, r9
    rax = v7724;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t59;

    // 0x14014ffc9: neg rcx
    rcx = t60;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t61;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t62;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t63;

    // 0x14014fff8: imul rdx, rbx
    rdx = t64;

    // 0x140150003: sub r9, rdx
    r9 = t65;

    // 0x140150006: mov rdx, rax
    rdx = v7892;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t73;
    *(uint8_t*)0x7fff001fee76 = t74;
    *(uint8_t*)0x7fff001fee75 = t75;
    *(uint8_t*)0x7fff001fee74 = t76;
    *(uint8_t*)0x7fff001fee73 = t77;
    *(uint8_t*)0x7fff001fee72 = t78;
    *(uint8_t*)0x7fff001fee71 = t79;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t80;
    *(uint8_t*)0x7fff001fee96 = t81;
    *(uint8_t*)0x7fff001fee95 = t82;
    *(uint8_t*)0x7fff001fee94 = t83;
    *(uint8_t*)0x7fff001fee93 = t84;
    *(uint8_t*)0x7fff001fee92 = t85;
    *(uint8_t*)0x7fff001fee91 = t86;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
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
    *(uint8_t*)0x7fff001feecf = t87;
    *(uint8_t*)0x7fff001feece = t88;
    *(uint8_t*)0x7fff001feecd = t89;
    *(uint8_t*)0x7fff001feecc = t90;
    *(uint8_t*)0x7fff001feecb = t91;
    *(uint8_t*)0x7fff001feeca = t92;
    *(uint8_t*)0x7fff001feec9 = t93;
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
    *(uint8_t*)0x7fff001fee27 = t94;
    *(uint8_t*)0x7fff001fee26 = t95;
    *(uint8_t*)0x7fff001fee25 = t96;
    *(uint8_t*)0x7fff001fee24 = t97;
    *(uint8_t*)0x7fff001fee23 = t98;
    *(uint8_t*)0x7fff001fee22 = t99;
    *(uint8_t*)0x7fff001fee21 = t100;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t101;
    *(uint8_t*)0x7fff001fef2e = t102;
    *(uint8_t*)0x7fff001fef2d = t103;
    *(uint8_t*)0x7fff001fef2c = t104;
    *(uint8_t*)0x7fff001fef2b = t105;
    *(uint8_t*)0x7fff001fef2a = t106;
    *(uint8_t*)0x7fff001fef29 = t107;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t108;
    *(uint8_t*)0x7fff001fef3e = t109;
    *(uint8_t*)0x7fff001fef3d = t110;
    *(uint8_t*)0x7fff001fef3c = t111;
    *(uint8_t*)0x7fff001fef3b = t112;
    *(uint8_t*)0x7fff001fef3a = t113;
    *(uint8_t*)0x7fff001fef39 = t114;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t115;
    *(uint8_t*)0x7fff001fef46 = t116;
    *(uint8_t*)0x7fff001fef45 = t117;
    *(uint8_t*)0x7fff001fef44 = t118;
    *(uint8_t*)0x7fff001fef43 = t119;
    *(uint8_t*)0x7fff001fef42 = t120;
    *(uint8_t*)0x7fff001fef41 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t129;
    *(uint8_t*)0x7fff001fef96 = t130;
    *(uint8_t*)0x7fff001fef95 = t131;
    *(uint8_t*)0x7fff001fef94 = t132;
    *(uint8_t*)0x7fff001fef93 = t133;
    *(uint8_t*)0x7fff001fef92 = t134;
    *(uint8_t*)0x7fff001fef91 = t135;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t136;
    *(uint8_t*)0x7fff001fef9e = t137;
    *(uint8_t*)0x7fff001fef9d = t138;
    *(uint8_t*)0x7fff001fef9c = t139;
    *(uint8_t*)0x7fff001fef9b = t140;
    *(uint8_t*)0x7fff001fef9a = t141;
    *(uint8_t*)0x7fff001fef99 = t142;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t143;
    *(uint8_t*)0x7fff001fefb6 = t144;
    *(uint8_t*)0x7fff001fefb5 = t145;
    *(uint8_t*)0x7fff001fefb4 = t146;
    *(uint8_t*)0x7fff001fefb3 = t147;
    *(uint8_t*)0x7fff001fefb2 = t148;
    *(uint8_t*)0x7fff001fefb1 = t149;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e496d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14115310f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141153120: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14276c14b: push rbp
    *(uint8_t*)0x7fff001fee37 = t122;
    *(uint8_t*)0x7fff001fee36 = t123;
    *(uint8_t*)0x7fff001fee35 = t124;
    *(uint8_t*)0x7fff001fee34 = t125;
    *(uint8_t*)0x7fff001fee33 = t126;
    *(uint8_t*)0x7fff001fee32 = t127;
    *(uint8_t*)0x7fff001fee31 = t128;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14276c169: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t150;
    *(uint8_t*)0x7fff001fecd6 = t151;
    *(uint8_t*)0x7fff001fecd5 = t152;
    *(uint8_t*)0x7fff001fecd4 = t153;
    *(uint8_t*)0x7fff001fecd3 = t154;
    *(uint8_t*)0x7fff001fecd2 = t155;
    *(uint8_t*)0x7fff001fecd1 = t156;
    *(uint64_t*)0x7fff001fecd0 = v2796;

    // 0x14276c185: shr eax, 0x1f
    *(bytes<0>*)<sym> = t157;

    // 0x14276c1b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe6b72e3443874d01;

    // 0x14276c1c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe6b72e3443874d02;

    // 0x14276c1e9: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xb0;
    *(uint8_t*)0x7fff001fed9e = 0x15;
    *(uint8_t*)0x7fff001fed9d = 0x26;
    *(uint8_t*)0x7fff001fed9c = 0x62;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0xf1;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v2933;

    // 0x14276c1f7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x14276c202: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t158;
    *(uint8_t*)0x7fff001fee06 = t159;
    *(uint8_t*)0x7fff001fee05 = t160;
    *(uint8_t*)0x7fff001fee04 = t161;
    *(uint8_t*)0x7fff001fee03 = t162;
    *(uint8_t*)0x7fff001fee02 = t163;
    *(uint8_t*)0x7fff001fee01 = t164;
    *(uint64_t*)0x7fff001fee00 = v2969;

    // 0x14276c20a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t165;
    *(uint8_t*)0x7fff001fed3e = t166;
    *(uint8_t*)0x7fff001fed3d = t167;
    *(uint8_t*)0x7fff001fed3c = t168;
    *(uint8_t*)0x7fff001fed3b = t169;
    *(uint8_t*)0x7fff001fed3a = t170;
    *(uint8_t*)0x7fff001fed39 = t171;
    *(uint64_t*)0x7fff001fed38 = v2982;

    // 0x14276c215: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v2995;

    // 0x14276c220: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t172;
    *(uint8_t*)0x7fff001fed4e = t173;
    *(uint8_t*)0x7fff001fed4d = t174;
    *(uint8_t*)0x7fff001fed4c = t175;
    *(uint8_t*)0x7fff001fed4b = t176;
    *(uint8_t*)0x7fff001fed4a = t177;
    *(uint8_t*)0x7fff001fed49 = t178;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x14276c22e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t179;
    *(uint8_t*)0x7fff001fedfe = t180;
    *(uint8_t*)0x7fff001fedfd = t181;
    *(uint8_t*)0x7fff001fedfc = t182;
    *(uint8_t*)0x7fff001fedfb = t183;
    *(uint8_t*)0x7fff001fedfa = t184;
    *(uint8_t*)0x7fff001fedf9 = t185;
    *(uint64_t*)0x7fff001fedf8 = v3021;

    // 0x14276c239: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3034;

    // 0x14276c247: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3047;

    // 0x14276c255: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3060;

    // 0x14276c263: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t186;
    *(uint8_t*)0x7fff001fecfe = t187;
    *(uint8_t*)0x7fff001fecfd = t188;
    *(uint8_t*)0x7fff001fecfc = t189;
    *(uint8_t*)0x7fff001fecfb = t190;
    *(uint8_t*)0x7fff001fecfa = t191;
    *(uint8_t*)0x7fff001fecf9 = t192;
    *(uint64_t*)0x7fff001fecf8 = v3073;

    // 0x14276c271: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3086;

    // 0x14276c27c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t193;
    *(uint8_t*)0x7fff001fecf6 = t194;
    *(uint8_t*)0x7fff001fecf5 = t195;
    *(uint8_t*)0x7fff001fecf4 = t196;
    *(uint8_t*)0x7fff001fecf3 = t197;
    *(uint8_t*)0x7fff001fecf2 = t198;
    *(uint8_t*)0x7fff001fecf1 = t199;
    *(uint64_t*)0x7fff001fecf0 = v3099;

    // 0x14276c28a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t200;
    *(uint8_t*)0x7fff001fed06 = t201;
    *(uint8_t*)0x7fff001fed05 = t202;
    *(uint8_t*)0x7fff001fed04 = t203;
    *(uint8_t*)0x7fff001fed03 = t204;
    *(uint8_t*)0x7fff001fed02 = t205;
    *(uint8_t*)0x7fff001fed01 = t206;
    *(uint64_t*)0x7fff001fed00 = v3112;

    // 0x14276c298: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t207;
    *(uint8_t*)0x7fff001fecee = t208;
    *(uint8_t*)0x7fff001feced = t209;
    *(uint8_t*)0x7fff001fecec = t210;
    *(uint8_t*)0x7fff001feceb = t211;
    *(uint8_t*)0x7fff001fecea = t212;
    *(uint8_t*)0x7fff001fece9 = t213;
    *(uint64_t*)0x7fff001fece8 = v3125;

    // 0x14276c2a6: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3138;

    // 0x14276c2b4: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3151;

    // 0x14276c2c2: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t214;
    *(uint8_t*)0x7fff001fecce = t215;
    *(uint8_t*)0x7fff001feccd = t216;
    *(uint8_t*)0x7fff001feccc = t217;
    *(uint8_t*)0x7fff001feccb = t218;
    *(uint8_t*)0x7fff001fecca = t219;
    *(uint8_t*)0x7fff001fecc9 = t220;
    *(uint64_t*)0x7fff001fecc8 = v3164;

    // 0x14276c31c: mov dword ptr [r9 + r8], edi
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint32_t*)0x7fff001ff03a = 0x0;

    // 0x14276c3a5: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x9f92c618fb38a9a9;

    // 0x14276c3a8: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14276c3b9: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x9f92c618fb38a9aa;

    // 0x14276c3f1: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3431;

    // 0x14276c419: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint64_t*)0x7fff001ff03e = v3527;

    // 0x14276c464: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t221;
    *(uint8_t*)0x7fff001feda6 = t222;
    *(uint8_t*)0x7fff001feda5 = t223;
    *(uint8_t*)0x7fff001feda4 = t224;
    *(uint8_t*)0x7fff001feda3 = t225;
    *(uint8_t*)0x7fff001feda2 = t226;
    *(uint8_t*)0x7fff001feda1 = t227;
    *(uint64_t*)0x7fff001feda0 = v3202;

    // 0x14276c4d7: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3745;

    // 0x14276c516: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3809;

    // 0x14276c555: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3873;

    // 0x14276c594: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3937;

    // 0x14276c5d0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4001;

    // 0x14276c60f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x14276c64e: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14276c775: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3427;

    // 0x14276c77c: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4493;

    // 0x14276c7c1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4570;

    // 0x14276c898: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x37;
    *(uint8_t*)0x7fff001fed66 = 0xcd;
    *(uint8_t*)0x7fff001fed65 = 0x59;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xd7;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x75;
    *(uint64_t*)0x7fff001fed60 = v4825;

    // 0x14276c8b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7c;
    *(uint8_t*)0x7fff001fed76 = 0x37;
    *(uint8_t*)0x7fff001fed75 = 0xfb;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x4f;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v4860;

    // 0x14276c8f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x7f;
    *(uint8_t*)0x7fff001fed7d = 0x97;
    *(uint8_t*)0x7fff001fed7c = 0xa2;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0x5e;
    *(uint8_t*)0x7fff001fed79 = 0x5e;
    *(uint64_t*)0x7fff001fed78 = v4940;

    // 0x14276c90b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4962;

    // 0x14276c96f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0xf9;
    *(uint8_t*)0x7fff001feded = 0x43;
    *(uint8_t*)0x7fff001fedec = 0x61;
    *(uint8_t*)0x7fff001fedeb = 0x72;
    *(uint8_t*)0x7fff001fedea = 0x51;
    *(uint8_t*)0x7fff001fede9 = 0x62;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x14276c979: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x66;

    // 0x14276c984: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5118;

    // 0x14276c9ac: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14276c9ec: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14276ca36: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ed24dbf827f645a;

    // 0x14276ca3f: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14276ca6d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5386;

    // 0x14276ca7b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0xcc;
    *(uint8_t*)0x7fff001fed6c = 0x6b;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x27;
    *(uint64_t*)0x7fff001fed68 = v5415;

    // 0x14276ca8b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v5433;

    // 0x14276cb23: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14276cb29: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5624;

    // 0x14276cb35: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5644;

    // 0x14276cb4c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4b86fb475cf13fb6;

    // 0x14276cb55: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5685;

    // 0x14276cb92: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5bc21f114fa677c6;

    // 0x14276cb98: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14276cbe1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb85f168353e4cfc;

    // 0x14276cbf2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5869;

    // 0x14276cc30: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5926;

    // 0x14276cc77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6023;

    // 0x14276cc8e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x86;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0x64;
    *(uint8_t*)0x7fff001feddc = 0x6a;
    *(uint8_t*)0x7fff001feddb = 0x8f;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x1a;
    *(uint64_t*)0x7fff001fedd8 = v6057;

    // 0x14276ccb3: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6118;

    // 0x14276ccbb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6136;

    // 0x14276cd1a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x86;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0x64;
    *(uint8_t*)0x7fff001fee44 = 0x6a;
    *(uint8_t*)0x7fff001fee43 = 0x8f;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v6065;

    // 0x14276cd1e: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6227;

    // 0x14276cd4f: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6225;

    // 0x14276cd56: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6351;

    // 0x14276cd61: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
    *(uint64_t*)0x7fff001fee70 = v6373;

    // 0x14276cd84: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6417;

    // 0x14276cd96: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
    *(uint64_t*)0x7fff001fee90 = v6450;

    // 0x14276cdc1: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6495;

    // 0x14276cdd4: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
    *(uint64_t*)0x7fff001feec8 = v6485;

    // 0x14276cdef: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6561;

    // 0x14276cdf6: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6579;

    // 0x14276ce17: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v6639;

    // 0x14276ce22: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v6658;

    // 0x14276ce67: or esi, eax
    *(bytes<0>*)<sym> = t249;

    // 0x14276ce69: cmp rdi, r8
    *(bytes<0>*)<sym> = t250;

    // 0x14276ce6c: adc edx, eax
    *(bytes<0>*)<sym> = t251;

    // 0x14276ce71: cmp rdi, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x14276ce74: sbb edx, esi
    *(bytes<0>*)<sym> = t253;

    // 0x14276cead: or edi, esi
    *(bytes<0>*)<sym> = t254;

    // 0x14276ceaf: cmp r10, rcx
    *(bytes<0>*)<sym> = v6828;

    // 0x14276ceb2: adc r15d, esi
    *(bytes<0>*)<sym> = t255;

    // 0x14276ceb8: cmp r10, r9
    *(bytes<0>*)<sym> = t256;

    // 0x14276cebb: sbb r15d, edi
    *(bytes<0>*)<sym> = t257;

    // 0x14276cedc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v6948;

    // 0x14276cf1c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x14276cf3c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v7054;

    // 0x14276cf5c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v7089;

    // 0x14276cfaf: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v7142;

    // 0x14276cfbc: movzx ecx, al
    *(bytes<0>*)<sym> = t286;
    *(bytes<0>*)<sym> = t287;

    // 0x14276cfd8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
    *(uint64_t*)0x7fff001fef98 = v7166;

    // 0x14276cfe0: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7260;

    // 0x14276cfe8: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7252;

    // 0x14276d00c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x14276d06c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7432;

    // 0x14276d08f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7462;

    // 0x14276d0c7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7515;

    // 0x1403d7649: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1403d764e;

    // 0x1403d7656: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1403d765a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t302;
    *(uint8_t*)0x7fff001feff6 = t303;
    *(uint8_t*)0x7fff001feff5 = t304;
    *(uint8_t*)0x7fff001feff4 = t305;
    *(uint8_t*)0x7fff001feff3 = t306;
    *(uint8_t*)0x7fff001feff2 = t307;
    *(uint8_t*)0x7fff001feff1 = t308;
    *(uint64_t*)0x7fff001feff0 = v7706;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t309;
    *(uint8_t*)0x7fff001fefee = t310;
    *(uint8_t*)0x7fff001fefed = t311;
    *(uint8_t*)0x7fff001fefec = t312;
    *(uint8_t*)0x7fff001fefeb = t313;
    *(uint8_t*)0x7fff001fefea = t314;
    *(uint8_t*)0x7fff001fefe9 = t315;
    *(uint64_t*)0x7fff001fefe8 = v7714;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t316;
    *(uint8_t*)0x7fff001fefe6 = t317;
    *(uint8_t*)0x7fff001fefe5 = t318;
    *(uint8_t*)0x7fff001fefe4 = t319;
    *(uint8_t*)0x7fff001fefe3 = t320;
    *(uint8_t*)0x7fff001fefe2 = t321;
    *(uint8_t*)0x7fff001fefe1 = t322;
    *(uint64_t*)0x7fff001fefe0 = v7746;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t323;
    *(uint8_t*)0x7fff001fefde = t324;
    *(uint8_t*)0x7fff001fefdd = t325;
    *(uint8_t*)0x7fff001fefdc = t326;
    *(uint8_t*)0x7fff001fefdb = t327;
    *(uint8_t*)0x7fff001fefda = t328;
    *(uint8_t*)0x7fff001fefd9 = t329;
    *(uint64_t*)0x7fff001fefd8 = v7744;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;
```
