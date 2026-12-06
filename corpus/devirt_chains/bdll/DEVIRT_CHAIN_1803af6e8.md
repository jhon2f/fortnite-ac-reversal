# Devirtualized pseudocode — chain bdll_1803af6e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af6e8` |
| seed | `0x5396f30d586a34bc` |
| insns_emulated | `3542` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x822b0baabeb38030` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1002 |
| raw mem_writes | 6001 |
| stmts after lifting | 2279 |
| constant-only writes before fold | 1110 |
| constant-only writes after fold  | 1110 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 581 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x3197eb0298b75d9f
   rcx = 0x3197eb0298b75d9f
   rdx = 0x3000000002000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x822b0baabeb38032
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2822 >> 0x18)
    t6 = zext<?>(v2855)
    t7 = zext<?>(v2858)
    t8 = zext<?>(v2874)
    t9 = zext<?>(v2877)
   t10 = zext<?>(v2888)
   t11 = (v2878 << 0x18)
   t12 = (v2813 | v2896)
   t13 = (v2824 >> 0x30)
   t14 = zext<?>(v2936)
   t15 = concat(extract<63:16>(v2937), (extract<15:0>(v2910) + zext<?>(v2930)))
   t16 = zext<?>(v2948)
   t17 = (v2949 << 0x30)
   t18 = (v2903 & v2958)
   t19 = (v2960 | v2951)
   t20 = (v3034 - v2967)
   t21 = (v3046 + v2247)
   t22 = (v3284 + v3341)
   t23 = zext<?>(v3722)
   t24 = zext<?>(v3725)
   t25 = concat(0x0, ((v3742 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3752)
   t27 = (v3761 << 0x18)
   t28 = (v3726 | v3763)
   t29 = concat(0x0, ((v3789 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3793)
   t31 = zext<?>(v3801)
   t32 = (v3770 & v3810)
   t33 = (v3802 << 0x30)
   t34 = (v3812 | v3819)
   t35 = (v3833 - v3826)
   t36 = zext<?>(v3860)
   t37 = zext<?>(v3881)
   t38 = zext<?>(v3886)
   t39 = zext<?>(v3894)
   t40 = zext<?>(v3902)
   t41 = zext<?>(v3912)
   t42 = zext<?>(v3931)
   t43 = zext<?>(v3992)
   t44 = zext<?>(v4016)
   t45 = zext<?>(v4024)
   t46 = zext<?>(v4032)
   t47 = zext<?>(v4042)
   t48 = zext<?>(v4045)
   t49 = concat(extract<63:8>(v4040), 0x0)
   t50 = concat(0x0, extract<7:0>(v4045))
   t51 = zext<?>(v4191)
   t52 = zext<?>(v4200)
   t53 = zext<?>(v4203)
   t54 = zext<?>(v4211)
   t55 = (v4390 * v3258)
   t56 = zext<?>(v4443)
   t57 = zext<?>(v4446)
   t58 = zext<?>(v4454)
   t59 = zext<?>(v4457)
   t60 = (v4474 >> 0x15)
   t61 = zext<?>(v4483)
   t62 = zext<?>(v4486)
   t63 = zext<?>(v4519)
   t64 = (v4520 << 0x15)
   t65 = (v4458 | v4530)
   t66 = zext<?>(v4546)
   t67 = (v4563 >> 0x2a)
   t68 = zext<?>(v4572)
   t69 = zext<?>(v4575)
   t70 = zext<?>(v4640)
   t71 = (v4641 << 0x2a)
   t72 = (v4537 & v4658)
   t73 = (v4660 | v4651)
   t74 = (v4437 >> 0x3f)
   t75 = zext<?>(v4688)
   t76 = zext<?>(v4698)
   t77 = concat(0x0, extract<7:0>(v4681))
   t78 = zext<?>(v4761)
   t79 = (v4762 << 0x3f)
   t80 = ((extract<0:0>((v4667 >> 0x3f)) == 0) ? v4667 : (v4667 & (v4667 - 0x8000000000000000)))
   t81 = (v4772 | v4764)
   t82 = (v4783 ^ v4781)
   t83 = (v4785 * v4781)
   t84 = (v4796 >> 0x3c)
   t85 = (v4805 >> 0x20)
   t86 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t87 = (v4823 ^ v4821)
   t88 = (v4825 * v4821)
   t89 = (v4836 >> 0x3c)
   t90 = (v4845 >> 0x20)
   t91 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t92 = (v4814 ^ v4792)
   t93 = (v4861 * v4781)
   t94 = (v4854 ^ v4832)
   t95 = (v4872 * v4821)
   t96 = (v4868 ^ v4879)
   t97 = (v4890 ^ v4883)
   t98 = (v4901 ^ v4899)
   t99 = (v4914 * v4899)
  t100 = (v4925 >> 0x3c)
  t101 = (v4934 >> 0x20)
  t102 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
  t103 = (v4943 ^ v4921)
  t104 = (v4950 * v4899)
  t105 = (v4957 ^ v4879)
  t106 = (v4968 ^ v4961)
  t107 = (v4970 | v4892)
  t108 = concat(0x0, ((v4989 == 1) ? 0x1 : 0x0))
  t109 = (v4774 ^ v4993)
  t110 = (v4995 * v4993)
  t111 = (v5006 >> 0x3c)
  t112 = (v5015 >> 0x20)
  t113 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
  t114 = (v5024 ^ v5002)
  t115 = (v5031 * v4993)
  t116 = (v5038 ^ v4879)
  t117 = concat(0x0, ((v5057 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5063)
  t119 = (v5092 * v5064)
  t120 = (v5106 + v5094)
  t121 = (v5130 + v5138)
  t122 = (v5235 ^ v5231)
  t123 = (v5237 * v5231)
  t124 = (v5248 >> 0x3c)
  t125 = (v5257 >> 0x20)
  t126 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t127 = (v5275 ^ v5273)
  t128 = (v5279 * v5273)
  t129 = (v5290 >> 0x3c)
  t130 = (v5299 >> 0x20)
  t131 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
  t132 = (v5266 ^ v5244)
  t133 = (v5315 * v5231)
  t134 = (v5308 ^ v5286)
  t135 = (v5326 * v5273)
  t136 = (v5339 ^ v5337)
  t137 = (v5341 * v5337)
  t138 = (v5352 >> 0x3c)
  t139 = (v5361 >> 0x20)
  t140 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
  t141 = (v5370 ^ v5348)
  t142 = (v5377 * v5337)
  t143 = (v5384 ^ v5333)
  t144 = (v5397 ^ v5395)
  t145 = (v5399 * v5395)
  t146 = (v5410 >> 0x3c)
  t147 = (v5419 >> 0x20)
  t148 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t149 = (v5435 ^ v5388)
  t150 = (v5428 ^ v5406)
  t151 = (v5444 * v5395)
  t152 = (v5451 ^ v5333)
  t153 = (v5462 ^ v5455)
  t154 = (v5322 ^ v5333)
  t155 = (v5489 + v5471)
  t156 = (v5464 | v5437)
  t157 = concat(0x0, ((v5511 == 1) ? 0x1 : 0x0))
  t158 = (v5517 ^ v5515)
  t159 = (v5519 * v5515)
  t160 = (v5530 >> 0x3c)
  t161 = (v5539 >> 0x20)
  t162 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
  t163 = (v5548 ^ v5526)
  t164 = (v5555 * v5515)
  t165 = (v5562 ^ v5333)
  t166 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v5587)
  t168 = (v5610 ^ v5608)
  t169 = (v5612 * v5608)
  t170 = (v5623 >> 0x3c)
  t171 = (v5632 >> 0x20)
  t172 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t173 = (v5277 ^ v5648)
  t174 = (v5652 * v5648)
  t175 = (v5663 >> 0x3c)
  t176 = (v5672 >> 0x20)
  t177 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t178 = (v5641 ^ v5619)
  t179 = (v5688 * v5608)
  t180 = (v5681 ^ v5659)
  t181 = (v5699 * v5648)
  t182 = (v5695 ^ v5706)
  t183 = (v5717 ^ v5710)
  t184 = (v5728 ^ v5726)
  t185 = (v5730 * v5726)
  t186 = (v5741 >> 0x3c)
  t187 = (v5750 >> 0x20)
  t188 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
  t189 = (v5759 ^ v5737)
  t190 = (v5766 * v5726)
  t191 = (v5773 ^ v5706)
  t192 = (v5784 ^ v5777)
  t193 = (v5795 ^ v5793)
  t194 = (v5797 * v5793)
  t195 = (v5808 >> 0x3c)
  t196 = (v5817 >> 0x20)
  t197 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
  t198 = (v5786 | v5719)
  t199 = (v5826 ^ v5804)
  t200 = (v5840 * v5793)
  t201 = (v5847 ^ v5706)
  t202 = (v5858 ^ v5851)
  t203 = (v5491 * v5595)
  t204 = (v5893 - v5867)
  t205 = (v5860 | v5833)
  t206 = concat(0x0, ((v5912 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v5918)
  t208 = (v5941 ^ v5939)
  t209 = (v5943 * v5939)
  t210 = (v5954 >> 0x3c)
  t211 = (v5963 >> 0x20)
  t212 = (v5965 >> (zext<64>(extract<7:0>(v5956)) & 0x3f))
  t213 = (v5972 ^ v5950)
  t214 = (v5979 * v5939)
  t215 = (v5986 ^ v5706)
  t216 = (v5903 + v5867)
  t217 = (v5990 - v5997)
  t218 = (v6013 + v6005)
  t219 = (v6015 * v5926)
  t220 = (v6023 + v5997)
  t221 = (v6037 ^ v6035)
  t222 = (v6039 * v6035)
  t223 = (v6050 >> 0x3c)
  t224 = (v6059 >> 0x20)
  t225 = (v6061 >> (zext<64>(extract<7:0>(v6052)) & 0x3f))
  t226 = (v6068 ^ v6046)
  t227 = (v6075 * v6035)
  t228 = (v6082 ^ v4879)
  t229 = (v6104 - v6027)
  t230 = (v6086 - v6027)
  t231 = (v6131 - v6116)
  t232 = (v6149 ^ v6147)
  t233 = (v6151 * v6147)
  t234 = (v6162 >> 0x3c)
  t235 = (v6171 >> 0x20)
  t236 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
  t237 = (v6187 + v6139)
  t238 = (v6180 ^ v6158)
  t239 = (v6197 * v6147)
  t240 = (v6210 ^ v6208)
  t241 = (v6212 * v6208)
  t242 = (v6223 >> 0x3c)
  t243 = (v6232 >> 0x20)
  t244 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t245 = (v6241 ^ v6219)
  t246 = (v6248 * v6208)
  t247 = (v6204 ^ v6255)
  t248 = (v6266 ^ v6259)
  t249 = (v6277 ^ v6275)
  t250 = (v6279 * v6275)
  t251 = (v6290 >> 0x3c)
  t252 = (v6299 >> 0x20)
  t253 = (v6301 >> (zext<64>(extract<7:0>(v6292)) & 0x3f))
  t254 = (v6308 ^ v6286)
  t255 = (v6315 * v6275)
  t256 = (v6322 ^ v6255)
  t257 = (v6335 ^ v6333)
  t258 = (v6337 * v6333)
  t259 = (v6348 >> 0x3c)
  t260 = (v6357 >> 0x20)
  t261 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t262 = (v6373 ^ v6326)
  t263 = (v6375 | v6268)
  t264 = (v6366 ^ v6344)
  t265 = (v6389 * v6333)
  t266 = (v6396 ^ v6255)
  t267 = (v6407 ^ v6400)
  t268 = (v6409 | v6382)
  t269 = concat(0x0, ((v6421 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v6427)
  t271 = zext<?>(v6435)
  t272 = (v6027 + v3128)
  t273 = (v6456 + v6116)
  t274 = (v6472 + v6464)
  t275 = (v6189 * v6443)
  t276 = (v6474 + v6482)
  t277 = (v6535 ^ v3258)
  t278 = (v6557 - v6550)
  t279 = (v6567 * v5588)
  t280 = (v6550 + v6569)
  t281 = (v6543 - v6573)
  t282 = (v6573 + v6589)
  t283 = (v6589 + v6569)
  t284 = (v6559 - v6601)
  t285 = (v6609 * v5919)
  t286 = (v6617 + v6593)
  t287 = (v6629 - v6621)
  t288 = (v6621 + v7180)
  t289 = -(v6621)
  t290 = (v7184 - v7180)
  t291 = (v7192 + v7201)
  t292 = (v7234 * v7242)
  t293 = (v7244 + v7182)
  t294 = (v7282 * v7284)
  t295 = (v7286 + v7290)
  t296 = (v7292 * v7300)
  t297 = (v7306 + v7302)
  t298 = (v7335 + v7316)
  t299 = (v7316 - v7308)
  t300 = (v7364 + v7356)
  t301 = (v7395 + v7290)
  t302 = (v7397 - v7302)
  t303 = (v7425 - v7302)
  t304 = (v7409 - v7302)
  t305 = (v7417 - v7445)
  t306 = (v7427 - v7445)
  t307 = (v7435 - v7445)
  t308 = (v7445 + v7308)
  t309 = (v7449 * v7481)
  t310 = (v7457 - v7483)
  t311 = (v7465 - v7483)
  t312 = (v7473 + v7483)
  t313 = (v7495 - v7513)
  t314 = (v7503 + v7513)
  t315 = (v7533 + v7525)
  t316 = (v7517 * v7242)
  t317 = (v7535 + v7543)
  t318 = (v7619 * v7300)
  t319 = (v7625 + v7621)
  t320 = (v7621 - v7637)
  t321 = (v7660 + v7652)
  t322 = (v7662 * v7481)
  t323 = (v7652 - v7670)
  t324 = (v7682 + v7674)
  t325 = (v7674 - v7692)
  t326 = (v7722 + v7714)
  t327 = (v7724 * v7242)
  t328 = (v7743 | v7481)
  t329 = (v7698 | v7745)
  t330 = (v7759 * v7752)
  t331 = (v7765 + v7761)
  t332 = (v7790 - v7792)
  t333 = (v7855 * v7752)
  t334 = (v7752 | v7814)
  t335 = (v7861 * v7794)
  t336 = (v7868 + v7792)
  t337 = (v7732 * v7893)
  t338 = (v7915 + v7901)
  t339 = (v7942 + (v3245 - v7316))
  t340 = (v7952 | v7745)
  t341 = (v7954 * v7944)
  t342 = (v7965 + v7961)
  t343 = (v8017 + v7857)
  t344 = (v8044 + v5471)
  t345 = (v8071 * v5588)
  t346 = (v8073 + v3141)
  t347 = (v8077 + v7637)
  t348 = (v8085 + v7670)
  t349 = (v8093 + v7692)
  t350 = (v8101 + v7739)
  t351 = (v8109 + v6486)
  t352 = (v8125 + v8117)
  t353 = (v8277 * v8275)
  t354 = (v8283 >> 0x20)
  t355 = (v8292 >> 0x3c)
  t356 = (v8285 >> (zext<64>(extract<7:0>(v8294)) & 0x3f))
  t357 = (v8279 ^ v8301)
  t358 = (v8316 * v8275)
  t359 = (v8323 ^ v8273)
  t360 = (v8340 * v8327)
  t361 = (v8346 ^ v8342)
  t362 = (v8336 * v8327)
  t363 = (v8273 ^ v8334)
  t364 = (v8368 ^ v8364)
  t365 = (v8338 * v8327)
  t366 = (v8386 - v8382)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2247)
  t424 = extract<55:48>(v2247)
  t425 = extract<47:40>(v2247)
  t426 = extract<39:32>(v2247)
  t427 = extract<31:24>(v2247)
  t428 = extract<23:16>(v2247)
  t429 = extract<15:8>(v2247)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<31:0>(v2792)
  t452 = (v2798 & 0xffffff)
  t453 = extract<31:0>((0x1c + v2792))
  t454 = (v2809 & 0xffffff)
  t455 = extract<63:56>(v2792)
  t456 = extract<55:48>(v2792)
  t457 = extract<47:40>(v2792)
  t458 = extract<39:32>(v2792)
  t459 = extract<31:24>(v2792)
  t460 = extract<23:16>(v2792)
  t461 = extract<15:8>(v2792)
  t462 = extract<63:56>(v2837)
  t463 = extract<55:48>(v2837)
  t464 = extract<47:40>(v2837)
  t465 = extract<39:32>(v2837)
  t466 = extract<31:24>(v2837)
  t467 = extract<23:16>(v2837)
  t468 = extract<15:8>(v2837)
  t469 = extract<31:0>(v2837)
  t470 = (v2855 & 0xffffff)
  t471 = (v2812 - v2801)
  t472 = (v2874 + zext<?>(v2868))
  t473 = (v2877 & 0xffffff)
  t474 = extract<63:56>(v2910)
  t475 = extract<55:48>(v2910)
  t476 = extract<47:40>(v2910)
  t477 = extract<39:32>(v2910)
  t478 = extract<31:24>(v2910)
  t479 = extract<23:16>(v2910)
  t480 = extract<15:8>(v2910)
  t481 = (v2888 - v2858)
  t482 = extract<31:0>(v2910)
  t483 = (extract<15:0>(v2910) + zext<?>(v2930))
  t484 = zext<?>(v2947)
  t485 = extract<63:56>(v3075)
  t486 = extract<55:48>(v3075)
  t487 = extract<47:40>(v3075)
  t488 = extract<39:32>(v3075)
  t489 = extract<31:24>(v3075)
  t490 = extract<23:16>(v3075)
  t491 = extract<15:8>(v3075)
  t492 = extract<63:56>(v3094)
  t493 = extract<55:48>(v3094)
  t494 = extract<47:40>(v3094)
  t495 = extract<39:32>(v3094)
  t496 = extract<31:24>(v3094)
  t497 = extract<23:16>(v3094)
  t498 = extract<15:8>(v3094)
  t499 = extract<63:56>(v3154)
  t500 = extract<55:48>(v3154)
  t501 = extract<47:40>(v3154)
  t502 = extract<39:32>(v3154)
  t503 = extract<31:24>(v3154)
  t504 = extract<23:16>(v3154)
  t505 = extract<15:8>(v3154)
  t506 = extract<63:56>(v3167)
  t507 = extract<55:48>(v3167)
  t508 = extract<47:40>(v3167)
  t509 = extract<39:32>(v3167)
  t510 = extract<31:24>(v3167)
  t511 = extract<23:16>(v3167)
  t512 = extract<15:8>(v3167)
  t513 = extract<63:56>(v3193)
  t514 = extract<55:48>(v3193)
  t515 = extract<47:40>(v3193)
  t516 = extract<39:32>(v3193)
  t517 = extract<31:24>(v3193)
  t518 = extract<23:16>(v3193)
  t519 = extract<15:8>(v3193)
  t520 = extract<63:56>(v3219)
  t521 = extract<55:48>(v3219)
  t522 = extract<47:40>(v3219)
  t523 = extract<39:32>(v3219)
  t524 = extract<31:24>(v3219)
  t525 = extract<23:16>(v3219)
  t526 = extract<15:8>(v3219)
  t527 = extract<63:56>(v3245)
  t528 = extract<55:48>(v3245)
  t529 = extract<47:40>(v3245)
  t530 = extract<39:32>(v3245)
  t531 = extract<31:24>(v3245)
  t532 = extract<23:16>(v3245)
  t533 = extract<15:8>(v3245)
  t534 = extract<63:56>(v3258)
  t535 = extract<55:48>(v3258)
  t536 = extract<47:40>(v3258)
  t537 = extract<39:32>(v3258)
  t538 = extract<31:24>(v3258)
  t539 = extract<23:16>(v3258)
  t540 = extract<15:8>(v3258)
  t541 = extract<63:56>(v3360)
  t542 = extract<55:48>(v3360)
  t543 = extract<47:40>(v3360)
  t544 = extract<39:32>(v3360)
  t545 = extract<31:24>(v3360)
  t546 = extract<23:16>(v3360)
  t547 = extract<15:8>(v3360)
  t548 = extract<31:0>((0x20 + v3720))
  t549 = (v3722 & 0xffffff)
  t550 = (v3725 - 0x20)
  t551 = (extract<31:0>(v3750) + extract<31:0>(v3748))
  t552 = (v3752 & 0xffffff)
  t553 = (extract<31:0>(v3791) & extract<31:0>(v3748))
  t554 = (v3793 + extract<31:0>(v2910))
  t555 = extract<31:0>(v3851)
  t556 = (v3881 & 0xfff)
  t557 = (v3860 & 0xfff)
  t558 = (extract<31:0>(v3851) >> 0xc)
  t559 = (v3912 & 0xfff)
  t560 = (0xfff & v3912)
  t561 = (v3912 << 0xc)
  t562 = (v4024 | v3902)
  t563 = extract<31:0>(v4040)
  t564 = (v4042 >> 0x18)
  t565 = (v4032 & 0xffffff)
  t566 = extract<7:0>(v4045)
  t567 = zext<?>(v4199)
  t568 = (v4200 << 0x18)
  t569 = (v4191 | v4203)
  t570 = extract<31:24>(v4211)
  t571 = extract<23:16>(v4211)
  t572 = extract<15:8>(v4211)
  t573 = extract<31:0>(v4437)
  t574 = (v4443 & 0x1fffff)
  t575 = (v4454 & 0x1fffff)
  t576 = extract<31:0>(v4476)
  t577 = (v4483 & 0x1fffff)
  t578 = (v4519 & 0x1fffff)
  t579 = extract<31:0>(v4565)
  t580 = (v4572 & 0x1fffff)
  t581 = extract<31:0>(v4681)
  t582 = (v4640 & 0x1fffff)
  t583 = extract<7:0>(v4681)
  t584 = zext<?>(v4760)
  t585 = extract<63:56>(v4774)
  t586 = extract<55:48>(v4774)
  t587 = extract<47:40>(v4774)
  t588 = extract<39:32>(v4774)
  t589 = extract<31:24>(v4774)
  t590 = extract<23:16>(v4774)
  t591 = extract<15:8>(v4774)
  t592 = (v5042 - v5049)
  t593 = (extract<31:0>(v5061) & extract<31:0>(v4991))
  t594 = extract<63:56>(v5064)
  t595 = extract<55:48>(v5064)
  t596 = extract<47:40>(v5064)
  t597 = extract<39:32>(v5064)
  t598 = extract<31:24>(v5063)
  t599 = extract<23:16>(v5063)
  t600 = extract<15:8>(v5063)
  t601 = extract<63:56>(v5471)
  t602 = extract<55:48>(v5471)
  t603 = extract<47:40>(v5471)
  t604 = extract<39:32>(v5471)
  t605 = extract<31:24>(v5471)
  t606 = extract<23:16>(v5471)
  t607 = extract<15:8>(v5471)
  t608 = (v5566 - v5573)
  t609 = (extract<31:0>(v5585) & extract<31:0>(v5513))
  t610 = extract<63:56>(v5588)
  t611 = extract<55:48>(v5588)
  t612 = extract<47:40>(v5588)
  t613 = extract<39:32>(v5588)
  t614 = extract<31:24>(v5587)
  t615 = extract<23:16>(v5587)
  t616 = extract<15:8>(v5587)
  t617 = (extract<31:0>(v5916) & 0x1)
  t618 = extract<63:56>(v5919)
  t619 = extract<55:48>(v5919)
  t620 = extract<47:40>(v5919)
  t621 = extract<39:32>(v5919)
  t622 = extract<31:24>(v5918)
  t623 = extract<23:16>(v5918)
  t624 = extract<15:8>(v5918)
  t625 = (extract<31:0>(v6425) | v5063)
  t626 = (v6427 & 0x1)
  t627 = extract<63:56>(v6436)
  t628 = extract<55:48>(v6436)
  t629 = extract<47:40>(v6436)
  t630 = extract<39:32>(v6436)
  t631 = extract<31:24>(v6435)
  t632 = extract<23:16>(v6435)
  t633 = extract<15:8>(v6435)
  t634 = extract<63:56>(v6486)
  t635 = extract<55:48>(v6486)
  t636 = extract<47:40>(v6486)
  t637 = extract<39:32>(v6486)
  t638 = extract<31:24>(v6486)
  t639 = extract<23:16>(v6486)
  t640 = extract<15:8>(v6486)
  t641 = extract<63:56>(v6639)
  t642 = extract<55:48>(v6639)
  t643 = extract<47:40>(v6639)
  t644 = extract<39:32>(v6639)
  t645 = extract<31:24>(v6639)
  t646 = extract<23:16>(v6639)
  t647 = extract<15:8>(v6639)
  t648 = extract<63:56>(v7258)
  t649 = extract<55:48>(v7258)
  t650 = extract<47:40>(v7258)
  t651 = extract<39:32>(v7258)
  t652 = extract<31:24>(v7258)
  t653 = extract<23:16>(v7258)
  t654 = extract<15:8>(v7258)
  t655 = extract<63:56>(v7248)
  t656 = extract<55:48>(v7248)
  t657 = extract<47:40>(v7248)
  t658 = extract<39:32>(v7248)
  t659 = extract<31:24>(v7248)
  t660 = extract<23:16>(v7248)
  t661 = extract<15:8>(v7248)
  t662 = extract<63:56>((v3245 - v7316))
  t663 = extract<55:48>((v3245 - v7316))
  t664 = extract<47:40>((v3245 - v7316))
  t665 = extract<39:32>((v3245 - v7316))
  t666 = extract<31:24>((v3245 - v7316))
  t667 = extract<23:16>((v3245 - v7316))
  t668 = extract<15:8>((v3245 - v7316))
  t669 = (v3245 - v7316)
  t670 = extract<63:56>(v7337)
  t671 = extract<55:48>(v7337)
  t672 = extract<47:40>(v7337)
  t673 = extract<39:32>(v7337)
  t674 = extract<31:24>(v7337)
  t675 = extract<23:16>(v7337)
  t676 = extract<15:8>(v7337)
  t677 = extract<63:56>(v7547)
  t678 = extract<55:48>(v7547)
  t679 = extract<47:40>(v7547)
  t680 = extract<39:32>(v7547)
  t681 = extract<31:24>(v7547)
  t682 = extract<23:16>(v7547)
  t683 = extract<15:8>(v7547)
  t684 = extract<63:56>(v7637)
  t685 = extract<55:48>(v7637)
  t686 = extract<47:40>(v7637)
  t687 = extract<39:32>(v7637)
  t688 = extract<31:24>(v7637)
  t689 = extract<23:16>(v7637)
  t690 = extract<15:8>(v7637)
  t691 = extract<63:56>(v7872)
  t692 = extract<55:48>(v7872)
  t693 = extract<47:40>(v7872)
  t694 = extract<39:32>(v7872)
  t695 = extract<31:24>(v7872)
  t696 = extract<23:16>(v7872)
  t697 = extract<15:8>(v7872)
  t698 = extract<63:56>(v7923)
  t699 = extract<55:48>(v7923)
  t700 = extract<47:40>(v7923)
  t701 = extract<39:32>(v7923)
  t702 = extract<31:24>(v7923)
  t703 = extract<23:16>(v7923)
  t704 = extract<15:8>(v7923)
  t705 = extract<63:56>(v7967)
  t706 = extract<55:48>(v7967)
  t707 = extract<47:40>(v7967)
  t708 = extract<39:32>(v7967)
  t709 = extract<31:24>(v7967)
  t710 = extract<23:16>(v7967)
  t711 = extract<15:8>(v7967)
  t712 = extract<63:56>(v8052)
  t713 = extract<55:48>(v8052)
  t714 = extract<47:40>(v8052)
  t715 = extract<39:32>(v8052)
  t716 = extract<31:24>(v8052)
  t717 = extract<23:16>(v8052)
  t718 = extract<15:8>(v8052)
  t719 = extract<63:56>(v8205)
  t720 = extract<55:48>(v8205)
  t721 = extract<47:40>(v8205)
  t722 = extract<39:32>(v8205)
  t723 = extract<31:24>(v8205)
  t724 = extract<23:16>(v8205)
  t725 = extract<15:8>(v8205)
  t726 = extract<63:56>(v8163)
  t727 = extract<55:48>(v8163)
  t728 = extract<47:40>(v8163)
  t729 = extract<39:32>(v8163)
  t730 = extract<31:24>(v8163)
  t731 = extract<23:16>(v8163)
  t732 = extract<15:8>(v8163)
  t733 = (v8179 - v8348)
  t734 = extract<7:0>(v8375)
  t735 = (0x2 * extract<7:0>(v8375))
  t736 = (0x3 * extract<7:0>(v8375))
  t737 = (0x4 * extract<7:0>(v8375))
  t738 = (0x5 * extract<7:0>(v8375))
  t739 = (0x6 * extract<7:0>(v8375))
  t740 = (0x7 * extract<7:0>(v8375))
  t741 = (0x8 * extract<7:0>(v8375))
  t742 = (0x9 * extract<7:0>(v8375))
  t743 = (0xa * extract<7:0>(v8375))
  t744 = (0xb * extract<7:0>(v8375))
  t745 = (0xc * extract<7:0>(v8375))
  t746 = (0xd * extract<7:0>(v8375))
  t747 = (0xe * extract<7:0>(v8375))
  t748 = (0xf * extract<7:0>(v8375))
  t749 = (0x10 * extract<7:0>(v8375))
  t750 = (0x11 * extract<7:0>(v8375))
  t751 = (0x12 * extract<7:0>(v8375))
  t752 = (0x13 * extract<7:0>(v8375))
  t753 = (0x14 * extract<7:0>(v8375))
  t754 = (0x15 * extract<7:0>(v8375))
  t755 = (0x16 * extract<7:0>(v8375))
  t756 = (0x17 * extract<7:0>(v8375))
  t757 = (0x18 * extract<7:0>(v8375))
  t758 = (0x19 * extract<7:0>(v8375))
  t759 = (0x1a * extract<7:0>(v8375))
  t760 = (0x1b * extract<7:0>(v8375))
  t761 = (0x1c * extract<7:0>(v8375))
  t762 = (0x1d * extract<7:0>(v8375))
  t763 = (0x1e * extract<7:0>(v8375))
  t764 = (0x1f * extract<7:0>(v8375))
  t765 = (0x20 * extract<7:0>(v8375))
  t766 = (0x21 * extract<7:0>(v8375))
  t767 = (0x22 * extract<7:0>(v8375))
  t768 = (0x23 * extract<7:0>(v8375))
  t769 = (0x24 * extract<7:0>(v8375))
  t770 = (0x25 * extract<7:0>(v8375))
  t771 = (0x26 * extract<7:0>(v8375))
  t772 = (0x27 * extract<7:0>(v8375))
  t773 = (0x28 * extract<7:0>(v8375))
  t774 = (0x29 * extract<7:0>(v8375))
  t775 = (0x2a * extract<7:0>(v8375))
  t776 = (0x2b * extract<7:0>(v8375))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b56672: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e8bad6: mov rbp, rsp
    rbp = v2770;

    // 0x180e8bae0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e8bae5: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180e8baf2: mov eax, ecx
    rax = t1;

    // 0x180e8baf4: and eax, ebx
    rax = t2;

    // 0x180e8baf6: lea r9d, [rcx + 0x1c]
    r9 = t3;

    // 0x180e8bafa: and r9d, ebx
    r9 = t4;

    // 0x180e8bafd: mov rsi, r12
    rsi = v2673;

    // 0x180e8bb00: mov rdx, rcx
    rdx = v2792;

    // 0x180e8bb03: mov rdi, rcx
    rdi = v2792;

    // 0x180e8bb0a: shr rdx, 0x18
    rdx = t5;

    // 0x180e8bb12: mov ecx, edx
    rcx = t6;

    // 0x180e8bb14: and ecx, ebx
    rcx = t7;

    // 0x180e8bb19: mov eax, edx
    rax = t8;

    // 0x180e8bb1b: adc eax, 0
    rax = t9;

    // 0x180e8bb1e: mov edx, eax
    rdx = t9;

    // 0x180e8bb20: and edx, ebx
    rdx = t10;

    // 0x180e8bb22: shl rax, 0x18
    rax = t11;

    // 0x180e8bb26: or r9, rax
    r9 = t12;

    // 0x180e8bb29: shr rdi, 0x30
    rdi = t13;

    // 0x180e8bb33: mov eax, edi
    rax = t14;

    // 0x180e8bb35: adc ax, 0
    rax = t15;

    // 0x180e8bb39: movzx eax, ax
    rax = t16;

    // 0x180e8bb3c: shl rax, 0x30
    rax = t17;

    // 0x180e8bb4a: and r9, rcx
    r9 = t18;

    // 0x180e8bb4d: or r9, rax
    r9 = t19;

    // 0x180e8bb83: sub r12, r9
    r12 = t20;

    // 0x180e8bb9e: add rax, qword ptr [rsi + 0xf0]
    rax = t21;

    // 0x180e8bbac: imul r12, rcx
    r12 = v3036;

    // 0x180e8bbb4: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x180e8bbd0: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180e8bbda: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x180e8bbe5: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180e8bbed: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180e8bc09: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x180e8bc14: mov rax, qword ptr [rsi + 0xc0]
    rax = v2398;

    // 0x180e8bc1f: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180e8bc35: mov rax, qword ptr [rsi + 0x120]
    rax = v2058;

    // 0x180e8bc43: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x180e8bc5c: mov r8, qword ptr [rsi + 0xb8]
    r8 = v2054;

    // 0x180e8bc6a: mov r12, rcx
    r12 = v3124;

    // 0x180e8bca4: add r8, rsi
    r8 = t22;

    // 0x180e8bd66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3094;

    // 0x180e8bd6e: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x180e8bd72: lea r9d, [rax + 0x20]
    r9 = t23;

    // 0x180e8bd76: and r9d, edx
    r9 = t24;

    // 0x180e8bd7f: setb al
    rax = t25;

    // 0x180e8bd82: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2837;

    // 0x180e8bd86: add edx, eax
    rdx = t26;

    // 0x180e8bd88: mov rcx, rdx
    rcx = v3753;

    // 0x180e8bd8b: shl rcx, 0x18
    rcx = t27;

    // 0x180e8bd8f: or r9, rcx
    r9 = t28;

    // 0x180e8bd9a: sete cl
    rcx = t29;

    // 0x180e8bd9d: and ecx, eax
    rcx = t30;

    // 0x180e8bd9f: add ecx, dword ptr [rbp - 8]
    rcx = t31;

    // 0x180e8bdac: and r9, rax
    r9 = t32;

    // 0x180e8bdaf: shl rcx, 0x30
    rcx = t33;

    // 0x180e8bdb3: or r9, rcx
    r9 = t34;

    // 0x180e8bdbd: sub r13, r9
    r13 = t35;

    // 0x180e8bdc0: imul r13, qword ptr [rbp - 0x20]
    r13 = v3835;

    // 0x180e8bdcc: mov r15, qword ptr [rbp - 0x68]
    r15 = v3219;

    // 0x180e8bdd3: lea r11d, [rsi + r15]
    r11 = t36;

    // 0x180e8bdd7: mov r8d, r11d
    r8 = t36;

    // 0x180e8bdda: sub r11d, edi
    r11 = t36;

    // 0x180e8bddd: sub r11d, edi
    r11 = t36;

    // 0x180e8bde0: mov r10d, r15d
    r10 = t37;

    // 0x180e8bde8: and r10d, eax
    r10 = t38;

    // 0x180e8bdeb: and r8d, eax
    r8 = t39;

    // 0x180e8bdee: and r11d, eax
    r11 = t40;

    // 0x180e8bdf6: shr r15d, 0xc
    r15 = t41;

    // 0x180e8be01: lea eax, [r14 + r15]
    rax = t41;

    // 0x180e8be05: and r15d, ecx
    r15 = t42;

    // 0x180e8be21: add eax, ebx
    rax = t41;

    // 0x180e8be23: mov r12d, eax
    r12 = t41;

    // 0x180e8be26: and r12d, ecx
    r12 = t43;

    // 0x180e8be29: sub eax, edx
    rax = t41;

    // 0x180e8be2b: sub eax, r10d
    rax = t41;

    // 0x180e8be2e: and ecx, eax
    rcx = t44;

    // 0x180e8be30: shl eax, 0xc
    rax = t45;

    // 0x180e8be33: or eax, r11d
    rax = t46;

    // 0x180e8be36: mov r8, qword ptr [rbp - 0x68]
    r8 = v3219;

    // 0x180e8be3a: mov r11d, r8d
    r11 = t47;

    // 0x180e8be3d: shr r11d, 0x18
    r11 = t48;

    // 0x180e8be4b: seta r8b
    r8 = t49;

    // 0x180e8be67: seta r8b
    r8 = t49;

    // 0x180e8be82: add sil, r11b
    rsi = t50;

    // 0x180e8be85: add sil, bl
    rsi = t50;

    // 0x180e8be88: sub sil, r10b
    rsi = t50;

    // 0x180e8be90: and eax, ecx
    rax = t51;

    // 0x180e8be92: movzx edx, sil
    rdx = t52;

    // 0x180e8be96: shl edx, 0x18
    rdx = t53;

    // 0x180e8be99: or eax, edx
    rax = t54;

    // 0x180e8beac: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x180e8becf: mov rdi, rdx
    rdi = v4275;

    // 0x180e8bee3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3206;

    // 0x180e8bee7: mov rcx, rdx
    rcx = v4299;

    // 0x180e8bf49: imul rax, rdi
    rax = v4323;

    // 0x180e8bf76: imul r9, qword ptr [rbp - 0x20]
    r9 = v4425;

    // 0x180e8bf7b: imul rcx, qword ptr [rbp - 0x40]
    rcx = t55;

    // 0x180e8bf85: mov r8d, ecx
    r8 = t56;

    // 0x180e8bf88: and r8d, esi
    r8 = t57;

    // 0x180e8bf8b: lea edx, [rax + rcx]
    rdx = t58;

    // 0x180e8bf8e: and edx, esi
    rdx = t59;

    // 0x180e8bf90: mov r11, rax
    r11 = v4402;

    // 0x180e8bf97: mov r14, rcx
    r14 = v4437;

    // 0x180e8bf9a: shr r14, 0x15
    r14 = t60;

    // 0x180e8bf9e: mov r10d, r14d
    r10 = t61;

    // 0x180e8bfa1: and r10d, esi
    r10 = t62;

    // 0x180e8bfaf: add r14d, r11d
    r14 = t63;

    // 0x180e8bfb2: mov r13d, r14d
    r13 = t63;

    // 0x180e8bfb5: shl r14, 0x15
    r14 = t64;

    // 0x180e8bfb9: or rdx, r14
    rdx = t65;

    // 0x180e8bfc2: and r13d, r8d
    r13 = t66;

    // 0x180e8bfc5: mov rsi, rax
    rsi = v4402;

    // 0x180e8bfcc: mov r12, rcx
    r12 = v4437;

    // 0x180e8bfcf: shr r12, 0x2a
    r12 = t67;

    // 0x180e8bfd3: mov r14d, r12d
    r14 = t68;

    // 0x180e8bfd6: and r14d, r8d
    r14 = t69;

    // 0x180e8bffd: add r12d, r11d
    r12 = t70;

    // 0x180e8c000: mov esi, r12d
    rsi = t70;

    // 0x180e8c003: shl r12, 0x2a
    r12 = t71;

    // 0x180e8c011: and rdx, r13
    rdx = t72;

    // 0x180e8c014: or rdx, r12
    rdx = t73;

    // 0x180e8c01b: shr rcx, 0x3f
    rcx = t74;

    // 0x180e8c01f: xor ecx, eax
    rcx = t75;

    // 0x180e8c026: and esi, eax
    rsi = t76;

    // 0x180e8c043: xor bl, cl
    rbx = t77;

    // 0x180e8c045: movzx eax, bl
    rax = t78;

    // 0x180e8c048: shl rax, 0x3f
    rax = t79;

    // 0x180e8c04c: btr rdx, 0x3f
    rdx = t80;

    // 0x180e8c051: or rdx, rax
    rdx = t81;

    // 0x180e8c05e: mov r11, rdx
    r11 = v4774;

    // 0x180e8c061: xor r11, r10
    r11 = t82;

    // 0x180e8c064: imul r11, r10
    r11 = t83;

    // 0x180e8c068: mov rcx, r11
    rcx = v4792;

    // 0x180e8c06b: shr rcx, 0x3c
    rcx = t84;

    // 0x180e8c06f: mov r8, r11
    r8 = v4792;

    // 0x180e8c072: shr r8, 0x20
    r8 = t85;

    // 0x180e8c076: shr r8, cl
    r8 = t86;

    // 0x180e8c083: mov rbx, rdx
    rbx = v4774;

    // 0x180e8c086: xor rbx, rax
    rbx = t87;

    // 0x180e8c089: imul rbx, rax
    rbx = t88;

    // 0x180e8c08d: mov rcx, rbx
    rcx = v4832;

    // 0x180e8c090: shr rcx, 0x3c
    rcx = t89;

    // 0x180e8c094: mov rsi, rbx
    rsi = v4832;

    // 0x180e8c097: shr rsi, 0x20
    rsi = t90;

    // 0x180e8c09b: shr rsi, cl
    rsi = t91;

    // 0x180e8c09e: xor r8, r11
    r8 = t92;

    // 0x180e8c0a1: imul r8, r10
    r8 = t93;

    // 0x180e8c0a5: xor rsi, rbx
    rsi = t94;

    // 0x180e8c0a8: imul rsi, rax
    rsi = t95;

    // 0x180e8c0ac: xor r8, rsi
    r8 = t96;

    // 0x180e8c0b9: xor rax, r8
    rax = t97;

    // 0x180e8c0c6: mov r10, rdx
    r10 = v4774;

    // 0x180e8c0cd: xor r10, r8
    r10 = t98;

    // 0x180e8c0d0: imul r10, r8
    r10 = t99;

    // 0x180e8c0d4: mov rcx, r10
    rcx = v4921;

    // 0x180e8c0d7: shr rcx, 0x3c
    rcx = t100;

    // 0x180e8c0db: mov r11, r10
    r11 = v4921;

    // 0x180e8c0de: shr r11, 0x20
    r11 = t101;

    // 0x180e8c0e2: shr r11, cl
    r11 = t102;

    // 0x180e8c0e5: xor r11, r10
    r11 = t103;

    // 0x180e8c0e8: imul r11, r8
    r11 = t104;

    // 0x180e8c0ec: xor r11, rsi
    r11 = t105;

    // 0x180e8c0f9: xor rcx, r11
    rcx = t106;

    // 0x180e8c0fe: or rcx, rax
    rcx = t107;

    // 0x180e8c101: sete bl
    rbx = t108;

    // 0x180e8c10e: xor rdx, rax
    rdx = t109;

    // 0x180e8c111: imul rdx, rax
    rdx = t110;

    // 0x180e8c115: mov rcx, rdx
    rcx = v5002;

    // 0x180e8c118: shr rcx, 0x3c
    rcx = t111;

    // 0x180e8c11c: mov r11, rdx
    r11 = v5002;

    // 0x180e8c11f: shr r11, 0x20
    r11 = t112;

    // 0x180e8c123: shr r11, cl
    r11 = t113;

    // 0x180e8c126: xor r11, rdx
    r11 = t114;

    // 0x180e8c129: imul r11, rax
    r11 = t115;

    // 0x180e8c12d: xor r11, rsi
    r11 = t116;

    // 0x180e8c142: sete al
    rax = t117;

    // 0x180e8c145: and eax, ebx
    rax = t118;

    // 0x180e8c155: mov rcx, qword ptr [rbp - 8]
    rcx = v4360;

    // 0x180e8c159: imul rcx, rax
    rcx = t119;

    // 0x180e8c163: add rdi, rcx
    rdi = t120;

    // 0x180e8c170: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5114;

    // 0x180e8c175: add r15, rdi
    r15 = t121;

    // 0x180e8c194: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x180e8c1b6: mov r14, qword ptr [rbp - 0x20]
    r14 = v3021;

    // 0x180e8c1ba: imul rcx, r14
    rcx = v5196;

    // 0x180e8c1d9: mov r9, qword ptr [rbp - 0x60]
    r9 = v2792;

    // 0x180e8c1dd: mov rdi, r9
    rdi = v5233;

    // 0x180e8c1e0: xor rdi, rax
    rdi = t122;

    // 0x180e8c1e3: imul rdi, rax
    rdi = t123;

    // 0x180e8c1e7: mov rcx, rdi
    rcx = v5244;

    // 0x180e8c1ea: shr rcx, 0x3c
    rcx = t124;

    // 0x180e8c1ee: mov r11, rdi
    r11 = v5244;

    // 0x180e8c1f1: shr r11, 0x20
    r11 = t125;

    // 0x180e8c1f5: shr r11, cl
    r11 = t126;

    // 0x180e8c202: mov r8, r9
    r8 = v5233;

    // 0x180e8c205: mov rbx, r9
    rbx = v5233;

    // 0x180e8c208: xor r8, rdx
    r8 = t127;

    // 0x180e8c20b: imul r8, rdx
    r8 = t128;

    // 0x180e8c20f: mov rcx, r8
    rcx = v5286;

    // 0x180e8c212: shr rcx, 0x3c
    rcx = t129;

    // 0x180e8c216: mov r9, r8
    r9 = v5286;

    // 0x180e8c219: shr r9, 0x20
    r9 = t130;

    // 0x180e8c21d: shr r9, cl
    r9 = t131;

    // 0x180e8c220: xor r11, rdi
    r11 = t132;

    // 0x180e8c223: imul r11, rax
    r11 = t133;

    // 0x180e8c227: xor r9, r8
    r9 = t134;

    // 0x180e8c22a: imul r9, rdx
    r9 = t135;

    // 0x180e8c238: mov rdi, rbx
    rdi = v5277;

    // 0x180e8c23b: xor rdi, rdx
    rdi = t136;

    // 0x180e8c23e: imul rdi, rdx
    rdi = t137;

    // 0x180e8c242: mov rcx, rdi
    rcx = v5348;

    // 0x180e8c245: shr rcx, 0x3c
    rcx = t138;

    // 0x180e8c249: mov rax, rdi
    rax = v5348;

    // 0x180e8c24c: shr rax, 0x20
    rax = t139;

    // 0x180e8c250: shr rax, cl
    rax = t140;

    // 0x180e8c253: xor rax, rdi
    rax = t141;

    // 0x180e8c256: imul rax, rdx
    rax = t142;

    // 0x180e8c25a: xor rax, r9
    rax = t143;

    // 0x180e8c267: mov rdi, rbx
    rdi = v5277;

    // 0x180e8c26a: xor rdi, rdx
    rdi = t144;

    // 0x180e8c26d: imul rdi, rdx
    rdi = t145;

    // 0x180e8c271: mov rcx, rdi
    rcx = v5406;

    // 0x180e8c274: shr rcx, 0x3c
    rcx = t146;

    // 0x180e8c278: mov r8, rdi
    r8 = v5406;

    // 0x180e8c27b: shr r8, 0x20
    r8 = t147;

    // 0x180e8c27f: shr r8, cl
    r8 = t148;

    // 0x180e8c28c: xor rcx, rax
    rcx = t149;

    // 0x180e8c28f: xor r8, rdi
    r8 = t150;

    // 0x180e8c292: imul r8, rdx
    r8 = t151;

    // 0x180e8c296: xor r8, r9
    r8 = t152;

    // 0x180e8c2a3: xor rdx, r8
    rdx = t153;

    // 0x180e8c2a6: xor r11, r9
    r11 = t154;

    // 0x180e8c2ba: add rax, r11
    rax = t155;

    // 0x180e8c2bf: or rdx, rcx
    rdx = t156;

    // 0x180e8c2c2: sete dil
    rdi = t157;

    // 0x180e8c2d0: mov r8, rbx
    r8 = v5277;

    // 0x180e8c2d3: xor r8, rdx
    r8 = t158;

    // 0x180e8c2d6: imul r8, rdx
    r8 = t159;

    // 0x180e8c2da: mov rcx, r8
    rcx = v5526;

    // 0x180e8c2dd: shr rcx, 0x3c
    rcx = t160;

    // 0x180e8c2e1: mov r11, r8
    r11 = v5526;

    // 0x180e8c2e4: shr r11, 0x20
    r11 = t161;

    // 0x180e8c2e8: shr r11, cl
    r11 = t162;

    // 0x180e8c2eb: xor r11, r8
    r11 = t163;

    // 0x180e8c2ee: imul r11, rdx
    r11 = t164;

    // 0x180e8c2f2: xor r11, r9
    r11 = t165;

    // 0x180e8c307: sete cl
    rcx = t166;

    // 0x180e8c30a: and ecx, edi
    rcx = t167;

    // 0x180e8c30c: mov r15, rcx
    r15 = v5588;

    // 0x180e8c31d: mov r11, rbx
    r11 = v5277;

    // 0x180e8c320: xor r11, rdi
    r11 = t168;

    // 0x180e8c323: imul r11, rdi
    r11 = t169;

    // 0x180e8c327: mov rcx, r11
    rcx = v5619;

    // 0x180e8c32a: shr rcx, 0x3c
    rcx = t170;

    // 0x180e8c32e: mov r8, r11
    r8 = v5619;

    // 0x180e8c331: shr r8, 0x20
    r8 = t171;

    // 0x180e8c335: shr r8, cl
    r8 = t172;

    // 0x180e8c342: mov r12, rbx
    r12 = v5277;

    // 0x180e8c345: xor rbx, rdx
    rbx = t173;

    // 0x180e8c348: imul rbx, rdx
    rbx = t174;

    // 0x180e8c34c: mov rcx, rbx
    rcx = v5659;

    // 0x180e8c34f: shr rcx, 0x3c
    rcx = t175;

    // 0x180e8c353: mov r9, rbx
    r9 = v5659;

    // 0x180e8c356: shr r9, 0x20
    r9 = t176;

    // 0x180e8c35a: shr r9, cl
    r9 = t177;

    // 0x180e8c35d: xor r8, r11
    r8 = t178;

    // 0x180e8c360: imul r8, rdi
    r8 = t179;

    // 0x180e8c364: xor r9, rbx
    r9 = t180;

    // 0x180e8c367: imul r9, rdx
    r9 = t181;

    // 0x180e8c36b: xor r8, r9
    r8 = t182;

    // 0x180e8c378: xor rdi, r8
    rdi = t183;

    // 0x180e8c385: mov r8, r12
    r8 = v5650;

    // 0x180e8c388: xor r8, rdx
    r8 = t184;

    // 0x180e8c38b: imul r8, rdx
    r8 = t185;

    // 0x180e8c38f: mov rcx, r8
    rcx = v5737;

    // 0x180e8c392: shr rcx, 0x3c
    rcx = t186;

    // 0x180e8c396: mov r11, r8
    r11 = v5737;

    // 0x180e8c399: shr r11, 0x20
    r11 = t187;

    // 0x180e8c39d: shr r11, cl
    r11 = t188;

    // 0x180e8c3a0: xor r11, r8
    r11 = t189;

    // 0x180e8c3a3: imul r11, rdx
    r11 = t190;

    // 0x180e8c3a7: xor r11, r9
    r11 = t191;

    // 0x180e8c3b4: xor r8, r11
    r8 = t192;

    // 0x180e8c3c1: mov r11, r12
    r11 = v5650;

    // 0x180e8c3c4: xor r11, rdx
    r11 = t193;

    // 0x180e8c3c7: imul r11, rdx
    r11 = t194;

    // 0x180e8c3cb: mov rcx, r11
    rcx = v5804;

    // 0x180e8c3ce: shr rcx, 0x3c
    rcx = t195;

    // 0x180e8c3d2: mov rbx, r11
    rbx = v5804;

    // 0x180e8c3d5: shr rbx, 0x20
    rbx = t196;

    // 0x180e8c3d9: shr rbx, cl
    rbx = t197;

    // 0x180e8c3dc: or r8, rdi
    r8 = t198;

    // 0x180e8c3df: xor rbx, r11
    rbx = t199;

    // 0x180e8c3e2: imul rbx, rdx
    rbx = t200;

    // 0x180e8c3e6: xor rbx, r9
    rbx = t201;

    // 0x180e8c3f3: xor rcx, rbx
    rcx = t202;

    // 0x180e8c3f6: imul rax, r15
    rax = t203;

    // 0x180e8c3fd: mov rdx, r14
    rdx = v5204;

    // 0x180e8c411: sub rdi, rax
    rdi = t204;

    // 0x180e8c414: imul rdi, r10
    rdi = v5895;

    // 0x180e8c418: or rcx, r8
    rcx = t205;

    // 0x180e8c420: sete cl
    rcx = t206;

    // 0x180e8c423: and ecx, edx
    rcx = t207;

    // 0x180e8c425: mov r10, rcx
    r10 = v5919;

    // 0x180e8c439: mov r8, r12
    r8 = v5650;

    // 0x180e8c43c: xor r8, rdx
    r8 = t208;

    // 0x180e8c43f: imul r8, rdx
    r8 = t209;

    // 0x180e8c443: mov rcx, r8
    rcx = v5950;

    // 0x180e8c446: shr rcx, 0x3c
    rcx = t210;

    // 0x180e8c44a: mov r11, r8
    r11 = v5950;

    // 0x180e8c44d: shr r11, 0x20
    r11 = t211;

    // 0x180e8c451: shr r11, cl
    r11 = t212;

    // 0x180e8c454: xor r11, r8
    r11 = t213;

    // 0x180e8c457: imul r11, rdx
    r11 = t214;

    // 0x180e8c45b: xor r11, r9
    r11 = t215;

    // 0x180e8c45e: add rdi, rax
    rdi = t216;

    // 0x180e8c461: sub r11, rdi
    r11 = t217;

    // 0x180e8c46e: add rax, r11
    rax = t218;

    // 0x180e8c471: imul rax, r10
    rax = t219;

    // 0x180e8c475: add rax, rdi
    rax = t220;

    // 0x180e8c482: mov r8, qword ptr [rbp - 0x48]
    r8 = v4774;

    // 0x180e8c486: xor r8, rdx
    r8 = t221;

    // 0x180e8c489: imul r8, rdx
    r8 = t222;

    // 0x180e8c48d: mov rcx, r8
    rcx = v6046;

    // 0x180e8c490: shr rcx, 0x3c
    rcx = t223;

    // 0x180e8c494: mov rdi, r8
    rdi = v6046;

    // 0x180e8c497: shr rdi, 0x20
    rdi = t224;

    // 0x180e8c49b: shr rdi, cl
    rdi = t225;

    // 0x180e8c49e: xor rdi, r8
    rdi = t226;

    // 0x180e8c4a1: imul rdi, rdx
    rdi = t227;

    // 0x180e8c4a5: xor rdi, rsi
    rdi = t228;

    // 0x180e8c4a8: mov r10, qword ptr [rbp - 0x18]
    r10 = v4275;

    // 0x180e8c4bc: sub rdx, rax
    rdx = t229;

    // 0x180e8c4c3: imul rdx, r15
    rdx = v6106;

    // 0x180e8c4cb: sub rdi, rax
    rdi = t230;

    // 0x180e8c4ce: sub rdi, rdx
    rdi = t231;

    // 0x180e8c4db: mov r11, r12
    r11 = v5650;

    // 0x180e8c4de: xor r11, rsi
    r11 = t232;

    // 0x180e8c4e1: imul r11, rsi
    r11 = t233;

    // 0x180e8c4e5: mov rcx, r11
    rcx = v6158;

    // 0x180e8c4e8: shr rcx, 0x3c
    rcx = t234;

    // 0x180e8c4ec: mov r8, r11
    r8 = v6158;

    // 0x180e8c4ef: shr r8, 0x20
    r8 = t235;

    // 0x180e8c4f3: shr r8, cl
    r8 = t236;

    // 0x180e8c500: add r9, rdi
    r9 = t237;

    // 0x180e8c503: xor r8, r11
    r8 = t238;

    // 0x180e8c506: imul r8, rsi
    r8 = t239;

    // 0x180e8c514: mov r11, r12
    r11 = v5650;

    // 0x180e8c517: xor r11, rdi
    r11 = t240;

    // 0x180e8c51a: imul r11, rdi
    r11 = t241;

    // 0x180e8c51e: mov rcx, r11
    rcx = v6219;

    // 0x180e8c521: shr rcx, 0x3c
    rcx = t242;

    // 0x180e8c525: mov rsi, r11
    rsi = v6219;

    // 0x180e8c528: shr rsi, 0x20
    rsi = t243;

    // 0x180e8c52c: shr rsi, cl
    rsi = t244;

    // 0x180e8c52f: xor rsi, r11
    rsi = t245;

    // 0x180e8c532: imul rsi, rdi
    rsi = t246;

    // 0x180e8c536: xor r8, rsi
    r8 = t247;

    // 0x180e8c543: xor rdi, r8
    rdi = t248;

    // 0x180e8c550: mov rbx, r12
    rbx = v5650;

    // 0x180e8c553: xor rbx, r11
    rbx = t249;

    // 0x180e8c556: imul rbx, r11
    rbx = t250;

    // 0x180e8c55a: mov rcx, rbx
    rcx = v6286;

    // 0x180e8c55d: shr rcx, 0x3c
    rcx = t251;

    // 0x180e8c561: mov r8, rbx
    r8 = v6286;

    // 0x180e8c564: shr r8, 0x20
    r8 = t252;

    // 0x180e8c568: shr r8, cl
    r8 = t253;

    // 0x180e8c56b: xor r8, rbx
    r8 = t254;

    // 0x180e8c56e: imul r8, r11
    r8 = t255;

    // 0x180e8c572: xor r8, rsi
    r8 = t256;

    // 0x180e8c57f: mov rbx, r12
    rbx = v5650;

    // 0x180e8c582: xor rbx, r11
    rbx = t257;

    // 0x180e8c585: imul rbx, r11
    rbx = t258;

    // 0x180e8c589: mov rcx, rbx
    rcx = v6344;

    // 0x180e8c58c: shr rcx, 0x3c
    rcx = t259;

    // 0x180e8c590: mov r14, rbx
    r14 = v6344;

    // 0x180e8c593: shr r14, 0x20
    r14 = t260;

    // 0x180e8c597: shr r14, cl
    r14 = t261;

    // 0x180e8c5a4: xor rcx, r8
    rcx = t262;

    // 0x180e8c5a7: or rcx, rdi
    rcx = t263;

    // 0x180e8c5aa: xor r14, rbx
    r14 = t264;

    // 0x180e8c5ad: imul r14, r11
    r14 = t265;

    // 0x180e8c5b1: xor r14, rsi
    r14 = t266;

    // 0x180e8c5be: xor rsi, r14
    rsi = t267;

    // 0x180e8c5c1: or rsi, rcx
    rsi = t268;

    // 0x180e8c5c9: sete cl
    rcx = t269;

    // 0x180e8c5cc: or ecx, dword ptr [rbp - 0x50]
    rcx = t270;

    // 0x180e8c5cf: and ecx, r10d
    rcx = t271;

    // 0x180e8c5d2: mov rsi, rcx
    rsi = v6436;

    // 0x180e8c5d9: add rax, qword ptr [rbp - 0xa8]
    rax = t272;

    // 0x180e8c5e0: add rax, rdx
    rax = t273;

    // 0x180e8c5ed: add rcx, rax
    rcx = t274;

    // 0x180e8c5f0: imul r9, rsi
    r9 = t275;

    // 0x180e8c5f4: add rcx, r9
    rcx = t276;

    // 0x180e8c62f: xor rdx, qword ptr [rbp - 0x40]
    rdx = t277;

    // 0x180e8c637: mov r9, qword ptr [rbp - 0x58]
    r9 = v3154;

    // 0x180e8c63b: sub r9, rax
    r9 = t278;

    // 0x180e8c63e: mov rcx, r9
    rcx = v6559;

    // 0x180e8c641: imul rcx, qword ptr [rbp - 0x10]
    rcx = t279;

    // 0x180e8c646: add rax, rcx
    rax = t280;

    // 0x180e8c649: sub rdx, rax
    rdx = t281;

    // 0x180e8c64c: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6581;

    // 0x180e8c651: add rax, rdx
    rax = t282;

    // 0x180e8c654: add rdx, rcx
    rdx = t283;

    // 0x180e8c657: sub r9, rdx
    r9 = t284;

    // 0x180e8c65a: imul r9, qword ptr [rbp - 0x98]
    r9 = t285;

    // 0x180e8c662: add r9, rax
    r9 = t286;

    // 0x180e8c665: mov rax, qword ptr [rbp - 0x30]
    rax = v3193;

    // 0x180e8c669: sub rax, r9
    rax = t287;

    // 0x180e8c66c: imul rax, r15
    rax = v6631;

    // 0x180e8c679: mov r14, qword ptr [rbp - 8]
    r14 = v5152;

    // 0x180e8c69f: mov rax, r14
    rax = v6656;

    // 0x180e8c6a6: mov rcx, r14
    rcx = v6656;

    // 0x180e8c6ef: mov r15, r14
    r15 = v6656;

    // 0x180e8c77c: mov rax, qword ptr [rbp - 8]
    rax = v5152;

    // 0x180e8c780: mov rcx, rax
    rcx = v7060;

    // 0x180e8c7c5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6639;

    // 0x180e8c7c9: lea rcx, [r9 + rdi]
    rcx = t288;

    // 0x180e8c7cd: neg r9
    r9 = t289;

    // 0x180e8c7d0: sub r9, rdi
    r9 = t290;

    // 0x180e8c7d3: btr r10, 0x3f
    r10 = v7053;

    // 0x180e8c7d8: add r9, r10
    r9 = t291;

    // 0x180e8c7e7: add r9, rax
    r9 = v7203;

    // 0x180e8c7ea: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6436;

    // 0x180e8c7ee: imul r9, rdx
    r9 = t292;

    // 0x180e8c7f2: add r9, rcx
    r9 = t293;

    // 0x180e8c7f5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2820;

    // 0x180e8c7fc: mov rax, qword ptr [rbp - 0x20]
    rax = v6486;

    // 0x180e8c812: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3167;

    // 0x180e8c819: imul rax, r8
    rax = t294;

    // 0x180e8c81d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3341;

    // 0x180e8c824: add rax, r10
    rax = t295;

    // 0x180e8c827: mov r15, qword ptr [rbp - 0x10]
    r15 = v5588;

    // 0x180e8c82b: imul rax, r15
    rax = t296;

    // 0x180e8c82f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3321;

    // 0x180e8c836: add r9, rax
    r9 = t297;

    // 0x180e8c839: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3075;

    // 0x180e8c851: add rsi, rcx
    rsi = t298;

    // 0x180e8c858: sub rcx, r9
    rcx = t299;

    // 0x180e8c865: add rsi, rcx
    rsi = t300;

    // 0x180e8c872: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x180e8c886: mov rcx, r8
    rcx = v7284;

    // 0x180e8c889: add rcx, r10
    rcx = t301;

    // 0x180e8c894: sub rcx, rax
    rcx = t302;

    // 0x180e8c897: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3360;

    // 0x180e8c89e: sub r8, rax
    r8 = t303;

    // 0x180e8c8a1: sub rdi, rax
    rdi = t304;

    // 0x180e8c8a4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5875;

    // 0x180e8c8a8: imul rsi, r10
    rsi = v7366;

    // 0x180e8c8ac: sub rcx, rsi
    rcx = t305;

    // 0x180e8c8af: sub r8, rsi
    r8 = t306;

    // 0x180e8c8b2: sub rdi, rsi
    rdi = t307;

    // 0x180e8c8b5: add rsi, r9
    rsi = t308;

    // 0x180e8c8b8: mov r11, qword ptr [rbp - 0x98]
    r11 = v5919;

    // 0x180e8c8bf: imul rcx, r11
    rcx = t309;

    // 0x180e8c8c3: sub r8, rcx
    r8 = t310;

    // 0x180e8c8c6: sub rdi, rcx
    rdi = t311;

    // 0x180e8c8c9: add rsi, rcx
    rsi = t312;

    // 0x180e8c8cc: mov r14, qword ptr [rbp - 0x48]
    r14 = v6114;

    // 0x180e8c8d0: imul r8, r14
    r8 = v7487;

    // 0x180e8c8d4: sub rdi, r8
    rdi = t313;

    // 0x180e8c8d7: add rsi, r8
    rsi = t314;

    // 0x180e8c8e4: add rax, rsi
    rax = t315;

    // 0x180e8c8e7: imul rdi, rdx
    rdi = t316;

    // 0x180e8c8eb: add rax, rdi
    rax = t317;

    // 0x180e8c8ee: mov rdi, r13
    rdi = v7256;

    // 0x180e8c902: mov rax, rbx
    rax = v7376;

    // 0x180e8c912: mov rax, qword ptr [rbp - 0x78]
    rax = v2991;

    // 0x180e8c916: or rax, rsi
    rax = v7585;

    // 0x180e8c919: or rax, r14
    rax = v7511;

    // 0x180e8c92a: imul r9, r15
    r9 = t318;

    // 0x180e8c938: add rax, r9
    rax = t319;

    // 0x180e8c93b: mov rcx, r10
    rcx = v7443;

    // 0x180e8c93e: imul rax, r10
    rax = v7627;

    // 0x180e8c946: sub r9, rax
    r9 = t320;

    // 0x180e8c953: add r15, r9
    r15 = t321;

    // 0x180e8c956: imul r15, r11
    r15 = t322;

    // 0x180e8c95a: sub r9, r15
    r9 = t323;

    // 0x180e8c967: add rbx, r9
    rbx = t324;

    // 0x180e8c96a: imul rbx, r14
    rbx = v7684;

    // 0x180e8c96e: mov r10, r14
    r10 = v7511;

    // 0x180e8c971: or r10, rcx
    r10 = v7696;

    // 0x180e8c974: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4245;

    // 0x180e8c97b: or r8, rsi
    r8 = v7585;

    // 0x180e8c97e: sub r9, rbx
    r9 = t325;

    // 0x180e8c98b: add r13, r9
    r13 = t326;

    // 0x180e8c98e: or r8, rdx
    r8 = v7242;

    // 0x180e8c991: imul r13, rdx
    r13 = t327;

    // 0x180e8c995: mov r14, rdx
    r14 = v7242;

    // 0x180e8c998: or r14, r11
    r14 = t328;

    // 0x180e8c99b: or r10, r14
    r10 = t329;

    // 0x180e8c9a8: imul r9, r10
    r9 = t330;

    // 0x180e8c9b6: add r11, r9
    r11 = t331;

    // 0x180e8c9c8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3219;

    // 0x180e8c9cc: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x180e8c9d0: sub rdx, rsi
    rdx = t332;

    // 0x180e8c9d3: mov r11, qword ptr [rbp - 0x70]
    r11 = v3124;

    // 0x180e8c9d7: mov rax, qword ptr [rbp - 8]
    rax = v5152;

    // 0x180e8c9db: sub r11, rax
    r11 = v7802;

    // 0x180e8c9de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5588;

    // 0x180e8c9ea: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3109;

    // 0x180e8c9f1: sub r9, rax
    r9 = v7831;

    // 0x180e8c9f4: sub r9, r11
    r9 = v7833;

    // 0x180e8c9fb: mov r11, r9
    r11 = v7849;

    // 0x180e8ca08: imul r9, r10
    r9 = t333;

    // 0x180e8ca0c: or r10, rcx
    r10 = t334;

    // 0x180e8ca0f: imul r10, rdx
    r10 = t335;

    // 0x180e8ca13: add r10, rsi
    r10 = t336;

    // 0x180e8ca2a: imul r8, r10
    r8 = t337;

    // 0x180e8ca3f: add r10, r8
    r10 = t338;

    // 0x180e8ca53: add rax, qword ptr [rbp - 0xa0]
    rax = t339;

    // 0x180e8ca5a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7601;

    // 0x180e8ca5e: or rcx, r14
    rcx = t340;

    // 0x180e8ca61: imul rcx, rax
    rcx = t341;

    // 0x180e8ca65: mov rax, qword ptr [rbp - 0x30]
    rax = v7337;

    // 0x180e8ca69: add rax, rcx
    rax = t342;

    // 0x180e8ca73: mov rax, qword ptr [rbp - 8]
    rax = v5152;

    // 0x180e8ca77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7816;

    // 0x180e8ca7b: add rax, rcx
    rax = v7988;

    // 0x180e8ca7e: add r11, rax
    r11 = v7990;

    // 0x180e8ca92: add rax, r9
    rax = t343;

    // 0x180e8cab5: add rax, qword ptr [rbp - 0xb0]
    rax = t344;

    // 0x180e8cacd: imul rax, qword ptr [rbp - 0x10]
    rax = t345;

    // 0x180e8cad2: add rax, qword ptr [rbp - 0x88]
    rax = t346;

    // 0x180e8cad9: add rax, qword ptr [rbp - 0x28]
    rax = t347;

    // 0x180e8cadd: add rax, r15
    rax = t348;

    // 0x180e8cae0: add rax, rbx
    rax = t349;

    // 0x180e8cae3: add rax, r13
    rax = t350;

    // 0x180e8cae6: add rax, qword ptr [rbp - 0x20]
    rax = t351;

    // 0x180e8caf4: add rcx, rax
    rcx = t352;

    // 0x180e8caf7: mov r12, rdi
    r12 = v7555;

    // 0x180e8cb01: pop rbp
    rbp = v2057;

    // 0x180407b1a: mov rsp, r12
    rsp = v8135;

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
    rcx = v7248;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7547;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7775;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7872;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7923;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7967;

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
    rax = v7998;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8027;

    // 0x180005711: mov rax, rcx
    rax = v8177;

    // 0x18000571e: mov rsi, rcx
    rsi = v8177;

    // 0x180005721: imul rsi, r8
    rsi = t353;

    // 0x180005725: mov r9, rsi
    r9 = v8279;

    // 0x180005728: shr r9, 0x20
    r9 = t354;

    // 0x18000572c: mov rcx, rsi
    rcx = v8279;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t355;

    // 0x180005733: shr r9, cl
    r9 = t356;

    // 0x18000573f: xor rsi, r9
    rsi = t357;

    // 0x180005742: imul rsi, r8
    rsi = t358;

    // 0x180005746: xor rsi, rax
    rsi = t359;

    // 0x180005749: movabs r9, 0xfeed422b32105bbe
    r9 = 0xfeed422b32105bbe;

    // 0x180005771: imul r10, rsi
    r10 = t360;

    // 0x18000577f: xor r11, r10
    r11 = t361;

    // 0x1800057f6: imul r8, rsi
    r8 = t362;

    // 0x1800057fa: xor rax, r9
    rax = t363;

    // 0x1800057fd: xor rax, r8
    rax = t364;

    // 0x180005800: imul rcx, rsi
    rcx = t365;

    // 0x18000580b: sub r8, rcx
    r8 = t366;

    // 0x18000580e: mov rcx, rax
    rcx = v8375;

    // 0x180005815: pop rdi
    rdi = v8163;

    // 0x180005816: pop rsi
    rsi = v8205;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee7f = t374;
    *(uint8_t*)0x7fff001fee7e = t375;
    *(uint8_t*)0x7fff001fee7d = t376;
    *(uint8_t*)0x7fff001fee7c = t377;
    *(uint8_t*)0x7fff001fee7b = t378;
    *(uint8_t*)0x7fff001fee7a = t379;
    *(uint8_t*)0x7fff001fee79 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001feebf = t388;
    *(uint8_t*)0x7fff001feebe = t389;
    *(uint8_t*)0x7fff001feebd = t390;
    *(uint8_t*)0x7fff001feebc = t391;
    *(uint8_t*)0x7fff001feebb = t392;
    *(uint8_t*)0x7fff001feeba = t393;
    *(uint8_t*)0x7fff001feeb9 = t394;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t395;
    *(uint8_t*)0x7fff001feec6 = t396;
    *(uint8_t*)0x7fff001feec5 = t397;
    *(uint8_t*)0x7fff001feec4 = t398;
    *(uint8_t*)0x7fff001feec3 = t399;
    *(uint8_t*)0x7fff001feec2 = t400;
    *(uint8_t*)0x7fff001feec1 = t401;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t402;
    *(uint8_t*)0x7fff001feee6 = t403;
    *(uint8_t*)0x7fff001feee5 = t404;
    *(uint8_t*)0x7fff001feee4 = t405;
    *(uint8_t*)0x7fff001feee3 = t406;
    *(uint8_t*)0x7fff001feee2 = t407;
    *(uint8_t*)0x7fff001feee1 = t408;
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
    *(uint8_t*)0x7fff001feeff = t409;
    *(uint8_t*)0x7fff001feefe = t410;
    *(uint8_t*)0x7fff001feefd = t411;
    *(uint8_t*)0x7fff001feefc = t412;
    *(uint8_t*)0x7fff001feefb = t413;
    *(uint8_t*)0x7fff001feefa = t414;
    *(uint8_t*)0x7fff001feef9 = t415;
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
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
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
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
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
    *(uint8_t*)0x7fff001fef7f = t437;
    *(uint8_t*)0x7fff001fef7e = t438;
    *(uint8_t*)0x7fff001fef7d = t439;
    *(uint8_t*)0x7fff001fef7c = t440;
    *(uint8_t*)0x7fff001fef7b = t441;
    *(uint8_t*)0x7fff001fef7a = t442;
    *(uint8_t*)0x7fff001fef79 = t443;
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
    *(uint8_t*)0x7fff001fefbf = t444;
    *(uint8_t*)0x7fff001fefbe = t445;
    *(uint8_t*)0x7fff001fefbd = t446;
    *(uint8_t*)0x7fff001fefbc = t447;
    *(uint8_t*)0x7fff001fefbb = t448;
    *(uint8_t*)0x7fff001fefba = t449;
    *(uint8_t*)0x7fff001fefb9 = t450;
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

    // 0x1803af6ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b56683: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b56694: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e8bad5: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e8baf2: mov eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x180e8baf4: and eax, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x180e8baf6: lea r9d, [rcx + 0x1c]
    *(bytes<0>*)<sym> = t453;

    // 0x180e8bafa: and r9d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x180e8bb06: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x180e8bb0e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t462;
    *(uint8_t*)0x7fff001fedfe = t463;
    *(uint8_t*)0x7fff001fedfd = t464;
    *(uint8_t*)0x7fff001fedfc = t465;
    *(uint8_t*)0x7fff001fedfb = t466;
    *(uint8_t*)0x7fff001fedfa = t467;
    *(uint8_t*)0x7fff001fedf9 = t468;
    *(uint64_t*)0x7fff001fedf8 = v2837;

    // 0x180e8bb12: mov ecx, edx
    *(bytes<0>*)<sym> = t469;

    // 0x180e8bb14: and ecx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x180e8bb16: cmp r9d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x180e8bb19: mov eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x180e8bb1b: adc eax, 0
    *(bytes<0>*)<sym> = t472;

    // 0x180e8bb20: and edx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x180e8bb2d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t474;
    *(uint8_t*)0x7fff001fee2e = t475;
    *(uint8_t*)0x7fff001fee2d = t476;
    *(uint8_t*)0x7fff001fee2c = t477;
    *(uint8_t*)0x7fff001fee2b = t478;
    *(uint8_t*)0x7fff001fee2a = t479;
    *(uint8_t*)0x7fff001fee29 = t480;
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x180e8bb31: cmp edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x180e8bb33: mov eax, edi
    *(bytes<0>*)<sym> = t482;

    // 0x180e8bb39: movzx eax, ax
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x180e8bb5c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60bf38ead3421ecb;

    // 0x180e8bb62: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x180e8bb72: cmp r11, rax
    *(bytes<0>*)<sym> = 0x60bf38ead3421ecc;

    // 0x180e8bb78: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3021;

    // 0x180e8bb93: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x180e8bb97: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2820;

    // 0x180e8bba5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t485;
    *(uint8_t*)0x7fff001fed4e = t486;
    *(uint8_t*)0x7fff001fed4d = t487;
    *(uint8_t*)0x7fff001fed4c = t488;
    *(uint8_t*)0x7fff001fed4b = t489;
    *(uint8_t*)0x7fff001fed4a = t490;
    *(uint8_t*)0x7fff001fed49 = t491;
    *(uint64_t*)0x7fff001fed48 = v3075;

    // 0x180e8bbb0: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x180e8bbbb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3109;

    // 0x180e8bbd3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x9c;
    *(uint8_t*)0x7fff001fed8e = 0xbb;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0xbc;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0xa4;
    *(uint8_t*)0x7fff001fed89 = 0x70;
    *(uint64_t*)0x7fff001fed88 = v3128;

    // 0x180e8bbde: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3141;

    // 0x180e8bbe9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t499;
    *(uint8_t*)0x7fff001fedde = t500;
    *(uint8_t*)0x7fff001feddd = t501;
    *(uint8_t*)0x7fff001feddc = t502;
    *(uint8_t*)0x7fff001feddb = t503;
    *(uint8_t*)0x7fff001fedda = t504;
    *(uint8_t*)0x7fff001fedd9 = t505;
    *(uint64_t*)0x7fff001fedd8 = v3154;

    // 0x180e8bbf4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x180e8bc02: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3180;

    // 0x180e8bc10: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v3193;

    // 0x180e8bc1b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3206;

    // 0x180e8bc26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t520;
    *(uint8_t*)0x7fff001fedce = t521;
    *(uint8_t*)0x7fff001fedcd = t522;
    *(uint8_t*)0x7fff001fedcc = t523;
    *(uint8_t*)0x7fff001fedcb = t524;
    *(uint8_t*)0x7fff001fedca = t525;
    *(uint8_t*)0x7fff001fedc9 = t526;
    *(uint64_t*)0x7fff001fedc8 = v3219;

    // 0x180e8bc31: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3232;

    // 0x180e8bc3c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t527;
    *(uint8_t*)0x7fff001fed96 = t528;
    *(uint8_t*)0x7fff001fed95 = t529;
    *(uint8_t*)0x7fff001fed94 = t530;
    *(uint8_t*)0x7fff001fed93 = t531;
    *(uint8_t*)0x7fff001fed92 = t532;
    *(uint8_t*)0x7fff001fed91 = t533;
    *(uint64_t*)0x7fff001fed90 = v3245;

    // 0x180e8bc4a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v3258;

    // 0x180e8bc55: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3271;

    // 0x180e8bc89: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x74;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0x82;
    *(uint8_t*)0x7fff001fed6c = 0xc7;
    *(uint8_t*)0x7fff001fed6b = 0xb4;
    *(uint8_t*)0x7fff001fed6a = 0xab;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v3321;

    // 0x180e8bc9d: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0xbe;
    *(uint8_t*)0x7fff001fed75 = 0xfa;
    *(uint8_t*)0x7fff001fed74 = 0x62;
    *(uint8_t*)0x7fff001fed73 = 0xef;
    *(uint8_t*)0x7fff001fed72 = 0x73;
    *(uint8_t*)0x7fff001fed71 = 0xcd;
    *(uint64_t*)0x7fff001fed70 = v3341;

    // 0x180e8bca7: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t541;
    *(uint8_t*)0x7fff001fed56 = t542;
    *(uint8_t*)0x7fff001fed55 = t543;
    *(uint8_t*)0x7fff001fed54 = t544;
    *(uint8_t*)0x7fff001fed53 = t545;
    *(uint8_t*)0x7fff001fed52 = t546;
    *(uint8_t*)0x7fff001fed51 = t547;
    *(uint64_t*)0x7fff001fed50 = v3360;

    // 0x180e8bcc9: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3124;

    // 0x180e8bcdf: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bcea: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd17: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd21: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd30: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd3c: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bd72: lea r9d, [rax + 0x20]
    *(bytes<0>*)<sym> = t548;

    // 0x180e8bd76: and r9d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x180e8bd7b: cmp r9d, 0x20
    *(bytes<0>*)<sym> = t550;

    // 0x180e8bd86: add edx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x180e8bd94: test edx, 0xffffff
    *(bytes<0>*)<sym> = t552;

    // 0x180e8bd9d: and ecx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x180e8bd9f: add ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t554;

    // 0x180e8bdd3: lea r11d, [rsi + r15]
    *(bytes<0>*)<sym> = t555;

    // 0x180e8bde0: mov r10d, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x180e8bde8: and r10d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x180e8bdeb: and r8d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x180e8bdee: and r11d, eax
    *(bytes<0>*)<sym> = t557;

    // 0x180e8bdf6: shr r15d, 0xc
    *(bytes<0>*)<sym> = t558;

    // 0x180e8be05: and r15d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x180e8be0f: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be19: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be26: and r12d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x180e8be2e: and ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x180e8be30: shl eax, 0xc
    *(bytes<0>*)<sym> = t561;

    // 0x180e8be33: or eax, r11d
    *(bytes<0>*)<sym> = t562;

    // 0x180e8be3a: mov r11d, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x180e8be3d: shr r11d, 0x18
    *(bytes<0>*)<sym> = t564;

    // 0x180e8be47: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be52: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be63: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be70: test edx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8be90: and eax, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x180e8be92: movzx edx, sil
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x180e8be96: shl edx, 0x18
    *(bytes<0>*)<sym> = t568;

    // 0x180e8be99: or eax, edx
    *(bytes<0>*)<sym> = t569;

    // 0x180e8be9b: mov dword ptr [r13 + r9], eax
    *(uint8_t*)0x7fff001feda3 = t570;
    *(uint8_t*)0x7fff001feda2 = t571;
    *(uint8_t*)0x7fff001feda1 = t572;
    *(uint32_t*)0x7fff001feda0 = v4211;

    // 0x180e8beb0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3bc40b4e557f6e59;

    // 0x180e8beb6: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4245;

    // 0x180e8bec9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3bc40b4e557f6e5a;

    // 0x180e8bed2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4275;

    // 0x180e8bf2b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4360;

    // 0x180e8bf85: mov r8d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x180e8bf88: and r8d, esi
    *(bytes<0>*)<sym> = t574;

    // 0x180e8bf8b: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t573;

    // 0x180e8bf8e: and edx, esi
    *(bytes<0>*)<sym> = t575;

    // 0x180e8bf9e: mov r10d, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x180e8bfa1: and r10d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x180e8bfa6: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bfaf: add r14d, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x180e8bfc2: and r13d, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x180e8bfd3: mov r14d, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x180e8bfd6: and r14d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x180e8bfdc: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bfe6: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8bffd: add r12d, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x180e8c01f: xor ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x180e8c026: and esi, eax
    *(bytes<0>*)<sym> = t582;

    // 0x180e8c028: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c034: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c045: movzx eax, bl
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x180e8c0c9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t585;
    *(uint8_t*)0x7fff001fedee = t586;
    *(uint8_t*)0x7fff001feded = t587;
    *(uint8_t*)0x7fff001fedec = t588;
    *(uint8_t*)0x7fff001fedeb = t589;
    *(uint8_t*)0x7fff001fedea = t590;
    *(uint8_t*)0x7fff001fede9 = t591;
    *(uint64_t*)0x7fff001fede8 = v4774;

    // 0x180e8c13a: cmp r11, rax
    *(bytes<0>*)<sym> = t592;

    // 0x180e8c145: and eax, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x180e8c147: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t594;
    *(uint8_t*)0x7fff001fede6 = t595;
    *(uint8_t*)0x7fff001fede5 = t596;
    *(uint8_t*)0x7fff001fede4 = t597;
    *(uint8_t*)0x7fff001fede3 = t598;
    *(uint8_t*)0x7fff001fede2 = t599;
    *(uint8_t*)0x7fff001fede1 = t600;
    *(uint64_t*)0x7fff001fede0 = v5064;

    // 0x180e8c186: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5152;

    // 0x180e8c1cb: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5152;

    // 0x180e8c2a9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t601;
    *(uint8_t*)0x7fff001fed86 = t602;
    *(uint8_t*)0x7fff001fed85 = t603;
    *(uint8_t*)0x7fff001fed84 = t604;
    *(uint8_t*)0x7fff001fed83 = t605;
    *(uint8_t*)0x7fff001fed82 = t606;
    *(uint8_t*)0x7fff001fed81 = t607;
    *(uint64_t*)0x7fff001fed80 = v5471;

    // 0x180e8c2ff: cmp r11, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x180e8c30a: and ecx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x180e8c30f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v5588;

    // 0x180e8c403: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5875;

    // 0x180e8c423: and ecx, edx
    *(bytes<0>*)<sym> = t617;

    // 0x180e8c428: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t618;
    *(uint8_t*)0x7fff001fed9e = t619;
    *(uint8_t*)0x7fff001fed9d = t620;
    *(uint8_t*)0x7fff001fed9c = t621;
    *(uint8_t*)0x7fff001fed9b = t622;
    *(uint8_t*)0x7fff001fed9a = t623;
    *(uint8_t*)0x7fff001fed99 = t624;
    *(uint64_t*)0x7fff001fed98 = v5919;

    // 0x180e8c4c7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6114;

    // 0x180e8c5cc: or ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t625;

    // 0x180e8c5cf: and ecx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x180e8c5d5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v6436;

    // 0x180e8c5f7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t634;
    *(uint8_t*)0x7fff001fee16 = t635;
    *(uint8_t*)0x7fff001fee15 = t636;
    *(uint8_t*)0x7fff001fee14 = t637;
    *(uint8_t*)0x7fff001fee13 = t638;
    *(uint8_t*)0x7fff001fee12 = t639;
    *(uint8_t*)0x7fff001fee11 = t640;
    *(uint64_t*)0x7fff001fee10 = v6486;

    // 0x180e8c670: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t641;
    *(uint8_t*)0x7fff001fee06 = t642;
    *(uint8_t*)0x7fff001fee05 = t643;
    *(uint8_t*)0x7fff001fee04 = t644;
    *(uint8_t*)0x7fff001fee03 = t645;
    *(uint8_t*)0x7fff001fee02 = t646;
    *(uint8_t*)0x7fff001fee01 = t647;
    *(uint64_t*)0x7fff001fee00 = v6639;

    // 0x180e8c6b6: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c6be: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c6c7: mov dword ptr [rbp - 0x58], r8d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180e8c704: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c70d: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c720: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180e8c72a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c73b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c772: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint32_t*)0x7fff001fede0 = 0x11ee2d;

    // 0x180e8c78d: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c79b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c7ae: cmp dword ptr [rbp - 0x50], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e8c800: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v7258;

    // 0x180e8c804: mov qword ptr [r13 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t655;
    *(uint8_t*)0x7fff001feebe = t656;
    *(uint8_t*)0x7fff001feebd = t657;
    *(uint8_t*)0x7fff001feebc = t658;
    *(uint8_t*)0x7fff001feebb = t659;
    *(uint8_t*)0x7fff001feeba = t660;
    *(uint8_t*)0x7fff001feeb9 = t661;
    *(uint64_t*)0x7fff001feeb8 = v7248;

    // 0x180e8c840: sub qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t662;
    *(uint8_t*)0x7fff001fed96 = t663;
    *(uint8_t*)0x7fff001fed95 = t664;
    *(uint8_t*)0x7fff001fed94 = t665;
    *(uint8_t*)0x7fff001fed93 = t666;
    *(uint8_t*)0x7fff001fed92 = t667;
    *(uint8_t*)0x7fff001fed91 = t668;
    *(uint64_t*)0x7fff001fed90 = t669;

    // 0x180e8c854: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t670;
    *(uint8_t*)0x7fff001fee06 = t671;
    *(uint8_t*)0x7fff001fee05 = t672;
    *(uint8_t*)0x7fff001fee04 = t673;
    *(uint8_t*)0x7fff001fee03 = t674;
    *(uint8_t*)0x7fff001fee02 = t675;
    *(uint8_t*)0x7fff001fee01 = t676;
    *(uint64_t*)0x7fff001fee00 = v7337;

    // 0x180e8c8f1: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t677;
    *(uint8_t*)0x7fff001feec6 = t678;
    *(uint8_t*)0x7fff001feec5 = t679;
    *(uint8_t*)0x7fff001feec4 = t680;
    *(uint8_t*)0x7fff001feec3 = t681;
    *(uint8_t*)0x7fff001feec2 = t682;
    *(uint8_t*)0x7fff001feec1 = t683;
    *(uint64_t*)0x7fff001feec0 = v7547;

    // 0x180e8c91c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7601;

    // 0x180e8c942: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t684;
    *(uint8_t*)0x7fff001fee0e = t685;
    *(uint8_t*)0x7fff001fee0d = t686;
    *(uint8_t*)0x7fff001fee0c = t687;
    *(uint8_t*)0x7fff001fee0b = t688;
    *(uint8_t*)0x7fff001fee0a = t689;
    *(uint8_t*)0x7fff001fee09 = t690;
    *(uint64_t*)0x7fff001fee08 = v7637;

    // 0x180e8c9c1: mov qword ptr [rdi + 0x88], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7775;

    // 0x180e8c9e6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7816;

    // 0x180e8ca16: mov qword ptr [rdi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t691;
    *(uint8_t*)0x7fff001fef0e = t692;
    *(uint8_t*)0x7fff001fef0d = t693;
    *(uint8_t*)0x7fff001fef0c = t694;
    *(uint8_t*)0x7fff001fef0b = t695;
    *(uint8_t*)0x7fff001fef0a = t696;
    *(uint8_t*)0x7fff001fef09 = t697;
    *(uint64_t*)0x7fff001fef08 = v7872;

    // 0x180e8ca42: mov qword ptr [rdi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t698;
    *(uint8_t*)0x7fff001fef3e = t699;
    *(uint8_t*)0x7fff001fef3d = t700;
    *(uint8_t*)0x7fff001fef3c = t701;
    *(uint8_t*)0x7fff001fef3b = t702;
    *(uint8_t*)0x7fff001fef3a = t703;
    *(uint8_t*)0x7fff001fef39 = t704;
    *(uint64_t*)0x7fff001fef38 = v7923;

    // 0x180e8ca6c: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v7967;

    // 0x180e8ca81: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7998;

    // 0x180e8ca9d: mov qword ptr [rdi + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8027;

    // 0x180e8cabc: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t712;
    *(uint8_t*)0x7fff001fefde = t713;
    *(uint8_t*)0x7fff001fefdd = t714;
    *(uint8_t*)0x7fff001fefdc = t715;
    *(uint8_t*)0x7fff001fefdb = t716;
    *(uint8_t*)0x7fff001fefda = t717;
    *(uint8_t*)0x7fff001fefd9 = t718;
    *(uint64_t*)0x7fff001fefd8 = v8052;

    // 0x180407b1d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x180407b22;

    // 0x180407b2a: call 0x18000570b
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x180407b2f;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001feff7 = t719;
    *(uint8_t*)0x7fff001feff6 = t720;
    *(uint8_t*)0x7fff001feff5 = t721;
    *(uint8_t*)0x7fff001feff4 = t722;
    *(uint8_t*)0x7fff001feff3 = t723;
    *(uint8_t*)0x7fff001feff2 = t724;
    *(uint8_t*)0x7fff001feff1 = t725;
    *(uint64_t*)0x7fff001feff0 = v8205;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fefef = t726;
    *(uint8_t*)0x7fff001fefee = t727;
    *(uint8_t*)0x7fff001fefed = t728;
    *(uint8_t*)0x7fff001fefec = t729;
    *(uint8_t*)0x7fff001fefeb = t730;
    *(uint8_t*)0x7fff001fefea = t731;
    *(uint8_t*)0x7fff001fefe9 = t732;
    *(uint64_t*)0x7fff001fefe8 = v8163;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v8179;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t733;

    // 0x822b0baabeb36d68: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t734;
    *(uint8_t*)0x3197eb0298b75d9f = t734;

    // 0x822b0baabeb36d6a: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t735;
    *(uint8_t*)0x3197eb0298b75d9f = t735;

    // 0x822b0baabeb36d6c: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t736;
    *(uint8_t*)0x3197eb0298b75d9f = t736;

    // 0x822b0baabeb36d6e: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t737;
    *(uint8_t*)0x3197eb0298b75d9f = t737;

    // 0x822b0baabeb36d70: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t738;
    *(uint8_t*)0x3197eb0298b75d9f = t738;

    // 0x822b0baabeb36d72: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t739;
    *(uint8_t*)0x3197eb0298b75d9f = t739;

    // 0x822b0baabeb36d74: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t740;
    *(uint8_t*)0x3197eb0298b75d9f = t740;

    // 0x822b0baabeb36d76: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t741;
    *(uint8_t*)0x3197eb0298b75d9f = t741;

    // 0x822b0baabeb36d78: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t742;
    *(uint8_t*)0x3197eb0298b75d9f = t742;

    // 0x822b0baabeb36d7a: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t743;
    *(uint8_t*)0x3197eb0298b75d9f = t743;

    // 0x822b0baabeb36d7c: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t744;
    *(uint8_t*)0x3197eb0298b75d9f = t744;

    // 0x822b0baabeb36d7e: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t745;
    *(uint8_t*)0x3197eb0298b75d9f = t745;

    // 0x822b0baabeb36d80: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t746;
    *(uint8_t*)0x3197eb0298b75d9f = t746;

    // 0x822b0baabeb36d82: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t747;
    *(uint8_t*)0x3197eb0298b75d9f = t747;

    // 0x822b0baabeb36d84: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t748;
    *(uint8_t*)0x3197eb0298b75d9f = t748;

    // 0x822b0baabeb36d86: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t749;
    *(uint8_t*)0x3197eb0298b75d9f = t749;

    // 0x822b0baabeb36d88: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t750;
    *(uint8_t*)0x3197eb0298b75d9f = t750;

    // 0x822b0baabeb36d8a: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t751;
    *(uint8_t*)0x3197eb0298b75d9f = t751;

    // 0x822b0baabeb36d8c: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t752;
    *(uint8_t*)0x3197eb0298b75d9f = t752;

    // 0x822b0baabeb36d8e: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t753;
    *(uint8_t*)0x3197eb0298b75d9f = t753;

    // 0x822b0baabeb36d90: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t754;
    *(uint8_t*)0x3197eb0298b75d9f = t754;

    // 0x822b0baabeb36d92: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t755;
    *(uint8_t*)0x3197eb0298b75d9f = t755;

    // 0x822b0baabeb36d94: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t756;
    *(uint8_t*)0x3197eb0298b75d9f = t756;

    // 0x822b0baabeb36d96: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t757;
    *(uint8_t*)0x3197eb0298b75d9f = t757;

    // 0x822b0baabeb36d98: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t758;
    *(uint8_t*)0x3197eb0298b75d9f = t758;

    // 0x822b0baabeb36d9a: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t759;
    *(uint8_t*)0x3197eb0298b75d9f = t759;

    // 0x822b0baabeb36d9c: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t760;
    *(uint8_t*)0x3197eb0298b75d9f = t760;

    // 0x822b0baabeb36d9e: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t761;
    *(uint8_t*)0x3197eb0298b75d9f = t761;

    // 0x822b0baabeb36da0: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t762;
    *(uint8_t*)0x3197eb0298b75d9f = t762;

    // 0x822b0baabeb36da2: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t763;
    *(uint8_t*)0x3197eb0298b75d9f = t763;

    // 0x822b0baabeb36da4: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t764;
    *(uint8_t*)0x3197eb0298b75d9f = t764;

    // 0x822b0baabeb36da6: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t765;
    *(uint8_t*)0x3197eb0298b75d9f = t765;

    // 0x822b0baabeb36da8: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t766;
    *(uint8_t*)0x3197eb0298b75d9f = t766;

    // 0x822b0baabeb36daa: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t767;
    *(uint8_t*)0x3197eb0298b75d9f = t767;

    // 0x822b0baabeb36dac: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t768;
    *(uint8_t*)0x3197eb0298b75d9f = t768;

    // 0x822b0baabeb36dae: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t769;
    *(uint8_t*)0x3197eb0298b75d9f = t769;

    // 0x822b0baabeb36db0: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t770;
    *(uint8_t*)0x3197eb0298b75d9f = t770;

    // 0x822b0baabeb36db2: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t771;
    *(uint8_t*)0x3197eb0298b75d9f = t771;

    // 0x822b0baabeb36db4: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t772;
    *(uint8_t*)0x3197eb0298b75d9f = t772;

    // 0x822b0baabeb36db6: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t773;
    *(uint8_t*)0x3197eb0298b75d9f = t773;

    // 0x822b0baabeb36db8: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t774;
    *(uint8_t*)0x3197eb0298b75d9f = t774;

    // 0x822b0baabeb36dba: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t775;
    *(uint8_t*)0x3197eb0298b75d9f = t775;

    // 0x822b0baabeb36dbc: add byte ptr [rax], al
    *(uint8_t*)0x3197eb0298b75d9f = t776;
    *(uint8_t*)0x3197eb0298b75d9f = t776;
```
