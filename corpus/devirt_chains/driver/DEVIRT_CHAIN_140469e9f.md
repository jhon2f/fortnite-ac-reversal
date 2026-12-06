# Devirtualized pseudocode — chain driver_140469e9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140469e9f` |
| seed | `0x527ffd753bfe91f2` |
| insns_emulated | `3834` |
| expected_insns | `1162` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fd1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1106 |
| raw mem_writes | 6389 |
| stmts after lifting | 2359 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fd20
```

## CSE common sub-expressions

```
    t1 = (v3399 + v3614)
    t2 = zext<?>(v4412)
    t3 = zext<?>(v4415)
    t4 = zext<?>(v4423)
    t5 = zext<?>(v4431)
    t6 = zext<?>(v4434)
    t7 = zext<?>(v4444)
    t8 = zext<?>(v4452)
    t9 = zext<?>(v4464)
   t10 = zext<?>(v4472)
   t11 = zext<?>(v4490)
   t12 = zext<?>(v4501)
   t13 = zext<?>(v4504)
   t14 = zext<?>(v4514)
   t15 = (v4410 >> 0x16)
   t16 = zext<?>(v4529)
   t17 = zext<?>(v4537)
   t18 = zext<?>(v4540)
   t19 = zext<?>(v4548)
   t20 = zext<?>(v4556)
   t21 = zext<?>(v4566)
   t22 = zext<?>(v4574)
   t23 = zext<?>(v4582)
   t24 = zext<?>(v4590)
   t25 = zext<?>(v4606)
   t26 = zext<?>(v4634)
   t27 = concat(0x0, ((v4651 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v4659)
   t29 = concat(0x0, (((~(v4676) & ~(v4680)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4684)
   t31 = zext<?>(v4689)
   t32 = (v4690 << 0x16)
   t33 = (v4660 | v4700)
   t34 = zext<?>(v4716)
   t35 = concat(0x0, ((v4736 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4740)
   t37 = zext<?>(v4748)
   t38 = zext<?>(v4757)
   t39 = zext<?>(v4765)
   t40 = concat(0x0, ((v4788 == 0) ? 0x1 : 0x0))
   t41 = zext<?>(v4792)
   t42 = zext<?>(v4800)
   t43 = (v4810 >> 0x2c)
   t44 = zext<?>(v4819)
   t45 = zext<?>(v4827)
   t46 = zext<?>(v4835)
   t47 = zext<?>(v4843)
   t48 = zext<?>(v4853)
   t49 = zext<?>(v4861)
   t50 = concat(0x0, (((~(v4878) & ~(v4882)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4911)
   t52 = concat(0xf95e7944271ab8, (((~(v4935) & ~(v4939)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((((~(v4676) & ~(v4680)) == 1) ? 0x1 : 0x0) | (((~(v4935) & ~(v4939)) == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v4951)
   t55 = zext<?>(v4956)
   t56 = zext<?>(v4964)
   t57 = zext<?>(v4973)
   t58 = zext<?>(v4993)
   t59 = zext<?>(v5002)
   t60 = (v5003 << 0x2c)
   t61 = (v4707 & v5018)
   t62 = (v5020 | v5011)
   t63 = (v4607 << 0x16)
   t64 = (v5041 | v5034)
   t65 = (v5043 & v5018)
   t66 = (v5068 >> 0x26)
   t67 = zext<?>(v5077)
   t68 = zext<?>(v5087)
   t69 = (v5088 << 0x2c)
   t70 = (v5095 | v5050)
   t71 = (v5102 - v5027)
   t72 = (v5109 * v5078)
   t73 = (v5117 + v5027)
   t74 = (v6937 ^ v6933)
   t75 = (v6939 * v6933)
   t76 = (v6950 >> 0x3c)
   t77 = (v6959 >> 0x20)
   t78 = (v6961 >> (zext<64>(extract<7:0>(v6952)) & 0x3f))
   t79 = (v6968 ^ v6946)
   t80 = (v6984 ^ v6982)
   t81 = (v6986 * v6982)
   t82 = (v6997 >> 0x3c)
   t83 = (v7006 >> 0x20)
   t84 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
   t85 = (v6975 * v6933)
   t86 = (v7015 ^ v6993)
   t87 = (v7026 * v6982)
   t88 = (v7022 ^ v7033)
   t89 = (v7046 ^ v7044)
   t90 = (v7048 * v7044)
   t91 = (v7059 >> 0x3c)
   t92 = (v7068 >> 0x20)
   t93 = (v7070 >> (zext<64>(extract<7:0>(v7061)) & 0x3f))
   t94 = (v7084 ^ v7037)
   t95 = (v7077 ^ v7055)
   t96 = (v7093 * v7044)
   t97 = (v7100 ^ v7033)
   t98 = (v7111 ^ v7104)
   t99 = (v7113 | v7086)
  t100 = concat(extract<63:8>(v7175), ((v7180 == 1) ? 0x1 : 0x0))
  t101 = (v7186 ^ v7184)
  t102 = (v7188 * v7184)
  t103 = (v7199 >> 0x3c)
  t104 = (v7208 >> 0x20)
  t105 = (v7210 >> (zext<64>(extract<7:0>(v7201)) & 0x3f))
  t106 = (v7217 ^ v7195)
  t107 = (v7224 * v7184)
  t108 = concat(extract<63:8>(v7175), 0x0)
  t109 = (v7231 ^ v7033)
  t110 = concat(0x0, ((v7266 == 1) ? 0x1 : 0x0))
  t111 = (v6935 ^ v7272)
  t112 = (v7274 * v7272)
  t113 = (v7285 >> 0x3c)
  t114 = (v7294 >> 0x20)
  t115 = (v7296 >> (zext<64>(extract<7:0>(v7287)) & 0x3f))
  t116 = (v7303 ^ v7281)
  t117 = (v7332 * v7272)
  t118 = (v7339 ^ v7033)
  t119 = (v7343 - v6553)
  t120 = (v7350 - v6814)
  t121 = (v7382 + v7374)
  t122 = (v7859 << 0x2c)
  t123 = (v7861 + v5050)
  t124 = (v7876 - v7878)
  t125 = (v7905 * v7868)
  t126 = (v7907 + v7911)
  t127 = (v7911 - v7878)
  t128 = (v7903 + v7878)
  t129 = (v7921 - v7903)
  t130 = (v7880 - v7903)
  t131 = (v7929 + v7949)
  t132 = (v7939 - v7949)
  t133 = (v8095 - v8097)
  t134 = (v8121 + v8097)
  t135 = (v8144 * v7868)
  t136 = (v8164 + v8146)
  t137 = (v8199 + v8189)
  t138 = -(v8246)
  t139 = (v8246 + v8256)
  t140 = (v8256 + v8242)
  t141 = -(v8268)
  t142 = (v8286 + v5911)
  t143 = (v8260 + v8304)
  t144 = (v8276 - v8304)
  t145 = (v8383 + v3373)
  t146 = (v8393 + v8189)
  t147 = (v8418 - v8416)
  t148 = (v8428 + v8416)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v3295)
  t234 = extract<55:48>(v3295)
  t235 = extract<47:40>(v3295)
  t236 = extract<39:32>(v3295)
  t237 = extract<31:24>(v3295)
  t238 = extract<23:16>(v3295)
  t239 = extract<15:8>(v3295)
  t240 = extract<63:56>(v3308)
  t241 = extract<55:48>(v3308)
  t242 = extract<47:40>(v3308)
  t243 = extract<39:32>(v3308)
  t244 = extract<31:24>(v3308)
  t245 = extract<23:16>(v3308)
  t246 = extract<15:8>(v3308)
  t247 = extract<63:56>(v3334)
  t248 = extract<55:48>(v3334)
  t249 = extract<47:40>(v3334)
  t250 = extract<39:32>(v3334)
  t251 = extract<31:24>(v3334)
  t252 = extract<23:16>(v3334)
  t253 = extract<15:8>(v3334)
  t254 = extract<63:56>(v3360)
  t255 = extract<55:48>(v3360)
  t256 = extract<47:40>(v3360)
  t257 = extract<39:32>(v3360)
  t258 = extract<31:24>(v3360)
  t259 = extract<23:16>(v3360)
  t260 = extract<15:8>(v3360)
  t261 = extract<63:56>(v3373)
  t262 = extract<55:48>(v3373)
  t263 = extract<47:40>(v3373)
  t264 = extract<39:32>(v3373)
  t265 = extract<31:24>(v3373)
  t266 = extract<23:16>(v3373)
  t267 = extract<15:8>(v3373)
  t268 = extract<63:56>(v3386)
  t269 = extract<55:48>(v3386)
  t270 = extract<47:40>(v3386)
  t271 = extract<39:32>(v3386)
  t272 = extract<31:24>(v3386)
  t273 = extract<23:16>(v3386)
  t274 = extract<15:8>(v3386)
  t275 = extract<63:56>(v3633)
  t276 = extract<55:48>(v3633)
  t277 = extract<47:40>(v3633)
  t278 = extract<39:32>(v3633)
  t279 = extract<31:24>(v3633)
  t280 = extract<23:16>(v3633)
  t281 = extract<15:8>(v3633)
  t282 = extract<31:0>(v4410)
  t283 = (v4412 & 0x7ff)
  t284 = (v4415 << 0x9)
  t285 = (v4431 << 0x9)
  t286 = (v4434 & 0x300000)
  t287 = (v4444 | v4423)
  t288 = (v4452 | 0x3c0000)
  t289 = extract<31:0>((v4453 + v4460))
  t290 = extract<63:56>(v4453)
  t291 = extract<55:48>(v4453)
  t292 = extract<47:40>(v4453)
  t293 = extract<39:32>(v4453)
  t294 = extract<31:24>(v4452)
  t295 = extract<23:16>(v4452)
  t296 = extract<15:8>(v4452)
  t297 = (v4472 - v4464)
  t298 = (v4501 & 0x3fe000)
  t299 = (v4472 & 0x3ffe00)
  t300 = (0x3fe000 & extract<31:0>(v4522))
  t301 = extract<31:0>(v4522)
  t302 = (v4537 & 0x7ff)
  t303 = (v4540 << 0x9)
  t304 = (extract<31:0>(v4522) << 0x9)
  t305 = (v4556 & 0x300000)
  t306 = (v4566 | v4548)
  t307 = (v4504 >> 0xd)
  t308 = (v4582 | v4574)
  t309 = (v4452 - v4423)
  t310 = (v4590 + zext<?>(v4600))
  t311 = extract<63:56>(v4617)
  t312 = extract<55:48>(v4617)
  t313 = extract<47:40>(v4617)
  t314 = extract<39:32>(v4617)
  t315 = extract<31:24>(v4617)
  t316 = extract<23:16>(v4617)
  t317 = extract<15:8>(v4617)
  t318 = (v4606 & 0x3fffff)
  t319 = (v4514 - 0x3c0000)
  t320 = (v4490 & 0x3ffe00)
  t321 = (v4659 - v4514)
  t322 = extract<31:0>((v4657 + v4607))
  t323 = (v4684 - extract<31:0>(v4682))
  t324 = (v4689 & 0x3fffff)
  t325 = (v4684 & 0x3fffff)
  t326 = (extract<31:0>(v4738) & extract<31:0>(v4657))
  t327 = (extract<31:0>(v4657) + v4606)
  t328 = (v4748 - 0x1)
  t329 = (v4757 & 0x3fffff)
  t330 = (v4765 - 0x3fffff)
  t331 = (extract<31:0>(v4790) | v4740)
  t332 = (v4529 >> 0xd)
  t333 = (0x7ff & extract<31:0>(v4812))
  t334 = (v4819 << 0x9)
  t335 = (v4827 | v4800)
  t336 = (extract<31:0>(v4812) << 0x9)
  t337 = (v4843 & 0x300000)
  t338 = (v4853 | v4835)
  t339 = (v4548 - v4574)
  t340 = (v4634 - v4574)
  t341 = extract<63:56>(v4898)
  t342 = extract<55:48>(v4898)
  t343 = extract<47:40>(v4898)
  t344 = extract<39:32>(v4898)
  t345 = extract<31:24>(v4898)
  t346 = extract<23:16>(v4898)
  t347 = extract<15:8>(v4898)
  t348 = ((extract<31:0>(v4884) + v4861) + zext<?>(v4888))
  t349 = (v4716 - v4765)
  t350 = ((((~(v4676) & ~(v4680)) == 1) ? 0x1 : 0x0) | (((~(v4935) & ~(v4939)) == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v4950)
  t352 = (v4911 | 0x7)
  t353 = (v4956 + v4951)
  t354 = (v4792 + v4911)
  t355 = extract<63:56>(v4912)
  t356 = extract<55:48>(v4912)
  t357 = extract<47:40>(v4912)
  t358 = extract<39:32>(v4912)
  t359 = extract<31:24>(v4911)
  t360 = extract<23:16>(v4911)
  t361 = extract<15:8>(v4911)
  t362 = (v4973 - v4964)
  t363 = (v4993 + 0x7)
  t364 = extract<63:56>(v5050)
  t365 = extract<55:48>(v5050)
  t366 = extract<47:40>(v5050)
  t367 = extract<39:32>(v5050)
  t368 = extract<31:24>(v5050)
  t369 = extract<23:16>(v5050)
  t370 = extract<15:8>(v5050)
  t371 = (extract<31:0>(v5070) & 0x1)
  t372 = (v4911 | 0xffff0)
  t373 = extract<63:56>(v5121)
  t374 = extract<55:48>(v5121)
  t375 = extract<47:40>(v5121)
  t376 = extract<39:32>(v5121)
  t377 = extract<31:24>(v5121)
  t378 = extract<23:16>(v5121)
  t379 = extract<15:8>(v5121)
  t380 = extract<63:56>(v6280)
  t381 = extract<55:48>(v6280)
  t382 = extract<47:40>(v6280)
  t383 = extract<39:32>(v6280)
  t384 = extract<31:24>(v6280)
  t385 = extract<23:16>(v6280)
  t386 = extract<15:8>(v6280)
  t387 = extract<63:56>(v6295)
  t388 = extract<55:48>(v6295)
  t389 = extract<47:40>(v6295)
  t390 = extract<39:32>(v6295)
  t391 = extract<31:24>(v6295)
  t392 = extract<23:16>(v6295)
  t393 = extract<15:8>(v6295)
  t394 = (v7244 - v7251)
  t395 = extract<63:56>(v8038)
  t396 = extract<55:48>(v8038)
  t397 = extract<47:40>(v8038)
  t398 = extract<39:32>(v8038)
  t399 = extract<31:24>(v8038)
  t400 = extract<23:16>(v8038)
  t401 = extract<15:8>(v8038)
  t402 = extract<63:56>(v8125)
  t403 = extract<55:48>(v8125)
  t404 = extract<47:40>(v8125)
  t405 = extract<39:32>(v8125)
  t406 = extract<31:24>(v8125)
  t407 = extract<23:16>(v8125)
  t408 = extract<15:8>(v8125)
  t409 = extract<63:56>(v8168)
  t410 = extract<55:48>(v8168)
  t411 = extract<47:40>(v8168)
  t412 = extract<39:32>(v8168)
  t413 = extract<31:24>(v8168)
  t414 = extract<23:16>(v8168)
  t415 = extract<15:8>(v8168)
  t416 = extract<63:56>(v8203)
  t417 = extract<55:48>(v8203)
  t418 = extract<47:40>(v8203)
  t419 = extract<39:32>(v8203)
  t420 = extract<31:24>(v8203)
  t421 = extract<23:16>(v8203)
  t422 = extract<15:8>(v8203)
  t423 = extract<63:56>(v8364)
  t424 = extract<55:48>(v8364)
  t425 = extract<47:40>(v8364)
  t426 = extract<39:32>(v8364)
  t427 = extract<31:24>(v8364)
  t428 = extract<23:16>(v8364)
  t429 = extract<15:8>(v8364)
  t430 = extract<63:56>(v8397)
  t431 = extract<55:48>(v8397)
  t432 = extract<47:40>(v8397)
  t433 = extract<39:32>(v8397)
  t434 = extract<31:24>(v8397)
  t435 = extract<23:16>(v8397)
  t436 = extract<15:8>(v8397)
  t437 = extract<63:56>(v8432)
  t438 = extract<55:48>(v8432)
  t439 = extract<47:40>(v8432)
  t440 = extract<39:32>(v8432)
  t441 = extract<31:24>(v8432)
  t442 = extract<23:16>(v8432)
  t443 = extract<15:8>(v8432)
  t444 = extract<7:0>(v8814)
  t445 = (0x2 * extract<7:0>(v8814))
  t446 = (0x3 * extract<7:0>(v8814))
  t447 = (0x4 * extract<7:0>(v8814))
  t448 = (0x5 * extract<7:0>(v8814))
  t449 = (0x6 * extract<7:0>(v8814))
  t450 = (0x7 * extract<7:0>(v8814))
  t451 = (0x8 * extract<7:0>(v8814))
  t452 = (0x9 * extract<7:0>(v8814))
  t453 = (0xa * extract<7:0>(v8814))
  t454 = (0xb * extract<7:0>(v8814))
  t455 = (0xc * extract<7:0>(v8814))
  t456 = (0xd * extract<7:0>(v8814))
  t457 = (0xe * extract<7:0>(v8814))
  t458 = (0xf * extract<7:0>(v8814))
  t459 = (0x10 * extract<7:0>(v8814))
  t460 = (0x11 * extract<7:0>(v8814))
  t461 = (0x12 * extract<7:0>(v8814))
  t462 = (0x13 * extract<7:0>(v8814))
  t463 = (0x14 * extract<7:0>(v8814))
  t464 = (0x15 * extract<7:0>(v8814))
  t465 = (0x16 * extract<7:0>(v8814))
  t466 = (0x17 * extract<7:0>(v8814))
  t467 = (0x18 * extract<7:0>(v8814))
  t468 = (0x19 * extract<7:0>(v8814))
  t469 = (0x1a * extract<7:0>(v8814))
  t470 = (0x1b * extract<7:0>(v8814))
  t471 = (0x1c * extract<7:0>(v8814))
  t472 = (0x1d * extract<7:0>(v8814))
  t473 = (0x1e * extract<7:0>(v8814))
  t474 = (0x1f * extract<7:0>(v8814))
  t475 = (0x20 * extract<7:0>(v8814))
  t476 = (0x21 * extract<7:0>(v8814))
  t477 = (0x22 * extract<7:0>(v8814))
  t478 = (0x23 * extract<7:0>(v8814))
  t479 = (0x24 * extract<7:0>(v8814))
  t480 = (0x25 * extract<7:0>(v8814))
  t481 = (0x26 * extract<7:0>(v8814))
  t482 = (0x27 * extract<7:0>(v8814))
  t483 = (0x28 * extract<7:0>(v8814))
  t484 = (0x29 * extract<7:0>(v8814))
  t485 = (0x2a * extract<7:0>(v8814))
  t486 = (0x2b * extract<7:0>(v8814))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eb17c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14245e86d: mov rbp, rsp
    rbp = v2770;

    // 0x14245e877: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14245e87f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14245e88b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14245e8a7: mov rdx, r15
    rdx = v2792;

    // 0x14245e8bd: mov rdi, rax
    rdi = v2838;

    // 0x14245e8c0: mov r8, rax
    r8 = v2838;

    // 0x14245e8c3: xor rdi, rsi
    rdi = v2840;

    // 0x14245e8ca: mov rcx, rdi
    rcx = v2853;

    // 0x14245e8d1: mov r9, rdi
    r9 = v2853;

    // 0x14245e8f9: mov rsi, r8
    rsi = v2844;

    // 0x14245e8fc: mov r10, r8
    r10 = v2844;

    // 0x14245e8ff: xor rsi, rdx
    rsi = v2903;

    // 0x14245e906: mov rcx, rsi
    rcx = v2916;

    // 0x14245e90d: mov rdi, rsi
    rdi = v2916;

    // 0x14245e921: mov r11, r9
    r11 = v2899;

    // 0x14245e92e: mov r9, r10
    r9 = v2907;

    // 0x14245e935: xor r9, r8
    r9 = v2965;

    // 0x14245e93c: mov rcx, r9
    rcx = v2987;

    // 0x14245e943: mov rsi, r9
    rsi = v2987;

    // 0x14245e954: shr rsi, cl
    rsi = v3002;

    // 0x14245e972: mov r8, r10
    r8 = v2907;

    // 0x14245e975: xor r8, rdi
    r8 = v3054;

    // 0x14245e97c: mov rcx, r8
    rcx = v3065;

    // 0x14245e983: mov r9, r8
    r9 = v3065;

    // 0x14245e9ca: or rcx, rdx
    rcx = v3018;

    // 0x14245e9d5: mov rbx, r8
    rbx = v3183;

    // 0x14245e9e8: imul rax, rdi
    rax = v2884;

    // 0x14245ea09: mov r11, r14
    r11 = v2818;

    // 0x14245ea15: imul rcx, rdx
    rcx = v3262;

    // 0x14245ea19: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14245ea24: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14245ea30: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14245ea45: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14245ea4e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14245ea5d: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14245ea6c: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14245ea78: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14245ea87: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14245ea9c: mov rsi, rcx
    rsi = v3401;

    // 0x14245ea9f: mov r8, rcx
    r8 = v3401;

    // 0x14245eaa2: xor rsi, rax
    rsi = v3403;

    // 0x14245eaa9: mov rcx, rsi
    rcx = v3416;

    // 0x14245eab0: mov rdx, rsi
    rdx = v3416;

    // 0x14245eacb: mov rdi, r8
    rdi = v3407;

    // 0x14245eace: xor rdi, rsi
    rdi = v3456;

    // 0x14245ead5: mov rcx, rdi
    rcx = v3467;

    // 0x14245eadc: mov rax, rdi
    rax = v3467;

    // 0x14245eafa: mov rdi, r8
    rdi = v3407;

    // 0x14245eafd: mov r14, r8
    r14 = v3407;

    // 0x14245eb00: xor rdi, rsi
    rdi = v3514;

    // 0x14245eb07: mov rcx, rdi
    rcx = v3527;

    // 0x14245eb0e: mov r8, rdi
    r8 = v3527;

    // 0x14245eb64: add r10, rdx
    r10 = t1;

    // 0x14245eb8d: or r9, rcx
    r9 = v3558;

    // 0x14245eb9e: mov r9, r14
    r9 = v3518;

    // 0x14245eba8: xor r9, r8
    r9 = v3695;

    // 0x14245ebaf: mov rcx, r9
    rcx = v3717;

    // 0x14245ebb6: mov r10, r9
    r10 = v3717;

    // 0x14245ebe1: or rbx, qword ptr [rbp - 0x90]
    rbx = v3145;

    // 0x14245ebef: or rcx, rbx
    rcx = v3778;

    // 0x14245ebf6: imul rax, rcx
    rax = v3810;

    // 0x14245ebfa: mov r8, rcx
    r8 = v3803;

    // 0x14245ec0a: mov r9, rcx
    r9 = v3820;

    // 0x14245ec16: mov rdi, qword ptr [rbp - 8]
    rdi = v3237;

    // 0x14245ec1a: imul rsi, rdi
    rsi = v3838;

    // 0x14245ec4d: imul rdx, r8
    rdx = v3904;

    // 0x14245ec5d: imul rcx, rdi
    rcx = v3918;

    // 0x14245ec90: imul rsi, r8
    rsi = v3977;

    // 0x14245eca0: imul rdx, rdi
    rdx = v3991;

    // 0x14245ecda: imul rcx, r8
    rcx = v4070;

    // 0x14245ecea: imul rax, rdi
    rax = v4084;

    // 0x14245ecfb: mov rdx, r13
    rdx = v2807;

    // 0x14245ed12: imul rcx, r8
    rcx = v4141;

    // 0x14245ed22: imul rax, rdi
    rax = v4155;

    // 0x14245ed3a: mov rsi, rdx
    rsi = v4122;

    // 0x14245ed56: imul rcx, r8
    rcx = v4234;

    // 0x14245ed72: imul rax, rdi
    rax = v4281;

    // 0x14245ed97: imul rcx, r8
    rcx = v4347;

    // 0x14245eda7: imul rax, rdi
    rax = v4361;

    // 0x14245edb8: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3334;

    // 0x14245edbc: mov edx, esi
    rdx = t2;

    // 0x14245edbe: and edx, r14d
    rdx = t3;

    // 0x14245edc1: shl edx, 9
    rdx = t4;

    // 0x14245edc4: mov eax, esi
    rax = t5;

    // 0x14245edc6: shl eax, 9
    rax = t6;

    // 0x14245edce: and eax, ecx
    rax = t7;

    // 0x14245edd0: or eax, edx
    rax = t8;

    // 0x14245edd8: mov ecx, eax
    rcx = t8;

    // 0x14245edda: or ecx, r15d
    rcx = t9;

    // 0x14245eddd: lea r11d, [rax + r15]
    r11 = t10;

    // 0x14245ede1: mov rbx, rax
    rbx = v4453;

    // 0x14245ede8: mov eax, r11d
    rax = t10;

    // 0x14245edeb: sub r11d, ecx
    r11 = t11;

    // 0x14245edf4: mov r8d, esi
    r8 = t12;

    // 0x14245edf7: and r8d, r10d
    r8 = t13;

    // 0x14245edff: and eax, edi
    rax = t14;

    // 0x14245ee01: shr rsi, 0x16
    rsi = t15;

    // 0x14245ee05: and r10d, esi
    r10 = t16;

    // 0x14245ee08: mov r9d, esi
    r9 = t17;

    // 0x14245ee0b: and r9d, r14d
    r9 = t18;

    // 0x14245ee0e: shl r9d, 9
    r9 = t19;

    // 0x14245ee12: shl esi, 9
    rsi = t20;

    // 0x14245ee1a: and esi, ecx
    rsi = t21;

    // 0x14245ee1c: or esi, r9d
    rsi = t22;

    // 0x14245ee1f: shr r8d, 0xd
    r8 = t23;

    // 0x14245ee23: or r8d, esi
    r8 = t24;

    // 0x14245ee28: adc r8d, 0
    r8 = t25;

    // 0x14245ee36: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3373;

    // 0x14245ee43: mov r12d, r8d
    r12 = t25;

    // 0x14245ee46: and r12d, ecx
    r12 = t26;

    // 0x14245ee4e: setb dl
    rdx = t27;

    // 0x14245ee51: and r11d, edi
    r11 = t28;

    // 0x14245ee59: seta bl
    rbx = t29;

    // 0x14245ee5c: lea edi, [rdx + r8]
    rdi = t30;

    // 0x14245ee60: mov eax, edi
    rax = t30;

    // 0x14245ee62: sub eax, ebx
    rax = t31;

    // 0x14245ee64: mov r15d, eax
    r15 = t31;

    // 0x14245ee67: shl rax, 0x16
    rax = t32;

    // 0x14245ee6b: or r11, rax
    r11 = t33;

    // 0x14245ee73: and r15d, eax
    r15 = t34;

    // 0x14245ee7e: sete cl
    rcx = t35;

    // 0x14245ee81: and ecx, edx
    rcx = t36;

    // 0x14245ee83: add edx, r8d
    rdx = t37;

    // 0x14245ee86: dec edx
    rdx = t38;

    // 0x14245ee88: and edx, eax
    rdx = t39;

    // 0x14245ee93: setne al
    rax = t40;

    // 0x14245ee96: or eax, ecx
    rax = t41;

    // 0x14245ee98: shr r10d, 0xd
    r10 = t42;

    // 0x14245ee9c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3334;

    // 0x14245eea0: mov rcx, rdi
    rcx = v4808;

    // 0x14245eea3: shr rcx, 0x2c
    rcx = t43;

    // 0x14245eea7: and r14d, ecx
    r14 = t44;

    // 0x14245eeaa: shl r14d, 9
    r14 = t45;

    // 0x14245eeae: or r14d, r10d
    r14 = t46;

    // 0x14245eeb1: shl ecx, 9
    rcx = t47;

    // 0x14245eeba: and ecx, r10d
    rcx = t48;

    // 0x14245eebd: or ecx, r14d
    rcx = t49;

    // 0x14245eec6: seta r10b
    r10 = t50;

    // 0x14245eed7: mov r9, qword ptr [rbp - 0x60]
    r9 = v4183;

    // 0x14245eedb: mov rsi, qword ptr [rsi + r9]
    rsi = v4617;

    // 0x14245eee3: adc r10d, ecx
    r10 = t51;

    // 0x14245eef7: seta cl
    rcx = t52;

    // 0x14245eefa: or bl, cl
    rbx = t53;

    // 0x14245eefc: movzx ecx, bl
    rcx = t54;

    // 0x14245eeff: mov edx, r10d
    rdx = t51;

    // 0x14245ef02: or edx, 7
    rdx = t55;

    // 0x14245ef05: add edx, ecx
    rdx = t56;

    // 0x14245ef07: add eax, r10d
    rax = t57;

    // 0x14245ef11: sub eax, edx
    rax = t58;

    // 0x14245ef13: add eax, 7
    rax = t59;

    // 0x14245ef16: shl rax, 0x2c
    rax = t60;

    // 0x14245ef24: and r11, rcx
    r11 = t61;

    // 0x14245ef27: or r11, rax
    r11 = t62;

    // 0x14245ef2a: shl r8, 0x16
    r8 = t63;

    // 0x14245ef2e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4453;

    // 0x14245ef32: or rdx, r8
    rdx = t64;

    // 0x14245ef35: and rdx, rcx
    rdx = t65;

    // 0x14245ef3c: mov rax, rdi
    rax = v4808;

    // 0x14245ef3f: shr rax, 0x26
    rax = t66;

    // 0x14245ef43: and eax, 1
    rax = t67;

    // 0x14245ef46: mov ecx, r10d
    rcx = t51;

    // 0x14245ef49: or ecx, 0xffff0
    rcx = t68;

    // 0x14245ef4f: shl rcx, 0x2c
    rcx = t69;

    // 0x14245ef53: or rcx, rdx
    rcx = t70;

    // 0x14245ef56: sub rcx, r11
    rcx = t71;

    // 0x14245ef59: imul rcx, rax
    rcx = t72;

    // 0x14245ef5d: add rcx, r11
    rcx = t73;

    // 0x14245ef6a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4122;

    // 0x14245ef7e: mov r8, qword ptr [rbp - 0x38]
    r8 = v3661;

    // 0x14245ef86: mov r9, qword ptr [rbp - 0x30]
    r9 = v3816;

    // 0x14245ef8a: imul rdx, r9
    rdx = v5152;

    // 0x14245ef8e: mov r15, qword ptr [rbp - 0x40]
    r15 = v3836;

    // 0x14245ef98: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x14245efa2: mov rbx, qword ptr [rbp - 8]
    rbx = v3237;

    // 0x14245efa6: imul rax, rbx
    rax = v5170;

    // 0x14245efcf: imul rdx, r9
    rdx = v5240;

    // 0x14245efd3: mov r10, r9
    r10 = v5154;

    // 0x14245efe2: imul rax, rbx
    rax = v5256;

    // 0x14245eff3: mov rax, rdi
    rax = v5131;

    // 0x14245f009: imul r8, r10
    r8 = v5313;

    // 0x14245f01a: mov r10, rax
    r10 = v5294;

    // 0x14245f030: imul rsi, rbx
    rsi = v5354;

    // 0x14245f054: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4389;

    // 0x14245f072: add r9, rdx
    r9 = v5451;

    // 0x14245f075: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2794;

    // 0x14245f09a: add rsi, rdx
    rsi = v5512;

    // 0x14245f0a7: add rdx, rsi
    rdx = v5516;

    // 0x14245f0de: mov r10, rdx
    r10 = v5535;

    // 0x14245f0e5: mov r8, rdx
    r8 = v5535;

    // 0x14245f128: mov r12, rdx
    r12 = v5535;

    // 0x14245f1c6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2907;

    // 0x14245f1ca: xor rdi, rax
    rdi = v5965;

    // 0x14245f1d1: mov rcx, rdi
    rcx = v5976;

    // 0x14245f1d8: mov r8, rdi
    r8 = v5976;

    // 0x14245f1e2: mov r12, qword ptr [rbp - 8]
    r12 = v3237;

    // 0x14245f1e6: imul rsi, r12
    rsi = v5947;

    // 0x14245f205: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x14245f20d: add rax, qword ptr [rbp - 0x98]
    rax = v3518;

    // 0x14245f22b: mov r8, rdi
    r8 = v6066;

    // 0x14245f22e: xor r8, rsi
    r8 = v6073;

    // 0x14245f235: mov rcx, r8
    rcx = v6084;

    // 0x14245f23c: mov r14, r8
    r14 = v6084;

    // 0x14245f250: mov r10, rdi
    r10 = v6066;

    // 0x14245f253: xor r10, rax
    r10 = v6113;

    // 0x14245f25a: mov rcx, r10
    rcx = v6124;

    // 0x14245f261: mov rbx, r10
    rbx = v6124;

    // 0x14245f293: mov r8, rdi
    r8 = v6066;

    // 0x14245f296: xor r8, rsi
    r8 = v6191;

    // 0x14245f29d: mov rcx, r8
    rcx = v6202;

    // 0x14245f2a4: mov r10, r8
    r10 = v6202;

    // 0x14245f2c5: imul r15, qword ptr [rbp - 0x88]
    r15 = v6039;

    // 0x14245f2cf: or rcx, rax
    rcx = v6184;

    // 0x14245f2dc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5202;

    // 0x14245f2e0: mov rax, qword ptr [rax + rcx]
    rax = v5121;

    // 0x14245f2f2: mov rax, qword ptr [rax + r11]
    rax = v5121;

    // 0x14245f308: mov r8, rdi
    r8 = v6066;

    // 0x14245f30b: xor r8, rax
    r8 = v6310;

    // 0x14245f312: mov rcx, r8
    rcx = v6321;

    // 0x14245f319: mov r10, r8
    r10 = v6321;

    // 0x14245f34d: mov r8, rcx
    r8 = v6398;

    // 0x14245f35a: xor rdi, rax
    rdi = v6402;

    // 0x14245f361: mov rcx, rdi
    rcx = v6411;

    // 0x14245f368: mov rdx, rdi
    rdx = v6411;

    // 0x14245f387: mov rax, rdx
    rax = v6469;

    // 0x14245f3a4: mov r9, qword ptr [rbp - 0x20]
    r9 = v3321;

    // 0x14245f3a8: mov rdi, r9
    rdi = v6509;

    // 0x14245f3b2: mov rcx, rdi
    rcx = v6520;

    // 0x14245f3b9: mov rdx, rdi
    rdx = v6520;

    // 0x14245f3c3: imul rbx, r8
    rbx = v6499;

    // 0x14245f3db: mov r8, r9
    r8 = v6509;

    // 0x14245f3e5: mov rcx, r8
    rcx = v6583;

    // 0x14245f3ec: mov rax, r8
    rax = v6583;

    // 0x14245f40a: mov r8, r9
    r8 = v6509;

    // 0x14245f414: mov rcx, r8
    rcx = v6641;

    // 0x14245f41b: mov r10, r8
    r10 = v6641;

    // 0x14245f456: mov r8, r9
    r8 = v6509;

    // 0x14245f460: mov rcx, r8
    rcx = v6724;

    // 0x14245f467: mov r10, r8
    r10 = v6724;

    // 0x14245f488: mov r13, qword ptr [rbp - 0x10]
    r13 = v4122;

    // 0x14245f48f: mov rsi, r12
    rsi = v6005;

    // 0x14245f4a5: imul r15, rdi
    r15 = v6806;

    // 0x14245f4b6: mov r8, rcx
    r8 = v6829;

    // 0x14245f4c7: mov rsi, r9
    rsi = v6509;

    // 0x14245f4d1: mov rcx, rsi
    rcx = v6860;

    // 0x14245f4d8: mov rdi, rsi
    rdi = v6860;

    // 0x14245f509: mov r14, qword ptr [rbp - 0x80]
    r14 = v3373;

    // 0x14245f50d: mov rax, r14
    rax = v6935;

    // 0x14245f510: xor rax, rdi
    rax = t74;

    // 0x14245f513: imul rax, rdi
    rax = t75;

    // 0x14245f517: mov rcx, rax
    rcx = v6946;

    // 0x14245f51a: shr rcx, 0x3c
    rcx = t76;

    // 0x14245f51e: mov rdx, rax
    rdx = v6946;

    // 0x14245f521: shr rdx, 0x20
    rdx = t77;

    // 0x14245f525: shr rdx, cl
    rdx = t78;

    // 0x14245f528: xor rdx, rax
    rdx = t79;

    // 0x14245f535: mov r11, r14
    r11 = v6935;

    // 0x14245f538: xor r11, r10
    r11 = t80;

    // 0x14245f53b: imul r11, r10
    r11 = t81;

    // 0x14245f53f: mov rcx, r11
    rcx = v6993;

    // 0x14245f542: shr rcx, 0x3c
    rcx = t82;

    // 0x14245f546: mov rsi, r11
    rsi = v6993;

    // 0x14245f549: shr rsi, 0x20
    rsi = t83;

    // 0x14245f54d: shr rsi, cl
    rsi = t84;

    // 0x14245f550: imul rdx, rdi
    rdx = t85;

    // 0x14245f554: xor rsi, r11
    rsi = t86;

    // 0x14245f557: imul rsi, r10
    rsi = t87;

    // 0x14245f55b: xor rdx, rsi
    rdx = t88;

    // 0x14245f568: mov r10, r14
    r10 = v6935;

    // 0x14245f56b: xor r10, rdi
    r10 = t89;

    // 0x14245f56e: imul r10, rdi
    r10 = t90;

    // 0x14245f572: mov rcx, r10
    rcx = v7055;

    // 0x14245f575: shr rcx, 0x3c
    rcx = t91;

    // 0x14245f579: mov r11, r10
    r11 = v7055;

    // 0x14245f57c: shr r11, 0x20
    r11 = t92;

    // 0x14245f580: shr r11, cl
    r11 = t93;

    // 0x14245f58d: xor rcx, rdx
    rcx = t94;

    // 0x14245f590: xor r11, r10
    r11 = t95;

    // 0x14245f593: imul r11, rdi
    r11 = t96;

    // 0x14245f597: xor r11, rsi
    r11 = t97;

    // 0x14245f5a4: xor rdx, r11
    rdx = t98;

    // 0x14245f5ab: mov rax, r13
    rax = v6780;

    // 0x14245f5ae: mov r9, qword ptr [rbp - 0x38]
    r9 = v5383;

    // 0x14245f5bc: lea rdi, [r15 + r12]
    rdi = v6814;

    // 0x14245f5d2: or rdx, rcx
    rdx = t99;

    // 0x14245f5d5: sete dl
    rdx = t100;

    // 0x14245f5e2: mov r11, r14
    r11 = v6935;

    // 0x14245f5e5: xor r11, rdi
    r11 = t101;

    // 0x14245f5e8: imul r11, rdi
    r11 = t102;

    // 0x14245f5ec: mov rcx, r11
    rcx = v7195;

    // 0x14245f5ef: shr rcx, 0x3c
    rcx = t103;

    // 0x14245f5f3: mov r10, r11
    r10 = v7195;

    // 0x14245f5f6: shr r10, 0x20
    r10 = t104;

    // 0x14245f5fa: shr r10, cl
    r10 = t105;

    // 0x14245f5fd: xor r10, r11
    r10 = t106;

    // 0x14245f600: imul r10, rdi
    r10 = t107;

    // 0x14245f604: and dl, r9b
    rdx = t108;

    // 0x14245f607: mov r11, r9
    r11 = v7126;

    // 0x14245f60a: xor r10, rsi
    r10 = t109;

    // 0x14245f61c: sete al
    rax = t110;

    // 0x14245f61f: mov r9, rax
    r9 = v7268;

    // 0x14245f62c: xor r14, rdi
    r14 = t111;

    // 0x14245f62f: imul r14, rdi
    r14 = t112;

    // 0x14245f633: mov rcx, r14
    rcx = v7281;

    // 0x14245f636: shr rcx, 0x3c
    rcx = t113;

    // 0x14245f63a: mov r10, r14
    r10 = v7281;

    // 0x14245f63d: shr r10, 0x20
    r10 = t114;

    // 0x14245f641: shr r10, cl
    r10 = t115;

    // 0x14245f64a: mov r13, r9
    r13 = v7312;

    // 0x14245f651: xor r10, r14
    r10 = t116;

    // 0x14245f654: imul r10, rdi
    r10 = t117;

    // 0x14245f658: xor r10, rsi
    r10 = t118;

    // 0x14245f65b: sub r10, rbx
    r10 = t119;

    // 0x14245f65e: sub r10, r15
    r10 = t120;

    // 0x14245f661: sub r10, r12
    r10 = v7358;

    // 0x14245f664: sub r10, r8
    r10 = v7366;

    // 0x14245f671: add rdi, r10
    rdi = t121;

    // 0x14245f67e: mov r14, qword ptr [rbp - 0x18]
    r14 = v2907;

    // 0x14245f682: mov rsi, r14
    rsi = v7394;

    // 0x14245f685: xor rsi, r9
    rsi = v7392;

    // 0x14245f68c: mov rcx, rsi
    rcx = v7405;

    // 0x14245f693: mov rdx, rsi
    rdx = v7405;

    // 0x14245f6aa: mov rax, r14
    rax = v7394;

    // 0x14245f6ad: xor rax, rsi
    rax = v7441;

    // 0x14245f6b4: mov rcx, rax
    rcx = v7452;

    // 0x14245f6bb: mov r10, rax
    r10 = v7452;

    // 0x14245f6dd: mov rsi, r14
    rsi = v7394;

    // 0x14245f6e0: xor rsi, rax
    rsi = v7503;

    // 0x14245f6e7: mov rcx, rsi
    rcx = v7514;

    // 0x14245f6ee: mov r9, rsi
    r9 = v7514;

    // 0x14245f720: or rax, rcx
    rax = v7545;

    // 0x14245f733: mov r10, r14
    r10 = v7394;

    // 0x14245f736: xor r10, rsi
    r10 = v7599;

    // 0x14245f73d: mov rcx, r10
    rcx = v7610;

    // 0x14245f744: mov r9, r10
    r9 = v7610;

    // 0x14245f772: mov r9, rcx
    r9 = v7673;

    // 0x14245f77f: mov rsi, r14
    rsi = v7394;

    // 0x14245f782: xor rsi, rax
    rsi = v7682;

    // 0x14245f789: mov rcx, rsi
    rcx = v7693;

    // 0x14245f790: mov r13, rsi
    r13 = v7693;

    // 0x14245f7a4: mov rax, r13
    rax = v7733;

    // 0x14245f7ad: sub rax, r12
    rax = v7750;

    // 0x14245f7b0: sub rax, r8
    rax = v7758;

    // 0x14245f7b3: sub rax, rdi
    rax = v7766;

    // 0x14245f7d1: add rbx, r8
    rbx = v7800;

    // 0x14245f7d4: add rbx, rdi
    rbx = v7808;

    // 0x14245f7e8: mov r12, r9
    r12 = v7680;

    // 0x14245f7eb: add rax, rdx
    rax = v7826;

    // 0x14245f7f2: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4912;

    // 0x14245f7f9: shl r15, 0x2c
    r15 = t122;

    // 0x14245f7fd: add r15, qword ptr [rbp - 0x70]
    r15 = t123;

    // 0x14245f801: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3295;

    // 0x14245f808: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6280;

    // 0x14245f80c: sub rbx, rdx
    rbx = t124;

    // 0x14245f80f: mov rax, qword ptr [rbp - 0xc8]
    rax = v3785;

    // 0x14245f816: mov r14, qword ptr [rbp - 0x30]
    r14 = v6440;

    // 0x14245f81a: or rax, r14
    rax = v7890;

    // 0x14245f81d: imul rax, rbx
    rax = v7880;

    // 0x14245f821: mov rcx, rax
    rcx = v7899;

    // 0x14245f82e: imul rdi, r15
    rdi = t125;

    // 0x14245f832: mov rax, qword ptr [rbp - 0x78]
    rax = v3334;

    // 0x14245f836: add rdi, rax
    rdi = t126;

    // 0x14245f839: sub rax, rdx
    rax = t127;

    // 0x14245f83c: lea r9, [rcx + rdx]
    r9 = t128;

    // 0x14245f840: sub rax, rcx
    rax = t129;

    // 0x14245f843: sub rbx, rcx
    rbx = t130;

    // 0x14245f846: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6786;

    // 0x14245f84a: imul rax, rcx
    rax = v7931;

    // 0x14245f84e: add r9, rax
    r9 = t131;

    // 0x14245f851: sub rbx, rax
    rbx = t132;

    // 0x14245f854: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7312;

    // 0x14245f858: mov r10, rdx
    r10 = v7969;

    // 0x14245f85b: mov r11, qword ptr [rbp - 8]
    r11 = v6829;

    // 0x14245f85f: or r10, r11
    r10 = v7973;

    // 0x14245f862: mov r8, qword ptr [rbp - 0x10]
    r8 = v7135;

    // 0x14245f866: mov rax, r8
    rax = v7982;

    // 0x14245f869: or rax, rcx
    rax = v7947;

    // 0x14245f86c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3183;

    // 0x14245f873: or rcx, rax
    rcx = v7986;

    // 0x14245f87d: or rax, r10
    rax = v8002;

    // 0x14245f880: or r10, r8
    r10 = v7982;

    // 0x14245f883: mov r8, r10
    r8 = v8016;

    // 0x14245f886: mov rsi, r12
    rsi = v7838;

    // 0x14245f889: or r8, r12
    r8 = v7838;

    // 0x14245f890: add rbx, r9
    rbx = v7953;

    // 0x14245f893: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14245f89a: mov r8, qword ptr [rbp - 0x18]
    r8 = v7840;

    // 0x14245f8a7: or rcx, r11
    rcx = v7995;

    // 0x14245f8aa: mov r11, qword ptr [rbp - 0x90]
    r11 = v3145;

    // 0x14245f8b1: or r11, rdx
    r11 = v7969;

    // 0x14245f8b4: or r11, rcx
    r11 = v8072;

    // 0x14245f8b7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3308;

    // 0x14245f8be: mov r8, qword ptr [rbp - 0x48]
    r8 = v6295;

    // 0x14245f8c2: sub rdx, r8
    rdx = t133;

    // 0x14245f8c5: or r11, rsi
    r11 = v8088;

    // 0x14245f8cb: imul rdx, r11
    rdx = v8099;

    // 0x14245f8cf: add rdx, r8
    rdx = t134;

    // 0x14245f8e1: imul rdx, r15
    rdx = t135;

    // 0x14245f8e5: or rax, rsi
    rax = v8009;

    // 0x14245f8eb: imul rdi, rax
    rdi = v7913;

    // 0x14245f8ef: add rdi, rdx
    rdi = t136;

    // 0x14245f908: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3633;

    // 0x14245f90f: imul rdx, r11
    rdx = v8197;

    // 0x14245f913: add rdx, rdi
    rdx = t137;

    // 0x14245f930: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x14245f934: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4898;

    // 0x14245f938: sub rbx, rcx
    rbx = v8230;

    // 0x14245f93b: mov r9, qword ptr [rbp - 0x88]
    r9 = v3198;

    // 0x14245f942: imul rbx, r9
    rbx = v8232;

    // 0x14245f946: lea r8, [rbx + rcx]
    r8 = v8242;

    // 0x14245f94a: sub r15, r8
    r15 = t138;

    // 0x14245f94d: imul r15, r14
    r15 = v8248;

    // 0x14245f951: add r8, r15
    r8 = t139;

    // 0x14245f954: add r15, rbx
    r15 = t140;

    // 0x14245f957: neg r15
    r15 = t141;

    // 0x14245f95a: mov rdx, r15
    rdx = v8276;

    // 0x14245f95d: sub rdx, rcx
    rdx = v8284;

    // 0x14245f960: add rdx, qword ptr [rbp - 0x58]
    rdx = t142;

    // 0x14245f964: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6786;

    // 0x14245f968: imul rdx, rbx
    rdx = v8294;

    // 0x14245f96c: add r8, rdx
    r8 = t143;

    // 0x14245f96f: sub r15, rdx
    r15 = t144;

    // 0x14245f984: add rdx, r15
    rdx = v8316;

    // 0x14245f987: add r8, r10
    r8 = v8308;

    // 0x14245f98a: sub rdx, r10
    rdx = v8334;

    // 0x14245f98d: mov r10, rsi
    r10 = v8025;

    // 0x14245f994: add rdx, r8
    rdx = v8342;

    // 0x14245f99f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3614;

    // 0x14245f9a6: add rdx, qword ptr [rbp - 0x80]
    rdx = t145;

    // 0x14245f9aa: imul rdx, rax
    rdx = v8385;

    // 0x14245f9ae: add rdx, rdi
    rdx = t146;

    // 0x14245f9b9: mov rax, qword ptr [rbp - 0x108]
    rax = v3360;

    // 0x14245f9c0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3386;

    // 0x14245f9c7: sub rdx, rax
    rdx = t147;

    // 0x14245f9ca: imul rdx, r11
    rdx = v8420;

    // 0x14245f9ce: add rdx, rax
    rdx = t148;

    // 0x14245f9e7: imul rax, r14
    rax = v8453;

    // 0x14245f9f8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7135;

    // 0x14245fa03: sub r13, rdx
    r13 = v8481;

    // 0x14245fa1a: add rax, rdx
    rax = v8507;

    // 0x14245fa2e: add rdx, rsi
    rdx = v8525;

    // 0x14245fa43: imul rax, r9
    rax = v8556;

    // 0x14245fa51: imul rsi, r9
    rsi = v8562;

    // 0x14245fa62: imul rdx, r14
    rdx = v8570;

    // 0x14245fa76: imul rdi, rbx
    rdi = v8592;

    // 0x14245fa8f: sub rsi, r8
    rsi = v8604;

    // 0x14245fa96: sub rsi, rcx
    rsi = v8626;

    // 0x14245faab: sub rsi, r9
    rsi = v8638;

    // 0x14245facc: add rax, r8
    rax = v8698;

    // 0x14245facf: add rax, rcx
    rax = v8706;

    // 0x14245fad2: add rax, r9
    rax = v8714;

    // 0x14245fad5: add rax, r11
    rax = v8722;

    // 0x14245faf0: pop rbp
    rbp = v2057;

    // 0x1403bae64: mov rsp, r12
    rsp = v8046;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8038;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8125;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8168;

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
    r9 = v8203;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8364;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8397;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8432;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bae74: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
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
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x140469eb6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eb17d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eb17e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14245e86c: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14245e887: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x14245e931: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x14245e964: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x14245e9b3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245e9ba: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3145;

    // 0x14245e9d8: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3183;

    // 0x14245e9e1: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3198;

    // 0x14245e9f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x23578638429b82ae;

    // 0x14245e9fe: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3237;

    // 0x14245ea1d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x3a;
    *(uint8_t*)0x7fff001fed96 = 0x4f;
    *(uint8_t*)0x7fff001fed95 = 0x96;
    *(uint8_t*)0x7fff001fed94 = 0x4a;
    *(uint8_t*)0x7fff001fed93 = 0x7b;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0x64;
    *(uint64_t*)0x7fff001fed90 = v3282;

    // 0x14245ea29: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t233;
    *(uint8_t*)0x7fff001fed4e = t234;
    *(uint8_t*)0x7fff001fed4d = t235;
    *(uint8_t*)0x7fff001fed4c = t236;
    *(uint8_t*)0x7fff001fed4b = t237;
    *(uint8_t*)0x7fff001fed4a = t238;
    *(uint8_t*)0x7fff001fed49 = t239;
    *(uint64_t*)0x7fff001fed48 = v3295;

    // 0x14245ea35: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t240;
    *(uint8_t*)0x7fff001fed3e = t241;
    *(uint8_t*)0x7fff001fed3d = t242;
    *(uint8_t*)0x7fff001fed3c = t243;
    *(uint8_t*)0x7fff001fed3b = t244;
    *(uint8_t*)0x7fff001fed3a = t245;
    *(uint8_t*)0x7fff001fed39 = t246;
    *(uint64_t*)0x7fff001fed38 = v3308;

    // 0x14245ea41: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3321;

    // 0x14245ea4a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t247;
    *(uint8_t*)0x7fff001fedbe = t248;
    *(uint8_t*)0x7fff001fedbd = t249;
    *(uint8_t*)0x7fff001fedbc = t250;
    *(uint8_t*)0x7fff001fedbb = t251;
    *(uint8_t*)0x7fff001fedba = t252;
    *(uint8_t*)0x7fff001fedb9 = t253;
    *(uint64_t*)0x7fff001fedb8 = v3334;

    // 0x14245ea56: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3347;

    // 0x14245ea65: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t254;
    *(uint8_t*)0x7fff001fed2e = t255;
    *(uint8_t*)0x7fff001fed2d = t256;
    *(uint8_t*)0x7fff001fed2c = t257;
    *(uint8_t*)0x7fff001fed2b = t258;
    *(uint8_t*)0x7fff001fed2a = t259;
    *(uint8_t*)0x7fff001fed29 = t260;
    *(uint64_t*)0x7fff001fed28 = v3360;

    // 0x14245ea74: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v3373;

    // 0x14245ea80: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t268;
    *(uint8_t*)0x7fff001fed36 = t269;
    *(uint8_t*)0x7fff001fed35 = t270;
    *(uint8_t*)0x7fff001fed34 = t271;
    *(uint8_t*)0x7fff001fed33 = t272;
    *(uint8_t*)0x7fff001fed32 = t273;
    *(uint8_t*)0x7fff001fed31 = t274;
    *(uint64_t*)0x7fff001fed30 = v3386;

    // 0x14245eb49: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x88;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0xac;
    *(uint8_t*)0x7fff001fed54 = 0xd5;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0xbc;
    *(uint8_t*)0x7fff001fed51 = 0xa7;
    *(uint64_t*)0x7fff001fed50 = v3594;

    // 0x14245eb5d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xe5;
    *(uint8_t*)0x7fff001fed46 = 0x8c;
    *(uint8_t*)0x7fff001fed45 = 0x18;
    *(uint8_t*)0x7fff001fed44 = 0x6e;
    *(uint8_t*)0x7fff001fed43 = 0xc3;
    *(uint8_t*)0x7fff001fed42 = 0x7d;
    *(uint8_t*)0x7fff001fed41 = 0x68;
    *(uint64_t*)0x7fff001fed40 = v3614;

    // 0x14245eb67: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t275;
    *(uint8_t*)0x7fff001fed5e = t276;
    *(uint8_t*)0x7fff001fed5d = t277;
    *(uint8_t*)0x7fff001fed5c = t278;
    *(uint8_t*)0x7fff001fed5b = t279;
    *(uint8_t*)0x7fff001fed5a = t280;
    *(uint8_t*)0x7fff001fed59 = t281;
    *(uint64_t*)0x7fff001fed58 = v3633;

    // 0x14245eba1: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3518;

    // 0x14245ebd4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245ebe8: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3785;

    // 0x14245ec2b: mov dword ptr [rax + rdx], r14d
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14245ecb1: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed20 = v3956;

    // 0x14245ecb5: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14245ed29: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4183;

    // 0x14245ed3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4122;

    // 0x14245ed52: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3661;

    // 0x14245ed5a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3816;

    // 0x14245ed5e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3836;

    // 0x14245ed68: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x14245edae: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4389;

    // 0x14245edbc: mov edx, esi
    *(bytes<0>*)<sym> = t282;

    // 0x14245edbe: and edx, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x14245edc1: shl edx, 9
    *(bytes<0>*)<sym> = t284;

    // 0x14245edc4: mov eax, esi
    *(bytes<0>*)<sym> = t282;

    // 0x14245edc6: shl eax, 9
    *(bytes<0>*)<sym> = t285;

    // 0x14245edce: and eax, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x14245edd0: or eax, edx
    *(bytes<0>*)<sym> = t287;

    // 0x14245edda: or ecx, r15d
    *(bytes<0>*)<sym> = t288;

    // 0x14245eddd: lea r11d, [rax + r15]
    *(bytes<0>*)<sym> = t289;

    // 0x14245ede4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t290;
    *(uint8_t*)0x7fff001fedc6 = t291;
    *(uint8_t*)0x7fff001fedc5 = t292;
    *(uint8_t*)0x7fff001fedc4 = t293;
    *(uint8_t*)0x7fff001fedc3 = t294;
    *(uint8_t*)0x7fff001fedc2 = t295;
    *(uint8_t*)0x7fff001fedc1 = t296;
    *(uint64_t*)0x7fff001fedc0 = v4453;

    // 0x14245edeb: sub r11d, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x14245edf4: mov r8d, esi
    *(bytes<0>*)<sym> = t282;

    // 0x14245edf7: and r8d, r10d
    *(bytes<0>*)<sym> = t298;

    // 0x14245edff: and eax, edi
    *(bytes<0>*)<sym> = t299;

    // 0x14245ee05: and r10d, esi
    *(bytes<0>*)<sym> = t300;

    // 0x14245ee08: mov r9d, esi
    *(bytes<0>*)<sym> = t301;

    // 0x14245ee0b: and r9d, r14d
    *(bytes<0>*)<sym> = t302;

    // 0x14245ee0e: shl r9d, 9
    *(bytes<0>*)<sym> = t303;

    // 0x14245ee12: shl esi, 9
    *(bytes<0>*)<sym> = t304;

    // 0x14245ee1a: and esi, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x14245ee1c: or esi, r9d
    *(bytes<0>*)<sym> = t306;

    // 0x14245ee1f: shr r8d, 0xd
    *(bytes<0>*)<sym> = t307;

    // 0x14245ee23: or r8d, esi
    *(bytes<0>*)<sym> = t308;

    // 0x14245ee26: cmp ebx, edx
    *(bytes<0>*)<sym> = t309;

    // 0x14245ee28: adc r8d, 0
    *(bytes<0>*)<sym> = t310;

    // 0x14245ee3a: mov qword ptr [rdx + r12], rcx
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v4617;

    // 0x14245ee46: and r12d, ecx
    *(bytes<0>*)<sym> = t318;

    // 0x14245ee4b: cmp eax, r15d
    *(bytes<0>*)<sym> = t319;

    // 0x14245ee51: and r11d, edi
    *(bytes<0>*)<sym> = t320;

    // 0x14245ee56: cmp r11d, eax
    *(bytes<0>*)<sym> = t321;

    // 0x14245ee5c: lea edi, [rdx + r8]
    *(bytes<0>*)<sym> = t322;

    // 0x14245ee62: sub eax, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x14245ee73: and r15d, eax
    *(bytes<0>*)<sym> = t324;

    // 0x14245ee78: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t325;

    // 0x14245ee81: and ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x14245ee83: add edx, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x14245ee86: dec edx
    *(bytes<0>*)<sym> = t328;

    // 0x14245ee88: and edx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x14245ee91: cmp edx, edi
    *(bytes<0>*)<sym> = t330;

    // 0x14245ee96: or eax, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x14245ee98: shr r10d, 0xd
    *(bytes<0>*)<sym> = t332;

    // 0x14245eea7: and r14d, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x14245eeaa: shl r14d, 9
    *(bytes<0>*)<sym> = t334;

    // 0x14245eeae: or r14d, r10d
    *(bytes<0>*)<sym> = t335;

    // 0x14245eeb1: shl ecx, 9
    *(bytes<0>*)<sym> = t336;

    // 0x14245eeba: and ecx, r10d
    *(bytes<0>*)<sym> = t337;

    // 0x14245eebd: or ecx, r14d
    *(bytes<0>*)<sym> = t338;

    // 0x14245eec3: cmp r9d, esi
    *(bytes<0>*)<sym> = t339;

    // 0x14245eeca: cmp r12d, esi
    *(bytes<0>*)<sym> = t340;

    // 0x14245eedf: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t341;
    *(uint8_t*)0x7fff001fedd6 = t342;
    *(uint8_t*)0x7fff001fedd5 = t343;
    *(uint8_t*)0x7fff001fedd4 = t344;
    *(uint8_t*)0x7fff001fedd3 = t345;
    *(uint8_t*)0x7fff001fedd2 = t346;
    *(uint8_t*)0x7fff001fedd1 = t347;
    *(uint64_t*)0x7fff001fedd0 = v4898;

    // 0x14245eee3: adc r10d, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x14245eef0: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fed27 = t341;
    *(uint8_t*)0x7fff001fed26 = t342;
    *(uint8_t*)0x7fff001fed25 = t343;
    *(uint8_t*)0x7fff001fed24 = t344;
    *(uint8_t*)0x7fff001fed23 = t345;
    *(uint8_t*)0x7fff001fed22 = t346;
    *(uint8_t*)0x7fff001fed21 = t347;
    *(uint64_t*)0x7fff001fed20 = v4898;

    // 0x14245eef4: cmp r15d, edx
    *(bytes<0>*)<sym> = t349;

    // 0x14245eefc: movzx ecx, bl
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x14245ef02: or edx, 7
    *(bytes<0>*)<sym> = t352;

    // 0x14245ef05: add edx, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x14245ef07: add eax, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x14245ef0a: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v4912;

    // 0x14245ef11: sub eax, edx
    *(bytes<0>*)<sym> = t362;

    // 0x14245ef13: add eax, 7
    *(bytes<0>*)<sym> = t363;

    // 0x14245ef38: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t364;
    *(uint8_t*)0x7fff001fedc6 = t365;
    *(uint8_t*)0x7fff001fedc5 = t366;
    *(uint8_t*)0x7fff001fedc4 = t367;
    *(uint8_t*)0x7fff001fedc3 = t368;
    *(uint8_t*)0x7fff001fedc2 = t369;
    *(uint8_t*)0x7fff001fedc1 = t370;
    *(uint64_t*)0x7fff001fedc0 = v5050;

    // 0x14245ef43: and eax, 1
    *(bytes<0>*)<sym> = t371;

    // 0x14245ef49: or ecx, 0xffff0
    *(bytes<0>*)<sym> = t372;

    // 0x14245efad: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5202;

    // 0x14245f040: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xddae5afe2e7ad386;

    // 0x14245f046: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5383;

    // 0x14245f058: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v5121;

    // 0x14245f0f6: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f0ff: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f13b: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f144: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f157: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f165: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f194: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x1;
    *(uint8_t*)0x7fff001fedde = 0x52;
    *(uint8_t*)0x7fff001feddd = 0xab;
    *(uint8_t*)0x7fff001feddc = 0xe7;
    *(uint8_t*)0x7fff001feddb = 0x9d;
    *(uint8_t*)0x7fff001fedda = 0xb8;
    *(uint8_t*)0x7fff001fedd9 = 0xe8;
    *(uint64_t*)0x7fff001fedd8 = v5911;

    // 0x14245f2e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v6280;

    // 0x14245f2f6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t387;
    *(uint8_t*)0x7fff001fedee = t388;
    *(uint8_t*)0x7fff001feded = t389;
    *(uint8_t*)0x7fff001fedec = t390;
    *(uint8_t*)0x7fff001fedeb = t391;
    *(uint8_t*)0x7fff001fedea = t392;
    *(uint8_t*)0x7fff001fede9 = t393;
    *(uint64_t*)0x7fff001fede8 = v6295;

    // 0x14245f32d: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v6011;

    // 0x14245f347: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f375: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6440;

    // 0x14245f383: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xf3;
    *(uint8_t*)0x7fff001fede6 = 0x66;
    *(uint8_t*)0x7fff001fede5 = 0xc7;
    *(uint8_t*)0x7fff001fede4 = 0x8c;
    *(uint8_t*)0x7fff001fede3 = 0xbf;
    *(uint8_t*)0x7fff001fede2 = 0x77;
    *(uint8_t*)0x7fff001fede1 = 0xfb;
    *(uint64_t*)0x7fff001fede0 = v6469;

    // 0x14245f494: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6786;

    // 0x14245f4b9: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6829;

    // 0x14245f5b8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7135;

    // 0x14245f5c0: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x36;
    *(uint8_t*)0x7fff001fed86 = 0x71;
    *(uint8_t*)0x7fff001fed85 = 0x8;
    *(uint8_t*)0x7fff001fed84 = 0x7a;
    *(uint8_t*)0x7fff001fed83 = 0x8b;
    *(uint8_t*)0x7fff001fed82 = 0x29;
    *(uint8_t*)0x7fff001fed81 = 0xd5;
    *(uint64_t*)0x7fff001fed80 = v7148;

    // 0x14245f619: cmp r10, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x14245f64d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7312;

    // 0x14245f762: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245f7ee: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x58;
    *(uint8_t*)0x7fff001fee1e = 0x14;
    *(uint8_t*)0x7fff001fee1d = 0xe9;
    *(uint8_t*)0x7fff001fee1c = 0xaf;
    *(uint8_t*)0x7fff001fee1b = 0x8;
    *(uint8_t*)0x7fff001fee1a = 0xc5;
    *(uint8_t*)0x7fff001fee19 = 0xd9;
    *(uint64_t*)0x7fff001fee18 = v7840;

    // 0x14245f89e: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x14;
    *(uint8_t*)0x7fff001fee45 = 0xe9;
    *(uint8_t*)0x7fff001fee44 = 0xaf;
    *(uint8_t*)0x7fff001fee43 = 0x8;
    *(uint8_t*)0x7fff001fee42 = 0xc5;
    *(uint8_t*)0x7fff001fee41 = 0xd9;
    *(uint64_t*)0x7fff001fee40 = v8048;

    // 0x14245f8a2: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v8038;

    // 0x14245f8d2: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t402;
    *(uint8_t*)0x7fff001fee76 = t403;
    *(uint8_t*)0x7fff001fee75 = t404;
    *(uint8_t*)0x7fff001fee74 = t405;
    *(uint8_t*)0x7fff001fee73 = t406;
    *(uint8_t*)0x7fff001fee72 = t407;
    *(uint8_t*)0x7fff001fee71 = t408;
    *(uint64_t*)0x7fff001fee70 = v8125;

    // 0x14245f8f2: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t409;
    *(uint8_t*)0x7fff001fee96 = t410;
    *(uint8_t*)0x7fff001fee95 = t411;
    *(uint8_t*)0x7fff001fee94 = t412;
    *(uint8_t*)0x7fff001fee93 = t413;
    *(uint8_t*)0x7fff001fee92 = t414;
    *(uint8_t*)0x7fff001fee91 = t415;
    *(uint64_t*)0x7fff001fee90 = v8168;

    // 0x14245f916: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v8203;

    // 0x14245f997: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v8364;

    // 0x14245f9b1: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t430;
    *(uint8_t*)0x7fff001fef9e = t431;
    *(uint8_t*)0x7fff001fef9d = t432;
    *(uint8_t*)0x7fff001fef9c = t433;
    *(uint8_t*)0x7fff001fef9b = t434;
    *(uint8_t*)0x7fff001fef9a = t435;
    *(uint8_t*)0x7fff001fef99 = t436;
    *(uint64_t*)0x7fff001fef98 = v8397;

    // 0x14245f9d1: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v8432;

    // 0x14245fa31: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0xc8;
    *(uint8_t*)0x7fff001fefdd = 0xe3;
    *(uint8_t*)0x7fff001fefdc = 0xb7;
    *(uint8_t*)0x7fff001fefdb = 0xf8;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xd9;
    *(uint64_t*)0x7fff001fefd8 = v8537;

    // 0x1403bae67: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x1403bae6c;

    // 0x1403bae74: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xae;
    *(uint64_t*)0x7fff001feff8 = 0x1403bae78;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t444;
    *(uint8_t*)0x152abe79db8e8ba = t444;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t445;
    *(uint8_t*)0x152abe79db8e8ba = t445;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t446;
    *(uint8_t*)0x152abe79db8e8ba = t446;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t447;
    *(uint8_t*)0x152abe79db8e8ba = t447;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t448;
    *(uint8_t*)0x152abe79db8e8ba = t448;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t449;
    *(uint8_t*)0x152abe79db8e8ba = t449;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t450;
    *(uint8_t*)0x152abe79db8e8ba = t450;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t451;
    *(uint8_t*)0x152abe79db8e8ba = t451;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t452;
    *(uint8_t*)0x152abe79db8e8ba = t452;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t453;
    *(uint8_t*)0x152abe79db8e8ba = t453;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t454;
    *(uint8_t*)0x152abe79db8e8ba = t454;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t455;
    *(uint8_t*)0x152abe79db8e8ba = t455;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t456;
    *(uint8_t*)0x152abe79db8e8ba = t456;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t457;
    *(uint8_t*)0x152abe79db8e8ba = t457;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t458;
    *(uint8_t*)0x152abe79db8e8ba = t458;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t459;
    *(uint8_t*)0x152abe79db8e8ba = t459;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t460;
    *(uint8_t*)0x152abe79db8e8ba = t460;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t461;
    *(uint8_t*)0x152abe79db8e8ba = t461;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t462;
    *(uint8_t*)0x152abe79db8e8ba = t462;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t463;
    *(uint8_t*)0x152abe79db8e8ba = t463;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t464;
    *(uint8_t*)0x152abe79db8e8ba = t464;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t465;
    *(uint8_t*)0x152abe79db8e8ba = t465;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t466;
    *(uint8_t*)0x152abe79db8e8ba = t466;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t467;
    *(uint8_t*)0x152abe79db8e8ba = t467;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t468;
    *(uint8_t*)0x152abe79db8e8ba = t468;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t469;
    *(uint8_t*)0x152abe79db8e8ba = t469;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t470;
    *(uint8_t*)0x152abe79db8e8ba = t470;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t471;
    *(uint8_t*)0x152abe79db8e8ba = t471;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t472;
    *(uint8_t*)0x152abe79db8e8ba = t472;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t473;
    *(uint8_t*)0x152abe79db8e8ba = t473;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t474;
    *(uint8_t*)0x152abe79db8e8ba = t474;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t475;
    *(uint8_t*)0x152abe79db8e8ba = t475;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t476;
    *(uint8_t*)0x152abe79db8e8ba = t476;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t477;
    *(uint8_t*)0x152abe79db8e8ba = t477;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t478;
    *(uint8_t*)0x152abe79db8e8ba = t478;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t479;
    *(uint8_t*)0x152abe79db8e8ba = t479;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t480;
    *(uint8_t*)0x152abe79db8e8ba = t480;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t481;
    *(uint8_t*)0x152abe79db8e8ba = t481;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t482;
    *(uint8_t*)0x152abe79db8e8ba = t482;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t483;
    *(uint8_t*)0x152abe79db8e8ba = t483;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t484;
    *(uint8_t*)0x152abe79db8e8ba = t484;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t485;
    *(uint8_t*)0x152abe79db8e8ba = t485;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t486;
    *(uint8_t*)0x152abe79db8e8ba = t486;
```
