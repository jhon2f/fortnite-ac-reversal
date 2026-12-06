# Devirtualized pseudocode — chain driver_140488525

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140488525` |
| seed | `0x58bce8fe24fb4cc4` |
| insns_emulated | `2636` |
| expected_insns | `2575` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140437f65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2315 |
| raw mem_writes | 2698 |
| stmts after lifting | 5013 |
| constant-only writes before fold | 3236 |
| constant-only writes after fold  | 3236 |
| byte-stores coalesced | 277 |
| stmts killed by DCE | 2194 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff190
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3587 ^ v3585)
    t2 = (v3589 * v3585)
    t3 = (v3600 >> 0x3c)
    t4 = (v3609 >> 0x20)
    t5 = (v3611 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
    t6 = (v3618 ^ v3596)
    t7 = (v3634 ^ v3632)
    t8 = (v3636 * v3632)
    t9 = (v3647 >> 0x3c)
   t10 = (v3656 >> 0x20)
   t11 = (v3658 >> (zext<64>(extract<7:0>(v3649)) & 0x3f))
   t12 = (v3625 * v3585)
   t13 = (v3665 ^ v3643)
   t14 = (v3676 * v3632)
   t15 = (v3683 ^ v3672)
   t16 = concat(0x0, ((v3709 == 1) ? 0x1 : 0x0))
   t17 = (v3715 ^ v3713)
   t18 = (v3728 * v3713)
   t19 = (v3739 >> 0x3c)
   t20 = (v3748 >> 0x20)
   t21 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t22 = (v3757 ^ v3735)
   t23 = (v3764 * v3713)
   t24 = (v3771 ^ v3672)
   t25 = concat(extract<63:8>(v2403), ((v3790 == 1) ? 0x1 : 0x0))
   t26 = (v3583 ^ v3798)
   t27 = (v3800 * v3798)
   t28 = (v3811 >> 0x3c)
   t29 = (v3820 >> 0x20)
   t30 = (v3822 >> (zext<64>(extract<7:0>(v3813)) & 0x3f))
   t31 = (v3829 ^ v3807)
   t32 = (v3836 * v3798)
   t33 = (v3843 ^ v3672)
   t34 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v2403), (((v3790 == 1) ? 0x1 : 0x0) & ((v3869 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v2403), 0x0)
   t37 = (v4217 - v4133)
   t38 = (v4233 - v4133)
   t39 = (v4235 - v4229)
   t40 = (v4229 + v4133)
   t41 = concat(0x0, (((v3709 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)))
   t42 = (v5002 ^ v4998)
   t43 = (v5004 * v4998)
   t44 = (v5015 >> 0x3c)
   t45 = (v5024 >> 0x20)
   t46 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
   t47 = (v5033 ^ v5011)
   t48 = (v5051 * v4998)
   t49 = (v5058 ^ v3672)
   t50 = (v5086 - v4956)
   t51 = (v5149 + v5141)
   t52 = (v5239 ^ v5241)
   t53 = (v5250 - v5243)
   t54 = (v5293 - v5243)
   t55 = (v5295 - v5289)
   t56 = (v5252 - v5289)
   t57 = (v5289 + v5243)
   t58 = (v5396 ^ v5241)
   t59 = (v5424 - v5404)
   t60 = (v5463 + v5404)
   t61 = (v5484 - v5477)
   t62 = (v5494 + v5486)
   t63 = (v5506 + v5543)
   t64 = (v6104 - v6100)
   t65 = (v6077 - v6100)
   t66 = (v6179 - v5243)
   t67 = (v6189 + v5243)
   t68 = (v6386 - v4133)
   t69 = (v6635 - v6673)
   t70 = (v6675 - v6407)
   t71 = (v6683 + v6666)
   t72 = (v6673 + v6407)
   t73 = (v6814 - v6782)
   t74 = (v6834 + v6832)
   t75 = concat(extract<63:8>(v6407), 0x0)
   t76 = zext<?>(v7992)
   t77 = concat(extract<63:8>(v7993), 0x0)
   t78 = (v7301 * v8216)
   t79 = concat(extract<63:8>(v8224), 0x0)
   t80 = (v9176 ^ v9172)
   t81 = (v9178 * v9172)
   t82 = (v9189 >> 0x3c)
   t83 = (v9198 >> 0x20)
   t84 = (v9200 >> (zext<64>(extract<7:0>(v9191)) & 0x3f))
   t85 = (v9216 ^ v9214)
   t86 = (v9220 * v9214)
   t87 = (v9231 >> 0x3c)
   t88 = (v9240 >> 0x20)
   t89 = (v9242 >> (zext<64>(extract<7:0>(v9233)) & 0x3f))
   t90 = (v9207 ^ v9185)
   t91 = (v9256 * v9172)
   t92 = (v9249 ^ v9227)
   t93 = (v9267 * v9214)
   t94 = (v9274 ^ v9263)
   t95 = concat(0x9d2eb4023535ec, ((v9357 == 1) ? 0x1 : 0x0))
   t96 = (v9367 ^ v9365)
   t97 = (v9369 * v9365)
   t98 = (v9380 >> 0x3c)
   t99 = (v9389 >> 0x20)
  t100 = (v9391 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
  t101 = (v9398 ^ v9376)
  t102 = (v9405 * v9365)
  t103 = (v9412 ^ v9263)
  t104 = concat(0x0, ((v9438 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v9442)
  t106 = (v9454 ^ v9452)
  t107 = (v9456 * v9452)
  t108 = (v9467 >> 0x3c)
  t109 = (v9476 >> 0x20)
  t110 = (v9478 >> (zext<64>(extract<7:0>(v9469)) & 0x3f))
  t111 = (v9485 ^ v9463)
  t112 = (v9492 * v9452)
  t113 = concat(0x9d2eb4023535ec, (((v9357 == 1) ? 0x1 : 0x0) & ((v9438 == 1) ? 0x1 : 0x0)))
  t114 = (v9499 ^ v9263)
  t115 = concat(0x0, ((v9539 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v9543)
  t117 = (v9555 ^ v9553)
  t118 = (v9557 * v9553)
  t119 = (v9568 >> 0x3c)
  t120 = (v9577 >> 0x20)
  t121 = (v9579 >> (zext<64>(extract<7:0>(v9570)) & 0x3f))
  t122 = (v9586 ^ v9564)
  t123 = (v9593 * v9553)
  t124 = (v9600 ^ v9263)
  t125 = (v9622 - v9164)
  t126 = (v9691 + v9632)
  t127 = (v10229 - v10231)
  t128 = (v10287 ^ v7366)
  t129 = (v10296 - v10231)
  t130 = (v10283 + v10231)
  t131 = (v10298 - v10283)
  t132 = (v10233 - v10283)
  t133 = (v10406 - v10399)
  t134 = (v10416 + v10408)
  t135 = (v10466 + v10460)
  t136 = (v10493 * v10495)
  t137 = (v10503 * v10495)
  t138 = (v10497 + v10525)
  t139 = (v10510 - v10525)
  t140 = (v10610 - v7610)
  t141 = (v10612 + v10620)
  t142 = (v10662 - v10678)
  t143 = zext<?>(v10747)
  t144 = concat(extract<63:8>(v10748), (((v9539 == 1) ? 0x1 : 0x0) & ((v9357 == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v10748), 0x0)
  t146 = zext<?>(v10768)
  t147 = (v11278 - v11270)
  t148 = (v11280 + v11288)
  t149 = (v11304 - v11270)
  t150 = (v11306 - v11300)
  t151 = (v11314 + v11288)
  t152 = (v11290 - v11300)
  t153 = (v11300 + v11270)
  t154 = (v11370 + v11362)
  t155 = (v11544 + v9604)
  t156 = (v11582 + v11574)
  t157 = zext<?>(v11888)
  t158 = zext<?>(v12039)
  t159 = zext<?>(v12100)
  t160 = zext<?>(v12131)
  t161 = zext<?>(v12162)
  t162 = zext<?>(v12433)
  t163 = zext<?>(v12494)
  t164 = zext<?>(v12585)
  t165 = (v15495 - v15497)
  t166 = (v15513 * v15497)
  t167 = (v15533 - v15497)
  t168 = (v15667 * v15669)
  t169 = (v15683 * v15681)
  t170 = (v15685 + v15671)
  t171 = (v15677 * v15665)
  t172 = (v15701 * v15669)
  t173 = (v15669 * v15681)
  t174 = (v15713 + v15697)
  t175 = (v15707 + v15697)
  t176 = (v15907 - v15909)
  t177 = (v15950 - v15909)
  t178 = (v15952 - v15946)
  t179 = (v16208 + v15946)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = (v3687 - v3694)
  t265 = extract<63:56>(v3583)
  t266 = extract<55:48>(v3583)
  t267 = extract<47:40>(v3583)
  t268 = extract<39:32>(v3583)
  t269 = extract<31:24>(v3583)
  t270 = extract<23:16>(v3583)
  t271 = extract<15:8>(v3583)
  t272 = (v3775 - v3782)
  t273 = (v3847 - v3854)
  t274 = extract<63:56>(v4094)
  t275 = extract<55:48>(v4094)
  t276 = extract<47:40>(v4094)
  t277 = extract<39:32>(v4094)
  t278 = extract<31:24>(v4094)
  t279 = extract<23:16>(v4094)
  t280 = extract<15:8>(v4094)
  t281 = extract<63:56>(v4107)
  t282 = extract<55:48>(v4107)
  t283 = extract<47:40>(v4107)
  t284 = extract<39:32>(v4107)
  t285 = extract<31:24>(v4107)
  t286 = extract<23:16>(v4107)
  t287 = extract<15:8>(v4107)
  t288 = extract<63:56>(v4120)
  t289 = extract<55:48>(v4120)
  t290 = extract<47:40>(v4120)
  t291 = extract<39:32>(v4120)
  t292 = extract<31:24>(v4120)
  t293 = extract<23:16>(v4120)
  t294 = extract<15:8>(v4120)
  t295 = extract<63:56>(v4133)
  t296 = extract<55:48>(v4133)
  t297 = extract<47:40>(v4133)
  t298 = extract<39:32>(v4133)
  t299 = extract<31:24>(v4133)
  t300 = extract<23:16>(v4133)
  t301 = extract<15:8>(v4133)
  t302 = extract<63:56>(v4161)
  t303 = extract<55:48>(v4161)
  t304 = extract<47:40>(v4161)
  t305 = extract<39:32>(v4161)
  t306 = extract<31:24>(v4161)
  t307 = extract<23:16>(v4161)
  t308 = extract<15:8>(v4161)
  t309 = extract<63:56>(v4174)
  t310 = extract<55:48>(v4174)
  t311 = extract<47:40>(v4174)
  t312 = extract<39:32>(v4174)
  t313 = extract<31:24>(v4174)
  t314 = extract<23:16>(v4174)
  t315 = extract<15:8>(v4174)
  t316 = extract<63:56>(v4200)
  t317 = extract<55:48>(v4200)
  t318 = extract<47:40>(v4200)
  t319 = extract<39:32>(v4200)
  t320 = extract<31:24>(v4200)
  t321 = extract<23:16>(v4200)
  t322 = extract<15:8>(v4200)
  t323 = extract<63:56>(v5062)
  t324 = extract<55:48>(v5062)
  t325 = extract<47:40>(v5062)
  t326 = extract<39:32>(v5062)
  t327 = extract<31:24>(v5062)
  t328 = extract<23:16>(v5062)
  t329 = extract<15:8>(v5062)
  t330 = extract<63:56>(v5364)
  t331 = extract<55:48>(v5364)
  t332 = extract<47:40>(v5364)
  t333 = extract<39:32>(v5364)
  t334 = extract<31:24>(v5364)
  t335 = extract<23:16>(v5364)
  t336 = extract<15:8>(v5364)
  t337 = extract<63:56>(v5865)
  t338 = extract<55:48>(v5865)
  t339 = extract<47:40>(v5865)
  t340 = extract<39:32>(v5865)
  t341 = extract<31:24>(v5865)
  t342 = extract<23:16>(v5865)
  t343 = extract<15:8>(v5865)
  t344 = extract<63:56>(v5467)
  t345 = extract<55:48>(v5467)
  t346 = extract<47:40>(v5467)
  t347 = extract<39:32>(v5467)
  t348 = extract<31:24>(v5467)
  t349 = extract<23:16>(v5467)
  t350 = extract<15:8>(v5467)
  t351 = extract<63:56>(v5547)
  t352 = extract<55:48>(v5547)
  t353 = extract<47:40>(v5547)
  t354 = extract<39:32>(v5547)
  t355 = extract<31:24>(v5547)
  t356 = extract<23:16>(v5547)
  t357 = extract<15:8>(v5547)
  t358 = extract<63:56>(v6160)
  t359 = extract<55:48>(v6160)
  t360 = extract<47:40>(v6160)
  t361 = extract<39:32>(v6160)
  t362 = extract<31:24>(v6160)
  t363 = extract<23:16>(v6160)
  t364 = extract<15:8>(v6160)
  t365 = extract<63:56>(v6193)
  t366 = extract<55:48>(v6193)
  t367 = extract<47:40>(v6193)
  t368 = extract<39:32>(v6193)
  t369 = extract<31:24>(v6193)
  t370 = extract<23:16>(v6193)
  t371 = extract<15:8>(v6193)
  t372 = extract<63:56>(v6388)
  t373 = extract<55:48>(v6388)
  t374 = extract<47:40>(v6388)
  t375 = extract<39:32>(v6388)
  t376 = extract<31:24>(v6388)
  t377 = extract<23:16>(v6388)
  t378 = extract<15:8>(v6388)
  t379 = extract<63:56>(v6745)
  t380 = extract<55:48>(v6745)
  t381 = extract<47:40>(v6745)
  t382 = extract<39:32>(v6745)
  t383 = extract<31:24>(v6745)
  t384 = extract<23:16>(v6745)
  t385 = extract<15:8>(v6745)
  t386 = extract<63:56>(v6995)
  t387 = extract<55:48>(v6995)
  t388 = extract<47:40>(v6995)
  t389 = extract<39:32>(v6995)
  t390 = extract<31:24>(v6995)
  t391 = extract<23:16>(v6995)
  t392 = extract<15:8>(v6995)
  t393 = extract<63:56>(v7275)
  t394 = extract<55:48>(v7275)
  t395 = extract<47:40>(v7275)
  t396 = extract<39:32>(v7275)
  t397 = extract<31:24>(v7275)
  t398 = extract<23:16>(v7275)
  t399 = extract<15:8>(v7275)
  t400 = extract<63:56>(v7288)
  t401 = extract<55:48>(v7288)
  t402 = extract<47:40>(v7288)
  t403 = extract<39:32>(v7288)
  t404 = extract<31:24>(v7288)
  t405 = extract<23:16>(v7288)
  t406 = extract<15:8>(v7288)
  t407 = extract<63:56>(v7301)
  t408 = extract<55:48>(v7301)
  t409 = extract<47:40>(v7301)
  t410 = extract<39:32>(v7301)
  t411 = extract<31:24>(v7301)
  t412 = extract<23:16>(v7301)
  t413 = extract<15:8>(v7301)
  t414 = extract<63:56>(v7314)
  t415 = extract<55:48>(v7314)
  t416 = extract<47:40>(v7314)
  t417 = extract<39:32>(v7314)
  t418 = extract<31:24>(v7314)
  t419 = extract<23:16>(v7314)
  t420 = extract<15:8>(v7314)
  t421 = extract<63:56>(v7353)
  t422 = extract<55:48>(v7353)
  t423 = extract<47:40>(v7353)
  t424 = extract<39:32>(v7353)
  t425 = extract<31:24>(v7353)
  t426 = extract<23:16>(v7353)
  t427 = extract<15:8>(v7353)
  t428 = extract<63:56>(v7366)
  t429 = extract<55:48>(v7366)
  t430 = extract<47:40>(v7366)
  t431 = extract<39:32>(v7366)
  t432 = extract<31:24>(v7366)
  t433 = extract<23:16>(v7366)
  t434 = extract<15:8>(v7366)
  t435 = extract<63:56>(v7379)
  t436 = extract<55:48>(v7379)
  t437 = extract<47:40>(v7379)
  t438 = extract<39:32>(v7379)
  t439 = extract<31:24>(v7379)
  t440 = extract<23:16>(v7379)
  t441 = extract<15:8>(v7379)
  t442 = extract<63:56>(v7418)
  t443 = extract<55:48>(v7418)
  t444 = extract<47:40>(v7418)
  t445 = extract<39:32>(v7418)
  t446 = extract<31:24>(v7418)
  t447 = extract<23:16>(v7418)
  t448 = extract<15:8>(v7418)
  t449 = extract<31:0>(v7047)
  t450 = extract<63:56>(v8224)
  t451 = extract<55:48>(v8224)
  t452 = extract<47:40>(v8224)
  t453 = extract<39:32>(v8224)
  t454 = extract<31:24>(v8224)
  t455 = extract<23:16>(v8224)
  t456 = extract<15:8>(v8224)
  t457 = (v9342 - v9349)
  t458 = ((v9357 == 1) ? 0x1 : 0x0)
  t459 = (v9416 - v9423)
  t460 = extract<31:0>(v9440)
  t461 = (v9517 - v9524)
  t462 = extract<31:0>(v9541)
  t463 = ((v9539 == 1) ? 0x1 : 0x0)
  t464 = extract<63:56>(v9604)
  t465 = extract<55:48>(v9604)
  t466 = extract<47:40>(v9604)
  t467 = extract<39:32>(v9604)
  t468 = extract<31:24>(v9604)
  t469 = extract<23:16>(v9604)
  t470 = extract<15:8>(v9604)
  t471 = extract<63:56>(v10363)
  t472 = extract<55:48>(v10363)
  t473 = extract<47:40>(v10363)
  t474 = extract<39:32>(v10363)
  t475 = extract<31:24>(v10363)
  t476 = extract<23:16>(v10363)
  t477 = extract<15:8>(v10363)
  t478 = extract<63:56>(v10474)
  t479 = extract<55:48>(v10474)
  t480 = extract<47:40>(v10474)
  t481 = extract<39:32>(v10474)
  t482 = extract<31:24>(v10474)
  t483 = extract<23:16>(v10474)
  t484 = extract<15:8>(v10474)
  t485 = extract<63:56>(v10589)
  t486 = extract<55:48>(v10589)
  t487 = extract<47:40>(v10589)
  t488 = extract<39:32>(v10589)
  t489 = extract<31:24>(v10589)
  t490 = extract<23:16>(v10589)
  t491 = extract<15:8>(v10589)
  t492 = extract<63:56>(v11380)
  t493 = extract<55:48>(v11380)
  t494 = extract<47:40>(v11380)
  t495 = extract<39:32>(v11380)
  t496 = extract<31:24>(v11380)
  t497 = extract<23:16>(v11380)
  t498 = extract<15:8>(v11380)
  t499 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11389, v11390, v11391, v11392, v11393, v11394, v11395, v11396)
  t500 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t501 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6169, v6170, v6171, v6172, v6173, v6174, v6175, v6176)
  t502 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11021, v11022, v11023, v11024, v11025, v11026, v11027, v11028)
  t503 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v10974, v10975, v10976, v10977, v10978, v10979, v10980, v10981)
  t504 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v10598, v10599, v10600, v10601, v10602, v10603, v10604, v10605)
  t505 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10483, v10484, v10485, v10486, v10487, v10488, v10489, v10490)
  t506 = concat(v10385, v10386, v10387, v10388, v10389, v10390, v10391, v10392, v10374, v10375, v10376, v10377, v10378, v10379, v10380, v10381)
  t507 = extract<63:56>(v11798)
  t508 = extract<55:48>(v11798)
  t509 = extract<47:40>(v11798)
  t510 = extract<39:32>(v11798)
  t511 = extract<31:24>(v11798)
  t512 = extract<23:16>(v11798)
  t513 = extract<15:8>(v11798)
  t514 = extract<63:56>(v14012)
  t515 = extract<55:48>(v14012)
  t516 = extract<47:40>(v14012)
  t517 = extract<39:32>(v14012)
  t518 = extract<31:24>(v14012)
  t519 = extract<23:16>(v14012)
  t520 = extract<15:8>(v14012)
  t521 = extract<63:56>(v14025)
  t522 = extract<55:48>(v14025)
  t523 = extract<47:40>(v14025)
  t524 = extract<39:32>(v14025)
  t525 = extract<31:24>(v14025)
  t526 = extract<23:16>(v14025)
  t527 = extract<15:8>(v14025)
  t528 = extract<63:56>(v14038)
  t529 = extract<55:48>(v14038)
  t530 = extract<47:40>(v14038)
  t531 = extract<39:32>(v14038)
  t532 = extract<31:24>(v14038)
  t533 = extract<23:16>(v14038)
  t534 = extract<15:8>(v14038)
  t535 = extract<63:56>(v14077)
  t536 = extract<55:48>(v14077)
  t537 = extract<47:40>(v14077)
  t538 = extract<39:32>(v14077)
  t539 = extract<31:24>(v14077)
  t540 = extract<23:16>(v14077)
  t541 = extract<15:8>(v14077)
  t542 = extract<63:56>(v14090)
  t543 = extract<55:48>(v14090)
  t544 = extract<47:40>(v14090)
  t545 = extract<39:32>(v14090)
  t546 = extract<31:24>(v14090)
  t547 = extract<23:16>(v14090)
  t548 = extract<15:8>(v14090)
  t549 = extract<63:56>(v15631)
  t550 = extract<55:48>(v15631)
  t551 = extract<47:40>(v15631)
  t552 = extract<39:32>(v15631)
  t553 = extract<31:24>(v15631)
  t554 = extract<23:16>(v15631)
  t555 = extract<15:8>(v15631)
  t556 = extract<63:56>(v15763)
  t557 = extract<55:48>(v15763)
  t558 = extract<47:40>(v15763)
  t559 = extract<39:32>(v15763)
  t560 = extract<31:24>(v15763)
  t561 = extract<23:16>(v15763)
  t562 = extract<15:8>(v15763)
  t563 = extract<63:56>(v15911)
  t564 = extract<55:48>(v15911)
  t565 = extract<47:40>(v15911)
  t566 = extract<39:32>(v15911)
  t567 = extract<31:24>(v15911)
  t568 = extract<23:16>(v15911)
  t569 = extract<15:8>(v15911)
  t570 = extract<63:56>(v16248)
  t571 = extract<55:48>(v16248)
  t572 = extract<47:40>(v16248)
  t573 = extract<39:32>(v16248)
  t574 = extract<31:24>(v16248)
  t575 = extract<23:16>(v16248)
  t576 = extract<15:8>(v16248)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423253f4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b513ff: mov rbp, rsp
    rbp = v2770;

    // 0x141b51409: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b51411: mov r14, r12
    r14 = v2673;

    // 0x141b5141b: mov rcx, r12
    rcx = v2796;

    // 0x141b5141e: sub rcx, rax
    rcx = v2798;

    // 0x141b51421: mov r15, rcx
    r15 = v2800;

    // 0x141b5142e: mov rdi, rax
    rdi = v2792;

    // 0x141b51431: mov r13, rax
    r13 = v2792;

    // 0x141b51434: xor rdi, rdx
    rdi = v2810;

    // 0x141b5143b: mov rcx, rdi
    rcx = v2823;

    // 0x141b51442: mov rax, rdi
    rax = v2823;

    // 0x141b51459: mov r8, r13
    r8 = v2814;

    // 0x141b5145c: xor r8, rdi
    r8 = v2859;

    // 0x141b51463: mov rcx, r8
    rcx = v2870;

    // 0x141b5146a: mov rsi, r8
    rsi = v2870;

    // 0x141b514a0: mov rdi, r13
    rdi = v2814;

    // 0x141b514a3: xor rdi, rax
    rdi = v2939;

    // 0x141b514aa: mov rcx, rdi
    rcx = v2950;

    // 0x141b514b1: mov r10, rdi
    r10 = v2950;

    // 0x141b514e1: or rcx, r8
    rcx = v2930;

    // 0x141b514f2: mov r10, r13
    r10 = v2814;

    // 0x141b514f5: xor r10, r8
    r10 = v3053;

    // 0x141b514fc: mov rcx, r10
    rcx = v3064;

    // 0x141b51503: mov r11, r10
    r11 = v3064;

    // 0x141b5153b: imul r15, rax
    r15 = v2808;

    // 0x141b51543: mov rdx, r14
    rdx = v2794;

    // 0x141b5154a: mov rsi, qword ptr [r14 + 0x198]
    rsi = v2731;

    // 0x141b5156e: sub r14, r13
    r14 = v3223;

    // 0x141b51574: imul r14, rax
    r14 = v3233;

    // 0x141b51578: mov r15, rax
    r15 = v3221;

    // 0x141b5159b: mov r10, r13
    r10 = v2814;

    // 0x141b5159e: xor r10, rdi
    r10 = v3277;

    // 0x141b515a5: mov rcx, r10
    rcx = v3288;

    // 0x141b515ac: mov rax, r10
    rax = v3288;

    // 0x141b515c7: mov r11, r13
    r11 = v2814;

    // 0x141b515ca: xor r11, r10
    r11 = v3328;

    // 0x141b515d1: mov rcx, r11
    rcx = v3339;

    // 0x141b515d8: mov rdi, r11
    rdi = v3339;

    // 0x141b515ec: mov rsi, rax
    rsi = v3324;

    // 0x141b515f9: mov r11, r13
    r11 = v2814;

    // 0x141b515fc: mov rax, r13
    rax = v2814;

    // 0x141b51603: xor r11, r10
    r11 = v3388;

    // 0x141b5160a: mov rcx, r11
    rcx = v3412;

    // 0x141b51611: mov r13, r11
    r13 = v3412;

    // 0x141b51654: mov r11, rax
    r11 = v3392;

    // 0x141b51657: xor r11, r10
    r11 = v3497;

    // 0x141b5165e: mov rcx, r11
    rcx = v3508;

    // 0x141b51665: mov r13, r11
    r13 = v3508;

    // 0x141b51693: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x141b516a4: mov r13, rsi
    r13 = v3583;

    // 0x141b516a7: xor r13, r10
    r13 = t1;

    // 0x141b516aa: imul r13, r10
    r13 = t2;

    // 0x141b516ae: mov rcx, r13
    rcx = v3596;

    // 0x141b516b1: shr rcx, 0x3c
    rcx = t3;

    // 0x141b516b5: mov rdi, r13
    rdi = v3596;

    // 0x141b516b8: shr rdi, 0x20
    rdi = t4;

    // 0x141b516bc: shr rdi, cl
    rdi = t5;

    // 0x141b516bf: xor rdi, r13
    rdi = t6;

    // 0x141b516cc: mov rdx, rsi
    rdx = v3583;

    // 0x141b516cf: xor rdx, r13
    rdx = t7;

    // 0x141b516d2: imul rdx, r13
    rdx = t8;

    // 0x141b516d6: mov rcx, rdx
    rcx = v3643;

    // 0x141b516d9: shr rcx, 0x3c
    rcx = t9;

    // 0x141b516dd: mov rax, rdx
    rax = v3643;

    // 0x141b516e0: shr rax, 0x20
    rax = t10;

    // 0x141b516e4: shr rax, cl
    rax = t11;

    // 0x141b516e7: imul rdi, r10
    rdi = t12;

    // 0x141b516eb: xor rax, rdx
    rax = t13;

    // 0x141b516ee: imul rax, r13
    rax = t14;

    // 0x141b516f2: xor rax, rdi
    rax = t15;

    // 0x141b51705: sete r13b
    r13 = t16;

    // 0x141b51713: mov rdx, rsi
    rdx = v3583;

    // 0x141b5171a: xor rdx, rax
    rdx = t17;

    // 0x141b5171d: imul rdx, rax
    rdx = t18;

    // 0x141b51721: mov rcx, rdx
    rcx = v3735;

    // 0x141b51724: shr rcx, 0x3c
    rcx = t19;

    // 0x141b51728: mov r10, rdx
    r10 = v3735;

    // 0x141b5172b: shr r10, 0x20
    r10 = t20;

    // 0x141b5172f: shr r10, cl
    r10 = t21;

    // 0x141b51732: xor r10, rdx
    r10 = t22;

    // 0x141b51735: imul r10, rax
    r10 = t23;

    // 0x141b51739: xor r10, rdi
    r10 = t24;

    // 0x141b51749: sete bl
    rbx = t25;

    // 0x141b51759: xor rsi, rax
    rsi = t26;

    // 0x141b5175c: imul rsi, rax
    rsi = t27;

    // 0x141b51760: mov rcx, rsi
    rcx = v3807;

    // 0x141b51763: shr rcx, 0x3c
    rcx = t28;

    // 0x141b51767: mov r10, rsi
    r10 = v3807;

    // 0x141b5176a: shr r10, 0x20
    r10 = t29;

    // 0x141b5176e: shr r10, cl
    r10 = t30;

    // 0x141b51771: xor r10, rsi
    r10 = t31;

    // 0x141b51774: imul r10, rax
    r10 = t32;

    // 0x141b51778: xor r10, rdi
    r10 = t33;

    // 0x141b5178a: sete cl
    rcx = t34;

    // 0x141b5178d: mov rsi, rcx
    rsi = v3871;

    // 0x141b51794: mov rax, qword ptr [rbp - 0x20]
    rax = v3191;

    // 0x141b5179b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3264;

    // 0x141b517a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3128;

    // 0x141b517ac: or rcx, rax
    rcx = v3913;

    // 0x141b517af: or r9, qword ptr [rbp - 0x28]
    r9 = v3024;

    // 0x141b517b3: or r9, rcx
    r9 = v3922;

    // 0x141b517c4: or r9, r8
    r9 = v3936;

    // 0x141b517c7: and bl, sil
    rbx = t35;

    // 0x141b517ca: and bl, dl
    rbx = t36;

    // 0x141b517d2: or rax, r9
    rax = v3963;

    // 0x141b517df: imul rcx, rax
    rcx = v4000;

    // 0x141b517ed: mul rdx
    rax = v4006;

    // 0x141b517f0: add rdx, rcx
    rdx = v4002;

    // 0x141b51800: mov r10, rax
    r10 = v4023;

    // 0x141b5181e: mov rax, qword ptr [rbp - 0x68]
    rax = v2814;

    // 0x141b51822: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3163;

    // 0x141b51826: add rax, rcx
    rax = v4067;

    // 0x141b51829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2794;

    // 0x141b5182d: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141b51834: mov rcx, rdx
    rcx = v4077;

    // 0x141b51837: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x141b5183f: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141b5184a: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141b51852: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x141b51860: mov rsi, qword ptr [rcx + 0xa8]
    rsi = v2315;

    // 0x141b51867: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x141b51875: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x141b51883: mov r8, qword ptr [rcx + 0x150]
    r8 = v2403;

    // 0x141b5189f: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x141b518b5: mov rax, r12
    rax = v2796;

    // 0x141b518b8: sub rax, rdx
    rax = t37;

    // 0x141b518bb: mov r9, qword ptr [rbp - 0x78]
    r9 = v3145;

    // 0x141b518bf: imul rax, r9
    rax = v4219;

    // 0x141b518ca: sub rcx, rdx
    rcx = t38;

    // 0x141b518cd: sub rcx, rax
    rcx = t39;

    // 0x141b518d0: add rax, rdx
    rax = t40;

    // 0x141b518d3: imul rcx, r15
    rcx = v4243;

    // 0x141b518ef: mov rcx, r14
    rcx = v4215;

    // 0x141b5191c: or rdx, rax
    rdx = v4325;

    // 0x141b51933: add rdx, r14
    rdx = v4215;

    // 0x141b51939: mov rcx, r14
    rcx = v4215;

    // 0x141b51951: or rcx, rdx
    rcx = v4386;

    // 0x141b51954: mov rdx, r12
    rdx = v2796;

    // 0x141b51957: sub rdx, rcx
    rdx = v4443;

    // 0x141b5195a: imul rdx, r9
    rdx = v4445;

    // 0x141b5195e: mov r8, r9
    r8 = v4227;

    // 0x141b5197f: sub r9, rcx
    r9 = v4488;

    // 0x141b51982: add rcx, rdx
    rcx = v4453;

    // 0x141b51988: imul r9, r15
    r9 = v4514;

    // 0x141b519a1: mov r10, qword ptr [rbp - 0x20]
    r10 = v3191;

    // 0x141b519ab: imul r12, r8
    r12 = v4550;

    // 0x141b519af: mov rbx, r8
    rbx = v4457;

    // 0x141b519b8: imul rax, r15
    rax = v4572;

    // 0x141b519bc: mov r9, r15
    r9 = v3245;

    // 0x141b519f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v3264;

    // 0x141b51a01: add r12, rdx
    r12 = v4651;

    // 0x141b51a1e: mov r15, r10
    r15 = v4541;

    // 0x141b51a45: add r10, rdx
    r10 = v4721;

    // 0x141b51a52: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2814;

    // 0x141b51a56: mov rdx, rsi
    rdx = v4743;

    // 0x141b51a59: xor rdx, rax
    rdx = v4741;

    // 0x141b51a60: mov rcx, rdx
    rcx = v4754;

    // 0x141b51a67: mov r8, rdx
    r8 = v4754;

    // 0x141b51a90: mov rdx, rsi
    rdx = v4743;

    // 0x141b51a93: xor rdx, rax
    rdx = v4807;

    // 0x141b51a9a: mov rcx, rdx
    rcx = v4818;

    // 0x141b51aa1: mov rsi, rdx
    rsi = v4818;

    // 0x141b51aa8: shr rsi, cl
    rsi = v4833;

    // 0x141b51ad2: mov r10, rbx
    r10 = v4562;

    // 0x141b51ad5: imul rcx, rbx
    rcx = v4896;

    // 0x141b51ad9: mov rdx, r9
    rdx = v4584;

    // 0x141b51adc: mov r12, r15
    r12 = v4691;

    // 0x141b51af9: mov rbx, rdx
    rbx = v4914;

    // 0x141b51b03: add rax, rcx
    rax = v4906;

    // 0x141b51b06: mov rcx, rsi
    rcx = v4876;

    // 0x141b51b19: and r13b, byte ptr [rbp - 0x58]
    r13 = t41;

    // 0x141b51b2a: mov r9, qword ptr [rbp - 0x80]
    r9 = v3583;

    // 0x141b51b2e: mov r8, r9
    r8 = v5000;

    // 0x141b51b31: xor r8, rsi
    r8 = t42;

    // 0x141b51b34: imul r8, rsi
    r8 = t43;

    // 0x141b51b38: mov rcx, r8
    rcx = v5011;

    // 0x141b51b3b: shr rcx, 0x3c
    rcx = t44;

    // 0x141b51b3f: mov r15, r8
    r15 = v5011;

    // 0x141b51b42: shr r15, 0x20
    r15 = t45;

    // 0x141b51b46: shr r15, cl
    r15 = t46;

    // 0x141b51b4d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3871;

    // 0x141b51b54: xor r15, r8
    r15 = t47;

    // 0x141b51b57: imul r15, rsi
    r15 = t48;

    // 0x141b51b5b: xor r15, rdi
    r15 = t49;

    // 0x141b51b62: mov r11, qword ptr [rbp - 0x88]
    r11 = v3945;

    // 0x141b51b6d: mov rcx, r15
    rcx = v5062;

    // 0x141b51b70: sub rcx, rax
    rcx = t50;

    // 0x141b51b73: add rax, rdx
    rax = v4956;

    // 0x141b51b76: sub rcx, rdx
    rcx = v5088;

    // 0x141b51b7c: mov r15, r12
    r15 = v4912;

    // 0x141b51b96: mov rdi, rdx
    rdi = v5133;

    // 0x141b51b99: sub rcx, rsi
    rcx = v5104;

    // 0x141b51ba6: add rdx, rcx
    rdx = t51;

    // 0x141b51bad: add rax, rsi
    rax = v5159;

    // 0x141b51bc1: mov r8, r13
    r8 = v5044;

    // 0x141b51bc4: add rcx, rdx
    rcx = v5177;

    // 0x141b51be6: mov r13, r12
    r13 = v4912;

    // 0x141b51bec: mov r15, r9
    r15 = v5000;

    // 0x141b51bef: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4174;

    // 0x141b51bf6: xor r15, r9
    r15 = t52;

    // 0x141b51bf9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4094;

    // 0x141b51bfd: sub rsi, r15
    rsi = t53;

    // 0x141b51c00: mov r12, r11
    r12 = v5080;

    // 0x141b51c03: or r12, rbx
    r12 = v4943;

    // 0x141b51c0d: mov rax, r12
    rax = v5280;

    // 0x141b51c10: imul rax, rsi
    rax = v5252;

    // 0x141b51c14: mov rcx, r14
    rcx = v5231;

    // 0x141b51c17: sub rcx, r15
    rcx = t54;

    // 0x141b51c1a: sub rcx, rax
    rcx = t55;

    // 0x141b51c1d: sub rsi, rax
    rsi = t56;

    // 0x141b51c20: add rax, r15
    rax = t57;

    // 0x141b51c2b: add rax, rcx
    rax = v5319;

    // 0x141b51c2e: sub rsi, rcx
    rsi = v5311;

    // 0x141b51c31: mov rdx, r8
    rdx = v5189;

    // 0x141b51c38: add rsi, rax
    rsi = v5342;

    // 0x141b51c49: mov rsi, r13
    rsi = v5229;

    // 0x141b51c5c: xor rcx, r9
    rcx = t58;

    // 0x141b51c61: mov r8, r13
    r8 = v5229;

    // 0x141b51c69: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4107;

    // 0x141b51c70: sub rsi, rcx
    rsi = t59;

    // 0x141b51c7b: or r13, rdx
    r13 = v5436;

    // 0x141b51c7e: mov r10, rdx
    r10 = v5358;

    // 0x141b51c85: imul r13, rsi
    r13 = v5426;

    // 0x141b51c89: add r13, rcx
    r13 = t60;

    // 0x141b51c99: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4120;

    // 0x141b51c9d: sub rdx, rax
    rdx = t61;

    // 0x141b51caa: add rcx, rdx
    rcx = t62;

    // 0x141b51cba: mov r9, rdi
    r9 = v5139;

    // 0x141b51cbd: or r9, r10
    r9 = v5450;

    // 0x141b51cc0: mov rax, r12
    rax = v5280;

    // 0x141b51cc3: or rax, r9
    rax = v5523;

    // 0x141b51cca: imul rcx, rax
    rcx = v5496;

    // 0x141b51cce: add r8, rcx
    r8 = t63;

    // 0x141b51cdb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2814;

    // 0x141b51cdf: mov r10, rdi
    r10 = v5557;

    // 0x141b51ce2: xor r10, rsi
    r10 = v5555;

    // 0x141b51ce9: mov rcx, r10
    rcx = v5568;

    // 0x141b51cf0: mov rdx, r10
    rdx = v5568;

    // 0x141b51cf7: shr rdx, cl
    rdx = v5583;

    // 0x141b51d04: mov rax, rdi
    rax = v5557;

    // 0x141b51d07: xor rax, r11
    rax = v5597;

    // 0x141b51d0e: mov rcx, rax
    rcx = v5608;

    // 0x141b51d15: mov rbx, rax
    rbx = v5608;

    // 0x141b51d47: mov r10, rdi
    r10 = v5557;

    // 0x141b51d4a: xor r10, rax
    r10 = v5675;

    // 0x141b51d51: mov rcx, r10
    rcx = v5686;

    // 0x141b51d58: mov r11, r10
    r11 = v5686;

    // 0x141b51d83: mov r11, rdi
    r11 = v5557;

    // 0x141b51d86: xor r11, rax
    r11 = v5742;

    // 0x141b51d8d: mov rcx, r11
    rcx = v5753;

    // 0x141b51d94: mov rbx, r11
    rbx = v5753;

    // 0x141b51d9e: or r10, rsi
    r10 = v5668;

    // 0x141b51db8: mov rsi, rdi
    rsi = v5557;

    // 0x141b51dbb: mov rax, rdi
    rax = v5557;

    // 0x141b51dbe: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4215;

    // 0x141b51dc5: sub rax, rbx
    rax = v5818;

    // 0x141b51dc8: mov r11, qword ptr [rbp - 0x78]
    r11 = v3145;

    // 0x141b51dd2: or rcx, r10
    rcx = v5782;

    // 0x141b51dd5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x141b51dd9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5191;

    // 0x141b51de0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5364;

    // 0x141b51df0: mov r8, rcx
    r8 = v5850;

    // 0x141b51df6: mov rcx, rsi
    rcx = v5816;

    // 0x141b51df9: mov r13, rsi
    r13 = v5816;

    // 0x141b51e03: or rcx, rdx
    rcx = v5902;

    // 0x141b51e18: sub rdx, rcx
    rdx = v5924;

    // 0x141b51e20: sub rax, r11
    rax = v5822;

    // 0x141b51e23: add rcx, rdx
    rcx = v5938;

    // 0x141b51e26: sub rax, rdx
    rax = v5942;

    // 0x141b51e2d: add rax, rcx
    rax = v5950;

    // 0x141b51e30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3191;

    // 0x141b51e3a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4526;

    // 0x141b51e4f: add rax, rbx
    rax = v5820;

    // 0x141b51e5f: mov rcx, rsi
    rcx = v5995;

    // 0x141b51e76: or rcx, rax
    rcx = v6029;

    // 0x141b51e79: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4161;

    // 0x141b51e80: sub rdx, rcx
    rdx = v6075;

    // 0x141b51e83: mov rax, rdx
    rax = v6077;

    // 0x141b51e86: mov rbx, r12
    rbx = v5280;

    // 0x141b51e90: imul rax, r12
    rax = v6085;

    // 0x141b51e94: sub r14, rcx
    r14 = v5231;

    // 0x141b51e97: add rcx, rax
    rcx = v6100;

    // 0x141b51e9a: sub r14, rax
    r14 = t64;

    // 0x141b51e9d: sub rdx, rax
    rdx = t65;

    // 0x141b51ea5: add rcx, r14
    rcx = v6112;

    // 0x141b51ea8: sub rdx, r14
    rdx = v6128;

    // 0x141b51eb0: add rdx, rcx
    rdx = v6140;

    // 0x141b51eba: mov rax, qword ptr [rbp - 0x80]
    rax = v3583;

    // 0x141b51ebe: sub rax, r15
    rax = t66;

    // 0x141b51ec1: imul rax, qword ptr [rbp - 0x50]
    rax = v6181;

    // 0x141b51ec6: add rax, r15
    rax = t67;

    // 0x141b51ed0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4046;

    // 0x141b51ed7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4187;

    // 0x141b51ee2: mov rax, qword ptr [rbp - 0xf0]
    rax = v4023;

    // 0x141b51eec: add rdx, rcx
    rdx = v6216;

    // 0x141b51eef: add rdx, qword ptr [rbp - 0xf8]
    rdx = v4265;

    // 0x141b51f09: mov r8, r13
    r8 = v5906;

    // 0x141b51f0f: mov r12, r13
    r12 = v5906;

    // 0x141b51f20: mov rdi, rdx
    rdi = v6292;

    // 0x141b51f32: add rdi, rax
    rdi = v6305;

    // 0x141b51f3c: mov r10, r15
    r10 = v6328;

    // 0x141b51f43: add r10, rdi
    r10 = v6320;

    // 0x141b51f53: add rcx, rcx
    rcx = v6351;

    // 0x141b51f60: add rax, r10
    rax = v6366;

    // 0x141b51f63: mov r11, rax
    r11 = v6368;

    // 0x141b51f66: sub rax, rcx
    rax = v6368;

    // 0x141b51f69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4200;

    // 0x141b51f6d: sub rcx, qword ptr [rbp - 0x90]
    rcx = t68;

    // 0x141b51f78: imul rbx, rcx
    rbx = v6388;

    // 0x141b51f9c: mov r9, r14
    r9 = v6420;

    // 0x141b51fa7: mov rcx, r13
    rcx = v5906;

    // 0x141b5202e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4133;

    // 0x141b52035: sub rax, rcx
    rax = t69;

    // 0x141b52038: sub rax, rbx
    rax = t70;

    // 0x141b5203b: add rax, r9
    rax = t71;

    // 0x141b5203e: add rcx, rbx
    rcx = t72;

    // 0x141b52041: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6388;

    // 0x141b52048: mov r8, qword ptr [rbp - 0x30]
    r8 = v5139;

    // 0x141b52050: add rcx, rax
    rcx = v6699;

    // 0x141b52053: sub rdx, rax
    rdx = v6709;

    // 0x141b52056: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5358;

    // 0x141b5205e: add rdx, rcx
    rdx = v6723;

    // 0x141b52061: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x141b52077: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4847;

    // 0x141b52081: imul rax, qword ptr [rbp - 0xc0]
    rax = v6770;

    // 0x141b5208c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4876;

    // 0x141b520a8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5062;

    // 0x141b520ac: sub rdx, rax
    rdx = t73;

    // 0x141b520af: sub rdx, rcx
    rdx = v6816;

    // 0x141b520b2: mov rsi, rdx
    rsi = v6824;

    // 0x141b520bf: add rdx, rsi
    rdx = t74;

    // 0x141b520c6: add rax, rcx
    rax = v6844;

    // 0x141b520da: add rcx, rdx
    rcx = v6862;

    // 0x141b520ef: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5280;

    // 0x141b520f6: imul rax, rdx
    rax = v6893;

    // 0x141b52104: imul rdx, rcx
    rdx = v6901;

    // 0x141b52119: sub rdx, rcx
    rdx = v6903;

    // 0x141b5211c: mov rsi, rdx
    rsi = v6921;

    // 0x141b52137: add rax, rcx
    rax = v6945;

    // 0x141b5213a: add rax, rdx
    rax = v6953;

    // 0x141b52155: pop rbp
    rbp = v2057;

    // 0x14293a5c7: mov rbp, rsp
    rbp = v7000;

    // 0x14293a5d1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14293a5d9: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14293a5e1: mov r14, qword ptr [r12 + 0x198]
    r14 = v6874;

    // 0x14293a603: setb bl
    rbx = t75;

    // 0x14293a61c: mov rdx, r13
    rdx = v7022;

    // 0x14293a642: imul r8, rsi
    r8 = v7109;

    // 0x14293a661: mov rdi, rax
    rdi = v7140;

    // 0x14293a667: mov r9, rdi
    r9 = v7144;

    // 0x14293a683: mov r9, qword ptr [r12 + 0xf0]
    r9 = v5970;

    // 0x14293a68f: add rcx, r10
    rcx = v7188;

    // 0x14293a69f: mov r10, r9
    r10 = v7196;

    // 0x14293a6a6: sub r8, r9
    r8 = v7212;

    // 0x14293a6ba: add r9, r10
    r9 = v7219;

    // 0x14293a6bd: mov r8, qword ptr [r12]
    r8 = v5852;

    // 0x14293a6c8: mov r8, qword ptr [r12 + 8]
    r8 = v5865;

    // 0x14293a6d1: mov r8, qword ptr [r12 + 0x30]
    r8 = v5467;

    // 0x14293a6da: mov r10, qword ptr [r12 + 0x50]
    r10 = v5547;

    // 0x14293a6e6: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14293a713: mov r8, qword ptr [r12 + 0x100]
    r8 = v6160;

    // 0x14293a71f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14293a72e: mov r8, qword ptr [r12 + 0x158]
    r8 = v6193;

    // 0x14293a73d: mov r8, qword ptr [r12 + 0x160]
    r8 = v6222;

    // 0x14293a74c: mov r8, qword ptr [r12 + 0x168]
    r8 = v6235;

    // 0x14293a75b: mov r8, qword ptr [r12 + 0x170]
    r8 = v6745;

    // 0x14293a7a5: imul r8, rsi
    r8 = v7480;

    // 0x14293a7d4: add rdx, rcx
    rdx = v7537;

    // 0x14293a817: imul rcx, rsi
    rcx = v7629;

    // 0x14293a841: mov rdx, rax
    rdx = v7581;

    // 0x14293a854: imul rdi, rsi
    rdi = v7702;

    // 0x14293a887: mov rdx, rax
    rdx = v7581;

    // 0x14293a89a: imul rdi, rsi
    rdi = v7777;

    // 0x14293a8b2: mov r9, r8
    r9 = v7806;

    // 0x14293a8e6: add rcx, r8
    rcx = v7853;

    // 0x14293a927: add rdi, r8
    rdi = v7930;

    // 0x14293a945: mov rcx, rax
    rcx = v7581;

    // 0x14293a958: mov ecx, ebx
    rcx = t76;

    // 0x14293a95a: or cl, r15b
    rcx = t77;

    // 0x14293a967: add rdx, rdi
    rdx = v8008;

    // 0x14293a98c: mov rdi, rax
    rdi = v7581;

    // 0x14293a9a6: add rdx, r8
    rdx = v8072;

    // 0x14293a9cb: mov rdi, rax
    rdi = v7581;

    // 0x14293a9e5: add rdx, r8
    rdx = v8136;

    // 0x14293aa03: mov rdi, rax
    rdi = v7581;

    // 0x14293aa24: add rdx, r8
    rdx = v8189;

    // 0x14293aa31: imul r10, rdi
    r10 = t78;

    // 0x14293aa3f: add r10, qword ptr [rdi + rdx]
    r10 = v8218;

    // 0x14293aa6e: add rdi, rdx
    rdi = v8274;

    // 0x14293aa7f: mov r11, qword ptr [rbp - 0x60]
    r11 = v7196;

    // 0x14293aa83: mov rdx, r11
    rdx = v8303;

    // 0x14293aa86: xor rdx, rax
    rdx = v8301;

    // 0x14293aa8d: mov rcx, rdx
    rcx = v8314;

    // 0x14293aa94: mov rdi, rdx
    rdi = v8314;

    // 0x14293aaa1: mov r9, rdi
    r9 = v8343;

    // 0x14293aaae: mov r8, r11
    r8 = v8303;

    // 0x14293aab1: xor r8, rdi
    r8 = v8352;

    // 0x14293aab8: mov rcx, r8
    rcx = v8363;

    // 0x14293aabf: mov rdx, r8
    rdx = v8363;

    // 0x14293aade: mov rdi, r11
    rdi = v8303;

    // 0x14293aae1: xor rdi, rax
    rdi = v8407;

    // 0x14293aae8: mov rcx, rdi
    rcx = v8418;

    // 0x14293aaef: mov r8, rdi
    r8 = v8418;

    // 0x14293ab27: sete r10b
    r10 = t79;

    // 0x14293ab39: mov r8, r11
    r8 = v8303;

    // 0x14293ab3c: xor r8, rdi
    r8 = v8509;

    // 0x14293ab43: mov rcx, r8
    rcx = v8520;

    // 0x14293ab4a: mov r9, r8
    r9 = v8520;

    // 0x14293ab7d: mov r8, r11
    r8 = v8303;

    // 0x14293ab80: xor r8, rdi
    r8 = v8583;

    // 0x14293ab87: mov rcx, r8
    rcx = v8594;

    // 0x14293ab8e: mov r9, r8
    r9 = v8594;

    // 0x14293abcb: mov r9, rbx
    r9 = v8154;

    // 0x14293abce: xor r9, rdi
    r9 = v8678;

    // 0x14293abd5: mov rcx, r9
    rcx = v8689;

    // 0x14293abdc: mov r8, r9
    r8 = v8689;

    // 0x14293abf7: mov r10, rbx
    r10 = v8154;

    // 0x14293abfa: mov r13, rbx
    r13 = v8154;

    // 0x14293abfd: xor r10, r9
    r10 = v8729;

    // 0x14293ac04: mov rcx, r10
    rcx = v8742;

    // 0x14293ac0b: mov rdi, r10
    rdi = v8742;

    // 0x14293ac3c: sub rdx, rax
    rdx = v8815;

    // 0x14293ac46: imul rdx, rcx
    rdx = v8817;

    // 0x14293ac68: mov r10, rbx
    r10 = v8154;

    // 0x14293ac6b: xor r10, r8
    r10 = v8862;

    // 0x14293ac72: mov rcx, r10
    rcx = v8873;

    // 0x14293ac79: mov rbx, r10
    rbx = v8873;

    // 0x14293acb8: mov r8, r13
    r8 = v8733;

    // 0x14293acbb: xor r8, rsi
    r8 = v8949;

    // 0x14293acc2: mov rcx, r8
    rcx = v8971;

    // 0x14293acc9: mov r9, r8
    r9 = v8971;

    // 0x14293acf0: mov r10, rsi
    r10 = v9035;

    // 0x14293ad01: mov r8, r13
    r8 = v8733;

    // 0x14293ad04: xor r8, rsi
    r8 = v9043;

    // 0x14293ad0b: mov rcx, r8
    rcx = v9054;

    // 0x14293ad12: mov r9, r8
    r9 = v9054;

    // 0x14293ad37: add rdx, rax
    rdx = v8838;

    // 0x14293ad3a: mov rax, r9
    rax = v9114;

    // 0x14293ad51: add r13, rdx
    r13 = v9132;

    // 0x14293ad5e: mov r9, qword ptr [rbp - 0x90]
    r9 = v7418;

    // 0x14293ad65: mov rsi, r9
    rsi = v9174;

    // 0x14293ad68: xor rsi, rdx
    rsi = t80;

    // 0x14293ad6b: imul rsi, rdx
    rsi = t81;

    // 0x14293ad6f: mov rcx, rsi
    rcx = v9185;

    // 0x14293ad72: shr rcx, 0x3c
    rcx = t82;

    // 0x14293ad76: mov rax, rsi
    rax = v9185;

    // 0x14293ad79: shr rax, 0x20
    rax = t83;

    // 0x14293ad7d: shr rax, cl
    rax = t84;

    // 0x14293ad8a: mov r8, r9
    r8 = v9174;

    // 0x14293ad8d: mov r10, r9
    r10 = v9174;

    // 0x14293ad90: xor r8, rdi
    r8 = t85;

    // 0x14293ad93: imul r8, rdi
    r8 = t86;

    // 0x14293ad97: mov rcx, r8
    rcx = v9227;

    // 0x14293ad9a: shr rcx, 0x3c
    rcx = t87;

    // 0x14293ad9e: mov r9, r8
    r9 = v9227;

    // 0x14293ada1: shr r9, 0x20
    r9 = t88;

    // 0x14293ada5: shr r9, cl
    r9 = t89;

    // 0x14293ada8: xor rax, rsi
    rax = t90;

    // 0x14293adab: imul rax, rdx
    rax = t91;

    // 0x14293adaf: xor r9, r8
    r9 = t92;

    // 0x14293adb2: imul r9, rdi
    r9 = t93;

    // 0x14293adc6: mov r8, qword ptr [rbp - 0x88]
    r8 = v7138;

    // 0x14293ade8: mov r15, rdx
    r15 = v9336;

    // 0x14293adeb: xor r9, rax
    r9 = t94;

    // 0x14293adfb: sete bl
    rbx = t95;

    // 0x14293ae0b: mov rsi, r10
    rsi = v9218;

    // 0x14293ae0e: xor rsi, rdx
    rsi = t96;

    // 0x14293ae11: imul rsi, rdx
    rsi = t97;

    // 0x14293ae15: mov rcx, rsi
    rcx = v9376;

    // 0x14293ae18: shr rcx, 0x3c
    rcx = t98;

    // 0x14293ae1c: mov rdi, rsi
    rdi = v9376;

    // 0x14293ae1f: shr rdi, 0x20
    rdi = t99;

    // 0x14293ae23: shr rdi, cl
    rdi = t100;

    // 0x14293ae26: xor rdi, rsi
    rdi = t101;

    // 0x14293ae29: imul rdi, rdx
    rdi = t102;

    // 0x14293ae2d: xor rdi, rax
    rdi = t103;

    // 0x14293ae3f: sete dl
    rdx = t104;

    // 0x14293ae42: mov r14d, edx
    r14 = t105;

    // 0x14293ae52: mov rsi, r10
    rsi = v9218;

    // 0x14293ae55: xor rsi, rdx
    rsi = t106;

    // 0x14293ae58: imul rsi, rdx
    rsi = t107;

    // 0x14293ae5c: mov rcx, rsi
    rcx = v9463;

    // 0x14293ae5f: shr rcx, 0x3c
    rcx = t108;

    // 0x14293ae63: mov rdi, rsi
    rdi = v9463;

    // 0x14293ae66: shr rdi, 0x20
    rdi = t109;

    // 0x14293ae6a: shr rdi, cl
    rdi = t110;

    // 0x14293ae6d: xor rdi, rsi
    rdi = t111;

    // 0x14293ae70: imul rdi, rdx
    rdi = t112;

    // 0x14293ae74: and bl, r14b
    rbx = t113;

    // 0x14293ae7a: xor rdi, rax
    rdi = t114;

    // 0x14293ae8c: sete dl
    rdx = t115;

    // 0x14293ae8f: mov r8d, edx
    r8 = t116;

    // 0x14293ae9f: mov rdi, r10
    rdi = v9218;

    // 0x14293aea2: xor rdi, rsi
    rdi = t117;

    // 0x14293aea5: imul rdi, rsi
    rdi = t118;

    // 0x14293aea9: mov rcx, rdi
    rcx = v9564;

    // 0x14293aeac: shr rcx, 0x3c
    rcx = t119;

    // 0x14293aeb0: mov rdx, rdi
    rdx = v9564;

    // 0x14293aeb3: shr rdx, 0x20
    rdx = t120;

    // 0x14293aeb7: shr rdx, cl
    rdx = t121;

    // 0x14293aeba: xor rdx, rdi
    rdx = t122;

    // 0x14293aebd: imul rdx, rsi
    rdx = t123;

    // 0x14293aec1: xor rdx, rax
    rdx = t124;

    // 0x14293aecb: mov rax, rdx
    rax = v9604;

    // 0x14293aece: sub rax, r13
    rax = t125;

    // 0x14293aed1: sub rax, r15
    rax = v9624;

    // 0x14293aee2: mov r10, r11
    r10 = v8303;

    // 0x14293aee5: xor r10, rsi
    r10 = v9651;

    // 0x14293aeec: mov rcx, r10
    rcx = v9662;

    // 0x14293aef3: mov r9, r10
    r9 = v9662;

    // 0x14293af07: add r14, rax
    r14 = t126;

    // 0x14293af1b: mov r10, r11
    r10 = v8303;

    // 0x14293af1e: mov rdx, r11
    rdx = v8303;

    // 0x14293af21: xor r10, rax
    r10 = v9712;

    // 0x14293af28: mov rcx, r10
    rcx = v9725;

    // 0x14293af2f: mov rsi, r10
    rsi = v9725;

    // 0x14293af4e: mov rax, qword ptr [rbp - 0x68]
    rax = v7026;

    // 0x14293af54: mov rax, qword ptr [rbp - 0x98]
    rax = v7808;

    // 0x14293af61: add rdi, r13
    rdi = v9164;

    // 0x14293af9e: mov r10, rdx
    r10 = v9716;

    // 0x14293afa1: xor r10, r9
    r10 = v9862;

    // 0x14293afa8: mov rcx, r10
    rcx = v9873;

    // 0x14293afaf: mov rbx, r10
    rbx = v9873;

    // 0x14293afde: mov r9, r8
    r9 = v9948;

    // 0x14293aff2: mov r8, rdx
    r8 = v9716;

    // 0x14293aff5: xor r8, r10
    r8 = v9963;

    // 0x14293affc: mov rcx, r8
    rcx = v9974;

    // 0x14293b003: mov rbx, r8
    rbx = v9974;

    // 0x14293b03b: xor rdx, rbx
    rdx = v10054;

    // 0x14293b042: mov rcx, rdx
    rcx = v10063;

    // 0x14293b049: mov rax, rdx
    rax = v10063;

    // 0x14293b05d: mov r8, qword ptr [rbp - 0x28]
    r8 = v8282;

    // 0x14293b079: sub rax, qword ptr [rbp - 0x20]
    rax = v10127;

    // 0x14293b07d: sub rax, r14
    rax = v10135;

    // 0x14293b080: sub rax, r11
    rax = v10143;

    // 0x14293b097: add rdi, r11
    rdi = v10169;

    // 0x14293b0b2: add rax, rcx
    rax = v10187;

    // 0x14293b0b5: mov r13, rax
    r13 = v10208;

    // 0x14293b0bc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7275;

    // 0x14293b0c0: mov r8, qword ptr [rbp - 0x30]
    r8 = v7353;

    // 0x14293b0c4: sub rdi, r8
    rdi = t127;

    // 0x14293b0c7: mov r14, qword ptr [rbp - 0x70]
    r14 = v9323;

    // 0x14293b0cb: mov rax, r14
    rax = v10241;

    // 0x14293b0ce: or rax, qword ptr [rbp - 0x18]
    rax = v8825;

    // 0x14293b0d2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9767;

    // 0x14293b0d6: or rax, rbx
    rax = v10245;

    // 0x14293b0d9: mov rdx, rax
    rdx = v10254;

    // 0x14293b0dc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9085;

    // 0x14293b0e0: or rdx, rcx
    rdx = v10261;

    // 0x14293b0e7: imul rdx, rdi
    rdx = v10233;

    // 0x14293b0eb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7379;

    // 0x14293b0f2: xor r11, qword ptr [rbp - 0xb0]
    r11 = t128;

    // 0x14293b0f9: mov rsi, r11
    rsi = v10289;

    // 0x14293b0fc: sub rsi, r8
    rsi = t129;

    // 0x14293b0ff: lea r10, [rdx + r8]
    r10 = t130;

    // 0x14293b103: sub rsi, rdx
    rsi = t131;

    // 0x14293b106: sub rdi, rdx
    rdi = t132;

    // 0x14293b109: mov r8, qword ptr [rbp - 0x58]
    r8 = v9822;

    // 0x14293b111: add r10, rsi
    r10 = v10306;

    // 0x14293b114: mov rdx, rdi
    rdx = v10316;

    // 0x14293b117: sub rdx, rsi
    rdx = v10338;

    // 0x14293b122: add rdx, r10
    rdx = v10330;

    // 0x14293b125: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6753;

    // 0x14293b13d: mov r10, qword ptr [rbp - 0x68]
    r10 = v7026;

    // 0x14293b144: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7288;

    // 0x14293b148: sub rdi, rdx
    rdi = t133;

    // 0x14293b155: add rsi, rdi
    rsi = t134;

    // 0x14293b158: or r15, r8
    r15 = v10324;

    // 0x14293b15b: or rax, r15
    rax = v10254;

    // 0x14293b15e: mov r13, r15
    r13 = v10426;

    // 0x14293b165: or rax, rcx
    rax = v10433;

    // 0x14293b168: imul rax, rsi
    rax = v10418;

    // 0x14293b179: add rsi, rax
    rsi = t135;

    // 0x14293b18a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7301;

    // 0x14293b191: imul rax, rdx
    rax = t136;

    // 0x14293b1a2: imul r8, rdx
    r8 = t137;

    // 0x14293b1a6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8825;

    // 0x14293b1aa: or rdx, rcx
    rdx = v10514;

    // 0x14293b1ad: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8224;

    // 0x14293b1b4: imul rsi, rdx
    rsi = v10523;

    // 0x14293b1b8: mov r15, rdx
    r15 = v10516;

    // 0x14293b1bf: add rax, rsi
    rax = t138;

    // 0x14293b1c2: sub r8, rsi
    r8 = t139;

    // 0x14293b1c5: or r14, rbx
    r14 = v10252;

    // 0x14293b1cc: mov rsi, r13
    rsi = v10440;

    // 0x14293b1cf: or rsi, r14
    rsi = v10558;

    // 0x14293b1d6: add r8, rax
    r8 = v10542;

    // 0x14293b1dd: mov r14, r9
    r14 = v10371;

    // 0x14293b1e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v7314;

    // 0x14293b1e7: sub rax, qword ptr [rbp - 0x118]
    rax = t140;

    // 0x14293b1f8: add rax, rdx
    rax = t141;

    // 0x14293b1fb: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7591;

    // 0x14293b209: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8784;

    // 0x14293b214: sub rdi, rdx
    rdi = v10632;

    // 0x14293b217: add rdi, qword ptr [rbp - 0xe0]
    rdi = v10646;

    // 0x14293b21e: sub rax, rdx
    rax = v10622;

    // 0x14293b221: add rdx, qword ptr [rbp - 0x128]
    rdx = v7643;

    // 0x14293b228: imul rdi, r15
    rdi = v10654;

    // 0x14293b22c: sub rax, rdi
    rax = t142;

    // 0x14293b236: add rdx, rax
    rdx = v10698;

    // 0x14293b24a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7340;

    // 0x14293b251: sub rdi, r13
    rdi = v10725;

    // 0x14293b259: mov r8, qword ptr [rbp - 0x148]
    r8 = v7327;

    // 0x14293b260: sbb r8, rcx
    r8 = v10737;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    rax = t143;

    // 0x14293b266: and al, byte ptr [rbp - 2]
    rax = t144;

    // 0x14293b269: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7138;

    // 0x14293b270: and al, dl
    rax = t145;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    rbx = t146;

    // 0x14293b27c: mov r15, r10
    r15 = v10397;

    // 0x14293b288: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7808;

    // 0x14293b296: mov r12, qword ptr [rbp - 0xd0]
    r12 = v9948;

    // 0x14293b2e9: add rdx, r8
    rdx = v10929;

    // 0x14293b2ec: add rax, r13
    rax = v10723;

    // 0x14293b306: or rsi, rax
    rsi = v10991;

    // 0x14293b321: add r8, rdx
    r8 = v11006;

    // 0x14293b330: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7366;

    // 0x14293b337: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8026;

    // 0x14293b33e: sub r8, rdx
    r8 = v11031;

    // 0x14293b341: mov r9, qword ptr [rbp - 0x30]
    r9 = v10558;

    // 0x14293b345: or rax, r9
    rax = v11043;

    // 0x14293b34c: sub r11, rdx
    r11 = v10289;

    // 0x14293b34f: add rdx, rax
    rdx = v11052;

    // 0x14293b352: sub r11, rax
    r11 = v11056;

    // 0x14293b355: sub r8, rax
    r8 = v11035;

    // 0x14293b358: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9822;

    // 0x14293b360: add rdx, r11
    rdx = v11090;

    // 0x14293b363: mov rax, r8
    rax = v11080;

    // 0x14293b366: sub rax, r11
    rax = v11102;

    // 0x14293b369: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10197;

    // 0x14293b371: add rax, rdx
    rax = v11094;

    // 0x14293b37b: mov rax, qword ptr [rbp - 0xb8]
    rax = v7379;

    // 0x14293b382: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8090;

    // 0x14293b389: sub rax, rcx
    rax = v11137;

    // 0x14293b390: add rax, rcx
    rax = v11139;

    // 0x14293b393: mov r8, rax
    r8 = v11153;

    // 0x14293b396: mov r11, qword ptr [rbp - 0x158]
    r11 = v7392;

    // 0x14293b39d: mov rax, r11
    rax = v11163;

    // 0x14293b3bf: mov r10, qword ptr [rbp - 0x160]
    r10 = v7405;

    // 0x14293b3ce: add rsi, rdx
    rsi = v11180;

    // 0x14293b3d1: add rsi, rcx
    rsi = v11173;

    // 0x14293b3d4: add rax, r11
    rax = v11163;

    // 0x14293b3fc: mov r8, qword ptr [rbp - 0x150]
    r8 = v7024;

    // 0x14293b406: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7418;

    // 0x14293b40d: sub rsi, rax
    rsi = t147;

    // 0x14293b41a: add rsi, rcx
    rsi = t148;

    // 0x14293b41d: mov r10, qword ptr [rbp - 0x38]
    r10 = v10265;

    // 0x14293b421: imul r10, rsi
    r10 = v11290;

    // 0x14293b425: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7314;

    // 0x14293b42c: sub rdx, rax
    rdx = t149;

    // 0x14293b42f: sub rdx, r10
    rdx = t150;

    // 0x14293b432: add rdx, rcx
    rdx = t151;

    // 0x14293b439: sub rsi, r10
    rsi = t152;

    // 0x14293b43c: sub rsi, rdx
    rsi = v11334;

    // 0x14293b443: add r10, rax
    r10 = t153;

    // 0x14293b446: add r10, rdx
    r10 = v11354;

    // 0x14293b453: add rax, r10
    rax = t154;

    // 0x14293b456: add rax, rsi
    rax = v11372;

    // 0x14293b460: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7262;

    // 0x14293b467: mov rax, qword ptr [rbp - 0x110]
    rax = v8458;

    // 0x14293b471: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10096;

    // 0x14293b47b: mov rdi, rax
    rdi = v11403;

    // 0x14293b48b: mov r10, qword ptr [rbp - 0x18]
    r10 = v10516;

    // 0x14293b48f: imul rax, r10
    rax = v11425;

    // 0x14293b4c7: add rcx, rdx
    rcx = v11492;

    // 0x14293b4e1: mov rdx, rsi
    rdx = v11524;

    // 0x14293b506: add rdx, qword ptr [rbp - 0xe8]
    rdx = t155;

    // 0x14293b50d: sub rdx, rsi
    rdx = v11566;

    // 0x14293b51a: add rdi, rdx
    rdi = t156;

    // 0x14293b522: add rsi, rax
    rsi = v11517;

    // 0x14293b532: add rax, rdi
    rax = v11606;

    // 0x14293b552: add rcx, rax
    rcx = v11536;

    // 0x14293b566: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8784;

    // 0x14293b589: add rdx, rcx
    rdx = v11680;

    // 0x14293b58c: imul rdx, r10
    rdx = v11682;

    // 0x14293b5a4: sub rcx, rsi
    rcx = v11694;

    // 0x14293b5b9: add rax, r8
    rax = v11268;

    // 0x14293b5bf: add rax, rsi
    rax = v11746;

    // 0x14293b5c2: add rax, rdi
    rax = v11754;

    // 0x14293b5d6: mov r12, r14
    r12 = v10608;

    // 0x14293b5e0: pop rbp
    rbp = v6995;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11614;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11647;

    // 0x14038d65a: mov rsp, r12
    rsp = v11788;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;

    // 0x14038d691: mov r12, rsp
    r12 = v12608;

    // 0x1419d37e4: mov rbp, rsp
    rbp = v12700;

    // 0x1419d3802: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v12661;

    // 0x1419d3886: mov rsi, r13
    rsi = v12735;

    // 0x1419d3889: xor rsi, r8
    rsi = v12865;

    // 0x1419d3890: mov rcx, rsi
    rcx = v12876;

    // 0x1419d3897: mov rdi, rsi
    rdi = v12876;

    // 0x1419d38ae: mov r10, r13
    r10 = v12735;

    // 0x1419d38b1: xor r10, r9
    r10 = v12912;

    // 0x1419d38b8: mov rcx, r10
    rcx = v12923;

    // 0x1419d38bf: mov rax, r10
    rax = v12923;

    // 0x1419d38d7: mov rsi, rax
    rsi = v12963;

    // 0x1419d38fe: mov r8, r13
    r8 = v12735;

    // 0x1419d3901: xor r8, rdi
    r8 = v13016;

    // 0x1419d3908: mov rcx, r8
    rcx = v13027;

    // 0x1419d390f: mov r9, r8
    r9 = v13027;

    // 0x1419d3951: mov r8, r13
    r8 = v12735;

    // 0x1419d3954: xor r8, rdi
    r8 = v13125;

    // 0x1419d395b: mov rcx, r8
    rcx = v13136;

    // 0x1419d3962: mov r9, r8
    r9 = v13136;

    // 0x1419d39a9: mov r9, rax
    r9 = v13233;

    // 0x1419d39ac: xor r9, r8
    r9 = v13235;

    // 0x1419d39b3: mov rcx, r9
    rcx = v13246;

    // 0x1419d39ba: mov rdi, r9
    rdi = v13246;

    // 0x1419d39ce: mov r11, rax
    r11 = v13233;

    // 0x1419d39d1: xor r11, r10
    r11 = v13275;

    // 0x1419d39d8: mov rcx, r11
    rcx = v13286;

    // 0x1419d39df: mov r14, r11
    r14 = v13286;

    // 0x1419d3a15: mov r9, rax
    r9 = v13233;

    // 0x1419d3a18: xor r9, rdi
    r9 = v13353;

    // 0x1419d3a1f: mov rcx, r9
    rcx = v13375;

    // 0x1419d3a26: mov r10, r9
    r10 = v13375;

    // 0x1419d3a68: xor rax, r9
    rax = v13462;

    // 0x1419d3a6f: mov rcx, rax
    rcx = v13471;

    // 0x1419d3a76: mov r11, rax
    r11 = v13471;

    // 0x1419d3aab: mov rax, r9
    rax = v13541;

    // 0x1419d3abf: mov r9, r13
    r9 = v12735;

    // 0x1419d3ac2: xor r9, r8
    r9 = v13561;

    // 0x1419d3ac9: mov rcx, r9
    rcx = v13572;

    // 0x1419d3ad0: mov r11, r9
    r11 = v13572;

    // 0x1419d3ae4: mov r14, r13
    r14 = v12735;

    // 0x1419d3ae7: xor r14, r10
    r14 = v13601;

    // 0x1419d3aee: mov rcx, r14
    rcx = v13612;

    // 0x1419d3af9: mov r12, r14
    r12 = v13612;

    // 0x1419d3b2b: mov r10, r13
    r10 = v12735;

    // 0x1419d3b2e: xor r10, r8
    r10 = v13690;

    // 0x1419d3b35: mov rcx, r10
    rcx = v13701;

    // 0x1419d3b3c: mov r14, r10
    r14 = v13701;

    // 0x1419d3b60: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12756;

    // 0x1419d3b7b: mov r14, r13
    r14 = v12735;

    // 0x1419d3b7e: xor r14, r10
    r14 = v13777;

    // 0x1419d3b85: mov rcx, r14
    rcx = v13788;

    // 0x1419d3b8c: mov r12, r14
    r12 = v13788;

    // 0x1419d3bd0: mov rdi, rcx
    rdi = v13876;

    // 0x1419d3bd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v12852;

    // 0x1419d3bd7: or rdi, r9
    rdi = v13891;

    // 0x1419d3bec: or rcx, qword ptr [rbp - 0x18]
    rcx = v13220;

    // 0x1419d3bf4: or rcx, qword ptr [rbp - 0x20]
    rcx = v13931;

    // 0x1419d3bf8: or rcx, r10
    rcx = v13938;

    // 0x1419d3bfb: or rdi, rax
    rdi = v13893;

    // 0x1419d3c0b: imul rcx, rdi
    rcx = v13966;

    // 0x1419d3c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12617;

    // 0x1419d3c2f: mov rdi, qword ptr [rcx]
    rdi = v12640;

    // 0x1419d3c39: mov rax, qword ptr [rcx + 8]
    rax = v10363;

    // 0x1419d3c44: mov rax, qword ptr [rcx + 0x30]
    rax = v10474;

    // 0x1419d3c4f: mov rax, qword ptr [rcx + 0x50]
    rax = v10589;

    // 0x1419d3c73: mov rdi, qword ptr [rcx + 0x100]
    rdi = v6160;

    // 0x1419d3c7e: mov rax, qword ptr [rcx + 0x170]
    rax = v11380;

    // 0x1419d3ca8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12722;

    // 0x1419d3cac: mov rdx, rdi
    rdx = v14136;

    // 0x1419d3cfb: mov r10, rdi
    r10 = v14136;

    // 0x1419d3d2b: imul rdi, rdx
    rdi = v14248;

    // 0x1419d3d59: add rcx, r8
    rcx = v14333;

    // 0x1419d3d66: mov r9, rbx
    r9 = v12737;

    // 0x1419d3d9d: add rdi, r8
    rdi = v14405;

    // 0x1419d3db8: mov r8, r13
    r8 = v12735;

    // 0x1419d3dbb: xor r8, rdi
    r8 = v14434;

    // 0x1419d3dc2: mov rcx, r8
    rcx = v14445;

    // 0x1419d3dc9: mov rdx, r8
    rdx = v14445;

    // 0x1419d3de0: mov r14, r13
    r14 = v12735;

    // 0x1419d3de3: xor r14, rbx
    r14 = v14481;

    // 0x1419d3dea: mov rcx, r14
    rcx = v14492;

    // 0x1419d3df1: mov r8, r14
    r8 = v14492;

    // 0x1419d3e13: mov r14, r13
    r14 = v12735;

    // 0x1419d3e16: xor r14, rbx
    r14 = v14543;

    // 0x1419d3e1d: mov rcx, r14
    rcx = v14554;

    // 0x1419d3e24: mov r12, r14
    r12 = v14554;

    // 0x1419d3e5c: mov r14, r13
    r14 = v12735;

    // 0x1419d3e5f: xor r14, rbx
    r14 = v14620;

    // 0x1419d3e66: mov rcx, r14
    rcx = v14631;

    // 0x1419d3e6d: mov r12, r14
    r12 = v14631;

    // 0x1419d3ea0: mov r14, r13
    r14 = v12735;

    // 0x1419d3ea3: xor r14, r8
    r14 = v14703;

    // 0x1419d3eaa: mov rcx, r14
    rcx = v14714;

    // 0x1419d3eb1: mov r12, r14
    r12 = v14714;

    // 0x1419d3ef0: sub rdi, rdx
    rdi = v14811;

    // 0x1419d3efe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13094;

    // 0x1419d3f11: mov r10, qword ptr [rbp - 0x40]
    r10 = v13207;

    // 0x1419d3f26: mov r8, r13
    r8 = v12735;

    // 0x1419d3f29: xor r8, rax
    r8 = v14873;

    // 0x1419d3f30: mov rcx, r8
    rcx = v14884;

    // 0x1419d3f37: mov rsi, r8
    rsi = v14884;

    // 0x1419d3f53: add rdi, rdx
    rdi = v14787;

    // 0x1419d3f56: mov rax, rsi
    rax = v14924;

    // 0x1419d3f59: sub rax, rdi
    rax = v14950;

    // 0x1419d3f6d: add rsi, rdi
    rsi = v14942;

    // 0x1419d3f91: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13233;

    // 0x1419d3f95: xor rcx, rdx
    rcx = v15004;

    // 0x1419d3fa6: xor rdx, rdi
    rdx = v15032;

    // 0x1419d3fad: mov rcx, rdx
    rcx = v15041;

    // 0x1419d3fb4: mov rax, rdx
    rax = v15041;

    // 0x1419d3fd6: sub rdx, rsi
    rdx = v15088;

    // 0x1419d3fd9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v13876;

    // 0x1419d3fe4: mov rdi, rax
    rdi = v15081;

    // 0x1419d3fe7: sub rdi, rsi
    rdi = v15104;

    // 0x1419d3fea: sub rdi, rdx
    rdi = v15106;

    // 0x1419d3ff7: mov r12, r13
    r12 = v12735;

    // 0x1419d3ffa: mov r14, r13
    r14 = v12735;

    // 0x1419d3ffd: xor r14, r8
    r14 = v15122;

    // 0x1419d4004: mov rcx, r14
    rcx = v15135;

    // 0x1419d400b: mov r15, r14
    r15 = v15135;

    // 0x1419d402c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v13541;

    // 0x1419d403b: add rdi, rsi
    rdi = v14974;

    // 0x1419d403e: sub r15, rsi
    r15 = v15185;

    // 0x1419d4041: sub r15, rdx
    r15 = v15208;

    // 0x1419d4044: sub r15, rcx
    r15 = v15216;

    // 0x1419d4051: sub rcx, rdi
    rcx = v15232;

    // 0x1419d4054: mov r11, qword ptr [rbp - 0xc8]
    r11 = v13911;

    // 0x1419d405f: sub r15, rcx
    r15 = v15224;

    // 0x1419d406f: add rdi, qword ptr [rbp - 0x88]
    rdi = v13999;

    // 0x1419d4076: add rdi, rcx
    rdi = v15266;

    // 0x1419d4086: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13858;

    // 0x1419d408e: add r13, rdx
    r13 = v15284;

    // 0x1419d4095: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13003;

    // 0x1419d409d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v13893;

    // 0x1419d40a8: or r14, rcx
    r14 = v15328;

    // 0x1419d40b8: sub rcx, r12
    rcx = v15344;

    // 0x1419d40d6: mov rdx, qword ptr [rbp - 8]
    rdx = v14924;

    // 0x1419d40e8: sub rax, rdi
    rax = v15407;

    // 0x1419d40f8: or r14, r8
    r14 = v15335;

    // 0x1419d410d: sub rdi, r15
    rdi = v15446;

    // 0x1419d4120: or r8, r10
    r8 = v15098;

    // 0x1419d4123: mov rax, qword ptr [rbp - 0x80]
    rax = v14077;

    // 0x1419d4127: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v14012;

    // 0x1419d412e: sub rax, rsi
    rax = t165;

    // 0x1419d4131: mov r10, qword ptr [rbp - 0x30]
    r10 = v14793;

    // 0x1419d4143: imul rdx, rsi
    rdx = t166;

    // 0x1419d4147: sub rdx, rax
    rdx = v15515;

    // 0x1419d414a: mov r12, qword ptr [rbp - 0x40]
    r12 = v14855;

    // 0x1419d4152: mov rcx, qword ptr [rbp - 0x108]
    rcx = v12788;

    // 0x1419d4159: sub rcx, rsi
    rcx = t167;

    // 0x1419d415c: sub rcx, rax
    rcx = v15535;

    // 0x1419d415f: add rax, rdx
    rax = v15529;

    // 0x1419d4162: sub rcx, rdx
    rcx = v15543;

    // 0x1419d4165: lea rdx, [rax + rsi]
    rdx = v15497;

    // 0x1419d416c: mov rsi, rax
    rsi = v15569;

    // 0x1419d4173: add rdx, rsi
    rdx = v15567;

    // 0x1419d4176: sub rcx, rsi
    rcx = v15559;

    // 0x1419d4179: sub rax, rsi
    rax = v15569;

    // 0x1419d4180: add rdx, rcx
    rdx = v15583;

    // 0x1419d4183: sub rax, rcx
    rax = v15599;

    // 0x1419d418a: add rax, rdx
    rax = v15611;

    // 0x1419d418d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12617;

    // 0x1419d4198: mov r13, rcx
    r13 = v15639;

    // 0x1419d41a9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v14025;

    // 0x1419d41b0: imul rdx, r9
    rdx = t168;

    // 0x1419d41b4: mov rcx, r14
    rcx = v15433;

    // 0x1419d41b7: imul rcx, r9
    rcx = v15669;

    // 0x1419d41c5: mov r14, rcx
    r14 = v15677;

    // 0x1419d41c8: imul r14, rsi
    r14 = t169;

    // 0x1419d41cc: add r14, rdx
    r14 = t170;

    // 0x1419d41cf: imul rcx, rax
    rcx = t171;

    // 0x1419d41d7: imul rax, r9
    rax = t172;

    // 0x1419d41db: imul r9, rsi
    r9 = t173;

    // 0x1419d41df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14051;

    // 0x1419d41e3: add rax, rsi
    rax = v15703;

    // 0x1419d41e6: add rax, rcx
    rax = t174;

    // 0x1419d41e9: add r9, rcx
    r9 = t175;

    // 0x1419d41f0: mov rcx, r11
    rcx = v15242;

    // 0x1419d41f3: add r14, rax
    r14 = v15689;

    // 0x1419d41f6: sub r9, rax
    r9 = v15729;

    // 0x1419d41fd: add r9, r14
    r9 = v15743;

    // 0x1419d4204: mov r11, qword ptr [rbp - 0x60]
    r11 = v15124;

    // 0x1419d420b: mov r9, rsi
    r9 = v15711;

    // 0x1419d420e: sub rdx, rsi
    rdx = v15784;

    // 0x1419d4211: mov rsi, r10
    rsi = v15507;

    // 0x1419d4226: sub rax, rdx
    rax = v15804;

    // 0x1419d422d: add rax, rdx
    rax = v15798;

    // 0x1419d4230: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14355;

    // 0x1419d4241: or r10, qword ptr [rbp - 0x70]
    r10 = v12852;

    // 0x1419d424f: mov rdx, rsi
    rdx = v15796;

    // 0x1419d4256: mov r14, rsi
    r14 = v15796;

    // 0x1419d4267: mov rsi, rdx
    rsi = v15860;

    // 0x1419d426a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14185;

    // 0x1419d426e: sub rdx, r11
    rdx = v15866;

    // 0x1419d4271: sub rdx, r15
    rdx = v15868;

    // 0x1419d4274: sub rdx, rdi
    rdx = v15876;

    // 0x1419d427f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14090;

    // 0x1419d4283: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15014;

    // 0x1419d4287: sub rdx, rbx
    rdx = t176;

    // 0x1419d428e: mov r15, r12
    r15 = v15527;

    // 0x1419d4291: or r10, r12
    r10 = v15841;

    // 0x1419d4294: or r10, r8
    r10 = v15932;

    // 0x1419d4297: imul r10, rdx
    r10 = v15911;

    // 0x1419d429b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v14038;

    // 0x1419d42a2: sub r12, rbx
    r12 = t177;

    // 0x1419d42a5: sub r12, r10
    r12 = t178;

    // 0x1419d42b6: add r11, rsi
    r11 = v15972;

    // 0x1419d42bd: sub rsi, r11
    rsi = v15864;

    // 0x1419d42ca: add r13, rsi
    r13 = v15994;

    // 0x1419d42d1: sub rsi, r13
    rsi = v15986;

    // 0x1419d42de: add rdx, rsi
    rdx = v16016;

    // 0x1419d42e5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13858;

    // 0x1419d42e9: or rcx, rbx
    rcx = v16030;

    // 0x1419d42ec: or rcx, r8
    rcx = v15488;

    // 0x1419d42ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v14051;

    // 0x1419d42f3: add r8, rax
    r8 = v15820;

    // 0x1419d42fd: add rax, r8
    rax = v16048;

    // 0x1419d4300: mov r8, qword ptr [rbp - 0x48]
    r8 = v12617;

    // 0x1419d430b: add rdi, qword ptr [rbp - 0x18]
    rdi = v15440;

    // 0x1419d430f: add rdi, qword ptr [rbp - 0x50]
    rdi = v15892;

    // 0x1419d4313: mov rax, qword ptr [rbp - 0x60]
    rax = v15124;

    // 0x1419d4317: add rax, rdi
    rax = v16097;

    // 0x1419d4321: add rdi, rax
    rdi = v16107;

    // 0x1419d432b: or r14, r15
    r14 = v15930;

    // 0x1419d432e: or r14, rcx
    r14 = v16039;

    // 0x1419d4331: mov rax, qword ptr [rbp - 0x80]
    rax = v14077;

    // 0x1419d4335: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v14103;

    // 0x1419d433c: sub rax, rcx
    rax = v16160;

    // 0x1419d4343: add r14, rcx
    r14 = v16162;

    // 0x1419d434d: mov rax, qword ptr [rbp - 0x100]
    rax = v13984;

    // 0x1419d435b: mov rax, qword ptr [rbp - 0x10]
    rax = v15014;

    // 0x1419d435f: add rax, r10
    rax = t179;

    // 0x1419d4362: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15911;

    // 0x1419d4369: add rax, r12
    rax = v16210;

    // 0x1419d436c: sub rcx, r12
    rcx = v16220;

    // 0x1419d4373: add rcx, rax
    rcx = v16228;

    // 0x1419d437d: mov rax, qword ptr [rbp - 8]
    rax = v14924;

    // 0x1419d4388: add rax, qword ptr [rbp - 0x28]
    rax = v16269;

    // 0x1419d438c: mov rcx, rax
    rcx = v16277;

    // 0x1419d439c: add rax, qword ptr [rbp - 0x20]
    rax = v16289;

    // 0x1419d43a7: mov r12, r8
    r12 = v16076;

    // 0x1419d43aa: sub rsi, rdx
    rsi = v16008;

    // 0x1419d43b7: add rax, rsi
    rax = v16326;

    // 0x1419d43be: add r9, qword ptr [rbp - 0xe8]
    r9 = v14064;

    // 0x1419d43c5: add r9, r11
    r9 = v16340;

    // 0x1419d43c8: add r9, r13
    r9 = v16348;

    // 0x1419d43cb: add r9, rdx
    r9 = v16356;

    // 0x1419d43ce: add r9, rax
    r9 = v16364;

    // 0x1419d43e9: pop rbp
    rbp = v11798;

    // 0x140437f55: mov rsp, r12
    rsp = v16316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15631;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15763;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10589;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16068;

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
    rax = v16127;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16176;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16195;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16248;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437f65: ret
    rsp = 0x7fff001ff190;

    // 0x14048852d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x140488532;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14048853c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142325405: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142325416: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b513fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b514c2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x141b514db: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x141b51523: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b51529: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3128;

    // 0x141b51537: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3145;

    // 0x141b5153f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3163;

    // 0x141b51546: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141b5155d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7cd3af4aa854f9e;

    // 0x141b51560: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3191;

    // 0x141b51587: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed032cfe87da969a;

    // 0x141b5158d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x141b515ff: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2814;

    // 0x141b51632: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3386;

    // 0x141b5168c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xda74f68d30a4e9d2;

    // 0x141b51702: cmp rax, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x141b51716: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t265;
    *(uint8_t*)0x7fff001fedb6 = t266;
    *(uint8_t*)0x7fff001fedb5 = t267;
    *(uint8_t*)0x7fff001fedb4 = t268;
    *(uint8_t*)0x7fff001fedb3 = t269;
    *(uint8_t*)0x7fff001fedb2 = t270;
    *(uint8_t*)0x7fff001fedb1 = t271;
    *(uint64_t*)0x7fff001fedb0 = v3583;

    // 0x141b51746: cmp r10, rax
    *(bytes<0>*)<sym> = t272;

    // 0x141b51787: cmp r10, rax
    *(bytes<0>*)<sym> = t273;

    // 0x141b51790: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3871;

    // 0x141b517bd: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3945;

    // 0x141b51803: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4023;

    // 0x141b51817: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4046;

    // 0x141b51830: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4079;

    // 0x141b5183b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t274;
    *(uint8_t*)0x7fff001fee1e = t275;
    *(uint8_t*)0x7fff001fee1d = t276;
    *(uint8_t*)0x7fff001fee1c = t277;
    *(uint8_t*)0x7fff001fee1b = t278;
    *(uint8_t*)0x7fff001fee1a = t279;
    *(uint8_t*)0x7fff001fee19 = t280;
    *(uint64_t*)0x7fff001fee18 = v4094;

    // 0x141b51843: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t281;
    *(uint8_t*)0x7fff001fed7e = t282;
    *(uint8_t*)0x7fff001fed7d = t283;
    *(uint8_t*)0x7fff001fed7c = t284;
    *(uint8_t*)0x7fff001fed7b = t285;
    *(uint8_t*)0x7fff001fed7a = t286;
    *(uint8_t*)0x7fff001fed79 = t287;
    *(uint64_t*)0x7fff001fed78 = v4107;

    // 0x141b5184e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t288;
    *(uint8_t*)0x7fff001fede6 = t289;
    *(uint8_t*)0x7fff001fede5 = t290;
    *(uint8_t*)0x7fff001fede4 = t291;
    *(uint8_t*)0x7fff001fede3 = t292;
    *(uint8_t*)0x7fff001fede2 = t293;
    *(uint8_t*)0x7fff001fede1 = t294;
    *(uint64_t*)0x7fff001fede0 = v4120;

    // 0x141b51859: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t295;
    *(uint8_t*)0x7fff001feda6 = t296;
    *(uint8_t*)0x7fff001feda5 = t297;
    *(uint8_t*)0x7fff001feda4 = t298;
    *(uint8_t*)0x7fff001feda3 = t299;
    *(uint8_t*)0x7fff001feda2 = t300;
    *(uint8_t*)0x7fff001feda1 = t301;
    *(uint64_t*)0x7fff001feda0 = v4133;

    // 0x141b5186e: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v4148;

    // 0x141b5187c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t302;
    *(uint8_t*)0x7fff001fed4e = t303;
    *(uint8_t*)0x7fff001fed4d = t304;
    *(uint8_t*)0x7fff001fed4c = t305;
    *(uint8_t*)0x7fff001fed4b = t306;
    *(uint8_t*)0x7fff001fed4a = t307;
    *(uint8_t*)0x7fff001fed49 = t308;
    *(uint64_t*)0x7fff001fed48 = v4161;

    // 0x141b5188a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t309;
    *(uint8_t*)0x7fff001fed8e = t310;
    *(uint8_t*)0x7fff001fed8d = t311;
    *(uint8_t*)0x7fff001fed8c = t312;
    *(uint8_t*)0x7fff001fed8b = t313;
    *(uint8_t*)0x7fff001fed8a = t314;
    *(uint8_t*)0x7fff001fed89 = t315;
    *(uint64_t*)0x7fff001fed88 = v4174;

    // 0x141b51898: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4187;

    // 0x141b518a6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t316;
    *(uint8_t*)0x7fff001fee0e = t317;
    *(uint8_t*)0x7fff001fee0d = t318;
    *(uint8_t*)0x7fff001fee0c = t319;
    *(uint8_t*)0x7fff001fee0b = t320;
    *(uint8_t*)0x7fff001fee0a = t321;
    *(uint8_t*)0x7fff001fee09 = t322;
    *(uint64_t*)0x7fff001fee08 = v4200;

    // 0x141b518de: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4265;

    // 0x141b518f5: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4284;

    // 0x141b51912: cmp rcx, rax
    *(bytes<0>*)<sym> = v4311;

    // 0x141b5192c: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v4215;

    // 0x141b51940: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4395;

    // 0x141b51947: cmp rdx, rax
    *(bytes<0>*)<sym> = v4386;

    // 0x141b5196b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4146;

    // 0x141b51990: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4526;

    // 0x141b519c9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xed032cfe87da9699;

    // 0x141b51a7b: mov qword ptr [rcx + r12], r10
    *(uint64_t*)0x7fff001fed98 = v4733;

    // 0x141b51aaf: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v4847;

    // 0x141b51ac1: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4876;

    // 0x141b51afc: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4914;

    // 0x141b51b5e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t323;
    *(uint8_t*)0x7fff001fedde = t324;
    *(uint8_t*)0x7fff001feddd = t325;
    *(uint8_t*)0x7fff001feddc = t326;
    *(uint8_t*)0x7fff001feddb = t327;
    *(uint8_t*)0x7fff001fedda = t328;
    *(uint8_t*)0x7fff001fedd9 = t329;
    *(uint64_t*)0x7fff001fedd8 = v5062;

    // 0x141b51bc7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee26 = 0xae;
    *(uint8_t*)0x7fff001fee25 = 0xe2;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x26;
    *(uint8_t*)0x7fff001fee22 = 0xfb;
    *(uint8_t*)0x7fff001fee21 = 0x3e;
    *(uint64_t*)0x7fff001fee20 = v5191;

    // 0x141b51c06: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v5262;

    // 0x141b51c23: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5139;

    // 0x141b51c3b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t330;
    *(uint8_t*)0x7fff001fee1e = t331;
    *(uint8_t*)0x7fff001fee1d = t332;
    *(uint8_t*)0x7fff001fee1c = t333;
    *(uint8_t*)0x7fff001fee1b = t334;
    *(uint8_t*)0x7fff001fee1a = t335;
    *(uint8_t*)0x7fff001fee19 = t336;
    *(uint64_t*)0x7fff001fee18 = v5364;

    // 0x141b51c81: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5358;

    // 0x141b51cc6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5525;

    // 0x141b51ddd: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v5852;

    // 0x141b51de4: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
    *(uint64_t*)0x7fff001fee48 = v5865;

    // 0x141b51de8: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
    *(uint64_t*)0x7fff001fee70 = v5467;

    // 0x141b51dec: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
    *(uint64_t*)0x7fff001fee90 = v5547;

    // 0x141b51e45: mov qword ptr [r8 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5970;

    // 0x141b51e65: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v6029;

    // 0x141b51e89: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5280;

    // 0x141b51eb3: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
    *(uint64_t*)0x7fff001fef40 = v6160;

    // 0x141b51ec9: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
    *(uint64_t*)0x7fff001fef98 = v6193;

    // 0x141b51ef6: mov qword ptr [r8 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6235;

    // 0x141b51efd: mov qword ptr [r8 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6222;

    // 0x141b51f2e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6305;

    // 0x141b51f74: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t372;
    *(uint8_t*)0x7fff001fee0e = t373;
    *(uint8_t*)0x7fff001fee0d = t374;
    *(uint8_t*)0x7fff001fee0c = t375;
    *(uint8_t*)0x7fff001fee0b = t376;
    *(uint8_t*)0x7fff001fee0a = t377;
    *(uint8_t*)0x7fff001fee09 = t378;
    *(uint64_t*)0x7fff001fee08 = v6388;

    // 0x141b51fc6: cmp qword ptr [rbp - 0x20], rdi
    *(bytes<0>*)<sym> = v6305;

    // 0x141b51fef: cmp r14, rdi
    *(bytes<0>*)<sym> = v6420;

    // 0x141b5200a: cmp r11, r10
    *(bytes<0>*)<sym> = v6436;

    // 0x141b5201d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b52065: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v6745;

    // 0x141b520dd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6874;

    // 0x14293a5c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v6995;

    // 0x14293a600: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8021;

    // 0x14293a606: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14293a615: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8022;

    // 0x14293a653: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd82f7ed26c86f03a;

    // 0x14293a6a2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7196;

    // 0x14293a6c1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdf;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x26;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x3e;
    *(uint64_t*)0x7fff001fed70 = v7262;

    // 0x14293a6cd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t393;
    *(uint8_t*)0x7fff001fedfe = t394;
    *(uint8_t*)0x7fff001fedfd = t395;
    *(uint8_t*)0x7fff001fedfc = t396;
    *(uint8_t*)0x7fff001fedfb = t397;
    *(uint8_t*)0x7fff001fedfa = t398;
    *(uint8_t*)0x7fff001fedf9 = t399;
    *(uint64_t*)0x7fff001fedf8 = v7275;

    // 0x14293a6d6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v7288;

    // 0x14293a6df: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t407;
    *(uint8_t*)0x7fff001fed46 = t408;
    *(uint8_t*)0x7fff001fed45 = t409;
    *(uint8_t*)0x7fff001fed44 = t410;
    *(uint8_t*)0x7fff001fed43 = t411;
    *(uint8_t*)0x7fff001fed42 = t412;
    *(uint8_t*)0x7fff001fed41 = t413;
    *(uint64_t*)0x7fff001fed40 = v7301;

    // 0x14293a6ee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v7314;

    // 0x14293a6fd: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7327;

    // 0x14293a70c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7340;

    // 0x14293a71b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v7353;

    // 0x14293a727: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t428;
    *(uint8_t*)0x7fff001fed86 = t429;
    *(uint8_t*)0x7fff001fed85 = t430;
    *(uint8_t*)0x7fff001fed84 = t431;
    *(uint8_t*)0x7fff001fed83 = t432;
    *(uint8_t*)0x7fff001fed82 = t433;
    *(uint8_t*)0x7fff001fed81 = t434;
    *(uint64_t*)0x7fff001fed80 = v7366;

    // 0x14293a736: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v7379;

    // 0x14293a745: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7392;

    // 0x14293a754: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7405;

    // 0x14293a763: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v7418;

    // 0x14293a774: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001ff148 = v7254;

    // 0x14293a7bf: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v7024;

    // 0x14293a7cd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7138;

    // 0x14293a803: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xfb;
    *(uint8_t*)0x7fff001fed16 = 0xc3;
    *(uint8_t*)0x7fff001fed15 = 0xf3;
    *(uint8_t*)0x7fff001fed14 = 0xbf;
    *(uint8_t*)0x7fff001fed13 = 0x5d;
    *(uint8_t*)0x7fff001fed12 = 0x85;
    *(uint8_t*)0x7fff001fed11 = 0x8d;
    *(uint64_t*)0x7fff001fed10 = v7591;

    // 0x14293a80d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x30;
    *(uint8_t*)0x7fff001fed1e = 0xd5;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0xb5;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0xb2;
    *(uint64_t*)0x7fff001fed18 = v7610;

    // 0x14293a828: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0xa2;
    *(uint8_t*)0x7fff001fed0a = 0x9a;
    *(uint8_t*)0x7fff001fed09 = 0x62;
    *(uint64_t*)0x7fff001fed08 = v7643;

    // 0x14293a82f: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14293a877: mov dword ptr [rdi + rcx], edx
    *(uint32_t*)0x7fff001fecc0 = 0x84e07db5;

    // 0x14293a8ab: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa24405c5dfdd118a;

    // 0x14293a8df: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7808;

    // 0x14293a934: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xf4;
    *(uint8_t*)0x7fff001fecc6 = 0x44;
    *(uint8_t*)0x7fff001fecc5 = 0x4;
    *(uint8_t*)0x7fff001fecc4 = 0xbd;
    *(uint8_t*)0x7fff001fecc3 = 0xd5;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0x39;
    *(uint64_t*)0x7fff001fecc0 = v7942;

    // 0x14293a958: mov ecx, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x14293a978: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8026;

    // 0x14293a9b7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8090;

    // 0x14293aa1d: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v7022;

    // 0x14293aa43: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t450;
    *(uint8_t*)0x7fff001fed3e = t451;
    *(uint8_t*)0x7fff001fed3d = t452;
    *(uint8_t*)0x7fff001fed3c = t453;
    *(uint8_t*)0x7fff001fed3b = t454;
    *(uint8_t*)0x7fff001fed3a = t455;
    *(uint8_t*)0x7fff001fed39 = t456;
    *(uint64_t*)0x7fff001fed38 = v8224;

    // 0x14293aa71: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8282;

    // 0x14293ab03: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xa8;
    *(uint8_t*)0x7fff001fed26 = 0x39;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0x91;
    *(uint8_t*)0x7fff001fed21 = 0x99;
    *(uint64_t*)0x7fff001fed20 = v8458;

    // 0x14293ab24: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2acb34896b4fd056;

    // 0x14293ab68: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9aa1ff458ed51043;

    // 0x14293ab6f: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14293abb4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe00f20f201914ce1;

    // 0x14293abbe: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14293ac22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8784;

    // 0x14293ac42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8825;

    // 0x14293ac5a: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14293ac9a: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14293acb1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8733;

    // 0x14293ace9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f7a8c5557d51d6a;

    // 0x14293acf3: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14293ad22: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9085;

    // 0x14293ad30: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xf8;
    *(uint8_t*)0x7fff001fed2e = 0xeb;
    *(uint8_t*)0x7fff001fed2d = 0xc4;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0x6a;
    *(uint8_t*)0x7fff001fed2a = 0x93;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v9114;

    // 0x14293adb6: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0xfc;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0xaa;
    *(uint8_t*)0x7fff001fedcb = 0xe8;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v7026;

    // 0x14293adc0: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x58;

    // 0x14293ade0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9323;

    // 0x14293adf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x14293adfe: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t458;
    *(uint8_t*)0x7fff001fee2e = t458;

    // 0x14293ae3c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t459;

    // 0x14293ae42: mov r14d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14293ae45: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t460;

    // 0x14293ae89: cmp rdi, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14293ae8f: mov r8d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x14293ae92: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t463;
    *(uint32_t*)0x7fff001fedec = t462;

    // 0x14293aec4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t464;
    *(uint8_t*)0x7fff001fed4e = t465;
    *(uint8_t*)0x7fff001fed4d = t466;
    *(uint8_t*)0x7fff001fed4c = t467;
    *(uint8_t*)0x7fff001fed4b = t468;
    *(uint8_t*)0x7fff001fed4a = t469;
    *(uint8_t*)0x7fff001fed49 = t470;
    *(uint64_t*)0x7fff001fed48 = v9604;

    // 0x14293aed4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9340;

    // 0x14293af46: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9767;

    // 0x14293af74: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9822;

    // 0x14293af89: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd520bd14bc5ba66c;

    // 0x14293af90: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14293afcd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6753;

    // 0x14293afd7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15f09ba0f28553de;

    // 0x14293afe1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9948;

    // 0x14293b02a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9f122dd48ecb1413;

    // 0x14293b065: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10096;

    // 0x14293b0b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x3d;
    *(uint8_t*)0x7fff001fee0e = 0x77;
    *(uint8_t*)0x7fff001fee0d = 0xb5;
    *(uint8_t*)0x7fff001fee0c = 0x97;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0x1c;
    *(uint64_t*)0x7fff001fee08 = v10208;

    // 0x14293b0e3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10265;

    // 0x14293b11a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10197;

    // 0x14293b12c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x77;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v10216;

    // 0x14293b12f: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
    *(uint64_t*)0x7fff001fee48 = v10363;

    // 0x14293b161: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10426;

    // 0x14293b17c: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t478;
    *(uint8_t*)0x7fff001fee76 = t479;
    *(uint8_t*)0x7fff001fee75 = t480;
    *(uint8_t*)0x7fff001fee74 = t481;
    *(uint8_t*)0x7fff001fee73 = t482;
    *(uint8_t*)0x7fff001fee72 = t483;
    *(uint8_t*)0x7fff001fee71 = t484;
    *(uint64_t*)0x7fff001fee70 = v10474;

    // 0x14293b1bb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10516;

    // 0x14293b1c8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10558;

    // 0x14293b1d9: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t485;
    *(uint8_t*)0x7fff001fee96 = t486;
    *(uint8_t*)0x7fff001fee95 = t487;
    *(uint8_t*)0x7fff001fee94 = t488;
    *(uint8_t*)0x7fff001fee93 = t489;
    *(uint8_t*)0x7fff001fee92 = t490;
    *(uint8_t*)0x7fff001fee91 = t491;
    *(uint64_t*)0x7fff001fee90 = v10589;

    // 0x14293b239: mov qword ptr [r9 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v10702;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t462;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t460;

    // 0x14293b2f2: mov qword ptr [r14 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v10946;

    // 0x14293b2f9: mov qword ptr [r14 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v10954;

    // 0x14293b329: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v11016;

    // 0x14293b374: mov qword ptr [r14 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11118;

    // 0x14293b3da: mov qword ptr [r14 + 0x158], r8
    *(uint64_t*)0x7fff001fef98 = v11161;

    // 0x14293b3e1: mov qword ptr [r14 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v11210;

    // 0x14293b3e8: mov qword ptr [r14 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v11218;

    // 0x14293b459: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t492;
    *(uint8_t*)0x7fff001fefb6 = t493;
    *(uint8_t*)0x7fff001fefb5 = t494;
    *(uint8_t*)0x7fff001fefb4 = t495;
    *(uint8_t*)0x7fff001fefb3 = t496;
    *(uint8_t*)0x7fff001fefb2 = t497;
    *(uint8_t*)0x7fff001fefb1 = t498;
    *(uint64_t*)0x7fff001fefb0 = v11380;

    // 0x14293b4ca: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11496;

    // 0x14293b535: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11614;

    // 0x14293b555: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11647;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11802;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t499;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2644;
    *(uint8_t*)0x7fff001ff146 = v2645;
    *(uint8_t*)0x7fff001ff145 = v2646;
    *(uint8_t*)0x7fff001ff144 = v2647;
    *(uint8_t*)0x7fff001ff143 = v2648;
    *(uint8_t*)0x7fff001ff142 = v2649;
    *(uint8_t*)0x7fff001ff141 = v2650;
    *(uint8_t*)0x7fff001ff140 = v2651;
    *(uint8_t*)0x7fff001ff13f = v11389;
    *(uint8_t*)0x7fff001ff13e = v11390;
    *(uint8_t*)0x7fff001ff13d = v11391;
    *(uint8_t*)0x7fff001ff13c = v11392;
    *(uint8_t*)0x7fff001ff13b = v11393;
    *(uint8_t*)0x7fff001ff13a = v11394;
    *(uint8_t*)0x7fff001ff139 = v11395;
    *(uint128_t*)0x7fff001ff138 = v11888;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t500;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2535;
    *(uint8_t*)0x7fff001ff0f6 = v2536;
    *(uint8_t*)0x7fff001ff0f5 = v2537;
    *(uint8_t*)0x7fff001ff0f4 = v2538;
    *(uint8_t*)0x7fff001ff0f3 = v2539;
    *(uint8_t*)0x7fff001ff0f2 = v2540;
    *(uint8_t*)0x7fff001ff0f1 = v2541;
    *(uint8_t*)0x7fff001ff0f0 = v2542;
    *(uint8_t*)0x7fff001ff0ef = v2524;
    *(uint8_t*)0x7fff001ff0ee = v2525;
    *(uint8_t*)0x7fff001ff0ed = v2526;
    *(uint8_t*)0x7fff001ff0ec = v2527;
    *(uint8_t*)0x7fff001ff0eb = v2528;
    *(uint8_t*)0x7fff001ff0ea = v2529;
    *(uint8_t*)0x7fff001ff0e9 = v2530;
    *(uint128_t*)0x7fff001ff0e8 = v12039;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t501;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v2494;
    *(uint8_t*)0x7fff001ff0d6 = v2495;
    *(uint8_t*)0x7fff001ff0d5 = v2496;
    *(uint8_t*)0x7fff001ff0d4 = v2497;
    *(uint8_t*)0x7fff001ff0d3 = v2498;
    *(uint8_t*)0x7fff001ff0d2 = v2499;
    *(uint8_t*)0x7fff001ff0d1 = v2500;
    *(uint8_t*)0x7fff001ff0d0 = v2501;
    *(uint8_t*)0x7fff001ff0cf = v6169;
    *(uint8_t*)0x7fff001ff0ce = v6170;
    *(uint8_t*)0x7fff001ff0cd = v6171;
    *(uint8_t*)0x7fff001ff0cc = v6172;
    *(uint8_t*)0x7fff001ff0cb = v6173;
    *(uint8_t*)0x7fff001ff0ca = v6174;
    *(uint8_t*)0x7fff001ff0c9 = v6175;
    *(uint128_t*)0x7fff001ff0c8 = v12100;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t502;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v2472;
    *(uint8_t*)0x7fff001ff0c6 = v2473;
    *(uint8_t*)0x7fff001ff0c5 = v2474;
    *(uint8_t*)0x7fff001ff0c4 = v2475;
    *(uint8_t*)0x7fff001ff0c3 = v2476;
    *(uint8_t*)0x7fff001ff0c2 = v2477;
    *(uint8_t*)0x7fff001ff0c1 = v2478;
    *(uint8_t*)0x7fff001ff0c0 = v2479;
    *(uint8_t*)0x7fff001ff0bf = v11021;
    *(uint8_t*)0x7fff001ff0be = v11022;
    *(uint8_t*)0x7fff001ff0bd = v11023;
    *(uint8_t*)0x7fff001ff0bc = v11024;
    *(uint8_t*)0x7fff001ff0bb = v11025;
    *(uint8_t*)0x7fff001ff0ba = v11026;
    *(uint8_t*)0x7fff001ff0b9 = v11027;
    *(uint128_t*)0x7fff001ff0b8 = v12131;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t503;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2450;
    *(uint8_t*)0x7fff001ff0b6 = v2451;
    *(uint8_t*)0x7fff001ff0b5 = v2452;
    *(uint8_t*)0x7fff001ff0b4 = v2453;
    *(uint8_t*)0x7fff001ff0b3 = v2454;
    *(uint8_t*)0x7fff001ff0b2 = v2455;
    *(uint8_t*)0x7fff001ff0b1 = v2456;
    *(uint8_t*)0x7fff001ff0b0 = v2457;
    *(uint8_t*)0x7fff001ff0af = v10974;
    *(uint8_t*)0x7fff001ff0ae = v10975;
    *(uint8_t*)0x7fff001ff0ad = v10976;
    *(uint8_t*)0x7fff001ff0ac = v10977;
    *(uint8_t*)0x7fff001ff0ab = v10978;
    *(uint8_t*)0x7fff001ff0aa = v10979;
    *(uint8_t*)0x7fff001ff0a9 = v10980;
    *(uint128_t*)0x7fff001ff0a8 = v12162;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x1;
    *(uint8_t*)0x7fff001ff08b = 0x40;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x3d;
    *(uint128_t*)0x7fff001ff088 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x7f;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x1f;
    *(uint8_t*)0x7fff001ff071 = 0xf0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x2;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t504;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2184;
    *(uint8_t*)0x7fff001ff026 = v2185;
    *(uint8_t*)0x7fff001ff025 = v2186;
    *(uint8_t*)0x7fff001ff024 = v2187;
    *(uint8_t*)0x7fff001ff023 = v2188;
    *(uint8_t*)0x7fff001ff022 = v2189;
    *(uint8_t*)0x7fff001ff021 = v2190;
    *(uint8_t*)0x7fff001ff020 = v2191;
    *(uint8_t*)0x7fff001ff01f = v10598;
    *(uint8_t*)0x7fff001ff01e = v10599;
    *(uint8_t*)0x7fff001ff01d = v10600;
    *(uint8_t*)0x7fff001ff01c = v10601;
    *(uint8_t*)0x7fff001ff01b = v10602;
    *(uint8_t*)0x7fff001ff01a = v10603;
    *(uint8_t*)0x7fff001ff019 = v10604;
    *(uint128_t*)0x7fff001ff018 = v12433;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x60;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x4;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t505;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2143;
    *(uint8_t*)0x7fff001ff006 = v2144;
    *(uint8_t*)0x7fff001ff005 = v2145;
    *(uint8_t*)0x7fff001ff004 = v2146;
    *(uint8_t*)0x7fff001ff003 = v2147;
    *(uint8_t*)0x7fff001ff002 = v2148;
    *(uint8_t*)0x7fff001ff001 = v2149;
    *(uint8_t*)0x7fff001ff000 = v2150;
    *(uint8_t*)0x7fff001fefff = v10483;
    *(uint8_t*)0x7fff001feffe = v10484;
    *(uint8_t*)0x7fff001feffd = v10485;
    *(uint8_t*)0x7fff001feffc = v10486;
    *(uint8_t*)0x7fff001feffb = v10487;
    *(uint8_t*)0x7fff001feffa = v10488;
    *(uint8_t*)0x7fff001feff9 = v10489;
    *(uint128_t*)0x7fff001feff8 = v12494;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t506;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v10385;
    *(uint8_t*)0x7fff001fefd6 = v10386;
    *(uint8_t*)0x7fff001fefd5 = v10387;
    *(uint8_t*)0x7fff001fefd4 = v10388;
    *(uint8_t*)0x7fff001fefd3 = v10389;
    *(uint8_t*)0x7fff001fefd2 = v10390;
    *(uint8_t*)0x7fff001fefd1 = v10391;
    *(uint8_t*)0x7fff001fefcf = v10374;
    *(uint8_t*)0x7fff001fefce = v10375;
    *(uint8_t*)0x7fff001fefcd = v10376;
    *(uint8_t*)0x7fff001fefcc = v10377;
    *(uint8_t*)0x7fff001fefcb = v10378;
    *(uint8_t*)0x7fff001fefca = v10379;
    *(uint8_t*)0x7fff001fefc9 = v10380;
    *(uint128_t*)0x7fff001fefc8 = v12585;

    // 0x14016b893: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefc8 = v12640;

    // 0x14016b8a4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff16f = 0x13;
    *(uint8_t*)0x7fff001ff16e = 0xbd;
    *(uint8_t*)0x7fff001ff16d = 0x99;
    *(uint8_t*)0x7fff001ff16c = 0xc2;
    *(uint8_t*)0x7fff001ff16b = 0xd9;
    *(uint8_t*)0x7fff001ff16a = 0x27;
    *(uint8_t*)0x7fff001ff169 = 0x6b;
    *(uint64_t*)0x7fff001ff168 = v12661;

    // 0x1419d37e3: push rbp
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v11798;

    // 0x1419d37f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fef80 = v12722;

    // 0x1419d3816: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7bc8af9895827aaa;

    // 0x1419d381c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v12756;

    // 0x1419d3840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001feeaf = 0x6e;
    *(uint8_t*)0x7fff001feeae = 0xe3;
    *(uint8_t*)0x7fff001feead = 0x4;
    *(uint8_t*)0x7fff001feeac = 0xb1;
    *(uint8_t*)0x7fff001feeab = 0x7d;
    *(uint8_t*)0x7fff001feeaa = 0x39;
    *(uint8_t*)0x7fff001feea9 = 0x55;
    *(uint64_t*)0x7fff001feea8 = v12788;

    // 0x1419d385f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd4624ab7fa0b8776;

    // 0x1419d3872: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec1;

    // 0x1419d3878: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v12852;

    // 0x1419d38e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fefa0 = v12985;

    // 0x1419d38f0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fef88 = v13003;

    // 0x1419d3923: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fef17 = 0x13;
    *(uint8_t*)0x7fff001fef16 = 0xc4;
    *(uint8_t*)0x7fff001fef15 = 0xb6;
    *(uint8_t*)0x7fff001fef14 = 0xac;
    *(uint8_t*)0x7fff001fef13 = 0x84;
    *(uint8_t*)0x7fff001fef12 = 0x6e;
    *(uint8_t*)0x7fff001fef11 = 0x86;
    *(uint64_t*)0x7fff001fef10 = v12974;

    // 0x1419d3939: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fef0f = 0xe9;
    *(uint8_t*)0x7fff001fef0e = 0x1d;
    *(uint8_t*)0x7fff001fef0d = 0xb9;
    *(uint8_t*)0x7fff001fef0c = 0x7c;
    *(uint8_t*)0x7fff001fef0b = 0xe5;
    *(uint8_t*)0x7fff001fef0a = 0x8d;
    *(uint8_t*)0x7fff001fef09 = 0xac;
    *(uint64_t*)0x7fff001fef08 = v13094;

    // 0x1419d3943: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fef90 = v13112;

    // 0x1419d3985: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7964bc1bc6bbd0e4;

    // 0x1419d398b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fef70 = v13207;

    // 0x1419d3993: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fef98 = v13220;

    // 0x1419d3a11: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fef78 = v13233;

    // 0x1419d3a3a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001feed7 = 0x9c;
    *(uint8_t*)0x7fff001feed6 = 0xbd;
    *(uint8_t*)0x7fff001feed5 = 0xa2;
    *(uint8_t*)0x7fff001feed4 = 0x34;
    *(uint8_t*)0x7fff001feed3 = 0x8d;
    *(uint8_t*)0x7fff001feed2 = 0xeb;
    *(uint8_t*)0x7fff001feed1 = 0x96;
    *(uint64_t*)0x7fff001feed0 = v13333;

    // 0x1419d3a97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9262dc50523e8d8e;

    // 0x1419d3aae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13541;

    // 0x1419d3af5: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x7f;
    *(uint8_t*)0x7fff001fef6c = 0xff;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x1f;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = v12617;

    // 0x1419d3bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa6d834e02bafe37;

    // 0x1419d3bc1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13858;

    // 0x1419d3bc9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v13876;

    // 0x1419d3bda: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v13893;

    // 0x1419d3be5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v13911;

    // 0x1419d3c28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13984;

    // 0x1419d3c32: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fef2f = 0xbb;
    *(uint8_t*)0x7fff001fef2e = 0xe5;
    *(uint8_t*)0x7fff001fef2d = 0x9;
    *(uint8_t*)0x7fff001fef2c = 0x2c;
    *(uint8_t*)0x7fff001fef2b = 0xf4;
    *(uint8_t*)0x7fff001fef2a = 0xec;
    *(uint8_t*)0x7fff001fef29 = 0xbb;
    *(uint64_t*)0x7fff001fef28 = v13999;

    // 0x1419d3c3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001feedf = t514;
    *(uint8_t*)0x7fff001feede = t515;
    *(uint8_t*)0x7fff001feedd = t516;
    *(uint8_t*)0x7fff001feedc = t517;
    *(uint8_t*)0x7fff001feedb = t518;
    *(uint8_t*)0x7fff001feeda = t519;
    *(uint8_t*)0x7fff001feed9 = t520;
    *(uint64_t*)0x7fff001feed8 = v14012;

    // 0x1419d3c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef07 = t521;
    *(uint8_t*)0x7fff001fef06 = t522;
    *(uint8_t*)0x7fff001fef05 = t523;
    *(uint8_t*)0x7fff001fef04 = t524;
    *(uint8_t*)0x7fff001fef03 = t525;
    *(uint8_t*)0x7fff001fef02 = t526;
    *(uint8_t*)0x7fff001fef01 = t527;
    *(uint64_t*)0x7fff001fef00 = v14025;

    // 0x1419d3c53: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feec7 = t528;
    *(uint8_t*)0x7fff001feec6 = t529;
    *(uint8_t*)0x7fff001feec5 = t530;
    *(uint8_t*)0x7fff001feec4 = t531;
    *(uint8_t*)0x7fff001feec3 = t532;
    *(uint8_t*)0x7fff001feec2 = t533;
    *(uint8_t*)0x7fff001feec1 = t534;
    *(uint64_t*)0x7fff001feec0 = v14038;

    // 0x1419d3c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14051;

    // 0x1419d3c6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x3d;
    *(uint64_t*)0x7fff001feec8 = v14064;

    // 0x1419d3c7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
    *(uint64_t*)0x7fff001fef30 = v14077;

    // 0x1419d3c85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef5f = t542;
    *(uint8_t*)0x7fff001fef5e = t543;
    *(uint8_t*)0x7fff001fef5d = t544;
    *(uint8_t*)0x7fff001fef5c = t545;
    *(uint8_t*)0x7fff001fef5b = t546;
    *(uint8_t*)0x7fff001fef5a = t547;
    *(uint8_t*)0x7fff001fef59 = t548;
    *(uint64_t*)0x7fff001fef58 = v14090;

    // 0x1419d3c90: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14103;

    // 0x1419d3c97: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001feea7 = t535;
    *(uint8_t*)0x7fff001feea6 = t536;
    *(uint8_t*)0x7fff001feea5 = t537;
    *(uint8_t*)0x7fff001feea4 = t538;
    *(uint8_t*)0x7fff001feea3 = t539;
    *(uint8_t*)0x7fff001feea2 = t540;
    *(uint8_t*)0x7fff001feea1 = t541;
    *(uint64_t*)0x7fff001feea0 = v14077;

    // 0x1419d3cdf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fef60 = v14185;

    // 0x1419d3ce7: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001feea0 = v14185;

    // 0x1419d3d1a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec2;

    // 0x1419d3daa: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001feea7 = 0x19;
    *(uint8_t*)0x7fff001feea6 = 0x7a;
    *(uint8_t*)0x7fff001feea5 = 0xa1;
    *(uint8_t*)0x7fff001feea4 = 0x81;
    *(uint8_t*)0x7fff001feea3 = 0x24;
    *(uint8_t*)0x7fff001feea2 = 0xb9;
    *(uint8_t*)0x7fff001feea1 = 0xb2;
    *(uint64_t*)0x7fff001feea0 = v14413;

    // 0x1419d3ed1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2430fba96394995f;

    // 0x1419d3ee2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v14793;

    // 0x1419d3f18: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v14855;

    // 0x1419d3f4f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fefaf = 0x5;
    *(uint8_t*)0x7fff001fefae = 0x4;
    *(uint8_t*)0x7fff001fefad = 0x82;
    *(uint8_t*)0x7fff001fefac = 0x6c;
    *(uint8_t*)0x7fff001fefab = 0x9c;
    *(uint8_t*)0x7fff001fefaa = 0x53;
    *(uint8_t*)0x7fff001fefa9 = 0x28;
    *(uint64_t*)0x7fff001fefa8 = v14924;

    // 0x1419d3f7a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fef27 = 0x13;
    *(uint8_t*)0x7fff001fef26 = 0xbd;
    *(uint8_t*)0x7fff001fef25 = 0x99;
    *(uint8_t*)0x7fff001fef24 = 0xc2;
    *(uint8_t*)0x7fff001fef23 = 0xd9;
    *(uint8_t*)0x7fff001fef22 = 0x27;
    *(uint8_t*)0x7fff001fef21 = 0x6b;
    *(uint64_t*)0x7fff001fef20 = v14355;

    // 0x1419d3f98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0x76;
    *(uint8_t*)0x7fff001fefa5 = 0xba;
    *(uint8_t*)0x7fff001fefa4 = 0xe7;
    *(uint8_t*)0x7fff001fefa3 = 0x75;
    *(uint8_t*)0x7fff001fefa2 = 0x3;
    *(uint8_t*)0x7fff001fefa1 = 0x5c;
    *(uint64_t*)0x7fff001fefa0 = v15014;

    // 0x1419d4091: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fef7f = 0xb2;
    *(uint8_t*)0x7fff001fef7e = 0x60;
    *(uint8_t*)0x7fff001fef7d = 0x83;
    *(uint8_t*)0x7fff001fef7c = 0xb;
    *(uint8_t*)0x7fff001fef7b = 0x7a;
    *(uint8_t*)0x7fff001fef7a = 0xe8;
    *(uint8_t*)0x7fff001fef79 = 0x8;
    *(uint64_t*)0x7fff001fef78 = v15298;

    // 0x1419d40bb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v15124;

    // 0x1419d40e1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v15392;

    // 0x1419d4110: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v15440;

    // 0x1419d411c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v15473;

    // 0x1419d4191: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fefcf = 0xb2;
    *(uint8_t*)0x7fff001fefce = 0x60;
    *(uint8_t*)0x7fff001fefcd = 0x83;
    *(uint8_t*)0x7fff001fefcc = 0xb;
    *(uint8_t*)0x7fff001fefcb = 0x7a;
    *(uint8_t*)0x7fff001fefca = 0xe8;
    *(uint8_t*)0x7fff001fefc9 = 0x8;
    *(uint64_t*)0x7fff001fefc8 = v15298;

    // 0x1419d4194: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fefd7 = t549;
    *(uint8_t*)0x7fff001fefd6 = t550;
    *(uint8_t*)0x7fff001fefd5 = t551;
    *(uint8_t*)0x7fff001fefd4 = t552;
    *(uint8_t*)0x7fff001fefd3 = t553;
    *(uint8_t*)0x7fff001fefd2 = t554;
    *(uint8_t*)0x7fff001fefd1 = t555;
    *(uint64_t*)0x7fff001fefd0 = v15631;

    // 0x1419d4200: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fefff = t556;
    *(uint8_t*)0x7fff001feffe = t557;
    *(uint8_t*)0x7fff001feffd = t558;
    *(uint8_t*)0x7fff001feffc = t559;
    *(uint8_t*)0x7fff001feffb = t560;
    *(uint8_t*)0x7fff001feffa = t561;
    *(uint8_t*)0x7fff001feff9 = t562;
    *(uint64_t*)0x7fff001feff8 = v15763;

    // 0x1419d427b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v15892;

    // 0x1419d428a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fef5f = t563;
    *(uint8_t*)0x7fff001fef5e = t564;
    *(uint8_t*)0x7fff001fef5d = t565;
    *(uint8_t*)0x7fff001fef5c = t566;
    *(uint8_t*)0x7fff001fef5b = t567;
    *(uint8_t*)0x7fff001fef5a = t568;
    *(uint8_t*)0x7fff001fef59 = t569;
    *(uint64_t*)0x7fff001fef58 = v15911;

    // 0x1419d4304: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v16068;

    // 0x1419d4324: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v16127;

    // 0x1419d4346: mov qword ptr [r8 + 0x100], r14
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v16176;

    // 0x1419d4354: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v16195;

    // 0x1419d4376: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001ff13f = t570;
    *(uint8_t*)0x7fff001ff13e = t571;
    *(uint8_t*)0x7fff001ff13d = t572;
    *(uint8_t*)0x7fff001ff13c = t573;
    *(uint8_t*)0x7fff001ff13b = t574;
    *(uint8_t*)0x7fff001ff13a = t575;
    *(uint8_t*)0x7fff001ff139 = t576;
    *(uint64_t*)0x7fff001ff138 = v16248;

    // 0x1419d43a0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001ff167 = 0x87;
    *(uint8_t*)0x7fff001ff166 = 0xe5;
    *(uint8_t*)0x7fff001ff165 = 0x37;
    *(uint8_t*)0x7fff001ff164 = 0xeb;
    *(uint8_t*)0x7fff001ff163 = 0x31;
    *(uint8_t*)0x7fff001ff162 = 0xa4;
    *(uint8_t*)0x7fff001ff161 = 0xa2;
    *(uint64_t*)0x7fff001ff160 = v16297;

    // 0x140437f58: call 0x14038d18e
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x1;
    *(uint8_t*)0x7fff001fefc3 = 0x40;
    *(uint8_t*)0x7fff001fefc2 = 0x43;
    *(uint8_t*)0x7fff001fefc1 = 0x7f;
    *(uint64_t*)0x7fff001fefc0 = 0x140437f5d;
```
