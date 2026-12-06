# Devirtualized pseudocode — chain driver_1403a6f5c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6f5c` |
| seed | `0xe2b2bdf5c49623cc` |
| insns_emulated | `10000` |
| expected_insns | `1184` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8962bfaf5bb9c1ed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1107 |
| raw mem_writes | 18807 |
| stmts after lifting | 19914 |
| constant-only writes before fold | 18930 |
| constant-only writes after fold  | 18930 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 18231 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.11 |

## Final register state (meta.final_regs)

```
   rax = 0x8962bfaf5bb97d89
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8962bfaf5bb9c1ef
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3320)
    t2 = zext<?>(v3325)
    t3 = (v3333 >> 0x19)
    t4 = concat(0x0, ((v3351 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3359)
    t6 = (v3362 << 0x19)
    t7 = (v3326 | v3364)
    t8 = (v3378 >> 0x32)
    t9 = concat(0x0, ((v3410 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3414)
   t11 = zext<?>(v3422)
   t12 = (v3423 << 0x32)
   t13 = (v3371 & v3438)
   t14 = (v3440 | v3431)
   t15 = (v3467 - v3447)
   t16 = (v3655 - v3653)
   t17 = zext<?>(v3677)
   t18 = zext<?>(v3682)
   t19 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3707)
   t21 = (v3716 << 0x19)
   t22 = (v3683 | v3718)
   t23 = concat(0x0, ((v3744 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3748)
   t25 = zext<?>(v3756)
   t26 = (v3757 << 0x32)
   t27 = (v3725 & v3772)
   t28 = (v3774 - v3669)
   t29 = (v3783 + v3765)
   t30 = (v4443 ^ v4439)
   t31 = (v4445 * v4439)
   t32 = (v4456 >> 0x3c)
   t33 = (v4465 >> 0x20)
   t34 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t35 = (v4474 ^ v4452)
   t36 = (v4510 * v4439)
   t37 = (v4523 ^ v4521)
   t38 = (v4527 * v4521)
   t39 = (v4538 >> 0x3c)
   t40 = (v4547 >> 0x20)
   t41 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t42 = (v4556 ^ v4534)
   t43 = (v4563 * v4521)
   t44 = (v4517 ^ v4570)
   t45 = (v4441 ^ v4581)
   t46 = (v4583 * v4581)
   t47 = (v4594 >> 0x3c)
   t48 = (v4603 >> 0x20)
   t49 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t50 = (v4619 + v4574)
   t51 = (v4612 ^ v4590)
   t52 = (v4629 * v4581)
   t53 = (v4636 ^ v4570)
   t54 = (v4649 ^ v4647)
   t55 = (v4651 * v4647)
   t56 = (v4662 >> 0x3c)
   t57 = (v4671 >> 0x20)
   t58 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t59 = (v4687 ^ v4640)
   t60 = (v4680 ^ v4658)
   t61 = (v4696 * v4647)
   t62 = (v4703 ^ v4570)
   t63 = (v4714 ^ v4707)
   t64 = (v4716 | v4689)
   t65 = concat(0x0, ((v4816 == 1) ? 0x1 : 0x0))
   t66 = (v4822 ^ v4820)
   t67 = (v4824 * v4820)
   t68 = (v4835 >> 0x3c)
   t69 = (v4844 >> 0x20)
   t70 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t71 = (v4853 ^ v4831)
   t72 = (v4886 * v4820)
   t73 = (v4893 ^ v4570)
   t74 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4923)
   t76 = (v4924 * v4621)
   t77 = (v5148 - v4931)
   t78 = (v5158 + v4931)
   t79 = (v5358 - v5350)
   t80 = (v5368 + v5360)
   t81 = (v5627 - v5382)
   t82 = (v5865 - v5382)
   t83 = (v5889 ^ v5885)
   t84 = (v5891 * v5885)
   t85 = (v5902 >> 0x3c)
   t86 = (v5911 >> 0x20)
   t87 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
   t88 = (v5927 + v5877)
   t89 = (v5920 ^ v5898)
   t90 = (v5937 * v5885)
   t91 = (v5950 ^ v5948)
   t92 = (v5952 * v5948)
   t93 = (v5963 >> 0x3c)
   t94 = (v5972 >> 0x20)
   t95 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t96 = (v5981 ^ v5959)
   t97 = (v5988 * v5948)
   t98 = (v5944 ^ v5995)
   t99 = (v6006 ^ v5999)
  t100 = (v6017 ^ v6015)
  t101 = (v6021 * v6015)
  t102 = (v6032 >> 0x3c)
  t103 = (v6041 >> 0x20)
  t104 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t105 = (v6050 ^ v6028)
  t106 = (v6057 * v6015)
  t107 = (v6064 ^ v5995)
  t108 = (v6075 ^ v6068)
  t109 = (v6127 - v6125)
  t110 = (v6084 | v6008)
  t111 = concat(0x5ca37110d51c0e, ((v6159 == 1) ? 0x1 : 0x0))
  t112 = (v6176 ^ v6174)
  t113 = (v6180 * v6174)
  t114 = (v6191 >> 0x3c)
  t115 = (v6200 >> 0x20)
  t116 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
  t117 = (v6209 ^ v6187)
  t118 = (v6223 * v6174)
  t119 = (v6230 ^ v5995)
  t120 = (v6241 ^ v6234)
  t121 = concat(0x0, ((v6248 == 1) ? 0x1 : 0x0))
  t122 = (v6289 ^ v6287)
  t123 = (v6291 * v6287)
  t124 = (v6302 >> 0x3c)
  t125 = (v6311 >> 0x20)
  t126 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t127 = (v6320 ^ v6298)
  t128 = (v6327 * v6287)
  t129 = (v6334 ^ v5995)
  t130 = (v6356 - v5382)
  t131 = (v6390 + v6382)
  t132 = (v6418 ^ v6414)
  t133 = (v6420 * v6414)
  t134 = (v6431 >> 0x3c)
  t135 = (v6440 >> 0x20)
  t136 = (v6442 >> (zext<64>(extract<7:0>(v6433)) & 0x3f))
  t137 = (v6456 - v6406)
  t138 = (v6449 ^ v6427)
  t139 = (v6466 * v6414)
  t140 = (v6479 ^ v6477)
  t141 = (v6481 * v6477)
  t142 = (v6492 >> 0x3c)
  t143 = (v6501 >> 0x20)
  t144 = (v6503 >> (zext<64>(extract<7:0>(v6494)) & 0x3f))
  t145 = (v6510 ^ v6488)
  t146 = (v6517 * v6477)
  t147 = (v6473 ^ v6524)
  t148 = (v6537 ^ v6535)
  t149 = (v6539 * v6535)
  t150 = (v6550 >> 0x3c)
  t151 = (v6559 >> 0x20)
  t152 = (v6561 >> (zext<64>(extract<7:0>(v6552)) & 0x3f))
  t153 = (v6575 ^ v6528)
  t154 = (v6568 ^ v6546)
  t155 = (v6584 * v6535)
  t156 = (v6591 ^ v6524)
  t157 = (v6602 ^ v6595)
  t158 = (v6604 | v6577)
  t159 = concat(0x0, ((v6646 == 1) ? 0x1 : 0x0))
  t160 = (v6652 ^ v6650)
  t161 = (v6654 * v6650)
  t162 = (v6665 >> 0x3c)
  t163 = (v6674 >> 0x20)
  t164 = (v6676 >> (zext<64>(extract<7:0>(v6667)) & 0x3f))
  t165 = (v6683 ^ v6661)
  t166 = (v6697 * v6650)
  t167 = (v6704 ^ v6524)
  t168 = concat(0x0, ((v6723 == 1) ? 0x1 : 0x0))
  t169 = (v6416 ^ v6740)
  t170 = (v6742 * v6740)
  t171 = (v6753 >> 0x3c)
  t172 = (v6762 >> 0x20)
  t173 = (v6764 >> (zext<64>(extract<7:0>(v6755)) & 0x3f))
  t174 = (v6771 ^ v6749)
  t175 = (v6778 * v6740)
  t176 = (v6785 ^ v6524)
  t177 = (v6807 - v5382)
  t178 = (v6857 + v6849)
  t179 = (v5382 + v2805)
  t180 = (v6935 - v6937)
  t181 = (v7043 - v6937)
  t182 = (v7167 - v7160)
  t183 = (v7177 + v7169)
  t184 = (v7198 | v6154)
  t185 = concat(0x0, ((v7205 == 0) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v7205 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(0x0, ((((v7205 == 0) ? 0x1 : 0x0) | 0x1) & 0x2d))
  t188 = zext<?>(v7236)
  t189 = (v7179 * v7250)
  t190 = (v7219 + v7257)
  t191 = (v7280 - v7282)
  t192 = (v7312 - v7282)
  t193 = (v7282 + v7308)
  t194 = (v7314 - v7308)
  t195 = (v7284 - v7308)
  t196 = (v7716 - v7709)
  t197 = (v7718 * v7250)
  t198 = (v7726 + v7709)
  t199 = (v7880 - v7878)
  t200 = (v7894 - v7878)
  t201 = (v7967 - v7958)
  t202 = (v7969 + v7977)
  t203 = (0xfffffffffffd4b91 + (v8112 + v8114))
  t204 = (v8369 - v8367)
  t205 = (v8379 + v8371)
  t206 = (v8423 + v6789)
  t207 = (v8485 + v8477)
  t208 = (v8747 + v8116)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2818)
  t294 = extract<55:48>(v2818)
  t295 = extract<47:40>(v2818)
  t296 = extract<39:32>(v2818)
  t297 = extract<31:24>(v2818)
  t298 = extract<23:16>(v2818)
  t299 = extract<15:8>(v2818)
  t300 = extract<63:56>(v2998)
  t301 = extract<55:48>(v2998)
  t302 = extract<47:40>(v2998)
  t303 = extract<39:32>(v2998)
  t304 = extract<31:24>(v2998)
  t305 = extract<23:16>(v2998)
  t306 = extract<15:8>(v2998)
  t307 = extract<63:56>(v3011)
  t308 = extract<55:48>(v3011)
  t309 = extract<47:40>(v3011)
  t310 = extract<39:32>(v3011)
  t311 = extract<31:24>(v3011)
  t312 = extract<23:16>(v3011)
  t313 = extract<15:8>(v3011)
  t314 = extract<63:56>(v3037)
  t315 = extract<55:48>(v3037)
  t316 = extract<47:40>(v3037)
  t317 = extract<39:32>(v3037)
  t318 = extract<31:24>(v3037)
  t319 = extract<23:16>(v3037)
  t320 = extract<15:8>(v3037)
  t321 = extract<63:56>(v3063)
  t322 = extract<55:48>(v3063)
  t323 = extract<47:40>(v3063)
  t324 = extract<39:32>(v3063)
  t325 = extract<31:24>(v3063)
  t326 = extract<23:16>(v3063)
  t327 = extract<15:8>(v3063)
  t328 = extract<31:0>((0x30 + v3065))
  t329 = (v3320 & 0x1ffffff)
  t330 = (v3325 - 0x30)
  t331 = extract<31:0>((v3357 + v3335))
  t332 = extract<63:56>(v3065)
  t333 = extract<55:48>(v3065)
  t334 = extract<47:40>(v3065)
  t335 = extract<39:32>(v3065)
  t336 = extract<31:24>(v3065)
  t337 = extract<23:16>(v3065)
  t338 = extract<15:8>(v3065)
  t339 = (v3359 & 0x1ffffff)
  t340 = (extract<31:0>(v3412) & extract<31:0>(v3357))
  t341 = (v3414 + extract<31:0>(v3391))
  t342 = extract<63:56>(v3447)
  t343 = extract<55:48>(v3447)
  t344 = extract<47:40>(v3447)
  t345 = extract<39:32>(v3447)
  t346 = extract<31:24>(v3447)
  t347 = extract<23:16>(v3447)
  t348 = extract<15:8>(v3447)
  t349 = extract<63:56>(v3477)
  t350 = extract<55:48>(v3477)
  t351 = extract<47:40>(v3477)
  t352 = extract<39:32>(v3477)
  t353 = extract<31:24>(v3477)
  t354 = extract<23:16>(v3477)
  t355 = extract<15:8>(v3477)
  t356 = extract<31:0>((0x38 + v3065))
  t357 = (v3677 & 0x1ffffff)
  t358 = (v3682 - 0x38)
  t359 = (extract<31:0>(v3335) + extract<31:0>(v3705))
  t360 = (v3707 & 0x1ffffff)
  t361 = (extract<31:0>(v3746) & extract<31:0>(v3705))
  t362 = (v3748 + extract<31:0>(v3391))
  t363 = (v4897 - v4904)
  t364 = (extract<31:0>(v4921) & extract<31:0>(v4818))
  t365 = extract<63:56>(v6154)
  t366 = extract<55:48>(v6154)
  t367 = extract<47:40>(v6154)
  t368 = extract<39:32>(v6154)
  t369 = extract<31:24>(v6154)
  t370 = extract<23:16>(v6154)
  t371 = extract<15:8>(v6154)
  t372 = extract<63:56>(v6243)
  t373 = extract<55:48>(v6243)
  t374 = extract<47:40>(v6243)
  t375 = extract<39:32>(v6243)
  t376 = extract<31:24>(v6243)
  t377 = extract<23:16>(v6243)
  t378 = extract<15:8>(v6243)
  t379 = extract<63:56>(v6338)
  t380 = extract<55:48>(v6338)
  t381 = extract<47:40>(v6338)
  t382 = extract<39:32>(v6338)
  t383 = extract<31:24>(v6338)
  t384 = extract<23:16>(v6338)
  t385 = extract<15:8>(v6338)
  t386 = (v6708 - v6715)
  t387 = extract<63:56>(v6789)
  t388 = extract<55:48>(v6789)
  t389 = extract<47:40>(v6789)
  t390 = extract<39:32>(v6789)
  t391 = extract<31:24>(v6789)
  t392 = extract<23:16>(v6789)
  t393 = extract<15:8>(v6789)
  t394 = extract<63:56>(v6916)
  t395 = extract<55:48>(v6916)
  t396 = extract<47:40>(v6916)
  t397 = extract<39:32>(v6916)
  t398 = extract<31:24>(v6916)
  t399 = extract<23:16>(v6916)
  t400 = extract<15:8>(v6916)
  t401 = extract<63:56>(v7139)
  t402 = extract<55:48>(v7139)
  t403 = extract<47:40>(v7139)
  t404 = extract<39:32>(v7139)
  t405 = extract<31:24>(v7139)
  t406 = extract<23:16>(v7139)
  t407 = extract<15:8>(v7139)
  t408 = ((((v7205 == 0) ? 0x1 : 0x0) | 0x1) & 0x2d)
  t409 = zext<?>(v7235)
  t410 = extract<63:56>(v7261)
  t411 = extract<55:48>(v7261)
  t412 = extract<47:40>(v7261)
  t413 = extract<39:32>(v7261)
  t414 = extract<31:24>(v7261)
  t415 = extract<23:16>(v7261)
  t416 = extract<15:8>(v7261)
  t417 = extract<63:56>(v7379)
  t418 = extract<55:48>(v7379)
  t419 = extract<47:40>(v7379)
  t420 = extract<39:32>(v7379)
  t421 = extract<31:24>(v7379)
  t422 = extract<23:16>(v7379)
  t423 = extract<15:8>(v7379)
  t424 = extract<63:56>(v7730)
  t425 = extract<55:48>(v7730)
  t426 = extract<47:40>(v7730)
  t427 = extract<39:32>(v7730)
  t428 = extract<31:24>(v7730)
  t429 = extract<23:16>(v7730)
  t430 = extract<15:8>(v7730)
  t431 = extract<63:56>(v8116)
  t432 = extract<55:48>(v8116)
  t433 = extract<47:40>(v8116)
  t434 = extract<39:32>(v8116)
  t435 = extract<31:24>(v8116)
  t436 = extract<23:16>(v8116)
  t437 = extract<15:8>(v8116)
  t438 = extract<63:56>(v8142)
  t439 = extract<55:48>(v8142)
  t440 = extract<47:40>(v8142)
  t441 = extract<39:32>(v8142)
  t442 = extract<31:24>(v8142)
  t443 = extract<23:16>(v8142)
  t444 = extract<15:8>(v8142)
  t445 = extract<63:56>(v8155)
  t446 = extract<55:48>(v8155)
  t447 = extract<47:40>(v8155)
  t448 = extract<39:32>(v8155)
  t449 = extract<31:24>(v8155)
  t450 = extract<23:16>(v8155)
  t451 = extract<15:8>(v8155)
  t452 = extract<63:56>(v8168)
  t453 = extract<55:48>(v8168)
  t454 = extract<47:40>(v8168)
  t455 = extract<39:32>(v8168)
  t456 = extract<31:24>(v8168)
  t457 = extract<23:16>(v8168)
  t458 = extract<15:8>(v8168)
  t459 = extract<63:56>(v8181)
  t460 = extract<55:48>(v8181)
  t461 = extract<47:40>(v8181)
  t462 = extract<39:32>(v8181)
  t463 = extract<31:24>(v8181)
  t464 = extract<23:16>(v8181)
  t465 = extract<15:8>(v8181)
  t466 = extract<63:56>(v7948)
  t467 = extract<55:48>(v7948)
  t468 = extract<47:40>(v7948)
  t469 = extract<39:32>(v7948)
  t470 = extract<31:24>(v7948)
  t471 = extract<23:16>(v7948)
  t472 = extract<15:8>(v7948)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f631e1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414e7411: mov rbp, rsp
    rbp = v2783;

    // 0x1414e741b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414e7426: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1414e7432: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1414e745a: mov r8, rsi
    r8 = v2859;

    // 0x1414e7461: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414e749d: mov r14, rdx
    r14 = v2929;

    // 0x1414e74a0: mov r13, rdx
    r13 = v2929;

    // 0x1414e74a6: mov rdx, r14
    rdx = v2935;

    // 0x1414e74b9: mov rdx, r12
    rdx = v2673;

    // 0x1414e74c0: imul rsi, r12
    rsi = v2955;

    // 0x1414e74d1: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1414e74dc: mov r9, qword ptr [rdx + 0x88]
    r9 = v2058;

    // 0x1414e74ea: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x1414e74f8: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x1414e7503: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x1414e7511: mov rbx, qword ptr [rdx + 0x158]
    rbx = v2059;

    // 0x1414e7518: mov r10, qword ptr [rdx + 0x170]
    r10 = v2049;

    // 0x1414e751f: mov rcx, qword ptr [rdx + 0x198]
    rcx = v2729;

    // 0x1414e7548: mov rcx, r14
    rcx = v2935;

    // 0x1414e755b: imul rdx, r12
    rdx = v3114;

    // 0x1414e7587: mov rcx, r14
    rcx = v2935;

    // 0x1414e75a7: mov r11, rdi
    r11 = v2874;

    // 0x1414e75d5: imul rdx, r12
    rdx = v3187;

    // 0x1414e75ed: mov rcx, r13
    rcx = v2933;

    // 0x1414e7600: imul r13, r12
    r13 = v3300;

    // 0x1414e7607: lea r9d, [r10 + 0x30]
    r9 = t1;

    // 0x1414e7610: and r9d, eax
    r9 = t2;

    // 0x1414e7613: mov rax, r10
    rax = v3065;

    // 0x1414e7616: shr rax, 0x19
    rax = t3;

    // 0x1414e7620: setb dl
    rdx = t4;

    // 0x1414e7623: lea esi, [rdx + rax]
    rsi = t5;

    // 0x1414e7626: mov rcx, rsi
    rcx = v3360;

    // 0x1414e7629: shl rcx, 0x19
    rcx = t6;

    // 0x1414e762d: or r9, rcx
    r9 = t7;

    // 0x1414e7630: mov r8, r10
    r8 = v3065;

    // 0x1414e7637: shr r8, 0x32
    r8 = t8;

    // 0x1414e7643: sete dil
    rdi = t9;

    // 0x1414e7647: and edi, edx
    rdi = t10;

    // 0x1414e7649: add edi, r8d
    rdi = t11;

    // 0x1414e764c: shl rdi, 0x32
    rdi = t12;

    // 0x1414e765a: and r9, rdx
    r9 = t13;

    // 0x1414e765d: or r9, rdi
    r9 = t14;

    // 0x1414e7668: mov rdx, rcx
    rdx = v3465;

    // 0x1414e766b: sub rdx, r9
    rdx = t15;

    // 0x1414e766e: imul rdx, r12
    rdx = v3469;

    // 0x1414e76b3: mov rdi, rsi
    rdi = v3558;

    // 0x1414e76ba: mov r9, r11
    r9 = v3205;

    // 0x1414e76dd: imul rdx, rdi
    rdx = v3602;

    // 0x1414e7710: mov rdi, rbx
    rdi = v3063;

    // 0x1414e7713: sub rdi, r11
    rdi = t16;

    // 0x1414e771a: add r11, rdi
    r11 = v3653;

    // 0x1414e771d: lea r15d, [r10 + 0x38]
    r15 = t17;

    // 0x1414e7726: and r15d, ecx
    r15 = t18;

    // 0x1414e772f: setb sil
    rsi = t19;

    // 0x1414e7733: add eax, esi
    rax = t20;

    // 0x1414e7735: mov rbx, rax
    rbx = v3708;

    // 0x1414e7738: shl rbx, 0x19
    rbx = t21;

    // 0x1414e773c: or r15, rbx
    r15 = t22;

    // 0x1414e7746: sete bl
    rbx = t23;

    // 0x1414e7749: and ebx, esi
    rbx = t24;

    // 0x1414e774b: add ebx, r8d
    rbx = t25;

    // 0x1414e774e: shl rbx, 0x32
    rbx = t26;

    // 0x1414e775c: and r15, rax
    r15 = t27;

    // 0x1414e775f: mov rax, r11
    rax = v3669;

    // 0x1414e7762: sub r15, r11
    r15 = t28;

    // 0x1414e7765: add r15, rbx
    r15 = t29;

    // 0x1414e7768: add rdi, rdx
    rdi = v3610;

    // 0x1414e776b: mov r11, qword ptr [rbp - 0x18]
    r11 = v2893;

    // 0x1414e7773: add rax, r15
    rax = v3781;

    // 0x1414e777a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3050;

    // 0x1414e7781: mov rcx, r8
    rcx = v3832;

    // 0x1414e7792: mov rax, rcx
    rax = v3836;

    // 0x1414e7798: mov rsi, rax
    rsi = v3847;

    // 0x1414e779b: add rdi, r15
    rdi = v3799;

    // 0x1414e77b8: mov rax, r8
    rax = v3832;

    // 0x1414e77cb: add rax, rsi
    rax = v3852;

    // 0x1414e77da: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3218;

    // 0x1414e77ef: lea r15, [rax + rsi]
    r15 = v3935;

    // 0x1414e7800: add rsi, rsi
    rsi = v3941;

    // 0x1414e7803: mov rbx, r15
    rbx = v3937;

    // 0x1414e7806: sub r15, rsi
    r15 = v3937;

    // 0x1414e7809: mov rsi, rax
    rsi = v3904;

    // 0x1414e7815: mov rsi, rax
    rsi = v3904;

    // 0x1414e784c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2831;

    // 0x1414e7856: mov rsi, rdx
    rsi = v4073;

    // 0x1414e7874: mov rax, rcx
    rax = v4114;

    // 0x1414e7877: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3640;

    // 0x1414e788f: sub rcx, rax
    rcx = v4150;

    // 0x1414e789f: add rax, rsi
    rax = v4099;

    // 0x1414e78a2: mov r13, r11
    r13 = v3807;

    // 0x1414e78a9: add r10, rax
    r10 = v4176;

    // 0x1414e78c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3024;

    // 0x1414e78d0: mov rcx, r15
    rcx = v4225;

    // 0x1414e78ee: sub rbx, rsi
    rbx = v4252;

    // 0x1414e7902: add r11, rsi
    r11 = v4239;

    // 0x1414e790f: mov rax, r8
    rax = v4082;

    // 0x1414e7932: mov r9, rax
    r9 = v4292;

    // 0x1414e793c: sub rsi, r8
    rsi = v4330;

    // 0x1414e7950: add rax, r8
    rax = v4338;

    // 0x1414e7970: imul rcx, r12
    rcx = v4391;

    // 0x1414e799c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3063;

    // 0x1414e79a3: mov r14, r12
    r14 = v4441;

    // 0x1414e79a6: xor r14, rbx
    r14 = t30;

    // 0x1414e79a9: imul r14, rbx
    r14 = t31;

    // 0x1414e79ad: mov rcx, r14
    rcx = v4452;

    // 0x1414e79b0: shr rcx, 0x3c
    rcx = t32;

    // 0x1414e79b4: mov rsi, r14
    rsi = v4452;

    // 0x1414e79b7: shr rsi, 0x20
    rsi = t33;

    // 0x1414e79bb: shr rsi, cl
    rsi = t34;

    // 0x1414e79d5: xor rsi, r14
    rsi = t35;

    // 0x1414e79d8: imul rsi, rbx
    rsi = t36;

    // 0x1414e79e6: mov r14, r12
    r14 = v4441;

    // 0x1414e79e9: mov r13, r12
    r13 = v4441;

    // 0x1414e79ec: xor r14, rbx
    r14 = t37;

    // 0x1414e79ef: imul r14, rbx
    r14 = t38;

    // 0x1414e79f3: mov rcx, r14
    rcx = v4534;

    // 0x1414e79f6: shr rcx, 0x3c
    rcx = t39;

    // 0x1414e79fa: mov r8, r14
    r8 = v4534;

    // 0x1414e79fd: shr r8, 0x20
    r8 = t40;

    // 0x1414e7a01: shr r8, cl
    r8 = t41;

    // 0x1414e7a04: xor r8, r14
    r8 = t42;

    // 0x1414e7a07: imul r8, rbx
    r8 = t43;

    // 0x1414e7a0b: xor rsi, r8
    rsi = t44;

    // 0x1414e7a18: xor r12, r15
    r12 = t45;

    // 0x1414e7a1b: imul r12, r15
    r12 = t46;

    // 0x1414e7a1f: mov rcx, r12
    rcx = v4590;

    // 0x1414e7a22: shr rcx, 0x3c
    rcx = t47;

    // 0x1414e7a26: mov rbx, r12
    rbx = v4590;

    // 0x1414e7a29: shr rbx, 0x20
    rbx = t48;

    // 0x1414e7a2d: shr rbx, cl
    rbx = t49;

    // 0x1414e7a3a: add r14, rsi
    r14 = t50;

    // 0x1414e7a3d: xor rbx, r12
    rbx = t51;

    // 0x1414e7a40: imul rbx, r15
    rbx = t52;

    // 0x1414e7a44: xor rbx, r8
    rbx = t53;

    // 0x1414e7a51: mov r15, r13
    r15 = v4525;

    // 0x1414e7a54: xor r15, rsi
    r15 = t54;

    // 0x1414e7a57: imul r15, rsi
    r15 = t55;

    // 0x1414e7a5b: mov rcx, r15
    rcx = v4658;

    // 0x1414e7a5e: shr rcx, 0x3c
    rcx = t56;

    // 0x1414e7a62: mov r12, r15
    r12 = v4658;

    // 0x1414e7a65: shr r12, 0x20
    r12 = t57;

    // 0x1414e7a69: shr r12, cl
    r12 = t58;

    // 0x1414e7a76: xor rcx, rbx
    rcx = t59;

    // 0x1414e7a79: xor r12, r15
    r12 = t60;

    // 0x1414e7a7c: imul r12, rsi
    r12 = t61;

    // 0x1414e7a80: xor r12, r8
    r12 = t62;

    // 0x1414e7a8d: xor r15, r12
    r15 = t63;

    // 0x1414e7a90: mov rsi, r11
    rsi = v4282;

    // 0x1414e7a93: lea rdx, [r11 + rbp]
    rdx = v2795;

    // 0x1414e7aa2: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2859;

    // 0x1414e7aaa: lea r9, [rax + rbp]
    r9 = v2795;

    // 0x1414e7ac9: or r15, rcx
    r15 = t64;

    // 0x1414e7acc: sete bl
    rbx = t65;

    // 0x1414e7ad9: mov r12, r13
    r12 = v4525;

    // 0x1414e7adc: xor r12, r15
    r12 = t66;

    // 0x1414e7adf: imul r12, r15
    r12 = t67;

    // 0x1414e7ae3: mov rcx, r12
    rcx = v4831;

    // 0x1414e7ae6: shr rcx, 0x3c
    rcx = t68;

    // 0x1414e7aea: mov r13, r12
    r13 = v4831;

    // 0x1414e7aed: shr r13, 0x20
    r13 = t69;

    // 0x1414e7af1: shr r13, cl
    r13 = t70;

    // 0x1414e7af4: mov rax, qword ptr [rbp - 0x20]
    rax = v3447;

    // 0x1414e7af8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3477;

    // 0x1414e7b02: mov rax, qword ptr [rbp - 0x50]
    rax = v3813;

    // 0x1414e7b0a: xor r13, r12
    r13 = t71;

    // 0x1414e7b0d: imul r13, r15
    r13 = t72;

    // 0x1414e7b11: xor r13, r8
    r13 = t73;

    // 0x1414e7b23: sete dl
    rdx = t74;

    // 0x1414e7b26: and edx, ebx
    rdx = t75;

    // 0x1414e7b28: imul rdx, r14
    rdx = t76;

    // 0x1414e7b36: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3050;

    // 0x1414e7b3d: mov r9, rbx
    r9 = v4937;

    // 0x1414e7b40: xor r9, r8
    r9 = v4935;

    // 0x1414e7b47: mov rcx, r9
    rcx = v4948;

    // 0x1414e7b4e: mov rdi, r9
    rdi = v4948;

    // 0x1414e7b65: mov r11, rbx
    r11 = v4937;

    // 0x1414e7b68: xor r11, r10
    r11 = v4984;

    // 0x1414e7b6f: mov rcx, r11
    rcx = v4995;

    // 0x1414e7b76: mov r9, r11
    r9 = v4995;

    // 0x1414e7b98: mov r10, rbx
    r10 = v4937;

    // 0x1414e7b9b: mov rax, rbx
    rax = v4937;

    // 0x1414e7b9e: xor r10, r8
    r10 = v5046;

    // 0x1414e7ba5: mov rcx, r10
    rcx = v5059;

    // 0x1414e7bac: mov r11, r10
    r11 = v5059;

    // 0x1414e7bda: mov r13, qword ptr [rbp - 0x40]
    r13 = v2831;

    // 0x1414e7be1: mov r15, qword ptr [rbp - 0x28]
    r15 = v3558;

    // 0x1414e7bf6: sub r8, rdx
    r8 = t77;

    // 0x1414e7bf9: imul r8, r10
    r8 = v5150;

    // 0x1414e7c0d: mov r10, rax
    r10 = v5050;

    // 0x1414e7c10: mov r14, rax
    r14 = v5050;

    // 0x1414e7c13: xor r10, r9
    r10 = v5171;

    // 0x1414e7c1a: mov rcx, r10
    rcx = v5184;

    // 0x1414e7c21: mov r11, r10
    r11 = v5184;

    // 0x1414e7c48: mov rax, qword ptr [rbp - 0x48]
    rax = v4727;

    // 0x1414e7c5e: mov rsi, r14
    rsi = v5175;

    // 0x1414e7c61: xor rsi, rax
    rsi = v5261;

    // 0x1414e7c68: mov rcx, rsi
    rcx = v5272;

    // 0x1414e7c6f: mov r10, rsi
    r10 = v5272;

    // 0x1414e7c95: add r8, rdx
    r8 = t78;

    // 0x1414e7c98: mov rax, r10
    rax = v5332;

    // 0x1414e7c9b: sub rax, r8
    rax = t79;

    // 0x1414e7ca8: add r12, rax
    r12 = t80;

    // 0x1414e7caf: add r12, r8
    r12 = v5350;

    // 0x1414e7cbc: mov rdi, r11
    rdi = v5257;

    // 0x1414e7cc6: mov rcx, rdi
    rcx = v5401;

    // 0x1414e7ccd: mov rdx, rdi
    rdx = v5401;

    // 0x1414e7ce1: mov r9, r11
    r9 = v5257;

    // 0x1414e7ceb: mov rcx, r9
    rcx = v5441;

    // 0x1414e7cf2: mov rax, r9
    rax = v5441;

    // 0x1414e7d1a: mov r9, rcx
    r9 = v5501;

    // 0x1414e7d2e: mov rsi, r11
    rsi = v5257;

    // 0x1414e7d38: mov rcx, rsi
    rcx = v5532;

    // 0x1414e7d3f: mov rdi, rsi
    rdi = v5532;

    // 0x1414e7d67: mov rdx, r13
    rdx = v5124;

    // 0x1414e7d74: mov rbx, r13
    rbx = v5124;

    // 0x1414e7d77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3640;

    // 0x1414e7d88: sub rdx, r12
    rdx = t81;

    // 0x1414e7d96: mov r8, rdx
    r8 = v5650;

    // 0x1414e7d99: mov rcx, r9
    rcx = v5508;

    // 0x1414e7daf: mov rdi, r11
    rdi = v5257;

    // 0x1414e7dbd: mov rcx, rdi
    rcx = v5696;

    // 0x1414e7dc4: mov r9, rdi
    r9 = v5696;

    // 0x1414e7df1: mov r9, rcx
    r9 = v5770;

    // 0x1414e7dfe: mov rdi, r11
    rdi = v5257;

    // 0x1414e7e08: mov rcx, rdi
    rcx = v5785;

    // 0x1414e7e0f: mov r10, rdi
    r10 = v5785;

    // 0x1414e7e1f: mov r11, r9
    r11 = v5816;

    // 0x1414e7e37: mov rax, r10
    rax = v5847;

    // 0x1414e7e3a: sub rax, r12
    rax = t82;

    // 0x1414e7e3d: mov rdx, r8
    rdx = v5654;

    // 0x1414e7e40: sub rax, r8
    rax = v5867;

    // 0x1414e7e4d: mov r10, qword ptr [rbp - 0x68]
    r10 = v3037;

    // 0x1414e7e51: mov r9, r10
    r9 = v5887;

    // 0x1414e7e54: xor r9, rsi
    r9 = t83;

    // 0x1414e7e57: imul r9, rsi
    r9 = t84;

    // 0x1414e7e5b: mov rcx, r9
    rcx = v5898;

    // 0x1414e7e5e: shr rcx, 0x3c
    rcx = t85;

    // 0x1414e7e62: mov rdi, r9
    rdi = v5898;

    // 0x1414e7e65: shr rdi, 0x20
    rdi = t86;

    // 0x1414e7e69: shr rdi, cl
    rdi = t87;

    // 0x1414e7e76: add r8, rax
    r8 = t88;

    // 0x1414e7e79: xor rdi, r9
    rdi = t89;

    // 0x1414e7e7c: imul rdi, rsi
    rdi = t90;

    // 0x1414e7e8a: mov r9, r10
    r9 = v5887;

    // 0x1414e7e8d: xor r9, rsi
    r9 = t91;

    // 0x1414e7e90: imul r9, rsi
    r9 = t92;

    // 0x1414e7e94: mov rcx, r9
    rcx = v5959;

    // 0x1414e7e97: shr rcx, 0x3c
    rcx = t93;

    // 0x1414e7e9b: mov rax, r9
    rax = v5959;

    // 0x1414e7e9e: shr rax, 0x20
    rax = t94;

    // 0x1414e7ea2: shr rax, cl
    rax = t95;

    // 0x1414e7ea5: xor rax, r9
    rax = t96;

    // 0x1414e7ea8: imul rax, rsi
    rax = t97;

    // 0x1414e7eac: xor rdi, rax
    rdi = t98;

    // 0x1414e7eb9: xor rsi, rdi
    rsi = t99;

    // 0x1414e7ec6: mov r9, r10
    r9 = v5887;

    // 0x1414e7ec9: mov r14, r10
    r14 = v5887;

    // 0x1414e7ecc: xor r9, rdi
    r9 = t100;

    // 0x1414e7ecf: imul r9, rdi
    r9 = t101;

    // 0x1414e7ed3: mov rcx, r9
    rcx = v6028;

    // 0x1414e7ed6: shr rcx, 0x3c
    rcx = t102;

    // 0x1414e7eda: mov r10, r9
    r10 = v6028;

    // 0x1414e7edd: shr r10, 0x20
    r10 = t103;

    // 0x1414e7ee1: shr r10, cl
    r10 = t104;

    // 0x1414e7ee4: xor r10, r9
    r10 = t105;

    // 0x1414e7ee7: imul r10, rdi
    r10 = t106;

    // 0x1414e7eeb: xor r10, rax
    r10 = t107;

    // 0x1414e7ef8: xor rcx, r10
    rcx = t108;

    // 0x1414e7efb: mov r10, rcx
    r10 = v6077;

    // 0x1414e7f04: mov r11, qword ptr [rbp - 0x18]
    r11 = v2893;

    // 0x1414e7f17: lea r9, [r12 + rdi]
    r9 = v5382;

    // 0x1414e7f25: sub rdi, r9
    rdi = t109;

    // 0x1414e7f33: or r10, rsi
    r10 = t110;

    // 0x1414e7f3d: sete bl
    rbx = t111;

    // 0x1414e7f4a: mov r10, r14
    r10 = v6019;

    // 0x1414e7f4d: mov r15, r14
    r15 = v6019;

    // 0x1414e7f50: xor r10, rsi
    r10 = t112;

    // 0x1414e7f53: imul r10, rsi
    r10 = t113;

    // 0x1414e7f57: mov rcx, r10
    rcx = v6187;

    // 0x1414e7f5a: shr rcx, 0x3c
    rcx = t114;

    // 0x1414e7f5e: mov r14, r10
    r14 = v6187;

    // 0x1414e7f61: shr r14, 0x20
    r14 = t115;

    // 0x1414e7f65: shr r14, cl
    r14 = t116;

    // 0x1414e7f6b: xor r14, r10
    r14 = t117;

    // 0x1414e7f6e: imul r14, rsi
    r14 = t118;

    // 0x1414e7f72: xor r14, rax
    r14 = t119;

    // 0x1414e7f7f: xor rcx, r14
    rcx = t120;

    // 0x1414e7f8e: sete sil
    rsi = t121;

    // 0x1414e7f97: mov r11, rsi
    r11 = v6267;

    // 0x1414e7fab: mov r10, r15
    r10 = v6178;

    // 0x1414e7fae: xor r10, rsi
    r10 = t122;

    // 0x1414e7fb1: imul r10, rsi
    r10 = t123;

    // 0x1414e7fb5: mov rcx, r10
    rcx = v6298;

    // 0x1414e7fb8: shr rcx, 0x3c
    rcx = t124;

    // 0x1414e7fbc: mov rbx, r10
    rbx = v6298;

    // 0x1414e7fbf: shr rbx, 0x20
    rbx = t125;

    // 0x1414e7fc3: shr rbx, cl
    rbx = t126;

    // 0x1414e7fc6: xor rbx, r10
    rbx = t127;

    // 0x1414e7fc9: imul rbx, rsi
    rbx = t128;

    // 0x1414e7fcd: xor rbx, rax
    rbx = t129;

    // 0x1414e7fd7: mov rcx, rbx
    rcx = v6338;

    // 0x1414e7fda: sub rcx, r12
    rcx = t130;

    // 0x1414e7fdd: sub rcx, rdx
    rcx = v6358;

    // 0x1414e7fe0: sub rcx, r8
    rcx = v6366;

    // 0x1414e7fe3: sub rcx, rdi
    rcx = v6374;

    // 0x1414e7ff0: add rdx, rcx
    rdx = t131;

    // 0x1414e7ffb: add r9, r15
    r9 = v6125;

    // 0x1414e8008: mov rax, qword ptr [rbp - 0x38]
    rax = v3065;

    // 0x1414e800c: mov rbx, rax
    rbx = v6416;

    // 0x1414e800f: xor rbx, rsi
    rbx = t132;

    // 0x1414e8012: imul rbx, rsi
    rbx = t133;

    // 0x1414e8016: mov rcx, rbx
    rcx = v6427;

    // 0x1414e8019: shr rcx, 0x3c
    rcx = t134;

    // 0x1414e801d: mov r14, rbx
    r14 = v6427;

    // 0x1414e8020: shr r14, 0x20
    r14 = t135;

    // 0x1414e8024: shr r14, cl
    r14 = t136;

    // 0x1414e8031: sub r10, r9
    r10 = t137;

    // 0x1414e8034: xor r14, rbx
    r14 = t138;

    // 0x1414e8037: imul r14, rsi
    r14 = t139;

    // 0x1414e8045: mov rbx, rax
    rbx = v6416;

    // 0x1414e8048: xor rbx, rsi
    rbx = t140;

    // 0x1414e804b: imul rbx, rsi
    rbx = t141;

    // 0x1414e804f: mov rcx, rbx
    rcx = v6488;

    // 0x1414e8052: shr rcx, 0x3c
    rcx = t142;

    // 0x1414e8056: mov r9, rbx
    r9 = v6488;

    // 0x1414e8059: shr r9, 0x20
    r9 = t143;

    // 0x1414e805d: shr r9, cl
    r9 = t144;

    // 0x1414e8060: xor r9, rbx
    r9 = t145;

    // 0x1414e8063: imul r9, rsi
    r9 = t146;

    // 0x1414e8067: xor r14, r9
    r14 = t147;

    // 0x1414e8074: mov rbx, rax
    rbx = v6416;

    // 0x1414e8077: xor rbx, rsi
    rbx = t148;

    // 0x1414e807a: imul rbx, rsi
    rbx = t149;

    // 0x1414e807e: mov rcx, rbx
    rcx = v6546;

    // 0x1414e8081: shr rcx, 0x3c
    rcx = t150;

    // 0x1414e8085: mov r13, rbx
    r13 = v6546;

    // 0x1414e8088: shr r13, 0x20
    r13 = t151;

    // 0x1414e808c: shr r13, cl
    r13 = t152;

    // 0x1414e8099: xor rcx, r14
    rcx = t153;

    // 0x1414e809c: xor r13, rbx
    r13 = t154;

    // 0x1414e809f: imul r13, rsi
    r13 = t155;

    // 0x1414e80a3: xor r13, r9
    r13 = t156;

    // 0x1414e80b0: xor rsi, r13
    rsi = t157;

    // 0x1414e80b3: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x1414e80ba: mov r11, qword ptr [rbp - 0x30]
    r11 = v2859;

    // 0x1414e80cc: or rsi, rcx
    rsi = t158;

    // 0x1414e80cf: sete bl
    rbx = t159;

    // 0x1414e80dc: mov r14, rax
    r14 = v6416;

    // 0x1414e80df: xor r14, rsi
    r14 = t160;

    // 0x1414e80e2: imul r14, rsi
    r14 = t161;

    // 0x1414e80e6: mov rcx, r14
    rcx = v6661;

    // 0x1414e80e9: shr rcx, 0x3c
    rcx = t162;

    // 0x1414e80ed: mov r13, r14
    r13 = v6661;

    // 0x1414e80f0: shr r13, 0x20
    r13 = t163;

    // 0x1414e80f4: shr r13, cl
    r13 = t164;

    // 0x1414e80fa: xor r13, r14
    r13 = t165;

    // 0x1414e80fd: imul r13, rsi
    r13 = t166;

    // 0x1414e8101: xor r13, r9
    r13 = t167;

    // 0x1414e8116: sete sil
    rsi = t168;

    // 0x1414e811f: mov r11, rsi
    r11 = v6731;

    // 0x1414e812c: xor rax, rsi
    rax = t169;

    // 0x1414e812f: imul rax, rsi
    rax = t170;

    // 0x1414e8133: mov rcx, rax
    rcx = v6749;

    // 0x1414e8136: shr rcx, 0x3c
    rcx = t171;

    // 0x1414e813a: mov r14, rax
    r14 = v6749;

    // 0x1414e813d: shr r14, 0x20
    r14 = t172;

    // 0x1414e8141: shr r14, cl
    r14 = t173;

    // 0x1414e8144: xor r14, rax
    r14 = t174;

    // 0x1414e8147: imul r14, rsi
    r14 = t175;

    // 0x1414e814b: xor r14, r9
    r14 = t176;

    // 0x1414e8152: mov rcx, r14
    rcx = v6789;

    // 0x1414e8155: sub rcx, r12
    rcx = t177;

    // 0x1414e8158: sub rcx, qword ptr [rbp - 0x78]
    rcx = v6809;

    // 0x1414e815c: sub rcx, r8
    rcx = v6817;

    // 0x1414e815f: sub rcx, rdi
    rcx = v6825;

    // 0x1414e8162: sub rcx, rdx
    rcx = v6833;

    // 0x1414e8165: sub rcx, r10
    rcx = v6841;

    // 0x1414e8172: add rax, rcx
    rax = t178;

    // 0x1414e8175: add r12, qword ptr [rbp - 0xe0]
    r12 = t179;

    // 0x1414e817c: add r12, qword ptr [rbp - 0x80]
    r12 = v6867;

    // 0x1414e8180: add r12, r15
    r12 = v6875;

    // 0x1414e8183: add r12, r10
    r12 = v6883;

    // 0x1414e818a: mov r14, r11
    r14 = v6738;

    // 0x1414e8194: add r12, rax
    r12 = v6891;

    // 0x1414e819e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2818;

    // 0x1414e81a5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3011;

    // 0x1414e81ac: sub rsi, rdi
    rsi = t180;

    // 0x1414e81c2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5637;

    // 0x1414e81c6: or r15, qword ptr [rbp - 0x58]
    r15 = v5816;

    // 0x1414e81ca: mov r8, qword ptr [rbp - 0x50]
    r8 = v5303;

    // 0x1414e81ce: or r12, r8
    r12 = v6976;

    // 0x1414e81d1: mov rcx, r15
    rcx = v6969;

    // 0x1414e81d8: or rcx, r12
    rcx = v6978;

    // 0x1414e81e2: mov rax, rcx
    rax = v6998;

    // 0x1414e81e9: mov r11, qword ptr [rbp - 0x40]
    r11 = v2831;

    // 0x1414e81f6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5257;

    // 0x1414e81fd: sub rdx, rdi
    rdx = t181;

    // 0x1414e8200: sub rdx, rax
    rdx = v7050;

    // 0x1414e8203: mov rcx, rsi
    rcx = v6939;

    // 0x1414e8206: sub rcx, rax
    rcx = v7066;

    // 0x1414e8209: add rax, rdi
    rax = v6937;

    // 0x1414e820c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6267;

    // 0x1414e8213: mov rsi, r13
    rsi = v7084;

    // 0x1414e8216: mov r9, qword ptr [rbp - 0x10]
    r9 = v6137;

    // 0x1414e821a: or rsi, r9
    rsi = v7088;

    // 0x1414e8225: add rax, rdx
    rax = v7076;

    // 0x1414e8228: sub rcx, rdx
    rcx = v7068;

    // 0x1414e822b: or r14, qword ptr [rbp - 0x18]
    r14 = v6624;

    // 0x1414e8233: add rcx, rax
    rcx = v7112;

    // 0x1414e824a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2998;

    // 0x1414e8251: sub rdx, rax
    rdx = t182;

    // 0x1414e825e: add rcx, rdx
    rcx = t183;

    // 0x1414e826c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6243;

    // 0x1414e8273: or r11, qword ptr [rbp - 0xf8]
    r11 = t184;

    // 0x1414e827a: setne bl
    rbx = t185;

    // 0x1414e828a: mov rax, r11
    rax = v7211;

    // 0x1414e828d: or bl, sil
    rbx = t186;

    // 0x1414e8290: and bl, dl
    rbx = t187;

    // 0x1414e8292: movzx r11d, bl
    r11 = t188;

    // 0x1414e829a: or r11, r14
    r11 = v7237;

    // 0x1414e829d: imul rcx, r11
    rcx = t189;

    // 0x1414e82a1: add rax, rcx
    rax = t190;

    // 0x1414e82ab: mov rsi, rdi
    rsi = v6937;

    // 0x1414e82ae: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3067;

    // 0x1414e82b5: sub rsi, rdx
    rsi = t191;

    // 0x1414e82b8: mov rax, qword ptr [rbp - 0x60]
    rax = v5130;

    // 0x1414e82bc: or rax, r8
    rax = v7292;

    // 0x1414e82bf: or rax, r15
    rax = v7294;

    // 0x1414e82c2: imul rax, rsi
    rax = v7284;

    // 0x1414e82c6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3065;

    // 0x1414e82ca: sub rcx, rdx
    rcx = t192;

    // 0x1414e82cd: add rdx, rax
    rdx = t193;

    // 0x1414e82d0: sub rcx, rax
    rcx = t194;

    // 0x1414e82d3: sub rsi, rax
    rsi = t195;

    // 0x1414e82da: add rdx, rcx
    rdx = v7322;

    // 0x1414e82dd: mov rax, rsi
    rax = v7338;

    // 0x1414e82e0: sub rax, rcx
    rax = v7358;

    // 0x1414e82e3: or r14, r13
    r14 = v7084;

    // 0x1414e82ea: add rax, rdx
    rax = v7350;

    // 0x1414e82f4: mov r10, qword ptr [rbp - 0x20]
    r10 = v5257;

    // 0x1414e8302: mov rdx, r10
    rdx = v7398;

    // 0x1414e8330: mov rax, qword ptr [rbp - 0x130]
    rax = v4762;

    // 0x1414e8337: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4789;

    // 0x1414e8356: mov rax, qword ptr [rbp - 0x150]
    rax = v4411;

    // 0x1414e835d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4491;

    // 0x1414e83d2: or r15, rax
    r15 = v7695;

    // 0x1414e83d5: mov rax, qword ptr [rbp - 0x68]
    rax = v3037;

    // 0x1414e83d9: sub rax, r15
    rax = t196;

    // 0x1414e83dc: imul rax, r11
    rax = t197;

    // 0x1414e83e0: add rax, r15
    rax = t198;

    // 0x1414e83e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3050;

    // 0x1414e83ee: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4073;

    // 0x1414e83fc: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4114;

    // 0x1414e8403: sub rdx, r12
    rdx = v7765;

    // 0x1414e8406: mov r15, qword ptr [rbp - 0x28]
    r15 = v6969;

    // 0x1414e840e: add rdx, r12
    rdx = v7761;

    // 0x1414e841b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2831;

    // 0x1414e8422: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2874;

    // 0x1414e8429: sub rcx, rdx
    rcx = v7800;

    // 0x1414e843f: lea rcx, [rdx + rsi]
    rcx = v7751;

    // 0x1414e8443: sub r8, rdx
    r8 = v7753;

    // 0x1414e844b: add rcx, rax
    rcx = v7836;

    // 0x1414e844e: sub r8, rax
    r8 = v7838;

    // 0x1414e8455: add r8, rcx
    r8 = v7850;

    // 0x1414e8458: mov rax, qword ptr [rbp - 0xc0]
    rax = v3063;

    // 0x1414e845f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5257;

    // 0x1414e8463: sub rcx, rax
    rcx = t199;

    // 0x1414e846a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3218;

    // 0x1414e8471: sub r9, rax
    r9 = t200;

    // 0x1414e8474: sub r9, rcx
    r9 = v7896;

    // 0x1414e8477: mov r11, qword ptr [rbp - 0x80]
    r11 = v7090;

    // 0x1414e847f: add r9, rcx
    r9 = v7890;

    // 0x1414e8482: add rax, r9
    rax = v7878;

    // 0x1414e8488: mov r13, qword ptr [rbp - 0x78]
    r13 = v7128;

    // 0x1414e8490: add r9, rax
    r9 = v7926;

    // 0x1414e84a0: mov r14, r10
    r14 = v7791;

    // 0x1414e84a3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3065;

    // 0x1414e84a7: sub rsi, rax
    rsi = t201;

    // 0x1414e84b4: add rsi, rcx
    rsi = t202;

    // 0x1414e84b7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6998;

    // 0x1414e84c2: add rax, rdx
    rax = v7958;

    // 0x1414e84c5: mov r10, rdx
    r10 = v7989;

    // 0x1414e84c8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7478;

    // 0x1414e84cf: mov rdx, rdi
    rdx = v8003;

    // 0x1414e84dc: sub rsi, rdx
    rsi = v7979;

    // 0x1414e84df: sub rsi, r10
    rsi = v8027;

    // 0x1414e84e2: mov rcx, rsi
    rcx = v8035;

    // 0x1414e84e5: add rdx, rax
    rdx = v7993;

    // 0x1414e84f9: add rsi, rcx
    rsi = v8063;

    // 0x1414e84fc: mov rax, qword ptr [rbp - 0x110]
    rax = v5752;

    // 0x1414e8533: mov rax, qword ptr [rbp - 0xe8]
    rax = v6916;

    // 0x1414e853a: lea rax, [rcx + rax - 0x2b46f]
    rax = t203;

    // 0x1414e8546: mov r12, qword ptr [rbp - 0x170]
    r12 = v2963;

    // 0x1414e8551: mov rax, qword ptr [rbp - 0xb0]
    rax = v7139;

    // 0x1414e855d: mov rax, qword ptr [rbp - 0x90]
    rax = v7261;

    // 0x1414e8569: mov rax, qword ptr [rbp - 0xa8]
    rax = v7379;

    // 0x1414e8578: mov rax, qword ptr [rbp - 0x68]
    rax = v7730;

    // 0x1414e85a8: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6267;

    // 0x1414e85b2: imul rsi, rdx
    rsi = v8086;

    // 0x1414e85dd: add rsi, rdi
    rsi = v8275;

    // 0x1414e85f5: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2805;

    // 0x1414e85ff: mov r14, qword ptr [rbp - 0x140]
    r14 = v5332;

    // 0x1414e861a: lea r8, [r14 + rdx]
    r8 = v8343;

    // 0x1414e861e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6338;

    // 0x1414e8625: sub rdi, r8
    rdi = t204;

    // 0x1414e8632: add rsi, rdi
    rsi = t205;

    // 0x1414e8638: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3024;

    // 0x1414e864c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5130;

    // 0x1414e8650: imul rdi, rbx
    rdi = v8407;

    // 0x1414e865e: mov rax, r10
    rax = v8245;

    // 0x1414e8661: mov r8, r9
    r8 = v8423;

    // 0x1414e8664: sub r8, rsi
    r8 = v8437;

    // 0x1414e8679: add r9, qword ptr [rbp - 0x30]
    r9 = t206;

    // 0x1414e867d: sub r9, rsi
    r9 = v8461;

    // 0x1414e8680: sub r9, r10
    r9 = v8469;

    // 0x1414e868d: add r8, r9
    r8 = t207;

    // 0x1414e8698: mov r9, r14
    r9 = v8389;

    // 0x1414e869b: add r9, rdx
    r9 = v8499;

    // 0x1414e869e: add r9, rsi
    r9 = v8501;

    // 0x1414e86a1: add r9, r10
    r9 = v8509;

    // 0x1414e86b1: add rdx, r8
    rdx = v8527;

    // 0x1414e86df: add rsi, rdx
    rsi = v8570;

    // 0x1414e86fb: imul r9, rbx
    r9 = v8599;

    // 0x1414e8708: sub r9, rdx
    r9 = v8607;

    // 0x1414e871c: sub r9, rsi
    r9 = v8617;

    // 0x1414e8731: sub r9, r8
    r9 = v8639;

    // 0x1414e873b: sub r9, rcx
    r9 = v8661;

    // 0x1414e873e: mov r10, r9
    r10 = v8681;

    // 0x1414e8752: add rdi, rdx
    rdi = v8415;

    // 0x1414e8755: add rdi, rsi
    rdi = v8705;

    // 0x1414e8758: add rdi, r8
    rdi = v8713;

    // 0x1414e875b: add rdi, rcx
    rdi = v8721;

    // 0x1414e875e: add rdi, r9
    rdi = v8729;

    // 0x1414e876e: add rcx, qword ptr [rbp - 0x38]
    rcx = t208;

    // 0x1414e8779: pop rbp
    rbp = v2057;

    // 0x14039c588: mov rsp, r12
    rsp = v8129;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8142;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8155;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8168;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8181;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7870;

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
    rdi = v7948;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8067;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039c598: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x1403a6f73: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f631f2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f63200: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141f63215: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1414e7410: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414e741f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x1e;
    *(uint8_t*)0x7fff001fed56 = 0xc5;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x19;
    *(uint8_t*)0x7fff001fed53 = 0x21;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0x9c;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1414e742b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t293;
    *(uint8_t*)0x7fff001fed86 = t294;
    *(uint8_t*)0x7fff001fed85 = t295;
    *(uint8_t*)0x7fff001fed84 = t296;
    *(uint8_t*)0x7fff001fed83 = t297;
    *(uint8_t*)0x7fff001fed82 = t298;
    *(uint8_t*)0x7fff001fed81 = t299;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x1414e7453: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x91ff2db4d588fa7a;

    // 0x1414e745d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2859;

    // 0x1414e7475: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa42bccbb4b4ec880;

    // 0x1414e747c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2893;

    // 0x1414e748a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa42bccbb4b4ec87f;

    // 0x1414e74ca: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2963;

    // 0x1414e74d5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t300;
    *(uint8_t*)0x7fff001fecce = t301;
    *(uint8_t*)0x7fff001feccd = t302;
    *(uint8_t*)0x7fff001feccc = t303;
    *(uint8_t*)0x7fff001feccb = t304;
    *(uint8_t*)0x7fff001fecca = t305;
    *(uint8_t*)0x7fff001fecc9 = t306;
    *(uint64_t*)0x7fff001fecc8 = v2998;

    // 0x1414e74e3: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t307;
    *(uint8_t*)0x7fff001fed8e = t308;
    *(uint8_t*)0x7fff001fed8d = t309;
    *(uint8_t*)0x7fff001fed8c = t310;
    *(uint8_t*)0x7fff001fed8b = t311;
    *(uint8_t*)0x7fff001fed8a = t312;
    *(uint8_t*)0x7fff001fed89 = t313;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x1414e74f1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3024;

    // 0x1414e74ff: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t314;
    *(uint8_t*)0x7fff001fedce = t315;
    *(uint8_t*)0x7fff001fedcd = t316;
    *(uint8_t*)0x7fff001fedcc = t317;
    *(uint8_t*)0x7fff001fedcb = t318;
    *(uint8_t*)0x7fff001fedca = t319;
    *(uint8_t*)0x7fff001fedc9 = t320;
    *(uint64_t*)0x7fff001fedc8 = v3037;

    // 0x1414e750a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3050;

    // 0x1414e7526: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3067;

    // 0x1414e7537: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fedc7 = t307;
    *(uint8_t*)0x7fff001fedc6 = t308;
    *(uint8_t*)0x7fff001fedc5 = t309;
    *(uint8_t*)0x7fff001fedc4 = t310;
    *(uint8_t*)0x7fff001fedc3 = t311;
    *(uint8_t*)0x7fff001fedc2 = t312;
    *(uint8_t*)0x7fff001fedc1 = t313;
    *(uint64_t*)0x7fff001fedc0 = v3011;

    // 0x1414e756f: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fedc7 = t321;
    *(uint8_t*)0x7fff001fedc6 = t322;
    *(uint8_t*)0x7fff001fedc5 = t323;
    *(uint8_t*)0x7fff001fedc4 = t324;
    *(uint8_t*)0x7fff001fedc3 = t325;
    *(uint8_t*)0x7fff001fedc2 = t326;
    *(uint8_t*)0x7fff001fedc1 = t327;
    *(uint64_t*)0x7fff001fedc0 = v3063;

    // 0x1414e7573: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t321;
    *(uint8_t*)0x7fff001fed76 = t322;
    *(uint8_t*)0x7fff001fed75 = t323;
    *(uint8_t*)0x7fff001fed74 = t324;
    *(uint8_t*)0x7fff001fed73 = t325;
    *(uint8_t*)0x7fff001fed72 = t326;
    *(uint8_t*)0x7fff001fed71 = t327;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x1414e75aa: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2874;

    // 0x1414e75b4: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x20;
    *(uint8_t*)0x7fff001fed5e = 0xb1;
    *(uint8_t*)0x7fff001fed5d = 0x65;
    *(uint8_t*)0x7fff001fed5c = 0xf7;
    *(uint8_t*)0x7fff001fed5b = 0x11;
    *(uint8_t*)0x7fff001fed5a = 0xbb;
    *(uint8_t*)0x7fff001fed59 = 0xcc;
    *(uint64_t*)0x7fff001fed58 = v3218;

    // 0x1414e75d9: mov qword ptr [rdx + r9], rcx
    *(uint64_t*)0x7fff001fedc0 = v3248;

    // 0x1414e7607: lea r9d, [r10 + 0x30]
    *(bytes<0>*)<sym> = t328;

    // 0x1414e7610: and r9d, eax
    *(bytes<0>*)<sym> = t329;

    // 0x1414e761c: cmp r9d, 0x30
    *(bytes<0>*)<sym> = t330;

    // 0x1414e7623: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t331;

    // 0x1414e7633: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t332;
    *(uint8_t*)0x7fff001fedfe = t333;
    *(uint8_t*)0x7fff001fedfd = t334;
    *(uint8_t*)0x7fff001fedfc = t335;
    *(uint8_t*)0x7fff001fedfb = t336;
    *(uint8_t*)0x7fff001fedfa = t337;
    *(uint8_t*)0x7fff001fedf9 = t338;
    *(uint64_t*)0x7fff001fedf8 = v3065;

    // 0x1414e763d: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t339;

    // 0x1414e7647: and edi, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1414e7649: add edi, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x1414e7660: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t342;
    *(uint8_t*)0x7fff001fee16 = t343;
    *(uint8_t*)0x7fff001fee15 = t344;
    *(uint8_t*)0x7fff001fee14 = t345;
    *(uint8_t*)0x7fff001fee13 = t346;
    *(uint8_t*)0x7fff001fee12 = t347;
    *(uint8_t*)0x7fff001fee11 = t348;
    *(uint64_t*)0x7fff001fee10 = v3447;

    // 0x1414e7672: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v3477;

    // 0x1414e7676: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x5c;
    *(uint8_t*)0x7fff001fedf6 = 0xa3;
    *(uint8_t*)0x7fff001fedf5 = 0x71;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0xd5;
    *(uint8_t*)0x7fff001fedf2 = 0x1c;
    *(uint8_t*)0x7fff001fedf1 = 0xe;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1414e7689: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0xae2bc422;

    // 0x1414e7696: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x179b327595384f53;

    // 0x1414e76ac: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x179b327595384f54;

    // 0x1414e76b6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3558;

    // 0x1414e76eb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xb26dd4113cab4e05;

    // 0x1414e76ee: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414e76fc: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xb26dd4113cab4e06;

    // 0x1414e7708: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3640;

    // 0x1414e771d: lea r15d, [r10 + 0x38]
    *(bytes<0>*)<sym> = t356;

    // 0x1414e7726: and r15d, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x1414e772b: cmp r15d, 0x38
    *(bytes<0>*)<sym> = t358;

    // 0x1414e7733: add eax, esi
    *(bytes<0>*)<sym> = t359;

    // 0x1414e7741: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t360;

    // 0x1414e7749: and ebx, esi
    *(bytes<0>*)<sym> = t361;

    // 0x1414e774b: add ebx, r8d
    *(bytes<0>*)<sym> = t362;

    // 0x1414e7776: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3813;

    // 0x1414e77e1: mov qword ptr [rbx + r13], rsi
    *(uint64_t*)0x7fff001fedc0 = v3922;

    // 0x1414e7827: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3998;

    // 0x1414e7830: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414e7859: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x89;
    *(uint8_t*)0x7fff001fecde = 0x62;
    *(uint8_t*)0x7fff001fecdd = 0xbf;
    *(uint8_t*)0x7fff001fecdc = 0xaf;
    *(uint8_t*)0x7fff001fecdb = 0x5b;
    *(uint8_t*)0x7fff001fecda = 0xb9;
    *(uint8_t*)0x7fff001fecd9 = 0x7d;
    *(uint64_t*)0x7fff001fecd8 = v4073;

    // 0x1414e786d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x1f;
    *(uint8_t*)0x7fff001fecd6 = 0xb7;
    *(uint8_t*)0x7fff001fecd5 = 0xae;
    *(uint8_t*)0x7fff001fecd4 = 0x5d;
    *(uint8_t*)0x7fff001fecd3 = 0xb7;
    *(uint8_t*)0x7fff001fecd2 = 0x15;
    *(uint8_t*)0x7fff001fecd1 = 0x56;
    *(uint64_t*)0x7fff001fecd0 = v4114;

    // 0x1414e797e: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x1d;
    *(uint8_t*)0x7fff001fece6 = 0x36;
    *(uint8_t*)0x7fff001fece5 = 0xa5;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0xbf;
    *(uint8_t*)0x7fff001fece2 = 0x49;
    *(uint8_t*)0x7fff001fece1 = 0x98;
    *(uint64_t*)0x7fff001fece0 = v4411;

    // 0x1414e79ce: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xb0;
    *(uint8_t*)0x7fff001feced = 0x9e;
    *(uint8_t*)0x7fff001fecec = 0x9;
    *(uint8_t*)0x7fff001feceb = 0x31;
    *(uint8_t*)0x7fff001fecea = 0xa9;
    *(uint8_t*)0x7fff001fece9 = 0x13;
    *(uint64_t*)0x7fff001fece8 = v4491;

    // 0x1414e7a9b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v4727;

    // 0x1414e7ab2: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v4762;

    // 0x1414e7ac0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4789;

    // 0x1414e7aff: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fedc0 = 0xae2bc422;

    // 0x1414e7b06: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x89;
    *(uint8_t*)0x7fff001ff00e = 0x62;
    *(uint8_t*)0x7fff001ff00d = 0xbf;
    *(uint8_t*)0x7fff001ff00c = 0xaf;
    *(uint8_t*)0x7fff001ff00b = 0x5b;
    *(uint8_t*)0x7fff001ff00a = 0xb9;
    *(uint8_t*)0x7fff001ff009 = 0x7d;
    *(uint64_t*)0x7fff001ff008 = v4190;

    // 0x1414e7b20: cmp r13, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x1414e7b26: and edx, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x1414e7be8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5130;

    // 0x1414e7c45: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2c5603bc50a34c7d;

    // 0x1414e7c80: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5303;

    // 0x1414e7c8e: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x86;
    *(uint8_t*)0x7fff001fecf6 = 0xe4;
    *(uint8_t*)0x7fff001fecf5 = 0x76;
    *(uint8_t*)0x7fff001fecf4 = 0x53;
    *(uint8_t*)0x7fff001fecf3 = 0x1e;
    *(uint8_t*)0x7fff001fecf2 = 0xf4;
    *(uint8_t*)0x7fff001fecf1 = 0x47;
    *(uint64_t*)0x7fff001fecf0 = v5332;

    // 0x1414e7d1d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x2;
    *(uint8_t*)0x7fff001fed16 = 0xd4;
    *(uint8_t*)0x7fff001fed15 = 0x86;
    *(uint8_t*)0x7fff001fed14 = 0xc3;
    *(uint8_t*)0x7fff001fed13 = 0x8a;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v5501;

    // 0x1414e7d60: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xb5;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0x7d;
    *(uint8_t*)0x7fff001fed1c = 0x4f;
    *(uint8_t*)0x7fff001fed1b = 0xc0;
    *(uint8_t*)0x7fff001fed1a = 0xee;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v5581;

    // 0x1414e7d8e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5637;

    // 0x1414e7db2: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x20;
    *(uint8_t*)0x7fff001fee16 = 0xb1;
    *(uint8_t*)0x7fff001fee15 = 0x65;
    *(uint8_t*)0x7fff001fee14 = 0xf7;
    *(uint8_t*)0x7fff001fee13 = 0xae;
    *(uint8_t*)0x7fff001fee12 = 0x2b;
    *(uint8_t*)0x7fff001fee11 = 0xc4;
    *(uint64_t*)0x7fff001fee10 = v5257;

    // 0x1414e7de7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x16;
    *(uint8_t*)0x7fff001fed26 = 0xc4;
    *(uint8_t*)0x7fff001fed25 = 0x55;
    *(uint8_t*)0x7fff001fed24 = 0x76;
    *(uint8_t*)0x7fff001fed23 = 0x5c;
    *(uint8_t*)0x7fff001fed22 = 0xf4;
    *(uint8_t*)0x7fff001fed21 = 0xd8;
    *(uint64_t*)0x7fff001fed20 = v5752;

    // 0x1414e7e22: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5816;

    // 0x1414e7e30: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x25;
    *(uint8_t*)0x7fff001fecfe = 0xae;
    *(uint8_t*)0x7fff001fecfd = 0x8a;
    *(uint8_t*)0x7fff001fecfc = 0xa8;
    *(uint8_t*)0x7fff001fecfb = 0xbb;
    *(uint8_t*)0x7fff001fecfa = 0xc1;
    *(uint8_t*)0x7fff001fecf9 = 0xd3;
    *(uint64_t*)0x7fff001fecf8 = v5847;

    // 0x1414e7f0f: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6101;

    // 0x1414e7f13: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5875;

    // 0x1414e7f2b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6137;

    // 0x1414e7f36: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t365;
    *(uint8_t*)0x7fff001fed3e = t366;
    *(uint8_t*)0x7fff001fed3d = t367;
    *(uint8_t*)0x7fff001fed3c = t368;
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint64_t*)0x7fff001fed38 = v6154;

    // 0x1414e7f82: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v6243;

    // 0x1414e7f9a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6267;

    // 0x1414e7fd0: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t379;
    *(uint8_t*)0x7fff001fed2e = t380;
    *(uint8_t*)0x7fff001fed2d = t381;
    *(uint8_t*)0x7fff001fed2c = t382;
    *(uint8_t*)0x7fff001fed2b = t383;
    *(uint8_t*)0x7fff001fed2a = t384;
    *(uint8_t*)0x7fff001fed29 = t385;
    *(uint64_t*)0x7fff001fed28 = v6338;

    // 0x1414e80c4: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6624;

    // 0x1414e810e: cmp r13, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1414e814e: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t387;
    *(uint8_t*)0x7fff001fee06 = t388;
    *(uint8_t*)0x7fff001fee05 = t389;
    *(uint8_t*)0x7fff001fee04 = t390;
    *(uint8_t*)0x7fff001fee03 = t391;
    *(uint8_t*)0x7fff001fee02 = t392;
    *(uint8_t*)0x7fff001fee01 = t393;
    *(uint64_t*)0x7fff001fee00 = v6789;

    // 0x1414e818d: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6738;

    // 0x1414e8197: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v6916;

    // 0x1414e81d4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6969;

    // 0x1414e81db: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6998;

    // 0x1414e821d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7090;

    // 0x1414e8236: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t401;
    *(uint8_t*)0x7fff001fed86 = t402;
    *(uint8_t*)0x7fff001fed85 = t403;
    *(uint8_t*)0x7fff001fed84 = t404;
    *(uint8_t*)0x7fff001fed83 = t405;
    *(uint8_t*)0x7fff001fed82 = t406;
    *(uint8_t*)0x7fff001fed81 = t407;
    *(uint64_t*)0x7fff001fed80 = v7139;

    // 0x1414e8292: movzx r11d, bl
    *(bytes<0>*)<sym> = t408;
    *(bytes<0>*)<sym> = t409;

    // 0x1414e8296: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7128;

    // 0x1414e82a4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v7261;

    // 0x1414e82ed: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v7379;

    // 0x1414e831e: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfe2bc422;

    // 0x1414e832d: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414e8342: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x20;
    *(uint8_t*)0x7fff001fed9e = 0xb1;
    *(uint8_t*)0x7fff001fed9d = 0x65;
    *(uint8_t*)0x7fff001fed9c = 0xf7;
    *(uint8_t*)0x7fff001fed9b = 0xae;
    *(uint8_t*)0x7fff001fed9a = 0x2b;
    *(uint8_t*)0x7fff001fed99 = 0xc4;
    *(uint64_t*)0x7fff001fed98 = v7478;

    // 0x1414e8364: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x9f;
    *(uint8_t*)0x7fff001fedc6 = 0xb0;
    *(uint8_t*)0x7fff001fedc5 = 0x9e;
    *(uint8_t*)0x7fff001fedc4 = 0x9;
    *(uint8_t*)0x7fff001fedc3 = 0x31;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x13;
    *(uint64_t*)0x7fff001fedc0 = v7497;

    // 0x1414e838e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xb2fbd8;

    // 0x1414e839c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xb2fbd8;

    // 0x1414e83aa: test esi, 0x1800001
    *(bytes<0>*)<sym> = 0x1000000;

    // 0x1414e83b7: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xff000000;

    // 0x1414e83e3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t424;
    *(uint8_t*)0x7fff001fedce = t425;
    *(uint8_t*)0x7fff001fedcd = t426;
    *(uint8_t*)0x7fff001fedcc = t427;
    *(uint8_t*)0x7fff001fedcb = t428;
    *(uint8_t*)0x7fff001fedca = t429;
    *(uint8_t*)0x7fff001fedc9 = t430;
    *(uint64_t*)0x7fff001fedc8 = v7730;

    // 0x1414e8542: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t431;
    *(uint8_t*)0x7fff001fedfe = t432;
    *(uint8_t*)0x7fff001fedfd = t433;
    *(uint8_t*)0x7fff001fedfc = t434;
    *(uint8_t*)0x7fff001fedfb = t435;
    *(uint8_t*)0x7fff001fedfa = t436;
    *(uint8_t*)0x7fff001fedf9 = t437;
    *(uint64_t*)0x7fff001fedf8 = v8116;

    // 0x1414e854d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t431;
    *(uint8_t*)0x7fff001fee46 = t432;
    *(uint8_t*)0x7fff001fee45 = t433;
    *(uint8_t*)0x7fff001fee44 = t434;
    *(uint8_t*)0x7fff001fee43 = t435;
    *(uint8_t*)0x7fff001fee42 = t436;
    *(uint8_t*)0x7fff001fee41 = t437;
    *(uint64_t*)0x7fff001fee40 = v8116;

    // 0x1414e8558: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v8142;

    // 0x1414e8564: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v8155;

    // 0x1414e8570: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
    *(uint64_t*)0x7fff001feec8 = v8168;

    // 0x1414e857c: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v8181;

    // 0x1414e8584: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x89;
    *(uint8_t*)0x7fff001fef36 = 0x62;
    *(uint8_t*)0x7fff001fef35 = 0xbf;
    *(uint8_t*)0x7fff001fef34 = 0xaf;
    *(uint8_t*)0x7fff001fef33 = 0x5b;
    *(uint8_t*)0x7fff001fef32 = 0xb9;
    *(uint8_t*)0x7fff001fef31 = 0x7d;
    *(uint64_t*)0x7fff001fef30 = v7870;

    // 0x1414e858c: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
    *(uint64_t*)0x7fff001fef98 = v7948;

    // 0x1414e8594: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8067;

    // 0x1414e85e0: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0x9b;
    *(uint8_t*)0x7fff001fefdd = 0x84;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x43;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0x19;
    *(uint64_t*)0x7fff001fefd8 = v8305;

    // 0x1414e86b4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x16;
    *(uint8_t*)0x7fff001fefe6 = 0xd4;
    *(uint8_t*)0x7fff001fefe5 = 0x32;
    *(uint8_t*)0x7fff001fefe4 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0x72;
    *(uint8_t*)0x7fff001fefe2 = 0xf1;
    *(uint8_t*)0x7fff001fefe1 = 0x2d;
    *(uint64_t*)0x7fff001fefe0 = v8535;

    // 0x1414e86e2: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x34;
    *(uint64_t*)0x7fff001fefe8 = v8578;

    // 0x14039c58b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x14039c590;

    // 0x14039c598: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x14039c59c;

    // 0x8962bfaf5bb9c1ed: add byte ptr [rax], al
    *(uint8_t*)0x8962bfaf5bb97d89 = 0x4b;
```
