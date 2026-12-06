# Devirtualized pseudocode — chain driver_1403b941d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b941d` |
| seed | `0xf35edd17f82b3abe` |
| insns_emulated | `3809` |
| expected_insns | `1692` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1599 |
| raw mem_writes | 5723 |
| stmts after lifting | 3366 |
| constant-only writes before fold | 1762 |
| constant-only writes after fold  | 1762 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1183 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255d8
```

## CSE common sub-expressions

```
    t1 = (v4415 ^ v4411)
    t2 = (v4417 * v4411)
    t3 = (v4428 >> 0x3c)
    t4 = (v4437 >> 0x20)
    t5 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
    t6 = (v4446 ^ v4424)
    t7 = (v4465 * v4411)
    t8 = (v4478 ^ v4476)
    t9 = (v4482 * v4476)
   t10 = (v4493 >> 0x3c)
   t11 = (v4502 >> 0x20)
   t12 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
   t13 = (v4511 ^ v4489)
   t14 = (v4518 * v4476)
   t15 = (v4525 ^ v4472)
   t16 = concat(0x0, ((v4611 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4615)
   t18 = (v4627 ^ v4625)
   t19 = (v4631 * v4625)
   t20 = (v4642 >> 0x3c)
   t21 = (v4651 >> 0x20)
   t22 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t23 = (v4660 ^ v4638)
   t24 = (v4667 * v4625)
   t25 = (v4674 ^ v4472)
   t26 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4704)
   t28 = (v4716 ^ v4714)
   t29 = (v4718 * v4714)
   t30 = (v4729 >> 0x3c)
   t31 = (v4738 >> 0x20)
   t32 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t33 = (v4747 ^ v4725)
   t34 = (v4767 * v4714)
   t35 = (v4774 ^ v4472)
   t36 = concat(0x0, ((v4793 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v4806), (((v4700 == 1) ? 0x1 : 0x0) & ((v4611 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4815)
   t39 = zext<?>(v4824)
   t40 = zext<?>(v4827)
   t41 = (v4850 ^ v4848)
   t42 = (v4852 * v4848)
   t43 = (v4863 >> 0x3c)
   t44 = (v4872 >> 0x20)
   t45 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t46 = (v4881 ^ v4859)
   t47 = (v4888 * v4848)
   t48 = (v4895 ^ v4472)
   t49 = (v4917 - v4457)
   t50 = (v4919 - v4576)
   t51 = (v4935 + v4927)
   t52 = (v4937 * v4835)
   t53 = (v5613 + v4951)
   t54 = (v5623 - v5615)
   t55 = (v5673 + v5625)
   t56 = (v6080 - v6072)
   t57 = (v6360 - v4951)
   t58 = (v6376 - v6103)
   t59 = (v6392 + v6384)
   t60 = (v6072 + v3266)
   t61 = (v6402 + v6103)
   t62 = (v6418 + v6410)
   t63 = (v6502 * v6509)
   t64 = -(v6527)
   t65 = (v6515 - v6545)
   t66 = (v6511 - v6545)
   t67 = (v6585 | v4533)
   t68 = (v6594 * v6587)
   t69 = (v6569 - v6596)
   t70 = (v6553 - v6596)
   t71 = (v6577 + v6596)
   t72 = (v6649 + v6664)
   t73 = (v6709 | v6668)
   t74 = (v6722 | v6702)
   t75 = (v6749 - v6751)
   t76 = (v6753 * v6761)
   t77 = (v6779 + v6751)
   t78 = zext<?>(v6813)
   t79 = zext<?>(v6821)
   t80 = concat(extract<63:8>(v6814), 0x1)
   t81 = zext<?>(v6854)
   t82 = (v6855 | v6729)
   t83 = (v6869 * v6862)
   t84 = (v6875 + v6871)
   t85 = (v6877 * v3305)
   t86 = (v6889 * v6862)
   t87 = (v6895 + v6891)
   t88 = (v6897 * v3318)
   t89 = zext<?>(v6915)
   t90 = zext<?>(v6923)
   t91 = zext<?>(v6928)
   t92 = zext<?>(v6948)
   t93 = zext<?>(v6956)
   t94 = (v6980 >> 0x17)
   t95 = zext<?>(v6989)
   t96 = zext<?>(v6992)
   t97 = concat(0x0, (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7034)
  t100 = zext<?>(v7045)
  t101 = zext<?>(v7053)
  t102 = zext<?>(v7062)
  t103 = zext<?>(v7071)
  t104 = (v7063 << 0x17)
  t105 = (v6957 | v7079)
  t106 = (v6913 >> 0x2e)
  t107 = zext<?>(v7120)
  t108 = concat(0x0, (((~(v7137) & ~(v7141)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7145)
  t110 = concat(0x0, ((v7166 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7170)
  t112 = zext<?>(v7178)
  t113 = concat(0x0, (((~(v7195) & ~(v7199)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7266)
  t115 = zext<?>(v7275)
  t116 = concat(0x0, ((v7296 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7300)
  t118 = zext<?>(v7308)
  t119 = zext<?>(v7316)
  t120 = zext<?>(v7327)
  t121 = zext<?>(v7336)
  t122 = zext<?>(v7345)
  t123 = (v7354 & v7086)
  t124 = (v7346 << 0x2e)
  t125 = (v7356 | v7363)
  t126 = (v7379 * v7377)
  t127 = (v7385 * v7392)
  t128 = (v7392 - v7370)
  t129 = (v7381 - v7410)
  t130 = (v7398 - v7428)
  t131 = (v7394 - v7428)
  t132 = (v7428 + v7370)
  t133 = (v7444 - v7370)
  t134 = (v7468 * v7470)
  t135 = (v7452 + v7472)
  t136 = (v7460 - v7472)
  t137 = (v7436 - v7472)
  t138 = (v7522 + v7506)
  t139 = (v7654 - v7656)
  t140 = (v7658 * v6761)
  t141 = (v7666 + v7656)
  t142 = (v7942 * v7944)
  t143 = (v7946 + v7956)
  t144 = (v7935 + v7972)
  t145 = (v7982 - v7986)
  t146 = (v8002 + v7994)
  t147 = (v8016 * v7944)
  t148 = (v8023 - v7952)
  t149 = (v8029 - v7972)
  t150 = (v8045 + v8053)
  t151 = (v8025 + v7956)
  t152 = (v8071 * v8055)
  t153 = (v8063 - v7972)
  t154 = (v8085 - v8073)
  t155 = (v8114 - v7972)
  t156 = (v8130 - v8073)
  t157 = (v8154 + v8146)
  t158 = (v7972 + v7952)
  t159 = (v8055 - v8073)
  t160 = (v8172 + v8073)
  t161 = (v8196 - v8212)
  t162 = (v8204 + v8212)
  t163 = (v8232 + v8224)
  t164 = zext<?>(v8361)
  t165 = zext<?>(v8364)
  t166 = zext<?>(v8374)
  t167 = zext<?>(v8377)
  t168 = zext<?>(v8385)
  t169 = (v8402 + v4899)
  t170 = zext<?>(v8496)
  t171 = zext<?>(v8499)
  t172 = zext<?>(v8508)
  t173 = zext<?>(v8523)
  t174 = zext<?>(v8534)
  t175 = zext<?>(v8631)
  t176 = zext<?>(v8650)
  t177 = zext<?>(v8659)
  t178 = zext<?>(v8700)
  t179 = zext<?>(v8709)
  t180 = (v8410 >> 0x20)
  t181 = zext<?>(v8810)
  t182 = zext<?>(v8819)
  t183 = zext<?>(v8834)
  t184 = zext<?>(v8845)
  t185 = zext<?>(v8873)
  t186 = zext<?>(v8909)
  t187 = zext<?>(v8926)
  t188 = zext<?>(v8939)
  t189 = zext<?>(v8956)
  t190 = (v9102 * v4828)
  t191 = (v9092 - v9110)
  t192 = (v9060 + v9114)
  t193 = (v9142 + v9134)
  t194 = (v9134 - v9152)
  t195 = (v9168 + v9166)
  t196 = (v9190 + v9110)
  t197 = (v9206 + v9164)
  t198 = (v9222 + v6475)
  t199 = (v9238 + v9230)
  t200 = concat(v8974, v8975, v8976, v8977, v8735, v8736, v8737, v8738)
  t201 = concat(0x0, (((~(v9325) & ~(v9329)) == 1) ? 0x1 : 0x0))
  t202 = (v9333 ^ v9298)
  t203 = (v9335 + v9361)
  t204 = (v9377 + v9369)
  t205 = (v9387 ^ v9342)
  t206 = (v9396 + v9389)
  t207 = (v9406 ^ v9342)
  t208 = (v9408 + v9361)
  t209 = (v9423 + v9415)
  t210 = (v9433 ^ v9342)
  t211 = (v9442 ^ v9342)
  t212 = (v9444 - v9435)
  t213 = (v9459 + v9451)
  t214 = (v9461 * v9331)
  t215 = (v9435 + v9283)
  t216 = (v9473 + v9469)
  t217 = (v9500 ^ v9342)
  t218 = (v9509 ^ v9342)
  t219 = (v9511 - v9502)
  t220 = (v9539 + v9531)
  t221 = (v9502 + v9348)
  t222 = (v9557 + v9549)
  t223 = (v9541 * v9331)
  t224 = (v9559 + v9567)
  t225 = (v9398 ^ v2403)
  t226 = (v9379 * v9331)
  t227 = (v9425 * v9331)
  t228 = zext<?>(v10262)
  t229 = concat(extract<63:8>(v10263), ((((~(v9325) & ~(v9329)) == 1) ? 0x1 : 0x0) & v8738))
  t230 = zext<?>(v10283)
  t231 = (v10274 * v10284)
  t232 = (v10610 - v10297)
  t233 = (v10626 + v10618)
  t234 = (v10636 + v10297)
  t235 = (v10652 + v10644)
  t236 = (v10018 - v10685)
  t237 = concat(extract<63:8>(v10695), (v8738 ^ 0x7c))
  t238 = concat(extract<63:8>(v10695), ((v8738 ^ 0x7c) + 0x2d))
  t239 = -(v10725)
  t240 = (v10739 * v10747)
  t241 = (v10725 + v10749)
  t242 = (v10753 - v10749)
  t243 = (v10813 - v10815)
  t244 = (v10817 * v10827)
  t245 = (v10834 + v10815)
  t246 = (v10871 & v10869)
  t247 = (v10859 & v10869)
  t248 = (v10887 >> 0x24)
  t249 = zext<?>(v10905)
  t250 = zext<?>(v10921)
  t251 = zext<?>(v10945)
  t252 = (v10946 << 0x24)
  t253 = concat(extract<63:8>(v10979), ~(v8738))
  t254 = concat(extract<63:8>(v10979), (~(v8738) | ((v9304 == 1) ? 0x1 : 0x0)))
  t255 = (v10848 - v10972)
  t256 = zext<?>(v10999)
  t257 = zext<?>(v11002)
  t258 = (v11010 * v10990)
  t259 = (v11017 + v10972)
  t260 = (v11071 * v10972)
  t261 = (v10972 - v11077)
  t262 = (v11079 * v10747)
  t263 = (v11073 - v11077)
  t264 = (v11077 + v11087)
  t265 = (v11091 - v11087)
  t266 = (v11179 * v10747)
  t267 = (v11191 * v11193)
  t268 = (v11199 * v11195)
  t269 = (v11201 + v11193)
  t270 = (v11213 * v11193)
  t271 = (v11219 * v11195)
  t272 = (v11221 + v11215)
  t273 = (v11260 * v10827)
  t274 = (v11293 - v11291)
  t275 = -(v11291)
  t276 = (v11325 * v10827)
  t277 = (v11333 + v11317)
  t278 = (v11356 + v11358)
  t279 = (v11360 + v9882)
  t280 = zext<?>(v11403)
  t281 = zext<?>(v11416)
  t282 = (v11368 >> 0x20)
  t283 = zext<?>(v11441)
  t284 = zext<?>(v11454)
  t285 = (v11483 + v11358)
  t286 = (v11485 + v10601)
  t287 = -(v11187)
  t288 = (v11526 + v11518)
  t289 = (v11540 + v11187)
  t290 = (v11556 + v10666)
  t291 = (v11572 + v11564)
  t292 = (v11748 * v11746)
  t293 = (v11754 >> 0x20)
  t294 = (v11763 >> 0x3c)
  t295 = (v11756 >> (zext<64>(extract<7:0>(v11765)) & 0x3f))
  t296 = (v11772 ^ v11750)
  t297 = (v11781 * v11746)
  t298 = (v11788 ^ v11742)
  t299 = (v11744 << 0x30)
  t300 = (v11799 | v11638)
  t301 = (v11813 * v11792)
  t302 = -(v11815)
  t303 = (v11831 * v11792)
  t304 = (v11837 ^ v11742)
  t305 = (v11839 ^ v11833)
  t306 = (v11853 * v11792)
  t307 = (v11859 - v11855)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v3279)
  t393 = extract<55:48>(v3279)
  t394 = extract<47:40>(v3279)
  t395 = extract<39:32>(v3279)
  t396 = extract<31:24>(v3279)
  t397 = extract<23:16>(v3279)
  t398 = extract<15:8>(v3279)
  t399 = extract<63:56>(v3292)
  t400 = extract<55:48>(v3292)
  t401 = extract<47:40>(v3292)
  t402 = extract<39:32>(v3292)
  t403 = extract<31:24>(v3292)
  t404 = extract<23:16>(v3292)
  t405 = extract<15:8>(v3292)
  t406 = extract<63:56>(v3318)
  t407 = extract<55:48>(v3318)
  t408 = extract<47:40>(v3318)
  t409 = extract<39:32>(v3318)
  t410 = extract<31:24>(v3318)
  t411 = extract<23:16>(v3318)
  t412 = extract<15:8>(v3318)
  t413 = extract<63:56>(v3331)
  t414 = extract<55:48>(v3331)
  t415 = extract<47:40>(v3331)
  t416 = extract<39:32>(v3331)
  t417 = extract<31:24>(v3331)
  t418 = extract<23:16>(v3331)
  t419 = extract<15:8>(v3331)
  t420 = extract<63:56>(v3346)
  t421 = extract<55:48>(v3346)
  t422 = extract<47:40>(v3346)
  t423 = extract<39:32>(v3346)
  t424 = extract<31:24>(v3346)
  t425 = extract<23:16>(v3346)
  t426 = extract<15:8>(v3346)
  t427 = extract<63:56>(v3359)
  t428 = extract<55:48>(v3359)
  t429 = extract<47:40>(v3359)
  t430 = extract<39:32>(v3359)
  t431 = extract<31:24>(v3359)
  t432 = extract<23:16>(v3359)
  t433 = extract<15:8>(v3359)
  t434 = extract<63:56>(v3372)
  t435 = extract<55:48>(v3372)
  t436 = extract<47:40>(v3372)
  t437 = extract<39:32>(v3372)
  t438 = extract<31:24>(v3372)
  t439 = extract<23:16>(v3372)
  t440 = extract<15:8>(v3372)
  t441 = extract<63:56>(v3385)
  t442 = extract<55:48>(v3385)
  t443 = extract<47:40>(v3385)
  t444 = extract<39:32>(v3385)
  t445 = extract<31:24>(v3385)
  t446 = extract<23:16>(v3385)
  t447 = extract<15:8>(v3385)
  t448 = (v4589 - v4596)
  t449 = extract<31:0>(v4613)
  t450 = ((v4611 == 1) ? 0x1 : 0x0)
  t451 = (v4678 - v4685)
  t452 = extract<31:0>(v4702)
  t453 = ((v4700 == 1) ? 0x1 : 0x0)
  t454 = (v4778 - v4785)
  t455 = extract<31:0>(v4797)
  t456 = (extract<31:0>(v4797) & 0x1)
  t457 = (((v4700 == 1) ? 0x1 : 0x0) & ((v4611 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v4823)
  t459 = (v4815 & v4824)
  t460 = extract<63:56>(v4828)
  t461 = extract<55:48>(v4828)
  t462 = extract<47:40>(v4828)
  t463 = extract<39:32>(v4828)
  t464 = extract<31:24>(v4827)
  t465 = extract<23:16>(v4827)
  t466 = extract<15:8>(v4827)
  t467 = extract<63:56>(v4899)
  t468 = extract<55:48>(v4899)
  t469 = extract<47:40>(v4899)
  t470 = extract<39:32>(v4899)
  t471 = extract<31:24>(v4899)
  t472 = extract<23:16>(v4899)
  t473 = extract<15:8>(v4899)
  t474 = extract<63:56>(v4951)
  t475 = extract<55:48>(v4951)
  t476 = extract<47:40>(v4951)
  t477 = extract<39:32>(v4951)
  t478 = extract<31:24>(v4951)
  t479 = extract<23:16>(v4951)
  t480 = extract<15:8>(v4951)
  t481 = extract<63:56>(v6475)
  t482 = extract<55:48>(v6475)
  t483 = extract<47:40>(v6475)
  t484 = extract<39:32>(v6475)
  t485 = extract<31:24>(v6475)
  t486 = extract<23:16>(v6475)
  t487 = extract<15:8>(v6475)
  t488 = extract<63:56>(v6600)
  t489 = extract<55:48>(v6600)
  t490 = extract<47:40>(v6600)
  t491 = extract<39:32>(v6600)
  t492 = extract<31:24>(v6600)
  t493 = extract<23:16>(v6600)
  t494 = extract<15:8>(v6600)
  t495 = extract<63:56>(v6761)
  t496 = extract<55:48>(v6761)
  t497 = extract<47:40>(v6761)
  t498 = extract<39:32>(v6761)
  t499 = extract<31:24>(v6761)
  t500 = extract<23:16>(v6761)
  t501 = extract<15:8>(v6761)
  t502 = extract<63:56>(v6783)
  t503 = extract<55:48>(v6783)
  t504 = extract<47:40>(v6783)
  t505 = extract<39:32>(v6783)
  t506 = extract<31:24>(v6783)
  t507 = extract<23:16>(v6783)
  t508 = extract<15:8>(v6783)
  t509 = (0x1 | extract<31:0>(v6600))
  t510 = (0x1 | v6813)
  t511 = (0x1 & v6821)
  t512 = (0x64 | extract<31:0>(v6913))
  t513 = extract<31:0>((v6447 + v6913))
  t514 = (v6923 - v6915)
  t515 = (v6923 & 0x7fffff)
  t516 = (v6928 & 0x7fffff)
  t517 = extract<31:0>(v6982)
  t518 = (0x64 - v6948)
  t519 = (v6956 - v6948)
  t520 = (v6989 + extract<31:0>(v7015))
  t521 = (v7034 & 0x7fffff)
  t522 = (v7034 - v6992)
  t523 = (v7053 - extract<31:0>(v7032))
  t524 = (0x7fffff & v7062)
  t525 = extract<31:0>(v7093)
  t526 = -(v7045)
  t527 = (extract<31:0>(v6982) + extract<31:0>(v7015))
  t528 = (v7145 & 0x7fffff)
  t529 = (extract<31:0>(v7168) & extract<31:0>(v7015))
  t530 = (v7170 | extract<31:0>(v7143))
  t531 = (v7071 - v7045)
  t532 = extract<63:56>(v7203)
  t533 = extract<55:48>(v7203)
  t534 = extract<47:40>(v7203)
  t535 = extract<39:32>(v7203)
  t536 = extract<31:24>(v7203)
  t537 = extract<23:16>(v7203)
  t538 = extract<15:8>(v7203)
  t539 = extract<63:56>(v6670)
  t540 = extract<55:48>(v6670)
  t541 = extract<47:40>(v6670)
  t542 = extract<39:32>(v6670)
  t543 = extract<31:24>(v6670)
  t544 = extract<23:16>(v6670)
  t545 = extract<15:8>(v6670)
  t546 = extract<63:56>(v7227)
  t547 = extract<55:48>(v7227)
  t548 = extract<47:40>(v7227)
  t549 = extract<39:32>(v7227)
  t550 = extract<31:24>(v7227)
  t551 = extract<23:16>(v7227)
  t552 = extract<15:8>(v7227)
  t553 = extract<63:56>(v6885)
  t554 = extract<55:48>(v6885)
  t555 = extract<47:40>(v6885)
  t556 = extract<39:32>(v6885)
  t557 = extract<31:24>(v6885)
  t558 = extract<23:16>(v6885)
  t559 = extract<15:8>(v6885)
  t560 = extract<63:56>(v6905)
  t561 = extract<55:48>(v6905)
  t562 = extract<47:40>(v6905)
  t563 = extract<39:32>(v6905)
  t564 = extract<31:24>(v6905)
  t565 = extract<23:16>(v6905)
  t566 = extract<15:8>(v6905)
  t567 = (v6992 + extract<31:0>(v7032))
  t568 = -(v7266)
  t569 = (v7275 & 0x7fffff)
  t570 = (extract<31:0>(v7298) & extract<31:0>(v7032))
  t571 = (v7300 | extract<31:0>(v7264))
  t572 = (v7308 + v7120)
  t573 = (v7327 + v7178)
  t574 = (v7336 - v7316)
  t575 = extract<63:56>(v7526)
  t576 = extract<55:48>(v7526)
  t577 = extract<47:40>(v7526)
  t578 = extract<39:32>(v7526)
  t579 = extract<31:24>(v7526)
  t580 = extract<23:16>(v7526)
  t581 = extract<15:8>(v7526)
  t582 = extract<63:56>(v7743)
  t583 = extract<55:48>(v7743)
  t584 = extract<47:40>(v7743)
  t585 = extract<39:32>(v7743)
  t586 = extract<31:24>(v7743)
  t587 = extract<23:16>(v7743)
  t588 = extract<15:8>(v7743)
  t589 = extract<63:56>(v8246)
  t590 = extract<55:48>(v8246)
  t591 = extract<47:40>(v8246)
  t592 = extract<39:32>(v8246)
  t593 = extract<31:24>(v8246)
  t594 = extract<23:16>(v8246)
  t595 = extract<15:8>(v8246)
  t596 = extract<63:56>(v8267)
  t597 = extract<55:48>(v8267)
  t598 = extract<47:40>(v8267)
  t599 = extract<39:32>(v8267)
  t600 = extract<31:24>(v8267)
  t601 = extract<23:16>(v8267)
  t602 = extract<15:8>(v8267)
  t603 = (v8361 & extract<31:0>(v4797))
  t604 = (v8374 & 0x1)
  t605 = (v8377 & v8364)
  t606 = extract<31:24>(v8385)
  t607 = extract<23:16>(v8385)
  t608 = extract<15:8>(v8385)
  t609 = extract<7:0>(v8385)
  t610 = extract<31:0>(v8410)
  t611 = (v8496 - 0x4043bac1)
  t612 = (v8499 * v8385)
  t613 = (0xbfbc453f - v8508)
  t614 = (v8523 + 0x27974bf3)
  t615 = (0x38ce89be - v8508)
  t616 = (0xa8ce9634 - v8508)
  t617 = (v8508 + 0x4043bac1)
  t618 = (v8650 - v8631)
  t619 = (v8659 + v8631)
  t620 = extract<31:24>(v8709)
  t621 = extract<23:16>(v8709)
  t622 = extract<15:8>(v8709)
  t623 = (extract<31:0>(v8803) - 0x1)
  t624 = (v8810 * v8385)
  t625 = (0xffffffff - v8819)
  t626 = (v8834 + 0x9bceef0b)
  t627 = (0xc689a36b - v8819)
  t628 = (0x920b2fb0 - v8819)
  t629 = (v8909 - v8873)
  t630 = (v8819 + 0x1)
  t631 = (v8939 + v8873)
  t632 = extract<31:24>(v8956)
  t633 = extract<23:16>(v8956)
  t634 = extract<15:8>(v8956)
  t635 = extract<7:0>(v8956)
  t636 = extract<63:56>(v9256)
  t637 = extract<55:48>(v9256)
  t638 = extract<47:40>(v9256)
  t639 = extract<39:32>(v9256)
  t640 = extract<31:24>(v9256)
  t641 = extract<23:16>(v9256)
  t642 = extract<15:8>(v9256)
  t643 = (v9298 - v9300)
  t644 = ((v9304 == 1) ? 0x1 : 0x0)
  t645 = (v9298 - v9314)
  t646 = extract<63:56>(v9481)
  t647 = extract<55:48>(v9481)
  t648 = extract<47:40>(v9481)
  t649 = extract<39:32>(v9481)
  t650 = extract<31:24>(v9481)
  t651 = extract<23:16>(v9481)
  t652 = extract<15:8>(v9481)
  t653 = extract<63:56>(v9571)
  t654 = extract<55:48>(v9571)
  t655 = extract<47:40>(v9571)
  t656 = extract<39:32>(v9571)
  t657 = extract<31:24>(v9571)
  t658 = extract<23:16>(v9571)
  t659 = extract<15:8>(v9571)
  t660 = extract<63:56>(v9845)
  t661 = extract<55:48>(v9845)
  t662 = extract<47:40>(v9845)
  t663 = extract<39:32>(v9845)
  t664 = extract<31:24>(v9845)
  t665 = extract<23:16>(v9845)
  t666 = extract<15:8>(v9845)
  t667 = extract<63:56>(v10005)
  t668 = extract<55:48>(v10005)
  t669 = extract<47:40>(v10005)
  t670 = extract<39:32>(v10005)
  t671 = extract<31:24>(v10005)
  t672 = extract<23:16>(v10005)
  t673 = extract<15:8>(v10005)
  t674 = extract<63:56>(v10020)
  t675 = extract<55:48>(v10020)
  t676 = extract<47:40>(v10020)
  t677 = extract<39:32>(v10020)
  t678 = extract<31:24>(v10020)
  t679 = extract<23:16>(v10020)
  t680 = extract<15:8>(v10020)
  t681 = extract<63:56>(v10033)
  t682 = extract<55:48>(v10033)
  t683 = extract<47:40>(v10033)
  t684 = extract<39:32>(v10033)
  t685 = extract<31:24>(v10033)
  t686 = extract<23:16>(v10033)
  t687 = extract<15:8>(v10033)
  t688 = extract<63:56>(v10046)
  t689 = extract<55:48>(v10046)
  t690 = extract<47:40>(v10046)
  t691 = extract<39:32>(v10046)
  t692 = extract<31:24>(v10046)
  t693 = extract<23:16>(v10046)
  t694 = extract<15:8>(v10046)
  t695 = extract<63:56>(v10059)
  t696 = extract<55:48>(v10059)
  t697 = extract<47:40>(v10059)
  t698 = extract<39:32>(v10059)
  t699 = extract<31:24>(v10059)
  t700 = extract<23:16>(v10059)
  t701 = extract<15:8>(v10059)
  t702 = extract<63:56>(v10072)
  t703 = extract<55:48>(v10072)
  t704 = extract<47:40>(v10072)
  t705 = extract<39:32>(v10072)
  t706 = extract<31:24>(v10072)
  t707 = extract<23:16>(v10072)
  t708 = extract<15:8>(v10072)
  t709 = extract<63:56>(v10085)
  t710 = extract<55:48>(v10085)
  t711 = extract<47:40>(v10085)
  t712 = extract<39:32>(v10085)
  t713 = extract<31:24>(v10085)
  t714 = extract<23:16>(v10085)
  t715 = extract<15:8>(v10085)
  t716 = extract<63:56>(v10098)
  t717 = extract<55:48>(v10098)
  t718 = extract<47:40>(v10098)
  t719 = extract<39:32>(v10098)
  t720 = extract<31:24>(v10098)
  t721 = extract<23:16>(v10098)
  t722 = extract<15:8>(v10098)
  t723 = extract<63:56>(v10111)
  t724 = extract<55:48>(v10111)
  t725 = extract<47:40>(v10111)
  t726 = extract<39:32>(v10111)
  t727 = extract<31:24>(v10111)
  t728 = extract<23:16>(v10111)
  t729 = extract<15:8>(v10111)
  t730 = extract<31:0>(v10260)
  t731 = ((((~(v9325) & ~(v9329)) == 1) ? 0x1 : 0x0) & v8738)
  t732 = zext<?>(v10282)
  t733 = extract<63:56>(v10284)
  t734 = extract<55:48>(v10284)
  t735 = extract<47:40>(v10284)
  t736 = extract<39:32>(v10284)
  t737 = extract<31:24>(v10283)
  t738 = extract<23:16>(v10283)
  t739 = extract<15:8>(v10283)
  t740 = extract<63:56>(v10380)
  t741 = extract<55:48>(v10380)
  t742 = extract<47:40>(v10380)
  t743 = extract<39:32>(v10380)
  t744 = extract<31:24>(v10380)
  t745 = extract<23:16>(v10380)
  t746 = extract<15:8>(v10380)
  t747 = extract<63:56>(v10666)
  t748 = extract<55:48>(v10666)
  t749 = extract<47:40>(v10666)
  t750 = extract<39:32>(v10666)
  t751 = extract<31:24>(v10666)
  t752 = extract<23:16>(v10666)
  t753 = extract<15:8>(v10666)
  t754 = extract<63:56>(v10781)
  t755 = extract<55:48>(v10781)
  t756 = extract<47:40>(v10781)
  t757 = extract<39:32>(v10781)
  t758 = extract<31:24>(v10781)
  t759 = extract<23:16>(v10781)
  t760 = extract<15:8>(v10781)
  t761 = extract<31:0>(v10889)
  t762 = (v10880 - v10873)
  t763 = (extract<31:0>(v10889) + zext<?>(v10915))
  t764 = (v10921 - (v10905 + zext<?>(v10939)))
  t765 = extract<63:56>(v10838)
  t766 = extract<55:48>(v10838)
  t767 = extract<47:40>(v10838)
  t768 = extract<39:32>(v10838)
  t769 = extract<31:24>(v10838)
  t770 = extract<23:16>(v10838)
  t771 = extract<15:8>(v10838)
  t772 = (~(v8738) | ((v9304 == 1) ? 0x1 : 0x0))
  t773 = zext<?>(v10998)
  t774 = (v10999 & 0x1)
  t775 = extract<63:56>(v11021)
  t776 = extract<55:48>(v11021)
  t777 = extract<47:40>(v11021)
  t778 = extract<39:32>(v11021)
  t779 = extract<31:24>(v11021)
  t780 = extract<23:16>(v11021)
  t781 = extract<15:8>(v11021)
  t782 = extract<63:56>(v11119)
  t783 = extract<55:48>(v11119)
  t784 = extract<47:40>(v11119)
  t785 = extract<39:32>(v11119)
  t786 = extract<31:24>(v11119)
  t787 = extract<23:16>(v11119)
  t788 = extract<15:8>(v11119)
  t789 = extract<63:56>(v11237)
  t790 = extract<55:48>(v11237)
  t791 = extract<47:40>(v11237)
  t792 = extract<39:32>(v11237)
  t793 = extract<31:24>(v11237)
  t794 = extract<23:16>(v11237)
  t795 = extract<15:8>(v11237)
  t796 = extract<63:56>(v11272)
  t797 = extract<55:48>(v11272)
  t798 = extract<47:40>(v11272)
  t799 = extract<39:32>(v11272)
  t800 = extract<31:24>(v11272)
  t801 = extract<23:16>(v11272)
  t802 = extract<15:8>(v11272)
  t803 = extract<63:56>(v11337)
  t804 = extract<55:48>(v11337)
  t805 = extract<47:40>(v11337)
  t806 = extract<39:32>(v11337)
  t807 = extract<31:24>(v11337)
  t808 = extract<23:16>(v11337)
  t809 = extract<15:8>(v11337)
  t810 = (0x77239018 - extract<31:0>(v11368))
  t811 = extract<31:0>(v11368)
  t812 = extract<31:24>(v11368)
  t813 = extract<23:16>(v11368)
  t814 = extract<15:8>(v11368)
  t815 = (0xa30d88cf - extract<31:0>(v11432))
  t816 = extract<31:0>(v11432)
  t817 = extract<31:24>(v11432)
  t818 = extract<23:16>(v11432)
  t819 = extract<15:8>(v11432)
  t820 = extract<7:0>(v11432)
  t821 = extract<63:56>(v11493)
  t822 = extract<55:48>(v11493)
  t823 = extract<47:40>(v11493)
  t824 = extract<39:32>(v11493)
  t825 = extract<31:24>(v11493)
  t826 = extract<23:16>(v11493)
  t827 = extract<15:8>(v11493)
  t828 = extract<63:56>(v11620)
  t829 = extract<55:48>(v11620)
  t830 = extract<47:40>(v11620)
  t831 = extract<39:32>(v11620)
  t832 = extract<31:24>(v11620)
  t833 = extract<23:16>(v11620)
  t834 = extract<15:8>(v11620)
  t835 = extract<63:56>(v11628)
  t836 = extract<55:48>(v11628)
  t837 = extract<47:40>(v11628)
  t838 = extract<39:32>(v11628)
  t839 = extract<31:24>(v11628)
  t840 = extract<23:16>(v11628)
  t841 = extract<15:8>(v11628)
  t842 = extract<63:56>(v11660)
  t843 = extract<55:48>(v11660)
  t844 = extract<47:40>(v11660)
  t845 = extract<39:32>(v11660)
  t846 = extract<31:24>(v11660)
  t847 = extract<23:16>(v11660)
  t848 = extract<15:8>(v11660)
  t849 = extract<63:56>(v11658)
  t850 = extract<55:48>(v11658)
  t851 = extract<47:40>(v11658)
  t852 = extract<39:32>(v11658)
  t853 = extract<31:24>(v11658)
  t854 = extract<23:16>(v11658)
  t855 = extract<15:8>(v11658)
  t856 = extract<7:0>(v11806)
  t857 = (0x2 * extract<7:0>(v11806))
  t858 = (0x3 * extract<7:0>(v11806))
  t859 = (0x4 * extract<7:0>(v11806))
  t860 = (0x5 * extract<7:0>(v11806))
  t861 = (0x6 * extract<7:0>(v11806))
  t862 = (0x7 * extract<7:0>(v11806))
  t863 = (0x8 * extract<7:0>(v11806))
  t864 = (0x9 * extract<7:0>(v11806))
  t865 = (0xa * extract<7:0>(v11806))
  t866 = (0xb * extract<7:0>(v11806))
  t867 = (0xc * extract<7:0>(v11806))
  t868 = (0xd * extract<7:0>(v11806))
  t869 = (0xe * extract<7:0>(v11806))
  t870 = (0xf * extract<7:0>(v11806))
  t871 = (0x10 * extract<7:0>(v11806))
  t872 = (0x11 * extract<7:0>(v11806))
  t873 = (0x12 * extract<7:0>(v11806))
  t874 = (0x13 * extract<7:0>(v11806))
  t875 = (0x14 * extract<7:0>(v11806))
  t876 = (0x15 * extract<7:0>(v11806))
  t877 = (0x16 * extract<7:0>(v11806))
  t878 = (0x17 * extract<7:0>(v11806))
  t879 = (0x18 * extract<7:0>(v11806))
  t880 = (0x19 * extract<7:0>(v11806))
  t881 = (0x1a * extract<7:0>(v11806))
  t882 = (0x1b * extract<7:0>(v11806))
  t883 = (0x1c * extract<7:0>(v11806))
  t884 = (0x1d * extract<7:0>(v11806))
  t885 = (0x1e * extract<7:0>(v11806))
  t886 = (0x1f * extract<7:0>(v11806))
  t887 = (0x20 * extract<7:0>(v11806))
  t888 = (0x21 * extract<7:0>(v11806))
  t889 = (0x22 * extract<7:0>(v11806))
  t890 = (0x23 * extract<7:0>(v11806))
  t891 = (0x24 * extract<7:0>(v11806))
  t892 = (0x25 * extract<7:0>(v11806))
  t893 = (0x26 * extract<7:0>(v11806))
  t894 = (0x27 * extract<7:0>(v11806))
  t895 = (0x28 * extract<7:0>(v11806))
  t896 = (0x29 * extract<7:0>(v11806))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14113025c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fe908a: mov rbp, rsp
    rbp = v2770;

    // 0x140fe9098: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140fe90a0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fe90a8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fe90c4: mov rdx, rax
    rdx = v2818;

    // 0x140fe90de: mov r10, rcx
    r10 = v2805;

    // 0x140fe90e1: mov r11, rcx
    r11 = v2805;

    // 0x140fe90e4: xor r10, r9
    r10 = v2832;

    // 0x140fe90eb: mov rcx, r10
    rcx = v2845;

    // 0x140fe90f2: mov rdi, r10
    rdi = v2845;

    // 0x140fe9110: mov r10, r11
    r10 = v2836;

    // 0x140fe9113: mov r15, r11
    r15 = v2836;

    // 0x140fe9116: xor r10, r9
    r10 = v2893;

    // 0x140fe911d: mov rcx, r10
    rcx = v2906;

    // 0x140fe9124: mov r11, r10
    r11 = v2906;

    // 0x140fe9138: mov r13, r11
    r13 = v2942;

    // 0x140fe9152: mov r10, r15
    r10 = v2897;

    // 0x140fe9159: xor r10, rdi
    r10 = v2964;

    // 0x140fe9160: mov rcx, r10
    rcx = v2986;

    // 0x140fe9167: mov r11, r10
    r11 = v2986;

    // 0x140fe9191: or rcx, r9
    rcx = v2957;

    // 0x140fe91a2: mov r10, r15
    r10 = v2897;

    // 0x140fe91a5: xor r10, r9
    r10 = v3069;

    // 0x140fe91ac: mov rcx, r10
    rcx = v3080;

    // 0x140fe91b3: mov r11, r10
    r11 = v3080;

    // 0x140fe91e5: imul rcx, r9
    rcx = v3137;

    // 0x140fe91e9: mov r15, r9
    r15 = v3143;

    // 0x140fe920d: mov r10, rbx
    r10 = v2807;

    // 0x140fe9214: mov rdi, r9
    rdi = v3189;

    // 0x140fe921e: mov r9, r13
    r9 = v3193;

    // 0x140fe9230: imul r8, rdi
    r8 = v3213;

    // 0x140fe923d: mov r11, r12
    r11 = v2673;

    // 0x140fe9240: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fe924b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fe9254: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fe9269: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fe9275: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140fe9284: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x140fe928c: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x140fe929a: mov r8, qword ptr [r11 + 0x100]
    r8 = v2055;

    // 0x140fe92a8: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x140fe92b6: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x140fe92d9: mov r11, r10
    r11 = v3187;

    // 0x140fe92f0: imul r10, r15
    r10 = v3425;

    // 0x140fe9300: imul r8, rdi
    r8 = v3439;

    // 0x140fe9326: mov rbx, r11
    rbx = v3406;

    // 0x140fe9339: imul rdx, r15
    rdx = v3511;

    // 0x140fe933d: mov rcx, r15
    rcx = v3154;

    // 0x140fe9340: mov r11, r12
    r11 = v3344;

    // 0x140fe9353: mov r15, rbx
    r15 = v3499;

    // 0x140fe9373: imul rbx, rdi
    rbx = v3572;

    // 0x140fe93a4: imul r8, r11
    r8 = v3630;

    // 0x140fe93ed: imul rax, rcx
    rax = v3738;

    // 0x140fe93f1: mov r12, rcx
    r12 = v3523;

    // 0x140fe93fe: imul rsi, rdi
    rsi = v3787;

    // 0x140fe9436: mov r9, qword ptr [rbp - 0x70]
    r9 = v2897;

    // 0x140fe943a: xor r9, r8
    r9 = v3859;

    // 0x140fe9441: mov rcx, r9
    rcx = v3870;

    // 0x140fe9448: mov rdi, r9
    rdi = v3870;

    // 0x140fe9455: imul rcx, r13
    rcx = v3842;

    // 0x140fe9464: mov r14, rdi
    r14 = v3923;

    // 0x140fe9475: mov rbx, r10
    rbx = v3698;

    // 0x140fe9478: mov r8, r10
    r8 = v3698;

    // 0x140fe9482: mov rcx, r8
    rcx = v3953;

    // 0x140fe9489: mov r10, r8
    r10 = v3953;

    // 0x140fe94a0: mov r11, rbx
    r11 = v3942;

    // 0x140fe94a3: mov r15, rbx
    r15 = v3942;

    // 0x140fe94ad: mov rcx, r11
    rcx = v4002;

    // 0x140fe94b4: mov r8, r11
    r8 = v4002;

    // 0x140fe94c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v2953;

    // 0x140fe94e7: imul rdi, r12
    rdi = v4068;

    // 0x140fe9510: mov r11, rbx
    r11 = v3942;

    // 0x140fe951a: mov rcx, r11
    rcx = v4123;

    // 0x140fe9521: mov rbx, r11
    rbx = v4123;

    // 0x140fe9557: mov rbx, r15
    rbx = v3993;

    // 0x140fe9561: mov rcx, rbx
    rcx = v4206;

    // 0x140fe9568: mov r14, rbx
    r14 = v4206;

    // 0x140fe95ad: mov r10, r15
    r10 = v3993;

    // 0x140fe95b7: mov rcx, r10
    rcx = v4315;

    // 0x140fe95be: mov r14, r10
    r14 = v4315;

    // 0x140fe95e0: mov rcx, r14
    rcx = v4373;

    // 0x140fe95fd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3279;

    // 0x140fe9601: mov r10, rbx
    r10 = v4413;

    // 0x140fe9604: xor r10, r9
    r10 = t1;

    // 0x140fe9607: imul r10, r9
    r10 = t2;

    // 0x140fe960b: mov rcx, r10
    rcx = v4424;

    // 0x140fe960e: shr rcx, 0x3c
    rcx = t3;

    // 0x140fe9612: mov r8, r10
    r8 = v4424;

    // 0x140fe9615: shr r8, 0x20
    r8 = t4;

    // 0x140fe9619: shr r8, cl
    r8 = t5;

    // 0x140fe9620: add rsi, rdi
    rsi = v4076;

    // 0x140fe9623: xor r8, r10
    r8 = t6;

    // 0x140fe9626: imul r8, r9
    r8 = t7;

    // 0x140fe9634: mov r9, rbx
    r9 = v4413;

    // 0x140fe9637: mov r11, rbx
    r11 = v4413;

    // 0x140fe963a: xor r9, rdi
    r9 = t8;

    // 0x140fe963d: imul r9, rdi
    r9 = t9;

    // 0x140fe9641: mov rcx, r9
    rcx = v4489;

    // 0x140fe9644: shr rcx, 0x3c
    rcx = t10;

    // 0x140fe9648: mov r10, r9
    r10 = v4489;

    // 0x140fe964b: shr r10, 0x20
    r10 = t11;

    // 0x140fe964f: shr r10, cl
    r10 = t12;

    // 0x140fe9652: xor r10, r9
    r10 = t13;

    // 0x140fe9655: imul r10, rdi
    r10 = t14;

    // 0x140fe9659: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3545;

    // 0x140fe965d: mov r14, qword ptr [rbp - 0x98]
    r14 = v3191;

    // 0x140fe967f: imul rdi, rcx
    rdi = v4553;

    // 0x140fe9683: mov r13, rdi
    r13 = v4572;

    // 0x140fe968a: xor r10, r8
    r10 = t15;

    // 0x140fe969c: sete dil
    rdi = t16;

    // 0x140fe96a0: mov ebx, edi
    rbx = t17;

    // 0x140fe96af: mov r9, r11
    r9 = v4480;

    // 0x140fe96b2: mov r12, r11
    r12 = v4480;

    // 0x140fe96b5: xor r9, rdi
    r9 = t18;

    // 0x140fe96b8: imul r9, rdi
    r9 = t19;

    // 0x140fe96bc: mov rcx, r9
    rcx = v4638;

    // 0x140fe96bf: shr rcx, 0x3c
    rcx = t20;

    // 0x140fe96c3: mov r10, r9
    r10 = v4638;

    // 0x140fe96c6: shr r10, 0x20
    r10 = t21;

    // 0x140fe96ca: shr r10, cl
    r10 = t22;

    // 0x140fe96cd: xor r10, r9
    r10 = t23;

    // 0x140fe96d0: imul r10, rdi
    r10 = t24;

    // 0x140fe96d4: xor r10, r8
    r10 = t25;

    // 0x140fe96e6: sete dil
    rdi = t26;

    // 0x140fe96ea: mov r11d, edi
    r11 = t27;

    // 0x140fe96fd: mov r9, r12
    r9 = v4629;

    // 0x140fe9700: xor r9, rdi
    r9 = t28;

    // 0x140fe9703: imul r9, rdi
    r9 = t29;

    // 0x140fe9707: mov rcx, r9
    rcx = v4725;

    // 0x140fe970a: shr rcx, 0x3c
    rcx = t30;

    // 0x140fe970e: mov r10, r9
    r10 = v4725;

    // 0x140fe9711: shr r10, 0x20
    r10 = t31;

    // 0x140fe9715: shr r10, cl
    r10 = t32;

    // 0x140fe9726: xor r10, r9
    r10 = t33;

    // 0x140fe9729: imul r10, rdi
    r10 = t34;

    // 0x140fe972d: xor r10, r8
    r10 = t35;

    // 0x140fe9742: sete cl
    rcx = t36;

    // 0x140fe974b: mov eax, r11d
    rax = t27;

    // 0x140fe974e: and al, bl
    rax = t37;

    // 0x140fe9750: and ecx, r14d
    rcx = t38;

    // 0x140fe9753: movzx eax, al
    rax = t39;

    // 0x140fe9756: and ecx, eax
    rcx = t40;

    // 0x140fe9758: mov rdi, rcx
    rdi = v4828;

    // 0x140fe976c: mov rdx, r12
    rdx = v4629;

    // 0x140fe976f: xor rdx, rax
    rdx = t41;

    // 0x140fe9772: imul rdx, rax
    rdx = t42;

    // 0x140fe9776: mov rcx, rdx
    rcx = v4859;

    // 0x140fe9779: shr rcx, 0x3c
    rcx = t43;

    // 0x140fe977d: mov r9, rdx
    r9 = v4859;

    // 0x140fe9780: shr r9, 0x20
    r9 = t44;

    // 0x140fe9784: shr r9, cl
    r9 = t45;

    // 0x140fe9787: xor r9, rdx
    r9 = t46;

    // 0x140fe978a: imul r9, rax
    r9 = t47;

    // 0x140fe978e: xor r9, r8
    r9 = t48;

    // 0x140fe9798: mov rax, r9
    rax = v4899;

    // 0x140fe979b: sub rax, rsi
    rax = t49;

    // 0x140fe979e: sub rax, r13
    rax = t50;

    // 0x140fe97ab: add rcx, rax
    rcx = t51;

    // 0x140fe97ae: mov rax, qword ptr [rbp - 0x80]
    rax = v3305;

    // 0x140fe97b2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3901;

    // 0x140fe97ba: imul rcx, rdi
    rcx = t52;

    // 0x140fe97c2: mov r11, r15
    r11 = v3993;

    // 0x140fe97c5: mov rax, r15
    rax = v3993;

    // 0x140fe97e9: mov r12, r11
    r12 = v4966;

    // 0x140fe98f6: mov rdx, r12
    rdx = v5482;

    // 0x140fe9900: mov rcx, rdx
    rcx = v5500;

    // 0x140fe9907: mov rdi, rdx
    rdi = v5500;

    // 0x140fe9922: mov rdx, r12
    rdx = v5482;

    // 0x140fe992c: mov rcx, rdx
    rcx = v5551;

    // 0x140fe9933: mov rsi, rdx
    rsi = v5551;

    // 0x140fe994e: mov rax, qword ptr [rbp - 0x30]
    rax = v4572;

    // 0x140fe9952: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4457;

    // 0x140fe995a: add r14, qword ptr [rbp - 0x40]
    r14 = t53;

    // 0x140fe995e: mov rdx, rsi
    rdx = v5591;

    // 0x140fe9961: sub rdx, r14
    rdx = t54;

    // 0x140fe996e: mov r9, r12
    r9 = v5482;

    // 0x140fe9978: mov rcx, r9
    rcx = v5644;

    // 0x140fe997f: mov r10, r9
    r10 = v5644;

    // 0x140fe9993: add rsi, rdx
    rsi = t55;

    // 0x140fe99d2: mov r8, r12
    r8 = v5482;

    // 0x140fe99dc: mov rcx, r8
    rcx = v5761;

    // 0x140fe99e3: mov r9, r8
    r9 = v5761;

    // 0x140fe9a2a: mov r9, r12
    r9 = v5482;

    // 0x140fe9a34: mov rcx, r9
    rcx = v5866;

    // 0x140fe9a3b: mov r10, r9
    r10 = v5866;

    // 0x140fe9a7d: mov rax, qword ptr [rbp - 0x70]
    rax = v2897;

    // 0x140fe9a81: mov r10, rax
    r10 = v5944;

    // 0x140fe9a84: xor r10, r8
    r10 = v5942;

    // 0x140fe9a8b: mov rcx, r10
    rcx = v5955;

    // 0x140fe9a92: mov r9, r10
    r9 = v5955;

    // 0x140fe9ab0: mov r8, rax
    r8 = v5944;

    // 0x140fe9ab3: xor r8, rdx
    r8 = v6002;

    // 0x140fe9aba: mov rcx, r8
    rcx = v6013;

    // 0x140fe9ac1: mov r10, r8
    r10 = v6013;

    // 0x140fe9ac8: shr r10, cl
    r10 = v6028;

    // 0x140fe9ad2: mov r15, r10
    r15 = v6049;

    // 0x140fe9ad9: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3612;

    // 0x140fe9ae3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3545;

    // 0x140fe9ae9: add r14, rsi
    r14 = v5615;

    // 0x140fe9af6: sub r8, r14
    r8 = t56;

    // 0x140fe9b00: imul r8, rcx
    r8 = v6082;

    // 0x140fe9b2c: mov r9, rax
    r9 = v5944;

    // 0x140fe9b2f: xor r9, rdx
    r9 = v6142;

    // 0x140fe9b36: mov rcx, r9
    rcx = v6153;

    // 0x140fe9b3d: mov r10, r9
    r10 = v6153;

    // 0x140fe9b7f: xor rax, r9
    rax = v6237;

    // 0x140fe9b86: mov rcx, rax
    rcx = v6246;

    // 0x140fe9b8d: mov r11, rax
    r11 = v6246;

    // 0x140fe9bc7: mov r9, rcx
    r9 = v6323;

    // 0x140fe9bca: mov rcx, r15
    rcx = v6053;

    // 0x140fe9bdd: sub rcx, qword ptr [rbp - 0x40]
    rcx = t57;

    // 0x140fe9be1: sub rcx, rsi
    rcx = v6368;

    // 0x140fe9be4: sub rcx, r8
    rcx = t58;

    // 0x140fe9bf1: add rdx, rcx
    rdx = t59;

    // 0x140fe9bf4: add r14, qword ptr [rbp - 0xa0]
    r14 = t60;

    // 0x140fe9bfb: add r14, r8
    r14 = t61;

    // 0x140fe9c08: add rcx, r14
    rcx = t62;

    // 0x140fe9c0b: mov rax, rcx
    rax = v6420;

    // 0x140fe9c16: mov r11, qword ptr [rbp - 0x20]
    r11 = v3477;

    // 0x140fe9c1a: mov rsi, r11
    rsi = v6447;

    // 0x140fe9c24: mov rbx, r9
    rbx = v6330;

    // 0x140fe9c2e: add rax, rdx
    rax = v6428;

    // 0x140fe9c3f: mov rdx, rsi
    rdx = v6451;

    // 0x140fe9c49: mov rax, qword ptr [rbp - 0x28]
    rax = v3279;

    // 0x140fe9c4d: imul rcx, rax
    rcx = t63;

    // 0x140fe9c51: sub rax, rsi
    rax = v6509;

    // 0x140fe9c54: mov r10, qword ptr [rbp - 0x68]
    r10 = v3523;

    // 0x140fe9c58: mov r8, r10
    r8 = v6523;

    // 0x140fe9c5b: imul r8, rax
    r8 = v6515;

    // 0x140fe9c5f: sub rdx, r8
    rdx = t64;

    // 0x140fe9c67: lea r9, [r8 + rsi]
    r9 = v6527;

    // 0x140fe9c6b: add r8, rdx
    r8 = v6527;

    // 0x140fe9c6e: sub rax, r8
    rax = t65;

    // 0x140fe9c71: sub rcx, r8
    rcx = t66;

    // 0x140fe9c74: sub rcx, rsi
    rcx = v6561;

    // 0x140fe9c77: add rdx, r9
    rdx = v6543;

    // 0x140fe9c7a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4828;

    // 0x140fe9c81: or r8, qword ptr [rbp - 0xf8]
    r8 = t67;

    // 0x140fe9c88: mov rsi, rax
    rsi = v6553;

    // 0x140fe9c8b: imul rsi, r8
    rsi = t68;

    // 0x140fe9c8f: mov r9, r8
    r9 = v6587;

    // 0x140fe9c92: sub rcx, rsi
    rcx = t69;

    // 0x140fe9c95: sub rax, rsi
    rax = t70;

    // 0x140fe9c98: add rdx, rsi
    rdx = t71;

    // 0x140fe9ca6: sub rax, rcx
    rax = v6610;

    // 0x140fe9ca9: add rdx, rcx
    rdx = v6618;

    // 0x140fe9cac: or rbx, qword ptr [rbp - 0x10]
    rbx = v6090;

    // 0x140fe9cb0: imul rax, rbx
    rax = v6641;

    // 0x140fe9cb4: mov rcx, rbx
    rcx = v6657;

    // 0x140fe9cb7: add rdx, rax
    rdx = t72;

    // 0x140fe9cda: mov r10, r9
    r10 = v6600;

    // 0x140fe9ce1: or r10, rcx
    r10 = t73;

    // 0x140fe9ce4: mov r14, rcx
    r14 = v6668;

    // 0x140fe9ceb: or r10, rax
    r10 = t74;

    // 0x140fe9cee: mov rax, qword ptr [rbp - 0x88]
    rax = v3292;

    // 0x140fe9cf5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3372;

    // 0x140fe9cfc: sub rax, rcx
    rax = t75;

    // 0x140fe9cff: or r10, r13
    r10 = v6742;

    // 0x140fe9d06: imul rax, r10
    rax = t76;

    // 0x140fe9d0a: add rax, rcx
    rax = t77;

    // 0x140fe9d1b: or eax, r9d
    rax = t78;

    // 0x140fe9d1e: or ecx, eax
    rcx = t79;

    // 0x140fe9d2e: setne al
    rax = t80;

    // 0x140fe9d31: or al, byte ptr [rbp - 1]
    rax = t80;

    // 0x140fe9d37: and eax, ecx
    rax = t81;

    // 0x140fe9d39: or rax, r14
    rax = t82;

    // 0x140fe9d46: imul rcx, rax
    rcx = t83;

    // 0x140fe9d54: add r13, rcx
    r13 = t84;

    // 0x140fe9d57: imul r13, qword ptr [rbp - 0x80]
    r13 = t85;

    // 0x140fe9d66: imul rcx, rax
    rcx = t86;

    // 0x140fe9d74: add r15, rcx
    r15 = t87;

    // 0x140fe9d77: imul r15, qword ptr [rbp - 0x128]
    r15 = t88;

    // 0x140fe9d7f: mov r8, r11
    r8 = v6447;

    // 0x140fe9d85: mov r9, qword ptr [rbp - 0x130]
    r9 = v3331;

    // 0x140fe9d8c: or eax, r9d
    rax = t89;

    // 0x140fe9d8f: lea esi, [r11 + r9]
    rsi = t90;

    // 0x140fe9d93: mov ecx, esi
    rcx = t90;

    // 0x140fe9d95: sub esi, eax
    rsi = t91;

    // 0x140fe9da3: and ecx, r12d
    rcx = t92;

    // 0x140fe9da6: and esi, r12d
    rsi = t93;

    // 0x140fe9db3: mov r10, r9
    r10 = v6913;

    // 0x140fe9db6: shr r10, 0x17
    r10 = t94;

    // 0x140fe9dba: lea r14d, [r8 + r10]
    r14 = t95;

    // 0x140fe9dbe: or r8d, r10d
    r8 = t96;

    // 0x140fe9dc5: seta al
    rax = t97;

    // 0x140fe9dcd: seta r11b
    r11 = t98;

    // 0x140fe9dd1: add r14d, eax
    r14 = t99;

    // 0x140fe9dd4: mov ecx, r14d
    rcx = t99;

    // 0x140fe9dd7: and ecx, r12d
    rcx = t100;

    // 0x140fe9dda: sub r14d, r8d
    r14 = t101;

    // 0x140fe9ddd: sub r14d, r11d
    r14 = t102;

    // 0x140fe9de0: and r12d, r14d
    r12 = t103;

    // 0x140fe9de3: shl r14, 0x17
    r14 = t104;

    // 0x140fe9de7: or rsi, r14
    rsi = t105;

    // 0x140fe9dea: shr r9, 0x2e
    r9 = t106;

    // 0x140fe9dee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3477;

    // 0x140fe9dfa: or edi, r9d
    rdi = t107;

    // 0x140fe9e02: seta r14b
    r14 = t108;

    // 0x140fe9e06: add r10d, eax
    r10 = t109;

    // 0x140fe9e12: sete bl
    rbx = t110;

    // 0x140fe9e15: and ebx, eax
    rbx = t111;

    // 0x140fe9e17: or ebx, r14d
    rbx = t112;

    // 0x140fe9e1f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x140fe9e23: mov r10, qword ptr [rbp - 0x30]
    r10 = v6475;

    // 0x140fe9e2e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6783;

    // 0x140fe9e41: mov r10, rcx
    r10 = v7201;

    // 0x140fe9e44: seta al
    rax = t113;

    // 0x140fe9e47: add r8d, r11d
    r8 = t114;

    // 0x140fe9e4a: neg r8d
    r8 = t115;

    // 0x140fe9e56: sete cl
    rcx = t116;

    // 0x140fe9e59: and ecx, r11d
    rcx = t117;

    // 0x140fe9e5c: or ecx, eax
    rcx = t118;

    // 0x140fe9e5e: add ecx, edi
    rcx = t119;

    // 0x140fe9e60: mov rax, qword ptr [rbp - 0x20]
    rax = v7102;

    // 0x140fe9e64: add eax, r9d
    rax = t120;

    // 0x140fe9e67: add eax, ebx
    rax = t121;

    // 0x140fe9e69: sub eax, ecx
    rax = t122;

    // 0x140fe9e75: and rcx, rsi
    rcx = t123;

    // 0x140fe9e78: shl rax, 0x2e
    rax = t124;

    // 0x140fe9e7c: or rcx, rax
    rcx = t125;

    // 0x140fe9e89: mov rsi, rcx
    rsi = v7370;

    // 0x140fe9e8c: imul rsi, rax
    rsi = t126;

    // 0x140fe9e93: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3346;

    // 0x140fe9e9a: imul rax, rdx
    rax = t127;

    // 0x140fe9e9e: sub rdx, rcx
    rdx = t128;

    // 0x140fe9ea1: mov rdi, rdx
    rdi = v7398;

    // 0x140fe9ea4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3523;

    // 0x140fe9ea8: imul rdi, rbx
    rdi = v7406;

    // 0x140fe9eac: sub rsi, rdi
    rsi = t129;

    // 0x140fe9eaf: mov r15, qword ptr [rbp - 0x78]
    r15 = v4344;

    // 0x140fe9eb7: add rsi, rdi
    rsi = v7410;

    // 0x140fe9eba: sub rdx, rsi
    rdx = t130;

    // 0x140fe9ebd: sub rax, rsi
    rax = t131;

    // 0x140fe9ec0: add rsi, rcx
    rsi = t132;

    // 0x140fe9ec3: sub rax, rcx
    rax = t133;

    // 0x140fe9ec6: mov rcx, rdx
    rcx = v7436;

    // 0x140fe9ec9: mov r12, qword ptr [rbp - 0x28]
    r12 = v6600;

    // 0x140fe9ecd: imul rcx, r12
    rcx = t134;

    // 0x140fe9ed1: add rsi, rcx
    rsi = t135;

    // 0x140fe9ed4: sub rax, rcx
    rax = t136;

    // 0x140fe9ed7: sub rdx, rcx
    rdx = t137;

    // 0x140fe9eda: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5984;

    // 0x140fe9ee5: add rsi, rax
    rsi = v7476;

    // 0x140fe9ee8: sub rdx, rax
    rdx = v7492;

    // 0x140fe9eeb: imul rdx, qword ptr [rbp - 0x40]
    rdx = v7514;

    // 0x140fe9ef0: add rdx, rsi
    rdx = t138;

    // 0x140fe9f04: mov r8, qword ptr [rbp - 0x110]
    r8 = v5482;

    // 0x140fe9f0b: mov rsi, r8
    rsi = v7547;

    // 0x140fe9f15: mov rcx, rsi
    rcx = v7558;

    // 0x140fe9f1c: mov rax, rsi
    rax = v7558;

    // 0x140fe9f39: mov rcx, r8
    rcx = v7603;

    // 0x140fe9f40: mov rdi, r8
    rdi = v7603;

    // 0x140fe9f56: mov r14, qword ptr [rbp - 0x38]
    r14 = v3385;

    // 0x140fe9f5a: mov r10, qword ptr [rbp - 0x118]
    r10 = v4966;

    // 0x140fe9f61: sub r14, r10
    r14 = t139;

    // 0x140fe9f64: imul r14, qword ptr [rbp - 0x48]
    r14 = t140;

    // 0x140fe9f69: mov rsi, rbx
    rsi = v7408;

    // 0x140fe9f6c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2897;

    // 0x140fe9f90: add rsi, rcx
    rsi = v7672;

    // 0x140fe9f9d: mov r9, rcx
    r9 = v7672;

    // 0x140fe9fa0: mov r11, rcx
    r11 = v7672;

    // 0x140fe9fa7: add r9, rdx
    r9 = v7680;

    // 0x140fe9fae: add rsi, r9
    rsi = v7716;

    // 0x140fe9fb5: add r14, r10
    r14 = t141;

    // 0x140fe9fc1: sub rdx, r9
    rdx = v7680;

    // 0x140fe9fcb: mov rax, rdx
    rax = v7771;

    // 0x140fe9fd2: mov rcx, rdx
    rcx = v7771;

    // 0x140fe9fd5: mov r9, r11
    r9 = v7702;

    // 0x140fe9fd8: sub rcx, r11
    rcx = v7796;

    // 0x140fe9fdb: sub rcx, rax
    rcx = v7800;

    // 0x140fe9fde: add rcx, r8
    rcx = v7786;

    // 0x140fe9fe5: mov rdi, r13
    rdi = v7500;

    // 0x140fe9fec: add r9, rdx
    r9 = v7771;

    // 0x140fe9fef: sub r9, rax
    r9 = v7834;

    // 0x140fe9ff2: add rax, rcx
    rax = v7830;

    // 0x140fe9ff5: sub r9, rcx
    r9 = v7842;

    // 0x140fe9ff8: add rsi, rax
    rsi = v7850;

    // 0x140fe9ffb: sub rdx, rax
    rdx = v7771;

    // 0x140fe9ffe: mov r11, qword ptr [rbp - 0x10]
    r11 = v6090;

    // 0x140fea006: add rsi, r9
    rsi = v7884;

    // 0x140fea009: sub rdx, r9
    rdx = v7874;

    // 0x140fea00c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6330;

    // 0x140fea017: add rdx, rsi
    rdx = v7888;

    // 0x140fea01a: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x140fea02f: mov r13, qword ptr [rbp - 0x60]
    r13 = v3545;

    // 0x140fea040: mov r12, qword ptr [rbp - 0x158]
    r12 = v3359;

    // 0x140fea047: imul rax, r12
    rax = t142;

    // 0x140fea04b: mov r10, qword ptr [rbp - 0x150]
    r10 = v2803;

    // 0x140fea063: add rax, r8
    rax = t143;

    // 0x140fea066: imul rax, rbx
    rax = v7964;

    // 0x140fea074: mov r9, r10
    r9 = v7950;

    // 0x140fea077: mov rbx, r10
    rbx = v7950;

    // 0x140fea07e: add rsi, rax
    rsi = t144;

    // 0x140fea081: sub r9, rsi
    r9 = t145;

    // 0x140fea08e: add r10, r9
    r10 = t146;

    // 0x140fea098: mov rsi, r12
    rsi = v7944;

    // 0x140fea09b: imul rdx, r12
    rdx = t147;

    // 0x140fea09f: sub rsi, rcx
    rsi = t148;

    // 0x140fea0a2: sub rsi, rax
    rsi = t149;

    // 0x140fea0a5: sub rsi, r10
    rsi = v8037;

    // 0x140fea0b2: add rsi, r9
    rsi = t150;

    // 0x140fea0b5: add rdx, r8
    rdx = t151;

    // 0x140fea0b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v6600;

    // 0x140fea0bc: imul r9, rsi
    r9 = t152;

    // 0x140fea0c0: sub rdx, rax
    rdx = t153;

    // 0x140fea0c3: sub rdx, r10
    rdx = v8077;

    // 0x140fea0c6: sub rdx, r9
    rdx = t154;

    // 0x140fea0dd: sub rdi, rax
    rdi = t155;

    // 0x140fea0e0: sub rdi, r10
    rdi = v8122;

    // 0x140fea0e3: sub rdi, r9
    rdi = t156;

    // 0x140fea0e6: sub rdi, rdx
    rdi = v8138;

    // 0x140fea0f3: add r8, rdi
    r8 = t157;

    // 0x140fea0f6: add rax, rcx
    rax = t158;

    // 0x140fea0f9: add rax, r10
    rax = v8164;

    // 0x140fea0fc: sub rsi, r9
    rsi = t159;

    // 0x140fea0ff: add rax, r9
    rax = t160;

    // 0x140fea102: sub rsi, rdx
    rsi = v8180;

    // 0x140fea105: add rax, rdx
    rax = v8188;

    // 0x140fea108: imul r8, r11
    r8 = v8156;

    // 0x140fea10c: sub rsi, r8
    rsi = t161;

    // 0x140fea10f: add rax, r8
    rax = t162;

    // 0x140fea11c: add rcx, rax
    rcx = t163;

    // 0x140fea123: add rcx, rsi
    rcx = v8234;

    // 0x140fea126: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x140fea131: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7743;

    // 0x140fea146: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3266;

    // 0x140fea157: mov rdx, rax
    rdx = v8292;

    // 0x140fea16a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3523;

    // 0x140fea16e: imul rax, rcx
    rax = v8304;

    // 0x140fea180: imul rcx, rax
    rcx = v8329;

    // 0x140fea197: mov edi, dword ptr [rbp - 0xcc]
    rdi = t164;

    // 0x140fea19d: and edi, dword ptr [rbp - 0xc8]
    rdi = t165;

    // 0x140fea1a3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3191;

    // 0x140fea1aa: mov eax, dword ptr [rbp - 0x14]
    rax = t166;

    // 0x140fea1ad: and eax, r9d
    rax = t167;

    // 0x140fea1b0: and eax, edi
    rax = t168;

    // 0x140fea1c2: add rdi, qword ptr [rbp - 0x148]
    rdi = t169;

    // 0x140fea1f8: mov ebx, edi
    rbx = t170;

    // 0x140fea1fa: sub ebx, r11d
    rbx = t171;

    // 0x140fea1fd: imul ebx, eax
    rbx = t172;

    // 0x140fea206: sub r14d, ebx
    r14 = t173;

    // 0x140fea20f: add r14d, r8d
    r14 = t174;

    // 0x140fea221: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3612;

    // 0x140fea268: sub r15d, ebx
    r15 = t175;

    // 0x140fea271: sub r12d, ebx
    r12 = t176;

    // 0x140fea274: add ebx, r11d
    rbx = t177;

    // 0x140fea27b: sub r15d, r14d
    r15 = t175;

    // 0x140fea27e: sub r12d, r14d
    r12 = t176;

    // 0x140fea281: add ebx, r14d
    rbx = t177;

    // 0x140fea284: imul r15d, r13d
    r15 = t175;

    // 0x140fea288: sub r12d, r15d
    r12 = t178;

    // 0x140fea28b: add ebx, r15d
    rbx = t179;

    // 0x140fea295: add ebx, r12d
    rbx = t179;

    // 0x140fea298: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x140fea2a4: mov r11, qword ptr [rbp - 0x38]
    r11 = v8300;

    // 0x140fea2b4: mov r14, r11
    r14 = v8743;

    // 0x140fea2b7: mov r11, qword ptr [rbp - 0x78]
    r11 = v4344;

    // 0x140fea2ce: shr rdi, 0x20
    rdi = t180;

    // 0x140fea2d2: sub edi, esi
    rdi = t181;

    // 0x140fea2d4: imul edi, dword ptr [rbp - 0x14]
    rdi = t182;

    // 0x140fea2dc: sub eax, edi
    rax = t183;

    // 0x140fea2e3: add eax, ebx
    rax = t184;

    // 0x140fea2ef: sub r10d, edi
    r10 = t185;

    // 0x140fea2f2: sub r10d, eax
    r10 = t185;

    // 0x140fea2f5: imul r10d, r13d
    r10 = t185;

    // 0x140fea300: sub r8d, edi
    r8 = t186;

    // 0x140fea303: sub r8d, eax
    r8 = t186;

    // 0x140fea306: sub r8d, r10d
    r8 = t187;

    // 0x140fea30d: add edi, esi
    rdi = t188;

    // 0x140fea30f: add edi, eax
    rdi = t188;

    // 0x140fea311: add edi, r10d
    rdi = t189;

    // 0x140fea314: add edi, r8d
    rdi = t189;

    // 0x140fea331: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4373;

    // 0x140fea338: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5591;

    // 0x140fea356: mov rdi, rsi
    rdi = v9015;

    // 0x140fea366: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5984;

    // 0x140fea371: add rsi, rax
    rsi = v9027;

    // 0x140fea386: mov r9, qword ptr [rbp - 0x20]
    r9 = v8314;

    // 0x140fea392: sub r9, rsi
    r9 = v9062;

    // 0x140fea3a2: imul rdi, qword ptr [rbp - 0xf8]
    rdi = v9080;

    // 0x140fea3ba: imul r8, qword ptr [rbp - 0xf0]
    r8 = t190;

    // 0x140fea3c2: sub r9, r8
    r9 = t191;

    // 0x140fea3c5: add rax, r9
    rax = t192;

    // 0x140fea3cc: sub r9, rax
    r9 = v9114;

    // 0x140fea3d9: add rdx, r9
    rdx = t193;

    // 0x140fea3dc: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9144;

    // 0x140fea3e1: sub r9, rdx
    r9 = t194;

    // 0x140fea3e4: mov r10, rdx
    r10 = v9152;

    // 0x140fea3e7: mov rdx, r9
    rdx = v9156;

    // 0x140fea3f4: add r9, rdx
    r9 = t195;

    // 0x140fea3ff: add rcx, rsi
    rcx = v8335;

    // 0x140fea405: add rcx, r8
    rcx = t196;

    // 0x140fea408: add rcx, rax
    rcx = v9198;

    // 0x140fea40b: add rcx, r10
    rcx = t197;

    // 0x140fea40e: add rcx, r9
    rcx = v9214;

    // 0x140fea411: add rcx, qword ptr [rbp - 0x30]
    rcx = t198;

    // 0x140fea41f: add rax, rcx
    rax = t199;

    // 0x140fea429: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v9261;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140232169: mov rdx, qword ptr [r12 + 0x198]
    rdx = t200;

    // 0x140232192: seta r13b
    r13 = t201;

    // 0x1402321a0: xor rcx, rdx
    rcx = t202;

    // 0x1402321a3: mov rax, rdx
    rax = v9298;

    // 0x1402321ad: mov rdx, rsi
    rdx = v9296;

    // 0x1402321b0: mov rdi, rsi
    rdi = v9296;

    // 0x1402321bd: add rcx, rdx
    rcx = t203;

    // 0x1402321ca: add r10, rcx
    r10 = t204;

    // 0x1402321d7: xor rcx, rax
    rcx = t205;

    // 0x1402321e4: add rbx, rcx
    rbx = t206;

    // 0x1402321f1: xor rcx, rax
    rcx = t207;

    // 0x1402321f4: add rcx, rdx
    rcx = t208;

    // 0x140232201: add r15, rcx
    r15 = t209;

    // 0x14023220e: xor rsi, rax
    rsi = t210;

    // 0x14023221b: xor rcx, rax
    rcx = t211;

    // 0x14023221e: sub rcx, rsi
    rcx = t212;

    // 0x14023222b: add rdx, rcx
    rdx = t213;

    // 0x14023222e: imul rdx, r13
    rdx = t214;

    // 0x140232232: add rsi, r8
    rsi = t215;

    // 0x140232235: add rsi, rdx
    rsi = t216;

    // 0x140232246: xor rcx, rax
    rcx = t217;

    // 0x140232253: xor rdx, rax
    rdx = t218;

    // 0x140232256: mov r11, rax
    r11 = v9342;

    // 0x14023225d: sub rdx, rcx
    rdx = t219;

    // 0x14023226a: add rsi, rdx
    rsi = t220;

    // 0x14023226d: add rcx, rdi
    rcx = t221;

    // 0x14023227a: add rax, rcx
    rax = t222;

    // 0x14023227d: imul rsi, r13
    rsi = t223;

    // 0x140232281: add rax, rsi
    rax = t224;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7910;

    // 0x14023229a: mov rdi, rdx
    rdi = v9590;

    // 0x14023229d: xor rdi, r9
    rdi = v9592;

    // 0x1402322a4: mov rcx, rdi
    rcx = v9603;

    // 0x1402322ab: mov rsi, rdi
    rsi = v9603;

    // 0x1402322bf: mov rax, rdx
    rax = v9590;

    // 0x1402322c2: xor rax, r8
    rax = v9632;

    // 0x1402322c9: mov rcx, rax
    rcx = v9643;

    // 0x1402322d0: mov r14, rax
    r14 = v9643;

    // 0x1402322e8: mov rax, r14
    rax = v9690;

    // 0x1402322f5: mov r14, rdx
    r14 = v9590;

    // 0x1402322f8: mov r8, rdx
    r8 = v9590;

    // 0x1402322fb: xor r8, rdi
    r8 = v9696;

    // 0x140232302: mov rcx, r8
    rcx = v9709;

    // 0x140232309: mov rdx, r8
    rdx = v9709;

    // 0x140232327: mov r8, r14
    r8 = v9698;

    // 0x14023232a: mov rdi, r14
    rdi = v9698;

    // 0x140232334: xor r8, r9
    r8 = v9756;

    // 0x14023233b: mov rcx, r8
    rcx = v9780;

    // 0x140232342: mov r14, r8
    r14 = v9780;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t225;

    // 0x140232383: imul r10, r13
    r10 = t226;

    // 0x140232387: imul r15, r13
    r15 = t227;

    // 0x140232395: mov r9, r12
    r9 = v8732;

    // 0x1402323b7: xor rdi, r8
    rdi = v9928;

    // 0x1402323be: mov rcx, rdi
    rcx = v9937;

    // 0x1402323c5: mov r13, rdi
    r13 = v9937;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v7203;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v6670;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v7227;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v6905;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v7526;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v8246;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v8267;

    // 0x14023246c: mov r10, rcx
    r10 = v10134;

    // 0x14023247d: mov rsi, rdi
    rsi = v10128;

    // 0x140232480: xor rsi, rdx
    rsi = v10154;

    // 0x140232487: mov rcx, rsi
    rcx = v10165;

    // 0x14023248e: mov r13, rsi
    r13 = v10165;

    // 0x1402324a2: mov r14, rdi
    r14 = v10128;

    // 0x1402324a5: xor r14, rbx
    r14 = v10194;

    // 0x1402324ac: mov rcx, r14
    rcx = v10205;

    // 0x1402324b3: mov r15, r14
    r15 = v10205;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v9331;

    // 0x1402324d3: mov ecx, r10d
    rcx = t228;

    // 0x1402324d6: and cl, r11b
    rcx = t229;

    // 0x1402324e3: sub rdx, r12
    rdx = v10272;

    // 0x1402324e6: movzx eax, cl
    rax = t230;

    // 0x1402324ed: imul rdx, rax
    rdx = t231;

    // 0x140232514: mov r15, rdi
    r15 = v10128;

    // 0x140232517: mov rbx, rdi
    rbx = v10128;

    // 0x14023251a: xor rbx, r11
    rbx = v10334;

    // 0x140232521: mov rcx, rbx
    rcx = v10347;

    // 0x140232528: mov r14, rbx
    r14 = v10347;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v9481;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9571;

    // 0x140232577: mov r10, r15
    r10 = v10336;

    // 0x14023257e: xor r10, rbx
    r10 = v10446;

    // 0x140232585: mov rcx, r10
    rcx = v10468;

    // 0x14023258c: mov r14, r10
    r14 = v10468;

    // 0x1402325c6: xor r15, r14
    r15 = v10545;

    // 0x1402325cd: mov rcx, r15
    rcx = v10554;

    // 0x1402325d4: mov r10, r15
    r10 = v10554;

    // 0x1402325ea: mov rcx, r10
    rcx = v10601;

    // 0x1402325ed: sub rcx, r12
    rcx = v10608;

    // 0x1402325f0: sub rcx, rdx
    rcx = t232;

    // 0x1402325fd: add rsi, rcx
    rsi = t233;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v10005;

    // 0x140232604: add r12, rdx
    r12 = t234;

    // 0x140232611: add rax, r12
    rax = t235;

    // 0x140232618: add rax, rsi
    rax = v10654;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10033;

    // 0x140232623: sub r8, rsi
    r8 = t236;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9342;

    // 0x14023262a: xor cl, 0x7c
    rcx = t237;

    // 0x14023262d: add cl, 0x2d
    rcx = t238;

    // 0x140232630: mov rdx, r9
    rdx = v10126;

    // 0x14023263b: add r8, rsi
    r8 = v10685;

    // 0x14023264c: sub rdx, r8
    rdx = t239;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v10284;

    // 0x140232653: imul rdx, r11
    rdx = t240;

    // 0x140232657: sub rcx, r8
    rcx = t239;

    // 0x14023265a: add r8, rdx
    r8 = t241;

    // 0x14023265d: sub rcx, rdx
    rcx = t242;

    // 0x140232664: add rcx, r8
    rcx = v10761;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v9900;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10098;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v10020;

    // 0x14023267c: sub rcx, rax
    rcx = t243;

    // 0x14023267f: mov r13, rbx
    r13 = v10583;

    // 0x140232682: or r13, r11
    r13 = v10747;

    // 0x140232685: imul rcx, r13
    rcx = t244;

    // 0x140232689: add rcx, rax
    rcx = t245;

    // 0x14023268c: mov rsi, r9
    rsi = v10126;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v10046;

    // 0x140232693: or rsi, rax
    rsi = v10848;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v10848;

    // 0x14023269a: mov rdi, rdx
    rdi = v10857;

    // 0x1402326aa: mov r8, rax
    r8 = v10848;

    // 0x1402326ad: and r8, rsi
    r8 = t246;

    // 0x1402326b0: and rdi, rsi
    rdi = t247;

    // 0x1402326b3: mov r14, rax
    r14 = v10848;

    // 0x1402326b6: shr r14, 0x24
    r14 = t248;

    // 0x1402326c1: or r15d, r14d
    r15 = t249;

    // 0x1402326c7: adc r9d, r14d
    r9 = t250;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t251;

    // 0x1402326d8: shl r9, 0x24
    r9 = t252;

    // 0x1402326dc: or r9, rdx
    r9 = v10965;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9342;

    // 0x1402326e3: not dl
    rdx = t253;

    // 0x1402326e5: or dl, byte ptr [rbp - 1]
    rdx = t254;

    // 0x1402326e8: sub rax, r9
    rax = t255;

    // 0x1402326eb: movzx edx, dl
    rdx = t256;

    // 0x1402326ee: and edx, 1
    rdx = t257;

    // 0x1402326f1: or rdx, rbx
    rdx = v11003;

    // 0x1402326f4: imul rdx, rax
    rdx = t258;

    // 0x1402326f8: add rdx, r9
    rdx = t259;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9283;

    // 0x14023271c: add rdx, rsi
    rdx = v11042;

    // 0x140232731: imul rdx, r9
    rdx = t260;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10059;

    // 0x14023273c: sub r9, rsi
    r9 = t261;

    // 0x14023273f: imul r9, r11
    r9 = t262;

    // 0x140232743: sub rdx, rsi
    rdx = t263;

    // 0x140232746: add rsi, r9
    rsi = t264;

    // 0x140232749: sub rdx, r9
    rdx = t265;

    // 0x140232750: add rdx, rsi
    rdx = v11099;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v9698;

    // 0x140232774: add rax, r14
    rax = v11140;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v10134;

    // 0x14023279b: add rax, rdx
    rax = v11177;

    // 0x14023279e: imul rax, r11
    rax = t266;

    // 0x1402327a2: mov rsi, r11
    rsi = v10747;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v10072;

    // 0x1402327ac: imul rsi, r11
    rsi = t267;

    // 0x1402327ba: imul rdi, rsi
    rdi = t268;

    // 0x1402327be: add rdi, r11
    rdi = t269;

    // 0x1402327cb: imul r8, r11
    r8 = t270;

    // 0x1402327d9: imul r11, rsi
    r11 = t271;

    // 0x1402327dd: add r11, r8
    r11 = t272;

    // 0x1402327e4: add r11, rdi
    r11 = v11205;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10085;

    // 0x1402327f9: sub rdi, rsi
    rdi = v11258;

    // 0x1402327fc: imul rdi, r13
    rdi = t273;

    // 0x140232800: add rdi, rsi
    rdi = v11268;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9845;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10111;

    // 0x140232819: sub r11, rsi
    r11 = t274;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10336;

    // 0x140232824: sub rdi, rsi
    rdi = t275;

    // 0x140232827: add rsi, r11
    rsi = v11291;

    // 0x14023282a: sub rdi, r11
    rdi = v11309;

    // 0x14023282d: imul rdi, r13
    rdi = t276;

    // 0x140232831: add rdi, rsi
    rdi = t277;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10005;

    // 0x14023284a: add rcx, rdi
    rcx = t278;

    // 0x14023284d: add rcx, qword ptr [rbp - 0xc0]
    rcx = t279;

    // 0x14023286a: sub esi, ecx
    rsi = t280;

    // 0x140232870: add esi, ecx
    rsi = t281;

    // 0x14023287a: shr rcx, 0x20
    rcx = t282;

    // 0x140232883: sub esi, ecx
    rsi = t283;

    // 0x140232889: add esi, ecx
    rsi = t284;

    // 0x1402328af: add rcx, rdi
    rcx = t285;

    // 0x1402328b2: add rcx, r10
    rcx = t286;

    // 0x1402328cb: sub rdx, rax
    rdx = t287;

    // 0x1402328d8: add rsi, rdx
    rsi = t288;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v9296;

    // 0x1402328e6: add rcx, rax
    rcx = t289;

    // 0x1402328e9: add rcx, rsi
    rcx = v11548;

    // 0x1402328ec: add rcx, qword ptr [rbp - 0x78]
    rcx = t290;

    // 0x1402328fa: add rax, rcx
    rax = t291;

    // 0x140232904: pop rbp
    rbp = v9256;

    // 0x140464527: mov rsp, r12
    rsp = v10789;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10781;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10838;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6885;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6905;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11021;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11119;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11150;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11237;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11272;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11337;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11614;

    // 0x14014ff7b: mov rax, rcx
    rax = v11608;

    // 0x14014ff88: mov r10, rsi
    r10 = v11742;

    // 0x14014ff8b: imul r10, r8
    r10 = t292;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11750;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t293;

    // 0x14014ff96: mov rcx, r10
    rcx = v11750;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t294;

    // 0x14014ff9d: shr rbx, cl
    rbx = t295;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11664;

    // 0x14014ffa3: xor rbx, r10
    rbx = t296;

    // 0x14014ffa6: imul rbx, r8
    rbx = t297;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t298;

    // 0x14014ffad: shl rax, 0x30
    rax = t299;

    // 0x14014ffb1: or rax, r9
    rax = t300;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t301;

    // 0x14014ffc9: neg rcx
    rcx = t302;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t303;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t304;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t305;

    // 0x14014fff8: imul rdx, rbx
    rdx = t306;

    // 0x140150003: sub r9, rdx
    r9 = t307;

    // 0x140150006: mov rdx, rax
    rdx = v11806;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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

    // 0x1403b9434: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14113026d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14113027e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fe9089: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fe9094: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140fe9155: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2897;

    // 0x140fe917b: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v2953;

    // 0x140fe91d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe91f6: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x190e91ce0281a909;

    // 0x140fe920a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x190e91ce0281a90a;

    // 0x140fe9244: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3266;

    // 0x140fe9250: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x140fe9259: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v3292;

    // 0x140fe9265: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3305;

    // 0x140fe926e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t406;
    *(uint8_t*)0x7fff001fed0e = t407;
    *(uint8_t*)0x7fff001fed0d = t408;
    *(uint8_t*)0x7fff001fed0c = t409;
    *(uint8_t*)0x7fff001fed0b = t410;
    *(uint8_t*)0x7fff001fed0a = t411;
    *(uint8_t*)0x7fff001fed09 = t412;
    *(uint64_t*)0x7fff001fed08 = v3318;

    // 0x140fe927d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t413;
    *(uint8_t*)0x7fff001fed06 = t414;
    *(uint8_t*)0x7fff001fed05 = t415;
    *(uint8_t*)0x7fff001fed04 = t416;
    *(uint8_t*)0x7fff001fed03 = t417;
    *(uint8_t*)0x7fff001fed02 = t418;
    *(uint8_t*)0x7fff001fed01 = t419;
    *(uint64_t*)0x7fff001fed00 = v3331;

    // 0x140fe9293: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t420;
    *(uint8_t*)0x7fff001fecfe = t421;
    *(uint8_t*)0x7fff001fecfd = t422;
    *(uint8_t*)0x7fff001fecfc = t423;
    *(uint8_t*)0x7fff001fecfb = t424;
    *(uint8_t*)0x7fff001fecfa = t425;
    *(uint8_t*)0x7fff001fecf9 = t426;
    *(uint64_t*)0x7fff001fecf8 = v3346;

    // 0x140fe92a1: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t427;
    *(uint8_t*)0x7fff001fecde = t428;
    *(uint8_t*)0x7fff001fecdd = t429;
    *(uint8_t*)0x7fff001fecdc = t430;
    *(uint8_t*)0x7fff001fecdb = t431;
    *(uint8_t*)0x7fff001fecda = t432;
    *(uint8_t*)0x7fff001fecd9 = t433;
    *(uint64_t*)0x7fff001fecd8 = v3359;

    // 0x140fe92af: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t434;
    *(uint8_t*)0x7fff001fed16 = t435;
    *(uint8_t*)0x7fff001fed15 = t436;
    *(uint8_t*)0x7fff001fed14 = t437;
    *(uint8_t*)0x7fff001fed13 = t438;
    *(uint8_t*)0x7fff001fed12 = t439;
    *(uint8_t*)0x7fff001fed11 = t440;
    *(uint64_t*)0x7fff001fed10 = v3372;

    // 0x140fe92bd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v3385;

    // 0x140fe9315: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x140fe936c: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3191;

    // 0x140fe9384: cmp r15, r10
    *(bytes<0>*)<sym> = 0x5a99223a9bd92;

    // 0x140fe9397: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v2803;

    // 0x140fe93a8: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3612;

    // 0x140fe93ca: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3545;

    // 0x140fe93f4: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3523;

    // 0x140fe9459: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3901;

    // 0x140fe9467: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3923;

    // 0x140fe94d3: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v4048;

    // 0x140fe9500: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140fe9547: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x140fe958b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x18eaf00fb168ee4d;

    // 0x140fe9591: mov dword ptr [rbp - 0xa4], ebx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x140fe95cb: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4344;

    // 0x140fe95d9: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x90;
    *(uint8_t*)0x7fff001fecd6 = 0x4d;
    *(uint8_t*)0x7fff001fecd5 = 0x4c;
    *(uint8_t*)0x7fff001fecd4 = 0xf3;
    *(uint8_t*)0x7fff001fecd3 = 0x1e;
    *(uint8_t*)0x7fff001fecd2 = 0xde;
    *(uint8_t*)0x7fff001fecd1 = 0xb3;
    *(uint64_t*)0x7fff001fecd0 = v4373;

    // 0x140fe9667: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4533;

    // 0x140fe967b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4457;

    // 0x140fe9686: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4572;

    // 0x140fe9699: cmp r10, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x140fe96a0: mov ebx, edi
    *(bytes<0>*)<sym> = t449;

    // 0x140fe96a2: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1c = t450;
    *(uint32_t*)0x7fff001fee1c = t449;

    // 0x140fe96e3: cmp r10, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x140fe96ea: mov r11d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x140fe96ed: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t453;
    *(uint32_t*)0x7fff001fed64 = t452;

    // 0x140fe9722: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecc7 = 0xe1;
    *(uint8_t*)0x7fff001fecc6 = 0x85;
    *(uint8_t*)0x7fff001fecc5 = 0xec;
    *(uint8_t*)0x7fff001fecc4 = 0xab;
    *(uint8_t*)0x7fff001fecc3 = 0xdb;
    *(uint8_t*)0x7fff001fecc2 = 0xc8;
    *(uint8_t*)0x7fff001fecc1 = 0x92;
    *(uint64_t*)0x7fff001fecc0 = v3834;

    // 0x140fe973a: cmp r10, rax
    *(bytes<0>*)<sym> = t454;

    // 0x140fe9745: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = t455;

    // 0x140fe9750: and ecx, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x140fe9753: movzx eax, al
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x140fe9756: and ecx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x140fe975b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v4828;

    // 0x140fe9791: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t467;
    *(uint8_t*)0x7fff001fecee = t468;
    *(uint8_t*)0x7fff001feced = t469;
    *(uint8_t*)0x7fff001fecec = t470;
    *(uint8_t*)0x7fff001feceb = t471;
    *(uint8_t*)0x7fff001fecea = t472;
    *(uint8_t*)0x7fff001fece9 = t473;
    *(uint64_t*)0x7fff001fece8 = v4899;

    // 0x140fe97be: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t474;
    *(uint8_t*)0x7fff001fedf6 = t475;
    *(uint8_t*)0x7fff001fedf5 = t476;
    *(uint8_t*)0x7fff001fedf4 = t477;
    *(uint8_t*)0x7fff001fedf3 = t478;
    *(uint8_t*)0x7fff001fedf2 = t479;
    *(uint8_t*)0x7fff001fedf1 = t480;
    *(uint64_t*)0x7fff001fedf0 = v4951;

    // 0x140fe97ec: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4966;

    // 0x140fe980f: cmp dx, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x140fe9817: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xfffff213;

    // 0x140fe981f: cmp bx, ax
    *(bytes<0>*)<sym> = 0xf213;

    // 0x140fe9829: test r10d, 0x1fff
    *(bytes<0>*)<sym> = 0xded;

    // 0x140fe9873: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe987b: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x1e45;

    // 0x140fe9886: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xfffffe45;

    // 0x140fe9896: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x1bb;

    // 0x140fe98a8: cmp word ptr [rbp - 0x10], r10w
    *(bytes<0>*)<sym> = 0xfe45;

    // 0x140fe98b8: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x1bb;

    // 0x140fe9947: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xc3;
    *(uint8_t*)0x7fff001fecf6 = 0x3e;
    *(uint8_t*)0x7fff001fecf5 = 0x3c;
    *(uint8_t*)0x7fff001fecf4 = 0xab;
    *(uint8_t*)0x7fff001fecf3 = 0x76;
    *(uint8_t*)0x7fff001fecf2 = 0x8d;
    *(uint8_t*)0x7fff001fecf1 = 0xe;
    *(uint64_t*)0x7fff001fecf0 = v5591;

    // 0x140fe99af: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x4c;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0x6;
    *(uint8_t*)0x7fff001fed2c = 0x34;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0xd4;
    *(uint8_t*)0x7fff001fed29 = 0x90;
    *(uint64_t*)0x7fff001fed28 = v5710;

    // 0x140fe99bb: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140fe99cb: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xf4;
    *(uint8_t*)0x7fff001fed22 = 0x37;
    *(uint8_t*)0x7fff001fed21 = 0x6d;
    *(uint64_t*)0x7fff001fed20 = v5482;

    // 0x140fe9a0e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xbd;
    *(uint8_t*)0x7fff001fed36 = 0x3b;
    *(uint8_t*)0x7fff001fed35 = 0xa6;
    *(uint8_t*)0x7fff001fed34 = 0x34;
    *(uint8_t*)0x7fff001fed33 = 0xc8;
    *(uint8_t*)0x7fff001fed32 = 0xd5;
    *(uint8_t*)0x7fff001fed31 = 0x1f;
    *(uint64_t*)0x7fff001fed30 = v5826;

    // 0x140fe9a1a: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140fe9a66: mov dword ptr [rbp - 0xc0], r8d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140fe9afc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6090;

    // 0x140fe9b13: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47e74e13e6518a2;

    // 0x140fe9b1c: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140fe9b64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e5849eda13708fa;

    // 0x140fe9b6e: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140fe9bab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f6bbd20c9090a5f;

    // 0x140fe9bb8: mov dword ptr [rbp - 0xb4], r9d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140fe9bd1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6334;

    // 0x140fe9c27: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6330;

    // 0x140fe9c31: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t481;
    *(uint8_t*)0x7fff001fee06 = t482;
    *(uint8_t*)0x7fff001fee05 = t483;
    *(uint8_t*)0x7fff001fee04 = t484;
    *(uint8_t*)0x7fff001fee03 = t485;
    *(uint8_t*)0x7fff001fee02 = t486;
    *(uint8_t*)0x7fff001fee01 = t487;
    *(uint64_t*)0x7fff001fee00 = v6475;

    // 0x140fe9c9b: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5984;

    // 0x140fe9cdd: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t488;
    *(uint8_t*)0x7fff001fee0e = t489;
    *(uint8_t*)0x7fff001fee0d = t490;
    *(uint8_t*)0x7fff001fee0c = t491;
    *(uint8_t*)0x7fff001fee0b = t492;
    *(uint8_t*)0x7fff001fee0a = t493;
    *(uint8_t*)0x7fff001fee09 = t494;
    *(uint64_t*)0x7fff001fee08 = v6600;

    // 0x140fe9ce7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6668;

    // 0x140fe9d02: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v6761;

    // 0x140fe9d0d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t502;
    *(uint8_t*)0x7fff001fedae = t503;
    *(uint8_t*)0x7fff001fedad = t504;
    *(uint8_t*)0x7fff001fedac = t505;
    *(uint8_t*)0x7fff001fedab = t506;
    *(uint8_t*)0x7fff001fedaa = t507;
    *(uint8_t*)0x7fff001feda9 = t508;
    *(uint64_t*)0x7fff001feda8 = v6783;

    // 0x140fe9d1b: or eax, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x140fe9d1e: or ecx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x140fe9d37: and eax, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x140fe9d8c: or eax, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x140fe9d8f: lea esi, [r11 + r9]
    *(bytes<0>*)<sym> = t513;

    // 0x140fe9d95: sub esi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x140fe9da3: and ecx, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x140fe9da6: and esi, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x140fe9dba: lea r14d, [r8 + r10]
    *(bytes<0>*)<sym> = t517;

    // 0x140fe9dbe: or r8d, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x140fe9dc3: cmp edi, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x140fe9dcb: cmp esi, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x140fe9dd1: add r14d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x140fe9dd7: and ecx, r12d
    *(bytes<0>*)<sym> = t521;

    // 0x140fe9dda: sub r14d, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x140fe9ddd: sub r14d, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x140fe9de0: and r12d, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x140fe9df6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7102;

    // 0x140fe9dfa: or edi, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x140fe9e00: cmp ebx, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140fe9e06: add r10d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140fe9e0b: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t528;

    // 0x140fe9e15: and ebx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x140fe9e17: or ebx, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x140fe9e1c: cmp r12d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x140fe9e27: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t532;
    *(uint8_t*)0x7fff001fee46 = t533;
    *(uint8_t*)0x7fff001fee45 = t534;
    *(uint8_t*)0x7fff001fee44 = t535;
    *(uint8_t*)0x7fff001fee43 = t536;
    *(uint8_t*)0x7fff001fee42 = t537;
    *(uint8_t*)0x7fff001fee41 = t538;
    *(uint64_t*)0x7fff001fee40 = v7203;

    // 0x140fe9e2a: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t539;
    *(uint8_t*)0x7fff001fee4e = t540;
    *(uint8_t*)0x7fff001fee4d = t541;
    *(uint8_t*)0x7fff001fee4c = t542;
    *(uint8_t*)0x7fff001fee4b = t543;
    *(uint8_t*)0x7fff001fee4a = t544;
    *(uint8_t*)0x7fff001fee49 = t545;
    *(uint64_t*)0x7fff001fee48 = v6670;

    // 0x140fe9e35: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t546;
    *(uint8_t*)0x7fff001fee76 = t547;
    *(uint8_t*)0x7fff001fee75 = t548;
    *(uint8_t*)0x7fff001fee74 = t549;
    *(uint8_t*)0x7fff001fee73 = t550;
    *(uint8_t*)0x7fff001fee72 = t551;
    *(uint8_t*)0x7fff001fee71 = t552;
    *(uint64_t*)0x7fff001fee70 = v7227;

    // 0x140fe9e39: mov qword ptr [rcx + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t553;
    *(uint8_t*)0x7fff001fee8e = t554;
    *(uint8_t*)0x7fff001fee8d = t555;
    *(uint8_t*)0x7fff001fee8c = t556;
    *(uint8_t*)0x7fff001fee8b = t557;
    *(uint8_t*)0x7fff001fee8a = t558;
    *(uint8_t*)0x7fff001fee89 = t559;
    *(uint64_t*)0x7fff001fee88 = v6885;

    // 0x140fe9e3d: mov qword ptr [rcx + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t560;
    *(uint8_t*)0x7fff001fee96 = t561;
    *(uint8_t*)0x7fff001fee95 = t562;
    *(uint8_t*)0x7fff001fee94 = t563;
    *(uint8_t*)0x7fff001fee93 = t564;
    *(uint8_t*)0x7fff001fee92 = t565;
    *(uint8_t*)0x7fff001fee91 = t566;
    *(uint64_t*)0x7fff001fee90 = v6905;

    // 0x140fe9e47: add r8d, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x140fe9e4a: neg r8d
    *(bytes<0>*)<sym> = t568;

    // 0x140fe9e4f: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t569;

    // 0x140fe9e59: and ecx, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x140fe9e5c: or ecx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x140fe9e5e: add ecx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x140fe9e64: add eax, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x140fe9e67: add eax, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x140fe9e69: sub eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x140fe9ef3: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v7526;

    // 0x140fe9fb8: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t582;
    *(uint8_t*)0x7fff001fedfe = t583;
    *(uint8_t*)0x7fff001fedfd = t584;
    *(uint8_t*)0x7fff001fedfc = t585;
    *(uint8_t*)0x7fff001fedfb = t586;
    *(uint8_t*)0x7fff001fedfa = t587;
    *(uint8_t*)0x7fff001fedf9 = t588;
    *(uint64_t*)0x7fff001fedf8 = v7743;

    // 0x140fea01e: mov qword ptr [rax + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7910;

    // 0x140fea12a: mov qword ptr [rax + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t589;
    *(uint8_t*)0x7fff001fef46 = t590;
    *(uint8_t*)0x7fff001fef45 = t591;
    *(uint8_t*)0x7fff001fef44 = t592;
    *(uint8_t*)0x7fff001fef43 = t593;
    *(uint8_t*)0x7fff001fef42 = t594;
    *(uint8_t*)0x7fff001fef41 = t595;
    *(uint64_t*)0x7fff001fef40 = v8246;

    // 0x140fea135: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v8267;

    // 0x140fea172: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee13 = 0xdf;
    *(uint8_t*)0x7fff001fee12 = 0x25;
    *(uint8_t*)0x7fff001fee11 = 0x72;
    *(uint64_t*)0x7fff001fee10 = v8314;

    // 0x140fea197: mov edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t452;

    // 0x140fea19d: and edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t603;

    // 0x140fea1aa: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t449;

    // 0x140fea1ad: and eax, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x140fea1b0: and eax, edi
    *(bytes<0>*)<sym> = t605;

    // 0x140fea1b2: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint32_t*)0x7fff001fee1c = v8385;

    // 0x140fea1ce: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8300;

    // 0x140fea1f8: mov ebx, edi
    *(bytes<0>*)<sym> = t610;

    // 0x140fea1fa: sub ebx, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x140fea1fd: imul ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140fea206: sub r14d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140fea20f: add r14d, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x140fea268: sub r15d, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x140fea271: sub r12d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x140fea274: add ebx, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x140fea288: sub r12d, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x140fea28b: add ebx, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x140fea29c: mov dword ptr [r12 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint32_t*)0x7fff001fefd8 = v8709;

    // 0x140fea2d2: sub edi, esi
    *(bytes<0>*)<sym> = t623;

    // 0x140fea2d4: imul edi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t624;

    // 0x140fea2dc: sub eax, edi
    *(bytes<0>*)<sym> = t625;

    // 0x140fea2e3: add eax, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x140fea2ef: sub r10d, edi
    *(bytes<0>*)<sym> = t627;

    // 0x140fea300: sub r8d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x140fea306: sub r8d, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x140fea30d: add edi, esi
    *(bytes<0>*)<sym> = t630;

    // 0x140fea311: add edi, r10d
    *(bytes<0>*)<sym> = t631;

    // 0x140fea317: mov dword ptr [r12 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint32_t*)0x7fff001fefdc = v8956;

    // 0x140fea329: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8980;

    // 0x140fea374: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v9041;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v9256;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v9283;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = t643;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t644;
    *(uint8_t*)0x7fff001fee2f = t644;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = t645;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v9296;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t646;
    *(uint8_t*)0x7fff001fee1e = t647;
    *(uint8_t*)0x7fff001fee1d = t648;
    *(uint8_t*)0x7fff001fee1c = t649;
    *(uint8_t*)0x7fff001fee1b = t650;
    *(uint8_t*)0x7fff001fee1a = t651;
    *(uint8_t*)0x7fff001fee19 = t652;
    *(uint64_t*)0x7fff001fee18 = v9481;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = v8974;
    *(uint8_t*)0x7fff001fee0e = v8975;
    *(uint8_t*)0x7fff001fee0d = v8976;
    *(uint8_t*)0x7fff001fee0c = v8977;
    *(uint8_t*)0x7fff001fee0b = v8735;
    *(uint8_t*)0x7fff001fee0a = v8736;
    *(uint8_t*)0x7fff001fee09 = v8737;
    *(uint64_t*)0x7fff001fee08 = v9342;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v9571;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9698;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t660;
    *(uint8_t*)0x7fff001fed7e = t661;
    *(uint8_t*)0x7fff001fed7d = t662;
    *(uint8_t*)0x7fff001fed7c = t663;
    *(uint8_t*)0x7fff001fed7b = t664;
    *(uint8_t*)0x7fff001fed7a = t665;
    *(uint8_t*)0x7fff001fed79 = t666;
    *(uint64_t*)0x7fff001fed78 = v9845;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9331;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v9882;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v9900;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t667;
    *(uint8_t*)0x7fff001fedf6 = t668;
    *(uint8_t*)0x7fff001fedf5 = t669;
    *(uint8_t*)0x7fff001fedf4 = t670;
    *(uint8_t*)0x7fff001fedf3 = t671;
    *(uint8_t*)0x7fff001fedf2 = t672;
    *(uint8_t*)0x7fff001fedf1 = t673;
    *(uint64_t*)0x7fff001fedf0 = v10005;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t674;
    *(uint8_t*)0x7fff001fedce = t675;
    *(uint8_t*)0x7fff001fedcd = t676;
    *(uint8_t*)0x7fff001fedcc = t677;
    *(uint8_t*)0x7fff001fedcb = t678;
    *(uint8_t*)0x7fff001fedca = t679;
    *(uint8_t*)0x7fff001fedc9 = t680;
    *(uint64_t*)0x7fff001fedc8 = v10020;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t681;
    *(uint8_t*)0x7fff001fede6 = t682;
    *(uint8_t*)0x7fff001fede5 = t683;
    *(uint8_t*)0x7fff001fede4 = t684;
    *(uint8_t*)0x7fff001fede3 = t685;
    *(uint8_t*)0x7fff001fede2 = t686;
    *(uint8_t*)0x7fff001fede1 = t687;
    *(uint64_t*)0x7fff001fede0 = v10033;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t688;
    *(uint8_t*)0x7fff001fedc6 = t689;
    *(uint8_t*)0x7fff001fedc5 = t690;
    *(uint8_t*)0x7fff001fedc4 = t691;
    *(uint8_t*)0x7fff001fedc3 = t692;
    *(uint8_t*)0x7fff001fedc2 = t693;
    *(uint8_t*)0x7fff001fedc1 = t694;
    *(uint64_t*)0x7fff001fedc0 = v10046;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t695;
    *(uint8_t*)0x7fff001fedae = t696;
    *(uint8_t*)0x7fff001fedad = t697;
    *(uint8_t*)0x7fff001fedac = t698;
    *(uint8_t*)0x7fff001fedab = t699;
    *(uint8_t*)0x7fff001fedaa = t700;
    *(uint8_t*)0x7fff001feda9 = t701;
    *(uint64_t*)0x7fff001feda8 = v10059;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t702;
    *(uint8_t*)0x7fff001fed9e = t703;
    *(uint8_t*)0x7fff001fed9d = t704;
    *(uint8_t*)0x7fff001fed9c = t705;
    *(uint8_t*)0x7fff001fed9b = t706;
    *(uint8_t*)0x7fff001fed9a = t707;
    *(uint8_t*)0x7fff001fed99 = t708;
    *(uint64_t*)0x7fff001fed98 = v10072;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t709;
    *(uint8_t*)0x7fff001fed96 = t710;
    *(uint8_t*)0x7fff001fed95 = t711;
    *(uint8_t*)0x7fff001fed94 = t712;
    *(uint8_t*)0x7fff001fed93 = t713;
    *(uint8_t*)0x7fff001fed92 = t714;
    *(uint8_t*)0x7fff001fed91 = t715;
    *(uint64_t*)0x7fff001fed90 = v10085;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t716;
    *(uint8_t*)0x7fff001fedd6 = t717;
    *(uint8_t*)0x7fff001fedd5 = t718;
    *(uint8_t*)0x7fff001fedd4 = t719;
    *(uint8_t*)0x7fff001fedd3 = t720;
    *(uint8_t*)0x7fff001fedd2 = t721;
    *(uint8_t*)0x7fff001fedd1 = t722;
    *(uint64_t*)0x7fff001fedd0 = v10098;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t723;
    *(uint8_t*)0x7fff001fed8e = t724;
    *(uint8_t*)0x7fff001fed8d = t725;
    *(uint8_t*)0x7fff001fed8c = t726;
    *(uint8_t*)0x7fff001fed8b = t727;
    *(uint8_t*)0x7fff001fed8a = t728;
    *(uint8_t*)0x7fff001fed89 = t729;
    *(uint64_t*)0x7fff001fed88 = v10111;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10134;

    // 0x1402324d3: mov ecx, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x1402324e6: movzx eax, cl
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t733;
    *(uint8_t*)0x7fff001fedee = t734;
    *(uint8_t*)0x7fff001feded = t735;
    *(uint8_t*)0x7fff001fedec = t736;
    *(uint8_t*)0x7fff001fedeb = t737;
    *(uint8_t*)0x7fff001fedea = t738;
    *(uint8_t*)0x7fff001fede9 = t739;
    *(uint64_t*)0x7fff001fede8 = v10284;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = t740;
    *(uint8_t*)0x7fff001ff00e = t741;
    *(uint8_t*)0x7fff001ff00d = t742;
    *(uint8_t*)0x7fff001ff00c = t743;
    *(uint8_t*)0x7fff001ff00b = t744;
    *(uint8_t*)0x7fff001ff00a = t745;
    *(uint8_t*)0x7fff001ff009 = t746;
    *(uint64_t*)0x7fff001ff008 = v10380;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10336;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t747;
    *(uint8_t*)0x7fff001fedbe = t748;
    *(uint8_t*)0x7fff001fedbd = t749;
    *(uint8_t*)0x7fff001fedbc = t750;
    *(uint8_t*)0x7fff001fedbb = t751;
    *(uint8_t*)0x7fff001fedba = t752;
    *(uint8_t*)0x7fff001fedb9 = t753;
    *(uint64_t*)0x7fff001fedb8 = v10666;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v10666;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v10781;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t761;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t762;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t763;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v10880;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t764;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t765;
    *(uint8_t*)0x7fff001fee76 = t766;
    *(uint8_t*)0x7fff001fee75 = t767;
    *(uint8_t*)0x7fff001fee74 = t768;
    *(uint8_t*)0x7fff001fee73 = t769;
    *(uint8_t*)0x7fff001fee72 = t770;
    *(uint8_t*)0x7fff001fee71 = t771;
    *(uint64_t*)0x7fff001fee70 = v10838;

    // 0x1402326eb: movzx edx, dl
    *(bytes<0>*)<sym> = t772;
    *(bytes<0>*)<sym> = t773;

    // 0x1402326ee: and edx, 1
    *(bytes<0>*)<sym> = t774;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t775;
    *(uint8_t*)0x7fff001feece = t776;
    *(uint8_t*)0x7fff001feecd = t777;
    *(uint8_t*)0x7fff001feecc = t778;
    *(uint8_t*)0x7fff001feecb = t779;
    *(uint8_t*)0x7fff001feeca = t780;
    *(uint8_t*)0x7fff001feec9 = t781;
    *(uint64_t*)0x7fff001feec8 = v11021;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11052;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t782;
    *(uint8_t*)0x7fff001fef2e = t783;
    *(uint8_t*)0x7fff001fef2d = t784;
    *(uint8_t*)0x7fff001fef2c = t785;
    *(uint8_t*)0x7fff001fef2b = t786;
    *(uint8_t*)0x7fff001fef2a = t787;
    *(uint8_t*)0x7fff001fef29 = t788;
    *(uint64_t*)0x7fff001fef28 = v11119;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11150;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t789;
    *(uint8_t*)0x7fff001fef46 = t790;
    *(uint8_t*)0x7fff001fef45 = t791;
    *(uint8_t*)0x7fff001fef44 = t792;
    *(uint8_t*)0x7fff001fef43 = t793;
    *(uint8_t*)0x7fff001fef42 = t794;
    *(uint8_t*)0x7fff001fef41 = t795;
    *(uint64_t*)0x7fff001fef40 = v11237;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t796;
    *(uint8_t*)0x7fff001fef66 = t797;
    *(uint8_t*)0x7fff001fef65 = t798;
    *(uint8_t*)0x7fff001fef64 = t799;
    *(uint8_t*)0x7fff001fef63 = t800;
    *(uint8_t*)0x7fff001fef62 = t801;
    *(uint8_t*)0x7fff001fef61 = t802;
    *(uint64_t*)0x7fff001fef60 = v11272;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t803;
    *(uint8_t*)0x7fff001fefb6 = t804;
    *(uint8_t*)0x7fff001fefb5 = t805;
    *(uint8_t*)0x7fff001fefb4 = t806;
    *(uint8_t*)0x7fff001fefb3 = t807;
    *(uint8_t*)0x7fff001fefb2 = t808;
    *(uint8_t*)0x7fff001fefb1 = t809;
    *(uint64_t*)0x7fff001fefb0 = v11337;

    // 0x14023286a: sub esi, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x140232870: add esi, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint32_t*)0x7fff001fefd8 = v11416;

    // 0x140232883: sub esi, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x140232889: add esi, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t817;
    *(uint8_t*)0x7fff001fefde = t818;
    *(uint8_t*)0x7fff001fefdd = t819;
    *(uint8_t*)0x7fff001fefdc = t820;
    *(uint32_t*)0x7fff001fefdc = v11454;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11470;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t821;
    *(uint8_t*)0x7fff001fefee = t822;
    *(uint8_t*)0x7fff001fefed = t823;
    *(uint8_t*)0x7fff001fefec = t824;
    *(uint8_t*)0x7fff001fefeb = t825;
    *(uint8_t*)0x7fff001fefea = t826;
    *(uint8_t*)0x7fff001fefe9 = t827;
    *(uint64_t*)0x7fff001fefe8 = v11493;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t828;
    *(uint8_t*)0x7fff001feff6 = t829;
    *(uint8_t*)0x7fff001feff5 = t830;
    *(uint8_t*)0x7fff001feff4 = t831;
    *(uint8_t*)0x7fff001feff3 = t832;
    *(uint8_t*)0x7fff001feff2 = t833;
    *(uint8_t*)0x7fff001feff1 = t834;
    *(uint64_t*)0x7fff001feff0 = v11620;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t835;
    *(uint8_t*)0x7fff001fefee = t836;
    *(uint8_t*)0x7fff001fefed = t837;
    *(uint8_t*)0x7fff001fefec = t838;
    *(uint8_t*)0x7fff001fefeb = t839;
    *(uint8_t*)0x7fff001fefea = t840;
    *(uint8_t*)0x7fff001fefe9 = t841;
    *(uint64_t*)0x7fff001fefe8 = v11628;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t842;
    *(uint8_t*)0x7fff001fefe6 = t843;
    *(uint8_t*)0x7fff001fefe5 = t844;
    *(uint8_t*)0x7fff001fefe4 = t845;
    *(uint8_t*)0x7fff001fefe3 = t846;
    *(uint8_t*)0x7fff001fefe2 = t847;
    *(uint8_t*)0x7fff001fefe1 = t848;
    *(uint64_t*)0x7fff001fefe0 = v11660;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t849;
    *(uint8_t*)0x7fff001fefde = t850;
    *(uint8_t*)0x7fff001fefdd = t851;
    *(uint8_t*)0x7fff001fefdc = t852;
    *(uint8_t*)0x7fff001fefdb = t853;
    *(uint8_t*)0x7fff001fefda = t854;
    *(uint8_t*)0x7fff001fefd9 = t855;
    *(uint64_t*)0x7fff001fefd8 = v11658;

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
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;
```
