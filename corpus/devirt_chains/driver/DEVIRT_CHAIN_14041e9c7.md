# Devirtualized pseudocode — chain driver_14041e9c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e9c7` |
| seed | `0x38fb2243ff757617` |
| insns_emulated | `4000` |
| expected_insns | `892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 837 |
| raw mem_writes | 7282 |
| stmts after lifting | 8119 |
| constant-only writes before fold | 7296 |
| constant-only writes after fold  | 7296 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6693 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17ce
```

## CSE common sub-expressions

```
    t1 = (v3016 ^ v3012)
    t2 = (v3018 * v3012)
    t3 = (v3029 >> 0x3c)
    t4 = (v3038 >> 0x20)
    t5 = (v3040 >> (zext<64>(extract<7:0>(v3031)) & 0x3f))
    t6 = (v3047 ^ v3025)
    t7 = (v3054 * v3012)
    t8 = (v3067 ^ v3065)
    t9 = (v3069 * v3065)
   t10 = (v3080 >> 0x3c)
   t11 = (v3089 >> 0x20)
   t12 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t13 = (v3098 ^ v3076)
   t14 = (v3105 * v3065)
   t15 = (v3061 ^ v3112)
   t16 = (v3125 ^ v3123)
   t17 = (v3138 * v3123)
   t18 = (v3149 >> 0x3c)
   t19 = (v3158 >> 0x20)
   t20 = (v3160 >> (zext<64>(extract<7:0>(v3151)) & 0x3f))
   t21 = (v3174 ^ v3116)
   t22 = (v3167 ^ v3145)
   t23 = (v3183 * v3123)
   t24 = (v3190 ^ v3112)
   t25 = (v3212 ^ v3194)
   t26 = (v3214 | v3176)
   t27 = (v3230 ^ v3228)
   t28 = (v3232 * v3228)
   t29 = (v3243 >> 0x3c)
   t30 = (v3252 >> 0x20)
   t31 = (v3254 >> (zext<64>(extract<7:0>(v3245)) & 0x3f))
   t32 = (v3261 ^ v3239)
   t33 = (v3268 * v3228)
   t34 = (v3275 ^ v3112)
   t35 = (v3286 ^ v3279)
   t36 = (v3288 | v3221)
   t37 = concat(0x0, ((v3307 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3598)
   t39 = (v4078 | v4085)
   t40 = (v4134 * v4127)
   t41 = (v4140 + v4136)
   t42 = (v4142 * v2055)
   t43 = (v5496 ^ v5494)
   t44 = (v5498 * v5494)
   t45 = (v5509 >> 0x3c)
   t46 = (v5518 >> 0x20)
   t47 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
   t48 = (v5527 ^ v5505)
   t49 = (v5538 * v5494)
   t50 = (v5545 ^ v3112)
   t51 = (v5643 - v5635)
   t52 = (v5653 + v5645)
   t53 = (v5655 * v4085)
   t54 = (v5635 + v5721)
   t55 = (v5733 - v5725)
   t56 = (v5714 - v5725)
   t57 = (v5747 - v5743)
   t58 = (v5763 + v5755)
   t59 = (v5779 - v5725)
   t60 = (v5781 - v5777)
   t61 = (v5848 - v5725)
   t62 = (v5855 - v5743)
   t63 = (v5871 - v5881)
   t64 = (v5893 + v5885)
   t65 = (v5903 + v5721)
   t66 = (v5911 + v5777)
   t67 = (v5919 + v5881)
   t68 = (v5935 + v5927)
   t69 = -(v5974)
   t70 = (v5990 - v5974)
   t71 = (v5992 - v5984)
   t72 = (v6008 + v5984)
   t73 = (v5974 + v6012)
   t74 = -(v6012)
   t75 = zext<?>(v6059)
   t76 = zext<?>(v6062)
   t77 = (v6071 * v6063)
   t78 = (v6073 - v6089)
   t79 = (v6057 - v6089)
   t80 = (v6105 - v6101)
   t81 = (v6113 * v6121)
   t82 = (v6129 * v6131)
   t83 = (v6133 - v6137)
   t84 = (v6131 - v6137)
   t85 = (v6151 - v6147)
   t86 = (v6159 * v6121)
   t87 = (v6167 | v6099)
   t88 = (v6081 * v6173)
   t89 = (v6180 + v6079)
   t90 = (v6101 + v6089)
   t91 = (v6127 + v6203)
   t92 = (v6230 - v6232)
   t93 = (v6234 * v6173)
   t94 = (v6242 + v6232)
   t95 = (v6254 - v6256)
   t96 = (v6258 * v6173)
   t97 = (v6266 + v6256)
   t98 = (v6169 + v6147)
   t99 = (v6289 + v6137)
  t100 = (v6316 - v6318)
  t101 = (v6320 * v6173)
  t102 = (v6328 + v6318)
  t103 = (v6351 - v6353)
  t104 = (v6355 * v6173)
  t105 = (v6363 + v6353)
  t106 = (v6866 + v6862)
  t107 = (v6862 + v3014)
  t108 = (v6888 * v6868)
  t109 = (v6876 - v6895)
  t110 = (v6856 + v6895)
  t111 = (v6868 - v6895)
  t112 = (v6911 + v6907)
  t113 = (v6927 - v6907)
  t114 = (v6945 + v6929)
  t115 = (v6972 + v5549)
  t116 = (v6990 - v7000)
  t117 = (v7020 + v7012)
  t118 = (v7022 * v6884)
  t119 = (v7030 + v7004)
  t120 = (v7114 | v6998)
  t121 = (v7123 * v7116)
  t122 = (v7116 * v7129)
  t123 = (v7137 + v7135)
  t124 = (v7135 - v7147)
  t125 = (v7159 + v7151)
  t126 = (v7181 + v7173)
  t127 = (v7173 - v7191)
  t128 = (v7203 + v7195)
  t129 = (v7125 + v7085)
  t130 = (v7217 + v7147)
  t131 = (v7233 + v7191)
  t132 = (v7257 + v7249)
  t133 = (v7259 + v6661)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2050)
  t142 = extract<55:48>(v2050)
  t143 = extract<47:40>(v2050)
  t144 = extract<39:32>(v2050)
  t145 = extract<31:24>(v2050)
  t146 = extract<23:16>(v2050)
  t147 = extract<15:8>(v2050)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2058)
  t156 = extract<55:48>(v2058)
  t157 = extract<47:40>(v2058)
  t158 = extract<39:32>(v2058)
  t159 = extract<31:24>(v2058)
  t160 = extract<23:16>(v2058)
  t161 = extract<15:8>(v2058)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2403)
  t198 = extract<55:48>(v2403)
  t199 = extract<47:40>(v2403)
  t200 = extract<39:32>(v2403)
  t201 = extract<31:24>(v2403)
  t202 = extract<23:16>(v2403)
  t203 = extract<15:8>(v2403)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v3014)
  t219 = extract<55:48>(v3014)
  t220 = extract<47:40>(v3014)
  t221 = extract<39:32>(v3014)
  t222 = extract<31:24>(v3014)
  t223 = extract<23:16>(v3014)
  t224 = extract<15:8>(v3014)
  t225 = extract<63:56>(v3112)
  t226 = extract<55:48>(v3112)
  t227 = extract<47:40>(v3112)
  t228 = extract<39:32>(v3112)
  t229 = extract<31:24>(v3112)
  t230 = extract<23:16>(v3112)
  t231 = extract<15:8>(v3112)
  t232 = (extract<31:0>(v3309) & 0x1)
  t233 = extract<63:56>(v3599)
  t234 = extract<55:48>(v3599)
  t235 = extract<47:40>(v3599)
  t236 = extract<39:32>(v3599)
  t237 = extract<31:24>(v3598)
  t238 = extract<23:16>(v3598)
  t239 = extract<15:8>(v3598)
  t240 = extract<63:56>(v4087)
  t241 = extract<55:48>(v4087)
  t242 = extract<47:40>(v4087)
  t243 = extract<39:32>(v4087)
  t244 = extract<31:24>(v4087)
  t245 = extract<23:16>(v4087)
  t246 = extract<15:8>(v4087)
  t247 = extract<63:56>(v4152)
  t248 = extract<55:48>(v4152)
  t249 = extract<47:40>(v4152)
  t250 = extract<39:32>(v4152)
  t251 = extract<31:24>(v4152)
  t252 = extract<23:16>(v4152)
  t253 = extract<15:8>(v4152)
  t254 = extract<63:56>(v4180)
  t255 = extract<55:48>(v4180)
  t256 = extract<47:40>(v4180)
  t257 = extract<39:32>(v4180)
  t258 = extract<31:24>(v4180)
  t259 = extract<23:16>(v4180)
  t260 = extract<15:8>(v4180)
  t261 = extract<63:56>(v4193)
  t262 = extract<55:48>(v4193)
  t263 = extract<47:40>(v4193)
  t264 = extract<39:32>(v4193)
  t265 = extract<31:24>(v4193)
  t266 = extract<23:16>(v4193)
  t267 = extract<15:8>(v4193)
  t268 = extract<63:56>(v4219)
  t269 = extract<55:48>(v4219)
  t270 = extract<47:40>(v4219)
  t271 = extract<39:32>(v4219)
  t272 = extract<31:24>(v4219)
  t273 = extract<23:16>(v4219)
  t274 = extract<15:8>(v4219)
  t275 = extract<63:56>(v4232)
  t276 = extract<55:48>(v4232)
  t277 = extract<47:40>(v4232)
  t278 = extract<39:32>(v4232)
  t279 = extract<31:24>(v4232)
  t280 = extract<23:16>(v4232)
  t281 = extract<15:8>(v4232)
  t282 = extract<63:56>(v4245)
  t283 = extract<55:48>(v4245)
  t284 = extract<47:40>(v4245)
  t285 = extract<39:32>(v4245)
  t286 = extract<31:24>(v4245)
  t287 = extract<23:16>(v4245)
  t288 = extract<15:8>(v4245)
  t289 = extract<63:56>(v4258)
  t290 = extract<55:48>(v4258)
  t291 = extract<47:40>(v4258)
  t292 = extract<39:32>(v4258)
  t293 = extract<31:24>(v4258)
  t294 = extract<23:16>(v4258)
  t295 = extract<15:8>(v4258)
  t296 = extract<63:56>(v4271)
  t297 = extract<55:48>(v4271)
  t298 = extract<47:40>(v4271)
  t299 = extract<39:32>(v4271)
  t300 = extract<31:24>(v4271)
  t301 = extract<23:16>(v4271)
  t302 = extract<15:8>(v4271)
  t303 = extract<63:56>(v5549)
  t304 = extract<55:48>(v5549)
  t305 = extract<47:40>(v5549)
  t306 = extract<39:32>(v5549)
  t307 = extract<31:24>(v5549)
  t308 = extract<23:16>(v5549)
  t309 = extract<15:8>(v5549)
  t310 = extract<63:56>(v5951)
  t311 = extract<55:48>(v5951)
  t312 = extract<47:40>(v5951)
  t313 = extract<39:32>(v5951)
  t314 = extract<31:24>(v5951)
  t315 = extract<23:16>(v5951)
  t316 = extract<15:8>(v5951)
  t317 = extract<31:0>((v6057 + v6050))
  t318 = (v6059 + 0x36f0d626)
  t319 = extract<63:56>(v6184)
  t320 = extract<55:48>(v6184)
  t321 = extract<47:40>(v6184)
  t322 = extract<39:32>(v6184)
  t323 = extract<31:24>(v6184)
  t324 = extract<23:16>(v6184)
  t325 = extract<15:8>(v6184)
  t326 = extract<63:56>(v6211)
  t327 = extract<55:48>(v6211)
  t328 = extract<47:40>(v6211)
  t329 = extract<39:32>(v6211)
  t330 = extract<31:24>(v6211)
  t331 = extract<23:16>(v6211)
  t332 = extract<15:8>(v6211)
  t333 = extract<63:56>(v6270)
  t334 = extract<55:48>(v6270)
  t335 = extract<47:40>(v6270)
  t336 = extract<39:32>(v6270)
  t337 = extract<31:24>(v6270)
  t338 = extract<23:16>(v6270)
  t339 = extract<15:8>(v6270)
  t340 = extract<63:56>(v6297)
  t341 = extract<55:48>(v6297)
  t342 = extract<47:40>(v6297)
  t343 = extract<39:32>(v6297)
  t344 = extract<31:24>(v6297)
  t345 = extract<23:16>(v6297)
  t346 = extract<15:8>(v6297)
  t347 = extract<63:56>(v6332)
  t348 = extract<55:48>(v6332)
  t349 = extract<47:40>(v6332)
  t350 = extract<39:32>(v6332)
  t351 = extract<31:24>(v6332)
  t352 = extract<23:16>(v6332)
  t353 = extract<15:8>(v6332)
  t354 = extract<63:56>(v6367)
  t355 = extract<55:48>(v6367)
  t356 = extract<47:40>(v6367)
  t357 = extract<39:32>(v6367)
  t358 = extract<31:24>(v6367)
  t359 = extract<23:16>(v6367)
  t360 = extract<15:8>(v6367)
  t361 = extract<63:56>(v6661)
  t362 = extract<55:48>(v6661)
  t363 = extract<47:40>(v6661)
  t364 = extract<39:32>(v6661)
  t365 = extract<31:24>(v6661)
  t366 = extract<23:16>(v6661)
  t367 = extract<15:8>(v6661)
  t368 = extract<63:56>(v6040)
  t369 = extract<55:48>(v6040)
  t370 = extract<47:40>(v6040)
  t371 = extract<39:32>(v6040)
  t372 = extract<31:24>(v6040)
  t373 = extract<23:16>(v6040)
  t374 = extract<15:8>(v6040)
  t375 = extract<63:56>(v6687)
  t376 = extract<55:48>(v6687)
  t377 = extract<47:40>(v6687)
  t378 = extract<39:32>(v6687)
  t379 = extract<31:24>(v6687)
  t380 = extract<23:16>(v6687)
  t381 = extract<15:8>(v6687)
  t382 = extract<63:56>(v6700)
  t383 = extract<55:48>(v6700)
  t384 = extract<47:40>(v6700)
  t385 = extract<39:32>(v6700)
  t386 = extract<31:24>(v6700)
  t387 = extract<23:16>(v6700)
  t388 = extract<15:8>(v6700)
  t389 = extract<63:56>(v6246)
  t390 = extract<55:48>(v6246)
  t391 = extract<47:40>(v6246)
  t392 = extract<39:32>(v6246)
  t393 = extract<31:24>(v6246)
  t394 = extract<23:16>(v6246)
  t395 = extract<15:8>(v6246)
  t396 = extract<63:56>(v6724)
  t397 = extract<55:48>(v6724)
  t398 = extract<47:40>(v6724)
  t399 = extract<39:32>(v6724)
  t400 = extract<31:24>(v6724)
  t401 = extract<23:16>(v6724)
  t402 = extract<15:8>(v6724)
  t403 = extract<63:56>(v6737)
  t404 = extract<55:48>(v6737)
  t405 = extract<47:40>(v6737)
  t406 = extract<39:32>(v6737)
  t407 = extract<31:24>(v6737)
  t408 = extract<23:16>(v6737)
  t409 = extract<15:8>(v6737)
  t410 = extract<63:56>(v6750)
  t411 = extract<55:48>(v6750)
  t412 = extract<47:40>(v6750)
  t413 = extract<39:32>(v6750)
  t414 = extract<31:24>(v6750)
  t415 = extract<23:16>(v6750)
  t416 = extract<15:8>(v6750)
  t417 = extract<63:56>(v6763)
  t418 = extract<55:48>(v6763)
  t419 = extract<47:40>(v6763)
  t420 = extract<39:32>(v6763)
  t421 = extract<31:24>(v6763)
  t422 = extract<23:16>(v6763)
  t423 = extract<15:8>(v6763)
  t424 = extract<63:56>(v6776)
  t425 = extract<55:48>(v6776)
  t426 = extract<47:40>(v6776)
  t427 = extract<39:32>(v6776)
  t428 = extract<31:24>(v6776)
  t429 = extract<23:16>(v6776)
  t430 = extract<15:8>(v6776)
  t431 = extract<63:56>(v6949)
  t432 = extract<55:48>(v6949)
  t433 = extract<47:40>(v6949)
  t434 = extract<39:32>(v6949)
  t435 = extract<31:24>(v6949)
  t436 = extract<23:16>(v6949)
  t437 = extract<15:8>(v6949)
  t438 = extract<63:56>(v7034)
  t439 = extract<55:48>(v7034)
  t440 = extract<47:40>(v7034)
  t441 = extract<39:32>(v7034)
  t442 = extract<31:24>(v7034)
  t443 = extract<23:16>(v7034)
  t444 = extract<15:8>(v7034)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14149ae15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416b13b7: mov rbp, rsp
    rbp = v2770;

    // 0x1416b13c1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1416b13c9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1416b13d1: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1416b13d9: mov r10, r12
    r10 = v2673;

    // 0x1416b1409: mov r12, rax
    r12 = v2796;

    // 0x1416b1417: mov rax, rdi
    rax = v2794;

    // 0x1416b1421: mov rcx, r15
    rcx = v2859;

    // 0x1416b1434: imul rdi, rsi
    rdi = v2879;

    // 0x1416b1438: mov r13, rsi
    r13 = v2842;

    // 0x1416b1479: mov rsi, rax
    rsi = v2978;

    // 0x1416b149c: mov rax, rdx
    rax = v2792;

    // 0x1416b149f: mov r11, rdx
    r11 = v2792;

    // 0x1416b14a2: xor r11, r8
    r11 = t1;

    // 0x1416b14a5: imul r11, r8
    r11 = t2;

    // 0x1416b14a9: mov rcx, r11
    rcx = v3025;

    // 0x1416b14ac: shr rcx, 0x3c
    rcx = t3;

    // 0x1416b14b0: mov rdi, r11
    rdi = v3025;

    // 0x1416b14b3: shr rdi, 0x20
    rdi = t4;

    // 0x1416b14b7: shr rdi, cl
    rdi = t5;

    // 0x1416b14ba: xor rdi, r11
    rdi = t6;

    // 0x1416b14bd: imul rdi, r8
    rdi = t7;

    // 0x1416b14cb: mov r11, rdx
    r11 = v2792;

    // 0x1416b14ce: xor r11, r8
    r11 = t8;

    // 0x1416b14d1: imul r11, r8
    r11 = t9;

    // 0x1416b14d5: mov rcx, r11
    rcx = v3076;

    // 0x1416b14d8: shr rcx, 0x3c
    rcx = t10;

    // 0x1416b14dc: mov rdx, r11
    rdx = v3076;

    // 0x1416b14df: shr rdx, 0x20
    rdx = t11;

    // 0x1416b14e3: shr rdx, cl
    rdx = t12;

    // 0x1416b14e6: xor rdx, r11
    rdx = t13;

    // 0x1416b14e9: imul rdx, r8
    rdx = t14;

    // 0x1416b14ed: xor rdi, rdx
    rdi = t15;

    // 0x1416b14fa: mov r11, rax
    r11 = v3014;

    // 0x1416b1501: xor r11, r8
    r11 = t16;

    // 0x1416b1504: imul r11, r8
    r11 = t17;

    // 0x1416b1508: mov rcx, r11
    rcx = v3145;

    // 0x1416b150b: shr rcx, 0x3c
    rcx = t18;

    // 0x1416b150f: mov rbx, r11
    rbx = v3145;

    // 0x1416b1512: shr rbx, 0x20
    rbx = t19;

    // 0x1416b1516: shr rbx, cl
    rbx = t20;

    // 0x1416b1523: xor rcx, rdi
    rcx = t21;

    // 0x1416b1526: xor rbx, r11
    rbx = t22;

    // 0x1416b1529: imul rbx, r8
    rbx = t23;

    // 0x1416b152d: xor rbx, rdx
    rbx = t24;

    // 0x1416b153e: xor rdi, rbx
    rdi = t25;

    // 0x1416b1541: or rdi, rcx
    rdi = t26;

    // 0x1416b154e: mov r11, rax
    r11 = v3014;

    // 0x1416b1551: xor r11, r8
    r11 = t27;

    // 0x1416b1554: imul r11, r8
    r11 = t28;

    // 0x1416b1558: mov rcx, r11
    rcx = v3239;

    // 0x1416b155b: shr rcx, 0x3c
    rcx = t29;

    // 0x1416b155f: mov rbx, r11
    rbx = v3239;

    // 0x1416b1562: shr rbx, 0x20
    rbx = t30;

    // 0x1416b1566: shr rbx, cl
    rbx = t31;

    // 0x1416b1569: xor rbx, r11
    rbx = t32;

    // 0x1416b156c: imul rbx, r8
    rbx = t33;

    // 0x1416b1570: xor rbx, rdx
    rbx = t34;

    // 0x1416b157d: xor rcx, rbx
    rcx = t35;

    // 0x1416b1582: or rcx, rdi
    rcx = t36;

    // 0x1416b1585: sete al
    rax = t37;

    // 0x1416b1588: mov r9, r10
    r9 = v2798;

    // 0x1416b15a0: mov r11, rcx
    r11 = v3324;

    // 0x1416b15a3: mov rdx, rcx
    rdx = v3324;

    // 0x1416b15ad: mov rcx, r11
    rcx = v3339;

    // 0x1416b15b4: mov rdi, r11
    rdi = v3339;

    // 0x1416b15cf: mov rbx, rdx
    rbx = v3330;

    // 0x1416b15d9: mov rcx, rbx
    rcx = v3390;

    // 0x1416b15e0: mov r11, rbx
    r11 = v3390;

    // 0x1416b15fe: mov rbx, rdx
    rbx = v3330;

    // 0x1416b160c: mov rcx, rbx
    rcx = v3459;

    // 0x1416b1613: mov r14, rbx
    r14 = v3459;

    // 0x1416b164e: mov rbx, rdx
    rbx = v3330;

    // 0x1416b1658: mov rcx, rbx
    rcx = v3542;

    // 0x1416b165f: mov r14, rbx
    r14 = v3542;

    // 0x1416b1680: and eax, r13d
    rax = t38;

    // 0x1416b1687: mov r10, rsi
    r10 = v2980;

    // 0x1416b169c: mov rdx, rax
    rdx = v3653;

    // 0x1416b169f: mov r9, qword ptr [r9 + 0xf0]
    r9 = v2406;

    // 0x1416b16b0: mov rbx, r9
    rbx = v3657;

    // 0x1416b16b3: xor rbx, rdi
    rbx = v3659;

    // 0x1416b16ba: mov rcx, rbx
    rcx = v3670;

    // 0x1416b16c1: mov rsi, rbx
    rsi = v3670;

    // 0x1416b16d8: mov r14, r9
    r14 = v3657;

    // 0x1416b16db: xor r14, rax
    r14 = v3706;

    // 0x1416b16e2: mov rcx, r14
    rcx = v3717;

    // 0x1416b16e9: mov rbx, r14
    rbx = v3717;

    // 0x1416b170b: mov rdi, r9
    rdi = v3657;

    // 0x1416b1712: xor rdi, rax
    rdi = v3768;

    // 0x1416b1719: mov rcx, rdi
    rcx = v3790;

    // 0x1416b1720: mov r14, rdi
    r14 = v3790;

    // 0x1416b1758: mov r10, rdx
    r10 = v3866;

    // 0x1416b1762: mov r8, qword ptr [rbp - 0x10]
    r8 = v2999;

    // 0x1416b177c: xor r9, rbx
    r9 = v3906;

    // 0x1416b1783: mov rcx, r9
    rcx = v3915;

    // 0x1416b178a: mov r14, r9
    r14 = v3915;

    // 0x1416b17bb: mov rdx, rcx
    rdx = v3985;

    // 0x1416b17d8: or rdx, rcx
    rdx = v4016;

    // 0x1416b17ed: or rcx, r10
    rcx = v4047;

    // 0x1416b17f7: or rdx, rcx
    rdx = v4029;

    // 0x1416b17fa: mov r13, qword ptr [rbp - 0x80]
    r13 = v3599;

    // 0x1416b17fe: or rdx, r13
    rdx = t39;

    // 0x1416b1815: mov rax, rdx
    rax = v4087;

    // 0x1416b1818: or rax, rcx
    rax = v4125;

    // 0x1416b1825: imul rcx, rax
    rcx = t40;

    // 0x1416b1833: add rax, rcx
    rax = t41;

    // 0x1416b1836: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2798;

    // 0x1416b183d: imul rax, qword ptr [rcx + 0x100]
    rax = t42;

    // 0x1416b184c: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1416b1856: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1416b1861: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1416b1869: mov rbx, qword ptr [rcx + 0xc0]
    rbx = v2390;

    // 0x1416b1877: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x1416b1882: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x1416b188d: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1416b1898: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1416b18a3: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1416b18bb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2912;

    // 0x1416b18bf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2942;

    // 0x1416b18d4: mov rcx, r15
    rcx = v2859;

    // 0x1416b18e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v2842;

    // 0x1416b18eb: imul rdx, r8
    rdx = v4322;

    // 0x1416b18ef: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x1416b1903: mov rax, qword ptr [rcx + rax]
    rax = v4288;

    // 0x1416b1918: mov rcx, r15
    rcx = v2859;

    // 0x1416b192b: imul rdx, r8
    rdx = v4390;

    // 0x1416b193f: mov rax, qword ptr [rcx + rax]
    rax = v4288;

    // 0x1416b1957: mov rcx, r15
    rcx = v2859;

    // 0x1416b196a: imul rdx, r8
    rdx = v4454;

    // 0x1416b197e: mov r14, qword ptr [rcx + rax]
    r14 = v4288;

    // 0x1416b198f: mov rcx, r15
    rcx = v2859;

    // 0x1416b19a2: imul rdx, r8
    rdx = v4507;

    // 0x1416b19b6: mov rax, qword ptr [rcx + rax]
    rax = v4288;

    // 0x1416b19ce: mov rcx, r15
    rcx = v2859;

    // 0x1416b19e1: imul rdx, r8
    rdx = v4571;

    // 0x1416b19f5: mov rax, qword ptr [rcx + rax]
    rax = v4288;

    // 0x1416b1a0d: mov rcx, r15
    rcx = v2859;

    // 0x1416b1a20: imul rdx, r8
    rdx = v4635;

    // 0x1416b1a34: mov rax, qword ptr [rcx + rax]
    rax = v4288;

    // 0x1416b1a69: imul rdx, r8
    rdx = v4706;

    // 0x1416b1a86: mov r9, qword ptr [rbp - 0x30]
    r9 = v2980;

    // 0x1416b1a8a: imul rax, r9
    rax = v4736;

    // 0x1416b1a9b: mov rax, qword ptr [rax + rcx]
    rax = v4288;

    // 0x1416b1ac0: mov r10, r12
    r10 = v2840;

    // 0x1416b1ad3: imul rcx, r8
    rcx = v4819;

    // 0x1416b1af7: imul rdx, r9
    rdx = v4858;

    // 0x1416b1b21: mov r12, qword ptr [rbp - 0x10]
    r12 = v2999;

    // 0x1416b1b25: imul rsi, r12
    rsi = v4897;

    // 0x1416b1b65: imul rcx, r9
    rcx = v4979;

    // 0x1416b1b90: mov rsi, rcx
    rsi = v5037;

    // 0x1416b1ba3: mov rcx, r15
    rcx = v4937;

    // 0x1416b1bb6: imul rsi, r12
    rsi = v5045;

    // 0x1416b1bbe: imul rdx, r12
    rdx = v5076;

    // 0x1416b1be0: mov rdi, r14
    rdi = v4484;

    // 0x1416b1bea: mov rcx, rdi
    rcx = v5143;

    // 0x1416b1bf1: mov rsi, rdi
    rsi = v5143;

    // 0x1416b1c05: mov rbx, r14
    rbx = v4484;

    // 0x1416b1c0f: mov rcx, rbx
    rcx = v5183;

    // 0x1416b1c16: mov rax, rbx
    rax = v5183;

    // 0x1416b1c1d: shr rax, cl
    rax = v5198;

    // 0x1416b1c48: mov rdi, r14
    rdi = v4484;

    // 0x1416b1c52: mov rcx, rdi
    rcx = v5262;

    // 0x1416b1c59: mov r9, rdi
    r9 = v5262;

    // 0x1416b1c84: mov r9, r14
    r9 = v4484;

    // 0x1416b1c95: mov rcx, r9
    rcx = v5340;

    // 0x1416b1c9c: mov rbx, r9
    rbx = v5340;

    // 0x1416b1cd7: mov rcx, r14
    rcx = v5421;

    // 0x1416b1cde: mov rbx, r14
    rbx = v5421;

    // 0x1416b1d10: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3014;

    // 0x1416b1d14: xor rdi, rsi
    rdi = t43;

    // 0x1416b1d17: imul rdi, rsi
    rdi = t44;

    // 0x1416b1d1b: mov rcx, rdi
    rcx = v5505;

    // 0x1416b1d1e: shr rcx, 0x3c
    rcx = t45;

    // 0x1416b1d22: mov r9, rdi
    r9 = v5505;

    // 0x1416b1d25: shr r9, 0x20
    r9 = t46;

    // 0x1416b1d29: shr r9, cl
    r9 = t47;

    // 0x1416b1d30: xor r9, rdi
    r9 = t48;

    // 0x1416b1d33: imul r9, rsi
    r9 = t49;

    // 0x1416b1d37: xor r9, qword ptr [rbp - 0x50]
    r9 = t50;

    // 0x1416b1d46: mov r12, r10
    r12 = v4807;

    // 0x1416b1d5a: sub r15, rax
    r15 = v5598;

    // 0x1416b1d64: imul r15, r8
    r15 = v5608;

    // 0x1416b1d68: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4167;

    // 0x1416b1d6f: lea r10, [rax + rcx]
    r10 = v5620;

    // 0x1416b1d7a: add rax, r15
    rax = v5616;

    // 0x1416b1d7d: mov rcx, r9
    rcx = v5549;

    // 0x1416b1d80: sub rcx, rax
    rcx = t51;

    // 0x1416b1d8d: add rdx, rcx
    rdx = t52;

    // 0x1416b1d9a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3330;

    // 0x1416b1da5: mov rcx, rdi
    rcx = v5674;

    // 0x1416b1dac: mov r14, rdi
    r14 = v5674;

    // 0x1416b1dc0: imul rdx, r13
    rdx = t53;

    // 0x1416b1dc4: add rax, rdx
    rax = t54;

    // 0x1416b1dd1: sub r11, rax
    r11 = t55;

    // 0x1416b1dd4: imul r11, qword ptr [rbp - 0xb0]
    r11 = v5735;

    // 0x1416b1ddc: sub r14, rax
    r14 = t56;

    // 0x1416b1ddf: sub r14, r11
    r14 = t57;

    // 0x1416b1dec: add rbx, r14
    rbx = t58;

    // 0x1416b1df7: lea rsi, [r11 + rbx]
    rsi = v5743;

    // 0x1416b1e05: sub rdi, rax
    rdi = t59;

    // 0x1416b1e08: sub rdi, rsi
    rdi = t60;

    // 0x1416b1e15: mov r8, qword ptr [rbp - 0x40]
    r8 = v3657;

    // 0x1416b1e19: xor r8, r14
    r8 = v5797;

    // 0x1416b1e20: mov rcx, r8
    rcx = v5808;

    // 0x1416b1e27: mov r13, r8
    r13 = v5808;

    // 0x1416b1e3f: sub r13, rax
    r13 = t61;

    // 0x1416b1e42: sub r13, r11
    r13 = t62;

    // 0x1416b1e45: sub r13, rbx
    r13 = v5863;

    // 0x1416b1e48: mov r9, qword ptr [rbp - 0x88]
    r9 = v4016;

    // 0x1416b1e4f: imul rdi, r9
    rdi = v5789;

    // 0x1416b1e53: sub r13, rdi
    r13 = t63;

    // 0x1416b1e60: add rax, r13
    rax = t64;

    // 0x1416b1e66: add r15, rdx
    r15 = t65;

    // 0x1416b1e69: add r15, rsi
    r15 = t66;

    // 0x1416b1e6c: add r15, rdi
    r15 = t67;

    // 0x1416b1e79: add rdx, r15
    rdx = t68;

    // 0x1416b1e7c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3985;

    // 0x1416b1e87: add rdx, rax
    rdx = v5937;

    // 0x1416b1e8e: mov r15, qword ptr [rbp - 0x18]
    r15 = v4937;

    // 0x1416b1e92: mov rax, r15
    rax = v5970;

    // 0x1416b1e95: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4180;

    // 0x1416b1e9c: sub rax, rdx
    rax = t69;

    // 0x1416b1e9f: imul rax, qword ptr [rbp - 0xa8]
    rax = v5976;

    // 0x1416b1ea7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4258;

    // 0x1416b1eab: mov r8, rdi
    r8 = v5988;

    // 0x1416b1eae: sub r8, rdx
    r8 = t70;

    // 0x1416b1eb1: sub r8, rax
    r8 = t71;

    // 0x1416b1eb4: imul r8, r9
    r8 = v6000;

    // 0x1416b1eb8: add r8, rax
    r8 = t72;

    // 0x1416b1ebb: add rdx, r8
    rdx = t73;

    // 0x1416b1ebe: neg r8
    r8 = t74;

    // 0x1416b1ec5: add r8, rdx
    r8 = v6020;

    // 0x1416b1ed0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4193;

    // 0x1416b1ed4: lea ecx, [rdx + rax]
    rcx = t75;

    // 0x1416b1ed7: add ecx, 0x36f0d626
    rcx = t76;

    // 0x1416b1ee7: imul rax, rcx
    rax = t77;

    // 0x1416b1eeb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3330;

    // 0x1416b1eef: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4601;

    // 0x1416b1ef9: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4776;

    // 0x1416b1f00: sub rax, rbx
    rax = t78;

    // 0x1416b1f03: mov r14, qword ptr [rbp - 0x20]
    r14 = v5567;

    // 0x1416b1f07: imul rax, r14
    rax = v6091;

    // 0x1416b1f0b: sub rdx, rbx
    rdx = t79;

    // 0x1416b1f0e: sub rdx, rax
    rdx = t80;

    // 0x1416b1f11: mov r9, qword ptr [rbp - 0x110]
    r9 = v4087;

    // 0x1416b1f18: imul rdx, r9
    rdx = t81;

    // 0x1416b1f1c: mov r13, rdx
    r13 = v6123;

    // 0x1416b1f29: mov r12, qword ptr [rbp - 0x68]
    r12 = v4232;

    // 0x1416b1f2d: imul rcx, r12
    rcx = t82;

    // 0x1416b1f31: mov r10, qword ptr [rbp - 0x108]
    r10 = v4420;

    // 0x1416b1f38: sub rcx, r10
    rcx = t83;

    // 0x1416b1f3b: imul rcx, r14
    rcx = v6139;

    // 0x1416b1f3f: sub r12, r10
    r12 = t84;

    // 0x1416b1f42: sub r12, rcx
    r12 = t85;

    // 0x1416b1f45: mov rdx, r9
    rdx = v6121;

    // 0x1416b1f48: imul r12, r9
    r12 = t86;

    // 0x1416b1f4c: or rdx, r14
    rdx = t87;

    // 0x1416b1f4f: imul rsi, rdx
    rsi = t88;

    // 0x1416b1f53: add rsi, r11
    rsi = t89;

    // 0x1416b1f5a: add rax, rbx
    rax = t90;

    // 0x1416b1f5d: add r13, rax
    r13 = t91;

    // 0x1416b1f64: mov r9, qword ptr [rbp - 0x78]
    r9 = v3014;

    // 0x1416b1f68: mov rax, qword ptr [rbp - 0xf8]
    rax = v4537;

    // 0x1416b1f6f: sub r9, rax
    r9 = t92;

    // 0x1416b1f72: imul r9, rdx
    r9 = t93;

    // 0x1416b1f76: add r9, rax
    r9 = t94;

    // 0x1416b1f79: mov rax, qword ptr [rbp - 0x70]
    rax = v4219;

    // 0x1416b1f7d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4665;

    // 0x1416b1f84: sub rax, rsi
    rax = t95;

    // 0x1416b1f87: imul rax, rdx
    rax = t96;

    // 0x1416b1f8b: add rax, rsi
    rax = t97;

    // 0x1416b1f92: add r12, rcx
    r12 = t98;

    // 0x1416b1f95: add r12, r10
    r12 = t99;

    // 0x1416b1f9c: mov rax, qword ptr [rbp - 8]
    rax = v4245;

    // 0x1416b1fa0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4356;

    // 0x1416b1fa4: sub rax, rcx
    rax = t100;

    // 0x1416b1fa7: imul rax, rdx
    rax = t101;

    // 0x1416b1fab: add rax, rcx
    rax = t102;

    // 0x1416b1fb2: mov rax, rdi
    rax = v5988;

    // 0x1416b1fb5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4484;

    // 0x1416b1fbc: sub rax, rcx
    rax = t103;

    // 0x1416b1fbf: imul rax, rdx
    rax = t104;

    // 0x1416b1fc3: add rax, rcx
    rax = t105;

    // 0x1416b1fcf: mov r10, rbx
    r10 = v6089;

    // 0x1416b1fd7: mov rsi, r15
    rsi = v5970;

    // 0x1416b1fe9: mov rax, r15
    rax = v5970;

    // 0x1416b200a: mov r13, r10
    r13 = v6388;

    // 0x1416b2023: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5008;

    // 0x1416b2027: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5084;

    // 0x1416b202b: mov r12, qword ptr [rbp - 0x10]
    r12 = v5113;

    // 0x1416b2065: mov r13, qword ptr [rbp - 0x18]
    r13 = v4937;

    // 0x1416b2069: mov rsi, r13
    rsi = v6635;

    // 0x1416b2075: mov r14, qword ptr [rbp - 0x40]
    r14 = v5951;

    // 0x1416b2079: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2798;

    // 0x1416b2089: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6184;

    // 0x1416b2092: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6211;

    // 0x1416b20a3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6270;

    // 0x1416b20af: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4152;

    // 0x1416b20be: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6297;

    // 0x1416b20ca: mov rsi, qword ptr [rbp - 8]
    rsi = v6332;

    // 0x1416b20d6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6367;

    // 0x1416b2127: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4271;

    // 0x1416b212e: add rdi, rdx
    rdi = t106;

    // 0x1416b2131: add rdx, qword ptr [rbp - 0x78]
    rdx = t107;

    // 0x1416b2135: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3599;

    // 0x1416b2139: mov rax, qword ptr [rbp - 0x130]
    rax = v4107;

    // 0x1416b2140: or rax, rsi
    rax = v6884;

    // 0x1416b2143: imul rax, rdi
    rax = t108;

    // 0x1416b2147: sub rdx, rax
    rdx = t109;

    // 0x1416b214a: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v6899;

    // 0x1416b2152: add rcx, rax
    rcx = t110;

    // 0x1416b2155: sub rdi, rax
    rdi = t111;

    // 0x1416b2158: mov rax, rdi
    rax = v6919;

    // 0x1416b215b: add rcx, rdx
    rcx = t112;

    // 0x1416b215e: sub rax, rdx
    rax = t113;

    // 0x1416b2161: imul rax, qword ptr [rbp - 0x138]
    rax = v6937;

    // 0x1416b2169: add rax, rcx
    rax = t114;

    // 0x1416b2174: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4167;

    // 0x1416b217b: mov rdx, r13
    rdx = v6635;

    // 0x1416b217e: sub rcx, r13
    rcx = v6968;

    // 0x1416b218e: add rcx, qword ptr [rbp - 0x50]
    rcx = t115;

    // 0x1416b2192: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5567;

    // 0x1416b2196: imul rax, rdi
    rax = v6982;

    // 0x1416b219a: add rdx, rax
    rdx = v7000;

    // 0x1416b219d: sub rcx, rax
    rcx = t116;

    // 0x1416b21aa: add rax, rcx
    rax = t117;

    // 0x1416b21ad: imul rax, rsi
    rax = t118;

    // 0x1416b21b1: add rax, rdx
    rax = t119;

    // 0x1416b21ec: mov r9, qword ptr [rbp - 0x118]
    r9 = v4206;

    // 0x1416b2205: mov rcx, rsi
    rcx = v6884;

    // 0x1416b2208: or rcx, rdi
    rcx = t120;

    // 0x1416b2215: imul rax, rcx
    rax = t121;

    // 0x1416b2223: imul rcx, rdx
    rcx = t122;

    // 0x1416b2227: mov r8, rcx
    r8 = v7131;

    // 0x1416b2234: add rcx, r8
    rcx = t123;

    // 0x1416b2237: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v7139;

    // 0x1416b223f: sub r8, rcx
    r8 = t124;

    // 0x1416b224c: add rdx, r8
    rdx = t125;

    // 0x1416b2257: sub r8, rdx
    r8 = v7151;

    // 0x1416b2264: add rsi, r8
    rsi = t126;

    // 0x1416b2267: imul rsi, qword ptr [rbp - 0x88]
    rsi = v7183;

    // 0x1416b226f: sub r8, rsi
    r8 = t127;

    // 0x1416b227c: add rdi, r8
    rdi = t128;

    // 0x1416b2287: add rax, r9
    rax = t129;

    // 0x1416b228a: add rax, rcx
    rax = t130;

    // 0x1416b228d: add rax, rdx
    rax = v7225;

    // 0x1416b2290: add rax, rsi
    rax = t131;

    // 0x1416b2293: add rax, rdi
    rax = v7241;

    // 0x1416b22a0: add rcx, rax
    rcx = t132;

    // 0x1416b22a3: add rcx, r14
    rcx = t133;

    // 0x1416b22ad: pop rbp
    rbp = v2057;

    // 0x140470153: mov rsp, r12
    rsp = v6663;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6040;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6687;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6700;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6246;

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
    r13 = v6724;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6737;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6750;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6763;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6776;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6949;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140470163: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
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
    *(uint8_t*)0x7fff001fee77 = t141;
    *(uint8_t*)0x7fff001fee76 = t142;
    *(uint8_t*)0x7fff001fee75 = t143;
    *(uint8_t*)0x7fff001fee74 = t144;
    *(uint8_t*)0x7fff001fee73 = t145;
    *(uint8_t*)0x7fff001fee72 = t146;
    *(uint8_t*)0x7fff001fee71 = t147;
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
    *(uint8_t*)0x7fff001fee97 = t148;
    *(uint8_t*)0x7fff001fee96 = t149;
    *(uint8_t*)0x7fff001fee95 = t150;
    *(uint8_t*)0x7fff001fee94 = t151;
    *(uint8_t*)0x7fff001fee93 = t152;
    *(uint8_t*)0x7fff001fee92 = t153;
    *(uint8_t*)0x7fff001fee91 = t154;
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
    *(uint8_t*)0x7fff001feecf = t155;
    *(uint8_t*)0x7fff001feece = t156;
    *(uint8_t*)0x7fff001feecd = t157;
    *(uint8_t*)0x7fff001feecc = t158;
    *(uint8_t*)0x7fff001feecb = t159;
    *(uint8_t*)0x7fff001feeca = t160;
    *(uint8_t*)0x7fff001feec9 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001fef2f = t169;
    *(uint8_t*)0x7fff001fef2e = t170;
    *(uint8_t*)0x7fff001fef2d = t171;
    *(uint8_t*)0x7fff001fef2c = t172;
    *(uint8_t*)0x7fff001fef2b = t173;
    *(uint8_t*)0x7fff001fef2a = t174;
    *(uint8_t*)0x7fff001fef29 = t175;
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
    *(uint8_t*)0x7fff001fef3f = t176;
    *(uint8_t*)0x7fff001fef3e = t177;
    *(uint8_t*)0x7fff001fef3d = t178;
    *(uint8_t*)0x7fff001fef3c = t179;
    *(uint8_t*)0x7fff001fef3b = t180;
    *(uint8_t*)0x7fff001fef3a = t181;
    *(uint8_t*)0x7fff001fef39 = t182;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t183;
    *(uint8_t*)0x7fff001fef46 = t184;
    *(uint8_t*)0x7fff001fef45 = t185;
    *(uint8_t*)0x7fff001fef44 = t186;
    *(uint8_t*)0x7fff001fef43 = t187;
    *(uint8_t*)0x7fff001fef42 = t188;
    *(uint8_t*)0x7fff001fef41 = t189;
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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef97 = t197;
    *(uint8_t*)0x7fff001fef96 = t198;
    *(uint8_t*)0x7fff001fef95 = t199;
    *(uint8_t*)0x7fff001fef94 = t200;
    *(uint8_t*)0x7fff001fef93 = t201;
    *(uint8_t*)0x7fff001fef92 = t202;
    *(uint8_t*)0x7fff001fef91 = t203;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t204;
    *(uint8_t*)0x7fff001fef9e = t205;
    *(uint8_t*)0x7fff001fef9d = t206;
    *(uint8_t*)0x7fff001fef9c = t207;
    *(uint8_t*)0x7fff001fef9b = t208;
    *(uint8_t*)0x7fff001fef9a = t209;
    *(uint8_t*)0x7fff001fef99 = t210;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t211;
    *(uint8_t*)0x7fff001fefb6 = t212;
    *(uint8_t*)0x7fff001fefb5 = t213;
    *(uint8_t*)0x7fff001fefb4 = t214;
    *(uint8_t*)0x7fff001fefb3 = t215;
    *(uint8_t*)0x7fff001fefb2 = t216;
    *(uint8_t*)0x7fff001fefb1 = t217;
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

    // 0x14041e9de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14149ae26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14149ae37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416b13b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416b13f3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x41a5776fdc84be9d;

    // 0x1416b1406: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x41a5776fdc84be9e;

    // 0x1416b141a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1416b143b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2842;

    // 0x1416b1445: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x1416b1463: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2942;

    // 0x1416b1473: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2c50d5f44c03fe7c;

    // 0x1416b1488: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x11c181a0471e99ea;

    // 0x1416b148e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2999;

    // 0x1416b14fd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t218;
    *(uint8_t*)0x7fff001fedbe = t219;
    *(uint8_t*)0x7fff001fedbd = t220;
    *(uint8_t*)0x7fff001fedbc = t221;
    *(uint8_t*)0x7fff001fedbb = t222;
    *(uint8_t*)0x7fff001fedba = t223;
    *(uint8_t*)0x7fff001fedb9 = t224;
    *(uint64_t*)0x7fff001fedb8 = v3014;

    // 0x1416b1530: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t225;
    *(uint8_t*)0x7fff001fede6 = t226;
    *(uint8_t*)0x7fff001fede5 = t227;
    *(uint8_t*)0x7fff001fede4 = t228;
    *(uint8_t*)0x7fff001fede3 = t229;
    *(uint8_t*)0x7fff001fede2 = t230;
    *(uint8_t*)0x7fff001fede1 = t231;
    *(uint64_t*)0x7fff001fede0 = v3112;

    // 0x1416b158b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2798;

    // 0x1416b1601: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3330;

    // 0x1416b1680: and eax, r13d
    *(bytes<0>*)<sym> = t232;

    // 0x1416b1683: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t233;
    *(uint8_t*)0x7fff001fedb6 = t234;
    *(uint8_t*)0x7fff001fedb5 = t235;
    *(uint8_t*)0x7fff001fedb4 = t236;
    *(uint8_t*)0x7fff001fedb3 = t237;
    *(uint8_t*)0x7fff001fedb2 = t238;
    *(uint8_t*)0x7fff001fedb1 = t239;
    *(uint64_t*)0x7fff001fedb0 = v3599;

    // 0x1416b168a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2980;

    // 0x1416b170e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3657;

    // 0x1416b1741: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x42;
    *(uint8_t*)0x7fff001fed36 = 0x74;
    *(uint8_t*)0x7fff001fed35 = 0xfd;
    *(uint8_t*)0x7fff001fed34 = 0x7b;
    *(uint8_t*)0x7fff001fed33 = 0x98;
    *(uint8_t*)0x7fff001fed32 = 0x1d;
    *(uint8_t*)0x7fff001fed31 = 0xaf;
    *(uint64_t*)0x7fff001fed30 = v3746;

    // 0x1416b175b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3866;

    // 0x1416b17ab: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e4ff63fd749b262;

    // 0x1416b17be: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3985;

    // 0x1416b17d1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4016;

    // 0x1416b17db: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4029;

    // 0x1416b17e6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4047;

    // 0x1416b17f0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4060;

    // 0x1416b1801: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t240;
    *(uint8_t*)0x7fff001fed26 = t241;
    *(uint8_t*)0x7fff001fed25 = t242;
    *(uint8_t*)0x7fff001fed24 = t243;
    *(uint8_t*)0x7fff001fed23 = t244;
    *(uint8_t*)0x7fff001fed22 = t245;
    *(uint8_t*)0x7fff001fed21 = t246;
    *(uint64_t*)0x7fff001fed20 = v4087;

    // 0x1416b180e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4107;

    // 0x1416b1845: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t247;
    *(uint8_t*)0x7fff001fed16 = t248;
    *(uint8_t*)0x7fff001fed15 = t249;
    *(uint8_t*)0x7fff001fed14 = t250;
    *(uint8_t*)0x7fff001fed13 = t251;
    *(uint8_t*)0x7fff001fed12 = t252;
    *(uint8_t*)0x7fff001fed11 = t253;
    *(uint64_t*)0x7fff001fed10 = v4152;

    // 0x1416b184f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x25;
    *(uint8_t*)0x7fff001fed9e = 0xe9;
    *(uint8_t*)0x7fff001fed9d = 0x7e;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x6a;
    *(uint8_t*)0x7fff001fed99 = 0xec;
    *(uint64_t*)0x7fff001fed98 = v4167;

    // 0x1416b185a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t254;
    *(uint8_t*)0x7fff001fed46 = t255;
    *(uint8_t*)0x7fff001fed45 = t256;
    *(uint8_t*)0x7fff001fed44 = t257;
    *(uint8_t*)0x7fff001fed43 = t258;
    *(uint8_t*)0x7fff001fed42 = t259;
    *(uint8_t*)0x7fff001fed41 = t260;
    *(uint64_t*)0x7fff001fed40 = v4180;

    // 0x1416b1865: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t261;
    *(uint8_t*)0x7fff001fedd6 = t262;
    *(uint8_t*)0x7fff001fedd5 = t263;
    *(uint8_t*)0x7fff001fedd4 = t264;
    *(uint8_t*)0x7fff001fedd3 = t265;
    *(uint8_t*)0x7fff001fedd2 = t266;
    *(uint8_t*)0x7fff001fedd1 = t267;
    *(uint64_t*)0x7fff001fedd0 = v4193;

    // 0x1416b1870: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4206;

    // 0x1416b187e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t268;
    *(uint8_t*)0x7fff001fedc6 = t269;
    *(uint8_t*)0x7fff001fedc5 = t270;
    *(uint8_t*)0x7fff001fedc4 = t271;
    *(uint8_t*)0x7fff001fedc3 = t272;
    *(uint8_t*)0x7fff001fedc2 = t273;
    *(uint8_t*)0x7fff001fedc1 = t274;
    *(uint64_t*)0x7fff001fedc0 = v4219;

    // 0x1416b1889: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t275;
    *(uint8_t*)0x7fff001fedce = t276;
    *(uint8_t*)0x7fff001fedcd = t277;
    *(uint8_t*)0x7fff001fedcc = t278;
    *(uint8_t*)0x7fff001fedcb = t279;
    *(uint8_t*)0x7fff001fedca = t280;
    *(uint8_t*)0x7fff001fedc9 = t281;
    *(uint64_t*)0x7fff001fedc8 = v4232;

    // 0x1416b1894: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t282;
    *(uint8_t*)0x7fff001fee2e = t283;
    *(uint8_t*)0x7fff001fee2d = t284;
    *(uint8_t*)0x7fff001fee2c = t285;
    *(uint8_t*)0x7fff001fee2b = t286;
    *(uint8_t*)0x7fff001fee2a = t287;
    *(uint8_t*)0x7fff001fee29 = t288;
    *(uint64_t*)0x7fff001fee28 = v4245;

    // 0x1416b189f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t289;
    *(uint8_t*)0x7fff001fedde = t290;
    *(uint8_t*)0x7fff001feddd = t291;
    *(uint8_t*)0x7fff001feddc = t292;
    *(uint8_t*)0x7fff001feddb = t293;
    *(uint8_t*)0x7fff001fedda = t294;
    *(uint8_t*)0x7fff001fedd9 = t295;
    *(uint64_t*)0x7fff001fedd8 = v4258;

    // 0x1416b18aa: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t296;
    *(uint8_t*)0x7fff001fed0e = t297;
    *(uint8_t*)0x7fff001fed0d = t298;
    *(uint8_t*)0x7fff001fed0c = t299;
    *(uint8_t*)0x7fff001fed0b = t300;
    *(uint8_t*)0x7fff001fed0a = t301;
    *(uint8_t*)0x7fff001fed09 = t302;
    *(uint64_t*)0x7fff001fed08 = v4271;

    // 0x1416b18c3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xc7;
    *(uint8_t*)0x7fff001fecf6 = 0x63;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0x9e;
    *(uint8_t*)0x7fff001fecf3 = 0x93;
    *(uint8_t*)0x7fff001fecf2 = 0x83;
    *(uint8_t*)0x7fff001fecf1 = 0xca;
    *(uint64_t*)0x7fff001fecf0 = v4288;

    // 0x1416b1907: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xc7;
    *(uint8_t*)0x7fff001fedee = 0x63;
    *(uint8_t*)0x7fff001feded = 0xc7;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0x93;
    *(uint8_t*)0x7fff001fedea = 0x83;
    *(uint8_t*)0x7fff001fede9 = 0xca;
    *(uint64_t*)0x7fff001fede8 = v4356;

    // 0x1416b1943: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xc7;
    *(uint8_t*)0x7fff001fed2e = 0x63;
    *(uint8_t*)0x7fff001fed2d = 0xc7;
    *(uint8_t*)0x7fff001fed2c = 0x9e;
    *(uint8_t*)0x7fff001fed2b = 0x93;
    *(uint8_t*)0x7fff001fed2a = 0x83;
    *(uint8_t*)0x7fff001fed29 = 0xca;
    *(uint64_t*)0x7fff001fed28 = v4420;

    // 0x1416b19ba: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc7;
    *(uint8_t*)0x7fff001fed3e = 0x63;
    *(uint8_t*)0x7fff001fed3d = 0xc7;
    *(uint8_t*)0x7fff001fed3c = 0x9e;
    *(uint8_t*)0x7fff001fed3b = 0x93;
    *(uint8_t*)0x7fff001fed3a = 0x83;
    *(uint8_t*)0x7fff001fed39 = 0xca;
    *(uint64_t*)0x7fff001fed38 = v4537;

    // 0x1416b19f9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xc7;
    *(uint8_t*)0x7fff001fed56 = 0x63;
    *(uint8_t*)0x7fff001fed55 = 0xc7;
    *(uint8_t*)0x7fff001fed54 = 0x9e;
    *(uint8_t*)0x7fff001fed53 = 0x93;
    *(uint8_t*)0x7fff001fed52 = 0x83;
    *(uint8_t*)0x7fff001fed51 = 0xca;
    *(uint64_t*)0x7fff001fed50 = v4601;

    // 0x1416b1a38: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc7;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0xc7;
    *(uint8_t*)0x7fff001fed4c = 0x9e;
    *(uint8_t*)0x7fff001fed4b = 0x93;
    *(uint8_t*)0x7fff001fed4a = 0x83;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v4665;

    // 0x1416b1a9f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0xc7;
    *(uint8_t*)0x7fff001fed5c = 0x9e;
    *(uint8_t*)0x7fff001fed5b = 0x93;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0xca;
    *(uint64_t*)0x7fff001fed58 = v4776;

    // 0x1416b1b3a: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4937;

    // 0x1416b1b7c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x2c;
    *(uint8_t*)0x7fff001fedfe = 0x83;
    *(uint8_t*)0x7fff001fedfd = 0x57;
    *(uint8_t*)0x7fff001fedfc = 0xcf;
    *(uint8_t*)0x7fff001fedfb = 0xe3;
    *(uint8_t*)0x7fff001fedfa = 0x4b;
    *(uint8_t*)0x7fff001fedf9 = 0x35;
    *(uint64_t*)0x7fff001fedf8 = v5008;

    // 0x1416b1bba: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xd3;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0x28;
    *(uint8_t*)0x7fff001fee04 = 0x2f;
    *(uint8_t*)0x7fff001fee03 = 0x1c;
    *(uint8_t*)0x7fff001fee02 = 0xd4;
    *(uint8_t*)0x7fff001fee01 = 0xba;
    *(uint64_t*)0x7fff001fee00 = v5084;

    // 0x1416b1bd2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5113;

    // 0x1416b1c87: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xc7;
    *(uint8_t*)0x7fff001fed6e = 0x63;
    *(uint8_t*)0x7fff001fed6d = 0xc7;
    *(uint8_t*)0x7fff001fed6c = 0x9e;
    *(uint8_t*)0x7fff001fed6b = 0x93;
    *(uint8_t*)0x7fff001fed6a = 0x83;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v4484;

    // 0x1416b1cfe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4966147150084258;

    // 0x1416b1d3b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t303;
    *(uint8_t*)0x7fff001fede6 = t304;
    *(uint8_t*)0x7fff001fede5 = t305;
    *(uint8_t*)0x7fff001fede4 = t306;
    *(uint8_t*)0x7fff001fede3 = t307;
    *(uint8_t*)0x7fff001fede2 = t308;
    *(uint8_t*)0x7fff001fede1 = t309;
    *(uint64_t*)0x7fff001fede0 = v5549;

    // 0x1416b1d42: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5567;

    // 0x1416b1d49: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0x67;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x5e;
    *(uint8_t*)0x7fff001fed73 = 0x8;
    *(uint8_t*)0x7fff001fed72 = 0x45;
    *(uint8_t*)0x7fff001fed71 = 0x33;
    *(uint64_t*)0x7fff001fed70 = v4807;

    // 0x1416b1d73: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x25;
    *(uint8_t*)0x7fff001fed66 = 0xe9;
    *(uint8_t*)0x7fff001fed65 = 0x7e;
    *(uint8_t*)0x7fff001fed64 = 0x66;
    *(uint8_t*)0x7fff001fed63 = 0xe5;
    *(uint8_t*)0x7fff001fed62 = 0x6a;
    *(uint8_t*)0x7fff001fed61 = 0xec;
    *(uint64_t*)0x7fff001fed60 = v5622;

    // 0x1416b1e8a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t310;
    *(uint8_t*)0x7fff001fedf6 = t311;
    *(uint8_t*)0x7fff001fedf5 = t312;
    *(uint8_t*)0x7fff001fedf4 = t313;
    *(uint8_t*)0x7fff001fedf3 = t314;
    *(uint8_t*)0x7fff001fedf2 = t315;
    *(uint8_t*)0x7fff001fedf1 = t316;
    *(uint64_t*)0x7fff001fedf0 = v5951;

    // 0x1416b1ed4: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t317;

    // 0x1416b1ed7: add ecx, 0x36f0d626
    *(bytes<0>*)<sym> = t318;

    // 0x1416b1f56: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t319;
    *(uint8_t*)0x7fff001fee0e = t320;
    *(uint8_t*)0x7fff001fee0d = t321;
    *(uint8_t*)0x7fff001fee0c = t322;
    *(uint8_t*)0x7fff001fee0b = t323;
    *(uint8_t*)0x7fff001fee0a = t324;
    *(uint8_t*)0x7fff001fee09 = t325;
    *(uint64_t*)0x7fff001fee08 = v6184;

    // 0x1416b1f60: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v6211;

    // 0x1416b1f8e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t333;
    *(uint8_t*)0x7fff001fedc6 = t334;
    *(uint8_t*)0x7fff001fedc5 = t335;
    *(uint8_t*)0x7fff001fedc4 = t336;
    *(uint8_t*)0x7fff001fedc3 = t337;
    *(uint8_t*)0x7fff001fedc2 = t338;
    *(uint8_t*)0x7fff001fedc1 = t339;
    *(uint64_t*)0x7fff001fedc0 = v6270;

    // 0x1416b1f98: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v6297;

    // 0x1416b1fae: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t347;
    *(uint8_t*)0x7fff001fee2e = t348;
    *(uint8_t*)0x7fff001fee2d = t349;
    *(uint8_t*)0x7fff001fee2c = t350;
    *(uint8_t*)0x7fff001fee2b = t351;
    *(uint8_t*)0x7fff001fee2a = t352;
    *(uint8_t*)0x7fff001fee29 = t353;
    *(uint64_t*)0x7fff001fee28 = v6332;

    // 0x1416b1fc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t354;
    *(uint8_t*)0x7fff001fedde = t355;
    *(uint8_t*)0x7fff001feddd = t356;
    *(uint8_t*)0x7fff001feddc = t357;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v6367;

    // 0x1416b1ff3: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b201d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b202f: mov qword ptr [rdx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6537;

    // 0x1416b2035: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b2073: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b2080: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t361;
    *(uint8_t*)0x7fff001fee46 = t362;
    *(uint8_t*)0x7fff001fee45 = t363;
    *(uint8_t*)0x7fff001fee44 = t364;
    *(uint8_t*)0x7fff001fee43 = t365;
    *(uint8_t*)0x7fff001fee42 = t366;
    *(uint8_t*)0x7fff001fee41 = t367;
    *(uint64_t*)0x7fff001fee40 = v6661;

    // 0x1416b2084: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
    *(uint64_t*)0x7fff001fee48 = v6040;

    // 0x1416b208d: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t375;
    *(uint8_t*)0x7fff001fee8e = t376;
    *(uint8_t*)0x7fff001fee8d = t377;
    *(uint8_t*)0x7fff001fee8c = t378;
    *(uint8_t*)0x7fff001fee8b = t379;
    *(uint8_t*)0x7fff001fee8a = t380;
    *(uint8_t*)0x7fff001fee89 = t381;
    *(uint64_t*)0x7fff001fee88 = v6687;

    // 0x1416b2096: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t382;
    *(uint8_t*)0x7fff001fee96 = t383;
    *(uint8_t*)0x7fff001fee95 = t384;
    *(uint8_t*)0x7fff001fee94 = t385;
    *(uint8_t*)0x7fff001fee93 = t386;
    *(uint8_t*)0x7fff001fee92 = t387;
    *(uint8_t*)0x7fff001fee91 = t388;
    *(uint64_t*)0x7fff001fee90 = v6700;

    // 0x1416b209b: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t389;
    *(uint8_t*)0x7fff001feece = t390;
    *(uint8_t*)0x7fff001feecd = t391;
    *(uint8_t*)0x7fff001feecc = t392;
    *(uint8_t*)0x7fff001feecb = t393;
    *(uint8_t*)0x7fff001feeca = t394;
    *(uint8_t*)0x7fff001feec9 = t395;
    *(uint64_t*)0x7fff001feec8 = v6246;

    // 0x1416b20a7: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v6724;

    // 0x1416b20b6: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
    *(uint64_t*)0x7fff001fef40 = v6737;

    // 0x1416b20c2: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
    *(uint64_t*)0x7fff001fef60 = v6750;

    // 0x1416b20ce: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v6763;

    // 0x1416b20da: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
    *(uint64_t*)0x7fff001fef98 = v6776;

    // 0x1416b20eb: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b216c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v6949;

    // 0x1416b21b4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t438;
    *(uint8_t*)0x7fff001fefde = t439;
    *(uint8_t*)0x7fff001fefdd = t440;
    *(uint8_t*)0x7fff001fefdc = t441;
    *(uint8_t*)0x7fff001fefdb = t442;
    *(uint8_t*)0x7fff001fefda = t443;
    *(uint8_t*)0x7fff001fefd9 = t444;
    *(uint64_t*)0x7fff001fefd8 = v7034;

    // 0x1416b21da: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xf8;
    *(uint8_t*)0x7fff001fefe6 = 0x54;
    *(uint8_t*)0x7fff001fefe5 = 0x8;
    *(uint8_t*)0x7fff001fefe4 = 0xa0;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0x9c;
    *(uint8_t*)0x7fff001fefe1 = 0x33;
    *(uint64_t*)0x7fff001fefe0 = v7064;

    // 0x1416b21fd: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xa0;
    *(uint64_t*)0x7fff001fefe8 = v7095;

    // 0x140470156: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x14047015b;

    // 0x140470163: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x140470167;

    // 0x17cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
