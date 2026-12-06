# Devirtualized pseudocode — chain bdll_1803c4998

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4998` |
| seed | `0x67aa3231b635dbb7` |
| insns_emulated | `1013` |
| expected_insns | `921` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 1122 |
| stmts after lifting | 2027 |
| constant-only writes before fold | 991 |
| constant-only writes after fold  | 991 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 462 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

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
   t62 = (v4643 + v4592)
   t63 = (v4813 - v4820)
   t64 = (v4836 + v4828)
   t65 = (v4858 * v2966)
   t66 = (v4866 ^ v4864)
   t67 = (v4868 * v4864)
   t68 = (v4879 >> 0x3c)
   t69 = (v4888 >> 0x20)
   t70 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
   t71 = (v4906 ^ v4904)
   t72 = (v4908 * v4904)
   t73 = (v4919 >> 0x3c)
   t74 = (v4928 >> 0x20)
   t75 = (v4930 >> (zext<64>(extract<7:0>(v4921)) & 0x3f))
   t76 = (v4897 ^ v4875)
   t77 = (v4944 * v4864)
   t78 = (v4937 ^ v4915)
   t79 = (v4955 * v4904)
   t80 = (v4962 ^ v4951)
   t81 = (v4973 ^ v4966)
   t82 = (v4984 ^ v4982)
   t83 = (v4986 * v4982)
   t84 = (v4997 >> 0x3c)
   t85 = (v5006 >> 0x20)
   t86 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t87 = (v5015 ^ v4993)
   t88 = (v5022 * v4982)
   t89 = (v5029 ^ v4951)
   t90 = (v5040 ^ v5033)
   t91 = (v5051 ^ v5049)
   t92 = (v5053 * v5049)
   t93 = (v5064 >> 0x3c)
   t94 = (v5073 >> 0x20)
   t95 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
   t96 = (v5042 | v4975)
   t97 = (v5082 ^ v5060)
   t98 = (v5096 * v5049)
   t99 = (v5103 ^ v4951)
  t100 = (v5114 ^ v5107)
  t101 = (v5145 - v4850)
  t102 = (v5116 | v5089)
  t103 = concat(0x0, ((v5177 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5183)
  t105 = (v5206 ^ v5204)
  t106 = (v5208 * v5204)
  t107 = (v5219 >> 0x3c)
  t108 = (v5228 >> 0x20)
  t109 = (v5230 >> (zext<64>(extract<7:0>(v5221)) & 0x3f))
  t110 = (v5237 ^ v5215)
  t111 = (v5244 * v5204)
  t112 = (v5251 ^ v4951)
  t113 = (v5255 - v4850)
  t114 = (v5262 - v5168)
  t115 = (v5278 + v5270)
  t116 = (v5292 ^ v5288)
  t117 = (v5294 * v5288)
  t118 = (v5305 >> 0x3c)
  t119 = (v5314 >> 0x20)
  t120 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
  t121 = (v5323 ^ v5301)
  t122 = (v5339 ^ v5337)
  t123 = (v5341 * v5337)
  t124 = (v5352 >> 0x3c)
  t125 = (v5361 >> 0x20)
  t126 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
  t127 = (v5330 * v5288)
  t128 = (v5370 ^ v5348)
  t129 = (v5381 * v5337)
  t130 = (v5280 * v5191)
  t131 = (v5168 + v5392)
  t132 = (v5405 + v4850)
  t133 = (v5415 - v5407)
  t134 = (v5377 ^ v5388)
  t135 = (v5465 ^ v5463)
  t136 = (v5467 * v5463)
  t137 = (v5478 >> 0x3c)
  t138 = (v5487 >> 0x20)
  t139 = (v5489 >> (zext<64>(extract<7:0>(v5480)) & 0x3f))
  t140 = (v5496 ^ v5474)
  t141 = (v5503 * v5463)
  t142 = (v5510 ^ v5388)
  t143 = (v5537 ^ v5535)
  t144 = (v5539 * v5535)
  t145 = (v5550 >> 0x3c)
  t146 = (v5559 >> 0x20)
  t147 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
  t148 = (v5568 ^ v5546)
  t149 = (v5575 * v5535)
  t150 = (v5582 ^ v5388)
  t151 = concat(0xf9eadcd6c21afc, ((v5601 == 1) ? 0x1 : 0x0))
  t152 = (v5617 ^ v5615)
  t153 = (v5619 * v5615)
  t154 = (v5630 >> 0x3c)
  t155 = (v5639 >> 0x20)
  t156 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
  t157 = (v5648 ^ v5626)
  t158 = (v5655 * v5615)
  t159 = (v5662 ^ v5388)
  t160 = (v5666 - v4850)
  t161 = (v5684 - v5168)
  t162 = (v5692 - v5392)
  t163 = (v5700 - v5438)
  t164 = (v5716 + v5708)
  t165 = (v5407 + v2792)
  t166 = (v5726 + v5438)
  t167 = (v5742 + v5734)
  t168 = concat(extract<63:8>(v5632), ((v5529 == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v5632), (((v5529 == 1) ? 0x1 : 0x0) & ((v5457 == 1) ? 0x1 : 0x0)))
  t170 = concat(extract<63:8>(v5632), ((((v5529 == 1) ? 0x1 : 0x0) & ((v5457 == 1) ? 0x1 : 0x0)) & ((v5601 == 1) ? 0x1 : 0x0)))
  t171 = zext<?>(v5769)
  t172 = zext<?>(v5772)
  t173 = (v5718 * v5773)
  t174 = (v5744 + v5780)
  t175 = (v5807 - v5290)
  t176 = (v5817 * v5809)
  t177 = (v5819 + v5290)
  t178 = (v5607 - v5823)
  t179 = (v5823 + v5833)
  t180 = (v5833 + v5819)
  t181 = (v5809 - v5845)
  t182 = -(v5845)
  t183 = (v5878 - v5290)
  t184 = (v5880 + v5871)
  t185 = (v5912 + v5904)
  t186 = (v5837 + v5928)
  t187 = (v5853 - v5928)
  t188 = (v5946 - v5924)
  t189 = (v5962 * v5964)
  t190 = (v5930 + v5966)
  t191 = (v5954 - v5966)
  t192 = (v5938 - v5966)
  t193 = (v5970 + v5996)
  t194 = (v6008 - v5996)
  t195 = (v6010 * v5784)
  t196 = (v6018 + v6000)
  t197 = (v6054 * v6056)
  t198 = (v6056 - v6062)
  t199 = (v6134 | v5922)
  t200 = (v6058 - v6062)
  t201 = (v6162 * v6136)
  t202 = (v6182 + v6174)
  t203 = (v6064 - v6174)
  t204 = -(v6174)
  t205 = (v6184 + v6208)
  t206 = (v6192 - v6208)
  t207 = (v6220 * v5784)
  t208 = (v6228 + v6212)
  t209 = (v6267 * v6112)
  t210 = (v6277 - v6273)
  t211 = (v6273 + v6289)
  t212 = (v6289 + v6269)
  t213 = -(v6301)
  t214 = (v4860 - v6301)
  t215 = (v6259 - v6301)
  t216 = (v6369 - v6365)
  t217 = (v6293 + v6377)
  t218 = (v6301 + v6377)
  t219 = (v6343 - v6377)
  t220 = (v6385 * v6417)
  t221 = (v6393 + v6419)
  t222 = (v6401 + v6419)
  t223 = (v6409 - v6419)
  t224 = -(v6431)
  t225 = (v6423 + v6457)
  t226 = (v6439 - v6457)
  t227 = (v6469 * v6232)
  t228 = (v6477 + v6461)
  t229 = (v6509 - v6502)
  t230 = (v6519 + v6511)
  t231 = (v6232 | v6455)
  t232 = (v6568 | v6417)
  t233 = (v6521 * v6575)
  t234 = (v6531 + v6582)
  t235 = (v6613 + v6609)
  t236 = (v6623 - v6615)
  t237 = (v6633 * v3009)
  t238 = (v6635 + v6639)
  t239 = (v6641 - v6609)
  t240 = (v6639 + v6657)
  t241 = (v6659 - v6609)
  t242 = (v6609 + v4535)
  t243 = (v6691 * v6723)
  t244 = (v6729 - v6725)
  t245 = (v6707 - v6725)
  t246 = (v6715 + v6725)
  t247 = (v6739 - v6755)
  t248 = (v6747 + v6755)
  t249 = (v6775 + v6767)
  t250 = (v6759 * v6539)
  t251 = (v6777 + v6785)
  t252 = (v6829 * v6575)
  t253 = (v6843 + v6837)
  t254 = (v6934 * v6723)
  t255 = (v6897 - v6942)
  t256 = (v6954 * v6552)
  t257 = (v6966 + v6942)
  t258 = (v6982 + v6974)
  t259 = (v6984 + v6962)
  t260 = concat(0xc5323638260d9e, ((v5529 == 1) ? 0x1 : 0x0))
  t261 = concat(0xc5323638260d9e, (((v5529 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)))
  t262 = concat(0xc5323638260d9e, ((((v5529 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) & ((v5457 == 1) ? 0x1 : 0x0)))
  t263 = zext<?>(v7086)
  t264 = zext<?>(v7089)
  t265 = (v7115 | v7090)
  t266 = (v7122 | v6417)
  t267 = (v7136 * v7044)
  t268 = extract<127:64>((zext<?>(v7136) * 0xea607fa069e534b2))
  t269 = (v7052 * v7129)
  t270 = (v7139 | v7143)
  t271 = (v7138 + v7013)
  t272 = ((v7147 + v7030) + zext<?>(v7156))
  t273 = (v7170 + v7154)
  t274 = ((v7180 + v7162) + zext<?>(v7174))
  t275 = (v7214 + v5666)
  t276 = (v7243 * v7245)
  t277 = (v7251 * v7245)
  t278 = (v7257 + v7253)
  t279 = (v7253 - v7267)
  t280 = (v7279 + v7271)
  t281 = (v7301 + v7293)
  t282 = (v7293 - v7311)
  t283 = (v7323 + v7315)
  t284 = (v7325 * v6417)
  t285 = (v7315 - v7333)
  t286 = (v7345 + v7337)
  t287 = (v7337 - v7355)
  t288 = (v7367 + v7359)
  t289 = (v7369 * v6232)
  t290 = (v7247 + v2818)
  t291 = (v7381 + v7267)
  t292 = (v7397 + v7311)
  t293 = (v7405 + v7333)
  t294 = (v7413 + v7355)
  t295 = (v7421 + v7377)
  t296 = (v7437 + v7429)
  t297 = (v7439 + v5786)
  t298 = zext<?>(v7539)
  t299 = (v7602 * v7600)
  t300 = (v7608 >> 0x20)
  t301 = (v7617 >> 0x3c)
  t302 = (v7610 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
  t303 = (v7626 ^ v7604)
  t304 = (v7633 * v7600)
  t305 = (v7640 ^ v7598)
  t306 = (v7651 * v7644)
  t307 = (v7657 ^ v7653)
  t308 = (v7644 * v7674)
  t309 = (v7680 ^ v7676)
  t310 = (v7699 * v7596)
  t311 = extract<127:64>((zext<?>(v7699) * zext<?>(v7596)))
  t312 = extract<63:0>(bvudiv(concat(v7702, v7701), zext<?>(v7487)))
  t313 = extract<63:0>(bvurem(concat(v7702, v7701), zext<?>(v7487)))
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2056)
  t329 = extract<55:48>(v2056)
  t330 = extract<47:40>(v2056)
  t331 = extract<39:32>(v2056)
  t332 = extract<31:24>(v2056)
  t333 = extract<23:16>(v2056)
  t334 = extract<15:8>(v2056)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v2055)
  t350 = extract<55:48>(v2055)
  t351 = extract<47:40>(v2055)
  t352 = extract<39:32>(v2055)
  t353 = extract<31:24>(v2055)
  t354 = extract<23:16>(v2055)
  t355 = extract<15:8>(v2055)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2051)
  t364 = extract<55:48>(v2051)
  t365 = extract<47:40>(v2051)
  t366 = extract<39:32>(v2051)
  t367 = extract<31:24>(v2051)
  t368 = extract<23:16>(v2051)
  t369 = extract<15:8>(v2051)
  t370 = extract<63:56>(v2247)
  t371 = extract<55:48>(v2247)
  t372 = extract<47:40>(v2247)
  t373 = extract<39:32>(v2247)
  t374 = extract<31:24>(v2247)
  t375 = extract<23:16>(v2247)
  t376 = extract<15:8>(v2247)
  t377 = extract<63:56>(v2058)
  t378 = extract<55:48>(v2058)
  t379 = extract<47:40>(v2058)
  t380 = extract<39:32>(v2058)
  t381 = extract<31:24>(v2058)
  t382 = extract<23:16>(v2058)
  t383 = extract<15:8>(v2058)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2805)
  t399 = extract<55:48>(v2805)
  t400 = extract<47:40>(v2805)
  t401 = extract<39:32>(v2805)
  t402 = extract<31:24>(v2805)
  t403 = extract<23:16>(v2805)
  t404 = extract<15:8>(v2805)
  t405 = extract<63:56>(v2953)
  t406 = extract<55:48>(v2953)
  t407 = extract<47:40>(v2953)
  t408 = extract<39:32>(v2953)
  t409 = extract<31:24>(v2953)
  t410 = extract<23:16>(v2953)
  t411 = extract<15:8>(v2953)
  t412 = extract<63:56>(v2966)
  t413 = extract<55:48>(v2966)
  t414 = extract<47:40>(v2966)
  t415 = extract<39:32>(v2966)
  t416 = extract<31:24>(v2966)
  t417 = extract<23:16>(v2966)
  t418 = extract<15:8>(v2966)
  t419 = extract<63:56>(v2994)
  t420 = extract<55:48>(v2994)
  t421 = extract<47:40>(v2994)
  t422 = extract<39:32>(v2994)
  t423 = extract<31:24>(v2994)
  t424 = extract<23:16>(v2994)
  t425 = extract<15:8>(v2994)
  t426 = extract<63:56>(v3009)
  t427 = extract<55:48>(v3009)
  t428 = extract<47:40>(v3009)
  t429 = extract<39:32>(v3009)
  t430 = extract<31:24>(v3009)
  t431 = extract<23:16>(v3009)
  t432 = extract<15:8>(v3009)
  t433 = extract<63:56>(v3035)
  t434 = extract<55:48>(v3035)
  t435 = extract<47:40>(v3035)
  t436 = extract<39:32>(v3035)
  t437 = extract<31:24>(v3035)
  t438 = extract<23:16>(v3035)
  t439 = extract<15:8>(v3035)
  t440 = extract<63:56>(v3061)
  t441 = extract<55:48>(v3061)
  t442 = extract<47:40>(v3061)
  t443 = extract<39:32>(v3061)
  t444 = extract<31:24>(v3061)
  t445 = extract<23:16>(v3061)
  t446 = extract<15:8>(v3061)
  t447 = extract<63:56>(v3875)
  t448 = extract<55:48>(v3875)
  t449 = extract<47:40>(v3875)
  t450 = extract<39:32>(v3875)
  t451 = extract<31:24>(v3875)
  t452 = extract<23:16>(v3875)
  t453 = extract<15:8>(v3875)
  t454 = (v4150 - v4157)
  t455 = (extract<31:0>(v4189) & extract<31:0>(v4095))
  t456 = extract<63:56>(v4490)
  t457 = extract<55:48>(v4490)
  t458 = extract<47:40>(v4490)
  t459 = extract<39:32>(v4490)
  t460 = extract<31:24>(v4490)
  t461 = extract<23:16>(v4490)
  t462 = extract<15:8>(v4490)
  t463 = extract<63:56>(v4232)
  t464 = extract<55:48>(v4232)
  t465 = extract<47:40>(v4232)
  t466 = extract<39:32>(v4232)
  t467 = extract<31:24>(v4231)
  t468 = extract<23:16>(v4231)
  t469 = extract<15:8>(v4231)
  t470 = extract<63:56>(v4520)
  t471 = extract<55:48>(v4520)
  t472 = extract<47:40>(v4520)
  t473 = extract<39:32>(v4520)
  t474 = extract<31:24>(v4520)
  t475 = extract<23:16>(v4520)
  t476 = extract<15:8>(v4520)
  t477 = extract<63:56>(v4535)
  t478 = extract<55:48>(v4535)
  t479 = extract<47:40>(v4535)
  t480 = extract<39:32>(v4535)
  t481 = extract<31:24>(v4535)
  t482 = extract<23:16>(v4535)
  t483 = extract<15:8>(v4535)
  t484 = extract<63:56>(v4554)
  t485 = extract<55:48>(v4554)
  t486 = extract<47:40>(v4554)
  t487 = extract<39:32>(v4554)
  t488 = extract<31:24>(v4554)
  t489 = extract<23:16>(v4554)
  t490 = extract<15:8>(v4554)
  t491 = extract<63:56>(v4573)
  t492 = extract<55:48>(v4573)
  t493 = extract<47:40>(v4573)
  t494 = extract<39:32>(v4573)
  t495 = extract<31:24>(v4573)
  t496 = extract<23:16>(v4573)
  t497 = extract<15:8>(v4573)
  t498 = (extract<31:0>(v5181) & 0x1)
  t499 = extract<63:56>(v5184)
  t500 = extract<55:48>(v5184)
  t501 = extract<47:40>(v5184)
  t502 = extract<39:32>(v5184)
  t503 = extract<31:24>(v5183)
  t504 = extract<23:16>(v5183)
  t505 = extract<15:8>(v5183)
  t506 = (v5442 - v5449)
  t507 = (v5514 - v5521)
  t508 = (v5586 - v5593)
  t509 = ((v5601 == 1) ? 0x1 : 0x0)
  t510 = extract<63:56>(v5666)
  t511 = extract<55:48>(v5666)
  t512 = extract<47:40>(v5666)
  t513 = extract<39:32>(v5666)
  t514 = extract<31:24>(v5666)
  t515 = extract<23:16>(v5666)
  t516 = extract<15:8>(v5666)
  t517 = ((((v5529 == 1) ? 0x1 : 0x0) & ((v5457 == 1) ? 0x1 : 0x0)) & ((v5601 == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v5768)
  t519 = (v5769 & 0x1)
  t520 = extract<63:56>(v5786)
  t521 = extract<55:48>(v5786)
  t522 = extract<47:40>(v5786)
  t523 = extract<39:32>(v5786)
  t524 = extract<31:24>(v5786)
  t525 = extract<23:16>(v5786)
  t526 = extract<15:8>(v5786)
  t527 = extract<63:56>(v5794)
  t528 = extract<55:48>(v5794)
  t529 = extract<47:40>(v5794)
  t530 = extract<39:32>(v5794)
  t531 = extract<31:24>(v5794)
  t532 = extract<23:16>(v5794)
  t533 = extract<15:8>(v5794)
  t534 = extract<63:56>(v6022)
  t535 = extract<55:48>(v6022)
  t536 = extract<47:40>(v6022)
  t537 = extract<39:32>(v6022)
  t538 = extract<31:24>(v6022)
  t539 = extract<23:16>(v6022)
  t540 = extract<15:8>(v6022)
  t541 = extract<63:56>(v6136)
  t542 = extract<55:48>(v6136)
  t543 = extract<47:40>(v6136)
  t544 = extract<39:32>(v6136)
  t545 = extract<31:24>(v6136)
  t546 = extract<23:16>(v6136)
  t547 = extract<15:8>(v6136)
  t548 = extract<63:56>(v6234)
  t549 = extract<55:48>(v6234)
  t550 = extract<47:40>(v6234)
  t551 = extract<39:32>(v6234)
  t552 = extract<31:24>(v6234)
  t553 = extract<23:16>(v6234)
  t554 = extract<15:8>(v6234)
  t555 = extract<63:56>(v6481)
  t556 = extract<55:48>(v6481)
  t557 = extract<47:40>(v6481)
  t558 = extract<39:32>(v6481)
  t559 = extract<31:24>(v6481)
  t560 = extract<23:16>(v6481)
  t561 = extract<15:8>(v6481)
  t562 = extract<63:56>(v6232)
  t563 = extract<55:48>(v6232)
  t564 = extract<47:40>(v6232)
  t565 = extract<39:32>(v6232)
  t566 = extract<31:24>(v5772)
  t567 = extract<23:16>(v5772)
  t568 = extract<15:8>(v5772)
  t569 = extract<63:56>(v6586)
  t570 = extract<55:48>(v6586)
  t571 = extract<47:40>(v6586)
  t572 = extract<39:32>(v6586)
  t573 = extract<31:24>(v6586)
  t574 = extract<23:16>(v6586)
  t575 = extract<15:8>(v6586)
  t576 = extract<63:56>(v6789)
  t577 = extract<55:48>(v6789)
  t578 = extract<47:40>(v6789)
  t579 = extract<39:32>(v6789)
  t580 = extract<31:24>(v6789)
  t581 = extract<23:16>(v6789)
  t582 = extract<15:8>(v6789)
  t583 = extract<63:56>(v6851)
  t584 = extract<55:48>(v6851)
  t585 = extract<47:40>(v6851)
  t586 = extract<39:32>(v6851)
  t587 = extract<31:24>(v6851)
  t588 = extract<23:16>(v6851)
  t589 = extract<15:8>(v6851)
  t590 = extract<63:56>(v6992)
  t591 = extract<55:48>(v6992)
  t592 = extract<47:40>(v6992)
  t593 = extract<39:32>(v6992)
  t594 = extract<31:24>(v6992)
  t595 = extract<23:16>(v6992)
  t596 = extract<15:8>(v6992)
  t597 = ((((v5529 == 1) ? 0x1 : 0x0) & ((v5601 == 1) ? 0x1 : 0x0)) & ((v5457 == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v7085)
  t599 = (v7086 & 0x1)
  t600 = extract<63:56>(v7182)
  t601 = extract<55:48>(v7182)
  t602 = extract<47:40>(v7182)
  t603 = extract<39:32>(v7182)
  t604 = extract<31:24>(v7182)
  t605 = extract<23:16>(v7182)
  t606 = extract<15:8>(v7182)
  t607 = extract<63:56>(v7172)
  t608 = extract<55:48>(v7172)
  t609 = extract<47:40>(v7172)
  t610 = extract<39:32>(v7172)
  t611 = extract<31:24>(v7172)
  t612 = extract<23:16>(v7172)
  t613 = extract<15:8>(v7172)
  t614 = extract<63:56>(v7222)
  t615 = extract<55:48>(v7222)
  t616 = extract<47:40>(v7222)
  t617 = extract<39:32>(v7222)
  t618 = extract<31:24>(v7222)
  t619 = extract<23:16>(v7222)
  t620 = extract<15:8>(v7222)
  t621 = concat(v7191, v7192, v7193, v7194, v7195, v7196, v7197, v7198, v7202, v7203, v7204, v7205, v7206, v7207, v7208, v7209)
  t622 = extract<63:56>(v7523)
  t623 = extract<55:48>(v7523)
  t624 = extract<47:40>(v7523)
  t625 = extract<39:32>(v7523)
  t626 = extract<31:24>(v7523)
  t627 = extract<23:16>(v7523)
  t628 = extract<15:8>(v7523)
  t629 = extract<63:56>(v7481)
  t630 = extract<55:48>(v7481)
  t631 = extract<47:40>(v7481)
  t632 = extract<39:32>(v7481)
  t633 = extract<31:24>(v7481)
  t634 = extract<23:16>(v7481)
  t635 = extract<15:8>(v7481)
  t636 = extract<63:56>(v7515)
  t637 = extract<55:48>(v7515)
  t638 = extract<47:40>(v7515)
  t639 = extract<39:32>(v7515)
  t640 = extract<31:24>(v7515)
  t641 = extract<23:16>(v7515)
  t642 = extract<15:8>(v7515)
  t643 = (v7509 & v7659)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fc43d4: mov rax, qword ptr [r12]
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
    rdi = v2885;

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

    // 0x180f06f2c: imul r11, r13
    r11 = v3456;

    // 0x180f06f5e: mov rax, qword ptr [rbp - 0x10]
    rax = v2883;

    // 0x180f06f62: imul r9, rax
    r9 = v3518;

    // 0x180f06f9d: imul r11, r14
    r11 = v3578;

    // 0x180f06fb1: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3048;

    // 0x180f06fb8: sub rsi, r13
    rsi = v3608;

    // 0x180f06fcc: imul r11, rdx
    r11 = v3627;

    // 0x180f06fd0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2979;

    // 0x180f06fd7: sub rsi, r13
    rsi = v3650;

    // 0x180f06fdd: imul rsi, rax
    rsi = v3660;

    // 0x180f06ff3: add rsi, r11
    rsi = v3680;

    // 0x180f07021: imul r9, rdx
    r9 = v3745;

    // 0x180f0704b: imul r11, r14
    r11 = v3784;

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

    // 0x180f0730d: imul rdi, rax
    rdi = v4635;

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
    rdi = t62;

    // 0x180f0739e: sub r11, rdi
    r11 = t63;

    // 0x180f073ab: add r12, r11
    r12 = t64;

    // 0x180f073b2: add r12, rdi
    r12 = v4820;

    // 0x180f073bf: imul r10, qword ptr [rbp - 0x98]
    r10 = t65;

    // 0x180f073d1: mov rsi, r10
    rsi = v4860;

    // 0x180f073d4: xor rsi, rdx
    rsi = t66;

    // 0x180f073d7: imul rsi, rdx
    rsi = t67;

    // 0x180f073db: mov rcx, rsi
    rcx = v4875;

    // 0x180f073de: shr rcx, 0x3c
    rcx = t68;

    // 0x180f073e2: mov rax, rsi
    rax = v4875;

    // 0x180f073e5: shr rax, 0x20
    rax = t69;

    // 0x180f073e9: shr rax, cl
    rax = t70;

    // 0x180f073f6: mov r9, r10
    r9 = v4860;

    // 0x180f073f9: xor r9, r8
    r9 = t71;

    // 0x180f073fc: imul r9, r8
    r9 = t72;

    // 0x180f07400: mov rcx, r9
    rcx = v4915;

    // 0x180f07403: shr rcx, 0x3c
    rcx = t73;

    // 0x180f07407: mov r11, r9
    r11 = v4915;

    // 0x180f0740a: shr r11, 0x20
    r11 = t74;

    // 0x180f0740e: shr r11, cl
    r11 = t75;

    // 0x180f07411: xor rax, rsi
    rax = t76;

    // 0x180f07414: imul rax, rdx
    rax = t77;

    // 0x180f07418: xor r11, r9
    r11 = t78;

    // 0x180f0741b: imul r11, r8
    r11 = t79;

    // 0x180f0741f: xor r11, rax
    r11 = t80;

    // 0x180f0742c: xor rdx, r11
    rdx = t81;

    // 0x180f07439: mov r8, r10
    r8 = v4860;

    // 0x180f0743c: xor r8, rsi
    r8 = t82;

    // 0x180f0743f: imul r8, rsi
    r8 = t83;

    // 0x180f07443: mov rcx, r8
    rcx = v4993;

    // 0x180f07446: shr rcx, 0x3c
    rcx = t84;

    // 0x180f0744a: mov r9, r8
    r9 = v4993;

    // 0x180f0744d: shr r9, 0x20
    r9 = t85;

    // 0x180f07451: shr r9, cl
    r9 = t86;

    // 0x180f07454: xor r9, r8
    r9 = t87;

    // 0x180f07457: imul r9, rsi
    r9 = t88;

    // 0x180f0745b: xor r9, rax
    r9 = t89;

    // 0x180f07468: xor rsi, r9
    rsi = t90;

    // 0x180f07475: mov r9, r10
    r9 = v4860;

    // 0x180f07478: xor r9, r8
    r9 = t91;

    // 0x180f0747b: imul r9, r8
    r9 = t92;

    // 0x180f0747f: mov rcx, r9
    rcx = v5060;

    // 0x180f07482: shr rcx, 0x3c
    rcx = t93;

    // 0x180f07486: mov r11, r9
    r11 = v5060;

    // 0x180f07489: shr r11, 0x20
    r11 = t94;

    // 0x180f0748d: shr r11, cl
    r11 = t95;

    // 0x180f07490: or rsi, rdx
    rsi = t96;

    // 0x180f07493: xor r11, r9
    r11 = t97;

    // 0x180f07496: imul r11, r8
    r11 = t98;

    // 0x180f0749a: xor r11, rax
    r11 = t99;

    // 0x180f074a7: xor rcx, r11
    rcx = t100;

    // 0x180f074aa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2883;

    // 0x180f074c0: sub r15, r12
    r15 = t101;

    // 0x180f074ca: imul r15, rdx
    r15 = v5147;

    // 0x180f074ce: or rcx, rsi
    rcx = t102;

    // 0x180f074d6: sete cl
    rcx = t103;

    // 0x180f074d9: and ecx, edi
    rcx = t104;

    // 0x180f074db: mov rdi, rcx
    rdi = v5184;

    // 0x180f074ec: mov rsi, r10
    rsi = v4860;

    // 0x180f074ef: xor rsi, rdx
    rsi = t105;

    // 0x180f074f2: imul rsi, rdx
    rsi = t106;

    // 0x180f074f6: mov rcx, rsi
    rcx = v5215;

    // 0x180f074f9: shr rcx, 0x3c
    rcx = t107;

    // 0x180f074fd: mov r11, rsi
    r11 = v5215;

    // 0x180f07500: shr r11, 0x20
    r11 = t108;

    // 0x180f07504: shr r11, cl
    r11 = t109;

    // 0x180f07507: xor r11, rsi
    r11 = t110;

    // 0x180f0750a: imul r11, rdx
    r11 = t111;

    // 0x180f0750e: xor r11, rax
    r11 = t112;

    // 0x180f07511: sub r11, r12
    r11 = t113;

    // 0x180f07514: sub r11, r15
    r11 = t114;

    // 0x180f07521: add r9, r11
    r9 = t115;

    // 0x180f0752e: mov r14, qword ptr [rbp - 0x50]
    r14 = v2994;

    // 0x180f07532: mov rsi, r14
    rsi = v5290;

    // 0x180f07535: xor rsi, rdx
    rsi = t116;

    // 0x180f07538: imul rsi, rdx
    rsi = t117;

    // 0x180f0753c: mov rcx, rsi
    rcx = v5301;

    // 0x180f0753f: shr rcx, 0x3c
    rcx = t118;

    // 0x180f07543: mov rax, rsi
    rax = v5301;

    // 0x180f07546: shr rax, 0x20
    rax = t119;

    // 0x180f0754a: shr rax, cl
    rax = t120;

    // 0x180f0754d: xor rax, rsi
    rax = t121;

    // 0x180f0755a: mov r11, r14
    r11 = v5290;

    // 0x180f0755d: xor r11, rsi
    r11 = t122;

    // 0x180f07560: imul r11, rsi
    r11 = t123;

    // 0x180f07564: mov rcx, r11
    rcx = v5348;

    // 0x180f07567: shr rcx, 0x3c
    rcx = t124;

    // 0x180f0756b: mov r13, r11
    r13 = v5348;

    // 0x180f0756e: shr r13, 0x20
    r13 = t125;

    // 0x180f07572: shr r13, cl
    r13 = t126;

    // 0x180f07575: imul rax, rdx
    rax = t127;

    // 0x180f07579: xor r13, r11
    r13 = t128;

    // 0x180f0757c: imul r13, rsi
    r13 = t129;

    // 0x180f07580: imul r9, rdi
    r9 = t130;

    // 0x180f07584: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3549;

    // 0x180f0758a: lea rdx, [r15 + r9]
    rdx = t131;

    // 0x180f0758e: add rdx, r12
    rdx = t132;

    // 0x180f0759b: sub rsi, rdx
    rsi = t133;

    // 0x180f075a5: imul rsi, rcx
    rsi = v5417;

    // 0x180f075a9: xor rax, r13
    rax = t134;

    // 0x180f075c7: mov rax, r14
    rax = v5290;

    // 0x180f075ca: xor rax, rdi
    rax = t135;

    // 0x180f075cd: imul rax, rdi
    rax = t136;

    // 0x180f075d1: mov rcx, rax
    rcx = v5474;

    // 0x180f075d4: shr rcx, 0x3c
    rcx = t137;

    // 0x180f075d8: mov r11, rax
    r11 = v5474;

    // 0x180f075db: shr r11, 0x20
    r11 = t138;

    // 0x180f075df: shr r11, cl
    r11 = t139;

    // 0x180f075e2: xor r11, rax
    r11 = t140;

    // 0x180f075e5: imul r11, rdi
    r11 = t141;

    // 0x180f075e9: xor r11, r13
    r11 = t142;

    // 0x180f07607: mov rdi, r14
    rdi = v5290;

    // 0x180f0760a: xor rdi, rax
    rdi = t143;

    // 0x180f0760d: imul rdi, rax
    rdi = t144;

    // 0x180f07611: mov rcx, rdi
    rcx = v5546;

    // 0x180f07614: shr rcx, 0x3c
    rcx = t145;

    // 0x180f07618: mov r11, rdi
    r11 = v5546;

    // 0x180f0761b: shr r11, 0x20
    r11 = t146;

    // 0x180f0761f: shr r11, cl
    r11 = t147;

    // 0x180f07622: xor r11, rdi
    r11 = t148;

    // 0x180f07625: imul r11, rax
    r11 = t149;

    // 0x180f07629: xor r11, r13
    r11 = t150;

    // 0x180f07643: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3875;

    // 0x180f07647: mov r8, qword ptr [rax + rcx]
    r8 = v3396;

    // 0x180f0764b: sete bl
    rbx = t151;

    // 0x180f0765b: mov rax, r14
    rax = v5290;

    // 0x180f0765e: xor rax, rdi
    rax = t152;

    // 0x180f07661: imul rax, rdi
    rax = t153;

    // 0x180f07665: mov rcx, rax
    rcx = v5626;

    // 0x180f07668: shr rcx, 0x3c
    rcx = t154;

    // 0x180f0766c: mov r11, rax
    r11 = v5626;

    // 0x180f0766f: shr r11, 0x20
    r11 = t155;

    // 0x180f07673: shr r11, cl
    r11 = t156;

    // 0x180f07676: xor r11, rax
    r11 = t157;

    // 0x180f07679: imul r11, rdi
    r11 = t158;

    // 0x180f0767d: xor r11, r13
    r11 = t159;

    // 0x180f07684: sub r11, r12
    r11 = t160;

    // 0x180f07687: sub r11, r15
    r11 = t161;

    // 0x180f0768a: sub r11, r9
    r11 = t162;

    // 0x180f0768d: sub r11, rsi
    r11 = t163;

    // 0x180f0769a: add rdi, r11
    rdi = t164;

    // 0x180f0769d: add rdx, qword ptr [rbp - 0x90]
    rdx = t165;

    // 0x180f076a4: add rdx, rsi
    rdx = t166;

    // 0x180f076b1: add rsi, rdx
    rsi = t167;

    // 0x180f076b4: mov cl, byte ptr [rbp - 0x20]
    rcx = t168;

    // 0x180f076b7: and cl, byte ptr [rbp - 0x28]
    rcx = t169;

    // 0x180f076ba: and cl, bl
    rcx = t170;

    // 0x180f076bc: movzx ecx, cl
    rcx = t171;

    // 0x180f076bf: and ecx, dword ptr [rbp - 0x60]
    rcx = t172;

    // 0x180f076c2: imul rdi, rcx
    rdi = t173;

    // 0x180f076c6: mov r13, rcx
    r13 = v5773;

    // 0x180f076c9: add rsi, rdi
    rsi = t174;

    // 0x180f076cc: mov rax, rsi
    rax = v5786;

    // 0x180f076d6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2805;

    // 0x180f076da: sub rbx, r14
    rbx = t175;

    // 0x180f076dd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4232;

    // 0x180f076e1: imul rdx, rbx
    rdx = t176;

    // 0x180f076e5: lea rcx, [rdx + r14]
    rcx = t177;

    // 0x180f076e9: sub r8, rcx
    r8 = t178;

    // 0x180f076ec: imul r8, qword ptr [rbp - 0x18]
    r8 = v5825;

    // 0x180f076f1: add rcx, r8
    rcx = t179;

    // 0x180f076f4: add r8, rdx
    r8 = t180;

    // 0x180f076f7: sub rbx, r8
    rbx = t181;

    // 0x180f076fa: neg r8
    r8 = t182;

    // 0x180f0770b: mov rsi, r8
    rsi = v5861;

    // 0x180f0770e: sub rsi, r14
    rsi = t183;

    // 0x180f07711: add rsi, rdx
    rsi = t184;

    // 0x180f07714: mov r11, qword ptr [rbp - 0x80]
    r11 = v4784;

    // 0x180f07718: mov rdx, r11
    rdx = v5896;

    // 0x180f0771f: sub rsi, rdx
    rsi = v5888;

    // 0x180f0772c: add rdi, rsi
    rdi = t185;

    // 0x180f0772f: mov r15, qword ptr [rbp - 0x78]
    r15 = v5155;

    // 0x180f07733: imul rdi, r15
    rdi = v5914;

    // 0x180f07737: lea rsi, [rdx + rdi]
    rsi = v5924;

    // 0x180f0773b: add rcx, rsi
    rcx = t186;

    // 0x180f0773e: sub rbx, rsi
    rbx = t187;

    // 0x180f07741: sub r8, rdx
    r8 = v5861;

    // 0x180f07744: sub r8, rdi
    r8 = t188;

    // 0x180f07747: mov rdx, rbx
    rdx = v5938;

    // 0x180f0774a: mov r12, qword ptr [rbp - 0x70]
    r12 = v5184;

    // 0x180f0774e: imul rdx, r12
    rdx = t189;

    // 0x180f07752: add rcx, rdx
    rcx = t190;

    // 0x180f07755: sub r8, rdx
    r8 = t191;

    // 0x180f07758: sub rbx, rdx
    rbx = t192;

    // 0x180f0775b: mov r9, qword ptr [rbp - 0x10]
    r9 = v5425;

    // 0x180f0775f: imul r8, r9
    r8 = v5978;

    // 0x180f07763: add rcx, r8
    rcx = t193;

    // 0x180f07766: mov rdx, rbx
    rdx = v5986;

    // 0x180f07769: sub rdx, r8
    rdx = t194;

    // 0x180f0776c: imul rdx, r13
    rdx = t195;

    // 0x180f07770: add rdx, rcx
    rdx = t196;

    // 0x180f07773: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x180f0778b: mov rax, qword ptr [rbp - 0x40]
    rax = v2953;

    // 0x180f0778f: imul rsi, rax
    rsi = t197;

    // 0x180f07793: mov r14, qword ptr [rbp - 0x108]
    r14 = v3035;

    // 0x180f0779a: sub rax, r14
    rax = t198;

    // 0x180f077a8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2929;

    // 0x180f077ac: or rdi, rdx
    rdi = v6085;

    // 0x180f077b3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4232;

    // 0x180f077bc: mov rbx, r11
    rbx = v5896;

    // 0x180f077c3: mov r11, r12
    r11 = v5964;

    // 0x180f077c6: or r11, r15
    r11 = t199;

    // 0x180f077cd: sub rsi, r14
    rsi = t200;

    // 0x180f077d0: sub rsi, rdi
    rsi = v6154;

    // 0x180f077d3: imul rsi, r11
    rsi = t201;

    // 0x180f077d7: add rsi, rdi
    rsi = v6170;

    // 0x180f077da: mov rdi, r14
    rdi = v6062;

    // 0x180f077dd: add rdi, rsi
    rdi = t202;

    // 0x180f077e0: sub rax, rsi
    rax = t203;

    // 0x180f077e3: neg rsi
    rsi = t204;

    // 0x180f077e6: imul rsi, r9
    rsi = v6200;

    // 0x180f077ea: add rdi, rsi
    rdi = t205;

    // 0x180f077ed: sub rax, rsi
    rax = t206;

    // 0x180f077f0: imul rax, r13
    rax = t207;

    // 0x180f077f4: mov r11, r13
    r11 = v5784;

    // 0x180f077f7: add rax, rdi
    rax = t208;

    // 0x180f077fa: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x180f07805: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2966;

    // 0x180f0780c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4176;

    // 0x180f07813: sub rdi, r14
    rdi = v6255;

    // 0x180f07816: mov rsi, rdi
    rsi = v6259;

    // 0x180f07819: imul rsi, rcx
    rsi = t209;

    // 0x180f0781d: lea rax, [rsi + r14]
    rax = v6269;

    // 0x180f07821: mov rcx, r14
    rcx = v6257;

    // 0x180f07824: mov r14, qword ptr [rbp - 0x100]
    r14 = v3396;

    // 0x180f0782b: sub r14, rax
    r14 = t210;

    // 0x180f0782e: mov r12, qword ptr [rbp - 0x18]
    r12 = v4615;

    // 0x180f07832: imul r14, r12
    r14 = v6279;

    // 0x180f07836: add rax, r14
    rax = t211;

    // 0x180f07839: add r14, rsi
    r14 = t212;

    // 0x180f0783c: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2979;

    // 0x180f07843: sub r13, r14
    r13 = t213;

    // 0x180f07846: sub r13, rcx
    r13 = v6311;

    // 0x180f07849: sub r10, r14
    r10 = t214;

    // 0x180f0784c: sub r10, rcx
    r10 = v6327;

    // 0x180f0784f: sub rdi, r14
    rdi = t215;

    // 0x180f07852: mov rsi, rdi
    rsi = v6343;

    // 0x180f07859: sub r13, rsi
    r13 = v6319;

    // 0x180f0785c: imul r13, r15
    r13 = v6357;

    // 0x180f07860: sub r10, rsi
    r10 = v6335;

    // 0x180f07863: add rsi, r13
    rsi = v6365;

    // 0x180f07866: sub r10, r13
    r10 = t216;

    // 0x180f07869: add rax, rsi
    rax = t217;

    // 0x180f0786c: add r14, rsi
    r14 = t218;

    // 0x180f0786f: sub rdi, rsi
    rdi = t219;

    // 0x180f07872: mov r15, qword ptr [rbp - 0x70]
    r15 = v5184;

    // 0x180f07876: imul r10, r15
    r10 = t220;

    // 0x180f0787a: add rax, r10
    rax = t221;

    // 0x180f0787d: add r14, r10
    r14 = t222;

    // 0x180f07880: sub rdi, r10
    rdi = t223;

    // 0x180f07883: neg r14
    r14 = t224;

    // 0x180f07886: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5425;

    // 0x180f0788a: imul r14, rcx
    r14 = v6447;

    // 0x180f0788e: add rax, r14
    rax = t225;

    // 0x180f07891: sub rdi, r14
    rdi = t226;

    // 0x180f07894: imul rdi, r11
    rdi = t227;

    // 0x180f07898: add rdi, rax
    rdi = t228;

    // 0x180f078b0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2994;

    // 0x180f078b4: sub rdi, rax
    rdi = t229;

    // 0x180f078c1: add rsi, rdi
    rsi = t230;

    // 0x180f078d1: mov rbx, r11
    rbx = v6232;

    // 0x180f078db: or r11, rcx
    r11 = t231;

    // 0x180f078de: mov rax, rcx
    rax = v6455;

    // 0x180f078e1: or rdx, qword ptr [rbp - 0xb8]
    rdx = v2853;

    // 0x180f078e8: or rdx, r11
    rdx = v6552;

    // 0x180f078eb: or rdx, r15
    rdx = t232;

    // 0x180f078ee: imul rsi, rdx
    rsi = t233;

    // 0x180f078f2: add rdi, rsi
    rdi = t234;

    // 0x180f078fc: mov r10, r9
    r10 = v6242;

    // 0x180f078ff: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4573;

    // 0x180f07906: imul r14, r12
    r14 = v6607;

    // 0x180f0790a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4520;

    // 0x180f07911: add rsi, r14
    rsi = t235;

    // 0x180f07914: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4490;

    // 0x180f0791b: sub rcx, rsi
    rcx = t236;

    // 0x180f07928: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t237;

    // 0x180f07930: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4554;

    // 0x180f07937: add rsi, r12
    rsi = t238;

    // 0x180f0793a: sub rsi, r14
    rsi = t239;

    // 0x180f0793d: mov r9, qword ptr [rbp - 0x110]
    r9 = v3022;

    // 0x180f07944: add r12, r9
    r12 = t240;

    // 0x180f07947: sub r12, r14
    r12 = t241;

    // 0x180f0794a: add r14, qword ptr [rbp - 0xf8]
    r14 = t242;

    // 0x180f07951: mov r13, qword ptr [rbp - 0x80]
    r13 = v4784;

    // 0x180f07955: mov rdi, r13
    rdi = v6683;

    // 0x180f0795c: sub rsi, rdi
    rsi = v6649;

    // 0x180f0795f: sub r12, rdi
    r12 = v6667;

    // 0x180f07962: sub rcx, rdi
    rcx = v6625;

    // 0x180f07965: add r14, rdi
    r14 = v6675;

    // 0x180f07968: mov r8, qword ptr [rbp - 0x38]
    r8 = v6136;

    // 0x180f0796c: imul rsi, r8
    rsi = t243;

    // 0x180f07970: mov rdi, r12
    rdi = v6699;

    // 0x180f07973: sub rdi, rsi
    rdi = t244;

    // 0x180f07976: sub rcx, rsi
    rcx = t245;

    // 0x180f07979: add r14, rsi
    r14 = t246;

    // 0x180f0797c: imul rdi, rax
    rdi = v6731;

    // 0x180f07980: sub rcx, rdi
    rcx = t247;

    // 0x180f07983: add r14, rdi
    r14 = t248;

    // 0x180f07990: add rsi, r14
    rsi = t249;

    // 0x180f07993: imul rcx, rbx
    rcx = t250;

    // 0x180f07997: add rsi, rcx
    rsi = t251;

    // 0x180f079ab: mov r14, qword ptr [rbp - 0x48]
    r14 = v4611;

    // 0x180f079c2: imul rdi, rdx
    rdi = t252;

    // 0x180f079d3: add rcx, rdi
    rcx = t253;

    // 0x180f079f4: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3048;

    // 0x180f07a0f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6094;

    // 0x180f07a13: or rbx, r13
    rbx = v6683;

    // 0x180f07a1a: sub rsi, rbx
    rsi = v6883;

    // 0x180f07a23: imul rsi, r8
    rsi = t254;

    // 0x180f07a27: sub rdi, rsi
    rdi = t255;

    // 0x180f07a2a: sub rdi, rbx
    rdi = v6946;

    // 0x180f07a2d: imul rdi, r11
    rdi = t256;

    // 0x180f07a31: add rbx, rcx
    rbx = v6872;

    // 0x180f07a34: add rbx, rsi
    rbx = t257;

    // 0x180f07a41: add rax, rbx
    rax = t258;

    // 0x180f07a44: add rax, rdi
    rax = t259;

    // 0x180f07a5b: mov rax, qword ptr [rbp - 0x120]
    rax = v3087;

    // 0x180f07a6f: mov r9, qword ptr [rbp - 0x128]
    r9 = v3074;

    // 0x180f07a89: mov al, byte ptr [rbp - 0x20]
    rax = t260;

    // 0x180f07a8c: and al, byte ptr [rbp - 1]
    rax = t261;

    // 0x180f07a8f: and al, byte ptr [rbp - 0x28]
    rax = t262;

    // 0x180f07a92: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3549;

    // 0x180f07a99: movzx eax, al
    rax = t263;

    // 0x180f07a9c: and eax, ecx
    rax = t264;

    // 0x180f07a9e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2853;

    // 0x180f07aae: or rcx, r14
    rcx = v7078;

    // 0x180f07ab1: or rcx, rax
    rcx = t265;

    // 0x180f07ab4: or rcx, r15
    rcx = t266;

    // 0x180f07ab7: mov rax, rcx
    rax = v7129;

    // 0x180f07aba: mul rdx
    rax = t267;
    rdx = t268;

    // 0x180f07abd: imul r9, rcx
    r9 = t269;

    // 0x180f07ac1: or rdx, r9
    rdx = t270;

    // 0x180f07ac4: add rax, rsi
    rax = t271;

    // 0x180f07ac7: adc rdx, rdi
    rdx = t272;

    // 0x180f07ad4: add rcx, rax
    rcx = t273;

    // 0x180f07ae1: adc rax, rdx
    rax = t274;

    // 0x180f07b03: add rax, qword ptr [rbp - 0x30]
    rax = t275;

    // 0x180f07b0e: mov r12, r10
    r12 = v6605;

    // 0x180f07b1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4232;

    // 0x180f07b1f: imul rax, rcx
    rax = t276;

    // 0x180f07b2d: imul rdx, rcx
    rdx = t277;

    // 0x180f07b3b: add rcx, rdx
    rcx = t278;

    // 0x180f07b3e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7259;

    // 0x180f07b43: sub rdx, rcx
    rdx = t279;

    // 0x180f07b50: add rsi, rdx
    rsi = t280;

    // 0x180f07b57: sub rdx, rsi
    rdx = v7271;

    // 0x180f07b64: add rdi, rdx
    rdi = t281;

    // 0x180f07b67: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7303;

    // 0x180f07b6c: sub rdx, rdi
    rdx = t282;

    // 0x180f07b79: add r9, rdx
    r9 = t283;

    // 0x180f07b7c: imul r9, r15
    r9 = t284;

    // 0x180f07b80: sub rdx, r9
    rdx = t285;

    // 0x180f07b8d: add r10, rdx
    r10 = t286;

    // 0x180f07b90: imul r10, qword ptr [rbp - 0x10]
    r10 = v7347;

    // 0x180f07b95: sub rdx, r10
    rdx = t287;

    // 0x180f07ba2: add r11, rdx
    r11 = t288;

    // 0x180f07ba5: imul r11, qword ptr [rbp - 0xc0]
    r11 = t289;

    // 0x180f07bad: add rax, qword ptr [rbp - 0x118]
    rax = t290;

    // 0x180f07bb4: add rax, rcx
    rax = t291;

    // 0x180f07bb7: add rax, rsi
    rax = v7389;

    // 0x180f07bba: add rax, rdi
    rax = t292;

    // 0x180f07bbd: add rax, r9
    rax = t293;

    // 0x180f07bc0: add rax, r10
    rax = t294;

    // 0x180f07bc3: add rax, r11
    rax = t295;

    // 0x180f07bd0: add rcx, rax
    rcx = t296;

    // 0x180f07bd3: add rcx, qword ptr [rbp - 0xc8]
    rcx = t297;

    // 0x180f07be1: pop rbp
    rbp = v2057;

    // 0x1803cef2b: mov rsp, r12
    rsp = v7241;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6022;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6234;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6481;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6586;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6789;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6851;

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
    rax = v6992;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t298;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7497;

    // 0x18014a178: mov rax, rcx
    rax = v7495;

    // 0x18014a185: mov rsi, rcx
    rsi = v7495;

    // 0x18014a188: imul rsi, r11
    rsi = t299;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7604;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t300;

    // 0x18014a193: mov rcx, rsi
    rcx = v7604;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t301;

    // 0x18014a19a: shr rdx, cl
    rdx = t302;

    // 0x18014a19d: xor rdx, rsi
    rdx = t303;

    // 0x18014a1a0: imul rdx, r11
    rdx = t304;

    // 0x18014a1a4: xor rdx, rax
    rdx = t305;

    // 0x18014a1b1: imul rax, rdx
    rax = t306;

    // 0x18014a1bf: xor rcx, rax
    rcx = t307;

    // 0x18014a1d1: imul rdx, rax
    rdx = t308;

    // 0x18014a1df: xor rsi, rdx
    rsi = t309;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7659;

    // 0x18014a1ea: mov rax, r11
    rax = v7689;

    // 0x18014a1ed: mul r10
    rax = t310;
    rdx = t311;

    // 0x18014a1f0: div r8
    rax = t312;
    rdx = t313;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee7f = t321;
    *(uint8_t*)0x7fff001fee7e = t322;
    *(uint8_t*)0x7fff001fee7d = t323;
    *(uint8_t*)0x7fff001fee7c = t324;
    *(uint8_t*)0x7fff001fee7b = t325;
    *(uint8_t*)0x7fff001fee7a = t326;
    *(uint8_t*)0x7fff001fee79 = t327;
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
    *(uint8_t*)0x7fff001fee27 = t328;
    *(uint8_t*)0x7fff001fee26 = t329;
    *(uint8_t*)0x7fff001fee25 = t330;
    *(uint8_t*)0x7fff001fee24 = t331;
    *(uint8_t*)0x7fff001fee23 = t332;
    *(uint8_t*)0x7fff001fee22 = t333;
    *(uint8_t*)0x7fff001fee21 = t334;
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
    *(uint8_t*)0x7fff001feebf = t335;
    *(uint8_t*)0x7fff001feebe = t336;
    *(uint8_t*)0x7fff001feebd = t337;
    *(uint8_t*)0x7fff001feebc = t338;
    *(uint8_t*)0x7fff001feebb = t339;
    *(uint8_t*)0x7fff001feeba = t340;
    *(uint8_t*)0x7fff001feeb9 = t341;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t342;
    *(uint8_t*)0x7fff001feec6 = t343;
    *(uint8_t*)0x7fff001feec5 = t344;
    *(uint8_t*)0x7fff001feec4 = t345;
    *(uint8_t*)0x7fff001feec3 = t346;
    *(uint8_t*)0x7fff001feec2 = t347;
    *(uint8_t*)0x7fff001feec1 = t348;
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
    *(uint8_t*)0x7fff001feee7 = t349;
    *(uint8_t*)0x7fff001feee6 = t350;
    *(uint8_t*)0x7fff001feee5 = t351;
    *(uint8_t*)0x7fff001feee4 = t352;
    *(uint8_t*)0x7fff001feee3 = t353;
    *(uint8_t*)0x7fff001feee2 = t354;
    *(uint8_t*)0x7fff001feee1 = t355;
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
    *(uint8_t*)0x7fff001feeff = t356;
    *(uint8_t*)0x7fff001feefe = t357;
    *(uint8_t*)0x7fff001feefd = t358;
    *(uint8_t*)0x7fff001feefc = t359;
    *(uint8_t*)0x7fff001feefb = t360;
    *(uint8_t*)0x7fff001feefa = t361;
    *(uint8_t*)0x7fff001feef9 = t362;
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
    *(uint8_t*)0x7fff001fef0f = t363;
    *(uint8_t*)0x7fff001fef0e = t364;
    *(uint8_t*)0x7fff001fef0d = t365;
    *(uint8_t*)0x7fff001fef0c = t366;
    *(uint8_t*)0x7fff001fef0b = t367;
    *(uint8_t*)0x7fff001fef0a = t368;
    *(uint8_t*)0x7fff001fef09 = t369;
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
    *(uint8_t*)0x7fff001fef37 = t370;
    *(uint8_t*)0x7fff001fef36 = t371;
    *(uint8_t*)0x7fff001fef35 = t372;
    *(uint8_t*)0x7fff001fef34 = t373;
    *(uint8_t*)0x7fff001fef33 = t374;
    *(uint8_t*)0x7fff001fef32 = t375;
    *(uint8_t*)0x7fff001fef31 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef7f = t384;
    *(uint8_t*)0x7fff001fef7e = t385;
    *(uint8_t*)0x7fff001fef7d = t386;
    *(uint8_t*)0x7fff001fef7c = t387;
    *(uint8_t*)0x7fff001fef7b = t388;
    *(uint8_t*)0x7fff001fef7a = t389;
    *(uint8_t*)0x7fff001fef79 = t390;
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
    *(uint8_t*)0x7fff001fefbf = t391;
    *(uint8_t*)0x7fff001fefbe = t392;
    *(uint8_t*)0x7fff001fefbd = t393;
    *(uint8_t*)0x7fff001fefbc = t394;
    *(uint8_t*)0x7fff001fefbb = t395;
    *(uint8_t*)0x7fff001fefba = t396;
    *(uint8_t*)0x7fff001fefb9 = t397;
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

    // 0x1803c49af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fc43e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fc43f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f06c9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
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
    *(uint8_t*)0x7fff001fedff = t398;
    *(uint8_t*)0x7fff001fedfe = t399;
    *(uint8_t*)0x7fff001fedfd = t400;
    *(uint8_t*)0x7fff001fedfc = t401;
    *(uint8_t*)0x7fff001fedfb = t402;
    *(uint8_t*)0x7fff001fedfa = t403;
    *(uint8_t*)0x7fff001fedf9 = t404;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x180f06ce7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6c40666a61f23c67;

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
    *(bytes<0>*)<sym> = 0x6c40666a61f23c68;

    // 0x180f06d0b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x180f06d1c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe74e186ed0d83e0c;

    // 0x180f06d2d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xe74e186ed0d83e0b;

    // 0x180f06d39: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2929;

    // 0x180f06d49: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t405;
    *(uint8_t*)0x7fff001fedf6 = t406;
    *(uint8_t*)0x7fff001fedf5 = t407;
    *(uint8_t*)0x7fff001fedf4 = t408;
    *(uint8_t*)0x7fff001fedf3 = t409;
    *(uint8_t*)0x7fff001fedf2 = t410;
    *(uint8_t*)0x7fff001fedf1 = t411;
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x180f06d55: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t412;
    *(uint8_t*)0x7fff001fed9e = t413;
    *(uint8_t*)0x7fff001fed9d = t414;
    *(uint8_t*)0x7fff001fed9c = t415;
    *(uint8_t*)0x7fff001fed9b = t416;
    *(uint8_t*)0x7fff001fed9a = t417;
    *(uint8_t*)0x7fff001fed99 = t418;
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
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v2994;

    // 0x180f06d8f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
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
    *(uint8_t*)0x7fff001fed2f = t433;
    *(uint8_t*)0x7fff001fed2e = t434;
    *(uint8_t*)0x7fff001fed2d = t435;
    *(uint8_t*)0x7fff001fed2c = t436;
    *(uint8_t*)0x7fff001fed2b = t437;
    *(uint8_t*)0x7fff001fed2a = t438;
    *(uint8_t*)0x7fff001fed29 = t439;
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
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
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
    *(uint8_t*)0x7fff001fed37 = 0x82;
    *(uint8_t*)0x7fff001fed36 = 0xe2;
    *(uint8_t*)0x7fff001fed35 = 0x6c;
    *(uint8_t*)0x7fff001fed34 = 0x55;
    *(uint8_t*)0x7fff001fed33 = 0x1e;
    *(uint8_t*)0x7fff001fed32 = 0xd0;
    *(uint8_t*)0x7fff001fed31 = 0x38;
    *(uint64_t*)0x7fff001fed30 = v3396;

    // 0x180f06efb: mov qword ptr [r11 + r9], rbx
    *(uint8_t*)0x7fff001fed07 = 0x82;
    *(uint8_t*)0x7fff001fed06 = 0xe2;
    *(uint8_t*)0x7fff001fed05 = 0x6c;
    *(uint8_t*)0x7fff001fed04 = 0x55;
    *(uint8_t*)0x7fff001fed03 = 0x1e;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0x38;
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
    *(bytes<0>*)<sym> = 0xff67f215ccf3448;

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
    *(uint8_t*)0x18033103f = 0x0;
    *(uint8_t*)0x18033103e = 0x0;
    *(uint8_t*)0x18033103d = 0x0;
    *(uint8_t*)0x18033103c = 0x0;
    *(uint8_t*)0x18033103b = 0x0;
    *(uint8_t*)0x18033103a = 0x0;
    *(uint8_t*)0x180331039 = 0x0;
    *(uint64_t*)0x180331038 = v3705;

    // 0x180f07087: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t447;
    *(uint8_t*)0x7fff001fee06 = t448;
    *(uint8_t*)0x7fff001fee05 = t449;
    *(uint8_t*)0x7fff001fee04 = t450;
    *(uint8_t*)0x7fff001fee03 = t451;
    *(uint8_t*)0x7fff001fee02 = t452;
    *(uint8_t*)0x7fff001fee01 = t453;
    *(uint64_t*)0x7fff001fee00 = v3875;

    // 0x180f0717a: cmp r14, rcx
    *(bytes<0>*)<sym> = t454;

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
    *(bytes<0>*)<sym> = t455;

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
    *(uint8_t*)0x7fff001fed4f = t456;
    *(uint8_t*)0x7fff001fed4e = t457;
    *(uint8_t*)0x7fff001fed4d = t458;
    *(uint8_t*)0x7fff001fed4c = t459;
    *(uint8_t*)0x7fff001fed4b = t460;
    *(uint8_t*)0x7fff001fed4a = t461;
    *(uint8_t*)0x7fff001fed49 = t462;
    *(uint64_t*)0x7fff001fed48 = v4490;

    // 0x180f072b6: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t463;
    *(uint8_t*)0x7fff001fedde = t464;
    *(uint8_t*)0x7fff001feddd = t465;
    *(uint8_t*)0x7fff001feddc = t466;
    *(uint8_t*)0x7fff001feddb = t467;
    *(uint8_t*)0x7fff001fedda = t468;
    *(uint8_t*)0x7fff001fedd9 = t469;
    *(uint64_t*)0x7fff001fedd8 = v4232;

    // 0x180f072be: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t470;
    *(uint8_t*)0x7fff001fed56 = t471;
    *(uint8_t*)0x7fff001fed55 = t472;
    *(uint8_t*)0x7fff001fed54 = t473;
    *(uint8_t*)0x7fff001fed53 = t474;
    *(uint8_t*)0x7fff001fed52 = t475;
    *(uint8_t*)0x7fff001fed51 = t476;
    *(uint64_t*)0x7fff001fed50 = v4520;

    // 0x180f072c8: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v4535;

    // 0x180f072d2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t484;
    *(uint8_t*)0x7fff001fed66 = t485;
    *(uint8_t*)0x7fff001fed65 = t486;
    *(uint8_t*)0x7fff001fed64 = t487;
    *(uint8_t*)0x7fff001fed63 = t488;
    *(uint8_t*)0x7fff001fed62 = t489;
    *(uint8_t*)0x7fff001fed61 = t490;
    *(uint64_t*)0x7fff001fed60 = v4554;

    // 0x180f072dc: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v4573;

    // 0x180f072ec: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x34;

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
    *(uint8_t*)0x7fff001fedef = 0xf9;
    *(uint8_t*)0x7fff001fedee = 0xea;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0xc2;
    *(uint8_t*)0x7fff001fedea = 0x1a;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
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

    // 0x180f074d9: and ecx, edi
    *(bytes<0>*)<sym> = t498;

    // 0x180f074de: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t499;
    *(uint8_t*)0x7fff001fedc6 = t500;
    *(uint8_t*)0x7fff001fedc5 = t501;
    *(uint8_t*)0x7fff001fedc4 = t502;
    *(uint8_t*)0x7fff001fedc3 = t503;
    *(uint8_t*)0x7fff001fedc2 = t504;
    *(uint8_t*)0x7fff001fedc1 = t505;
    *(uint64_t*)0x7fff001fedc0 = v5184;

    // 0x180f075a1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5425;

    // 0x180f075b6: cmp rax, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x180f075f6: cmp r11, rax
    *(bytes<0>*)<sym> = t507;

    // 0x180f07636: cmp r11, rax
    *(bytes<0>*)<sym> = t508;

    // 0x180f0764e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t509;
    *(uint8_t*)0x7fff001fee2f = t509;

    // 0x180f07680: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t510;
    *(uint8_t*)0x7fff001fee06 = t511;
    *(uint8_t*)0x7fff001fee05 = t512;
    *(uint8_t*)0x7fff001fee04 = t513;
    *(uint8_t*)0x7fff001fee03 = t514;
    *(uint8_t*)0x7fff001fee02 = t515;
    *(uint8_t*)0x7fff001fee01 = t516;
    *(uint64_t*)0x7fff001fee00 = v5666;

    // 0x180f076bc: movzx ecx, cl
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x180f076bf: and ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t519;

    // 0x180f076cf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t520;
    *(uint8_t*)0x7fff001fed6e = t521;
    *(uint8_t*)0x7fff001fed6d = t522;
    *(uint8_t*)0x7fff001fed6c = t523;
    *(uint8_t*)0x7fff001fed6b = t524;
    *(uint8_t*)0x7fff001fed6a = t525;
    *(uint8_t*)0x7fff001fed69 = t526;
    *(uint64_t*)0x7fff001fed68 = v5786;

    // 0x180f0777a: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v5794;

    // 0x180f0777d: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t534;
    *(uint8_t*)0x7fff001fee7e = t535;
    *(uint8_t*)0x7fff001fee7d = t536;
    *(uint8_t*)0x7fff001fee7c = t537;
    *(uint8_t*)0x7fff001fee7b = t538;
    *(uint8_t*)0x7fff001fee7a = t539;
    *(uint8_t*)0x7fff001fee79 = t540;
    *(uint64_t*)0x7fff001fee78 = v6022;

    // 0x180f077a1: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6072;

    // 0x180f077af: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6094;

    // 0x180f077c9: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v6136;

    // 0x180f07801: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t548;
    *(uint8_t*)0x7fff001feebe = t549;
    *(uint8_t*)0x7fff001feebd = t550;
    *(uint8_t*)0x7fff001feebc = t551;
    *(uint8_t*)0x7fff001feebb = t552;
    *(uint8_t*)0x7fff001feeba = t553;
    *(uint8_t*)0x7fff001feeb9 = t554;
    *(uint64_t*)0x7fff001feeb8 = v6234;

    // 0x180f0789b: mov qword ptr [r9 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t555;
    *(uint8_t*)0x7fff001feec6 = t556;
    *(uint8_t*)0x7fff001feec5 = t557;
    *(uint8_t*)0x7fff001feec4 = t558;
    *(uint8_t*)0x7fff001feec3 = t559;
    *(uint8_t*)0x7fff001feec2 = t560;
    *(uint8_t*)0x7fff001feec1 = t561;
    *(uint64_t*)0x7fff001feec0 = v6481;

    // 0x180f078d4: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t562;
    *(uint8_t*)0x7fff001fed76 = t563;
    *(uint8_t*)0x7fff001fed75 = t564;
    *(uint8_t*)0x7fff001fed74 = t565;
    *(uint8_t*)0x7fff001fed73 = t566;
    *(uint8_t*)0x7fff001fed72 = t567;
    *(uint8_t*)0x7fff001fed71 = t568;
    *(uint64_t*)0x7fff001fed70 = v6232;

    // 0x180f078f5: mov qword ptr [r9 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t569;
    *(uint8_t*)0x7fff001feefe = t570;
    *(uint8_t*)0x7fff001feefd = t571;
    *(uint8_t*)0x7fff001feefc = t572;
    *(uint8_t*)0x7fff001feefb = t573;
    *(uint8_t*)0x7fff001feefa = t574;
    *(uint8_t*)0x7fff001feef9 = t575;
    *(uint64_t*)0x7fff001feef8 = v6586;

    // 0x180f0799a: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t576;
    *(uint8_t*)0x7fff001fef0e = t577;
    *(uint8_t*)0x7fff001fef0d = t578;
    *(uint8_t*)0x7fff001fef0c = t579;
    *(uint8_t*)0x7fff001fef0b = t580;
    *(uint8_t*)0x7fff001fef0a = t581;
    *(uint8_t*)0x7fff001fef09 = t582;
    *(uint64_t*)0x7fff001fef08 = v6789;

    // 0x180f079d6: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t583;
    *(uint8_t*)0x7fff001fef3e = t584;
    *(uint8_t*)0x7fff001fef3d = t585;
    *(uint8_t*)0x7fff001fef3c = t586;
    *(uint8_t*)0x7fff001fef3b = t587;
    *(uint8_t*)0x7fff001fef3a = t588;
    *(uint8_t*)0x7fff001fef39 = t589;
    *(uint64_t*)0x7fff001fef38 = v6851;

    // 0x180f07a47: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v6992;

    // 0x180f07a99: movzx eax, al
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x180f07a9c: and eax, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x180f07ae4: mov qword ptr [r10 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t600;
    *(uint8_t*)0x7fff001fefce = t601;
    *(uint8_t*)0x7fff001fefcd = t602;
    *(uint8_t*)0x7fff001fefcc = t603;
    *(uint8_t*)0x7fff001fefcb = t604;
    *(uint8_t*)0x7fff001fefca = t605;
    *(uint8_t*)0x7fff001fefc9 = t606;
    *(uint64_t*)0x7fff001fefc8 = v7182;

    // 0x180f07aeb: mov qword ptr [r10 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t607;
    *(uint8_t*)0x7fff001fefc6 = t608;
    *(uint8_t*)0x7fff001fefc5 = t609;
    *(uint8_t*)0x7fff001fefc4 = t610;
    *(uint8_t*)0x7fff001fefc3 = t611;
    *(uint8_t*)0x7fff001fefc2 = t612;
    *(uint8_t*)0x7fff001fefc1 = t613;
    *(uint64_t*)0x7fff001fefc0 = v7172;

    // 0x180f07b07: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t614;
    *(uint8_t*)0x7fff001fefde = t615;
    *(uint8_t*)0x7fff001fefdd = t616;
    *(uint8_t*)0x7fff001fefdc = t617;
    *(uint8_t*)0x7fff001fefdb = t618;
    *(uint8_t*)0x7fff001fefda = t619;
    *(uint8_t*)0x7fff001fefd9 = t620;
    *(uint64_t*)0x7fff001fefd8 = v7222;

    // 0x1803cef2e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x1803cef33;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t621;

    // 0x1803cef3b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x1803cef40;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t622;
    *(uint8_t*)0x7fff001feff6 = t623;
    *(uint8_t*)0x7fff001feff5 = t624;
    *(uint8_t*)0x7fff001feff4 = t625;
    *(uint8_t*)0x7fff001feff3 = t626;
    *(uint8_t*)0x7fff001feff2 = t627;
    *(uint8_t*)0x7fff001feff1 = t628;
    *(uint64_t*)0x7fff001feff0 = v7523;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t629;
    *(uint8_t*)0x7fff001fefee = t630;
    *(uint8_t*)0x7fff001fefed = t631;
    *(uint8_t*)0x7fff001fefec = t632;
    *(uint8_t*)0x7fff001fefeb = t633;
    *(uint8_t*)0x7fff001fefea = t634;
    *(uint8_t*)0x7fff001fefe9 = t635;
    *(uint64_t*)0x7fff001fefe8 = v7481;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t636;
    *(uint8_t*)0x7fff001fefe6 = t637;
    *(uint8_t*)0x7fff001fefe5 = t638;
    *(uint8_t*)0x7fff001fefe4 = t639;
    *(uint8_t*)0x7fff001fefe3 = t640;
    *(uint8_t*)0x7fff001fefe2 = t641;
    *(uint8_t*)0x7fff001fefe1 = t642;
    *(uint64_t*)0x7fff001fefe0 = v7515;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7509;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t643;
```
