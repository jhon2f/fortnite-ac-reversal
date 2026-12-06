# Devirtualized pseudocode — chain driver_1403a588d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a588d` |
| seed | `0xb2a018206f0d46df` |
| insns_emulated | `1071` |
| expected_insns | `927` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 955 |
| raw mem_writes | 1434 |
| stmts after lifting | 2389 |
| constant-only writes before fold | 1411 |
| constant-only writes after fold  | 1411 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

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
    t1 = (v3131 ^ v3129)
    t2 = (v3133 * v3129)
    t3 = (v3144 >> 0x3c)
    t4 = (v3153 >> 0x20)
    t5 = (v3155 >> (zext<64>(extract<7:0>(v3146)) & 0x3f))
    t6 = (v3162 ^ v3140)
    t7 = (v3192 * v3129)
    t8 = (v3207 ^ v3205)
    t9 = (v3211 * v3205)
   t10 = (v3222 >> 0x3c)
   t11 = (v3231 >> 0x20)
   t12 = (v3233 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
   t13 = (v3249 ^ v3247)
   t14 = (v3251 * v3247)
   t15 = (v3262 >> 0x3c)
   t16 = (v3271 >> 0x20)
   t17 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t18 = (v3240 ^ v3218)
   t19 = (v3287 * v3205)
   t20 = (v3280 ^ v3258)
   t21 = (v3298 * v3247)
   t22 = (v3203 ^ v3294)
   t23 = (v3327 + v3309)
   t24 = (v3305 ^ v3294)
   t25 = (v3344 ^ v3337)
   t26 = concat(0x0, ((v3358 == 0) ? 0x1 : 0x0))
   t27 = (v3386 ^ v3373)
   t28 = (v3388 * v3373)
   t29 = (v3399 >> 0x3c)
   t30 = (v3408 >> 0x20)
   t31 = (v3410 >> (zext<64>(extract<7:0>(v3401)) & 0x3f))
   t32 = (v3417 ^ v3395)
   t33 = (v3424 * v3373)
   t34 = (v3431 ^ v3294)
   t35 = (v3442 ^ v3435)
   t36 = concat(0x0, ((v3456 == 0) ? 0x1 : 0x0))
   t37 = (v3451 | v3353)
   t38 = concat(0x0, ((v3483 == 1) ? 0x1 : 0x0))
   t39 = (v3489 ^ v3487)
   t40 = (v3491 * v3487)
   t41 = (v3502 >> 0x3c)
   t42 = (v3511 >> 0x20)
   t43 = (v3513 >> (zext<64>(extract<7:0>(v3504)) & 0x3f))
   t44 = (v3520 ^ v3498)
   t45 = (v3527 * v3487)
   t46 = (v3534 ^ v3294)
   t47 = concat(0x0, ((v3567 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v3567 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3790)
   t50 = (v3329 * v3791)
   t51 = (v3908 - v3871)
   t52 = (v3918 + v3871)
   t53 = (v4246 - v4238)
   t54 = (v4256 + v4248)
   t55 = (v4294 ^ v4292)
   t56 = (v4296 * v4292)
   t57 = (v4307 >> 0x3c)
   t58 = (v4316 >> 0x20)
   t59 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t60 = (v4325 ^ v4303)
   t61 = (v4340 * v4292)
   t62 = (v4353 ^ v4351)
   t63 = (v4355 * v4351)
   t64 = (v4366 >> 0x3c)
   t65 = (v4375 >> 0x20)
   t66 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t67 = (v4384 ^ v4362)
   t68 = (v4391 * v4351)
   t69 = (v4347 ^ v4398)
   t70 = (v4409 ^ v4402)
   t71 = (v4420 ^ v4418)
   t72 = (v4422 * v4418)
   t73 = (v4433 >> 0x3c)
   t74 = (v4442 >> 0x20)
   t75 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t76 = (v4451 ^ v4429)
   t77 = (v4458 * v4418)
   t78 = (v4465 ^ v4398)
   t79 = (v4478 ^ v4476)
   t80 = (v4491 * v4476)
   t81 = (v4502 >> 0x3c)
   t82 = (v4511 >> 0x20)
   t83 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t84 = (v4527 ^ v4469)
   t85 = (v4529 | v4411)
   t86 = (v4520 ^ v4498)
   t87 = (v4543 * v4476)
   t88 = (v4550 ^ v4398)
   t89 = (v4561 ^ v4554)
   t90 = (v4583 - v4332)
   t91 = (v4563 | v4536)
   t92 = concat(0x0, ((v4622 == 1) ? 0x1 : 0x0))
   t93 = (v3582 ^ v4626)
   t94 = (v4628 * v4626)
   t95 = (v4639 >> 0x3c)
   t96 = (v4648 >> 0x20)
   t97 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t98 = (v4657 ^ v4635)
   t99 = (v4664 * v4626)
  t100 = (v4671 ^ v4398)
  t101 = (v4675 - v4332)
  t102 = (v4722 + v4714)
  t103 = (v5075 - v5067)
  t104 = (v5184 - v4332)
  t105 = (v5234 + v5226)
  t106 = (v5067 + v3569)
  t107 = (v5252 + v5273)
  t108 = (v5302 * v5304)
  t109 = (v5306 - v5310)
  t110 = (v5312 * v5320)
  t111 = (v5322 + v5310)
  t112 = (v5353 - v5326)
  t113 = (v5345 + v5355)
  t114 = (v5304 - v5326)
  t115 = (v5326 + v5373)
  t116 = (v5377 - v5373)
  t117 = (v5490 | v3360)
  t118 = (v5499 | v5492)
  t119 = (v5501 | v5371)
  t120 = (v5575 * v5571)
  t121 = (v5581 + v5577)
  t122 = (v5591 * v5593)
  t123 = (v5599 * v5595)
  t124 = (v5601 + v5593)
  t125 = (v5583 * v5613)
  t126 = (v5613 - v5593)
  t127 = (v5627 * v5595)
  t128 = (v5619 + v5629)
  t129 = (v5605 + v5641)
  t130 = (v5629 - v5641)
  t131 = (v5684 * v5571)
  t132 = (v5690 + v5686)
  t133 = (v5692 * v3584)
  t134 = (v5849 * v5571)
  t135 = (v5855 + v5851)
  t136 = (v5857 * v3612)
  t137 = (v5880 * v5571)
  t138 = (v5886 + v5882)
  t139 = (v5888 * v3638)
  t140 = (v6383 * v6385)
  t141 = (v6387 - v6391)
  t142 = (v6393 * v3791)
  t143 = (v6401 + v6391)
  t144 = -(v6405)
  t145 = (v6385 - v6405)
  t146 = (v6405 + v6423)
  t147 = (v6427 - v6423)
  t148 = (v6859 - v6857)
  t149 = (v6869 + v6861)
  t150 = (v6906 - v6904)
  t151 = -(v6904)
  t152 = (v6924 - v6926)
  t153 = (v6890 + v6928)
  t154 = (v6958 + v6950)
  t155 = (v6994 + v6992)
  t156 = (v6857 + v6926)
  t157 = (v7038 + v7030)
  t158 = (v7071 + v4675)
  t159 = (v7126 * v7128)
  t160 = (v7134 * v7128)
  t161 = (v7140 + v7136)
  t162 = (v7136 - v7150)
  t163 = (v7162 + v7154)
  t164 = (v7184 + v7176)
  t165 = (v7206 + v7198)
  t166 = (v7208 + 0x2b158)
  t167 = (v7236 + v7228)
  t168 = (v7130 + v7085)
  t169 = (v7250 + v7150)
  t170 = (v7298 + v7290)
  t171 = (v7300 + v5283)
  t172 = (v7398 * v7613)
  t173 = (v7619 >> 0x20)
  t174 = (v7628 >> 0x3c)
  t175 = (v7621 >> (zext<64>(extract<7:0>(v7630)) & 0x3f))
  t176 = (v7637 ^ v7615)
  t177 = (v7646 * v7613)
  t178 = (v7653 ^ v7609)
  t179 = (v7664 * v7657)
  t180 = (v7670 ^ v7666)
  t181 = concat(extract<63:8>(v7672), 0x0)
  t182 = concat(extract<63:8>(v7672), 0x8)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v3309)
  t268 = extract<55:48>(v3309)
  t269 = extract<47:40>(v3309)
  t270 = extract<39:32>(v3309)
  t271 = extract<31:24>(v3309)
  t272 = extract<23:16>(v3309)
  t273 = extract<15:8>(v3309)
  t274 = extract<63:56>(v3209)
  t275 = extract<55:48>(v3209)
  t276 = extract<47:40>(v3209)
  t277 = extract<39:32>(v3209)
  t278 = extract<31:24>(v3209)
  t279 = extract<23:16>(v3209)
  t280 = extract<15:8>(v3209)
  t281 = (v3538 - v3545)
  t282 = extract<63:56>(v3584)
  t283 = extract<55:48>(v3584)
  t284 = extract<47:40>(v3584)
  t285 = extract<39:32>(v3584)
  t286 = extract<31:24>(v3584)
  t287 = extract<23:16>(v3584)
  t288 = extract<15:8>(v3584)
  t289 = extract<63:56>(v3597)
  t290 = extract<55:48>(v3597)
  t291 = extract<47:40>(v3597)
  t292 = extract<39:32>(v3597)
  t293 = extract<31:24>(v3597)
  t294 = extract<23:16>(v3597)
  t295 = extract<15:8>(v3597)
  t296 = extract<63:56>(v3612)
  t297 = extract<55:48>(v3612)
  t298 = extract<47:40>(v3612)
  t299 = extract<39:32>(v3612)
  t300 = extract<31:24>(v3612)
  t301 = extract<23:16>(v3612)
  t302 = extract<15:8>(v3612)
  t303 = extract<63:56>(v3625)
  t304 = extract<55:48>(v3625)
  t305 = extract<47:40>(v3625)
  t306 = extract<39:32>(v3625)
  t307 = extract<31:24>(v3625)
  t308 = extract<23:16>(v3625)
  t309 = extract<15:8>(v3625)
  t310 = extract<63:56>(v3638)
  t311 = extract<55:48>(v3638)
  t312 = extract<47:40>(v3638)
  t313 = extract<39:32>(v3638)
  t314 = extract<31:24>(v3638)
  t315 = extract<23:16>(v3638)
  t316 = extract<15:8>(v3638)
  t317 = extract<63:56>(v3651)
  t318 = extract<55:48>(v3651)
  t319 = extract<47:40>(v3651)
  t320 = extract<39:32>(v3651)
  t321 = extract<31:24>(v3651)
  t322 = extract<23:16>(v3651)
  t323 = extract<15:8>(v3651)
  t324 = extract<63:56>(v3690)
  t325 = extract<55:48>(v3690)
  t326 = extract<47:40>(v3690)
  t327 = extract<39:32>(v3690)
  t328 = extract<31:24>(v3690)
  t329 = extract<23:16>(v3690)
  t330 = extract<15:8>(v3690)
  t331 = (extract<31:0>(v3748) & extract<31:0>(v3485))
  t332 = extract<63:56>(v3791)
  t333 = extract<55:48>(v3791)
  t334 = extract<47:40>(v3791)
  t335 = extract<39:32>(v3791)
  t336 = extract<31:24>(v3790)
  t337 = extract<23:16>(v3790)
  t338 = extract<15:8>(v3790)
  t339 = extract<63:56>(v3582)
  t340 = extract<55:48>(v3582)
  t341 = extract<47:40>(v3582)
  t342 = extract<39:32>(v3582)
  t343 = extract<31:24>(v3582)
  t344 = extract<23:16>(v3582)
  t345 = extract<15:8>(v3582)
  t346 = extract<63:56>(v4675)
  t347 = extract<55:48>(v4675)
  t348 = extract<47:40>(v4675)
  t349 = extract<39:32>(v4675)
  t350 = extract<31:24>(v4675)
  t351 = extract<23:16>(v4675)
  t352 = extract<15:8>(v4675)
  t353 = extract<63:56>(v4332)
  t354 = extract<55:48>(v4332)
  t355 = extract<47:40>(v4332)
  t356 = extract<39:32>(v4332)
  t357 = extract<31:24>(v4332)
  t358 = extract<23:16>(v4332)
  t359 = extract<15:8>(v4332)
  t360 = extract<63:56>(v5283)
  t361 = extract<55:48>(v5283)
  t362 = extract<47:40>(v5283)
  t363 = extract<39:32>(v5283)
  t364 = extract<31:24>(v5283)
  t365 = extract<23:16>(v5283)
  t366 = extract<15:8>(v5283)
  t367 = extract<63:56>(v5458)
  t368 = extract<55:48>(v5458)
  t369 = extract<47:40>(v5458)
  t370 = extract<39:32>(v5458)
  t371 = extract<31:24>(v5458)
  t372 = extract<23:16>(v5458)
  t373 = extract<15:8>(v5458)
  t374 = extract<63:56>(v5665)
  t375 = extract<55:48>(v5665)
  t376 = extract<47:40>(v5665)
  t377 = extract<39:32>(v5665)
  t378 = extract<31:24>(v5665)
  t379 = extract<23:16>(v5665)
  t380 = extract<15:8>(v5665)
  t381 = extract<63:56>(v5700)
  t382 = extract<55:48>(v5700)
  t383 = extract<47:40>(v5700)
  t384 = extract<39:32>(v5700)
  t385 = extract<31:24>(v5700)
  t386 = extract<23:16>(v5700)
  t387 = extract<15:8>(v5700)
  t388 = extract<63:56>(v5615)
  t389 = extract<55:48>(v5615)
  t390 = extract<47:40>(v5615)
  t391 = extract<39:32>(v5615)
  t392 = extract<31:24>(v5615)
  t393 = extract<23:16>(v5615)
  t394 = extract<15:8>(v5615)
  t395 = extract<63:56>(v5865)
  t396 = extract<55:48>(v5865)
  t397 = extract<47:40>(v5865)
  t398 = extract<39:32>(v5865)
  t399 = extract<31:24>(v5865)
  t400 = extract<23:16>(v5865)
  t401 = extract<15:8>(v5865)
  t402 = extract<63:56>(v6293)
  t403 = extract<55:48>(v6293)
  t404 = extract<47:40>(v6293)
  t405 = extract<39:32>(v6293)
  t406 = extract<31:24>(v6293)
  t407 = extract<23:16>(v6293)
  t408 = extract<15:8>(v6293)
  t409 = extract<63:56>(v5896)
  t410 = extract<55:48>(v5896)
  t411 = extract<47:40>(v5896)
  t412 = extract<39:32>(v5896)
  t413 = extract<31:24>(v5896)
  t414 = extract<23:16>(v5896)
  t415 = extract<15:8>(v5896)
  t416 = extract<63:56>(v6455)
  t417 = extract<55:48>(v6455)
  t418 = extract<47:40>(v6455)
  t419 = extract<39:32>(v6455)
  t420 = extract<31:24>(v6455)
  t421 = extract<23:16>(v6455)
  t422 = extract<15:8>(v6455)
  t423 = extract<63:56>(v6794)
  t424 = extract<55:48>(v6794)
  t425 = extract<47:40>(v6794)
  t426 = extract<39:32>(v6794)
  t427 = extract<31:24>(v6794)
  t428 = extract<23:16>(v6794)
  t429 = extract<15:8>(v6794)
  t430 = extract<63:56>(v7052)
  t431 = extract<55:48>(v7052)
  t432 = extract<47:40>(v7052)
  t433 = extract<39:32>(v7052)
  t434 = extract<31:24>(v7052)
  t435 = extract<23:16>(v7052)
  t436 = extract<15:8>(v7052)
  t437 = extract<63:56>(v7378)
  t438 = extract<55:48>(v7378)
  t439 = extract<47:40>(v7378)
  t440 = extract<39:32>(v7378)
  t441 = extract<31:24>(v7378)
  t442 = extract<23:16>(v7378)
  t443 = extract<15:8>(v7378)
  t444 = extract<63:56>(v7354)
  t445 = extract<55:48>(v7354)
  t446 = extract<47:40>(v7354)
  t447 = extract<39:32>(v7354)
  t448 = extract<31:24>(v7354)
  t449 = extract<23:16>(v7354)
  t450 = extract<15:8>(v7354)
  t451 = extract<63:56>(v7376)
  t452 = extract<55:48>(v7376)
  t453 = extract<47:40>(v7376)
  t454 = extract<39:32>(v7376)
  t455 = extract<31:24>(v7376)
  t456 = extract<23:16>(v7376)
  t457 = extract<15:8>(v7376)
  t458 = extract<63:56>(v7362)
  t459 = extract<55:48>(v7362)
  t460 = extract<47:40>(v7362)
  t461 = extract<39:32>(v7362)
  t462 = extract<31:24>(v7362)
  t463 = extract<23:16>(v7362)
  t464 = extract<15:8>(v7362)
  t465 = extract<63:56>(v7394)
  t466 = extract<55:48>(v7394)
  t467 = extract<47:40>(v7394)
  t468 = extract<39:32>(v7394)
  t469 = extract<31:24>(v7394)
  t470 = extract<23:16>(v7394)
  t471 = extract<15:8>(v7394)
  t472 = extract<63:56>(v7392)
  t473 = extract<55:48>(v7392)
  t474 = extract<47:40>(v7392)
  t475 = extract<39:32>(v7392)
  t476 = extract<31:24>(v7392)
  t477 = extract<23:16>(v7392)
  t478 = extract<15:8>(v7392)
  t479 = (v7672 - 0x40)
  t480 = (v7672 - 0x320)
  t481 = extract<63:56>(v7611)
  t482 = extract<55:48>(v7611)
  t483 = extract<47:40>(v7611)
  t484 = extract<39:32>(v7611)
  t485 = extract<31:24>(v7611)
  t486 = extract<23:16>(v7611)
  t487 = extract<15:8>(v7611)
  t488 = extract<63:56>(v7672)
  t489 = extract<55:48>(v7672)
  t490 = extract<47:40>(v7672)
  t491 = extract<39:32>(v7672)
  t492 = extract<31:24>(v7672)
  t493 = extract<23:16>(v7672)
  t494 = extract<15:8>(v7672)
  t495 = extract<63:56>(v7609)
  t496 = extract<55:48>(v7609)
  t497 = extract<47:40>(v7609)
  t498 = extract<39:32>(v7609)
  t499 = extract<31:24>(v7609)
  t500 = extract<23:16>(v7609)
  t501 = extract<15:8>(v7609)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020bffb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b804fc: mov rbp, rsp
    rbp = v2770;

    // 0x142b80506: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x142b8050b: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142b80513: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142b80532: mov rdx, rcx
    rdx = v2809;

    // 0x142b80558: mov r9, rdi
    r9 = v2854;

    // 0x142b8055b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142b80591: mov r14, r9
    r14 = v2856;

    // 0x142b805a9: add rax, rdx
    rax = v2939;

    // 0x142b805d6: imul rsi, r10
    rsi = v2983;

    // 0x142b805da: mov r13, r10
    r13 = v2888;

    // 0x142b805fa: add r9, rdx
    r9 = v3035;

    // 0x142b8063f: mov r9, rdx
    r9 = v3119;

    // 0x142b8064c: mov rdi, rbx
    rdi = v2792;

    // 0x142b8064f: xor rdi, rdx
    rdi = t1;

    // 0x142b80652: imul rdi, rdx
    rdi = t2;

    // 0x142b80656: mov rcx, rdi
    rcx = v3140;

    // 0x142b80659: shr rcx, 0x3c
    rcx = t3;

    // 0x142b8065d: mov r8, rdi
    r8 = v3140;

    // 0x142b80660: shr r8, 0x20
    r8 = t4;

    // 0x142b80664: shr r8, cl
    r8 = t5;

    // 0x142b80667: imul rsi, r10
    rsi = v3101;

    // 0x142b80672: xor r8, rdi
    r8 = t6;

    // 0x142b80675: imul r8, rdx
    r8 = t7;

    // 0x142b80679: mov r9, r8
    r9 = v3199;

    // 0x142b80686: mov rdi, rbx
    rdi = v2792;

    // 0x142b80689: mov r14, rbx
    r14 = v2792;

    // 0x142b8068c: xor rdi, rsi
    rdi = t8;

    // 0x142b8068f: imul rdi, rsi
    rdi = t9;

    // 0x142b80693: mov rcx, rdi
    rcx = v3218;

    // 0x142b80696: shr rcx, 0x3c
    rcx = t10;

    // 0x142b8069a: mov rdx, rdi
    rdx = v3218;

    // 0x142b8069d: shr rdx, 0x20
    rdx = t11;

    // 0x142b806a1: shr rdx, cl
    rdx = t12;

    // 0x142b806ae: mov r10, rbx
    r10 = v2792;

    // 0x142b806b1: xor r10, r8
    r10 = t13;

    // 0x142b806b4: imul r10, r8
    r10 = t14;

    // 0x142b806b8: mov rcx, r10
    rcx = v3258;

    // 0x142b806bb: shr rcx, 0x3c
    rcx = t15;

    // 0x142b806bf: mov r11, r10
    r11 = v3258;

    // 0x142b806c2: shr r11, 0x20
    r11 = t16;

    // 0x142b806c6: shr r11, cl
    r11 = t17;

    // 0x142b806c9: xor rdx, rdi
    rdx = t18;

    // 0x142b806cc: imul rdx, rsi
    rdx = t19;

    // 0x142b806d0: xor r11, r10
    r11 = t20;

    // 0x142b806d3: imul r11, r8
    r11 = t21;

    // 0x142b806d7: xor r9, rdx
    r9 = t22;

    // 0x142b806eb: add rbx, r9
    rbx = t23;

    // 0x142b806ee: xor r11, rdx
    r11 = t24;

    // 0x142b806fd: xor rdi, r11
    rdi = t25;

    // 0x142b80700: setne cl
    rcx = t26;

    // 0x142b8071b: mov r10, r14
    r10 = v3209;

    // 0x142b8071e: xor r10, r8
    r10 = t27;

    // 0x142b80721: imul r10, r8
    r10 = t28;

    // 0x142b80725: mov rcx, r10
    rcx = v3395;

    // 0x142b80728: shr rcx, 0x3c
    rcx = t29;

    // 0x142b8072c: mov r11, r10
    r11 = v3395;

    // 0x142b8072f: shr r11, 0x20
    r11 = t30;

    // 0x142b80733: shr r11, cl
    r11 = t31;

    // 0x142b80736: xor r11, r10
    r11 = t32;

    // 0x142b80739: imul r11, r8
    r11 = t33;

    // 0x142b8073d: xor r11, rdx
    r11 = t34;

    // 0x142b8074c: xor rcx, r11
    rcx = t35;

    // 0x142b8074f: setne sil
    rsi = t36;

    // 0x142b8075d: or rcx, rdi
    rcx = t37;

    // 0x142b80760: sete r8b
    r8 = t38;

    // 0x142b8076e: mov r11, r14
    r11 = v3209;

    // 0x142b80771: xor r11, rdi
    r11 = t39;

    // 0x142b80774: imul r11, rdi
    r11 = t40;

    // 0x142b80778: mov rcx, r11
    rcx = v3498;

    // 0x142b8077b: shr rcx, 0x3c
    rcx = t41;

    // 0x142b8077f: mov r15, r11
    r15 = v3498;

    // 0x142b80782: shr r15, 0x20
    r15 = t42;

    // 0x142b80786: shr r15, cl
    r15 = t43;

    // 0x142b80789: xor r15, r11
    r15 = t44;

    // 0x142b8078c: imul r15, rdi
    r15 = t45;

    // 0x142b80790: xor r15, rdx
    r15 = t46;

    // 0x142b807a4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b807af: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x142b807b4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142b807c0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b807cf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142b807d7: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142b807e3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142b807f2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142b80801: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b8082b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142b80863: setne dil
    rdi = t47;

    // 0x142b8086e: sete dl
    rdx = t48;

    // 0x142b80871: mov rdi, rdx
    rdi = v3746;

    // 0x142b8087e: mov rdx, rsi
    rdx = v3731;

    // 0x142b80881: xor rdx, rax
    rdx = v3750;

    // 0x142b80888: mov rcx, rdx
    rcx = v3761;

    // 0x142b8088f: mov r15, rdx
    r15 = v3761;

    // 0x142b80899: and edi, r8d
    rdi = t49;

    // 0x142b808b1: mov r8, rsi
    r8 = v3731;

    // 0x142b808b4: xor r8, rax
    r8 = v3820;

    // 0x142b808bb: mov rcx, r8
    rcx = v3831;

    // 0x142b808c2: mov rdx, r8
    rdx = v3831;

    // 0x142b808d3: imul rbx, rdi
    rbx = t50;

    // 0x142b808d7: mov r14, qword ptr [rbp - 0x10]
    r14 = v2796;

    // 0x142b808f6: sub rax, rbx
    rax = t51;

    // 0x142b808f9: imul rax, rcx
    rax = v3910;

    // 0x142b80921: mov r15, rsi
    r15 = v3731;

    // 0x142b80924: xor r15, r8
    r15 = v3959;

    // 0x142b8092b: mov rcx, r15
    rcx = v3970;

    // 0x142b80936: mov r12, r15
    r12 = v3970;

    // 0x142b8096f: mov r15, rsi
    r15 = v3731;

    // 0x142b80979: xor r15, r8
    r15 = v4056;

    // 0x142b80980: mov rcx, r15
    rcx = v4078;

    // 0x142b80987: mov r12, r15
    r12 = v4078;

    // 0x142b809c6: mov r12, rsi
    r12 = v3731;

    // 0x142b809c9: xor r12, r15
    r12 = v4169;

    // 0x142b809d0: mov rcx, r12
    rcx = v4180;

    // 0x142b809d7: mov rsi, r12
    rsi = v4180;

    // 0x142b809f2: add rax, rbx
    rax = t52;

    // 0x142b809f5: mov rcx, rsi
    rcx = v4220;

    // 0x142b809f8: sub rcx, rax
    rcx = t53;

    // 0x142b80a05: add rdx, rcx
    rdx = t54;

    // 0x142b80a19: mov rdi, rdx
    rdi = v4286;

    // 0x142b80a26: mov r15, r11
    r15 = v3582;

    // 0x142b80a29: xor r15, rsi
    r15 = t55;

    // 0x142b80a2c: imul r15, rsi
    r15 = t56;

    // 0x142b80a30: mov rcx, r15
    rcx = v4303;

    // 0x142b80a33: shr rcx, 0x3c
    rcx = t57;

    // 0x142b80a37: mov r8, r15
    r8 = v4303;

    // 0x142b80a3a: shr r8, 0x20
    r8 = t58;

    // 0x142b80a3e: shr r8, cl
    r8 = t59;

    // 0x142b80a41: add rdi, rax
    rdi = v4238;

    // 0x142b80a44: xor r8, r15
    r8 = t60;

    // 0x142b80a47: imul r8, rsi
    r8 = t61;

    // 0x142b80a55: mov r15, r11
    r15 = v3582;

    // 0x142b80a58: xor r15, rax
    r15 = t62;

    // 0x142b80a5b: imul r15, rax
    r15 = t63;

    // 0x142b80a5f: mov rcx, r15
    rcx = v4362;

    // 0x142b80a62: shr rcx, 0x3c
    rcx = t64;

    // 0x142b80a66: mov rsi, r15
    rsi = v4362;

    // 0x142b80a69: shr rsi, 0x20
    rsi = t65;

    // 0x142b80a6d: shr rsi, cl
    rsi = t66;

    // 0x142b80a70: xor rsi, r15
    rsi = t67;

    // 0x142b80a73: imul rsi, rax
    rsi = t68;

    // 0x142b80a77: xor r8, rsi
    r8 = t69;

    // 0x142b80a84: xor rax, r8
    rax = t70;

    // 0x142b80a91: mov r12, r11
    r12 = v3582;

    // 0x142b80a94: xor r12, r15
    r12 = t71;

    // 0x142b80a97: imul r12, r15
    r12 = t72;

    // 0x142b80a9b: mov rcx, r12
    rcx = v4429;

    // 0x142b80a9e: shr rcx, 0x3c
    rcx = t73;

    // 0x142b80aa2: mov r8, r12
    r8 = v4429;

    // 0x142b80aa5: shr r8, 0x20
    r8 = t74;

    // 0x142b80aa9: shr r8, cl
    r8 = t75;

    // 0x142b80aac: xor r8, r12
    r8 = t76;

    // 0x142b80aaf: imul r8, r15
    r8 = t77;

    // 0x142b80ab3: xor r8, rsi
    r8 = t78;

    // 0x142b80ac0: mov r12, r11
    r12 = v3582;

    // 0x142b80aca: xor r12, r15
    r12 = t79;

    // 0x142b80acd: imul r12, r15
    r12 = t80;

    // 0x142b80ad1: mov rcx, r12
    rcx = v4498;

    // 0x142b80ad4: shr rcx, 0x3c
    rcx = t81;

    // 0x142b80ad8: mov r13, r12
    r13 = v4498;

    // 0x142b80adb: shr r13, 0x20
    r13 = t82;

    // 0x142b80adf: shr r13, cl
    r13 = t83;

    // 0x142b80aec: xor rcx, r8
    rcx = t84;

    // 0x142b80aef: or rcx, rax
    rcx = t85;

    // 0x142b80af2: xor r13, r12
    r13 = t86;

    // 0x142b80af5: imul r13, r15
    r13 = t87;

    // 0x142b80af9: xor r13, rsi
    r13 = t88;

    // 0x142b80b06: xor r8, r13
    r8 = t89;

    // 0x142b80b09: mov rax, r14
    rax = v3875;

    // 0x142b80b0f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2856;

    // 0x142b80b23: sub rbx, rdi
    rbx = t90;

    // 0x142b80b35: or r8, rcx
    r8 = t91;

    // 0x142b80b38: sete r13b
    r13 = t92;

    // 0x142b80b46: xor r11, r8
    r11 = t93;

    // 0x142b80b49: imul r11, r8
    r11 = t94;

    // 0x142b80b4d: mov rcx, r11
    rcx = v4635;

    // 0x142b80b50: shr rcx, 0x3c
    rcx = t95;

    // 0x142b80b54: mov r15, r11
    r15 = v4635;

    // 0x142b80b57: shr r15, 0x20
    r15 = t96;

    // 0x142b80b5b: shr r15, cl
    r15 = t97;

    // 0x142b80b5e: xor r15, r11
    r15 = t98;

    // 0x142b80b61: imul r15, r8
    r15 = t99;

    // 0x142b80b65: xor r15, rsi
    r15 = t100;

    // 0x142b80b6f: sub r15, rdi
    r15 = t101;

    // 0x142b80b72: mov r9, rdi
    r9 = v4332;

    // 0x142b80b7c: sub r15, rbx
    r15 = v4693;

    // 0x142b80b89: add rsi, r15
    rsi = t102;

    // 0x142b80ba6: mov r11, r14
    r11 = v3875;

    // 0x142b80bb7: mov r8, r10
    r8 = v3610;

    // 0x142b80bba: xor r8, r12
    r8 = v4775;

    // 0x142b80bc1: mov rcx, r8
    rcx = v4786;

    // 0x142b80bc8: mov r15, r8
    r15 = v4786;

    // 0x142b80bdf: mov r8, r10
    r8 = v3610;

    // 0x142b80be2: xor r8, r13
    r8 = v4822;

    // 0x142b80be9: mov rcx, r8
    rcx = v4833;

    // 0x142b80bf0: mov rax, r8
    rax = v4833;

    // 0x142b80c12: mov r12, r10
    r12 = v3610;

    // 0x142b80c15: xor r12, r8
    r12 = v4884;

    // 0x142b80c1c: mov rcx, r12
    rcx = v4895;

    // 0x142b80c23: mov r13, r12
    r13 = v4895;

    // 0x142b80c5e: mov r15, r10
    r15 = v3610;

    // 0x142b80c68: xor r15, r8
    r15 = v4967;

    // 0x142b80c6f: mov rcx, r15
    rcx = v4989;

    // 0x142b80c76: mov r13, r15
    r13 = v4989;

    // 0x142b80ca5: add r13, r9
    r13 = v4701;

    // 0x142b80cb2: sub r15, r13
    r15 = t103;

    // 0x142b80cd3: xor r10, r8
    r10 = v5118;

    // 0x142b80cda: mov rcx, r10
    rcx = v5127;

    // 0x142b80ce1: mov r12, r10
    r12 = v5127;

    // 0x142b80cf5: mov r14, qword ptr [rbp - 8]
    r14 = v3043;

    // 0x142b80cf9: mov r9, qword ptr [rbp - 0x18]
    r9 = v3173;

    // 0x142b80d12: sub r12, qword ptr [rbp - 0xa0]
    r12 = t104;

    // 0x142b80d19: sub r12, rbx
    r12 = v5202;

    // 0x142b80d1c: sub r12, rsi
    r12 = v5210;

    // 0x142b80d1f: sub r12, r15
    r12 = v5218;

    // 0x142b80d2c: add rcx, r12
    rcx = t105;

    // 0x142b80d2f: add r13, qword ptr [rbp - 0x98]
    r13 = t106;

    // 0x142b80d36: add r13, r15
    r13 = v5244;

    // 0x142b80d3f: mov r9, rdx
    r9 = v5260;

    // 0x142b80d4c: add r13, rax
    r13 = t107;

    // 0x142b80d4f: add r13, rcx
    r13 = v5275;

    // 0x142b80d60: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3209;

    // 0x142b80d67: imul rax, rdi
    rax = t108;

    // 0x142b80d6b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3625;

    // 0x142b80d72: sub rax, rcx
    rax = t109;

    // 0x142b80d75: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3791;

    // 0x142b80d79: imul rax, rsi
    rax = t110;

    // 0x142b80d7d: add rax, rcx
    rax = t111;

    // 0x142b80d9a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x142b80d9e: sub rcx, rax
    rcx = t112;

    // 0x142b80da1: add rdx, rcx
    rdx = t113;

    // 0x142b80da4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3890;

    // 0x142b80da8: imul rdx, rcx
    rdx = v5363;

    // 0x142b80dac: sub rdi, rax
    rdi = t114;

    // 0x142b80daf: add rax, rdx
    rax = t115;

    // 0x142b80db2: sub rdi, rdx
    rdi = t116;

    // 0x142b80db5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4593;

    // 0x142b80db9: mov r11, qword ptr [rbp - 0x78]
    r11 = v4732;

    // 0x142b80dbd: or rbx, r11
    rbx = v5403;

    // 0x142b80dc0: mov r8, qword ptr [rbp - 0x80]
    r8 = v5085;

    // 0x142b80dc4: mov r10, r8
    r10 = v5412;

    // 0x142b80dc7: or r10, r9
    r10 = v5271;

    // 0x142b80dca: mov r14, r9
    r14 = v5271;

    // 0x142b80dcd: or r10, rbx
    r10 = v5405;

    // 0x142b80dd0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4268;

    // 0x142b80dd7: or r10, rdx
    r10 = v5432;

    // 0x142b80dde: mov r12, r10
    r12 = v5434;

    // 0x142b80de5: add rdi, rax
    rdi = v5385;

    // 0x142b80de8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x142b80df3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3733;

    // 0x142b80dfa: or rdi, qword ptr [rbp - 0xf8]
    rdi = t117;

    // 0x142b80e01: mov rax, qword ptr [rbp - 0xe0]
    rax = v3458;

    // 0x142b80e08: or rax, rdi
    rax = t118;

    // 0x142b80e0b: or rax, rcx
    rax = t119;

    // 0x142b80e0e: mov r10, rcx
    r10 = v5371;

    // 0x142b80e11: or rax, r8
    rax = v5508;

    // 0x142b80e14: mov r15, r8
    r15 = v5412;

    // 0x142b80e1b: or rax, rbx
    rax = v5517;

    // 0x142b80e1e: mov r13, r14
    r13 = v5423;

    // 0x142b80e25: or rax, r14
    rax = v5537;

    // 0x142b80e28: or rax, rdx
    rax = v5557;

    // 0x142b80e2b: mov r8, rax
    r8 = v5564;

    // 0x142b80e2e: mov r14, rdx
    r14 = v5432;

    // 0x142b80e3b: imul rax, r8
    rax = t120;

    // 0x142b80e49: add rcx, rax
    rcx = t121;

    // 0x142b80e4c: mov rax, rsi
    rax = v5320;

    // 0x142b80e4f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3582;

    // 0x142b80e56: imul rax, rdi
    rax = t122;

    // 0x142b80e64: imul rdx, rax
    rdx = t123;

    // 0x142b80e68: add rdx, rdi
    rdx = t124;

    // 0x142b80e6b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3597;

    // 0x142b80e72: imul rcx, rsi
    rcx = t125;

    // 0x142b80e76: sub rsi, rdi
    rsi = t126;

    // 0x142b80e83: imul rdi, rax
    rdi = t127;

    // 0x142b80e87: add rsi, rdi
    rsi = t128;

    // 0x142b80e8a: imul rsi, r10
    rsi = v5633;

    // 0x142b80e8e: add rdx, rsi
    rdx = t129;

    // 0x142b80e91: sub rdi, rsi
    rdi = t130;

    // 0x142b80e98: add rdi, rdx
    rdi = v5645;

    // 0x142b80ea9: imul rax, r8
    rax = t131;

    // 0x142b80eb7: add rdx, rax
    rdx = t132;

    // 0x142b80eba: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t133;

    // 0x142b80ecd: mov r12, r9
    r12 = v5466;

    // 0x142b80ede: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3610;

    // 0x142b80ee9: mov rsi, rbx
    rsi = v5405;

    // 0x142b80eec: or rsi, r10
    rsi = v5515;

    // 0x142b80eef: or rsi, r14
    rsi = v5740;

    // 0x142b80f00: mov rax, rsi
    rax = v5754;

    // 0x142b80f07: add rax, rdx
    rax = v5734;

    // 0x142b80f20: add rcx, rsi
    rcx = v5774;

    // 0x142b80f23: add r9, rsi
    r9 = v5774;

    // 0x142b80f26: mov rdx, r9
    rdx = v5796;

    // 0x142b80f2d: add rax, rcx
    rax = v5806;

    // 0x142b80f30: sub rdx, rcx
    rdx = v5804;

    // 0x142b80f37: add rdx, rax
    rdx = v5810;

    // 0x142b80f4c: imul rax, r8
    rax = t134;

    // 0x142b80f5a: add rcx, rax
    rcx = t135;

    // 0x142b80f5d: imul rcx, qword ptr [rbp - 0x28]
    rcx = t136;

    // 0x142b80f70: imul rax, r8
    rax = t137;

    // 0x142b80f7e: add r12, rax
    r12 = t138;

    // 0x142b80f81: imul r12, qword ptr [rbp - 0x108]
    r12 = t139;

    // 0x142b80f93: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3677;

    // 0x142b80f9a: mov rcx, rdi
    rcx = v5902;

    // 0x142b80fab: mov rax, rdi
    rax = v5902;

    // 0x142b80fb1: mov r10, rax
    r10 = v5914;

    // 0x142b80fb4: add rdx, rcx
    rdx = v5906;

    // 0x142b80fb7: mov r8, qword ptr [rbp - 0x60]
    r8 = v3664;

    // 0x142b80fbf: add r14, rdx
    r14 = v5921;

    // 0x142b80fc2: mov rax, qword ptr [rbp - 0x10]
    rax = v2796;

    // 0x142b80fcb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2995;

    // 0x142b80fe1: mov rax, qword ptr [rbp - 0x58]
    rax = v3946;

    // 0x142b80ff3: mov rcx, rax
    rcx = v6009;

    // 0x142b80ffd: mov rbx, rax
    rbx = v6033;

    // 0x142b81000: mov r11, rdx
    r11 = v6034;

    // 0x142b81003: or r11, rcx
    r11 = v6029;

    // 0x142b81013: mov r9, rax
    r9 = v6051;

    // 0x142b81016: mov rcx, rdx
    rcx = v6052;

    // 0x142b81023: mov rax, rbx
    rax = v6038;

    // 0x142b8102a: add rcx, rax
    rcx = v6064;

    // 0x142b8102d: mov rax, r11
    rax = v6042;

    // 0x142b81034: add rcx, rax
    rcx = v6078;

    // 0x142b81037: add r9, r10
    r9 = v5919;

    // 0x142b81055: mov rax, rdi
    rax = v5902;

    // 0x142b8105b: mov r10, rax
    r10 = v6116;

    // 0x142b8105e: add rdx, r14
    rdx = v6108;

    // 0x142b81065: add rsi, rdx
    rsi = v6123;

    // 0x142b8107a: mov rax, rbx
    rax = v6038;

    // 0x142b81080: mov r14, rax
    r14 = v6155;

    // 0x142b81083: mov rbx, rdx
    rbx = v6156;

    // 0x142b81086: add rbx, r15
    rbx = v6149;

    // 0x142b81089: add rbx, r11
    rbx = v6145;

    // 0x142b8108c: mov rax, qword ptr [rbp - 0x30]
    rax = v4773;

    // 0x142b81097: add r10, r14
    r10 = v6160;

    // 0x142b810a5: add r9, r10
    r9 = v6220;

    // 0x142b810af: mov rax, rdi
    rax = v5902;

    // 0x142b810bf: add rdx, r13
    rdx = v6240;

    // 0x142b810c2: mov rdi, r8
    rdi = v5929;

    // 0x142b810c9: add rdi, rdx
    rdi = v6253;

    // 0x142b810cc: add rax, r14
    rax = v6160;

    // 0x142b810d2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x142b810d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v5865;

    // 0x142b810e1: sub rax, r10
    rax = v6275;

    // 0x142b810e4: sbb rdi, rsi
    rdi = v6283;

    // 0x142b810ee: mov rsi, rdx
    rsi = v6291;

    // 0x142b810f1: mov rdx, qword ptr [rbp - 8]
    rdx = v5423;

    // 0x142b810fd: add rax, r9
    rax = v6224;

    // 0x142b81118: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3690;

    // 0x142b8111c: imul rax, rdx
    rax = t140;

    // 0x142b81120: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3651;

    // 0x142b81127: sub rax, rcx
    rax = t141;

    // 0x142b8112a: imul rax, qword ptr [rbp - 0x50]
    rax = t142;

    // 0x142b8112f: add rax, rcx
    rax = t143;

    // 0x142b81132: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3731;

    // 0x142b81139: sub rcx, rax
    rcx = t144;

    // 0x142b8113c: imul rcx, qword ptr [rbp - 0x48]
    rcx = v6415;

    // 0x142b81141: sub rdx, rax
    rdx = t145;

    // 0x142b81144: add rax, rcx
    rax = t146;

    // 0x142b81147: sub rdx, rcx
    rdx = t147;

    // 0x142b8114f: add rdx, rax
    rdx = v6435;

    // 0x142b81160: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3716;

    // 0x142b81167: mov rcx, rsi
    rcx = v6476;

    // 0x142b81178: mov rax, rsi
    rax = v6476;

    // 0x142b8117e: mov r9, rax
    r9 = v6488;

    // 0x142b81181: add rdx, rcx
    rdx = v6480;

    // 0x142b81184: mov r14, qword ptr [rbp - 0x138]
    r14 = v3703;

    // 0x142b8118f: add r11, rdx
    r11 = v6495;

    // 0x142b81192: mov rax, qword ptr [rbp - 0x58]
    rax = v6009;

    // 0x142b81196: mov rcx, rax
    rcx = v6517;

    // 0x142b811a0: mov r10, rax
    r10 = v6525;

    // 0x142b811a3: mov r8, rdx
    r8 = v6526;

    // 0x142b811a6: or r8, rcx
    r8 = v6521;

    // 0x142b811b3: mov r15, rax
    r15 = v6525;

    // 0x142b811c7: mov rdi, rax
    rdi = v6551;

    // 0x142b811ca: mov rcx, rdx
    rcx = v6552;

    // 0x142b811cd: add rcx, r15
    rcx = v6545;

    // 0x142b811d0: mov rax, r8
    rax = v6534;

    // 0x142b811d7: mov r15, r12
    r15 = v6549;

    // 0x142b811da: add rcx, rax
    rcx = v6570;

    // 0x142b811dd: add rdi, r9
    rdi = v6493;

    // 0x142b811ed: mov rax, rsi
    rax = v6476;

    // 0x142b811f3: mov r9, rax
    r9 = v6604;

    // 0x142b81204: add rdx, rax
    rdx = v6613;

    // 0x142b8120b: add r12, rdx
    r12 = v6617;

    // 0x142b81220: mov rax, r10
    rax = v6530;

    // 0x142b81226: mov r11, rax
    r11 = v6649;

    // 0x142b81229: mov r10, rdx
    r10 = v6650;

    // 0x142b8122c: add r10, r13
    r10 = v6643;

    // 0x142b8122f: add r10, r8
    r10 = v6639;

    // 0x142b81232: add r9, rax
    r9 = v6649;

    // 0x142b81238: mov rax, qword ptr [rbp - 0x30]
    rax = v6182;

    // 0x142b81244: add rdi, r9
    rdi = v6696;

    // 0x142b8124e: mov rax, rsi
    rax = v6476;

    // 0x142b81254: add rdx, rbx
    rdx = v6716;

    // 0x142b8125b: add r14, rdx
    r14 = v6727;

    // 0x142b8125e: add rax, r11
    rax = v6654;

    // 0x142b81264: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x142b81268: mov r8, qword ptr [rbp - 0x60]
    r8 = v6353;

    // 0x142b81273: sub rax, r9
    rax = v6747;

    // 0x142b81276: sbb r14, r12
    r14 = v6755;

    // 0x142b81279: mov r8, qword ptr [rbp - 0x68]
    r8 = v6455;

    // 0x142b81284: mov r11, qword ptr [rbp - 8]
    r11 = v5423;

    // 0x142b81290: add rax, rdi
    rax = v6700;

    // 0x142b812a4: mov r12, rdx
    r12 = v6763;

    // 0x142b812a7: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3309;

    // 0x142b812ae: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4220;

    // 0x142b812b5: sub rcx, rdi
    rcx = t148;

    // 0x142b812c2: add rax, rcx
    rax = t149;

    // 0x142b812e0: mov r15, qword ptr [rbp - 0x88]
    r15 = v4268;

    // 0x142b812eb: lea rdx, [rdi + rax]
    rdx = v6857;

    // 0x142b812ef: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5184;

    // 0x142b812f6: sub r9, rdx
    r9 = t150;

    // 0x142b812f9: neg rdx
    rdx = t151;

    // 0x142b812fc: mov rsi, rdx
    rsi = v6916;

    // 0x142b812ff: mov r8, qword ptr [rbp - 0x98]
    r8 = v3569;

    // 0x142b81306: sub rsi, r8
    rsi = t152;

    // 0x142b81309: add rcx, rsi
    rcx = t153;

    // 0x142b8130c: mov r14, qword ptr [rbp - 0x38]
    r14 = v5405;

    // 0x142b81314: sub rdx, rcx
    rdx = v6916;

    // 0x142b81321: add rsi, rdx
    rsi = t154;

    // 0x142b81324: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5085;

    // 0x142b8132c: mov rdx, r9
    rdx = v6908;

    // 0x142b8132f: sub rdx, rcx
    rdx = v6974;

    // 0x142b81332: sub rdx, rsi
    rdx = v6976;

    // 0x142b81335: mov r9, rdx
    r9 = v6984;

    // 0x142b81342: add rdx, r9
    rdx = t155;

    // 0x142b81345: add rdi, r8
    rdi = t156;

    // 0x142b81348: add rdi, rax
    rdi = v7004;

    // 0x142b8134b: add rdi, rcx
    rdi = v7012;

    // 0x142b8134e: mov rcx, rdi
    rcx = v7020;

    // 0x142b81351: add rcx, rsi
    rcx = v7028;

    // 0x142b8135e: add rax, rcx
    rax = t157;

    // 0x142b81365: add rax, rdx
    rax = v7040;

    // 0x142b8137a: add rax, qword ptr [rbp - 0x118]
    rax = t158;

    // 0x142b81386: mov r10, qword ptr [rbp - 0x148]
    r10 = v2858;

    // 0x142b8138d: mov rdx, r8
    rdx = v6926;

    // 0x142b813a0: add rcx, rax
    rcx = v7099;

    // 0x142b813b5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3791;

    // 0x142b813b9: imul rax, rcx
    rax = t159;

    // 0x142b813c7: imul rdx, rcx
    rdx = t160;

    // 0x142b813d5: add rcx, rdx
    rcx = t161;

    // 0x142b813d8: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7142;

    // 0x142b813dd: sub rdx, rcx
    rdx = t162;

    // 0x142b813ea: add rsi, rdx
    rsi = t163;

    // 0x142b813f1: sub rdx, rsi
    rdx = v7154;

    // 0x142b813fe: add rdi, rdx
    rdi = t164;

    // 0x142b81405: sub rdx, rdi
    rdx = v7176;

    // 0x142b81412: add r8, rdx
    r8 = t165;

    // 0x142b81415: add r8, 0x2b158
    r8 = t166;

    // 0x142b81420: sub rdx, r8
    rdx = v7198;

    // 0x142b8142d: add r9, rdx
    r9 = t167;

    // 0x142b81434: add rax, r10
    rax = t168;

    // 0x142b81437: add rax, rcx
    rax = t169;

    // 0x142b8143a: add rax, rsi
    rax = v7258;

    // 0x142b8143d: add rax, rdi
    rax = v7266;

    // 0x142b81440: add rax, r8
    rax = v7274;

    // 0x142b81443: add rax, r9
    rax = v7282;

    // 0x142b81450: add rcx, rax
    rcx = t170;

    // 0x142b81453: add rcx, qword ptr [rbp - 0x18]
    rcx = t171;

    // 0x142b8145e: pop rbp
    rbp = v2057;

    // 0x140396809: mov rsp, r12
    rsp = v6855;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5458;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5665;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5700;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5615;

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
    rax = v5830;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6293;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5896;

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
    rdx = v6794;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7348;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7398;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7342;

    // 0x14001ac3d: imul rdx, rax
    rdx = t172;

    // 0x14001ac41: mov r15, rdx
    r15 = v7615;

    // 0x14001ac44: shr r15, 0x20
    r15 = t173;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7615;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t174;

    // 0x14001ac4f: shr r15, cl
    r15 = t175;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t176;

    // 0x14001ac5f: imul r15, rax
    r15 = t177;

    // 0x14001ac63: xor r15, rbx
    r15 = t178;

    // 0x14001ac70: imul rax, r15
    rax = t179;

    // 0x14001ac7e: xor r8, rax
    r8 = t180;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7686;

    // 0x14027c200: mov rax, rcx
    rax = v7688;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t181;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t182;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a58a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020c00c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020c01d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b804fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b80551: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc10761609e4717a4;

    // 0x142b80563: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v2858;

    // 0x142b80577: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x166b730ce938f9fe;

    // 0x142b80588: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x166b730ce938f9fd;

    // 0x142b80594: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2856;

    // 0x142b805a2: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x142b805fd: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3043;

    // 0x142b8060b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x142b8066e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3173;

    // 0x142b806da: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t267;
    *(uint8_t*)0x7fff001fecf6 = t268;
    *(uint8_t*)0x7fff001fecf5 = t269;
    *(uint8_t*)0x7fff001fecf4 = t270;
    *(uint8_t*)0x7fff001fecf3 = t271;
    *(uint8_t*)0x7fff001fecf2 = t272;
    *(uint8_t*)0x7fff001fecf1 = t273;
    *(uint64_t*)0x7fff001fecf0 = v3309;

    // 0x142b80703: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x142b80714: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t274;
    *(uint8_t*)0x7fff001fed76 = t275;
    *(uint8_t*)0x7fff001fed75 = t276;
    *(uint8_t*)0x7fff001fed74 = t277;
    *(uint8_t*)0x7fff001fed73 = t278;
    *(uint8_t*)0x7fff001fed72 = t279;
    *(uint8_t*)0x7fff001fed71 = t280;
    *(uint64_t*)0x7fff001fed70 = v3209;

    // 0x142b80753: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3458;

    // 0x142b807a1: cmp r15, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x142b807a8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x91;
    *(uint8_t*)0x7fff001fed9e = 0x98;
    *(uint8_t*)0x7fff001fed9d = 0x39;
    *(uint8_t*)0x7fff001fed9c = 0xce;
    *(uint8_t*)0x7fff001fed9b = 0xb3;
    *(uint8_t*)0x7fff001fed9a = 0x19;
    *(uint8_t*)0x7fff001fed99 = 0x37;
    *(uint64_t*)0x7fff001fed98 = v3569;

    // 0x142b807b9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t282;
    *(uint8_t*)0x7fff001fed46 = t283;
    *(uint8_t*)0x7fff001fed45 = t284;
    *(uint8_t*)0x7fff001fed44 = t285;
    *(uint8_t*)0x7fff001fed43 = t286;
    *(uint8_t*)0x7fff001fed42 = t287;
    *(uint8_t*)0x7fff001fed41 = t288;
    *(uint64_t*)0x7fff001fed40 = v3584;

    // 0x142b807c8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t289;
    *(uint8_t*)0x7fff001fed4e = t290;
    *(uint8_t*)0x7fff001fed4d = t291;
    *(uint8_t*)0x7fff001fed4c = t292;
    *(uint8_t*)0x7fff001fed4b = t293;
    *(uint8_t*)0x7fff001fed4a = t294;
    *(uint8_t*)0x7fff001fed49 = t295;
    *(uint64_t*)0x7fff001fed48 = v3597;

    // 0x142b807df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v3612;

    // 0x142b807eb: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t303;
    *(uint8_t*)0x7fff001fed7e = t304;
    *(uint8_t*)0x7fff001fed7d = t305;
    *(uint8_t*)0x7fff001fed7c = t306;
    *(uint8_t*)0x7fff001fed7b = t307;
    *(uint8_t*)0x7fff001fed7a = t308;
    *(uint8_t*)0x7fff001fed79 = t309;
    *(uint64_t*)0x7fff001fed78 = v3625;

    // 0x142b807fa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t310;
    *(uint8_t*)0x7fff001fed2e = t311;
    *(uint8_t*)0x7fff001fed2d = t312;
    *(uint8_t*)0x7fff001fed2c = t313;
    *(uint8_t*)0x7fff001fed2b = t314;
    *(uint8_t*)0x7fff001fed2a = t315;
    *(uint8_t*)0x7fff001fed29 = t316;
    *(uint64_t*)0x7fff001fed28 = v3638;

    // 0x142b80809: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t317;
    *(uint8_t*)0x7fff001fed0e = t318;
    *(uint8_t*)0x7fff001fed0d = t319;
    *(uint8_t*)0x7fff001fed0c = t320;
    *(uint8_t*)0x7fff001fed0b = t321;
    *(uint8_t*)0x7fff001fed0a = t322;
    *(uint8_t*)0x7fff001fed09 = t323;
    *(uint64_t*)0x7fff001fed08 = v3651;

    // 0x142b80818: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3664;

    // 0x142b80824: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3677;

    // 0x142b80833: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v3690;

    // 0x142b8083f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3703;

    // 0x142b8084e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3716;

    // 0x142b80867: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3733;

    // 0x142b80899: and edi, r8d
    *(bytes<0>*)<sym> = t331;

    // 0x142b8089c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t332;
    *(uint8_t*)0x7fff001fede6 = t333;
    *(uint8_t*)0x7fff001fede5 = t334;
    *(uint8_t*)0x7fff001fede4 = t335;
    *(uint8_t*)0x7fff001fede3 = t336;
    *(uint8_t*)0x7fff001fede2 = t337;
    *(uint8_t*)0x7fff001fede1 = t338;
    *(uint64_t*)0x7fff001fede0 = v3791;

    // 0x142b808de: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2995;

    // 0x142b808e8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3890;

    // 0x142b8090c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa5a26ac58b4075c;

    // 0x142b80913: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3946;

    // 0x142b80932: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x142b80957: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xad8cc205b5813448;

    // 0x142b80961: mov dword ptr [rbp - 0x70], r8d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142b80972: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3731;

    // 0x142b809b2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b1599e1b3260bd4;

    // 0x142b809b9: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x142b809eb: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x4a;
    *(uint8_t*)0x7fff001fed16 = 0xd3;
    *(uint8_t*)0x7fff001fed15 = 0x97;
    *(uint8_t*)0x7fff001fed14 = 0x5b;
    *(uint8_t*)0x7fff001fed13 = 0xb1;
    *(uint8_t*)0x7fff001fed12 = 0xa;
    *(uint8_t*)0x7fff001fed11 = 0x50;
    *(uint64_t*)0x7fff001fed10 = v4220;

    // 0x142b80a0e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4268;

    // 0x142b80ac3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t339;
    *(uint8_t*)0x7fff001fed86 = t340;
    *(uint8_t*)0x7fff001fed85 = t341;
    *(uint8_t*)0x7fff001fed84 = t342;
    *(uint8_t*)0x7fff001fed83 = t343;
    *(uint8_t*)0x7fff001fed82 = t344;
    *(uint8_t*)0x7fff001fed81 = t345;
    *(uint64_t*)0x7fff001fed80 = v3582;

    // 0x142b80b2a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4593;

    // 0x142b80b68: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t346;
    *(uint8_t*)0x7fff001fed1e = t347;
    *(uint8_t*)0x7fff001fed1d = t348;
    *(uint8_t*)0x7fff001fed1c = t349;
    *(uint8_t*)0x7fff001fed1b = t350;
    *(uint8_t*)0x7fff001fed1a = t351;
    *(uint8_t*)0x7fff001fed19 = t352;
    *(uint64_t*)0x7fff001fed18 = v4675;

    // 0x142b80b75: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t353;
    *(uint8_t*)0x7fff001fed96 = t354;
    *(uint8_t*)0x7fff001fed95 = t355;
    *(uint8_t*)0x7fff001fed94 = t356;
    *(uint8_t*)0x7fff001fed93 = t357;
    *(uint8_t*)0x7fff001fed92 = t358;
    *(uint8_t*)0x7fff001fed91 = t359;
    *(uint64_t*)0x7fff001fed90 = v4332;

    // 0x142b80b8f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4732;

    // 0x142b80ba3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa82424863dddaacc;

    // 0x142b80c61: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3610;

    // 0x142b80c9d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4773;

    // 0x142b80cb9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5085;

    // 0x142b80cfd: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v5160;

    // 0x142b80d0b: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xdc;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x1c;
    *(uint8_t*)0x7fff001fed64 = 0x1c;
    *(uint8_t*)0x7fff001fed63 = 0xfc;
    *(uint8_t*)0x7fff001fed62 = 0xa0;
    *(uint8_t*)0x7fff001fed61 = 0x65;
    *(uint64_t*)0x7fff001fed60 = v5184;

    // 0x142b80d52: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t360;
    *(uint8_t*)0x7fff001fee1e = t361;
    *(uint8_t*)0x7fff001fee1d = t362;
    *(uint8_t*)0x7fff001fee1c = t363;
    *(uint8_t*)0x7fff001fee1b = t364;
    *(uint8_t*)0x7fff001fee1a = t365;
    *(uint8_t*)0x7fff001fee19 = t366;
    *(uint64_t*)0x7fff001fee18 = v5283;

    // 0x142b80de1: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5434;

    // 0x142b80dec: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t360;
    *(uint8_t*)0x7fff001fee46 = t361;
    *(uint8_t*)0x7fff001fee45 = t362;
    *(uint8_t*)0x7fff001fee44 = t363;
    *(uint8_t*)0x7fff001fee43 = t364;
    *(uint8_t*)0x7fff001fee42 = t365;
    *(uint8_t*)0x7fff001fee41 = t366;
    *(uint64_t*)0x7fff001fee40 = v5283;

    // 0x142b80def: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v5458;

    // 0x142b80e17: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5405;

    // 0x142b80e21: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v5423;

    // 0x142b80e9b: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v5665;

    // 0x142b80ec2: mov qword ptr [r9 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
    *(uint64_t*)0x7fff001fee90 = v5700;

    // 0x142b80ec6: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
    *(uint64_t*)0x7fff001feec8 = v5615;

    // 0x142b80f3a: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5830;

    // 0x142b80f62: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t395;
    *(uint8_t*)0x7fff001fee0e = t396;
    *(uint8_t*)0x7fff001fee0d = t397;
    *(uint8_t*)0x7fff001fee0c = t398;
    *(uint8_t*)0x7fff001fee0b = t399;
    *(uint8_t*)0x7fff001fee0a = t400;
    *(uint8_t*)0x7fff001fee09 = t401;
    *(uint64_t*)0x7fff001fee08 = v5865;

    // 0x142b80fef: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6009;

    // 0x142b81093: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6182;

    // 0x142b810da: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v6293;

    // 0x142b810e7: mov qword ptr [rdx + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
    *(uint64_t*)0x7fff001fef60 = v5896;

    // 0x142b81103: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6353;

    // 0x142b81107: mov qword ptr [rsi + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6345;

    // 0x142b81152: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v6455;

    // 0x142b8126c: mov qword ptr [rdx + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v6765;

    // 0x142b8127d: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v6794;

    // 0x142b81296: mov qword ptr [rdx + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v6817;

    // 0x142b8129d: mov qword ptr [rdx + 0x180], r14
    *(uint64_t*)0x7fff001fefc0 = v6825;

    // 0x142b81368: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t430;
    *(uint8_t*)0x7fff001fefde = t431;
    *(uint8_t*)0x7fff001fefdd = t432;
    *(uint8_t*)0x7fff001fefdc = t433;
    *(uint8_t*)0x7fff001fefdb = t434;
    *(uint8_t*)0x7fff001fefda = t435;
    *(uint8_t*)0x7fff001fefd9 = t436;
    *(uint64_t*)0x7fff001fefd8 = v7052;

    // 0x142b813a3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7107;

    // 0x14039680c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140396811;

    // 0x140396819: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x14039681d;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t437;
    *(uint8_t*)0x7fff001feff6 = t438;
    *(uint8_t*)0x7fff001feff5 = t439;
    *(uint8_t*)0x7fff001feff4 = t440;
    *(uint8_t*)0x7fff001feff3 = t441;
    *(uint8_t*)0x7fff001feff2 = t442;
    *(uint8_t*)0x7fff001feff1 = t443;
    *(uint64_t*)0x7fff001feff0 = v7378;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t444;
    *(uint8_t*)0x7fff001fefee = t445;
    *(uint8_t*)0x7fff001fefed = t446;
    *(uint8_t*)0x7fff001fefec = t447;
    *(uint8_t*)0x7fff001fefeb = t448;
    *(uint8_t*)0x7fff001fefea = t449;
    *(uint8_t*)0x7fff001fefe9 = t450;
    *(uint64_t*)0x7fff001fefe8 = v7354;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v7376;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7352;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t458;
    *(uint8_t*)0x7fff001fefd6 = t459;
    *(uint8_t*)0x7fff001fefd5 = t460;
    *(uint8_t*)0x7fff001fefd4 = t461;
    *(uint8_t*)0x7fff001fefd3 = t462;
    *(uint8_t*)0x7fff001fefd2 = t463;
    *(uint8_t*)0x7fff001fefd1 = t464;
    *(uint64_t*)0x7fff001fefd0 = v7362;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t465;
    *(uint8_t*)0x7fff001fefce = t466;
    *(uint8_t*)0x7fff001fefcd = t467;
    *(uint8_t*)0x7fff001fefcc = t468;
    *(uint8_t*)0x7fff001fefcb = t469;
    *(uint8_t*)0x7fff001fefca = t470;
    *(uint8_t*)0x7fff001fefc9 = t471;
    *(uint64_t*)0x7fff001fefc8 = v7394;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t472;
    *(uint8_t*)0x7fff001fefc6 = t473;
    *(uint8_t*)0x7fff001fefc5 = t474;
    *(uint8_t*)0x7fff001fefc4 = t475;
    *(uint8_t*)0x7fff001fefc3 = t476;
    *(uint8_t*)0x7fff001fefc2 = t477;
    *(uint8_t*)0x7fff001fefc1 = t478;
    *(uint64_t*)0x7fff001fefc0 = v7392;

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
    *(bytes<0>*)<sym> = t479;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t480;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
    *(uint64_t*)0x7fff001fee90 = v7611;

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
    *(uint64_t*)0x7fff001fee80 = v7713;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t488;
    *(uint8_t*)0x7fff001fee7e = t489;
    *(uint8_t*)0x7fff001fee7d = t490;
    *(uint8_t*)0x7fff001fee7c = t491;
    *(uint8_t*)0x7fff001fee7b = t492;
    *(uint8_t*)0x7fff001fee7a = t493;
    *(uint8_t*)0x7fff001fee79 = t494;
    *(uint64_t*)0x7fff001fee78 = v7672;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7715;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7688;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7709;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
    *(uint64_t*)0x7fff001fee20 = v7609;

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
