# Devirtualized pseudocode — chain driver_14044b3fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044b3fb` |
| seed | `0x7d2888d5bc94e274` |
| insns_emulated | `3861` |
| expected_insns | `1210` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22c6bbec4efc39f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1147 |
| raw mem_writes | 6300 |
| stmts after lifting | 2353 |
| constant-only writes before fold | 1406 |
| constant-only writes after fold  | 1406 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 857 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x22c6bbec4efc25bf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x22c6bbec4efc39fb
```

## CSE common sub-expressions

```
    t1 = (v3288 ^ v3286)
    t2 = (v3290 * v3286)
    t3 = (v3301 >> 0x3c)
    t4 = (v3310 >> 0x20)
    t5 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
    t6 = (v3328 ^ v3326)
    t7 = (v3330 * v3326)
    t8 = (v3341 >> 0x3c)
    t9 = (v3350 >> 0x20)
   t10 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t11 = (v3319 ^ v3297)
   t12 = (v3366 * v3286)
   t13 = (v3359 ^ v3337)
   t14 = (v3377 * v3326)
   t15 = (v3384 ^ v3373)
   t16 = (v3395 ^ v3388)
   t17 = (v3417 ^ v3404)
   t18 = (v3419 * v3404)
   t19 = (v3430 >> 0x3c)
   t20 = (v3439 >> 0x20)
   t21 = (v3441 >> (zext<64>(extract<7:0>(v3432)) & 0x3f))
   t22 = (v3448 ^ v3426)
   t23 = (v3455 * v3404)
   t24 = (v3462 ^ v3373)
   t25 = (v3484 ^ v3466)
   t26 = (v3495 ^ v3493)
   t27 = (v3497 * v3493)
   t28 = (v3508 >> 0x3c)
   t29 = (v3517 >> 0x20)
   t30 = (v3519 >> (zext<64>(extract<7:0>(v3510)) & 0x3f))
   t31 = (v3486 | v3397)
   t32 = (v3526 ^ v3504)
   t33 = (v3540 * v3493)
   t34 = (v3547 ^ v3373)
   t35 = (v3558 ^ v3551)
   t36 = (v3560 | v3533)
   t37 = concat(0x0, ((v3612 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3673)
   t39 = (v3674 | v3587)
   t40 = (v3665 * v3692)
   t41 = (v3710 + v3647)
   t42 = (v3733 - v3714)
   t43 = (v3754 + v3735)
   t44 = (v6030 ^ v6026)
   t45 = (v6032 * v6026)
   t46 = (v6043 >> 0x3c)
   t47 = (v6052 >> 0x20)
   t48 = (v6054 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
   t49 = (v6061 ^ v6039)
   t50 = (v6086 * v6026)
   t51 = (v6093 ^ v3373)
   t52 = (v6104 - v6135)
   t53 = (v6151 + v6143)
   t54 = (v6153 * v3674)
   t55 = (v6161 + v6135)
   t56 = (v6255 - v6165)
   t57 = (v6233 - v6165)
   t58 = (v6300 ^ v6298)
   t59 = (v6302 * v6298)
   t60 = (v6313 >> 0x3c)
   t61 = (v6322 >> 0x20)
   t62 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
   t63 = (v6338 + v6290)
   t64 = (v6331 ^ v6309)
   t65 = (v6348 * v6298)
   t66 = (v6361 ^ v6359)
   t67 = (v6363 * v6359)
   t68 = (v6374 >> 0x3c)
   t69 = (v6383 >> 0x20)
   t70 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t71 = (v6392 ^ v6370)
   t72 = (v6399 * v6359)
   t73 = (v6406 ^ v6355)
   t74 = (v6417 ^ v6410)
   t75 = (v6428 ^ v6426)
   t76 = (v6430 * v6426)
   t77 = (v6441 >> 0x3c)
   t78 = (v6450 >> 0x20)
   t79 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t80 = (v6459 ^ v6437)
   t81 = (v6466 * v6426)
   t82 = (v6473 ^ v6355)
   t83 = (v6484 ^ v6477)
   t84 = (v6495 ^ v6493)
   t85 = (v6497 * v6493)
   t86 = (v6508 >> 0x3c)
   t87 = (v6504 >> 0x20)
   t88 = (v6519 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
   t89 = (v6486 | v6419)
   t90 = (v6526 ^ v6510)
   t91 = (v6540 * v6493)
   t92 = (v6547 ^ v6355)
   t93 = (v6558 ^ v6551)
   t94 = (v6560 | v6533)
   t95 = concat(0x0, ((v6572 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6584)
   t97 = (v6707 - v6165)
   t98 = (v6733 + v6725)
   t99 = (v6165 + v3775)
  t100 = (v6767 + v6759)
  t101 = (v7264 + v3735)
  t102 = (v7329 + v7321)
  t103 = (v7392 - v7390)
  t104 = (v7422 * v7394)
  t105 = (v7433 * v7435)
  t106 = (v7487 * v7402)
  t107 = (v7514 - v7510)
  t108 = (v7475 + v7516)
  t109 = (v7429 + v7390)
  t110 = concat(extract<63:8>(v7968), 0x0)
  t111 = -(v8084)
  t112 = (v8074 - v8100)
  t113 = (v8157 * v8159)
  t114 = (v8199 - v8203)
  t115 = (v8255 + v8205)
  t116 = (v8343 - v8203)
  t117 = (v8369 + v8361)
  t118 = (v8413 - v8417)
  t119 = (v8427 + v8419)
  t120 = (v8446 - v8417)
  t121 = (v8470 + v8462)
  t122 = (v8532 * v8524)
  t123 = (v8538 - v8534)
  t124 = (v8554 + v8546)
  t125 = (v8524 - v8534)
  t126 = (v8623 - v8621)
  t127 = (v8633 + v8625)
  t128 = (v8635 * v8643)
  t129 = (v8645 + v8621)
  t130 = (v8657 - v8649)
  t131 = (v8667 + v8659)
  t132 = (v8681 - v8649)
  t133 = (v8701 + v8699)
  t134 = (v8649 + v3775)
  t135 = (v8731 + v8723)
  t136 = (v8796 * v8643)
  t137 = (v8788 - v8804)
  t138 = (v8816 + v8808)
  t139 = (v8838 + v8830)
  t140 = (v8860 + v8804)
  t141 = (v8892 + v8884)
  t142 = (v8894 + v6781)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v3284)
  t228 = extract<55:48>(v3284)
  t229 = extract<47:40>(v3284)
  t230 = extract<39:32>(v3284)
  t231 = extract<31:24>(v3284)
  t232 = extract<23:16>(v3284)
  t233 = extract<15:8>(v3284)
  t234 = extract<63:56>(v3373)
  t235 = extract<55:48>(v3373)
  t236 = extract<47:40>(v3373)
  t237 = extract<39:32>(v3373)
  t238 = extract<31:24>(v3373)
  t239 = extract<23:16>(v3373)
  t240 = extract<15:8>(v3373)
  t241 = (extract<31:0>(v3614) & 0x1)
  t242 = extract<63:56>(v3674)
  t243 = extract<55:48>(v3674)
  t244 = extract<47:40>(v3674)
  t245 = extract<39:32>(v3674)
  t246 = extract<31:24>(v3673)
  t247 = extract<23:16>(v3673)
  t248 = extract<15:8>(v3673)
  t249 = extract<63:56>(v3692)
  t250 = extract<55:48>(v3692)
  t251 = extract<47:40>(v3692)
  t252 = extract<39:32>(v3692)
  t253 = extract<31:24>(v3692)
  t254 = extract<23:16>(v3692)
  t255 = extract<15:8>(v3692)
  t256 = extract<63:56>(v3714)
  t257 = extract<55:48>(v3714)
  t258 = extract<47:40>(v3714)
  t259 = extract<39:32>(v3714)
  t260 = extract<31:24>(v3714)
  t261 = extract<23:16>(v3714)
  t262 = extract<15:8>(v3714)
  t263 = extract<63:56>(v3735)
  t264 = extract<55:48>(v3735)
  t265 = extract<47:40>(v3735)
  t266 = extract<39:32>(v3735)
  t267 = extract<31:24>(v3735)
  t268 = extract<23:16>(v3735)
  t269 = extract<15:8>(v3735)
  t270 = extract<63:56>(v3756)
  t271 = extract<55:48>(v3756)
  t272 = extract<47:40>(v3756)
  t273 = extract<39:32>(v3756)
  t274 = extract<31:24>(v3756)
  t275 = extract<23:16>(v3756)
  t276 = extract<15:8>(v3756)
  t277 = extract<63:56>(v3788)
  t278 = extract<55:48>(v3788)
  t279 = extract<47:40>(v3788)
  t280 = extract<39:32>(v3788)
  t281 = extract<31:24>(v3788)
  t282 = extract<23:16>(v3788)
  t283 = extract<15:8>(v3788)
  t284 = extract<63:56>(v3801)
  t285 = extract<55:48>(v3801)
  t286 = extract<47:40>(v3801)
  t287 = extract<39:32>(v3801)
  t288 = extract<31:24>(v3801)
  t289 = extract<23:16>(v3801)
  t290 = extract<15:8>(v3801)
  t291 = extract<63:56>(v3827)
  t292 = extract<55:48>(v3827)
  t293 = extract<47:40>(v3827)
  t294 = extract<39:32>(v3827)
  t295 = extract<31:24>(v3827)
  t296 = extract<23:16>(v3827)
  t297 = extract<15:8>(v3827)
  t298 = extract<63:56>(v3840)
  t299 = extract<55:48>(v3840)
  t300 = extract<47:40>(v3840)
  t301 = extract<39:32>(v3840)
  t302 = extract<31:24>(v3840)
  t303 = extract<23:16>(v3840)
  t304 = extract<15:8>(v3840)
  t305 = extract<63:56>(v3853)
  t306 = extract<55:48>(v3853)
  t307 = extract<47:40>(v3853)
  t308 = extract<39:32>(v3853)
  t309 = extract<31:24>(v3853)
  t310 = extract<23:16>(v3853)
  t311 = extract<15:8>(v3853)
  t312 = extract<63:56>(v3866)
  t313 = extract<55:48>(v3866)
  t314 = extract<47:40>(v3866)
  t315 = extract<39:32>(v3866)
  t316 = extract<31:24>(v3866)
  t317 = extract<23:16>(v3866)
  t318 = extract<15:8>(v3866)
  t319 = extract<63:56>(v6097)
  t320 = extract<55:48>(v6097)
  t321 = extract<47:40>(v6097)
  t322 = extract<39:32>(v6097)
  t323 = extract<31:24>(v6097)
  t324 = extract<23:16>(v6097)
  t325 = extract<15:8>(v6097)
  t326 = extract<31:0>(v6582)
  t327 = extract<63:56>(v6781)
  t328 = extract<55:48>(v6781)
  t329 = extract<47:40>(v6781)
  t330 = extract<39:32>(v6781)
  t331 = extract<31:24>(v6781)
  t332 = extract<23:16>(v6781)
  t333 = extract<15:8>(v6781)
  t334 = extract<63:56>(v7371)
  t335 = extract<55:48>(v7371)
  t336 = extract<47:40>(v7371)
  t337 = extract<39:32>(v7371)
  t338 = extract<31:24>(v7371)
  t339 = extract<23:16>(v7371)
  t340 = extract<15:8>(v7371)
  t341 = extract<63:56>(v7445)
  t342 = extract<55:48>(v7445)
  t343 = extract<47:40>(v7445)
  t344 = extract<39:32>(v7445)
  t345 = extract<31:24>(v7445)
  t346 = extract<23:16>(v7445)
  t347 = extract<15:8>(v7445)
  t348 = extract<63:56>(v7495)
  t349 = extract<55:48>(v7495)
  t350 = extract<47:40>(v7495)
  t351 = extract<39:32>(v7495)
  t352 = extract<31:24>(v7495)
  t353 = extract<23:16>(v7495)
  t354 = extract<15:8>(v7495)
  t355 = extract<63:56>(v7672)
  t356 = extract<55:48>(v7672)
  t357 = extract<47:40>(v7672)
  t358 = extract<39:32>(v7672)
  t359 = extract<31:24>(v7672)
  t360 = extract<23:16>(v7672)
  t361 = extract<15:8>(v7672)
  t362 = extract<63:56>(v7955)
  t363 = extract<55:48>(v7955)
  t364 = extract<47:40>(v7955)
  t365 = extract<39:32>(v7955)
  t366 = extract<31:24>(v7955)
  t367 = extract<23:16>(v7955)
  t368 = extract<15:8>(v7955)
  t369 = extract<63:56>(v7968)
  t370 = extract<55:48>(v7968)
  t371 = extract<47:40>(v7968)
  t372 = extract<39:32>(v7968)
  t373 = extract<31:24>(v7968)
  t374 = extract<23:16>(v7968)
  t375 = extract<15:8>(v7968)
  t376 = extract<63:56>(v7660)
  t377 = extract<55:48>(v7660)
  t378 = extract<47:40>(v7660)
  t379 = extract<39:32>(v7660)
  t380 = extract<31:24>(v7660)
  t381 = extract<23:16>(v7660)
  t382 = extract<15:8>(v7660)
  t383 = extract<63:56>(v7994)
  t384 = extract<55:48>(v7994)
  t385 = extract<47:40>(v7994)
  t386 = extract<39:32>(v7994)
  t387 = extract<31:24>(v7994)
  t388 = extract<23:16>(v7994)
  t389 = extract<15:8>(v7994)
  t390 = extract<63:56>(v8138)
  t391 = extract<55:48>(v8138)
  t392 = extract<47:40>(v8138)
  t393 = extract<39:32>(v8138)
  t394 = extract<31:24>(v8138)
  t395 = extract<23:16>(v8138)
  t396 = extract<15:8>(v8138)
  t397 = extract<63:56>(v8169)
  t398 = extract<55:48>(v8169)
  t399 = extract<47:40>(v8169)
  t400 = extract<39:32>(v8169)
  t401 = extract<31:24>(v8169)
  t402 = extract<23:16>(v8169)
  t403 = extract<15:8>(v8169)
  t404 = extract<63:56>(v8383)
  t405 = extract<55:48>(v8383)
  t406 = extract<47:40>(v8383)
  t407 = extract<39:32>(v8383)
  t408 = extract<31:24>(v8383)
  t409 = extract<23:16>(v8383)
  t410 = extract<15:8>(v8383)
  t411 = extract<63:56>(v8492)
  t412 = extract<55:48>(v8492)
  t413 = extract<47:40>(v8492)
  t414 = extract<39:32>(v8492)
  t415 = extract<31:24>(v8492)
  t416 = extract<23:16>(v8492)
  t417 = extract<15:8>(v8492)
  t418 = extract<63:56>(v8602)
  t419 = extract<55:48>(v8602)
  t420 = extract<47:40>(v8602)
  t421 = extract<39:32>(v8602)
  t422 = extract<31:24>(v8602)
  t423 = extract<23:16>(v8602)
  t424 = extract<15:8>(v8602)
  t425 = extract<63:56>(v8741)
  t426 = extract<55:48>(v8741)
  t427 = extract<47:40>(v8741)
  t428 = extract<39:32>(v8741)
  t429 = extract<31:24>(v8741)
  t430 = extract<23:16>(v8741)
  t431 = extract<15:8>(v8741)
  t432 = extract<7:0>(v8970)
  t433 = (0x2 * extract<7:0>(v8970))
  t434 = (0x3 * extract<7:0>(v8970))
  t435 = (0x4 * extract<7:0>(v8970))
  t436 = (0x5 * extract<7:0>(v8970))
  t437 = (0x6 * extract<7:0>(v8970))
  t438 = (0x7 * extract<7:0>(v8970))
  t439 = (0x8 * extract<7:0>(v8970))
  t440 = (0x9 * extract<7:0>(v8970))
  t441 = (0xa * extract<7:0>(v8970))
  t442 = (0xb * extract<7:0>(v8970))
  t443 = (0xc * extract<7:0>(v8970))
  t444 = (0xd * extract<7:0>(v8970))
  t445 = (0xe * extract<7:0>(v8970))
  t446 = (0xf * extract<7:0>(v8970))
  t447 = (0x10 * extract<7:0>(v8970))
  t448 = (0x11 * extract<7:0>(v8970))
  t449 = (0x12 * extract<7:0>(v8970))
  t450 = (0x13 * extract<7:0>(v8970))
  t451 = (0x14 * extract<7:0>(v8970))
  t452 = (0x15 * extract<7:0>(v8970))
  t453 = (0x16 * extract<7:0>(v8970))
  t454 = (0x17 * extract<7:0>(v8970))
  t455 = (0x18 * extract<7:0>(v8970))
  t456 = (0x19 * extract<7:0>(v8970))
  t457 = (0x1a * extract<7:0>(v8970))
  t458 = (0x1b * extract<7:0>(v8970))
  t459 = (0x1c * extract<7:0>(v8970))
  t460 = (0x1d * extract<7:0>(v8970))
  t461 = (0x1e * extract<7:0>(v8970))
  t462 = (0x1f * extract<7:0>(v8970))
  t463 = (0x20 * extract<7:0>(v8970))
  t464 = (0x21 * extract<7:0>(v8970))
  t465 = (0x22 * extract<7:0>(v8970))
  t466 = (0x23 * extract<7:0>(v8970))
  t467 = (0x24 * extract<7:0>(v8970))
  t468 = (0x25 * extract<7:0>(v8970))
  t469 = (0x26 * extract<7:0>(v8970))
  t470 = (0x27 * extract<7:0>(v8970))
  t471 = (0x28 * extract<7:0>(v8970))
  t472 = (0x29 * extract<7:0>(v8970))
  t473 = (0x2a * extract<7:0>(v8970))
  t474 = (0x2b * extract<7:0>(v8970))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd69ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14109982c: mov rbp, rsp
    rbp = v2770;

    // 0x141099836: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14109983e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14109984d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141099867: mov r14, rax
    r14 = v2826;

    // 0x141099882: mov r10, rsi
    r10 = v2850;

    // 0x1410998a0: mov rbx, rax
    rbx = v2892;

    // 0x1410998a3: xor rbx, r11
    rbx = v2894;

    // 0x1410998aa: mov rcx, rbx
    rcx = v2905;

    // 0x1410998b1: mov rdi, rbx
    rdi = v2905;

    // 0x1410998b8: shr rdi, cl
    rdi = v2920;

    // 0x1410998d9: mov r11, rax
    r11 = v2892;

    // 0x1410998dc: xor r11, r10
    r11 = v2955;

    // 0x1410998e3: mov rcx, r11
    rcx = v2966;

    // 0x1410998ea: mov rdx, r11
    rdx = v2966;

    // 0x141099915: mov r11, rax
    r11 = v2892;

    // 0x14109991f: xor r11, rdi
    r11 = v3022;

    // 0x141099926: mov rcx, r11
    rcx = v3044;

    // 0x14109992d: mov rbx, r11
    rbx = v3044;

    // 0x141099954: or rcx, r10
    rcx = v3015;

    // 0x141099965: mov r11, rax
    r11 = v2892;

    // 0x141099968: xor r11, r10
    r11 = v3127;

    // 0x14109996f: mov rcx, r11
    rcx = v3138;

    // 0x141099976: mov rbx, r11
    rbx = v3138;

    // 0x1410999ac: mov rcx, r13
    rcx = v2792;

    // 0x1410999c2: imul r9, rax
    r9 = v2936;

    // 0x1410999df: mov r13, rax
    r13 = v3280;

    // 0x1410999e2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410999f4: mov r10, rax
    r10 = v3284;

    // 0x1410999f7: xor r10, r9
    r10 = t1;

    // 0x1410999fa: imul r10, r9
    r10 = t2;

    // 0x1410999fe: mov rcx, r10
    rcx = v3297;

    // 0x141099a01: shr rcx, 0x3c
    rcx = t3;

    // 0x141099a05: mov rdx, r10
    rdx = v3297;

    // 0x141099a08: shr rdx, 0x20
    rdx = t4;

    // 0x141099a0c: shr rdx, cl
    rdx = t5;

    // 0x141099a19: mov rbx, rax
    rbx = v3284;

    // 0x141099a1c: xor rbx, r11
    rbx = t6;

    // 0x141099a1f: imul rbx, r11
    rbx = t7;

    // 0x141099a23: mov rcx, rbx
    rcx = v3337;

    // 0x141099a26: shr rcx, 0x3c
    rcx = t8;

    // 0x141099a2a: mov r14, rbx
    r14 = v3337;

    // 0x141099a2d: shr r14, 0x20
    r14 = t9;

    // 0x141099a31: shr r14, cl
    r14 = t10;

    // 0x141099a34: xor rdx, r10
    rdx = t11;

    // 0x141099a37: imul rdx, r9
    rdx = t12;

    // 0x141099a3b: xor r14, rbx
    r14 = t13;

    // 0x141099a3e: imul r14, r11
    r14 = t14;

    // 0x141099a42: xor r14, rdx
    r14 = t15;

    // 0x141099a4f: xor r9, r14
    r9 = t16;

    // 0x141099a60: mov r11, rax
    r11 = v3284;

    // 0x141099a63: xor r11, r10
    r11 = t17;

    // 0x141099a66: imul r11, r10
    r11 = t18;

    // 0x141099a6a: mov rcx, r11
    rcx = v3426;

    // 0x141099a6d: shr rcx, 0x3c
    rcx = t19;

    // 0x141099a71: mov rbx, r11
    rbx = v3426;

    // 0x141099a74: shr rbx, 0x20
    rbx = t20;

    // 0x141099a78: shr rbx, cl
    rbx = t21;

    // 0x141099a7b: xor rbx, r11
    rbx = t22;

    // 0x141099a7e: imul rbx, r10
    rbx = t23;

    // 0x141099a82: xor rbx, rdx
    rbx = t24;

    // 0x141099a93: xor r10, rbx
    r10 = t25;

    // 0x141099aa0: mov rbx, rax
    rbx = v3284;

    // 0x141099aa3: xor rbx, r11
    rbx = t26;

    // 0x141099aa6: imul rbx, r11
    rbx = t27;

    // 0x141099aaa: mov rcx, rbx
    rcx = v3504;

    // 0x141099aad: shr rcx, 0x3c
    rcx = t28;

    // 0x141099ab1: mov r14, rbx
    r14 = v3504;

    // 0x141099ab4: shr r14, 0x20
    r14 = t29;

    // 0x141099ab8: shr r14, cl
    r14 = t30;

    // 0x141099abb: or r10, r9
    r10 = t31;

    // 0x141099abe: xor r14, rbx
    r14 = t32;

    // 0x141099ac1: imul r14, r11
    r14 = t33;

    // 0x141099ac5: xor r14, rdx
    r14 = t34;

    // 0x141099ad2: xor rcx, r14
    rcx = t35;

    // 0x141099adf: mov rdx, rax
    rdx = v3580;

    // 0x141099aeb: or rcx, r10
    rcx = t36;

    // 0x141099aee: sete al
    rax = t37;

    // 0x141099b0f: mov r15, qword ptr [rbp - 0x30]
    r15 = v2792;

    // 0x141099b26: and eax, r13d
    rax = t38;

    // 0x141099b30: or rax, rdx
    rax = t39;

    // 0x141099b3a: imul r10, rax
    r10 = t40;

    // 0x141099b3e: add r10, rcx
    r10 = t41;

    // 0x141099b4f: sub rcx, r10
    rcx = t42;

    // 0x141099b59: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141099b5e: add rax, rcx
    rax = t43;

    // 0x141099b68: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141099b73: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141099b7c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141099b85: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141099b91: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141099ba0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141099baf: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141099bbe: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141099bdc: mov r9, r8
    r9 = v3879;

    // 0x141099bee: mov r10, r9
    r10 = v3918;

    // 0x141099bf5: or rcx, r10
    rcx = v3885;

    // 0x141099bf8: mov r10, r8
    r10 = v3879;

    // 0x141099c27: or rcx, r11
    rcx = v3998;

    // 0x141099c47: btr rcx, 0x3f
    rcx = v4005;

    // 0x141099c4c: or rcx, r8
    rcx = v4052;

    // 0x141099c55: imul rsi, qword ptr [rbp - 0x28]
    rsi = v4061;

    // 0x141099c70: mov rax, qword ptr [rbp - 0x38]
    rax = v2807;

    // 0x141099c9b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2854;

    // 0x141099ccd: imul r13, qword ptr [rbp - 8]
    r13 = v4135;

    // 0x141099cec: mov r8, rsi
    r8 = v4093;

    // 0x141099cf3: mov r14, r15
    r14 = v4206;

    // 0x141099d1a: mov rcx, rsi
    rcx = v4093;

    // 0x141099d21: mov r14, r15
    r14 = v4206;

    // 0x141099da5: mov rcx, rdx
    rcx = v4436;

    // 0x141099da8: btr rcx, 0x3f
    rcx = v4534;

    // 0x141099dad: or rcx, rax
    rcx = v4537;

    // 0x141099dba: mov rdx, rcx
    rdx = v4539;

    // 0x141099dbd: mov rsi, rcx
    rsi = v4539;

    // 0x141099dc7: mov rcx, rdx
    rcx = v4559;

    // 0x141099dce: mov r8, rdx
    r8 = v4559;

    // 0x141099ddf: mov r9, r8
    r9 = v4595;

    // 0x141099dec: mov rdx, rsi
    rdx = v4550;

    // 0x141099df6: mov rcx, rdx
    rcx = v4612;

    // 0x141099dfd: mov r8, rdx
    r8 = v4612;

    // 0x141099e11: mov r11, r9
    r11 = v4599;

    // 0x141099e2b: mov r8, rsi
    r8 = v4550;

    // 0x141099e3c: mov rcx, r8
    rcx = v4692;

    // 0x141099e43: mov r9, r8
    r9 = v4692;

    // 0x141099e7a: mov rdx, rsi
    rdx = v4550;

    // 0x141099e84: mov rcx, rdx
    rcx = v4786;

    // 0x141099e8b: mov r8, rdx
    r8 = v4786;

    // 0x141099ebe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4099;

    // 0x141099ed8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4164;

    // 0x141099edc: imul rsi, rcx
    rsi = v4898;

    // 0x141099ee3: mov r10, qword ptr [rbp - 0x30]
    r10 = v2792;

    // 0x141099eed: mov r8, qword ptr [rbp - 0x10]
    r8 = v2826;

    // 0x141099ef5: add rdx, rax
    rdx = v4922;

    // 0x141099f06: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x141099f37: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2854;

    // 0x141099f4b: imul rdx, rcx
    rdx = v5014;

    // 0x141099f4f: imul rsi, qword ptr [rbp - 8]
    rsi = v4985;

    // 0x141099f74: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x141099f7b: mov rsi, r8
    rsi = v5084;

    // 0x141099f8c: mov rax, rsi
    rax = v5088;

    // 0x141099f92: mov rcx, rax
    rcx = v5099;

    // 0x141099f95: add r11, rdi
    r11 = v5072;

    // 0x141099fb1: mov rdx, r8
    rdx = v5084;

    // 0x141099fbe: mov r13, r8
    r13 = v5084;

    // 0x141099fdd: add rax, rcx
    rax = v5104;

    // 0x14109a008: mov r15, rax
    r15 = v5191;

    // 0x14109a00f: mov r10, rax
    r10 = v5191;

    // 0x14109a055: mov rsi, rax
    rsi = v5191;

    // 0x14109a0b9: mov rax, qword ptr [rbp - 0x40]
    rax = v3814;

    // 0x14109a0c0: mov rcx, rsi
    rcx = v5548;

    // 0x14109a0d3: imul rdx, qword ptr [rbp - 8]
    rdx = v5588;

    // 0x14109a0e2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2807;

    // 0x14109a10c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2826;

    // 0x14109a114: add rax, rsi
    rax = v5647;

    // 0x14109a121: mov rdi, r13
    rdi = v5165;

    // 0x14109a124: xor rdi, rsi
    rdi = v5669;

    // 0x14109a12b: mov rcx, rdi
    rcx = v5680;

    // 0x14109a132: mov r10, rdi
    r10 = v5680;

    // 0x14109a146: mov r9, r13
    r9 = v5165;

    // 0x14109a149: xor r9, r8
    r9 = v5709;

    // 0x14109a150: mov rcx, r9
    rcx = v5720;

    // 0x14109a157: mov rdx, r9
    rdx = v5720;

    // 0x14109a179: mov r8, r13
    r8 = v5165;

    // 0x14109a17c: xor r8, rdi
    r8 = v5771;

    // 0x14109a183: mov rcx, r8
    rcx = v5782;

    // 0x14109a18a: mov rsi, r8
    rsi = v5782;

    // 0x14109a1a8: mov r8, r13
    r8 = v5165;

    // 0x14109a1ab: xor r8, rdi
    r8 = v5829;

    // 0x14109a1b2: mov rcx, r8
    rcx = v5840;

    // 0x14109a1b9: mov r9, r8
    r9 = v5840;

    // 0x14109a20e: mov r9, r13
    r9 = v5165;

    // 0x14109a211: xor r9, r8
    r9 = v5949;

    // 0x14109a218: mov rcx, r9
    rcx = v5960;

    // 0x14109a21f: mov r10, r9
    r10 = v5960;

    // 0x14109a251: mov r14, qword ptr [rbp - 0x50]
    r14 = v3284;

    // 0x14109a255: mov r8, r14
    r8 = v6028;

    // 0x14109a258: xor r8, rdx
    r8 = t44;

    // 0x14109a25b: imul r8, rdx
    r8 = t45;

    // 0x14109a25f: mov rcx, r8
    rcx = v6039;

    // 0x14109a262: shr rcx, 0x3c
    rcx = t46;

    // 0x14109a266: mov r10, r8
    r10 = v6039;

    // 0x14109a269: shr r10, 0x20
    r10 = t47;

    // 0x14109a26d: shr r10, cl
    r10 = t48;

    // 0x14109a27a: xor r10, r8
    r10 = t49;

    // 0x14109a27d: imul r10, rdx
    r10 = t50;

    // 0x14109a281: xor r10, qword ptr [rbp - 0x58]
    r10 = t51;

    // 0x14109a285: mov rdx, r10
    rdx = v6097;

    // 0x14109a29a: sub rcx, rsi
    rcx = v6121;

    // 0x14109a29d: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v6123;

    // 0x14109a2a5: add rcx, rsi
    rcx = v6131;

    // 0x14109a2a8: sub rdx, rcx
    rdx = t52;

    // 0x14109a2b5: add r11, rdx
    r11 = t53;

    // 0x14109a2b8: imul r11, qword ptr [rbp - 0xa8]
    r11 = t54;

    // 0x14109a2c0: add r11, rcx
    r11 = t55;

    // 0x14109a2cd: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4550;

    // 0x14109a2d4: mov rsi, r13
    rsi = v6175;

    // 0x14109a2de: mov rcx, rsi
    rcx = v6186;

    // 0x14109a2e5: mov rdi, rsi
    rdi = v6186;

    // 0x14109a2fa: mov r8, rdi
    r8 = v6226;

    // 0x14109a310: sub rdx, r11
    rdx = t56;

    // 0x14109a31e: sub r8, r11
    r8 = t57;

    // 0x14109a321: sub r8, rdx
    r8 = v6282;

    // 0x14109a32e: mov r10, r14
    r10 = v6028;

    // 0x14109a331: xor r10, r9
    r10 = t58;

    // 0x14109a334: imul r10, r9
    r10 = t59;

    // 0x14109a338: mov rcx, r10
    rcx = v6309;

    // 0x14109a33b: shr rcx, 0x3c
    rcx = t60;

    // 0x14109a33f: mov rdi, r10
    rdi = v6309;

    // 0x14109a342: shr rdi, 0x20
    rdi = t61;

    // 0x14109a346: shr rdi, cl
    rdi = t62;

    // 0x14109a353: add rsi, r8
    rsi = t63;

    // 0x14109a356: xor rdi, r10
    rdi = t64;

    // 0x14109a359: imul rdi, r9
    rdi = t65;

    // 0x14109a367: mov r9, r14
    r9 = v6028;

    // 0x14109a36a: xor r9, r8
    r9 = t66;

    // 0x14109a36d: imul r9, r8
    r9 = t67;

    // 0x14109a371: mov rcx, r9
    rcx = v6370;

    // 0x14109a374: shr rcx, 0x3c
    rcx = t68;

    // 0x14109a378: mov r10, r9
    r10 = v6370;

    // 0x14109a37b: shr r10, 0x20
    r10 = t69;

    // 0x14109a37f: shr r10, cl
    r10 = t70;

    // 0x14109a382: xor r10, r9
    r10 = t71;

    // 0x14109a385: imul r10, r8
    r10 = t72;

    // 0x14109a389: xor r10, rdi
    r10 = t73;

    // 0x14109a396: xor r8, r10
    r8 = t74;

    // 0x14109a3a3: mov r10, r14
    r10 = v6028;

    // 0x14109a3a6: xor r10, r9
    r10 = t75;

    // 0x14109a3a9: imul r10, r9
    r10 = t76;

    // 0x14109a3ad: mov rcx, r10
    rcx = v6437;

    // 0x14109a3b0: shr rcx, 0x3c
    rcx = t77;

    // 0x14109a3b4: mov rbx, r10
    rbx = v6437;

    // 0x14109a3b7: shr rbx, 0x20
    rbx = t78;

    // 0x14109a3bb: shr rbx, cl
    rbx = t79;

    // 0x14109a3be: xor rbx, r10
    rbx = t80;

    // 0x14109a3c1: imul rbx, r9
    rbx = t81;

    // 0x14109a3c5: xor rbx, rdi
    rbx = t82;

    // 0x14109a3d2: xor r9, rbx
    r9 = t83;

    // 0x14109a3df: mov rbx, r14
    rbx = v6028;

    // 0x14109a3e2: xor rbx, r10
    rbx = t84;

    // 0x14109a3e5: imul rbx, r10
    rbx = t85;

    // 0x14109a3e9: mov rcx, rbx
    rcx = v6504;

    // 0x14109a3ec: mov r14, rbx
    r14 = v6504;

    // 0x14109a3ef: shr rcx, 0x3c
    rcx = t86;

    // 0x14109a3f3: shr rbx, 0x20
    rbx = t87;

    // 0x14109a3f7: shr rbx, cl
    rbx = t88;

    // 0x14109a3fa: or r9, r8
    r9 = t89;

    // 0x14109a3fd: xor rbx, r14
    rbx = t90;

    // 0x14109a400: imul rbx, r10
    rbx = t91;

    // 0x14109a404: xor rbx, rdi
    rbx = t92;

    // 0x14109a411: xor rcx, rbx
    rcx = t93;

    // 0x14109a414: or rcx, r9
    rcx = t94;

    // 0x14109a421: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4936;

    // 0x14109a42e: sete cl
    rcx = t95;

    // 0x14109a431: or ecx, dword ptr [rbp - 0x8c]
    rcx = t96;

    // 0x14109a437: mov rbx, rcx
    rbx = v6585;

    // 0x14109a444: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2892;

    // 0x14109a44b: xor r8, rdi
    r8 = v6594;

    // 0x14109a452: mov rcx, r8
    rcx = v6605;

    // 0x14109a459: mov r9, r8
    r9 = v6605;

    // 0x14109a463: mov rcx, r15
    rcx = v5655;

    // 0x14109a46c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3199;

    // 0x14109a48a: mov rcx, r9
    rcx = v6685;

    // 0x14109a48d: sub rcx, r11
    rcx = t97;

    // 0x14109a490: sub rcx, rdx
    rcx = v6709;

    // 0x14109a493: sub rcx, rsi
    rcx = v6717;

    // 0x14109a4a0: add rdi, rcx
    rdi = t98;

    // 0x14109a4a3: add r11, qword ptr [rbp - 0xb0]
    r11 = t99;

    // 0x14109a4aa: add r11, rdx
    r11 = v6743;

    // 0x14109a4ad: add r11, rsi
    r11 = v6751;

    // 0x14109a4ba: add rcx, r11
    rcx = t100;

    // 0x14109a4c1: add rcx, rdi
    rcx = v6769;

    // 0x14109a4c8: mov r14, r10
    r14 = v6578;

    // 0x14109a4f6: mov rsi, r10
    rsi = v6578;

    // 0x14109a52d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5106;

    // 0x14109a54c: mov r9, r14
    r9 = v6800;

    // 0x14109a559: mov rbx, r14
    rbx = v6800;

    // 0x14109a5ba: mov rsi, r14
    rsi = v6800;

    // 0x14109a5ed: btr rcx, 0x3f
    rcx = v7151;

    // 0x14109a5f2: add rcx, qword ptr [rbp - 0xe0]
    rcx = t101;

    // 0x14109a606: add rcx, rax
    rcx = v7266;

    // 0x14109a609: mov rsi, qword ptr [rbp - 8]
    rsi = v6265;

    // 0x14109a611: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3756;

    // 0x14109a618: sub rdx, rcx
    rdx = v7311;

    // 0x14109a61b: add rcx, qword ptr [rbp - 0x70]
    rcx = v3714;

    // 0x14109a629: add r10, rcx
    r10 = t102;

    // 0x14109a62c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6636;

    // 0x14109a630: mov r8, rdi
    r8 = v7339;

    // 0x14109a633: mov rax, qword ptr [rbp - 0x28]
    rax = v6656;

    // 0x14109a637: or r8, rax
    r8 = v7343;

    // 0x14109a63a: mov rcx, rdx
    rcx = v7313;

    // 0x14109a641: mov r9, r8
    r9 = v7345;

    // 0x14109a648: add r10, rcx
    r10 = v7331;

    // 0x14109a64f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3827;

    // 0x14109a656: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3788;

    // 0x14109a65a: sub rdx, r8
    rdx = t103;

    // 0x14109a65d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3692;

    // 0x14109a664: mov r14, rcx
    r14 = v7402;

    // 0x14109a667: or r14, rsi
    r14 = v7404;

    // 0x14109a66a: mov r10, rsi
    r10 = v7305;

    // 0x14109a66d: or r14, rax
    r14 = v7406;

    // 0x14109a670: or r14, rdi
    r14 = v7415;

    // 0x14109a673: imul r14, rdx
    r14 = t104;

    // 0x14109a681: mov rax, qword ptr [rbp - 0x80]
    rax = v3801;

    // 0x14109a685: imul rdx, rax
    rdx = t105;

    // 0x14109a68d: add rdx, rax
    rdx = v7435;

    // 0x14109a6af: mov rax, qword ptr [rbp - 0x88]
    rax = v2794;

    // 0x14109a6b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5548;

    // 0x14109a6ba: sub rdx, rax
    rdx = v7485;

    // 0x14109a6bd: imul rdx, rcx
    rdx = t106;

    // 0x14109a6c5: lea r11, [rax + rdx]
    r11 = v7495;

    // 0x14109a6c9: mov r9, qword ptr [rbp - 0x40]
    r9 = v3814;

    // 0x14109a6cd: mov rdi, r9
    rdi = v7512;

    // 0x14109a6d0: sub rdi, r11
    rdi = t107;

    // 0x14109a6dd: mov rbx, r13
    rbx = v6175;

    // 0x14109a6e0: mov rsi, r13
    rsi = v6175;

    // 0x14109a6ea: mov rcx, rsi
    rcx = v7537;

    // 0x14109a6f1: mov rdx, rsi
    rdx = v7537;

    // 0x14109a6fb: add r15, rdi
    r15 = t108;

    // 0x14109a70f: mov rcx, rbx
    rcx = v7583;

    // 0x14109a716: mov r12, rbx
    r12 = v7583;

    // 0x14109a74b: add r14, r8
    r14 = t109;

    // 0x14109a752: add r11, r15
    r11 = v7510;

    // 0x14109a759: mov rdx, r9
    rdx = v7512;

    // 0x14109a76b: mov rsi, r9
    rsi = v7512;

    // 0x14109a76e: mov r8, r9
    r8 = v7512;

    // 0x14109a781: mov rbx, rdi
    rbx = v7652;

    // 0x14109a7a2: mov rax, r8
    rax = v7715;

    // 0x14109a7af: mov r8, rdi
    r8 = v7652;

    // 0x14109a7ed: mov rax, qword ptr [rbp - 0x40]
    rax = v3814;

    // 0x14109a7fe: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2673;

    // 0x14109a805: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6781;

    // 0x14109a80d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7371;

    // 0x14109a819: seta dil
    rdi = t110;

    // 0x14109a81d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7445;

    // 0x14109a843: btr rcx, 0x3f
    rcx = v7915;

    // 0x14109a848: or rcx, rax
    rcx = v8061;

    // 0x14109a85d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x14109a868: add r15, qword ptr [rbp - 0x20]
    r15 = v7495;

    // 0x14109a86c: sub rcx, r15
    rcx = t111;

    // 0x14109a86f: mov rax, qword ptr [rbp - 0x78]
    rax = v7672;

    // 0x14109a873: sub rdx, rax
    rdx = t112;

    // 0x14109a876: mov r14, qword ptr [rbp - 0x30]
    r14 = v6636;

    // 0x14109a87e: sub rcx, rdx
    rcx = v8092;

    // 0x14109a881: add rdx, rax
    rdx = v8100;

    // 0x14109a884: mov r15, qword ptr [rbp - 0x28]
    r15 = v6656;

    // 0x14109a88c: add rdx, rcx
    rdx = v8124;

    // 0x14109a8a0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3827;

    // 0x14109a8a7: imul rax, rcx
    rax = t113;

    // 0x14109a8b0: add rax, rcx
    rax = v8159;

    // 0x14109a8d5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3840;

    // 0x14109a8dc: sub rdx, rbx
    rdx = t114;

    // 0x14109a8e9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2892;

    // 0x14109a8f0: mov r9, r11
    r9 = v8215;

    // 0x14109a8f3: xor r9, rdi
    r9 = v8213;

    // 0x14109a8fa: mov rcx, r9
    rcx = v8226;

    // 0x14109a901: mov r8, r9
    r8 = v8226;

    // 0x14109a908: shr r8, cl
    r8 = v8241;

    // 0x14109a915: add rsi, rdx
    rsi = t115;

    // 0x14109a922: mov rdx, r11
    rdx = v8215;

    // 0x14109a925: xor rdx, r10
    rdx = v8265;

    // 0x14109a92c: mov rcx, rdx
    rcx = v8276;

    // 0x14109a92f: mov r11, rdx
    r11 = v8276;

    // 0x14109a963: sub rcx, rbx
    rcx = t116;

    // 0x14109a966: lea rax, [rsi + rbx]
    rax = v8203;

    // 0x14109a96a: sub rcx, rsi
    rcx = v8351;

    // 0x14109a977: add rsi, rcx
    rsi = t117;

    // 0x14109a97e: add rsi, rax
    rsi = v8359;

    // 0x14109a9a3: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3853;

    // 0x14109a9aa: sub rax, rdi
    rax = t118;

    // 0x14109a9b7: add rsi, rax
    rsi = t119;

    // 0x14109a9cf: sub rax, rdi
    rax = t120;

    // 0x14109a9d2: sub rax, rsi
    rax = v8454;

    // 0x14109a9df: add rdx, rax
    rdx = t121;

    // 0x14109a9e6: add rdx, rsi
    rdx = v8450;

    // 0x14109a9e9: add rdx, rdi
    rdx = v8417;

    // 0x14109aa01: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3866;

    // 0x14109aa08: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6800;

    // 0x14109aa0c: sub rsi, rdi
    rsi = v8520;

    // 0x14109aa0f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3692;

    // 0x14109aa16: imul rdx, rsi
    rdx = t122;

    // 0x14109aa1a: sub rax, rdi
    rax = v8513;

    // 0x14109aa1d: sub rax, rdx
    rax = t123;

    // 0x14109aa2a: add rcx, rax
    rcx = t124;

    // 0x14109aa2d: lea rax, [rdx + rdi]
    rax = v8534;

    // 0x14109aa31: sub rsi, rdx
    rsi = t125;

    // 0x14109aa34: mov r8, qword ptr [rbp - 8]
    r8 = v6265;

    // 0x14109aa3c: add rax, rcx
    rax = v8564;

    // 0x14109aa3f: sub rsi, rcx
    rsi = v8566;

    // 0x14109aa42: mov r9, qword ptr [rbp - 0x10]
    r9 = v7345;

    // 0x14109aa4a: add rsi, rax
    rsi = v8580;

    // 0x14109aa54: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5905;

    // 0x14109aa58: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6097;

    // 0x14109aa5c: sub rdx, rcx
    rdx = t126;

    // 0x14109aa69: add rax, rdx
    rax = t127;

    // 0x14109aa6c: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3674;

    // 0x14109aa73: imul rax, rdi
    rax = t128;

    // 0x14109aa77: add rax, rcx
    rax = t129;

    // 0x14109aa7a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6226;

    // 0x14109aa7e: sub rdx, rax
    rdx = t130;

    // 0x14109aa8b: add rcx, rdx
    rcx = t131;

    // 0x14109aa92: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6685;

    // 0x14109aa96: sub rdx, rax
    rdx = t132;

    // 0x14109aa99: sub rdx, rcx
    rdx = v8683;

    // 0x14109aa9c: mov rsi, rdx
    rsi = v8691;

    // 0x14109aaa9: add rdx, rsi
    rdx = t133;

    // 0x14109aab0: add rax, qword ptr [rbp - 0xb0]
    rax = t134;

    // 0x14109aab7: add rax, rcx
    rax = v8715;

    // 0x14109aac4: add rcx, rax
    rcx = t135;

    // 0x14109aac7: add rcx, rdx
    rcx = v8733;

    // 0x14109aadb: mov rax, qword ptr [rbp - 0xd8]
    rax = v6068;

    // 0x14109aaf0: add rcx, rdx
    rcx = v8768;

    // 0x14109aaf3: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v8770;

    // 0x14109ab0f: imul rsi, rdi
    rsi = t136;

    // 0x14109ab13: sub rdx, rsi
    rdx = t137;

    // 0x14109ab20: add rdi, rdx
    rdi = t138;

    // 0x14109ab27: sub rdx, rdi
    rdx = v8808;

    // 0x14109ab34: add r8, rdx
    r8 = t139;

    // 0x14109ab3b: add rax, qword ptr [rbp - 0x40]
    rax = v3814;

    // 0x14109ab42: add rax, rsi
    rax = t140;

    // 0x14109ab45: add rax, rdi
    rax = v8868;

    // 0x14109ab48: add rax, r8
    rax = v8876;

    // 0x14109ab55: add rcx, rax
    rcx = t141;

    // 0x14109ab58: add rcx, qword ptr [rbp - 0x18]
    rcx = t142;

    // 0x14109ab5c: mov r12, r13
    r12 = v7953;

    // 0x14109ab66: pop rbp
    rbp = v2057;

    // 0x14039b749: mov rsp, r12
    rsp = v8910;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7968;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7660;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7994;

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
    rax = v8138;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8169;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8383;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8492;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8602;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039b759: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x14044b412: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd69db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd69ec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14109982b: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141099846: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x141099861: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xef2a3ad18e8efba8;

    // 0x14109986a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x141099888: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x14109988c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141099918: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2892;

    // 0x141099941: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3002;

    // 0x141099994: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410999a1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x1410999d9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1717236f2bb7cdb8;

    // 0x141099a5c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t227;
    *(uint8_t*)0x7fff001fede6 = t228;
    *(uint8_t*)0x7fff001fede5 = t229;
    *(uint8_t*)0x7fff001fede4 = t230;
    *(uint8_t*)0x7fff001fede3 = t231;
    *(uint8_t*)0x7fff001fede2 = t232;
    *(uint8_t*)0x7fff001fede1 = t233;
    *(uint64_t*)0x7fff001fede0 = v3284;

    // 0x141099a85: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t234;
    *(uint8_t*)0x7fff001fedde = t235;
    *(uint8_t*)0x7fff001feddd = t236;
    *(uint8_t*)0x7fff001feddc = t237;
    *(uint8_t*)0x7fff001feddb = t238;
    *(uint8_t*)0x7fff001fedda = t239;
    *(uint8_t*)0x7fff001fedd9 = t240;
    *(uint64_t*)0x7fff001fedd8 = v3373;

    // 0x141099ad8: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3282;

    // 0x141099ae2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3580;

    // 0x141099afb: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xd5;
    *(uint8_t*)0x7fff001fedfe = 0xd9;
    *(uint8_t*)0x7fff001fedfd = 0xb2;
    *(uint8_t*)0x7fff001fedfc = 0x48;
    *(uint8_t*)0x7fff001fedfb = 0xed;
    *(uint8_t*)0x7fff001fedfa = 0xad;
    *(uint8_t*)0x7fff001fedf9 = 0x9f;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x141099b26: and eax, r13d
    *(bytes<0>*)<sym> = t241;

    // 0x141099b29: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t242;
    *(uint8_t*)0x7fff001fed8e = t243;
    *(uint8_t*)0x7fff001fed8d = t244;
    *(uint8_t*)0x7fff001fed8c = t245;
    *(uint8_t*)0x7fff001fed8b = t246;
    *(uint8_t*)0x7fff001fed8a = t247;
    *(uint8_t*)0x7fff001fed89 = t248;
    *(uint64_t*)0x7fff001fed88 = v3674;

    // 0x141099b33: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t249;
    *(uint8_t*)0x7fff001fed96 = t250;
    *(uint8_t*)0x7fff001fed95 = t251;
    *(uint8_t*)0x7fff001fed94 = t252;
    *(uint8_t*)0x7fff001fed93 = t253;
    *(uint8_t*)0x7fff001fed92 = t254;
    *(uint8_t*)0x7fff001fed91 = t255;
    *(uint64_t*)0x7fff001fed90 = v3692;

    // 0x141099b41: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t256;
    *(uint8_t*)0x7fff001fedc6 = t257;
    *(uint8_t*)0x7fff001fedc5 = t258;
    *(uint8_t*)0x7fff001fedc4 = t259;
    *(uint8_t*)0x7fff001fedc3 = t260;
    *(uint8_t*)0x7fff001fedc2 = t261;
    *(uint8_t*)0x7fff001fedc1 = t262;
    *(uint64_t*)0x7fff001fedc0 = v3714;

    // 0x141099b52: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t263;
    *(uint8_t*)0x7fff001fed56 = t264;
    *(uint8_t*)0x7fff001fed55 = t265;
    *(uint8_t*)0x7fff001fed54 = t266;
    *(uint8_t*)0x7fff001fed53 = t267;
    *(uint8_t*)0x7fff001fed52 = t268;
    *(uint8_t*)0x7fff001fed51 = t269;
    *(uint64_t*)0x7fff001fed50 = v3735;

    // 0x141099b61: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t270;
    *(uint8_t*)0x7fff001fed4e = t271;
    *(uint8_t*)0x7fff001fed4d = t272;
    *(uint8_t*)0x7fff001fed4c = t273;
    *(uint8_t*)0x7fff001fed4b = t274;
    *(uint8_t*)0x7fff001fed4a = t275;
    *(uint8_t*)0x7fff001fed49 = t276;
    *(uint64_t*)0x7fff001fed48 = v3756;

    // 0x141099b6c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1c;
    *(uint8_t*)0x7fff001fed86 = 0x6f;
    *(uint8_t*)0x7fff001fed85 = 0xa5;
    *(uint8_t*)0x7fff001fed84 = 0x11;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x22;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v3775;

    // 0x141099b78: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t277;
    *(uint8_t*)0x7fff001fedbe = t278;
    *(uint8_t*)0x7fff001fedbd = t279;
    *(uint8_t*)0x7fff001fedbc = t280;
    *(uint8_t*)0x7fff001fedbb = t281;
    *(uint8_t*)0x7fff001fedba = t282;
    *(uint8_t*)0x7fff001fedb9 = t283;
    *(uint64_t*)0x7fff001fedb8 = v3788;

    // 0x141099b81: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t284;
    *(uint8_t*)0x7fff001fedb6 = t285;
    *(uint8_t*)0x7fff001fedb5 = t286;
    *(uint8_t*)0x7fff001fedb4 = t287;
    *(uint8_t*)0x7fff001fedb3 = t288;
    *(uint8_t*)0x7fff001fedb2 = t289;
    *(uint8_t*)0x7fff001fedb1 = t290;
    *(uint64_t*)0x7fff001fedb0 = v3801;

    // 0x141099b8d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v3814;

    // 0x141099b99: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t291;
    *(uint8_t*)0x7fff001fed9e = t292;
    *(uint8_t*)0x7fff001fed9d = t293;
    *(uint8_t*)0x7fff001fed9c = t294;
    *(uint8_t*)0x7fff001fed9b = t295;
    *(uint8_t*)0x7fff001fed9a = t296;
    *(uint8_t*)0x7fff001fed99 = t297;
    *(uint64_t*)0x7fff001fed98 = v3827;

    // 0x141099ba8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t298;
    *(uint8_t*)0x7fff001fed3e = t299;
    *(uint8_t*)0x7fff001fed3d = t300;
    *(uint8_t*)0x7fff001fed3c = t301;
    *(uint8_t*)0x7fff001fed3b = t302;
    *(uint8_t*)0x7fff001fed3a = t303;
    *(uint8_t*)0x7fff001fed39 = t304;
    *(uint64_t*)0x7fff001fed38 = v3840;

    // 0x141099bb7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t305;
    *(uint8_t*)0x7fff001fed36 = t306;
    *(uint8_t*)0x7fff001fed35 = t307;
    *(uint8_t*)0x7fff001fed34 = t308;
    *(uint8_t*)0x7fff001fed33 = t309;
    *(uint8_t*)0x7fff001fed32 = t310;
    *(uint8_t*)0x7fff001fed31 = t311;
    *(uint64_t*)0x7fff001fed30 = v3853;

    // 0x141099bc6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t312;
    *(uint8_t*)0x7fff001fed2e = t313;
    *(uint8_t*)0x7fff001fed2d = t314;
    *(uint8_t*)0x7fff001fed2c = t315;
    *(uint8_t*)0x7fff001fed2b = t316;
    *(uint8_t*)0x7fff001fed2a = t317;
    *(uint8_t*)0x7fff001fed29 = t318;
    *(uint64_t*)0x7fff001fed28 = v3866;

    // 0x141099be5: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c02: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c2e: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099c77: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4099;

    // 0x141099caf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4164;

    // 0x141099d02: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d2e: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141099d38: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d42: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d80: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099d8c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141099e2e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x33;
    *(uint8_t*)0x7fff001fed6e = 0xcd;
    *(uint8_t*)0x7fff001fed6d = 0x9e;
    *(uint8_t*)0x7fff001fed6c = 0xa9;
    *(uint8_t*)0x7fff001fed6b = 0x19;
    *(uint8_t*)0x7fff001fed6a = 0x5d;
    *(uint8_t*)0x7fff001fed69 = 0x53;
    *(uint64_t*)0x7fff001fed68 = v4550;

    // 0x141099e57: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4659;

    // 0x141099ea9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdda6f1f672f5e8d9;

    // 0x141099eb8: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141099ef8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4936;

    // 0x141099f98: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x77;
    *(uint8_t*)0x7fff001fed66 = 0x64;
    *(uint8_t*)0x7fff001fed65 = 0x65;
    *(uint8_t*)0x7fff001fed64 = 0xc0;
    *(uint8_t*)0x7fff001fed63 = 0x1e;
    *(uint8_t*)0x7fff001fed62 = 0x77;
    *(uint8_t*)0x7fff001fed61 = 0xfc;
    *(uint64_t*)0x7fff001fed60 = v5106;

    // 0x14109a01f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a027: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a064: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a06a: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a080: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a08c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a0b5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5548;

    // 0x14109a1ea: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x69;
    *(uint8_t*)0x7fff001fedd6 = 0xb1;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0x10;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xb2;
    *(uint64_t*)0x7fff001fedd0 = v5905;

    // 0x14109a240: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb0bec583c0a78ef1;

    // 0x14109a273: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6068;

    // 0x14109a288: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t319;
    *(uint8_t*)0x7fff001fedde = t320;
    *(uint8_t*)0x7fff001feddd = t321;
    *(uint8_t*)0x7fff001feddc = t322;
    *(uint8_t*)0x7fff001feddb = t323;
    *(uint8_t*)0x7fff001fedda = t324;
    *(uint8_t*)0x7fff001fedd9 = t325;
    *(uint64_t*)0x7fff001fedd8 = v6097;

    // 0x14109a2fd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xb4;
    *(uint8_t*)0x7fff001fedee = 0xe0;
    *(uint8_t*)0x7fff001feded = 0xcf;
    *(uint8_t*)0x7fff001fedec = 0xc1;
    *(uint8_t*)0x7fff001fedeb = 0x1;
    *(uint8_t*)0x7fff001fedea = 0xd9;
    *(uint8_t*)0x7fff001fede9 = 0x1c;
    *(uint64_t*)0x7fff001fede8 = v6226;

    // 0x14109a316: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6265;

    // 0x14109a431: or ecx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t326;

    // 0x14109a468: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6636;

    // 0x14109a473: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6656;

    // 0x14109a482: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xfd;
    *(uint8_t*)0x7fff001fedce = 0xfb;
    *(uint8_t*)0x7fff001fedcd = 0x7d;
    *(uint8_t*)0x7fff001fedcc = 0x2d;
    *(uint8_t*)0x7fff001fedcb = 0x28;
    *(uint8_t*)0x7fff001fedca = 0x3e;
    *(uint8_t*)0x7fff001fedc9 = 0x74;
    *(uint64_t*)0x7fff001fedc8 = v6685;

    // 0x14109a4c4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t327;
    *(uint8_t*)0x7fff001fee1e = t328;
    *(uint8_t*)0x7fff001fee1d = t329;
    *(uint8_t*)0x7fff001fee1c = t330;
    *(uint8_t*)0x7fff001fee1b = t331;
    *(uint8_t*)0x7fff001fee1a = t332;
    *(uint8_t*)0x7fff001fee19 = t333;
    *(uint64_t*)0x7fff001fee18 = v6781;

    // 0x14109a516: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a51b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x12701b;

    // 0x14109a534: mov qword ptr [rdi + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x22;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xbb;
    *(uint8_t*)0x7fff001ff00c = 0xec;
    *(uint8_t*)0x7fff001ff00b = 0x4e;
    *(uint8_t*)0x7fff001ff00a = 0xfc;
    *(uint8_t*)0x7fff001ff009 = 0x25;
    *(uint64_t*)0x7fff001ff008 = v5661;

    // 0x14109a56b: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a57a: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a58d: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x6e125;

    // 0x14109a5b6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6800;

    // 0x14109a5ce: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0xffedefe4;

    // 0x14109a5d8: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14109a644: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7345;

    // 0x14109a64b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t334;
    *(uint8_t*)0x7fff001fedc6 = t335;
    *(uint8_t*)0x7fff001fedc5 = t336;
    *(uint8_t*)0x7fff001fedc4 = t337;
    *(uint8_t*)0x7fff001fedc3 = t338;
    *(uint8_t*)0x7fff001fedc2 = t339;
    *(uint8_t*)0x7fff001fedc1 = t340;
    *(uint64_t*)0x7fff001fedc0 = v7371;

    // 0x14109a690: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t341;
    *(uint8_t*)0x7fff001fedb6 = t342;
    *(uint8_t*)0x7fff001fedb5 = t343;
    *(uint8_t*)0x7fff001fedb4 = t344;
    *(uint8_t*)0x7fff001fedb3 = t345;
    *(uint8_t*)0x7fff001fedb2 = t346;
    *(uint8_t*)0x7fff001fedb1 = t347;
    *(uint64_t*)0x7fff001fedb0 = v7445;

    // 0x14109a6c1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t348;
    *(uint8_t*)0x7fff001fee16 = t349;
    *(uint8_t*)0x7fff001fee15 = t350;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint64_t*)0x7fff001fee10 = v7495;

    // 0x14109a755: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v7672;

    // 0x14109a78b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xffe06089;

    // 0x14109a7b8: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xfffefe96;

    // 0x14109a7c1: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1016a;

    // 0x14109a7fb: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xffeff7a6;

    // 0x14109a809: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v7955;

    // 0x14109a811: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v7968;

    // 0x14109a815: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
    *(uint64_t*)0x7fff001fee70 = v7660;

    // 0x14109a821: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
    *(uint64_t*)0x7fff001fee90 = v7994;

    // 0x14109a82b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x10085a;

    // 0x14109a88f: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v8138;

    // 0x14109a8b3: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v8169;

    // 0x14109a981: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v8383;

    // 0x14109a9ec: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
    *(uint64_t*)0x7fff001fef60 = v8492;

    // 0x14109aa4d: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
    *(uint64_t*)0x7fff001fefb0 = v8602;

    // 0x14109aaca: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t425;
    *(uint8_t*)0x7fff001fefde = t426;
    *(uint8_t*)0x7fff001fefdd = t427;
    *(uint8_t*)0x7fff001fefdc = t428;
    *(uint8_t*)0x7fff001fefdb = t429;
    *(uint8_t*)0x7fff001fefda = t430;
    *(uint8_t*)0x7fff001fefd9 = t431;
    *(uint64_t*)0x7fff001fefd8 = v8741;

    // 0x14039b74c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x14039b751;

    // 0x14039b759: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x14039b75d;

    // 0x22c6bbec4efc25bf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t432;
    *(uint8_t*)0x22c6bbec4efc25bf = t432;

    // 0x22c6bbec4efc25c1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t433;
    *(uint8_t*)0x22c6bbec4efc25bf = t433;

    // 0x22c6bbec4efc25c3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t434;
    *(uint8_t*)0x22c6bbec4efc25bf = t434;

    // 0x22c6bbec4efc25c5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t435;
    *(uint8_t*)0x22c6bbec4efc25bf = t435;

    // 0x22c6bbec4efc25c7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t436;
    *(uint8_t*)0x22c6bbec4efc25bf = t436;

    // 0x22c6bbec4efc25c9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t437;
    *(uint8_t*)0x22c6bbec4efc25bf = t437;

    // 0x22c6bbec4efc25cb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t438;
    *(uint8_t*)0x22c6bbec4efc25bf = t438;

    // 0x22c6bbec4efc25cd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t439;
    *(uint8_t*)0x22c6bbec4efc25bf = t439;

    // 0x22c6bbec4efc25cf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t440;
    *(uint8_t*)0x22c6bbec4efc25bf = t440;

    // 0x22c6bbec4efc25d1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t441;
    *(uint8_t*)0x22c6bbec4efc25bf = t441;

    // 0x22c6bbec4efc25d3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t442;
    *(uint8_t*)0x22c6bbec4efc25bf = t442;

    // 0x22c6bbec4efc25d5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t443;
    *(uint8_t*)0x22c6bbec4efc25bf = t443;

    // 0x22c6bbec4efc25d7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t444;
    *(uint8_t*)0x22c6bbec4efc25bf = t444;

    // 0x22c6bbec4efc25d9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t445;
    *(uint8_t*)0x22c6bbec4efc25bf = t445;

    // 0x22c6bbec4efc25db: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t446;
    *(uint8_t*)0x22c6bbec4efc25bf = t446;

    // 0x22c6bbec4efc25dd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t447;
    *(uint8_t*)0x22c6bbec4efc25bf = t447;

    // 0x22c6bbec4efc25df: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t448;
    *(uint8_t*)0x22c6bbec4efc25bf = t448;

    // 0x22c6bbec4efc25e1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t449;
    *(uint8_t*)0x22c6bbec4efc25bf = t449;

    // 0x22c6bbec4efc25e3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t450;
    *(uint8_t*)0x22c6bbec4efc25bf = t450;

    // 0x22c6bbec4efc25e5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t451;
    *(uint8_t*)0x22c6bbec4efc25bf = t451;

    // 0x22c6bbec4efc25e7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t452;
    *(uint8_t*)0x22c6bbec4efc25bf = t452;

    // 0x22c6bbec4efc25e9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t453;
    *(uint8_t*)0x22c6bbec4efc25bf = t453;

    // 0x22c6bbec4efc25eb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t454;
    *(uint8_t*)0x22c6bbec4efc25bf = t454;

    // 0x22c6bbec4efc25ed: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t455;
    *(uint8_t*)0x22c6bbec4efc25bf = t455;

    // 0x22c6bbec4efc25ef: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t456;
    *(uint8_t*)0x22c6bbec4efc25bf = t456;

    // 0x22c6bbec4efc25f1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t457;
    *(uint8_t*)0x22c6bbec4efc25bf = t457;

    // 0x22c6bbec4efc25f3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t458;
    *(uint8_t*)0x22c6bbec4efc25bf = t458;

    // 0x22c6bbec4efc25f5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t459;
    *(uint8_t*)0x22c6bbec4efc25bf = t459;

    // 0x22c6bbec4efc25f7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t460;
    *(uint8_t*)0x22c6bbec4efc25bf = t460;

    // 0x22c6bbec4efc25f9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t461;
    *(uint8_t*)0x22c6bbec4efc25bf = t461;

    // 0x22c6bbec4efc25fb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t462;
    *(uint8_t*)0x22c6bbec4efc25bf = t462;

    // 0x22c6bbec4efc25fd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t463;
    *(uint8_t*)0x22c6bbec4efc25bf = t463;

    // 0x22c6bbec4efc25ff: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t464;
    *(uint8_t*)0x22c6bbec4efc25bf = t464;

    // 0x22c6bbec4efc2601: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t465;
    *(uint8_t*)0x22c6bbec4efc25bf = t465;

    // 0x22c6bbec4efc2603: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t466;
    *(uint8_t*)0x22c6bbec4efc25bf = t466;

    // 0x22c6bbec4efc2605: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t467;
    *(uint8_t*)0x22c6bbec4efc25bf = t467;

    // 0x22c6bbec4efc2607: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t468;
    *(uint8_t*)0x22c6bbec4efc25bf = t468;

    // 0x22c6bbec4efc2609: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t469;
    *(uint8_t*)0x22c6bbec4efc25bf = t469;

    // 0x22c6bbec4efc260b: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t470;
    *(uint8_t*)0x22c6bbec4efc25bf = t470;

    // 0x22c6bbec4efc260d: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t471;
    *(uint8_t*)0x22c6bbec4efc25bf = t471;

    // 0x22c6bbec4efc260f: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t472;
    *(uint8_t*)0x22c6bbec4efc25bf = t472;

    // 0x22c6bbec4efc2611: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t473;
    *(uint8_t*)0x22c6bbec4efc25bf = t473;

    // 0x22c6bbec4efc2613: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t474;
    *(uint8_t*)0x22c6bbec4efc25bf = t474;
```
