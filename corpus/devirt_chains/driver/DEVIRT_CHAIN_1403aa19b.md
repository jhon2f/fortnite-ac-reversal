# Devirtualized pseudocode — chain driver_1403aa19b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa19b` |
| seed | `0x6b99a921e40c7775` |
| insns_emulated | `3358` |
| expected_insns | `844` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb390192e4a4b8a12` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 820 |
| raw mem_writes | 6051 |
| stmts after lifting | 2105 |
| constant-only writes before fold | 1147 |
| constant-only writes after fold  | 1147 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0xeaac62fff2bfec0
   rcx = 0xd964a11190c16cf2
   rdx = 0xb390192e4a4b7720
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xb390192e4a4b8a14
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2807)
    t2 = (v2896 + v2807)
    t3 = (v2935 - v2807)
    t4 = (v2937 - v2896)
    t5 = (v2813 - v2896)
    t6 = (v3723 ^ v3719)
    t7 = (v3725 * v3719)
    t8 = (v3736 >> 0x3c)
    t9 = (v3745 >> 0x20)
   t10 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t11 = (v3763 ^ v3761)
   t12 = (v3765 * v3761)
   t13 = (v3776 >> 0x3c)
   t14 = (v3785 >> 0x20)
   t15 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t16 = (v3754 ^ v3732)
   t17 = (v3801 * v3719)
   t18 = (v3794 ^ v3772)
   t19 = (v3812 * v3761)
   t20 = (v3825 ^ v3823)
   t21 = (v3827 * v3823)
   t22 = (v3838 >> 0x3c)
   t23 = (v3847 >> 0x20)
   t24 = (v3849 >> (zext<64>(extract<7:0>(v3840)) & 0x3f))
   t25 = (v3856 ^ v3834)
   t26 = (v3863 * v3823)
   t27 = (v3870 ^ v3808)
   t28 = (v3883 ^ v3881)
   t29 = (v3885 * v3881)
   t30 = (v3896 >> 0x3c)
   t31 = (v3905 >> 0x20)
   t32 = (v3907 >> (zext<64>(extract<7:0>(v3898)) & 0x3f))
   t33 = (v3921 ^ v3874)
   t34 = (v3914 ^ v3892)
   t35 = (v3930 * v3881)
   t36 = (v3937 ^ v3808)
   t37 = (v3948 ^ v3941)
   t38 = (v3819 ^ v3808)
   t39 = (v4103 + v4085)
   t40 = (v3950 | v3923)
   t41 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t42 = (v3721 ^ v4129)
   t43 = (v4131 * v4129)
   t44 = (v4142 >> 0x3c)
   t45 = (v4151 >> 0x20)
   t46 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t47 = (v4160 ^ v4138)
   t48 = (v4180 * v4129)
   t49 = (v4187 ^ v3808)
   t50 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
   t51 = (v4223 ^ v4219)
   t52 = (v4225 * v4219)
   t53 = (v4236 >> 0x3c)
   t54 = (v4245 >> 0x20)
   t55 = (v4247 >> (zext<64>(extract<7:0>(v4238)) & 0x3f))
   t56 = zext<?>(v4261)
   t57 = (v4254 ^ v4232)
   t58 = (v4282 * v4219)
   t59 = (v4295 ^ v4293)
   t60 = (v4299 * v4293)
   t61 = (v4310 >> 0x3c)
   t62 = (v4319 >> 0x20)
   t63 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t64 = (v4328 ^ v4306)
   t65 = (v4335 * v4293)
   t66 = (v4342 ^ v4289)
   t67 = (v4353 ^ v4346)
   t68 = (v4364 ^ v4362)
   t69 = (v4366 * v4362)
   t70 = (v4377 >> 0x3c)
   t71 = (v4386 >> 0x20)
   t72 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
   t73 = (v4395 ^ v4373)
   t74 = (v4402 * v4362)
   t75 = (v4409 ^ v4289)
   t76 = (v4422 ^ v4420)
   t77 = (v4426 * v4420)
   t78 = (v4437 >> 0x3c)
   t79 = (v4446 >> 0x20)
   t80 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t81 = (v4462 ^ v4413)
   t82 = (v4464 | v4355)
   t83 = (v4455 ^ v4433)
   t84 = (v4478 * v4420)
   t85 = (v4485 ^ v4289)
   t86 = (v4496 ^ v4489)
   t87 = (v4105 * v4269)
   t88 = (v4533 - v4505)
   t89 = (v4498 | v4471)
   t90 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t91 = (v4567 ^ v4565)
   t92 = (v4569 * v4565)
   t93 = (v4580 >> 0x3c)
   t94 = (v4589 >> 0x20)
   t95 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
   t96 = zext<?>(v4605)
   t97 = (v4598 ^ v4576)
   t98 = (v4624 * v4565)
   t99 = (v4631 ^ v4289)
  t100 = (v4543 + v4505)
  t101 = (v4661 - v4653)
  t102 = (v4671 + v4663)
  t103 = (v4673 * v4606)
  t104 = (v4681 + v4653)
  t105 = -(v4917)
  t106 = (v4927 - v4685)
  t107 = (v5251 + v5241)
  t108 = (v5327 + v5279)
  t109 = (v5241 + v5663)
  t110 = (v5694 + v5686)
  t111 = (v4685 + v3000)
  t112 = (v5728 + v5720)
  t113 = (v5765 & v5761)
  t114 = (v5767 + v5767)
  t115 = (v5761 + v5763)
  t116 = (v5782 - v5774)
  t117 = (v5802 & v5800)
  t118 = (v5790 & v5800)
  t119 = (v5792 & v5800)
  t120 = (v5827 - v5829)
  t121 = (v5839 * v5831)
  t122 = (v5845 >> 0x26)
  t123 = (v5854 >> 0x25)
  t124 = zext<?>(v5863)
  t125 = concat(0x0, (((~(v5880) & ~(v5884)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5888)
  t127 = zext<?>(v5904)
  t128 = zext<?>(v5913)
  t129 = zext<?>(v5922)
  t130 = (v5923 << 0x26)
  t131 = (v5841 + v5829)
  t132 = (v5818 - v5938)
  t133 = (v5940 + v5931)
  t134 = (v5841 + v5956)
  t135 = (v5831 - v5960)
  t136 = (v5987 - v5938)
  t137 = (v5989 + v5980)
  t138 = (v5968 * v4606)
  t139 = (v5997 - v5956)
  t140 = (v6009 - v6005)
  t141 = (v6027 + v6025)
  t142 = (v6037 * v5825)
  t143 = (v6039 - v5938)
  t144 = (v5938 + v5956)
  t145 = (v6043 - v5956)
  t146 = (v6051 + v6005)
  t147 = (v6059 - v6005)
  t148 = (v6140 - v6142)
  t149 = concat(extract<63:8>(v6196), 0x1)
  t150 = (v6245 + v6142)
  t151 = -(v6303)
  t152 = -(v5763)
  t153 = (v6369 * v6371)
  t154 = -(v6400)
  t155 = -(v6435)
  t156 = -(v6470)
  t157 = (v6512 - v6470)
  t158 = (v6524 * v6514)
  t159 = (v6539 - v6470)
  t160 = (v6546 - v6531)
  t161 = (v6562 + v6554)
  t162 = (v6531 + v6470)
  t163 = (v6578 - v6531)
  t164 = (v6629 - v6627)
  t165 = (v6639 + v6631)
  t166 = (v6641 * v6522)
  t167 = (v6649 + v6627)
  t168 = (v6661 - v6653)
  t169 = (v6671 + v6663)
  t170 = -(v6653)
  t171 = (v6697 - v6695)
  t172 = (v6713 + v6705)
  t173 = (v6653 + v6695)
  t174 = (v6739 + v6731)
  t175 = (v6857 * v6859)
  t176 = (v6865 + v6861)
  t177 = (v6861 - v6875)
  t178 = (v6879 + v6855)
  t179 = (v6887 * v6522)
  t180 = (v6879 - v6889)
  t181 = (v6901 + v6893)
  t182 = (v6859 * v6855)
  t183 = (v6855 + v6919)
  t184 = (v6947 + v6939)
  t185 = (v6915 + v6816)
  t186 = (v6961 + v6875)
  t187 = (v6969 + v6889)
  t188 = (v7009 + v7001)
  t189 = (v7011 + v5742)
  t190 = (v7169 * v7167)
  t191 = (v7175 >> 0x20)
  t192 = (v7184 >> 0x3c)
  t193 = (v7177 >> (zext<64>(extract<7:0>(v7186)) & 0x3f))
  t194 = (v7193 ^ v7171)
  t195 = (v7200 * v7167)
  t196 = (v7207 ^ v7165)
  t197 = concat(extract<63:8>(v7105), 0x0)
  t198 = (v7222 * v7211)
  t199 = (v7228 ^ v7165)
  t200 = (v7230 ^ v7224)
  t201 = (v7244 * v7211)
  t202 = (v7250 - v7246)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2807)
  t288 = extract<55:48>(v2807)
  t289 = extract<47:40>(v2807)
  t290 = extract<39:32>(v2807)
  t291 = extract<31:24>(v2807)
  t292 = extract<23:16>(v2807)
  t293 = extract<15:8>(v2807)
  t294 = extract<63:56>(v3017)
  t295 = extract<55:48>(v3017)
  t296 = extract<47:40>(v3017)
  t297 = extract<39:32>(v3017)
  t298 = extract<31:24>(v3017)
  t299 = extract<23:16>(v3017)
  t300 = extract<15:8>(v3017)
  t301 = extract<63:56>(v3030)
  t302 = extract<55:48>(v3030)
  t303 = extract<47:40>(v3030)
  t304 = extract<39:32>(v3030)
  t305 = extract<31:24>(v3030)
  t306 = extract<23:16>(v3030)
  t307 = extract<15:8>(v3030)
  t308 = extract<63:56>(v3043)
  t309 = extract<55:48>(v3043)
  t310 = extract<47:40>(v3043)
  t311 = extract<39:32>(v3043)
  t312 = extract<31:24>(v3043)
  t313 = extract<23:16>(v3043)
  t314 = extract<15:8>(v3043)
  t315 = extract<63:56>(v3056)
  t316 = extract<55:48>(v3056)
  t317 = extract<47:40>(v3056)
  t318 = extract<39:32>(v3056)
  t319 = extract<31:24>(v3056)
  t320 = extract<23:16>(v3056)
  t321 = extract<15:8>(v3056)
  t322 = extract<63:56>(v3084)
  t323 = extract<55:48>(v3084)
  t324 = extract<47:40>(v3084)
  t325 = extract<39:32>(v3084)
  t326 = extract<31:24>(v3084)
  t327 = extract<23:16>(v3084)
  t328 = extract<15:8>(v3084)
  t329 = extract<63:56>(v3097)
  t330 = extract<55:48>(v3097)
  t331 = extract<47:40>(v3097)
  t332 = extract<39:32>(v3097)
  t333 = extract<31:24>(v3097)
  t334 = extract<23:16>(v3097)
  t335 = extract<15:8>(v3097)
  t336 = extract<63:56>(v3110)
  t337 = extract<55:48>(v3110)
  t338 = extract<47:40>(v3110)
  t339 = extract<39:32>(v3110)
  t340 = extract<31:24>(v3110)
  t341 = extract<23:16>(v3110)
  t342 = extract<15:8>(v3110)
  t343 = extract<63:56>(v3123)
  t344 = extract<55:48>(v3123)
  t345 = extract<47:40>(v3123)
  t346 = extract<39:32>(v3123)
  t347 = extract<31:24>(v3123)
  t348 = extract<23:16>(v3123)
  t349 = extract<15:8>(v3123)
  t350 = extract<63:56>(v3136)
  t351 = extract<55:48>(v3136)
  t352 = extract<47:40>(v3136)
  t353 = extract<39:32>(v3136)
  t354 = extract<31:24>(v3136)
  t355 = extract<23:16>(v3136)
  t356 = extract<15:8>(v3136)
  t357 = extract<63:56>(v4085)
  t358 = extract<55:48>(v4085)
  t359 = extract<47:40>(v4085)
  t360 = extract<39:32>(v4085)
  t361 = extract<31:24>(v4085)
  t362 = extract<23:16>(v4085)
  t363 = extract<15:8>(v4085)
  t364 = (v4191 - v4198)
  t365 = (extract<31:0>(v4217) & extract<31:0>(v4127))
  t366 = extract<63:56>(v4262)
  t367 = extract<55:48>(v4262)
  t368 = extract<47:40>(v4262)
  t369 = extract<39:32>(v4262)
  t370 = extract<31:24>(v4261)
  t371 = extract<23:16>(v4261)
  t372 = extract<15:8>(v4261)
  t373 = (extract<31:0>(v4563) & 0x1)
  t374 = extract<63:56>(v4606)
  t375 = extract<55:48>(v4606)
  t376 = extract<47:40>(v4606)
  t377 = extract<39:32>(v4606)
  t378 = extract<31:24>(v4605)
  t379 = extract<23:16>(v4605)
  t380 = extract<15:8>(v4605)
  t381 = extract<63:56>(v4635)
  t382 = extract<55:48>(v4635)
  t383 = extract<47:40>(v4635)
  t384 = extract<39:32>(v4635)
  t385 = extract<31:24>(v4635)
  t386 = extract<23:16>(v4635)
  t387 = extract<15:8>(v4635)
  t388 = extract<63:56>(v5742)
  t389 = extract<55:48>(v5742)
  t390 = extract<47:40>(v5742)
  t391 = extract<39:32>(v5742)
  t392 = extract<31:24>(v5742)
  t393 = extract<23:16>(v5742)
  t394 = extract<15:8>(v5742)
  t395 = (extract<31:0>(v5856) & 0x1a3ccd0)
  t396 = (v5818 - v5811)
  t397 = (extract<31:0>(v5886) | v5863)
  t398 = (v5811 - v5804)
  t399 = (extract<31:0>(v5847) + zext<?>(v5898))
  t400 = (v5904 - v5888)
  t401 = (v5913 + 0xd1e668)
  t402 = extract<63:56>(v6196)
  t403 = extract<55:48>(v6196)
  t404 = extract<47:40>(v6196)
  t405 = extract<39:32>(v6196)
  t406 = extract<31:24>(v6196)
  t407 = extract<23:16>(v6196)
  t408 = extract<15:8>(v6196)
  t409 = extract<63:56>(v6123)
  t410 = extract<55:48>(v6123)
  t411 = extract<47:40>(v6123)
  t412 = extract<39:32>(v6123)
  t413 = extract<31:24>(v6123)
  t414 = extract<23:16>(v6123)
  t415 = extract<15:8>(v6123)
  t416 = extract<63:56>(v6249)
  t417 = extract<55:48>(v6249)
  t418 = extract<47:40>(v6249)
  t419 = extract<39:32>(v6249)
  t420 = extract<31:24>(v6249)
  t421 = extract<23:16>(v6249)
  t422 = extract<15:8>(v6249)
  t423 = extract<63:56>(v6317)
  t424 = extract<55:48>(v6317)
  t425 = extract<47:40>(v6317)
  t426 = extract<39:32>(v6317)
  t427 = extract<31:24>(v6317)
  t428 = extract<23:16>(v6317)
  t429 = extract<15:8>(v6317)
  t430 = extract<63:56>(v6350)
  t431 = extract<55:48>(v6350)
  t432 = extract<47:40>(v6350)
  t433 = extract<39:32>(v6350)
  t434 = extract<31:24>(v6350)
  t435 = extract<23:16>(v6350)
  t436 = extract<15:8>(v6350)
  t437 = extract<63:56>(v6381)
  t438 = extract<55:48>(v6381)
  t439 = extract<47:40>(v6381)
  t440 = extract<39:32>(v6381)
  t441 = extract<31:24>(v6381)
  t442 = extract<23:16>(v6381)
  t443 = extract<15:8>(v6381)
  t444 = extract<63:56>(v6416)
  t445 = extract<55:48>(v6416)
  t446 = extract<47:40>(v6416)
  t447 = extract<39:32>(v6416)
  t448 = extract<31:24>(v6416)
  t449 = extract<23:16>(v6416)
  t450 = extract<15:8>(v6416)
  t451 = extract<63:56>(v6451)
  t452 = extract<55:48>(v6451)
  t453 = extract<47:40>(v6451)
  t454 = extract<39:32>(v6451)
  t455 = extract<31:24>(v6451)
  t456 = extract<23:16>(v6451)
  t457 = extract<15:8>(v6451)
  t458 = extract<63:56>(v6486)
  t459 = extract<55:48>(v6486)
  t460 = extract<47:40>(v6486)
  t461 = extract<39:32>(v6486)
  t462 = extract<31:24>(v6486)
  t463 = extract<23:16>(v6486)
  t464 = extract<15:8>(v6486)
  t465 = extract<63:56>(v6608)
  t466 = extract<55:48>(v6608)
  t467 = extract<47:40>(v6608)
  t468 = extract<39:32>(v6608)
  t469 = extract<31:24>(v6608)
  t470 = extract<23:16>(v6608)
  t471 = extract<15:8>(v6608)
  t472 = extract<63:56>(v6753)
  t473 = extract<55:48>(v6753)
  t474 = extract<47:40>(v6753)
  t475 = extract<39:32>(v6753)
  t476 = extract<31:24>(v6753)
  t477 = extract<23:16>(v6753)
  t478 = extract<15:8>(v6753)
  t479 = extract<63:56>(v7075)
  t480 = extract<55:48>(v7075)
  t481 = extract<47:40>(v7075)
  t482 = extract<39:32>(v7075)
  t483 = extract<31:24>(v7075)
  t484 = extract<23:16>(v7075)
  t485 = extract<15:8>(v7075)
  t486 = extract<63:56>(v7105)
  t487 = extract<55:48>(v7105)
  t488 = extract<47:40>(v7105)
  t489 = extract<39:32>(v7105)
  t490 = extract<31:24>(v7105)
  t491 = extract<23:16>(v7105)
  t492 = extract<15:8>(v7105)
  t493 = extract<7:0>(v7246)
  t494 = (0x2 * extract<7:0>(v7246))
  t495 = (0x3 * extract<7:0>(v7246))
  t496 = (0x4 * extract<7:0>(v7246))
  t497 = (0x5 * extract<7:0>(v7246))
  t498 = (0x6 * extract<7:0>(v7246))
  t499 = (0x7 * extract<7:0>(v7246))
  t500 = (0x8 * extract<7:0>(v7246))
  t501 = (0x9 * extract<7:0>(v7246))
  t502 = (0xa * extract<7:0>(v7246))
  t503 = (0xb * extract<7:0>(v7246))
  t504 = (0xc * extract<7:0>(v7246))
  t505 = (0xd * extract<7:0>(v7246))
  t506 = (0xe * extract<7:0>(v7246))
  t507 = (0xf * extract<7:0>(v7246))
  t508 = (0x10 * extract<7:0>(v7246))
  t509 = (0x11 * extract<7:0>(v7246))
  t510 = (0x12 * extract<7:0>(v7246))
  t511 = (0x13 * extract<7:0>(v7246))
  t512 = (0x14 * extract<7:0>(v7246))
  t513 = (0x15 * extract<7:0>(v7246))
  t514 = (0x16 * extract<7:0>(v7246))
  t515 = (0x17 * extract<7:0>(v7246))
  t516 = (0x18 * extract<7:0>(v7246))
  t517 = (0x19 * extract<7:0>(v7246))
  t518 = (0x1a * extract<7:0>(v7246))
  t519 = (0x1b * extract<7:0>(v7246))
  t520 = (0x1c * extract<7:0>(v7246))
  t521 = (0x1d * extract<7:0>(v7246))
  t522 = (0x1e * extract<7:0>(v7246))
  t523 = (0x1f * extract<7:0>(v7246))
  t524 = (0x20 * extract<7:0>(v7246))
  t525 = (0x21 * extract<7:0>(v7246))
  t526 = (0x22 * extract<7:0>(v7246))
  t527 = (0x23 * extract<7:0>(v7246))
  t528 = (0x24 * extract<7:0>(v7246))
  t529 = (0x25 * extract<7:0>(v7246))
  t530 = (0x26 * extract<7:0>(v7246))
  t531 = (0x27 * extract<7:0>(v7246))
  t532 = (0x28 * extract<7:0>(v7246))
  t533 = (0x29 * extract<7:0>(v7246))
  t534 = (0x2a * extract<7:0>(v7246))
  t535 = (0x2b * extract<7:0>(v7246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142598045: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141050bea: mov rbp, rsp
    rbp = v2770;

    // 0x141050bf4: mov r13, r12
    r13 = v2673;

    // 0x141050c03: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141050c0b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141050c17: sub rax, rdi
    rax = t1;

    // 0x141050c33: mov r14, rdx
    r14 = v2849;

    // 0x141050c51: mov rdx, r11
    rdx = v2881;

    // 0x141050c58: imul rdx, rax
    rdx = v2813;

    // 0x141050c5c: lea rcx, [rdx + rdi]
    rcx = t2;

    // 0x141050c85: mov rsi, r9
    rsi = v2794;

    // 0x141050c88: sub rsi, rdi
    rsi = t3;

    // 0x141050c8b: sub rsi, rdx
    rsi = t4;

    // 0x141050c92: add rcx, rsi
    rcx = v2900;

    // 0x141050ca9: sub rax, rdx
    rax = t5;

    // 0x141050cac: sub rax, rsi
    rax = v2984;

    // 0x141050caf: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x141050cbe: mov rdx, qword ptr [r13 + 8]
    rdx = v2048;

    // 0x141050cc9: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141050cd4: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x141050cdc: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x141050ce7: mov r15, qword ptr [r13 + 0xa8]
    r15 = v2315;

    // 0x141050cee: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2390;

    // 0x141050cfc: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141050d0a: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x141050d18: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141050d26: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141050d34: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141050d74: imul rax, r11
    rax = v3190;

    // 0x141050db0: sub rcx, rdx
    rcx = v3261;

    // 0x141050dca: add rax, rdx
    rax = v3287;

    // 0x141050dd1: add rax, rdi
    rax = v3306;

    // 0x141050de4: mov rdx, rsi
    rdx = v3149;

    // 0x141050df7: mov rdx, r14
    rdx = v2851;

    // 0x141050dfa: or rdx, r10
    rdx = v2933;

    // 0x141050e11: sub rdx, rdi
    rdx = v3385;

    // 0x141050e21: add rdi, rcx
    rdi = v3335;

    // 0x141050e35: add r11, r8
    r11 = v3421;

    // 0x141050e38: mov rcx, r15
    rcx = v3069;

    // 0x141050f33: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3056;

    // 0x141050f37: mov r9, rdx
    r9 = v3721;

    // 0x141050f3a: xor r9, r8
    r9 = t6;

    // 0x141050f3d: imul r9, r8
    r9 = t7;

    // 0x141050f41: mov rcx, r9
    rcx = v3732;

    // 0x141050f44: shr rcx, 0x3c
    rcx = t8;

    // 0x141050f48: mov rdi, r9
    rdi = v3732;

    // 0x141050f4b: shr rdi, 0x20
    rdi = t9;

    // 0x141050f4f: shr rdi, cl
    rdi = t10;

    // 0x141050f5c: mov r14, rdx
    r14 = v3721;

    // 0x141050f5f: xor r14, rbx
    r14 = t11;

    // 0x141050f62: imul r14, rbx
    r14 = t12;

    // 0x141050f66: mov rcx, r14
    rcx = v3772;

    // 0x141050f69: shr rcx, 0x3c
    rcx = t13;

    // 0x141050f6d: mov r15, r14
    r15 = v3772;

    // 0x141050f70: shr r15, 0x20
    r15 = t14;

    // 0x141050f74: shr r15, cl
    r15 = t15;

    // 0x141050f77: xor rdi, r9
    rdi = t16;

    // 0x141050f7a: imul rdi, r8
    rdi = t17;

    // 0x141050f7e: xor r15, r14
    r15 = t18;

    // 0x141050f81: imul r15, rbx
    r15 = t19;

    // 0x141050f8f: mov rbx, rdx
    rbx = v3721;

    // 0x141050f92: xor rbx, r9
    rbx = t20;

    // 0x141050f95: imul rbx, r9
    rbx = t21;

    // 0x141050f99: mov rcx, rbx
    rcx = v3834;

    // 0x141050f9c: shr rcx, 0x3c
    rcx = t22;

    // 0x141050fa0: mov r8, rbx
    r8 = v3834;

    // 0x141050fa3: shr r8, 0x20
    r8 = t23;

    // 0x141050fa7: shr r8, cl
    r8 = t24;

    // 0x141050faa: xor r8, rbx
    r8 = t25;

    // 0x141050fad: imul r8, r9
    r8 = t26;

    // 0x141050fb1: xor r8, rdi
    r8 = t27;

    // 0x141050fbe: mov rbx, rdx
    rbx = v3721;

    // 0x141050fc1: xor rbx, r9
    rbx = t28;

    // 0x141050fc4: imul rbx, r9
    rbx = t29;

    // 0x141050fc8: mov rcx, rbx
    rcx = v3892;

    // 0x141050fcb: shr rcx, 0x3c
    rcx = t30;

    // 0x141050fcf: mov r14, rbx
    r14 = v3892;

    // 0x141050fd2: shr r14, 0x20
    r14 = t31;

    // 0x141050fd6: shr r14, cl
    r14 = t32;

    // 0x141050fe3: xor rcx, r8
    rcx = t33;

    // 0x141050fe6: xor r14, rbx
    r14 = t34;

    // 0x141050fe9: imul r14, r9
    r14 = t35;

    // 0x141050fed: xor r14, rdi
    r14 = t36;

    // 0x141050ffa: xor r9, r14
    r9 = t37;

    // 0x141051004: mov r8, qword ptr [rbp - 0x18]
    r8 = v3472;

    // 0x141051010: mov r8, qword ptr [rbp - 0x10]
    r8 = v3521;

    // 0x14105101c: mov r8, qword ptr [rbp - 0x30]
    r8 = v3559;

    // 0x141051028: mov r8, qword ptr [rbp - 0x28]
    r8 = v3597;

    // 0x141051034: mov r8, qword ptr [rbp - 0x20]
    r8 = v3635;

    // 0x141051040: mov r8, qword ptr [rbp - 0x60]
    r8 = v3673;

    // 0x141051057: xor r15, rdi
    r15 = t38;

    // 0x14105106b: add r8, r15
    r8 = t39;

    // 0x141051070: or r9, rcx
    r9 = t40;

    // 0x141051073: sete bl
    rbx = t41;

    // 0x141051080: xor rdx, r9
    rdx = t42;

    // 0x141051083: imul rdx, r9
    rdx = t43;

    // 0x141051087: mov rcx, rdx
    rcx = v4138;

    // 0x14105108a: shr rcx, 0x3c
    rcx = t44;

    // 0x14105108e: mov r15, rdx
    r15 = v4138;

    // 0x141051091: shr r15, 0x20
    r15 = t45;

    // 0x141051095: shr r15, cl
    r15 = t46;

    // 0x1410510a6: xor r15, rdx
    r15 = t47;

    // 0x1410510a9: imul r15, r9
    r15 = t48;

    // 0x1410510ad: xor r15, rdi
    r15 = t49;

    // 0x1410510bf: sete cl
    rcx = t50;

    // 0x1410510c2: mov r14, rcx
    r14 = v4215;

    // 0x1410510cf: mov r9, qword ptr [rbp - 0x58]
    r9 = v3043;

    // 0x1410510d3: mov rdi, r9
    rdi = v4221;

    // 0x1410510d6: xor rdi, rdx
    rdi = t51;

    // 0x1410510d9: imul rdi, rdx
    rdi = t52;

    // 0x1410510dd: mov rcx, rdi
    rcx = v4232;

    // 0x1410510e0: shr rcx, 0x3c
    rcx = t53;

    // 0x1410510e4: mov rax, rdi
    rax = v4232;

    // 0x1410510e7: shr rax, 0x20
    rax = t54;

    // 0x1410510eb: shr rax, cl
    rax = t55;

    // 0x1410510ee: and r14d, ebx
    r14 = t56;

    // 0x1410510f1: mov rsi, r14
    rsi = v4262;

    // 0x1410510f8: xor rax, rdi
    rax = t57;

    // 0x1410510fb: imul rax, rdx
    rax = t58;

    // 0x141051109: mov rdi, r9
    rdi = v4221;

    // 0x14105110c: mov r10, r9
    r10 = v4221;

    // 0x14105110f: xor rdi, rdx
    rdi = t59;

    // 0x141051112: imul rdi, rdx
    rdi = t60;

    // 0x141051116: mov rcx, rdi
    rcx = v4306;

    // 0x141051119: shr rcx, 0x3c
    rcx = t61;

    // 0x14105111d: mov r9, rdi
    r9 = v4306;

    // 0x141051120: shr r9, 0x20
    r9 = t62;

    // 0x141051124: shr r9, cl
    r9 = t63;

    // 0x141051127: xor r9, rdi
    r9 = t64;

    // 0x14105112a: imul r9, rdx
    r9 = t65;

    // 0x14105112e: xor r9, rax
    r9 = t66;

    // 0x14105113b: xor rdx, r9
    rdx = t67;

    // 0x141051148: mov rbx, r10
    rbx = v4297;

    // 0x14105114b: xor rbx, r9
    rbx = t68;

    // 0x14105114e: imul rbx, r9
    rbx = t69;

    // 0x141051152: mov rcx, rbx
    rcx = v4373;

    // 0x141051155: shr rcx, 0x3c
    rcx = t70;

    // 0x141051159: mov rdi, rbx
    rdi = v4373;

    // 0x14105115c: shr rdi, 0x20
    rdi = t71;

    // 0x141051160: shr rdi, cl
    rdi = t72;

    // 0x141051163: xor rdi, rbx
    rdi = t73;

    // 0x141051166: imul rdi, r9
    rdi = t74;

    // 0x14105116a: xor rdi, rax
    rdi = t75;

    // 0x141051177: mov rbx, r10
    rbx = v4297;

    // 0x14105117a: mov r11, r10
    r11 = v4297;

    // 0x14105117d: xor rbx, r9
    rbx = t76;

    // 0x141051180: imul rbx, r9
    rbx = t77;

    // 0x141051184: mov rcx, rbx
    rcx = v4433;

    // 0x141051187: shr rcx, 0x3c
    rcx = t78;

    // 0x14105118b: mov r14, rbx
    r14 = v4433;

    // 0x14105118e: shr r14, 0x20
    r14 = t79;

    // 0x141051192: shr r14, cl
    r14 = t80;

    // 0x14105119f: xor rcx, rdi
    rcx = t81;

    // 0x1410511a2: or rcx, rdx
    rcx = t82;

    // 0x1410511a5: xor r14, rbx
    r14 = t83;

    // 0x1410511a8: imul r14, r9
    r14 = t84;

    // 0x1410511ac: xor r14, rax
    r14 = t85;

    // 0x1410511b9: xor rdi, r14
    rdi = t86;

    // 0x1410511bc: imul r8, rsi
    r8 = t87;

    // 0x1410511c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2809;

    // 0x1410511c7: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2881;

    // 0x1410511df: sub rdx, r8
    rdx = t88;

    // 0x1410511e2: imul rdx, r9
    rdx = v4535;

    // 0x1410511e9: or rdi, rcx
    rdi = t89;

    // 0x1410511ec: sete r9b
    r9 = t90;

    // 0x1410511f0: mov r10, r9
    r10 = v4561;

    // 0x1410511fd: mov r9, r11
    r9 = v4424;

    // 0x141051200: xor r9, rdi
    r9 = t91;

    // 0x141051203: imul r9, rdi
    r9 = t92;

    // 0x141051207: mov rcx, r9
    rcx = v4576;

    // 0x14105120a: shr rcx, 0x3c
    rcx = t93;

    // 0x14105120e: mov r11, r9
    r11 = v4576;

    // 0x141051211: shr r11, 0x20
    r11 = t94;

    // 0x141051215: shr r11, cl
    r11 = t95;

    // 0x141051218: and r10d, ebx
    r10 = t96;

    // 0x14105121f: xor r11, r9
    r11 = t97;

    // 0x141051222: imul r11, rdi
    r11 = t98;

    // 0x141051226: xor r11, rax
    r11 = t99;

    // 0x141051230: add rdx, r8
    rdx = t100;

    // 0x141051233: mov rax, r11
    rax = v4635;

    // 0x141051236: sub rax, rdx
    rax = t101;

    // 0x141051243: add r12, rax
    r12 = t102;

    // 0x141051246: imul r12, r10
    r12 = t103;

    // 0x14105124a: add r12, rdx
    r12 = t104;

    // 0x141051257: mov r14, qword ptr [rbp - 0x48]
    r14 = v3149;

    // 0x14105125b: mov rax, r14
    rax = v4695;

    // 0x14105125e: xor rax, r8
    rax = v4693;

    // 0x141051265: mov rcx, rax
    rcx = v4706;

    // 0x14105126c: mov rdx, rax
    rdx = v4706;

    // 0x141051283: mov r10, r14
    r10 = v4695;

    // 0x141051286: xor r10, r9
    r10 = v4742;

    // 0x14105128d: mov rcx, r10
    rcx = v4753;

    // 0x141051294: mov rax, r10
    rax = v4753;

    // 0x1410512b6: mov r9, r14
    r9 = v4695;

    // 0x1410512b9: xor r9, r8
    r9 = v4804;

    // 0x1410512c0: mov rcx, r9
    rcx = v4815;

    // 0x1410512c7: mov r10, r9
    r10 = v4815;

    // 0x1410512de: mov rdi, rcx
    rdi = v4846;

    // 0x141051308: mov r15, rsi
    r15 = v4509;

    // 0x14105130b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2933;

    // 0x141051312: mov r10, r12
    r10 = v4685;

    // 0x141051315: neg r10
    r10 = t105;

    // 0x141051322: sub r9, r12
    r9 = t106;

    // 0x141051330: mov rcx, rdi
    rcx = v4853;

    // 0x141051346: mov r11, r14
    r11 = v4695;

    // 0x141051349: xor r11, r8
    r11 = v4972;

    // 0x141051350: mov rcx, r11
    rcx = v4983;

    // 0x141051357: mov rbx, r11
    rbx = v4983;

    // 0x14105138d: mov r8, rsi
    r8 = v5056;

    // 0x14105139e: mov rsi, r14
    rsi = v4695;

    // 0x1410513a1: xor rsi, rdx
    rsi = v5076;

    // 0x1410513a8: mov rcx, rsi
    rcx = v5087;

    // 0x1410513b6: mov rdi, rsi
    rdi = v5087;

    // 0x1410513ca: mov rdx, rdi
    rdx = v5138;

    // 0x1410513d5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3970;

    // 0x1410513e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3987;

    // 0x1410513f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4004;

    // 0x1410513ff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4021;

    // 0x14105140b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4038;

    // 0x141051417: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4055;

    // 0x14105141f: mov rsi, r10
    rsi = v4919;

    // 0x141051422: sub rsi, r9
    rsi = v5239;

    // 0x141051432: add rdi, rsi
    rdi = t107;

    // 0x141051439: add r9, rdi
    r9 = v5267;

    // 0x14105143c: sub r10, r9
    r10 = v4919;

    // 0x141051449: mov rbx, r13
    rbx = v5237;

    // 0x14105144c: xor rbx, r11
    rbx = v5287;

    // 0x141051453: mov rcx, rbx
    rcx = v5298;

    // 0x14105145a: mov rax, rbx
    rax = v5298;

    // 0x14105146e: add r8, r10
    r8 = t108;

    // 0x141051482: mov rbx, r13
    rbx = v5237;

    // 0x141051485: xor rbx, r11
    rbx = v5348;

    // 0x14105148c: mov rcx, rbx
    rcx = v5359;

    // 0x141051493: mov r10, rbx
    r10 = v5359;

    // 0x1410514b1: mov r14, r13
    r14 = v5237;

    // 0x1410514b4: xor r14, r11
    r14 = v5406;

    // 0x1410514bb: mov rcx, r14
    rcx = v5417;

    // 0x1410514c2: mov rbx, r14
    rbx = v5417;

    // 0x1410514f3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2982;

    // 0x141051514: mov r15, r13
    r15 = v5237;

    // 0x141051517: xor r15, r10
    r15 = v5508;

    // 0x14105151e: mov rcx, r15
    rcx = v5519;

    // 0x141051525: mov r14, r15
    r14 = v5519;

    // 0x141051557: mov r15, r13
    r15 = v5237;

    // 0x14105155a: xor r15, r14
    r15 = v5592;

    // 0x141051561: mov rcx, r15
    rcx = v5603;

    // 0x141051568: mov r10, r15
    r10 = v5603;

    // 0x141051585: add rsi, r10
    rsi = t109;

    // 0x141051588: sub rsi, rdi
    rsi = v5670;

    // 0x14105158b: sub rsi, r8
    rsi = v5678;

    // 0x141051598: add rax, rsi
    rax = t110;

    // 0x14105159b: add r12, qword ptr [rbp - 0x90]
    r12 = t111;

    // 0x1410515a2: add r12, r9
    r12 = v5704;

    // 0x1410515a5: add r12, r8
    r12 = v5712;

    // 0x1410515b2: add rcx, r12
    rcx = t112;

    // 0x1410515b9: add rcx, rax
    rcx = v5730;

    // 0x1410515ca: mov r12, qword ptr [rbp - 0x70]
    r12 = v3056;

    // 0x1410515ce: mov rdx, r12
    rdx = v5763;

    // 0x1410515d1: and rdx, rax
    rdx = t113;

    // 0x1410515d4: add rdx, rdx
    rdx = t114;

    // 0x1410515d7: add rax, r12
    rax = t115;

    // 0x1410515da: mov rsi, rax
    rsi = v5782;

    // 0x1410515dd: sub rax, rdx
    rax = t116;

    // 0x1410515ea: mov r8, r12
    r8 = v5763;

    // 0x1410515ed: and r8, rdx
    r8 = t117;

    // 0x1410515f0: and rsi, rdx
    rsi = t118;

    // 0x1410515f3: and rax, rdx
    rax = t119;

    // 0x1410515f6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3017;

    // 0x1410515fd: mov rdx, r15
    rdx = v5825;

    // 0x141051600: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3043;

    // 0x141051604: sub rdx, rcx
    rdx = t120;

    // 0x141051607: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4262;

    // 0x14105160b: imul rdi, rdx
    rdi = t121;

    // 0x14105160f: mov r9, r12
    r9 = v5763;

    // 0x141051612: shr r9, 0x26
    r9 = t122;

    // 0x141051616: mov rbx, r12
    rbx = v5763;

    // 0x141051619: shr rbx, 0x25
    rbx = t123;

    // 0x14105161d: and ebx, 0x1a3ccd0
    rbx = t124;

    // 0x141051629: seta r14b
    r14 = t125;

    // 0x14105162d: or r14d, ebx
    r14 = t126;

    // 0x141051633: adc r9d, 0
    r9 = t127;

    // 0x141051637: sub r9d, r14d
    r9 = t128;

    // 0x14105163a: add r9d, 0xd1e668
    r9 = t129;

    // 0x141051641: shl r9, 0x26
    r9 = t130;

    // 0x141051645: lea rsi, [rdi + rcx]
    rsi = t131;

    // 0x141051649: sub rax, rsi
    rax = t132;

    // 0x14105164c: add rax, r9
    rax = t133;

    // 0x14105164f: imul rax, qword ptr [rbp - 0x88]
    rax = v5948;

    // 0x141051657: add rdi, rax
    rdi = t134;

    // 0x14105165a: sub rdx, rdi
    rdx = t135;

    // 0x141051667: mov r9, qword ptr [rbp - 0x50]
    r9 = v2809;

    // 0x14105166e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3069;

    // 0x141051675: sub r8, rsi
    r8 = t136;

    // 0x141051678: add r8, rdi
    r8 = t137;

    // 0x14105167b: imul rdx, qword ptr [rbp - 0x78]
    rdx = t138;

    // 0x141051680: sub r8, rax
    r8 = t139;

    // 0x141051683: sub r8, rdx
    r8 = t140;

    // 0x141051686: mov rdi, r8
    rdi = v6017;

    // 0x141051693: add r8, rdi
    r8 = t141;

    // 0x1410516a0: imul rdi, r15
    rdi = t142;

    // 0x1410516a4: sub rdi, rsi
    rdi = t143;

    // 0x1410516a7: add rsi, rax
    rsi = t144;

    // 0x1410516aa: sub rdi, rax
    rdi = t145;

    // 0x1410516ad: add rsi, rdx
    rsi = t146;

    // 0x1410516b0: sub rdi, rdx
    rdi = t147;

    // 0x1410516b3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5056;

    // 0x1410516b7: or rdx, qword ptr [rbp - 0x40]
    rdx = v4937;

    // 0x1410516bf: add rsi, r8
    rsi = v6067;

    // 0x1410516c2: sub rdi, r8
    rdi = v6075;

    // 0x1410516c5: or r11, qword ptr [rbp - 0x10]
    r11 = v5634;

    // 0x1410516cd: add rdi, rsi
    rdi = v6096;

    // 0x1410516d0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5032;

    // 0x1410516de: mov r14, qword ptr [rbp - 0x100]
    r14 = v3030;

    // 0x1410516e5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3097;

    // 0x1410516ec: sub r14, rcx
    r14 = t148;

    // 0x14105170c: mov rax, qword ptr [rbp - 0xd8]
    rax = v4070;

    // 0x14105171b: mov r15, qword ptr [rbp - 0x98]
    r15 = v2792;

    // 0x141051722: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5742;

    // 0x14105172d: setne bl
    rbx = t149;

    // 0x141051730: or bl, r9b
    rbx = t149;

    // 0x141051733: and bl, r8b
    rbx = t149;

    // 0x141051739: or rdi, r11
    rdi = v6236;

    // 0x14105173c: imul rdi, r14
    rdi = v6144;

    // 0x141051740: add rdi, rcx
    rdi = t150;

    // 0x141051747: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2794;

    // 0x14105174e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5222;

    // 0x141051759: add rcx, rdi
    rcx = v6268;

    // 0x141051760: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3043;

    // 0x141051764: sub r13, rdi
    r13 = t151;

    // 0x14105176b: add r13, rdi
    r13 = v6303;

    // 0x141051772: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5207;

    // 0x141051776: sub rcx, r12
    rcx = t152;

    // 0x14105177d: add rcx, r12
    rcx = v5763;

    // 0x141051791: mov r8, qword ptr [rbp - 0x110]
    r8 = v3084;

    // 0x141051798: imul rdi, r8
    rdi = t153;

    // 0x1410517a0: add rdi, r8
    rdi = v6371;

    // 0x1410517aa: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3110;

    // 0x1410517b1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5177;

    // 0x1410517b8: sub rcx, rdi
    rcx = t154;

    // 0x1410517bf: add rcx, rdi
    rcx = v6400;

    // 0x1410517c9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3123;

    // 0x1410517d0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5162;

    // 0x1410517d7: sub rcx, rdi
    rcx = t155;

    // 0x1410517de: add rcx, rdi
    rcx = v6435;

    // 0x1410517e8: mov r9, qword ptr [rbp - 0x138]
    r9 = v2807;

    // 0x1410517ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5192;

    // 0x1410517f3: sub rcx, r9
    rcx = t156;

    // 0x1410517fa: add rcx, r9
    rcx = v6470;

    // 0x141051804: or rsi, qword ptr [rbp - 0x108]
    rsi = v2849;

    // 0x14105180b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3136;

    // 0x141051812: sub rbx, r9
    rbx = t157;

    // 0x141051815: mov r14, qword ptr [rbp - 0x78]
    r14 = v4606;

    // 0x141051819: or rsi, r14
    rsi = v6522;

    // 0x14105181c: imul rsi, rbx
    rsi = t158;

    // 0x14105182a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2809;

    // 0x141051831: sub rdi, r9
    rdi = t159;

    // 0x141051834: sub rdi, rsi
    rdi = t160;

    // 0x141051841: add r8, rdi
    r8 = t161;

    // 0x141051848: lea rdx, [rsi + r9]
    rdx = t162;

    // 0x14105184c: mov rdi, rbx
    rdi = v6514;

    // 0x14105184f: sub rdi, rsi
    rdi = t163;

    // 0x141051852: add rdx, r8
    rdx = v6576;

    // 0x141051855: sub rdi, r8
    rdi = v6580;

    // 0x14105185c: add rdi, rdx
    rdi = v6588;

    // 0x141051866: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4085;

    // 0x14105186d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4635;

    // 0x141051874: sub rsi, rcx
    rsi = t164;

    // 0x141051881: add rdx, rsi
    rdx = t165;

    // 0x141051884: imul rdx, r14
    rdx = t166;

    // 0x141051888: add rdx, rcx
    rdx = t167;

    // 0x14105188b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5138;

    // 0x14105188f: sub rcx, rdx
    rcx = t168;

    // 0x14105189c: add rsi, rcx
    rsi = t169;

    // 0x14105189f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5056;

    // 0x1410518a7: sub rax, rdx
    rax = t170;

    // 0x1410518aa: mov r8, qword ptr [rbp - 0x90]
    r8 = v3000;

    // 0x1410518b1: sub rax, rsi
    rax = v6687;

    // 0x1410518b4: sub rax, r8
    rax = t171;

    // 0x1410518c1: add rdi, rax
    rdi = t172;

    // 0x1410518c4: add rdx, r8
    rdx = t173;

    // 0x1410518c7: add rdx, rsi
    rdx = v6723;

    // 0x1410518d4: add rax, rdx
    rax = t174;

    // 0x1410518db: add rax, rdi
    rax = v6741;

    // 0x141051918: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3071;

    // 0x14105192f: add rdx, rax
    rdx = v6828;

    // 0x14105194d: mov r8, qword ptr [rbp - 0x80]
    r8 = v4262;

    // 0x141051951: imul rsi, r8
    rsi = t175;

    // 0x14105195f: add rdx, rsi
    rdx = t176;

    // 0x141051962: imul rdx, qword ptr [rbp - 0x88]
    rdx = v6867;

    // 0x14105196a: sub rsi, rdx
    rsi = t177;

    // 0x14105196d: lea rdi, [rsi + rax]
    rdi = t178;

    // 0x141051971: imul rdi, r14
    rdi = t179;

    // 0x141051975: sub rsi, rdi
    rsi = t180;

    // 0x141051982: add r9, rsi
    r9 = t181;

    // 0x14105198a: imul r8, rax
    r8 = t182;

    // 0x14105198e: sub rsi, r9
    rsi = v6893;

    // 0x141051991: add rax, rsi
    rax = t183;

    // 0x141051998: sub rsi, rax
    rsi = v6919;

    // 0x1410519a5: add r10, rsi
    r10 = t184;

    // 0x1410519ac: add r8, rbx
    r8 = t185;

    // 0x1410519af: add r8, rdx
    r8 = t186;

    // 0x1410519b2: add r8, rdi
    r8 = t187;

    // 0x1410519b5: add r8, r9
    r8 = v6977;

    // 0x1410519b8: add r8, rax
    r8 = v6985;

    // 0x1410519bb: add r8, r10
    r8 = v6993;

    // 0x1410519c8: add rax, r8
    rax = t188;

    // 0x1410519cb: add rax, qword ptr [rbp - 0x18]
    rax = t189;

    // 0x1410519cf: mov r12, r15
    r12 = v6194;

    // 0x1410519d9: pop rbp
    rbp = v2057;

    // 0x1403a9d1f: mov rsp, r12
    rsp = v7027;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6123;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6249;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6284;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6317;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6350;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6381;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6416;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6451;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6486;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6608;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7055;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7055;

    // 0x140016112: imul r9, r8
    r9 = t190;

    // 0x140016116: mov r10, r9
    r10 = v7171;

    // 0x140016119: shr r10, 0x20
    r10 = t191;

    // 0x14001611d: mov rcx, r9
    rcx = v7171;

    // 0x140016120: shr rcx, 0x3c
    rcx = t192;

    // 0x140016124: shr r10, cl
    r10 = t193;

    // 0x140016127: xor r10, r9
    r10 = t194;

    // 0x14001612a: imul r10, r8
    r10 = t195;

    // 0x14001612e: xor r10, rax
    r10 = t196;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t197;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t198;

    // 0x140016155: xor rcx, rax
    rcx = t199;

    // 0x140016158: xor rcx, rdx
    rcx = t200;

    // 0x140016165: imul rax, r10
    rax = t201;

    // 0x140016170: sub rdx, rax
    rdx = t202;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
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
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x1403aa1b2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142598056: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142598067: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141050be9: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141050bfc: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2794;

    // 0x141050c1a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t287;
    *(uint8_t*)0x7fff001fecfe = t288;
    *(uint8_t*)0x7fff001fecfd = t289;
    *(uint8_t*)0x7fff001fecfc = t290;
    *(uint8_t*)0x7fff001fecfb = t291;
    *(uint8_t*)0x7fff001fecfa = t292;
    *(uint8_t*)0x7fff001fecf9 = t293;
    *(uint64_t*)0x7fff001fecf8 = v2807;

    // 0x141050c2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x24da026b2f870927;

    // 0x141050c36: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2849;

    // 0x141050c4a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x24da026b2f870928;

    // 0x141050c54: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2881;

    // 0x141050c6a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xebffe240722590b5;

    // 0x141050c6d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141050c7e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xebffe240722590b6;

    // 0x141050ca2: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xa4c190e613cc6e7a;

    // 0x141050cb3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x17;
    *(uint8_t*)0x7fff001feda6 = 0xa2;
    *(uint8_t*)0x7fff001feda5 = 0x68;
    *(uint8_t*)0x7fff001feda4 = 0xda;
    *(uint8_t*)0x7fff001feda3 = 0xf5;
    *(uint8_t*)0x7fff001feda2 = 0x74;
    *(uint8_t*)0x7fff001feda1 = 0x52;
    *(uint64_t*)0x7fff001feda0 = v3000;

    // 0x141050cc2: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t294;
    *(uint8_t*)0x7fff001fed46 = t295;
    *(uint8_t*)0x7fff001fed45 = t296;
    *(uint8_t*)0x7fff001fed44 = t297;
    *(uint8_t*)0x7fff001fed43 = t298;
    *(uint8_t*)0x7fff001fed42 = t299;
    *(uint8_t*)0x7fff001fed41 = t300;
    *(uint64_t*)0x7fff001fed40 = v3017;

    // 0x141050ccd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t301;
    *(uint8_t*)0x7fff001fed36 = t302;
    *(uint8_t*)0x7fff001fed35 = t303;
    *(uint8_t*)0x7fff001fed34 = t304;
    *(uint8_t*)0x7fff001fed33 = t305;
    *(uint8_t*)0x7fff001fed32 = t306;
    *(uint8_t*)0x7fff001fed31 = t307;
    *(uint64_t*)0x7fff001fed30 = v3030;

    // 0x141050cd8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t308;
    *(uint8_t*)0x7fff001fedde = t309;
    *(uint8_t*)0x7fff001feddd = t310;
    *(uint8_t*)0x7fff001feddc = t311;
    *(uint8_t*)0x7fff001feddb = t312;
    *(uint8_t*)0x7fff001fedda = t313;
    *(uint8_t*)0x7fff001fedd9 = t314;
    *(uint64_t*)0x7fff001fedd8 = v3043;

    // 0x141050ce3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t315;
    *(uint8_t*)0x7fff001fedc6 = t316;
    *(uint8_t*)0x7fff001fedc5 = t317;
    *(uint8_t*)0x7fff001fedc4 = t318;
    *(uint8_t*)0x7fff001fedc3 = t319;
    *(uint8_t*)0x7fff001fedc2 = t320;
    *(uint8_t*)0x7fff001fedc1 = t321;
    *(uint64_t*)0x7fff001fedc0 = v3056;

    // 0x141050cf5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x141050d03: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t322;
    *(uint8_t*)0x7fff001fed26 = t323;
    *(uint8_t*)0x7fff001fed25 = t324;
    *(uint8_t*)0x7fff001fed24 = t325;
    *(uint8_t*)0x7fff001fed23 = t326;
    *(uint8_t*)0x7fff001fed22 = t327;
    *(uint8_t*)0x7fff001fed21 = t328;
    *(uint64_t*)0x7fff001fed20 = v3084;

    // 0x141050d11: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v3097;

    // 0x141050d1f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t336;
    *(uint8_t*)0x7fff001fed1e = t337;
    *(uint8_t*)0x7fff001fed1d = t338;
    *(uint8_t*)0x7fff001fed1c = t339;
    *(uint8_t*)0x7fff001fed1b = t340;
    *(uint8_t*)0x7fff001fed1a = t341;
    *(uint8_t*)0x7fff001fed19 = t342;
    *(uint64_t*)0x7fff001fed18 = v3110;

    // 0x141050d2d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t343;
    *(uint8_t*)0x7fff001fed0e = t344;
    *(uint8_t*)0x7fff001fed0d = t345;
    *(uint8_t*)0x7fff001fed0c = t346;
    *(uint8_t*)0x7fff001fed0b = t347;
    *(uint8_t*)0x7fff001fed0a = t348;
    *(uint8_t*)0x7fff001fed09 = t349;
    *(uint64_t*)0x7fff001fed08 = v3123;

    // 0x141050d3b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t350;
    *(uint8_t*)0x7fff001fed06 = t351;
    *(uint8_t*)0x7fff001fed05 = t352;
    *(uint8_t*)0x7fff001fed04 = t353;
    *(uint8_t*)0x7fff001fed03 = t354;
    *(uint8_t*)0x7fff001fed02 = t355;
    *(uint8_t*)0x7fff001fed01 = t356;
    *(uint64_t*)0x7fff001fed00 = v3136;

    // 0x141050d46: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3149;

    // 0x141050d98: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2933;

    // 0x141050dc3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3069;

    // 0x141050e5f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3472;

    // 0x141050e70: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0xce;
    *(uint8_t*)0x7fff001fede5 = 0xa9;
    *(uint8_t*)0x7fff001fede4 = 0x21;
    *(uint8_t*)0x7fff001fede3 = 0x4e;
    *(uint8_t*)0x7fff001fede2 = 0x2a;
    *(uint8_t*)0x7fff001fede1 = 0xae;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x141050e84: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3521;

    // 0x141050ea5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3559;

    // 0x141050ec6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3597;

    // 0x141050ee7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3635;

    // 0x141050f08: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x141050ffd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x14105100c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3970;

    // 0x141051018: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3987;

    // 0x141051024: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4004;

    // 0x141051030: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4021;

    // 0x14105103c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x141051048: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4055;

    // 0x141051050: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4070;

    // 0x14105105a: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t357;
    *(uint8_t*)0x7fff001fed56 = t358;
    *(uint8_t*)0x7fff001fed55 = t359;
    *(uint8_t*)0x7fff001fed54 = t360;
    *(uint8_t*)0x7fff001fed53 = t361;
    *(uint8_t*)0x7fff001fed52 = t362;
    *(uint8_t*)0x7fff001fed51 = t363;
    *(uint64_t*)0x7fff001fed50 = v4085;

    // 0x1410510a2: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3433;

    // 0x1410510bc: cmp r15, rax
    *(bytes<0>*)<sym> = t364;

    // 0x1410510ee: and r14d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x1410510f4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t366;
    *(uint8_t*)0x7fff001fedb6 = t367;
    *(uint8_t*)0x7fff001fedb5 = t368;
    *(uint8_t*)0x7fff001fedb4 = t369;
    *(uint8_t*)0x7fff001fedb3 = t370;
    *(uint8_t*)0x7fff001fedb2 = t371;
    *(uint8_t*)0x7fff001fedb1 = t372;
    *(uint64_t*)0x7fff001fedb0 = v4262;

    // 0x1410511ce: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4515;

    // 0x141051218: and r10d, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x14105121b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v4606;

    // 0x141051229: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t381;
    *(uint8_t*)0x7fff001fed66 = t382;
    *(uint8_t*)0x7fff001fed65 = t383;
    *(uint8_t*)0x7fff001fed64 = t384;
    *(uint8_t*)0x7fff001fed63 = t385;
    *(uint8_t*)0x7fff001fed62 = t386;
    *(uint8_t*)0x7fff001fed61 = t387;
    *(uint64_t*)0x7fff001fed60 = v4635;

    // 0x1410512e1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x80;
    *(uint8_t*)0x7fff001fed8e = 0xcd;
    *(uint8_t*)0x7fff001fed8d = 0x11;
    *(uint8_t*)0x7fff001fed8c = 0xbf;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0xd2;
    *(uint64_t*)0x7fff001fed88 = v4846;

    // 0x1410512ff: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x72;
    *(uint8_t*)0x7fff001fed7e = 0x4a;
    *(uint8_t*)0x7fff001fed7d = 0xd1;
    *(uint8_t*)0x7fff001fed7c = 0xcf;
    *(uint8_t*)0x7fff001fed7b = 0x31;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0xbd;
    *(uint64_t*)0x7fff001fed78 = v4886;

    // 0x141051328: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4937;

    // 0x141051378: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb;
    *(uint8_t*)0x7fff001fed96 = 0x83;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0x5a;
    *(uint8_t*)0x7fff001fed92 = 0x80;
    *(uint8_t*)0x7fff001fed91 = 0x71;
    *(uint64_t*)0x7fff001fed90 = v5032;

    // 0x141051390: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5056;

    // 0x1410513af: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1410513cd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xa4;
    *(uint8_t*)0x7fff001fedee = 0x1e;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0xfd;
    *(uint8_t*)0x7fff001fedeb = 0x41;
    *(uint8_t*)0x7fff001fedea = 0x62;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v5138;

    // 0x1410513dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5162;

    // 0x1410513ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5177;

    // 0x1410513fb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5192;

    // 0x141051407: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5207;

    // 0x141051413: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5222;

    // 0x141051547: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9288fc1b8d01f167;

    // 0x141051577: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5634;

    // 0x1410515bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t388;
    *(uint8_t*)0x7fff001fee1e = t389;
    *(uint8_t*)0x7fff001fee1d = t390;
    *(uint8_t*)0x7fff001fee1c = t391;
    *(uint8_t*)0x7fff001fee1b = t392;
    *(uint8_t*)0x7fff001fee1a = t393;
    *(uint8_t*)0x7fff001fee19 = t394;
    *(uint64_t*)0x7fff001fee18 = v5742;

    // 0x14105161d: and ebx, 0x1a3ccd0
    *(bytes<0>*)<sym> = t395;

    // 0x141051626: cmp rax, rsi
    *(bytes<0>*)<sym> = t396;

    // 0x14105162d: or r14d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x141051630: cmp rsi, r8
    *(bytes<0>*)<sym> = t398;

    // 0x141051633: adc r9d, 0
    *(bytes<0>*)<sym> = t399;

    // 0x141051637: sub r9d, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x14105163a: add r9d, 0xd1e668
    *(bytes<0>*)<sym> = t401;

    // 0x141051726: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v6196;

    // 0x141051729: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v6123;

    // 0x141051743: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v6249;

    // 0x14105175c: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6284;

    // 0x14105176e: mov qword ptr [r15 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
    *(uint64_t*)0x7fff001fee90 = v6317;

    // 0x141051780: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v6350;

    // 0x1410517a3: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t437;
    *(uint8_t*)0x7fff001fef2e = t438;
    *(uint8_t*)0x7fff001fef2d = t439;
    *(uint8_t*)0x7fff001fef2c = t440;
    *(uint8_t*)0x7fff001fef2b = t441;
    *(uint8_t*)0x7fff001fef2a = t442;
    *(uint8_t*)0x7fff001fef29 = t443;
    *(uint64_t*)0x7fff001fef28 = v6381;

    // 0x1410517c2: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v6416;

    // 0x1410517e1: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v6451;

    // 0x1410517fd: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v6486;

    // 0x14105185f: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v6608;

    // 0x1410518de: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t472;
    *(uint8_t*)0x7fff001fefde = t473;
    *(uint8_t*)0x7fff001fefdd = t474;
    *(uint8_t*)0x7fff001fefdc = t475;
    *(uint8_t*)0x7fff001fefdb = t476;
    *(uint8_t*)0x7fff001fefda = t477;
    *(uint8_t*)0x7fff001fefd9 = t478;
    *(uint64_t*)0x7fff001fefd8 = v6753;

    // 0x1410518ff: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x36;
    *(uint8_t*)0x7fff001fefe6 = 0x6b;
    *(uint8_t*)0x7fff001fefe5 = 0x42;
    *(uint8_t*)0x7fff001fefe4 = 0x90;
    *(uint8_t*)0x7fff001fefe3 = 0x28;
    *(uint8_t*)0x7fff001fefe2 = 0xd0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v6783;

    // 0x141051932: mov qword ptr [r15 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6836;

    // 0x1403a9d22: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a9d27;

    // 0x1403a9d2f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9d33;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t479;
    *(uint8_t*)0x7fff001feff6 = t480;
    *(uint8_t*)0x7fff001feff5 = t481;
    *(uint8_t*)0x7fff001feff4 = t482;
    *(uint8_t*)0x7fff001feff3 = t483;
    *(uint8_t*)0x7fff001feff2 = t484;
    *(uint8_t*)0x7fff001feff1 = t485;
    *(uint64_t*)0x7fff001feff0 = v7075;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v7105;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xb390192e4a4b7720: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t493;
    *(uint8_t*)0xeaac62fff2bfec0 = t493;

    // 0xb390192e4a4b7722: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t494;
    *(uint8_t*)0xeaac62fff2bfec0 = t494;

    // 0xb390192e4a4b7724: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t495;
    *(uint8_t*)0xeaac62fff2bfec0 = t495;

    // 0xb390192e4a4b7726: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t496;
    *(uint8_t*)0xeaac62fff2bfec0 = t496;

    // 0xb390192e4a4b7728: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t497;
    *(uint8_t*)0xeaac62fff2bfec0 = t497;

    // 0xb390192e4a4b772a: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t498;
    *(uint8_t*)0xeaac62fff2bfec0 = t498;

    // 0xb390192e4a4b772c: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t499;
    *(uint8_t*)0xeaac62fff2bfec0 = t499;

    // 0xb390192e4a4b772e: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t500;
    *(uint8_t*)0xeaac62fff2bfec0 = t500;

    // 0xb390192e4a4b7730: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t501;
    *(uint8_t*)0xeaac62fff2bfec0 = t501;

    // 0xb390192e4a4b7732: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t502;
    *(uint8_t*)0xeaac62fff2bfec0 = t502;

    // 0xb390192e4a4b7734: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t503;
    *(uint8_t*)0xeaac62fff2bfec0 = t503;

    // 0xb390192e4a4b7736: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t504;
    *(uint8_t*)0xeaac62fff2bfec0 = t504;

    // 0xb390192e4a4b7738: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t505;
    *(uint8_t*)0xeaac62fff2bfec0 = t505;

    // 0xb390192e4a4b773a: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t506;
    *(uint8_t*)0xeaac62fff2bfec0 = t506;

    // 0xb390192e4a4b773c: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t507;
    *(uint8_t*)0xeaac62fff2bfec0 = t507;

    // 0xb390192e4a4b773e: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t508;
    *(uint8_t*)0xeaac62fff2bfec0 = t508;

    // 0xb390192e4a4b7740: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t509;
    *(uint8_t*)0xeaac62fff2bfec0 = t509;

    // 0xb390192e4a4b7742: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t510;
    *(uint8_t*)0xeaac62fff2bfec0 = t510;

    // 0xb390192e4a4b7744: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t511;
    *(uint8_t*)0xeaac62fff2bfec0 = t511;

    // 0xb390192e4a4b7746: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t512;
    *(uint8_t*)0xeaac62fff2bfec0 = t512;

    // 0xb390192e4a4b7748: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t513;
    *(uint8_t*)0xeaac62fff2bfec0 = t513;

    // 0xb390192e4a4b774a: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t514;
    *(uint8_t*)0xeaac62fff2bfec0 = t514;

    // 0xb390192e4a4b774c: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t515;
    *(uint8_t*)0xeaac62fff2bfec0 = t515;

    // 0xb390192e4a4b774e: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t516;
    *(uint8_t*)0xeaac62fff2bfec0 = t516;

    // 0xb390192e4a4b7750: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t517;
    *(uint8_t*)0xeaac62fff2bfec0 = t517;

    // 0xb390192e4a4b7752: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t518;
    *(uint8_t*)0xeaac62fff2bfec0 = t518;

    // 0xb390192e4a4b7754: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t519;
    *(uint8_t*)0xeaac62fff2bfec0 = t519;

    // 0xb390192e4a4b7756: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t520;
    *(uint8_t*)0xeaac62fff2bfec0 = t520;

    // 0xb390192e4a4b7758: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t521;
    *(uint8_t*)0xeaac62fff2bfec0 = t521;

    // 0xb390192e4a4b775a: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t522;
    *(uint8_t*)0xeaac62fff2bfec0 = t522;

    // 0xb390192e4a4b775c: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t523;
    *(uint8_t*)0xeaac62fff2bfec0 = t523;

    // 0xb390192e4a4b775e: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t524;
    *(uint8_t*)0xeaac62fff2bfec0 = t524;

    // 0xb390192e4a4b7760: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t525;
    *(uint8_t*)0xeaac62fff2bfec0 = t525;

    // 0xb390192e4a4b7762: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t526;
    *(uint8_t*)0xeaac62fff2bfec0 = t526;

    // 0xb390192e4a4b7764: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t527;
    *(uint8_t*)0xeaac62fff2bfec0 = t527;

    // 0xb390192e4a4b7766: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t528;
    *(uint8_t*)0xeaac62fff2bfec0 = t528;

    // 0xb390192e4a4b7768: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t529;
    *(uint8_t*)0xeaac62fff2bfec0 = t529;

    // 0xb390192e4a4b776a: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t530;
    *(uint8_t*)0xeaac62fff2bfec0 = t530;

    // 0xb390192e4a4b776c: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t531;
    *(uint8_t*)0xeaac62fff2bfec0 = t531;

    // 0xb390192e4a4b776e: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t532;
    *(uint8_t*)0xeaac62fff2bfec0 = t532;

    // 0xb390192e4a4b7770: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t533;
    *(uint8_t*)0xeaac62fff2bfec0 = t533;

    // 0xb390192e4a4b7772: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t534;
    *(uint8_t*)0xeaac62fff2bfec0 = t534;

    // 0xb390192e4a4b7774: add byte ptr [rax], al
    *(uint8_t*)0xeaac62fff2bfec0 = t535;
    *(uint8_t*)0xeaac62fff2bfec0 = t535;
```
