# Devirtualized pseudocode — chain driver_1403920e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403920e7` |
| seed | `0xf4616be02ebe35b0` |
| insns_emulated | `3335` |
| expected_insns | `880` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b71059` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 5893 |
| stmts after lifting | 2022 |
| constant-only writes before fold | 947 |
| constant-only writes after fold  | 947 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 436 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x7fff001ff060
   rdx = 0x7fff001ff0a0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b7105b
```

## CSE common sub-expressions

```
    t1 = (v3742 ^ v3740)
    t2 = (v3744 * v3740)
    t3 = (v3755 >> 0x3c)
    t4 = (v3764 >> 0x20)
    t5 = (v3766 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
    t6 = (v3773 ^ v3751)
    t7 = (v3789 ^ v3787)
    t8 = (v3791 * v3787)
    t9 = (v3802 >> 0x3c)
   t10 = (v3811 >> 0x20)
   t11 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t12 = (v3780 * v3740)
   t13 = (v3820 ^ v3798)
   t14 = (v3831 * v3787)
   t15 = (v3827 ^ v3838)
   t16 = (v3849 ^ v3842)
   t17 = concat(0x0, ((v3863 == 0) ? 0x1 : 0x0))
   t18 = (v3880 ^ v3878)
   t19 = (v3882 * v3878)
   t20 = (v3893 >> 0x3c)
   t21 = (v3902 >> 0x20)
   t22 = (v3904 >> (zext<64>(extract<7:0>(v3895)) & 0x3f))
   t23 = (v3911 ^ v3889)
   t24 = (v3918 * v3878)
   t25 = (v3925 ^ v3838)
   t26 = (v3947 ^ v3929)
   t27 = concat(0x0, ((v3961 == 0) ? 0x1 : 0x0))
   t28 = (v3989 ^ v3987)
   t29 = (v3991 * v3987)
   t30 = (v4002 >> 0x3c)
   t31 = (v4011 >> 0x20)
   t32 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t33 = (v4020 ^ v3998)
   t34 = (v4027 * v3987)
   t35 = (v4034 ^ v3838)
   t36 = (v4045 ^ v4038)
   t37 = concat(0x0, ((v4059 == 0) ? 0x1 : 0x0))
   t38 = (v4078 ^ v4076)
   t39 = (v4082 * v4076)
   t40 = (v4093 >> 0x3c)
   t41 = (v4102 >> 0x20)
   t42 = (v4104 >> (zext<64>(extract<7:0>(v4095)) & 0x3f))
   t43 = (v4120 ^ v4118)
   t44 = (v4122 * v4118)
   t45 = (v4133 >> 0x3c)
   t46 = (v4142 >> 0x20)
   t47 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t48 = (v4111 ^ v4089)
   t49 = (v4158 * v4076)
   t50 = (v4151 ^ v4129)
   t51 = (v4169 * v4118)
   t52 = (v4176 ^ v4165)
   t53 = (v4187 ^ v4180)
   t54 = (v4209 ^ v4196)
   t55 = (v4211 * v4196)
   t56 = (v4222 >> 0x3c)
   t57 = (v4231 >> 0x20)
   t58 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t59 = (v4240 ^ v4218)
   t60 = (v4247 * v4196)
   t61 = (v4254 ^ v4165)
   t62 = (v4265 ^ v4258)
   t63 = (v4267 | v4189)
   t64 = concat(extract<63:8>(v4189), ((v4292 == 1) ? 0x1 : 0x0))
   t65 = (v4298 ^ v4296)
   t66 = (v4300 * v4296)
   t67 = (v4311 >> 0x3c)
   t68 = (v4320 >> 0x20)
   t69 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t70 = concat(extract<63:8>(v4189), 0x0)
   t71 = (v4329 ^ v4307)
   t72 = (v4343 * v4296)
   t73 = (v4350 ^ v4165)
   t74 = concat(0x0, ((v4369 == 1) ? 0x1 : 0x0))
   t75 = (v4401 ^ v4399)
   t76 = (v4405 * v4399)
   t77 = (v4416 >> 0x3c)
   t78 = (v4425 >> 0x20)
   t79 = (v4427 >> (zext<64>(extract<7:0>(v4418)) & 0x3f))
   t80 = (v4443 ^ v4441)
   t81 = (v4447 * v4441)
   t82 = (v4458 >> 0x3c)
   t83 = (v4467 >> 0x20)
   t84 = (v4469 >> (zext<64>(extract<7:0>(v4460)) & 0x3f))
   t85 = (v4434 ^ v4412)
   t86 = (v4483 * v4399)
   t87 = (v4476 ^ v4454)
   t88 = (v4494 * v4441)
   t89 = (v4501 ^ v4490)
   t90 = (v4512 ^ v4505)
   t91 = (v4523 ^ v4521)
   t92 = (v4536 * v4521)
   t93 = (v4547 >> 0x3c)
   t94 = (v4556 >> 0x20)
   t95 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t96 = (v4565 ^ v4543)
   t97 = (v4572 * v4521)
   t98 = (v4579 ^ v4490)
   t99 = (v4590 ^ v4583)
  t100 = (v4592 | v4514)
  t101 = concat(extract<63:8>(v4514), ((v4615 == 1) ? 0x1 : 0x0))
  t102 = (v4621 ^ v4619)
  t103 = (v4623 * v4619)
  t104 = (v4634 >> 0x3c)
  t105 = (v4643 >> 0x20)
  t106 = (v4645 >> (zext<64>(extract<7:0>(v4636)) & 0x3f))
  t107 = concat(extract<63:8>(v4514), 0x0)
  t108 = (v4652 ^ v4630)
  t109 = (v4666 * v4619)
  t110 = (v4673 ^ v4490)
  t111 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
  t112 = (v4072 | v3974)
  t113 = (v3876 | v4718)
  t114 = (v4806 * v4799)
  t115 = (v4814 ^ v4812)
  t116 = (v4816 * v4812)
  t117 = (v4827 >> 0x3c)
  t118 = (v4836 >> 0x20)
  t119 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
  t120 = (v4852 + v4808)
  t121 = (v4845 ^ v4823)
  t122 = (v4864 * v4812)
  t123 = (v4877 ^ v4875)
  t124 = (v4879 * v4875)
  t125 = (v4890 >> 0x3c)
  t126 = (v4899 >> 0x20)
  t127 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
  t128 = (v4908 ^ v4886)
  t129 = (v4926 ^ v4924)
  t130 = (v4928 * v4924)
  t131 = (v4939 >> 0x3c)
  t132 = (v4948 >> 0x20)
  t133 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t134 = (v4922 * v4875)
  t135 = (v4957 ^ v4935)
  t136 = (v4968 * v4924)
  t137 = (v4975 ^ v4871)
  t138 = (v4988 ^ v4986)
  t139 = (v4990 * v4986)
  t140 = (v5001 >> 0x3c)
  t141 = (v5010 >> 0x20)
  t142 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
  t143 = (v5026 ^ v4979)
  t144 = (v5019 ^ v4997)
  t145 = (v5035 * v4986)
  t146 = (v4862 * v2053)
  t147 = (v5042 ^ v4871)
  t148 = (v5070 ^ v5063)
  t149 = (v5079 ^ v4871)
  t150 = (v5099 + v5081)
  t151 = (v5072 | v5028)
  t152 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
  t153 = (v5127 ^ v5125)
  t154 = (v5129 * v5125)
  t155 = (v5140 >> 0x3c)
  t156 = (v5149 >> 0x20)
  t157 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t158 = (v5158 ^ v5136)
  t159 = (v5277 * v5125)
  t160 = (v5284 ^ v4871)
  t161 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5309)
  t163 = (v5328 | v3858)
  t164 = (v5101 * v5310)
  t165 = (v5354 - v5337)
  t166 = (v5330 | v4054)
  t167 = concat(0x0, ((v5384 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5388)
  t169 = (v3738 ^ v5396)
  t170 = (v5398 * v5396)
  t171 = (v5409 >> 0x3c)
  t172 = (v5418 >> 0x20)
  t173 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
  t174 = (v5427 ^ v5405)
  t175 = (v5434 * v5396)
  t176 = (v5441 ^ v3838)
  t177 = (v5366 + v5337)
  t178 = (v5460 - v5452)
  t179 = (v5470 + v5462)
  t180 = (v5482 ^ v5480)
  t181 = (v5484 * v5480)
  t182 = (v5495 >> 0x3c)
  t183 = (v5504 >> 0x20)
  t184 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
  t185 = (v5472 * v5389)
  t186 = (v5520 + v5452)
  t187 = (v5513 ^ v5491)
  t188 = (v5534 * v5480)
  t189 = (v5541 ^ v4165)
  t190 = (v5563 - v5526)
  t191 = (v5577 - v5526)
  t192 = (v5595 + v5587)
  t193 = (v5607 ^ v5605)
  t194 = (v5609 * v5605)
  t195 = (v5620 >> 0x3c)
  t196 = (v5629 >> 0x20)
  t197 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t198 = (v5638 ^ v5616)
  t199 = (v5645 * v5605)
  t200 = (v5652 ^ v4490)
  t201 = (v5688 - v5526)
  t202 = (v5714 - v5680)
  t203 = (v5738 + v5730)
  t204 = (v5680 + v5748)
  t205 = (v5766 + v5758)
  t206 = (v5180 - v5857)
  t207 = (v5875 * v5865)
  t208 = (v5897 - v5857)
  t209 = (v5857 + v5893)
  t210 = (v5899 - v5893)
  t211 = (v5865 - v5893)
  t212 = zext<?>(v5991)
  t213 = zext<?>(v5994)
  t214 = (v6002 >> 0x18)
  t215 = concat(0x0, ((v6022 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6030)
  t217 = (v6039 << 0x18)
  t218 = (v5995 | v6041)
  t219 = (v6004 >> 0x30)
  t220 = concat(0x0, ((v6074 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6078)
  t222 = zext<?>(v6086)
  t223 = (v6095 & v6048)
  t224 = (v6087 << 0x30)
  t225 = (v6097 | v6104)
  t226 = (v6140 * v5524)
  t227 = (v6148 + v6130)
  t228 = (v6231 + v5445)
  t229 = (v6239 * v5524)
  t230 = (v6204 - v6247)
  t231 = (v6259 + v6251)
  t232 = (v6269 - v6111)
  t233 = -(v6152)
  t234 = (v6346 * v5310)
  t235 = (v6352 + v6348)
  t236 = (v6348 - v6364)
  t237 = (v6387 + v6379)
  t238 = (v6389 * v5524)
  t239 = (v6379 - v6408)
  t240 = (v6431 + v6423)
  t241 = (v6463 | v5524)
  t242 = (v6481 * v6271)
  t243 = (v6488 + v6111)
  t244 = (v6555 * v6557)
  t245 = (v6557 - v6563)
  t246 = (v6559 - v6563)
  t247 = (v6577 - v6573)
  t248 = (v6585 * v5524)
  t249 = (v6565 - v6573)
  t250 = (v6573 + v6563)
  t251 = (v6605 + v6593)
  t252 = (v6597 - v6593)
  t253 = (v6661 + v3661)
  t254 = (v6763 - v2865)
  t255 = (v6765 - v6164)
  t256 = (v6783 + v6781)
  t257 = (v6793 * v6785)
  t258 = (v6525 + v6800)
  t259 = (v6831 - v6823)
  t260 = (v6833 + v6841)
  t261 = (v6851 * v6843)
  t262 = (v6857 - v6823)
  t263 = (v6859 - v6853)
  t264 = (v6867 + v6841)
  t265 = (v6843 - v6853)
  t266 = (v6853 + v6823)
  t267 = (v6921 + v6913)
  t268 = (v6956 + v6954)
  t269 = (v6958 - v6247)
  t270 = (v6984 + v6982)
  t271 = (v7002 + v6994)
  t272 = (v7035 * v5310)
  t273 = (v7037 + v7041)
  t274 = (v7041 - v7051)
  t275 = (v7061 + v7053)
  t276 = (v7075 + v5545)
  t277 = (v7077 + v7085)
  t278 = (v7105 + v6954)
  t279 = (v7125 + v7123)
  t280 = (v7164 + v7156)
  t281 = (v7186 + v7178)
  t282 = (v7043 + v6364)
  t283 = (v7200 + v6408)
  t284 = (v7240 + v7232)
  t285 = (v7242 + v5782)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v3858)
  t371 = extract<55:48>(v3858)
  t372 = extract<47:40>(v3858)
  t373 = extract<39:32>(v3858)
  t374 = extract<31:24>(v3858)
  t375 = extract<23:16>(v3858)
  t376 = extract<15:8>(v3858)
  t377 = extract<63:56>(v3838)
  t378 = extract<55:48>(v3838)
  t379 = extract<47:40>(v3838)
  t380 = extract<39:32>(v3838)
  t381 = extract<31:24>(v3838)
  t382 = extract<23:16>(v3838)
  t383 = extract<15:8>(v3838)
  t384 = extract<63:56>(v3956)
  t385 = extract<55:48>(v3956)
  t386 = extract<47:40>(v3956)
  t387 = extract<39:32>(v3956)
  t388 = extract<31:24>(v3956)
  t389 = extract<23:16>(v3956)
  t390 = extract<15:8>(v3956)
  t391 = extract<63:56>(v4054)
  t392 = extract<55:48>(v4054)
  t393 = extract<47:40>(v4054)
  t394 = extract<39:32>(v4054)
  t395 = extract<31:24>(v4054)
  t396 = extract<23:16>(v4054)
  t397 = extract<15:8>(v4054)
  t398 = extract<63:56>(v4080)
  t399 = extract<55:48>(v4080)
  t400 = extract<47:40>(v4080)
  t401 = extract<39:32>(v4080)
  t402 = extract<31:24>(v4080)
  t403 = extract<23:16>(v4080)
  t404 = extract<15:8>(v4080)
  t405 = (v4354 - v4361)
  t406 = extract<63:56>(v4445)
  t407 = extract<55:48>(v4445)
  t408 = extract<47:40>(v4445)
  t409 = extract<39:32>(v4445)
  t410 = extract<31:24>(v4445)
  t411 = extract<23:16>(v4445)
  t412 = extract<15:8>(v4445)
  t413 = (v4677 - v4684)
  t414 = extract<63:56>(v5048)
  t415 = extract<55:48>(v5048)
  t416 = extract<47:40>(v5048)
  t417 = extract<39:32>(v5048)
  t418 = extract<31:24>(v5048)
  t419 = extract<23:16>(v5048)
  t420 = extract<15:8>(v5048)
  t421 = extract<63:56>(v5081)
  t422 = extract<55:48>(v5081)
  t423 = extract<47:40>(v5081)
  t424 = extract<39:32>(v5081)
  t425 = extract<31:24>(v5081)
  t426 = extract<23:16>(v5081)
  t427 = extract<15:8>(v5081)
  t428 = extract<63:56>(v5182)
  t429 = extract<55:48>(v5182)
  t430 = extract<47:40>(v5182)
  t431 = extract<39:32>(v5182)
  t432 = extract<31:24>(v5182)
  t433 = extract<23:16>(v5182)
  t434 = extract<15:8>(v5182)
  t435 = extract<63:56>(v5208)
  t436 = extract<55:48>(v5208)
  t437 = extract<47:40>(v5208)
  t438 = extract<39:32>(v5208)
  t439 = extract<31:24>(v5208)
  t440 = extract<23:16>(v5208)
  t441 = extract<15:8>(v5208)
  t442 = extract<63:56>(v5221)
  t443 = extract<55:48>(v5221)
  t444 = extract<47:40>(v5221)
  t445 = extract<39:32>(v5221)
  t446 = extract<31:24>(v5221)
  t447 = extract<23:16>(v5221)
  t448 = extract<15:8>(v5221)
  t449 = extract<63:56>(v5234)
  t450 = extract<55:48>(v5234)
  t451 = extract<47:40>(v5234)
  t452 = extract<39:32>(v5234)
  t453 = extract<31:24>(v5234)
  t454 = extract<23:16>(v5234)
  t455 = extract<15:8>(v5234)
  t456 = extract<63:56>(v5247)
  t457 = extract<55:48>(v5247)
  t458 = extract<47:40>(v5247)
  t459 = extract<39:32>(v5247)
  t460 = extract<31:24>(v5247)
  t461 = extract<23:16>(v5247)
  t462 = extract<15:8>(v5247)
  t463 = (v5288 - v5295)
  t464 = (extract<31:0>(v5307) & extract<31:0>(v5123))
  t465 = extract<63:56>(v5310)
  t466 = extract<55:48>(v5310)
  t467 = extract<47:40>(v5310)
  t468 = extract<39:32>(v5310)
  t469 = extract<31:24>(v5309)
  t470 = extract<23:16>(v5309)
  t471 = extract<15:8>(v5309)
  t472 = (extract<31:0>(v5386) & 0x1)
  t473 = extract<63:56>(v5545)
  t474 = extract<55:48>(v5545)
  t475 = extract<47:40>(v5545)
  t476 = extract<39:32>(v5545)
  t477 = extract<31:24>(v5545)
  t478 = extract<23:16>(v5545)
  t479 = extract<15:8>(v5545)
  t480 = extract<63:56>(v5656)
  t481 = extract<55:48>(v5656)
  t482 = extract<47:40>(v5656)
  t483 = extract<39:32>(v5656)
  t484 = extract<31:24>(v5656)
  t485 = extract<23:16>(v5656)
  t486 = extract<15:8>(v5656)
  t487 = extract<63:56>(v5782)
  t488 = extract<55:48>(v5782)
  t489 = extract<47:40>(v5782)
  t490 = extract<39:32>(v5782)
  t491 = extract<31:24>(v5782)
  t492 = extract<23:16>(v5782)
  t493 = extract<15:8>(v5782)
  t494 = extract<63:56>(v5875)
  t495 = extract<55:48>(v5875)
  t496 = extract<47:40>(v5875)
  t497 = extract<39:32>(v5875)
  t498 = extract<31:24>(v5388)
  t499 = extract<23:16>(v5388)
  t500 = extract<15:8>(v5388)
  t501 = extract<63:56>(v5790)
  t502 = extract<55:48>(v5790)
  t503 = extract<47:40>(v5790)
  t504 = extract<39:32>(v5790)
  t505 = extract<31:24>(v5790)
  t506 = extract<23:16>(v5790)
  t507 = extract<15:8>(v5790)
  t508 = extract<63:56>(v5955)
  t509 = extract<55:48>(v5955)
  t510 = extract<47:40>(v5955)
  t511 = extract<39:32>(v5955)
  t512 = extract<31:24>(v5955)
  t513 = extract<23:16>(v5955)
  t514 = extract<15:8>(v5955)
  t515 = extract<31:0>((v5989 + v5987))
  t516 = (v5991 & 0xffffff)
  t517 = (v5994 - 0x160)
  t518 = (extract<31:0>(v6006) + extract<31:0>(v6028))
  t519 = (v6030 & 0xffffff)
  t520 = (extract<31:0>(v6076) & extract<31:0>(v6028))
  t521 = (v6078 + extract<31:0>(v6055))
  t522 = extract<63:56>(v6279)
  t523 = extract<55:48>(v6279)
  t524 = extract<47:40>(v6279)
  t525 = extract<39:32>(v6279)
  t526 = extract<31:24>(v6279)
  t527 = extract<23:16>(v6279)
  t528 = extract<15:8>(v6279)
  t529 = extract<63:56>(v6364)
  t530 = extract<55:48>(v6364)
  t531 = extract<47:40>(v6364)
  t532 = extract<39:32>(v6364)
  t533 = extract<31:24>(v6364)
  t534 = extract<23:16>(v6364)
  t535 = extract<15:8>(v6364)
  t536 = extract<63:56>(v5524)
  t537 = extract<55:48>(v5524)
  t538 = extract<47:40>(v5524)
  t539 = extract<39:32>(v5524)
  t540 = extract<63:56>(v6408)
  t541 = extract<55:48>(v6408)
  t542 = extract<47:40>(v6408)
  t543 = extract<39:32>(v6408)
  t544 = extract<31:24>(v6408)
  t545 = extract<23:16>(v6408)
  t546 = extract<15:8>(v6408)
  t547 = extract<63:56>(v6492)
  t548 = extract<55:48>(v6492)
  t549 = extract<47:40>(v6492)
  t550 = extract<39:32>(v6492)
  t551 = extract<31:24>(v6492)
  t552 = extract<23:16>(v6492)
  t553 = extract<15:8>(v6492)
  t554 = extract<63:56>(v6640)
  t555 = extract<55:48>(v6640)
  t556 = extract<47:40>(v6640)
  t557 = extract<39:32>(v6640)
  t558 = extract<31:24>(v6640)
  t559 = extract<23:16>(v6640)
  t560 = extract<15:8>(v6640)
  t561 = extract<63:56>(v6731)
  t562 = extract<55:48>(v6731)
  t563 = extract<47:40>(v6731)
  t564 = extract<39:32>(v6731)
  t565 = extract<31:24>(v6731)
  t566 = extract<23:16>(v6731)
  t567 = extract<15:8>(v6731)
  t568 = extract<63:56>(v6750)
  t569 = extract<55:48>(v6750)
  t570 = extract<47:40>(v6750)
  t571 = extract<39:32>(v6750)
  t572 = extract<31:24>(v6750)
  t573 = extract<23:16>(v6750)
  t574 = extract<15:8>(v6750)
  t575 = extract<63:56>(v6804)
  t576 = extract<55:48>(v6804)
  t577 = extract<47:40>(v6804)
  t578 = extract<39:32>(v6804)
  t579 = extract<31:24>(v6804)
  t580 = extract<23:16>(v6804)
  t581 = extract<15:8>(v6804)
  t582 = extract<63:56>(v6935)
  t583 = extract<55:48>(v6935)
  t584 = extract<47:40>(v6935)
  t585 = extract<39:32>(v6935)
  t586 = extract<31:24>(v6935)
  t587 = extract<23:16>(v6935)
  t588 = extract<15:8>(v6935)
  t589 = extract<63:56>(v7016)
  t590 = extract<55:48>(v7016)
  t591 = extract<47:40>(v7016)
  t592 = extract<39:32>(v7016)
  t593 = extract<31:24>(v7016)
  t594 = extract<23:16>(v7016)
  t595 = extract<15:8>(v7016)
  t596 = extract<63:56>(v7135)
  t597 = extract<55:48>(v7135)
  t598 = extract<47:40>(v7135)
  t599 = extract<39:32>(v7135)
  t600 = extract<31:24>(v7135)
  t601 = extract<23:16>(v7135)
  t602 = extract<15:8>(v7135)
  t603 = extract<7:0>(v7318)
  t604 = (0x2 * extract<7:0>(v7318))
  t605 = (0x3 * extract<7:0>(v7318))
  t606 = (0x4 * extract<7:0>(v7318))
  t607 = (0x5 * extract<7:0>(v7318))
  t608 = (0x6 * extract<7:0>(v7318))
  t609 = (0x7 * extract<7:0>(v7318))
  t610 = (0x8 * extract<7:0>(v7318))
  t611 = (0x9 * extract<7:0>(v7318))
  t612 = (0xa * extract<7:0>(v7318))
  t613 = (0xb * extract<7:0>(v7318))
  t614 = (0xc * extract<7:0>(v7318))
  t615 = (0xd * extract<7:0>(v7318))
  t616 = (0xe * extract<7:0>(v7318))
  t617 = (0xf * extract<7:0>(v7318))
  t618 = (0x10 * extract<7:0>(v7318))
  t619 = (0x11 * extract<7:0>(v7318))
  t620 = (0x12 * extract<7:0>(v7318))
  t621 = (0x13 * extract<7:0>(v7318))
  t622 = (0x14 * extract<7:0>(v7318))
  t623 = (0x15 * extract<7:0>(v7318))
  t624 = (0x16 * extract<7:0>(v7318))
  t625 = (0x17 * extract<7:0>(v7318))
  t626 = (0x18 * extract<7:0>(v7318))
  t627 = (0x19 * extract<7:0>(v7318))
  t628 = (0x1a * extract<7:0>(v7318))
  t629 = (0x1b * extract<7:0>(v7318))
  t630 = (0x1c * extract<7:0>(v7318))
  t631 = (0x1d * extract<7:0>(v7318))
  t632 = (0x1e * extract<7:0>(v7318))
  t633 = (0x1f * extract<7:0>(v7318))
  t634 = (0x20 * extract<7:0>(v7318))
  t635 = (0x21 * extract<7:0>(v7318))
  t636 = (0x22 * extract<7:0>(v7318))
  t637 = (0x23 * extract<7:0>(v7318))
  t638 = (0x24 * extract<7:0>(v7318))
  t639 = (0x25 * extract<7:0>(v7318))
  t640 = (0x26 * extract<7:0>(v7318))
  t641 = (0x27 * extract<7:0>(v7318))
  t642 = (0x28 * extract<7:0>(v7318))
  t643 = (0x29 * extract<7:0>(v7318))
  t644 = (0x2a * extract<7:0>(v7318))
  t645 = (0x2b * extract<7:0>(v7318))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018c30b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416a2843: mov rbp, rsp
    rbp = v2770;

    // 0x1416a284d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1416a288a: mov rdi, rdx
    rdi = v2850;

    // 0x1416a2891: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1416a28b6: imul r9, rdi
    r9 = v2886;

    // 0x1416a28e1: mov rsi, rdx
    rsi = v2865;

    // 0x1416a290e: mov r10, rdx
    r10 = v2998;

    // 0x1416a2915: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1416a292a: mov rbx, r8
    rbx = v2792;

    // 0x1416a2934: sub rax, rcx
    rax = v3037;

    // 0x1416a294b: add r9, rcx
    r9 = v3067;

    // 0x1416a294e: add r9, rdx
    r9 = v3075;

    // 0x1416a295a: mov r14, rdi
    r14 = v3013;

    // 0x1416a2960: mov r13, rdi
    r13 = v3013;

    // 0x1416a2978: mov r9, rdx
    r9 = v3140;

    // 0x1416a2986: add r9, rax
    r9 = v3153;

    // 0x1416a2994: mov r15, r12
    r15 = v3176;

    // 0x1416a299b: mov r10, r9
    r10 = v3157;

    // 0x1416a299e: add r9, r15
    r9 = v3182;

    // 0x1416a29ac: mov rcx, r9
    rcx = v3191;

    // 0x1416a29af: mov r8, r9
    r8 = v3191;

    // 0x1416a29bc: add r9, r11
    r9 = v3220;

    // 0x1416a29bf: mov r11, r9
    r11 = v3222;

    // 0x1416a29c2: sub r9, rsi
    r9 = v3222;

    // 0x1416a29fc: mov rdi, rax
    rdi = v3153;

    // 0x1416a29ff: add r15, rax
    r15 = v3153;

    // 0x1416a2a12: mov rax, qword ptr [rbp - 0x10]
    rax = v2673;

    // 0x1416a2a16: mov rax, qword ptr [rax + 0xc0]
    rax = v2390;

    // 0x1416a2a37: mov rbx, rcx
    rbx = v3304;

    // 0x1416a2a58: mov r13, rcx
    r13 = v3304;

    // 0x1416a2aa0: imul r12, qword ptr [rbp - 0x18]
    r12 = v3551;

    // 0x1416a2aff: add rax, r15
    rax = v3705;

    // 0x1416a2b06: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2b0a: mov r11, qword ptr [rdx + 0x88]
    r11 = v2058;

    // 0x1416a2b1b: mov r8, r11
    r8 = v3738;

    // 0x1416a2b1e: xor r8, rsi
    r8 = t1;

    // 0x1416a2b21: imul r8, rsi
    r8 = t2;

    // 0x1416a2b25: mov rcx, r8
    rcx = v3751;

    // 0x1416a2b28: shr rcx, 0x3c
    rcx = t3;

    // 0x1416a2b2c: mov rax, r8
    rax = v3751;

    // 0x1416a2b2f: shr rax, 0x20
    rax = t4;

    // 0x1416a2b33: shr rax, cl
    rax = t5;

    // 0x1416a2b36: xor rax, r8
    rax = t6;

    // 0x1416a2b43: mov r9, r11
    r9 = v3738;

    // 0x1416a2b46: xor r9, r8
    r9 = t7;

    // 0x1416a2b49: imul r9, r8
    r9 = t8;

    // 0x1416a2b4d: mov rcx, r9
    rcx = v3798;

    // 0x1416a2b50: shr rcx, 0x3c
    rcx = t9;

    // 0x1416a2b54: mov rdi, r9
    rdi = v3798;

    // 0x1416a2b57: shr rdi, 0x20
    rdi = t10;

    // 0x1416a2b5b: shr rdi, cl
    rdi = t11;

    // 0x1416a2b5e: imul rax, rsi
    rax = t12;

    // 0x1416a2b62: xor rdi, r9
    rdi = t13;

    // 0x1416a2b65: imul rdi, r8
    rdi = t14;

    // 0x1416a2b69: xor rax, rdi
    rax = t15;

    // 0x1416a2b79: xor rcx, rax
    rcx = t16;

    // 0x1416a2b80: setne r10b
    r10 = t17;

    // 0x1416a2b8e: mov rsi, r11
    rsi = v3738;

    // 0x1416a2b91: xor rsi, rax
    rsi = t18;

    // 0x1416a2b94: imul rsi, rax
    rsi = t19;

    // 0x1416a2b98: mov rcx, rsi
    rcx = v3889;

    // 0x1416a2b9b: shr rcx, 0x3c
    rcx = t20;

    // 0x1416a2b9f: mov r8, rsi
    r8 = v3889;

    // 0x1416a2ba2: shr r8, 0x20
    r8 = t21;

    // 0x1416a2ba6: shr r8, cl
    r8 = t22;

    // 0x1416a2ba9: xor r8, rsi
    r8 = t23;

    // 0x1416a2bac: imul r8, rax
    r8 = t24;

    // 0x1416a2bb0: xor r8, rdi
    r8 = t25;

    // 0x1416a2bc3: xor rax, r8
    rax = t26;

    // 0x1416a2bca: setne cl
    rcx = t27;

    // 0x1416a2bdb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2bde: xor rsi, rax
    rsi = t28;

    // 0x1416a2be1: imul rsi, rax
    rsi = t29;

    // 0x1416a2be5: mov rcx, rsi
    rcx = v3998;

    // 0x1416a2be8: shr rcx, 0x3c
    rcx = t30;

    // 0x1416a2bec: mov r8, rsi
    r8 = v3998;

    // 0x1416a2bef: shr r8, 0x20
    r8 = t31;

    // 0x1416a2bf3: shr r8, cl
    r8 = t32;

    // 0x1416a2bf6: xor r8, rsi
    r8 = t33;

    // 0x1416a2bf9: imul r8, rax
    r8 = t34;

    // 0x1416a2bfd: xor r8, rdi
    r8 = t35;

    // 0x1416a2c0c: xor rcx, r8
    rcx = t36;

    // 0x1416a2c13: setne al
    rax = t37;

    // 0x1416a2c16: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1416a2c27: mov rbx, rcx
    rbx = v4074;

    // 0x1416a2c2a: mov rdi, rcx
    rdi = v4074;

    // 0x1416a2c2d: xor rbx, rsi
    rbx = t38;

    // 0x1416a2c30: imul rbx, rsi
    rbx = t39;

    // 0x1416a2c34: mov rcx, rbx
    rcx = v4089;

    // 0x1416a2c37: shr rcx, 0x3c
    rcx = t40;

    // 0x1416a2c3b: mov r9, rbx
    r9 = v4089;

    // 0x1416a2c3e: shr r9, 0x20
    r9 = t41;

    // 0x1416a2c42: shr r9, cl
    r9 = t42;

    // 0x1416a2c4f: mov r14, rdi
    r14 = v4080;

    // 0x1416a2c52: xor r14, r8
    r14 = t43;

    // 0x1416a2c55: imul r14, r8
    r14 = t44;

    // 0x1416a2c59: mov rcx, r14
    rcx = v4129;

    // 0x1416a2c5c: shr rcx, 0x3c
    rcx = t45;

    // 0x1416a2c60: mov r15, r14
    r15 = v4129;

    // 0x1416a2c63: shr r15, 0x20
    r15 = t46;

    // 0x1416a2c67: shr r15, cl
    r15 = t47;

    // 0x1416a2c6a: xor r9, rbx
    r9 = t48;

    // 0x1416a2c6d: imul r9, rsi
    r9 = t49;

    // 0x1416a2c71: xor r15, r14
    r15 = t50;

    // 0x1416a2c74: imul r15, r8
    r15 = t51;

    // 0x1416a2c78: xor r15, r9
    r15 = t52;

    // 0x1416a2c85: xor rsi, r15
    rsi = t53;

    // 0x1416a2c99: mov rbx, rdi
    rbx = v4080;

    // 0x1416a2c9c: xor rbx, r8
    rbx = t54;

    // 0x1416a2c9f: imul rbx, r8
    rbx = t55;

    // 0x1416a2ca3: mov rcx, rbx
    rcx = v4218;

    // 0x1416a2ca6: shr rcx, 0x3c
    rcx = t56;

    // 0x1416a2caa: mov r14, rbx
    r14 = v4218;

    // 0x1416a2cad: shr r14, 0x20
    r14 = t57;

    // 0x1416a2cb1: shr r14, cl
    r14 = t58;

    // 0x1416a2cb4: xor r14, rbx
    r14 = t59;

    // 0x1416a2cb7: imul r14, r8
    r14 = t60;

    // 0x1416a2cbb: xor r14, r9
    r14 = t61;

    // 0x1416a2cc8: xor rcx, r14
    rcx = t62;

    // 0x1416a2ccb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1416a2cd1: mov r12, qword ptr [rbp - 0x28]
    r12 = v2915;

    // 0x1416a2cd8: or rcx, rsi
    rcx = t63;

    // 0x1416a2cdb: sete sil
    rsi = t64;

    // 0x1416a2ce9: mov r14, rdi
    r14 = v4080;

    // 0x1416a2cec: xor r14, r8
    r14 = t65;

    // 0x1416a2cef: imul r14, r8
    r14 = t66;

    // 0x1416a2cf3: mov rcx, r14
    rcx = v4307;

    // 0x1416a2cf6: shr rcx, 0x3c
    rcx = t67;

    // 0x1416a2cfa: mov r15, r14
    r15 = v4307;

    // 0x1416a2cfd: shr r15, 0x20
    r15 = t68;

    // 0x1416a2d01: shr r15, cl
    r15 = t69;

    // 0x1416a2d04: and sil, r12b
    rsi = t70;

    // 0x1416a2d07: xor r15, r14
    r15 = t71;

    // 0x1416a2d0a: imul r15, r8
    r15 = t72;

    // 0x1416a2d0e: xor r15, r9
    r15 = t73;

    // 0x1416a2d23: sete dil
    rdi = t74;

    // 0x1416a2d31: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a2d35: mov rcx, qword ptr [rcx + 0x150]
    rcx = v2403;

    // 0x1416a2d46: mov r14, rcx
    r14 = v4397;

    // 0x1416a2d49: mov r8, rcx
    r8 = v4397;

    // 0x1416a2d4c: xor r14, rsi
    r14 = t75;

    // 0x1416a2d4f: imul r14, rsi
    r14 = t76;

    // 0x1416a2d53: mov rcx, r14
    rcx = v4412;

    // 0x1416a2d56: shr rcx, 0x3c
    rcx = t77;

    // 0x1416a2d5a: mov r13, r14
    r13 = v4412;

    // 0x1416a2d5d: shr r13, 0x20
    r13 = t78;

    // 0x1416a2d61: shr r13, cl
    r13 = t79;

    // 0x1416a2d6e: mov rdi, r8
    rdi = v4403;

    // 0x1416a2d71: mov r15, r8
    r15 = v4403;

    // 0x1416a2d74: xor rdi, r12
    rdi = t80;

    // 0x1416a2d77: imul rdi, r12
    rdi = t81;

    // 0x1416a2d7b: mov rcx, rdi
    rcx = v4454;

    // 0x1416a2d7e: shr rcx, 0x3c
    rcx = t82;

    // 0x1416a2d82: mov r8, rdi
    r8 = v4454;

    // 0x1416a2d85: shr r8, 0x20
    r8 = t83;

    // 0x1416a2d89: shr r8, cl
    r8 = t84;

    // 0x1416a2d8c: xor r13, r14
    r13 = t85;

    // 0x1416a2d8f: imul r13, rsi
    r13 = t86;

    // 0x1416a2d93: xor r8, rdi
    r8 = t87;

    // 0x1416a2d96: imul r8, r12
    r8 = t88;

    // 0x1416a2d9a: xor r8, r13
    r8 = t89;

    // 0x1416a2da7: xor rsi, r8
    rsi = t90;

    // 0x1416a2db4: mov r8, r15
    r8 = v4445;

    // 0x1416a2dbe: xor r8, rdi
    r8 = t91;

    // 0x1416a2dc1: imul r8, rdi
    r8 = t92;

    // 0x1416a2dc5: mov rcx, r8
    rcx = v4543;

    // 0x1416a2dc8: shr rcx, 0x3c
    rcx = t93;

    // 0x1416a2dcc: mov r14, r8
    r14 = v4543;

    // 0x1416a2dcf: shr r14, 0x20
    r14 = t94;

    // 0x1416a2dd3: shr r14, cl
    r14 = t95;

    // 0x1416a2dd6: xor r14, r8
    r14 = t96;

    // 0x1416a2dd9: imul r14, rdi
    r14 = t97;

    // 0x1416a2ddd: xor r14, r13
    r14 = t98;

    // 0x1416a2dea: xor rcx, r14
    rcx = t99;

    // 0x1416a2df0: mov rdx, qword ptr [rbp - 8]
    rdx = v2998;

    // 0x1416a2df7: or rcx, rsi
    rcx = t100;

    // 0x1416a2dfa: sete sil
    rsi = t101;

    // 0x1416a2e08: mov r8, r15
    r8 = v4445;

    // 0x1416a2e0b: xor r8, rdi
    r8 = t102;

    // 0x1416a2e0e: imul r8, rdi
    r8 = t103;

    // 0x1416a2e12: mov rcx, r8
    rcx = v4630;

    // 0x1416a2e15: shr rcx, 0x3c
    rcx = t104;

    // 0x1416a2e19: mov r12, r8
    r12 = v4630;

    // 0x1416a2e1c: shr r12, 0x20
    r12 = t105;

    // 0x1416a2e20: shr r12, cl
    r12 = t106;

    // 0x1416a2e23: and sil, dl
    rsi = t107;

    // 0x1416a2e26: xor r12, r8
    r12 = t108;

    // 0x1416a2e29: imul r12, rdi
    r12 = t109;

    // 0x1416a2e2d: xor r12, r13
    r12 = t110;

    // 0x1416a2e42: sete dil
    rdi = t111;

    // 0x1416a2e53: or rax, qword ptr [rbp - 0x20]
    rax = t112;

    // 0x1416a2e57: or r10, rax
    r10 = t113;

    // 0x1416a2e64: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4377;

    // 0x1416a2e68: or rcx, rax
    rcx = v4732;

    // 0x1416a2e72: or r10, qword ptr [rbp - 0x40]
    r10 = v4725;

    // 0x1416a2e7e: or r10, rax
    r10 = v4765;

    // 0x1416a2e81: or r10, rcx
    r10 = v4785;

    // 0x1416a2e84: or r10, rdi
    r10 = v4792;

    // 0x1416a2e91: imul rax, r10
    rax = t114;

    // 0x1416a2e9f: mov rdi, r11
    rdi = v3738;

    // 0x1416a2ea2: xor rdi, rsi
    rdi = t115;

    // 0x1416a2ea5: imul rdi, rsi
    rdi = t116;

    // 0x1416a2ea9: mov rcx, rdi
    rcx = v4823;

    // 0x1416a2eac: shr rcx, 0x3c
    rcx = t117;

    // 0x1416a2eb0: mov r10, rdi
    r10 = v4823;

    // 0x1416a2eb3: shr r10, 0x20
    r10 = t118;

    // 0x1416a2eb7: shr r10, cl
    r10 = t119;

    // 0x1416a2ec4: add rcx, rax
    rcx = t120;

    // 0x1416a2ec7: mov r14, rcx
    r14 = v4854;

    // 0x1416a2eca: xor r10, rdi
    r10 = t121;

    // 0x1416a2ecd: imul r10, rsi
    r10 = t122;

    // 0x1416a2edb: mov rsi, r11
    rsi = v3738;

    // 0x1416a2ede: xor rsi, rax
    rsi = t123;

    // 0x1416a2ee1: imul rsi, rax
    rsi = t124;

    // 0x1416a2ee5: mov rcx, rsi
    rcx = v4886;

    // 0x1416a2ee8: shr rcx, 0x3c
    rcx = t125;

    // 0x1416a2eec: mov rdi, rsi
    rdi = v4886;

    // 0x1416a2eef: shr rdi, 0x20
    rdi = t126;

    // 0x1416a2ef3: shr rdi, cl
    rdi = t127;

    // 0x1416a2ef6: xor rdi, rsi
    rdi = t128;

    // 0x1416a2ef9: mov rbx, rdi
    rbx = v4915;

    // 0x1416a2f06: mov r8, r11
    r8 = v3738;

    // 0x1416a2f09: xor r8, rdi
    r8 = t129;

    // 0x1416a2f0c: imul r8, rdi
    r8 = t130;

    // 0x1416a2f10: mov rcx, r8
    rcx = v4935;

    // 0x1416a2f13: shr rcx, 0x3c
    rcx = t131;

    // 0x1416a2f17: mov rsi, r8
    rsi = v4935;

    // 0x1416a2f1a: shr rsi, 0x20
    rsi = t132;

    // 0x1416a2f1e: shr rsi, cl
    rsi = t133;

    // 0x1416a2f21: imul rbx, rax
    rbx = t134;

    // 0x1416a2f25: xor rsi, r8
    rsi = t135;

    // 0x1416a2f28: imul rsi, rdi
    rsi = t136;

    // 0x1416a2f2c: xor rsi, r10
    rsi = t137;

    // 0x1416a2f39: mov rdi, r11
    rdi = v3738;

    // 0x1416a2f3c: xor rdi, rax
    rdi = t138;

    // 0x1416a2f3f: imul rdi, rax
    rdi = t139;

    // 0x1416a2f43: mov rcx, rdi
    rcx = v4997;

    // 0x1416a2f46: shr rcx, 0x3c
    rcx = t140;

    // 0x1416a2f4a: mov r8, rdi
    r8 = v4997;

    // 0x1416a2f4d: shr r8, 0x20
    r8 = t141;

    // 0x1416a2f51: shr r8, cl
    r8 = t142;

    // 0x1416a2f5e: xor rcx, rsi
    rcx = t143;

    // 0x1416a2f61: xor r8, rdi
    r8 = t144;

    // 0x1416a2f64: imul r8, rax
    r8 = t145;

    // 0x1416a2f68: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2673;

    // 0x1416a2f6c: imul r14, qword ptr [rdx + 0xf8]
    r14 = t146;

    // 0x1416a2f7b: xor r8, r10
    r8 = t147;

    // 0x1416a2f88: xor rax, r8
    rax = t148;

    // 0x1416a2f8b: mov rsi, rbx
    rsi = v4964;

    // 0x1416a2f8e: xor rsi, r10
    rsi = t149;

    // 0x1416a2fa2: add rbx, rsi
    rbx = t150;

    // 0x1416a2fa8: or rax, rcx
    rax = t151;

    // 0x1416a2fab: sete r12b
    r12 = t152;

    // 0x1416a2fb9: mov rdi, r11
    rdi = v3738;

    // 0x1416a2fbc: xor rdi, rsi
    rdi = t153;

    // 0x1416a2fbf: imul rdi, rsi
    rdi = t154;

    // 0x1416a2fc3: mov rcx, rdi
    rcx = v5136;

    // 0x1416a2fc6: shr rcx, 0x3c
    rcx = t155;

    // 0x1416a2fca: mov r8, rdi
    r8 = v5136;

    // 0x1416a2fcd: shr r8, 0x20
    r8 = t156;

    // 0x1416a2fd1: shr r8, cl
    r8 = t157;

    // 0x1416a2fd4: mov rcx, rdx
    rcx = v5046;

    // 0x1416a2fd7: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1416a2fe1: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1416a2fe5: mov rdx, qword ptr [rdx + 0x30]
    rdx = v2050;

    // 0x1416a2ff8: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1416a3000: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1416a300e: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1416a301c: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1416a3031: mov r14, qword ptr [rbp - 0x38]
    r14 = v3083;

    // 0x1416a3035: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3717;

    // 0x1416a303d: xor r8, rdi
    r8 = t158;

    // 0x1416a3040: imul r8, rsi
    r8 = t159;

    // 0x1416a3044: xor r8, r10
    r8 = t160;

    // 0x1416a3059: sete cl
    rcx = t161;

    // 0x1416a305c: and ecx, r12d
    rcx = t162;

    // 0x1416a3063: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3956;

    // 0x1416a3067: or rdx, qword ptr [rbp - 0x68]
    rdx = t163;

    // 0x1416a306b: imul rbx, rcx
    rbx = t164;

    // 0x1416a306f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2850;

    // 0x1416a3075: mov r12, qword ptr [rbp - 0x30]
    r12 = v2792;

    // 0x1416a3086: sub r10, rbx
    r10 = t165;

    // 0x1416a308c: imul r10, rcx
    r10 = v5356;

    // 0x1416a3090: mov r14, rcx
    r14 = v5364;

    // 0x1416a3095: or rdx, qword ptr [rbp - 0x50]
    rdx = t166;

    // 0x1416a3099: sete sil
    rsi = t167;

    // 0x1416a309d: and esi, edi
    rsi = t168;

    // 0x1416a30a9: xor r11, rdi
    r11 = t169;

    // 0x1416a30ac: imul r11, rdi
    r11 = t170;

    // 0x1416a30b0: mov rcx, r11
    rcx = v5405;

    // 0x1416a30b3: shr rcx, 0x3c
    rcx = t171;

    // 0x1416a30b7: mov r15, r11
    r15 = v5405;

    // 0x1416a30ba: shr r15, 0x20
    r15 = t172;

    // 0x1416a30be: shr r15, cl
    r15 = t173;

    // 0x1416a30c1: xor r15, r11
    r15 = t174;

    // 0x1416a30c4: imul r15, rdi
    r15 = t175;

    // 0x1416a30c8: xor r15, qword ptr [rbp - 0x60]
    r15 = t176;

    // 0x1416a30cc: add r10, rbx
    r10 = t177;

    // 0x1416a30cf: mov rcx, r15
    rcx = v5445;

    // 0x1416a30d2: sub rcx, r10
    rcx = t178;

    // 0x1416a30df: add rdx, rcx
    rdx = t179;

    // 0x1416a30ec: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4080;

    // 0x1416a30f3: xor r8, rdi
    r8 = t180;

    // 0x1416a30f6: imul r8, rdi
    r8 = t181;

    // 0x1416a30fa: mov rcx, r8
    rcx = v5491;

    // 0x1416a30fd: shr rcx, 0x3c
    rcx = t182;

    // 0x1416a3101: mov r11, r8
    r11 = v5491;

    // 0x1416a3104: shr r11, 0x20
    r11 = t183;

    // 0x1416a3108: shr r11, cl
    r11 = t184;

    // 0x1416a310b: imul rdx, rsi
    rdx = t185;

    // 0x1416a310f: mov rbx, rsi
    rbx = v5389;

    // 0x1416a3112: add rdx, r10
    rdx = t186;

    // 0x1416a3115: xor r11, r8
    r11 = t187;

    // 0x1416a3118: imul r11, rdi
    r11 = t188;

    // 0x1416a311c: xor r11, r9
    r11 = t189;

    // 0x1416a312d: sub r9, rdx
    r9 = t190;

    // 0x1416a3138: mov rcx, r11
    rcx = v5545;

    // 0x1416a313b: sub rcx, rdx
    rcx = t191;

    // 0x1416a313e: sub rcx, r9
    rcx = v5579;

    // 0x1416a314b: add r10, rcx
    r10 = t192;

    // 0x1416a3158: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4445;

    // 0x1416a315f: xor rsi, rdi
    rsi = t193;

    // 0x1416a3162: imul rsi, rdi
    rsi = t194;

    // 0x1416a3166: mov rcx, rsi
    rcx = v5616;

    // 0x1416a3169: shr rcx, 0x3c
    rcx = t195;

    // 0x1416a316d: mov r8, rsi
    r8 = v5616;

    // 0x1416a3170: shr r8, 0x20
    r8 = t196;

    // 0x1416a3174: shr r8, cl
    r8 = t197;

    // 0x1416a3177: xor r8, rsi
    r8 = t198;

    // 0x1416a317a: imul r8, rdi
    r8 = t199;

    // 0x1416a317e: xor r8, r13
    r8 = t200;

    // 0x1416a318e: add rcx, rdx
    rcx = v5526;

    // 0x1416a3191: mov rdi, r8
    rdi = v5656;

    // 0x1416a3194: sub rdi, rdx
    rdi = t201;

    // 0x1416a3197: sub rdi, r9
    rdi = v5690;

    // 0x1416a319a: sub rdi, r10
    rdi = v5698;

    // 0x1416a31a7: sub rdx, rcx
    rdx = t202;

    // 0x1416a31aa: mov r10, qword ptr [rbp - 0x20]
    r10 = v4772;

    // 0x1416a31b2: sub rdi, rdx
    rdi = v5706;

    // 0x1416a31bf: add r8, rdi
    r8 = t203;

    // 0x1416a31c2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5167;

    // 0x1416a31c9: add rcx, rsi
    rcx = t204;

    // 0x1416a31cc: add rcx, rdx
    rcx = v5750;

    // 0x1416a31d9: add rdx, rcx
    rdx = t205;

    // 0x1416a31dc: mov r9, qword ptr [rbp - 0x98]
    r9 = v4700;

    // 0x1416a31e7: add rdx, r8
    rdx = v5768;

    // 0x1416a31ea: mov r11, rdx
    r11 = v5782;

    // 0x1416a31fe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2865;

    // 0x1416a3205: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5195;

    // 0x1416a3226: imul rcx, r14
    rcx = v5834;

    // 0x1416a322d: sub rax, rcx
    rax = t206;

    // 0x1416a3230: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4747;

    // 0x1416a3237: or rdx, rbx
    rdx = v5524;

    // 0x1416a323e: imul rdx, rax
    rdx = t207;

    // 0x1416a3242: mov rdi, qword ptr [rbp - 8]
    rdi = v5247;

    // 0x1416a3246: sub rdi, rcx
    rdi = t208;

    // 0x1416a3249: add rcx, rdx
    rcx = t209;

    // 0x1416a324c: sub rdi, rdx
    rdi = t210;

    // 0x1416a324f: sub rax, rdx
    rax = t211;

    // 0x1416a3256: add rcx, rdi
    rcx = v5907;

    // 0x1416a3259: sub rax, rdi
    rax = v5923;

    // 0x1416a3260: add rax, rcx
    rax = v5935;

    // 0x1416a3263: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2673;

    // 0x1416a3273: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5208;

    // 0x1416a3277: lea eax, [rdi + rcx]
    rax = t212;

    // 0x1416a327a: and eax, 0xffffff
    rax = t213;

    // 0x1416a327f: mov rdx, rdi
    rdx = v5989;

    // 0x1416a3282: mov r9, rdi
    r9 = v5989;

    // 0x1416a3285: shr rdx, 0x18
    rdx = t214;

    // 0x1416a328d: setb dil
    rdi = t215;

    // 0x1416a3291: add edx, edi
    rdx = t216;

    // 0x1416a3293: mov rcx, rdx
    rcx = v6031;

    // 0x1416a3296: shl rcx, 0x18
    rcx = t217;

    // 0x1416a329a: or rax, rcx
    rax = t218;

    // 0x1416a329d: shr r9, 0x30
    r9 = t219;

    // 0x1416a32a9: sete cl
    rcx = t220;

    // 0x1416a32ac: and ecx, edi
    rcx = t221;

    // 0x1416a32ae: add ecx, r9d
    rcx = t222;

    // 0x1416a32bb: and r11, rax
    r11 = t223;

    // 0x1416a32be: shl rcx, 0x30
    rcx = t224;

    // 0x1416a32c2: or r11, rcx
    r11 = t225;

    // 0x1416a32c5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3013;

    // 0x1416a32cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3523;

    // 0x1416a32d0: sub rcx, rdi
    rcx = v6120;

    // 0x1416a32d3: imul rcx, r14
    rcx = v6122;

    // 0x1416a32e8: imul r14, rbx
    r14 = t226;

    // 0x1416a32ec: add r14, rcx
    r14 = t227;

    // 0x1416a32f9: mov rcx, r12
    rcx = v5345;

    // 0x1416a332b: or r8, qword ptr [rbp - 0x40]
    r8 = v2820;

    // 0x1416a333c: add r12, r15
    r12 = t228;

    // 0x1416a333f: imul r12, rbx
    r12 = t229;

    // 0x1416a3343: sub rax, r12
    rax = t230;

    // 0x1416a3350: add r13, rax
    r13 = t231;

    // 0x1416a3353: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5182;

    // 0x1416a3357: sub rcx, r11
    rcx = t232;

    // 0x1416a335a: lea rax, [r14 + rdi]
    rax = v6152;

    // 0x1416a3362: neg r14
    r14 = t233;

    // 0x1416a3365: mov rax, r14
    rax = v6292;

    // 0x1416a3368: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4747;

    // 0x1416a3377: mov rax, qword ptr [rbp - 0x20]
    rax = v4772;

    // 0x1416a337b: or r8, rax
    r8 = v6319;

    // 0x1416a337e: or r8, rbx
    r8 = v5524;

    // 0x1416a3381: or r8, rdi
    r8 = v6328;

    // 0x1416a3392: imul r9, qword ptr [rbp - 0x38]
    r9 = t234;

    // 0x1416a33a1: add rsi, r9
    rsi = t235;

    // 0x1416a33a4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5370;

    // 0x1416a33ab: imul rsi, rdx
    rsi = v6354;

    // 0x1416a33b3: sub r9, rsi
    r9 = t236;

    // 0x1416a33c0: add rsi, r9
    rsi = t237;

    // 0x1416a33ca: imul rsi, rbx
    rsi = t238;

    // 0x1416a33d2: sub r9, rsi
    r9 = t239;

    // 0x1416a33df: add rsi, r9
    rsi = t240;

    // 0x1416a33ea: or rdi, rax
    rdi = v6319;

    // 0x1416a33ed: mov rax, rdx
    rax = v6362;

    // 0x1416a33f0: or rax, rbx
    rax = t241;

    // 0x1416a33f3: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4700;

    // 0x1416a33fa: or rax, rbx
    rax = v6465;

    // 0x1416a33fd: or rax, rdi
    rax = v6474;

    // 0x1416a3400: imul rax, rcx
    rax = t242;

    // 0x1416a3404: add rax, r11
    rax = t243;

    // 0x1416a3407: mov r11, qword ptr [rbp - 0x10]
    r11 = v2673;

    // 0x1416a340f: mov rax, qword ptr [rbp - 0x88]
    rax = v2865;

    // 0x1416a3437: imul rsi, rdx
    rsi = v6543;

    // 0x1416a3445: mov rax, qword ptr [rbp - 0xe0]
    rax = v5221;

    // 0x1416a344c: imul rcx, rax
    rcx = t244;

    // 0x1416a3450: mov r15, qword ptr [rbp - 8]
    r15 = v5247;

    // 0x1416a3454: sub rax, r15
    rax = t245;

    // 0x1416a3457: imul rdx, rax
    rdx = v6565;

    // 0x1416a345b: sub rcx, r15
    rcx = t246;

    // 0x1416a345e: sub rcx, rdx
    rcx = t247;

    // 0x1416a3461: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t248;

    // 0x1416a3469: sub rax, rdx
    rax = t249;

    // 0x1416a346c: add rdx, r15
    rdx = t250;

    // 0x1416a346f: add rdx, rcx
    rdx = t251;

    // 0x1416a3472: sub rax, rcx
    rax = t252;

    // 0x1416a3475: or rdi, rbx
    rdi = v6472;

    // 0x1416a347c: add rax, rdx
    rax = v6613;

    // 0x1416a3486: mov rax, r14
    rax = v6292;

    // 0x1416a3489: sub rax, qword ptr [rbp - 0xb8]
    rax = v6659;

    // 0x1416a3490: add rax, qword ptr [rbp - 0x100]
    rax = t253;

    // 0x1416a3497: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6279;

    // 0x1416a349b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6304;

    // 0x1416a349f: add rdi, rdx
    rdi = v6677;

    // 0x1416a34a2: sub rax, rdx
    rax = v6669;

    // 0x1416a34a5: sub r14, rdx
    r14 = v6292;

    // 0x1416a34a8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4772;

    // 0x1416a34b0: add rdi, rax
    rdi = v6681;

    // 0x1416a34b3: sub r14, rax
    r14 = v6697;

    // 0x1416a34ba: add r14, rdi
    r14 = v6711;

    // 0x1416a34c4: mov rax, qword ptr [rbp - 0xf0]
    rax = v5048;

    // 0x1416a34d2: mov rax, qword ptr [rbp - 8]
    rax = v5247;

    // 0x1416a34d6: sub rax, qword ptr [rbp - 0x88]
    rax = t254;

    // 0x1416a34dd: sub rax, qword ptr [rbp - 0x48]
    rax = t255;

    // 0x1416a34e1: mov rcx, rax
    rcx = v6773;

    // 0x1416a34ee: add rax, rcx
    rax = t256;

    // 0x1416a34f1: or r8, rbx
    r8 = v6335;

    // 0x1416a34f4: imul r8, rax
    r8 = t257;

    // 0x1416a34f8: add r10, r8
    r10 = t258;

    // 0x1416a3506: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4080;

    // 0x1416a350d: sub rcx, rsi
    rcx = t259;

    // 0x1416a351a: add rcx, rax
    rcx = t260;

    // 0x1416a351d: mov r14, qword ptr [rbp - 0x58]
    r14 = v5875;

    // 0x1416a3521: imul r14, rcx
    r14 = t261;

    // 0x1416a3525: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5234;

    // 0x1416a352c: sub r10, rsi
    r10 = t262;

    // 0x1416a352f: sub r10, r14
    r10 = t263;

    // 0x1416a3532: add r10, rax
    r10 = t264;

    // 0x1416a3535: sub rcx, r14
    rcx = t265;

    // 0x1416a3538: add r14, rsi
    r14 = t266;

    // 0x1416a353f: mov r8, rdx
    r8 = v6705;

    // 0x1416a3542: sub rcx, r10
    rcx = v6883;

    // 0x1416a3545: add r14, r10
    r14 = v6891;

    // 0x1416a3552: add rax, r14
    rax = t267;

    // 0x1416a3559: add rax, rcx
    rax = v6923;

    // 0x1416a3563: mov r14, qword ptr [rbp - 0x90]
    r14 = v5167;

    // 0x1416a356a: mov rax, qword ptr [rbp - 0x60]
    rax = v5656;

    // 0x1416a356e: add rax, r14
    rax = t268;

    // 0x1416a3571: sub rax, r12
    rax = t269;

    // 0x1416a3574: sub rax, r13
    rax = v6966;

    // 0x1416a3577: mov rcx, rax
    rcx = v6974;

    // 0x1416a3584: add rax, rcx
    rax = t270;

    // 0x1416a3587: add r13, r12
    r13 = v6247;

    // 0x1416a3594: add rcx, r13
    rcx = t271;

    // 0x1416a359b: add rcx, rax
    rcx = v7004;

    // 0x1416a35af: imul rax, qword ptr [rbp - 0x38]
    rax = t272;

    // 0x1416a35b4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3339;

    // 0x1416a35bb: add rax, rcx
    rax = t273;

    // 0x1416a35be: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5081;

    // 0x1416a35c5: sub rcx, r10
    rcx = t274;

    // 0x1416a35d2: add rdx, rcx
    rdx = t275;

    // 0x1416a35e7: add rsi, qword ptr [rbp - 0x78]
    rsi = t276;

    // 0x1416a35eb: sub rcx, rdx
    rcx = v7053;

    // 0x1416a35ee: add rsi, rcx
    rsi = t277;

    // 0x1416a35f6: mov rcx, r10
    rcx = v7051;

    // 0x1416a35f9: add rcx, r14
    rcx = t278;

    // 0x1416a35fc: add rcx, rdx
    rcx = v7107;

    // 0x1416a35ff: mov rdx, rcx
    rdx = v7115;

    // 0x1416a360c: add rcx, rdx
    rcx = t279;

    // 0x1416a360f: add rcx, rsi
    rcx = v7127;

    // 0x1416a3619: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6441;

    // 0x1416a361d: sub r9, rsi
    r9 = v6423;

    // 0x1416a362a: add rcx, r9
    rcx = t280;

    // 0x1416a3631: sub r9, rcx
    r9 = v7156;

    // 0x1416a363e: add rdx, r9
    rdx = t281;

    // 0x1416a3645: add rax, qword ptr [rbp - 0x40]
    rax = t282;

    // 0x1416a3649: add rax, qword ptr [rbp - 0x30]
    rax = t283;

    // 0x1416a364d: add rax, rsi
    rax = v7208;

    // 0x1416a3650: add rax, rcx
    rax = v7216;

    // 0x1416a3653: add rax, rdx
    rax = v7224;

    // 0x1416a3660: add rcx, rax
    rcx = t284;

    // 0x1416a3663: add rcx, qword ptr [rbp - 0x68]
    rcx = t285;

    // 0x1416a3667: mov r12, r11
    r12 = v6500;

    // 0x1416a3671: pop rbp
    rbp = v2057;

    // 0x140408e9a: mov rsp, r12
    rsp = v7258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5955;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6492;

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
    r9 = v6640;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6731;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6750;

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
    rdi = v6804;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140408eaa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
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
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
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

    // 0x1403920fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018c31c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018c32d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416a2842: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416a286e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5fb3e048b2bd03d7;

    // 0x1416a2874: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1416a2884: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5fb3e048b2bd03d8;

    // 0x1416a288d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1416a28c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfa37ab9b542712c4;

    // 0x1416a28cd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x1416a28e4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2865;

    // 0x1416a2908: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbfdc9916cf1e3c7e;

    // 0x1416a2911: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2998;

    // 0x1416a292d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1416a2951: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3083;

    // 0x1416a2963: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3013;

    // 0x1416a2989: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v2673;

    // 0x1416a2a1d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3339;

    // 0x1416a2a41: cmp rdi, r15
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2a48: cmp rcx, r15
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2a6e: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2a74: cmp r11, r8
    *(bytes<0>*)<sym> = v3369;

    // 0x1416a2a8b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3523;

    // 0x1416a2aa7: cmp rdi, r10
    *(bytes<0>*)<sym> = v3311;

    // 0x1416a2aad: cmp rcx, r10
    *(bytes<0>*)<sym> = v3304;

    // 0x1416a2ac9: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416a2add: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0xee;
    *(uint8_t*)0x7fff001fed35 = 0xb1;
    *(uint8_t*)0x7fff001fed34 = 0xd4;
    *(uint8_t*)0x7fff001fed33 = 0x28;
    *(uint8_t*)0x7fff001fed32 = 0xb6;
    *(uint8_t*)0x7fff001fed31 = 0xfd;
    *(uint64_t*)0x7fff001fed30 = v3661;

    // 0x1416a2b02: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3717;

    // 0x1416a2b7c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v3858;

    // 0x1416a2bb3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v3838;

    // 0x1416a2bc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1416a2bcd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3974;

    // 0x1416a2c0f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v4054;

    // 0x1416a2c92: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t398;
    *(uint8_t*)0x7fff001fed86 = t399;
    *(uint8_t*)0x7fff001fed85 = t400;
    *(uint8_t*)0x7fff001fed84 = t401;
    *(uint8_t*)0x7fff001fed83 = t402;
    *(uint8_t*)0x7fff001fed82 = t403;
    *(uint8_t*)0x7fff001fed81 = t404;
    *(uint64_t*)0x7fff001fed80 = v4080;

    // 0x1416a2d1b: cmp r15, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x1416a2d2d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4377;

    // 0x1416a2db7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t406;
    *(uint8_t*)0x7fff001fed6e = t407;
    *(uint8_t*)0x7fff001fed6d = t408;
    *(uint8_t*)0x7fff001fed6c = t409;
    *(uint8_t*)0x7fff001fed6b = t410;
    *(uint8_t*)0x7fff001fed6a = t411;
    *(uint8_t*)0x7fff001fed69 = t412;
    *(uint64_t*)0x7fff001fed68 = v4445;

    // 0x1416a2e3a: cmp r12, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x1416a2e4c: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4700;

    // 0x1416a2e5d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4732;

    // 0x1416a2e6b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4747;

    // 0x1416a2e7a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4772;

    // 0x1416a2f74: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t414;
    *(uint8_t*)0x7fff001fed46 = t415;
    *(uint8_t*)0x7fff001fed45 = t416;
    *(uint8_t*)0x7fff001fed44 = t417;
    *(uint8_t*)0x7fff001fed43 = t418;
    *(uint8_t*)0x7fff001fed42 = t419;
    *(uint8_t*)0x7fff001fed41 = t420;
    *(uint64_t*)0x7fff001fed40 = v5048;

    // 0x1416a2f91: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t421;
    *(uint8_t*)0x7fff001fed3e = t422;
    *(uint8_t*)0x7fff001fed3d = t423;
    *(uint8_t*)0x7fff001fed3c = t424;
    *(uint8_t*)0x7fff001fed3b = t425;
    *(uint8_t*)0x7fff001fed3a = t426;
    *(uint8_t*)0x7fff001fed39 = t427;
    *(uint64_t*)0x7fff001fed38 = v5081;

    // 0x1416a2fda: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x53;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0xb1;
    *(uint8_t*)0x7fff001feda4 = 0x1d;
    *(uint8_t*)0x7fff001feda3 = 0x29;
    *(uint8_t*)0x7fff001feda2 = 0xd;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v5167;

    // 0x1416a2fe9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t428;
    *(uint8_t*)0x7fff001fedc6 = t429;
    *(uint8_t*)0x7fff001fedc5 = t430;
    *(uint8_t*)0x7fff001fedc4 = t431;
    *(uint8_t*)0x7fff001fedc3 = t432;
    *(uint8_t*)0x7fff001fedc2 = t433;
    *(uint8_t*)0x7fff001fedc1 = t434;
    *(uint64_t*)0x7fff001fedc0 = v5182;

    // 0x1416a2ff1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v5195;

    // 0x1416a2ffc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t435;
    *(uint8_t*)0x7fff001fedee = t436;
    *(uint8_t*)0x7fff001feded = t437;
    *(uint8_t*)0x7fff001fedec = t438;
    *(uint8_t*)0x7fff001fedeb = t439;
    *(uint8_t*)0x7fff001fedea = t440;
    *(uint8_t*)0x7fff001fede9 = t441;
    *(uint64_t*)0x7fff001fede8 = v5208;

    // 0x1416a3007: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t442;
    *(uint8_t*)0x7fff001fed56 = t443;
    *(uint8_t*)0x7fff001fed55 = t444;
    *(uint8_t*)0x7fff001fed54 = t445;
    *(uint8_t*)0x7fff001fed53 = t446;
    *(uint8_t*)0x7fff001fed52 = t447;
    *(uint8_t*)0x7fff001fed51 = t448;
    *(uint64_t*)0x7fff001fed50 = v5221;

    // 0x1416a3015: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v5234;

    // 0x1416a3023: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v5247;

    // 0x1416a3039: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v5264;

    // 0x1416a3051: cmp r8, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x1416a305c: and ecx, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x1416a305f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v5310;

    // 0x1416a309d: and esi, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1416a311f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t473;
    *(uint8_t*)0x7fff001fedbe = t474;
    *(uint8_t*)0x7fff001fedbd = t475;
    *(uint8_t*)0x7fff001fedbc = t476;
    *(uint8_t*)0x7fff001fedbb = t477;
    *(uint8_t*)0x7fff001fedba = t478;
    *(uint8_t*)0x7fff001fedb9 = t479;
    *(uint64_t*)0x7fff001fedb8 = v5545;

    // 0x1416a3181: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t480;
    *(uint8_t*)0x7fff001fedd6 = t481;
    *(uint8_t*)0x7fff001fedd5 = t482;
    *(uint8_t*)0x7fff001fedd4 = t483;
    *(uint8_t*)0x7fff001fedd3 = t484;
    *(uint8_t*)0x7fff001fedd2 = t485;
    *(uint8_t*)0x7fff001fedd1 = t486;
    *(uint64_t*)0x7fff001fedd0 = v5656;

    // 0x1416a31ed: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t487;
    *(uint8_t*)0x7fff001fedce = t488;
    *(uint8_t*)0x7fff001fedcd = t489;
    *(uint8_t*)0x7fff001fedcc = t490;
    *(uint8_t*)0x7fff001fedcb = t491;
    *(uint8_t*)0x7fff001fedca = t492;
    *(uint8_t*)0x7fff001fedc9 = t493;
    *(uint64_t*)0x7fff001fedc8 = v5782;

    // 0x1416a321f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5370;

    // 0x1416a323a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t494;
    *(uint8_t*)0x7fff001fedde = t495;
    *(uint8_t*)0x7fff001feddd = t496;
    *(uint8_t*)0x7fff001feddc = t497;
    *(uint8_t*)0x7fff001feddb = t498;
    *(uint8_t*)0x7fff001fedda = t499;
    *(uint8_t*)0x7fff001fedd9 = t500;
    *(uint64_t*)0x7fff001fedd8 = v5875;

    // 0x1416a3267: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v5790;

    // 0x1416a326a: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v5955;

    // 0x1416a3277: lea eax, [rdi + rcx]
    *(bytes<0>*)<sym> = t515;

    // 0x1416a327a: and eax, 0xffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1416a328b: cmp eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1416a3291: add edx, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1416a32a3: test edx, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x1416a32ac: and ecx, edi
    *(bytes<0>*)<sym> = t520;

    // 0x1416a32ae: add ecx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x1416a32ff: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x64;
    *(uint8_t*)0x7fff001fedee = 0x5b;
    *(uint8_t*)0x7fff001feded = 0xde;
    *(uint8_t*)0x7fff001fedec = 0xd2;
    *(uint8_t*)0x7fff001fedeb = 0xbd;
    *(uint8_t*)0x7fff001fedea = 0x64;
    *(uint8_t*)0x7fff001fede9 = 0x48;
    *(uint64_t*)0x7fff001fede8 = v6164;

    // 0x1416a3310: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa6;
    *(uint8_t*)0x7fff001fee1e = 0x29;
    *(uint8_t*)0x7fff001fee1d = 0xf2;
    *(uint8_t*)0x7fff001fee1c = 0x14;
    *(uint8_t*)0x7fff001fee1b = 0x10;
    *(uint8_t*)0x7fff001fee1a = 0xbf;
    *(uint8_t*)0x7fff001fee19 = 0x4b;
    *(uint64_t*)0x7fff001fee18 = v6184;

    // 0x1416a335e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t522;
    *(uint8_t*)0x7fff001fedc6 = t523;
    *(uint8_t*)0x7fff001fedc5 = t524;
    *(uint8_t*)0x7fff001fedc4 = t525;
    *(uint8_t*)0x7fff001fedc3 = t526;
    *(uint8_t*)0x7fff001fedc2 = t527;
    *(uint8_t*)0x7fff001fedc1 = t528;
    *(uint64_t*)0x7fff001fedc0 = v6279;

    // 0x1416a3373: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6304;

    // 0x1416a33af: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t529;
    *(uint8_t*)0x7fff001fedf6 = t530;
    *(uint8_t*)0x7fff001fedf5 = t531;
    *(uint8_t*)0x7fff001fedf4 = t532;
    *(uint8_t*)0x7fff001fedf3 = t533;
    *(uint8_t*)0x7fff001fedf2 = t534;
    *(uint8_t*)0x7fff001fedf1 = t535;
    *(uint64_t*)0x7fff001fedf0 = v6364;

    // 0x1416a33c3: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t536;
    *(uint8_t*)0x7fff001fed76 = t537;
    *(uint8_t*)0x7fff001fed75 = t538;
    *(uint8_t*)0x7fff001fed74 = t539;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v5524;

    // 0x1416a33ce: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v6408;

    // 0x1416a33e6: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6441;

    // 0x1416a340b: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t547;
    *(uint8_t*)0x7fff001fee76 = t548;
    *(uint8_t*)0x7fff001fee75 = t549;
    *(uint8_t*)0x7fff001fee74 = t550;
    *(uint8_t*)0x7fff001fee73 = t551;
    *(uint8_t*)0x7fff001fee72 = t552;
    *(uint8_t*)0x7fff001fee71 = t553;
    *(uint64_t*)0x7fff001fee70 = v6492;

    // 0x1416a347f: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t554;
    *(uint8_t*)0x7fff001fef2e = t555;
    *(uint8_t*)0x7fff001fef2d = t556;
    *(uint8_t*)0x7fff001fef2c = t557;
    *(uint8_t*)0x7fff001fef2b = t558;
    *(uint8_t*)0x7fff001fef2a = t559;
    *(uint8_t*)0x7fff001fef29 = t560;
    *(uint64_t*)0x7fff001fef28 = v6640;

    // 0x1416a34bd: mov qword ptr [r11 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v6731;

    // 0x1416a34cb: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t568;
    *(uint8_t*)0x7fff001fef3e = t569;
    *(uint8_t*)0x7fff001fef3d = t570;
    *(uint8_t*)0x7fff001fef3c = t571;
    *(uint8_t*)0x7fff001fef3b = t572;
    *(uint8_t*)0x7fff001fef3a = t573;
    *(uint8_t*)0x7fff001fef39 = t574;
    *(uint64_t*)0x7fff001fef38 = v6750;

    // 0x1416a34fb: mov qword ptr [r11 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v6804;

    // 0x1416a355c: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v6935;

    // 0x1416a359e: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t589;
    *(uint8_t*)0x7fff001fefde = t590;
    *(uint8_t*)0x7fff001fefdd = t591;
    *(uint8_t*)0x7fff001fefdc = t592;
    *(uint8_t*)0x7fff001fefdb = t593;
    *(uint8_t*)0x7fff001fefda = t594;
    *(uint8_t*)0x7fff001fefd9 = t595;
    *(uint64_t*)0x7fff001fefd8 = v7016;

    // 0x1416a3612: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t596;
    *(uint8_t*)0x7fff001fefe6 = t597;
    *(uint8_t*)0x7fff001fefe5 = t598;
    *(uint8_t*)0x7fff001fefe4 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v7135;

    // 0x140408e9d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140408ea2;

    // 0x140408eaa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140408eae;

    // 0xa5eeb1d428b6fda7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t603;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t603;

    // 0xa5eeb1d428b6fda9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t604;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t604;

    // 0xa5eeb1d428b6fdab: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t605;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t605;

    // 0xa5eeb1d428b6fdad: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t606;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t606;

    // 0xa5eeb1d428b6fdaf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t607;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t607;

    // 0xa5eeb1d428b6fdb1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t608;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t608;

    // 0xa5eeb1d428b6fdb3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t609;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t609;

    // 0xa5eeb1d428b6fdb5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t610;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t610;

    // 0xa5eeb1d428b6fdb7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t611;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t611;

    // 0xa5eeb1d428b6fdb9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t612;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t612;

    // 0xa5eeb1d428b6fdbb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t613;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t613;

    // 0xa5eeb1d428b6fdbd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t614;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t614;

    // 0xa5eeb1d428b6fdbf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t615;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t615;

    // 0xa5eeb1d428b6fdc1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t616;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t616;

    // 0xa5eeb1d428b6fdc3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t617;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t617;

    // 0xa5eeb1d428b6fdc5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t618;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t618;

    // 0xa5eeb1d428b6fdc7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t619;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t619;

    // 0xa5eeb1d428b6fdc9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t620;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t620;

    // 0xa5eeb1d428b6fdcb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t621;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t621;

    // 0xa5eeb1d428b6fdcd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t622;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t622;

    // 0xa5eeb1d428b6fdcf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t623;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t623;

    // 0xa5eeb1d428b6fdd1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t624;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t624;

    // 0xa5eeb1d428b6fdd3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t625;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t625;

    // 0xa5eeb1d428b6fdd5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t626;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t626;

    // 0xa5eeb1d428b6fdd7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t627;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t627;

    // 0xa5eeb1d428b6fdd9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t628;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t628;

    // 0xa5eeb1d428b6fddb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t629;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t629;

    // 0xa5eeb1d428b6fddd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t630;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t630;

    // 0xa5eeb1d428b6fddf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t631;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t631;

    // 0xa5eeb1d428b6fde1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t632;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t632;

    // 0xa5eeb1d428b6fde3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t633;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t633;

    // 0xa5eeb1d428b6fde5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t634;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t634;

    // 0xa5eeb1d428b6fde7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t635;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t635;

    // 0xa5eeb1d428b6fde9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t636;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t636;

    // 0xa5eeb1d428b6fdeb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t637;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t637;

    // 0xa5eeb1d428b6fded: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t638;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t638;

    // 0xa5eeb1d428b6fdef: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t639;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t639;

    // 0xa5eeb1d428b6fdf1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t640;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t640;

    // 0xa5eeb1d428b6fdf3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t641;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t641;

    // 0xa5eeb1d428b6fdf5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t642;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t642;

    // 0xa5eeb1d428b6fdf7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t643;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t643;

    // 0xa5eeb1d428b6fdf9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t644;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t644;

    // 0xa5eeb1d428b6fdfb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t645;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t645;
```
