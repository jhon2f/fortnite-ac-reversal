# Devirtualized pseudocode — chain driver_1403bccd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bccd7` |
| seed | `0xe81a31aabc568bb4` |
| insns_emulated | `3273` |
| expected_insns | `862` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9590d9cc78be1375` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 824 |
| raw mem_writes | 5696 |
| stmts after lifting | 1906 |
| constant-only writes before fold | 1089 |
| constant-only writes after fold  | 1089 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 563 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.97 |

## Final register state (meta.final_regs)

```
   rax = 0x9590d9cc78be011b
   rcx = 0x20
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9590d9cc78be1377
```

## CSE common sub-expressions

```
    t1 = (v4577 ^ v4575)
    t2 = (v4581 * v4575)
    t3 = (v4592 >> 0x3c)
    t4 = (v4601 >> 0x20)
    t5 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
    t6 = (v4610 ^ v4588)
    t7 = (v4635 * v4575)
    t8 = (v4648 ^ v4646)
    t9 = (v4652 * v4646)
   t10 = (v4663 >> 0x3c)
   t11 = (v4672 >> 0x20)
   t12 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t13 = (v4681 ^ v4659)
   t14 = (v4688 * v4646)
   t15 = (v4642 ^ v4695)
   t16 = (v4717 ^ v4710)
   t17 = concat(0x0, ((v4731 == 0) ? 0x1 : 0x0))
   t18 = (v4737 ^ v4735)
   t19 = (v4739 * v4735)
   t20 = (v4750 >> 0x3c)
   t21 = (v4759 >> 0x20)
   t22 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t23 = (v4768 ^ v4746)
   t24 = (v4775 * v4735)
   t25 = (v4782 ^ v4695)
   t26 = (v4793 ^ v4786)
   t27 = concat(0x0, ((v4807 == 0) ? 0x1 : 0x0))
   t28 = (v4813 ^ v4811)
   t29 = (v4815 * v4811)
   t30 = (v4826 >> 0x3c)
   t31 = (v4835 >> 0x20)
   t32 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t33 = (v4844 ^ v4822)
   t34 = (v4851 * v4811)
   t35 = (v4858 ^ v4695)
   t36 = (v4869 ^ v4862)
   t37 = concat(0x0, ((v4883 == 0) ? 0x1 : 0x0))
   t38 = (v4802 | v4726)
   t39 = (v4887 | v4878)
   t40 = concat(0x0, ((v4899 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4905)
   t42 = (v4926 ^ v4924)
   t43 = (v4928 * v4924)
   t44 = (v4939 >> 0x3c)
   t45 = (v4948 >> 0x20)
   t46 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
   t47 = (v4957 ^ v4935)
   t48 = (v4973 ^ v4971)
   t49 = (v4975 * v4971)
   t50 = (v4986 >> 0x3c)
   t51 = (v4995 >> 0x20)
   t52 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t53 = (v4964 * v4924)
   t54 = (v5004 ^ v4982)
   t55 = (v5015 * v4971)
   t56 = (v5022 ^ v5011)
   t57 = (v5035 ^ v5033)
   t58 = (v5048 * v5033)
   t59 = (v5059 >> 0x3c)
   t60 = (v5068 >> 0x20)
   t61 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
   t62 = (v5084 ^ v5026)
   t63 = (v5077 ^ v5055)
   t64 = (v5093 * v5033)
   t65 = (v5100 ^ v5011)
   t66 = (v5111 ^ v5104)
   t67 = (v5113 | v5086)
   t68 = (v4650 ^ v5127)
   t69 = (v5129 * v5127)
   t70 = (v5140 >> 0x3c)
   t71 = (v5149 >> 0x20)
   t72 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t73 = (v5158 ^ v5136)
   t74 = (v5165 * v5127)
   t75 = (v5172 ^ v5011)
   t76 = (v5183 ^ v5176)
   t77 = (v5185 | v5120)
   t78 = concat(0x0, ((v5215 == 1) ? 0x1 : 0x0))
   t79 = (v4885 | v4809)
   t80 = (v4733 | v5237)
   t81 = (v5300 * v5280)
   t82 = (v5306 + v5302)
   t83 = (v5331 | v4906)
   t84 = (v5358 | v5345)
   t85 = (v5372 * v5365)
   t86 = (v5389 + v5374)
   t87 = (v5401 * v5365)
   t88 = (v5407 + v5403)
   t89 = (v5308 * 0x600000000400)
   t90 = (v5399 * v2054)
   t91 = (v5409 * v2055)
   t92 = (v5464 * v5365)
   t93 = (v5470 + v5466)
   t94 = (v5472 * v2059)
   t95 = (v5786 ^ v5782)
   t96 = (v5788 * v5782)
   t97 = (v5799 >> 0x3c)
   t98 = (v5808 >> 0x20)
   t99 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t100 = (v5817 ^ v5795)
  t101 = (v5824 * v5782)
  t102 = (v5831 ^ v4695)
  t103 = (v5856 - v5774)
  t104 = (v5858 - v5852)
  t105 = (v5874 + v5866)
  t106 = (v5884 * v5365)
  t107 = (v5890 + v5886)
  t108 = (v5892 * v5784)
  t109 = (v5784 ^ v5904)
  t110 = (v5906 * v5904)
  t111 = (v5917 >> 0x3c)
  t112 = (v5926 >> 0x20)
  t113 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t114 = (v5935 ^ v5913)
  t115 = (v5942 * v5904)
  t116 = (v5949 ^ v5011)
  t117 = (v5876 * v5960)
  t118 = (v5852 + v5962)
  t119 = (v5966 + v5774)
  t120 = (v5835 + v5994)
  t121 = (v5994 + v5953)
  t122 = (v5953 - v5774)
  t123 = (v6026 - v5852)
  t124 = (v6034 - v5962)
  t125 = (v6050 - v5968)
  t126 = (v6072 + v6064)
  t127 = (v5968 + v5990)
  t128 = (v6098 + v6090)
  t129 = (v6126 + v5534)
  t130 = (v6141 - v6133)
  t131 = (v6151 + v6143)
  t132 = (v6202 + v6133)
  t133 = (v6153 * v6195)
  t134 = (v6204 + v6212)
  t135 = (v6287 * v6195)
  t136 = (v6295 + v6285)
  t137 = (v6331 * v5365)
  t138 = (v6337 + v6333)
  t139 = (v6339 * v6347)
  t140 = (v6377 - v6347)
  t141 = (v6379 * v6195)
  t142 = (v6387 + v6347)
  t143 = (v6424 + v6416)
  t144 = (v6426 * v5960)
  t145 = (v6434 + v6450)
  t146 = (v6442 - v6450)
  t147 = (v6470 - v6454)
  t148 = (v6494 + v6486)
  t149 = (v6512 + v6504)
  t150 = (v6547 + v5534)
  t151 = (v6549 + v6163)
  t152 = (v6573 - v6567)
  t153 = (v6583 + v6575)
  t154 = (v6593 + v6567)
  t155 = (v6910 * v5960)
  t156 = (v6900 - v6918)
  t157 = (v6930 + v6922)
  t158 = (v6952 + v6944)
  t159 = (v6990 + v6918)
  t160 = (v7022 + v7014)
  t161 = (v7024 + v6114)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = (extract<31:0>(v4903) & 0x1)
  t247 = extract<63:56>(v4906)
  t248 = extract<55:48>(v4906)
  t249 = extract<47:40>(v4906)
  t250 = extract<39:32>(v4906)
  t251 = extract<31:24>(v4905)
  t252 = extract<23:16>(v4905)
  t253 = extract<15:8>(v4905)
  t254 = extract<63:56>(v4650)
  t255 = extract<55:48>(v4650)
  t256 = extract<47:40>(v4650)
  t257 = extract<39:32>(v4650)
  t258 = extract<31:24>(v4650)
  t259 = extract<23:16>(v4650)
  t260 = extract<15:8>(v4650)
  t261 = extract<63:56>(v5365)
  t262 = extract<55:48>(v5365)
  t263 = extract<47:40>(v5365)
  t264 = extract<39:32>(v5365)
  t265 = extract<31:24>(v5365)
  t266 = extract<23:16>(v5365)
  t267 = extract<15:8>(v5365)
  t268 = extract<63:56>(v5419)
  t269 = extract<55:48>(v5419)
  t270 = extract<47:40>(v5419)
  t271 = extract<39:32>(v5419)
  t272 = extract<31:24>(v5419)
  t273 = extract<23:16>(v5419)
  t274 = extract<15:8>(v5419)
  t275 = extract<63:56>(v5434)
  t276 = extract<55:48>(v5434)
  t277 = extract<47:40>(v5434)
  t278 = extract<39:32>(v5434)
  t279 = extract<31:24>(v5434)
  t280 = extract<23:16>(v5434)
  t281 = extract<15:8>(v5434)
  t282 = extract<63:56>(v5449)
  t283 = extract<55:48>(v5449)
  t284 = extract<47:40>(v5449)
  t285 = extract<39:32>(v5449)
  t286 = extract<31:24>(v5449)
  t287 = extract<23:16>(v5449)
  t288 = extract<15:8>(v5449)
  t289 = extract<63:56>(v5480)
  t290 = extract<55:48>(v5480)
  t291 = extract<47:40>(v5480)
  t292 = extract<39:32>(v5480)
  t293 = extract<31:24>(v5480)
  t294 = extract<23:16>(v5480)
  t295 = extract<15:8>(v5480)
  t296 = extract<63:56>(v5508)
  t297 = extract<55:48>(v5508)
  t298 = extract<47:40>(v5508)
  t299 = extract<39:32>(v5508)
  t300 = extract<31:24>(v5508)
  t301 = extract<23:16>(v5508)
  t302 = extract<15:8>(v5508)
  t303 = extract<63:56>(v5534)
  t304 = extract<55:48>(v5534)
  t305 = extract<47:40>(v5534)
  t306 = extract<39:32>(v5534)
  t307 = extract<31:24>(v5534)
  t308 = extract<23:16>(v5534)
  t309 = extract<15:8>(v5534)
  t310 = extract<63:56>(v5547)
  t311 = extract<55:48>(v5547)
  t312 = extract<47:40>(v5547)
  t313 = extract<39:32>(v5547)
  t314 = extract<31:24>(v5547)
  t315 = extract<23:16>(v5547)
  t316 = extract<15:8>(v5547)
  t317 = extract<63:56>(v5560)
  t318 = extract<55:48>(v5560)
  t319 = extract<47:40>(v5560)
  t320 = extract<39:32>(v5560)
  t321 = extract<31:24>(v5560)
  t322 = extract<23:16>(v5560)
  t323 = extract<15:8>(v5560)
  t324 = extract<63:56>(v6114)
  t325 = extract<55:48>(v6114)
  t326 = extract<47:40>(v6114)
  t327 = extract<39:32>(v6114)
  t328 = extract<31:24>(v6114)
  t329 = extract<23:16>(v6114)
  t330 = extract<15:8>(v6114)
  t331 = extract<63:56>(v6216)
  t332 = extract<55:48>(v6216)
  t333 = extract<47:40>(v6216)
  t334 = extract<39:32>(v6216)
  t335 = extract<31:24>(v6216)
  t336 = extract<23:16>(v6216)
  t337 = extract<15:8>(v6216)
  t338 = extract<63:56>(v6246)
  t339 = extract<55:48>(v6246)
  t340 = extract<47:40>(v6246)
  t341 = extract<39:32>(v6246)
  t342 = extract<31:24>(v6246)
  t343 = extract<23:16>(v6246)
  t344 = extract<15:8>(v6246)
  t345 = extract<63:56>(v6259)
  t346 = extract<55:48>(v6259)
  t347 = extract<47:40>(v6259)
  t348 = extract<39:32>(v6259)
  t349 = extract<31:24>(v6259)
  t350 = extract<23:16>(v6259)
  t351 = extract<15:8>(v6259)
  t352 = extract<63:56>(v5900)
  t353 = extract<55:48>(v5900)
  t354 = extract<47:40>(v5900)
  t355 = extract<39:32>(v5900)
  t356 = extract<31:24>(v5900)
  t357 = extract<23:16>(v5900)
  t358 = extract<15:8>(v5900)
  t359 = extract<63:56>(v6299)
  t360 = extract<55:48>(v6299)
  t361 = extract<47:40>(v6299)
  t362 = extract<39:32>(v6299)
  t363 = extract<31:24>(v6299)
  t364 = extract<23:16>(v6299)
  t365 = extract<15:8>(v6299)
  t366 = extract<63:56>(v6318)
  t367 = extract<55:48>(v6318)
  t368 = extract<47:40>(v6318)
  t369 = extract<39:32>(v6318)
  t370 = extract<31:24>(v6318)
  t371 = extract<23:16>(v6318)
  t372 = extract<15:8>(v6318)
  t373 = extract<63:56>(v6349)
  t374 = extract<55:48>(v6349)
  t375 = extract<47:40>(v6349)
  t376 = extract<39:32>(v6349)
  t377 = extract<31:24>(v6349)
  t378 = extract<23:16>(v6349)
  t379 = extract<15:8>(v6349)
  t380 = extract<63:56>(v6364)
  t381 = extract<55:48>(v6364)
  t382 = extract<47:40>(v6364)
  t383 = extract<39:32>(v6364)
  t384 = extract<31:24>(v6364)
  t385 = extract<23:16>(v6364)
  t386 = extract<15:8>(v6364)
  t387 = extract<63:56>(v6391)
  t388 = extract<55:48>(v6391)
  t389 = extract<47:40>(v6391)
  t390 = extract<39:32>(v6391)
  t391 = extract<31:24>(v6391)
  t392 = extract<23:16>(v6391)
  t393 = extract<15:8>(v6391)
  t394 = extract<63:56>(v6528)
  t395 = extract<55:48>(v6528)
  t396 = extract<47:40>(v6528)
  t397 = extract<39:32>(v6528)
  t398 = extract<31:24>(v6528)
  t399 = extract<23:16>(v6528)
  t400 = extract<15:8>(v6528)
  t401 = extract<63:56>(v6609)
  t402 = extract<55:48>(v6609)
  t403 = extract<47:40>(v6609)
  t404 = extract<39:32>(v6609)
  t405 = extract<31:24>(v6609)
  t406 = extract<23:16>(v6609)
  t407 = extract<15:8>(v6609)
  t408 = extract<7:0>(v7100)
  t409 = (0x2 * extract<7:0>(v7100))
  t410 = (0x3 * extract<7:0>(v7100))
  t411 = (0x4 * extract<7:0>(v7100))
  t412 = (0x5 * extract<7:0>(v7100))
  t413 = (0x6 * extract<7:0>(v7100))
  t414 = (0x7 * extract<7:0>(v7100))
  t415 = (0x8 * extract<7:0>(v7100))
  t416 = (0x9 * extract<7:0>(v7100))
  t417 = (0xa * extract<7:0>(v7100))
  t418 = (0xb * extract<7:0>(v7100))
  t419 = (0xc * extract<7:0>(v7100))
  t420 = (0xd * extract<7:0>(v7100))
  t421 = (0xe * extract<7:0>(v7100))
  t422 = (0xf * extract<7:0>(v7100))
  t423 = (0x10 * extract<7:0>(v7100))
  t424 = (0x11 * extract<7:0>(v7100))
  t425 = (0x12 * extract<7:0>(v7100))
  t426 = (0x13 * extract<7:0>(v7100))
  t427 = (0x14 * extract<7:0>(v7100))
  t428 = (0x15 * extract<7:0>(v7100))
  t429 = (0x16 * extract<7:0>(v7100))
  t430 = (0x17 * extract<7:0>(v7100))
  t431 = (0x18 * extract<7:0>(v7100))
  t432 = (0x19 * extract<7:0>(v7100))
  t433 = (0x1a * extract<7:0>(v7100))
  t434 = (0x1b * extract<7:0>(v7100))
  t435 = (0x1c * extract<7:0>(v7100))
  t436 = (0x1d * extract<7:0>(v7100))
  t437 = (0x1e * extract<7:0>(v7100))
  t438 = (0x1f * extract<7:0>(v7100))
  t439 = (0x20 * extract<7:0>(v7100))
  t440 = (0x21 * extract<7:0>(v7100))
  t441 = (0x22 * extract<7:0>(v7100))
  t442 = (0x23 * extract<7:0>(v7100))
  t443 = (0x24 * extract<7:0>(v7100))
  t444 = (0x25 * extract<7:0>(v7100))
  t445 = (0x26 * extract<7:0>(v7100))
  t446 = (0x27 * extract<7:0>(v7100))
  t447 = (0x28 * extract<7:0>(v7100))
  t448 = (0x29 * extract<7:0>(v7100))
  t449 = (0x2a * extract<7:0>(v7100))
  t450 = (0x2b * extract<7:0>(v7100))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140227f80: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b174f3: mov rbp, rsp
    rbp = v2809;

    // 0x141b174fd: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x141b17548: mov r8, rdi
    r8 = v2898;

    // 0x141b17565: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141b17590: add rcx, rax
    rcx = v2853;

    // 0x141b1759f: mov r14, rdi
    r14 = v2939;

    // 0x141b175a5: mov r13, rdi
    r13 = v2939;

    // 0x141b175a8: mov rdx, rdi
    rdx = v2939;

    // 0x141b175bd: mov rax, r11
    rax = v3038;

    // 0x141b175cb: mov rsi, r10
    rsi = v3051;

    // 0x141b175d9: add rsi, r8
    rsi = v3064;

    // 0x141b175dc: mov r15, rsi
    r15 = v3068;

    // 0x141b175df: add rsi, rax
    rsi = v3044;

    // 0x141b17630: mov r9, rcx
    r9 = v3095;

    // 0x141b1763b: mov rbx, rdx
    rbx = v3011;

    // 0x141b17729: mov r8, rax
    r8 = v3619;

    // 0x141b17736: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2939;

    // 0x141b1773a: mov rsi, rdi
    rsi = v3630;

    // 0x141b1773d: xor rsi, rax
    rsi = v3628;

    // 0x141b17744: mov rcx, rsi
    rcx = v3641;

    // 0x141b1774b: mov r9, rsi
    r9 = v3641;

    // 0x141b1776d: mov rdx, rdi
    rdx = v3630;

    // 0x141b17770: xor rdx, rax
    rdx = v3699;

    // 0x141b17777: mov rcx, rdx
    rcx = v3710;

    // 0x141b1777e: mov rsi, rdx
    rsi = v3710;

    // 0x141b177a9: mov rsi, rdi
    rsi = v3630;

    // 0x141b177ac: mov r8, rdi
    r8 = v3630;

    // 0x141b177af: xor rsi, rax
    rsi = v3766;

    // 0x141b177b6: mov rcx, rsi
    rcx = v3779;

    // 0x141b177bd: mov rdi, rsi
    rdi = v3779;

    // 0x141b177f0: mov rsi, r8
    rsi = v3770;

    // 0x141b177f3: xor rsi, rdx
    rsi = v3851;

    // 0x141b177fa: mov rcx, rsi
    rcx = v3862;

    // 0x141b17801: mov rdi, rsi
    rdi = v3862;

    // 0x141b17822: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x141b17826: mov r8, qword ptr [r14 + 0x198]
    r8 = v2729;

    // 0x141b17847: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2831;

    // 0x141b1785c: mov rsi, r8
    rsi = v3921;

    // 0x141b1785f: mov r10, r8
    r10 = v3921;

    // 0x141b17869: mov rcx, rsi
    rcx = v3979;

    // 0x141b17870: mov rax, rsi
    rax = v3979;

    // 0x141b17877: shr rax, cl
    rax = v3994;

    // 0x141b17892: mov rcx, r8
    rcx = v4028;

    // 0x141b17899: mov rdx, r8
    rdx = v4028;

    // 0x141b178b7: mov r8, r10
    r8 = v3970;

    // 0x141b178ba: mov r11, r10
    r11 = v3970;

    // 0x141b178c8: mov rcx, r8
    rcx = v4099;

    // 0x141b178cf: mov r10, r8
    r10 = v4099;

    // 0x141b1790a: mov r8, r11
    r8 = v4079;

    // 0x141b17914: mov rcx, r8
    rcx = v4182;

    // 0x141b1791b: mov r10, r8
    r10 = v4182;

    // 0x141b17944: mov r15, rcx
    r15 = v4252;

    // 0x141b17947: mov rcx, qword ptr [r14 + 0x1a8]
    rcx = v2755;

    // 0x141b17958: mov r8, rcx
    r8 = v4256;

    // 0x141b1795b: mov rsi, rcx
    rsi = v4256;

    // 0x141b17965: mov rcx, r8
    rcx = v4271;

    // 0x141b1796c: mov rdx, r8
    rdx = v4271;

    // 0x141b17973: shr rdx, cl
    rdx = v4286;

    // 0x141b17987: mov r10, rsi
    r10 = v4262;

    // 0x141b1798a: mov rax, rsi
    rax = v4262;

    // 0x141b17994: mov rcx, r10
    rcx = v4324;

    // 0x141b1799b: mov rsi, r10
    rsi = v4324;

    // 0x141b179c6: mov r10, rax
    r10 = v4315;

    // 0x141b179d7: mov rcx, r10
    rcx = v4402;

    // 0x141b179de: mov r11, r10
    r11 = v4402;

    // 0x141b17a16: mov r10, rax
    r10 = v4315;

    // 0x141b17a20: mov rcx, r10
    rcx = v4496;

    // 0x141b17a27: mov r11, r10
    r11 = v4496;

    // 0x141b17a50: mov rax, rdx
    rax = v4567;

    // 0x141b17a57: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x141b17a68: mov r8, rcx
    r8 = v4573;

    // 0x141b17a6b: mov r14, rcx
    r14 = v4573;

    // 0x141b17a6e: xor r8, rdi
    r8 = t1;

    // 0x141b17a71: imul r8, rdi
    r8 = t2;

    // 0x141b17a75: mov rcx, r8
    rcx = v4588;

    // 0x141b17a78: shr rcx, 0x3c
    rcx = t3;

    // 0x141b17a7c: mov r10, r8
    r10 = v4588;

    // 0x141b17a7f: shr r10, 0x20
    r10 = t4;

    // 0x141b17a83: shr r10, cl
    r10 = t5;

    // 0x141b17a8c: xor r10, r8
    r10 = t6;

    // 0x141b17a8f: imul r10, rdi
    r10 = t7;

    // 0x141b17a9d: mov r8, r14
    r8 = v4579;

    // 0x141b17aa0: mov rax, r14
    rax = v4579;

    // 0x141b17aa3: xor r8, rdx
    r8 = t8;

    // 0x141b17aa6: imul r8, rdx
    r8 = t9;

    // 0x141b17aaa: mov rcx, r8
    rcx = v4659;

    // 0x141b17aad: shr rcx, 0x3c
    rcx = t10;

    // 0x141b17ab1: mov rdi, r8
    rdi = v4659;

    // 0x141b17ab4: shr rdi, 0x20
    rdi = t11;

    // 0x141b17ab8: shr rdi, cl
    rdi = t12;

    // 0x141b17abb: xor rdi, r8
    rdi = t13;

    // 0x141b17abe: imul rdi, rdx
    rdi = t14;

    // 0x141b17acc: xor r10, rdi
    r10 = t15;

    // 0x141b17adc: xor rdx, r10
    rdx = t16;

    // 0x141b17adf: setne r11b
    r11 = t17;

    // 0x141b17aed: mov rbx, r14
    rbx = v4579;

    // 0x141b17af0: xor rbx, r10
    rbx = t18;

    // 0x141b17af3: imul rbx, r10
    rbx = t19;

    // 0x141b17af7: mov rcx, rbx
    rcx = v4746;

    // 0x141b17afa: shr rcx, 0x3c
    rcx = t20;

    // 0x141b17afe: mov r15, rbx
    r15 = v4746;

    // 0x141b17b01: shr r15, 0x20
    r15 = t21;

    // 0x141b17b05: shr r15, cl
    r15 = t22;

    // 0x141b17b08: xor r15, rbx
    r15 = t23;

    // 0x141b17b0b: imul r15, r10
    r15 = t24;

    // 0x141b17b0f: xor r15, rdi
    r15 = t25;

    // 0x141b17b1f: xor r10, r15
    r10 = t26;

    // 0x141b17b22: setne r14b
    r14 = t27;

    // 0x141b17b30: mov r15, rax
    r15 = v4650;

    // 0x141b17b33: xor r15, rbx
    r15 = t28;

    // 0x141b17b36: imul r15, rbx
    r15 = t29;

    // 0x141b17b3a: mov rcx, r15
    rcx = v4822;

    // 0x141b17b3d: shr rcx, 0x3c
    rcx = t30;

    // 0x141b17b41: mov r12, r15
    r12 = v4822;

    // 0x141b17b44: shr r12, 0x20
    r12 = t31;

    // 0x141b17b48: shr r12, cl
    r12 = t32;

    // 0x141b17b4b: xor r12, r15
    r12 = t33;

    // 0x141b17b4e: imul r12, rbx
    r12 = t34;

    // 0x141b17b52: xor r12, rdi
    r12 = t35;

    // 0x141b17b62: xor rcx, r12
    rcx = t36;

    // 0x141b17b65: setne r15b
    r15 = t37;

    // 0x141b17b69: or r10, rdx
    r10 = t38;

    // 0x141b17b6c: or r10, rcx
    r10 = t39;

    // 0x141b17b74: sete cl
    rcx = t40;

    // 0x141b17b77: and ecx, r13d
    rcx = t41;

    // 0x141b17b88: mov r10, rax
    r10 = v4650;

    // 0x141b17b8b: xor r10, rdx
    r10 = t42;

    // 0x141b17b8e: imul r10, rdx
    r10 = t43;

    // 0x141b17b92: mov rcx, r10
    rcx = v4935;

    // 0x141b17b95: shr rcx, 0x3c
    rcx = t44;

    // 0x141b17b99: mov rbx, r10
    rbx = v4935;

    // 0x141b17b9c: shr rbx, 0x20
    rbx = t45;

    // 0x141b17ba0: shr rbx, cl
    rbx = t46;

    // 0x141b17ba3: xor rbx, r10
    rbx = t47;

    // 0x141b17bb0: mov r13, rax
    r13 = v4650;

    // 0x141b17bb3: xor r13, r12
    r13 = t48;

    // 0x141b17bb6: imul r13, r12
    r13 = t49;

    // 0x141b17bba: mov rcx, r13
    rcx = v4982;

    // 0x141b17bbd: shr rcx, 0x3c
    rcx = t50;

    // 0x141b17bc1: mov r10, r13
    r10 = v4982;

    // 0x141b17bc4: shr r10, 0x20
    r10 = t51;

    // 0x141b17bc8: shr r10, cl
    r10 = t52;

    // 0x141b17bcb: imul rbx, rdx
    rbx = t53;

    // 0x141b17bcf: xor r10, r13
    r10 = t54;

    // 0x141b17bd2: imul r10, r12
    r10 = t55;

    // 0x141b17bd6: xor r10, rbx
    r10 = t56;

    // 0x141b17be3: mov r12, rax
    r12 = v4650;

    // 0x141b17bed: xor r12, rdx
    r12 = t57;

    // 0x141b17bf0: imul r12, rdx
    r12 = t58;

    // 0x141b17bf4: mov rcx, r12
    rcx = v5055;

    // 0x141b17bf7: shr rcx, 0x3c
    rcx = t59;

    // 0x141b17bfb: mov r13, r12
    r13 = v5055;

    // 0x141b17bfe: shr r13, 0x20
    r13 = t60;

    // 0x141b17c02: shr r13, cl
    r13 = t61;

    // 0x141b17c0f: xor rcx, r10
    rcx = t62;

    // 0x141b17c12: xor r13, r12
    r13 = t63;

    // 0x141b17c15: imul r13, rdx
    r13 = t64;

    // 0x141b17c19: xor r13, rbx
    r13 = t65;

    // 0x141b17c26: xor rdx, r13
    rdx = t66;

    // 0x141b17c29: or rdx, rcx
    rdx = t67;

    // 0x141b17c36: xor rax, r10
    rax = t68;

    // 0x141b17c39: imul rax, r10
    rax = t69;

    // 0x141b17c3d: mov rcx, rax
    rcx = v5136;

    // 0x141b17c40: shr rcx, 0x3c
    rcx = t70;

    // 0x141b17c44: mov r13, rax
    r13 = v5136;

    // 0x141b17c47: shr r13, 0x20
    r13 = t71;

    // 0x141b17c4b: shr r13, cl
    r13 = t72;

    // 0x141b17c4e: xor r13, rax
    r13 = t73;

    // 0x141b17c51: imul r13, r10
    r13 = t74;

    // 0x141b17c55: xor r13, rbx
    r13 = t75;

    // 0x141b17c62: xor rcx, r13
    rcx = t76;

    // 0x141b17c65: mov r13, qword ptr [rbp - 0x18]
    r13 = v2898;

    // 0x141b17c73: or rcx, rdx
    rcx = t77;

    // 0x141b17c76: sete r12b
    r12 = t78;

    // 0x141b17c81: or r15, r14
    r15 = t79;

    // 0x141b17c84: or r11, r15
    r11 = t80;

    // 0x141b17c8f: mov rax, r13
    rax = v5219;

    // 0x141b17c92: or rax, rcx
    rax = v5251;

    // 0x141b17c95: or r11, qword ptr [rbp - 0x80]
    r11 = v5244;

    // 0x141b17c99: or r11, rax
    r11 = v5273;

    // 0x141b17c9c: mov rdx, rax
    rdx = v5266;

    // 0x141b17cb0: imul rcx, r11
    rcx = t81;

    // 0x141b17cbe: add rax, rcx
    rax = t82;

    // 0x141b17cc9: mov r15, qword ptr [rbp - 0x68]
    r15 = v3927;

    // 0x141b17ccd: or rcx, r15
    rcx = v5316;

    // 0x141b17cd0: or rcx, qword ptr [rbp - 0x50]
    rcx = t83;

    // 0x141b17cd4: or rcx, rdx
    rcx = v5338;

    // 0x141b17cd7: mov r13, qword ptr [rbp - 0x40]
    r13 = v4458;

    // 0x141b17cdb: mov rdx, r13
    rdx = v5352;

    // 0x141b17cde: mov r11, qword ptr [rbp - 0x28]
    r11 = v4617;

    // 0x141b17ce2: or rdx, r11
    rdx = v5354;

    // 0x141b17ce5: or rdx, rcx
    rdx = t84;

    // 0x141b17cf2: imul rcx, rdx
    rcx = t85;

    // 0x141b17d04: add r8, rcx
    r8 = t86;

    // 0x141b17d07: mov r10, r8
    r10 = v5391;

    // 0x141b17d14: imul rcx, rdx
    rcx = t87;

    // 0x141b17d22: add r8, rcx
    r8 = t88;

    // 0x141b17d25: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x141b17d29: imul rax, qword ptr [r14 + 0x48]
    rax = t89;

    // 0x141b17d35: imul r10, qword ptr [r14 + 0x50]
    r10 = t90;

    // 0x141b17d41: imul r8, qword ptr [r14 + 0x100]
    r8 = t91;

    // 0x141b17d5a: imul rcx, rdx
    rcx = t92;

    // 0x141b17d68: add rax, rcx
    rax = t93;

    // 0x141b17d6b: imul rax, qword ptr [r14 + 0x158]
    rax = t94;

    // 0x141b17d7a: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x141b17d81: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x141b17d8c: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x141b17d9a: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x141b17da5: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x141b17db3: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x141b17dcb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3670;

    // 0x141b17dcf: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2979;

    // 0x141b17de4: mov r8, qword ptr [rbp - 0x20]
    r8 = v2939;

    // 0x141b17de8: xor r8, rdx
    r8 = v5590;

    // 0x141b17def: mov rcx, r8
    rcx = v5601;

    // 0x141b17df6: mov r10, r8
    r10 = v5601;

    // 0x141b17e21: mov rax, qword ptr [rbp - 0x98]
    rax = v4315;

    // 0x141b17e2f: mov rcx, rax
    rcx = v5669;

    // 0x141b17e36: mov r9, rax
    r9 = v5669;

    // 0x141b17e3d: shr r9, cl
    r9 = v5684;

    // 0x141b17e58: sub rcx, rdx
    rcx = v5720;

    // 0x141b17e5b: imul rcx, r13
    rcx = v5722;

    // 0x141b17e5f: add rcx, rdx
    rcx = v5730;

    // 0x141b17e83: add rdx, rcx
    rdx = v5734;

    // 0x141b17e90: mov r15, qword ptr [rbp - 0x90]
    r15 = v4650;

    // 0x141b17e97: mov rsi, r15
    rsi = v5784;

    // 0x141b17e9a: xor rsi, rax
    rsi = t95;

    // 0x141b17e9d: imul rsi, rax
    rsi = t96;

    // 0x141b17ea1: mov rcx, rsi
    rcx = v5795;

    // 0x141b17ea4: shr rcx, 0x3c
    rcx = t97;

    // 0x141b17ea8: mov r9, rsi
    r9 = v5795;

    // 0x141b17eab: shr r9, 0x20
    r9 = t98;

    // 0x141b17eaf: shr r9, cl
    r9 = t99;

    // 0x141b17eb2: xor r9, rsi
    r9 = t100;

    // 0x141b17eb5: imul r9, rax
    r9 = t101;

    // 0x141b17eb9: xor r9, rdi
    r9 = t102;

    // 0x141b17ec9: imul rsi, qword ptr [rbp - 8]
    rsi = v5844;

    // 0x141b17ece: mov rax, r9
    rax = v5835;

    // 0x141b17ed1: sub rax, rdx
    rax = t103;

    // 0x141b17ed4: sub rax, rsi
    rax = t104;

    // 0x141b17ee1: add rdi, rax
    rdi = t105;

    // 0x141b17eee: imul rax, qword ptr [rbp - 0x48]
    rax = t106;

    // 0x141b17efd: add r10, rax
    r10 = t107;

    // 0x141b17f00: imul r10, r15
    r10 = t108;

    // 0x141b17f0e: xor r15, r12
    r15 = t109;

    // 0x141b17f11: imul r15, r12
    r15 = t110;

    // 0x141b17f15: mov rcx, r15
    rcx = v5913;

    // 0x141b17f18: shr rcx, 0x3c
    rcx = t111;

    // 0x141b17f1c: mov rax, r15
    rax = v5913;

    // 0x141b17f1f: shr rax, 0x20
    rax = t112;

    // 0x141b17f23: shr rax, cl
    rax = t113;

    // 0x141b17f26: xor rax, r15
    rax = t114;

    // 0x141b17f29: imul rax, r12
    rax = t115;

    // 0x141b17f2d: xor rax, rbx
    rax = t116;

    // 0x141b17f30: mov r11, qword ptr [rbp - 0x50]
    r11 = v4906;

    // 0x141b17f34: imul rdi, r11
    rdi = t117;

    // 0x141b17f38: lea rbx, [rsi + rdi]
    rbx = t118;

    // 0x141b17f3c: add rbx, rdx
    rbx = t119;

    // 0x141b17f4d: imul rcx, r13
    rcx = v5978;

    // 0x141b17f51: mov r12, qword ptr [rbp - 0x38]
    r12 = v5495;

    // 0x141b17f55: mov r15, r12
    r15 = v5990;

    // 0x141b17f5e: add r9, r15
    r9 = t120;

    // 0x141b17f61: add r15, rax
    r15 = t121;

    // 0x141b17f64: sub rax, rdx
    rax = t122;

    // 0x141b17f67: sub rax, rsi
    rax = t123;

    // 0x141b17f6a: sub rax, rdi
    rax = t124;

    // 0x141b17f77: sub rdx, rbx
    rdx = t125;

    // 0x141b17f7f: sub rax, rdx
    rax = v6042;

    // 0x141b17f8c: add rsi, rax
    rsi = t126;

    // 0x141b17f8f: add rbx, r12
    rbx = t127;

    // 0x141b17f92: add rbx, rdx
    rbx = v6082;

    // 0x141b17f9f: add r13, rbx
    r13 = t128;

    // 0x141b17fa2: mov rax, qword ptr [rbp - 0x18]
    rax = v5219;

    // 0x141b17faa: add r13, rsi
    r13 = v6100;

    // 0x141b17fb7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2831;

    // 0x141b17fbe: add rdx, qword ptr [rbp - 0x58]
    rdx = t129;

    // 0x141b17fc2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5508;

    // 0x141b17fc9: sub rsi, rdx
    rsi = t130;

    // 0x141b17fd6: add rdi, rsi
    rdi = t131;

    // 0x141b17fee: or rbx, qword ptr [rbp - 0x80]
    rbx = v2953;

    // 0x141b17ff2: or rbx, r11
    rbx = v5960;

    // 0x141b17ff5: or rbx, qword ptr [rbp - 0xd0]
    rbx = v6188;

    // 0x141b18006: add r12, rdx
    r12 = t132;

    // 0x141b18009: imul rdi, rbx
    rdi = t133;

    // 0x141b1800d: add r12, rdi
    r12 = t134;

    // 0x141b18017: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5419;

    // 0x141b18022: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5434;

    // 0x141b18034: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2939;

    // 0x141b18038: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3670;

    // 0x141b1803f: imul rdx, rbx
    rdx = t135;

    // 0x141b18043: add rdx, rdi
    rdx = t136;

    // 0x141b1804d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5449;

    // 0x141b18065: imul rdx, qword ptr [rbp - 0x48]
    rdx = t137;

    // 0x141b18074: add rdi, rdx
    rdi = t138;

    // 0x141b18077: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5547;

    // 0x141b1807e: imul rdi, r10
    rdi = t139;

    // 0x141b18089: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5480;

    // 0x141b18097: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5560;

    // 0x141b1809e: sub rdx, r10
    rdx = t140;

    // 0x141b180a1: imul rdx, rbx
    rdx = t141;

    // 0x141b180a5: add rdx, r10
    rdx = t142;

    // 0x141b180af: mov r10, qword ptr [rbp - 0x28]
    r10 = v4617;

    // 0x141b180b7: sub r9, r8
    r9 = v6010;

    // 0x141b180c4: add rdx, r9
    rdx = t143;

    // 0x141b180c7: add rcx, r8
    rcx = v5986;

    // 0x141b180ca: sub r15, r8
    r15 = v6018;

    // 0x141b180cd: imul rdx, r11
    rdx = t144;

    // 0x141b180d1: add rcx, rdx
    rcx = t145;

    // 0x141b180d4: sub r15, rdx
    r15 = t146;

    // 0x141b180e1: sub rdx, rcx
    rdx = t147;

    // 0x141b180e4: mov r8, qword ptr [rbp - 0x60]
    r8 = v5251;

    // 0x141b180ec: sub r15, rdx
    r15 = v6462;

    // 0x141b180f9: add rdi, r15
    rdi = t148;

    // 0x141b180fc: add rdx, rcx
    rdx = v6454;

    // 0x141b18109: add rcx, rdx
    rcx = t149;

    // 0x141b1810c: mov rbx, rax
    rbx = v6108;

    // 0x141b18113: add rcx, rdi
    rcx = v6514;

    // 0x141b18127: add rcx, qword ptr [rbp - 0x58]
    rcx = t150;

    // 0x141b1812b: add rcx, rsi
    rcx = t151;

    // 0x141b1812e: mov r9, qword ptr [rbp - 0x40]
    r9 = v4458;

    // 0x141b18132: imul rcx, r9
    rcx = v6557;

    // 0x141b18136: mov rax, qword ptr [rbp - 0x38]
    rax = v5495;

    // 0x141b1813a: mov rdx, rax
    rdx = v6571;

    // 0x141b1813d: sub rdx, rcx
    rdx = t152;

    // 0x141b1814a: add rsi, rdx
    rsi = t153;

    // 0x141b18157: add rdx, rcx
    rdx = t154;

    // 0x141b1815e: mov r15, r8
    r15 = v6480;

    // 0x141b18161: add rdx, rsi
    rdx = v6595;

    // 0x141b18175: mov r8, qword ptr [rbp - 0x70]
    r8 = v3970;

    // 0x141b18179: mov rdx, r8
    rdx = v6630;

    // 0x141b1818f: add rsi, r8
    rsi = v6630;

    // 0x141b181c2: imul rcx, r9
    rcx = v6754;

    // 0x141b181d0: mov rsi, rax
    rsi = v6571;

    // 0x141b181e0: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5521;

    // 0x141b18208: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3927;

    // 0x141b18228: add rdx, rsi
    rdx = v6842;

    // 0x141b1822b: imul rdx, r9
    rdx = v6844;

    // 0x141b18243: sub rsi, rdi
    rsi = v6856;

    // 0x141b18253: imul r8, qword ptr [rbp - 8]
    r8 = v6888;

    // 0x141b18268: imul r9, r11
    r9 = t155;

    // 0x141b1826c: sub rsi, r9
    rsi = t156;

    // 0x141b18279: add r10, rsi
    r10 = t157;

    // 0x141b18280: sub rsi, r10
    rsi = v6922;

    // 0x141b1828d: add r11, rsi
    r11 = t158;

    // 0x141b18294: add rcx, r12
    rcx = v6797;

    // 0x141b1829a: add rcx, rdi
    rcx = v6974;

    // 0x141b182a0: add rcx, r9
    rcx = t159;

    // 0x141b182a3: add rcx, r10
    rcx = v6998;

    // 0x141b182a6: add rcx, r11
    rcx = v7006;

    // 0x141b182b3: add rdx, rcx
    rdx = t160;

    // 0x141b182b6: add rdx, r13
    rdx = t161;

    // 0x141b182b9: mov r12, r14
    r12 = v5417;

    // 0x141b182c3: pop rbp
    rbp = v2057;

    // 0x1403ad488: mov rsp, r12
    rsp = v7040;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6216;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6246;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6259;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5900;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6299;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6318;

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
    rbx = v6349;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6364;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6391;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ad498: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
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

    // 0x1403bccee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140227f91: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140227f9f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140227fb1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140227fc3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140227fd8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141b174f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b17505: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x71;
    *(uint8_t*)0x7fff001fee26 = 0x60;
    *(uint8_t*)0x7fff001fee25 = 0x3b;
    *(uint8_t*)0x7fff001fee24 = 0x6c;
    *(uint8_t*)0x7fff001fee23 = 0x68;
    *(uint8_t*)0x7fff001fee22 = 0x6f;
    *(uint8_t*)0x7fff001fee21 = 0x88;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141b17541: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc4e5d6b02b8f97f6;

    // 0x141b1754b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x141b1755b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x348329a5ff71fd7e;

    // 0x141b17562: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x141b17577: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x348329a5ff71fd7d;

    // 0x141b17582: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x141b17593: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x75;
    *(uint8_t*)0x7fff001fed56 = 0xce;
    *(uint8_t*)0x7fff001fed55 = 0xb2;
    *(uint8_t*)0x7fff001fed54 = 0x54;
    *(uint8_t*)0x7fff001fed53 = 0x8;
    *(uint8_t*)0x7fff001fed52 = 0xea;
    *(uint8_t*)0x7fff001fed51 = 0x7;
    *(uint64_t*)0x7fff001fed50 = v2979;

    // 0x141b175ab: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2939;

    // 0x141b17601: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x141b17620: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b17629: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b17658: cmp r8, r15
    *(bytes<0>*)<sym> = v3064;

    // 0x141b17681: cmp rcx, r15
    *(bytes<0>*)<sym> = v3095;

    // 0x141b176e0: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b176e8: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b176f9: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b17702: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b17758: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x95;
    *(uint8_t*)0x7fff001fedbe = 0x90;
    *(uint8_t*)0x7fff001fedbd = 0xd9;
    *(uint8_t*)0x7fff001fedbc = 0xcc;
    *(uint8_t*)0x7fff001fedbb = 0x78;
    *(uint8_t*)0x7fff001fedba = 0xbe;
    *(uint8_t*)0x7fff001fedb9 = 0x1;
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x141b1781f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7e0c28116713bad9;

    // 0x141b17837: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3927;

    // 0x141b1784b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x563dc73bf623bc8e;

    // 0x141b178bd: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x7;
    *(uint8_t*)0x7fff001fedc6 = 0xe6;
    *(uint8_t*)0x7fff001fedc5 = 0xc9;
    *(uint8_t*)0x7fff001fedc4 = 0x31;
    *(uint8_t*)0x7fff001fedc3 = 0x18;
    *(uint8_t*)0x7fff001fedc2 = 0x76;
    *(uint8_t*)0x7fff001fedc1 = 0xa1;
    *(uint64_t*)0x7fff001fedc0 = v3970;

    // 0x141b179c9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x1c;
    *(uint8_t*)0x7fff001fed9c = 0x9;
    *(uint8_t*)0x7fff001fed9b = 0xc1;
    *(uint8_t*)0x7fff001fed9a = 0x78;
    *(uint8_t*)0x7fff001fed99 = 0xa1;
    *(uint64_t*)0x7fff001fed98 = v4315;

    // 0x141b17a02: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4458;

    // 0x141b17a4a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3e2dff5dc2a1dd5f;

    // 0x141b17a88: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4617;

    // 0x141b17b77: and ecx, r13d
    *(bytes<0>*)<sym> = t246;

    // 0x141b17b7a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t247;
    *(uint8_t*)0x7fff001fede6 = t248;
    *(uint8_t*)0x7fff001fede5 = t249;
    *(uint8_t*)0x7fff001fede4 = t250;
    *(uint8_t*)0x7fff001fede3 = t251;
    *(uint8_t*)0x7fff001fede2 = t252;
    *(uint8_t*)0x7fff001fede1 = t253;
    *(uint64_t*)0x7fff001fede0 = v4906;

    // 0x141b17be6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t254;
    *(uint8_t*)0x7fff001feda6 = t255;
    *(uint8_t*)0x7fff001feda5 = t256;
    *(uint8_t*)0x7fff001feda4 = t257;
    *(uint8_t*)0x7fff001feda3 = t258;
    *(uint8_t*)0x7fff001feda2 = t259;
    *(uint8_t*)0x7fff001feda1 = t260;
    *(uint64_t*)0x7fff001feda0 = v4650;

    // 0x141b17c7d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5219;

    // 0x141b17c8b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5251;

    // 0x141b17c9f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5266;

    // 0x141b17cc5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5316;

    // 0x141b17cf6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t261;
    *(uint8_t*)0x7fff001fedee = t262;
    *(uint8_t*)0x7fff001feded = t263;
    *(uint8_t*)0x7fff001fedec = t264;
    *(uint8_t*)0x7fff001fedeb = t265;
    *(uint8_t*)0x7fff001fedea = t266;
    *(uint8_t*)0x7fff001fede9 = t267;
    *(uint64_t*)0x7fff001fede8 = v5365;

    // 0x141b17d2e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t268;
    *(uint8_t*)0x7fff001fed7e = t269;
    *(uint8_t*)0x7fff001fed7d = t270;
    *(uint8_t*)0x7fff001fed7c = t271;
    *(uint8_t*)0x7fff001fed7b = t272;
    *(uint8_t*)0x7fff001fed7a = t273;
    *(uint8_t*)0x7fff001fed79 = t274;
    *(uint64_t*)0x7fff001fed78 = v5419;

    // 0x141b17d3a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t275;
    *(uint8_t*)0x7fff001fed86 = t276;
    *(uint8_t*)0x7fff001fed85 = t277;
    *(uint8_t*)0x7fff001fed84 = t278;
    *(uint8_t*)0x7fff001fed83 = t279;
    *(uint8_t*)0x7fff001fed82 = t280;
    *(uint8_t*)0x7fff001fed81 = t281;
    *(uint64_t*)0x7fff001fed80 = v5434;

    // 0x141b17d49: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v5449;

    // 0x141b17d73: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t289;
    *(uint8_t*)0x7fff001fed76 = t290;
    *(uint8_t*)0x7fff001fed75 = t291;
    *(uint8_t*)0x7fff001fed74 = t292;
    *(uint8_t*)0x7fff001fed73 = t293;
    *(uint8_t*)0x7fff001fed72 = t294;
    *(uint8_t*)0x7fff001fed71 = t295;
    *(uint64_t*)0x7fff001fed70 = v5480;

    // 0x141b17d7d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x49;
    *(uint8_t*)0x7fff001fedfe = 0xb6;
    *(uint8_t*)0x7fff001fedfd = 0x87;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0x7a;
    *(uint8_t*)0x7fff001fedf9 = 0xd3;
    *(uint64_t*)0x7fff001fedf8 = v5495;

    // 0x141b17d85: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t296;
    *(uint8_t*)0x7fff001fedae = t297;
    *(uint8_t*)0x7fff001fedad = t298;
    *(uint8_t*)0x7fff001fedac = t299;
    *(uint8_t*)0x7fff001fedab = t300;
    *(uint8_t*)0x7fff001fedaa = t301;
    *(uint8_t*)0x7fff001feda9 = t302;
    *(uint64_t*)0x7fff001feda8 = v5508;

    // 0x141b17d93: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v5521;

    // 0x141b17da1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t303;
    *(uint8_t*)0x7fff001fedde = t304;
    *(uint8_t*)0x7fff001feddd = t305;
    *(uint8_t*)0x7fff001feddc = t306;
    *(uint8_t*)0x7fff001feddb = t307;
    *(uint8_t*)0x7fff001fedda = t308;
    *(uint8_t*)0x7fff001fedd9 = t309;
    *(uint64_t*)0x7fff001fedd8 = v5534;

    // 0x141b17dac: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v5547;

    // 0x141b17dba: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v5560;

    // 0x141b17dd6: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x90;
    *(uint8_t*)0x7fff001ff00d = 0xd9;
    *(uint8_t*)0x7fff001ff00c = 0xcc;
    *(uint8_t*)0x7fff001ff00b = 0x78;
    *(uint8_t*)0x7fff001ff00a = 0xbe;
    *(uint8_t*)0x7fff001ff009 = 0x1;
    *(uint64_t*)0x7fff001ff008 = v5575;

    // 0x141b18010: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t324;
    *(uint8_t*)0x7fff001fee46 = t325;
    *(uint8_t*)0x7fff001fee45 = t326;
    *(uint8_t*)0x7fff001fee44 = t327;
    *(uint8_t*)0x7fff001fee43 = t328;
    *(uint8_t*)0x7fff001fee42 = t329;
    *(uint8_t*)0x7fff001fee41 = t330;
    *(uint64_t*)0x7fff001fee40 = v6114;

    // 0x141b18013: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
    *(uint64_t*)0x7fff001fee48 = v6216;

    // 0x141b1801e: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t338;
    *(uint8_t*)0x7fff001fee8e = t339;
    *(uint8_t*)0x7fff001fee8d = t340;
    *(uint8_t*)0x7fff001fee8c = t341;
    *(uint8_t*)0x7fff001fee8b = t342;
    *(uint8_t*)0x7fff001fee8a = t343;
    *(uint8_t*)0x7fff001fee89 = t344;
    *(uint64_t*)0x7fff001fee88 = v6246;

    // 0x141b18029: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
    *(uint64_t*)0x7fff001fee90 = v6259;

    // 0x141b1802d: mov qword ptr [r14 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
    *(uint64_t*)0x7fff001feec8 = v5900;

    // 0x141b18046: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t359;
    *(uint8_t*)0x7fff001fef36 = t360;
    *(uint8_t*)0x7fff001fef35 = t361;
    *(uint8_t*)0x7fff001fef34 = t362;
    *(uint8_t*)0x7fff001fef33 = t363;
    *(uint8_t*)0x7fff001fef32 = t364;
    *(uint8_t*)0x7fff001fef31 = t365;
    *(uint64_t*)0x7fff001fef30 = v6299;

    // 0x141b18054: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t366;
    *(uint8_t*)0x7fff001fef46 = t367;
    *(uint8_t*)0x7fff001fef45 = t368;
    *(uint8_t*)0x7fff001fef44 = t369;
    *(uint8_t*)0x7fff001fef43 = t370;
    *(uint8_t*)0x7fff001fef42 = t371;
    *(uint8_t*)0x7fff001fef41 = t372;
    *(uint64_t*)0x7fff001fef40 = v6318;

    // 0x141b18082: mov qword ptr [r14 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v6349;

    // 0x141b18090: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
    *(uint64_t*)0x7fff001fef98 = v6364;

    // 0x141b180a8: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v6391;

    // 0x141b18116: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t394;
    *(uint8_t*)0x7fff001fefde = t395;
    *(uint8_t*)0x7fff001fefdd = t396;
    *(uint8_t*)0x7fff001fefdc = t397;
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint64_t*)0x7fff001fefd8 = v6528;

    // 0x141b18164: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t401;
    *(uint8_t*)0x7fff001fefe6 = t402;
    *(uint8_t*)0x7fff001fefe5 = t403;
    *(uint8_t*)0x7fff001fefe4 = t404;
    *(uint8_t*)0x7fff001fefe3 = t405;
    *(uint8_t*)0x7fff001fefe2 = t406;
    *(uint8_t*)0x7fff001fefe1 = t407;
    *(uint64_t*)0x7fff001fefe0 = v6609;

    // 0x141b1819a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x4;

    // 0x141b181a4: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b181d9: mov qword ptr [r14 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x7;
    *(uint8_t*)0x7fff001fefee = 0xe6;
    *(uint8_t*)0x7fff001fefed = 0xc9;
    *(uint8_t*)0x7fff001fefec = 0x31;
    *(uint8_t*)0x7fff001fefeb = 0x18;
    *(uint8_t*)0x7fff001fefea = 0x76;
    *(uint8_t*)0x7fff001fefe9 = 0xa1;
    *(uint64_t*)0x7fff001fefe8 = v6778;

    // 0x141b181f7: mov qword ptr [r14 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x3f;
    *(uint8_t*)0x7fff001feff1 = 0x57;
    *(uint64_t*)0x7fff001feff0 = v6809;

    // 0x1403ad48b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad490;

    // 0x1403ad498: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad49c;

    // 0x9590d9cc78be011b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t408;
    *(uint8_t*)0x9590d9cc78be011b = t408;

    // 0x9590d9cc78be011d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t409;
    *(uint8_t*)0x9590d9cc78be011b = t409;

    // 0x9590d9cc78be011f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t410;
    *(uint8_t*)0x9590d9cc78be011b = t410;

    // 0x9590d9cc78be0121: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t411;
    *(uint8_t*)0x9590d9cc78be011b = t411;

    // 0x9590d9cc78be0123: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t412;
    *(uint8_t*)0x9590d9cc78be011b = t412;

    // 0x9590d9cc78be0125: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t413;
    *(uint8_t*)0x9590d9cc78be011b = t413;

    // 0x9590d9cc78be0127: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t414;
    *(uint8_t*)0x9590d9cc78be011b = t414;

    // 0x9590d9cc78be0129: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t415;
    *(uint8_t*)0x9590d9cc78be011b = t415;

    // 0x9590d9cc78be012b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t416;
    *(uint8_t*)0x9590d9cc78be011b = t416;

    // 0x9590d9cc78be012d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t417;
    *(uint8_t*)0x9590d9cc78be011b = t417;

    // 0x9590d9cc78be012f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t418;
    *(uint8_t*)0x9590d9cc78be011b = t418;

    // 0x9590d9cc78be0131: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t419;
    *(uint8_t*)0x9590d9cc78be011b = t419;

    // 0x9590d9cc78be0133: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t420;
    *(uint8_t*)0x9590d9cc78be011b = t420;

    // 0x9590d9cc78be0135: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t421;
    *(uint8_t*)0x9590d9cc78be011b = t421;

    // 0x9590d9cc78be0137: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t422;
    *(uint8_t*)0x9590d9cc78be011b = t422;

    // 0x9590d9cc78be0139: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t423;
    *(uint8_t*)0x9590d9cc78be011b = t423;

    // 0x9590d9cc78be013b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t424;
    *(uint8_t*)0x9590d9cc78be011b = t424;

    // 0x9590d9cc78be013d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t425;
    *(uint8_t*)0x9590d9cc78be011b = t425;

    // 0x9590d9cc78be013f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t426;
    *(uint8_t*)0x9590d9cc78be011b = t426;

    // 0x9590d9cc78be0141: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t427;
    *(uint8_t*)0x9590d9cc78be011b = t427;

    // 0x9590d9cc78be0143: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t428;
    *(uint8_t*)0x9590d9cc78be011b = t428;

    // 0x9590d9cc78be0145: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t429;
    *(uint8_t*)0x9590d9cc78be011b = t429;

    // 0x9590d9cc78be0147: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t430;
    *(uint8_t*)0x9590d9cc78be011b = t430;

    // 0x9590d9cc78be0149: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t431;
    *(uint8_t*)0x9590d9cc78be011b = t431;

    // 0x9590d9cc78be014b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t432;
    *(uint8_t*)0x9590d9cc78be011b = t432;

    // 0x9590d9cc78be014d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t433;
    *(uint8_t*)0x9590d9cc78be011b = t433;

    // 0x9590d9cc78be014f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t434;
    *(uint8_t*)0x9590d9cc78be011b = t434;

    // 0x9590d9cc78be0151: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t435;
    *(uint8_t*)0x9590d9cc78be011b = t435;

    // 0x9590d9cc78be0153: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t436;
    *(uint8_t*)0x9590d9cc78be011b = t436;

    // 0x9590d9cc78be0155: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t437;
    *(uint8_t*)0x9590d9cc78be011b = t437;

    // 0x9590d9cc78be0157: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t438;
    *(uint8_t*)0x9590d9cc78be011b = t438;

    // 0x9590d9cc78be0159: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t439;
    *(uint8_t*)0x9590d9cc78be011b = t439;

    // 0x9590d9cc78be015b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t440;
    *(uint8_t*)0x9590d9cc78be011b = t440;

    // 0x9590d9cc78be015d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t441;
    *(uint8_t*)0x9590d9cc78be011b = t441;

    // 0x9590d9cc78be015f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t442;
    *(uint8_t*)0x9590d9cc78be011b = t442;

    // 0x9590d9cc78be0161: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t443;
    *(uint8_t*)0x9590d9cc78be011b = t443;

    // 0x9590d9cc78be0163: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t444;
    *(uint8_t*)0x9590d9cc78be011b = t444;

    // 0x9590d9cc78be0165: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t445;
    *(uint8_t*)0x9590d9cc78be011b = t445;

    // 0x9590d9cc78be0167: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t446;
    *(uint8_t*)0x9590d9cc78be011b = t446;

    // 0x9590d9cc78be0169: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t447;
    *(uint8_t*)0x9590d9cc78be011b = t447;

    // 0x9590d9cc78be016b: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t448;
    *(uint8_t*)0x9590d9cc78be011b = t448;

    // 0x9590d9cc78be016d: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t449;
    *(uint8_t*)0x9590d9cc78be011b = t449;

    // 0x9590d9cc78be016f: add byte ptr [rax], al
    *(uint8_t*)0x9590d9cc78be011b = t450;
    *(uint8_t*)0x9590d9cc78be011b = t450;
```
