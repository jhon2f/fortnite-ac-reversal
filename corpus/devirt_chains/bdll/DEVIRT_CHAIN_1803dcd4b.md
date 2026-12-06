# Devirtualized pseudocode — chain bdll_1803dcd4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dcd4b` |
| seed | `0x14dc493dbfbda73e` |
| insns_emulated | `3523` |
| expected_insns | `827` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1e766e413991e986` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 834 |
| raw mem_writes | 6222 |
| stmts after lifting | 1960 |
| constant-only writes before fold | 982 |
| constant-only writes after fold  | 982 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 453 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x6eb9c11800994f87
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1e766e413991e988
```

## CSE common sub-expressions

```
    t1 = (v3130 ^ v3128)
    t2 = (v3132 * v3128)
    t3 = (v3143 >> 0x3c)
    t4 = (v3152 >> 0x20)
    t5 = (v3154 >> (zext<64>(extract<7:0>(v3145)) & 0x3f))
    t6 = (v3161 ^ v3139)
    t7 = (v3189 * v3128)
    t8 = (v3202 ^ v3200)
    t9 = (v3204 * v3200)
   t10 = (v3215 >> 0x3c)
   t11 = (v3224 >> 0x20)
   t12 = (v3226 >> (zext<64>(extract<7:0>(v3217)) & 0x3f))
   t13 = (v3233 ^ v3211)
   t14 = (v3240 * v3200)
   t15 = (v3196 ^ v3247)
   t16 = (v3260 ^ v3258)
   t17 = (v3262 * v3258)
   t18 = (v3273 >> 0x3c)
   t19 = (v3282 >> 0x20)
   t20 = (v3284 >> (zext<64>(extract<7:0>(v3275)) & 0x3f))
   t21 = (v3298 + v3251)
   t22 = (v3291 ^ v3269)
   t23 = (v3308 * v3258)
   t24 = (v3315 ^ v3247)
   t25 = (v3328 ^ v3326)
   t26 = (v3330 * v3326)
   t27 = (v3341 >> 0x3c)
   t28 = (v3350 >> 0x20)
   t29 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
   t30 = (v3366 ^ v3319)
   t31 = (v3359 ^ v3337)
   t32 = (v3375 * v3326)
   t33 = (v3382 ^ v3247)
   t34 = (v3393 ^ v3386)
   t35 = (v3395 | v3368)
   t36 = concat(0x0, ((v3451 == 1) ? 0x1 : 0x0))
   t37 = (v2988 ^ v3455)
   t38 = (v3457 * v3455)
   t39 = (v3468 >> 0x3c)
   t40 = (v3477 >> 0x20)
   t41 = (v3479 >> (zext<64>(extract<7:0>(v3470)) & 0x3f))
   t42 = (v3486 ^ v3464)
   t43 = (v3493 * v3455)
   t44 = (v3500 ^ v3247)
   t45 = concat(0x0, ((v3519 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3637)
   t47 = (v3300 * v3645)
   t48 = (v4001 - v3973)
   t49 = (v4035 ^ v4033)
   t50 = (v4037 * v4033)
   t51 = (v4048 >> 0x3c)
   t52 = (v4057 >> 0x20)
   t53 = (v4059 >> (zext<64>(extract<7:0>(v4050)) & 0x3f))
   t54 = (v4075 ^ v4073)
   t55 = (v4077 * v4073)
   t56 = (v4088 >> 0x3c)
   t57 = (v4097 >> 0x20)
   t58 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
   t59 = (v4066 ^ v4044)
   t60 = (v4113 * v4033)
   t61 = (v4106 ^ v4084)
   t62 = (v4124 * v4073)
   t63 = (v4131 ^ v4120)
   t64 = (v4142 ^ v4135)
   t65 = (v4166 ^ v4164)
   t66 = (v4168 * v4164)
   t67 = (v4179 >> 0x3c)
   t68 = (v4188 >> 0x20)
   t69 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t70 = (v4197 ^ v4175)
   t71 = (v4204 * v4164)
   t72 = (v4211 ^ v4120)
   t73 = (v4222 ^ v4215)
   t74 = (v3575 ^ v4244)
   t75 = (v4246 * v4244)
   t76 = (v4257 >> 0x3c)
   t77 = (v4266 >> 0x20)
   t78 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t79 = (v4275 ^ v4253)
   t80 = (v4282 * v4244)
   t81 = (v4289 ^ v4120)
   t82 = (v4300 ^ v4293)
   t83 = (v4320 | v4151)
   t84 = (v4322 | v4302)
   t85 = concat(extract<63:8>(v4329), ((v4334 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4346)
   t87 = zext<?>(v4349)
   t88 = (v4011 + v3973)
   t89 = (v4423 - v4430)
   t90 = (v4446 + v4438)
   t91 = (v4448 * v4357)
   t92 = (v4456 + v4430)
   t93 = (v4470 ^ v4468)
   t94 = (v4472 * v4468)
   t95 = (v4483 >> 0x3c)
   t96 = (v4492 >> 0x20)
   t97 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t98 = (v4510 ^ v4508)
   t99 = (v4512 * v4508)
  t100 = (v4523 >> 0x3c)
  t101 = (v4532 >> 0x20)
  t102 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
  t103 = (v4501 ^ v4479)
  t104 = (v4548 * v4468)
  t105 = (v4541 ^ v4519)
  t106 = (v4559 * v4508)
  t107 = (v4566 ^ v4555)
  t108 = (v4577 ^ v4570)
  t109 = (v4588 ^ v4586)
  t110 = (v4590 * v4586)
  t111 = (v4601 >> 0x3c)
  t112 = (v4610 >> 0x20)
  t113 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
  t114 = (v4619 ^ v4597)
  t115 = (v4626 * v4586)
  t116 = (v4633 ^ v4555)
  t117 = (v4644 ^ v4637)
  t118 = concat(extract<63:8>(v4151), 0x1)
  t119 = (v4666 - v4460)
  t120 = (v4646 | v4579)
  t121 = concat(extract<63:8>(v4579), ((v4698 == 1) ? 0x1 : 0x0))
  t122 = (v4704 ^ v4702)
  t123 = (v4706 * v4702)
  t124 = (v4717 >> 0x3c)
  t125 = (v4726 >> 0x20)
  t126 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
  t127 = (v4735 ^ v4713)
  t128 = (v4753 * v4702)
  t129 = concat(extract<63:8>(v4579), (((v4698 == 1) ? 0x1 : 0x0) & 0x1))
  t130 = (v4760 ^ v4555)
  t131 = concat(0x0, ((v4786 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v4793)
  t133 = zext<?>(v4796)
  t134 = (v3573 ^ v4817)
  t135 = (v4819 * v4817)
  t136 = (v4830 >> 0x3c)
  t137 = (v4839 >> 0x20)
  t138 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
  t139 = (v4848 ^ v4826)
  t140 = (v4855 * v4817)
  t141 = (v4862 ^ v4555)
  t142 = (v4866 - v4460)
  t143 = (v4873 - v4689)
  t144 = (v4893 ^ v4889)
  t145 = (v4895 * v4889)
  t146 = (v4906 >> 0x3c)
  t147 = (v4915 >> 0x20)
  t148 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t149 = (v4931 + v4881)
  t150 = (v4924 ^ v4902)
  t151 = (v4941 * v4889)
  t152 = (v4954 ^ v4952)
  t153 = (v4956 * v4952)
  t154 = (v4967 >> 0x3c)
  t155 = (v4976 >> 0x20)
  t156 = (v4978 >> (zext<64>(extract<7:0>(v4969)) & 0x3f))
  t157 = (v4985 ^ v4963)
  t158 = (v4992 * v4952)
  t159 = (v4948 ^ v4999)
  t160 = (v5012 ^ v5010)
  t161 = (v5014 * v5010)
  t162 = (v5025 >> 0x3c)
  t163 = (v5034 >> 0x20)
  t164 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
  t165 = (v5050 ^ v5003)
  t166 = (v5043 ^ v5021)
  t167 = (v5059 * v5010)
  t168 = (v5066 ^ v4999)
  t169 = (v5077 ^ v5070)
  t170 = (v4933 * v4804)
  t171 = (v4689 + v5086)
  t172 = (v5090 + v4460)
  t173 = concat(extract<63:8>(v4804), 0x0)
  t174 = (v5111 - v5092)
  t175 = (v5092 + v3521)
  t176 = (v5079 | v5052)
  t177 = concat(extract<63:8>(v5154), ((v5159 == 1) ? 0x1 : 0x0))
  t178 = (v5165 ^ v5163)
  t179 = (v5167 * v5163)
  t180 = (v5178 >> 0x3c)
  t181 = (v5187 >> 0x20)
  t182 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
  t183 = (v5196 ^ v5174)
  t184 = (v5203 * v5163)
  t185 = concat(extract<63:8>(v5154), 0x0)
  t186 = (v5210 ^ v4999)
  t187 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
  t188 = (v5266 ^ v5264)
  t189 = (v5268 * v5264)
  t190 = (v5279 >> 0x3c)
  t191 = (v5288 >> 0x20)
  t192 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
  t193 = (v5297 ^ v5275)
  t194 = (v5304 * v5264)
  t195 = (v5311 ^ v4999)
  t196 = (v5315 - v4460)
  t197 = (v5322 - v4689)
  t198 = (v5330 - v5086)
  t199 = (v5354 + v5346)
  t200 = zext<?>(v5530)
  t201 = zext<?>(v5538)
  t202 = zext<?>(v5547)
  t203 = zext<?>(v5552)
  t204 = (v5561 >> 0x18)
  t205 = zext<?>(v5579)
  t206 = zext<?>(v5589)
  t207 = zext<?>(v5592)
  t208 = zext<?>(v5600)
  t209 = zext<?>(v5608)
  t210 = (v5616 >> 0x19)
  t211 = zext<?>(v5636)
  t212 = zext<?>(v5639)
  t213 = concat(0x0, (((~(v5656) & ~(v5660)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v5673) & ~(v5677)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v5681)
  t216 = zext<?>(v5692)
  t217 = zext<?>(v5701)
  t218 = (v5702 << 0x19)
  t219 = (v5609 | v5712)
  t220 = (v5726 >> 0x31)
  t221 = zext<?>(v5744)
  t222 = zext<?>(v5752)
  t223 = zext<?>(v5760)
  t224 = (v5775 >> 0x32)
  t225 = concat(0x0, (((~(v5800) & ~(v5804)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v5825)
  t227 = concat(0x0, ((v5846 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v5850)
  t229 = zext<?>(v5858)
  t230 = concat(0x0, (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v5883)
  t232 = zext<?>(v5892)
  t233 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v5917)
  t235 = zext<?>(v5925)
  t236 = zext<?>(v5933)
  t237 = zext<?>(v5942)
  t238 = zext<?>(v5951)
  t239 = zext<?>(v5960)
  t240 = (v5961 << 0x32)
  t241 = (v5719 & v5976)
  t242 = (v5978 - v5985)
  t243 = (v5987 + v5969)
  t244 = (v6014 ^ v3590)
  t245 = (v5995 * v6029)
  t246 = (v6035 | v4676)
  t247 = (v6022 - v5985)
  t248 = (v6046 - v6031)
  t249 = (v6054 * v6037)
  t250 = (v6062 + v6031)
  t251 = (v6044 + v6066)
  t252 = -(v6066)
  t253 = (v6314 - v6328)
  t254 = (v6330 + v6321)
  t255 = (v6355 - v6328)
  t256 = (v6357 + v6348)
  t257 = (v6338 * v6029)
  t258 = (v6365 - v6373)
  t259 = (v6385 + v6377)
  t260 = (v6387 * v6037)
  t261 = (v6395 + v6373)
  t262 = (v6328 + v6399)
  t263 = -(v6399)
  t264 = (v6435 - v6437)
  t265 = (v6461 | v4224)
  t266 = (v6463 | v4144)
  t267 = concat(0x0, ((v6494 == 0) ? 0x1 : 0x0))
  t268 = zext<?>(v6571)
  t269 = (v6595 | v6572)
  t270 = (v6700 * v6702)
  t271 = (v6708 + v6704)
  t272 = (v6029 | v4676)
  t273 = (v6704 - v6718)
  t274 = (v6737 + v6729)
  t275 = (v6739 * v6722)
  t276 = (v6702 * v6751)
  t277 = (v6729 - v6747)
  t278 = (v6751 + v6757)
  t279 = (v6765 * v4797)
  t280 = (v6757 - v6773)
  t281 = (v6785 + v6777)
  t282 = (v6753 + v6152)
  t283 = (v6799 + v6718)
  t284 = (v6807 + v6747)
  t285 = (v6815 + v6773)
  t286 = (v6839 + v6831)
  t287 = (v6841 + v6523)
  t288 = (v7033 * v7031)
  t289 = (v7039 >> 0x20)
  t290 = (v7048 >> 0x3c)
  t291 = (v7041 >> (zext<64>(extract<7:0>(v7050)) & 0x3f))
  t292 = (v7057 ^ v7035)
  t293 = (v7066 * v7031)
  t294 = (v7073 ^ v7029)
  t295 = (v7084 * v7077)
  t296 = -(v7086)
  t297 = (v7102 * v7077)
  t298 = -(v7104)
  t299 = (v7120 * v7077)
  t300 = -(v7122)
  t301 = (v7138 * v7077)
  t302 = (v7144 ^ v7029)
  t303 = (v7146 ^ v7140)
  t304 = (v7160 * v7077)
  t305 = (v7166 - v7162)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2050)
  t314 = extract<55:48>(v2050)
  t315 = extract<47:40>(v2050)
  t316 = extract<39:32>(v2050)
  t317 = extract<31:24>(v2050)
  t318 = extract<23:16>(v2050)
  t319 = extract<15:8>(v2050)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2247)
  t363 = extract<55:48>(v2247)
  t364 = extract<47:40>(v2247)
  t365 = extract<39:32>(v2247)
  t366 = extract<31:24>(v2247)
  t367 = extract<23:16>(v2247)
  t368 = extract<15:8>(v2247)
  t369 = extract<63:56>(v2058)
  t370 = extract<55:48>(v2058)
  t371 = extract<47:40>(v2058)
  t372 = extract<39:32>(v2058)
  t373 = extract<31:24>(v2058)
  t374 = extract<23:16>(v2058)
  t375 = extract<15:8>(v2058)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = (v3504 - v3511)
  t391 = extract<63:56>(v3534)
  t392 = extract<55:48>(v3534)
  t393 = extract<47:40>(v3534)
  t394 = extract<39:32>(v3534)
  t395 = extract<31:24>(v3534)
  t396 = extract<23:16>(v3534)
  t397 = extract<15:8>(v3534)
  t398 = extract<63:56>(v3547)
  t399 = extract<55:48>(v3547)
  t400 = extract<47:40>(v3547)
  t401 = extract<39:32>(v3547)
  t402 = extract<31:24>(v3547)
  t403 = extract<23:16>(v3547)
  t404 = extract<15:8>(v3547)
  t405 = extract<63:56>(v3560)
  t406 = extract<55:48>(v3560)
  t407 = extract<47:40>(v3560)
  t408 = extract<39:32>(v3560)
  t409 = extract<31:24>(v3560)
  t410 = extract<23:16>(v3560)
  t411 = extract<15:8>(v3560)
  t412 = extract<63:56>(v3577)
  t413 = extract<55:48>(v3577)
  t414 = extract<47:40>(v3577)
  t415 = extract<39:32>(v3577)
  t416 = extract<31:24>(v3577)
  t417 = extract<23:16>(v3577)
  t418 = extract<15:8>(v3577)
  t419 = extract<63:56>(v3590)
  t420 = extract<55:48>(v3590)
  t421 = extract<47:40>(v3590)
  t422 = extract<39:32>(v3590)
  t423 = extract<31:24>(v3590)
  t424 = extract<23:16>(v3590)
  t425 = extract<15:8>(v3590)
  t426 = (extract<31:0>(v3635) & extract<31:0>(v3453))
  t427 = extract<63:56>(v3638)
  t428 = extract<55:48>(v3638)
  t429 = extract<47:40>(v3638)
  t430 = extract<39:32>(v3638)
  t431 = extract<31:24>(v3637)
  t432 = extract<23:16>(v3637)
  t433 = extract<15:8>(v3637)
  t434 = extract<63:56>(v4144)
  t435 = extract<55:48>(v4144)
  t436 = extract<47:40>(v4144)
  t437 = extract<39:32>(v4144)
  t438 = extract<31:24>(v4144)
  t439 = extract<23:16>(v4144)
  t440 = extract<15:8>(v4144)
  t441 = extract<63:56>(v4224)
  t442 = extract<55:48>(v4224)
  t443 = extract<47:40>(v4224)
  t444 = extract<39:32>(v4224)
  t445 = extract<31:24>(v4224)
  t446 = extract<23:16>(v4224)
  t447 = extract<15:8>(v4224)
  t448 = extract<63:56>(v4302)
  t449 = extract<55:48>(v4302)
  t450 = extract<47:40>(v4302)
  t451 = extract<39:32>(v4302)
  t452 = extract<31:24>(v4302)
  t453 = extract<23:16>(v4302)
  t454 = extract<15:8>(v4302)
  t455 = ((v4334 == 1) ? 0x1 : 0x0)
  t456 = zext<?>(v4345)
  t457 = (v4346 & 0x1)
  t458 = extract<63:56>(v4350)
  t459 = extract<55:48>(v4350)
  t460 = extract<47:40>(v4350)
  t461 = extract<39:32>(v4350)
  t462 = extract<31:24>(v4349)
  t463 = extract<23:16>(v4349)
  t464 = extract<15:8>(v4349)
  t465 = (v4771 - v4778)
  t466 = (((v4698 == 1) ? 0x1 : 0x0) & 0x1)
  t467 = zext<?>(v4792)
  t468 = (extract<31:0>(v4790) & v4793)
  t469 = extract<63:56>(v4797)
  t470 = extract<55:48>(v4797)
  t471 = extract<47:40>(v4797)
  t472 = extract<39:32>(v4797)
  t473 = extract<31:24>(v4796)
  t474 = extract<23:16>(v4796)
  t475 = extract<15:8>(v4796)
  t476 = (v5221 - v5228)
  t477 = extract<63:56>(v5368)
  t478 = extract<55:48>(v5368)
  t479 = extract<47:40>(v5368)
  t480 = extract<39:32>(v5368)
  t481 = extract<31:24>(v5368)
  t482 = extract<23:16>(v5368)
  t483 = extract<15:8>(v5368)
  t484 = (0xdfa05965 & extract<31:0>(v5528))
  t485 = (v5530 + v5530)
  t486 = extract<31:0>((v5518 + v5528))
  t487 = (v5547 - v5538)
  t488 = (extract<31:0>(v5563) & 0x3a1345df)
  t489 = extract<31:0>(v5528)
  t490 = (v5589 & 0x1ffffff)
  t491 = (v5547 & 0x1ffffff)
  t492 = (v5552 & 0x1ffffff)
  t493 = extract<31:0>((v5629 + v5620))
  t494 = (extract<31:0>(v5620) & 0x1ffffff)
  t495 = (v5592 - v5600)
  t496 = (v5608 - v5600)
  t497 = (v5636 + extract<31:0>(v5662))
  t498 = (v5681 - v5579)
  t499 = (v5692 - extract<31:0>(v5679))
  t500 = (extract<31:0>(v5728) & 0x799d)
  t501 = (v5681 & 0x1ffffff)
  t502 = (v5701 & 0x1ffffff)
  t503 = extract<31:24>(v5760)
  t504 = extract<23:16>(v5760)
  t505 = extract<15:8>(v5760)
  t506 = extract<7:0>(v5760)
  t507 = (v5639 - v5752)
  t508 = (0x9d09a2ef + extract<31:0>(v5662))
  t509 = (v5825 & 0x1ffffff)
  t510 = (extract<31:0>(v5848) & extract<31:0>(v5662))
  t511 = (v5850 | extract<31:0>(v5806))
  t512 = (v5760 - v5752)
  t513 = (v5579 + extract<31:0>(v5679))
  t514 = -(v5883)
  t515 = (v5892 & 0x1ffffff)
  t516 = (extract<31:0>(v5915) & extract<31:0>(v5679))
  t517 = (v5917 | extract<31:0>(v5881))
  t518 = (v5925 + v5744)
  t519 = (0x3cce + extract<31:0>(v5777))
  t520 = (v5942 + v5858)
  t521 = (v5951 - v5933)
  t522 = extract<63:56>(v6523)
  t523 = extract<55:48>(v6523)
  t524 = extract<47:40>(v6523)
  t525 = extract<39:32>(v6523)
  t526 = extract<31:24>(v6523)
  t527 = extract<23:16>(v6523)
  t528 = extract<15:8>(v6523)
  t529 = extract<63:56>(v6103)
  t530 = extract<55:48>(v6103)
  t531 = extract<47:40>(v6103)
  t532 = extract<39:32>(v6103)
  t533 = extract<31:24>(v6103)
  t534 = extract<23:16>(v6103)
  t535 = extract<15:8>(v6103)
  t536 = extract<63:56>(v6427)
  t537 = extract<55:48>(v6427)
  t538 = extract<47:40>(v6427)
  t539 = extract<39:32>(v6427)
  t540 = extract<31:24>(v6427)
  t541 = extract<23:16>(v6427)
  t542 = extract<15:8>(v6427)
  t543 = extract<63:56>(v6459)
  t544 = extract<55:48>(v6459)
  t545 = extract<47:40>(v6459)
  t546 = extract<39:32>(v6459)
  t547 = extract<31:24>(v6459)
  t548 = extract<23:16>(v6459)
  t549 = extract<15:8>(v6459)
  t550 = (extract<31:0>(v6496) & 0x1)
  t551 = extract<63:56>(v6905)
  t552 = extract<55:48>(v6905)
  t553 = extract<47:40>(v6905)
  t554 = extract<39:32>(v6905)
  t555 = extract<31:24>(v6905)
  t556 = extract<23:16>(v6905)
  t557 = extract<15:8>(v6905)
  t558 = extract<63:56>(v6909)
  t559 = extract<55:48>(v6909)
  t560 = extract<47:40>(v6909)
  t561 = extract<39:32>(v6909)
  t562 = extract<31:24>(v6909)
  t563 = extract<23:16>(v6909)
  t564 = extract<15:8>(v6909)
  t565 = extract<63:56>(v6925)
  t566 = extract<55:48>(v6925)
  t567 = extract<47:40>(v6925)
  t568 = extract<39:32>(v6925)
  t569 = extract<31:24>(v6925)
  t570 = extract<23:16>(v6925)
  t571 = extract<15:8>(v6925)
  t572 = extract<63:56>(v6883)
  t573 = extract<55:48>(v6883)
  t574 = extract<47:40>(v6883)
  t575 = extract<39:32>(v6883)
  t576 = extract<31:24>(v6883)
  t577 = extract<23:16>(v6883)
  t578 = extract<15:8>(v6883)
  t579 = extract<63:56>(v6917)
  t580 = extract<55:48>(v6917)
  t581 = extract<47:40>(v6917)
  t582 = extract<39:32>(v6917)
  t583 = extract<31:24>(v6917)
  t584 = extract<23:16>(v6917)
  t585 = extract<15:8>(v6917)
  t586 = extract<7:0>(v7162)
  t587 = (0x2 * extract<7:0>(v7162))
  t588 = (0x3 * extract<7:0>(v7162))
  t589 = (0x4 * extract<7:0>(v7162))
  t590 = (0x5 * extract<7:0>(v7162))
  t591 = (0x6 * extract<7:0>(v7162))
  t592 = (0x7 * extract<7:0>(v7162))
  t593 = (0x8 * extract<7:0>(v7162))
  t594 = (0x9 * extract<7:0>(v7162))
  t595 = (0xa * extract<7:0>(v7162))
  t596 = (0xb * extract<7:0>(v7162))
  t597 = (0xc * extract<7:0>(v7162))
  t598 = (0xd * extract<7:0>(v7162))
  t599 = (0xe * extract<7:0>(v7162))
  t600 = (0xf * extract<7:0>(v7162))
  t601 = (0x10 * extract<7:0>(v7162))
  t602 = (0x11 * extract<7:0>(v7162))
  t603 = (0x12 * extract<7:0>(v7162))
  t604 = (0x13 * extract<7:0>(v7162))
  t605 = (0x14 * extract<7:0>(v7162))
  t606 = (0x15 * extract<7:0>(v7162))
  t607 = (0x16 * extract<7:0>(v7162))
  t608 = (0x17 * extract<7:0>(v7162))
  t609 = (0x18 * extract<7:0>(v7162))
  t610 = (0x19 * extract<7:0>(v7162))
  t611 = (0x1a * extract<7:0>(v7162))
  t612 = (0x1b * extract<7:0>(v7162))
  t613 = (0x1c * extract<7:0>(v7162))
  t614 = (0x1d * extract<7:0>(v7162))
  t615 = (0x1e * extract<7:0>(v7162))
  t616 = (0x1f * extract<7:0>(v7162))
  t617 = (0x20 * extract<7:0>(v7162))
  t618 = (0x21 * extract<7:0>(v7162))
  t619 = (0x22 * extract<7:0>(v7162))
  t620 = (0x23 * extract<7:0>(v7162))
  t621 = (0x24 * extract<7:0>(v7162))
  t622 = (0x25 * extract<7:0>(v7162))
  t623 = (0x26 * extract<7:0>(v7162))
  t624 = (0x27 * extract<7:0>(v7162))
  t625 = (0x28 * extract<7:0>(v7162))
  t626 = (0x29 * extract<7:0>(v7162))
  t627 = (0x2a * extract<7:0>(v7162))
  t628 = (0x2b * extract<7:0>(v7162))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181520d8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812a05e3: mov rbp, rsp
    rbp = v2783;

    // 0x1812a05ed: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1812a05f2: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1812a0611: mov rax, rcx
    rax = v2820;

    // 0x1812a0681: imul rax, rsi
    rax = v2840;

    // 0x1812a06ad: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812a06b8: mov rsi, rcx
    rsi = v2820;

    // 0x1812a06d9: add r11, rdi
    r11 = v3023;

    // 0x1812a0704: add rdi, rsi
    rdi = v3092;

    // 0x1812a0725: mov r9, rax
    r9 = v2988;

    // 0x1812a0728: xor r9, rsi
    r9 = t1;

    // 0x1812a072b: imul r9, rsi
    r9 = t2;

    // 0x1812a072f: mov rcx, r9
    rcx = v3139;

    // 0x1812a0732: shr rcx, 0x3c
    rcx = t3;

    // 0x1812a0736: mov rdi, r9
    rdi = v3139;

    // 0x1812a0739: shr rdi, 0x20
    rdi = t4;

    // 0x1812a073d: shr rdi, cl
    rdi = t5;

    // 0x1812a0754: xor rdi, r9
    rdi = t6;

    // 0x1812a0757: imul rdi, rsi
    rdi = t7;

    // 0x1812a0765: mov r9, rax
    r9 = v2988;

    // 0x1812a0768: xor r9, rsi
    r9 = t8;

    // 0x1812a076b: imul r9, rsi
    r9 = t9;

    // 0x1812a076f: mov rcx, r9
    rcx = v3211;

    // 0x1812a0772: shr rcx, 0x3c
    rcx = t10;

    // 0x1812a0776: mov rdx, r9
    rdx = v3211;

    // 0x1812a0779: shr rdx, 0x20
    rdx = t11;

    // 0x1812a077d: shr rdx, cl
    rdx = t12;

    // 0x1812a0780: xor rdx, r9
    rdx = t13;

    // 0x1812a0783: imul rdx, rsi
    rdx = t14;

    // 0x1812a0787: xor rdi, rdx
    rdi = t15;

    // 0x1812a0794: mov r14, rax
    r14 = v2988;

    // 0x1812a0797: xor r14, r11
    r14 = t16;

    // 0x1812a079a: imul r14, r11
    r14 = t17;

    // 0x1812a079e: mov rcx, r14
    rcx = v3269;

    // 0x1812a07a1: shr rcx, 0x3c
    rcx = t18;

    // 0x1812a07a5: mov r9, r14
    r9 = v3269;

    // 0x1812a07a8: shr r9, 0x20
    r9 = t19;

    // 0x1812a07ac: shr r9, cl
    r9 = t20;

    // 0x1812a07b9: add r8, rdi
    r8 = t21;

    // 0x1812a07bc: xor r9, r14
    r9 = t22;

    // 0x1812a07bf: imul r9, r11
    r9 = t23;

    // 0x1812a07c3: xor r9, rdx
    r9 = t24;

    // 0x1812a07d0: mov r11, rax
    r11 = v2988;

    // 0x1812a07d3: xor r11, rdi
    r11 = t25;

    // 0x1812a07d6: imul r11, rdi
    r11 = t26;

    // 0x1812a07da: mov rcx, r11
    rcx = v3337;

    // 0x1812a07dd: shr rcx, 0x3c
    rcx = t27;

    // 0x1812a07e1: mov r14, r11
    r14 = v3337;

    // 0x1812a07e4: shr r14, 0x20
    r14 = t28;

    // 0x1812a07e8: shr r14, cl
    r14 = t29;

    // 0x1812a07f5: xor rcx, r9
    rcx = t30;

    // 0x1812a07f8: xor r14, r11
    r14 = t31;

    // 0x1812a07fb: imul r14, rdi
    r14 = t32;

    // 0x1812a07ff: xor r14, rdx
    r14 = t33;

    // 0x1812a080c: xor rdi, r14
    rdi = t34;

    // 0x1812a0812: mov rbx, r15
    rbx = v2807;

    // 0x1812a082b: or rdi, rcx
    rdi = t35;

    // 0x1812a082e: sete r14b
    r14 = t36;

    // 0x1812a083c: xor rax, rdi
    rax = t37;

    // 0x1812a083f: imul rax, rdi
    rax = t38;

    // 0x1812a0843: mov rcx, rax
    rcx = v3464;

    // 0x1812a0846: shr rcx, 0x3c
    rcx = t39;

    // 0x1812a084a: mov r11, rax
    r11 = v3464;

    // 0x1812a084d: shr r11, 0x20
    r11 = t40;

    // 0x1812a0851: shr r11, cl
    r11 = t41;

    // 0x1812a0854: xor r11, rax
    r11 = t42;

    // 0x1812a0857: imul r11, rdi
    r11 = t43;

    // 0x1812a085b: xor r11, rdx
    r11 = t44;

    // 0x1812a086b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812a0873: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812a087c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812a088b: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1812a089a: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1812a08a2: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1812a08aa: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1812a08b6: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1812a08c2: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1812a08d1: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1812a08f3: sete al
    rax = t45;

    // 0x1812a08f6: and eax, r14d
    rax = t46;

    // 0x1812a08f9: mov rdx, rax
    rdx = v3638;

    // 0x1812a090d: mov r14, r11
    r14 = v3631;

    // 0x1812a0910: xor r14, r10
    r14 = v3658;

    // 0x1812a0917: mov rcx, r14
    rcx = v3669;

    // 0x1812a091e: mov rax, r14
    rax = v3669;

    // 0x1812a0939: mov r12, r11
    r12 = v3631;

    // 0x1812a093c: xor r12, r15
    r12 = v3698;

    // 0x1812a0943: mov rcx, r12
    rcx = v3720;

    // 0x1812a094a: mov r13, r12
    r13 = v3720;

    // 0x1812a0972: mov rdi, rcx
    rdi = v3780;

    // 0x1812a0986: mov r12, r11
    r12 = v3631;

    // 0x1812a098d: mov r14, r11
    r14 = v3631;

    // 0x1812a0990: xor r14, r10
    r14 = v3800;

    // 0x1812a0997: mov rcx, r14
    rcx = v3824;

    // 0x1812a099e: mov r15, r14
    r15 = v3824;

    // 0x1812a09bf: mov r11, rcx
    r11 = v3873;

    // 0x1812a09d3: mov r14, r12
    r14 = v3802;

    // 0x1812a09d6: xor r14, r10
    r14 = v3893;

    // 0x1812a09dd: mov rcx, r14
    rcx = v3904;

    // 0x1812a09e4: mov r15, r14
    r15 = v3904;

    // 0x1812a0a05: mov r14, rcx
    r14 = v3953;

    // 0x1812a0a0f: imul r8, rdx
    r8 = t47;

    // 0x1812a0a2e: sub r10, r8
    r10 = t48;

    // 0x1812a0a31: imul r10, rcx
    r10 = v4003;

    // 0x1812a0a35: mov rcx, r11
    rcx = v3880;

    // 0x1812a0a4c: mov r12, rsi
    r12 = v3575;

    // 0x1812a0a4f: xor r12, r14
    r12 = t49;

    // 0x1812a0a52: imul r12, r14
    r12 = t50;

    // 0x1812a0a56: mov rcx, r12
    rcx = v4044;

    // 0x1812a0a59: shr rcx, 0x3c
    rcx = t51;

    // 0x1812a0a5d: mov r13, r12
    r13 = v4044;

    // 0x1812a0a60: shr r13, 0x20
    r13 = t52;

    // 0x1812a0a64: shr r13, cl
    r13 = t53;

    // 0x1812a0a71: mov rdx, rsi
    rdx = v3575;

    // 0x1812a0a74: xor rdx, rdi
    rdx = t54;

    // 0x1812a0a77: imul rdx, rdi
    rdx = t55;

    // 0x1812a0a7b: mov rcx, rdx
    rcx = v4084;

    // 0x1812a0a7e: shr rcx, 0x3c
    rcx = t56;

    // 0x1812a0a82: mov r11, rdx
    r11 = v4084;

    // 0x1812a0a85: shr r11, 0x20
    r11 = t57;

    // 0x1812a0a89: shr r11, cl
    r11 = t58;

    // 0x1812a0a8c: xor r13, r12
    r13 = t59;

    // 0x1812a0a8f: imul r13, r14
    r13 = t60;

    // 0x1812a0a93: xor r11, rdx
    r11 = t61;

    // 0x1812a0a96: imul r11, rdi
    r11 = t62;

    // 0x1812a0a9a: xor r11, r13
    r11 = t63;

    // 0x1812a0aa7: xor rcx, r11
    rcx = t64;

    // 0x1812a0aaa: mov r14, rcx
    r14 = v4144;

    // 0x1812a0abb: mov rdi, rsi
    rdi = v3575;

    // 0x1812a0abe: xor rdi, rdx
    rdi = t65;

    // 0x1812a0ac1: imul rdi, rdx
    rdi = t66;

    // 0x1812a0ac5: mov rcx, rdi
    rcx = v4175;

    // 0x1812a0ac8: shr rcx, 0x3c
    rcx = t67;

    // 0x1812a0acc: mov r11, rdi
    r11 = v4175;

    // 0x1812a0acf: shr r11, 0x20
    r11 = t68;

    // 0x1812a0ad3: shr r11, cl
    r11 = t69;

    // 0x1812a0ad6: xor r11, rdi
    r11 = t70;

    // 0x1812a0ad9: imul r11, rdx
    r11 = t71;

    // 0x1812a0add: xor r11, r13
    r11 = t72;

    // 0x1812a0aea: xor rcx, r11
    rcx = t73;

    // 0x1812a0aed: mov r11, rcx
    r11 = v4224;

    // 0x1812a0afe: xor rsi, rdx
    rsi = t74;

    // 0x1812a0b01: imul rsi, rdx
    rsi = t75;

    // 0x1812a0b05: mov rcx, rsi
    rcx = v4253;

    // 0x1812a0b08: shr rcx, 0x3c
    rcx = t76;

    // 0x1812a0b0c: mov rdi, rsi
    rdi = v4253;

    // 0x1812a0b0f: shr rdi, 0x20
    rdi = t77;

    // 0x1812a0b13: shr rdi, cl
    rdi = t78;

    // 0x1812a0b16: xor rdi, rsi
    rdi = t79;

    // 0x1812a0b19: imul rdi, rdx
    rdi = t80;

    // 0x1812a0b1d: xor rdi, r13
    rdi = t81;

    // 0x1812a0b2a: xor rdx, rdi
    rdx = t82;

    // 0x1812a0b31: mov rcx, r11
    rcx = v4231;

    // 0x1812a0b34: or rcx, r14
    rcx = t83;

    // 0x1812a0b37: or rcx, rdx
    rcx = t84;

    // 0x1812a0b3a: sete cl
    rcx = t85;

    // 0x1812a0b3d: or cl, r15b
    rcx = t85;

    // 0x1812a0b40: movzx ecx, cl
    rcx = t86;

    // 0x1812a0b43: and ecx, ebx
    rcx = t87;

    // 0x1812a0b45: mov r11, rcx
    r11 = v4350;

    // 0x1812a0b56: mov r13, qword ptr [rbp - 0x48]
    r13 = v3631;

    // 0x1812a0b5a: mov rsi, r13
    rsi = v4372;

    // 0x1812a0b5d: xor rsi, rdx
    rsi = v4370;

    // 0x1812a0b64: mov rcx, rsi
    rcx = v4383;

    // 0x1812a0b6b: mov rdi, rsi
    rdi = v4383;

    // 0x1812a0b7f: add r10, r8
    r10 = t88;

    // 0x1812a0b82: sub rdi, r10
    rdi = t89;

    // 0x1812a0b8f: add rbx, rdi
    rbx = t90;

    // 0x1812a0b92: imul rbx, r11
    rbx = t91;

    // 0x1812a0b96: add rbx, r10
    rbx = t92;

    // 0x1812a0ba3: mov r10, r9
    r10 = v3573;

    // 0x1812a0ba6: xor r10, rsi
    r10 = t93;

    // 0x1812a0ba9: imul r10, rsi
    r10 = t94;

    // 0x1812a0bad: mov rcx, r10
    rcx = v4479;

    // 0x1812a0bb0: shr rcx, 0x3c
    rcx = t95;

    // 0x1812a0bb4: mov rax, r10
    rax = v4479;

    // 0x1812a0bb7: shr rax, 0x20
    rax = t96;

    // 0x1812a0bbb: shr rax, cl
    rax = t97;

    // 0x1812a0bc8: mov rdi, r9
    rdi = v3573;

    // 0x1812a0bcb: xor rdi, rdx
    rdi = t98;

    // 0x1812a0bce: imul rdi, rdx
    rdi = t99;

    // 0x1812a0bd2: mov rcx, rdi
    rcx = v4519;

    // 0x1812a0bd5: shr rcx, 0x3c
    rcx = t100;

    // 0x1812a0bd9: mov r8, rdi
    r8 = v4519;

    // 0x1812a0bdc: shr r8, 0x20
    r8 = t101;

    // 0x1812a0be0: shr r8, cl
    r8 = t102;

    // 0x1812a0be3: xor rax, r10
    rax = t103;

    // 0x1812a0be6: imul rax, rsi
    rax = t104;

    // 0x1812a0bea: xor r8, rdi
    r8 = t105;

    // 0x1812a0bed: imul r8, rdx
    r8 = t106;

    // 0x1812a0bf1: xor r8, rax
    r8 = t107;

    // 0x1812a0bfe: xor r10, r8
    r10 = t108;

    // 0x1812a0c0b: mov rsi, r9
    rsi = v3573;

    // 0x1812a0c0e: xor rsi, rdx
    rsi = t109;

    // 0x1812a0c11: imul rsi, rdx
    rsi = t110;

    // 0x1812a0c15: mov rcx, rsi
    rcx = v4597;

    // 0x1812a0c18: shr rcx, 0x3c
    rcx = t111;

    // 0x1812a0c1c: mov rdi, rsi
    rdi = v4597;

    // 0x1812a0c1f: shr rdi, 0x20
    rdi = t112;

    // 0x1812a0c23: shr rdi, cl
    rdi = t113;

    // 0x1812a0c26: xor rdi, rsi
    rdi = t114;

    // 0x1812a0c29: imul rdi, rdx
    rdi = t115;

    // 0x1812a0c2d: xor rdi, rax
    rdi = t116;

    // 0x1812a0c3a: xor rcx, rdi
    rcx = t117;

    // 0x1812a0c3d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x1812a0c44: mov r14b, byte ptr [rbp - 0x18]
    r14 = t118;

    // 0x1812a0c55: sub rsi, rbx
    rsi = t119;

    // 0x1812a0c5f: imul rsi, rdx
    rsi = v4668;

    // 0x1812a0c63: or rcx, r10
    rcx = t120;

    // 0x1812a0c66: sete r10b
    r10 = t121;

    // 0x1812a0c74: mov rdi, r9
    rdi = v3573;

    // 0x1812a0c77: xor rdi, rdx
    rdi = t122;

    // 0x1812a0c7a: imul rdi, rdx
    rdi = t123;

    // 0x1812a0c7e: mov rcx, rdi
    rcx = v4713;

    // 0x1812a0c81: shr rcx, 0x3c
    rcx = t124;

    // 0x1812a0c85: mov r8, rdi
    r8 = v4713;

    // 0x1812a0c88: shr r8, 0x20
    r8 = t125;

    // 0x1812a0c8c: shr r8, cl
    r8 = t126;

    // 0x1812a0c99: mov r15, qword ptr [rbp - 0x10]
    r15 = v3042;

    // 0x1812a0ca6: xor r8, rdi
    r8 = t127;

    // 0x1812a0ca9: imul r8, rdx
    r8 = t128;

    // 0x1812a0cad: and r10b, r14b
    r10 = t129;

    // 0x1812a0cb0: xor r8, rax
    r8 = t130;

    // 0x1812a0cc5: sete dl
    rdx = t131;

    // 0x1812a0cc8: movzx ecx, r10b
    rcx = t132;

    // 0x1812a0ccc: and edx, ecx
    rdx = t133;

    // 0x1812a0cce: mov r14, rdx
    r14 = v4797;

    // 0x1812a0cdf: xor r9, rdx
    r9 = t134;

    // 0x1812a0ce2: imul r9, rdx
    r9 = t135;

    // 0x1812a0ce6: mov rcx, r9
    rcx = v4826;

    // 0x1812a0ce9: shr rcx, 0x3c
    rcx = t136;

    // 0x1812a0ced: mov r8, r9
    r8 = v4826;

    // 0x1812a0cf0: shr r8, 0x20
    r8 = t137;

    // 0x1812a0cf4: shr r8, cl
    r8 = t138;

    // 0x1812a0cf7: xor r8, r9
    r8 = t139;

    // 0x1812a0cfa: imul r8, rdx
    r8 = t140;

    // 0x1812a0cfe: xor r8, rax
    r8 = t141;

    // 0x1812a0d01: sub r8, rbx
    r8 = t142;

    // 0x1812a0d04: sub r8, rsi
    r8 = t143;

    // 0x1812a0d11: mov r12, qword ptr [rbp - 0x30]
    r12 = v3577;

    // 0x1812a0d15: mov r9, r12
    r9 = v4891;

    // 0x1812a0d18: xor r9, rdi
    r9 = t144;

    // 0x1812a0d1b: imul r9, rdi
    r9 = t145;

    // 0x1812a0d1f: mov rcx, r9
    rcx = v4902;

    // 0x1812a0d22: shr rcx, 0x3c
    rcx = t146;

    // 0x1812a0d26: mov rax, r9
    rax = v4902;

    // 0x1812a0d29: shr rax, 0x20
    rax = t147;

    // 0x1812a0d2d: shr rax, cl
    rax = t148;

    // 0x1812a0d3a: add rdx, r8
    rdx = t149;

    // 0x1812a0d3d: xor rax, r9
    rax = t150;

    // 0x1812a0d40: imul rax, rdi
    rax = t151;

    // 0x1812a0d4e: mov r8, r12
    r8 = v4891;

    // 0x1812a0d51: xor r8, rdi
    r8 = t152;

    // 0x1812a0d54: imul r8, rdi
    r8 = t153;

    // 0x1812a0d58: mov rcx, r8
    rcx = v4963;

    // 0x1812a0d5b: shr rcx, 0x3c
    rcx = t154;

    // 0x1812a0d5f: mov r9, r8
    r9 = v4963;

    // 0x1812a0d62: shr r9, 0x20
    r9 = t155;

    // 0x1812a0d66: shr r9, cl
    r9 = t156;

    // 0x1812a0d69: xor r9, r8
    r9 = t157;

    // 0x1812a0d6c: imul r9, rdi
    r9 = t158;

    // 0x1812a0d70: xor rax, r9
    rax = t159;

    // 0x1812a0d7d: mov r8, r12
    r8 = v4891;

    // 0x1812a0d80: xor r8, rdi
    r8 = t160;

    // 0x1812a0d83: imul r8, rdi
    r8 = t161;

    // 0x1812a0d87: mov rcx, r8
    rcx = v5021;

    // 0x1812a0d8a: shr rcx, 0x3c
    rcx = t162;

    // 0x1812a0d8e: mov r10, r8
    r10 = v5021;

    // 0x1812a0d91: shr r10, 0x20
    r10 = t163;

    // 0x1812a0d95: shr r10, cl
    r10 = t164;

    // 0x1812a0da2: xor rcx, rax
    rcx = t165;

    // 0x1812a0da5: xor r10, r8
    r10 = t166;

    // 0x1812a0da8: imul r10, rdi
    r10 = t167;

    // 0x1812a0dac: xor r10, r9
    r10 = t168;

    // 0x1812a0db9: xor rdi, r10
    rdi = t169;

    // 0x1812a0dbc: imul rdx, r14
    rdx = t170;

    // 0x1812a0dc0: lea r15, [rsi + rdx]
    r15 = t171;

    // 0x1812a0dc4: add r15, rbx
    r15 = t172;

    // 0x1812a0dca: mov r14b, byte ptr [rbp - 8]
    r14 = t173;

    // 0x1812a0ddb: sub rax, r15
    rax = t174;

    // 0x1812a0dde: add r15, qword ptr [rbp - 0x58]
    r15 = t175;

    // 0x1812a0dee: add r15, rax
    r15 = v5121;

    // 0x1812a0df1: or rdi, rcx
    rdi = t176;

    // 0x1812a0df4: sete dil
    rdi = t177;

    // 0x1812a0e02: mov r10, r12
    r10 = v4891;

    // 0x1812a0e05: xor r10, r8
    r10 = t178;

    // 0x1812a0e08: imul r10, r8
    r10 = t179;

    // 0x1812a0e0c: mov rcx, r10
    rcx = v5174;

    // 0x1812a0e0f: shr rcx, 0x3c
    rcx = t180;

    // 0x1812a0e13: mov r11, r10
    r11 = v5174;

    // 0x1812a0e16: shr r11, 0x20
    r11 = t181;

    // 0x1812a0e1a: shr r11, cl
    r11 = t182;

    // 0x1812a0e1d: xor r11, r10
    r11 = t183;

    // 0x1812a0e20: imul r11, r8
    r11 = t184;

    // 0x1812a0e24: and dil, r14b
    rdi = t185;

    // 0x1812a0e27: xor r11, r9
    r11 = t186;

    // 0x1812a0e3d: sete r8b
    r8 = t187;

    // 0x1812a0e48: mov r11, r8
    r11 = v5244;

    // 0x1812a0e59: mov r10, r12
    r10 = v4891;

    // 0x1812a0e5c: xor r10, rdi
    r10 = t188;

    // 0x1812a0e5f: imul r10, rdi
    r10 = t189;

    // 0x1812a0e63: mov rcx, r10
    rcx = v5275;

    // 0x1812a0e66: shr rcx, 0x3c
    rcx = t190;

    // 0x1812a0e6a: mov r8, r10
    r8 = v5275;

    // 0x1812a0e6d: shr r8, 0x20
    r8 = t191;

    // 0x1812a0e71: shr r8, cl
    r8 = t192;

    // 0x1812a0e74: xor r8, r10
    r8 = t193;

    // 0x1812a0e77: imul r8, rdi
    r8 = t194;

    // 0x1812a0e7b: xor r8, r9
    r8 = t195;

    // 0x1812a0e7e: sub r8, rbx
    r8 = t196;

    // 0x1812a0e81: sub r8, rsi
    r8 = t197;

    // 0x1812a0e84: sub r8, rdx
    r8 = t198;

    // 0x1812a0e87: sub r8, rax
    r8 = v5338;

    // 0x1812a0e94: add rax, r8
    rax = t199;

    // 0x1812a0e9b: add rax, r15
    rax = v5146;

    // 0x1812a0eac: mov rdi, r13
    rdi = v4372;

    // 0x1812a0eaf: mov rsi, r13
    rsi = v4372;

    // 0x1812a0eb2: xor rsi, rax
    rsi = v5387;

    // 0x1812a0eb9: mov rcx, rsi
    rcx = v5400;

    // 0x1812a0ec0: mov rdx, rsi
    rdx = v5400;

    // 0x1812a0ed7: xor rdi, rsi
    rdi = v5436;

    // 0x1812a0ede: mov rcx, rdi
    rcx = v5445;

    // 0x1812a0ee5: mov r8, rdi
    r8 = v5445;

    // 0x1812a0f1d: mov rax, qword ptr [rbp - 0x50]
    rax = v3590;

    // 0x1812a0f21: and edx, eax
    rdx = t200;

    // 0x1812a0f23: add edx, edx
    rdx = t201;

    // 0x1812a0f25: lea ecx, [rbx + rax]
    rcx = t202;

    // 0x1812a0f28: mov r10d, ecx
    r10 = t202;

    // 0x1812a0f2b: sub ecx, edx
    rcx = t203;

    // 0x1812a0f2d: mov r9, rax
    r9 = v5528;

    // 0x1812a0f30: shr r9, 0x18
    r9 = t204;

    // 0x1812a0f34: mov rdx, rbx
    rdx = v5518;

    // 0x1812a0f3b: and r9d, edx
    r9 = t205;

    // 0x1812a0f44: mov edi, eax
    rdi = t206;

    // 0x1812a0f46: and edi, r14d
    rdi = t207;

    // 0x1812a0f49: and r10d, r14d
    r10 = t208;

    // 0x1812a0f4c: and ecx, r14d
    rcx = t209;

    // 0x1812a0f4f: mov rdx, rax
    rdx = v5528;

    // 0x1812a0f52: mov rsi, rax
    rsi = v5528;

    // 0x1812a0f55: shr rdx, 0x19
    rdx = t210;

    // 0x1812a0f59: mov r8, rbx
    r8 = v5518;

    // 0x1812a0f60: lea eax, [r8 + rdx]
    rax = t211;

    // 0x1812a0f64: and edx, r14d
    rdx = t212;

    // 0x1812a0f6d: seta r11b
    r11 = t213;

    // 0x1812a0f77: seta r15b
    r15 = t214;

    // 0x1812a0f7b: add eax, r11d
    rax = t215;

    // 0x1812a0f7e: mov r10d, eax
    r10 = t215;

    // 0x1812a0f81: sub eax, r9d
    rax = t216;

    // 0x1812a0f84: sub eax, r15d
    rax = t217;

    // 0x1812a0f87: mov r12d, eax
    r12 = t217;

    // 0x1812a0f8a: shl rax, 0x19
    rax = t218;

    // 0x1812a0f8e: or rcx, rax
    rcx = t219;

    // 0x1812a0f91: mov rdi, rsi
    rdi = v5618;

    // 0x1812a0f94: shr rdi, 0x31
    rdi = t220;

    // 0x1812a0f98: mov rax, rbx
    rax = v5518;

    // 0x1812a0f9f: and edi, ebx
    rdi = t221;

    // 0x1812a0fa1: and r10d, r14d
    r10 = t222;

    // 0x1812a0fa4: and r12d, r14d
    r12 = t223;

    // 0x1812a0fab: mov rbx, rsi
    rbx = v5618;

    // 0x1812a0fae: shr rbx, 0x32
    rbx = t224;

    // 0x1812a0fbb: seta sil
    rsi = t225;

    // 0x1812a0fc9: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3100;

    // 0x1812a0fd0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3170;

    // 0x1812a0fdb: add r8d, r11d
    r8 = t226;

    // 0x1812a0fe7: sete dl
    rdx = t227;

    // 0x1812a0fea: and edx, r11d
    rdx = t228;

    // 0x1812a0fed: or edx, esi
    rdx = t229;

    // 0x1812a0ff5: seta sil
    rsi = t230;

    // 0x1812a0ff9: add r9d, r15d
    r9 = t231;

    // 0x1812a0ffc: neg r9d
    r9 = t232;

    // 0x1812a1009: sete r8b
    r8 = t233;

    // 0x1812a100d: and r8d, r15d
    r8 = t234;

    // 0x1812a1010: or r8d, esi
    r8 = t235;

    // 0x1812a1013: add r8d, edi
    r8 = t236;

    // 0x1812a1016: add eax, ebx
    rax = t237;

    // 0x1812a1018: add eax, edx
    rax = t238;

    // 0x1812a101a: sub eax, r8d
    rax = t239;

    // 0x1812a101d: shl rax, 0x32
    rax = t240;

    // 0x1812a102b: and rcx, rdx
    rcx = t241;

    // 0x1812a102e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3534;

    // 0x1812a1032: sub rcx, rdx
    rcx = t242;

    // 0x1812a1035: add rcx, rax
    rcx = t243;

    // 0x1812a1053: xor rbx, qword ptr [rbp - 0x50]
    rbx = t244;

    // 0x1812a1057: mov r15, qword ptr [rbp - 0x60]
    r15 = v4350;

    // 0x1812a105b: imul rcx, r15
    rcx = t245;

    // 0x1812a105f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4797;

    // 0x1812a1063: or r9, qword ptr [rbp - 0x20]
    r9 = t246;

    // 0x1812a1067: mov rax, rdx
    rax = v5985;

    // 0x1812a106a: sub rbx, rdx
    rbx = t247;

    // 0x1812a106d: sub rbx, rcx
    rbx = t248;

    // 0x1812a1070: imul rbx, r9
    rbx = t249;

    // 0x1812a1074: add rbx, rcx
    rbx = t250;

    // 0x1812a1077: add rax, rbx
    rax = t251;

    // 0x1812a107a: mov rcx, qword ptr [rbp - 8]
    rcx = v5244;

    // 0x1812a107e: or rcx, qword ptr [rbp - 0x10]
    rcx = v5129;

    // 0x1812a1082: neg rbx
    rbx = t252;

    // 0x1812a1089: add rbx, rax
    rbx = v6074;

    // 0x1812a10ad: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2805;

    // 0x1812a10bb: mov rdx, r12
    rdx = v6139;

    // 0x1812a10be: mov r13, r12
    r13 = v6139;

    // 0x1812a10c5: mov r10, rax
    r10 = v6122;

    // 0x1812a10ea: mov r8, r12
    r8 = v6139;

    // 0x1812a1129: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3547;

    // 0x1812a1130: sub rsi, rdi
    rsi = t253;

    // 0x1812a1133: add rsi, r10
    rsi = t254;

    // 0x1812a1144: mov rdx, r12
    rdx = v6139;

    // 0x1812a1147: sub rdx, rdi
    rdx = t255;

    // 0x1812a114a: add rdx, rax
    rdx = t256;

    // 0x1812a114d: imul rsi, r15
    rsi = t257;

    // 0x1812a1151: sub rdx, rsi
    rdx = t258;

    // 0x1812a115e: add rax, rdx
    rax = t259;

    // 0x1812a1161: imul rax, r9
    rax = t260;

    // 0x1812a1165: add rax, rsi
    rax = t261;

    // 0x1812a1168: add rdi, rax
    rdi = t262;

    // 0x1812a116b: neg rax
    rax = t263;

    // 0x1812a1172: add rax, rdi
    rax = v6407;

    // 0x1812a1175: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3616;

    // 0x1812a117c: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3560;

    // 0x1812a1183: sub rdx, rsi
    rdx = t264;

    // 0x1812a118a: add rdx, rsi
    rdx = v6437;

    // 0x1812a118d: mov r8, rdx
    r8 = v6451;

    // 0x1812a1190: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4302;

    // 0x1812a1194: or rsi, qword ptr [rbp - 0x70]
    rsi = t265;

    // 0x1812a1198: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3603;

    // 0x1812a119f: mov r14, qword ptr [rbp - 0x48]
    r14 = v3631;

    // 0x1812a11a3: sub rdi, r14
    rdi = v6470;

    // 0x1812a11a8: or rsi, qword ptr [rbp - 0x78]
    rsi = t266;

    // 0x1812a11ac: setne dl
    rdx = t267;

    // 0x1812a11af: mov r10, qword ptr [rbp - 0x88]
    r10 = v3953;

    // 0x1812a11c6: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1812a11cd: mov r10, qword ptr [rbp - 0x30]
    r10 = v5368;

    // 0x1812a11ee: and edx, esi
    rdx = t268;

    // 0x1812a11f0: mov rax, qword ptr [rbp - 0x10]
    rax = v5129;

    // 0x1812a11f4: or rax, qword ptr [rbp - 0xf0]
    rax = v2919;

    // 0x1812a11fb: or rax, qword ptr [rbp - 8]
    rax = v5244;

    // 0x1812a11ff: or rax, r9
    rax = v6037;

    // 0x1812a1202: or rax, rdx
    rax = t269;

    // 0x1812a1209: add rax, r14
    rax = v6472;

    // 0x1812a1214: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3521;

    // 0x1812a1228: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3988;

    // 0x1812a122f: imul rdx, rdi
    rdx = v6644;

    // 0x1812a1267: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3638;

    // 0x1812a126e: imul rdx, r8
    rdx = t270;

    // 0x1812a127c: add rax, rdx
    rax = t271;

    // 0x1812a127f: imul rax, rdi
    rax = v6710;

    // 0x1812a1283: or r15, qword ptr [rbp - 0x20]
    r15 = t272;

    // 0x1812a1287: sub rdx, rax
    rdx = t273;

    // 0x1812a1294: add rsi, rdx
    rsi = t274;

    // 0x1812a1297: imul rsi, r15
    rsi = t275;

    // 0x1812a12a5: imul r8, rdi
    r8 = t276;

    // 0x1812a12a9: sub rdx, rsi
    rdx = t277;

    // 0x1812a12ac: add rdi, rdx
    rdi = t278;

    // 0x1812a12af: imul rdi, qword ptr [rbp - 0x18]
    rdi = t279;

    // 0x1812a12b4: sub rdx, rdi
    rdx = t280;

    // 0x1812a12c1: add r9, rdx
    r9 = t281;

    // 0x1812a12c8: add r8, r13
    r8 = t282;

    // 0x1812a12cb: add r8, rax
    r8 = t283;

    // 0x1812a12ce: add r8, rsi
    r8 = t284;

    // 0x1812a12d1: add r8, rdi
    r8 = t285;

    // 0x1812a12d4: add r8, r9
    r8 = v6823;

    // 0x1812a12e1: add rax, r8
    rax = t286;

    // 0x1812a12e4: add rax, r10
    rax = t287;

    // 0x1812a12ee: pop rbp
    rbp = v2057;

    // 0x1803e743c: mov rsp, r12
    rsp = v6521;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6103;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6427;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6459;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6613;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v6897;

    // 0x180198803: mov r8, rcx
    r8 = v6897;

    // 0x180198806: imul r8, rax
    r8 = t288;

    // 0x18019880a: mov r14, r8
    r14 = v7035;

    // 0x18019880d: shr r14, 0x20
    r14 = t289;

    // 0x180198811: mov rcx, r8
    rcx = v7035;

    // 0x180198814: shr rcx, 0x3c
    rcx = t290;

    // 0x180198818: shr r14, cl
    r14 = t291;

    // 0x18019881b: mov rsi, rdx
    rsi = v6899;

    // 0x18019881e: xor r14, r8
    r14 = t292;

    // 0x180198821: imul r14, rax
    r14 = t293;

    // 0x180198825: xor r14, rdi
    r14 = t294;

    // 0x180198832: imul rax, r14
    rax = t295;

    // 0x18019883d: neg rax
    rax = t296;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t297;

    // 0x180198859: neg rax
    rax = t298;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t299;

    // 0x180198875: neg rax
    rax = t300;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t301;

    // 0x180198894: xor r8, rdi
    r8 = t302;

    // 0x180198897: xor r8, rax
    r8 = t303;

    // 0x1801988a4: imul rax, r14
    rax = t304;

    // 0x1801988af: sub r9, rax
    r9 = t305;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t313;
    *(uint8_t*)0x7fff001fee7e = t314;
    *(uint8_t*)0x7fff001fee7d = t315;
    *(uint8_t*)0x7fff001fee7c = t316;
    *(uint8_t*)0x7fff001fee7b = t317;
    *(uint8_t*)0x7fff001fee7a = t318;
    *(uint8_t*)0x7fff001fee79 = t319;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t327;
    *(uint8_t*)0x7fff001feebe = t328;
    *(uint8_t*)0x7fff001feebd = t329;
    *(uint8_t*)0x7fff001feebc = t330;
    *(uint8_t*)0x7fff001feebb = t331;
    *(uint8_t*)0x7fff001feeba = t332;
    *(uint8_t*)0x7fff001feeb9 = t333;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t334;
    *(uint8_t*)0x7fff001feec6 = t335;
    *(uint8_t*)0x7fff001feec5 = t336;
    *(uint8_t*)0x7fff001feec4 = t337;
    *(uint8_t*)0x7fff001feec3 = t338;
    *(uint8_t*)0x7fff001feec2 = t339;
    *(uint8_t*)0x7fff001feec1 = t340;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t341;
    *(uint8_t*)0x7fff001feee6 = t342;
    *(uint8_t*)0x7fff001feee5 = t343;
    *(uint8_t*)0x7fff001feee4 = t344;
    *(uint8_t*)0x7fff001feee3 = t345;
    *(uint8_t*)0x7fff001feee2 = t346;
    *(uint8_t*)0x7fff001feee1 = t347;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t348;
    *(uint8_t*)0x7fff001feefe = t349;
    *(uint8_t*)0x7fff001feefd = t350;
    *(uint8_t*)0x7fff001feefc = t351;
    *(uint8_t*)0x7fff001feefb = t352;
    *(uint8_t*)0x7fff001feefa = t353;
    *(uint8_t*)0x7fff001feef9 = t354;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t355;
    *(uint8_t*)0x7fff001fef0e = t356;
    *(uint8_t*)0x7fff001fef0d = t357;
    *(uint8_t*)0x7fff001fef0c = t358;
    *(uint8_t*)0x7fff001fef0b = t359;
    *(uint8_t*)0x7fff001fef0a = t360;
    *(uint8_t*)0x7fff001fef09 = t361;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t362;
    *(uint8_t*)0x7fff001fef36 = t363;
    *(uint8_t*)0x7fff001fef35 = t364;
    *(uint8_t*)0x7fff001fef34 = t365;
    *(uint8_t*)0x7fff001fef33 = t366;
    *(uint8_t*)0x7fff001fef32 = t367;
    *(uint8_t*)0x7fff001fef31 = t368;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t376;
    *(uint8_t*)0x7fff001fef7e = t377;
    *(uint8_t*)0x7fff001fef7d = t378;
    *(uint8_t*)0x7fff001fef7c = t379;
    *(uint8_t*)0x7fff001fef7b = t380;
    *(uint8_t*)0x7fff001fef7a = t381;
    *(uint8_t*)0x7fff001fef79 = t382;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t383;
    *(uint8_t*)0x7fff001fefbe = t384;
    *(uint8_t*)0x7fff001fefbd = t385;
    *(uint8_t*)0x7fff001fefbc = t386;
    *(uint8_t*)0x7fff001fefbb = t387;
    *(uint8_t*)0x7fff001fefba = t388;
    *(uint8_t*)0x7fff001fefb9 = t389;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dcd62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181520d9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181520dac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181520dc1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1812a05e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812a062e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x37c0c4124a513191;

    // 0x1812a063e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x37c0c4124a513192;

    // 0x1812a0655: cmp r15, rax
    *(bytes<0>*)<sym> = 0x49474139d46ee018;

    // 0x1812a065c: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1812a066b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x49474139d46ee017;

    // 0x1812a0672: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2919;

    // 0x1812a06a2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe0b9a9133236096c;

    // 0x1812a06d2: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x1812a06dc: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3042;

    // 0x1812a0707: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x81;
    *(uint8_t*)0x7fff001fed86 = 0x71;
    *(uint8_t*)0x7fff001fed85 = 0x72;
    *(uint8_t*)0x7fff001fed84 = 0xe2;
    *(uint8_t*)0x7fff001fed83 = 0x1c;
    *(uint8_t*)0x7fff001fed82 = 0xb2;
    *(uint8_t*)0x7fff001fed81 = 0xb9;
    *(uint64_t*)0x7fff001fed80 = v3100;

    // 0x1812a074d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3170;

    // 0x1812a0815: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xd9;
    *(uint8_t*)0x7fff001fedfe = 0xb2;
    *(uint8_t*)0x7fff001fedfd = 0x7c;
    *(uint8_t*)0x7fff001fedfc = 0x46;
    *(uint8_t*)0x7fff001fedfb = 0x8e;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0x25;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1812a0825: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x71e80000;

    // 0x1812a0868: cmp r11, rax
    *(bytes<0>*)<sym> = t390;

    // 0x1812a086f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x22;
    *(uint8_t*)0x7fff001fedde = 0xa3;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0xaa;
    *(uint8_t*)0x7fff001feddb = 0x9a;
    *(uint8_t*)0x7fff001fedda = 0x84;
    *(uint8_t*)0x7fff001fedd9 = 0x64;
    *(uint64_t*)0x7fff001fedd8 = v3521;

    // 0x1812a0878: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t391;
    *(uint8_t*)0x7fff001fedb6 = t392;
    *(uint8_t*)0x7fff001fedb5 = t393;
    *(uint8_t*)0x7fff001fedb4 = t394;
    *(uint8_t*)0x7fff001fedb3 = t395;
    *(uint8_t*)0x7fff001fedb2 = t396;
    *(uint8_t*)0x7fff001fedb1 = t397;
    *(uint64_t*)0x7fff001fedb0 = v3534;

    // 0x1812a0884: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t398;
    *(uint8_t*)0x7fff001fed76 = t399;
    *(uint8_t*)0x7fff001fed75 = t400;
    *(uint8_t*)0x7fff001fed74 = t401;
    *(uint8_t*)0x7fff001fed73 = t402;
    *(uint8_t*)0x7fff001fed72 = t403;
    *(uint8_t*)0x7fff001fed71 = t404;
    *(uint64_t*)0x7fff001fed70 = v3547;

    // 0x1812a0893: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t405;
    *(uint8_t*)0x7fff001fed5e = t406;
    *(uint8_t*)0x7fff001fed5d = t407;
    *(uint8_t*)0x7fff001fed5c = t408;
    *(uint8_t*)0x7fff001fed5b = t409;
    *(uint8_t*)0x7fff001fed5a = t410;
    *(uint8_t*)0x7fff001fed59 = t411;
    *(uint64_t*)0x7fff001fed58 = v3560;

    // 0x1812a08b2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t412;
    *(uint8_t*)0x7fff001fee06 = t413;
    *(uint8_t*)0x7fff001fee05 = t414;
    *(uint8_t*)0x7fff001fee04 = t415;
    *(uint8_t*)0x7fff001fee03 = t416;
    *(uint8_t*)0x7fff001fee02 = t417;
    *(uint8_t*)0x7fff001fee01 = t418;
    *(uint64_t*)0x7fff001fee00 = v3577;

    // 0x1812a08be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v3590;

    // 0x1812a08ca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3603;

    // 0x1812a08d9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0xa1;
    *(uint8_t*)0x7fff001fed65 = 0xac;
    *(uint8_t*)0x7fff001fed64 = 0xd6;
    *(uint8_t*)0x7fff001fed63 = 0xcf;
    *(uint8_t*)0x7fff001fed62 = 0x2;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3616;

    // 0x1812a08f6: and eax, r14d
    *(bytes<0>*)<sym> = t426;

    // 0x1812a08fc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t427;
    *(uint8_t*)0x7fff001fed7e = t428;
    *(uint8_t*)0x7fff001fed7d = t429;
    *(uint8_t*)0x7fff001fed7c = t430;
    *(uint8_t*)0x7fff001fed7b = t431;
    *(uint8_t*)0x7fff001fed7a = t432;
    *(uint8_t*)0x7fff001fed79 = t433;
    *(uint64_t*)0x7fff001fed78 = v3638;

    // 0x1812a0932: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1812a0975: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8e;
    *(uint8_t*)0x7fff001fed9e = 0xca;
    *(uint8_t*)0x7fff001fed9d = 0x19;
    *(uint8_t*)0x7fff001fed9c = 0x98;
    *(uint8_t*)0x7fff001fed9b = 0x2b;
    *(uint8_t*)0x7fff001fed9a = 0x50;
    *(uint8_t*)0x7fff001fed99 = 0x22;
    *(uint64_t*)0x7fff001fed98 = v3780;

    // 0x1812a0989: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3631;

    // 0x1812a09c2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0xe6;
    *(uint8_t*)0x7fff001feda4 = 0x1d;
    *(uint8_t*)0x7fff001feda3 = 0x83;
    *(uint8_t*)0x7fff001feda2 = 0xe5;
    *(uint8_t*)0x7fff001feda1 = 0xce;
    *(uint64_t*)0x7fff001feda0 = v3873;

    // 0x1812a0a08: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x1f;
    *(uint8_t*)0x7fff001fedae = 0xfc;
    *(uint8_t*)0x7fff001fedad = 0xc;
    *(uint8_t*)0x7fff001fedac = 0x7e;
    *(uint8_t*)0x7fff001fedab = 0x7b;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0xd2;
    *(uint64_t*)0x7fff001feda8 = v3953;

    // 0x1812a0a1d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3988;

    // 0x1812a0aad: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t434;
    *(uint8_t*)0x7fff001fedbe = t435;
    *(uint8_t*)0x7fff001fedbd = t436;
    *(uint8_t*)0x7fff001fedbc = t437;
    *(uint8_t*)0x7fff001fedbb = t438;
    *(uint8_t*)0x7fff001fedba = t439;
    *(uint8_t*)0x7fff001fedb9 = t440;
    *(uint64_t*)0x7fff001fedb8 = v4144;

    // 0x1812a0af0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t441;
    *(uint8_t*)0x7fff001fedc6 = t442;
    *(uint8_t*)0x7fff001fedc5 = t443;
    *(uint8_t*)0x7fff001fedc4 = t444;
    *(uint8_t*)0x7fff001fedc3 = t445;
    *(uint8_t*)0x7fff001fedc2 = t446;
    *(uint8_t*)0x7fff001fedc1 = t447;
    *(uint64_t*)0x7fff001fedc0 = v4224;

    // 0x1812a0b2d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t448;
    *(uint8_t*)0x7fff001fedce = t449;
    *(uint8_t*)0x7fff001fedcd = t450;
    *(uint8_t*)0x7fff001fedcc = t451;
    *(uint8_t*)0x7fff001fedcb = t452;
    *(uint8_t*)0x7fff001fedca = t453;
    *(uint8_t*)0x7fff001fedc9 = t454;
    *(uint64_t*)0x7fff001fedc8 = v4302;

    // 0x1812a0b40: movzx ecx, cl
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x1812a0b43: and ecx, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x1812a0b48: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t458;
    *(uint8_t*)0x7fff001fedd6 = t459;
    *(uint8_t*)0x7fff001fedd5 = t460;
    *(uint8_t*)0x7fff001fedd4 = t461;
    *(uint8_t*)0x7fff001fedd3 = t462;
    *(uint8_t*)0x7fff001fedd2 = t463;
    *(uint8_t*)0x7fff001fedd1 = t464;
    *(uint64_t*)0x7fff001fedd0 = v4350;

    // 0x1812a0c5b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4676;

    // 0x1812a0ca1: mov word ptr [rcx + r15], r12w
    *(uint8_t*)0x180331141 = 0x0;
    *(uint8_t*)0x180331140 = 0x0;
    *(uint16_t*)0x180331140 = 0x0;

    // 0x1812a0cbd: cmp r8, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x1812a0cc8: movzx ecx, r10b
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1812a0ccc: and edx, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1812a0cd1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v4797;

    // 0x1812a0de6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5129;

    // 0x1812a0e34: cmp r11, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x1812a0e4b: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5244;

    // 0x1812a0e9e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t477;
    *(uint8_t*)0x7fff001fee06 = t478;
    *(uint8_t*)0x7fff001fee05 = t479;
    *(uint8_t*)0x7fff001fee04 = t480;
    *(uint8_t*)0x7fff001fee03 = t481;
    *(uint8_t*)0x7fff001fee02 = t482;
    *(uint8_t*)0x7fff001fee01 = t483;
    *(uint64_t*)0x7fff001fee00 = v5368;

    // 0x1812a0efd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x7f;
    *(uint8_t*)0x7fff001fee0e = 0xc0;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x9c;
    *(uint8_t*)0x7fff001fee0b = 0x2e;
    *(uint8_t*)0x7fff001fee0a = 0x16;
    *(uint8_t*)0x7fff001fee09 = 0x41;
    *(uint64_t*)0x7fff001fee08 = v5489;

    // 0x1812a0f21: and edx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1812a0f23: add edx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1812a0f25: lea ecx, [rbx + rax]
    *(bytes<0>*)<sym> = t486;

    // 0x1812a0f2b: sub ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1812a0f3b: and r9d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1812a0f44: mov edi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1812a0f46: and edi, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x1812a0f49: and r10d, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1812a0f4c: and ecx, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x1812a0f60: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t493;

    // 0x1812a0f64: and edx, r14d
    *(bytes<0>*)<sym> = t494;

    // 0x1812a0f6a: cmp edi, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x1812a0f74: cmp ecx, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x1812a0f7b: add eax, r11d
    *(bytes<0>*)<sym> = t497;

    // 0x1812a0f81: sub eax, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1812a0f84: sub eax, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x1812a0f9f: and edi, ebx
    *(bytes<0>*)<sym> = t500;

    // 0x1812a0fa1: and r10d, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x1812a0fa4: and r12d, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x1812a0fa7: mov dword ptr [rbp - 0x3c], r12d
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint32_t*)0x7fff001fedf4 = v5760;

    // 0x1812a0fb8: cmp edx, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x1812a0fd7: mov qword ptr [rdx + r13], r12
    *(uint8_t*)0x18033114f = 0x0;
    *(uint8_t*)0x18033114e = 0x0;
    *(uint8_t*)0x18033114d = 0x0;
    *(uint8_t*)0x18033114c = 0x0;
    *(uint8_t*)0x18033114b = 0x0;
    *(uint8_t*)0x18033114a = 0x0;
    *(uint8_t*)0x180331149 = 0x0;
    *(uint64_t*)0x180331148 = v5812;

    // 0x1812a0fdb: add r8d, r11d
    *(bytes<0>*)<sym> = t508;

    // 0x1812a0fe0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t509;

    // 0x1812a0fea: and edx, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1812a0fed: or edx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1812a0ff1: cmp dword ptr [rbp - 0x3c], r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1812a0ff9: add r9d, r15d
    *(bytes<0>*)<sym> = t513;

    // 0x1812a0ffc: neg r9d
    *(bytes<0>*)<sym> = t514;

    // 0x1812a1002: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t515;

    // 0x1812a100d: and r8d, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x1812a1010: or r8d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1812a1013: add r8d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1812a1016: add eax, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1812a1018: add eax, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1812a101a: sub eax, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x1812a10d4: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x1812a10fb: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xffffff40;

    // 0x1812a1105: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1812a11d1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t522;
    *(uint8_t*)0x7fff001fee46 = t523;
    *(uint8_t*)0x7fff001fee45 = t524;
    *(uint8_t*)0x7fff001fee44 = t525;
    *(uint8_t*)0x7fff001fee43 = t526;
    *(uint8_t*)0x7fff001fee42 = t527;
    *(uint8_t*)0x7fff001fee41 = t528;
    *(uint64_t*)0x7fff001fee40 = v6523;

    // 0x1812a11d5: mov qword ptr [r12 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v6103;

    // 0x1812a11da: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t536;
    *(uint8_t*)0x7fff001feec6 = t537;
    *(uint8_t*)0x7fff001feec5 = t538;
    *(uint8_t*)0x7fff001feec4 = t539;
    *(uint8_t*)0x7fff001feec3 = t540;
    *(uint8_t*)0x7fff001feec2 = t541;
    *(uint8_t*)0x7fff001feec1 = t542;
    *(uint64_t*)0x7fff001feec0 = v6427;

    // 0x1812a11e2: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t543;
    *(uint8_t*)0x7fff001feee6 = t544;
    *(uint8_t*)0x7fff001feee5 = t545;
    *(uint8_t*)0x7fff001feee4 = t546;
    *(uint8_t*)0x7fff001feee3 = t547;
    *(uint8_t*)0x7fff001feee2 = t548;
    *(uint8_t*)0x7fff001feee1 = t549;
    *(uint64_t*)0x7fff001feee0 = v6459;

    // 0x1812a11ee: and edx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1812a120c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6613;

    // 0x1812a1240: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6660;

    // 0x1812a1255: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6681;

    // 0x1803e743f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7444;

    // 0x1803e744c: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7451;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t551;
    *(uint8_t*)0x7fff001feff6 = t552;
    *(uint8_t*)0x7fff001feff5 = t553;
    *(uint8_t*)0x7fff001feff4 = t554;
    *(uint8_t*)0x7fff001feff3 = t555;
    *(uint8_t*)0x7fff001feff2 = t556;
    *(uint8_t*)0x7fff001feff1 = t557;
    *(uint64_t*)0x7fff001feff0 = v6905;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t558;
    *(uint8_t*)0x7fff001fefee = t559;
    *(uint8_t*)0x7fff001fefed = t560;
    *(uint8_t*)0x7fff001fefec = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v6909;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t565;
    *(uint8_t*)0x7fff001fefe6 = t566;
    *(uint8_t*)0x7fff001fefe5 = t567;
    *(uint8_t*)0x7fff001fefe4 = t568;
    *(uint8_t*)0x7fff001fefe3 = t569;
    *(uint8_t*)0x7fff001fefe2 = t570;
    *(uint8_t*)0x7fff001fefe1 = t571;
    *(uint64_t*)0x7fff001fefe0 = v6925;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t572;
    *(uint8_t*)0x7fff001fefde = t573;
    *(uint8_t*)0x7fff001fefdd = t574;
    *(uint8_t*)0x7fff001fefdc = t575;
    *(uint8_t*)0x7fff001fefdb = t576;
    *(uint8_t*)0x7fff001fefda = t577;
    *(uint8_t*)0x7fff001fefd9 = t578;
    *(uint64_t*)0x7fff001fefd8 = v6883;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t579;
    *(uint8_t*)0x7fff001fefd6 = t580;
    *(uint8_t*)0x7fff001fefd5 = t581;
    *(uint8_t*)0x7fff001fefd4 = t582;
    *(uint8_t*)0x7fff001fefd3 = t583;
    *(uint8_t*)0x7fff001fefd2 = t584;
    *(uint8_t*)0x7fff001fefd1 = t585;
    *(uint64_t*)0x7fff001fefd0 = v6917;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x1e766e413991d54a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t586;
    *(uint8_t*)0x6eb9c11800994f87 = t586;

    // 0x1e766e413991d54c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t587;
    *(uint8_t*)0x6eb9c11800994f87 = t587;

    // 0x1e766e413991d54e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t588;
    *(uint8_t*)0x6eb9c11800994f87 = t588;

    // 0x1e766e413991d550: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t589;
    *(uint8_t*)0x6eb9c11800994f87 = t589;

    // 0x1e766e413991d552: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t590;
    *(uint8_t*)0x6eb9c11800994f87 = t590;

    // 0x1e766e413991d554: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t591;
    *(uint8_t*)0x6eb9c11800994f87 = t591;

    // 0x1e766e413991d556: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t592;
    *(uint8_t*)0x6eb9c11800994f87 = t592;

    // 0x1e766e413991d558: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t593;
    *(uint8_t*)0x6eb9c11800994f87 = t593;

    // 0x1e766e413991d55a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t594;
    *(uint8_t*)0x6eb9c11800994f87 = t594;

    // 0x1e766e413991d55c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t595;
    *(uint8_t*)0x6eb9c11800994f87 = t595;

    // 0x1e766e413991d55e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t596;
    *(uint8_t*)0x6eb9c11800994f87 = t596;

    // 0x1e766e413991d560: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t597;
    *(uint8_t*)0x6eb9c11800994f87 = t597;

    // 0x1e766e413991d562: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t598;
    *(uint8_t*)0x6eb9c11800994f87 = t598;

    // 0x1e766e413991d564: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t599;
    *(uint8_t*)0x6eb9c11800994f87 = t599;

    // 0x1e766e413991d566: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t600;
    *(uint8_t*)0x6eb9c11800994f87 = t600;

    // 0x1e766e413991d568: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t601;
    *(uint8_t*)0x6eb9c11800994f87 = t601;

    // 0x1e766e413991d56a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t602;
    *(uint8_t*)0x6eb9c11800994f87 = t602;

    // 0x1e766e413991d56c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t603;
    *(uint8_t*)0x6eb9c11800994f87 = t603;

    // 0x1e766e413991d56e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t604;
    *(uint8_t*)0x6eb9c11800994f87 = t604;

    // 0x1e766e413991d570: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t605;
    *(uint8_t*)0x6eb9c11800994f87 = t605;

    // 0x1e766e413991d572: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t606;
    *(uint8_t*)0x6eb9c11800994f87 = t606;

    // 0x1e766e413991d574: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t607;
    *(uint8_t*)0x6eb9c11800994f87 = t607;

    // 0x1e766e413991d576: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t608;
    *(uint8_t*)0x6eb9c11800994f87 = t608;

    // 0x1e766e413991d578: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t609;
    *(uint8_t*)0x6eb9c11800994f87 = t609;

    // 0x1e766e413991d57a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t610;
    *(uint8_t*)0x6eb9c11800994f87 = t610;

    // 0x1e766e413991d57c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t611;
    *(uint8_t*)0x6eb9c11800994f87 = t611;

    // 0x1e766e413991d57e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t612;
    *(uint8_t*)0x6eb9c11800994f87 = t612;

    // 0x1e766e413991d580: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t613;
    *(uint8_t*)0x6eb9c11800994f87 = t613;

    // 0x1e766e413991d582: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t614;
    *(uint8_t*)0x6eb9c11800994f87 = t614;

    // 0x1e766e413991d584: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t615;
    *(uint8_t*)0x6eb9c11800994f87 = t615;

    // 0x1e766e413991d586: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t616;
    *(uint8_t*)0x6eb9c11800994f87 = t616;

    // 0x1e766e413991d588: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t617;
    *(uint8_t*)0x6eb9c11800994f87 = t617;

    // 0x1e766e413991d58a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t618;
    *(uint8_t*)0x6eb9c11800994f87 = t618;

    // 0x1e766e413991d58c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t619;
    *(uint8_t*)0x6eb9c11800994f87 = t619;

    // 0x1e766e413991d58e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t620;
    *(uint8_t*)0x6eb9c11800994f87 = t620;

    // 0x1e766e413991d590: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t621;
    *(uint8_t*)0x6eb9c11800994f87 = t621;

    // 0x1e766e413991d592: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t622;
    *(uint8_t*)0x6eb9c11800994f87 = t622;

    // 0x1e766e413991d594: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t623;
    *(uint8_t*)0x6eb9c11800994f87 = t623;

    // 0x1e766e413991d596: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t624;
    *(uint8_t*)0x6eb9c11800994f87 = t624;

    // 0x1e766e413991d598: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t625;
    *(uint8_t*)0x6eb9c11800994f87 = t625;

    // 0x1e766e413991d59a: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t626;
    *(uint8_t*)0x6eb9c11800994f87 = t626;

    // 0x1e766e413991d59c: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t627;
    *(uint8_t*)0x6eb9c11800994f87 = t627;

    // 0x1e766e413991d59e: add byte ptr [rax], al
    *(uint8_t*)0x6eb9c11800994f87 = t628;
    *(uint8_t*)0x6eb9c11800994f87 = t628;
```
