# Devirtualized pseudocode — chain bdll_18040704d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040704d` |
| seed | `0xbe5fa773cbb708ef` |
| insns_emulated | `3753` |
| expected_insns | `1041` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6a71` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1000 |
| raw mem_writes | 6569 |
| stmts after lifting | 2421 |
| constant-only writes before fold | 1005 |
| constant-only writes after fold  | 1005 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 463 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff0c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6a73
```

## CSE common sub-expressions

```
    t1 = (v2796 & v2794)
    t2 = (0x38 + v2792)
    t3 = (v2818 >> 0x26)
    t4 = (v2816 & v2794)
    t5 = zext<?>(v2855)
    t6 = zext<?>(v2858)
    t7 = (v2859 << 0x26)
    t8 = (v2867 | v2840)
    t9 = (v2943 - v2874)
   t10 = (v3013 - v2874)
   t11 = (v3021 - v2955)
   t12 = (v3037 + v3029)
   t13 = (v2955 + v2874)
   t14 = (v3047 + v3049)
   t15 = (v2945 - v2955)
   t16 = (v3102 - v3049)
   t17 = (v3138 ^ v3136)
   t18 = (v3140 * v3136)
   t19 = (v3151 >> 0x3c)
   t20 = (v3160 >> 0x20)
   t21 = (v3162 >> (zext<64>(extract<7:0>(v3153)) & 0x3f))
   t22 = (v3169 ^ v3147)
   t23 = (v3184 * v3136)
   t24 = (v3197 ^ v3195)
   t25 = (v3199 * v3195)
   t26 = (v3210 >> 0x3c)
   t27 = (v3219 >> 0x20)
   t28 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t29 = (v3228 ^ v3206)
   t30 = (v3244 ^ v3242)
   t31 = (v3257 * v3242)
   t32 = (v3268 >> 0x3c)
   t33 = (v3277 >> 0x20)
   t34 = (v3279 >> (zext<64>(extract<7:0>(v3270)) & 0x3f))
   t35 = (v3235 * v3195)
   t36 = (v3286 ^ v3264)
   t37 = (v3297 * v3242)
   t38 = (v3134 ^ v3308)
   t39 = (v3310 * v3308)
   t40 = (v3321 >> 0x3c)
   t41 = (v3330 >> 0x20)
   t42 = (v3332 >> (zext<64>(extract<7:0>(v3323)) & 0x3f))
   t43 = (v3339 ^ v3317)
   t44 = (v3346 * v3308)
   t45 = (v3293 ^ v3191)
   t46 = (v3304 ^ v3191)
   t47 = (v3353 ^ v3191)
   t48 = concat(0x0, ((v3404 == 0) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v3404 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3450 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3450 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v3489 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v3489 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3510)
   t55 = concat(extract<63:8>(v3511), (((v3450 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0)))
   t56 = zext<?>(v3521)
   t57 = zext<?>(v3524)
   t58 = (v3543 * v3525)
   t59 = (v3545 + v2234)
   t60 = zext<?>(v3711)
   t61 = (0x20 + v3758)
   t62 = (v3760 & v3762)
   t63 = zext<?>(v3781)
   t64 = zext<?>(v3784)
   t65 = (v3785 << 0x26)
   t66 = (v3793 | v3764)
   t67 = (v3809 - v3800)
   t68 = (0x40 + v3758)
   t69 = (v3829 & v3762)
   t70 = zext<?>(v3846)
   t71 = zext<?>(v3849)
   t72 = (v3850 << 0x26)
   t73 = (v3858 | v3831)
   t74 = (v3872 - v3865)
   t75 = zext<?>(v3886)
   t76 = (0x50 + v3758)
   t77 = (v3889 & v3762)
   t78 = zext<?>(v3906)
   t79 = (v3907 << 0x26)
   t80 = (v3915 | v3891)
   t81 = (v3929 - v3922)
   t82 = zext<?>(v3943)
   t83 = (v4292 ^ v4288)
   t84 = (v4294 * v4288)
   t85 = (v4305 >> 0x3c)
   t86 = (v4314 >> 0x20)
   t87 = (v4316 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t88 = (v4323 ^ v4301)
   t89 = (v4341 ^ v4339)
   t90 = (v4345 * v4339)
   t91 = (v4356 >> 0x3c)
   t92 = (v4365 >> 0x20)
   t93 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t94 = (v4337 * v4288)
   t95 = (v4381 ^ v3191)
   t96 = (v4374 ^ v4352)
   t97 = (v4403 * v4339)
   t98 = (v4343 ^ v4414)
   t99 = (v4418 * v4414)
  t100 = (v4429 >> 0x3c)
  t101 = (v4438 >> 0x20)
  t102 = (v4440 >> (zext<64>(extract<7:0>(v4431)) & 0x3f))
  t103 = (v4447 ^ v4425)
  t104 = (v4454 * v4414)
  t105 = (v4511 + v4385)
  t106 = (v4513 * v3525)
  t107 = (v4534 - v4521)
  t108 = (v4461 ^ v4410)
  t109 = (v4584 ^ v4582)
  t110 = (v4586 * v4582)
  t111 = (v4597 >> 0x3c)
  t112 = (v4606 >> 0x20)
  t113 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
  t114 = (v4615 ^ v4593)
  t115 = (v4643 * v4582)
  t116 = (v4650 ^ v4410)
  t117 = concat(extract<63:8>(v4593), ((v4669 == 1) ? 0x1 : 0x0))
  t118 = (v4679 ^ v4677)
  t119 = (v4681 * v4677)
  t120 = (v4692 >> 0x3c)
  t121 = (v4701 >> 0x20)
  t122 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
  t123 = (v4710 ^ v4688)
  t124 = (v4737 * v4677)
  t125 = (v4744 ^ v4410)
  t126 = concat(0xecbb259b8dbb2c, ((v4763 == 1) ? 0x1 : 0x0))
  t127 = (v4416 ^ v4771)
  t128 = (v4773 * v4771)
  t129 = (v4784 >> 0x3c)
  t130 = (v4793 >> 0x20)
  t131 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
  t132 = (v4802 ^ v4780)
  t133 = (v4813 * v4771)
  t134 = (v4820 ^ v4410)
  t135 = (v4557 + v4521)
  t136 = (v4824 - v4831)
  t137 = (v4847 + v4839)
  t138 = zext<?>(v4857)
  t139 = concat(extract<63:8>(v4858), (((v4669 == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v4858), ((((v4669 == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) & ((v4763 == 1) ? 0x1 : 0x0)))
  t141 = zext<?>(v4875)
  t142 = zext<?>(v4878)
  t143 = (v4849 * v4879)
  t144 = (v4897 + v4831)
  t145 = -(v5026)
  t146 = (v5036 - v4901)
  t147 = concat(extract<63:8>(v4593), 0x0)
  t148 = (v5358 - v5059)
  t149 = (v5370 + v5360)
  t150 = (v5028 - v5059)
  t151 = (v5426 + v5418)
  t152 = (v5440 ^ v5436)
  t153 = (v5442 * v5436)
  t154 = (v5453 >> 0x3c)
  t155 = (v5462 >> 0x20)
  t156 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t157 = (v5480 ^ v5478)
  t158 = (v5482 * v5478)
  t159 = (v5493 >> 0x3c)
  t160 = (v5502 >> 0x20)
  t161 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
  t162 = (v5471 ^ v5449)
  t163 = (v5518 * v5436)
  t164 = (v5511 ^ v5489)
  t165 = (v5529 * v5478)
  t166 = (v5525 ^ v5536)
  t167 = concat(0x9acdcc4e59d669, ((v5583 == 1) ? 0x1 : 0x0))
  t168 = (v5593 ^ v5591)
  t169 = (v5595 * v5591)
  t170 = (v5606 >> 0x3c)
  t171 = (v5615 >> 0x20)
  t172 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
  t173 = (v5624 ^ v5602)
  t174 = (v5631 * v5591)
  t175 = (v5638 ^ v5536)
  t176 = concat(extract<63:8>(v5449), ((v5657 == 1) ? 0x1 : 0x0))
  t177 = (v5667 ^ v5665)
  t178 = (v5669 * v5665)
  t179 = (v5680 >> 0x3c)
  t180 = (v5689 >> 0x20)
  t181 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
  t182 = (v5698 ^ v5676)
  t183 = (v5705 * v5665)
  t184 = (v5712 ^ v5536)
  t185 = concat(0xafc38038e7e55e, ((v5731 == 1) ? 0x1 : 0x0))
  t186 = (v5438 ^ v5739)
  t187 = (v5741 * v5739)
  t188 = (v5752 >> 0x3c)
  t189 = (v5761 >> 0x20)
  t190 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
  t191 = (v5770 ^ v5748)
  t192 = (v5777 * v5739)
  t193 = (v5784 ^ v5536)
  t194 = (v5806 - v4901)
  t195 = (v5808 - v5059)
  t196 = (v5816 - v5564)
  t197 = (v5840 + v5832)
  t198 = (v4901 + v3579)
  t199 = (v5850 + v5059)
  t200 = (v5866 + v5564)
  t201 = (v5882 + v5874)
  t202 = concat(extract<63:8>(v5449), (((v5657 == 1) ? 0x1 : 0x0) & ((v5583 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v5449), ((((v5657 == 1) ? 0x1 : 0x0) & ((v5583 == 1) ? 0x1 : 0x0)) & ((v5731 == 1) ? 0x1 : 0x0)))
  t204 = zext<?>(v5907)
  t205 = zext<?>(v5910)
  t206 = (v5842 * v5911)
  t207 = (v5884 + v5918)
  t208 = (v6010 - v6008)
  t209 = (v6027 * v6012)
  t210 = (v6008 + v6029)
  t211 = (v6037 - v6033)
  t212 = (v6000 + v6039)
  t213 = (v6029 + v6057)
  t214 = (v6012 - v6061)
  t215 = (v6057 + v6033)
  t216 = -(v6077)
  t217 = (v6119 | v5551)
  t218 = (v6103 * v6121)
  t219 = (v6111 + v6128)
  t220 = (v6142 - v4465)
  t221 = (v6144 + v6163)
  t222 = (v6165 * v6020)
  t223 = (v6173 & v3631)
  t224 = (v6182 - v6175)
  t225 = (v6020 * v6184)
  t226 = (v6175 + v6192)
  t227 = -(v6196)
  t228 = (v6192 + v6212)
  t229 = (v6184 - v6216)
  t230 = (v6035 - v6196)
  t231 = (v6243 + v6236)
  t232 = (v6196 + v6212)
  t233 = (v6251 - v6212)
  t234 = (v6295 + v6287)
  t235 = (v6297 * v6132)
  t236 = (v6316 + v6279)
  t237 = (v6008 >> 0x27)
  t238 = (v6354 - v6345)
  t239 = (v6356 * v6132)
  t240 = (v6364 + v6345)
  t241 = zext<?>(v6380)
  t242 = zext<?>(v6390)
  t243 = zext<?>(v6393)
  t244 = (v6412 >> 0x1f)
  t245 = zext<?>(v6421)
  t246 = zext<?>(v6424)
  t247 = concat(0x0, (((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v6449)
  t249 = zext<?>(v6458)
  t250 = zext<?>(v6467)
  t251 = (v6459 << 0x1f)
  t252 = (v6394 | v6475)
  t253 = (v6378 >> 0x3e)
  t254 = concat(extract<63:8>(v6523), (((~(v6515) & ~(v6519)) == 1) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v6450), ((v6576 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0) & ((v6576 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, (((((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0) & ((v6576 == 1) ? 0x1 : 0x0)) | (((~(v6515) & ~(v6519)) == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, ((((((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0) & ((v6576 == 1) ? 0x1 : 0x0)) | (((~(v6515) & ~(v6519)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6505)))
  t259 = (v6602 & v6482)
  t260 = zext<?>(v6612)
  t261 = (v6613 << 0x3e)
  t262 = (v6604 + v6615)
  t263 = (v6630 - v6167)
  t264 = (v6640 - v4465)
  t265 = (v6632 + v6144)
  t266 = (v6622 + v6642)
  t267 = (v6642 + v6347)
  t268 = (v6167 + v4486)
  t269 = (v6650 - v6684)
  t270 = (v6666 - v6684)
  t271 = (v6674 + v6684)
  t272 = (v6718 * v6734)
  t273 = (v6726 + v6736)
  t274 = (v6759 | v3491)
  t275 = (v6770 * v6772)
  t276 = (v6778 | v6780)
  t277 = (v6782 | v6761)
  t278 = (v6789 | v6798)
  t279 = (v6800 * v6772)
  t280 = (v6813 * v6811)
  t281 = (v6815 + v6774)
  t282 = (v6807 * v6768)
  t283 = (v6831 * v6772)
  t284 = (v6772 * v6811)
  t285 = (v6841 + v6827)
  t286 = (v6837 + v6827)
  t287 = (v6819 + v6865)
  t288 = (v6857 - v6865)
  t289 = (v6885 * v6891)
  t290 = (v6900 + v6869)
  t291 = (v6923 * v6925)
  t292 = (v6931 * v6927)
  t293 = (v6937 * v6927)
  t294 = (v6933 + v6925)
  t295 = (v6970 - v6925)
  t296 = (v6925 >> 0x1c)
  t297 = (v6987 - v6980)
  t298 = (v7008 | v6999)
  t299 = (v7015 * v6989)
  t300 = (v7045 & v7037)
  t301 = (v7047 - v6980)
  t302 = (v7054 - v7022)
  t303 = (v7022 + v6980)
  t304 = (v7062 * v6898)
  t305 = (v7080 + v7070)
  t306 = (v7103 | v3406)
  t307 = (v7105 | v7116)
  t308 = (v7123 | v6999)
  t309 = (v7137 | v7078)
  t310 = (v7148 * v7141)
  t311 = (v7154 + v7150)
  t312 = (v7156 * v3657)
  t313 = (v7179 * v7141)
  t314 = (v7185 + v7181)
  t315 = (v7187 * v3670)
  t316 = (v6972 + v6980)
  t317 = (v7220 | v7227)
  t318 = (v7229 | v6999)
  t319 = (v6962 + v7243)
  t320 = (v6939 - v7243)
  t321 = (v7255 * v7236)
  t322 = (v7263 + v7247)
  t323 = zext<?>(v7275)
  t324 = extract<63:0>(v3943)
  t325 = -(v7278)
  t326 = extract<63:0>(v7275)
  t327 = -((v7290 + zext<?>(v7284)))
  t328 = zext<?>(v7383)
  t329 = concat(extract<63:8>(v7384), (((v3404 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0)))
  t330 = zext<?>(v7394)
  t331 = zext<?>(v7397)
  t332 = zext<?>(v7400)
  t333 = zext<?>(v7408)
  t334 = concat(extract<63:8>(v7395), ((v4763 == 1) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v7395), (((v4763 == 1) ? 0x1 : 0x0) & ((v4669 == 1) ? 0x1 : 0x0)))
  t336 = concat(extract<63:8>(v7395), ((((v4763 == 1) ? 0x1 : 0x0) & ((v4669 == 1) ? 0x1 : 0x0)) & ((v4576 == 1) ? 0x1 : 0x0)))
  t337 = zext<?>(v7433)
  t338 = zext<?>(v7436)
  t339 = zext<?>(v7444)
  t340 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t341 = concat(0x0, (((v5657 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)))
  t342 = concat(0x0, ((((v5657 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)) & ((v5583 == 1) ? 0x1 : 0x0)))
  t343 = zext<?>(v7469)
  t344 = zext<?>(v7472)
  t345 = zext<?>(v7480)
  t346 = (v7506 * v7499)
  t347 = (v7512 * v7282)
  t348 = extract<127:64>((zext<?>(v7512) * zext<?>(v7282)))
  t349 = (v7515 + v7508)
  t350 = (v7514 + v7278)
  t351 = ((v7519 + v7290) + zext<?>(v7529))
  t352 = (v7611 * v6132)
  t353 = zext<?>(v7631)
  t354 = extract<63:0>(v3886)
  t355 = -(v7634)
  t356 = extract<63:0>(v7631)
  t357 = -((v7646 + zext<?>(v7640)))
  t358 = (v7669 * v7638)
  t359 = extract<127:64>((zext<?>(v7669) * zext<?>(v7638)))
  t360 = (v7650 * v7499)
  t361 = (v7672 + v7676)
  t362 = (v7671 + v7634)
  t363 = ((v7680 + v7646) + zext<?>(v7690))
  t364 = (v7726 + v4385)
  t365 = (v7728 * v7736)
  t366 = (v7742 - v7738)
  t367 = (v7752 + v7744)
  t368 = (v7768 - v7738)
  t369 = (v7788 + v7786)
  t370 = (v7738 + v3579)
  t371 = (v7814 + v7806)
  t372 = (v7790 * v7227)
  t373 = (v7816 + v7824)
  t374 = (v7847 * v7736)
  t375 = (v7853 + v7849)
  t376 = (v7849 - v7863)
  t377 = (v7875 + v7867)
  t378 = (v7877 * v4879)
  t379 = (v7867 - v7885)
  t380 = (v7897 + v7889)
  t381 = (v7889 - v7907)
  t382 = (v7919 + v7911)
  t383 = (v7941 + v7933)
  t384 = (v7933 - v7951)
  t385 = (v7955 * v7227)
  t386 = (v7863 + v3560)
  t387 = (v7967 + v7885)
  t388 = (v7975 + v7907)
  t389 = (v7991 + v7951)
  t390 = (v7999 + v7963)
  t391 = (v8015 + v8007)
  t392 = (v8017 + v5935)
  t393 = zext<?>(v8107)
  t394 = zext<?>(v8118)
  t395 = (v8225 * v8223)
  t396 = (v8231 >> 0x20)
  t397 = (v8240 >> 0x3c)
  t398 = (v8233 >> (zext<64>(extract<7:0>(v8242)) & 0x3f))
  t399 = (v8249 ^ v8227)
  t400 = (v8258 * v8223)
  t401 = (v8265 ^ v8219)
  t402 = (v8256 << 0x27)
  t403 = (v8276 | v8087)
  t404 = (v8290 * v8269)
  t405 = (v8296 ^ v8219)
  t406 = (v8298 ^ v8292)
  t407 = (v8312 * v8269)
  t408 = (v8318 - v8314)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2049)
  t438 = extract<55:48>(v2049)
  t439 = extract<47:40>(v2049)
  t440 = extract<39:32>(v2049)
  t441 = extract<31:24>(v2049)
  t442 = extract<23:16>(v2049)
  t443 = extract<15:8>(v2049)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2054)
  t452 = extract<55:48>(v2054)
  t453 = extract<47:40>(v2054)
  t454 = extract<39:32>(v2054)
  t455 = extract<31:24>(v2054)
  t456 = extract<23:16>(v2054)
  t457 = extract<15:8>(v2054)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2247)
  t466 = extract<55:48>(v2247)
  t467 = extract<47:40>(v2247)
  t468 = extract<39:32>(v2247)
  t469 = extract<31:24>(v2247)
  t470 = extract<23:16>(v2247)
  t471 = extract<15:8>(v2247)
  t472 = extract<63:56>(v2058)
  t473 = extract<55:48>(v2058)
  t474 = extract<47:40>(v2058)
  t475 = extract<39:32>(v2058)
  t476 = extract<31:24>(v2058)
  t477 = extract<23:16>(v2058)
  t478 = extract<15:8>(v2058)
  t479 = extract<63:56>(v2053)
  t480 = extract<55:48>(v2053)
  t481 = extract<47:40>(v2053)
  t482 = extract<39:32>(v2053)
  t483 = extract<31:24>(v2053)
  t484 = extract<23:16>(v2053)
  t485 = extract<15:8>(v2053)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2798)
  t494 = extract<55:48>(v2798)
  t495 = extract<47:40>(v2798)
  t496 = extract<39:32>(v2798)
  t497 = extract<31:24>(v2798)
  t498 = extract<23:16>(v2798)
  t499 = extract<15:8>(v2798)
  t500 = extract<63:56>(v2792)
  t501 = extract<55:48>(v2792)
  t502 = extract<47:40>(v2792)
  t503 = extract<39:32>(v2792)
  t504 = extract<31:24>(v2792)
  t505 = extract<23:16>(v2792)
  t506 = extract<15:8>(v2792)
  t507 = (v2840 - 0x38)
  t508 = extract<31:0>(v2833)
  t509 = (v2855 + zext<?>(v2849))
  t510 = extract<63:56>(v3134)
  t511 = extract<55:48>(v3134)
  t512 = extract<47:40>(v3134)
  t513 = extract<39:32>(v3134)
  t514 = extract<31:24>(v3134)
  t515 = extract<23:16>(v3134)
  t516 = extract<15:8>(v3134)
  t517 = (v3375 - v3382)
  t518 = ((v3404 == 1) ? 0x1 : 0x0)
  t519 = extract<31:0>(v3419)
  t520 = (v3368 - v3428)
  t521 = ((v3450 == 1) ? 0x1 : 0x0)
  t522 = extract<31:0>(v3465)
  t523 = (v3361 - v3474)
  t524 = (((v3450 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0))
  t525 = zext<?>(v3520)
  t526 = (v3521 & extract<31:0>(v3419))
  t527 = extract<63:56>(v3525)
  t528 = extract<55:48>(v3525)
  t529 = extract<47:40>(v3525)
  t530 = extract<39:32>(v3525)
  t531 = extract<31:24>(v3524)
  t532 = extract<23:16>(v3524)
  t533 = extract<15:8>(v3524)
  t534 = extract<63:56>(v3560)
  t535 = extract<55:48>(v3560)
  t536 = extract<47:40>(v3560)
  t537 = extract<39:32>(v3560)
  t538 = extract<31:24>(v3560)
  t539 = extract<23:16>(v3560)
  t540 = extract<15:8>(v3560)
  t541 = extract<63:56>(v3592)
  t542 = extract<55:48>(v3592)
  t543 = extract<47:40>(v3592)
  t544 = extract<39:32>(v3592)
  t545 = extract<31:24>(v3592)
  t546 = extract<23:16>(v3592)
  t547 = extract<15:8>(v3592)
  t548 = extract<63:56>(v3605)
  t549 = extract<55:48>(v3605)
  t550 = extract<47:40>(v3605)
  t551 = extract<39:32>(v3605)
  t552 = extract<31:24>(v3605)
  t553 = extract<23:16>(v3605)
  t554 = extract<15:8>(v3605)
  t555 = extract<63:56>(v3618)
  t556 = extract<55:48>(v3618)
  t557 = extract<47:40>(v3618)
  t558 = extract<39:32>(v3618)
  t559 = extract<31:24>(v3618)
  t560 = extract<23:16>(v3618)
  t561 = extract<15:8>(v3618)
  t562 = extract<63:56>(v3631)
  t563 = extract<55:48>(v3631)
  t564 = extract<47:40>(v3631)
  t565 = extract<39:32>(v3631)
  t566 = extract<31:24>(v3631)
  t567 = extract<23:16>(v3631)
  t568 = extract<15:8>(v3631)
  t569 = extract<63:56>(v3644)
  t570 = extract<55:48>(v3644)
  t571 = extract<47:40>(v3644)
  t572 = extract<39:32>(v3644)
  t573 = extract<31:24>(v3644)
  t574 = extract<23:16>(v3644)
  t575 = extract<15:8>(v3644)
  t576 = extract<63:56>(v3657)
  t577 = extract<55:48>(v3657)
  t578 = extract<47:40>(v3657)
  t579 = extract<39:32>(v3657)
  t580 = extract<31:24>(v3657)
  t581 = extract<23:16>(v3657)
  t582 = extract<15:8>(v3657)
  t583 = extract<63:56>(v3670)
  t584 = extract<55:48>(v3670)
  t585 = extract<47:40>(v3670)
  t586 = extract<39:32>(v3670)
  t587 = extract<31:24>(v3670)
  t588 = extract<23:16>(v3670)
  t589 = extract<15:8>(v3670)
  t590 = extract<31:0>(v2057)
  t591 = extract<63:56>(v3176)
  t592 = extract<55:48>(v3176)
  t593 = extract<47:40>(v3176)
  t594 = extract<39:32>(v3176)
  t595 = extract<31:24>(v3176)
  t596 = extract<23:16>(v3176)
  t597 = extract<15:8>(v3176)
  t598 = (v3764 - v3771)
  t599 = (v3781 + zext<?>(v3775))
  t600 = (v3831 - 0x40)
  t601 = (v3846 + zext<?>(v3840))
  t602 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3748, v3749, v3750, v3751, v3752, v3753, v3754, v3826)
  t603 = (v3891 - v3771)
  t604 = (extract<31:0>(v2833) + zext<?>(v3900))
  t605 = extract<63:56>(v4385)
  t606 = extract<55:48>(v4385)
  t607 = extract<47:40>(v4385)
  t608 = extract<39:32>(v4385)
  t609 = extract<31:24>(v4385)
  t610 = extract<23:16>(v4385)
  t611 = extract<15:8>(v4385)
  t612 = (v4561 - v4568)
  t613 = ((v4576 == 1) ? 0x1 : 0x0)
  t614 = (v4654 - v4661)
  t615 = ((v4669 == 1) ? 0x1 : 0x0)
  t616 = (v4748 - v4755)
  t617 = ((v4763 == 1) ? 0x1 : 0x0)
  t618 = extract<31:0>(v4671)
  t619 = ((((v4669 == 1) ? 0x1 : 0x0) & ((v4576 == 1) ? 0x1 : 0x0)) & ((v4763 == 1) ? 0x1 : 0x0))
  t620 = zext<?>(v4874)
  t621 = (v4875 & 0x1)
  t622 = extract<63:56>(v4879)
  t623 = extract<55:48>(v4879)
  t624 = extract<47:40>(v4879)
  t625 = extract<39:32>(v4879)
  t626 = extract<31:24>(v4878)
  t627 = extract<23:16>(v4878)
  t628 = extract<15:8>(v4878)
  t629 = (v5568 - v5575)
  t630 = ((v5583 == 1) ? 0x1 : 0x0)
  t631 = (v5642 - v5649)
  t632 = ((v5657 == 1) ? 0x1 : 0x0)
  t633 = (v5716 - v5723)
  t634 = ((v5731 == 1) ? 0x1 : 0x0)
  t635 = extract<63:56>(v5788)
  t636 = extract<55:48>(v5788)
  t637 = extract<47:40>(v5788)
  t638 = extract<39:32>(v5788)
  t639 = extract<31:24>(v5788)
  t640 = extract<23:16>(v5788)
  t641 = extract<15:8>(v5788)
  t642 = ((((v5657 == 1) ? 0x1 : 0x0) & ((v5583 == 1) ? 0x1 : 0x0)) & ((v5731 == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v5906)
  t644 = (v5907 & 0x1)
  t645 = extract<63:56>(v5911)
  t646 = extract<55:48>(v5911)
  t647 = extract<47:40>(v5911)
  t648 = extract<39:32>(v5911)
  t649 = extract<31:24>(v5910)
  t650 = extract<23:16>(v5910)
  t651 = extract<15:8>(v5910)
  t652 = extract<63:56>(v5935)
  t653 = extract<55:48>(v5935)
  t654 = extract<47:40>(v5935)
  t655 = extract<39:32>(v5935)
  t656 = extract<31:24>(v5935)
  t657 = extract<23:16>(v5935)
  t658 = extract<15:8>(v5935)
  t659 = extract<63:56>(v6144)
  t660 = extract<55:48>(v6144)
  t661 = extract<47:40>(v6144)
  t662 = extract<39:32>(v6144)
  t663 = extract<31:24>(v6144)
  t664 = extract<23:16>(v6144)
  t665 = extract<15:8>(v6144)
  t666 = extract<63:56>(v6132)
  t667 = extract<55:48>(v6132)
  t668 = extract<47:40>(v6132)
  t669 = extract<39:32>(v6132)
  t670 = extract<31:24>(v6132)
  t671 = extract<23:16>(v6132)
  t672 = extract<15:8>(v6132)
  t673 = (extract<31:0>(v6171) & 0x7fffffff)
  t674 = extract<31:0>(v6378)
  t675 = (v6390 & 0x7fffffff)
  t676 = extract<31:0>(v6414)
  t677 = (v6421 & 0x7fffffff)
  t678 = (v6380 - v6393)
  t679 = extract<31:0>(v6447)
  t680 = (extract<31:0>(v6414) + v6449)
  t681 = (0x7fffffff & v6458)
  t682 = (v6424 - v6467)
  t683 = extract<63:56>(v6523)
  t684 = extract<55:48>(v6523)
  t685 = extract<47:40>(v6523)
  t686 = extract<39:32>(v6523)
  t687 = extract<31:24>(v6523)
  t688 = extract<23:16>(v6523)
  t689 = extract<15:8>(v6523)
  t690 = extract<63:56>(v6368)
  t691 = extract<55:48>(v6368)
  t692 = extract<47:40>(v6368)
  t693 = extract<39:32>(v6368)
  t694 = extract<31:24>(v6368)
  t695 = extract<23:16>(v6368)
  t696 = extract<15:8>(v6368)
  t697 = extract<63:56>(v6134)
  t698 = extract<55:48>(v6134)
  t699 = extract<47:40>(v6134)
  t700 = extract<39:32>(v6134)
  t701 = extract<31:24>(v6134)
  t702 = extract<23:16>(v6134)
  t703 = extract<15:8>(v6134)
  t704 = extract<63:56>(v6320)
  t705 = extract<55:48>(v6320)
  t706 = extract<47:40>(v6320)
  t707 = extract<39:32>(v6320)
  t708 = extract<31:24>(v6320)
  t709 = extract<23:16>(v6320)
  t710 = extract<15:8>(v6320)
  t711 = (v6449 & 0x7fffffff)
  t712 = ((((((~(v6441) & ~(v6445)) == 1) ? 0x1 : 0x0) & ((v6576 == 1) ? 0x1 : 0x0)) | (((~(v6515) & ~(v6519)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6505))
  t713 = zext<?>(v6611)
  t714 = extract<63:56>(v6740)
  t715 = extract<55:48>(v6740)
  t716 = extract<47:40>(v6740)
  t717 = extract<39:32>(v6740)
  t718 = extract<31:24>(v6740)
  t719 = extract<23:16>(v6740)
  t720 = extract<15:8>(v6740)
  t721 = extract<63:56>(v6904)
  t722 = extract<55:48>(v6904)
  t723 = extract<47:40>(v6904)
  t724 = extract<39:32>(v6904)
  t725 = extract<31:24>(v6904)
  t726 = extract<23:16>(v6904)
  t727 = extract<15:8>(v6904)
  t728 = extract<63:56>(v7084)
  t729 = extract<55:48>(v7084)
  t730 = extract<47:40>(v7084)
  t731 = extract<39:32>(v7084)
  t732 = extract<31:24>(v7084)
  t733 = extract<23:16>(v7084)
  t734 = extract<15:8>(v7084)
  t735 = extract<63:56>(v7164)
  t736 = extract<55:48>(v7164)
  t737 = extract<47:40>(v7164)
  t738 = extract<39:32>(v7164)
  t739 = extract<31:24>(v7164)
  t740 = extract<23:16>(v7164)
  t741 = extract<15:8>(v7164)
  t742 = extract<63:56>(v7195)
  t743 = extract<55:48>(v7195)
  t744 = extract<47:40>(v7195)
  t745 = extract<39:32>(v7195)
  t746 = extract<31:24>(v7195)
  t747 = extract<23:16>(v7195)
  t748 = extract<15:8>(v7195)
  t749 = concat(extract<31:0>((v3943 >> 0x60)), extract<31:0>((v3943 >> 0x40)), extract<31:0>((v3943 >> 0x60)), extract<31:0>((v3943 >> 0x40)))
  t750 = extract<63:56>(v7267)
  t751 = extract<55:48>(v7267)
  t752 = extract<47:40>(v7267)
  t753 = extract<39:32>(v7267)
  t754 = extract<31:24>(v7267)
  t755 = extract<23:16>(v7267)
  t756 = extract<15:8>(v7267)
  t757 = (((v3404 == 1) ? 0x1 : 0x0) & ((v3489 == 1) ? 0x1 : 0x0))
  t758 = zext<?>(v7393)
  t759 = (v7397 & v7394)
  t760 = (v7400 | 0x1)
  t761 = ((((v4763 == 1) ? 0x1 : 0x0) & ((v4669 == 1) ? 0x1 : 0x0)) & ((v4576 == 1) ? 0x1 : 0x0))
  t762 = zext<?>(v7432)
  t763 = (v7433 & 0x1)
  t764 = (v7436 | v7408)
  t765 = ((((v5657 == 1) ? 0x1 : 0x0) & ((v5731 == 1) ? 0x1 : 0x0)) & ((v5583 == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v7468)
  t767 = (v7469 & 0x1)
  t768 = (v7472 | v7444)
  t769 = extract<63:56>(v7527)
  t770 = extract<55:48>(v7527)
  t771 = extract<47:40>(v7527)
  t772 = extract<39:32>(v7527)
  t773 = extract<31:24>(v7527)
  t774 = extract<23:16>(v7527)
  t775 = extract<15:8>(v7527)
  t776 = extract<63:56>(v7535)
  t777 = extract<55:48>(v7535)
  t778 = extract<47:40>(v7535)
  t779 = extract<39:32>(v7535)
  t780 = extract<31:24>(v7535)
  t781 = extract<23:16>(v7535)
  t782 = extract<15:8>(v7535)
  t783 = concat(extract<31:0>((v3886 >> 0x60)), extract<31:0>((v3886 >> 0x40)), extract<31:0>((v3886 >> 0x60)), extract<31:0>((v3886 >> 0x40)))
  t784 = extract<63:56>(v7623)
  t785 = extract<55:48>(v7623)
  t786 = extract<47:40>(v7623)
  t787 = extract<39:32>(v7623)
  t788 = extract<31:24>(v7623)
  t789 = extract<23:16>(v7623)
  t790 = extract<15:8>(v7623)
  t791 = extract<63:56>(v7688)
  t792 = extract<55:48>(v7688)
  t793 = extract<47:40>(v7688)
  t794 = extract<39:32>(v7688)
  t795 = extract<31:24>(v7688)
  t796 = extract<23:16>(v7688)
  t797 = extract<15:8>(v7688)
  t798 = extract<63:56>(v7696)
  t799 = extract<55:48>(v7696)
  t800 = extract<47:40>(v7696)
  t801 = extract<39:32>(v7696)
  t802 = extract<31:24>(v7696)
  t803 = extract<23:16>(v7696)
  t804 = extract<15:8>(v7696)
  t805 = extract<63:56>(v7828)
  t806 = extract<55:48>(v7828)
  t807 = extract<47:40>(v7828)
  t808 = extract<39:32>(v7828)
  t809 = extract<31:24>(v7828)
  t810 = extract<23:16>(v7828)
  t811 = extract<15:8>(v7828)
  t812 = concat(v7555, v7556, v7557, v7558, v7559, v7560, v7561, v7562, v7544, v7545, v7546, v7547, v7548, v7549, v7550, v7551)
  t813 = concat(v7716, v7717, v7718, v7719, v7720, v7721, v7722, v7723, v7705, v7706, v7707, v7708, v7709, v7710, v7711, v7712)
  t814 = extract<63:56>(v8081)
  t815 = extract<55:48>(v8081)
  t816 = extract<47:40>(v8081)
  t817 = extract<39:32>(v8081)
  t818 = extract<31:24>(v8081)
  t819 = extract<23:16>(v8081)
  t820 = extract<15:8>(v8081)
  t821 = extract<63:56>(v8085)
  t822 = extract<55:48>(v8085)
  t823 = extract<47:40>(v8085)
  t824 = extract<39:32>(v8085)
  t825 = extract<31:24>(v8085)
  t826 = extract<23:16>(v8085)
  t827 = extract<15:8>(v8085)
  t828 = extract<63:56>(v8101)
  t829 = extract<55:48>(v8101)
  t830 = extract<47:40>(v8101)
  t831 = extract<39:32>(v8101)
  t832 = extract<31:24>(v8101)
  t833 = extract<23:16>(v8101)
  t834 = extract<15:8>(v8101)
  t835 = extract<63:56>(v8059)
  t836 = extract<55:48>(v8059)
  t837 = extract<47:40>(v8059)
  t838 = extract<39:32>(v8059)
  t839 = extract<31:24>(v8059)
  t840 = extract<23:16>(v8059)
  t841 = extract<15:8>(v8059)
  t842 = extract<63:56>(v8116)
  t843 = extract<55:48>(v8116)
  t844 = extract<47:40>(v8116)
  t845 = extract<39:32>(v8116)
  t846 = extract<31:24>(v8116)
  t847 = extract<23:16>(v8116)
  t848 = extract<15:8>(v8116)
  t849 = extract<63:56>(v8093)
  t850 = extract<55:48>(v8093)
  t851 = extract<47:40>(v8093)
  t852 = extract<39:32>(v8093)
  t853 = extract<31:24>(v8093)
  t854 = extract<23:16>(v8093)
  t855 = extract<15:8>(v8093)
  t856 = extract<7:0>(v8314)
  t857 = (0x2 * extract<7:0>(v8314))
  t858 = (0x3 * extract<7:0>(v8314))
  t859 = (0x4 * extract<7:0>(v8314))
  t860 = (0x5 * extract<7:0>(v8314))
  t861 = (0x6 * extract<7:0>(v8314))
  t862 = (0x7 * extract<7:0>(v8314))
  t863 = (0x8 * extract<7:0>(v8314))
  t864 = (0x9 * extract<7:0>(v8314))
  t865 = (0xa * extract<7:0>(v8314))
  t866 = (0xb * extract<7:0>(v8314))
  t867 = (0xc * extract<7:0>(v8314))
  t868 = (0xd * extract<7:0>(v8314))
  t869 = (0xe * extract<7:0>(v8314))
  t870 = (0xf * extract<7:0>(v8314))
  t871 = (0x10 * extract<7:0>(v8314))
  t872 = (0x11 * extract<7:0>(v8314))
  t873 = (0x12 * extract<7:0>(v8314))
  t874 = (0x13 * extract<7:0>(v8314))
  t875 = (0x14 * extract<7:0>(v8314))
  t876 = (0x15 * extract<7:0>(v8314))
  t877 = (0x16 * extract<7:0>(v8314))
  t878 = (0x17 * extract<7:0>(v8314))
  t879 = (0x18 * extract<7:0>(v8314))
  t880 = (0x19 * extract<7:0>(v8314))
  t881 = (0x1a * extract<7:0>(v8314))
  t882 = (0x1b * extract<7:0>(v8314))
  t883 = (0x1c * extract<7:0>(v8314))
  t884 = (0x1d * extract<7:0>(v8314))
  t885 = (0x1e * extract<7:0>(v8314))
  t886 = (0x1f * extract<7:0>(v8314))
  t887 = (0x20 * extract<7:0>(v8314))
  t888 = (0x21 * extract<7:0>(v8314))
  t889 = (0x22 * extract<7:0>(v8314))
  t890 = (0x23 * extract<7:0>(v8314))
  t891 = (0x24 * extract<7:0>(v8314))
  t892 = (0x25 * extract<7:0>(v8314))
  t893 = (0x26 * extract<7:0>(v8314))
  t894 = (0x27 * extract<7:0>(v8314))
  t895 = (0x28 * extract<7:0>(v8314))
  t896 = (0x29 * extract<7:0>(v8314))
  t897 = (0x2a * extract<7:0>(v8314))
  t898 = (0x2b * extract<7:0>(v8314))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ee487a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181661735: mov rbp, rsp
    rbp = v2770;

    // 0x18166173f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181661751: mov rax, rcx
    rax = v2792;

    // 0x181661754: and rax, rdx
    rax = t1;

    // 0x18166175b: lea rax, [rcx + 0x38]
    rax = t2;

    // 0x18166175f: mov r10, rcx
    r10 = v2792;

    // 0x181661762: mov rbx, rcx
    rbx = v2792;

    // 0x181661769: shr r10, 0x26
    r10 = t3;

    // 0x18166176d: and rax, rdx
    rax = t4;

    // 0x181661774: mov ecx, r10d
    rcx = t5;

    // 0x181661777: adc ecx, 0
    rcx = t6;

    // 0x18166177a: shl rcx, 0x26
    rcx = t7;

    // 0x18166177e: or rcx, rax
    rcx = t8;

    // 0x181661781: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1816617bf: sub rsi, rcx
    rsi = t9;

    // 0x1816617c2: mov rdx, rsi
    rdx = v2945;

    // 0x1816617c5: imul rdx, r8
    rdx = v2953;

    // 0x1816617e8: mov r11, rdi
    r11 = v2881;

    // 0x1816617ef: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1816617fe: sub r8, rcx
    r8 = t10;

    // 0x181661801: sub r8, rdx
    r8 = t11;

    // 0x18166180e: add r9, r8
    r9 = t12;

    // 0x181661811: lea r13, [rdx + rcx]
    r13 = t13;

    // 0x181661815: imul r9, rax
    r9 = v3039;

    // 0x18166181d: add r13, r9
    r13 = t14;

    // 0x181661838: sub rsi, rdx
    rsi = t15;

    // 0x18166183b: sub rsi, r9
    rsi = t16;

    // 0x181661846: mov r8, rbx
    r8 = v2820;

    // 0x181661849: sub r8, r9
    r8 = v3120;

    // 0x18166184c: imul r8, rax
    r8 = v3122;

    // 0x181661850: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18166185f: mov r15, rdx
    r15 = v3134;

    // 0x181661862: xor r15, r11
    r15 = t17;

    // 0x181661865: imul r15, r11
    r15 = t18;

    // 0x181661869: mov rcx, r15
    rcx = v3147;

    // 0x18166186c: shr rcx, 0x3c
    rcx = t19;

    // 0x181661870: mov rbx, r15
    rbx = v3147;

    // 0x181661873: shr rbx, 0x20
    rbx = t20;

    // 0x181661877: shr rbx, cl
    rbx = t21;

    // 0x18166187a: add r8, r9
    r8 = v3130;

    // 0x18166187d: xor rbx, r15
    rbx = t22;

    // 0x181661880: imul rbx, r11
    rbx = t23;

    // 0x18166188e: mov r15, rdx
    r15 = v3134;

    // 0x181661891: xor r15, r11
    r15 = t24;

    // 0x181661894: imul r15, r11
    r15 = t25;

    // 0x181661898: mov rcx, r15
    rcx = v3206;

    // 0x18166189b: shr rcx, 0x3c
    rcx = t26;

    // 0x18166189f: mov r9, r15
    r9 = v3206;

    // 0x1816618a2: shr r9, 0x20
    r9 = t27;

    // 0x1816618a6: shr r9, cl
    r9 = t28;

    // 0x1816618a9: xor r9, r15
    r9 = t29;

    // 0x1816618b6: mov r15, rdx
    r15 = v3134;

    // 0x1816618bd: xor r15, rdi
    r15 = t30;

    // 0x1816618c0: imul r15, rdi
    r15 = t31;

    // 0x1816618c4: mov rcx, r15
    rcx = v3264;

    // 0x1816618c7: shr rcx, 0x3c
    rcx = t32;

    // 0x1816618cb: mov rax, r15
    rax = v3264;

    // 0x1816618ce: shr rax, 0x20
    rax = t33;

    // 0x1816618d2: shr rax, cl
    rax = t34;

    // 0x1816618d5: imul r9, r11
    r9 = t35;

    // 0x1816618d9: xor rax, r15
    rax = t36;

    // 0x1816618dc: imul rax, rdi
    rax = t37;

    // 0x1816618ea: xor rdx, rdi
    rdx = t38;

    // 0x1816618ed: imul rdx, rdi
    rdx = t39;

    // 0x1816618f1: mov rcx, rdx
    rcx = v3317;

    // 0x1816618f4: shr rcx, 0x3c
    rcx = t40;

    // 0x1816618f8: mov r15, rdx
    r15 = v3317;

    // 0x1816618fb: shr r15, 0x20
    r15 = t41;

    // 0x1816618ff: shr r15, cl
    r15 = t42;

    // 0x181661902: xor r15, rdx
    r15 = t43;

    // 0x181661905: imul r15, rdi
    r15 = t44;

    // 0x181661909: imul rsi, r14
    rsi = v3110;

    // 0x18166190d: xor r9, rbx
    r9 = t45;

    // 0x181661910: xor rax, rbx
    rax = t46;

    // 0x181661913: xor r15, rbx
    r15 = t47;

    // 0x181661928: setne r11b
    r11 = t48;

    // 0x181661933: sete dl
    rdx = t49;

    // 0x18166194f: setne r15b
    r15 = t50;

    // 0x18166195a: sete r11b
    r11 = t51;

    // 0x181661974: setne cl
    rcx = t52;

    // 0x18166197e: sete cl
    rcx = t53;

    // 0x181661984: mov eax, r11d
    rax = t54;

    // 0x181661987: and al, cl
    rax = t55;

    // 0x181661989: movzx ecx, al
    rcx = t56;

    // 0x18166198c: and ecx, edx
    rcx = t57;

    // 0x18166199f: imul rax, rcx
    rax = t58;

    // 0x1816619aa: add rax, qword ptr [r12 + 0x50]
    rax = t59;

    // 0x1816619b6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816619c1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816619cd: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1816619d9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816619e5: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1816619f1: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x181661a00: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181661a0f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x181661a3c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x181661a44: mov eax, dword ptr [r12 + 0x178]
    rax = t60;

    // 0x181661a71: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x181661a75: lea rax, [rsi + 0x20]
    rax = t61;

    // 0x181661a83: and rax, r11
    rax = t62;

    // 0x181661a86: mov r8, qword ptr [rbp - 0x10]
    r8 = v2798;

    // 0x181661a8d: mov ecx, r10d
    rcx = t63;

    // 0x181661a90: adc ecx, 0
    rcx = t64;

    // 0x181661a93: shl rcx, 0x26
    rcx = t65;

    // 0x181661a97: or rcx, rax
    rcx = t66;

    // 0x181661aa1: mov rax, rdi
    rax = v3807;

    // 0x181661aa4: sub rax, rcx
    rax = t67;

    // 0x181661aa7: mov r13, qword ptr [rbp - 0x38]
    r13 = v2930;

    // 0x181661aab: imul rax, r13
    rax = v3811;

    // 0x181661ab2: lea rax, [rsi + 0x40]
    rax = t68;

    // 0x181661ab6: and rax, r11
    rax = t69;

    // 0x181661abd: mov ecx, r10d
    rcx = t70;

    // 0x181661ac0: adc ecx, 0
    rcx = t71;

    // 0x181661ac3: shl rcx, 0x26
    rcx = t72;

    // 0x181661ac7: or rcx, rax
    rcx = t73;

    // 0x181661aca: mov rax, rdi
    rax = v3807;

    // 0x181661acd: sub rax, rcx
    rax = t74;

    // 0x181661ad0: imul rax, r13
    rax = v3874;

    // 0x181661ad4: movdqu xmm0, xmmword ptr [rax + rcx]
    zmm0 = t75;

    // 0x181661ad9: lea rax, [rsi + 0x50]
    rax = t76;

    // 0x181661add: and rax, r11
    rax = t77;

    // 0x181661ae3: adc r10d, 0
    r10 = t78;

    // 0x181661ae7: shl r10, 0x26
    r10 = t79;

    // 0x181661aeb: or r10, rax
    r10 = t80;

    // 0x181661aee: mov rax, rdi
    rax = v3807;

    // 0x181661af1: sub rax, r10
    rax = t81;

    // 0x181661af4: imul rax, r13
    rax = v3931;

    // 0x181661af8: movdqu xmm1, xmmword ptr [rax + r10]
    zmm1 = t82;

    // 0x181661b08: mov r14, qword ptr [rbp - 0x18]
    r14 = v2881;

    // 0x181661b0f: mov rcx, rdi
    rcx = v3807;

    // 0x181661b12: mov r8, rdi
    r8 = v3807;

    // 0x181661b15: sub rcx, r9
    rcx = v3957;

    // 0x181661b18: mov rdx, rcx
    rdx = v3961;

    // 0x181661b2b: imul rsi, r13
    rsi = v3981;

    // 0x181661b2f: add rax, r9
    rax = v3950;

    // 0x181661b65: imul rax, r13
    rax = v4060;

    // 0x181661b69: add rdi, r9
    rdi = v4043;

    // 0x181661b7c: mov rsi, r8
    rsi = v3959;

    // 0x181661b7f: mov r10, r8
    r10 = v3959;

    // 0x181661b82: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3000;

    // 0x181661b89: mov rax, r10
    rax = v4103;

    // 0x181661b9c: mov rax, qword ptr [rbp - 0x20]
    rax = v2900;

    // 0x181661ba0: mov r8, qword ptr [rbp - 0x70]
    r8 = v2976;

    // 0x181661ba4: or rax, r8
    rax = v4133;

    // 0x181661ba7: imul rcx, rax
    rcx = v4123;

    // 0x181661bce: imul r10, rax
    r10 = v4181;

    // 0x181661bdf: mov rcx, rdx
    rcx = v4101;

    // 0x181661c05: imul rdx, r8
    rdx = v4222;

    // 0x181661c2a: mov rax, qword ptr [rbp - 0x50]
    rax = v3134;

    // 0x181661c2e: mov rdx, rax
    rdx = v4290;

    // 0x181661c31: xor rdx, r13
    rdx = t83;

    // 0x181661c34: imul rdx, r13
    rdx = t84;

    // 0x181661c38: mov rcx, rdx
    rcx = v4301;

    // 0x181661c3b: shr rcx, 0x3c
    rcx = t85;

    // 0x181661c3f: mov r8, rdx
    r8 = v4301;

    // 0x181661c42: shr r8, 0x20
    r8 = t86;

    // 0x181661c46: shr r8, cl
    r8 = t87;

    // 0x181661c49: xor r8, rdx
    r8 = t88;

    // 0x181661c4c: mov r11, r8
    r11 = v4330;

    // 0x181661c59: mov r14, rax
    r14 = v4290;

    // 0x181661c5c: mov rdx, rax
    rdx = v4290;

    // 0x181661c5f: xor r14, rsi
    r14 = t89;

    // 0x181661c62: imul r14, rsi
    r14 = t90;

    // 0x181661c66: mov rcx, r14
    rcx = v4352;

    // 0x181661c69: shr rcx, 0x3c
    rcx = t91;

    // 0x181661c6d: mov r8, r14
    r8 = v4352;

    // 0x181661c70: shr r8, 0x20
    r8 = t92;

    // 0x181661c74: shr r8, cl
    r8 = t93;

    // 0x181661c77: imul r11, r13
    r11 = t94;

    // 0x181661c7b: xor r11, rbx
    r11 = t95;

    // 0x181661c85: xor r8, r14
    r8 = t96;

    // 0x181661c88: imul r8, rsi
    r8 = t97;

    // 0x181661c96: mov rsi, rdx
    rsi = v4343;

    // 0x181661c99: xor rdx, rax
    rdx = t98;

    // 0x181661c9c: imul rdx, rax
    rdx = t99;

    // 0x181661ca0: mov rcx, rdx
    rcx = v4425;

    // 0x181661ca3: shr rcx, 0x3c
    rcx = t100;

    // 0x181661ca7: mov rbx, rdx
    rbx = v4425;

    // 0x181661caa: shr rbx, 0x20
    rbx = t101;

    // 0x181661cae: shr rbx, cl
    rbx = t102;

    // 0x181661cb1: xor rbx, rdx
    rbx = t103;

    // 0x181661cb4: imul rbx, rax
    rbx = t104;

    // 0x181661cd0: mov r9, rax
    r9 = v4486;

    // 0x181661cda: imul r12, qword ptr [rbp - 0x68]
    r12 = v4280;

    // 0x181661ce9: add rax, r11
    rax = t105;

    // 0x181661cec: imul rax, qword ptr [rbp - 0x88]
    rax = t106;

    // 0x181661cf4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2930;

    // 0x181661d05: sub rdx, rax
    rdx = t107;

    // 0x181661d12: imul rdx, rcx
    rdx = v4536;

    // 0x181661d16: xor rbx, r8
    rbx = t108;

    // 0x181661d34: mov r13, rsi
    r13 = v4416;

    // 0x181661d37: xor r13, rbx
    r13 = t109;

    // 0x181661d3a: imul r13, rbx
    r13 = t110;

    // 0x181661d3e: mov rcx, r13
    rcx = v4593;

    // 0x181661d41: shr rcx, 0x3c
    rcx = t111;

    // 0x181661d45: mov r14, r13
    r14 = v4593;

    // 0x181661d48: shr r14, 0x20
    r14 = t112;

    // 0x181661d4c: shr r14, cl
    r14 = t113;

    // 0x181661d5e: xor r14, r13
    r14 = t114;

    // 0x181661d61: imul r14, rbx
    r14 = t115;

    // 0x181661d65: xor r14, r8
    r14 = t116;

    // 0x181661d75: sete r13b
    r13 = t117;

    // 0x181661d87: mov rbx, rsi
    rbx = v4416;

    // 0x181661d8a: xor rbx, rdi
    rbx = t118;

    // 0x181661d8d: imul rbx, rdi
    rbx = t119;

    // 0x181661d91: mov rcx, rbx
    rcx = v4688;

    // 0x181661d94: shr rcx, 0x3c
    rcx = t120;

    // 0x181661d98: mov r14, rbx
    r14 = v4688;

    // 0x181661d9b: shr r14, 0x20
    r14 = t121;

    // 0x181661d9f: shr r14, cl
    r14 = t122;

    // 0x181661dac: mov r11, qword ptr [rbp - 0x30]
    r11 = v3709;

    // 0x181661db4: mov ecx, dword ptr [rbp - 0x28]
    rcx = t60;

    // 0x181661dbb: xor r14, rbx
    r14 = t123;

    // 0x181661dbe: imul r14, rdi
    r14 = t124;

    // 0x181661dc2: xor r14, r8
    r14 = t125;

    // 0x181661dd2: sete dil
    rdi = t126;

    // 0x181661de4: xor rsi, r9
    rsi = t127;

    // 0x181661de7: imul rsi, r9
    rsi = t128;

    // 0x181661deb: mov rcx, rsi
    rcx = v4780;

    // 0x181661dee: shr rcx, 0x3c
    rcx = t129;

    // 0x181661df2: mov rbx, rsi
    rbx = v4780;

    // 0x181661df5: shr rbx, 0x20
    rbx = t130;

    // 0x181661df9: shr rbx, cl
    rbx = t131;

    // 0x181661dfc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4251;

    // 0x181661e04: xor rbx, rsi
    rbx = t132;

    // 0x181661e07: imul rbx, r9
    rbx = t133;

    // 0x181661e0b: xor rbx, r8
    rbx = t134;

    // 0x181661e0e: add rdx, rax
    rdx = t135;

    // 0x181661e11: sub rbx, rdx
    rbx = t136;

    // 0x181661e1e: add rsi, rbx
    rsi = t137;

    // 0x181661e21: mov ecx, r13d
    rcx = t138;

    // 0x181661e24: and cl, byte ptr [rbp - 1]
    rcx = t139;

    // 0x181661e27: and cl, dil
    rcx = t140;

    // 0x181661e2a: movzx eax, cl
    rax = t141;

    // 0x181661e2d: and eax, dword ptr [rbp - 0x38]
    rax = t142;

    // 0x181661e34: imul rsi, rax
    rsi = t143;

    // 0x181661e38: add rsi, rdx
    rsi = t144;

    // 0x181661e45: mov rdi, r11
    rdi = v4811;

    // 0x181661e48: mov r8, r11
    r8 = v4811;

    // 0x181661e4b: xor r8, rax
    r8 = v4909;

    // 0x181661e52: mov rcx, r8
    rcx = v4922;

    // 0x181661e59: mov rdx, r8
    rdx = v4922;

    // 0x181661e70: mov r9, r11
    r9 = v4811;

    // 0x181661e73: xor r9, r8
    r9 = v4958;

    // 0x181661e7a: mov rcx, r9
    rcx = v4969;

    // 0x181661e81: mov r10, r9
    r10 = v4969;

    // 0x181661e96: mov rax, qword ptr [rbp - 0x70]
    rax = v2976;

    // 0x181661e9c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2881;

    // 0x181661ea3: mov r8, rsi
    r8 = v4901;

    // 0x181661ea6: neg r8
    r8 = t145;

    // 0x181661eb3: sub r12, rsi
    r12 = t146;

    // 0x181661ebd: imul r12, rcx
    r12 = v5038;

    // 0x181661ed8: mov r15, r9
    r15 = v5087;

    // 0x181661eec: mov r10, rdi
    r10 = v4911;

    // 0x181661eef: xor r10, r9
    r10 = v5102;

    // 0x181661ef6: mov rcx, r10
    rcx = v5113;

    // 0x181661efd: mov rbx, r10
    rbx = v5113;

    // 0x181661f1e: sete r13b
    r13 = t147;

    // 0x181661f30: mov r10, rdi
    r10 = v4911;

    // 0x181661f3a: xor r10, r9
    r10 = v5176;

    // 0x181661f41: mov rcx, r10
    rcx = v5198;

    // 0x181661f48: mov r14, r10
    r14 = v5198;

    // 0x181661f89: mov r10, rdi
    r10 = v4911;

    // 0x181661f8c: xor r10, r9
    r10 = v5289;

    // 0x181661f93: mov rcx, r10
    rcx = v5300;

    // 0x181661f9a: mov rax, r10
    rax = v5300;

    // 0x181661fb5: mov rcx, r8
    rcx = v5028;

    // 0x181661fb8: sub rcx, r12
    rcx = t148;

    // 0x181661fc8: add r9, rcx
    r9 = t149;

    // 0x181661fd9: sub r8, r12
    r8 = t150;

    // 0x181661fdc: sub r8, r9
    r8 = v5410;

    // 0x181661fe9: add rdx, r8
    rdx = t151;

    // 0x181661ff6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3631;

    // 0x181661ffa: mov r14, rdi
    r14 = v5438;

    // 0x181661ffd: xor r14, r10
    r14 = t152;

    // 0x181662000: imul r14, r10
    r14 = t153;

    // 0x181662004: mov rcx, r14
    rcx = v5449;

    // 0x181662007: shr rcx, 0x3c
    rcx = t154;

    // 0x18166200b: mov r8, r14
    r8 = v5449;

    // 0x18166200e: shr r8, 0x20
    r8 = t155;

    // 0x181662012: shr r8, cl
    r8 = t156;

    // 0x18166201f: mov rbx, rdi
    rbx = v5438;

    // 0x181662022: xor rbx, r13
    rbx = t157;

    // 0x181662025: imul rbx, r13
    rbx = t158;

    // 0x181662029: mov rcx, rbx
    rcx = v5489;

    // 0x18166202c: shr rcx, 0x3c
    rcx = t159;

    // 0x181662030: mov rax, rbx
    rax = v5489;

    // 0x181662033: shr rax, 0x20
    rax = t160;

    // 0x181662037: shr rax, cl
    rax = t161;

    // 0x18166203a: xor r8, r14
    r8 = t162;

    // 0x18166203d: imul r8, r10
    r8 = t163;

    // 0x181662041: xor rax, rbx
    rax = t164;

    // 0x181662044: imul rax, r13
    rax = t165;

    // 0x181662048: mov r15, qword ptr [rbp - 0x68]
    r15 = v3089;

    // 0x181662059: imul rdx, rcx
    rdx = v5428;

    // 0x18166205d: xor r8, rax
    r8 = t166;

    // 0x18166206d: sete r13b
    r13 = t167;

    // 0x18166207f: mov r10, rdi
    r10 = v5438;

    // 0x181662082: xor r10, r8
    r10 = t168;

    // 0x181662085: imul r10, r8
    r10 = t169;

    // 0x181662089: mov rcx, r10
    rcx = v5602;

    // 0x18166208c: shr rcx, 0x3c
    rcx = t170;

    // 0x181662090: mov rbx, r10
    rbx = v5602;

    // 0x181662093: shr rbx, 0x20
    rbx = t171;

    // 0x181662097: shr rbx, cl
    rbx = t172;

    // 0x18166209a: xor rbx, r10
    rbx = t173;

    // 0x18166209d: imul rbx, r8
    rbx = t174;

    // 0x1816620a1: xor rbx, rax
    rbx = t175;

    // 0x1816620b1: sete r14b
    r14 = t176;

    // 0x1816620c3: mov r10, rdi
    r10 = v5438;

    // 0x1816620c6: xor r10, r8
    r10 = t177;

    // 0x1816620c9: imul r10, r8
    r10 = t178;

    // 0x1816620cd: mov rcx, r10
    rcx = v5676;

    // 0x1816620d0: shr rcx, 0x3c
    rcx = t179;

    // 0x1816620d4: mov rbx, r10
    rbx = v5676;

    // 0x1816620d7: shr rbx, 0x20
    rbx = t180;

    // 0x1816620db: shr rbx, cl
    rbx = t181;

    // 0x1816620de: xor rbx, r10
    rbx = t182;

    // 0x1816620e1: imul rbx, r8
    rbx = t183;

    // 0x1816620e5: xor rbx, rax
    rbx = t184;

    // 0x1816620f5: sete r11b
    r11 = t185;

    // 0x181662107: xor rdi, r8
    rdi = t186;

    // 0x18166210a: imul rdi, r8
    rdi = t187;

    // 0x18166210e: mov rcx, rdi
    rcx = v5748;

    // 0x181662111: shr rcx, 0x3c
    rcx = t188;

    // 0x181662115: mov rbx, rdi
    rbx = v5748;

    // 0x181662118: shr rbx, 0x20
    rbx = t189;

    // 0x18166211c: shr rbx, cl
    rbx = t190;

    // 0x18166211f: xor rbx, rdi
    rbx = t191;

    // 0x181662122: imul rbx, r8
    rbx = t192;

    // 0x181662126: xor rbx, rax
    rbx = t193;

    // 0x181662130: mov rax, rbx
    rax = v5788;

    // 0x181662133: sub rax, rsi
    rax = t194;

    // 0x181662136: sub rax, r12
    rax = t195;

    // 0x181662139: sub rax, rdx
    rax = t196;

    // 0x18166213c: sub rax, r9
    rax = v5824;

    // 0x181662149: add rcx, rax
    rcx = t197;

    // 0x18166214c: add rsi, qword ptr [rbp - 0xc0]
    rsi = t198;

    // 0x181662153: add rsi, r12
    rsi = t199;

    // 0x181662156: add rsi, r9
    rsi = v5858;

    // 0x181662159: add rsi, rdx
    rsi = t200;

    // 0x181662166: add rdx, rsi
    rdx = t201;

    // 0x181662169: and r14b, r13b
    r14 = t202;

    // 0x18166216c: and r14b, r11b
    r14 = t203;

    // 0x18166216f: movzx eax, r14b
    rax = t204;

    // 0x181662173: and eax, r15d
    rax = t205;

    // 0x181662176: imul rcx, rax
    rcx = t206;

    // 0x18166217a: mov r10, rax
    r10 = v5911;

    // 0x181662184: add rdx, rcx
    rdx = t207;

    // 0x18166218e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2881;

    // 0x18166219c: or rax, qword ptr [rbp - 0x20]
    rax = v2900;

    // 0x1816621a0: mov rcx, rax
    rcx = v5969;

    // 0x1816621c4: mov r15, qword ptr [rbp - 0x50]
    r15 = v3134;

    // 0x1816621c8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3592;

    // 0x1816621cf: sub rsi, r15
    rsi = t208;

    // 0x1816621d2: or rcx, qword ptr [rbp - 0x28]
    rcx = v4879;

    // 0x1816621d6: mov rax, rcx
    rax = v6020;

    // 0x1816621d9: imul rax, rsi
    rax = t209;

    // 0x1816621dd: lea rdx, [r15 + rax]
    rdx = t210;

    // 0x1816621e1: mov r14, qword ptr [rbp - 0x58]
    r14 = v3000;

    // 0x1816621e5: mov rdi, r14
    rdi = v6035;

    // 0x1816621e8: sub rdi, rdx
    rdi = t211;

    // 0x1816621eb: add r8, rdi
    r8 = t212;

    // 0x1816621ee: mov r11, qword ptr [rbp - 0x48]
    r11 = v5046;

    // 0x1816621f2: imul r8, r11
    r8 = v6047;

    // 0x1816621f6: add rax, r8
    rax = t213;

    // 0x1816621f9: sub rsi, rax
    rsi = t214;

    // 0x1816621fc: add r8, rdx
    r8 = t215;

    // 0x1816621ff: mov r9, qword ptr [rbp - 0x40]
    r9 = v5388;

    // 0x181662207: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4911;

    // 0x18166220e: mov rax, rbx
    rax = v6091;

    // 0x181662211: sub rax, r8
    rax = t216;

    // 0x181662214: sub rax, rsi
    rax = v6095;

    // 0x181662217: add r8, rsi
    r8 = v6077;

    // 0x18166221a: mov rdx, r10
    rdx = v5922;

    // 0x18166221d: or rdx, qword ptr [rbp - 0x10]
    rdx = t217;

    // 0x181662221: imul rax, rdx
    rax = t218;

    // 0x181662225: mov r12, rdx
    r12 = v6121;

    // 0x181662228: add r8, rax
    r8 = t219;

    // 0x18166222b: mov rax, qword ptr [rbp - 0x80]
    rax = v3618;

    // 0x18166222f: sub rax, qword ptr [rbp - 0xa0]
    rax = t220;

    // 0x181662244: lea r10, [rax + rdx]
    r10 = t221;

    // 0x181662248: imul r10, rcx
    r10 = t222;

    // 0x18166224c: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x181662250: mov rax, r13
    rax = v6171;

    // 0x181662253: and rax, qword ptr [rbp - 0x60]
    rax = t223;

    // 0x181662257: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3605;

    // 0x18166225e: sub rdi, rax
    rdi = t224;

    // 0x181662261: imul rcx, rdi
    rcx = t225;

    // 0x181662265: add rax, rcx
    rax = t226;

    // 0x181662268: sub rbx, rax
    rbx = t227;

    // 0x18166226b: imul rbx, r11
    rbx = v6204;

    // 0x18166226f: add rcx, rbx
    rcx = t228;

    // 0x181662272: sub rdi, rcx
    rdi = t229;

    // 0x18166227f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2881;

    // 0x181662286: sub r14, rax
    r14 = t230;

    // 0x181662289: add r14, rcx
    r14 = t231;

    // 0x18166228c: add rax, rbx
    rax = t232;

    // 0x18166228f: sub r14, rbx
    r14 = t233;

    // 0x181662296: add rax, rdi
    rax = v6259;

    // 0x181662299: sub r14, rdi
    r14 = v6267;

    // 0x1816622a6: add rdi, r14
    rdi = t234;

    // 0x1816622ad: imul rdi, r12
    rdi = t235;

    // 0x1816622b1: add rdi, rax
    rdi = t236;

    // 0x1816622bc: mov rax, r15
    rax = v6008;

    // 0x1816622bf: shr r15, cl
    r15 = t237;

    // 0x1816622c2: mov rbx, r15
    rbx = v6347;

    // 0x1816622c5: sub rbx, rax
    rbx = t238;

    // 0x1816622c8: imul rbx, r12
    rbx = t239;

    // 0x1816622cc: add rbx, rax
    rbx = t240;

    // 0x1816622d4: mov r14, r13
    r14 = v6171;

    // 0x1816622d7: and r13d, esi
    r13 = t241;

    // 0x1816622da: mov rax, qword ptr [rbp - 0x30]
    rax = v3709;

    // 0x1816622de: lea r9d, [rax + r14]
    r9 = t242;

    // 0x1816622e2: and r9d, esi
    r9 = t243;

    // 0x1816622e5: mov rcx, rax
    rcx = v6388;

    // 0x1816622e8: mov r12, rax
    r12 = v6388;

    // 0x1816622ef: mov rax, r14
    rax = v6378;

    // 0x1816622f2: shr rax, 0x1f
    rax = t244;

    // 0x1816622f6: mov r11d, eax
    r11 = t245;

    // 0x1816622f9: and r11d, esi
    r11 = t246;

    // 0x181662301: seta dl
    rdx = t247;

    // 0x181662304: add ecx, edx
    rcx = t248;

    // 0x181662306: add eax, ecx
    rax = t249;

    // 0x181662308: and esi, eax
    rsi = t250;

    // 0x18166230a: shl rax, 0x1f
    rax = t251;

    // 0x18166230e: or r9, rax
    r9 = t252;

    // 0x181662311: mov rax, r12
    rax = v6403;

    // 0x181662318: shr r14, 0x3e
    r14 = t253;

    // 0x18166231c: add r14b, al
    r14 = v6498;

    // 0x181662322: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x181662329: mov rax, qword ptr [rbp - 0xb0]
    rax = v5935;

    // 0x181662343: seta al
    rax = t254;

    // 0x18166234c: sete cl
    rcx = t255;

    // 0x18166234f: and dl, cl
    rdx = t256;

    // 0x181662351: or dl, al
    rdx = t257;

    // 0x181662353: add dl, r14b
    rdx = t258;

    // 0x181662360: and rcx, r9
    rcx = t259;

    // 0x181662363: movzx eax, dl
    rax = t260;

    // 0x181662366: shl rax, 0x3e
    rax = t261;

    // 0x18166236a: add rcx, rax
    rcx = t262;

    // 0x181662377: sub rdx, r10
    rdx = t263;

    // 0x18166237a: mov rax, rdx
    rax = v6632;

    // 0x18166237d: sub rax, qword ptr [rbp - 0xa0]
    rax = t264;

    // 0x181662384: add rdx, qword ptr [rbp - 0x80]
    rdx = t265;

    // 0x181662388: add rcx, rax
    rcx = t266;

    // 0x18166238b: add rax, r15
    rax = t267;

    // 0x18166238e: add r10, qword ptr [rbp - 0xe8]
    r10 = t268;

    // 0x181662395: mov r13, qword ptr [rbp - 0x48]
    r13 = v5046;

    // 0x181662399: imul rcx, r13
    rcx = v6658;

    // 0x18166239d: sub rdx, rcx
    rdx = t269;

    // 0x1816623a0: sub rax, rcx
    rax = t270;

    // 0x1816623a3: add r10, rcx
    r10 = t271;

    // 0x1816623a6: mov r9, qword ptr [rbp - 0x40]
    r9 = v5388;

    // 0x1816623ae: sub rax, rdx
    rax = v6696;

    // 0x1816623b1: add r10, rdx
    r10 = v6704;

    // 0x1816623b4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6132;

    // 0x1816623b8: imul rax, rbx
    rax = t272;

    // 0x1816623bc: add r10, rax
    r10 = t273;

    // 0x1816623c7: mov r10, qword ptr [rbp - 0x120]
    r10 = v3452;

    // 0x1816623ce: or r10, qword ptr [rbp - 0x118]
    r10 = t274;

    // 0x1816623e3: mov r8, qword ptr [rbp - 0x60]
    r8 = v3631;

    // 0x1816623e7: imul rsi, r8
    rsi = t275;

    // 0x1816623eb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3406;

    // 0x1816623f2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4544;

    // 0x1816623f9: or rcx, r11
    rcx = t276;

    // 0x1816623fc: or rcx, r10
    rcx = t277;

    // 0x1816623ff: mov r15, r10
    r15 = v6761;

    // 0x181662402: mov r14, qword ptr [rbp - 0x28]
    r14 = v4879;

    // 0x181662406: or rcx, r14
    rcx = t278;

    // 0x181662409: imul rcx, r8
    rcx = t279;

    // 0x181662417: mov rax, rcx
    rax = v6807;

    // 0x18166241a: imul rax, rdi
    rax = t280;

    // 0x18166241e: add rax, rsi
    rax = t281;

    // 0x181662421: imul rcx, rdx
    rcx = t282;

    // 0x181662429: imul rdx, r8
    rdx = t283;

    // 0x18166242d: imul r8, rdi
    r8 = t284;

    // 0x181662431: add rdx, qword ptr [rbp - 0x30]
    rdx = v6833;

    // 0x181662435: add rdx, rcx
    rdx = t285;

    // 0x181662438: add r8, rcx
    r8 = t286;

    // 0x18166243b: imul rdx, r13
    rdx = v6849;

    // 0x18166243f: add rax, rdx
    rax = t287;

    // 0x181662442: sub r8, rdx
    r8 = t288;

    // 0x181662445: mov rdx, r8
    rdx = v6877;

    // 0x181662448: mov rcx, r9
    rcx = v6712;

    // 0x18166244b: mov r8, r9
    r8 = v6712;

    // 0x18166244e: or rcx, rbx
    rcx = v6734;

    // 0x181662451: mov r10, rbx
    r10 = v6734;

    // 0x181662454: imul rdx, rcx
    rdx = t289;

    // 0x181662458: add rdx, rax
    rdx = t290;

    // 0x181662463: mov rax, qword ptr [rbp - 0x88]
    rax = v3525;

    // 0x18166246a: mov r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x18166246e: imul rax, r9
    rax = t291;

    // 0x18166247c: imul rsi, rax
    rsi = t292;

    // 0x18166248a: imul rdx, rax
    rdx = t293;

    // 0x18166248e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2881;

    // 0x18166249a: add rsi, r9
    rsi = t294;

    // 0x18166249d: mov rdi, rdx
    rdi = v6939;

    // 0x1816624a0: sub rdi, r9
    rdi = t295;

    // 0x1816624a3: shr r9, cl
    r9 = t296;

    // 0x1816624a6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3644;

    // 0x1816624ad: sub rcx, r9
    rcx = t297;

    // 0x1816624b0: mov rax, r8
    rax = v6889;

    // 0x1816624b3: or rax, r14
    rax = v6798;

    // 0x1816624b6: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5969;

    // 0x1816624bd: or r14, r13
    r14 = v6682;

    // 0x1816624c0: or r14, rax
    r14 = t298;

    // 0x1816624c3: imul r14, rcx
    r14 = t299;

    // 0x1816624e1: mov r8, qword ptr [rbp - 0x50]
    r8 = v3134;

    // 0x1816624e5: and r8, rbx
    r8 = t300;

    // 0x1816624e8: sub r8, r9
    r8 = t301;

    // 0x1816624eb: sub r8, r14
    r8 = t302;

    // 0x1816624ee: add r14, r9
    r14 = t303;

    // 0x1816624f1: mov rcx, r10
    rcx = v6898;

    // 0x1816624f4: imul r8, r10
    r8 = t304;

    // 0x1816624f8: add r8, r14
    r8 = t305;

    // 0x181662503: mov r10, r15
    r10 = v6796;

    // 0x181662506: or r10, qword ptr [rbp - 0xb8]
    r10 = t306;

    // 0x18166250d: mov r15, r11
    r15 = v6780;

    // 0x181662510: mov r8, r11
    r8 = v6780;

    // 0x181662516: or r10, r8
    r10 = t307;

    // 0x181662519: or r10, rax
    r10 = t308;

    // 0x18166251c: mov r8, r10
    r8 = v7130;

    // 0x18166251f: mov r14, r10
    r14 = v7130;

    // 0x181662522: or r8, rcx
    r8 = t309;

    // 0x18166252f: imul r10, r8
    r10 = t310;

    // 0x18166253d: add r11, r10
    r11 = t311;

    // 0x181662540: imul r11, qword ptr [rbp - 0x138]
    r11 = t312;

    // 0x18166255a: imul r10, r8
    r10 = t313;

    // 0x181662568: add r8, r10
    r8 = t314;

    // 0x18166256b: imul r8, qword ptr [rbp - 0x140]
    r8 = t315;

    // 0x18166257b: add rdi, r9
    rdi = t316;

    // 0x18166257e: mov r8, r13
    r8 = v6682;

    // 0x181662585: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5911;

    // 0x18166258c: or r8, r13
    r8 = t317;

    // 0x18166258f: or r8, rax
    r8 = t318;

    // 0x181662592: imul rdi, r15
    rdi = v7210;

    // 0x181662596: add rsi, rdi
    rsi = t319;

    // 0x181662599: sub rdx, rdi
    rdx = t320;

    // 0x18166259c: imul rdx, r8
    rdx = t321;

    // 0x1816625a0: add rdx, rsi
    rdx = t322;

    // 0x1816625a3: pshufd xmm2, xmm1, 0xee
    zmm2 = t323;

    // 0x1816625a8: movq rsi, xmm1
    rsi = t324;

    // 0x1816625ad: mov r10, qword ptr [rbp - 0x148]
    r10 = v3696;

    // 0x1816625b4: sub r10, rsi
    r10 = t325;

    // 0x1816625b7: movq rdi, xmm2
    rdi = t326;

    // 0x1816625bc: mov r11, qword ptr [rbp - 0x150]
    r11 = v3683;

    // 0x1816625c3: sbb r11, rdi
    r11 = t327;

    // 0x1816625d7: mov r9, qword ptr [rbp - 0x18]
    r9 = v2881;

    // 0x1816625e1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2976;

    // 0x1816625e9: mov r15, qword ptr [rbp - 0x38]
    r15 = v2930;

    // 0x1816625f2: mov rdx, r9
    rdx = v7322;

    // 0x1816625f5: mov r8, qword ptr [rbp - 0x68]
    r8 = v3089;

    // 0x1816625fe: mov eax, dword ptr [rbp - 0x90]
    rax = t328;

    // 0x181662604: and al, byte ptr [rbp - 8]
    rax = t329;

    // 0x181662607: movzx eax, al
    rax = t330;

    // 0x18166260a: mov r9d, dword ptr [rbp - 0x94]
    r9 = t331;

    // 0x181662611: and r9d, eax
    r9 = t332;

    // 0x181662614: or r9d, edx
    r9 = t333;

    // 0x181662617: mov al, byte ptr [rbp - 6]
    rax = t334;

    // 0x18166261a: and al, byte ptr [rbp - 7]
    rax = t335;

    // 0x18166261d: and al, byte ptr [rbp - 1]
    rax = t336;

    // 0x181662620: movzx eax, al
    rax = t337;

    // 0x181662623: and eax, r15d
    rax = t338;

    // 0x181662626: or eax, r9d
    rax = t339;

    // 0x181662629: mov dl, byte ptr [rbp - 3]
    rdx = t340;

    // 0x18166262c: and dl, byte ptr [rbp - 2]
    rdx = t341;

    // 0x18166262f: and dl, byte ptr [rbp - 4]
    rdx = t342;

    // 0x181662632: movzx edx, dl
    rdx = t343;

    // 0x181662635: and edx, r8d
    rdx = t344;

    // 0x181662638: or edx, eax
    rdx = t345;

    // 0x18166263d: mov r9, qword ptr [rbp - 0x100]
    r9 = v5087;

    // 0x181662647: or r9d, edx
    r9 = t345;

    // 0x18166264a: mov r8, r11
    r8 = v7294;

    // 0x18166264d: imul r8, r9
    r8 = t346;

    // 0x181662651: mov rax, r9
    rax = v7499;

    // 0x181662654: mul r10
    rax = t347;
    rdx = t348;

    // 0x181662657: add rdx, r8
    rdx = t349;

    // 0x18166265a: add rax, rsi
    rax = t350;

    // 0x18166265d: adc rdx, rdi
    rdx = t351;

    // 0x18166267e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3709;

    // 0x18166269c: add rdi, rdx
    rdi = v7571;

    // 0x1816626a7: add r8, rbx
    r8 = v7037;

    // 0x1816626aa: add r8, r14
    r8 = v7603;

    // 0x1816626ad: imul r8, qword ptr [rbp - 0x20]
    r8 = t352;

    // 0x1816626b2: add r8, rdi
    r8 = v7619;

    // 0x1816626b5: pshufd xmm1, xmm0, 0xee
    zmm1 = t353;

    // 0x1816626ba: movq rcx, xmm0
    rcx = t354;

    // 0x1816626bf: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3734;

    // 0x1816626c6: sub rdx, rcx
    rdx = t355;

    // 0x1816626c9: movq rsi, xmm1
    rsi = t356;

    // 0x1816626ce: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3721;

    // 0x1816626d5: sbb rdi, rsi
    rdi = t357;

    // 0x1816626e0: mov rax, r9
    rax = v7499;

    // 0x1816626e3: mul rdx
    rax = t358;
    rdx = t359;

    // 0x1816626e6: imul rdi, r9
    rdi = t360;

    // 0x1816626ea: add rdx, rdi
    rdx = t361;

    // 0x1816626ed: add rax, rcx
    rax = t362;

    // 0x1816626f0: adc rdx, rsi
    rdx = t363;

    // 0x18166270d: add rax, qword ptr [rbp - 0x128]
    rax = t364;

    // 0x181662714: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3525;

    // 0x18166271b: imul rax, rsi
    rax = t365;

    // 0x18166271f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5340;

    // 0x181662726: sub rdx, rax
    rdx = t366;

    // 0x181662733: add rcx, rdx
    rcx = t367;

    // 0x181662736: mov r8, qword ptr [rbp - 0x40]
    r8 = v5388;

    // 0x18166273e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5788;

    // 0x181662745: sub rdx, rax
    rdx = t368;

    // 0x181662748: sub rdx, rcx
    rdx = v7770;

    // 0x18166274b: mov rdi, rdx
    rdi = v7778;

    // 0x181662758: add rdx, rdi
    rdx = t369;

    // 0x18166275b: add rax, qword ptr [rbp - 0xc0]
    rax = t370;

    // 0x181662762: add rax, rcx
    rax = v7798;

    // 0x18166276f: add rcx, rax
    rcx = t371;

    // 0x181662772: imul rdx, r13
    rdx = t372;

    // 0x181662776: add rcx, rdx
    rcx = t373;

    // 0x18166278b: imul rcx, rsi
    rcx = t374;

    // 0x181662799: add rax, rcx
    rax = t375;

    // 0x18166279c: imul rax, qword ptr [rbp - 0xa8]
    rax = v7855;

    // 0x1816627a4: sub rcx, rax
    rcx = t376;

    // 0x1816627b1: add rdx, rcx
    rdx = t377;

    // 0x1816627b4: imul rdx, qword ptr [rbp - 0x28]
    rdx = t378;

    // 0x1816627b9: sub rcx, rdx
    rcx = t379;

    // 0x1816627c6: add rsi, rcx
    rsi = t380;

    // 0x1816627c9: imul rsi, qword ptr [rbp - 0x48]
    rsi = v7899;

    // 0x1816627ce: sub rcx, rsi
    rcx = t381;

    // 0x1816627db: add rdi, rcx
    rdi = t382;

    // 0x1816627e2: sub rcx, rdi
    rcx = v7911;

    // 0x1816627ef: add r8, rcx
    r8 = t383;

    // 0x1816627f2: imul r8, qword ptr [rbp - 0x10]
    r8 = v7943;

    // 0x1816627f7: sub rcx, r8
    rcx = t384;

    // 0x1816627fa: imul rcx, r13
    rcx = t385;

    // 0x1816627fe: add rax, qword ptr [rbp - 0x168]
    rax = t386;

    // 0x181662805: add rax, rdx
    rax = t387;

    // 0x181662808: add rax, rsi
    rax = t388;

    // 0x18166280b: add rax, rdi
    rax = v7983;

    // 0x18166280e: add rax, r8
    rax = t389;

    // 0x181662811: add rax, rcx
    rax = t390;

    // 0x18166281e: add rcx, rax
    rcx = t391;

    // 0x181662821: add rcx, qword ptr [rbp - 0xb0]
    rcx = t392;

    // 0x18166282f: pop rbp
    rbp = v2057;

    // 0x1803d5bc8: mov rsp, r12
    rsp = v6521;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6368;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6134;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6320;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6740;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6904;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7084;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7164;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7195;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7267;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t393;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7623;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t394;

    // 0x18012540a: mov rdi, r8
    rdi = v8065;

    // 0x18012540d: mov rsi, rcx
    rsi = v8073;

    // 0x18012541a: mov r10, r8
    r10 = v8065;

    // 0x18012541d: imul r10, rax
    r10 = t395;

    // 0x180125421: mov rbx, r10
    rbx = v8227;

    // 0x180125424: shr rbx, 0x20
    rbx = t396;

    // 0x180125428: mov rcx, r10
    rcx = v8227;

    // 0x18012542b: shr rcx, 0x3c
    rcx = t397;

    // 0x18012542f: shr rbx, cl
    rbx = t398;

    // 0x180125432: mov r8, rdx
    r8 = v8075;

    // 0x180125435: xor rbx, r10
    rbx = t399;

    // 0x180125438: imul rbx, rax
    rbx = t400;

    // 0x18012543c: xor rbx, rdi
    rbx = t401;

    // 0x18012543f: shl r8, 0x27
    r8 = t402;

    // 0x180125443: or r8, r9
    r8 = t403;

    // 0x180125450: imul rax, rbx
    rax = t404;

    // 0x18012545e: xor rcx, rdi
    rcx = t405;

    // 0x180125461: xor rcx, rax
    rcx = t406;

    // 0x18012546e: imul rax, rbx
    rax = t407;

    // 0x180125479: sub r9, rax
    r9 = t408;

    // 0x18012547c: mov rdx, rsi
    rdx = v8221;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee7f = t416;
    *(uint8_t*)0x7fff001fee7e = t417;
    *(uint8_t*)0x7fff001fee7d = t418;
    *(uint8_t*)0x7fff001fee7c = t419;
    *(uint8_t*)0x7fff001fee7b = t420;
    *(uint8_t*)0x7fff001fee7a = t421;
    *(uint8_t*)0x7fff001fee79 = t422;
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
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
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
    *(uint8_t*)0x7fff001feebf = t430;
    *(uint8_t*)0x7fff001feebe = t431;
    *(uint8_t*)0x7fff001feebd = t432;
    *(uint8_t*)0x7fff001feebc = t433;
    *(uint8_t*)0x7fff001feebb = t434;
    *(uint8_t*)0x7fff001feeba = t435;
    *(uint8_t*)0x7fff001feeb9 = t436;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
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
    *(uint8_t*)0x7fff001feee7 = t444;
    *(uint8_t*)0x7fff001feee6 = t445;
    *(uint8_t*)0x7fff001feee5 = t446;
    *(uint8_t*)0x7fff001feee4 = t447;
    *(uint8_t*)0x7fff001feee3 = t448;
    *(uint8_t*)0x7fff001feee2 = t449;
    *(uint8_t*)0x7fff001feee1 = t450;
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
    *(uint8_t*)0x7fff001feeff = t451;
    *(uint8_t*)0x7fff001feefe = t452;
    *(uint8_t*)0x7fff001feefd = t453;
    *(uint8_t*)0x7fff001feefc = t454;
    *(uint8_t*)0x7fff001feefb = t455;
    *(uint8_t*)0x7fff001feefa = t456;
    *(uint8_t*)0x7fff001feef9 = t457;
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
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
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
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef7f = t479;
    *(uint8_t*)0x7fff001fef7e = t480;
    *(uint8_t*)0x7fff001fef7d = t481;
    *(uint8_t*)0x7fff001fef7c = t482;
    *(uint8_t*)0x7fff001fef7b = t483;
    *(uint8_t*)0x7fff001fef7a = t484;
    *(uint8_t*)0x7fff001fef79 = t485;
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
    *(uint8_t*)0x7fff001fefbf = t486;
    *(uint8_t*)0x7fff001fefbe = t487;
    *(uint8_t*)0x7fff001fefbd = t488;
    *(uint8_t*)0x7fff001fefbc = t489;
    *(uint8_t*)0x7fff001fefbb = t490;
    *(uint8_t*)0x7fff001fefba = t491;
    *(uint8_t*)0x7fff001fefb9 = t492;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180407064: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ee488b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ee489c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181661734: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181661757: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
    *(uint64_t*)0x7fff001fee20 = v2798;

    // 0x181661765: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x181661770: cmp rax, 0x38
    *(bytes<0>*)<sym> = t507;

    // 0x181661774: mov ecx, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x181661777: adc ecx, 0
    *(bytes<0>*)<sym> = t509;

    // 0x181661795: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x821170c31c47e297;

    // 0x18166179c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2900;

    // 0x1816617ad: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x821170c31c47e298;

    // 0x1816617b4: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2930;

    // 0x1816617d5: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x118385c28d0436f4;

    // 0x1816617eb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xaf;
    *(uint8_t*)0x7fff001fee1e = 0xc3;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0x38;
    *(uint8_t*)0x7fff001fee1b = 0xe7;
    *(uint8_t*)0x7fff001fee1a = 0xe5;
    *(uint8_t*)0x7fff001fee19 = 0x5e;
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x1816617f7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x181661819: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2976;

    // 0x18166182d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb6b05824be13012;

    // 0x181661834: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3089;

    // 0x1816618b9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t510;
    *(uint8_t*)0x7fff001fede6 = t511;
    *(uint8_t*)0x7fff001fede5 = t512;
    *(uint8_t*)0x7fff001fede4 = t513;
    *(uint8_t*)0x7fff001fede3 = t514;
    *(uint8_t*)0x7fff001fede2 = t515;
    *(uint8_t*)0x7fff001fede1 = t516;
    *(uint64_t*)0x7fff001fede0 = v3134;

    // 0x181661925: cmp r15, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x18166192c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3406;

    // 0x181661936: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t518;
    *(uint32_t*)0x7fff001feda0 = t519;

    // 0x18166194c: cmp rax, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x181661953: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3452;

    // 0x18166195e: mov dword ptr [rbp - 0x94], r11d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t521;
    *(uint32_t*)0x7fff001fed9c = t522;

    // 0x181661971: cmp r9, rax
    *(bytes<0>*)<sym> = t523;

    // 0x181661977: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3491;

    // 0x181661984: mov eax, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x181661989: movzx ecx, al
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x18166198c: and ecx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x18166198e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v3525;

    // 0x1816619a3: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1816619af: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t534;
    *(uint8_t*)0x7fff001fecce = t535;
    *(uint8_t*)0x7fff001feccd = t536;
    *(uint8_t*)0x7fff001feccc = t537;
    *(uint8_t*)0x7fff001feccb = t538;
    *(uint8_t*)0x7fff001fecca = t539;
    *(uint8_t*)0x7fff001fecc9 = t540;
    *(uint64_t*)0x7fff001fecc8 = v3560;

    // 0x1816619ba: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0xdb;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0x89;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v3579;

    // 0x1816619c6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t541;
    *(uint8_t*)0x7fff001fed3e = t542;
    *(uint8_t*)0x7fff001fed3d = t543;
    *(uint8_t*)0x7fff001fed3c = t544;
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint64_t*)0x7fff001fed38 = v3592;

    // 0x1816619d2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v3605;

    // 0x1816619e1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t555;
    *(uint8_t*)0x7fff001fedb6 = t556;
    *(uint8_t*)0x7fff001fedb5 = t557;
    *(uint8_t*)0x7fff001fedb4 = t558;
    *(uint8_t*)0x7fff001fedb3 = t559;
    *(uint8_t*)0x7fff001fedb2 = t560;
    *(uint8_t*)0x7fff001fedb1 = t561;
    *(uint64_t*)0x7fff001fedb0 = v3618;

    // 0x1816619ed: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v3631;

    // 0x1816619f9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t569;
    *(uint8_t*)0x7fff001fed06 = t570;
    *(uint8_t*)0x7fff001fed05 = t571;
    *(uint8_t*)0x7fff001fed04 = t572;
    *(uint8_t*)0x7fff001fed03 = t573;
    *(uint8_t*)0x7fff001fed02 = t574;
    *(uint8_t*)0x7fff001fed01 = t575;
    *(uint64_t*)0x7fff001fed00 = v3644;

    // 0x181661a08: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t576;
    *(uint8_t*)0x7fff001fecfe = t577;
    *(uint8_t*)0x7fff001fecfd = t578;
    *(uint8_t*)0x7fff001fecfc = t579;
    *(uint8_t*)0x7fff001fecfb = t580;
    *(uint8_t*)0x7fff001fecfa = t581;
    *(uint8_t*)0x7fff001fecf9 = t582;
    *(uint64_t*)0x7fff001fecf8 = v3657;

    // 0x181661a17: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t583;
    *(uint8_t*)0x7fff001fecf6 = t584;
    *(uint8_t*)0x7fff001fecf5 = t585;
    *(uint8_t*)0x7fff001fecf4 = t586;
    *(uint8_t*)0x7fff001fecf3 = t587;
    *(uint8_t*)0x7fff001fecf2 = t588;
    *(uint8_t*)0x7fff001fecf1 = t589;
    *(uint64_t*)0x7fff001fecf0 = v3670;

    // 0x181661a26: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3683;

    // 0x181661a35: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3696;

    // 0x181661a44: mov eax, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t590;

    // 0x181661a4c: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t490;
    *(uint8_t*)0x7fff001fee0a = t491;
    *(uint8_t*)0x7fff001fee09 = t492;
    *(uint32_t*)0x7fff001fee08 = v3711;

    // 0x181661a57: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3721;

    // 0x181661a66: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3734;

    // 0x181661a6d: mov qword ptr [rsi + r13], r8
    *(uint8_t*)0x7fff001fecb7 = t591;
    *(uint8_t*)0x7fff001fecb6 = t592;
    *(uint8_t*)0x7fff001fecb5 = t593;
    *(uint8_t*)0x7fff001fecb4 = t594;
    *(uint8_t*)0x7fff001fecb3 = t595;
    *(uint8_t*)0x7fff001fecb2 = t596;
    *(uint8_t*)0x7fff001fecb1 = t597;
    *(uint64_t*)0x7fff001fecb0 = v3176;

    // 0x181661a8a: cmp rax, r8
    *(bytes<0>*)<sym> = t598;

    // 0x181661a8d: mov ecx, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x181661a90: adc ecx, 0
    *(bytes<0>*)<sym> = t599;

    // 0x181661ab9: cmp rax, 0x40
    *(bytes<0>*)<sym> = t600;

    // 0x181661abd: mov ecx, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x181661ac0: adc ecx, 0
    *(bytes<0>*)<sym> = t601;

    // 0x181661ad4: movdqu xmm0, xmmword ptr [rax + rcx]
    *(bytes<0>*)<sym> = t602;

    // 0x181661ae0: cmp rax, r8
    *(bytes<0>*)<sym> = t603;

    // 0x181661ae3: adc r10d, 0
    *(bytes<0>*)<sym> = t604;

    // 0x181661af8: movdqu xmm1, xmmword ptr [rax + r10]
    *(bytes<0>*)<sym> = t602;

    // 0x181661b32: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3709;

    // 0x181661b43: movdqu xmmword ptr [rdx + rax], xmm1
    *(uint8_t*)0x7fff001fecb7 = v3748;
    *(uint8_t*)0x7fff001fecb6 = v3749;
    *(uint8_t*)0x7fff001fecb5 = v3750;
    *(uint8_t*)0x7fff001fecb4 = v3751;
    *(uint8_t*)0x7fff001fecb3 = v3752;
    *(uint8_t*)0x7fff001fecb2 = v3753;
    *(uint8_t*)0x7fff001fecb1 = v3754;
    *(uint128_t*)0x7fff001fecb0 = v3943;

    // 0x181661c0c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4251;

    // 0x181661c7e: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t605;
    *(uint8_t*)0x7fff001fed0e = t606;
    *(uint8_t*)0x7fff001fed0d = t607;
    *(uint8_t*)0x7fff001fed0c = t608;
    *(uint8_t*)0x7fff001fed0b = t609;
    *(uint8_t*)0x7fff001fed0a = t610;
    *(uint8_t*)0x7fff001fed09 = t611;
    *(uint64_t*)0x7fff001fed08 = v4385;

    // 0x181661cbc: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x9d;
    *(uint8_t*)0x7fff001fed96 = 0xd0;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xd1;
    *(uint8_t*)0x7fff001fed92 = 0xfc;
    *(uint8_t*)0x7fff001fed91 = 0x74;
    *(uint64_t*)0x7fff001fed90 = v4465;

    // 0x181661cd3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x28;
    *(uint8_t*)0x7fff001fed4e = 0x93;
    *(uint8_t*)0x7fff001fed4d = 0x3e;
    *(uint8_t*)0x7fff001fed4c = 0x29;
    *(uint8_t*)0x7fff001fed4b = 0x72;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x1f;
    *(uint64_t*)0x7fff001fed48 = v4486;

    // 0x181661d0b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4544;

    // 0x181661d23: cmp rbx, rcx
    *(bytes<0>*)<sym> = t612;

    // 0x181661d26: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t613;
    *(uint8_t*)0x7fff001fee2f = t613;

    // 0x181661d59: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = v3748;
    *(uint8_t*)0x7fff001fecb6 = v3749;
    *(uint8_t*)0x7fff001fecb5 = v3750;
    *(uint8_t*)0x7fff001fecb4 = v3751;
    *(uint8_t*)0x7fff001fecb3 = v3752;
    *(uint8_t*)0x7fff001fecb2 = v3753;
    *(uint8_t*)0x7fff001fecb1 = v3754;
    *(uint128_t*)0x7fff001fecb0 = v3886;

    // 0x181661d72: cmp r14, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x181661d79: mov byte ptr [rbp - 7], r13b
    *(uint8_t*)0x7fff001fee29 = t615;
    *(uint8_t*)0x7fff001fee29 = t615;

    // 0x181661db7: mov dword ptr [r10 + r9], ecx
    *(uint8_t*)0x7fff001fecb3 = t490;
    *(uint8_t*)0x7fff001fecb2 = t491;
    *(uint8_t*)0x7fff001fecb1 = t492;
    *(uint32_t*)0x7fff001fecb0 = v3711;

    // 0x181661dcf: cmp r14, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x181661dd6: mov byte ptr [rbp - 6], dil
    *(uint8_t*)0x7fff001fee2a = t617;
    *(uint8_t*)0x7fff001fee2a = t617;

    // 0x181661e21: mov ecx, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x181661e2a: movzx eax, cl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x181661e2d: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t621;

    // 0x181661e30: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v4879;

    // 0x181661eb9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5046;

    // 0x181661ed1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x665178198dd26a33;

    // 0x181661edb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5087;

    // 0x181661f1b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1eccd375d1529767;

    // 0x181661f22: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181661f33: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4911;

    // 0x181661f70: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6b0ee35b44bddf37;

    // 0x181661f79: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x181661fae: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xeb;
    *(uint8_t*)0x7fff001fed26 = 0xea;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0x71;
    *(uint8_t*)0x7fff001fed23 = 0x4e;
    *(uint8_t*)0x7fff001fed22 = 0x54;
    *(uint8_t*)0x7fff001fed21 = 0x69;
    *(uint64_t*)0x7fff001fed20 = v5340;

    // 0x181661fd1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5388;

    // 0x181662055: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5551;

    // 0x18166206a: cmp r8, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x181662071: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t630;
    *(uint8_t*)0x7fff001fee2c = t630;

    // 0x1816620ae: cmp rbx, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x1816620b5: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t632;
    *(uint8_t*)0x7fff001fee2d = t632;

    // 0x1816620f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1816620f9: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t634;
    *(uint8_t*)0x7fff001fee2e = t634;

    // 0x181662129: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t635;
    *(uint8_t*)0x7fff001fed46 = t636;
    *(uint8_t*)0x7fff001fed45 = t637;
    *(uint8_t*)0x7fff001fed44 = t638;
    *(uint8_t*)0x7fff001fed43 = t639;
    *(uint8_t*)0x7fff001fed42 = t640;
    *(uint8_t*)0x7fff001fed41 = t641;
    *(uint64_t*)0x7fff001fed40 = v5788;

    // 0x18166216f: movzx eax, r14b
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x181662173: and eax, r15d
    *(bytes<0>*)<sym> = t644;

    // 0x18166217d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t645;
    *(uint8_t*)0x7fff001fed5e = t646;
    *(uint8_t*)0x7fff001fed5d = t647;
    *(uint8_t*)0x7fff001fed5c = t648;
    *(uint8_t*)0x7fff001fed5b = t649;
    *(uint8_t*)0x7fff001fed5a = t650;
    *(uint8_t*)0x7fff001fed59 = t651;
    *(uint64_t*)0x7fff001fed58 = v5911;

    // 0x181662187: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t652;
    *(uint8_t*)0x7fff001fed86 = t653;
    *(uint8_t*)0x7fff001fed85 = t654;
    *(uint8_t*)0x7fff001fed84 = t655;
    *(uint8_t*)0x7fff001fed83 = t656;
    *(uint8_t*)0x7fff001fed82 = t657;
    *(uint8_t*)0x7fff001fed81 = t658;
    *(uint64_t*)0x7fff001fed80 = v5935;

    // 0x1816621a3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5969;

    // 0x181662236: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v6144;

    // 0x1816622a9: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t666;
    *(uint8_t*)0x7fff001fee16 = t667;
    *(uint8_t*)0x7fff001fee15 = t668;
    *(uint8_t*)0x7fff001fee14 = t669;
    *(uint8_t*)0x7fff001fee13 = t670;
    *(uint8_t*)0x7fff001fee12 = t671;
    *(uint8_t*)0x7fff001fee11 = t672;
    *(uint64_t*)0x7fff001fee10 = v6132;

    // 0x1816622d7: and r13d, esi
    *(bytes<0>*)<sym> = t673;

    // 0x1816622de: lea r9d, [rax + r14]
    *(bytes<0>*)<sym> = t674;

    // 0x1816622e2: and r9d, esi
    *(bytes<0>*)<sym> = t675;

    // 0x1816622f6: mov r11d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1816622f9: and r11d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x1816622fe: cmp r13d, r9d
    *(bytes<0>*)<sym> = t678;

    // 0x181662304: add ecx, edx
    *(bytes<0>*)<sym> = t679;

    // 0x181662306: add eax, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x181662308: and esi, eax
    *(bytes<0>*)<sym> = t681;

    // 0x18166231f: cmp r11d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x181662330: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t683;
    *(uint8_t*)0x7fff001fee46 = t684;
    *(uint8_t*)0x7fff001fee45 = t685;
    *(uint8_t*)0x7fff001fee44 = t686;
    *(uint8_t*)0x7fff001fee43 = t687;
    *(uint8_t*)0x7fff001fee42 = t688;
    *(uint8_t*)0x7fff001fee41 = t689;
    *(uint64_t*)0x7fff001fee40 = v6523;

    // 0x181662334: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t690;
    *(uint8_t*)0x7fff001fee4e = t691;
    *(uint8_t*)0x7fff001fee4d = t692;
    *(uint8_t*)0x7fff001fee4c = t693;
    *(uint8_t*)0x7fff001fee4b = t694;
    *(uint8_t*)0x7fff001fee4a = t695;
    *(uint8_t*)0x7fff001fee49 = t696;
    *(uint64_t*)0x7fff001fee48 = v6368;

    // 0x181662339: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t697;
    *(uint8_t*)0x7fff001fee7e = t698;
    *(uint8_t*)0x7fff001fee7d = t699;
    *(uint8_t*)0x7fff001fee7c = t700;
    *(uint8_t*)0x7fff001fee7b = t701;
    *(uint8_t*)0x7fff001fee7a = t702;
    *(uint8_t*)0x7fff001fee79 = t703;
    *(uint64_t*)0x7fff001fee78 = v6134;

    // 0x18166233e: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t704;
    *(uint8_t*)0x7fff001feebe = t705;
    *(uint8_t*)0x7fff001feebd = t706;
    *(uint8_t*)0x7fff001feebc = t707;
    *(uint8_t*)0x7fff001feebb = t708;
    *(uint8_t*)0x7fff001feeba = t709;
    *(uint8_t*)0x7fff001feeb9 = t710;
    *(uint64_t*)0x7fff001feeb8 = v6320;

    // 0x181662346: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t711;

    // 0x181662363: movzx eax, dl
    *(bytes<0>*)<sym> = t712;
    *(bytes<0>*)<sym> = t713;

    // 0x1816623bf: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t714;
    *(uint8_t*)0x7fff001feec6 = t715;
    *(uint8_t*)0x7fff001feec5 = t716;
    *(uint8_t*)0x7fff001feec4 = t717;
    *(uint8_t*)0x7fff001feec3 = t718;
    *(uint8_t*)0x7fff001feec2 = t719;
    *(uint8_t*)0x7fff001feec1 = t720;
    *(uint64_t*)0x7fff001feec0 = v6740;

    // 0x18166245b: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t721;
    *(uint8_t*)0x7fff001feefe = t722;
    *(uint8_t*)0x7fff001feefd = t723;
    *(uint8_t*)0x7fff001feefc = t724;
    *(uint8_t*)0x7fff001feefb = t725;
    *(uint8_t*)0x7fff001feefa = t726;
    *(uint8_t*)0x7fff001feef9 = t727;
    *(uint64_t*)0x7fff001feef8 = v6904;

    // 0x1816624fb: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t728;
    *(uint8_t*)0x7fff001fef0e = t729;
    *(uint8_t*)0x7fff001fef0d = t730;
    *(uint8_t*)0x7fff001fef0c = t731;
    *(uint8_t*)0x7fff001fef0b = t732;
    *(uint8_t*)0x7fff001fef0a = t733;
    *(uint8_t*)0x7fff001fef09 = t734;
    *(uint64_t*)0x7fff001fef08 = v7084;

    // 0x181662548: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t735;
    *(uint8_t*)0x7fff001fef36 = t736;
    *(uint8_t*)0x7fff001fef35 = t737;
    *(uint8_t*)0x7fff001fef34 = t738;
    *(uint8_t*)0x7fff001fef33 = t739;
    *(uint8_t*)0x7fff001fef32 = t740;
    *(uint8_t*)0x7fff001fef31 = t741;
    *(uint64_t*)0x7fff001fef30 = v7164;

    // 0x181662573: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v7195;

    // 0x1816625a3: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t749;

    // 0x1816625c6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t750;
    *(uint8_t*)0x7fff001fef7e = t751;
    *(uint8_t*)0x7fff001fef7d = t752;
    *(uint8_t*)0x7fff001fef7c = t753;
    *(uint8_t*)0x7fff001fef7b = t754;
    *(uint8_t*)0x7fff001fef7a = t755;
    *(uint8_t*)0x7fff001fef79 = t756;
    *(uint64_t*)0x7fff001fef78 = v7267;

    // 0x1816625fe: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t519;

    // 0x181662607: movzx eax, al
    *(bytes<0>*)<sym> = t757;
    *(bytes<0>*)<sym> = t758;

    // 0x18166260a: mov r9d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t522;

    // 0x181662611: and r9d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x181662614: or r9d, edx
    *(bytes<0>*)<sym> = t760;

    // 0x181662620: movzx eax, al
    *(bytes<0>*)<sym> = t761;
    *(bytes<0>*)<sym> = t762;

    // 0x181662623: and eax, r15d
    *(bytes<0>*)<sym> = t763;

    // 0x181662626: or eax, r9d
    *(bytes<0>*)<sym> = t764;

    // 0x181662632: movzx edx, dl
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x181662635: and edx, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x181662638: or edx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x181662660: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t769;
    *(uint8_t*)0x7fff001fef86 = t770;
    *(uint8_t*)0x7fff001fef85 = t771;
    *(uint8_t*)0x7fff001fef84 = t772;
    *(uint8_t*)0x7fff001fef83 = t773;
    *(uint8_t*)0x7fff001fef82 = t774;
    *(uint8_t*)0x7fff001fef81 = t775;
    *(uint64_t*)0x7fff001fef80 = v7527;

    // 0x181662668: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t776;
    *(uint8_t*)0x7fff001fef8e = t777;
    *(uint8_t*)0x7fff001fef8d = t778;
    *(uint8_t*)0x7fff001fef8c = t779;
    *(uint8_t*)0x7fff001fef8b = t780;
    *(uint8_t*)0x7fff001fef8a = t781;
    *(uint8_t*)0x7fff001fef89 = t782;
    *(uint64_t*)0x7fff001fef88 = v7535;

    // 0x1816626b5: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t783;

    // 0x1816626d8: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v7623;

    // 0x1816626f3: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t791;
    *(uint8_t*)0x7fff001fefc6 = t792;
    *(uint8_t*)0x7fff001fefc5 = t793;
    *(uint8_t*)0x7fff001fefc4 = t794;
    *(uint8_t*)0x7fff001fefc3 = t795;
    *(uint8_t*)0x7fff001fefc2 = t796;
    *(uint8_t*)0x7fff001fefc1 = t797;
    *(uint64_t*)0x7fff001fefc0 = v7688;

    // 0x1816626fb: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t798;
    *(uint8_t*)0x7fff001fefce = t799;
    *(uint8_t*)0x7fff001fefcd = t800;
    *(uint8_t*)0x7fff001fefcc = t801;
    *(uint8_t*)0x7fff001fefcb = t802;
    *(uint8_t*)0x7fff001fefca = t803;
    *(uint8_t*)0x7fff001fefc9 = t804;
    *(uint64_t*)0x7fff001fefc8 = v7696;

    // 0x181662779: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t805;
    *(uint8_t*)0x7fff001fefde = t806;
    *(uint8_t*)0x7fff001fefdd = t807;
    *(uint8_t*)0x7fff001fefdc = t808;
    *(uint8_t*)0x7fff001fefdb = t809;
    *(uint8_t*)0x7fff001fefda = t810;
    *(uint8_t*)0x7fff001fefd9 = t811;
    *(uint64_t*)0x7fff001fefd8 = v7828;

    // 0x1803d5bcb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5bd0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t812;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t813;

    // 0x1803d5bd8: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5bdd;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t814;
    *(uint8_t*)0x7fff001feff6 = t815;
    *(uint8_t*)0x7fff001feff5 = t816;
    *(uint8_t*)0x7fff001feff4 = t817;
    *(uint8_t*)0x7fff001feff3 = t818;
    *(uint8_t*)0x7fff001feff2 = t819;
    *(uint8_t*)0x7fff001feff1 = t820;
    *(uint64_t*)0x7fff001feff0 = v8081;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t821;
    *(uint8_t*)0x7fff001fefee = t822;
    *(uint8_t*)0x7fff001fefed = t823;
    *(uint8_t*)0x7fff001fefec = t824;
    *(uint8_t*)0x7fff001fefeb = t825;
    *(uint8_t*)0x7fff001fefea = t826;
    *(uint8_t*)0x7fff001fefe9 = t827;
    *(uint64_t*)0x7fff001fefe8 = v8085;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t828;
    *(uint8_t*)0x7fff001fefe6 = t829;
    *(uint8_t*)0x7fff001fefe5 = t830;
    *(uint8_t*)0x7fff001fefe4 = t831;
    *(uint8_t*)0x7fff001fefe3 = t832;
    *(uint8_t*)0x7fff001fefe2 = t833;
    *(uint8_t*)0x7fff001fefe1 = t834;
    *(uint64_t*)0x7fff001fefe0 = v8101;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t835;
    *(uint8_t*)0x7fff001fefde = t836;
    *(uint8_t*)0x7fff001fefdd = t837;
    *(uint8_t*)0x7fff001fefdc = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint64_t*)0x7fff001fefd8 = v8059;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t842;
    *(uint8_t*)0x7fff001fefd6 = t843;
    *(uint8_t*)0x7fff001fefd5 = t844;
    *(uint8_t*)0x7fff001fefd4 = t845;
    *(uint8_t*)0x7fff001fefd3 = t846;
    *(uint8_t*)0x7fff001fefd2 = t847;
    *(uint8_t*)0x7fff001fefd1 = t848;
    *(uint64_t*)0x7fff001fefd0 = v8116;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t849;
    *(uint8_t*)0x7fff001fefce = t850;
    *(uint8_t*)0x7fff001fefcd = t851;
    *(uint8_t*)0x7fff001fefcc = t852;
    *(uint8_t*)0x7fff001fefcb = t853;
    *(uint8_t*)0x7fff001fefca = t854;
    *(uint8_t*)0x7fff001fefc9 = t855;
    *(uint64_t*)0x7fff001fefc8 = v8093;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a5601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xf4c2ebc8ab3a5603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xf4c2ebc8ab3a5605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xf4c2ebc8ab3a5607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xf4c2ebc8ab3a5609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xf4c2ebc8ab3a560b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xf4c2ebc8ab3a560d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xf4c2ebc8ab3a560f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xf4c2ebc8ab3a5611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xf4c2ebc8ab3a5613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xf4c2ebc8ab3a5615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xf4c2ebc8ab3a5617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xf4c2ebc8ab3a5619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xf4c2ebc8ab3a561b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xf4c2ebc8ab3a561d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xf4c2ebc8ab3a561f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xf4c2ebc8ab3a5621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xf4c2ebc8ab3a5623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xf4c2ebc8ab3a5625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xf4c2ebc8ab3a5627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xf4c2ebc8ab3a5629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xf4c2ebc8ab3a562b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xf4c2ebc8ab3a562d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xf4c2ebc8ab3a562f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xf4c2ebc8ab3a5631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xf4c2ebc8ab3a5633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xf4c2ebc8ab3a5635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xf4c2ebc8ab3a5637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xf4c2ebc8ab3a5639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xf4c2ebc8ab3a563b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xf4c2ebc8ab3a563d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xf4c2ebc8ab3a563f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xf4c2ebc8ab3a5641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xf4c2ebc8ab3a5643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xf4c2ebc8ab3a5645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xf4c2ebc8ab3a5647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xf4c2ebc8ab3a5649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xf4c2ebc8ab3a564b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xf4c2ebc8ab3a564d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xf4c2ebc8ab3a564f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xf4c2ebc8ab3a5651: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xf4c2ebc8ab3a5653: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xf4c2ebc8ab3a5655: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;
```
