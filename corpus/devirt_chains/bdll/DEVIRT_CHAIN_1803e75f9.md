# Devirtualized pseudocode — chain bdll_1803e75f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e75f9` |
| seed | `0xfbeb9143e39df3e4` |
| insns_emulated | `4000` |
| expected_insns | `1437` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7dd1c8a6f99d69a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1336 |
| raw mem_writes | 6954 |
| stmts after lifting | 3490 |
| constant-only writes before fold | 1514 |
| constant-only writes after fold  | 1514 |
| byte-stores coalesced | 211 |
| stmts killed by DCE | 796 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x7dd1c8a6f99d5692
   rcx = 0x0
   rdx = 0x0
   r12 = 0x8acb81d388c3c292
   r13 = 0x191790463a97bfda
   rsp = 0x7fff001fef58
   rip = 0x7dd1c8a6f99d69a4
```

## CSE common sub-expressions

```
    t1 = (v2796 & v2794)
    t2 = (0x50 + v2792)
    t3 = (v2816 & v2794)
    t4 = (v2836 >> 0x25)
    t5 = zext<?>(v2866)
    t6 = zext<?>(v2869)
    t7 = (v2870 << 0x25)
    t8 = (v2878 | v2818)
    t9 = (v2967 ^ v2963)
   t10 = (v2969 * v2963)
   t11 = (v2980 >> 0x3c)
   t12 = (v2989 >> 0x20)
   t13 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
   t14 = (v2998 ^ v2976)
   t15 = (v2838 ^ v3014)
   t16 = (v3016 * v3014)
   t17 = (v3027 >> 0x3c)
   t18 = (v3036 >> 0x20)
   t19 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t20 = (v3012 * v2963)
   t21 = (v3045 ^ v3023)
   t22 = (v3056 * v3014)
   t23 = (v3063 ^ v3052)
   t24 = (v3076 ^ v3074)
   t25 = (v3080 * v3074)
   t26 = (v3091 >> 0x3c)
   t27 = (v3100 >> 0x20)
   t28 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t29 = (v3116 ^ v3067)
   t30 = (v3109 ^ v3087)
   t31 = (v3125 * v3074)
   t32 = (v3132 ^ v3052)
   t33 = (v3154 ^ v3136)
   t34 = (v3165 - v2892)
   t35 = (v2961 * v2055)
   t36 = (v3156 | v3118)
   t37 = concat(0x0, ((v3219 == 1) ? 0x1 : 0x0))
   t38 = (v3225 ^ v3223)
   t39 = (v3229 * v3223)
   t40 = (v3240 >> 0x3c)
   t41 = (v3249 >> 0x20)
   t42 = (v3251 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t43 = (v3258 ^ v3236)
   t44 = (v3265 * v3223)
   t45 = (v3272 ^ v3052)
   t46 = concat(0x0, ((v3291 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3297)
   t48 = (v3327 ^ v2058)
   t49 = (v3353 * v3298)
   t50 = (v3355 + v2234)
   t51 = (v3380 & v2794)
   t52 = (v3400 >> 0x25)
   t53 = (0x50 + v3378)
   t54 = (v3409 & v2794)
   t55 = zext<?>(v3437)
   t56 = zext<?>(v3453)
   t57 = (v3454 << 0x25)
   t58 = (v3462 | v3422)
   t59 = (v3487 - v3469)
   t60 = (0x40 + v3378)
   t61 = (v3514 & v2794)
   t62 = zext<?>(v3531)
   t63 = (v3532 << 0x25)
   t64 = (v3540 | v3516)
   t65 = (v3565 - v3547)
   t66 = (0x58 + v3078)
   t67 = (v3590 & v2794)
   t68 = zext<?>(v3611)
   t69 = zext<?>(v3614)
   t70 = (v3615 << 0x25)
   t71 = (v3623 | v3592)
   t72 = (v3637 - v3630)
   t73 = (v3738 - v3647)
   t74 = (v3757 - v3664)
   t75 = (v3773 + v3765)
   t76 = (v3794 - v3828)
   t77 = (0x40 + v3227)
   t78 = (v3876 & v3878)
   t79 = zext<?>(v3895)
   t80 = zext<?>(v3898)
   t81 = (v3899 << 0x25)
   t82 = (v3907 | v3880)
   t83 = (v3921 - v3914)
   t84 = (v3968 - v3914)
   t85 = (v3976 - v3944)
   t86 = (v3992 + v3984)
   t87 = (v3944 + v3931)
   t88 = concat(0xa2671e, (0x50 - extract<7:0>(v4056)))
   t89 = concat(0xa2671e, ((0x50 - extract<7:0>(v4056)) + 0x7a))
   t90 = concat(0xa26700, extract<7:0>(v4056))
   t91 = (v4101 + v3874)
   t92 = (v4103 & v3878)
   t93 = zext<?>(v4126)
   t94 = zext<?>(v4129)
   t95 = (v4130 << 0x25)
   t96 = (v4138 | v4111)
   t97 = (v4154 - v4145)
   t98 = (0x8 + v4175)
   t99 = (v4175 >> 0x27)
  t100 = (v4177 & v4186)
  t101 = zext<?>(v4203)
  t102 = (v4188 - v4152)
  t103 = (v4204 << 0x27)
  t104 = (v4212 + v4220)
  t105 = (v4248 & v4186)
  t106 = (v4259 & v4186)
  t107 = (v4257 + v4270)
  t108 = (v4270 & v4186)
  t109 = (v4285 & v4186)
  t110 = (v4235 >> 0x27)
  t111 = (v4287 >> 0x27)
  t112 = zext<?>(v4354)
  t113 = zext<?>(v4382)
  t114 = (v4383 << 0x27)
  t115 = (v4391 | v4307)
  t116 = (v4569 ^ v4567)
  t117 = (v4571 * v4567)
  t118 = (v4582 >> 0x3c)
  t119 = (v4591 >> 0x20)
  t120 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
  t121 = (v4600 ^ v4578)
  t122 = (v4630 * v4567)
  t123 = (v4643 ^ v4641)
  t124 = (v4645 * v4641)
  t125 = (v4656 >> 0x3c)
  t126 = (v4665 >> 0x20)
  t127 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t128 = (v4674 ^ v4652)
  t129 = (v4681 * v4641)
  t130 = (v4637 ^ v4688)
  t131 = concat(0x0, ((v4721 == 0) ? 0x1 : 0x0))
  t132 = concat(0x0, ((v4721 == 1) ? 0x1 : 0x0))
  t133 = (v4758 ^ v4745)
  t134 = (v4760 * v4745)
  t135 = (v4771 >> 0x3c)
  t136 = (v4780 >> 0x20)
  t137 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
  t138 = (v4789 ^ v4767)
  t139 = (v4832 * v4745)
  t140 = (v4839 ^ v4688)
  t141 = concat(0x0, ((v4885 == 0) ? 0x1 : 0x0))
  t142 = concat(0x0, ((v4885 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v4902)
  t144 = (v4914 ^ v4912)
  t145 = (v4916 * v4912)
  t146 = (v4927 >> 0x3c)
  t147 = (v4936 >> 0x20)
  t148 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t149 = (v4945 ^ v4923)
  t150 = (v4952 * v4912)
  t151 = zext<?>(v4963)
  t152 = (v4959 ^ v4843)
  t153 = concat(0x0, ((v5002 == 0) ? 0x1 : 0x0))
  t154 = concat(0x0, ((v5002 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5030)
  t156 = (v5031 * v4227)
  t157 = (v5038 + v4156)
  t158 = (v5052 + v4145)
  t159 = (v5145 - v5118)
  t160 = (v5137 + v5147)
  t161 = (0x70 + v5167)
  t162 = (v5169 & v5171)
  t163 = zext<?>(v5190)
  t164 = zext<?>(v5193)
  t165 = (v5194 << 0x25)
  t166 = (v5209 - v5118)
  t167 = (v5211 + v5202)
  t168 = (v5219 - v5163)
  t169 = (v5163 + v5118)
  t170 = (v5249 + v5251)
  t171 = (v5253 & v5171)
  t172 = zext<?>(v5278)
  t173 = (v5287 + v5289)
  t174 = (v5279 << 0x25)
  t175 = (v5310 | v5261)
  t176 = (v5324 - v5317)
  t177 = (v5381 - v5317)
  t178 = (v5413 - v5338)
  t179 = (0x60 + v5167)
  t180 = (v5452 & v5379)
  t181 = zext<?>(v5469)
  t182 = zext<?>(v5474)
  t183 = (v5475 << 0x25)
  t184 = (v5483 | v5454)
  t185 = (v5510 - v5490)
  t186 = (v5537 - v5490)
  t187 = (v5539 - v5522)
  t188 = zext<?>(v5582)
  t189 = zext<?>(v5585)
  t190 = (v5586 << 0x25)
  t191 = (v5594 | v5173)
  t192 = (v5608 - v5601)
  t193 = zext<?>(v5656)
  t194 = zext<?>(v5659)
  t195 = (v5660 << 0x25)
  t196 = (v5668 | v5646)
  t197 = (v5675 - v5618)
  t198 = (v5682 - v5631)
  t199 = (v5717 + v5715)
  t200 = (v5719 & v5727)
  t201 = zext<?>(v5744)
  t202 = zext<?>(v5747)
  t203 = (v5748 << 0x25)
  t204 = (v5756 | v5729)
  t205 = (v5770 - v5763)
  t206 = zext<?>(v5816)
  t207 = (v5817 << 0x25)
  t208 = (v5842 | v5454)
  t209 = (v5849 - v5763)
  t210 = (v5856 - v5791)
  t211 = (v5887 + v5715)
  t212 = (v5889 & v5891)
  t213 = zext<?>(v5910)
  t214 = zext<?>(v5913)
  t215 = concat(extract<63:8>(v5827), extract<7:0>(v4056))
  t216 = (v5914 << 0x25)
  t217 = (v5932 | v5893)
  t218 = (v5946 - v5939)
  t219 = (v5988 - v5956)
  t220 = (v6033 - v5969)
  t221 = (0x70 + v5887)
  t222 = (v6074 & v5891)
  t223 = zext<?>(v6095)
  t224 = zext<?>(v6098)
  t225 = (v6107 + v5317)
  t226 = (v6099 << 0x25)
  t227 = (v6128 | v6078)
  t228 = (v6144 - v6135)
  t229 = (v6182 - v6135)
  t230 = (v6214 - v6165)
  t231 = (0x60 + v6076)
  t232 = (v6255 & v5891)
  t233 = zext<?>(v6272)
  t234 = (v6273 << 0x25)
  t235 = (v6281 | v6257)
  t236 = (v6315 - v6288)
  t237 = (v6308 - v6288)
  t238 = (v6363 - v6325)
  t239 = (v6393 ^ v6389)
  t240 = (v6395 * v6389)
  t241 = (v6406 >> 0x3c)
  t242 = (v6415 >> 0x20)
  t243 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t244 = (v6424 ^ v6402)
  t245 = (v6431 * v6389)
  t246 = (v6438 ^ v3052)
  t247 = (v6449 + v6442)
  t248 = (v6461 ^ v6459)
  t249 = (v6463 * v6459)
  t250 = (v6474 >> 0x3c)
  t251 = (v6483 >> 0x20)
  t252 = (v6485 >> (zext<64>(extract<7:0>(v6476)) & 0x3f))
  t253 = (v6492 ^ v6470)
  t254 = (v6499 * v6459)
  t255 = (v6506 ^ v4688)
  t256 = (v6451 * v3298)
  t257 = (v6556 - v6530)
  t258 = (v6566 + v6530)
  t259 = (v6517 - v6570)
  t260 = (v6588 ^ v6586)
  t261 = (v6590 * v6586)
  t262 = (v6601 >> 0x3c)
  t263 = (v6610 >> 0x20)
  t264 = (v6612 >> (zext<64>(extract<7:0>(v6603)) & 0x3f))
  t265 = (v6626 + v6578)
  t266 = (v6619 ^ v6597)
  t267 = (v6636 * v6586)
  t268 = (v6649 ^ v6647)
  t269 = (v6651 * v6647)
  t270 = (v6662 >> 0x3c)
  t271 = (v6671 >> 0x20)
  t272 = (v6673 >> (zext<64>(extract<7:0>(v6664)) & 0x3f))
  t273 = (v6680 ^ v6658)
  t274 = (v6687 * v6647)
  t275 = (v6643 ^ v6694)
  t276 = (v6733 ^ v6726)
  t277 = concat(0x0, ((v6740 == 0) ? 0x1 : 0x0))
  t278 = (v6761 ^ v6759)
  t279 = (v6763 * v6759)
  t280 = (v6774 >> 0x3c)
  t281 = (v6783 >> 0x20)
  t282 = (v6785 >> (zext<64>(extract<7:0>(v6776)) & 0x3f))
  t283 = (v6792 ^ v6770)
  t284 = (v6816 * v6759)
  t285 = (v6823 ^ v6694)
  t286 = (v6834 ^ v6827)
  t287 = concat(extract<63:8>(v6836), ((v6841 == 0) ? 0x1 : 0x0))
  t288 = (v6862 ^ v6860)
  t289 = (v6864 * v6860)
  t290 = (v6875 >> 0x3c)
  t291 = (v6884 >> 0x20)
  t292 = (v6886 >> (zext<64>(extract<7:0>(v6877)) & 0x3f))
  t293 = (v6893 ^ v6871)
  t294 = (v6900 * v6860)
  t295 = (v6907 ^ v6694)
  t296 = zext<?>(v6918)
  t297 = concat(extract<63:8>(v6919), (((v6841 == 0) ? 0x1 : 0x0) | ((v6740 == 0) ? 0x1 : 0x0)))
  t298 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, ((v6943 == 0) ? 0x1 : 0x0))
  t300 = concat(extract<63:8>(v6919), ((((v6841 == 0) ? 0x1 : 0x0) | ((v6740 == 0) ? 0x1 : 0x0)) | ((v6943 == 0) ? 0x1 : 0x0)))
  t301 = zext<?>(v6972)
  t302 = zext<?>(v6975)
  t303 = zext<?>(v6983)
  t304 = zext<?>(v6991)
  t305 = (v6628 * v6992)
  t306 = (v7010 + v6570)
  t307 = (v7222 - v7022)
  t308 = (v7300 + v7298)
  t309 = (v7442 - v7022)
  t310 = (v7444 - v7245)
  t311 = (v7482 + v7474)
  t312 = (v7496 ^ v7492)
  t313 = (v7498 * v7492)
  t314 = (v7509 >> 0x3c)
  t315 = (v7518 >> 0x20)
  t316 = (v7520 >> (zext<64>(extract<7:0>(v7511)) & 0x3f))
  t317 = (v7536 ^ v7534)
  t318 = (v7538 * v7534)
  t319 = (v7549 >> 0x3c)
  t320 = (v7558 >> 0x20)
  t321 = (v7560 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t322 = (v7527 ^ v7505)
  t323 = (v7574 * v7492)
  t324 = (v7567 ^ v7545)
  t325 = (v7585 * v7534)
  t326 = (v7592 ^ v7581)
  t327 = (v7603 ^ v7596)
  t328 = (v7614 ^ v7612)
  t329 = (v7616 * v7612)
  t330 = (v7627 >> 0x3c)
  t331 = (v7636 >> 0x20)
  t332 = (v7638 >> (zext<64>(extract<7:0>(v7629)) & 0x3f))
  t333 = (v7645 ^ v7623)
  t334 = (v7652 * v7612)
  t335 = (v7659 ^ v7581)
  t336 = (v7670 ^ v7663)
  t337 = (v7694 + v7022)
  t338 = (v7704 - v7696)
  t339 = (v7672 | v7605)
  t340 = (v7740 + v7738)
  t341 = concat(0x0, ((v7736 == 1) ? 0x1 : 0x0))
  t342 = (v7748 ^ v7746)
  t343 = (v7750 * v7746)
  t344 = (v7761 >> 0x3c)
  t345 = (v7770 >> 0x20)
  t346 = (v7772 >> (zext<64>(extract<7:0>(v7763)) & 0x3f))
  t347 = (v7779 ^ v7757)
  t348 = (v7790 * v7746)
  t349 = (v7797 ^ v7581)
  t350 = concat(0x0, ((v7832 == 1) ? 0x1 : 0x0))
  t351 = (v7494 ^ v7836)
  t352 = (v7838 * v7836)
  t353 = (v7849 >> 0x3c)
  t354 = (v7858 >> 0x20)
  t355 = (v7860 >> (zext<64>(extract<7:0>(v7851)) & 0x3f))
  t356 = (v7876 + v7874)
  t357 = (v7867 ^ v7845)
  t358 = (v7886 * v7836)
  t359 = (v7893 ^ v7581)
  t360 = (v7897 - v7022)
  t361 = (v7904 - v7245)
  t362 = (v7936 + v7928)
  t363 = (v7696 + v4418)
  t364 = (v7982 + v7974)
  t365 = concat(0x0, ((v6841 == 0) ? 0x1 : 0x0))
  t366 = concat(0x0, (((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)))
  t367 = concat(0x0, ((((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)) | ((v6740 == 0) ? 0x1 : 0x0)))
  t368 = concat(0x0, (0x1 & ((((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)) | ((v6740 == 0) ? 0x1 : 0x0))))
  t369 = zext<?>(v8106)
  t370 = concat(extract<63:8>(v8107), (((v5002 == 1) ? 0x1 : 0x0) & (0x1 & ((((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)) | ((v6740 == 0) ? 0x1 : 0x0)))))
  t371 = zext<?>(v8116)
  t372 = concat(extract<63:8>(v8117), (((v4721 == 1) ? 0x1 : 0x0) & (((v5002 == 1) ? 0x1 : 0x0) & (0x1 & ((((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)) | ((v6740 == 0) ? 0x1 : 0x0))))))
  t373 = zext<?>(v8127)
  t374 = zext<?>(v8130)
  t375 = zext<?>(v8138)
  t376 = (v8146 | v8131)
  t377 = (v8408 + v8410)
  t378 = (v8468 | v8131)
  t379 = (v8554 & v8556)
  t380 = (v8567 & v8556)
  t381 = (v8582 >> 0x27)
  t382 = zext<?>(v8599)
  t383 = (v8600 << 0x27)
  t384 = (v8608 | v8575)
  t385 = (v8622 * v8615)
  t386 = (v8628 * v8615)
  t387 = (v8624 - v8552)
  t388 = (v8634 + v8644)
  t389 = (v8630 - v8648)
  t390 = (v8656 * v6992)
  t391 = (v8668 - v8648)
  t392 = (v8648 + v8664)
  t393 = (v8670 - v8664)
  t394 = (v8664 + v8644)
  t395 = (v8678 + v8706)
  t396 = (v8694 + v8706)
  t397 = -(v8718)
  t398 = (v8905 - v8903)
  t399 = (v8996 << 0x27)
  t400 = (v8998 + v4289)
  t401 = (v9013 * v9005)
  t402 = (v9019 * v9005)
  t403 = (v9021 + v3874)
  t404 = (v9069 | v9076)
  t405 = (v9085 * v9025)
  t406 = (v9092 + v9015)
  t407 = (v9116 | v6538)
  t408 = (v9118 | v9076)
  t409 = (v9125 * v9108)
  t410 = (v9160 - v9132)
  t411 = (v9108 - v9132)
  t412 = (v9184 + v9186)
  t413 = (v9198 - v9186)
  t414 = (v9332 + v9334)
  t415 = (v9439 + v9441)
  t416 = (v9533 | v6735)
  t417 = concat(0x0, ((v9540 == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v9683)
  t419 = (v9684 | v9049)
  t420 = (v9698 | v9691)
  t421 = (v9707 | v9700)
  t422 = (v9716 | v9709)
  t423 = (v9908 * v9916)
  t424 = (v9904 + v9918)
  t425 = (v9918 + v9900)
  t426 = (v9938 - v9922)
  t427 = (v9962 - v9954)
  t428 = (v9980 + v9972)
  t429 = (v10015 * v9916)
  t430 = (v10021 + v10017)
  t431 = (v10031 * v9916)
  t432 = (v10037 + v10033)
  t433 = (v10070 * v9916)
  t434 = (v10076 + v10072)
  t435 = (v10086 * v9916)
  t436 = (v10092 + v10088)
  t437 = (v10125 + v6510)
  t438 = (v10127 * v9916)
  t439 = (v10139 - v10135)
  t440 = (v10149 + v10141)
  t441 = (v10135 + v9888)
  t442 = (v10167 + v10159)
  t443 = (v10200 * v3298)
  t444 = (v10202 + v10206)
  t445 = (v10202 - v10210)
  t446 = (v10222 + v10214)
  t447 = (v10224 * v9916)
  t448 = (v10214 - v10232)
  t449 = (v10244 + v10236)
  t450 = (v10236 - v10254)
  t451 = (v10206 + v10258)
  t452 = (v10286 + v10278)
  t453 = (v10308 + v10300)
  t454 = (v10210 + v3359)
  t455 = (v10322 + v10232)
  t456 = (v10330 + v10254)
  t457 = (v10370 + v10362)
  t458 = (v10372 + v7996)
  t459 = (v10420 * v10613)
  t460 = (v10619 >> 0x20)
  t461 = (v10628 >> 0x3c)
  t462 = (v10621 >> (zext<64>(extract<7:0>(v10630)) & 0x3f))
  t463 = (v10637 ^ v10615)
  t464 = (v10648 * v10613)
  t465 = (v10655 ^ v10598)
  t466 = (v10596 << 0x10)
  t467 = (v10666 | v10430)
  t468 = (v10680 * v10659)
  t469 = (v10686 ^ v10682)
  t470 = (v10708 * v10659)
  t471 = -(v10710)
  t472 = (v10726 * v10659)
  t473 = -(v10728)
  t474 = (v10646 * v10659)
  t475 = -(v10772)
  t476 = (v10784 * v10659)
  t477 = (v10790 ^ v10598)
  t478 = (v10792 ^ v10786)
  t479 = (v10611 * v10659)
  t480 = (v10810 - v10806)
  t481 = extract<63:56>(v2059)
  t482 = extract<55:48>(v2059)
  t483 = extract<47:40>(v2059)
  t484 = extract<39:32>(v2059)
  t485 = extract<31:24>(v2059)
  t486 = extract<23:16>(v2059)
  t487 = extract<15:8>(v2059)
  t488 = extract<63:56>(v2050)
  t489 = extract<55:48>(v2050)
  t490 = extract<47:40>(v2050)
  t491 = extract<39:32>(v2050)
  t492 = extract<31:24>(v2050)
  t493 = extract<23:16>(v2050)
  t494 = extract<15:8>(v2050)
  t495 = extract<63:56>(v2056)
  t496 = extract<55:48>(v2056)
  t497 = extract<47:40>(v2056)
  t498 = extract<39:32>(v2056)
  t499 = extract<31:24>(v2056)
  t500 = extract<23:16>(v2056)
  t501 = extract<15:8>(v2056)
  t502 = extract<63:56>(v2048)
  t503 = extract<55:48>(v2048)
  t504 = extract<47:40>(v2048)
  t505 = extract<39:32>(v2048)
  t506 = extract<31:24>(v2048)
  t507 = extract<23:16>(v2048)
  t508 = extract<15:8>(v2048)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = extract<63:56>(v2055)
  t517 = extract<55:48>(v2055)
  t518 = extract<47:40>(v2055)
  t519 = extract<39:32>(v2055)
  t520 = extract<31:24>(v2055)
  t521 = extract<23:16>(v2055)
  t522 = extract<15:8>(v2055)
  t523 = extract<63:56>(v2054)
  t524 = extract<55:48>(v2054)
  t525 = extract<47:40>(v2054)
  t526 = extract<39:32>(v2054)
  t527 = extract<31:24>(v2054)
  t528 = extract<23:16>(v2054)
  t529 = extract<15:8>(v2054)
  t530 = extract<63:56>(v2051)
  t531 = extract<55:48>(v2051)
  t532 = extract<47:40>(v2051)
  t533 = extract<39:32>(v2051)
  t534 = extract<31:24>(v2051)
  t535 = extract<23:16>(v2051)
  t536 = extract<15:8>(v2051)
  t537 = extract<63:56>(v2247)
  t538 = extract<55:48>(v2247)
  t539 = extract<47:40>(v2247)
  t540 = extract<39:32>(v2247)
  t541 = extract<31:24>(v2247)
  t542 = extract<23:16>(v2247)
  t543 = extract<15:8>(v2247)
  t544 = extract<63:56>(v2058)
  t545 = extract<55:48>(v2058)
  t546 = extract<47:40>(v2058)
  t547 = extract<39:32>(v2058)
  t548 = extract<31:24>(v2058)
  t549 = extract<23:16>(v2058)
  t550 = extract<15:8>(v2058)
  t551 = extract<63:56>(v2053)
  t552 = extract<55:48>(v2053)
  t553 = extract<47:40>(v2053)
  t554 = extract<39:32>(v2053)
  t555 = extract<31:24>(v2053)
  t556 = extract<23:16>(v2053)
  t557 = extract<15:8>(v2053)
  t558 = extract<63:56>(v2057)
  t559 = extract<55:48>(v2057)
  t560 = extract<47:40>(v2057)
  t561 = extract<39:32>(v2057)
  t562 = extract<31:24>(v2057)
  t563 = extract<23:16>(v2057)
  t564 = extract<15:8>(v2057)
  t565 = extract<63:56>(v2798)
  t566 = extract<55:48>(v2798)
  t567 = extract<47:40>(v2798)
  t568 = extract<39:32>(v2798)
  t569 = extract<31:24>(v2798)
  t570 = extract<23:16>(v2798)
  t571 = extract<15:8>(v2798)
  t572 = extract<63:56>(v2818)
  t573 = extract<55:48>(v2818)
  t574 = extract<47:40>(v2818)
  t575 = extract<39:32>(v2818)
  t576 = extract<31:24>(v2818)
  t577 = extract<23:16>(v2818)
  t578 = extract<15:8>(v2818)
  t579 = extract<63:56>(v2840)
  t580 = extract<55:48>(v2840)
  t581 = extract<47:40>(v2840)
  t582 = extract<39:32>(v2840)
  t583 = extract<31:24>(v2840)
  t584 = extract<23:16>(v2840)
  t585 = extract<15:8>(v2840)
  t586 = (v2818 - v2798)
  t587 = extract<31:0>(v2840)
  t588 = (v2866 + zext<?>(v2860))
  t589 = extract<63:56>(v2885)
  t590 = extract<55:48>(v2885)
  t591 = extract<47:40>(v2885)
  t592 = extract<39:32>(v2885)
  t593 = extract<31:24>(v2885)
  t594 = extract<23:16>(v2885)
  t595 = extract<15:8>(v2885)
  t596 = extract<63:56>(v3052)
  t597 = extract<55:48>(v3052)
  t598 = extract<47:40>(v3052)
  t599 = extract<39:32>(v3052)
  t600 = extract<31:24>(v3052)
  t601 = extract<23:16>(v3052)
  t602 = extract<15:8>(v3052)
  t603 = extract<63:56>(v3177)
  t604 = extract<55:48>(v3177)
  t605 = extract<47:40>(v3177)
  t606 = extract<39:32>(v3177)
  t607 = extract<31:24>(v3177)
  t608 = extract<23:16>(v3177)
  t609 = extract<15:8>(v3177)
  t610 = extract<63:56>(v3192)
  t611 = extract<55:48>(v3192)
  t612 = extract<47:40>(v3192)
  t613 = extract<39:32>(v3192)
  t614 = extract<31:24>(v3192)
  t615 = extract<23:16>(v3192)
  t616 = extract<15:8>(v3192)
  t617 = (v3276 - v3283)
  t618 = (extract<31:0>(v3295) & extract<31:0>(v3221))
  t619 = extract<63:56>(v3298)
  t620 = extract<55:48>(v3298)
  t621 = extract<47:40>(v3298)
  t622 = extract<39:32>(v3298)
  t623 = extract<31:24>(v3297)
  t624 = extract<23:16>(v3297)
  t625 = extract<15:8>(v3297)
  t626 = extract<63:56>(v3335)
  t627 = extract<55:48>(v3335)
  t628 = extract<47:40>(v3335)
  t629 = extract<39:32>(v3335)
  t630 = extract<31:24>(v3335)
  t631 = extract<23:16>(v3335)
  t632 = extract<15:8>(v3335)
  t633 = extract<63:56>(v3359)
  t634 = extract<55:48>(v3359)
  t635 = extract<47:40>(v3359)
  t636 = extract<39:32>(v3359)
  t637 = extract<31:24>(v3359)
  t638 = extract<23:16>(v3359)
  t639 = extract<15:8>(v3359)
  t640 = extract<63:56>(v3382)
  t641 = extract<55:48>(v3382)
  t642 = extract<47:40>(v3382)
  t643 = extract<39:32>(v3382)
  t644 = extract<31:24>(v3382)
  t645 = extract<23:16>(v3382)
  t646 = extract<15:8>(v3382)
  t647 = extract<63:56>(v3378)
  t648 = extract<55:48>(v3378)
  t649 = extract<47:40>(v3378)
  t650 = extract<39:32>(v3378)
  t651 = extract<31:24>(v3378)
  t652 = extract<23:16>(v3378)
  t653 = extract<15:8>(v3378)
  t654 = (v3422 - 0x50)
  t655 = extract<31:0>(v3402)
  t656 = extract<63:56>(v3402)
  t657 = extract<55:48>(v3402)
  t658 = extract<47:40>(v3402)
  t659 = extract<39:32>(v3402)
  t660 = extract<31:24>(v3402)
  t661 = extract<23:16>(v3402)
  t662 = extract<15:8>(v3402)
  t663 = (v3437 + zext<?>(v3431))
  t664 = extract<63:56>(v3469)
  t665 = extract<55:48>(v3469)
  t666 = extract<47:40>(v3469)
  t667 = extract<39:32>(v3469)
  t668 = extract<31:24>(v3469)
  t669 = extract<23:16>(v3469)
  t670 = extract<15:8>(v3469)
  t671 = extract<63:56>(v3499)
  t672 = extract<55:48>(v3499)
  t673 = extract<47:40>(v3499)
  t674 = extract<39:32>(v3499)
  t675 = extract<31:24>(v3499)
  t676 = extract<23:16>(v3499)
  t677 = extract<15:8>(v3499)
  t678 = (v3516 - 0x40)
  t679 = (extract<31:0>(v3440) + zext<?>(v3525))
  t680 = extract<63:56>(v3547)
  t681 = extract<55:48>(v3547)
  t682 = extract<47:40>(v3547)
  t683 = extract<39:32>(v3547)
  t684 = extract<31:24>(v3547)
  t685 = extract<23:16>(v3547)
  t686 = extract<15:8>(v3547)
  t687 = extract<63:56>(v3575)
  t688 = extract<55:48>(v3575)
  t689 = extract<47:40>(v3575)
  t690 = extract<39:32>(v3575)
  t691 = extract<31:24>(v3575)
  t692 = extract<23:16>(v3575)
  t693 = extract<15:8>(v3575)
  t694 = (v3592 - v3599)
  t695 = extract<31:0>(v3609)
  t696 = (v3611 + zext<?>(v3603))
  t697 = extract<63:56>(v3630)
  t698 = extract<55:48>(v3630)
  t699 = extract<47:40>(v3630)
  t700 = extract<39:32>(v3630)
  t701 = extract<31:24>(v3630)
  t702 = extract<23:16>(v3630)
  t703 = extract<15:8>(v3630)
  t704 = extract<63:56>(v3660)
  t705 = extract<55:48>(v3660)
  t706 = extract<47:40>(v3660)
  t707 = extract<39:32>(v3660)
  t708 = extract<31:24>(v3660)
  t709 = extract<23:16>(v3660)
  t710 = extract<15:8>(v3660)
  t711 = extract<63:56>(v3828)
  t712 = extract<55:48>(v3828)
  t713 = extract<47:40>(v3828)
  t714 = extract<39:32>(v3828)
  t715 = extract<31:24>(v3828)
  t716 = extract<23:16>(v3828)
  t717 = extract<15:8>(v3828)
  t718 = extract<63:56>(v3855)
  t719 = extract<55:48>(v3855)
  t720 = extract<47:40>(v3855)
  t721 = extract<39:32>(v3855)
  t722 = extract<31:24>(v3855)
  t723 = extract<23:16>(v3855)
  t724 = extract<15:8>(v3855)
  t725 = (v3880 - 0x40)
  t726 = (v3895 + zext<?>(v3889))
  t727 = extract<63:56>(v3914)
  t728 = extract<55:48>(v3914)
  t729 = extract<47:40>(v3914)
  t730 = extract<39:32>(v3914)
  t731 = extract<31:24>(v3914)
  t732 = extract<23:16>(v3914)
  t733 = extract<15:8>(v3914)
  t734 = extract<63:56>(v4002)
  t735 = extract<55:48>(v4002)
  t736 = extract<47:40>(v4002)
  t737 = extract<39:32>(v4002)
  t738 = extract<31:24>(v4002)
  t739 = extract<23:16>(v4002)
  t740 = extract<15:8>(v4002)
  t741 = extract<63:56>(v4056)
  t742 = extract<55:48>(v4056)
  t743 = extract<47:40>(v4056)
  t744 = extract<39:32>(v4056)
  t745 = extract<31:24>(v4056)
  t746 = extract<23:16>(v4056)
  t747 = extract<15:8>(v4056)
  t748 = (v4111 - v3599)
  t749 = (v4126 + zext<?>(v4120))
  t750 = extract<63:56>(v4156)
  t751 = extract<55:48>(v4156)
  t752 = extract<47:40>(v4156)
  t753 = extract<39:32>(v4156)
  t754 = extract<31:24>(v4156)
  t755 = extract<23:16>(v4156)
  t756 = extract<15:8>(v4156)
  t757 = (v4188 - 0x8)
  t758 = (extract<31:0>(v4179) + zext<?>(v4197))
  t759 = extract<63:56>(v3874)
  t760 = extract<55:48>(v3874)
  t761 = extract<47:40>(v3874)
  t762 = extract<39:32>(v3874)
  t763 = extract<31:24>(v3874)
  t764 = extract<23:16>(v3874)
  t765 = extract<15:8>(v3874)
  t766 = extract<63:56>(v4289)
  t767 = extract<55:48>(v4289)
  t768 = extract<47:40>(v4289)
  t769 = extract<39:32>(v4289)
  t770 = extract<31:24>(v4289)
  t771 = extract<23:16>(v4289)
  t772 = extract<15:8>(v4289)
  t773 = (v4289 - v4250)
  t774 = (extract<31:0>(v4314) + zext<?>(v4348))
  t775 = extract<63:56>(v4355)
  t776 = extract<55:48>(v4355)
  t777 = extract<47:40>(v4355)
  t778 = extract<39:32>(v4355)
  t779 = extract<31:24>(v4354)
  t780 = extract<23:16>(v4354)
  t781 = extract<15:8>(v4354)
  t782 = (v4307 - v4261)
  t783 = ((extract<31:0>(v4339) + v4354) + zext<?>(v4376))
  t784 = extract<63:56>(v4483)
  t785 = extract<55:48>(v4483)
  t786 = extract<47:40>(v4483)
  t787 = extract<39:32>(v4483)
  t788 = extract<31:24>(v4483)
  t789 = extract<23:16>(v4483)
  t790 = extract<15:8>(v4483)
  t791 = extract<63:56>(v4496)
  t792 = extract<55:48>(v4496)
  t793 = extract<47:40>(v4496)
  t794 = extract<39:32>(v4496)
  t795 = extract<31:24>(v4496)
  t796 = extract<23:16>(v4496)
  t797 = extract<15:8>(v4496)
  t798 = (v4692 - v4699)
  t799 = ((v4721 == 1) ? 0x1 : 0x0)
  t800 = extract<31:0>(v4736)
  t801 = extract<63:56>(v4398)
  t802 = extract<55:48>(v4398)
  t803 = extract<47:40>(v4398)
  t804 = extract<39:32>(v4398)
  t805 = extract<31:24>(v4398)
  t806 = extract<23:16>(v4398)
  t807 = extract<15:8>(v4398)
  t808 = extract<63:56>(v4819)
  t809 = extract<55:48>(v4819)
  t810 = extract<47:40>(v4819)
  t811 = extract<39:32>(v4819)
  t812 = extract<31:24>(v4819)
  t813 = extract<23:16>(v4819)
  t814 = extract<15:8>(v4819)
  t815 = extract<63:56>(v4688)
  t816 = extract<55:48>(v4688)
  t817 = extract<47:40>(v4688)
  t818 = extract<39:32>(v4688)
  t819 = extract<31:24>(v4688)
  t820 = extract<23:16>(v4688)
  t821 = extract<15:8>(v4688)
  t822 = (v4856 - v4863)
  t823 = extract<31:0>(v4900)
  t824 = ((v4885 == 1) ? 0x1 : 0x0)
  t825 = (v4902 & extract<31:0>(v4736))
  t826 = extract<31:24>(v4963)
  t827 = extract<23:16>(v4963)
  t828 = extract<15:8>(v4963)
  t829 = (v4980 - v4987)
  t830 = extract<31:0>(v5019)
  t831 = (v4963 & extract<31:0>(v5019))
  t832 = (v5173 - 0x70)
  t833 = extract<31:0>(v5188)
  t834 = (v5190 + zext<?>(v5182))
  t835 = (v5261 - v3382)
  t836 = (extract<31:0>(v5276) + zext<?>(v5270))
  t837 = extract<63:56>(v5291)
  t838 = extract<55:48>(v5291)
  t839 = extract<47:40>(v5291)
  t840 = extract<39:32>(v5291)
  t841 = extract<31:24>(v5291)
  t842 = extract<23:16>(v5291)
  t843 = extract<15:8>(v5291)
  t844 = extract<63:56>(v5334)
  t845 = extract<55:48>(v5334)
  t846 = extract<47:40>(v5334)
  t847 = extract<39:32>(v5334)
  t848 = extract<31:24>(v5334)
  t849 = extract<23:16>(v5334)
  t850 = extract<15:8>(v5334)
  t851 = (v5454 - 0x60)
  t852 = (v5469 + zext<?>(v5463))
  t853 = extract<63:56>(v5490)
  t854 = extract<55:48>(v5490)
  t855 = extract<47:40>(v5490)
  t856 = extract<39:32>(v5490)
  t857 = extract<31:24>(v5490)
  t858 = extract<23:16>(v5490)
  t859 = extract<15:8>(v5490)
  t860 = extract<63:56>(v5522)
  t861 = extract<55:48>(v5522)
  t862 = extract<47:40>(v5522)
  t863 = extract<39:32>(v5522)
  t864 = extract<31:24>(v5522)
  t865 = extract<23:16>(v5522)
  t866 = extract<15:8>(v5522)
  t867 = (v5173 - v5570)
  t868 = extract<31:0>(v5580)
  t869 = (v5582 + zext<?>(v5574))
  t870 = extract<63:56>(v5601)
  t871 = extract<55:48>(v5601)
  t872 = extract<47:40>(v5601)
  t873 = extract<39:32>(v5601)
  t874 = extract<31:24>(v5601)
  t875 = extract<23:16>(v5601)
  t876 = extract<15:8>(v5601)
  t877 = extract<63:56>(v5631)
  t878 = extract<55:48>(v5631)
  t879 = extract<47:40>(v5631)
  t880 = extract<39:32>(v5631)
  t881 = extract<31:24>(v5631)
  t882 = extract<23:16>(v5631)
  t883 = extract<15:8>(v5631)
  t884 = (v5646 - 0x50)
  t885 = (v5656 + zext<?>(v5650))
  t886 = (v5729 - v5715)
  t887 = (v5744 + zext<?>(v5738))
  t888 = extract<63:56>(v5763)
  t889 = extract<55:48>(v5763)
  t890 = extract<47:40>(v5763)
  t891 = extract<39:32>(v5763)
  t892 = extract<31:24>(v5763)
  t893 = extract<23:16>(v5763)
  t894 = extract<15:8>(v5763)
  t895 = extract<63:56>(v5791)
  t896 = extract<55:48>(v5791)
  t897 = extract<47:40>(v5791)
  t898 = extract<39:32>(v5791)
  t899 = extract<31:24>(v5791)
  t900 = extract<23:16>(v5791)
  t901 = extract<15:8>(v5791)
  t902 = (v5454 - v5570)
  t903 = (extract<31:0>(v5580) + zext<?>(v5810))
  t904 = extract<63:56>(v5827)
  t905 = extract<55:48>(v5827)
  t906 = extract<47:40>(v5827)
  t907 = extract<39:32>(v5827)
  t908 = extract<31:24>(v5827)
  t909 = extract<23:16>(v5827)
  t910 = extract<15:8>(v5827)
  t911 = (v5893 - v5715)
  t912 = extract<31:0>(v5908)
  t913 = (v5910 + zext<?>(v5902))
  t914 = extract<63:56>(v5939)
  t915 = extract<55:48>(v5939)
  t916 = extract<47:40>(v5939)
  t917 = extract<39:32>(v5939)
  t918 = extract<31:24>(v5939)
  t919 = extract<23:16>(v5939)
  t920 = extract<15:8>(v5939)
  t921 = extract<63:56>(v5969)
  t922 = extract<55:48>(v5969)
  t923 = extract<47:40>(v5969)
  t924 = extract<39:32>(v5969)
  t925 = extract<31:24>(v5969)
  t926 = extract<23:16>(v5969)
  t927 = extract<15:8>(v5969)
  t928 = (v6078 - 0x70)
  t929 = extract<31:0>(v6093)
  t930 = (v6095 + zext<?>(v6087))
  t931 = extract<63:56>(v6109)
  t932 = extract<55:48>(v6109)
  t933 = extract<47:40>(v6109)
  t934 = extract<39:32>(v6109)
  t935 = extract<31:24>(v6109)
  t936 = extract<23:16>(v6109)
  t937 = extract<15:8>(v6109)
  t938 = extract<63:56>(v6135)
  t939 = extract<55:48>(v6135)
  t940 = extract<47:40>(v6135)
  t941 = extract<39:32>(v6135)
  t942 = extract<31:24>(v6135)
  t943 = extract<23:16>(v6135)
  t944 = extract<15:8>(v6135)
  t945 = extract<63:56>(v6165)
  t946 = extract<55:48>(v6165)
  t947 = extract<47:40>(v6165)
  t948 = extract<39:32>(v6165)
  t949 = extract<31:24>(v6165)
  t950 = extract<23:16>(v6165)
  t951 = extract<15:8>(v6165)
  t952 = (v6257 - 0x60)
  t953 = (extract<31:0>(v6093) + zext<?>(v6266))
  t954 = extract<63:56>(v6288)
  t955 = extract<55:48>(v6288)
  t956 = extract<47:40>(v6288)
  t957 = extract<39:32>(v6288)
  t958 = extract<31:24>(v6288)
  t959 = extract<23:16>(v6288)
  t960 = extract<15:8>(v6288)
  t961 = extract<63:56>(v6325)
  t962 = extract<55:48>(v6325)
  t963 = extract<47:40>(v6325)
  t964 = extract<39:32>(v6325)
  t965 = extract<31:24>(v6325)
  t966 = extract<23:16>(v6325)
  t967 = extract<15:8>(v6325)
  t968 = extract<63:56>(v6510)
  t969 = extract<55:48>(v6510)
  t970 = extract<47:40>(v6510)
  t971 = extract<39:32>(v6510)
  t972 = extract<31:24>(v6510)
  t973 = extract<23:16>(v6510)
  t974 = extract<15:8>(v6510)
  t975 = extract<63:56>(v6735)
  t976 = extract<55:48>(v6735)
  t977 = extract<47:40>(v6735)
  t978 = extract<39:32>(v6735)
  t979 = extract<31:24>(v6735)
  t980 = extract<23:16>(v6735)
  t981 = extract<15:8>(v6735)
  t982 = ((v6740 == 0) ? 0x1 : 0x0)
  t983 = extract<63:56>(v6836)
  t984 = extract<55:48>(v6836)
  t985 = extract<47:40>(v6836)
  t986 = extract<39:32>(v6836)
  t987 = extract<31:24>(v6836)
  t988 = extract<23:16>(v6836)
  t989 = extract<15:8>(v6836)
  t990 = ((v6841 == 0) ? 0x1 : 0x0)
  t991 = extract<31:0>(v6854)
  t992 = (v6911 - v6928)
  t993 = ((v6943 == 0) ? 0x1 : 0x0)
  t994 = ((((v6841 == 0) ? 0x1 : 0x0) | ((v6740 == 0) ? 0x1 : 0x0)) | ((v6943 == 0) ? 0x1 : 0x0))
  t995 = zext<?>(v6971)
  t996 = (v6972 & 0x1)
  t997 = (v6975 & extract<31:0>(v5019))
  t998 = (v6983 & v4963)
  t999 = extract<63:56>(v6992)
  t1000 = extract<55:48>(v6992)
  t1001 = extract<47:40>(v6992)
  t1002 = extract<39:32>(v6992)
  t1003 = extract<31:24>(v6991)
  t1004 = extract<23:16>(v6991)
  t1005 = extract<15:8>(v6991)
  t1006 = extract<63:56>(v7022)
  t1007 = extract<55:48>(v7022)
  t1008 = extract<47:40>(v7022)
  t1009 = extract<39:32>(v7022)
  t1010 = extract<31:24>(v7022)
  t1011 = extract<23:16>(v7022)
  t1012 = extract<15:8>(v7022)
  t1013 = extract<63:56>(v7245)
  t1014 = extract<55:48>(v7245)
  t1015 = extract<47:40>(v7245)
  t1016 = extract<39:32>(v7245)
  t1017 = extract<31:24>(v7245)
  t1018 = extract<23:16>(v7245)
  t1019 = extract<15:8>(v7245)
  t1020 = (v7810 - v7817)
  t1021 = extract<63:56>(v7996)
  t1022 = extract<55:48>(v7996)
  t1023 = extract<47:40>(v7996)
  t1024 = extract<39:32>(v7996)
  t1025 = extract<31:24>(v7996)
  t1026 = extract<23:16>(v7996)
  t1027 = extract<15:8>(v7996)
  t1028 = (((v4721 == 1) ? 0x1 : 0x0) & (((v5002 == 1) ? 0x1 : 0x0) & (0x1 & ((((v6841 == 0) ? 0x1 : 0x0) | ((v6943 == 0) ? 0x1 : 0x0)) | ((v6740 == 0) ? 0x1 : 0x0)))))
  t1029 = zext<?>(v8126)
  t1030 = (v8127 & extract<31:0>(v4900))
  t1031 = (0x1 | v3297)
  t1032 = extract<63:56>(v8155)
  t1033 = extract<55:48>(v8155)
  t1034 = extract<47:40>(v8155)
  t1035 = extract<39:32>(v8155)
  t1036 = extract<31:24>(v8155)
  t1037 = extract<23:16>(v8155)
  t1038 = extract<15:8>(v8155)
  t1039 = extract<31:0>(v8584)
  t1040 = extract<63:56>(v9212)
  t1041 = extract<55:48>(v9212)
  t1042 = extract<47:40>(v9212)
  t1043 = extract<39:32>(v9212)
  t1044 = extract<31:24>(v9212)
  t1045 = extract<23:16>(v9212)
  t1046 = extract<15:8>(v9212)
  t1047 = extract<63:56>(v9544)
  t1048 = extract<55:48>(v9544)
  t1049 = extract<47:40>(v9544)
  t1050 = extract<39:32>(v9544)
  t1051 = extract<31:24>(v9544)
  t1052 = extract<23:16>(v9544)
  t1053 = extract<15:8>(v9544)
  t1054 = extract<63:56>(v8784)
  t1055 = extract<55:48>(v8784)
  t1056 = extract<47:40>(v8784)
  t1057 = extract<39:32>(v8784)
  t1058 = extract<31:24>(v8784)
  t1059 = extract<23:16>(v8784)
  t1060 = extract<15:8>(v8784)
  t1061 = extract<63:56>(v9096)
  t1062 = extract<55:48>(v9096)
  t1063 = extract<47:40>(v9096)
  t1064 = extract<39:32>(v9096)
  t1065 = extract<31:24>(v9096)
  t1066 = extract<23:16>(v9096)
  t1067 = extract<15:8>(v9096)
  t1068 = extract<63:56>(v9655)
  t1069 = extract<55:48>(v9655)
  t1070 = extract<47:40>(v9655)
  t1071 = extract<39:32>(v9655)
  t1072 = extract<31:24>(v9655)
  t1073 = extract<23:16>(v9655)
  t1074 = extract<15:8>(v9655)
  t1075 = (extract<31:0>(v9681) & extract<31:0>(v9679))
  t1076 = extract<63:56>(v9996)
  t1077 = extract<55:48>(v9996)
  t1078 = extract<47:40>(v9996)
  t1079 = extract<39:32>(v9996)
  t1080 = extract<31:24>(v9996)
  t1081 = extract<23:16>(v9996)
  t1082 = extract<15:8>(v9996)
  t1083 = extract<63:56>(v10051)
  t1084 = extract<55:48>(v10051)
  t1085 = extract<47:40>(v10051)
  t1086 = extract<39:32>(v10051)
  t1087 = extract<31:24>(v10051)
  t1088 = extract<23:16>(v10051)
  t1089 = extract<15:8>(v10051)
  t1090 = extract<63:56>(v10106)
  t1091 = extract<55:48>(v10106)
  t1092 = extract<47:40>(v10106)
  t1093 = extract<39:32>(v10106)
  t1094 = extract<31:24>(v10106)
  t1095 = extract<23:16>(v10106)
  t1096 = extract<15:8>(v10106)
  t1097 = extract<63:56>(v10181)
  t1098 = extract<55:48>(v10181)
  t1099 = extract<47:40>(v10181)
  t1100 = extract<39:32>(v10181)
  t1101 = extract<31:24>(v10181)
  t1102 = extract<23:16>(v10181)
  t1103 = extract<15:8>(v10181)
  t1104 = extract<63:56>(v10436)
  t1105 = extract<55:48>(v10436)
  t1106 = extract<47:40>(v10436)
  t1107 = extract<39:32>(v10436)
  t1108 = extract<31:24>(v10436)
  t1109 = extract<23:16>(v10436)
  t1110 = extract<15:8>(v10436)
  t1111 = extract<63:56>(v10440)
  t1112 = extract<55:48>(v10440)
  t1113 = extract<47:40>(v10440)
  t1114 = extract<39:32>(v10440)
  t1115 = extract<31:24>(v10440)
  t1116 = extract<23:16>(v10440)
  t1117 = extract<15:8>(v10440)
  t1118 = extract<63:56>(v10460)
  t1119 = extract<55:48>(v10460)
  t1120 = extract<47:40>(v10460)
  t1121 = extract<39:32>(v10460)
  t1122 = extract<31:24>(v10460)
  t1123 = extract<23:16>(v10460)
  t1124 = extract<15:8>(v10460)
  t1125 = extract<63:56>(v10456)
  t1126 = extract<55:48>(v10456)
  t1127 = extract<47:40>(v10456)
  t1128 = extract<39:32>(v10456)
  t1129 = extract<31:24>(v10456)
  t1130 = extract<23:16>(v10456)
  t1131 = extract<15:8>(v10456)
  t1132 = extract<63:56>(v10414)
  t1133 = extract<55:48>(v10414)
  t1134 = extract<47:40>(v10414)
  t1135 = extract<39:32>(v10414)
  t1136 = extract<31:24>(v10414)
  t1137 = extract<23:16>(v10414)
  t1138 = extract<15:8>(v10414)
  t1139 = extract<63:56>(v10470)
  t1140 = extract<55:48>(v10470)
  t1141 = extract<47:40>(v10470)
  t1142 = extract<39:32>(v10470)
  t1143 = extract<31:24>(v10470)
  t1144 = extract<23:16>(v10470)
  t1145 = extract<15:8>(v10470)
  t1146 = extract<63:56>(v10448)
  t1147 = extract<55:48>(v10448)
  t1148 = extract<47:40>(v10448)
  t1149 = extract<39:32>(v10448)
  t1150 = extract<31:24>(v10448)
  t1151 = extract<23:16>(v10448)
  t1152 = extract<15:8>(v10448)
  t1153 = extract<63:56>(v10688)
  t1154 = extract<55:48>(v10688)
  t1155 = extract<47:40>(v10688)
  t1156 = extract<39:32>(v10688)
  t1157 = extract<31:24>(v10688)
  t1158 = extract<23:16>(v10688)
  t1159 = extract<15:8>(v10688)
  t1160 = extract<63:56>(v10755)
  t1161 = extract<55:48>(v10755)
  t1162 = extract<47:40>(v10755)
  t1163 = extract<39:32>(v10755)
  t1164 = extract<31:24>(v10755)
  t1165 = extract<23:16>(v10755)
  t1166 = extract<15:8>(v10755)
  t1167 = extract<63:56>(v10806)
  t1168 = extract<55:48>(v10806)
  t1169 = extract<47:40>(v10806)
  t1170 = extract<39:32>(v10806)
  t1171 = extract<31:24>(v10806)
  t1172 = extract<23:16>(v10806)
  t1173 = extract<15:8>(v10806)
  t1174 = extract<7:0>(v10823)
  t1175 = (0x2 * extract<7:0>(v10823))
  t1176 = (0x3 * extract<7:0>(v10823))
  t1177 = (0x4 * extract<7:0>(v10823))
  t1178 = (0x5 * extract<7:0>(v10823))
  t1179 = (0x6 * extract<7:0>(v10823))
  t1180 = (0x7 * extract<7:0>(v10823))
  t1181 = (0x8 * extract<7:0>(v10823))
  t1182 = (0x9 * extract<7:0>(v10823))
  t1183 = (0xa * extract<7:0>(v10823))
  t1184 = (0xb * extract<7:0>(v10823))
  t1185 = (0xc * extract<7:0>(v10823))
  t1186 = (0xd * extract<7:0>(v10823))
  t1187 = (0xe * extract<7:0>(v10823))
  t1188 = (0xf * extract<7:0>(v10823))
  t1189 = (0x10 * extract<7:0>(v10823))
  t1190 = (0x11 * extract<7:0>(v10823))
  t1191 = (0x12 * extract<7:0>(v10823))
  t1192 = (0x13 * extract<7:0>(v10823))
  t1193 = (0x14 * extract<7:0>(v10823))
  t1194 = (0x15 * extract<7:0>(v10823))
  t1195 = (0x16 * extract<7:0>(v10823))
  t1196 = (0x17 * extract<7:0>(v10823))
  t1197 = (0x18 * extract<7:0>(v10823))
  t1198 = (0x19 * extract<7:0>(v10823))
  t1199 = (0x1a * extract<7:0>(v10823))
  t1200 = (0x1b * extract<7:0>(v10823))
  t1201 = (0x1c * extract<7:0>(v10823))
  t1202 = (0x1d * extract<7:0>(v10823))
  t1203 = (0x1e * extract<7:0>(v10823))
  t1204 = (0x1f * extract<7:0>(v10823))
  t1205 = (0x20 * extract<7:0>(v10823))
  t1206 = (0x21 * extract<7:0>(v10823))
  t1207 = (0x22 * extract<7:0>(v10823))
  t1208 = (0x23 * extract<7:0>(v10823))
  t1209 = (0x24 * extract<7:0>(v10823))
  t1210 = (0x25 * extract<7:0>(v10823))
  t1211 = (0x26 * extract<7:0>(v10823))
  t1212 = (0x27 * extract<7:0>(v10823))
  t1213 = (0x28 * extract<7:0>(v10823))
  t1214 = (0x29 * extract<7:0>(v10823))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809e3a03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181774a10: mov rbp, rsp
    rbp = v2770;

    // 0x181774a1a: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181774a2c: mov rdx, rax
    rdx = v2792;

    // 0x181774a2f: and rdx, r9
    rdx = t1;

    // 0x181774a36: lea rsi, [rax + 0x50]
    rsi = t2;

    // 0x181774a3a: and rsi, r9
    rsi = t3;

    // 0x181774a41: mov rcx, rax
    rcx = v2792;

    // 0x181774a44: mov rdi, rax
    rdi = v2792;

    // 0x181774a47: shr rcx, 0x25
    rcx = t4;

    // 0x181774a52: mov eax, ecx
    rax = t5;

    // 0x181774a54: adc eax, 0
    rax = t6;

    // 0x181774a57: shl rax, 0x25
    rax = t7;

    // 0x181774a5b: or rax, rsi
    rax = t8;

    // 0x181774a5e: mov r14, rax
    r14 = v2885;

    // 0x181774a65: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181774a90: mov r10, rcx
    r10 = v2938;

    // 0x181774aad: mov r13, rcx
    r13 = v2953;

    // 0x181774aba: mov rbx, rdi
    rbx = v2838;

    // 0x181774abd: mov rdx, rdi
    rdx = v2838;

    // 0x181774ac0: xor rdx, rax
    rdx = t9;

    // 0x181774ac3: imul rdx, rax
    rdx = t10;

    // 0x181774ac7: mov rcx, rdx
    rcx = v2976;

    // 0x181774aca: shr rcx, 0x3c
    rcx = t11;

    // 0x181774ace: mov rsi, rdx
    rsi = v2976;

    // 0x181774ad1: shr rsi, 0x20
    rsi = t12;

    // 0x181774ad5: shr rsi, cl
    rsi = t13;

    // 0x181774ad8: xor rsi, rdx
    rsi = t14;

    // 0x181774adb: mov r11, rsi
    r11 = v3005;

    // 0x181774ae8: xor rdi, rsi
    rdi = t15;

    // 0x181774aeb: imul rdi, rsi
    rdi = t16;

    // 0x181774aef: mov rcx, rdi
    rcx = v3023;

    // 0x181774af2: shr rcx, 0x3c
    rcx = t17;

    // 0x181774af6: mov rdx, rdi
    rdx = v3023;

    // 0x181774af9: shr rdx, 0x20
    rdx = t18;

    // 0x181774afd: shr rdx, cl
    rdx = t19;

    // 0x181774b00: imul r11, rax
    r11 = t20;

    // 0x181774b04: xor rdx, rdi
    rdx = t21;

    // 0x181774b07: imul rdx, rsi
    rdx = t22;

    // 0x181774b0b: xor rdx, r11
    rdx = t23;

    // 0x181774b18: mov rsi, rbx
    rsi = v2965;

    // 0x181774b1b: mov r15, rbx
    r15 = v2965;

    // 0x181774b1e: xor rsi, rax
    rsi = t24;

    // 0x181774b21: imul rsi, rax
    rsi = t25;

    // 0x181774b25: mov rcx, rsi
    rcx = v3087;

    // 0x181774b28: shr rcx, 0x3c
    rcx = t26;

    // 0x181774b2c: mov rdi, rsi
    rdi = v3087;

    // 0x181774b2f: shr rdi, 0x20
    rdi = t27;

    // 0x181774b33: shr rdi, cl
    rdi = t28;

    // 0x181774b40: xor rcx, rdx
    rcx = t29;

    // 0x181774b43: xor rdi, rsi
    rdi = t30;

    // 0x181774b46: imul rdi, rax
    rdi = t31;

    // 0x181774b4a: xor rdi, r11
    rdi = t32;

    // 0x181774b5e: xor rdx, rdi
    rdx = t33;

    // 0x181774b68: mov rsi, rax
    rsi = v3163;

    // 0x181774b6b: mov rbx, rax
    rbx = v3163;

    // 0x181774b6e: sub rsi, r14
    rsi = t34;

    // 0x181774b71: imul r13, qword ptr [r12 + 0xa0]
    r13 = t35;

    // 0x181774b7e: imul rsi, r10
    rsi = v3169;

    // 0x181774b88: or rdx, rcx
    rdx = t36;

    // 0x181774b8b: sete al
    rax = t37;

    // 0x181774b98: mov rsi, r15
    rsi = v3078;

    // 0x181774b9b: mov r13, r15
    r13 = v3078;

    // 0x181774b9e: xor rsi, rdx
    rsi = t38;

    // 0x181774ba1: imul rsi, rdx
    rsi = t39;

    // 0x181774ba5: mov rcx, rsi
    rcx = v3236;

    // 0x181774ba8: shr rcx, 0x3c
    rcx = t40;

    // 0x181774bac: mov rdi, rsi
    rdi = v3236;

    // 0x181774baf: shr rdi, 0x20
    rdi = t41;

    // 0x181774bb3: shr rdi, cl
    rdi = t42;

    // 0x181774bb6: xor rdi, rsi
    rdi = t43;

    // 0x181774bb9: imul rdi, rdx
    rdi = t44;

    // 0x181774bbd: xor rdi, r11
    rdi = t45;

    // 0x181774bd2: sete cl
    rcx = t46;

    // 0x181774bd5: and ecx, eax
    rcx = t47;

    // 0x181774bf8: xor rdx, qword ptr [r12 + 0x120]
    rdx = t48;

    // 0x181774c11: imul rax, rcx
    rax = t49;

    // 0x181774c15: add rax, qword ptr [r12 + 0x50]
    rax = t50;

    // 0x181774c21: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x181774c26: mov rax, rdx
    rax = v3378;

    // 0x181774c29: and rax, r9
    rax = t51;

    // 0x181774c33: mov rcx, rdx
    rcx = v3378;

    // 0x181774c36: shr rcx, 0x25
    rcx = t52;

    // 0x181774c3a: lea rax, [rdx + 0x50]
    rax = t53;

    // 0x181774c45: and rax, r9
    rax = t54;

    // 0x181774c4c: mov edi, ecx
    rdi = t55;

    // 0x181774c4e: mov r14, rcx
    r14 = v3402;

    // 0x181774c58: adc edi, 0
    rdi = t56;

    // 0x181774c5b: shl rdi, 0x25
    rdi = t57;

    // 0x181774c5f: or rdi, rax
    rdi = t58;

    // 0x181774c69: mov rax, rbx
    rax = v3167;

    // 0x181774c6c: sub rax, rdi
    rax = t59;

    // 0x181774c6f: mov rcx, r10
    rcx = v2940;

    // 0x181774c72: imul rax, r10
    rax = v3489;

    // 0x181774c7d: lea rax, [rdx + 0x40]
    rax = t60;

    // 0x181774c81: and rax, r9
    rax = t61;

    // 0x181774c88: adc r14d, 0
    r14 = t62;

    // 0x181774c8c: shl r14, 0x25
    r14 = t63;

    // 0x181774c90: or r14, rax
    r14 = t64;

    // 0x181774c97: mov rax, rbx
    rax = v3167;

    // 0x181774c9a: sub rax, r14
    rax = t65;

    // 0x181774c9d: imul rax, r10
    rax = v3567;

    // 0x181774ca8: lea rax, [r15 + 0x58]
    rax = t66;

    // 0x181774cac: and rax, r9
    rax = t67;

    // 0x181774caf: mov r15, qword ptr [rbp - 0x28]
    r15 = v2798;

    // 0x181774cb6: mov r9, qword ptr [rbp - 0x58]
    r9 = v2840;

    // 0x181774cba: mov edx, r9d
    rdx = t68;

    // 0x181774cbd: adc edx, 0
    rdx = t69;

    // 0x181774cc0: shl rdx, 0x25
    rdx = t70;

    // 0x181774cc4: or rdx, rax
    rdx = t71;

    // 0x181774cc7: mov rax, rbx
    rax = v3167;

    // 0x181774cca: sub rax, rdx
    rax = t72;

    // 0x181774ccd: mov r10, rdx
    r10 = v3630;

    // 0x181774cd4: imul rax, rcx
    rax = v3639;

    // 0x181774cd8: mov r14, rax
    r14 = v3660;

    // 0x181774cdf: mov r11, rcx
    r11 = v3497;

    // 0x181774cf0: mov rdx, r8
    rdx = v2905;

    // 0x181774d0c: mov rsi, rcx
    rsi = v3723;

    // 0x181774d1c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181774d2e: sub rax, r10
    rax = t73;

    // 0x181774d31: sub rax, r14
    rax = t74;

    // 0x181774d3e: add r8, rax
    r8 = t75;

    // 0x181774d6d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181774d7c: sub rcx, rax
    rcx = t76;

    // 0x181774d83: mov r10, rsi
    r10 = v3725;

    // 0x181774d86: add rcx, rax
    rcx = v3828;

    // 0x181774d90: mov r14, r13
    r14 = v3227;

    // 0x181774d93: lea rax, [r13 + 0x40]
    rax = t77;

    // 0x181774da1: and rax, r13
    rax = t78;

    // 0x181774da8: mov ecx, r9d
    rcx = t79;

    // 0x181774dab: adc ecx, 0
    rcx = t80;

    // 0x181774dae: shl rcx, 0x25
    rcx = t81;

    // 0x181774db2: or rcx, rax
    rcx = t82;

    // 0x181774db5: mov r8, rbx
    r8 = v3167;

    // 0x181774db8: sub r8, rcx
    r8 = t83;

    // 0x181774dbb: mov rbx, rcx
    rbx = v3914;

    // 0x181774dc2: imul r8, r11
    r8 = v3923;

    // 0x181774dda: sub rax, rcx
    rax = t84;

    // 0x181774ddd: sub rax, r8
    rax = t85;

    // 0x181774dea: add rcx, rax
    rcx = t86;

    // 0x181774ded: add r8, rbx
    r8 = t87;

    // 0x181774e0a: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181774e16: sub al, cl
    rax = t88;

    // 0x181774e18: add al, 0x7a
    rax = t89;

    // 0x181774e1d: add al, cl
    rax = t90;

    // 0x181774e2a: add rax, r14
    rax = t91;

    // 0x181774e2d: and rax, r13
    rax = t92;

    // 0x181774e33: mov ebx, r9d
    rbx = t93;

    // 0x181774e36: adc ebx, 0
    rbx = t94;

    // 0x181774e39: shl rbx, 0x25
    rbx = t95;

    // 0x181774e3d: or rbx, rax
    rbx = t96;

    // 0x181774e47: mov rax, rcx
    rax = v4152;

    // 0x181774e4a: sub rax, rbx
    rax = t97;

    // 0x181774e54: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x181774e59: lea r10, [r11 + 8]
    r10 = t98;

    // 0x181774e5d: shr r11, 0x27
    r11 = t99;

    // 0x181774e6b: and r10, rsi
    r10 = t100;

    // 0x181774e72: adc r11d, 0
    r11 = t101;

    // 0x181774e76: sub r10, rcx
    r10 = t102;

    // 0x181774e79: shl r11, 0x27
    r11 = t103;

    // 0x181774e7d: add r10, r11
    r10 = t104;

    // 0x181774e80: mov rcx, r14
    rcx = v3874;

    // 0x181774e87: mov rdx, r14
    rdx = v3874;

    // 0x181774e8a: and rdx, rsi
    rdx = t105;

    // 0x181774e8d: mov r14, qword ptr [rbp - 0x20]
    r14 = v3177;

    // 0x181774e91: mov r11, r14
    r11 = v4257;

    // 0x181774e94: and r11, rsi
    r11 = t106;

    // 0x181774e97: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x181774e9f: lea rax, [r8 + rcx]
    rax = v4235;

    // 0x181774eaa: mov rdi, r12
    rdi = v2673;

    // 0x181774ead: lea r12, [r14 + rax]
    r12 = t107;

    // 0x181774eb1: mov r15, r14
    r15 = v4257;

    // 0x181774eb4: and rax, rsi
    rax = t108;

    // 0x181774ebe: and r12, rsi
    r12 = t109;

    // 0x181774ec1: shr rcx, 0x27
    rcx = t110;

    // 0x181774ed0: shr r15, 0x27
    r15 = t111;

    // 0x181774ed7: adc ecx, r8d
    rcx = t112;

    // 0x181774ee4: adc r15d, ecx
    r15 = t113;

    // 0x181774ee7: shl r15, 0x27
    r15 = t114;

    // 0x181774eeb: or r15, r12
    r15 = t115;

    // 0x181774efc: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x181774f32: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x181774f40: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x181774f83: mov r13, qword ptr [rbp - 0x48]
    r13 = v2885;

    // 0x181774f87: mov r14, qword ptr [rbp - 0x10]
    r14 = v3192;

    // 0x181774f9a: mov r8, r15
    r8 = v4398;

    // 0x181774f9d: xor r8, r11
    r8 = t116;

    // 0x181774fa0: imul r8, r11
    r8 = t117;

    // 0x181774fa4: mov rcx, r8
    rcx = v4578;

    // 0x181774fa7: shr rcx, 0x3c
    rcx = t118;

    // 0x181774fab: mov r12, r8
    r12 = v4578;

    // 0x181774fae: shr r12, 0x20
    r12 = t119;

    // 0x181774fb2: shr r12, cl
    r12 = t120;

    // 0x181774fb5: mov rax, qword ptr [rbp - 0x128]
    rax = v3469;

    // 0x181774fbc: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3499;

    // 0x181774fc7: xor r12, r8
    r12 = t121;

    // 0x181774fca: imul r12, r11
    r12 = t122;

    // 0x181774fd8: mov r8, r15
    r8 = v4398;

    // 0x181774fdb: xor r8, rsi
    r8 = t123;

    // 0x181774fde: imul r8, rsi
    r8 = t124;

    // 0x181774fe2: mov rcx, r8
    rcx = v4652;

    // 0x181774fe5: shr rcx, 0x3c
    rcx = t125;

    // 0x181774fe9: mov rdi, r8
    rdi = v4652;

    // 0x181774fec: shr rdi, 0x20
    rdi = t126;

    // 0x181774ff0: shr rdi, cl
    rdi = t127;

    // 0x181774ff3: xor rdi, r8
    rdi = t128;

    // 0x181774ff6: imul rdi, rsi
    rdi = t129;

    // 0x181774ffa: xor r12, rdi
    r12 = t130;

    // 0x18177500e: setne al
    rax = t131;

    // 0x181775018: sete dl
    rdx = t132;

    // 0x18177502f: mov r8, r15
    r8 = v4398;

    // 0x181775032: xor r8, rsi
    r8 = t133;

    // 0x181775035: imul r8, rsi
    r8 = t134;

    // 0x181775039: mov rcx, r8
    rcx = v4767;

    // 0x18177503c: shr rcx, 0x3c
    rcx = t135;

    // 0x181775040: mov r9, r8
    r9 = v4767;

    // 0x181775043: shr r9, 0x20
    r9 = t136;

    // 0x181775047: shr r9, cl
    r9 = t137;

    // 0x18177504a: mov rax, qword ptr [rbp - 0x38]
    rax = v3547;

    // 0x18177504e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3575;

    // 0x181775059: mov rax, qword ptr [rbp - 0xa0]
    rax = v4056;

    // 0x181775064: xor r9, r8
    r9 = t138;

    // 0x181775067: imul r9, rsi
    r9 = t139;

    // 0x18177506b: mov r11, rdi
    r11 = v4688;

    // 0x181775075: xor r9, rdi
    r9 = t140;

    // 0x181775089: setne al
    rax = t141;

    // 0x181775093: sete sil
    rsi = t142;

    // 0x181775097: mov eax, esi
    rax = t143;

    // 0x1817750a9: mov rdi, r15
    rdi = v4398;

    // 0x1817750ac: xor rdi, rsi
    rdi = t144;

    // 0x1817750af: imul rdi, rsi
    rdi = t145;

    // 0x1817750b3: mov rcx, rdi
    rcx = v4923;

    // 0x1817750b6: shr rcx, 0x3c
    rcx = t146;

    // 0x1817750ba: mov r8, rdi
    r8 = v4923;

    // 0x1817750bd: shr r8, 0x20
    r8 = t147;

    // 0x1817750c1: shr r8, cl
    r8 = t148;

    // 0x1817750c4: xor r8, rdi
    r8 = t149;

    // 0x1817750c7: imul r8, rsi
    r8 = t150;

    // 0x1817750cb: and eax, edx
    rax = t151;

    // 0x1817750cd: mov edx, eax
    rdx = t151;

    // 0x1817750d2: xor r8, r11
    r8 = t152;

    // 0x1817750e4: setne al
    rax = t153;

    // 0x1817750f3: sete al
    rax = t154;

    // 0x1817750f9: mov r9d, edx
    r9 = t151;

    // 0x1817750fc: and r9d, eax
    r9 = t155;

    // 0x1817750ff: imul r9, r10
    r9 = t156;

    // 0x181775103: add r9, qword ptr [rbp - 0x110]
    r9 = t157;

    // 0x18177510a: mov r13, qword ptr [rbp - 0x80]
    r13 = v3497;

    // 0x18177510e: imul r9, r13
    r9 = v5042;

    // 0x18177511e: mov r10, qword ptr [rbp - 0x50]
    r10 = v3692;

    // 0x181775145: add r9, rbx
    r9 = t158;

    // 0x181775162: mov rax, qword ptr [rbp - 0x70]
    rax = v4496;

    // 0x181775166: sub rax, r9
    rax = t159;

    // 0x181775169: add rsi, rax
    rsi = t160;

    // 0x18177516c: imul rsi, rcx
    rsi = v5155;

    // 0x181775170: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3874;

    // 0x181775174: lea rbx, [rdx + 0x70]
    rbx = t161;

    // 0x181775182: and rbx, rcx
    rbx = t162;

    // 0x181775189: mov r10, qword ptr [rbp - 0x58]
    r10 = v2840;

    // 0x18177518d: mov eax, r10d
    rax = t163;

    // 0x181775190: adc eax, 0
    rax = t164;

    // 0x181775193: shl rax, 0x25
    rax = t165;

    // 0x181775197: mov rdi, rbx
    rdi = v5173;

    // 0x18177519a: sub rdi, r9
    rdi = t166;

    // 0x18177519d: add rdi, rax
    rdi = t167;

    // 0x1817751a0: sub rdi, rsi
    rdi = t168;

    // 0x1817751a3: add rsi, r9
    rsi = t169;

    // 0x1817751a6: mov r15, qword ptr [rbp - 0x78]
    r15 = v3725;

    // 0x1817751ae: mov rax, qword ptr [rbp - 0x90]
    rax = v3378;

    // 0x1817751bb: add rax, r11
    rax = t170;

    // 0x1817751be: and rax, rcx
    rax = t171;

    // 0x1817751c8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3402;

    // 0x1817751cf: adc r9d, 0
    r9 = t172;

    // 0x1817751d3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3630;

    // 0x1817751d7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3660;

    // 0x1817751db: add rcx, r8
    rcx = t173;

    // 0x1817751e2: shl r9, 0x25
    r9 = t174;

    // 0x1817751e6: or r9, rax
    r9 = t175;

    // 0x1817751f0: sub rax, r9
    rax = t176;

    // 0x1817751f3: imul rax, r13
    rax = v5326;

    // 0x1817751f7: mov r12, rax
    r12 = v5334;

    // 0x18177521a: mov r14, rax
    r14 = v5353;

    // 0x181775221: lea r8, [rax + r11]
    r8 = v5251;

    // 0x18177523f: sub r8, r9
    r8 = t177;

    // 0x181775242: sub r8, r12
    r8 = t178;

    // 0x181775245: add r8, rax
    r8 = v5421;

    // 0x181775253: lea rax, [rdx + 0x60]
    rax = t179;

    // 0x181775257: and rax, rcx
    rax = t180;

    // 0x18177525e: mov r8d, r10d
    r8 = t181;

    // 0x181775261: mov r11, r10
    r11 = v5188;

    // 0x181775264: adc r8d, 0
    r8 = t182;

    // 0x181775268: shl r8, 0x25
    r8 = t183;

    // 0x18177526c: or r8, rax
    r8 = t184;

    // 0x18177527d: mov r10, rcx
    r10 = v5508;

    // 0x181775280: mov r12, rcx
    r12 = v5508;

    // 0x181775283: sub r10, r8
    r10 = t185;

    // 0x181775286: imul r10, r13
    r10 = v5514;

    // 0x181775291: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3914;

    // 0x181775295: sub rcx, r8
    rcx = t186;

    // 0x181775298: sub rcx, r10
    rcx = t187;

    // 0x1817752a3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2798;

    // 0x1817752aa: mov rcx, r11
    rcx = v5472;

    // 0x1817752ad: mov r8d, ecx
    r8 = t188;

    // 0x1817752b0: adc r8d, 0
    r8 = t189;

    // 0x1817752b4: shl r8, 0x25
    r8 = t190;

    // 0x1817752b8: or r8, rbx
    r8 = t191;

    // 0x1817752bb: mov r10, r12
    r10 = v5512;

    // 0x1817752be: sub r10, r8
    r10 = t192;

    // 0x1817752c1: mov r11, r8
    r11 = v5601;

    // 0x1817752cb: imul r10, r13
    r10 = v5610;

    // 0x1817752d6: mov r8, qword ptr [rbp - 0x40]
    r8 = v2818;

    // 0x1817752de: mov ebx, ecx
    rbx = t193;

    // 0x1817752e0: adc ebx, 0
    rbx = t194;

    // 0x1817752e3: shl rbx, 0x25
    rbx = t195;

    // 0x1817752e7: or rbx, r8
    rbx = t196;

    // 0x1817752ea: sub rbx, r11
    rbx = t197;

    // 0x1817752ed: sub rbx, r10
    rbx = t198;

    // 0x1817752f0: mov r10, r15
    r10 = v5243;

    // 0x181775304: mov r8, qword ptr [rbp - 0x60]
    r8 = v3874;

    // 0x181775308: add r8, r12
    r8 = t199;

    // 0x181775315: and r8, r11
    r8 = t200;

    // 0x18177531b: mov r11d, ecx
    r11 = t201;

    // 0x18177531e: adc r11d, 0
    r11 = t202;

    // 0x181775322: shl r11, 0x25
    r11 = t203;

    // 0x181775326: or r11, r8
    r11 = t204;

    // 0x181775330: sub r8, r11
    r8 = t205;

    // 0x181775337: imul r8, r13
    r8 = v5772;

    // 0x18177533b: mov rbx, r13
    rbx = v5050;

    // 0x181775348: adc ecx, 0
    rcx = t206;

    // 0x18177534b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3813;

    // 0x181775352: mov r13, qword ptr [rbp - 0x100]
    r13 = v3855;

    // 0x181775359: mov r15, qword ptr [rbp - 0x68]
    r15 = v5291;

    // 0x181775361: shl rcx, 0x25
    rcx = t207;

    // 0x181775365: or rcx, rax
    rcx = t208;

    // 0x181775368: sub rcx, r11
    rcx = t209;

    // 0x18177536b: sub rcx, r8
    rcx = t210;

    // 0x181775376: mov r8, qword ptr [rbp - 0x90]
    r8 = v3378;

    // 0x18177537d: lea rax, [r8 + r12]
    rax = t211;

    // 0x18177538b: and rax, r15
    rax = t212;

    // 0x181775391: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3402;

    // 0x181775398: mov edx, r10d
    rdx = t213;

    // 0x18177539b: adc edx, 0
    rdx = t214;

    // 0x18177539e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4002;

    // 0x1817753a5: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4032;

    // 0x1817753ac: mov r13b, byte ptr [rbp - 0xe8]
    r13 = t215;

    // 0x1817753b7: shl rdx, 0x25
    rdx = t216;

    // 0x1817753bb: or rdx, rax
    rdx = t217;

    // 0x1817753c5: sub rcx, rdx
    rcx = t218;

    // 0x1817753c8: mov r11, rdx
    r11 = v5939;

    // 0x1817753d2: imul rcx, rbx
    rcx = v5948;

    // 0x1817753dd: mov r13, qword ptr [rbp - 0x98]
    r13 = v5353;

    // 0x1817753e4: lea rdx, [r12 + r13]
    rdx = v5715;

    // 0x181775400: sub rdx, r11
    rdx = t219;

    // 0x181775403: sub rdx, rcx
    rdx = t220;

    // 0x181775406: add rdx, rax
    rdx = v6041;

    // 0x181775409: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3725;

    // 0x181775418: lea rax, [r8 + 0x70]
    rax = t221;

    // 0x18177541c: mov r11, r8
    r11 = v5887;

    // 0x18177541f: and rax, r15
    rax = t222;

    // 0x181775426: mov rcx, r10
    rcx = v5908;

    // 0x181775429: mov edi, ecx
    rdi = t223;

    // 0x18177542b: adc edi, 0
    rdi = t224;

    // 0x18177542e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5334;

    // 0x181775435: add rdx, r9
    rdx = t225;

    // 0x18177543c: shl rdi, 0x25
    rdi = t226;

    // 0x181775440: or rdi, rax
    rdi = t227;

    // 0x18177544a: mov rdx, r12
    rdx = v6142;

    // 0x18177544d: sub rdx, rdi
    rdx = t228;

    // 0x181775457: imul rdx, rbx
    rdx = v6146;

    // 0x181775477: sub r8, rdi
    r8 = t229;

    // 0x18177547a: sub r8, rdx
    r8 = t230;

    // 0x18177547d: add r8, rax
    r8 = v6222;

    // 0x18177548b: mov r9, rsi
    r9 = v6057;

    // 0x18177548e: lea rax, [r11 + 0x60]
    rax = t231;

    // 0x181775492: and rax, r15
    rax = t232;

    // 0x181775499: adc ecx, 0
    rcx = t233;

    // 0x18177549c: shl rcx, 0x25
    rcx = t234;

    // 0x1817754a0: or rcx, rax
    rcx = t235;

    // 0x1817754b1: mov rax, r12
    rax = v6142;

    // 0x1817754b4: sub rax, rcx
    rax = t236;

    // 0x1817754b7: imul rax, rbx
    rax = v6317;

    // 0x1817754ce: sub rdx, rcx
    rdx = t237;

    // 0x1817754d1: sub rdx, rax
    rdx = t238;

    // 0x1817754d4: add rdx, r14
    rdx = v6371;

    // 0x1817754d7: mov r13, rdx
    r13 = v6379;

    // 0x1817754e4: mov r11, qword ptr [rbp - 0x60]
    r11 = v3874;

    // 0x1817754e8: mov rdx, r11
    rdx = v6391;

    // 0x1817754eb: xor rdx, rax
    rdx = t239;

    // 0x1817754ee: imul rdx, rax
    rdx = t240;

    // 0x1817754f2: mov rcx, rdx
    rcx = v6402;

    // 0x1817754f5: shr rcx, 0x3c
    rcx = t241;

    // 0x1817754f9: mov rsi, rdx
    rsi = v6402;

    // 0x1817754fc: shr rsi, 0x20
    rsi = t242;

    // 0x181775500: shr rsi, cl
    rsi = t243;

    // 0x181775503: xor rsi, rdx
    rsi = t244;

    // 0x181775506: imul rsi, rax
    rsi = t245;

    // 0x18177550a: xor rsi, qword ptr [rbp - 0x88]
    rsi = t246;

    // 0x18177551b: add rax, rsi
    rax = t247;

    // 0x181775528: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4398;

    // 0x18177552c: xor rdi, rdx
    rdi = t248;

    // 0x18177552f: imul rdi, rdx
    rdi = t249;

    // 0x181775533: mov rcx, rdi
    rcx = v6470;

    // 0x181775536: shr rcx, 0x3c
    rcx = t250;

    // 0x18177553a: mov rsi, rdi
    rsi = v6470;

    // 0x18177553d: shr rsi, 0x20
    rsi = t251;

    // 0x181775541: shr rsi, cl
    rsi = t252;

    // 0x181775544: xor rsi, rdi
    rsi = t253;

    // 0x181775547: imul rsi, rdx
    rsi = t254;

    // 0x18177554b: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t255;

    // 0x181775552: mov rdx, rsi
    rdx = v6510;

    // 0x18177555c: imul rax, qword ptr [rbp - 0xb0]
    rax = t256;

    // 0x181775564: mov r12, qword ptr [rbp - 0x50]
    r12 = v3692;

    // 0x18177557e: sub rsi, rax
    rsi = t257;

    // 0x181775581: imul rsi, rcx
    rsi = v6558;

    // 0x181775585: add rsi, rax
    rsi = t258;

    // 0x181775588: sub rdx, rsi
    rdx = t259;

    // 0x181775595: mov r10, r11
    r10 = v6391;

    // 0x181775598: xor r10, r8
    r10 = t260;

    // 0x18177559b: imul r10, r8
    r10 = t261;

    // 0x18177559f: mov rcx, r10
    rcx = v6597;

    // 0x1817755a2: shr rcx, 0x3c
    rcx = t262;

    // 0x1817755a6: mov rdi, r10
    rdi = v6597;

    // 0x1817755a9: shr rdi, 0x20
    rdi = t263;

    // 0x1817755ad: shr rdi, cl
    rdi = t264;

    // 0x1817755ba: add rbx, rdx
    rbx = t265;

    // 0x1817755bd: xor rdi, r10
    rdi = t266;

    // 0x1817755c0: imul rdi, r8
    rdi = t267;

    // 0x1817755ce: mov r10, r11
    r10 = v6391;

    // 0x1817755d1: xor r10, r8
    r10 = t268;

    // 0x1817755d4: imul r10, r8
    r10 = t269;

    // 0x1817755d8: mov rcx, r10
    rcx = v6658;

    // 0x1817755db: shr rcx, 0x3c
    rcx = t270;

    // 0x1817755df: mov rdx, r10
    rdx = v6658;

    // 0x1817755e2: shr rdx, 0x20
    rdx = t271;

    // 0x1817755e6: shr rdx, cl
    rdx = t272;

    // 0x1817755e9: xor rdx, r10
    rdx = t273;

    // 0x1817755ec: imul rdx, r8
    rdx = t274;

    // 0x181775600: xor rdi, rdx
    rdi = t275;

    // 0x18177560d: xor rax, rdi
    rax = t276;

    // 0x181775617: setne r14b
    r14 = t277;

    // 0x181775629: mov r8, r11
    r8 = v6391;

    // 0x18177562c: xor r8, rdi
    r8 = t278;

    // 0x18177562f: imul r8, rdi
    r8 = t279;

    // 0x181775633: mov rcx, r8
    rcx = v6770;

    // 0x181775636: shr rcx, 0x3c
    rcx = t280;

    // 0x18177563a: mov r10, r8
    r10 = v6770;

    // 0x18177563d: shr r10, 0x20
    r10 = t281;

    // 0x181775641: shr r10, cl
    r10 = t282;

    // 0x181775644: mov rax, qword ptr [rbp - 0xd8]
    rax = v5437;

    // 0x18177564b: mov r15, qword ptr [rbp - 0x28]
    r15 = v6013;

    // 0x18177564f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6109;

    // 0x181775657: xor r10, r8
    r10 = t283;

    // 0x18177565a: imul r10, rdi
    r10 = t284;

    // 0x18177565e: xor r10, rdx
    r10 = t285;

    // 0x18177566b: xor rax, r10
    rax = t286;

    // 0x181775675: setne al
    rax = t287;

    // 0x181775685: mov r8, r11
    r8 = v6391;

    // 0x181775688: xor r8, rdi
    r8 = t288;

    // 0x18177568b: imul r8, rdi
    r8 = t289;

    // 0x18177568f: mov rcx, r8
    rcx = v6871;

    // 0x181775692: shr rcx, 0x3c
    rcx = t290;

    // 0x181775696: mov r9, r8
    r9 = v6871;

    // 0x181775699: shr r9, 0x20
    r9 = t291;

    // 0x18177569d: shr r9, cl
    r9 = t292;

    // 0x1817756a0: xor r9, r8
    r9 = t293;

    // 0x1817756a3: imul r9, rdi
    r9 = t294;

    // 0x1817756a7: xor r9, rdx
    r9 = t295;

    // 0x1817756aa: mov ecx, eax
    rcx = t296;

    // 0x1817756ac: or cl, r14b
    rcx = t297;

    // 0x1817756be: sete al
    rax = t298;

    // 0x1817756c8: setne al
    rax = t299;

    // 0x1817756ce: or cl, al
    rcx = t300;

    // 0x1817756d0: movzx eax, cl
    rax = t301;

    // 0x1817756d3: and eax, dword ptr [rbp - 0x80]
    rax = t302;

    // 0x1817756d6: and eax, dword ptr [rbp - 0x48]
    rax = t303;

    // 0x1817756d9: and eax, dword ptr [rbp - 0x38]
    rax = t304;

    // 0x1817756e0: imul rbx, rax
    rbx = t305;

    // 0x1817756e4: add rbx, rsi
    rbx = t306;

    // 0x1817756e7: mov r13, rbx
    r13 = v7014;

    // 0x1817756f4: mov r8, r15
    r8 = v6801;

    // 0x1817756f7: xor r8, rdi
    r8 = v7024;

    // 0x1817756fe: mov rcx, r8
    rcx = v7035;

    // 0x181775705: mov rdx, r8
    rdx = v7035;

    // 0x181775719: mov r10, r15
    r10 = v6801;

    // 0x18177571c: xor r10, r9
    r10 = v7064;

    // 0x181775723: mov rcx, r10
    rcx = v7075;

    // 0x18177572a: mov rsi, r10
    rsi = v7075;

    // 0x18177575c: mov rdi, r15
    rdi = v6801;

    // 0x18177575f: xor rdi, rdx
    rdi = v7142;

    // 0x181775766: mov rcx, rdi
    rcx = v7153;

    // 0x18177576d: mov r9, rdi
    r9 = v7153;

    // 0x18177578e: mov r11, qword ptr [rbp - 0x10]
    r11 = v5105;

    // 0x181775798: mov rbx, r12
    rbx = v6534;

    // 0x1817757a5: sub rdi, r13
    rdi = t307;

    // 0x1817757af: imul rdi, rax
    rdi = v7224;

    // 0x1817757c3: mov r9, r15
    r9 = v6801;

    // 0x1817757c6: xor r9, r8
    r9 = v7258;

    // 0x1817757cd: mov rcx, r9
    rcx = v7269;

    // 0x1817757d4: mov r10, r9
    r10 = v7269;

    // 0x1817757db: shr r10, cl
    r10 = v7284;

    // 0x1817757de: mov rax, qword ptr [rbp - 0xc8]
    rax = v5490;

    // 0x1817757e5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5522;

    // 0x1817757ec: add rcx, rax
    rcx = t308;

    // 0x1817757ef: mov rax, qword ptr [rbp - 0x18]
    rax = v5555;

    // 0x18177581f: mov r12, rax
    r12 = v7355;

    // 0x181775830: xor r15, rdx
    r15 = v7375;

    // 0x181775837: mov rcx, r15
    rcx = v7384;

    // 0x18177583e: mov rax, r15
    rax = v7384;

    // 0x181775859: mov rcx, rax
    rcx = v7424;

    // 0x18177585c: sub rcx, r13
    rcx = t309;

    // 0x18177586d: sub rcx, rdi
    rcx = t310;

    // 0x18177587a: add rdx, rcx
    rdx = t311;

    // 0x181775887: mov r14, qword ptr [rbp - 0x70]
    r14 = v4496;

    // 0x18177588b: mov r9, r14
    r9 = v7494;

    // 0x18177588e: xor r9, r8
    r9 = t312;

    // 0x181775891: imul r9, r8
    r9 = t313;

    // 0x181775895: mov rcx, r9
    rcx = v7505;

    // 0x181775898: shr rcx, 0x3c
    rcx = t314;

    // 0x18177589c: mov rsi, r9
    rsi = v7505;

    // 0x18177589f: shr rsi, 0x20
    rsi = t315;

    // 0x1817758a3: shr rsi, cl
    rsi = t316;

    // 0x1817758b0: mov r11, r14
    r11 = v7494;

    // 0x1817758b3: xor r11, r10
    r11 = t317;

    // 0x1817758b6: imul r11, r10
    r11 = t318;

    // 0x1817758ba: mov rcx, r11
    rcx = v7545;

    // 0x1817758bd: shr rcx, 0x3c
    rcx = t319;

    // 0x1817758c1: mov r15, r11
    r15 = v7545;

    // 0x1817758c4: shr r15, 0x20
    r15 = t320;

    // 0x1817758c8: shr r15, cl
    r15 = t321;

    // 0x1817758cb: xor rsi, r9
    rsi = t322;

    // 0x1817758ce: imul rsi, r8
    rsi = t323;

    // 0x1817758d2: xor r15, r11
    r15 = t324;

    // 0x1817758d5: imul r15, r10
    r15 = t325;

    // 0x1817758d9: xor r15, rsi
    r15 = t326;

    // 0x1817758e6: xor r10, r15
    r10 = t327;

    // 0x1817758f3: mov r9, r14
    r9 = v7494;

    // 0x1817758f6: xor r9, r8
    r9 = t328;

    // 0x1817758f9: imul r9, r8
    r9 = t329;

    // 0x1817758fd: mov rcx, r9
    rcx = v7623;

    // 0x181775900: shr rcx, 0x3c
    rcx = t330;

    // 0x181775904: mov r11, r9
    r11 = v7623;

    // 0x181775907: shr r11, 0x20
    r11 = t331;

    // 0x18177590b: shr r11, cl
    r11 = t332;

    // 0x18177590e: xor r11, r9
    r11 = t333;

    // 0x181775911: imul r11, r8
    r11 = t334;

    // 0x181775915: xor r11, rsi
    r11 = t335;

    // 0x181775922: xor rcx, r11
    rcx = t336;

    // 0x18177592c: mov rax, qword ptr [rbp - 0x78]
    rax = v3725;

    // 0x181775933: lea r8, [rdi + rdx]
    r8 = v7245;

    // 0x181775937: add r8, r13
    r8 = t337;

    // 0x181775944: sub r9, r8
    r9 = t338;

    // 0x181775953: or rcx, r10
    rcx = t339;

    // 0x181775956: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5601;

    // 0x18177595d: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5631;

    // 0x181775964: lea r10, [r10 + rcx]
    r10 = t340;

    // 0x181775968: sete r11b
    r11 = t341;

    // 0x181775976: mov r12, r14
    r12 = v7494;

    // 0x181775979: xor r12, r15
    r12 = t342;

    // 0x18177597c: imul r12, r15
    r12 = t343;

    // 0x181775980: mov rcx, r12
    rcx = v7757;

    // 0x181775983: shr rcx, 0x3c
    rcx = t344;

    // 0x181775987: mov r13, r12
    r13 = v7757;

    // 0x18177598a: shr r13, 0x20
    r13 = t345;

    // 0x18177598e: shr r13, cl
    r13 = t346;

    // 0x181775991: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5700;

    // 0x18177599e: xor r13, r12
    r13 = t347;

    // 0x1817759a1: imul r13, r15
    r13 = t348;

    // 0x1817759a8: mov r12, rax
    r12 = v7685;

    // 0x1817759ab: xor r13, rsi
    r13 = t349;

    // 0x1817759bd: sete dil
    rdi = t350;

    // 0x1817759cb: xor r14, rbx
    r14 = t351;

    // 0x1817759ce: imul r14, rbx
    r14 = t352;

    // 0x1817759d2: mov rcx, r14
    rcx = v7845;

    // 0x1817759d5: shr rcx, 0x3c
    rcx = t353;

    // 0x1817759d9: mov r15, r14
    r15 = v7845;

    // 0x1817759dc: shr r15, 0x20
    r15 = t354;

    // 0x1817759e0: shr r15, cl
    r15 = t355;

    // 0x1817759e3: mov rax, qword ptr [rbp - 0x30]
    rax = v5763;

    // 0x1817759e7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5791;

    // 0x1817759ee: add rcx, rax
    rcx = t356;

    // 0x1817759f1: xor r15, r14
    r15 = t357;

    // 0x1817759f4: imul r15, rbx
    r15 = t358;

    // 0x1817759f8: xor r15, rsi
    r15 = t359;

    // 0x1817759fb: sub r15, qword ptr [rbp - 0x180]
    r15 = t360;

    // 0x181775a02: sub r15, qword ptr [rbp - 0x188]
    r15 = t361;

    // 0x181775a09: sub r15, rdx
    r15 = v7912;

    // 0x181775a0c: sub r15, r9
    r15 = v7920;

    // 0x181775a19: add rax, r15
    rax = t362;

    // 0x181775a26: add r8, qword ptr [rbp - 0x178]
    r8 = t363;

    // 0x181775a2d: add r8, r9
    r8 = v7966;

    // 0x181775a3a: add rdx, r8
    rdx = t364;

    // 0x181775a41: add rdx, rax
    rdx = v7984;

    // 0x181775a52: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4444;

    // 0x181775a59: sub rbx, r8
    rbx = v8019;

    // 0x181775a61: mov r15, qword ptr [rbp - 0x138]
    r15 = v4431;

    // 0x181775a68: sbb r15, r13
    r15 = v8031;

    // 0x181775a6b: mov rax, qword ptr [rbp - 0x58]
    rax = v5872;

    // 0x181775a74: mov rax, qword ptr [rbp - 0x50]
    rax = v3692;

    // 0x181775a7b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5105;

    // 0x181775a83: mov r10, rax
    r10 = v8047;

    // 0x181775a86: mov rax, qword ptr [rbp - 0x80]
    rax = v3497;

    // 0x181775a8e: mov dl, byte ptr [rbp - 2]
    rdx = t365;

    // 0x181775a91: or dl, byte ptr [rbp - 1]
    rdx = t366;

    // 0x181775a94: or dl, byte ptr [rbp - 3]
    rdx = t367;

    // 0x181775a97: and al, dl
    rax = t368;

    // 0x181775a99: mov edx, dword ptr [rbp - 0x48]
    rdx = t369;

    // 0x181775a9c: and dl, al
    rdx = t370;

    // 0x181775a9e: mov eax, dword ptr [rbp - 0x154]
    rax = t371;

    // 0x181775aa4: and al, dl
    rax = t372;

    // 0x181775aa6: movzx r9d, al
    r9 = t373;

    // 0x181775aaa: and r9d, dword ptr [rbp - 0x158]
    r9 = t374;

    // 0x181775ab1: or ecx, dword ptr [rbp - 0xb0]
    rcx = t375;

    // 0x181775ab7: mov rax, rcx
    rax = v8139;

    // 0x181775aba: or rax, r9
    rax = t376;

    // 0x181775abd: or rax, qword ptr [rbp - 0x18]
    rax = v8148;

    // 0x181775ac5: mov rdi, rax
    rdi = v8155;

    // 0x181775acf: mov rsi, rax
    rsi = v8179;

    // 0x181775ad2: add rdx, rdi
    rdx = v8175;

    // 0x181775ad5: mov r11, rax
    r11 = v8179;

    // 0x181775adf: add r11, r8
    r11 = v8017;

    // 0x181775ae2: mov r14, rdx
    r14 = v8186;

    // 0x181775ae5: mov rax, r13
    rax = v8029;

    // 0x181775af2: mov r13, r10
    r13 = v8065;

    // 0x181775b02: mov r12, r10
    r12 = v8249;

    // 0x181775b05: sub r12, r8
    r12 = v8251;

    // 0x181775b0d: mov r8, rdi
    r8 = v8261;

    // 0x181775b10: sbb r8, rax
    r8 = v8263;

    // 0x181775b13: sub r12, rsi
    r12 = v8253;

    // 0x181775b16: sbb r8, rdx
    r8 = v8265;

    // 0x181775b25: add r11, r12
    r11 = v8293;

    // 0x181775b2b: sub rbx, rsi
    rbx = v8021;

    // 0x181775b2e: mov rax, r15
    rax = v8033;

    // 0x181775b31: sbb rax, rdx
    rax = v8332;

    // 0x181775b34: sub rbx, r12
    rbx = v8324;

    // 0x181775b37: mov rdx, rbx
    rdx = v8342;

    // 0x181775b3a: sbb rax, r8
    rax = v8334;

    // 0x181775b3d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7948;

    // 0x181775b49: add rdx, r11
    rdx = v8308;

    // 0x181775b5d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5939;

    // 0x181775b64: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5969;

    // 0x181775b6b: add rax, rdx
    rax = t377;

    // 0x181775b6e: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4470;

    // 0x181775b75: sub rdx, r10
    rdx = v8420;

    // 0x181775b78: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v4457;

    // 0x181775b7f: sbb r8, rdi
    r8 = v8430;

    // 0x181775b82: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v6059;

    // 0x181775b8f: or rcx, r13
    rcx = v8139;

    // 0x181775b92: or rcx, rsi
    rcx = v8461;

    // 0x181775b95: mov r11, rsi
    r11 = v8360;

    // 0x181775b98: or rcx, r9
    rcx = t378;

    // 0x181775b9b: mov r9, qword ptr [rbp - 0x18]
    r9 = v7355;

    // 0x181775b9f: or rcx, r9
    rcx = v8477;

    // 0x181775ba2: mov rax, rcx
    rax = v8486;

    // 0x181775ba8: mov rsi, r8
    rsi = v8432;

    // 0x181775baf: add rdx, rsi
    rdx = v8502;

    // 0x181775bb2: add rax, r10
    rax = v8249;

    // 0x181775bc0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3378;

    // 0x181775bc7: mov rax, rsi
    rax = v8552;

    // 0x181775bd4: and rax, rdx
    rax = t379;

    // 0x181775bd7: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4268;

    // 0x181775bde: add rcx, rsi
    rcx = v8552;

    // 0x181775be1: and rcx, rdx
    rcx = t380;

    // 0x181775be4: mov rdx, rsi
    rdx = v8552;

    // 0x181775be7: shr rdx, 0x27
    rdx = t381;

    // 0x181775bee: adc edx, dword ptr [rbp - 0x1d0]
    rdx = t382;

    // 0x181775bf4: shl rdx, 0x27
    rdx = t383;

    // 0x181775bf8: or rdx, rcx
    rdx = t384;

    // 0x181775c05: imul rax, rdx
    rax = t385;

    // 0x181775c13: imul rbx, rdx
    rbx = t386;

    // 0x181775c17: mov rcx, rsi
    rcx = v8552;

    // 0x181775c1a: sub rax, rsi
    rax = t387;

    // 0x181775c1d: imul rax, qword ptr [rbp - 0x88]
    rax = v8636;

    // 0x181775c25: add rcx, rax
    rcx = t388;

    // 0x181775c28: sub rbx, rcx
    rbx = t389;

    // 0x181775c2b: imul rbx, qword ptr [rbp - 0x20]
    rbx = t390;

    // 0x181775c30: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3335;

    // 0x181775c37: sub rdx, rcx
    rdx = t391;

    // 0x181775c3a: add rcx, rbx
    rcx = t392;

    // 0x181775c3d: sub rdx, rbx
    rdx = t393;

    // 0x181775c40: add rbx, rax
    rbx = t394;

    // 0x181775c43: mov rax, rdx
    rax = v8686;

    // 0x181775c46: mov r10, qword ptr [rbp - 0x40]
    r10 = v7232;

    // 0x181775c4a: imul rax, r10
    rax = v8702;

    // 0x181775c4e: add rcx, rax
    rcx = t395;

    // 0x181775c51: add rbx, rax
    rbx = t396;

    // 0x181775c54: mov rax, r11
    rax = v8475;

    // 0x181775c57: mov rdx, r11
    rdx = v8475;

    // 0x181775c5a: mov r13, qword ptr [rbp - 0x38]
    r13 = v7714;

    // 0x181775c5e: or rdx, r13
    rdx = v8730;

    // 0x181775c68: mov rsi, r9
    rsi = v8484;

    // 0x181775c6b: mov r8, r9
    r8 = v8484;

    // 0x181775c6e: or r8, rdx
    r8 = v8732;

    // 0x181775c75: neg rbx
    rbx = t397;

    // 0x181775c7c: add rbx, rcx
    rbx = v8710;

    // 0x181775c89: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4056;

    // 0x181775c90: sub rdx, qword ptr [rbp - 0x28]
    rdx = v8803;

    // 0x181775c98: mov r9, qword ptr [rbp - 0x110]
    r9 = v5075;

    // 0x181775c9f: or r9, r11
    r9 = v8813;

    // 0x181775ca2: or r9, rsi
    r9 = v8750;

    // 0x181775cd9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3692;

    // 0x181775ce6: mov r8, qword ptr [rbp - 0x148]
    r8 = v3828;

    // 0x181775ced: sub r8, rcx
    r8 = t398;

    // 0x181775cf4: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3794;

    // 0x181775cfe: add rcx, r9
    rcx = v8903;

    // 0x181775d01: sub rsi, r9
    rsi = v8921;

    // 0x181775d04: sub r8, r9
    r8 = v8907;

    // 0x181775d0b: add rcx, rsi
    rcx = v8929;

    // 0x181775d0e: sub r8, rsi
    r8 = v8945;

    // 0x181775d15: add r8, rcx
    r8 = v8957;

    // 0x181775d1f: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v4355;

    // 0x181775d26: shl rsi, 0x27
    rsi = t399;

    // 0x181775d2a: add rsi, qword ptr [rbp - 0x1e0]
    rsi = t400;

    // 0x181775d3b: imul rcx, rsi
    rcx = t401;

    // 0x181775d49: imul r8, rsi
    r8 = t402;

    // 0x181775d4d: add r8, qword ptr [rbp - 0x60]
    r8 = t403;

    // 0x181775d58: or r11, r13
    r11 = v8730;

    // 0x181775d63: or r11, rsi
    r11 = v9049;

    // 0x181775d66: or r11, rax
    r11 = v9062;

    // 0x181775d69: mov r12, qword ptr [rbp - 0x20]
    r12 = v6992;

    // 0x181775d6d: or r11, r12
    r11 = t404;

    // 0x181775d70: or r11, qword ptr [rbp - 0x18]
    r11 = v9078;

    // 0x181775d74: imul r11, r8
    r11 = t405;

    // 0x181775d78: add r11, rcx
    r11 = t406;

    // 0x181775d7b: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4483;

    // 0x181775d82: mov r9, qword ptr [rbp - 0x28]
    r9 = v6013;

    // 0x181775d86: sub rsi, r9
    rsi = v9104;

    // 0x181775d89: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3298;

    // 0x181775d90: or r8, qword ptr [rbp - 0x88]
    r8 = t407;

    // 0x181775d97: or r8, r12
    r8 = t408;

    // 0x181775d9a: imul r8, rsi
    r8 = t409;

    // 0x181775dab: sub rdx, r9
    rdx = v9153;

    // 0x181775dae: sub rdx, r8
    rdx = t410;

    // 0x181775db1: sub rsi, r8
    rsi = t411;

    // 0x181775db4: lea rcx, [r8 + r9]
    rcx = v9132;

    // 0x181775db8: imul rdx, r10
    rdx = v9168;

    // 0x181775dbc: add rcx, rdx
    rcx = t412;

    // 0x181775dbf: mov rax, rsi
    rax = v9176;

    // 0x181775dc2: sub rax, rdx
    rax = t413;

    // 0x181775dca: add rax, rcx
    rax = v9190;

    // 0x181775dd9: add r14, r9
    r14 = v9106;

    // 0x181775de1: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v4509;

    // 0x181775de8: sub rcx, r8
    rcx = v9243;

    // 0x181775df4: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v4522;

    // 0x181775dfb: sbb rsi, r10
    rsi = v9266;

    // 0x181775dfe: mov rax, qword ptr [rbp - 0x58]
    rax = v8155;

    // 0x181775e02: mov r9, rax
    r9 = v9276;

    // 0x181775e0c: mov rdi, rax
    rdi = v9284;

    // 0x181775e0f: add rdx, r9
    rdx = v9280;

    // 0x181775e12: mov r9, rax
    r9 = v9284;

    // 0x181775e15: add r9, r8
    r9 = v9241;

    // 0x181775e18: mov r12, rdx
    r12 = v9291;

    // 0x181775e1e: mov rax, r10
    rax = v9264;

    // 0x181775e25: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6135;

    // 0x181775e2c: mov r13, qword ptr [rbp - 0xf0]
    r13 = v6165;

    // 0x181775e33: lea r15, [r10 + r13]
    r15 = t414;

    // 0x181775e37: mov r13, qword ptr [rbp - 0xc0]
    r13 = v8017;

    // 0x181775e3e: sub r13, r8
    r13 = v9338;

    // 0x181775e41: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8029;

    // 0x181775e48: sbb r8, rax
    r8 = v9348;

    // 0x181775e4b: sub r13, rdi
    r13 = v9340;

    // 0x181775e4e: sbb r8, rdx
    r8 = v9350;

    // 0x181775e51: mov r10, qword ptr [rbp - 0x48]
    r10 = v8240;

    // 0x181775e5d: add r9, r13
    r9 = v9380;

    // 0x181775e60: mov r10, r13
    r10 = v9380;

    // 0x181775e66: mov r13, qword ptr [rbp - 0x100]
    r13 = v6238;

    // 0x181775e74: sub rcx, rdi
    rcx = v9245;

    // 0x181775e77: sbb rsi, rdx
    rsi = v9268;

    // 0x181775e7a: mov rax, qword ptr [rbp - 0xa8]
    rax = v6288;

    // 0x181775e81: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6325;

    // 0x181775e88: add rax, rdx
    rax = t415;

    // 0x181775e8b: sub rcx, r10
    rcx = v9423;

    // 0x181775e8e: sbb rsi, r8
    rsi = v9431;

    // 0x181775e91: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6698;

    // 0x181775e9a: mov r13, qword ptr [rbp - 0x30]
    r13 = v7948;

    // 0x181775ea6: add rcx, r9
    rcx = v9384;

    // 0x181775eac: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4268;

    // 0x181775eb3: mov r10, qword ptr [rbp - 0x28]
    r10 = v6013;

    // 0x181775eb7: sub rdx, r10
    rdx = v9514;

    // 0x181775ebc: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6836;

    // 0x181775ec3: or r9, qword ptr [rbp - 0xe0]
    r9 = t416;

    // 0x181775eca: mov r12, qword ptr [rbp - 0x210]
    r12 = v4283;

    // 0x181775ed1: mov r9, qword ptr [rbp - 0x70]
    r9 = v7996;

    // 0x181775ed9: mov r8, qword ptr [rbp - 0x130]
    r8 = v8370;

    // 0x181775ee5: mov r8, qword ptr [rbp - 0x138]
    r8 = v8389;

    // 0x181775ef1: mov r8, qword ptr [rbp - 0x80]
    r8 = v8514;

    // 0x181775efa: mov r8, qword ptr [rbp - 0x78]
    r8 = v8533;

    // 0x181775f0d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8977;

    // 0x181775f24: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9212;

    // 0x181775f3b: sete al
    rax = t417;

    // 0x181775f3e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6945;

    // 0x181775f45: and ecx, eax
    rcx = t418;

    // 0x181775f47: or rcx, qword ptr [rbp - 0x60]
    rcx = t419;

    // 0x181775f4b: mov rax, qword ptr [rbp - 0x120]
    rax = v4887;

    // 0x181775f52: or rax, rcx
    rax = t420;

    // 0x181775f55: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5004;

    // 0x181775f5c: or rdi, rax
    rdi = t421;

    // 0x181775f5f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4723;

    // 0x181775f66: or rcx, rdi
    rcx = t422;

    // 0x181775f69: mov r11, qword ptr [rbp - 0x18]
    r11 = v7355;

    // 0x181775f6d: or rcx, r11
    rcx = v9718;

    // 0x181775f74: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5353;

    // 0x181775f7b: sub rdx, r10
    rdx = v9738;

    // 0x181775f7e: sub rdx, rcx
    rdx = v9740;

    // 0x181775f89: add rdx, rcx
    rdx = v9734;

    // 0x181775f8c: add rdx, r10
    rdx = v9516;

    // 0x181775f8f: mov rcx, rdx
    rcx = v9768;

    // 0x181775f92: mov rdx, qword ptr [rbp - 0x218]
    rdx = v4548;

    // 0x181775f99: mov r8, qword ptr [rbp - 0x50]
    r8 = v9241;

    // 0x181775f9d: sub rdx, r8
    rdx = v9778;

    // 0x181775fa0: mov rax, qword ptr [rbp - 0x220]
    rax = v4535;

    // 0x181775fa7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9264;

    // 0x181775fab: sbb rax, rdi
    rax = v9790;

    // 0x181775fb6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8836;

    // 0x181775fc0: or rsi, r13
    rsi = v9815;

    // 0x181775fcb: add rsi, r8
    rsi = v9780;

    // 0x181775ff3: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4418;

    // 0x181775ffd: mov r8, qword ptr [rbp - 0x88]
    r8 = v6538;

    // 0x181776004: imul rax, r8
    rax = v9890;

    // 0x181776019: mov r9, qword ptr [rbp - 0x20]
    r9 = v6992;

    // 0x18177601d: imul rdx, r9
    rdx = t423;

    // 0x181776021: add rcx, rdx
    rcx = t424;

    // 0x181776024: add rdx, rax
    rdx = t425;

    // 0x181776031: sub rax, rcx
    rax = t426;

    // 0x181776034: mov r10, r11
    r10 = v9725;

    // 0x18177603b: add rdx, rax
    rdx = v9930;

    // 0x181776048: sub rsi, rdx
    rsi = t427;

    // 0x18177604b: add rax, rcx
    rax = v9922;

    // 0x181776058: add rcx, rax
    rcx = t428;

    // 0x18177605b: mov r11, qword ptr [rbp - 0x38]
    r11 = v7714;

    // 0x181776063: add rcx, rsi
    rcx = v9982;

    // 0x181776078: imul rax, r9
    rax = t429;

    // 0x181776086: add rcx, rax
    rcx = t430;

    // 0x181776093: imul rax, r9
    rax = t431;

    // 0x1817760a1: add rdx, rax
    rdx = t432;

    // 0x1817760a8: add rdx, rcx
    rdx = v10039;

    // 0x1817760bd: imul rax, r9
    rax = t433;

    // 0x1817760cb: add rcx, rax
    rcx = t434;

    // 0x1817760d8: imul rax, r9
    rax = t435;

    // 0x1817760e6: add rdx, rax
    rdx = t436;

    // 0x1817760ed: add rdx, rcx
    rdx = v10094;

    // 0x181776102: add rax, qword ptr [rbp - 0x108]
    rax = t437;

    // 0x181776109: imul rax, r9
    rax = t438;

    // 0x18177610d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7424;

    // 0x181776114: sub rdx, rax
    rdx = t439;

    // 0x181776121: add rcx, rdx
    rcx = t440;

    // 0x181776124: add rax, rdi
    rax = t441;

    // 0x181776131: add rdx, rax
    rdx = t442;

    // 0x181776138: add rdx, rcx
    rdx = v10169;

    // 0x18177614d: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t443;

    // 0x18177615f: lea rax, [rdx + rcx]
    rax = t444;

    // 0x181776163: imul rax, r8
    rax = v10208;

    // 0x181776167: sub rdx, rax
    rdx = t445;

    // 0x181776174: add rsi, rdx
    rsi = t446;

    // 0x181776177: imul rsi, r9
    rsi = t447;

    // 0x18177617b: sub rdx, rsi
    rdx = t448;

    // 0x181776188: add rdi, rdx
    rdi = t449;

    // 0x18177618b: imul rdi, qword ptr [rbp - 0x40]
    rdi = v10246;

    // 0x181776190: sub rdx, rdi
    rdx = t450;

    // 0x181776193: add rcx, rdx
    rcx = t451;

    // 0x18177619a: sub rdx, rcx
    rdx = v10258;

    // 0x1817761a7: add r8, rdx
    r8 = t452;

    // 0x1817761ae: sub rdx, r8
    rdx = v10278;

    // 0x1817761bb: add r9, rdx
    r9 = t453;

    // 0x1817761c2: add rax, qword ptr [rbp - 0x228]
    rax = t454;

    // 0x1817761c9: add rax, rsi
    rax = t455;

    // 0x1817761cc: add rax, rdi
    rax = t456;

    // 0x1817761cf: add rax, rcx
    rax = v10338;

    // 0x1817761d2: add rax, r8
    rax = v10346;

    // 0x1817761d5: add rax, r9
    rax = v10354;

    // 0x1817761e2: add rcx, rax
    rcx = t457;

    // 0x1817761e5: add rcx, qword ptr [rbp - 0x70]
    rcx = t458;

    // 0x1817761f0: pop rbp
    rbp = v2057;

    // 0x1803b802d: mov rsp, r12
    rsp = v9542;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8784;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9233;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9631;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9096;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9655;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v9776;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a302a: mov rbx, r9
    rbx = v10442;

    // 0x1801a302d: mov r15, r8
    r15 = v10420;

    // 0x1801a3049: imul r8, rax
    r8 = t459;

    // 0x1801a304d: mov r13, r8
    r13 = v10615;

    // 0x1801a3050: shr r13, 0x20
    r13 = t460;

    // 0x1801a3054: mov rcx, r8
    rcx = v10615;

    // 0x1801a3057: shr rcx, 0x3c
    rcx = t461;

    // 0x1801a305b: shr r13, cl
    r13 = t462;

    // 0x1801a305e: movabs r12, 0x8acb81d388c3c292
    r12 = 0x8acb81d388c3c292;

    // 0x1801a3072: xor r13, r8
    r13 = t463;

    // 0x1801a3075: imul r13, rax
    r13 = t464;

    // 0x1801a3079: xor r13, r15
    r13 = t465;

    // 0x1801a307c: shl rbx, 0x10
    rbx = t466;

    // 0x1801a3080: or rbx, rdx
    rbx = t467;

    // 0x1801a308d: imul rax, r13
    rax = t468;

    // 0x1801a309b: xor r14, rax
    r14 = t469;

    // 0x1801a30b0: imul rax, r13
    rax = t470;

    // 0x1801a30bb: neg rax
    rax = t471;

    // 0x1801a30be: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a30cc: imul rax, r13
    rax = t472;

    // 0x1801a30d7: neg rax
    rax = t473;

    // 0x1801a30e3: imul r10, r13
    r10 = t474;

    // 0x1801a30f3: mov rdx, r10
    rdx = v10755;

    // 0x1801a30f6: neg rdx
    rdx = t475;

    // 0x1801a30f9: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a3107: imul rax, r13
    rax = t476;

    // 0x1801a3115: xor rsi, r15
    rsi = t477;

    // 0x1801a3118: xor rsi, rax
    rsi = t478;

    // 0x1801a311b: imul r9, r13
    r9 = t479;

    // 0x1801a312b: sub rax, r9
    rax = t480;

    // 0x1801a312e: mov r8, rsi
    r8 = v10799;

    // 0x1801a3131: call rax
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t488;
    *(uint8_t*)0x7fff001fee7e = t489;
    *(uint8_t*)0x7fff001fee7d = t490;
    *(uint8_t*)0x7fff001fee7c = t491;
    *(uint8_t*)0x7fff001fee7b = t492;
    *(uint8_t*)0x7fff001fee7a = t493;
    *(uint8_t*)0x7fff001fee79 = t494;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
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
    *(uint8_t*)0x7fff001feebf = t502;
    *(uint8_t*)0x7fff001feebe = t503;
    *(uint8_t*)0x7fff001feebd = t504;
    *(uint8_t*)0x7fff001feebc = t505;
    *(uint8_t*)0x7fff001feebb = t506;
    *(uint8_t*)0x7fff001feeba = t507;
    *(uint8_t*)0x7fff001feeb9 = t508;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t509;
    *(uint8_t*)0x7fff001feec6 = t510;
    *(uint8_t*)0x7fff001feec5 = t511;
    *(uint8_t*)0x7fff001feec4 = t512;
    *(uint8_t*)0x7fff001feec3 = t513;
    *(uint8_t*)0x7fff001feec2 = t514;
    *(uint8_t*)0x7fff001feec1 = t515;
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
    *(uint8_t*)0x7fff001feee7 = t516;
    *(uint8_t*)0x7fff001feee6 = t517;
    *(uint8_t*)0x7fff001feee5 = t518;
    *(uint8_t*)0x7fff001feee4 = t519;
    *(uint8_t*)0x7fff001feee3 = t520;
    *(uint8_t*)0x7fff001feee2 = t521;
    *(uint8_t*)0x7fff001feee1 = t522;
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
    *(uint8_t*)0x7fff001feeff = t523;
    *(uint8_t*)0x7fff001feefe = t524;
    *(uint8_t*)0x7fff001feefd = t525;
    *(uint8_t*)0x7fff001feefc = t526;
    *(uint8_t*)0x7fff001feefb = t527;
    *(uint8_t*)0x7fff001feefa = t528;
    *(uint8_t*)0x7fff001feef9 = t529;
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
    *(uint8_t*)0x7fff001fef0f = t530;
    *(uint8_t*)0x7fff001fef0e = t531;
    *(uint8_t*)0x7fff001fef0d = t532;
    *(uint8_t*)0x7fff001fef0c = t533;
    *(uint8_t*)0x7fff001fef0b = t534;
    *(uint8_t*)0x7fff001fef0a = t535;
    *(uint8_t*)0x7fff001fef09 = t536;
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
    *(uint8_t*)0x7fff001fef37 = t537;
    *(uint8_t*)0x7fff001fef36 = t538;
    *(uint8_t*)0x7fff001fef35 = t539;
    *(uint8_t*)0x7fff001fef34 = t540;
    *(uint8_t*)0x7fff001fef33 = t541;
    *(uint8_t*)0x7fff001fef32 = t542;
    *(uint8_t*)0x7fff001fef31 = t543;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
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
    *(uint8_t*)0x7fff001fef7f = t551;
    *(uint8_t*)0x7fff001fef7e = t552;
    *(uint8_t*)0x7fff001fef7d = t553;
    *(uint8_t*)0x7fff001fef7c = t554;
    *(uint8_t*)0x7fff001fef7b = t555;
    *(uint8_t*)0x7fff001fef7a = t556;
    *(uint8_t*)0x7fff001fef79 = t557;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t558;
    *(uint8_t*)0x7fff001fefbe = t559;
    *(uint8_t*)0x7fff001fefbd = t560;
    *(uint8_t*)0x7fff001fefbc = t561;
    *(uint8_t*)0x7fff001fefbb = t562;
    *(uint8_t*)0x7fff001fefba = t563;
    *(uint8_t*)0x7fff001fefb9 = t564;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e7610: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809e3a14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809e3a25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181774a0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t558;
    *(uint8_t*)0x7fff001fee36 = t559;
    *(uint8_t*)0x7fff001fee35 = t560;
    *(uint8_t*)0x7fff001fee34 = t561;
    *(uint8_t*)0x7fff001fee33 = t562;
    *(uint8_t*)0x7fff001fee32 = t563;
    *(uint8_t*)0x7fff001fee31 = t564;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181774a32: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t565;
    *(uint8_t*)0x7fff001fee0e = t566;
    *(uint8_t*)0x7fff001fee0d = t567;
    *(uint8_t*)0x7fff001fee0c = t568;
    *(uint8_t*)0x7fff001fee0b = t569;
    *(uint8_t*)0x7fff001fee0a = t570;
    *(uint8_t*)0x7fff001fee09 = t571;
    *(uint64_t*)0x7fff001fee08 = v2798;

    // 0x181774a3d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x181774a4b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t579;
    *(uint8_t*)0x7fff001fedde = t580;
    *(uint8_t*)0x7fff001feddd = t581;
    *(uint8_t*)0x7fff001feddc = t582;
    *(uint8_t*)0x7fff001feddb = t583;
    *(uint8_t*)0x7fff001fedda = t584;
    *(uint8_t*)0x7fff001fedd9 = t585;
    *(uint64_t*)0x7fff001fedd8 = v2840;

    // 0x181774a4f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t586;

    // 0x181774a52: mov eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x181774a54: adc eax, 0
    *(bytes<0>*)<sym> = t588;

    // 0x181774a61: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t589;
    *(uint8_t*)0x7fff001fedee = t590;
    *(uint8_t*)0x7fff001feded = t591;
    *(uint8_t*)0x7fff001fedec = t592;
    *(uint8_t*)0x7fff001fedeb = t593;
    *(uint8_t*)0x7fff001fedea = t594;
    *(uint8_t*)0x7fff001fede9 = t595;
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x181774a77: cmp r8, rax
    *(bytes<0>*)<sym> = 0x853badec126c8f35;

    // 0x181774a7a: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181774a8a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x853badec126c8f36;

    // 0x181774b4d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t596;
    *(uint8_t*)0x7fff001fedae = t597;
    *(uint8_t*)0x7fff001fedad = t598;
    *(uint8_t*)0x7fff001fedac = t599;
    *(uint8_t*)0x7fff001fedab = t600;
    *(uint8_t*)0x7fff001fedaa = t601;
    *(uint8_t*)0x7fff001feda9 = t602;
    *(uint64_t*)0x7fff001feda8 = v3052;

    // 0x181774b7a: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t603;
    *(uint8_t*)0x7fff001fee16 = t604;
    *(uint8_t*)0x7fff001fee15 = t605;
    *(uint8_t*)0x7fff001fee14 = t606;
    *(uint8_t*)0x7fff001fee13 = t607;
    *(uint8_t*)0x7fff001fee12 = t608;
    *(uint8_t*)0x7fff001fee11 = t609;
    *(uint64_t*)0x7fff001fee10 = v3177;

    // 0x181774b82: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v3192;

    // 0x181774bca: cmp rdi, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x181774bd5: and ecx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x181774bd7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t619;
    *(uint8_t*)0x7fff001fed86 = t620;
    *(uint8_t*)0x7fff001fed85 = t621;
    *(uint8_t*)0x7fff001fed84 = t622;
    *(uint8_t*)0x7fff001fed83 = t623;
    *(uint8_t*)0x7fff001fed82 = t624;
    *(uint8_t*)0x7fff001fed81 = t625;
    *(uint64_t*)0x7fff001fed80 = v3298;

    // 0x181774c00: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t626;
    *(uint8_t*)0x7fff001fec2e = t627;
    *(uint8_t*)0x7fff001fec2d = t628;
    *(uint8_t*)0x7fff001fec2c = t629;
    *(uint8_t*)0x7fff001fec2b = t630;
    *(uint8_t*)0x7fff001fec2a = t631;
    *(uint8_t*)0x7fff001fec29 = t632;
    *(uint64_t*)0x7fff001fec28 = v3335;

    // 0x181774c1a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t633;
    *(uint8_t*)0x7fff001fec0e = t634;
    *(uint8_t*)0x7fff001fec0d = t635;
    *(uint8_t*)0x7fff001fec0c = t636;
    *(uint8_t*)0x7fff001fec0b = t637;
    *(uint8_t*)0x7fff001fec0a = t638;
    *(uint8_t*)0x7fff001fec09 = t639;
    *(uint64_t*)0x7fff001fec08 = v3359;

    // 0x181774c2c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t640;
    *(uint8_t*)0x7fff001fed9e = t641;
    *(uint8_t*)0x7fff001fed9d = t642;
    *(uint8_t*)0x7fff001fed9c = t643;
    *(uint8_t*)0x7fff001fed9b = t644;
    *(uint8_t*)0x7fff001fed9a = t645;
    *(uint8_t*)0x7fff001fed99 = t646;
    *(uint64_t*)0x7fff001fed98 = v3382;

    // 0x181774c3e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v3378;

    // 0x181774c48: cmp rax, 0x50
    *(bytes<0>*)<sym> = t654;

    // 0x181774c4c: mov edi, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x181774c51: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t656;
    *(uint8_t*)0x7fff001fed8e = t657;
    *(uint8_t*)0x7fff001fed8d = t658;
    *(uint8_t*)0x7fff001fed8c = t659;
    *(uint8_t*)0x7fff001fed8b = t660;
    *(uint8_t*)0x7fff001fed8a = t661;
    *(uint8_t*)0x7fff001fed89 = t662;
    *(uint64_t*)0x7fff001fed88 = v3402;

    // 0x181774c58: adc edi, 0
    *(bytes<0>*)<sym> = t663;

    // 0x181774c62: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t664;
    *(uint8_t*)0x7fff001fed0e = t665;
    *(uint8_t*)0x7fff001fed0d = t666;
    *(uint8_t*)0x7fff001fed0c = t667;
    *(uint8_t*)0x7fff001fed0b = t668;
    *(uint8_t*)0x7fff001fed0a = t669;
    *(uint8_t*)0x7fff001fed09 = t670;
    *(uint64_t*)0x7fff001fed08 = v3469;

    // 0x181774c76: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t671;
    *(uint8_t*)0x7fff001fed1e = t672;
    *(uint8_t*)0x7fff001fed1d = t673;
    *(uint8_t*)0x7fff001fed1c = t674;
    *(uint8_t*)0x7fff001fed1b = t675;
    *(uint8_t*)0x7fff001fed1a = t676;
    *(uint8_t*)0x7fff001fed19 = t677;
    *(uint64_t*)0x7fff001fed18 = v3499;

    // 0x181774c84: cmp rax, 0x40
    *(bytes<0>*)<sym> = t678;

    // 0x181774c88: adc r14d, 0
    *(bytes<0>*)<sym> = t679;

    // 0x181774c93: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t680;
    *(uint8_t*)0x7fff001fedfe = t681;
    *(uint8_t*)0x7fff001fedfd = t682;
    *(uint8_t*)0x7fff001fedfc = t683;
    *(uint8_t*)0x7fff001fedfb = t684;
    *(uint8_t*)0x7fff001fedfa = t685;
    *(uint8_t*)0x7fff001fedf9 = t686;
    *(uint64_t*)0x7fff001fedf8 = v3547;

    // 0x181774ca1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t687;
    *(uint8_t*)0x7fff001fed16 = t688;
    *(uint8_t*)0x7fff001fed15 = t689;
    *(uint8_t*)0x7fff001fed14 = t690;
    *(uint8_t*)0x7fff001fed13 = t691;
    *(uint8_t*)0x7fff001fed12 = t692;
    *(uint8_t*)0x7fff001fed11 = t693;
    *(uint64_t*)0x7fff001fed10 = v3575;

    // 0x181774cb3: cmp rax, r15
    *(bytes<0>*)<sym> = t694;

    // 0x181774cba: mov edx, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x181774cbd: adc edx, 0
    *(bytes<0>*)<sym> = t696;

    // 0x181774cd0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t697;
    *(uint8_t*)0x7fff001fee06 = t698;
    *(uint8_t*)0x7fff001fee05 = t699;
    *(uint8_t*)0x7fff001fee04 = t700;
    *(uint8_t*)0x7fff001fee03 = t701;
    *(uint8_t*)0x7fff001fee02 = t702;
    *(uint8_t*)0x7fff001fee01 = t703;
    *(uint64_t*)0x7fff001fee00 = v3630;

    // 0x181774cdb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t704;
    *(uint8_t*)0x7fff001fedce = t705;
    *(uint8_t*)0x7fff001fedcd = t706;
    *(uint8_t*)0x7fff001fedcc = t707;
    *(uint8_t*)0x7fff001fedcb = t708;
    *(uint8_t*)0x7fff001fedca = t709;
    *(uint8_t*)0x7fff001fedc9 = t710;
    *(uint64_t*)0x7fff001fedc8 = v3660;

    // 0x181774ce2: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3497;

    // 0x181774cf3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xed46df62ca836203;

    // 0x181774cf6: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x181774d06: cmp r8, rax
    *(bytes<0>*)<sym> = 0xed46df62ca836204;

    // 0x181774d27: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xf0;
    *(uint64_t*)0x7fff001fec48 = v3736;

    // 0x181774d5b: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0xe5;
    *(uint8_t*)0x7fff001fec36 = 0x5d;
    *(uint8_t*)0x7fff001fec35 = 0x87;
    *(uint8_t*)0x7fff001fec34 = 0xc4;
    *(uint8_t*)0x7fff001fec33 = 0xda;
    *(uint8_t*)0x7fff001fec32 = 0x53;
    *(uint8_t*)0x7fff001fec31 = 0xf6;
    *(uint64_t*)0x7fff001fec30 = v3794;

    // 0x181774d66: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3813;

    // 0x181774d75: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t711;
    *(uint8_t*)0x7fff001fecee = t712;
    *(uint8_t*)0x7fff001feced = t713;
    *(uint8_t*)0x7fff001fecec = t714;
    *(uint8_t*)0x7fff001feceb = t715;
    *(uint8_t*)0x7fff001fecea = t716;
    *(uint8_t*)0x7fff001fece9 = t717;
    *(uint64_t*)0x7fff001fece8 = v3828;

    // 0x181774d89: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t718;
    *(uint8_t*)0x7fff001fed36 = t719;
    *(uint8_t*)0x7fff001fed35 = t720;
    *(uint8_t*)0x7fff001fed34 = t721;
    *(uint8_t*)0x7fff001fed33 = t722;
    *(uint8_t*)0x7fff001fed32 = t723;
    *(uint8_t*)0x7fff001fed31 = t724;
    *(uint64_t*)0x7fff001fed30 = v3855;

    // 0x181774da4: cmp rax, 0x40
    *(bytes<0>*)<sym> = t725;

    // 0x181774da8: mov ecx, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x181774dab: adc ecx, 0
    *(bytes<0>*)<sym> = t726;

    // 0x181774dbe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t727;
    *(uint8_t*)0x7fff001fee1e = t728;
    *(uint8_t*)0x7fff001fee1d = t729;
    *(uint8_t*)0x7fff001fee1c = t730;
    *(uint8_t*)0x7fff001fee1b = t731;
    *(uint8_t*)0x7fff001fee1a = t732;
    *(uint8_t*)0x7fff001fee19 = t733;
    *(uint64_t*)0x7fff001fee18 = v3914;

    // 0x181774dd3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3692;

    // 0x181774df0: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t734;
    *(uint8_t*)0x7fff001fed3e = t735;
    *(uint8_t*)0x7fff001fed3d = t736;
    *(uint8_t*)0x7fff001fed3c = t737;
    *(uint8_t*)0x7fff001fed3b = t738;
    *(uint8_t*)0x7fff001fed3a = t739;
    *(uint8_t*)0x7fff001fed39 = t740;
    *(uint64_t*)0x7fff001fed38 = v4002;

    // 0x181774df7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x181774dff: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4032;

    // 0x181774e0f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t741;
    *(uint8_t*)0x7fff001fed96 = t742;
    *(uint8_t*)0x7fff001fed95 = t743;
    *(uint8_t*)0x7fff001fed94 = t744;
    *(uint8_t*)0x7fff001fed93 = t745;
    *(uint8_t*)0x7fff001fed92 = t746;
    *(uint8_t*)0x7fff001fed91 = t747;
    *(uint64_t*)0x7fff001fed90 = v4056;

    // 0x181774e30: cmp rax, r15
    *(bytes<0>*)<sym> = t748;

    // 0x181774e33: mov ebx, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x181774e36: adc ebx, 0
    *(bytes<0>*)<sym> = t749;

    // 0x181774e4d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t750;
    *(uint8_t*)0x7fff001fed26 = t751;
    *(uint8_t*)0x7fff001fed25 = t752;
    *(uint8_t*)0x7fff001fed24 = t753;
    *(uint8_t*)0x7fff001fed23 = t754;
    *(uint8_t*)0x7fff001fed22 = t755;
    *(uint8_t*)0x7fff001fed21 = t756;
    *(uint64_t*)0x7fff001fed20 = v4156;

    // 0x181774e6e: cmp r10, 8
    *(bytes<0>*)<sym> = t757;

    // 0x181774e72: adc r11d, 0
    *(bytes<0>*)<sym> = t758;

    // 0x181774e83: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t759;
    *(uint8_t*)0x7fff001fedd6 = t760;
    *(uint8_t*)0x7fff001fedd5 = t761;
    *(uint8_t*)0x7fff001fedd4 = t762;
    *(uint8_t*)0x7fff001fedd3 = t763;
    *(uint8_t*)0x7fff001fedd2 = t764;
    *(uint8_t*)0x7fff001fedd1 = t765;
    *(uint64_t*)0x7fff001fedd0 = v3874;

    // 0x181774ea3: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4268;

    // 0x181774eb7: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t766;
    *(uint8_t*)0x7fff001fec56 = t767;
    *(uint8_t*)0x7fff001fec55 = t768;
    *(uint8_t*)0x7fff001fec54 = t769;
    *(uint8_t*)0x7fff001fec53 = t770;
    *(uint8_t*)0x7fff001fec52 = t771;
    *(uint8_t*)0x7fff001fec51 = t772;
    *(uint64_t*)0x7fff001fec50 = v4289;

    // 0x181774ec9: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4321;

    // 0x181774ed4: cmp rax, rdx
    *(bytes<0>*)<sym> = t773;

    // 0x181774ed7: adc ecx, r8d
    *(bytes<0>*)<sym> = t774;

    // 0x181774eda: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t775;
    *(uint8_t*)0x7fff001fec5e = t776;
    *(uint8_t*)0x7fff001fec5d = t777;
    *(uint8_t*)0x7fff001fec5c = t778;
    *(uint8_t*)0x7fff001fec5b = t779;
    *(uint8_t*)0x7fff001fec5a = t780;
    *(uint8_t*)0x7fff001fec59 = t781;
    *(uint64_t*)0x7fff001fec58 = v4355;

    // 0x181774ee1: cmp r12, r11
    *(bytes<0>*)<sym> = t782;

    // 0x181774ee4: adc r15d, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x181774eee: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xee;
    *(uint64_t*)0x7fff001fec20 = v4283;

    // 0x181774eff: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xfd;
    *(uint8_t*)0x7fff001fecbe = 0x3a;
    *(uint8_t*)0x7fff001fecbd = 0xd5;
    *(uint8_t*)0x7fff001fecbc = 0x20;
    *(uint8_t*)0x7fff001fecbb = 0x27;
    *(uint8_t*)0x7fff001fecba = 0x3c;
    *(uint8_t*)0x7fff001fecb9 = 0xa9;
    *(uint64_t*)0x7fff001fecb8 = v4418;

    // 0x181774f0a: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4431;

    // 0x181774f15: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4444;

    // 0x181774f20: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4457;

    // 0x181774f2b: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4470;

    // 0x181774f39: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t784;
    *(uint8_t*)0x7fff001fecf6 = t785;
    *(uint8_t*)0x7fff001fecf5 = t786;
    *(uint8_t*)0x7fff001fecf4 = t787;
    *(uint8_t*)0x7fff001fecf3 = t788;
    *(uint8_t*)0x7fff001fecf2 = t789;
    *(uint8_t*)0x7fff001fecf1 = t790;
    *(uint64_t*)0x7fff001fecf0 = v4483;

    // 0x181774f47: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t791;
    *(uint8_t*)0x7fff001fedc6 = t792;
    *(uint8_t*)0x7fff001fedc5 = t793;
    *(uint8_t*)0x7fff001fedc4 = t794;
    *(uint8_t*)0x7fff001fedc3 = t795;
    *(uint8_t*)0x7fff001fedc2 = t796;
    *(uint8_t*)0x7fff001fedc1 = t797;
    *(uint64_t*)0x7fff001fedc0 = v4496;

    // 0x181774f52: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4509;

    // 0x181774f60: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4522;

    // 0x181774f6e: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4535;

    // 0x181774f7c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4548;

    // 0x18177500b: cmp r12, rcx
    *(bytes<0>*)<sym> = t798;

    // 0x181775011: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4723;

    // 0x18177501b: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = t799;
    *(uint32_t*)0x7fff001fecdc = t800;

    // 0x18177502b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t801;
    *(uint8_t*)0x7fff001fee16 = t802;
    *(uint8_t*)0x7fff001fee15 = t803;
    *(uint8_t*)0x7fff001fee14 = t804;
    *(uint8_t*)0x7fff001fee13 = t805;
    *(uint8_t*)0x7fff001fee12 = t806;
    *(uint8_t*)0x7fff001fee11 = t807;
    *(uint64_t*)0x7fff001fee10 = v4398;

    // 0x181775060: mov qword ptr [r14 + r13], rax
    *(uint8_t*)0x7fff001fecc7 = t808;
    *(uint8_t*)0x7fff001fecc6 = t809;
    *(uint8_t*)0x7fff001fecc5 = t810;
    *(uint8_t*)0x7fff001fecc4 = t811;
    *(uint8_t*)0x7fff001fecc3 = t812;
    *(uint8_t*)0x7fff001fecc2 = t813;
    *(uint8_t*)0x7fff001fecc1 = t814;
    *(uint64_t*)0x7fff001fecc0 = v4819;

    // 0x18177506e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t815;
    *(uint8_t*)0x7fff001fed56 = t816;
    *(uint8_t*)0x7fff001fed55 = t817;
    *(uint8_t*)0x7fff001fed54 = t818;
    *(uint8_t*)0x7fff001fed53 = t819;
    *(uint8_t*)0x7fff001fed52 = t820;
    *(uint8_t*)0x7fff001fed51 = t821;
    *(uint64_t*)0x7fff001fed50 = v4688;

    // 0x181775086: cmp r9, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x18177508c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4887;

    // 0x181775097: mov eax, esi
    *(bytes<0>*)<sym> = t823;

    // 0x181775099: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = t824;
    *(uint32_t*)0x7fff001fecd8 = t823;

    // 0x1817750cb: and eax, edx
    *(bytes<0>*)<sym> = t825;

    // 0x1817750cf: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t826;
    *(uint8_t*)0x7fff001fedfa = t827;
    *(uint8_t*)0x7fff001fedf9 = t828;
    *(uint32_t*)0x7fff001fedf8 = v4963;

    // 0x1817750e1: cmp r8, rcx
    *(bytes<0>*)<sym> = t829;

    // 0x1817750e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5004;

    // 0x1817750f6: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = t830;

    // 0x1817750fc: and r9d, eax
    *(bytes<0>*)<sym> = t831;

    // 0x181775122: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b63c7bbcc578375;

    // 0x181775128: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5075;

    // 0x18177513b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4b63c7bbcc578376;

    // 0x181775141: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5105;

    // 0x181775185: cmp rbx, 0x70
    *(bytes<0>*)<sym> = t832;

    // 0x18177518d: mov eax, r10d
    *(bytes<0>*)<sym> = t833;

    // 0x181775190: adc eax, 0
    *(bytes<0>*)<sym> = t834;

    // 0x1817751c1: cmp rax, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t835;

    // 0x1817751cf: adc r9d, 0
    *(bytes<0>*)<sym> = t836;

    // 0x1817751de: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t837;
    *(uint8_t*)0x7fff001fedce = t838;
    *(uint8_t*)0x7fff001fedcd = t839;
    *(uint8_t*)0x7fff001fedcc = t840;
    *(uint8_t*)0x7fff001fedcb = t841;
    *(uint8_t*)0x7fff001fedca = t842;
    *(uint8_t*)0x7fff001fedc9 = t843;
    *(uint64_t*)0x7fff001fedc8 = v5291;

    // 0x1817751fa: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t844;
    *(uint8_t*)0x7fff001fed66 = t845;
    *(uint8_t*)0x7fff001fed65 = t846;
    *(uint8_t*)0x7fff001fed64 = t847;
    *(uint8_t*)0x7fff001fed63 = t848;
    *(uint8_t*)0x7fff001fed62 = t849;
    *(uint8_t*)0x7fff001fed61 = t850;
    *(uint64_t*)0x7fff001fed60 = v5334;

    // 0x181775213: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5353;

    // 0x181775232: cmp r8, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x18177524c: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5437;

    // 0x18177525a: cmp rax, 0x60
    *(bytes<0>*)<sym> = t851;

    // 0x18177525e: mov r8d, r10d
    *(bytes<0>*)<sym> = t833;

    // 0x181775264: adc r8d, 0
    *(bytes<0>*)<sym> = t852;

    // 0x18177526f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t853;
    *(uint8_t*)0x7fff001fed6e = t854;
    *(uint8_t*)0x7fff001fed6d = t855;
    *(uint8_t*)0x7fff001fed6c = t856;
    *(uint8_t*)0x7fff001fed6b = t857;
    *(uint8_t*)0x7fff001fed6a = t858;
    *(uint8_t*)0x7fff001fed69 = t859;
    *(uint64_t*)0x7fff001fed68 = v5490;

    // 0x18177528a: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t860;
    *(uint8_t*)0x7fff001feca6 = t861;
    *(uint8_t*)0x7fff001feca5 = t862;
    *(uint8_t*)0x7fff001feca4 = t863;
    *(uint8_t*)0x7fff001feca3 = t864;
    *(uint8_t*)0x7fff001feca2 = t865;
    *(uint8_t*)0x7fff001feca1 = t866;
    *(uint64_t*)0x7fff001feca0 = v5522;

    // 0x18177529f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5555;

    // 0x1817752a7: cmp rbx, rdx
    *(bytes<0>*)<sym> = t867;

    // 0x1817752ad: mov r8d, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1817752b0: adc r8d, 0
    *(bytes<0>*)<sym> = t869;

    // 0x1817752c4: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t870;
    *(uint8_t*)0x7fff001fed7e = t871;
    *(uint8_t*)0x7fff001fed7d = t872;
    *(uint8_t*)0x7fff001fed7c = t873;
    *(uint8_t*)0x7fff001fed7b = t874;
    *(uint8_t*)0x7fff001fed7a = t875;
    *(uint8_t*)0x7fff001fed79 = t876;
    *(uint64_t*)0x7fff001fed78 = v5601;

    // 0x1817752cf: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t877;
    *(uint8_t*)0x7fff001fec96 = t878;
    *(uint8_t*)0x7fff001fec95 = t879;
    *(uint8_t*)0x7fff001fec94 = t880;
    *(uint8_t*)0x7fff001fec93 = t881;
    *(uint8_t*)0x7fff001fec92 = t882;
    *(uint8_t*)0x7fff001fec91 = t883;
    *(uint64_t*)0x7fff001fec90 = v5631;

    // 0x1817752da: cmp r8, 0x50
    *(bytes<0>*)<sym> = t884;

    // 0x1817752de: mov ebx, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1817752e0: adc ebx, 0
    *(bytes<0>*)<sym> = t885;

    // 0x1817752f7: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5700;

    // 0x181775318: cmp r8, r12
    *(bytes<0>*)<sym> = t886;

    // 0x18177531b: mov r11d, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x18177531e: adc r11d, 0
    *(bytes<0>*)<sym> = t887;

    // 0x181775333: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t888;
    *(uint8_t*)0x7fff001fee06 = t889;
    *(uint8_t*)0x7fff001fee05 = t890;
    *(uint8_t*)0x7fff001fee04 = t891;
    *(uint8_t*)0x7fff001fee03 = t892;
    *(uint8_t*)0x7fff001fee02 = t893;
    *(uint8_t*)0x7fff001fee01 = t894;
    *(uint64_t*)0x7fff001fee00 = v5763;

    // 0x18177533e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t895;
    *(uint8_t*)0x7fff001fed76 = t896;
    *(uint8_t*)0x7fff001fed75 = t897;
    *(uint8_t*)0x7fff001fed74 = t898;
    *(uint8_t*)0x7fff001fed73 = t899;
    *(uint8_t*)0x7fff001fed72 = t900;
    *(uint8_t*)0x7fff001fed71 = t901;
    *(uint64_t*)0x7fff001fed70 = v5791;

    // 0x181775345: cmp rax, rdx
    *(bytes<0>*)<sym> = t902;

    // 0x181775348: adc ecx, 0
    *(bytes<0>*)<sym> = t903;

    // 0x18177535d: mov qword ptr [rdx + r15], r13
    *(uint8_t*)0x7fff001fecc7 = t904;
    *(uint8_t*)0x7fff001fecc6 = t905;
    *(uint8_t*)0x7fff001fecc5 = t906;
    *(uint8_t*)0x7fff001fecc4 = t907;
    *(uint8_t*)0x7fff001fecc3 = t908;
    *(uint8_t*)0x7fff001fecc2 = t909;
    *(uint8_t*)0x7fff001fecc1 = t910;
    *(uint64_t*)0x7fff001fecc0 = v5827;

    // 0x181775372: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5872;

    // 0x18177538e: cmp rax, r12
    *(bytes<0>*)<sym> = t911;

    // 0x181775398: mov edx, r10d
    *(bytes<0>*)<sym> = t912;

    // 0x18177539b: adc edx, 0
    *(bytes<0>*)<sym> = t913;

    // 0x1817753cb: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t914;
    *(uint8_t*)0x7fff001fec86 = t915;
    *(uint8_t*)0x7fff001fec85 = t916;
    *(uint8_t*)0x7fff001fec84 = t917;
    *(uint8_t*)0x7fff001fec83 = t918;
    *(uint8_t*)0x7fff001fec82 = t919;
    *(uint8_t*)0x7fff001fec81 = t920;
    *(uint64_t*)0x7fff001fec80 = v5939;

    // 0x1817753d6: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t921;
    *(uint8_t*)0x7fff001fec8e = t922;
    *(uint8_t*)0x7fff001fec8d = t923;
    *(uint8_t*)0x7fff001fec8c = t924;
    *(uint8_t*)0x7fff001fec8b = t925;
    *(uint8_t*)0x7fff001fec8a = t926;
    *(uint8_t*)0x7fff001fec89 = t927;
    *(uint64_t*)0x7fff001fec88 = v5969;

    // 0x1817753eb: cmp rdx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817753f8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6013;

    // 0x181775411: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6059;

    // 0x181775422: cmp rax, 0x70
    *(bytes<0>*)<sym> = t928;

    // 0x181775429: mov edi, ecx
    *(bytes<0>*)<sym> = t929;

    // 0x18177542b: adc edi, 0
    *(bytes<0>*)<sym> = t930;

    // 0x181775438: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t931;
    *(uint8_t*)0x7fff001fedf6 = t932;
    *(uint8_t*)0x7fff001fedf5 = t933;
    *(uint8_t*)0x7fff001fedf4 = t934;
    *(uint8_t*)0x7fff001fedf3 = t935;
    *(uint8_t*)0x7fff001fedf2 = t936;
    *(uint8_t*)0x7fff001fedf1 = t937;
    *(uint64_t*)0x7fff001fedf0 = v6109;

    // 0x181775450: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t938;
    *(uint8_t*)0x7fff001fed3e = t939;
    *(uint8_t*)0x7fff001fed3d = t940;
    *(uint8_t*)0x7fff001fed3c = t941;
    *(uint8_t*)0x7fff001fed3b = t942;
    *(uint8_t*)0x7fff001fed3a = t943;
    *(uint8_t*)0x7fff001fed39 = t944;
    *(uint64_t*)0x7fff001fed38 = v6135;

    // 0x18177545b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t945;
    *(uint8_t*)0x7fff001fed46 = t946;
    *(uint8_t*)0x7fff001fed45 = t947;
    *(uint8_t*)0x7fff001fed44 = t948;
    *(uint8_t*)0x7fff001fed43 = t949;
    *(uint8_t*)0x7fff001fed42 = t950;
    *(uint8_t*)0x7fff001fed41 = t951;
    *(uint64_t*)0x7fff001fed40 = v6165;

    // 0x181775469: cmp r8, 0x70
    *(bytes<0>*)<sym> = 0x0;

    // 0x181775484: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6238;

    // 0x181775495: cmp rax, 0x60
    *(bytes<0>*)<sym> = t952;

    // 0x181775499: adc ecx, 0
    *(bytes<0>*)<sym> = t953;

    // 0x1817754a3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t954;
    *(uint8_t*)0x7fff001fed8e = t955;
    *(uint8_t*)0x7fff001fed8d = t956;
    *(uint8_t*)0x7fff001fed8c = t957;
    *(uint8_t*)0x7fff001fed8b = t958;
    *(uint8_t*)0x7fff001fed8a = t959;
    *(uint8_t*)0x7fff001fed89 = t960;
    *(uint64_t*)0x7fff001fed88 = v6288;

    // 0x1817754bb: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t961;
    *(uint8_t*)0x7fff001fed4e = t962;
    *(uint8_t*)0x7fff001fed4d = t963;
    *(uint8_t*)0x7fff001fed4c = t964;
    *(uint8_t*)0x7fff001fed4b = t965;
    *(uint8_t*)0x7fff001fed4a = t966;
    *(uint8_t*)0x7fff001fed49 = t967;
    *(uint64_t*)0x7fff001fed48 = v6325;

    // 0x1817754c2: cmp rdx, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x181775555: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t968;
    *(uint8_t*)0x7fff001fed2e = t969;
    *(uint8_t*)0x7fff001fed2d = t970;
    *(uint8_t*)0x7fff001fed2c = t971;
    *(uint8_t*)0x7fff001fed2b = t972;
    *(uint8_t*)0x7fff001fed2a = t973;
    *(uint8_t*)0x7fff001fed29 = t974;
    *(uint64_t*)0x7fff001fed28 = v6510;

    // 0x18177556d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6538;

    // 0x1817755f4: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6698;

    // 0x1817755fd: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x9e;

    // 0x181775610: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t975;
    *(uint8_t*)0x7fff001fed56 = t976;
    *(uint8_t*)0x7fff001fed55 = t977;
    *(uint8_t*)0x7fff001fed54 = t978;
    *(uint8_t*)0x7fff001fed53 = t979;
    *(uint8_t*)0x7fff001fed52 = t980;
    *(uint8_t*)0x7fff001fed51 = t981;
    *(uint64_t*)0x7fff001fed50 = v6735;

    // 0x18177561b: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t982;
    *(uint8_t*)0x7fff001fee2d = t982;

    // 0x181775653: mov qword ptr [rax + rcx], r15
    *(uint64_t*)0x7fff001fecc0 = v6801;

    // 0x18177566e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t983;
    *(uint8_t*)0x7fff001fed5e = t984;
    *(uint8_t*)0x7fff001fed5d = t985;
    *(uint8_t*)0x7fff001fed5c = t986;
    *(uint8_t*)0x7fff001fed5b = t987;
    *(uint8_t*)0x7fff001fed5a = t988;
    *(uint8_t*)0x7fff001fed59 = t989;
    *(uint64_t*)0x7fff001fed58 = v6836;

    // 0x181775678: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t990;
    *(uint8_t*)0x7fff001fee2e = t990;

    // 0x1817756aa: mov ecx, eax
    *(bytes<0>*)<sym> = t991;

    // 0x1817756bb: cmp r9, rdx
    *(bytes<0>*)<sym> = t992;

    // 0x1817756c1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6945;

    // 0x1817756cb: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t993;
    *(uint8_t*)0x7fff001fee2f = t993;

    // 0x1817756d0: movzx eax, cl
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x1817756d3: and eax, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t996;

    // 0x1817756d6: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t997;

    // 0x1817756d9: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t998;

    // 0x1817756dc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t999;
    *(uint8_t*)0x7fff001fee16 = t1000;
    *(uint8_t*)0x7fff001fee15 = t1001;
    *(uint8_t*)0x7fff001fee14 = t1002;
    *(uint8_t*)0x7fff001fee13 = t1003;
    *(uint8_t*)0x7fff001fee12 = t1004;
    *(uint8_t*)0x7fff001fee11 = t1005;
    *(uint64_t*)0x7fff001fee10 = v6992;

    // 0x1817757ab: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7232;

    // 0x18177580f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x356f3023def5715e;

    // 0x181775822: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7355;

    // 0x181775852: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xc2;
    *(uint8_t*)0x7fff001fed6e = 0x4;
    *(uint8_t*)0x7fff001fed6d = 0xe9;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xf1;
    *(uint8_t*)0x7fff001fed6a = 0x21;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v7424;

    // 0x18177585f: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t1006;
    *(uint8_t*)0x7fff001fecb6 = t1007;
    *(uint8_t*)0x7fff001fecb5 = t1008;
    *(uint8_t*)0x7fff001fecb4 = t1009;
    *(uint8_t*)0x7fff001fecb3 = t1010;
    *(uint8_t*)0x7fff001fecb2 = t1011;
    *(uint8_t*)0x7fff001fecb1 = t1012;
    *(uint64_t*)0x7fff001fecb0 = v7022;

    // 0x181775866: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t1013;
    *(uint8_t*)0x7fff001fecae = t1014;
    *(uint8_t*)0x7fff001fecad = t1015;
    *(uint8_t*)0x7fff001fecac = t1016;
    *(uint8_t*)0x7fff001fecab = t1017;
    *(uint8_t*)0x7fff001fecaa = t1018;
    *(uint8_t*)0x7fff001feca9 = t1019;
    *(uint64_t*)0x7fff001feca8 = v7245;

    // 0x18177594b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7714;

    // 0x1817759ba: cmp r13, rcx
    *(bytes<0>*)<sym> = t1020;

    // 0x181775a22: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7948;

    // 0x181775a44: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1021;
    *(uint8_t*)0x7fff001fedc6 = t1022;
    *(uint8_t*)0x7fff001fedc5 = t1023;
    *(uint8_t*)0x7fff001fedc4 = t1024;
    *(uint8_t*)0x7fff001fedc3 = t1025;
    *(uint8_t*)0x7fff001fedc2 = t1026;
    *(uint8_t*)0x7fff001fedc1 = t1027;
    *(uint64_t*)0x7fff001fedc0 = v7996;

    // 0x181775a99: mov edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t830;

    // 0x181775a9e: mov eax, dword ptr [rbp - 0x154]
    *(bytes<0>*)<sym> = t800;

    // 0x181775aa6: movzx r9d, al
    *(bytes<0>*)<sym> = t1028;
    *(bytes<0>*)<sym> = t1029;

    // 0x181775aaa: and r9d, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t1030;

    // 0x181775ab1: or ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1031;

    // 0x181775ac1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1032;
    *(uint8_t*)0x7fff001fedde = t1033;
    *(uint8_t*)0x7fff001feddd = t1034;
    *(uint8_t*)0x7fff001feddc = t1035;
    *(uint8_t*)0x7fff001feddb = t1036;
    *(uint8_t*)0x7fff001fedda = t1037;
    *(uint8_t*)0x7fff001fedd9 = t1038;
    *(uint64_t*)0x7fff001fedd8 = v8155;

    // 0x181775ad8: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8017;

    // 0x181775ae8: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8029;

    // 0x181775b21: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8240;

    // 0x181775b4c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8370;

    // 0x181775b56: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8389;

    // 0x181775bb5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8514;

    // 0x181775bbc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8533;

    // 0x181775beb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181775bee: adc edx, dword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = t1039;

    // 0x181775c61: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8732;

    // 0x181775c71: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8754;

    // 0x181775ca9: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8836;

    // 0x181775d18: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0xf1;
    *(uint64_t*)0x7fff001fece8 = v8977;

    // 0x181775d5f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9049;

    // 0x181775dcd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t1040;
    *(uint8_t*)0x7fff001fecf6 = t1041;
    *(uint8_t*)0x7fff001fecf5 = t1042;
    *(uint8_t*)0x7fff001fecf4 = t1043;
    *(uint8_t*)0x7fff001fecf3 = t1044;
    *(uint8_t*)0x7fff001fecf2 = t1045;
    *(uint8_t*)0x7fff001fecf1 = t1046;
    *(uint64_t*)0x7fff001fecf0 = v9212;

    // 0x181775deb: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9241;

    // 0x181775e21: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9264;

    // 0x181775e95: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x181775ed5: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t1047;
    *(uint8_t*)0x7fff001fee46 = t1048;
    *(uint8_t*)0x7fff001fee45 = t1049;
    *(uint8_t*)0x7fff001fee44 = t1050;
    *(uint8_t*)0x7fff001fee43 = t1051;
    *(uint8_t*)0x7fff001fee42 = t1052;
    *(uint8_t*)0x7fff001fee41 = t1053;
    *(uint64_t*)0x7fff001fee40 = v9544;

    // 0x181775ee0: mov qword ptr [r12 + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9557;

    // 0x181775eec: mov qword ptr [r12 + 0x20], r8
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9570;

    // 0x181775ef5: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v9583;

    // 0x181775efe: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9596;

    // 0x181775f03: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t1054;
    *(uint8_t*)0x7fff001fee7e = t1055;
    *(uint8_t*)0x7fff001fee7d = t1056;
    *(uint8_t*)0x7fff001fee7c = t1057;
    *(uint8_t*)0x7fff001fee7b = t1058;
    *(uint8_t*)0x7fff001fee7a = t1059;
    *(uint8_t*)0x7fff001fee79 = t1060;
    *(uint64_t*)0x7fff001fee78 = v8784;

    // 0x181775f08: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9233;

    // 0x181775f14: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0xf1;
    *(uint64_t*)0x7fff001feec0 = v9631;

    // 0x181775f1c: mov qword ptr [r12 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t1061;
    *(uint8_t*)0x7fff001feefe = t1062;
    *(uint8_t*)0x7fff001feefd = t1063;
    *(uint8_t*)0x7fff001feefc = t1064;
    *(uint8_t*)0x7fff001feefb = t1065;
    *(uint8_t*)0x7fff001feefa = t1066;
    *(uint8_t*)0x7fff001feef9 = t1067;
    *(uint64_t*)0x7fff001feef8 = v9096;

    // 0x181775f2b: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1068;
    *(uint8_t*)0x7fff001fef0e = t1069;
    *(uint8_t*)0x7fff001fef0d = t1070;
    *(uint8_t*)0x7fff001fef0c = t1071;
    *(uint8_t*)0x7fff001fef0b = t1072;
    *(uint8_t*)0x7fff001fef0a = t1073;
    *(uint8_t*)0x7fff001fef09 = t1074;
    *(uint64_t*)0x7fff001fef08 = v9655;

    // 0x181775f33: mov qword ptr [r12 + 0x140], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9498;

    // 0x181775f45: and ecx, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x181775fae: mov qword ptr [r12 + 0x148], rsi
    *(uint64_t*)0x7fff001fef88 = v9506;

    // 0x181775fd1: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v9776;

    // 0x181775fd9: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v9845;

    // 0x181775fe1: mov qword ptr [r12 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v9837;

    // 0x181776066: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdc = t1079;
    *(uint8_t*)0x7fff001fefdb = t1080;
    *(uint8_t*)0x7fff001fefda = t1081;
    *(uint8_t*)0x7fff001fefd9 = t1082;
    *(uint64_t*)0x7fff001fefd8 = v9996;

    // 0x1817760ab: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t1083;
    *(uint8_t*)0x7fff001fefe6 = t1084;
    *(uint8_t*)0x7fff001fefe5 = t1085;
    *(uint8_t*)0x7fff001fefe4 = t1086;
    *(uint8_t*)0x7fff001fefe3 = t1087;
    *(uint8_t*)0x7fff001fefe2 = t1088;
    *(uint8_t*)0x7fff001fefe1 = t1089;
    *(uint64_t*)0x7fff001fefe0 = v10051;

    // 0x1817760f0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1090;
    *(uint8_t*)0x7fff001fefee = t1091;
    *(uint8_t*)0x7fff001fefed = t1092;
    *(uint8_t*)0x7fff001fefec = t1093;
    *(uint8_t*)0x7fff001fefeb = t1094;
    *(uint8_t*)0x7fff001fefea = t1095;
    *(uint8_t*)0x7fff001fefe9 = t1096;
    *(uint64_t*)0x7fff001fefe8 = v10106;

    // 0x18177613b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t1097;
    *(uint8_t*)0x7fff001feff6 = t1098;
    *(uint8_t*)0x7fff001feff5 = t1099;
    *(uint8_t*)0x7fff001feff4 = t1100;
    *(uint8_t*)0x7fff001feff3 = t1101;
    *(uint8_t*)0x7fff001feff2 = t1102;
    *(uint8_t*)0x7fff001feff1 = t1103;
    *(uint64_t*)0x7fff001feff0 = v10181;

    // 0x1803b8030: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1803b8035;

    // 0x1803b803d: call 0x1801a301a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1803b8042;

    // 0x1801a301a: push r15
    *(uint8_t*)0x7fff001feff7 = t1104;
    *(uint8_t*)0x7fff001feff6 = t1105;
    *(uint8_t*)0x7fff001feff5 = t1106;
    *(uint8_t*)0x7fff001feff4 = t1107;
    *(uint8_t*)0x7fff001feff3 = t1108;
    *(uint8_t*)0x7fff001feff2 = t1109;
    *(uint8_t*)0x7fff001feff1 = t1110;
    *(uint64_t*)0x7fff001feff0 = v10436;

    // 0x1801a301c: push r14
    *(uint8_t*)0x7fff001fefef = t1111;
    *(uint8_t*)0x7fff001fefee = t1112;
    *(uint8_t*)0x7fff001fefed = t1113;
    *(uint8_t*)0x7fff001fefec = t1114;
    *(uint8_t*)0x7fff001fefeb = t1115;
    *(uint8_t*)0x7fff001fefea = t1116;
    *(uint8_t*)0x7fff001fefe9 = t1117;
    *(uint64_t*)0x7fff001fefe8 = v10440;

    // 0x1801a301e: push r13
    *(uint8_t*)0x7fff001fefe7 = t1118;
    *(uint8_t*)0x7fff001fefe6 = t1119;
    *(uint8_t*)0x7fff001fefe5 = t1120;
    *(uint8_t*)0x7fff001fefe4 = t1121;
    *(uint8_t*)0x7fff001fefe3 = t1122;
    *(uint8_t*)0x7fff001fefe2 = t1123;
    *(uint8_t*)0x7fff001fefe1 = t1124;
    *(uint64_t*)0x7fff001fefe0 = v10460;

    // 0x1801a3020: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10450;

    // 0x1801a3022: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1125;
    *(uint8_t*)0x7fff001fefd6 = t1126;
    *(uint8_t*)0x7fff001fefd5 = t1127;
    *(uint8_t*)0x7fff001fefd4 = t1128;
    *(uint8_t*)0x7fff001fefd3 = t1129;
    *(uint8_t*)0x7fff001fefd2 = t1130;
    *(uint8_t*)0x7fff001fefd1 = t1131;
    *(uint64_t*)0x7fff001fefd0 = v10456;

    // 0x1801a3023: push rdi
    *(uint8_t*)0x7fff001fefcf = t1132;
    *(uint8_t*)0x7fff001fefce = t1133;
    *(uint8_t*)0x7fff001fefcd = t1134;
    *(uint8_t*)0x7fff001fefcc = t1135;
    *(uint8_t*)0x7fff001fefcb = t1136;
    *(uint8_t*)0x7fff001fefca = t1137;
    *(uint8_t*)0x7fff001fefc9 = t1138;
    *(uint64_t*)0x7fff001fefc8 = v10414;

    // 0x1801a3024: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1139;
    *(uint8_t*)0x7fff001fefc6 = t1140;
    *(uint8_t*)0x7fff001fefc5 = t1141;
    *(uint8_t*)0x7fff001fefc4 = t1142;
    *(uint8_t*)0x7fff001fefc3 = t1143;
    *(uint8_t*)0x7fff001fefc2 = t1144;
    *(uint8_t*)0x7fff001fefc1 = t1145;
    *(uint64_t*)0x7fff001fefc0 = v10470;

    // 0x1801a3025: push rbx
    *(uint8_t*)0x7fff001fefbf = t1146;
    *(uint8_t*)0x7fff001fefbe = t1147;
    *(uint8_t*)0x7fff001fefbd = t1148;
    *(uint8_t*)0x7fff001fefbc = t1149;
    *(uint8_t*)0x7fff001fefbb = t1150;
    *(uint8_t*)0x7fff001fefba = t1151;
    *(uint8_t*)0x7fff001fefb9 = t1152;
    *(uint64_t*)0x7fff001fefb8 = v10448;

    // 0x1801a3030: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10428;

    // 0x1801a30a3: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fef9f = t1153;
    *(uint8_t*)0x7fff001fef9e = t1154;
    *(uint8_t*)0x7fff001fef9d = t1155;
    *(uint8_t*)0x7fff001fef9c = t1156;
    *(uint8_t*)0x7fff001fef9b = t1157;
    *(uint8_t*)0x7fff001fef9a = t1158;
    *(uint8_t*)0x7fff001fef99 = t1159;
    *(uint64_t*)0x7fff001fef98 = v10688;

    // 0x1801a30de: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10742;

    // 0x1801a30ee: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef8f = t1160;
    *(uint8_t*)0x7fff001fef8e = t1161;
    *(uint8_t*)0x7fff001fef8d = t1162;
    *(uint8_t*)0x7fff001fef8c = t1163;
    *(uint8_t*)0x7fff001fef8b = t1164;
    *(uint8_t*)0x7fff001fef8a = t1165;
    *(uint8_t*)0x7fff001fef89 = t1166;
    *(uint64_t*)0x7fff001fef88 = v10755;

    // 0x1801a3126: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefa7 = t1167;
    *(uint8_t*)0x7fff001fefa6 = t1168;
    *(uint8_t*)0x7fff001fefa5 = t1169;
    *(uint8_t*)0x7fff001fefa4 = t1170;
    *(uint8_t*)0x7fff001fefa3 = t1171;
    *(uint8_t*)0x7fff001fefa2 = t1172;
    *(uint8_t*)0x7fff001fefa1 = t1173;
    *(uint64_t*)0x7fff001fefa0 = v10806;

    // 0x1801a3131: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x1a;
    *(uint8_t*)0x7fff001fef59 = 0x31;
    *(uint64_t*)0x7fff001fef58 = 0x1801a3133;

    // 0x7dd1c8a6f99d5692: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1174;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1174;

    // 0x7dd1c8a6f99d5694: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1175;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1175;

    // 0x7dd1c8a6f99d5696: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1176;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1176;

    // 0x7dd1c8a6f99d5698: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1177;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1177;

    // 0x7dd1c8a6f99d569a: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1178;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1178;

    // 0x7dd1c8a6f99d569c: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1179;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1179;

    // 0x7dd1c8a6f99d569e: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1180;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1180;

    // 0x7dd1c8a6f99d56a0: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1181;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1181;

    // 0x7dd1c8a6f99d56a2: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1182;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1182;

    // 0x7dd1c8a6f99d56a4: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1183;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1183;

    // 0x7dd1c8a6f99d56a6: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1184;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1184;

    // 0x7dd1c8a6f99d56a8: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1185;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1185;

    // 0x7dd1c8a6f99d56aa: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1186;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1186;

    // 0x7dd1c8a6f99d56ac: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1187;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1187;

    // 0x7dd1c8a6f99d56ae: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1188;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1188;

    // 0x7dd1c8a6f99d56b0: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1189;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1189;

    // 0x7dd1c8a6f99d56b2: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1190;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1190;

    // 0x7dd1c8a6f99d56b4: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1191;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1191;

    // 0x7dd1c8a6f99d56b6: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1192;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1192;

    // 0x7dd1c8a6f99d56b8: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1193;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1193;

    // 0x7dd1c8a6f99d56ba: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1194;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1194;

    // 0x7dd1c8a6f99d56bc: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1195;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1195;

    // 0x7dd1c8a6f99d56be: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1196;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1196;

    // 0x7dd1c8a6f99d56c0: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1197;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1197;

    // 0x7dd1c8a6f99d56c2: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1198;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1198;

    // 0x7dd1c8a6f99d56c4: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1199;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1199;

    // 0x7dd1c8a6f99d56c6: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1200;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1200;

    // 0x7dd1c8a6f99d56c8: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1201;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1201;

    // 0x7dd1c8a6f99d56ca: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1202;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1202;

    // 0x7dd1c8a6f99d56cc: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1203;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1203;

    // 0x7dd1c8a6f99d56ce: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1204;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1204;

    // 0x7dd1c8a6f99d56d0: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1205;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1205;

    // 0x7dd1c8a6f99d56d2: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1206;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1206;

    // 0x7dd1c8a6f99d56d4: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1207;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1207;

    // 0x7dd1c8a6f99d56d6: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1208;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1208;

    // 0x7dd1c8a6f99d56d8: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1209;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1209;

    // 0x7dd1c8a6f99d56da: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1210;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1210;

    // 0x7dd1c8a6f99d56dc: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1211;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1211;

    // 0x7dd1c8a6f99d56de: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1212;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1212;

    // 0x7dd1c8a6f99d56e0: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1213;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1213;

    // 0x7dd1c8a6f99d56e2: add byte ptr [rax], al
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1214;
    *(uint8_t*)0x7dd1c8a6f99d5692 = t1214;
```
