# Devirtualized pseudocode — chain driver_140435f93

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435f93` |
| seed | `0x9d8e5ef446f03bf5` |
| insns_emulated | `4000` |
| expected_insns | `1777` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1696 |
| raw mem_writes | 5858 |
| stmts after lifting | 3386 |
| constant-only writes before fold | 1843 |
| constant-only writes after fold  | 1843 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 1247 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256ac
```

## CSE common sub-expressions

```
    t1 = (v3419 ^ v3417)
    t2 = (v3423 * v3417)
    t3 = (v3434 >> 0x3c)
    t4 = (v3443 >> 0x20)
    t5 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
    t6 = (v3452 ^ v3430)
    t7 = (v3468 ^ v3466)
    t8 = (v3470 * v3466)
    t9 = (v3481 >> 0x3c)
   t10 = (v3490 >> 0x20)
   t11 = (v3492 >> (zext<64>(extract<7:0>(v3483)) & 0x3f))
   t12 = (v3459 * v3417)
   t13 = (v3499 ^ v3477)
   t14 = (v3510 * v3466)
   t15 = (v3517 ^ v3506)
   t16 = (v3530 ^ v3528)
   t17 = (v3543 * v3528)
   t18 = (v3554 >> 0x3c)
   t19 = (v3563 >> 0x20)
   t20 = (v3565 >> (zext<64>(extract<7:0>(v3556)) & 0x3f))
   t21 = (v3579 ^ v3521)
   t22 = (v3572 ^ v3550)
   t23 = (v3588 * v3528)
   t24 = (v3595 ^ v3506)
   t25 = (v3606 ^ v3599)
   t26 = (v3608 | v3581)
   t27 = (v3624 ^ v3622)
   t28 = (v3626 * v3622)
   t29 = (v3637 >> 0x3c)
   t30 = (v3646 >> 0x20)
   t31 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t32 = (v3655 ^ v3633)
   t33 = (v3662 * v3622)
   t34 = (v3669 ^ v3506)
   t35 = (v3680 ^ v3673)
   t36 = (v3682 | v3615)
   t37 = concat(0x0, ((v3708 == 1) ? 0x1 : 0x0))
   t38 = (v3812 ^ v3810)
   t39 = (v3816 * v3810)
   t40 = (v3827 >> 0x3c)
   t41 = (v3836 >> 0x20)
   t42 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t43 = (v3854 ^ v3852)
   t44 = (v3856 * v3852)
   t45 = (v3867 >> 0x3c)
   t46 = (v3876 >> 0x20)
   t47 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t48 = (v3845 ^ v3823)
   t49 = (v3892 * v3810)
   t50 = (v3885 ^ v3863)
   t51 = (v3903 * v3852)
   t52 = (v3899 ^ v3910)
   t53 = (v3921 ^ v3914)
   t54 = (v3945 ^ v3930)
   t55 = (v3947 * v3930)
   t56 = (v3958 >> 0x3c)
   t57 = (v3967 >> 0x20)
   t58 = (v3969 >> (zext<64>(extract<7:0>(v3960)) & 0x3f))
   t59 = (v3976 ^ v3954)
   t60 = (v3983 * v3930)
   t61 = (v3990 ^ v3910)
   t62 = (v4001 ^ v3994)
   t63 = (v4003 | v3923)
   t64 = concat(extract<63:8>(v4032), ((v4037 == 1) ? 0x1 : 0x0))
   t65 = (v4043 ^ v4041)
   t66 = (v4045 * v4041)
   t67 = (v4056 >> 0x3c)
   t68 = (v4065 >> 0x20)
   t69 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t70 = concat(extract<63:8>(v4032), 0x0)
   t71 = (v4074 ^ v4052)
   t72 = (v4088 * v4041)
   t73 = (v4095 ^ v3910)
   t74 = concat(0x0, ((v4114 == 1) ? 0x1 : 0x0))
   t75 = (v4705 ^ v4703)
   t76 = (v4707 * v4703)
   t77 = (v4718 >> 0x3c)
   t78 = (v4727 >> 0x20)
   t79 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t80 = (v4736 ^ v4714)
   t81 = (v4752 * v4703)
   t82 = (v4759 ^ v3506)
   t83 = (v4815 + v4807)
   t84 = (v4829 ^ v4825)
   t85 = (v4831 * v4825)
   t86 = (v4842 >> 0x3c)
   t87 = (v4851 >> 0x20)
   t88 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t89 = (v4860 ^ v4838)
   t90 = (v4879 * v4825)
   t91 = (v4886 ^ v3910)
   t92 = (v4978 + v4930)
   t93 = (v5155 & v4827)
   t94 = (v5159 + v5159)
   t95 = (v5174 + v4827)
   t96 = (v5176 - v5166)
   t97 = (v5212 * v5196)
   t98 = (v5224 * v5196)
   t99 = (v5243 * v5230)
  t100 = (v5226 + v5245)
  t101 = (v5276 & v5274)
  t102 = (v5184 & v5274)
  t103 = (v5292 >> 0x25)
  t104 = (v5157 >> 0x24)
  t105 = zext<?>(v5308)
  t106 = zext<?>(v5324)
  t107 = (v5186 & v5274)
  t108 = zext<?>(v5348)
  t109 = (v5333 + v5226)
  t110 = zext<?>(v5365)
  t111 = (v5366 << 0x25)
  t112 = (v5357 + v5374)
  t113 = (v5218 * v5196)
  t114 = (v5442 * v5196)
  t115 = (v5533 * v5531)
  t116 = (v6124 - v6098)
  t117 = (v6804 - v6785)
  t118 = (v6814 + v6806)
  t119 = concat(0x0, ((v3708 == 0) ? 0x1 : 0x0))
  t120 = concat(0x0, (((v3708 == 0) ? 0x1 : 0x0) | 0x1))
  t121 = concat(0x0, ((((v3708 == 0) ? 0x1 : 0x0) | 0x1) & 0xab))
  t122 = zext<?>(v7164)
  t123 = (v7174 * v5230)
  t124 = (v7176 * v7180)
  t125 = (v7187 + v5245)
  t126 = (v7212 * v7214)
  t127 = (v7226 * v7222)
  t128 = (v7228 + v7216)
  t129 = (v7240 * v7214)
  t130 = (v7222 * v7210)
  t131 = (v7246 + v7242)
  t132 = (v9338 ^ v9334)
  t133 = (v9340 * v9334)
  t134 = (v9351 >> 0x3c)
  t135 = (v9360 >> 0x20)
  t136 = (v9362 >> (zext<64>(extract<7:0>(v9353)) & 0x3f))
  t137 = (v9369 ^ v9347)
  t138 = (v9385 ^ v9383)
  t139 = (v9387 * v9383)
  t140 = (v9398 >> 0x3c)
  t141 = (v9407 >> 0x20)
  t142 = (v9409 >> (zext<64>(extract<7:0>(v9400)) & 0x3f))
  t143 = (v9376 * v9334)
  t144 = (v9416 ^ v9394)
  t145 = (v9427 * v9383)
  t146 = (v9423 ^ v9434)
  t147 = (v9447 ^ v9445)
  t148 = (v9449 * v9445)
  t149 = (v9460 >> 0x3c)
  t150 = (v9469 >> 0x20)
  t151 = (v9471 >> (zext<64>(extract<7:0>(v9462)) & 0x3f))
  t152 = (v9485 ^ v9438)
  t153 = (v9478 ^ v9456)
  t154 = (v9494 * v9445)
  t155 = (v9501 ^ v9434)
  t156 = (v9512 ^ v9505)
  t157 = (v9514 | v9487)
  t158 = concat(extract<63:8>(v9456), ((v9564 == 1) ? 0x1 : 0x0))
  t159 = (v9570 ^ v9568)
  t160 = (v9572 * v9568)
  t161 = (v9583 >> 0x3c)
  t162 = (v9592 >> 0x20)
  t163 = (v9594 >> (zext<64>(extract<7:0>(v9585)) & 0x3f))
  t164 = (v9601 ^ v9579)
  t165 = (v9621 * v9568)
  t166 = (v9628 ^ v9434)
  t167 = concat(0x0, ((v9654 == 1) ? 0x1 : 0x0))
  t168 = (v9684 ^ v9682)
  t169 = (v9686 * v9682)
  t170 = (v9697 >> 0x3c)
  t171 = (v9706 >> 0x20)
  t172 = (v9708 >> (zext<64>(extract<7:0>(v9699)) & 0x3f))
  t173 = (v9715 ^ v9693)
  t174 = (v9722 * v9682)
  t175 = (v9729 ^ v9434)
  t176 = (v9769 + v9761)
  t177 = (v9787 ^ v9783)
  t178 = (v9789 * v9783)
  t179 = (v9800 >> 0x3c)
  t180 = (v9809 >> 0x20)
  t181 = (v9811 >> (zext<64>(extract<7:0>(v9802)) & 0x3f))
  t182 = (v9818 ^ v9796)
  t183 = (v9833 * v9783)
  t184 = (v9846 ^ v9844)
  t185 = (v9850 * v9844)
  t186 = (v9861 >> 0x3c)
  t187 = (v9870 >> 0x20)
  t188 = (v9872 >> (zext<64>(extract<7:0>(v9863)) & 0x3f))
  t189 = (v9879 ^ v9857)
  t190 = (v9886 * v9844)
  t191 = (v9893 ^ v9840)
  t192 = (v9904 ^ v9897)
  t193 = (v9915 ^ v9913)
  t194 = (v9917 * v9913)
  t195 = (v9928 >> 0x3c)
  t196 = (v9937 >> 0x20)
  t197 = (v9939 >> (zext<64>(extract<7:0>(v9930)) & 0x3f))
  t198 = (v9946 ^ v9924)
  t199 = (v9953 * v9913)
  t200 = (v9960 ^ v9840)
  t201 = (v9973 ^ v9971)
  t202 = (v9975 * v9971)
  t203 = (v9986 >> 0x3c)
  t204 = (v9995 >> 0x20)
  t205 = (v9997 >> (zext<64>(extract<7:0>(v9988)) & 0x3f))
  t206 = (v10011 ^ v9964)
  t207 = (v10013 | v9906)
  t208 = (v10004 ^ v9982)
  t209 = (v10027 * v9971)
  t210 = (v10034 ^ v9840)
  t211 = (v10045 ^ v10038)
  t212 = (v10047 | v10020)
  t213 = concat(0x0, ((v10104 == 1) ? 0x1 : 0x0))
  t214 = (v10112 ^ v10110)
  t215 = (v10114 * v10110)
  t216 = (v10125 >> 0x3c)
  t217 = (v10134 >> 0x20)
  t218 = (v10136 >> (zext<64>(extract<7:0>(v10127)) & 0x3f))
  t219 = (v10143 ^ v10121)
  t220 = (v10168 * v10110)
  t221 = (v10175 ^ v9840)
  t222 = (v10204 + v10196)
  t223 = (v10243 ^ v10241)
  t224 = (v10245 * v10241)
  t225 = (v10256 >> 0x3c)
  t226 = (v10265 >> 0x20)
  t227 = (v10267 >> (zext<64>(extract<7:0>(v10258)) & 0x3f))
  t228 = (v10274 ^ v10252)
  t229 = (v10290 ^ v10288)
  t230 = (v10292 * v10288)
  t231 = (v10303 >> 0x3c)
  t232 = (v10312 >> 0x20)
  t233 = (v10314 >> (zext<64>(extract<7:0>(v10305)) & 0x3f))
  t234 = (v10281 * v10241)
  t235 = (v10321 ^ v10299)
  t236 = (v10332 * v10288)
  t237 = (v10339 ^ v10328)
  t238 = (v10352 ^ v10350)
  t239 = (v10354 * v10350)
  t240 = (v10365 >> 0x3c)
  t241 = (v10374 >> 0x20)
  t242 = (v10376 >> (zext<64>(extract<7:0>(v10367)) & 0x3f))
  t243 = (v10390 ^ v10343)
  t244 = (v10383 ^ v10361)
  t245 = (v10399 * v10350)
  t246 = (v10406 ^ v10328)
  t247 = (v10417 ^ v10410)
  t248 = (v10419 | v10392)
  t249 = (v10435 ^ v10433)
  t250 = (v10439 * v10433)
  t251 = (v10450 >> 0x3c)
  t252 = (v10459 >> 0x20)
  t253 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t254 = (v10468 ^ v10446)
  t255 = (v10475 * v10433)
  t256 = (v10482 ^ v10328)
  t257 = (v10493 ^ v10486)
  t258 = (v10495 | v10426)
  t259 = concat(0x0, ((v10562 == 1) ? 0x1 : 0x0))
  t260 = (v10568 ^ v10566)
  t261 = (v10570 * v10566)
  t262 = (v10581 >> 0x3c)
  t263 = (v10590 >> 0x20)
  t264 = (v10592 >> (zext<64>(extract<7:0>(v10583)) & 0x3f))
  t265 = (v10599 ^ v10577)
  t266 = (v10624 * v10566)
  t267 = (v10631 ^ v10328)
  t268 = (v10674 + v10666)
  t269 = (v10763 * v10765)
  t270 = zext<?>(v10791)
  t271 = zext<?>(v10794)
  t272 = zext<?>(v10802)
  t273 = zext<?>(v10813)
  t274 = zext<?>(v10818)
  t275 = zext<?>(v10826)
  t276 = zext<?>(v10835)
  t277 = zext<?>(v10838)
  t278 = zext<?>(v10847)
  t279 = (v10855 >> 0x1b)
  t280 = (v10864 >> 0x1a)
  t281 = zext<?>(v10873)
  t282 = concat(0x0, ((v10890 == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (((~(v10907) & ~(v10911)) == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v10915)
  t285 = zext<?>(v10926)
  t286 = zext<?>(v10931)
  t287 = zext<?>(v10939)
  t288 = zext<?>(v10948)
  t289 = zext<?>(v10957)
  t290 = (v10949 << 0x1b)
  t291 = (v10848 | v10965)
  t292 = (v10979 >> 0x36)
  t293 = (v10988 >> 0x35)
  t294 = zext<?>(v10997)
  t295 = concat(0x0, ((v11017 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v11021)
  t297 = concat(0x0, ((v11038 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v11046)
  t299 = concat(0x0, (((~(v11063) & ~(v11067)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v11071)
  t301 = zext<?>(v11080)
  t302 = concat(0x0, ((v11101 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v11105)
  t304 = zext<?>(v11113)
  t305 = zext<?>(v11121)
  t306 = zext<?>(v11130)
  t307 = zext<?>(v11139)
  t308 = (v11148 & v10972)
  t309 = zext<?>(v11157)
  t310 = (v11158 << 0x36)
  t311 = (v11173 + v11166)
  t312 = concat(extract<63:8>(v11166), 0x13)
  t313 = concat(extract<63:8>(v11166), 0xec)
  t314 = (v11249 - v10765)
  t315 = (v11275 + v10765)
  t316 = (v11367 - v11369)
  t317 = (v11444 & v11454)
  t318 = (v11433 >> 0x22)
  t319 = zext<?>(v11488)
  t320 = zext<?>(v11504)
  t321 = zext<?>(v11528)
  t322 = (v11529 << 0x22)
  t323 = (v11551 - v11544)
  t324 = (v11609 - v11607)
  t325 = (v11677 - v11679)
  t326 = (v10179 - v11679)
  t327 = (v11709 + v11701)
  t328 = (v11727 + v11679)
  t329 = (v11751 + v11743)
  t330 = (v12098 * v12096)
  t331 = (v12104 >> 0x20)
  t332 = (v12113 >> 0x3c)
  t333 = (v12106 >> (zext<64>(extract<7:0>(v12115)) & 0x3f))
  t334 = (v12122 ^ v12100)
  t335 = (v12131 * v12096)
  t336 = (v12138 ^ v12092)
  t337 = (v12163 * v12142)
  t338 = -(v12165)
  t339 = (v12181 * v12142)
  t340 = (v12187 ^ v12092)
  t341 = (v12189 ^ v12183)
  t342 = (v12203 * v12142)
  t343 = (v12209 - v12205)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v3421)
  t429 = extract<55:48>(v3421)
  t430 = extract<47:40>(v3421)
  t431 = extract<39:32>(v3421)
  t432 = extract<31:24>(v3421)
  t433 = extract<23:16>(v3421)
  t434 = extract<15:8>(v3421)
  t435 = ((v3708 == 0) ? 0x1 : 0x0)
  t436 = extract<63:56>(v3814)
  t437 = extract<55:48>(v3814)
  t438 = extract<47:40>(v3814)
  t439 = extract<39:32>(v3814)
  t440 = extract<31:24>(v3814)
  t441 = extract<23:16>(v3814)
  t442 = extract<15:8>(v3814)
  t443 = (v4099 - v4106)
  t444 = extract<63:56>(v4890)
  t445 = extract<55:48>(v4890)
  t446 = extract<47:40>(v4890)
  t447 = extract<39:32>(v4890)
  t448 = extract<31:24>(v4890)
  t449 = extract<23:16>(v4890)
  t450 = extract<15:8>(v4890)
  t451 = extract<63:56>(v5230)
  t452 = extract<55:48>(v5230)
  t453 = extract<47:40>(v5230)
  t454 = extract<39:32>(v5230)
  t455 = extract<31:24>(v5230)
  t456 = extract<23:16>(v5230)
  t457 = extract<15:8>(v5230)
  t458 = extract<63:56>(v5245)
  t459 = extract<55:48>(v5245)
  t460 = extract<47:40>(v5245)
  t461 = extract<39:32>(v5245)
  t462 = extract<31:24>(v5245)
  t463 = extract<23:16>(v5245)
  t464 = extract<15:8>(v5245)
  t465 = (extract<31:0>(v5301) & 0x255e001)
  t466 = (v5285 - v5278)
  t467 = (extract<31:0>(v5294) + zext<?>(v5318))
  t468 = (v5285 - v5333)
  t469 = (v5324 - (v5308 + zext<?>(v5342)))
  t470 = (v5348 + 0x52af000)
  t471 = extract<63:56>(v5510)
  t472 = extract<55:48>(v5510)
  t473 = extract<47:40>(v5510)
  t474 = extract<39:32>(v5510)
  t475 = extract<31:24>(v5510)
  t476 = extract<23:16>(v5510)
  t477 = extract<15:8>(v5510)
  t478 = extract<63:56>(v5543)
  t479 = extract<55:48>(v5543)
  t480 = extract<47:40>(v5543)
  t481 = extract<39:32>(v5543)
  t482 = extract<31:24>(v5543)
  t483 = extract<23:16>(v5543)
  t484 = extract<15:8>(v5543)
  t485 = extract<63:56>(v6608)
  t486 = extract<55:48>(v6608)
  t487 = extract<47:40>(v6608)
  t488 = extract<39:32>(v6608)
  t489 = extract<31:24>(v6608)
  t490 = extract<23:16>(v6608)
  t491 = extract<15:8>(v6608)
  t492 = extract<63:56>(v6686)
  t493 = extract<55:48>(v6686)
  t494 = extract<47:40>(v6686)
  t495 = extract<39:32>(v6686)
  t496 = extract<31:24>(v6686)
  t497 = extract<23:16>(v6686)
  t498 = extract<15:8>(v6686)
  t499 = extract<63:56>(v6712)
  t500 = extract<55:48>(v6712)
  t501 = extract<47:40>(v6712)
  t502 = extract<39:32>(v6712)
  t503 = extract<31:24>(v6712)
  t504 = extract<23:16>(v6712)
  t505 = extract<15:8>(v6712)
  t506 = ((((v3708 == 0) ? 0x1 : 0x0) | 0x1) & 0xab)
  t507 = zext<?>(v7163)
  t508 = extract<63:56>(v7191)
  t509 = extract<55:48>(v7191)
  t510 = extract<47:40>(v7191)
  t511 = extract<39:32>(v7191)
  t512 = extract<31:24>(v7191)
  t513 = extract<23:16>(v7191)
  t514 = extract<15:8>(v7191)
  t515 = extract<63:56>(v7262)
  t516 = extract<55:48>(v7262)
  t517 = extract<47:40>(v7262)
  t518 = extract<39:32>(v7262)
  t519 = extract<31:24>(v7262)
  t520 = extract<23:16>(v7262)
  t521 = extract<15:8>(v7262)
  t522 = extract<63:56>(v7873)
  t523 = extract<55:48>(v7873)
  t524 = extract<47:40>(v7873)
  t525 = extract<39:32>(v7873)
  t526 = extract<31:24>(v7873)
  t527 = extract<23:16>(v7873)
  t528 = extract<15:8>(v7873)
  t529 = extract<63:56>(v7886)
  t530 = extract<55:48>(v7886)
  t531 = extract<47:40>(v7886)
  t532 = extract<39:32>(v7886)
  t533 = extract<31:24>(v7886)
  t534 = extract<23:16>(v7886)
  t535 = extract<15:8>(v7886)
  t536 = extract<63:56>(v7912)
  t537 = extract<55:48>(v7912)
  t538 = extract<47:40>(v7912)
  t539 = extract<39:32>(v7912)
  t540 = extract<31:24>(v7912)
  t541 = extract<23:16>(v7912)
  t542 = extract<15:8>(v7912)
  t543 = extract<63:56>(v7925)
  t544 = extract<55:48>(v7925)
  t545 = extract<47:40>(v7925)
  t546 = extract<39:32>(v7925)
  t547 = extract<31:24>(v7925)
  t548 = extract<23:16>(v7925)
  t549 = extract<15:8>(v7925)
  t550 = extract<63:56>(v7938)
  t551 = extract<55:48>(v7938)
  t552 = extract<47:40>(v7938)
  t553 = extract<39:32>(v7938)
  t554 = extract<31:24>(v7938)
  t555 = extract<23:16>(v7938)
  t556 = extract<15:8>(v7938)
  t557 = extract<63:56>(v7953)
  t558 = extract<55:48>(v7953)
  t559 = extract<47:40>(v7953)
  t560 = extract<39:32>(v7953)
  t561 = extract<31:24>(v7953)
  t562 = extract<23:16>(v7953)
  t563 = extract<15:8>(v7953)
  t564 = extract<63:56>(v7966)
  t565 = extract<55:48>(v7966)
  t566 = extract<47:40>(v7966)
  t567 = extract<39:32>(v7966)
  t568 = extract<31:24>(v7966)
  t569 = extract<23:16>(v7966)
  t570 = extract<15:8>(v7966)
  t571 = extract<63:56>(v7979)
  t572 = extract<55:48>(v7979)
  t573 = extract<47:40>(v7979)
  t574 = extract<39:32>(v7979)
  t575 = extract<31:24>(v7979)
  t576 = extract<23:16>(v7979)
  t577 = extract<15:8>(v7979)
  t578 = extract<63:56>(v7992)
  t579 = extract<55:48>(v7992)
  t580 = extract<47:40>(v7992)
  t581 = extract<39:32>(v7992)
  t582 = extract<31:24>(v7992)
  t583 = extract<23:16>(v7992)
  t584 = extract<15:8>(v7992)
  t585 = extract<63:56>(v8005)
  t586 = extract<55:48>(v8005)
  t587 = extract<47:40>(v8005)
  t588 = extract<39:32>(v8005)
  t589 = extract<31:24>(v8005)
  t590 = extract<23:16>(v8005)
  t591 = extract<15:8>(v8005)
  t592 = extract<63:56>(v7951)
  t593 = extract<55:48>(v7951)
  t594 = extract<47:40>(v7951)
  t595 = extract<39:32>(v7951)
  t596 = extract<31:24>(v7951)
  t597 = extract<23:16>(v7951)
  t598 = extract<15:8>(v7951)
  t599 = extract<63:56>(v8471)
  t600 = extract<55:48>(v8471)
  t601 = extract<47:40>(v8471)
  t602 = extract<39:32>(v8471)
  t603 = extract<31:24>(v8471)
  t604 = extract<23:16>(v8471)
  t605 = extract<15:8>(v8471)
  t606 = extract<63:56>(v8535)
  t607 = extract<55:48>(v8535)
  t608 = extract<47:40>(v8535)
  t609 = extract<39:32>(v8535)
  t610 = extract<31:24>(v8535)
  t611 = extract<23:16>(v8535)
  t612 = extract<15:8>(v8535)
  t613 = extract<63:56>(v8599)
  t614 = extract<55:48>(v8599)
  t615 = extract<47:40>(v8599)
  t616 = extract<39:32>(v8599)
  t617 = extract<31:24>(v8599)
  t618 = extract<23:16>(v8599)
  t619 = extract<15:8>(v8599)
  t620 = extract<63:56>(v8663)
  t621 = extract<55:48>(v8663)
  t622 = extract<47:40>(v8663)
  t623 = extract<39:32>(v8663)
  t624 = extract<31:24>(v8663)
  t625 = extract<23:16>(v8663)
  t626 = extract<15:8>(v8663)
  t627 = (v9639 - v9646)
  t628 = extract<63:56>(v9733)
  t629 = extract<55:48>(v9733)
  t630 = extract<47:40>(v9733)
  t631 = extract<39:32>(v9733)
  t632 = extract<31:24>(v9733)
  t633 = extract<23:16>(v9733)
  t634 = extract<15:8>(v9733)
  t635 = extract<31:0>(v10765)
  t636 = (v10791 & 0x7d3d29)
  t637 = (v10794 + v10794)
  t638 = extract<31:0>((v10765 + v10811))
  t639 = (v10813 & 0x7ffffff)
  t640 = -(v10802)
  t641 = extract<31:0>((v10765 + v10827))
  t642 = (v10835 + 0x47d3d29)
  t643 = (v10838 & 0x7ffffff)
  t644 = (extract<31:0>(v10866) & 0x4ae066d)
  t645 = (v10818 - 0x47d3d29)
  t646 = (v10847 - v10818)
  t647 = (extract<31:0>(v10857) + extract<31:0>(v10896))
  t648 = extract<31:0>((v10916 + v10924))
  t649 = (v10926 & 0x7ffffff)
  t650 = (v10926 - v10873)
  t651 = (v10939 - extract<31:0>(v10913))
  t652 = (0x7ffffff & v10948)
  t653 = (extract<31:0>(v10990) & 0x5)
  t654 = (v10915 & 0x7ffffff)
  t655 = (extract<31:0>(v11019) & extract<31:0>(v10896))
  t656 = (v10931 - 0x6570336)
  t657 = (extract<31:0>(v11044) | v11021)
  t658 = (v10957 - v10931)
  t659 = (v10873 + extract<31:0>(v10913))
  t660 = -(v11071)
  t661 = (v11080 & 0x7ffffff)
  t662 = (extract<31:0>(v11103) & extract<31:0>(v10913))
  t663 = (v11105 | extract<31:0>(v11069))
  t664 = (v11113 + v10997)
  t665 = (v11046 + extract<31:0>(v10981))
  t666 = (v11130 - v11121)
  t667 = (v11139 + 0x2)
  t668 = extract<63:56>(v11399)
  t669 = extract<55:48>(v11399)
  t670 = extract<47:40>(v11399)
  t671 = extract<39:32>(v11399)
  t672 = extract<31:24>(v11399)
  t673 = extract<23:16>(v11399)
  t674 = extract<15:8>(v11399)
  t675 = extract<63:56>(v11287)
  t676 = extract<55:48>(v11287)
  t677 = extract<47:40>(v11287)
  t678 = extract<39:32>(v11287)
  t679 = extract<31:24>(v11287)
  t680 = extract<23:16>(v11287)
  t681 = extract<15:8>(v11287)
  t682 = extract<31:0>(v11479)
  t683 = (extract<31:0>(v11479) + zext<?>(v11498))
  t684 = (v11504 - (v11488 + zext<?>(v11522)))
  t685 = extract<63:56>(v11565)
  t686 = extract<55:48>(v11565)
  t687 = extract<47:40>(v11565)
  t688 = extract<39:32>(v11565)
  t689 = extract<31:24>(v11565)
  t690 = extract<23:16>(v11565)
  t691 = extract<15:8>(v11565)
  t692 = extract<63:56>(v11623)
  t693 = extract<55:48>(v11623)
  t694 = extract<47:40>(v11623)
  t695 = extract<39:32>(v11623)
  t696 = extract<31:24>(v11623)
  t697 = extract<23:16>(v11623)
  t698 = extract<15:8>(v11623)
  t699 = extract<63:56>(v11761)
  t700 = extract<55:48>(v11761)
  t701 = extract<47:40>(v11761)
  t702 = extract<39:32>(v11761)
  t703 = extract<31:24>(v11761)
  t704 = extract<23:16>(v11761)
  t705 = extract<15:8>(v11761)
  t706 = extract<63:56>(v11970)
  t707 = extract<55:48>(v11970)
  t708 = extract<47:40>(v11970)
  t709 = extract<39:32>(v11970)
  t710 = extract<31:24>(v11970)
  t711 = extract<23:16>(v11970)
  t712 = extract<15:8>(v11970)
  t713 = extract<63:56>(v11978)
  t714 = extract<55:48>(v11978)
  t715 = extract<47:40>(v11978)
  t716 = extract<39:32>(v11978)
  t717 = extract<31:24>(v11978)
  t718 = extract<23:16>(v11978)
  t719 = extract<15:8>(v11978)
  t720 = extract<63:56>(v12010)
  t721 = extract<55:48>(v12010)
  t722 = extract<47:40>(v12010)
  t723 = extract<39:32>(v12010)
  t724 = extract<31:24>(v12010)
  t725 = extract<23:16>(v12010)
  t726 = extract<15:8>(v12010)
  t727 = extract<63:56>(v12008)
  t728 = extract<55:48>(v12008)
  t729 = extract<47:40>(v12008)
  t730 = extract<39:32>(v12008)
  t731 = extract<31:24>(v12008)
  t732 = extract<23:16>(v12008)
  t733 = extract<15:8>(v12008)
  t734 = extract<7:0>(v12156)
  t735 = (0x2 * extract<7:0>(v12156))
  t736 = (0x3 * extract<7:0>(v12156))
  t737 = (0x4 * extract<7:0>(v12156))
  t738 = (0x5 * extract<7:0>(v12156))
  t739 = (0x6 * extract<7:0>(v12156))
  t740 = (0x7 * extract<7:0>(v12156))
  t741 = (0x8 * extract<7:0>(v12156))
  t742 = (0x9 * extract<7:0>(v12156))
  t743 = (0xa * extract<7:0>(v12156))
  t744 = (0xb * extract<7:0>(v12156))
  t745 = (0xc * extract<7:0>(v12156))
  t746 = (0xd * extract<7:0>(v12156))
  t747 = (0xe * extract<7:0>(v12156))
  t748 = (0xf * extract<7:0>(v12156))
  t749 = (0x10 * extract<7:0>(v12156))
  t750 = (0x11 * extract<7:0>(v12156))
  t751 = (0x12 * extract<7:0>(v12156))
  t752 = (0x13 * extract<7:0>(v12156))
  t753 = (0x14 * extract<7:0>(v12156))
  t754 = (0x15 * extract<7:0>(v12156))
  t755 = (0x16 * extract<7:0>(v12156))
  t756 = (0x17 * extract<7:0>(v12156))
  t757 = (0x18 * extract<7:0>(v12156))
  t758 = (0x19 * extract<7:0>(v12156))
  t759 = (0x1a * extract<7:0>(v12156))
  t760 = (0x1b * extract<7:0>(v12156))
  t761 = (0x1c * extract<7:0>(v12156))
  t762 = (0x1d * extract<7:0>(v12156))
  t763 = (0x1e * extract<7:0>(v12156))
  t764 = (0x1f * extract<7:0>(v12156))
  t765 = (0x20 * extract<7:0>(v12156))
  t766 = (0x21 * extract<7:0>(v12156))
  t767 = (0x22 * extract<7:0>(v12156))
  t768 = (0x23 * extract<7:0>(v12156))
  t769 = (0x24 * extract<7:0>(v12156))
  t770 = (0x25 * extract<7:0>(v12156))
  t771 = (0x26 * extract<7:0>(v12156))
  t772 = (0x27 * extract<7:0>(v12156))
  t773 = (0x28 * extract<7:0>(v12156))
  t774 = (0x29 * extract<7:0>(v12156))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001eda5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141434dab: mov rbp, rsp
    rbp = v2770;

    // 0x141434db5: mov r15, r12
    r15 = v2673;

    // 0x141434db8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141434dc0: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141434dcf: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141434dd7: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141434e51: sub rdx, rsi
    rdx = v2915;

    // 0x141434e65: add rbx, rsi
    rbx = v2883;

    // 0x141434e7a: mov r12, rdx
    r12 = v2970;

    // 0x141434ebf: add rdx, rsi
    rdx = v3035;

    // 0x141434ed0: mov rsi, r13
    rsi = v2809;

    // 0x141434ed3: xor rsi, rdx
    rsi = v3062;

    // 0x141434eda: mov rcx, rsi
    rcx = v3073;

    // 0x141434ee1: mov r8, rsi
    r8 = v3073;

    // 0x141434ef5: mov r9, r13
    r9 = v2809;

    // 0x141434ef8: xor r9, rdi
    r9 = v3102;

    // 0x141434eff: mov rcx, r9
    rcx = v3113;

    // 0x141434f06: mov r10, r9
    r10 = v3113;

    // 0x141434f1e: lea rcx, [rbx + rbp]
    rcx = v2782;

    // 0x141434f66: mov rsi, r13
    rsi = v2809;

    // 0x141434f69: xor rsi, rdx
    rsi = v3255;

    // 0x141434f70: mov rcx, rsi
    rcx = v3277;

    // 0x141434f77: mov rdi, rsi
    rdi = v3277;

    // 0x141434faf: mov rdi, r13
    rdi = v2809;

    // 0x141434fb2: xor rdi, rsi
    rdi = v3364;

    // 0x141434fb9: mov rcx, rdi
    rcx = v3375;

    // 0x141434fc0: mov rdx, rdi
    rdx = v3375;

    // 0x141434fd1: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x141434fdf: mov r10, rcx
    r10 = v3415;

    // 0x141434fe2: mov rdi, rcx
    rdi = v3415;

    // 0x141434fe5: xor r10, rsi
    r10 = t1;

    // 0x141434fe8: imul r10, rsi
    r10 = t2;

    // 0x141434fec: mov rcx, r10
    rcx = v3430;

    // 0x141434fef: shr rcx, 0x3c
    rcx = t3;

    // 0x141434ff3: mov r9, r10
    r9 = v3430;

    // 0x141434ff6: shr r9, 0x20
    r9 = t4;

    // 0x141434ffa: shr r9, cl
    r9 = t5;

    // 0x141434ffd: xor r9, r10
    r9 = t6;

    // 0x14143500a: mov r13, rdi
    r13 = v3421;

    // 0x14143500d: xor r13, rbx
    r13 = t7;

    // 0x141435010: imul r13, rbx
    r13 = t8;

    // 0x141435014: mov rcx, r13
    rcx = v3477;

    // 0x141435017: shr rcx, 0x3c
    rcx = t9;

    // 0x14143501b: mov r10, r13
    r10 = v3477;

    // 0x14143501e: shr r10, 0x20
    r10 = t10;

    // 0x141435022: shr r10, cl
    r10 = t11;

    // 0x141435025: imul r9, rsi
    r9 = t12;

    // 0x141435029: xor r10, r13
    r10 = t13;

    // 0x14143502c: imul r10, rbx
    r10 = t14;

    // 0x141435030: xor r10, r9
    r10 = t15;

    // 0x14143503d: mov rbx, rdi
    rbx = v3421;

    // 0x141435044: xor rbx, rsi
    rbx = t16;

    // 0x141435047: imul rbx, rsi
    rbx = t17;

    // 0x14143504b: mov rcx, rbx
    rcx = v3550;

    // 0x14143504e: shr rcx, 0x3c
    rcx = t18;

    // 0x141435052: mov r13, rbx
    r13 = v3550;

    // 0x141435055: shr r13, 0x20
    r13 = t19;

    // 0x141435059: shr r13, cl
    r13 = t20;

    // 0x141435066: xor rcx, r10
    rcx = t21;

    // 0x141435069: xor r13, rbx
    r13 = t22;

    // 0x14143506c: imul r13, rsi
    r13 = t23;

    // 0x141435070: xor r13, r9
    r13 = t24;

    // 0x14143507d: xor rsi, r13
    rsi = t25;

    // 0x141435080: or rsi, rcx
    rsi = t26;

    // 0x14143508d: mov rbx, rdi
    rbx = v3421;

    // 0x141435090: xor rbx, r10
    rbx = t27;

    // 0x141435093: imul rbx, r10
    rbx = t28;

    // 0x141435097: mov rcx, rbx
    rcx = v3633;

    // 0x14143509a: shr rcx, 0x3c
    rcx = t29;

    // 0x14143509e: mov r13, rbx
    r13 = v3633;

    // 0x1414350a1: shr r13, 0x20
    r13 = t30;

    // 0x1414350a5: shr r13, cl
    r13 = t31;

    // 0x1414350a8: xor r13, rbx
    r13 = t32;

    // 0x1414350ab: imul r13, r10
    r13 = t33;

    // 0x1414350af: xor r13, r9
    r13 = t34;

    // 0x1414350bc: xor rcx, r13
    rcx = t35;

    // 0x1414350c5: or rcx, rsi
    rcx = t36;

    // 0x1414350c8: sete r10b
    r10 = t37;

    // 0x1414350cc: mov rsi, r10
    rsi = v3710;

    // 0x1414350f5: mov r10, r14
    r10 = v2811;

    // 0x141435107: mov rax, qword ptr [r15 + 0x88]
    rax = v2058;

    // 0x141435118: mov r13, rax
    r13 = v3808;

    // 0x14143511b: mov r15, rax
    r15 = v3808;

    // 0x14143511e: xor r13, rbx
    r13 = t38;

    // 0x141435121: imul r13, rbx
    r13 = t39;

    // 0x141435125: mov rcx, r13
    rcx = v3823;

    // 0x141435128: shr rcx, 0x3c
    rcx = t40;

    // 0x14143512c: mov rax, r13
    rax = v3823;

    // 0x14143512f: shr rax, 0x20
    rax = t41;

    // 0x141435133: shr rax, cl
    rax = t42;

    // 0x141435140: mov rsi, r15
    rsi = v3814;

    // 0x141435143: xor rsi, rdx
    rsi = t43;

    // 0x141435146: imul rsi, rdx
    rsi = t44;

    // 0x14143514a: mov rcx, rsi
    rcx = v3863;

    // 0x14143514d: shr rcx, 0x3c
    rcx = t45;

    // 0x141435151: mov r14, rsi
    r14 = v3863;

    // 0x141435154: shr r14, 0x20
    r14 = t46;

    // 0x141435158: shr r14, cl
    r14 = t47;

    // 0x14143515b: xor rax, r13
    rax = t48;

    // 0x14143515e: imul rax, rbx
    rax = t49;

    // 0x141435162: xor r14, rsi
    r14 = t50;

    // 0x141435165: imul r14, rdx
    r14 = t51;

    // 0x141435169: xor rax, r14
    rax = t52;

    // 0x141435176: xor rdx, rax
    rdx = t53;

    // 0x141435183: mov rdi, r15
    rdi = v3814;

    // 0x14143518a: mov rsi, r15
    rsi = v3814;

    // 0x14143518d: xor rsi, rax
    rsi = t54;

    // 0x141435190: imul rsi, rax
    rsi = t55;

    // 0x141435194: mov rcx, rsi
    rcx = v3954;

    // 0x141435197: shr rcx, 0x3c
    rcx = t56;

    // 0x14143519b: mov rbx, rsi
    rbx = v3954;

    // 0x14143519e: shr rbx, 0x20
    rbx = t57;

    // 0x1414351a2: shr rbx, cl
    rbx = t58;

    // 0x1414351a5: xor rbx, rsi
    rbx = t59;

    // 0x1414351a8: imul rbx, rax
    rbx = t60;

    // 0x1414351ac: xor rbx, r14
    rbx = t61;

    // 0x1414351b9: xor rax, rbx
    rax = t62;

    // 0x1414351bf: mov rbx, r10
    rbx = v3768;

    // 0x1414351cc: or rax, rdx
    rax = t63;

    // 0x1414351cf: sete al
    rax = t64;

    // 0x1414351dc: mov rsi, rdi
    rsi = v3932;

    // 0x1414351df: xor rsi, rdx
    rsi = t65;

    // 0x1414351e2: imul rsi, rdx
    rsi = t66;

    // 0x1414351e6: mov rcx, rsi
    rcx = v4052;

    // 0x1414351e9: shr rcx, 0x3c
    rcx = t67;

    // 0x1414351ed: mov r13, rsi
    r13 = v4052;

    // 0x1414351f0: shr r13, 0x20
    r13 = t68;

    // 0x1414351f4: shr r13, cl
    r13 = t69;

    // 0x1414351f7: and al, r11b
    rax = t70;

    // 0x1414351fa: xor r13, rsi
    r13 = t71;

    // 0x1414351fd: imul r13, rdx
    r13 = t72;

    // 0x141435201: xor r13, r14
    r13 = t73;

    // 0x141435216: sete cl
    rcx = t74;

    // 0x14143522c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2809;

    // 0x141435230: mov rdx, rdi
    rdx = v4142;

    // 0x141435233: xor rdx, r11
    rdx = v4140;

    // 0x14143523a: mov rcx, rdx
    rcx = v4153;

    // 0x141435241: mov r10, rdx
    r10 = v4153;

    // 0x141435258: mov rsi, rdi
    rsi = v4142;

    // 0x14143525b: xor rsi, rdx
    rsi = v4189;

    // 0x141435262: mov rcx, rsi
    rcx = v4200;

    // 0x141435269: mov r13, rsi
    r13 = v4200;

    // 0x14143528b: mov rsi, rdi
    rsi = v4142;

    // 0x14143528e: xor rsi, rdx
    rsi = v4251;

    // 0x141435295: mov rcx, rsi
    rcx = v4262;

    // 0x14143529c: mov r11, rsi
    r11 = v4262;

    // 0x1414352ca: mov rax, qword ptr [rbp - 0x10]
    rax = v2970;

    // 0x1414352e6: mov rax, rdi
    rax = v4142;

    // 0x1414352e9: xor rax, rsi
    rax = v4354;

    // 0x1414352f0: mov rcx, rax
    rcx = v4365;

    // 0x1414352f7: mov r13, rax
    r13 = v4365;

    // 0x14143532a: mov rax, qword ptr [rbp - 0x40]
    rax = v3242;

    // 0x141435332: or r12, rax
    r12 = v3766;

    // 0x141435335: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3790;

    // 0x141435339: mov r13, qword ptr [rbp - 0x30]
    r13 = v3772;

    // 0x14143533d: or rdx, r13
    rdx = v4464;

    // 0x141435353: mov rcx, rbx
    rcx = v4484;

    // 0x141435356: mov r11, rbx
    r11 = v4484;

    // 0x14143535d: or rcx, rax
    rcx = v4486;

    // 0x141435360: or rcx, qword ptr [rbp - 0x58]
    rcx = v4122;

    // 0x14143536b: mov rax, rdx
    rax = v4466;

    // 0x14143536e: or rax, rcx
    rax = v4521;

    // 0x141435371: or rax, r12
    rax = v4455;

    // 0x14143537b: or rax, rsi
    rax = v4548;

    // 0x141435388: imul rcx, rax
    rcx = v4573;

    // 0x141435399: mov r15, rax
    r15 = v4581;

    // 0x1414353a6: xor rdi, rax
    rdi = v4591;

    // 0x1414353ad: mov rcx, rdi
    rcx = v4600;

    // 0x1414353b4: mov rbx, rdi
    rbx = v4600;

    // 0x1414353cf: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x1414353ee: mov rax, qword ptr [rbp - 0x20]
    rax = v3333;

    // 0x141435403: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3421;

    // 0x141435407: xor rsi, rax
    rsi = t75;

    // 0x14143540a: imul rsi, rax
    rsi = t76;

    // 0x14143540e: mov rcx, rsi
    rcx = v4714;

    // 0x141435411: shr rcx, 0x3c
    rcx = t77;

    // 0x141435415: mov rdx, rsi
    rdx = v4714;

    // 0x141435418: shr rdx, 0x20
    rdx = t78;

    // 0x14143541c: shr rdx, cl
    rdx = t79;

    // 0x14143541f: mov r15, qword ptr [rbp - 0x50]
    r15 = v3753;

    // 0x141435426: xor rdx, rsi
    rdx = t80;

    // 0x141435429: imul rdx, rax
    rdx = t81;

    // 0x14143542d: xor rdx, r9
    rdx = t82;

    // 0x141435442: sub r9, r8
    r9 = v4785;

    // 0x141435449: add r9, r8
    r9 = v4770;

    // 0x14143544c: sub rdx, r9
    rdx = v4763;

    // 0x141435459: add rdi, rdx
    rdi = t83;

    // 0x141435466: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3814;

    // 0x14143546a: mov rdx, rbx
    rdx = v4827;

    // 0x14143546d: xor rdx, rax
    rdx = t84;

    // 0x141435470: imul rdx, rax
    rdx = t85;

    // 0x141435474: mov rcx, rdx
    rcx = v4838;

    // 0x141435477: shr rcx, 0x3c
    rcx = t86;

    // 0x14143547b: mov r8, rdx
    r8 = v4838;

    // 0x14143547e: shr r8, 0x20
    r8 = t87;

    // 0x141435482: shr r8, cl
    r8 = t88;

    // 0x14143548a: add rdi, r9
    rdi = v4799;

    // 0x14143548d: xor r8, rdx
    r8 = t89;

    // 0x141435490: imul r8, rax
    r8 = t90;

    // 0x141435494: xor r8, r14
    r8 = t91;

    // 0x1414354a8: sub rdx, rdi
    rdx = v4908;

    // 0x1414354af: sub r8, rdi
    r8 = v4890;

    // 0x1414354b2: sub r8, rdx
    r8 = v4922;

    // 0x1414354bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2809;

    // 0x1414354c3: xor rsi, rax
    rsi = v4938;

    // 0x1414354ca: mov rcx, rsi
    rcx = v4949;

    // 0x1414354d1: mov r9, rsi
    r9 = v4949;

    // 0x1414354e5: add rcx, r8
    rcx = t92;

    // 0x1414354ff: add rax, rdi
    rax = v4871;

    // 0x141435502: mov rsi, r9
    rsi = v4999;

    // 0x141435505: sub rsi, rdi
    rsi = v5031;

    // 0x141435508: sub rsi, rdx
    rsi = v5033;

    // 0x14143550b: sub rsi, rcx
    rsi = v5041;

    // 0x141435518: sub rcx, rax
    rcx = v5057;

    // 0x14143551b: mov r13, qword ptr [rbp - 0x90]
    r13 = v4486;

    // 0x141435526: sub rsi, rcx
    rsi = v5049;

    // 0x141435536: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2792;

    // 0x14143553a: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x141435544: add rax, rsi
    rax = v5093;

    // 0x141435547: add rax, rcx
    rax = v5106;

    // 0x14143555c: add rcx, rdx
    rcx = v5124;

    // 0x14143556d: mov r14, rbx
    r14 = v4827;

    // 0x141435570: and rcx, rbx
    rcx = t93;

    // 0x141435573: add rcx, rcx
    rcx = t94;

    // 0x141435580: add rax, rbx
    rax = t95;

    // 0x141435583: mov r9, rax
    r9 = v5176;

    // 0x141435586: sub rax, rcx
    rax = t96;

    // 0x141435589: mov rsi, rdi
    rsi = v5091;

    // 0x14143558c: mov r8, qword ptr [rdi + 8]
    r8 = v2048;

    // 0x141435590: mov rdi, r15
    rdi = v4745;

    // 0x1414355a1: mov r11, rdi
    r11 = v5200;

    // 0x1414355ac: imul rdx, r8
    rdx = t97;

    // 0x1414355c2: imul r10, r8
    r10 = t98;

    // 0x1414355c6: mov rbx, qword ptr [rsi + 0x100]
    rbx = v2055;

    // 0x1414355db: imul rsi, rbx
    rsi = t99;

    // 0x1414355e6: lea rbx, [r10 + rsi]
    rbx = t100;

    // 0x1414355ea: add rbx, rdi
    rbx = v5260;

    // 0x1414355fc: mov r15, r14
    r15 = v5157;

    // 0x1414355ff: and r15, rsi
    r15 = t101;

    // 0x141435602: and r9, rsi
    r9 = t102;

    // 0x141435605: mov r12, r14
    r12 = v5157;

    // 0x141435608: shr r12, 0x25
    r12 = t103;

    // 0x14143560c: shr r14, 0x24
    r14 = t104;

    // 0x141435610: and r14d, 0x255e001
    r14 = t105;

    // 0x14143561a: adc r12d, 0
    r12 = t106;

    // 0x14143561e: and rax, rsi
    rax = t107;

    // 0x141435624: sbb r12d, r14d
    r12 = t108;

    // 0x141435627: add rax, r10
    rax = t109;

    // 0x14143562a: add r12d, 0x52af000
    r12 = t110;

    // 0x141435631: shl r12, 0x25
    r12 = t111;

    // 0x141435635: add rax, r12
    rax = t112;

    // 0x141435638: sub rdi, rbx
    rdi = v5208;

    // 0x14143563b: add rax, rdi
    rax = v5381;

    // 0x141435643: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4122;

    // 0x141435647: or rsi, r13
    rsi = v5067;

    // 0x14143564a: imul rcx, r8
    rcx = t113;

    // 0x14143564e: add rcx, rdi
    rcx = v5418;

    // 0x141435651: sub rcx, rax
    rcx = v5422;

    // 0x141435662: imul rsi, r8
    rsi = t114;

    // 0x141435666: add rsi, rdi
    rsi = v5444;

    // 0x141435669: add r11, rdx
    r11 = v5214;

    // 0x14143566c: add r11, rbx
    r11 = v5456;

    // 0x14143566f: sub rsi, rax
    rsi = v5448;

    // 0x141435672: add r11, rax
    r11 = v5464;

    // 0x141435675: sub rsi, rcx
    rsi = v5472;

    // 0x141435678: add r11, rcx
    r11 = v5480;

    // 0x14143567b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4428;

    // 0x141435683: add r11, rsi
    r11 = v5496;

    // 0x14143568a: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x14143568e: mov rax, qword ptr [rax + 0xe8]
    rax = v2051;

    // 0x14143569f: imul rdx, rax
    rdx = t115;

    // 0x1414356a7: add rdx, rax
    rdx = v5531;

    // 0x1414356b6: mov r9, qword ptr [rbp - 0x48]
    r9 = v2809;

    // 0x1414356ba: mov r12, r9
    r12 = v5564;

    // 0x1414356c0: mov rax, r9
    rax = v5564;

    // 0x1414356d1: mov rdi, rcx
    rdi = v5591;

    // 0x1414356df: add rdi, r15
    rdi = v5604;

    // 0x1414356e9: mov r8, rdx
    r8 = v5616;

    // 0x1414356f0: add r8, rdi
    r8 = v5608;

    // 0x141435700: mov rsi, r8
    rsi = v5629;

    // 0x141435770: mov rcx, rsi
    rcx = v5648;

    // 0x1414357c3: mov r10, rdi
    r10 = v5938;

    // 0x141435846: mov r12, qword ptr [rbp - 0x20]
    r12 = v5230;

    // 0x14143584a: sub r12, r10
    r12 = t116;

    // 0x14143586b: mov r14, r9
    r14 = v6134;

    // 0x1414358e3: mov rsi, r14
    rsi = v6360;

    // 0x1414358ed: mov rcx, rsi
    rcx = v6378;

    // 0x1414358f4: mov rdx, rsi
    rdx = v6378;

    // 0x14143590f: mov rdi, r14
    rdi = v6360;

    // 0x141435919: mov rcx, rdi
    rcx = v6429;

    // 0x141435920: mov rax, rdi
    rax = v6429;

    // 0x14143594b: mov rdi, r14
    rdi = v6360;

    // 0x141435955: mov rcx, rdi
    rcx = v6496;

    // 0x14143595c: mov r8, rdi
    r8 = v6496;

    // 0x141435996: mov rcx, r14
    rcx = v6577;

    // 0x14143599d: mov rdi, r14
    rdi = v6577;

    // 0x1414359a4: shr rdi, cl
    rdi = v6592;

    // 0x1414359a7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2792;

    // 0x1414359ab: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1414359b9: mov r8, qword ptr [rbp - 0x78]
    r8 = v3043;

    // 0x1414359bd: mov r9, qword ptr [rbp - 0x70]
    r9 = v3166;

    // 0x1414359c1: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3193;

    // 0x1414359e6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5136;

    // 0x1414359ed: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5510;

    // 0x1414359f5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4660;

    // 0x141435a00: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5543;

    // 0x141435a19: add r8, r10
    r8 = v6098;

    // 0x141435a1c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2796;

    // 0x141435a23: mov rax, qword ptr [rbp - 0xc8]
    rax = v4640;

    // 0x141435a3a: mov rax, qword ptr [rbp - 0x50]
    rax = v4745;

    // 0x141435a46: add rdx, rcx
    rdx = v6746;

    // 0x141435a4d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4890;

    // 0x141435a54: sub rcx, rdx
    rcx = t117;

    // 0x141435a61: add rdi, rcx
    rdi = t118;

    // 0x141435a72: mov rcx, rax
    rcx = v6768;

    // 0x141435a7f: add rax, r9
    rax = v6832;

    // 0x141435a8b: sub r9, rax
    r9 = v6826;

    // 0x141435a98: add r10, r9
    r10 = v6865;

    // 0x141435aa0: mov r11, qword ptr [rbp - 0x58]
    r11 = v4122;

    // 0x141435aa8: sub r9, r10
    r9 = v6857;

    // 0x141435ab5: add r14, r9
    r14 = v6893;

    // 0x141435ab8: mov rax, qword ptr [rbp - 0x28]
    rax = v4484;

    // 0x141435ac0: sub r9, r14
    r9 = v6885;

    // 0x141435acd: add r15, r9
    r15 = v6917;

    // 0x141435ad4: or r11, rax
    r11 = v6903;

    // 0x141435af3: mov r13, qword ptr [rbp - 0x48]
    r13 = v2809;

    // 0x141435afe: sub r13, rbx
    r13 = v6956;

    // 0x141435b01: mov rax, qword ptr [rbp - 0x40]
    rax = v4466;

    // 0x141435b0c: sub r12, rbx
    r12 = v6978;

    // 0x141435b0f: sub r12, rax
    r12 = v6986;

    // 0x141435b20: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3768;

    // 0x141435b2d: add r8, rbx
    r8 = v6738;

    // 0x141435b30: sub r11, rbx
    r11 = v7017;

    // 0x141435b33: sub r11, rax
    r11 = v7033;

    // 0x141435b3a: sub r11, r12
    r11 = v7041;

    // 0x141435b4a: add r8, rbx
    r8 = v7025;

    // 0x141435b4d: sub r13, rbx
    r13 = v6964;

    // 0x141435b50: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4486;

    // 0x141435b5b: add r8, r12
    r8 = v7069;

    // 0x141435b5e: sub r13, r12
    r13 = v7077;

    // 0x141435b61: mov r12, qword ptr [rbp - 0x10]
    r12 = v4428;

    // 0x141435b69: add r13, r8
    r13 = v7091;

    // 0x141435b6c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x141435b82: mov al, byte ptr [rbp - 1]
    rax = t119;

    // 0x141435b85: or al, r8b
    rax = t120;

    // 0x141435b88: and al, bl
    rax = t121;

    // 0x141435b8a: movzx r8d, al
    r8 = t122;

    // 0x141435b8e: or r8, qword ptr [rbp - 0xd8]
    r8 = v7165;

    // 0x141435b9f: imul r11, qword ptr [rbp - 0x20]
    r11 = t123;

    // 0x141435ba4: or r8, r12
    r8 = v7167;

    // 0x141435ba7: imul r11, r8
    r11 = t124;

    // 0x141435bab: add r11, qword ptr [rbp - 0xb8]
    r11 = t125;

    // 0x141435bc7: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6608;

    // 0x141435bce: imul r11, r13
    r11 = t126;

    // 0x141435bd2: mov rax, qword ptr [rbp - 0xe0]
    rax = v4548;

    // 0x141435bd9: imul rax, r13
    rax = v7214;

    // 0x141435be7: imul rbx, rax
    rbx = t127;

    // 0x141435beb: add rbx, r11
    rbx = t128;

    // 0x141435bf8: imul r11, r13
    r11 = t129;

    // 0x141435bfc: imul rax, r8
    rax = t130;

    // 0x141435c00: add rax, r11
    rax = t131;

    // 0x141435c07: add rax, rbx
    rax = v7232;

    // 0x141435c11: mov rbx, rcx
    rbx = v7121;

    // 0x141435c14: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6770;

    // 0x141435c1f: sub r8, rdx
    r8 = v7285;

    // 0x141435c22: sub r8, rdi
    r8 = v7287;

    // 0x141435c25: mov rax, qword ptr [rbp - 0x68]
    rax = v4999;

    // 0x141435c2d: mov r11, rsi
    r11 = v7085;

    // 0x141435c34: sub rax, rdi
    rax = v7305;

    // 0x141435c37: sub rax, r8
    rax = v7319;

    // 0x141435c47: mov rax, qword ptr [rbp - 0xd0]
    rax = v5093;

    // 0x141435c4e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2796;

    // 0x141435c58: add rax, rdx
    rax = v7349;

    // 0x141435c5b: add rax, rdi
    rax = v7357;

    // 0x141435c5e: add rax, r8
    rax = v7365;

    // 0x141435c61: mov rdx, rax
    rdx = v7373;

    // 0x141435c75: add rax, rcx
    rax = v7385;

    // 0x141435c8e: sub r9, r15
    r9 = v6909;

    // 0x141435c9b: add rcx, r9
    rcx = v7430;

    // 0x141435ca2: sub r9, rcx
    r9 = v7422;

    // 0x141435caf: add rdx, r9
    rdx = v7452;

    // 0x141435cb6: add rax, rsi
    rax = v7347;

    // 0x141435cb9: add rax, qword ptr [rbp - 0x30]
    rax = v7466;

    // 0x141435cbd: add rax, r10
    rax = v7474;

    // 0x141435cc0: add rax, r14
    rax = v7482;

    // 0x141435cc3: add rax, r15
    rax = v7490;

    // 0x141435cc6: add rax, rcx
    rax = v7498;

    // 0x141435cc9: add rax, rdx
    rax = v7506;

    // 0x141435cdd: mov r12, rbx
    r12 = v7281;

    // 0x141435ce7: pop rbp
    rbp = v2057;

    // 0x140484b90: mov rbp, qword ptr [r12 + 0x198]
    rbp = v7397;

    // 0x140484b98: mov rax, qword ptr [r12 + 0xf0]
    rax = v7113;

    // 0x140484ba0: mov dr0, rax
    dr0 = v7556;

    // 0x142bb190b: mov rax, qword ptr [r12]
    rax = v6673;

    // 0x140cd3a70: mov rbp, rsp
    rbp = v7639;

    // 0x140cd3a7a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140cd3a82: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140cd3a8a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v7600;

    // 0x140cd3ace: mov rsi, rdi
    rsi = v7725;

    // 0x140cd3ad4: mov rdx, rsi
    rdx = v7729;

    // 0x140cd3af2: mov rdx, r9
    rdx = v7663;

    // 0x140cd3af9: add rbx, r8
    rbx = v7772;

    // 0x140cd3b1a: mov r10, r8
    r10 = v7823;

    // 0x140cd3b2f: mov r10, qword ptr [r12]
    r10 = v7566;

    // 0x140cd3b37: mov r9, qword ptr [r12 + 8]
    r9 = v6686;

    // 0x140cd3b43: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x140cd3b4f: mov rax, qword ptr [r12 + 0x48]
    rax = v6699;

    // 0x140cd3b58: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140cd3b61: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140cd3b6d: mov r10, qword ptr [r12 + 0xe8]
    r10 = v6712;

    // 0x140cd3b7c: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x140cd3b84: mov r13, qword ptr [r12 + 0x100]
    r13 = v7191;

    // 0x140cd3b93: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140cd3b9f: mov rax, qword ptr [r12 + 0x150]
    rax = v7262;

    // 0x140cd3bab: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x140cd3bb7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140cd3bc3: mov r14, qword ptr [r12 + 0x198]
    r14 = v7585;

    // 0x140cd3bf1: mov r14, rsi
    r14 = v7729;

    // 0x140cd3c12: add rbx, r12
    rbx = v8090;

    // 0x140cd3c3a: mov rbx, rdi
    rbx = v8130;

    // 0x140cd3c63: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7693;

    // 0x140cd3c67: or rbx, rax
    rbx = v8188;

    // 0x140cd3c6a: imul r12, rbx
    r12 = v8150;

    // 0x140cd3c8f: mov r12, rdi
    r12 = v8130;

    // 0x140cd3ca2: imul r13, rbx
    r13 = v8251;

    // 0x140cd3cc7: mov r12, rdi
    r12 = v8130;

    // 0x140cd3cda: imul r13, rbx
    r13 = v8313;

    // 0x140cd3cff: mov r14, rdi
    r14 = v8130;

    // 0x140cd3d12: imul r12, rbx
    r12 = v8375;

    // 0x140cd3d16: mov rcx, r11
    rcx = v7661;

    // 0x140cd3d29: mov rax, qword ptr [rbp - 0x18]
    rax = v7899;

    // 0x140cd3d3e: mov r11, rdi
    r11 = v8130;

    // 0x140cd3d51: imul r14, rbx
    r14 = v8441;

    // 0x140cd3d65: mov rax, qword ptr [rbp - 0x60]
    rax = v7925;

    // 0x140cd3d7a: mov r11, rdi
    r11 = v8130;

    // 0x140cd3d8d: imul r14, rbx
    r14 = v8505;

    // 0x140cd3da1: mov rax, qword ptr [rbp - 0x68]
    rax = v7992;

    // 0x140cd3db6: mov r11, rdi
    r11 = v8130;

    // 0x140cd3dc9: imul r14, rbx
    r14 = v8569;

    // 0x140cd3ddd: mov rax, qword ptr [rbp - 0x20]
    rax = v7966;

    // 0x140cd3df2: mov r11, rdi
    r11 = v8130;

    // 0x140cd3e05: imul r14, rbx
    r14 = v8633;

    // 0x140cd3e19: mov rax, qword ptr [rbp - 0x30]
    rax = v7979;

    // 0x140cd3e4f: imul r8, rbx
    r8 = v8713;

    // 0x140cd3e7b: imul r8, rbx
    r8 = v8766;

    // 0x140cd3e7f: mov r9, qword ptr [rbp - 0x58]
    r9 = v7663;

    // 0x140cd3ec1: mov r12, qword ptr [rbp - 0x28]
    r12 = v7723;

    // 0x140cd3ecc: sub rdi, r8
    rdi = v8851;

    // 0x140cd3edf: add rsi, r8
    rsi = v8877;

    // 0x140cd3ee7: add rsi, rdx
    rsi = v8885;

    // 0x140cd3ef4: mov r13, r15
    r13 = v7665;

    // 0x140cd3f2b: add rdi, r8
    rdi = v8953;

    // 0x140cd3f38: mov rax, qword ptr [rbp - 0x40]
    rax = v8033;

    // 0x140cd3f3c: mov r10, rax
    r10 = v8975;

    // 0x140cd3f3f: xor r10, r8
    r10 = v8973;

    // 0x140cd3f46: mov rcx, r10
    rcx = v8986;

    // 0x140cd3f4d: mov rdx, r10
    rdx = v8986;

    // 0x140cd3f64: mov rbx, rax
    rbx = v8975;

    // 0x140cd3f67: xor rbx, r11
    rbx = v9022;

    // 0x140cd3f6e: mov rcx, rbx
    rcx = v9033;

    // 0x140cd3f75: mov r10, rbx
    r10 = v9033;

    // 0x140cd3f97: mov rbx, rax
    rbx = v8975;

    // 0x140cd3f9a: xor rbx, r11
    rbx = v9084;

    // 0x140cd3fa1: mov rcx, rbx
    rcx = v9095;

    // 0x140cd3fa8: mov r14, rbx
    r14 = v9095;

    // 0x140cd3fe0: mov rbx, rax
    rbx = v8975;

    // 0x140cd3fe3: xor rbx, r11
    rbx = v9161;

    // 0x140cd3fea: mov rcx, rbx
    rcx = v9172;

    // 0x140cd3ff1: mov r14, rbx
    r14 = v9172;

    // 0x140cd4024: mov r11, rax
    r11 = v8975;

    // 0x140cd4027: xor r11, r10
    r11 = v9244;

    // 0x140cd402e: mov rcx, r11
    rcx = v9255;

    // 0x140cd4035: mov r14, r11
    r14 = v9255;

    // 0x140cd406e: mov r9, qword ptr [rbp - 0x50]
    r9 = v8005;

    // 0x140cd4072: mov rdx, r9
    rdx = v9336;

    // 0x140cd4075: xor rdx, r11
    rdx = t132;

    // 0x140cd4078: imul rdx, r11
    rdx = t133;

    // 0x140cd407c: mov rcx, rdx
    rcx = v9347;

    // 0x140cd407f: shr rcx, 0x3c
    rcx = t134;

    // 0x140cd4083: mov r10, rdx
    r10 = v9347;

    // 0x140cd4086: shr r10, 0x20
    r10 = t135;

    // 0x140cd408a: shr r10, cl
    r10 = t136;

    // 0x140cd408d: xor r10, rdx
    r10 = t137;

    // 0x140cd409a: mov r14, r9
    r14 = v9336;

    // 0x140cd409d: xor r14, rbx
    r14 = t138;

    // 0x140cd40a0: imul r14, rbx
    r14 = t139;

    // 0x140cd40a4: mov rcx, r14
    rcx = v9394;

    // 0x140cd40a7: shr rcx, 0x3c
    rcx = t140;

    // 0x140cd40ab: mov rdx, r14
    rdx = v9394;

    // 0x140cd40ae: shr rdx, 0x20
    rdx = t141;

    // 0x140cd40b2: shr rdx, cl
    rdx = t142;

    // 0x140cd40b5: imul r10, r11
    r10 = t143;

    // 0x140cd40b9: xor rdx, r14
    rdx = t144;

    // 0x140cd40bc: imul rdx, rbx
    rdx = t145;

    // 0x140cd40c0: xor r10, rdx
    r10 = t146;

    // 0x140cd40cd: mov rbx, r9
    rbx = v9336;

    // 0x140cd40d0: xor rbx, r11
    rbx = t147;

    // 0x140cd40d3: imul rbx, r11
    rbx = t148;

    // 0x140cd40d7: mov rcx, rbx
    rcx = v9456;

    // 0x140cd40da: shr rcx, 0x3c
    rcx = t149;

    // 0x140cd40de: mov r14, rbx
    r14 = v9456;

    // 0x140cd40e1: shr r14, 0x20
    r14 = t150;

    // 0x140cd40e5: shr r14, cl
    r14 = t151;

    // 0x140cd40f2: xor rcx, r10
    rcx = t152;

    // 0x140cd40f5: xor r14, rbx
    r14 = t153;

    // 0x140cd40f8: imul r14, r11
    r14 = t154;

    // 0x140cd40fc: xor r14, rdx
    r14 = t155;

    // 0x140cd4109: xor r11, r14
    r11 = t156;

    // 0x140cd4124: sub r10, r8
    r10 = v9545;

    // 0x140cd412b: or r11, rcx
    r11 = t157;

    // 0x140cd412e: sete bl
    rbx = t158;

    // 0x140cd413b: mov r14, r9
    r14 = v9336;

    // 0x140cd413e: xor r14, r11
    r14 = t159;

    // 0x140cd4141: imul r14, r11
    r14 = t160;

    // 0x140cd4145: mov rcx, r14
    rcx = v9579;

    // 0x140cd4148: shr rcx, 0x3c
    rcx = t161;

    // 0x140cd414c: mov r15, r14
    r15 = v9579;

    // 0x140cd414f: shr r15, 0x20
    r15 = t162;

    // 0x140cd4153: shr r15, cl
    r15 = t163;

    // 0x140cd4164: xor r15, r14
    r15 = t164;

    // 0x140cd4167: imul r15, r11
    r15 = t165;

    // 0x140cd416e: xor r15, rdx
    r15 = t166;

    // 0x140cd4183: sete cl
    rcx = t167;

    // 0x140cd418c: mov rbx, rcx
    rbx = v9662;

    // 0x140cd419d: mov rsi, r9
    rsi = v9336;

    // 0x140cd41a0: xor rsi, rax
    rsi = t168;

    // 0x140cd41a3: imul rsi, rax
    rsi = t169;

    // 0x140cd41a7: mov rcx, rsi
    rcx = v9693;

    // 0x140cd41aa: shr rcx, 0x3c
    rcx = t170;

    // 0x140cd41ae: mov rdi, rsi
    rdi = v9693;

    // 0x140cd41b1: shr rdi, 0x20
    rdi = t171;

    // 0x140cd41b5: shr rdi, cl
    rdi = t172;

    // 0x140cd41b8: xor rdi, rsi
    rdi = t173;

    // 0x140cd41bb: imul rdi, rax
    rdi = t174;

    // 0x140cd41bf: xor rdi, rdx
    rdi = t175;

    // 0x140cd41c9: add r10, r8
    r10 = v9521;

    // 0x140cd41cc: mov rax, rdi
    rax = v9733;

    // 0x140cd41cf: sub rax, r10
    rax = v9759;

    // 0x140cd41dc: add r11, rax
    r11 = t176;

    // 0x140cd41ed: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7912;

    // 0x140cd41f1: mov rsi, rdi
    rsi = v9785;

    // 0x140cd41f4: xor rsi, rdx
    rsi = t177;

    // 0x140cd41f7: imul rsi, rdx
    rsi = t178;

    // 0x140cd41fb: mov rcx, rsi
    rcx = v9796;

    // 0x140cd41fe: shr rcx, 0x3c
    rcx = t179;

    // 0x140cd4202: mov rax, rsi
    rax = v9796;

    // 0x140cd4205: shr rax, 0x20
    rax = t180;

    // 0x140cd4209: shr rax, cl
    rax = t181;

    // 0x140cd420c: add r11, r10
    r11 = v9751;

    // 0x140cd420f: xor rax, rsi
    rax = t182;

    // 0x140cd4212: imul rax, rdx
    rax = t183;

    // 0x140cd4220: mov rsi, rdi
    rsi = v9785;

    // 0x140cd4223: mov r15, rdi
    r15 = v9785;

    // 0x140cd4226: xor rsi, rdx
    rsi = t184;

    // 0x140cd4229: imul rsi, rdx
    rsi = t185;

    // 0x140cd422d: mov rcx, rsi
    rcx = v9857;

    // 0x140cd4230: shr rcx, 0x3c
    rcx = t186;

    // 0x140cd4234: mov rdi, rsi
    rdi = v9857;

    // 0x140cd4237: shr rdi, 0x20
    rdi = t187;

    // 0x140cd423b: shr rdi, cl
    rdi = t188;

    // 0x140cd423e: xor rdi, rsi
    rdi = t189;

    // 0x140cd4241: imul rdi, rdx
    rdi = t190;

    // 0x140cd4245: xor rdi, rax
    rdi = t191;

    // 0x140cd4252: xor rdx, rdi
    rdx = t192;

    // 0x140cd425f: mov r8, r15
    r8 = v9848;

    // 0x140cd4262: xor r8, rdi
    r8 = t193;

    // 0x140cd4265: imul r8, rdi
    r8 = t194;

    // 0x140cd4269: mov rcx, r8
    rcx = v9924;

    // 0x140cd426c: shr rcx, 0x3c
    rcx = t195;

    // 0x140cd4270: mov rsi, r8
    rsi = v9924;

    // 0x140cd4273: shr rsi, 0x20
    rsi = t196;

    // 0x140cd4277: shr rsi, cl
    rsi = t197;

    // 0x140cd427a: xor rsi, r8
    rsi = t198;

    // 0x140cd427d: imul rsi, rdi
    rsi = t199;

    // 0x140cd4281: xor rsi, rax
    rsi = t200;

    // 0x140cd428e: mov r8, r15
    r8 = v9848;

    // 0x140cd4291: xor r8, rdi
    r8 = t201;

    // 0x140cd4294: imul r8, rdi
    r8 = t202;

    // 0x140cd4298: mov rcx, r8
    rcx = v9982;

    // 0x140cd429b: shr rcx, 0x3c
    rcx = t203;

    // 0x140cd429f: mov r10, r8
    r10 = v9982;

    // 0x140cd42a2: shr r10, 0x20
    r10 = t204;

    // 0x140cd42a6: shr r10, cl
    r10 = t205;

    // 0x140cd42b3: xor rcx, rsi
    rcx = t206;

    // 0x140cd42b6: or rcx, rdx
    rcx = t207;

    // 0x140cd42b9: xor r10, r8
    r10 = t208;

    // 0x140cd42bc: imul r10, rdi
    r10 = t209;

    // 0x140cd42c0: xor r10, rax
    r10 = t210;

    // 0x140cd42cd: xor rdx, r10
    rdx = t211;

    // 0x140cd42d0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8175;

    // 0x140cd42e3: sub r9, r11
    r9 = v10065;

    // 0x140cd42f3: or rdx, rcx
    rdx = t212;

    // 0x140cd42f6: sete sil
    rsi = t213;

    // 0x140cd42fa: mov r8, rsi
    r8 = v10106;

    // 0x140cd4307: mov rsi, r15
    rsi = v9848;

    // 0x140cd430a: xor rsi, rdx
    rsi = t214;

    // 0x140cd430d: imul rsi, rdx
    rsi = t215;

    // 0x140cd4311: mov rcx, rsi
    rcx = v10121;

    // 0x140cd4314: shr rcx, 0x3c
    rcx = t216;

    // 0x140cd4318: mov r12, rsi
    r12 = v10121;

    // 0x140cd431b: shr r12, 0x20
    r12 = t217;

    // 0x140cd431f: shr r12, cl
    r12 = t218;

    // 0x140cd4329: xor r12, rsi
    r12 = t219;

    // 0x140cd432c: imul r12, rdx
    r12 = t220;

    // 0x140cd4330: xor r12, rax
    r12 = t221;

    // 0x140cd4333: mov rax, r12
    rax = v10179;

    // 0x140cd4336: sub rax, r11
    rax = v10186;

    // 0x140cd4339: sub rax, r9
    rax = v10188;

    // 0x140cd4346: add rbx, rax
    rbx = t222;

    // 0x140cd435c: mov r14, r13
    r14 = v8907;

    // 0x140cd4362: mov rdx, rcx
    rdx = v10237;

    // 0x140cd436f: mov rsi, r15
    rsi = v9848;

    // 0x140cd4372: xor rsi, rax
    rsi = t223;

    // 0x140cd4375: imul rsi, rax
    rsi = t224;

    // 0x140cd4379: mov rcx, rsi
    rcx = v10252;

    // 0x140cd437c: shr rcx, 0x3c
    rcx = t225;

    // 0x140cd4380: mov rdi, rsi
    rdi = v10252;

    // 0x140cd4383: shr rdi, 0x20
    rdi = t226;

    // 0x140cd4387: shr rdi, cl
    rdi = t227;

    // 0x140cd438a: xor rdi, rsi
    rdi = t228;

    // 0x140cd4397: mov r10, r15
    r10 = v9848;

    // 0x140cd439a: xor r10, r8
    r10 = t229;

    // 0x140cd439d: imul r10, r8
    r10 = t230;

    // 0x140cd43a1: mov rcx, r10
    rcx = v10299;

    // 0x140cd43a4: shr rcx, 0x3c
    rcx = t231;

    // 0x140cd43a8: mov rsi, r10
    rsi = v10299;

    // 0x140cd43ab: shr rsi, 0x20
    rsi = t232;

    // 0x140cd43af: shr rsi, cl
    rsi = t233;

    // 0x140cd43b2: imul rdi, rax
    rdi = t234;

    // 0x140cd43b6: xor rsi, r10
    rsi = t235;

    // 0x140cd43b9: imul rsi, r8
    rsi = t236;

    // 0x140cd43bd: xor rsi, rdi
    rsi = t237;

    // 0x140cd43ca: mov r8, r15
    r8 = v9848;

    // 0x140cd43cd: xor r8, rax
    r8 = t238;

    // 0x140cd43d0: imul r8, rax
    r8 = t239;

    // 0x140cd43d4: mov rcx, r8
    rcx = v10361;

    // 0x140cd43d7: shr rcx, 0x3c
    rcx = t240;

    // 0x140cd43db: mov r10, r8
    r10 = v10361;

    // 0x140cd43de: shr r10, 0x20
    r10 = t241;

    // 0x140cd43e2: shr r10, cl
    r10 = t242;

    // 0x140cd43ef: xor rcx, rsi
    rcx = t243;

    // 0x140cd43f2: xor r10, r8
    r10 = t244;

    // 0x140cd43f5: imul r10, rax
    r10 = t245;

    // 0x140cd43f9: xor r10, rdi
    r10 = t246;

    // 0x140cd4406: xor r8, r10
    r8 = t247;

    // 0x140cd4409: or r8, rcx
    r8 = t248;

    // 0x140cd4416: mov rsi, r15
    rsi = v9848;

    // 0x140cd4419: mov r13, r15
    r13 = v9848;

    // 0x140cd441c: xor rsi, rax
    rsi = t249;

    // 0x140cd441f: imul rsi, rax
    rsi = t250;

    // 0x140cd4423: mov rcx, rsi
    rcx = v10446;

    // 0x140cd4426: shr rcx, 0x3c
    rcx = t251;

    // 0x140cd442a: mov r10, rsi
    r10 = v10446;

    // 0x140cd442d: shr r10, 0x20
    r10 = t252;

    // 0x140cd4431: shr r10, cl
    r10 = t253;

    // 0x140cd4434: xor r10, rsi
    r10 = t254;

    // 0x140cd4437: imul r10, rax
    r10 = t255;

    // 0x140cd443b: xor r10, rdi
    r10 = t256;

    // 0x140cd4448: xor rcx, r10
    rcx = t257;

    // 0x140cd444e: mov r15, rdx
    r15 = v10239;

    // 0x140cd4458: add rsi, r11
    rsi = v9825;

    // 0x140cd4465: sub rdx, rsi
    rdx = v10523;

    // 0x140cd447a: or rcx, r8
    rcx = t258;

    // 0x140cd447d: sete r10b
    r10 = t259;

    // 0x140cd448b: mov rax, r13
    rax = v10437;

    // 0x140cd448e: xor rax, r8
    rax = t260;

    // 0x140cd4491: imul rax, r8
    rax = t261;

    // 0x140cd4495: mov rcx, rax
    rcx = v10577;

    // 0x140cd4498: shr rcx, 0x3c
    rcx = t262;

    // 0x140cd449c: mov r13, rax
    r13 = v10577;

    // 0x140cd449f: shr r13, 0x20
    r13 = t263;

    // 0x140cd44a3: shr r13, cl
    r13 = t264;

    // 0x140cd44ad: xor r13, rax
    r13 = t265;

    // 0x140cd44b0: imul r13, r8
    r13 = t266;

    // 0x140cd44b4: xor r13, rdi
    r13 = t267;

    // 0x140cd44b7: sub r13, r11
    r13 = v10635;

    // 0x140cd44ba: sub r13, r9
    r13 = v10642;

    // 0x140cd44bd: sub r13, rbx
    r13 = v10650;

    // 0x140cd44c0: sub r13, rdx
    r13 = v10658;

    // 0x140cd44cd: add rax, r13
    rax = t268;

    // 0x140cd44d0: add rsi, qword ptr [rbp - 0x78]
    rsi = v7860;

    // 0x140cd44d4: add rsi, rdx
    rsi = v10684;

    // 0x140cd44e8: add rcx, rax
    rcx = v10702;

    // 0x140cd44ef: mov rcx, r14
    rcx = v10235;

    // 0x140cd44fb: mov rax, qword ptr [rbp - 0x40]
    rax = v8033;

    // 0x140cd450c: mov r14, qword ptr [rbp - 0x98]
    r14 = v7873;

    // 0x140cd4513: imul r10, r14
    r10 = t269;

    // 0x140cd4517: sub r10, rax
    r10 = v10767;

    // 0x140cd451f: add r10, rax
    r10 = v10756;

    // 0x140cd4522: mov eax, r14d
    rax = t270;

    // 0x140cd4525: and eax, 0x7d3d29
    rax = t271;

    // 0x140cd452a: add eax, eax
    rax = t272;

    // 0x140cd4531: lea edi, [r14 + rcx]
    rdi = t273;

    // 0x140cd453a: and edi, esi
    rdi = t274;

    // 0x140cd453c: neg eax
    rax = t275;

    // 0x140cd453e: lea r8d, [r14 + rax]
    r8 = t276;

    // 0x140cd4542: add r8d, 0x47d3d29
    r8 = t277;

    // 0x140cd4549: and r8d, esi
    r8 = t278;

    // 0x140cd454c: mov r11, r14
    r11 = v10765;

    // 0x140cd454f: shr r11, 0x1b
    r11 = t279;

    // 0x140cd4553: mov r9, r14
    r9 = v10765;

    // 0x140cd4556: shr r9, 0x1a
    r9 = t280;

    // 0x140cd455a: and r9d, 0x4ae066d
    r9 = t281;

    // 0x140cd4565: setb al
    rax = t282;

    // 0x140cd456d: seta bl
    rbx = t283;

    // 0x140cd4570: add r11d, eax
    r11 = t284;

    // 0x140cd4579: lea edi, [r11 + r15]
    rdi = t285;

    // 0x140cd457d: mov edx, edi
    rdx = t285;

    // 0x140cd457f: and edx, esi
    rdx = t286;

    // 0x140cd4581: sub edi, r9d
    rdi = t287;

    // 0x140cd4584: sub edi, ebx
    rdi = t288;

    // 0x140cd4586: and esi, edi
    rsi = t289;

    // 0x140cd4588: shl rdi, 0x1b
    rdi = t290;

    // 0x140cd458c: or r8, rdi
    r8 = t291;

    // 0x140cd458f: mov rdi, r14
    rdi = v10765;

    // 0x140cd4592: shr rdi, 0x36
    rdi = t292;

    // 0x140cd4596: mov r13, r14
    r13 = v10765;

    // 0x140cd4599: shr r13, 0x35
    r13 = t293;

    // 0x140cd459d: and r13d, 5
    r13 = t294;

    // 0x140cd45aa: sete cl
    rcx = t295;

    // 0x140cd45ad: and ecx, eax
    rcx = t296;

    // 0x140cd45b4: setb al
    rax = t297;

    // 0x140cd45b7: or eax, ecx
    rax = t298;

    // 0x140cd45bd: seta cl
    rcx = t299;

    // 0x140cd45c0: add r9d, ebx
    r9 = t300;

    // 0x140cd45c3: neg r9d
    r9 = t301;

    // 0x140cd45cf: sete dl
    rdx = t302;

    // 0x140cd45d2: and edx, ebx
    rdx = t303;

    // 0x140cd45d4: or edx, ecx
    rdx = t304;

    // 0x140cd45d6: add edx, r13d
    rdx = t305;

    // 0x140cd45d9: add eax, edi
    rax = t306;

    // 0x140cd45db: sub eax, edx
    rax = t307;

    // 0x140cd45e7: and r9, r8
    r9 = t308;

    // 0x140cd45ea: add eax, 2
    rax = t309;

    // 0x140cd45ed: shl rax, 0x36
    rax = t310;

    // 0x140cd45f1: sub r9, r10
    r9 = v11150;

    // 0x140cd45f4: add r9, rax
    r9 = t311;

    // 0x140cd45f7: mov al, byte ptr [rbp - 1]
    rax = t312;

    // 0x140cd45fa: not al
    rax = t313;

    // 0x140cd4602: or rdx, qword ptr [rbp - 0x70]
    rdx = v7693;

    // 0x140cd4606: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10533;

    // 0x140cd460d: or rdx, rsi
    rdx = v11202;

    // 0x140cd4610: mov rax, qword ptr [rbp - 0x80]
    rax = v10606;

    // 0x140cd4614: or rsi, rax
    rsi = v11218;

    // 0x140cd4617: or rdx, rax
    rdx = v11211;

    // 0x140cd461a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9527;

    // 0x140cd4622: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10150;

    // 0x140cd4626: or rcx, qword ptr [rbp - 0x20]
    rcx = v10075;

    // 0x140cd462a: mov rax, qword ptr [rbp - 0x60]
    rax = v7925;

    // 0x140cd462e: sub rax, r14
    rax = t314;

    // 0x140cd4631: or rdx, rcx
    rdx = v11227;

    // 0x140cd4634: mov r11, qword ptr [rbp - 0x28]
    r11 = v9662;

    // 0x140cd4638: or rdx, r11
    rdx = v11259;

    // 0x140cd463b: imul rax, rdx
    rax = v11251;

    // 0x140cd463f: add rax, r14
    rax = t315;

    // 0x140cd4642: mov r8, rax
    r8 = v11279;

    // 0x140cd4645: sub r14, r10
    r14 = v10765;

    // 0x140cd4648: sub r14, r9
    r14 = v11289;

    // 0x140cd464b: add r9, r10
    r9 = v10783;

    // 0x140cd464e: mov rax, rcx
    rax = v11242;

    // 0x140cd4651: or rax, rsi
    rax = v11220;

    // 0x140cd4654: or rax, r11
    rax = v11266;

    // 0x140cd465b: add r9, r14
    r9 = v11329;

    // 0x140cd465e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7540;

    // 0x140cd4665: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10714;

    // 0x140cd4670: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7886;

    // 0x140cd4677: mov r9, qword ptr [rbp - 0x48]
    r9 = v7912;

    // 0x140cd467b: sub rdi, r9
    rdi = t316;

    // 0x140cd467e: or rax, rbx
    rax = v11234;

    // 0x140cd4681: mov r13, qword ptr [rbp - 0x38]
    r13 = v9316;

    // 0x140cd4685: or rax, r13
    rax = v11386;

    // 0x140cd468c: add rdi, r9
    rdi = v11369;

    // 0x140cd469a: mov r14, qword ptr [rbp - 0x40]
    r14 = v8033;

    // 0x140cd469e: mov rdi, r14
    rdi = v11429;

    // 0x140cd46a1: mov r15, qword ptr [rbp - 0x68]
    r15 = v7992;

    // 0x140cd46a5: or rdi, r15
    rdi = v11433;

    // 0x140cd46a8: lea r8, [r14 + r15]
    r8 = v11433;

    // 0x140cd46ac: mov r9, r8
    r9 = v11442;

    // 0x140cd46bc: mov r10, r14
    r10 = v11429;

    // 0x140cd46c2: and r9, rdi
    r9 = t317;

    // 0x140cd46c9: shr r15, 0x22
    r15 = t318;

    // 0x140cd46d0: or ebx, r15d
    rbx = t319;

    // 0x140cd46d6: adc r14d, r15d
    r14 = t320;

    // 0x140cd46df: sbb r14d, ebx
    r14 = t321;

    // 0x140cd46e2: shl r14, 0x22
    r14 = t322;

    // 0x140cd46e6: or r14, r8
    r14 = v11537;

    // 0x140cd46e9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7938;

    // 0x140cd46f0: sub rdi, r14
    rdi = t323;

    // 0x140cd46f7: add rdi, r14
    rdi = v11544;

    // 0x140cd4701: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v7841;

    // 0x140cd4717: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7953;

    // 0x140cd471e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8018;

    // 0x140cd4725: sub rdi, rdx
    rdi = t324;

    // 0x140cd472c: add rdi, rdx
    rdi = v11607;

    // 0x140cd4736: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8005;

    // 0x140cd473a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8108;

    // 0x140cd4741: sub rdx, rdi
    rdx = v11642;

    // 0x140cd4748: add rdx, rdi
    rdx = v11644;

    // 0x140cd475c: mov r8, qword ptr [rbp - 0x90]
    r8 = v9733;

    // 0x140cd4763: sub rax, r8
    rax = t325;

    // 0x140cd476b: sub r12, r8
    r12 = t326;

    // 0x140cd476e: sub r12, rax
    r12 = v11693;

    // 0x140cd477b: add rdx, r12
    rdx = t327;

    // 0x140cd4783: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7860;

    // 0x140cd4787: mov r10, qword ptr [rbp - 0x58]
    r10 = v7663;

    // 0x140cd478e: add rdi, r8
    rdi = t328;

    // 0x140cd4791: add rdi, rax
    rdi = v11735;

    // 0x140cd479e: add rax, rdi
    rax = t329;

    // 0x140cd47a1: add rax, rdx
    rax = v11753;

    // 0x140cd47d1: add rdx, rdi
    rdx = v11792;

    // 0x140cd47d9: sub rdi, rdx
    rdi = v11788;

    // 0x140cd47e6: add r8, rdi
    r8 = v11814;

    // 0x140cd47ee: sub rdi, r8
    rdi = v11806;

    // 0x140cd47fb: add r9, rdi
    r9 = v11836;

    // 0x140cd4802: sub rdi, r9
    rdi = v11828;

    // 0x140cd480f: add rcx, rdi
    rcx = v11858;

    // 0x140cd4816: add rax, r10
    rax = v11725;

    // 0x140cd4819: add rax, rdx
    rax = v11872;

    // 0x140cd481c: add rax, r8
    rax = v11880;

    // 0x140cd481f: add rax, r9
    rax = v11888;

    // 0x140cd4822: add rax, rcx
    rax = v11896;

    // 0x140cd4836: mov r12, r11
    r12 = v11341;

    // 0x140cd4840: pop rbp
    rbp = v7554;

    // 0x1403a69a5: mov rsp, r12
    rsp = v11930;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11333;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11399;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6699;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11287;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11565;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11588;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11623;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7262;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11658;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11964;

    // 0x14014ff7b: mov rax, rcx
    rax = v11958;

    // 0x14014ff88: mov r10, rsi
    r10 = v12092;

    // 0x14014ff8b: imul r10, r8
    r10 = t330;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12100;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t331;

    // 0x14014ff96: mov rcx, r10
    rcx = v12100;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t332;

    // 0x14014ff9d: shr rbx, cl
    rbx = t333;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12014;

    // 0x14014ffa3: xor rbx, r10
    rbx = t334;

    // 0x14014ffa6: imul rbx, r8
    rbx = t335;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t336;

    // 0x14014ffb1: or rax, r9
    rax = v11988;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t337;

    // 0x14014ffc9: neg rcx
    rcx = t338;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t339;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t340;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t341;

    // 0x14014fff8: imul rdx, rbx
    rdx = t342;

    // 0x140150003: sub r9, rdx
    r9 = t343;

    // 0x140150006: mov rdx, rax
    rdx = v12156;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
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
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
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

    // 0x140435faa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001edb6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001edc7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141434daa: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141434dc8: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x141434de9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf572f4a6d3e13a39;

    // 0x141434dec: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141434dfc: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf572f4a6d3e13a3a;

    // 0x141434e3a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb2eef2c26f4ce7ce;

    // 0x141434e74: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x85d3378e4de7b1a2;

    // 0x141434e7d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x141434ec2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3043;

    // 0x141434f29: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3166;

    // 0x141434f34: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3193;

    // 0x141434f4d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x141434f54: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3242;

    // 0x141434f62: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141434f9a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3333;

    // 0x141434fa1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3351;

    // 0x141435040: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t428;
    *(uint8_t*)0x7fff001fedce = t429;
    *(uint8_t*)0x7fff001fedcd = t430;
    *(uint8_t*)0x7fff001fedcc = t431;
    *(uint8_t*)0x7fff001fedcb = t432;
    *(uint8_t*)0x7fff001fedca = t433;
    *(uint8_t*)0x7fff001fedc9 = t434;
    *(uint64_t*)0x7fff001fedc8 = v3421;

    // 0x1414350cf: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t435;
    *(uint8_t*)0x7fff001fee2f = t435;

    // 0x1414350df: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1414350e6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x54e22a16a068339;

    // 0x1414350ed: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3753;

    // 0x1414350fd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3772;

    // 0x141435103: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3790;

    // 0x141435186: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v3814;

    // 0x1414351c2: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3768;

    // 0x14143520e: cmp r13, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x14143521e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4122;

    // 0x141435315: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd8c8a0e2ec71b229;

    // 0x141435326: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4428;

    // 0x141435340: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4466;

    // 0x14143534c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4486;

    // 0x141435359: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4484;

    // 0x141435364: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4521;

    // 0x141435374: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4548;

    // 0x1414353c8: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4640;

    // 0x1414353d8: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v4660;

    // 0x141435434: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4745;

    // 0x141435497: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v4890;

    // 0x1414354f2: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4999;

    // 0x14143553d: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5093;

    // 0x14143555f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5136;

    // 0x1414355cd: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t451;
    *(uint8_t*)0x7fff001fee16 = t452;
    *(uint8_t*)0x7fff001fee15 = t453;
    *(uint8_t*)0x7fff001fee14 = t454;
    *(uint8_t*)0x7fff001fee13 = t455;
    *(uint8_t*)0x7fff001fee12 = t456;
    *(uint8_t*)0x7fff001fee11 = t457;
    *(uint64_t*)0x7fff001fee10 = v5230;

    // 0x1414355df: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t458;
    *(uint8_t*)0x7fff001fed7e = t459;
    *(uint8_t*)0x7fff001fed7d = t460;
    *(uint8_t*)0x7fff001fed7c = t461;
    *(uint8_t*)0x7fff001fed7b = t462;
    *(uint8_t*)0x7fff001fed7a = t463;
    *(uint8_t*)0x7fff001fed79 = t464;
    *(uint64_t*)0x7fff001fed78 = v5245;

    // 0x141435610: and r14d, 0x255e001
    *(bytes<0>*)<sym> = t465;

    // 0x141435617: cmp r9, r15
    *(bytes<0>*)<sym> = t466;

    // 0x14143561a: adc r12d, 0
    *(bytes<0>*)<sym> = t467;

    // 0x141435621: cmp r9, rax
    *(bytes<0>*)<sym> = t468;

    // 0x141435624: sbb r12d, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x14143562a: add r12d, 0x52af000
    *(bytes<0>*)<sym> = t470;

    // 0x141435686: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v5510;

    // 0x1414356aa: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t478;
    *(uint8_t*)0x7fff001fed8e = t479;
    *(uint8_t*)0x7fff001fed8d = t480;
    *(uint8_t*)0x7fff001fed8c = t481;
    *(uint8_t*)0x7fff001fed8b = t482;
    *(uint8_t*)0x7fff001fed8a = t483;
    *(uint8_t*)0x7fff001fed89 = t484;
    *(uint64_t*)0x7fff001fed88 = v5543;

    // 0x141435740: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143577a: cmp r15, rdi
    *(bytes<0>*)<sym> = v5604;

    // 0x141435781: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5648;

    // 0x1414357b3: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x5ab3d10;

    // 0x1414357e9: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414357f7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141435803: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x7b0ff5c;

    // 0x14143587b: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x254c2f0;

    // 0x1414358a3: cmp edx, 0x4f00a4
    *(bytes<0>*)<sym> = 0xffb0ff5d;

    // 0x1414358b1: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x4f00a3;

    // 0x1414359b2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t485;
    *(uint8_t*)0x7fff001fed96 = t486;
    *(uint8_t*)0x7fff001fed95 = t487;
    *(uint8_t*)0x7fff001fed94 = t488;
    *(uint8_t*)0x7fff001fed93 = t489;
    *(uint8_t*)0x7fff001fed92 = t490;
    *(uint8_t*)0x7fff001fed91 = t491;
    *(uint64_t*)0x7fff001fed90 = v6608;

    // 0x1414359c8: mov qword ptr [r11 + r9], r8
    *(uint8_t*)0x7fff001fed47 = 0x30;
    *(uint8_t*)0x7fff001fed46 = 0x66;
    *(uint8_t*)0x7fff001fed45 = 0xc2;
    *(uint8_t*)0x7fff001fed44 = 0xe9;
    *(uint8_t*)0x7fff001fed43 = 0x8e;
    *(uint8_t*)0x7fff001fed42 = 0x11;
    *(uint8_t*)0x7fff001fed41 = 0x5;
    *(uint64_t*)0x7fff001fed40 = v6621;

    // 0x1414359e3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9c163c75232e71b6;

    // 0x1414359ea: mov qword ptr [rbx], rcx
    *(uint64_t*)0x7fff001fee40 = v6673;

    // 0x1414359f1: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v6686;

    // 0x1414359fc: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6699;

    // 0x141435a07: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v6712;

    // 0x141435a42: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6770;

    // 0x141435a49: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6785;

    // 0x141435a87: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6842;

    // 0x141435b70: mov qword ptr [rcx + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v7113;

    // 0x141435b8a: movzx r8d, al
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x141435bb2: mov qword ptr [rcx + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v7191;

    // 0x141435c0a: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t515;
    *(uint8_t*)0x7fff001fef96 = t516;
    *(uint8_t*)0x7fff001fef95 = t517;
    *(uint8_t*)0x7fff001fef94 = t518;
    *(uint8_t*)0x7fff001fef93 = t519;
    *(uint8_t*)0x7fff001fef92 = t520;
    *(uint8_t*)0x7fff001fef91 = t521;
    *(uint64_t*)0x7fff001fef90 = v7262;

    // 0x141435c78: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7397;

    // 0x142bb191c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7566;

    // 0x142bb192a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7585;

    // 0x142bb193f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7600;

    // 0x140cd3a6f: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x49;
    *(uint8_t*)0x7fff001fee31 = 0xd0;
    *(uint64_t*)0x7fff001fee30 = v7554;

    // 0x140cd3aab: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa3a2d0066b23ca1;

    // 0x140cd3ab1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7693;

    // 0x140cd3ac1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfa3a2d0066b23ca2;

    // 0x140cd3aeb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7723;

    // 0x140cd3af5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v7663;

    // 0x140cd3b09: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7803;

    // 0x140cd3b28: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x59;
    *(uint8_t*)0x7fff001fed5e = 0xaf;
    *(uint8_t*)0x7fff001fed5d = 0x11;
    *(uint8_t*)0x7fff001fed5c = 0x69;
    *(uint8_t*)0x7fff001fed5b = 0x82;
    *(uint8_t*)0x7fff001fed5a = 0x6a;
    *(uint8_t*)0x7fff001fed59 = 0x4e;
    *(uint64_t*)0x7fff001fed58 = v7841;

    // 0x140cd3b33: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0x61;
    *(uint8_t*)0x7fff001fedbd = 0xc0;
    *(uint8_t*)0x7fff001fedbc = 0x2f;
    *(uint8_t*)0x7fff001fedbb = 0xaf;
    *(uint8_t*)0x7fff001fedba = 0x72;
    *(uint8_t*)0x7fff001fedb9 = 0xf4;
    *(uint64_t*)0x7fff001fedb8 = v7860;

    // 0x140cd3b3c: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t522;
    *(uint8_t*)0x7fff001fed9e = t523;
    *(uint8_t*)0x7fff001fed9d = t524;
    *(uint8_t*)0x7fff001fed9c = t525;
    *(uint8_t*)0x7fff001fed9b = t526;
    *(uint8_t*)0x7fff001fed9a = t527;
    *(uint8_t*)0x7fff001fed99 = t528;
    *(uint64_t*)0x7fff001fed98 = v7873;

    // 0x140cd3b48: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t529;
    *(uint8_t*)0x7fff001fed7e = t530;
    *(uint8_t*)0x7fff001fed7d = t531;
    *(uint8_t*)0x7fff001fed7c = t532;
    *(uint8_t*)0x7fff001fed7b = t533;
    *(uint8_t*)0x7fff001fed7a = t534;
    *(uint8_t*)0x7fff001fed79 = t535;
    *(uint64_t*)0x7fff001fed78 = v7886;

    // 0x140cd3b54: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7899;

    // 0x140cd3b5d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v7912;

    // 0x140cd3b69: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t543;
    *(uint8_t*)0x7fff001fedd6 = t544;
    *(uint8_t*)0x7fff001fedd5 = t545;
    *(uint8_t*)0x7fff001fedd4 = t546;
    *(uint8_t*)0x7fff001fedd3 = t547;
    *(uint8_t*)0x7fff001fedd2 = t548;
    *(uint8_t*)0x7fff001fedd1 = t549;
    *(uint64_t*)0x7fff001fedd0 = v7925;

    // 0x140cd3b75: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t550;
    *(uint8_t*)0x7fff001fed6e = t551;
    *(uint8_t*)0x7fff001fed6d = t552;
    *(uint8_t*)0x7fff001fed6c = t553;
    *(uint8_t*)0x7fff001fed6b = t554;
    *(uint8_t*)0x7fff001fed6a = t555;
    *(uint8_t*)0x7fff001fed69 = t556;
    *(uint64_t*)0x7fff001fed68 = v7938;

    // 0x140cd3b8c: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t557;
    *(uint8_t*)0x7fff001fed86 = t558;
    *(uint8_t*)0x7fff001fed85 = t559;
    *(uint8_t*)0x7fff001fed84 = t560;
    *(uint8_t*)0x7fff001fed83 = t561;
    *(uint8_t*)0x7fff001fed82 = t562;
    *(uint8_t*)0x7fff001fed81 = t563;
    *(uint64_t*)0x7fff001fed80 = v7953;

    // 0x140cd3b9b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t564;
    *(uint8_t*)0x7fff001fee16 = t565;
    *(uint8_t*)0x7fff001fee15 = t566;
    *(uint8_t*)0x7fff001fee14 = t567;
    *(uint8_t*)0x7fff001fee13 = t568;
    *(uint8_t*)0x7fff001fee12 = t569;
    *(uint8_t*)0x7fff001fee11 = t570;
    *(uint64_t*)0x7fff001fee10 = v7966;

    // 0x140cd3ba7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t571;
    *(uint8_t*)0x7fff001fee06 = t572;
    *(uint8_t*)0x7fff001fee05 = t573;
    *(uint8_t*)0x7fff001fee04 = t574;
    *(uint8_t*)0x7fff001fee03 = t575;
    *(uint8_t*)0x7fff001fee02 = t576;
    *(uint8_t*)0x7fff001fee01 = t577;
    *(uint64_t*)0x7fff001fee00 = v7979;

    // 0x140cd3bb3: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t578;
    *(uint8_t*)0x7fff001fedce = t579;
    *(uint8_t*)0x7fff001fedcd = t580;
    *(uint8_t*)0x7fff001fedcc = t581;
    *(uint8_t*)0x7fff001fedcb = t582;
    *(uint8_t*)0x7fff001fedca = t583;
    *(uint8_t*)0x7fff001fedc9 = t584;
    *(uint64_t*)0x7fff001fedc8 = v7992;

    // 0x140cd3bbf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t585;
    *(uint8_t*)0x7fff001fede6 = t586;
    *(uint8_t*)0x7fff001fede5 = t587;
    *(uint8_t*)0x7fff001fede4 = t588;
    *(uint8_t*)0x7fff001fede3 = t589;
    *(uint8_t*)0x7fff001fede2 = t590;
    *(uint8_t*)0x7fff001fede1 = t591;
    *(uint64_t*)0x7fff001fede0 = v8005;

    // 0x140cd3bcb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0xcb;
    *(uint8_t*)0x7fff001fed65 = 0xf;
    *(uint8_t*)0x7fff001fed64 = 0x63;
    *(uint8_t*)0x7fff001fed63 = 0xe1;
    *(uint8_t*)0x7fff001fed62 = 0x35;
    *(uint8_t*)0x7fff001fed61 = 0xf8;
    *(uint64_t*)0x7fff001fed60 = v8018;

    // 0x140cd3be0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8033;

    // 0x140cd3bf7: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7540;

    // 0x140cd3c23: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8108;

    // 0x140cd3c59: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x8a90f5ed1687857e;

    // 0x140cd3c5f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8175;

    // 0x140cd3c7e: mov qword ptr [r12 + r14], r13
    *(uint8_t*)0x7fff001fed57 = t557;
    *(uint8_t*)0x7fff001fed56 = t558;
    *(uint8_t*)0x7fff001fed55 = t559;
    *(uint8_t*)0x7fff001fed54 = t560;
    *(uint8_t*)0x7fff001fed53 = t561;
    *(uint8_t*)0x7fff001fed52 = t562;
    *(uint8_t*)0x7fff001fed51 = t563;
    *(uint64_t*)0x7fff001fed50 = v7953;

    // 0x140cd3cb6: mov qword ptr [r12 + r14], r9
    *(uint8_t*)0x7fff001fed57 = t536;
    *(uint8_t*)0x7fff001fed56 = t537;
    *(uint8_t*)0x7fff001fed55 = t538;
    *(uint8_t*)0x7fff001fed54 = t539;
    *(uint8_t*)0x7fff001fed53 = t540;
    *(uint8_t*)0x7fff001fed52 = t541;
    *(uint8_t*)0x7fff001fed51 = t542;
    *(uint64_t*)0x7fff001fed50 = v7912;

    // 0x140cd3cee: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001fed57 = t592;
    *(uint8_t*)0x7fff001fed56 = t593;
    *(uint8_t*)0x7fff001fed55 = t594;
    *(uint8_t*)0x7fff001fed54 = t595;
    *(uint8_t*)0x7fff001fed53 = t596;
    *(uint8_t*)0x7fff001fed52 = t597;
    *(uint8_t*)0x7fff001fed51 = t598;
    *(uint64_t*)0x7fff001fed50 = v7951;

    // 0x140cd3d2d: mov qword ptr [r14 + r10], rax
    *(uint64_t*)0x7fff001fed50 = v8407;

    // 0x140cd3d69: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fed57 = t599;
    *(uint8_t*)0x7fff001fed56 = t600;
    *(uint8_t*)0x7fff001fed55 = t601;
    *(uint8_t*)0x7fff001fed54 = t602;
    *(uint8_t*)0x7fff001fed53 = t603;
    *(uint8_t*)0x7fff001fed52 = t604;
    *(uint8_t*)0x7fff001fed51 = t605;
    *(uint64_t*)0x7fff001fed50 = v8471;

    // 0x140cd3da5: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fed57 = t606;
    *(uint8_t*)0x7fff001fed56 = t607;
    *(uint8_t*)0x7fff001fed55 = t608;
    *(uint8_t*)0x7fff001fed54 = t609;
    *(uint8_t*)0x7fff001fed53 = t610;
    *(uint8_t*)0x7fff001fed52 = t611;
    *(uint8_t*)0x7fff001fed51 = t612;
    *(uint64_t*)0x7fff001fed50 = v8535;

    // 0x140cd3de1: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fed57 = t613;
    *(uint8_t*)0x7fff001fed56 = t614;
    *(uint8_t*)0x7fff001fed55 = t615;
    *(uint8_t*)0x7fff001fed54 = t616;
    *(uint8_t*)0x7fff001fed53 = t617;
    *(uint8_t*)0x7fff001fed52 = t618;
    *(uint8_t*)0x7fff001fed51 = t619;
    *(uint64_t*)0x7fff001fed50 = v8599;

    // 0x140cd3e1d: mov qword ptr [r11 + r10], rax
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v8663;

    // 0x140cd3e53: mov qword ptr [r8 + rax], r10
    *(uint64_t*)0x7fff001fed50 = v8705;

    // 0x140cd3e57: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xf2;
    *(uint8_t*)0x7fff001fed96 = 0x4e;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0x91;
    *(uint8_t*)0x7fff001fed93 = 0x63;
    *(uint8_t*)0x7fff001fed92 = 0x40;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8686;

    // 0x140cd3e93: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed57 = 0xf2;
    *(uint8_t*)0x7fff001fed56 = 0x4e;
    *(uint8_t*)0x7fff001fed55 = 0x76;
    *(uint8_t*)0x7fff001fed54 = 0x91;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v8686;

    // 0x140cd4053: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe190302762e12cd6;

    // 0x140cd4060: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9316;

    // 0x140cd4116: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9527;

    // 0x140cd4160: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8965;

    // 0x140cd417b: cmp r15, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x140cd418f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9662;

    // 0x140cd41c2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t628;
    *(uint8_t*)0x7fff001feda6 = t629;
    *(uint8_t*)0x7fff001feda5 = t630;
    *(uint8_t*)0x7fff001feda4 = t631;
    *(uint8_t*)0x7fff001feda3 = t632;
    *(uint8_t*)0x7fff001feda2 = t633;
    *(uint8_t*)0x7fff001feda1 = t634;
    *(uint64_t*)0x7fff001feda0 = v9733;

    // 0x140cd42e9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10075;

    // 0x140cd4325: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10150;

    // 0x140cd4359: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7dd3dd16ef279fb6;

    // 0x140cd446c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10533;

    // 0x140cd44a9: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10606;

    // 0x140cd44eb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x36;
    *(uint8_t*)0x7fff001fee1e = 0xef;
    *(uint8_t*)0x7fff001fee1d = 0xba;
    *(uint8_t*)0x7fff001fee1c = 0x28;
    *(uint8_t*)0x7fff001fee1b = 0xeb;
    *(uint8_t*)0x7fff001fee1a = 0xb6;
    *(uint8_t*)0x7fff001fee19 = 0x70;
    *(uint64_t*)0x7fff001fee18 = v10714;

    // 0x140cd44f2: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x13;

    // 0x140cd4522: mov eax, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x140cd4525: and eax, 0x7d3d29
    *(bytes<0>*)<sym> = t636;

    // 0x140cd452a: add eax, eax
    *(bytes<0>*)<sym> = t637;

    // 0x140cd4531: lea edi, [r14 + rcx]
    *(bytes<0>*)<sym> = t638;

    // 0x140cd453a: and edi, esi
    *(bytes<0>*)<sym> = t639;

    // 0x140cd453c: neg eax
    *(bytes<0>*)<sym> = t640;

    // 0x140cd453e: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t641;

    // 0x140cd4542: add r8d, 0x47d3d29
    *(bytes<0>*)<sym> = t642;

    // 0x140cd4549: and r8d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x140cd455a: and r9d, 0x4ae066d
    *(bytes<0>*)<sym> = t644;

    // 0x140cd4563: cmp edi, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x140cd456a: cmp r8d, edi
    *(bytes<0>*)<sym> = t646;

    // 0x140cd4570: add r11d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140cd4579: lea edi, [r11 + r15]
    *(bytes<0>*)<sym> = t648;

    // 0x140cd457f: and edx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x140cd4581: sub edi, r9d
    *(bytes<0>*)<sym> = t650;

    // 0x140cd4584: sub edi, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x140cd4586: and esi, edi
    *(bytes<0>*)<sym> = t652;

    // 0x140cd459d: and r13d, 5
    *(bytes<0>*)<sym> = t653;

    // 0x140cd45a3: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t654;

    // 0x140cd45ad: and ecx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x140cd45b1: cmp edx, r15d
    *(bytes<0>*)<sym> = t656;

    // 0x140cd45b7: or eax, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x140cd45bb: cmp esi, edx
    *(bytes<0>*)<sym> = t658;

    // 0x140cd45c0: add r9d, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x140cd45c3: neg r9d
    *(bytes<0>*)<sym> = t660;

    // 0x140cd45c8: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t661;

    // 0x140cd45d2: and edx, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x140cd45d4: or edx, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x140cd45d6: add edx, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x140cd45d9: add eax, edi
    *(bytes<0>*)<sym> = t665;

    // 0x140cd45db: sub eax, edx
    *(bytes<0>*)<sym> = t666;

    // 0x140cd45ea: add eax, 2
    *(bytes<0>*)<sym> = t667;

    // 0x140cd4669: mov qword ptr [r11], rdi
    *(uint8_t*)0x7fff001fee47 = 0x36;
    *(uint8_t*)0x7fff001fee46 = 0xef;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0x28;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0xb6;
    *(uint8_t*)0x7fff001fee41 = 0x70;
    *(uint64_t*)0x7fff001fee40 = v11343;

    // 0x140cd466c: mov qword ptr [r11 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11333;

    // 0x140cd468f: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v11399;

    // 0x140cd4693: mov qword ptr [r11 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t675;
    *(uint8_t*)0x7fff001feece = t676;
    *(uint8_t*)0x7fff001feecd = t677;
    *(uint8_t*)0x7fff001feecc = t678;
    *(uint8_t*)0x7fff001feecb = t679;
    *(uint8_t*)0x7fff001feeca = t680;
    *(uint8_t*)0x7fff001feec9 = t681;
    *(uint64_t*)0x7fff001feec8 = v11287;

    // 0x140cd46d0: or ebx, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x140cd46d3: cmp r9, r10
    *(bytes<0>*)<sym> = v11465;

    // 0x140cd46d6: adc r14d, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x140cd46dc: cmp r9, r8
    *(bytes<0>*)<sym> = v11465;

    // 0x140cd46df: sbb r14d, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x140cd46fa: mov qword ptr [r11 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t685;
    *(uint8_t*)0x7fff001fef2e = t686;
    *(uint8_t*)0x7fff001fef2d = t687;
    *(uint8_t*)0x7fff001fef2c = t688;
    *(uint8_t*)0x7fff001fef2b = t689;
    *(uint8_t*)0x7fff001fef2a = t690;
    *(uint8_t*)0x7fff001fef29 = t691;
    *(uint64_t*)0x7fff001fef28 = v11565;

    // 0x140cd4710: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x4b;
    *(uint8_t*)0x7fff001fef36 = 0xfd;
    *(uint8_t*)0x7fff001fef35 = 0x87;
    *(uint8_t*)0x7fff001fef34 = 0xfa;
    *(uint8_t*)0x7fff001fef33 = 0xe5;
    *(uint8_t*)0x7fff001fef32 = 0xab;
    *(uint8_t*)0x7fff001fef31 = 0x3d;
    *(uint64_t*)0x7fff001fef30 = v11588;

    // 0x140cd472f: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t692;
    *(uint8_t*)0x7fff001fef46 = t693;
    *(uint8_t*)0x7fff001fef45 = t694;
    *(uint8_t*)0x7fff001fef44 = t695;
    *(uint8_t*)0x7fff001fef43 = t696;
    *(uint8_t*)0x7fff001fef42 = t697;
    *(uint8_t*)0x7fff001fef41 = t698;
    *(uint64_t*)0x7fff001fef40 = v11623;

    // 0x140cd474b: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11658;

    // 0x140cd47a4: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t699;
    *(uint8_t*)0x7fff001fefde = t700;
    *(uint8_t*)0x7fff001fefdd = t701;
    *(uint8_t*)0x7fff001fefdc = t702;
    *(uint8_t*)0x7fff001fefdb = t703;
    *(uint8_t*)0x7fff001fefda = t704;
    *(uint8_t*)0x7fff001fefd9 = t705;
    *(uint64_t*)0x7fff001fefd8 = v11761;

    // 0x1403a69a8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x1403a69ad;

    // 0x1403a69b5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1403a69b9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t706;
    *(uint8_t*)0x7fff001feff6 = t707;
    *(uint8_t*)0x7fff001feff5 = t708;
    *(uint8_t*)0x7fff001feff4 = t709;
    *(uint8_t*)0x7fff001feff3 = t710;
    *(uint8_t*)0x7fff001feff2 = t711;
    *(uint8_t*)0x7fff001feff1 = t712;
    *(uint64_t*)0x7fff001feff0 = v11970;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t713;
    *(uint8_t*)0x7fff001fefee = t714;
    *(uint8_t*)0x7fff001fefed = t715;
    *(uint8_t*)0x7fff001fefec = t716;
    *(uint8_t*)0x7fff001fefeb = t717;
    *(uint8_t*)0x7fff001fefea = t718;
    *(uint8_t*)0x7fff001fefe9 = t719;
    *(uint64_t*)0x7fff001fefe8 = v11978;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t720;
    *(uint8_t*)0x7fff001fefe6 = t721;
    *(uint8_t*)0x7fff001fefe5 = t722;
    *(uint8_t*)0x7fff001fefe4 = t723;
    *(uint8_t*)0x7fff001fefe3 = t724;
    *(uint8_t*)0x7fff001fefe2 = t725;
    *(uint8_t*)0x7fff001fefe1 = t726;
    *(uint64_t*)0x7fff001fefe0 = v12010;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t727;
    *(uint8_t*)0x7fff001fefde = t728;
    *(uint8_t*)0x7fff001fefdd = t729;
    *(uint8_t*)0x7fff001fefdc = t730;
    *(uint8_t*)0x7fff001fefdb = t731;
    *(uint8_t*)0x7fff001fefda = t732;
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint64_t*)0x7fff001fefd8 = v12008;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;
```
