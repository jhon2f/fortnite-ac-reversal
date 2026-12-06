# Devirtualized pseudocode — chain driver_140395b18

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140395b18` |
| seed | `0xf6bc169ea42ea5d0` |
| insns_emulated | `3656` |
| expected_insns | `1191` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d615` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1109 |
| raw mem_writes | 6227 |
| stmts after lifting | 2614 |
| constant-only writes before fold | 1654 |
| constant-only writes after fold  | 1654 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 943 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x600000000400
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d617
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3096)
    t2 = (v3300 - v2889)
    t3 = (v3312 + v3302)
    t4 = (v3327 + v3319)
    t5 = (v3353 + v3302)
    t6 = (v3368 + v3360)
    t7 = (v3386 + v3302)
    t8 = (v3401 + v3393)
    t9 = (v3634 + v3302)
   t10 = (v3649 + v3641)
   t11 = zext<?>(v4736)
   t12 = (v5906 ^ v5902)
   t13 = (v5908 * v5902)
   t14 = (v5919 >> 0x3c)
   t15 = (v5928 >> 0x20)
   t16 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
   t17 = (v5946 ^ v5944)
   t18 = (v5948 * v5944)
   t19 = (v5959 >> 0x3c)
   t20 = (v5968 >> 0x20)
   t21 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t22 = (v5937 ^ v5915)
   t23 = (v5984 * v5902)
   t24 = (v5977 ^ v5955)
   t25 = (v5995 * v5944)
   t26 = (v6002 ^ v5991)
   t27 = (v6013 ^ v6006)
   t28 = (v6024 ^ v6022)
   t29 = (v6026 * v6022)
   t30 = (v6037 >> 0x3c)
   t31 = (v6046 >> 0x20)
   t32 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
   t33 = (v6055 ^ v6033)
   t34 = (v6062 * v6022)
   t35 = (v6069 ^ v5991)
   t36 = (v6080 ^ v6073)
   t37 = (v6091 ^ v6089)
   t38 = (v6093 * v6089)
   t39 = (v6104 >> 0x3c)
   t40 = (v6113 >> 0x20)
   t41 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
   t42 = (v6082 | v6015)
   t43 = (v6122 ^ v6100)
   t44 = (v6136 * v6089)
   t45 = (v6143 ^ v5991)
   t46 = (v6154 ^ v6147)
   t47 = (v6156 | v6129)
   t48 = concat(0x0, ((v6210 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v6216)
   t50 = (v6239 ^ v6237)
   t51 = (v6241 * v6237)
   t52 = (v6252 >> 0x3c)
   t53 = (v6261 >> 0x20)
   t54 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
   t55 = (v6270 ^ v6248)
   t56 = (v6277 * v6237)
   t57 = (v6284 ^ v5991)
   t58 = (v6288 - v6295)
   t59 = (v6311 + v6303)
   t60 = (v6313 * v6224)
   t61 = (v6327 ^ v6325)
   t62 = (v6329 * v6325)
   t63 = (v6340 >> 0x3c)
   t64 = (v6349 >> 0x20)
   t65 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
   t66 = (v6321 + v6295)
   t67 = (v6358 ^ v6336)
   t68 = (v6373 * v6325)
   t69 = (v6386 ^ v6384)
   t70 = (v6388 * v6384)
   t71 = (v6399 >> 0x3c)
   t72 = (v6408 >> 0x20)
   t73 = (v6410 >> (zext<64>(extract<7:0>(v6401)) & 0x3f))
   t74 = (v6417 ^ v6395)
   t75 = (v6424 * v6384)
   t76 = (v6380 ^ v6431)
   t77 = (v6442 ^ v6435)
   t78 = (v6453 ^ v6451)
   t79 = (v6455 * v6451)
   t80 = (v6466 >> 0x3c)
   t81 = (v6475 >> 0x20)
   t82 = (v6477 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
   t83 = (v6484 ^ v6462)
   t84 = (v6491 * v6451)
   t85 = (v6498 ^ v6431)
   t86 = (v6511 ^ v6509)
   t87 = (v6513 * v6509)
   t88 = (v6524 >> 0x3c)
   t89 = (v6533 >> 0x20)
   t90 = (v6535 >> (zext<64>(extract<7:0>(v6526)) & 0x3f))
   t91 = (v6549 ^ v6502)
   t92 = (v6551 | v6444)
   t93 = (v6542 ^ v6520)
   t94 = (v6565 * v6509)
   t95 = (v6572 ^ v6431)
   t96 = (v6583 ^ v6576)
   t97 = (v6603 - v6365)
   t98 = (v6585 | v6558)
   t99 = concat(0x0, ((v6642 == 1) ? 0x1 : 0x0))
  t100 = (v6650 ^ v6648)
  t101 = (v6652 * v6648)
  t102 = (v6663 >> 0x3c)
  t103 = (v6672 >> 0x20)
  t104 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t105 = (v6681 ^ v6659)
  t106 = (v6723 * v6648)
  t107 = (v6730 ^ v6431)
  t108 = (v6752 - v6365)
  t109 = (v6810 + v6762)
  t110 = (v7066 - v7058)
  t111 = (v7195 - v6365)
  t112 = (v7229 + v7221)
  t113 = (v7058 + v2792)
  t114 = (v7262 + v7254)
  t115 = (v7299 * v7301)
  t116 = (v7325 | v7327)
  t117 = (v7340 * v7329)
  t118 = (v7309 - v7352)
  t119 = (v7370 - v7348)
  t120 = (v7413 - v7348)
  t121 = (v7621 - v7613)
  t122 = (v7623 + v7631)
  t123 = (v7669 * v7329)
  t124 = (v7681 - v7677)
  t125 = (v7707 + v7677)
  t126 = (v7808 | v6217)
  t127 = (v7831 * v7800)
  t128 = (v7838 + v7699)
  t129 = (v8105 * v7951)
  t130 = (v8125 - v8117)
  t131 = -(v8139)
  t132 = (v8175 - v8167)
  t133 = (v8197 - v8189)
  t134 = (v8232 * v7822)
  t135 = (v8267 * v7822)
  t136 = (v8320 * v8302)
  t137 = (v8444 - v8302)
  t138 = (v8437 - v8302)
  t139 = (v8478 + v8470)
  t140 = (v8480 * v7951)
  t141 = (v8492 + v8488)
  t142 = (v8494 - v8488)
  t143 = (v8617 - v8615)
  t144 = (v8627 + v8619)
  t145 = (v8778 * v6217)
  t146 = (v8768 - v8786)
  t147 = (v8798 + v8790)
  t148 = (v8820 + v8812)
  t149 = (v8842 + v8834)
  t150 = (v8864 + v8856)
  t151 = (v8886 + v8786)
  t152 = (v8934 + v8926)
  t153 = (v8936 + v7278)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2054)
  t169 = extract<55:48>(v2054)
  t170 = extract<47:40>(v2054)
  t171 = extract<39:32>(v2054)
  t172 = extract<31:24>(v2054)
  t173 = extract<23:16>(v2054)
  t174 = extract<15:8>(v2054)
  t175 = extract<63:56>(v2058)
  t176 = extract<55:48>(v2058)
  t177 = extract<47:40>(v2058)
  t178 = extract<39:32>(v2058)
  t179 = extract<31:24>(v2058)
  t180 = extract<23:16>(v2058)
  t181 = extract<15:8>(v2058)
  t182 = extract<63:56>(v2056)
  t183 = extract<55:48>(v2056)
  t184 = extract<47:40>(v2056)
  t185 = extract<39:32>(v2056)
  t186 = extract<31:24>(v2056)
  t187 = extract<23:16>(v2056)
  t188 = extract<15:8>(v2056)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2053)
  t197 = extract<55:48>(v2053)
  t198 = extract<47:40>(v2053)
  t199 = extract<39:32>(v2053)
  t200 = extract<31:24>(v2053)
  t201 = extract<23:16>(v2053)
  t202 = extract<15:8>(v2053)
  t203 = extract<63:56>(v2055)
  t204 = extract<55:48>(v2055)
  t205 = extract<47:40>(v2055)
  t206 = extract<39:32>(v2055)
  t207 = extract<31:24>(v2055)
  t208 = extract<23:16>(v2055)
  t209 = extract<15:8>(v2055)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2403)
  t218 = extract<55:48>(v2403)
  t219 = extract<47:40>(v2403)
  t220 = extract<39:32>(v2403)
  t221 = extract<31:24>(v2403)
  t222 = extract<23:16>(v2403)
  t223 = extract<15:8>(v2403)
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2049)
  t232 = extract<55:48>(v2049)
  t233 = extract<47:40>(v2049)
  t234 = extract<39:32>(v2049)
  t235 = extract<31:24>(v2049)
  t236 = extract<23:16>(v2049)
  t237 = extract<15:8>(v2049)
  t238 = extract<63:56>(v2921)
  t239 = extract<55:48>(v2921)
  t240 = extract<47:40>(v2921)
  t241 = extract<39:32>(v2921)
  t242 = extract<31:24>(v2921)
  t243 = extract<23:16>(v2921)
  t244 = extract<15:8>(v2921)
  t245 = extract<63:56>(v2991)
  t246 = extract<55:48>(v2991)
  t247 = extract<47:40>(v2991)
  t248 = extract<39:32>(v2991)
  t249 = extract<31:24>(v2991)
  t250 = extract<23:16>(v2991)
  t251 = extract<15:8>(v2991)
  t252 = extract<63:56>(v3043)
  t253 = extract<55:48>(v3043)
  t254 = extract<47:40>(v3043)
  t255 = extract<39:32>(v3043)
  t256 = extract<31:24>(v3043)
  t257 = extract<23:16>(v3043)
  t258 = extract<15:8>(v3043)
  t259 = extract<63:56>(v3069)
  t260 = extract<55:48>(v3069)
  t261 = extract<47:40>(v3069)
  t262 = extract<39:32>(v3069)
  t263 = extract<31:24>(v3069)
  t264 = extract<23:16>(v3069)
  t265 = extract<15:8>(v3069)
  t266 = extract<15:0>(v2053)
  t267 = zext<?>(v3095)
  t268 = extract<63:56>(v3104)
  t269 = extract<55:48>(v3104)
  t270 = extract<47:40>(v3104)
  t271 = extract<39:32>(v3104)
  t272 = extract<31:24>(v3104)
  t273 = extract<23:16>(v3104)
  t274 = extract<15:8>(v3104)
  t275 = extract<63:56>(v3117)
  t276 = extract<55:48>(v3117)
  t277 = extract<47:40>(v3117)
  t278 = extract<39:32>(v3117)
  t279 = extract<31:24>(v3117)
  t280 = extract<23:16>(v3117)
  t281 = extract<15:8>(v3117)
  t282 = extract<63:56>(v3130)
  t283 = extract<55:48>(v3130)
  t284 = extract<47:40>(v3130)
  t285 = extract<39:32>(v3130)
  t286 = extract<31:24>(v3130)
  t287 = extract<23:16>(v3130)
  t288 = extract<15:8>(v3130)
  t289 = extract<63:56>(v3143)
  t290 = extract<55:48>(v3143)
  t291 = extract<47:40>(v3143)
  t292 = extract<39:32>(v3143)
  t293 = extract<31:24>(v3143)
  t294 = extract<23:16>(v3143)
  t295 = extract<15:8>(v3143)
  t296 = extract<63:56>(v3182)
  t297 = extract<55:48>(v3182)
  t298 = extract<47:40>(v3182)
  t299 = extract<39:32>(v3182)
  t300 = extract<31:24>(v3182)
  t301 = extract<23:16>(v3182)
  t302 = extract<15:8>(v3182)
  t303 = extract<15:0>(v3143)
  t304 = (extract<31:0>(v6214) & 0x1)
  t305 = extract<63:56>(v6217)
  t306 = extract<55:48>(v6217)
  t307 = extract<47:40>(v6217)
  t308 = extract<39:32>(v6217)
  t309 = extract<31:24>(v6216)
  t310 = extract<23:16>(v6216)
  t311 = extract<15:8>(v6216)
  t312 = extract<63:56>(v6734)
  t313 = extract<55:48>(v6734)
  t314 = extract<47:40>(v6734)
  t315 = extract<39:32>(v6734)
  t316 = extract<31:24>(v6734)
  t317 = extract<23:16>(v6734)
  t318 = extract<15:8>(v6734)
  t319 = extract<63:56>(v7278)
  t320 = extract<55:48>(v7278)
  t321 = extract<47:40>(v7278)
  t322 = extract<39:32>(v7278)
  t323 = extract<31:24>(v7278)
  t324 = extract<23:16>(v7278)
  t325 = extract<15:8>(v7278)
  t326 = extract<63:56>(v7286)
  t327 = extract<55:48>(v7286)
  t328 = extract<47:40>(v7286)
  t329 = extract<39:32>(v7286)
  t330 = extract<31:24>(v7286)
  t331 = extract<23:16>(v7286)
  t332 = extract<15:8>(v7286)
  t333 = extract<63:56>(v7467)
  t334 = extract<55:48>(v7467)
  t335 = extract<47:40>(v7467)
  t336 = extract<39:32>(v7467)
  t337 = extract<31:24>(v7467)
  t338 = extract<23:16>(v7467)
  t339 = extract<15:8>(v7467)
  t340 = extract<63:56>(v7769)
  t341 = extract<55:48>(v7769)
  t342 = extract<47:40>(v7769)
  t343 = extract<39:32>(v7769)
  t344 = extract<31:24>(v7769)
  t345 = extract<23:16>(v7769)
  t346 = extract<15:8>(v7769)
  t347 = extract<63:56>(v7842)
  t348 = extract<55:48>(v7842)
  t349 = extract<47:40>(v7842)
  t350 = extract<39:32>(v7842)
  t351 = extract<31:24>(v7842)
  t352 = extract<23:16>(v7842)
  t353 = extract<15:8>(v7842)
  t354 = extract<63:56>(v8211)
  t355 = extract<55:48>(v8211)
  t356 = extract<47:40>(v8211)
  t357 = extract<39:32>(v8211)
  t358 = extract<31:24>(v8211)
  t359 = extract<23:16>(v8211)
  t360 = extract<15:8>(v8211)
  t361 = extract<63:56>(v8244)
  t362 = extract<55:48>(v8244)
  t363 = extract<47:40>(v8244)
  t364 = extract<39:32>(v8244)
  t365 = extract<31:24>(v8244)
  t366 = extract<23:16>(v8244)
  t367 = extract<15:8>(v8244)
  t368 = extract<63:56>(v8279)
  t369 = extract<55:48>(v8279)
  t370 = extract<47:40>(v8279)
  t371 = extract<39:32>(v8279)
  t372 = extract<31:24>(v8279)
  t373 = extract<23:16>(v8279)
  t374 = extract<15:8>(v8279)
  t375 = extract<63:56>(v8346)
  t376 = extract<55:48>(v8346)
  t377 = extract<47:40>(v8346)
  t378 = extract<39:32>(v8346)
  t379 = extract<31:24>(v8346)
  t380 = extract<23:16>(v8346)
  t381 = extract<15:8>(v8346)
  t382 = extract<63:56>(v8522)
  t383 = extract<55:48>(v8522)
  t384 = extract<47:40>(v8522)
  t385 = extract<39:32>(v8522)
  t386 = extract<31:24>(v8522)
  t387 = extract<23:16>(v8522)
  t388 = extract<15:8>(v8522)
  t389 = extract<7:0>(v9010)
  t390 = (0x2 * extract<7:0>(v9010))
  t391 = (0x3 * extract<7:0>(v9010))
  t392 = (0x4 * extract<7:0>(v9010))
  t393 = (0x5 * extract<7:0>(v9010))
  t394 = (0x6 * extract<7:0>(v9010))
  t395 = (0x7 * extract<7:0>(v9010))
  t396 = (0x8 * extract<7:0>(v9010))
  t397 = (0x9 * extract<7:0>(v9010))
  t398 = (0xa * extract<7:0>(v9010))
  t399 = (0xb * extract<7:0>(v9010))
  t400 = (0xc * extract<7:0>(v9010))
  t401 = (0xd * extract<7:0>(v9010))
  t402 = (0xe * extract<7:0>(v9010))
  t403 = (0xf * extract<7:0>(v9010))
  t404 = (0x10 * extract<7:0>(v9010))
  t405 = (0x11 * extract<7:0>(v9010))
  t406 = (0x12 * extract<7:0>(v9010))
  t407 = (0x13 * extract<7:0>(v9010))
  t408 = (0x14 * extract<7:0>(v9010))
  t409 = (0x15 * extract<7:0>(v9010))
  t410 = (0x16 * extract<7:0>(v9010))
  t411 = (0x17 * extract<7:0>(v9010))
  t412 = (0x18 * extract<7:0>(v9010))
  t413 = (0x19 * extract<7:0>(v9010))
  t414 = (0x1a * extract<7:0>(v9010))
  t415 = (0x1b * extract<7:0>(v9010))
  t416 = (0x1c * extract<7:0>(v9010))
  t417 = (0x1d * extract<7:0>(v9010))
  t418 = (0x1e * extract<7:0>(v9010))
  t419 = (0x1f * extract<7:0>(v9010))
  t420 = (0x20 * extract<7:0>(v9010))
  t421 = (0x21 * extract<7:0>(v9010))
  t422 = (0x22 * extract<7:0>(v9010))
  t423 = (0x23 * extract<7:0>(v9010))
  t424 = (0x24 * extract<7:0>(v9010))
  t425 = (0x25 * extract<7:0>(v9010))
  t426 = (0x26 * extract<7:0>(v9010))
  t427 = (0x27 * extract<7:0>(v9010))
  t428 = (0x28 * extract<7:0>(v9010))
  t429 = (0x29 * extract<7:0>(v9010))
  t430 = (0x2a * extract<7:0>(v9010))
  t431 = (0x2b * extract<7:0>(v9010))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142316cae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a1747f: mov rbp, rsp
    rbp = v2770;

    // 0x141a17489: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a17494: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141a1749c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a174ef: mov r9, rdx
    r9 = v2876;

    // 0x141a17506: mov rcx, rax
    rcx = v2889;

    // 0x141a1750c: mov rsi, rcx
    rsi = v2893;

    // 0x141a1751f: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141a17528: imul rdi, r9
    rdi = v2913;

    // 0x141a1754e: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141a1757b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141a17587: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141a17596: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141a175a5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141a175b4: movzx esi, word ptr [r12 + 0xf8]
    rsi = t1;

    // 0x141a175c1: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141a175d0: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141a175df: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141a175ee: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141a1761b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141a1766a: mov rsi, rcx
    rsi = v2893;

    // 0x141a1767d: imul rdi, r9
    rdi = v3257;

    // 0x141a1769c: mov rdx, r8
    rdx = v3104;

    // 0x141a1769f: sub rdx, rax
    rdx = t2;

    // 0x141a176af: add rsi, rdx
    rsi = t3;

    // 0x141a176bc: add rdi, rsi
    rdi = t4;

    // 0x141a176bf: mov rsi, r13
    rsi = v2857;

    // 0x141a176e0: add rdi, rdx
    rdi = t5;

    // 0x141a176ed: add r8, rdi
    r8 = t6;

    // 0x141a17707: add rdi, rdx
    rdi = t7;

    // 0x141a17714: add r8, rdi
    r8 = t8;

    // 0x141a17721: mov rdi, r15
    rdi = v2805;

    // 0x141a177d3: add rsi, rdx
    rsi = t9;

    // 0x141a177e0: add rdx, rsi
    rdx = t10;

    // 0x141a177e3: mov r8, rdx
    r8 = v3651;

    // 0x141a17865: mov rbx, rax
    rbx = v3812;

    // 0x141a178a7: sub rcx, rax
    rcx = v3882;

    // 0x141a178c1: add rsi, rax
    rsi = v3908;

    // 0x141a178c8: add rsi, rdx
    rsi = v3927;

    // 0x141a178f3: mov r9, rcx
    r9 = v3960;

    // 0x141a17934: imul rsi, qword ptr [rbp - 8]
    rsi = v4043;

    // 0x141a17971: sub rax, rcx
    rax = v4114;

    // 0x141a17984: add rsi, rcx
    rsi = v4140;

    // 0x141a1798b: add rsi, rdx
    rsi = v4148;

    // 0x141a17997: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3082;

    // 0x141a1799e: mov rcx, rsi
    rcx = v4181;

    // 0x141a179a4: mov rdx, rsi
    rdx = v4181;

    // 0x141a179a7: mov r14, rsi
    r14 = v4181;

    // 0x141a179b8: mov r8, rsi
    r8 = v4210;

    // 0x141a179d1: mov rax, rdi
    rax = v4238;

    // 0x141a179d8: add rax, r15
    rax = v4223;

    // 0x141a179db: mov r15, rax
    r15 = v4251;

    // 0x141a179de: add rax, r8
    rax = v4216;

    // 0x141a17a05: add r10, rcx
    r10 = v4301;

    // 0x141a17a5e: mov rcx, rax
    rcx = v4261;

    // 0x141a17af3: mov rcx, r14
    rcx = v4194;

    // 0x141a17b10: mov r10, r8
    r10 = v4379;

    // 0x141a17b19: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4361;

    // 0x141a17b27: movzx r15d, word ptr [rbp - 0x30]
    r15 = t11;

    // 0x141a17b33: mov r14, qword ptr [rbp - 0x68]
    r14 = v3688;

    // 0x141a17b5f: mov r12, r8
    r12 = v4811;

    // 0x141a17b9d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3703;

    // 0x141a17ba9: mov r9, qword ptr [rbp - 0x58]
    r9 = v4280;

    // 0x141a17c40: btr r13, 0x3f
    r13 = v4990;

    // 0x141a17c4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3082;

    // 0x141a17c53: mov rcx, r8
    rcx = v5168;

    // 0x141a17c64: mov rax, rcx
    rax = v5172;

    // 0x141a17c6a: mov rsi, rax
    rsi = v5183;

    // 0x141a17c70: mov r14, qword ptr [rbp - 0x60]
    r14 = v4341;

    // 0x141a17c95: mov r11, r8
    r11 = v5168;

    // 0x141a17ca9: mov rbx, qword ptr [rbp - 8]
    rbx = v2878;

    // 0x141a17cad: imul r8, rbx
    r8 = v5230;

    // 0x141a17cb1: add rax, rsi
    rax = v5188;

    // 0x141a17cc0: mov rdi, rax
    rdi = v5238;

    // 0x141a17cc6: add rdi, rdi
    rdi = v5258;

    // 0x141a17cc9: lea rsi, [rax + r9]
    rsi = v5254;

    // 0x141a17ccd: mov r10, rsi
    r10 = v5273;

    // 0x141a17cd0: sub rsi, rdi
    rsi = v5273;

    // 0x141a17cd6: mov rdi, rax
    rdi = v5238;

    // 0x141a17d21: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2838;

    // 0x141a17d2c: mov rax, qword ptr [rbp - 0x38]
    rax = v3783;

    // 0x141a17d36: sub rax, rcx
    rax = v5451;

    // 0x141a17d39: mov rdx, rax
    rdx = v5459;

    // 0x141a17d4c: add r8, rcx
    r8 = v5479;

    // 0x141a17d61: add rcx, rax
    rcx = v5497;

    // 0x141a17d72: mov rsi, r11
    rsi = v5221;

    // 0x141a17d75: xor rsi, rax
    rsi = v5528;

    // 0x141a17d7c: mov rcx, rsi
    rcx = v5539;

    // 0x141a17d83: mov rdx, rsi
    rdx = v5539;

    // 0x141a17d97: mov r9, r11
    r9 = v5221;

    // 0x141a17d9a: mov r12, r11
    r12 = v5221;

    // 0x141a17d9d: xor r9, r8
    r9 = v5568;

    // 0x141a17da4: mov rcx, r9
    rcx = v5581;

    // 0x141a17dab: mov rdi, r9
    rdi = v5581;

    // 0x141a17dcd: mov r8, r11
    r8 = v5221;

    // 0x141a17dd0: xor r8, rsi
    r8 = v5632;

    // 0x141a17dd7: mov rcx, r8
    rcx = v5643;

    // 0x141a17dde: mov rax, r8
    rax = v5643;

    // 0x141a17dfc: mov r8, r11
    r8 = v5221;

    // 0x141a17dff: xor r8, rsi
    r8 = v5690;

    // 0x141a17e06: mov rcx, r8
    rcx = v5701;

    // 0x141a17e0d: mov r9, r8
    r9 = v5701;

    // 0x141a17e62: mov r9, r11
    r9 = v5221;

    // 0x141a17e65: xor r9, r8
    r9 = v5810;

    // 0x141a17e6c: mov rcx, r9
    rcx = v5821;

    // 0x141a17e73: mov r10, r9
    r10 = v5821;

    // 0x141a17e9e: mov rdi, rcx
    rdi = v5882;

    // 0x141a17eaf: mov r14, qword ptr [rbp - 0x18]
    r14 = v3043;

    // 0x141a17eb3: mov r8, r14
    r8 = v5904;

    // 0x141a17eb6: xor r8, rsi
    r8 = t12;

    // 0x141a17eb9: imul r8, rsi
    r8 = t13;

    // 0x141a17ebd: mov rcx, r8
    rcx = v5915;

    // 0x141a17ec0: shr rcx, 0x3c
    rcx = t14;

    // 0x141a17ec4: mov rdx, r8
    rdx = v5915;

    // 0x141a17ec7: shr rdx, 0x20
    rdx = t15;

    // 0x141a17ecb: shr rdx, cl
    rdx = t16;

    // 0x141a17ed8: mov r10, r14
    r10 = v5904;

    // 0x141a17edb: xor r10, r9
    r10 = t17;

    // 0x141a17ede: imul r10, r9
    r10 = t18;

    // 0x141a17ee2: mov rcx, r10
    rcx = v5955;

    // 0x141a17ee5: shr rcx, 0x3c
    rcx = t19;

    // 0x141a17ee9: mov r11, r10
    r11 = v5955;

    // 0x141a17eec: shr r11, 0x20
    r11 = t20;

    // 0x141a17ef0: shr r11, cl
    r11 = t21;

    // 0x141a17ef3: xor rdx, r8
    rdx = t22;

    // 0x141a17ef6: imul rdx, rsi
    rdx = t23;

    // 0x141a17efa: xor r11, r10
    r11 = t24;

    // 0x141a17efd: imul r11, r9
    r11 = t25;

    // 0x141a17f01: xor r11, rdx
    r11 = t26;

    // 0x141a17f0e: xor rsi, r11
    rsi = t27;

    // 0x141a17f1b: mov r9, r14
    r9 = v5904;

    // 0x141a17f1e: xor r9, r8
    r9 = t28;

    // 0x141a17f21: imul r9, r8
    r9 = t29;

    // 0x141a17f25: mov rcx, r9
    rcx = v6033;

    // 0x141a17f28: shr rcx, 0x3c
    rcx = t30;

    // 0x141a17f2c: mov r10, r9
    r10 = v6033;

    // 0x141a17f2f: shr r10, 0x20
    r10 = t31;

    // 0x141a17f33: shr r10, cl
    r10 = t32;

    // 0x141a17f36: xor r10, r9
    r10 = t33;

    // 0x141a17f39: imul r10, r8
    r10 = t34;

    // 0x141a17f3d: xor r10, rdx
    r10 = t35;

    // 0x141a17f4a: xor r9, r10
    r9 = t36;

    // 0x141a17f57: mov r10, r14
    r10 = v5904;

    // 0x141a17f5a: xor r10, r8
    r10 = t37;

    // 0x141a17f5d: imul r10, r8
    r10 = t38;

    // 0x141a17f61: mov rcx, r10
    rcx = v6100;

    // 0x141a17f64: shr rcx, 0x3c
    rcx = t39;

    // 0x141a17f68: mov r11, r10
    r11 = v6100;

    // 0x141a17f6b: shr r11, 0x20
    r11 = t40;

    // 0x141a17f6f: shr r11, cl
    r11 = t41;

    // 0x141a17f72: or r9, rsi
    r9 = t42;

    // 0x141a17f75: xor r11, r10
    r11 = t43;

    // 0x141a17f78: imul r11, r8
    r11 = t44;

    // 0x141a17f7c: xor r11, rdx
    r11 = t45;

    // 0x141a17f89: xor rcx, r11
    rcx = t46;

    // 0x141a17f90: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x141a17f97: mov rsi, rbx
    rsi = v5232;

    // 0x141a17fab: sub r8, rax
    r8 = v6191;

    // 0x141a17fae: imul r8, r10
    r8 = v6193;

    // 0x141a17fb2: or rcx, r9
    rcx = t47;

    // 0x141a17fba: sete cl
    rcx = t48;

    // 0x141a17fbd: and ecx, esi
    rcx = t49;

    // 0x141a17fbf: mov r11, rcx
    r11 = v6217;

    // 0x141a17fd0: mov r9, r14
    r9 = v5904;

    // 0x141a17fd3: xor r9, rsi
    r9 = t50;

    // 0x141a17fd6: imul r9, rsi
    r9 = t51;

    // 0x141a17fda: mov rcx, r9
    rcx = v6248;

    // 0x141a17fdd: shr rcx, 0x3c
    rcx = t52;

    // 0x141a17fe1: mov r10, r9
    r10 = v6248;

    // 0x141a17fe4: shr r10, 0x20
    r10 = t53;

    // 0x141a17fe8: shr r10, cl
    r10 = t54;

    // 0x141a17feb: xor r10, r9
    r10 = t55;

    // 0x141a17fee: imul r10, rsi
    r10 = t56;

    // 0x141a17ff2: xor r10, rdx
    r10 = t57;

    // 0x141a17ff5: add r8, rax
    r8 = v6201;

    // 0x141a17ff8: sub r10, r8
    r10 = t58;

    // 0x141a18005: add rsi, r10
    rsi = t59;

    // 0x141a18008: imul rsi, r11
    rsi = t60;

    // 0x141a18016: mov rdx, r14
    rdx = v5904;

    // 0x141a18019: xor rdx, rax
    rdx = t61;

    // 0x141a1801c: imul rdx, rax
    rdx = t62;

    // 0x141a18020: mov rcx, rdx
    rcx = v6336;

    // 0x141a18023: shr rcx, 0x3c
    rcx = t63;

    // 0x141a18027: mov r9, rdx
    r9 = v6336;

    // 0x141a1802a: shr r9, 0x20
    r9 = t64;

    // 0x141a1802e: shr r9, cl
    r9 = t65;

    // 0x141a18031: add rsi, r8
    rsi = t66;

    // 0x141a18034: xor r9, rdx
    r9 = t67;

    // 0x141a18037: imul r9, rax
    r9 = t68;

    // 0x141a18045: mov r8, r14
    r8 = v5904;

    // 0x141a18048: xor r8, rdx
    r8 = t69;

    // 0x141a1804b: imul r8, rdx
    r8 = t70;

    // 0x141a1804f: mov rcx, r8
    rcx = v6395;

    // 0x141a18052: shr rcx, 0x3c
    rcx = t71;

    // 0x141a18056: mov rax, r8
    rax = v6395;

    // 0x141a18059: shr rax, 0x20
    rax = t72;

    // 0x141a1805d: shr rax, cl
    rax = t73;

    // 0x141a18060: xor rax, r8
    rax = t74;

    // 0x141a18063: imul rax, rdx
    rax = t75;

    // 0x141a18067: xor r9, rax
    r9 = t76;

    // 0x141a18074: xor rdx, r9
    rdx = t77;

    // 0x141a18081: mov r10, r14
    r10 = v5904;

    // 0x141a18084: xor r10, r9
    r10 = t78;

    // 0x141a18087: imul r10, r9
    r10 = t79;

    // 0x141a1808b: mov rcx, r10
    rcx = v6462;

    // 0x141a1808e: shr rcx, 0x3c
    rcx = t80;

    // 0x141a18092: mov r8, r10
    r8 = v6462;

    // 0x141a18095: shr r8, 0x20
    r8 = t81;

    // 0x141a18099: shr r8, cl
    r8 = t82;

    // 0x141a1809c: xor r8, r10
    r8 = t83;

    // 0x141a1809f: imul r8, r9
    r8 = t84;

    // 0x141a180a3: xor r8, rax
    r8 = t85;

    // 0x141a180b0: mov r10, r14
    r10 = v5904;

    // 0x141a180b3: xor r10, r9
    r10 = t86;

    // 0x141a180b6: imul r10, r9
    r10 = t87;

    // 0x141a180ba: mov rcx, r10
    rcx = v6520;

    // 0x141a180bd: shr rcx, 0x3c
    rcx = t88;

    // 0x141a180c1: mov r11, r10
    r11 = v6520;

    // 0x141a180c4: shr r11, 0x20
    r11 = t89;

    // 0x141a180c8: shr r11, cl
    r11 = t90;

    // 0x141a180d5: xor rcx, r8
    rcx = t91;

    // 0x141a180d8: or rcx, rdx
    rcx = t92;

    // 0x141a180db: xor r11, r10
    r11 = t93;

    // 0x141a180de: imul r11, r9
    r11 = t94;

    // 0x141a180e2: xor r11, rax
    r11 = t95;

    // 0x141a180ef: xor rdx, r11
    rdx = t96;

    // 0x141a180f5: mov rdi, r13
    rdi = v5435;

    // 0x141a18105: sub r13, rsi
    r13 = t97;

    // 0x141a18117: or rdx, rcx
    rdx = t98;

    // 0x141a1811a: sete r8b
    r8 = t99;

    // 0x141a1811e: mov r10, r8
    r10 = v6644;

    // 0x141a1812b: mov r8, r14
    r8 = v5904;

    // 0x141a1812e: xor r8, rdx
    r8 = t100;

    // 0x141a18131: imul r8, rdx
    r8 = t101;

    // 0x141a18135: mov rcx, r8
    rcx = v6659;

    // 0x141a18138: shr rcx, 0x3c
    rcx = t102;

    // 0x141a1813c: mov rbx, r8
    rbx = v6659;

    // 0x141a1813f: shr rbx, 0x20
    rbx = t103;

    // 0x141a18143: shr rbx, cl
    rbx = t104;

    // 0x141a18150: mov r9, qword ptr [rbp - 0x20]
    r9 = v3939;

    // 0x141a18154: mov r11, qword ptr [rbp - 0x50]
    r11 = v4320;

    // 0x141a18163: xor rbx, r8
    rbx = t105;

    // 0x141a18166: imul rbx, rdx
    rbx = t106;

    // 0x141a1816a: xor rbx, rax
    rbx = t107;

    // 0x141a18171: mov rax, rbx
    rax = v6734;

    // 0x141a18174: sub rax, rsi
    rax = t108;

    // 0x141a18177: sub rax, r13
    rax = v6754;

    // 0x141a18184: mov r8, r12
    r8 = v5572;

    // 0x141a18187: xor r8, rdx
    r8 = v6770;

    // 0x141a1818e: mov rcx, r8
    rcx = v6781;

    // 0x141a18195: mov r14, r8
    r14 = v6781;

    // 0x141a181a9: add rbx, rax
    rbx = t109;

    // 0x141a181bd: mov r8, r12
    r8 = v5572;

    // 0x141a181c0: xor r8, rdx
    r8 = v6831;

    // 0x141a181c7: mov rcx, r8
    rcx = v6842;

    // 0x141a181ce: mov rax, r8
    rax = v6842;

    // 0x141a181ec: mov r8, r12
    r8 = v5572;

    // 0x141a181ef: xor r8, rdx
    r8 = v6889;

    // 0x141a181f6: mov rcx, r8
    rcx = v6900;

    // 0x141a181fd: mov r11, r8
    r11 = v6900;

    // 0x141a18238: mov r8, r12
    r8 = v5572;

    // 0x141a1823b: mov rdi, r12
    rdi = v5572;

    // 0x141a1823e: xor r8, rdx
    r8 = v6972;

    // 0x141a18245: mov rcx, r8
    rcx = v6985;

    // 0x141a1824c: mov r11, r8
    r11 = v6985;

    // 0x141a18271: mov r9, qword ptr [rbp - 0x40]
    r9 = v2857;

    // 0x141a1827f: add r15, rsi
    r15 = v6365;

    // 0x141a1828c: sub r12, r15
    r12 = t110;

    // 0x141a182ae: mov rdx, rdi
    rdx = v6976;

    // 0x141a182b1: xor rdx, rax
    rdx = v7109;

    // 0x141a182b8: mov rcx, rdx
    rcx = v7120;

    // 0x141a182bf: mov r10, rdx
    r10 = v7120;

    // 0x141a182c6: shr r10, cl
    r10 = v7135;

    // 0x141a182d3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4160;

    // 0x141a182d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v5509;

    // 0x141a182ed: mov rax, r10
    rax = v7177;

    // 0x141a182f0: sub rax, rsi
    rax = t111;

    // 0x141a182f3: sub rax, r13
    rax = v7197;

    // 0x141a182f6: sub rax, rbx
    rax = v7205;

    // 0x141a182f9: sub rax, r12
    rax = v7213;

    // 0x141a18306: add rcx, rax
    rcx = t112;

    // 0x141a1830c: add r15, qword ptr [rbp - 0xd0]
    r15 = t113;

    // 0x141a18313: add r15, r12
    r15 = v7246;

    // 0x141a18320: add rax, r15
    rax = t114;

    // 0x141a18327: mov rdi, r11
    rdi = v7239;

    // 0x141a1832a: add rax, rcx
    rax = v7264;

    // 0x141a1832d: mov r15, rax
    r15 = v7278;

    // 0x141a1833e: mov rax, qword ptr [rbp - 0x78]
    rax = v2921;

    // 0x141a18342: imul rsi, rax
    rsi = t115;

    // 0x141a18346: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3223;

    // 0x141a1834d: sub rax, r9
    rax = v7301;

    // 0x141a18350: mov rdx, rax
    rdx = v7309;

    // 0x141a18353: mov r8, qword ptr [rbp - 0x38]
    r8 = v5882;

    // 0x141a1835b: mov r11, qword ptr [rbp - 8]
    r11 = v6217;

    // 0x141a1835f: mov r12, qword ptr [rbp - 0x30]
    r12 = v6173;

    // 0x141a18363: or r11, r12
    r11 = t116;

    // 0x141a1836a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3004;

    // 0x141a18371: sub r14, rbx
    r14 = v7338;

    // 0x141a18374: imul r14, r11
    r14 = t117;

    // 0x141a18378: add rdx, r14
    rdx = v7348;

    // 0x141a1837b: sub rax, rdx
    rax = t118;

    // 0x141a1837e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3104;

    // 0x141a18385: sub rcx, rbx
    rcx = v7368;

    // 0x141a18388: sub rcx, r14
    rcx = t119;

    // 0x141a18390: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6705;

    // 0x141a18394: mov r9, qword ptr [rbp - 0x18]
    r9 = v7076;

    // 0x141a18398: or rdx, r9
    rdx = v7392;

    // 0x141a1839b: sub rax, rcx
    rax = v7360;

    // 0x141a183a2: sub rsi, rbx
    rsi = v7303;

    // 0x141a183a5: lea rdx, [rbx + r14]
    rdx = v7348;

    // 0x141a183a9: sub rsi, r14
    rsi = t120;

    // 0x141a183ac: add rdx, rcx
    rdx = v7421;

    // 0x141a183af: sub rsi, rcx
    rsi = v7423;

    // 0x141a183b2: add rdx, rax
    rdx = v7431;

    // 0x141a183b5: sub rsi, rax
    rsi = v7439;

    // 0x141a183bc: add rsi, rdx
    rsi = v7447;

    // 0x141a183c4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x141a183d3: mov r14, qword ptr [rbp - 0x108]
    r14 = v2978;

    // 0x141a183da: sub rax, r14
    rax = v7490;

    // 0x141a183e2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2965;

    // 0x141a183e9: sbb rdx, rcx
    rdx = v7502;

    // 0x141a183f0: mov rsi, rdi
    rsi = v7276;

    // 0x141a183f3: mov r15, rdi
    r15 = v7276;

    // 0x141a183fa: or rsi, r9
    rsi = v7392;

    // 0x141a18409: add rax, r14
    rax = v7492;

    // 0x141a1842c: mov rax, qword ptr [rbp - 0x80]
    rax = v2991;

    // 0x141a18430: sub rax, r14
    rax = t121;

    // 0x141a1843d: add rax, rcx
    rax = t122;

    // 0x141a18440: mov r13, r8
    r13 = v7319;

    // 0x141a18443: mov rbx, r8
    rbx = v7319;

    // 0x141a1844a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3960;

    // 0x141a18454: sub rcx, r13
    rcx = v7651;

    // 0x141a18464: imul rdx, r11
    rdx = t123;

    // 0x141a18468: sub rax, r13
    rax = v7633;

    // 0x141a1846b: sub rax, rdx
    rax = t124;

    // 0x141a1847b: add r13, rsi
    r13 = v7699;

    // 0x141a1847e: add r13, rdx
    r13 = t125;

    // 0x141a18481: mov r8, qword ptr [rbp - 0x28]
    r8 = v6613;

    // 0x141a18485: mov rdi, r8
    rdi = v7723;

    // 0x141a18488: or rdi, r9
    rdi = v7392;

    // 0x141a1848b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6705;

    // 0x141a1848f: mov rcx, r9
    rcx = v7734;

    // 0x141a18492: or rcx, r15
    rcx = v7527;

    // 0x141a18495: mov rdx, rcx
    rdx = v7738;

    // 0x141a18498: or rdx, rdi
    rdx = v7727;

    // 0x141a184a3: add r13, rax
    r13 = v7715;

    // 0x141a184aa: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3004;

    // 0x141a184c1: or rdi, r12
    rdi = v7327;

    // 0x141a184c4: or rdi, qword ptr [rbp - 8]
    rdi = t126;

    // 0x141a184c8: or rdi, rcx
    rdi = v7815;

    // 0x141a184cb: mov rdx, rdi
    rdx = v7822;

    // 0x141a184ce: or rdx, rbx
    rdx = v7829;

    // 0x141a184d1: imul rdx, r13
    rdx = t127;

    // 0x141a184d5: add rdx, rsi
    rdx = t128;

    // 0x141a184e6: mov r12, qword ptr [rbp - 0x128]
    r12 = v3030;

    // 0x141a184ed: sub rax, r12
    rax = v7863;

    // 0x141a184f5: mov r14, qword ptr [rbp - 0x130]
    r14 = v3017;

    // 0x141a184fc: sbb rdx, r14
    rdx = v7875;

    // 0x141a184ff: mov r15, qword ptr [rbp - 0x78]
    r15 = v7540;

    // 0x141a1850b: add rax, r12
    rax = v7865;

    // 0x141a18519: mov r12, qword ptr [rbp - 0x120]
    r12 = v3287;

    // 0x141a18520: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4301;

    // 0x141a18527: sub rcx, r12
    rcx = v7937;

    // 0x141a1852e: mov rbx, r11
    rbx = v7329;

    // 0x141a18531: add rcx, r12
    rcx = v7935;

    // 0x141a18534: mov rax, r9
    rax = v7734;

    // 0x141a18537: or rax, r8
    rax = v7723;

    // 0x141a1853a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3069;

    // 0x141a18541: sub rdx, rcx
    rdx = v7970;

    // 0x141a18548: mov r13, rdx
    r13 = v7980;

    // 0x141a18555: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2805;

    // 0x141a18560: sub rax, rcx
    rax = v7990;

    // 0x141a18563: sub rax, rdx
    rax = v7994;

    // 0x141a18581: sub rax, rcx
    rax = v8022;

    // 0x141a18588: sub rax, r13
    rax = v8026;

    // 0x141a1858b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7076;

    // 0x141a18593: add r14, rdx
    r14 = v8046;

    // 0x141a18596: sub rax, rdx
    rax = v8036;

    // 0x141a185a6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7276;

    // 0x141a185ae: add rdx, r14
    rdx = v8050;

    // 0x141a185b8: mov rax, qword ptr [rbp - 0x88]
    rax = v3082;

    // 0x141a185bf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5150;

    // 0x141a185c3: sub rcx, rax
    rcx = v8103;

    // 0x141a185c6: imul rcx, rbx
    rcx = t129;

    // 0x141a185ca: add rax, rcx
    rax = v8113;

    // 0x141a185cd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5401;

    // 0x141a185d1: sub rdx, rax
    rdx = t130;

    // 0x141a185d8: add rcx, rdx
    rcx = v8113;

    // 0x141a185db: add rdx, rax
    rdx = v8117;

    // 0x141a185de: neg rcx
    rcx = t131;

    // 0x141a185e5: add rdx, rcx
    rdx = v8147;

    // 0x141a185f2: sub rax, rdx
    rax = t132;

    // 0x141a185f9: add rax, rdx
    rax = v8167;

    // 0x141a18606: sub rdx, rax
    rdx = t133;

    // 0x141a1860d: add rdx, rax
    rdx = v8189;

    // 0x141a18617: mov rax, qword ptr [rbp - 0x140]
    rax = v3117;

    // 0x141a1861e: sub rax, r12
    rax = v8230;

    // 0x141a18621: imul rax, rdi
    rax = t134;

    // 0x141a18625: add rax, r12
    rax = v8240;

    // 0x141a1862f: mov rax, qword ptr [rbp - 0x148]
    rax = v3130;

    // 0x141a18636: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3223;

    // 0x141a1863d: sub rax, rdx
    rax = v8263;

    // 0x141a18640: imul rax, rdi
    rax = t135;

    // 0x141a18644: add rax, rdx
    rax = v8275;

    // 0x141a1864e: mov rax, rsi
    rax = v8044;

    // 0x141a18651: mov r13, rsi
    r13 = v8044;

    // 0x141a18654: mov r12, qword ptr [rbp - 0x118]
    r12 = v3143;

    // 0x141a18685: imul rax, r12
    rax = t136;

    // 0x141a18689: add rsi, rax
    rsi = v8322;

    // 0x141a1868c: add rdx, r12
    rdx = v8302;

    // 0x141a18693: add rsi, rdx
    rsi = v8334;

    // 0x141a1869d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3169;

    // 0x141a186a4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3736;

    // 0x141a186ab: sub rsi, rdx
    rsi = v8367;

    // 0x141a186ae: mov rax, qword ptr [rbp - 0x158]
    rax = v3156;

    // 0x141a186b5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3755;

    // 0x141a186bc: sbb r14, rax
    r14 = v8379;

    // 0x141a186c7: add rsi, rdx
    rsi = v8365;

    // 0x141a186e9: mov r14, qword ptr [rbp - 0x160]
    r14 = v3182;

    // 0x141a186f0: sub r14, r12
    r14 = t137;

    // 0x141a186f3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5882;

    // 0x141a186f7: mov rdx, rdi
    rdx = v8454;

    // 0x141a186fe: sub rax, r12
    rax = t138;

    // 0x141a18701: sub rax, rdx
    rax = v8462;

    // 0x141a1870e: add rsi, rax
    rsi = t139;

    // 0x141a18711: imul rsi, rbx
    rsi = t140;

    // 0x141a18715: lea rax, [rdx + r12]
    rax = v8302;

    // 0x141a18719: sub r14, rdx
    r14 = v8446;

    // 0x141a1871c: add rax, rsi
    rax = t141;

    // 0x141a1871f: sub r14, rsi
    r14 = t142;

    // 0x141a18727: add r14, rax
    r14 = v8502;

    // 0x141a18734: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3208;

    // 0x141a1873b: sub rax, rsi
    rax = v8532;

    // 0x141a18743: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3195;

    // 0x141a1874a: sbb rcx, rdx
    rcx = v8544;

    // 0x141a18755: add rax, rsi
    rax = v8534;

    // 0x141a18770: mov r12, r10
    r12 = v7477;

    // 0x141a18773: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5766;

    // 0x141a18777: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6734;

    // 0x141a1877b: sub rdx, rcx
    rdx = t143;

    // 0x141a18788: add rax, rdx
    rax = t144;

    // 0x141a1878f: add rax, rcx
    rax = v8615;

    // 0x141a187a3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7177;

    // 0x141a187aa: sub rdx, rcx
    rdx = v8665;

    // 0x141a187ad: mov rsi, rdx
    rsi = v8673;

    // 0x141a187c4: add rax, rcx
    rax = v8693;

    // 0x141a187d8: add rcx, rdx
    rcx = v8711;

    // 0x141a18808: add rdx, rsi
    rdx = v8754;

    // 0x141a1880b: imul rdx, qword ptr [rbp - 0x30]
    rdx = v8756;

    // 0x141a18820: imul rdi, qword ptr [rbp - 8]
    rdi = t145;

    // 0x141a18825: sub rsi, rdi
    rsi = t146;

    // 0x141a18832: add r10, rsi
    r10 = t147;

    // 0x141a18839: sub rsi, r10
    rsi = v8790;

    // 0x141a18846: add rcx, rsi
    rcx = t148;

    // 0x141a1884d: sub rsi, rcx
    rsi = v8812;

    // 0x141a1885a: add r9, rsi
    r9 = t149;

    // 0x141a18861: sub rsi, r9
    rsi = v8834;

    // 0x141a1886e: add r8, rsi
    r8 = t150;

    // 0x141a18875: add rax, qword ptr [rbp - 0x90]
    rax = v3056;

    // 0x141a1887f: add rax, rdi
    rax = t151;

    // 0x141a18882: add rax, r10
    rax = v8894;

    // 0x141a18885: add rax, rcx
    rax = v8902;

    // 0x141a18888: add rax, r9
    rax = v8910;

    // 0x141a1888b: add rax, r8
    rax = v8918;

    // 0x141a18898: add rcx, rax
    rcx = t152;

    // 0x141a1889b: add rcx, qword ptr [rbp - 0x40]
    rcx = t153;

    // 0x141a188a6: pop rbp
    rbp = v2057;

    // 0x140402098: mov rsp, r12
    rsp = v8613;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7467;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7769;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7842;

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
    r9 = v8082;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8211;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8244;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8279;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8346;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8522;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404020a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t161;
    *(uint8_t*)0x7fff001fee76 = t162;
    *(uint8_t*)0x7fff001fee75 = t163;
    *(uint8_t*)0x7fff001fee74 = t164;
    *(uint8_t*)0x7fff001fee73 = t165;
    *(uint8_t*)0x7fff001fee72 = t166;
    *(uint8_t*)0x7fff001fee71 = t167;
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
    *(uint8_t*)0x7fff001fee97 = t168;
    *(uint8_t*)0x7fff001fee96 = t169;
    *(uint8_t*)0x7fff001fee95 = t170;
    *(uint8_t*)0x7fff001fee94 = t171;
    *(uint8_t*)0x7fff001fee93 = t172;
    *(uint8_t*)0x7fff001fee92 = t173;
    *(uint8_t*)0x7fff001fee91 = t174;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t175;
    *(uint8_t*)0x7fff001feece = t176;
    *(uint8_t*)0x7fff001feecd = t177;
    *(uint8_t*)0x7fff001feecc = t178;
    *(uint8_t*)0x7fff001feecb = t179;
    *(uint8_t*)0x7fff001feeca = t180;
    *(uint8_t*)0x7fff001feec9 = t181;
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
    *(uint8_t*)0x7fff001fee27 = t182;
    *(uint8_t*)0x7fff001fee26 = t183;
    *(uint8_t*)0x7fff001fee25 = t184;
    *(uint8_t*)0x7fff001fee24 = t185;
    *(uint8_t*)0x7fff001fee23 = t186;
    *(uint8_t*)0x7fff001fee22 = t187;
    *(uint8_t*)0x7fff001fee21 = t188;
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
    *(uint8_t*)0x7fff001fef2f = t189;
    *(uint8_t*)0x7fff001fef2e = t190;
    *(uint8_t*)0x7fff001fef2d = t191;
    *(uint8_t*)0x7fff001fef2c = t192;
    *(uint8_t*)0x7fff001fef2b = t193;
    *(uint8_t*)0x7fff001fef2a = t194;
    *(uint8_t*)0x7fff001fef29 = t195;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t196;
    *(uint8_t*)0x7fff001fef3e = t197;
    *(uint8_t*)0x7fff001fef3d = t198;
    *(uint8_t*)0x7fff001fef3c = t199;
    *(uint8_t*)0x7fff001fef3b = t200;
    *(uint8_t*)0x7fff001fef3a = t201;
    *(uint8_t*)0x7fff001fef39 = t202;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t203;
    *(uint8_t*)0x7fff001fef46 = t204;
    *(uint8_t*)0x7fff001fef45 = t205;
    *(uint8_t*)0x7fff001fef44 = t206;
    *(uint8_t*)0x7fff001fef43 = t207;
    *(uint8_t*)0x7fff001fef42 = t208;
    *(uint8_t*)0x7fff001fef41 = t209;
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
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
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
    *(uint8_t*)0x7fff001fef97 = t217;
    *(uint8_t*)0x7fff001fef96 = t218;
    *(uint8_t*)0x7fff001fef95 = t219;
    *(uint8_t*)0x7fff001fef94 = t220;
    *(uint8_t*)0x7fff001fef93 = t221;
    *(uint8_t*)0x7fff001fef92 = t222;
    *(uint8_t*)0x7fff001fef91 = t223;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t224;
    *(uint8_t*)0x7fff001fef9e = t225;
    *(uint8_t*)0x7fff001fef9d = t226;
    *(uint8_t*)0x7fff001fef9c = t227;
    *(uint8_t*)0x7fff001fef9b = t228;
    *(uint8_t*)0x7fff001fef9a = t229;
    *(uint8_t*)0x7fff001fef99 = t230;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t231;
    *(uint8_t*)0x7fff001fefb6 = t232;
    *(uint8_t*)0x7fff001fefb5 = t233;
    *(uint8_t*)0x7fff001fefb4 = t234;
    *(uint8_t*)0x7fff001fefb3 = t235;
    *(uint8_t*)0x7fff001fefb2 = t236;
    *(uint8_t*)0x7fff001fefb1 = t237;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140395b2f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142316cbf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142316cd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a1747e: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a1748d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xd2;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x141a174ae: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59cb8e3c73779c7;

    // 0x141a174c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf20d819c108a9fa6;

    // 0x141a174d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x50c6dcd6c800326c;

    // 0x141a174e9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59cb8e3c73779c8;

    // 0x141a17524: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t238;
    *(uint8_t*)0x7fff001fedbe = t239;
    *(uint8_t*)0x7fff001fedbd = t240;
    *(uint8_t*)0x7fff001fedbc = t241;
    *(uint8_t*)0x7fff001fedbb = t242;
    *(uint8_t*)0x7fff001fedba = t243;
    *(uint8_t*)0x7fff001fedb9 = t244;
    *(uint64_t*)0x7fff001fedb8 = v2921;

    // 0x141a1752c: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x141a1753b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2965;

    // 0x141a17547: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2978;

    // 0x141a17553: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t245;
    *(uint8_t*)0x7fff001fedb6 = t246;
    *(uint8_t*)0x7fff001fedb5 = t247;
    *(uint8_t*)0x7fff001fedb4 = t248;
    *(uint8_t*)0x7fff001fedb3 = t249;
    *(uint8_t*)0x7fff001fedb2 = t250;
    *(uint8_t*)0x7fff001fedb1 = t251;
    *(uint64_t*)0x7fff001fedb0 = v2991;

    // 0x141a1755c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3004;

    // 0x141a17568: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3017;

    // 0x141a17574: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3030;

    // 0x141a17583: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t252;
    *(uint8_t*)0x7fff001fee1e = t253;
    *(uint8_t*)0x7fff001fee1d = t254;
    *(uint8_t*)0x7fff001fee1c = t255;
    *(uint8_t*)0x7fff001fee1b = t256;
    *(uint8_t*)0x7fff001fee1a = t257;
    *(uint8_t*)0x7fff001fee19 = t258;
    *(uint64_t*)0x7fff001fee18 = v3043;

    // 0x141a1758f: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3056;

    // 0x141a1759e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t259;
    *(uint8_t*)0x7fff001fecfe = t260;
    *(uint8_t*)0x7fff001fecfd = t261;
    *(uint8_t*)0x7fff001fecfc = t262;
    *(uint8_t*)0x7fff001fecfb = t263;
    *(uint8_t*)0x7fff001fecfa = t264;
    *(uint8_t*)0x7fff001fecf9 = t265;
    *(uint64_t*)0x7fff001fecf8 = v3069;

    // 0x141a175ad: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3082;

    // 0x141a175b4: movzx esi, word ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t266;
    *(bytes<0>*)<sym> = t267;

    // 0x141a175bd: mov word ptr [rbp - 0x30], si
    *(uint8_t*)0x7fff001fee01 = t202;
    *(uint16_t*)0x7fff001fee00 = v3095;

    // 0x141a175c9: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t268;
    *(uint8_t*)0x7fff001fed36 = t269;
    *(uint8_t*)0x7fff001fed35 = t270;
    *(uint8_t*)0x7fff001fed34 = t271;
    *(uint8_t*)0x7fff001fed33 = t272;
    *(uint8_t*)0x7fff001fed32 = t273;
    *(uint8_t*)0x7fff001fed31 = t274;
    *(uint64_t*)0x7fff001fed30 = v3104;

    // 0x141a175d8: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t275;
    *(uint8_t*)0x7fff001fecf6 = t276;
    *(uint8_t*)0x7fff001fecf5 = t277;
    *(uint8_t*)0x7fff001fecf4 = t278;
    *(uint8_t*)0x7fff001fecf3 = t279;
    *(uint8_t*)0x7fff001fecf2 = t280;
    *(uint8_t*)0x7fff001fecf1 = t281;
    *(uint64_t*)0x7fff001fecf0 = v3117;

    // 0x141a175e7: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t282;
    *(uint8_t*)0x7fff001fecee = t283;
    *(uint8_t*)0x7fff001feced = t284;
    *(uint8_t*)0x7fff001fecec = t285;
    *(uint8_t*)0x7fff001feceb = t286;
    *(uint8_t*)0x7fff001fecea = t287;
    *(uint8_t*)0x7fff001fece9 = t288;
    *(uint64_t*)0x7fff001fece8 = v3130;

    // 0x141a175f6: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t289;
    *(uint8_t*)0x7fff001fed1e = t290;
    *(uint8_t*)0x7fff001fed1d = t291;
    *(uint8_t*)0x7fff001fed1c = t292;
    *(uint8_t*)0x7fff001fed1b = t293;
    *(uint8_t*)0x7fff001fed1a = t294;
    *(uint8_t*)0x7fff001fed19 = t295;
    *(uint64_t*)0x7fff001fed18 = v3143;

    // 0x141a17605: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3156;

    // 0x141a17614: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3169;

    // 0x141a17623: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t296;
    *(uint8_t*)0x7fff001fecd6 = t297;
    *(uint8_t*)0x7fff001fecd5 = t298;
    *(uint8_t*)0x7fff001fecd4 = t299;
    *(uint8_t*)0x7fff001fecd3 = t300;
    *(uint8_t*)0x7fff001fecd2 = t301;
    *(uint8_t*)0x7fff001fecd1 = t302;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x141a17632: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3195;

    // 0x141a17641: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3208;

    // 0x141a17656: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3223;

    // 0x141a17695: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3287;

    // 0x141a177c2: mov word ptr [rsi + rax], bx
    *(uint8_t*)0x7fff001fecb1 = t295;
    *(uint16_t*)0x7fff001fecb0 = t303;

    // 0x141a17807: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3688;

    // 0x141a1780f: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3703;

    // 0x141a1782f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xc2;
    *(uint8_t*)0x7fff001fed6e = 0x3a;
    *(uint8_t*)0x7fff001fed6d = 0x78;
    *(uint8_t*)0x7fff001fed6c = 0xbd;
    *(uint8_t*)0x7fff001fed6b = 0x63;
    *(uint8_t*)0x7fff001fed6a = 0xd8;
    *(uint8_t*)0x7fff001fed69 = 0xbe;
    *(uint64_t*)0x7fff001fed68 = v3736;

    // 0x141a1783a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v3755;

    // 0x141a17851: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3783;

    // 0x141a17885: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2838;

    // 0x141a178ba: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141a178cb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3939;

    // 0x141a178f6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x4a;
    *(uint8_t*)0x7fff001fed46 = 0xd5;
    *(uint8_t*)0x7fff001fed45 = 0xb6;
    *(uint8_t*)0x7fff001fed44 = 0x8a;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0xac;
    *(uint8_t*)0x7fff001fed41 = 0x94;
    *(uint64_t*)0x7fff001fed40 = v3960;

    // 0x141a1796a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x12;
    *(uint8_t*)0x7fff001fedee = 0x53;
    *(uint8_t*)0x7fff001feded = 0x19;
    *(uint8_t*)0x7fff001fedec = 0x86;
    *(uint8_t*)0x7fff001fedeb = 0x64;
    *(uint8_t*)0x7fff001fedea = 0x3b;
    *(uint8_t*)0x7fff001fede9 = 0x35;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x141a1798e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4160;

    // 0x141a179c6: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4223;

    // 0x141a179e1: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x141a179e9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4280;

    // 0x141a179fe: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4301;

    // 0x141a17a08: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4320;

    // 0x141a17a19: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4341;

    // 0x141a17a2a: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4361;

    // 0x141a17a71: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17a78: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141a17a82: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17a8c: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141a17abb: mov dword ptr [rbp - 0x94], r12d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0xa9;
    *(uint8_t*)0x7fff001fed9c = 0x9e;
    *(uint32_t*)0x7fff001fed9c = 0x14a99e;

    // 0x141a17ac5: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17acc: mov dword ptr [rbp - 0x9c], r10d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141a17ad5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17b20: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v4223;

    // 0x141a17b27: movzx r15d, word ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t267;

    // 0x141a17b37: mov word ptr [r14 + r12], r15w
    *(uint8_t*)0x7fff001fecb1 = t202;
    *(uint16_t*)0x7fff001fecb0 = v3095;

    // 0x141a17b3c: cmp r8, rsi
    *(bytes<0>*)<sym> = v4379;

    // 0x141a17b69: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17b7c: cmp dword ptr [rbp - 0x94], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17bad: movups xmmword ptr [r9 + rdi], xmm3
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0xc2;
    *(uint8_t*)0x7fff001fecb6 = 0x3a;
    *(uint8_t*)0x7fff001fecb5 = 0x78;
    *(uint8_t*)0x7fff001fecb4 = 0xbd;
    *(uint8_t*)0x7fff001fecb3 = 0x63;
    *(uint8_t*)0x7fff001fecb2 = 0xd8;
    *(uint8_t*)0x7fff001fecb1 = 0xbe;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffc23a78bd63d8bed8;

    // 0x141a17c07: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c14: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c2e: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17c48: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xc7;
    *(uint8_t*)0x7fff001fedce = 0x76;
    *(uint8_t*)0x7fff001fedcd = 0xea;
    *(uint8_t*)0x7fff001fedcc = 0x95;
    *(uint8_t*)0x7fff001fedcb = 0x33;
    *(uint8_t*)0x7fff001fedca = 0xc5;
    *(uint8_t*)0x7fff001fedc9 = 0xc3;
    *(uint64_t*)0x7fff001fedc8 = v5150;

    // 0x141a17cfa: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17d02: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a17d17: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0xee;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0xba;
    *(uint64_t*)0x7fff001fedd8 = v5401;

    // 0x141a17d64: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5509;

    // 0x141a17e3e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x40;
    *(uint8_t*)0x7fff001fedd6 = 0x83;
    *(uint8_t*)0x7fff001fedd5 = 0xac;
    *(uint8_t*)0x7fff001fedd4 = 0xe7;
    *(uint8_t*)0x7fff001fedd3 = 0xb0;
    *(uint8_t*)0x7fff001fedd2 = 0xca;
    *(uint8_t*)0x7fff001fedd1 = 0x29;
    *(uint64_t*)0x7fff001fedd0 = v5766;

    // 0x141a17e91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcd1434eb944ff902;

    // 0x141a17ea1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5882;

    // 0x141a17f9d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6173;

    // 0x141a17fbd: and ecx, esi
    *(bytes<0>*)<sym> = t304;

    // 0x141a17fc2: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2e = t306;
    *(uint8_t*)0x7fff001fee2d = t307;
    *(uint8_t*)0x7fff001fee2c = t308;
    *(uint8_t*)0x7fff001fee2b = t309;
    *(uint8_t*)0x7fff001fee2a = t310;
    *(uint8_t*)0x7fff001fee29 = t311;
    *(uint64_t*)0x7fff001fee28 = v6217;

    // 0x141a1810c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6613;

    // 0x141a18158: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6692;

    // 0x141a1815f: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6705;

    // 0x141a1816d: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t312;
    *(uint8_t*)0x7fff001fede6 = t313;
    *(uint8_t*)0x7fff001fede5 = t314;
    *(uint8_t*)0x7fff001fede4 = t315;
    *(uint8_t*)0x7fff001fede3 = t316;
    *(uint8_t*)0x7fff001fede2 = t317;
    *(uint8_t*)0x7fff001fede1 = t318;
    *(uint64_t*)0x7fff001fede0 = v6734;

    // 0x141a18292: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7076;

    // 0x141a182db: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v7153;

    // 0x141a182e9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x2c;
    *(uint8_t*)0x7fff001fedc6 = 0xdb;
    *(uint8_t*)0x7fff001fedc5 = 0x53;
    *(uint8_t*)0x7fff001fedc4 = 0x3d;
    *(uint8_t*)0x7fff001fedc3 = 0x1b;
    *(uint8_t*)0x7fff001fedc2 = 0xa5;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v7177;

    // 0x141a18330: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v7278;

    // 0x141a183cb: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t326;
    *(uint8_t*)0x7fff001fee46 = t327;
    *(uint8_t*)0x7fff001fee45 = t328;
    *(uint8_t*)0x7fff001fee44 = t329;
    *(uint8_t*)0x7fff001fee43 = t330;
    *(uint8_t*)0x7fff001fee42 = t331;
    *(uint8_t*)0x7fff001fee41 = t332;
    *(uint64_t*)0x7fff001fee40 = v7286;

    // 0x141a183ec: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
    *(uint64_t*)0x7fff001fee48 = v7467;

    // 0x141a183f6: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7276;

    // 0x141a183fd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7540;

    // 0x141a1840f: mov qword ptr [r10 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7574;

    // 0x141a18413: mov qword ptr [r10 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7566;

    // 0x141a1849b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7747;

    // 0x141a184a6: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
    *(uint64_t*)0x7fff001fee70 = v7769;

    // 0x141a184d8: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t347;
    *(uint8_t*)0x7fff001fee8e = t348;
    *(uint8_t*)0x7fff001fee8d = t349;
    *(uint8_t*)0x7fff001fee8c = t350;
    *(uint8_t*)0x7fff001fee8b = t351;
    *(uint8_t*)0x7fff001fee8a = t352;
    *(uint8_t*)0x7fff001fee89 = t353;
    *(uint64_t*)0x7fff001fee88 = v7842;

    // 0x141a18511: mov qword ptr [r10 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7905;

    // 0x141a18515: mov qword ptr [r10 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7897;

    // 0x141a185b1: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8082;

    // 0x141a18610: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v8211;

    // 0x141a18628: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v8244;

    // 0x141a18647: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v8279;

    // 0x141a18696: mov qword ptr [r10 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
    *(uint64_t*)0x7fff001fef98 = v8346;

    // 0x141a186cd: mov qword ptr [r10 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8405;

    // 0x141a186d4: mov qword ptr [r10 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8397;

    // 0x141a1875b: mov qword ptr [r10 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
    *(uint64_t*)0x7fff001fefb0 = v8522;

    // 0x141a18762: mov qword ptr [r10 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8572;

    // 0x141a18769: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8564;

    // 0x141a187db: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe0;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0xb6;
    *(uint8_t*)0x7fff001fefda = 0x62;
    *(uint8_t*)0x7fff001fefd9 = 0xa8;
    *(uint64_t*)0x7fff001fefd8 = v8723;

    // 0x14040209b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1404020a0;

    // 0x1404020a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1404020ac;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t389;
    *(uint8_t*)0xc776ea9533c5c34f = t389;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t390;
    *(uint8_t*)0xc776ea9533c5c34f = t390;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t391;
    *(uint8_t*)0xc776ea9533c5c34f = t391;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t392;
    *(uint8_t*)0xc776ea9533c5c34f = t392;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t393;
    *(uint8_t*)0xc776ea9533c5c34f = t393;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t394;
    *(uint8_t*)0xc776ea9533c5c34f = t394;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t395;
    *(uint8_t*)0xc776ea9533c5c34f = t395;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t396;
    *(uint8_t*)0xc776ea9533c5c34f = t396;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t397;
    *(uint8_t*)0xc776ea9533c5c34f = t397;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t398;
    *(uint8_t*)0xc776ea9533c5c34f = t398;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t399;
    *(uint8_t*)0xc776ea9533c5c34f = t399;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t400;
    *(uint8_t*)0xc776ea9533c5c34f = t400;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t401;
    *(uint8_t*)0xc776ea9533c5c34f = t401;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t402;
    *(uint8_t*)0xc776ea9533c5c34f = t402;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t403;
    *(uint8_t*)0xc776ea9533c5c34f = t403;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t404;
    *(uint8_t*)0xc776ea9533c5c34f = t404;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t405;
    *(uint8_t*)0xc776ea9533c5c34f = t405;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t406;
    *(uint8_t*)0xc776ea9533c5c34f = t406;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t407;
    *(uint8_t*)0xc776ea9533c5c34f = t407;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t408;
    *(uint8_t*)0xc776ea9533c5c34f = t408;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t409;
    *(uint8_t*)0xc776ea9533c5c34f = t409;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t410;
    *(uint8_t*)0xc776ea9533c5c34f = t410;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t411;
    *(uint8_t*)0xc776ea9533c5c34f = t411;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t412;
    *(uint8_t*)0xc776ea9533c5c34f = t412;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t413;
    *(uint8_t*)0xc776ea9533c5c34f = t413;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t414;
    *(uint8_t*)0xc776ea9533c5c34f = t414;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t415;
    *(uint8_t*)0xc776ea9533c5c34f = t415;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t416;
    *(uint8_t*)0xc776ea9533c5c34f = t416;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t417;
    *(uint8_t*)0xc776ea9533c5c34f = t417;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t418;
    *(uint8_t*)0xc776ea9533c5c34f = t418;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t419;
    *(uint8_t*)0xc776ea9533c5c34f = t419;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t420;
    *(uint8_t*)0xc776ea9533c5c34f = t420;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t421;
    *(uint8_t*)0xc776ea9533c5c34f = t421;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t422;
    *(uint8_t*)0xc776ea9533c5c34f = t422;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t423;
    *(uint8_t*)0xc776ea9533c5c34f = t423;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t424;
    *(uint8_t*)0xc776ea9533c5c34f = t424;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t425;
    *(uint8_t*)0xc776ea9533c5c34f = t425;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t426;
    *(uint8_t*)0xc776ea9533c5c34f = t426;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t427;
    *(uint8_t*)0xc776ea9533c5c34f = t427;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t428;
    *(uint8_t*)0xc776ea9533c5c34f = t428;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t429;
    *(uint8_t*)0xc776ea9533c5c34f = t429;

    // 0xc776ea9533c5c3a1: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t430;
    *(uint8_t*)0xc776ea9533c5c34f = t430;

    // 0xc776ea9533c5c3a3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t431;
    *(uint8_t*)0xc776ea9533c5c34f = t431;
```
