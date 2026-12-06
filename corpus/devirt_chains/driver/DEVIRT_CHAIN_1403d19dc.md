# Devirtualized pseudocode — chain driver_1403d19dc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d19dc` |
| seed | `0xecdd4c731fe15500` |
| insns_emulated | `3634` |
| expected_insns | `1049` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4e8f853cf57d545` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1034 |
| raw mem_writes | 6114 |
| stmts after lifting | 2252 |
| constant-only writes before fold | 1137 |
| constant-only writes after fold  | 1137 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x4e8f853cf57c1d1
   rcx = 0xd40cd967ffbc5835
   rdx = 0x57782cf86cdc9740
   r12 = 0x600000000400
   r13 = 0x7fff001ff070
   rsp = 0x7fff001fefa8
   rip = 0x4e8f853cf57d547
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
   t13 = (v3393 >> 0x22)
   t14 = zext<?>(v3404)
   t15 = (v3397 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t16 = (v3329 + v3288)
   t17 = (v3414 + v3325)
   t18 = (v3407 ^ v3363)
   t19 = (v3441 * v3352)
   t20 = (v3454 ^ v3452)
   t21 = (v3456 * v3452)
   t22 = (v3467 >> 0x3c)
   t23 = (v3476 >> 0x22)
   t24 = zext<?>(v3487)
   t25 = (v3480 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t26 = (v3490 ^ v3463)
   t27 = (v3497 * v3452)
   t28 = (v3448 ^ v3504)
   t29 = (v3515 + v3508)
   t30 = (v3527 ^ v3525)
   t31 = (v3529 * v3525)
   t32 = (v3540 >> 0x3c)
   t33 = (v3549 >> 0x22)
   t34 = zext<?>(v3560)
   t35 = (v3553 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t36 = (v3563 ^ v3536)
   t37 = (v3570 * v3525)
   t38 = (v3577 ^ v3504)
   t39 = (v3588 ^ v3581)
   t40 = (v3599 ^ v3597)
   t41 = (v3601 * v3597)
   t42 = (v3612 >> 0x3c)
   t43 = (v3621 >> 0x22)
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
   t55 = (v3731 >> 0x22)
   t56 = zext<?>(v3742)
   t57 = (v3735 >> (zext<64>(extract<7:0>(v3724)) & 0x3f))
   t58 = (v3745 ^ v3718)
   t59 = (v3752 * v3709)
   t60 = (v3759 ^ v3504)
   t61 = concat(0x0, ((v3785 == 1) ? 0x1 : 0x0))
   t62 = (v3793 ^ v3791)
   t63 = (v3795 * v3791)
   t64 = (v3806 >> 0x3c)
   t65 = (v3832 >> 0xa)
   t66 = zext<?>(v3843)
   t67 = (v3836 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t68 = zext<?>(v3853)
   t69 = (v3874 ^ v3872)
   t70 = (v3876 * v3872)
   t71 = (v3887 >> 0x3c)
   t72 = (v3896 >> 0xa)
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
   t83 = (v3970 >> 0xa)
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
   t99 = (v4106 >> 0xa)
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
  t112 = (v4215 >> 0xa)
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
  t125 = (v4772 - v4574)
  t126 = (v4799 + v4780)
  t127 = (v5044 + v5046)
  t128 = (v5056 - v5048)
  t129 = (v5279 - v5046)
  t130 = (v5281 - v4574)
  t131 = (v5297 - v5079)
  t132 = (v5313 + v5305)
  t133 = (v5048 + v5325)
  t134 = (v5338 + v5079)
  t135 = (v5354 + v5346)
  t136 = zext<?>(v5387)
  t137 = zext<?>(v5390)
  t138 = zext<?>(v5398)
  t139 = (v3789 + v5407)
  t140 = (v5409 - v5399)
  t141 = (v5411 & v5421)
  t142 = (v5430 >> 0x22)
  t143 = (v5439 >> 0x21)
  t144 = zext<?>(v5448)
  t145 = zext<?>(v5464)
  t146 = (v5413 & v5421)
  t147 = zext<?>(v5488)
  t148 = zext<?>(v5497)
  t149 = (v5498 << 0x22)
  t150 = (v5506 | v5473)
  t151 = (v5520 - v5513)
  t152 = (v5541 * v5522)
  t153 = (v5513 + v5543)
  t154 = zext<?>(v5555)
  t155 = zext<?>(v5558)
  t156 = zext<?>(v5566)
  t157 = zext<?>(v5577)
  t158 = zext<?>(v5582)
  t159 = zext<?>(v5590)
  t160 = zext<?>(v5599)
  t161 = zext<?>(v5602)
  t162 = zext<?>(v5611)
  t163 = (v5619 >> 0x16)
  t164 = (v5628 >> 0x15)
  t165 = zext<?>(v5637)
  t166 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v5671) & ~(v5675)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5679)
  t169 = zext<?>(v5690)
  t170 = zext<?>(v5695)
  t171 = zext<?>(v5703)
  t172 = zext<?>(v5712)
  t173 = zext<?>(v5721)
  t174 = (v5713 << 0x16)
  t175 = (v5612 | v5729)
  t176 = (v5743 >> 0x2c)
  t177 = (v5752 >> 0x2b)
  t178 = zext<?>(v5761)
  t179 = concat(0x0, ((v5778 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((v5798 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v5802)
  t182 = zext<?>(v5810)
  t183 = concat(0x0, (((~(v5827) & ~(v5831)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v5835)
  t185 = zext<?>(v5844)
  t186 = concat(0x0, ((v5865 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v5869)
  t188 = zext<?>(v5877)
  t189 = zext<?>(v5885)
  t190 = zext<?>(v5893)
  t191 = zext<?>(v5902)
  t192 = (v5911 & v5736)
  t193 = zext<?>(v5920)
  t194 = (v5921 << 0x2c)
  t195 = (v5913 | v5929)
  t196 = (v5943 - v5543)
  t197 = (v5936 - v5547)
  t198 = (v5967 | v4171)
  t199 = (v5945 - v5961)
  t200 = (v5992 * v5974)
  t201 = (v5547 + v5961)
  t202 = (v6015 + v6011)
  t203 = zext<?>(v6027)
  t204 = zext<?>(v6030)
  t205 = zext<?>(v6038)
  t206 = zext<?>(v6041)
  t207 = zext<?>(v6049)
  t208 = zext<?>(v6058)
  t209 = zext<?>(v6061)
  t210 = zext<?>(v6069)
  t211 = zext<?>(v6078)
  t212 = zext<?>(v6081)
  t213 = zext<?>(v6090)
  t214 = (v6098 >> 0x1a)
  t215 = zext<?>(v6107)
  t216 = zext<?>(v6110)
  t217 = (v6118 >> 0x19)
  t218 = zext<?>(v6127)
  t219 = concat(0x0, (((~(v6144) & ~(v6148)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6160)
  t221 = zext<?>(v6171)
  t222 = zext<?>(v6180)
  t223 = (v6181 << 0x1a)
  t224 = (v6091 | v6191)
  t225 = zext<?>(v6207)
  t226 = (v6215 >> 0x34)
  t227 = (v3789 >> 0x33)
  t228 = zext<?>(v6231)
  t229 = zext<?>(v6239)
  t230 = concat(0x0, (((~(v6256) & ~(v6260)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6264)
  t232 = zext<?>(v6273)
  t233 = concat(0x0, ((v6294 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6298)
  t235 = zext<?>(v6306)
  t236 = zext<?>(v6314)
  t237 = concat(extract<63:16>(v6217), (extract<15:0>(v6217) + zext<?>(v6325)))
  t238 = zext<?>(v6339)
  t239 = zext<?>(v6348)
  t240 = (v6349 << 0x34)
  t241 = (v6198 & v6364)
  t242 = (v6366 | v6357)
  t243 = (v6373 - v5547)
  t244 = (v6380 - v5961)
  t245 = (v6388 - v6011)
  t246 = (v6404 - v6011)
  t247 = (v6017 + v6416)
  t248 = (v6406 - v6416)
  t249 = (v6731 | v4033)
  t250 = (v6740 | v4561)
  t251 = (v6749 | v4171)
  t252 = (v6776 - v6724)
  t253 = (v6778 * v6767)
  t254 = (v7355 - v6786)
  t255 = (v7373 + v6786)
  t256 = (v7377 + v6724)
  t257 = (v7451 - v7453)
  t258 = (v7463 + v7453)
  t259 = (v7574 - v7581)
  t260 = (v7591 + v7581)
  t261 = (v7645 - v7647)
  t262 = (v7657 + v7647)
  t263 = (v6906 - v7700)
  t264 = (v7708 + v7716)
  t265 = (v7718 * v3854)
  t266 = (v7724 - v7700)
  t267 = (v7726 + v7716)
  t268 = (v7716 - v7720)
  t269 = (v7726 + v7736)
  t270 = (v7708 + v7736)
  t271 = (v7756 - v7752)
  t272 = (v7764 * v5974)
  t273 = (v7798 + v7736)
  t274 = (v7806 - v7752)
  t275 = (v7814 - v7772)
  t276 = (v7371 | v7834)
  t277 = (v7836 | v6749)
  t278 = (v7843 * v7734)
  t279 = (v7850 + v7856)
  t280 = (v7720 + v7856)
  t281 = (v7883 + v7752)
  t282 = (v7891 + v7772)
  t283 = (v7899 + v7830)
  t284 = (v6733 | v7834)
  t285 = (v7978 * v7971)
  t286 = (v7971 * v7984)
  t287 = (v7990 + v7986)
  t288 = (v7986 - v8000)
  t289 = (v8012 + v8004)
  t290 = (v8034 + v8026)
  t291 = (v8026 - v8044)
  t292 = (v8056 + v8048)
  t293 = (v7980 + v3140)
  t294 = (v8070 + v8000)
  t295 = (v8086 + v8044)
  t296 = (v8110 + v8102)
  t297 = (v8112 + v5368)
  t298 = (v8296 * v8294)
  t299 = (v8302 >> 0x20)
  t300 = (v8311 >> 0x3c)
  t301 = (v8304 >> (zext<64>(extract<7:0>(v8313)) & 0x3f))
  t302 = (v8320 ^ v8298)
  t303 = (v8329 * v8294)
  t304 = (v8336 ^ v8292)
  t305 = (v8290 << 0x24)
  t306 = (v8347 | v8186)
  t307 = (v8374 * v8340)
  t308 = (v8380 ^ v8292)
  t309 = (v8382 ^ v8376)
  t310 = (v8340 * v8327)
  t311 = (v8400 - v8396)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v3179)
  t397 = extract<55:48>(v3179)
  t398 = extract<47:40>(v3179)
  t399 = extract<39:32>(v3179)
  t400 = extract<31:24>(v3179)
  t401 = extract<23:16>(v3179)
  t402 = extract<15:8>(v3179)
  t403 = (extract<31:0>(v3179) >> 0x1f)
  t404 = extract<63:56>(v3245)
  t405 = extract<55:48>(v3245)
  t406 = extract<47:40>(v3245)
  t407 = extract<39:32>(v3245)
  t408 = extract<31:24>(v3245)
  t409 = extract<23:16>(v3245)
  t410 = extract<15:8>(v3245)
  t411 = extract<31:0>(v3369)
  t412 = extract<63:56>(v3422)
  t413 = extract<55:48>(v3422)
  t414 = extract<47:40>(v3422)
  t415 = extract<39:32>(v3422)
  t416 = extract<31:24>(v3422)
  t417 = extract<23:16>(v3422)
  t418 = extract<15:8>(v3422)
  t419 = extract<31:0>(v3469)
  t420 = extract<31:0>(v3542)
  t421 = extract<31:0>(v3614)
  t422 = extract<31:0>(v3724)
  t423 = (v3763 - v3770)
  t424 = extract<31:0>(v3808)
  t425 = (extract<31:0>(v3787) & extract<31:0>(v3707))
  t426 = extract<63:56>(v3854)
  t427 = extract<55:48>(v3854)
  t428 = extract<47:40>(v3854)
  t429 = extract<39:32>(v3854)
  t430 = extract<31:24>(v3853)
  t431 = extract<23:16>(v3853)
  t432 = extract<15:8>(v3853)
  t433 = extract<31:0>(v3889)
  t434 = extract<31:0>(v3963)
  t435 = extract<31:0>(v4099)
  t436 = (v4145 - v4152)
  t437 = (0x1 & ((v4078 == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v4166)
  t439 = (extract<31:0>(v4164) & v4167)
  t440 = extract<63:56>(v4171)
  t441 = extract<55:48>(v4171)
  t442 = extract<47:40>(v4171)
  t443 = extract<39:32>(v4171)
  t444 = extract<31:24>(v4170)
  t445 = extract<23:16>(v4170)
  t446 = extract<15:8>(v4170)
  t447 = extract<31:0>(v4208)
  t448 = extract<63:56>(v4292)
  t449 = extract<55:48>(v4292)
  t450 = extract<47:40>(v4292)
  t451 = extract<39:32>(v4292)
  t452 = extract<31:24>(v4292)
  t453 = extract<23:16>(v4292)
  t454 = extract<15:8>(v4292)
  t455 = extract<63:56>(v4574)
  t456 = extract<55:48>(v4574)
  t457 = extract<47:40>(v4574)
  t458 = extract<39:32>(v4574)
  t459 = extract<31:24>(v4574)
  t460 = extract<23:16>(v4574)
  t461 = extract<15:8>(v4574)
  t462 = extract<63:56>(v5368)
  t463 = extract<55:48>(v5368)
  t464 = extract<47:40>(v5368)
  t465 = extract<39:32>(v5368)
  t466 = extract<31:24>(v5368)
  t467 = extract<23:16>(v5368)
  t468 = extract<15:8>(v5368)
  t469 = extract<31:0>(v3789)
  t470 = (v5387 & 0x234e8065)
  t471 = (v5390 + v5390)
  t472 = (extract<31:0>(v5441) & 0x30c11c35)
  t473 = (v5423 - v5407)
  t474 = (extract<31:0>(v5432) + zext<?>(v5458))
  t475 = (v5423 - v5473)
  t476 = (v5464 - (v5448 + zext<?>(v5482)))
  t477 = (v5488 + 0x18608e1a)
  t478 = extract<63:56>(v5522)
  t479 = extract<55:48>(v5522)
  t480 = extract<47:40>(v5522)
  t481 = extract<39:32>(v5522)
  t482 = extract<31:24>(v5522)
  t483 = extract<23:16>(v5522)
  t484 = extract<15:8>(v5522)
  t485 = (v5555 & 0x14bec0)
  t486 = (v5558 + v5558)
  t487 = extract<31:0>((v3789 + v5575))
  t488 = (v5577 & 0x3fffff)
  t489 = -(v5566)
  t490 = extract<31:0>((v3789 + v5591))
  t491 = (v5599 + 0x34bec0)
  t492 = (v5602 & 0x3fffff)
  t493 = (extract<31:0>(v5630) & 0x1fb3a9)
  t494 = (v5582 - 0x34bec0)
  t495 = (v5611 - v5582)
  t496 = (extract<31:0>(v5621) + extract<31:0>(v5660))
  t497 = extract<31:0>((v5680 + v5688))
  t498 = (v5690 & 0x3fffff)
  t499 = (v5690 - v5637)
  t500 = (v5703 - extract<31:0>(v5677))
  t501 = (0x3fffff & v5712)
  t502 = (extract<31:0>(v5754) & 0xa30c6)
  t503 = (v5695 - 0xfd9d4)
  t504 = (v5679 & 0x3fffff)
  t505 = (extract<31:0>(v5800) & extract<31:0>(v5660))
  t506 = (v5802 | extract<31:0>(v5784))
  t507 = (v5721 - v5695)
  t508 = (v5637 + extract<31:0>(v5677))
  t509 = -(v5835)
  t510 = (v5844 & 0x3fffff)
  t511 = (extract<31:0>(v5867) & extract<31:0>(v5677))
  t512 = (v5869 | extract<31:0>(v5833))
  t513 = (v5877 | v5761)
  t514 = (v5810 + extract<31:0>(v5745))
  t515 = (v5893 - v5885)
  t516 = (v5902 + 0xd1863)
  t517 = extract<63:56>(v5974)
  t518 = extract<55:48>(v5974)
  t519 = extract<47:40>(v5974)
  t520 = extract<39:32>(v5974)
  t521 = extract<31:24>(v5974)
  t522 = extract<23:16>(v5974)
  t523 = extract<15:8>(v5974)
  t524 = extract<63:56>(v5992)
  t525 = extract<55:48>(v5992)
  t526 = extract<47:40>(v5992)
  t527 = extract<39:32>(v5992)
  t528 = extract<31:24>(v5992)
  t529 = extract<23:16>(v5992)
  t530 = extract<15:8>(v5992)
  t531 = (v6027 & 0x3ffffff)
  t532 = (v6038 & 0x1f42014)
  t533 = (v6041 + v6041)
  t534 = extract<31:0>((0x3f42014 + v3789))
  t535 = (v6058 & 0x3ffffff)
  t536 = -(v6049)
  t537 = extract<31:0>((v3789 + v6070))
  t538 = (v6078 + 0x3f42014)
  t539 = (v6081 & 0x3ffffff)
  t540 = extract<31:0>(v6100)
  t541 = (v6107 & 0x3ffffff)
  t542 = (extract<31:0>(v6120) & 0x3fd4e4b)
  t543 = (v6090 - v6061)
  t544 = (v6061 - v6030)
  t545 = ((extract<31:0>(v6100) + 0x3fea725) + zext<?>(v6154))
  t546 = (v6160 - v6127)
  t547 = (v6171 - extract<31:0>(v6150))
  t548 = (v6180 & 0x3ffffff)
  t549 = (extract<31:0>(v6224) & 0x641)
  t550 = (v6160 & 0x3ffffff)
  t551 = (v6207 - v6239)
  t552 = (v6127 + extract<31:0>(v6150))
  t553 = -(v6264)
  t554 = (v6273 & 0x3ffffff)
  t555 = (extract<31:0>(v6296) & extract<31:0>(v6150))
  t556 = (v6298 | extract<31:0>(v6262))
  t557 = (v6306 + v6231)
  t558 = (v6239 - v6110)
  t559 = (extract<31:0>(v6331) - v6314)
  t560 = (v6339 + 0xb20)
  t561 = extract<63:56>(v6466)
  t562 = extract<55:48>(v6466)
  t563 = extract<47:40>(v6466)
  t564 = extract<39:32>(v6466)
  t565 = extract<31:24>(v6466)
  t566 = extract<23:16>(v6466)
  t567 = extract<15:8>(v6466)
  t568 = extract<63:56>(v6749)
  t569 = extract<55:48>(v6749)
  t570 = extract<47:40>(v6749)
  t571 = extract<39:32>(v6749)
  t572 = extract<31:24>(v6749)
  t573 = extract<23:16>(v6749)
  t574 = extract<15:8>(v6749)
  t575 = extract<63:56>(v6880)
  t576 = extract<55:48>(v6880)
  t577 = extract<47:40>(v6880)
  t578 = extract<39:32>(v6880)
  t579 = extract<31:24>(v6880)
  t580 = extract<23:16>(v6880)
  t581 = extract<15:8>(v6880)
  t582 = extract<63:56>(v6893)
  t583 = extract<55:48>(v6893)
  t584 = extract<47:40>(v6893)
  t585 = extract<39:32>(v6893)
  t586 = extract<31:24>(v6893)
  t587 = extract<23:16>(v6893)
  t588 = extract<15:8>(v6893)
  t589 = extract<63:56>(v7224)
  t590 = extract<55:48>(v7224)
  t591 = extract<47:40>(v7224)
  t592 = extract<39:32>(v7224)
  t593 = extract<31:24>(v7224)
  t594 = extract<23:16>(v7224)
  t595 = extract<15:8>(v7224)
  t596 = extract<63:56>(v7239)
  t597 = extract<55:48>(v7239)
  t598 = extract<47:40>(v7239)
  t599 = extract<39:32>(v7239)
  t600 = extract<31:24>(v7239)
  t601 = extract<23:16>(v7239)
  t602 = extract<15:8>(v7239)
  t603 = extract<63:56>(v7385)
  t604 = extract<55:48>(v7385)
  t605 = extract<47:40>(v7385)
  t606 = extract<39:32>(v7385)
  t607 = extract<31:24>(v7385)
  t608 = extract<23:16>(v7385)
  t609 = extract<15:8>(v7385)
  t610 = extract<63:56>(v7595)
  t611 = extract<55:48>(v7595)
  t612 = extract<47:40>(v7595)
  t613 = extract<39:32>(v7595)
  t614 = extract<31:24>(v7595)
  t615 = extract<23:16>(v7595)
  t616 = extract<15:8>(v7595)
  t617 = extract<63:56>(v7661)
  t618 = extract<55:48>(v7661)
  t619 = extract<47:40>(v7661)
  t620 = extract<39:32>(v7661)
  t621 = extract<31:24>(v7661)
  t622 = extract<23:16>(v7661)
  t623 = extract<15:8>(v7661)
  t624 = extract<63:56>(v7467)
  t625 = extract<55:48>(v7467)
  t626 = extract<47:40>(v7467)
  t627 = extract<39:32>(v7467)
  t628 = extract<31:24>(v7467)
  t629 = extract<23:16>(v7467)
  t630 = extract<15:8>(v7467)
  t631 = extract<63:56>(v7864)
  t632 = extract<55:48>(v7864)
  t633 = extract<47:40>(v7864)
  t634 = extract<39:32>(v7864)
  t635 = extract<31:24>(v7864)
  t636 = extract<23:16>(v7864)
  t637 = extract<15:8>(v7864)
  t638 = extract<63:56>(v7907)
  t639 = extract<55:48>(v7907)
  t640 = extract<47:40>(v7907)
  t641 = extract<39:32>(v7907)
  t642 = extract<31:24>(v7907)
  t643 = extract<23:16>(v7907)
  t644 = extract<15:8>(v7907)
  t645 = extract<63:56>(v8168)
  t646 = extract<55:48>(v8168)
  t647 = extract<47:40>(v8168)
  t648 = extract<39:32>(v8168)
  t649 = extract<31:24>(v8168)
  t650 = extract<23:16>(v8168)
  t651 = extract<15:8>(v8168)
  t652 = extract<63:56>(v8176)
  t653 = extract<55:48>(v8176)
  t654 = extract<47:40>(v8176)
  t655 = extract<39:32>(v8176)
  t656 = extract<31:24>(v8176)
  t657 = extract<23:16>(v8176)
  t658 = extract<15:8>(v8176)
  t659 = extract<63:56>(v8208)
  t660 = extract<55:48>(v8208)
  t661 = extract<47:40>(v8208)
  t662 = extract<39:32>(v8208)
  t663 = extract<31:24>(v8208)
  t664 = extract<23:16>(v8208)
  t665 = extract<15:8>(v8208)
  t666 = extract<63:56>(v8206)
  t667 = extract<55:48>(v8206)
  t668 = extract<47:40>(v8206)
  t669 = extract<39:32>(v8206)
  t670 = extract<31:24>(v8206)
  t671 = extract<23:16>(v8206)
  t672 = extract<15:8>(v8206)
  t673 = extract<63:56>(v8162)
  t674 = extract<55:48>(v8162)
  t675 = extract<47:40>(v8162)
  t676 = extract<39:32>(v8162)
  t677 = extract<31:24>(v8162)
  t678 = extract<23:16>(v8162)
  t679 = extract<15:8>(v8162)
  t680 = extract<7:0>(v8402)
  t681 = (0x2 * extract<7:0>(v8402))
  t682 = (0x3 * extract<7:0>(v8402))
  t683 = (0x4 * extract<7:0>(v8402))
  t684 = (0x5 * extract<7:0>(v8402))
  t685 = (0x6 * extract<7:0>(v8402))
  t686 = (0x7 * extract<7:0>(v8402))
  t687 = (0x8 * extract<7:0>(v8402))
  t688 = (0x9 * extract<7:0>(v8402))
  t689 = (0xa * extract<7:0>(v8402))
  t690 = (0xb * extract<7:0>(v8402))
  t691 = (0xc * extract<7:0>(v8402))
  t692 = (0xd * extract<7:0>(v8402))
  t693 = (0xe * extract<7:0>(v8402))
  t694 = (0xf * extract<7:0>(v8402))
  t695 = (0x10 * extract<7:0>(v8402))
  t696 = (0x11 * extract<7:0>(v8402))
  t697 = (0x12 * extract<7:0>(v8402))
  t698 = (0x13 * extract<7:0>(v8402))
  t699 = (0x14 * extract<7:0>(v8402))
  t700 = (0x15 * extract<7:0>(v8402))
  t701 = (0x16 * extract<7:0>(v8402))
  t702 = (0x17 * extract<7:0>(v8402))
  t703 = (0x18 * extract<7:0>(v8402))
  t704 = (0x19 * extract<7:0>(v8402))
  t705 = (0x1a * extract<7:0>(v8402))
  t706 = (0x1b * extract<7:0>(v8402))
  t707 = (0x1c * extract<7:0>(v8402))
  t708 = (0x1d * extract<7:0>(v8402))
  t709 = (0x1e * extract<7:0>(v8402))
  t710 = (0x1f * extract<7:0>(v8402))
  t711 = (0x20 * extract<7:0>(v8402))
  t712 = (0x21 * extract<7:0>(v8402))
  t713 = (0x22 * extract<7:0>(v8402))
  t714 = (0x23 * extract<7:0>(v8402))
  t715 = (0x24 * extract<7:0>(v8402))
  t716 = (0x25 * extract<7:0>(v8402))
  t717 = (0x26 * extract<7:0>(v8402))
  t718 = (0x27 * extract<7:0>(v8402))
  t719 = (0x28 * extract<7:0>(v8402))
  t720 = (0x29 * extract<7:0>(v8402))
  t721 = (0x2a * extract<7:0>(v8402))
  t722 = (0x2b * extract<7:0>(v8402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f332e6: mov rax, qword ptr [r12]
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

    // 0x140ae8862: imul rdx, rdi
    rdx = v2960;

    // 0x140ae8899: imul rdi, rsi
    rdi = v3018;

    // 0x140ae88d7: imul rdi, r12
    rdi = v3093;

    // 0x140ae88fb: mov rdx, qword ptr [r11 + 0xc0]
    rdx = v2390;

    // 0x140ae891c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x140ae892a: mov rdi, rsi
    rdi = v2989;

    // 0x140ae8931: imul r9, rsi
    r9 = v3132;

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
    rax = v3192;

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

    // 0x140ae8d78: imul r9, rdx
    r9 = v4542;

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
    r15 = t125;

    // 0x140ae8e25: add r8, r15
    r8 = t126;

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

    // 0x140ae8ef9: lea rbx, [r9 + r8]
    rbx = v4574;

    // 0x140ae8efd: mov r9, qword ptr [rbp - 0x20]
    r9 = v4292;

    // 0x140ae8f01: add rbx, r9
    rbx = t127;

    // 0x140ae8f0e: sub r15, rbx
    r15 = t128;

    // 0x140ae8f18: imul r15, rdx
    r15 = v5058;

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
    rax = t129;

    // 0x140ae8fba: sub rax, qword ptr [rbp - 0x28]
    rax = t130;

    // 0x140ae8fbe: sub rax, r8
    rax = v5289;

    // 0x140ae8fc1: sub rax, r15
    rax = t131;

    // 0x140ae8fce: add rcx, rax
    rcx = t132;

    // 0x140ae8fd1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3247;

    // 0x140ae8fd5: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140ae8fdc: add rbx, rax
    rbx = t133;

    // 0x140ae8fdf: add rbx, r15
    rbx = t134;

    // 0x140ae8fec: add rax, rbx
    rax = t135;

    // 0x140ae8ff3: add rax, rcx
    rax = v5356;

    // 0x140ae8ffa: mov ecx, r10d
    rcx = t136;

    // 0x140ae8ffd: and ecx, 0x234e8065
    rcx = t137;

    // 0x140ae9003: add ecx, ecx
    rcx = t138;

    // 0x140ae900f: lea rax, [r10 + r9]
    rax = t139;

    // 0x140ae9013: mov rdx, rax
    rdx = v5409;

    // 0x140ae9016: sub rax, rcx
    rax = t140;

    // 0x140ae9023: and rdx, r8
    rdx = t141;

    // 0x140ae9026: mov rdi, r10
    rdi = v3789;

    // 0x140ae9029: shr rdi, 0x22
    rdi = t142;

    // 0x140ae902d: mov rcx, r10
    rcx = v3789;

    // 0x140ae9030: shr rcx, 0x21
    rcx = t143;

    // 0x140ae9034: and ecx, 0x30c11c35
    rcx = t144;

    // 0x140ae903d: adc edi, 0
    rdi = t145;

    // 0x140ae9040: and rax, r8
    rax = t146;

    // 0x140ae9046: sbb edi, ecx
    rdi = t147;

    // 0x140ae9048: add edi, 0x18608e1a
    rdi = t148;

    // 0x140ae904e: shl rdi, 0x22
    rdi = t149;

    // 0x140ae9052: or rdi, rax
    rdi = t150;

    // 0x140ae9055: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x140ae9059: sub rax, rdi
    rax = t151;

    // 0x140ae9060: mov r8, qword ptr [rbp - 0x40]
    r8 = v3854;

    // 0x140ae9064: imul r8, rax
    r8 = t152;

    // 0x140ae9068: add rdi, r8
    rdi = t153;

    // 0x140ae906b: mov eax, r10d
    rax = t154;

    // 0x140ae906e: and eax, 0x14bec0
    rax = t155;

    // 0x140ae9073: add eax, eax
    rax = t156;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    r14 = t157;

    // 0x140ae9083: and r14d, edx
    r14 = t158;

    // 0x140ae9086: neg eax
    rax = t159;

    // 0x140ae9088: lea esi, [r10 + rax]
    rsi = t160;

    // 0x140ae908c: add esi, 0x34bec0
    rsi = t161;

    // 0x140ae9092: and esi, edx
    rsi = t162;

    // 0x140ae9094: mov r9, r10
    r9 = v3789;

    // 0x140ae9097: shr r9, 0x16
    r9 = t163;

    // 0x140ae909b: mov r11, r10
    r11 = v3789;

    // 0x140ae909e: shr r11, 0x15
    r11 = t164;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    r11 = t165;

    // 0x140ae90af: setb r15b
    r15 = t166;

    // 0x140ae90b8: seta bl
    rbx = t167;

    // 0x140ae90bb: add r9d, r15d
    r9 = t168;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    r14 = t169;

    // 0x140ae90c8: mov ecx, r14d
    rcx = t169;

    // 0x140ae90cb: and ecx, edx
    rcx = t170;

    // 0x140ae90cd: sub r14d, r11d
    r14 = t171;

    // 0x140ae90d0: sub r14d, ebx
    r14 = t172;

    // 0x140ae90d3: and edx, r14d
    rdx = t173;

    // 0x140ae90d6: shl r14, 0x16
    r14 = t174;

    // 0x140ae90da: or rsi, r14
    rsi = t175;

    // 0x140ae90dd: mov r13, r10
    r13 = v3789;

    // 0x140ae90e0: shr r13, 0x2c
    r13 = t176;

    // 0x140ae90e4: mov r14, r10
    r14 = v3789;

    // 0x140ae90e7: shr r14, 0x2b
    r14 = t177;

    // 0x140ae90eb: and r14d, 0xa30c6
    r14 = t178;

    // 0x140ae90f7: setb al
    rax = t179;

    // 0x140ae9104: sete r12b
    r12 = t180;

    // 0x140ae9108: and r12d, r15d
    r12 = t181;

    // 0x140ae910b: or r12d, eax
    r12 = t182;

    // 0x140ae9112: seta al
    rax = t183;

    // 0x140ae9115: add r11d, ebx
    r11 = t184;

    // 0x140ae9118: neg r11d
    r11 = t185;

    // 0x140ae9124: sete cl
    rcx = t186;

    // 0x140ae9127: and ecx, ebx
    rcx = t187;

    // 0x140ae9129: or ecx, eax
    rcx = t188;

    // 0x140ae912b: or ecx, r14d
    rcx = t189;

    // 0x140ae912e: add r12d, r13d
    r12 = t190;

    // 0x140ae9131: sub r12d, ecx
    r12 = t191;

    // 0x140ae913e: and rdx, rsi
    rdx = t192;

    // 0x140ae9141: add r12d, 0xd1863
    r12 = t193;

    // 0x140ae9148: shl r12, 0x2c
    r12 = t194;

    // 0x140ae914c: or rdx, r12
    rdx = t195;

    // 0x140ae914f: mov rcx, qword ptr [rbp - 8]
    rcx = v5522;

    // 0x140ae9153: sub rcx, r8
    rcx = t196;

    // 0x140ae9156: sub rdx, rdi
    rdx = t197;

    // 0x140ae9159: imul rdx, qword ptr [rbp - 0x48]
    rdx = v5953;

    // 0x140ae915e: mov rax, qword ptr [rbp - 0x10]
    rax = v4736;

    // 0x140ae9162: or rax, qword ptr [rbp - 0x30]
    rax = v4561;

    // 0x140ae9166: or rax, qword ptr [rbp - 0x38]
    rax = t198;

    // 0x140ae9171: sub rcx, rdx
    rcx = t199;

    // 0x140ae9178: imul rcx, rax
    rcx = t200;

    // 0x140ae917c: lea rsi, [rdi + rdx]
    rsi = t201;

    // 0x140ae9180: add rsi, rcx
    rsi = t202;

    // 0x140ae9188: mov eax, r10d
    rax = t203;

    // 0x140ae918b: and eax, ebx
    rax = t204;

    // 0x140ae918d: mov r8d, r10d
    r8 = t205;

    // 0x140ae9190: and r8d, 0x1f42014
    r8 = t206;

    // 0x140ae9197: add r8d, r8d
    r8 = t207;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    r14 = t208;

    // 0x140ae91a1: and r14d, ebx
    r14 = t209;

    // 0x140ae91a4: neg r8d
    r8 = t210;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    r11 = t211;

    // 0x140ae91ab: add r11d, 0x3f42014
    r11 = t212;

    // 0x140ae91b2: and r11d, ebx
    r11 = t213;

    // 0x140ae91b5: mov r15, r10
    r15 = v3789;

    // 0x140ae91b8: shr r15, 0x1a
    r15 = t214;

    // 0x140ae91bc: mov r12d, r15d
    r12 = t215;

    // 0x140ae91bf: and r12d, ebx
    r12 = t216;

    // 0x140ae91c2: mov r9, r10
    r9 = v3789;

    // 0x140ae91c5: shr r9, 0x19
    r9 = t217;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    r9 = t218;

    // 0x140ae91d5: seta bl
    rbx = t219;

    // 0x140ae91db: adc r15d, 0x3fea725
    r15 = t220;

    // 0x140ae91e2: mov eax, r15d
    rax = t220;

    // 0x140ae91e5: sub eax, r9d
    rax = t221;

    // 0x140ae91e8: sub eax, ebx
    rax = t222;

    // 0x140ae91ea: mov r8d, eax
    r8 = t222;

    // 0x140ae91ed: shl rax, 0x1a
    rax = t223;

    // 0x140ae91f1: or r11, rax
    r11 = t224;

    // 0x140ae91f9: and r8d, eax
    r8 = t225;

    // 0x140ae91fc: mov r13, r10
    r13 = v3789;

    // 0x140ae91ff: shr r13, 0x34
    r13 = t226;

    // 0x140ae9203: shr r10, 0x33
    r10 = t227;

    // 0x140ae9207: and r10d, 0x641
    r10 = t228;

    // 0x140ae920e: and r15d, eax
    r15 = t229;

    // 0x140ae9216: seta al
    rax = t230;

    // 0x140ae9219: add r9d, ebx
    r9 = t231;

    // 0x140ae921c: neg r9d
    r9 = t232;

    // 0x140ae9229: sete r8b
    r8 = t233;

    // 0x140ae922d: and r8d, ebx
    r8 = t234;

    // 0x140ae9230: or r8d, eax
    r8 = t235;

    // 0x140ae9233: add r8d, r10d
    r8 = t236;

    // 0x140ae9239: adc r13w, 0
    r13 = t237;

    // 0x140ae923e: sub r13d, r8d
    r13 = t238;

    // 0x140ae9241: add r13d, 0xb20
    r13 = t239;

    // 0x140ae9248: shl r13, 0x34
    r13 = t240;

    // 0x140ae9256: and r11, rax
    r11 = t241;

    // 0x140ae9259: or r11, r13
    r11 = t242;

    // 0x140ae925c: sub r11, rdi
    r11 = t243;

    // 0x140ae925f: sub r11, rdx
    r11 = t244;

    // 0x140ae9262: sub r11, rcx
    r11 = t245;

    // 0x140ae9265: mov rax, qword ptr [rbp - 8]
    rax = v5992;

    // 0x140ae9269: sub rax, rcx
    rax = t246;

    // 0x140ae926c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5066;

    // 0x140ae9270: imul r11, r9
    r11 = v6396;

    // 0x140ae9274: add rsi, r11
    rsi = t247;

    // 0x140ae9277: sub rax, r11
    rax = t248;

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
    r10 = t249;

    // 0x140ae9365: mov rax, r10
    rax = v6733;

    // 0x140ae9368: or rax, qword ptr [rbp - 0x30]
    rax = t250;

    // 0x140ae936c: or rax, qword ptr [rbp - 0x10]
    rax = v6742;

    // 0x140ae9377: or rax, qword ptr [rbp - 0x38]
    rax = t251;

    // 0x140ae937b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3247;

    // 0x140ae937f: mov r14, qword ptr [rbx + 0x30]
    r14 = v2050;

    // 0x140ae9383: sub r14, r8
    r14 = t252;

    // 0x140ae9386: imul r14, rax
    r14 = t253;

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
    r12 = t254;

    // 0x140ae9525: mov r15, qword ptr [rbp - 0x78]
    r15 = v6846;

    // 0x140ae9529: imul r12, r15
    r12 = v7363;

    // 0x140ae952d: add r12, r14
    r12 = t255;

    // 0x140ae9530: add r12, r8
    r12 = t256;

    // 0x140ae9537: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x140ae9545: or rdx, qword ptr [rbp - 0xc8]
    rdx = v2874;

    // 0x140ae9559: mov r14, qword ptr [rbp - 0x10]
    r14 = v4736;

    // 0x140ae955d: or rdx, r14
    rdx = v7435;

    // 0x140ae9560: or rdx, r15
    rdx = v7371;

    // 0x140ae9563: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3179;

    // 0x140ae956a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4389;

    // 0x140ae9571: sub r9, rdi
    r9 = t257;

    // 0x140ae9574: imul r9, rdx
    r9 = v7455;

    // 0x140ae9578: add r9, rdi
    r9 = t258;

    // 0x140ae9598: imul rsi, rdx
    rsi = v7485;

    // 0x140ae95d4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2792;

    // 0x140ae95e4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6880;

    // 0x140ae95e8: sub rdi, rsi
    rdi = t259;

    // 0x140ae95eb: imul rdi, r15
    rdi = v7583;

    // 0x140ae95ef: add rdi, rsi
    rdi = t260;

    // 0x140ae9603: imul rsi, rdx
    rsi = v7614;

    // 0x140ae9620: mov rdx, rax
    rdx = v7566;

    // 0x140ae9623: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6893;

    // 0x140ae962a: sub rdx, rsi
    rdx = t261;

    // 0x140ae962d: imul rdx, r15
    rdx = v7649;

    // 0x140ae9631: add rdx, rsi
    rdx = t262;

    // 0x140ae9652: sub r11, rdx
    r11 = t263;

    // 0x140ae965f: lea rsi, [r11 + r8]
    rsi = t264;

    // 0x140ae9663: imul rsi, qword ptr [rbp - 0x40]
    rsi = t265;

    // 0x140ae9668: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3245;

    // 0x140ae966f: sub r9, rdx
    r9 = t266;

    // 0x140ae9672: lea rdi, [r9 + r8]
    rdi = t267;

    // 0x140ae9676: sub r8, rsi
    r8 = t268;

    // 0x140ae9679: add r9, r8
    r9 = t269;

    // 0x140ae967c: imul r9, qword ptr [rbp - 0x48]
    r9 = v7744;

    // 0x140ae9681: add r11, r8
    r11 = t270;

    // 0x140ae9684: sub r11, r9
    r11 = t271;

    // 0x140ae9687: imul r11, qword ptr [rbp - 0x98]
    r11 = t272;

    // 0x140ae969b: add rax, r8
    rax = t273;

    // 0x140ae969e: sub rax, r9
    rax = t274;

    // 0x140ae96a1: sub rax, r11
    rax = t275;

    // 0x140ae96a4: imul rax, r15
    rax = v7822;

    // 0x140ae96a8: mov r8, qword ptr [rbp - 0x38]
    r8 = v4171;

    // 0x140ae96ac: or r15, r8
    r15 = t276;

    // 0x140ae96af: or r15, qword ptr [rbp - 0x90]
    r15 = t277;

    // 0x140ae96b6: imul r15, rdi
    r15 = t278;

    // 0x140ae96c7: add r15, rcx
    r15 = t279;

    // 0x140ae96d1: add rsi, rcx
    rsi = t280;

    // 0x140ae96d4: add rsi, r9
    rsi = t281;

    // 0x140ae96d7: add rsi, r11
    rsi = t282;

    // 0x140ae96da: add rsi, rax
    rsi = t283;

    // 0x140ae9703: mov r9, qword ptr [rbp - 0x58]
    r9 = v5188;

    // 0x140ae970b: add rcx, rax
    rcx = v7938;

    // 0x140ae9715: or r10, r8
    r10 = t284;

    // 0x140ae9722: imul rax, r10
    rax = t285;

    // 0x140ae9730: imul r10, rcx
    r10 = t286;

    // 0x140ae973e: add rcx, r10
    rcx = t287;

    // 0x140ae9741: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7992;

    // 0x140ae9746: sub r10, rcx
    r10 = t288;

    // 0x140ae9753: add rdx, r10
    rdx = t289;

    // 0x140ae975a: sub r10, rdx
    r10 = v8004;

    // 0x140ae9767: add rsi, r10
    rsi = t290;

    // 0x140ae976a: imul rsi, qword ptr [rbp - 0x68]
    rsi = v8036;

    // 0x140ae976f: sub r10, rsi
    r10 = t291;

    // 0x140ae977c: add rdi, r10
    rdi = t292;

    // 0x140ae9783: add rax, qword ptr [rbp - 0xe8]
    rax = t293;

    // 0x140ae978a: add rax, rcx
    rax = t294;

    // 0x140ae978d: add rax, rdx
    rax = v8078;

    // 0x140ae9790: add rax, rsi
    rax = t295;

    // 0x140ae9793: add rax, rdi
    rax = v8094;

    // 0x140ae97a0: add rcx, rax
    rcx = t296;

    // 0x140ae97a3: add rcx, qword ptr [rbp - 0x20]
    rcx = t297;

    // 0x140ae97a7: mov r12, rbx
    r12 = v7226;

    // 0x140ae97b1: pop rbp
    rbp = v2057;

    // 0x14044b432: mov rsp, r12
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

    // 0x140023595: mov rsi, rdx
    rsi = v8212;

    // 0x140023598: mov rax, rcx
    rax = v8156;

    // 0x1400235a5: mov r10, rcx
    r10 = v8156;

    // 0x1400235a8: imul r10, rdx
    r10 = t298;

    // 0x1400235ac: mov rbx, r10
    rbx = v8298;

    // 0x1400235af: shr rbx, 0x20
    rbx = t299;

    // 0x1400235b3: mov rcx, r10
    rcx = v8298;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t300;

    // 0x1400235ba: shr rbx, cl
    rbx = t301;

    // 0x1400235c7: xor rbx, r10
    rbx = t302;

    // 0x1400235ca: imul rbx, rdx
    rbx = t303;

    // 0x1400235ce: xor rbx, rax
    rbx = t304;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t305;

    // 0x1400235d5: or rsi, r9
    rsi = t306;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t307;

    // 0x1400235fc: xor rdi, rax
    rdi = t308;

    // 0x1400235ff: xor rdi, rdx
    rdi = t309;

    // 0x140023602: imul rbx, rcx
    rbx = t310;

    // 0x14002360d: sub rax, rbx
    rax = t311;

    // 0x140023610: mov rcx, rdi
    rcx = v8389;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1403d19f3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f332f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f33308: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ae87a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ae87df: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7151758e10631e7a;

    // 0x140ae8813: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3f7df4829558f799;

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
    *(bytes<0>*)<sym> = 0x3f7df4829558f79a;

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
    *(bytes<0>*)<sym> = 0x16a403d319537f30;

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
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v3179;

    // 0x140ae892d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2989;

    // 0x140ae8938: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x2;
    *(uint8_t*)0x7fff001fed79 = 0x35;
    *(uint64_t*)0x7fff001fed78 = v3209;

    // 0x140ae894c: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t403;

    // 0x140ae8966: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t404;
    *(uint8_t*)0x7fff001fed5e = t405;
    *(uint8_t*)0x7fff001fed5d = t406;
    *(uint8_t*)0x7fff001fed5c = t407;
    *(uint8_t*)0x7fff001fed5b = t408;
    *(uint8_t*)0x7fff001fed5a = t409;
    *(uint8_t*)0x7fff001fed59 = t410;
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
    *(bytes<0>*)<sym> = t411;

    // 0x140ae89d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t412;
    *(uint8_t*)0x7fff001fed86 = t413;
    *(uint8_t*)0x7fff001fed85 = t414;
    *(uint8_t*)0x7fff001fed84 = t415;
    *(uint8_t*)0x7fff001fed83 = t416;
    *(uint8_t*)0x7fff001fed82 = t417;
    *(uint8_t*)0x7fff001fed81 = t418;
    *(uint64_t*)0x7fff001fed80 = v3422;

    // 0x140ae8a05: mov ecx, edx
    *(bytes<0>*)<sym> = t419;

    // 0x140ae8a44: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x140ae8a83: mov ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x140ae8aae: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0xdb;
    *(uint8_t*)0x7fff001fede6 = 0x3e;
    *(uint8_t*)0x7fff001fede5 = 0xdc;
    *(uint8_t*)0x7fff001fede4 = 0x39;
    *(uint32_t*)0x7fff001fede4 = 0xdb3edc39;

    // 0x140ae8ad9: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x140ae8af4: cmp r14, rax
    *(bytes<0>*)<sym> = t423;

    // 0x140ae8b2c: mov ecx, edx
    *(bytes<0>*)<sym> = t424;

    // 0x140ae8b31: and esi, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x140ae8b33: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t426;
    *(uint8_t*)0x7fff001fedf6 = t427;
    *(uint8_t*)0x7fff001fedf5 = t428;
    *(uint8_t*)0x7fff001fedf4 = t429;
    *(uint8_t*)0x7fff001fedf3 = t430;
    *(uint8_t*)0x7fff001fedf2 = t431;
    *(uint8_t*)0x7fff001fedf1 = t432;
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x140ae8b5a: mov ecx, edx
    *(bytes<0>*)<sym> = t433;

    // 0x140ae8b93: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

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
    *(bytes<0>*)<sym> = t435;

    // 0x140ae8c28: cmp r13, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x140ae8c33: movzx ecx, r12b
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x140ae8c37: and edx, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140ae8c3c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v4171;

    // 0x140ae8c63: mov ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x140ae8cb8: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xe5;
    *(uint8_t*)0x7fff001fedc6 = 0x33;
    *(uint8_t*)0x7fff001fedc5 = 0x70;
    *(uint8_t*)0x7fff001fedc4 = 0xcc;
    *(uint8_t*)0x7fff001fedc3 = 0xdb;
    *(uint8_t*)0x7fff001fedc2 = 0x3f;
    *(uint8_t*)0x7fff001fedc1 = 0x59;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x140ae8d6d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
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
    *(bytes<0>*)<sym> = 0xdffef90967f56c13;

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
    *(uint8_t*)0x7fff001fee0f = t455;
    *(uint8_t*)0x7fff001fee0e = t456;
    *(uint8_t*)0x7fff001fee0d = t457;
    *(uint8_t*)0x7fff001fee0c = t458;
    *(uint8_t*)0x7fff001fee0b = t459;
    *(uint8_t*)0x7fff001fee0a = t460;
    *(uint8_t*)0x7fff001fee09 = t461;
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
    *(bytes<0>*)<sym> = 0xcd3c31ed634a2247;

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
    *(uint8_t*)0x7fff001fed97 = 0x28;
    *(uint8_t*)0x7fff001fed96 = 0xb6;
    *(uint8_t*)0x7fff001fed95 = 0x17;
    *(uint8_t*)0x7fff001fed94 = 0x23;
    *(uint8_t*)0x7fff001fed93 = 0x88;
    *(uint8_t*)0x7fff001fed92 = 0xfa;
    *(uint8_t*)0x7fff001fed91 = 0xad;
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
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v5368;

    // 0x140ae8ffa: mov ecx, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae8ffd: and ecx, 0x234e8065
    *(bytes<0>*)<sym> = t470;

    // 0x140ae9003: add ecx, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x140ae9034: and ecx, 0x30c11c35
    *(bytes<0>*)<sym> = t472;

    // 0x140ae903a: cmp rdx, r9
    *(bytes<0>*)<sym> = t473;

    // 0x140ae903d: adc edi, 0
    *(bytes<0>*)<sym> = t474;

    // 0x140ae9043: cmp rdx, rax
    *(bytes<0>*)<sym> = t475;

    // 0x140ae9046: sbb edi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x140ae9048: add edi, 0x18608e1a
    *(bytes<0>*)<sym> = t477;

    // 0x140ae905c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t478;
    *(uint8_t*)0x7fff001fee2e = t479;
    *(uint8_t*)0x7fff001fee2d = t480;
    *(uint8_t*)0x7fff001fee2c = t481;
    *(uint8_t*)0x7fff001fee2b = t482;
    *(uint8_t*)0x7fff001fee2a = t483;
    *(uint8_t*)0x7fff001fee29 = t484;
    *(uint64_t*)0x7fff001fee28 = v5522;

    // 0x140ae906b: mov eax, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae906e: and eax, 0x14bec0
    *(bytes<0>*)<sym> = t485;

    // 0x140ae9073: add eax, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140ae907a: lea r14d, [r10 + rbx]
    *(bytes<0>*)<sym> = t487;

    // 0x140ae9083: and r14d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140ae9086: neg eax
    *(bytes<0>*)<sym> = t489;

    // 0x140ae9088: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t490;

    // 0x140ae908c: add esi, 0x34bec0
    *(bytes<0>*)<sym> = t491;

    // 0x140ae9092: and esi, edx
    *(bytes<0>*)<sym> = t492;

    // 0x140ae90a2: and r11d, 0x1fb3a9
    *(bytes<0>*)<sym> = t493;

    // 0x140ae90ac: cmp r14d, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x140ae90b5: cmp esi, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x140ae90bb: add r9d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x140ae90c4: lea r14d, [r9 + r12]
    *(bytes<0>*)<sym> = t497;

    // 0x140ae90cb: and ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140ae90cd: sub r14d, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x140ae90d0: sub r14d, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x140ae90d3: and edx, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x140ae90eb: and r14d, 0xa30c6
    *(bytes<0>*)<sym> = t502;

    // 0x140ae90f4: cmp ecx, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x140ae90fd: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t504;

    // 0x140ae9108: and r12d, r15d
    *(bytes<0>*)<sym> = t505;

    // 0x140ae910b: or r12d, eax
    *(bytes<0>*)<sym> = t506;

    // 0x140ae9110: cmp edx, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x140ae9115: add r11d, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x140ae9118: neg r11d
    *(bytes<0>*)<sym> = t509;

    // 0x140ae911d: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t510;

    // 0x140ae9127: and ecx, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x140ae9129: or ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x140ae912b: or ecx, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x140ae912e: add r12d, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x140ae9131: sub r12d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x140ae9141: add r12d, 0xd1863
    *(bytes<0>*)<sym> = t516;

    // 0x140ae916a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t517;
    *(uint8_t*)0x7fff001fed9e = t518;
    *(uint8_t*)0x7fff001fed9d = t519;
    *(uint8_t*)0x7fff001fed9c = t520;
    *(uint8_t*)0x7fff001fed9b = t521;
    *(uint8_t*)0x7fff001fed9a = t522;
    *(uint8_t*)0x7fff001fed99 = t523;
    *(uint64_t*)0x7fff001fed98 = v5974;

    // 0x140ae9174: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t524;
    *(uint8_t*)0x7fff001fee2e = t525;
    *(uint8_t*)0x7fff001fee2d = t526;
    *(uint8_t*)0x7fff001fee2c = t527;
    *(uint8_t*)0x7fff001fee2b = t528;
    *(uint8_t*)0x7fff001fee2a = t529;
    *(uint8_t*)0x7fff001fee29 = t530;
    *(uint64_t*)0x7fff001fee28 = v5992;

    // 0x140ae9188: mov eax, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae918b: and eax, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x140ae918d: mov r8d, r10d
    *(bytes<0>*)<sym> = t469;

    // 0x140ae9190: and r8d, 0x1f42014
    *(bytes<0>*)<sym> = t532;

    // 0x140ae9197: add r8d, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x140ae919a: lea r14d, [r10 + 0x3f42014]
    *(bytes<0>*)<sym> = t534;

    // 0x140ae91a1: and r14d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x140ae91a4: neg r8d
    *(bytes<0>*)<sym> = t536;

    // 0x140ae91a7: lea r11d, [r10 + r8]
    *(bytes<0>*)<sym> = t537;

    // 0x140ae91ab: add r11d, 0x3f42014
    *(bytes<0>*)<sym> = t538;

    // 0x140ae91b2: and r11d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x140ae91bc: mov r12d, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x140ae91bf: and r12d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x140ae91c9: and r9d, 0x3fd4e4b
    *(bytes<0>*)<sym> = t542;

    // 0x140ae91d2: cmp r11d, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x140ae91d8: cmp r14d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x140ae91db: adc r15d, 0x3fea725
    *(bytes<0>*)<sym> = t545;

    // 0x140ae91e5: sub eax, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x140ae91e8: sub eax, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x140ae91f9: and r8d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x140ae9207: and r10d, 0x641
    *(bytes<0>*)<sym> = t549;

    // 0x140ae920e: and r15d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x140ae9213: cmp r8d, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x140ae9219: add r9d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x140ae921c: neg r9d
    *(bytes<0>*)<sym> = t553;

    // 0x140ae9222: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t554;

    // 0x140ae922d: and r8d, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x140ae9230: or r8d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x140ae9233: add r8d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x140ae9236: cmp r15d, r12d
    *(bytes<0>*)<sym> = t558;

    // 0x140ae923e: sub r13d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x140ae9241: add r13d, 0xb20
    *(bytes<0>*)<sym> = t560;

    // 0x140ae92a6: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t561;
    *(uint8_t*)0x7fff001fee2e = t562;
    *(uint8_t*)0x7fff001fee2d = t563;
    *(uint8_t*)0x7fff001fee2c = t564;
    *(uint8_t*)0x7fff001fee2b = t565;
    *(uint8_t*)0x7fff001fee2a = t566;
    *(uint8_t*)0x7fff001fee29 = t567;
    *(uint64_t*)0x7fff001fee28 = v6466;

    // 0x140ae933c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9345: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6633;

    // 0x140ae9370: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t568;
    *(uint8_t*)0x7fff001feda6 = t569;
    *(uint8_t*)0x7fff001feda5 = t570;
    *(uint8_t*)0x7fff001feda4 = t571;
    *(uint8_t*)0x7fff001feda3 = t572;
    *(uint8_t*)0x7fff001feda2 = t573;
    *(uint8_t*)0x7fff001feda1 = t574;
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
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v6880;

    // 0x140ae93e7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v6893;

    // 0x140ae940d: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v6912;

    // 0x140ae9450: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9458: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9474: mov word ptr [rsi + rdi], r15w
    *(uint8_t*)0x7fff001fed41 = 0xdc;
    *(uint8_t*)0x7fff001fed40 = 0x39;
    *(uint16_t*)0x7fff001fed40 = 0xdc39;

    // 0x140ae94b5: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94c7: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94d0: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae94db: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t589;
    *(uint8_t*)0x7fff001fee46 = t590;
    *(uint8_t*)0x7fff001fee45 = t591;
    *(uint8_t*)0x7fff001fee44 = t592;
    *(uint8_t*)0x7fff001fee43 = t593;
    *(uint8_t*)0x7fff001fee42 = t594;
    *(uint8_t*)0x7fff001fee41 = t595;
    *(uint64_t*)0x7fff001fee40 = v7224;

    // 0x140ae94e2: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t596;
    *(uint8_t*)0x7fff001fee4e = t597;
    *(uint8_t*)0x7fff001fee4d = t598;
    *(uint8_t*)0x7fff001fee4c = t599;
    *(uint8_t*)0x7fff001fee4b = t600;
    *(uint8_t*)0x7fff001fee4a = t601;
    *(uint8_t*)0x7fff001fee49 = t602;
    *(uint64_t*)0x7fff001fee48 = v7239;

    // 0x140ae94f0: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ae9533: mov qword ptr [rbx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t603;
    *(uint8_t*)0x7fff001fee76 = t604;
    *(uint8_t*)0x7fff001fee75 = t605;
    *(uint8_t*)0x7fff001fee74 = t606;
    *(uint8_t*)0x7fff001fee73 = t607;
    *(uint8_t*)0x7fff001fee72 = t608;
    *(uint8_t*)0x7fff001fee71 = t609;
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
    *(uint8_t*)0x7fff001fef2f = t610;
    *(uint8_t*)0x7fff001fef2e = t611;
    *(uint8_t*)0x7fff001fef2d = t612;
    *(uint8_t*)0x7fff001fef2c = t613;
    *(uint8_t*)0x7fff001fef2b = t614;
    *(uint8_t*)0x7fff001fef2a = t615;
    *(uint8_t*)0x7fff001fef29 = t616;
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
    *(uint8_t*)0x7fff001fef3f = t617;
    *(uint8_t*)0x7fff001fef3e = t618;
    *(uint8_t*)0x7fff001fef3d = t619;
    *(uint8_t*)0x7fff001fef3c = t620;
    *(uint8_t*)0x7fff001fef3b = t621;
    *(uint8_t*)0x7fff001fef3a = t622;
    *(uint8_t*)0x7fff001fef39 = t623;
    *(uint64_t*)0x7fff001fef38 = v7661;

    // 0x140ae963b: mov qword ptr [rbx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v7467;

    // 0x140ae96ca: mov qword ptr [rbx + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t631;
    *(uint8_t*)0x7fff001fef96 = t632;
    *(uint8_t*)0x7fff001fef95 = t633;
    *(uint8_t*)0x7fff001fef94 = t634;
    *(uint8_t*)0x7fff001fef93 = t635;
    *(uint8_t*)0x7fff001fef92 = t636;
    *(uint8_t*)0x7fff001fef91 = t637;
    *(uint64_t*)0x7fff001fef90 = v7864;

    // 0x140ae96dd: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t638;
    *(uint8_t*)0x7fff001fefb6 = t639;
    *(uint8_t*)0x7fff001fefb5 = t640;
    *(uint8_t*)0x7fff001fefb4 = t641;
    *(uint8_t*)0x7fff001fefb3 = t642;
    *(uint8_t*)0x7fff001fefb2 = t643;
    *(uint8_t*)0x7fff001fefb1 = t644;
    *(uint64_t*)0x7fff001fefb0 = v7907;

    // 0x140ae970e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7952;

    // 0x14044b435: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14044b43a;

    // 0x14044b442: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14044b446;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t645;
    *(uint8_t*)0x7fff001feff6 = t646;
    *(uint8_t*)0x7fff001feff5 = t647;
    *(uint8_t*)0x7fff001feff4 = t648;
    *(uint8_t*)0x7fff001feff3 = t649;
    *(uint8_t*)0x7fff001feff2 = t650;
    *(uint8_t*)0x7fff001feff1 = t651;
    *(uint64_t*)0x7fff001feff0 = v8168;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t652;
    *(uint8_t*)0x7fff001fefee = t653;
    *(uint8_t*)0x7fff001fefed = t654;
    *(uint8_t*)0x7fff001fefec = t655;
    *(uint8_t*)0x7fff001fefeb = t656;
    *(uint8_t*)0x7fff001fefea = t657;
    *(uint8_t*)0x7fff001fefe9 = t658;
    *(uint64_t*)0x7fff001fefe8 = v8176;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t659;
    *(uint8_t*)0x7fff001fefe6 = t660;
    *(uint8_t*)0x7fff001fefe5 = t661;
    *(uint8_t*)0x7fff001fefe4 = t662;
    *(uint8_t*)0x7fff001fefe3 = t663;
    *(uint8_t*)0x7fff001fefe2 = t664;
    *(uint8_t*)0x7fff001fefe1 = t665;
    *(uint64_t*)0x7fff001fefe0 = v8208;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v8206;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff077 = t673;
    *(uint8_t*)0x7fff001ff076 = t674;
    *(uint8_t*)0x7fff001ff075 = t675;
    *(uint8_t*)0x7fff001ff074 = t676;
    *(uint8_t*)0x7fff001ff073 = t677;
    *(uint8_t*)0x7fff001ff072 = t678;
    *(uint8_t*)0x7fff001ff071 = t679;
    *(uint64_t*)0x7fff001ff070 = v8162;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x4e8f853cf57c1d1: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t680;
    *(uint8_t*)0x4e8f853cf57c1d1 = t680;

    // 0x4e8f853cf57c1d3: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t681;
    *(uint8_t*)0x4e8f853cf57c1d1 = t681;

    // 0x4e8f853cf57c1d5: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t682;
    *(uint8_t*)0x4e8f853cf57c1d1 = t682;

    // 0x4e8f853cf57c1d7: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t683;
    *(uint8_t*)0x4e8f853cf57c1d1 = t683;

    // 0x4e8f853cf57c1d9: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t684;
    *(uint8_t*)0x4e8f853cf57c1d1 = t684;

    // 0x4e8f853cf57c1db: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t685;
    *(uint8_t*)0x4e8f853cf57c1d1 = t685;

    // 0x4e8f853cf57c1dd: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t686;
    *(uint8_t*)0x4e8f853cf57c1d1 = t686;

    // 0x4e8f853cf57c1df: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t687;
    *(uint8_t*)0x4e8f853cf57c1d1 = t687;

    // 0x4e8f853cf57c1e1: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t688;
    *(uint8_t*)0x4e8f853cf57c1d1 = t688;

    // 0x4e8f853cf57c1e3: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t689;
    *(uint8_t*)0x4e8f853cf57c1d1 = t689;

    // 0x4e8f853cf57c1e5: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t690;
    *(uint8_t*)0x4e8f853cf57c1d1 = t690;

    // 0x4e8f853cf57c1e7: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t691;
    *(uint8_t*)0x4e8f853cf57c1d1 = t691;

    // 0x4e8f853cf57c1e9: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t692;
    *(uint8_t*)0x4e8f853cf57c1d1 = t692;

    // 0x4e8f853cf57c1eb: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t693;
    *(uint8_t*)0x4e8f853cf57c1d1 = t693;

    // 0x4e8f853cf57c1ed: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t694;
    *(uint8_t*)0x4e8f853cf57c1d1 = t694;

    // 0x4e8f853cf57c1ef: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t695;
    *(uint8_t*)0x4e8f853cf57c1d1 = t695;

    // 0x4e8f853cf57c1f1: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t696;
    *(uint8_t*)0x4e8f853cf57c1d1 = t696;

    // 0x4e8f853cf57c1f3: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t697;
    *(uint8_t*)0x4e8f853cf57c1d1 = t697;

    // 0x4e8f853cf57c1f5: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t698;
    *(uint8_t*)0x4e8f853cf57c1d1 = t698;

    // 0x4e8f853cf57c1f7: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t699;
    *(uint8_t*)0x4e8f853cf57c1d1 = t699;

    // 0x4e8f853cf57c1f9: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t700;
    *(uint8_t*)0x4e8f853cf57c1d1 = t700;

    // 0x4e8f853cf57c1fb: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t701;
    *(uint8_t*)0x4e8f853cf57c1d1 = t701;

    // 0x4e8f853cf57c1fd: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t702;
    *(uint8_t*)0x4e8f853cf57c1d1 = t702;

    // 0x4e8f853cf57c1ff: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t703;
    *(uint8_t*)0x4e8f853cf57c1d1 = t703;

    // 0x4e8f853cf57c201: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t704;
    *(uint8_t*)0x4e8f853cf57c1d1 = t704;

    // 0x4e8f853cf57c203: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t705;
    *(uint8_t*)0x4e8f853cf57c1d1 = t705;

    // 0x4e8f853cf57c205: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t706;
    *(uint8_t*)0x4e8f853cf57c1d1 = t706;

    // 0x4e8f853cf57c207: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t707;
    *(uint8_t*)0x4e8f853cf57c1d1 = t707;

    // 0x4e8f853cf57c209: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t708;
    *(uint8_t*)0x4e8f853cf57c1d1 = t708;

    // 0x4e8f853cf57c20b: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t709;
    *(uint8_t*)0x4e8f853cf57c1d1 = t709;

    // 0x4e8f853cf57c20d: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t710;
    *(uint8_t*)0x4e8f853cf57c1d1 = t710;

    // 0x4e8f853cf57c20f: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t711;
    *(uint8_t*)0x4e8f853cf57c1d1 = t711;

    // 0x4e8f853cf57c211: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t712;
    *(uint8_t*)0x4e8f853cf57c1d1 = t712;

    // 0x4e8f853cf57c213: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t713;
    *(uint8_t*)0x4e8f853cf57c1d1 = t713;

    // 0x4e8f853cf57c215: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t714;
    *(uint8_t*)0x4e8f853cf57c1d1 = t714;

    // 0x4e8f853cf57c217: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t715;
    *(uint8_t*)0x4e8f853cf57c1d1 = t715;

    // 0x4e8f853cf57c219: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t716;
    *(uint8_t*)0x4e8f853cf57c1d1 = t716;

    // 0x4e8f853cf57c21b: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t717;
    *(uint8_t*)0x4e8f853cf57c1d1 = t717;

    // 0x4e8f853cf57c21d: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t718;
    *(uint8_t*)0x4e8f853cf57c1d1 = t718;

    // 0x4e8f853cf57c21f: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t719;
    *(uint8_t*)0x4e8f853cf57c1d1 = t719;

    // 0x4e8f853cf57c221: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t720;
    *(uint8_t*)0x4e8f853cf57c1d1 = t720;

    // 0x4e8f853cf57c223: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t721;
    *(uint8_t*)0x4e8f853cf57c1d1 = t721;

    // 0x4e8f853cf57c225: add byte ptr [rax], al
    *(uint8_t*)0x4e8f853cf57c1d1 = t722;
    *(uint8_t*)0x4e8f853cf57c1d1 = t722;
```
