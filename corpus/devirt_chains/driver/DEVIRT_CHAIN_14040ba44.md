# Devirtualized pseudocode — chain driver_14040ba44

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ba44` |
| seed | `0x8966928bf758bee7` |
| insns_emulated | `3955` |
| expected_insns | `1316` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3273f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1242 |
| raw mem_writes | 6461 |
| stmts after lifting | 2632 |
| constant-only writes before fold | 1242 |
| constant-only writes after fold  | 1242 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3273fb
```

## CSE common sub-expressions

```
    t1 = (v3193 * v2990)
    t2 = (v3201 & v3199)
    t3 = (v3210 & v3199)
    t4 = (v3228 >> 0x21)
    t5 = zext<?>(v3237)
    t6 = (v3263 + 0xc)
    t7 = (v3265 & v3199)
    t8 = zext<?>(v3288)
    t9 = (v3289 << 0x21)
   t10 = (v3297 | v3273)
   t11 = (v3313 - v3304)
   t12 = concat(extract<63:8>(v3304), 0x0)
   t13 = zext<?>(v3580)
   t14 = (v3611 & v3591)
   t15 = concat(0x0, (((~(v3629) & ~(v3633)) == 1) ? 0x1 : 0x0))
   t16 = (v3637 + 0xc)
   t17 = (v3639 & v3591)
   t18 = zext<?>(v3662)
   t19 = (v3663 << 0x21)
   t20 = (v3671 | v3647)
   t21 = zext<?>(v3693)
   t22 = concat(extract<63:8>(v3694), 0x0)
   t23 = zext<?>(v3703)
   t24 = zext<?>(v3719)
   t25 = concat(extract<63:8>(v3704), -(extract<7:0>((v3696 + v3696))))
   t26 = (v3730 - v3678)
   t27 = zext<?>(v3744)
   t28 = concat(extract<63:8>(v3745), 0x0)
   t29 = concat(extract<63:8>(v3717), 0x0)
   t30 = concat(extract<63:8>(v3704), (-(extract<7:0>((v3696 + v3696))) & 0x1f))
   t31 = concat(0x0, -(zext<?>(v3809)))
   t32 = concat(0x0, (-(zext<?>(v3809)) << 0x5))
   t33 = concat(0x0, ((-(zext<?>(v3809)) << 0x5) | (-(extract<7:0>((v3696 + v3696))) & 0x1f)))
   t34 = (v3924 * v3176)
   t35 = zext<?>(v3941)
   t36 = zext<?>(v3986)
   t37 = zext<?>(v3994)
   t38 = zext<?>(v4013)
   t39 = zext<?>(v4016)
   t40 = concat(extract<63:16>(v4017), (extract<15:0>(v4016) + zext<?>(v4053)))
   t41 = zext<?>(v4067)
   t42 = zext<?>(v4076)
   t43 = zext<?>(v4084)
   t44 = (v4514 ^ v4510)
   t45 = (v4516 * v4510)
   t46 = (v4527 >> 0x3c)
   t47 = (v4536 >> 0x20)
   t48 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t49 = (v4545 ^ v4523)
   t50 = (v4562 * v4510)
   t51 = (v4575 ^ v4573)
   t52 = (v4577 * v4573)
   t53 = (v4588 >> 0x3c)
   t54 = (v4597 >> 0x20)
   t55 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t56 = (v4606 ^ v4584)
   t57 = (v4613 * v4573)
   t58 = (v4569 ^ v4620)
   t59 = (v4633 ^ v4631)
   t60 = (v4635 * v4631)
   t61 = (v4646 >> 0x3c)
   t62 = (v4655 >> 0x20)
   t63 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t64 = (v4671 ^ v4624)
   t65 = (v4664 ^ v4642)
   t66 = (v4680 * v4631)
   t67 = (v4687 ^ v4620)
   t68 = (v4698 ^ v4691)
   t69 = (v4724 * v2990)
   t70 = (v4700 | v4673)
   t71 = concat(0x0, ((v4753 == 1) ? 0x1 : 0x0))
   t72 = (v4770 ^ v4768)
   t73 = (v4772 * v4768)
   t74 = (v4783 >> 0x3c)
   t75 = (v4792 >> 0x20)
   t76 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t77 = (v4801 ^ v4779)
   t78 = (v4808 * v4768)
   t79 = (v4815 ^ v4620)
   t80 = (v4826 ^ v4819)
   t81 = concat(0x0, ((v4833 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4850)
   t83 = (v4554 * v4851)
   t84 = (v4882 - v4869)
   t85 = (v4898 + v4890)
   t86 = (v4112 + v4869)
   t87 = -(v4869)
   t88 = (v4935 + v4955)
   t89 = (v4947 - v4955)
   t90 = (v5565 ^ v5563)
   t91 = (v5567 * v5563)
   t92 = (v5578 >> 0x3c)
   t93 = (v5587 >> 0x20)
   t94 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
   t95 = (v5596 ^ v5574)
   t96 = (v5603 * v5563)
   t97 = (v5610 ^ v4620)
   t98 = (v5621 + v5614)
   t99 = (v5635 ^ v5631)
  t100 = (v5637 * v5631)
  t101 = (v5648 >> 0x3c)
  t102 = (v5657 >> 0x20)
  t103 = (v5659 >> (zext<64>(extract<7:0>(v5650)) & 0x3f))
  t104 = (v5675 ^ v5673)
  t105 = (v5677 * v5673)
  t106 = (v5688 >> 0x3c)
  t107 = (v5697 >> 0x20)
  t108 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
  t109 = (v5666 ^ v5644)
  t110 = (v5713 * v5631)
  t111 = (v5706 ^ v5684)
  t112 = (v5724 * v5673)
  t113 = (v5731 ^ v5720)
  t114 = (v5742 ^ v5735)
  t115 = (v5753 ^ v5751)
  t116 = (v5755 * v5751)
  t117 = (v5766 >> 0x3c)
  t118 = (v5775 >> 0x20)
  t119 = (v5777 >> (zext<64>(extract<7:0>(v5768)) & 0x3f))
  t120 = (v5784 ^ v5762)
  t121 = (v5791 * v5751)
  t122 = (v5798 ^ v5720)
  t123 = (v5809 ^ v5802)
  t124 = (v5623 * v4851)
  t125 = (v5811 | v5744)
  t126 = concat(0x0, ((v5834 == 1) ? 0x1 : 0x0))
  t127 = (v5840 ^ v5838)
  t128 = (v5842 * v5838)
  t129 = (v5853 >> 0x3c)
  t130 = (v5862 >> 0x20)
  t131 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
  t132 = (v5871 ^ v5849)
  t133 = (v5878 * v5838)
  t134 = (v5885 ^ v5720)
  t135 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5910)
  t137 = (v5933 ^ v5931)
  t138 = (v5935 * v5931)
  t139 = (v5946 >> 0x3c)
  t140 = (v5955 >> 0x20)
  t141 = (v5957 >> (zext<64>(extract<7:0>(v5948)) & 0x3f))
  t142 = (v5964 ^ v5942)
  t143 = (v5971 * v5931)
  t144 = (v5978 ^ v5720)
  t145 = (v5989 + v5982)
  t146 = (v5991 - v5818)
  t147 = (v6010 * v5918)
  t148 = (v6024 ^ v6022)
  t149 = (v6026 * v6022)
  t150 = (v6037 >> 0x3c)
  t151 = (v6046 >> 0x20)
  t152 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
  t153 = (v6018 + v5818)
  t154 = (v6055 ^ v6033)
  t155 = (v6070 * v6022)
  t156 = (v6083 ^ v6081)
  t157 = (v6085 * v6081)
  t158 = (v6096 >> 0x3c)
  t159 = (v6105 >> 0x20)
  t160 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
  t161 = (v6114 ^ v6092)
  t162 = (v6121 * v6081)
  t163 = (v6156 - v6062)
  t164 = (v6077 ^ v6128)
  t165 = (v6179 ^ v6172)
  t166 = concat(0x0, ((v6193 == 0) ? 0x1 : 0x0))
  t167 = (v6210 ^ v6208)
  t168 = (v6212 * v6208)
  t169 = (v6223 >> 0x3c)
  t170 = (v6232 >> 0x20)
  t171 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t172 = (v6241 ^ v6219)
  t173 = (v6248 * v6208)
  t174 = (v6255 ^ v6128)
  t175 = (v6266 ^ v6259)
  t176 = concat(0x0, ((v6280 == 0) ? 0x1 : 0x0))
  t177 = (v6275 | v6188)
  t178 = concat(0x0, ((v6300 == 1) ? 0x1 : 0x0))
  t179 = (v6306 ^ v6304)
  t180 = (v6308 * v6304)
  t181 = (v6319 >> 0x3c)
  t182 = (v6328 >> 0x20)
  t183 = (v6330 >> (zext<64>(extract<7:0>(v6321)) & 0x3f))
  t184 = (v6337 ^ v6315)
  t185 = (v6361 * v6304)
  t186 = concat(0x0, (0x1 & ((v6300 == 1) ? 0x1 : 0x0)))
  t187 = (v6368 ^ v6128)
  t188 = concat(0x0, ((v6403 == 0) ? 0x1 : 0x0))
  t189 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6423)
  t191 = zext<?>(v6426)
  t192 = (v6436 ^ v6434)
  t193 = (v6438 * v6434)
  t194 = (v6449 >> 0x3c)
  t195 = (v6458 >> 0x20)
  t196 = (v6460 >> (zext<64>(extract<7:0>(v6451)) & 0x3f))
  t197 = (v6467 ^ v6445)
  t198 = (v6474 * v6434)
  t199 = (v6481 ^ v6128)
  t200 = (v6503 - v6062)
  t201 = (v6505 - v6170)
  t202 = (v6523 + v6515)
  t203 = (v6525 * v6427)
  t204 = (v6513 + v6720)
  t205 = (v6724 + v6062)
  t206 = (v6745 + v6726)
  t207 = -(v6726)
  t208 = (v6961 - v6062)
  t209 = (v6963 - v6513)
  t210 = (v6973 - v6720)
  t211 = (v6997 + v6989)
  t212 = (v7096 - v6062)
  t213 = (v7098 - v6971)
  t214 = (v7106 - v6720)
  t215 = (v7152 + v7144)
  t216 = (v7208 - v7206)
  t217 = (v7210 + v7218)
  t218 = (v7220 * v4851)
  t219 = (v7232 - v7228)
  t220 = (v7234 * v7242)
  t221 = (v7228 + v7244)
  t222 = -(v7248)
  t223 = (v7258 - v7206)
  t224 = (v7198 + v7260)
  t225 = (v7250 - v7278)
  t226 = (v7282 + v7218)
  t227 = (v7300 + v7260)
  t228 = (v7315 * v7206)
  t229 = (v7317 + v7290)
  t230 = (v7321 * v6427)
  t231 = (v7290 - v7342)
  t232 = (v7307 - v7278)
  t233 = (v7393 - v7342)
  t234 = (v7417 + v7409)
  t235 = (v7228 + v7206)
  t236 = (v7427 + v7244)
  t237 = (v7435 + v7278)
  t238 = (v7443 + v7342)
  t239 = (v7467 + v7459)
  t240 = (v7513 - v7511)
  t241 = (v7515 - v7504)
  t242 = (v7533 + v7531)
  t243 = (v7550 | v4748)
  t244 = concat(0x0, ((v7557 == 0) ? 0x1 : 0x0))
  t245 = (v7559 | v7242)
  t246 = (v7597 | v7329)
  t247 = (v7599 | v7579)
  t248 = (v7535 * v7631)
  t249 = (v7571 + v7640)
  t250 = (v7686 * v7644)
  t251 = (v7696 + v7704)
  t252 = (v7747 - v7740)
  t253 = (v7757 + v7749)
  t254 = (v7759 * v7644)
  t255 = (v7769 + v7777)
  t256 = (v7809 | v7802)
  t257 = (v7818 | v7811)
  t258 = (v7829 * v7831)
  t259 = (v7837 * v7831)
  t260 = (v7850 * v7844)
  t261 = (v7852 + v7833)
  t262 = (v7844 * v7827)
  t263 = zext<?>(v7996)
  t264 = zext<?>(v7999)
  t265 = zext<?>(v8022)
  t266 = zext<?>(v8034)
  t267 = zext<?>(v8042)
  t268 = (v8050 - v8043)
  t269 = (v8052 * v7848)
  t270 = (v8060 + v7864)
  t271 = (v8124 ^ v8120)
  t272 = (v8126 * v8120)
  t273 = (v8137 >> 0x3c)
  t274 = (v8146 >> 0x20)
  t275 = (v8148 >> (zext<64>(extract<7:0>(v8139)) & 0x3f))
  t276 = zext<?>(v8168)
  t277 = zext<?>(v8176)
  t278 = (v8183 ^ v8181)
  t279 = (v8185 * v8181)
  t280 = (v8196 >> 0x3c)
  t281 = (v8205 >> 0x20)
  t282 = (v8207 >> (zext<64>(extract<7:0>(v8198)) & 0x3f))
  t283 = zext<?>(v8221)
  t284 = zext<?>(v8229)
  t285 = zext<?>(v8234)
  t286 = concat(extract<63:8>(v8235), (extract<7:0>(v8234) ^ 0x3d))
  t287 = concat(extract<63:8>(v8235), ((extract<7:0>(v8234) ^ 0x3d) + 0xde))
  t288 = zext<?>(v8257)
  t289 = (v8355 * v6427)
  t290 = (v8343 + v8363)
  t291 = (v8377 - v8363)
  t292 = -(v8367)
  t293 = (v8409 + v8385)
  t294 = (v8467 + v8459)
  t295 = zext<?>(v8491)
  t296 = zext<?>(v8494)
  t297 = (v8495 + v8495)
  t298 = (v8489 + v8510)
  t299 = (v8512 & v8514)
  t300 = -(v8502)
  t301 = (v8489 + v8523)
  t302 = (v8531 + 0x730ea081)
  t303 = (v8533 & v8514)
  t304 = (v8548 >> 0x21)
  t305 = (v8489 >> 0x20)
  t306 = zext<?>(v8564)
  t307 = concat(0x0, (((~(v8581) & ~(v8585)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v8606)
  t309 = zext<?>(v8711)
  t310 = zext<?>(v8720)
  t311 = zext<?>(v8729)
  t312 = (v8730 << 0x21)
  t313 = (v8738 | v8541)
  t314 = (v8752 - v8745)
  t315 = (v8754 * v8762)
  t316 = (v8764 + v8745)
  t317 = (v8798 - v8791)
  t318 = (v8808 + v8800)
  t319 = (v8810 * v8762)
  t320 = (v8824 + v8818)
  t321 = zext<?>(v8930)
  t322 = zext<?>(v8933)
  t323 = zext<?>(v8941)
  t324 = zext<?>(v8968)
  t325 = zext<?>(v8976)
  t326 = zext<?>(v9003)
  t327 = zext<?>(v9022)
  t328 = zext<?>(v9030)
  t329 = (v9035 * v9031)
  t330 = (v9041 - v8745)
  t331 = (v7606 * v9043)
  t332 = (v8745 + v9051)
  t333 = (v9037 - v9055)
  t334 = (v9043 - v9077)
  t335 = (v9093 - v9055)
  t336 = (v9164 * v5911)
  t337 = (v9170 + v9166)
  t338 = (v9174 - v9172)
  t339 = (v9184 * v9186)
  t340 = (v9166 + v9188)
  t341 = (v9200 - v9192)
  t342 = (v9214 - v9192)
  t343 = (v9232 + v9224)
  t344 = (v9176 - v9188)
  t345 = (v9188 + v9172)
  t346 = (v9294 + v9286)
  t347 = (v9329 - v9327)
  t348 = (v9339 + v9331)
  t349 = (v9327 + v9170)
  t350 = (v9363 + v9361)
  t351 = (v9392 * v9394)
  t352 = (v9400 + v9396)
  t353 = (v9396 - v9410)
  t354 = (v9414 + v9422)
  t355 = (v9424 * v9186)
  t356 = (v9394 * v9430)
  t357 = (v9414 - v9426)
  t358 = (v9430 + v9436)
  t359 = (v9456 + v9422)
  t360 = (v9432 + v3083)
  t361 = (v9476 + v9410)
  t362 = (v9484 + v9426)
  t363 = (v9516 + v9508)
  t364 = (v9518 + v8624)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<63:56>(v2990)
  t450 = extract<55:48>(v2990)
  t451 = extract<47:40>(v2990)
  t452 = extract<39:32>(v2990)
  t453 = extract<31:24>(v2990)
  t454 = extract<23:16>(v2990)
  t455 = extract<15:8>(v2990)
  t456 = extract<63:56>(v3019)
  t457 = extract<55:48>(v3019)
  t458 = extract<47:40>(v3019)
  t459 = extract<39:32>(v3019)
  t460 = extract<31:24>(v3019)
  t461 = extract<23:16>(v3019)
  t462 = extract<15:8>(v3019)
  t463 = extract<63:56>(v3057)
  t464 = extract<55:48>(v3057)
  t465 = extract<47:40>(v3057)
  t466 = extract<39:32>(v3057)
  t467 = extract<31:24>(v3057)
  t468 = extract<23:16>(v3057)
  t469 = extract<15:8>(v3057)
  t470 = extract<63:56>(v3070)
  t471 = extract<55:48>(v3070)
  t472 = extract<47:40>(v3070)
  t473 = extract<39:32>(v3070)
  t474 = extract<31:24>(v3070)
  t475 = extract<23:16>(v3070)
  t476 = extract<15:8>(v3070)
  t477 = extract<63:56>(v3096)
  t478 = extract<55:48>(v3096)
  t479 = extract<47:40>(v3096)
  t480 = extract<39:32>(v3096)
  t481 = extract<31:24>(v3096)
  t482 = extract<23:16>(v3096)
  t483 = extract<15:8>(v3096)
  t484 = extract<63:56>(v3111)
  t485 = extract<55:48>(v3111)
  t486 = extract<47:40>(v3111)
  t487 = extract<39:32>(v3111)
  t488 = extract<31:24>(v3111)
  t489 = extract<23:16>(v3111)
  t490 = extract<15:8>(v3111)
  t491 = extract<63:56>(v3124)
  t492 = extract<55:48>(v3124)
  t493 = extract<47:40>(v3124)
  t494 = extract<39:32>(v3124)
  t495 = extract<31:24>(v3124)
  t496 = extract<23:16>(v3124)
  t497 = extract<15:8>(v3124)
  t498 = extract<63:56>(v3150)
  t499 = extract<55:48>(v3150)
  t500 = extract<47:40>(v3150)
  t501 = extract<39:32>(v3150)
  t502 = extract<31:24>(v3150)
  t503 = extract<23:16>(v3150)
  t504 = extract<15:8>(v3150)
  t505 = extract<63:56>(v3163)
  t506 = extract<55:48>(v3163)
  t507 = extract<47:40>(v3163)
  t508 = extract<39:32>(v3163)
  t509 = extract<31:24>(v3163)
  t510 = extract<23:16>(v3163)
  t511 = extract<15:8>(v3163)
  t512 = extract<63:56>(v3176)
  t513 = extract<55:48>(v3176)
  t514 = extract<47:40>(v3176)
  t515 = extract<39:32>(v3176)
  t516 = extract<31:24>(v3176)
  t517 = extract<23:16>(v3176)
  t518 = extract<15:8>(v3176)
  t519 = extract<31:0>(v3230)
  t520 = (v3273 - 0xc)
  t521 = (v3237 + zext<?>(v3282))
  t522 = extract<63:56>(v3195)
  t523 = extract<55:48>(v3195)
  t524 = extract<47:40>(v3195)
  t525 = extract<39:32>(v3195)
  t526 = extract<31:24>(v3195)
  t527 = extract<23:16>(v3195)
  t528 = extract<15:8>(v3195)
  t529 = -(v3613)
  t530 = (v3647 - 0xc)
  t531 = ((extract<31:0>(v3635) + v3580) + zext<?>(v3656))
  t532 = extract<31:0>(v3409)
  t533 = extract<31:0>((v3696 + v3696))
  t534 = -((-(extract<7:0>((v3696 + v3696))) & 0x1f))
  t535 = extract<31:0>(v3926)
  t536 = extract<63:56>(v3926)
  t537 = extract<55:48>(v3926)
  t538 = extract<47:40>(v3926)
  t539 = extract<39:32>(v3926)
  t540 = extract<31:24>(v3926)
  t541 = extract<23:16>(v3926)
  t542 = extract<15:8>(v3926)
  t543 = (v3941 & 0x3ffff)
  t544 = extract<31:0>(v3944)
  t545 = (v4013 >> 0x12)
  t546 = extract<31:0>(v4059)
  t547 = (v4067 << 0x12)
  t548 = (v4076 | v3994)
  t549 = extract<31:24>(v4084)
  t550 = extract<23:16>(v4084)
  t551 = extract<15:8>(v4084)
  t552 = extract<63:56>(v4726)
  t553 = extract<55:48>(v4726)
  t554 = extract<47:40>(v4726)
  t555 = extract<39:32>(v4726)
  t556 = extract<31:24>(v4726)
  t557 = extract<23:16>(v4726)
  t558 = extract<15:8>(v4726)
  t559 = extract<63:56>(v4748)
  t560 = extract<55:48>(v4748)
  t561 = extract<47:40>(v4748)
  t562 = extract<39:32>(v4748)
  t563 = extract<31:24>(v4748)
  t564 = extract<23:16>(v4748)
  t565 = extract<15:8>(v4748)
  t566 = extract<63:56>(v4828)
  t567 = extract<55:48>(v4828)
  t568 = extract<47:40>(v4828)
  t569 = extract<39:32>(v4828)
  t570 = extract<31:24>(v4828)
  t571 = extract<23:16>(v4828)
  t572 = extract<15:8>(v4828)
  t573 = (extract<31:0>(v4848) & extract<31:0>(v4766))
  t574 = extract<63:56>(v4851)
  t575 = extract<55:48>(v4851)
  t576 = extract<47:40>(v4851)
  t577 = extract<39:32>(v4851)
  t578 = extract<31:24>(v4850)
  t579 = extract<23:16>(v4850)
  t580 = extract<15:8>(v4850)
  t581 = extract<63:56>(v4959)
  t582 = extract<55:48>(v4959)
  t583 = extract<47:40>(v4959)
  t584 = extract<39:32>(v4959)
  t585 = extract<31:24>(v4959)
  t586 = extract<23:16>(v4959)
  t587 = extract<15:8>(v4959)
  t588 = (v5889 - v5896)
  t589 = (extract<31:0>(v5908) & extract<31:0>(v5836))
  t590 = extract<63:56>(v5911)
  t591 = extract<55:48>(v5911)
  t592 = extract<47:40>(v5911)
  t593 = extract<39:32>(v5911)
  t594 = extract<31:24>(v5910)
  t595 = extract<23:16>(v5910)
  t596 = extract<15:8>(v5910)
  t597 = extract<63:56>(v5991)
  t598 = extract<55:48>(v5991)
  t599 = extract<47:40>(v5991)
  t600 = extract<39:32>(v5991)
  t601 = extract<31:24>(v5991)
  t602 = extract<23:16>(v5991)
  t603 = extract<15:8>(v5991)
  t604 = extract<63:56>(v6348)
  t605 = extract<55:48>(v6348)
  t606 = extract<47:40>(v6348)
  t607 = extract<39:32>(v6348)
  t608 = extract<31:24>(v6348)
  t609 = extract<23:16>(v6348)
  t610 = extract<15:8>(v6348)
  t611 = (v6381 - v6388)
  t612 = (0x1 & ((v6300 == 1) ? 0x1 : 0x0))
  t613 = zext<?>(v6422)
  t614 = (extract<31:0>(v6420) & v6423)
  t615 = extract<63:56>(v6485)
  t616 = extract<55:48>(v6485)
  t617 = extract<47:40>(v6485)
  t618 = extract<39:32>(v6485)
  t619 = extract<31:24>(v6485)
  t620 = extract<23:16>(v6485)
  t621 = extract<15:8>(v6485)
  t622 = extract<63:56>(v7166)
  t623 = extract<55:48>(v7166)
  t624 = extract<47:40>(v7166)
  t625 = extract<39:32>(v7166)
  t626 = extract<31:24>(v7166)
  t627 = extract<23:16>(v7166)
  t628 = extract<15:8>(v7166)
  t629 = extract<63:56>(v6427)
  t630 = extract<55:48>(v6427)
  t631 = extract<47:40>(v6427)
  t632 = extract<39:32>(v6427)
  t633 = extract<31:24>(v6426)
  t634 = extract<23:16>(v6426)
  t635 = extract<15:8>(v6426)
  t636 = extract<63:56>(v7483)
  t637 = extract<55:48>(v7483)
  t638 = extract<47:40>(v7483)
  t639 = extract<39:32>(v7483)
  t640 = extract<31:24>(v7483)
  t641 = extract<23:16>(v7483)
  t642 = extract<15:8>(v7483)
  t643 = extract<63:56>(v7579)
  t644 = extract<55:48>(v7579)
  t645 = extract<47:40>(v7579)
  t646 = extract<39:32>(v7579)
  t647 = extract<31:24>(v7579)
  t648 = extract<23:16>(v7579)
  t649 = extract<15:8>(v7579)
  t650 = extract<63:56>(v7646)
  t651 = extract<55:48>(v7646)
  t652 = extract<47:40>(v7646)
  t653 = extract<39:32>(v7646)
  t654 = extract<31:24>(v7646)
  t655 = extract<23:16>(v7646)
  t656 = extract<15:8>(v7646)
  t657 = extract<63:56>(v7644)
  t658 = extract<55:48>(v7644)
  t659 = extract<47:40>(v7644)
  t660 = extract<39:32>(v7644)
  t661 = extract<31:24>(v7644)
  t662 = extract<23:16>(v7644)
  t663 = extract<15:8>(v7644)
  t664 = extract<63:56>(v7719)
  t665 = extract<55:48>(v7719)
  t666 = extract<47:40>(v7719)
  t667 = extract<39:32>(v7719)
  t668 = extract<31:24>(v7719)
  t669 = extract<23:16>(v7719)
  t670 = extract<15:8>(v7719)
  t671 = extract<63:56>(v7781)
  t672 = extract<55:48>(v7781)
  t673 = extract<47:40>(v7781)
  t674 = extract<39:32>(v7781)
  t675 = extract<31:24>(v7781)
  t676 = extract<23:16>(v7781)
  t677 = extract<15:8>(v7781)
  t678 = extract<31:0>(v7994)
  t679 = (v7996 << 0xe)
  t680 = (v7999 ^ extract<31:0>(v7994))
  t681 = (v8022 >> 0x1e)
  t682 = (v8034 ^ v8022)
  t683 = (extract<31:0>(v8133) ^ extract<31:0>(v8155))
  t684 = (0x8a37126d * v8168)
  t685 = (extract<31:0>(v8192) ^ extract<31:0>(v8214))
  t686 = (0x5a356891 * v8221)
  t687 = (v8229 ^ v8176)
  t688 = extract<31:0>(v8249)
  t689 = extract<31:0>(v8489)
  t690 = (v8491 & 0x730ea081)
  t691 = (extract<31:0>(v8557) & 0x7f855d6c)
  t692 = (v8541 - v8516)
  t693 = (extract<31:0>(v8587) | v8564)
  t694 = (v8516 - v8510)
  t695 = extract<63:56>(v8624)
  t696 = extract<55:48>(v8624)
  t697 = extract<47:40>(v8624)
  t698 = extract<39:32>(v8624)
  t699 = extract<31:24>(v8624)
  t700 = extract<23:16>(v8624)
  t701 = extract<15:8>(v8624)
  t702 = extract<63:56>(v8637)
  t703 = extract<55:48>(v8637)
  t704 = extract<47:40>(v8637)
  t705 = extract<39:32>(v8637)
  t706 = extract<31:24>(v8637)
  t707 = extract<23:16>(v8637)
  t708 = extract<15:8>(v8637)
  t709 = extract<63:56>(v8650)
  t710 = extract<55:48>(v8650)
  t711 = extract<47:40>(v8650)
  t712 = extract<39:32>(v8650)
  t713 = extract<31:24>(v8650)
  t714 = extract<23:16>(v8650)
  t715 = extract<15:8>(v8650)
  t716 = extract<63:56>(v8663)
  t717 = extract<55:48>(v8663)
  t718 = extract<47:40>(v8663)
  t719 = extract<39:32>(v8663)
  t720 = extract<31:24>(v8663)
  t721 = extract<23:16>(v8663)
  t722 = extract<15:8>(v8663)
  t723 = extract<63:56>(v8676)
  t724 = extract<55:48>(v8676)
  t725 = extract<47:40>(v8676)
  t726 = extract<39:32>(v8676)
  t727 = extract<31:24>(v8676)
  t728 = extract<23:16>(v8676)
  t729 = extract<15:8>(v8676)
  t730 = extract<63:56>(v8106)
  t731 = extract<55:48>(v8106)
  t732 = extract<47:40>(v8106)
  t733 = extract<39:32>(v8106)
  t734 = extract<31:24>(v8106)
  t735 = extract<23:16>(v8106)
  t736 = extract<15:8>(v8106)
  t737 = extract<63:56>(v8481)
  t738 = extract<55:48>(v8481)
  t739 = extract<47:40>(v8481)
  t740 = extract<39:32>(v8481)
  t741 = extract<31:24>(v8481)
  t742 = extract<23:16>(v8481)
  t743 = extract<15:8>(v8481)
  t744 = (extract<31:0>(v8550) + zext<?>(v8616))
  t745 = (v8711 - v8606)
  t746 = (v8720 + 0x7fc2aeb6)
  t747 = extract<63:56>(v8768)
  t748 = extract<55:48>(v8768)
  t749 = extract<47:40>(v8768)
  t750 = extract<39:32>(v8768)
  t751 = extract<31:24>(v8768)
  t752 = extract<23:16>(v8768)
  t753 = extract<15:8>(v8768)
  t754 = extract<63:56>(v8832)
  t755 = extract<55:48>(v8832)
  t756 = extract<47:40>(v8832)
  t757 = extract<39:32>(v8832)
  t758 = extract<31:24>(v8832)
  t759 = extract<23:16>(v8832)
  t760 = extract<15:8>(v8832)
  t761 = extract<31:0>(v8928)
  t762 = (v8930 << 0x1d)
  t763 = (v8933 ^ extract<31:0>(v8928))
  t764 = (v8941 >> 0x17)
  t765 = (v8968 ^ v8941)
  t766 = (v8976 << 0x1)
  t767 = (v9003 ^ v8976)
  t768 = extract<63:56>(v9145)
  t769 = extract<55:48>(v9145)
  t770 = extract<47:40>(v9145)
  t771 = extract<39:32>(v9145)
  t772 = extract<31:24>(v9145)
  t773 = extract<23:16>(v9145)
  t774 = extract<15:8>(v9145)
  t775 = extract<63:56>(v9308)
  t776 = extract<55:48>(v9308)
  t777 = extract<47:40>(v9308)
  t778 = extract<39:32>(v9308)
  t779 = extract<31:24>(v9308)
  t780 = extract<23:16>(v9308)
  t781 = extract<15:8>(v9308)
  t782 = extract<63:56>(v9373)
  t783 = extract<55:48>(v9373)
  t784 = extract<47:40>(v9373)
  t785 = extract<39:32>(v9373)
  t786 = extract<31:24>(v9373)
  t787 = extract<23:16>(v9373)
  t788 = extract<15:8>(v9373)
  t789 = extract<7:0>(v9592)
  t790 = (0x2 * extract<7:0>(v9592))
  t791 = (0x3 * extract<7:0>(v9592))
  t792 = (0x4 * extract<7:0>(v9592))
  t793 = (0x5 * extract<7:0>(v9592))
  t794 = (0x6 * extract<7:0>(v9592))
  t795 = (0x7 * extract<7:0>(v9592))
  t796 = (0x8 * extract<7:0>(v9592))
  t797 = (0x9 * extract<7:0>(v9592))
  t798 = (0xa * extract<7:0>(v9592))
  t799 = (0xb * extract<7:0>(v9592))
  t800 = (0xc * extract<7:0>(v9592))
  t801 = (0xd * extract<7:0>(v9592))
  t802 = (0xe * extract<7:0>(v9592))
  t803 = (0xf * extract<7:0>(v9592))
  t804 = (0x10 * extract<7:0>(v9592))
  t805 = (0x11 * extract<7:0>(v9592))
  t806 = (0x12 * extract<7:0>(v9592))
  t807 = (0x13 * extract<7:0>(v9592))
  t808 = (0x14 * extract<7:0>(v9592))
  t809 = (0x15 * extract<7:0>(v9592))
  t810 = (0x16 * extract<7:0>(v9592))
  t811 = (0x17 * extract<7:0>(v9592))
  t812 = (0x18 * extract<7:0>(v9592))
  t813 = (0x19 * extract<7:0>(v9592))
  t814 = (0x1a * extract<7:0>(v9592))
  t815 = (0x1b * extract<7:0>(v9592))
  t816 = (0x1c * extract<7:0>(v9592))
  t817 = (0x1d * extract<7:0>(v9592))
  t818 = (0x1e * extract<7:0>(v9592))
  t819 = (0x1f * extract<7:0>(v9592))
  t820 = (0x20 * extract<7:0>(v9592))
  t821 = (0x21 * extract<7:0>(v9592))
  t822 = (0x22 * extract<7:0>(v9592))
  t823 = (0x23 * extract<7:0>(v9592))
  t824 = (0x24 * extract<7:0>(v9592))
  t825 = (0x25 * extract<7:0>(v9592))
  t826 = (0x26 * extract<7:0>(v9592))
  t827 = (0x27 * extract<7:0>(v9592))
  t828 = (0x28 * extract<7:0>(v9592))
  t829 = (0x29 * extract<7:0>(v9592))
  t830 = (0x2a * extract<7:0>(v9592))
  t831 = (0x2b * extract<7:0>(v9592))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f7d21: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14221a8df: mov rbp, rsp
    rbp = v2770;

    // 0x14221a8f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14221a8fb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14221a93d: mov rdi, rsi
    rdi = v2874;

    // 0x14221a944: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14221a95a: mov rdx, rcx
    rdx = v2893;

    // 0x14221a96d: imul rsi, rdi
    rsi = v2924;

    // 0x14221a9a5: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14221a9b4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14221a9c1: add rax, rdi
    rax = v3011;

    // 0x14221a9cd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14221a9d6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14221a9e5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14221a9f4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14221aa03: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14221aa0b: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14221aa1a: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14221aa38: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14221aa44: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14221aa50: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14221aa77: imul r13, r10
    r13 = t1;

    // 0x14221aa85: mov rax, r13
    rax = v3195;

    // 0x14221aa88: and rax, rdi
    rax = t2;

    // 0x14221aa8b: lea rdx, [r8 + r13]
    rdx = v3195;

    // 0x14221aa8f: and rdx, rdi
    rdx = t3;

    // 0x14221aa92: mov rsi, r8
    rsi = v3191;

    // 0x14221aa99: mov r12, r13
    r12 = v3195;

    // 0x14221aa9c: shr r12, 0x21
    r12 = t4;

    // 0x14221aaa0: add esi, r12d
    rsi = t5;

    // 0x14221aaad: lea rax, [r8 + r13]
    rax = v3195;

    // 0x14221aab1: add rax, 0xc
    rax = t6;

    // 0x14221aab5: and rax, rdi
    rax = t7;

    // 0x14221aabc: adc r11d, esi
    r11 = t8;

    // 0x14221aabf: shl r11, 0x21
    r11 = t9;

    // 0x14221aac3: or r11, rax
    r11 = t10;

    // 0x14221aacd: mov r9, rsi
    r9 = v3311;

    // 0x14221aad0: sub r9, r11
    r9 = t11;

    // 0x14221aad3: mov rdx, qword ptr [rbp - 8]
    rdx = v2874;

    // 0x14221aad7: imul r9, rdx
    r9 = v3315;

    // 0x14221ab12: mov rax, rdi
    rax = v3342;

    // 0x14221ab23: mov r11b, byte ptr [r9 + r11]
    r11 = t12;

    // 0x14221ab2e: add r10, r8
    r10 = v3418;

    // 0x14221ab52: imul r9, rdx
    r9 = v3464;

    // 0x14221ab85: add r8, rbx
    r8 = v3519;

    // 0x14221aba2: mov r8, rcx
    r8 = v3569;

    // 0x14221aba9: add r8d, r12d
    r8 = t13;

    // 0x14221abac: mov r9, rcx
    r9 = v3569;

    // 0x14221abc3: lea r10, [rcx + r13]
    r10 = v3195;

    // 0x14221abc7: and r10, r15
    r10 = t14;

    // 0x14221abcf: seta al
    rax = t15;

    // 0x14221abd2: lea r9, [rcx + r13]
    r9 = v3195;

    // 0x14221abd6: add r9, 0xc
    r9 = t16;

    // 0x14221abda: and r9, r15
    r9 = t17;

    // 0x14221abe1: adc eax, r8d
    rax = t18;

    // 0x14221abe4: shl rax, 0x21
    rax = t19;

    // 0x14221abe8: or rax, r9
    rax = t20;

    // 0x14221abf5: mov r13, qword ptr [rbp - 0x98]
    r13 = v3109;

    // 0x14221ac00: mov r9d, r11d
    r9 = t21;

    // 0x14221ac03: and r9b, r10b
    r9 = t22;

    // 0x14221ac06: lea r8d, [r11 + r10]
    r8 = t23;

    // 0x14221ac11: mov r14d, r8d
    r14 = t23;

    // 0x14221ac14: lea ebx, [r9 + r9]
    rbx = t24;

    // 0x14221ac18: sub r8b, bl
    r8 = t25;

    // 0x14221ac1b: mov r12, rsi
    r12 = v3311;

    // 0x14221ac1e: sub r12, rax
    r12 = t26;

    // 0x14221ac21: imul r12, rdx
    r12 = v3732;

    // 0x14221ac25: mov r15d, r11d
    r15 = t27;

    // 0x14221ac28: and r15b, 0x1f
    r15 = t28;

    // 0x14221ac2c: and r14b, 0x1f
    r14 = t29;

    // 0x14221ac30: shr r11b, 5
    r11 = t12;

    // 0x14221ac3a: shr r9b, 4
    r9 = t22;

    // 0x14221ac44: and r8b, 0x1f
    r8 = t30;

    // 0x14221ac4b: sbb bl, r9b
    rbx = t31;

    // 0x14221ac4e: shl bl, 5
    rbx = t32;

    // 0x14221ac51: or bl, r8b
    rbx = t33;

    // 0x14221ac54: mov rdx, rcx
    rdx = v3569;

    // 0x14221ac5b: mov r8, rcx
    r8 = v3569;

    // 0x14221ac6b: add rdi, rdx
    rdi = v3837;

    // 0x14221ac82: mov rcx, rsi
    rcx = v3311;

    // 0x14221ac85: add rdi, rdx
    rdi = v3906;

    // 0x14221ac92: imul r8, qword ptr [rbp - 0xb8]
    r8 = t34;

    // 0x14221ac9a: mov r14, qword ptr [rbp - 0x18]
    r14 = v3554;

    // 0x14221aca4: lea edx, [r14 + r8]
    rdx = t35;

    // 0x14221aca8: mov r10, r8
    r10 = v3926;

    // 0x14221acb2: mov r8d, edx
    r8 = t35;

    // 0x14221acb5: sub edx, esi
    rdx = t35;

    // 0x14221acb7: sub edx, esi
    rdx = t35;

    // 0x14221acc5: and r8d, r9d
    r8 = t36;

    // 0x14221acc8: and edx, r9d
    rdx = t37;

    // 0x14221acd4: mov r9d, r10d
    r9 = t38;

    // 0x14221acd7: shr r9d, 0x12
    r9 = t39;

    // 0x14221acec: adc r9w, r14w
    r9 = t40;

    // 0x14221acf0: sub r9d, esi
    r9 = t41;

    // 0x14221acf3: shl r9d, 0x12
    r9 = t42;

    // 0x14221acf7: or r9d, edx
    r9 = t43;

    // 0x14221acfa: mov rbx, rcx
    rbx = v3914;

    // 0x14221ad0b: mov r12, qword ptr [rbp - 0x48]
    r12 = v2816;

    // 0x14221ad19: mov rax, qword ptr [rbp - 0x28]
    rax = v2889;

    // 0x14221ad3b: mov r8, rcx
    r8 = v4134;

    // 0x14221ad3e: mov r9, rcx
    r9 = v4134;

    // 0x14221ad41: xor r8, rdi
    r8 = v4138;

    // 0x14221ad48: mov rcx, r8
    rcx = v4151;

    // 0x14221ad4f: mov rdx, r8
    rdx = v4151;

    // 0x14221ad77: mov rdi, r9
    rdi = v4142;

    // 0x14221ad7a: xor rdi, rsi
    rdi = v4201;

    // 0x14221ad81: mov rcx, rdi
    rcx = v4212;

    // 0x14221ad88: mov r8, rdi
    r8 = v4212;

    // 0x14221ad9c: mov r11, r8
    r11 = v4248;

    // 0x14221ada9: mov rdi, r9
    rdi = v4142;

    // 0x14221adb3: xor rdi, rsi
    rdi = v4261;

    // 0x14221adba: mov rcx, rdi
    rcx = v4283;

    // 0x14221adc1: mov r8, rdi
    r8 = v4283;

    // 0x14221adf3: mov rdx, r10
    rdx = v4112;

    // 0x14221ae0c: mov r8, r9
    r8 = v4142;

    // 0x14221ae0f: xor r8, rdi
    r8 = v4385;

    // 0x14221ae16: mov rcx, r8
    rcx = v4396;

    // 0x14221ae1d: mov r9, r8
    r9 = v4396;

    // 0x14221ae48: mov rsi, r14
    rsi = v4182;

    // 0x14221ae4f: mov r14, rcx
    r14 = v4457;

    // 0x14221ae56: add rsi, rdx
    rsi = v4361;

    // 0x14221ae59: mov r15, rsi
    r15 = v4483;

    // 0x14221ae76: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3195;

    // 0x14221ae7d: mov r9, r13
    r9 = v4512;

    // 0x14221ae80: xor r9, r8
    r9 = t44;

    // 0x14221ae83: imul r9, r8
    r9 = t45;

    // 0x14221ae87: mov rcx, r9
    rcx = v4523;

    // 0x14221ae8a: shr rcx, 0x3c
    rcx = t46;

    // 0x14221ae8e: mov rdi, r9
    rdi = v4523;

    // 0x14221ae91: shr rdi, 0x20
    rdi = t47;

    // 0x14221ae95: shr rdi, cl
    rdi = t48;

    // 0x14221aea5: xor rdi, r9
    rdi = t49;

    // 0x14221aea8: imul rdi, r8
    rdi = t50;

    // 0x14221aeb6: mov r8, r13
    r8 = v4512;

    // 0x14221aeb9: xor r8, rsi
    r8 = t51;

    // 0x14221aebc: imul r8, rsi
    r8 = t52;

    // 0x14221aec0: mov rcx, r8
    rcx = v4584;

    // 0x14221aec3: shr rcx, 0x3c
    rcx = t53;

    // 0x14221aec7: mov r11, r8
    r11 = v4584;

    // 0x14221aeca: shr r11, 0x20
    r11 = t54;

    // 0x14221aece: shr r11, cl
    r11 = t55;

    // 0x14221aed1: xor r11, r8
    r11 = t56;

    // 0x14221aed4: imul r11, rsi
    r11 = t57;

    // 0x14221aed8: xor rdi, r11
    rdi = t58;

    // 0x14221aee5: mov r8, r13
    r8 = v4512;

    // 0x14221aee8: xor r8, rsi
    r8 = t59;

    // 0x14221aeeb: imul r8, rsi
    r8 = t60;

    // 0x14221aeef: mov rcx, r8
    rcx = v4642;

    // 0x14221aef2: shr rcx, 0x3c
    rcx = t61;

    // 0x14221aef6: mov r9, r8
    r9 = v4642;

    // 0x14221aef9: shr r9, 0x20
    r9 = t62;

    // 0x14221aefd: shr r9, cl
    r9 = t63;

    // 0x14221af0a: xor rcx, rdi
    rcx = t64;

    // 0x14221af0d: xor r9, r8
    r9 = t65;

    // 0x14221af10: imul r9, rsi
    r9 = t66;

    // 0x14221af14: xor r9, r11
    r9 = t67;

    // 0x14221af21: xor rdi, r9
    rdi = t68;

    // 0x14221af24: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2953;

    // 0x14221af3a: imul rsi, qword ptr [rbp - 0x40]
    rsi = t69;

    // 0x14221af45: or rdi, rcx
    rdi = t70;

    // 0x14221af4f: sete sil
    rsi = t71;

    // 0x14221af5d: mov r8, r13
    r8 = v4512;

    // 0x14221af60: xor r8, rdi
    r8 = t72;

    // 0x14221af63: imul r8, rdi
    r8 = t73;

    // 0x14221af67: mov rcx, r8
    rcx = v4779;

    // 0x14221af6a: shr rcx, 0x3c
    rcx = t74;

    // 0x14221af6e: mov r9, r8
    r9 = v4779;

    // 0x14221af71: shr r9, 0x20
    r9 = t75;

    // 0x14221af75: shr r9, cl
    r9 = t76;

    // 0x14221af78: xor r9, r8
    r9 = t77;

    // 0x14221af7b: imul r9, rdi
    r9 = t78;

    // 0x14221af7f: xor r9, r11
    r9 = t79;

    // 0x14221af8c: xor rcx, r9
    rcx = t80;

    // 0x14221af9b: sete cl
    rcx = t81;

    // 0x14221af9e: and ecx, esi
    rcx = t82;

    // 0x14221afa4: imul rdx, rcx
    rdx = t83;

    // 0x14221afb8: sub rcx, rdx
    rcx = t84;

    // 0x14221afc5: add rsi, rcx
    rsi = t85;

    // 0x14221afe5: add r10, rdx
    r10 = t86;

    // 0x14221afec: sub rax, rdx
    rax = t87;

    // 0x14221afef: imul rsi, qword ptr [rbp - 8]
    rsi = v4900;

    // 0x14221aff4: add r10, rsi
    r10 = t88;

    // 0x14221affe: sub rax, rsi
    rax = t89;

    // 0x14221b001: mov r8, rax
    r8 = v4978;

    // 0x14221b004: mov r9, qword ptr [rbp - 0x98]
    r9 = v3109;

    // 0x14221b00b: mov rdi, r9
    rdi = v4988;

    // 0x14221b01c: mov rax, rdi
    rax = v4992;

    // 0x14221b022: mov rcx, rax
    rcx = v5003;

    // 0x14221b037: mov rdx, r9
    rdx = v4988;

    // 0x14221b06c: add rax, rcx
    rax = v5008;

    // 0x14221b09b: mov r15, rax
    r15 = v5089;

    // 0x14221b0a2: mov rbx, rax
    rbx = v5089;

    // 0x14221b0ea: mov rsi, rax
    rsi = v5089;

    // 0x14221b177: add rcx, rax
    rcx = v5476;

    // 0x14221b17d: mov rbx, qword ptr [rbp - 8]
    rbx = v2874;

    // 0x14221b181: imul rax, rbx
    rax = v5498;

    // 0x14221b198: mov r13, qword ptr [rbp - 0x10]
    r13 = v2953;

    // 0x14221b1a0: add rdx, rcx
    rdx = v5530;

    // 0x14221b1b4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3195;

    // 0x14221b1bb: xor rdx, rax
    rdx = t90;

    // 0x14221b1be: imul rdx, rax
    rdx = t91;

    // 0x14221b1c2: mov rcx, rdx
    rcx = v5574;

    // 0x14221b1c5: shr rcx, 0x3c
    rcx = t92;

    // 0x14221b1c9: mov rsi, rdx
    rsi = v5574;

    // 0x14221b1cc: shr rsi, 0x20
    rsi = t93;

    // 0x14221b1d0: shr rsi, cl
    rsi = t94;

    // 0x14221b1d3: xor rsi, rdx
    rsi = t95;

    // 0x14221b1d6: imul rsi, rax
    rsi = t96;

    // 0x14221b1da: xor rsi, r11
    rsi = t97;

    // 0x14221b1e7: add rax, rsi
    rax = t98;

    // 0x14221b1f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3163;

    // 0x14221b1f8: mov rdi, r14
    rdi = v5633;

    // 0x14221b1fb: xor rdi, rsi
    rdi = t99;

    // 0x14221b1fe: imul rdi, rsi
    rdi = t100;

    // 0x14221b202: mov rcx, rdi
    rcx = v5644;

    // 0x14221b205: shr rcx, 0x3c
    rcx = t101;

    // 0x14221b209: mov rdx, rdi
    rdx = v5644;

    // 0x14221b20c: shr rdx, 0x20
    rdx = t102;

    // 0x14221b210: shr rdx, cl
    rdx = t103;

    // 0x14221b21d: mov r9, r14
    r9 = v5633;

    // 0x14221b220: xor r9, r8
    r9 = t104;

    // 0x14221b223: imul r9, r8
    r9 = t105;

    // 0x14221b227: mov rcx, r9
    rcx = v5684;

    // 0x14221b22a: shr rcx, 0x3c
    rcx = t106;

    // 0x14221b22e: mov r10, r9
    r10 = v5684;

    // 0x14221b231: shr r10, 0x20
    r10 = t107;

    // 0x14221b235: shr r10, cl
    r10 = t108;

    // 0x14221b238: xor rdx, rdi
    rdx = t109;

    // 0x14221b23b: imul rdx, rsi
    rdx = t110;

    // 0x14221b23f: xor r10, r9
    r10 = t111;

    // 0x14221b242: imul r10, r8
    r10 = t112;

    // 0x14221b246: xor r10, rdx
    r10 = t113;

    // 0x14221b253: xor rdi, r10
    rdi = t114;

    // 0x14221b260: mov r8, r14
    r8 = v5633;

    // 0x14221b263: xor r8, rsi
    r8 = t115;

    // 0x14221b266: imul r8, rsi
    r8 = t116;

    // 0x14221b26a: mov rcx, r8
    rcx = v5762;

    // 0x14221b26d: shr rcx, 0x3c
    rcx = t117;

    // 0x14221b271: mov r9, r8
    r9 = v5762;

    // 0x14221b274: shr r9, 0x20
    r9 = t118;

    // 0x14221b278: shr r9, cl
    r9 = t119;

    // 0x14221b27b: xor r9, r8
    r9 = t120;

    // 0x14221b27e: imul r9, rsi
    r9 = t121;

    // 0x14221b282: xor r9, rdx
    r9 = t122;

    // 0x14221b28f: xor rcx, r9
    rcx = t123;

    // 0x14221b292: imul rax, qword ptr [rbp - 0x20]
    rax = t124;

    // 0x14221b299: or rcx, rdi
    rcx = t125;

    // 0x14221b29c: sete sil
    rsi = t126;

    // 0x14221b2aa: mov r8, r14
    r8 = v5633;

    // 0x14221b2ad: xor r8, rdi
    r8 = t127;

    // 0x14221b2b0: imul r8, rdi
    r8 = t128;

    // 0x14221b2b4: mov rcx, r8
    rcx = v5849;

    // 0x14221b2b7: shr rcx, 0x3c
    rcx = t129;

    // 0x14221b2bb: mov r9, r8
    r9 = v5849;

    // 0x14221b2be: shr r9, 0x20
    r9 = t130;

    // 0x14221b2c2: shr r9, cl
    r9 = t131;

    // 0x14221b2c5: xor r9, r8
    r9 = t132;

    // 0x14221b2c8: imul r9, rdi
    r9 = t133;

    // 0x14221b2cc: xor r9, rdx
    r9 = t134;

    // 0x14221b2e1: sete cl
    rcx = t135;

    // 0x14221b2e4: and ecx, esi
    rcx = t136;

    // 0x14221b2e6: mov r9, rcx
    r9 = v5911;

    // 0x14221b2fa: mov rdi, r14
    rdi = v5633;

    // 0x14221b2fd: xor rdi, rsi
    rdi = t137;

    // 0x14221b300: imul rdi, rsi
    rdi = t138;

    // 0x14221b304: mov rcx, rdi
    rcx = v5942;

    // 0x14221b307: shr rcx, 0x3c
    rcx = t139;

    // 0x14221b30b: mov r8, rdi
    r8 = v5942;

    // 0x14221b30e: shr r8, 0x20
    r8 = t140;

    // 0x14221b312: shr r8, cl
    r8 = t141;

    // 0x14221b315: xor r8, rdi
    r8 = t142;

    // 0x14221b318: imul r8, rsi
    r8 = t143;

    // 0x14221b31c: xor r8, rdx
    r8 = t144;

    // 0x14221b329: add r11, r8
    r11 = t145;

    // 0x14221b333: sub r11, rax
    r11 = t146;

    // 0x14221b336: imul r11, r9
    r11 = t147;

    // 0x14221b344: mov r8, r14
    r8 = v5633;

    // 0x14221b347: xor r8, rdi
    r8 = t148;

    // 0x14221b34a: imul r8, rdi
    r8 = t149;

    // 0x14221b34e: mov rcx, r8
    rcx = v6033;

    // 0x14221b351: shr rcx, 0x3c
    rcx = t150;

    // 0x14221b355: mov rsi, r8
    rsi = v6033;

    // 0x14221b358: shr rsi, 0x20
    rsi = t151;

    // 0x14221b35c: shr rsi, cl
    rsi = t152;

    // 0x14221b35f: add r11, rax
    r11 = t153;

    // 0x14221b362: xor rsi, r8
    rsi = t154;

    // 0x14221b365: imul rsi, rdi
    rsi = t155;

    // 0x14221b373: mov r8, r14
    r8 = v5633;

    // 0x14221b376: xor r8, rdi
    r8 = t156;

    // 0x14221b379: imul r8, rdi
    r8 = t157;

    // 0x14221b37d: mov rcx, r8
    rcx = v6092;

    // 0x14221b380: shr rcx, 0x3c
    rcx = t158;

    // 0x14221b384: mov rax, r8
    rax = v6092;

    // 0x14221b387: shr rax, 0x20
    rax = t159;

    // 0x14221b38b: shr rax, cl
    rax = t160;

    // 0x14221b38e: xor rax, r8
    rax = t161;

    // 0x14221b391: imul rax, rdi
    rax = t162;

    // 0x14221b395: mov r12, qword ptr [rbp - 0x48]
    r12 = v2816;

    // 0x14221b39c: mov r10, rbx
    r10 = v5506;

    // 0x14221b3b3: sub rdx, r11
    rdx = t163;

    // 0x14221b3b6: imul rdx, rcx
    rdx = v6158;

    // 0x14221b3ba: mov r15, rdx
    r15 = v6166;

    // 0x14221b3bd: xor rsi, rax
    rsi = t164;

    // 0x14221b3cc: xor rdi, rsi
    rdi = t165;

    // 0x14221b3cf: setne cl
    rcx = t166;

    // 0x14221b3e3: mov r8, r14
    r8 = v5633;

    // 0x14221b3e6: xor r8, rsi
    r8 = t167;

    // 0x14221b3e9: imul r8, rsi
    r8 = t168;

    // 0x14221b3ed: mov rcx, r8
    rcx = v6219;

    // 0x14221b3f0: shr rcx, 0x3c
    rcx = t169;

    // 0x14221b3f4: mov r9, r8
    r9 = v6219;

    // 0x14221b3f7: shr r9, 0x20
    r9 = t170;

    // 0x14221b3fb: shr r9, cl
    r9 = t171;

    // 0x14221b3fe: xor r9, r8
    r9 = t172;

    // 0x14221b401: imul r9, rsi
    r9 = t173;

    // 0x14221b405: xor r9, rax
    r9 = t174;

    // 0x14221b414: xor rcx, r9
    rcx = t175;

    // 0x14221b417: setne dl
    rdx = t176;

    // 0x14221b421: or rcx, rdi
    rcx = t177;

    // 0x14221b424: sete bl
    rbx = t178;

    // 0x14221b431: mov rdi, r14
    rdi = v5633;

    // 0x14221b434: xor rdi, rsi
    rdi = t179;

    // 0x14221b437: imul rdi, rsi
    rdi = t180;

    // 0x14221b43b: mov rcx, rdi
    rcx = v6315;

    // 0x14221b43e: shr rcx, 0x3c
    rcx = t181;

    // 0x14221b442: mov r8, rdi
    r8 = v6315;

    // 0x14221b445: shr r8, 0x20
    r8 = t182;

    // 0x14221b449: shr r8, cl
    r8 = t183;

    // 0x14221b453: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4709;

    // 0x14221b457: mov r9, qword ptr [rbp - 0x50]
    r9 = v4726;

    // 0x14221b45f: xor r8, rdi
    r8 = t184;

    // 0x14221b462: imul r8, rsi
    r8 = t185;

    // 0x14221b466: mov rsi, r10
    rsi = v6136;

    // 0x14221b469: and sil, bl
    rsi = t186;

    // 0x14221b46c: xor r8, rax
    r8 = t187;

    // 0x14221b47e: setne dl
    rdx = t188;

    // 0x14221b48d: sete bl
    rbx = t189;

    // 0x14221b490: movzx ecx, sil
    rcx = t190;

    // 0x14221b494: and ebx, ecx
    rbx = t191;

    // 0x14221b4a0: mov rdi, r14
    rdi = v5633;

    // 0x14221b4a3: xor rdi, rsi
    rdi = t192;

    // 0x14221b4a6: imul rdi, rsi
    rdi = t193;

    // 0x14221b4aa: mov rcx, rdi
    rcx = v6445;

    // 0x14221b4ad: shr rcx, 0x3c
    rcx = t194;

    // 0x14221b4b1: mov rdx, rdi
    rdx = v6445;

    // 0x14221b4b4: shr rdx, 0x20
    rdx = t195;

    // 0x14221b4b8: shr rdx, cl
    rdx = t196;

    // 0x14221b4bb: xor rdx, rdi
    rdx = t197;

    // 0x14221b4be: imul rdx, rsi
    rdx = t198;

    // 0x14221b4c2: xor rdx, rax
    rdx = t199;

    // 0x14221b4c9: mov rax, rdx
    rax = v6485;

    // 0x14221b4cc: sub rax, r11
    rax = t200;

    // 0x14221b4cf: mov r9, r15
    r9 = v6170;

    // 0x14221b4d2: sub rax, r15
    rax = t201;

    // 0x14221b4df: add rsi, rax
    rsi = t202;

    // 0x14221b4ec: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3569;

    // 0x14221b4f0: mov rax, rdx
    rax = v6535;

    // 0x14221b4f3: xor rax, r15
    rax = v6533;

    // 0x14221b4fa: mov rcx, rax
    rcx = v6546;

    // 0x14221b501: mov r14, rax
    r14 = v6546;

    // 0x14221b515: mov r8, rdx
    r8 = v6535;

    // 0x14221b518: xor r8, rdi
    r8 = v6575;

    // 0x14221b51f: mov rcx, r8
    rcx = v6586;

    // 0x14221b526: mov r10, r8
    r10 = v6586;

    // 0x14221b52d: shr r10, cl
    r10 = v6601;

    // 0x14221b558: mov rdi, rdx
    rdi = v6535;

    // 0x14221b55b: xor rdi, rax
    rdi = v6653;

    // 0x14221b562: mov rcx, rdi
    rcx = v6664;

    // 0x14221b569: mov r10, rdi
    r10 = v6664;

    // 0x14221b58a: imul rsi, rbx
    rsi = t203;

    // 0x14221b58e: lea r15, [r9 + rsi]
    r15 = t204;

    // 0x14221b592: add r15, r11
    r15 = t205;

    // 0x14221b598: mov r12, r13
    r12 = v5538;

    // 0x14221b59e: mov rax, qword ptr [rbp - 0xc8]
    rax = v2803;

    // 0x14221b5a5: add rax, r15
    rax = t206;

    // 0x14221b5a8: neg r15
    r15 = t207;

    // 0x14221b5b7: add rax, r15
    rax = v6747;

    // 0x14221b5cb: mov r8, rdx
    r8 = v6535;

    // 0x14221b5ce: xor r8, rdi
    r8 = v6797;

    // 0x14221b5d5: mov rcx, r8
    rcx = v6808;

    // 0x14221b5dc: mov r13, r8
    r13 = v6808;

    // 0x14221b606: mov r13, rdi
    r13 = v6879;

    // 0x14221b613: mov r8, rdx
    r8 = v6535;

    // 0x14221b616: xor r8, rdi
    r8 = v6883;

    // 0x14221b61d: mov rcx, r8
    rcx = v6894;

    // 0x14221b624: mov rdx, r8
    rdx = v6894;

    // 0x14221b643: mov rcx, rdx
    rcx = v6943;

    // 0x14221b646: sub rcx, r11
    rcx = t208;

    // 0x14221b649: mov r14, r9
    r14 = v6513;

    // 0x14221b64c: sub rcx, r9
    rcx = t209;

    // 0x14221b64f: sub rcx, rsi
    rcx = t210;

    // 0x14221b652: sub rcx, r15
    rcx = v6981;

    // 0x14221b65f: add r8, rcx
    r8 = t211;

    // 0x14221b662: mov r10, qword ptr [rbp - 0x18]
    r10 = v4457;

    // 0x14221b66d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4142;

    // 0x14221b67e: xor rdi, r9
    rdi = v7029;

    // 0x14221b685: mov rcx, rdi
    rcx = v7038;

    // 0x14221b68c: mov rdx, rdi
    rdx = v7038;

    // 0x14221b6a5: mov rcx, rdx
    rcx = v7078;

    // 0x14221b6a8: sub rcx, r11
    rcx = t212;

    // 0x14221b6ab: sub rcx, r14
    rcx = t213;

    // 0x14221b6ae: sub rcx, rsi
    rcx = t214;

    // 0x14221b6b1: sub rcx, r15
    rcx = v7114;

    // 0x14221b6b8: mov r11, r13
    r11 = v6925;

    // 0x14221b6bb: add rax, r8
    rax = v6780;

    // 0x14221b6be: sub rcx, r8
    rcx = v7122;

    // 0x14221b6cb: add rdx, rcx
    rdx = t215;

    // 0x14221b6d2: add rdx, rax
    rdx = v7136;

    // 0x14221b6e6: mov r12, qword ptr [rbp - 0x48]
    r12 = v2816;

    // 0x14221b6fa: mov r9, qword ptr [rbp - 0x40]
    r9 = v2990;

    // 0x14221b6fe: mov r10, qword ptr [rbp - 0x68]
    r10 = v3150;

    // 0x14221b702: sub r10, r9
    r10 = t216;

    // 0x14221b70f: add r10, rsi
    r10 = t217;

    // 0x14221b712: imul r10, qword ptr [rbp - 0x20]
    r10 = t218;

    // 0x14221b717: mov rdx, rsi
    rdx = v7218;

    // 0x14221b71a: sub rdx, r10
    rdx = t219;

    // 0x14221b71d: mov r13, qword ptr [rbp - 0x88]
    r13 = v5911;

    // 0x14221b724: imul rdx, r13
    rdx = t220;

    // 0x14221b728: lea rcx, [r10 + rdx]
    rcx = t221;

    // 0x14221b72c: neg rcx
    rcx = t222;

    // 0x14221b72f: mov rdi, rcx
    rdi = v7250;

    // 0x14221b732: sub rdi, r9
    rdi = t223;

    // 0x14221b735: add rax, rdi
    rax = t224;

    // 0x14221b738: mov r14, qword ptr [rbp - 0x90]
    r14 = v6138;

    // 0x14221b73f: imul rax, r14
    rax = v7268;

    // 0x14221b743: sub rcx, rax
    rcx = t225;

    // 0x14221b746: add rcx, rsi
    rcx = t226;

    // 0x14221b756: add rsi, rdi
    rsi = t227;

    // 0x14221b763: imul rdi, r9
    rdi = t228;

    // 0x14221b767: add rdi, rcx
    rdi = t229;

    // 0x14221b76a: mov r15, rbx
    r15 = v6427;

    // 0x14221b771: imul rdi, rbx
    rdi = t230;

    // 0x14221b775: mov r8, r11
    r8 = v7134;

    // 0x14221b778: mov rbx, r11
    rbx = v7134;

    // 0x14221b77f: mov r11, qword ptr [rbp - 8]
    r11 = v6763;

    // 0x14221b783: or r8, r11
    r8 = v7361;

    // 0x14221b78a: sub rcx, rdi
    rcx = t231;

    // 0x14221b791: sub rsi, rax
    rsi = t232;

    // 0x14221b794: sub rsi, rdi
    rsi = t233;

    // 0x14221b797: sub rsi, rcx
    rsi = v7401;

    // 0x14221b7a4: add r8, rsi
    r8 = t234;

    // 0x14221b7a7: add r10, r9
    r10 = t235;

    // 0x14221b7aa: add r10, rdx
    r10 = t236;

    // 0x14221b7ad: add r10, rax
    r10 = t237;

    // 0x14221b7b0: add r10, rdi
    r10 = t238;

    // 0x14221b7b3: add r10, rcx
    r10 = v7451;

    // 0x14221b7c0: add rax, r10
    rax = t239;

    // 0x14221b7c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7009;

    // 0x14221b7cb: add rax, r8
    rax = v7469;

    // 0x14221b7df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2889;

    // 0x14221b7e3: mov rax, qword ptr [rbp - 0x70]
    rax = v3019;

    // 0x14221b7e7: sub rax, rdx
    rax = t240;

    // 0x14221b7ea: sub rax, rcx
    rax = t241;

    // 0x14221b7ed: mov rsi, rax
    rsi = v7523;

    // 0x14221b7fa: add rax, rsi
    rax = t242;

    // 0x14221b800: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4828;

    // 0x14221b807: or rsi, qword ptr [rbp - 0x108]
    rsi = t243;

    // 0x14221b80e: setne r8b
    r8 = t244;

    // 0x14221b822: or r8, r13
    r8 = t245;

    // 0x14221b829: mov r13, r14
    r13 = v7276;

    // 0x14221b82c: or r13, r15
    r13 = t246;

    // 0x14221b82f: or r13, r8
    r13 = t247;

    // 0x14221b832: mov r9, r13
    r9 = v7606;

    // 0x14221b835: or r9, r11
    r9 = v7613;

    // 0x14221b838: or r9, rbx
    r9 = v7615;

    // 0x14221b83b: mov rcx, r9
    rcx = v7622;

    // 0x14221b83e: or rcx, rdi
    rcx = v7629;

    // 0x14221b841: mov r15, rdi
    r15 = v7477;

    // 0x14221b844: imul rax, rcx
    rax = t248;

    // 0x14221b848: mov rdi, rcx
    rdi = v7631;

    // 0x14221b84b: add rdx, rax
    rdx = t249;

    // 0x14221b85f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3044;

    // 0x14221b880: imul rcx, rdi
    rcx = t250;

    // 0x14221b888: add rdx, rcx
    rdx = t251;

    // 0x14221b89c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3057;

    // 0x14221b8a0: sub rdx, rax
    rdx = t252;

    // 0x14221b8ad: add rcx, rdx
    rcx = t253;

    // 0x14221b8bd: imul rcx, rdi
    rcx = t254;

    // 0x14221b8c1: add rdx, rcx
    rdx = t255;

    // 0x14221b8c8: mov rax, qword ptr [rbp - 0xf8]
    rax = v6195;

    // 0x14221b8cf: or rax, qword ptr [rbp - 0x150]
    rax = v7800;

    // 0x14221b8d6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6282;

    // 0x14221b8dd: or rcx, rax
    rcx = t256;

    // 0x14221b8e0: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6405;

    // 0x14221b8e7: or rbx, rcx
    rbx = t257;

    // 0x14221b8f8: mov r10, qword ptr [rbp - 0x148]
    r10 = v3096;

    // 0x14221b8ff: imul rcx, r10
    rcx = t258;

    // 0x14221b903: or rbx, qword ptr [rbp - 0x10]
    rbx = v7820;

    // 0x14221b907: imul rbx, r10
    rbx = t259;

    // 0x14221b919: imul r8, rbx
    r8 = t260;

    // 0x14221b91d: add r8, rcx
    r8 = t261;

    // 0x14221b920: imul rbx, rax
    rbx = t262;

    // 0x14221b92e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4142;

    // 0x14221b935: mov rdx, r11
    rdx = v7870;

    // 0x14221b938: xor rdx, rdi
    rdx = v7868;

    // 0x14221b93f: mov rcx, rdx
    rcx = v7881;

    // 0x14221b946: mov rax, rdx
    rax = v7881;

    // 0x14221b95c: xor r11, rax
    r11 = v7917;

    // 0x14221b963: mov rcx, r11
    rcx = v7926;

    // 0x14221b96a: mov rsi, r11
    rsi = v7926;

    // 0x14221b988: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3926;

    // 0x14221b98f: mov edx, esi
    rdx = t263;

    // 0x14221b991: shl edx, cl
    rdx = t264;

    // 0x14221b997: xor edx, esi
    rdx = t265;

    // 0x14221b999: mov esi, edx
    rsi = t265;

    // 0x14221b99d: shr esi, cl
    rsi = t266;

    // 0x14221b99f: xor esi, edx
    rsi = t267;

    // 0x14221b9a1: mov r11, r10
    r11 = v7831;

    // 0x14221b9a4: sub r11, rsi
    r11 = t268;

    // 0x14221b9a7: imul r11, r14
    r11 = t269;

    // 0x14221b9ab: add r11, rbx
    r11 = t270;

    // 0x14221b9b7: mov r10, qword ptr [rbp - 0x140]
    r10 = v3689;

    // 0x14221b9c3: mov r14, r15
    r14 = v7638;

    // 0x14221b9ca: add r11, r8
    r11 = v7856;

    // 0x14221b9e5: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3195;

    // 0x14221b9ec: mov r8, r15
    r8 = v8122;

    // 0x14221b9ef: xor r8, rsi
    r8 = t271;

    // 0x14221b9f2: imul r8, rsi
    r8 = t272;

    // 0x14221b9f6: mov rcx, r8
    rcx = v8133;

    // 0x14221b9f9: shr rcx, 0x3c
    rcx = t273;

    // 0x14221b9fd: mov rbx, r8
    rbx = v8133;

    // 0x14221ba00: shr rbx, 0x20
    rbx = t274;

    // 0x14221ba04: shr rbx, cl
    rbx = t275;

    // 0x14221ba15: xor r8d, ebx
    r8 = t276;

    // 0x14221ba18: imul esi, r8d
    rsi = t277;

    // 0x14221ba26: mov rbx, r15
    rbx = v8122;

    // 0x14221ba29: xor rbx, rax
    rbx = t278;

    // 0x14221ba2c: imul rbx, rax
    rbx = t279;

    // 0x14221ba30: mov rcx, rbx
    rcx = v8192;

    // 0x14221ba33: shr rcx, 0x3c
    rcx = t280;

    // 0x14221ba37: mov r8, rbx
    r8 = v8192;

    // 0x14221ba3a: shr r8, 0x20
    r8 = t281;

    // 0x14221ba3e: shr r8, cl
    r8 = t282;

    // 0x14221ba41: xor ebx, r8d
    rbx = t283;

    // 0x14221ba44: imul eax, ebx
    rax = t284;

    // 0x14221ba47: xor eax, esi
    rax = t285;

    // 0x14221ba49: xor al, 0x3d
    rax = t286;

    // 0x14221ba4b: add al, 0xde
    rax = t287;

    // 0x14221ba4d: mov ecx, eax
    rcx = t288;

    // 0x14221ba52: add r10, rdx
    r10 = v8164;

    // 0x14221ba5a: add rdi, r10
    rdi = v8275;

    // 0x14221ba5d: sub rdx, r10
    rdx = v8164;

    // 0x14221ba6a: mov rax, qword ptr [rbp - 0x98]
    rax = v3109;

    // 0x14221ba75: add rax, rdx
    rax = v8287;

    // 0x14221ba78: mov rsi, rax
    rsi = v8303;

    // 0x14221ba83: add rdi, rsi
    rdi = v8313;

    // 0x14221ba86: sub rdx, rsi
    rdx = v8287;

    // 0x14221ba89: mov r10, qword ptr [rbp - 0x110]
    r10 = v5448;

    // 0x14221ba90: add r10, rdx
    r10 = v8333;

    // 0x14221ba93: imul r10, qword ptr [rbp - 0x90]
    r10 = v8335;

    // 0x14221ba9b: add rcx, rdx
    rcx = v8325;

    // 0x14221baa1: imul rcx, qword ptr [rbp - 0x38]
    rcx = t289;

    // 0x14221baa6: lea r8, [r10 + rcx]
    r8 = t290;

    // 0x14221baaa: add r10, rsi
    r10 = v8343;

    // 0x14221bab0: sub rax, rcx
    rax = t291;

    // 0x14221bab3: add rdi, r8
    rdi = v8367;

    // 0x14221bab6: sub rdx, r8
    rdx = t292;

    // 0x14221bac3: add rcx, rax
    rcx = t293;

    // 0x14221bacb: add rdi, rcx
    rdi = v8393;

    // 0x14221bace: sub rax, rcx
    rax = v8385;

    // 0x14221bad1: sub rdx, rcx
    rdx = v8401;

    // 0x14221bad9: add rdi, rax
    rdi = v8423;

    // 0x14221badc: sub rdx, rax
    rdx = v8439;

    // 0x14221bae9: add rcx, rdx
    rcx = t294;

    // 0x14221baf0: add rcx, rdi
    rcx = v8451;

    // 0x14221baf3: mov r8, qword ptr [rbp - 0x158]
    r8 = v3070;

    // 0x14221bafa: mov eax, r8d
    rax = t295;

    // 0x14221bafd: and eax, 0x730ea081
    rax = t296;

    // 0x14221bb02: add rax, rax
    rax = t297;

    // 0x14221bb0a: lea rdi, [r8 + rsi]
    rdi = t298;

    // 0x14221bb18: and rdi, rbx
    rdi = t299;

    // 0x14221bb1b: neg rax
    rax = t300;

    // 0x14221bb1e: lea rdx, [r8 + rax]
    rdx = t301;

    // 0x14221bb22: add rdx, 0x730ea081
    rdx = t302;

    // 0x14221bb29: and rdx, rbx
    rdx = t303;

    // 0x14221bb2c: mov rax, r8
    rax = v8489;

    // 0x14221bb2f: shr rax, 0x21
    rax = t304;

    // 0x14221bb33: shr r8, 0x20
    r8 = t305;

    // 0x14221bb37: and r8d, 0x7f855d6c
    r8 = t306;

    // 0x14221bb43: seta bl
    rbx = t307;

    // 0x14221bb46: mov r10, qword ptr [rbp - 0x138]
    r10 = v4959;

    // 0x14221bb4d: mov r15, qword ptr [rbp - 0x130]
    r15 = v5065;

    // 0x14221bb54: mov r12, qword ptr [rbp - 0x120]
    r12 = v5544;

    // 0x14221bb5f: or ebx, r8d
    rbx = t308;

    // 0x14221bb65: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x14221bb6c: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7166;

    // 0x14221bb77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7483;

    // 0x14221bb80: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7646;

    // 0x14221bb89: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7719;

    // 0x14221bb92: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7781;

    // 0x14221bbab: adc eax, 0
    rax = t309;

    // 0x14221bbae: sub eax, ebx
    rax = t310;

    // 0x14221bbb0: add eax, 0x7fc2aeb6
    rax = t311;

    // 0x14221bbb5: shl rax, 0x21
    rax = t312;

    // 0x14221bbb9: or rax, rdx
    rax = t313;

    // 0x14221bbbc: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3111;

    // 0x14221bbc3: sub rcx, rax
    rcx = t314;

    // 0x14221bbc6: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7644;

    // 0x14221bbca: imul rcx, rdi
    rcx = t315;

    // 0x14221bbce: add rcx, rax
    rcx = t316;

    // 0x14221bbe3: mov r8, qword ptr [rbp - 0x48]
    r8 = v2816;

    // 0x14221bbea: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3124;

    // 0x14221bbf1: sub rsi, rcx
    rsi = t317;

    // 0x14221bbfe: add rdx, rsi
    rdx = t318;

    // 0x14221bc01: imul rdx, rdi
    rdx = t319;

    // 0x14221bc12: add rsi, rdx
    rsi = t320;

    // 0x14221bc2b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3137;

    // 0x14221bc48: add rsi, rdx
    rsi = v8857;

    // 0x14221bc5d: add r9, rdx
    r9 = v8881;

    // 0x14221bc64: add r9, rsi
    r9 = v8871;

    // 0x14221bc67: mov rdi, r8
    rdi = v8789;

    // 0x14221bc72: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3926;

    // 0x14221bc79: mov edx, r8d
    rdx = t321;

    // 0x14221bc7c: shl edx, cl
    rdx = t322;

    // 0x14221bc7e: xor edx, r8d
    rdx = t323;

    // 0x14221bc89: mov esi, edx
    rsi = t323;

    // 0x14221bc8b: shr esi, cl
    rsi = t324;

    // 0x14221bc8d: xor esi, edx
    rsi = t325;

    // 0x14221bc8f: mov rcx, rdi
    rcx = v8909;

    // 0x14221bc98: mov edx, esi
    rdx = t325;

    // 0x14221bc9a: shl edx, cl
    rdx = t326;

    // 0x14221bca4: xor edx, esi
    rdx = t327;

    // 0x14221bca6: rol edx, 0x1e
    rdx = t328;

    // 0x14221bcb3: imul rcx, rdx
    rcx = t329;

    // 0x14221bcb7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3176;

    // 0x14221bcbe: sub rdx, rax
    rdx = t330;

    // 0x14221bcc1: imul r13, rdx
    r13 = t331;

    // 0x14221bcc5: add rax, r13
    rax = t332;

    // 0x14221bcc8: sub rcx, rax
    rcx = t333;

    // 0x14221bccb: mov r9, qword ptr [rbp - 8]
    r9 = v6763;

    // 0x14221bcd3: add r13, rcx
    r13 = v9051;

    // 0x14221bcd6: sub rdx, r13
    rdx = t334;

    // 0x14221bcd9: mov rsi, r8
    rsi = v8928;

    // 0x14221bcdc: sub rsi, rax
    rsi = t335;

    // 0x14221bcdf: add rax, rcx
    rax = v9055;

    // 0x14221bce2: sub rsi, rcx
    rsi = v9095;

    // 0x14221bce5: mov r11, qword ptr [rbp - 0x30]
    r11 = v7134;

    // 0x14221bced: add rax, rdx
    rax = v9103;

    // 0x14221bcf0: sub rsi, rdx
    rsi = v9111;

    // 0x14221bcf7: add rsi, rax
    rsi = v9125;

    // 0x14221bd02: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5991;

    // 0x14221bd09: imul rdi, qword ptr [rbp - 0x88]
    rdi = t336;

    // 0x14221bd11: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2803;

    // 0x14221bd18: lea rdx, [r8 + rdi]
    rdx = t337;

    // 0x14221bd26: sub rax, rdx
    rax = t338;

    // 0x14221bd29: mov rcx, rax
    rcx = v9176;

    // 0x14221bd2c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6427;

    // 0x14221bd30: imul rcx, rbx
    rcx = t339;

    // 0x14221bd34: add rdi, rcx
    rdi = t340;

    // 0x14221bd41: sub rsi, rdi
    rsi = t341;

    // 0x14221bd48: mov r9, qword ptr [rbp - 0x50]
    r9 = v6943;

    // 0x14221bd4c: sub r9, rdi
    r9 = t342;

    // 0x14221bd4f: sub r9, rsi
    r9 = v9216;

    // 0x14221bd5c: add rdi, r9
    rdi = t343;

    // 0x14221bd63: sub rax, rcx
    rax = t344;

    // 0x14221bd66: add rcx, rdx
    rcx = t345;

    // 0x14221bd69: sub rax, rsi
    rax = v9246;

    // 0x14221bd6c: add rcx, rsi
    rcx = v9254;

    // 0x14221bd6f: sub rax, rdi
    rax = v9262;

    // 0x14221bd72: add rcx, rdi
    rcx = v9270;

    // 0x14221bd7f: add rdx, rcx
    rdx = t346;

    // 0x14221bd86: add rdx, rax
    rdx = v9296;

    // 0x14221bd91: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6485;

    // 0x14221bd95: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7078;

    // 0x14221bd99: sub rdx, rcx
    rdx = t347;

    // 0x14221bda6: add rax, rdx
    rax = t348;

    // 0x14221bdad: add rcx, r8
    rcx = t349;

    // 0x14221bdb0: mov rdx, rcx
    rdx = v9353;

    // 0x14221bdbd: add rcx, rdx
    rcx = t350;

    // 0x14221bdc0: add rcx, rax
    rcx = v9365;

    // 0x14221bdd5: mov r8, qword ptr [rbp - 0x28]
    r8 = v7579;

    // 0x14221bdd9: imul rax, r8
    rax = t351;

    // 0x14221bde7: add rcx, rax
    rcx = t352;

    // 0x14221bdea: imul rcx, qword ptr [rbp - 0x90]
    rcx = v9402;

    // 0x14221bdf2: sub rax, rcx
    rax = t353;

    // 0x14221bdff: lea rsi, [rax + rdx]
    rsi = t354;

    // 0x14221be03: imul rsi, rbx
    rsi = t355;

    // 0x14221be11: imul r8, rdi
    r8 = t356;

    // 0x14221be15: sub rax, rsi
    rax = t357;

    // 0x14221be18: add rdi, rax
    rdi = t358;

    // 0x14221be20: sub rax, rdi
    rax = v9436;

    // 0x14221be23: add rax, rdx
    rax = t359;

    // 0x14221be2a: add r8, qword ptr [rbp - 0xd0]
    r8 = t360;

    // 0x14221be31: add r8, rcx
    r8 = t361;

    // 0x14221be34: add r8, rsi
    r8 = t362;

    // 0x14221be37: add r8, rdi
    r8 = v9492;

    // 0x14221be3a: add r8, rax
    r8 = v9500;

    // 0x14221be47: add rax, r8
    rax = t363;

    // 0x14221be4a: add rax, r15
    rax = t364;

    // 0x14221be54: pop rbp
    rbp = v2057;

    // 0x1403f2637: mov rsp, r12
    rsp = v8622;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8637;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8650;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8663;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8676;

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
    r9 = v8106;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8481;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8768;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8832;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8901;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9145;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f2647: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14040ba5b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f7d32: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f7d43: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14221a8de: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14221a8e9: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x14221a8f4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb0;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x8e;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0x73;
    *(uint8_t*)0x7fff001fed6a = 0x8a;
    *(uint8_t*)0x7fff001fed69 = 0x91;
    *(uint64_t*)0x7fff001fed68 = v2803;

    // 0x14221a91c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x235b712125890c21;

    // 0x14221a923: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2844;

    // 0x14221a936: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x235b712125890c22;

    // 0x14221a940: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x14221a956: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x14221a97e: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcf279e5c956bc08a;

    // 0x14221a9aa: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v2990;

    // 0x14221a9b9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t456;
    *(uint8_t*)0x7fff001fedc6 = t457;
    *(uint8_t*)0x7fff001fedc5 = t458;
    *(uint8_t*)0x7fff001fedc4 = t459;
    *(uint8_t*)0x7fff001fedc3 = t460;
    *(uint8_t*)0x7fff001fedc2 = t461;
    *(uint8_t*)0x7fff001fedc1 = t462;
    *(uint64_t*)0x7fff001fedc0 = v3019;

    // 0x14221a9c9: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3044;

    // 0x14221a9d2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t463;
    *(uint8_t*)0x7fff001fedb6 = t464;
    *(uint8_t*)0x7fff001fedb5 = t465;
    *(uint8_t*)0x7fff001fedb4 = t466;
    *(uint8_t*)0x7fff001fedb3 = t467;
    *(uint8_t*)0x7fff001fedb2 = t468;
    *(uint8_t*)0x7fff001fedb1 = t469;
    *(uint64_t*)0x7fff001fedb0 = v3057;

    // 0x14221a9de: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t470;
    *(uint8_t*)0x7fff001fecde = t471;
    *(uint8_t*)0x7fff001fecdd = t472;
    *(uint8_t*)0x7fff001fecdc = t473;
    *(uint8_t*)0x7fff001fecdb = t474;
    *(uint8_t*)0x7fff001fecda = t475;
    *(uint8_t*)0x7fff001fecd9 = t476;
    *(uint64_t*)0x7fff001fecd8 = v3070;

    // 0x14221a9ed: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3083;

    // 0x14221a9fc: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t477;
    *(uint8_t*)0x7fff001fecee = t478;
    *(uint8_t*)0x7fff001feced = t479;
    *(uint8_t*)0x7fff001fecec = t480;
    *(uint8_t*)0x7fff001feceb = t481;
    *(uint8_t*)0x7fff001fecea = t482;
    *(uint8_t*)0x7fff001fece9 = t483;
    *(uint64_t*)0x7fff001fece8 = v3096;

    // 0x14221aa13: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t484;
    *(uint8_t*)0x7fff001fecd6 = t485;
    *(uint8_t*)0x7fff001fecd5 = t486;
    *(uint8_t*)0x7fff001fecd4 = t487;
    *(uint8_t*)0x7fff001fecd3 = t488;
    *(uint8_t*)0x7fff001fecd2 = t489;
    *(uint8_t*)0x7fff001fecd1 = t490;
    *(uint64_t*)0x7fff001fecd0 = v3111;

    // 0x14221aa22: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t491;
    *(uint8_t*)0x7fff001fecce = t492;
    *(uint8_t*)0x7fff001feccd = t493;
    *(uint8_t*)0x7fff001feccc = t494;
    *(uint8_t*)0x7fff001feccb = t495;
    *(uint8_t*)0x7fff001fecca = t496;
    *(uint8_t*)0x7fff001fecc9 = t497;
    *(uint64_t*)0x7fff001fecc8 = v3124;

    // 0x14221aa31: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3137;

    // 0x14221aa40: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t498;
    *(uint8_t*)0x7fff001fedce = t499;
    *(uint8_t*)0x7fff001fedcd = t500;
    *(uint8_t*)0x7fff001fedcc = t501;
    *(uint8_t*)0x7fff001fedcb = t502;
    *(uint8_t*)0x7fff001fedca = t503;
    *(uint8_t*)0x7fff001fedc9 = t504;
    *(uint64_t*)0x7fff001fedc8 = v3150;

    // 0x14221aa4c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t505;
    *(uint8_t*)0x7fff001fedd6 = t506;
    *(uint8_t*)0x7fff001fedd5 = t507;
    *(uint8_t*)0x7fff001fedd4 = t508;
    *(uint8_t*)0x7fff001fedd3 = t509;
    *(uint8_t*)0x7fff001fedd2 = t510;
    *(uint8_t*)0x7fff001fedd1 = t511;
    *(uint64_t*)0x7fff001fedd0 = v3163;

    // 0x14221aa58: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v3176;

    // 0x14221aaa0: add esi, r12d
    *(bytes<0>*)<sym> = t519;

    // 0x14221aaa6: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221aab8: cmp rax, 0xc
    *(bytes<0>*)<sym> = t520;

    // 0x14221aabc: adc r11d, esi
    *(bytes<0>*)<sym> = t521;

    // 0x14221aae5: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3109;

    // 0x14221ab19: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3375;

    // 0x14221ab1d: cmp r10, rbx
    *(bytes<0>*)<sym> = v3359;

    // 0x14221ab3b: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xb7;
    *(uint8_t*)0x7fff001fedee = 0x74;
    *(uint8_t*)0x7fff001feded = 0x8;
    *(uint8_t*)0x7fff001fedec = 0xb0;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0xbb;
    *(uint8_t*)0x7fff001fede9 = 0xa5;
    *(uint64_t*)0x7fff001fede8 = v2816;

    // 0x14221ab7d: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x14221ab90: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3554;

    // 0x14221aba9: add r8d, r12d
    *(bytes<0>*)<sym> = t519;

    // 0x14221abbc: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t522;
    *(uint8_t*)0x7fff001fed96 = t523;
    *(uint8_t*)0x7fff001fed95 = t524;
    *(uint8_t*)0x7fff001fed94 = t525;
    *(uint8_t*)0x7fff001fed93 = t526;
    *(uint8_t*)0x7fff001fed92 = t527;
    *(uint8_t*)0x7fff001fed91 = t528;
    *(uint64_t*)0x7fff001fed90 = v3195;

    // 0x14221abcc: cmp r9, r10
    *(bytes<0>*)<sym> = t529;

    // 0x14221abdd: cmp r9, 0xc
    *(bytes<0>*)<sym> = t530;

    // 0x14221abe1: adc eax, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x14221ac00: mov r9d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x14221ac06: lea r8d, [r11 + r10]
    *(bytes<0>*)<sym> = t532;

    // 0x14221ac0a: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3689;

    // 0x14221ac14: lea ebx, [r9 + r9]
    *(bytes<0>*)<sym> = t533;

    // 0x14221ac25: mov r15d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x14221ac3e: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221ac48: cmp r14b, r8b
    *(bytes<0>*)<sym> = t534;

    // 0x14221ac57: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3569;

    // 0x14221ac75: cmp rdi, r8
    *(bytes<0>*)<sym> = v3869;

    // 0x14221aca4: lea edx, [r14 + r8]
    *(bytes<0>*)<sym> = t535;

    // 0x14221acab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t536;
    *(uint8_t*)0x7fff001fed86 = t537;
    *(uint8_t*)0x7fff001fed85 = t538;
    *(uint8_t*)0x7fff001fed84 = t539;
    *(uint8_t*)0x7fff001fed83 = t540;
    *(uint8_t*)0x7fff001fed82 = t541;
    *(uint8_t*)0x7fff001fed81 = t542;
    *(uint64_t*)0x7fff001fed80 = v3926;

    // 0x14221acc5: and r8d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x14221acc8: and edx, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x14221acd4: mov r9d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x14221acd7: shr r9d, 0x12
    *(bytes<0>*)<sym> = t545;

    // 0x14221acde: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221ace9: cmp r8d, r11d
    *(bytes<0>*)<sym> = v3986;

    // 0x14221acf0: sub r9d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14221acf3: shl r9d, 0x12
    *(bytes<0>*)<sym> = t547;

    // 0x14221acf7: or r9d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x14221acfd: mov dword ptr [rdi + rcx], r9d
    *(uint8_t*)0x7fff001fed5b = t549;
    *(uint8_t*)0x7fff001fed5a = t550;
    *(uint8_t*)0x7fff001fed59 = t551;
    *(uint32_t*)0x7fff001fed58 = v4084;

    // 0x14221adac: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4142;

    // 0x14221ade2: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4259;

    // 0x14221ae3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6a58a7141a13820;

    // 0x14221ae52: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4457;

    // 0x14221af2c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4709;

    // 0x14221af3f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t552;
    *(uint8_t*)0x7fff001fede6 = t553;
    *(uint8_t*)0x7fff001fede5 = t554;
    *(uint8_t*)0x7fff001fede4 = t555;
    *(uint8_t*)0x7fff001fede3 = t556;
    *(uint8_t*)0x7fff001fede2 = t557;
    *(uint8_t*)0x7fff001fede1 = t558;
    *(uint64_t*)0x7fff001fede0 = v4726;

    // 0x14221af48: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t559;
    *(uint8_t*)0x7fff001fed2e = t560;
    *(uint8_t*)0x7fff001fed2d = t561;
    *(uint8_t*)0x7fff001fed2c = t562;
    *(uint8_t*)0x7fff001fed2b = t563;
    *(uint8_t*)0x7fff001fed2a = t564;
    *(uint8_t*)0x7fff001fed29 = t565;
    *(uint64_t*)0x7fff001fed28 = v4748;

    // 0x14221af8f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t566;
    *(uint8_t*)0x7fff001fed36 = t567;
    *(uint8_t*)0x7fff001fed35 = t568;
    *(uint8_t*)0x7fff001fed34 = t569;
    *(uint8_t*)0x7fff001fed33 = t570;
    *(uint8_t*)0x7fff001fed32 = t571;
    *(uint8_t*)0x7fff001fed31 = t572;
    *(uint64_t*)0x7fff001fed30 = v4828;

    // 0x14221af9e: and ecx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x14221afa0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t574;
    *(uint8_t*)0x7fff001fee16 = t575;
    *(uint8_t*)0x7fff001fee15 = t576;
    *(uint8_t*)0x7fff001fee14 = t577;
    *(uint8_t*)0x7fff001fee13 = t578;
    *(uint8_t*)0x7fff001fee12 = t579;
    *(uint8_t*)0x7fff001fee11 = t580;
    *(uint64_t*)0x7fff001fee10 = v4851;

    // 0x14221aff7: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t581;
    *(uint8_t*)0x7fff001fecfe = t582;
    *(uint8_t*)0x7fff001fecfd = t583;
    *(uint8_t*)0x7fff001fecfc = t584;
    *(uint8_t*)0x7fff001fecfb = t585;
    *(uint8_t*)0x7fff001fecfa = t586;
    *(uint8_t*)0x7fff001fecf9 = t587;
    *(uint64_t*)0x7fff001fecf8 = v4959;

    // 0x14221b058: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5065;

    // 0x14221b0b1: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b0ba: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b0f9: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b0ff: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b114: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b120: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221b14a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xeb;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0x40;
    *(uint8_t*)0x7fff001fed24 = 0x64;
    *(uint8_t*)0x7fff001fed23 = 0x2f;
    *(uint8_t*)0x7fff001fed22 = 0x32;
    *(uint8_t*)0x7fff001fed21 = 0x5f;
    *(uint64_t*)0x7fff001fed20 = v5448;

    // 0x14221b1a3: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xeb;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x40;
    *(uint8_t*)0x7fff001fed14 = 0x64;
    *(uint8_t*)0x7fff001fed13 = 0x2f;
    *(uint8_t*)0x7fff001fed12 = 0x32;
    *(uint8_t*)0x7fff001fed11 = 0x5f;
    *(uint64_t*)0x7fff001fed10 = v5544;

    // 0x14221b2d9: cmp r9, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x14221b2e4: and ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x14221b2e9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t594;
    *(uint8_t*)0x7fff001fedaa = t595;
    *(uint8_t*)0x7fff001feda9 = t596;
    *(uint64_t*)0x7fff001feda8 = v5911;

    // 0x14221b32c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t597;
    *(uint8_t*)0x7fff001fed1e = t598;
    *(uint8_t*)0x7fff001fed1d = t599;
    *(uint8_t*)0x7fff001fed1c = t600;
    *(uint8_t*)0x7fff001fed1b = t601;
    *(uint8_t*)0x7fff001fed1a = t602;
    *(uint8_t*)0x7fff001fed19 = t603;
    *(uint64_t*)0x7fff001fed18 = v5991;

    // 0x14221b3a2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6138;

    // 0x14221b3d2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6195;

    // 0x14221b41a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6282;

    // 0x14221b45b: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed5f = t604;
    *(uint8_t*)0x7fff001fed5e = t605;
    *(uint8_t*)0x7fff001fed5d = t606;
    *(uint8_t*)0x7fff001fed5c = t607;
    *(uint8_t*)0x7fff001fed5b = t608;
    *(uint8_t*)0x7fff001fed5a = t609;
    *(uint8_t*)0x7fff001fed59 = t610;
    *(uint64_t*)0x7fff001fed58 = v6348;

    // 0x14221b47b: cmp r8, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x14221b481: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6405;

    // 0x14221b490: movzx ecx, sil
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x14221b494: and ebx, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x14221b4c5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t615;
    *(uint8_t*)0x7fff001fedd6 = t616;
    *(uint8_t*)0x7fff001fedd5 = t617;
    *(uint8_t*)0x7fff001fedd4 = t618;
    *(uint8_t*)0x7fff001fedd3 = t619;
    *(uint8_t*)0x7fff001fedd2 = t620;
    *(uint8_t*)0x7fff001fedd1 = t621;
    *(uint64_t*)0x7fff001fedd0 = v6485;

    // 0x14221b5af: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6763;

    // 0x14221b5ff: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x91fbcc9e4d291599;

    // 0x14221b63f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xc;
    *(uint8_t*)0x7fff001fede6 = 0x78;
    *(uint8_t*)0x7fff001fede5 = 0x48;
    *(uint8_t*)0x7fff001fede4 = 0xc5;
    *(uint8_t*)0x7fff001fede3 = 0x70;
    *(uint8_t*)0x7fff001fede2 = 0x8b;
    *(uint8_t*)0x7fff001fede1 = 0x11;
    *(uint64_t*)0x7fff001fede0 = v6943;

    // 0x14221b669: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7009;

    // 0x14221b6a1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x6d;
    *(uint8_t*)0x7fff001fedde = 0xc6;
    *(uint8_t*)0x7fff001feddd = 0xd6;
    *(uint8_t*)0x7fff001feddc = 0xdf;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0x2a;
    *(uint64_t*)0x7fff001fedd8 = v7078;

    // 0x14221b6d5: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t622;
    *(uint8_t*)0x7fff001fed46 = t623;
    *(uint8_t*)0x7fff001fed45 = t624;
    *(uint8_t*)0x7fff001fed44 = t625;
    *(uint8_t*)0x7fff001fed43 = t626;
    *(uint8_t*)0x7fff001fed42 = t627;
    *(uint8_t*)0x7fff001fed41 = t628;
    *(uint64_t*)0x7fff001fed40 = v7166;

    // 0x14221b76d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t629;
    *(uint8_t*)0x7fff001fedfe = t630;
    *(uint8_t*)0x7fff001fedfd = t631;
    *(uint8_t*)0x7fff001fedfc = t632;
    *(uint8_t*)0x7fff001fedfb = t633;
    *(uint8_t*)0x7fff001fedfa = t634;
    *(uint8_t*)0x7fff001fedf9 = t635;
    *(uint64_t*)0x7fff001fedf8 = v6427;

    // 0x14221b77b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7134;

    // 0x14221b786: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7363;

    // 0x14221b7ce: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v7483;

    // 0x14221b825: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t643;
    *(uint8_t*)0x7fff001fee0e = t644;
    *(uint8_t*)0x7fff001fee0d = t645;
    *(uint8_t*)0x7fff001fee0c = t646;
    *(uint8_t*)0x7fff001fee0b = t647;
    *(uint8_t*)0x7fff001fee0a = t648;
    *(uint8_t*)0x7fff001fee09 = t649;
    *(uint64_t*)0x7fff001fee08 = v7579;

    // 0x14221b84e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t650;
    *(uint8_t*)0x7fff001fedc6 = t651;
    *(uint8_t*)0x7fff001fedc5 = t652;
    *(uint8_t*)0x7fff001fedc4 = t653;
    *(uint8_t*)0x7fff001fedc3 = t654;
    *(uint8_t*)0x7fff001fedc2 = t655;
    *(uint8_t*)0x7fff001fedc1 = t656;
    *(uint64_t*)0x7fff001fedc0 = v7646;

    // 0x14221b884: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t657;
    *(uint8_t*)0x7fff001fedce = t658;
    *(uint8_t*)0x7fff001fedcd = t659;
    *(uint8_t*)0x7fff001fedcc = t660;
    *(uint8_t*)0x7fff001fedcb = t661;
    *(uint8_t*)0x7fff001fedca = t662;
    *(uint8_t*)0x7fff001fedc9 = t663;
    *(uint64_t*)0x7fff001fedc8 = v7644;

    // 0x14221b88b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v7719;

    // 0x14221b8c4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t671;
    *(uint8_t*)0x7fff001fedb6 = t672;
    *(uint8_t*)0x7fff001fedb5 = t673;
    *(uint8_t*)0x7fff001fedb4 = t674;
    *(uint8_t*)0x7fff001fedb3 = t675;
    *(uint8_t*)0x7fff001fedb2 = t676;
    *(uint8_t*)0x7fff001fedb1 = t677;
    *(uint64_t*)0x7fff001fedb0 = v7781;

    // 0x14221b98f: mov edx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x14221b991: shl edx, cl
    *(bytes<0>*)<sym> = t679;

    // 0x14221b997: xor edx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x14221b99d: shr esi, cl
    *(bytes<0>*)<sym> = t681;

    // 0x14221b99f: xor esi, edx
    *(bytes<0>*)<sym> = t682;

    // 0x14221ba15: xor r8d, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x14221ba18: imul esi, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x14221ba41: xor ebx, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x14221ba44: imul eax, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x14221ba47: xor eax, esi
    *(bytes<0>*)<sym> = t687;

    // 0x14221ba4d: mov ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x14221bafa: mov eax, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x14221bafd: and eax, 0x730ea081
    *(bytes<0>*)<sym> = t690;

    // 0x14221bb37: and r8d, 0x7f855d6c
    *(bytes<0>*)<sym> = t691;

    // 0x14221bb40: cmp rdx, rdi
    *(bytes<0>*)<sym> = t692;

    // 0x14221bb5b: mov qword ptr [r15 + r10], r12
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v8593;

    // 0x14221bb5f: or ebx, r8d
    *(bytes<0>*)<sym> = t693;

    // 0x14221bb62: cmp rdi, rsi
    *(bytes<0>*)<sym> = t694;

    // 0x14221bb73: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v8624;

    // 0x14221bb7b: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v8637;

    // 0x14221bb84: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v8650;

    // 0x14221bb8d: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t716;
    *(uint8_t*)0x7fff001fee8e = t717;
    *(uint8_t*)0x7fff001fee8d = t718;
    *(uint8_t*)0x7fff001fee8c = t719;
    *(uint8_t*)0x7fff001fee8b = t720;
    *(uint8_t*)0x7fff001fee8a = t721;
    *(uint8_t*)0x7fff001fee89 = t722;
    *(uint64_t*)0x7fff001fee88 = v8663;

    // 0x14221bb96: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t723;
    *(uint8_t*)0x7fff001fee96 = t724;
    *(uint8_t*)0x7fff001fee95 = t725;
    *(uint8_t*)0x7fff001fee94 = t726;
    *(uint8_t*)0x7fff001fee93 = t727;
    *(uint8_t*)0x7fff001fee92 = t728;
    *(uint8_t*)0x7fff001fee91 = t729;
    *(uint64_t*)0x7fff001fee90 = v8676;

    // 0x14221bb9b: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v8106;

    // 0x14221bba3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t737;
    *(uint8_t*)0x7fff001fef36 = t738;
    *(uint8_t*)0x7fff001fef35 = t739;
    *(uint8_t*)0x7fff001fef34 = t740;
    *(uint8_t*)0x7fff001fef33 = t741;
    *(uint8_t*)0x7fff001fef32 = t742;
    *(uint8_t*)0x7fff001fef31 = t743;
    *(uint64_t*)0x7fff001fef30 = v8481;

    // 0x14221bbab: adc eax, 0
    *(bytes<0>*)<sym> = t744;

    // 0x14221bbae: sub eax, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x14221bbb0: add eax, 0x7fc2aeb6
    *(bytes<0>*)<sym> = t746;

    // 0x14221bbd1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t747;
    *(uint8_t*)0x7fff001fef3e = t748;
    *(uint8_t*)0x7fff001fef3d = t749;
    *(uint8_t*)0x7fff001fef3c = t750;
    *(uint8_t*)0x7fff001fef3b = t751;
    *(uint8_t*)0x7fff001fef3a = t752;
    *(uint8_t*)0x7fff001fef39 = t753;
    *(uint64_t*)0x7fff001fef38 = v8768;

    // 0x14221bc15: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t754;
    *(uint8_t*)0x7fff001fef46 = t755;
    *(uint8_t*)0x7fff001fef45 = t756;
    *(uint8_t*)0x7fff001fef44 = t757;
    *(uint8_t*)0x7fff001fef43 = t758;
    *(uint8_t*)0x7fff001fef42 = t759;
    *(uint8_t*)0x7fff001fef41 = t760;
    *(uint64_t*)0x7fff001fef40 = v8832;

    // 0x14221bc79: mov edx, r8d
    *(bytes<0>*)<sym> = t761;

    // 0x14221bc7c: shl edx, cl
    *(bytes<0>*)<sym> = t762;

    // 0x14221bc7e: xor edx, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x14221bc8b: shr esi, cl
    *(bytes<0>*)<sym> = t764;

    // 0x14221bc8d: xor esi, edx
    *(bytes<0>*)<sym> = t765;

    // 0x14221bc9a: shl edx, cl
    *(bytes<0>*)<sym> = t766;

    // 0x14221bc9c: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8901;

    // 0x14221bca4: xor edx, esi
    *(bytes<0>*)<sym> = t767;

    // 0x14221bcfa: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v9145;

    // 0x14221bd89: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v9308;

    // 0x14221bdc3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v9373;

    // 0x1403f263a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x1403f263f;

    // 0x1403f2647: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x1403f264b;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t789;
    *(uint8_t*)0xeb4b40642f325fd7 = t789;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t790;
    *(uint8_t*)0xeb4b40642f325fd7 = t790;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t791;
    *(uint8_t*)0xeb4b40642f325fd7 = t791;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t792;
    *(uint8_t*)0xeb4b40642f325fd7 = t792;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t793;
    *(uint8_t*)0xeb4b40642f325fd7 = t793;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t794;
    *(uint8_t*)0xeb4b40642f325fd7 = t794;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t795;
    *(uint8_t*)0xeb4b40642f325fd7 = t795;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t796;
    *(uint8_t*)0xeb4b40642f325fd7 = t796;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t797;
    *(uint8_t*)0xeb4b40642f325fd7 = t797;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t798;
    *(uint8_t*)0xeb4b40642f325fd7 = t798;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t799;
    *(uint8_t*)0xeb4b40642f325fd7 = t799;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t800;
    *(uint8_t*)0xeb4b40642f325fd7 = t800;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t801;
    *(uint8_t*)0xeb4b40642f325fd7 = t801;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t802;
    *(uint8_t*)0xeb4b40642f325fd7 = t802;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t803;
    *(uint8_t*)0xeb4b40642f325fd7 = t803;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t804;
    *(uint8_t*)0xeb4b40642f325fd7 = t804;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t805;
    *(uint8_t*)0xeb4b40642f325fd7 = t805;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t806;
    *(uint8_t*)0xeb4b40642f325fd7 = t806;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t807;
    *(uint8_t*)0xeb4b40642f325fd7 = t807;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t808;
    *(uint8_t*)0xeb4b40642f325fd7 = t808;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t809;
    *(uint8_t*)0xeb4b40642f325fd7 = t809;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t810;
    *(uint8_t*)0xeb4b40642f325fd7 = t810;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t811;
    *(uint8_t*)0xeb4b40642f325fd7 = t811;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t812;
    *(uint8_t*)0xeb4b40642f325fd7 = t812;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t813;
    *(uint8_t*)0xeb4b40642f325fd7 = t813;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t814;
    *(uint8_t*)0xeb4b40642f325fd7 = t814;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t815;
    *(uint8_t*)0xeb4b40642f325fd7 = t815;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t816;
    *(uint8_t*)0xeb4b40642f325fd7 = t816;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t817;
    *(uint8_t*)0xeb4b40642f325fd7 = t817;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t818;
    *(uint8_t*)0xeb4b40642f325fd7 = t818;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t819;
    *(uint8_t*)0xeb4b40642f325fd7 = t819;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t820;
    *(uint8_t*)0xeb4b40642f325fd7 = t820;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t821;
    *(uint8_t*)0xeb4b40642f325fd7 = t821;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t822;
    *(uint8_t*)0xeb4b40642f325fd7 = t822;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t823;
    *(uint8_t*)0xeb4b40642f325fd7 = t823;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t824;
    *(uint8_t*)0xeb4b40642f325fd7 = t824;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t825;
    *(uint8_t*)0xeb4b40642f325fd7 = t825;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t826;
    *(uint8_t*)0xeb4b40642f325fd7 = t826;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t827;
    *(uint8_t*)0xeb4b40642f325fd7 = t827;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t828;
    *(uint8_t*)0xeb4b40642f325fd7 = t828;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t829;
    *(uint8_t*)0xeb4b40642f325fd7 = t829;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t830;
    *(uint8_t*)0xeb4b40642f325fd7 = t830;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t831;
    *(uint8_t*)0xeb4b40642f325fd7 = t831;
```
