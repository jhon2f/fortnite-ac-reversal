# Devirtualized pseudocode — chain bdll_1803bbac2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bbac2` |
| seed | `0xc5a24150fdb64df1` |
| insns_emulated | `4000` |
| expected_insns | `932` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181632c20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3517 |
| raw mem_writes | 3873 |
| stmts after lifting | 7390 |
| constant-only writes before fold | 5347 |
| constant-only writes after fold  | 5347 |
| byte-stores coalesced | 395 |
| stmts killed by DCE | 4115 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xa30441000442167
   r12 = 0x0
   r13 = 0xab106e5a2c7cc71b
   rsp = 0x7fff001feb30
   rip = 0x181632c23
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3521)
    t2 = zext<?>(v3524)
    t3 = (v3525 << 0xd)
    t4 = zext<?>(v3539)
    t5 = zext<?>(v3542)
    t6 = (v3543 << 0xd)
    t7 = (v3550 | v3532)
    t8 = (v3519 >> 0x1b)
    t9 = (v3571 & v3564)
   t10 = concat(0x0, (((~(v3589) & ~(v3593)) == 1) ? 0x1 : 0x0))
   t11 = (v3595 + v3573)
   t12 = zext<?>(v3599)
   t13 = (v3600 << 0x28)
   t14 = (v3608 | v3557)
   t15 = (v3622 & v3615)
   t16 = (v3427 + v3615)
   t17 = (v3631 - v3624)
   t18 = (v3643 & v3615)
   t19 = (v3633 & v3652)
   t20 = (v3427 >> 0x29)
   t21 = (v3597 >> 0x1)
   t22 = zext<?>(v3675)
   t23 = zext<?>(v3678)
   t24 = zext<?>(v3694)
   t25 = (v3635 & v3652)
   t26 = zext<?>(v3718)
   t27 = (v3719 << 0x29)
   t28 = (v3727 | v3703)
   t29 = (v4935 ^ v4931)
   t30 = (v4937 * v4931)
   t31 = (v4948 >> 0x3c)
   t32 = (v4957 >> 0x20)
   t33 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t34 = (v4966 ^ v4944)
   t35 = (v4982 ^ v4980)
   t36 = (v4984 * v4980)
   t37 = (v4995 >> 0x3c)
   t38 = (v5004 >> 0x20)
   t39 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
   t40 = (v4973 * v4931)
   t41 = (v5013 ^ v4991)
   t42 = (v5024 * v4980)
   t43 = (v5031 ^ v5020)
   t44 = (v5044 ^ v5042)
   t45 = (v5046 * v5042)
   t46 = (v5057 >> 0x3c)
   t47 = (v5066 >> 0x20)
   t48 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t49 = (v5082 ^ v5035)
   t50 = (v5075 ^ v5053)
   t51 = (v5091 * v5042)
   t52 = (v5098 ^ v5020)
   t53 = (v5109 ^ v5102)
   t54 = (v5111 | v5084)
   t55 = (v5127 ^ v5125)
   t56 = (v5129 * v5125)
   t57 = (v5140 >> 0x3c)
   t58 = (v5149 >> 0x20)
   t59 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t60 = (v5158 ^ v5136)
   t61 = (v5165 * v5125)
   t62 = (v5172 ^ v5020)
   t63 = (v5183 ^ v5176)
   t64 = (v5185 | v5118)
   t65 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
   t66 = (v5263 ^ v5261)
   t67 = (v5265 * v5261)
   t68 = (v5276 >> 0x3c)
   t69 = (v5285 >> 0x20)
   t70 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t71 = (v5294 ^ v5272)
   t72 = (v5301 * v5261)
   t73 = (v5308 ^ v5020)
   t74 = (v5348 + v5340)
   t75 = (v6172 ^ v6180)
   t76 = (v6153 & v6182)
   t77 = (v6196 - v6189)
   t78 = (v6230 - v6214)
   t79 = (v6182 >> 0x20)
   t80 = (v6406 - v6397)
   t81 = (v6452 ^ v6180)
   t82 = (v6471 - v6422)
   t83 = (v6506 & v6404)
   t84 = (v6508 + v6508)
   t85 = (v6523 + v6404)
   t86 = (v6525 - v6515)
   t87 = (v6560 ^ v6180)
   t88 = (v6568 - v6422)
   t89 = (v6615 & v6617)
   t90 = (v6533 & v6617)
   t91 = (v6633 >> 0x29)
   t92 = (v6404 >> 0x28)
   t93 = zext<?>(v6649)
   t94 = zext<?>(v6665)
   t95 = (v6535 & v6617)
   t96 = zext<?>(v6689)
   t97 = (v6674 - v6422)
   t98 = zext<?>(v6706)
   t99 = (v6707 << 0x29)
  t100 = (v6698 + v6715)
  t101 = (v6877 - v6875)
  t102 = (v6916 + v6875)
  t103 = (v7169 - v7167)
  t104 = (v7179 + v7171)
  t105 = concat(extract<63:8>(v7773), 0x0)
  t106 = (v9428 ^ v7546)
  t107 = (v9560 + v9333)
  t108 = (v13172 + v13164)
  t109 = (v13164 + v9508)
  t110 = (v13454 * v9534)
  t111 = (v18860 ^ v14333)
  t112 = (v18887 >> 0x25)
  t113 = (v19242 - v18905)
  t114 = (v19263 + v18905)
  t115 = (v22250 - v22203)
  t116 = (v22260 + v22203)
  t117 = concat(extract<63:8>(v22337), 0x0)
  t118 = (v22508 ^ v14333)
  t119 = (v22516 - v22728)
  t120 = (v22804 - v22784)
  t121 = (v23462 & v23448)
  t122 = -(v23464)
  t123 = (v23487 - v23464)
  t124 = (v23458 - v23497)
  t125 = (v23538 - v23562)
  t126 = (v23682 - v23684)
  t127 = (v23548 - v23720)
  t128 = (v23751 - v23720)
  t129 = (v23753 - v23747)
  t130 = (v23442 - v23863)
  t131 = (v23863 * v23875)
  t132 = (v23881 + v23919)
  t133 = (v23909 - v23919)
  t134 = (v23552 - v24020)
  t135 = (v24020 + v24030)
  t136 = -(v24030)
  t137 = (v24042 - v23562)
  t138 = (v24032 + v24066)
  t139 = (v24058 - v24066)
  t140 = extract<63:56>(v2059)
  t141 = extract<55:48>(v2059)
  t142 = extract<47:40>(v2059)
  t143 = extract<39:32>(v2059)
  t144 = extract<31:24>(v2059)
  t145 = extract<23:16>(v2059)
  t146 = extract<15:8>(v2059)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2056)
  t155 = extract<55:48>(v2056)
  t156 = extract<47:40>(v2056)
  t157 = extract<39:32>(v2056)
  t158 = extract<31:24>(v2056)
  t159 = extract<23:16>(v2056)
  t160 = extract<15:8>(v2056)
  t161 = extract<63:56>(v2048)
  t162 = extract<55:48>(v2048)
  t163 = extract<47:40>(v2048)
  t164 = extract<39:32>(v2048)
  t165 = extract<31:24>(v2048)
  t166 = extract<23:16>(v2048)
  t167 = extract<15:8>(v2048)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v2055)
  t176 = extract<55:48>(v2055)
  t177 = extract<47:40>(v2055)
  t178 = extract<39:32>(v2055)
  t179 = extract<31:24>(v2055)
  t180 = extract<23:16>(v2055)
  t181 = extract<15:8>(v2055)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2051)
  t190 = extract<55:48>(v2051)
  t191 = extract<47:40>(v2051)
  t192 = extract<39:32>(v2051)
  t193 = extract<31:24>(v2051)
  t194 = extract<23:16>(v2051)
  t195 = extract<15:8>(v2051)
  t196 = extract<63:56>(v2247)
  t197 = extract<55:48>(v2247)
  t198 = extract<47:40>(v2247)
  t199 = extract<39:32>(v2247)
  t200 = extract<31:24>(v2247)
  t201 = extract<23:16>(v2247)
  t202 = extract<15:8>(v2247)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2807)
  t225 = extract<55:48>(v2807)
  t226 = extract<47:40>(v2807)
  t227 = extract<39:32>(v2807)
  t228 = extract<31:24>(v2807)
  t229 = extract<23:16>(v2807)
  t230 = extract<15:8>(v2807)
  t231 = extract<63:56>(v2820)
  t232 = extract<55:48>(v2820)
  t233 = extract<47:40>(v2820)
  t234 = extract<39:32>(v2820)
  t235 = extract<31:24>(v2820)
  t236 = extract<23:16>(v2820)
  t237 = extract<15:8>(v2820)
  t238 = extract<63:56>(v2944)
  t239 = extract<55:48>(v2944)
  t240 = extract<47:40>(v2944)
  t241 = extract<39:32>(v2944)
  t242 = extract<31:24>(v2944)
  t243 = extract<23:16>(v2944)
  t244 = extract<15:8>(v2944)
  t245 = extract<63:56>(v2961)
  t246 = extract<55:48>(v2961)
  t247 = extract<47:40>(v2961)
  t248 = extract<39:32>(v2961)
  t249 = extract<31:24>(v2961)
  t250 = extract<23:16>(v2961)
  t251 = extract<15:8>(v2961)
  t252 = extract<63:56>(v2993)
  t253 = extract<55:48>(v2993)
  t254 = extract<47:40>(v2993)
  t255 = extract<39:32>(v2993)
  t256 = extract<31:24>(v2993)
  t257 = extract<23:16>(v2993)
  t258 = extract<15:8>(v2993)
  t259 = extract<63:56>(v3006)
  t260 = extract<55:48>(v3006)
  t261 = extract<47:40>(v3006)
  t262 = extract<39:32>(v3006)
  t263 = extract<31:24>(v3006)
  t264 = extract<23:16>(v3006)
  t265 = extract<15:8>(v3006)
  t266 = extract<63:56>(v2987)
  t267 = extract<55:48>(v2987)
  t268 = extract<47:40>(v2987)
  t269 = extract<39:32>(v2987)
  t270 = extract<31:24>(v2987)
  t271 = extract<23:16>(v2987)
  t272 = extract<15:8>(v2987)
  t273 = extract<63:56>(v2989)
  t274 = extract<55:48>(v2989)
  t275 = extract<47:40>(v2989)
  t276 = extract<39:32>(v2989)
  t277 = extract<31:24>(v2989)
  t278 = extract<23:16>(v2989)
  t279 = extract<15:8>(v2989)
  t280 = extract<63:56>(v3032)
  t281 = extract<55:48>(v3032)
  t282 = extract<47:40>(v3032)
  t283 = extract<39:32>(v3032)
  t284 = extract<31:24>(v3032)
  t285 = extract<23:16>(v3032)
  t286 = extract<15:8>(v3032)
  t287 = extract<63:56>(v2991)
  t288 = extract<55:48>(v2991)
  t289 = extract<47:40>(v2991)
  t290 = extract<39:32>(v2991)
  t291 = extract<31:24>(v2991)
  t292 = extract<23:16>(v2991)
  t293 = extract<15:8>(v2991)
  t294 = extract<63:56>(v3475)
  t295 = extract<55:48>(v3475)
  t296 = extract<47:40>(v3475)
  t297 = extract<39:32>(v3475)
  t298 = extract<31:24>(v3475)
  t299 = extract<23:16>(v3475)
  t300 = extract<15:8>(v3475)
  t301 = extract<31:0>(v3519)
  t302 = (v3521 & 0xfffff)
  t303 = (v3539 & 0x7f00000)
  t304 = (v3532 - v3557)
  t305 = (extract<31:0>(v3564) + extract<31:0>(v3595))
  t306 = extract<31:0>(v3661)
  t307 = (v3675 & extract<31:0>(v3668))
  t308 = (v3654 - v3645)
  t309 = ((extract<31:0>(v3661) + extract<31:0>(v3668)) + zext<?>(v3688))
  t310 = (v3654 - v3703)
  t311 = (v3694 - (v3678 + zext<?>(v3712)))
  t312 = extract<63:56>(v3734)
  t313 = extract<55:48>(v3734)
  t314 = extract<47:40>(v3734)
  t315 = extract<39:32>(v3734)
  t316 = extract<31:24>(v3734)
  t317 = extract<23:16>(v3734)
  t318 = extract<15:8>(v3734)
  t319 = extract<63:56>(v5312)
  t320 = extract<55:48>(v5312)
  t321 = extract<47:40>(v5312)
  t322 = extract<39:32>(v5312)
  t323 = extract<31:24>(v5312)
  t324 = extract<23:16>(v5312)
  t325 = extract<15:8>(v5312)
  t326 = extract<63:56>(v6005)
  t327 = extract<55:48>(v6005)
  t328 = extract<47:40>(v6005)
  t329 = extract<39:32>(v6005)
  t330 = extract<31:24>(v6005)
  t331 = extract<23:16>(v6005)
  t332 = extract<15:8>(v6005)
  t333 = extract<63:56>(v6359)
  t334 = extract<55:48>(v6359)
  t335 = extract<47:40>(v6359)
  t336 = extract<39:32>(v6359)
  t337 = extract<31:24>(v6359)
  t338 = extract<23:16>(v6359)
  t339 = extract<15:8>(v6359)
  t340 = (extract<31:0>(v6642) & 0x3fcfdd)
  t341 = (v6626 - v6619)
  t342 = (extract<31:0>(v6635) + zext<?>(v6659))
  t343 = (v6626 - v6674)
  t344 = (v6665 - (v6649 + zext<?>(v6683)))
  t345 = (v6689 + 0x5fe7ee)
  t346 = extract<63:56>(v6790)
  t347 = extract<55:48>(v6790)
  t348 = extract<47:40>(v6790)
  t349 = extract<39:32>(v6790)
  t350 = extract<31:24>(v6790)
  t351 = extract<23:16>(v6790)
  t352 = extract<15:8>(v6790)
  t353 = extract<63:56>(v6860)
  t354 = extract<55:48>(v6860)
  t355 = extract<47:40>(v6860)
  t356 = extract<39:32>(v6860)
  t357 = extract<31:24>(v6860)
  t358 = extract<23:16>(v6860)
  t359 = extract<15:8>(v6860)
  t360 = extract<63:56>(v6920)
  t361 = extract<55:48>(v6920)
  t362 = extract<47:40>(v6920)
  t363 = extract<39:32>(v6920)
  t364 = extract<31:24>(v6920)
  t365 = extract<23:16>(v6920)
  t366 = extract<15:8>(v6920)
  t367 = extract<63:56>(v7504)
  t368 = extract<55:48>(v7504)
  t369 = extract<47:40>(v7504)
  t370 = extract<39:32>(v7504)
  t371 = extract<31:24>(v7504)
  t372 = extract<23:16>(v7504)
  t373 = extract<15:8>(v7504)
  t374 = extract<63:56>(v7538)
  t375 = extract<55:48>(v7538)
  t376 = extract<47:40>(v7538)
  t377 = extract<39:32>(v7538)
  t378 = extract<31:24>(v7538)
  t379 = extract<23:16>(v7538)
  t380 = extract<15:8>(v7538)
  t381 = extract<63:56>(v7518)
  t382 = extract<55:48>(v7518)
  t383 = extract<47:40>(v7518)
  t384 = extract<39:32>(v7518)
  t385 = extract<31:24>(v7518)
  t386 = extract<23:16>(v7518)
  t387 = extract<15:8>(v7518)
  t388 = extract<63:56>(v7520)
  t389 = extract<55:48>(v7520)
  t390 = extract<47:40>(v7520)
  t391 = extract<39:32>(v7520)
  t392 = extract<31:24>(v7520)
  t393 = extract<23:16>(v7520)
  t394 = extract<15:8>(v7520)
  t395 = extract<63:56>(v7526)
  t396 = extract<55:48>(v7526)
  t397 = extract<47:40>(v7526)
  t398 = extract<39:32>(v7526)
  t399 = extract<31:24>(v7526)
  t400 = extract<23:16>(v7526)
  t401 = extract<15:8>(v7526)
  t402 = extract<63:56>(v7530)
  t403 = extract<55:48>(v7530)
  t404 = extract<47:40>(v7530)
  t405 = extract<39:32>(v7530)
  t406 = extract<31:24>(v7530)
  t407 = extract<23:16>(v7530)
  t408 = extract<15:8>(v7530)
  t409 = extract<63:56>(v7532)
  t410 = extract<55:48>(v7532)
  t411 = extract<47:40>(v7532)
  t412 = extract<39:32>(v7532)
  t413 = extract<31:24>(v7532)
  t414 = extract<23:16>(v7532)
  t415 = extract<15:8>(v7532)
  t416 = extract<63:56>(v7773)
  t417 = extract<55:48>(v7773)
  t418 = extract<47:40>(v7773)
  t419 = extract<39:32>(v7773)
  t420 = extract<31:24>(v7773)
  t421 = extract<23:16>(v7773)
  t422 = extract<15:8>(v7773)
  t423 = extract<63:56>(v7546)
  t424 = extract<55:48>(v7546)
  t425 = extract<47:40>(v7546)
  t426 = extract<39:32>(v7546)
  t427 = extract<31:24>(v7546)
  t428 = extract<23:16>(v7546)
  t429 = extract<15:8>(v7546)
  t430 = extract<63:56>(v7550)
  t431 = extract<55:48>(v7550)
  t432 = extract<47:40>(v7550)
  t433 = extract<39:32>(v7550)
  t434 = extract<31:24>(v7550)
  t435 = extract<23:16>(v7550)
  t436 = extract<15:8>(v7550)
  t437 = extract<63:56>(v7560)
  t438 = extract<55:48>(v7560)
  t439 = extract<47:40>(v7560)
  t440 = extract<39:32>(v7560)
  t441 = extract<31:24>(v7560)
  t442 = extract<23:16>(v7560)
  t443 = extract<15:8>(v7560)
  t444 = extract<63:56>(v9391)
  t445 = extract<55:48>(v9391)
  t446 = extract<47:40>(v9391)
  t447 = extract<39:32>(v9391)
  t448 = extract<31:24>(v9391)
  t449 = extract<23:16>(v9391)
  t450 = extract<15:8>(v9391)
  t451 = extract<63:56>(v9436)
  t452 = extract<55:48>(v9436)
  t453 = extract<47:40>(v9436)
  t454 = extract<39:32>(v9436)
  t455 = extract<31:24>(v9436)
  t456 = extract<23:16>(v9436)
  t457 = extract<15:8>(v9436)
  t458 = extract<63:56>(v9454)
  t459 = extract<55:48>(v9454)
  t460 = extract<47:40>(v9454)
  t461 = extract<39:32>(v9454)
  t462 = extract<31:24>(v9454)
  t463 = extract<23:16>(v9454)
  t464 = extract<15:8>(v9454)
  t465 = extract<63:56>(v9508)
  t466 = extract<55:48>(v9508)
  t467 = extract<47:40>(v9508)
  t468 = extract<39:32>(v9508)
  t469 = extract<31:24>(v9508)
  t470 = extract<23:16>(v9508)
  t471 = extract<15:8>(v9508)
  t472 = extract<63:56>(v9534)
  t473 = extract<55:48>(v9534)
  t474 = extract<47:40>(v9534)
  t475 = extract<39:32>(v9534)
  t476 = extract<31:24>(v9534)
  t477 = extract<23:16>(v9534)
  t478 = extract<15:8>(v9534)
  t479 = extract<63:56>(v9547)
  t480 = extract<55:48>(v9547)
  t481 = extract<47:40>(v9547)
  t482 = extract<39:32>(v9547)
  t483 = extract<31:24>(v9547)
  t484 = extract<23:16>(v9547)
  t485 = extract<15:8>(v9547)
  t486 = extract<63:56>(v9749)
  t487 = extract<55:48>(v9749)
  t488 = extract<47:40>(v9749)
  t489 = extract<39:32>(v9749)
  t490 = extract<31:24>(v9749)
  t491 = extract<23:16>(v9749)
  t492 = extract<15:8>(v9749)
  t493 = extract<63:56>(v12809)
  t494 = extract<55:48>(v12809)
  t495 = extract<47:40>(v12809)
  t496 = extract<39:32>(v12809)
  t497 = extract<31:24>(v12809)
  t498 = extract<23:16>(v12809)
  t499 = extract<15:8>(v12809)
  t500 = extract<63:56>(v13462)
  t501 = extract<55:48>(v13462)
  t502 = extract<47:40>(v13462)
  t503 = extract<39:32>(v13462)
  t504 = extract<31:24>(v13462)
  t505 = extract<23:16>(v13462)
  t506 = extract<15:8>(v13462)
  t507 = extract<63:56>(v13504)
  t508 = extract<55:48>(v13504)
  t509 = extract<47:40>(v13504)
  t510 = extract<39:32>(v13504)
  t511 = extract<31:24>(v13504)
  t512 = extract<23:16>(v13504)
  t513 = extract<15:8>(v13504)
  t514 = extract<63:56>(v13995)
  t515 = extract<55:48>(v13995)
  t516 = extract<47:40>(v13995)
  t517 = extract<39:32>(v13995)
  t518 = extract<31:24>(v13995)
  t519 = extract<23:16>(v13995)
  t520 = extract<15:8>(v13995)
  t521 = extract<63:56>(v14203)
  t522 = extract<55:48>(v14203)
  t523 = extract<47:40>(v14203)
  t524 = extract<39:32>(v14203)
  t525 = extract<31:24>(v14203)
  t526 = extract<23:16>(v14203)
  t527 = extract<15:8>(v14203)
  t528 = extract<63:56>(v14281)
  t529 = extract<55:48>(v14281)
  t530 = extract<47:40>(v14281)
  t531 = extract<39:32>(v14281)
  t532 = extract<31:24>(v14281)
  t533 = extract<23:16>(v14281)
  t534 = extract<15:8>(v14281)
  t535 = extract<63:56>(v14294)
  t536 = extract<55:48>(v14294)
  t537 = extract<47:40>(v14294)
  t538 = extract<39:32>(v14294)
  t539 = extract<31:24>(v14294)
  t540 = extract<23:16>(v14294)
  t541 = extract<15:8>(v14294)
  t542 = extract<63:56>(v14320)
  t543 = extract<55:48>(v14320)
  t544 = extract<47:40>(v14320)
  t545 = extract<39:32>(v14320)
  t546 = extract<31:24>(v14320)
  t547 = extract<23:16>(v14320)
  t548 = extract<15:8>(v14320)
  t549 = extract<63:56>(v14333)
  t550 = extract<55:48>(v14333)
  t551 = extract<47:40>(v14333)
  t552 = extract<39:32>(v14333)
  t553 = extract<31:24>(v14333)
  t554 = extract<23:16>(v14333)
  t555 = extract<15:8>(v14333)
  t556 = extract<63:56>(v14359)
  t557 = extract<55:48>(v14359)
  t558 = extract<47:40>(v14359)
  t559 = extract<39:32>(v14359)
  t560 = extract<31:24>(v14359)
  t561 = extract<23:16>(v14359)
  t562 = extract<15:8>(v14359)
  t563 = extract<63:56>(v18887)
  t564 = extract<55:48>(v18887)
  t565 = extract<47:40>(v18887)
  t566 = extract<39:32>(v18887)
  t567 = extract<31:24>(v18887)
  t568 = extract<23:16>(v18887)
  t569 = extract<15:8>(v18887)
  t570 = extract<63:56>(v18905)
  t571 = extract<55:48>(v18905)
  t572 = extract<47:40>(v18905)
  t573 = extract<39:32>(v18905)
  t574 = extract<31:24>(v18905)
  t575 = extract<23:16>(v18905)
  t576 = extract<15:8>(v18905)
  t577 = extract<63:56>(v19269)
  t578 = extract<55:48>(v19269)
  t579 = extract<47:40>(v19269)
  t580 = extract<39:32>(v19269)
  t581 = extract<31:24>(v19269)
  t582 = extract<23:16>(v19269)
  t583 = extract<15:8>(v19269)
  t584 = extract<63:56>(v22337)
  t585 = extract<55:48>(v22337)
  t586 = extract<47:40>(v22337)
  t587 = extract<39:32>(v22337)
  t588 = extract<31:24>(v22337)
  t589 = extract<23:16>(v22337)
  t590 = extract<15:8>(v22337)
  t591 = extract<63:56>(v22264)
  t592 = extract<55:48>(v22264)
  t593 = extract<47:40>(v22264)
  t594 = extract<39:32>(v22264)
  t595 = extract<31:24>(v22264)
  t596 = extract<23:16>(v22264)
  t597 = extract<15:8>(v22264)
  t598 = extract<63:56>(v23497)
  t599 = extract<55:48>(v23497)
  t600 = extract<47:40>(v23497)
  t601 = extract<39:32>(v23497)
  t602 = extract<31:24>(v23497)
  t603 = extract<23:16>(v23497)
  t604 = extract<15:8>(v23497)
  t605 = extract<63:56>(v23686)
  t606 = extract<55:48>(v23686)
  t607 = extract<47:40>(v23686)
  t608 = extract<39:32>(v23686)
  t609 = extract<31:24>(v23686)
  t610 = extract<23:16>(v23686)
  t611 = extract<15:8>(v23686)
  t612 = extract<63:56>(v23720)
  t613 = extract<55:48>(v23720)
  t614 = extract<47:40>(v23720)
  t615 = extract<39:32>(v23720)
  t616 = extract<31:24>(v23720)
  t617 = extract<23:16>(v23720)
  t618 = extract<15:8>(v23720)
  t619 = extract<63:56>(v23945)
  t620 = extract<55:48>(v23945)
  t621 = extract<47:40>(v23945)
  t622 = extract<39:32>(v23945)
  t623 = extract<31:24>(v23945)
  t624 = extract<23:16>(v23945)
  t625 = extract<15:8>(v23945)
  t626 = extract<63:56>(v23999)
  t627 = extract<55:48>(v23999)
  t628 = extract<47:40>(v23999)
  t629 = extract<39:32>(v23999)
  t630 = extract<31:24>(v23999)
  t631 = extract<23:16>(v23999)
  t632 = extract<15:8>(v23999)
  t633 = extract<63:56>(v24090)
  t634 = extract<55:48>(v24090)
  t635 = extract<47:40>(v24090)
  t636 = extract<39:32>(v24090)
  t637 = extract<31:24>(v24090)
  t638 = extract<23:16>(v24090)
  t639 = extract<15:8>(v24090)
  t640 = extract<63:56>(v24125)
  t641 = extract<55:48>(v24125)
  t642 = extract<47:40>(v24125)
  t643 = extract<39:32>(v24125)
  t644 = extract<31:24>(v24125)
  t645 = extract<23:16>(v24125)
  t646 = extract<15:8>(v24125)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810fae0e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808869c7: mov rbp, rsp
    rbp = v2770;

    // 0x1808869d1: mov rdi, r12
    rdi = v2673;

    // 0x1808869d4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808869df: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1808869e8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808869f1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808869fd: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180886a09: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180886a5b: mov r13, rdi
    r13 = v2792;

    // 0x180886a62: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180886a6e: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180886a8a: mov r9, qword ptr [rdi + 0xa0]
    r9 = v2055;

    // 0x180886a91: mov r10, qword ptr [rdi + 0xb8]
    r10 = v2054;

    // 0x180886a98: mov rsi, qword ptr [rdi + 0xc8]
    rsi = v2051;

    // 0x180886a9f: mov r14, qword ptr [rdi + 0xf0]
    r14 = v2247;

    // 0x180886aad: mov rbx, qword ptr [rdi + 0x120]
    rbx = v2058;

    // 0x180886ab8: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x180886ac3: mov rdi, qword ptr [rdi + 0x178]
    rdi = v2057;

    // 0x180886bb6: mov rdi, qword ptr [r8 + r11]
    rdi = v2993;

    // 0x180886bdb: mov rdi, qword ptr [r8 + r11]
    rdi = v2993;

    // 0x180886bfc: mov rdi, r8
    rdi = v3353;

    // 0x180886c03: mov rdi, qword ptr [rdi + r11]
    rdi = v2993;

    // 0x180886c45: mov rdi, qword ptr [r9 + r11]
    rdi = v2993;

    // 0x180886c72: mov rax, qword ptr [rbp - 0x38]
    rax = v2944;

    // 0x180886c9b: mov r13, qword ptr [rbp - 0x30]
    r13 = v2820;

    // 0x180886c9f: mov r9d, r13d
    r9 = t1;

    // 0x180886ca2: and r9d, 0xfffff
    r9 = t2;

    // 0x180886ca9: shl r9, 0xd
    r9 = t3;

    // 0x180886cad: mov r10d, r13d
    r10 = t4;

    // 0x180886cb0: and r10d, 0x7f00000
    r10 = t5;

    // 0x180886cb7: shl r10, 0xd
    r10 = t6;

    // 0x180886cbb: or r10, r9
    r10 = t7;

    // 0x180886cbe: shr r13, 0x1b
    r13 = t8;

    // 0x180886ccc: and rbx, r13
    rbx = t9;

    // 0x180886cd5: seta r14b
    r14 = t10;

    // 0x180886cd9: lea r9, [r14 + rbx]
    r9 = t11;

    // 0x180886cdd: add r13d, r14d
    r13 = t12;

    // 0x180886ce0: shl r13, 0x28
    r13 = t13;

    // 0x180886ce4: or r13, r10
    r13 = t14;

    // 0x180886ce7: mov r10, rdi
    r10 = v3427;

    // 0x180886cea: and r10, r13
    r10 = t15;

    // 0x180886ced: lea rbx, [rdi + r13]
    rbx = t16;

    // 0x180886cf1: mov r14, rbx
    r14 = v3631;

    // 0x180886cf4: sub rbx, r10
    rbx = t17;

    // 0x180886d01: and r10, r13
    r10 = t18;

    // 0x180886d0e: and r14, rdx
    r14 = t19;

    // 0x180886d11: shr rdi, 0x29
    rdi = t20;

    // 0x180886d15: shr r9, 1
    r9 = t21;

    // 0x180886d18: mov eax, edi
    rax = t22;

    // 0x180886d1a: and eax, r9d
    rax = t23;

    // 0x180886d20: adc edi, r9d
    rdi = t24;

    // 0x180886d23: and rbx, rdx
    rbx = t25;

    // 0x180886d29: sbb edi, eax
    rdi = t26;

    // 0x180886d2b: shl rdi, 0x29
    rdi = t27;

    // 0x180886d2f: or rdi, rbx
    rdi = t28;

    // 0x180886d6e: mov rax, rsi
    rax = v3771;

    // 0x180886d8d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2833;

    // 0x180886df4: add r11, rdx
    r11 = v2903;

    // 0x180886e1d: sub rax, rdx
    rax = v3997;

    // 0x180886e2d: sub r8, rdx
    r8 = v3353;

    // 0x180886e34: add r11, r9
    r11 = v3950;

    // 0x180886e41: mov r10, qword ptr [rbp - 0x50]
    r10 = v3019;

    // 0x180886e45: mov rdx, r10
    rdx = v4045;

    // 0x180886e48: xor rdx, rax
    rdx = v4043;

    // 0x180886e4f: mov rcx, rdx
    rcx = v4056;

    // 0x180886e56: mov rdi, rdx
    rdi = v4056;

    // 0x180886e60: sub r8, r9
    r8 = v4023;

    // 0x180886e74: mov rax, r10
    rax = v4045;

    // 0x180886e77: xor rax, rdx
    rax = v4104;

    // 0x180886e7e: mov rcx, rax
    rcx = v4115;

    // 0x180886e85: mov r9, rax
    r9 = v4115;

    // 0x180886e92: mov rbx, r9
    rbx = v4144;

    // 0x180886e9f: mov r9, r10
    r9 = v4045;

    // 0x180886ea2: mov r14, r10
    r14 = v4045;

    // 0x180886ea5: xor r9, rax
    r9 = v4153;

    // 0x180886eac: mov rcx, r9
    rcx = v4166;

    // 0x180886eb3: mov r10, r9
    r10 = v4166;

    // 0x180886f0a: mov r10, r14
    r10 = v4157;

    // 0x180886f0d: xor r10, rax
    r10 = v4278;

    // 0x180886f14: mov rcx, r10
    rcx = v4289;

    // 0x180886f1b: mov rbx, r10
    rbx = v4289;

    // 0x180886f57: mov r9, r14
    r9 = v4157;

    // 0x180886f5a: xor r9, rax
    r9 = v4381;

    // 0x180886f61: mov rcx, r9
    rcx = v4392;

    // 0x180886f68: mov r10, r9
    r10 = v4392;

    // 0x180886f6f: shr r10, cl
    r10 = v4407;

    // 0x180886f8b: mov r15, qword ptr [r8 + r11]
    r15 = v3771;

    // 0x180886fa3: mov r9, rax
    r9 = v4475;

    // 0x180886fb4: mov rax, r15
    rax = v4456;

    // 0x180886fbe: mov rcx, rax
    rcx = v4506;

    // 0x180886fc5: mov rdi, rax
    rdi = v4506;

    // 0x180886fdc: mov r11, r15
    r11 = v4456;

    // 0x180886fe6: mov rcx, r11
    rcx = v4553;

    // 0x180886fed: mov rax, r11
    rax = v4553;

    // 0x18088700f: mov r10, r15
    r10 = v4456;

    // 0x180887019: mov rcx, r10
    rcx = v4615;

    // 0x180887020: mov r11, r10
    r11 = v4615;

    // 0x180887061: sub rdi, rdx
    rdi = v4693;

    // 0x180887080: mov r10, r15
    r10 = v4456;

    // 0x18088708a: mov rcx, r10
    rcx = v4740;

    // 0x180887091: mov r11, r10
    r11 = v4740;

    // 0x1808870bb: mov r9, rsi
    r9 = v4811;

    // 0x1808870c8: mov r8, r15
    r8 = v4456;

    // 0x1808870d2: mov rcx, r8
    rcx = v4826;

    // 0x1808870d9: mov r11, r8
    r11 = v4826;

    // 0x1808870f7: add rdi, rdx
    rdi = v4680;

    // 0x1808870fa: sub r11, rdi
    r11 = v4886;

    // 0x18088710e: add r10, rdi
    r10 = v4893;

    // 0x18088711b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2807;

    // 0x18088711f: mov rsi, r9
    rsi = v4933;

    // 0x180887122: xor rsi, rdx
    rsi = t29;

    // 0x180887125: imul rsi, rdx
    rsi = t30;

    // 0x180887129: mov rcx, rsi
    rcx = v4944;

    // 0x18088712c: shr rcx, 0x3c
    rcx = t31;

    // 0x180887130: mov rax, rsi
    rax = v4944;

    // 0x180887133: shr rax, 0x20
    rax = t32;

    // 0x180887137: shr rax, cl
    rax = t33;

    // 0x18088713a: xor rax, rsi
    rax = t34;

    // 0x180887147: mov r8, r9
    r8 = v4933;

    // 0x18088714a: xor r8, rdi
    r8 = t35;

    // 0x18088714d: imul r8, rdi
    r8 = t36;

    // 0x180887151: mov rcx, r8
    rcx = v4991;

    // 0x180887154: shr rcx, 0x3c
    rcx = t37;

    // 0x180887158: mov rsi, r8
    rsi = v4991;

    // 0x18088715b: shr rsi, 0x20
    rsi = t38;

    // 0x18088715f: shr rsi, cl
    rsi = t39;

    // 0x180887162: imul rax, rdx
    rax = t40;

    // 0x180887166: xor rsi, r8
    rsi = t41;

    // 0x180887169: imul rsi, rdi
    rsi = t42;

    // 0x18088716d: xor rsi, rax
    rsi = t43;

    // 0x18088717a: mov rdi, r9
    rdi = v4933;

    // 0x18088717d: xor rdi, rdx
    rdi = t44;

    // 0x180887180: imul rdi, rdx
    rdi = t45;

    // 0x180887184: mov rcx, rdi
    rcx = v5053;

    // 0x180887187: shr rcx, 0x3c
    rcx = t46;

    // 0x18088718b: mov r8, rdi
    r8 = v5053;

    // 0x18088718e: shr r8, 0x20
    r8 = t47;

    // 0x180887192: shr r8, cl
    r8 = t48;

    // 0x18088719f: xor rcx, rsi
    rcx = t49;

    // 0x1808871a2: xor r8, rdi
    r8 = t50;

    // 0x1808871a5: imul r8, rdx
    r8 = t51;

    // 0x1808871a9: xor r8, rax
    r8 = t52;

    // 0x1808871b6: xor rdx, r8
    rdx = t53;

    // 0x1808871b9: or rdx, rcx
    rdx = t54;

    // 0x1808871c6: mov rdi, r9
    rdi = v4933;

    // 0x1808871c9: xor rdi, rsi
    rdi = t55;

    // 0x1808871cc: imul rdi, rsi
    rdi = t56;

    // 0x1808871d0: mov rcx, rdi
    rcx = v5136;

    // 0x1808871d3: shr rcx, 0x3c
    rcx = t57;

    // 0x1808871d7: mov r8, rdi
    r8 = v5136;

    // 0x1808871da: shr r8, 0x20
    r8 = t58;

    // 0x1808871de: shr r8, cl
    r8 = t59;

    // 0x1808871e1: xor r8, rdi
    r8 = t60;

    // 0x1808871e4: imul r8, rsi
    r8 = t61;

    // 0x1808871e8: xor r8, rax
    r8 = t62;

    // 0x1808871f5: xor rcx, r8
    rcx = t63;

    // 0x1808871f8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3975;

    // 0x18088720b: sub r8, r10
    r8 = v5203;

    // 0x180887219: or rcx, rdx
    rcx = t64;

    // 0x180887221: sete cl
    rcx = t65;

    // 0x180887226: mov r14, rcx
    r14 = v5241;

    // 0x180887237: mov rsi, r9
    rsi = v4933;

    // 0x18088723a: xor rsi, rdx
    rsi = t66;

    // 0x18088723d: imul rsi, rdx
    rsi = t67;

    // 0x180887241: mov rcx, rsi
    rcx = v5272;

    // 0x180887244: shr rcx, 0x3c
    rcx = t68;

    // 0x180887248: mov rdi, rsi
    rdi = v5272;

    // 0x18088724b: shr rdi, 0x20
    rdi = t69;

    // 0x18088724f: shr rdi, cl
    rdi = t70;

    // 0x180887252: xor rdi, rsi
    rdi = t71;

    // 0x180887255: imul rdi, rdx
    rdi = t72;

    // 0x180887259: xor rdi, rax
    rdi = t73;

    // 0x180887263: mov rax, rdi
    rax = v5312;

    // 0x180887266: sub rax, r10
    rax = v5330;

    // 0x180887269: sub rax, r8
    rax = v5332;

    // 0x180887276: add rdi, rax
    rdi = t74;

    // 0x180887283: mov rax, r15
    rax = v4456;

    // 0x18088728d: mov rcx, rax
    rcx = v5369;

    // 0x180887294: mov rdx, rax
    rdx = v5369;

    // 0x1808872ab: mov rbx, r15
    rbx = v4456;

    // 0x1808872b5: mov rcx, rbx
    rcx = v5416;

    // 0x1808872bc: mov rax, rbx
    rax = v5416;

    // 0x1808872de: mov r11, r15
    r11 = v4456;

    // 0x1808872e8: mov rcx, r11
    rcx = v5478;

    // 0x1808872ef: mov rbx, r11
    rbx = v5478;

    // 0x180887331: mov r12, qword ptr [rbp - 0x10]
    r12 = v2892;

    // 0x18088733c: add rdx, r10
    rdx = v4923;

    // 0x180887349: sub rsi, rdx
    rsi = v5592;

    // 0x180887368: mov r9, r15
    r9 = v4456;

    // 0x180887379: mov rcx, r9
    rcx = v5650;

    // 0x180887380: mov r14, r9
    r14 = v5650;

    // 0x1808873b4: mov rbx, r9
    rbx = v5720;

    // 0x1808873c1: mov r11, r15
    r11 = v4456;

    // 0x1808873cb: mov rcx, r11
    rcx = v5740;

    // 0x1808873d2: mov r14, r11
    r14 = v5740;

    // 0x1808873ed: mov rax, r14
    rax = v5780;

    // 0x1808873f0: sub rax, r10
    rax = v5798;

    // 0x1808873f3: sub rax, r8
    rax = v5800;

    // 0x1808873f6: sub rax, rdi
    rax = v5808;

    // 0x1808873f9: sub rax, rsi
    rax = v5816;

    // 0x180887409: add rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x180887410: add rdx, rsi
    rdx = v5842;

    // 0x180887420: mov rsi, rbx
    rsi = v5727;

    // 0x180887427: add rax, rcx
    rax = v5860;

    // 0x18088742a: mov r9, rax
    r9 = v5874;

    // 0x180887434: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4352;

    // 0x180887438: mov r12, qword ptr [rbp - 0x58]
    r12 = v5602;

    // 0x18088743c: or rdx, r12
    rdx = v5895;

    // 0x180887446: or rdx, qword ptr [rbp - 0xb8]
    rdx = v5906;

    // 0x18088744d: mov r14, qword ptr [rbp - 0x68]
    r14 = v4703;

    // 0x180887451: mov rax, r14
    rax = v5920;

    // 0x180887454: mov r11, qword ptr [rbp - 0x60]
    r11 = v5213;

    // 0x180887458: or rax, r11
    rax = v5924;

    // 0x18088745b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5241;

    // 0x18088745f: or rax, rbx
    rax = v5933;

    // 0x180887462: or rdx, rax
    rdx = v5913;

    // 0x180887465: or rdx, rsi
    rdx = v5942;

    // 0x180887468: mov r10, rsi
    r10 = v5868;

    // 0x18088746f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4857;

    // 0x180887473: or rdx, rsi
    rdx = v5949;

    // 0x180887484: imul rcx, rdx
    rcx = v5989;

    // 0x180887495: imul rdx, qword ptr [rbp - 0x28]
    rdx = v2807;

    // 0x18088749a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x1808874a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3019;

    // 0x1808874a9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2820;

    // 0x1808874ad: sub rdx, rcx
    rdx = v6035;

    // 0x1808874b0: mov r9, qword ptr [rbp - 0x70]
    r9 = v4475;

    // 0x1808874b4: or rax, r9
    rax = v6045;

    // 0x1808874b7: or rax, rsi
    rax = v5969;

    // 0x1808874be: sub r13, rcx
    r13 = v3615;

    // 0x1808874c1: sub r13, rax
    r13 = v6065;

    // 0x1808874c4: sub rdx, rax
    rdx = v6037;

    // 0x1808874c7: add rax, rcx
    rax = v6033;

    // 0x1808874ce: add rax, r13
    rax = v6097;

    // 0x1808874d1: sub rdx, r13
    rdx = v6081;

    // 0x1808874d8: add rdx, rax
    rdx = v6101;

    // 0x1808874e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2859;

    // 0x180887517: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3006;

    // 0x18088751b: xor r15, rsi
    r15 = t75;

    // 0x18088751e: and rax, r15
    rax = t76;

    // 0x180887521: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2944;

    // 0x180887525: sub rdi, rax
    rdi = t77;

    // 0x180887528: mov rcx, r9
    rcx = v6045;

    // 0x18088752b: mov r13, r9
    r13 = v6045;

    // 0x180887532: add rax, rcx
    rax = v6189;

    // 0x180887535: sub rdi, rcx
    rdi = v6198;

    // 0x180887538: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4456;

    // 0x18088753f: sub rdx, rax
    rdx = t78;

    // 0x180887542: mov rcx, rdx
    rcx = v6232;

    // 0x180887545: mov r10, rdx
    r10 = v6232;

    // 0x180887548: mov r9, r14
    r9 = v5920;

    // 0x18088754f: add rax, rcx
    rax = v6214;

    // 0x180887552: sub rdi, rcx
    rdi = v6222;

    // 0x180887555: sub r10, rcx
    r10 = v6242;

    // 0x180887558: mov r14, qword ptr [rbp - 0x48]
    r14 = v4857;

    // 0x18088755c: mov rcx, r14
    rcx = v6274;

    // 0x180887563: or rbx, r11
    rbx = v5924;

    // 0x180887566: mov rdx, rbx
    rdx = v6282;

    // 0x18088756d: or rdx, r12
    rdx = v5897;

    // 0x180887570: sub r10, rcx
    r10 = v6266;

    // 0x180887577: add rax, rcx
    rax = v6250;

    // 0x18088757a: mov rdx, rdi
    rdx = v6258;

    // 0x18088757d: sub rdx, rcx
    rdx = v6329;

    // 0x180887580: add rax, r10
    rax = v6321;

    // 0x180887583: sub rdx, r10
    rdx = v6331;

    // 0x18088758b: add rdx, rax
    rdx = v6339;

    // 0x180887592: mov r11, qword ptr [rbp - 0x40]
    r11 = v2859;

    // 0x18088759f: shr r15, cl
    r15 = t79;

    // 0x1808875a2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2961;

    // 0x1808875a9: mov rdi, rdx
    rdi = v6404;

    // 0x1808875ac: sub rdi, r15
    rdi = t80;

    // 0x1808875af: mov rax, r13
    rax = v6208;

    // 0x1808875b6: add r15, rax
    r15 = v6397;

    // 0x1808875db: xor r8, rsi
    r8 = t81;

    // 0x1808875de: sub r8, r15
    r8 = t82;

    // 0x1808875e5: add rax, r8
    rax = v6486;

    // 0x1808875e8: sub rdi, rax
    rdi = v6408;

    // 0x1808875f5: and rax, rdx
    rax = t83;

    // 0x1808875f8: add rax, rax
    rax = t84;

    // 0x180887605: add r9, rdx
    r9 = t85;

    // 0x180887608: mov r10, r9
    r10 = v6525;

    // 0x18088760b: sub r9, rax
    r9 = t86;

    // 0x18088760e: mov r13, r14
    r13 = v6274;

    // 0x18088762f: xor rcx, rsi
    rcx = t87;

    // 0x180887632: sub rcx, r15
    rcx = t88;

    // 0x180887635: sub rcx, r8
    rcx = v6575;

    // 0x180887638: sub rcx, r13
    rcx = v6583;

    // 0x18088763f: lea r11, [r15 + r8]
    r11 = v6422;

    // 0x180887647: add r11, rbx
    r11 = v6603;

    // 0x18088764a: mov r14, rdx
    r14 = v6404;

    // 0x180887657: and r14, rsi
    r14 = t89;

    // 0x18088765a: and r10, rsi
    r10 = t90;

    // 0x18088765d: mov rax, rdx
    rax = v6404;

    // 0x180887660: shr rax, 0x29
    rax = t91;

    // 0x180887664: shr rdx, 0x28
    rdx = t92;

    // 0x180887668: and edx, 0x3fcfdd
    rdx = t93;

    // 0x180887671: adc eax, 0
    rax = t94;

    // 0x180887674: and r9, rsi
    r9 = t95;

    // 0x18088767a: sbb eax, edx
    rax = t96;

    // 0x18088767c: sub r9, r15
    r9 = t97;

    // 0x18088767f: add eax, 0x5fe7ee
    rax = t98;

    // 0x180887684: shl rax, 0x29
    rax = t99;

    // 0x180887688: add r9, rax
    r9 = t100;

    // 0x18088768b: sub r9, r8
    r9 = v6722;

    // 0x18088768e: sub r9, r13
    r9 = v6730;

    // 0x180887691: sub r9, rcx
    r9 = v6738;

    // 0x180887694: sub rdi, rbx
    rdi = v6498;

    // 0x180887697: mov r10, qword ptr [rbp - 0x58]
    r10 = v5602;

    // 0x18088769f: add r11, r9
    r11 = v6607;

    // 0x1808876a2: sub rdi, r9
    rdi = v6754;

    // 0x1808876a5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5868;

    // 0x1808876ad: add rdi, r11
    rdi = v6768;

    // 0x1808876b0: mov r14, qword ptr [rbp - 0x78]
    r14 = v2792;

    // 0x1808876c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v5971;

    // 0x1808876c9: imul rax, r8
    rax = v6811;

    // 0x1808876f3: imul rax, r8
    rax = v6844;

    // 0x180887704: imul rcx, qword ptr [rbp - 0xd8]
    rcx = v2993;

    // 0x180887713: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2961;

    // 0x18088771a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3006;

    // 0x18088771e: sub rdx, rcx
    rdx = t101;

    // 0x18088772f: or rax, rsi
    rax = v6900;

    // 0x180887732: mov r11, rsi
    r11 = v6784;

    // 0x180887735: imul rax, rdx
    rax = v6879;

    // 0x180887739: add rax, rcx
    rax = t102;

    // 0x180887743: mov rax, qword ptr [rbp - 0x50]
    rax = v3019;

    // 0x180887747: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6432;

    // 0x180887766: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4857;

    // 0x18088776a: or rdi, rbx
    rdi = v6972;

    // 0x18088776d: imul rdi, rsi
    rdi = v6953;

    // 0x180887771: mov rax, rcx
    rax = v6941;

    // 0x18088777a: mov rdx, rax
    rdx = v6994;

    // 0x1808877a0: sub rcx, rax
    rcx = v7035;

    // 0x1808877b0: sub rsi, rax
    rsi = v6953;

    // 0x1808877ba: add rdi, rax
    rdi = v7022;

    // 0x1808877c1: sub rsi, rdx
    rsi = v7069;

    // 0x1808877c4: add rdi, rdx
    rdi = v7093;

    // 0x1808877cb: add rdi, rsi
    rdi = v7113;

    // 0x1808877df: imul rax, r8
    rax = v7136;

    // 0x1808877ff: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4214;

    // 0x180887806: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5312;

    // 0x18088780d: sub rdx, rcx
    rdx = t103;

    // 0x18088781a: add rax, rdx
    rax = t104;

    // 0x18088781d: mov r9, qword ptr [rbp - 0x20]
    r9 = v5241;

    // 0x180887825: add rax, rcx
    rax = v7167;

    // 0x180887828: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5780;

    // 0x180887857: add rdx, rcx
    rdx = v7233;

    // 0x18088786b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4475;

    // 0x18088788b: add rcx, rdx
    rcx = v7278;

    // 0x180887893: sub rdx, rcx
    rdx = v7274;

    // 0x1808878a0: add rsi, rdx
    rsi = v7300;

    // 0x1808878a7: sub rdx, rsi
    rdx = v7292;

    // 0x1808878b4: add rdi, rdx
    rdi = v7322;

    // 0x1808878bc: sub rdx, rdi
    rdx = v7314;

    // 0x1808878c9: add r8, rdx
    r8 = v7344;

    // 0x1808878d0: sub rdx, r8
    rdx = v7336;

    // 0x1808878dd: add r9, rdx
    r9 = v7366;

    // 0x1808878e4: sub rdx, r9
    rdx = v7358;

    // 0x1808878f1: add r10, rdx
    r10 = v7388;

    // 0x1808878f8: add rax, qword ptr [rbp - 0x90]
    rax = v2833;

    // 0x1808878ff: add rax, rcx
    rax = v7402;

    // 0x180887902: add rax, rsi
    rax = v7410;

    // 0x180887905: add rax, rdi
    rax = v7418;

    // 0x180887908: add rax, r8
    rax = v7426;

    // 0x18088790b: add rax, r9
    rax = v7434;

    // 0x18088790e: add rax, r10
    rax = v7442;

    // 0x180887925: mov r12, r14
    r12 = v6798;

    // 0x18088792f: pop rbp
    rbp = v2057;

    // 0x1803bccb4: mov rsp, r12
    rsp = v7476;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6005;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6121;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6359;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6790;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6829;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6860;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6920;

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
    rax = v7117;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7152;

    // 0x180037850: mov rax, r8
    rax = v7510;

    // 0x180390143: pop rax
    rax = v7582;

    // 0x18039025e: pop rbx
    rbx = v7538;

    // 0x18039025f: pop rax
    rax = v7649;

    // 0x1803901b4: pop rax
    rax = v7776;

    // 0x180b00e17: mov rax, qword ptr [r12]
    rax = v8203;

    // 0x1810cbe7e: mov rbp, rsp
    rbp = v8296;

    // 0x1810cbe88: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v7924;

    // 0x1810cbe90: mov r10, qword ptr [r12 + 0x198]
    r10 = v8257;

    // 0x1810cbef7: add rcx, rdx
    rcx = v8318;

    // 0x1810cbf5c: seta bl
    rbx = t105;

    // 0x1810cbf62: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7937;

    // 0x1810cbf74: mov rsi, rcx
    rsi = v8562;

    // 0x1810cbf77: mov r9, rcx
    r9 = v8562;

    // 0x1810cbf7a: xor rsi, rdx
    rsi = v8564;

    // 0x1810cbf81: mov rcx, rsi
    rcx = v8577;

    // 0x1810cbf88: mov rdi, rsi
    rdi = v8577;

    // 0x1810cbf99: mov r8, rdi
    r8 = v8613;

    // 0x1810cbfa6: mov rdi, r9
    rdi = v8568;

    // 0x1810cbfa9: mov r14, r9
    r14 = v8568;

    // 0x1810cbfac: xor rdi, rsi
    rdi = v8619;

    // 0x1810cbfb3: mov rcx, rdi
    rcx = v8632;

    // 0x1810cbfba: mov rdx, rdi
    rdx = v8632;

    // 0x1810cbfce: mov r9, r8
    r9 = v8617;

    // 0x1810cbfdb: mov rdi, r14
    rdi = v8623;

    // 0x1810cbfe2: xor rdi, rsi
    rdi = v8681;

    // 0x1810cbfe9: mov rcx, rdi
    rcx = v8703;

    // 0x1810cbff0: mov r8, rdi
    r8 = v8703;

    // 0x1810cc032: mov rdi, r14
    rdi = v8623;

    // 0x1810cc035: xor rdi, rsi
    rdi = v8788;

    // 0x1810cc03c: mov rcx, rdi
    rcx = v8799;

    // 0x1810cc043: mov r8, rdi
    r8 = v8799;

    // 0x1810cc074: mov rbx, rsi
    rbx = v8869;

    // 0x1810cc07e: mov rcx, qword ptr [r12 + 0x190]
    rcx = v7564;

    // 0x1810cc090: mov rsi, rcx
    rsi = v8889;

    // 0x1810cc093: mov r9, rcx
    r9 = v8889;

    // 0x1810cc096: xor rsi, rdx
    rsi = v8891;

    // 0x1810cc09d: mov rcx, rsi
    rcx = v8904;

    // 0x1810cc0a4: mov r15, rsi
    r15 = v8904;

    // 0x1810cc0b8: mov r8, r9
    r8 = v8895;

    // 0x1810cc0bb: mov r14, r9
    r14 = v8895;

    // 0x1810cc0be: xor r8, rdi
    r8 = v8933;

    // 0x1810cc0c5: mov rcx, r8
    rcx = v8946;

    // 0x1810cc0cc: mov r9, r8
    r9 = v8946;

    // 0x1810cc105: mov rdi, r14
    rdi = v8937;

    // 0x1810cc108: xor rdi, rdx
    rdi = v9013;

    // 0x1810cc10f: mov rcx, rdi
    rcx = v9035;

    // 0x1810cc116: mov r8, rdi
    r8 = v9035;

    // 0x1810cc159: mov r8, r14
    r8 = v8937;

    // 0x1810cc15c: xor r8, rdi
    r8 = v9131;

    // 0x1810cc163: mov rcx, r8
    rcx = v9142;

    // 0x1810cc16a: mov r9, r8
    r9 = v9142;

    // 0x1810cc1af: or rax, rcx
    rax = v8544;

    // 0x1810cc1b2: or rdi, rbx
    rdi = v8876;

    // 0x1810cc1c0: or rax, rcx
    rax = v9243;

    // 0x1810cc1c3: or rax, rdi
    rax = v9281;

    // 0x1810cc1d0: imul rcx, rax
    rcx = v9295;

    // 0x1810cc1e1: mov rdi, rdx
    rdi = v9303;

    // 0x1810cc1ee: mov r8, qword ptr [rbp - 8]
    r8 = v8318;

    // 0x1810cc1f2: mov rcx, r8
    rcx = v9315;

    // 0x1810cc206: mov rsi, rdx
    rsi = v9325;

    // 0x1810cc21a: imul rcx, rax
    rcx = v9346;

    // 0x1810cc22b: mov rdx, rax
    rdx = v9354;

    // 0x1810cc24b: imul rdi, qword ptr [r12 + 8]
    rdi = v7504;

    // 0x1810cc276: xor rax, qword ptr [r12 + 0x120]
    rax = t106;

    // 0x1810cc285: imul rdx, qword ptr [r12 + 0xf0]
    rdx = v7773;

    // 0x1810cc295: mov rax, qword ptr [r12]
    rax = v8236;

    // 0x1810cc2a0: mov rax, qword ptr [r12 + 0x38]
    rax = v7510;

    // 0x1810cc2ac: mov rax, qword ptr [r12 + 0x50]
    rax = v7760;

    // 0x1810cc2b8: mov rax, qword ptr [r12 + 0x80]
    rax = v7520;

    // 0x1810cc2c7: mov rax, qword ptr [r12 + 0x88]
    rax = v7522;

    // 0x1810cc2d6: mov rax, qword ptr [r12 + 0xa0]
    rax = v7526;

    // 0x1810cc2e5: mov rax, qword ptr [r12 + 0xc8]
    rax = v7532;

    // 0x1810cc2f4: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7518;

    // 0x1810cc303: mov r14, qword ptr [rbp - 0x28]
    r14 = v8448;

    // 0x1810cc320: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8388;

    // 0x1810cc324: mov rax, rdi
    rax = v9608;

    // 0x1810cc337: mov r15, qword ptr [rbp - 0x10]
    r15 = v8362;

    // 0x1810cc342: add r11, rcx
    r11 = v9636;

    // 0x1810cc352: mov rax, rdi
    rax = v9608;

    // 0x1810cc36c: add r9, rcx
    r9 = v9685;

    // 0x1810cc37d: mov rax, qword ptr [rbp - 0x38]
    rax = v8623;

    // 0x1810cc3a0: add rdx, rsi
    rdx = t107;

    // 0x1810cc48f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8448;

    // 0x1810cc4a4: mov rax, qword ptr [rbp - 0x18]
    rax = v8388;

    // 0x1810cc4c1: add rdi, rcx
    rdi = v10171;

    // 0x1810cc6a4: mov r11, qword ptr [rbp - 0x58]
    r11 = v9693;

    // 0x1810cc767: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8320;

    // 0x1810cc772: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8388;

    // 0x1810cc776: mov rax, rsi
    rax = v11288;

    // 0x1810cc789: mov r13, qword ptr [rbp - 0x10]
    r13 = v8362;

    // 0x1810cc791: mov r14, qword ptr [rbp - 8]
    r14 = v8318;

    // 0x1810cc795: add rcx, r14
    rcx = v11316;

    // 0x1810cc7b9: mov rcx, r14
    rcx = v11316;

    // 0x1810cc7bc: mov r8, r14
    r8 = v11316;

    // 0x1810cc7e3: mov r14, rdi
    r14 = v11268;

    // 0x1810cc802: imul rsi, rdx
    rsi = v11411;

    // 0x1810cc82c: mov r8, qword ptr [rbp - 0x50]
    r8 = v8525;

    // 0x1810cc834: add rcx, rdi
    rcx = v11477;

    // 0x1810cc862: mov rdi, r10
    rdi = v9768;

    // 0x1810cc86c: mov rcx, rdi
    rcx = v11550;

    // 0x1810cc873: mov rax, rdi
    rax = v11550;

    // 0x1810cc892: mov r8, r10
    r8 = v9768;

    // 0x1810cc89c: mov rcx, r8
    rcx = v11605;

    // 0x1810cc8a3: mov rdi, r8
    rdi = v11605;

    // 0x1810cc8ce: mov r8, r10
    r8 = v9768;

    // 0x1810cc8d8: mov rcx, r8
    rcx = v11673;

    // 0x1810cc8df: mov rax, r8
    rax = v11673;

    // 0x1810cc8fd: mov r8, r10
    r8 = v9768;

    // 0x1810cc907: mov rcx, r8
    rcx = v11731;

    // 0x1810cc90e: mov r11, r8
    r11 = v11731;

    // 0x1810cc955: mov rcx, r10
    rcx = v11821;

    // 0x1810cc95c: mov r8, r10
    r8 = v11821;

    // 0x1810cc987: mov rbx, rcx
    rbx = v11882;

    // 0x1810cc998: mov r12, qword ptr [rbp - 0x38]
    r12 = v8623;

    // 0x1810cc99c: mov rsi, r12
    rsi = v11904;

    // 0x1810cc99f: xor rsi, rax
    rsi = v11902;

    // 0x1810cc9a6: mov rcx, rsi
    rcx = v11915;

    // 0x1810cc9ad: mov rdi, rsi
    rdi = v11915;

    // 0x1810cc9c1: mov r10, r12
    r10 = v11904;

    // 0x1810cc9c4: xor r10, r8
    r10 = v11944;

    // 0x1810cc9cb: mov rcx, r10
    rcx = v11955;

    // 0x1810cc9d2: mov r11, r10
    r11 = v11955;

    // 0x1810cca04: mov r8, r12
    r8 = v11904;

    // 0x1810cca07: xor r8, rax
    r8 = v12022;

    // 0x1810cca0e: mov rcx, r8
    rcx = v12033;

    // 0x1810cca15: mov r10, r8
    r10 = v12033;

    // 0x1810cca3d: mov r11, r13
    r11 = v11310;

    // 0x1810cca51: sub rax, r9
    rax = v12115;

    // 0x1810cca68: mov r8, r12
    r8 = v11904;

    // 0x1810cca6b: xor r8, rsi
    r8 = v12138;

    // 0x1810cca72: mov rcx, r8
    rcx = v12149;

    // 0x1810cca79: mov r10, r8
    r10 = v12149;

    // 0x1810cca83: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11503;

    // 0x1810cca92: mov rdx, r13
    rdx = v11310;

    // 0x1810ccabe: mov r8, r12
    r8 = v11904;

    // 0x1810ccac1: xor r8, rsi
    r8 = v12246;

    // 0x1810ccac8: mov rcx, r8
    rcx = v12257;

    // 0x1810ccacf: mov rdx, r8
    rdx = v12257;

    // 0x1810ccae3: add rax, r9
    rax = v12089;

    // 0x1810ccaf3: mov rcx, rdx
    rcx = v12297;

    // 0x1810ccaf6: sub rcx, rax
    rcx = v12322;

    // 0x1810ccb0a: add rsi, rax
    rsi = v12304;

    // 0x1810ccb29: mov rdx, qword ptr [rbp - 8]
    rdx = v8318;

    // 0x1810ccb82: mov rbx, qword ptr [rbp - 0x50]
    rbx = v11882;

    // 0x1810ccb8a: sub rdx, r11
    rdx = v12440;

    // 0x1810ccb94: mov rax, r12
    rax = v11904;

    // 0x1810ccb97: add rdx, r12
    rdx = v12460;

    // 0x1810ccba8: xor rax, r8
    rax = v12508;

    // 0x1810ccbaf: mov rcx, rax
    rcx = v12517;

    // 0x1810ccbb6: mov r10, rax
    r10 = v12517;

    // 0x1810ccbce: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8320;

    // 0x1810ccbdf: sub rdx, rsi
    rdx = v12575;

    // 0x1810ccbea: sub r10, rsi
    r10 = v12557;

    // 0x1810ccbed: sub r10, rdx
    r10 = v12591;

    // 0x1810ccc07: mov rax, qword ptr [rbp - 0x90]
    rax = v8937;

    // 0x1810ccc0e: xor rax, r10
    rax = v12617;

    // 0x1810ccc15: mov rcx, rax
    rcx = v12628;

    // 0x1810ccc1c: mov r13, rax
    r13 = v12628;

    // 0x1810ccc40: add rax, rsi
    rax = v12346;

    // 0x1810ccc43: sub r13, rsi
    r13 = v12668;

    // 0x1810ccc46: sub r13, rdx
    r13 = v12689;

    // 0x1810ccc49: sub r13, r8
    r13 = v12697;

    // 0x1810ccc56: sub rcx, rax
    rcx = v12713;

    // 0x1810ccc59: mov r8, qword ptr [rbp - 0x80]
    r8 = v9268;

    // 0x1810ccc61: sub r13, rcx
    r13 = v12705;

    // 0x1810ccc71: add rax, qword ptr [rbp - 0x88]
    rax = v9469;

    // 0x1810ccc78: add rax, rcx
    rax = v12747;

    // 0x1810ccc90: add rcx, rdx
    rcx = v12765;

    // 0x1810ccc97: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8199;

    // 0x1810ccca1: mov rax, qword ptr [rbp - 0xb8]
    rax = v9391;

    // 0x1810ccce6: add r13, rdi
    r13 = v12862;

    // 0x1810ccce9: mov rax, qword ptr [rbp - 0x60]
    rax = v12097;

    // 0x1810cccf1: sub rdi, r13
    rdi = v12858;

    // 0x1810cccfe: add rcx, rdi
    rcx = v12886;

    // 0x1810ccd09: mov rcx, r14
    rcx = v12239;

    // 0x1810ccd0c: or rcx, rax
    rcx = v12872;

    // 0x1810ccd13: mov r14, rbx
    r14 = v12454;

    // 0x1810ccd16: mov rax, qword ptr [rbp - 0xd0]
    rax = v9482;

    // 0x1810ccd1d: sub rax, rdx
    rax = v12926;

    // 0x1810ccd2a: add rsi, rax
    rsi = v12936;

    // 0x1810ccd37: add rax, rdx
    rax = v12946;

    // 0x1810ccd3a: mov r9, r8
    r9 = v12723;

    // 0x1810ccd3d: mov r10, r12
    r10 = v12585;

    // 0x1810ccd44: or r9, r12
    r9 = v12585;

    // 0x1810ccd47: mov r8, rcx
    r8 = v12913;

    // 0x1810ccd4a: or r8, r9
    r8 = v12971;

    // 0x1810ccd4d: mov r12, qword ptr [rbp - 0x40]
    r12 = v9250;

    // 0x1810ccd51: or r8, r12
    r8 = v12987;

    // 0x1810ccd58: add rax, rsi
    rax = v12948;

    // 0x1810ccd74: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9325;

    // 0x1810ccd7b: add rdx, qword ptr [rbp - 0x18]
    rdx = v13037;

    // 0x1810ccd83: sub rdx, rax
    rdx = v13039;

    // 0x1810ccd86: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v9749;

    // 0x1810ccd8d: sub rbx, rax
    rbx = v13059;

    // 0x1810ccd90: add rax, qword ptr [rbp - 0x48]
    rax = v12384;

    // 0x1810ccd98: sub rbx, rdx
    rbx = v13061;

    // 0x1810ccd9b: add rax, rdx
    rax = v13069;

    // 0x1810ccdab: or r9, r12
    r9 = v12987;

    // 0x1810ccdb2: add rsi, rbx
    rsi = v13099;

    // 0x1810ccdb5: mov r12, r15
    r12 = v12796;

    // 0x1810ccde5: sub rax, rsi
    rax = v13162;

    // 0x1810ccde8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9436;

    // 0x1810ccdef: add rdx, rax
    rdx = t108;

    // 0x1810ccdf2: add rax, qword ptr [rbp - 0xe0]
    rax = t109;

    // 0x1810ccdfd: sub rax, rdx
    rax = v13182;

    // 0x1810cce00: add rdx, rsi
    rdx = v13158;

    // 0x1810cce0d: add rsi, rdx
    rsi = v13210;

    // 0x1810cce14: add rsi, rax
    rsi = v13212;

    // 0x1810cce28: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9521;

    // 0x1810cce33: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8469;

    // 0x1810cce4a: mov rbx, rcx
    rbx = v12913;

    // 0x1810cce51: sub rax, rbx
    rax = v13247;

    // 0x1810cce5e: sub rsi, rax
    rsi = v13263;

    // 0x1810cce61: sub rsi, rbx
    rsi = v13305;

    // 0x1810cce64: add rbx, qword ptr [rbp - 0xf8]
    rbx = v8489;

    // 0x1810cce6b: add rbx, rax
    rbx = v13301;

    // 0x1810cce6e: mov rax, qword ptr [rbp - 0x40]
    rax = v9250;

    // 0x1810cce72: mov r10, qword ptr [rbp - 0x80]
    r10 = v9268;

    // 0x1810cce76: or rax, r10
    rax = v13339;

    // 0x1810cce81: add rbx, rsi
    rbx = v13359;

    // 0x1810cce9a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11336;

    // 0x1810ccea2: mov rbx, r14
    rbx = v12924;

    // 0x1810cceb7: add rdx, qword ptr [rbp - 0x100]
    rdx = v9547;

    // 0x1810ccec9: add rbx, rdx
    rbx = v13404;

    // 0x1810cced0: or r8, r14
    r8 = v12924;

    // 0x1810cceeb: add rdx, rax
    rdx = v13452;

    // 0x1810cceee: imul rdx, qword ptr [rbp - 0x108]
    rdx = t110;

    // 0x1810ccefe: add r15, rsi
    r15 = v13388;

    // 0x1810ccf01: add rbx, r15
    rbx = v13477;

    // 0x1810ccf0c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9454;

    // 0x1810ccf1b: mov rax, qword ptr [rbp - 0x68]
    rax = v12468;

    // 0x1810ccf23: mov rsi, qword ptr [rbp - 8]
    rsi = v12489;

    // 0x1810ccf27: sub rsi, rax
    rsi = v13523;

    // 0x1810ccf2a: mov rdx, rax
    rdx = v13519;

    // 0x1810ccf3e: add r11, qword ptr [rbp - 0x78]
    r11 = v12425;

    // 0x1810ccf42: add r11, rdx
    r11 = v13549;

    // 0x1810ccf52: add rdx, rax
    rdx = v13567;

    // 0x1810ccf82: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8937;

    // 0x1810ccf91: sub rsi, rdx
    rsi = v13615;

    // 0x1810ccf9e: add rsi, r8
    rsi = v13633;

    // 0x1810ccfa5: sub rax, rcx
    rax = v13617;

    // 0x1810ccfa8: sub rax, rdx
    rax = v13647;

    // 0x1810ccfab: add rax, r8
    rax = v13633;

    // 0x1810ccfae: mov r8, qword ptr [rbp - 0x70]
    r8 = v12585;

    // 0x1810ccfb6: sub rsi, rcx
    rsi = v13635;

    // 0x1810ccfb9: sub rsi, rax
    rsi = v13677;

    // 0x1810ccfc1: add rcx, rdx
    rcx = v13621;

    // 0x1810ccfc4: add rcx, rax
    rcx = v13673;

    // 0x1810ccfd1: add rax, rcx
    rax = v13713;

    // 0x1810ccfd4: add rax, rsi
    rax = v13715;

    // 0x1810ccfe9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12841;

    // 0x1810ccfed: sub rax, rcx
    rax = v13742;

    // 0x1810ccff4: add rax, rcx
    rax = v13744;

    // 0x1810cd001: sub rcx, rax
    rcx = v13766;

    // 0x1810cd004: add rax, qword ptr [rbp - 0x88]
    rax = v9469;

    // 0x1810cd01c: add rdx, rcx
    rdx = v13786;

    // 0x1810cd035: add rcx, qword ptr [rbp - 0x118]
    rcx = v9495;

    // 0x1810cd03c: mov r9, qword ptr [rbp - 0x30]
    r9 = v12896;

    // 0x1810cd040: sub rdi, r9
    rdi = v12878;

    // 0x1810cd04d: add rdx, rdi
    rdx = v13841;

    // 0x1810cd054: sub rdi, rdx
    rdi = v13833;

    // 0x1810cd061: add rax, rdi
    rax = v13863;

    // 0x1810cd06c: sub rdi, rax
    rdi = v13855;

    // 0x1810cd079: add rsi, rdi
    rsi = v13885;

    // 0x1810cd080: sub rdi, rsi
    rdi = v13877;

    // 0x1810cd08d: add r8, rdi
    r8 = v13907;

    // 0x1810cd098: add r13, rcx
    r13 = v13823;

    // 0x1810cd09b: add r13, r9
    r13 = v13921;

    // 0x1810cd09e: add r13, rdx
    r13 = v13929;

    // 0x1810cd0a1: add r13, rax
    r13 = v13937;

    // 0x1810cd0a4: add r13, rsi
    r13 = v13945;

    // 0x1810cd0a7: add r13, r8
    r13 = v13953;

    // 0x1810cd0c2: pop rbp
    rbp = v7560;

    // 0x181630c7d: mov rbp, rsp
    rbp = v14000;

    // 0x181630c80: sub rsp, 0x300
    rsp = 0x7fff001feb30;

    // 0x181630c87: mov rax, qword ptr [r12]
    rax = v12777;

    // 0x181630c92: mov r13, qword ptr [r12 + 0x198]
    r13 = v13798;

    // 0x181630ca7: mov rdx, rax
    rdx = v14039;

    // 0x181630cd6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v7924;

    // 0x181630cec: mov rcx, rsi
    rcx = v14107;

    // 0x181630d03: imul rcx, r11
    rcx = v14127;

    // 0x181630d1e: mov rdi, rax
    rdi = v14171;

    // 0x181630d2c: mov rax, qword ptr [r12 + 8]
    rax = v12809;

    // 0x181630d38: mov rax, qword ptr [r12 + 0x38]
    rax = v13000;

    // 0x181630d44: mov rdx, qword ptr [r12 + 0x50]
    rdx = v7760;

    // 0x181630d50: mov rax, qword ptr [r12 + 0x78]
    rax = v13118;

    // 0x181630d5c: mov rax, qword ptr [r12 + 0x80]
    rax = v13224;

    // 0x181630d6b: mov rax, qword ptr [r12 + 0x88]
    rax = v13363;

    // 0x181630d7a: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v13462;

    // 0x181630d89: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v7530;

    // 0x181630d98: mov rax, qword ptr [r12 + 0xc8]
    rax = v13485;

    // 0x181630da7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v13504;

    // 0x181630db6: mov rax, qword ptr [r12 + 0x120]
    rax = v7546;

    // 0x181630dc5: mov rax, qword ptr [r12 + 0x170]
    rax = v13575;

    // 0x181630dd4: mov rdx, qword ptr [r12 + 0x178]
    rdx = v7560;

    // 0x181630de3: mov rax, qword ptr [r12 + 0x190]
    rax = v13723;

    // 0x181630df2: mov rcx, qword ptr [rcx + rdi]
    rcx = v9495;

    // 0x181630e00: mov r8, rcx
    r8 = v14385;

    // 0x181630e03: mov r9, rcx
    r9 = v14385;

    // 0x181630e0d: mov rcx, r8
    rcx = v14400;

    // 0x181630e14: mov rdx, r8
    rdx = v14400;

    // 0x181630e2f: mov r8, r9
    r8 = v14391;

    // 0x181630e32: mov rbx, r9
    rbx = v14391;

    // 0x181630e3c: mov rcx, r8
    rcx = v14453;

    // 0x181630e43: mov r9, r8
    r9 = v14453;

    // 0x181630e57: mov r10, r9
    r10 = v14489;

    // 0x181630e71: mov rdi, rbx
    rdi = v14444;

    // 0x181630e74: mov r15, rbx
    r15 = v14444;

    // 0x181630e85: mov rcx, rdi
    rcx = v14535;

    // 0x181630e8c: mov r9, rdi
    r9 = v14535;

    // 0x181630e93: shr r9, cl
    r9 = v14550;

    // 0x181630ea0: mov r14, r10
    r14 = v14500;

    // 0x181630ecb: mov r12, qword ptr [rbp - 0x50]
    r12 = v14092;

    // 0x181630ef5: mov r9, r15
    r9 = v14515;

    // 0x181630eff: mov rcx, r9
    rcx = v14673;

    // 0x181630f06: mov r10, r9
    r10 = v14673;

    // 0x181630f46: sub rdi, rcx
    rdi = v14754;

    // 0x181630f4c: add rdx, rcx
    rdx = v14774;

    // 0x181630f4f: imul rdi, r11
    rdi = v14766;

    // 0x181630f70: mov rax, rsi
    rax = v14813;

    // 0x181630fc2: mov r11, rsi
    r11 = v14852;

    // 0x181630fc5: xor r11, r9
    r11 = v14903;

    // 0x181630fcc: mov rcx, r11
    rcx = v14914;

    // 0x181630fd3: mov r10, r11
    r10 = v14914;

    // 0x181630ff1: mov r11, rsi
    r11 = v14852;

    // 0x181630ff4: xor r11, r9
    r11 = v14961;

    // 0x181630ffb: mov rcx, r11
    rcx = v14972;

    // 0x181631002: mov r8, r11
    r8 = v14972;

    // 0x18163102d: mov r14, rsi
    r14 = v14852;

    // 0x181631030: xor r14, r11
    r14 = v15028;

    // 0x181631037: mov rcx, r14
    rcx = v15039;

    // 0x18163103e: mov r10, r14
    r10 = v15039;

    // 0x18163105c: mov r14, rsi
    r14 = v14852;

    // 0x18163105f: xor r14, r11
    r14 = v15086;

    // 0x181631066: mov rcx, r14
    rcx = v15097;

    // 0x18163106d: mov r15, r14
    r15 = v15097;

    // 0x18163109e: mov r8, r12
    r8 = v14615;

    // 0x1816310ab: mov r14, r8
    r14 = v15173;

    // 0x1816310e9: mov r10, r11
    r10 = v15214;

    // 0x1816310ec: imul r10, rax
    r10 = v14821;

    // 0x1816310f0: mov r12, rax
    r12 = v14821;

    // 0x181631103: mov rcx, qword ptr [rcx + rdx]
    rcx = v9495;

    // 0x18163111d: imul r10, rcx
    r10 = v15250;

    // 0x181631121: mov rbx, rcx
    rbx = v15308;

    // 0x181631154: mov r11, r13
    r11 = v14035;

    // 0x18163119c: mov rdx, r10
    rdx = v15424;

    // 0x1816311aa: mov r10, r12
    r10 = v15456;

    // 0x1816311b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v14092;

    // 0x1816311df: mov r15, qword ptr [rbp - 0x80]
    r15 = v14617;

    // 0x1816311e7: mov r14, qword ptr [rbp - 0x170]
    r14 = v14734;

    // 0x1816311fc: mov rax, qword ptr [rbp - 0x248]
    rax = v14242;

    // 0x181631218: add r9, r10
    r9 = v15545;

    // 0x18163121b: imul r9, rbx
    r9 = v15553;

    // 0x181631229: mov rax, r11
    rax = v15535;

    // 0x181631236: sub rdi, r8
    rdi = v15597;

    // 0x18163123f: add rsi, r8
    rsi = v15621;

    // 0x181631242: mov r9, qword ptr [rbp - 0xd8]
    r9 = v14090;

    // 0x181631249: imul rdi, r9
    rdi = v15613;

    // 0x181631250: imul rcx, r9
    rcx = v15328;

    // 0x18163125f: imul rdx, r9
    rdx = v15448;

    // 0x181631274: mov r10, r15
    r10 = v15521;

    // 0x181631298: imul r12, rbx
    r12 = v15699;

    // 0x1816312f9: mov rax, qword ptr [rbp - 0x30]
    rax = v14127;

    // 0x1816312fd: sub rax, r10
    rax = v15851;

    // 0x181631300: imul rax, r9
    rax = v15853;

    // 0x18163130c: imul r12, r9
    r12 = v15711;

    // 0x181631333: mov r14, rbx
    r14 = v15721;

    // 0x181631352: mov r12, r14
    r12 = v15946;

    // 0x1816313f7: mov rsi, r13
    rsi = v15663;

    // 0x181631406: mov r14, rcx
    r14 = v16244;

    // 0x181631409: mov r8, r12
    r8 = v15974;

    // 0x18163144f: mov rax, qword ptr [rbp - 0x100]
    rax = v15657;

    // 0x18163145c: mov r8, rdi
    r8 = v16222;

    // 0x18163145f: mov rax, qword ptr [rbp - 0xe8]
    rax = v16044;

    // 0x181631468: mov rdi, rdx
    rdi = v16349;

    // 0x181631477: mov r10, r14
    r10 = v16251;

    // 0x1816314b1: mov rax, qword ptr [rbp - 0x230]
    rax = v15667;

    // 0x1816314d6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v15657;

    // 0x1816314e5: mov rax, qword ptr [rbp - 0x240]
    rax = v15968;

    // 0x1816314f8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v15946;

    // 0x181631521: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15663;

    // 0x181631545: mov r10, rdi
    r10 = v16562;

    // 0x1816315d5: mov rsi, r10
    rsi = v16713;

    // 0x1816315e0: mov r10, qword ptr [rbp - 0x48]
    r10 = v15747;

    // 0x181631601: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v16181;

    // 0x181631619: mov rdi, rax
    rdi = v17014;

    // 0x181631620: mov rax, qword ptr [rbp - 0x90]
    rax = v15787;

    // 0x18163162c: mov r14, qword ptr [rbp - 0x108]
    r14 = v15946;

    // 0x181631689: mov rdx, qword ptr [rbp - 0x198]
    rdx = v16453;

    // 0x181631722: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15787;

    // 0x181631729: mov rax, qword ptr [rbp - 0xb0]
    rax = v16584;

    // 0x181631730: mov r14, qword ptr [rbp - 0x1e0]
    r14 = v15767;

    // 0x181631740: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v16606;

    // 0x18163177e: mov r13, qword ptr [rbp - 0x220]
    r13 = v16624;

    // 0x181631791: mov r12, qword ptr [rbp - 0x228]
    r12 = v16642;

    // 0x18163180a: mov rax, qword ptr [rbp - 0x18]
    rax = v17014;

    // 0x181631854: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v14035;

    // 0x18163185e: mov r12, qword ptr [rbp - 0x80]
    r12 = v14617;

    // 0x181631862: mov rax, r12
    rax = v17874;

    // 0x18163189a: mov r9, rax
    r9 = v17913;

    // 0x1816318a4: mov rcx, r9
    rcx = v17926;

    // 0x1816318ab: mov r10, r9
    r10 = v17926;

    // 0x1816318b8: mov rbx, r10
    rbx = v17955;

    // 0x1816318c5: mov r10, rax
    r10 = v17913;

    // 0x1816318cf: mov rcx, r10
    rcx = v17975;

    // 0x1816318d6: mov r11, r10
    r11 = v17975;

    // 0x18163190e: mov r11, rax
    r11 = v17913;

    // 0x18163191c: mov rcx, r11
    rcx = v18077;

    // 0x181631923: mov r9, r11
    r9 = v18077;

    // 0x181631937: mov r15, rbx
    r15 = v18004;

    // 0x181631948: mov rbx, rax
    rbx = v17913;

    // 0x181631952: mov rcx, rbx
    rcx = v18148;

    // 0x181631959: mov r14, rbx
    r14 = v18148;

    // 0x18163199d: sub rdx, qword ptr [rbp - 0x1b8]
    rdx = v18233;

    // 0x1816319a4: mov r14, qword ptr [rbp - 0x88]
    r14 = v15314;

    // 0x1816319b2: imul rdi, r15
    rdi = v17888;

    // 0x1816319d3: mov rdi, r12
    rdi = v17874;

    // 0x1816319e6: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v15173;

    // 0x1816319fd: imul r11, r15
    r11 = v18303;

    // 0x181631a1b: mov rax, qword ptr [rbp - 0x50]
    rax = v14092;

    // 0x181631a39: mov rdi, r12
    rdi = v17874;

    // 0x181631a5c: imul r11, r15
    r11 = v18404;

    // 0x181631a63: mov r11, rdi
    r11 = v18434;

    // 0x181631a73: mov rdi, rax
    rdi = v18354;

    // 0x181631a90: mov r13, qword ptr [rbp - 0xd8]
    r13 = v14090;

    // 0x181631a97: imul r10, r13
    r10 = v18274;

    // 0x181631a9b: imul rcx, r13
    rcx = v18335;

    // 0x181631aa6: imul r11, r13
    r11 = v18442;

    // 0x181631ac5: mov rdi, r12
    rdi = v18455;

    // 0x181631ad7: mov rax, qword ptr [rbp - 0x38]
    rax = v14171;

    // 0x181631adb: mov r8, qword ptr [rbp - 0x30]
    r8 = v15861;

    // 0x181631adf: mov r8, qword ptr [r8 + rax]
    r8 = v9495;

    // 0x181631aea: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v15893;

    // 0x181631af1: mov r9, qword ptr [rbp - 0x18]
    r9 = v17845;

    // 0x181631b04: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18042;

    // 0x181631b0e: mov rax, qword ptr [rbp - 0x110]
    rax = v15483;

    // 0x181631b18: add rax, qword ptr [rbp - 0x1d0]
    rax = v18634;

    // 0x181631b23: add rdi, rdx
    rdi = v18547;

    // 0x181631b26: sub rax, rdx
    rax = v18642;

    // 0x181631b29: imul rax, r14
    rax = v18662;

    // 0x181631b41: mov rax, qword ptr [rbp - 0x80]
    rax = v14617;

    // 0x181631b45: mov rdi, rax
    rdi = v18702;

    // 0x181631b68: mov r8, rdi
    r8 = v18726;

    // 0x181631b7f: imul rdi, r15
    rdi = v18756;

    // 0x181631b90: mov r11, qword ptr [rbp - 0x170]
    r11 = v14734;

    // 0x181631b9b: mov rdi, r8
    rdi = v18741;

    // 0x181631ba1: sub rdi, rdx
    rdi = v18786;

    // 0x181631bab: add r9, rdx
    r9 = v18810;

    // 0x181631bae: imul rcx, r13
    rcx = v18802;

    // 0x181631bd8: mov r12, rsi
    r12 = v17865;

    // 0x181631be1: xor r14, qword ptr [rbp - 0x158]
    r14 = t111;

    // 0x181631bef: shr r14, cl
    r14 = t112;

    // 0x181631bfc: mov rax, qword ptr [rbp - 0x140]
    rax = v14444;

    // 0x181631c03: mov rdi, rax
    rdi = v18914;

    // 0x181631c0d: mov rcx, rdi
    rcx = v18925;

    // 0x181631c14: mov r8, rdi
    r8 = v18925;

    // 0x181631c2c: mov rbx, r8
    rbx = v18965;

    // 0x181631c3d: mov r8, rax
    r8 = v18914;

    // 0x181631c47: mov rcx, r8
    rcx = v18996;

    // 0x181631c4e: mov rdx, r8
    rdx = v18996;

    // 0x181631c65: mov r10, rax
    r10 = v18914;

    // 0x181631c6f: mov rcx, r10
    rcx = v19043;

    // 0x181631c76: mov r8, r10
    r8 = v19043;

    // 0x181631c98: mov r9, rax
    r9 = v18914;

    // 0x181631ca2: mov rcx, r9
    rcx = v19105;

    // 0x181631ca9: mov r10, r9
    r10 = v19105;

    // 0x181631cd7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18674;

    // 0x181631cdb: mov rdi, r13
    rdi = v18483;

    // 0x181631cde: imul rsi, r13
    rsi = v19170;

    // 0x181631cf6: mov r13, qword ptr [rbp - 0x18]
    r13 = v17845;

    // 0x181631d13: mov rsi, qword ptr [rbp - 0x30]
    rsi = v18597;

    // 0x181631d1b: sub rsi, r14
    rsi = t113;

    // 0x181631d1e: imul rsi, rdi
    rsi = v19255;

    // 0x181631d22: mov r13, rdi
    r13 = v19172;

    // 0x181631d25: add rsi, r14
    rsi = t114;

    // 0x181631d52: mov r9, rax
    r9 = v18914;

    // 0x181631d5c: mov rcx, r9
    rcx = v19329;

    // 0x181631d63: mov r10, r9
    r10 = v19329;

    // 0x181631d8b: mov r10, r8
    r10 = v19393;

    // 0x181631d98: mov r9, rax
    r9 = v18914;

    // 0x181631da2: mov rcx, r9
    rcx = v19408;

    // 0x181631da9: mov rax, r9
    rax = v19408;

    // 0x181631dce: mov rcx, rax
    rcx = v19466;

    // 0x181631dd1: sub rcx, rdi
    rcx = v19484;

    // 0x181631deb: mov r8, qword ptr [rbp - 0x68]
    r8 = v17913;

    // 0x181631df6: mov rcx, r8
    rcx = v19515;

    // 0x181631dfd: mov r9, r8
    r9 = v19515;

    // 0x181631e0b: add r15, rdi
    r15 = v19298;

    // 0x181631e2d: sub rax, r15
    rax = v19594;

    // 0x181631e30: mov rdx, rax
    rdx = v19596;

    // 0x181631e33: imul rdx, rcx
    rdx = v19604;

    // 0x181631e37: sub r9, r15
    r9 = v19567;

    // 0x181631e54: mov r14, qword ptr [rbp - 0xe0]
    r14 = v15663;

    // 0x181631e5b: mov r8, r14
    r8 = v19638;

    // 0x181631e65: mov rcx, r8
    rcx = v19649;

    // 0x181631e6c: mov r9, r8
    r9 = v19649;

    // 0x181631e73: shr r9, cl
    r9 = v19664;

    // 0x181631e83: mov rbx, r14
    rbx = v19638;

    // 0x181631e8d: mov rcx, rbx
    rcx = v19696;

    // 0x181631e94: mov r8, rbx
    r8 = v19696;

    // 0x181631eb6: mov r11, r14
    r11 = v19638;

    // 0x181631ec0: mov rcx, r11
    rcx = v19758;

    // 0x181631ec7: mov rbx, r11
    rbx = v19758;

    // 0x181631ef5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v18614;

    // 0x181631f04: mov rsi, qword ptr [rbp - 0x88]
    rsi = v15314;

    // 0x181631f19: sub rax, rdi
    rax = v19869;

    // 0x181631f30: mov r10, r14
    r10 = v19638;

    // 0x181631f3a: mov rcx, r10
    rcx = v19909;

    // 0x181631f41: mov r11, r10
    r11 = v19909;

    // 0x181631f6c: mov r10, r9
    r10 = v19980;

    // 0x181631f79: mov r11, r14
    r11 = v19638;

    // 0x181631f83: mov rcx, r11
    rcx = v19995;

    // 0x181631f8a: mov rsi, r11
    rsi = v19995;

    // 0x181631fb2: mov rcx, rsi
    rcx = v20055;

    // 0x181631fb5: sub rcx, r15
    rcx = v20073;

    // 0x181631fbb: sub rcx, rdi
    rcx = v20083;

    // 0x181631fbe: sub rcx, rax
    rcx = v20091;

    // 0x181631fce: add r15, qword ptr [rbp - 0x260]
    r15 = v14022;

    // 0x181631fd8: add r15, rdi
    r15 = v20125;

    // 0x181631fdb: add r15, rax
    r15 = v20133;

    // 0x181631fe8: mov r9, qword ptr [rbp - 0x68]
    r9 = v17913;

    // 0x181631fec: mov rdx, r9
    rdx = v20151;

    // 0x181631ff6: mov rcx, rdx
    rcx = v20162;

    // 0x181631ffd: mov rdi, rdx
    rdi = v20162;

    // 0x181632013: mov rdi, r9
    rdi = v20151;

    // 0x18163201d: mov rcx, rdi
    rcx = v20209;

    // 0x181632020: mov r9, rdi
    r9 = v20209;

    // 0x181632042: mov rax, qword ptr [rbp - 0x100]
    rax = v15657;

    // 0x181632055: mov rax, qword ptr [rbp - 0x108]
    rax = v15946;

    // 0x18163205e: mov r9, rax
    r9 = v20307;

    // 0x181632081: add r15, r8
    r15 = v20141;

    // 0x1816320b6: mov r11, rsi
    r11 = v20432;

    // 0x1816320be: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v16181;

    // 0x1816320c8: mov r10, rax
    r10 = v20454;

    // 0x1816320ff: mov rax, r11
    rax = v20436;

    // 0x18163211d: mov rbx, r12
    rbx = v20477;

    // 0x18163212d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v16044;

    // 0x181632137: mov r12, r9
    r12 = v20314;

    // 0x1816321c7: mov r13, qword ptr [rbp - 0x270]
    r13 = v20458;

    // 0x181632289: mov rax, qword ptr [rbp - 0x98]
    rax = v18364;

    // 0x181632290: mov rdi, qword ptr [rbp - 0x188]
    rdi = v18489;

    // 0x1816322a4: mov rax, qword ptr [rbp - 0xb8]
    rax = v18504;

    // 0x1816322de: mov rax, qword ptr [rbp - 0xe0]
    rax = v20436;

    // 0x1816322e5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v20605;

    // 0x1816322f7: mov r12, r13
    r12 = v20830;

    // 0x181632338: mov r8, qword ptr [rbp - 0x48]
    r8 = v15747;

    // 0x18163236f: mov r14, qword ptr [rbp - 0x28]
    r14 = v20694;

    // 0x181632394: mov rcx, qword ptr [rbp - 0x298]
    rcx = v19191;

    // 0x18163239b: mov r12, qword ptr [rbp - 0x290]
    r12 = v19227;

    // 0x1816323cd: mov rax, qword ptr [rbp - 0x38]
    rax = v19174;

    // 0x18163243a: mov r10, qword ptr [rbp - 0x80]
    r10 = v20462;

    // 0x18163246f: mov rcx, r10
    rcx = v21652;

    // 0x181632483: mov rsi, qword ptr [rbp - 0x140]
    rsi = v20605;

    // 0x18163248d: mov rax, qword ptr [rbp - 0xd8]
    rax = v20860;

    // 0x18163249b: mov rax, r14
    rax = v21577;

    // 0x1816324b1: mov r14, rcx
    r14 = v21776;

    // 0x1816324b9: mov r9, qword ptr [rbp - 0x40]
    r9 = v21326;

    // 0x1816324c4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v20929;

    // 0x1816324ce: mov r8, qword ptr [rbp - 0x280]
    r8 = v21002;

    // 0x1816325b5: mov r13, qword ptr [rbp - 0x70]
    r13 = v19856;

    // 0x1816325c1: or rax, qword ptr [rbp - 0x88]
    rax = v22230;

    // 0x1816325cf: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v14203;

    // 0x1816325d6: sub r8, r15
    r8 = t115;

    // 0x1816325d9: imul r8, rax
    r8 = v22252;

    // 0x1816325dd: add r8, r15
    r8 = t116;

    // 0x1816325e5: mov rdx, qword ptr [rbp - 0x230]
    rdx = v15667;

    // 0x1816325f0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v18573;

    // 0x1816325fd: mov rsi, r9
    rsi = v22285;

    // 0x181632600: mov r10, r9
    r10 = v22285;

    // 0x18163260a: mov r9, rdx
    r9 = v22307;

    // 0x18163261e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v18830;

    // 0x181632625: mov rbx, qword ptr [rbp - 0x190]
    rbx = v19269;

    // 0x181632650: mov rdi, qword ptr [rbp - 0x288]
    rdi = v20366;

    // 0x181632663: mov r15, qword ptr [rbp - 0x238]
    r15 = v13126;

    // 0x18163267a: sete bl
    rbx = t117;

    // 0x181632698: or rcx, rax
    rcx = v22472;

    // 0x1816326a5: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v14035;

    // 0x1816326bc: xor r8, qword ptr [rbp - 0x158]
    r8 = t118;

    // 0x1816326c3: mov rax, qword ptr [rbp - 0x1b8]
    rax = v19466;

    // 0x181632706: mov rax, qword ptr [rbp - 0x258]
    rax = v14346;

    // 0x181632719: mov rax, qword ptr [rbp - 0x170]
    rax = v14734;

    // 0x181632720: mov r9, rax
    r9 = v22594;

    // 0x181632731: sub rsi, r9
    rsi = v22613;

    // 0x181632734: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v19437;

    // 0x18163276a: add r9, rsi
    r9 = v22678;

    // 0x181632775: or r12, rax
    r12 = v22594;

    // 0x181632778: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v14216;

    // 0x181632782: mov rax, rdx
    rax = v22712;

    // 0x181632785: mov rsi, rdx
    rsi = v22712;

    // 0x18163278c: add rcx, rax
    rcx = v22488;

    // 0x181632797: mov rdi, qword ptr [rbp - 0x240]
    rdi = v15968;

    // 0x1816327c1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19576;

    // 0x1816327c5: imul rdx, rbx
    rdx = v22774;

    // 0x1816327c9: add rax, rdx
    rax = v22784;

    // 0x1816327cf: sub r8, rcx
    r8 = t119;

    // 0x1816327d9: sub r8, rdx
    r8 = t120;

    // 0x1816327df: mov r14, qword ptr [rbp - 0x60]
    r14 = v19825;

    // 0x1816327e7: add rax, r8
    rax = v22820;

    // 0x1816327ea: mov rcx, rsi
    rcx = v22796;

    // 0x1816327ed: sub rcx, r8
    rcx = v22852;

    // 0x1816327f0: sub rdi, r8
    rdi = v22830;

    // 0x1816327f3: imul rcx, r13
    rcx = v22854;

    // 0x1816327fd: mov r9, qword ptr [rbp - 0x88]
    r9 = v20026;

    // 0x181632808: add rdi, rax
    rdi = v22874;

    // 0x18163280b: mov r10, r15
    r10 = v22413;

    // 0x181632812: mov rsi, qword ptr [rbp - 0x248]
    rsi = v14242;

    // 0x181632819: mov rdx, qword ptr [rbp - 0x30]
    rdx = v18597;

    // 0x181632820: mov rax, r12
    rax = v22703;

    // 0x181632823: or rax, rbx
    rax = v22782;

    // 0x181632826: imul rax, rsi
    rax = v22921;

    // 0x18163282a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v15483;

    // 0x18163283e: add rax, rcx
    rax = v22938;

    // 0x181632844: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v15535;

    // 0x18163284e: lea rax, [rdx + rcx]
    rax = v22964;

    // 0x181632852: sub rdi, rcx
    rdi = v22990;

    // 0x181632859: add rax, rsi
    rax = v22998;

    // 0x18163285c: sub rdi, rsi
    rdi = v23000;

    // 0x181632863: mov r15, r9
    r15 = v22890;

    // 0x181632866: add rdi, rax
    rdi = v23012;

    // 0x181632869: mov r9, r10
    r9 = v22904;

    // 0x181632870: mov rax, qword ptr [rbp - 0x2d0]
    rax = v14834;

    // 0x181632877: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v17898;

    // 0x181632894: mov rsi, qword ptr [rbp - 0x160]
    rsi = v14255;

    // 0x18163289b: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v15272;

    // 0x1816328a5: mov r10, r12
    r10 = v22703;

    // 0x1816328a8: mov rax, r12
    rax = v22703;

    // 0x1816328af: add rdi, rax
    rdi = v23083;

    // 0x1816328b5: imul rcx, rbx
    rcx = v23109;

    // 0x1816328b9: mov r12, rbx
    r12 = v22782;

    // 0x1816328bc: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v18726;

    // 0x1816328c9: mov rbx, rdx
    rbx = v23133;

    // 0x1816328d9: add rax, rcx
    rax = v23117;

    // 0x1816328df: mov rax, r8
    rax = v23057;

    // 0x1816328ef: sub rsi, rdx
    rsi = v23161;

    // 0x1816328f2: sub rax, rdx
    rax = v23179;

    // 0x1816328f5: add rcx, rdx
    rcx = v23187;

    // 0x1816328f8: imul rsi, r13
    rsi = v23199;

    // 0x181632906: add rcx, rax
    rcx = v23235;

    // 0x18163291a: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14035;

    // 0x181632924: mov rsi, qword ptr [rbp - 0x250]
    rsi = v14268;

    // 0x18163292b: sub rax, rsi
    rax = v23270;

    // 0x18163293b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v20253;

    // 0x181632961: imul rax, qword ptr [rbp - 0x2c0]
    rax = v23321;

    // 0x18163297b: add rsi, rcx
    rsi = v23327;

    // 0x18163297e: sub r8, rsi
    r8 = v23314;

    // 0x181632985: sub rax, rsi
    rax = v23323;

    // 0x181632988: add rsi, r8
    rsi = v23353;

    // 0x18163298b: sub rax, r8
    rax = v23357;

    // 0x18163298e: add r8, rcx
    r8 = v23327;

    // 0x181632991: sub rdx, r8
    rdx = v23333;

    // 0x181632994: imul rax, r13
    rax = v23373;

    // 0x181632998: add rsi, rax
    rsi = v23397;

    // 0x1816329a2: add rdx, rsi
    rdx = v23401;

    // 0x1816329de: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v18887;

    // 0x1816329e5: and rcx, rsi
    rcx = t121;

    // 0x1816329e8: mov rax, qword ptr [rbp - 0x168]
    rax = v14307;

    // 0x1816329ef: sub rax, rcx
    rax = t122;

    // 0x1816329f6: mov r9, r10
    r9 = v23093;

    // 0x1816329f9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v15483;

    // 0x181632a00: sub rdi, rcx
    rdi = t123;

    // 0x181632a03: lea r15, [rax + rcx]
    r15 = v23464;

    // 0x181632a16: mov r10, qword ptr [rbp - 0xa8]
    r10 = v22749;

    // 0x181632a20: mov rcx, rdi
    rcx = v23489;

    // 0x181632a23: sub rcx, rax
    rcx = v23536;

    // 0x181632a34: sub r8, r15
    r8 = t124;

    // 0x181632a37: mov rdi, r8
    rdi = v23552;

    // 0x181632a3a: imul rdi, r12
    rdi = v23560;

    // 0x181632a3e: sub rcx, rdi
    rcx = t125;

    // 0x181632a4c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v22598;

    // 0x181632a53: mov r15, qword ptr [rbp - 0x48]
    r15 = v22631;

    // 0x181632a62: mov rcx, qword ptr [rbp - 0x58]
    rcx = v22581;

    // 0x181632a66: sub rcx, rbx
    rcx = v23606;

    // 0x181632a6d: mov rbx, rcx
    rbx = v23608;

    // 0x181632a70: imul rbx, r12
    rbx = v23627;

    // 0x181632a74: mov rax, qword ptr [rbp - 0x30]
    rax = v18597;

    // 0x181632a7b: sub rax, r10
    rax = v23635;

    // 0x181632a7e: sub rax, r15
    rax = v23643;

    // 0x181632a8c: mov rax, qword ptr [rbp - 0x178]
    rax = v14372;

    // 0x181632a93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18905;

    // 0x181632a97: sub rax, rcx
    rax = t126;

    // 0x181632aac: add rcx, r9
    rcx = v23684;

    // 0x181632ab3: sub r13, rcx
    r13 = t127;

    // 0x181632ab6: imul r13, r12
    r13 = v23739;

    // 0x181632aba: mov rax, qword ptr [rbp - 0x98]
    rax = v18364;

    // 0x181632ac1: sub rax, rcx
    rax = t128;

    // 0x181632ac4: sub rax, r13
    rax = t129;

    // 0x181632ad2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v22663;

    // 0x181632ad9: sub rcx, qword ptr [rbp - 0x40]
    rcx = v23784;

    // 0x181632ae7: add rax, rcx
    rax = v23794;

    // 0x181632aea: imul rax, r12
    rax = v23796;

    // 0x181632b14: mov rax, qword ptr [rbp - 0x2e0]
    rax = v14281;

    // 0x181632b3b: add r14, rax
    r14 = v23863;

    // 0x181632b3e: sub rdx, rax
    rdx = t130;

    // 0x181632b41: imul rax, r15
    rax = t131;

    // 0x181632b45: add rdx, rcx
    rdx = v23889;

    // 0x181632b48: add rax, rcx
    rax = v23897;

    // 0x181632b4b: mov r15, qword ptr [rbp - 0x70]
    r15 = v19856;

    // 0x181632b4f: imul rdx, r15
    rdx = v23901;

    // 0x181632b53: add r14, rdx
    r14 = t132;

    // 0x181632b56: sub rax, rdx
    rax = t133;

    // 0x181632b59: mov r12, qword ptr [rbp - 0x88]
    r12 = v20026;

    // 0x181632b64: add rax, r14
    rax = v23923;

    // 0x181632b67: mov r14, qword ptr [rbp - 0x238]
    r14 = v13126;

    // 0x181632b75: mov rcx, qword ptr [rbp - 0x80]
    rcx = v21776;

    // 0x181632b7f: mov rax, qword ptr [rbp - 0x2e8]
    rax = v14294;

    // 0x181632b86: sub rax, rcx
    rax = v23983;

    // 0x181632b89: mov r10, qword ptr [rbp - 0xf8]
    r10 = v22232;

    // 0x181632b90: imul rax, r10
    rax = v23985;

    // 0x181632b94: add rax, rcx
    rax = v23995;

    // 0x181632b9e: mov r9, qword ptr [rbp - 0x110]
    r9 = v23574;

    // 0x181632ba5: lea rax, [rdi + r9]
    rax = v23562;

    // 0x181632ba9: sub r8, rax
    r8 = t134;

    // 0x181632bac: mov rdx, qword ptr [rbp - 0x160]
    rdx = v23497;

    // 0x181632bb3: add rax, rdx
    rax = t135;

    // 0x181632bb6: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15946;

    // 0x181632bbd: sub rcx, rdx
    rcx = t136;

    // 0x181632bc0: sub rcx, rdi
    rcx = t137;

    // 0x181632bc3: sub rcx, r9
    rcx = v24050;

    // 0x181632bc6: imul r8, r15
    r8 = v24022;

    // 0x181632bca: add rax, r8
    rax = t138;

    // 0x181632bcd: sub rcx, r8
    rcx = t139;

    // 0x181632bd4: add rcx, rax
    rcx = v24070;

    // 0x181632bde: mov rax, qword ptr [rbp - 0x2f0]
    rax = v14320;

    // 0x181632be5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v15657;

    // 0x181632bec: sub rax, rcx
    rax = v24109;

    // 0x181632bef: imul rax, r10
    rax = v24113;

    // 0x181632bf3: add rax, rcx
    rax = v24121;

    // 0x181632c04: sub r11, qword ptr [rbp - 0xb0]
    r11 = v24144;

    // 0x181632c0b: sub r11, qword ptr [rbp - 0x48]
    r11 = v24152;

    // 0x181632c0f: add rsi, qword ptr [rbp - 0x168]
    rsi = v23448;

    // 0x181632c16: mov rax, qword ptr [rbp - 0x58]
    rax = v23608;

    // 0x181632c1a: sub rax, rbx
    rax = 0x0;

    // 0x181632c1d: sub r11, rbx
    r11 = 0xb0bc9d05e9bedee0;

    // 0x181632c20: add rsi, rbx
    rsi = 0x4f43e2f916611170;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t147;
    *(uint8_t*)0x7fff001fee7e = t148;
    *(uint8_t*)0x7fff001fee7d = t149;
    *(uint8_t*)0x7fff001fee7c = t150;
    *(uint8_t*)0x7fff001fee7b = t151;
    *(uint8_t*)0x7fff001fee7a = t152;
    *(uint8_t*)0x7fff001fee79 = t153;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t154;
    *(uint8_t*)0x7fff001fee26 = t155;
    *(uint8_t*)0x7fff001fee25 = t156;
    *(uint8_t*)0x7fff001fee24 = t157;
    *(uint8_t*)0x7fff001fee23 = t158;
    *(uint8_t*)0x7fff001fee22 = t159;
    *(uint8_t*)0x7fff001fee21 = t160;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t161;
    *(uint8_t*)0x7fff001feebe = t162;
    *(uint8_t*)0x7fff001feebd = t163;
    *(uint8_t*)0x7fff001feebc = t164;
    *(uint8_t*)0x7fff001feebb = t165;
    *(uint8_t*)0x7fff001feeba = t166;
    *(uint8_t*)0x7fff001feeb9 = t167;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t168;
    *(uint8_t*)0x7fff001feec6 = t169;
    *(uint8_t*)0x7fff001feec5 = t170;
    *(uint8_t*)0x7fff001feec4 = t171;
    *(uint8_t*)0x7fff001feec3 = t172;
    *(uint8_t*)0x7fff001feec2 = t173;
    *(uint8_t*)0x7fff001feec1 = t174;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t175;
    *(uint8_t*)0x7fff001feee6 = t176;
    *(uint8_t*)0x7fff001feee5 = t177;
    *(uint8_t*)0x7fff001feee4 = t178;
    *(uint8_t*)0x7fff001feee3 = t179;
    *(uint8_t*)0x7fff001feee2 = t180;
    *(uint8_t*)0x7fff001feee1 = t181;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t182;
    *(uint8_t*)0x7fff001feefe = t183;
    *(uint8_t*)0x7fff001feefd = t184;
    *(uint8_t*)0x7fff001feefc = t185;
    *(uint8_t*)0x7fff001feefb = t186;
    *(uint8_t*)0x7fff001feefa = t187;
    *(uint8_t*)0x7fff001feef9 = t188;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t189;
    *(uint8_t*)0x7fff001fef0e = t190;
    *(uint8_t*)0x7fff001fef0d = t191;
    *(uint8_t*)0x7fff001fef0c = t192;
    *(uint8_t*)0x7fff001fef0b = t193;
    *(uint8_t*)0x7fff001fef0a = t194;
    *(uint8_t*)0x7fff001fef09 = t195;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t196;
    *(uint8_t*)0x7fff001fef36 = t197;
    *(uint8_t*)0x7fff001fef35 = t198;
    *(uint8_t*)0x7fff001fef34 = t199;
    *(uint8_t*)0x7fff001fef33 = t200;
    *(uint8_t*)0x7fff001fef32 = t201;
    *(uint8_t*)0x7fff001fef31 = t202;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t210;
    *(uint8_t*)0x7fff001fef7e = t211;
    *(uint8_t*)0x7fff001fef7d = t212;
    *(uint8_t*)0x7fff001fef7c = t213;
    *(uint8_t*)0x7fff001fef7b = t214;
    *(uint8_t*)0x7fff001fef7a = t215;
    *(uint8_t*)0x7fff001fef79 = t216;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t217;
    *(uint8_t*)0x7fff001fefbe = t218;
    *(uint8_t*)0x7fff001fefbd = t219;
    *(uint8_t*)0x7fff001fefbc = t220;
    *(uint8_t*)0x7fff001fefbb = t221;
    *(uint8_t*)0x7fff001fefba = t222;
    *(uint8_t*)0x7fff001fefb9 = t223;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bbad9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810fae1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810fae30: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808869c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808869d8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1808869e4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1808869ed: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t231;
    *(uint8_t*)0x7fff001fee06 = t232;
    *(uint8_t*)0x7fff001fee05 = t233;
    *(uint8_t*)0x7fff001fee04 = t234;
    *(uint8_t*)0x7fff001fee03 = t235;
    *(uint8_t*)0x7fff001fee02 = t236;
    *(uint8_t*)0x7fff001fee01 = t237;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1808869f6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x180886a05: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x180886a1b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x53287bed1e044813;

    // 0x180886a2e: cmp r12, rax
    *(bytes<0>*)<sym> = 0x53287bed1e044814;

    // 0x180886a5e: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x180886a66: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t238;
    *(uint8_t*)0x7fff001fedfe = t239;
    *(uint8_t*)0x7fff001fedfd = t240;
    *(uint8_t*)0x7fff001fedfc = t241;
    *(uint8_t*)0x7fff001fedfb = t242;
    *(uint8_t*)0x7fff001fedfa = t243;
    *(uint8_t*)0x7fff001fedf9 = t244;
    *(uint64_t*)0x7fff001fedf8 = v2944;

    // 0x180886a75: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t245;
    *(uint8_t*)0x7fff001fedae = t246;
    *(uint8_t*)0x7fff001fedad = t247;
    *(uint8_t*)0x7fff001fedac = t248;
    *(uint8_t*)0x7fff001fedab = t249;
    *(uint8_t*)0x7fff001fedaa = t250;
    *(uint8_t*)0x7fff001feda9 = t251;
    *(uint64_t*)0x7fff001feda8 = v2961;

    // 0x180886a83: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x180886aa6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t252;
    *(uint8_t*)0x7fff001fed5e = t253;
    *(uint8_t*)0x7fff001fed5d = t254;
    *(uint8_t*)0x7fff001fed5c = t255;
    *(uint8_t*)0x7fff001fed5b = t256;
    *(uint8_t*)0x7fff001fed5a = t257;
    *(uint8_t*)0x7fff001fed59 = t258;
    *(uint64_t*)0x7fff001fed58 = v2993;

    // 0x180886ab4: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t259;
    *(uint8_t*)0x7fff001fedb6 = t260;
    *(uint8_t*)0x7fff001fedb5 = t261;
    *(uint8_t*)0x7fff001fedb4 = t262;
    *(uint8_t*)0x7fff001fedb3 = t263;
    *(uint8_t*)0x7fff001fedb2 = t264;
    *(uint8_t*)0x7fff001fedb1 = t265;
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x180886abf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3019;

    // 0x180886ad1: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3034;

    // 0x180886ad8: mov qword ptr [r8 + r11], r9
    *(uint8_t*)0x7fff001fed47 = t266;
    *(uint8_t*)0x7fff001fed46 = t267;
    *(uint8_t*)0x7fff001fed45 = t268;
    *(uint8_t*)0x7fff001fed44 = t269;
    *(uint8_t*)0x7fff001fed43 = t270;
    *(uint8_t*)0x7fff001fed42 = t271;
    *(uint8_t*)0x7fff001fed41 = t272;
    *(uint64_t*)0x7fff001fed40 = v2987;

    // 0x180886afd: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7fff001fed47 = t273;
    *(uint8_t*)0x7fff001fed46 = t274;
    *(uint8_t*)0x7fff001fed45 = t275;
    *(uint8_t*)0x7fff001fed44 = t276;
    *(uint8_t*)0x7fff001fed43 = t277;
    *(uint8_t*)0x7fff001fed42 = t278;
    *(uint8_t*)0x7fff001fed41 = t279;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x180886b22: mov qword ptr [r9 + r11], rbx
    *(uint8_t*)0x7fff001fed47 = t259;
    *(uint8_t*)0x7fff001fed46 = t260;
    *(uint8_t*)0x7fff001fed45 = t261;
    *(uint8_t*)0x7fff001fed44 = t262;
    *(uint8_t*)0x7fff001fed43 = t263;
    *(uint8_t*)0x7fff001fed42 = t264;
    *(uint8_t*)0x7fff001fed41 = t265;
    *(uint64_t*)0x7fff001fed40 = v3006;

    // 0x180886b47: mov qword ptr [r9 + r11], rdx
    *(uint8_t*)0x7fff001fed47 = t224;
    *(uint8_t*)0x7fff001fed46 = t225;
    *(uint8_t*)0x7fff001fed45 = t226;
    *(uint8_t*)0x7fff001fed44 = t227;
    *(uint8_t*)0x7fff001fed43 = t228;
    *(uint8_t*)0x7fff001fed42 = t229;
    *(uint8_t*)0x7fff001fed41 = t230;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x180886b6c: mov qword ptr [r9 + r11], rdi
    *(uint8_t*)0x7fff001fed47 = t280;
    *(uint8_t*)0x7fff001fed46 = t281;
    *(uint8_t*)0x7fff001fed45 = t282;
    *(uint8_t*)0x7fff001fed44 = t283;
    *(uint8_t*)0x7fff001fed43 = t284;
    *(uint8_t*)0x7fff001fed42 = t285;
    *(uint8_t*)0x7fff001fed41 = t286;
    *(uint64_t*)0x7fff001fed40 = v3032;

    // 0x180886b91: mov qword ptr [r8 + r11], r14
    *(uint8_t*)0x7fff001fed47 = t252;
    *(uint8_t*)0x7fff001fed46 = t253;
    *(uint8_t*)0x7fff001fed45 = t254;
    *(uint8_t*)0x7fff001fed44 = t255;
    *(uint8_t*)0x7fff001fed43 = t256;
    *(uint8_t*)0x7fff001fed42 = t257;
    *(uint8_t*)0x7fff001fed41 = t258;
    *(uint64_t*)0x7fff001fed40 = v2993;

    // 0x180886c4d: mov qword ptr [r10 + r11], rsi
    *(uint8_t*)0x7fff001fed47 = t287;
    *(uint8_t*)0x7fff001fed46 = t288;
    *(uint8_t*)0x7fff001fed45 = t289;
    *(uint8_t*)0x7fff001fed44 = t290;
    *(uint8_t*)0x7fff001fed43 = t291;
    *(uint8_t*)0x7fff001fed42 = t292;
    *(uint8_t*)0x7fff001fed41 = t293;
    *(uint64_t*)0x7fff001fed40 = v2991;

    // 0x180886c76: mov qword ptr [r9 + r11], rax
    *(uint8_t*)0x7fff001fed47 = t294;
    *(uint8_t*)0x7fff001fed46 = t295;
    *(uint8_t*)0x7fff001fed45 = t296;
    *(uint8_t*)0x7fff001fed44 = t297;
    *(uint8_t*)0x7fff001fed43 = t298;
    *(uint8_t*)0x7fff001fed42 = t299;
    *(uint8_t*)0x7fff001fed41 = t300;
    *(uint64_t*)0x7fff001fed40 = v3475;

    // 0x180886c9f: mov r9d, r13d
    *(bytes<0>*)<sym> = t301;

    // 0x180886ca2: and r9d, 0xfffff
    *(bytes<0>*)<sym> = t302;

    // 0x180886cad: mov r10d, r13d
    *(bytes<0>*)<sym> = t301;

    // 0x180886cb0: and r10d, 0x7f00000
    *(bytes<0>*)<sym> = t303;

    // 0x180886cd2: cmp r9, r10
    *(bytes<0>*)<sym> = t304;

    // 0x180886cdd: add r13d, r14d
    *(bytes<0>*)<sym> = t305;

    // 0x180886d18: mov eax, edi
    *(bytes<0>*)<sym> = t306;

    // 0x180886d1a: and eax, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x180886d1d: cmp r14, r10
    *(bytes<0>*)<sym> = t308;

    // 0x180886d20: adc edi, r9d
    *(bytes<0>*)<sym> = t309;

    // 0x180886d26: cmp r14, rbx
    *(bytes<0>*)<sym> = t310;

    // 0x180886d29: sbb edi, eax
    *(bytes<0>*)<sym> = t311;

    // 0x180886d32: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fed47 = t312;
    *(uint8_t*)0x7fff001fed46 = t313;
    *(uint8_t*)0x7fff001fed45 = t314;
    *(uint8_t*)0x7fff001fed44 = t315;
    *(uint8_t*)0x7fff001fed43 = t316;
    *(uint8_t*)0x7fff001fed42 = t317;
    *(uint8_t*)0x7fff001fed41 = t318;
    *(uint64_t*)0x7fff001fed40 = v3734;

    // 0x180886d74: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x180886d7c: mov qword ptr [rax + r11], rdx
    *(uint64_t*)0x7fff001fed40 = v3790;

    // 0x180886dab: mov qword ptr [rax + r11], rsi
    *(uint64_t*)0x7fff001fed40 = v3771;

    // 0x180886db9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2620fcb9ed4573b;

    // 0x180886dcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2620fcb9ed4573c;

    // 0x180886e03: cmp r12, rax
    *(bytes<0>*)<sym> = 0x62022907a6212d0c;

    // 0x180886e09: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3975;

    // 0x180886ed0: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4214;

    // 0x180886ef9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4265;

    // 0x180886f41: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4352;

    // 0x180886f88: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4e571a325e39937a;

    // 0x180886f92: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4458;

    // 0x180886fa6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4475;

    // 0x180887068: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4703;

    // 0x1808870b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x31e77706c789c802;

    // 0x1808870e9: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4857;

    // 0x180887211: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5213;

    // 0x180887229: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5241;

    // 0x18088725c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t319;
    *(uint8_t*)0x7fff001fed6e = t320;
    *(uint8_t*)0x7fff001fed6d = t321;
    *(uint8_t*)0x7fff001fed6c = t322;
    *(uint8_t*)0x7fff001fed6b = t323;
    *(uint8_t*)0x7fff001fed6a = t324;
    *(uint8_t*)0x7fff001fed69 = t325;
    *(uint64_t*)0x7fff001fed68 = v5312;

    // 0x180887321: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x180887350: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5602;

    // 0x18088736b: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v4456;

    // 0x1808873a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa6b2a235f062a992;

    // 0x1808873e6: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v5780;

    // 0x18088742d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5874;

    // 0x18088746b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5868;

    // 0x180887476: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5971;

    // 0x18088749e: mov qword ptr [r8], r9
    *(uint64_t*)0x7fff001fee40 = v5882;

    // 0x1808874a1: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v6005;

    // 0x1808874db: mov qword ptr [r8 + 0x38], rdx
    *(uint64_t*)0x7fff001fee78 = v6121;

    // 0x180887569: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v6282;

    // 0x18088758e: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v6359;

    // 0x1808875c6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6432;

    // 0x1808875d7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6452;

    // 0x180887668: and edx, 0x3fcfdd
    *(bytes<0>*)<sym> = t340;

    // 0x18088766e: cmp r10, r14
    *(bytes<0>*)<sym> = t341;

    // 0x180887671: adc eax, 0
    *(bytes<0>*)<sym> = t342;

    // 0x180887677: cmp r10, r9
    *(bytes<0>*)<sym> = t343;

    // 0x18088767a: sbb eax, edx
    *(bytes<0>*)<sym> = t344;

    // 0x18088767f: add eax, 0x5fe7ee
    *(bytes<0>*)<sym> = t345;

    // 0x1808876b4: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t346;
    *(uint8_t*)0x7fff001feec6 = t347;
    *(uint8_t*)0x7fff001feec5 = t348;
    *(uint8_t*)0x7fff001feec4 = t349;
    *(uint8_t*)0x7fff001feec3 = t350;
    *(uint8_t*)0x7fff001feec2 = t351;
    *(uint8_t*)0x7fff001feec1 = t352;
    *(uint64_t*)0x7fff001feec0 = v6790;

    // 0x1808876e2: mov qword ptr [r14 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v6829;

    // 0x18088770c: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t353;
    *(uint8_t*)0x7fff001fef36 = t354;
    *(uint8_t*)0x7fff001fef35 = t355;
    *(uint8_t*)0x7fff001fef34 = t356;
    *(uint8_t*)0x7fff001fef33 = t357;
    *(uint8_t*)0x7fff001fef32 = t358;
    *(uint8_t*)0x7fff001fef31 = t359;
    *(uint64_t*)0x7fff001fef30 = v6860;

    // 0x18088773c: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
    *(uint64_t*)0x7fff001fef60 = v6920;

    // 0x1808877ce: mov qword ptr [r14 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v7117;

    // 0x1808877f8: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7152;

    // 0x18088785a: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7245;

    // 0x1803bccc4: call 0x180037850
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x1803bccc9;

    // 0x1803bccd1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x1803bccd6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v7504;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7582;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7635;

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
    *(uint64_t*)0x7fff001fee78 = v7510;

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
    *(uint64_t*)0x7fff001fee28 = v7649;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v7538;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7760;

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
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v7518;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
    *(uint64_t*)0x7fff001feec0 = v7520;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v7522;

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
    *(uint8_t*)0x7fff001feee7 = t395;
    *(uint8_t*)0x7fff001feee6 = t396;
    *(uint8_t*)0x7fff001feee5 = t397;
    *(uint8_t*)0x7fff001feee4 = t398;
    *(uint8_t*)0x7fff001feee3 = t399;
    *(uint8_t*)0x7fff001feee2 = t400;
    *(uint8_t*)0x7fff001feee1 = t401;
    *(uint64_t*)0x7fff001feee0 = v7526;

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
    *(uint8_t*)0x7fff001feeff = t402;
    *(uint8_t*)0x7fff001feefe = t403;
    *(uint8_t*)0x7fff001feefd = t404;
    *(uint8_t*)0x7fff001feefc = t405;
    *(uint8_t*)0x7fff001feefb = t406;
    *(uint8_t*)0x7fff001feefa = t407;
    *(uint8_t*)0x7fff001feef9 = t408;
    *(uint64_t*)0x7fff001feef8 = v7530;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7776;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7924;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t409;
    *(uint8_t*)0x7fff001fef0e = t410;
    *(uint8_t*)0x7fff001fef0d = t411;
    *(uint8_t*)0x7fff001fef0c = t412;
    *(uint8_t*)0x7fff001fef0b = t413;
    *(uint8_t*)0x7fff001fef0a = t414;
    *(uint8_t*)0x7fff001fef09 = t415;
    *(uint64_t*)0x7fff001fef08 = v7532;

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
    *(uint8_t*)0x7fff001fef37 = t416;
    *(uint8_t*)0x7fff001fef36 = t417;
    *(uint8_t*)0x7fff001fef35 = t418;
    *(uint8_t*)0x7fff001fef34 = t419;
    *(uint8_t*)0x7fff001fef33 = t420;
    *(uint8_t*)0x7fff001fef32 = t421;
    *(uint8_t*)0x7fff001fef31 = t422;
    *(uint64_t*)0x7fff001fef30 = v7773;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7540;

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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
    *(uint64_t*)0x7fff001fef60 = v7546;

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
    *(uint8_t*)0x7fff001fef7f = t430;
    *(uint8_t*)0x7fff001fef7e = t431;
    *(uint8_t*)0x7fff001fef7d = t432;
    *(uint8_t*)0x7fff001fef7c = t433;
    *(uint8_t*)0x7fff001fef7b = t434;
    *(uint8_t*)0x7fff001fef7a = t435;
    *(uint8_t*)0x7fff001fef79 = t436;
    *(uint64_t*)0x7fff001fef78 = v7550;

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
    *(uint64_t*)0x7fff001fefb0 = v7937;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t437;
    *(uint8_t*)0x7fff001fefbe = t438;
    *(uint8_t*)0x7fff001fefbd = t439;
    *(uint8_t*)0x7fff001fefbc = t440;
    *(uint8_t*)0x7fff001fefbb = t441;
    *(uint8_t*)0x7fff001fefba = t442;
    *(uint8_t*)0x7fff001fefb9 = t443;
    *(uint64_t*)0x7fff001fefb8 = v7560;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7564;

    // 0x1803bcce0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8203;

    // 0x180b00e28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8236;

    // 0x180b00e39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8257;

    // 0x1810cbe7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v7560;

    // 0x1810cbeaf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf56283ddde2cd6bb;

    // 0x1810cbec2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf56283ddde2cd6bc;

    // 0x1810cbec9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8362;

    // 0x1810cbed4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8318;

    // 0x1810cbedb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8388;

    // 0x1810cbedf: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8324;

    // 0x1810cbefd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8448;

    // 0x1810cbf0e: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v8469;

    // 0x1810cbf22: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v8489;

    // 0x1810cbf36: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7ca013b6ecdb358a;

    // 0x1810cbf49: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeaf5aadf727de9db;

    // 0x1810cbf59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeaf5aadf727de9dc;

    // 0x1810cbfde: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8623;

    // 0x1810cc011: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v8679;

    // 0x1810cc063: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc9b15614c0ddb1d;

    // 0x1810cc077: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8869;

    // 0x1810cc0fe: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8937;

    // 0x1810cc12a: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v8982;

    // 0x1810cc141: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v8525;

    // 0x1810cc18b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5a4e68efc914205;

    // 0x1810cc19d: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v9212;

    // 0x1810cc1b5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9250;

    // 0x1810cc1bc: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9268;

    // 0x1810cc209: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v9325;

    // 0x1810cc251: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t444;
    *(uint8_t*)0x7fff001fed7e = t445;
    *(uint8_t*)0x7fff001fed7d = t446;
    *(uint8_t*)0x7fff001fed7c = t447;
    *(uint8_t*)0x7fff001fed7b = t448;
    *(uint8_t*)0x7fff001fed7a = t449;
    *(uint8_t*)0x7fff001fed79 = t450;
    *(uint64_t*)0x7fff001fed78 = v9391;

    // 0x1810cc265: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v9408;

    // 0x1810cc27e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t451;
    *(uint8_t*)0x7fff001fed4e = t452;
    *(uint8_t*)0x7fff001fed4d = t453;
    *(uint8_t*)0x7fff001fed4c = t454;
    *(uint8_t*)0x7fff001fed4b = t455;
    *(uint8_t*)0x7fff001fed4a = t456;
    *(uint8_t*)0x7fff001fed49 = t457;
    *(uint64_t*)0x7fff001fed48 = v9436;

    // 0x1810cc28e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t458;
    *(uint8_t*)0x7fff001fed26 = t459;
    *(uint8_t*)0x7fff001fed25 = t460;
    *(uint8_t*)0x7fff001fed24 = t461;
    *(uint8_t*)0x7fff001fed23 = t462;
    *(uint8_t*)0x7fff001fed22 = t463;
    *(uint8_t*)0x7fff001fed21 = t464;
    *(uint64_t*)0x7fff001fed20 = v9454;

    // 0x1810cc299: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v9469;

    // 0x1810cc2a5: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9482;

    // 0x1810cc2b1: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v9495;

    // 0x1810cc2c0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v9508;

    // 0x1810cc2cf: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9521;

    // 0x1810cc2de: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t472;
    *(uint8_t*)0x7fff001fed2e = t473;
    *(uint8_t*)0x7fff001fed2d = t474;
    *(uint8_t*)0x7fff001fed2c = t475;
    *(uint8_t*)0x7fff001fed2b = t476;
    *(uint8_t*)0x7fff001fed2a = t477;
    *(uint8_t*)0x7fff001fed29 = t478;
    *(uint64_t*)0x7fff001fed28 = v9534;

    // 0x1810cc2ed: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t479;
    *(uint8_t*)0x7fff001fed36 = t480;
    *(uint8_t*)0x7fff001fed35 = t481;
    *(uint8_t*)0x7fff001fed34 = t482;
    *(uint8_t*)0x7fff001fed33 = t483;
    *(uint8_t*)0x7fff001fed32 = t484;
    *(uint8_t*)0x7fff001fed31 = t485;
    *(uint64_t*)0x7fff001fed30 = v9547;

    // 0x1810cc307: mov qword ptr [rbx + r14], r13
    *(uint64_t*)0x7fff001ff050 = v8489;

    // 0x1810cc30b: mov qword ptr [rbx + r14], rcx
    *(uint64_t*)0x7fff001ff050 = v9383;

    // 0x1810cc31c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8320;

    // 0x1810cc36f: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9693;

    // 0x1810cc3a3: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t490;
    *(uint8_t*)0x7fff001fed6a = t491;
    *(uint8_t*)0x7fff001fed69 = t492;
    *(uint64_t*)0x7fff001fed68 = v9749;

    // 0x1810cc3d9: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v8199;

    // 0x1810cc3f4: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffff868;

    // 0x1810cc3fc: cmp cx, si
    *(bytes<0>*)<sym> = 0x740;

    // 0x1810cc43b: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfffffbff;

    // 0x1810cc442: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x1810cc453: cmp di, dx
    *(bytes<0>*)<sym> = 0x7cb;

    // 0x1810cc493: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001ff053 = 0xf;
    *(uint8_t*)0x7fff001ff052 = 0xbf;
    *(uint8_t*)0x7fff001ff051 = 0x27;
    *(uint32_t*)0x7fff001ff050 = 0xfbf279c;

    // 0x1810cc506: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1810cc510: cmp cx, r8w
    *(bytes<0>*)<sym> = 0xfd8c;

    // 0x1810cc553: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810cc55f: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810cc578: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xffe1;

    // 0x1810cc5a6: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001ff057 = 0x23;
    *(uint8_t*)0x7fff001ff056 = 0x60;
    *(uint8_t*)0x7fff001ff055 = 0x2;
    *(uint8_t*)0x7fff001ff054 = 0xc5;
    *(uint32_t*)0x7fff001ff054 = 0x236002c5;

    // 0x1810cc5f0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc5f8: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc63f: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc647: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc659: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc696: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001ff05b = 0xda;
    *(uint8_t*)0x7fff001ff05a = 0x86;
    *(uint8_t*)0x7fff001ff059 = 0x4e;
    *(uint8_t*)0x7fff001ff058 = 0x3e;
    *(uint32_t*)0x7fff001ff058 = 0xda864e3e;

    // 0x1810cc6e8: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc6ef: cmp si, dx
    *(bytes<0>*)<sym> = 0x2ea;

    // 0x1810cc722: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc731: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810cc742: cmp di, bx
    *(bytes<0>*)<sym> = 0x299;

    // 0x1810cc759: mov dword ptr [r8 + r11], eax
    *(uint8_t*)0x7fff001ff05f = 0x84;
    *(uint8_t*)0x7fff001ff05e = 0x54;
    *(uint8_t*)0x7fff001ff05d = 0xca;
    *(uint8_t*)0x7fff001ff05c = 0xea;
    *(uint32_t*)0x7fff001ff05c = 0x8454caea;

    // 0x1810cc76e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11270;

    // 0x1810cc7a8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11336;

    // 0x1810cc83f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11503;

    // 0x1810cc851: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11518;

    // 0x1810cc97a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x897be2f7418f0948;

    // 0x1810cc98a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11882;

    // 0x1810cca43: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v12097;

    // 0x1810cca87: mov qword ptr [rdx + r15], rcx
    *(uint64_t*)0x7fff001fed08 = v12178;

    // 0x1810ccaa7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda97d9aa32abaf7b;

    // 0x1810ccb42: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12384;

    // 0x1810ccb57: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v12408;

    // 0x1810ccb6c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v12425;

    // 0x1810ccb90: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12468;

    // 0x1810ccb9a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2a = 0xc6;
    *(uint8_t*)0x7fff001fee29 = 0xb0;
    *(uint64_t*)0x7fff001fee28 = v12489;

    // 0x1810ccc93: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee23 = 0x75;
    *(uint8_t*)0x7fff001fee22 = 0xe1;
    *(uint8_t*)0x7fff001fee21 = 0x83;
    *(uint64_t*)0x7fff001fee20 = v12777;

    // 0x1810ccc9e: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fee40 = v12777;

    // 0x1810ccca8: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t493;
    *(uint8_t*)0x7fff001fee4e = t494;
    *(uint8_t*)0x7fff001fee4d = t495;
    *(uint8_t*)0x7fff001fee4c = t496;
    *(uint8_t*)0x7fff001fee4b = t497;
    *(uint8_t*)0x7fff001fee4a = t498;
    *(uint8_t*)0x7fff001fee49 = t499;
    *(uint64_t*)0x7fff001fee48 = v12809;

    // 0x1810cccca: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v12841;

    // 0x1810ccd05: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12896;

    // 0x1810ccd40: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v12585;

    // 0x1810ccd5b: mov qword ptr [r15 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v13000;

    // 0x1810ccdb8: mov qword ptr [r15 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v13118;

    // 0x1810cce17: mov qword ptr [r15 + 0x80], rsi
    *(uint64_t*)0x7fff001feec0 = v13224;

    // 0x1810cce79: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13341;

    // 0x1810cce84: mov qword ptr [r12 + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v13363;

    // 0x1810ccef6: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t500;
    *(uint8_t*)0x7fff001feee6 = t501;
    *(uint8_t*)0x7fff001feee5 = t502;
    *(uint8_t*)0x7fff001feee4 = t503;
    *(uint8_t*)0x7fff001feee3 = t504;
    *(uint8_t*)0x7fff001feee2 = t505;
    *(uint8_t*)0x7fff001feee1 = t506;
    *(uint64_t*)0x7fff001feee0 = v13462;

    // 0x1810ccf04: mov qword ptr [r12 + 0xc8], rbx
    *(uint64_t*)0x7fff001fef08 = v13485;

    // 0x1810ccf13: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v13504;

    // 0x1810ccf55: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x4f;
    *(uint8_t*)0x7fff001fefb6 = 0x43;
    *(uint8_t*)0x7fff001fefb5 = 0xe2;
    *(uint8_t*)0x7fff001fefb4 = 0xf9;
    *(uint8_t*)0x7fff001fefb3 = 0x16;
    *(uint8_t*)0x7fff001fefb2 = 0x61;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v13575;

    // 0x1810ccfd7: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x47;
    *(uint8_t*)0x7fff001fefd6 = 0xbb;
    *(uint8_t*)0x7fff001fefd5 = 0xf5;
    *(uint8_t*)0x7fff001fefd4 = 0xb6;
    *(uint8_t*)0x7fff001fefd3 = 0x36;
    *(uint8_t*)0x7fff001fefd2 = 0xeb;
    *(uint8_t*)0x7fff001fefd1 = 0x45;
    *(uint64_t*)0x7fff001fefd0 = v13723;

    // 0x1810cd01f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xee;
    *(uint8_t*)0x7fff001fefde = 0x9d;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0xd8;
    *(uint8_t*)0x7fff001fefdb = 0x8c;
    *(uint8_t*)0x7fff001fefda = 0xde;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v13798;

    // 0x181630c7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t514;
    *(uint8_t*)0x7fff001fee36 = t515;
    *(uint8_t*)0x7fff001fee35 = t516;
    *(uint8_t*)0x7fff001fee34 = t517;
    *(uint8_t*)0x7fff001fee33 = t518;
    *(uint8_t*)0x7fff001fee32 = t519;
    *(uint8_t*)0x7fff001fee31 = t520;
    *(uint64_t*)0x7fff001fee30 = v13995;

    // 0x181630c8b: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x64;
    *(uint8_t*)0x7fff001febd6 = 0x16;
    *(uint8_t*)0x7fff001febd5 = 0xf2;
    *(uint8_t*)0x7fff001febd4 = 0x1b;
    *(uint8_t*)0x7fff001febd3 = 0x75;
    *(uint8_t*)0x7fff001febd2 = 0xe1;
    *(uint8_t*)0x7fff001febd1 = 0x83;
    *(uint64_t*)0x7fff001febd0 = v14022;

    // 0x181630caa: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v14039;

    // 0x181630cbb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x13dd222768ba97f;

    // 0x181630cbe: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181630ccf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x13dd222768ba980;

    // 0x181630cde: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14092;

    // 0x181630cff: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14127;

    // 0x181630d07: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v14090;

    // 0x181630d21: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v14171;

    // 0x181630d25: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x7f;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x1f;
    *(uint8_t*)0x7fff001febf9 = 0xee;
    *(uint64_t*)0x7fff001febf8 = v13126;

    // 0x181630d31: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = t521;
    *(uint8_t*)0x7fff001feb96 = t522;
    *(uint8_t*)0x7fff001feb95 = t523;
    *(uint8_t*)0x7fff001feb94 = t524;
    *(uint8_t*)0x7fff001feb93 = t525;
    *(uint8_t*)0x7fff001feb92 = t526;
    *(uint8_t*)0x7fff001feb91 = t527;
    *(uint64_t*)0x7fff001feb90 = v14203;

    // 0x181630d3d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14216;

    // 0x181630d49: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint8_t*)0x7fff001feb33 = 0x7f;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xb6;
    *(uint64_t*)0x7fff001feb30 = v14229;

    // 0x181630d55: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x38;
    *(uint8_t*)0x7fff001febee = 0xf;
    *(uint8_t*)0x7fff001febed = 0x28;
    *(uint8_t*)0x7fff001febec = 0x5e;
    *(uint8_t*)0x7fff001febeb = 0x17;
    *(uint8_t*)0x7fff001febea = 0x35;
    *(uint8_t*)0x7fff001febe9 = 0x7d;
    *(uint64_t*)0x7fff001febe8 = v14242;

    // 0x181630d64: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v14255;

    // 0x181630d73: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v14268;

    // 0x181630d82: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = t528;
    *(uint8_t*)0x7fff001feb56 = t529;
    *(uint8_t*)0x7fff001feb55 = t530;
    *(uint8_t*)0x7fff001feb54 = t531;
    *(uint8_t*)0x7fff001feb53 = t532;
    *(uint8_t*)0x7fff001feb52 = t533;
    *(uint8_t*)0x7fff001feb51 = t534;
    *(uint64_t*)0x7fff001feb50 = v14281;

    // 0x181630d91: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t535;
    *(uint8_t*)0x7fff001feb4e = t536;
    *(uint8_t*)0x7fff001feb4d = t537;
    *(uint8_t*)0x7fff001feb4c = t538;
    *(uint8_t*)0x7fff001feb4b = t539;
    *(uint8_t*)0x7fff001feb4a = t540;
    *(uint8_t*)0x7fff001feb49 = t541;
    *(uint64_t*)0x7fff001feb48 = v14294;

    // 0x181630da0: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v14307;

    // 0x181630daf: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = t542;
    *(uint8_t*)0x7fff001feb46 = t543;
    *(uint8_t*)0x7fff001feb45 = t544;
    *(uint8_t*)0x7fff001feb44 = t545;
    *(uint8_t*)0x7fff001feb43 = t546;
    *(uint8_t*)0x7fff001feb42 = t547;
    *(uint8_t*)0x7fff001feb41 = t548;
    *(uint64_t*)0x7fff001feb40 = v14320;

    // 0x181630dbe: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t549;
    *(uint8_t*)0x7fff001fecde = t550;
    *(uint8_t*)0x7fff001fecdd = t551;
    *(uint8_t*)0x7fff001fecdc = t552;
    *(uint8_t*)0x7fff001fecdb = t553;
    *(uint8_t*)0x7fff001fecda = t554;
    *(uint8_t*)0x7fff001fecd9 = t555;
    *(uint64_t*)0x7fff001fecd8 = v14333;

    // 0x181630dcd: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x4f;
    *(uint8_t*)0x7fff001febde = 0x43;
    *(uint8_t*)0x7fff001febdd = 0xe2;
    *(uint8_t*)0x7fff001febdc = 0xf9;
    *(uint8_t*)0x7fff001febdb = 0x16;
    *(uint8_t*)0x7fff001febda = 0x61;
    *(uint8_t*)0x7fff001febd9 = 0x11;
    *(uint64_t*)0x7fff001febd8 = v14346;

    // 0x181630ddc: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = t556;
    *(uint8_t*)0x7fff001feb3e = t557;
    *(uint8_t*)0x7fff001feb3d = t558;
    *(uint8_t*)0x7fff001feb3c = t559;
    *(uint8_t*)0x7fff001feb3b = t560;
    *(uint8_t*)0x7fff001feb3a = t561;
    *(uint8_t*)0x7fff001feb39 = t562;
    *(uint64_t*)0x7fff001feb38 = v14359;

    // 0x181630deb: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v14372;

    // 0x181630e77: mov qword ptr [rbp - 0x140], rbx
    *(uint64_t*)0x7fff001fecf0 = v14444;

    // 0x181630ea3: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x55;
    *(uint8_t*)0x7fff001fecee = 0xe1;
    *(uint8_t*)0x7fff001feced = 0xb6;
    *(uint8_t*)0x7fff001fecec = 0x8b;
    *(uint64_t*)0x7fff001fece8 = v14500;

    // 0x181630ed2: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14617;

    // 0x181630f24: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x680635aad5367218;

    // 0x181630f34: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14734;

    // 0x181630f85: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x20;
    *(uint8_t*)0x7fff001feb62 = 0x56;
    *(uint8_t*)0x7fff001feb61 = 0x7e;
    *(uint64_t*)0x7fff001feb60 = v14834;

    // 0x1816310ae: mov qword ptr [rbp - 0x1c8], r8
    *(uint64_t*)0x7fff001fec68 = v15173;

    // 0x1816310d7: mov qword ptr [rbp - 0x2c0], r11
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v15214;

    // 0x181631107: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint8_t*)0x7fff001feb83 = 0x7f;
    *(uint8_t*)0x7fff001feb82 = 0xff;
    *(uint8_t*)0x7fff001feb81 = 0xb6;
    *(uint64_t*)0x7fff001feb80 = v15272;

    // 0x18163114a: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xf0;
    *(uint64_t*)0x7fff001feb68 = v15338;

    // 0x181631157: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v14035;

    // 0x181631181: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x27;
    *(uint8_t*)0x7fff001feb5a = 0x8d;
    *(uint8_t*)0x7fff001feb59 = 0xde;
    *(uint64_t*)0x7fff001feb58 = v15393;

    // 0x18163118c: mov dword ptr [rbp - 0x218], eax
    *(uint8_t*)0x7fff001fec1b = 0x27;
    *(uint8_t*)0x7fff001fec1a = 0x8d;
    *(uint8_t*)0x7fff001fec19 = 0xde;
    *(uint8_t*)0x7fff001fec18 = 0x6e;
    *(uint32_t*)0x7fff001fec18 = 0x278dde6e;

    // 0x181631195: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v15424;

    // 0x1816311ad: mov qword ptr [rbp - 0x1d0], r12
    *(uint64_t*)0x7fff001fec60 = v15456;

    // 0x1816311be: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v15483;

    // 0x18163121f: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v15314;

    // 0x18163122c: mov qword ptr [rbp - 0x2a8], r11
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x7f;
    *(uint8_t*)0x7fff001feb8c = 0xff;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x1f;
    *(uint8_t*)0x7fff001feb89 = 0xf0;
    *(uint64_t*)0x7fff001feb88 = v15535;

    // 0x1816312b1: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15667;

    // 0x1816312c4: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v15747;

    // 0x1816312ce: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v15767;

    // 0x1816312da: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v15787;

    // 0x1816312e8: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xd;
    *(uint8_t*)0x7fff001fecf8 = 0xa8;
    *(uint32_t*)0x7fff001fecf8 = 0xda8;

    // 0x1816312f2: mov qword ptr [rbp - 0x1b8], r10
    *(uint64_t*)0x7fff001fec78 = v15836;

    // 0x181631304: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15861;

    // 0x181631308: add qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v14171;

    // 0x181631310: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v15893;

    // 0x181631363: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x181631376: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v16003;

    // 0x18163137f: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x18163138c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v16044;

    // 0x181631393: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15946;

    // 0x1816313bf: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1816313c2: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x9e;
    *(uint8_t*)0x7fff001febf2 = 0x37;
    *(uint8_t*)0x7fff001febf1 = 0x79;
    *(uint64_t*)0x7fff001febf0 = v15968;

    // 0x1816313d0: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15657;

    // 0x1816313dd: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v16181;

    // 0x1816313e8: mov dword ptr [rbp - 0x130], r8d
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1816313fa: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v15663;

    // 0x18163140c: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15974;

    // 0x18163146b: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16349;

    // 0x181631474: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181631480: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x78bdc7f7;

    // 0x1816314a4: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16453;

    // 0x1816314ba: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16488;

    // 0x1816314d0: mov dword ptr [rbp - 0x1d8], eax
    *(uint32_t*)0x7fff001fec58 = 0x78bdc7f7;

    // 0x1816314e2: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1816314f1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v16584;

    // 0x181631504: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v16606;

    // 0x18163150f: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v16624;

    // 0x18163151a: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v16642;

    // 0x181631537: cmp dword ptr [rbp - 0xc], esi
    *(bytes<0>*)<sym> = 0xfff9b1c2;

    // 0x18163153d: mov dword ptr [rbp - 0x12c], edx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x18163154f: cmp dword ptr [rbp - 0x78], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181631556: mov dword ptr [rbp - 0x128], edi
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x181631578: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163157f: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18163158f: cmp dword ptr [rbp - 0x18], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163159d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816315a3: mov dword ptr [rbp - 0x124], edi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1816315b5: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816315ba: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1816315c5: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0xd;
    *(uint8_t*)0x7fff001fee25 = 0xc7;
    *(uint8_t*)0x7fff001fee24 = 0xf7;
    *(uint32_t*)0x7fff001fee24 = 0xdc7f7;

    // 0x1816315ca: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfff88647;

    // 0x1816315cf: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1816315f0: mov dword ptr [rbp - 0x20c], edx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1816315fb: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x18163160f: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163161c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17014;

    // 0x181631644: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x181631650: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x181631659: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181631673: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181631690: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181631696: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1816316a7: cmp r13d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816316b4: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1816316bd: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816316c4: mov dword ptr [rbp - 0x190], r15d
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x181631707: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0xdc7f7;

    // 0x181631714: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfff23809;

    // 0x181631719: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1816317c0: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x17;
    *(uint64_t*)0x7fff001fec50 = v17598;

    // 0x1816317cb: mov dword ptr [rbp - 0x1a8], r14d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x2f;
    *(uint32_t*)0x7fff001fec88 = 0x2f17;

    // 0x1816317d5: cmp dword ptr [rbp - 0xc8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181631834: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0xdc7f7;

    // 0x181631846: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17845;

    // 0x181631887: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v17898;

    // 0x181631900: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v18042;

    // 0x181631911: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17913;

    // 0x18163193a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v18004;

    // 0x181631a25: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v18364;

    // 0x181631a9f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint64_t*)0x7fff001feca8 = v18489;

    // 0x181631aaa: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint64_t*)0x7fff001fed78 = v18504;

    // 0x181631ae3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v18573;

    // 0x181631afd: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v18597;

    // 0x181631b0a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v18614;

    // 0x181631b30: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18674;

    // 0x181631b6b: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x10;
    *(uint8_t*)0x7fff001fec6e = 0xe9;
    *(uint8_t*)0x7fff001fec6d = 0xb1;
    *(uint8_t*)0x7fff001fec6c = 0x8a;
    *(uint8_t*)0x7fff001fec6b = 0x5e;
    *(uint8_t*)0x7fff001fec6a = 0xad;
    *(uint8_t*)0x7fff001fec69 = 0x27;
    *(uint64_t*)0x7fff001fec68 = v18726;

    // 0x181631bb5: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x25;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0x98;
    *(uint8_t*)0x7fff001fed73 = 0x38;
    *(uint8_t*)0x7fff001fed72 = 0x21;
    *(uint8_t*)0x7fff001fed71 = 0xed;
    *(uint64_t*)0x7fff001fed70 = v18830;

    // 0x181631be8: mov qword ptr [rbp - 0x1d0], r14
    *(uint8_t*)0x7fff001fec67 = t563;
    *(uint8_t*)0x7fff001fec66 = t564;
    *(uint8_t*)0x7fff001fec65 = t565;
    *(uint8_t*)0x7fff001fec64 = t566;
    *(uint8_t*)0x7fff001fec63 = t567;
    *(uint8_t*)0x7fff001fec62 = t568;
    *(uint8_t*)0x7fff001fec61 = t569;
    *(uint64_t*)0x7fff001fec60 = v18887;

    // 0x181631c2f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x99;
    *(uint8_t*)0x7fff001fedbe = 0x30;
    *(uint8_t*)0x7fff001fedbd = 0x66;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0x2c;
    *(uint8_t*)0x7fff001fedba = 0x86;
    *(uint8_t*)0x7fff001fedb9 = 0x6e;
    *(uint64_t*)0x7fff001fedb8 = v18965;

    // 0x181631ce2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v19174;

    // 0x181631cef: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0xba;
    *(uint8_t*)0x7fff001feb9a = 0x45;
    *(uint8_t*)0x7fff001feb99 = 0xd6;
    *(uint64_t*)0x7fff001feb98 = v19191;

    // 0x181631d0c: mov qword ptr [rbp - 0x290], r13
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x78;
    *(uint8_t*)0x7fff001feba2 = 0xbd;
    *(uint8_t*)0x7fff001feba1 = 0xc7;
    *(uint64_t*)0x7fff001feba0 = v19227;

    // 0x181631d17: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t570;
    *(uint8_t*)0x7fff001fede6 = t571;
    *(uint8_t*)0x7fff001fede5 = t572;
    *(uint8_t*)0x7fff001fede4 = t573;
    *(uint8_t*)0x7fff001fede3 = t574;
    *(uint8_t*)0x7fff001fede2 = t575;
    *(uint8_t*)0x7fff001fede1 = t576;
    *(uint64_t*)0x7fff001fede0 = v18905;

    // 0x181631d28: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t577;
    *(uint8_t*)0x7fff001feca6 = t578;
    *(uint8_t*)0x7fff001feca5 = t579;
    *(uint8_t*)0x7fff001feca4 = t580;
    *(uint8_t*)0x7fff001feca3 = t581;
    *(uint8_t*)0x7fff001feca2 = t582;
    *(uint8_t*)0x7fff001feca1 = t583;
    *(uint64_t*)0x7fff001feca0 = v19269;

    // 0x181631d84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeac7ee07531611c4;

    // 0x181631db6: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19437;

    // 0x181631dc7: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0xea;
    *(uint8_t*)0x7fff001fec7e = 0x7e;
    *(uint8_t*)0x7fff001fec7d = 0x87;
    *(uint8_t*)0x7fff001fec7c = 0x76;
    *(uint8_t*)0x7fff001fec7b = 0xa7;
    *(uint8_t*)0x7fff001fec7a = 0xa9;
    *(uint8_t*)0x7fff001fec79 = 0x5;
    *(uint64_t*)0x7fff001fec78 = v19466;

    // 0x181631e1f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19576;

    // 0x181631efc: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19825;

    // 0x181631f12: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19856;

    // 0x181631f65: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6fe8865c4c6968fa;

    // 0x181631f9a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20026;

    // 0x181631fab: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0xed;
    *(uint8_t*)0x7fff001fec76 = 0x46;
    *(uint8_t*)0x7fff001fec75 = 0xd1;
    *(uint8_t*)0x7fff001fec74 = 0x8a;
    *(uint8_t*)0x7fff001fec73 = 0xcb;
    *(uint8_t*)0x7fff001fec72 = 0xc9;
    *(uint8_t*)0x7fff001fec71 = 0x79;
    *(uint64_t*)0x7fff001fec70 = v20055;

    // 0x181632063: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0x96;
    *(uint8_t*)0x7fff001fed61 = 0x51;
    *(uint64_t*)0x7fff001fed60 = v20253;

    // 0x181632077: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x8;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x800;

    // 0x181632084: mov qword ptr [rbp - 0x288], r15
    *(uint8_t*)0x7fff001febaf = 0xe4;
    *(uint8_t*)0x7fff001febae = 0xbe;
    *(uint8_t*)0x7fff001febad = 0xb8;
    *(uint8_t*)0x7fff001febac = 0x9a;
    *(uint8_t*)0x7fff001febab = 0x9b;
    *(uint8_t*)0x7fff001febaa = 0x7a;
    *(uint8_t*)0x7fff001feba9 = 0x8a;
    *(uint64_t*)0x7fff001feba8 = v20366;

    // 0x18163209d: mov dword ptr [rbp - 0x1fc], ebx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1816320a8: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x2000000;

    // 0x1816320bb: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1816320d6: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v20462;

    // 0x1816320e2: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x2;
    *(uint32_t*)0x7fff001fec30 = 0x2;

    // 0x1816320ef: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x181632102: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20436;

    // 0x181632112: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20458;

    // 0x181632120: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v20477;

    // 0x181632158: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x181632161: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x181632178: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v20694;

    // 0x181632186: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v20718;

    // 0x1816321a8: mov dword ptr [rbp - 0x1f4], r13d
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1816321b4: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1816321bd: mov dword ptr [rbp - 0x148], r15d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1816321d8: mov dword ptr [rbp - 0x1e4], r8d
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1816321e8: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20860;

    // 0x18163220a: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20929;

    // 0x181632218: mov dword ptr [rbp - 0x1f0], r11d
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x181632228: mov dword ptr [rbp - 0x1a0], ebx
    *(uint8_t*)0x7fff001fec93 = 0x78;
    *(uint8_t*)0x7fff001fec92 = 0xbd;
    *(uint8_t*)0x7fff001fec91 = 0xc7;
    *(uint32_t*)0x7fff001fec90 = 0x78bdc7f7;

    // 0x181632233: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21002;

    // 0x18163223a: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20605;

    // 0x181632256: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163225b: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x18163226d: cmp dword ptr [rbp - 4], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181632273: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x181632280: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181632297: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001febc8 = v21156;

    // 0x18163229e: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1816322b1: mov dword ptr [rax + rsi], edi
    *(uint32_t*)0x7fff001febc8 = 0x22e053;

    // 0x1816322c2: cmp ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816322cb: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1816322d3: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816322d8: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x181632310: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v21326;

    // 0x181632358: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0xdc7f7;

    // 0x18163238d: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816323c3: cmp dword ptr [rbp - 0xd8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816323d8: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001ff06b = 0x78;
    *(uint8_t*)0x7fff001ff06a = 0xbd;
    *(uint8_t*)0x7fff001ff069 = 0xc7;
    *(uint8_t*)0x7fff001ff068 = 0xf7;
    *(uint32_t*)0x7fff001ff068 = 0x78bdc7f7;

    // 0x181632454: cmp dword ptr [rbp - 0xe0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163247d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163249e: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v21577;

    // 0x1816324e6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21776;

    // 0x181632529: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181632584: cmp eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18163259a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816325c8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22232;

    // 0x18163260f: cmp edi, eax
    *(bytes<0>*)<sym> = 0xe0004997;

    // 0x18163262c: mov qword ptr [rdi + r11], rbx
    *(uint8_t*)0x7fff001febcf = t584;
    *(uint8_t*)0x7fff001febce = t585;
    *(uint8_t*)0x7fff001febcd = t586;
    *(uint8_t*)0x7fff001febcc = t587;
    *(uint8_t*)0x7fff001febcb = t588;
    *(uint8_t*)0x7fff001febca = t589;
    *(uint8_t*)0x7fff001febc9 = t590;
    *(uint64_t*)0x7fff001febc8 = v22337;

    // 0x181632643: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x18163265f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x64;
    *(uint8_t*)0x7fff001fee0e = 0x16;
    *(uint8_t*)0x7fff001fee0d = 0xf2;
    *(uint8_t*)0x7fff001fee0c = 0x1b;
    *(uint8_t*)0x7fff001fee0b = 0x75;
    *(uint8_t*)0x7fff001fee0a = 0xe1;
    *(uint8_t*)0x7fff001fee09 = 0x83;
    *(uint64_t*)0x7fff001fee08 = v22400;

    // 0x18163266a: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0x16;
    *(uint8_t*)0x7fff001fee45 = 0xf2;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0x75;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x83;
    *(uint64_t*)0x7fff001fee40 = v22400;

    // 0x18163266d: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v22264;

    // 0x181632674: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0xb;

    // 0x1816326e8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xd9;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0x28;
    *(uint8_t*)0x7fff001fecdc = 0x75;
    *(uint8_t*)0x7fff001fecdb = 0x48;
    *(uint8_t*)0x7fff001fecda = 0x15;
    *(uint8_t*)0x7fff001fecd9 = 0x4c;
    *(uint64_t*)0x7fff001fecd8 = v22545;

    // 0x181632715: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v22581;

    // 0x181632727: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22598;

    // 0x18163273f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22631;

    // 0x181632747: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22646;

    // 0x181632759: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v22663;

    // 0x181632771: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22688;

    // 0x1816327a9: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v22749;

    // 0x18163280e: mov qword ptr [r15 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0xc0;
    *(uint8_t*)0x7fff001fee7e = 0xcd;
    *(uint8_t*)0x7fff001fee7d = 0xc3;
    *(uint8_t*)0x7fff001fee7c = 0xc1;
    *(uint8_t*)0x7fff001fee7b = 0xb1;
    *(uint8_t*)0x7fff001fee7a = 0x59;
    *(uint8_t*)0x7fff001fee79 = 0x33;
    *(uint64_t*)0x7fff001fee78 = v22896;

    // 0x18163286c: mov qword ptr [r10 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x38;
    *(uint8_t*)0x7fff001feebe = 0xf;
    *(uint8_t*)0x7fff001feebd = 0x28;
    *(uint8_t*)0x7fff001feebc = 0x5e;
    *(uint8_t*)0x7fff001feebb = 0x17;
    *(uint8_t*)0x7fff001feeba = 0x35;
    *(uint8_t*)0x7fff001feeb9 = 0x7d;
    *(uint64_t*)0x7fff001feeb8 = v23034;

    // 0x181632909: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x97;
    *(uint8_t*)0x7fff001feec6 = 0xf5;
    *(uint8_t*)0x7fff001feec5 = 0x54;
    *(uint8_t*)0x7fff001feec4 = 0x40;
    *(uint8_t*)0x7fff001feec3 = 0xc5;
    *(uint8_t*)0x7fff001feec2 = 0xda;
    *(uint8_t*)0x7fff001feec1 = 0xe9;
    *(uint64_t*)0x7fff001feec0 = v23247;

    // 0x1816329a5: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x69;
    *(uint8_t*)0x7fff001feece = 0x97;
    *(uint8_t*)0x7fff001feecd = 0x98;
    *(uint8_t*)0x7fff001feecc = 0x8d;
    *(uint8_t*)0x7fff001feecb = 0x68;
    *(uint8_t*)0x7fff001feeca = 0x8;
    *(uint8_t*)0x7fff001feec9 = 0x40;
    *(uint64_t*)0x7fff001feec8 = v23421;

    // 0x181632a07: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t598;
    *(uint8_t*)0x7fff001fecd6 = t599;
    *(uint8_t*)0x7fff001fecd5 = t600;
    *(uint8_t*)0x7fff001fecd4 = t601;
    *(uint8_t*)0x7fff001fecd3 = t602;
    *(uint8_t*)0x7fff001fecd2 = t603;
    *(uint8_t*)0x7fff001fecd1 = t604;
    *(uint64_t*)0x7fff001fecd0 = v23497;

    // 0x181632a45: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23574;

    // 0x181632a5b: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v23593;

    // 0x181632a69: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb5;
    *(uint8_t*)0x7fff001fedde = 0x10;
    *(uint8_t*)0x7fff001feddd = 0x96;
    *(uint8_t*)0x7fff001feddc = 0xa6;
    *(uint8_t*)0x7fff001feddb = 0x67;
    *(uint8_t*)0x7fff001fedda = 0x9c;
    *(uint8_t*)0x7fff001fedd9 = 0x68;
    *(uint64_t*)0x7fff001fedd8 = v23608;

    // 0x181632a88: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23667;

    // 0x181632a9a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t605;
    *(uint8_t*)0x7fff001fecbe = t606;
    *(uint8_t*)0x7fff001fecbd = t607;
    *(uint8_t*)0x7fff001fecbc = t608;
    *(uint8_t*)0x7fff001fecbb = t609;
    *(uint8_t*)0x7fff001fecba = t610;
    *(uint8_t*)0x7fff001fecb9 = t611;
    *(uint64_t*)0x7fff001fecb8 = v23686;

    // 0x181632aa5: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23705;

    // 0x181632aaf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t612;
    *(uint8_t*)0x7fff001fede6 = t613;
    *(uint8_t*)0x7fff001fede5 = t614;
    *(uint8_t*)0x7fff001fede4 = t615;
    *(uint8_t*)0x7fff001fede3 = t616;
    *(uint8_t*)0x7fff001fede2 = t617;
    *(uint8_t*)0x7fff001fede1 = t618;
    *(uint64_t*)0x7fff001fede0 = v23720;

    // 0x181632acb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23769;

    // 0x181632aee: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x7f;
    *(uint8_t*)0x7fff001fee1e = 0x58;
    *(uint8_t*)0x7fff001fee1d = 0x39;
    *(uint8_t*)0x7fff001fee1c = 0x80;
    *(uint8_t*)0x7fff001fee1b = 0xda;
    *(uint8_t*)0x7fff001fee1a = 0x6a;
    *(uint8_t*)0x7fff001fee19 = 0xc9;
    *(uint64_t*)0x7fff001fee18 = v23804;

    // 0x181632af5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0xa7;
    *(uint8_t*)0x7fff001feda5 = 0xc6;
    *(uint8_t*)0x7fff001feda4 = 0x7f;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0x95;
    *(uint8_t*)0x7fff001feda1 = 0x36;
    *(uint64_t*)0x7fff001feda0 = v23819;

    // 0x181632b0d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23848;

    // 0x181632b6e: mov qword ptr [r14 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t619;
    *(uint8_t*)0x7fff001feee6 = t620;
    *(uint8_t*)0x7fff001feee5 = t621;
    *(uint8_t*)0x7fff001feee4 = t622;
    *(uint8_t*)0x7fff001feee3 = t623;
    *(uint8_t*)0x7fff001feee2 = t624;
    *(uint8_t*)0x7fff001feee1 = t625;
    *(uint64_t*)0x7fff001feee0 = v23945;

    // 0x181632b97: mov qword ptr [r14 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t626;
    *(uint8_t*)0x7fff001feefe = t627;
    *(uint8_t*)0x7fff001feefd = t628;
    *(uint8_t*)0x7fff001feefc = t629;
    *(uint8_t*)0x7fff001feefb = t630;
    *(uint8_t*)0x7fff001feefa = t631;
    *(uint8_t*)0x7fff001feef9 = t632;
    *(uint64_t*)0x7fff001feef8 = v23999;

    // 0x181632bd7: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t633;
    *(uint8_t*)0x7fff001fef0e = t634;
    *(uint8_t*)0x7fff001fef0d = t635;
    *(uint8_t*)0x7fff001fef0c = t636;
    *(uint8_t*)0x7fff001fef0b = t637;
    *(uint8_t*)0x7fff001fef0a = t638;
    *(uint8_t*)0x7fff001fef09 = t639;
    *(uint64_t*)0x7fff001fef08 = v24090;

    // 0x181632bf6: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t640;
    *(uint8_t*)0x7fff001fef36 = t641;
    *(uint8_t*)0x7fff001fef35 = t642;
    *(uint8_t*)0x7fff001fef34 = t643;
    *(uint8_t*)0x7fff001fef33 = t644;
    *(uint8_t*)0x7fff001fef32 = t645;
    *(uint8_t*)0x7fff001fef31 = t646;
    *(uint64_t*)0x7fff001fef30 = v24125;
```
