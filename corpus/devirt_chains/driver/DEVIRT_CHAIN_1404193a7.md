# Devirtualized pseudocode — chain driver_1404193a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404193a7` |
| seed | `0x8fd3b2b5e62bac78` |
| insns_emulated | `3584` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdb4076f1d119fd73` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 870 |
| raw mem_writes | 6405 |
| stmts after lifting | 2193 |
| constant-only writes before fold | 1375 |
| constant-only writes after fold  | 1375 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 722 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0xdb4076f1d119e945
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdb4076f1d119fd75
```

## CSE common sub-expressions

```
    t1 = (v3341 + v3185)
    t2 = (v3358 - v3348)
    t3 = (v3368 + v3360)
    t4 = (v3378 + v3348)
    t5 = (v3185 - v3356)
    t6 = (v3445 + v3454)
    t7 = (v3470 + v3462)
    t8 = (v3580 + v3454)
    t9 = (v3587 - v3595)
   t10 = (v3607 + v3599)
   t11 = (v3660 + v3678)
   t12 = (v3668 - v3678)
   t13 = (v3709 + v3701)
   t14 = (v5805 ^ v5801)
   t15 = (v5807 * v5801)
   t16 = (v5818 >> 0x3c)
   t17 = (v5827 >> 0x20)
   t18 = (v5829 >> (zext<64>(extract<7:0>(v5820)) & 0x3f))
   t19 = (v5836 ^ v5814)
   t20 = (v5853 * v5801)
   t21 = (v5866 ^ v5864)
   t22 = (v5868 * v5864)
   t23 = (v5879 >> 0x3c)
   t24 = (v5888 >> 0x20)
   t25 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
   t26 = (v5897 ^ v5875)
   t27 = (v5904 * v5864)
   t28 = (v5911 ^ v5860)
   t29 = (v6003 ^ v6001)
   t30 = (v6005 * v6001)
   t31 = (v6016 >> 0x3c)
   t32 = (v6025 >> 0x20)
   t33 = (v6027 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
   t34 = (v6034 ^ v6012)
   t35 = (v6041 * v6001)
   t36 = (v6048 ^ v5860)
   t37 = concat(0xe0e16a0edce65e, ((v6067 == 1) ? 0x1 : 0x0))
   t38 = (v6077 ^ v6075)
   t39 = (v6079 * v6075)
   t40 = (v6090 >> 0x3c)
   t41 = (v6099 >> 0x20)
   t42 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
   t43 = (v6108 ^ v6086)
   t44 = (v6132 * v6075)
   t45 = (v6139 ^ v5860)
   t46 = concat(0xdb4076f1d119e9, ((v6158 == 1) ? 0x1 : 0x0))
   t47 = (v5803 ^ v6166)
   t48 = (v6168 * v6166)
   t49 = (v6179 >> 0x3c)
   t50 = (v6188 >> 0x20)
   t51 = (v6190 >> (zext<64>(extract<7:0>(v6181)) & 0x3f))
   t52 = (v6197 ^ v6175)
   t53 = (v6204 * v6166)
   t54 = (v6211 ^ v5860)
   t55 = (v6222 - v5343)
   t56 = (v6224 - v5594)
   t57 = (v6240 - v5976)
   t58 = (v6256 + v6248)
   t59 = concat(0xe0e16a0edce65e, (((v6067 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)))
   t60 = concat(0xe0e16a0edce65e, ((((v6067 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)) & ((v6158 == 1) ? 0x1 : 0x0)))
   t61 = zext<?>(v6307)
   t62 = zext<?>(v6310)
   t63 = (v6258 * v6311)
   t64 = (v6284 + v6329)
   t65 = (v6363 - v6356)
   t66 = (v6365 + v6373)
   t67 = (v6356 + v6463)
   t68 = -(v6467)
   t69 = (v6477 + v6373)
   t70 = (v6375 - v6463)
   t71 = (v6493 - v6503)
   t72 = (v6503 + v6467)
   t73 = (v6523 + v6515)
   t74 = (v6507 * v6533)
   t75 = (v6525 + v6535)
   t76 = (v6558 - v6551)
   t77 = (v6568 + v6560)
   t78 = (v6570 * v6597)
   t79 = (v6580 + v6615)
   t80 = (v6732 * v6533)
   t81 = (v6740 + v6716)
   t82 = (v6763 | v6588)
   t83 = (v6777 * v6770)
   t84 = (v6783 + v6779)
   t85 = (v6785 * v3172)
   t86 = (v6806 - v6799)
   t87 = (v6816 + v6808)
   t88 = (v6818 * v6597)
   t89 = (v6832 + v6826)
   t90 = concat(0x20422a4bae3a6d, ((v5995 == 1) ? 0x1 : 0x0))
   t91 = concat(0x20422a4bae3a6d, (((v5995 == 1) ? 0x1 : 0x0) & ((v6158 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x20422a4bae3a6d, ((((v5995 == 1) ? 0x1 : 0x0) & ((v6158 == 1) ? 0x1 : 0x0)) & ((v6067 == 1) ? 0x1 : 0x0)))
   t93 = zext<?>(v6905)
   t94 = zext<?>(v6908)
   t95 = zext<?>(v6916)
   t96 = concat(extract<63:8>(v6793), 0x1)
   t97 = concat(extract<63:8>(v6793), 0x0)
   t98 = (v7039 * v6872)
   t99 = (v7050 + v2959)
  t100 = (v2980 + zext<?>(v7056))
  t101 = zext<?>(v7190)
  t102 = zext<?>(v7195)
  t103 = zext<?>(v7204)
  t104 = zext<?>(v7290)
  t105 = zext<?>(v7295)
  t106 = zext<?>(v7304)
  t107 = (v7322 + v6215)
  t108 = (v7330 * v7188)
  t109 = (v7342 + v7338)
  t110 = (v7510 * v7188)
  t111 = (v7554 + v7518)
  t112 = (v7570 + v7562)
  t113 = (v7572 + v6953)
  t114 = zext<?>(v7668)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2056)
  t144 = extract<55:48>(v2056)
  t145 = extract<47:40>(v2056)
  t146 = extract<39:32>(v2056)
  t147 = extract<31:24>(v2056)
  t148 = extract<23:16>(v2056)
  t149 = extract<15:8>(v2056)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2055)
  t165 = extract<55:48>(v2055)
  t166 = extract<47:40>(v2055)
  t167 = extract<39:32>(v2055)
  t168 = extract<31:24>(v2055)
  t169 = extract<23:16>(v2055)
  t170 = extract<15:8>(v2055)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2403)
  t179 = extract<55:48>(v2403)
  t180 = extract<47:40>(v2403)
  t181 = extract<39:32>(v2403)
  t182 = extract<31:24>(v2403)
  t183 = extract<23:16>(v2403)
  t184 = extract<15:8>(v2403)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2049)
  t193 = extract<55:48>(v2049)
  t194 = extract<47:40>(v2049)
  t195 = extract<39:32>(v2049)
  t196 = extract<31:24>(v2049)
  t197 = extract<23:16>(v2049)
  t198 = extract<15:8>(v2049)
  t199 = extract<63:56>(v3116)
  t200 = extract<55:48>(v3116)
  t201 = extract<47:40>(v3116)
  t202 = extract<39:32>(v3116)
  t203 = extract<31:24>(v3116)
  t204 = extract<23:16>(v3116)
  t205 = extract<15:8>(v3116)
  t206 = extract<63:56>(v3129)
  t207 = extract<55:48>(v3129)
  t208 = extract<47:40>(v3129)
  t209 = extract<39:32>(v3129)
  t210 = extract<31:24>(v3129)
  t211 = extract<23:16>(v3129)
  t212 = extract<15:8>(v3129)
  t213 = extract<63:56>(v3142)
  t214 = extract<55:48>(v3142)
  t215 = extract<47:40>(v3142)
  t216 = extract<39:32>(v3142)
  t217 = extract<31:24>(v3142)
  t218 = extract<23:16>(v3142)
  t219 = extract<15:8>(v3142)
  t220 = extract<63:56>(v3172)
  t221 = extract<55:48>(v3172)
  t222 = extract<47:40>(v3172)
  t223 = extract<39:32>(v3172)
  t224 = extract<31:24>(v3172)
  t225 = extract<23:16>(v3172)
  t226 = extract<15:8>(v3172)
  t227 = extract<63:56>(v3187)
  t228 = extract<55:48>(v3187)
  t229 = extract<47:40>(v3187)
  t230 = extract<39:32>(v3187)
  t231 = extract<31:24>(v3187)
  t232 = extract<23:16>(v3187)
  t233 = extract<15:8>(v3187)
  t234 = extract<63:56>(v3682)
  t235 = extract<55:48>(v3682)
  t236 = extract<47:40>(v3682)
  t237 = extract<39:32>(v3682)
  t238 = extract<31:24>(v3682)
  t239 = extract<23:16>(v3682)
  t240 = extract<15:8>(v3682)
  t241 = extract<63:56>(v3818)
  t242 = extract<55:48>(v3818)
  t243 = extract<47:40>(v3818)
  t244 = extract<39:32>(v3818)
  t245 = extract<31:24>(v3818)
  t246 = extract<23:16>(v3818)
  t247 = extract<15:8>(v3818)
  t248 = (v5980 - v5987)
  t249 = (v6052 - v6059)
  t250 = ((v6067 == 1) ? 0x1 : 0x0)
  t251 = (v6143 - v6150)
  t252 = ((((v6067 == 1) ? 0x1 : 0x0) & ((v5995 == 1) ? 0x1 : 0x0)) & ((v6158 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v6306)
  t254 = (v6307 & 0x1)
  t255 = extract<63:56>(v6311)
  t256 = extract<55:48>(v6311)
  t257 = extract<47:40>(v6311)
  t258 = extract<39:32>(v6311)
  t259 = extract<31:24>(v6310)
  t260 = extract<23:16>(v6310)
  t261 = extract<15:8>(v6310)
  t262 = extract<63:56>(v6333)
  t263 = extract<55:48>(v6333)
  t264 = extract<47:40>(v6333)
  t265 = extract<39:32>(v6333)
  t266 = extract<31:24>(v6333)
  t267 = extract<23:16>(v6333)
  t268 = extract<15:8>(v6333)
  t269 = extract<63:56>(v6597)
  t270 = extract<55:48>(v6597)
  t271 = extract<47:40>(v6597)
  t272 = extract<39:32>(v6597)
  t273 = ((((v5995 == 1) ? 0x1 : 0x0) & ((v6158 == 1) ? 0x1 : 0x0)) & ((v6067 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v6904)
  t275 = (v6905 | 0xdce65e2b)
  t276 = (v6908 & 0x1)
  t277 = extract<63:56>(v6953)
  t278 = extract<55:48>(v6953)
  t279 = extract<47:40>(v6953)
  t280 = extract<39:32>(v6953)
  t281 = extract<31:24>(v6953)
  t282 = extract<23:16>(v6953)
  t283 = extract<15:8>(v6953)
  t284 = extract<63:56>(v6539)
  t285 = extract<55:48>(v6539)
  t286 = extract<47:40>(v6539)
  t287 = extract<39:32>(v6539)
  t288 = extract<31:24>(v6539)
  t289 = extract<23:16>(v6539)
  t290 = extract<15:8>(v6539)
  t291 = extract<63:56>(v6619)
  t292 = extract<55:48>(v6619)
  t293 = extract<47:40>(v6619)
  t294 = extract<39:32>(v6619)
  t295 = extract<31:24>(v6619)
  t296 = extract<23:16>(v6619)
  t297 = extract<15:8>(v6619)
  t298 = extract<63:56>(v6744)
  t299 = extract<55:48>(v6744)
  t300 = extract<47:40>(v6744)
  t301 = extract<39:32>(v6744)
  t302 = extract<31:24>(v6744)
  t303 = extract<23:16>(v6744)
  t304 = extract<15:8>(v6744)
  t305 = extract<63:56>(v6793)
  t306 = extract<55:48>(v6793)
  t307 = extract<47:40>(v6793)
  t308 = extract<39:32>(v6793)
  t309 = extract<31:24>(v6793)
  t310 = extract<23:16>(v6793)
  t311 = extract<15:8>(v6793)
  t312 = extract<63:56>(v6840)
  t313 = extract<55:48>(v6840)
  t314 = extract<47:40>(v6840)
  t315 = extract<39:32>(v6840)
  t316 = extract<31:24>(v6840)
  t317 = extract<23:16>(v6840)
  t318 = extract<15:8>(v6840)
  t319 = extract<63:56>(v7062)
  t320 = extract<55:48>(v7062)
  t321 = extract<47:40>(v7062)
  t322 = extract<39:32>(v7062)
  t323 = extract<31:24>(v7062)
  t324 = extract<23:16>(v7062)
  t325 = extract<15:8>(v7062)
  t326 = extract<63:56>(v7054)
  t327 = extract<55:48>(v7054)
  t328 = extract<47:40>(v7054)
  t329 = extract<39:32>(v7054)
  t330 = extract<31:24>(v7054)
  t331 = extract<23:16>(v7054)
  t332 = extract<15:8>(v7054)
  t333 = (0xd55a6835 * v6310)
  t334 = (v7190 + 0x1fb4189c)
  t335 = (v7195 + 0xb744fddb)
  t336 = extract<31:24>(v7204)
  t337 = extract<23:16>(v7204)
  t338 = extract<15:8>(v7204)
  t339 = (0xd145ac1 * v6310)
  t340 = (v7290 + 0x116e1480)
  t341 = (v7295 + 0x883929fa)
  t342 = extract<31:24>(v7304)
  t343 = extract<23:16>(v7304)
  t344 = extract<15:8>(v7304)
  t345 = extract<7:0>(v7304)
  t346 = extract<63:56>(v7344)
  t347 = extract<55:48>(v7344)
  t348 = extract<47:40>(v7344)
  t349 = extract<39:32>(v7344)
  t350 = extract<31:24>(v7344)
  t351 = extract<23:16>(v7344)
  t352 = extract<15:8>(v7344)
  t353 = concat(v7071, v7072, v7073, v7074, v7075, v7076, v7077, v7078, v7082, v7083, v7084, v7085, v7086, v7087, v7088, v7089)
  t354 = extract<7:0>(v7646)
  t355 = (0x2 * extract<7:0>(v7646))
  t356 = (0x3 * extract<7:0>(v7646))
  t357 = (0x4 * extract<7:0>(v7646))
  t358 = (0x5 * extract<7:0>(v7646))
  t359 = (0x6 * extract<7:0>(v7646))
  t360 = (0x7 * extract<7:0>(v7646))
  t361 = (0x8 * extract<7:0>(v7646))
  t362 = (0x9 * extract<7:0>(v7646))
  t363 = (0xa * extract<7:0>(v7646))
  t364 = (0xb * extract<7:0>(v7646))
  t365 = (0xc * extract<7:0>(v7646))
  t366 = (0xd * extract<7:0>(v7646))
  t367 = (0xe * extract<7:0>(v7646))
  t368 = (0xf * extract<7:0>(v7646))
  t369 = (0x10 * extract<7:0>(v7646))
  t370 = (0x11 * extract<7:0>(v7646))
  t371 = (0x12 * extract<7:0>(v7646))
  t372 = (0x13 * extract<7:0>(v7646))
  t373 = (0x14 * extract<7:0>(v7646))
  t374 = (0x15 * extract<7:0>(v7646))
  t375 = (0x16 * extract<7:0>(v7646))
  t376 = (0x17 * extract<7:0>(v7646))
  t377 = (0x18 * extract<7:0>(v7646))
  t378 = (0x19 * extract<7:0>(v7646))
  t379 = (0x1a * extract<7:0>(v7646))
  t380 = (0x1b * extract<7:0>(v7646))
  t381 = (0x1c * extract<7:0>(v7646))
  t382 = (0x1d * extract<7:0>(v7646))
  t383 = (0x1e * extract<7:0>(v7646))
  t384 = (0x1f * extract<7:0>(v7646))
  t385 = (0x20 * extract<7:0>(v7646))
  t386 = (0x21 * extract<7:0>(v7646))
  t387 = (0x22 * extract<7:0>(v7646))
  t388 = (0x23 * extract<7:0>(v7646))
  t389 = (0x24 * extract<7:0>(v7646))
  t390 = (0x25 * extract<7:0>(v7646))
  t391 = (0x26 * extract<7:0>(v7646))
  t392 = (0x27 * extract<7:0>(v7646))
  t393 = (0x28 * extract<7:0>(v7646))
  t394 = (0x29 * extract<7:0>(v7646))
  t395 = (0x2a * extract<7:0>(v7646))
  t396 = (0x2b * extract<7:0>(v7646))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422bc220: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b1a17b: mov rbp, rsp
    rbp = v2770;

    // 0x140b1a194: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140b1a1f5: mov rcx, rdx
    rcx = v2902;

    // 0x140b1a1f8: or rcx, r13
    rcx = v2853;

    // 0x140b1a1fb: mov rsi, rcx
    rsi = v2917;

    // 0x140b1a1fe: imul rsi, rax
    rsi = v2796;

    // 0x140b1a225: mov r9, rdi
    r9 = v2959;

    // 0x140b1a233: mov r11, rdx
    r11 = v2980;

    // 0x140b1a24a: mov rdx, rax
    rdx = v2796;

    // 0x140b1a25d: imul r8, rcx
    r8 = v3022;

    // 0x140b1a284: imul rdx, rcx
    rdx = v3069;

    // 0x140b1a29c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b1a2a7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b1a2b0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140b1a2b9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b1a2c8: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140b1a2d0: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140b1a2d8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b1a2e4: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x140b1a2f3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140b1a2fb: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140b1a36d: add rsi, rdx
    rsi = t1;

    // 0x140b1a377: mov rdi, rax
    rdi = v3356;

    // 0x140b1a37a: sub rdi, rsi
    rdi = t2;

    // 0x140b1a387: add r8, rdi
    r8 = t3;

    // 0x140b1a38a: imul r8, rcx
    r8 = v3370;

    // 0x140b1a38e: add r8, rsi
    r8 = t4;

    // 0x140b1a3ab: mov rbx, r11
    rbx = v3157;

    // 0x140b1a3d3: mov rdi, rax
    rdi = v3356;

    // 0x140b1a3d6: sub rdx, rax
    rdx = t5;

    // 0x140b1a3d9: add rsi, rdx
    rsi = t6;

    // 0x140b1a3e6: add rcx, rsi
    rcx = t7;

    // 0x140b1a3e9: mov r8, r13
    r8 = v2853;

    // 0x140b1a3f0: imul rcx, r13
    rcx = v3472;

    // 0x140b1a41e: mov r13, rdi
    r13 = v3452;

    // 0x140b1a44b: add rdi, rdx
    rdi = t8;

    // 0x140b1a44e: imul rsi, rax
    rsi = v3570;

    // 0x140b1a452: sub rdi, rsi
    rdi = t9;

    // 0x140b1a45f: add rdx, rdi
    rdx = t10;

    // 0x140b1a46f: mov r15, r10
    r15 = v2804;

    // 0x140b1a48d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2872;

    // 0x140b1a491: imul rdx, r14
    rdx = v3609;

    // 0x140b1a495: add r13, rdx
    r13 = t11;

    // 0x140b1a49c: sub rdi, rdx
    rdi = t12;

    // 0x140b1a4a9: add rax, rdi
    rax = t13;

    // 0x140b1a4ac: mov rsi, rax
    rsi = v3711;

    // 0x140b1a4bb: mov r9, qword ptr [rbp - 0x38]
    r9 = v3159;

    // 0x140b1a4bf: mov r12, r9
    r12 = v3734;

    // 0x140b1a4d3: mov rax, r10
    rax = v3759;

    // 0x140b1a4e1: mov r11, rdx
    r11 = v3772;

    // 0x140b1a4f3: add r11, rcx
    r11 = v3785;

    // 0x140b1a4f6: mov rcx, r11
    rcx = v3800;

    // 0x140b1a4f9: add r11, rax
    r11 = v3765;

    // 0x140b1a4fc: imul rsi, r8
    rsi = v3719;

    // 0x140b1a525: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x140b1a52c: imul rax, r14
    rax = v3873;

    // 0x140b1a545: mov rbx, r11
    rbx = v3810;

    // 0x140b1a578: mov rcx, rbx
    rcx = v3918;

    // 0x140b1a5c5: mov r12, qword ptr [rbp - 0x38]
    r12 = v3159;

    // 0x140b1a5f1: mov r9, qword ptr [rbp - 0x48]
    r9 = v3898;

    // 0x140b1a671: mov rax, qword ptr [rbp - 0x10]
    rax = v3881;

    // 0x140b1a67c: mov rcx, rax
    rcx = v4418;

    // 0x140b1a68c: mov r8, rax
    r8 = v4430;

    // 0x140b1a69c: mov r13, qword ptr [rbp - 0x38]
    r13 = v3159;

    // 0x140b1a6a0: mov rdx, r13
    rdx = v4450;

    // 0x140b1a6a3: xor rdx, rax
    rdx = v4448;

    // 0x140b1a6aa: mov rcx, rdx
    rcx = v4461;

    // 0x140b1a6b1: mov rsi, rdx
    rsi = v4461;

    // 0x140b1a6bb: mov r15, qword ptr [rbp - 0x68]
    r15 = v2853;

    // 0x140b1a6bf: imul rdi, r15
    rdi = v4440;

    // 0x140b1a6de: mov rdx, r13
    rdx = v4450;

    // 0x140b1a6e1: xor rdx, rax
    rdx = v4526;

    // 0x140b1a6e8: mov rcx, rdx
    rcx = v4537;

    // 0x140b1a6ef: mov r10, rdx
    r10 = v4537;

    // 0x140b1a703: mov r8, r13
    r8 = v4450;

    // 0x140b1a706: xor r8, rdi
    r8 = v4566;

    // 0x140b1a70d: mov rcx, r8
    rcx = v4577;

    // 0x140b1a714: mov r9, r8
    r9 = v4577;

    // 0x140b1a71b: shr r9, cl
    r9 = v4592;

    // 0x140b1a764: mov rdi, r13
    rdi = v4450;

    // 0x140b1a767: xor rdi, rax
    rdi = v4691;

    // 0x140b1a76e: mov rcx, rdi
    rcx = v4702;

    // 0x140b1a775: mov r8, rdi
    r8 = v4702;

    // 0x140b1a7ab: mov rdi, r13
    rdi = v4450;

    // 0x140b1a7ae: xor rdi, rax
    rdi = v4777;

    // 0x140b1a7b5: mov rcx, rdi
    rcx = v4788;

    // 0x140b1a7bc: mov r8, rdi
    r8 = v4788;

    // 0x140b1a7f7: mov rax, r13
    rax = v4450;

    // 0x140b1a7fa: xor rax, rdi
    rax = v4872;

    // 0x140b1a801: mov rcx, rax
    rcx = v4883;

    // 0x140b1a808: mov rsi, rax
    rsi = v4883;

    // 0x140b1a81f: mov r9, r13
    r9 = v4450;

    // 0x140b1a822: xor r9, r8
    r9 = v4919;

    // 0x140b1a829: mov rcx, r9
    rcx = v4930;

    // 0x140b1a830: mov rax, r9
    rax = v4930;

    // 0x140b1a852: mov r8, r13
    r8 = v4450;

    // 0x140b1a855: xor r8, rdi
    r8 = v4981;

    // 0x140b1a85c: mov rcx, r8
    rcx = v4992;

    // 0x140b1a863: mov r9, r8
    r9 = v4992;

    // 0x140b1a89f: mov r10, qword ptr [rbp - 0x88]
    r10 = v2804;

    // 0x140b1a8a9: mov r11, qword ptr [rbp - 0x30]
    r11 = v3528;

    // 0x140b1a8c1: sub rdi, rdx
    rdi = v5103;

    // 0x140b1a8c4: imul rdi, rsi
    rdi = v5105;

    // 0x140b1a8df: mov r8, r13
    r8 = v4450;

    // 0x140b1a8e2: xor r8, rsi
    r8 = v5137;

    // 0x140b1a8e9: mov rcx, r8
    rcx = v5148;

    // 0x140b1a8f0: mov r9, r8
    r9 = v5148;

    // 0x140b1a904: mov rbx, r11
    rbx = v5188;

    // 0x140b1a923: mov r11, rcx
    r11 = v5231;

    // 0x140b1a930: mov r8, r13
    r8 = v4450;

    // 0x140b1a933: xor r8, rsi
    r8 = v5235;

    // 0x140b1a93a: mov rcx, r8
    rcx = v5246;

    // 0x140b1a941: mov r9, r8
    r9 = v5246;

    // 0x140b1a948: shr r9, cl
    r9 = v5261;

    // 0x140b1a962: add rdi, rdx
    rdi = v5113;

    // 0x140b1a979: add rbx, rdi
    rbx = v5313;

    // 0x140b1a986: mov rdx, r13
    rdx = v4450;

    // 0x140b1a989: xor rdx, rax
    rdx = v5351;

    // 0x140b1a990: mov rcx, rdx
    rcx = v5362;

    // 0x140b1a997: mov rdi, rdx
    rdi = v5362;

    // 0x140b1a9ae: mov r9, r13
    r9 = v4450;

    // 0x140b1a9b1: xor r9, r8
    r9 = v5398;

    // 0x140b1a9b8: mov rcx, r9
    rcx = v5409;

    // 0x140b1a9bf: mov rdx, r9
    rdx = v5409;

    // 0x140b1a9e1: mov r8, r13
    r8 = v4450;

    // 0x140b1a9e4: xor r8, rax
    r8 = v5460;

    // 0x140b1a9eb: mov rcx, r8
    rcx = v5471;

    // 0x140b1a9f2: mov r9, r8
    r9 = v5471;

    // 0x140b1aa2e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2872;

    // 0x140b1aa37: mov r11, r10
    r11 = v5079;

    // 0x140b1aa4e: imul r8, rax
    r8 = v5573;

    // 0x140b1aa52: mov rax, rcx
    rax = v5502;

    // 0x140b1aa65: mov r9, r13
    r9 = v4450;

    // 0x140b1aa68: xor r9, rdx
    r9 = v5609;

    // 0x140b1aa6f: mov rcx, r9
    rcx = v5620;

    // 0x140b1aa76: mov r10, r9
    r10 = v5620;

    // 0x140b1aaa6: mov rsi, rcx
    rsi = v5701;

    // 0x140b1aab3: mov r10, r13
    r10 = v4450;

    // 0x140b1aab6: xor r10, rdx
    r10 = v5705;

    // 0x140b1aabd: mov rcx, r10
    rcx = v5716;

    // 0x140b1aac4: mov r9, r10
    r9 = v5716;

    // 0x140b1aacb: shr r9, cl
    r9 = v5731;

    // 0x140b1aad3: mov r12, rsi
    r12 = v5747;

    // 0x140b1aaf4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3129;

    // 0x140b1aaf8: mov r10, rsi
    r10 = v5803;

    // 0x140b1aafb: xor r10, rdi
    r10 = t14;

    // 0x140b1aafe: imul r10, rdi
    r10 = t15;

    // 0x140b1ab02: mov rcx, r10
    rcx = v5814;

    // 0x140b1ab05: shr rcx, 0x3c
    rcx = t16;

    // 0x140b1ab09: mov rax, r10
    rax = v5814;

    // 0x140b1ab0c: shr rax, 0x20
    rax = t17;

    // 0x140b1ab10: shr rax, cl
    rax = t18;

    // 0x140b1ab20: xor rax, r10
    rax = t19;

    // 0x140b1ab23: imul rax, rdi
    rax = t20;

    // 0x140b1ab31: mov r9, rsi
    r9 = v5803;

    // 0x140b1ab34: xor r9, rdi
    r9 = t21;

    // 0x140b1ab37: imul r9, rdi
    r9 = t22;

    // 0x140b1ab3b: mov rcx, r9
    rcx = v5875;

    // 0x140b1ab3e: shr rcx, 0x3c
    rcx = t23;

    // 0x140b1ab42: mov r14, r9
    r14 = v5875;

    // 0x140b1ab45: shr r14, 0x20
    r14 = t24;

    // 0x140b1ab49: shr r14, cl
    r14 = t25;

    // 0x140b1ab4c: xor r14, r9
    r14 = t26;

    // 0x140b1ab4f: imul r14, rdi
    r14 = t27;

    // 0x140b1ab57: mov rdi, r11
    rdi = v5569;

    // 0x140b1ab68: lea r10, [r8 + rdx]
    r10 = v5594;

    // 0x140b1ab83: imul r9, rcx
    r9 = v5955;

    // 0x140b1ab87: xor r14, rax
    r14 = t28;

    // 0x140b1aba5: mov r15, rsi
    r15 = v5803;

    // 0x140b1aba8: xor r15, r14
    r15 = t29;

    // 0x140b1abab: imul r15, r14
    r15 = t30;

    // 0x140b1abaf: mov rcx, r15
    rcx = v6012;

    // 0x140b1abb2: shr rcx, 0x3c
    rcx = t31;

    // 0x140b1abb6: mov r12, r15
    r12 = v6012;

    // 0x140b1abb9: shr r12, 0x20
    r12 = t32;

    // 0x140b1abbd: shr r12, cl
    r12 = t33;

    // 0x140b1abc0: xor r12, r15
    r12 = t34;

    // 0x140b1abc3: imul r12, r14
    r12 = t35;

    // 0x140b1abc7: xor r12, rax
    r12 = t36;

    // 0x140b1abd7: sete dil
    rdi = t37;

    // 0x140b1abe9: mov r15, rsi
    r15 = v5803;

    // 0x140b1abec: xor r15, r14
    r15 = t38;

    // 0x140b1abef: imul r15, r14
    r15 = t39;

    // 0x140b1abf3: mov rcx, r15
    rcx = v6086;

    // 0x140b1abf6: shr rcx, 0x3c
    rcx = t40;

    // 0x140b1abfa: mov r12, r15
    r12 = v6086;

    // 0x140b1abfd: shr r12, 0x20
    r12 = t41;

    // 0x140b1ac01: shr r12, cl
    r12 = t42;

    // 0x140b1ac04: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3682;

    // 0x140b1ac08: mov r13, qword ptr [rbp - 0x40]
    r13 = v3818;

    // 0x140b1ac0c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4496;

    // 0x140b1ac18: xor r12, r15
    r12 = t43;

    // 0x140b1ac1b: imul r12, r14
    r12 = t44;

    // 0x140b1ac1f: xor r12, rax
    r12 = t45;

    // 0x140b1ac2f: sete r11b
    r11 = t46;

    // 0x140b1ac41: xor rsi, r15
    rsi = t47;

    // 0x140b1ac44: imul rsi, r15
    rsi = t48;

    // 0x140b1ac48: mov rcx, rsi
    rcx = v6175;

    // 0x140b1ac4b: shr rcx, 0x3c
    rcx = t49;

    // 0x140b1ac4f: mov r14, rsi
    r14 = v6175;

    // 0x140b1ac52: shr r14, 0x20
    r14 = t50;

    // 0x140b1ac56: shr r14, cl
    r14 = t51;

    // 0x140b1ac59: xor r14, rsi
    r14 = t52;

    // 0x140b1ac5c: imul r14, r15
    r14 = t53;

    // 0x140b1ac60: xor r14, rax
    r14 = t54;

    // 0x140b1ac63: mov rax, r14
    rax = v6215;

    // 0x140b1ac66: sub rax, rbx
    rax = t55;

    // 0x140b1ac69: sub rax, r8
    rax = t56;

    // 0x140b1ac6c: sub rax, rdx
    rax = v6232;

    // 0x140b1ac6f: sub rax, r9
    rax = t57;

    // 0x140b1ac7c: add rdx, rax
    rdx = t58;

    // 0x140b1ac96: and dil, byte ptr [rbp - 0x10]
    rdi = t59;

    // 0x140b1ac9a: and dil, r11b
    rdi = t60;

    // 0x140b1ac9d: movzx eax, dil
    rax = t61;

    // 0x140b1aca1: and eax, dword ptr [rbp - 0x68]
    rax = t62;

    // 0x140b1aca8: imul rdx, rax
    rdx = t63;

    // 0x140b1acac: add rcx, rdx
    rcx = t64;

    // 0x140b1acbd: mov r8, qword ptr [rbp - 0x88]
    r8 = v2804;

    // 0x140b1acc7: mov rax, qword ptr [rbp - 0x60]
    rax = v3116;

    // 0x140b1accb: sub rax, rdx
    rax = t65;

    // 0x140b1acd8: add rax, r15
    rax = t66;

    // 0x140b1acdb: mov r13, qword ptr [rbp - 0x28]
    r13 = v5747;

    // 0x140b1acdf: mov r9, r13
    r9 = v6383;

    // 0x140b1ace2: mov r11, qword ptr [rbp - 0x30]
    r11 = v5581;

    // 0x140b1ace6: or r9, r11
    r9 = v6387;

    // 0x140b1acfd: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5213;

    // 0x140b1ad19: or r10, r9
    r10 = v6389;

    // 0x140b1ad1c: imul r10, rax
    r10 = v6375;

    // 0x140b1ad20: add rdx, r10
    rdx = t67;

    // 0x140b1ad23: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3647;

    // 0x140b1ad2a: sub rcx, rdx
    rcx = t68;

    // 0x140b1ad2d: add rcx, r15
    rcx = t69;

    // 0x140b1ad30: sub rax, r10
    rax = t70;

    // 0x140b1ad33: mov r12, qword ptr [rbp - 0x18]
    r12 = v5963;

    // 0x140b1ad37: imul rcx, r12
    rcx = v6485;

    // 0x140b1ad3b: sub rax, rcx
    rax = t71;

    // 0x140b1ad3e: add rcx, rdx
    rcx = t72;

    // 0x140b1ad4b: add r15, rcx
    r15 = t73;

    // 0x140b1ad4e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6311;

    // 0x140b1ad52: imul rax, rdx
    rax = t74;

    // 0x140b1ad56: add r15, rax
    r15 = t75;

    // 0x140b1ad63: mov rdi, r8
    rdi = v6354;

    // 0x140b1ad69: mov rax, qword ptr [rbp - 0xf0]
    rax = v3142;

    // 0x140b1ad70: sub rax, r9
    rax = t76;

    // 0x140b1ad7d: add r10, rax
    r10 = t77;

    // 0x140b1ad8d: or rsi, rdx
    rsi = v6533;

    // 0x140b1ad90: mov rax, qword ptr [rbp - 0x70]
    rax = v2823;

    // 0x140b1ad94: or rax, rsi
    rax = v6588;

    // 0x140b1ad9b: imul r10, rax
    r10 = t78;

    // 0x140b1ad9f: add r8, r10
    r8 = t79;

    // 0x140b1adac: mov rax, qword ptr [rbp - 0x38]
    rax = v3159;

    // 0x140b1adb0: sub r10, rax
    r10 = v6627;

    // 0x140b1adb3: imul r10, r11
    r10 = v6631;

    // 0x140b1adb7: add rax, r10
    rax = v6639;

    // 0x140b1adc7: mov rcx, rdi
    rcx = v6549;

    // 0x140b1adda: mov rbx, r13
    rbx = v6383;

    // 0x140b1ade1: add rax, r9
    rax = v6643;

    // 0x140b1ade4: add r9, r10
    r9 = v6639;

    // 0x140b1ade7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4390;

    // 0x140b1adee: imul rdi, r12
    rdi = v6704;

    // 0x140b1adfb: imul r9, rdx
    r9 = t80;

    // 0x140b1adff: add r9, rax
    r9 = t81;

    // 0x140b1ae02: mov r13, qword ptr [rbp - 0x118]
    r13 = v2902;

    // 0x140b1ae09: mov r10, r13
    r10 = v6752;

    // 0x140b1ae0c: or r10, r12
    r10 = v6501;

    // 0x140b1ae0f: or r10, rbx
    r10 = v6756;

    // 0x140b1ae12: or r10, rsi
    r10 = t82;

    // 0x140b1ae1f: imul rbx, r10
    rbx = t83;

    // 0x140b1ae2d: add rdx, rbx
    rdx = t84;

    // 0x140b1ae30: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t85;

    // 0x140b1ae45: mov rax, qword ptr [rbp - 0x100]
    rax = v3187;

    // 0x140b1ae4c: sub rax, r10
    rax = t86;

    // 0x140b1ae59: add r12, rax
    r12 = t87;

    // 0x140b1ae5c: imul r12, qword ptr [rbp - 0x70]
    r12 = t88;

    // 0x140b1ae6e: add rbx, r12
    rbx = t89;

    // 0x140b1ae71: mov rax, qword ptr [rbp - 0x108]
    rax = v3213;

    // 0x140b1ae89: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3200;

    // 0x140b1aea3: mov al, byte ptr [rbp - 0x10]
    rax = t90;

    // 0x140b1aea6: and al, byte ptr [rbp - 0x40]
    rax = t91;

    // 0x140b1aea9: and al, byte ptr [rbp - 2]
    rax = t92;

    // 0x140b1aeac: movzx edi, al
    rdi = t93;

    // 0x140b1aeaf: or edi, ecx
    rdi = t94;

    // 0x140b1aeb1: and edi, dword ptr [rbp - 0x68]
    rdi = t95;

    // 0x140b1aeb4: mov rax, qword ptr [rbp - 0xa0]
    rax = v5683;

    // 0x140b1aec2: mov r11, r13
    r11 = v6752;

    // 0x140b1aec5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6396;

    // 0x140b1aed3: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140b1aeda: mov r13, qword ptr [rbp - 0x58]
    r13 = v6333;

    // 0x140b1af07: setne dl
    rdx = t96;

    // 0x140b1af0a: or dl, r11b
    rdx = t96;

    // 0x140b1af0d: and dl, cl
    rdx = t97;

    // 0x140b1af12: or rax, rdi
    rax = v6917;

    // 0x140b1af19: imul rax, r10
    rax = t98;

    // 0x140b1af1d: add rax, qword ptr [rbp - 0x130]
    rax = t99;

    // 0x140b1af24: adc rsi, qword ptr [rbp - 0x138]
    rsi = t100;

    // 0x140b1af4e: mov r9, qword ptr [rbp - 0x90]
    r9 = v3103;

    // 0x140b1af7d: mov r10, qword ptr [rbp - 0x30]
    r10 = v5581;

    // 0x140b1af90: mov r11, qword ptr [rbp - 0x20]
    r11 = v6311;

    // 0x140b1af94: imul esi, r11d
    rsi = t101;

    // 0x140b1af98: add esi, r8d
    rsi = t102;

    // 0x140b1af9b: add esi, 0xb744fddb
    rsi = t103;

    // 0x140b1afc3: mov rdi, r10
    rdi = v7164;

    // 0x140b1afcf: mov r10, r11
    r10 = v7188;

    // 0x140b1afd2: imul eax, r10d
    rax = t104;

    // 0x140b1afd6: add eax, edx
    rax = t105;

    // 0x140b1afd8: add eax, 0x883929fa
    rax = t106;

    // 0x140b1aff2: add rax, r14
    rax = t107;

    // 0x140b1aff5: imul rax, r11
    rax = t108;

    // 0x140b1b003: add rdx, rax
    rdx = t109;

    // 0x140b1b03f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5057;

    // 0x140b1b058: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5277;

    // 0x140b1b05f: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5085;

    // 0x140b1b070: add rsi, rdx
    rsi = v7420;

    // 0x140b1b073: imul rcx, rsi
    rcx = v7422;

    // 0x140b1b087: imul rsi, rdi
    rsi = v7444;

    // 0x140b1b0a0: sub rdx, rdi
    rdx = v7456;

    // 0x140b1b0b0: imul r8, qword ptr [rbp - 0x18]
    r8 = v7488;

    // 0x140b1b0c5: imul r9, r11
    r9 = t110;

    // 0x140b1b0c9: add rax, qword ptr [rbp - 0x120]
    rax = v3157;

    // 0x140b1b0d6: add rax, rdi
    rax = v7538;

    // 0x140b1b0dc: add rax, r9
    rax = t111;

    // 0x140b1b0e9: add rdx, rax
    rdx = t112;

    // 0x140b1b0ec: add rdx, r13
    rdx = t113;

    // 0x140b1b0f6: pop rbp
    rbp = v2057;

    // 0x1403b8a1d: mov rsp, r12
    rsp = v6951;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6539;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6619;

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
    rax = v6744;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6793;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6840;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t114;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b8a2d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t129;
    *(uint8_t*)0x7fff001fee96 = t130;
    *(uint8_t*)0x7fff001fee95 = t131;
    *(uint8_t*)0x7fff001fee94 = t132;
    *(uint8_t*)0x7fff001fee93 = t133;
    *(uint8_t*)0x7fff001fee92 = t134;
    *(uint8_t*)0x7fff001fee91 = t135;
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
    *(uint8_t*)0x7fff001feecf = t136;
    *(uint8_t*)0x7fff001feece = t137;
    *(uint8_t*)0x7fff001feecd = t138;
    *(uint8_t*)0x7fff001feecc = t139;
    *(uint8_t*)0x7fff001feecb = t140;
    *(uint8_t*)0x7fff001feeca = t141;
    *(uint8_t*)0x7fff001feec9 = t142;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t143;
    *(uint8_t*)0x7fff001fee26 = t144;
    *(uint8_t*)0x7fff001fee25 = t145;
    *(uint8_t*)0x7fff001fee24 = t146;
    *(uint8_t*)0x7fff001fee23 = t147;
    *(uint8_t*)0x7fff001fee22 = t148;
    *(uint8_t*)0x7fff001fee21 = t149;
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
    *(uint8_t*)0x7fff001fef2f = t150;
    *(uint8_t*)0x7fff001fef2e = t151;
    *(uint8_t*)0x7fff001fef2d = t152;
    *(uint8_t*)0x7fff001fef2c = t153;
    *(uint8_t*)0x7fff001fef2b = t154;
    *(uint8_t*)0x7fff001fef2a = t155;
    *(uint8_t*)0x7fff001fef29 = t156;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t157;
    *(uint8_t*)0x7fff001fef3e = t158;
    *(uint8_t*)0x7fff001fef3d = t159;
    *(uint8_t*)0x7fff001fef3c = t160;
    *(uint8_t*)0x7fff001fef3b = t161;
    *(uint8_t*)0x7fff001fef3a = t162;
    *(uint8_t*)0x7fff001fef39 = t163;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t164;
    *(uint8_t*)0x7fff001fef46 = t165;
    *(uint8_t*)0x7fff001fef45 = t166;
    *(uint8_t*)0x7fff001fef44 = t167;
    *(uint8_t*)0x7fff001fef43 = t168;
    *(uint8_t*)0x7fff001fef42 = t169;
    *(uint8_t*)0x7fff001fef41 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef97 = t178;
    *(uint8_t*)0x7fff001fef96 = t179;
    *(uint8_t*)0x7fff001fef95 = t180;
    *(uint8_t*)0x7fff001fef94 = t181;
    *(uint8_t*)0x7fff001fef93 = t182;
    *(uint8_t*)0x7fff001fef92 = t183;
    *(uint8_t*)0x7fff001fef91 = t184;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t185;
    *(uint8_t*)0x7fff001fef9e = t186;
    *(uint8_t*)0x7fff001fef9d = t187;
    *(uint8_t*)0x7fff001fef9c = t188;
    *(uint8_t*)0x7fff001fef9b = t189;
    *(uint8_t*)0x7fff001fef9a = t190;
    *(uint8_t*)0x7fff001fef99 = t191;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t192;
    *(uint8_t*)0x7fff001fefb6 = t193;
    *(uint8_t*)0x7fff001fefb5 = t194;
    *(uint8_t*)0x7fff001fefb4 = t195;
    *(uint8_t*)0x7fff001fefb3 = t196;
    *(uint8_t*)0x7fff001fefb2 = t197;
    *(uint8_t*)0x7fff001fefb1 = t198;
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

    // 0x1404193be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422bc231: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422bc242: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b1a17a: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b1a1a8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18e6b517134419bb;

    // 0x140b1a1ae: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2823;

    // 0x140b1a1bf: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18e6b517134419bc;

    // 0x140b1a1d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x56294130c75b3568;

    // 0x140b1a1d8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2872;

    // 0x140b1a1e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x56294130c75b3567;

    // 0x140b1a1ee: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2902;

    // 0x140b1a20f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xdf;
    *(uint8_t*)0x7fff001fed0e = 0xbd;
    *(uint8_t*)0x7fff001fed0d = 0xd5;
    *(uint8_t*)0x7fff001fed0c = 0xb4;
    *(uint8_t*)0x7fff001fed0b = 0x51;
    *(uint8_t*)0x7fff001fed0a = 0xc5;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v2932;

    // 0x140b1a228: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xe5;
    *(uint8_t*)0x7fff001fed06 = 0xee;
    *(uint8_t*)0x7fff001fed05 = 0x92;
    *(uint8_t*)0x7fff001fed04 = 0xa2;
    *(uint8_t*)0x7fff001fed03 = 0x4f;
    *(uint8_t*)0x7fff001fed02 = 0xc6;
    *(uint8_t*)0x7fff001fed01 = 0x66;
    *(uint64_t*)0x7fff001fed00 = v2959;

    // 0x140b1a236: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v2980;

    // 0x140b1a2a0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xe1;
    *(uint8_t*)0x7fff001feda6 = 0x9f;
    *(uint8_t*)0x7fff001feda5 = 0xe8;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0x7a;
    *(uint8_t*)0x7fff001feda2 = 0x28;
    *(uint8_t*)0x7fff001feda1 = 0x73;
    *(uint64_t*)0x7fff001feda0 = v3103;

    // 0x140b1a2ac: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t199;
    *(uint8_t*)0x7fff001fedd6 = t200;
    *(uint8_t*)0x7fff001fedd5 = t201;
    *(uint8_t*)0x7fff001fedd4 = t202;
    *(uint8_t*)0x7fff001fedd3 = t203;
    *(uint8_t*)0x7fff001fedd2 = t204;
    *(uint8_t*)0x7fff001fedd1 = t205;
    *(uint64_t*)0x7fff001fedd0 = v3116;

    // 0x140b1a2b5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t206;
    *(uint8_t*)0x7fff001fee16 = t207;
    *(uint8_t*)0x7fff001fee15 = t208;
    *(uint8_t*)0x7fff001fee14 = t209;
    *(uint8_t*)0x7fff001fee13 = t210;
    *(uint8_t*)0x7fff001fee12 = t211;
    *(uint8_t*)0x7fff001fee11 = t212;
    *(uint64_t*)0x7fff001fee10 = v3129;

    // 0x140b1a2c1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t213;
    *(uint8_t*)0x7fff001fed46 = t214;
    *(uint8_t*)0x7fff001fed45 = t215;
    *(uint8_t*)0x7fff001fed44 = t216;
    *(uint8_t*)0x7fff001fed43 = t217;
    *(uint8_t*)0x7fff001fed42 = t218;
    *(uint8_t*)0x7fff001fed41 = t219;
    *(uint64_t*)0x7fff001fed40 = v3142;

    // 0x140b1a2e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3159;

    // 0x140b1a2ec: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t220;
    *(uint8_t*)0x7fff001fed3e = t221;
    *(uint8_t*)0x7fff001fed3d = t222;
    *(uint8_t*)0x7fff001fed3c = t223;
    *(uint8_t*)0x7fff001fed3b = t224;
    *(uint8_t*)0x7fff001fed3a = t225;
    *(uint8_t*)0x7fff001fed39 = t226;
    *(uint64_t*)0x7fff001fed38 = v3172;

    // 0x140b1a303: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t227;
    *(uint8_t*)0x7fff001fed36 = t228;
    *(uint8_t*)0x7fff001fed35 = t229;
    *(uint8_t*)0x7fff001fed34 = t230;
    *(uint8_t*)0x7fff001fed33 = t231;
    *(uint8_t*)0x7fff001fed32 = t232;
    *(uint8_t*)0x7fff001fed31 = t233;
    *(uint64_t*)0x7fff001fed30 = v3187;

    // 0x140b1a312: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3200;

    // 0x140b1a321: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3213;

    // 0x140b1a328: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140b1a34c: mov qword ptr [rax + r8], rbx
    *(uint8_t*)0x7fff001fece7 = t220;
    *(uint8_t*)0x7fff001fece6 = t221;
    *(uint8_t*)0x7fff001fece5 = t222;
    *(uint8_t*)0x7fff001fece4 = t223;
    *(uint8_t*)0x7fff001fece3 = t224;
    *(uint8_t*)0x7fff001fece2 = t225;
    *(uint8_t*)0x7fff001fece1 = t226;
    *(uint64_t*)0x7fff001fece0 = v3172;

    // 0x140b1a350: mov qword ptr [rax + r8], rbx
    *(uint8_t*)0x7fff001fece7 = t220;
    *(uint8_t*)0x7fff001fece6 = t221;
    *(uint8_t*)0x7fff001fece5 = t222;
    *(uint8_t*)0x7fff001fece4 = t223;
    *(uint8_t*)0x7fff001fece3 = t224;
    *(uint8_t*)0x7fff001fece2 = t225;
    *(uint8_t*)0x7fff001fece1 = t226;
    *(uint64_t*)0x7fff001fece0 = v3172;

    // 0x140b1a35a: movdqu xmmword ptr [rsi + r15], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffffe5ee92a24fc66634;

    // 0x140b1a3ae: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3157;

    // 0x140b1a3c2: mov qword ptr [rcx + r8], rsi
    *(uint8_t*)0x7fff001fece7 = 0xe6;
    *(uint8_t*)0x7fff001fece6 = 0x6e;
    *(uint8_t*)0x7fff001fece5 = 0x6d;
    *(uint8_t*)0x7fff001fece4 = 0x5b;
    *(uint8_t*)0x7fff001fece3 = 0x10;
    *(uint8_t*)0x7fff001fece2 = 0x44;
    *(uint8_t*)0x7fff001fece1 = 0xa4;
    *(uint64_t*)0x7fff001fece0 = v3422;

    // 0x140b1a3ec: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2853;

    // 0x140b1a3fe: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x901ec54f833be3ff;

    // 0x140b1a401: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140b1a411: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x901ec54f833be400;

    // 0x140b1a417: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3528;

    // 0x140b1a472: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x6a;
    *(uint8_t*)0x7fff001fedac = 0xe;
    *(uint8_t*)0x7fff001fedab = 0xdc;
    *(uint8_t*)0x7fff001fedaa = 0xe6;
    *(uint8_t*)0x7fff001feda9 = 0x5e;
    *(uint64_t*)0x7fff001feda8 = v2804;

    // 0x140b1a480: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3647;

    // 0x140b1a498: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t234;
    *(uint8_t*)0x7fff001fedde = t235;
    *(uint8_t*)0x7fff001feddd = t236;
    *(uint8_t*)0x7fff001feddc = t237;
    *(uint8_t*)0x7fff001feddb = t238;
    *(uint8_t*)0x7fff001fedda = t239;
    *(uint8_t*)0x7fff001fedd9 = t240;
    *(uint64_t*)0x7fff001fedd8 = v3682;

    // 0x140b1a4b4: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140b1a4ef: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3785;

    // 0x140b1a500: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t241;
    *(uint8_t*)0x7fff001fedf6 = t242;
    *(uint8_t*)0x7fff001fedf5 = t243;
    *(uint8_t*)0x7fff001fedf4 = t244;
    *(uint8_t*)0x7fff001fedf3 = t245;
    *(uint8_t*)0x7fff001fedf2 = t246;
    *(uint8_t*)0x7fff001fedf1 = t247;
    *(uint64_t*)0x7fff001fedf0 = v3818;

    // 0x140b1a514: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3842;

    // 0x140b1a530: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x91;
    *(uint8_t*)0x7fff001fee26 = 0xca;
    *(uint8_t*)0x7fff001fee25 = 0x17;
    *(uint8_t*)0x7fff001fee24 = 0xae;
    *(uint8_t*)0x7fff001fee23 = 0x31;
    *(uint8_t*)0x7fff001fee22 = 0x8;
    *(uint8_t*)0x7fff001fee21 = 0xa2;
    *(uint64_t*)0x7fff001fee20 = v3881;

    // 0x140b1a541: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3898;

    // 0x140b1a58c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a596: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a5f5: cmp qword ptr [rbp - 0x50], r9
    *(bytes<0>*)<sym> = v3785;

    // 0x140b1a601: cmp r9, rbx
    *(bytes<0>*)<sym> = v4188;

    // 0x140b1a609: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a61a: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a62f: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a63b: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b1a66d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xdb;
    *(uint8_t*)0x7fff001fedee = 0x40;
    *(uint8_t*)0x7fff001feded = 0x76;
    *(uint8_t*)0x7fff001fedec = 0xf1;
    *(uint8_t*)0x7fff001fedeb = 0xd1;
    *(uint8_t*)0x7fff001fedea = 0x19;
    *(uint8_t*)0x7fff001fede9 = 0xe9;
    *(uint64_t*)0x7fff001fede8 = v4390;

    // 0x140b1a6c6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdb;
    *(uint8_t*)0x7fff001fed76 = 0x40;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0xf1;
    *(uint8_t*)0x7fff001fed73 = 0xd1;
    *(uint8_t*)0x7fff001fed72 = 0x19;
    *(uint8_t*)0x7fff001fed71 = 0xe9;
    *(uint64_t*)0x7fff001fed70 = v4496;

    // 0x140b1a72f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xea;
    *(uint8_t*)0x7fff001fede6 = 0xd8;
    *(uint8_t*)0x7fff001fede5 = 0x2;
    *(uint8_t*)0x7fff001fede4 = 0x64;
    *(uint8_t*)0x7fff001fede3 = 0xed;
    *(uint8_t*)0x7fff001fede2 = 0xe2;
    *(uint8_t*)0x7fff001fede1 = 0xb;
    *(uint64_t*)0x7fff001fede0 = v4628;

    // 0x140b1a74f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9840f92ac28df8f;

    // 0x140b1a757: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140b1a795: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbcdd62db6f834c0c;

    // 0x140b1a79e: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140b1a7e2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2bdbcb4b52db68c;

    // 0x140b1a7ea: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x140b1a894: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5057;

    // 0x140b1a8b0: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5085;

    // 0x140b1a8cb: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x8e;
    *(uint8_t*)0x7fff001fed8e = 0xad;
    *(uint8_t*)0x7fff001fed8d = 0x7d;
    *(uint8_t*)0x7fff001fed8c = 0xfe;
    *(uint8_t*)0x7fff001fed8b = 0x7d;
    *(uint8_t*)0x7fff001fed8a = 0x7b;
    *(uint8_t*)0x7fff001fed89 = 0xfb;
    *(uint64_t*)0x7fff001fed88 = v5117;

    // 0x140b1a919: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xec;
    *(uint8_t*)0x7fff001fed9e = 0xc6;
    *(uint8_t*)0x7fff001fed9d = 0x66;
    *(uint8_t*)0x7fff001fed9c = 0xb9;
    *(uint8_t*)0x7fff001fed9b = 0x2f;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v5213;

    // 0x140b1a951: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5277;

    // 0x140b1aa09: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x65;
    *(uint8_t*)0x7fff001fed7e = 0x10;
    *(uint8_t*)0x7fff001fed7d = 0xaa;
    *(uint8_t*)0x7fff001fed7c = 0x27;
    *(uint8_t*)0x7fff001fed7b = 0x43;
    *(uint8_t*)0x7fff001fed7a = 0x6c;
    *(uint8_t*)0x7fff001fed79 = 0xe3;
    *(uint64_t*)0x7fff001fed78 = v5502;

    // 0x140b1aa27: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xf3;
    *(uint8_t*)0x7fff001fed86 = 0xed;
    *(uint8_t*)0x7fff001fed85 = 0xc7;
    *(uint8_t*)0x7fff001fed84 = 0xd6;
    *(uint8_t*)0x7fff001fed83 = 0x1d;
    *(uint8_t*)0x7fff001fed82 = 0x28;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v5540;

    // 0x140b1aa4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5581;

    // 0x140b1aa9c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0xab;
    *(uint8_t*)0x7fff001fed95 = 0x6b;
    *(uint8_t*)0x7fff001fed94 = 0x4;
    *(uint8_t*)0x7fff001fed93 = 0x38;
    *(uint8_t*)0x7fff001fed92 = 0x46;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v5683;

    // 0x140b1aad6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5747;

    // 0x140b1ab5f: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x2a;

    // 0x140b1ab7f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x140b1ab94: cmp r14, rcx
    *(bytes<0>*)<sym> = t248;

    // 0x140b1abd4: cmp r12, rcx
    *(bytes<0>*)<sym> = t249;

    // 0x140b1abdb: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t250;
    *(uint8_t*)0x7fff001fee2e = t250;

    // 0x140b1ac13: mov qword ptr [r13 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xdb;
    *(uint8_t*)0x7fff001ff00e = 0x40;
    *(uint8_t*)0x7fff001ff00d = 0x76;
    *(uint8_t*)0x7fff001ff00c = 0xf1;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x19;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v6119;

    // 0x140b1ac2c: cmp r12, rcx
    *(bytes<0>*)<sym> = t251;

    // 0x140b1ac9d: movzx eax, dil
    *(bytes<0>*)<sym> = t252;
    *(bytes<0>*)<sym> = t253;

    // 0x140b1aca1: and eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t254;

    // 0x140b1aca4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t255;
    *(uint8_t*)0x7fff001fee16 = t256;
    *(uint8_t*)0x7fff001fee15 = t257;
    *(uint8_t*)0x7fff001fee14 = t258;
    *(uint8_t*)0x7fff001fee13 = t259;
    *(uint8_t*)0x7fff001fee12 = t260;
    *(uint8_t*)0x7fff001fee11 = t261;
    *(uint64_t*)0x7fff001fee10 = v6311;

    // 0x140b1acaf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t262;
    *(uint8_t*)0x7fff001fedde = t263;
    *(uint8_t*)0x7fff001feddd = t264;
    *(uint8_t*)0x7fff001feddc = t265;
    *(uint8_t*)0x7fff001feddb = t266;
    *(uint8_t*)0x7fff001fedda = t267;
    *(uint8_t*)0x7fff001fedd9 = t268;
    *(uint64_t*)0x7fff001fedd8 = v6333;

    // 0x140b1aced: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6396;

    // 0x140b1ad97: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t269;
    *(uint8_t*)0x7fff001fedc6 = t270;
    *(uint8_t*)0x7fff001fedc5 = t271;
    *(uint8_t*)0x7fff001fedc4 = t272;
    *(uint8_t*)0x7fff001fedc3 = t259;
    *(uint8_t*)0x7fff001fedc2 = t260;
    *(uint8_t*)0x7fff001fedc1 = t261;
    *(uint64_t*)0x7fff001fedc0 = v6597;

    // 0x140b1aeac: movzx edi, al
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x140b1aeaf: or edi, ecx
    *(bytes<0>*)<sym> = t275;

    // 0x140b1aeb1: and edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t276;

    // 0x140b1aede: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t277;
    *(uint8_t*)0x7fff001fee46 = t278;
    *(uint8_t*)0x7fff001fee45 = t279;
    *(uint8_t*)0x7fff001fee44 = t280;
    *(uint8_t*)0x7fff001fee43 = t281;
    *(uint8_t*)0x7fff001fee42 = t282;
    *(uint8_t*)0x7fff001fee41 = t283;
    *(uint64_t*)0x7fff001fee40 = v6953;

    // 0x140b1aee2: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
    *(uint64_t*)0x7fff001fee48 = v6539;

    // 0x140b1aee7: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
    *(uint64_t*)0x7fff001feec8 = v6619;

    // 0x140b1aeef: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t298;
    *(uint8_t*)0x7fff001fef36 = t299;
    *(uint8_t*)0x7fff001fef35 = t300;
    *(uint8_t*)0x7fff001fef34 = t301;
    *(uint8_t*)0x7fff001fef33 = t302;
    *(uint8_t*)0x7fff001fef32 = t303;
    *(uint8_t*)0x7fff001fef31 = t304;
    *(uint64_t*)0x7fff001fef30 = v6744;

    // 0x140b1aef7: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t305;
    *(uint8_t*)0x7fff001fef3e = t306;
    *(uint8_t*)0x7fff001fef3d = t307;
    *(uint8_t*)0x7fff001fef3c = t308;
    *(uint8_t*)0x7fff001fef3b = t309;
    *(uint8_t*)0x7fff001fef3a = t310;
    *(uint8_t*)0x7fff001fef39 = t311;
    *(uint64_t*)0x7fff001fef38 = v6793;

    // 0x140b1aeff: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v6840;

    // 0x140b1af2b: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t319;
    *(uint8_t*)0x7fff001fefae = t320;
    *(uint8_t*)0x7fff001fefad = t321;
    *(uint8_t*)0x7fff001fefac = t322;
    *(uint8_t*)0x7fff001fefab = t323;
    *(uint8_t*)0x7fff001fefaa = t324;
    *(uint8_t*)0x7fff001fefa9 = t325;
    *(uint64_t*)0x7fff001fefa8 = v7062;

    // 0x140b1af33: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t326;
    *(uint8_t*)0x7fff001fefa6 = t327;
    *(uint8_t*)0x7fff001fefa5 = t328;
    *(uint8_t*)0x7fff001fefa4 = t329;
    *(uint8_t*)0x7fff001fefa3 = t330;
    *(uint8_t*)0x7fff001fefa2 = t331;
    *(uint8_t*)0x7fff001fefa1 = t332;
    *(uint64_t*)0x7fff001fefa0 = v7054;

    // 0x140b1af94: imul esi, r11d
    *(bytes<0>*)<sym> = t333;

    // 0x140b1af98: add esi, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x140b1af9b: add esi, 0xb744fddb
    *(bytes<0>*)<sym> = t335;

    // 0x140b1afa1: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t336;
    *(uint8_t*)0x7fff001fefda = t337;
    *(uint8_t*)0x7fff001fefd9 = t338;
    *(uint32_t*)0x7fff001fefd8 = v7204;

    // 0x140b1afd2: imul eax, r10d
    *(bytes<0>*)<sym> = t339;

    // 0x140b1afd6: add eax, edx
    *(bytes<0>*)<sym> = t340;

    // 0x140b1afd8: add eax, 0x883929fa
    *(bytes<0>*)<sym> = t341;

    // 0x140b1afdd: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t342;
    *(uint8_t*)0x7fff001fefde = t343;
    *(uint8_t*)0x7fff001fefdd = t344;
    *(uint8_t*)0x7fff001fefdc = t345;
    *(uint32_t*)0x7fff001fefdc = v7304;

    // 0x140b1b006: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t346;
    *(uint8_t*)0x7fff001fefe6 = t347;
    *(uint8_t*)0x7fff001fefe5 = t348;
    *(uint8_t*)0x7fff001fefe4 = t349;
    *(uint8_t*)0x7fff001fefe3 = t350;
    *(uint8_t*)0x7fff001fefe2 = t351;
    *(uint8_t*)0x7fff001fefe1 = t352;
    *(uint64_t*)0x7fff001fefe0 = v7344;

    // 0x140b1b018: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe0;
    *(uint8_t*)0x7fff001fefee = 0xa6;
    *(uint8_t*)0x7fff001fefed = 0xd4;
    *(uint8_t*)0x7fff001fefec = 0x95;
    *(uint8_t*)0x7fff001fefeb = 0xa2;
    *(uint8_t*)0x7fff001fefea = 0x4c;
    *(uint8_t*)0x7fff001fefe9 = 0x79;
    *(uint64_t*)0x7fff001fefe8 = v7363;

    // 0x140b1b02d: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xf8;
    *(uint8_t*)0x7fff001feff6 = 0x5e;
    *(uint8_t*)0x7fff001feff5 = 0xf0;
    *(uint8_t*)0x7fff001feff4 = 0x8c;
    *(uint8_t*)0x7fff001feff3 = 0x57;
    *(uint8_t*)0x7fff001feff2 = 0x13;
    *(uint8_t*)0x7fff001feff1 = 0x24;
    *(uint64_t*)0x7fff001feff0 = v7378;

    // 0x1403b8a20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x1403b8a25;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t353;

    // 0x1403b8a2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x1403b8a31;

    // 0xdb4076f1d119e945: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t354;
    *(uint8_t*)0xdb4076f1d119e945 = t354;

    // 0xdb4076f1d119e947: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t355;
    *(uint8_t*)0xdb4076f1d119e945 = t355;

    // 0xdb4076f1d119e949: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t356;
    *(uint8_t*)0xdb4076f1d119e945 = t356;

    // 0xdb4076f1d119e94b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t357;
    *(uint8_t*)0xdb4076f1d119e945 = t357;

    // 0xdb4076f1d119e94d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t358;
    *(uint8_t*)0xdb4076f1d119e945 = t358;

    // 0xdb4076f1d119e94f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t359;
    *(uint8_t*)0xdb4076f1d119e945 = t359;

    // 0xdb4076f1d119e951: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t360;
    *(uint8_t*)0xdb4076f1d119e945 = t360;

    // 0xdb4076f1d119e953: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t361;
    *(uint8_t*)0xdb4076f1d119e945 = t361;

    // 0xdb4076f1d119e955: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t362;
    *(uint8_t*)0xdb4076f1d119e945 = t362;

    // 0xdb4076f1d119e957: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t363;
    *(uint8_t*)0xdb4076f1d119e945 = t363;

    // 0xdb4076f1d119e959: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t364;
    *(uint8_t*)0xdb4076f1d119e945 = t364;

    // 0xdb4076f1d119e95b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t365;
    *(uint8_t*)0xdb4076f1d119e945 = t365;

    // 0xdb4076f1d119e95d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t366;
    *(uint8_t*)0xdb4076f1d119e945 = t366;

    // 0xdb4076f1d119e95f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t367;
    *(uint8_t*)0xdb4076f1d119e945 = t367;

    // 0xdb4076f1d119e961: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t368;
    *(uint8_t*)0xdb4076f1d119e945 = t368;

    // 0xdb4076f1d119e963: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t369;
    *(uint8_t*)0xdb4076f1d119e945 = t369;

    // 0xdb4076f1d119e965: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t370;
    *(uint8_t*)0xdb4076f1d119e945 = t370;

    // 0xdb4076f1d119e967: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t371;
    *(uint8_t*)0xdb4076f1d119e945 = t371;

    // 0xdb4076f1d119e969: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t372;
    *(uint8_t*)0xdb4076f1d119e945 = t372;

    // 0xdb4076f1d119e96b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t373;
    *(uint8_t*)0xdb4076f1d119e945 = t373;

    // 0xdb4076f1d119e96d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t374;
    *(uint8_t*)0xdb4076f1d119e945 = t374;

    // 0xdb4076f1d119e96f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t375;
    *(uint8_t*)0xdb4076f1d119e945 = t375;

    // 0xdb4076f1d119e971: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t376;
    *(uint8_t*)0xdb4076f1d119e945 = t376;

    // 0xdb4076f1d119e973: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t377;
    *(uint8_t*)0xdb4076f1d119e945 = t377;

    // 0xdb4076f1d119e975: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t378;
    *(uint8_t*)0xdb4076f1d119e945 = t378;

    // 0xdb4076f1d119e977: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t379;
    *(uint8_t*)0xdb4076f1d119e945 = t379;

    // 0xdb4076f1d119e979: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t380;
    *(uint8_t*)0xdb4076f1d119e945 = t380;

    // 0xdb4076f1d119e97b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t381;
    *(uint8_t*)0xdb4076f1d119e945 = t381;

    // 0xdb4076f1d119e97d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t382;
    *(uint8_t*)0xdb4076f1d119e945 = t382;

    // 0xdb4076f1d119e97f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t383;
    *(uint8_t*)0xdb4076f1d119e945 = t383;

    // 0xdb4076f1d119e981: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t384;
    *(uint8_t*)0xdb4076f1d119e945 = t384;

    // 0xdb4076f1d119e983: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t385;
    *(uint8_t*)0xdb4076f1d119e945 = t385;

    // 0xdb4076f1d119e985: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t386;
    *(uint8_t*)0xdb4076f1d119e945 = t386;

    // 0xdb4076f1d119e987: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t387;
    *(uint8_t*)0xdb4076f1d119e945 = t387;

    // 0xdb4076f1d119e989: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t388;
    *(uint8_t*)0xdb4076f1d119e945 = t388;

    // 0xdb4076f1d119e98b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t389;
    *(uint8_t*)0xdb4076f1d119e945 = t389;

    // 0xdb4076f1d119e98d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t390;
    *(uint8_t*)0xdb4076f1d119e945 = t390;

    // 0xdb4076f1d119e98f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t391;
    *(uint8_t*)0xdb4076f1d119e945 = t391;

    // 0xdb4076f1d119e991: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t392;
    *(uint8_t*)0xdb4076f1d119e945 = t392;

    // 0xdb4076f1d119e993: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t393;
    *(uint8_t*)0xdb4076f1d119e945 = t393;

    // 0xdb4076f1d119e995: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t394;
    *(uint8_t*)0xdb4076f1d119e945 = t394;

    // 0xdb4076f1d119e997: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t395;
    *(uint8_t*)0xdb4076f1d119e945 = t395;

    // 0xdb4076f1d119e999: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t396;
    *(uint8_t*)0xdb4076f1d119e945 = t396;
```
