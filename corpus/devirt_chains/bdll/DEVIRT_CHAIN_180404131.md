# Devirtualized pseudocode — chain bdll_180404131

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180404131` |
| seed | `0x9cebbecaa906de52` |
| insns_emulated | `1081` |
| expected_insns | `943` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 944 |
| raw mem_writes | 1390 |
| stmts after lifting | 2334 |
| constant-only writes before fold | 1317 |
| constant-only writes after fold  | 1317 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2792)
    t2 = (v2849 + v2842)
    t3 = (v2865 + v2857)
    t4 = (v2900 - v2792)
    t5 = (v2902 - v2875)
    t6 = (v2929 + v2875)
    t7 = (v3098 ^ v3096)
    t8 = (v3100 * v3096)
    t9 = (v3111 >> 0x3c)
   t10 = (v3120 >> 0x20)
   t11 = (v3122 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t12 = (v3138 ^ v3136)
   t13 = (v3140 * v3136)
   t14 = (v3151 >> 0x3c)
   t15 = (v3160 >> 0x20)
   t16 = (v3162 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
   t17 = (v3129 ^ v3107)
   t18 = (v3176 * v3096)
   t19 = (v3169 ^ v3147)
   t20 = (v3187 * v3136)
   t21 = (v3200 ^ v3198)
   t22 = (v3202 * v3198)
   t23 = (v3213 >> 0x3c)
   t24 = (v3222 >> 0x20)
   t25 = (v3224 >> (zext<64>(extract<7:0>(v3215)) & 0x3f))
   t26 = (v3231 ^ v3209)
   t27 = (v3238 * v3198)
   t28 = (v2946 + v2792)
   t29 = -(v2946)
   t30 = (v3183 ^ v3194)
   t31 = (v3281 + v3263)
   t32 = (v3245 ^ v3194)
   t33 = concat(0x0, ((v3320 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3320 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3337)
   t36 = (v3360 ^ v3347)
   t37 = (v3362 * v3347)
   t38 = (v3373 >> 0x3c)
   t39 = (v3382 >> 0x20)
   t40 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t41 = (v3391 ^ v3369)
   t42 = (v3398 * v3347)
   t43 = (v3405 ^ v3194)
   t44 = concat(0x0, ((v3438 == 0) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v3438 == 1) ? 0x1 : 0x0))
   t46 = (v3014 ^ v3462)
   t47 = (v3464 * v3462)
   t48 = (v3475 >> 0x3c)
   t49 = (v3484 >> 0x20)
   t50 = (v3486 >> (zext<64>(extract<7:0>(v3477)) & 0x3f))
   t51 = (v3493 ^ v3471)
   t52 = (v3500 * v3462)
   t53 = (v3507 ^ v3194)
   t54 = zext<?>(v3518)
   t55 = zext<?>(v3521)
   t56 = concat(0x0, ((v3551 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v3551 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3700)
   t59 = zext<?>(v3812)
   t60 = (v3283 * v3813)
   t61 = (v3859 - v3831)
   t62 = (v3869 + v3831)
   t63 = (v4204 - v4196)
   t64 = (v4214 + v4206)
   t65 = (v4351 - v4228)
   t66 = (v4701 - v4228)
   t67 = (v4703 - v4374)
   t68 = (v4723 ^ v4719)
   t69 = (v4725 * v4719)
   t70 = (v4736 >> 0x3c)
   t71 = (v4745 >> 0x20)
   t72 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t73 = (v4761 + v4711)
   t74 = (v4754 ^ v4732)
   t75 = (v4771 * v4719)
   t76 = (v4784 ^ v4782)
   t77 = (v4786 * v4782)
   t78 = (v4797 >> 0x3c)
   t79 = (v4806 >> 0x20)
   t80 = (v4808 >> (zext<64>(extract<7:0>(v4799)) & 0x3f))
   t81 = (v4815 ^ v4793)
   t82 = (v4822 * v4782)
   t83 = (v4861 + v4228)
   t84 = (v4877 - v4869)
   t85 = (v4829 ^ v4778)
   t86 = concat(0x0, ((v4937 == 1) ? 0x1 : 0x0))
   t87 = (v4943 ^ v4941)
   t88 = (v4945 * v4941)
   t89 = (v4956 >> 0x3c)
   t90 = (v4965 >> 0x20)
   t91 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t92 = (v4974 ^ v4952)
   t93 = (v4981 * v4941)
   t94 = (v4988 ^ v4778)
   t95 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
   t96 = (v5027 ^ v5025)
   t97 = (v5029 * v5025)
   t98 = (v5040 >> 0x3c)
   t99 = (v5049 >> 0x20)
  t100 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t101 = (v5058 ^ v5036)
  t102 = (v5082 * v5025)
  t103 = (v5089 ^ v4778)
  t104 = concat(0x0, ((v5108 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5114)
  t106 = (v5144 * v5152)
  t107 = (v5169 - v5154)
  t108 = (v5179 + v5171)
  t109 = (v5200 + v4721)
  t110 = (v4721 ^ v5221)
  t111 = (v5223 * v5221)
  t112 = (v5234 >> 0x3c)
  t113 = (v5243 >> 0x20)
  t114 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
  t115 = (v5252 ^ v5230)
  t116 = (v5259 * v5221)
  t117 = (v5266 ^ v4778)
  t118 = (v5281 + v5270)
  t119 = (v5270 - v4228)
  t120 = (v5308 - v4374)
  t121 = (v5342 + v5334)
  t122 = (v4869 + v5279)
  t123 = (v5368 + v5360)
  t124 = (v5540 * v5152)
  t125 = (v5512 - v5550)
  t126 = (v5554 + v5562)
  t127 = (v5572 + v5550)
  t128 = (v5595 - v5578)
  t129 = (v5597 + v5588)
  t130 = (v5613 * v5615)
  t131 = (v5615 - v5578)
  t132 = (v5621 + v5562)
  t133 = (v5664 + v5643)
  t134 = (v5676 - v5674)
  t135 = (v5686 + v5674)
  t136 = (v5698 * v5700)
  t137 = (v5700 - v5690)
  t138 = (v5629 - v5729)
  t139 = (v5836 * v5548)
  t140 = (v5842 + v5838)
  t141 = (v5838 - v5852)
  t142 = (v5875 + v5867)
  t143 = (v5908 + v5900)
  t144 = (v5900 - v5920)
  t145 = (v5943 + v5935)
  t146 = (v5702 - v5690)
  t147 = (v5690 + v5982)
  t148 = (v5986 - v5982)
  t149 = (v5706 - v5982)
  t150 = (v6063 | v3685)
  t151 = (v5576 | v6082)
  t152 = (v6084 | v6065)
  t153 = (v6197 - v6205)
  t154 = (v6225 | v6082)
  t155 = (v6227 | v5429)
  t156 = (v5617 - v5578)
  t157 = (v6303 - v5714)
  t158 = (v6321 + v6329)
  t159 = (v5578 + v5729)
  t160 = (v6383 + v6375)
  t161 = (v6418 * v6420)
  t162 = (v6469 - v6451)
  t163 = (v6451 + v5154)
  t164 = (v6493 + v6485)
  t165 = (v6495 + v6483)
  t166 = zext<?>(v6560)
  t167 = zext<?>(v6563)
  t168 = zext<?>(v6571)
  t169 = (v6583 + v3263)
  t170 = (v6624 * v3813)
  t171 = (v6626 + v6630)
  t172 = zext<?>(v6670)
  t173 = zext<?>(v6673)
  t174 = zext<?>(v6682)
  t175 = zext<?>(v6687)
  t176 = zext<?>(v6698)
  t177 = zext<?>(v6746)
  t178 = zext<?>(v6780)
  t179 = (v6591 >> 0x20)
  t180 = zext<?>(v6824)
  t181 = zext<?>(v6833)
  t182 = zext<?>(v6838)
  t183 = zext<?>(v6854)
  t184 = zext<?>(v6877)
  t185 = zext<?>(v6900)
  t186 = (v6957 + v6949)
  t187 = (v6992 + v6984)
  t188 = zext<?>(v7055)
  t189 = zext<?>(v7070)
  t190 = zext<?>(v7194)
  t191 = zext<?>(v7197)
  t192 = -(v7244)
  t193 = (v7352 * v7345)
  t194 = (v7358 + v7354)
  t195 = (v7507 >> 0x20)
  t196 = (v6632 + v5852)
  t197 = (v7533 + v5920)
  t198 = (v7573 + v7565)
  t199 = (v7575 + v5393)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2247)
  t257 = extract<55:48>(v2247)
  t258 = extract<47:40>(v2247)
  t259 = extract<39:32>(v2247)
  t260 = extract<31:24>(v2247)
  t261 = extract<23:16>(v2247)
  t262 = extract<15:8>(v2247)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2792)
  t285 = extract<55:48>(v2792)
  t286 = extract<47:40>(v2792)
  t287 = extract<39:32>(v2792)
  t288 = extract<31:24>(v2792)
  t289 = extract<23:16>(v2792)
  t290 = extract<15:8>(v2792)
  t291 = extract<63:56>(v3263)
  t292 = extract<55:48>(v3263)
  t293 = extract<47:40>(v3263)
  t294 = extract<39:32>(v3263)
  t295 = extract<31:24>(v3263)
  t296 = extract<23:16>(v3263)
  t297 = extract<15:8>(v3263)
  t298 = (v3291 - v3298)
  t299 = extract<31:0>(v3335)
  t300 = ((v3320 == 1) ? 0x1 : 0x0)
  t301 = extract<63:56>(v3014)
  t302 = extract<55:48>(v3014)
  t303 = extract<47:40>(v3014)
  t304 = extract<39:32>(v3014)
  t305 = extract<31:24>(v3014)
  t306 = extract<23:16>(v3014)
  t307 = extract<15:8>(v3014)
  t308 = (v3409 - v3416)
  t309 = ((v3438 == 1) ? 0x1 : 0x0)
  t310 = extract<31:0>(v3453)
  t311 = (v3518 & v3337)
  t312 = (v3511 - v3529)
  t313 = extract<63:56>(v3577)
  t314 = extract<55:48>(v3577)
  t315 = extract<47:40>(v3577)
  t316 = extract<39:32>(v3577)
  t317 = extract<31:24>(v3577)
  t318 = extract<23:16>(v3577)
  t319 = extract<15:8>(v3577)
  t320 = extract<63:56>(v3590)
  t321 = extract<55:48>(v3590)
  t322 = extract<47:40>(v3590)
  t323 = extract<39:32>(v3590)
  t324 = extract<31:24>(v3590)
  t325 = extract<23:16>(v3590)
  t326 = extract<15:8>(v3590)
  t327 = extract<63:56>(v3616)
  t328 = extract<55:48>(v3616)
  t329 = extract<47:40>(v3616)
  t330 = extract<39:32>(v3616)
  t331 = extract<31:24>(v3616)
  t332 = extract<23:16>(v3616)
  t333 = extract<15:8>(v3616)
  t334 = extract<63:56>(v3629)
  t335 = extract<55:48>(v3629)
  t336 = extract<47:40>(v3629)
  t337 = extract<39:32>(v3629)
  t338 = extract<31:24>(v3629)
  t339 = extract<23:16>(v3629)
  t340 = extract<15:8>(v3629)
  t341 = extract<63:56>(v3642)
  t342 = extract<55:48>(v3642)
  t343 = extract<47:40>(v3642)
  t344 = extract<39:32>(v3642)
  t345 = extract<31:24>(v3642)
  t346 = extract<23:16>(v3642)
  t347 = extract<15:8>(v3642)
  t348 = extract<63:56>(v3655)
  t349 = extract<55:48>(v3655)
  t350 = extract<47:40>(v3655)
  t351 = extract<39:32>(v3655)
  t352 = extract<31:24>(v3655)
  t353 = extract<23:16>(v3655)
  t354 = extract<15:8>(v3655)
  t355 = extract<31:0>(v3698)
  t356 = ((v3551 == 1) ? 0x1 : 0x0)
  t357 = (v3521 & v3700)
  t358 = extract<63:56>(v3813)
  t359 = extract<55:48>(v3813)
  t360 = extract<47:40>(v3813)
  t361 = extract<39:32>(v3813)
  t362 = extract<31:24>(v3812)
  t363 = extract<23:16>(v3812)
  t364 = extract<15:8>(v3812)
  t365 = (v4915 - v4922)
  t366 = (v4999 - v5006)
  t367 = (v5093 - v5100)
  t368 = (extract<31:0>(v5112) & extract<31:0>(v5023))
  t369 = extract<63:56>(v5154)
  t370 = extract<55:48>(v5154)
  t371 = extract<47:40>(v5154)
  t372 = extract<39:32>(v5154)
  t373 = extract<31:24>(v5154)
  t374 = extract<23:16>(v5154)
  t375 = extract<15:8>(v5154)
  t376 = extract<63:56>(v5181)
  t377 = extract<55:48>(v5181)
  t378 = extract<47:40>(v5181)
  t379 = extract<39:32>(v5181)
  t380 = extract<31:24>(v5181)
  t381 = extract<23:16>(v5181)
  t382 = extract<15:8>(v5181)
  t383 = extract<63:56>(v5202)
  t384 = extract<55:48>(v5202)
  t385 = extract<47:40>(v5202)
  t386 = extract<39:32>(v5202)
  t387 = extract<31:24>(v5202)
  t388 = extract<23:16>(v5202)
  t389 = extract<15:8>(v5202)
  t390 = extract<63:56>(v5289)
  t391 = extract<55:48>(v5289)
  t392 = extract<47:40>(v5289)
  t393 = extract<39:32>(v5289)
  t394 = extract<31:24>(v5289)
  t395 = extract<23:16>(v5289)
  t396 = extract<15:8>(v5289)
  t397 = extract<63:56>(v5393)
  t398 = extract<55:48>(v5393)
  t399 = extract<47:40>(v5393)
  t400 = extract<39:32>(v5393)
  t401 = extract<31:24>(v5393)
  t402 = extract<23:16>(v5393)
  t403 = extract<15:8>(v5393)
  t404 = extract<63:56>(v5401)
  t405 = extract<55:48>(v5401)
  t406 = extract<47:40>(v5401)
  t407 = extract<39:32>(v5401)
  t408 = extract<31:24>(v5401)
  t409 = extract<23:16>(v5401)
  t410 = extract<15:8>(v5401)
  t411 = extract<63:56>(v5514)
  t412 = extract<55:48>(v5514)
  t413 = extract<47:40>(v5514)
  t414 = extract<39:32>(v5514)
  t415 = extract<31:24>(v5514)
  t416 = extract<23:16>(v5514)
  t417 = extract<15:8>(v5514)
  t418 = extract<63:56>(v5714)
  t419 = extract<55:48>(v5714)
  t420 = extract<47:40>(v5714)
  t421 = extract<39:32>(v5714)
  t422 = extract<31:24>(v5714)
  t423 = extract<23:16>(v5714)
  t424 = extract<15:8>(v5714)
  t425 = extract<63:56>(v5729)
  t426 = extract<55:48>(v5729)
  t427 = extract<47:40>(v5729)
  t428 = extract<39:32>(v5729)
  t429 = extract<31:24>(v5729)
  t430 = extract<23:16>(v5729)
  t431 = extract<15:8>(v5729)
  t432 = extract<63:56>(v5852)
  t433 = extract<55:48>(v5852)
  t434 = extract<47:40>(v5852)
  t435 = extract<39:32>(v5852)
  t436 = extract<31:24>(v5852)
  t437 = extract<23:16>(v5852)
  t438 = extract<15:8>(v5852)
  t439 = extract<63:56>(v5920)
  t440 = extract<55:48>(v5920)
  t441 = extract<47:40>(v5920)
  t442 = extract<39:32>(v5920)
  t443 = extract<31:24>(v5920)
  t444 = extract<23:16>(v5920)
  t445 = extract<15:8>(v5920)
  t446 = extract<63:56>(v6042)
  t447 = extract<55:48>(v6042)
  t448 = extract<47:40>(v6042)
  t449 = extract<39:32>(v6042)
  t450 = extract<31:24>(v6042)
  t451 = extract<23:16>(v6042)
  t452 = extract<15:8>(v6042)
  t453 = extract<63:56>(v6243)
  t454 = extract<55:48>(v6243)
  t455 = extract<47:40>(v6243)
  t456 = extract<39:32>(v6243)
  t457 = extract<31:24>(v6243)
  t458 = extract<23:16>(v6243)
  t459 = extract<15:8>(v6243)
  t460 = extract<63:56>(v6399)
  t461 = extract<55:48>(v6399)
  t462 = extract<47:40>(v6399)
  t463 = extract<39:32>(v6399)
  t464 = extract<31:24>(v6399)
  t465 = extract<23:16>(v6399)
  t466 = extract<15:8>(v6399)
  t467 = extract<63:56>(v6430)
  t468 = extract<55:48>(v6430)
  t469 = extract<47:40>(v6430)
  t470 = extract<39:32>(v6430)
  t471 = extract<31:24>(v6430)
  t472 = extract<23:16>(v6430)
  t473 = extract<15:8>(v6430)
  t474 = extract<63:56>(v6503)
  t475 = extract<55:48>(v6503)
  t476 = extract<47:40>(v6503)
  t477 = extract<39:32>(v6503)
  t478 = extract<31:24>(v6503)
  t479 = extract<23:16>(v6503)
  t480 = extract<15:8>(v6503)
  t481 = (v6560 & extract<31:0>(v3335))
  t482 = (v6563 & extract<31:0>(v3453))
  t483 = extract<31:0>(v6591)
  t484 = (v6670 - 0xd5e1fdfd)
  t485 = (v6673 * v6571)
  t486 = (v6682 + 0xd5e1fdfd)
  t487 = (0xa3e9dfd4 - v6687)
  t488 = (0xef4c8b39 - v6687)
  t489 = (0xa379d29a - v6687)
  t490 = extract<31:24>(v6687)
  t491 = extract<23:16>(v6687)
  t492 = extract<15:8>(v6687)
  t493 = (extract<31:0>(v6817) - 0xae7c01c3)
  t494 = (v6824 * v6571)
  t495 = (v6833 + 0xae7c01c3)
  t496 = (0xa5721e4d - v6838)
  t497 = (0x950218e0 - v6838)
  t498 = (0xe0ffbcf2 - v6838)
  t499 = extract<63:56>(v6994)
  t500 = extract<55:48>(v6994)
  t501 = extract<47:40>(v6994)
  t502 = extract<39:32>(v6994)
  t503 = extract<31:24>(v6994)
  t504 = extract<23:16>(v6994)
  t505 = extract<15:8>(v6994)
  t506 = (0x870ba9df - v6687)
  t507 = (0x99fa82ef - v6838)
  t508 = extract<31:0>(v7192)
  t509 = (v7194 - 0x8d18c5cd)
  t510 = extract<63:56>(v7260)
  t511 = extract<55:48>(v7260)
  t512 = extract<47:40>(v7260)
  t513 = extract<39:32>(v7260)
  t514 = extract<31:24>(v7260)
  t515 = extract<23:16>(v7260)
  t516 = extract<15:8>(v7260)
  t517 = extract<31:24>(v6838)
  t518 = extract<23:16>(v6838)
  t519 = extract<15:8>(v6838)
  t520 = extract<7:0>(v6838)
  t521 = extract<31:24>(v7509)
  t522 = extract<23:16>(v7509)
  t523 = extract<15:8>(v7509)
  t524 = extract<31:0>(v7509)
  t525 = extract<63:56>(v7639)
  t526 = extract<55:48>(v7639)
  t527 = extract<47:40>(v7639)
  t528 = extract<39:32>(v7639)
  t529 = extract<31:24>(v7639)
  t530 = extract<23:16>(v7639)
  t531 = extract<15:8>(v7639)
  t532 = extract<63:56>(v7643)
  t533 = extract<55:48>(v7643)
  t534 = extract<47:40>(v7643)
  t535 = extract<39:32>(v7643)
  t536 = extract<31:24>(v7643)
  t537 = extract<23:16>(v7643)
  t538 = extract<15:8>(v7643)
  t539 = extract<63:56>(v7659)
  t540 = extract<55:48>(v7659)
  t541 = extract<47:40>(v7659)
  t542 = extract<39:32>(v7659)
  t543 = extract<31:24>(v7659)
  t544 = extract<23:16>(v7659)
  t545 = extract<15:8>(v7659)
  t546 = extract<63:56>(v7617)
  t547 = extract<55:48>(v7617)
  t548 = extract<47:40>(v7617)
  t549 = extract<39:32>(v7617)
  t550 = extract<31:24>(v7617)
  t551 = extract<23:16>(v7617)
  t552 = extract<15:8>(v7617)
  t553 = extract<63:56>(v7651)
  t554 = extract<55:48>(v7651)
  t555 = extract<47:40>(v7651)
  t556 = extract<39:32>(v7651)
  t557 = extract<31:24>(v7651)
  t558 = extract<23:16>(v7651)
  t559 = extract<15:8>(v7651)
  t560 = extract<63:56>(v7798)
  t561 = extract<55:48>(v7798)
  t562 = extract<47:40>(v7798)
  t563 = extract<39:32>(v7798)
  t564 = extract<31:24>(v7798)
  t565 = extract<23:16>(v7798)
  t566 = extract<15:8>(v7798)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ffe178: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811175af: mov rbp, rsp
    rbp = v2770;

    // 0x1811175b9: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x1811175be: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1811175c6: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181117602: sub rcx, r14
    rcx = t1;

    // 0x181117605: add rcx, rdx
    rcx = t2;

    // 0x181117612: add rdx, rcx
    rdx = t3;

    // 0x181117615: imul rdx, rdi
    rdx = v2867;

    // 0x181117633: mov rsi, rcx
    rsi = v2898;

    // 0x181117636: sub rsi, r14
    rsi = t4;

    // 0x18111763d: sub rsi, rdx
    rsi = t5;

    // 0x181117640: imul rsi, rdi
    rsi = v2921;

    // 0x181117644: mov r10, rdi
    r10 = v2896;

    // 0x18111764b: add rsi, rdx
    rsi = t6;

    // 0x181117661: mov r15, rdi
    r15 = v2971;

    // 0x181117681: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x18111769f: imul rax, rdi
    rax = v3026;

    // 0x1811176d2: mov r8, rbx
    r8 = v3014;

    // 0x1811176d5: xor r8, rdx
    r8 = t7;

    // 0x1811176d8: imul r8, rdx
    r8 = t8;

    // 0x1811176dc: mov rcx, r8
    rcx = v3107;

    // 0x1811176df: shr rcx, 0x3c
    rcx = t9;

    // 0x1811176e3: mov r11, r8
    r11 = v3107;

    // 0x1811176e6: shr r11, 0x20
    r11 = t10;

    // 0x1811176ea: shr r11, cl
    r11 = t11;

    // 0x1811176f7: mov r10, rbx
    r10 = v3014;

    // 0x1811176fa: xor r10, r9
    r10 = t12;

    // 0x1811176fd: imul r10, r9
    r10 = t13;

    // 0x181117701: mov rcx, r10
    rcx = v3147;

    // 0x181117704: shr rcx, 0x3c
    rcx = t14;

    // 0x181117708: mov rdi, r10
    rdi = v3147;

    // 0x18111770b: shr rdi, 0x20
    rdi = t15;

    // 0x18111770f: shr rdi, cl
    rdi = t16;

    // 0x181117712: xor r11, r8
    r11 = t17;

    // 0x181117715: imul r11, rdx
    r11 = t18;

    // 0x181117719: xor rdi, r10
    rdi = t19;

    // 0x18111771c: imul rdi, r9
    rdi = t20;

    // 0x18111772a: mov r8, rbx
    r8 = v3014;

    // 0x18111772d: xor r8, rdx
    r8 = t21;

    // 0x181117730: imul r8, rdx
    r8 = t22;

    // 0x181117734: mov rcx, r8
    rcx = v3209;

    // 0x181117737: shr rcx, 0x3c
    rcx = t23;

    // 0x18111773b: mov r9, r8
    r9 = v3209;

    // 0x18111773e: shr r9, 0x20
    r9 = t24;

    // 0x181117742: shr r9, cl
    r9 = t25;

    // 0x181117745: xor r9, r8
    r9 = t26;

    // 0x181117748: imul r9, rdx
    r9 = t27;

    // 0x18111774c: lea r8, [rsi + r14]
    r8 = t28;

    // 0x181117750: neg rsi
    rsi = t29;

    // 0x181117757: xor r11, rdi
    r11 = t30;

    // 0x18111776b: add r14, r11
    r14 = t31;

    // 0x18111776e: xor r9, rdi
    r9 = t32;

    // 0x181117783: setne al
    rax = t33;

    // 0x18111778d: sete r10b
    r10 = t34;

    // 0x181117791: mov r15d, r10d
    r15 = t35;

    // 0x1811177a9: mov r10, rbx
    r10 = v3014;

    // 0x1811177ac: xor r10, r9
    r10 = t36;

    // 0x1811177af: imul r10, r9
    r10 = t37;

    // 0x1811177b3: mov rcx, r10
    rcx = v3369;

    // 0x1811177b6: shr rcx, 0x3c
    rcx = t38;

    // 0x1811177ba: mov r11, r10
    r11 = v3369;

    // 0x1811177bd: shr r11, 0x20
    r11 = t39;

    // 0x1811177c1: shr r11, cl
    r11 = t40;

    // 0x1811177c4: xor r11, r10
    r11 = t41;

    // 0x1811177c7: imul r11, r9
    r11 = t42;

    // 0x1811177cb: xor r11, rdi
    r11 = t43;

    // 0x1811177e0: setne al
    rax = t44;

    // 0x1811177ea: sete r9b
    r9 = t45;

    // 0x1811177ff: xor rbx, rax
    rbx = t46;

    // 0x181117802: imul rbx, rax
    rbx = t47;

    // 0x181117806: mov rcx, rbx
    rcx = v3471;

    // 0x181117809: shr rcx, 0x3c
    rcx = t48;

    // 0x18111780d: mov r11, rbx
    r11 = v3471;

    // 0x181117810: shr r11, 0x20
    r11 = t49;

    // 0x181117814: shr r11, cl
    r11 = t50;

    // 0x181117817: xor r11, rbx
    r11 = t51;

    // 0x18111781a: imul r11, rax
    r11 = t52;

    // 0x18111781e: xor r11, rdi
    r11 = t53;

    // 0x181117821: mov edx, r9d
    rdx = t54;

    // 0x181117824: and edx, r15d
    rdx = t55;

    // 0x18111783d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181117848: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181117851: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18111785a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181117863: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181117872: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181117881: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18111788d: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18111789c: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1811178b7: setne r9b
    r9 = t56;

    // 0x1811178c2: sete dil
    rdi = t57;

    // 0x1811178c6: mov eax, edi
    rax = t58;

    // 0x1811178d8: mov r8, rbx
    r8 = v3683;

    // 0x1811178db: xor r8, rdi
    r8 = v3710;

    // 0x1811178e2: mov rcx, r8
    rcx = v3721;

    // 0x1811178e9: mov rsi, r8
    rsi = v3721;

    // 0x1811178f0: shr rsi, cl
    rsi = v3736;

    // 0x181117900: mov r9, rbx
    r9 = v3683;

    // 0x181117903: xor r9, r8
    r9 = v3757;

    // 0x18111790a: mov rcx, r9
    rcx = v3768;

    // 0x181117911: mov r10, r9
    r10 = v3768;

    // 0x181117926: and edx, eax
    rdx = t59;

    // 0x18111792f: imul r14, rdx
    r14 = t60;

    // 0x181117933: mov r12, qword ptr [rbp - 8]
    r12 = v2796;

    // 0x18111793a: mov r11, qword ptr [rbp - 0x40]
    r11 = v2827;

    // 0x181117952: sub rdi, r14
    rdi = t61;

    // 0x181117955: imul rdi, rax
    rdi = v3861;

    // 0x18111797e: mov rdx, rbx
    rdx = v3683;

    // 0x181117981: mov r9, rbx
    r9 = v3683;

    // 0x181117984: xor r9, r8
    r9 = v3906;

    // 0x18111798b: mov rcx, r9
    rcx = v3919;

    // 0x181117992: mov r10, r9
    r10 = v3919;

    // 0x1811179d0: mov r9, rdx
    r9 = v3908;

    // 0x1811179da: xor r9, r8
    r9 = v4003;

    // 0x1811179e1: mov rcx, r9
    rcx = v4025;

    // 0x1811179e8: mov r10, r9
    r10 = v4025;

    // 0x181117a21: mov r9, rdx
    r9 = v3908;

    // 0x181117a24: xor r9, r8
    r9 = v4100;

    // 0x181117a2b: mov rcx, r9
    rcx = v4111;

    // 0x181117a32: mov rdx, r9
    rdx = v4111;

    // 0x181117a5c: add rdi, r14
    rdi = t62;

    // 0x181117a5f: mov rcx, rdx
    rcx = v4178;

    // 0x181117a62: sub rcx, rdi
    rcx = t63;

    // 0x181117a6f: add r15, rcx
    r15 = t64;

    // 0x181117a76: add r15, rdi
    r15 = v4196;

    // 0x181117a83: mov rdi, r13
    rdi = v3668;

    // 0x181117a86: xor rdi, rsi
    rdi = v4236;

    // 0x181117a8d: mov rcx, rdi
    rcx = v4247;

    // 0x181117a94: mov rdx, rdi
    rdx = v4247;

    // 0x181117aa8: mov r9, r13
    r9 = v3668;

    // 0x181117aab: xor r9, r8
    r9 = v4276;

    // 0x181117ab2: mov rcx, r9
    rcx = v4287;

    // 0x181117ab9: mov r10, r9
    r10 = v4287;

    // 0x181117ad1: mov rax, r12
    rax = v3835;

    // 0x181117ad6: mov r11, qword ptr [rbp - 0x38]
    r11 = v2896;

    // 0x181117ae7: sub r12, r15
    r12 = t65;

    // 0x181117af4: imul r12, rcx
    r12 = v4353;

    // 0x181117b21: mov rdi, r13
    rdi = v3668;

    // 0x181117b24: xor rdi, rsi
    rdi = v4413;

    // 0x181117b2b: mov rcx, rdi
    rcx = v4424;

    // 0x181117b32: mov r8, rdi
    r8 = v4424;

    // 0x181117b72: mov r8, r13
    r8 = v3668;

    // 0x181117b7c: xor r8, rdi
    r8 = v4508;

    // 0x181117b83: mov rcx, r8
    rcx = v4530;

    // 0x181117b8a: mov r9, r8
    r9 = v4530;

    // 0x181117bc4: xor r13, rdi
    r13 = v4605;

    // 0x181117bcb: mov rcx, r13
    rcx = v4614;

    // 0x181117bd2: mov r9, r13
    r9 = v4614;

    // 0x181117be4: mov r10, rcx
    r10 = v4652;

    // 0x181117bff: mov rsi, r9
    rsi = v4683;

    // 0x181117c02: sub rsi, r15
    rsi = t66;

    // 0x181117c05: sub rsi, r12
    rsi = t67;

    // 0x181117c12: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3642;

    // 0x181117c16: mov r8, rbx
    r8 = v4721;

    // 0x181117c19: xor r8, rdi
    r8 = t68;

    // 0x181117c1c: imul r8, rdi
    r8 = t69;

    // 0x181117c20: mov rcx, r8
    rcx = v4732;

    // 0x181117c23: shr rcx, 0x3c
    rcx = t70;

    // 0x181117c27: mov rdx, r8
    rdx = v4732;

    // 0x181117c2a: shr rdx, 0x20
    rdx = t71;

    // 0x181117c2e: shr rdx, cl
    rdx = t72;

    // 0x181117c3b: add r9, rsi
    r9 = t73;

    // 0x181117c3e: xor rdx, r8
    rdx = t74;

    // 0x181117c41: imul rdx, rdi
    rdx = t75;

    // 0x181117c4f: mov rdi, rbx
    rdi = v4721;

    // 0x181117c52: xor rdi, rsi
    rdi = t76;

    // 0x181117c55: imul rdi, rsi
    rdi = t77;

    // 0x181117c59: mov rcx, rdi
    rcx = v4793;

    // 0x181117c5c: shr rcx, 0x3c
    rcx = t78;

    // 0x181117c60: mov r8, rdi
    r8 = v4793;

    // 0x181117c63: shr r8, 0x20
    r8 = t79;

    // 0x181117c67: shr r8, cl
    r8 = t80;

    // 0x181117c6a: xor r8, rdi
    r8 = t81;

    // 0x181117c6d: imul r8, rsi
    r8 = t82;

    // 0x181117c79: mov r11, qword ptr [rbp - 0x60]
    r11 = v2971;

    // 0x181117c82: mov r14, rax
    r14 = v4338;

    // 0x181117c85: add r9, r12
    r9 = v4374;

    // 0x181117c88: add r9, r15
    r9 = t83;

    // 0x181117c95: sub rsi, r9
    rsi = t84;

    // 0x181117ca7: xor r8, rdx
    r8 = t85;

    // 0x181117cb9: sete sil
    rsi = t86;

    // 0x181117cc7: mov r8, rbx
    r8 = v4721;

    // 0x181117cca: xor r8, rdi
    r8 = t87;

    // 0x181117ccd: imul r8, rdi
    r8 = t88;

    // 0x181117cd1: mov rcx, r8
    rcx = v4952;

    // 0x181117cd4: shr rcx, 0x3c
    rcx = t89;

    // 0x181117cd8: mov r10, r8
    r10 = v4952;

    // 0x181117cdb: shr r10, 0x20
    r10 = t90;

    // 0x181117cdf: shr r10, cl
    r10 = t91;

    // 0x181117ce2: xor r10, r8
    r10 = t92;

    // 0x181117ce5: imul r10, rdi
    r10 = t93;

    // 0x181117cec: xor r10, rdx
    r10 = t94;

    // 0x181117cfe: sete dil
    rdi = t95;

    // 0x181117d0c: mov r10, rbx
    r10 = v4721;

    // 0x181117d0f: xor r10, r8
    r10 = t96;

    // 0x181117d12: imul r10, r8
    r10 = t97;

    // 0x181117d16: mov rcx, r10
    rcx = v5036;

    // 0x181117d19: shr rcx, 0x3c
    rcx = t98;

    // 0x181117d1d: mov r11, r10
    r11 = v5036;

    // 0x181117d20: shr r11, 0x20
    r11 = t99;

    // 0x181117d24: shr r11, cl
    r11 = t100;

    // 0x181117d31: mov rax, qword ptr [rbp - 0x10]
    rax = v3047;

    // 0x181117d35: mov r13, qword ptr [rbp - 0x30]
    r13 = v3077;

    // 0x181117d3d: xor r11, r10
    r11 = t101;

    // 0x181117d40: imul r11, r8
    r11 = t102;

    // 0x181117d44: xor r11, rdx
    r11 = t103;

    // 0x181117d59: sete al
    rax = t104;

    // 0x181117d5c: and eax, edi
    rax = t105;

    // 0x181117d60: mov r8, rax
    r8 = v5122;

    // 0x181117d70: mov r13, r14
    r13 = v4859;

    // 0x181117d80: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3813;

    // 0x181117d87: imul rcx, r14
    rcx = t106;

    // 0x181117d9c: sub rsi, rcx
    rsi = t107;

    // 0x181117d9f: mov rax, qword ptr [rbp - 0x100]
    rax = v3655;

    // 0x181117da6: add rax, rsi
    rax = t108;

    // 0x181117db0: mov rax, rsi
    rax = v5171;

    // 0x181117db3: add rax, rbx
    rax = t109;

    // 0x181117dc7: xor rbx, rdi
    rbx = t110;

    // 0x181117dca: imul rbx, rdi
    rbx = t111;

    // 0x181117dce: mov rcx, rbx
    rcx = v5230;

    // 0x181117dd1: shr rcx, 0x3c
    rcx = t112;

    // 0x181117dd5: mov rax, rbx
    rax = v5230;

    // 0x181117dd8: shr rax, 0x20
    rax = t113;

    // 0x181117ddc: shr rax, cl
    rax = t114;

    // 0x181117ddf: xor rax, rbx
    rax = t115;

    // 0x181117de2: imul rax, rdi
    rax = t116;

    // 0x181117de6: xor rax, rdx
    rax = t117;

    // 0x181117df3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3564;

    // 0x181117dfd: add rcx, rax
    rcx = t118;

    // 0x181117e04: sub rax, r15
    rax = t119;

    // 0x181117e07: sub rax, r12
    rax = t120;

    // 0x181117e0a: sub rax, qword ptr [rbp - 0x78]
    rax = v5316;

    // 0x181117e0e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4900;

    // 0x181117e12: sub rax, rsi
    rax = v5324;

    // 0x181117e1f: add rcx, rax
    rcx = t121;

    // 0x181117e22: add r9, rdx
    r9 = t122;

    // 0x181117e25: add r9, rsi
    r9 = v5352;

    // 0x181117e32: add rax, r9
    rax = t123;

    // 0x181117e3d: add rax, rcx
    rax = v5370;

    // 0x181117e40: mov rdi, rax
    rdi = v5393;

    // 0x181117e47: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3841;

    // 0x181117e4e: mov r11, rdx
    r11 = v5414;

    // 0x181117e51: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4361;

    // 0x181117e5b: mov rcx, r11
    rcx = v5420;

    // 0x181117e5e: or rcx, qword ptr [rbp - 0x18]
    rcx = v5427;

    // 0x181117e69: mov rax, qword ptr [rbp - 0xd0]
    rax = v4652;

    // 0x181117e70: or rax, r8
    rax = v5129;

    // 0x181117e7a: or rax, rcx
    rax = v5429;

    // 0x181117e7d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4149;

    // 0x181117e84: or rax, rsi
    rax = v5467;

    // 0x181117e91: imul rcx, rax
    rcx = v5483;

    // 0x181117ea2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x181117ea9: mov r9, qword ptr [rbp - 0x80]
    r9 = v3577;

    // 0x181117ead: imul rax, r9
    rax = v5512;

    // 0x181117ecf: mov rdi, r14
    rdi = v5152;

    // 0x181117ed2: imul rcx, r14
    rcx = t124;

    // 0x181117ed6: sub r9, rcx
    r9 = t125;

    // 0x181117ee3: add r9, r14
    r9 = t126;

    // 0x181117ee6: imul r9, rdx
    r9 = v5564;

    // 0x181117eea: mov r8, rdx
    r8 = v5414;

    // 0x181117eed: add r9, rcx
    r9 = t127;

    // 0x181117efd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3603;

    // 0x181117f01: sub rcx, r9
    rcx = t128;

    // 0x181117f04: add rcx, rax
    rcx = t129;

    // 0x181117f11: mov r13, qword ptr [rbp - 0x88]
    r13 = v3616;

    // 0x181117f18: imul rdx, r13
    rdx = t130;

    // 0x181117f1c: sub r13, r9
    r13 = t131;

    // 0x181117f1f: add r13, r14
    r13 = t132;

    // 0x181117f22: mov rax, rsi
    rax = v5474;

    // 0x181117f29: sub rcx, rax
    rcx = v5605;

    // 0x181117f2c: mov rbx, rax
    rbx = v5639;

    // 0x181117f40: add r14, rcx
    r14 = t133;

    // 0x181117f43: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x181117f47: mov r15, qword ptr [rbp - 0x28]
    r15 = v3014;

    // 0x181117f4b: sub r15, rax
    r15 = t134;

    // 0x181117f4e: imul r15, r8
    r15 = v5678;

    // 0x181117f52: add r15, rax
    r15 = t135;

    // 0x181117f5f: mov rax, qword ptr [rbp - 0x20]
    rax = v3590;

    // 0x181117f63: imul rcx, rax
    rcx = t136;

    // 0x181117f67: sub rax, r15
    rax = t137;

    // 0x181117f6a: imul r14, r10
    r14 = v5666;

    // 0x181117f75: lea r10, [rbx + r14]
    r10 = v5714;

    // 0x181117f80: sub r13, r10
    r13 = t138;

    // 0x181117f83: mov r10, r13
    r10 = v5742;

    // 0x181117f86: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4652;

    // 0x181117f98: or r11, rsi
    r11 = v5420;

    // 0x181117f9b: mov r10, rsi
    r10 = v5474;

    // 0x181117f9e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3668;

    // 0x181117fda: add r12, r11
    r12 = v5809;

    // 0x181117fef: imul rsi, rdi
    rsi = t139;

    // 0x181117ffd: add rdi, rsi
    rdi = t140;

    // 0x181118000: imul rdi, r8
    rdi = v5844;

    // 0x181118008: sub rsi, rdi
    rsi = t141;

    // 0x181118015: add rdi, rsi
    rdi = t142;

    // 0x181118020: sub rsi, rdi
    rsi = v5867;

    // 0x18111802d: add r12, rsi
    r12 = t143;

    // 0x181118030: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4361;

    // 0x181118037: imul r12, r14
    r12 = v5910;

    // 0x18111803f: sub rsi, r12
    rsi = t144;

    // 0x18111804c: add r12, rsi
    r12 = t145;

    // 0x181118057: or rbx, r14
    rbx = v5918;

    // 0x18111805a: or rbx, r10
    rbx = v5968;

    // 0x18111805d: imul rbx, rax
    rbx = v5706;

    // 0x181118061: sub rcx, r15
    rcx = t146;

    // 0x181118064: add r15, rbx
    r15 = t147;

    // 0x181118067: sub rcx, rbx
    rcx = t148;

    // 0x18111806a: sub rax, rbx
    rax = t149;

    // 0x181118072: add r15, rcx
    r15 = v5994;

    // 0x181118075: sub rax, rcx
    rax = v6010;

    // 0x18111807d: add rax, r15
    rax = v6022;

    // 0x181118080: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x181118088: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3440;

    // 0x18111808f: or r10, qword ptr [rbp - 0x160]
    r10 = t150;

    // 0x1811180a4: mov rax, qword ptr [rbp - 0xf8]
    rax = v3908;

    // 0x1811180af: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3322;

    // 0x1811180b6: or r8, rdi
    r8 = t151;

    // 0x1811180b9: or r8, r10
    r8 = t152;

    // 0x1811180d2: add r12, rcx
    r12 = v6078;

    // 0x1811180e7: add r8, r15
    r8 = v6124;

    // 0x1811180ea: mov r15, qword ptr [rbp - 0x48]
    r15 = v2792;

    // 0x1811180ee: add r15, r8
    r15 = v6136;

    // 0x1811180ff: add rax, r8
    rax = v6148;

    // 0x181118102: mov r8, qword ptr [rbp - 0x90]
    r8 = v4149;

    // 0x181118109: mov rcx, r8
    rcx = v6163;

    // 0x181118110: sub rax, rcx
    rax = v6155;

    // 0x181118120: add r12, rcx
    r12 = v6167;

    // 0x181118123: sub r15, rcx
    r15 = v6138;

    // 0x181118126: imul rbx, r14
    rbx = v6181;

    // 0x18111812a: add r12, rbx
    r12 = v6205;

    // 0x18111812d: sub r15, rbx
    r15 = t153;

    // 0x181118130: mov rax, r10
    rax = v6065;

    // 0x181118133: or rax, rdi
    rax = t154;

    // 0x181118136: or rax, qword ptr [rbp - 0x128]
    rax = t155;

    // 0x18111813d: mov r10, qword ptr [rbp - 0x130]
    r10 = v5449;

    // 0x181118144: or rax, r10
    rax = v6234;

    // 0x18111814e: mov rax, qword ptr [rbp - 0x18]
    rax = v4887;

    // 0x181118152: or r10, rax
    r10 = v6261;

    // 0x181118159: add r15, r12
    r15 = v6209;

    // 0x18111815c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x181118164: sub rdx, r9
    rdx = t156;

    // 0x181118167: sub rdx, qword ptr [rbp - 0x118]
    rdx = v6295;

    // 0x18111816e: sub rdx, qword ptr [rbp - 0x108]
    rdx = t157;

    // 0x181118175: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5754;

    // 0x18111817c: sub rdx, rdi
    rdx = v6311;

    // 0x181118189: add rdx, rcx
    rdx = t158;

    // 0x18111818c: add r9, qword ptr [rbp - 0x120]
    r9 = t159;

    // 0x181118193: sub r13, rdi
    r13 = v5742;

    // 0x181118196: add r9, rdi
    r9 = v6339;

    // 0x18111819d: sub r13, rdx
    r13 = v6347;

    // 0x1811181a0: add r9, rdx
    r9 = v6355;

    // 0x1811181ad: add rax, r9
    rax = t160;

    // 0x1811181b0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5129;

    // 0x1811181b8: add rax, r13
    rax = v6385;

    // 0x1811181cc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3629;

    // 0x1811181d3: imul rax, rcx
    rax = t161;

    // 0x1811181db: add rax, rcx
    rax = v6420;

    // 0x1811181e5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5181;

    // 0x1811181ec: imul rdx, qword ptr [rbp - 0xe8]
    rdx = v6449;

    // 0x1811181f4: or r10, r14
    r10 = v5918;

    // 0x1811181f7: or r10, r8
    r10 = v6455;

    // 0x1811181fa: mov rax, qword ptr [rbp - 0x138]
    rax = v5202;

    // 0x181118201: sub rax, rdx
    rax = t162;

    // 0x181118204: imul rax, r10
    rax = v6471;

    // 0x181118208: mov rcx, rax
    rcx = v6479;

    // 0x18111820b: add rdx, qword ptr [rbp - 0x148]
    rdx = t163;

    // 0x18111821c: add rax, rdx
    rax = t164;

    // 0x18111821f: add rax, rcx
    rax = t165;

    // 0x181118233: mov rax, qword ptr [rbp - 0x98]
    rax = v3668;

    // 0x18111823e: sub r11, qword ptr [rbp - 0x28]
    r11 = v5809;

    // 0x181118242: add r12, r11
    r12 = v6530;

    // 0x181118253: add r13, r11
    r13 = v6530;

    // 0x181118256: mov r10d, dword ptr [rbp - 0xbc]
    r10 = t166;

    // 0x18111825d: and r10d, dword ptr [rbp - 0xc0]
    r10 = t167;

    // 0x181118264: and r10d, dword ptr [rbp - 0xc4]
    r10 = t168;

    // 0x181118275: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3564;

    // 0x18111827f: add r8, qword ptr [rbp - 0x178]
    r8 = t169;

    // 0x1811182aa: imul r9, qword ptr [rbp - 0xd8]
    r9 = t170;

    // 0x1811182b2: mov rax, qword ptr [rbp - 0x50]
    rax = v3603;

    // 0x1811182b6: add r9, rax
    r9 = t171;

    // 0x1811182de: mov edx, r8d
    rdx = t172;

    // 0x1811182e1: sub edx, ecx
    rdx = t173;

    // 0x1811182e3: imul edx, r10d
    rdx = t174;

    // 0x1811182e7: add edx, ecx
    rdx = t175;

    // 0x1811182eb: sub ebx, edx
    rbx = t176;

    // 0x1811182f1: add ebx, edx
    rbx = t175;

    // 0x18111830f: sub edx, ebx
    rdx = t177;

    // 0x181118317: add edx, ebx
    rdx = t175;

    // 0x181118319: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2971;

    // 0x181118325: sub ebx, edx
    rbx = t178;

    // 0x18111832a: add ebx, edx
    rbx = t175;

    // 0x18111832c: mov edx, ebx
    rdx = t175;

    // 0x181118335: shr r8, 0x20
    r8 = t179;

    // 0x181118339: sub r8d, ecx
    r8 = t180;

    // 0x18111833c: imul r8d, r10d
    r8 = t181;

    // 0x181118340: add r8d, ecx
    r8 = t182;

    // 0x181118347: sub eax, r8d
    rax = t183;

    // 0x18111834e: add eax, r8d
    rax = t182;

    // 0x181118356: sub ecx, eax
    rcx = t184;

    // 0x18111835c: add ecx, eax
    rcx = t182;

    // 0x181118364: sub r14d, ecx
    r14 = t185;

    // 0x18111836b: add r14d, ecx
    r14 = t182;

    // 0x18111838f: sub rsi, qword ptr [rbp - 0x20]
    rsi = v5935;

    // 0x18111839d: add rcx, rsi
    rcx = t186;

    // 0x1811183a0: mov rax, qword ptr [rbp - 0x18]
    rax = v4887;

    // 0x1811183ac: sub rsi, rcx
    rsi = v6949;

    // 0x1811183b9: add rcx, rsi
    rcx = t187;

    // 0x1811183c8: sub r13, r12
    r13 = v6552;

    // 0x1811183cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5129;

    // 0x1811183dc: sub ebx, edx
    rbx = t188;

    // 0x1811183e7: sub r13d, r14d
    r13 = t189;

    // 0x1811183ee: mov rax, rdi
    rax = v6771;

    // 0x181118415: mov rdi, rcx
    rdi = v7036;

    // 0x181118441: mov rax, qword ptr [rbp - 0x30]
    rax = v5289;

    // 0x181118445: mov ecx, eax
    rcx = t190;

    // 0x181118447: sub ecx, r10d
    rcx = t191;

    // 0x18111844a: sub ecx, r11d
    rcx = t191;

    // 0x181118450: mov rax, qword ptr [rbp - 8]
    rax = v6994;

    // 0x18111845c: mov rax, rdi
    rax = v7117;

    // 0x18111845f: or rax, qword ptr [rbp - 0x18]
    rax = v4887;

    // 0x181118463: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3655;

    // 0x18111846a: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3908;

    // 0x181118471: sub r12, rdi
    r12 = t192;

    // 0x181118478: add rax, rdi
    rax = v7244;

    // 0x18111847b: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x18111849c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5786;

    // 0x1811184a3: add rdi, rax
    rdi = v7290;

    // 0x1811184a6: add rdi, qword ptr [rbp - 0x28]
    rdi = v5821;

    // 0x1811184aa: add rdi, qword ptr [rbp - 0x40]
    rdi = v7013;

    // 0x1811184ae: mov rax, qword ptr [rbp - 0x38]
    rax = v7038;

    // 0x1811184b2: add rax, rdi
    rax = v7312;

    // 0x1811184b5: mov rdi, r12
    rdi = v7268;

    // 0x1811184c0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6243;

    // 0x1811184c7: or r12, qword ptr [rbp - 0x90]
    r12 = v7343;

    // 0x1811184d8: imul rax, r12
    rax = t193;

    // 0x1811184e6: add r12, rax
    r12 = t194;

    // 0x1811184f8: add ebx, dword ptr [rbp - 0x48]
    rbx = t175;

    // 0x181118501: add r13d, r14d
    r13 = t182;

    // 0x18111850b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7083;

    // 0x18111854b: mov rax, qword ptr [rbp - 0x30]
    rax = v5289;

    // 0x18111854f: shr rax, 0x20
    rax = t195;

    // 0x181118559: mov r12, rdi
    r12 = v7330;

    // 0x18111855c: add r9, qword ptr [rbp - 0x80]
    r9 = t196;

    // 0x181118560: add r9, qword ptr [rbp - 0x70]
    r9 = v7525;

    // 0x181118564: add r9, qword ptr [rbp - 0x68]
    r9 = t197;

    // 0x181118568: add r9, qword ptr [rbp - 0x20]
    r9 = v7541;

    // 0x18111856c: add r9, qword ptr [rbp - 0x50]
    r9 = v7549;

    // 0x181118570: add r9, qword ptr [rbp - 8]
    r9 = v7557;

    // 0x18111857e: add rax, r9
    rax = t198;

    // 0x181118581: add rax, qword ptr [rbp - 0x78]
    rax = t199;

    // 0x18111858c: pop rbp
    rbp = v2057;

    // 0x1803fd63e: mov rsp, r12
    rsp = v7523;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5514;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6042;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6274;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6399;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6430;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6503;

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
    r13 = v7260;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7322;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7368;

    // 0x1801987f6: mov rdi, rcx
    rdi = v7631;

    // 0x180198803: mov r8, rcx
    r8 = v7631;

    // 0x18019880a: mov r14, r8
    r14 = v7769;

    // 0x180198811: mov rcx, r8
    rcx = v7769;

    // 0x18019881b: mov rsi, rdx
    rsi = v7633;

    // 0x180198825: xor r14, rdi
    r14 = 0x90fbc86d80eb55d9;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v7870;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7834;

    // 0x18000fb89: mov rdx, r8
    rdx = v7887;

    // 0x18000fb90: mov r10, rdx
    r10 = v7966;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7966;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8021;

    // 0x18000fc04: mov rax, r10
    rax = v8058;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001feebf = t221;
    *(uint8_t*)0x7fff001feebe = t222;
    *(uint8_t*)0x7fff001feebd = t223;
    *(uint8_t*)0x7fff001feebc = t224;
    *(uint8_t*)0x7fff001feebb = t225;
    *(uint8_t*)0x7fff001feeba = t226;
    *(uint8_t*)0x7fff001feeb9 = t227;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t228;
    *(uint8_t*)0x7fff001feec6 = t229;
    *(uint8_t*)0x7fff001feec5 = t230;
    *(uint8_t*)0x7fff001feec4 = t231;
    *(uint8_t*)0x7fff001feec3 = t232;
    *(uint8_t*)0x7fff001feec2 = t233;
    *(uint8_t*)0x7fff001feec1 = t234;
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
    *(uint8_t*)0x7fff001feee7 = t235;
    *(uint8_t*)0x7fff001feee6 = t236;
    *(uint8_t*)0x7fff001feee5 = t237;
    *(uint8_t*)0x7fff001feee4 = t238;
    *(uint8_t*)0x7fff001feee3 = t239;
    *(uint8_t*)0x7fff001feee2 = t240;
    *(uint8_t*)0x7fff001feee1 = t241;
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
    *(uint8_t*)0x7fff001feeff = t242;
    *(uint8_t*)0x7fff001feefe = t243;
    *(uint8_t*)0x7fff001feefd = t244;
    *(uint8_t*)0x7fff001feefc = t245;
    *(uint8_t*)0x7fff001feefb = t246;
    *(uint8_t*)0x7fff001feefa = t247;
    *(uint8_t*)0x7fff001feef9 = t248;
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
    *(uint8_t*)0x7fff001fef0f = t249;
    *(uint8_t*)0x7fff001fef0e = t250;
    *(uint8_t*)0x7fff001fef0d = t251;
    *(uint8_t*)0x7fff001fef0c = t252;
    *(uint8_t*)0x7fff001fef0b = t253;
    *(uint8_t*)0x7fff001fef0a = t254;
    *(uint8_t*)0x7fff001fef09 = t255;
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
    *(uint8_t*)0x7fff001fef37 = t256;
    *(uint8_t*)0x7fff001fef36 = t257;
    *(uint8_t*)0x7fff001fef35 = t258;
    *(uint8_t*)0x7fff001fef34 = t259;
    *(uint8_t*)0x7fff001fef33 = t260;
    *(uint8_t*)0x7fff001fef32 = t261;
    *(uint8_t*)0x7fff001fef31 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef7f = t270;
    *(uint8_t*)0x7fff001fef7e = t271;
    *(uint8_t*)0x7fff001fef7d = t272;
    *(uint8_t*)0x7fff001fef7c = t273;
    *(uint8_t*)0x7fff001fef7b = t274;
    *(uint8_t*)0x7fff001fef7a = t275;
    *(uint8_t*)0x7fff001fef79 = t276;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t277;
    *(uint8_t*)0x7fff001fefbe = t278;
    *(uint8_t*)0x7fff001fefbd = t279;
    *(uint8_t*)0x7fff001fefbc = t280;
    *(uint8_t*)0x7fff001fefbb = t281;
    *(uint8_t*)0x7fff001fefba = t282;
    *(uint8_t*)0x7fff001fefb9 = t283;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180404148: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ffe189: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ffe19a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811175ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811175d8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4dd86a09e19a5adf;

    // 0x1811175ea: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x4dd86a09e19a5ae0;

    // 0x1811175f1: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2827;

    // 0x181117625: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27da1dc1d0d7d870;

    // 0x181117639: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t284;
    *(uint8_t*)0x7fff001fedee = t285;
    *(uint8_t*)0x7fff001feded = t286;
    *(uint8_t*)0x7fff001fedec = t287;
    *(uint8_t*)0x7fff001fedeb = t288;
    *(uint8_t*)0x7fff001fedea = t289;
    *(uint8_t*)0x7fff001fede9 = t290;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x181117647: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2896;

    // 0x18111765a: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xfdc3c7a00d816f62;

    // 0x181117664: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x181117675: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2796;

    // 0x1811176a6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3047;

    // 0x1811176c4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3077;

    // 0x18111775a: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t291;
    *(uint8_t*)0x7fff001fecbe = t292;
    *(uint8_t*)0x7fff001fecbd = t293;
    *(uint8_t*)0x7fff001fecbc = t294;
    *(uint8_t*)0x7fff001fecbb = t295;
    *(uint8_t*)0x7fff001fecba = t296;
    *(uint8_t*)0x7fff001fecb9 = t297;
    *(uint64_t*)0x7fff001fecb8 = v3263;

    // 0x181117780: cmp r9, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x181117786: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3322;

    // 0x181117791: mov r15d, r10d
    *(bytes<0>*)<sym> = t299;

    // 0x181117794: mov dword ptr [rbp - 0xc0], r10d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t300;
    *(uint32_t*)0x7fff001fed70 = t299;

    // 0x1811177a5: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t301;
    *(uint8_t*)0x7fff001fee0e = t302;
    *(uint8_t*)0x7fff001fee0d = t303;
    *(uint8_t*)0x7fff001fee0c = t304;
    *(uint8_t*)0x7fff001fee0b = t305;
    *(uint8_t*)0x7fff001fee0a = t306;
    *(uint8_t*)0x7fff001fee09 = t307;
    *(uint64_t*)0x7fff001fee08 = v3014;

    // 0x1811177dd: cmp r11, rcx
    *(bytes<0>*)<sym> = t308;

    // 0x1811177e3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3440;

    // 0x1811177ee: mov dword ptr [rbp - 0xc4], r9d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t309;
    *(uint32_t*)0x7fff001fed6c = t310;

    // 0x181117821: mov edx, r9d
    *(bytes<0>*)<sym> = t310;

    // 0x181117824: and edx, r15d
    *(bytes<0>*)<sym> = t311;

    // 0x181117836: cmp r11, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x181117839: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x181117841: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xb2;
    *(uint8_t*)0x7fff001fed46 = 0x9b;
    *(uint8_t*)0x7fff001fed45 = 0x9c;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0x69;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v3564;

    // 0x18111784d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t313;
    *(uint8_t*)0x7fff001fedb6 = t314;
    *(uint8_t*)0x7fff001fedb5 = t315;
    *(uint8_t*)0x7fff001fedb4 = t316;
    *(uint8_t*)0x7fff001fedb3 = t317;
    *(uint8_t*)0x7fff001fedb2 = t318;
    *(uint8_t*)0x7fff001fedb1 = t319;
    *(uint64_t*)0x7fff001fedb0 = v3577;

    // 0x181117856: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v3590;

    // 0x18111785f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3603;

    // 0x18111786b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t327;
    *(uint8_t*)0x7fff001fedae = t328;
    *(uint8_t*)0x7fff001fedad = t329;
    *(uint8_t*)0x7fff001fedac = t330;
    *(uint8_t*)0x7fff001fedab = t331;
    *(uint8_t*)0x7fff001fedaa = t332;
    *(uint8_t*)0x7fff001feda9 = t333;
    *(uint64_t*)0x7fff001feda8 = v3616;

    // 0x18111787a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t334;
    *(uint8_t*)0x7fff001fecce = t335;
    *(uint8_t*)0x7fff001feccd = t336;
    *(uint8_t*)0x7fff001feccc = t337;
    *(uint8_t*)0x7fff001feccb = t338;
    *(uint8_t*)0x7fff001fecca = t339;
    *(uint8_t*)0x7fff001fecc9 = t340;
    *(uint64_t*)0x7fff001fecc8 = v3629;

    // 0x181117889: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v3642;

    // 0x181117895: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t348;
    *(uint8_t*)0x7fff001fed36 = t349;
    *(uint8_t*)0x7fff001fed35 = t350;
    *(uint8_t*)0x7fff001fed34 = t351;
    *(uint8_t*)0x7fff001fed33 = t352;
    *(uint8_t*)0x7fff001fed32 = t353;
    *(uint8_t*)0x7fff001fed31 = t354;
    *(uint64_t*)0x7fff001fed30 = v3655;

    // 0x1811178ac: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3670;

    // 0x1811178bb: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3685;

    // 0x1811178c6: mov eax, edi
    *(bytes<0>*)<sym> = t355;

    // 0x1811178c8: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t356;
    *(uint32_t*)0x7fff001fed74 = t355;

    // 0x181117926: and edx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x181117928: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t358;
    *(uint8_t*)0x7fff001fed5e = t359;
    *(uint8_t*)0x7fff001fed5d = t360;
    *(uint8_t*)0x7fff001fed5c = t361;
    *(uint8_t*)0x7fff001fed5b = t362;
    *(uint8_t*)0x7fff001fed5a = t363;
    *(uint8_t*)0x7fff001fed59 = t364;
    *(uint64_t*)0x7fff001fed58 = v3813;

    // 0x181117941: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3841;

    // 0x181117968: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa6e9f4071f239c9e;

    // 0x18111796e: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1811179b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2604f89d4736262b;

    // 0x1811179c0: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1811179d3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3908;

    // 0x181117a08: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1df1c592c1f3ec22;

    // 0x181117a11: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x181117a44: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4149;

    // 0x181117a55: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xb1;
    *(uint8_t*)0x7fff001fecde = 0xd3;
    *(uint8_t*)0x7fff001fecdd = 0xf7;
    *(uint8_t*)0x7fff001fecdc = 0xdc;
    *(uint8_t*)0x7fff001fecdb = 0xc9;
    *(uint8_t*)0x7fff001fecda = 0xd;
    *(uint8_t*)0x7fff001fecd9 = 0xfb;
    *(uint64_t*)0x7fff001fecd8 = v4178;

    // 0x181117aed: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4361;

    // 0x181117b07: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc6da68c42eb85e89;

    // 0x181117b11: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x181117b58: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x32dcc417aa58d7f4;

    // 0x181117b62: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181117b75: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3668;

    // 0x181117baa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4df0b8139fcf7a68;

    // 0x181117bb4: mov dword ptr [rbp - 0xa4], edi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x181117be7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4652;

    // 0x181117bf8: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x10;
    *(uint8_t*)0x7fff001fece6 = 0x55;
    *(uint8_t*)0x7fff001fece5 = 0x82;
    *(uint8_t*)0x7fff001fece4 = 0x19;
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0xa1;
    *(uint8_t*)0x7fff001fece1 = 0x94;
    *(uint64_t*)0x7fff001fece0 = v4683;

    // 0x181117c75: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4833;

    // 0x181117c9b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4887;

    // 0x181117ca3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4900;

    // 0x181117cb6: cmp r8, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x181117cfb: cmp r10, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x181117d39: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecaf = 0xca;
    *(uint8_t*)0x7fff001fecae = 0xfa;
    *(uint8_t*)0x7fff001fecad = 0x16;
    *(uint8_t*)0x7fff001fecac = 0x8a;
    *(uint8_t*)0x7fff001fecab = 0x5c;
    *(uint8_t*)0x7fff001fecaa = 0x52;
    *(uint8_t*)0x7fff001feca9 = 0xe0;
    *(uint64_t*)0x7fff001feca8 = v5069;

    // 0x181117d51: cmp r11, rax
    *(bytes<0>*)<sym> = t367;

    // 0x181117d5c: and eax, edi
    *(bytes<0>*)<sym> = t368;

    // 0x181117d8b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t369;
    *(uint8_t*)0x7fff001fecee = t370;
    *(uint8_t*)0x7fff001feced = t371;
    *(uint8_t*)0x7fff001fecec = t372;
    *(uint8_t*)0x7fff001feceb = t373;
    *(uint8_t*)0x7fff001fecea = t374;
    *(uint8_t*)0x7fff001fece9 = t375;
    *(uint64_t*)0x7fff001fece8 = v5154;

    // 0x181117da9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t376;
    *(uint8_t*)0x7fff001fecf6 = t377;
    *(uint8_t*)0x7fff001fecf5 = t378;
    *(uint8_t*)0x7fff001fecf4 = t379;
    *(uint8_t*)0x7fff001fecf3 = t380;
    *(uint8_t*)0x7fff001fecf2 = t381;
    *(uint8_t*)0x7fff001fecf1 = t382;
    *(uint64_t*)0x7fff001fecf0 = v5181;

    // 0x181117db6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t383;
    *(uint8_t*)0x7fff001fecfe = t384;
    *(uint8_t*)0x7fff001fecfd = t385;
    *(uint8_t*)0x7fff001fecfc = t386;
    *(uint8_t*)0x7fff001fecfb = t387;
    *(uint8_t*)0x7fff001fecfa = t388;
    *(uint8_t*)0x7fff001fecf9 = t389;
    *(uint64_t*)0x7fff001fecf8 = v5202;

    // 0x181117e00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v5289;

    // 0x181117e35: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5129;

    // 0x181117e43: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t397;
    *(uint8_t*)0x7fff001fedbe = t398;
    *(uint8_t*)0x7fff001fedbd = t399;
    *(uint8_t*)0x7fff001fedbc = t400;
    *(uint8_t*)0x7fff001fedbb = t401;
    *(uint8_t*)0x7fff001fedba = t402;
    *(uint8_t*)0x7fff001fedb9 = t403;
    *(uint64_t*)0x7fff001fedb8 = v5393;

    // 0x181117e62: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5429;

    // 0x181117e73: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5449;

    // 0x181117ea6: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t404;
    *(uint8_t*)0x7fff001fee46 = t405;
    *(uint8_t*)0x7fff001fee45 = t406;
    *(uint8_t*)0x7fff001fee44 = t407;
    *(uint8_t*)0x7fff001fee43 = t408;
    *(uint8_t*)0x7fff001fee42 = t409;
    *(uint8_t*)0x7fff001fee41 = t410;
    *(uint64_t*)0x7fff001fee40 = v5401;

    // 0x181117eb1: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v5514;

    // 0x181117f2f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5639;

    // 0x181117f6e: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t418;
    *(uint8_t*)0x7fff001fed2e = t419;
    *(uint8_t*)0x7fff001fed2d = t420;
    *(uint8_t*)0x7fff001fed2c = t421;
    *(uint8_t*)0x7fff001fed2b = t422;
    *(uint8_t*)0x7fff001fed2a = t423;
    *(uint8_t*)0x7fff001fed29 = t424;
    *(uint64_t*)0x7fff001fed28 = v5714;

    // 0x181117f79: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t425;
    *(uint8_t*)0x7fff001fed16 = t426;
    *(uint8_t*)0x7fff001fed15 = t427;
    *(uint8_t*)0x7fff001fed14 = t428;
    *(uint8_t*)0x7fff001fed13 = t429;
    *(uint8_t*)0x7fff001fed12 = t430;
    *(uint8_t*)0x7fff001fed11 = t431;
    *(uint64_t*)0x7fff001fed10 = v5729;

    // 0x181117f91: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5754;

    // 0x181117fb7: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5786;

    // 0x181117fe1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5821;

    // 0x181118004: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t432;
    *(uint8_t*)0x7fff001fedb6 = t433;
    *(uint8_t*)0x7fff001fedb5 = t434;
    *(uint8_t*)0x7fff001fedb4 = t435;
    *(uint8_t*)0x7fff001fedb3 = t436;
    *(uint8_t*)0x7fff001fedb2 = t437;
    *(uint8_t*)0x7fff001fedb1 = t438;
    *(uint64_t*)0x7fff001fedb0 = v5852;

    // 0x18111801c: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5885;

    // 0x18111803b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v5920;

    // 0x181118053: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5953;

    // 0x181118084: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t446;
    *(uint8_t*)0x7fff001fee7e = t447;
    *(uint8_t*)0x7fff001fee7d = t448;
    *(uint8_t*)0x7fff001fee7c = t449;
    *(uint8_t*)0x7fff001fee7b = t450;
    *(uint8_t*)0x7fff001fee7a = t451;
    *(uint8_t*)0x7fff001fee79 = t452;
    *(uint64_t*)0x7fff001fee78 = v6042;

    // 0x181118147: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t453;
    *(uint8_t*)0x7fff001fed96 = t454;
    *(uint8_t*)0x7fff001fed95 = t455;
    *(uint8_t*)0x7fff001fed94 = t456;
    *(uint8_t*)0x7fff001fed93 = t457;
    *(uint8_t*)0x7fff001fed92 = t458;
    *(uint8_t*)0x7fff001fed91 = t459;
    *(uint64_t*)0x7fff001fed90 = v6243;

    // 0x181118160: mov qword ptr [rbx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0xf0;
    *(uint8_t*)0x7fff001feebe = 0x80;
    *(uint8_t*)0x7fff001feebd = 0x6a;
    *(uint8_t*)0x7fff001feebc = 0x2d;
    *(uint8_t*)0x7fff001feebb = 0x8;
    *(uint8_t*)0x7fff001feeba = 0x73;
    *(uint8_t*)0x7fff001feeb9 = 0x8;
    *(uint64_t*)0x7fff001feeb8 = v6274;

    // 0x1811181bb: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t460;
    *(uint8_t*)0x7fff001feec6 = t461;
    *(uint8_t*)0x7fff001feec5 = t462;
    *(uint8_t*)0x7fff001feec4 = t463;
    *(uint8_t*)0x7fff001feec3 = t464;
    *(uint8_t*)0x7fff001feec2 = t465;
    *(uint8_t*)0x7fff001feec1 = t466;
    *(uint64_t*)0x7fff001feec0 = v6399;

    // 0x1811181de: mov qword ptr [rbx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t467;
    *(uint8_t*)0x7fff001feefe = t468;
    *(uint8_t*)0x7fff001feefd = t469;
    *(uint8_t*)0x7fff001feefc = t470;
    *(uint8_t*)0x7fff001feefb = t471;
    *(uint8_t*)0x7fff001feefa = t472;
    *(uint8_t*)0x7fff001feef9 = t473;
    *(uint64_t*)0x7fff001feef8 = v6430;

    // 0x181118222: mov qword ptr [rbx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t474;
    *(uint8_t*)0x7fff001fef0e = t475;
    *(uint8_t*)0x7fff001fef0d = t476;
    *(uint8_t*)0x7fff001fef0c = t477;
    *(uint8_t*)0x7fff001fef0b = t478;
    *(uint8_t*)0x7fff001fef0a = t479;
    *(uint8_t*)0x7fff001fef09 = t480;
    *(uint64_t*)0x7fff001fef08 = v6503;

    // 0x181118256: mov r10d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t355;

    // 0x18111825d: and r10d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t481;

    // 0x181118264: and r10d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t482;

    // 0x1811182de: mov edx, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x1811182e1: sub edx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1811182e3: imul edx, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x1811182e7: add edx, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1811182eb: sub ebx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x18111830f: sub edx, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x181118325: sub ebx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x18111832e: mov dword ptr [rbp - 0x48], ebx
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint32_t*)0x7fff001fede8 = v6687;

    // 0x181118339: sub r8d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x18111833c: imul r8d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x181118340: add r8d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x181118347: sub eax, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x181118356: sub ecx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x181118364: sub r14d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1811183a8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6969;

    // 0x1811183bc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t499;
    *(uint8_t*)0x7fff001fee2e = t500;
    *(uint8_t*)0x7fff001fee2d = t501;
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2b = t503;
    *(uint8_t*)0x7fff001fee2a = t504;
    *(uint8_t*)0x7fff001fee29 = t505;
    *(uint64_t*)0x7fff001fee28 = v6994;

    // 0x1811183c4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7013;

    // 0x1811183d3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7038;

    // 0x1811183dc: sub ebx, edx
    *(bytes<0>*)<sym> = t506;

    // 0x1811183e7: sub r13d, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x181118421: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7083;

    // 0x181118445: mov ecx, eax
    *(bytes<0>*)<sym> = t508;

    // 0x181118447: sub ecx, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x181118458: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7220;

    // 0x18111847f: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t510;
    *(uint8_t*)0x7fff001fef7e = t511;
    *(uint8_t*)0x7fff001fef7d = t512;
    *(uint8_t*)0x7fff001fef7c = t513;
    *(uint8_t*)0x7fff001fef7b = t514;
    *(uint8_t*)0x7fff001fef7a = t515;
    *(uint8_t*)0x7fff001fef79 = t516;
    *(uint64_t*)0x7fff001fef78 = v7260;

    // 0x1811184b8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7322;

    // 0x1811184f1: mov qword ptr [rdi + 0x190], r12
    *(uint64_t*)0x7fff001fefd0 = v7368;

    // 0x1811184fb: mov dword ptr [rdi + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint32_t*)0x7fff001fefd8 = v6687;

    // 0x181118504: mov dword ptr [rdi + 0x19c], r13d
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint32_t*)0x7fff001fefdc = v6838;

    // 0x18111851d: mov dword ptr [rdi + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x5b026f3f;

    // 0x181118531: mov dword ptr [rdi + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x12cbd263;

    // 0x181118539: mov dword ptr [rdi + 0x1a8], esi
    *(uint32_t*)0x7fff001fefe8 = 0xbe216ac9;

    // 0x181118545: mov dword ptr [rdi + 0x1ac], ecx
    *(uint32_t*)0x7fff001fefec = 0x8d18c5cd;

    // 0x181118553: mov dword ptr [rdi + 0x1b0], eax
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint32_t*)0x7fff001feff0 = t524;

    // 0x1803fd641: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd646;

    // 0x1803fd64e: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x1803fd653;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v7639;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t532;
    *(uint8_t*)0x7fff001fefee = t533;
    *(uint8_t*)0x7fff001fefed = t534;
    *(uint8_t*)0x7fff001fefec = t535;
    *(uint8_t*)0x7fff001fefeb = t536;
    *(uint8_t*)0x7fff001fefea = t537;
    *(uint8_t*)0x7fff001fefe9 = t538;
    *(uint64_t*)0x7fff001fefe8 = v7643;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t539;
    *(uint8_t*)0x7fff001fefe6 = t540;
    *(uint8_t*)0x7fff001fefe5 = t541;
    *(uint8_t*)0x7fff001fefe4 = t542;
    *(uint8_t*)0x7fff001fefe3 = t543;
    *(uint8_t*)0x7fff001fefe2 = t544;
    *(uint8_t*)0x7fff001fefe1 = t545;
    *(uint64_t*)0x7fff001fefe0 = v7659;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v7617;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t553;
    *(uint8_t*)0x7fff001fefd6 = t554;
    *(uint8_t*)0x7fff001fefd5 = t555;
    *(uint8_t*)0x7fff001fefd4 = t556;
    *(uint8_t*)0x7fff001fefd3 = t557;
    *(uint8_t*)0x7fff001fefd2 = t558;
    *(uint8_t*)0x7fff001fefd1 = t559;
    *(uint64_t*)0x7fff001fefd0 = v7651;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t560;
    *(uint8_t*)0x7fff001fefa6 = t561;
    *(uint8_t*)0x7fff001fefa5 = t562;
    *(uint8_t*)0x7fff001fefa4 = t563;
    *(uint8_t*)0x7fff001fefa3 = t564;
    *(uint8_t*)0x7fff001fefa2 = t565;
    *(uint8_t*)0x7fff001fefa1 = t566;
    *(uint64_t*)0x7fff001fefa0 = v7798;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = 0xf0;
    *(uint8_t*)0x7fff001fef9e = 0x80;
    *(uint8_t*)0x7fff001fef9d = 0x6a;
    *(uint8_t*)0x7fff001fef9c = 0x2d;
    *(uint8_t*)0x7fff001fef9b = 0x8;
    *(uint8_t*)0x7fff001fef9a = 0x73;
    *(uint8_t*)0x7fff001fef99 = 0x8;
    *(uint64_t*)0x7fff001fef98 = v7763;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7852;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
