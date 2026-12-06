# Devirtualized pseudocode — chain driver_140409dd5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409dd5` |
| seed | `0xa54bc9c6fb8497fb` |
| insns_emulated | `3730` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14025ddbdd605468` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1029 |
| raw mem_writes | 6291 |
| stmts after lifting | 2220 |
| constant-only writes before fold | 1152 |
| constant-only writes after fold  | 1152 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 610 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xae3881826c1735b8
   rcx = 0xc751d4d7c124298d
   rdx = 0x14025ddbdd604028
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x14025ddbdd60546a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3237)
    t2 = (v3249 - v3245)
    t3 = (v3270 + v3251)
    t4 = (v3272 - v3230)
    t5 = (v3280 * v3238)
    t6 = (v3251 + v2927)
    t7 = (v3292 - v3230)
    t8 = (v3309 - v3288)
    t9 = (v3230 + v3245)
   t10 = (v3354 ^ v3352)
   t11 = (v3356 * v3352)
   t12 = (v3367 >> 0x3c)
   t13 = (v3393 >> 0xc)
   t14 = zext<?>(v3404)
   t15 = (v3397 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t16 = (v3329 + v3288)
   t17 = (v3414 + v3325)
   t18 = (v3407 ^ v3363)
   t19 = (v3441 * v3352)
   t20 = (v3454 ^ v3452)
   t21 = (v3456 * v3452)
   t22 = (v3467 >> 0x3c)
   t23 = (v3476 >> 0xc)
   t24 = zext<?>(v3487)
   t25 = (v3480 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t26 = (v3490 ^ v3463)
   t27 = (v3497 * v3452)
   t28 = (v3448 ^ v3504)
   t29 = (v3515 + v3508)
   t30 = (v3527 ^ v3525)
   t31 = (v3529 * v3525)
   t32 = (v3540 >> 0x3c)
   t33 = (v3549 >> 0xc)
   t34 = zext<?>(v3560)
   t35 = (v3553 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t36 = (v3563 ^ v3536)
   t37 = (v3570 * v3525)
   t38 = (v3577 ^ v3504)
   t39 = (v3588 ^ v3581)
   t40 = (v3599 ^ v3597)
   t41 = (v3601 * v3597)
   t42 = (v3612 >> 0x3c)
   t43 = (v3621 >> 0xc)
   t44 = zext<?>(v3632)
   t45 = (v3625 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t46 = (v3635 ^ v3608)
   t47 = (v3642 * v3597)
   t48 = (v3649 ^ v3504)
   t49 = (v3660 ^ v3653)
   t50 = (v3662 | v3590)
   t51 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t52 = (v3337 ^ v3709)
   t53 = (v3711 * v3709)
   t54 = (v3722 >> 0x3c)
   t55 = (v3731 >> 0xc)
   t56 = zext<?>(v3742)
   t57 = (v3735 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t58 = (v3745 ^ v3718)
   t59 = (v3752 * v3709)
   t60 = (v3759 ^ v3504)
   t61 = concat(0x0, ((v3785 == 1) ? 0x1 : 0x0))
   t62 = (v3793 ^ v3791)
   t63 = (v3795 * v3791)
   t64 = (v3806 >> 0x3c)
   t65 = (v3832 >> 0x20)
   t66 = zext<?>(v3843)
   t67 = (v3836 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t68 = zext<?>(v3853)
   t69 = (v3874 ^ v3872)
   t70 = (v3876 * v3872)
   t71 = (v3887 >> 0x3c)
   t72 = (v3896 >> 0x20)
   t73 = zext<?>(v3907)
   t74 = (v3900 >> (zext<64>(extract<7:0>(v3889)) & 0x3f))
   t75 = (v3846 ^ v3802)
   t76 = (v3917 * v3791)
   t77 = (v3910 ^ v3883)
   t78 = (v3928 * v3872)
   t79 = (v3935 ^ v3924)
   t80 = (v3948 ^ v3946)
   t81 = (v3950 * v3946)
   t82 = (v3961 >> 0x3c)
   t83 = (v3970 >> 0x20)
   t84 = zext<?>(v3981)
   t85 = (v3974 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t86 = (v3991 ^ v3939)
   t87 = (v3984 ^ v3957)
   t88 = (v4000 * v3946)
   t89 = (v4007 ^ v3924)
   t90 = (v4018 ^ v4011)
   t91 = (v3517 * v3854)
   t92 = (v4051 - v4027)
   t93 = (v4053 + 0x4251f)
   t94 = (v4020 | v3993)
   t95 = concat(extract<63:8>(v3939), ((v4078 == 1) ? 0x1 : 0x0))
   t96 = (v4084 ^ v4082)
   t97 = (v4086 * v4082)
   t98 = (v4097 >> 0x3c)
   t99 = (v4106 >> 0x20)
  t100 = zext<?>(v4117)
  t101 = (v4110 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
  t102 = (v4120 ^ v4093)
  t103 = (v4127 * v4082)
  t104 = concat(0x0, (0x1 & ((v4078 == 1) ? 0x1 : 0x0)))
  t105 = (v4134 ^ v3924)
  t106 = concat(0x0, ((v4160 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4167)
  t108 = zext<?>(v4170)
  t109 = (v4193 ^ v4191)
  t110 = (v4195 * v4191)
  t111 = (v4206 >> 0x3c)
  t112 = (v4215 >> 0x20)
  t113 = zext<?>(v4226)
  t114 = (v4219 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
  t115 = (v4229 ^ v4202)
  t116 = (v4236 * v4191)
  t117 = (v4243 ^ v3924)
  t118 = (v4069 + v4027)
  t119 = (v4247 - v4254)
  t120 = (v4270 + v4262)
  t121 = (v4272 * v4178)
  t122 = (v4280 + v4254)
  t123 = (v4540 - v4292)
  t124 = (v4765 - v4292)
  t125 = (v4799 + v4780)
  t126 = (v5056 - v5048)
  t127 = (v5279 - v5046)
  t128 = (v5313 + v5305)
  t129 = (v5048 + v5325)
  t130 = (v5354 + v5346)
  t131 = zext<?>(v5387)
  t132 = zext<?>(v5390)
  t133 = zext<?>(v5398)
  t134 = (v3789 + v5407)
  t135 = (v5409 - v5399)
  t136 = (v5411 & v5421)
  t137 = (v5430 >> 0x22)
  t138 = (v5439 >> 0x21)
  t139 = zext<?>(v5448)
  t140 = zext<?>(v5464)
  t141 = (v5413 & v5421)
  t142 = zext<?>(v5488)
  t143 = zext<?>(v5497)
  t144 = (v5498 << 0x22)
  t145 = (v5506 | v5473)
  t146 = (v5520 - v5513)
  t147 = (v5541 * v5522)
  t148 = (v5513 + v5543)
  t149 = zext<?>(v5555)
  t150 = zext<?>(v5558)
  t151 = zext<?>(v5566)
  t152 = zext<?>(v5577)
  t153 = zext<?>(v5582)
  t154 = zext<?>(v5590)
  t155 = zext<?>(v5599)
  t156 = zext<?>(v5602)
  t157 = zext<?>(v5611)
  t158 = (v5619 >> 0x16)
  t159 = (v5628 >> 0x15)
  t160 = zext<?>(v5637)
  t161 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((~(v5671) & ~(v5675)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5679)
  t164 = zext<?>(v5690)
  t165 = zext<?>(v5695)
  t166 = zext<?>(v5703)
  t167 = zext<?>(v5712)
  t168 = zext<?>(v5721)
  t169 = (v5713 << 0x16)
  t170 = (v5612 | v5729)
  t171 = (v5743 >> 0x2c)
  t172 = (v5752 >> 0x2b)
  t173 = zext<?>(v5761)
  t174 = concat(0x0, ((v5778 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((v5798 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v5802)
  t177 = zext<?>(v5810)
  t178 = concat(0x0, (((~(v5827) & ~(v5831)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5835)
  t180 = zext<?>(v5844)
  t181 = concat(0x0, ((v5865 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5869)
  t183 = zext<?>(v5877)
  t184 = zext<?>(v5885)
  t185 = zext<?>(v5893)
  t186 = zext<?>(v5902)
  t187 = (v5911 & v5736)
  t188 = zext<?>(v5920)
  t189 = (v5921 << 0x2c)
  t190 = (v5913 | v5929)
  t191 = (v5943 - v5543)
  t192 = (v5936 - v5547)
  t193 = (v5945 - v5961)
  t194 = (v5992 * v5974)
  t195 = (v5547 + v5961)
  t196 = (v6015 + v6011)
  t197 = zext<?>(v6027)
  t198 = zext<?>(v6030)
  t199 = zext<?>(v6038)
  t200 = zext<?>(v6041)
  t201 = zext<?>(v6049)
  t202 = zext<?>(v6058)
  t203 = zext<?>(v6061)
  t204 = zext<?>(v6069)
  t205 = zext<?>(v6078)
  t206 = zext<?>(v6081)
  t207 = zext<?>(v6090)
  t208 = (v6098 >> 0x1a)
  t209 = zext<?>(v6107)
  t210 = zext<?>(v6110)
  t211 = (v6118 >> 0x19)
  t212 = zext<?>(v6127)
  t213 = concat(0x0, (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6160)
  t215 = zext<?>(v6171)
  t216 = zext<?>(v6180)
  t217 = (v6181 << 0x1a)
  t218 = (v6091 | v6191)
  t219 = zext<?>(v6207)
  t220 = (v6215 >> 0x34)
  t221 = (v3789 >> 0x33)
  t222 = zext<?>(v6231)
  t223 = zext<?>(v6239)
  t224 = concat(0x0, (((~(v6256) & ~(v6260)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6264)
  t226 = zext<?>(v6273)
  t227 = concat(0x0, ((v6294 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6298)
  t229 = zext<?>(v6306)
  t230 = zext<?>(v6314)
  t231 = concat(extract<63:16>(v6217), (extract<15:0>(v6217) + zext<?>(v6325)))
  t232 = zext<?>(v6339)
  t233 = zext<?>(v6348)
  t234 = (v6349 << 0x34)
  t235 = (v6198 & v6364)
  t236 = (v6366 | v6357)
  t237 = (v6373 - v5547)
  t238 = (v6380 - v5961)
  t239 = (v6388 - v6011)
  t240 = (v6404 - v6011)
  t241 = (v6731 | v4033)
  t242 = (v6749 | v4171)
  t243 = (v6776 - v6724)
  t244 = (v6778 * v6767)
  t245 = (v7355 - v6786)
  t246 = (v7377 + v6724)
  t247 = (v7451 - v7453)
  t248 = (v7463 + v7453)
  t249 = (v7574 - v7581)
  t250 = (v7645 - v7647)
  t251 = (v6906 - v7700)
  t252 = (v7708 + v7716)
  t253 = (v7718 * v3854)
  t254 = (v7724 - v7700)
  t255 = (v7726 + v7716)
  t256 = (v7716 - v7720)
  t257 = (v7726 + v7736)
  t258 = (v7708 + v7736)
  t259 = (v7756 - v7752)
  t260 = (v7764 * v5974)
  t261 = (v7798 + v7736)
  t262 = (v7806 - v7752)
  t263 = (v7814 - v7772)
  t264 = (v7836 | v6749)
  t265 = (v7843 * v7734)
  t266 = (v7850 + v7856)
  t267 = (v7720 + v7856)
  t268 = (v7883 + v7752)
  t269 = (v7891 + v7772)
  t270 = (v6733 | v7834)
  t271 = (v7978 * v7971)
  t272 = (v7971 * v7984)
  t273 = (v7990 + v7986)
  t274 = (v8012 + v8004)
  t275 = (v8034 + v8026)
  t276 = (v8056 + v8048)
  t277 = (v7980 + v3140)
  t278 = (v8110 + v8102)
  t279 = (v8112 + v5368)
  t280 = (v8270 * v8268)
  t281 = (v8276 >> 0x20)
  t282 = (v8285 >> 0x3c)
  t283 = (v8278 >> (zext<64>(extract<7:0>(v8287)) & 0x3f))
  t284 = (v8294 ^ v8272)
  t285 = (v8301 * v8268)
  t286 = (v8308 ^ v8266)
  t287 = concat(extract<63:8>(v8206), 0x0)
  t288 = (v8323 * v8312)
  t289 = (v8329 ^ v8266)
  t290 = (v8331 ^ v8325)
  t291 = (v8345 * v8312)
  t292 = (v8351 - v8347)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2403)
  t357 = extract<55:48>(v2403)
  t358 = extract<47:40>(v2403)
  t359 = extract<39:32>(v2403)
  t360 = extract<31:24>(v2403)
  t361 = extract<23:16>(v2403)
  t362 = extract<15:8>(v2403)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2049)
  t371 = extract<55:48>(v2049)
  t372 = extract<47:40>(v2049)
  t373 = extract<39:32>(v2049)
  t374 = extract<31:24>(v2049)
  t375 = extract<23:16>(v2049)
  t376 = extract<15:8>(v2049)
  t377 = extract<63:56>(v3179)
  t378 = extract<55:48>(v3179)
  t379 = extract<47:40>(v3179)
  t380 = extract<39:32>(v3179)
  t381 = extract<31:24>(v3179)
  t382 = extract<23:16>(v3179)
  t383 = extract<15:8>(v3179)
  t384 = (extract<31:0>(v3179) >> 0x1f)
  t385 = extract<63:56>(v3245)
  t386 = extract<55:48>(v3245)
  t387 = extract<47:40>(v3245)
  t388 = extract<39:32>(v3245)
  t389 = extract<31:24>(v3245)
  t390 = extract<23:16>(v3245)
  t391 = extract<15:8>(v3245)
  t392 = extract<31:0>(v3369)
  t393 = extract<63:56>(v3422)
  t394 = extract<55:48>(v3422)
  t395 = extract<47:40>(v3422)
  t396 = extract<39:32>(v3422)
  t397 = extract<31:24>(v3422)
  t398 = extract<23:16>(v3422)
  t399 = extract<15:8>(v3422)
  t400 = extract<31:0>(v3469)
  t401 = extract<31:0>(v3542)
  t402 = extract<31:0>(v3614)
  t403 = extract<31:0>(v3724)
  t404 = (v3763 - v3770)
  t405 = extract<31:0>(v3808)
  t406 = (extract<31:0>(v3787) & extract<31:0>(v3707))
  t407 = extract<63:56>(v3854)
  t408 = extract<55:48>(v3854)
  t409 = extract<47:40>(v3854)
  t410 = extract<39:32>(v3854)
  t411 = extract<31:24>(v3853)
  t412 = extract<23:16>(v3853)
  t413 = extract<15:8>(v3853)
  t414 = extract<31:0>(v3889)
  t415 = extract<31:0>(v3963)
  t416 = extract<31:0>(v4099)
  t417 = (v4145 - v4152)
  t418 = (0x1 & ((v4078 == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v4166)
  t420 = (extract<31:0>(v4164) & v4167)
  t421 = extract<63:56>(v4171)
  t422 = extract<55:48>(v4171)
  t423 = extract<47:40>(v4171)
  t424 = extract<39:32>(v4171)
  t425 = extract<31:24>(v4170)
  t426 = extract<23:16>(v4170)
  t427 = extract<15:8>(v4170)
  t428 = extract<31:0>(v4208)
  t429 = extract<63:56>(v4292)
  t430 = extract<55:48>(v4292)
  t431 = extract<47:40>(v4292)
  t432 = extract<39:32>(v4292)
  t433 = extract<31:24>(v4292)
  t434 = extract<23:16>(v4292)
  t435 = extract<15:8>(v4292)
  t436 = extract<63:56>(v5368)
  t437 = extract<55:48>(v5368)
  t438 = extract<47:40>(v5368)
  t439 = extract<39:32>(v5368)
  t440 = extract<31:24>(v5368)
  t441 = extract<23:16>(v5368)
  t442 = extract<15:8>(v5368)
  t443 = extract<31:0>(v3789)
  t444 = (v5387 & 0x234e8065)
  t445 = (v5390 + v5390)
  t446 = (extract<31:0>(v5441) & 0x30c11c35)
  t447 = (v5423 - v5407)
  t448 = (extract<31:0>(v5432) + zext<?>(v5458))
  t449 = (v5423 - v5473)
  t450 = (v5464 - (v5448 + zext<?>(v5482)))
  t451 = (v5488 + 0x18608e1a)
  t452 = extract<63:56>(v5522)
  t453 = extract<55:48>(v5522)
  t454 = extract<47:40>(v5522)
  t455 = extract<39:32>(v5522)
  t456 = extract<31:24>(v5522)
  t457 = extract<23:16>(v5522)
  t458 = extract<15:8>(v5522)
  t459 = (v5555 & 0x14bec0)
  t460 = (v5558 + v5558)
  t461 = extract<31:0>((v3789 + v5575))
  t462 = (v5577 & 0x3fffff)
  t463 = -(v5566)
  t464 = extract<31:0>((v3789 + v5591))
  t465 = (v5599 + 0x34bec0)
  t466 = (v5602 & 0x3fffff)
  t467 = (extract<31:0>(v5630) & 0x1fb3a9)
  t468 = (v5582 - 0x34bec0)
  t469 = (v5611 - v5582)
  t470 = (extract<31:0>(v5621) + extract<31:0>(v5660))
  t471 = extract<31:0>((v5680 + v5688))
  t472 = (v5690 & 0x3fffff)
  t473 = (v5690 - v5637)
  t474 = (v5703 - extract<31:0>(v5677))
  t475 = (0x3fffff & v5712)
  t476 = (extract<31:0>(v5754) & 0xa30c6)
  t477 = (v5695 - 0xfd9d4)
  t478 = (v5679 & 0x3fffff)
  t479 = (extract<31:0>(v5800) & extract<31:0>(v5660))
  t480 = (v5802 | extract<31:0>(v5784))
  t481 = (v5721 - v5695)
  t482 = (v5637 + extract<31:0>(v5677))
  t483 = -(v5835)
  t484 = (v5844 & 0x3fffff)
  t485 = (extract<31:0>(v5867) & extract<31:0>(v5677))
  t486 = (v5869 | extract<31:0>(v5833))
  t487 = (v5877 | v5761)
  t488 = (v5810 + extract<31:0>(v5745))
  t489 = (v5893 - v5885)
  t490 = (v5902 + 0xd1863)
  t491 = extract<63:56>(v5974)
  t492 = extract<55:48>(v5974)
  t493 = extract<47:40>(v5974)
  t494 = extract<39:32>(v5974)
  t495 = extract<63:56>(v5992)
  t496 = extract<55:48>(v5992)
  t497 = extract<47:40>(v5992)
  t498 = extract<39:32>(v5992)
  t499 = extract<31:24>(v5992)
  t500 = extract<23:16>(v5992)
  t501 = extract<15:8>(v5992)
  t502 = (v6027 & 0x3ffffff)
  t503 = (v6038 & 0x1f42014)
  t504 = (v6041 + v6041)
  t505 = extract<31:0>((0x3f42014 + v3789))
  t506 = (v6058 & 0x3ffffff)
  t507 = -(v6049)
  t508 = extract<31:0>((v3789 + v6070))
  t509 = (v6078 + 0x3f42014)
  t510 = (v6081 & 0x3ffffff)
  t511 = extract<31:0>(v6100)
  t512 = (v6107 & 0x3ffffff)
  t513 = (extract<31:0>(v6120) & 0x3fd4e4b)
  t514 = (v6090 - v6061)
  t515 = (v6061 - v6030)
  t516 = ((extract<31:0>(v6100) + 0x3fea725) + zext<?>(v6154))
  t517 = (v6160 - v6127)
  t518 = (v6171 - extract<31:0>(v6150))
  t519 = (v6180 & 0x3ffffff)
  t520 = (extract<31:0>(v6224) & 0x641)
  t521 = (v6160 & 0x3ffffff)
  t522 = (v6207 - v6239)
  t523 = (v6127 + extract<31:0>(v6150))
  t524 = -(v6264)
  t525 = (v6273 & 0x3ffffff)
  t526 = (extract<31:0>(v6296) & extract<31:0>(v6150))
  t527 = (v6298 | extract<31:0>(v6262))
  t528 = (v6306 + v6231)
  t529 = (v6239 - v6110)
  t530 = (extract<31:0>(v6331) - v6314)
  t531 = (v6339 + 0xb20)
  t532 = extract<63:56>(v6466)
  t533 = extract<55:48>(v6466)
  t534 = extract<47:40>(v6466)
  t535 = extract<39:32>(v6466)
  t536 = extract<31:24>(v6466)
  t537 = extract<23:16>(v6466)
  t538 = extract<15:8>(v6466)
  t539 = extract<63:56>(v6749)
  t540 = extract<55:48>(v6749)
  t541 = extract<47:40>(v6749)
  t542 = extract<39:32>(v6749)
  t543 = extract<31:24>(v6749)
  t544 = extract<23:16>(v6749)
  t545 = extract<15:8>(v6749)
  t546 = extract<63:56>(v6880)
  t547 = extract<55:48>(v6880)
  t548 = extract<47:40>(v6880)
  t549 = extract<39:32>(v6880)
  t550 = extract<31:24>(v6880)
  t551 = extract<23:16>(v6880)
  t552 = extract<15:8>(v6880)
  t553 = extract<63:56>(v6893)
  t554 = extract<55:48>(v6893)
  t555 = extract<47:40>(v6893)
  t556 = extract<39:32>(v6893)
  t557 = extract<31:24>(v6893)
  t558 = extract<23:16>(v6893)
  t559 = extract<15:8>(v6893)
  t560 = extract<63:56>(v7224)
  t561 = extract<55:48>(v7224)
  t562 = extract<47:40>(v7224)
  t563 = extract<39:32>(v7224)
  t564 = extract<31:24>(v7224)
  t565 = extract<23:16>(v7224)
  t566 = extract<15:8>(v7224)
  t567 = extract<63:56>(v7239)
  t568 = extract<55:48>(v7239)
  t569 = extract<47:40>(v7239)
  t570 = extract<39:32>(v7239)
  t571 = extract<31:24>(v7239)
  t572 = extract<23:16>(v7239)
  t573 = extract<15:8>(v7239)
  t574 = extract<63:56>(v7385)
  t575 = extract<55:48>(v7385)
  t576 = extract<47:40>(v7385)
  t577 = extract<39:32>(v7385)
  t578 = extract<31:24>(v7385)
  t579 = extract<23:16>(v7385)
  t580 = extract<15:8>(v7385)
  t581 = extract<63:56>(v7595)
  t582 = extract<55:48>(v7595)
  t583 = extract<47:40>(v7595)
  t584 = extract<39:32>(v7595)
  t585 = extract<31:24>(v7595)
  t586 = extract<23:16>(v7595)
  t587 = extract<15:8>(v7595)
  t588 = extract<63:56>(v7661)
  t589 = extract<55:48>(v7661)
  t590 = extract<47:40>(v7661)
  t591 = extract<39:32>(v7661)
  t592 = extract<31:24>(v7661)
  t593 = extract<23:16>(v7661)
  t594 = extract<15:8>(v7661)
  t595 = extract<63:56>(v7467)
  t596 = extract<55:48>(v7467)
  t597 = extract<47:40>(v7467)
  t598 = extract<39:32>(v7467)
  t599 = extract<31:24>(v7467)
  t600 = extract<23:16>(v7467)
  t601 = extract<15:8>(v7467)
  t602 = extract<63:56>(v7864)
  t603 = extract<55:48>(v7864)
  t604 = extract<47:40>(v7864)
  t605 = extract<39:32>(v7864)
  t606 = extract<31:24>(v7864)
  t607 = extract<23:16>(v7864)
  t608 = extract<15:8>(v7864)
  t609 = extract<63:56>(v7907)
  t610 = extract<55:48>(v7907)
  t611 = extract<47:40>(v7907)
  t612 = extract<39:32>(v7907)
  t613 = extract<31:24>(v7907)
  t614 = extract<23:16>(v7907)
  t615 = extract<15:8>(v7907)
  t616 = extract<63:56>(v8176)
  t617 = extract<55:48>(v8176)
  t618 = extract<47:40>(v8176)
  t619 = extract<39:32>(v8176)
  t620 = extract<31:24>(v8176)
  t621 = extract<23:16>(v8176)
  t622 = extract<15:8>(v8176)
  t623 = extract<63:56>(v8206)
  t624 = extract<55:48>(v8206)
  t625 = extract<47:40>(v8206)
  t626 = extract<39:32>(v8206)
  t627 = extract<31:24>(v8206)
  t628 = extract<23:16>(v8206)
  t629 = extract<15:8>(v8206)
  t630 = extract<7:0>(v8347)
  t631 = (0x2 * extract<7:0>(v8347))
  t632 = (0x3 * extract<7:0>(v8347))
  t633 = (0x4 * extract<7:0>(v8347))
  t634 = (0x5 * extract<7:0>(v8347))
  t635 = (0x6 * extract<7:0>(v8347))
  t636 = (0x7 * extract<7:0>(v8347))
  t637 = (0x8 * extract<7:0>(v8347))
  t638 = (0x9 * extract<7:0>(v8347))
  t639 = (0xa * extract<7:0>(v8347))
  t640 = (0xb * extract<7:0>(v8347))
  t641 = (0xc * extract<7:0>(v8347))
  t642 = (0xd * extract<7:0>(v8347))
  t643 = (0xe * extract<7:0>(v8347))
  t644 = (0xf * extract<7:0>(v8347))
  t645 = (0x10 * extract<7:0>(v8347))
  t646 = (0x11 * extract<7:0>(v8347))
  t647 = (0x12 * extract<7:0>(v8347))
  t648 = (0x13 * extract<7:0>(v8347))
  t649 = (0x14 * extract<7:0>(v8347))
  t650 = (0x15 * extract<7:0>(v8347))
  t651 = (0x16 * extract<7:0>(v8347))
  t652 = (0x17 * extract<7:0>(v8347))
  t653 = (0x18 * extract<7:0>(v8347))
  t654 = (0x19 * extract<7:0>(v8347))
  t655 = (0x1a * extract<7:0>(v8347))
  t656 = (0x1b * extract<7:0>(v8347))
  t657 = (0x1c * extract<7:0>(v8347))
  t658 = (0x1d * extract<7:0>(v8347))
  t659 = (0x1e * extract<7:0>(v8347))
  t660 = (0x1f * extract<7:0>(v8347))
  t661 = (0x20 * extract<7:0>(v8347))
  t662 = (0x21 * extract<7:0>(v8347))
  t663 = (0x22 * extract<7:0>(v8347))
  t664 = (0x23 * extract<7:0>(v8347))
  t665 = (0x24 * extract<7:0>(v8347))
  t666 = (0x25 * extract<7:0>(v8347))
  t667 = (0x26 * extract<7:0>(v8347))
  t668 = (0x27 * extract<7:0>(v8347))
  t669 = (0x28 * extract<7:0>(v8347))
  t670 = (0x29 * extract<7:0>(v8347))
  t671 = (0x2a * extract<7:0>(v8347))
  t672 = (0x2b * extract<7:0>(v8347))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f40c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ae87a8: mov rbp, rsp
    rbp = v2770;

    // 0x140ae87b2: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140ae87ba: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140ae87d9: mov r11, r12
    r11 = v2673;

    // 0x140ae8803: imul r14, r12
    r14 = v2845;

    // 0x140ae881a: mov rbx, rdi
    rbx = v2874;

    // 0x140ae8845: mov rcx, rax
    rcx = v2927;

    // 0x140ae8889: sub rcx, rdx
    rcx = v3000;

    // 0x140ae88a0: add r14, rdx
    r14 = v3030;

    // 0x140ae88a3: add r14, rdi
    r14 = v3038;

    // 0x140ae88d7: imul rdi, r12
    rdi = v3093;

    // 0x140ae88fb: mov rdx, qword ptr [r11 + 0xc0]
    rdx = v2390;

    // 0x140ae891c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x140ae892a: mov rdi, rsi
    rdi = v2989;

    // 0x140ae8935: add rdx, r9
    rdx = v3171;

    // 0x140ae894c: shr ecx, 0x1f
    rcx = t1;

    // 0x140ae894f: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x140ae8956: mov r10, r11
    r10 = v2807;

    // 0x140ae8963: sub r9, rdx
    r9 = t2;

    // 0x140ae8971: add r11, r9
    r11 = t3;

    // 0x140ae8974: sub r11, rsi
    r11 = t4;

    // 0x140ae8977: imul r11, rcx
    r11 = t5;

    // 0x140ae897b: add r9, rax
    r9 = t6;

    // 0x140ae897e: mov rax, rbx
    rax = v2876;

    // 0x140ae8981: or rax, rdi
    rax = v3300;

    // 0x140ae8984: sub r9, rsi
    r9 = t7;

    // 0x140ae8987: sub r9, r11
    r9 = t8;

    // 0x140ae898a: imul r9, rax
    r9 = v3317;

    // 0x140ae898e: add rsi, rdx
    rsi = t9;

    // 0x140ae8991: mov rdi, qword ptr [r10 + 0x158]
    rdi = v2059;

    // 0x140ae8998: mov r13, r10
    r13 = v3247;

    // 0x140ae89a9: mov r14, rdi
    r14 = v3337;

    // 0x140ae89ac: xor r14, rbx
    r14 = t10;

    // 0x140ae89af: imul r14, rbx
    r14 = t11;

    // 0x140ae89b3: mov rdx, r14
    rdx = v3363;

    // 0x140ae89b6: shr rdx, 0x3c
    rdx = t12;

    // 0x140ae89c1: mov r10, r14
    r10 = v3363;

    // 0x140ae89c6: shr r10, cl
    r10 = t13;

    // 0x140ae89c9: mov ecx, edx
    rcx = t14;

    // 0x140ae89cb: shr r10, cl
    r10 = t15;

    // 0x140ae89ce: add rsi, r11
    rsi = t16;

    // 0x140ae89d1: add rsi, r9
    rsi = t17;

    // 0x140ae89db: xor r10, r14
    r10 = t18;

    // 0x140ae89de: imul r10, rbx
    r10 = t19;

    // 0x140ae89ec: mov rbx, rdi
    rbx = v3337;

    // 0x140ae89ef: xor rbx, r9
    rbx = t20;

    // 0x140ae89f2: imul rbx, r9
    rbx = t21;

    // 0x140ae89f6: mov rdx, rbx
    rdx = v3463;

    // 0x140ae89f9: shr rdx, 0x3c
    rdx = t22;

    // 0x140ae89fd: mov r11, rbx
    r11 = v3463;

    // 0x140ae8a02: shr r11, cl
    r11 = t23;

    // 0x140ae8a05: mov ecx, edx
    rcx = t24;

    // 0x140ae8a07: shr r11, cl
    r11 = t25;

    // 0x140ae8a0a: xor r11, rbx
    r11 = t26;

    // 0x140ae8a0d: imul r11, r9
    r11 = t27;

    // 0x140ae8a11: xor r10, r11
    r10 = t28;

    // 0x140ae8a1e: add r9, r10
    r9 = t29;

    // 0x140ae8a2b: mov rbx, rdi
    rbx = v3337;

    // 0x140ae8a2e: xor rbx, r10
    rbx = t30;

    // 0x140ae8a31: imul rbx, r10
    rbx = t31;

    // 0x140ae8a35: mov rdx, rbx
    rdx = v3536;

    // 0x140ae8a38: shr rdx, 0x3c
    rdx = t32;

    // 0x140ae8a3c: mov r14, rbx
    r14 = v3536;

    // 0x140ae8a41: shr r14, cl
    r14 = t33;

    // 0x140ae8a44: mov ecx, edx
    rcx = t34;

    // 0x140ae8a46: shr r14, cl
    r14 = t35;

    // 0x140ae8a49: xor r14, rbx
    r14 = t36;

    // 0x140ae8a4c: imul r14, r10
    r14 = t37;

    // 0x140ae8a50: xor r14, r11
    r14 = t38;

    // 0x140ae8a5d: xor r10, r14
    r10 = t39;

    // 0x140ae8a6a: mov r14, rdi
    r14 = v3337;

    // 0x140ae8a6d: xor r14, rbx
    r14 = t40;

    // 0x140ae8a70: imul r14, rbx
    r14 = t41;

    // 0x140ae8a74: mov rdx, r14
    rdx = v3608;

    // 0x140ae8a77: shr rdx, 0x3c
    rdx = t42;

    // 0x140ae8a7b: mov r15, r14
    r15 = v3608;

    // 0x140ae8a80: shr r15, cl
    r15 = t43;

    // 0x140ae8a83: mov ecx, edx
    rcx = t44;

    // 0x140ae8a85: shr r15, cl
    r15 = t45;

    // 0x140ae8a88: xor r15, r14
    r15 = t46;

    // 0x140ae8a8b: imul r15, rbx
    r15 = t47;

    // 0x140ae8a8f: xor r15, r11
    r15 = t48;

    // 0x140ae8a9c: xor rcx, r15
    rcx = t49;

    // 0x140ae8ab3: or rcx, r10
    rcx = t50;

    // 0x140ae8ab6: sete bl
    rbx = t51;

    // 0x140ae8ac3: xor rdi, r10
    rdi = t52;

    // 0x140ae8ac6: imul rdi, r10
    rdi = t53;

    // 0x140ae8aca: mov rdx, rdi
    rdx = v3718;

    // 0x140ae8acd: shr rdx, 0x3c
    rdx = t54;

    // 0x140ae8ad1: mov r14, rdi
    r14 = v3718;

    // 0x140ae8ad6: shr r14, cl
    r14 = t55;

    // 0x140ae8ad9: mov ecx, edx
    rcx = t56;

    // 0x140ae8adb: shr r14, cl
    r14 = t57;

    // 0x140ae8ade: xor r14, rdi
    r14 = t58;

    // 0x140ae8ae1: imul r14, r10
    r14 = t59;

    // 0x140ae8ae5: xor r14, r11
    r14 = t60;

    // 0x140ae8af7: sete sil
    rsi = t61;

    // 0x140ae8afb: mov r10, qword ptr [r13 + 0x88]
    r10 = v2058;

    // 0x140ae8b0c: mov r15, r10
    r15 = v3789;

    // 0x140ae8b0f: xor r15, r14
    r15 = t62;

    // 0x140ae8b12: imul r15, r14
    r15 = t63;

    // 0x140ae8b16: mov rdx, r15
    rdx = v3802;

    // 0x140ae8b19: shr rdx, 0x3c
    rdx = t64;

    // 0x140ae8b24: mov r11, r15
    r11 = v3802;

    // 0x140ae8b29: shr r11, cl
    r11 = t65;

    // 0x140ae8b2c: mov ecx, edx
    rcx = t66;

    // 0x140ae8b2e: shr r11, cl
    r11 = t67;

    // 0x140ae8b31: and esi, ebx
    rsi = t68;

    // 0x140ae8b41: mov r13, r10
    r13 = v3789;

    // 0x140ae8b44: xor r13, rbx
    r13 = t69;

    // 0x140ae8b47: imul r13, rbx
    r13 = t70;

    // 0x140ae8b4b: mov rdx, r13
    rdx = v3883;

    // 0x140ae8b4e: shr rdx, 0x3c
    rdx = t71;

    // 0x140ae8b52: mov rdi, r13
    rdi = v3883;

    // 0x140ae8b57: shr rdi, cl
    rdi = t72;

    // 0x140ae8b5a: mov ecx, edx
    rcx = t73;

    // 0x140ae8b5c: shr rdi, cl
    rdi = t74;

    // 0x140ae8b5f: xor r11, r15
    r11 = t75;

    // 0x140ae8b62: imul r11, r14
    r11 = t76;

    // 0x140ae8b66: xor rdi, r13
    rdi = t77;

    // 0x140ae8b69: imul rdi, rbx
    rdi = t78;

    // 0x140ae8b6d: xor rdi, r11
    rdi = t79;

    // 0x140ae8b7a: mov r14, r10
    r14 = v3789;

    // 0x140ae8b7d: xor r14, rbx
    r14 = t80;

    // 0x140ae8b80: imul r14, rbx
    r14 = t81;

    // 0x140ae8b84: mov rdx, r14
    rdx = v3957;

    // 0x140ae8b87: shr rdx, 0x3c
    rdx = t82;

    // 0x140ae8b8b: mov r15, r14
    r15 = v3957;

    // 0x140ae8b90: shr r15, cl
    r15 = t83;

    // 0x140ae8b93: mov ecx, edx
    rcx = t84;

    // 0x140ae8b95: shr r15, cl
    r15 = t85;

    // 0x140ae8ba2: xor rcx, rdi
    rcx = t86;

    // 0x140ae8ba5: xor r15, r14
    r15 = t87;

    // 0x140ae8ba8: imul r15, rbx
    r15 = t88;

    // 0x140ae8bac: xor r15, r11
    r15 = t89;

    // 0x140ae8bb9: xor rdx, r15
    rdx = t90;

    // 0x140ae8bbc: imul r9, rsi
    r9 = t91;

    // 0x140ae8bd4: sub rbx, r9
    rbx = t92;

    // 0x140ae8bd7: add rbx, 0x4251f
    rbx = t93;

    // 0x140ae8bde: imul rbx, rsi
    rbx = v4061;

    // 0x140ae8be2: or rdx, rcx
    rdx = t94;

    // 0x140ae8be5: sete dil
    rdi = t95;

    // 0x140ae8bf3: mov r15, r10
    r15 = v3789;

    // 0x140ae8bf6: xor r15, r14
    r15 = t96;

    // 0x140ae8bf9: imul r15, r14
    r15 = t97;

    // 0x140ae8bfd: mov rdx, r15
    rdx = v4093;

    // 0x140ae8c00: shr rdx, 0x3c
    rdx = t98;

    // 0x140ae8c04: mov r13, r15
    r13 = v4093;

    // 0x140ae8c09: shr r13, cl
    r13 = t99;

    // 0x140ae8c0c: mov ecx, edx
    rcx = t100;

    // 0x140ae8c0e: shr r13, cl
    r13 = t101;

    // 0x140ae8c11: xor r13, r15
    r13 = t102;

    // 0x140ae8c14: imul r13, r14
    r13 = t103;

    // 0x140ae8c18: and r12b, dil
    r12 = t104;

    // 0x140ae8c1b: xor r13, r11
    r13 = t105;

    // 0x140ae8c30: sete dl
    rdx = t106;

    // 0x140ae8c33: movzx ecx, r12b
    rcx = t107;

    // 0x140ae8c37: and edx, ecx
    rdx = t108;

    // 0x140ae8c39: mov rsi, rdx
    rsi = v4171;

    // 0x140ae8c4a: mov r14, r10
    r14 = v3789;

    // 0x140ae8c4d: xor r14, rdi
    r14 = t109;

    // 0x140ae8c50: imul r14, rdi
    r14 = t110;

    // 0x140ae8c54: mov rdx, r14
    rdx = v4202;

    // 0x140ae8c57: shr rdx, 0x3c
    rdx = t111;

    // 0x140ae8c5b: mov r15, r14
    r15 = v4202;

    // 0x140ae8c60: shr r15, cl
    r15 = t112;

    // 0x140ae8c63: mov ecx, edx
    rcx = t113;

    // 0x140ae8c65: shr r15, cl
    r15 = t114;

    // 0x140ae8c68: xor r15, r14
    r15 = t115;

    // 0x140ae8c6b: imul r15, rdi
    r15 = t116;

    // 0x140ae8c6f: xor r15, r11
    r15 = t117;

    // 0x140ae8c72: add rbx, r9
    rbx = t118;

    // 0x140ae8c75: sub r15, rbx
    r15 = t119;

    // 0x140ae8c82: add rax, r15
    rax = t120;

    // 0x140ae8c85: imul rax, rsi
    rax = t121;

    // 0x140ae8c89: add rax, rbx
    rax = t122;

    // 0x140ae8c8c: mov rdi, rax
    rdi = v4284;

    // 0x140ae8c8f: mov rax, qword ptr [rbp - 0x18]
    rax = v3247;

    // 0x140ae8ca1: mov rbx, rax
    rbx = v4296;

    // 0x140ae8ca4: mov r14, rax
    r14 = v4296;

    // 0x140ae8cae: mov rdx, rbx
    rdx = v4311;

    // 0x140ae8cb5: mov rsi, r8
    rsi = v2794;

    // 0x140ae8cc2: mov r11, rbx
    r11 = v4311;

    // 0x140ae8ce0: mov rbx, r14
    rbx = v4302;

    // 0x140ae8ce3: mov r8, r14
    r8 = v4302;

    // 0x140ae8ced: mov rdx, rbx
    rdx = v4398;

    // 0x140ae8cf4: mov r14, rbx
    r14 = v4398;

    // 0x140ae8d22: mov r14, r8
    r14 = v4389;

    // 0x140ae8d2c: mov rdx, r14
    rdx = v4469;

    // 0x140ae8d33: mov r15, r14
    r15 = v4469;

    // 0x140ae8d59: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2906;

    // 0x140ae8d6a: sub r9, rdi
    r9 = t123;

    // 0x140ae8d8c: mov r15, r8
    r15 = v4389;

    // 0x140ae8d8f: mov r13, r8
    r13 = v4389;

    // 0x140ae8da0: mov rdx, r15
    rdx = v4611;

    // 0x140ae8da7: mov r12, r15
    r12 = v4611;

    // 0x140ae8dd3: mov rsi, rdx
    rsi = v4686;

    // 0x140ae8de0: mov r14, r13
    r14 = v4591;

    // 0x140ae8dea: mov rdx, r14
    rdx = v4701;

    // 0x140ae8df1: mov r15, r14
    r15 = v4701;

    // 0x140ae8e11: sub r15, rdi
    r15 = t124;

    // 0x140ae8e14: sub r15, r9
    r15 = v4772;

    // 0x140ae8e25: add r8, r15
    r8 = t125;

    // 0x140ae8e28: mov rax, qword ptr [rbp - 0x18]
    rax = v3247;

    // 0x140ae8e2c: mov rdi, qword ptr [rax + 0xf0]
    rdi = v2406;

    // 0x140ae8e3d: mov r14, rdi
    r14 = v4811;

    // 0x140ae8e40: xor r14, r11
    r14 = v4813;

    // 0x140ae8e47: mov rdx, r14
    rdx = v4824;

    // 0x140ae8e4e: mov r13, qword ptr [rbp - 0x70]
    r13 = v2794;

    // 0x140ae8e59: mov rbx, r14
    rbx = v4824;

    // 0x140ae8e77: mov r15, rdi
    r15 = v4811;

    // 0x140ae8e7a: xor r15, r14
    r15 = v4887;

    // 0x140ae8e81: mov rdx, r15
    rdx = v4898;

    // 0x140ae8e88: mov r11, r15
    r11 = v4898;

    // 0x140ae8eb6: mov r15, rdi
    r15 = v4811;

    // 0x140ae8eb9: xor r15, rbx
    r15 = v4958;

    // 0x140ae8ec0: mov rdx, r15
    rdx = v4969;

    // 0x140ae8ec7: mov r12, r15
    r12 = v4969;

    // 0x140ae8ef2: mov rsi, qword ptr [rbp - 8]
    rsi = v2989;

    // 0x140ae8efd: mov r9, qword ptr [rbp - 0x20]
    r9 = v4292;

    // 0x140ae8f01: add rbx, r9
    rbx = v5046;

    // 0x140ae8f0e: sub r15, rbx
    r15 = t126;

    // 0x140ae8f34: mov r12, rdi
    r12 = v4811;

    // 0x140ae8f37: xor r12, rsi
    r12 = v5099;

    // 0x140ae8f3e: mov rdx, r12
    rdx = v5121;

    // 0x140ae8f45: mov r13, r12
    r13 = v5121;

    // 0x140ae8f77: mov r12, rdx
    r12 = v5188;

    // 0x140ae8f88: xor rdi, rsi
    rdi = v5208;

    // 0x140ae8f8f: mov rdx, rdi
    rdx = v5217;

    // 0x140ae8f96: mov r13, rdi
    r13 = v5217;

    // 0x140ae8fb4: mov rax, r13
    rax = v5261;

    // 0x140ae8fb7: sub rax, r9
    rax = t127;

    // 0x140ae8fba: sub rax, qword ptr [rbp - 0x28]
    rax = v5281;

    // 0x140ae8fbe: sub rax, r8
    rax = v5289;

    // 0x140ae8fc1: sub rax, r15
    rax = v5297;

    // 0x140ae8fce: add rcx, rax
    rcx = t128;

    // 0x140ae8fd1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3247;

    // 0x140ae8fd5: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140ae8fdc: add rbx, rax
    rbx = t129;

    // 0x140ae8fdf: add rbx, r15
    rbx = v5338;

    // 0x140ae8fec: add rax, rbx
    rax = t130;

    // 0x140ae8ff3: add rax, rcx
    rax = v5356;

    // 0x140ae8ffa: mov ecx, r10d
    rcx = t131;

    // 0x140ae8ffd: and ecx, 0x234e8065
    rcx = t132;

    // 0x140ae9003: add ecx, ecx
    rcx = t133;

    // 0x140ae900f: lea rax, [r10 + r9]
    rax = t134;

    // 0x140ae9013: mov rdx, rax
    rdx = v5409;

    // 0x140ae9016: sub rax, rcx
    rax = t135;

    // 0x140ae9023: and rdx, r8
    rdx = t136;

    // 0x140ae9026: mov rdi, r10
    rdi = v3789;

    // 0x140ae9029: shr rdi, 0x22
    rdi = t137;

    // 0x140ae902d: mov rcx, r10
    rcx = v3789;

    // 0x140ae9030: shr rcx, 0x21
    rcx = t138;

    // 0x140ae9034: and ecx, 0x30c11c35
    rcx = t139;

    // 0x140ae903d: adc edi, 0
    rdi = t140;

    // 0x140ae9040: and rax, r8
    rax = t141;

    // 0x140ae9046: sbb edi, ecx
    rdi = t142;

    // 0x140ae9048: add edi, 0x18608e1a
    rdi = t143;

    // 0x140ae904e: shl rdi, 0x22
    rdi = t144;

    // 0x140ae9052: or rdi, rax
    rdi = t145;

    // 0x140ae9055: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x140ae9059: sub rax, rdi
    rax = t146;

    // 0x140ae9060: mov r8, qword ptr [rbp - 0x40]
    r8 = v3854;

    // 0x140ae9064: imul r8, rax
    r8 = t147;

    // 0x140ae9068: add rdi, r8
    rdi = t148;

    // 0x140ae906b: mov eax, r10d
    rax = t149;

    // 0x140ae906e: and eax, 0x14bec0
    rax = t150;

    // 0x140ae9073: add eax, eax
    rax = t151;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    r14 = t152;

    // 0x140ae9083: and r14d, edx
    r14 = t153;

    // 0x140ae9086: neg eax
    rax = t154;

    // 0x140ae9088: lea esi, [r10 + rax]
    rsi = t155;

    // 0x140ae908c: add esi, 0x34bec0
    rsi = t156;

    // 0x140ae9092: and esi, edx
    rsi = t157;

    // 0x140ae9094: mov r9, r10
    r9 = v3789;

    // 0x140ae9097: shr r9, 0x16
    r9 = t158;

    // 0x140ae909b: mov r11, r10
    r11 = v3789;

    // 0x140ae909e: shr r11, 0x15
    r11 = t159;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    r11 = t160;

    // 0x140ae90af: setb r15b
    r15 = t161;

    // 0x140ae90b8: seta bl
    rbx = t162;

    // 0x140ae90bb: add r9d, r15d
    r9 = t163;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    r14 = t164;

    // 0x140ae90c8: mov ecx, r14d
    rcx = t164;

    // 0x140ae90cb: and ecx, edx
    rcx = t165;

    // 0x140ae90cd: sub r14d, r11d
    r14 = t166;

    // 0x140ae90d0: sub r14d, ebx
    r14 = t167;

    // 0x140ae90d3: and edx, r14d
    rdx = t168;

    // 0x140ae90d6: shl r14, 0x16
    r14 = t169;

    // 0x140ae90da: or rsi, r14
    rsi = t170;

    // 0x140ae90dd: mov r13, r10
    r13 = v3789;

    // 0x140ae90e0: shr r13, 0x2c
    r13 = t171;

    // 0x140ae90e4: mov r14, r10
    r14 = v3789;

    // 0x140ae90e7: shr r14, 0x2b
    r14 = t172;

    // 0x140ae90eb: and r14d, 0xa30c6
    r14 = t173;

    // 0x140ae90f7: setb al
    rax = t174;

    // 0x140ae9104: sete r12b
    r12 = t175;

    // 0x140ae9108: and r12d, r15d
    r12 = t176;

    // 0x140ae910b: or r12d, eax
    r12 = t177;

    // 0x140ae9112: seta al
    rax = t178;

    // 0x140ae9115: add r11d, ebx
    r11 = t179;

    // 0x140ae9118: neg r11d
    r11 = t180;

    // 0x140ae9124: sete cl
    rcx = t181;

    // 0x140ae9127: and ecx, ebx
    rcx = t182;

    // 0x140ae9129: or ecx, eax
    rcx = t183;

    // 0x140ae912b: or ecx, r14d
    rcx = t184;

    // 0x140ae912e: add r12d, r13d
    r12 = t185;

    // 0x140ae9131: sub r12d, ecx
    r12 = t186;

    // 0x140ae913e: and rdx, rsi
    rdx = t187;

    // 0x140ae9141: add r12d, 0xd1863
    r12 = t188;

    // 0x140ae9148: shl r12, 0x2c
    r12 = t189;

    // 0x140ae914c: or rdx, r12
    rdx = t190;

    // 0x140ae914f: mov rcx, qword ptr [rbp - 8]
    rcx = v5522;

    // 0x140ae9153: sub rcx, r8
    rcx = t191;

    // 0x140ae9156: sub rdx, rdi
    rdx = t192;

    // 0x140ae9159: imul rdx, qword ptr [rbp - 0x48]
    rdx = v5953;

    // 0x140ae915e: mov rax, qword ptr [rbp - 0x10]
    rax = v4736;

    // 0x140ae9162: or rax, qword ptr [rbp - 0x30]
    rax = v4561;

    // 0x140ae9166: or rax, qword ptr [rbp - 0x38]
    rax = v4171;

    // 0x140ae9171: sub rcx, rdx
    rcx = t193;

    // 0x140ae9178: imul rcx, rax
    rcx = t194;

    // 0x140ae917c: lea rsi, [rdi + rdx]
    rsi = t195;

    // 0x140ae9180: add rsi, rcx
    rsi = t196;

    // 0x140ae9188: mov eax, r10d
    rax = t197;

    // 0x140ae918b: and eax, ebx
    rax = t198;

    // 0x140ae918d: mov r8d, r10d
    r8 = t199;

    // 0x140ae9190: and r8d, 0x1f42014
    r8 = t200;

    // 0x140ae9197: add r8d, r8d
    r8 = t201;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    r14 = t202;

    // 0x140ae91a1: and r14d, ebx
    r14 = t203;

    // 0x140ae91a4: neg r8d
    r8 = t204;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    r11 = t205;

    // 0x140ae91ab: add r11d, 0x3f42014
    r11 = t206;

    // 0x140ae91b2: and r11d, ebx
    r11 = t207;

    // 0x140ae91b5: mov r15, r10
    r15 = v3789;

    // 0x140ae91b8: shr r15, 0x1a
    r15 = t208;

    // 0x140ae91bc: mov r12d, r15d
    r12 = t209;

    // 0x140ae91bf: and r12d, ebx
    r12 = t210;

    // 0x140ae91c2: mov r9, r10
    r9 = v3789;

    // 0x140ae91c5: shr r9, 0x19
    r9 = t211;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    r9 = t212;

    // 0x140ae91d5: seta bl
    rbx = t213;

    // 0x140ae91db: adc r15d, 0x3fea725
    r15 = t214;

    // 0x140ae91e2: mov eax, r15d
    rax = t214;

    // 0x140ae91e5: sub eax, r9d
    rax = t215;

    // 0x140ae91e8: sub eax, ebx
    rax = t216;

    // 0x140ae91ea: mov r8d, eax
    r8 = t216;

    // 0x140ae91ed: shl rax, 0x1a
    rax = t217;

    // 0x140ae91f1: or r11, rax
    r11 = t218;

    // 0x140ae91f9: and r8d, eax
    r8 = t219;

    // 0x140ae91fc: mov r13, r10
    r13 = v3789;

    // 0x140ae91ff: shr r13, 0x34
    r13 = t220;

    // 0x140ae9203: shr r10, 0x33
    r10 = t221;

    // 0x140ae9207: and r10d, 0x641
    r10 = t222;

    // 0x140ae920e: and r15d, eax
    r15 = t223;

    // 0x140ae9216: seta al
    rax = t224;

    // 0x140ae9219: add r9d, ebx
    r9 = t225;

    // 0x140ae921c: neg r9d
    r9 = t226;

    // 0x140ae9229: sete r8b
    r8 = t227;

    // 0x140ae922d: and r8d, ebx
    r8 = t228;

    // 0x140ae9230: or r8d, eax
    r8 = t229;

    // 0x140ae9233: add r8d, r10d
    r8 = t230;

    // 0x140ae9239: adc r13w, 0
    r13 = t231;

    // 0x140ae923e: sub r13d, r8d
    r13 = t232;

    // 0x140ae9241: add r13d, 0xb20
    r13 = t233;

    // 0x140ae9248: shl r13, 0x34
    r13 = t234;

    // 0x140ae9256: and r11, rax
    r11 = t235;

    // 0x140ae9259: or r11, r13
    r11 = t236;

    // 0x140ae925c: sub r11, rdi
    r11 = t237;

    // 0x140ae925f: sub r11, rdx
    r11 = t238;

    // 0x140ae9262: sub r11, rcx
    r11 = t239;

    // 0x140ae9265: mov rax, qword ptr [rbp - 8]
    rax = v5992;

    // 0x140ae9269: sub rax, rcx
    rax = t240;

    // 0x140ae926c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5066;

    // 0x140ae9274: add rsi, r11
    rsi = v6017;

    // 0x140ae9277: sub rax, r11
    rax = v6406;

    // 0x140ae927a: mov r11, qword ptr [rbp - 0x58]
    r11 = v5188;

    // 0x140ae9282: mov r10, rax
    r10 = v6438;

    // 0x140ae9285: mov r8, qword ptr [rbp - 0x60]
    r8 = v4811;

    // 0x140ae9289: mov rdi, r8
    rdi = v6444;

    // 0x140ae929a: mov rax, rdi
    rax = v6448;

    // 0x140ae92a0: mov rcx, rax
    rcx = v6459;

    // 0x140ae92a3: add r10, rsi
    r10 = v6420;

    // 0x140ae92b9: mov rdx, r8
    rdx = v6444;

    // 0x140ae92c6: mov r15, r8
    r15 = v6444;

    // 0x140ae92d8: add rax, rcx
    rax = v6464;

    // 0x140ae92e7: lea rsi, [rax + rcx]
    rsi = v6558;

    // 0x140ae9305: add rdi, rdi
    rdi = v6574;

    // 0x140ae9308: mov rsi, rcx
    rsi = v6564;

    // 0x140ae930b: sub rcx, rdi
    rcx = v6564;

    // 0x140ae9311: mov r8, rax
    r8 = v6542;

    // 0x140ae931b: mov rdx, rax
    rdx = v6542;

    // 0x140ae935d: mov r10, qword ptr [rbp - 0x40]
    r10 = v3854;

    // 0x140ae9361: or r10, qword ptr [rbp - 0x48]
    r10 = t241;

    // 0x140ae9365: mov rax, r10
    rax = v6733;

    // 0x140ae9368: or rax, qword ptr [rbp - 0x30]
    rax = v6740;

    // 0x140ae936c: or rax, qword ptr [rbp - 0x10]
    rax = v6742;

    // 0x140ae9377: or rax, qword ptr [rbp - 0x38]
    rax = t242;

    // 0x140ae937b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3247;

    // 0x140ae937f: mov r14, qword ptr [rbx + 0x30]
    r14 = v2050;

    // 0x140ae9383: sub r14, r8
    r14 = t243;

    // 0x140ae9386: imul r14, rax
    r14 = t244;

    // 0x140ae938a: mov rcx, r15
    rcx = v6525;

    // 0x140ae939b: mov rax, rcx
    rax = v6792;

    // 0x140ae93a1: mov rsi, rax
    rsi = v6803;

    // 0x140ae93c4: mov r13, rax
    r13 = v6831;

    // 0x140ae93c9: or r11, r9
    r11 = v6414;

    // 0x140ae93d0: add r13, rsi
    r13 = v6808;

    // 0x140ae93d5: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x140ae93e0: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x140ae93ee: mov r11, qword ptr [rbx + 0x170]
    r11 = v2049;

    // 0x140ae93ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3046;

    // 0x140ae9406: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3209;

    // 0x140ae943b: mov rcx, r13
    rcx = v6864;

    // 0x140ae9442: mov rax, r13
    rax = v6864;

    // 0x140ae9469: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3422;

    // 0x140ae949f: mov rsi, r13
    rsi = v6864;

    // 0x140ae94d3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5368;

    // 0x140ae94d7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3247;

    // 0x140ae94de: mov rdi, qword ptr [rbp - 8]
    rdi = v6466;

    // 0x140ae9522: sub r12, r14
    r12 = t245;

    // 0x140ae9525: mov r15, qword ptr [rbp - 0x78]
    r15 = v6846;

    // 0x140ae952d: add r12, r14
    r12 = v6786;

    // 0x140ae9530: add r12, r8
    r12 = t246;

    // 0x140ae9537: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x140ae9545: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2874;

    // 0x140ae9559: mov r14, qword ptr [rbp - 0x10]
    r14 = v4736;

    // 0x140ae955d: or rdx, r14
    rdx = v7419;

    // 0x140ae9560: or rdx, r15
    rdx = v7437;

    // 0x140ae9563: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3179;

    // 0x140ae956a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4389;

    // 0x140ae9571: sub r9, rdi
    r9 = t247;

    // 0x140ae9574: imul r9, rdx
    r9 = v7455;

    // 0x140ae9578: add r9, rdi
    r9 = t248;

    // 0x140ae9598: imul rsi, rdx
    rsi = v7485;

    // 0x140ae95d4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2792;

    // 0x140ae95e4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6880;

    // 0x140ae95e8: sub rdi, rsi
    rdi = t249;

    // 0x140ae95ef: add rdi, rsi
    rdi = v7581;

    // 0x140ae9603: imul rsi, rdx
    rsi = v7614;

    // 0x140ae9620: mov rdx, rax
    rdx = v7566;

    // 0x140ae9623: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6893;

    // 0x140ae962a: sub rdx, rsi
    rdx = t250;

    // 0x140ae9631: add rdx, rsi
    rdx = v7647;

    // 0x140ae9652: sub r11, rdx
    r11 = t251;

    // 0x140ae965f: lea rsi, [r11 + r8]
    rsi = t252;

    // 0x140ae9663: imul rsi, qword ptr [rbp - 0x40]
    rsi = t253;

    // 0x140ae9668: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3245;

    // 0x140ae966f: sub r9, rdx
    r9 = t254;

    // 0x140ae9672: lea rdi, [r9 + r8]
    rdi = t255;

    // 0x140ae9676: sub r8, rsi
    r8 = t256;

    // 0x140ae9679: add r9, r8
    r9 = t257;

    // 0x140ae967c: imul r9, qword ptr [rbp - 0x48]
    r9 = v7744;

    // 0x140ae9681: add r11, r8
    r11 = t258;

    // 0x140ae9684: sub r11, r9
    r11 = t259;

    // 0x140ae9687: imul r11, qword ptr [rbp - 0x98]
    r11 = t260;

    // 0x140ae969b: add rax, r8
    rax = t261;

    // 0x140ae969e: sub rax, r9
    rax = t262;

    // 0x140ae96a1: sub rax, r11
    rax = t263;

    // 0x140ae96a8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4171;

    // 0x140ae96ac: or r15, r8
    r15 = v7834;

    // 0x140ae96af: or r15, qword ptr [rbp - 0x90]
    r15 = t264;

    // 0x140ae96b6: imul r15, rdi
    r15 = t265;

    // 0x140ae96c7: add r15, rcx
    r15 = t266;

    // 0x140ae96d1: add rsi, rcx
    rsi = t267;

    // 0x140ae96d4: add rsi, r9
    rsi = t268;

    // 0x140ae96d7: add rsi, r11
    rsi = t269;

    // 0x140ae96da: add rsi, rax
    rsi = v7899;

    // 0x140ae9703: mov r9, qword ptr [rbp - 0x58]
    r9 = v5188;

    // 0x140ae970b: add rcx, rax
    rcx = v7938;

    // 0x140ae9715: or r10, r8
    r10 = t270;

    // 0x140ae9722: imul rax, r10
    rax = t271;

    // 0x140ae9730: imul r10, rcx
    r10 = t272;

    // 0x140ae973e: add rcx, r10
    rcx = t273;

    // 0x140ae9746: sub r10, rcx
    r10 = v7986;

    // 0x140ae9753: add rdx, r10
    rdx = t274;

    // 0x140ae975a: sub r10, rdx
    r10 = v8004;

    // 0x140ae9767: add rsi, r10
    rsi = t275;

    // 0x140ae976f: sub r10, rsi
    r10 = v8026;

    // 0x140ae977c: add rdi, r10
    rdi = t276;

    // 0x140ae9783: add rax, qword ptr [rbp - 0xe8]
    rax = t277;

    // 0x140ae978a: add rax, rcx
    rax = v8070;

    // 0x140ae978d: add rax, rdx
    rax = v8078;

    // 0x140ae9790: add rax, rsi
    rax = v8086;

    // 0x140ae9793: add rax, rdi
    rax = v8094;

    // 0x140ae97a0: add rcx, rax
    rcx = t278;

    // 0x140ae97a3: add rcx, qword ptr [rbp - 0x20]
    rcx = t279;

    // 0x140ae97a7: mov r12, rbx
    r12 = v7226;

    // 0x140ae97b1: pop rbp
    rbp = v2057;

    // 0x1403f6326: mov rsp, r12
    rsp = v8128;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7239;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7385;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7507;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7595;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7630;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7661;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7467;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7864;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7907;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8156;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8156;

    // 0x140016112: imul r9, r8
    r9 = t280;

    // 0x140016116: mov r10, r9
    r10 = v8272;

    // 0x140016119: shr r10, 0x20
    r10 = t281;

    // 0x14001611d: mov rcx, r9
    rcx = v8272;

    // 0x140016120: shr rcx, 0x3c
    rcx = t282;

    // 0x140016124: shr r10, cl
    r10 = t283;

    // 0x140016127: xor r10, r9
    r10 = t284;

    // 0x14001612a: imul r10, r8
    r10 = t285;

    // 0x14001612e: xor r10, rax
    r10 = t286;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t287;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t288;

    // 0x140016155: xor rcx, rax
    rcx = t289;

    // 0x140016158: xor rcx, rdx
    rcx = t290;

    // 0x140016165: imul rax, r10
    rax = t291;

    // 0x140016170: sub rdx, rax
    rdx = t292;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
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
    *(uint8_t*)0x7fff001fee77 = t300;
    *(uint8_t*)0x7fff001fee76 = t301;
    *(uint8_t*)0x7fff001fee75 = t302;
    *(uint8_t*)0x7fff001fee74 = t303;
    *(uint8_t*)0x7fff001fee73 = t304;
    *(uint8_t*)0x7fff001fee72 = t305;
    *(uint8_t*)0x7fff001fee71 = t306;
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
    *(uint8_t*)0x7fff001fee97 = t307;
    *(uint8_t*)0x7fff001fee96 = t308;
    *(uint8_t*)0x7fff001fee95 = t309;
    *(uint8_t*)0x7fff001fee94 = t310;
    *(uint8_t*)0x7fff001fee93 = t311;
    *(uint8_t*)0x7fff001fee92 = t312;
    *(uint8_t*)0x7fff001fee91 = t313;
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
    *(uint8_t*)0x7fff001feecf = t314;
    *(uint8_t*)0x7fff001feece = t315;
    *(uint8_t*)0x7fff001feecd = t316;
    *(uint8_t*)0x7fff001feecc = t317;
    *(uint8_t*)0x7fff001feecb = t318;
    *(uint8_t*)0x7fff001feeca = t319;
    *(uint8_t*)0x7fff001feec9 = t320;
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
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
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
    *(uint8_t*)0x7fff001fef2f = t328;
    *(uint8_t*)0x7fff001fef2e = t329;
    *(uint8_t*)0x7fff001fef2d = t330;
    *(uint8_t*)0x7fff001fef2c = t331;
    *(uint8_t*)0x7fff001fef2b = t332;
    *(uint8_t*)0x7fff001fef2a = t333;
    *(uint8_t*)0x7fff001fef29 = t334;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t335;
    *(uint8_t*)0x7fff001fef3e = t336;
    *(uint8_t*)0x7fff001fef3d = t337;
    *(uint8_t*)0x7fff001fef3c = t338;
    *(uint8_t*)0x7fff001fef3b = t339;
    *(uint8_t*)0x7fff001fef3a = t340;
    *(uint8_t*)0x7fff001fef39 = t341;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t342;
    *(uint8_t*)0x7fff001fef46 = t343;
    *(uint8_t*)0x7fff001fef45 = t344;
    *(uint8_t*)0x7fff001fef44 = t345;
    *(uint8_t*)0x7fff001fef43 = t346;
    *(uint8_t*)0x7fff001fef42 = t347;
    *(uint8_t*)0x7fff001fef41 = t348;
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
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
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
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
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
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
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

    // 0x140409dec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f40da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f40eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ae87a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ae87df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x296aae619fd90074;

    // 0x140ae8813: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf7972d5624ced993;

    // 0x140ae881d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x140ae8830: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf7972d5624ced994;

    // 0x140ae8837: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x140ae884b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140ae8872: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcebd3ca6a8c9612a;

    // 0x140ae88a6: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x9b;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0xc2;
    *(uint8_t*)0x7fff001fed74 = 0x9;
    *(uint8_t*)0x7fff001fed73 = 0x9c;
    *(uint8_t*)0x7fff001fed72 = 0xe5;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v3046;

    // 0x140ae8902: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3140;

    // 0x140ae8923: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t377;
    *(uint8_t*)0x7fff001fed66 = t378;
    *(uint8_t*)0x7fff001fed65 = t379;
    *(uint8_t*)0x7fff001fed64 = t380;
    *(uint8_t*)0x7fff001fed63 = t381;
    *(uint8_t*)0x7fff001fed62 = t382;
    *(uint8_t*)0x7fff001fed61 = t383;
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x140ae892d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2989;

    // 0x140ae8938: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v3209;

    // 0x140ae894c: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t384;

    // 0x140ae8966: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t385;
    *(uint8_t*)0x7fff001fed5e = t386;
    *(uint8_t*)0x7fff001fed5d = t387;
    *(uint8_t*)0x7fff001fed5c = t388;
    *(uint8_t*)0x7fff001fed5b = t389;
    *(uint8_t*)0x7fff001fed5a = t390;
    *(uint8_t*)0x7fff001fed59 = t391;
    *(uint64_t*)0x7fff001fed58 = v3245;

    // 0x140ae899b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v3247;

    // 0x140ae89c9: mov ecx, edx
    *(bytes<0>*)<sym> = t392;

    // 0x140ae89d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t393;
    *(uint8_t*)0x7fff001fed86 = t394;
    *(uint8_t*)0x7fff001fed85 = t395;
    *(uint8_t*)0x7fff001fed84 = t396;
    *(uint8_t*)0x7fff001fed83 = t397;
    *(uint8_t*)0x7fff001fed82 = t398;
    *(uint8_t*)0x7fff001fed81 = t399;
    *(uint64_t*)0x7fff001fed80 = v3422;

    // 0x140ae8a05: mov ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x140ae8a44: mov ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x140ae8a83: mov ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x140ae8aae: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x6a;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0xfa;
    *(uint8_t*)0x7fff001fede4 = 0x43;
    *(uint32_t*)0x7fff001fede4 = 0x6ab4fa43;

    // 0x140ae8ad9: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x140ae8af4: cmp r14, rax
    *(bytes<0>*)<sym> = t404;

    // 0x140ae8b2c: mov ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x140ae8b31: and esi, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x140ae8b33: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x140ae8b5a: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x140ae8b93: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x140ae8bc6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4033;

    // 0x140ae8c0c: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140ae8c28: cmp r13, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x140ae8c33: movzx ecx, r12b
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x140ae8c37: and edx, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x140ae8c3c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v4171;

    // 0x140ae8c63: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x140ae8cb8: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x9d;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0xa9;
    *(uint8_t*)0x7fff001fedc4 = 0xa0;
    *(uint8_t*)0x7fff001fedc3 = 0x6a;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0x3b;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x140ae8d6d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t429;
    *(uint8_t*)0x7fff001fee16 = t430;
    *(uint8_t*)0x7fff001fee15 = t431;
    *(uint8_t*)0x7fff001fee14 = t432;
    *(uint8_t*)0x7fff001fee13 = t433;
    *(uint8_t*)0x7fff001fee12 = t434;
    *(uint8_t*)0x7fff001fee11 = t435;
    *(uint64_t*)0x7fff001fee10 = v4292;

    // 0x140ae8d74: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4561;

    // 0x140ae8d92: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4389;

    // 0x140ae8dcd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a583f71f24dc9a7;

    // 0x140ae8e03: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4736;

    // 0x140ae8e17: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4574;

    // 0x140ae8f14: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5066;

    // 0x140ae8f30: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4811;

    // 0x140ae8f66: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fdb957c908ad60;

    // 0x140ae8f7a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5188;

    // 0x140ae8fad: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xcc;
    *(uint8_t*)0x7fff001fed96 = 0xbf;
    *(uint8_t*)0x7fff001fed95 = 0xd;
    *(uint8_t*)0x7fff001fed94 = 0x4c;
    *(uint8_t*)0x7fff001fed93 = 0x59;
    *(uint8_t*)0x7fff001fed92 = 0xe2;
    *(uint8_t*)0x7fff001fed91 = 0xc4;
    *(uint64_t*)0x7fff001fed90 = v5261;

    // 0x140ae8fd8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x92;
    *(uint8_t*)0x7fff001fee0e = 0x43;
    *(uint8_t*)0x7fff001fee0d = 0xdf;
    *(uint8_t*)0x7fff001fee0c = 0xb3;
    *(uint8_t*)0x7fff001fee0b = 0x25;
    *(uint8_t*)0x7fff001fee0a = 0xc9;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v5325;

    // 0x140ae8ff6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v5368;

    // 0x140ae8ffa: mov ecx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140ae8ffd: and ecx, 0x234e8065
    *(bytes<0>*)<sym> = t444;

    // 0x140ae9003: add ecx, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x140ae9034: and ecx, 0x30c11c35
    *(bytes<0>*)<sym> = t446;

    // 0x140ae903a: cmp rdx, r9
    *(bytes<0>*)<sym> = t447;

    // 0x140ae903d: adc edi, 0
    *(bytes<0>*)<sym> = t448;

    // 0x140ae9043: cmp rdx, rax
    *(bytes<0>*)<sym> = t449;

    // 0x140ae9046: sbb edi, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x140ae9048: add edi, 0x18608e1a
    *(bytes<0>*)<sym> = t451;

    // 0x140ae905c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v5522;

    // 0x140ae906b: mov eax, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140ae906e: and eax, 0x14bec0
    *(bytes<0>*)<sym> = t459;

    // 0x140ae9073: add eax, eax
    *(bytes<0>*)<sym> = t460;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    *(bytes<0>*)<sym> = t461;

    // 0x140ae9083: and r14d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x140ae9086: neg eax
    *(bytes<0>*)<sym> = t463;

    // 0x140ae9088: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t464;

    // 0x140ae908c: add esi, 0x34bec0
    *(bytes<0>*)<sym> = t465;

    // 0x140ae9092: and esi, edx
    *(bytes<0>*)<sym> = t466;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    *(bytes<0>*)<sym> = t467;

    // 0x140ae90ac: cmp r14d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x140ae90b5: cmp esi, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae90bb: add r9d, r15d
    *(bytes<0>*)<sym> = t470;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    *(bytes<0>*)<sym> = t471;

    // 0x140ae90cb: and ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x140ae90cd: sub r14d, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x140ae90d0: sub r14d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x140ae90d3: and edx, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x140ae90eb: and r14d, 0xa30c6
    *(bytes<0>*)<sym> = t476;

    // 0x140ae90f4: cmp ecx, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x140ae90fd: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t478;

    // 0x140ae9108: and r12d, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x140ae910b: or r12d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x140ae9110: cmp edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x140ae9115: add r11d, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140ae9118: neg r11d
    *(bytes<0>*)<sym> = t483;

    // 0x140ae911d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t484;

    // 0x140ae9127: and ecx, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x140ae9129: or ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140ae912b: or ecx, r14d
    *(bytes<0>*)<sym> = t487;

    // 0x140ae912e: add r12d, r13d
    *(bytes<0>*)<sym> = t488;

    // 0x140ae9131: sub r12d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x140ae9141: add r12d, 0xd1863
    *(bytes<0>*)<sym> = t490;

    // 0x140ae916a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v5974;

    // 0x140ae9174: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t495;
    *(uint8_t*)0x7fff001fee2e = t496;
    *(uint8_t*)0x7fff001fee2d = t497;
    *(uint8_t*)0x7fff001fee2c = t498;
    *(uint8_t*)0x7fff001fee2b = t499;
    *(uint8_t*)0x7fff001fee2a = t500;
    *(uint8_t*)0x7fff001fee29 = t501;
    *(uint64_t*)0x7fff001fee28 = v5992;

    // 0x140ae9188: mov eax, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140ae918b: and eax, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140ae918d: mov r8d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x140ae9190: and r8d, 0x1f42014
    *(bytes<0>*)<sym> = t503;

    // 0x140ae9197: add r8d, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    *(bytes<0>*)<sym> = t505;

    // 0x140ae91a1: and r14d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x140ae91a4: neg r8d
    *(bytes<0>*)<sym> = t507;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    *(bytes<0>*)<sym> = t508;

    // 0x140ae91ab: add r11d, 0x3f42014
    *(bytes<0>*)<sym> = t509;

    // 0x140ae91b2: and r11d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x140ae91bc: mov r12d, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x140ae91bf: and r12d, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    *(bytes<0>*)<sym> = t513;

    // 0x140ae91d2: cmp r11d, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x140ae91d8: cmp r14d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x140ae91db: adc r15d, 0x3fea725
    *(bytes<0>*)<sym> = t516;

    // 0x140ae91e5: sub eax, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x140ae91e8: sub eax, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x140ae91f9: and r8d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x140ae9207: and r10d, 0x641
    *(bytes<0>*)<sym> = t520;

    // 0x140ae920e: and r15d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x140ae9213: cmp r8d, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x140ae9219: add r9d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x140ae921c: neg r9d
    *(bytes<0>*)<sym> = t524;

    // 0x140ae9222: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t525;

    // 0x140ae922d: and r8d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x140ae9230: or r8d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140ae9233: add r8d, r10d
    *(bytes<0>*)<sym> = t528;

    // 0x140ae9236: cmp r15d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x140ae923e: sub r13d, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x140ae9241: add r13d, 0xb20
    *(bytes<0>*)<sym> = t531;

    // 0x140ae92a6: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t532;
    *(uint8_t*)0x7fff001fee2e = t533;
    *(uint8_t*)0x7fff001fee2d = t534;
    *(uint8_t*)0x7fff001fee2c = t535;
    *(uint8_t*)0x7fff001fee2b = t536;
    *(uint8_t*)0x7fff001fee2a = t537;
    *(uint8_t*)0x7fff001fee29 = t538;
    *(uint64_t*)0x7fff001fee28 = v6466;

    // 0x140ae933c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9345: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6633;

    // 0x140ae9370: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t539;
    *(uint8_t*)0x7fff001feda6 = t540;
    *(uint8_t*)0x7fff001feda5 = t541;
    *(uint8_t*)0x7fff001feda4 = t542;
    *(uint8_t*)0x7fff001feda3 = t543;
    *(uint8_t*)0x7fff001feda2 = t544;
    *(uint8_t*)0x7fff001feda1 = t545;
    *(uint64_t*)0x7fff001feda0 = v6749;

    // 0x140ae93cc: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6846;

    // 0x140ae93dc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t546;
    *(uint8_t*)0x7fff001fedb6 = t547;
    *(uint8_t*)0x7fff001fedb5 = t548;
    *(uint8_t*)0x7fff001fedb4 = t549;
    *(uint8_t*)0x7fff001fedb3 = t550;
    *(uint8_t*)0x7fff001fedb2 = t551;
    *(uint8_t*)0x7fff001fedb1 = t552;
    *(uint64_t*)0x7fff001fedb0 = v6880;

    // 0x140ae93e7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t553;
    *(uint8_t*)0x7fff001fedae = t554;
    *(uint8_t*)0x7fff001fedad = t555;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint8_t*)0x7fff001fedab = t557;
    *(uint8_t*)0x7fff001fedaa = t558;
    *(uint8_t*)0x7fff001feda9 = t559;
    *(uint64_t*)0x7fff001feda8 = v6893;

    // 0x140ae940d: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6912;

    // 0x140ae9450: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9458: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9474: mov word ptr [rsi + rdi], r15w
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint8_t*)0x7fff001fed40 = 0x43;
    *(uint16_t*)0x7fff001fed40 = 0xfa43;

    // 0x140ae94b5: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94c7: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94d0: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94db: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v7224;

    // 0x140ae94e2: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v7239;

    // 0x140ae94f0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9533: mov qword ptr [rbx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v7385;

    // 0x140ae959f: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7507;

    // 0x140ae95f2: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v7595;

    // 0x140ae9619: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7630;

    // 0x140ae9634: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t588;
    *(uint8_t*)0x7fff001fef3e = t589;
    *(uint8_t*)0x7fff001fef3d = t590;
    *(uint8_t*)0x7fff001fef3c = t591;
    *(uint8_t*)0x7fff001fef3b = t592;
    *(uint8_t*)0x7fff001fef3a = t593;
    *(uint8_t*)0x7fff001fef39 = t594;
    *(uint64_t*)0x7fff001fef38 = v7661;

    // 0x140ae963b: mov qword ptr [rbx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t595;
    *(uint8_t*)0x7fff001fef66 = t596;
    *(uint8_t*)0x7fff001fef65 = t597;
    *(uint8_t*)0x7fff001fef64 = t598;
    *(uint8_t*)0x7fff001fef63 = t599;
    *(uint8_t*)0x7fff001fef62 = t600;
    *(uint8_t*)0x7fff001fef61 = t601;
    *(uint64_t*)0x7fff001fef60 = v7467;

    // 0x140ae96ca: mov qword ptr [rbx + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t602;
    *(uint8_t*)0x7fff001fef96 = t603;
    *(uint8_t*)0x7fff001fef95 = t604;
    *(uint8_t*)0x7fff001fef94 = t605;
    *(uint8_t*)0x7fff001fef93 = t606;
    *(uint8_t*)0x7fff001fef92 = t607;
    *(uint8_t*)0x7fff001fef91 = t608;
    *(uint64_t*)0x7fff001fef90 = v7864;

    // 0x140ae96dd: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v7907;

    // 0x140ae970e: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x65;
    *(uint8_t*)0x7fff001fefde = 0x34;
    *(uint8_t*)0x7fff001fefdd = 0x19;
    *(uint8_t*)0x7fff001fefdc = 0xcb;
    *(uint8_t*)0x7fff001fefdb = 0xd7;
    *(uint8_t*)0x7fff001fefda = 0xd2;
    *(uint8_t*)0x7fff001fefd9 = 0x89;
    *(uint64_t*)0x7fff001fefd8 = v7952;

    // 0x1403f6329: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1403f632e;

    // 0x1403f6336: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1403f633a;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t616;
    *(uint8_t*)0x7fff001feff6 = t617;
    *(uint8_t*)0x7fff001feff5 = t618;
    *(uint8_t*)0x7fff001feff4 = t619;
    *(uint8_t*)0x7fff001feff3 = t620;
    *(uint8_t*)0x7fff001feff2 = t621;
    *(uint8_t*)0x7fff001feff1 = t622;
    *(uint64_t*)0x7fff001feff0 = v8176;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t623;
    *(uint8_t*)0x7fff001fefee = t624;
    *(uint8_t*)0x7fff001fefed = t625;
    *(uint8_t*)0x7fff001fefec = t626;
    *(uint8_t*)0x7fff001fefeb = t627;
    *(uint8_t*)0x7fff001fefea = t628;
    *(uint8_t*)0x7fff001fefe9 = t629;
    *(uint64_t*)0x7fff001fefe8 = v8206;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x14025ddbdd604028: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t630;
    *(uint8_t*)0xae3881826c1735b8 = t630;

    // 0x14025ddbdd60402a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t631;
    *(uint8_t*)0xae3881826c1735b8 = t631;

    // 0x14025ddbdd60402c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t632;
    *(uint8_t*)0xae3881826c1735b8 = t632;

    // 0x14025ddbdd60402e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t633;
    *(uint8_t*)0xae3881826c1735b8 = t633;

    // 0x14025ddbdd604030: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t634;
    *(uint8_t*)0xae3881826c1735b8 = t634;

    // 0x14025ddbdd604032: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t635;
    *(uint8_t*)0xae3881826c1735b8 = t635;

    // 0x14025ddbdd604034: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t636;
    *(uint8_t*)0xae3881826c1735b8 = t636;

    // 0x14025ddbdd604036: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t637;
    *(uint8_t*)0xae3881826c1735b8 = t637;

    // 0x14025ddbdd604038: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t638;
    *(uint8_t*)0xae3881826c1735b8 = t638;

    // 0x14025ddbdd60403a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t639;
    *(uint8_t*)0xae3881826c1735b8 = t639;

    // 0x14025ddbdd60403c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t640;
    *(uint8_t*)0xae3881826c1735b8 = t640;

    // 0x14025ddbdd60403e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t641;
    *(uint8_t*)0xae3881826c1735b8 = t641;

    // 0x14025ddbdd604040: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t642;
    *(uint8_t*)0xae3881826c1735b8 = t642;

    // 0x14025ddbdd604042: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t643;
    *(uint8_t*)0xae3881826c1735b8 = t643;

    // 0x14025ddbdd604044: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t644;
    *(uint8_t*)0xae3881826c1735b8 = t644;

    // 0x14025ddbdd604046: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t645;
    *(uint8_t*)0xae3881826c1735b8 = t645;

    // 0x14025ddbdd604048: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t646;
    *(uint8_t*)0xae3881826c1735b8 = t646;

    // 0x14025ddbdd60404a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t647;
    *(uint8_t*)0xae3881826c1735b8 = t647;

    // 0x14025ddbdd60404c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t648;
    *(uint8_t*)0xae3881826c1735b8 = t648;

    // 0x14025ddbdd60404e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t649;
    *(uint8_t*)0xae3881826c1735b8 = t649;

    // 0x14025ddbdd604050: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t650;
    *(uint8_t*)0xae3881826c1735b8 = t650;

    // 0x14025ddbdd604052: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t651;
    *(uint8_t*)0xae3881826c1735b8 = t651;

    // 0x14025ddbdd604054: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t652;
    *(uint8_t*)0xae3881826c1735b8 = t652;

    // 0x14025ddbdd604056: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t653;
    *(uint8_t*)0xae3881826c1735b8 = t653;

    // 0x14025ddbdd604058: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t654;
    *(uint8_t*)0xae3881826c1735b8 = t654;

    // 0x14025ddbdd60405a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t655;
    *(uint8_t*)0xae3881826c1735b8 = t655;

    // 0x14025ddbdd60405c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t656;
    *(uint8_t*)0xae3881826c1735b8 = t656;

    // 0x14025ddbdd60405e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t657;
    *(uint8_t*)0xae3881826c1735b8 = t657;

    // 0x14025ddbdd604060: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t658;
    *(uint8_t*)0xae3881826c1735b8 = t658;

    // 0x14025ddbdd604062: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t659;
    *(uint8_t*)0xae3881826c1735b8 = t659;

    // 0x14025ddbdd604064: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t660;
    *(uint8_t*)0xae3881826c1735b8 = t660;

    // 0x14025ddbdd604066: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t661;
    *(uint8_t*)0xae3881826c1735b8 = t661;

    // 0x14025ddbdd604068: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t662;
    *(uint8_t*)0xae3881826c1735b8 = t662;

    // 0x14025ddbdd60406a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t663;
    *(uint8_t*)0xae3881826c1735b8 = t663;

    // 0x14025ddbdd60406c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t664;
    *(uint8_t*)0xae3881826c1735b8 = t664;

    // 0x14025ddbdd60406e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t665;
    *(uint8_t*)0xae3881826c1735b8 = t665;

    // 0x14025ddbdd604070: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t666;
    *(uint8_t*)0xae3881826c1735b8 = t666;

    // 0x14025ddbdd604072: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t667;
    *(uint8_t*)0xae3881826c1735b8 = t667;

    // 0x14025ddbdd604074: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t668;
    *(uint8_t*)0xae3881826c1735b8 = t668;

    // 0x14025ddbdd604076: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t669;
    *(uint8_t*)0xae3881826c1735b8 = t669;

    // 0x14025ddbdd604078: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t670;
    *(uint8_t*)0xae3881826c1735b8 = t670;

    // 0x14025ddbdd60407a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t671;
    *(uint8_t*)0xae3881826c1735b8 = t671;

    // 0x14025ddbdd60407c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t672;
    *(uint8_t*)0xae3881826c1735b8 = t672;
```
