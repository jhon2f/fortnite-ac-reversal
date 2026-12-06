# Devirtualized pseudocode — chain driver_1403e36ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e36ff` |
| seed | `0x6f95ad35d0209ace` |
| insns_emulated | `3541` |
| expected_insns | `955` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f2a22b500fcb7fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 6182 |
| stmts after lifting | 2201 |
| constant-only writes before fold | 1161 |
| constant-only writes after fold  | 1161 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x5310bca9487ad164
   rcx = 0x6ab394c82e4bc4e4
   rdx = 0x6f2a22b500fca47c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x6f2a22b500fcb800
```

## CSE common sub-expressions

```
    t1 = (v3386 ^ v3384)
    t2 = (v3390 * v3384)
    t3 = (v3401 >> 0x3c)
    t4 = (v3410 >> 0x20)
    t5 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
    t6 = (v3419 ^ v3397)
    t7 = (v3435 ^ v3433)
    t8 = (v3437 * v3433)
    t9 = (v3448 >> 0x3c)
   t10 = (v3457 >> 0x20)
   t11 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t12 = (v3426 * v3384)
   t13 = (v3466 ^ v3444)
   t14 = (v3477 * v3433)
   t15 = (v3473 ^ v3484)
   t16 = (v3497 ^ v3495)
   t17 = (v3501 * v3495)
   t18 = (v3512 >> 0x3c)
   t19 = (v3521 >> 0x20)
   t20 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t21 = (v3537 ^ v3488)
   t22 = (v3530 ^ v3508)
   t23 = (v3557 * v3495)
   t24 = (v3564 ^ v3484)
   t25 = (v3575 ^ v3568)
   t26 = (v3599 ^ v3597)
   t27 = (v3612 * v3597)
   t28 = (v3623 >> 0x3c)
   t29 = (v3632 >> 0x20)
   t30 = (v3634 >> (zext<64>(extract<7:0>(v3625)) & 0x3f))
   t31 = (v3641 ^ v3619)
   t32 = (v3648 * v3597)
   t33 = (v3655 ^ v3484)
   t34 = (v3666 ^ v3659)
   t35 = (v3739 | v3539)
   t36 = (v3741 | v3675)
   t37 = concat(0x0, ((v3760 == 1) ? 0x1 : 0x0))
   t38 = (v3766 ^ v3764)
   t39 = (v3768 * v3764)
   t40 = (v3779 >> 0x3c)
   t41 = (v3788 >> 0x20)
   t42 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t43 = (v3797 ^ v3775)
   t44 = (v3804 * v3764)
   t45 = (v3811 ^ v3484)
   t46 = (v3838 + v3830)
   t47 = (v4872 ^ v4870)
   t48 = (v4874 * v4870)
   t49 = (v4885 >> 0x3c)
   t50 = (v4894 >> 0x20)
   t51 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t52 = (v4903 ^ v4881)
   t53 = (v4920 * v4870)
   t54 = (v4933 ^ v4931)
   t55 = (v4935 * v4931)
   t56 = (v4946 >> 0x3c)
   t57 = (v4955 >> 0x20)
   t58 = (v4957 >> (zext<64>(extract<7:0>(v4948)) & 0x3f))
   t59 = (v4964 ^ v4942)
   t60 = (v4971 * v4931)
   t61 = (v4927 ^ v4978)
   t62 = (v4991 ^ v4989)
   t63 = (v4993 * v4989)
   t64 = (v5004 >> 0x3c)
   t65 = (v5013 >> 0x20)
   t66 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t67 = (v5029 ^ v4982)
   t68 = (v5022 ^ v5000)
   t69 = (v5038 * v4989)
   t70 = (v5045 ^ v4978)
   t71 = (v5056 ^ v5049)
   t72 = (v5058 | v5031)
   t73 = concat(extract<63:8>(v5115), ((v5120 == 1) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v5115), 0x0)
   t75 = (v5144 ^ v5131)
   t76 = (v5146 * v5131)
   t77 = (v5157 >> 0x3c)
   t78 = (v5166 >> 0x20)
   t79 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t80 = (v5175 ^ v5153)
   t81 = (v5182 * v5131)
   t82 = (v5189 ^ v4978)
   t83 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
   t84 = (v4868 ^ v5236)
   t85 = (v5238 * v5236)
   t86 = (v5249 >> 0x3c)
   t87 = (v5258 >> 0x20)
   t88 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
   t89 = (v5267 ^ v5245)
   t90 = (v5274 * v5236)
   t91 = (v5281 ^ v4978)
   t92 = (v5324 + v5316)
   t93 = zext<?>(v5379)
   t94 = zext<?>(v5382)
   t95 = zext<?>(v5390)
   t96 = zext<?>(v5393)
   t97 = zext<?>(v5401)
   t98 = zext<?>(v5410)
   t99 = zext<?>(v5413)
  t100 = zext<?>(v5421)
  t101 = zext<?>(v5430)
  t102 = zext<?>(v5433)
  t103 = zext<?>(v5442)
  t104 = (v5450 >> 0x1a)
  t105 = zext<?>(v5459)
  t106 = zext<?>(v5462)
  t107 = (v5470 >> 0x19)
  t108 = zext<?>(v5479)
  t109 = concat(0x0, (((~(v5496) & ~(v5500)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5512)
  t111 = zext<?>(v5523)
  t112 = zext<?>(v5532)
  t113 = (v5533 << 0x1a)
  t114 = (v5443 | v5543)
  t115 = zext<?>(v5557)
  t116 = zext<?>(v5565)
  t117 = (v5573 >> 0x34)
  t118 = (v5582 >> 0x33)
  t119 = zext<?>(v5591)
  t120 = zext<?>(v5606)
  t121 = concat(0x0, ((v5613 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5617)
  t123 = concat(0x0, (((~(v5634) & ~(v5638)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5642)
  t125 = zext<?>(v5650)
  t126 = concat(extract<63:16>(v5575), (extract<15:0>(v5575) + zext<?>(v5661)))
  t127 = zext<?>(v5787)
  t128 = (v5796 & v5550)
  t129 = zext<?>(v5805)
  t130 = (v5806 << 0x34)
  t131 = (v5798 | v5814)
  t132 = (v5828 & v5377)
  t133 = (v5830 + v5830)
  t134 = (v5377 + v5845)
  t135 = (v5849 - v5837)
  t136 = (v5859 >> 0x23)
  t137 = (v5377 >> 0x22)
  t138 = zext<?>(v5875)
  t139 = zext<?>(v5883)
  t140 = (v5669 - v5821)
  t141 = (v5925 & v5923)
  t142 = (v5847 & v5923)
  t143 = zext<?>(v5951)
  t144 = (v5851 - 0x1)
  t145 = (v5960 & v5923)
  t146 = concat(0x0, ((v5987 == 0) ? 0x1 : 0x0))
  t147 = zext<?>(v5999)
  t148 = zext<?>(v6025)
  t149 = zext<?>(v6039)
  t150 = zext<?>(v6048)
  t151 = zext<?>(v6077)
  t152 = zext<?>(v6092)
  t153 = (v6093 << 0x23)
  t154 = (v6101 | v6056)
  t155 = (v6115 - v5906)
  t156 = -(v5906)
  t157 = (v6328 - v6330)
  t158 = -(v6344)
  t159 = (v6610 - v6602)
  t160 = (v6650 | v3539)
  t161 = (v6652 | v3577)
  t162 = concat(0x61d020b44dd3bb, ((v6684 == 0) ? 0x1 : 0x0))
  t163 = concat(0x61d020b44dd3bb, (((v6684 == 0) ? 0x1 : 0x0) | 0x1))
  t164 = concat(0x61d020b44dd3bb, ((((v6684 == 0) ? 0x1 : 0x0) | 0x1) & 0x81))
  t165 = zext<?>(v6913)
  t166 = (v6930 - v6108)
  t167 = (v6932 * v6923)
  t168 = (v6940 + v6108)
  t169 = (v7098 - v7105)
  t170 = (v7115 + v7107)
  t171 = (v7131 - v7105)
  t172 = (v7154 + v7146)
  t173 = (v7186 << 0x23)
  t174 = (v7188 + v5934)
  t175 = (v7235 - v7212)
  t176 = (v7237 + v7222)
  t177 = (v7195 >> 0x30)
  t178 = (v7283 - v7268)
  t179 = (v7285 * v6923)
  t180 = (v7293 + v7268)
  t181 = (v7318 - v7316)
  t182 = (v7268 - v7342)
  t183 = -(v7342)
  t184 = (v7178 - v7342)
  t185 = (v7411 + v7222)
  t186 = (v7560 * v6923)
  t187 = (v7879 * v7877)
  t188 = (v7885 >> 0x20)
  t189 = (v7894 >> 0x3c)
  t190 = (v7887 >> (zext<64>(extract<7:0>(v7896)) & 0x3f))
  t191 = (v7903 ^ v7881)
  t192 = (v7910 * v7877)
  t193 = (v7917 ^ v7875)
  t194 = concat(extract<63:8>(v7815), 0x0)
  t195 = (v7932 * v7921)
  t196 = (v7938 ^ v7875)
  t197 = (v7940 ^ v7934)
  t198 = (v7954 * v7921)
  t199 = (v7960 - v7956)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v3539)
  t285 = extract<55:48>(v3539)
  t286 = extract<47:40>(v3539)
  t287 = extract<39:32>(v3539)
  t288 = extract<31:24>(v3539)
  t289 = extract<23:16>(v3539)
  t290 = extract<15:8>(v3539)
  t291 = extract<63:56>(v3577)
  t292 = extract<55:48>(v3577)
  t293 = extract<47:40>(v3577)
  t294 = extract<39:32>(v3577)
  t295 = extract<31:24>(v3577)
  t296 = extract<23:16>(v3577)
  t297 = extract<15:8>(v3577)
  t298 = extract<63:56>(v3499)
  t299 = extract<55:48>(v3499)
  t300 = extract<47:40>(v3499)
  t301 = extract<39:32>(v3499)
  t302 = extract<31:24>(v3499)
  t303 = extract<23:16>(v3499)
  t304 = extract<15:8>(v3499)
  t305 = extract<63:56>(v3668)
  t306 = extract<55:48>(v3668)
  t307 = extract<47:40>(v3668)
  t308 = extract<39:32>(v3668)
  t309 = extract<31:24>(v3668)
  t310 = extract<23:16>(v3668)
  t311 = extract<15:8>(v3668)
  t312 = extract<63:56>(v4868)
  t313 = extract<55:48>(v4868)
  t314 = extract<47:40>(v4868)
  t315 = extract<39:32>(v4868)
  t316 = extract<31:24>(v4868)
  t317 = extract<23:16>(v4868)
  t318 = extract<15:8>(v4868)
  t319 = (v5193 - v5200)
  t320 = extract<31:0>(v5377)
  t321 = (v5379 & 0x3ffffff)
  t322 = (v5390 & 0x12c9353)
  t323 = (v5393 + v5393)
  t324 = extract<31:0>((0x32c9353 + v5377))
  t325 = (v5410 & 0x3ffffff)
  t326 = -(v5401)
  t327 = extract<31:0>((v5377 + v5422))
  t328 = (v5430 + 0x32c9353)
  t329 = (v5433 & 0x3ffffff)
  t330 = extract<31:0>(v5452)
  t331 = (v5459 & 0x3ffffff)
  t332 = (extract<31:0>(v5472) & 0x40fdbd)
  t333 = (v5442 - v5413)
  t334 = (v5413 - v5382)
  t335 = ((extract<31:0>(v5452) + 0x2207ede) + zext<?>(v5506))
  t336 = (v5512 - v5479)
  t337 = (v5523 - extract<31:0>(v5502))
  t338 = (v5532 & 0x3ffffff)
  t339 = (v5512 & 0x3ffffff)
  t340 = (extract<31:0>(v5584) & 0x29d)
  t341 = (v5479 + extract<31:0>(v5502))
  t342 = (extract<31:0>(v5615) & extract<31:0>(v5502))
  t343 = (v5557 - v5565)
  t344 = (extract<31:0>(v5640) | v5617)
  t345 = (v5642 + v5591)
  t346 = (v5565 - v5462)
  t347 = extract<63:56>(v5671)
  t348 = extract<55:48>(v5671)
  t349 = extract<47:40>(v5671)
  t350 = extract<39:32>(v5671)
  t351 = extract<31:24>(v5671)
  t352 = extract<23:16>(v5671)
  t353 = extract<15:8>(v5671)
  t354 = extract<63:56>(v5684)
  t355 = extract<55:48>(v5684)
  t356 = extract<47:40>(v5684)
  t357 = extract<39:32>(v5684)
  t358 = extract<31:24>(v5684)
  t359 = extract<23:16>(v5684)
  t360 = extract<15:8>(v5684)
  t361 = extract<63:56>(v5697)
  t362 = extract<55:48>(v5697)
  t363 = extract<47:40>(v5697)
  t364 = extract<39:32>(v5697)
  t365 = extract<31:24>(v5697)
  t366 = extract<23:16>(v5697)
  t367 = extract<15:8>(v5697)
  t368 = extract<63:56>(v5710)
  t369 = extract<55:48>(v5710)
  t370 = extract<47:40>(v5710)
  t371 = extract<39:32>(v5710)
  t372 = extract<31:24>(v5710)
  t373 = extract<23:16>(v5710)
  t374 = extract<15:8>(v5710)
  t375 = extract<63:56>(v5723)
  t376 = extract<55:48>(v5723)
  t377 = extract<47:40>(v5723)
  t378 = extract<39:32>(v5723)
  t379 = extract<31:24>(v5723)
  t380 = extract<23:16>(v5723)
  t381 = extract<15:8>(v5723)
  t382 = extract<63:56>(v5736)
  t383 = extract<55:48>(v5736)
  t384 = extract<47:40>(v5736)
  t385 = extract<39:32>(v5736)
  t386 = extract<31:24>(v5736)
  t387 = extract<23:16>(v5736)
  t388 = extract<15:8>(v5736)
  t389 = extract<63:56>(v5749)
  t390 = extract<55:48>(v5749)
  t391 = extract<47:40>(v5749)
  t392 = extract<39:32>(v5749)
  t393 = extract<31:24>(v5749)
  t394 = extract<23:16>(v5749)
  t395 = extract<15:8>(v5749)
  t396 = (extract<31:0>(v5779) - v5650)
  t397 = (v5787 + 0x94e)
  t398 = (extract<31:0>(v5868) & 0x164a7797)
  t399 = (extract<31:0>(v5861) - v5875)
  t400 = (v5936 - v5845)
  t401 = (v5883 + zext<?>(v5945))
  t402 = (v5967 - v5923)
  t403 = (v5936 - v5934)
  t404 = (v5951 - zext<?>(v5993))
  t405 = extract<31:0>((0x1b253bcb + v6000))
  t406 = extract<63:56>(v6026)
  t407 = extract<55:48>(v6026)
  t408 = extract<47:40>(v6026)
  t409 = extract<39:32>(v6026)
  t410 = extract<31:24>((0x1b253bcb + v6000))
  t411 = extract<23:16>((0x1b253bcb + v6000))
  t412 = extract<15:8>((0x1b253bcb + v6000))
  t413 = (v5999 + extract<31:0>(v5989))
  t414 = (v6025 | 0x1ff)
  t415 = extract<63:56>(v5934)
  t416 = extract<55:48>(v5934)
  t417 = extract<47:40>(v5934)
  t418 = extract<39:32>(v5934)
  t419 = extract<31:24>(v5934)
  t420 = extract<23:16>(v5934)
  t421 = extract<15:8>(v5934)
  t422 = (v5967 - v5934)
  t423 = (v6039 - (v6048 + zext<?>(v6071)))
  t424 = (v6077 + 0x1b253dca)
  t425 = extract<63:56>(v6294)
  t426 = extract<55:48>(v6294)
  t427 = extract<47:40>(v6294)
  t428 = extract<39:32>(v6294)
  t429 = extract<31:24>(v6294)
  t430 = extract<23:16>(v6294)
  t431 = extract<15:8>(v6294)
  t432 = extract<63:56>(v6642)
  t433 = extract<55:48>(v6642)
  t434 = extract<47:40>(v6642)
  t435 = extract<39:32>(v6642)
  t436 = extract<31:24>(v6642)
  t437 = extract<23:16>(v6642)
  t438 = extract<15:8>(v6642)
  t439 = ((((v6684 == 0) ? 0x1 : 0x0) | 0x1) & 0x81)
  t440 = zext<?>(v6912)
  t441 = extract<63:56>(v6944)
  t442 = extract<55:48>(v6944)
  t443 = extract<47:40>(v6944)
  t444 = extract<39:32>(v6944)
  t445 = extract<31:24>(v6944)
  t446 = extract<23:16>(v6944)
  t447 = extract<15:8>(v6944)
  t448 = extract<63:56>(v7042)
  t449 = extract<55:48>(v7042)
  t450 = extract<47:40>(v7042)
  t451 = extract<39:32>(v7042)
  t452 = extract<31:24>(v7042)
  t453 = extract<23:16>(v7042)
  t454 = extract<15:8>(v7042)
  t455 = extract<63:56>(v7297)
  t456 = extract<55:48>(v7297)
  t457 = extract<47:40>(v7297)
  t458 = extract<39:32>(v7297)
  t459 = extract<31:24>(v7297)
  t460 = extract<23:16>(v7297)
  t461 = extract<15:8>(v7297)
  t462 = extract<63:56>(v7342)
  t463 = extract<55:48>(v7342)
  t464 = extract<47:40>(v7342)
  t465 = extract<39:32>(v7342)
  t466 = extract<31:24>(v7342)
  t467 = extract<23:16>(v7342)
  t468 = extract<15:8>(v7342)
  t469 = extract<63:56>(v7504)
  t470 = extract<55:48>(v7504)
  t471 = extract<47:40>(v7504)
  t472 = extract<39:32>(v7504)
  t473 = extract<31:24>(v7504)
  t474 = extract<23:16>(v7504)
  t475 = extract<15:8>(v7504)
  t476 = extract<63:56>(v7539)
  t477 = extract<55:48>(v7539)
  t478 = extract<47:40>(v7539)
  t479 = extract<39:32>(v7539)
  t480 = extract<31:24>(v7539)
  t481 = extract<23:16>(v7539)
  t482 = extract<15:8>(v7539)
  t483 = extract<63:56>(v7572)
  t484 = extract<55:48>(v7572)
  t485 = extract<47:40>(v7572)
  t486 = extract<39:32>(v7572)
  t487 = extract<31:24>(v7572)
  t488 = extract<23:16>(v7572)
  t489 = extract<15:8>(v7572)
  t490 = extract<63:56>(v7591)
  t491 = extract<55:48>(v7591)
  t492 = extract<47:40>(v7591)
  t493 = extract<39:32>(v7591)
  t494 = extract<31:24>(v7591)
  t495 = extract<23:16>(v7591)
  t496 = extract<15:8>(v7591)
  t497 = extract<63:56>(v7630)
  t498 = extract<55:48>(v7630)
  t499 = extract<47:40>(v7630)
  t500 = extract<39:32>(v7630)
  t501 = extract<31:24>(v7630)
  t502 = extract<23:16>(v7630)
  t503 = extract<15:8>(v7630)
  t504 = extract<63:56>(v7785)
  t505 = extract<55:48>(v7785)
  t506 = extract<47:40>(v7785)
  t507 = extract<39:32>(v7785)
  t508 = extract<31:24>(v7785)
  t509 = extract<23:16>(v7785)
  t510 = extract<15:8>(v7785)
  t511 = extract<63:56>(v7815)
  t512 = extract<55:48>(v7815)
  t513 = extract<47:40>(v7815)
  t514 = extract<39:32>(v7815)
  t515 = extract<31:24>(v7815)
  t516 = extract<23:16>(v7815)
  t517 = extract<15:8>(v7815)
  t518 = extract<7:0>(v7956)
  t519 = (0x2 * extract<7:0>(v7956))
  t520 = (0x3 * extract<7:0>(v7956))
  t521 = (0x4 * extract<7:0>(v7956))
  t522 = (0x5 * extract<7:0>(v7956))
  t523 = (0x6 * extract<7:0>(v7956))
  t524 = (0x7 * extract<7:0>(v7956))
  t525 = (0x8 * extract<7:0>(v7956))
  t526 = (0x9 * extract<7:0>(v7956))
  t527 = (0xa * extract<7:0>(v7956))
  t528 = (0xb * extract<7:0>(v7956))
  t529 = (0xc * extract<7:0>(v7956))
  t530 = (0xd * extract<7:0>(v7956))
  t531 = (0xe * extract<7:0>(v7956))
  t532 = (0xf * extract<7:0>(v7956))
  t533 = (0x10 * extract<7:0>(v7956))
  t534 = (0x11 * extract<7:0>(v7956))
  t535 = (0x12 * extract<7:0>(v7956))
  t536 = (0x13 * extract<7:0>(v7956))
  t537 = (0x14 * extract<7:0>(v7956))
  t538 = (0x15 * extract<7:0>(v7956))
  t539 = (0x16 * extract<7:0>(v7956))
  t540 = (0x17 * extract<7:0>(v7956))
  t541 = (0x18 * extract<7:0>(v7956))
  t542 = (0x19 * extract<7:0>(v7956))
  t543 = (0x1a * extract<7:0>(v7956))
  t544 = (0x1b * extract<7:0>(v7956))
  t545 = (0x1c * extract<7:0>(v7956))
  t546 = (0x1d * extract<7:0>(v7956))
  t547 = (0x1e * extract<7:0>(v7956))
  t548 = (0x1f * extract<7:0>(v7956))
  t549 = (0x20 * extract<7:0>(v7956))
  t550 = (0x21 * extract<7:0>(v7956))
  t551 = (0x22 * extract<7:0>(v7956))
  t552 = (0x23 * extract<7:0>(v7956))
  t553 = (0x24 * extract<7:0>(v7956))
  t554 = (0x25 * extract<7:0>(v7956))
  t555 = (0x26 * extract<7:0>(v7956))
  t556 = (0x27 * extract<7:0>(v7956))
  t557 = (0x28 * extract<7:0>(v7956))
  t558 = (0x29 * extract<7:0>(v7956))
  t559 = (0x2a * extract<7:0>(v7956))
  t560 = (0x2b * extract<7:0>(v7956))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017bf17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140caa31f: mov rbp, rsp
    rbp = v2770;

    // 0x140caa329: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140caa338: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140caa340: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140caa39a: or r11, rcx
    r11 = v2895;

    // 0x140caa39d: mov rdi, r11
    rdi = v2908;

    // 0x140caa3ae: mov rax, r11
    rax = v2930;

    // 0x140caa3c1: imul rcx, rdi
    rcx = v2950;

    // 0x140caa3d9: mov r15, r12
    r15 = v2673;

    // 0x140caa3e8: mov r12, rcx
    r12 = v3019;

    // 0x140caa3f5: mov rdi, r13
    rdi = v2805;

    // 0x140caa3f8: xor rdi, rdx
    rdi = v3023;

    // 0x140caa3ff: mov rcx, rdi
    rcx = v3034;

    // 0x140caa406: mov rax, rdi
    rax = v3034;

    // 0x140caa41a: mov rbx, r13
    rbx = v2805;

    // 0x140caa41d: xor rbx, r9
    rbx = v3063;

    // 0x140caa424: mov rcx, rbx
    rcx = v3074;

    // 0x140caa42b: mov r14, rbx
    r14 = v3074;

    // 0x140caa45d: mov r9, r13
    r9 = v2805;

    // 0x140caa460: xor r9, rdi
    r9 = v3142;

    // 0x140caa467: mov rcx, r9
    rcx = v3153;

    // 0x140caa46e: mov rbx, r9
    rbx = v3153;

    // 0x140caa499: mov rbx, r13
    rbx = v2805;

    // 0x140caa49c: xor rbx, rdi
    rbx = v3209;

    // 0x140caa4a3: mov rcx, rbx
    rcx = v3220;

    // 0x140caa4aa: mov r14, rbx
    r14 = v3220;

    // 0x140caa4de: mov rbx, r13
    rbx = v2805;

    // 0x140caa4e1: xor rbx, r9
    rbx = v3292;

    // 0x140caa4e8: mov rcx, rbx
    rcx = v3303;

    // 0x140caa4ef: mov r14, rbx
    r14 = v3303;

    // 0x140caa522: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x140caa533: mov rax, rcx
    rax = v3382;

    // 0x140caa536: mov rdx, rcx
    rdx = v3382;

    // 0x140caa539: xor rax, rbx
    rax = t1;

    // 0x140caa53c: imul rax, rbx
    rax = t2;

    // 0x140caa540: mov rcx, rax
    rcx = v3397;

    // 0x140caa543: shr rcx, 0x3c
    rcx = t3;

    // 0x140caa547: mov r9, rax
    r9 = v3397;

    // 0x140caa54a: shr r9, 0x20
    r9 = t4;

    // 0x140caa54e: shr r9, cl
    r9 = t5;

    // 0x140caa551: xor r9, rax
    r9 = t6;

    // 0x140caa55e: mov r15, rdx
    r15 = v3388;

    // 0x140caa561: xor r15, r14
    r15 = t7;

    // 0x140caa564: imul r15, r14
    r15 = t8;

    // 0x140caa568: mov rcx, r15
    rcx = v3444;

    // 0x140caa56b: shr rcx, 0x3c
    rcx = t9;

    // 0x140caa56f: mov rax, r15
    rax = v3444;

    // 0x140caa572: shr rax, 0x20
    rax = t10;

    // 0x140caa576: shr rax, cl
    rax = t11;

    // 0x140caa579: imul r9, rbx
    r9 = t12;

    // 0x140caa57d: xor rax, r15
    rax = t13;

    // 0x140caa580: imul rax, r14
    rax = t14;

    // 0x140caa584: xor r9, rax
    r9 = t15;

    // 0x140caa591: mov r14, rdx
    r14 = v3388;

    // 0x140caa594: mov rdi, rdx
    rdi = v3388;

    // 0x140caa597: xor r14, rbx
    r14 = t16;

    // 0x140caa59a: imul r14, rbx
    r14 = t17;

    // 0x140caa59e: mov rcx, r14
    rcx = v3508;

    // 0x140caa5a1: shr rcx, 0x3c
    rcx = t18;

    // 0x140caa5a5: mov r15, r14
    r15 = v3508;

    // 0x140caa5a8: shr r15, 0x20
    r15 = t19;

    // 0x140caa5ac: shr r15, cl
    r15 = t20;

    // 0x140caa5b9: xor rdx, r9
    rdx = t21;

    // 0x140caa5c3: xor r15, r14
    r15 = t22;

    // 0x140caa5c6: imul r15, rbx
    r15 = t23;

    // 0x140caa5ca: xor r15, rax
    r15 = t24;

    // 0x140caa5d7: xor rcx, r15
    rcx = t25;

    // 0x140caa5da: mov r15, rcx
    r15 = v3577;

    // 0x140caa5ee: mov rbx, rdi
    rbx = v3499;

    // 0x140caa5f5: xor rbx, r9
    rbx = t26;

    // 0x140caa5f8: imul rbx, r9
    rbx = t27;

    // 0x140caa5fc: mov rcx, rbx
    rcx = v3619;

    // 0x140caa5ff: shr rcx, 0x3c
    rcx = t28;

    // 0x140caa603: mov r14, rbx
    r14 = v3619;

    // 0x140caa606: shr r14, 0x20
    r14 = t29;

    // 0x140caa60a: shr r14, cl
    r14 = t30;

    // 0x140caa60d: xor r14, rbx
    r14 = t31;

    // 0x140caa610: imul r14, r9
    r14 = t32;

    // 0x140caa614: xor r14, rax
    r14 = t33;

    // 0x140caa621: xor rcx, r14
    rcx = t34;

    // 0x140caa624: mov rbx, rcx
    rbx = v3668;

    // 0x140caa646: sub r9, r10
    r9 = v3712;

    // 0x140caa654: mov rcx, r15
    rcx = v3584;

    // 0x140caa657: or rcx, rdx
    rcx = t35;

    // 0x140caa65c: or rcx, rbx
    rcx = t36;

    // 0x140caa65f: sete sil
    rsi = t37;

    // 0x140caa66d: mov r14, rdi
    r14 = v3499;

    // 0x140caa670: xor r14, rbx
    r14 = t38;

    // 0x140caa673: imul r14, rbx
    r14 = t39;

    // 0x140caa677: mov rcx, r14
    rcx = v3775;

    // 0x140caa67a: shr rcx, 0x3c
    rcx = t40;

    // 0x140caa67e: mov r15, r14
    r15 = v3775;

    // 0x140caa681: shr r15, 0x20
    r15 = t41;

    // 0x140caa685: shr r15, cl
    r15 = t42;

    // 0x140caa688: xor r15, r14
    r15 = t43;

    // 0x140caa68b: imul r15, rbx
    r15 = t44;

    // 0x140caa68f: xor r15, rax
    r15 = t45;

    // 0x140caa692: add r9, r10
    r9 = v3688;

    // 0x140caa695: sub r15, r9
    r15 = v3815;

    // 0x140caa6a2: add r14, r15
    r14 = t46;

    // 0x140caa6b0: add r14, r9
    r14 = v3822;

    // 0x140caa6bd: mov rbx, r13
    rbx = v2805;

    // 0x140caa6c0: xor rbx, r9
    rbx = v3878;

    // 0x140caa6c7: mov rcx, rbx
    rcx = v3889;

    // 0x140caa6ce: mov rdx, rbx
    rdx = v3889;

    // 0x140caa6e2: mov rsi, r13
    rsi = v2805;

    // 0x140caa6e5: xor r13, r15
    r13 = v3918;

    // 0x140caa6ec: mov rcx, r13
    rcx = v3929;

    // 0x140caa6f3: mov rax, r13
    rax = v3929;

    // 0x140caa725: mov rbx, rsi
    rbx = v3920;

    // 0x140caa728: xor rbx, rdx
    rbx = v3996;

    // 0x140caa72f: mov rcx, rbx
    rcx = v4007;

    // 0x140caa736: mov r15, rbx
    r15 = v4007;

    // 0x140caa75a: mov r12, qword ptr [rbp - 0x20]
    r12 = v2865;

    // 0x140caa76b: sub rdi, r14
    rdi = v4074;

    // 0x140caa77c: mov r10, rdi
    r10 = v4097;

    // 0x140caa78f: mov rbx, rsi
    rbx = v3920;

    // 0x140caa792: mov rdi, rsi
    rdi = v3920;

    // 0x140caa799: xor rbx, r9
    rbx = v4112;

    // 0x140caa7a0: mov rcx, rbx
    rcx = v4136;

    // 0x140caa7a7: mov r13, rbx
    r13 = v4136;

    // 0x140caa7d9: mov r13, rsi
    r13 = v4206;

    // 0x140caa7ea: mov r9, rdi
    r9 = v4116;

    // 0x140caa7ed: xor r9, rdx
    r9 = v4226;

    // 0x140caa7f4: mov rcx, r9
    rcx = v4237;

    // 0x140caa7fb: mov rbx, r9
    rbx = v4237;

    // 0x140caa80f: sub rbx, r14
    rbx = v4277;

    // 0x140caa812: mov rdx, r10
    rdx = v4101;

    // 0x140caa819: sub rbx, r10
    rbx = v4284;

    // 0x140caa846: imul rax, qword ptr [rbp - 0x30]
    rax = v4342;

    // 0x140caa84b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2792;

    // 0x140caa869: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x140caa86d: mov rsi, qword ptr [rdi + 0xa8]
    rsi = v2315;

    // 0x140caa874: mov rcx, rsi
    rcx = v4394;

    // 0x140caa8ac: add r11, r10
    r11 = v4409;

    // 0x140caa8b6: sub rax, r10
    rax = v4446;

    // 0x140caa8ce: add r13, r14
    r13 = v3870;

    // 0x140caa8d1: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140caa8d4: add rax, r13
    rax = v4509;

    // 0x140caa8db: mov r10, qword ptr [rbp - 0x28]
    r10 = v2835;

    // 0x140caa925: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3021;

    // 0x140caa92d: add r11, rax
    r11 = v4549;

    // 0x140caa961: sub rax, rcx
    rax = v4651;

    // 0x140caa974: add r11, rcx
    r11 = v4677;

    // 0x140caa97b: add r11, rbx
    r11 = v4685;

    // 0x140caa9ac: add rax, rcx
    rax = v4707;

    // 0x140caa9e0: sub rcx, rbx
    rcx = v4793;

    // 0x140caa9f3: add rax, rbx
    rax = v4819;

    // 0x140caaa07: add rcx, rsi
    rcx = v4837;

    // 0x140caaa11: mov rdi, qword ptr [rdi + 0x158]
    rdi = v2059;

    // 0x140caaa22: mov r12, rdi
    r12 = v4868;

    // 0x140caaa25: xor r12, rbx
    r12 = t47;

    // 0x140caaa28: imul r12, rbx
    r12 = t48;

    // 0x140caaa2c: mov rcx, r12
    rcx = v4881;

    // 0x140caaa2f: shr rcx, 0x3c
    rcx = t49;

    // 0x140caaa33: mov rdx, r12
    rdx = v4881;

    // 0x140caaa36: shr rdx, 0x20
    rdx = t50;

    // 0x140caaa3a: shr rdx, cl
    rdx = t51;

    // 0x140caaa47: sub rsi, r13
    rsi = v4910;

    // 0x140caaa4a: xor rdx, r12
    rdx = t52;

    // 0x140caaa4d: imul rdx, rbx
    rdx = t53;

    // 0x140caaa5b: mov r13, rdi
    r13 = v4868;

    // 0x140caaa5e: xor r13, rbx
    r13 = t54;

    // 0x140caaa61: imul r13, rbx
    r13 = t55;

    // 0x140caaa65: mov rcx, r13
    rcx = v4942;

    // 0x140caaa68: shr rcx, 0x3c
    rcx = t56;

    // 0x140caaa6c: mov r12, r13
    r12 = v4942;

    // 0x140caaa6f: shr r12, 0x20
    r12 = t57;

    // 0x140caaa73: shr r12, cl
    r12 = t58;

    // 0x140caaa76: xor r12, r13
    r12 = t59;

    // 0x140caaa79: imul r12, rbx
    r12 = t60;

    // 0x140caaa7d: xor rdx, r12
    rdx = t61;

    // 0x140caaa8a: mov rax, rdi
    rax = v4868;

    // 0x140caaa8d: xor rax, rbx
    rax = t62;

    // 0x140caaa90: imul rax, rbx
    rax = t63;

    // 0x140caaa94: mov rcx, rax
    rcx = v5000;

    // 0x140caaa97: shr rcx, 0x3c
    rcx = t64;

    // 0x140caaa9b: mov r13, rax
    r13 = v5000;

    // 0x140caaa9e: shr r13, 0x20
    r13 = t65;

    // 0x140caaaa2: shr r13, cl
    r13 = t66;

    // 0x140caaaaf: xor rcx, rdx
    rcx = t67;

    // 0x140caaab2: xor r13, rax
    r13 = t68;

    // 0x140caaab5: imul r13, rbx
    r13 = t69;

    // 0x140caaab9: xor r13, r12
    r13 = t70;

    // 0x140caaac6: xor rax, r13
    rax = t71;

    // 0x140caaaea: or rax, rcx
    rax = t72;

    // 0x140caaaed: sete al
    rax = t73;

    // 0x140caaaf0: and al, r10b
    rax = t74;

    // 0x140caab01: mov r8, rdi
    r8 = v4868;

    // 0x140caab04: xor r8, rdx
    r8 = t75;

    // 0x140caab07: imul r8, rdx
    r8 = t76;

    // 0x140caab0b: mov rcx, r8
    rcx = v5153;

    // 0x140caab0e: shr rcx, 0x3c
    rcx = t77;

    // 0x140caab12: mov rbx, r8
    rbx = v5153;

    // 0x140caab15: shr rbx, 0x20
    rbx = t78;

    // 0x140caab19: shr rbx, cl
    rbx = t79;

    // 0x140caab1c: xor rbx, r8
    rbx = t80;

    // 0x140caab1f: imul rbx, rdx
    rbx = t81;

    // 0x140caab23: xor rbx, r12
    rbx = t82;

    // 0x140caab38: sete cl
    rcx = t83;

    // 0x140caab40: mov r10, rcx
    r10 = v5216;

    // 0x140caab51: xor rdi, rax
    rdi = t84;

    // 0x140caab54: imul rdi, rax
    rdi = t85;

    // 0x140caab58: mov rcx, rdi
    rcx = v5245;

    // 0x140caab5b: shr rcx, 0x3c
    rcx = t86;

    // 0x140caab5f: mov r8, rdi
    r8 = v5245;

    // 0x140caab62: shr r8, 0x20
    r8 = t87;

    // 0x140caab66: shr r8, cl
    r8 = t88;

    // 0x140caab69: xor r8, rdi
    r8 = t89;

    // 0x140caab6c: imul r8, rax
    r8 = t90;

    // 0x140caab70: xor r8, r12
    r8 = t91;

    // 0x140caab73: sub r8, r14
    r8 = v5285;

    // 0x140caab76: sub r8, qword ptr [rbp - 0x48]
    r8 = v5292;

    // 0x140caab7a: sub r8, r15
    r8 = v5300;

    // 0x140caab7d: sub r8, rsi
    r8 = v5308;

    // 0x140caab8a: add rax, r8
    rax = t92;

    // 0x140caab8d: add rsi, qword ptr [rbp - 0x18]
    rsi = v4511;

    // 0x140caaba2: add rcx, rax
    rcx = v5344;

    // 0x140caabaf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3499;

    // 0x140caabb3: mov r10d, edi
    r10 = t93;

    // 0x140caabb6: and r10d, r9d
    r10 = t94;

    // 0x140caabb9: mov eax, edi
    rax = t95;

    // 0x140caabbb: and eax, 0x12c9353
    rax = t96;

    // 0x140caabc0: add eax, eax
    rax = t97;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    rdx = t98;

    // 0x140caabc8: and edx, r9d
    rdx = t99;

    // 0x140caabcb: neg eax
    rax = t100;

    // 0x140caabcd: lea ecx, [rdi + rax]
    rcx = t101;

    // 0x140caabd0: add ecx, 0x32c9353
    rcx = t102;

    // 0x140caabd6: and ecx, r9d
    rcx = t103;

    // 0x140caabd9: mov rsi, rdi
    rsi = v5377;

    // 0x140caabdc: shr rsi, 0x1a
    rsi = t104;

    // 0x140caabe0: mov r8d, esi
    r8 = t105;

    // 0x140caabe3: and r8d, r9d
    r8 = t106;

    // 0x140caabe6: mov rax, rdi
    rax = v5377;

    // 0x140caabe9: shr rax, 0x19
    rax = t107;

    // 0x140caabed: and eax, 0x40fdbd
    rax = t108;

    // 0x140caabf6: seta bl
    rbx = t109;

    // 0x140caabfc: adc esi, 0x2207ede
    rsi = t110;

    // 0x140caac02: mov edx, esi
    rdx = t110;

    // 0x140caac04: sub edx, eax
    rdx = t111;

    // 0x140caac06: sub edx, ebx
    rdx = t112;

    // 0x140caac08: mov r14d, edx
    r14 = t112;

    // 0x140caac0b: shl rdx, 0x1a
    rdx = t113;

    // 0x140caac0f: or rcx, rdx
    rcx = t114;

    // 0x140caac12: and r14d, r9d
    r14 = t115;

    // 0x140caac15: and esi, r9d
    rsi = t116;

    // 0x140caac18: mov r10, rdi
    r10 = v5377;

    // 0x140caac1b: shr r10, 0x34
    r10 = t117;

    // 0x140caac1f: mov rdx, rdi
    rdx = v5377;

    // 0x140caac22: shr rdx, 0x33
    rdx = t118;

    // 0x140caac26: and edx, 0x29d
    rdx = t119;

    // 0x140caac2f: add eax, ebx
    rax = t120;

    // 0x140caac31: sete r9b
    r9 = t121;

    // 0x140caac35: and r9d, ebx
    r9 = t122;

    // 0x140caac3d: seta al
    rax = t123;

    // 0x140caac40: or eax, r9d
    rax = t124;

    // 0x140caac43: add eax, edx
    rax = t125;

    // 0x140caac48: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x140caac4c: mov r9, qword ptr [rdx + 8]
    r9 = v2048;

    // 0x140caac50: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x140caac5b: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x140caac66: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x140caac74: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x140caac7f: mov rsi, qword ptr [rdx + 0x120]
    rsi = v2057;

    // 0x140caac8d: mov rsi, qword ptr [rdx + 0x150]
    rsi = v2403;

    // 0x140caac98: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x140caacb0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2970;

    // 0x140caacbf: adc r10w, 0
    r10 = t126;

    // 0x140caacc4: sub r10d, eax
    r10 = t127;

    // 0x140caacd1: and r15, rcx
    r15 = t128;

    // 0x140caacd4: add r10d, 0x94e
    r10 = t129;

    // 0x140caacdb: shl r10, 0x34
    r10 = t130;

    // 0x140caacdf: or r15, r10
    r15 = t131;

    // 0x140caacec: and rdx, rdi
    rdx = t132;

    // 0x140caacef: add rdx, rdx
    rdx = t133;

    // 0x140caacfc: lea rax, [rdi + r10]
    rax = t134;

    // 0x140caad00: mov rcx, rax
    rcx = v5847;

    // 0x140caad03: sub rcx, rdx
    rcx = t135;

    // 0x140caad06: mov r12, rdi
    r12 = v5377;

    // 0x140caad09: shr r12, 0x23
    r12 = t136;

    // 0x140caad0d: shr rdi, 0x22
    rdi = t137;

    // 0x140caad11: and edi, 0x164a7797
    rdi = t138;

    // 0x140caad17: sub r12d, edi
    r12 = t139;

    // 0x140caad1a: sub r9, r15
    r9 = t140;

    // 0x140caad1d: mov rsi, r9
    rsi = v5892;

    // 0x140caad28: add r15, rsi
    r15 = v5821;

    // 0x140caad2b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3848;

    // 0x140caad2f: or r14, qword ptr [rbp - 0x58]
    r14 = v3722;

    // 0x140caad3d: mov rdx, rcx
    rdx = v5851;

    // 0x140caad40: and rdx, r8
    rdx = t141;

    // 0x140caad43: mov r13, rdx
    r13 = v5927;

    // 0x140caad46: and rax, r8
    rax = t142;

    // 0x140caad4c: adc r12d, 0
    r12 = t143;

    // 0x140caad50: dec rcx
    rcx = t144;

    // 0x140caad53: and rcx, r8
    rcx = t145;

    // 0x140caad5b: setne dl
    rdx = t146;

    // 0x140caad61: sbb r12d, 0
    r12 = t147;

    // 0x140caad6f: mov r10, qword ptr [rbp - 0x68]
    r10 = v4364;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    rax = t148;

    // 0x140caad8a: add r12d, edx
    r12 = t149;

    // 0x140caad8d: or eax, 0x1ff
    rax = t150;

    // 0x140caad92: mov rdx, r13
    rdx = v5934;

    // 0x140caad9f: sbb r12d, eax
    r12 = t151;

    // 0x140caada2: mov rax, qword ptr [rbp - 0xc8]
    rax = v4458;

    // 0x140caada9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4532;

    // 0x140caadb4: add r12d, 0x1b253dca
    r12 = t152;

    // 0x140caadbb: shl r12, 0x23
    r12 = t153;

    // 0x140caadbf: or r12, rdx
    r12 = t154;

    // 0x140caadc2: mov rax, r12
    rax = v6108;

    // 0x140caadc5: sub rax, r15
    rax = t155;

    // 0x140caadd0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2807;

    // 0x140caaddd: mov rdx, rbx
    rdx = v5766;

    // 0x140caade3: add rsi, rax
    rsi = v6125;

    // 0x140caade6: sub r9, rsi
    r9 = v5892;

    // 0x140caade9: sub rdx, r15
    rdx = t156;

    // 0x140caadec: mov rsi, r13
    rsi = v6090;

    // 0x140caadef: sub rsi, r15
    rsi = t156;

    // 0x140caadf2: lea rcx, [r15 + rax]
    rcx = v5906;

    // 0x140caadf6: sub rdx, rax
    rdx = v6182;

    // 0x140caadf9: sub rsi, rax
    rsi = v6192;

    // 0x140caadfc: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4084;

    // 0x140caae07: add rcx, rdx
    rcx = v6200;

    // 0x140caae0a: sub r9, rdx
    r9 = v6174;

    // 0x140caae0d: sub rsi, rdx
    rsi = v6210;

    // 0x140caae10: mov r15, qword ptr [rbp - 0x78]
    r15 = v4206;

    // 0x140caae18: add rcx, r9
    rcx = v6224;

    // 0x140caae1b: sub rsi, r9
    rsi = v6240;

    // 0x140caae1e: mov rax, qword ptr [rbp - 0x28]
    rax = v5216;

    // 0x140caae22: or rax, qword ptr [rbp - 0x10]
    rax = v5098;

    // 0x140caae2e: add rsi, rcx
    rsi = v6254;

    // 0x140caae31: mov r10, qword ptr [rbp - 0x80]
    r10 = v3920;

    // 0x140caae35: mov rcx, r10
    rcx = v6302;

    // 0x140caae46: mov rax, rcx
    rax = v6306;

    // 0x140caae4c: mov r9, rax
    r9 = v6317;

    // 0x140caae56: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5710;

    // 0x140caae5a: mov rax, qword ptr [rbp - 0xb0]
    rax = v5671;

    // 0x140caae61: sub rcx, rax
    rcx = t157;

    // 0x140caae68: add rax, rcx
    rax = v6330;

    // 0x140caae6b: sub r13, rax
    r13 = t158;

    // 0x140caae6e: mov r14, rax
    r14 = v6344;

    // 0x140caae75: add rcx, r13
    rcx = v6362;

    // 0x140caae8c: mov rax, r8
    rax = v6386;

    // 0x140caae92: add rax, r9
    rax = v6322;

    // 0x140caaea1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4849;

    // 0x140caaebb: add rdi, rax
    rdi = v6442;

    // 0x140caaebe: add r9, r9
    r9 = v6435;

    // 0x140caaec1: mov r10, rdi
    r10 = v6444;

    // 0x140caaec4: sub rdi, r9
    rdi = v6444;

    // 0x140caaeca: mov r9, rax
    r9 = v6402;

    // 0x140caaede: mov r11, rax
    r11 = v6402;

    // 0x140caaf15: add r13, r14
    r13 = v6360;

    // 0x140caaf18: mov rax, r9
    rax = v6595;

    // 0x140caaf1b: sub rax, r13
    rax = t159;

    // 0x140caaf1e: sub rax, rcx
    rax = v6612;

    // 0x140caaf21: add r13, rcx
    r13 = v6602;

    // 0x140caaf24: mov r8, qword ptr [rbp - 0x38]
    r8 = v6272;

    // 0x140caaf2c: add r13, rax
    r13 = v6628;

    // 0x140caaf2f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3668;

    // 0x140caaf36: or rdx, qword ptr [rbp - 0x110]
    rdx = t160;

    // 0x140caaf4b: or rdx, qword ptr [rbp - 0x118]
    rdx = t161;

    // 0x140caaf52: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5356;

    // 0x140caaf56: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2673;

    // 0x140caaf65: setne dl
    rdx = t162;

    // 0x140caaf68: or dl, bl
    rdx = t163;

    // 0x140caaf6a: and dl, cl
    rdx = t164;

    // 0x140caaf6c: or rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x140caaf8c: add rcx, r15
    rcx = v6752;

    // 0x140caaf98: sub r15, rcx
    r15 = v6748;

    // 0x140caafa5: add r11, r15
    r11 = v6785;

    // 0x140caafb1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5098;

    // 0x140caafb5: mov r10, qword ptr [rbp - 0x78]
    r10 = v4206;

    // 0x140caafb9: or rcx, r10
    rcx = v6812;

    // 0x140caafbc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5216;

    // 0x140caafc0: or rax, rsi
    rax = v6739;

    // 0x140caafc3: or rax, rcx
    rax = v6823;

    // 0x140caafc6: sub r15, r11
    r15 = v6777;

    // 0x140caafd3: add rbx, r15
    rbx = v6845;

    // 0x140caafd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v4084;

    // 0x140caafe5: sub r15, rbx
    r15 = v6837;

    // 0x140caaff2: add rbx, r15
    rbx = v6880;

    // 0x140caaffd: or rcx, r11
    rcx = v6855;

    // 0x140cab000: movzx r13d, dl
    r13 = t165;

    // 0x140cab004: or r13, rsi
    r13 = v6914;

    // 0x140cab007: or r13, rcx
    r13 = v6916;

    // 0x140cab00a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5684;

    // 0x140cab011: sub rcx, r12
    rcx = t166;

    // 0x140cab014: imul rcx, r13
    rcx = t167;

    // 0x140cab018: add rcx, r12
    rcx = t168;

    // 0x140cab029: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5766;

    // 0x140cab047: or rcx, rdx
    rcx = v7014;

    // 0x140cab04a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5697;

    // 0x140cab051: sub rdx, rcx
    rdx = v7028;

    // 0x140cab054: imul rax, rdx
    rax = v7030;

    // 0x140cab058: add rax, rcx
    rax = v7038;

    // 0x140cab062: mov rax, qword ptr [rbp - 0x80]
    rax = v3920;

    // 0x140cab066: sub r9, rax
    r9 = v6595;

    // 0x140cab06d: add r9, rax
    r9 = v7061;

    // 0x140cab081: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2807;

    // 0x140cab08b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5710;

    // 0x140cab08f: sub rax, rdx
    rax = t169;

    // 0x140cab09c: add rcx, rax
    rcx = t170;

    // 0x140cab0b1: sub rax, rdx
    rax = t171;

    // 0x140cab0b4: sub rax, rcx
    rax = v7138;

    // 0x140cab0c1: add r8, rax
    r8 = t172;

    // 0x140cab0c8: add r8, rcx
    r8 = v7125;

    // 0x140cab0dc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6026;

    // 0x140cab0e3: shl r14, 0x23
    r14 = t173;

    // 0x140cab0e7: add r14, qword ptr [rbp - 0xd8]
    r14 = t174;

    // 0x140cab0ee: mov rbx, r10
    rbx = v6812;

    // 0x140cab0f1: or rbx, r11
    rbx = v6855;

    // 0x140cab0f4: mov rax, qword ptr [rbp - 0x98]
    rax = v5723;

    // 0x140cab109: mov rcx, rdi
    rcx = v7096;

    // 0x140cab11d: mov rdi, rsi
    rdi = v7178;

    // 0x140cab120: sub rdi, rax
    rdi = t175;

    // 0x140cab123: add rdi, r11
    rdi = t176;

    // 0x140cab12c: shr r14, cl
    r14 = t177;

    // 0x140cab12f: add rdi, rdx
    rdi = v7245;

    // 0x140cab132: mov rax, qword ptr [rbp - 0x30]
    rax = v4868;

    // 0x140cab136: sub rax, r14
    rax = t178;

    // 0x140cab139: imul rax, r13
    rax = t179;

    // 0x140cab13d: add rax, r14
    rax = t180;

    // 0x140cab144: mov r12, qword ptr [rbp - 0x20]
    r12 = v5736;

    // 0x140cab148: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5749;

    // 0x140cab14f: sub r10, r12
    r10 = t181;

    // 0x140cab15c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3364;

    // 0x140cab16b: mov r9, r12
    r9 = v7316;

    // 0x140cab16e: add r12, rcx
    r12 = v7316;

    // 0x140cab175: sub r14, r12
    r14 = t182;

    // 0x140cab17d: mov rax, qword ptr [rbp - 0x68]
    rax = v6012;

    // 0x140cab181: sub rax, r12
    rax = t183;

    // 0x140cab184: sub rax, r14
    rax = v7375;

    // 0x140cab18f: add rcx, r14
    rcx = v7369;

    // 0x140cab192: sub r10, rcx
    r10 = v7320;

    // 0x140cab195: sub rsi, r12
    rsi = t184;

    // 0x140cab198: add rsi, r11
    rsi = t185;

    // 0x140cab19b: mov r12, qword ptr [rbp - 0x38]
    r12 = v6272;

    // 0x140cab1a3: sub r10, rax
    r10 = v7403;

    // 0x140cab1a6: mov r11, qword ptr [rbp - 0x78]
    r11 = v4206;

    // 0x140cab1ae: sub rsi, r14
    rsi = v7419;

    // 0x140cab1b1: sub rsi, rax
    rsi = v7447;

    // 0x140cab1b4: sub rsi, r10
    rsi = v7455;

    // 0x140cab1bb: or r12, r11
    r12 = v7441;

    // 0x140cab1be: mov r11, qword ptr [rbp - 0x18]
    r11 = v5710;

    // 0x140cab1c2: add r11, r8
    r11 = v7482;

    // 0x140cab1cc: add r8, r11
    r8 = v7484;

    // 0x140cab1cf: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140cab1e9: add rcx, qword ptr [rbp - 0x98]
    rcx = v5723;

    // 0x140cab1f0: add rdi, rcx
    rdi = v7531;

    // 0x140cab1fe: sub r9, rcx
    r9 = v7340;

    // 0x140cab201: imul r9, r13
    r9 = t186;

    // 0x140cab205: add r9, rcx
    r9 = v7568;

    // 0x140cab210: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7297;

    // 0x140cab21c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7342;

    // 0x140cab220: add rcx, r14
    rcx = v7604;

    // 0x140cab223: add rcx, rax
    rcx = v7606;

    // 0x140cab226: add rcx, r10
    rcx = v7614;

    // 0x140cab229: add rsi, rcx
    rsi = v7622;

    // 0x140cab234: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6890;

    // 0x140cab238: sub r15, rcx
    r15 = v6872;

    // 0x140cab245: add rax, r15
    rax = v7659;

    // 0x140cab24d: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x140cab254: add rdx, qword ptr [rbp - 0x58]
    rdx = v7673;

    // 0x140cab258: add rdx, qword ptr [rbp - 0x50]
    rdx = v7681;

    // 0x140cab25c: add rdx, qword ptr [rbp - 0x10]
    rdx = v7689;

    // 0x140cab260: add rdx, rcx
    rdx = v7697;

    // 0x140cab263: add rdx, rax
    rdx = v7705;

    // 0x140cab27e: pop rbp
    rbp = v2057;

    // 0x14040354d: mov rsp, r12
    rsp = v7512;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6294;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6642;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6944;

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
    r9 = v7042;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7075;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7504;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7539;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7572;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7591;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7630;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7765;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7765;

    // 0x140016112: imul r9, r8
    r9 = t187;

    // 0x140016116: mov r10, r9
    r10 = v7881;

    // 0x140016119: shr r10, 0x20
    r10 = t188;

    // 0x14001611d: mov rcx, r9
    rcx = v7881;

    // 0x140016120: shr rcx, 0x3c
    rcx = t189;

    // 0x140016124: shr r10, cl
    r10 = t190;

    // 0x140016127: xor r10, r9
    r10 = t191;

    // 0x14001612a: imul r10, r8
    r10 = t192;

    // 0x14001612e: xor r10, rax
    r10 = t193;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t194;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t195;

    // 0x140016155: xor rcx, rax
    rcx = t196;

    // 0x140016158: xor rcx, rdx
    rcx = t197;

    // 0x140016165: imul rax, r10
    rax = t198;

    // 0x140016170: sub rdx, rax
    rdx = t199;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403e3716: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017bf28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017bf39: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0xf;
    *(uint8_t*)0x7fff001fefdc = 0x10;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x21;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140caa31e: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140caa331: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x140caa361: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4cc992b02a98a2d6;

    // 0x140caa367: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x140caa377: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9f3a2bfc7bb2cc36;

    // 0x140caa37e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140caa38f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9f3a2bfc7bb2cc35;

    // 0x140caa396: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x140caa3a0: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2908;

    // 0x140caa3cb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2970;

    // 0x140caa3dc: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140caa3e2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfc9a3d919ea4c518;

    // 0x140caa50d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe81c7472b584c509;

    // 0x140caa51b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3364;

    // 0x140caa5bc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t284;
    *(uint8_t*)0x7fff001fed26 = t285;
    *(uint8_t*)0x7fff001fed25 = t286;
    *(uint8_t*)0x7fff001fed24 = t287;
    *(uint8_t*)0x7fff001fed23 = t288;
    *(uint8_t*)0x7fff001fed22 = t289;
    *(uint8_t*)0x7fff001fed21 = t290;
    *(uint64_t*)0x7fff001fed20 = v3539;

    // 0x140caa5dd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t291;
    *(uint8_t*)0x7fff001fed1e = t292;
    *(uint8_t*)0x7fff001fed1d = t293;
    *(uint8_t*)0x7fff001fed1c = t294;
    *(uint8_t*)0x7fff001fed1b = t295;
    *(uint8_t*)0x7fff001fed1a = t296;
    *(uint8_t*)0x7fff001fed19 = t297;
    *(uint64_t*)0x7fff001fed18 = v3577;

    // 0x140caa5f1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v3499;

    // 0x140caa627: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t305;
    *(uint8_t*)0x7fff001fed2e = t306;
    *(uint8_t*)0x7fff001fed2d = t307;
    *(uint8_t*)0x7fff001fed2c = t308;
    *(uint8_t*)0x7fff001fed2b = t309;
    *(uint8_t*)0x7fff001fed2a = t310;
    *(uint8_t*)0x7fff001fed29 = t311;
    *(uint64_t*)0x7fff001fed28 = v3668;

    // 0x140caa632: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3021;

    // 0x140caa64c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3722;

    // 0x140caa6a8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3848;

    // 0x140caa771: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4084;

    // 0x140caa795: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3920;

    // 0x140caa7c8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdc2936bf627080c8;

    // 0x140caa7dc: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4206;

    // 0x140caa815: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4101;

    // 0x140caa858: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4364;

    // 0x140caa877: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4394;

    // 0x140caa8af: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xed;
    *(uint64_t*)0x7fff001fed68 = v4458;

    // 0x140caa8d7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4511;

    // 0x140caa8e3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4532;

    // 0x140caa901: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfc9a3d919ea4c517;

    // 0x140caa904: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140caaa0a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x1;
    *(uint8_t*)0x7fff001fed61 = 0x60;
    *(uint64_t*)0x7fff001fed60 = v4849;

    // 0x140caaac9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x42;
    *(uint8_t*)0x7fff001fed96 = 0xa1;
    *(uint8_t*)0x7fff001fed95 = 0xf;
    *(uint8_t*)0x7fff001fed94 = 0x10;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x21;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2807;

    // 0x140caaad6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x140caaae2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5098;

    // 0x140caaafd: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t312;
    *(uint8_t*)0x7fff001fee06 = t313;
    *(uint8_t*)0x7fff001fee05 = t314;
    *(uint8_t*)0x7fff001fee04 = t315;
    *(uint8_t*)0x7fff001fee03 = t316;
    *(uint8_t*)0x7fff001fee02 = t317;
    *(uint8_t*)0x7fff001fee01 = t318;
    *(uint64_t*)0x7fff001fee00 = v4868;

    // 0x140caab30: cmp rbx, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x140caab43: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5216;

    // 0x140caaba5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x61;
    *(uint8_t*)0x7fff001fedee = 0xd0;
    *(uint8_t*)0x7fff001feded = 0x20;
    *(uint8_t*)0x7fff001fedec = 0xb4;
    *(uint8_t*)0x7fff001fedeb = 0x4d;
    *(uint8_t*)0x7fff001fedea = 0xd3;
    *(uint8_t*)0x7fff001fede9 = 0xbb;
    *(uint64_t*)0x7fff001fede8 = v5356;

    // 0x140caabb3: mov r10d, edi
    *(bytes<0>*)<sym> = t320;

    // 0x140caabb6: and r10d, r9d
    *(bytes<0>*)<sym> = t321;

    // 0x140caabb9: mov eax, edi
    *(bytes<0>*)<sym> = t320;

    // 0x140caabbb: and eax, 0x12c9353
    *(bytes<0>*)<sym> = t322;

    // 0x140caabc0: add eax, eax
    *(bytes<0>*)<sym> = t323;

    // 0x140caabc2: lea edx, [rdi + 0x32c9353]
    *(bytes<0>*)<sym> = t324;

    // 0x140caabc8: and edx, r9d
    *(bytes<0>*)<sym> = t325;

    // 0x140caabcb: neg eax
    *(bytes<0>*)<sym> = t326;

    // 0x140caabcd: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t327;

    // 0x140caabd0: add ecx, 0x32c9353
    *(bytes<0>*)<sym> = t328;

    // 0x140caabd6: and ecx, r9d
    *(bytes<0>*)<sym> = t329;

    // 0x140caabe0: mov r8d, esi
    *(bytes<0>*)<sym> = t330;

    // 0x140caabe3: and r8d, r9d
    *(bytes<0>*)<sym> = t331;

    // 0x140caabed: and eax, 0x40fdbd
    *(bytes<0>*)<sym> = t332;

    // 0x140caabf4: cmp ecx, edx
    *(bytes<0>*)<sym> = t333;

    // 0x140caabf9: cmp edx, r10d
    *(bytes<0>*)<sym> = t334;

    // 0x140caabfc: adc esi, 0x2207ede
    *(bytes<0>*)<sym> = t335;

    // 0x140caac04: sub edx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x140caac06: sub edx, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x140caac12: and r14d, r9d
    *(bytes<0>*)<sym> = t338;

    // 0x140caac15: and esi, r9d
    *(bytes<0>*)<sym> = t339;

    // 0x140caac26: and edx, 0x29d
    *(bytes<0>*)<sym> = t340;

    // 0x140caac2f: add eax, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x140caac35: and r9d, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x140caac3a: cmp r14d, esi
    *(bytes<0>*)<sym> = t343;

    // 0x140caac40: or eax, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x140caac43: add eax, edx
    *(bytes<0>*)<sym> = t345;

    // 0x140caac45: cmp esi, r8d
    *(bytes<0>*)<sym> = t346;

    // 0x140caac54: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t347;
    *(uint8_t*)0x7fff001fed86 = t348;
    *(uint8_t*)0x7fff001fed85 = t349;
    *(uint8_t*)0x7fff001fed84 = t350;
    *(uint8_t*)0x7fff001fed83 = t351;
    *(uint8_t*)0x7fff001fed82 = t352;
    *(uint8_t*)0x7fff001fed81 = t353;
    *(uint64_t*)0x7fff001fed80 = v5671;

    // 0x140caac5f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v5684;

    // 0x140caac6d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v5697;

    // 0x140caac7b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t368;
    *(uint8_t*)0x7fff001fee1e = t369;
    *(uint8_t*)0x7fff001fee1d = t370;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint8_t*)0x7fff001fee1b = t372;
    *(uint8_t*)0x7fff001fee1a = t373;
    *(uint8_t*)0x7fff001fee19 = t374;
    *(uint64_t*)0x7fff001fee18 = v5710;

    // 0x140caac86: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t375;
    *(uint8_t*)0x7fff001fed9e = t376;
    *(uint8_t*)0x7fff001fed9d = t377;
    *(uint8_t*)0x7fff001fed9c = t378;
    *(uint8_t*)0x7fff001fed9b = t379;
    *(uint8_t*)0x7fff001fed9a = t380;
    *(uint8_t*)0x7fff001fed99 = t381;
    *(uint64_t*)0x7fff001fed98 = v5723;

    // 0x140caac94: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t382;
    *(uint8_t*)0x7fff001fee16 = t383;
    *(uint8_t*)0x7fff001fee15 = t384;
    *(uint8_t*)0x7fff001fee14 = t385;
    *(uint8_t*)0x7fff001fee13 = t386;
    *(uint8_t*)0x7fff001fee12 = t387;
    *(uint8_t*)0x7fff001fee11 = t388;
    *(uint64_t*)0x7fff001fee10 = v5736;

    // 0x140caac9f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v5749;

    // 0x140caacb8: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5766;

    // 0x140caacc4: sub r10d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x140caacd4: add r10d, 0x94e
    *(bytes<0>*)<sym> = t397;

    // 0x140caad11: and edi, 0x164a7797
    *(bytes<0>*)<sym> = t398;

    // 0x140caad17: sub r12d, edi
    *(bytes<0>*)<sym> = t399;

    // 0x140caad49: cmp rax, r10
    *(bytes<0>*)<sym> = t400;

    // 0x140caad4c: adc r12d, 0
    *(bytes<0>*)<sym> = t401;

    // 0x140caad58: cmp rcx, r8
    *(bytes<0>*)<sym> = t402;

    // 0x140caad5e: cmp rax, r13
    *(bytes<0>*)<sym> = t403;

    // 0x140caad61: sbb r12d, 0
    *(bytes<0>*)<sym> = t404;

    // 0x140caad77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6012;

    // 0x140caad7b: lea eax, [r12 + 0x1b253bcb]
    *(bytes<0>*)<sym> = t405;

    // 0x140caad83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t406;
    *(uint8_t*)0x7fff001fed56 = t407;
    *(uint8_t*)0x7fff001fed55 = t408;
    *(uint8_t*)0x7fff001fed54 = t409;
    *(uint8_t*)0x7fff001fed53 = t410;
    *(uint8_t*)0x7fff001fed52 = t411;
    *(uint8_t*)0x7fff001fed51 = t412;
    *(uint64_t*)0x7fff001fed50 = v6026;

    // 0x140caad8a: add r12d, edx
    *(bytes<0>*)<sym> = t413;

    // 0x140caad8d: or eax, 0x1ff
    *(bytes<0>*)<sym> = t414;

    // 0x140caad95: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v5934;

    // 0x140caad9c: cmp rcx, r13
    *(bytes<0>*)<sym> = t422;

    // 0x140caad9f: sbb r12d, eax
    *(bytes<0>*)<sym> = t423;

    // 0x140caadb4: add r12d, 0x1b253dca
    *(bytes<0>*)<sym> = t424;

    // 0x140caadcc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5916;

    // 0x140caae26: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6272;

    // 0x140caaea8: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6420;

    // 0x140caaef5: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140caaefd: cmp r10, r11
    *(bytes<0>*)<sym> = v6504;

    // 0x140caaf5a: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x61;
    *(uint8_t*)0x7fff001fee46 = 0xd0;
    *(uint8_t*)0x7fff001fee45 = 0x20;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x4d;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0xbb;
    *(uint64_t*)0x7fff001fee40 = v6686;

    // 0x140caaf5d: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v6294;

    // 0x140caaf61: mov qword ptr [rdi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v6642;

    // 0x140caaf94: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6762;

    // 0x140caafad: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6795;

    // 0x140caafe1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6857;

    // 0x140caaff9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x140cab000: movzx r13d, dl
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x140cab01b: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t441;
    *(uint8_t*)0x7fff001fee96 = t442;
    *(uint8_t*)0x7fff001fee95 = t443;
    *(uint8_t*)0x7fff001fee94 = t444;
    *(uint8_t*)0x7fff001fee93 = t445;
    *(uint8_t*)0x7fff001fee92 = t446;
    *(uint8_t*)0x7fff001fee91 = t447;
    *(uint64_t*)0x7fff001fee90 = v6944;

    // 0x140cab05b: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v7042;

    // 0x140cab070: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7075;

    // 0x140cab140: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v7297;

    // 0x140cab171: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v7342;

    // 0x140cab1d3: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t469;
    *(uint8_t*)0x7fff001fef46 = t470;
    *(uint8_t*)0x7fff001fef45 = t471;
    *(uint8_t*)0x7fff001fef44 = t472;
    *(uint8_t*)0x7fff001fef43 = t473;
    *(uint8_t*)0x7fff001fef42 = t474;
    *(uint8_t*)0x7fff001fef41 = t475;
    *(uint64_t*)0x7fff001fef40 = v7504;

    // 0x140cab1f3: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
    *(uint64_t*)0x7fff001fef60 = v7539;

    // 0x140cab208: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t483;
    *(uint8_t*)0x7fff001fef96 = t484;
    *(uint8_t*)0x7fff001fef95 = t485;
    *(uint8_t*)0x7fff001fef94 = t486;
    *(uint8_t*)0x7fff001fef93 = t487;
    *(uint8_t*)0x7fff001fef92 = t488;
    *(uint8_t*)0x7fff001fef91 = t489;
    *(uint64_t*)0x7fff001fef90 = v7572;

    // 0x140cab214: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t490;
    *(uint8_t*)0x7fff001fef9e = t491;
    *(uint8_t*)0x7fff001fef9d = t492;
    *(uint8_t*)0x7fff001fef9c = t493;
    *(uint8_t*)0x7fff001fef9b = t494;
    *(uint8_t*)0x7fff001fef9a = t495;
    *(uint8_t*)0x7fff001fef99 = t496;
    *(uint64_t*)0x7fff001fef98 = v7591;

    // 0x140cab22c: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t497;
    *(uint8_t*)0x7fff001fefb6 = t498;
    *(uint8_t*)0x7fff001fefb5 = t499;
    *(uint8_t*)0x7fff001fefb4 = t500;
    *(uint8_t*)0x7fff001fefb3 = t501;
    *(uint8_t*)0x7fff001fefb2 = t502;
    *(uint8_t*)0x7fff001fefb1 = t503;
    *(uint64_t*)0x7fff001fefb0 = v7630;

    // 0x140403550: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x140403555;

    // 0x14040355d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x140403561;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t504;
    *(uint8_t*)0x7fff001feff6 = t505;
    *(uint8_t*)0x7fff001feff5 = t506;
    *(uint8_t*)0x7fff001feff4 = t507;
    *(uint8_t*)0x7fff001feff3 = t508;
    *(uint8_t*)0x7fff001feff2 = t509;
    *(uint8_t*)0x7fff001feff1 = t510;
    *(uint64_t*)0x7fff001feff0 = v7785;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t511;
    *(uint8_t*)0x7fff001fefee = t512;
    *(uint8_t*)0x7fff001fefed = t513;
    *(uint8_t*)0x7fff001fefec = t514;
    *(uint8_t*)0x7fff001fefeb = t515;
    *(uint8_t*)0x7fff001fefea = t516;
    *(uint8_t*)0x7fff001fefe9 = t517;
    *(uint64_t*)0x7fff001fefe8 = v7815;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x6f2a22b500fca47c: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t518;
    *(uint8_t*)0x5310bca9487ad164 = t518;

    // 0x6f2a22b500fca47e: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t519;
    *(uint8_t*)0x5310bca9487ad164 = t519;

    // 0x6f2a22b500fca480: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t520;
    *(uint8_t*)0x5310bca9487ad164 = t520;

    // 0x6f2a22b500fca482: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t521;
    *(uint8_t*)0x5310bca9487ad164 = t521;

    // 0x6f2a22b500fca484: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t522;
    *(uint8_t*)0x5310bca9487ad164 = t522;

    // 0x6f2a22b500fca486: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t523;
    *(uint8_t*)0x5310bca9487ad164 = t523;

    // 0x6f2a22b500fca488: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t524;
    *(uint8_t*)0x5310bca9487ad164 = t524;

    // 0x6f2a22b500fca48a: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t525;
    *(uint8_t*)0x5310bca9487ad164 = t525;

    // 0x6f2a22b500fca48c: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t526;
    *(uint8_t*)0x5310bca9487ad164 = t526;

    // 0x6f2a22b500fca48e: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t527;
    *(uint8_t*)0x5310bca9487ad164 = t527;

    // 0x6f2a22b500fca490: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t528;
    *(uint8_t*)0x5310bca9487ad164 = t528;

    // 0x6f2a22b500fca492: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t529;
    *(uint8_t*)0x5310bca9487ad164 = t529;

    // 0x6f2a22b500fca494: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t530;
    *(uint8_t*)0x5310bca9487ad164 = t530;

    // 0x6f2a22b500fca496: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t531;
    *(uint8_t*)0x5310bca9487ad164 = t531;

    // 0x6f2a22b500fca498: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t532;
    *(uint8_t*)0x5310bca9487ad164 = t532;

    // 0x6f2a22b500fca49a: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t533;
    *(uint8_t*)0x5310bca9487ad164 = t533;

    // 0x6f2a22b500fca49c: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t534;
    *(uint8_t*)0x5310bca9487ad164 = t534;

    // 0x6f2a22b500fca49e: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t535;
    *(uint8_t*)0x5310bca9487ad164 = t535;

    // 0x6f2a22b500fca4a0: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t536;
    *(uint8_t*)0x5310bca9487ad164 = t536;

    // 0x6f2a22b500fca4a2: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t537;
    *(uint8_t*)0x5310bca9487ad164 = t537;

    // 0x6f2a22b500fca4a4: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t538;
    *(uint8_t*)0x5310bca9487ad164 = t538;

    // 0x6f2a22b500fca4a6: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t539;
    *(uint8_t*)0x5310bca9487ad164 = t539;

    // 0x6f2a22b500fca4a8: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t540;
    *(uint8_t*)0x5310bca9487ad164 = t540;

    // 0x6f2a22b500fca4aa: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t541;
    *(uint8_t*)0x5310bca9487ad164 = t541;

    // 0x6f2a22b500fca4ac: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t542;
    *(uint8_t*)0x5310bca9487ad164 = t542;

    // 0x6f2a22b500fca4ae: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t543;
    *(uint8_t*)0x5310bca9487ad164 = t543;

    // 0x6f2a22b500fca4b0: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t544;
    *(uint8_t*)0x5310bca9487ad164 = t544;

    // 0x6f2a22b500fca4b2: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t545;
    *(uint8_t*)0x5310bca9487ad164 = t545;

    // 0x6f2a22b500fca4b4: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t546;
    *(uint8_t*)0x5310bca9487ad164 = t546;

    // 0x6f2a22b500fca4b6: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t547;
    *(uint8_t*)0x5310bca9487ad164 = t547;

    // 0x6f2a22b500fca4b8: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t548;
    *(uint8_t*)0x5310bca9487ad164 = t548;

    // 0x6f2a22b500fca4ba: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t549;
    *(uint8_t*)0x5310bca9487ad164 = t549;

    // 0x6f2a22b500fca4bc: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t550;
    *(uint8_t*)0x5310bca9487ad164 = t550;

    // 0x6f2a22b500fca4be: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t551;
    *(uint8_t*)0x5310bca9487ad164 = t551;

    // 0x6f2a22b500fca4c0: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t552;
    *(uint8_t*)0x5310bca9487ad164 = t552;

    // 0x6f2a22b500fca4c2: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t553;
    *(uint8_t*)0x5310bca9487ad164 = t553;

    // 0x6f2a22b500fca4c4: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t554;
    *(uint8_t*)0x5310bca9487ad164 = t554;

    // 0x6f2a22b500fca4c6: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t555;
    *(uint8_t*)0x5310bca9487ad164 = t555;

    // 0x6f2a22b500fca4c8: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t556;
    *(uint8_t*)0x5310bca9487ad164 = t556;

    // 0x6f2a22b500fca4ca: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t557;
    *(uint8_t*)0x5310bca9487ad164 = t557;

    // 0x6f2a22b500fca4cc: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t558;
    *(uint8_t*)0x5310bca9487ad164 = t558;

    // 0x6f2a22b500fca4ce: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t559;
    *(uint8_t*)0x5310bca9487ad164 = t559;

    // 0x6f2a22b500fca4d0: add byte ptr [rax], al
    *(uint8_t*)0x5310bca9487ad164 = t560;
    *(uint8_t*)0x5310bca9487ad164 = t560;
```
