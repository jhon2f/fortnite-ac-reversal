# Devirtualized pseudocode — chain driver_140457d98

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457d98` |
| seed | `0x544a1e939bbc1099` |
| insns_emulated | `4000` |
| expected_insns | `868` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f238b8cb5485715` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 821 |
| raw mem_writes | 7214 |
| stmts after lifting | 8035 |
| constant-only writes before fold | 7172 |
| constant-only writes after fold  | 7172 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6642 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x8f238b8cb5483f19
   rcx = 0x0
   rdx = 0x100000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8f238b8cb5485717
```

## CSE common sub-expressions

```
    t1 = (v3757 ^ v3755)
    t2 = (v3761 * v3755)
    t3 = (v3772 >> 0x3c)
    t4 = (v3781 >> 0x20)
    t5 = (v3783 >> (zext<64>(extract<7:0>(v3774)) & 0x3f))
    t6 = (v3790 ^ v3768)
    t7 = (v3797 * v3755)
    t8 = (v3810 ^ v3808)
    t9 = (v3812 * v3808)
   t10 = (v3823 >> 0x3c)
   t11 = (v3832 >> 0x20)
   t12 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t13 = (v3841 ^ v3819)
   t14 = (v3848 * v3808)
   t15 = (v3804 ^ v3855)
   t16 = (v3868 ^ v3866)
   t17 = (v3872 * v3866)
   t18 = (v3883 >> 0x3c)
   t19 = (v3892 >> 0x20)
   t20 = (v3894 >> (zext<64>(extract<7:0>(v3885)) & 0x3f))
   t21 = (v3908 ^ v3859)
   t22 = (v3901 ^ v3879)
   t23 = (v3917 * v3866)
   t24 = (v3924 ^ v3855)
   t25 = (v3935 ^ v3928)
   t26 = (v3937 | v3910)
   t27 = (v3953 ^ v3951)
   t28 = (v3966 * v3951)
   t29 = (v3977 >> 0x3c)
   t30 = (v3986 >> 0x20)
   t31 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t32 = (v3995 ^ v3973)
   t33 = (v4002 * v3951)
   t34 = (v4009 ^ v3855)
   t35 = (v4020 ^ v4013)
   t36 = (v4022 | v3944)
   t37 = concat(0x0, ((v4081 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4091)
   t39 = (v4114 ^ v4112)
   t40 = (v4116 * v4112)
   t41 = (v4127 >> 0x3c)
   t42 = (v4136 >> 0x20)
   t43 = (v4138 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t44 = (v4145 ^ v4123)
   t45 = (v4152 * v4112)
   t46 = (v4159 ^ v3855)
   t47 = (v4189 - v4181)
   t48 = (v4199 + v4191)
   t49 = (v4201 * v4099)
   t50 = (v4209 + v4181)
   t51 = (v4264 ^ v4262)
   t52 = (v4268 * v4262)
   t53 = (v4279 >> 0x3c)
   t54 = (v4288 >> 0x20)
   t55 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t56 = (v4297 ^ v4275)
   t57 = (v4313 ^ v4311)
   t58 = (v4315 * v4311)
   t59 = (v4326 >> 0x3c)
   t60 = (v4335 >> 0x20)
   t61 = (v4337 >> (zext<64>(extract<7:0>(v4328)) & 0x3f))
   t62 = (v4304 * v4262)
   t63 = (v4344 ^ v4322)
   t64 = (v4355 * v4311)
   t65 = (v4362 ^ v4351)
   t66 = (v4375 ^ v4373)
   t67 = (v4377 * v4373)
   t68 = (v4388 >> 0x3c)
   t69 = (v4397 >> 0x20)
   t70 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t71 = (v4413 ^ v4366)
   t72 = (v4406 ^ v4384)
   t73 = (v4435 * v4373)
   t74 = (v4442 ^ v4351)
   t75 = (v4453 ^ v4446)
   t76 = (v4482 - v4252)
   t77 = (v4509 | v4455)
   t78 = concat(extract<63:8>(v4099), ((v4516 == 1) ? 0x1 : 0x0))
   t79 = (v4533 ^ v4520)
   t80 = (v4535 * v4520)
   t81 = (v4546 >> 0x3c)
   t82 = (v4555 >> 0x20)
   t83 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t84 = (v4564 ^ v4542)
   t85 = (v4571 * v4520)
   t86 = concat(extract<63:8>(v4099), (((v4516 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v4578 ^ v4351)
   t88 = (v4596 ^ v4589)
   t89 = concat(0x0, ((v4603 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4621)
   t91 = zext<?>(v4624)
   t92 = (v4645 ^ v4643)
   t93 = (v4647 * v4643)
   t94 = (v4658 >> 0x3c)
   t95 = (v4667 >> 0x20)
   t96 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t97 = (v4676 ^ v4654)
   t98 = (v4683 * v4643)
   t99 = (v4690 ^ v4351)
  t100 = (v4712 - v4252)
  t101 = (v4714 - v4505)
  t102 = (v4752 + v4733)
  t103 = (v4754 * v4625)
  t104 = (v4505 + v4949)
  t105 = (v4977 + v4252)
  t106 = (v4987 - v4979)
  t107 = (v5321 - v4252)
  t108 = (v5323 - v4505)
  t109 = (v5331 - v4949)
  t110 = (v5339 - v5010)
  t111 = (v5355 + v5347)
  t112 = (v4979 + v5078)
  t113 = (v5365 + v5010)
  t114 = (v5381 + v5373)
  t115 = (v5104 - v5425)
  t116 = (v5427 - v5418)
  t117 = (v5443 + v5435)
  t118 = concat(extract<63:8>(v5435), 0x0)
  t119 = concat(extract<63:8>(v5435), 0xc2)
  t120 = (v5632 * v5640)
  t121 = (v5642 + v5618)
  t122 = (v5646 + v5567)
  t123 = (v5660 | v4625)
  t124 = (v5669 | v5682)
  t125 = (v5656 - v5646)
  t126 = -(v5646)
  t127 = (v5699 * v5684)
  t128 = (v5654 + v5707)
  t129 = (v5691 - v5707)
  t130 = (v5765 - v5769)
  t131 = (v5779 + v5771)
  t132 = (v5800 - v5769)
  t133 = (v5802 + v5791)
  t134 = (v5810 - v5818)
  t135 = (v5830 + v5822)
  t136 = (v5832 * v5640)
  t137 = (v5842 + v5818)
  t138 = (v5846 + v5769)
  t139 = (v5769 * v5761)
  t140 = (v5856 - v5846)
  t141 = -(v5846)
  t142 = (v5868 * v5684)
  t143 = (v5854 + v5876)
  t144 = (v5860 - v5876)
  t145 = (v5930 - v5425)
  t146 = (v5932 - v5921)
  t147 = (v5948 + v5940)
  t148 = (v6014 | v5662)
  t149 = (v6110 - v6114)
  t150 = (v6124 + v6116)
  t151 = (v6143 - v6114)
  t152 = (v6145 + v6136)
  t153 = (v6153 - v6163)
  t154 = (v6175 + v6167)
  t155 = (v6177 * v6021)
  t156 = (v6185 + v6163)
  t157 = (v6197 - v6114)
  t158 = (v6189 + v6114)
  t159 = (v6114 * v6106)
  t160 = (v6221 - v6189)
  t161 = -(v6189)
  t162 = (v6233 * v5684)
  t163 = (v6219 + v6241)
  t164 = (v6225 - v6241)
  t165 = (v6275 | v4455)
  t166 = (v6277 | v4415)
  t167 = concat(extract<63:8>(v6354), ((v6300 == 0) ? 0x1 : 0x0))
  t168 = concat(0x0, ((v4081 == 0) ? 0x1 : 0x0))
  t169 = zext<?>(v6412)
  t170 = zext<?>(v6430)
  t171 = (v6447 * v6449)
  t172 = (v6484 - v6488)
  t173 = (v6498 + v6490)
  t174 = (v6482 - v6488)
  t175 = (v6517 + v6510)
  t176 = (v6525 - v6533)
  t177 = (v6545 + v6537)
  t178 = (v6547 * v6555)
  t179 = (v6557 + v6533)
  t180 = (v6561 + v6488)
  t181 = (v6488 * v6478)
  t182 = (v6571 - v6561)
  t183 = -(v6561)
  t184 = (v6583 * v5684)
  t185 = (v6569 + v6591)
  t186 = (v6575 - v6591)
  t187 = (v6643 - v6636)
  t188 = (v6653 + v6645)
  t189 = (v6714 - v6712)
  t190 = (v6724 + v6716)
  t191 = (v6726 * v6555)
  t192 = (v6755 - v6763)
  t193 = (v6775 + v6767)
  t194 = (v6777 * v6795)
  t195 = (v6787 - v6763)
  t196 = (v6801 - v6797)
  t197 = (v6817 + v6809)
  t198 = (v6827 + v6763)
  t199 = (v6835 + v6797)
  t200 = (v6855 + v6863)
  t201 = (v6865 + 0x1fcd8)
  t202 = (v6892 + v4694)
  t203 = (v6894 * v4625)
  t204 = (v6906 + v6902)
  t205 = (v6965 * v6555)
  t206 = (v6955 - v6973)
  t207 = (v6985 + v6977)
  t208 = (v6987 * v6795)
  t209 = (v6977 - v6995)
  t210 = (v7007 + v6999)
  t211 = (v6999 - v7017)
  t212 = (v7021 + v6947)
  t213 = (v7049 + v6973)
  t214 = (v7057 + v6995)
  t215 = (v7065 + v7017)
  t216 = (v7089 + v7081)
  t217 = (v7091 + v6304)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v3870)
  t303 = extract<55:48>(v3870)
  t304 = extract<47:40>(v3870)
  t305 = extract<39:32>(v3870)
  t306 = extract<31:24>(v3870)
  t307 = extract<23:16>(v3870)
  t308 = extract<15:8>(v3870)
  t309 = ((v4081 == 0) ? 0x1 : 0x0)
  t310 = (extract<31:0>(v4085) & 0x1)
  t311 = extract<63:56>(v4092)
  t312 = extract<55:48>(v4092)
  t313 = extract<47:40>(v4092)
  t314 = extract<39:32>(v4092)
  t315 = extract<31:24>(v4091)
  t316 = extract<23:16>(v4091)
  t317 = extract<15:8>(v4091)
  t318 = extract<63:56>(v4163)
  t319 = extract<55:48>(v4163)
  t320 = extract<47:40>(v4163)
  t321 = extract<39:32>(v4163)
  t322 = extract<31:24>(v4163)
  t323 = extract<23:16>(v4163)
  t324 = extract<15:8>(v4163)
  t325 = extract<63:56>(v4415)
  t326 = extract<55:48>(v4415)
  t327 = extract<47:40>(v4415)
  t328 = extract<39:32>(v4415)
  t329 = extract<31:24>(v4415)
  t330 = extract<23:16>(v4415)
  t331 = extract<15:8>(v4415)
  t332 = extract<63:56>(v4455)
  t333 = extract<55:48>(v4455)
  t334 = extract<47:40>(v4455)
  t335 = extract<39:32>(v4455)
  t336 = extract<31:24>(v4455)
  t337 = extract<23:16>(v4455)
  t338 = extract<15:8>(v4455)
  t339 = extract<63:56>(v4266)
  t340 = extract<55:48>(v4266)
  t341 = extract<47:40>(v4266)
  t342 = extract<39:32>(v4266)
  t343 = extract<31:24>(v4266)
  t344 = extract<23:16>(v4266)
  t345 = extract<15:8>(v4266)
  t346 = extract<63:56>(v4598)
  t347 = extract<55:48>(v4598)
  t348 = extract<47:40>(v4598)
  t349 = extract<39:32>(v4598)
  t350 = extract<31:24>(v4598)
  t351 = extract<23:16>(v4598)
  t352 = extract<15:8>(v4598)
  t353 = (((v4516 == 1) ? 0x1 : 0x0) & 0x1)
  t354 = zext<?>(v4620)
  t355 = (extract<31:0>(v4618) & v4621)
  t356 = extract<63:56>(v4625)
  t357 = extract<55:48>(v4625)
  t358 = extract<47:40>(v4625)
  t359 = extract<39:32>(v4625)
  t360 = extract<31:24>(v4624)
  t361 = extract<23:16>(v4624)
  t362 = extract<15:8>(v4624)
  t363 = extract<63:56>(v4694)
  t364 = extract<55:48>(v4694)
  t365 = extract<47:40>(v4694)
  t366 = extract<39:32>(v4694)
  t367 = extract<31:24>(v4694)
  t368 = extract<23:16>(v4694)
  t369 = extract<15:8>(v4694)
  t370 = extract<63:56>(v4252)
  t371 = extract<55:48>(v4252)
  t372 = extract<47:40>(v4252)
  t373 = extract<39:32>(v4252)
  t374 = extract<31:24>(v4252)
  t375 = extract<23:16>(v4252)
  t376 = extract<15:8>(v4252)
  t377 = extract<63:56>(v4505)
  t378 = extract<55:48>(v4505)
  t379 = extract<47:40>(v4505)
  t380 = extract<39:32>(v4505)
  t381 = extract<31:24>(v4505)
  t382 = extract<23:16>(v4505)
  t383 = extract<15:8>(v4505)
  t384 = extract<63:56>(v4949)
  t385 = extract<55:48>(v4949)
  t386 = extract<47:40>(v4949)
  t387 = extract<39:32>(v4949)
  t388 = extract<31:24>(v4949)
  t389 = extract<23:16>(v4949)
  t390 = extract<15:8>(v4949)
  t391 = extract<63:56>(v5091)
  t392 = extract<55:48>(v5091)
  t393 = extract<47:40>(v5091)
  t394 = extract<39:32>(v5091)
  t395 = extract<31:24>(v5091)
  t396 = extract<23:16>(v5091)
  t397 = extract<15:8>(v5091)
  t398 = extract<63:56>(v5132)
  t399 = extract<55:48>(v5132)
  t400 = extract<47:40>(v5132)
  t401 = extract<39:32>(v5132)
  t402 = extract<31:24>(v5132)
  t403 = extract<23:16>(v5132)
  t404 = extract<15:8>(v5132)
  t405 = extract<63:56>(v5145)
  t406 = extract<55:48>(v5145)
  t407 = extract<47:40>(v5145)
  t408 = extract<39:32>(v5145)
  t409 = extract<31:24>(v5145)
  t410 = extract<23:16>(v5145)
  t411 = extract<15:8>(v5145)
  t412 = extract<63:56>(v5158)
  t413 = extract<55:48>(v5158)
  t414 = extract<47:40>(v5158)
  t415 = extract<39:32>(v5158)
  t416 = extract<31:24>(v5158)
  t417 = extract<23:16>(v5158)
  t418 = extract<15:8>(v5158)
  t419 = extract<63:56>(v5171)
  t420 = extract<55:48>(v5171)
  t421 = extract<47:40>(v5171)
  t422 = extract<39:32>(v5171)
  t423 = extract<31:24>(v5171)
  t424 = extract<23:16>(v5171)
  t425 = extract<15:8>(v5171)
  t426 = extract<63:56>(v5395)
  t427 = extract<55:48>(v5395)
  t428 = extract<47:40>(v5395)
  t429 = extract<39:32>(v5395)
  t430 = extract<31:24>(v5395)
  t431 = extract<23:16>(v5395)
  t432 = extract<15:8>(v5395)
  t433 = extract<63:56>(v5662)
  t434 = extract<55:48>(v5662)
  t435 = extract<47:40>(v5662)
  t436 = extract<39:32>(v5662)
  t437 = extract<31:24>(v5662)
  t438 = extract<23:16>(v5662)
  t439 = extract<15:8>(v5662)
  t440 = extract<63:56>(v5684)
  t441 = extract<55:48>(v5684)
  t442 = extract<47:40>(v5684)
  t443 = extract<39:32>(v5684)
  t444 = extract<31:24>(v5684)
  t445 = extract<23:16>(v5684)
  t446 = extract<15:8>(v5684)
  t447 = extract<63:56>(v5742)
  t448 = extract<55:48>(v5742)
  t449 = extract<47:40>(v5742)
  t450 = extract<39:32>(v5742)
  t451 = extract<31:24>(v5742)
  t452 = extract<23:16>(v5742)
  t453 = extract<15:8>(v5742)
  t454 = extract<63:56>(v5900)
  t455 = extract<55:48>(v5900)
  t456 = extract<47:40>(v5900)
  t457 = extract<39:32>(v5900)
  t458 = extract<31:24>(v5900)
  t459 = extract<23:16>(v5900)
  t460 = extract<15:8>(v5900)
  t461 = extract<63:56>(v6304)
  t462 = extract<55:48>(v6304)
  t463 = extract<47:40>(v6304)
  t464 = extract<39:32>(v6304)
  t465 = extract<31:24>(v6304)
  t466 = extract<23:16>(v6304)
  t467 = extract<15:8>(v6304)
  t468 = extract<63:56>(v6211)
  t469 = extract<55:48>(v6211)
  t470 = extract<47:40>(v6211)
  t471 = extract<39:32>(v6211)
  t472 = extract<31:24>(v6211)
  t473 = extract<23:16>(v6211)
  t474 = extract<15:8>(v6211)
  t475 = extract<63:56>(v6341)
  t476 = extract<55:48>(v6341)
  t477 = extract<47:40>(v6341)
  t478 = extract<39:32>(v6341)
  t479 = extract<31:24>(v6341)
  t480 = extract<23:16>(v6341)
  t481 = extract<15:8>(v6341)
  t482 = extract<63:56>(v6354)
  t483 = extract<55:48>(v6354)
  t484 = extract<47:40>(v6354)
  t485 = extract<39:32>(v6354)
  t486 = extract<31:24>(v6354)
  t487 = extract<23:16>(v6354)
  t488 = extract<15:8>(v6354)
  t489 = extract<63:56>(v6267)
  t490 = extract<55:48>(v6267)
  t491 = extract<47:40>(v6267)
  t492 = extract<39:32>(v6267)
  t493 = extract<31:24>(v6267)
  t494 = extract<23:16>(v6267)
  t495 = extract<15:8>(v6267)
  t496 = zext<?>(v6411)
  t497 = ((v6300 == 0) ? 0x1 : 0x0)
  t498 = zext<?>(v6429)
  t499 = extract<63:56>(v6459)
  t500 = extract<55:48>(v6459)
  t501 = extract<47:40>(v6459)
  t502 = extract<39:32>(v6459)
  t503 = extract<31:24>(v6459)
  t504 = extract<23:16>(v6459)
  t505 = extract<15:8>(v6459)
  t506 = extract<63:56>(v6615)
  t507 = extract<55:48>(v6615)
  t508 = extract<47:40>(v6615)
  t509 = extract<39:32>(v6615)
  t510 = extract<31:24>(v6615)
  t511 = extract<23:16>(v6615)
  t512 = extract<15:8>(v6615)
  t513 = extract<63:56>(v6873)
  t514 = extract<55:48>(v6873)
  t515 = extract<47:40>(v6873)
  t516 = extract<39:32>(v6873)
  t517 = extract<31:24>(v6873)
  t518 = extract<23:16>(v6873)
  t519 = extract<15:8>(v6873)
  t520 = extract<63:56>(v6914)
  t521 = extract<55:48>(v6914)
  t522 = extract<47:40>(v6914)
  t523 = extract<39:32>(v6914)
  t524 = extract<31:24>(v6914)
  t525 = extract<23:16>(v6914)
  t526 = extract<15:8>(v6914)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423610a3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bed02b: mov rbp, rsp
    rbp = v2770;

    // 0x140bed035: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bed044: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140bed04c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140bed077: mov rsi, rdx
    rsi = v2840;

    // 0x140bed0a5: mov rdi, rax
    rdi = v2884;

    // 0x140bed0be: imul rdi, rsi
    rdi = v2892;

    // 0x140bed0cd: mov rax, r13
    rax = v2805;

    // 0x140bed0dd: add rdx, rsi
    rdx = v2939;

    // 0x140bed0e0: add rax, rdx
    rax = v2963;

    // 0x140bed108: mov r9, rax
    r9 = v2971;

    // 0x140bed10f: mov r8, rax
    r8 = v2971;

    // 0x140bed14e: mov r10, rax
    r10 = v2971;

    // 0x140bed1c3: mov rsi, r13
    rsi = v2805;

    // 0x140bed1c6: xor rsi, rax
    rsi = v3330;

    // 0x140bed1cd: mov rcx, rsi
    rcx = v3341;

    // 0x140bed1d4: mov rdx, rsi
    rdx = v3341;

    // 0x140bed1e8: mov r8, r13
    r8 = v2805;

    // 0x140bed1eb: xor r8, rdi
    r8 = v3370;

    // 0x140bed1f2: mov rcx, r8
    rcx = v3381;

    // 0x140bed1f9: mov r9, r8
    r9 = v3381;

    // 0x140bed22b: mov rdi, r13
    rdi = v2805;

    // 0x140bed22e: xor rdi, rsi
    rdi = v3449;

    // 0x140bed235: mov rcx, rdi
    rcx = v3460;

    // 0x140bed23c: mov r8, rdi
    r8 = v3460;

    // 0x140bed267: mov r8, r13
    r8 = v2805;

    // 0x140bed26a: xor r8, rsi
    r8 = v3516;

    // 0x140bed271: mov rcx, r8
    rcx = v3527;

    // 0x140bed278: mov r9, r8
    r9 = v3527;

    // 0x140bed2ac: mov r8, r13
    r8 = v2805;

    // 0x140bed2af: xor r8, rdi
    r8 = v3599;

    // 0x140bed2b6: mov rcx, r8
    rcx = v3610;

    // 0x140bed2bd: mov r9, r8
    r9 = v3610;

    // 0x140bed322: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bed334: mov r8, rcx
    r8 = v3753;

    // 0x140bed337: mov r10, rcx
    r10 = v3753;

    // 0x140bed33a: xor r8, rsi
    r8 = t1;

    // 0x140bed33d: imul r8, rsi
    r8 = t2;

    // 0x140bed341: mov rcx, r8
    rcx = v3768;

    // 0x140bed344: shr rcx, 0x3c
    rcx = t3;

    // 0x140bed348: mov rdi, r8
    rdi = v3768;

    // 0x140bed34b: shr rdi, 0x20
    rdi = t4;

    // 0x140bed34f: shr rdi, cl
    rdi = t5;

    // 0x140bed352: xor rdi, r8
    rdi = t6;

    // 0x140bed355: imul rdi, rsi
    rdi = t7;

    // 0x140bed363: mov r9, r10
    r9 = v3759;

    // 0x140bed366: xor r9, r8
    r9 = t8;

    // 0x140bed369: imul r9, r8
    r9 = t9;

    // 0x140bed36d: mov rcx, r9
    rcx = v3819;

    // 0x140bed370: shr rcx, 0x3c
    rcx = t10;

    // 0x140bed374: mov rsi, r9
    rsi = v3819;

    // 0x140bed377: shr rsi, 0x20
    rsi = t11;

    // 0x140bed37b: shr rsi, cl
    rsi = t12;

    // 0x140bed37e: xor rsi, r9
    rsi = t13;

    // 0x140bed381: imul rsi, r8
    rsi = t14;

    // 0x140bed385: xor rdi, rsi
    rdi = t15;

    // 0x140bed392: mov r9, r10
    r9 = v3759;

    // 0x140bed395: mov r11, r10
    r11 = v3759;

    // 0x140bed398: xor r9, r8
    r9 = t16;

    // 0x140bed39b: imul r9, r8
    r9 = t17;

    // 0x140bed39f: mov rcx, r9
    rcx = v3879;

    // 0x140bed3a2: shr rcx, 0x3c
    rcx = t18;

    // 0x140bed3a6: mov r10, r9
    r10 = v3879;

    // 0x140bed3a9: shr r10, 0x20
    r10 = t19;

    // 0x140bed3ad: shr r10, cl
    r10 = t20;

    // 0x140bed3ba: xor rcx, rdi
    rcx = t21;

    // 0x140bed3bd: xor r10, r9
    r10 = t22;

    // 0x140bed3c0: imul r10, r8
    r10 = t23;

    // 0x140bed3c4: xor r10, rsi
    r10 = t24;

    // 0x140bed3d1: xor r8, r10
    r8 = t25;

    // 0x140bed3d4: or r8, rcx
    r8 = t26;

    // 0x140bed3e1: mov r9, r11
    r9 = v3870;

    // 0x140bed3e8: xor r9, rdi
    r9 = t27;

    // 0x140bed3eb: imul r9, rdi
    r9 = t28;

    // 0x140bed3ef: mov rcx, r9
    rcx = v3973;

    // 0x140bed3f2: shr rcx, 0x3c
    rcx = t29;

    // 0x140bed3f6: mov r10, r9
    r10 = v3973;

    // 0x140bed3f9: shr r10, 0x20
    r10 = t30;

    // 0x140bed3fd: shr r10, cl
    r10 = t31;

    // 0x140bed400: xor r10, r9
    r10 = t32;

    // 0x140bed403: imul r10, rdi
    r10 = t33;

    // 0x140bed407: xor r10, rsi
    r10 = t34;

    // 0x140bed414: xor rcx, r10
    rcx = t35;

    // 0x140bed434: sub rdi, rax
    rdi = v4062;

    // 0x140bed437: imul rdi, r9
    rdi = v4064;

    // 0x140bed43b: or rcx, r8
    rcx = t36;

    // 0x140bed443: sete cl
    rcx = t37;

    // 0x140bed44a: and ecx, edx
    rcx = t38;

    // 0x140bed44c: mov rbx, rcx
    rbx = v4092;

    // 0x140bed45d: mov r8, r11
    r8 = v3870;

    // 0x140bed460: xor r8, rdx
    r8 = t39;

    // 0x140bed463: imul r8, rdx
    r8 = t40;

    // 0x140bed467: mov rcx, r8
    rcx = v4123;

    // 0x140bed46a: shr rcx, 0x3c
    rcx = t41;

    // 0x140bed46e: mov r9, r8
    r9 = v4123;

    // 0x140bed471: shr r9, 0x20
    r9 = t42;

    // 0x140bed475: shr r9, cl
    r9 = t43;

    // 0x140bed478: xor r9, r8
    r9 = t44;

    // 0x140bed47b: imul r9, rdx
    r9 = t45;

    // 0x140bed47f: xor r9, rsi
    r9 = t46;

    // 0x140bed489: add rdi, rax
    rdi = v4072;

    // 0x140bed48c: mov rax, r9
    rax = v4163;

    // 0x140bed48f: sub rax, rdi
    rax = t47;

    // 0x140bed49c: add r15, rax
    r15 = t48;

    // 0x140bed49f: imul r15, rbx
    r15 = t49;

    // 0x140bed4c1: mov r11, r14
    r11 = v2807;

    // 0x140bed4cb: add r15, rdi
    r15 = t50;

    // 0x140bed4ce: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140bed4e0: mov rdi, rax
    rdi = v4260;

    // 0x140bed4e3: mov r9, rax
    r9 = v4260;

    // 0x140bed4e6: xor rdi, rsi
    rdi = t51;

    // 0x140bed4e9: imul rdi, rsi
    rdi = t52;

    // 0x140bed4ed: mov rcx, rdi
    rcx = v4275;

    // 0x140bed4f0: shr rcx, 0x3c
    rcx = t53;

    // 0x140bed4f4: mov rax, rdi
    rax = v4275;

    // 0x140bed4f7: shr rax, 0x20
    rax = t54;

    // 0x140bed4fb: shr rax, cl
    rax = t55;

    // 0x140bed4fe: xor rax, rdi
    rax = t56;

    // 0x140bed50b: mov r10, r9
    r10 = v4266;

    // 0x140bed50e: xor r10, r8
    r10 = t57;

    // 0x140bed511: imul r10, r8
    r10 = t58;

    // 0x140bed515: mov rcx, r10
    rcx = v4322;

    // 0x140bed518: shr rcx, 0x3c
    rcx = t59;

    // 0x140bed51c: mov rdi, r10
    rdi = v4322;

    // 0x140bed51f: shr rdi, 0x20
    rdi = t60;

    // 0x140bed523: shr rdi, cl
    rdi = t61;

    // 0x140bed526: imul rax, rsi
    rax = t62;

    // 0x140bed52a: xor rdi, r10
    rdi = t63;

    // 0x140bed52d: imul rdi, r8
    rdi = t64;

    // 0x140bed531: xor rdi, rax
    rdi = t65;

    // 0x140bed53e: mov r8, r9
    r8 = v4266;

    // 0x140bed541: xor r8, rsi
    r8 = t66;

    // 0x140bed544: imul r8, rsi
    r8 = t67;

    // 0x140bed548: mov rcx, r8
    rcx = v4384;

    // 0x140bed54b: shr rcx, 0x3c
    rcx = t68;

    // 0x140bed54f: mov r10, r8
    r10 = v4384;

    // 0x140bed552: shr r10, 0x20
    r10 = t69;

    // 0x140bed556: shr r10, cl
    r10 = t70;

    // 0x140bed563: xor rcx, rdi
    rcx = t71;

    // 0x140bed566: mov rdi, rcx
    rdi = v4415;

    // 0x140bed570: xor r10, r8
    r10 = t72;

    // 0x140bed573: imul r10, rsi
    r10 = t73;

    // 0x140bed577: xor r10, rax
    r10 = t74;

    // 0x140bed584: xor rsi, r10
    rsi = t75;

    // 0x140bed59d: sub r14, r15
    r14 = t76;

    // 0x140bed5a7: imul r14, rcx
    r14 = v4484;

    // 0x140bed5ab: mov rcx, rdi
    rcx = v4422;

    // 0x140bed5ae: or rcx, rsi
    rcx = t77;

    // 0x140bed5b1: sete bl
    rbx = t78;

    // 0x140bed5c5: mov rdi, r9
    rdi = v4266;

    // 0x140bed5c8: xor rdi, rsi
    rdi = t79;

    // 0x140bed5cb: imul rdi, rsi
    rdi = t80;

    // 0x140bed5cf: mov rcx, rdi
    rcx = v4542;

    // 0x140bed5d2: shr rcx, 0x3c
    rcx = t81;

    // 0x140bed5d6: mov r8, rdi
    r8 = v4542;

    // 0x140bed5d9: shr r8, 0x20
    r8 = t82;

    // 0x140bed5dd: shr r8, cl
    r8 = t83;

    // 0x140bed5e0: xor r8, rdi
    r8 = t84;

    // 0x140bed5e3: imul r8, rsi
    r8 = t85;

    // 0x140bed5e7: and bl, dl
    rbx = t86;

    // 0x140bed5e9: xor r8, rax
    r8 = t87;

    // 0x140bed5f6: xor rcx, r8
    rcx = t88;

    // 0x140bed606: sete r12b
    r12 = t89;

    // 0x140bed60a: movzx ecx, bl
    rcx = t90;

    // 0x140bed60d: and r12d, ecx
    r12 = t91;

    // 0x140bed621: mov rsi, r9
    rsi = v4266;

    // 0x140bed624: xor rsi, rdx
    rsi = t92;

    // 0x140bed627: imul rsi, rdx
    rsi = t93;

    // 0x140bed62b: mov rcx, rsi
    rcx = v4654;

    // 0x140bed62e: shr rcx, 0x3c
    rcx = t94;

    // 0x140bed632: mov rdi, rsi
    rdi = v4654;

    // 0x140bed635: shr rdi, 0x20
    rdi = t95;

    // 0x140bed639: shr rdi, cl
    rdi = t96;

    // 0x140bed63c: xor rdi, rsi
    rdi = t97;

    // 0x140bed63f: imul rdi, rdx
    rdi = t98;

    // 0x140bed643: xor rdi, rax
    rdi = t99;

    // 0x140bed64d: mov rax, rdi
    rax = v4694;

    // 0x140bed650: sub rax, r15
    rax = t100;

    // 0x140bed65a: sub rax, r14
    rax = t101;

    // 0x140bed66b: add rdx, rax
    rdx = t102;

    // 0x140bed678: mov r11, r13
    r11 = v2805;

    // 0x140bed67b: mov rsi, r13
    rsi = v2805;

    // 0x140bed67e: xor rsi, rax
    rsi = v4762;

    // 0x140bed685: mov rcx, rsi
    rcx = v4775;

    // 0x140bed68c: mov rdi, rsi
    rdi = v4775;

    // 0x140bed6a0: mov r10, r13
    r10 = v2805;

    // 0x140bed6a3: xor r10, r8
    r10 = v4804;

    // 0x140bed6aa: mov rcx, r10
    rcx = v4815;

    // 0x140bed6b1: mov rbx, r10
    rbx = v4815;

    // 0x140bed6e3: mov r8, r13
    r8 = v2805;

    // 0x140bed6e6: xor r8, rax
    r8 = v4882;

    // 0x140bed6ed: mov rcx, r8
    rcx = v4893;

    // 0x140bed6f4: mov r10, r8
    r10 = v4893;

    // 0x140bed715: imul rdx, r12
    rdx = t103;

    // 0x140bed71d: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x140bed723: mov r9, qword ptr [rbp - 0x38]
    r9 = v2840;

    // 0x140bed72a: lea r13, [r14 + rdx]
    r13 = t104;

    // 0x140bed72e: add r13, r15
    r13 = t105;

    // 0x140bed73b: sub r8, r13
    r8 = t106;

    // 0x140bed745: imul r8, rax
    r8 = v4989;

    // 0x140bed75a: mov rdx, r11
    rdx = v4764;

    // 0x140bed75d: mov rbx, r11
    rbx = v4764;

    // 0x140bed767: xor rdx, r14
    rdx = v5023;

    // 0x140bed76e: mov rcx, rdx
    rcx = v5047;

    // 0x140bed775: mov rax, rdx
    rax = v5047;

    // 0x140bed77f: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x140bed783: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x140bed78a: mov rsi, qword ptr [r11 + 8]
    rsi = v2048;

    // 0x140bed795: mov rsi, qword ptr [r11 + 0x30]
    rsi = v2050;

    // 0x140bed7a1: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x140bed7af: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x140bed7bd: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x140bed7cb: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x140bed7d9: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x140bed7e7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3312;

    // 0x140bed7f5: mov r15, qword ptr [rbp - 0x10]
    r15 = v2924;

    // 0x140bed82c: xor rbx, rax
    rbx = v5254;

    // 0x140bed833: mov rcx, rbx
    rcx = v5263;

    // 0x140bed83a: mov r9, rbx
    r9 = v5263;

    // 0x140bed852: mov rax, r9
    rax = v5303;

    // 0x140bed855: sub rax, qword ptr [rbp - 0xa0]
    rax = t107;

    // 0x140bed85c: sub rax, qword ptr [rbp - 0x20]
    rax = t108;

    // 0x140bed860: sub rax, qword ptr [rbp - 0x28]
    rax = t109;

    // 0x140bed864: sub rax, r8
    rax = t110;

    // 0x140bed871: add rcx, rax
    rcx = t111;

    // 0x140bed874: add r13, qword ptr [rbp - 0x70]
    r13 = t112;

    // 0x140bed878: add r13, r8
    r13 = t113;

    // 0x140bed885: add rax, r13
    rax = t114;

    // 0x140bed88c: add rax, rcx
    rax = v5383;

    // 0x140bed89d: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x140bed8a4: mov r15, qword ptr [rbp - 0x108]
    r15 = v2792;

    // 0x140bed8ab: sub rsi, r15
    rsi = t115;

    // 0x140bed8ae: sub rsi, rax
    rsi = t116;

    // 0x140bed8bb: add r9, rsi
    r9 = t117;

    // 0x140bed8ce: mov rdi, rcx
    rdi = v5463;

    // 0x140bed8d5: mov sil, byte ptr [rbp - 0x18]
    rsi = t118;

    // 0x140bed8d9: or sil, cl
    rsi = t119;

    // 0x140bed8f1: or rcx, rdx
    rcx = v5247;

    // 0x140bed8fc: add rdi, r9
    rdi = v5471;

    // 0x140bed915: mov r14, qword ptr [rbp - 0x40]
    r14 = v5106;

    // 0x140bed933: mov r11, r12
    r11 = v5416;

    // 0x140bed939: mov r9, r15
    r9 = v5425;

    // 0x140bed942: mov r13, qword ptr [rbp - 0x80]
    r13 = v4044;

    // 0x140bed946: imul r8, r13
    r8 = v5579;

    // 0x140bed95a: mov r9, qword ptr [rbp - 0x78]
    r9 = v4092;

    // 0x140bed95e: imul rdi, r9
    rdi = t120;

    // 0x140bed962: add rdi, r8
    rdi = t121;

    // 0x140bed965: lea r8, [rdi + r14]
    r8 = t122;

    // 0x140bed96d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4492;

    // 0x140bed971: or rbx, qword ptr [rbp - 0x88]
    rbx = t123;

    // 0x140bed978: mov rcx, rbx
    rcx = v5662;

    // 0x140bed97f: mov r12, qword ptr [rbp - 0x60]
    r12 = v4997;

    // 0x140bed983: or rcx, r12
    rcx = t124;

    // 0x140bed986: sub r14, rdi
    r14 = t125;

    // 0x140bed989: neg rdi
    rdi = t126;

    // 0x140bed98c: imul rdi, rcx
    rdi = t127;

    // 0x140bed994: add r8, rdi
    r8 = t128;

    // 0x140bed997: sub r14, rdi
    r14 = t129;

    // 0x140bed99e: add r14, r8
    r14 = v5722;

    // 0x140bed9b7: mov r14, qword ptr [rbp - 0x50]
    r14 = v3870;

    // 0x140bed9bb: sub rdi, r14
    rdi = t130;

    // 0x140bed9c8: add r8, rdi
    r8 = t131;

    // 0x140bed9d8: mov rax, r11
    rax = v5589;

    // 0x140bed9db: mov r11, r15
    r11 = v5425;

    // 0x140bed9de: sub r11, r14
    r11 = t132;

    // 0x140bed9e1: add r11, rdi
    r11 = t133;

    // 0x140bed9e4: imul r8, r13
    r8 = v5781;

    // 0x140bed9e8: sub r11, r8
    r11 = t134;

    // 0x140bed9f5: add rdi, r11
    rdi = t135;

    // 0x140bed9f8: mov r11, r9
    r11 = v5640;

    // 0x140bed9fb: imul rdi, r9
    rdi = t136;

    // 0x140bed9ff: add rdi, r8
    rdi = t137;

    // 0x140beda02: lea r8, [rdi + r14]
    r8 = t138;

    // 0x140beda06: imul r14, rsi
    r14 = t139;

    // 0x140beda0a: sub r14, rdi
    r14 = t140;

    // 0x140beda0d: neg rdi
    rdi = t141;

    // 0x140beda10: imul rdi, rcx
    rdi = t142;

    // 0x140beda14: add r8, rdi
    r8 = t143;

    // 0x140beda17: sub r14, rdi
    r14 = t144;

    // 0x140beda1e: add r14, r8
    r14 = v5880;

    // 0x140beda32: mov r9, rax
    r9 = v5798;

    // 0x140beda35: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5132;

    // 0x140beda3c: sub rcx, r15
    rcx = t145;

    // 0x140beda3f: sub rcx, rdi
    rcx = t146;

    // 0x140beda4c: add r8, rcx
    r8 = t147;

    // 0x140beda5f: mov rax, qword ptr [rbp - 0x10]
    rax = v5518;

    // 0x140beda67: add rsi, r8
    rsi = v5968;

    // 0x140beda6e: or r10, qword ptr [rbp - 0x90]
    r10 = v3710;

    // 0x140beda83: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4764;

    // 0x140beda8e: or r10, r11
    r10 = v5840;

    // 0x140beda91: mov rcx, r11
    rcx = v5840;

    // 0x140beda94: or r10, rbx
    r10 = t148;

    // 0x140bedaad: add r14, r8
    r14 = v6010;

    // 0x140bedab8: add r13, r10
    r13 = v6054;

    // 0x140bedabb: add r13, qword ptr [rbp - 0x98]
    r13 = v3312;

    // 0x140bedac2: imul r13, r12
    r13 = v6066;

    // 0x140bedac6: add r14, r13
    r14 = v6074;

    // 0x140bedad0: add r10, r14
    r10 = v6078;

    // 0x140bedae6: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5145;

    // 0x140bedaed: sub r8, rbx
    r8 = t149;

    // 0x140bedafa: add r11, r8
    r11 = t150;

    // 0x140bedb0a: mov r14, r15
    r14 = v5425;

    // 0x140bedb0d: sub r14, rbx
    r14 = t151;

    // 0x140bedb10: add r14, r8
    r14 = t152;

    // 0x140bedb13: mov r13, qword ptr [rbp - 0x80]
    r13 = v4044;

    // 0x140bedb17: imul r11, r13
    r11 = v6126;

    // 0x140bedb1b: sub r14, r11
    r14 = t153;

    // 0x140bedb28: add r8, r14
    r8 = t154;

    // 0x140bedb2b: imul r8, rcx
    r8 = t155;

    // 0x140bedb2f: add r8, r11
    r8 = t156;

    // 0x140bedb32: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5091;

    // 0x140bedb39: sub rdi, rbx
    rdi = t157;

    // 0x140bedb40: add rdi, rbx
    rdi = v6114;

    // 0x140bedb43: lea r11, [r8 + rbx]
    r11 = t158;

    // 0x140bedb47: imul rbx, r12
    rbx = t159;

    // 0x140bedb4b: sub rbx, r8
    rbx = t160;

    // 0x140bedb4e: neg r8
    r8 = t161;

    // 0x140bedb51: imul r8, qword ptr [rbp - 0x18]
    r8 = t162;

    // 0x140bedb56: add r11, r8
    r11 = t163;

    // 0x140bedb59: sub rbx, r8
    rbx = t164;

    // 0x140bedb5c: mov r14, rdx
    r14 = v5247;

    // 0x140bedb63: add rbx, r11
    rbx = v6245;

    // 0x140bedb66: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4598;

    // 0x140bedb6d: or rcx, qword ptr [rbp - 0xe8]
    rcx = t165;

    // 0x140bedb7a: mov r11, r13
    r11 = v6161;

    // 0x140bedb7d: or rcx, qword ptr [rbp - 0xf0]
    rcx = t166;

    // 0x140bedb84: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140bedb88: mov r13, qword ptr [rbp - 0x28]
    r13 = v5395;

    // 0x140bedb95: mov rax, qword ptr [rbp - 0x30]
    rax = v5540;

    // 0x140bedb9e: mov rax, qword ptr [rbp - 0x40]
    rax = v5742;

    // 0x140bedba7: mov rax, qword ptr [rbp - 0x50]
    rax = v5900;

    // 0x140bedbcb: setne al
    rax = t167;

    // 0x140bedbce: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3710;

    // 0x140bedbd5: or sil, byte ptr [rbp - 2]
    rsi = t168;

    // 0x140bedbd9: movzx esi, sil
    rsi = t169;

    // 0x140bedbdf: or al, byte ptr [rbp - 1]
    rax = t167;

    // 0x140bedbe2: movzx eax, al
    rax = t170;

    // 0x140bedbf4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5158;

    // 0x140bedbfb: imul rdx, rcx
    rdx = t171;

    // 0x140bedc03: add rdx, rcx
    rdx = v6449;

    // 0x140bedc1c: mov rdi, r15
    rdi = v5425;

    // 0x140bedc23: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5171;

    // 0x140bedc2a: sub rdx, rcx
    rdx = t172;

    // 0x140bedc37: add rsi, rdx
    rsi = t173;

    // 0x140bedc47: sub rdi, rcx
    rdi = t174;

    // 0x140bedc4a: add rdi, rdx
    rdi = t175;

    // 0x140bedc4d: imul rsi, r11
    rsi = v6500;

    // 0x140bedc51: sub rdi, rsi
    rdi = t176;

    // 0x140bedc5e: add rdx, rdi
    rdx = t177;

    // 0x140bedc61: mov r10, qword ptr [rbp - 0x78]
    r10 = v4092;

    // 0x140bedc65: imul rdx, r10
    rdx = t178;

    // 0x140bedc69: add rdx, rsi
    rdx = t179;

    // 0x140bedc6c: lea rsi, [rdx + rcx]
    rsi = t180;

    // 0x140bedc70: imul rcx, rax
    rcx = t181;

    // 0x140bedc74: sub rcx, rdx
    rcx = t182;

    // 0x140bedc77: neg rdx
    rdx = t183;

    // 0x140bedc7a: imul rdx, qword ptr [rbp - 0x18]
    rdx = t184;

    // 0x140bedc7f: add rsi, rdx
    rsi = t185;

    // 0x140bedc82: sub rcx, rdx
    rcx = t186;

    // 0x140bedc89: add rcx, rsi
    rcx = v6595;

    // 0x140bedca1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4266;

    // 0x140bedca8: sub rsi, rax
    rsi = t187;

    // 0x140bedcb5: add rdx, rsi
    rdx = t188;

    // 0x140bedcca: add rcx, rdx
    rcx = v6669;

    // 0x140bedcdf: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5119;

    // 0x140bedce9: imul rax, r11
    rax = v6700;

    // 0x140bedcf1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4163;

    // 0x140bedcf8: sub rcx, rsi
    rcx = t189;

    // 0x140bedd05: add rdx, rcx
    rdx = t190;

    // 0x140bedd15: mov r8, qword ptr [rbp - 0x70]
    r8 = v5078;

    // 0x140bedd23: imul rdx, r10
    rdx = t191;

    // 0x140bedd27: sub rdi, rdx
    rdi = t192;

    // 0x140bedd34: add r8, rdi
    r8 = t193;

    // 0x140bedd37: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5303;

    // 0x140bedd3e: mov r9, qword ptr [rbp - 0x48]
    r9 = v5662;

    // 0x140bedd42: imul r8, r9
    r8 = t194;

    // 0x140bedd46: sub rdi, rdx
    rdi = t195;

    // 0x140bedd49: sub rdi, r8
    rdi = t196;

    // 0x140bedd56: add rsi, rdi
    rsi = t197;

    // 0x140bedd5c: add rax, rdx
    rax = t198;

    // 0x140bedd5f: add rax, r8
    rax = t199;

    // 0x140bedd66: add rax, rsi
    rax = v6843;

    // 0x140bedd73: add rax, rdx
    rax = t200;

    // 0x140bedd76: add rax, 0x1fcd8
    rax = t201;

    // 0x140bedd8e: add rax, qword ptr [rbp - 0x100]
    rax = t202;

    // 0x140bedd95: imul rax, qword ptr [rbp - 0x88]
    rax = t203;

    // 0x140bedda0: add rcx, rax
    rcx = t204;

    // 0x140beddb5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3671;

    // 0x140beddd8: lea rdx, [rcx + rdi]
    rdx = v6947;

    // 0x140bedddc: imul rdx, r11
    rdx = v6949;

    // 0x140beddf0: imul rsi, r10
    rsi = t205;

    // 0x140beddf4: sub rcx, rsi
    rcx = t206;

    // 0x140bede01: add r8, rcx
    r8 = t207;

    // 0x140bede04: imul r8, r9
    r8 = t208;

    // 0x140bede08: sub rcx, r8
    rcx = t209;

    // 0x140bede15: add r9, rcx
    r9 = t210;

    // 0x140bede18: imul r9, qword ptr [rbp - 0x60]
    r9 = v7009;

    // 0x140bede1d: sub rcx, r9
    rcx = t211;

    // 0x140bede20: add rcx, rdi
    rcx = t212;

    // 0x140bede27: add rax, rbx
    rax = v6698;

    // 0x140bede2d: add rax, rsi
    rax = t213;

    // 0x140bede30: add rax, r8
    rax = t214;

    // 0x140bede33: add rax, r9
    rax = t215;

    // 0x140bede36: add rax, rcx
    rax = v7073;

    // 0x140bede43: add rcx, rax
    rcx = t216;

    // 0x140bede46: add rcx, r13
    rcx = t217;

    // 0x140bede50: pop rbp
    rbp = v2057;

    // 0x14049f929: mov rsp, r12
    rsp = v6302;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6211;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6328;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6341;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6354;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5982;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6098;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6267;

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
    rbx = v6459;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6615;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049f939: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x140457daf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423610b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423610c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bed02a: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bed03d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140bed05e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ee8ce0a17d0d0df;

    // 0x140bed071: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ee8ce0a17d0d0e0;

    // 0x140bed07a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2840;

    // 0x140bed0c2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x140bed11f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed126: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed15b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed162: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed173: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed17e: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bed1b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x8f;
    *(uint8_t*)0x7fff001fed9e = 0x23;
    *(uint8_t*)0x7fff001fed9d = 0x8b;
    *(uint8_t*)0x7fff001fed9c = 0x8c;
    *(uint8_t*)0x7fff001fed9b = 0xb5;
    *(uint8_t*)0x7fff001fed9a = 0x48;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v3312;

    // 0x140bed2db: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x95812ab35ff04ccd;

    // 0x140bed2e8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3671;

    // 0x140bed2ff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4781b360d96363cf;

    // 0x140bed305: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3710;

    // 0x140bed318: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4781b360d96363d0;

    // 0x140bed31e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140bed3e4: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t302;
    *(uint8_t*)0x7fff001fede6 = t303;
    *(uint8_t*)0x7fff001fede5 = t304;
    *(uint8_t*)0x7fff001fede4 = t305;
    *(uint8_t*)0x7fff001fede3 = t306;
    *(uint8_t*)0x7fff001fede2 = t307;
    *(uint8_t*)0x7fff001fede1 = t308;
    *(uint64_t*)0x7fff001fede0 = v3870;

    // 0x140bed426: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4044;

    // 0x140bed446: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t309;
    *(uint8_t*)0x7fff001fee2e = t309;

    // 0x140bed44a: and ecx, edx
    *(bytes<0>*)<sym> = t310;

    // 0x140bed44f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v4092;

    // 0x140bed482: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t318;
    *(uint8_t*)0x7fff001fed26 = t319;
    *(uint8_t*)0x7fff001fed25 = t320;
    *(uint8_t*)0x7fff001fed24 = t321;
    *(uint8_t*)0x7fff001fed23 = t322;
    *(uint8_t*)0x7fff001fed22 = t323;
    *(uint8_t*)0x7fff001fed21 = t324;
    *(uint64_t*)0x7fff001fed20 = v4163;

    // 0x140bed4ad: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3751a9b113b6dd6b;

    // 0x140bed4b0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140bed4be: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3751a9b113b6dd6c;

    // 0x140bed4c4: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xb0;
    *(uint8_t*)0x7fff001fedde = 0x53;
    *(uint8_t*)0x7fff001feddd = 0x28;
    *(uint8_t*)0x7fff001feddc = 0x7d;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0xf3;
    *(uint8_t*)0x7fff001fedd9 = 0x8b;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x140bed569: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t325;
    *(uint8_t*)0x7fff001fed46 = t326;
    *(uint8_t*)0x7fff001fed45 = t327;
    *(uint8_t*)0x7fff001fed44 = t328;
    *(uint8_t*)0x7fff001fed43 = t329;
    *(uint8_t*)0x7fff001fed42 = t330;
    *(uint8_t*)0x7fff001fed41 = t331;
    *(uint64_t*)0x7fff001fed40 = v4415;

    // 0x140bed587: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t332;
    *(uint8_t*)0x7fff001fed4e = t333;
    *(uint8_t*)0x7fff001fed4d = t334;
    *(uint8_t*)0x7fff001fed4c = t335;
    *(uint8_t*)0x7fff001fed4b = t336;
    *(uint8_t*)0x7fff001fed4a = t337;
    *(uint8_t*)0x7fff001fed49 = t338;
    *(uint64_t*)0x7fff001fed48 = v4455;

    // 0x140bed5a3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4492;

    // 0x140bed5be: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v4266;

    // 0x140bed5f9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t346;
    *(uint8_t*)0x7fff001fed56 = t347;
    *(uint8_t*)0x7fff001fed55 = t348;
    *(uint8_t*)0x7fff001fed54 = t349;
    *(uint8_t*)0x7fff001fed53 = t350;
    *(uint8_t*)0x7fff001fed52 = t351;
    *(uint8_t*)0x7fff001fed51 = t352;
    *(uint64_t*)0x7fff001fed50 = v4598;

    // 0x140bed60a: movzx ecx, bl
    *(bytes<0>*)<sym> = t353;
    *(bytes<0>*)<sym> = t354;

    // 0x140bed60d: and r12d, ecx
    *(bytes<0>*)<sym> = t355;

    // 0x140bed610: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t356;
    *(uint8_t*)0x7fff001fedae = t357;
    *(uint8_t*)0x7fff001fedad = t358;
    *(uint8_t*)0x7fff001fedac = t359;
    *(uint8_t*)0x7fff001fedab = t360;
    *(uint8_t*)0x7fff001fedaa = t361;
    *(uint8_t*)0x7fff001feda9 = t362;
    *(uint64_t*)0x7fff001feda8 = v4625;

    // 0x140bed646: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v4694;

    // 0x140bed653: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v4252;

    // 0x140bed65d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v4505;

    // 0x140bed719: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t384;
    *(uint8_t*)0x7fff001fee0e = t385;
    *(uint8_t*)0x7fff001fee0d = t386;
    *(uint8_t*)0x7fff001fee0c = t387;
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint64_t*)0x7fff001fee08 = v4949;

    // 0x140bed741: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4997;

    // 0x140bed760: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4764;

    // 0x140bed786: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xc1;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0xe9;
    *(uint8_t*)0x7fff001fedc4 = 0xc1;
    *(uint8_t*)0x7fff001fedc3 = 0xe8;
    *(uint8_t*)0x7fff001fedc2 = 0xf8;
    *(uint8_t*)0x7fff001fedc1 = 0xa4;
    *(uint64_t*)0x7fff001fedc0 = v5078;

    // 0x140bed78e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t391;
    *(uint8_t*)0x7fff001fed76 = t392;
    *(uint8_t*)0x7fff001fed75 = t393;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint8_t*)0x7fff001fed73 = t395;
    *(uint8_t*)0x7fff001fed72 = t396;
    *(uint8_t*)0x7fff001fed71 = t397;
    *(uint64_t*)0x7fff001fed70 = v5091;

    // 0x140bed79d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5106;

    // 0x140bed7a8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v5119;

    // 0x140bed7b6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v5132;

    // 0x140bed7c4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t405;
    *(uint8_t*)0x7fff001fed7e = t406;
    *(uint8_t*)0x7fff001fed7d = t407;
    *(uint8_t*)0x7fff001fed7c = t408;
    *(uint8_t*)0x7fff001fed7b = t409;
    *(uint8_t*)0x7fff001fed7a = t410;
    *(uint8_t*)0x7fff001fed79 = t411;
    *(uint64_t*)0x7fff001fed78 = v5145;

    // 0x140bed7d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t412;
    *(uint8_t*)0x7fff001fed6e = t413;
    *(uint8_t*)0x7fff001fed6d = t414;
    *(uint8_t*)0x7fff001fed6c = t415;
    *(uint8_t*)0x7fff001fed6b = t416;
    *(uint8_t*)0x7fff001fed6a = t417;
    *(uint8_t*)0x7fff001fed69 = t418;
    *(uint64_t*)0x7fff001fed68 = v5158;

    // 0x140bed7e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t419;
    *(uint8_t*)0x7fff001fed66 = t420;
    *(uint8_t*)0x7fff001fed65 = t421;
    *(uint8_t*)0x7fff001fed64 = t422;
    *(uint8_t*)0x7fff001fed63 = t423;
    *(uint8_t*)0x7fff001fed62 = t424;
    *(uint8_t*)0x7fff001fed61 = t425;
    *(uint64_t*)0x7fff001fed60 = v5171;

    // 0x140bed7f9: mov qword ptr [r15 + r12], rcx
    *(uint8_t*)0x7fff001ff00f = 0x8f;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x8b;
    *(uint8_t*)0x7fff001ff00c = 0x8c;
    *(uint8_t*)0x7fff001ff00b = 0xb5;
    *(uint8_t*)0x7fff001ff00a = 0x48;
    *(uint8_t*)0x7fff001ff009 = 0x3f;
    *(uint64_t*)0x7fff001ff008 = v5184;

    // 0x140bed816: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x28e682cdba973c10;

    // 0x140bed84e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x87;
    *(uint8_t*)0x7fff001fedfe = 0xfd;
    *(uint8_t*)0x7fff001fedfd = 0xc5;
    *(uint8_t*)0x7fff001fedfc = 0x26;
    *(uint8_t*)0x7fff001fedfb = 0xa5;
    *(uint8_t*)0x7fff001fedfa = 0xec;
    *(uint8_t*)0x7fff001fedf9 = 0x65;
    *(uint64_t*)0x7fff001fedf8 = v5303;

    // 0x140bed88f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t426;
    *(uint8_t*)0x7fff001fee0e = t427;
    *(uint8_t*)0x7fff001fee0d = t428;
    *(uint8_t*)0x7fff001fee0c = t429;
    *(uint8_t*)0x7fff001fee0b = t430;
    *(uint8_t*)0x7fff001fee0a = t431;
    *(uint8_t*)0x7fff001fee09 = t432;
    *(uint64_t*)0x7fff001fee08 = v5395;

    // 0x140bed8eb: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0xc2;

    // 0x140bed8f4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5518;

    // 0x140bed8ff: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v5540;

    // 0x140bed97b: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t433;
    *(uint8_t*)0x7fff001fedee = t434;
    *(uint8_t*)0x7fff001feded = t435;
    *(uint8_t*)0x7fff001fedec = t436;
    *(uint8_t*)0x7fff001fedeb = t437;
    *(uint8_t*)0x7fff001fedea = t438;
    *(uint8_t*)0x7fff001fede9 = t439;
    *(uint64_t*)0x7fff001fede8 = v5662;

    // 0x140bed990: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v5684;

    // 0x140bed9a1: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t447;
    *(uint8_t*)0x7fff001fedf6 = t448;
    *(uint8_t*)0x7fff001fedf5 = t449;
    *(uint8_t*)0x7fff001fedf4 = t450;
    *(uint8_t*)0x7fff001fedf3 = t451;
    *(uint8_t*)0x7fff001fedf2 = t452;
    *(uint8_t*)0x7fff001fedf1 = t453;
    *(uint64_t*)0x7fff001fedf0 = v5742;

    // 0x140beda21: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t454;
    *(uint8_t*)0x7fff001fede6 = t455;
    *(uint8_t*)0x7fff001fede5 = t456;
    *(uint8_t*)0x7fff001fede4 = t457;
    *(uint8_t*)0x7fff001fede3 = t458;
    *(uint8_t*)0x7fff001fede2 = t459;
    *(uint8_t*)0x7fff001fede1 = t460;
    *(uint64_t*)0x7fff001fede0 = v5900;

    // 0x140bedb8c: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t461;
    *(uint8_t*)0x7fff001fee46 = t462;
    *(uint8_t*)0x7fff001fee45 = t463;
    *(uint8_t*)0x7fff001fee44 = t464;
    *(uint8_t*)0x7fff001fee43 = t465;
    *(uint8_t*)0x7fff001fee42 = t466;
    *(uint8_t*)0x7fff001fee41 = t467;
    *(uint64_t*)0x7fff001fee40 = v6304;

    // 0x140bedb90: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v6211;

    // 0x140bedb99: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6328;

    // 0x140bedba2: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t475;
    *(uint8_t*)0x7fff001fee8e = t476;
    *(uint8_t*)0x7fff001fee8d = t477;
    *(uint8_t*)0x7fff001fee8c = t478;
    *(uint8_t*)0x7fff001fee8b = t479;
    *(uint8_t*)0x7fff001fee8a = t480;
    *(uint8_t*)0x7fff001fee89 = t481;
    *(uint64_t*)0x7fff001fee88 = v6341;

    // 0x140bedbab: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
    *(uint64_t*)0x7fff001feec8 = v6354;

    // 0x140bedbb3: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v5982;

    // 0x140bedbbb: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x8f;
    *(uint8_t*)0x7fff001fef36 = 0x23;
    *(uint8_t*)0x7fff001fef35 = 0x8b;
    *(uint8_t*)0x7fff001fef34 = 0x8c;
    *(uint8_t*)0x7fff001fef33 = 0xb5;
    *(uint8_t*)0x7fff001fef32 = 0x48;
    *(uint8_t*)0x7fff001fef31 = 0x3f;
    *(uint64_t*)0x7fff001fef30 = v6098;

    // 0x140bedbc3: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
    *(uint64_t*)0x7fff001fef40 = v6267;

    // 0x140bedbd9: movzx esi, sil
    *(bytes<0>*)<sym> = t309;
    *(bytes<0>*)<sym> = t496;

    // 0x140bedbe2: movzx eax, al
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x140bedc06: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t499;
    *(uint8_t*)0x7fff001fef96 = t500;
    *(uint8_t*)0x7fff001fef95 = t501;
    *(uint8_t*)0x7fff001fef94 = t502;
    *(uint8_t*)0x7fff001fef93 = t503;
    *(uint8_t*)0x7fff001fef92 = t504;
    *(uint8_t*)0x7fff001fef91 = t505;
    *(uint64_t*)0x7fff001fef90 = v6459;

    // 0x140bedc8c: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t506;
    *(uint8_t*)0x7fff001fef9e = t507;
    *(uint8_t*)0x7fff001fef9d = t508;
    *(uint8_t*)0x7fff001fef9c = t509;
    *(uint8_t*)0x7fff001fef9b = t510;
    *(uint8_t*)0x7fff001fef9a = t511;
    *(uint8_t*)0x7fff001fef99 = t512;
    *(uint64_t*)0x7fff001fef98 = v6615;

    // 0x140bedccd: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x10;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6677;

    // 0x140bedd7c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t513;
    *(uint8_t*)0x7fff001fefde = t514;
    *(uint8_t*)0x7fff001fefdd = t515;
    *(uint8_t*)0x7fff001fefdc = t516;
    *(uint8_t*)0x7fff001fefdb = t517;
    *(uint8_t*)0x7fff001fefda = t518;
    *(uint8_t*)0x7fff001fefd9 = t519;
    *(uint64_t*)0x7fff001fefd8 = v6873;

    // 0x140bedda3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t520;
    *(uint8_t*)0x7fff001fefe6 = t521;
    *(uint8_t*)0x7fff001fefe5 = t522;
    *(uint8_t*)0x7fff001fefe4 = t523;
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint64_t*)0x7fff001fefe0 = v6914;

    // 0x14049f92c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14049f931;

    // 0x14049f939: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14049f93d;

    // 0x8f238b8cb5485715: add byte ptr [rax], al
    *(uint8_t*)0x8f238b8cb5483f19 = 0xe7;
```
