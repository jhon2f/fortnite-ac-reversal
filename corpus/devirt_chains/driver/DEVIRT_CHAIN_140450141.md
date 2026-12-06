# Devirtualized pseudocode — chain driver_140450141

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450141` |
| seed | `0xf823b76a458dcd36` |
| insns_emulated | `3764` |
| expected_insns | `1099` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x74ed77ed19d4971` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6552 |
| stmts after lifting | 2454 |
| constant-only writes before fold | 1409 |
| constant-only writes after fold  | 1409 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 744 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x74ed77ed19d351b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x74ed77ed19d4973
```

## CSE common sub-expressions

```
    t1 = (v3371 ^ v3369)
    t2 = (v3375 * v3369)
    t3 = (v3386 >> 0x3c)
    t4 = (v3395 >> 0x20)
    t5 = (v3397 >> (zext<64>(extract<7:0>(v3388)) & 0x3f))
    t6 = (v3413 ^ v3411)
    t7 = (v3415 * v3411)
    t8 = (v3426 >> 0x3c)
    t9 = (v3435 >> 0x20)
   t10 = (v3437 >> (zext<64>(extract<7:0>(v3428)) & 0x3f))
   t11 = (v3404 ^ v3382)
   t12 = (v3451 * v3369)
   t13 = (v3444 ^ v3422)
   t14 = (v3462 * v3411)
   t15 = (v3469 ^ v3458)
   t16 = (v3480 ^ v3473)
   t17 = (v3502 ^ v3489)
   t18 = (v3504 * v3489)
   t19 = (v3515 >> 0x3c)
   t20 = (v3524 >> 0x20)
   t21 = (v3526 >> (zext<64>(extract<7:0>(v3517)) & 0x3f))
   t22 = (v3533 ^ v3511)
   t23 = (v3540 * v3489)
   t24 = (v3547 ^ v3458)
   t25 = (v3569 ^ v3551)
   t26 = (v3580 ^ v3578)
   t27 = (v3582 * v3578)
   t28 = (v3593 >> 0x3c)
   t29 = (v3602 >> 0x20)
   t30 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t31 = (v3571 | v3482)
   t32 = (v3611 ^ v3589)
   t33 = (v3625 * v3578)
   t34 = (v3632 ^ v3458)
   t35 = (v3643 ^ v3636)
   t36 = (v3645 | v3618)
   t37 = concat(0x0, ((v3697 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4016)
   t39 = (v4073 ^ v4071)
   t40 = (v4075 * v4071)
   t41 = (v4086 >> 0x3c)
   t42 = (v4095 >> 0x20)
   t43 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
   t44 = (v4104 ^ v4082)
   t45 = (v4111 * v4071)
   t46 = (v4124 ^ v4122)
   t47 = (v4126 * v4122)
   t48 = (v4137 >> 0x3c)
   t49 = (v4146 >> 0x20)
   t50 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t51 = (v4155 ^ v4133)
   t52 = (v4162 * v4122)
   t53 = (v4169 ^ v4118)
   t54 = (v4182 ^ v4180)
   t55 = (v4195 * v4180)
   t56 = (v4206 >> 0x3c)
   t57 = (v4215 >> 0x20)
   t58 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t59 = (v4231 ^ v4173)
   t60 = (v4224 ^ v4202)
   t61 = (v4240 * v4180)
   t62 = (v4247 ^ v4118)
   t63 = (v4269 ^ v4251)
   t64 = (v4271 | v4233)
   t65 = (v4069 ^ v4285)
   t66 = (v4287 * v4285)
   t67 = (v4298 >> 0x3c)
   t68 = (v4307 >> 0x20)
   t69 = (v4309 >> (zext<64>(extract<7:0>(v4300)) & 0x3f))
   t70 = (v4316 ^ v4294)
   t71 = (v4323 * v4285)
   t72 = (v4330 ^ v4118)
   t73 = (v4341 ^ v4334)
   t74 = (v4343 | v4278)
   t75 = concat(0x0, ((v4402 == 1) ? 0x1 : 0x0))
   t76 = (v4533 | v4506)
   t77 = (v4547 * v4540)
   t78 = (v4553 + v4549)
   t79 = (v4563 * v4540)
   t80 = (v4569 + v4565)
   t81 = (v4690 + v4656)
   t82 = (v4871 >> 0x22)
   t83 = (v4911 & v4909)
   t84 = (v4858 & v4920)
   t85 = (v4907 >> 0x23)
   t86 = (v4992 & v4909)
   t87 = (v5025 >> 0x24)
   t88 = zext<?>(v5070)
   t89 = (v4994 & v4909)
   t90 = (v5094 << 0x24)
   t91 = (v5102 | v5079)
   t92 = (v5665 - v5667)
   t93 = (v5677 + v5667)
   t94 = (v5683 - v5690)
   t95 = (v5706 + v5698)
   t96 = (v5729 - v5690)
   t97 = (v5731 + v5722)
   t98 = (v5755 + v5747)
   t99 = (v6269 | v6271)
  t100 = (v6280 | v6273)
  t101 = (v6282 * v6289)
  t102 = (v6308 * v6289)
  t103 = (v6316 * v6314)
  t104 = (v6310 + v6318)
  t105 = (v6333 + v5555)
  t106 = (v6497 ^ v6495)
  t107 = (v6499 * v6495)
  t108 = (v6510 >> 0x3c)
  t109 = (v6519 >> 0x20)
  t110 = (v6521 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
  t111 = (v6528 ^ v6506)
  t112 = (v6555 * v6495)
  t113 = (v6562 ^ v3458)
  t114 = (v6566 - v6591)
  t115 = (v6607 + v6599)
  t116 = (v6609 * v6267)
  t117 = (v6657 + v6591)
  t118 = (v6698 - v6661)
  t119 = (v6714 - v6661)
  t120 = (v6734 ^ v6732)
  t121 = (v6736 * v6732)
  t122 = (v6747 >> 0x3c)
  t123 = (v6756 >> 0x20)
  t124 = (v6758 >> (zext<64>(extract<7:0>(v6749)) & 0x3f))
  t125 = (v6772 + v6724)
  t126 = (v6765 ^ v6743)
  t127 = (v6782 * v6732)
  t128 = (v6789 ^ v4118)
  t129 = (v6827 - v6661)
  t130 = (v6853 - v6819)
  t131 = (v6877 + v6869)
  t132 = (v6819 + v5464)
  t133 = (v6903 + v6895)
  t134 = (v6940 + v6938)
  t135 = (v6942 * v6273)
  t136 = (v6958 - v6950)
  t137 = (v6994 * v6996)
  t138 = (v6998 + v6938)
  t139 = (v7002 - v6950)
  t140 = (v7032 + v7030)
  t141 = (v7063 + v6938)
  t142 = (v7065 - v6950)
  t143 = (v6950 + v7044)
  t144 = (v7150 | v4506)
  t145 = (v7168 - v7166)
  t146 = (v7159 * v7170)
  t147 = (v7178 + v7166)
  t148 = concat(extract<63:8>(v6743), 0x1)
  t149 = concat(extract<63:8>(v7131), 0x1)
  t150 = (v7333 * v7340)
  t151 = (v7348 * v7350)
  t152 = (v7352 + v7346)
  t153 = (v7340 * v7350)
  t154 = (v7364 + v6318)
  t155 = (v7423 - v7421)
  t156 = (v7437 - v7421)
  t157 = (v7447 * v7421)
  t158 = -(v7520)
  t159 = (v7556 + v7548)
  t160 = (v7558 * v6273)
  t161 = (v7540 + v7590)
  t162 = (v7574 - v7590)
  t163 = (v7582 - v7590)
  t164 = (v7661 - v7663)
  t165 = (v7673 + v7663)
  t166 = (v7711 - v7709)
  t167 = (v7725 * v7709)
  t168 = (v7783 - v7785)
  t169 = (v7795 + v7785)
  t170 = (v7818 - v7820)
  t171 = (v7830 + v7820)
  t172 = (v7886 * v7893)
  t173 = (v7993 - v7895)
  t174 = (v8009 - v7895)
  t175 = (v7895 + v7044)
  t176 = (v8098 - v8076)
  t177 = (v8122 + v8120)
  t178 = (v8296 * v4017)
  t179 = (v8286 - v8304)
  t180 = (v8316 + v8308)
  t181 = (v8338 + v8330)
  t182 = (v8360 + v8352)
  t183 = (v8382 + v8304)
  t184 = (v8422 + v8414)
  t185 = (v8424 + v6919)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v3373)
  t271 = extract<55:48>(v3373)
  t272 = extract<47:40>(v3373)
  t273 = extract<39:32>(v3373)
  t274 = extract<31:24>(v3373)
  t275 = extract<23:16>(v3373)
  t276 = extract<15:8>(v3373)
  t277 = extract<63:56>(v3458)
  t278 = extract<55:48>(v3458)
  t279 = extract<47:40>(v3458)
  t280 = extract<39:32>(v3458)
  t281 = extract<31:24>(v3458)
  t282 = extract<23:16>(v3458)
  t283 = extract<15:8>(v3458)
  t284 = (extract<31:0>(v3699) & 0x1)
  t285 = extract<63:56>(v4017)
  t286 = extract<55:48>(v4017)
  t287 = extract<47:40>(v4017)
  t288 = extract<39:32>(v4017)
  t289 = extract<31:24>(v4016)
  t290 = extract<23:16>(v4016)
  t291 = extract<15:8>(v4016)
  t292 = extract<63:56>(v4069)
  t293 = extract<55:48>(v4069)
  t294 = extract<47:40>(v4069)
  t295 = extract<39:32>(v4069)
  t296 = extract<31:24>(v4069)
  t297 = extract<23:16>(v4069)
  t298 = extract<15:8>(v4069)
  t299 = extract<63:56>(v4118)
  t300 = extract<55:48>(v4118)
  t301 = extract<47:40>(v4118)
  t302 = extract<39:32>(v4118)
  t303 = extract<31:24>(v4118)
  t304 = extract<23:16>(v4118)
  t305 = extract<15:8>(v4118)
  t306 = extract<63:56>(v4506)
  t307 = extract<55:48>(v4506)
  t308 = extract<47:40>(v4506)
  t309 = extract<39:32>(v4506)
  t310 = extract<63:56>(v4692)
  t311 = extract<55:48>(v4692)
  t312 = extract<47:40>(v4692)
  t313 = extract<39:32>(v4692)
  t314 = extract<31:24>(v4692)
  t315 = extract<23:16>(v4692)
  t316 = extract<15:8>(v4692)
  t317 = extract<63:56>(v4858)
  t318 = extract<55:48>(v4858)
  t319 = extract<47:40>(v4858)
  t320 = extract<39:32>(v4858)
  t321 = extract<31:24>(v4858)
  t322 = extract<23:16>(v4858)
  t323 = extract<15:8>(v4858)
  t324 = (v5048 - v4913)
  t325 = (extract<31:0>(v5055) + zext<?>(v5064))
  t326 = extract<63:56>(v5109)
  t327 = extract<55:48>(v5109)
  t328 = extract<47:40>(v5109)
  t329 = extract<39:32>(v5109)
  t330 = extract<31:24>(v5109)
  t331 = extract<23:16>(v5109)
  t332 = extract<15:8>(v5109)
  t333 = extract<63:56>(v5477)
  t334 = extract<55:48>(v5477)
  t335 = extract<47:40>(v5477)
  t336 = extract<39:32>(v5477)
  t337 = extract<31:24>(v5477)
  t338 = extract<23:16>(v5477)
  t339 = extract<15:8>(v5477)
  t340 = extract<63:56>(v5490)
  t341 = extract<55:48>(v5490)
  t342 = extract<47:40>(v5490)
  t343 = extract<39:32>(v5490)
  t344 = extract<31:24>(v5490)
  t345 = extract<23:16>(v5490)
  t346 = extract<15:8>(v5490)
  t347 = extract<63:56>(v5516)
  t348 = extract<55:48>(v5516)
  t349 = extract<47:40>(v5516)
  t350 = extract<39:32>(v5516)
  t351 = extract<31:24>(v5516)
  t352 = extract<23:16>(v5516)
  t353 = extract<15:8>(v5516)
  t354 = extract<63:56>(v5529)
  t355 = extract<55:48>(v5529)
  t356 = extract<47:40>(v5529)
  t357 = extract<39:32>(v5529)
  t358 = extract<31:24>(v5529)
  t359 = extract<23:16>(v5529)
  t360 = extract<15:8>(v5529)
  t361 = extract<63:56>(v5542)
  t362 = extract<55:48>(v5542)
  t363 = extract<47:40>(v5542)
  t364 = extract<39:32>(v5542)
  t365 = extract<31:24>(v5542)
  t366 = extract<23:16>(v5542)
  t367 = extract<15:8>(v5542)
  t368 = extract<63:56>(v5779)
  t369 = extract<55:48>(v5779)
  t370 = extract<47:40>(v5779)
  t371 = extract<39:32>(v5779)
  t372 = extract<31:24>(v5779)
  t373 = extract<23:16>(v5779)
  t374 = extract<15:8>(v5779)
  t375 = extract<63:56>(v6291)
  t376 = extract<55:48>(v6291)
  t377 = extract<47:40>(v6291)
  t378 = extract<39:32>(v6291)
  t379 = extract<31:24>(v6291)
  t380 = extract<23:16>(v6291)
  t381 = extract<15:8>(v6291)
  t382 = extract<63:56>(v6318)
  t383 = extract<55:48>(v6318)
  t384 = extract<47:40>(v6318)
  t385 = extract<39:32>(v6318)
  t386 = extract<31:24>(v6318)
  t387 = extract<23:16>(v6318)
  t388 = extract<15:8>(v6318)
  t389 = extract<63:56>(v6793)
  t390 = extract<55:48>(v6793)
  t391 = extract<47:40>(v6793)
  t392 = extract<39:32>(v6793)
  t393 = extract<31:24>(v6793)
  t394 = extract<23:16>(v6793)
  t395 = extract<15:8>(v6793)
  t396 = extract<63:56>(v6919)
  t397 = extract<55:48>(v6919)
  t398 = extract<47:40>(v6919)
  t399 = extract<39:32>(v6919)
  t400 = extract<31:24>(v6919)
  t401 = extract<23:16>(v6919)
  t402 = extract<15:8>(v6919)
  t403 = extract<63:56>(v7248)
  t404 = extract<55:48>(v7248)
  t405 = extract<47:40>(v7248)
  t406 = extract<39:32>(v7248)
  t407 = extract<31:24>(v7248)
  t408 = extract<23:16>(v7248)
  t409 = extract<15:8>(v7248)
  t410 = extract<63:56>(v7131)
  t411 = extract<55:48>(v7131)
  t412 = extract<47:40>(v7131)
  t413 = extract<39:32>(v7131)
  t414 = extract<31:24>(v7131)
  t415 = extract<23:16>(v7131)
  t416 = extract<15:8>(v7131)
  t417 = extract<63:56>(v7197)
  t418 = extract<55:48>(v7197)
  t419 = extract<47:40>(v7197)
  t420 = extract<39:32>(v7197)
  t421 = extract<31:24>(v7197)
  t422 = extract<23:16>(v7197)
  t423 = extract<15:8>(v7197)
  t424 = extract<63:56>(v7402)
  t425 = extract<55:48>(v7402)
  t426 = extract<47:40>(v7402)
  t427 = extract<39:32>(v7402)
  t428 = extract<31:24>(v7402)
  t429 = extract<23:16>(v7402)
  t430 = extract<15:8>(v7402)
  t431 = extract<63:56>(v7501)
  t432 = extract<55:48>(v7501)
  t433 = extract<47:40>(v7501)
  t434 = extract<39:32>(v7501)
  t435 = extract<31:24>(v7501)
  t436 = extract<23:16>(v7501)
  t437 = extract<15:8>(v7501)
  t438 = extract<63:56>(v7642)
  t439 = extract<55:48>(v7642)
  t440 = extract<47:40>(v7642)
  t441 = extract<39:32>(v7642)
  t442 = extract<31:24>(v7642)
  t443 = extract<23:16>(v7642)
  t444 = extract<15:8>(v7642)
  t445 = extract<63:56>(v7677)
  t446 = extract<55:48>(v7677)
  t447 = extract<47:40>(v7677)
  t448 = extract<39:32>(v7677)
  t449 = extract<31:24>(v7677)
  t450 = extract<23:16>(v7677)
  t451 = extract<15:8>(v7677)
  t452 = extract<63:56>(v7751)
  t453 = extract<55:48>(v7751)
  t454 = extract<47:40>(v7751)
  t455 = extract<39:32>(v7751)
  t456 = extract<31:24>(v7751)
  t457 = extract<23:16>(v7751)
  t458 = extract<15:8>(v7751)
  t459 = extract<63:56>(v7799)
  t460 = extract<55:48>(v7799)
  t461 = extract<47:40>(v7799)
  t462 = extract<39:32>(v7799)
  t463 = extract<31:24>(v7799)
  t464 = extract<23:16>(v7799)
  t465 = extract<15:8>(v7799)
  t466 = extract<63:56>(v7834)
  t467 = extract<55:48>(v7834)
  t468 = extract<47:40>(v7834)
  t469 = extract<39:32>(v7834)
  t470 = extract<31:24>(v7834)
  t471 = extract<23:16>(v7834)
  t472 = extract<15:8>(v7834)
  t473 = extract<63:56>(v8055)
  t474 = extract<55:48>(v8055)
  t475 = extract<47:40>(v8055)
  t476 = extract<39:32>(v8055)
  t477 = extract<31:24>(v8055)
  t478 = extract<23:16>(v8055)
  t479 = extract<15:8>(v8055)
  t480 = extract<7:0>(v8500)
  t481 = (0x2 * extract<7:0>(v8500))
  t482 = (0x3 * extract<7:0>(v8500))
  t483 = (0x4 * extract<7:0>(v8500))
  t484 = (0x5 * extract<7:0>(v8500))
  t485 = (0x6 * extract<7:0>(v8500))
  t486 = (0x7 * extract<7:0>(v8500))
  t487 = (0x8 * extract<7:0>(v8500))
  t488 = (0x9 * extract<7:0>(v8500))
  t489 = (0xa * extract<7:0>(v8500))
  t490 = (0xb * extract<7:0>(v8500))
  t491 = (0xc * extract<7:0>(v8500))
  t492 = (0xd * extract<7:0>(v8500))
  t493 = (0xe * extract<7:0>(v8500))
  t494 = (0xf * extract<7:0>(v8500))
  t495 = (0x10 * extract<7:0>(v8500))
  t496 = (0x11 * extract<7:0>(v8500))
  t497 = (0x12 * extract<7:0>(v8500))
  t498 = (0x13 * extract<7:0>(v8500))
  t499 = (0x14 * extract<7:0>(v8500))
  t500 = (0x15 * extract<7:0>(v8500))
  t501 = (0x16 * extract<7:0>(v8500))
  t502 = (0x17 * extract<7:0>(v8500))
  t503 = (0x18 * extract<7:0>(v8500))
  t504 = (0x19 * extract<7:0>(v8500))
  t505 = (0x1a * extract<7:0>(v8500))
  t506 = (0x1b * extract<7:0>(v8500))
  t507 = (0x1c * extract<7:0>(v8500))
  t508 = (0x1d * extract<7:0>(v8500))
  t509 = (0x1e * extract<7:0>(v8500))
  t510 = (0x1f * extract<7:0>(v8500))
  t511 = (0x20 * extract<7:0>(v8500))
  t512 = (0x21 * extract<7:0>(v8500))
  t513 = (0x22 * extract<7:0>(v8500))
  t514 = (0x23 * extract<7:0>(v8500))
  t515 = (0x24 * extract<7:0>(v8500))
  t516 = (0x25 * extract<7:0>(v8500))
  t517 = (0x26 * extract<7:0>(v8500))
  t518 = (0x27 * extract<7:0>(v8500))
  t519 = (0x28 * extract<7:0>(v8500))
  t520 = (0x29 * extract<7:0>(v8500))
  t521 = (0x2a * extract<7:0>(v8500))
  t522 = (0x2b * extract<7:0>(v8500))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141733dfc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14093103e: mov rbp, rsp
    rbp = v2770;

    // 0x140931048: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140931054: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14093105c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140931076: mov rsi, rcx
    rsi = v2826;

    // 0x140931091: mov rcx, rdx
    rcx = v2792;

    // 0x1409310e9: mov r13, rcx
    r13 = v2961;

    // 0x14093110a: mov rdi, r8
    rdi = v2805;

    // 0x14093110d: mov rdx, r8
    rdx = v2805;

    // 0x140931110: xor rdx, rax
    rdx = v2984;

    // 0x140931117: mov rcx, rdx
    rcx = v2997;

    // 0x14093111e: mov rsi, rdx
    rsi = v2997;

    // 0x14093112b: mov r8, rsi
    r8 = v3026;

    // 0x140931138: mov rsi, rdi
    rsi = v2986;

    // 0x14093113b: mov r9, rdi
    r9 = v2986;

    // 0x14093113e: xor rsi, rdx
    rsi = v3035;

    // 0x140931145: mov rcx, rsi
    rcx = v3048;

    // 0x14093114c: mov rdi, rsi
    rdi = v3048;

    // 0x140931188: mov rsi, r9
    rsi = v3039;

    // 0x14093118f: xor rsi, rdx
    rsi = v3139;

    // 0x140931196: mov rcx, rsi
    rcx = v3161;

    // 0x14093119d: mov rdi, rsi
    rdi = v3161;

    // 0x1409311d9: mov rsi, r9
    rsi = v3039;

    // 0x1409311dc: xor rsi, rdx
    rsi = v3259;

    // 0x1409311e3: mov rcx, rsi
    rcx = v3270;

    // 0x1409311ea: mov rdi, rsi
    rdi = v3270;

    // 0x1409311f1: shr rdi, cl
    rdi = v3285;

    // 0x14093121e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140931230: mov rdi, rcx
    rdi = v3367;

    // 0x140931233: mov rbx, rcx
    rbx = v3367;

    // 0x140931236: xor rdi, rsi
    rdi = t1;

    // 0x140931239: imul rdi, rsi
    rdi = t2;

    // 0x14093123d: mov rcx, rdi
    rcx = v3382;

    // 0x140931240: shr rcx, 0x3c
    rcx = t3;

    // 0x140931244: mov r14, rdi
    r14 = v3382;

    // 0x140931247: shr r14, 0x20
    r14 = t4;

    // 0x14093124b: shr r14, cl
    r14 = t5;

    // 0x140931258: mov r9, rbx
    r9 = v3373;

    // 0x14093125b: xor r9, r8
    r9 = t6;

    // 0x14093125e: imul r9, r8
    r9 = t7;

    // 0x140931262: mov rcx, r9
    rcx = v3422;

    // 0x140931265: shr rcx, 0x3c
    rcx = t8;

    // 0x140931269: mov r10, r9
    r10 = v3422;

    // 0x14093126c: shr r10, 0x20
    r10 = t9;

    // 0x140931270: shr r10, cl
    r10 = t10;

    // 0x140931273: xor r14, rdi
    r14 = t11;

    // 0x140931276: imul r14, rsi
    r14 = t12;

    // 0x14093127a: xor r10, r9
    r10 = t13;

    // 0x14093127d: imul r10, r8
    r10 = t14;

    // 0x140931281: xor r10, r14
    r10 = t15;

    // 0x14093128e: xor rsi, r10
    rsi = t16;

    // 0x1409312a2: mov r8, rbx
    r8 = v3373;

    // 0x1409312a5: xor r8, rdi
    r8 = t17;

    // 0x1409312a8: imul r8, rdi
    r8 = t18;

    // 0x1409312ac: mov rcx, r8
    rcx = v3511;

    // 0x1409312af: shr rcx, 0x3c
    rcx = t19;

    // 0x1409312b3: mov r9, r8
    r9 = v3511;

    // 0x1409312b6: shr r9, 0x20
    r9 = t20;

    // 0x1409312ba: shr r9, cl
    r9 = t21;

    // 0x1409312bd: xor r9, r8
    r9 = t22;

    // 0x1409312c0: imul r9, rdi
    r9 = t23;

    // 0x1409312c4: xor r9, r14
    r9 = t24;

    // 0x1409312d8: xor rdi, r9
    rdi = t25;

    // 0x1409312e5: mov r9, rbx
    r9 = v3373;

    // 0x1409312e8: xor r9, r8
    r9 = t26;

    // 0x1409312eb: imul r9, r8
    r9 = t27;

    // 0x1409312ef: mov rcx, r9
    rcx = v3589;

    // 0x1409312f2: shr rcx, 0x3c
    rcx = t28;

    // 0x1409312f6: mov r10, r9
    r10 = v3589;

    // 0x1409312f9: shr r10, 0x20
    r10 = t29;

    // 0x1409312fd: shr r10, cl
    r10 = t30;

    // 0x140931300: or rdi, rsi
    rdi = t31;

    // 0x140931303: xor r10, r9
    r10 = t32;

    // 0x140931306: imul r10, r8
    r10 = t33;

    // 0x14093130a: xor r10, r14
    r10 = t34;

    // 0x140931317: xor rcx, r10
    rcx = t35;

    // 0x14093131d: mov rax, r13
    rax = v2963;

    // 0x140931330: or rcx, rdi
    rcx = t36;

    // 0x140931333: sete r13b
    r13 = t37;

    // 0x140931346: mov rdi, rcx
    rdi = v3701;

    // 0x140931349: mov r9, rcx
    r9 = v3701;

    // 0x140931353: mov rcx, rdi
    rcx = v3716;

    // 0x14093135a: mov r8, rdi
    r8 = v3716;

    // 0x14093136b: mov rbx, r8
    rbx = v3752;

    // 0x140931378: mov r8, r9
    r8 = v3707;

    // 0x14093137b: mov r10, r9
    r10 = v3707;

    // 0x140931385: mov rcx, r8
    rcx = v3771;

    // 0x14093138c: mov rdi, r8
    rdi = v3771;

    // 0x1409313b8: mov rcx, r9
    rcx = v3838;

    // 0x1409313bf: mov rsi, r9
    rsi = v3838;

    // 0x1409313d6: mov r14, rcx
    r14 = v3869;

    // 0x1409313fb: mov r8, r10
    r8 = v3762;

    // 0x140931405: mov rcx, r8
    rcx = v3929;

    // 0x14093140c: mov r9, r8
    r9 = v3929;

    // 0x140931448: and r13d, eax
    r13 = t38;

    // 0x140931464: mov r10, rsi
    r10 = v4065;

    // 0x140931467: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140931479: mov rdi, rax
    rdi = v4069;

    // 0x14093147c: xor rdi, rsi
    rdi = t39;

    // 0x14093147f: imul rdi, rsi
    rdi = t40;

    // 0x140931483: mov rcx, rdi
    rcx = v4082;

    // 0x140931486: shr rcx, 0x3c
    rcx = t41;

    // 0x14093148a: mov r14, rdi
    r14 = v4082;

    // 0x14093148d: shr r14, 0x20
    r14 = t42;

    // 0x140931491: shr r14, cl
    r14 = t43;

    // 0x140931494: xor r14, rdi
    r14 = t44;

    // 0x140931497: imul r14, rsi
    r14 = t45;

    // 0x1409314a5: mov r8, rax
    r8 = v4069;

    // 0x1409314a8: xor r8, rdi
    r8 = t46;

    // 0x1409314ab: imul r8, rdi
    r8 = t47;

    // 0x1409314af: mov rcx, r8
    rcx = v4133;

    // 0x1409314b2: shr rcx, 0x3c
    rcx = t48;

    // 0x1409314b6: mov rsi, r8
    rsi = v4133;

    // 0x1409314b9: shr rsi, 0x20
    rsi = t49;

    // 0x1409314bd: shr rsi, cl
    rsi = t50;

    // 0x1409314c0: xor rsi, r8
    rsi = t51;

    // 0x1409314c3: imul rsi, rdi
    rsi = t52;

    // 0x1409314c7: xor rsi, r14
    rsi = t53;

    // 0x1409314d4: mov r8, rax
    r8 = v4069;

    // 0x1409314de: xor r8, rdi
    r8 = t54;

    // 0x1409314e1: imul r8, rdi
    r8 = t55;

    // 0x1409314e5: mov rcx, r8
    rcx = v4202;

    // 0x1409314e8: shr rcx, 0x3c
    rcx = t56;

    // 0x1409314ec: mov r9, r8
    r9 = v4202;

    // 0x1409314ef: shr r9, 0x20
    r9 = t57;

    // 0x1409314f3: shr r9, cl
    r9 = t58;

    // 0x140931500: xor rcx, rsi
    rcx = t59;

    // 0x140931503: xor r9, r8
    r9 = t60;

    // 0x140931506: imul r9, rdi
    r9 = t61;

    // 0x14093150a: xor r9, r14
    r9 = t62;

    // 0x14093151e: xor rsi, r9
    rsi = t63;

    // 0x140931521: or rsi, rcx
    rsi = t64;

    // 0x14093152e: xor rax, rdi
    rax = t65;

    // 0x140931531: imul rax, rdi
    rax = t66;

    // 0x140931535: mov rcx, rax
    rcx = v4294;

    // 0x140931538: shr rcx, 0x3c
    rcx = t67;

    // 0x14093153c: mov r9, rax
    r9 = v4294;

    // 0x14093153f: shr r9, 0x20
    r9 = t68;

    // 0x140931543: shr r9, cl
    r9 = t69;

    // 0x140931546: xor r9, rax
    r9 = t70;

    // 0x140931549: imul r9, rdi
    r9 = t71;

    // 0x14093154d: xor r9, r14
    r9 = t72;

    // 0x14093155a: xor rdi, r9
    rdi = t73;

    // 0x14093156e: mov r8, qword ptr [rbp - 0x30]
    r8 = v2826;

    // 0x140931578: or rdi, rsi
    rdi = t74;

    // 0x14093157b: sete r9b
    r9 = t75;

    // 0x14093157f: mov rax, qword ptr [rbp - 0x20]
    rax = v3126;

    // 0x140931587: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3246;

    // 0x1409315a0: or rsi, qword ptr [rbp - 0x90]
    rsi = v3667;

    // 0x1409315b1: or rsi, rax
    rsi = v4466;

    // 0x1409315bb: mov rcx, r10
    rcx = v4350;

    // 0x1409315be: or rcx, r13
    rcx = v4017;

    // 0x1409315c8: mov rax, rdx
    rax = v4417;

    // 0x1409315ce: or rax, r9
    rax = v4526;

    // 0x1409315d1: or rax, rcx
    rax = t76;

    // 0x1409315de: imul rcx, rax
    rcx = t77;

    // 0x1409315ec: add rdx, rcx
    rdx = t78;

    // 0x1409315f9: imul rcx, rax
    rcx = t79;

    // 0x140931607: add rax, rcx
    rax = t80;

    // 0x14093160a: mov rsi, rax
    rsi = v4571;

    // 0x140931617: mov r13, r11
    r13 = v2807;

    // 0x140931682: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14093168a: add rcx, rdx
    rcx = t81;

    // 0x140931694: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2925;

    // 0x1409316ad: imul r14, qword ptr [rbp - 0x38]
    r14 = v4611;

    // 0x1409316f7: sub rax, rcx
    rax = v4804;

    // 0x14093170b: add r14, rcx
    r14 = v4830;

    // 0x140931712: add r14, rdx
    r14 = v4838;

    // 0x140931715: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140931721: mov rax, rcx
    rax = v4858;

    // 0x140931724: shr rax, 0x22
    rax = t82;

    // 0x140931728: mov r15, qword ptr [rbp - 0x80]
    r15 = v3039;

    // 0x140931730: mov rdi, r15
    rdi = v4880;

    // 0x14093173b: add rdi, rax
    rdi = v4882;

    // 0x14093173e: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140931750: mov r10, r11
    r10 = v4907;

    // 0x140931753: and r10, r8
    r10 = t83;

    // 0x140931760: and rcx, rax
    rcx = t84;

    // 0x140931769: mov rcx, rdi
    rcx = v4899;

    // 0x140931774: add rdi, rax
    rdi = v4936;

    // 0x140931779: mov rsi, rdi
    rsi = v4957;

    // 0x14093177f: add rsi, rsi
    rsi = v4975;

    // 0x140931782: lea rax, [rdi + r11]
    rax = v4907;

    // 0x140931786: mov rdx, rax
    rdx = v4990;

    // 0x140931789: sub rax, rsi
    rax = v4990;

    // 0x14093178f: mov rsi, rdi
    rsi = v4957;

    // 0x140931798: mov rcx, r11
    rcx = v4907;

    // 0x14093179b: shr r11, 0x23
    r11 = t85;

    // 0x1409317a6: and rdx, r8
    rdx = t86;

    // 0x1409317a9: shr rcx, 0x24
    rcx = t87;

    // 0x1409317b0: adc esi, ecx
    rsi = t88;

    // 0x1409317b2: and rax, r8
    rax = t89;

    // 0x1409317b8: sbb esi, edi
    rsi = t88;

    // 0x1409317ba: shl rsi, 0x24
    rsi = t90;

    // 0x1409317be: or rsi, rax
    rsi = t91;

    // 0x1409317c8: mov rax, r15
    rax = v4880;

    // 0x1409317f8: add rdx, rcx
    rdx = v5138;

    // 0x140931820: mov r15, rdx
    r15 = v5157;

    // 0x140931827: mov rax, rdx
    rax = v5157;

    // 0x140931868: mov r11, rdx
    r11 = v5157;

    // 0x1409318b3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409318be: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409318ca: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409318d6: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1409318e5: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1409318f4: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140931903: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140931912: mov rax, qword ptr [rbp - 0x88]
    rax = v2925;

    // 0x140931920: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2880;

    // 0x140931928: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4723;

    // 0x14093195d: mov rax, rdx
    rax = v5647;

    // 0x140931960: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5109;

    // 0x140931967: sub rax, rdx
    rax = t92;

    // 0x14093196a: imul rax, qword ptr [rbp - 0x38]
    rax = v5669;

    // 0x14093197c: add rax, rdx
    rax = t93;

    // 0x14093197f: sub rcx, rax
    rcx = t94;

    // 0x14093198c: add rdx, rcx
    rdx = t95;

    // 0x1409319a1: mov rsi, r10
    rsi = v5503;

    // 0x1409319a4: sub rsi, rax
    rsi = t96;

    // 0x1409319a7: add rsi, rcx
    rsi = t97;

    // 0x1409319aa: sub rsi, rdx
    rsi = v5739;

    // 0x1409319b7: add rcx, rsi
    rcx = t98;

    // 0x1409319ba: add rdx, rax
    rdx = v5690;

    // 0x1409319bd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2826;

    // 0x1409319c5: add rdx, rcx
    rdx = v5765;

    // 0x1409319e9: mov r11, qword ptr [rbp - 0x10]
    r11 = v2792;

    // 0x1409319f0: mov rdx, r9
    rdx = v5820;

    // 0x140931a06: imul rsi, rax
    rsi = v5840;

    // 0x140931a1a: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931a2f: mov rdx, r9
    rdx = v5820;

    // 0x140931a42: imul rsi, rax
    rsi = v5906;

    // 0x140931a56: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931a6b: mov rdx, r9
    rdx = v5820;

    // 0x140931a7e: imul rsi, rax
    rsi = v5970;

    // 0x140931a92: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931aa7: mov rdx, r9
    rdx = v5820;

    // 0x140931aba: imul rsi, rax
    rsi = v6034;

    // 0x140931ace: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931ae6: mov rdx, r9
    rdx = v5820;

    // 0x140931af9: imul rsi, rax
    rsi = v6098;

    // 0x140931b0d: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931b25: mov rdx, r9
    rdx = v5820;

    // 0x140931b38: imul rsi, rax
    rsi = v6162;

    // 0x140931b4c: mov rcx, qword ptr [rdx + rcx]
    rcx = v5555;

    // 0x140931b61: mov r10, r13
    r10 = v4583;

    // 0x140931b6b: mov rdx, r9
    rdx = v5820;

    // 0x140931b7e: imul rsi, rax
    rsi = v6239;

    // 0x140931b88: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4017;

    // 0x140931b8f: mov rdi, r12
    rdi = v6267;

    // 0x140931b92: mov r13, qword ptr [rbp - 0x90]
    r13 = v3667;

    // 0x140931b99: or rdi, r13
    rdi = t99;

    // 0x140931b9c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4417;

    // 0x140931ba0: or rbx, rdi
    rbx = t100;

    // 0x140931ba3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4858;

    // 0x140931baa: imul rbx, rdx
    rbx = t101;

    // 0x140931bc0: imul r8, rdx
    r8 = t102;

    // 0x140931bce: mov rdx, rbx
    rdx = v6291;

    // 0x140931bd1: imul rdx, rsi
    rdx = t103;

    // 0x140931bdc: add r8, rdx
    r8 = t104;

    // 0x140931be9: add r8, qword ptr [rdx + rcx]
    r8 = t105;

    // 0x140931c0a: imul rcx, rax
    rcx = v6370;

    // 0x140931c1e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3039;

    // 0x140931c22: xor rdx, rax
    rdx = v6398;

    // 0x140931c29: mov rcx, rdx
    rcx = v6409;

    // 0x140931c30: mov rsi, rdx
    rsi = v6409;

    // 0x140931c58: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3228;

    // 0x140931c6d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3373;

    // 0x140931c74: xor r11, rsi
    r11 = t106;

    // 0x140931c77: imul r11, rsi
    r11 = t107;

    // 0x140931c7b: mov rcx, r11
    rcx = v6506;

    // 0x140931c7e: shr rcx, 0x3c
    rcx = t108;

    // 0x140931c82: mov r14, r11
    r14 = v6506;

    // 0x140931c85: shr r14, 0x20
    r14 = t109;

    // 0x140931c89: shr r14, cl
    r14 = t110;

    // 0x140931c8c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3341;

    // 0x140931c96: xor r14, r11
    r14 = t111;

    // 0x140931c99: imul r14, rsi
    r14 = t112;

    // 0x140931c9d: xor r14, qword ptr [rbp - 0x170]
    r14 = t113;

    // 0x140931cb2: sub rsi, rax
    rsi = v6577;

    // 0x140931cb5: imul rsi, r13
    rsi = v6579;

    // 0x140931cb9: add rsi, rax
    rsi = v6587;

    // 0x140931cbc: sub r14, rsi
    r14 = t114;

    // 0x140931cc9: add rdx, r14
    rdx = t115;

    // 0x140931cd6: mov r14, qword ptr [rbp - 0x98]
    r14 = v3707;

    // 0x140931ce4: mov rcx, r14
    rcx = v6628;

    // 0x140931ceb: mov r9, r14
    r9 = v6628;

    // 0x140931cf5: imul rdx, r12
    rdx = t116;

    // 0x140931cf9: add rdx, rsi
    rdx = t117;

    // 0x140931d18: sub rax, rdx
    rax = t118;

    // 0x140931d1b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4453;

    // 0x140931d23: mov r14, r9
    r14 = v6680;

    // 0x140931d26: sub r14, rdx
    r14 = t119;

    // 0x140931d29: sub r14, rax
    r14 = v6716;

    // 0x140931d36: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4069;

    // 0x140931d3d: xor r13, r12
    r13 = t120;

    // 0x140931d40: imul r13, r12
    r13 = t121;

    // 0x140931d44: mov rcx, r13
    rcx = v6743;

    // 0x140931d47: shr rcx, 0x3c
    rcx = t122;

    // 0x140931d4b: mov rsi, r13
    rsi = v6743;

    // 0x140931d4e: shr rsi, 0x20
    rsi = t123;

    // 0x140931d52: shr rsi, cl
    rsi = t124;

    // 0x140931d5f: add rcx, r14
    rcx = t125;

    // 0x140931d62: xor rsi, r13
    rsi = t126;

    // 0x140931d65: imul rsi, r12
    rsi = t127;

    // 0x140931d69: xor rsi, qword ptr [rbp - 0x150]
    rsi = t128;

    // 0x140931d74: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4350;

    // 0x140931d83: add r14, rdx
    r14 = v6661;

    // 0x140931d86: mov r12, rsi
    r12 = v6793;

    // 0x140931d89: sub r12, rdx
    r12 = t129;

    // 0x140931d8c: sub r12, rax
    r12 = v6829;

    // 0x140931d8f: sub r12, rcx
    r12 = v6837;

    // 0x140931d9c: sub rax, r14
    rax = t130;

    // 0x140931d9f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4473;

    // 0x140931daa: sub r12, rax
    r12 = v6845;

    // 0x140931db7: add rcx, r12
    rcx = t131;

    // 0x140931dba: add r14, qword ptr [rbp - 0xe8]
    r14 = t132;

    // 0x140931dc1: add r14, rax
    r14 = v6887;

    // 0x140931dce: add rax, r14
    rax = t133;

    // 0x140931dd1: mov r12, qword ptr [rbp - 0x20]
    r12 = v4435;

    // 0x140931dd9: add rax, rcx
    rax = v6905;

    // 0x140931de0: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4656;

    // 0x140931de7: mov rax, qword ptr [rbp - 0xc8]
    rax = v5542;

    // 0x140931dee: add rax, r9
    rax = t134;

    // 0x140931df1: imul rax, rdi
    rax = t135;

    // 0x140931df5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4621;

    // 0x140931dfc: mov r14, qword ptr [rbp - 0x78]
    r14 = v2904;

    // 0x140931e03: sub r14, rax
    r14 = t136;

    // 0x140931e06: mov rcx, r10
    rcx = v6708;

    // 0x140931e09: or rcx, r15
    rcx = v6811;

    // 0x140931e1a: mov r10, qword ptr [rbp - 0x120]
    r10 = v5477;

    // 0x140931e21: imul rdx, r10
    rdx = t137;

    // 0x140931e25: add rdx, r9
    rdx = t138;

    // 0x140931e28: sub rdx, rax
    rdx = t139;

    // 0x140931e2f: sub r14, rdx
    r14 = v6966;

    // 0x140931e32: mov rcx, r14
    rcx = v7022;

    // 0x140931e3f: add r14, rcx
    r14 = t140;

    // 0x140931e53: mov rcx, r10
    rcx = v6996;

    // 0x140931e56: add rcx, r9
    rcx = t141;

    // 0x140931e59: sub rcx, rax
    rcx = t142;

    // 0x140931e5c: sub rcx, rdx
    rcx = v7073;

    // 0x140931e5f: add rax, r15
    rax = t143;

    // 0x140931e62: add rax, rdx
    rax = v7089;

    // 0x140931e65: mov rsi, r11
    rsi = v6863;

    // 0x140931e6c: sub rcx, r14
    rcx = v7081;

    // 0x140931e6f: add rax, r14
    rax = v7097;

    // 0x140931e76: add rax, rcx
    rax = v7119;

    // 0x140931e79: mov r9, qword ptr [rbp - 0x158]
    r9 = v4486;

    // 0x140931e80: mov r15, qword ptr [rbp - 0x40]
    r15 = v6537;

    // 0x140931e84: or r9, r15
    r9 = v7139;

    // 0x140931e87: or r9, r12
    r9 = v7143;

    // 0x140931e8a: mov r11, r12
    r11 = v6913;

    // 0x140931e8d: or r9, qword ptr [rbp - 0x160]
    r9 = t144;

    // 0x140931e94: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5529;

    // 0x140931e9b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5490;

    // 0x140931ea2: sub rdx, rcx
    rdx = t145;

    // 0x140931ea5: imul r9, rdx
    r9 = t146;

    // 0x140931ea9: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3998;

    // 0x140931eb7: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4583;

    // 0x140931ec4: add r9, rcx
    r9 = t147;

    // 0x140931ec7: mov r12, qword ptr [rbp - 0x98]
    r12 = v3707;

    // 0x140931ece: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6128;

    // 0x140931ed8: mov r10, r11
    r10 = v7157;

    // 0x140931edb: or r10, rsi
    r10 = v7105;

    // 0x140931ede: mov r13b, byte ptr [rbp - 1]
    r13 = t148;

    // 0x140931ef6: mov rdx, qword ptr [rdx + rbx]
    rdx = v5555;

    // 0x140931efa: mov r11, qword ptr [rbp - 0x130]
    r11 = v2673;

    // 0x140931f01: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6919;

    // 0x140931f10: setne al
    rax = t149;

    // 0x140931f13: or al, r13b
    rax = t149;

    // 0x140931f16: and al, r14b
    rax = t149;

    // 0x140931f1d: or r13, r10
    r13 = v7299;

    // 0x140931f20: imul r12, r13
    r12 = v7209;

    // 0x140931f38: mov rax, qword ptr [rbp - 0xa0]
    rax = v4858;

    // 0x140931f3f: imul rcx, rax
    rcx = t150;

    // 0x140931f43: mov rbx, rcx
    rbx = v7342;

    // 0x140931f46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6291;

    // 0x140931f54: imul rcx, r9
    rcx = t151;

    // 0x140931f58: add rcx, rbx
    rcx = t152;

    // 0x140931f5b: imul rax, r9
    rax = t153;

    // 0x140931f5f: add rax, qword ptr [rbp - 0x108]
    rax = t154;

    // 0x140931f66: mov r12, qword ptr [rbp - 0x18]
    r12 = v6976;

    // 0x140931f6e: add rcx, r8
    rcx = v7356;

    // 0x140931f71: sub rax, r8
    rax = v7368;

    // 0x140931f78: add rax, rcx
    rax = v7382;

    // 0x140931f7f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4069;

    // 0x140931f86: mov rbx, qword ptr [rbp - 0x118]
    rbx = v6064;

    // 0x140931f8d: sub rbx, r8
    rbx = t155;

    // 0x140931f94: mov r9, qword ptr [rbp - 0x88]
    r9 = v2925;

    // 0x140931f9b: sub r9, r8
    r9 = t156;

    // 0x140931fa8: imul rax, r8
    rax = t157;

    // 0x140931fac: add r8, rbx
    r8 = v7421;

    // 0x140931faf: sub r9, rbx
    r9 = v7439;

    // 0x140931fb2: sub rax, rbx
    rax = v7449;

    // 0x140931fb9: add r8, r9
    r8 = v7453;

    // 0x140931fbc: sub rax, r9
    rax = v7469;

    // 0x140931fc4: add rax, r8
    rax = v7481;

    // 0x140931fce: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5109;

    // 0x140931fd5: mov r9, rbx
    r9 = v7520;

    // 0x140931ff8: add rax, rbx
    rax = v7520;

    // 0x140931ffb: sub r8, rbx
    r8 = t158;

    // 0x140931ffe: mov r14, qword ptr [rbp - 0x58]
    r14 = v5647;

    // 0x140932002: add r14, r8
    r14 = t159;

    // 0x14093200f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3039;

    // 0x140932017: add r9, r8
    r9 = v7548;

    // 0x14093201a: add r8, rbx
    r8 = v7548;

    // 0x14093201d: imul r14, rdi
    r14 = t160;

    // 0x140932021: add rax, r14
    rax = t161;

    // 0x140932024: sub r9, r14
    r9 = t162;

    // 0x140932027: sub r8, r14
    r8 = t163;

    // 0x14093202e: add rax, r9
    rax = v7594;

    // 0x140932031: sub r8, r9
    r8 = v7610;

    // 0x140932038: add r8, rax
    r8 = v7622;

    // 0x140932042: mov rax, qword ptr [rbp - 0xf8]
    rax = v3373;

    // 0x140932049: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6192;

    // 0x14093204d: sub rax, rcx
    rax = t164;

    // 0x140932050: imul rax, r13
    rax = v7665;

    // 0x140932054: add rax, rcx
    rax = t165;

    // 0x14093205e: mov rax, qword ptr [rbp - 0x178]
    rax = v4639;

    // 0x14093206c: mov r8, qword ptr [rbp - 0x138]
    r8 = v5516;

    // 0x140932073: mov r9, qword ptr [rbp - 0x50]
    r9 = v5936;

    // 0x140932077: sub r9, r8
    r9 = t166;

    // 0x140932088: imul rax, r8
    rax = t167;

    // 0x14093208c: add r8, r9
    r8 = v7709;

    // 0x14093208f: sub rax, r9
    rax = v7727;

    // 0x140932096: add rax, r8
    rax = v7731;

    // 0x1409320a0: mov rax, qword ptr [rbp - 0x180]
    rax = v4675;

    // 0x1409320ae: mov rax, qword ptr [rbp - 0xa8]
    rax = v5529;

    // 0x1409320b5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5872;

    // 0x1409320b9: sub rax, rsi
    rax = t168;

    // 0x1409320bc: imul rax, r13
    rax = v7787;

    // 0x1409320c0: add rax, rsi
    rax = t169;

    // 0x1409320ca: mov rax, qword ptr [rbp - 0xc8]
    rax = v5542;

    // 0x1409320d1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6000;

    // 0x1409320d5: sub rax, rsi
    rax = t170;

    // 0x1409320d8: imul rax, r13
    rax = v7822;

    // 0x1409320dc: add rax, rsi
    rax = t171;

    // 0x1409320f0: mov r15, qword ptr [rbp - 0x98]
    r15 = v3707;

    // 0x1409320fa: add r8, r8
    r8 = v7857;

    // 0x14093210b: mov r10, rax
    r10 = v7874;

    // 0x14093210e: sub rax, r8
    rax = v7874;

    // 0x140932111: or rdi, r12
    rdi = v6273;

    // 0x140932114: mov rbx, qword ptr [rbp - 0x188]
    rbx = v4692;

    // 0x14093211b: imul rdi, rbx
    rdi = t172;

    // 0x14093212c: mov r14, r15
    r14 = v7855;

    // 0x140932163: sub rax, rdi
    rax = t173;

    // 0x140932166: mov r8, rbx
    r8 = v7893;

    // 0x140932169: sub r8, rdi
    r8 = t174;

    // 0x14093216c: add rdi, qword ptr [rbp - 0x78]
    rdi = t175;

    // 0x140932170: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4473;

    // 0x14093217b: sub r8, rax
    r8 = v8011;

    // 0x14093217e: add rdi, rax
    rdi = v8019;

    // 0x140932181: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4435;

    // 0x140932189: add rdi, r8
    rdi = v8041;

    // 0x140932193: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5464;

    // 0x14093219a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6449;

    // 0x1409321b2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6793;

    // 0x1409321b6: sub rdx, rsi
    rdx = t176;

    // 0x1409321bd: sub rdx, rcx
    rdx = v8100;

    // 0x1409321c0: mov rsi, rdx
    rsi = v8112;

    // 0x1409321cd: add rdx, rsi
    rdx = t177;

    // 0x1409321d0: add rcx, rax
    rcx = v8078;

    // 0x1409321e4: add rax, rdx
    rax = v8142;

    // 0x140932229: mov r10, qword ptr [rbp - 0x148]
    r10 = v5503;

    // 0x140932230: mov rdx, rdi
    rdx = v8074;

    // 0x140932243: add rcx, rax
    rcx = v8231;

    // 0x140932257: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6537;

    // 0x140932277: add rcx, rdx
    rcx = v8272;

    // 0x14093227a: imul rcx, qword ptr [rbp - 0x90]
    rcx = v8274;

    // 0x140932292: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t178;

    // 0x14093229a: sub rdx, rsi
    rdx = t179;

    // 0x1409322a7: add rdi, rdx
    rdi = t180;

    // 0x1409322ae: sub rdx, rdi
    rdx = v8308;

    // 0x1409322bb: add r8, rdx
    r8 = t181;

    // 0x1409322c2: sub rdx, r8
    rdx = v8330;

    // 0x1409322cf: add r9, rdx
    r9 = t182;

    // 0x1409322d6: add rax, r10
    rax = v8217;

    // 0x1409322dc: add rax, rsi
    rax = t183;

    // 0x1409322df: add rax, rdi
    rax = v8390;

    // 0x1409322e2: add rax, r8
    rax = v8398;

    // 0x1409322e5: add rax, r9
    rax = v8406;

    // 0x1409322f2: add rcx, rax
    rcx = t184;

    // 0x1409322f5: add rcx, qword ptr [rbp - 0x10]
    rcx = t185;

    // 0x1409322f9: mov r12, r11
    r12 = v7246;

    // 0x140932303: pop rbp
    rbp = v2057;

    // 0x1403a57cd: mov rsp, r12
    rsp = v8440;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7131;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7197;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7312;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7402;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7501;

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
    rax = v7642;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7677;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7696;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7751;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7770;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7799;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7834;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8055;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a57dd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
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
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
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
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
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

    // 0x140450158: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141733e0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141733e1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14093103d: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140931050: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140931070: cmp r11, rax
    *(bytes<0>*)<sym> = 0x628ec1622d3a85fe;

    // 0x140931079: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x1409310ab: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2880;

    // 0x1409310bf: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2904;

    // 0x1409310d0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x65;
    *(uint8_t*)0x7fff001fedae = 0x1c;
    *(uint8_t*)0x7fff001fedad = 0xa7;
    *(uint8_t*)0x7fff001fedac = 0x90;
    *(uint8_t*)0x7fff001fedab = 0xe2;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x6b;
    *(uint64_t*)0x7fff001feda8 = v2925;

    // 0x1409310e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10c0dce7d607a292;

    // 0x1409310f9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa00cfbd6ebc22b1c;

    // 0x140931173: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3108;

    // 0x14093117a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3126;

    // 0x14093118b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3039;

    // 0x1409311b1: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3077;

    // 0x1409311c4: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3228;

    // 0x1409311cb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3246;

    // 0x14093120c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8fc0f54ce1707e0b;

    // 0x140931213: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3341;

    // 0x14093121a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x14093129b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t270;
    *(uint8_t*)0x7fff001fed3e = t271;
    *(uint8_t*)0x7fff001fed3d = t272;
    *(uint8_t*)0x7fff001fed3c = t273;
    *(uint8_t*)0x7fff001fed3b = t274;
    *(uint8_t*)0x7fff001fed3a = t275;
    *(uint8_t*)0x7fff001fed39 = t276;
    *(uint64_t*)0x7fff001fed38 = v3373;

    // 0x1409312c7: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t277;
    *(uint8_t*)0x7fff001fecc6 = t278;
    *(uint8_t*)0x7fff001fecc5 = t279;
    *(uint8_t*)0x7fff001fecc4 = t280;
    *(uint8_t*)0x7fff001fecc3 = t281;
    *(uint8_t*)0x7fff001fecc2 = t282;
    *(uint8_t*)0x7fff001fecc1 = t283;
    *(uint64_t*)0x7fff001fecc0 = v3458;

    // 0x140931320: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2963;

    // 0x140931326: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3667;

    // 0x1409313aa: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3707;

    // 0x1409313d9: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xae;
    *(uint8_t*)0x7fff001fec9e = 0xba;
    *(uint8_t*)0x7fff001fec9d = 0x59;
    *(uint8_t*)0x7fff001fec9c = 0xba;
    *(uint8_t*)0x7fff001fec9b = 0x44;
    *(uint8_t*)0x7fff001fec9a = 0xb;
    *(uint8_t*)0x7fff001fec99 = 0xec;
    *(uint64_t*)0x7fff001fec98 = v3869;

    // 0x1409313ea: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0xef;
    *(uint8_t*)0x7fff001fecce = 0xba;
    *(uint8_t*)0x7fff001feccd = 0x1d;
    *(uint8_t*)0x7fff001feccc = 0x6b;
    *(uint8_t*)0x7fff001feccb = 0x34;
    *(uint8_t*)0x7fff001fecca = 0xb2;
    *(uint8_t*)0x7fff001fecc9 = 0x20;
    *(uint64_t*)0x7fff001fecc8 = v3756;

    // 0x140931423: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x6f;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0x4a;
    *(uint8_t*)0x7fff001fec94 = 0x8f;
    *(uint8_t*)0x7fff001fec93 = 0x5b;
    *(uint8_t*)0x7fff001fec92 = 0xce;
    *(uint8_t*)0x7fff001fec91 = 0x84;
    *(uint64_t*)0x7fff001fec90 = v3960;

    // 0x140931441: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x1a;
    *(uint8_t*)0x7fff001feca6 = 0x66;
    *(uint8_t*)0x7fff001feca5 = 0x9e;
    *(uint8_t*)0x7fff001feca4 = 0x8c;
    *(uint8_t*)0x7fff001feca3 = 0xd0;
    *(uint8_t*)0x7fff001feca2 = 0x57;
    *(uint8_t*)0x7fff001feca1 = 0x1a;
    *(uint64_t*)0x7fff001feca0 = v3998;

    // 0x140931448: and r13d, eax
    *(bytes<0>*)<sym> = t284;

    // 0x14093144b: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t285;
    *(uint8_t*)0x7fff001fed86 = t286;
    *(uint8_t*)0x7fff001fed85 = t287;
    *(uint8_t*)0x7fff001fed84 = t288;
    *(uint8_t*)0x7fff001fed83 = t289;
    *(uint8_t*)0x7fff001fed82 = t290;
    *(uint8_t*)0x7fff001fed81 = t291;
    *(uint64_t*)0x7fff001fed80 = v4017;

    // 0x1409314d7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t292;
    *(uint8_t*)0x7fff001fed46 = t293;
    *(uint8_t*)0x7fff001fed45 = t294;
    *(uint8_t*)0x7fff001fed44 = t295;
    *(uint8_t*)0x7fff001fed43 = t296;
    *(uint8_t*)0x7fff001fed42 = t297;
    *(uint8_t*)0x7fff001fed41 = t298;
    *(uint64_t*)0x7fff001fed40 = v4069;

    // 0x14093150d: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t299;
    *(uint8_t*)0x7fff001fece6 = t300;
    *(uint8_t*)0x7fff001fece5 = t301;
    *(uint8_t*)0x7fff001fece4 = t302;
    *(uint8_t*)0x7fff001fece3 = t303;
    *(uint8_t*)0x7fff001fece2 = t304;
    *(uint8_t*)0x7fff001fece1 = t305;
    *(uint64_t*)0x7fff001fece0 = v4118;

    // 0x140931560: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4350;

    // 0x140931567: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2982;

    // 0x14093158e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4417;

    // 0x140931595: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4435;

    // 0x14093159c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4453;

    // 0x1409315aa: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4473;

    // 0x1409315b4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4486;

    // 0x1409315c1: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t306;
    *(uint8_t*)0x7fff001fecd6 = t307;
    *(uint8_t*)0x7fff001fecd5 = t308;
    *(uint8_t*)0x7fff001fecd4 = t309;
    *(uint8_t*)0x7fff001fecd3 = t289;
    *(uint8_t*)0x7fff001fecd2 = t290;
    *(uint8_t*)0x7fff001fecd1 = t291;
    *(uint64_t*)0x7fff001fecd0 = v4506;

    // 0x140931647: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xe6;
    *(uint8_t*)0x7fff001fecf6 = 0x16;
    *(uint8_t*)0x7fff001fecf5 = 0x12;
    *(uint8_t*)0x7fff001fecf4 = 0x4;
    *(uint8_t*)0x7fff001fecf3 = 0x76;
    *(uint8_t*)0x7fff001fecf2 = 0xb1;
    *(uint8_t*)0x7fff001fecf1 = 0x84;
    *(uint64_t*)0x7fff001fecf0 = v4621;

    // 0x140931657: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4639;

    // 0x14093166b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xf5;
    *(uint8_t*)0x7fff001fed66 = 0xd3;
    *(uint8_t*)0x7fff001fed65 = 0x75;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0xcb;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0x27;
    *(uint64_t*)0x7fff001fed60 = v4656;

    // 0x14093167b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4675;

    // 0x14093168d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t310;
    *(uint8_t*)0x7fff001fecae = t311;
    *(uint8_t*)0x7fff001fecad = t312;
    *(uint8_t*)0x7fff001fecac = t313;
    *(uint8_t*)0x7fff001fecab = t314;
    *(uint8_t*)0x7fff001fecaa = t315;
    *(uint8_t*)0x7fff001feca9 = t316;
    *(uint64_t*)0x7fff001feca8 = v4692;

    // 0x1409316a9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4723;

    // 0x1409316bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa00cfbd6ebc22b1b;

    // 0x1409316bf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14093171a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t317;
    *(uint8_t*)0x7fff001fed96 = t318;
    *(uint8_t*)0x7fff001fed95 = t319;
    *(uint8_t*)0x7fff001fed94 = t320;
    *(uint8_t*)0x7fff001fed93 = t321;
    *(uint8_t*)0x7fff001fed92 = t322;
    *(uint8_t*)0x7fff001fed91 = t323;
    *(uint64_t*)0x7fff001fed90 = v4858;

    // 0x1409317ad: cmp rdx, r10
    *(bytes<0>*)<sym> = t324;

    // 0x1409317b0: adc esi, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x1409317b5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409317c1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t326;
    *(uint8_t*)0x7fff001fed7e = t327;
    *(uint8_t*)0x7fff001fed7d = t328;
    *(uint8_t*)0x7fff001fed7c = t329;
    *(uint8_t*)0x7fff001fed7b = t330;
    *(uint8_t*)0x7fff001fed7a = t331;
    *(uint8_t*)0x7fff001fed79 = t332;
    *(uint64_t*)0x7fff001fed78 = v5109;

    // 0x140931836: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093183f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093187f: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140931891: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093189e: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409318a9: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409318ac: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1409318b7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x36;
    *(uint8_t*)0x7fff001fed4e = 0x7f;
    *(uint8_t*)0x7fff001fed4d = 0xa0;
    *(uint8_t*)0x7fff001fed4c = 0x48;
    *(uint8_t*)0x7fff001fed4b = 0xe4;
    *(uint8_t*)0x7fff001fed4a = 0x62;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v5464;

    // 0x1409318c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t333;
    *(uint8_t*)0x7fff001fed16 = t334;
    *(uint8_t*)0x7fff001fed15 = t335;
    *(uint8_t*)0x7fff001fed14 = t336;
    *(uint8_t*)0x7fff001fed13 = t337;
    *(uint8_t*)0x7fff001fed12 = t338;
    *(uint8_t*)0x7fff001fed11 = t339;
    *(uint64_t*)0x7fff001fed10 = v5477;

    // 0x1409318cf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t340;
    *(uint8_t*)0x7fff001fed0e = t341;
    *(uint8_t*)0x7fff001fed0d = t342;
    *(uint8_t*)0x7fff001fed0c = t343;
    *(uint8_t*)0x7fff001fed0b = t344;
    *(uint8_t*)0x7fff001fed0a = t345;
    *(uint8_t*)0x7fff001fed09 = t346;
    *(uint64_t*)0x7fff001fed08 = v5490;

    // 0x1409318de: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v5503;

    // 0x1409318ed: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t347;
    *(uint8_t*)0x7fff001fecfe = t348;
    *(uint8_t*)0x7fff001fecfd = t349;
    *(uint8_t*)0x7fff001fecfc = t350;
    *(uint8_t*)0x7fff001fecfb = t351;
    *(uint8_t*)0x7fff001fecfa = t352;
    *(uint8_t*)0x7fff001fecf9 = t353;
    *(uint64_t*)0x7fff001fecf8 = v5516;

    // 0x1409318fc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v5529;

    // 0x14093190b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t361;
    *(uint8_t*)0x7fff001fed6e = t362;
    *(uint8_t*)0x7fff001fed6d = t363;
    *(uint8_t*)0x7fff001fed6c = t364;
    *(uint8_t*)0x7fff001fed6b = t365;
    *(uint8_t*)0x7fff001fed6a = t366;
    *(uint8_t*)0x7fff001fed69 = t367;
    *(uint64_t*)0x7fff001fed68 = v5542;

    // 0x140931924: mov qword ptr [rsi + r9], rax
    *(uint64_t*)0x7fff001fed30 = v5555;

    // 0x14093192c: mov qword ptr [rsi + r9], rax
    *(uint8_t*)0x7fff001fed37 = 0x65;
    *(uint8_t*)0x7fff001fed36 = 0x1c;
    *(uint8_t*)0x7fff001fed35 = 0xa7;
    *(uint8_t*)0x7fff001fed34 = 0x90;
    *(uint8_t*)0x7fff001fed33 = 0xe2;
    *(uint8_t*)0x7fff001fed32 = 0x9;
    *(uint8_t*)0x7fff001fed31 = 0x6b;
    *(uint64_t*)0x7fff001fed30 = v5555;

    // 0x140931959: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x7;
    *(uint8_t*)0x7fff001fedde = 0x4e;
    *(uint8_t*)0x7fff001feddd = 0xd7;
    *(uint8_t*)0x7fff001feddc = 0x7e;
    *(uint8_t*)0x7fff001feddb = 0xd1;
    *(uint8_t*)0x7fff001fedda = 0x9d;
    *(uint8_t*)0x7fff001fedd9 = 0x35;
    *(uint64_t*)0x7fff001fedd8 = v5647;

    // 0x1409319d2: mov qword ptr [rax + r14], rdx
    *(uint8_t*)0x7fff001ff00f = t368;
    *(uint8_t*)0x7fff001ff00e = t369;
    *(uint8_t*)0x7fff001ff00d = t370;
    *(uint8_t*)0x7fff001ff00c = t371;
    *(uint8_t*)0x7fff001ff00b = t372;
    *(uint8_t*)0x7fff001ff00a = t373;
    *(uint8_t*)0x7fff001ff009 = t374;
    *(uint64_t*)0x7fff001ff008 = v5779;

    // 0x140931a1e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x65;
    *(uint8_t*)0x7fff001fedfe = 0x1c;
    *(uint8_t*)0x7fff001fedfd = 0xa7;
    *(uint8_t*)0x7fff001fedfc = 0x90;
    *(uint8_t*)0x7fff001fedfb = 0xe2;
    *(uint8_t*)0x7fff001fedfa = 0x9;
    *(uint8_t*)0x7fff001fedf9 = 0x6b;
    *(uint64_t*)0x7fff001fedf8 = v5872;

    // 0x140931a5a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0x1c;
    *(uint8_t*)0x7fff001fede5 = 0xa7;
    *(uint8_t*)0x7fff001fede4 = 0x90;
    *(uint8_t*)0x7fff001fede3 = 0xe2;
    *(uint8_t*)0x7fff001fede2 = 0x9;
    *(uint8_t*)0x7fff001fede1 = 0x6b;
    *(uint64_t*)0x7fff001fede0 = v5936;

    // 0x140931a96: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x65;
    *(uint8_t*)0x7fff001fee06 = 0x1c;
    *(uint8_t*)0x7fff001fee05 = 0xa7;
    *(uint8_t*)0x7fff001fee04 = 0x90;
    *(uint8_t*)0x7fff001fee03 = 0xe2;
    *(uint8_t*)0x7fff001fee02 = 0x9;
    *(uint8_t*)0x7fff001fee01 = 0x6b;
    *(uint64_t*)0x7fff001fee00 = v6000;

    // 0x140931ad2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x65;
    *(uint8_t*)0x7fff001fed1e = 0x1c;
    *(uint8_t*)0x7fff001fed1d = 0xa7;
    *(uint8_t*)0x7fff001fed1c = 0x90;
    *(uint8_t*)0x7fff001fed1b = 0xe2;
    *(uint8_t*)0x7fff001fed1a = 0x9;
    *(uint8_t*)0x7fff001fed19 = 0x6b;
    *(uint64_t*)0x7fff001fed18 = v6064;

    // 0x140931b11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x65;
    *(uint8_t*)0x7fff001fed26 = 0x1c;
    *(uint8_t*)0x7fff001fed25 = 0xa7;
    *(uint8_t*)0x7fff001fed24 = 0x90;
    *(uint8_t*)0x7fff001fed23 = 0xe2;
    *(uint8_t*)0x7fff001fed22 = 0x9;
    *(uint8_t*)0x7fff001fed21 = 0x6b;
    *(uint64_t*)0x7fff001fed20 = v6128;

    // 0x140931b50: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x65;
    *(uint8_t*)0x7fff001fedee = 0x1c;
    *(uint8_t*)0x7fff001feded = 0xa7;
    *(uint8_t*)0x7fff001fedec = 0x90;
    *(uint8_t*)0x7fff001fedeb = 0xe2;
    *(uint8_t*)0x7fff001fedea = 0x9;
    *(uint8_t*)0x7fff001fede9 = 0x6b;
    *(uint64_t*)0x7fff001fede8 = v6192;

    // 0x140931b64: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x2a;
    *(uint8_t*)0x7fff001fed76 = 0x2b;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0xd5;
    *(uint8_t*)0x7fff001fed73 = 0x6a;
    *(uint8_t*)0x7fff001fed72 = 0x5b;
    *(uint8_t*)0x7fff001fed71 = 0x39;
    *(uint64_t*)0x7fff001fed70 = v4583;

    // 0x140931bae: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t375;
    *(uint8_t*)0x7fff001fee0e = t376;
    *(uint8_t*)0x7fff001fee0d = t377;
    *(uint8_t*)0x7fff001fee0c = t378;
    *(uint8_t*)0x7fff001fee0b = t379;
    *(uint8_t*)0x7fff001fee0a = t380;
    *(uint8_t*)0x7fff001fee09 = t381;
    *(uint64_t*)0x7fff001fee08 = v6291;

    // 0x140931bd5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t382;
    *(uint8_t*)0x7fff001fed2e = t383;
    *(uint8_t*)0x7fff001fed2d = t384;
    *(uint8_t*)0x7fff001fed2c = t385;
    *(uint8_t*)0x7fff001fed2b = t386;
    *(uint8_t*)0x7fff001fed2a = t387;
    *(uint8_t*)0x7fff001fed29 = t388;
    *(uint64_t*)0x7fff001fed28 = v6318;

    // 0x140931c45: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x15;
    *(uint8_t*)0x7fff001fedd6 = 0xe2;
    *(uint8_t*)0x7fff001fedd5 = 0xe0;
    *(uint8_t*)0x7fff001fedd4 = 0x4d;
    *(uint8_t*)0x7fff001fedd3 = 0x10;
    *(uint8_t*)0x7fff001fedd2 = 0x4c;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v6449;

    // 0x140931c92: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6537;

    // 0x140931d0a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x56;
    *(uint8_t*)0x7fff001fedc6 = 0x3b;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0xcd;
    *(uint8_t*)0x7fff001fedc3 = 0x19;
    *(uint8_t*)0x7fff001fedc2 = 0x50;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v6680;

    // 0x140931d70: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t389;
    *(uint8_t*)0x7fff001fedce = t390;
    *(uint8_t*)0x7fff001fedcd = t391;
    *(uint8_t*)0x7fff001fedcc = t392;
    *(uint8_t*)0x7fff001fedcb = t393;
    *(uint8_t*)0x7fff001fedca = t394;
    *(uint8_t*)0x7fff001fedc9 = t395;
    *(uint64_t*)0x7fff001fedc8 = v6793;

    // 0x140931ddc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t396;
    *(uint8_t*)0x7fff001fee26 = t397;
    *(uint8_t*)0x7fff001fee25 = t398;
    *(uint8_t*)0x7fff001fee24 = t399;
    *(uint8_t*)0x7fff001fee23 = t400;
    *(uint8_t*)0x7fff001fee22 = t401;
    *(uint8_t*)0x7fff001fee21 = t402;
    *(uint64_t*)0x7fff001fee20 = v6919;

    // 0x140931e0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6976;

    // 0x140931e4f: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xa;
    *(uint8_t*)0x7fff001fedbe = 0x2c;
    *(uint8_t*)0x7fff001fedbd = 0x8a;
    *(uint8_t*)0x7fff001fedbc = 0x75;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0x45;
    *(uint8_t*)0x7fff001fedb9 = 0xd8;
    *(uint64_t*)0x7fff001fedb8 = v7044;

    // 0x140931f05: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v7248;

    // 0x140931f08: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v7131;

    // 0x140931f0c: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v7197;

    // 0x140931f27: mov qword ptr [r11 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7312;

    // 0x140931f7b: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t424;
    *(uint8_t*)0x7fff001fee96 = t425;
    *(uint8_t*)0x7fff001fee95 = t426;
    *(uint8_t*)0x7fff001fee94 = t427;
    *(uint8_t*)0x7fff001fee93 = t428;
    *(uint8_t*)0x7fff001fee92 = t429;
    *(uint8_t*)0x7fff001fee91 = t430;
    *(uint64_t*)0x7fff001fee90 = v7402;

    // 0x140931fc7: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t431;
    *(uint8_t*)0x7fff001feece = t432;
    *(uint8_t*)0x7fff001feecd = t433;
    *(uint8_t*)0x7fff001feecc = t434;
    *(uint8_t*)0x7fff001feecb = t435;
    *(uint8_t*)0x7fff001feeca = t436;
    *(uint8_t*)0x7fff001feec9 = t437;
    *(uint64_t*)0x7fff001feec8 = v7501;

    // 0x14093203b: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t438;
    *(uint8_t*)0x7fff001fef36 = t439;
    *(uint8_t*)0x7fff001fef35 = t440;
    *(uint8_t*)0x7fff001fef34 = t441;
    *(uint8_t*)0x7fff001fef33 = t442;
    *(uint8_t*)0x7fff001fef32 = t443;
    *(uint8_t*)0x7fff001fef31 = t444;
    *(uint64_t*)0x7fff001fef30 = v7642;

    // 0x140932057: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t445;
    *(uint8_t*)0x7fff001fef3e = t446;
    *(uint8_t*)0x7fff001fef3d = t447;
    *(uint8_t*)0x7fff001fef3c = t448;
    *(uint8_t*)0x7fff001fef3b = t449;
    *(uint8_t*)0x7fff001fef3a = t450;
    *(uint8_t*)0x7fff001fef39 = t451;
    *(uint64_t*)0x7fff001fef38 = v7677;

    // 0x140932065: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7696;

    // 0x140932099: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v7751;

    // 0x1409320a7: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7770;

    // 0x1409320c3: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v7799;

    // 0x1409320df: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v7834;

    // 0x14093213e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x400;

    // 0x140932148: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093218c: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v8055;

    // 0x1409321e7: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0x15;
    *(uint8_t*)0x7fff001fefdc = 0x4d;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0x1a;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v8154;

    // 0x14093220c: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0x77;
    *(uint8_t*)0x7fff001fefe5 = 0x93;
    *(uint8_t*)0x7fff001fefe4 = 0x9e;
    *(uint8_t*)0x7fff001fefe3 = 0x87;
    *(uint8_t*)0x7fff001fefe2 = 0xb7;
    *(uint8_t*)0x7fff001fefe1 = 0x6f;
    *(uint64_t*)0x7fff001fefe0 = v8184;

    // 0x140932246: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0x4b;
    *(uint64_t*)0x7fff001fefe8 = v8239;

    // 0x1403a57d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x1403a57d5;

    // 0x1403a57dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x57;
    *(uint64_t*)0x7fff001feff8 = 0x1403a57e1;

    // 0x74ed77ed19d351b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t480;
    *(uint8_t*)0x74ed77ed19d351b = t480;

    // 0x74ed77ed19d351d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t481;
    *(uint8_t*)0x74ed77ed19d351b = t481;

    // 0x74ed77ed19d351f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t482;
    *(uint8_t*)0x74ed77ed19d351b = t482;

    // 0x74ed77ed19d3521: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t483;
    *(uint8_t*)0x74ed77ed19d351b = t483;

    // 0x74ed77ed19d3523: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t484;
    *(uint8_t*)0x74ed77ed19d351b = t484;

    // 0x74ed77ed19d3525: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t485;
    *(uint8_t*)0x74ed77ed19d351b = t485;

    // 0x74ed77ed19d3527: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t486;
    *(uint8_t*)0x74ed77ed19d351b = t486;

    // 0x74ed77ed19d3529: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t487;
    *(uint8_t*)0x74ed77ed19d351b = t487;

    // 0x74ed77ed19d352b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t488;
    *(uint8_t*)0x74ed77ed19d351b = t488;

    // 0x74ed77ed19d352d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t489;
    *(uint8_t*)0x74ed77ed19d351b = t489;

    // 0x74ed77ed19d352f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t490;
    *(uint8_t*)0x74ed77ed19d351b = t490;

    // 0x74ed77ed19d3531: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t491;
    *(uint8_t*)0x74ed77ed19d351b = t491;

    // 0x74ed77ed19d3533: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t492;
    *(uint8_t*)0x74ed77ed19d351b = t492;

    // 0x74ed77ed19d3535: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t493;
    *(uint8_t*)0x74ed77ed19d351b = t493;

    // 0x74ed77ed19d3537: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t494;
    *(uint8_t*)0x74ed77ed19d351b = t494;

    // 0x74ed77ed19d3539: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t495;
    *(uint8_t*)0x74ed77ed19d351b = t495;

    // 0x74ed77ed19d353b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t496;
    *(uint8_t*)0x74ed77ed19d351b = t496;

    // 0x74ed77ed19d353d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t497;
    *(uint8_t*)0x74ed77ed19d351b = t497;

    // 0x74ed77ed19d353f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t498;
    *(uint8_t*)0x74ed77ed19d351b = t498;

    // 0x74ed77ed19d3541: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t499;
    *(uint8_t*)0x74ed77ed19d351b = t499;

    // 0x74ed77ed19d3543: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t500;
    *(uint8_t*)0x74ed77ed19d351b = t500;

    // 0x74ed77ed19d3545: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t501;
    *(uint8_t*)0x74ed77ed19d351b = t501;

    // 0x74ed77ed19d3547: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t502;
    *(uint8_t*)0x74ed77ed19d351b = t502;

    // 0x74ed77ed19d3549: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t503;
    *(uint8_t*)0x74ed77ed19d351b = t503;

    // 0x74ed77ed19d354b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t504;
    *(uint8_t*)0x74ed77ed19d351b = t504;

    // 0x74ed77ed19d354d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t505;
    *(uint8_t*)0x74ed77ed19d351b = t505;

    // 0x74ed77ed19d354f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t506;
    *(uint8_t*)0x74ed77ed19d351b = t506;

    // 0x74ed77ed19d3551: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t507;
    *(uint8_t*)0x74ed77ed19d351b = t507;

    // 0x74ed77ed19d3553: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t508;
    *(uint8_t*)0x74ed77ed19d351b = t508;

    // 0x74ed77ed19d3555: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t509;
    *(uint8_t*)0x74ed77ed19d351b = t509;

    // 0x74ed77ed19d3557: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t510;
    *(uint8_t*)0x74ed77ed19d351b = t510;

    // 0x74ed77ed19d3559: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t511;
    *(uint8_t*)0x74ed77ed19d351b = t511;

    // 0x74ed77ed19d355b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t512;
    *(uint8_t*)0x74ed77ed19d351b = t512;

    // 0x74ed77ed19d355d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t513;
    *(uint8_t*)0x74ed77ed19d351b = t513;

    // 0x74ed77ed19d355f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t514;
    *(uint8_t*)0x74ed77ed19d351b = t514;

    // 0x74ed77ed19d3561: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t515;
    *(uint8_t*)0x74ed77ed19d351b = t515;

    // 0x74ed77ed19d3563: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t516;
    *(uint8_t*)0x74ed77ed19d351b = t516;

    // 0x74ed77ed19d3565: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t517;
    *(uint8_t*)0x74ed77ed19d351b = t517;

    // 0x74ed77ed19d3567: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t518;
    *(uint8_t*)0x74ed77ed19d351b = t518;

    // 0x74ed77ed19d3569: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t519;
    *(uint8_t*)0x74ed77ed19d351b = t519;

    // 0x74ed77ed19d356b: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t520;
    *(uint8_t*)0x74ed77ed19d351b = t520;

    // 0x74ed77ed19d356d: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t521;
    *(uint8_t*)0x74ed77ed19d351b = t521;

    // 0x74ed77ed19d356f: add byte ptr [rax], al
    *(uint8_t*)0x74ed77ed19d351b = t522;
    *(uint8_t*)0x74ed77ed19d351b = t522;
```
