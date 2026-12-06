# Devirtualized pseudocode — chain bdll_180403ca5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180403ca5` |
| seed | `0x992704d05ce56ccf` |
| insns_emulated | `4000` |
| expected_insns | `5528` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181340657` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3579 |
| raw mem_writes | 2510 |
| stmts after lifting | 6089 |
| constant-only writes before fold | 4531 |
| constant-only writes after fold  | 4531 |
| byte-stores coalesced | 244 |
| stmts killed by DCE | 3200 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xcb53ab8eee94db95
   rcx = 0x1
   rdx = 0xffff
   r12 = 0x3fff
   r13 = 0xffff
   rsp = 0x7fff001fead0
   rip = 0x18134065b
```

## CSE common sub-expressions

```
    t1 = (v3421 ^ v3419)
    t2 = (v3423 * v3419)
    t3 = (v3434 >> 0x3c)
    t4 = (v3443 >> 0x20)
    t5 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
    t6 = (v3452 ^ v3430)
    t7 = (v3459 * v3419)
    t8 = (v3472 ^ v3470)
    t9 = (v3474 * v3470)
   t10 = (v3485 >> 0x3c)
   t11 = (v3494 >> 0x20)
   t12 = (v3496 >> (zext<64>(extract<7:0>(v3487)) & 0x3f))
   t13 = (v3503 ^ v3481)
   t14 = (v3510 * v3470)
   t15 = (v3517 ^ v3466)
   t16 = concat(0x4e9a773d579493, ((v3594 == 1) ? 0x1 : 0x0))
   t17 = (v3604 ^ v3602)
   t18 = (v3606 * v3602)
   t19 = (v3617 >> 0x3c)
   t20 = (v3626 >> 0x20)
   t21 = (v3628 >> (zext<64>(extract<7:0>(v3619)) & 0x3f))
   t22 = (v3635 ^ v3613)
   t23 = (v3642 * v3602)
   t24 = (v3649 ^ v3466)
   t25 = concat(0x0, ((v3675 == 1) ? 0x1 : 0x0))
   t26 = (v3694 ^ v3692)
   t27 = (v3696 * v3692)
   t28 = (v3707 >> 0x3c)
   t29 = (v3716 >> 0x20)
   t30 = (v3718 >> (zext<64>(extract<7:0>(v3709)) & 0x3f))
   t31 = (v3725 ^ v3703)
   t32 = (v3732 * v3692)
   t33 = concat(0x4e9a773d579493, (((v3594 == 1) ? 0x1 : 0x0) & ((v3675 == 1) ? 0x1 : 0x0)))
   t34 = (v3739 ^ v3466)
   t35 = concat(0x0, ((v3779 == 1) ? 0x1 : 0x0))
   t36 = (v3417 ^ v3790)
   t37 = (v3792 * v3790)
   t38 = (v3803 >> 0x3c)
   t39 = (v3812 >> 0x20)
   t40 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t41 = (v3821 ^ v3799)
   t42 = (v3828 * v3790)
   t43 = (v3835 ^ v3466)
   t44 = (v3875 + v3867)
   t45 = (v3952 ^ v3950)
   t46 = (v3954 * v3950)
   t47 = (v3965 >> 0x3c)
   t48 = (v3974 >> 0x20)
   t49 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t50 = (v3983 ^ v3961)
   t51 = (v3998 * v3950)
   t52 = (v4011 ^ v4009)
   t53 = (v4013 * v4009)
   t54 = (v4024 >> 0x3c)
   t55 = (v4033 >> 0x20)
   t56 = (v4035 >> (zext<64>(extract<7:0>(v4026)) & 0x3f))
   t57 = (v4042 ^ v4020)
   t58 = (v4049 * v4009)
   t59 = (v4056 ^ v4005)
   t60 = concat(extract<63:8>(v3757), ((v4122 == 1) ? 0x1 : 0x0))
   t61 = (v4132 ^ v4130)
   t62 = (v4134 * v4130)
   t63 = (v4145 >> 0x3c)
   t64 = (v4154 >> 0x20)
   t65 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t66 = (v4163 ^ v4141)
   t67 = (v4170 * v4130)
   t68 = (v4177 ^ v4005)
   t69 = concat(0x0, ((v4196 == 1) ? 0x1 : 0x0))
   t70 = (v4206 ^ v4204)
   t71 = (v4208 * v4204)
   t72 = (v4219 >> 0x3c)
   t73 = (v4228 >> 0x20)
   t74 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t75 = (v4237 ^ v4215)
   t76 = (v4244 * v4204)
   t77 = (v4251 ^ v4005)
   t78 = concat(0x4e9a773d579493, ((v4270 == 1) ? 0x1 : 0x0))
   t79 = (v3948 ^ v4278)
   t80 = (v4280 * v4278)
   t81 = (v4291 >> 0x3c)
   t82 = (v4300 >> 0x20)
   t83 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t84 = (v4309 ^ v4287)
   t85 = (v4491 * v4278)
   t86 = (v4498 ^ v4005)
   t87 = (v4587 + v4539)
   t88 = zext<?>(v4659)
   t89 = concat(extract<63:8>(v4660), (((v4196 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)))
   t90 = concat(extract<63:8>(v4660), ((((v4196 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)) & ((v4270 == 1) ? 0x1 : 0x0)))
   t91 = zext<?>(v4677)
   t92 = concat(0x0, ((v4270 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, (((v4270 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((v4270 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)) & ((v4196 == 1) ? 0x1 : 0x0)))
   t95 = zext<?>(v5127)
   t96 = zext<?>(v5137)
   t97 = concat(extract<63:8>(v5138), (((v3779 == 1) ? 0x1 : 0x0) & ((v3594 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v5138), 0x0)
   t99 = (v5385 * v5387)
  t100 = (v5426 * v5420)
  t101 = (v5428 + v5389)
  t102 = (v5387 * v5424)
  t103 = (v5420 * v5383)
  t104 = (v5450 + v5457)
  t105 = (v5459 + v5440)
  t106 = (v5475 + v5467)
  t107 = (v5477 + v5444)
  t108 = -(v5527)
  t109 = (v5562 * v5564)
  t110 = (v5615 * v5609)
  t111 = (v5617 + v5566)
  t112 = (v5564 * v5613)
  t113 = (v5609 * v5560)
  t114 = (v5638 + v5648)
  t115 = (v5656 + v5631)
  t116 = (v5664 + v5642)
  t117 = (v5703 * v5457)
  t118 = (v5729 * v5457)
  t119 = (v5648 - v5869)
  t120 = (v5871 + v5631)
  t121 = (v6278 + v3839)
  t122 = (v9750 ^ v9746)
  t123 = (v9752 * v9746)
  t124 = (v9763 >> 0x3c)
  t125 = (v9772 >> 0x20)
  t126 = (v9774 >> (zext<64>(extract<7:0>(v9765)) & 0x3f))
  t127 = (v9781 ^ v9759)
  t128 = (v9796 * v9746)
  t129 = (v9809 ^ v9807)
  t130 = (v9811 * v9807)
  t131 = (v9822 >> 0x3c)
  t132 = (v9831 >> 0x20)
  t133 = (v9833 >> (zext<64>(extract<7:0>(v9824)) & 0x3f))
  t134 = (v9840 ^ v9818)
  t135 = (v9847 * v9807)
  t136 = (v9803 ^ v9854)
  t137 = (v9865 ^ v9858)
  t138 = (v9876 ^ v9874)
  t139 = (v9878 * v9874)
  t140 = (v9889 >> 0x3c)
  t141 = (v9898 >> 0x20)
  t142 = (v9900 >> (zext<64>(extract<7:0>(v9891)) & 0x3f))
  t143 = (v9907 ^ v9885)
  t144 = (v9914 * v9874)
  t145 = (v9921 ^ v9854)
  t146 = (v9932 ^ v9925)
  t147 = (v9934 | v9867)
  t148 = concat(0x0, ((v9982 == 1) ? 0x1 : 0x0))
  t149 = (v9988 ^ v9986)
  t150 = (v9990 * v9986)
  t151 = (v10001 >> 0x3c)
  t152 = (v10010 >> 0x20)
  t153 = (v10012 >> (zext<64>(extract<7:0>(v10003)) & 0x3f))
  t154 = (v10019 ^ v9997)
  t155 = (v10026 * v9986)
  t156 = (v10033 ^ v9854)
  t157 = concat(0x0, ((v10066 == 1) ? 0x1 : 0x0))
  t158 = (v9748 ^ v10070)
  t159 = (v10072 * v10070)
  t160 = (v10083 >> 0x3c)
  t161 = (v10092 >> 0x20)
  t162 = (v10094 >> (zext<64>(extract<7:0>(v10085)) & 0x3f))
  t163 = (v10101 ^ v10079)
  t164 = (v10108 * v10070)
  t165 = (v10115 ^ v9854)
  t166 = (v10137 - v9971)
  t167 = (v10179 + v10160)
  t168 = -(v10226)
  t169 = (v10228 & v10236)
  t170 = -(v10224)
  t171 = (v10224 >> 0x2a)
  t172 = zext<?>(v10272)
  t173 = zext<?>(v10281)
  t174 = (v10247 & v10236)
  t175 = zext<?>(v10305)
  t176 = (v10306 << 0x2a)
  t177 = (v10314 | v10290)
  t178 = (v10330 ^ v10328)
  t179 = (v10334 * v10328)
  t180 = (v10345 >> 0x3c)
  t181 = (v10354 >> 0x20)
  t182 = (v10356 >> (zext<64>(extract<7:0>(v10347)) & 0x3f))
  t183 = (v10363 ^ v10341)
  t184 = (v10379 ^ v10377)
  t185 = (v10381 * v10377)
  t186 = (v10392 >> 0x3c)
  t187 = (v10401 >> 0x20)
  t188 = (v10403 >> (zext<64>(extract<7:0>(v10394)) & 0x3f))
  t189 = (v10370 * v10328)
  t190 = (v10410 ^ v10388)
  t191 = (v10421 * v10377)
  t192 = (v10428 ^ v10417)
  t193 = concat(0x0, ((v10454 == 1) ? 0x1 : 0x0))
  t194 = (v10473 ^ v10471)
  t195 = (v10475 * v10471)
  t196 = (v10486 >> 0x3c)
  t197 = (v10495 >> 0x20)
  t198 = (v10497 >> (zext<64>(extract<7:0>(v10488)) & 0x3f))
  t199 = (v10504 ^ v10482)
  t200 = (v10511 * v10471)
  t201 = (v10518 ^ v10417)
  t202 = concat(extract<63:8>(v10432), ((v10537 == 1) ? 0x1 : 0x0))
  t203 = (v10547 ^ v10545)
  t204 = (v10560 * v10545)
  t205 = (v10571 >> 0x3c)
  t206 = (v10580 >> 0x20)
  t207 = (v10582 >> (zext<64>(extract<7:0>(v10573)) & 0x3f))
  t208 = (v10589 ^ v10567)
  t209 = (v10596 * v10545)
  t210 = zext<?>(v10607)
  t211 = concat(extract<63:8>(v10608), (((v10454 == 1) ? 0x1 : 0x0) & ((v10537 == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v10608), 0x0)
  t213 = (v10603 ^ v10417)
  t214 = concat(0x0, ((v10646 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v10662)
  t216 = (v10674 ^ v10672)
  t217 = (v10676 * v10672)
  t218 = (v10687 >> 0x3c)
  t219 = (v10696 >> 0x20)
  t220 = (v10698 >> (zext<64>(extract<7:0>(v10689)) & 0x3f))
  t221 = (v10705 ^ v10683)
  t222 = (v10716 * v10672)
  t223 = (v10723 ^ v10417)
  t224 = (v10745 - v10147)
  t225 = (v10771 + v10763)
  t226 = concat(extract<63:8>(v10727), 0x0)
  t227 = concat(extract<63:8>(v10332), 0x1)
  t228 = concat(extract<63:8>(v10332), 0x0)
  t229 = zext<?>(v20548)
  t230 = concat(extract<63:8>(v20549), 0x0)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2247)
  t288 = extract<55:48>(v2247)
  t289 = extract<47:40>(v2247)
  t290 = extract<39:32>(v2247)
  t291 = extract<31:24>(v2247)
  t292 = extract<23:16>(v2247)
  t293 = extract<15:8>(v2247)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = (v3579 - v3586)
  t316 = ((v3594 == 1) ? 0x1 : 0x0)
  t317 = (v3653 - v3660)
  t318 = (v3757 - v3764)
  t319 = ((v3779 == 1) ? 0x1 : 0x0)
  t320 = extract<31:0>(v3781)
  t321 = extract<63:56>(v3839)
  t322 = extract<55:48>(v3839)
  t323 = extract<47:40>(v3839)
  t324 = extract<39:32>(v3839)
  t325 = extract<31:24>(v3839)
  t326 = extract<23:16>(v3839)
  t327 = extract<15:8>(v3839)
  t328 = (v4107 - v4114)
  t329 = ((v4122 == 1) ? 0x1 : 0x0)
  t330 = (v4181 - v4188)
  t331 = ((v4196 == 1) ? 0x1 : 0x0)
  t332 = (v4255 - v4262)
  t333 = ((v4270 == 1) ? 0x1 : 0x0)
  t334 = extract<63:56>(v4355)
  t335 = extract<55:48>(v4355)
  t336 = extract<47:40>(v4355)
  t337 = extract<39:32>(v4355)
  t338 = extract<31:24>(v4355)
  t339 = extract<23:16>(v4355)
  t340 = extract<15:8>(v4355)
  t341 = extract<63:56>(v4368)
  t342 = extract<55:48>(v4368)
  t343 = extract<47:40>(v4368)
  t344 = extract<39:32>(v4368)
  t345 = extract<31:24>(v4368)
  t346 = extract<23:16>(v4368)
  t347 = extract<15:8>(v4368)
  t348 = extract<63:56>(v4381)
  t349 = extract<55:48>(v4381)
  t350 = extract<47:40>(v4381)
  t351 = extract<39:32>(v4381)
  t352 = extract<31:24>(v4381)
  t353 = extract<23:16>(v4381)
  t354 = extract<15:8>(v4381)
  t355 = extract<63:56>(v4394)
  t356 = extract<55:48>(v4394)
  t357 = extract<47:40>(v4394)
  t358 = extract<39:32>(v4394)
  t359 = extract<31:24>(v4394)
  t360 = extract<23:16>(v4394)
  t361 = extract<15:8>(v4394)
  t362 = extract<63:56>(v4420)
  t363 = extract<55:48>(v4420)
  t364 = extract<47:40>(v4420)
  t365 = extract<39:32>(v4420)
  t366 = extract<31:24>(v4420)
  t367 = extract<23:16>(v4420)
  t368 = extract<15:8>(v4420)
  t369 = extract<31:0>(v4198)
  t370 = ((((v4196 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)) & ((v4270 == 1) ? 0x1 : 0x0))
  t371 = zext<?>(v4676)
  t372 = ((((v4270 == 1) ? 0x1 : 0x0) & ((v4122 == 1) ? 0x1 : 0x0)) & ((v4196 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v5126)
  t374 = extract<63:56>(v5508)
  t375 = extract<55:48>(v5508)
  t376 = extract<47:40>(v5508)
  t377 = extract<39:32>(v5508)
  t378 = extract<31:24>(v5508)
  t379 = extract<23:16>(v5508)
  t380 = extract<15:8>(v5508)
  t381 = extract<63:56>(v5541)
  t382 = extract<55:48>(v5541)
  t383 = extract<47:40>(v5541)
  t384 = extract<39:32>(v5541)
  t385 = extract<31:24>(v5541)
  t386 = extract<23:16>(v5541)
  t387 = extract<15:8>(v5541)
  t388 = extract<63:56>(v5684)
  t389 = extract<55:48>(v5684)
  t390 = extract<47:40>(v5684)
  t391 = extract<39:32>(v5684)
  t392 = extract<31:24>(v5684)
  t393 = extract<23:16>(v5684)
  t394 = extract<15:8>(v5684)
  t395 = extract<63:56>(v5810)
  t396 = extract<55:48>(v5810)
  t397 = extract<47:40>(v5810)
  t398 = extract<39:32>(v5810)
  t399 = extract<31:24>(v5810)
  t400 = extract<23:16>(v5810)
  t401 = extract<15:8>(v5810)
  t402 = extract<63:56>(v5891)
  t403 = extract<55:48>(v5891)
  t404 = extract<47:40>(v5891)
  t405 = extract<39:32>(v5891)
  t406 = extract<31:24>(v5891)
  t407 = extract<23:16>(v5891)
  t408 = extract<15:8>(v5891)
  t409 = extract<63:56>(v6525)
  t410 = extract<55:48>(v6525)
  t411 = extract<47:40>(v6525)
  t412 = extract<39:32>(v6525)
  t413 = extract<31:24>(v6525)
  t414 = extract<23:16>(v6525)
  t415 = extract<15:8>(v6525)
  t416 = extract<63:56>(v6591)
  t417 = extract<55:48>(v6591)
  t418 = extract<47:40>(v6591)
  t419 = extract<39:32>(v6591)
  t420 = extract<31:24>(v6591)
  t421 = extract<23:16>(v6591)
  t422 = extract<15:8>(v6591)
  t423 = extract<63:56>(v6723)
  t424 = extract<55:48>(v6723)
  t425 = extract<47:40>(v6723)
  t426 = extract<39:32>(v6723)
  t427 = extract<31:24>(v6723)
  t428 = extract<23:16>(v6723)
  t429 = extract<15:8>(v6723)
  t430 = extract<63:56>(v6736)
  t431 = extract<55:48>(v6736)
  t432 = extract<47:40>(v6736)
  t433 = extract<39:32>(v6736)
  t434 = extract<31:24>(v6736)
  t435 = extract<23:16>(v6736)
  t436 = extract<15:8>(v6736)
  t437 = extract<63:56>(v6749)
  t438 = extract<55:48>(v6749)
  t439 = extract<47:40>(v6749)
  t440 = extract<39:32>(v6749)
  t441 = extract<31:24>(v6749)
  t442 = extract<23:16>(v6749)
  t443 = extract<15:8>(v6749)
  t444 = extract<63:56>(v6762)
  t445 = extract<55:48>(v6762)
  t446 = extract<47:40>(v6762)
  t447 = extract<39:32>(v6762)
  t448 = extract<31:24>(v6762)
  t449 = extract<23:16>(v6762)
  t450 = extract<15:8>(v6762)
  t451 = extract<63:56>(v6775)
  t452 = extract<55:48>(v6775)
  t453 = extract<47:40>(v6775)
  t454 = extract<39:32>(v6775)
  t455 = extract<31:24>(v6775)
  t456 = extract<23:16>(v6775)
  t457 = extract<15:8>(v6775)
  t458 = (v10044 - v10051)
  t459 = extract<63:56>(v10119)
  t460 = extract<55:48>(v10119)
  t461 = extract<47:40>(v10119)
  t462 = extract<39:32>(v10119)
  t463 = extract<31:24>(v10119)
  t464 = extract<23:16>(v10119)
  t465 = extract<15:8>(v10119)
  t466 = (v10238 - 0x1)
  t467 = (0xffffffff + zext<?>(v10264))
  t468 = (v10272 - extract<31:0>(v10255))
  t469 = (v10281 + zext<?>(v10299))
  t470 = (v10432 - v10439)
  t471 = (v10522 - v10529)
  t472 = extract<63:56>(v10332)
  t473 = extract<55:48>(v10332)
  t474 = extract<47:40>(v10332)
  t475 = extract<39:32>(v10332)
  t476 = extract<31:24>(v10332)
  t477 = extract<23:16>(v10332)
  t478 = extract<15:8>(v10332)
  t479 = extract<31:0>(v10458)
  t480 = (v10624 - v10631)
  t481 = extract<31:0>(v10660)
  t482 = ((v10646 == 1) ? 0x1 : 0x0)
  t483 = extract<63:56>(v10727)
  t484 = extract<55:48>(v10727)
  t485 = extract<47:40>(v10727)
  t486 = extract<39:32>(v10727)
  t487 = extract<31:24>(v10727)
  t488 = extract<23:16>(v10727)
  t489 = extract<15:8>(v10727)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811c40d1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813448cc: mov rbp, rsp
    rbp = v2770;

    // 0x1813448d6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1813448e5: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1813448ed: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x181344944: mov rdx, r10
    rdx = v2805;

    // 0x181344947: xor rdx, rdi
    rdx = v2891;

    // 0x18134494e: mov rcx, rdx
    rcx = v2902;

    // 0x181344955: mov rax, rdx
    rax = v2902;

    // 0x18134496c: mov r9, r10
    r9 = v2805;

    // 0x18134496f: xor r9, r8
    r9 = v2938;

    // 0x181344976: mov rcx, r9
    rcx = v2949;

    // 0x18134497d: mov rdx, r9
    rdx = v2949;

    // 0x18134499f: mov r9, r10
    r9 = v2805;

    // 0x1813449a2: xor r9, r8
    r9 = v3000;

    // 0x1813449a9: mov rcx, r9
    rcx = v3011;

    // 0x1813449b0: mov rdi, r9
    rdi = v3011;

    // 0x1813449ce: mov r9, r10
    r9 = v2805;

    // 0x1813449d1: mov r11, r10
    r11 = v2805;

    // 0x1813449db: xor r9, r8
    r9 = v3058;

    // 0x1813449e2: mov rcx, r9
    rcx = v3082;

    // 0x1813449e9: mov r10, r9
    r10 = v3082;

    // 0x181344a61: mov rdi, r11
    rdi = v3062;

    // 0x181344a64: xor rdi, rdx
    rdi = v3249;

    // 0x181344a6b: mov rcx, rdi
    rcx = v3260;

    // 0x181344a72: mov r9, rdi
    r9 = v3260;

    // 0x181344a9f: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181344ae9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181344afb: mov r9, rax
    r9 = v3417;

    // 0x181344afe: xor r9, rdi
    r9 = t1;

    // 0x181344b01: imul r9, rdi
    r9 = t2;

    // 0x181344b05: mov rcx, r9
    rcx = v3430;

    // 0x181344b08: shr rcx, 0x3c
    rcx = t3;

    // 0x181344b0c: mov r8, r9
    r8 = v3430;

    // 0x181344b0f: shr r8, 0x20
    r8 = t4;

    // 0x181344b13: shr r8, cl
    r8 = t5;

    // 0x181344b16: xor r8, r9
    r8 = t6;

    // 0x181344b19: imul r8, rdi
    r8 = t7;

    // 0x181344b27: mov r9, rax
    r9 = v3417;

    // 0x181344b2a: xor r9, rdi
    r9 = t8;

    // 0x181344b2d: imul r9, rdi
    r9 = t9;

    // 0x181344b31: mov rcx, r9
    rcx = v3481;

    // 0x181344b34: shr rcx, 0x3c
    rcx = t10;

    // 0x181344b38: mov r10, r9
    r10 = v3481;

    // 0x181344b3b: shr r10, 0x20
    r10 = t11;

    // 0x181344b3f: shr r10, cl
    r10 = t12;

    // 0x181344b42: xor r10, r9
    r10 = t13;

    // 0x181344b45: imul r10, rdi
    r10 = t14;

    // 0x181344b49: mov rdi, rbx
    rdi = v2807;

    // 0x181344b56: mov r15, rbx
    r15 = v2807;

    // 0x181344b71: sub rdi, rsi
    rdi = v3565;

    // 0x181344b78: xor r10, r8
    r10 = t15;

    // 0x181344b88: sete bl
    rbx = t16;

    // 0x181344b98: mov r10, rax
    r10 = v3417;

    // 0x181344b9b: xor r10, r9
    r10 = t17;

    // 0x181344b9e: imul r10, r9
    r10 = t18;

    // 0x181344ba2: mov rcx, r10
    rcx = v3613;

    // 0x181344ba5: shr rcx, 0x3c
    rcx = t19;

    // 0x181344ba9: mov r11, r10
    r11 = v3613;

    // 0x181344bac: shr r11, 0x20
    r11 = t20;

    // 0x181344bb0: shr r11, cl
    r11 = t21;

    // 0x181344bb3: xor r11, r10
    r11 = t22;

    // 0x181344bb6: imul r11, r9
    r11 = t23;

    // 0x181344bba: xor r11, r8
    r11 = t24;

    // 0x181344bcd: sete r9b
    r9 = t25;

    // 0x181344bd1: mov r13, r9
    r13 = v3677;

    // 0x181344be5: mov r10, rax
    r10 = v3417;

    // 0x181344be8: xor r10, r9
    r10 = t26;

    // 0x181344beb: imul r10, r9
    r10 = t27;

    // 0x181344bef: mov rcx, r10
    rcx = v3703;

    // 0x181344bf2: shr rcx, 0x3c
    rcx = t28;

    // 0x181344bf6: mov r11, r10
    r11 = v3703;

    // 0x181344bf9: shr r11, 0x20
    r11 = t29;

    // 0x181344bfd: shr r11, cl
    r11 = t30;

    // 0x181344c00: xor r11, r10
    r11 = t31;

    // 0x181344c03: imul r11, r9
    r11 = t32;

    // 0x181344c07: and bl, r13b
    rbx = t33;

    // 0x181344c0d: xor r11, r8
    r11 = t34;

    // 0x181344c1f: sete dl
    rdx = t35;

    // 0x181344c2f: xor rax, r9
    rax = t36;

    // 0x181344c32: imul rax, r9
    rax = t37;

    // 0x181344c36: mov rcx, rax
    rcx = v3799;

    // 0x181344c39: shr rcx, 0x3c
    rcx = t38;

    // 0x181344c3d: mov r10, rax
    r10 = v3799;

    // 0x181344c40: shr r10, 0x20
    r10 = t39;

    // 0x181344c44: shr r10, cl
    r10 = t40;

    // 0x181344c47: xor r10, rax
    r10 = t41;

    // 0x181344c4a: imul r10, r9
    r10 = t42;

    // 0x181344c4e: xor r10, r8
    r10 = t43;

    // 0x181344c58: add rdi, rsi
    rdi = v3364;

    // 0x181344c5b: mov rax, r10
    rax = v3839;

    // 0x181344c5e: sub rax, rdi
    rax = v3865;

    // 0x181344c6b: add r10, rax
    r10 = t44;

    // 0x181344c96: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181344ca5: mov r9, rax
    r9 = v3948;

    // 0x181344ca8: xor r9, r8
    r9 = t45;

    // 0x181344cab: imul r9, r8
    r9 = t46;

    // 0x181344caf: mov rcx, r9
    rcx = v3961;

    // 0x181344cb2: shr rcx, 0x3c
    rcx = t47;

    // 0x181344cb6: mov rdx, r9
    rdx = v3961;

    // 0x181344cb9: shr rdx, 0x20
    rdx = t48;

    // 0x181344cbd: shr rdx, cl
    rdx = t49;

    // 0x181344cc0: add r10, rdi
    r10 = v3857;

    // 0x181344cc3: xor rdx, r9
    rdx = t50;

    // 0x181344cc6: imul rdx, r8
    rdx = t51;

    // 0x181344cd4: mov r8, rax
    r8 = v3948;

    // 0x181344cd7: xor r8, rdi
    r8 = t52;

    // 0x181344cda: imul r8, rdi
    r8 = t53;

    // 0x181344cde: mov rcx, r8
    rcx = v4020;

    // 0x181344ce1: shr rcx, 0x3c
    rcx = t54;

    // 0x181344ce5: mov r9, r8
    r9 = v4020;

    // 0x181344ce8: shr r9, 0x20
    r9 = t55;

    // 0x181344cec: shr r9, cl
    r9 = t56;

    // 0x181344cef: xor r9, r8
    r9 = t57;

    // 0x181344cf2: imul r9, rdi
    r9 = t58;

    // 0x181344d0c: sub r15, r10
    r15 = v4080;

    // 0x181344d1a: xor r9, rdx
    r9 = t59;

    // 0x181344d2a: sete r11b
    r11 = t60;

    // 0x181344d3c: mov r8, rax
    r8 = v3948;

    // 0x181344d3f: xor r8, rdi
    r8 = t61;

    // 0x181344d42: imul r8, rdi
    r8 = t62;

    // 0x181344d46: mov rcx, r8
    rcx = v4141;

    // 0x181344d49: shr rcx, 0x3c
    rcx = t63;

    // 0x181344d4d: mov r9, r8
    r9 = v4141;

    // 0x181344d50: shr r9, 0x20
    r9 = t64;

    // 0x181344d54: shr r9, cl
    r9 = t65;

    // 0x181344d57: xor r9, r8
    r9 = t66;

    // 0x181344d5a: imul r9, rdi
    r9 = t67;

    // 0x181344d5e: xor r9, rdx
    r9 = t68;

    // 0x181344d6e: sete r14b
    r14 = t69;

    // 0x181344d80: mov r8, rax
    r8 = v3948;

    // 0x181344d83: xor r8, rdi
    r8 = t70;

    // 0x181344d86: imul r8, rdi
    r8 = t71;

    // 0x181344d8a: mov rcx, r8
    rcx = v4215;

    // 0x181344d8d: shr rcx, 0x3c
    rcx = t72;

    // 0x181344d91: mov r9, r8
    r9 = v4215;

    // 0x181344d94: shr r9, 0x20
    r9 = t73;

    // 0x181344d98: shr r9, cl
    r9 = t74;

    // 0x181344d9b: xor r9, r8
    r9 = t75;

    // 0x181344d9e: imul r9, rdi
    r9 = t76;

    // 0x181344da2: xor r9, rdx
    r9 = t77;

    // 0x181344db2: sete bl
    rbx = t78;

    // 0x181344dc2: xor rax, r8
    rax = t79;

    // 0x181344dc5: imul rax, r8
    rax = t80;

    // 0x181344dc9: mov rcx, rax
    rcx = v4287;

    // 0x181344dcc: shr rcx, 0x3c
    rcx = t81;

    // 0x181344dd0: mov rdi, rax
    rdi = v4287;

    // 0x181344dd3: shr rdi, 0x20
    rdi = t82;

    // 0x181344dd7: shr rdi, cl
    rdi = t83;

    // 0x181344dda: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181344dfa: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181344e06: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181344e12: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181344e21: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181344e3f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181344e91: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2876;

    // 0x181344e99: xor rdi, rax
    rdi = t84;

    // 0x181344e9c: imul rdi, r8
    rdi = t85;

    // 0x181344ea0: xor rdi, rdx
    rdi = t86;

    // 0x181344ea7: sub rdi, r10
    rdi = v4502;

    // 0x181344eae: sub rdi, r15
    rdi = v4520;

    // 0x181344ebb: mov rsi, r13
    rsi = v4489;

    // 0x181344ebe: xor rsi, rax
    rsi = v4547;

    // 0x181344ec5: mov rcx, rsi
    rcx = v4558;

    // 0x181344ecc: mov rdx, rsi
    rdx = v4558;

    // 0x181344ee0: add r8, rdi
    r8 = t87;

    // 0x181344ef4: mov rdi, r13
    rdi = v4489;

    // 0x181344ef7: xor rdi, rsi
    rdi = v4608;

    // 0x181344efe: mov rcx, rdi
    rcx = v4619;

    // 0x181344f05: mov rax, rdi
    rax = v4619;

    // 0x181344f16: mov ecx, r14d
    rcx = t88;

    // 0x181344f19: and cl, r11b
    rcx = t89;

    // 0x181344f1c: and cl, bl
    rcx = t90;

    // 0x181344f1e: movzx ecx, cl
    rcx = t91;

    // 0x181344f2c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2826;

    // 0x181344f3a: add rsi, r10
    rsi = v3990;

    // 0x181344f47: sub rdi, rsi
    rdi = v4723;

    // 0x181344f76: mov r10, r13
    r10 = v4489;

    // 0x181344f79: xor r10, rdx
    r10 = v4776;

    // 0x181344f80: mov rcx, r10
    rcx = v4787;

    // 0x181344f87: mov rbx, r10
    rbx = v4787;

    // 0x181344fb6: mov rbx, r13
    rbx = v4489;

    // 0x181344fb9: xor rbx, rdx
    rbx = v4846;

    // 0x181344fc0: mov rcx, rbx
    rcx = v4857;

    // 0x181344fc7: mov r10, rbx
    r10 = v4857;

    // 0x181345000: mov r14, r13
    r14 = v4489;

    // 0x181345003: xor r14, r10
    r14 = v4939;

    // 0x18134500a: mov rcx, r14
    rcx = v4950;

    // 0x181345011: mov r11, r14
    r11 = v4950;

    // 0x181345025: sub r11, qword ptr [rbp - 0x28]
    r11 = v4990;

    // 0x181345029: sub r11, qword ptr [rbp - 0x18]
    r11 = v4997;

    // 0x18134502d: sub r11, r8
    r11 = v5005;

    // 0x181345030: sub r11, rdi
    r11 = v5013;

    // 0x181345040: add rsi, qword ptr [rbp - 0x50]
    rsi = v4316;

    // 0x181345044: add rsi, rdi
    rsi = v5039;

    // 0x181345061: add rcx, rax
    rcx = v5057;

    // 0x181345064: mov r8, rcx
    r8 = v5089;

    // 0x18134506b: mov al, byte ptr [rbp - 1]
    rax = t92;

    // 0x18134506e: and al, byte ptr [rbp - 2]
    rax = t93;

    // 0x181345071: and al, byte ptr [rbp - 3]
    rax = t94;

    // 0x181345074: movzx eax, al
    rax = t95;

    // 0x18134507a: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t96;

    // 0x18134507d: and cl, byte ptr [rbp - 4]
    rcx = t97;

    // 0x181345080: and cl, byte ptr [rbp - 0x40]
    rcx = t98;

    // 0x181345086: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3677;

    // 0x181345093: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2826;

    // 0x1813450a5: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3385;

    // 0x1813450b5: or rcx, qword ptr [rbp - 0xa0]
    rcx = v5205;

    // 0x1813450be: mov r14, qword ptr [rbp - 0x30]
    r14 = v3538;

    // 0x1813450c5: or rcx, rdx
    rcx = v5212;

    // 0x1813450c8: or rcx, rax
    rcx = v5230;

    // 0x1813450cb: or rcx, r10
    rcx = v5237;

    // 0x1813450ce: or rcx, r9
    rcx = v5244;

    // 0x1813450db: imul rsi, rcx
    rsi = v5258;

    // 0x1813450e9: mov rax, rcx
    rax = v5251;

    // 0x1813450ec: mul rdx
    rax = v5264;

    // 0x1813450ef: add rdx, rsi
    rdx = v5260;

    // 0x18134510c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4342;

    // 0x181345117: mov r9, qword ptr [rbp - 0x90]
    r9 = v4329;

    // 0x181345125: add rdx, r9
    rdx = v5309;

    // 0x181345128: add rdx, rsi
    rdx = v5303;

    // 0x181345141: or r8, rdi
    r8 = v5194;

    // 0x181345152: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4355;

    // 0x181345159: imul r9, rbx
    r9 = t99;

    // 0x18134515d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3887;

    // 0x181345161: or rdx, qword ptr [rbp - 0x20]
    rdx = v4680;

    // 0x181345165: or r8, rdx
    r8 = v5376;

    // 0x181345168: mov rax, r8
    rax = v5402;

    // 0x18134516b: mov r11, qword ptr [rbp - 0x38]
    r11 = v4090;

    // 0x18134516f: or rax, r11
    rax = v5409;

    // 0x181345172: imul rax, rbx
    rax = v5387;

    // 0x181345184: imul rsi, rax
    rsi = t100;

    // 0x181345188: add rsi, r9
    rsi = t101;

    // 0x18134518b: imul rbx, r10
    rbx = t102;

    // 0x18134518f: imul rax, rdi
    rax = t103;

    // 0x1813451a0: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4394;

    // 0x1813451a7: add rdi, r14
    rdi = t104;

    // 0x1813451aa: add rdi, rbx
    rdi = t105;

    // 0x1813451b7: add r9, rdi
    r9 = t106;

    // 0x1813451ba: add r9, rax
    r9 = t107;

    // 0x1813451bd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5067;

    // 0x1813451c1: mov r15, qword ptr [rbp - 0x80]
    r15 = v4733;

    // 0x1813451c5: or rbx, r15
    rbx = v5495;

    // 0x1813451cc: add r9, rsi
    r9 = v5432;

    // 0x1813451d4: mov rax, qword ptr [rbp - 0xb0]
    rax = v4368;

    // 0x1813451db: sub r13, rax
    r13 = t108;

    // 0x1813451e2: add r13, rax
    r13 = v5527;

    // 0x1813451f8: mov rax, qword ptr [rbp - 0xb8]
    rax = v4381;

    // 0x1813451ff: imul r9, rax
    r9 = t109;

    // 0x181345203: mov rdi, r11
    rdi = v5411;

    // 0x181345206: mov r13, qword ptr [rbp - 0x100]
    r13 = v3540;

    // 0x18134520d: or rdi, r13
    rdi = v5572;

    // 0x181345210: or rdi, qword ptr [rbp - 0x68]
    rdi = v3153;

    // 0x181345218: or rdi, qword ptr [rbp - 0x70]
    rdi = v5588;

    // 0x18134521c: or rdi, rdx
    rdi = v5595;

    // 0x18134521f: imul rdi, rax
    rdi = v5564;

    // 0x181345231: imul r11, rdi
    r11 = t110;

    // 0x181345235: add r11, r9
    r11 = t111;

    // 0x181345246: imul rax, r10
    rax = t112;

    // 0x18134524a: imul rdi, rsi
    rdi = t113;

    // 0x18134525f: add rax, rsi
    rax = t114;

    // 0x181345262: add rax, r9
    rax = t115;

    // 0x181345265: add rax, rdi
    rax = t116;

    // 0x18134526c: add rax, r11
    rax = v5621;

    // 0x181345281: imul rdi, r14
    rdi = t117;

    // 0x181345285: mov r11, qword ptr [rbp - 0x58]
    r11 = v3242;

    // 0x18134529b: add r10, rdi
    r10 = v5705;

    // 0x1813452a8: imul rdi, r14
    rdi = t118;

    // 0x1813452ba: add r14, rdi
    r14 = v5731;

    // 0x1813452bd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4090;

    // 0x1813452c1: or rdi, r15
    rdi = v5495;

    // 0x1813452c4: mov r11, rdi
    r11 = v5751;

    // 0x1813452c7: or r11, r13
    r11 = v5572;

    // 0x1813452ca: or r11, rdx
    r11 = v5395;

    // 0x1813452cd: mov rax, qword ptr [rbp - 0x68]
    rax = v3153;

    // 0x1813452d5: or rax, qword ptr [rbp - 0x70]
    rax = v5776;

    // 0x1813452d9: or rax, r11
    rax = v5783;

    // 0x1813452dc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5067;

    // 0x1813452e0: or r11, rdx
    r11 = v5797;

    // 0x1813452e7: add r11, r10
    r11 = v5721;

    // 0x1813452f2: or rax, rdx
    rax = v5790;

    // 0x1813452f5: mov r11, rdx
    r11 = v5797;

    // 0x181345302: imul rdx, rax
    rdx = v5838;

    // 0x181345313: imul r10, qword ptr [rbp - 0xc8]
    r10 = v4407;

    // 0x181345323: mov rax, qword ptr [rbp - 0xd0]
    rax = v4420;

    // 0x18134532a: sub rsi, rax
    rsi = t119;

    // 0x18134532d: add rsi, r9
    rsi = t120;

    // 0x181345334: add rsi, rax
    rsi = v5869;

    // 0x181345341: imul r9, rcx
    r9 = v5899;

    // 0x18134534f: mov rax, rcx
    rax = v5251;

    // 0x181345352: mul rdx
    rax = v5905;

    // 0x181345355: add rdx, r9
    rdx = v5901;

    // 0x18134537a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4446;

    // 0x181345385: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4433;

    // 0x181345393: add rdx, rsi
    rdx = v5961;

    // 0x181345396: add rdx, r9
    rdx = v5955;

    // 0x1813453a9: or rdi, r8
    rdi = v5402;

    // 0x1813453ac: or rdi, r11
    rdi = v6008;

    // 0x1813453b9: imul rax, rdi
    rax = v6022;

    // 0x1813453e4: imul rsi, rcx
    rsi = v6053;

    // 0x1813453f2: mov rax, rcx
    rax = v5251;

    // 0x1813453f5: mul rdx
    rax = v6059;

    // 0x1813453f8: add rdx, rsi
    rdx = v6055;

    // 0x181345415: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4472;

    // 0x181345420: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4459;

    // 0x18134542e: add rdx, rsi
    rdx = v6104;

    // 0x181345431: add rdx, rcx
    rdx = v6098;

    // 0x181345455: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3242;

    // 0x18134545d: mov r10, qword ptr [rbp - 0x50]
    r10 = v4316;

    // 0x181345461: lea rcx, [r10 + rax]
    rcx = v6167;

    // 0x181345476: add rcx, rdx
    rcx = v6169;

    // 0x181345479: add rdx, rax
    rdx = v6163;

    // 0x181345489: mov r8, qword ptr [rbp - 0x60]
    r8 = v3887;

    // 0x181345491: add rdx, rax
    rdx = v6213;

    // 0x18134549e: sub rsi, rdx
    rsi = v6225;

    // 0x1813454a1: add rax, rcx
    rax = v6185;

    // 0x1813454b1: mov r9, qword ptr [rbp - 0x38]
    r9 = v4090;

    // 0x1813454b9: add rcx, rsi
    rcx = v6245;

    // 0x1813454ce: add rax, qword ptr [rbp - 0x108]
    rax = t121;

    // 0x1813454e6: add rcx, rax
    rcx = v6290;

    // 0x181345509: add rax, rcx
    rax = v6327;

    // 0x181345510: sub rcx, rax
    rcx = v6323;

    // 0x18134551d: add rdx, rcx
    rdx = v6349;

    // 0x181345524: sub rcx, rdx
    rcx = v6341;

    // 0x181345531: add rsi, rcx
    rsi = v6371;

    // 0x181345538: sub rcx, rsi
    rcx = v6363;

    // 0x181345545: add rdi, rcx
    rdi = v6393;

    // 0x18134554d: sub rcx, rdi
    rcx = v6385;

    // 0x18134555a: add r8, rcx
    r8 = v6415;

    // 0x181345561: sub rcx, r8
    rcx = v6407;

    // 0x18134556e: add r9, rcx
    r9 = v6437;

    // 0x181345575: add rax, qword ptr [rbp - 0x128]
    rax = v3335;

    // 0x18134557c: add rax, rdx
    rax = v6451;

    // 0x18134557f: add rax, rsi
    rax = v6459;

    // 0x181345582: add rax, rdi
    rax = v6467;

    // 0x181345585: add rax, r8
    rax = v6475;

    // 0x181345588: add rax, r9
    rax = v6483;

    // 0x1813455a3: pop rbp
    rbp = v2057;

    // 0x18133d656: mov rbp, rsp
    rbp = v6530;

    // 0x18133d659: sub rsp, 0x360
    rsp = 0x7fff001fead0;

    // 0x18133d660: mov rax, qword ptr [r12 + 0x20]
    rax = v5326;

    // 0x18133d66c: mov rax, qword ptr [r12]
    rax = v5097;

    // 0x18133d677: mov rax, qword ptr [r12 + 0x18]
    rax = v5313;

    // 0x18133d683: mov rax, qword ptr [r12 + 0x38]
    rax = v5508;

    // 0x18133d68f: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18133d697: mov r10, qword ptr [r12 + 0x198]
    r10 = v6259;

    // 0x18133d6b1: mov rdi, rdx
    rdi = v6625;

    // 0x18133d6d3: mov rcx, r9
    rcx = v6662;

    // 0x18133d6e6: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18133d6f9: add rax, rdx
    rax = v6707;

    // 0x18133d6fc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5541;

    // 0x18133d708: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5684;

    // 0x18133d717: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v5810;

    // 0x18133d726: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18133d735: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18133d741: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v5854;

    // 0x18133d750: mov rcx, qword ptr [r12 + 0x148]
    rcx = v5978;

    // 0x18133d75f: mov rcx, qword ptr [r12 + 0x140]
    rcx = v5965;

    // 0x18133d76e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6038;

    // 0x18133d77d: mov rcx, qword ptr [r12 + 0x188]
    rcx = v6121;

    // 0x18133d78c: mov rcx, qword ptr [r12 + 0x180]
    rcx = v6108;

    // 0x18133d7b3: mov rsi, rbx
    rsi = v6868;

    // 0x18133d7b6: xor rsi, rdx
    rsi = v6870;

    // 0x18133d7bd: mov rcx, rsi
    rcx = v6881;

    // 0x18133d7c4: mov rax, rsi
    rax = v6881;

    // 0x18133d7df: mov rsi, rbx
    rsi = v6868;

    // 0x18133d7e2: xor rsi, rdx
    rsi = v6921;

    // 0x18133d7e9: mov rcx, rsi
    rcx = v6932;

    // 0x18133d7f0: mov rdi, rsi
    rdi = v6932;

    // 0x18133d804: mov r8, rdi
    r8 = v6968;

    // 0x18133d811: mov rsi, rbx
    rsi = v6868;

    // 0x18133d814: xor rsi, rdx
    rsi = v6981;

    // 0x18133d81b: mov rcx, rsi
    rcx = v6992;

    // 0x18133d822: mov rdi, rsi
    rdi = v6992;

    // 0x18133d829: shr rdi, cl
    rdi = v7007;

    // 0x18133d843: mov r14, r8
    r14 = v6979;

    // 0x18133d87f: mov r15, r11
    r15 = v6604;

    // 0x18133d88b: or r8, rcx
    r8 = v7023;

    // 0x18133d89c: mov r10, rbx
    r10 = v6868;

    // 0x18133d89f: xor r10, r8
    r10 = v7147;

    // 0x18133d8a6: mov rcx, r10
    rcx = v7158;

    // 0x18133d8ad: mov r11, r10
    r11 = v7158;

    // 0x18133d8e2: imul rsi, rcx
    rsi = v7123;

    // 0x18133d8f4: add rax, rdx
    rax = v7265;

    // 0x18133d90a: mov r9, rbx
    r9 = v6868;

    // 0x18133d91f: mov rax, rbx
    rax = v6868;

    // 0x18133d929: mov rsi, rax
    rsi = v7315;

    // 0x18133d946: mov rcx, rsi
    rcx = v7365;

    // 0x18133d950: mov rcx, rbx
    rcx = v6868;

    // 0x18133d961: mov r8, rcx
    r8 = v7385;

    // 0x18133d997: mov rdx, r8
    rdx = v7485;

    // 0x18133d9ae: mov rdx, r9
    rdx = v7291;

    // 0x18133d9b1: mov r11, r9
    r11 = v7291;

    // 0x18133d9bc: mov r9, qword ptr [rbp - 0x40]
    r9 = v6606;

    // 0x18133d9f0: btr r14, 0x3f
    r14 = v7505;

    // 0x18133d9ff: mov rax, r10
    rax = v7287;

    // 0x18133da08: mov r8, rax
    r8 = v7639;

    // 0x18133da13: mov rax, r10
    rax = v7287;

    // 0x18133da1a: mov r9, rax
    r9 = v7678;

    // 0x18133da24: mov r14, r10
    r14 = v7287;

    // 0x18133daa1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7315;

    // 0x18133dada: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7385;

    // 0x18133db4b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7291;

    // 0x18133db5a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v7287;

    // 0x18133db9e: mov rax, qword ptr [rbp - 0x60]
    rax = v7315;

    // 0x18133dbef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7385;

    // 0x18133dc47: mov rax, qword ptr [rbp - 0x80]
    rax = v7911;

    // 0x18133dc4f: or r10, rax
    r10 = v8620;

    // 0x18133dc52: mov rax, qword ptr [rbp - 0xd0]
    rax = v7994;

    // 0x18133dc6a: or r10, rax
    r10 = v8636;

    // 0x18133dc75: btr r10, 0x3f
    r10 = v8652;

    // 0x18133dc7a: or r10, rax
    r10 = v8661;

    // 0x18133dc87: mov rsi, r10
    rsi = v8671;

    // 0x18133dc8a: xor rsi, rdx
    rsi = v8678;

    // 0x18133dc91: mov rcx, rsi
    rcx = v8689;

    // 0x18133dc98: mov rax, rsi
    rax = v8689;

    // 0x18133dcac: mov r8, r10
    r8 = v8671;

    // 0x18133dcaf: xor r8, rdi
    r8 = v8718;

    // 0x18133dcb6: mov rcx, r8
    rcx = v8729;

    // 0x18133dcbd: mov r9, r8
    r9 = v8729;

    // 0x18133dcef: mov rdi, r10
    rdi = v8671;

    // 0x18133dcf2: xor rdi, rsi
    rdi = v8796;

    // 0x18133dcf9: mov rcx, rdi
    rcx = v8807;

    // 0x18133dd00: mov r8, rdi
    r8 = v8807;

    // 0x18133dd2e: xor r10, rdi
    r10 = v8870;

    // 0x18133dd35: mov rcx, r10
    rcx = v8879;

    // 0x18133dd3c: mov rdx, r10
    rdx = v8879;

    // 0x18133dd78: mov r13, qword ptr [rbp - 0x1e8]
    r13 = v7219;

    // 0x18133dd8e: mov rcx, rsi
    rcx = v8995;

    // 0x18133dd91: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7612;

    // 0x18133dda1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6625;

    // 0x18133ddca: mov rax, rcx
    rax = v9037;

    // 0x18133ddd8: mov rdx, rcx
    rdx = v9037;

    // 0x18133dde5: mov rdx, rcx
    rdx = v9037;

    // 0x18133de07: mov rcx, rsi
    rcx = v8995;

    // 0x18133de0d: add r9, rax
    r9 = v9153;

    // 0x18133de10: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6604;

    // 0x18133de21: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6606;

    // 0x18133de38: mov r12, rcx
    r12 = v9200;

    // 0x18133de48: mov rax, rdx
    rax = v9181;

    // 0x18133de5b: mov r15, rdx
    r15 = v9231;

    // 0x18133de68: mov rsi, rdi
    rsi = v9031;

    // 0x18133de6b: xor rsi, rdx
    rsi = v9241;

    // 0x18133de72: mov rcx, rsi
    rcx = v9252;

    // 0x18133de79: mov rbx, rsi
    rbx = v9252;

    // 0x18133de8d: mov r11, rdi
    r11 = v9031;

    // 0x18133de90: xor r11, r8
    r11 = v9281;

    // 0x18133de97: mov rcx, r11
    rcx = v9292;

    // 0x18133de9e: mov r14, r11
    r14 = v9292;

    // 0x18133ded0: mov rsi, rdi
    rsi = v9031;

    // 0x18133ded3: xor rsi, rdx
    rsi = v9360;

    // 0x18133deda: mov rcx, rsi
    rcx = v9371;

    // 0x18133dee1: mov r8, rsi
    r8 = v9371;

    // 0x18133df0c: mov r8, rdi
    r8 = v9031;

    // 0x18133df16: xor r8, rdx
    r8 = v9427;

    // 0x18133df1d: mov rcx, r8
    rcx = v9449;

    // 0x18133df24: mov r14, r8
    r14 = v9449;

    // 0x18133df59: mov r15, r10
    r15 = v9025;

    // 0x18133df6e: xor rdi, r14
    rdi = v9557;

    // 0x18133df75: mov rcx, rdi
    rcx = v9566;

    // 0x18133df7c: mov r8, rdi
    r8 = v9566;

    // 0x18133dfa7: mov r8, rcx
    r8 = v9627;

    // 0x18133dfbb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7291;

    // 0x18133dfbf: xor rsi, rdx
    rsi = v9647;

    // 0x18133dfc6: mov rcx, rsi
    rcx = v9658;

    // 0x18133dfcd: mov rbx, rsi
    rbx = v9658;

    // 0x18133dfed: mov rcx, rbx
    rcx = v9698;

    // 0x18133dff0: sub rcx, r11
    rcx = v9720;

    // 0x18133e000: imul rdx, r13
    rdx = v9732;

    // 0x18133e004: mov rdi, rdx
    rdi = v9740;

    // 0x18133e011: mov r10, qword ptr [rbp - 0x28]
    r10 = v6775;

    // 0x18133e015: mov r8, r10
    r8 = v9748;

    // 0x18133e018: xor r8, rsi
    r8 = t122;

    // 0x18133e01b: imul r8, rsi
    r8 = t123;

    // 0x18133e01f: mov rcx, r8
    rcx = v9759;

    // 0x18133e022: shr rcx, 0x3c
    rcx = t124;

    // 0x18133e026: mov rdx, r8
    rdx = v9759;

    // 0x18133e029: shr rdx, 0x20
    rdx = t125;

    // 0x18133e02d: shr rdx, cl
    rdx = t126;

    // 0x18133e030: add rdi, r11
    rdi = v9744;

    // 0x18133e033: xor rdx, r8
    rdx = t127;

    // 0x18133e036: imul rdx, rsi
    rdx = t128;

    // 0x18133e044: mov r11, r10
    r11 = v9748;

    // 0x18133e047: xor r11, r8
    r11 = t129;

    // 0x18133e04a: imul r11, r8
    r11 = t130;

    // 0x18133e04e: mov rcx, r11
    rcx = v9818;

    // 0x18133e051: shr rcx, 0x3c
    rcx = t131;

    // 0x18133e055: mov rsi, r11
    rsi = v9818;

    // 0x18133e058: shr rsi, 0x20
    rsi = t132;

    // 0x18133e05c: shr rsi, cl
    rsi = t133;

    // 0x18133e05f: xor rsi, r11
    rsi = t134;

    // 0x18133e062: imul rsi, r8
    rsi = t135;

    // 0x18133e066: xor rdx, rsi
    rdx = t136;

    // 0x18133e073: xor r8, rdx
    r8 = t137;

    // 0x18133e080: mov r11, r10
    r11 = v9748;

    // 0x18133e083: xor r11, rdx
    r11 = t138;

    // 0x18133e086: imul r11, rdx
    r11 = t139;

    // 0x18133e08a: mov rcx, r11
    rcx = v9885;

    // 0x18133e08d: shr rcx, 0x3c
    rcx = t140;

    // 0x18133e091: mov rbx, r11
    rbx = v9885;

    // 0x18133e094: shr rbx, 0x20
    rbx = t141;

    // 0x18133e098: shr rbx, cl
    rbx = t142;

    // 0x18133e09b: xor rbx, r11
    rbx = t143;

    // 0x18133e09e: imul rbx, rdx
    rbx = t144;

    // 0x18133e0a2: xor rbx, rsi
    rbx = t145;

    // 0x18133e0af: xor rcx, rbx
    rcx = t146;

    // 0x18133e0cb: mov r14, rdi
    r14 = v9788;

    // 0x18133e0d2: or rcx, r8
    rcx = t147;

    // 0x18133e0d5: sete dl
    rdx = t148;

    // 0x18133e0e2: mov r11, r10
    r11 = v9748;

    // 0x18133e0e5: xor r11, r8
    r11 = t149;

    // 0x18133e0e8: imul r11, r8
    r11 = t150;

    // 0x18133e0ec: mov rcx, r11
    rcx = v9997;

    // 0x18133e0ef: shr rcx, 0x3c
    rcx = t151;

    // 0x18133e0f3: mov rbx, r11
    rbx = v9997;

    // 0x18133e0f6: shr rbx, 0x20
    rbx = t152;

    // 0x18133e0fa: shr rbx, cl
    rbx = t153;

    // 0x18133e0fd: xor rbx, r11
    rbx = t154;

    // 0x18133e100: imul rbx, r8
    rbx = t155;

    // 0x18133e107: xor rbx, rsi
    rbx = t156;

    // 0x18133e119: sete dil
    rdi = t157;

    // 0x18133e127: xor r10, r8
    r10 = t158;

    // 0x18133e12a: imul r10, r8
    r10 = t159;

    // 0x18133e12e: mov rcx, r10
    rcx = v10079;

    // 0x18133e131: shr rcx, 0x3c
    rcx = t160;

    // 0x18133e135: mov r11, r10
    r11 = v10079;

    // 0x18133e138: shr r11, 0x20
    r11 = t161;

    // 0x18133e13c: shr r11, cl
    r11 = t162;

    // 0x18133e13f: xor r11, r10
    r11 = t163;

    // 0x18133e142: imul r11, r8
    r11 = t164;

    // 0x18133e146: xor r11, rsi
    r11 = t165;

    // 0x18133e150: mov rcx, r11
    rcx = v10119;

    // 0x18133e153: sub rcx, r14
    rcx = t166;

    // 0x18133e156: mov r12, r14
    r12 = v9971;

    // 0x18133e15d: sub rcx, r13
    rcx = v10139;

    // 0x18133e171: add r10, rcx
    r10 = t167;

    // 0x18133e185: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6723;

    // 0x18133e18c: mov rcx, rsi
    rcx = v10224;

    // 0x18133e18f: neg rcx
    rcx = t168;

    // 0x18133e19c: and rcx, rdi
    rcx = t169;

    // 0x18133e19f: mov rdx, qword ptr [rbp - 0x238]
    rdx = v9037;

    // 0x18133e1a6: sub rdx, rsi
    rdx = t170;

    // 0x18133e1a9: shr rsi, 0x2a
    rsi = t171;

    // 0x18133e1b1: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9099;

    // 0x18133e1b8: adc ecx, -1
    rcx = t172;

    // 0x18133e1bb: sub ecx, esi
    rcx = t173;

    // 0x18133e1bd: and rdx, rdi
    rdx = t174;

    // 0x18133e1c7: adc ecx, 0
    rcx = t175;

    // 0x18133e1ca: shl rcx, 0x2a
    rcx = t176;

    // 0x18133e1ce: or rcx, rdx
    rcx = t177;

    // 0x18133e1db: mov r8, rcx
    r8 = v10321;

    // 0x18133e1de: mov r14, rcx
    r14 = v10321;

    // 0x18133e1e1: xor r8, rsi
    r8 = t178;

    // 0x18133e1e4: imul r8, rsi
    r8 = t179;

    // 0x18133e1e8: mov rcx, r8
    rcx = v10341;

    // 0x18133e1eb: shr rcx, 0x3c
    rcx = t180;

    // 0x18133e1ef: mov rdx, r8
    rdx = v10341;

    // 0x18133e1f2: shr rdx, 0x20
    rdx = t181;

    // 0x18133e1f6: shr rdx, cl
    rdx = t182;

    // 0x18133e1f9: xor rdx, r8
    rdx = t183;

    // 0x18133e206: mov r11, r14
    r11 = v10332;

    // 0x18133e209: xor r11, r8
    r11 = t184;

    // 0x18133e20c: imul r11, r8
    r11 = t185;

    // 0x18133e210: mov rcx, r11
    rcx = v10388;

    // 0x18133e213: shr rcx, 0x3c
    rcx = t186;

    // 0x18133e217: mov rbx, r11
    rbx = v10388;

    // 0x18133e21a: shr rbx, 0x20
    rbx = t187;

    // 0x18133e21e: shr rbx, cl
    rbx = t188;

    // 0x18133e221: imul rdx, rsi
    rdx = t189;

    // 0x18133e225: xor rbx, r11
    rbx = t190;

    // 0x18133e228: imul rbx, r8
    rbx = t191;

    // 0x18133e22c: xor rbx, rdx
    rbx = t192;

    // 0x18133e23e: sete sil
    rsi = t193;

    // 0x18133e242: mov rdi, rsi
    rdi = v10456;

    // 0x18133e253: mov r8, r14
    r8 = v10332;

    // 0x18133e256: xor r8, rsi
    r8 = t194;

    // 0x18133e259: imul r8, rsi
    r8 = t195;

    // 0x18133e25d: mov rcx, r8
    rcx = v10482;

    // 0x18133e260: shr rcx, 0x3c
    rcx = t196;

    // 0x18133e264: mov r11, r8
    r11 = v10482;

    // 0x18133e267: shr r11, 0x20
    r11 = t197;

    // 0x18133e26b: shr r11, cl
    r11 = t198;

    // 0x18133e26e: xor r11, r8
    r11 = t199;

    // 0x18133e271: imul r11, rsi
    r11 = t200;

    // 0x18133e275: xor r11, rdx
    r11 = t201;

    // 0x18133e285: sete bl
    rbx = t202;

    // 0x18133e298: mov r8, r14
    r8 = v10332;

    // 0x18133e2a2: xor r8, rsi
    r8 = t203;

    // 0x18133e2a5: imul r8, rsi
    r8 = t204;

    // 0x18133e2a9: mov rcx, r8
    rcx = v10567;

    // 0x18133e2ac: shr rcx, 0x3c
    rcx = t205;

    // 0x18133e2b0: mov r11, r8
    r11 = v10567;

    // 0x18133e2b3: shr r11, 0x20
    r11 = t206;

    // 0x18133e2b7: shr r11, cl
    r11 = t207;

    // 0x18133e2ba: xor r11, r8
    r11 = t208;

    // 0x18133e2bd: imul r11, rsi
    r11 = t209;

    // 0x18133e2c1: mov esi, edi
    rsi = t210;

    // 0x18133e2c3: and sil, bl
    rsi = t211;

    // 0x18133e2c6: and sil, r15b
    rsi = t212;

    // 0x18133e2c9: xor r11, rdx
    r11 = t213;

    // 0x18133e2e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9062;

    // 0x18133e2e6: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x18133e2ef: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9509;

    // 0x18133e2f7: sete dil
    rdi = t214;

    // 0x18133e2fb: mov ebx, edi
    rbx = t215;

    // 0x18133e30d: mov r8, r14
    r8 = v10332;

    // 0x18133e310: xor r8, rdi
    r8 = t216;

    // 0x18133e313: imul r8, rdi
    r8 = t217;

    // 0x18133e317: mov rcx, r8
    rcx = v10683;

    // 0x18133e31a: shr rcx, 0x3c
    rcx = t218;

    // 0x18133e31e: mov r9, r8
    r9 = v10683;

    // 0x18133e321: shr r9, 0x20
    r9 = t219;

    // 0x18133e325: shr r9, cl
    r9 = t220;

    // 0x18133e328: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9524;

    // 0x18133e32c: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x18133e331: xor r9, r8
    r9 = t221;

    // 0x18133e334: imul r9, rdi
    r9 = t222;

    // 0x18133e338: xor r9, rdx
    r9 = t223;

    // 0x18133e342: mov rax, r9
    rax = v10727;

    // 0x18133e345: sub rax, r12
    rax = t224;

    // 0x18133e348: sub rax, r13
    rax = v10747;

    // 0x18133e34b: sub rax, r10
    rax = v10755;

    // 0x18133e358: add rcx, rax
    rcx = t225;

    // 0x18133e396: mov r12, r11
    r12 = v10654;

    // 0x18133e3aa: setne r9b
    r9 = t226;

    // 0x18133e3dc: sete r14b
    r14 = t227;

    // 0x18133e3e0: and r14b, r9b
    r14 = t228;

    // 0x18133e3e3: or r14b, dil
    r14 = t228;

    // 0x18133e3f4: add r14b, r11b
    r14 = t228;

    // 0x18133e40c: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x18133e411: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18133e4e4: mov rax, r14
    rax = v11096;

    // 0x18133e4eb: mov rdx, r13
    rdx = v11100;

    // 0x18133e512: mov rcx, r14
    rcx = v11096;

    // 0x18133e51f: mov rax, r13
    rax = v11100;

    // 0x18133e567: mov r10, r14
    r10 = v11096;

    // 0x18133e56e: mov r11, r13
    r11 = v11100;

    // 0x18133e688: mov rcx, rbx
    rcx = v12123;

    // 0x18133e694: mov rax, rsi
    rax = v12134;

    // 0x18133e6a3: mov rcx, rdx
    rcx = v12155;

    // 0x18133e6a6: mov r9, rdx
    r9 = v12155;

    // 0x18133e6ad: or r15, rcx
    r15 = v12161;

    // 0x18133e6b0: mov r12, r14
    r12 = v11096;

    // 0x18133e6b3: mov rcx, r14
    rcx = v11096;

    // 0x18133e6c5: mov rcx, r13
    rcx = v11100;

    // 0x18133e6d5: mov rcx, r14
    rcx = v11096;

    // 0x18133e6e3: mov rcx, rbx
    rcx = v12123;

    // 0x18133e6ef: mov rdi, r13
    rdi = v11100;

    // 0x18133e6fd: mov rdi, rsi
    rdi = v12134;

    // 0x18133e740: or r15, r9
    r15 = v12373;

    // 0x18133e74c: mov r11, r14
    r11 = v11096;

    // 0x18133e75a: mov r11, rbx
    r11 = v12123;

    // 0x18133e761: mov r14, r13
    r14 = v11100;

    // 0x18133e76f: mov r14, rsi
    r14 = v12134;

    // 0x18133e7c1: or r15, rax
    r15 = v12576;

    // 0x18133e7d5: mov rax, rdi
    rax = v12625;

    // 0x18133e7e9: or r15, rax
    r15 = v12629;

    // 0x18133e83b: or r15, r9
    r15 = v12761;

    // 0x18133e89a: or r15, rax
    r15 = v12927;

    // 0x18133e8ac: mov rax, rcx
    rax = v12976;

    // 0x18133e8af: mov rdi, rcx
    rdi = v12976;

    // 0x18133e8c3: or r15, rax
    r15 = v12982;

    // 0x18133e944: or r15, r9
    r15 = v13178;

    // 0x18133e9be: or r15, rax
    r15 = v13376;

    // 0x18133e9d2: mov rax, rdi
    rax = v13425;

    // 0x18133e9e6: or r15, rax
    r15 = v13429;

    // 0x18133e9ee: mov rcx, r13
    rcx = v11100;

    // 0x18133e9f5: mov rax, r12
    rax = v12175;

    // 0x18133ea3b: or r15, r8
    r15 = v13561;

    // 0x18133ea42: mov r8, r13
    r8 = v11100;

    // 0x18133ea49: mov r11, r12
    r11 = v12175;

    // 0x18133ea99: mov rdi, r15
    rdi = v13577;

    // 0x18133ea9f: or rdi, rax
    rdi = v13727;

    // 0x18133eaac: mov rdx, rdi
    rdx = v13745;

    // 0x18133eaaf: mov r8, rdi
    r8 = v13745;

    // 0x18133eab9: xor rdx, rax
    rdx = v13752;

    // 0x18133eac0: mov rcx, rdx
    rcx = v13776;

    // 0x18133eac7: mov rdi, rdx
    rdi = v13776;

    // 0x18133eace: shr rdi, cl
    rdi = v13791;

    // 0x18133eae2: mov rdx, r8
    rdx = v13756;

    // 0x18133eae5: xor rdx, rax
    rdx = v13816;

    // 0x18133eaec: mov rcx, rdx
    rcx = v13827;

    // 0x18133eaf3: mov r8, rdx
    r8 = v13827;

    // 0x18133eb15: mov rax, qword ptr [rbp - 0x40]
    rax = v6606;

    // 0x18133eb24: mov r15, rbx
    r15 = v12123;

    // 0x18133eb27: mov r8, rbx
    r8 = v12123;

    // 0x18133eb2e: mov rax, rsi
    rax = v12134;

    // 0x18133eb3c: mov rdx, rbx
    rdx = v12123;

    // 0x18133eb43: mov rcx, rsi
    rcx = v12134;

    // 0x18133eb7e: mov r8, rbx
    r8 = v12123;

    // 0x18133ebcc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10881;

    // 0x18133ebea: mov r10, rcx
    r10 = v14260;

    // 0x18133ecae: mov rax, r12
    rax = v12175;

    // 0x18133ecb5: mov rdx, r13
    rdx = v11100;

    // 0x18133ecd6: mov rcx, r12
    rcx = v12175;

    // 0x18133ece4: mov rax, r13
    rax = v11100;

    // 0x18133ed2d: mov r11, r13
    r11 = v11100;

    // 0x18133ed72: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12134;

    // 0x18133ed81: mov r8, rcx
    r8 = v14938;

    // 0x18133edaf: mov r12, rsi
    r12 = v14928;

    // 0x18133ee50: mov rdx, r10
    rdx = v15256;

    // 0x18133ee53: xor rdx, rax
    rdx = v15263;

    // 0x18133ee5a: mov rcx, rdx
    rcx = v15274;

    // 0x18133ee61: mov rsi, rdx
    rsi = v15274;

    // 0x18133ee78: mov rdi, r10
    rdi = v15256;

    // 0x18133ee7b: xor rdi, rdx
    rdi = v15310;

    // 0x18133ee82: mov rcx, rdi
    rcx = v15321;

    // 0x18133ee89: mov r8, rdi
    r8 = v15321;

    // 0x18133eeb5: mov rax, qword ptr [rbp - 0xa0]
    rax = v12175;

    // 0x18133eebc: mov rdx, rax
    rdx = v15400;

    // 0x18133eec3: mov r8, r13
    r8 = v11100;

    // 0x18133eed4: mov rcx, rax
    rcx = v15400;

    // 0x18133eed7: mov rsi, rax
    rsi = v15400;

    // 0x18133eede: mov rax, r13
    rax = v11100;

    // 0x18133ef18: mov rdx, rsi
    rdx = v15445;

    // 0x18133ef56: mov rax, r15
    rax = v13920;

    // 0x18133ef62: mov r14, r12
    r14 = v15017;

    // 0x18133ef65: mov rdi, r12
    rdi = v15017;

    // 0x18133ef88: mov rcx, r15
    rcx = v13920;

    // 0x18133ef96: mov rdx, r12
    rdx = v15017;

    // 0x18133efdb: mov r8, r15
    r8 = v13920;

    // 0x18133efe2: mov r13, r12
    r13 = v15017;

    // 0x18133f02a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v12179;

    // 0x18133f033: mov r8, qword ptr [rbp - 0x158]
    r8 = v12206;

    // 0x18133f053: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v12234;

    // 0x18133f07f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12272;

    // 0x18133f0d2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12415;

    // 0x18133f0eb: mov r12, qword ptr [rbp - 0x88]
    r12 = v10881;

    // 0x18133f1b7: mov rcx, rdi
    rcx = v16668;

    // 0x18133f1be: or rsi, rcx
    rsi = v16672;

    // 0x18133f219: or rsi, rdi
    rsi = v16801;

    // 0x18133f269: or rsi, rax
    rsi = v16936;

    // 0x18133f27d: mov rax, rcx
    rax = v16976;

    // 0x18133f280: mov rdi, rcx
    rdi = v16976;

    // 0x18133f29b: or rsi, rax
    rsi = v16993;

    // 0x18133f2e5: or rsi, rdi
    rsi = v17129;

    // 0x18133f33e: or rsi, rax
    rsi = v17295;

    // 0x18133f355: mov rax, rcx
    rax = v17337;

    // 0x18133f358: mov r8, rcx
    r8 = v17337;

    // 0x18133f373: or rsi, rax
    rsi = v17354;

    // 0x18133f37c: mov rdx, r14
    rdx = v15701;

    // 0x18133f38a: mov rcx, r15
    rcx = v13920;

    // 0x18133f3cb: or rsi, r8
    rsi = v17499;

    // 0x18133f3d3: mov r8, r14
    r8 = v15701;

    // 0x18133f3da: mov r12, r15
    r12 = v13920;

    // 0x18133f421: or rsi, rax
    rsi = v17650;

    // 0x18133f424: mov rax, r15
    rax = v13920;

    // 0x18133f42b: mov rdi, r14
    rdi = v15701;

    // 0x18133f438: mov rax, rdx
    rax = v17690;

    // 0x18133f44c: or rsi, rax
    rsi = v17694;

    // 0x18133f44f: mov rax, r15
    rax = v13920;

    // 0x18133f456: mov r11, qword ptr [rbp - 0xa0]
    r11 = v12175;

    // 0x18133f46c: mov r8, qword ptr [rbp - 0x100]
    r8 = v11100;

    // 0x18133f473: mov r9, r8
    r9 = v17759;

    // 0x18133f4b6: or rsi, rdi
    rsi = v17855;

    // 0x18133f514: or rsi, rax
    rsi = v18021;

    // 0x18133f521: mov rdx, rsi
    rdx = v18028;

    // 0x18133f524: xor rdx, rax
    rdx = v18035;

    // 0x18133f52b: mov rcx, rdx
    rcx = v18046;

    // 0x18133f532: mov r9, rdx
    r9 = v18046;

    // 0x18133f54d: mov rdx, rsi
    rdx = v18028;

    // 0x18133f550: xor rdx, rax
    rdx = v18086;

    // 0x18133f557: mov rcx, rdx
    rcx = v18097;

    // 0x18133f55e: mov rdi, rdx
    rdi = v18097;

    // 0x18133f586: mov rax, qword ptr [rbp - 0x28]
    rax = v10209;

    // 0x18133f58a: add rax, qword ptr [rbp - 0x118]
    rax = v9973;

    // 0x18133f595: mov r14, qword ptr [rbp - 0x80]
    r14 = v9971;

    // 0x18133f599: add rax, r14
    rax = v18190;

    // 0x18133f59c: add rax, qword ptr [rbp - 0x20]
    rax = v18192;

    // 0x18133f5a0: mov r8, qword ptr [rbp - 0x230]
    r8 = v13878;

    // 0x18133f5c1: mov rbx, r10
    rbx = v15256;

    // 0x18133f5c4: xor rbx, rax
    rbx = v18228;

    // 0x18133f5cb: mov rcx, rbx
    rcx = v18239;

    // 0x18133f5d2: mov rdi, rbx
    rdi = v18239;

    // 0x18133f5e6: mov rax, qword ptr [rbp - 0xf0]
    rax = v15350;

    // 0x18133f5fa: mov r8, r10
    r8 = v15256;

    // 0x18133f5fd: xor r8, rdx
    r8 = v18296;

    // 0x18133f604: mov rcx, r8
    rcx = v18307;

    // 0x18133f60b: mov rbx, r8
    rbx = v18307;

    // 0x18133f612: shr rbx, cl
    rbx = v18322;

    // 0x18133f62c: mov rdx, rax
    rdx = v18287;

    // 0x18133f63c: or rax, rcx
    rax = v18338;

    // 0x18133f64c: xor r10, rax
    r10 = v18383;

    // 0x18133f653: mov rcx, r10
    rcx = v18392;

    // 0x18133f65a: mov rdi, r10
    rdi = v18392;

    // 0x18133f689: mov rax, rsi
    rax = v18028;

    // 0x18133f68c: xor rax, r8
    rax = v18451;

    // 0x18133f693: mov rcx, rax
    rcx = v18462;

    // 0x18133f69a: mov rdi, rax
    rdi = v18462;

    // 0x18133f6db: mov rdi, rsi
    rdi = v18028;

    // 0x18133f6de: xor rdi, rax
    rdi = v18553;

    // 0x18133f6e5: mov rcx, rdi
    rcx = v18564;

    // 0x18133f6ec: mov r8, rdi
    r8 = v18564;

    // 0x18133f722: xor rsi, rax
    rsi = v18641;

    // 0x18133f729: mov rcx, rsi
    rcx = v18650;

    // 0x18133f730: mov rdi, rsi
    rdi = v18650;

    // 0x18133f769: mov r15, qword ptr [rbp - 0x278]
    r15 = v13745;

    // 0x18133f770: mov rsi, r15
    rsi = v18727;

    // 0x18133f773: xor rsi, rax
    rsi = v18725;

    // 0x18133f77a: mov rcx, rsi
    rcx = v18738;

    // 0x18133f781: mov rdi, rsi
    rdi = v18738;

    // 0x18133f792: mov r8, qword ptr [rbp - 0xf8]
    r8 = v13863;

    // 0x18133f7be: mov rsi, r15
    rsi = v18727;

    // 0x18133f7c1: xor rsi, rax
    rsi = v18813;

    // 0x18133f7c8: mov rcx, rsi
    rcx = v18824;

    // 0x18133f7cf: mov rdi, rsi
    rdi = v18824;

    // 0x18133f801: mov rdi, r15
    rdi = v18727;

    // 0x18133f804: xor rdi, rax
    rdi = v18890;

    // 0x18133f80b: mov rcx, rdi
    rcx = v18901;

    // 0x18133f812: mov rsi, rdi
    rsi = v18901;

    // 0x18133f840: mov rax, r14
    rax = v18190;

    // 0x18133f84a: add rax, qword ptr [rbp - 0x28]
    rax = v18978;

    // 0x18133f84e: add rax, qword ptr [rbp - 0x20]
    rax = v18986;

    // 0x18133f852: mov rsi, rax
    rsi = v18994;

    // 0x18133f876: add rsi, r11
    rsi = v19002;

    // 0x18133f885: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6578;

    // 0x18133f895: mov r11, qword ptr [rbp - 0x178]
    r11 = v6552;

    // 0x18133f89c: sbb r13, r11
    r13 = v19107;

    // 0x18133f8c8: mov rsi, rcx
    rsi = v19159;

    // 0x18133f8cb: mov r8, rcx
    r8 = v19159;

    // 0x18133f8ce: xor rsi, rax
    rsi = v19161;

    // 0x18133f8d5: mov rcx, rsi
    rcx = v19174;

    // 0x18133f8dc: mov rdx, rsi
    rdx = v19174;

    // 0x18133f8f7: mov rdi, r8
    rdi = v19165;

    // 0x18133f8fa: xor rdi, rsi
    rdi = v19214;

    // 0x18133f901: mov rcx, rdi
    rcx = v19225;

    // 0x18133f908: mov rax, rdi
    rax = v19225;

    // 0x18133f926: mov rdi, r8
    rdi = v19165;

    // 0x18133f930: xor rdi, rsi
    rdi = v19272;

    // 0x18133f937: mov rcx, rdi
    rcx = v19294;

    // 0x18133f93e: mov r9, rdi
    r9 = v19294;

    // 0x18133f96c: or rdx, rcx
    rdx = v19325;

    // 0x18133f979: mov rdi, r8
    rdi = v19165;

    // 0x18133f97c: xor rdi, rsi
    rdi = v19366;

    // 0x18133f983: mov rcx, rdi
    rcx = v19377;

    // 0x18133f98a: mov r9, rdi
    r9 = v19377;

    // 0x18133f9ab: or rax, rdx
    rax = v19359;

    // 0x18133f9db: mov rdi, rcx
    rdi = v19482;

    // 0x18133f9de: mov r8, rcx
    r8 = v19482;

    // 0x18133f9e1: xor rdi, rsi
    rdi = v19484;

    // 0x18133f9e8: mov rcx, rdi
    rcx = v19497;

    // 0x18133f9ef: mov rdx, rdi
    rdx = v19497;

    // 0x18133fa0a: mov rdi, r8
    rdi = v19488;

    // 0x18133fa0d: xor rdi, rsi
    rdi = v19537;

    // 0x18133fa14: mov rcx, rdi
    rcx = v19548;

    // 0x18133fa1b: mov r9, rdi
    r9 = v19548;

    // 0x18133fa46: mov r14, r8
    r14 = v19488;

    // 0x18133fa50: xor r14, r9
    r14 = v19604;

    // 0x18133fa57: mov rcx, r14
    rcx = v19626;

    // 0x18133fa5e: mov rdi, r14
    rdi = v19626;

    // 0x18133fa7c: mov r14, r8
    r14 = v19488;

    // 0x18133fa7f: xor r14, r9
    r14 = v19673;

    // 0x18133fa86: mov rcx, r14
    rcx = v19684;

    // 0x18133fa8d: mov r15, r14
    r15 = v19684;

    // 0x18133faa4: or rcx, rsi
    rcx = v19597;

    // 0x18133fac2: or rdx, rcx
    rdx = v19722;

    // 0x18133fafc: mov r9, rax
    r9 = v19837;

    // 0x18133faff: xor r9, rdi
    r9 = v19839;

    // 0x18133fb06: mov rcx, r9
    rcx = v19850;

    // 0x18133fb0d: mov rsi, r9
    rsi = v19850;

    // 0x18133fb21: mov r15, rax
    r15 = v19837;

    // 0x18133fb24: xor r15, r14
    r15 = v19879;

    // 0x18133fb2b: mov rcx, r15
    rcx = v19890;

    // 0x18133fb32: mov rdx, r15
    rdx = v19890;

    // 0x18133fb64: mov r9, rax
    r9 = v19837;

    // 0x18133fb67: xor r9, rsi
    r9 = v19957;

    // 0x18133fb6e: mov rcx, r9
    rcx = v19968;

    // 0x18133fb75: mov r14, r9
    r14 = v19968;

    // 0x18133fb96: or rsi, rdi
    rsi = v19950;

    // 0x18133fba3: xor rax, rdi
    rax = v20031;

    // 0x18133fbaa: mov rcx, rax
    rcx = v20040;

    // 0x18133fbb1: mov r9, rax
    r9 = v20040;

    // 0x18133fbd4: or rax, rsi
    rax = v20024;

    // 0x18133fbf2: mov r14, qword ptr [rbp - 0xa8]
    r14 = v11138;

    // 0x18133fbf9: mov rsi, r14
    rsi = v20138;

    // 0x18133fbfc: xor rsi, rdx
    rsi = v20136;

    // 0x18133fc03: mov rcx, rsi
    rcx = v20149;

    // 0x18133fc0a: mov rax, rsi
    rax = v20149;

    // 0x18133fc21: mov r9, r14
    r9 = v20138;

    // 0x18133fc24: xor r9, rdi
    r9 = v20185;

    // 0x18133fc2b: mov rcx, r9
    rcx = v20196;

    // 0x18133fc32: mov rsi, r9
    rsi = v20196;

    // 0x18133fc54: mov rdi, r14
    rdi = v20138;

    // 0x18133fc57: xor rdi, rdx
    rdi = v20247;

    // 0x18133fc5e: mov rcx, rdi
    rcx = v20258;

    // 0x18133fc65: mov r9, rdi
    r9 = v20258;

    // 0x18133fc93: or rdx, rcx
    rdx = v20289;

    // 0x18133fca0: mov rdi, r14
    rdi = v20138;

    // 0x18133fca3: xor rdi, rsi
    rdi = v20330;

    // 0x18133fcaa: mov rcx, rdi
    rcx = v20341;

    // 0x18133fcb1: mov r9, rdi
    r9 = v20341;

    // 0x18133fcd4: or rax, rdx
    rax = v20323;

    // 0x18133fce8: mov rdx, r8
    rdx = v20429;

    // 0x18133fd23: mov rdi, rcx
    rdi = v20493;

    // 0x18133fd26: mov r15, qword ptr [rbp - 0xc8]
    r15 = v6578;

    // 0x18133fd2d: sub rdi, r15
    rdi = v20500;

    // 0x18133fd30: mov rsi, r8
    rsi = v20479;

    // 0x18133fd33: sbb rsi, r11
    rsi = v20512;

    // 0x18133fd36: mov rax, qword ptr [rbp - 0x38]
    rax = v10191;

    // 0x18133fd42: add r15, rdi
    r15 = v20528;

    // 0x18133fd48: mov eax, dword ptr [rbp - 0x21c]
    rax = t229;

    // 0x18133fd4e: and al, byte ptr [rbp - 0x10]
    rax = t230;

    // 0x18133fd51: and al, byte ptr [rbp - 0x148]
    rax = t230;

    // 0x18133fd5a: mov r10, qword ptr [rbp - 0x68]
    r10 = v10456;

    // 0x18133fd6b: mov rax, rcx
    rax = v20493;

    // 0x18133fd71: mov r9, rax
    r9 = v20580;

    // 0x18133fd8c: sub rbx, rdi
    rbx = v19099;

    // 0x18133fd8f: sbb r13, rsi
    r13 = v19111;

    // 0x18133fd92: add r9, rbx
    r9 = v20585;

    // 0x18133fd95: adc r14, r13
    r14 = v20605;

    // 0x18133fda4: add r15, r9
    r15 = v20660;

    // 0x18133fdc6: mov rax, rcx
    rax = v20493;

    // 0x18133fdd2: add rax, rbx
    rax = v20694;

    // 0x18133fdd5: adc r8, r13
    r8 = v20707;

    // 0x18133fdd8: sub rax, r9
    rax = v20715;

    // 0x18133fddb: sbb r8, r14
    r8 = v20723;

    // 0x18133fe00: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18628;

    // 0x18133fe15: add rax, r15
    rax = v20664;

    // 0x18133fe29: mov rdi, qword ptr [rbp - 0x228]
    rdi = v9031;

    // 0x18133fe75: mov rsi, r8
    rsi = v20950;

    // 0x18133fe7c: or r13, rsi
    r13 = v20960;

    // 0x18133feba: mov r10, r14
    r10 = v21064;

    // 0x18133fece: or r13, r10
    r13 = v21074;

    // 0x18133fef2: btr r13, 0x3f
    r13 = v21090;

    // 0x18133fef7: or r13, rdx
    r13 = v21153;

    // 0x18133fefa: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7291;

    // 0x18133ff2a: mov rdi, r10
    rdi = v21251;

    // 0x18133ff31: or rax, rdi
    rax = v21261;

    // 0x18133ff34: mov r8, qword ptr [rbp - 0x60]
    r8 = v7315;

    // 0x18133ff48: mov r14, r8
    r14 = v21279;

    // 0x18133ff7a: mov r12, r15
    r12 = v21370;

    // 0x18133ff84: or rax, r12
    rax = v21380;

    // 0x18133ffb5: btr rax, 0x3f
    rax = v21394;

    // 0x18133ffba: or rax, rcx
    rax = v21480;

    // 0x18133ffbd: mov rdx, qword ptr [rbp - 0x290]
    rdx = v14938;

    // 0x18133fff5: sub rax, r13
    rax = v21490;

    // 0x181340011: mov r8, rdx
    r8 = v21578;

    // 0x181340014: xor r8, rdi
    r8 = v21585;

    // 0x18134001b: mov rcx, r8
    rcx = v21596;

    // 0x181340022: mov rsi, r8
    rsi = v21596;

    // 0x18134002c: add rax, r13
    rax = v21163;

    // 0x18134002f: mov r11, rax
    r11 = v21625;

    // 0x181340047: mov rdi, rdx
    rdi = v21578;

    // 0x18134004a: xor rdi, rax
    rdi = v21657;

    // 0x181340051: mov rcx, rdi
    rcx = v21668;

    // 0x181340058: mov r8, rdi
    r8 = v21668;

    // 0x181340083: mov r8, rdx
    r8 = v21578;

    // 0x181340086: xor r8, rdi
    r8 = v21724;

    // 0x18134008d: mov rcx, r8
    rcx = v21735;

    // 0x181340094: mov r9, r8
    r9 = v21735;

    // 0x1813400bf: xor rdx, r8
    rdx = v21791;

    // 0x1813400c6: mov rcx, rdx
    rcx = v21800;

    // 0x1813400cd: mov r9, rdx
    r9 = v21800;

    // 0x1813400d7: or rdi, rax
    rdi = v21717;

    // 0x1813400f1: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v7219;

    // 0x1813400f8: or rcx, qword ptr [rbp - 0x90]
    rcx = v21863;

    // 0x1813400ff: or rcx, qword ptr [rbp - 0xd0]
    rcx = v21865;

    // 0x18134010d: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v6591;

    // 0x181340114: sub r15, r11
    r15 = v21890;

    // 0x181340117: imul r15, rcx
    r15 = v21892;

    // 0x18134011b: or rax, rdi
    rax = v21829;

    // 0x181340122: mov rdx, qword ptr [rbp - 0x280]
    rdx = v16976;

    // 0x181340132: mov rax, qword ptr [rbp - 0xb8]
    rax = v17116;

    // 0x181340147: mov rax, qword ptr [rbp - 0xb0]
    rax = v17282;

    // 0x181340154: mov r12d, 0x3fff
    r12 = 0x3fff;

    // 0x181340168: mov r8, rdx
    r8 = v21980;

    // 0x18134016b: xor r8, rax
    r8 = v21987;

    // 0x181340172: mov rcx, r8
    rcx = v21998;

    // 0x181340179: mov rdi, r8
    rdi = v21998;

    // 0x181340194: mov r8, rdx
    r8 = v21980;

    // 0x181340197: xor r8, rax
    r8 = v22038;

    // 0x18134019e: mov rcx, r8
    rcx = v22049;

    // 0x1813401a5: mov r9, r8
    r9 = v22049;

    // 0x1813401ac: shr r9, cl
    r9 = v22064;

    // 0x1813401d0: mov r9, rdx
    r9 = v21980;

    // 0x1813401d3: xor r9, r8
    r9 = v22105;

    // 0x1813401da: mov rcx, r9
    rcx = v22116;

    // 0x1813401e1: mov r10, r9
    r10 = v22116;

    // 0x18134020c: xor rdx, r9
    rdx = v22172;

    // 0x181340213: mov rcx, rdx
    rcx = v22181;

    // 0x18134021a: mov r10, rdx
    r10 = v22181;

    // 0x181340221: shr r10, cl
    r10 = v22196;

    // 0x181340224: or r8, rax
    r8 = v22098;

    // 0x18134023e: or rax, r8
    rax = v22210;

    // 0x181340244: mov rax, qword ptr [rbp - 0x2a8]
    rax = v13165;

    // 0x181340254: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v13363;

    // 0x18134026c: mov rdx, qword ptr [rbp - 0x298]
    rdx = v14260;

    // 0x181340287: mov r13d, 0xffff
    r13 = 0xffff;

    // 0x18134029a: mov r9, rdx
    r9 = v22347;

    // 0x18134029d: xor r9, r8
    r9 = v22354;

    // 0x1813402a4: mov rcx, r9
    rcx = v22365;

    // 0x1813402ab: mov rdi, r9
    rdi = v22365;

    // 0x1813402bf: mov r14, rdx
    r14 = v22347;

    // 0x1813402c2: xor r14, r10
    r14 = v22394;

    // 0x1813402c9: mov rcx, r14
    rcx = v22405;

    // 0x1813402d0: mov rax, r14
    rax = v22405;

    // 0x181340302: mov r9, rdx
    r9 = v22347;

    // 0x181340305: xor r9, rdi
    r9 = v22472;

    // 0x18134030c: mov rcx, r9
    rcx = v22483;

    // 0x181340313: mov r10, r9
    r10 = v22483;

    // 0x181340334: or rdi, r8
    rdi = v22465;

    // 0x181340341: xor rdx, r8
    rdx = v22546;

    // 0x181340348: mov rcx, rdx
    rcx = v22555;

    // 0x18134034f: mov r9, rdx
    r9 = v22555;

    // 0x181340375: or rax, rdi
    rax = v22539;

    // 0x18134037c: mov rcx, qword ptr [rbp - 0x288]
    rcx = v17337;

    // 0x18134038f: mov rax, qword ptr [rbp - 0x78]
    rax = v17486;

    // 0x18134039b: mov rax, qword ptr [rbp - 0xc0]
    rax = v17637;

    // 0x1813403aa: mov edx, 0xffff
    rdx = 0xffff;

    // 0x1813403b9: mov rdi, rcx
    rdi = v22698;

    // 0x1813403bc: mov r11, rcx
    r11 = v22698;

    // 0x1813403bf: xor rdi, rax
    rdi = v22707;

    // 0x1813403c6: mov rcx, rdi
    rcx = v22720;

    // 0x1813403cd: mov r8, rdi
    r8 = v22720;

    // 0x1813403de: mov rdi, r11
    rdi = v22711;

    // 0x1813403eb: xor rdi, r9
    rdi = v22762;

    // 0x1813403f2: mov rcx, rdi
    rcx = v22771;

    // 0x1813403f9: mov rax, rdi
    rax = v22771;

    // 0x181340424: mov r9, r11
    r9 = v22711;

    // 0x181340427: xor r9, r8
    r9 = v22827;

    // 0x18134042e: mov rcx, r9
    rcx = v22838;

    // 0x181340435: mov r10, r9
    r10 = v22838;

    // 0x181340460: xor r11, r9
    r11 = v22894;

    // 0x181340467: mov rcx, r11
    rcx = v22903;

    // 0x18134046e: mov r10, r11
    r10 = v22903;

    // 0x181340478: or r8, rdi
    r8 = v22820;

    // 0x181340499: or rax, r8
    rax = v22932;

    // 0x1813404c8: mov r9, rdi
    r9 = v23029;

    // 0x1813404cb: xor r9, rax
    r9 = v23031;

    // 0x1813404d2: mov rcx, r9
    rcx = v23042;

    // 0x1813404d9: mov r8, r9
    r8 = v23042;

    // 0x1813404ed: mov r11, rdi
    r11 = v23029;

    // 0x1813404f0: xor r11, r10
    r11 = v23071;

    // 0x1813404f7: mov rcx, r11
    rcx = v23082;

    // 0x1813404fe: mov r14, r11
    r14 = v23082;

    // 0x181340530: mov r10, rdi
    r10 = v23029;

    // 0x181340533: xor r10, rax
    r10 = v23149;

    // 0x18134053a: mov rcx, r10
    rcx = v23160;

    // 0x181340541: mov r11, r10
    r11 = v23160;

    // 0x181340562: or rax, r9
    rax = v23142;

    // 0x18134056f: xor rdi, r9
    rdi = v23223;

    // 0x181340576: mov rcx, rdi
    rcx = v23232;

    // 0x18134057d: mov r10, rdi
    r10 = v23232;

    // 0x1813405a1: or bl, sil
    rbx = 0xff0f;

    // 0x1813405a6: or rcx, rax
    rcx = v23216;

    // 0x1813405ad: mov r14, rsi
    r14 = v23316;

    // 0x1813405b7: mov rax, qword ptr [rbp - 0x168]
    rax = v12360;

    // 0x1813405c7: mov rcx, qword ptr [rbp - 0x160]
    rcx = v12563;

    // 0x1813405d5: movzx esi, al
    rsi = 0x0;

    // 0x1813405e2: mov r8, rsi
    r8 = v23371;

    // 0x1813405e5: xor r8, rax
    r8 = v23373;

    // 0x1813405ec: mov rcx, r8
    rcx = v23384;

    // 0x1813405f3: mov rdi, r8
    rdi = v23384;

    // 0x1813405fd: mov r9, rsi
    r9 = v23371;

    // 0x181340600: movabs r11, 0xa969532d714629a3
    r11 = 0xa969532d714629a3;

    // 0x18134060a: xor r9, r11
    r9 = v23415;

    // 0x181340611: mov rcx, r9
    rcx = v23424;

    // 0x181340618: mov r10, r9
    r10 = v23424;

    // 0x181340625: imul rdi, rax
    rdi = 0x9b434276c2fd09ac;

    // 0x181340630: xor r10, rdi
    r10 = 0x52e9aa959ad8b4b0;

    // 0x18134063d: xor r8, r10
    r8 = 0x0;

    // 0x181340640: movabs rax, 0xcb53ab8eee94db95
    rax = 0xcb53ab8eee94db95;

    // 0x18134064a: mov r9, rsi
    r9 = v23371;

    // 0x18134064d: xor r9, rax
    r9 = v23491;

    // 0x181340650: imul r9, rax
    r9 = 0x1973c623aca044b9;

    // 0x181340654: mov rcx, r9
    rcx = v23502;

    // 0x181340657: shr rcx, 0x3c
    rcx = 0x1;

    // 0x180403cad: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x180403cb2;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee7f = t238;
    *(uint8_t*)0x7fff001fee7e = t239;
    *(uint8_t*)0x7fff001fee7d = t240;
    *(uint8_t*)0x7fff001fee7c = t241;
    *(uint8_t*)0x7fff001fee7b = t242;
    *(uint8_t*)0x7fff001fee7a = t243;
    *(uint8_t*)0x7fff001fee79 = t244;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001feebf = t252;
    *(uint8_t*)0x7fff001feebe = t253;
    *(uint8_t*)0x7fff001feebd = t254;
    *(uint8_t*)0x7fff001feebc = t255;
    *(uint8_t*)0x7fff001feebb = t256;
    *(uint8_t*)0x7fff001feeba = t257;
    *(uint8_t*)0x7fff001feeb9 = t258;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t259;
    *(uint8_t*)0x7fff001feec6 = t260;
    *(uint8_t*)0x7fff001feec5 = t261;
    *(uint8_t*)0x7fff001feec4 = t262;
    *(uint8_t*)0x7fff001feec3 = t263;
    *(uint8_t*)0x7fff001feec2 = t264;
    *(uint8_t*)0x7fff001feec1 = t265;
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
    *(uint8_t*)0x7fff001feee7 = t266;
    *(uint8_t*)0x7fff001feee6 = t267;
    *(uint8_t*)0x7fff001feee5 = t268;
    *(uint8_t*)0x7fff001feee4 = t269;
    *(uint8_t*)0x7fff001feee3 = t270;
    *(uint8_t*)0x7fff001feee2 = t271;
    *(uint8_t*)0x7fff001feee1 = t272;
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
    *(uint8_t*)0x7fff001feeff = t273;
    *(uint8_t*)0x7fff001feefe = t274;
    *(uint8_t*)0x7fff001feefd = t275;
    *(uint8_t*)0x7fff001feefc = t276;
    *(uint8_t*)0x7fff001feefb = t277;
    *(uint8_t*)0x7fff001feefa = t278;
    *(uint8_t*)0x7fff001feef9 = t279;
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
    *(uint8_t*)0x7fff001fef0f = t280;
    *(uint8_t*)0x7fff001fef0e = t281;
    *(uint8_t*)0x7fff001fef0d = t282;
    *(uint8_t*)0x7fff001fef0c = t283;
    *(uint8_t*)0x7fff001fef0b = t284;
    *(uint8_t*)0x7fff001fef0a = t285;
    *(uint8_t*)0x7fff001fef09 = t286;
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
    *(uint8_t*)0x7fff001fef37 = t287;
    *(uint8_t*)0x7fff001fef36 = t288;
    *(uint8_t*)0x7fff001fef35 = t289;
    *(uint8_t*)0x7fff001fef34 = t290;
    *(uint8_t*)0x7fff001fef33 = t291;
    *(uint8_t*)0x7fff001fef32 = t292;
    *(uint8_t*)0x7fff001fef31 = t293;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef7f = t301;
    *(uint8_t*)0x7fff001fef7e = t302;
    *(uint8_t*)0x7fff001fef7d = t303;
    *(uint8_t*)0x7fff001fef7c = t304;
    *(uint8_t*)0x7fff001fef7b = t305;
    *(uint8_t*)0x7fff001fef7a = t306;
    *(uint8_t*)0x7fff001fef79 = t307;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t308;
    *(uint8_t*)0x7fff001fefbe = t309;
    *(uint8_t*)0x7fff001fefbd = t310;
    *(uint8_t*)0x7fff001fefbc = t311;
    *(uint8_t*)0x7fff001fefbb = t312;
    *(uint8_t*)0x7fff001fefba = t313;
    *(uint8_t*)0x7fff001fefb9 = t314;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180403cbc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811c40e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811c40f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813448cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813448de: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x181344901: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8bf5032f02dcb2f6;

    // 0x181344907: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x181344936: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x1813449d4: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x181344a0d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x31be265b6f9810b;

    // 0x181344a14: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3153;

    // 0x181344a30: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3184;

    // 0x181344a48: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3213;

    // 0x181344a86: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3300;

    // 0x181344a97: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3242;

    // 0x181344aa4: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3335;

    // 0x181344ac8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfee1e42e3b6400e7;

    // 0x181344ace: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3385;

    // 0x181344ae2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfee1e42e3b6400e8;

    // 0x181344b51: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0x2a;

    // 0x181344b5c: mov dword ptr [rbp - 0x40], r14d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181344b60: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3540;

    // 0x181344b85: cmp r10, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x181344b8b: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t316;
    *(uint8_t*)0x7fff001fee2c = t316;

    // 0x181344bca: cmp r11, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x181344bd4: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3677;

    // 0x181344c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = t318;

    // 0x181344c22: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint32_t*)0x7fff001fedf4 = t320;

    // 0x181344c51: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t321;
    *(uint8_t*)0x7fff001fed2e = t322;
    *(uint8_t*)0x7fff001fed2d = t323;
    *(uint8_t*)0x7fff001fed2c = t324;
    *(uint8_t*)0x7fff001fed2b = t325;
    *(uint8_t*)0x7fff001fed2a = t326;
    *(uint8_t*)0x7fff001fed29 = t327;
    *(uint64_t*)0x7fff001fed28 = v3839;

    // 0x181344c73: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3887;

    // 0x181344c87: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3538;

    // 0x181344c8b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe5f8cf1e6e2f740e;

    // 0x181344c93: mov dword ptr [rbp - 0xc], ecx
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x181344cfb: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4062;

    // 0x181344d12: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4090;

    // 0x181344d27: cmp r9, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x181344d2e: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t329;
    *(uint8_t*)0x7fff001fee2e = t329;

    // 0x181344d6b: cmp r9, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x181344d72: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t331;
    *(uint8_t*)0x7fff001fee2d = t331;

    // 0x181344daf: cmp r9, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x181344db5: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t333;
    *(uint8_t*)0x7fff001fee2f = t333;

    // 0x181344dde: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4316;

    // 0x181344de7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4329;

    // 0x181344df3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4342;

    // 0x181344dff: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t334;
    *(uint8_t*)0x7fff001fed9e = t335;
    *(uint8_t*)0x7fff001fed9d = t336;
    *(uint8_t*)0x7fff001fed9c = t337;
    *(uint8_t*)0x7fff001fed9b = t338;
    *(uint8_t*)0x7fff001fed9a = t339;
    *(uint8_t*)0x7fff001fed99 = t340;
    *(uint64_t*)0x7fff001fed98 = v4355;

    // 0x181344e0b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t341;
    *(uint8_t*)0x7fff001fed86 = t342;
    *(uint8_t*)0x7fff001fed85 = t343;
    *(uint8_t*)0x7fff001fed84 = t344;
    *(uint8_t*)0x7fff001fed83 = t345;
    *(uint8_t*)0x7fff001fed82 = t346;
    *(uint8_t*)0x7fff001fed81 = t347;
    *(uint64_t*)0x7fff001fed80 = v4368;

    // 0x181344e1a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t348;
    *(uint8_t*)0x7fff001fed7e = t349;
    *(uint8_t*)0x7fff001fed7d = t350;
    *(uint8_t*)0x7fff001fed7c = t351;
    *(uint8_t*)0x7fff001fed7b = t352;
    *(uint8_t*)0x7fff001fed7a = t353;
    *(uint8_t*)0x7fff001fed79 = t354;
    *(uint64_t*)0x7fff001fed78 = v4381;

    // 0x181344e29: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t355;
    *(uint8_t*)0x7fff001fed8e = t356;
    *(uint8_t*)0x7fff001fed8d = t357;
    *(uint8_t*)0x7fff001fed8c = t358;
    *(uint8_t*)0x7fff001fed8b = t359;
    *(uint8_t*)0x7fff001fed8a = t360;
    *(uint8_t*)0x7fff001fed89 = t361;
    *(uint64_t*)0x7fff001fed88 = v4394;

    // 0x181344e38: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4407;

    // 0x181344e47: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t362;
    *(uint8_t*)0x7fff001fed66 = t363;
    *(uint8_t*)0x7fff001fed65 = t364;
    *(uint8_t*)0x7fff001fed64 = t365;
    *(uint8_t*)0x7fff001fed63 = t366;
    *(uint8_t*)0x7fff001fed62 = t367;
    *(uint8_t*)0x7fff001fed61 = t368;
    *(uint64_t*)0x7fff001fed60 = v4420;

    // 0x181344e56: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4433;

    // 0x181344e65: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4446;

    // 0x181344e74: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4459;

    // 0x181344e83: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4472;

    // 0x181344ea3: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3990;

    // 0x181344eaa: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4103;

    // 0x181344f16: mov ecx, r14d
    *(bytes<0>*)<sym> = t369;

    // 0x181344f1e: movzx ecx, cl
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x181344f24: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4680;

    // 0x181344f4d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4733;

    // 0x181344f65: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc4fe0a20dbfd863c;

    // 0x181344fa5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x58944c19e41df99d;

    // 0x181344ff0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf4f89c5ce1db7fc6;

    // 0x181345059: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5067;

    // 0x181345067: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5089;

    // 0x181345074: movzx eax, al
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x18134507a: mov ecx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t320;

    // 0x18134512b: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x7e;
    *(uint8_t*)0x7fff001fee42 = 0x30;
    *(uint8_t*)0x7fff001fee41 = 0xb0;
    *(uint64_t*)0x7fff001fee40 = v5097;

    // 0x18134512f: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v5313;

    // 0x181345134: mov qword ptr [r12 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v5326;

    // 0x1813451cf: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
    *(uint64_t*)0x7fff001fee78 = v5508;

    // 0x1813451e5: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t381;
    *(uint8_t*)0x7fff001feebe = t382;
    *(uint8_t*)0x7fff001feebd = t383;
    *(uint8_t*)0x7fff001feebc = t384;
    *(uint8_t*)0x7fff001feebb = t385;
    *(uint8_t*)0x7fff001feeba = t386;
    *(uint8_t*)0x7fff001feeb9 = t387;
    *(uint64_t*)0x7fff001feeb8 = v5541;

    // 0x18134526f: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t388;
    *(uint8_t*)0x7fff001feec6 = t389;
    *(uint8_t*)0x7fff001feec5 = t390;
    *(uint8_t*)0x7fff001feec4 = t391;
    *(uint8_t*)0x7fff001feec3 = t392;
    *(uint8_t*)0x7fff001feec2 = t393;
    *(uint8_t*)0x7fff001feec1 = t394;
    *(uint64_t*)0x7fff001feec0 = v5684;

    // 0x1813452ea: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t395;
    *(uint8_t*)0x7fff001feee6 = t396;
    *(uint8_t*)0x7fff001feee5 = t397;
    *(uint8_t*)0x7fff001feee4 = t398;
    *(uint8_t*)0x7fff001feee3 = t399;
    *(uint8_t*)0x7fff001feee2 = t400;
    *(uint8_t*)0x7fff001feee1 = t401;
    *(uint64_t*)0x7fff001feee0 = v5810;

    // 0x18134531b: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5854;

    // 0x181345372: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
    *(uint64_t*)0x7fff001fef60 = v5891;

    // 0x181345399: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v5965;

    // 0x1813453a1: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v5978;

    // 0x1813453d2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6038;

    // 0x181345434: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6108;

    // 0x18134543c: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6121;

    // 0x1813454bc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x74;
    *(uint8_t*)0x7fff001fefde = 0xd9;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x92;
    *(uint8_t*)0x7fff001fefdb = 0x76;
    *(uint8_t*)0x7fff001fefda = 0x7e;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v6259;

    // 0x1813454e9: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xe1;
    *(uint8_t*)0x7fff001fefe6 = 0xbe;
    *(uint8_t*)0x7fff001fefe5 = 0x4f;
    *(uint8_t*)0x7fff001fefe4 = 0x19;
    *(uint8_t*)0x7fff001fefe3 = 0xa9;
    *(uint8_t*)0x7fff001fefe2 = 0x37;
    *(uint8_t*)0x7fff001fefe1 = 0x87;
    *(uint64_t*)0x7fff001fefe0 = v6302;

    // 0x18133d655: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v6525;

    // 0x18133d665: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v6552;

    // 0x18133d670: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0xb6;
    *(uint8_t*)0x7fff001febc6 = 0x4c;
    *(uint8_t*)0x7fff001febc5 = 0x54;
    *(uint8_t*)0x7fff001febc4 = 0x67;
    *(uint8_t*)0x7fff001febc3 = 0x7e;
    *(uint8_t*)0x7fff001febc2 = 0x30;
    *(uint8_t*)0x7fff001febc1 = 0xb0;
    *(uint64_t*)0x7fff001febc0 = v6565;

    // 0x18133d67c: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6578;

    // 0x18133d688: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t416;
    *(uint8_t*)0x7fff001fec86 = t417;
    *(uint8_t*)0x7fff001fec85 = t418;
    *(uint8_t*)0x7fff001fec84 = t419;
    *(uint8_t*)0x7fff001fec83 = t420;
    *(uint8_t*)0x7fff001fec82 = t421;
    *(uint8_t*)0x7fff001fec81 = t422;
    *(uint64_t*)0x7fff001fec80 = v6591;

    // 0x18133d6ab: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3d97acf1fced968;

    // 0x18133d6b4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6625;

    // 0x18133d6c5: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x74;
    *(uint8_t*)0x7fff001fedf6 = 0xd9;
    *(uint8_t*)0x7fff001fedf5 = 0x86;
    *(uint8_t*)0x7fff001fedf4 = 0x92;
    *(uint8_t*)0x7fff001fedf3 = 0x76;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xe6;
    *(uint64_t*)0x7fff001fedf0 = v6606;

    // 0x18133d6eb: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint8_t*)0x7fff001feaf3 = 0x7f;
    *(uint8_t*)0x7fff001feaf2 = 0xff;
    *(uint8_t*)0x7fff001feaf1 = 0xb6;
    *(uint64_t*)0x7fff001feaf0 = v6690;

    // 0x18133d701: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t423;
    *(uint8_t*)0x7fff001fed5e = t424;
    *(uint8_t*)0x7fff001fed5d = t425;
    *(uint8_t*)0x7fff001fed5c = t426;
    *(uint8_t*)0x7fff001fed5b = t427;
    *(uint8_t*)0x7fff001fed5a = t428;
    *(uint8_t*)0x7fff001fed59 = t429;
    *(uint64_t*)0x7fff001fed58 = v6723;

    // 0x18133d710: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t430;
    *(uint8_t*)0x7fff001fec5e = t431;
    *(uint8_t*)0x7fff001fec5d = t432;
    *(uint8_t*)0x7fff001fec5c = t433;
    *(uint8_t*)0x7fff001fec5b = t434;
    *(uint8_t*)0x7fff001fec5a = t435;
    *(uint8_t*)0x7fff001fec59 = t436;
    *(uint64_t*)0x7fff001fec58 = v6736;

    // 0x18133d71f: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t437;
    *(uint8_t*)0x7fff001febde = t438;
    *(uint8_t*)0x7fff001febdd = t439;
    *(uint8_t*)0x7fff001febdc = t440;
    *(uint8_t*)0x7fff001febdb = t441;
    *(uint8_t*)0x7fff001febda = t442;
    *(uint8_t*)0x7fff001febd9 = t443;
    *(uint64_t*)0x7fff001febd8 = v6749;

    // 0x18133d72e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t444;
    *(uint8_t*)0x7fff001fec56 = t445;
    *(uint8_t*)0x7fff001fec55 = t446;
    *(uint8_t*)0x7fff001fec54 = t447;
    *(uint8_t*)0x7fff001fec53 = t448;
    *(uint8_t*)0x7fff001fec52 = t449;
    *(uint8_t*)0x7fff001fec51 = t450;
    *(uint64_t*)0x7fff001fec50 = v6762;

    // 0x18133d73d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v6775;

    // 0x18133d749: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x60;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x4;
    *(uint64_t*)0x7fff001feb30 = v6788;

    // 0x18133d758: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6801;

    // 0x18133d767: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v6814;

    // 0x18133d776: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v6827;

    // 0x18133d785: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6840;

    // 0x18133d794: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v6853;

    // 0x18133d846: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v6979;

    // 0x18133d878: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7089;

    // 0x18133d882: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6604;

    // 0x18133d8cb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d8d8: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7219;

    // 0x18133d92c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7315;

    // 0x18133d93a: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d957: mov qword ptr [rbp - 0x338], r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v2673;

    // 0x18133d964: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7385;

    // 0x18133d975: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d980: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9b4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7291;

    // 0x18133d9c8: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9d9: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133d9f8: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v7612;

    // 0x18133da0b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7639;

    // 0x18133da1d: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7678;

    // 0x18133da2e: mov qword ptr [rbp - 0x1d0], r10
    *(uint64_t*)0x7fff001fec60 = v7287;

    // 0x18133da39: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da4e: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da6e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133da94: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133daac: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v7911;

    // 0x18133dabb: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dac4: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dae5: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v7994;

    // 0x18133daef: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dafb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db20: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db2c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db3c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db63: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8192;

    // 0x18133db6e: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v8213;

    // 0x18133db78: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db84: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133db98: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dba8: mov qword ptr [rbp - 0x2f0], r14
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v8307;

    // 0x18133dbc8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dbd5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dbf7: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8447;

    // 0x18133dc08: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc13: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc27: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133dc3e: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18133dd71: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v8969;

    // 0x18133ddc3: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v9037;

    // 0x18133ddd4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9062;

    // 0x18133ddde: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9079;

    // 0x18133ddec: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9099;

    // 0x18133ddfa: cmp r9, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133df0f: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v9031;

    // 0x18133df4d: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v9509;

    // 0x18133df55: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9524;

    // 0x18133df9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x90997d9e818530a2;

    // 0x18133dfaa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9627;

    // 0x18133dfe2: mov qword ptr [rbp - 0x328], rbx
    *(uint8_t*)0x7fff001feb0f = 0x5b;
    *(uint8_t*)0x7fff001feb0e = 0xc8;
    *(uint8_t*)0x7fff001feb0d = 0x19;
    *(uint8_t*)0x7fff001feb0c = 0xe9;
    *(uint8_t*)0x7fff001feb0b = 0xf3;
    *(uint8_t*)0x7fff001feb0a = 0x4a;
    *(uint8_t*)0x7fff001feb09 = 0x3f;
    *(uint64_t*)0x7fff001feb08 = v9698;

    // 0x18133e0b7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9943;

    // 0x18133e116: cmp rbx, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x18133e149: mov qword ptr [rbp - 0x310], r11
    *(uint8_t*)0x7fff001feb27 = t459;
    *(uint8_t*)0x7fff001feb26 = t460;
    *(uint8_t*)0x7fff001feb25 = t461;
    *(uint8_t*)0x7fff001feb24 = t462;
    *(uint8_t*)0x7fff001feb23 = t463;
    *(uint8_t*)0x7fff001feb22 = t464;
    *(uint8_t*)0x7fff001feb21 = t465;
    *(uint64_t*)0x7fff001feb20 = v10119;

    // 0x18133e159: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v9971;

    // 0x18133e160: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v9973;

    // 0x18133e179: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10191;

    // 0x18133e181: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v10209;

    // 0x18133e1ad: cmp rcx, 1
    *(bytes<0>*)<sym> = t466;

    // 0x18133e1b8: adc ecx, -1
    *(bytes<0>*)<sym> = t467;

    // 0x18133e1bb: sub ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x18133e1c0: cmp rdx, qword ptr [rbp - 0x250]
    *(bytes<0>*)<sym> = v10290;

    // 0x18133e1c7: adc ecx, 0
    *(bytes<0>*)<sym> = t469;

    // 0x18133e23b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x18133e245: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10456;

    // 0x18133e282: cmp r11, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x18133e29b: mov qword ptr [rbp - 0x2e0], r14
    *(uint8_t*)0x7fff001feb57 = t472;
    *(uint8_t*)0x7fff001feb56 = t473;
    *(uint8_t*)0x7fff001feb55 = t474;
    *(uint8_t*)0x7fff001feb54 = t475;
    *(uint8_t*)0x7fff001feb53 = t476;
    *(uint8_t*)0x7fff001feb52 = t477;
    *(uint8_t*)0x7fff001feb51 = t478;
    *(uint64_t*)0x7fff001feb50 = v10332;

    // 0x18133e2c1: mov esi, edi
    *(bytes<0>*)<sym> = t479;

    // 0x18133e2d8: cmp r11, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x18133e2fb: mov ebx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x18133e2fd: mov dword ptr [rbp - 0x21c], edi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = t482;
    *(uint32_t*)0x7fff001fec14 = t481;

    // 0x18133e33b: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = t483;
    *(uint8_t*)0x7fff001feb2e = t484;
    *(uint8_t*)0x7fff001feb2d = t485;
    *(uint8_t*)0x7fff001feb2c = t486;
    *(uint8_t*)0x7fff001feb2b = t487;
    *(uint8_t*)0x7fff001feb2a = t488;
    *(uint8_t*)0x7fff001feb29 = t489;
    *(uint64_t*)0x7fff001feb28 = v10727;

    // 0x18133e361: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10783;

    // 0x18133e369: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10801;

    // 0x18133e3a0: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e3a6: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e3d4: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e3e6: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e3ec: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e43d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11138;

    // 0x18133e453: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e45d: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x18133e463: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e479: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18133e4a2: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e4ac: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e4b8: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e4d3: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18133e52a: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x18133e530: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e537: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e54c: mov dword ptr [rbp - 0x1c0], r10d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18133e575: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e57b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e589: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e5a2: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x18133e5dd: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18133e5e6: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10881;

    // 0x18133e5f4: mov dword ptr [rbp - 0x140], edi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x18133e5fa: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e601: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e615: mov dword ptr [rbp - 0x120], r8d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x18133e63d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e64c: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e656: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e66f: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x18133e6ba: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12179;

    // 0x18133e6cc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12206;

    // 0x18133e6dc: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12234;

    // 0x18133e6f6: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v12272;

    // 0x18133e704: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e70d: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12308;

    // 0x18133e714: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e728: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12360;

    // 0x18133e753: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v12415;

    // 0x18133e768: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v12444;

    // 0x18133e776: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e781: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e78c: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e7a9: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12563;

    // 0x18133e801: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12685;

    // 0x18133e808: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e80f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e823: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v12748;

    // 0x18133e850: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e85f: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e869: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e882: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v12914;

    // 0x18133e8cc: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18133e8d8: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x18133e8e9: mov dword ptr [rbp - 0x110], eax
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18133e8fa: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x18133e909: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13102;

    // 0x18133e910: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e917: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e92c: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v13165;

    // 0x18133e952: mov dword ptr [rbp - 0x54], r9d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18133e964: mov dword ptr [rbp - 0x128], r10d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18133e978: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e97f: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e98b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133e9a6: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v13363;

    // 0x18133ea00: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13485;

    // 0x18133ea07: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ea0e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ea23: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13548;

    // 0x18133ea56: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ea5d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ea69: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ea84: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v13714;

    // 0x18133eab2: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v13745;

    // 0x18133eb04: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x87;
    *(uint8_t*)0x7fff001fed3e = 0x38;
    *(uint8_t*)0x7fff001fed3d = 0xc2;
    *(uint8_t*)0x7fff001fed3c = 0x77;
    *(uint64_t*)0x7fff001fed38 = v13863;

    // 0x18133eb0e: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0xf8;
    *(uint8_t*)0x7fff001fec06 = 0x3f;
    *(uint8_t*)0x7fff001fec05 = 0xce;
    *(uint8_t*)0x7fff001fec04 = 0x5d;
    *(uint8_t*)0x7fff001fec03 = 0x8d;
    *(uint8_t*)0x7fff001fec02 = 0xff;
    *(uint8_t*)0x7fff001fec01 = 0xda;
    *(uint64_t*)0x7fff001fec00 = v13878;

    // 0x18133eb21: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0xdd0ff213;

    // 0x18133eb46: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12134;

    // 0x18133eb55: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eb5c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eb89: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eb93: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eb9f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ebed: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v14260;

    // 0x18133ec09: mov dword ptr [rbp - 0x200], r11d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x18133ec10: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ec17: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ec31: mov dword ptr [rbp - 0x1fc], r8d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x18133ec3f: mov dword ptr [rbp - 0x218], r8d
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x18133ec49: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v14404;

    // 0x18133ec66: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ec6c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ec7a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ec94: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x18133ec9d: mov dword ptr [rbp - 0x214], eax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x18133ecd9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v12175;

    // 0x18133ecef: mov dword ptr [rbp - 0x198], edi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x18133ecf5: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ecfc: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ed0e: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18133ed34: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ed3c: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ed47: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ed5e: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x18133ed84: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v14938;

    // 0x18133edbc: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18133edc0: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133edc7: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eddd: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18133ee04: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ee15: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ee1a: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ee32: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x18133ee97: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x42;
    *(uint8_t*)0x7fff001fed46 = 0xb6;
    *(uint8_t*)0x7fff001fed45 = 0x46;
    *(uint8_t*)0x7fff001fed44 = 0xa8;
    *(uint64_t*)0x7fff001fed40 = v15350;

    // 0x18133eeae: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xc7;
    *(uint8_t*)0x7fff001fed4e = 0x93;
    *(uint8_t*)0x7fff001fed4d = 0xf6;
    *(uint8_t*)0x7fff001fed4c = 0x27;
    *(uint64_t*)0x7fff001fed48 = v15385;

    // 0x18133eee1: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v11100;

    // 0x18133eeef: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eef6: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ef23: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ef2c: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ef36: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ef7f: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v15739;

    // 0x18133ef9d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133efa9: mov dword ptr [rbp - 0x210], r8d
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x18133efb0: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133efc2: mov dword ptr [rbp - 0x20c], ebx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x18133efe9: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133eff7: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f002: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f018: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x18133f064: mov dword ptr [rbp - 0x158], edi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18133f06a: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f071: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f095: mov dword ptr [rbp - 0x150], ebx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18133f0a7: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f0ad: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f0b7: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f0e0: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18133f125: mov dword ptr [rbp - 0x1f4], r8d
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x18133f12c: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f133: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f14d: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x18133f16b: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f170: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f17b: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f199: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x18133f1d8: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16714;

    // 0x18133f1df: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f1e5: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f20e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16788;

    // 0x18133f226: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f22c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f235: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f25e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v16923;

    // 0x18133f283: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v16976;

    // 0x18133f2b3: mov byte ptr [rbp - 0x54], al
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x18133f2b6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f2bc: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f2da: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17116;

    // 0x18133f2fc: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f304: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f30f: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f333: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17282;

    // 0x18133f35b: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v17337;

    // 0x18133f39c: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f3a1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f3c3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17486;

    // 0x18133f3e1: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f3e7: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f3f0: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f416: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17637;

    // 0x18133f47e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17770;

    // 0x18133f485: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f48b: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f4ab: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17842;

    // 0x18133f4d2: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f4da: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f4e4: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f509: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18008;

    // 0x18133f57f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xc1;
    *(uint8_t*)0x7fff001fed96 = 0xeb;
    *(uint8_t*)0x7fff001fed95 = 0x11;
    *(uint8_t*)0x7fff001fed94 = 0x4e;
    *(uint8_t*)0x7fff001fed93 = 0x5e;
    *(uint8_t*)0x7fff001fed92 = 0x53;
    *(uint8_t*)0x7fff001fed91 = 0x89;
    *(uint64_t*)0x7fff001fed90 = v18154;

    // 0x18133f591: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v18171;

    // 0x18133f678: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f6ae: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18133f6c5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f6cb: mov dword ptr [rbp - 0xf0], ebx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x18133f70d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f714: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v18628;

    // 0x18133f750: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f759: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x18133f7a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f7ae: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x18133f7f0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f832: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133f83a: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x18133f86e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19045;

    // 0x18133f879: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x72;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0xdc;
    *(uint8_t*)0x7fff001fedb4 = 0xf0;
    *(uint8_t*)0x7fff001fedb3 = 0xe7;
    *(uint8_t*)0x7fff001fedb2 = 0xca;
    *(uint8_t*)0x7fff001fedb1 = 0x3e;
    *(uint64_t*)0x7fff001fedb0 = v19067;

    // 0x18133f87d: mov qword ptr [rbp - 0x20], 0
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = 0x0;

    // 0x18133f929: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19165;

    // 0x18133fa49: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19488;

    // 0x18133fceb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v20429;

    // 0x18133fd48: mov eax, dword ptr [rbp - 0x21c]
    *(bytes<0>*)<sym> = t481;

    // 0x18133fd98: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20569;

    // 0x18133fe09: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20790;

    // 0x18133fe18: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20816;

    // 0x18133fe22: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v20835;

    // 0x18133fe62: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18133fe69: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18133fe8b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133fe94: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133feda: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133fee3: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ff17: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ff1f: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18133ff54: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ff9a: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133ffa3: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181340032: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21625;

    // 0x181340106: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21872;

    // 0x181340265: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22293;

    // 0x1813405b0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23316;
```
