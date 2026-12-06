# Devirtualized pseudocode — chain bdll_1803956f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803956f2` |
| seed | `0xd3ba58fcbf6932cb` |
| insns_emulated | `1013` |
| expected_insns | `921` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 1119 |
| stmts after lifting | 2024 |
| constant-only writes before fold | 1086 |
| constant-only writes after fold  | 1086 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2820)
    t2 = (v3301 - v2992)
    t3 = (v2822 - v3820)
    t4 = (v3822 - v3838)
    t5 = (v3853 + v3845)
    t6 = (v3838 + v3820)
    t7 = (v3867 + v3863)
    t8 = (v3898 ^ v3894)
    t9 = (v3900 * v3894)
   t10 = (v3911 >> 0x3c)
   t11 = (v3920 >> 0x20)
   t12 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
   t13 = (v3938 ^ v3936)
   t14 = (v3940 * v3936)
   t15 = (v3951 >> 0x3c)
   t16 = (v3960 >> 0x20)
   t17 = (v3962 >> (zext<64>(extract<7:0>(v3953)) & 0x3f))
   t18 = (v3929 ^ v3907)
   t19 = (v3976 * v3894)
   t20 = (v3969 ^ v3947)
   t21 = (v3987 * v3936)
   t22 = (v3994 ^ v3983)
   t23 = (v4005 ^ v3998)
   t24 = (v4016 ^ v4014)
   t25 = (v4018 * v4014)
   t26 = (v4029 >> 0x3c)
   t27 = (v4038 >> 0x20)
   t28 = (v4040 >> (zext<64>(extract<7:0>(v4031)) & 0x3f))
   t29 = (v4047 ^ v4025)
   t30 = (v4054 * v4014)
   t31 = (v4061 ^ v3983)
   t32 = (v4072 ^ v4065)
   t33 = (v4074 | v4007)
   t34 = concat(0x0, ((v4093 == 1) ? 0x1 : 0x0))
   t35 = (v4099 ^ v4097)
   t36 = (v4103 * v4097)
   t37 = (v4114 >> 0x3c)
   t38 = (v4123 >> 0x20)
   t39 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t40 = (v4132 ^ v4110)
   t41 = (v4139 * v4097)
   t42 = (v4146 ^ v3983)
   t43 = concat(0x0, ((v4172 == 1) ? 0x1 : 0x0))
   t44 = (v4193 ^ v4191)
   t45 = (v4195 * v4191)
   t46 = (v4206 >> 0x3c)
   t47 = (v4215 >> 0x20)
   t48 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t49 = zext<?>(v4231)
   t50 = (v4224 ^ v4202)
   t51 = (v4243 * v4191)
   t52 = (v4250 ^ v3983)
   t53 = (v4261 + v4254)
   t54 = (v4478 - v4460)
   t55 = (v4480 + v4488)
   t56 = (v4490 * v4232)
   t57 = (v4460 + v4520)
   t58 = (v4488 - v4535)
   t59 = (v4241 + v4554)
   t60 = (v4263 * v4232)
   t61 = (v4633 - v4592)
   t62 = (v4813 - v4820)
   t63 = (v4836 + v4828)
   t64 = (v4858 * v2966)
   t65 = (v4866 ^ v4864)
   t66 = (v4868 * v4864)
   t67 = (v4879 >> 0x3c)
   t68 = (v4888 >> 0x20)
   t69 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
   t70 = (v4906 ^ v4904)
   t71 = (v4908 * v4904)
   t72 = (v4919 >> 0x3c)
   t73 = (v4928 >> 0x20)
   t74 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
   t75 = (v4897 ^ v4875)
   t76 = (v4944 * v4864)
   t77 = (v4937 ^ v4915)
   t78 = (v4955 * v4904)
   t79 = (v4962 ^ v4951)
   t80 = (v4973 ^ v4966)
   t81 = (v4984 ^ v4982)
   t82 = (v4986 * v4982)
   t83 = (v4997 >> 0x3c)
   t84 = (v5006 >> 0x20)
   t85 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t86 = (v5015 ^ v4993)
   t87 = (v5022 * v4982)
   t88 = (v5029 ^ v4951)
   t89 = (v5040 ^ v5033)
   t90 = (v5051 ^ v5049)
   t91 = (v5053 * v5049)
   t92 = (v5064 >> 0x3c)
   t93 = (v5073 >> 0x20)
   t94 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
   t95 = (v5042 | v4975)
   t96 = (v5082 ^ v5060)
   t97 = (v5096 * v5049)
   t98 = (v5103 ^ v4951)
   t99 = (v5114 ^ v5107)
  t100 = (v5145 - v4850)
  t101 = (v5116 | v5089)
  t102 = concat(0x0, ((v5177 == 1) ? 0x1 : 0x0))
  t103 = (v5205 ^ v5203)
  t104 = (v5207 * v5203)
  t105 = (v5218 >> 0x3c)
  t106 = (v5227 >> 0x20)
  t107 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t108 = (v5236 ^ v5214)
  t109 = (v5243 * v5203)
  t110 = (v5250 ^ v4951)
  t111 = (v5254 - v4850)
  t112 = (v5277 + v5269)
  t113 = (v5291 ^ v5287)
  t114 = (v5293 * v5287)
  t115 = (v5304 >> 0x3c)
  t116 = (v5313 >> 0x20)
  t117 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t118 = (v5322 ^ v5300)
  t119 = (v5338 ^ v5336)
  t120 = (v5340 * v5336)
  t121 = (v5351 >> 0x3c)
  t122 = (v5360 >> 0x20)
  t123 = (v5362 >> (zext<64>(extract<7:0>(v5353)) & 0x3f))
  t124 = (v5329 * v5287)
  t125 = (v5369 ^ v5347)
  t126 = (v5380 * v5336)
  t127 = (v5414 - v5406)
  t128 = (v5376 ^ v5387)
  t129 = (v5464 ^ v5462)
  t130 = (v5466 * v5462)
  t131 = (v5477 >> 0x3c)
  t132 = (v5486 >> 0x20)
  t133 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
  t134 = (v5495 ^ v5473)
  t135 = (v5502 * v5462)
  t136 = (v5509 ^ v5387)
  t137 = (v5536 ^ v5534)
  t138 = (v5538 * v5534)
  t139 = (v5549 >> 0x3c)
  t140 = (v5558 >> 0x20)
  t141 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
  t142 = (v5567 ^ v5545)
  t143 = (v5574 * v5534)
  t144 = (v5581 ^ v5387)
  t145 = concat(0xbb3467a049d6d, ((v5600 == 1) ? 0x1 : 0x0))
  t146 = (v5616 ^ v5614)
  t147 = (v5618 * v5614)
  t148 = (v5629 >> 0x3c)
  t149 = (v5638 >> 0x20)
  t150 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t151 = (v5647 ^ v5625)
  t152 = (v5654 * v5614)
  t153 = (v5661 ^ v5387)
  t154 = (v5665 - v4850)
  t155 = (v5715 + v5707)
  t156 = (v5406 + v2792)
  t157 = (v5741 + v5733)
  t158 = concat(extract<63:8>(v5631), ((v5528 == 1) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v5631), (((v5528 == 1) ? 0x1 : 0x0) & ((v5456 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v5631), ((((v5528 == 1) ? 0x1 : 0x0) & ((v5456 == 1) ? 0x1 : 0x0)) & ((v5600 == 1) ? 0x1 : 0x0)))
  t161 = zext<?>(v5768)
  t162 = (v5805 - v5289)
  t163 = (v5815 * v5807)
  t164 = (v5817 + v5289)
  t165 = (v5606 - v5821)
  t166 = (v5807 - v5843)
  t167 = -(v5843)
  t168 = (v5876 - v5289)
  t169 = (v5878 + v5869)
  t170 = (v5910 + v5902)
  t171 = (v6052 * v6054)
  t172 = (v6054 - v6060)
  t173 = zext<?>(v6112)
  t174 = (v6120 * v6062)
  t175 = (v6056 - v6060)
  t176 = (v6153 - v6129)
  t177 = (v6181 + v6173)
  t178 = (v6062 - v6173)
  t179 = -(v6173)
  t180 = (v6266 * v6110)
  t181 = (v6276 - v6272)
  t182 = -(v6300)
  t183 = (v4860 - v6300)
  t184 = (v6258 - v6300)
  t185 = -(v6430)
  t186 = (v6508 - v6501)
  t187 = (v6518 + v6510)
  t188 = (v6530 + v6581)
  t189 = (v6622 - v6614)
  t190 = (v6632 * v3009)
  t191 = (v6634 + v6638)
  t192 = (v6638 + v6656)
  t193 = (v6774 + v6766)
  t194 = concat(0x376bac94e08a0f, ((v5528 == 1) ? 0x1 : 0x0))
  t195 = concat(0x376bac94e08a0f, (((v5528 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x376bac94e08a0f, ((((v5528 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0)) & ((v5456 == 1) ? 0x1 : 0x0)))
  t197 = zext<?>(v7085)
  t198 = (v7212 + v5665)
  t199 = (v7241 * v7243)
  t200 = (v7249 * v7243)
  t201 = (v7255 + v7251)
  t202 = (v7277 + v7269)
  t203 = (v7299 + v7291)
  t204 = (v7321 + v7313)
  t205 = (v7343 + v7335)
  t206 = (v7365 + v7357)
  t207 = (v7245 + v2818)
  t208 = (v7435 + v7427)
  t209 = (v7437 + v5784)
  t210 = (v7599 * v7597)
  t211 = (v7605 >> 0x20)
  t212 = (v7614 >> 0x3c)
  t213 = (v7607 >> (zext<64>(extract<7:0>(v7616)) & 0x3f))
  t214 = (v7623 ^ v7601)
  t215 = (v7630 * v7597)
  t216 = (v7637 ^ v7595)
  t217 = (v7648 * v7641)
  t218 = (v7654 ^ v7650)
  t219 = (v7641 * v7671)
  t220 = (v7677 ^ v7673)
  t221 = (v7696 * v7593)
  t222 = extract<127:64>((zext<?>(v7696) * zext<?>(v7593)))
  t223 = extract<63:0>(bvudiv(concat(v7699, v7698), zext<?>(v7485)))
  t224 = extract<63:0>(bvurem(concat(v7699, v7698), zext<?>(v7485)))
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2056)
  t240 = extract<55:48>(v2056)
  t241 = extract<47:40>(v2056)
  t242 = extract<39:32>(v2056)
  t243 = extract<31:24>(v2056)
  t244 = extract<23:16>(v2056)
  t245 = extract<15:8>(v2056)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2055)
  t261 = extract<55:48>(v2055)
  t262 = extract<47:40>(v2055)
  t263 = extract<39:32>(v2055)
  t264 = extract<31:24>(v2055)
  t265 = extract<23:16>(v2055)
  t266 = extract<15:8>(v2055)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2247)
  t282 = extract<55:48>(v2247)
  t283 = extract<47:40>(v2247)
  t284 = extract<39:32>(v2247)
  t285 = extract<31:24>(v2247)
  t286 = extract<23:16>(v2247)
  t287 = extract<15:8>(v2247)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2805)
  t310 = extract<55:48>(v2805)
  t311 = extract<47:40>(v2805)
  t312 = extract<39:32>(v2805)
  t313 = extract<31:24>(v2805)
  t314 = extract<23:16>(v2805)
  t315 = extract<15:8>(v2805)
  t316 = extract<63:56>(v2953)
  t317 = extract<55:48>(v2953)
  t318 = extract<47:40>(v2953)
  t319 = extract<39:32>(v2953)
  t320 = extract<31:24>(v2953)
  t321 = extract<23:16>(v2953)
  t322 = extract<15:8>(v2953)
  t323 = extract<63:56>(v2966)
  t324 = extract<55:48>(v2966)
  t325 = extract<47:40>(v2966)
  t326 = extract<39:32>(v2966)
  t327 = extract<31:24>(v2966)
  t328 = extract<23:16>(v2966)
  t329 = extract<15:8>(v2966)
  t330 = extract<63:56>(v2994)
  t331 = extract<55:48>(v2994)
  t332 = extract<47:40>(v2994)
  t333 = extract<39:32>(v2994)
  t334 = extract<31:24>(v2994)
  t335 = extract<23:16>(v2994)
  t336 = extract<15:8>(v2994)
  t337 = extract<63:56>(v3009)
  t338 = extract<55:48>(v3009)
  t339 = extract<47:40>(v3009)
  t340 = extract<39:32>(v3009)
  t341 = extract<31:24>(v3009)
  t342 = extract<23:16>(v3009)
  t343 = extract<15:8>(v3009)
  t344 = extract<63:56>(v3035)
  t345 = extract<55:48>(v3035)
  t346 = extract<47:40>(v3035)
  t347 = extract<39:32>(v3035)
  t348 = extract<31:24>(v3035)
  t349 = extract<23:16>(v3035)
  t350 = extract<15:8>(v3035)
  t351 = extract<63:56>(v3061)
  t352 = extract<55:48>(v3061)
  t353 = extract<47:40>(v3061)
  t354 = extract<39:32>(v3061)
  t355 = extract<31:24>(v3061)
  t356 = extract<23:16>(v3061)
  t357 = extract<15:8>(v3061)
  t358 = extract<63:56>(v3875)
  t359 = extract<55:48>(v3875)
  t360 = extract<47:40>(v3875)
  t361 = extract<39:32>(v3875)
  t362 = extract<31:24>(v3875)
  t363 = extract<23:16>(v3875)
  t364 = extract<15:8>(v3875)
  t365 = (v4150 - v4157)
  t366 = (extract<31:0>(v4189) & extract<31:0>(v4095))
  t367 = extract<63:56>(v4490)
  t368 = extract<55:48>(v4490)
  t369 = extract<47:40>(v4490)
  t370 = extract<39:32>(v4490)
  t371 = extract<31:24>(v4490)
  t372 = extract<23:16>(v4490)
  t373 = extract<15:8>(v4490)
  t374 = extract<63:56>(v4232)
  t375 = extract<55:48>(v4232)
  t376 = extract<47:40>(v4232)
  t377 = extract<39:32>(v4232)
  t378 = extract<31:24>(v4231)
  t379 = extract<23:16>(v4231)
  t380 = extract<15:8>(v4231)
  t381 = extract<63:56>(v4520)
  t382 = extract<55:48>(v4520)
  t383 = extract<47:40>(v4520)
  t384 = extract<39:32>(v4520)
  t385 = extract<31:24>(v4520)
  t386 = extract<23:16>(v4520)
  t387 = extract<15:8>(v4520)
  t388 = extract<63:56>(v4535)
  t389 = extract<55:48>(v4535)
  t390 = extract<47:40>(v4535)
  t391 = extract<39:32>(v4535)
  t392 = extract<31:24>(v4535)
  t393 = extract<23:16>(v4535)
  t394 = extract<15:8>(v4535)
  t395 = extract<63:56>(v4554)
  t396 = extract<55:48>(v4554)
  t397 = extract<47:40>(v4554)
  t398 = extract<39:32>(v4554)
  t399 = extract<31:24>(v4554)
  t400 = extract<23:16>(v4554)
  t401 = extract<15:8>(v4554)
  t402 = extract<63:56>(v4573)
  t403 = extract<55:48>(v4573)
  t404 = extract<47:40>(v4573)
  t405 = extract<39:32>(v4573)
  t406 = extract<31:24>(v4573)
  t407 = extract<23:16>(v4573)
  t408 = extract<15:8>(v4573)
  t409 = (v5441 - v5448)
  t410 = (v5513 - v5520)
  t411 = (v5585 - v5592)
  t412 = ((v5600 == 1) ? 0x1 : 0x0)
  t413 = extract<63:56>(v5665)
  t414 = extract<55:48>(v5665)
  t415 = extract<47:40>(v5665)
  t416 = extract<39:32>(v5665)
  t417 = extract<31:24>(v5665)
  t418 = extract<23:16>(v5665)
  t419 = extract<15:8>(v5665)
  t420 = ((((v5528 == 1) ? 0x1 : 0x0) & ((v5456 == 1) ? 0x1 : 0x0)) & ((v5600 == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v5767)
  t422 = extract<63:56>(v5784)
  t423 = extract<55:48>(v5784)
  t424 = extract<47:40>(v5784)
  t425 = extract<39:32>(v5784)
  t426 = extract<31:24>(v5784)
  t427 = extract<23:16>(v5784)
  t428 = extract<15:8>(v5784)
  t429 = extract<63:56>(v5792)
  t430 = extract<55:48>(v5792)
  t431 = extract<47:40>(v5792)
  t432 = extract<39:32>(v5792)
  t433 = extract<31:24>(v5792)
  t434 = extract<23:16>(v5792)
  t435 = extract<15:8>(v5792)
  t436 = extract<63:56>(v6020)
  t437 = extract<55:48>(v6020)
  t438 = extract<47:40>(v6020)
  t439 = extract<39:32>(v6020)
  t440 = extract<31:24>(v6020)
  t441 = extract<23:16>(v6020)
  t442 = extract<15:8>(v6020)
  t443 = (0x1 & v4231)
  t444 = extract<63:56>(v6233)
  t445 = extract<55:48>(v6233)
  t446 = extract<47:40>(v6233)
  t447 = extract<39:32>(v6233)
  t448 = extract<31:24>(v6233)
  t449 = extract<23:16>(v6233)
  t450 = extract<15:8>(v6233)
  t451 = extract<63:56>(v6480)
  t452 = extract<55:48>(v6480)
  t453 = extract<47:40>(v6480)
  t454 = extract<39:32>(v6480)
  t455 = extract<31:24>(v6480)
  t456 = extract<23:16>(v6480)
  t457 = extract<15:8>(v6480)
  t458 = extract<63:56>(v6585)
  t459 = extract<55:48>(v6585)
  t460 = extract<47:40>(v6585)
  t461 = extract<39:32>(v6585)
  t462 = extract<31:24>(v6585)
  t463 = extract<23:16>(v6585)
  t464 = extract<15:8>(v6585)
  t465 = extract<63:56>(v6788)
  t466 = extract<55:48>(v6788)
  t467 = extract<47:40>(v6788)
  t468 = extract<39:32>(v6788)
  t469 = extract<31:24>(v6788)
  t470 = extract<23:16>(v6788)
  t471 = extract<15:8>(v6788)
  t472 = ((((v5528 == 1) ? 0x1 : 0x0) & ((v5600 == 1) ? 0x1 : 0x0)) & ((v5456 == 1) ? 0x1 : 0x0))
  t473 = zext<?>(v7084)
  t474 = extract<63:56>(v7220)
  t475 = extract<55:48>(v7220)
  t476 = extract<47:40>(v7220)
  t477 = extract<39:32>(v7220)
  t478 = extract<31:24>(v7220)
  t479 = extract<23:16>(v7220)
  t480 = extract<15:8>(v7220)
  t481 = extract<63:56>(v7521)
  t482 = extract<55:48>(v7521)
  t483 = extract<47:40>(v7521)
  t484 = extract<39:32>(v7521)
  t485 = extract<31:24>(v7521)
  t486 = extract<23:16>(v7521)
  t487 = extract<15:8>(v7521)
  t488 = extract<63:56>(v7479)
  t489 = extract<55:48>(v7479)
  t490 = extract<47:40>(v7479)
  t491 = extract<39:32>(v7479)
  t492 = extract<31:24>(v7479)
  t493 = extract<23:16>(v7479)
  t494 = extract<15:8>(v7479)
  t495 = extract<63:56>(v7513)
  t496 = extract<55:48>(v7513)
  t497 = extract<47:40>(v7513)
  t498 = extract<39:32>(v7513)
  t499 = extract<31:24>(v7513)
  t500 = extract<23:16>(v7513)
  t501 = extract<15:8>(v7513)
  t502 = (v7507 & v7656)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18147cd6b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f06c9b: mov rbp, rsp
    rbp = v2770;

    // 0x180f06ca5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f06cb0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f06cb9: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x180f06cbe: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f06ccd: mov r9, rcx
    r9 = v2822;

    // 0x180f06cd0: sub r9, rax
    r9 = t1;

    // 0x180f06cd3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180f06d08: mov r8, rdi
    r8 = v2883;

    // 0x180f06d3d: or rdi, r8
    rdi = v2929;

    // 0x180f06d40: imul r9, rdi
    r9 = v2826;

    // 0x180f06d44: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180f06d4d: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180f06d6b: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180f06d73: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180f06d7f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180f06d87: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180f06da5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180f06db4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180f06dc3: mov r11, qword ptr [r12 + 0x178]
    r11 = v2057;

    // 0x180f06dfc: mov r11, rax
    r11 = v3100;

    // 0x180f06e13: mov r14, r11
    r14 = v3148;

    // 0x180f06e1a: or r9, r14
    r9 = v3104;

    // 0x180f06e1d: mov r14, rax
    r14 = v3100;

    // 0x180f06e4a: or r11, r9
    r11 = v3207;

    // 0x180f06e6a: mov r9, rcx
    r9 = v2822;

    // 0x180f06e70: imul r9, rdi
    r9 = v3259;

    // 0x180f06e92: mov r9, rcx
    r9 = v2822;

    // 0x180f06e95: sub r9, r8
    r9 = t2;

    // 0x180f06e98: imul r9, rdi
    r9 = v3303;

    // 0x180f06ead: mov r8, rcx
    r8 = v2822;

    // 0x180f06eb3: mov r11, r8
    r11 = v3337;

    // 0x180f06ec6: imul rbx, rdi
    rbx = v3357;

    // 0x180f06f29: mov rdx, r13
    rdx = v2915;

    // 0x180f06f30: add r11, r9
    r11 = v3430;

    // 0x180f06f5e: mov rax, qword ptr [rbp - 0x10]
    rax = v2883;

    // 0x180f06f8a: sub rsi, r9
    rsi = v3560;

    // 0x180f06f9a: add r9, rbx
    r9 = v3497;

    // 0x180f06fa1: add r9, r11
    r9 = v3586;

    // 0x180f06fb1: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3048;

    // 0x180f06fb8: sub rsi, r13
    rsi = v3608;

    // 0x180f06fd0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2979;

    // 0x180f06fd7: sub rsi, r13
    rsi = v3650;

    // 0x180f06fda: sub rsi, r11
    rsi = v3652;

    // 0x180f06fe1: add rsi, r11
    rsi = v3646;

    // 0x180f06ff3: add rsi, r11
    rsi = v3680;

    // 0x180f07035: sub r8, r9
    r8 = v3766;

    // 0x180f07048: add rsi, r9
    rsi = v3792;

    // 0x180f0704f: add rsi, r11
    rsi = v3800;

    // 0x180f07052: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3061;

    // 0x180f07056: sub rcx, rdx
    rcx = t3;

    // 0x180f07059: mov r8, rdi
    r8 = v2942;

    // 0x180f0705c: imul r8, rcx
    r8 = v3822;

    // 0x180f0706d: sub rcx, rax
    rcx = t4;

    // 0x180f0707a: add r9, rcx
    r9 = t5;

    // 0x180f0707d: imul r9, rdi
    r9 = v3855;

    // 0x180f07081: add rax, rdx
    rax = t6;

    // 0x180f07084: add rax, r9
    rax = t7;

    // 0x180f07095: mov r15, qword ptr [rbp - 0x50]
    r15 = v2994;

    // 0x180f07099: mov r11, r15
    r11 = v3896;

    // 0x180f0709c: xor r11, r9
    r11 = t8;

    // 0x180f0709f: imul r11, r9
    r11 = t9;

    // 0x180f070a3: mov rcx, r11
    rcx = v3907;

    // 0x180f070a6: shr rcx, 0x3c
    rcx = t10;

    // 0x180f070aa: mov rdi, r11
    rdi = v3907;

    // 0x180f070ad: shr rdi, 0x20
    rdi = t11;

    // 0x180f070b1: shr rdi, cl
    rdi = t12;

    // 0x180f070be: mov r14, r15
    r14 = v3896;

    // 0x180f070c1: xor r14, rbx
    r14 = t13;

    // 0x180f070c4: imul r14, rbx
    r14 = t14;

    // 0x180f070c8: mov rcx, r14
    rcx = v3947;

    // 0x180f070cb: shr rcx, 0x3c
    rcx = t15;

    // 0x180f070cf: mov r13, r14
    r13 = v3947;

    // 0x180f070d2: shr r13, 0x20
    r13 = t16;

    // 0x180f070d6: shr r13, cl
    r13 = t17;

    // 0x180f070d9: xor rdi, r11
    rdi = t18;

    // 0x180f070dc: imul rdi, r9
    rdi = t19;

    // 0x180f070e0: xor r13, r14
    r13 = t20;

    // 0x180f070e3: imul r13, rbx
    r13 = t21;

    // 0x180f070e7: xor r13, rdi
    r13 = t22;

    // 0x180f070f4: xor r9, r13
    r9 = t23;

    // 0x180f07101: mov rbx, r15
    rbx = v3896;

    // 0x180f07104: xor rbx, r11
    rbx = t24;

    // 0x180f07107: imul rbx, r11
    rbx = t25;

    // 0x180f0710b: mov rcx, rbx
    rcx = v4025;

    // 0x180f0710e: shr rcx, 0x3c
    rcx = t26;

    // 0x180f07112: mov r14, rbx
    r14 = v4025;

    // 0x180f07115: shr r14, 0x20
    r14 = t27;

    // 0x180f07119: shr r14, cl
    r14 = t28;

    // 0x180f0711c: xor r14, rbx
    r14 = t29;

    // 0x180f0711f: imul r14, r11
    r14 = t30;

    // 0x180f07123: xor r14, rdi
    r14 = t31;

    // 0x180f07130: xor rcx, r14
    rcx = t32;

    // 0x180f07135: or rcx, r9
    rcx = t33;

    // 0x180f07138: sete bl
    rbx = t34;

    // 0x180f07145: mov r11, r15
    r11 = v3896;

    // 0x180f07148: mov rdx, r15
    rdx = v3896;

    // 0x180f0714b: xor r11, r9
    r11 = t35;

    // 0x180f0714e: imul r11, r9
    r11 = t36;

    // 0x180f07152: mov rcx, r11
    rcx = v4110;

    // 0x180f07155: shr rcx, 0x3c
    rcx = t37;

    // 0x180f07159: mov r14, r11
    r14 = v4110;

    // 0x180f0715c: shr r14, 0x20
    r14 = t38;

    // 0x180f07160: shr r14, cl
    r14 = t39;

    // 0x180f07163: xor r14, r11
    r14 = t40;

    // 0x180f07166: imul r14, r9
    r14 = t41;

    // 0x180f0716a: xor r14, rdi
    r14 = t42;

    // 0x180f07191: sete r15b
    r15 = t43;

    // 0x180f0719f: mov r9, rdx
    r9 = v4101;

    // 0x180f071a2: xor r9, rsi
    r9 = t44;

    // 0x180f071a5: imul r9, rsi
    r9 = t45;

    // 0x180f071a9: mov rcx, r9
    rcx = v4202;

    // 0x180f071ac: shr rcx, 0x3c
    rcx = t46;

    // 0x180f071b0: mov r11, r9
    r11 = v4202;

    // 0x180f071b3: shr r11, 0x20
    r11 = t47;

    // 0x180f071b7: shr r11, cl
    r11 = t48;

    // 0x180f071ba: and r15d, ebx
    r15 = t49;

    // 0x180f071bd: mov rax, qword ptr [rbp - 0x18]
    rax = v3061;

    // 0x180f071c1: mov rbx, qword ptr [r8 + rax]
    rbx = v3396;

    // 0x180f071c5: xor r11, r9
    r11 = t50;

    // 0x180f071c8: imul r11, rsi
    r11 = t51;

    // 0x180f071cc: xor r11, rdi
    r11 = t52;

    // 0x180f071d9: add rdx, r11
    rdx = t53;

    // 0x180f071e6: mov r14, qword ptr [rbp - 0x28]
    r14 = v3100;

    // 0x180f071ea: mov r8, r14
    r8 = v4273;

    // 0x180f071ed: xor r8, rdi
    r8 = v4271;

    // 0x180f071f4: mov rcx, r8
    rcx = v4284;

    // 0x180f071fb: mov rsi, r8
    rsi = v4284;

    // 0x180f07212: mov r11, r14
    r11 = v4273;

    // 0x180f07215: xor r11, r9
    r11 = v4320;

    // 0x180f0721c: mov rcx, r11
    rcx = v4331;

    // 0x180f07223: mov r8, r11
    r8 = v4331;

    // 0x180f07245: mov r9, r14
    r9 = v4273;

    // 0x180f07248: xor r9, rdi
    r9 = v4382;

    // 0x180f0724f: mov rcx, r9
    rcx = v4393;

    // 0x180f07256: mov r11, r9
    r11 = v4393;

    // 0x180f07298: mov rax, qword ptr [rbp - 0xb0]
    rax = v3009;

    // 0x180f0729f: sub rax, r9
    rax = t54;

    // 0x180f072ac: add rax, rdi
    rax = t55;

    // 0x180f072ba: imul rax, r15
    rax = t56;

    // 0x180f072c5: add r9, rax
    r9 = t57;

    // 0x180f072cf: sub rdi, r9
    rdi = t58;

    // 0x180f072d9: add rbx, rdi
    rbx = t59;

    // 0x180f072e3: imul rdx, r15
    rdx = t60;

    // 0x180f072f2: mov rbx, r10
    rbx = v2834;

    // 0x180f072f5: mov r10, qword ptr [rbp - 0x20]
    r10 = v3464;

    // 0x180f0730a: sub rdi, rdx
    rdi = t61;

    // 0x180f07322: mov r11, r14
    r11 = v4273;

    // 0x180f07325: xor r11, r9
    r11 = v4656;

    // 0x180f0732c: mov rcx, r11
    rcx = v4667;

    // 0x180f07333: mov r13, r11
    r13 = v4667;

    // 0x180f07344: mov rax, r10
    rax = v4613;

    // 0x180f07361: mov r10, r8
    r10 = v4740;

    // 0x180f07372: xor r14, r9
    r14 = v4746;

    // 0x180f07379: mov rcx, r14
    rcx = v4755;

    // 0x180f07380: mov r11, r14
    r11 = v4755;

    // 0x180f0739b: add rdi, rdx
    rdi = v4592;

    // 0x180f0739e: sub r11, rdi
    r11 = t62;

    // 0x180f073ab: add r12, r11
    r12 = t63;

    // 0x180f073b2: add r12, rdi
    r12 = v4820;

    // 0x180f073bf: imul r10, qword ptr [rbp - 0x98]
    r10 = t64;

    // 0x180f073d1: mov rsi, r10
    rsi = v4860;

    // 0x180f073d4: xor rsi, rdx
    rsi = t65;

    // 0x180f073d7: imul rsi, rdx
    rsi = t66;

    // 0x180f073db: mov rcx, rsi
    rcx = v4875;

    // 0x180f073de: shr rcx, 0x3c
    rcx = t67;

    // 0x180f073e2: mov rax, rsi
    rax = v4875;

    // 0x180f073e5: shr rax, 0x20
    rax = t68;

    // 0x180f073e9: shr rax, cl
    rax = t69;

    // 0x180f073f6: mov r9, r10
    r9 = v4860;

    // 0x180f073f9: xor r9, r8
    r9 = t70;

    // 0x180f073fc: imul r9, r8
    r9 = t71;

    // 0x180f07400: mov rcx, r9
    rcx = v4915;

    // 0x180f07403: shr rcx, 0x3c
    rcx = t72;

    // 0x180f07407: mov r11, r9
    r11 = v4915;

    // 0x180f0740a: shr r11, 0x20
    r11 = t73;

    // 0x180f0740e: shr r11, cl
    r11 = t74;

    // 0x180f07411: xor rax, rsi
    rax = t75;

    // 0x180f07414: imul rax, rdx
    rax = t76;

    // 0x180f07418: xor r11, r9
    r11 = t77;

    // 0x180f0741b: imul r11, r8
    r11 = t78;

    // 0x180f0741f: xor r11, rax
    r11 = t79;

    // 0x180f0742c: xor rdx, r11
    rdx = t80;

    // 0x180f07439: mov r8, r10
    r8 = v4860;

    // 0x180f0743c: xor r8, rsi
    r8 = t81;

    // 0x180f0743f: imul r8, rsi
    r8 = t82;

    // 0x180f07443: mov rcx, r8
    rcx = v4993;

    // 0x180f07446: shr rcx, 0x3c
    rcx = t83;

    // 0x180f0744a: mov r9, r8
    r9 = v4993;

    // 0x180f0744d: shr r9, 0x20
    r9 = t84;

    // 0x180f07451: shr r9, cl
    r9 = t85;

    // 0x180f07454: xor r9, r8
    r9 = t86;

    // 0x180f07457: imul r9, rsi
    r9 = t87;

    // 0x180f0745b: xor r9, rax
    r9 = t88;

    // 0x180f07468: xor rsi, r9
    rsi = t89;

    // 0x180f07475: mov r9, r10
    r9 = v4860;

    // 0x180f07478: xor r9, r8
    r9 = t90;

    // 0x180f0747b: imul r9, r8
    r9 = t91;

    // 0x180f0747f: mov rcx, r9
    rcx = v5060;

    // 0x180f07482: shr rcx, 0x3c
    rcx = t92;

    // 0x180f07486: mov r11, r9
    r11 = v5060;

    // 0x180f07489: shr r11, 0x20
    r11 = t93;

    // 0x180f0748d: shr r11, cl
    r11 = t94;

    // 0x180f07490: or rsi, rdx
    rsi = t95;

    // 0x180f07493: xor r11, r9
    r11 = t96;

    // 0x180f07496: imul r11, r8
    r11 = t97;

    // 0x180f0749a: xor r11, rax
    r11 = t98;

    // 0x180f074a7: xor rcx, r11
    rcx = t99;

    // 0x180f074aa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2883;

    // 0x180f074c0: sub r15, r12
    r15 = t100;

    // 0x180f074ce: or rcx, rsi
    rcx = t101;

    // 0x180f074d6: sete cl
    rcx = t102;

    // 0x180f074db: mov rdi, rcx
    rdi = v5183;

    // 0x180f074ec: mov rsi, r10
    rsi = v4860;

    // 0x180f074ef: xor rsi, rdx
    rsi = t103;

    // 0x180f074f2: imul rsi, rdx
    rsi = t104;

    // 0x180f074f6: mov rcx, rsi
    rcx = v5214;

    // 0x180f074f9: shr rcx, 0x3c
    rcx = t105;

    // 0x180f074fd: mov r11, rsi
    r11 = v5214;

    // 0x180f07500: shr r11, 0x20
    r11 = t106;

    // 0x180f07504: shr r11, cl
    r11 = t107;

    // 0x180f07507: xor r11, rsi
    r11 = t108;

    // 0x180f0750a: imul r11, rdx
    r11 = t109;

    // 0x180f0750e: xor r11, rax
    r11 = t110;

    // 0x180f07511: sub r11, r12
    r11 = t111;

    // 0x180f07514: sub r11, r15
    r11 = v5261;

    // 0x180f07521: add r9, r11
    r9 = t112;

    // 0x180f0752e: mov r14, qword ptr [rbp - 0x50]
    r14 = v2994;

    // 0x180f07532: mov rsi, r14
    rsi = v5289;

    // 0x180f07535: xor rsi, rdx
    rsi = t113;

    // 0x180f07538: imul rsi, rdx
    rsi = t114;

    // 0x180f0753c: mov rcx, rsi
    rcx = v5300;

    // 0x180f0753f: shr rcx, 0x3c
    rcx = t115;

    // 0x180f07543: mov rax, rsi
    rax = v5300;

    // 0x180f07546: shr rax, 0x20
    rax = t116;

    // 0x180f0754a: shr rax, cl
    rax = t117;

    // 0x180f0754d: xor rax, rsi
    rax = t118;

    // 0x180f0755a: mov r11, r14
    r11 = v5289;

    // 0x180f0755d: xor r11, rsi
    r11 = t119;

    // 0x180f07560: imul r11, rsi
    r11 = t120;

    // 0x180f07564: mov rcx, r11
    rcx = v5347;

    // 0x180f07567: shr rcx, 0x3c
    rcx = t121;

    // 0x180f0756b: mov r13, r11
    r13 = v5347;

    // 0x180f0756e: shr r13, 0x20
    r13 = t122;

    // 0x180f07572: shr r13, cl
    r13 = t123;

    // 0x180f07575: imul rax, rdx
    rax = t124;

    // 0x180f07579: xor r13, r11
    r13 = t125;

    // 0x180f0757c: imul r13, rsi
    r13 = t126;

    // 0x180f07584: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3549;

    // 0x180f0758e: add rdx, r12
    rdx = v4850;

    // 0x180f0759b: sub rsi, rdx
    rsi = t127;

    // 0x180f075a9: xor rax, r13
    rax = t128;

    // 0x180f075c7: mov rax, r14
    rax = v5289;

    // 0x180f075ca: xor rax, rdi
    rax = t129;

    // 0x180f075cd: imul rax, rdi
    rax = t130;

    // 0x180f075d1: mov rcx, rax
    rcx = v5473;

    // 0x180f075d4: shr rcx, 0x3c
    rcx = t131;

    // 0x180f075d8: mov r11, rax
    r11 = v5473;

    // 0x180f075db: shr r11, 0x20
    r11 = t132;

    // 0x180f075df: shr r11, cl
    r11 = t133;

    // 0x180f075e2: xor r11, rax
    r11 = t134;

    // 0x180f075e5: imul r11, rdi
    r11 = t135;

    // 0x180f075e9: xor r11, r13
    r11 = t136;

    // 0x180f07607: mov rdi, r14
    rdi = v5289;

    // 0x180f0760a: xor rdi, rax
    rdi = t137;

    // 0x180f0760d: imul rdi, rax
    rdi = t138;

    // 0x180f07611: mov rcx, rdi
    rcx = v5545;

    // 0x180f07614: shr rcx, 0x3c
    rcx = t139;

    // 0x180f07618: mov r11, rdi
    r11 = v5545;

    // 0x180f0761b: shr r11, 0x20
    r11 = t140;

    // 0x180f0761f: shr r11, cl
    r11 = t141;

    // 0x180f07622: xor r11, rdi
    r11 = t142;

    // 0x180f07625: imul r11, rax
    r11 = t143;

    // 0x180f07629: xor r11, r13
    r11 = t144;

    // 0x180f07643: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3875;

    // 0x180f07647: mov r8, qword ptr [rax + rcx]
    r8 = v3396;

    // 0x180f0764b: sete bl
    rbx = t145;

    // 0x180f0765b: mov rax, r14
    rax = v5289;

    // 0x180f0765e: xor rax, rdi
    rax = t146;

    // 0x180f07661: imul rax, rdi
    rax = t147;

    // 0x180f07665: mov rcx, rax
    rcx = v5625;

    // 0x180f07668: shr rcx, 0x3c
    rcx = t148;

    // 0x180f0766c: mov r11, rax
    r11 = v5625;

    // 0x180f0766f: shr r11, 0x20
    r11 = t149;

    // 0x180f07673: shr r11, cl
    r11 = t150;

    // 0x180f07676: xor r11, rax
    r11 = t151;

    // 0x180f07679: imul r11, rdi
    r11 = t152;

    // 0x180f0767d: xor r11, r13
    r11 = t153;

    // 0x180f07684: sub r11, r12
    r11 = t154;

    // 0x180f07687: sub r11, r15
    r11 = v5683;

    // 0x180f0768a: sub r11, r9
    r11 = v5691;

    // 0x180f0768d: sub r11, rsi
    r11 = v5699;

    // 0x180f0769a: add rdi, r11
    rdi = t155;

    // 0x180f0769d: add rdx, qword ptr [rbp - 0x90]
    rdx = t156;

    // 0x180f076a4: add rdx, rsi
    rdx = v5725;

    // 0x180f076b1: add rsi, rdx
    rsi = t157;

    // 0x180f076b4: mov cl, byte ptr [rbp - 0x20]
    rcx = t158;

    // 0x180f076b7: and cl, byte ptr [rbp - 0x28]
    rcx = t159;

    // 0x180f076ba: and cl, bl
    rcx = t160;

    // 0x180f076bc: movzx ecx, cl
    rcx = t161;

    // 0x180f076c6: mov r13, rcx
    r13 = v5771;

    // 0x180f076c9: add rsi, rdi
    rsi = v5743;

    // 0x180f076cc: mov rax, rsi
    rax = v5784;

    // 0x180f076d6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2805;

    // 0x180f076da: sub rbx, r14
    rbx = t162;

    // 0x180f076dd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4232;

    // 0x180f076e1: imul rdx, rbx
    rdx = t163;

    // 0x180f076e5: lea rcx, [rdx + r14]
    rcx = t164;

    // 0x180f076e9: sub r8, rcx
    r8 = t165;

    // 0x180f076f1: add rcx, r8
    rcx = v5821;

    // 0x180f076f4: add r8, rdx
    r8 = v5817;

    // 0x180f076f7: sub rbx, r8
    rbx = t166;

    // 0x180f076fa: neg r8
    r8 = t167;

    // 0x180f0770b: mov rsi, r8
    rsi = v5859;

    // 0x180f0770e: sub rsi, r14
    rsi = t168;

    // 0x180f07711: add rsi, rdx
    rsi = t169;

    // 0x180f07714: mov r11, qword ptr [rbp - 0x80]
    r11 = v4784;

    // 0x180f07718: mov rdx, r11
    rdx = v5894;

    // 0x180f0771f: sub rsi, rdx
    rsi = v5886;

    // 0x180f0772c: add rdi, rsi
    rdi = t170;

    // 0x180f0772f: mov r15, qword ptr [rbp - 0x78]
    r15 = v5155;

    // 0x180f0773b: add rcx, rsi
    rcx = v5835;

    // 0x180f0773e: sub rbx, rsi
    rbx = v5851;

    // 0x180f07741: sub r8, rdx
    r8 = v5859;

    // 0x180f07744: sub r8, rdi
    r8 = v5944;

    // 0x180f07747: mov rdx, rbx
    rdx = v5936;

    // 0x180f0774a: mov r12, qword ptr [rbp - 0x70]
    r12 = v5183;

    // 0x180f07752: add rcx, rdx
    rcx = v5928;

    // 0x180f07755: sub r8, rdx
    r8 = v5952;

    // 0x180f07758: sub rbx, rdx
    rbx = v5936;

    // 0x180f0775b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5424;

    // 0x180f07763: add rcx, r8
    rcx = v5968;

    // 0x180f07766: mov rdx, rbx
    rdx = v5984;

    // 0x180f07769: sub rdx, r8
    rdx = v6006;

    // 0x180f07770: add rdx, rcx
    rdx = v5998;

    // 0x180f07773: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180f0778b: mov rax, qword ptr [rbp - 0x40]
    rax = v2953;

    // 0x180f0778f: imul rsi, rax
    rsi = t171;

    // 0x180f07793: mov r14, qword ptr [rbp - 0x108]
    r14 = v3035;

    // 0x180f0779a: sub rax, r14
    rax = t172;

    // 0x180f077a8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2929;

    // 0x180f077ac: or rdi, rdx
    rdi = v6090;

    // 0x180f077b3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4232;

    // 0x180f077b7: and edi, ecx
    rdi = t173;

    // 0x180f077b9: or edi, r11d
    rdi = t173;

    // 0x180f077bc: mov rbx, r11
    rbx = v5894;

    // 0x180f077bf: imul rdi, rax
    rdi = t174;

    // 0x180f077c3: mov r11, r12
    r11 = v5962;

    // 0x180f077c6: or r11, r15
    r11 = v5920;

    // 0x180f077cd: sub rsi, r14
    rsi = t175;

    // 0x180f077d0: sub rsi, rdi
    rsi = t176;

    // 0x180f077d7: add rsi, rdi
    rsi = v6129;

    // 0x180f077da: mov rdi, r14
    rdi = v6060;

    // 0x180f077dd: add rdi, rsi
    rdi = t177;

    // 0x180f077e0: sub rax, rsi
    rax = t178;

    // 0x180f077e3: neg rsi
    rsi = t179;

    // 0x180f077ea: add rdi, rsi
    rdi = v6183;

    // 0x180f077ed: sub rax, rsi
    rax = v6191;

    // 0x180f077f4: mov r11, r13
    r11 = v5782;

    // 0x180f077f7: add rax, rdi
    rax = v6211;

    // 0x180f077fa: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x180f07805: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2966;

    // 0x180f0780c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4176;

    // 0x180f07813: sub rdi, r14
    rdi = v6254;

    // 0x180f07816: mov rsi, rdi
    rsi = v6258;

    // 0x180f07819: imul rsi, rcx
    rsi = t180;

    // 0x180f0781d: lea rax, [rsi + r14]
    rax = v6268;

    // 0x180f07821: mov rcx, r14
    rcx = v6256;

    // 0x180f07824: mov r14, qword ptr [rbp - 0x100]
    r14 = v3396;

    // 0x180f0782b: sub r14, rax
    r14 = t181;

    // 0x180f0782e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4615;

    // 0x180f07836: add rax, r14
    rax = v6272;

    // 0x180f07839: add r14, rsi
    r14 = v6268;

    // 0x180f0783c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2979;

    // 0x180f07843: sub r13, r14
    r13 = t182;

    // 0x180f07846: sub r13, rcx
    r13 = v6310;

    // 0x180f07849: sub r10, r14
    r10 = t183;

    // 0x180f0784c: sub r10, rcx
    r10 = v6326;

    // 0x180f0784f: sub rdi, r14
    rdi = t184;

    // 0x180f07852: mov rsi, rdi
    rsi = v6342;

    // 0x180f07859: sub r13, rsi
    r13 = v6318;

    // 0x180f07860: sub r10, rsi
    r10 = v6334;

    // 0x180f07863: add rsi, r13
    rsi = v6364;

    // 0x180f07866: sub r10, r13
    r10 = v6368;

    // 0x180f07869: add rax, rsi
    rax = v6292;

    // 0x180f0786c: add r14, rsi
    r14 = v6300;

    // 0x180f0786f: sub rdi, rsi
    rdi = v6342;

    // 0x180f07872: mov r15, qword ptr [rbp - 0x70]
    r15 = v5183;

    // 0x180f0787a: add rax, r10
    rax = v6392;

    // 0x180f0787d: add r14, r10
    r14 = v6400;

    // 0x180f07880: sub rdi, r10
    rdi = v6408;

    // 0x180f07883: neg r14
    r14 = t185;

    // 0x180f07886: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5424;

    // 0x180f0788e: add rax, r14
    rax = v6422;

    // 0x180f07891: sub rdi, r14
    rdi = v6438;

    // 0x180f07898: add rdi, rax
    rdi = v6460;

    // 0x180f078b0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2994;

    // 0x180f078b4: sub rdi, rax
    rdi = t186;

    // 0x180f078c1: add rsi, rdi
    rsi = t187;

    // 0x180f078d1: mov rbx, r11
    rbx = v6231;

    // 0x180f078db: or r11, rcx
    r11 = v6454;

    // 0x180f078de: mov rax, rcx
    rax = v6454;

    // 0x180f078e1: or rdx, qword ptr [rbp - 0xb8]
    rdx = v2853;

    // 0x180f078e8: or rdx, r11
    rdx = v6560;

    // 0x180f078eb: or rdx, r15
    rdx = v6567;

    // 0x180f078ee: imul rsi, rdx
    rsi = v6520;

    // 0x180f078f2: add rdi, rsi
    rdi = t188;

    // 0x180f078fc: mov r10, r9
    r10 = v6241;

    // 0x180f078ff: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4573;

    // 0x180f0790a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4520;

    // 0x180f07911: add rsi, r14
    rsi = v6612;

    // 0x180f07914: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4490;

    // 0x180f0791b: sub rcx, rsi
    rcx = t189;

    // 0x180f07928: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t190;

    // 0x180f07930: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4554;

    // 0x180f07937: add rsi, r12
    rsi = t191;

    // 0x180f0793a: sub rsi, r14
    rsi = v6640;

    // 0x180f0793d: mov r9, qword ptr [rbp - 0x110]
    r9 = v3022;

    // 0x180f07944: add r12, r9
    r12 = t192;

    // 0x180f07947: sub r12, r14
    r12 = v6658;

    // 0x180f0794a: add r14, qword ptr [rbp - 0xf8]
    r14 = v4535;

    // 0x180f07951: mov r13, qword ptr [rbp - 0x80]
    r13 = v4784;

    // 0x180f07955: mov rdi, r13
    rdi = v6682;

    // 0x180f0795c: sub rsi, rdi
    rsi = v6648;

    // 0x180f0795f: sub r12, rdi
    r12 = v6666;

    // 0x180f07962: sub rcx, rdi
    rcx = v6624;

    // 0x180f07965: add r14, rdi
    r14 = v6674;

    // 0x180f07968: mov r8, qword ptr [rbp - 0x38]
    r8 = v6135;

    // 0x180f07970: mov rdi, r12
    rdi = v6698;

    // 0x180f07973: sub rdi, rsi
    rdi = v6728;

    // 0x180f07976: sub rcx, rsi
    rcx = v6706;

    // 0x180f07979: add r14, rsi
    r14 = v6714;

    // 0x180f07980: sub rcx, rdi
    rcx = v6738;

    // 0x180f07983: add r14, rdi
    r14 = v6746;

    // 0x180f07990: add rsi, r14
    rsi = t193;

    // 0x180f07997: add rsi, rcx
    rsi = v6776;

    // 0x180f079ab: mov r14, qword ptr [rbp - 0x48]
    r14 = v4611;

    // 0x180f079c2: imul rdi, rdx
    rdi = v6828;

    // 0x180f079f4: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3048;

    // 0x180f07a0f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6092;

    // 0x180f07a13: or rbx, r13
    rbx = v6904;

    // 0x180f07a16: imul rbx, rdi
    rbx = v6896;

    // 0x180f07a27: sub rdi, rsi
    rdi = v6896;

    // 0x180f07a34: add rbx, rsi
    rbx = v6965;

    // 0x180f07a44: add rax, rdi
    rax = v6961;

    // 0x180f07a5b: mov rax, qword ptr [rbp - 0x120]
    rax = v3087;

    // 0x180f07a6f: mov r9, qword ptr [rbp - 0x128]
    r9 = v3074;

    // 0x180f07a89: mov al, byte ptr [rbp - 0x20]
    rax = t194;

    // 0x180f07a8c: and al, byte ptr [rbp - 1]
    rax = t195;

    // 0x180f07a8f: and al, byte ptr [rbp - 0x28]
    rax = t196;

    // 0x180f07a92: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3549;

    // 0x180f07a99: movzx eax, al
    rax = t197;

    // 0x180f07a9e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2853;

    // 0x180f07aae: or rcx, r14
    rcx = v7106;

    // 0x180f07ab1: or rcx, rax
    rcx = v7113;

    // 0x180f07ab4: or rcx, r15
    rcx = v7120;

    // 0x180f07ab7: mov rax, rcx
    rax = v7127;

    // 0x180f07aba: mul rdx
    rax = v7043;

    // 0x180f07abd: imul r9, rcx
    r9 = v7051;

    // 0x180f07ac1: or rdx, r9
    rdx = v7141;

    // 0x180f07b03: add rax, qword ptr [rbp - 0x30]
    rax = t198;

    // 0x180f07b0e: mov r12, r10
    r12 = v6604;

    // 0x180f07b1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4232;

    // 0x180f07b1f: imul rax, rcx
    rax = t199;

    // 0x180f07b2d: imul rdx, rcx
    rdx = t200;

    // 0x180f07b3b: add rcx, rdx
    rcx = t201;

    // 0x180f07b43: sub rdx, rcx
    rdx = v7251;

    // 0x180f07b50: add rsi, rdx
    rsi = t202;

    // 0x180f07b57: sub rdx, rsi
    rdx = v7269;

    // 0x180f07b64: add rdi, rdx
    rdi = t203;

    // 0x180f07b6c: sub rdx, rdi
    rdx = v7291;

    // 0x180f07b79: add r9, rdx
    r9 = t204;

    // 0x180f07b80: sub rdx, r9
    rdx = v7313;

    // 0x180f07b8d: add r10, rdx
    r10 = t205;

    // 0x180f07b95: sub rdx, r10
    rdx = v7335;

    // 0x180f07ba2: add r11, rdx
    r11 = t206;

    // 0x180f07bad: add rax, qword ptr [rbp - 0x118]
    rax = t207;

    // 0x180f07bb4: add rax, rcx
    rax = v7379;

    // 0x180f07bb7: add rax, rsi
    rax = v7387;

    // 0x180f07bba: add rax, rdi
    rax = v7395;

    // 0x180f07bbd: add rax, r9
    rax = v7403;

    // 0x180f07bc0: add rax, r10
    rax = v7411;

    // 0x180f07bc3: add rax, r11
    rax = v7419;

    // 0x180f07bd0: add rcx, rax
    rcx = t208;

    // 0x180f07bd3: add rcx, qword ptr [rbp - 0xc8]
    rcx = t209;

    // 0x180f07be1: pop rbp
    rbp = v2057;

    // 0x1803a5596: mov rsp, r12
    rsp = v7239;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6020;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6233;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6480;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6585;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6788;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6850;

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
    rax = v6991;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7495;

    // 0x18014a178: mov rax, rcx
    rax = v7493;

    // 0x18014a185: mov rsi, rcx
    rsi = v7493;

    // 0x18014a188: imul rsi, r11
    rsi = t210;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7601;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t211;

    // 0x18014a193: mov rcx, rsi
    rcx = v7601;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t212;

    // 0x18014a19a: shr rdx, cl
    rdx = t213;

    // 0x18014a19d: xor rdx, rsi
    rdx = t214;

    // 0x18014a1a0: imul rdx, r11
    rdx = t215;

    // 0x18014a1a4: xor rdx, rax
    rdx = t216;

    // 0x18014a1b1: imul rax, rdx
    rax = t217;

    // 0x18014a1bf: xor rcx, rax
    rcx = t218;

    // 0x18014a1d1: imul rdx, rax
    rdx = t219;

    // 0x18014a1df: xor rsi, rdx
    rsi = t220;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7656;

    // 0x18014a1ea: mov rax, r11
    rax = v7686;

    // 0x18014a1ed: mul r10
    rax = t221;
    rdx = t222;

    // 0x18014a1f0: div r8
    rax = t223;
    rdx = t224;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee7f = t232;
    *(uint8_t*)0x7fff001fee7e = t233;
    *(uint8_t*)0x7fff001fee7d = t234;
    *(uint8_t*)0x7fff001fee7c = t235;
    *(uint8_t*)0x7fff001fee7b = t236;
    *(uint8_t*)0x7fff001fee7a = t237;
    *(uint8_t*)0x7fff001fee79 = t238;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t239;
    *(uint8_t*)0x7fff001fee26 = t240;
    *(uint8_t*)0x7fff001fee25 = t241;
    *(uint8_t*)0x7fff001fee24 = t242;
    *(uint8_t*)0x7fff001fee23 = t243;
    *(uint8_t*)0x7fff001fee22 = t244;
    *(uint8_t*)0x7fff001fee21 = t245;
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
    *(uint8_t*)0x7fff001feebf = t246;
    *(uint8_t*)0x7fff001feebe = t247;
    *(uint8_t*)0x7fff001feebd = t248;
    *(uint8_t*)0x7fff001feebc = t249;
    *(uint8_t*)0x7fff001feebb = t250;
    *(uint8_t*)0x7fff001feeba = t251;
    *(uint8_t*)0x7fff001feeb9 = t252;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t253;
    *(uint8_t*)0x7fff001feec6 = t254;
    *(uint8_t*)0x7fff001feec5 = t255;
    *(uint8_t*)0x7fff001feec4 = t256;
    *(uint8_t*)0x7fff001feec3 = t257;
    *(uint8_t*)0x7fff001feec2 = t258;
    *(uint8_t*)0x7fff001feec1 = t259;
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
    *(uint8_t*)0x7fff001feee7 = t260;
    *(uint8_t*)0x7fff001feee6 = t261;
    *(uint8_t*)0x7fff001feee5 = t262;
    *(uint8_t*)0x7fff001feee4 = t263;
    *(uint8_t*)0x7fff001feee3 = t264;
    *(uint8_t*)0x7fff001feee2 = t265;
    *(uint8_t*)0x7fff001feee1 = t266;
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
    *(uint8_t*)0x7fff001feeff = t267;
    *(uint8_t*)0x7fff001feefe = t268;
    *(uint8_t*)0x7fff001feefd = t269;
    *(uint8_t*)0x7fff001feefc = t270;
    *(uint8_t*)0x7fff001feefb = t271;
    *(uint8_t*)0x7fff001feefa = t272;
    *(uint8_t*)0x7fff001feef9 = t273;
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
    *(uint8_t*)0x7fff001fef0f = t274;
    *(uint8_t*)0x7fff001fef0e = t275;
    *(uint8_t*)0x7fff001fef0d = t276;
    *(uint8_t*)0x7fff001fef0c = t277;
    *(uint8_t*)0x7fff001fef0b = t278;
    *(uint8_t*)0x7fff001fef0a = t279;
    *(uint8_t*)0x7fff001fef09 = t280;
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
    *(uint8_t*)0x7fff001fef37 = t281;
    *(uint8_t*)0x7fff001fef36 = t282;
    *(uint8_t*)0x7fff001fef35 = t283;
    *(uint8_t*)0x7fff001fef34 = t284;
    *(uint8_t*)0x7fff001fef33 = t285;
    *(uint8_t*)0x7fff001fef32 = t286;
    *(uint8_t*)0x7fff001fef31 = t287;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef7f = t295;
    *(uint8_t*)0x7fff001fef7e = t296;
    *(uint8_t*)0x7fff001fef7d = t297;
    *(uint8_t*)0x7fff001fef7c = t298;
    *(uint8_t*)0x7fff001fef7b = t299;
    *(uint8_t*)0x7fff001fef7a = t300;
    *(uint8_t*)0x7fff001fef79 = t301;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t302;
    *(uint8_t*)0x7fff001fefbe = t303;
    *(uint8_t*)0x7fff001fefbd = t304;
    *(uint8_t*)0x7fff001fefbc = t305;
    *(uint8_t*)0x7fff001fefbb = t306;
    *(uint8_t*)0x7fff001fefba = t307;
    *(uint8_t*)0x7fff001fefb9 = t308;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180395709: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18147cd7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18147cd8d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f06c9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f06ca9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x83;
    *(uint8_t*)0x7fff001feda6 = 0xfa;
    *(uint8_t*)0x7fff001feda5 = 0xdd;
    *(uint8_t*)0x7fff001feda4 = 0xb0;
    *(uint8_t*)0x7fff001feda3 = 0xc2;
    *(uint8_t*)0x7fff001feda2 = 0xa7;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180f06cb5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t309;
    *(uint8_t*)0x7fff001fedfe = t310;
    *(uint8_t*)0x7fff001fedfd = t311;
    *(uint8_t*)0x7fff001fedfc = t312;
    *(uint8_t*)0x7fff001fedfb = t313;
    *(uint8_t*)0x7fff001fedfa = t314;
    *(uint8_t*)0x7fff001fedf9 = t315;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x180f06ce7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7e08d00da474ad9f;

    // 0x180f06cee: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2853;

    // 0x180f06d01: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7e08d00da474ada0;

    // 0x180f06d0b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x180f06d1c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf9168212135aaf44;

    // 0x180f06d2d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf9168212135aaf43;

    // 0x180f06d39: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2929;

    // 0x180f06d49: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t316;
    *(uint8_t*)0x7fff001fedf6 = t317;
    *(uint8_t*)0x7fff001fedf5 = t318;
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint8_t*)0x7fff001fedf3 = t320;
    *(uint8_t*)0x7fff001fedf2 = t321;
    *(uint8_t*)0x7fff001fedf1 = t322;
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x180f06d55: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t323;
    *(uint8_t*)0x7fff001fed9e = t324;
    *(uint8_t*)0x7fff001fed9d = t325;
    *(uint8_t*)0x7fff001fed9c = t326;
    *(uint8_t*)0x7fff001fed9b = t327;
    *(uint8_t*)0x7fff001fed9a = t328;
    *(uint8_t*)0x7fff001fed99 = t329;
    *(uint64_t*)0x7fff001fed98 = v2966;

    // 0x180f06d64: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2979;

    // 0x180f06d7b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t330;
    *(uint8_t*)0x7fff001fede6 = t331;
    *(uint8_t*)0x7fff001fede5 = t332;
    *(uint8_t*)0x7fff001fede4 = t333;
    *(uint8_t*)0x7fff001fede3 = t334;
    *(uint8_t*)0x7fff001fede2 = t335;
    *(uint8_t*)0x7fff001fede1 = t336;
    *(uint64_t*)0x7fff001fede0 = v2994;

    // 0x180f06d8f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t337;
    *(uint8_t*)0x7fff001fed86 = t338;
    *(uint8_t*)0x7fff001fed85 = t339;
    *(uint8_t*)0x7fff001fed84 = t340;
    *(uint8_t*)0x7fff001fed83 = t341;
    *(uint8_t*)0x7fff001fed82 = t342;
    *(uint8_t*)0x7fff001fed81 = t343;
    *(uint64_t*)0x7fff001fed80 = v3009;

    // 0x180f06d9e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3022;

    // 0x180f06dad: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t344;
    *(uint8_t*)0x7fff001fed2e = t345;
    *(uint8_t*)0x7fff001fed2d = t346;
    *(uint8_t*)0x7fff001fed2c = t347;
    *(uint8_t*)0x7fff001fed2b = t348;
    *(uint8_t*)0x7fff001fed2a = t349;
    *(uint8_t*)0x7fff001fed29 = t350;
    *(uint64_t*)0x7fff001fed28 = v3035;

    // 0x180f06dbc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3048;

    // 0x180f06dcb: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v3061;

    // 0x180f06dd7: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3074;

    // 0x180f06de6: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3087;

    // 0x180f06dff: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3100;

    // 0x180f06e09: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f06e24: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f06e74: mov qword ptr [r9 + r11], rbx
    *(uint64_t*)0x7fff001fed00 = v3249;

    // 0x180f06e9c: mov qword ptr [r9 + r8], r11
    *(uint64_t*)0x7fff001fed00 = v3293;

    // 0x180f06eea: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x15;
    *(uint8_t*)0x7fff001fed36 = 0x39;
    *(uint8_t*)0x7fff001fed35 = 0xe6;
    *(uint8_t*)0x7fff001fed34 = 0xa8;
    *(uint8_t*)0x7fff001fed33 = 0x65;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0xc6;
    *(uint64_t*)0x7fff001fed30 = v3396;

    // 0x180f06efb: mov qword ptr [r11 + r9], rbx
    *(uint8_t*)0x7fff001fed07 = 0x15;
    *(uint8_t*)0x7fff001fed06 = 0x39;
    *(uint8_t*)0x7fff001fed05 = 0xe6;
    *(uint8_t*)0x7fff001fed04 = 0xa8;
    *(uint8_t*)0x7fff001fed03 = 0x65;
    *(uint8_t*)0x7fff001fed02 = 0x53;
    *(uint8_t*)0x7fff001fed01 = 0xc6;
    *(uint64_t*)0x7fff001fed00 = v3396;

    // 0x180f06f51: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x180f06f73: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x21bee8c49f51a580;

    // 0x180f06fc8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3464;

    // 0x180f06fef: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3549;

    // 0x180f07000: mov qword ptr [r11 + r9], rsi
    *(uint8_t*)0x1803209bf = 0x0;
    *(uint8_t*)0x1803209be = 0x0;
    *(uint8_t*)0x1803209bd = 0x0;
    *(uint8_t*)0x1803209bc = 0x0;
    *(uint8_t*)0x1803209bb = 0x0;
    *(uint8_t*)0x1803209ba = 0x0;
    *(uint8_t*)0x1803209b9 = 0x0;
    *(uint64_t*)0x1803209b8 = v3705;

    // 0x180f07087: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v3875;

    // 0x180f0717a: cmp r14, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x180f0718a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4176;

    // 0x180f071ba: and r15d, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x180f07291: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180f072af: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t367;
    *(uint8_t*)0x7fff001fed4e = t368;
    *(uint8_t*)0x7fff001fed4d = t369;
    *(uint8_t*)0x7fff001fed4c = t370;
    *(uint8_t*)0x7fff001fed4b = t371;
    *(uint8_t*)0x7fff001fed4a = t372;
    *(uint8_t*)0x7fff001fed49 = t373;
    *(uint64_t*)0x7fff001fed48 = v4490;

    // 0x180f072b6: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t374;
    *(uint8_t*)0x7fff001fedde = t375;
    *(uint8_t*)0x7fff001feddd = t376;
    *(uint8_t*)0x7fff001feddc = t377;
    *(uint8_t*)0x7fff001feddb = t378;
    *(uint8_t*)0x7fff001fedda = t379;
    *(uint8_t*)0x7fff001fedd9 = t380;
    *(uint64_t*)0x7fff001fedd8 = v4232;

    // 0x180f072be: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t381;
    *(uint8_t*)0x7fff001fed56 = t382;
    *(uint8_t*)0x7fff001fed55 = t383;
    *(uint8_t*)0x7fff001fed54 = t384;
    *(uint8_t*)0x7fff001fed53 = t385;
    *(uint8_t*)0x7fff001fed52 = t386;
    *(uint8_t*)0x7fff001fed51 = t387;
    *(uint64_t*)0x7fff001fed50 = v4520;

    // 0x180f072c8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v4535;

    // 0x180f072d2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t395;
    *(uint8_t*)0x7fff001fed66 = t396;
    *(uint8_t*)0x7fff001fed65 = t397;
    *(uint8_t*)0x7fff001fed64 = t398;
    *(uint8_t*)0x7fff001fed63 = t399;
    *(uint8_t*)0x7fff001fed62 = t400;
    *(uint8_t*)0x7fff001fed61 = t401;
    *(uint64_t*)0x7fff001fed60 = v4554;

    // 0x180f072dc: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t402;
    *(uint8_t*)0x7fff001fed5e = t403;
    *(uint8_t*)0x7fff001fed5d = t404;
    *(uint8_t*)0x7fff001fed5c = t405;
    *(uint8_t*)0x7fff001fed5b = t406;
    *(uint8_t*)0x7fff001fed5a = t407;
    *(uint8_t*)0x7fff001fed59 = t408;
    *(uint64_t*)0x7fff001fed58 = v4573;

    // 0x180f072ec: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x6c;

    // 0x180f072fc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4615;

    // 0x180f0735a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe3779b041b9d011;

    // 0x180f0738d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4784;

    // 0x180f074b2: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xb;
    *(uint8_t*)0x7fff001fedee = 0xb3;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0x4;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0x6d;
    *(uint64_t*)0x7fff001fede8 = v4611;

    // 0x180f074c6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5155;

    // 0x180f074de: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5183;

    // 0x180f075a1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5424;

    // 0x180f075b6: cmp rax, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x180f075f6: cmp r11, rax
    *(bytes<0>*)<sym> = t410;

    // 0x180f07636: cmp r11, rax
    *(bytes<0>*)<sym> = t411;

    // 0x180f0764e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t412;
    *(uint8_t*)0x7fff001fee2f = t412;

    // 0x180f07680: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v5665;

    // 0x180f076bc: movzx ecx, cl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x180f076cf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t422;
    *(uint8_t*)0x7fff001fed6e = t423;
    *(uint8_t*)0x7fff001fed6d = t424;
    *(uint8_t*)0x7fff001fed6c = t425;
    *(uint8_t*)0x7fff001fed6b = t426;
    *(uint8_t*)0x7fff001fed6a = t427;
    *(uint8_t*)0x7fff001fed69 = t428;
    *(uint64_t*)0x7fff001fed68 = v5784;

    // 0x180f0777a: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t429;
    *(uint8_t*)0x7fff001fee46 = t430;
    *(uint8_t*)0x7fff001fee45 = t431;
    *(uint8_t*)0x7fff001fee44 = t432;
    *(uint8_t*)0x7fff001fee43 = t433;
    *(uint8_t*)0x7fff001fee42 = t434;
    *(uint8_t*)0x7fff001fee41 = t435;
    *(uint64_t*)0x7fff001fee40 = v5792;

    // 0x180f0777d: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
    *(uint64_t*)0x7fff001fee78 = v6020;

    // 0x180f077a1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6070;

    // 0x180f077af: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6092;

    // 0x180f077b7: and edi, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x180f077c9: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6135;

    // 0x180f07801: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t444;
    *(uint8_t*)0x7fff001feebe = t445;
    *(uint8_t*)0x7fff001feebd = t446;
    *(uint8_t*)0x7fff001feebc = t447;
    *(uint8_t*)0x7fff001feebb = t448;
    *(uint8_t*)0x7fff001feeba = t449;
    *(uint8_t*)0x7fff001feeb9 = t450;
    *(uint64_t*)0x7fff001feeb8 = v6233;

    // 0x180f0789b: mov qword ptr [r9 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v6480;

    // 0x180f078d4: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6231;

    // 0x180f078f5: mov qword ptr [r9 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t458;
    *(uint8_t*)0x7fff001feefe = t459;
    *(uint8_t*)0x7fff001feefd = t460;
    *(uint8_t*)0x7fff001feefc = t461;
    *(uint8_t*)0x7fff001feefb = t462;
    *(uint8_t*)0x7fff001feefa = t463;
    *(uint8_t*)0x7fff001feef9 = t464;
    *(uint64_t*)0x7fff001feef8 = v6585;

    // 0x180f0799a: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t465;
    *(uint8_t*)0x7fff001fef0e = t466;
    *(uint8_t*)0x7fff001fef0d = t467;
    *(uint8_t*)0x7fff001fef0c = t468;
    *(uint8_t*)0x7fff001fef0b = t469;
    *(uint8_t*)0x7fff001fef0a = t470;
    *(uint8_t*)0x7fff001fef09 = t471;
    *(uint64_t*)0x7fff001fef08 = v6788;

    // 0x180f079d6: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6850;

    // 0x180f07a47: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6991;

    // 0x180f07a99: movzx eax, al
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x180f07ae4: mov qword ptr [r10 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7180;

    // 0x180f07aeb: mov qword ptr [r10 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7170;

    // 0x180f07b07: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t474;
    *(uint8_t*)0x7fff001fefde = t475;
    *(uint8_t*)0x7fff001fefdd = t476;
    *(uint8_t*)0x7fff001fefdc = t477;
    *(uint8_t*)0x7fff001fefdb = t478;
    *(uint8_t*)0x7fff001fefda = t479;
    *(uint8_t*)0x7fff001fefd9 = t480;
    *(uint64_t*)0x7fff001fefd8 = v7220;

    // 0x1803a5599: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803a559e;

    // 0x1803a55a6: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803a55ab;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t481;
    *(uint8_t*)0x7fff001feff6 = t482;
    *(uint8_t*)0x7fff001feff5 = t483;
    *(uint8_t*)0x7fff001feff4 = t484;
    *(uint8_t*)0x7fff001feff3 = t485;
    *(uint8_t*)0x7fff001feff2 = t486;
    *(uint8_t*)0x7fff001feff1 = t487;
    *(uint64_t*)0x7fff001feff0 = v7521;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t488;
    *(uint8_t*)0x7fff001fefee = t489;
    *(uint8_t*)0x7fff001fefed = t490;
    *(uint8_t*)0x7fff001fefec = t491;
    *(uint8_t*)0x7fff001fefeb = t492;
    *(uint8_t*)0x7fff001fefea = t493;
    *(uint8_t*)0x7fff001fefe9 = t494;
    *(uint64_t*)0x7fff001fefe8 = v7479;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t495;
    *(uint8_t*)0x7fff001fefe6 = t496;
    *(uint8_t*)0x7fff001fefe5 = t497;
    *(uint8_t*)0x7fff001fefe4 = t498;
    *(uint8_t*)0x7fff001fefe3 = t499;
    *(uint8_t*)0x7fff001fefe2 = t500;
    *(uint8_t*)0x7fff001fefe1 = t501;
    *(uint64_t*)0x7fff001fefe0 = v7513;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7507;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t502;
```
