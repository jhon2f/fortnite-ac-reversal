# Devirtualized pseudocode — chain bdll_180403888

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403888` |
| seed | `0x6006ac27e2d30c2e` |
| insns_emulated | `4000` |
| expected_insns | `807` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1800efd18` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2850 |
| raw mem_writes | 1975 |
| stmts after lifting | 4825 |
| constant-only writes before fold | 2591 |
| constant-only writes after fold  | 2591 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 1341 |
| CSE duplicate RHS avoided | 357 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x2a14b2941b1efc82
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef60
   rip = 0x1800efd1b
```

## CSE common sub-expressions

```
    t1 = (v3409 ^ v3407)
    t2 = (v3411 * v3407)
    t3 = (v3439 >> 0x16)
    t4 = (v3450 >> 0x20)
    t5 = zext<?>(v3459)
    t6 = (v3452 >> (zext<64>(extract<7:0>(v3443)) & 0x3f))
    t7 = (v3471 ^ v3469)
    t8 = (v3475 * v3469)
    t9 = (v3486 >> 0x16)
   t10 = (v3497 >> 0x20)
   t11 = zext<?>(v3506)
   t12 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t13 = (v3462 ^ v3418)
   t14 = (v3516 * v3407)
   t15 = (v3509 ^ v3482)
   t16 = (v3536 ^ v3534)
   t17 = (v3549 * v3534)
   t18 = (v3560 >> 0x16)
   t19 = (v3527 * v3469)
   t20 = (v3571 ^ v3523)
   t21 = (v3582 >> 0x20)
   t22 = zext<?>(v3591)
   t23 = (v3584 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t24 = (v3601 ^ v3575)
   t25 = (v3594 ^ v3556)
   t26 = (v3610 * v3534)
   t27 = (v3617 ^ v3523)
   t28 = (v3628 ^ v3621)
   t29 = (v3630 | v3603)
   t30 = concat(extract<63:8>(v3657), ((v3662 == 1) ? 0x1 : 0x0))
   t31 = (v3473 ^ v3666)
   t32 = (v3668 * v3666)
   t33 = (v3679 >> 0x16)
   t34 = (v3690 >> 0x20)
   t35 = zext<?>(v3699)
   t36 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t37 = (v3702 ^ v3675)
   t38 = (v3709 * v3666)
   t39 = concat(0x0, (0x1 & ((v3662 == 1) ? 0x1 : 0x0)))
   t40 = (v3716 ^ v3523)
   t41 = concat(0x0, ((v3742 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3749)
   t43 = zext<?>(v3752)
   t44 = (v3931 | v3938)
   t45 = (v3940 * v3958)
   t46 = (v3988 * v3958)
   t47 = (v3971 * v3999)
   t48 = (v3995 + v4001)
   t49 = (v4046 + v4016)
   t50 = (v4082 * v4067)
   t51 = (v4089 + v2059)
   t52 = (v4112 * v3938)
   t53 = (v4165 ^ v4163)
   t54 = (v4167 * v4163)
   t55 = (v4178 >> 0x16)
   t56 = (v4189 >> 0x20)
   t57 = zext<?>(v4198)
   t58 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t59 = (v4201 ^ v4174)
   t60 = (v4228 * v4163)
   t61 = (v4235 ^ v3523)
   t62 = (v4283 - v4275)
   t63 = (v4340 + v4285)
   t64 = (v4342 * v4129)
   t65 = (v4394 + v4275)
   t66 = (v4557 - v4398)
   t67 = (v4926 - v4398)
   t68 = (v4928 - v4936)
   t69 = (v4964 + v4938)
   t70 = (v5142 + v4398)
   t71 = (v5152 - v5144)
   t72 = (v5377 - v4398)
   t73 = (v5379 - v4567)
   t74 = (v5411 + v5403)
   t75 = (v5144 + v5421)
   t76 = (v5431 + v5443)
   t77 = (v5474 * v5481)
   t78 = (v5489 * v5491)
   t79 = (v5493 + v5487)
   t80 = (v5481 * v5491)
   t81 = (v5541 - v5526)
   t82 = (v5543 + v5520)
   t83 = (v5570 * v4067)
   t84 = (v5572 * v5576)
   t85 = (v5604 + v5589)
   t86 = (v5680 * v5688)
   t87 = (v5664 - v5690)
   t88 = (v5713 + v5705)
   t89 = (v5832 * v5688)
   t90 = (v5844 - v5840)
   t91 = (v5860 + v5852)
   t92 = (v5876 - v5840)
   t93 = (v5900 + v5892)
   t94 = (v5705 - v5723)
   t95 = (v5920 + v5912)
   t96 = (v5953 + v5945)
   t97 = (v5975 + v5967)
   t98 = (v5985 | v5688)
   t99 = (v6045 - v6047)
  t100 = (v6047 + v5497)
  t101 = (v6243 - v6235)
  t102 = (v6253 + v6245)
  t103 = (v6334 * v6001)
  t104 = (v6340 + v6336)
  t105 = (v6367 * v6374)
  t106 = (v6382 * v6380)
  t107 = (v6384 + v6376)
  t108 = (v6374 * v6380)
  t109 = (v6403 + v5589)
  t110 = (v6388 + v6415)
  t111 = (v6407 - v6415)
  t112 = (v6456 * v6001)
  t113 = (v6462 + v6458)
  t114 = (v6489 + v5840)
  t115 = (v6513 + v6505)
  t116 = (v6569 + v4239)
  t117 = (v6577 * v3753)
  t118 = (v6664 + v5690)
  t119 = (v6672 + v5723)
  t120 = (v6712 + v6704)
  t121 = (v6714 + v5453)
  t122 = concat(extract<63:8>(v6804), 0x1)
  t123 = concat(extract<63:8>(v6804), 0x0)
  t124 = extract<63:56>(v2059)
  t125 = extract<55:48>(v2059)
  t126 = extract<47:40>(v2059)
  t127 = extract<39:32>(v2059)
  t128 = extract<31:24>(v2059)
  t129 = extract<23:16>(v2059)
  t130 = extract<15:8>(v2059)
  t131 = extract<63:56>(v2050)
  t132 = extract<55:48>(v2050)
  t133 = extract<47:40>(v2050)
  t134 = extract<39:32>(v2050)
  t135 = extract<31:24>(v2050)
  t136 = extract<23:16>(v2050)
  t137 = extract<15:8>(v2050)
  t138 = extract<63:56>(v2056)
  t139 = extract<55:48>(v2056)
  t140 = extract<47:40>(v2056)
  t141 = extract<39:32>(v2056)
  t142 = extract<31:24>(v2056)
  t143 = extract<23:16>(v2056)
  t144 = extract<15:8>(v2056)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v2055)
  t160 = extract<55:48>(v2055)
  t161 = extract<47:40>(v2055)
  t162 = extract<39:32>(v2055)
  t163 = extract<31:24>(v2055)
  t164 = extract<23:16>(v2055)
  t165 = extract<15:8>(v2055)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2247)
  t181 = extract<55:48>(v2247)
  t182 = extract<47:40>(v2247)
  t183 = extract<39:32>(v2247)
  t184 = extract<31:24>(v2247)
  t185 = extract<23:16>(v2247)
  t186 = extract<15:8>(v2247)
  t187 = extract<63:56>(v2058)
  t188 = extract<55:48>(v2058)
  t189 = extract<47:40>(v2058)
  t190 = extract<39:32>(v2058)
  t191 = extract<31:24>(v2058)
  t192 = extract<23:16>(v2058)
  t193 = extract<15:8>(v2058)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<31:0>(v3443)
  t209 = extract<31:0>(v3490)
  t210 = extract<63:56>(v3473)
  t211 = extract<55:48>(v3473)
  t212 = extract<47:40>(v3473)
  t213 = extract<39:32>(v3473)
  t214 = extract<31:24>(v3473)
  t215 = extract<23:16>(v3473)
  t216 = extract<15:8>(v3473)
  t217 = extract<31:0>(v3564)
  t218 = extract<31:0>(v3683)
  t219 = (v3727 - v3734)
  t220 = (0x1 & ((v3662 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v3748)
  t222 = (extract<31:0>(v3746) & v3749)
  t223 = extract<63:56>(v3753)
  t224 = extract<55:48>(v3753)
  t225 = extract<47:40>(v3753)
  t226 = extract<39:32>(v3753)
  t227 = extract<31:24>(v3752)
  t228 = extract<23:16>(v3752)
  t229 = extract<15:8>(v3752)
  t230 = extract<63:56>(v3940)
  t231 = extract<55:48>(v3940)
  t232 = extract<47:40>(v3940)
  t233 = extract<39:32>(v3940)
  t234 = extract<31:24>(v3940)
  t235 = extract<23:16>(v3940)
  t236 = extract<15:8>(v3940)
  t237 = extract<63:56>(v3958)
  t238 = extract<55:48>(v3958)
  t239 = extract<47:40>(v3958)
  t240 = extract<39:32>(v3958)
  t241 = extract<31:24>(v3958)
  t242 = extract<23:16>(v3958)
  t243 = extract<15:8>(v3958)
  t244 = extract<63:56>(v3971)
  t245 = extract<55:48>(v3971)
  t246 = extract<47:40>(v3971)
  t247 = extract<39:32>(v3971)
  t248 = extract<31:24>(v3971)
  t249 = extract<23:16>(v3971)
  t250 = extract<15:8>(v3971)
  t251 = extract<63:56>(v4001)
  t252 = extract<55:48>(v4001)
  t253 = extract<47:40>(v4001)
  t254 = extract<39:32>(v4001)
  t255 = extract<31:24>(v4001)
  t256 = extract<23:16>(v4001)
  t257 = extract<15:8>(v4001)
  t258 = extract<63:56>(v4016)
  t259 = extract<55:48>(v4016)
  t260 = extract<47:40>(v4016)
  t261 = extract<39:32>(v4016)
  t262 = extract<31:24>(v4016)
  t263 = extract<23:16>(v4016)
  t264 = extract<15:8>(v4016)
  t265 = extract<63:56>(v4048)
  t266 = extract<55:48>(v4048)
  t267 = extract<47:40>(v4048)
  t268 = extract<39:32>(v4048)
  t269 = extract<31:24>(v4048)
  t270 = extract<23:16>(v4048)
  t271 = extract<15:8>(v4048)
  t272 = extract<63:56>(v4067)
  t273 = extract<55:48>(v4067)
  t274 = extract<47:40>(v4067)
  t275 = extract<39:32>(v4067)
  t276 = extract<31:24>(v4067)
  t277 = extract<23:16>(v4067)
  t278 = extract<15:8>(v4067)
  t279 = extract<63:56>(v4093)
  t280 = extract<55:48>(v4093)
  t281 = extract<47:40>(v4093)
  t282 = extract<39:32>(v4093)
  t283 = extract<31:24>(v4093)
  t284 = extract<23:16>(v4093)
  t285 = extract<15:8>(v4093)
  t286 = extract<63:56>(v4114)
  t287 = extract<55:48>(v4114)
  t288 = extract<47:40>(v4114)
  t289 = extract<39:32>(v4114)
  t290 = extract<31:24>(v4114)
  t291 = extract<23:16>(v4114)
  t292 = extract<15:8>(v4114)
  t293 = extract<31:0>(v4182)
  t294 = extract<63:56>(v4239)
  t295 = extract<55:48>(v4239)
  t296 = extract<47:40>(v4239)
  t297 = extract<39:32>(v4239)
  t298 = extract<31:24>(v4239)
  t299 = extract<23:16>(v4239)
  t300 = extract<15:8>(v4239)
  t301 = extract<63:56>(v4567)
  t302 = extract<55:48>(v4567)
  t303 = extract<47:40>(v4567)
  t304 = extract<39:32>(v4567)
  t305 = extract<31:24>(v4567)
  t306 = extract<23:16>(v4567)
  t307 = extract<15:8>(v4567)
  t308 = extract<63:56>(v4700)
  t309 = extract<55:48>(v4700)
  t310 = extract<47:40>(v4700)
  t311 = extract<39:32>(v4700)
  t312 = extract<31:24>(v4700)
  t313 = extract<23:16>(v4700)
  t314 = extract<15:8>(v4700)
  t315 = extract<63:56>(v5453)
  t316 = extract<55:48>(v5453)
  t317 = extract<47:40>(v5453)
  t318 = extract<39:32>(v5453)
  t319 = extract<31:24>(v5453)
  t320 = extract<23:16>(v5453)
  t321 = extract<15:8>(v5453)
  t322 = extract<63:56>(v5497)
  t323 = extract<55:48>(v5497)
  t324 = extract<47:40>(v5497)
  t325 = extract<39:32>(v5497)
  t326 = extract<31:24>(v5497)
  t327 = extract<23:16>(v5497)
  t328 = extract<15:8>(v5497)
  t329 = extract<63:56>(v5526)
  t330 = extract<55:48>(v5526)
  t331 = extract<47:40>(v5526)
  t332 = extract<39:32>(v5526)
  t333 = extract<31:24>(v5526)
  t334 = extract<23:16>(v5526)
  t335 = extract<15:8>(v5526)
  t336 = extract<63:56>(v5551)
  t337 = extract<55:48>(v5551)
  t338 = extract<47:40>(v5551)
  t339 = extract<39:32>(v5551)
  t340 = extract<31:24>(v5551)
  t341 = extract<23:16>(v5551)
  t342 = extract<15:8>(v5551)
  t343 = extract<63:56>(v5572)
  t344 = extract<55:48>(v5572)
  t345 = extract<47:40>(v5572)
  t346 = extract<39:32>(v5572)
  t347 = extract<31:24>(v5572)
  t348 = extract<23:16>(v5572)
  t349 = extract<15:8>(v5572)
  t350 = extract<63:56>(v5589)
  t351 = extract<55:48>(v5589)
  t352 = extract<47:40>(v5589)
  t353 = extract<39:32>(v5589)
  t354 = extract<31:24>(v5589)
  t355 = extract<23:16>(v5589)
  t356 = extract<15:8>(v5589)
  t357 = extract<63:56>(v5614)
  t358 = extract<55:48>(v5614)
  t359 = extract<47:40>(v5614)
  t360 = extract<39:32>(v5614)
  t361 = extract<31:24>(v5614)
  t362 = extract<23:16>(v5614)
  t363 = extract<15:8>(v5614)
  t364 = extract<63:56>(v5690)
  t365 = extract<55:48>(v5690)
  t366 = extract<47:40>(v5690)
  t367 = extract<39:32>(v5690)
  t368 = extract<31:24>(v5690)
  t369 = extract<23:16>(v5690)
  t370 = extract<15:8>(v5690)
  t371 = extract<63:56>(v5723)
  t372 = extract<55:48>(v5723)
  t373 = extract<47:40>(v5723)
  t374 = extract<39:32>(v5723)
  t375 = extract<31:24>(v5723)
  t376 = extract<23:16>(v5723)
  t377 = extract<15:8>(v5723)
  t378 = extract<63:56>(v6101)
  t379 = extract<55:48>(v6101)
  t380 = extract<47:40>(v6101)
  t381 = extract<39:32>(v6101)
  t382 = extract<31:24>(v6101)
  t383 = extract<23:16>(v6101)
  t384 = extract<15:8>(v6101)
  t385 = extract<63:56>(v6091)
  t386 = extract<55:48>(v6091)
  t387 = extract<47:40>(v6091)
  t388 = extract<39:32>(v6091)
  t389 = extract<31:24>(v6091)
  t390 = extract<23:16>(v6091)
  t391 = extract<15:8>(v6091)
  t392 = extract<63:56>(v6437)
  t393 = extract<55:48>(v6437)
  t394 = extract<47:40>(v6437)
  t395 = extract<39:32>(v6437)
  t396 = extract<31:24>(v6437)
  t397 = extract<23:16>(v6437)
  t398 = extract<15:8>(v6437)
  t399 = extract<63:56>(v6523)
  t400 = extract<55:48>(v6523)
  t401 = extract<47:40>(v6523)
  t402 = extract<39:32>(v6523)
  t403 = extract<31:24>(v6523)
  t404 = extract<23:16>(v6523)
  t405 = extract<15:8>(v6523)
  t406 = extract<63:56>(v6542)
  t407 = extract<55:48>(v6542)
  t408 = extract<47:40>(v6542)
  t409 = extract<39:32>(v6542)
  t410 = extract<31:24>(v6542)
  t411 = extract<23:16>(v6542)
  t412 = extract<15:8>(v6542)
  t413 = extract<63:56>(v6589)
  t414 = extract<55:48>(v6589)
  t415 = extract<47:40>(v6589)
  t416 = extract<39:32>(v6589)
  t417 = extract<31:24>(v6589)
  t418 = extract<23:16>(v6589)
  t419 = extract<15:8>(v6589)
  t420 = extract<63:56>(v6780)
  t421 = extract<55:48>(v6780)
  t422 = extract<47:40>(v6780)
  t423 = extract<39:32>(v6780)
  t424 = extract<31:24>(v6780)
  t425 = extract<23:16>(v6780)
  t426 = extract<15:8>(v6780)
  t427 = extract<63:56>(v6784)
  t428 = extract<55:48>(v6784)
  t429 = extract<47:40>(v6784)
  t430 = extract<39:32>(v6784)
  t431 = extract<31:24>(v6784)
  t432 = extract<23:16>(v6784)
  t433 = extract<15:8>(v6784)
  t434 = extract<63:56>(v6804)
  t435 = extract<55:48>(v6804)
  t436 = extract<47:40>(v6804)
  t437 = extract<39:32>(v6804)
  t438 = extract<31:24>(v6804)
  t439 = extract<23:16>(v6804)
  t440 = extract<15:8>(v6804)
  t441 = extract<63:56>(v6800)
  t442 = extract<55:48>(v6800)
  t443 = extract<47:40>(v6800)
  t444 = extract<39:32>(v6800)
  t445 = extract<31:24>(v6800)
  t446 = extract<23:16>(v6800)
  t447 = extract<15:8>(v6800)
  t448 = extract<63:56>(v6758)
  t449 = extract<55:48>(v6758)
  t450 = extract<47:40>(v6758)
  t451 = extract<39:32>(v6758)
  t452 = extract<31:24>(v6758)
  t453 = extract<23:16>(v6758)
  t454 = extract<15:8>(v6758)
  t455 = extract<63:56>(v6814)
  t456 = extract<55:48>(v6814)
  t457 = extract<47:40>(v6814)
  t458 = extract<39:32>(v6814)
  t459 = extract<31:24>(v6814)
  t460 = extract<23:16>(v6814)
  t461 = extract<15:8>(v6814)
  t462 = extract<63:56>(v6792)
  t463 = extract<55:48>(v6792)
  t464 = extract<47:40>(v6792)
  t465 = extract<39:32>(v6792)
  t466 = extract<31:24>(v6792)
  t467 = extract<23:16>(v6792)
  t468 = extract<15:8>(v6792)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181350dc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18166283f: mov rbp, rsp
    rbp = v2791;

    // 0x181662849: mov r13, r12
    r13 = v2673;

    // 0x18166284c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18166285b: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x181662887: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1816628df: mov r10, r9
    r10 = v2954;

    // 0x1816628f5: mov r9, r8
    r9 = v2869;

    // 0x1816628f8: xor r9, rsi
    r9 = v2981;

    // 0x1816628ff: mov rdx, r9
    rdx = v2992;

    // 0x181662907: add r10, rdi
    r10 = v2962;

    // 0x18166290e: mov rdi, r9
    rdi = v2992;

    // 0x181662924: mov r11, r8
    r11 = v2869;

    // 0x181662927: xor r11, r10
    r11 = v3044;

    // 0x18166292e: mov rdx, r11
    rdx = v3055;

    // 0x18166293d: mov rsi, r11
    rsi = v3055;

    // 0x18166297b: mov r9, r8
    r9 = v2869;

    // 0x18166297e: xor r9, rsi
    r9 = v3157;

    // 0x181662985: mov rdx, r9
    rdx = v3179;

    // 0x181662990: mov r10, r9
    r10 = v3179;

    // 0x1816629ca: mov r9, r8
    r9 = v2869;

    // 0x1816629cd: xor r9, rsi
    r9 = v3274;

    // 0x1816629d4: mov rdx, r9
    rdx = v3285;

    // 0x1816629dc: mov r10, r9
    r10 = v3285;

    // 0x181662a23: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181662a32: mov r11, rax
    r11 = v3405;

    // 0x181662a35: xor r11, r9
    r11 = t1;

    // 0x181662a38: imul r11, r9
    r11 = t2;

    // 0x181662a45: mov rsi, r11
    rsi = v3418;

    // 0x181662a4a: shr rsi, cl
    rsi = t3;

    // 0x181662a4d: mov r15, r11
    r15 = v3418;

    // 0x181662a50: shr r15, 0x20
    r15 = t4;

    // 0x181662a54: mov ecx, esi
    rcx = t5;

    // 0x181662a56: shr r15, cl
    r15 = t6;

    // 0x181662a63: mov rsi, rax
    rsi = v3405;

    // 0x181662a66: mov r12, rax
    r12 = v3405;

    // 0x181662a69: xor rsi, r8
    rsi = t7;

    // 0x181662a6c: imul rsi, r8
    rsi = t8;

    // 0x181662a70: mov rax, rsi
    rax = v3482;

    // 0x181662a75: shr rax, cl
    rax = t9;

    // 0x181662a78: mov r10, rsi
    r10 = v3482;

    // 0x181662a7b: shr r10, 0x20
    r10 = t10;

    // 0x181662a7f: mov ecx, eax
    rcx = t11;

    // 0x181662a81: shr r10, cl
    r10 = t12;

    // 0x181662a84: xor r15, r11
    r15 = t13;

    // 0x181662a87: imul r15, r9
    r15 = t14;

    // 0x181662a8b: xor r10, rsi
    r10 = t15;

    // 0x181662a98: mov r9, r12
    r9 = v3473;

    // 0x181662aa2: xor r9, rax
    r9 = t16;

    // 0x181662aa5: imul r9, rax
    r9 = t17;

    // 0x181662aa9: mov rsi, r9
    rsi = v3556;

    // 0x181662aae: shr rsi, cl
    rsi = t18;

    // 0x181662ab1: imul r10, r8
    r10 = t19;

    // 0x181662ab5: xor r10, r15
    r10 = t20;

    // 0x181662ab8: mov r11, r9
    r11 = v3556;

    // 0x181662abb: shr r11, 0x20
    r11 = t21;

    // 0x181662abf: mov ecx, esi
    rcx = t22;

    // 0x181662ac1: shr r11, cl
    r11 = t23;

    // 0x181662ace: xor rcx, r10
    rcx = t24;

    // 0x181662ad1: xor r11, r9
    r11 = t25;

    // 0x181662ad4: imul r11, rax
    r11 = t26;

    // 0x181662ad8: xor r11, r15
    r11 = t27;

    // 0x181662ae5: xor rax, r11
    rax = t28;

    // 0x181662af4: or rax, rcx
    rax = t29;

    // 0x181662af7: sete al
    rax = t30;

    // 0x181662b04: xor r12, r9
    r12 = t31;

    // 0x181662b07: imul r12, r9
    r12 = t32;

    // 0x181662b0b: mov rsi, r12
    rsi = v3675;

    // 0x181662b10: shr rsi, cl
    rsi = t33;

    // 0x181662b13: mov r11, r12
    r11 = v3675;

    // 0x181662b16: shr r11, 0x20
    r11 = t34;

    // 0x181662b1a: mov ecx, esi
    rcx = t35;

    // 0x181662b1c: shr r11, cl
    r11 = t36;

    // 0x181662b1f: xor r11, r12
    r11 = t37;

    // 0x181662b22: imul r11, r9
    r11 = t38;

    // 0x181662b26: and bl, al
    rbx = t39;

    // 0x181662b28: xor r11, r15
    r11 = t40;

    // 0x181662b3d: sete cl
    rcx = t41;

    // 0x181662b40: movzx eax, bl
    rax = t42;

    // 0x181662b43: and ecx, eax
    rcx = t43;

    // 0x181662b56: mov r12, r14
    r12 = v2828;

    // 0x181662b7e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2869;

    // 0x181662b82: mov r11, rbx
    r11 = v3807;

    // 0x181662b85: xor r11, r10
    r11 = v3805;

    // 0x181662b8c: mov rsi, r11
    rsi = v3818;

    // 0x181662b98: mov rax, r11
    rax = v3818;

    // 0x181662bbb: mov rdi, rax
    rdi = v3880;

    // 0x181662bc5: mov rax, qword ptr [rbp - 0x28]
    rax = v3261;

    // 0x181662bc9: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3639;

    // 0x181662bd0: or rax, r11
    rax = v3900;

    // 0x181662bd7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3373;

    // 0x181662be2: mov r8, qword ptr [rbp - 0x90]
    r8 = v3753;

    // 0x181662be9: or rcx, r8
    rcx = t44;

    // 0x181662bf0: mov r10, qword ptr [r13 + 0x38]
    r10 = v2050;

    // 0x181662bf8: imul rcx, r10
    rcx = t45;

    // 0x181662c0d: imul rax, r10
    rax = t46;

    // 0x181662c1b: imul rcx, r9
    rcx = t47;

    // 0x181662c23: add rax, rcx
    rax = t48;

    // 0x181662c34: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x181662c3b: add rcx, rax
    rcx = t49;

    // 0x181662c42: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x181662c5d: imul rax, rcx
    rax = t50;

    // 0x181662c61: add rax, qword ptr [r13 + 8]
    rax = t51;

    // 0x181662c73: imul rax, r8
    rax = t52;

    // 0x181662c7e: mov r13, r8
    r13 = v3938;

    // 0x181662c95: mov rax, qword ptr [rbp - 0x68]
    rax = v3243;

    // 0x181662cab: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3473;

    // 0x181662cb2: xor r10, r8
    r10 = t53;

    // 0x181662cb5: imul r10, r8
    r10 = t54;

    // 0x181662cb9: mov rax, r10
    rax = v4174;

    // 0x181662cbe: shr rax, cl
    rax = t55;

    // 0x181662cc1: mov rdx, r10
    rdx = v4174;

    // 0x181662cc4: shr rdx, 0x20
    rdx = t56;

    // 0x181662cc8: mov ecx, eax
    rcx = t57;

    // 0x181662cca: shr rdx, cl
    rdx = t58;

    // 0x181662ccd: mov rax, qword ptr [rbp - 0x50]
    rax = v3360;

    // 0x181662cd7: xor rdx, r10
    rdx = t59;

    // 0x181662cda: imul rdx, r8
    rdx = t60;

    // 0x181662cde: xor rdx, r15
    rdx = t61;

    // 0x181662cf3: sub rdi, r9
    rdi = v4261;

    // 0x181662cf6: imul rdi, r11
    rdi = v4263;

    // 0x181662cfa: add rdi, r9
    rdi = v4271;

    // 0x181662cfd: mov r9, rdx
    r9 = v4239;

    // 0x181662d00: sub r9, rdi
    r9 = t62;

    // 0x181662d0d: mov rsi, rbx
    rsi = v3807;

    // 0x181662d10: mov r11, rbx
    r11 = v3807;

    // 0x181662d13: xor r11, r10
    r11 = v4293;

    // 0x181662d1a: mov r15, r12
    r15 = v3773;

    // 0x181662d24: mov rdx, r11
    rdx = v4306;

    // 0x181662d36: add r12, r9
    r12 = t63;

    // 0x181662d39: mov r9, r11
    r9 = v4306;

    // 0x181662d42: shr r9, cl
    r9 = v4352;

    // 0x181662d4f: mov r8, rsi
    r8 = v4295;

    // 0x181662d52: xor r8, rbx
    r8 = v4368;

    // 0x181662d59: mov rdx, r8
    rdx = v4379;

    // 0x181662d61: imul r12, r13
    r12 = t64;

    // 0x181662d65: add r12, rdi
    r12 = t65;

    // 0x181662d68: mov rdi, r8
    rdi = v4379;

    // 0x181662d88: mov r10, rsi
    r10 = v4295;

    // 0x181662d8b: xor r10, r8
    r10 = v4442;

    // 0x181662d92: mov rdx, r10
    rdx = v4453;

    // 0x181662da1: mov r11, r10
    r11 = v4453;

    // 0x181662df0: sub r9, r12
    r9 = t66;

    // 0x181662df3: imul r9, r8
    r9 = v4559;

    // 0x181662e0b: mov r9, rsi
    r9 = v4295;

    // 0x181662e0e: xor r9, r8
    r9 = v4591;

    // 0x181662e15: mov rdx, r9
    rdx = v4602;

    // 0x181662e1d: mov r11, r9
    r11 = v4602;

    // 0x181662e46: mov r13, qword ptr [rbp - 0x98]
    r13 = v2813;

    // 0x181662e4d: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x181662e55: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x181662e60: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x181662eb0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3007;

    // 0x181662ede: xor rsi, r8
    rsi = v4790;

    // 0x181662ee5: mov rdx, rsi
    rdx = v4799;

    // 0x181662ef7: mov r13, rsi
    r13 = v4799;

    // 0x181662f17: mov r9, r10
    r9 = v4784;

    // 0x181662f1a: xor r9, r8
    r9 = v4870;

    // 0x181662f21: mov rdi, r15
    rdi = v4310;

    // 0x181662f31: mov rdx, r9
    rdx = v4881;

    // 0x181662f39: mov r11, r13
    r11 = v4863;

    // 0x181662f3c: sub r11, r12
    r11 = t67;

    // 0x181662f3f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4567;

    // 0x181662f43: sub r11, rsi
    r11 = t68;

    // 0x181662f46: mov r15, r9
    r15 = v4881;

    // 0x181662f5c: add r14, r11
    r14 = t69;

    // 0x181662f6c: mov r11, r10
    r11 = v4784;

    // 0x181662f6f: xor r11, r9
    r11 = v4981;

    // 0x181662f76: mov rdx, r11
    rdx = v4992;

    // 0x181662f82: mov r8, r11
    r8 = v4992;

    // 0x181662f8e: xor r8, r11
    r8 = v4992;

    // 0x181662fa2: mov r11, r10
    r11 = v4784;

    // 0x181662fa5: xor r11, r9
    r11 = v5047;

    // 0x181662fac: mov rdx, r11
    rdx = v5058;

    // 0x181662fc1: mov r8, r11
    r8 = v5058;

    // 0x181662feb: mov r11, qword ptr [rbp - 0x18]
    r11 = v2856;

    // 0x181662ff2: lea rdi, [rsi + r14]
    rdi = v4936;

    // 0x181662ff6: add rdi, r12
    rdi = t70;

    // 0x181663003: sub r9, rdi
    r9 = t71;

    // 0x181663021: mov rsi, r10
    rsi = v4784;

    // 0x181663024: xor rsi, r8
    rsi = v5188;

    // 0x18166302b: mov rdx, rsi
    rdx = v5199;

    // 0x181663036: mov r11, rsi
    r11 = v5199;

    // 0x181663042: xor r11, rsi
    r11 = v5199;

    // 0x18166305e: mov rsi, rdx
    rsi = v5274;

    // 0x181663072: xor r10, r8
    r10 = v5295;

    // 0x181663079: mov rdx, r10
    rdx = v5304;

    // 0x181663084: mov r11, rsi
    r11 = v5276;

    // 0x181663091: mov rsi, r10
    rsi = v5304;

    // 0x18166309d: xor rsi, r10
    rsi = v5304;

    // 0x1816630a7: mov rax, rsi
    rax = v5370;

    // 0x1816630aa: sub rax, r12
    rax = t72;

    // 0x1816630ad: sub rax, qword ptr [rbp - 0x10]
    rax = t73;

    // 0x1816630b1: sub rax, r14
    rax = v5387;

    // 0x1816630b4: sub rax, r9
    rax = v5395;

    // 0x1816630c1: add rdx, rax
    rdx = t74;

    // 0x1816630c4: mov r8, qword ptr [rbp - 0x30]
    r8 = v4674;

    // 0x1816630c8: add rdi, r8
    rdi = t75;

    // 0x1816630cb: add rdi, r9
    rdi = v5423;

    // 0x1816630dc: add rdi, rcx
    rdi = t76;

    // 0x1816630df: add rdi, rdx
    rdi = v5445;

    // 0x1816630f3: mov rax, qword ptr [rbp - 0x60]
    rax = v3958;

    // 0x1816630f7: imul rdx, rax
    rdx = t77;

    // 0x1816630fb: mov rdi, rdx
    rdi = v5483;

    // 0x1816630fe: mov r9, qword ptr [rbp - 0x70]
    r9 = v3971;

    // 0x18166310c: imul r9, rdx
    r9 = t78;

    // 0x181663110: add r9, rdi
    r9 = t79;

    // 0x181663117: imul rax, rdx
    rax = t80;

    // 0x18166311b: mov rdx, rax
    rdx = v5516;

    // 0x18166311e: mov rax, qword ptr [rbp - 0x78]
    rax = v4048;

    // 0x181663122: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4544;

    // 0x181663129: imul rax, r14
    rax = v5522;

    // 0x181663131: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4001;

    // 0x181663135: sub rdi, rax
    rdi = t81;

    // 0x181663138: add rdi, rdx
    rdi = t82;

    // 0x18166313f: mov rax, qword ptr [rbp - 0x20]
    rax = v3940;

    // 0x181663143: imul rax, qword ptr [rbp - 0xb8]
    rax = t83;

    // 0x181663159: imul rax, rdx
    rax = t84;

    // 0x181663161: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4093;

    // 0x181663168: add rdx, rax
    rdx = t85;

    // 0x18166316b: imul rdx, r14
    rdx = v5606;

    // 0x181663180: mov r10, qword ptr [rbp - 0x50]
    r10 = v4210;

    // 0x181663192: add rdi, rax
    rdi = v5637;

    // 0x181663195: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3639;

    // 0x18166319c: imul rdi, rdx
    rdi = v5639;

    // 0x1816631b1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3753;

    // 0x1816631b8: imul rcx, rdi
    rcx = t86;

    // 0x1816631c3: sub rax, rcx
    rax = t87;

    // 0x1816631d0: add r9, rax
    r9 = t88;

    // 0x1816631d3: imul r9, r14
    r9 = v5715;

    // 0x1816631de: mov r11, qword ptr [rbp - 0x58]
    r11 = v5162;

    // 0x1816631e2: or r14, r11
    r14 = v5524;

    // 0x1816631ed: or r14, qword ptr [rbp - 0x40]
    r14 = v5754;

    // 0x181663213: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4739;

    // 0x181663220: sub r15, rcx
    r15 = v5796;

    // 0x181663223: imul r15, rdx
    r15 = v5804;

    // 0x181663227: add r15, rcx
    r15 = v5812;

    // 0x181663230: imul r10, rdi
    r10 = t89;

    // 0x181663237: sub r13, r10
    r13 = t90;

    // 0x181663244: add rbx, r13
    rbx = t91;

    // 0x181663247: mov r12, qword ptr [rbp - 0x38]
    r12 = v4816;

    // 0x181663252: sub rsi, r10
    rsi = t92;

    // 0x181663255: sub rsi, rbx
    rsi = v5884;

    // 0x181663262: add rcx, rsi
    rcx = t93;

    // 0x181663265: mov rsi, rcx
    rsi = v5902;

    // 0x181663268: sub rax, r9
    rax = t94;

    // 0x181663275: add rcx, rax
    rcx = t95;

    // 0x181663280: sub rax, rcx
    rax = v5912;

    // 0x18166328d: add r13, rax
    r13 = t96;

    // 0x181663294: sub rax, r13
    rax = v5945;

    // 0x1816632a1: add rdx, rax
    rdx = t97;

    // 0x1816632a4: or r14, r12
    r14 = v5761;

    // 0x1816632a7: or r14, rdi
    r14 = t98;

    // 0x1816632aa: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5323;

    // 0x1816632b1: or r14, r8
    r14 = v5992;

    // 0x1816632c4: or r8, r11
    r8 = v5738;

    // 0x1816632c7: mov rax, qword ptr [rbp - 0xb0]
    rax = v4016;

    // 0x1816632ce: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5526;

    // 0x1816632d2: sub rax, rcx
    rax = t99;

    // 0x1816632d5: add rcx, qword ptr [rbp - 0x70]
    rcx = t100;

    // 0x1816632d9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5551;

    // 0x1816632e1: sub rax, rdx
    rax = v6049;

    // 0x1816632e4: add rcx, rdx
    rcx = v6057;

    // 0x1816632eb: add rcx, rax
    rcx = v6079;

    // 0x1816632ee: mov r9, qword ptr [rbp - 0x98]
    r9 = v2813;

    // 0x1816632f5: mov rax, qword ptr [rbp - 0x18]
    rax = v5453;

    // 0x18166330a: mov rax, qword ptr [rbp - 0xe8]
    rax = v4310;

    // 0x181663326: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3473;

    // 0x18166332d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4769;

    // 0x181663334: sub rdi, r11
    rdi = v6154;

    // 0x18166333d: or rcx, r12
    rcx = v5870;

    // 0x181663344: mov rax, qword ptr [rbp - 0x138]
    rax = v3782;

    // 0x18166334b: sub rax, r11
    rax = v6186;

    // 0x18166334e: add r11, rdi
    r11 = v6182;

    // 0x181663351: sub rax, rdi
    rax = v6188;

    // 0x181663358: add rax, r11
    rax = v6196;

    // 0x181663366: mov rax, qword ptr [rbp - 0x100]
    rax = v4700;

    // 0x18166336d: sub rax, rsi
    rax = t101;

    // 0x18166337a: add rdi, rax
    rdi = t102;

    // 0x181663384: sub rdx, rdi
    rdx = v6267;

    // 0x181663394: add rdi, rsi
    rdi = v6235;

    // 0x1816633a8: add rcx, rax
    rcx = v6303;

    // 0x1816633bc: imul rax, r14
    rax = t103;

    // 0x1816633ca: add rcx, rax
    rcx = t104;

    // 0x1816633e9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4067;

    // 0x1816633f0: imul rax, rcx
    rax = t105;

    // 0x1816633fe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5572;

    // 0x181663402: imul rsi, rdx
    rsi = t106;

    // 0x181663406: add rsi, rax
    rsi = t107;

    // 0x181663409: or r8, r12
    r8 = v5870;

    // 0x18166340c: imul rcx, rdx
    rcx = t108;

    // 0x181663410: add rcx, qword ptr [rbp - 0x20]
    rcx = t109;

    // 0x181663414: mov rax, qword ptr [rbp - 0x88]
    rax = v5614;

    // 0x18166341b: add rsi, rax
    rsi = t110;

    // 0x18166341e: sub rcx, rax
    rcx = t111;

    // 0x181663425: add rcx, rsi
    rcx = v6417;

    // 0x181663439: imul rax, r14
    rax = t112;

    // 0x181663447: add rcx, rax
    rcx = t113;

    // 0x181663459: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4674;

    // 0x181663460: add r15, r10
    r15 = t114;

    // 0x181663463: add r15, rbx
    r15 = v6497;

    // 0x181663470: add rax, r15
    rax = t115;

    // 0x181663473: add rax, qword ptr [rbp - 0x40]
    rax = v6515;

    // 0x18166347e: mov rax, qword ptr [rbp - 0x130]
    rax = v4114;

    // 0x18166348c: mov rax, rsi
    rax = v6487;

    // 0x18166348f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4752;

    // 0x181663496: sub rax, rdi
    rax = v6555;

    // 0x1816634a6: add rcx, qword ptr [rbp - 0x68]
    rcx = t116;

    // 0x1816634aa: imul rcx, qword ptr [rbp - 0x90]
    rcx = t117;

    // 0x1816634b2: add rcx, rdi
    rcx = v6585;

    // 0x1816634bc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4687;

    // 0x1816634f4: add rax, rcx
    rax = v6608;

    // 0x1816634fb: add rax, qword ptr [rbp - 0xd0]
    rax = t118;

    // 0x181663502: add rax, qword ptr [rbp - 0xc8]
    rax = t119;

    // 0x181663509: add rax, qword ptr [rbp - 0x28]
    rax = v6680;

    // 0x18166350d: add rax, r13
    rax = v6688;

    // 0x181663510: add rax, qword ptr [rbp - 0x48]
    rax = v6696;

    // 0x18166351e: add rcx, rax
    rcx = t120;

    // 0x181663521: add rcx, qword ptr [rbp - 0x18]
    rcx = t121;

    // 0x181663525: mov r12, r9
    r12 = v6099;

    // 0x18166352f: pop rbp
    rbp = v2057;

    // 0x1803f4419: mov rsp, r12
    rsp = v6730;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6091;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6216;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6315;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6350;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6437;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6472;

    // 0x1800efca0: sub rsp, 0x58
    rsp = 0x7fff001fef60;

    // 0x1800efca4: mov rdi, r9
    rdi = v6786;

    // 0x1800efca7: mov rbx, r8
    rbx = v6764;

    // 0x1800efcaf: mov r14, rcx
    r14 = v6772;

    // 0x1800efcbc: mov rdx, rcx
    rdx = v6772;

    // 0x1800efcc3: mov rbp, rdx
    rbp = v6961;

    // 0x1800efcca: mov rcx, rdx
    rcx = v6961;

    // 0x1800efcd4: xor rbp, rdx
    rbp = v6983;

    // 0x1800efcdb: xor rbp, r14
    rbp = v6997;

    // 0x1800efcde: mov r12, qword ptr [r9]
    r12 = 0x0;

    // 0x1800efce6: mov r13b, 1
    r13 = t122;

    // 0x1800efcf7: mov rax, qword ptr [rbx]
    rax = 0x0;

    // 0x1800efd04: imul r8, rbp
    r8 = 0x0;

    // 0x1800efd12: xor rdx, r8
    rdx = v7031;

    // 0x1800efd15: mov r15, r12
    r15 = v7008;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7010;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7010;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7054;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7060;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7060;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7083;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7089;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7089;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7112;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7118;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7118;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7141;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7147;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7147;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7170;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7176;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7176;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7199;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7205;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7205;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7228;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7234;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7234;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7257;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7263;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7263;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7286;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7292;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7292;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7315;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7321;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7321;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7344;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7350;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7350;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7373;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7379;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7379;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7402;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7408;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7408;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7431;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7437;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7437;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7460;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7466;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7466;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7489;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7495;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7495;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7518;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7524;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7524;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7547;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7553;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7553;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7576;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7582;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7582;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7605;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7611;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7611;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7634;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7640;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7640;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7663;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7669;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7669;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7692;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7698;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7698;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7721;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7727;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7727;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7750;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7756;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7756;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7779;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7785;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7785;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7808;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7814;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7814;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7837;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7843;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7843;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7866;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7872;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7872;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7895;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7901;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7901;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7924;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7930;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7930;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7953;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7959;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7959;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v7982;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v7988;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v7988;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8011;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8017;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8017;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8040;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8046;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8046;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8069;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8075;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8075;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8098;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8104;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8104;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8127;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8133;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8133;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8156;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8162;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8162;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8185;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8191;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8191;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8214;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8220;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8220;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8243;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8249;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8249;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8272;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8278;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8278;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8301;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8307;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8307;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8330;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8336;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8336;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8359;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8365;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8365;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8388;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8394;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8394;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8417;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8423;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8423;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8446;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8452;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8452;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8475;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8481;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8481;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8504;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8510;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8510;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8533;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8539;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8539;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8562;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8568;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8568;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8591;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8597;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8597;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8620;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8626;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8626;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8649;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8655;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8655;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8678;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8684;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8684;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8707;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8713;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8713;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8736;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8742;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8742;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8765;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8771;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8771;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8794;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8800;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8800;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8823;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8829;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8829;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8852;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8858;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8858;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8881;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8887;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8887;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8910;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8916;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8916;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8939;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8945;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8945;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8968;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v8974;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v8974;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v8997;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9003;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9003;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9026;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9032;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9032;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9055;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9061;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9061;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9084;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9090;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9090;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9113;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9119;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9119;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9142;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9148;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9148;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9171;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9177;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9177;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9200;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9206;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9206;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9229;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9235;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9235;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9258;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9264;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9264;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9287;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9293;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9293;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9316;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9322;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9322;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9345;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9351;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9351;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9374;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9380;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9380;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9403;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9409;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9409;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9432;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9438;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9438;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9461;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9467;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9467;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9490;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9496;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9496;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9519;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9525;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9525;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9548;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9554;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9554;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9577;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9583;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9583;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9606;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9612;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9612;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9635;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9641;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9641;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9664;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9670;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9670;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9693;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9699;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9699;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9722;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9728;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9728;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9751;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9757;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9757;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9780;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9786;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9786;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9809;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9815;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9815;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9838;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9844;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9844;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9867;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9873;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9873;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9896;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9902;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9902;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9925;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9931;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9931;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9954;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9960;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9960;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v9983;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v9989;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v9989;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10012;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10018;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10018;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10041;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10047;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10047;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10070;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10076;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10076;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10099;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10105;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10105;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10128;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10134;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10134;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10157;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10163;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10163;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10186;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10192;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10192;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10215;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10221;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10221;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10244;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10250;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10250;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10273;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10279;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10279;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10302;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10308;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10308;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10331;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10337;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10337;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10360;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10366;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10366;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10389;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10395;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10395;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10418;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10424;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10424;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10447;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10453;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10453;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10476;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10482;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10482;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10505;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10511;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10511;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10534;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10540;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10540;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10563;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10569;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10569;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10592;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10598;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10598;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10621;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10627;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10627;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10650;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10656;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10656;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10679;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10685;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10685;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10708;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10714;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10714;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10737;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10743;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10743;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10766;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10772;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10772;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10795;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10801;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10801;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10824;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10830;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10830;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10853;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10859;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10859;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10882;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10888;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10888;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10911;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10917;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10917;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10940;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10946;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10946;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10969;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v10975;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v10975;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v10998;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11004;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11004;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11027;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11033;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11033;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11056;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11062;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11062;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11085;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11091;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11091;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11114;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11120;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11120;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11143;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11149;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11149;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11172;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11178;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11178;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11201;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11207;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11207;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11230;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11236;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11236;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11259;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11265;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11265;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11288;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11294;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11294;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11317;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11323;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11323;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11346;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11352;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11352;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11375;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11381;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11381;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11404;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11410;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11410;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11433;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11439;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11439;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11462;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11468;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11468;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11491;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11497;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11497;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11520;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11526;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11526;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11549;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11555;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11555;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11578;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11584;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11584;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11607;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11613;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11613;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11636;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11642;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11642;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11665;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11671;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11671;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11694;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11700;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11700;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11723;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11729;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11729;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11752;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11758;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11758;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11781;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11787;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11787;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11810;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11816;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11816;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11839;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11845;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11845;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11868;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11874;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11874;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11897;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11903;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11903;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11926;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11932;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11932;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11955;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11961;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11961;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v11984;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v11990;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v11990;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12013;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12019;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12019;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12042;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12048;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12048;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12071;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12077;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12077;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12100;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12106;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12106;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12129;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12135;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12135;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12158;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12164;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12164;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12187;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12193;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12193;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12216;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12222;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12222;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12245;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12251;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12251;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12274;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12280;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12280;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12303;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12309;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12309;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12332;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12338;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12338;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12361;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12367;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12367;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12390;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12396;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12396;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12419;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12425;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12425;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12448;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12454;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12454;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12477;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12483;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12483;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12506;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12512;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12512;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12535;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12541;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12541;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12564;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12570;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12570;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12593;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12599;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12599;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12622;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12628;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12628;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12651;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12657;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12657;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12680;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12686;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12686;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12709;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12715;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12715;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12738;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12744;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12744;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12767;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12773;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12773;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12796;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12802;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12802;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12825;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12831;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12831;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12854;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12860;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12860;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12883;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12889;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12889;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12912;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12918;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12918;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12941;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12947;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12947;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12970;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v12976;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v12976;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v12999;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13005;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13005;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13028;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13034;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13034;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13057;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13063;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13063;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13086;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13092;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13092;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13115;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13121;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13121;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13144;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13150;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13150;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13173;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13179;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13179;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13202;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13208;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13208;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13231;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13237;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13237;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13260;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13266;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13266;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13289;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13295;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13295;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13318;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13324;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13324;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13347;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13353;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13353;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13376;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13382;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13382;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13405;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13411;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13411;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13434;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13440;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13440;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13463;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13469;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13469;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13492;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13498;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13498;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13521;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13527;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13527;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13550;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13556;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13556;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13579;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13585;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13585;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13608;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13614;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13614;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13637;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13643;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13643;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13666;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13672;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13672;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13695;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13701;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13701;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13724;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13730;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13730;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13753;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13759;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13759;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13782;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13788;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13788;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13811;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13817;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13817;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13840;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13846;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13846;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13869;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13875;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13875;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13898;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13904;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13904;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13927;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13933;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13933;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13956;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13962;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13962;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v13985;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v13991;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v13991;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14014;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14020;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14020;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14043;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14049;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14049;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14072;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14078;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14078;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14101;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14107;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14107;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14130;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14136;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14136;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14159;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14165;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14165;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14188;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14194;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14194;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14217;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14223;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14223;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14246;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14252;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14252;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14275;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14281;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14281;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14304;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14310;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14310;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14333;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14339;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14339;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14362;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14368;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14368;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14391;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14397;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14397;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14420;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14426;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14426;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14449;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14455;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14455;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14478;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14484;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14484;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14507;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14513;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14513;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14536;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14542;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14542;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14565;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14571;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14571;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14594;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14600;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14600;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14623;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14629;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14629;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14652;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14658;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14658;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14681;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14687;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14687;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14710;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14716;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14716;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14739;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14745;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14745;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14768;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14774;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14774;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14797;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14803;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14803;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14826;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14832;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14832;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14855;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14861;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14861;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14884;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14890;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14890;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14913;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14919;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14919;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14942;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14948;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14948;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v14971;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v14977;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v14977;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15000;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15006;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15006;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15029;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15035;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15035;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15058;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15064;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15064;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15087;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15093;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15093;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15116;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15122;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15122;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15145;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15151;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15151;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15174;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15180;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15180;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15203;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15209;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15209;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15232;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15238;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15238;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15261;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15267;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15267;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15290;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15296;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15296;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15319;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15325;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15325;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15348;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15354;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15354;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15377;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15383;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15383;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15406;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15412;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15412;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15435;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15441;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15441;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15464;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15470;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15470;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15493;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15499;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15499;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15522;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15528;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15528;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15551;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15557;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15557;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15580;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15586;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15586;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15609;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15615;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15615;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15638;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15644;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15644;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15667;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15673;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15673;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15696;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15702;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15702;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15725;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15731;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15731;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15754;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15760;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15760;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15783;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15789;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15789;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15812;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15818;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15818;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15841;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15847;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15847;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15870;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15876;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15876;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15899;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15905;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15905;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15928;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15934;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15934;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15957;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15963;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15963;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v15986;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v15992;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v15992;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16015;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16021;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16021;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16044;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16050;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16050;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16073;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16079;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16079;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16102;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16108;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16108;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16131;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16137;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16137;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16160;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16166;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16166;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16189;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16195;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16195;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16218;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16224;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16224;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16247;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16253;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16253;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16276;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16282;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16282;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16305;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16311;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16311;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16334;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16340;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16340;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16363;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16369;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16369;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16392;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16398;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16398;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16421;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16427;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16427;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16450;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16456;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16456;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16479;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16485;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16485;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16508;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16514;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16514;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16537;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16543;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16543;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16566;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16572;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16572;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16595;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16601;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16601;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16624;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16630;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16630;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16653;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16659;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16659;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16682;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16688;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16688;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16711;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16717;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16717;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16740;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16746;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16746;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16769;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16775;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16775;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16798;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16804;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16804;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16827;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16833;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16833;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16856;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16862;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16862;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16885;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16891;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16891;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16914;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16920;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16920;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16943;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16949;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16949;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v16972;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd18: mov rsi, rcx
    rsi = v16978;

    // 0x1800efd1f: cmovae r15, rcx
    r15 = v16978;

    // 0x1800efd28: cmovb rcx, rdx
    rcx = v17001;

    // 0x1800efd2c: setb r13b
    r13 = t123;

    // 0x1800efd30: mov rcx, qword ptr [rsi + rcx]
    rcx = 0x0;

    // 0x1800efd18: mov rsi, rcx
    rsi = v17007;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t124;
    *(uint8_t*)0x7fff001fee4e = t125;
    *(uint8_t*)0x7fff001fee4d = t126;
    *(uint8_t*)0x7fff001fee4c = t127;
    *(uint8_t*)0x7fff001fee4b = t128;
    *(uint8_t*)0x7fff001fee4a = t129;
    *(uint8_t*)0x7fff001fee49 = t130;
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
    *(uint8_t*)0x7fff001fee7f = t131;
    *(uint8_t*)0x7fff001fee7e = t132;
    *(uint8_t*)0x7fff001fee7d = t133;
    *(uint8_t*)0x7fff001fee7c = t134;
    *(uint8_t*)0x7fff001fee7b = t135;
    *(uint8_t*)0x7fff001fee7a = t136;
    *(uint8_t*)0x7fff001fee79 = t137;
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
    *(uint8_t*)0x7fff001fee27 = t138;
    *(uint8_t*)0x7fff001fee26 = t139;
    *(uint8_t*)0x7fff001fee25 = t140;
    *(uint8_t*)0x7fff001fee24 = t141;
    *(uint8_t*)0x7fff001fee23 = t142;
    *(uint8_t*)0x7fff001fee22 = t143;
    *(uint8_t*)0x7fff001fee21 = t144;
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
    *(uint8_t*)0x7fff001feebf = t145;
    *(uint8_t*)0x7fff001feebe = t146;
    *(uint8_t*)0x7fff001feebd = t147;
    *(uint8_t*)0x7fff001feebc = t148;
    *(uint8_t*)0x7fff001feebb = t149;
    *(uint8_t*)0x7fff001feeba = t150;
    *(uint8_t*)0x7fff001feeb9 = t151;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t152;
    *(uint8_t*)0x7fff001feec6 = t153;
    *(uint8_t*)0x7fff001feec5 = t154;
    *(uint8_t*)0x7fff001feec4 = t155;
    *(uint8_t*)0x7fff001feec3 = t156;
    *(uint8_t*)0x7fff001feec2 = t157;
    *(uint8_t*)0x7fff001feec1 = t158;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t159;
    *(uint8_t*)0x7fff001feee6 = t160;
    *(uint8_t*)0x7fff001feee5 = t161;
    *(uint8_t*)0x7fff001feee4 = t162;
    *(uint8_t*)0x7fff001feee3 = t163;
    *(uint8_t*)0x7fff001feee2 = t164;
    *(uint8_t*)0x7fff001feee1 = t165;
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
    *(uint8_t*)0x7fff001feeff = t166;
    *(uint8_t*)0x7fff001feefe = t167;
    *(uint8_t*)0x7fff001feefd = t168;
    *(uint8_t*)0x7fff001feefc = t169;
    *(uint8_t*)0x7fff001feefb = t170;
    *(uint8_t*)0x7fff001feefa = t171;
    *(uint8_t*)0x7fff001feef9 = t172;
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
    *(uint8_t*)0x7fff001fef0f = t173;
    *(uint8_t*)0x7fff001fef0e = t174;
    *(uint8_t*)0x7fff001fef0d = t175;
    *(uint8_t*)0x7fff001fef0c = t176;
    *(uint8_t*)0x7fff001fef0b = t177;
    *(uint8_t*)0x7fff001fef0a = t178;
    *(uint8_t*)0x7fff001fef09 = t179;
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
    *(uint8_t*)0x7fff001fef37 = t180;
    *(uint8_t*)0x7fff001fef36 = t181;
    *(uint8_t*)0x7fff001fef35 = t182;
    *(uint8_t*)0x7fff001fef34 = t183;
    *(uint8_t*)0x7fff001fef33 = t184;
    *(uint8_t*)0x7fff001fef32 = t185;
    *(uint8_t*)0x7fff001fef31 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef7f = t194;
    *(uint8_t*)0x7fff001fef7e = t195;
    *(uint8_t*)0x7fff001fef7d = t196;
    *(uint8_t*)0x7fff001fef7c = t197;
    *(uint8_t*)0x7fff001fef7b = t198;
    *(uint8_t*)0x7fff001fef7a = t199;
    *(uint8_t*)0x7fff001fef79 = t200;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t201;
    *(uint8_t*)0x7fff001fefbe = t202;
    *(uint8_t*)0x7fff001fefbd = t203;
    *(uint8_t*)0x7fff001fefbc = t204;
    *(uint8_t*)0x7fff001fefbb = t205;
    *(uint8_t*)0x7fff001fefba = t206;
    *(uint8_t*)0x7fff001fefb9 = t207;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040389f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181350dd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181350ddf: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x6779b7aeaa0ad2a3aa22d7a1fb62405;

    // 0x181350df5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18166283e: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181662854: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2815;

    // 0x18166287c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf7442043cbf054c6;

    // 0x181662883: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2856;

    // 0x18166289b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4ad87c0933dc928;

    // 0x1816628a2: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1816628af: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4ad87c0933dc927;

    // 0x1816628b5: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18166290a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x181662962: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3126;

    // 0x181662969: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3144;

    // 0x181662977: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2869;

    // 0x1816629b5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3243;

    // 0x1816629bc: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3261;

    // 0x181662a00: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd001889c67af75df;

    // 0x181662a06: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3360;

    // 0x181662a0d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3373;

    // 0x181662a1d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2d1d5a64d331ab9c;

    // 0x181662a54: mov ecx, esi
    *(bytes<0>*)<sym> = t208;

    // 0x181662a7f: mov ecx, eax
    *(bytes<0>*)<sym> = t209;

    // 0x181662a9b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t210;
    *(uint8_t*)0x7fff001fed8e = t211;
    *(uint8_t*)0x7fff001fed8d = t212;
    *(uint8_t*)0x7fff001fed8c = t213;
    *(uint8_t*)0x7fff001fed8b = t214;
    *(uint8_t*)0x7fff001fed8a = t215;
    *(uint8_t*)0x7fff001fed89 = t216;
    *(uint64_t*)0x7fff001fed88 = v3473;

    // 0x181662abf: mov ecx, esi
    *(bytes<0>*)<sym> = t217;

    // 0x181662aed: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3639;

    // 0x181662b1a: mov ecx, esi
    *(bytes<0>*)<sym> = t218;

    // 0x181662b35: cmp r11, rax
    *(bytes<0>*)<sym> = t219;

    // 0x181662b40: movzx eax, bl
    *(bytes<0>*)<sym> = t220;
    *(bytes<0>*)<sym> = t221;

    // 0x181662b43: and ecx, eax
    *(bytes<0>*)<sym> = t222;

    // 0x181662b45: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t223;
    *(uint8_t*)0x7fff001feda6 = t224;
    *(uint8_t*)0x7fff001feda5 = t225;
    *(uint8_t*)0x7fff001feda4 = t226;
    *(uint8_t*)0x7fff001feda3 = t227;
    *(uint8_t*)0x7fff001feda2 = t228;
    *(uint8_t*)0x7fff001feda1 = t229;
    *(uint64_t*)0x7fff001feda0 = v3753;

    // 0x181662b63: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3782;

    // 0x181662bbe: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x40;
    *(uint8_t*)0x7fff001fed0e = 0xd4;
    *(uint8_t*)0x7fff001fed0d = 0x15;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0xb3;
    *(uint8_t*)0x7fff001fed0a = 0x73;
    *(uint8_t*)0x7fff001fed09 = 0x1d;
    *(uint64_t*)0x7fff001fed08 = v3880;

    // 0x181662bd3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3904;

    // 0x181662bec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t230;
    *(uint8_t*)0x7fff001fee16 = t231;
    *(uint8_t*)0x7fff001fee15 = t232;
    *(uint8_t*)0x7fff001fee14 = t233;
    *(uint8_t*)0x7fff001fee13 = t234;
    *(uint8_t*)0x7fff001fee12 = t235;
    *(uint8_t*)0x7fff001fee11 = t236;
    *(uint64_t*)0x7fff001fee10 = v3940;

    // 0x181662bf4: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t237;
    *(uint8_t*)0x7fff001fedd6 = t238;
    *(uint8_t*)0x7fff001fedd5 = t239;
    *(uint8_t*)0x7fff001fedd4 = t240;
    *(uint8_t*)0x7fff001fedd3 = t241;
    *(uint8_t*)0x7fff001fedd2 = t242;
    *(uint8_t*)0x7fff001fedd1 = t243;
    *(uint64_t*)0x7fff001fedd0 = v3958;

    // 0x181662bfc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t244;
    *(uint8_t*)0x7fff001fedc6 = t245;
    *(uint8_t*)0x7fff001fedc5 = t246;
    *(uint8_t*)0x7fff001fedc4 = t247;
    *(uint8_t*)0x7fff001fedc3 = t248;
    *(uint8_t*)0x7fff001fedc2 = t249;
    *(uint8_t*)0x7fff001fedc1 = t250;
    *(uint64_t*)0x7fff001fedc0 = v3971;

    // 0x181662c1f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t251;
    *(uint8_t*)0x7fff001fedb6 = t252;
    *(uint8_t*)0x7fff001fedb5 = t253;
    *(uint8_t*)0x7fff001fedb4 = t254;
    *(uint8_t*)0x7fff001fedb3 = t255;
    *(uint8_t*)0x7fff001fedb2 = t256;
    *(uint8_t*)0x7fff001fedb1 = t257;
    *(uint64_t*)0x7fff001fedb0 = v4001;

    // 0x181662c26: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v4016;

    // 0x181662c2d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2813;

    // 0x181662c3e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t265;
    *(uint8_t*)0x7fff001fedbe = t266;
    *(uint8_t*)0x7fff001fedbd = t267;
    *(uint8_t*)0x7fff001fedbc = t268;
    *(uint8_t*)0x7fff001fedbb = t269;
    *(uint8_t*)0x7fff001fedba = t270;
    *(uint8_t*)0x7fff001fedb9 = t271;
    *(uint64_t*)0x7fff001fedb8 = v4048;

    // 0x181662c49: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t272;
    *(uint8_t*)0x7fff001fed7e = t273;
    *(uint8_t*)0x7fff001fed7d = t274;
    *(uint8_t*)0x7fff001fed7c = t275;
    *(uint8_t*)0x7fff001fed7b = t276;
    *(uint8_t*)0x7fff001fed7a = t277;
    *(uint8_t*)0x7fff001fed79 = t278;
    *(uint64_t*)0x7fff001fed78 = v4067;

    // 0x181662c65: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t279;
    *(uint8_t*)0x7fff001fedae = t280;
    *(uint8_t*)0x7fff001fedad = t281;
    *(uint8_t*)0x7fff001fedac = t282;
    *(uint8_t*)0x7fff001fedab = t283;
    *(uint8_t*)0x7fff001fedaa = t284;
    *(uint8_t*)0x7fff001feda9 = t285;
    *(uint64_t*)0x7fff001feda8 = v4093;

    // 0x181662c77: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t286;
    *(uint8_t*)0x7fff001fed06 = t287;
    *(uint8_t*)0x7fff001fed05 = t288;
    *(uint8_t*)0x7fff001fed04 = t289;
    *(uint8_t*)0x7fff001fed03 = t290;
    *(uint8_t*)0x7fff001fed02 = t291;
    *(uint8_t*)0x7fff001fed01 = t292;
    *(uint64_t*)0x7fff001fed00 = v4114;

    // 0x181662cc8: mov ecx, eax
    *(bytes<0>*)<sym> = t293;

    // 0x181662cd3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4210;

    // 0x181662ce1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v4239;

    // 0x181662ddf: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4544;

    // 0x181662df7: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
    *(uint64_t*)0x7fff001fee20 = v4567;

    // 0x181662e43: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb8ecb9b59173f1f7;

    // 0x181662e51: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x97;
    *(uint8_t*)0x7fff001fee06 = 0xbb;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0xa6;
    *(uint8_t*)0x7fff001fee03 = 0x24;
    *(uint8_t*)0x7fff001fee02 = 0x9b;
    *(uint8_t*)0x7fff001fee01 = 0xb5;
    *(uint64_t*)0x7fff001fee00 = v4674;

    // 0x181662e59: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v4687;

    // 0x181662e67: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t308;
    *(uint8_t*)0x7fff001fed36 = t309;
    *(uint8_t*)0x7fff001fed35 = t310;
    *(uint8_t*)0x7fff001fed34 = t311;
    *(uint8_t*)0x7fff001fed33 = t312;
    *(uint8_t*)0x7fff001fed32 = t313;
    *(uint8_t*)0x7fff001fed31 = t314;
    *(uint64_t*)0x7fff001fed30 = v4700;

    // 0x181662e75: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4713;

    // 0x181662e83: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4726;

    // 0x181662e91: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x3a;
    *(uint8_t*)0x7fff001fed46 = 0xa2;
    *(uint8_t*)0x7fff001fed45 = 0x2d;
    *(uint8_t*)0x7fff001fed44 = 0x7a;
    *(uint8_t*)0x7fff001fed43 = 0x1f;
    *(uint8_t*)0x7fff001fed42 = 0xb6;
    *(uint8_t*)0x7fff001fed41 = 0x24;
    *(uint64_t*)0x7fff001fed40 = v4739;

    // 0x181662e9f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4752;

    // 0x181662eb8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4769;

    // 0x181662ef3: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4816;

    // 0x181662f24: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xa0;
    *(uint8_t*)0x7fff001fed4e = 0x20;
    *(uint8_t*)0x7fff001fed4d = 0x10;
    *(uint8_t*)0x7fff001fed4c = 0xe7;
    *(uint8_t*)0x7fff001fed4b = 0xcd;
    *(uint8_t*)0x7fff001fed4a = 0xf9;
    *(uint8_t*)0x7fff001fed49 = 0xcb;
    *(uint64_t*)0x7fff001fed48 = v4310;

    // 0x181663009: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5162;

    // 0x181663058: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x98023811172cb239;

    // 0x181663061: add qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v4016;

    // 0x18166308a: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5323;

    // 0x1816630e2: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x181663113: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t322;
    *(uint8_t*)0x7fff001fedc6 = t323;
    *(uint8_t*)0x7fff001fedc5 = t324;
    *(uint8_t*)0x7fff001fedc4 = t325;
    *(uint8_t*)0x7fff001fedc3 = t326;
    *(uint8_t*)0x7fff001fedc2 = t327;
    *(uint8_t*)0x7fff001fedc1 = t328;
    *(uint64_t*)0x7fff001fedc0 = v5497;

    // 0x18166312d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v5526;

    // 0x18166313b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t336;
    *(uint8_t*)0x7fff001fedb6 = t337;
    *(uint8_t*)0x7fff001fedb5 = t338;
    *(uint8_t*)0x7fff001fedb4 = t339;
    *(uint8_t*)0x7fff001fedb3 = t340;
    *(uint8_t*)0x7fff001fedb2 = t341;
    *(uint8_t*)0x7fff001fedb1 = t342;
    *(uint64_t*)0x7fff001fedb0 = v5551;

    // 0x181663155: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v5572;

    // 0x18166315d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v5589;

    // 0x18166316f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t357;
    *(uint8_t*)0x7fff001fedae = t358;
    *(uint8_t*)0x7fff001fedad = t359;
    *(uint8_t*)0x7fff001fedac = t360;
    *(uint8_t*)0x7fff001fedab = t361;
    *(uint8_t*)0x7fff001fedaa = t362;
    *(uint8_t*)0x7fff001feda9 = t363;
    *(uint64_t*)0x7fff001feda8 = v5614;

    // 0x1816631a0: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x3d;
    *(uint8_t*)0x7fff001fedd6 = 0x25;
    *(uint8_t*)0x7fff001fedd5 = 0x82;
    *(uint8_t*)0x7fff001fedd4 = 0xb8;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0x86;
    *(uint8_t*)0x7fff001fedd1 = 0x28;
    *(uint64_t*)0x7fff001fedd0 = v5649;

    // 0x1816631bc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t364;
    *(uint8_t*)0x7fff001fed66 = t365;
    *(uint8_t*)0x7fff001fed65 = t366;
    *(uint8_t*)0x7fff001fed64 = t367;
    *(uint8_t*)0x7fff001fed63 = t368;
    *(uint8_t*)0x7fff001fed62 = t369;
    *(uint8_t*)0x7fff001fed61 = t370;
    *(uint64_t*)0x7fff001fed60 = v5690;

    // 0x1816631d7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t371;
    *(uint8_t*)0x7fff001fed6e = t372;
    *(uint8_t*)0x7fff001fed6d = t373;
    *(uint8_t*)0x7fff001fed6c = t374;
    *(uint8_t*)0x7fff001fed6b = t375;
    *(uint8_t*)0x7fff001fed6a = t376;
    *(uint8_t*)0x7fff001fed69 = t377;
    *(uint64_t*)0x7fff001fed68 = v5723;

    // 0x18166327c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5930;

    // 0x1816632b8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6008;

    // 0x1816632c0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6023;

    // 0x1816632f9: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6101;

    // 0x1816632fc: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t385;
    *(uint8_t*)0x7fff001fee7e = t386;
    *(uint8_t*)0x7fff001fee7d = t387;
    *(uint8_t*)0x7fff001fee7c = t388;
    *(uint8_t*)0x7fff001fee7b = t389;
    *(uint8_t*)0x7fff001fee7a = t390;
    *(uint8_t*)0x7fff001fee79 = t391;
    *(uint64_t*)0x7fff001fee78 = v6091;

    // 0x18166335b: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6216;

    // 0x1816633ab: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6315;

    // 0x1816633d5: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6350;

    // 0x181663428: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
    *(uint64_t*)0x7fff001fef08 = v6437;

    // 0x181663452: mov qword ptr [r9 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v6472;

    // 0x181663477: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t399;
    *(uint8_t*)0x7fff001fefde = t400;
    *(uint8_t*)0x7fff001fefdd = t401;
    *(uint8_t*)0x7fff001fefdc = t402;
    *(uint8_t*)0x7fff001fefdb = t403;
    *(uint8_t*)0x7fff001fefda = t404;
    *(uint8_t*)0x7fff001fefd9 = t405;
    *(uint64_t*)0x7fff001fefd8 = v6523;

    // 0x181663485: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t406;
    *(uint8_t*)0x7fff001fefe6 = t407;
    *(uint8_t*)0x7fff001fefe5 = t408;
    *(uint8_t*)0x7fff001fefe4 = t409;
    *(uint8_t*)0x7fff001fefe3 = t410;
    *(uint8_t*)0x7fff001fefe2 = t411;
    *(uint8_t*)0x7fff001fefe1 = t412;
    *(uint64_t*)0x7fff001fefe0 = v6542;

    // 0x1816634b5: mov qword ptr [r9 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t413;
    *(uint8_t*)0x7fff001fefee = t414;
    *(uint8_t*)0x7fff001fefed = t415;
    *(uint8_t*)0x7fff001fefec = t416;
    *(uint8_t*)0x7fff001fefeb = t417;
    *(uint8_t*)0x7fff001fefea = t418;
    *(uint8_t*)0x7fff001fefe9 = t419;
    *(uint64_t*)0x7fff001fefe8 = v6589;

    // 0x1816634de: mov qword ptr [r9 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v6620;

    // 0x1803f441c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1803f4421;

    // 0x1803f4429: call 0x1800efc94
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1803f442e;

    // 0x1800efc94: push r15
    *(uint8_t*)0x7fff001feff7 = t420;
    *(uint8_t*)0x7fff001feff6 = t421;
    *(uint8_t*)0x7fff001feff5 = t422;
    *(uint8_t*)0x7fff001feff4 = t423;
    *(uint8_t*)0x7fff001feff3 = t424;
    *(uint8_t*)0x7fff001feff2 = t425;
    *(uint8_t*)0x7fff001feff1 = t426;
    *(uint64_t*)0x7fff001feff0 = v6780;

    // 0x1800efc96: push r14
    *(uint8_t*)0x7fff001fefef = t427;
    *(uint8_t*)0x7fff001fefee = t428;
    *(uint8_t*)0x7fff001fefed = t429;
    *(uint8_t*)0x7fff001fefec = t430;
    *(uint8_t*)0x7fff001fefeb = t431;
    *(uint8_t*)0x7fff001fefea = t432;
    *(uint8_t*)0x7fff001fefe9 = t433;
    *(uint64_t*)0x7fff001fefe8 = v6784;

    // 0x1800efc98: push r13
    *(uint8_t*)0x7fff001fefe7 = t434;
    *(uint8_t*)0x7fff001fefe6 = t435;
    *(uint8_t*)0x7fff001fefe5 = t436;
    *(uint8_t*)0x7fff001fefe4 = t437;
    *(uint8_t*)0x7fff001fefe3 = t438;
    *(uint8_t*)0x7fff001fefe2 = t439;
    *(uint8_t*)0x7fff001fefe1 = t440;
    *(uint64_t*)0x7fff001fefe0 = v6804;

    // 0x1800efc9a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6794;

    // 0x1800efc9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t441;
    *(uint8_t*)0x7fff001fefd6 = t442;
    *(uint8_t*)0x7fff001fefd5 = t443;
    *(uint8_t*)0x7fff001fefd4 = t444;
    *(uint8_t*)0x7fff001fefd3 = t445;
    *(uint8_t*)0x7fff001fefd2 = t446;
    *(uint8_t*)0x7fff001fefd1 = t447;
    *(uint64_t*)0x7fff001fefd0 = v6800;

    // 0x1800efc9d: push rdi
    *(uint8_t*)0x7fff001fefcf = t448;
    *(uint8_t*)0x7fff001fefce = t449;
    *(uint8_t*)0x7fff001fefcd = t450;
    *(uint8_t*)0x7fff001fefcc = t451;
    *(uint8_t*)0x7fff001fefcb = t452;
    *(uint8_t*)0x7fff001fefca = t453;
    *(uint8_t*)0x7fff001fefc9 = t454;
    *(uint64_t*)0x7fff001fefc8 = v6758;

    // 0x1800efc9e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t455;
    *(uint8_t*)0x7fff001fefc6 = t456;
    *(uint8_t*)0x7fff001fefc5 = t457;
    *(uint8_t*)0x7fff001fefc4 = t458;
    *(uint8_t*)0x7fff001fefc3 = t459;
    *(uint8_t*)0x7fff001fefc2 = t460;
    *(uint8_t*)0x7fff001fefc1 = t461;
    *(uint64_t*)0x7fff001fefc0 = v6814;

    // 0x1800efc9f: push rbx
    *(uint8_t*)0x7fff001fefbf = t462;
    *(uint8_t*)0x7fff001fefbe = t463;
    *(uint8_t*)0x7fff001fefbd = t464;
    *(uint8_t*)0x7fff001fefbc = t465;
    *(uint8_t*)0x7fff001fefbb = t466;
    *(uint8_t*)0x7fff001fefba = t467;
    *(uint8_t*)0x7fff001fefb9 = t468;
    *(uint64_t*)0x7fff001fefb8 = v6792;

    // 0x1800efcaa: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v6774;

    // 0x1800efce9: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd1b: cmp qword ptr [rcx + 0x20], rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800efd34: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;
```
