# Devirtualized pseudocode — chain driver_140437ded

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140437ded` |
| seed | `0xd4bd0567f5444d88` |
| insns_emulated | `3715` |
| expected_insns | `1038` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a36` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6369 |
| stmts after lifting | 2314 |
| constant-only writes before fold | 1099 |
| constant-only writes after fold  | 1099 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a38
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2805)
    t2 = (v2855 >> 0x27)
    t3 = zext<?>(v2902)
    t4 = zext<?>(v2907)
    t5 = zext<?>(v2940)
    t6 = (v2948 >> 0x18)
    t7 = (v2966 >> 0x17)
    t8 = zext<?>(v3000)
    t9 = concat(0x0, (((~(v3018) & ~(v3022)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3043)
   t11 = (v3062 << 0x18)
   t12 = (v2941 | v3072)
   t13 = zext<?>(v3086)
   t14 = zext<?>(v3094)
   t15 = (v3102 >> 0x30)
   t16 = concat(0x0, (((~(v3143) & ~(v3147)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3151)
   t18 = concat(0x0, ((v3172 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3176)
   t20 = zext<?>(v3184)
   t21 = zext<?>(v3267)
   t22 = zext<?>(v3276)
   t23 = (v3285 << 0x30)
   t24 = (v3079 & v3300)
   t25 = (v3302 | v3293)
   t26 = (v3383 - v3316)
   t27 = (v3412 & v2805)
   t28 = (v2805 >> 0x25)
   t29 = (v3553 >> 0x28)
   t30 = (v3520 & v3578)
   t31 = (v3594 >> 0x29)
   t32 = zext<?>(v3611)
   t33 = (v3522 & v3578)
   t34 = (v3635 << 0x29)
   t35 = (v3643 | v3620)
   t36 = (v3681 - v3650)
   t37 = (v3697 + v3689)
   t38 = (v3830 - v3650)
   t39 = (v3832 - v3826)
   t40 = (v3826 + v3650)
   t41 = (v4711 ^ v4709)
   t42 = (v4713 * v4709)
   t43 = (v4724 >> 0x3c)
   t44 = (v4750 >> 0x20)
   t45 = zext<?>(v4761)
   t46 = (v4754 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t47 = (v4764 ^ v4720)
   t48 = (v4789 * v4709)
   t49 = (v4802 ^ v4800)
   t50 = (v4804 * v4800)
   t51 = (v4815 >> 0x3c)
   t52 = (v4824 >> 0x20)
   t53 = zext<?>(v4835)
   t54 = (v4828 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t55 = (v4838 ^ v4811)
   t56 = (v4845 * v4800)
   t57 = (v4852 ^ v4796)
   t58 = (v4863 ^ v4856)
   t59 = (v4874 ^ v4872)
   t60 = (v4876 * v4872)
   t61 = (v4887 >> 0x3c)
   t62 = (v4896 >> 0x20)
   t63 = zext<?>(v4907)
   t64 = (v4900 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t65 = (v4910 ^ v4883)
   t66 = (v4917 * v4872)
   t67 = (v4924 ^ v4796)
   t68 = (v4935 ^ v4928)
   t69 = (v4937 | v4865)
   t70 = concat(extract<63:8>(v4883), ((v4989 == 1) ? 0x1 : 0x0))
   t71 = (v4995 ^ v4993)
   t72 = (v5008 * v4993)
   t73 = (v5019 >> 0x3c)
   t74 = (v5028 >> 0x20)
   t75 = zext<?>(v5039)
   t76 = (v5032 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t77 = concat(extract<63:8>(v4883), (((v4989 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v5042 ^ v5015)
   t79 = (v5056 * v4993)
   t80 = (v5063 ^ v4796)
   t81 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
   t82 = (v5097 ^ v5095)
   t83 = (v5099 * v5095)
   t84 = (v5110 >> 0x3c)
   t85 = (v5119 >> 0x20)
   t86 = zext<?>(v5130)
   t87 = (v5123 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t88 = zext<?>(v5141)
   t89 = zext<?>(v5144)
   t90 = (v5133 ^ v5106)
   t91 = (v5163 * v5095)
   t92 = (v5170 ^ v4796)
   t93 = (v5200 - v5192)
   t94 = (v5210 + v5202)
   t95 = (v5212 * v5145)
   t96 = (v5230 ^ v5226)
   t97 = (v5232 * v5226)
   t98 = (v5243 >> 0x3c)
   t99 = (v5269 >> 0x4)
  t100 = zext<?>(v5280)
  t101 = (v5273 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t102 = (v5224 + v5192)
  t103 = (v5302 ^ v5300)
  t104 = (v5304 * v5300)
  t105 = (v5315 >> 0x3c)
  t106 = (v5324 >> 0x4)
  t107 = zext<?>(v5335)
  t108 = (v5328 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t109 = (v5283 ^ v5239)
  t110 = (v5345 * v5226)
  t111 = (v5338 ^ v5311)
  t112 = (v5356 * v5300)
  t113 = (v5352 ^ v5363)
  t114 = (v5378 ^ v5374)
  t115 = (v5380 * v5374)
  t116 = (v5391 >> 0x3c)
  t117 = (v5400 >> 0x4)
  t118 = zext<?>(v5411)
  t119 = (v5404 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t120 = (v5421 ^ v5367)
  t121 = (v5414 ^ v5387)
  t122 = (v5430 * v5374)
  t123 = (v5437 ^ v5363)
  t124 = (v5448 ^ v5441)
  t125 = (v5483 - v5298)
  t126 = (v5450 | v5423)
  t127 = concat(0x9a332d, ((v5517 == 1) ? 0x1 : 0x0))
  t128 = (v5523 ^ v5521)
  t129 = (v5525 * v5521)
  t130 = (v5536 >> 0x3c)
  t131 = (v5545 >> 0x4)
  t132 = zext<?>(v5556)
  t133 = (v5549 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
  t134 = (v5559 ^ v5532)
  t135 = (v5573 * v5521)
  t136 = (v5580 ^ v5363)
  t137 = concat(0x0, ((v5606 == 1) ? 0x1 : 0x0))
  t138 = (v5614 ^ v5612)
  t139 = (v5616 * v5612)
  t140 = (v5627 >> 0x3c)
  t141 = (v5636 >> 0x4)
  t142 = zext<?>(v5647)
  t143 = (v5640 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
  t144 = (v5650 ^ v5623)
  t145 = (v5677 * v5612)
  t146 = (v5684 ^ v5363)
  t147 = (v5706 - v5298)
  t148 = (v5748 + v5727)
  t149 = (v5791 ^ v5787)
  t150 = (v5793 * v5787)
  t151 = (v5804 >> 0x3c)
  t152 = (v5841 >> 0x20)
  t153 = zext<?>(v5852)
  t154 = (v5845 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
  t155 = (v5855 ^ v5800)
  t156 = (v5871 ^ v5869)
  t157 = (v5873 * v5869)
  t158 = (v5884 >> 0x3c)
  t159 = (v5893 >> 0x20)
  t160 = zext<?>(v5904)
  t161 = (v5897 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
  t162 = (v5862 * v5787)
  t163 = (v5907 ^ v5880)
  t164 = (v5918 * v5869)
  t165 = (v5925 ^ v5914)
  t166 = (v5938 ^ v5936)
  t167 = (v5940 * v5936)
  t168 = (v5951 >> 0x3c)
  t169 = (v5960 >> 0x20)
  t170 = zext<?>(v5971)
  t171 = (v5964 >> (zext<64>(extract<7:0>(v5953)) & 0x3f))
  t172 = (v5981 ^ v5929)
  t173 = (v5974 ^ v5947)
  t174 = (v5990 * v5936)
  t175 = (v5997 ^ v5914)
  t176 = (v6008 ^ v6001)
  t177 = (v6038 - v6030)
  t178 = (v6010 | v5983)
  t179 = concat(0x9a332d, ((v6070 == 1) ? 0x1 : 0x0))
  t180 = (v6076 ^ v6074)
  t181 = (v6078 * v6074)
  t182 = (v6089 >> 0x3c)
  t183 = (v6098 >> 0x20)
  t184 = zext<?>(v6109)
  t185 = (v6102 >> (zext<64>(extract<7:0>(v6091)) & 0x3f))
  t186 = (v6112 ^ v6085)
  t187 = (v6119 * v6074)
  t188 = (v6126 ^ v5914)
  t189 = concat(0x0, ((v6152 == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v6085), 0x56)
  t191 = (v6243 - v5789)
  t192 = (v6245 * v6266)
  t193 = (v6297 + v5789)
  t194 = (v6320 ^ v6322)
  t195 = (v6324 * v6322)
  t196 = (v6335 >> 0x3c)
  t197 = (v6344 >> 0x20)
  t198 = zext<?>(v6355)
  t199 = (v6348 >> (zext<64>(extract<7:0>(v6337)) & 0x3f))
  t200 = (v6358 ^ v6331)
  t201 = (v6371 * v6322)
  t202 = (v6378 ^ v5914)
  t203 = (v6400 - v5298)
  t204 = (v6434 + v6426)
  t205 = (v6030 + v3707)
  t206 = (v6460 + v6452)
  t207 = (v6605 * v6284)
  t208 = (v6677 & v6679)
  t209 = (v6649 & v6679)
  t210 = (v6695 >> 0x29)
  t211 = zext<?>(v6715)
  t212 = zext<?>(v6731)
  t213 = zext<?>(v6755)
  t214 = (v6756 << 0x29)
  t215 = zext<?>(v6797)
  t216 = zext<?>(v6805)
  t217 = (v6818 - v6788)
  t218 = zext<?>(v6865)
  t219 = (v6900 >> 0x18)
  t220 = zext<?>(v6909)
  t221 = zext<?>(v6912)
  t222 = concat(0x0, (((~(v6929) & ~(v6933)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6954)
  t225 = zext<?>(v6965)
  t226 = zext<?>(v6973)
  t227 = zext<?>(v6982)
  t228 = zext<?>(v6991)
  t229 = (v6983 << 0x18)
  t230 = (v6638 >> 0x30)
  t231 = zext<?>(v7040)
  t232 = concat(0x0, (((~(v7057) & ~(v7061)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7082)
  t234 = concat(0x0, ((v7103 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7107)
  t236 = zext<?>(v7115)
  t237 = concat(0x0, (((~(v7132) & ~(v7136)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7181)
  t239 = zext<?>(v7190)
  t240 = concat(0x0, ((v7211 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7215)
  t242 = zext<?>(v7223)
  t243 = zext<?>(v7231)
  t244 = zext<?>(v7240)
  t245 = zext<?>(v7249)
  t246 = zext<?>(v7258)
  t247 = (v7006 & v7267)
  t248 = (v7259 << 0x30)
  t249 = (v7269 - v6788)
  t250 = (v7293 + v7276)
  t251 = (v7309 + v7325)
  t252 = (v7315 - v7325)
  t253 = (v7337 * v7345)
  t254 = (v7347 + v7329)
  t255 = -(v7372)
  t256 = (v7406 - v7390)
  t257 = (v7390 + v7416)
  t258 = (v7398 - v7416)
  t259 = (v7428 * v7345)
  t260 = (v7436 + v7420)
  t261 = (v7463 * v7471)
  t262 = (v7516 * v7527)
  t263 = (v7562 * v7471)
  t264 = (v7595 - v7593)
  t265 = (v7605 + v7597)
  t266 = (v7607 * v7507)
  t267 = (v7630 + v7624)
  t268 = (v7617 - v7638)
  t269 = (v7654 + v7646)
  t270 = (v7685 - v7677)
  t271 = (v7695 + v7677)
  t272 = (v7730 + v5688)
  t273 = (v7768 - v7746)
  t274 = (v7788 + v7786)
  t275 = (v7883 * v7507)
  t276 = (v7873 - v7891)
  t277 = (v7903 + v7895)
  t278 = (v7925 + v7917)
  t279 = (v7947 + v7891)
  t280 = (v7979 + v7971)
  t281 = (v7981 + v7140)
  t282 = (v8163 * v8161)
  t283 = (v8169 >> 0x20)
  t284 = (v8178 >> 0x3c)
  t285 = (v8171 >> (zext<64>(extract<7:0>(v8180)) & 0x3f))
  t286 = (v8187 ^ v8165)
  t287 = (v8196 * v8161)
  t288 = (v8203 ^ v8157)
  t289 = (v8159 << 0x30)
  t290 = (v8214 | v8053)
  t291 = (v8228 * v8207)
  t292 = -(v8230)
  t293 = (v8246 * v8207)
  t294 = (v8252 ^ v8157)
  t295 = (v8254 ^ v8248)
  t296 = (v8268 * v8207)
  t297 = (v8274 - v8270)
  t298 = extract<63:56>(v2048)
  t299 = extract<55:48>(v2048)
  t300 = extract<47:40>(v2048)
  t301 = extract<39:32>(v2048)
  t302 = extract<31:24>(v2048)
  t303 = extract<23:16>(v2048)
  t304 = extract<15:8>(v2048)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2057)
  t355 = extract<55:48>(v2057)
  t356 = extract<47:40>(v2057)
  t357 = extract<39:32>(v2057)
  t358 = extract<31:24>(v2057)
  t359 = extract<23:16>(v2057)
  t360 = extract<15:8>(v2057)
  t361 = extract<63:56>(v2403)
  t362 = extract<55:48>(v2403)
  t363 = extract<47:40>(v2403)
  t364 = extract<39:32>(v2403)
  t365 = extract<31:24>(v2403)
  t366 = extract<23:16>(v2403)
  t367 = extract<15:8>(v2403)
  t368 = extract<63:56>(v2059)
  t369 = extract<55:48>(v2059)
  t370 = extract<47:40>(v2059)
  t371 = extract<39:32>(v2059)
  t372 = extract<31:24>(v2059)
  t373 = extract<23:16>(v2059)
  t374 = extract<15:8>(v2059)
  t375 = extract<63:56>(v2049)
  t376 = extract<55:48>(v2049)
  t377 = extract<47:40>(v2049)
  t378 = extract<39:32>(v2049)
  t379 = extract<31:24>(v2049)
  t380 = extract<23:16>(v2049)
  t381 = extract<15:8>(v2049)
  t382 = extract<31:0>(v2807)
  t383 = (v2902 & 0xffffff)
  t384 = extract<31:0>(v2950)
  t385 = -(v2907)
  t386 = (v3000 + extract<31:0>(v3024))
  t387 = (v3043 & 0xffffff)
  t388 = -(v3086)
  t389 = (extract<31:0>(v2950) + extract<31:0>(v3024))
  t390 = (v3151 & 0xffffff)
  t391 = (extract<31:0>(v3174) & extract<31:0>(v3024))
  t392 = (v3176 | extract<31:0>(v3149))
  t393 = extract<31:0>(v3104)
  t394 = (v3267 + v3184)
  t395 = extract<63:56>(v3316)
  t396 = extract<55:48>(v3316)
  t397 = extract<47:40>(v3316)
  t398 = extract<39:32>(v3316)
  t399 = extract<31:24>(v3316)
  t400 = extract<23:16>(v3316)
  t401 = extract<15:8>(v3316)
  t402 = (extract<31:0>(v3596) + zext<?>(v3605))
  t403 = extract<63:56>(v3650)
  t404 = extract<55:48>(v3650)
  t405 = extract<47:40>(v3650)
  t406 = extract<39:32>(v3650)
  t407 = extract<31:24>(v3650)
  t408 = extract<23:16>(v3650)
  t409 = extract<15:8>(v3650)
  t410 = extract<63:56>(v3720)
  t411 = extract<55:48>(v3720)
  t412 = extract<47:40>(v3720)
  t413 = extract<39:32>(v3720)
  t414 = extract<31:24>(v3720)
  t415 = extract<23:16>(v3720)
  t416 = extract<15:8>(v3720)
  t417 = extract<63:56>(v3733)
  t418 = extract<55:48>(v3733)
  t419 = extract<47:40>(v3733)
  t420 = extract<39:32>(v3733)
  t421 = extract<31:24>(v3733)
  t422 = extract<23:16>(v3733)
  t423 = extract<15:8>(v3733)
  t424 = extract<63:56>(v3746)
  t425 = extract<55:48>(v3746)
  t426 = extract<47:40>(v3746)
  t427 = extract<39:32>(v3746)
  t428 = extract<31:24>(v3746)
  t429 = extract<23:16>(v3746)
  t430 = extract<15:8>(v3746)
  t431 = extract<63:56>(v3761)
  t432 = extract<55:48>(v3761)
  t433 = extract<47:40>(v3761)
  t434 = extract<39:32>(v3761)
  t435 = extract<31:24>(v3761)
  t436 = extract<23:16>(v3761)
  t437 = extract<15:8>(v3761)
  t438 = extract<63:56>(v3774)
  t439 = extract<55:48>(v3774)
  t440 = extract<47:40>(v3774)
  t441 = extract<39:32>(v3774)
  t442 = extract<31:24>(v3774)
  t443 = extract<23:16>(v3774)
  t444 = extract<15:8>(v3774)
  t445 = extract<63:56>(v3787)
  t446 = extract<55:48>(v3787)
  t447 = extract<47:40>(v3787)
  t448 = extract<39:32>(v3787)
  t449 = extract<31:24>(v3787)
  t450 = extract<23:16>(v3787)
  t451 = extract<15:8>(v3787)
  t452 = extract<63:56>(v3800)
  t453 = extract<55:48>(v3800)
  t454 = extract<47:40>(v3800)
  t455 = extract<39:32>(v3800)
  t456 = extract<31:24>(v3800)
  t457 = extract<23:16>(v3800)
  t458 = extract<15:8>(v3800)
  t459 = extract<31:0>(v4726)
  t460 = extract<31:0>(v4817)
  t461 = extract<31:0>(v4889)
  t462 = extract<63:56>(v2807)
  t463 = extract<55:48>(v2807)
  t464 = extract<47:40>(v2807)
  t465 = extract<39:32>(v2807)
  t466 = extract<31:24>(v2807)
  t467 = extract<23:16>(v2807)
  t468 = extract<15:8>(v2807)
  t469 = extract<31:0>(v5021)
  t470 = (v5067 - v5074)
  t471 = extract<31:0>(v5112)
  t472 = (((v4989 == 1) ? 0x1 : 0x0) & 0x1)
  t473 = zext<?>(v5140)
  t474 = (extract<31:0>(v5093) & v5141)
  t475 = extract<63:56>(v5145)
  t476 = extract<55:48>(v5145)
  t477 = extract<47:40>(v5145)
  t478 = extract<39:32>(v5145)
  t479 = extract<31:24>(v5144)
  t480 = extract<23:16>(v5144)
  t481 = extract<15:8>(v5144)
  t482 = extract<63:56>(v5174)
  t483 = extract<55:48>(v5174)
  t484 = extract<47:40>(v5174)
  t485 = extract<39:32>(v5174)
  t486 = extract<31:24>(v5174)
  t487 = extract<23:16>(v5174)
  t488 = extract<15:8>(v5174)
  t489 = extract<31:0>(v5245)
  t490 = extract<31:0>(v5317)
  t491 = extract<31:0>(v5393)
  t492 = extract<31:0>(v5538)
  t493 = (v5584 - v5591)
  t494 = extract<31:0>(v5629)
  t495 = extract<63:56>(v5688)
  t496 = extract<55:48>(v5688)
  t497 = extract<47:40>(v5688)
  t498 = extract<39:32>(v5688)
  t499 = extract<31:24>(v5688)
  t500 = extract<23:16>(v5688)
  t501 = extract<15:8>(v5688)
  t502 = extract<63:56>(v5298)
  t503 = extract<55:48>(v5298)
  t504 = extract<47:40>(v5298)
  t505 = extract<39:32>(v5298)
  t506 = extract<31:24>(v5298)
  t507 = extract<23:16>(v5298)
  t508 = extract<15:8>(v5298)
  t509 = extract<31:0>(v5806)
  t510 = extract<31:0>(v5886)
  t511 = extract<31:0>(v5953)
  t512 = extract<31:0>(v6091)
  t513 = (v6137 - v6144)
  t514 = extract<63:56>(v6266)
  t515 = extract<55:48>(v6266)
  t516 = extract<47:40>(v6266)
  t517 = extract<39:32>(v6266)
  t518 = extract<63:56>(v6236)
  t519 = extract<55:48>(v6236)
  t520 = extract<47:40>(v6236)
  t521 = extract<39:32>(v6236)
  t522 = extract<63:56>(v6301)
  t523 = extract<55:48>(v6301)
  t524 = extract<47:40>(v6301)
  t525 = extract<39:32>(v6301)
  t526 = extract<31:24>(v6301)
  t527 = extract<23:16>(v6301)
  t528 = extract<15:8>(v6301)
  t529 = extract<31:0>(v6337)
  t530 = extract<63:56>(v6382)
  t531 = extract<55:48>(v6382)
  t532 = extract<47:40>(v6382)
  t533 = extract<39:32>(v6382)
  t534 = extract<31:24>(v6382)
  t535 = extract<23:16>(v6382)
  t536 = extract<15:8>(v6382)
  t537 = extract<63:56>(v6474)
  t538 = extract<55:48>(v6474)
  t539 = extract<47:40>(v6474)
  t540 = extract<39:32>(v6474)
  t541 = extract<31:24>(v6474)
  t542 = extract<23:16>(v6474)
  t543 = extract<15:8>(v6474)
  t544 = extract<63:56>(v6617)
  t545 = extract<55:48>(v6617)
  t546 = extract<47:40>(v6617)
  t547 = extract<39:32>(v6617)
  t548 = extract<31:24>(v6617)
  t549 = extract<23:16>(v6617)
  t550 = extract<15:8>(v6617)
  t551 = extract<31:0>(v6697)
  t552 = (v6688 - v6681)
  t553 = (extract<31:0>(v6697) + zext<?>(v6725))
  t554 = (v6731 - (v6715 + zext<?>(v6749)))
  t555 = extract<31:0>(v6638)
  t556 = extract<63:56>(v6820)
  t557 = extract<55:48>(v6820)
  t558 = extract<47:40>(v6820)
  t559 = extract<39:32>(v6820)
  t560 = extract<31:24>(v6820)
  t561 = extract<23:16>(v6820)
  t562 = extract<15:8>(v6820)
  t563 = (v6805 & 0xffffff)
  t564 = extract<31:0>(v6902)
  t565 = -(v6865)
  t566 = (v6909 + extract<31:0>(v6935))
  t567 = (v6954 & 0xffffff)
  t568 = (v6954 - v6912)
  t569 = (v6973 - extract<31:0>(v6952))
  t570 = (0xffffff & v6982)
  t571 = extract<63:56>(v7020)
  t572 = extract<55:48>(v7020)
  t573 = extract<47:40>(v7020)
  t574 = extract<39:32>(v7020)
  t575 = extract<31:24>(v7020)
  t576 = extract<23:16>(v7020)
  t577 = extract<15:8>(v7020)
  t578 = extract<31:0>(v7020)
  t579 = -(v6965)
  t580 = (extract<31:0>(v6902) + extract<31:0>(v6935))
  t581 = (v7082 & 0xffffff)
  t582 = (extract<31:0>(v7105) & extract<31:0>(v6935))
  t583 = (v7107 | extract<31:0>(v7063))
  t584 = (v6991 - v6965)
  t585 = extract<63:56>(v7140)
  t586 = extract<55:48>(v7140)
  t587 = extract<47:40>(v7140)
  t588 = extract<39:32>(v7140)
  t589 = extract<31:24>(v7140)
  t590 = extract<23:16>(v7140)
  t591 = extract<15:8>(v7140)
  t592 = extract<63:56>(v7153)
  t593 = extract<55:48>(v7153)
  t594 = extract<47:40>(v7153)
  t595 = extract<39:32>(v7153)
  t596 = extract<31:24>(v7153)
  t597 = extract<23:16>(v7153)
  t598 = extract<15:8>(v7153)
  t599 = extract<63:56>(v7166)
  t600 = extract<55:48>(v7166)
  t601 = extract<47:40>(v7166)
  t602 = extract<39:32>(v7166)
  t603 = extract<31:24>(v7166)
  t604 = extract<23:16>(v7166)
  t605 = extract<15:8>(v7166)
  t606 = (v6912 + extract<31:0>(v6952))
  t607 = -(v7181)
  t608 = (v7190 & 0xffffff)
  t609 = (extract<31:0>(v7213) & extract<31:0>(v6952))
  t610 = (v7215 | extract<31:0>(v7179))
  t611 = (v7223 + v7040)
  t612 = (v7240 + v7115)
  t613 = (v7249 - v7231)
  t614 = extract<63:56>(v7351)
  t615 = extract<55:48>(v7351)
  t616 = extract<47:40>(v7351)
  t617 = extract<39:32>(v7351)
  t618 = extract<31:24>(v7351)
  t619 = extract<23:16>(v7351)
  t620 = extract<15:8>(v7351)
  t621 = extract<63:56>(v7440)
  t622 = extract<55:48>(v7440)
  t623 = extract<47:40>(v7440)
  t624 = extract<39:32>(v7440)
  t625 = extract<31:24>(v7440)
  t626 = extract<23:16>(v7440)
  t627 = extract<15:8>(v7440)
  t628 = extract<63:56>(v7477)
  t629 = extract<55:48>(v7477)
  t630 = extract<47:40>(v7477)
  t631 = extract<39:32>(v7477)
  t632 = extract<31:24>(v7477)
  t633 = extract<23:16>(v7477)
  t634 = extract<15:8>(v7477)
  t635 = extract<63:56>(v7539)
  t636 = extract<55:48>(v7539)
  t637 = extract<47:40>(v7539)
  t638 = extract<39:32>(v7539)
  t639 = extract<31:24>(v7539)
  t640 = extract<23:16>(v7539)
  t641 = extract<15:8>(v7539)
  t642 = extract<63:56>(v7574)
  t643 = extract<55:48>(v7574)
  t644 = extract<47:40>(v7574)
  t645 = extract<39:32>(v7574)
  t646 = extract<31:24>(v7574)
  t647 = extract<23:16>(v7574)
  t648 = extract<15:8>(v7574)
  t649 = extract<63:56>(v7711)
  t650 = extract<55:48>(v7711)
  t651 = extract<47:40>(v7711)
  t652 = extract<39:32>(v7711)
  t653 = extract<31:24>(v7711)
  t654 = extract<23:16>(v7711)
  t655 = extract<15:8>(v7711)
  t656 = extract<63:56>(v8035)
  t657 = extract<55:48>(v8035)
  t658 = extract<47:40>(v8035)
  t659 = extract<39:32>(v8035)
  t660 = extract<31:24>(v8035)
  t661 = extract<23:16>(v8035)
  t662 = extract<15:8>(v8035)
  t663 = extract<63:56>(v8043)
  t664 = extract<55:48>(v8043)
  t665 = extract<47:40>(v8043)
  t666 = extract<39:32>(v8043)
  t667 = extract<31:24>(v8043)
  t668 = extract<23:16>(v8043)
  t669 = extract<15:8>(v8043)
  t670 = extract<63:56>(v8075)
  t671 = extract<55:48>(v8075)
  t672 = extract<47:40>(v8075)
  t673 = extract<39:32>(v8075)
  t674 = extract<31:24>(v8075)
  t675 = extract<23:16>(v8075)
  t676 = extract<15:8>(v8075)
  t677 = extract<63:56>(v8073)
  t678 = extract<55:48>(v8073)
  t679 = extract<47:40>(v8073)
  t680 = extract<39:32>(v8073)
  t681 = extract<31:24>(v8073)
  t682 = extract<23:16>(v8073)
  t683 = extract<15:8>(v8073)
  t684 = extract<7:0>(v8221)
  t685 = (0x2 * extract<7:0>(v8221))
  t686 = (0x3 * extract<7:0>(v8221))
  t687 = (0x4 * extract<7:0>(v8221))
  t688 = (0x5 * extract<7:0>(v8221))
  t689 = (0x6 * extract<7:0>(v8221))
  t690 = (0x7 * extract<7:0>(v8221))
  t691 = (0x8 * extract<7:0>(v8221))
  t692 = (0x9 * extract<7:0>(v8221))
  t693 = (0xa * extract<7:0>(v8221))
  t694 = (0xb * extract<7:0>(v8221))
  t695 = (0xc * extract<7:0>(v8221))
  t696 = (0xd * extract<7:0>(v8221))
  t697 = (0xe * extract<7:0>(v8221))
  t698 = (0xf * extract<7:0>(v8221))
  t699 = (0x10 * extract<7:0>(v8221))
  t700 = (0x11 * extract<7:0>(v8221))
  t701 = (0x12 * extract<7:0>(v8221))
  t702 = (0x13 * extract<7:0>(v8221))
  t703 = (0x14 * extract<7:0>(v8221))
  t704 = (0x15 * extract<7:0>(v8221))
  t705 = (0x16 * extract<7:0>(v8221))
  t706 = (0x17 * extract<7:0>(v8221))
  t707 = (0x18 * extract<7:0>(v8221))
  t708 = (0x19 * extract<7:0>(v8221))
  t709 = (0x1a * extract<7:0>(v8221))
  t710 = (0x1b * extract<7:0>(v8221))
  t711 = (0x1c * extract<7:0>(v8221))
  t712 = (0x1d * extract<7:0>(v8221))
  t713 = (0x1e * extract<7:0>(v8221))
  t714 = (0x1f * extract<7:0>(v8221))
  t715 = (0x20 * extract<7:0>(v8221))
  t716 = (0x21 * extract<7:0>(v8221))
  t717 = (0x22 * extract<7:0>(v8221))
  t718 = (0x23 * extract<7:0>(v8221))
  t719 = (0x24 * extract<7:0>(v8221))
  t720 = (0x25 * extract<7:0>(v8221))
  t721 = (0x26 * extract<7:0>(v8221))
  t722 = (0x27 * extract<7:0>(v8221))
  t723 = (0x28 * extract<7:0>(v8221))
  t724 = (0x29 * extract<7:0>(v8221))
  t725 = (0x2a * extract<7:0>(v8221))
  t726 = (0x2b * extract<7:0>(v8221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14125b698: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14219cb7a: mov rbp, rsp
    rbp = v2770;

    // 0x14219cb88: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14219cb90: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14219cb98: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x14219cbaa: mov rax, rdi
    rax = v2803;

    // 0x14219cbb0: and rdx, rcx
    rdx = t1;

    // 0x14219cbb7: mov rsi, rdi
    rsi = v2803;

    // 0x14219cbc8: mov rax, rcx
    rax = v2805;

    // 0x14219cbcb: shr rax, 0x27
    rax = t2;

    // 0x14219cbd8: add rax, rdx
    rax = v2827;

    // 0x14219cbe7: lea edi, [rax + r13]
    rdi = t3;

    // 0x14219cbeb: mov r9d, edi
    r9 = t3;

    // 0x14219cbee: and r9d, r15d
    r9 = t4;

    // 0x14219cbf8: sub edi, edx
    rdi = t3;

    // 0x14219cbfa: and edi, r15d
    rdi = t5;

    // 0x14219cbfd: mov rsi, r13
    rsi = v2807;

    // 0x14219cc00: shr rsi, 0x18
    rsi = t6;

    // 0x14219cc04: mov r8, rax
    r8 = v2883;

    // 0x14219cc0b: mov r10, r13
    r10 = v2807;

    // 0x14219cc0e: shr r10, 0x17
    r10 = t7;

    // 0x14219cc12: mov rdx, rax
    rdx = v2883;

    // 0x14219cc22: add r8d, esi
    r8 = t8;

    // 0x14219cc2a: seta bl
    rbx = t9;

    // 0x14219cc37: add r8d, ebx
    r8 = t10;

    // 0x14219cc3a: mov r10d, r8d
    r10 = t10;

    // 0x14219cc3d: sub r8d, edx
    r8 = t10;

    // 0x14219cc40: sub r8d, r14d
    r8 = t10;

    // 0x14219cc43: mov r9d, r8d
    r9 = t10;

    // 0x14219cc46: shl r8, 0x18
    r8 = t11;

    // 0x14219cc4a: or rdi, r8
    rdi = t12;

    // 0x14219cc4d: and r10d, r15d
    r10 = t13;

    // 0x14219cc50: and r9d, r15d
    r9 = t14;

    // 0x14219cc53: mov r12, r13
    r12 = v2807;

    // 0x14219cc56: shr r12, 0x30
    r12 = t15;

    // 0x14219cc5a: mov r8, rax
    r8 = v2883;

    // 0x14219cc6e: seta r15b
    r15 = t16;

    // 0x14219cc72: add esi, ebx
    rsi = t17;

    // 0x14219cc7d: sete r11b
    r11 = t18;

    // 0x14219cc81: and r11d, ebx
    r11 = t19;

    // 0x14219cc84: or r11d, r15d
    r11 = t20;

    // 0x14219cca3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14219cca7: mov r10, qword ptr [rdx + 0x198]
    r10 = v2731;

    // 0x14219ccb2: add r8d, r12d
    r8 = t21;

    // 0x14219ccb5: add r8d, r11d
    r8 = t22;

    // 0x14219ccb8: sub r8d, ebx
    r8 = t22;

    // 0x14219ccbb: shl r8, 0x30
    r8 = t23;

    // 0x14219ccc9: and rdi, rax
    rdi = t24;

    // 0x14219cccc: or rdi, r8
    rdi = t25;

    // 0x14219cccf: mov rdx, rdi
    rdx = v3309;

    // 0x14219cd0f: mov rdi, rsi
    rdi = v3335;

    // 0x14219cd19: mov r8, rsi
    r8 = v3381;

    // 0x14219cd1c: sub r8, rdx
    r8 = t26;

    // 0x14219cd1f: mov rbx, rdx
    rbx = v3316;

    // 0x14219cd3a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2803;

    // 0x14219cd41: mov rdx, r11
    rdx = v3414;

    // 0x14219cd47: and rax, rcx
    rax = t27;

    // 0x14219cd4a: mov r9, r11
    r9 = v3414;

    // 0x14219cd55: shr rcx, 0x25
    rcx = t28;

    // 0x14219cd5d: add rcx, r9
    rcx = v3441;

    // 0x14219cd63: mov r9, rcx
    r9 = v3456;

    // 0x14219cd6e: add rcx, rax
    rcx = v3464;

    // 0x14219cd74: mov r11, rcx
    r11 = v3485;

    // 0x14219cd7a: add r11, r11
    r11 = v3503;

    // 0x14219cd7d: lea rax, [rcx + r13]
    rax = v2807;

    // 0x14219cd81: mov rdx, rax
    rdx = v3518;

    // 0x14219cd84: sub rax, r11
    rax = v3518;

    // 0x14219cd8b: mov r14, rcx
    r14 = v3485;

    // 0x14219cd95: mov r9, r13
    r9 = v2807;

    // 0x14219cd98: shr r9, 0x28
    r9 = t29;

    // 0x14219cd9c: mov r11, rcx
    r11 = v3485;

    // 0x14219cdb3: and rdx, r15
    rdx = t30;

    // 0x14219cdb6: mov r9, r13
    r9 = v2807;

    // 0x14219cdb9: shr r9, 0x29
    r9 = t31;

    // 0x14219cdc0: adc r14d, r9d
    r14 = t32;

    // 0x14219cdc3: and rax, r15
    rax = t33;

    // 0x14219cdc9: sbb r14d, ecx
    r14 = t32;

    // 0x14219cdcc: shl r14, 0x29
    r14 = t34;

    // 0x14219cdd0: or r14, rax
    r14 = t35;

    // 0x14219cde7: mov r9, qword ptr [rbp - 0x50]
    r9 = v2673;

    // 0x14219cdeb: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14219cdf5: sub rcx, r14
    rcx = t36;

    // 0x14219ce02: add rdx, rcx
    rdx = t37;

    // 0x14219ce05: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14219ce0f: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14219ce17: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x14219ce1f: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x14219ce27: mov r11, qword ptr [r9 + 0xc0]
    r11 = v2390;

    // 0x14219ce2e: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x14219ce39: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x14219ce47: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x14219ce52: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14219ce6b: imul rdx, r12
    rdx = v3699;

    // 0x14219ce6f: mov rcx, rsi
    rcx = v3381;

    // 0x14219ce72: sub rcx, r14
    rcx = t38;

    // 0x14219ce75: sub rcx, rdx
    rcx = t39;

    // 0x14219ce78: add rdx, r14
    rdx = t40;

    // 0x14219cead: imul rdx, r12
    rdx = v3890;

    // 0x14219ceb1: mov rcx, rsi
    rcx = v3381;

    // 0x14219ceb7: mov r8, rcx
    r8 = v3904;

    // 0x14219ced7: mov r15, rdi
    r15 = v3379;

    // 0x14219ceda: add r14, r9
    r14 = v3948;

    // 0x14219cefb: mov rdi, r10
    rdi = v3250;

    // 0x14219cf0e: imul r8, r12
    r8 = v4011;

    // 0x14219cf3a: add r9, rdx
    r9 = v4068;

    // 0x14219cf6b: imul rdx, r12
    rdx = v4138;

    // 0x14219cf8f: add r8, rcx
    r8 = v4192;

    // 0x14219cfd3: imul rdx, r12
    rdx = v4251;

    // 0x14219cfeb: mov r9, rbx
    r9 = v3860;

    // 0x14219cfee: xor r9, rsi
    r9 = v4300;

    // 0x14219cff5: mov rdx, r9
    rdx = v4311;

    // 0x14219d002: mov r8, r9
    r8 = v4311;

    // 0x14219d020: mov r9, rbx
    r9 = v3860;

    // 0x14219d023: mov r15, rbx
    r15 = v3860;

    // 0x14219d026: xor r9, rsi
    r9 = v4372;

    // 0x14219d02d: mov rdx, r9
    rdx = v4385;

    // 0x14219d034: mov r11, r9
    r11 = v4385;

    // 0x14219d044: mov r14, r11
    r14 = v4418;

    // 0x14219d051: xor rbx, r11
    rbx = v4427;

    // 0x14219d058: mov rdx, rbx
    rdx = v4436;

    // 0x14219d05f: mov r9, rbx
    r9 = v4436;

    // 0x14219d084: mov r11, r15
    r11 = v4376;

    // 0x14219d08e: xor r11, rsi
    r11 = v4491;

    // 0x14219d095: mov rdx, r11
    rdx = v4513;

    // 0x14219d09c: mov rbx, r11
    rbx = v4513;

    // 0x14219d0f6: mov r11, r15
    r11 = v4376;

    // 0x14219d0f9: xor r11, r9
    r11 = v4626;

    // 0x14219d100: mov rdx, r11
    rdx = v4637;

    // 0x14219d107: mov r14, r11
    r14 = v4637;

    // 0x14219d130: mov r10, rcx
    r10 = v4705;

    // 0x14219d13d: mov r11, r13
    r11 = v2807;

    // 0x14219d140: xor r11, r9
    r11 = t41;

    // 0x14219d143: imul r11, r9
    r11 = t42;

    // 0x14219d147: mov rdx, r11
    rdx = v4720;

    // 0x14219d14a: shr rdx, 0x3c
    rdx = t43;

    // 0x14219d154: mov r8, r11
    r8 = v4720;

    // 0x14219d159: shr r8, cl
    r8 = t44;

    // 0x14219d15c: mov ecx, edx
    rcx = t45;

    // 0x14219d15e: shr r8, cl
    r8 = t46;

    // 0x14219d168: xor r8, r11
    r8 = t47;

    // 0x14219d16b: imul r8, r9
    r8 = t48;

    // 0x14219d179: mov r11, r13
    r11 = v2807;

    // 0x14219d17c: xor r11, r9
    r11 = t49;

    // 0x14219d17f: imul r11, r9
    r11 = t50;

    // 0x14219d183: mov rdx, r11
    rdx = v4811;

    // 0x14219d186: shr rdx, 0x3c
    rdx = t51;

    // 0x14219d18a: mov rbx, r11
    rbx = v4811;

    // 0x14219d18f: shr rbx, cl
    rbx = t52;

    // 0x14219d192: mov ecx, edx
    rcx = t53;

    // 0x14219d194: shr rbx, cl
    rbx = t54;

    // 0x14219d197: xor rbx, r11
    rbx = t55;

    // 0x14219d19a: imul rbx, r9
    rbx = t56;

    // 0x14219d19e: xor rbx, r8
    rbx = t57;

    // 0x14219d1ab: xor r11, rbx
    r11 = t58;

    // 0x14219d1b8: mov rbx, r13
    rbx = v2807;

    // 0x14219d1bb: xor rbx, r9
    rbx = t59;

    // 0x14219d1be: imul rbx, r9
    rbx = t60;

    // 0x14219d1c2: mov rdx, rbx
    rdx = v4883;

    // 0x14219d1c5: shr rdx, 0x3c
    rdx = t61;

    // 0x14219d1c9: mov r14, rbx
    r14 = v4883;

    // 0x14219d1ce: shr r14, cl
    r14 = t62;

    // 0x14219d1d1: mov ecx, edx
    rcx = t63;

    // 0x14219d1d3: shr r14, cl
    r14 = t64;

    // 0x14219d1d6: xor r14, rbx
    r14 = t65;

    // 0x14219d1d9: imul r14, r9
    r14 = t66;

    // 0x14219d1dd: xor r14, r8
    r14 = t67;

    // 0x14219d1ea: xor rcx, r14
    rcx = t68;

    // 0x14219d201: sub r9, rsi
    r9 = v4957;

    // 0x14219d20e: imul r9, rdx
    r9 = v4959;

    // 0x14219d212: or rcx, r11
    rcx = t69;

    // 0x14219d215: sete bl
    rbx = t70;

    // 0x14219d222: mov r14, r13
    r14 = v2807;

    // 0x14219d22c: xor r14, r11
    r14 = t71;

    // 0x14219d22f: imul r14, r11
    r14 = t72;

    // 0x14219d233: mov rdx, r14
    rdx = v5015;

    // 0x14219d236: shr rdx, 0x3c
    rdx = t73;

    // 0x14219d23a: mov r15, r14
    r15 = v5015;

    // 0x14219d23f: shr r15, cl
    r15 = t74;

    // 0x14219d242: mov ecx, edx
    rcx = t75;

    // 0x14219d244: shr r15, cl
    r15 = t76;

    // 0x14219d247: and bl, r12b
    rbx = t77;

    // 0x14219d24a: xor r15, r14
    r15 = t78;

    // 0x14219d24d: imul r15, r11
    r15 = t79;

    // 0x14219d251: xor r15, r8
    r15 = t80;

    // 0x14219d263: sete dl
    rdx = t81;

    // 0x14219d266: mov r14, rdx
    r14 = v5091;

    // 0x14219d273: mov r11, r13
    r11 = v2807;

    // 0x14219d276: xor r11, r10
    r11 = t82;

    // 0x14219d279: imul r11, r10
    r11 = t83;

    // 0x14219d27d: mov rdx, r11
    rdx = v5106;

    // 0x14219d280: shr rdx, 0x3c
    rdx = t84;

    // 0x14219d284: mov r15, r11
    r15 = v5106;

    // 0x14219d289: shr r15, cl
    r15 = t85;

    // 0x14219d28c: mov ecx, edx
    rcx = t86;

    // 0x14219d28e: shr r15, cl
    r15 = t87;

    // 0x14219d291: movzx eax, bl
    rax = t88;

    // 0x14219d294: and r14d, eax
    r14 = t89;

    // 0x14219d29e: xor r15, r11
    r15 = t90;

    // 0x14219d2a1: imul r15, r10
    r15 = t91;

    // 0x14219d2a5: xor r15, r8
    r15 = t92;

    // 0x14219d2af: add r9, rsi
    r9 = v4980;

    // 0x14219d2b2: mov rax, r15
    rax = v5174;

    // 0x14219d2b5: sub rax, r9
    rax = t93;

    // 0x14219d2c2: add rcx, rax
    rcx = t94;

    // 0x14219d2c5: imul rcx, r14
    rcx = t95;

    // 0x14219d2c9: mov r8, rcx
    r8 = v5220;

    // 0x14219d2d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3720;

    // 0x14219d2da: mov rbx, rsi
    rbx = v5228;

    // 0x14219d2dd: xor rbx, r11
    rbx = t96;

    // 0x14219d2e0: imul rbx, r11
    rbx = t97;

    // 0x14219d2e4: mov rdx, rbx
    rdx = v5239;

    // 0x14219d2e7: shr rdx, 0x3c
    rdx = t98;

    // 0x14219d2f1: mov r10, rbx
    r10 = v5239;

    // 0x14219d2f6: shr r10, cl
    r10 = t99;

    // 0x14219d2f9: mov ecx, edx
    rcx = t100;

    // 0x14219d2fb: shr r10, cl
    r10 = t101;

    // 0x14219d2fe: add r8, r9
    r8 = t102;

    // 0x14219d301: mov r15, r8
    r15 = v5290;

    // 0x14219d30e: mov r14, rsi
    r14 = v5228;

    // 0x14219d311: xor r14, r9
    r14 = t103;

    // 0x14219d314: imul r14, r9
    r14 = t104;

    // 0x14219d318: mov rdx, r14
    rdx = v5311;

    // 0x14219d31b: shr rdx, 0x3c
    rdx = t105;

    // 0x14219d31f: mov r8, r14
    r8 = v5311;

    // 0x14219d324: shr r8, cl
    r8 = t106;

    // 0x14219d327: mov ecx, edx
    rcx = t107;

    // 0x14219d329: shr r8, cl
    r8 = t108;

    // 0x14219d32c: xor r10, rbx
    r10 = t109;

    // 0x14219d32f: imul r10, r11
    r10 = t110;

    // 0x14219d333: xor r8, r14
    r8 = t111;

    // 0x14219d336: imul r8, r9
    r8 = t112;

    // 0x14219d33a: xor r10, r8
    r10 = t113;

    // 0x14219d347: mov r14, rsi
    r14 = v5228;

    // 0x14219d34a: mov r11, rsi
    r11 = v5228;

    // 0x14219d34d: xor r11, r9
    r11 = t114;

    // 0x14219d350: imul r11, r9
    r11 = t115;

    // 0x14219d354: mov rdx, r11
    rdx = v5387;

    // 0x14219d357: shr rdx, 0x3c
    rdx = t116;

    // 0x14219d35b: mov rbx, r11
    rbx = v5387;

    // 0x14219d360: shr rbx, cl
    rbx = t117;

    // 0x14219d363: mov ecx, edx
    rcx = t118;

    // 0x14219d365: shr rbx, cl
    rbx = t119;

    // 0x14219d372: xor rcx, r10
    rcx = t120;

    // 0x14219d375: xor rbx, r11
    rbx = t121;

    // 0x14219d378: imul rbx, r9
    rbx = t122;

    // 0x14219d37c: xor rbx, r8
    rbx = t123;

    // 0x14219d389: xor rdx, rbx
    rdx = t124;

    // 0x14219d396: mov r12, rdi
    r12 = v3999;

    // 0x14219d399: mov rdi, qword ptr [rbp - 8]
    rdi = v3960;

    // 0x14219d3aa: sub r9, r15
    r9 = t125;

    // 0x14219d3b8: mov r13, r9
    r13 = v5506;

    // 0x14219d3bb: or rdx, rcx
    rdx = t126;

    // 0x14219d3be: sete bl
    rbx = t127;

    // 0x14219d3cb: mov r10, r14
    r10 = v5376;

    // 0x14219d3ce: xor r10, r9
    r10 = t128;

    // 0x14219d3d1: imul r10, r9
    r10 = t129;

    // 0x14219d3d5: mov rdx, r10
    rdx = v5532;

    // 0x14219d3d8: shr rdx, 0x3c
    rdx = t130;

    // 0x14219d3dc: mov r11, r10
    r11 = v5532;

    // 0x14219d3e1: shr r11, cl
    r11 = t131;

    // 0x14219d3e4: mov ecx, edx
    rcx = t132;

    // 0x14219d3e6: shr r11, cl
    r11 = t133;

    // 0x14219d3ec: xor r11, r10
    r11 = t134;

    // 0x14219d3ef: imul r11, r9
    r11 = t135;

    // 0x14219d3f3: xor r11, r8
    r11 = t136;

    // 0x14219d405: sete dl
    rdx = t137;

    // 0x14219d408: mov rsi, rdx
    rsi = v5608;

    // 0x14219d415: mov r9, r14
    r9 = v5376;

    // 0x14219d418: xor r9, rdi
    r9 = t138;

    // 0x14219d41b: imul r9, rdi
    r9 = t139;

    // 0x14219d41f: mov rdx, r9
    rdx = v5623;

    // 0x14219d422: shr rdx, 0x3c
    rdx = t140;

    // 0x14219d426: mov r10, r9
    r10 = v5623;

    // 0x14219d42b: shr r10, cl
    r10 = t141;

    // 0x14219d42e: mov ecx, edx
    rcx = t142;

    // 0x14219d430: shr r10, cl
    r10 = t143;

    // 0x14219d43c: xor r10, r9
    r10 = t144;

    // 0x14219d43f: imul r10, rdi
    r10 = t145;

    // 0x14219d443: xor r10, r8
    r10 = t146;

    // 0x14219d44d: mov rax, r10
    rax = v5688;

    // 0x14219d450: sub rax, r15
    rax = t147;

    // 0x14219d45a: sub rax, r13
    rax = v5708;

    // 0x14219d45d: mov rdi, r13
    rdi = v5510;

    // 0x14219d46e: add rcx, rax
    rcx = t148;

    // 0x14219d475: mov r9, rcx
    r9 = v5758;

    // 0x14219d496: mov r13, qword ptr [rbp - 0x30]
    r13 = v3746;

    // 0x14219d49a: mov r11, r13
    r11 = v5789;

    // 0x14219d49d: xor r11, r8
    r11 = t149;

    // 0x14219d4a0: imul r11, r8
    r11 = t150;

    // 0x14219d4a4: mov rdx, r11
    rdx = v5800;

    // 0x14219d4a7: shr rdx, 0x3c
    rdx = t151;

    // 0x14219d4ba: mov r10, r11
    r10 = v5800;

    // 0x14219d4bf: shr r10, cl
    r10 = t152;

    // 0x14219d4c2: mov ecx, edx
    rcx = t153;

    // 0x14219d4c4: shr r10, cl
    r10 = t154;

    // 0x14219d4c7: xor r10, r11
    r10 = t155;

    // 0x14219d4d4: mov r14, r13
    r14 = v5789;

    // 0x14219d4d7: xor r14, rbx
    r14 = t156;

    // 0x14219d4da: imul r14, rbx
    r14 = t157;

    // 0x14219d4de: mov rdx, r14
    rdx = v5880;

    // 0x14219d4e1: shr rdx, 0x3c
    rdx = t158;

    // 0x14219d4e5: mov r11, r14
    r11 = v5880;

    // 0x14219d4ea: shr r11, cl
    r11 = t159;

    // 0x14219d4ed: mov ecx, edx
    rcx = t160;

    // 0x14219d4ef: shr r11, cl
    r11 = t161;

    // 0x14219d4f2: imul r10, r8
    r10 = t162;

    // 0x14219d4f6: xor r11, r14
    r11 = t163;

    // 0x14219d4f9: imul r11, rbx
    r11 = t164;

    // 0x14219d4fd: xor r11, r10
    r11 = t165;

    // 0x14219d50a: mov rbx, r13
    rbx = v5789;

    // 0x14219d50d: xor rbx, r8
    rbx = t166;

    // 0x14219d510: imul rbx, r8
    rbx = t167;

    // 0x14219d514: mov rdx, rbx
    rdx = v5947;

    // 0x14219d517: shr rdx, 0x3c
    rdx = t168;

    // 0x14219d51b: mov r14, rbx
    r14 = v5947;

    // 0x14219d520: shr r14, cl
    r14 = t169;

    // 0x14219d523: mov ecx, edx
    rcx = t170;

    // 0x14219d525: shr r14, cl
    r14 = t171;

    // 0x14219d532: xor rcx, r11
    rcx = t172;

    // 0x14219d535: xor r14, rbx
    r14 = t173;

    // 0x14219d538: imul r14, r8
    r14 = t174;

    // 0x14219d53c: xor r14, r10
    r14 = t175;

    // 0x14219d549: xor rdx, r14
    rdx = t176;

    // 0x14219d558: add r11, r15
    r11 = v5298;

    // 0x14219d565: sub r15, r11
    r15 = t177;

    // 0x14219d577: or rdx, rcx
    rdx = t178;

    // 0x14219d57a: sete r8b
    r8 = t179;

    // 0x14219d588: mov rdx, r13
    rdx = v5789;

    // 0x14219d58b: xor rdx, r14
    rdx = t180;

    // 0x14219d58e: imul rdx, r14
    rdx = t181;

    // 0x14219d592: mov rax, rdx
    rax = v6085;

    // 0x14219d595: shr rax, 0x3c
    rax = t182;

    // 0x14219d599: mov r12, rdx
    r12 = v6085;

    // 0x14219d59e: shr r12, cl
    r12 = t183;

    // 0x14219d5a1: mov ecx, eax
    rcx = t184;

    // 0x14219d5a3: shr r12, cl
    r12 = t185;

    // 0x14219d5a6: xor r12, rdx
    r12 = t186;

    // 0x14219d5a9: imul r12, r14
    r12 = t187;

    // 0x14219d5b0: xor r12, r10
    r12 = t188;

    // 0x14219d5c5: sete cl
    rcx = t189;

    // 0x14219d5ce: mov dl, byte ptr [rbp - 0x28]
    rdx = t190;

    // 0x14219d5d1: or dl, byte ptr [rbp - 0x48]
    rdx = t190;

    // 0x14219d5d4: mov r12, rcx
    r12 = v6160;

    // 0x14219d5de: mov rax, rcx
    rax = v6160;

    // 0x14219d5e1: or rax, rdi
    rax = v6048;

    // 0x14219d5e8: or rax, qword ptr [rbp - 0x80]
    rax = v5493;

    // 0x14219d5f0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5145;

    // 0x14219d5f7: or rcx, qword ptr [rbp - 8]
    rcx = v6227;

    // 0x14219d5fb: or rcx, rax
    rcx = v6229;

    // 0x14219d5fe: mov rax, qword ptr [rbp - 0x58]
    rax = v3733;

    // 0x14219d602: sub rax, r13
    rax = t191;

    // 0x14219d609: mov r8, qword ptr [rbp - 0x78]
    r8 = v4771;

    // 0x14219d613: or rdx, rcx
    rdx = v6236;

    // 0x14219d61d: mov r9, rcx
    r9 = v6236;

    // 0x14219d627: imul rax, rdx
    rax = t192;

    // 0x14219d62b: add rax, r13
    rax = t193;

    // 0x14219d632: mov rax, r13
    rax = v5789;

    // 0x14219d63f: xor rax, rdi
    rax = t194;

    // 0x14219d642: imul rax, rdi
    rax = t195;

    // 0x14219d646: mov rdx, rax
    rdx = v6331;

    // 0x14219d649: shr rdx, 0x3c
    rdx = t196;

    // 0x14219d64d: mov r13, rax
    r13 = v6331;

    // 0x14219d652: shr r13, cl
    r13 = t197;

    // 0x14219d655: mov ecx, edx
    rcx = t198;

    // 0x14219d657: shr r13, cl
    r13 = t199;

    // 0x14219d664: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3962;

    // 0x14219d66c: xor r13, rax
    r13 = t200;

    // 0x14219d66f: imul r13, rdi
    r13 = t201;

    // 0x14219d673: xor r13, r10
    r13 = t202;

    // 0x14219d67a: mov rax, r13
    rax = v6382;

    // 0x14219d67d: sub rax, qword ptr [rbp - 0xa8]
    rax = t203;

    // 0x14219d684: sub rax, qword ptr [rbp - 0x18]
    rax = v6402;

    // 0x14219d688: sub rax, qword ptr [rbp - 0x20]
    rax = v6410;

    // 0x14219d68c: sub rax, r15
    rax = v6418;

    // 0x14219d699: add rcx, rax
    rcx = t204;

    // 0x14219d69c: add r11, qword ptr [rbp - 0x98]
    r11 = t205;

    // 0x14219d6a3: add r11, r15
    r11 = v6444;

    // 0x14219d6b0: add rax, r11
    rax = t206;

    // 0x14219d6b7: add rax, rcx
    rax = v6462;

    // 0x14219d6be: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5472;

    // 0x14219d6c7: mov rax, rdx
    rax = v6369;

    // 0x14219d6cd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3720;

    // 0x14219d6d1: sub rcx, rax
    rcx = v6513;

    // 0x14219d6d4: mov rsi, r8
    rsi = v6255;

    // 0x14219d6d7: mov r11, r8
    r11 = v6255;

    // 0x14219d6de: mov r8, rcx
    r8 = v6515;

    // 0x14219d6e9: mov rdi, rdx
    rdi = v6369;

    // 0x14219d6ef: sub rdi, rax
    rdi = v6552;

    // 0x14219d6f2: add rax, rsi
    rax = v6527;

    // 0x14219d6f5: sub rdi, rsi
    rdi = v6559;

    // 0x14219d6f8: mov rcx, r8
    rcx = v6531;

    // 0x14219d6fb: sub rcx, rsi
    rcx = v6583;

    // 0x14219d706: add rax, rdi
    rax = v6593;

    // 0x14219d709: sub rcx, rdi
    rcx = v6585;

    // 0x14219d70c: imul rcx, r9
    rcx = t207;

    // 0x14219d710: add rcx, rax
    rcx = v6613;

    // 0x14219d717: mov rcx, rdx
    rcx = v6369;

    // 0x14219d71a: mov r13, qword ptr [rbp - 0x60]
    r13 = v3787;

    // 0x14219d71e: or rcx, r13
    rcx = v6638;

    // 0x14219d721: lea rax, [rdx + r13]
    rax = v6638;

    // 0x14219d725: mov rsi, rax
    rsi = v6647;

    // 0x14219d733: mov rcx, r13
    rcx = v6638;

    // 0x14219d740: and rcx, rdi
    rcx = t208;

    // 0x14219d743: and rsi, rdi
    rsi = t209;

    // 0x14219d746: mov r8, r13
    r8 = v6638;

    // 0x14219d749: shr r8, 0x29
    r8 = t210;

    // 0x14219d74d: mov r9, rdx
    r9 = v6369;

    // 0x14219d757: or ebx, r8d
    rbx = t211;

    // 0x14219d75d: adc r9d, r8d
    r9 = t212;

    // 0x14219d766: sbb r9d, ebx
    r9 = t213;

    // 0x14219d773: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4091;

    // 0x14219d77f: shl r9, 0x29
    r9 = t214;

    // 0x14219d783: or r9, rax
    r9 = v6781;

    // 0x14219d788: or eax, r13d
    rax = t215;

    // 0x14219d78b: lea r10d, [rdx + r13]
    r10 = t216;

    // 0x14219d78f: mov ecx, r10d
    rcx = t216;

    // 0x14219d795: mov rax, qword ptr [rbp - 0x68]
    rax = v3761;

    // 0x14219d799: sub rax, r9
    rax = t217;

    // 0x14219d7b1: and ecx, eax
    rcx = t218;

    // 0x14219d7b6: mov rbx, rdx
    rbx = v6369;

    // 0x14219d7c9: mov r15, r13
    r15 = v6638;

    // 0x14219d7cc: shr r15, 0x18
    r15 = t219;

    // 0x14219d7d0: lea eax, [rbx + r15]
    rax = t220;

    // 0x14219d7d4: or ebx, r15d
    rbx = t221;

    // 0x14219d7db: seta dil
    rdi = t222;

    // 0x14219d7e5: seta r14b
    r14 = t223;

    // 0x14219d7e9: add eax, edi
    rax = t224;

    // 0x14219d7eb: mov ecx, eax
    rcx = t224;

    // 0x14219d7ed: and ecx, r11d
    rcx = t225;

    // 0x14219d7f0: sub eax, ebx
    rax = t226;

    // 0x14219d7f2: sub eax, r14d
    rax = t227;

    // 0x14219d7f5: and r11d, eax
    r11 = t228;

    // 0x14219d7f8: shl rax, 0x18
    rax = t229;

    // 0x14219d7fc: or r10, rax
    r10 = v6999;

    // 0x14219d803: shr r13, 0x30
    r13 = t230;

    // 0x14219d80d: or esi, r13d
    rsi = t231;

    // 0x14219d815: seta al
    rax = t232;

    // 0x14219d822: mov r13, qword ptr [rbp - 0x100]
    r13 = v4204;

    // 0x14219d829: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4281;

    // 0x14219d834: add r15d, edi
    r15 = t233;

    // 0x14219d841: sete r8b
    r8 = t234;

    // 0x14219d845: and r8d, edi
    r8 = t235;

    // 0x14219d848: or r8d, eax
    r8 = t236;

    // 0x14219d850: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14219d854: mov r15, qword ptr [rbp - 0x20]
    r15 = v6474;

    // 0x14219d85c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6617;

    // 0x14219d865: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6301;

    // 0x14219d86e: seta al
    rax = t237;

    // 0x14219d871: add ebx, r14d
    rbx = t238;

    // 0x14219d874: neg ebx
    rbx = t239;

    // 0x14219d87e: sete cl
    rcx = t240;

    // 0x14219d881: and ecx, r14d
    rcx = t241;

    // 0x14219d884: or ecx, eax
    rcx = t242;

    // 0x14219d886: add ecx, esi
    rcx = t243;

    // 0x14219d888: add edx, dword ptr [rbp - 0x60]
    rdx = t244;

    // 0x14219d88b: add edx, r8d
    rdx = t245;

    // 0x14219d88e: sub edx, ecx
    rdx = t246;

    // 0x14219d89a: and r10, rax
    r10 = t247;

    // 0x14219d89d: shl rdx, 0x30
    rdx = t248;

    // 0x14219d8a1: sub r10, r9
    r10 = t249;

    // 0x14219d8a4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6839;

    // 0x14219d8a8: sub r10, rcx
    r10 = v7283;

    // 0x14219d8ab: add r10, rdx
    r10 = t250;

    // 0x14219d8ae: lea rax, [rcx + r9]
    rax = v6788;

    // 0x14219d8b2: mov rdx, rcx
    rdx = v7291;

    // 0x14219d8b5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6820;

    // 0x14219d8b9: sub rcx, rdx
    rcx = v7313;

    // 0x14219d8bc: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4967;

    // 0x14219d8c3: imul r10, rdi
    r10 = v7301;

    // 0x14219d8c7: add rax, r10
    rax = t251;

    // 0x14219d8ca: sub rcx, r10
    rcx = t252;

    // 0x14219d8cd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6236;

    // 0x14219d8d4: imul rcx, rsi
    rcx = t253;

    // 0x14219d8d8: add rcx, rax
    rcx = t254;

    // 0x14219d8e3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2803;

    // 0x14219d8ea: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3650;

    // 0x14219d8f1: sub rcx, rdx
    rcx = t255;

    // 0x14219d8f4: mov rax, rcx
    rax = v7374;

    // 0x14219d8f7: mov r14, qword ptr [rbp - 0x78]
    r14 = v4771;

    // 0x14219d8ff: add rdx, rax
    rdx = v7372;

    // 0x14219d902: sub rcx, rax
    rcx = v7374;

    // 0x14219d905: mov rax, qword ptr [rbp - 0x118]
    rax = v3316;

    // 0x14219d90c: sub rax, rdx
    rax = t256;

    // 0x14219d90f: imul rax, rdi
    rax = v7408;

    // 0x14219d913: add rdx, rax
    rdx = t257;

    // 0x14219d916: sub rcx, rax
    rcx = t258;

    // 0x14219d919: imul rcx, rsi
    rcx = t259;

    // 0x14219d91d: add rcx, rdx
    rcx = t260;

    // 0x14219d928: mov rax, qword ptr [rbp - 0x120]
    rax = v3774;

    // 0x14219d92f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4376;

    // 0x14219d936: sub rax, rcx
    rax = v7459;

    // 0x14219d939: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6266;

    // 0x14219d940: imul rax, rdx
    rax = t261;

    // 0x14219d944: add rax, rcx
    rax = v7473;

    // 0x14219d94f: mov r9, qword ptr [rbp - 8]
    r9 = v5659;

    // 0x14219d953: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6659;

    // 0x14219d957: or rsi, r9
    rsi = v7496;

    // 0x14219d95a: mov r8, qword ptr [rbp - 0x88]
    r8 = v5145;

    // 0x14219d961: or rsi, r8
    rsi = v7507;

    // 0x14219d964: or rsi, qword ptr [rbp - 0x28]
    rsi = v7509;

    // 0x14219d968: mov rax, qword ptr [rbp - 0xe0]
    rax = v2807;

    // 0x14219d96f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3813;

    // 0x14219d976: sub rax, rcx
    rax = v7523;

    // 0x14219d979: imul rsi, rax
    rsi = t262;

    // 0x14219d97d: add rsi, rcx
    rsi = v7535;

    // 0x14219d988: mov rax, qword ptr [rbp - 0x130]
    rax = v3800;

    // 0x14219d98f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6768;

    // 0x14219d993: sub rax, rcx
    rax = v7558;

    // 0x14219d996: imul rax, rdx
    rax = t263;

    // 0x14219d99a: add rax, rcx
    rax = v7570;

    // 0x14219d9a5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4582;

    // 0x14219d9ac: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5174;

    // 0x14219d9b3: sub rcx, rdx
    rcx = t264;

    // 0x14219d9c0: add rax, rcx
    rax = t265;

    // 0x14219d9d1: imul rax, r8
    rax = t266;

    // 0x14219d9d5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3707;

    // 0x14219d9df: add rdx, rax
    rdx = t267;

    // 0x14219d9e2: sub rcx, rdx
    rcx = t268;

    // 0x14219d9ef: add rax, rcx
    rax = t269;

    // 0x14219d9f2: mov r10, qword ptr [rbp - 0x80]
    r10 = v5493;

    // 0x14219d9f6: or r10, r9
    r10 = v7496;

    // 0x14219d9fd: add rax, rdx
    rax = v7638;

    // 0x14219da0a: sub rcx, rax
    rcx = t270;

    // 0x14219da17: add rdx, rax
    rdx = t271;

    // 0x14219da1a: mov r11, qword ptr [rbp - 0x48]
    r11 = v6191;

    // 0x14219da22: add rdx, rcx
    rdx = v7697;

    // 0x14219da37: add rax, qword ptr [rbp - 0xd0]
    rax = t272;

    // 0x14219da42: mov r9, qword ptr [rbp - 0x108]
    r9 = v3759;

    // 0x14219da49: add rax, r9
    rax = v7744;

    // 0x14219da61: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6382;

    // 0x14219da65: sub rdx, rax
    rdx = t273;

    // 0x14219da68: sub rdx, rcx
    rdx = v7770;

    // 0x14219da6b: mov rbx, rdx
    rbx = v7778;

    // 0x14219da78: add rdx, rbx
    rdx = t274;

    // 0x14219da86: add rax, rcx
    rax = v7802;

    // 0x14219da96: add rcx, rdx
    rcx = v7820;

    // 0x14219dac7: add rcx, rdx
    rcx = v7859;

    // 0x14219daca: imul rcx, rdi
    rcx = v7861;

    // 0x14219dade: imul rsi, r8
    rsi = t275;

    // 0x14219dae2: sub rdx, rsi
    rdx = t276;

    // 0x14219daef: add rdi, rdx
    rdi = t277;

    // 0x14219daf6: sub rdx, rdi
    rdx = v7895;

    // 0x14219db03: add r8, rdx
    r8 = t278;

    // 0x14219db0a: add rax, r9
    rax = v7744;

    // 0x14219db10: add rax, rsi
    rax = t279;

    // 0x14219db13: add rax, rdi
    rax = v7955;

    // 0x14219db16: add rax, r8
    rax = v7963;

    // 0x14219db23: add rcx, rax
    rcx = t280;

    // 0x14219db26: add rcx, r15
    rcx = t281;

    // 0x14219db30: pop rbp
    rbp = v2057;

    // 0x1404232af: mov rsp, r12
    rsp = v7138;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7153;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7166;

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
    r9 = v7351;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7440;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7477;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7539;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7574;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8029;

    // 0x14014ff7b: mov rax, rcx
    rax = v8023;

    // 0x14014ff88: mov r10, rsi
    r10 = v8157;

    // 0x14014ff8b: imul r10, r8
    r10 = t282;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8165;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t283;

    // 0x14014ff96: mov rcx, r10
    rcx = v8165;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t284;

    // 0x14014ff9d: shr rbx, cl
    rbx = t285;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8079;

    // 0x14014ffa3: xor rbx, r10
    rbx = t286;

    // 0x14014ffa6: imul rbx, r8
    rbx = t287;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t288;

    // 0x14014ffad: shl rax, 0x30
    rax = t289;

    // 0x14014ffb1: or rax, r9
    rax = t290;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t291;

    // 0x14014ffc9: neg rcx
    rcx = t292;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t293;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t294;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t295;

    // 0x14014fff8: imul rdx, rbx
    rdx = t296;

    // 0x140150003: sub r9, rdx
    r9 = t297;

    // 0x140150006: mov rdx, rax
    rdx = v8221;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee77 = t305;
    *(uint8_t*)0x7fff001fee76 = t306;
    *(uint8_t*)0x7fff001fee75 = t307;
    *(uint8_t*)0x7fff001fee74 = t308;
    *(uint8_t*)0x7fff001fee73 = t309;
    *(uint8_t*)0x7fff001fee72 = t310;
    *(uint8_t*)0x7fff001fee71 = t311;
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
    *(uint8_t*)0x7fff001fee97 = t312;
    *(uint8_t*)0x7fff001fee96 = t313;
    *(uint8_t*)0x7fff001fee95 = t314;
    *(uint8_t*)0x7fff001fee94 = t315;
    *(uint8_t*)0x7fff001fee93 = t316;
    *(uint8_t*)0x7fff001fee92 = t317;
    *(uint8_t*)0x7fff001fee91 = t318;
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
    *(uint8_t*)0x7fff001feecf = t319;
    *(uint8_t*)0x7fff001feece = t320;
    *(uint8_t*)0x7fff001feecd = t321;
    *(uint8_t*)0x7fff001feecc = t322;
    *(uint8_t*)0x7fff001feecb = t323;
    *(uint8_t*)0x7fff001feeca = t324;
    *(uint8_t*)0x7fff001feec9 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001fef2f = t333;
    *(uint8_t*)0x7fff001fef2e = t334;
    *(uint8_t*)0x7fff001fef2d = t335;
    *(uint8_t*)0x7fff001fef2c = t336;
    *(uint8_t*)0x7fff001fef2b = t337;
    *(uint8_t*)0x7fff001fef2a = t338;
    *(uint8_t*)0x7fff001fef29 = t339;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t340;
    *(uint8_t*)0x7fff001fef3e = t341;
    *(uint8_t*)0x7fff001fef3d = t342;
    *(uint8_t*)0x7fff001fef3c = t343;
    *(uint8_t*)0x7fff001fef3b = t344;
    *(uint8_t*)0x7fff001fef3a = t345;
    *(uint8_t*)0x7fff001fef39 = t346;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t347;
    *(uint8_t*)0x7fff001fef46 = t348;
    *(uint8_t*)0x7fff001fef45 = t349;
    *(uint8_t*)0x7fff001fef44 = t350;
    *(uint8_t*)0x7fff001fef43 = t351;
    *(uint8_t*)0x7fff001fef42 = t352;
    *(uint8_t*)0x7fff001fef41 = t353;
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
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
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
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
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
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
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

    // 0x140437e04: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14125b6a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14125b6ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14219cb79: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14219cb84: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14219cbba: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2803;

    // 0x14219cbe7: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t382;

    // 0x14219cbee: and r9d, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x14219cbfa: and edi, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x14219cc22: add r8d, esi
    *(bytes<0>*)<sym> = t384;

    // 0x14219cc27: cmp r14d, r9d
    *(bytes<0>*)<sym> = t385;

    // 0x14219cc30: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cc37: add r8d, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x14219cc4d: and r10d, r15d
    *(bytes<0>*)<sym> = t387;

    // 0x14219cc50: and r9d, r15d
    *(bytes<0>*)<sym> = t387;

    // 0x14219cc6b: cmp r11d, r10d
    *(bytes<0>*)<sym> = t388;

    // 0x14219cc72: add esi, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x14219cc77: test esi, 0xffffff
    *(bytes<0>*)<sym> = t390;

    // 0x14219cc81: and r11d, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x14219cc84: or r11d, r15d
    *(bytes<0>*)<sym> = t392;

    // 0x14219cc89: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cc97: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219ccb2: add r8d, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x14219ccb5: add r8d, r11d
    *(bytes<0>*)<sym> = t394;

    // 0x14219ccde: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbfecc05bb390cf00;

    // 0x14219ccf2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa80762a760efbb4;

    // 0x14219cd03: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa80762a760efbb3;

    // 0x14219cd22: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v3316;

    // 0x14219cdbd: cmp rdx, r11
    *(bytes<0>*)<sym> = v3587;

    // 0x14219cdc0: adc r14d, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x14219cdc6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14219cdd3: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t403;
    *(uint8_t*)0x7fff001fed26 = t404;
    *(uint8_t*)0x7fff001fed25 = t405;
    *(uint8_t*)0x7fff001fed24 = t406;
    *(uint8_t*)0x7fff001fed23 = t407;
    *(uint8_t*)0x7fff001fed22 = t408;
    *(uint8_t*)0x7fff001fed21 = t409;
    *(uint64_t*)0x7fff001fed20 = v3650;

    // 0x14219ce08: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x13;
    *(uint8_t*)0x7fff001fed9e = 0xef;
    *(uint8_t*)0x7fff001fed9d = 0xfd;
    *(uint8_t*)0x7fff001fed9c = 0x13;
    *(uint8_t*)0x7fff001fed9b = 0x1f;
    *(uint8_t*)0x7fff001fed9a = 0x6f;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v3707;

    // 0x14219ce13: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v3720;

    // 0x14219ce1b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t417;
    *(uint8_t*)0x7fff001fedde = t418;
    *(uint8_t*)0x7fff001feddd = t419;
    *(uint8_t*)0x7fff001feddc = t420;
    *(uint8_t*)0x7fff001feddb = t421;
    *(uint8_t*)0x7fff001fedda = t422;
    *(uint8_t*)0x7fff001fedd9 = t423;
    *(uint64_t*)0x7fff001fedd8 = v3733;

    // 0x14219ce23: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t424;
    *(uint8_t*)0x7fff001fee06 = t425;
    *(uint8_t*)0x7fff001fee05 = t426;
    *(uint8_t*)0x7fff001fee04 = t427;
    *(uint8_t*)0x7fff001fee03 = t428;
    *(uint8_t*)0x7fff001fee02 = t429;
    *(uint8_t*)0x7fff001fee01 = t430;
    *(uint64_t*)0x7fff001fee00 = v3746;

    // 0x14219ce35: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t431;
    *(uint8_t*)0x7fff001fedce = t432;
    *(uint8_t*)0x7fff001fedcd = t433;
    *(uint8_t*)0x7fff001fedcc = t434;
    *(uint8_t*)0x7fff001fedcb = t435;
    *(uint8_t*)0x7fff001fedca = t436;
    *(uint8_t*)0x7fff001fedc9 = t437;
    *(uint64_t*)0x7fff001fedc8 = v3761;

    // 0x14219ce40: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t438;
    *(uint8_t*)0x7fff001fed16 = t439;
    *(uint8_t*)0x7fff001fed15 = t440;
    *(uint8_t*)0x7fff001fed14 = t441;
    *(uint8_t*)0x7fff001fed13 = t442;
    *(uint8_t*)0x7fff001fed12 = t443;
    *(uint8_t*)0x7fff001fed11 = t444;
    *(uint64_t*)0x7fff001fed10 = v3774;

    // 0x14219ce4e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t445;
    *(uint8_t*)0x7fff001fedd6 = t446;
    *(uint8_t*)0x7fff001fedd5 = t447;
    *(uint8_t*)0x7fff001fedd4 = t448;
    *(uint8_t*)0x7fff001fedd3 = t449;
    *(uint8_t*)0x7fff001fedd2 = t450;
    *(uint8_t*)0x7fff001fedd1 = t451;
    *(uint64_t*)0x7fff001fedd0 = v3787;

    // 0x14219ce59: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t452;
    *(uint8_t*)0x7fff001fed06 = t453;
    *(uint8_t*)0x7fff001fed05 = t454;
    *(uint8_t*)0x7fff001fed04 = t455;
    *(uint8_t*)0x7fff001fed03 = t456;
    *(uint8_t*)0x7fff001fed02 = t457;
    *(uint8_t*)0x7fff001fed01 = t458;
    *(uint64_t*)0x7fff001fed00 = v3800;

    // 0x14219ce64: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3813;

    // 0x14219cedd: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3962;

    // 0x14219cf28: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3759;

    // 0x14219cf32: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3960;

    // 0x14219cf3d: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4091;

    // 0x14219cf92: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x1;
    *(uint8_t*)0x7fff001fed36 = 0x53;
    *(uint8_t*)0x7fff001fed35 = 0x48;
    *(uint8_t*)0x7fff001fed34 = 0x3f;
    *(uint8_t*)0x7fff001fed33 = 0x64;
    *(uint8_t*)0x7fff001fed32 = 0xd5;
    *(uint8_t*)0x7fff001fed31 = 0xe2;
    *(uint64_t*)0x7fff001fed30 = v4204;

    // 0x14219cfda: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4281;

    // 0x14219d087: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4376;

    // 0x14219d0d0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0xdd;
    *(uint8_t*)0x7fff001fed3d = 0xb5;
    *(uint8_t*)0x7fff001fed3c = 0xf0;
    *(uint8_t*)0x7fff001fed3b = 0x8c;
    *(uint8_t*)0x7fff001fed3a = 0x59;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v4582;

    // 0x14219d12a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa77238380629ac25;

    // 0x14219d15c: mov ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x14219d164: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4771;

    // 0x14219d192: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14219d1d1: mov ecx, edx
    *(bytes<0>*)<sym> = t461;

    // 0x14219d207: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4967;

    // 0x14219d225: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t462;
    *(uint8_t*)0x7fff001fed56 = t463;
    *(uint8_t*)0x7fff001fed55 = t464;
    *(uint8_t*)0x7fff001fed54 = t465;
    *(uint8_t*)0x7fff001fed53 = t466;
    *(uint8_t*)0x7fff001fed52 = t467;
    *(uint8_t*)0x7fff001fed51 = t468;
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x14219d242: mov ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x14219d260: cmp r15, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x14219d28c: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x14219d291: movzx eax, bl
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x14219d294: and r14d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x14219d297: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t475;
    *(uint8_t*)0x7fff001fedae = t476;
    *(uint8_t*)0x7fff001fedad = t477;
    *(uint8_t*)0x7fff001fedac = t478;
    *(uint8_t*)0x7fff001fedab = t479;
    *(uint8_t*)0x7fff001fedaa = t480;
    *(uint8_t*)0x7fff001feda9 = t481;
    *(uint64_t*)0x7fff001feda8 = v5145;

    // 0x14219d2a8: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t482;
    *(uint8_t*)0x7fff001fed5e = t483;
    *(uint8_t*)0x7fff001fed5d = t484;
    *(uint8_t*)0x7fff001fed5c = t485;
    *(uint8_t*)0x7fff001fed5b = t486;
    *(uint8_t*)0x7fff001fed5a = t487;
    *(uint8_t*)0x7fff001fed59 = t488;
    *(uint64_t*)0x7fff001fed58 = v5174;

    // 0x14219d2f9: mov ecx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x14219d327: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14219d363: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14219d3b0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5493;

    // 0x14219d3e4: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x14219d402: cmp r11, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x14219d42e: mov ecx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x14219d438: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5659;

    // 0x14219d446: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t495;
    *(uint8_t*)0x7fff001fed66 = t496;
    *(uint8_t*)0x7fff001fed65 = t497;
    *(uint8_t*)0x7fff001fed64 = t498;
    *(uint8_t*)0x7fff001fed63 = t499;
    *(uint8_t*)0x7fff001fed62 = t500;
    *(uint8_t*)0x7fff001fed61 = t501;
    *(uint64_t*)0x7fff001fed60 = v5688;

    // 0x14219d453: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t502;
    *(uint8_t*)0x7fff001fed8e = t503;
    *(uint8_t*)0x7fff001fed8d = t504;
    *(uint8_t*)0x7fff001fed8c = t505;
    *(uint8_t*)0x7fff001fed8b = t506;
    *(uint8_t*)0x7fff001fed8a = t507;
    *(uint8_t*)0x7fff001fed89 = t508;
    *(uint64_t*)0x7fff001fed88 = v5298;

    // 0x14219d460: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5510;

    // 0x14219d478: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5758;

    // 0x14219d486: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb44a913adf1d59bc;

    // 0x14219d4ae: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0x21;
    *(uint8_t*)0x7fff001fedc5 = 0x6f;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0x9a;
    *(uint8_t*)0x7fff001fedc2 = 0x33;
    *(uint8_t*)0x7fff001fedc1 = 0x2d;
    *(uint64_t*)0x7fff001fedc0 = v5472;

    // 0x14219d4c2: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x14219d4ed: mov ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x14219d523: mov ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x14219d570: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6048;

    // 0x14219d5a1: mov ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14219d5bd: cmp r12, rax
    *(bytes<0>*)<sym> = t513;

    // 0x14219d5d7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6160;

    // 0x14219d5e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6191;

    // 0x14219d5ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6209;

    // 0x14219d616: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t514;
    *(uint8_t*)0x7fff001fed7e = t515;
    *(uint8_t*)0x7fff001fed7d = t516;
    *(uint8_t*)0x7fff001fed7c = t517;
    *(uint8_t*)0x7fff001fed7b = t479;
    *(uint8_t*)0x7fff001fed7a = t480;
    *(uint8_t*)0x7fff001fed79 = t481;
    *(uint64_t*)0x7fff001fed78 = v6266;

    // 0x14219d620: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t518;
    *(uint8_t*)0x7fff001fed86 = t519;
    *(uint8_t*)0x7fff001fed85 = t520;
    *(uint8_t*)0x7fff001fed84 = t521;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v6236;

    // 0x14219d62e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t522;
    *(uint8_t*)0x7fff001fedde = t523;
    *(uint8_t*)0x7fff001feddd = t524;
    *(uint8_t*)0x7fff001feddc = t525;
    *(uint8_t*)0x7fff001feddb = t526;
    *(uint8_t*)0x7fff001fedda = t527;
    *(uint8_t*)0x7fff001fedd9 = t528;
    *(uint64_t*)0x7fff001fedd8 = v6301;

    // 0x14219d655: mov ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x14219d676: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v6382;

    // 0x14219d6ba: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v6474;

    // 0x14219d713: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t544;
    *(uint8_t*)0x7fff001fee26 = t545;
    *(uint8_t*)0x7fff001fee25 = t546;
    *(uint8_t*)0x7fff001fee24 = t547;
    *(uint8_t*)0x7fff001fee23 = t548;
    *(uint8_t*)0x7fff001fee22 = t549;
    *(uint8_t*)0x7fff001fee21 = t550;
    *(uint64_t*)0x7fff001fee20 = v6617;

    // 0x14219d72f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6659;

    // 0x14219d757: or ebx, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x14219d75a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x14219d75d: adc r9d, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x14219d763: cmp rsi, rax
    *(bytes<0>*)<sym> = v6688;

    // 0x14219d766: sbb r9d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14219d77b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6768;

    // 0x14219d788: or eax, r13d
    *(bytes<0>*)<sym> = t555;

    // 0x14219d78b: lea r10d, [rdx + r13]
    *(bytes<0>*)<sym> = t555;

    // 0x14219d79c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v6820;

    // 0x14219d7a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6839;

    // 0x14219d7b1: and ecx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x14219d7d0: lea eax, [rbx + r15]
    *(bytes<0>*)<sym> = t564;

    // 0x14219d7d4: or ebx, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x14219d7d9: cmp esi, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14219d7e2: cmp r10d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14219d7e9: add eax, edi
    *(bytes<0>*)<sym> = t566;

    // 0x14219d7ed: and ecx, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x14219d7f0: sub eax, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x14219d7f2: sub eax, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x14219d7f5: and r11d, eax
    *(bytes<0>*)<sym> = t570;

    // 0x14219d807: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t571;
    *(uint8_t*)0x7fff001fedd6 = t572;
    *(uint8_t*)0x7fff001fedd5 = t573;
    *(uint8_t*)0x7fff001fedd4 = t574;
    *(uint8_t*)0x7fff001fedd3 = t575;
    *(uint8_t*)0x7fff001fedd2 = t576;
    *(uint8_t*)0x7fff001fedd1 = t577;
    *(uint64_t*)0x7fff001fedd0 = v7020;

    // 0x14219d80d: or esi, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x14219d812: cmp r8d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14219d830: mov qword ptr [r8 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7069;

    // 0x14219d834: add r15d, edi
    *(bytes<0>*)<sym> = t580;

    // 0x14219d83a: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t581;

    // 0x14219d845: and r8d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x14219d848: or r8d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x14219d84d: cmp r11d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14219d858: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v7140;

    // 0x14219d860: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v7153;

    // 0x14219d869: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t599;
    *(uint8_t*)0x7fff001fee76 = t600;
    *(uint8_t*)0x7fff001fee75 = t601;
    *(uint8_t*)0x7fff001fee74 = t602;
    *(uint8_t*)0x7fff001fee73 = t603;
    *(uint8_t*)0x7fff001fee72 = t604;
    *(uint8_t*)0x7fff001fee71 = t605;
    *(uint64_t*)0x7fff001fee70 = v7166;

    // 0x14219d871: add ebx, r14d
    *(bytes<0>*)<sym> = t606;

    // 0x14219d874: neg ebx
    *(bytes<0>*)<sym> = t607;

    // 0x14219d878: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t608;

    // 0x14219d881: and ecx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x14219d884: or ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x14219d886: add ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x14219d888: add edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t578;

    // 0x14219d88b: add edx, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x14219d88e: sub edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x14219d8db: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v7351;

    // 0x14219d920: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v7440;

    // 0x14219d947: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t628;
    *(uint8_t*)0x7fff001fef46 = t629;
    *(uint8_t*)0x7fff001fef45 = t630;
    *(uint8_t*)0x7fff001fef44 = t631;
    *(uint8_t*)0x7fff001fef43 = t632;
    *(uint8_t*)0x7fff001fef42 = t633;
    *(uint8_t*)0x7fff001fef41 = t634;
    *(uint64_t*)0x7fff001fef40 = v7477;

    // 0x14219d980: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t635;
    *(uint8_t*)0x7fff001fef9e = t636;
    *(uint8_t*)0x7fff001fef9d = t637;
    *(uint8_t*)0x7fff001fef9c = t638;
    *(uint8_t*)0x7fff001fef9b = t639;
    *(uint8_t*)0x7fff001fef9a = t640;
    *(uint8_t*)0x7fff001fef99 = t641;
    *(uint64_t*)0x7fff001fef98 = v7539;

    // 0x14219d99d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t642;
    *(uint8_t*)0x7fff001fefb6 = t643;
    *(uint8_t*)0x7fff001fefb5 = t644;
    *(uint8_t*)0x7fff001fefb4 = t645;
    *(uint8_t*)0x7fff001fefb3 = t646;
    *(uint8_t*)0x7fff001fefb2 = t647;
    *(uint8_t*)0x7fff001fefb1 = t648;
    *(uint64_t*)0x7fff001fefb0 = v7574;

    // 0x14219da25: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t649;
    *(uint8_t*)0x7fff001fefde = t650;
    *(uint8_t*)0x7fff001fefdd = t651;
    *(uint8_t*)0x7fff001fefdc = t652;
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint64_t*)0x7fff001fefd8 = v7711;

    // 0x14219da99: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7828;

    // 0x1404232b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1404232b7;

    // 0x1404232bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1404232c3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t656;
    *(uint8_t*)0x7fff001feff6 = t657;
    *(uint8_t*)0x7fff001feff5 = t658;
    *(uint8_t*)0x7fff001feff4 = t659;
    *(uint8_t*)0x7fff001feff3 = t660;
    *(uint8_t*)0x7fff001feff2 = t661;
    *(uint8_t*)0x7fff001feff1 = t662;
    *(uint64_t*)0x7fff001feff0 = v8035;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t663;
    *(uint8_t*)0x7fff001fefee = t664;
    *(uint8_t*)0x7fff001fefed = t665;
    *(uint8_t*)0x7fff001fefec = t666;
    *(uint8_t*)0x7fff001fefeb = t667;
    *(uint8_t*)0x7fff001fefea = t668;
    *(uint8_t*)0x7fff001fefe9 = t669;
    *(uint64_t*)0x7fff001fefe8 = v8043;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t670;
    *(uint8_t*)0x7fff001fefe6 = t671;
    *(uint8_t*)0x7fff001fefe5 = t672;
    *(uint8_t*)0x7fff001fefe4 = t673;
    *(uint8_t*)0x7fff001fefe3 = t674;
    *(uint8_t*)0x7fff001fefe2 = t675;
    *(uint8_t*)0x7fff001fefe1 = t676;
    *(uint64_t*)0x7fff001fefe0 = v8075;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v8073;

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
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;
```
