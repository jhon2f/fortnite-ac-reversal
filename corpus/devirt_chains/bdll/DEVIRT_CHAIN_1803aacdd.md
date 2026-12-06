# Devirtualized pseudocode — chain bdll_1803aacdd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aacdd` |
| seed | `0x7715f3459fb44b9b` |
| insns_emulated | `3243` |
| expected_insns | `721` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4ff1f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 717 |
| raw mem_writes | 5969 |
| stmts after lifting | 1938 |
| constant-only writes before fold | 969 |
| constant-only writes after fold  | 969 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 459 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4ff1f9
```

## CSE common sub-expressions

```
    t1 = (v2968 * v2869)
    t2 = zext<?>(v2985)
    t3 = (v2997 * v2986)
    t4 = (v3075 - v3005)
    t5 = (v3005 + v2961)
    t6 = (v3352 * v3009)
    t7 = (v3371 + v3343)
    t8 = (v3379 - v3371)
    t9 = (v3416 * v3009)
   t10 = (v3430 - v3424)
   t11 = (v3861 ^ v3857)
   t12 = (v3863 * v3857)
   t13 = (v3874 >> 0x3c)
   t14 = (v3883 >> 0x20)
   t15 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t16 = (v3892 ^ v3870)
   t17 = (v3906 * v3857)
   t18 = (v3919 ^ v3917)
   t19 = (v3921 * v3917)
   t20 = (v3932 >> 0x3c)
   t21 = (v3941 >> 0x20)
   t22 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
   t23 = (v3950 ^ v3928)
   t24 = (v3968 ^ v3966)
   t25 = (v3970 * v3966)
   t26 = (v3981 >> 0x3c)
   t27 = (v3990 >> 0x20)
   t28 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t29 = (v3964 * v3917)
   t30 = (v3999 ^ v3977)
   t31 = (v4010 * v3966)
   t32 = (v4017 ^ v3913)
   t33 = (v4030 ^ v4028)
   t34 = (v4032 * v4028)
   t35 = (v4043 >> 0x3c)
   t36 = (v4052 >> 0x20)
   t37 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t38 = (v4068 ^ v4021)
   t39 = (v4061 ^ v4039)
   t40 = (v4077 * v4028)
   t41 = (v4084 ^ v3913)
   t42 = (v4095 ^ v4088)
   t43 = (v4006 ^ v3913)
   t44 = (v4147 + v4129)
   t45 = (v4097 | v4070)
   t46 = concat(0x0, ((v4169 == 1) ? 0x1 : 0x0))
   t47 = (v4175 ^ v4173)
   t48 = (v4177 * v4173)
   t49 = (v4188 >> 0x3c)
   t50 = (v4197 >> 0x20)
   t51 = (v4199 >> (zext<64>(extract<7:0>(v4190)) & 0x3f))
   t52 = (v4206 ^ v4184)
   t53 = (v4213 * v4173)
   t54 = (v4220 ^ v3913)
   t55 = concat(0x0, ((v4239 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4245)
   t57 = (v4270 ^ v4266)
   t58 = (v4272 * v4266)
   t59 = (v4283 >> 0x3c)
   t60 = (v4292 >> 0x20)
   t61 = (v4294 >> (zext<64>(extract<7:0>(v4285)) & 0x3f))
   t62 = (v4301 ^ v4279)
   t63 = (v4317 ^ v4315)
   t64 = (v4319 * v4315)
   t65 = (v4330 >> 0x3c)
   t66 = (v4339 >> 0x20)
   t67 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t68 = (v4308 * v4266)
   t69 = (v4348 ^ v4326)
   t70 = (v4359 * v4315)
   t71 = (v4366 ^ v4355)
   t72 = (v4379 ^ v4377)
   t73 = (v4381 * v4377)
   t74 = (v4392 >> 0x3c)
   t75 = (v4401 >> 0x20)
   t76 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t77 = (v4417 ^ v4370)
   t78 = (v4410 ^ v4388)
   t79 = (v4426 * v4377)
   t80 = (v4433 ^ v4355)
   t81 = (v4444 ^ v4437)
   t82 = (v4446 | v4419)
   t83 = (v4462 ^ v4460)
   t84 = (v4464 * v4460)
   t85 = (v4475 >> 0x3c)
   t86 = (v4484 >> 0x20)
   t87 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t88 = (v4493 ^ v4471)
   t89 = (v4500 * v4460)
   t90 = (v4507 ^ v4355)
   t91 = (v4518 ^ v4511)
   t92 = (v4149 * v4253)
   t93 = (v4553 - v4527)
   t94 = (v4520 | v4453)
   t95 = concat(0x0, ((v4572 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4578)
   t97 = (v4601 ^ v4599)
   t98 = (v4603 * v4599)
   t99 = (v4614 >> 0x3c)
  t100 = (v4623 >> 0x20)
  t101 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
  t102 = (v4632 ^ v4610)
  t103 = (v4639 * v4599)
  t104 = (v4646 ^ v4355)
  t105 = (v4563 + v4527)
  t106 = (v4650 - v4657)
  t107 = (v4673 + v4665)
  t108 = (v4675 * v4586)
  t109 = concat(extract<63:8>(v3859), 0x0)
  t110 = (v4771 - v4657)
  t111 = (v4773 - v4683)
  t112 = (v5175 - v4657)
  t113 = (v5177 - v4683)
  t114 = (v5201 + v5193)
  t115 = (v4657 + v3167)
  t116 = (v5211 + v4683)
  t117 = (v5235 + v5227)
  t118 = (v5285 - v5283)
  t119 = (v5326 | v5328)
  t120 = (v5339 | v5295)
  t121 = (v5346 | v5330)
  t122 = (v5330 | v5306)
  t123 = (v5371 * v5287)
  t124 = (v5378 + v5283)
  t125 = (v5418 * v5414)
  t126 = (v5426 * v5328)
  t127 = (v5499 ^ v5501)
  t128 = (v5497 - v5503)
  t129 = (v5490 * v5510)
  t130 = (v5518 + v5503)
  t131 = (v5541 - v5440)
  t132 = (v5416 - v5440)
  t133 = (v5414 * v5501)
  t134 = (v5569 * v5501)
  t135 = (v5501 - v5440)
  t136 = (v5565 - v5440)
  t137 = (v5440 + v5553)
  t138 = (v5557 - v5553)
  t139 = (v5575 - v5553)
  t140 = (v5583 - v5553)
  t141 = (v5599 * v5623)
  t142 = (v5591 + v5625)
  t143 = (v5607 - v5625)
  t144 = (v5615 - v5625)
  t145 = (v5708 * v5434)
  t146 = (v5735 - v5716)
  t147 = (v5712 + v5745)
  t148 = (v5700 - v5760)
  t149 = (v5319 | v5778)
  t150 = (v5787 * v5789)
  t151 = (v5805 * v5710)
  t152 = (v5778 | v5623)
  t153 = (v5822 - v5807)
  t154 = (v5830 * v5815)
  t155 = (v5862 - v4129)
  t156 = (v5872 + v5864)
  t157 = (v5776 * v5813)
  t158 = (v5886 | v4535)
  t159 = (v5895 * v5811)
  t160 = (v5901 + v5897)
  t161 = (v5888 * v5903)
  t162 = (v5797 - v5807)
  t163 = (v5915 - v5838)
  t164 = (v5897 - v5911)
  t165 = (v5956 + v5948)
  t166 = (v5972 + v5980)
  t167 = (v6001 - v6003)
  t168 = (v6003 + v6013)
  t169 = (v6005 - v6013)
  t170 = (v6015 + v5882)
  t171 = (v6023 - v5882)
  t172 = (v5571 * v5780)
  t173 = (v6072 + v2970)
  t174 = (v6097 * v5780)
  t175 = (v6101 + v2809)
  t176 = (v6126 + v5838)
  t177 = (v6240 + v3167)
  t178 = (v6250 + v6242)
  t179 = (v6281 * v6283)
  t180 = (v6285 + v3450)
  t181 = (v6289 + v5911)
  t182 = (v6321 + v6313)
  t183 = (v6323 + v5262)
  t184 = (v6515 * v6513)
  t185 = (v6521 >> 0x20)
  t186 = (v6530 >> 0x3c)
  t187 = (v6523 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t188 = (v6539 ^ v6517)
  t189 = (v6548 * v6513)
  t190 = (v6555 ^ v6511)
  t191 = (v6566 * v6559)
  t192 = -(v6568)
  t193 = (v6584 * v6559)
  t194 = -(v6586)
  t195 = (v6602 * v6559)
  t196 = -(v6604)
  t197 = (v6620 * v6559)
  t198 = (v6626 ^ v6511)
  t199 = (v6628 ^ v6622)
  t200 = (v6642 * v6559)
  t201 = (v6648 - v6644)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2247)
  t259 = extract<55:48>(v2247)
  t260 = extract<47:40>(v2247)
  t261 = extract<39:32>(v2247)
  t262 = extract<31:24>(v2247)
  t263 = extract<23:16>(v2247)
  t264 = extract<15:8>(v2247)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2869)
  t287 = extract<55:48>(v2869)
  t288 = extract<47:40>(v2869)
  t289 = extract<39:32>(v2869)
  t290 = extract<31:24>(v2869)
  t291 = extract<23:16>(v2869)
  t292 = extract<15:8>(v2869)
  t293 = extract<63:56>(v2970)
  t294 = extract<55:48>(v2970)
  t295 = extract<47:40>(v2970)
  t296 = extract<39:32>(v2970)
  t297 = extract<31:24>(v2970)
  t298 = extract<23:16>(v2970)
  t299 = extract<15:8>(v2970)
  t300 = (extract<31:0>(v2970) >> 0x1f)
  t301 = extract<63:56>(v3180)
  t302 = extract<55:48>(v3180)
  t303 = extract<47:40>(v3180)
  t304 = extract<39:32>(v3180)
  t305 = extract<31:24>(v3180)
  t306 = extract<23:16>(v3180)
  t307 = extract<15:8>(v3180)
  t308 = extract<63:56>(v3193)
  t309 = extract<55:48>(v3193)
  t310 = extract<47:40>(v3193)
  t311 = extract<39:32>(v3193)
  t312 = extract<31:24>(v3193)
  t313 = extract<23:16>(v3193)
  t314 = extract<15:8>(v3193)
  t315 = extract<63:56>(v3208)
  t316 = extract<55:48>(v3208)
  t317 = extract<47:40>(v3208)
  t318 = extract<39:32>(v3208)
  t319 = extract<31:24>(v3208)
  t320 = extract<23:16>(v3208)
  t321 = extract<15:8>(v3208)
  t322 = extract<63:56>(v3221)
  t323 = extract<55:48>(v3221)
  t324 = extract<47:40>(v3221)
  t325 = extract<39:32>(v3221)
  t326 = extract<31:24>(v3221)
  t327 = extract<23:16>(v3221)
  t328 = extract<15:8>(v3221)
  t329 = extract<63:56>(v3234)
  t330 = extract<55:48>(v3234)
  t331 = extract<47:40>(v3234)
  t332 = extract<39:32>(v3234)
  t333 = extract<31:24>(v3234)
  t334 = extract<23:16>(v3234)
  t335 = extract<15:8>(v3234)
  t336 = extract<63:56>(v3260)
  t337 = extract<55:48>(v3260)
  t338 = extract<47:40>(v3260)
  t339 = extract<39:32>(v3260)
  t340 = extract<31:24>(v3260)
  t341 = extract<23:16>(v3260)
  t342 = extract<15:8>(v3260)
  t343 = extract<63:56>(v3273)
  t344 = extract<55:48>(v3273)
  t345 = extract<47:40>(v3273)
  t346 = extract<39:32>(v3273)
  t347 = extract<31:24>(v3273)
  t348 = extract<23:16>(v3273)
  t349 = extract<15:8>(v3273)
  t350 = extract<63:56>(v3299)
  t351 = extract<55:48>(v3299)
  t352 = extract<47:40>(v3299)
  t353 = extract<39:32>(v3299)
  t354 = extract<31:24>(v3299)
  t355 = extract<23:16>(v3299)
  t356 = extract<15:8>(v3299)
  t357 = extract<63:56>(v3009)
  t358 = extract<55:48>(v3009)
  t359 = extract<47:40>(v3009)
  t360 = extract<39:32>(v3009)
  t361 = extract<31:24>(v2985)
  t362 = extract<23:16>(v2985)
  t363 = extract<15:8>(v2985)
  t364 = extract<63:56>(v4129)
  t365 = extract<55:48>(v4129)
  t366 = extract<47:40>(v4129)
  t367 = extract<39:32>(v4129)
  t368 = extract<31:24>(v4129)
  t369 = extract<23:16>(v4129)
  t370 = extract<15:8>(v4129)
  t371 = (v4224 - v4231)
  t372 = (extract<31:0>(v4243) & extract<31:0>(v4171))
  t373 = extract<63:56>(v4246)
  t374 = extract<55:48>(v4246)
  t375 = extract<47:40>(v4246)
  t376 = extract<39:32>(v4246)
  t377 = extract<31:24>(v4245)
  t378 = extract<23:16>(v4245)
  t379 = extract<15:8>(v4245)
  t380 = (extract<31:0>(v4576) & 0x1)
  t381 = extract<63:56>(v4579)
  t382 = extract<55:48>(v4579)
  t383 = extract<47:40>(v4579)
  t384 = extract<39:32>(v4579)
  t385 = extract<31:24>(v4578)
  t386 = extract<23:16>(v4578)
  t387 = extract<15:8>(v4578)
  t388 = extract<63:56>(v5262)
  t389 = extract<55:48>(v5262)
  t390 = extract<47:40>(v5262)
  t391 = extract<39:32>(v5262)
  t392 = extract<31:24>(v5262)
  t393 = extract<23:16>(v5262)
  t394 = extract<15:8>(v5262)
  t395 = extract<63:56>(v5353)
  t396 = extract<55:48>(v5353)
  t397 = extract<47:40>(v5353)
  t398 = extract<39:32>(v5353)
  t399 = extract<31:24>(v5353)
  t400 = extract<23:16>(v5353)
  t401 = extract<15:8>(v5353)
  t402 = extract<63:56>(v5270)
  t403 = extract<55:48>(v5270)
  t404 = extract<47:40>(v5270)
  t405 = extract<39:32>(v5270)
  t406 = extract<31:24>(v5270)
  t407 = extract<23:16>(v5270)
  t408 = extract<15:8>(v5270)
  t409 = extract<63:56>(v5382)
  t410 = extract<55:48>(v5382)
  t411 = extract<47:40>(v5382)
  t412 = extract<39:32>(v5382)
  t413 = extract<31:24>(v5382)
  t414 = extract<23:16>(v5382)
  t415 = extract<15:8>(v5382)
  t416 = extract<63:56>(v5522)
  t417 = extract<55:48>(v5522)
  t418 = extract<47:40>(v5522)
  t419 = extract<39:32>(v5522)
  t420 = extract<31:24>(v5522)
  t421 = extract<23:16>(v5522)
  t422 = extract<15:8>(v5522)
  t423 = extract<63:56>(v5677)
  t424 = extract<55:48>(v5677)
  t425 = extract<47:40>(v5677)
  t426 = extract<39:32>(v5677)
  t427 = extract<31:24>(v5677)
  t428 = extract<23:16>(v5677)
  t429 = extract<15:8>(v5677)
  t430 = extract<63:56>(v5716)
  t431 = extract<55:48>(v5716)
  t432 = extract<47:40>(v5716)
  t433 = extract<39:32>(v5716)
  t434 = extract<31:24>(v5716)
  t435 = extract<23:16>(v5716)
  t436 = extract<15:8>(v5716)
  t437 = extract<63:56>(v5745)
  t438 = extract<55:48>(v5745)
  t439 = extract<47:40>(v5745)
  t440 = extract<39:32>(v5745)
  t441 = extract<31:24>(v5745)
  t442 = extract<23:16>(v5745)
  t443 = extract<15:8>(v5745)
  t444 = extract<63:56>(v5838)
  t445 = extract<55:48>(v5838)
  t446 = extract<47:40>(v5838)
  t447 = extract<39:32>(v5838)
  t448 = extract<31:24>(v5838)
  t449 = extract<23:16>(v5838)
  t450 = extract<15:8>(v5838)
  t451 = extract<63:56>(v6051)
  t452 = extract<55:48>(v6051)
  t453 = extract<47:40>(v6051)
  t454 = extract<39:32>(v6051)
  t455 = extract<31:24>(v6051)
  t456 = extract<23:16>(v6051)
  t457 = extract<15:8>(v6051)
  t458 = extract<63:56>(v6076)
  t459 = extract<55:48>(v6076)
  t460 = extract<47:40>(v6076)
  t461 = extract<39:32>(v6076)
  t462 = extract<31:24>(v6076)
  t463 = extract<23:16>(v6076)
  t464 = extract<15:8>(v6076)
  t465 = extract<63:56>(v6105)
  t466 = extract<55:48>(v6105)
  t467 = extract<47:40>(v6105)
  t468 = extract<39:32>(v6105)
  t469 = extract<31:24>(v6105)
  t470 = extract<23:16>(v6105)
  t471 = extract<15:8>(v6105)
  t472 = extract<63:56>(v6136)
  t473 = extract<55:48>(v6136)
  t474 = extract<47:40>(v6136)
  t475 = extract<39:32>(v6136)
  t476 = extract<31:24>(v6136)
  t477 = extract<23:16>(v6136)
  t478 = extract<15:8>(v6136)
  t479 = extract<63:56>(v6192)
  t480 = extract<55:48>(v6192)
  t481 = extract<47:40>(v6192)
  t482 = extract<39:32>(v6192)
  t483 = extract<31:24>(v6192)
  t484 = extract<23:16>(v6192)
  t485 = extract<15:8>(v6192)
  t486 = extract<63:56>(v6260)
  t487 = extract<55:48>(v6260)
  t488 = extract<47:40>(v6260)
  t489 = extract<39:32>(v6260)
  t490 = extract<31:24>(v6260)
  t491 = extract<23:16>(v6260)
  t492 = extract<15:8>(v6260)
  t493 = extract<63:56>(v6391)
  t494 = extract<55:48>(v6391)
  t495 = extract<47:40>(v6391)
  t496 = extract<39:32>(v6391)
  t497 = extract<31:24>(v6391)
  t498 = extract<23:16>(v6391)
  t499 = extract<15:8>(v6391)
  t500 = extract<63:56>(v6407)
  t501 = extract<55:48>(v6407)
  t502 = extract<47:40>(v6407)
  t503 = extract<39:32>(v6407)
  t504 = extract<31:24>(v6407)
  t505 = extract<23:16>(v6407)
  t506 = extract<15:8>(v6407)
  t507 = extract<63:56>(v6365)
  t508 = extract<55:48>(v6365)
  t509 = extract<47:40>(v6365)
  t510 = extract<39:32>(v6365)
  t511 = extract<31:24>(v6365)
  t512 = extract<23:16>(v6365)
  t513 = extract<15:8>(v6365)
  t514 = extract<63:56>(v6421)
  t515 = extract<55:48>(v6421)
  t516 = extract<47:40>(v6421)
  t517 = extract<39:32>(v6421)
  t518 = extract<31:24>(v6421)
  t519 = extract<23:16>(v6421)
  t520 = extract<15:8>(v6421)
  t521 = extract<63:56>(v6399)
  t522 = extract<55:48>(v6399)
  t523 = extract<47:40>(v6399)
  t524 = extract<39:32>(v6399)
  t525 = extract<31:24>(v6399)
  t526 = extract<23:16>(v6399)
  t527 = extract<15:8>(v6399)
  t528 = extract<7:0>(v6644)
  t529 = (0x2 * extract<7:0>(v6644))
  t530 = (0x3 * extract<7:0>(v6644))
  t531 = (0x4 * extract<7:0>(v6644))
  t532 = (0x5 * extract<7:0>(v6644))
  t533 = (0x6 * extract<7:0>(v6644))
  t534 = (0x7 * extract<7:0>(v6644))
  t535 = (0x8 * extract<7:0>(v6644))
  t536 = (0x9 * extract<7:0>(v6644))
  t537 = (0xa * extract<7:0>(v6644))
  t538 = (0xb * extract<7:0>(v6644))
  t539 = (0xc * extract<7:0>(v6644))
  t540 = (0xd * extract<7:0>(v6644))
  t541 = (0xe * extract<7:0>(v6644))
  t542 = (0xf * extract<7:0>(v6644))
  t543 = (0x10 * extract<7:0>(v6644))
  t544 = (0x11 * extract<7:0>(v6644))
  t545 = (0x12 * extract<7:0>(v6644))
  t546 = (0x13 * extract<7:0>(v6644))
  t547 = (0x14 * extract<7:0>(v6644))
  t548 = (0x15 * extract<7:0>(v6644))
  t549 = (0x16 * extract<7:0>(v6644))
  t550 = (0x17 * extract<7:0>(v6644))
  t551 = (0x18 * extract<7:0>(v6644))
  t552 = (0x19 * extract<7:0>(v6644))
  t553 = (0x1a * extract<7:0>(v6644))
  t554 = (0x1b * extract<7:0>(v6644))
  t555 = (0x1c * extract<7:0>(v6644))
  t556 = (0x1d * extract<7:0>(v6644))
  t557 = (0x1e * extract<7:0>(v6644))
  t558 = (0x1f * extract<7:0>(v6644))
  t559 = (0x20 * extract<7:0>(v6644))
  t560 = (0x21 * extract<7:0>(v6644))
  t561 = (0x22 * extract<7:0>(v6644))
  t562 = (0x23 * extract<7:0>(v6644))
  t563 = (0x24 * extract<7:0>(v6644))
  t564 = (0x25 * extract<7:0>(v6644))
  t565 = (0x26 * extract<7:0>(v6644))
  t566 = (0x27 * extract<7:0>(v6644))
  t567 = (0x28 * extract<7:0>(v6644))
  t568 = (0x29 * extract<7:0>(v6644))
  t569 = (0x2a * extract<7:0>(v6644))
  t570 = (0x2b * extract<7:0>(v6644))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816f218f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a18d7b: mov rbp, rsp
    rbp = v2770;

    // 0x180a18d85: mov rbx, r12
    rbx = v2673;

    // 0x180a18d88: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180a18db6: mov r8, r9
    r8 = v2809;

    // 0x180a18dcc: mov r11, qword ptr [rbx + 0xa0]
    r11 = v2055;

    // 0x180a18de5: mov rdi, r9
    rdi = v2809;

    // 0x180a18e1b: imul rax, r11
    rax = t1;

    // 0x180a18e26: shr eax, 0x1f
    rax = t2;

    // 0x180a18e30: mov r11, r14
    r11 = v2993;

    // 0x180a18e36: imul r11, rax
    r11 = t3;

    // 0x180a18e3a: mov r13, rax
    r13 = v2986;

    // 0x180a18e3d: mov r15, qword ptr [rbx + 0x198]
    r15 = v2731;

    // 0x180a18e77: sub r15, r11
    r15 = t4;

    // 0x180a18e7a: imul r15, rdx
    r15 = v3083;

    // 0x180a18e9c: lea rsi, [r11 + rsi]
    rsi = t5;

    // 0x180a18ea4: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x180a18eae: mov rax, qword ptr [rbx + 8]
    rax = v2059;

    // 0x180a18eb6: mov rax, qword ptr [rbx + 0x38]
    rax = v2050;

    // 0x180a18ebe: mov r10, qword ptr [rbx + 0x50]
    r10 = v2234;

    // 0x180a18ec2: mov rax, qword ptr [rbx + 0x78]
    rax = v2048;

    // 0x180a18ecd: mov rax, qword ptr [rbx + 0x80]
    rax = v2049;

    // 0x180a18edb: mov rax, qword ptr [rbx + 0xf0]
    rax = v2247;

    // 0x180a18ef4: mov rax, qword ptr [rbx + 0x120]
    rax = v2058;

    // 0x180a18f02: mov rax, qword ptr [rbx + 0x138]
    rax = v2053;

    // 0x180a18f10: mov rax, qword ptr [rbx + 0x170]
    rax = v2411;

    // 0x180a18f1e: mov r8, qword ptr [rbx + 0x178]
    r8 = v2057;

    // 0x180a18f4f: mov rsi, r14
    rsi = v2993;

    // 0x180a18f59: imul rsi, r13
    rsi = t6;

    // 0x180a18f61: mov rdi, rax
    rdi = v3375;

    // 0x180a18f67: lea r8, [rsi + r9]
    r8 = t7;

    // 0x180a18f6b: sub rdi, rsi
    rdi = t8;

    // 0x180a18f6e: mov r11, rdx
    r11 = v3071;

    // 0x180a18f71: imul rdi, rdx
    rdi = v3389;

    // 0x180a18f7d: sub r14, rsi
    r14 = v2993;

    // 0x180a18f80: imul r14, r13
    r14 = t9;

    // 0x180a18f84: mov rdi, rax
    rdi = v3375;

    // 0x180a18f87: sub rdi, rsi
    rdi = v3428;

    // 0x180a18f8a: sub rdi, r14
    rdi = t10;

    // 0x180a18f8d: imul rdi, rdx
    rdi = v3438;

    // 0x180a18f91: mov rax, r10
    rax = v3206;

    // 0x180a18fc4: mov r13, rax
    r13 = v3450;

    // 0x180a18fea: or r12, r8
    r12 = v3565;

    // 0x180a18ff5: mov r8, rsi
    r8 = v3590;

    // 0x180a18ffb: imul r8, r11
    r8 = v3594;

    // 0x180a1904a: or r12, r8
    r12 = v3707;

    // 0x180a19054: imul rsi, r11
    rsi = v3732;

    // 0x180a19080: mov rax, qword ptr [rbp - 0x30]
    rax = v3403;

    // 0x180a19084: lea rax, [r14 + rax]
    rax = v3424;

    // 0x180a1908c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3312;

    // 0x180a190ab: mov r14, qword ptr [rbp - 0x28]
    r14 = v3193;

    // 0x180a190af: mov rdi, r14
    rdi = v3859;

    // 0x180a190b2: xor rdi, rsi
    rdi = t11;

    // 0x180a190b5: imul rdi, rsi
    rdi = t12;

    // 0x180a190b9: mov rcx, rdi
    rcx = v3870;

    // 0x180a190bc: shr rcx, 0x3c
    rcx = t13;

    // 0x180a190c0: mov rax, rdi
    rax = v3870;

    // 0x180a190c3: shr rax, 0x20
    rax = t14;

    // 0x180a190c7: shr rax, cl
    rax = t15;

    // 0x180a190ca: or r12, rdx
    r12 = v3841;

    // 0x180a190cd: xor rax, rdi
    rax = t16;

    // 0x180a190d0: imul rax, rsi
    rax = t17;

    // 0x180a190de: mov rsi, r14
    rsi = v3859;

    // 0x180a190e1: xor rsi, rdx
    rsi = t18;

    // 0x180a190e4: imul rsi, rdx
    rsi = t19;

    // 0x180a190e8: mov rcx, rsi
    rcx = v3928;

    // 0x180a190eb: shr rcx, 0x3c
    rcx = t20;

    // 0x180a190ef: mov rdi, rsi
    rdi = v3928;

    // 0x180a190f2: shr rdi, 0x20
    rdi = t21;

    // 0x180a190f6: shr rdi, cl
    rdi = t22;

    // 0x180a190f9: xor rdi, rsi
    rdi = t23;

    // 0x180a190fc: mov r8, rdi
    r8 = v3957;

    // 0x180a19109: mov r9, r14
    r9 = v3859;

    // 0x180a1910c: xor r9, rdi
    r9 = t24;

    // 0x180a1910f: imul r9, rdi
    r9 = t25;

    // 0x180a19113: mov rcx, r9
    rcx = v3977;

    // 0x180a19116: shr rcx, 0x3c
    rcx = t26;

    // 0x180a1911a: mov rsi, r9
    rsi = v3977;

    // 0x180a1911d: shr rsi, 0x20
    rsi = t27;

    // 0x180a19121: shr rsi, cl
    rsi = t28;

    // 0x180a19124: imul r8, rdx
    r8 = t29;

    // 0x180a19128: xor rsi, r9
    rsi = t30;

    // 0x180a1912b: imul rsi, rdi
    rsi = t31;

    // 0x180a1912f: xor rsi, rax
    rsi = t32;

    // 0x180a1913c: mov rdi, r14
    rdi = v3859;

    // 0x180a1913f: xor rdi, rdx
    rdi = t33;

    // 0x180a19142: imul rdi, rdx
    rdi = t34;

    // 0x180a19146: mov rcx, rdi
    rcx = v4039;

    // 0x180a19149: shr rcx, 0x3c
    rcx = t35;

    // 0x180a1914d: mov r9, rdi
    r9 = v4039;

    // 0x180a19150: shr r9, 0x20
    r9 = t36;

    // 0x180a19154: shr r9, cl
    r9 = t37;

    // 0x180a19161: xor rcx, rsi
    rcx = t38;

    // 0x180a19164: xor r9, rdi
    r9 = t39;

    // 0x180a19167: imul r9, rdx
    r9 = t40;

    // 0x180a1916b: xor r9, rax
    r9 = t41;

    // 0x180a19178: xor rsi, r9
    rsi = t42;

    // 0x180a19182: imul rdx, r11
    rdx = v4106;

    // 0x180a1918a: xor r8, rax
    r8 = t43;

    // 0x180a1919b: add r13, r8
    r13 = t44;

    // 0x180a191a0: or rsi, rcx
    rsi = t45;

    // 0x180a191a3: sete dl
    rdx = t46;

    // 0x180a191b0: mov r9, r14
    r9 = v3859;

    // 0x180a191b3: xor r9, rsi
    r9 = t47;

    // 0x180a191b6: imul r9, rsi
    r9 = t48;

    // 0x180a191ba: mov rcx, r9
    rcx = v4184;

    // 0x180a191bd: shr rcx, 0x3c
    rcx = t49;

    // 0x180a191c1: mov r10, r9
    r10 = v4184;

    // 0x180a191c4: shr r10, 0x20
    r10 = t50;

    // 0x180a191c8: shr r10, cl
    r10 = t51;

    // 0x180a191cb: xor r10, r9
    r10 = t52;

    // 0x180a191ce: imul r10, rsi
    r10 = t53;

    // 0x180a191d2: xor r10, rax
    r10 = t54;

    // 0x180a191e7: sete al
    rax = t55;

    // 0x180a191ea: and eax, edx
    rax = t56;

    // 0x180a191ec: mov rdi, rax
    rdi = v4246;

    // 0x180a191fd: mov r15, qword ptr [rbp - 0x38]
    r15 = v3180;

    // 0x180a19201: mov rdx, r15
    rdx = v4268;

    // 0x180a19204: xor rdx, rax
    rdx = t57;

    // 0x180a19207: imul rdx, rax
    rdx = t58;

    // 0x180a1920b: mov rcx, rdx
    rcx = v4279;

    // 0x180a1920e: shr rcx, 0x3c
    rcx = t59;

    // 0x180a19212: mov rsi, rdx
    rsi = v4279;

    // 0x180a19215: shr rsi, 0x20
    rsi = t60;

    // 0x180a19219: shr rsi, cl
    rsi = t61;

    // 0x180a1921c: xor rsi, rdx
    rsi = t62;

    // 0x180a19229: mov r10, r15
    r10 = v4268;

    // 0x180a1922c: xor r10, r9
    r10 = t63;

    // 0x180a1922f: imul r10, r9
    r10 = t64;

    // 0x180a19233: mov rcx, r10
    rcx = v4326;

    // 0x180a19236: shr rcx, 0x3c
    rcx = t65;

    // 0x180a1923a: mov rdx, r10
    rdx = v4326;

    // 0x180a1923d: shr rdx, 0x20
    rdx = t66;

    // 0x180a19241: shr rdx, cl
    rdx = t67;

    // 0x180a19244: imul rsi, rax
    rsi = t68;

    // 0x180a19248: xor rdx, r10
    rdx = t69;

    // 0x180a1924b: imul rdx, r9
    rdx = t70;

    // 0x180a1924f: xor rdx, rsi
    rdx = t71;

    // 0x180a1925c: mov r9, r15
    r9 = v4268;

    // 0x180a1925f: xor r9, rax
    r9 = t72;

    // 0x180a19262: imul r9, rax
    r9 = t73;

    // 0x180a19266: mov rcx, r9
    rcx = v4388;

    // 0x180a19269: shr rcx, 0x3c
    rcx = t74;

    // 0x180a1926d: mov r10, r9
    r10 = v4388;

    // 0x180a19270: shr r10, 0x20
    r10 = t75;

    // 0x180a19274: shr r10, cl
    r10 = t76;

    // 0x180a19281: xor rcx, rdx
    rcx = t77;

    // 0x180a19284: xor r10, r9
    r10 = t78;

    // 0x180a19287: imul r10, rax
    r10 = t79;

    // 0x180a1928b: xor r10, rsi
    r10 = t80;

    // 0x180a19298: xor rax, r10
    rax = t81;

    // 0x180a1929b: or rax, rcx
    rax = t82;

    // 0x180a192a8: mov r9, r15
    r9 = v4268;

    // 0x180a192ab: xor r9, rdx
    r9 = t83;

    // 0x180a192ae: imul r9, rdx
    r9 = t84;

    // 0x180a192b2: mov rcx, r9
    rcx = v4471;

    // 0x180a192b5: shr rcx, 0x3c
    rcx = t85;

    // 0x180a192b9: mov r10, r9
    r10 = v4471;

    // 0x180a192bc: shr r10, 0x20
    r10 = t86;

    // 0x180a192c0: shr r10, cl
    r10 = t87;

    // 0x180a192c3: xor r10, r9
    r10 = t88;

    // 0x180a192c6: imul r10, rdx
    r10 = t89;

    // 0x180a192ca: xor r10, rsi
    r10 = t90;

    // 0x180a192d7: xor rcx, r10
    rcx = t91;

    // 0x180a192da: imul r13, rdi
    r13 = t92;

    // 0x180a192de: mov r8, qword ptr [rbp - 0x48]
    r8 = v3011;

    // 0x180a192f6: sub rdi, r13
    rdi = t93;

    // 0x180a192f9: imul rdi, rdx
    rdi = v4555;

    // 0x180a192fd: or rcx, rax
    rcx = t94;

    // 0x180a19305: sete al
    rax = t95;

    // 0x180a19308: and eax, r11d
    rax = t96;

    // 0x180a1930b: mov rdx, rax
    rdx = v4579;

    // 0x180a1931f: mov r9, r15
    r9 = v4268;

    // 0x180a19322: xor r9, rax
    r9 = t97;

    // 0x180a19325: imul r9, rax
    r9 = t98;

    // 0x180a19329: mov rcx, r9
    rcx = v4610;

    // 0x180a1932c: shr rcx, 0x3c
    rcx = t99;

    // 0x180a19330: mov rbx, r9
    rbx = v4610;

    // 0x180a19333: shr rbx, 0x20
    rbx = t100;

    // 0x180a19337: shr rbx, cl
    rbx = t101;

    // 0x180a1933a: xor rbx, r9
    rbx = t102;

    // 0x180a1933d: imul rbx, rax
    rbx = t103;

    // 0x180a19341: xor rbx, rsi
    rbx = t104;

    // 0x180a19344: add rdi, r13
    rdi = t105;

    // 0x180a19347: sub rbx, rdi
    rbx = t106;

    // 0x180a19354: add r10, rbx
    r10 = t107;

    // 0x180a19357: imul r10, rdx
    r10 = t108;

    // 0x180a19381: seta r14b
    r14 = t109;

    // 0x180a1938f: mov r11, qword ptr [rbp - 0x90]
    r11 = v3286;

    // 0x180a19396: mov rbx, r11
    rbx = v4731;

    // 0x180a19399: xor rbx, rax
    rbx = v4729;

    // 0x180a193a0: mov rcx, rbx
    rcx = v4742;

    // 0x180a193a7: mov r13, rbx
    r13 = v4742;

    // 0x180a193bb: sub r9, rdi
    r9 = t110;

    // 0x180a193be: sub r9, r10
    r9 = t111;

    // 0x180a193d2: mov rax, r11
    rax = v4731;

    // 0x180a193d5: xor rax, rbx
    rax = v4800;

    // 0x180a193dc: mov rcx, rax
    rcx = v4811;

    // 0x180a193e3: mov rdx, rax
    rdx = v4811;

    // 0x180a19401: mov rax, r11
    rax = v4731;

    // 0x180a19404: xor rax, rsi
    rax = v4858;

    // 0x180a1940b: mov rcx, rax
    rcx = v4869;

    // 0x180a19412: mov rbx, rax
    rbx = v4869;

    // 0x180a19440: mov rsi, r8
    rsi = v4531;

    // 0x180a19462: mov r15, r11
    r15 = v4731;

    // 0x180a19465: mov rax, r11
    rax = v4731;

    // 0x180a19468: xor rax, r8
    rax = v4962;

    // 0x180a1946f: mov rcx, rax
    rcx = v4975;

    // 0x180a19476: mov rsi, rax
    rsi = v4975;

    // 0x180a1949d: mov rax, qword ptr [rbp - 0x10]
    rax = v3572;

    // 0x180a194a1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3602;

    // 0x180a194ad: mov rax, qword ptr [rbp - 0x18]
    rax = v3714;

    // 0x180a194b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3740;

    // 0x180a194bd: mov rax, qword ptr [rbp - 0x40]
    rax = v4114;

    // 0x180a194d7: mov rsi, r15
    rsi = v4964;

    // 0x180a194da: xor rsi, rax
    rsi = v5097;

    // 0x180a194e1: mov rcx, rsi
    rcx = v5108;

    // 0x180a194e8: mov r8, rsi
    r8 = v5108;

    // 0x180a19506: mov rax, r8
    rax = v5157;

    // 0x180a19509: sub rax, rdi
    rax = t112;

    // 0x180a1950c: sub rax, r10
    rax = t113;

    // 0x180a1950f: sub rax, r9
    rax = v5185;

    // 0x180a1951c: add rcx, rax
    rcx = t114;

    // 0x180a1951f: add rdi, qword ptr [rbp - 0xa8]
    rdi = t115;

    // 0x180a19526: add rdi, r10
    rdi = t116;

    // 0x180a19529: add rdi, r9
    rdi = v5219;

    // 0x180a19536: add rax, rdi
    rax = t117;

    // 0x180a19539: mov r12, r11
    r12 = v5139;

    // 0x180a19544: add rax, rcx
    rax = v5237;

    // 0x180a19547: mov r9, rax
    r9 = v5262;

    // 0x180a1954e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3273;

    // 0x180a19555: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3193;

    // 0x180a19559: sub rdi, rsi
    rdi = t118;

    // 0x180a1955c: mov rax, qword ptr [rbp - 0x78]
    rax = v4535;

    // 0x180a19560: mov rcx, rax
    rcx = v5295;

    // 0x180a19563: or rcx, r13
    rcx = v5297;

    // 0x180a19566: mov r10, rcx
    r10 = v5299;

    // 0x180a1956d: or r12, qword ptr [rbp - 0x88]
    r12 = v4579;

    // 0x180a19574: mov rdx, r12
    rdx = v5319;

    // 0x180a19577: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4246;

    // 0x180a1957b: or rdx, rcx
    rdx = t119;

    // 0x180a1957e: mov r8, qword ptr [rbp - 0x58]
    r8 = v3009;

    // 0x180a19582: or r8, r13
    r8 = v5337;

    // 0x180a19585: or r8, rax
    r8 = t120;

    // 0x180a19588: or r8, rdx
    r8 = t121;

    // 0x180a1958f: or rdx, r10
    rdx = t122;

    // 0x180a19592: imul rdx, rdi
    rdx = t123;

    // 0x180a19596: add rdx, rsi
    rdx = t124;

    // 0x180a19599: mov r11, qword ptr [rbp - 0x98]
    r11 = v2792;

    // 0x180a195b1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3208;

    // 0x180a195b8: mov r9, r14
    r9 = v5416;

    // 0x180a195bb: imul r9, rdi
    r9 = t125;

    // 0x180a195bf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5050;

    // 0x180a195c3: sub r9, rdx
    r9 = v5420;

    // 0x180a195c6: mov r8, rcx
    r8 = v5328;

    // 0x180a195c9: imul r9, rcx
    r9 = t126;

    // 0x180a195cd: add r9, rdx
    r9 = v5436;

    // 0x180a195db: mov r10, qword ptr [rbp - 0x68]
    r10 = v3041;

    // 0x180a195df: or r10, rsi
    r10 = v5454;

    // 0x180a195e2: or r10, r13
    r10 = v4947;

    // 0x180a195e5: mov rcx, r13
    rcx = v4947;

    // 0x180a195ef: or r10, r12
    r10 = v5319;

    // 0x180a195f2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3260;

    // 0x180a195f9: mov rdx, r13
    rdx = v5497;

    // 0x180a195fc: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2869;

    // 0x180a19603: xor rdx, rbx
    rdx = t127;

    // 0x180a19606: sub r13, rdx
    r13 = t128;

    // 0x180a19609: imul r10, r13
    r10 = t129;

    // 0x180a1960d: add r10, rdx
    r10 = t130;

    // 0x180a19614: mov r10, rdx
    r10 = v5503;

    // 0x180a19617: sub r10, r9
    r10 = t131;

    // 0x180a1961a: mov r13, rax
    r13 = v5295;

    // 0x180a1961d: imul r10, rax
    r10 = v5543;

    // 0x180a19621: sub r14, r9
    r14 = t132;

    // 0x180a19624: imul rdi, rbx
    rdi = t133;

    // 0x180a19632: imul r15, rbx
    r15 = t134;

    // 0x180a19636: sub rbx, r9
    rbx = t135;

    // 0x180a19639: sub rdi, r9
    rdi = t136;

    // 0x180a1963c: add r9, r10
    r9 = t137;

    // 0x180a1963f: sub r14, r10
    r14 = t138;

    // 0x180a19642: sub rbx, r10
    rbx = t139;

    // 0x180a19645: sub rdi, r10
    rdi = t140;

    // 0x180a19648: mov rax, qword ptr [rbp - 0x88]
    rax = v4579;

    // 0x180a1964f: imul r14, rax
    r14 = t141;

    // 0x180a19653: add r9, r14
    r9 = t142;

    // 0x180a19656: sub rbx, r14
    rbx = t143;

    // 0x180a19659: sub rdi, r14
    rdi = t144;

    // 0x180a19660: add r9, rbx
    r9 = v5629;

    // 0x180a19663: sub rdi, rbx
    rdi = v5645;

    // 0x180a1966b: add rdi, r9
    rdi = v5657;

    // 0x180a19672: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3221;

    // 0x180a19679: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5082;

    // 0x180a1967d: sub r9, rcx
    r9 = v5696;

    // 0x180a19680: mov rdi, r9
    rdi = v5700;

    // 0x180a19683: mov r10, r8
    r10 = v5434;

    // 0x180a19686: imul rdi, r8
    rdi = t145;

    // 0x180a1968a: add rcx, rdi
    rcx = v5712;

    // 0x180a19691: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3180;

    // 0x180a19695: sub rdx, rcx
    rdx = t146;

    // 0x180a19698: imul rdx, r13
    rdx = v5737;

    // 0x180a196a0: add rdi, rdx
    rdi = t147;

    // 0x180a196a3: sub r9, rdi
    r9 = t148;

    // 0x180a196a6: mov rdi, r9
    rdi = v5768;

    // 0x180a196a9: mov r13, qword ptr [rbp - 0x28]
    r13 = v5299;

    // 0x180a196ad: or r12, r13
    r12 = t149;

    // 0x180a196ba: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3234;

    // 0x180a196be: imul rcx, rdx
    rcx = t150;

    // 0x180a196c2: mov r8, qword ptr [rbp - 0x20]
    r8 = v5067;

    // 0x180a196c6: sub rcx, r8
    rcx = v5791;

    // 0x180a196c9: mov rbx, rcx
    rbx = v5797;

    // 0x180a196cc: imul rbx, r10
    rbx = t151;

    // 0x180a196d0: mov r11, r10
    r11 = v5710;

    // 0x180a196d3: mov r10, rax
    r10 = v5623;

    // 0x180a196d6: or r13, rax
    r13 = t152;

    // 0x180a196d9: sub rdx, r8
    rdx = v5789;

    // 0x180a196dc: sub rdx, rbx
    rdx = t153;

    // 0x180a196df: imul rdx, r13
    rdx = t154;

    // 0x180a196e7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4704;

    // 0x180a196ee: or r13, rsi
    r13 = v5853;

    // 0x180a196f1: mov rax, qword ptr [rbp - 0x40]
    rax = v5157;

    // 0x180a196f5: sub rax, qword ptr [rbp - 0x30]
    rax = t155;

    // 0x180a19703: add r14, rax
    r14 = t156;

    // 0x180a19706: imul rdi, r10
    rdi = t157;

    // 0x180a1970a: mov r9, r10
    r9 = v5813;

    // 0x180a1970d: or r9, qword ptr [rbp - 0x78]
    r9 = t158;

    // 0x180a1971b: imul r8, r11
    r8 = t159;

    // 0x180a19729: add rax, r8
    rax = t160;

    // 0x180a1972c: imul r9, rax
    r9 = t161;

    // 0x180a19730: sub rcx, rbx
    rcx = t162;

    // 0x180a19733: sub rcx, rdx
    rcx = t163;

    // 0x180a19736: mov r11, qword ptr [rbp - 0x18]
    r11 = v5139;

    // 0x180a1973e: or r13, r11
    r13 = v5855;

    // 0x180a19745: sub r8, r9
    r8 = t164;

    // 0x180a19752: add rsi, r8
    rsi = t165;

    // 0x180a19755: mov rax, qword ptr [rbp - 0xb0]
    rax = v4947;

    // 0x180a19760: sub r8, rsi
    r8 = v5948;

    // 0x180a1976d: add r8, rdx
    r8 = t166;

    // 0x180a19774: or r11, rax
    r11 = v5966;

    // 0x180a19777: mov rax, qword ptr [rbp - 0xf0]
    rax = v3299;

    // 0x180a1977e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5716;

    // 0x180a19782: sub rax, r10
    rax = t167;

    // 0x180a19785: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5745;

    // 0x180a19789: add r10, rdx
    r10 = t168;

    // 0x180a1978c: sub rax, rdx
    rax = t169;

    // 0x180a1978f: add r10, rdi
    r10 = t170;

    // 0x180a19792: sub rax, rdi
    rax = t171;

    // 0x180a19799: add rax, r10
    rax = v6031;

    // 0x180a1979c: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x180a197aa: imul r15, r12
    r15 = t172;

    // 0x180a197ae: add r15, qword ptr [rbp - 0x108]
    r15 = t173;

    // 0x180a197ce: imul rdx, r12
    rdx = t174;

    // 0x180a197d2: add rdx, qword ptr [rbp - 0x100]
    rdx = t175;

    // 0x180a197e0: mov rax, qword ptr [rbp - 0x20]
    rax = v5067;

    // 0x180a197e4: lea rdx, [rbx + rax]
    rdx = v5807;

    // 0x180a197e8: add rdx, qword ptr [rbp - 0x60]
    rdx = t176;

    // 0x180a197ec: add rcx, rdx
    rcx = v6128;

    // 0x180a197f6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3286;

    // 0x180a197ff: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3247;

    // 0x180a19806: sub rdi, rcx
    rdi = v6159;

    // 0x180a19809: imul r13, rdi
    r13 = v6161;

    // 0x180a1980d: add r13, rcx
    r13 = v6169;

    // 0x180a19817: mov rax, qword ptr [rbp - 0x68]
    rax = v5522;

    // 0x180a19822: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3312;

    // 0x180a19829: sub rdx, rcx
    rdx = v6155;

    // 0x180a1982c: mov rax, qword ptr [rbp - 0x58]
    rax = v5353;

    // 0x180a19834: add rax, rcx
    rax = v6205;

    // 0x180a1983e: mov rax, qword ptr [rbp - 0x30]
    rax = v4129;

    // 0x180a19842: add rax, qword ptr [rbp - 0xa8]
    rax = t177;

    // 0x180a19853: add rcx, rax
    rcx = t178;

    // 0x180a19856: add rcx, r14
    rcx = v6252;

    // 0x180a19860: mov r12, r10
    r12 = v6059;

    // 0x180a19863: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4246;

    // 0x180a19871: imul rcx, rax
    rcx = t179;

    // 0x180a19875: add rcx, qword ptr [rbp - 0xd8]
    rcx = t180;

    // 0x180a1987c: add rcx, r9
    rcx = t181;

    // 0x180a1987f: add rcx, rsi
    rcx = v6297;

    // 0x180a19882: add rcx, r8
    rcx = v6305;

    // 0x180a1988f: add rax, rcx
    rax = t182;

    // 0x180a19892: add rax, qword ptr [rbp - 0x50]
    rax = t183;

    // 0x180a1989d: pop rbp
    rbp = v2057;

    // 0x1803be10f: mov rsp, r12
    rsp = v6279;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5382;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5677;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6051;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6076;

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
    rbx = v6136;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6173;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6192;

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
    rax = v6221;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v6379;

    // 0x18019f210: mov r8, rcx
    r8 = v6379;

    // 0x18019f213: imul r8, rax
    r8 = t184;

    // 0x18019f217: mov r14, r8
    r14 = v6517;

    // 0x18019f21a: shr r14, 0x20
    r14 = t185;

    // 0x18019f21e: mov rcx, r8
    rcx = v6517;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t186;

    // 0x18019f225: shr r14, cl
    r14 = t187;

    // 0x18019f228: mov rsi, rdx
    rsi = v6381;

    // 0x18019f22b: xor r14, r8
    r14 = t188;

    // 0x18019f22e: imul r14, rax
    r14 = t189;

    // 0x18019f232: xor r14, rdi
    r14 = t190;

    // 0x18019f23f: imul rax, r14
    rax = t191;

    // 0x18019f24a: neg rax
    rax = t192;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t193;

    // 0x18019f266: neg rax
    rax = t194;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t195;

    // 0x18019f282: neg rax
    rax = t196;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t197;

    // 0x18019f2a1: xor r8, rdi
    r8 = t198;

    // 0x18019f2a4: xor r8, rax
    r8 = t199;

    // 0x18019f2b1: imul rax, r14
    rax = t200;

    // 0x18019f2bc: sub r9, rax
    r9 = t201;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee7f = t209;
    *(uint8_t*)0x7fff001fee7e = t210;
    *(uint8_t*)0x7fff001fee7d = t211;
    *(uint8_t*)0x7fff001fee7c = t212;
    *(uint8_t*)0x7fff001fee7b = t213;
    *(uint8_t*)0x7fff001fee7a = t214;
    *(uint8_t*)0x7fff001fee79 = t215;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001feebf = t223;
    *(uint8_t*)0x7fff001feebe = t224;
    *(uint8_t*)0x7fff001feebd = t225;
    *(uint8_t*)0x7fff001feebc = t226;
    *(uint8_t*)0x7fff001feebb = t227;
    *(uint8_t*)0x7fff001feeba = t228;
    *(uint8_t*)0x7fff001feeb9 = t229;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t230;
    *(uint8_t*)0x7fff001feec6 = t231;
    *(uint8_t*)0x7fff001feec5 = t232;
    *(uint8_t*)0x7fff001feec4 = t233;
    *(uint8_t*)0x7fff001feec3 = t234;
    *(uint8_t*)0x7fff001feec2 = t235;
    *(uint8_t*)0x7fff001feec1 = t236;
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
    *(uint8_t*)0x7fff001feee7 = t237;
    *(uint8_t*)0x7fff001feee6 = t238;
    *(uint8_t*)0x7fff001feee5 = t239;
    *(uint8_t*)0x7fff001feee4 = t240;
    *(uint8_t*)0x7fff001feee3 = t241;
    *(uint8_t*)0x7fff001feee2 = t242;
    *(uint8_t*)0x7fff001feee1 = t243;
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
    *(uint8_t*)0x7fff001feeff = t244;
    *(uint8_t*)0x7fff001feefe = t245;
    *(uint8_t*)0x7fff001feefd = t246;
    *(uint8_t*)0x7fff001feefc = t247;
    *(uint8_t*)0x7fff001feefb = t248;
    *(uint8_t*)0x7fff001feefa = t249;
    *(uint8_t*)0x7fff001feef9 = t250;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t251;
    *(uint8_t*)0x7fff001fef0e = t252;
    *(uint8_t*)0x7fff001fef0d = t253;
    *(uint8_t*)0x7fff001fef0c = t254;
    *(uint8_t*)0x7fff001fef0b = t255;
    *(uint8_t*)0x7fff001fef0a = t256;
    *(uint8_t*)0x7fff001fef09 = t257;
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
    *(uint8_t*)0x7fff001fef37 = t258;
    *(uint8_t*)0x7fff001fef36 = t259;
    *(uint8_t*)0x7fff001fef35 = t260;
    *(uint8_t*)0x7fff001fef34 = t261;
    *(uint8_t*)0x7fff001fef33 = t262;
    *(uint8_t*)0x7fff001fef32 = t263;
    *(uint8_t*)0x7fff001fef31 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef7f = t272;
    *(uint8_t*)0x7fff001fef7e = t273;
    *(uint8_t*)0x7fff001fef7d = t274;
    *(uint8_t*)0x7fff001fef7c = t275;
    *(uint8_t*)0x7fff001fef7b = t276;
    *(uint8_t*)0x7fff001fef7a = t277;
    *(uint8_t*)0x7fff001fef79 = t278;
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
    *(uint8_t*)0x7fff001fefbf = t279;
    *(uint8_t*)0x7fff001fefbe = t280;
    *(uint8_t*)0x7fff001fefbd = t281;
    *(uint8_t*)0x7fff001fefbc = t282;
    *(uint8_t*)0x7fff001fefbb = t283;
    *(uint8_t*)0x7fff001fefba = t284;
    *(uint8_t*)0x7fff001fefb9 = t285;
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

    // 0x1803aacf4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816f21a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816f21b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a18d7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a18d90: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x180a18dc3: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x38;

    // 0x180a18dd3: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t286;
    *(uint8_t*)0x7fff001fed4e = t287;
    *(uint8_t*)0x7fff001fed4d = t288;
    *(uint8_t*)0x7fff001fed4c = t289;
    *(uint8_t*)0x7fff001fed4b = t290;
    *(uint8_t*)0x7fff001fed4a = t291;
    *(uint8_t*)0x7fff001fed49 = t292;
    *(uint64_t*)0x7fff001fed48 = v2869;

    // 0x180a18de8: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0xbd;
    *(uint8_t*)0x7fff001fed35 = 0xd6;
    *(uint8_t*)0x7fff001fed34 = 0xfc;
    *(uint8_t*)0x7fff001fed33 = 0x27;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0xb0;
    *(uint64_t*)0x7fff001fed30 = v2809;

    // 0x180a18df3: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a18e1f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t293;
    *(uint8_t*)0x7fff001fed2e = t294;
    *(uint8_t*)0x7fff001fed2d = t295;
    *(uint8_t*)0x7fff001fed2c = t296;
    *(uint8_t*)0x7fff001fed2b = t297;
    *(uint8_t*)0x7fff001fed2a = t298;
    *(uint8_t*)0x7fff001fed29 = t299;
    *(uint64_t*)0x7fff001fed28 = v2970;

    // 0x180a18e26: shr eax, 0x1f
    *(bytes<0>*)<sym> = t300;

    // 0x180a18e44: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3011;

    // 0x180a18e54: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x1c9e518c9038e4b;

    // 0x180a18e5a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3041;

    // 0x180a18e6a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1c9e518c9038e4c;

    // 0x180a18e85: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x58;

    // 0x180a18e99: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a18ea7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xfb;
    *(uint8_t*)0x7fff001fed8e = 0xa4;
    *(uint8_t*)0x7fff001fed8d = 0xc4;
    *(uint8_t*)0x7fff001fed8c = 0x24;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0x25;
    *(uint64_t*)0x7fff001fed88 = v3167;

    // 0x180a18eb2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t301;
    *(uint8_t*)0x7fff001fedfe = t302;
    *(uint8_t*)0x7fff001fedfd = t303;
    *(uint8_t*)0x7fff001fedfc = t304;
    *(uint8_t*)0x7fff001fedfb = t305;
    *(uint8_t*)0x7fff001fedfa = t306;
    *(uint8_t*)0x7fff001fedf9 = t307;
    *(uint64_t*)0x7fff001fedf8 = v3180;

    // 0x180a18eba: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t308;
    *(uint8_t*)0x7fff001fee0e = t309;
    *(uint8_t*)0x7fff001fee0d = t310;
    *(uint8_t*)0x7fff001fee0c = t311;
    *(uint8_t*)0x7fff001fee0b = t312;
    *(uint8_t*)0x7fff001fee0a = t313;
    *(uint8_t*)0x7fff001fee09 = t314;
    *(uint64_t*)0x7fff001fee08 = v3193;

    // 0x180a18ec6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t315;
    *(uint8_t*)0x7fff001fed6e = t316;
    *(uint8_t*)0x7fff001fed6d = t317;
    *(uint8_t*)0x7fff001fed6c = t318;
    *(uint8_t*)0x7fff001fed6b = t319;
    *(uint8_t*)0x7fff001fed6a = t320;
    *(uint8_t*)0x7fff001fed69 = t321;
    *(uint64_t*)0x7fff001fed68 = v3208;

    // 0x180a18ed4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t322;
    *(uint8_t*)0x7fff001fed56 = t323;
    *(uint8_t*)0x7fff001fed55 = t324;
    *(uint8_t*)0x7fff001fed54 = t325;
    *(uint8_t*)0x7fff001fed53 = t326;
    *(uint8_t*)0x7fff001fed52 = t327;
    *(uint8_t*)0x7fff001fed51 = t328;
    *(uint64_t*)0x7fff001fed50 = v3221;

    // 0x180a18ee2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t329;
    *(uint8_t*)0x7fff001fedd6 = t330;
    *(uint8_t*)0x7fff001fedd5 = t331;
    *(uint8_t*)0x7fff001fedd4 = t332;
    *(uint8_t*)0x7fff001fedd3 = t333;
    *(uint8_t*)0x7fff001fedd2 = t334;
    *(uint8_t*)0x7fff001fedd1 = t335;
    *(uint64_t*)0x7fff001fedd0 = v3234;

    // 0x180a18eed: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3247;

    // 0x180a18efb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t336;
    *(uint8_t*)0x7fff001fed66 = t337;
    *(uint8_t*)0x7fff001fed65 = t338;
    *(uint8_t*)0x7fff001fed64 = t339;
    *(uint8_t*)0x7fff001fed63 = t340;
    *(uint8_t*)0x7fff001fed62 = t341;
    *(uint8_t*)0x7fff001fed61 = t342;
    *(uint64_t*)0x7fff001fed60 = v3260;

    // 0x180a18f09: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t343;
    *(uint8_t*)0x7fff001fed76 = t344;
    *(uint8_t*)0x7fff001fed75 = t345;
    *(uint8_t*)0x7fff001fed74 = t346;
    *(uint8_t*)0x7fff001fed73 = t347;
    *(uint8_t*)0x7fff001fed72 = t348;
    *(uint8_t*)0x7fff001fed71 = t349;
    *(uint64_t*)0x7fff001fed70 = v3273;

    // 0x180a18f17: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3286;

    // 0x180a18f25: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t350;
    *(uint8_t*)0x7fff001fed46 = t351;
    *(uint8_t*)0x7fff001fed45 = t352;
    *(uint8_t*)0x7fff001fed44 = t353;
    *(uint8_t*)0x7fff001fed43 = t354;
    *(uint8_t*)0x7fff001fed42 = t355;
    *(uint8_t*)0x7fff001fed41 = t356;
    *(uint64_t*)0x7fff001fed40 = v3299;

    // 0x180a18f30: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3312;

    // 0x180a18f55: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t357;
    *(uint8_t*)0x7fff001fedde = t358;
    *(uint8_t*)0x7fff001feddd = t359;
    *(uint8_t*)0x7fff001feddc = t360;
    *(uint8_t*)0x7fff001feddb = t361;
    *(uint8_t*)0x7fff001fedda = t362;
    *(uint8_t*)0x7fff001fedd9 = t363;
    *(uint64_t*)0x7fff001fedd8 = v3009;

    // 0x180a18f79: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3403;

    // 0x180a18fad: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x8033571f;

    // 0x180a18fcb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a18fed: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3572;

    // 0x180a18fff: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3602;

    // 0x180a1900a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v3450;

    // 0x180a19014: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x80335727;

    // 0x180a1902b: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a1904d: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x180a19058: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3740;

    // 0x180a1905c: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180a1906d: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x803458ef;

    // 0x180a1907e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x180a19093: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180a19186: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4114;

    // 0x180a1918d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v4129;

    // 0x180a191df: cmp r10, rax
    *(bytes<0>*)<sym> = t371;

    // 0x180a191ea: and eax, edx
    *(bytes<0>*)<sym> = t372;

    // 0x180a191ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t373;
    *(uint8_t*)0x7fff001fedb6 = t374;
    *(uint8_t*)0x7fff001fedb5 = t375;
    *(uint8_t*)0x7fff001fedb4 = t376;
    *(uint8_t*)0x7fff001fedb3 = t377;
    *(uint8_t*)0x7fff001fedb2 = t378;
    *(uint8_t*)0x7fff001fedb1 = t379;
    *(uint64_t*)0x7fff001fedb0 = v4246;

    // 0x180a192e8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4535;

    // 0x180a19308: and eax, r11d
    *(bytes<0>*)<sym> = t380;

    // 0x180a1930e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t381;
    *(uint8_t*)0x7fff001fedae = t382;
    *(uint8_t*)0x7fff001fedad = t383;
    *(uint8_t*)0x7fff001fedac = t384;
    *(uint8_t*)0x7fff001fedab = t385;
    *(uint8_t*)0x7fff001fedaa = t386;
    *(uint8_t*)0x7fff001feda9 = t387;
    *(uint64_t*)0x7fff001feda8 = v4579;

    // 0x180a19367: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbf1c4e9e660b7deb;

    // 0x180a1936d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4704;

    // 0x180a1937e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbf1c4e9e660b7dec;

    // 0x180a19443: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x7b;

    // 0x180a1949a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6f7d3e65279305fc;

    // 0x180a194a9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5050;

    // 0x180a194b9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5067;

    // 0x180a194c5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5082;

    // 0x180a19502: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0xe0;
    *(uint8_t*)0x7fff001fedf6 = 0xce;
    *(uint8_t*)0x7fff001fedf5 = 0x3a;
    *(uint8_t*)0x7fff001fedf4 = 0x5;
    *(uint8_t*)0x7fff001fedf3 = 0xb;
    *(uint8_t*)0x7fff001fedf2 = 0x77;
    *(uint8_t*)0x7fff001fedf1 = 0x6e;
    *(uint64_t*)0x7fff001fedf0 = v5157;

    // 0x180a1953c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5139;

    // 0x180a1954a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v5262;

    // 0x180a19569: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5299;

    // 0x180a1958b: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t395;
    *(uint8_t*)0x7fff001fedde = t396;
    *(uint8_t*)0x7fff001feddd = t397;
    *(uint8_t*)0x7fff001feddc = t398;
    *(uint8_t*)0x7fff001feddb = t399;
    *(uint8_t*)0x7fff001fedda = t400;
    *(uint8_t*)0x7fff001fedd9 = t401;
    *(uint64_t*)0x7fff001fedd8 = v5353;

    // 0x180a195a0: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v5270;

    // 0x180a195a3: mov qword ptr [r11 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t409;
    *(uint8_t*)0x7fff001fee7e = t410;
    *(uint8_t*)0x7fff001fee7d = t411;
    *(uint8_t*)0x7fff001fee7c = t412;
    *(uint8_t*)0x7fff001fee7b = t413;
    *(uint8_t*)0x7fff001fee7a = t414;
    *(uint8_t*)0x7fff001fee79 = t415;
    *(uint64_t*)0x7fff001fee78 = v5382;

    // 0x180a195e8: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4947;

    // 0x180a19610: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v5522;

    // 0x180a1966e: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t423;
    *(uint8_t*)0x7fff001feebe = t424;
    *(uint8_t*)0x7fff001feebd = t425;
    *(uint8_t*)0x7fff001feebc = t426;
    *(uint8_t*)0x7fff001feebb = t427;
    *(uint8_t*)0x7fff001feeba = t428;
    *(uint8_t*)0x7fff001feeb9 = t429;
    *(uint64_t*)0x7fff001feeb8 = v5677;

    // 0x180a1968d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t430;
    *(uint8_t*)0x7fff001fee26 = t431;
    *(uint8_t*)0x7fff001fee25 = t432;
    *(uint8_t*)0x7fff001fee24 = t433;
    *(uint8_t*)0x7fff001fee23 = t434;
    *(uint8_t*)0x7fff001fee22 = t435;
    *(uint8_t*)0x7fff001fee21 = t436;
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x180a1969c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t437;
    *(uint8_t*)0x7fff001fedfe = t438;
    *(uint8_t*)0x7fff001fedfd = t439;
    *(uint8_t*)0x7fff001fedfc = t440;
    *(uint8_t*)0x7fff001fedfb = t441;
    *(uint8_t*)0x7fff001fedfa = t442;
    *(uint8_t*)0x7fff001fedf9 = t443;
    *(uint64_t*)0x7fff001fedf8 = v5745;

    // 0x180a196e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v5838;

    // 0x180a197a3: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v6051;

    // 0x180a197b5: mov qword ptr [r10 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t458;
    *(uint8_t*)0x7fff001feee6 = t459;
    *(uint8_t*)0x7fff001feee5 = t460;
    *(uint8_t*)0x7fff001feee4 = t461;
    *(uint8_t*)0x7fff001feee3 = t462;
    *(uint8_t*)0x7fff001feee2 = t463;
    *(uint8_t*)0x7fff001feee1 = t464;
    *(uint64_t*)0x7fff001feee0 = v6076;

    // 0x180a197d9: mov qword ptr [r10 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t465;
    *(uint8_t*)0x7fff001fef06 = t466;
    *(uint8_t*)0x7fff001fef05 = t467;
    *(uint8_t*)0x7fff001fef04 = t468;
    *(uint8_t*)0x7fff001fef03 = t469;
    *(uint8_t*)0x7fff001fef02 = t470;
    *(uint8_t*)0x7fff001fef01 = t471;
    *(uint64_t*)0x7fff001fef00 = v6105;

    // 0x180a197ef: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t472;
    *(uint8_t*)0x7fff001fef36 = t473;
    *(uint8_t*)0x7fff001fef35 = t474;
    *(uint8_t*)0x7fff001fef34 = t475;
    *(uint8_t*)0x7fff001fef33 = t476;
    *(uint8_t*)0x7fff001fef32 = t477;
    *(uint8_t*)0x7fff001fef31 = t478;
    *(uint64_t*)0x7fff001fef30 = v6136;

    // 0x180a19810: mov qword ptr [r10 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6173;

    // 0x180a1981b: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
    *(uint64_t*)0x7fff001fef60 = v6192;

    // 0x180a19837: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6221;

    // 0x180a19859: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v6260;

    // 0x1803be112: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1803be117;

    // 0x1803be11f: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1803be124;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t493;
    *(uint8_t*)0x7fff001feff6 = t494;
    *(uint8_t*)0x7fff001feff5 = t495;
    *(uint8_t*)0x7fff001feff4 = t496;
    *(uint8_t*)0x7fff001feff3 = t497;
    *(uint8_t*)0x7fff001feff2 = t498;
    *(uint8_t*)0x7fff001feff1 = t499;
    *(uint64_t*)0x7fff001feff0 = v6391;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t500;
    *(uint8_t*)0x7fff001fefee = t501;
    *(uint8_t*)0x7fff001fefed = t502;
    *(uint8_t*)0x7fff001fefec = t503;
    *(uint8_t*)0x7fff001fefeb = t504;
    *(uint8_t*)0x7fff001fefea = t505;
    *(uint8_t*)0x7fff001fefe9 = t506;
    *(uint64_t*)0x7fff001fefe8 = v6407;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t507;
    *(uint8_t*)0x7fff001fefe6 = t508;
    *(uint8_t*)0x7fff001fefe5 = t509;
    *(uint8_t*)0x7fff001fefe4 = t510;
    *(uint8_t*)0x7fff001fefe3 = t511;
    *(uint8_t*)0x7fff001fefe2 = t512;
    *(uint8_t*)0x7fff001fefe1 = t513;
    *(uint64_t*)0x7fff001fefe0 = v6365;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v6421;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t521;
    *(uint8_t*)0x7fff001fefd6 = t522;
    *(uint8_t*)0x7fff001fefd5 = t523;
    *(uint8_t*)0x7fff001fefd4 = t524;
    *(uint8_t*)0x7fff001fefd3 = t525;
    *(uint8_t*)0x7fff001fefd2 = t526;
    *(uint8_t*)0x7fff001fefd1 = t527;
    *(uint64_t*)0x7fff001fefd0 = v6399;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8292ba29dc4fdf69: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8292ba29dc4fdf6b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;
```
