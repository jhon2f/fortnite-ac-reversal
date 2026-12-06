# Devirtualized pseudocode — chain bdll_1803e4666

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4666` |
| seed | `0x73daf95e404ad25e` |
| insns_emulated | `1561` |
| expected_insns | `1500` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803aa948` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1354 |
| raw mem_writes | 1852 |
| stmts after lifting | 3206 |
| constant-only writes before fold | 1580 |
| constant-only writes after fold  | 1580 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1090 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v3106 - v2923)
    t3 = (v3108 - v3102)
    t4 = (v3170 ^ v3168)
    t5 = (v3172 * v3168)
    t6 = (v3183 >> 0x3c)
    t7 = (v3192 >> 0x20)
    t8 = (v3194 >> (zext<64>(extract<7:0>(v3185)) & 0x3f))
    t9 = (v3201 ^ v3179)
   t10 = (v3208 * v3168)
   t11 = (v3221 ^ v3219)
   t12 = (v3223 * v3219)
   t13 = (v3234 >> 0x3c)
   t14 = (v3243 >> 0x20)
   t15 = (v3245 >> (zext<64>(extract<7:0>(v3236)) & 0x3f))
   t16 = (v3252 ^ v3230)
   t17 = (v3259 * v3219)
   t18 = (v3215 ^ v3266)
   t19 = (v3281 ^ v3279)
   t20 = (v3283 * v3279)
   t21 = (v3294 >> 0x3c)
   t22 = (v3303 >> 0x20)
   t23 = (v3305 >> (zext<64>(extract<7:0>(v3296)) & 0x3f))
   t24 = (v3319 + v3270)
   t25 = (v3312 ^ v3290)
   t26 = (v3329 * v3279)
   t27 = (v3336 ^ v3266)
   t28 = (v3349 ^ v3347)
   t29 = (v3351 * v3347)
   t30 = (v3362 >> 0x3c)
   t31 = (v3371 >> 0x20)
   t32 = (v3373 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t33 = (v3387 ^ v3340)
   t34 = (v3380 ^ v3358)
   t35 = (v3396 * v3347)
   t36 = (v3403 ^ v3266)
   t37 = (v3414 ^ v3407)
   t38 = (v3416 | v3389)
   t39 = concat(0x0, ((v3457 == 1) ? 0x1 : 0x0))
   t40 = (v3021 ^ v3461)
   t41 = (v3463 * v3461)
   t42 = (v3474 >> 0x3c)
   t43 = (v3483 >> 0x20)
   t44 = (v3485 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t45 = (v3492 ^ v3470)
   t46 = (v3499 * v3461)
   t47 = (v3506 ^ v3266)
   t48 = concat(0x0, ((v3532 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3693)
   t50 = (v3321 * v3694)
   t51 = (v3907 - v3881)
   t52 = (v3917 + v3881)
   t53 = (v4148 - v4140)
   t54 = (v4158 + v4150)
   t55 = (v4393 - v4212)
   t56 = (v4613 - v4212)
   t57 = (v4640 ^ v4636)
   t58 = (v4642 * v4636)
   t59 = (v4653 >> 0x3c)
   t60 = (v4662 >> 0x20)
   t61 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t62 = (v4678 + v4628)
   t63 = (v4671 ^ v4649)
   t64 = (v4688 * v4636)
   t65 = (v4701 ^ v4699)
   t66 = (v4703 * v4699)
   t67 = (v4714 >> 0x3c)
   t68 = (v4723 >> 0x20)
   t69 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
   t70 = (v4732 ^ v4710)
   t71 = (v4739 * v4699)
   t72 = (v4695 ^ v4746)
   t73 = (v4759 ^ v4757)
   t74 = (v4761 * v4757)
   t75 = (v4772 >> 0x3c)
   t76 = (v4781 >> 0x20)
   t77 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t78 = (v4797 ^ v4750)
   t79 = (v4790 ^ v4768)
   t80 = (v4806 * v4757)
   t81 = (v4813 ^ v4746)
   t82 = (v4824 ^ v4817)
   t83 = (v4826 | v4799)
   t84 = (v4842 ^ v4840)
   t85 = (v4844 * v4840)
   t86 = (v4855 >> 0x3c)
   t87 = (v4864 >> 0x20)
   t88 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t89 = (v4873 ^ v4851)
   t90 = (v4880 * v4840)
   t91 = (v4887 ^ v4746)
   t92 = (v4898 ^ v4891)
   t93 = (v4932 - v4924)
   t94 = (v4900 | v4833)
   t95 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
   t96 = (v4966 ^ v4964)
   t97 = (v4968 * v4964)
   t98 = (v4979 >> 0x3c)
   t99 = (v4988 >> 0x20)
  t100 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
  t101 = (v4997 ^ v4975)
  t102 = (v5011 * v4964)
  t103 = (v5018 ^ v4746)
  t104 = (v5022 - v4212)
  t105 = (v5061 + v5053)
  t106 = (v4924 + v3589)
  t107 = (v5087 + v5079)
  t108 = (v5225 & v5129)
  t109 = (v5227 * 0x2)
  t110 = (v5256 - v5254)
  t111 = (v5268 + v5260)
  t112 = (v5278 + v5260)
  t113 = (v5280 | v5290)
  t114 = (v5270 - v5292)
  t115 = (v5258 & v5309)
  t116 = (v5288 & v5309)
  t117 = (v5299 & v5309)
  t118 = concat(0x0, ((v5341 == 1) ? 0x1 : 0x0))
  t119 = (v5301 & v5309)
  t120 = zext<?>(v5364)
  t121 = (v5365 << 0x25)
  t122 = (v5373 | v5349)
  t123 = (v5389 | v5391)
  t124 = (v5423 - v5380)
  t125 = (v5425 * v5416)
  t126 = (v5433 + v5380)
  t127 = (v5467 - v5460)
  t128 = (v5477 + v5469)
  t129 = (v5498 | v5391)
  t130 = (v5523 * v5479)
  t131 = (v5540 - v5525)
  t132 = (v5556 + v5548)
  t133 = (v5479 - v5525)
  t134 = (v5525 + v5460)
  t135 = (v5602 + v5594)
  t136 = (v5624 + v5630)
  t137 = (v5632 & v5640)
  t138 = (v5626 >> 0x25)
  t139 = (v5628 >> 0x24)
  t140 = zext<?>(v5682)
  t141 = zext<?>(v5698)
  t142 = zext<?>(v5715)
  t143 = zext<?>(v5724)
  t144 = (v5725 << 0x25)
  t145 = (v5733 | v5318)
  t146 = (v5740 >> 0x3d)
  t147 = (v5754 - v5747)
  t148 = (v5516 * v5756)
  t149 = (v5770 - v5768)
  t150 = (v5768 - v5747)
  t151 = (v5764 + v5747)
  t152 = (v5794 - v5764)
  t153 = (v5756 - v5764)
  t154 = concat(extract<63:8>(v5910), 0x1)
  t155 = (v6100 * v6102)
  t156 = (v6108 * v6102)
  t157 = (v6114 + v6110)
  t158 = (v6110 - v6124)
  t159 = (v6136 + v6128)
  t160 = (v6158 + v6150)
  t161 = (v6104 + v6059)
  t162 = (v6172 + v6124)
  t163 = (v6204 + v6196)
  t164 = (v6206 + v5886)
  t165 = zext<?>(v6320)
  t166 = zext<?>(v6441)
  t167 = zext<?>(v6472)
  t168 = zext<?>(v6563)
  t169 = zext<?>(v6654)
  t170 = zext<?>(v6685)
  t171 = zext<?>(v6716)
  t172 = zext<?>(v6777)
  t173 = zext<?>(v6808)
  t174 = zext<?>(v6929)
  t175 = zext<?>(v7020)
  t176 = (v7073 + v7071)
  t177 = (v7094 + v7071)
  t178 = (v7075 + 0x17fffb669)
  t179 = (v7123 + v7115)
  t180 = (v7159 ^ v7157)
  t181 = concat(0x0, (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, (((~(v7212) & ~(v7216)) == 1) ? 0x1 : 0x0))
  t183 = concat(0x1803a1d, ((v7239 == 1) ? 0x1 : 0x0))
  t184 = concat(0x1803a1d, (((v7239 == 1) ? 0x1 : 0x0) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)))
  t185 = zext<?>(v7274)
  t186 = (v7289 - v7161)
  t187 = (v7299 + v7291)
  t188 = (v7301 * v7275)
  t189 = (v7161 + v7233)
  t190 = (v7313 + v7309)
  t191 = (v7329 ^ v7245)
  t192 = (v7338 + v7331)
  t193 = (v7348 ^ v7245)
  t194 = (v7281 - v7350)
  t195 = (v7365 + v7357)
  t196 = (v7367 * v7275)
  t197 = (v7350 + v7233)
  t198 = (v7394 + v7377)
  t199 = (v7410 ^ v7245)
  t200 = (v7430 + v7412)
  t201 = (v7446 + v7438)
  t202 = (v7448 * v7220)
  t203 = (v7460 - v7277)
  t204 = (v7462 - v7456)
  t205 = (v7470 * v7260)
  t206 = (v7478 + v7456)
  t207 = concat(0x0, (((~(v7501) & ~(v7505)) == 1) ? 0x1 : 0x0))
  t208 = (v7524 ^ v7522)
  t209 = (v7526 * v7522)
  t210 = (v7537 >> 0x3c)
  t211 = (v7546 >> 0x20)
  t212 = (v7548 >> (zext<64>(extract<7:0>(v7539)) & 0x3f))
  t213 = (v7555 ^ v7533)
  t214 = (v7562 * v7522)
  t215 = (v7575 ^ v7573)
  t216 = (v7577 * v7573)
  t217 = (v7588 >> 0x3c)
  t218 = (v7597 >> 0x20)
  t219 = (v7599 >> (zext<64>(extract<7:0>(v7590)) & 0x3f))
  t220 = (v7606 ^ v7584)
  t221 = (v7613 * v7573)
  t222 = (v7569 ^ v7620)
  t223 = (v7635 ^ v7633)
  t224 = (v7637 * v7633)
  t225 = (v7648 >> 0x3c)
  t226 = (v7657 >> 0x20)
  t227 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t228 = (v7673 + v7624)
  t229 = (v7666 ^ v7644)
  t230 = (v7683 * v7633)
  t231 = (v7690 ^ v7620)
  t232 = (v7703 ^ v7701)
  t233 = (v7705 * v7701)
  t234 = (v7716 >> 0x3c)
  t235 = (v7725 >> 0x20)
  t236 = (v7727 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
  t237 = (v7741 ^ v7694)
  t238 = (v7734 ^ v7712)
  t239 = (v7750 * v7701)
  t240 = (v7757 ^ v7620)
  t241 = (v7768 ^ v7761)
  t242 = (v7482 + v7147)
  t243 = (v7777 + 0xffffffffffffff20)
  t244 = -(v7482)
  t245 = (v7787 * v7509)
  t246 = (v7770 | v7743)
  t247 = concat(0x0, ((v7811 == 1) ? 0x1 : 0x0))
  t248 = (v7375 ^ v7815)
  t249 = (v7817 * v7815)
  t250 = (v7828 >> 0x3c)
  t251 = (v7837 >> 0x20)
  t252 = (v7839 >> (zext<64>(extract<7:0>(v7830)) & 0x3f))
  t253 = (v7846 ^ v7824)
  t254 = (v7853 * v7815)
  t255 = (v7860 ^ v7620)
  t256 = concat(0x0, ((v7886 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8047)
  t258 = (v7675 * v8048)
  t259 = zext<?>(v8243)
  t260 = (v8262 - v8235)
  t261 = (v8264 * v8244)
  t262 = (v8272 + v8235)
  t263 = (v8503 - v8495)
  t264 = (v8513 + v8505)
  t265 = (v8525 ^ v8523)
  t266 = (v8527 * v8523)
  t267 = (v8538 >> 0x3c)
  t268 = (v8547 >> 0x20)
  t269 = (v8549 >> (zext<64>(extract<7:0>(v8540)) & 0x3f))
  t270 = (v8556 ^ v8534)
  t271 = (v8575 * v8523)
  t272 = (v8588 ^ v8586)
  t273 = (v8590 * v8586)
  t274 = (v8601 >> 0x3c)
  t275 = (v8610 >> 0x20)
  t276 = (v8612 >> (zext<64>(extract<7:0>(v8603)) & 0x3f))
  t277 = (v8619 ^ v8597)
  t278 = (v8626 * v8586)
  t279 = (v8582 ^ v8633)
  t280 = (v8646 ^ v8644)
  t281 = (v8648 * v8644)
  t282 = (v8659 >> 0x3c)
  t283 = (v8668 >> 0x20)
  t284 = (v8670 >> (zext<64>(extract<7:0>(v8661)) & 0x3f))
  t285 = (v8684 ^ v8637)
  t286 = (v8677 ^ v8655)
  t287 = (v8693 * v8644)
  t288 = (v8700 ^ v8633)
  t289 = (v8711 ^ v8704)
  t290 = zext<?>(v8722)
  t291 = concat(extract<63:8>(v8723), (extract<7:0>(v8720) ^ 0x1))
  t292 = zext<?>(v8736)
  t293 = concat(extract<63:8>(v8737), (extract<7:0>(v8720) & (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)))
  t294 = (v8750 - v8567)
  t295 = zext<?>(v8761)
  t296 = (v8752 * v8762)
  t297 = (v8713 | v8686)
  t298 = concat(extract<63:8>(v8762), ((v8784 == 1) ? 0x1 : 0x0))
  t299 = (v8801 ^ v8799)
  t300 = (v8814 * v8799)
  t301 = (v8825 >> 0x3c)
  t302 = (v8834 >> 0x20)
  t303 = (v8836 >> (zext<64>(extract<7:0>(v8827)) & 0x3f))
  t304 = concat(extract<63:8>(v8762), (((v8784 == 1) ? 0x1 : 0x0) & (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)))
  t305 = (v8843 ^ v8821)
  t306 = (v8857 * v8799)
  t307 = (v8864 ^ v8633)
  t308 = (v8875 ^ v8868)
  t309 = concat(0x0, ((v8882 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v8900)
  t311 = zext<?>(v8903)
  t312 = (v8926 ^ v8924)
  t313 = (v8928 * v8924)
  t314 = (v8939 >> 0x3c)
  t315 = (v8948 >> 0x20)
  t316 = (v8950 >> (zext<64>(extract<7:0>(v8941)) & 0x3f))
  t317 = (v8957 ^ v8935)
  t318 = (v8964 * v8924)
  t319 = (v8971 ^ v8633)
  t320 = (v8975 - v8567)
  t321 = (v8982 - v8775)
  t322 = (v9040 + v8990)
  t323 = (v9042 * v8911)
  t324 = zext<?>(v9275)
  t325 = concat(extract<63:8>(v9276), ((((~(v7501) & ~(v7505)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8739)))
  t326 = (v8775 + v9269)
  t327 = (v9285 + v8567)
  t328 = (v9295 - v9287)
  t329 = zext<?>(v9306)
  t330 = (v9297 * v9307)
  t331 = (v9387 - v8567)
  t332 = (v9394 - v8775)
  t333 = (v9402 - v9269)
  t334 = (v9410 - v9309)
  t335 = (v9426 + v9418)
  t336 = (v9287 + v7943)
  t337 = (v9436 + v9309)
  t338 = (v9452 + v9444)
  t339 = -(v9498)
  t340 = concat(extract<63:8>(v9269), ((v7239 == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v9510)
  t342 = concat(extract<63:8>(v8775), (extract<7:0>(v8720) ^ 0x1))
  t343 = concat(extract<63:8>(v9511), (((v7239 == 1) ? 0x1 : 0x0) | (extract<7:0>(v8720) ^ 0x1)))
  t344 = concat(0xfdb9f70dffffff, (0x1 | ((v7239 == 1) ? 0x1 : 0x0)))
  t345 = concat(0xfdb9f70dffffff, ((0x1 | ((v7239 == 1) ? 0x1 : 0x0)) & (((v7239 == 1) ? 0x1 : 0x0) | (extract<7:0>(v8720) ^ 0x1))))
  t346 = (v9552 | v8762)
  t347 = zext<?>(v9562)
  t348 = (v9563 | v9554)
  t349 = (v9565 | v9572)
  t350 = (v9574 * v9500)
  t351 = (v9581 + v9498)
  t352 = zext<?>(v9603)
  t353 = zext<?>(v9617)
  t354 = -(v9625)
  t355 = (v9639 + v9631)
  t356 = (v9649 + v9631)
  t357 = (v9651 | v9661)
  t358 = (v9641 - v9663)
  t359 = (v9659 & v9680)
  t360 = (v9670 & v9680)
  t361 = concat(0x0, ((v9712 == 1) ? 0x1 : 0x0))
  t362 = (v9672 & v9680)
  t363 = zext<?>(v9735)
  t364 = (v9736 << 0x25)
  t365 = (v9744 | v9720)
  t366 = (v9760 | v9762)
  t367 = (v9773 | v9554)
  t368 = (v9780 | v9572)
  t369 = (v9794 - v9751)
  t370 = (v9796 * v9787)
  t371 = (v9804 + v9751)
  t372 = (v9827 ^ v9829)
  t373 = (v9838 - v9831)
  t374 = (v9848 + v9840)
  t375 = (v9572 | v8762)
  t376 = (v9869 | v9762)
  t377 = (v9894 * v9850)
  t378 = (v9900 ^ v9829)
  t379 = (v9902 - v9831)
  t380 = (v9911 - v9896)
  t381 = (v9927 + v9919)
  t382 = (v9850 - v9896)
  t383 = (v9896 + v9831)
  t384 = (v9929 * v9865)
  t385 = (v9937 - v9953)
  t386 = (v9945 + v9953)
  t387 = (v9973 + v9965)
  t388 = (v9957 * v9531)
  t389 = (v9975 + v9983)
  t390 = zext<?>(v10020)
  t391 = concat(extract<63:8>(v10021), (extract<7:0>(v9909) ^ 0xbe))
  t392 = concat(extract<63:8>(v10021), ((extract<7:0>(v9909) ^ 0xbe) + 0xc8))
  t393 = zext<?>(v10085)
  t394 = zext<?>(v10094)
  t395 = (v10095 << 0x25)
  t396 = (v10103 | v9689)
  t397 = (v10110 >> (zext<64>(((extract<7:0>(v9909) ^ 0xbe) + 0xc8)) & 0x3f))
  t398 = (v10124 - v10117)
  t399 = (v9887 * v10126)
  t400 = -(v10138)
  t401 = (v10142 * v9531)
  t402 = (v10150 + v10138)
  t403 = (v10138 - v10117)
  t404 = (v10134 + v10117)
  t405 = (v10164 - v10134)
  t406 = (v10126 - v10134)
  t407 = (v10174 * v9865)
  t408 = (v10172 + v10190)
  t409 = (v10182 - v10190)
  t410 = (v10202 * v9531)
  t411 = (v10210 + v10194)
  t412 = -(v10224)
  t413 = concat(extract<63:8>(v10190), ((v7172 == 1) ? 0x1 : 0x0))
  t414 = concat(extract<63:8>(v10236), (v9602 | ((v7172 == 1) ? 0x1 : 0x0)))
  t415 = (v10245 | v8779)
  t416 = concat(extract<63:8>(v10280), ((v10252 == 0) ? 0x1 : 0x0))
  t417 = concat(extract<63:8>(v10280), (((v10252 == 0) ? 0x1 : 0x0) | ((v7172 == 1) ? 0x1 : 0x0)))
  t418 = concat(extract<63:8>(v10280), ((((v10252 == 0) ? 0x1 : 0x0) | ((v7172 == 1) ? 0x1 : 0x0)) & (v9602 | ((v7172 == 1) ? 0x1 : 0x0))))
  t419 = zext<?>(v10343)
  t420 = (v10344 | v9531)
  t421 = (v10346 * v10226)
  t422 = (v10353 + v10224)
  t423 = (v10387 ^ v10023)
  t424 = (v10396 + v10389)
  t425 = (v10433 + v10431)
  t426 = (v10443 + v10435)
  t427 = (v10472 * v10474)
  t428 = (v10480 * v10474)
  t429 = (v10486 + v10482)
  t430 = (v10488 * v9869)
  t431 = (v10482 - v10496)
  t432 = (v10508 + v10500)
  t433 = (v10510 * v9865)
  t434 = (v10500 - v10518)
  t435 = (v10530 + v10522)
  t436 = (v10532 * v9531)
  t437 = (v10476 + v10431)
  t438 = (v10544 + v10496)
  t439 = (v10552 + v10518)
  t440 = (v10560 + v10540)
  t441 = (v10576 + v10568)
  t442 = (v10578 + v10256)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v3027)
  t528 = extract<55:48>(v3027)
  t529 = extract<47:40>(v3027)
  t530 = extract<39:32>(v3027)
  t531 = extract<31:24>(v3027)
  t532 = extract<23:16>(v3027)
  t533 = extract<15:8>(v3027)
  t534 = (v3510 - v3517)
  t535 = extract<63:56>(v3602)
  t536 = extract<55:48>(v3602)
  t537 = extract<47:40>(v3602)
  t538 = extract<39:32>(v3602)
  t539 = extract<31:24>(v3602)
  t540 = extract<23:16>(v3602)
  t541 = extract<15:8>(v3602)
  t542 = extract<63:56>(v3615)
  t543 = extract<55:48>(v3615)
  t544 = extract<47:40>(v3615)
  t545 = extract<39:32>(v3615)
  t546 = extract<31:24>(v3615)
  t547 = extract<23:16>(v3615)
  t548 = extract<15:8>(v3615)
  t549 = extract<63:56>(v3641)
  t550 = extract<55:48>(v3641)
  t551 = extract<47:40>(v3641)
  t552 = extract<39:32>(v3641)
  t553 = extract<31:24>(v3641)
  t554 = extract<23:16>(v3641)
  t555 = extract<15:8>(v3641)
  t556 = extract<63:56>(v3654)
  t557 = extract<55:48>(v3654)
  t558 = extract<47:40>(v3654)
  t559 = extract<39:32>(v3654)
  t560 = extract<31:24>(v3654)
  t561 = extract<23:16>(v3654)
  t562 = extract<15:8>(v3654)
  t563 = (extract<31:0>(v3534) & extract<31:0>(v3459))
  t564 = extract<63:56>(v3694)
  t565 = extract<55:48>(v3694)
  t566 = extract<47:40>(v3694)
  t567 = extract<39:32>(v3694)
  t568 = extract<31:24>(v3693)
  t569 = extract<23:16>(v3693)
  t570 = extract<15:8>(v3693)
  t571 = extract<63:56>(v5101)
  t572 = extract<55:48>(v5101)
  t573 = extract<47:40>(v5101)
  t574 = extract<39:32>(v5101)
  t575 = extract<31:24>(v5101)
  t576 = extract<23:16>(v5101)
  t577 = extract<15:8>(v5101)
  t578 = (v5325 - v5290)
  t579 = (v5325 - v5349)
  t580 = (extract<31:0>(v5347) - zext<?>(v5358))
  t581 = extract<63:56>(v5437)
  t582 = extract<55:48>(v5437)
  t583 = extract<47:40>(v5437)
  t584 = extract<39:32>(v5437)
  t585 = extract<31:24>(v5437)
  t586 = extract<23:16>(v5437)
  t587 = extract<15:8>(v5437)
  t588 = (extract<31:0>(v5675) & 0x36010bb)
  t589 = (v5642 - v5311)
  t590 = (extract<31:0>(v5668) + zext<?>(v5692))
  t591 = (v5642 - v5318)
  t592 = (v5698 - (v5682 + zext<?>(v5709)))
  t593 = (v5715 + 0x1b0085d)
  t594 = extract<63:56>(v5886)
  t595 = extract<55:48>(v5886)
  t596 = extract<47:40>(v5886)
  t597 = extract<39:32>(v5886)
  t598 = extract<31:24>(v5886)
  t599 = extract<23:16>(v5886)
  t600 = extract<15:8>(v5886)
  t601 = extract<63:56>(v5910)
  t602 = extract<55:48>(v5910)
  t603 = extract<47:40>(v5910)
  t604 = extract<39:32>(v5910)
  t605 = extract<31:24>(v5910)
  t606 = extract<23:16>(v5910)
  t607 = extract<15:8>(v5910)
  t608 = extract<63:56>(v5616)
  t609 = extract<55:48>(v5616)
  t610 = extract<47:40>(v5616)
  t611 = extract<39:32>(v5616)
  t612 = extract<31:24>(v5616)
  t613 = extract<23:16>(v5616)
  t614 = extract<15:8>(v5616)
  t615 = extract<63:56>(v5844)
  t616 = extract<55:48>(v5844)
  t617 = extract<47:40>(v5844)
  t618 = extract<39:32>(v5844)
  t619 = extract<31:24>(v5844)
  t620 = extract<23:16>(v5844)
  t621 = extract<15:8>(v5844)
  t622 = extract<63:56>(v5792)
  t623 = extract<55:48>(v5792)
  t624 = extract<47:40>(v5792)
  t625 = extract<39:32>(v5792)
  t626 = extract<31:24>(v5792)
  t627 = extract<23:16>(v5792)
  t628 = extract<15:8>(v5792)
  t629 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5994, v5995, v5996, v5997, v5998, v5999, v6000, v6001)
  t630 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t631 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v5946, v5947, v5948, v5949, v5950, v5951, v5952, v5953)
  t632 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t633 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t634 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t635 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t636 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v5935, v5936, v5937, v5938, v5939, v5940, v5941, v5942)
  t637 = concat(v5924, v5925, v5926, v5927, v5928, v5929, v5930, v5931, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t638 = concat(v5913, v5914, v5915, v5916, v5917, v5918, v5919, v5920, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t639 = concat(v5900, v5901, v5902, v5903, v5904, v5905, v5906, v5907, v5889, v5890, v5891, v5892, v5893, v5894, v5895, v5896)
  t640 = extract<63:56>(v7075)
  t641 = extract<55:48>(v7075)
  t642 = extract<47:40>(v7075)
  t643 = extract<39:32>(v7075)
  t644 = extract<31:24>(v7075)
  t645 = extract<23:16>(v7075)
  t646 = extract<15:8>(v7075)
  t647 = extract<63:56>(v7096)
  t648 = extract<55:48>(v7096)
  t649 = extract<47:40>(v7096)
  t650 = extract<39:32>(v7096)
  t651 = extract<31:24>(v7096)
  t652 = extract<23:16>(v7096)
  t653 = extract<15:8>(v7096)
  t654 = extract<63:56>(v6230)
  t655 = extract<55:48>(v6230)
  t656 = extract<47:40>(v6230)
  t657 = extract<39:32>(v6230)
  t658 = extract<31:24>(v6230)
  t659 = extract<23:16>(v6230)
  t660 = extract<15:8>(v6230)
  t661 = (v7157 - v7168)
  t662 = ((v7172 == 1) ? 0x1 : 0x0)
  t663 = (v7157 - v7182)
  t664 = (v7157 - v7201)
  t665 = (v7157 - v7235)
  t666 = (((v7239 == 1) ? 0x1 : 0x0) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
  t667 = zext<?>(v7273)
  t668 = extract<63:56>(v7381)
  t669 = extract<55:48>(v7381)
  t670 = extract<47:40>(v7381)
  t671 = extract<39:32>(v7381)
  t672 = extract<31:24>(v7381)
  t673 = extract<23:16>(v7381)
  t674 = extract<15:8>(v7381)
  t675 = extract<63:56>(v7245)
  t676 = extract<55:48>(v7245)
  t677 = extract<47:40>(v7245)
  t678 = extract<39:32>(v7245)
  t679 = extract<31:24>(v7245)
  t680 = extract<23:16>(v7245)
  t681 = extract<15:8>(v7245)
  t682 = (v7245 - v7490)
  t683 = (v7864 - v7871)
  t684 = extract<63:56>(v7943)
  t685 = extract<55:48>(v7943)
  t686 = extract<47:40>(v7943)
  t687 = extract<39:32>(v7943)
  t688 = extract<31:24>(v7943)
  t689 = extract<23:16>(v7943)
  t690 = extract<15:8>(v7943)
  t691 = extract<63:56>(v7969)
  t692 = extract<55:48>(v7969)
  t693 = extract<47:40>(v7969)
  t694 = extract<39:32>(v7969)
  t695 = extract<31:24>(v7969)
  t696 = extract<23:16>(v7969)
  t697 = extract<15:8>(v7969)
  t698 = extract<63:56>(v7995)
  t699 = extract<55:48>(v7995)
  t700 = extract<47:40>(v7995)
  t701 = extract<39:32>(v7995)
  t702 = extract<31:24>(v7995)
  t703 = extract<23:16>(v7995)
  t704 = extract<15:8>(v7995)
  t705 = extract<63:56>(v8008)
  t706 = extract<55:48>(v8008)
  t707 = extract<47:40>(v8008)
  t708 = extract<39:32>(v8008)
  t709 = extract<31:24>(v8008)
  t710 = extract<23:16>(v8008)
  t711 = extract<15:8>(v8008)
  t712 = extract<63:56>(v7340)
  t713 = extract<55:48>(v7340)
  t714 = extract<47:40>(v7340)
  t715 = extract<39:32>(v7340)
  t716 = extract<31:24>(v7340)
  t717 = extract<23:16>(v7340)
  t718 = extract<15:8>(v7340)
  t719 = (extract<31:0>(v7888) & extract<31:0>(v7813))
  t720 = extract<63:56>(v8048)
  t721 = extract<55:48>(v8048)
  t722 = extract<47:40>(v8048)
  t723 = extract<39:32>(v8048)
  t724 = extract<31:24>(v8047)
  t725 = extract<23:16>(v8047)
  t726 = extract<15:8>(v8047)
  t727 = (extract<31:0>(v8239) & extract<31:0>(v8241))
  t728 = extract<63:56>(v8244)
  t729 = extract<55:48>(v8244)
  t730 = extract<47:40>(v8244)
  t731 = extract<39:32>(v8244)
  t732 = extract<31:24>(v8243)
  t733 = extract<23:16>(v8243)
  t734 = extract<15:8>(v8243)
  t735 = extract<63:56>(v8338)
  t736 = extract<55:48>(v8338)
  t737 = extract<47:40>(v8338)
  t738 = extract<39:32>(v8338)
  t739 = extract<31:24>(v8338)
  t740 = extract<23:16>(v8338)
  t741 = extract<15:8>(v8338)
  t742 = extract<31:0>(v8720)
  t743 = (extract<7:0>(v8720) ^ 0x1)
  t744 = (extract<7:0>(v8720) & (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
  t745 = zext<?>(v8760)
  t746 = extract<63:56>(v8762)
  t747 = extract<55:48>(v8762)
  t748 = extract<47:40>(v8762)
  t749 = extract<39:32>(v8762)
  t750 = extract<31:24>(v8761)
  t751 = extract<23:16>(v8761)
  t752 = extract<15:8>(v8761)
  t753 = extract<63:56>(v8779)
  t754 = extract<55:48>(v8779)
  t755 = extract<47:40>(v8779)
  t756 = extract<39:32>(v8779)
  t757 = extract<31:24>(v8779)
  t758 = extract<23:16>(v8779)
  t759 = extract<15:8>(v8779)
  t760 = extract<63:56>(v8351)
  t761 = extract<55:48>(v8351)
  t762 = extract<47:40>(v8351)
  t763 = extract<39:32>(v8351)
  t764 = extract<31:24>(v8351)
  t765 = extract<23:16>(v8351)
  t766 = extract<15:8>(v8351)
  t767 = extract<63:56>(v8877)
  t768 = extract<55:48>(v8877)
  t769 = extract<47:40>(v8877)
  t770 = extract<39:32>(v8877)
  t771 = extract<31:24>(v8877)
  t772 = extract<23:16>(v8877)
  t773 = extract<15:8>(v8877)
  t774 = (((v8784 == 1) ? 0x1 : 0x0) & (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
  t775 = zext<?>(v8899)
  t776 = (extract<31:0>(v8897) & v8900)
  t777 = extract<63:56>(v8904)
  t778 = extract<55:48>(v8904)
  t779 = extract<47:40>(v8904)
  t780 = extract<39:32>(v8904)
  t781 = extract<31:24>(v8903)
  t782 = extract<23:16>(v8903)
  t783 = extract<15:8>(v8903)
  t784 = extract<31:0>(v9273)
  t785 = ((((~(v7501) & ~(v7505)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8739))
  t786 = zext<?>(v9305)
  t787 = extract<63:56>(v9466)
  t788 = extract<55:48>(v9466)
  t789 = extract<47:40>(v9466)
  t790 = extract<39:32>(v9466)
  t791 = extract<31:24>(v9466)
  t792 = extract<23:16>(v9466)
  t793 = extract<15:8>(v9466)
  t794 = extract<31:0>(v9508)
  t795 = ((0x1 | ((v7239 == 1) ? 0x1 : 0x0)) & (((v7239 == 1) ? 0x1 : 0x0) | (extract<7:0>(v8720) ^ 0x1)))
  t796 = zext<?>(v9561)
  t797 = zext<?>(v9602)
  t798 = extract<63:56>(v9604)
  t799 = extract<55:48>(v9604)
  t800 = extract<47:40>(v9604)
  t801 = extract<39:32>(v9604)
  t802 = extract<31:24>(v9603)
  t803 = extract<23:16>(v9603)
  t804 = extract<15:8>(v9603)
  t805 = (v9603 & 0x1)
  t806 = (v9696 - v9661)
  t807 = (v9696 - v9720)
  t808 = (extract<31:0>(v9718) - zext<?>(v9729))
  t809 = extract<63:56>(v9808)
  t810 = extract<55:48>(v9808)
  t811 = extract<47:40>(v9808)
  t812 = extract<39:32>(v9808)
  t813 = extract<31:24>(v9808)
  t814 = extract<23:16>(v9808)
  t815 = extract<15:8>(v9808)
  t816 = extract<63:56>(v9869)
  t817 = extract<55:48>(v9869)
  t818 = extract<47:40>(v9869)
  t819 = extract<39:32>(v9869)
  t820 = extract<31:0>(v9909)
  t821 = (v10013 - v9689)
  t822 = -(zext<?>(v10079))
  t823 = (v10085 + 0x1b0085d)
  t824 = extract<63:56>(v10256)
  t825 = extract<55:48>(v10256)
  t826 = extract<47:40>(v10256)
  t827 = extract<39:32>(v10256)
  t828 = extract<31:24>(v10256)
  t829 = extract<23:16>(v10256)
  t830 = extract<15:8>(v10256)
  t831 = extract<63:56>(v9585)
  t832 = extract<55:48>(v9585)
  t833 = extract<47:40>(v9585)
  t834 = extract<39:32>(v9585)
  t835 = extract<31:24>(v9585)
  t836 = extract<23:16>(v9585)
  t837 = extract<15:8>(v9585)
  t838 = extract<63:56>(v10280)
  t839 = extract<55:48>(v10280)
  t840 = extract<47:40>(v10280)
  t841 = extract<39:32>(v10280)
  t842 = extract<31:24>(v10280)
  t843 = extract<23:16>(v10280)
  t844 = extract<15:8>(v10280)
  t845 = extract<63:56>(v9987)
  t846 = extract<55:48>(v9987)
  t847 = extract<47:40>(v9987)
  t848 = extract<39:32>(v9987)
  t849 = extract<31:24>(v9987)
  t850 = extract<23:16>(v9987)
  t851 = extract<15:8>(v9987)
  t852 = extract<63:56>(v10214)
  t853 = extract<55:48>(v10214)
  t854 = extract<47:40>(v10214)
  t855 = extract<39:32>(v10214)
  t856 = extract<31:24>(v10214)
  t857 = extract<23:16>(v10214)
  t858 = extract<15:8>(v10214)
  t859 = extract<63:56>(v10162)
  t860 = extract<55:48>(v10162)
  t861 = extract<47:40>(v10162)
  t862 = extract<39:32>(v10162)
  t863 = extract<31:24>(v10162)
  t864 = extract<23:16>(v10162)
  t865 = extract<15:8>(v10162)
  t866 = ((((v10252 == 0) ? 0x1 : 0x0) | ((v7172 == 1) ? 0x1 : 0x0)) & (v9602 | ((v7172 == 1) ? 0x1 : 0x0)))
  t867 = zext<?>(v10342)
  t868 = extract<63:56>(v10357)
  t869 = extract<55:48>(v10357)
  t870 = extract<47:40>(v10357)
  t871 = extract<39:32>(v10357)
  t872 = extract<31:24>(v10357)
  t873 = extract<23:16>(v10357)
  t874 = extract<15:8>(v10357)
  t875 = extract<63:56>(v10224)
  t876 = extract<55:48>(v10224)
  t877 = extract<47:40>(v10224)
  t878 = extract<39:32>(v10224)
  t879 = extract<31:24>(v10224)
  t880 = extract<23:16>(v10224)
  t881 = extract<15:8>(v10224)
  t882 = extract<63:56>(v10398)
  t883 = extract<55:48>(v10398)
  t884 = extract<47:40>(v10398)
  t885 = extract<39:32>(v10398)
  t886 = extract<31:24>(v10398)
  t887 = extract<23:16>(v10398)
  t888 = extract<15:8>(v10398)
  t889 = extract<63:56>(v10453)
  t890 = extract<55:48>(v10453)
  t891 = extract<47:40>(v10453)
  t892 = extract<39:32>(v10453)
  t893 = extract<31:24>(v10453)
  t894 = extract<23:16>(v10453)
  t895 = extract<15:8>(v10453)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ea8c23: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806a4206: mov rbp, rsp
    rbp = v2783;

    // 0x1806a4210: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1806a425a: mov r13, rdx
    r13 = v2866;

    // 0x1806a4261: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1806a4276: mov rdx, rdi
    rdx = v2805;

    // 0x1806a4279: setb bl
    rbx = t1;

    // 0x1806a427f: or bl, al
    rbx = t1;

    // 0x1806a4281: mov r15, rax
    r15 = v2847;

    // 0x1806a4293: mov rsi, r10
    rsi = v2923;

    // 0x1806a4299: mov rdi, rsi
    rdi = v2927;

    // 0x1806a42b3: add r8, r11
    r8 = v2959;

    // 0x1806a42ed: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1806a42f9: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1806a430b: add rdi, r11
    rdi = v3040;

    // 0x1806a4332: imul r11, r13
    r11 = v3094;

    // 0x1806a4336: mov r9, rax
    r9 = v3027;

    // 0x1806a4339: sub r9, r10
    r9 = t2;

    // 0x1806a433c: sub r9, r11
    r9 = t3;

    // 0x1806a4343: add r9, r11
    r9 = v3102;

    // 0x1806a4358: mov rdx, rax
    rdx = v3153;

    // 0x1806a4369: mov rbx, rsi
    rbx = v3021;

    // 0x1806a436c: xor rbx, r11
    rbx = t4;

    // 0x1806a436f: imul rbx, r11
    rbx = t5;

    // 0x1806a4373: mov rcx, rbx
    rcx = v3179;

    // 0x1806a4376: shr rcx, 0x3c
    rcx = t6;

    // 0x1806a437a: mov r10, rbx
    r10 = v3179;

    // 0x1806a437d: shr r10, 0x20
    r10 = t7;

    // 0x1806a4381: shr r10, cl
    r10 = t8;

    // 0x1806a4384: xor r10, rbx
    r10 = t9;

    // 0x1806a4387: imul r10, r11
    r10 = t10;

    // 0x1806a4395: mov r15, rsi
    r15 = v3021;

    // 0x1806a4398: xor r15, rbx
    r15 = t11;

    // 0x1806a439b: imul r15, rbx
    r15 = t12;

    // 0x1806a439f: mov rcx, r15
    rcx = v3230;

    // 0x1806a43a2: shr rcx, 0x3c
    rcx = t13;

    // 0x1806a43a6: mov r11, r15
    r11 = v3230;

    // 0x1806a43a9: shr r11, 0x20
    r11 = t14;

    // 0x1806a43ad: shr r11, cl
    r11 = t15;

    // 0x1806a43b0: xor r11, r15
    r11 = t16;

    // 0x1806a43b3: imul r11, rbx
    r11 = t17;

    // 0x1806a43b7: xor r10, r11
    r10 = t18;

    // 0x1806a43ba: mov rax, r12
    rax = v2673;

    // 0x1806a43c7: mov r13, rsi
    r13 = v3021;

    // 0x1806a43ca: xor r13, r12
    r13 = t19;

    // 0x1806a43cd: imul r13, r12
    r13 = t20;

    // 0x1806a43d1: mov rcx, r13
    rcx = v3290;

    // 0x1806a43d4: shr rcx, 0x3c
    rcx = t21;

    // 0x1806a43d8: mov r15, r13
    r15 = v3290;

    // 0x1806a43db: shr r15, 0x20
    r15 = t22;

    // 0x1806a43df: shr r15, cl
    r15 = t23;

    // 0x1806a43ec: add rbx, r10
    rbx = t24;

    // 0x1806a43ef: xor r15, r13
    r15 = t25;

    // 0x1806a43f2: imul r15, r12
    r15 = t26;

    // 0x1806a43f6: xor r15, r11
    r15 = t27;

    // 0x1806a4403: mov r12, rsi
    r12 = v3021;

    // 0x1806a4406: xor r12, r10
    r12 = t28;

    // 0x1806a4409: imul r12, r10
    r12 = t29;

    // 0x1806a440d: mov rcx, r12
    rcx = v3358;

    // 0x1806a4410: shr rcx, 0x3c
    rcx = t30;

    // 0x1806a4414: mov r13, r12
    r13 = v3358;

    // 0x1806a4417: shr r13, 0x20
    r13 = t31;

    // 0x1806a441b: shr r13, cl
    r13 = t32;

    // 0x1806a4428: xor rcx, r15
    rcx = t33;

    // 0x1806a442b: xor r13, r12
    r13 = t34;

    // 0x1806a442e: imul r13, r10
    r13 = t35;

    // 0x1806a4432: xor r13, r11
    r13 = t36;

    // 0x1806a443f: xor r12, r13
    r12 = t37;

    // 0x1806a4457: or r12, rcx
    r12 = t38;

    // 0x1806a445a: sete r15b
    r15 = t39;

    // 0x1806a4468: xor rsi, r12
    rsi = t40;

    // 0x1806a446b: imul rsi, r12
    rsi = t41;

    // 0x1806a446f: mov rcx, rsi
    rcx = v3470;

    // 0x1806a4472: shr rcx, 0x3c
    rcx = t42;

    // 0x1806a4476: mov r13, rsi
    r13 = v3470;

    // 0x1806a4479: shr r13, 0x20
    r13 = t43;

    // 0x1806a447d: shr r13, cl
    r13 = t44;

    // 0x1806a4480: xor r13, rsi
    r13 = t45;

    // 0x1806a4483: imul r13, r12
    r13 = t46;

    // 0x1806a4487: xor r13, r11
    r13 = t47;

    // 0x1806a4499: sete dl
    rdx = t48;

    // 0x1806a449c: mov r12, qword ptr [rax + 0x170]
    r12 = v2411;

    // 0x1806a44ad: mov r13, r12
    r13 = v3536;

    // 0x1806a44b0: xor r13, rsi
    r13 = v3538;

    // 0x1806a44b7: mov rcx, r13
    rcx = v3549;

    // 0x1806a44be: mov r11, r13
    r11 = v3549;

    // 0x1806a44cf: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1806a44d6: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x1806a44de: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x1806a44e6: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x1806a44f1: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x1806a44fc: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x1806a450a: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1806a4526: and edx, r15d
    rdx = t49;

    // 0x1806a453e: mov r14, r12
    r14 = v3536;

    // 0x1806a4541: xor r14, r8
    r14 = v3723;

    // 0x1806a4548: mov rcx, r14
    rcx = v3734;

    // 0x1806a454f: mov rsi, r14
    rsi = v3734;

    // 0x1806a456d: mov r14, r12
    r14 = v3536;

    // 0x1806a4570: xor r14, r8
    r14 = v3781;

    // 0x1806a4577: mov rcx, r14
    rcx = v3792;

    // 0x1806a457e: mov r15, r14
    r15 = v3792;

    // 0x1806a4595: mov rcx, rax
    rcx = v3823;

    // 0x1806a45ba: imul rbx, rdx
    rbx = t50;

    // 0x1806a45be: mov rax, qword ptr [rbp - 0x30]
    rax = v2893;

    // 0x1806a45c2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2866;

    // 0x1806a45d6: sub r14, rbx
    r14 = t51;

    // 0x1806a45d9: imul r14, rax
    r14 = v3909;

    // 0x1806a45ee: mov r15, r12
    r15 = v3536;

    // 0x1806a45f8: xor r15, r11
    r15 = v3930;

    // 0x1806a45ff: mov rcx, r15
    rcx = v3952;

    // 0x1806a4606: mov r13, r15
    r13 = v3952;

    // 0x1806a462d: mov rcx, rdx
    rcx = v3887;

    // 0x1806a4654: mov r10, rax
    r10 = v4051;

    // 0x1806a4665: mov rdi, r12
    rdi = v3536;

    // 0x1806a4668: xor rdi, rdx
    rdi = v4071;

    // 0x1806a466f: mov rcx, rdi
    rcx = v4082;

    // 0x1806a4676: mov rax, rdi
    rax = v4082;

    // 0x1806a4691: add r14, rbx
    r14 = t52;

    // 0x1806a4694: mov rcx, rax
    rcx = v4122;

    // 0x1806a4697: sub rcx, r14
    rcx = t53;

    // 0x1806a46a4: add r8, rcx
    r8 = t54;

    // 0x1806a46b1: mov rdi, r9
    rdi = v3996;

    // 0x1806a46b4: xor rdi, rdx
    rdi = v4168;

    // 0x1806a46bb: mov rcx, rdi
    rcx = v4179;

    // 0x1806a46c2: mov rsi, rdi
    rsi = v4179;

    // 0x1806a46c9: shr rsi, cl
    rsi = v4194;

    // 0x1806a46d0: add r8, r14
    r8 = v4140;

    // 0x1806a46e4: mov r10, r9
    r10 = v3996;

    // 0x1806a46e7: xor r10, rdi
    r10 = v4231;

    // 0x1806a46ee: mov rcx, r10
    rcx = v4242;

    // 0x1806a46f5: mov rdx, r10
    rdx = v4242;

    // 0x1806a4713: mov r10, r9
    r10 = v3996;

    // 0x1806a4716: xor r10, rdi
    r10 = v4289;

    // 0x1806a471d: mov rcx, r10
    rcx = v4300;

    // 0x1806a4724: mov r11, r10
    r11 = v4300;

    // 0x1806a4752: mov rax, qword ptr [rbp - 0x30]
    rax = v2893;

    // 0x1806a4760: mov r12, rax
    r12 = v4365;

    // 0x1806a4763: mov rax, qword ptr [rbp - 0x18]
    rax = v2847;

    // 0x1806a4774: sub r10, r8
    r10 = t55;

    // 0x1806a479b: mov r11, r9
    r11 = v3996;

    // 0x1806a47a5: xor r11, rdi
    r11 = v4440;

    // 0x1806a47ac: mov rcx, r11
    rcx = v4462;

    // 0x1806a47b3: mov r14, r11
    r14 = v4462;

    // 0x1806a47e9: mov rbx, rcx
    rbx = v4542;

    // 0x1806a47fa: mov rdi, r9
    rdi = v3996;

    // 0x1806a47fd: xor rdi, rax
    rdi = v4562;

    // 0x1806a4804: mov rcx, rdi
    rcx = v4573;

    // 0x1806a480b: mov rsi, rdi
    rsi = v4573;

    // 0x1806a481f: sub rsi, r8
    rsi = t56;

    // 0x1806a4822: sub rsi, r10
    rsi = v4620;

    // 0x1806a482f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3602;

    // 0x1806a4833: mov r11, r9
    r11 = v4638;

    // 0x1806a4836: xor r11, rax
    r11 = t57;

    // 0x1806a4839: imul r11, rax
    r11 = t58;

    // 0x1806a483d: mov rcx, r11
    rcx = v4649;

    // 0x1806a4840: shr rcx, 0x3c
    rcx = t59;

    // 0x1806a4844: mov rdx, r11
    rdx = v4649;

    // 0x1806a4847: shr rdx, 0x20
    rdx = t60;

    // 0x1806a484b: shr rdx, cl
    rdx = t61;

    // 0x1806a4858: add rdi, rsi
    rdi = t62;

    // 0x1806a485b: xor rdx, r11
    rdx = t63;

    // 0x1806a485e: imul rdx, rax
    rdx = t64;

    // 0x1806a486c: mov rsi, r9
    rsi = v4638;

    // 0x1806a486f: xor rsi, rax
    rsi = t65;

    // 0x1806a4872: imul rsi, rax
    rsi = t66;

    // 0x1806a4876: mov rcx, rsi
    rcx = v4710;

    // 0x1806a4879: shr rcx, 0x3c
    rcx = t67;

    // 0x1806a487d: mov r14, rsi
    r14 = v4710;

    // 0x1806a4880: shr r14, 0x20
    r14 = t68;

    // 0x1806a4884: shr r14, cl
    r14 = t69;

    // 0x1806a4887: xor r14, rsi
    r14 = t70;

    // 0x1806a488a: imul r14, rax
    r14 = t71;

    // 0x1806a488e: xor rdx, r14
    rdx = t72;

    // 0x1806a489b: mov rsi, r9
    rsi = v4638;

    // 0x1806a489e: xor rsi, rax
    rsi = t73;

    // 0x1806a48a1: imul rsi, rax
    rsi = t74;

    // 0x1806a48a5: mov rcx, rsi
    rcx = v4768;

    // 0x1806a48a8: shr rcx, 0x3c
    rcx = t75;

    // 0x1806a48ac: mov r11, rsi
    r11 = v4768;

    // 0x1806a48af: shr r11, 0x20
    r11 = t76;

    // 0x1806a48b3: shr r11, cl
    r11 = t77;

    // 0x1806a48c0: xor rcx, rdx
    rcx = t78;

    // 0x1806a48c3: xor r11, rsi
    r11 = t79;

    // 0x1806a48c6: imul r11, rax
    r11 = t80;

    // 0x1806a48ca: xor r11, r14
    r11 = t81;

    // 0x1806a48d7: xor rax, r11
    rax = t82;

    // 0x1806a48da: or rax, rcx
    rax = t83;

    // 0x1806a48e7: mov rsi, r9
    rsi = v4638;

    // 0x1806a48ea: xor rsi, rdx
    rsi = t84;

    // 0x1806a48ed: imul rsi, rdx
    rsi = t85;

    // 0x1806a48f1: mov rcx, rsi
    rcx = v4851;

    // 0x1806a48f4: shr rcx, 0x3c
    rcx = t86;

    // 0x1806a48f8: mov r11, rsi
    r11 = v4851;

    // 0x1806a48fb: shr r11, 0x20
    r11 = t87;

    // 0x1806a48ff: shr r11, cl
    r11 = t88;

    // 0x1806a4902: xor r11, rsi
    r11 = t89;

    // 0x1806a4905: imul r11, rdx
    r11 = t90;

    // 0x1806a4909: xor r11, r14
    r11 = t91;

    // 0x1806a4916: xor rcx, r11
    rcx = t92;

    // 0x1806a491d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3153;

    // 0x1806a492a: add r11, r8
    r11 = v4212;

    // 0x1806a4937: sub r13, r11
    r13 = t93;

    // 0x1806a4944: or rcx, rax
    rcx = t94;

    // 0x1806a4947: sete r15b
    r15 = t95;

    // 0x1806a4955: mov rax, r9
    rax = v4638;

    // 0x1806a4958: xor rax, rdx
    rax = t96;

    // 0x1806a495b: imul rax, rdx
    rax = t97;

    // 0x1806a495f: mov rcx, rax
    rcx = v4975;

    // 0x1806a4962: shr rcx, 0x3c
    rcx = t98;

    // 0x1806a4966: mov r12, rax
    r12 = v4975;

    // 0x1806a4969: shr r12, 0x20
    r12 = t99;

    // 0x1806a496d: shr r12, cl
    r12 = t100;

    // 0x1806a4973: xor r12, rax
    r12 = t101;

    // 0x1806a4976: imul r12, rdx
    r12 = t102;

    // 0x1806a497a: xor r12, r14
    r12 = t103;

    // 0x1806a497d: sub r12, r8
    r12 = t104;

    // 0x1806a4980: sub r12, r10
    r12 = v5029;

    // 0x1806a4983: sub r12, rdi
    r12 = v5037;

    // 0x1806a4986: sub r12, r13
    r12 = v5045;

    // 0x1806a4993: add rax, r12
    rax = t105;

    // 0x1806a4996: add r11, qword ptr [rbp - 0x60]
    r11 = t106;

    // 0x1806a499a: add r11, r13
    r11 = v5071;

    // 0x1806a49a7: add rcx, r11
    rcx = t107;

    // 0x1806a49ae: add rcx, rax
    rcx = v5089;

    // 0x1806a49b5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4027;

    // 0x1806a49bd: mov r8, r9
    r8 = v4638;

    // 0x1806a49c0: mov rcx, r9
    rcx = v4638;

    // 0x1806a49c3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3983;

    // 0x1806a49c7: sub rcx, rsi
    rcx = v5131;

    // 0x1806a49e1: or r15, rbx
    r15 = v4942;

    // 0x1806a49e9: mov rax, r15
    rax = v5165;

    // 0x1806a49ec: or rax, qword ptr [rbp - 0x48]
    rax = v4403;

    // 0x1806a49f4: or r9, rax
    r9 = v5188;

    // 0x1806a49f7: mov r14, qword ptr [rbp - 0x68]
    r14 = v4542;

    // 0x1806a49fb: or r9, r14
    r9 = v5204;

    // 0x1806a4a02: add r9, rsi
    r9 = v5133;

    // 0x1806a4a0f: and rcx, r8
    rcx = t108;

    // 0x1806a4a1d: lea rcx, [rdx + rcx*2]
    rcx = t109;

    // 0x1806a4a21: mov rdi, r8
    rdi = v5129;

    // 0x1806a4a24: mov r10, r8
    r10 = v5129;

    // 0x1806a4a27: sub rdi, rcx
    rdi = t110;

    // 0x1806a4a34: add rdx, rdi
    rdx = t111;

    // 0x1806a4a41: add rcx, rdi
    rcx = t112;

    // 0x1806a4a44: mov rbx, rcx
    rbx = v5280;

    // 0x1806a4a51: or rcx, rdi
    rcx = t113;

    // 0x1806a4a54: mov r11, rdx
    r11 = v5270;

    // 0x1806a4a57: sub rdx, rcx
    rdx = t114;

    // 0x1806a4a64: and r10, rcx
    r10 = t115;

    // 0x1806a4a67: and rbx, rcx
    rbx = t116;

    // 0x1806a4a6a: and r11, rcx
    r11 = t117;

    // 0x1806a4a73: setb r12b
    r12 = t118;

    // 0x1806a4a77: and rdx, rcx
    rdx = t119;

    // 0x1806a4a7d: sbb r12d, 0
    r12 = t120;

    // 0x1806a4a81: shl r12, 0x25
    r12 = t121;

    // 0x1806a4a85: or r12, rdx
    r12 = t122;

    // 0x1806a4a88: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3889;

    // 0x1806a4a8c: mov rdx, rsi
    rdx = v5387;

    // 0x1806a4a8f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3694;

    // 0x1806a4a93: or rdx, rdi
    rdx = t123;

    // 0x1806a4a96: mov r13, qword ptr [rbp - 0x10]
    r13 = v4051;

    // 0x1806a4a9a: or rdx, r13
    rdx = v5393;

    // 0x1806a4a9d: or rdx, rax
    rdx = v5402;

    // 0x1806a4aa0: or rdx, r14
    rdx = v5409;

    // 0x1806a4aa3: mov rax, qword ptr [rbp - 0x40]
    rax = v3615;

    // 0x1806a4aa7: sub rax, r12
    rax = t124;

    // 0x1806a4aaa: imul rax, rdx
    rax = t125;

    // 0x1806a4aae: add rax, r12
    rax = t126;

    // 0x1806a4abf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2893;

    // 0x1806a4ac6: mov rax, qword ptr [rbp - 0xa0]
    rax = v3641;

    // 0x1806a4acd: sub rax, rdx
    rax = t127;

    // 0x1806a4ada: add r11, rax
    r11 = t128;

    // 0x1806a4add: or r14, qword ptr [rbp - 0x48]
    r14 = v4403;

    // 0x1806a4ae1: mov r8, r14
    r8 = v5487;

    // 0x1806a4ae4: mov rax, rsi
    rax = v5387;

    // 0x1806a4ae7: or rax, r13
    rax = v5496;

    // 0x1806a4aee: or rax, rdi
    rax = t129;

    // 0x1806a4af1: mov rdi, rax
    rdi = v5516;

    // 0x1806a4af4: imul rdi, r11
    rdi = t130;

    // 0x1806a4b05: mov r14, rcx
    r14 = v5458;

    // 0x1806a4b0b: sub r12, rdi
    r12 = t131;

    // 0x1806a4b18: add r13, r12
    r13 = t132;

    // 0x1806a4b1b: sub r11, rdi
    r11 = t133;

    // 0x1806a4b1e: add rdi, rdx
    rdi = t134;

    // 0x1806a4b25: sub r11, r13
    r11 = v5566;

    // 0x1806a4b28: add rdi, r13
    rdi = v5574;

    // 0x1806a4b35: add rdx, rdi
    rdx = t135;

    // 0x1806a4b3c: add rdx, r11
    rdx = v5604;

    // 0x1806a4b3f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3602;

    // 0x1806a4b43: mov r11, r12
    r11 = v5624;

    // 0x1806a4b46: mov rdi, r12
    rdi = v5624;

    // 0x1806a4b53: add r12, rcx
    r12 = t136;

    // 0x1806a4b60: and r12, rcx
    r12 = t137;

    // 0x1806a4b66: mov r13, r14
    r13 = v5538;

    // 0x1806a4b6f: shr r11, 0x25
    r11 = t138;

    // 0x1806a4b73: shr rdi, 0x24
    rdi = t139;

    // 0x1806a4b77: and edi, 0x36010bb
    rdi = t140;

    // 0x1806a4b80: adc r11d, 0
    r11 = t141;

    // 0x1806a4b87: sbb r11d, edi
    r11 = t142;

    // 0x1806a4b8a: add r11d, 0x1b0085d
    r11 = t143;

    // 0x1806a4b91: shl r11, 0x25
    r11 = t144;

    // 0x1806a4b95: or r11, rbx
    r11 = t145;

    // 0x1806a4b98: shr r11, cl
    r11 = t146;

    // 0x1806a4b9b: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3654;

    // 0x1806a4ba2: sub r10, r11
    r10 = t147;

    // 0x1806a4ba5: imul rax, r10
    rax = t148;

    // 0x1806a4ba9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3027;

    // 0x1806a4bb0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3667;

    // 0x1806a4bb7: sub rdi, rcx
    rdi = t149;

    // 0x1806a4bbe: add rdi, rcx
    rdi = v5768;

    // 0x1806a4bc1: mov rbx, rdi
    rbx = v5784;

    // 0x1806a4bc4: sub rcx, r11
    rcx = t150;

    // 0x1806a4bc7: lea rdi, [rax + r11]
    rdi = t151;

    // 0x1806a4bcb: sub rcx, rax
    rcx = t152;

    // 0x1806a4bce: sub r10, rax
    r10 = t153;

    // 0x1806a4bd5: add rdi, rcx
    rdi = v5802;

    // 0x1806a4bd8: sub r10, rcx
    r10 = v5812;

    // 0x1806a4bdf: add r10, rdi
    r10 = v5824;

    // 0x1806a4be2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3536;

    // 0x1806a4be9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3996;

    // 0x1806a4bf0: sub rdi, rsi
    rdi = v5852;

    // 0x1806a4bf6: mov r14, qword ptr [rbp - 0x28]
    r14 = v5234;

    // 0x1806a4bfd: mov rax, qword ptr [rbp - 0x18]
    rax = v4518;

    // 0x1806a4c08: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3277;

    // 0x1806a4c0f: mov r11, qword ptr [rbp - 0x20]
    r11 = v5101;

    // 0x1806a4c1c: mov rax, qword ptr [rbp - 0x40]
    rax = v5437;

    // 0x1806a4c3a: setne al
    rax = t154;

    // 0x1806a4c3d: or al, cl
    rax = t154;

    // 0x1806a4c3f: and al, r14b
    rax = t154;

    // 0x1806a4c45: or rax, r15
    rax = v5972;

    // 0x1806a4c4c: add rax, rsi
    rax = v5854;

    // 0x1806a4c97: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3628;

    // 0x1806a4c9e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3589;

    // 0x1806a4cb2: add rcx, rax
    rcx = v6073;

    // 0x1806a4cc7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3694;

    // 0x1806a4ccb: imul rax, rdx
    rax = t155;

    // 0x1806a4cd9: imul rcx, rdx
    rcx = t156;

    // 0x1806a4ce7: add rdx, rcx
    rdx = t157;

    // 0x1806a4cea: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6116;

    // 0x1806a4cef: sub rcx, rdx
    rcx = t158;

    // 0x1806a4cfc: add rdi, rcx
    rdi = t159;

    // 0x1806a4d03: sub rcx, rdi
    rcx = v6128;

    // 0x1806a4d10: add r8, rcx
    r8 = t160;

    // 0x1806a4d17: add rax, r9
    rax = t161;

    // 0x1806a4d1a: add rax, rdx
    rax = t162;

    // 0x1806a4d1d: add rax, rdi
    rax = v6180;

    // 0x1806a4d20: add rax, r8
    rax = v6188;

    // 0x1806a4d2d: add rcx, rax
    rcx = t163;

    // 0x1806a4d30: add rcx, r11
    rcx = t164;

    // 0x1806a4d3a: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6026;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v6081;

    // 0x180390c4e: mov rsp, r12
    rsp = v5884;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;

    // 0x180390c85: mov r12, rsp
    r12 = v7043;

    // 0x180189b67: mov rax, qword ptr [r12]
    rax = v5886;

    // 0x180189b75: add rcx, rax
    rcx = t176;

    // 0x180189b86: add rdx, rax
    rdx = t177;

    // 0x180189b91: add rcx, qword ptr [r12 + 0x50]
    rcx = t178;

    // 0x180189ba0: add rax, rcx
    rax = t179;

    // 0x1806a4206: mov rbp, rsp
    rbp = v7135;

    // 0x1806a4210: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v7096;

    // 0x1806a4222: xor r8, rdi
    r8 = t180;

    // 0x1806a4245: seta al
    rax = t181;

    // 0x1806a4257: seta dl
    rdx = t182;

    // 0x1806a425a: mov r13, rdx
    r13 = v7218;

    // 0x1806a4276: mov rdx, rdi
    rdx = v7157;

    // 0x1806a4279: setb bl
    rbx = t183;

    // 0x1806a427f: or bl, al
    rbx = t184;

    // 0x1806a4281: mov r15, rax
    r15 = v7199;

    // 0x1806a4288: movzx r9d, bl
    r9 = t185;

    // 0x1806a4293: mov rsi, r10
    rsi = v7277;

    // 0x1806a4299: mov rdi, rsi
    rdi = v7281;

    // 0x1806a429c: sub rdi, r8
    rdi = t186;

    // 0x1806a42a9: add r11, rdi
    r11 = t187;

    // 0x1806a42ac: imul r11, r9
    r11 = t188;

    // 0x1806a42b0: add r8, rcx
    r8 = t189;

    // 0x1806a42b3: add r8, r11
    r8 = t190;

    // 0x1806a42c0: xor rdi, rdx
    rdi = t191;

    // 0x1806a42cd: add r14, rdi
    r14 = t192;

    // 0x1806a42da: xor rdi, rdx
    rdi = t193;

    // 0x1806a42dd: sub rsi, rdi
    rsi = t194;

    // 0x1806a42ea: add r11, rsi
    r11 = t195;

    // 0x1806a42ed: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1806a42f5: imul r11, r9
    r11 = t196;

    // 0x1806a42f9: mov rax, qword ptr [r12 + 0x120]
    rax = v5792;

    // 0x1806a4308: add rdi, rcx
    rdi = t197;

    // 0x1806a430b: add rdi, r11
    rdi = t198;

    // 0x1806a4318: xor r9, rdx
    r9 = t199;

    // 0x1806a4322: add rcx, r9
    rcx = t200;

    // 0x1806a432f: add r11, rcx
    r11 = t201;

    // 0x1806a4332: imul r11, r13
    r11 = t202;

    // 0x1806a4336: mov r9, rax
    r9 = v7381;

    // 0x1806a4339: sub r9, r10
    r9 = t203;

    // 0x1806a433c: sub r9, r11
    r9 = t204;

    // 0x1806a433f: imul r9, r15
    r9 = t205;

    // 0x1806a4343: add r9, r11
    r9 = t206;

    // 0x1806a4355: seta al
    rax = t207;

    // 0x1806a4358: mov rdx, rax
    rdx = v7507;

    // 0x1806a4369: mov rbx, rsi
    rbx = v7375;

    // 0x1806a436c: xor rbx, r11
    rbx = t208;

    // 0x1806a436f: imul rbx, r11
    rbx = t209;

    // 0x1806a4373: mov rcx, rbx
    rcx = v7533;

    // 0x1806a4376: shr rcx, 0x3c
    rcx = t210;

    // 0x1806a437a: mov r10, rbx
    r10 = v7533;

    // 0x1806a437d: shr r10, 0x20
    r10 = t211;

    // 0x1806a4381: shr r10, cl
    r10 = t212;

    // 0x1806a4384: xor r10, rbx
    r10 = t213;

    // 0x1806a4387: imul r10, r11
    r10 = t214;

    // 0x1806a4395: mov r15, rsi
    r15 = v7375;

    // 0x1806a4398: xor r15, rbx
    r15 = t215;

    // 0x1806a439b: imul r15, rbx
    r15 = t216;

    // 0x1806a439f: mov rcx, r15
    rcx = v7584;

    // 0x1806a43a2: shr rcx, 0x3c
    rcx = t217;

    // 0x1806a43a6: mov r11, r15
    r11 = v7584;

    // 0x1806a43a9: shr r11, 0x20
    r11 = t218;

    // 0x1806a43ad: shr r11, cl
    r11 = t219;

    // 0x1806a43b0: xor r11, r15
    r11 = t220;

    // 0x1806a43b3: imul r11, rbx
    r11 = t221;

    // 0x1806a43b7: xor r10, r11
    r10 = t222;

    // 0x1806a43ba: mov rax, r12
    rax = v7052;

    // 0x1806a43c7: mov r13, rsi
    r13 = v7375;

    // 0x1806a43ca: xor r13, r12
    r13 = t223;

    // 0x1806a43cd: imul r13, r12
    r13 = t224;

    // 0x1806a43d1: mov rcx, r13
    rcx = v7644;

    // 0x1806a43d4: shr rcx, 0x3c
    rcx = t225;

    // 0x1806a43d8: mov r15, r13
    r15 = v7644;

    // 0x1806a43db: shr r15, 0x20
    r15 = t226;

    // 0x1806a43df: shr r15, cl
    r15 = t227;

    // 0x1806a43ec: add rbx, r10
    rbx = t228;

    // 0x1806a43ef: xor r15, r13
    r15 = t229;

    // 0x1806a43f2: imul r15, r12
    r15 = t230;

    // 0x1806a43f6: xor r15, r11
    r15 = t231;

    // 0x1806a4403: mov r12, rsi
    r12 = v7375;

    // 0x1806a4406: xor r12, r10
    r12 = t232;

    // 0x1806a4409: imul r12, r10
    r12 = t233;

    // 0x1806a440d: mov rcx, r12
    rcx = v7712;

    // 0x1806a4410: shr rcx, 0x3c
    rcx = t234;

    // 0x1806a4414: mov r13, r12
    r13 = v7712;

    // 0x1806a4417: shr r13, 0x20
    r13 = t235;

    // 0x1806a441b: shr r13, cl
    r13 = t236;

    // 0x1806a4428: xor rcx, r15
    rcx = t237;

    // 0x1806a442b: xor r13, r12
    r13 = t238;

    // 0x1806a442e: imul r13, r10
    r13 = t239;

    // 0x1806a4432: xor r13, r11
    r13 = t240;

    // 0x1806a443f: xor r12, r13
    r12 = t241;

    // 0x1806a4442: lea r10, [r9 + rbp]
    r10 = t242;

    // 0x1806a4446: add r10, -0xe0
    r10 = t243;

    // 0x1806a444d: neg r9
    r9 = t244;

    // 0x1806a4450: imul r9, rdx
    r9 = t245;

    // 0x1806a4457: or r12, rcx
    r12 = t246;

    // 0x1806a445a: sete r15b
    r15 = t247;

    // 0x1806a4468: xor rsi, r12
    rsi = t248;

    // 0x1806a446b: imul rsi, r12
    rsi = t249;

    // 0x1806a446f: mov rcx, rsi
    rcx = v7824;

    // 0x1806a4472: shr rcx, 0x3c
    rcx = t250;

    // 0x1806a4476: mov r13, rsi
    r13 = v7824;

    // 0x1806a4479: shr r13, 0x20
    r13 = t251;

    // 0x1806a447d: shr r13, cl
    r13 = t252;

    // 0x1806a4480: xor r13, rsi
    r13 = t253;

    // 0x1806a4483: imul r13, r12
    r13 = t254;

    // 0x1806a4487: xor r13, r11
    r13 = t255;

    // 0x1806a4499: sete dl
    rdx = t256;

    // 0x1806a44ad: mov r13, r12
    r13 = v7890;

    // 0x1806a44b0: xor r13, rsi
    r13 = v7892;

    // 0x1806a44b7: mov rcx, r13
    rcx = v7903;

    // 0x1806a44be: mov r11, r13
    r11 = v7903;

    // 0x1806a44cf: mov rcx, qword ptr [rax]
    rcx = v7075;

    // 0x1806a44de: mov rcx, qword ptr [rax + 0x38]
    rcx = v5910;

    // 0x1806a44f1: mov rcx, qword ptr [rax + 0x78]
    rcx = v5616;

    // 0x1806a44fc: mov rcx, qword ptr [rax + 0x80]
    rcx = v5844;

    // 0x1806a4526: and edx, r15d
    rdx = t257;

    // 0x1806a453e: mov r14, r12
    r14 = v7890;

    // 0x1806a4541: xor r14, r8
    r14 = v8077;

    // 0x1806a4548: mov rcx, r14
    rcx = v8088;

    // 0x1806a454f: mov rsi, r14
    rsi = v8088;

    // 0x1806a456d: mov r14, r12
    r14 = v7890;

    // 0x1806a4570: xor r14, r8
    r14 = v8135;

    // 0x1806a4577: mov rcx, r14
    rcx = v8146;

    // 0x1806a457e: mov r15, r14
    r15 = v8146;

    // 0x1806a4595: mov rcx, rax
    rcx = v8177;

    // 0x1806a45ba: imul rbx, rdx
    rbx = t258;

    // 0x1806a45be: mov rax, qword ptr [rbp - 0x30]
    rax = v7245;

    // 0x1806a45c2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7218;

    // 0x1806a45c6: and eax, edx
    rax = t259;

    // 0x1806a45d6: sub r14, rbx
    r14 = t260;

    // 0x1806a45d9: imul r14, rax
    r14 = t261;

    // 0x1806a45ee: mov r15, r12
    r15 = v7890;

    // 0x1806a45f8: xor r15, r11
    r15 = v8285;

    // 0x1806a45ff: mov rcx, r15
    rcx = v8307;

    // 0x1806a4606: mov r13, r15
    r13 = v8307;

    // 0x1806a461a: mov rax, qword ptr [rcx + rdi]
    rax = v7340;

    // 0x1806a4622: mov r9, qword ptr [r9 + r10]
    r9 = v7340;

    // 0x1806a462d: mov rcx, rdx
    rcx = v8241;

    // 0x1806a4654: mov r10, rax
    r10 = v8406;

    // 0x1806a4665: mov rdi, r12
    rdi = v7890;

    // 0x1806a4668: xor rdi, rdx
    rdi = v8426;

    // 0x1806a466f: mov rcx, rdi
    rcx = v8437;

    // 0x1806a4676: mov rax, rdi
    rax = v8437;

    // 0x1806a4691: add r14, rbx
    r14 = t262;

    // 0x1806a4694: mov rcx, rax
    rcx = v8477;

    // 0x1806a4697: sub rcx, r14
    rcx = t263;

    // 0x1806a46a4: add r8, rcx
    r8 = t264;

    // 0x1806a46b1: mov rdi, r9
    rdi = v8351;

    // 0x1806a46b4: xor rdi, rdx
    rdi = t265;

    // 0x1806a46b7: imul rdi, rdx
    rdi = t266;

    // 0x1806a46bb: mov rcx, rdi
    rcx = v8534;

    // 0x1806a46be: shr rcx, 0x3c
    rcx = t267;

    // 0x1806a46c2: mov rsi, rdi
    rsi = v8534;

    // 0x1806a46c5: shr rsi, 0x20
    rsi = t268;

    // 0x1806a46c9: shr rsi, cl
    rsi = t269;

    // 0x1806a46d0: add r8, r14
    r8 = v8495;

    // 0x1806a46d3: xor rsi, rdi
    rsi = t270;

    // 0x1806a46d6: imul rsi, rdx
    rsi = t271;

    // 0x1806a46e4: mov r10, r9
    r10 = v8351;

    // 0x1806a46e7: xor r10, rdi
    r10 = t272;

    // 0x1806a46ea: imul r10, rdi
    r10 = t273;

    // 0x1806a46ee: mov rcx, r10
    rcx = v8597;

    // 0x1806a46f1: shr rcx, 0x3c
    rcx = t274;

    // 0x1806a46f5: mov rdx, r10
    rdx = v8597;

    // 0x1806a46f8: shr rdx, 0x20
    rdx = t275;

    // 0x1806a46fc: shr rdx, cl
    rdx = t276;

    // 0x1806a46ff: xor rdx, r10
    rdx = t277;

    // 0x1806a4702: imul rdx, rdi
    rdx = t278;

    // 0x1806a4706: xor rsi, rdx
    rsi = t279;

    // 0x1806a4713: mov r10, r9
    r10 = v8351;

    // 0x1806a4716: xor r10, rdi
    r10 = t280;

    // 0x1806a4719: imul r10, rdi
    r10 = t281;

    // 0x1806a471d: mov rcx, r10
    rcx = v8655;

    // 0x1806a4720: shr rcx, 0x3c
    rcx = t282;

    // 0x1806a4724: mov r11, r10
    r11 = v8655;

    // 0x1806a4727: shr r11, 0x20
    r11 = t283;

    // 0x1806a472b: shr r11, cl
    r11 = t284;

    // 0x1806a4738: xor rcx, rsi
    rcx = t285;

    // 0x1806a473b: xor r11, r10
    r11 = t286;

    // 0x1806a473e: imul r11, rdi
    r11 = t287;

    // 0x1806a4742: xor r11, rdx
    r11 = t288;

    // 0x1806a474f: xor rdi, r11
    rdi = t289;

    // 0x1806a4752: mov rax, qword ptr [rbp - 0x30]
    rax = v7245;

    // 0x1806a4756: mov ebx, eax
    rbx = t290;

    // 0x1806a4758: xor bl, 1
    rbx = t291;

    // 0x1806a475e: mov esi, eax
    rsi = t292;

    // 0x1806a4760: mov r12, rax
    r12 = v8720;

    // 0x1806a4763: mov rax, qword ptr [rbp - 0x18]
    rax = v7199;

    // 0x1806a4767: and sil, al
    rsi = t293;

    // 0x1806a4774: sub r10, r8
    r10 = t294;

    // 0x1806a4777: movzx esi, sil
    rsi = t295;

    // 0x1806a477f: imul r10, rsi
    r10 = t296;

    // 0x1806a4783: or rdi, rcx
    rdi = t297;

    // 0x1806a478d: sete sil
    rsi = t298;

    // 0x1806a479b: mov r11, r9
    r11 = v8351;

    // 0x1806a47a5: xor r11, rdi
    r11 = t299;

    // 0x1806a47a8: imul r11, rdi
    r11 = t300;

    // 0x1806a47ac: mov rcx, r11
    rcx = v8821;

    // 0x1806a47af: shr rcx, 0x3c
    rcx = t301;

    // 0x1806a47b3: mov r14, r11
    r14 = v8821;

    // 0x1806a47b6: shr r14, 0x20
    r14 = t302;

    // 0x1806a47ba: shr r14, cl
    r14 = t303;

    // 0x1806a47bd: and sil, al
    rsi = t304;

    // 0x1806a47c0: xor r14, r11
    r14 = t305;

    // 0x1806a47c3: imul r14, rdi
    r14 = t306;

    // 0x1806a47c7: xor r14, rdx
    r14 = t307;

    // 0x1806a47d4: xor rax, r14
    rax = t308;

    // 0x1806a47e0: sete cl
    rcx = t309;

    // 0x1806a47e3: movzx eax, sil
    rax = t310;

    // 0x1806a47e7: and ecx, eax
    rcx = t311;

    // 0x1806a47e9: mov rbx, rcx
    rbx = v8904;

    // 0x1806a47fa: mov rdi, r9
    rdi = v8351;

    // 0x1806a47fd: xor rdi, rax
    rdi = t312;

    // 0x1806a4800: imul rdi, rax
    rdi = t313;

    // 0x1806a4804: mov rcx, rdi
    rcx = v8935;

    // 0x1806a4807: shr rcx, 0x3c
    rcx = t314;

    // 0x1806a480b: mov rsi, rdi
    rsi = v8935;

    // 0x1806a480e: shr rsi, 0x20
    rsi = t315;

    // 0x1806a4812: shr rsi, cl
    rsi = t316;

    // 0x1806a4815: xor rsi, rdi
    rsi = t317;

    // 0x1806a4818: imul rsi, rax
    rsi = t318;

    // 0x1806a481c: xor rsi, rdx
    rsi = t319;

    // 0x1806a481f: sub rsi, r8
    rsi = t320;

    // 0x1806a4822: sub rsi, r10
    rsi = t321;

    // 0x1806a482f: mov r9, qword ptr [rbp - 0x50]
    r9 = v7956;

    // 0x1806a4833: mov r11, r9
    r11 = v9000;

    // 0x1806a4836: xor r11, rax
    r11 = v8998;

    // 0x1806a483d: mov rcx, r11
    rcx = v9011;

    // 0x1806a4844: mov rdx, r11
    rdx = v9011;

    // 0x1806a4858: add rdi, rsi
    rdi = t322;

    // 0x1806a486c: mov rsi, r9
    rsi = v9000;

    // 0x1806a486f: xor rsi, rax
    rsi = v9061;

    // 0x1806a4876: mov rcx, rsi
    rcx = v9072;

    // 0x1806a487d: mov r14, rsi
    r14 = v9072;

    // 0x1806a489b: mov rsi, r9
    rsi = v9000;

    // 0x1806a489e: xor rsi, rax
    rsi = v9119;

    // 0x1806a48a5: mov rcx, rsi
    rcx = v9130;

    // 0x1806a48ac: mov r11, rsi
    r11 = v9130;

    // 0x1806a48b3: shr r11, cl
    r11 = v9145;

    // 0x1806a48e7: mov rsi, r9
    rsi = v9000;

    // 0x1806a48ea: xor rsi, rdx
    rsi = v9202;

    // 0x1806a48f1: mov rcx, rsi
    rcx = v9213;

    // 0x1806a48f8: mov r11, rsi
    r11 = v9213;

    // 0x1806a4919: imul rdi, rbx
    rdi = t323;

    // 0x1806a491d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7507;

    // 0x1806a4921: mov edx, esi
    rdx = t324;

    // 0x1806a4923: and dl, r12b
    rdx = t325;

    // 0x1806a4926: lea r11, [r10 + rdi]
    r11 = t326;

    // 0x1806a492a: add r11, r8
    r11 = t327;

    // 0x1806a4937: sub r13, r11
    r13 = t328;

    // 0x1806a493a: movzx ebx, dl
    rbx = t329;

    // 0x1806a493d: imul r13, rbx
    r13 = t330;

    // 0x1806a4955: mov rax, r9
    rax = v9000;

    // 0x1806a4958: xor rax, rdx
    rax = v9329;

    // 0x1806a495f: mov rcx, rax
    rcx = v9340;

    // 0x1806a4966: mov r12, rax
    r12 = v9340;

    // 0x1806a497d: sub r12, r8
    r12 = t331;

    // 0x1806a4980: sub r12, r10
    r12 = t332;

    // 0x1806a4983: sub r12, rdi
    r12 = t333;

    // 0x1806a4986: sub r12, r13
    r12 = t334;

    // 0x1806a4993: add rax, r12
    rax = t335;

    // 0x1806a4996: add r11, qword ptr [rbp - 0x60]
    r11 = t336;

    // 0x1806a499a: add r11, r13
    r11 = t337;

    // 0x1806a49a7: add rcx, r11
    rcx = t338;

    // 0x1806a49ae: add rcx, rax
    rcx = v9454;

    // 0x1806a49b5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8382;

    // 0x1806a49bd: mov r8, r9
    r8 = v9000;

    // 0x1806a49c0: mov rcx, r9
    rcx = v9000;

    // 0x1806a49c3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8338;

    // 0x1806a49c7: sub rcx, rsi
    rcx = t339;

    // 0x1806a49ca: mov dil, byte ptr [rbp - 0x28]
    rdi = t340;

    // 0x1806a49ce: mov eax, edi
    rax = t341;

    // 0x1806a49d0: mov r10b, byte ptr [rbp - 1]
    r10 = t342;

    // 0x1806a49d4: or al, r10b
    rax = t343;

    // 0x1806a49e1: or r15, rbx
    r15 = v9307;

    // 0x1806a49e4: or dl, dil
    rdx = t344;

    // 0x1806a49e7: and dl, al
    rdx = t345;

    // 0x1806a49e9: mov rax, r15
    rax = v9531;

    // 0x1806a49ec: or rax, qword ptr [rbp - 0x48]
    rax = t346;

    // 0x1806a49f0: movzx r9d, dl
    r9 = t347;

    // 0x1806a49f4: or r9, rax
    r9 = t348;

    // 0x1806a49f7: mov r14, qword ptr [rbp - 0x68]
    r14 = v8904;

    // 0x1806a49fb: or r9, r14
    r9 = t349;

    // 0x1806a49fe: imul r9, rcx
    r9 = t350;

    // 0x1806a4a02: add r9, rsi
    r9 = t351;

    // 0x1806a4a12: movzx edx, r10b
    rdx = t352;

    // 0x1806a4a1a: and edx, 1
    rdx = t353;

    // 0x1806a4a1d: lea rcx, [rdx + rcx*2]
    rcx = v9618;

    // 0x1806a4a21: mov rdi, r8
    rdi = v9494;

    // 0x1806a4a24: mov r10, r8
    r10 = v9494;

    // 0x1806a4a27: sub rdi, rcx
    rdi = t354;

    // 0x1806a4a34: add rdx, rdi
    rdx = t355;

    // 0x1806a4a41: add rcx, rdi
    rcx = t356;

    // 0x1806a4a44: mov rbx, rcx
    rbx = v9651;

    // 0x1806a4a51: or rcx, rdi
    rcx = t357;

    // 0x1806a4a54: mov r11, rdx
    r11 = v9641;

    // 0x1806a4a57: sub rdx, rcx
    rdx = t358;

    // 0x1806a4a67: and rbx, rcx
    rbx = t359;

    // 0x1806a4a6a: and r11, rcx
    r11 = t360;

    // 0x1806a4a73: setb r12b
    r12 = t361;

    // 0x1806a4a77: and rdx, rcx
    rdx = t362;

    // 0x1806a4a7d: sbb r12d, 0
    r12 = t363;

    // 0x1806a4a81: shl r12, 0x25
    r12 = t364;

    // 0x1806a4a85: or r12, rdx
    r12 = t365;

    // 0x1806a4a88: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8244;

    // 0x1806a4a8c: mov rdx, rsi
    rdx = v9758;

    // 0x1806a4a8f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8048;

    // 0x1806a4a93: or rdx, rdi
    rdx = t366;

    // 0x1806a4a96: mov r13, qword ptr [rbp - 0x10]
    r13 = v8406;

    // 0x1806a4a9a: or rdx, r13
    rdx = v9764;

    // 0x1806a4a9d: or rdx, rax
    rdx = t367;

    // 0x1806a4aa0: or rdx, r14
    rdx = t368;

    // 0x1806a4aa3: mov rax, qword ptr [rbp - 0x40]
    rax = v7969;

    // 0x1806a4aa7: sub rax, r12
    rax = t369;

    // 0x1806a4aaa: imul rax, rdx
    rax = t370;

    // 0x1806a4aae: add rax, r12
    rax = t371;

    // 0x1806a4abf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7245;

    // 0x1806a4ac3: xor rdx, rcx
    rdx = t372;

    // 0x1806a4ac6: mov rax, qword ptr [rbp - 0xa0]
    rax = v7995;

    // 0x1806a4acd: sub rax, rdx
    rax = t373;

    // 0x1806a4ada: add r11, rax
    r11 = t374;

    // 0x1806a4add: or r14, qword ptr [rbp - 0x48]
    r14 = t375;

    // 0x1806a4ae1: mov r8, r14
    r8 = v9858;

    // 0x1806a4ae4: mov rax, rsi
    rax = v9758;

    // 0x1806a4ae7: or rax, r13
    rax = v9867;

    // 0x1806a4aee: or rax, rdi
    rax = t376;

    // 0x1806a4af1: mov rdi, rax
    rdi = v9887;

    // 0x1806a4af4: imul rdi, r11
    rdi = t377;

    // 0x1806a4b02: xor r12, rcx
    r12 = t378;

    // 0x1806a4b05: mov r14, rcx
    r14 = v9829;

    // 0x1806a4b08: sub r12, rdx
    r12 = t379;

    // 0x1806a4b0b: sub r12, rdi
    r12 = t380;

    // 0x1806a4b18: add r13, r12
    r13 = t381;

    // 0x1806a4b1b: sub r11, rdi
    r11 = t382;

    // 0x1806a4b1e: add rdi, rdx
    rdi = t383;

    // 0x1806a4b21: imul r13, r8
    r13 = t384;

    // 0x1806a4b25: sub r11, r13
    r11 = t385;

    // 0x1806a4b28: add rdi, r13
    rdi = t386;

    // 0x1806a4b35: add rdx, rdi
    rdx = t387;

    // 0x1806a4b38: imul r11, r15
    r11 = t388;

    // 0x1806a4b3c: add rdx, r11
    rdx = t389;

    // 0x1806a4b3f: mov r12, qword ptr [rbp - 0x50]
    r12 = v7956;

    // 0x1806a4b43: mov r11, r12
    r11 = v9995;

    // 0x1806a4b46: mov rdi, r12
    rdi = v9995;

    // 0x1806a4b53: add r12, rcx
    r12 = v10001;

    // 0x1806a4b63: mov ecx, r14d
    rcx = t390;

    // 0x1806a4b66: mov r13, r14
    r13 = v9909;

    // 0x1806a4b69: xor cl, 0xbe
    rcx = t391;

    // 0x1806a4b6c: add cl, 0xc8
    rcx = t392;

    // 0x1806a4b87: sbb r11d, edi
    r11 = t393;

    // 0x1806a4b8a: add r11d, 0x1b0085d
    r11 = t394;

    // 0x1806a4b91: shl r11, 0x25
    r11 = t395;

    // 0x1806a4b95: or r11, rbx
    r11 = t396;

    // 0x1806a4b98: shr r11, cl
    r11 = t397;

    // 0x1806a4b9b: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8008;

    // 0x1806a4ba2: sub r10, r11
    r10 = t398;

    // 0x1806a4ba5: imul rax, r10
    rax = t399;

    // 0x1806a4ba9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7381;

    // 0x1806a4bb0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8021;

    // 0x1806a4bb7: sub rdi, rcx
    rdi = t400;

    // 0x1806a4bba: imul rdi, r15
    rdi = t401;

    // 0x1806a4bbe: add rdi, rcx
    rdi = t402;

    // 0x1806a4bc1: mov rbx, rdi
    rbx = v10154;

    // 0x1806a4bc4: sub rcx, r11
    rcx = t403;

    // 0x1806a4bc7: lea rdi, [rax + r11]
    rdi = t404;

    // 0x1806a4bcb: sub rcx, rax
    rcx = t405;

    // 0x1806a4bce: sub r10, rax
    r10 = t406;

    // 0x1806a4bd1: imul rcx, r8
    rcx = t407;

    // 0x1806a4bd5: add rdi, rcx
    rdi = t408;

    // 0x1806a4bd8: sub r10, rcx
    r10 = t409;

    // 0x1806a4bdb: imul r10, r15
    r10 = t410;

    // 0x1806a4bdf: add r10, rdi
    r10 = t411;

    // 0x1806a4be2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7890;

    // 0x1806a4be9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8351;

    // 0x1806a4bf0: sub rdi, rsi
    rdi = t412;

    // 0x1806a4bf3: mov cl, byte ptr [rbp - 2]
    rcx = t413;

    // 0x1806a4bf6: mov r14, qword ptr [rbp - 0x28]
    r14 = v9604;

    // 0x1806a4bfa: or r14b, cl
    r14 = t414;

    // 0x1806a4bfd: mov rax, qword ptr [rbp - 0x18]
    rax = v8877;

    // 0x1806a4c01: or rax, qword ptr [rbp - 0x98]
    rax = t415;

    // 0x1806a4c08: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7631;

    // 0x1806a4c0f: mov r11, qword ptr [rbp - 0x20]
    r11 = v9466;

    // 0x1806a4c1c: mov rax, qword ptr [rbp - 0x40]
    rax = v9808;

    // 0x1806a4c3a: setne al
    rax = t416;

    // 0x1806a4c3d: or al, cl
    rax = t417;

    // 0x1806a4c3f: and al, r14b
    rax = t418;

    // 0x1806a4c42: movzx eax, al
    rax = t419;

    // 0x1806a4c45: or rax, r15
    rax = t420;

    // 0x1806a4c48: imul rax, rdi
    rax = t421;

    // 0x1806a4c4c: add rax, rsi
    rax = t422;

    // 0x1806a4c69: xor rax, r13
    rax = t423;

    // 0x1806a4c76: add rcx, rax
    rcx = t424;

    // 0x1806a4c97: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7982;

    // 0x1806a4c9e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7943;

    // 0x1806a4ca2: add rdx, r9
    rdx = t425;

    // 0x1806a4caf: add rcx, rdx
    rcx = t426;

    // 0x1806a4cb2: add rcx, rax
    rcx = v10445;

    // 0x1806a4cc7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8048;

    // 0x1806a4ccb: imul rax, rdx
    rax = t427;

    // 0x1806a4cd9: imul rcx, rdx
    rcx = t428;

    // 0x1806a4ce7: add rdx, rcx
    rdx = t429;

    // 0x1806a4cea: imul rdx, qword ptr [rbp - 0x38]
    rdx = t430;

    // 0x1806a4cef: sub rcx, rdx
    rcx = t431;

    // 0x1806a4cfc: add rdi, rcx
    rdi = t432;

    // 0x1806a4cff: imul rdi, r8
    rdi = t433;

    // 0x1806a4d03: sub rcx, rdi
    rcx = t434;

    // 0x1806a4d10: add r8, rcx
    r8 = t435;

    // 0x1806a4d13: imul r8, r15
    r8 = t436;

    // 0x1806a4d17: add rax, r9
    rax = t437;

    // 0x1806a4d1a: add rax, rdx
    rax = t438;

    // 0x1806a4d1d: add rax, rdi
    rax = t439;

    // 0x1806a4d20: add rax, r8
    rax = t440;

    // 0x1806a4d2d: add rcx, rax
    rcx = t441;

    // 0x1806a4d30: add rcx, r11
    rcx = t442;

    // 0x1806a4d3a: pop rbp
    rbp = v6230;

    // 0x1803aa938: mov rsp, r12
    rsp = v10254;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9585;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10280;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9987;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10214;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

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
    rsi = v10162;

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
    rax = v10357;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803aa948: ret
    rsp = 0x7fff001ff0a0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e467d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ea8c34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ea8c42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ea8c57: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806a4205: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806a422f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xac787b216f4668b9;

    // 0x1806a4242: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xac787b216f4668ba;

    // 0x1806a4254: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x74c12ca37f05286;

    // 0x1806a425d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x1806a4273: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x74c12ca37f05285;

    // 0x1806a4284: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2847;

    // 0x1806a4301: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t527;
    *(uint8_t*)0x7fff001fed5e = t528;
    *(uint8_t*)0x7fff001fed5d = t529;
    *(uint8_t*)0x7fff001fed5c = t530;
    *(uint8_t*)0x7fff001fed5b = t531;
    *(uint8_t*)0x7fff001fed5a = t532;
    *(uint8_t*)0x7fff001fed59 = t533;
    *(uint64_t*)0x7fff001fed58 = v3027;

    // 0x1806a431b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2893;

    // 0x1806a4352: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x63be0fdad289201e;

    // 0x1806a435b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3153;

    // 0x1806a4496: cmp r13, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x1806a44c8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3277;

    // 0x1806a44d2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x2;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0xc6;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x6;
    *(uint8_t*)0x7fff001fedd2 = 0xc3;
    *(uint8_t*)0x7fff001fedd1 = 0x88;
    *(uint64_t*)0x7fff001fedd0 = v3589;

    // 0x1806a44da: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t535;
    *(uint8_t*)0x7fff001fede6 = t536;
    *(uint8_t*)0x7fff001fede5 = t537;
    *(uint8_t*)0x7fff001fede4 = t538;
    *(uint8_t*)0x7fff001fede3 = t539;
    *(uint8_t*)0x7fff001fede2 = t540;
    *(uint8_t*)0x7fff001fede1 = t541;
    *(uint64_t*)0x7fff001fede0 = v3602;

    // 0x1806a44e2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t542;
    *(uint8_t*)0x7fff001fedf6 = t543;
    *(uint8_t*)0x7fff001fedf5 = t544;
    *(uint8_t*)0x7fff001fedf4 = t545;
    *(uint8_t*)0x7fff001fedf3 = t546;
    *(uint8_t*)0x7fff001fedf2 = t547;
    *(uint8_t*)0x7fff001fedf1 = t548;
    *(uint64_t*)0x7fff001fedf0 = v3615;

    // 0x1806a44ea: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3628;

    // 0x1806a44f5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t549;
    *(uint8_t*)0x7fff001fed96 = t550;
    *(uint8_t*)0x7fff001fed95 = t551;
    *(uint8_t*)0x7fff001fed94 = t552;
    *(uint8_t*)0x7fff001fed93 = t553;
    *(uint8_t*)0x7fff001fed92 = t554;
    *(uint8_t*)0x7fff001fed91 = t555;
    *(uint64_t*)0x7fff001fed90 = v3641;

    // 0x1806a4503: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t556;
    *(uint8_t*)0x7fff001fed7e = t557;
    *(uint8_t*)0x7fff001fed7d = t558;
    *(uint8_t*)0x7fff001fed7c = t559;
    *(uint8_t*)0x7fff001fed7b = t560;
    *(uint8_t*)0x7fff001fed7a = t561;
    *(uint8_t*)0x7fff001fed79 = t562;
    *(uint64_t*)0x7fff001fed78 = v3654;

    // 0x1806a4511: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x3f;
    *(uint8_t*)0x7fff001fed76 = 0xc;
    *(uint8_t*)0x7fff001fed75 = 0x65;
    *(uint8_t*)0x7fff001fed74 = 0xc1;
    *(uint8_t*)0x7fff001fed73 = 0xe9;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0x4e;
    *(uint64_t*)0x7fff001fed70 = v3667;

    // 0x1806a4522: mov qword ptr [rcx + r8], r14
    *(uint64_t*)0x7fff001ff080 = v2986;

    // 0x1806a4526: and edx, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x1806a4529: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t564;
    *(uint8_t*)0x7fff001fedde = t565;
    *(uint8_t*)0x7fff001feddd = t566;
    *(uint8_t*)0x7fff001feddc = t567;
    *(uint8_t*)0x7fff001feddb = t568;
    *(uint8_t*)0x7fff001fedda = t569;
    *(uint8_t*)0x7fff001fedd9 = t570;
    *(uint64_t*)0x7fff001fedd8 = v3694;

    // 0x1806a4598: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x49;
    *(uint8_t*)0x7fff001fedb6 = 0x30;
    *(uint8_t*)0x7fff001fedb5 = 0x62;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x2f;
    *(uint8_t*)0x7fff001fedb2 = 0xfb;
    *(uint8_t*)0x7fff001fedb1 = 0xb5;
    *(uint64_t*)0x7fff001fedb0 = v3823;

    // 0x1806a45b3: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xed;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0x92;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0xd8;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0xca;
    *(uint64_t*)0x7fff001feda8 = v3863;

    // 0x1806a45c8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3889;

    // 0x1806a45f1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3536;

    // 0x1806a461e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3983;

    // 0x1806a4643: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0x28;
    *(uint8_t*)0x7fff001fedc5 = 0xf5;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0xd3;
    *(uint8_t*)0x7fff001fedc2 = 0x7e;
    *(uint8_t*)0x7fff001fedc1 = 0x47;
    *(uint64_t*)0x7fff001fedc0 = v4027;

    // 0x1806a4657: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4051;

    // 0x1806a468a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xde;
    *(uint8_t*)0x7fff001fed86 = 0x63;
    *(uint8_t*)0x7fff001fed85 = 0x45;
    *(uint8_t*)0x7fff001fed84 = 0x5a;
    *(uint8_t*)0x7fff001fed83 = 0x60;
    *(uint8_t*)0x7fff001fed82 = 0x6c;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v4122;

    // 0x1806a477b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4403;

    // 0x1806a4786: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0x7f;
    *(uint8_t*)0x7fff001fed9d = 0xdf;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0xfa;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xbf;
    *(uint64_t*)0x7fff001fed98 = v4420;

    // 0x1806a479e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3996;

    // 0x1806a47d7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4518;

    // 0x1806a47ec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4542;

    // 0x1806a49b1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v5101;

    // 0x1806a4a16: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5234;

    // 0x1806a4a70: cmp r11, rdi
    *(bytes<0>*)<sym> = t578;

    // 0x1806a4a7a: cmp r11, rdx
    *(bytes<0>*)<sym> = t579;

    // 0x1806a4a7d: sbb r12d, 0
    *(bytes<0>*)<sym> = t580;

    // 0x1806a4ab1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t581;
    *(uint8_t*)0x7fff001fedf6 = t582;
    *(uint8_t*)0x7fff001fedf5 = t583;
    *(uint8_t*)0x7fff001fedf4 = t584;
    *(uint8_t*)0x7fff001fedf3 = t585;
    *(uint8_t*)0x7fff001fedf2 = t586;
    *(uint8_t*)0x7fff001fedf1 = t587;
    *(uint64_t*)0x7fff001fedf0 = v5437;

    // 0x1806a4aea: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5498;

    // 0x1806a4b77: and edi, 0x36010bb
    *(bytes<0>*)<sym> = t588;

    // 0x1806a4b7d: cmp r12, r10
    *(bytes<0>*)<sym> = t589;

    // 0x1806a4b80: adc r11d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x1806a4b84: cmp r12, rbx
    *(bytes<0>*)<sym> = t591;

    // 0x1806a4b87: sbb r11d, edi
    *(bytes<0>*)<sym> = t592;

    // 0x1806a4b8a: add r11d, 0x1b0085d
    *(bytes<0>*)<sym> = t593;

    // 0x1806a4c13: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t594;
    *(uint8_t*)0x7fff001fee46 = t595;
    *(uint8_t*)0x7fff001fee45 = t596;
    *(uint8_t*)0x7fff001fee44 = t597;
    *(uint8_t*)0x7fff001fee43 = t598;
    *(uint8_t*)0x7fff001fee42 = t599;
    *(uint8_t*)0x7fff001fee41 = t600;
    *(uint64_t*)0x7fff001fee40 = v5886;

    // 0x1806a4c17: mov qword ptr [r12 + 8], r9
    *(uint64_t*)0x7fff001fee48 = v5217;

    // 0x1806a4c20: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t601;
    *(uint8_t*)0x7fff001fee7e = t602;
    *(uint8_t*)0x7fff001fee7d = t603;
    *(uint8_t*)0x7fff001fee7c = t604;
    *(uint8_t*)0x7fff001fee7b = t605;
    *(uint8_t*)0x7fff001fee7a = t606;
    *(uint8_t*)0x7fff001fee79 = t607;
    *(uint64_t*)0x7fff001fee78 = v5910;

    // 0x1806a4c25: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t608;
    *(uint8_t*)0x7fff001feebe = t609;
    *(uint8_t*)0x7fff001feebd = t610;
    *(uint8_t*)0x7fff001feebc = t611;
    *(uint8_t*)0x7fff001feebb = t612;
    *(uint8_t*)0x7fff001feeba = t613;
    *(uint8_t*)0x7fff001feeb9 = t614;
    *(uint64_t*)0x7fff001feeb8 = v5616;

    // 0x1806a4c2a: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t615;
    *(uint8_t*)0x7fff001feec6 = t616;
    *(uint8_t*)0x7fff001feec5 = t617;
    *(uint8_t*)0x7fff001feec4 = t618;
    *(uint8_t*)0x7fff001feec3 = t619;
    *(uint8_t*)0x7fff001feec2 = t620;
    *(uint8_t*)0x7fff001feec1 = t621;
    *(uint64_t*)0x7fff001feec0 = v5844;

    // 0x1806a4c32: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v5792;

    // 0x1806a4c4f: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5985;

    // 0x1806a4c57: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5854;

    // 0x1806a4c79: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6026;

    // 0x1806a4cb5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6081;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v6234;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t629;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2633;
    *(uint8_t*)0x7fff001ff056 = v2634;
    *(uint8_t*)0x7fff001ff055 = v2635;
    *(uint8_t*)0x7fff001ff054 = v2636;
    *(uint8_t*)0x7fff001ff053 = v2637;
    *(uint8_t*)0x7fff001ff052 = v2638;
    *(uint8_t*)0x7fff001ff051 = v2639;
    *(uint8_t*)0x7fff001ff050 = v2640;
    *(uint8_t*)0x7fff001ff04f = v5994;
    *(uint8_t*)0x7fff001ff04e = v5995;
    *(uint8_t*)0x7fff001ff04d = v5996;
    *(uint8_t*)0x7fff001ff04c = v5997;
    *(uint8_t*)0x7fff001ff04b = v5998;
    *(uint8_t*)0x7fff001ff04a = v5999;
    *(uint8_t*)0x7fff001ff049 = v6000;
    *(uint128_t*)0x7fff001ff048 = v6320;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t630;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2554;
    *(uint8_t*)0x7fff001ff016 = v2555;
    *(uint8_t*)0x7fff001ff015 = v2556;
    *(uint8_t*)0x7fff001ff014 = v2557;
    *(uint8_t*)0x7fff001ff013 = v2558;
    *(uint8_t*)0x7fff001ff012 = v2559;
    *(uint8_t*)0x7fff001ff011 = v2560;
    *(uint8_t*)0x7fff001ff010 = v2561;
    *(uint8_t*)0x7fff001ff00f = v2535;
    *(uint8_t*)0x7fff001ff00e = v2536;
    *(uint8_t*)0x7fff001ff00d = v2537;
    *(uint8_t*)0x7fff001ff00c = v2538;
    *(uint8_t*)0x7fff001ff00b = v2539;
    *(uint8_t*)0x7fff001ff00a = v2540;
    *(uint8_t*)0x7fff001ff009 = v2541;
    *(uint128_t*)0x7fff001ff008 = v6441;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t631;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2543;
    *(uint8_t*)0x7fff001ff006 = v2544;
    *(uint8_t*)0x7fff001ff005 = v2545;
    *(uint8_t*)0x7fff001ff004 = v2546;
    *(uint8_t*)0x7fff001ff003 = v2547;
    *(uint8_t*)0x7fff001ff002 = v2548;
    *(uint8_t*)0x7fff001ff001 = v2549;
    *(uint8_t*)0x7fff001ff000 = v2550;
    *(uint8_t*)0x7fff001fefff = v5946;
    *(uint8_t*)0x7fff001feffe = v5947;
    *(uint8_t*)0x7fff001feffd = v5948;
    *(uint8_t*)0x7fff001feffc = v5949;
    *(uint8_t*)0x7fff001feffb = v5950;
    *(uint8_t*)0x7fff001feffa = v5951;
    *(uint8_t*)0x7fff001feff9 = v5952;
    *(uint128_t*)0x7fff001feff8 = v6472;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t632;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2475;
    *(uint8_t*)0x7fff001fefd6 = v2476;
    *(uint8_t*)0x7fff001fefd5 = v2477;
    *(uint8_t*)0x7fff001fefd4 = v2478;
    *(uint8_t*)0x7fff001fefd3 = v2479;
    *(uint8_t*)0x7fff001fefd2 = v2480;
    *(uint8_t*)0x7fff001fefd1 = v2481;
    *(uint8_t*)0x7fff001fefcf = v2464;
    *(uint8_t*)0x7fff001fefce = v2465;
    *(uint8_t*)0x7fff001fefcd = v2466;
    *(uint8_t*)0x7fff001fefcc = v2467;
    *(uint8_t*)0x7fff001fefcb = v2468;
    *(uint8_t*)0x7fff001fefca = v2469;
    *(uint8_t*)0x7fff001fefc9 = v2470;
    *(uint128_t*)0x7fff001fefc8 = v6563;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t633;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2415;
    *(uint8_t*)0x7fff001fefa6 = v2416;
    *(uint8_t*)0x7fff001fefa5 = v2417;
    *(uint8_t*)0x7fff001fefa4 = v2418;
    *(uint8_t*)0x7fff001fefa3 = v2419;
    *(uint8_t*)0x7fff001fefa2 = v2420;
    *(uint8_t*)0x7fff001fefa1 = v2421;
    *(uint8_t*)0x7fff001fef9f = v2401;
    *(uint8_t*)0x7fff001fef9e = v2402;
    *(uint8_t*)0x7fff001fef9d = v2403;
    *(uint8_t*)0x7fff001fef9c = v2404;
    *(uint8_t*)0x7fff001fef9b = v2405;
    *(uint8_t*)0x7fff001fef9a = v2406;
    *(uint8_t*)0x7fff001fef99 = v2407;
    *(uint128_t*)0x7fff001fef98 = v6654;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t634;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2376;
    *(uint8_t*)0x7fff001fef96 = v2377;
    *(uint8_t*)0x7fff001fef95 = v2378;
    *(uint8_t*)0x7fff001fef94 = v2379;
    *(uint8_t*)0x7fff001fef93 = v2380;
    *(uint8_t*)0x7fff001fef92 = v2381;
    *(uint8_t*)0x7fff001fef91 = v2382;
    *(uint8_t*)0x7fff001fef8f = v2357;
    *(uint8_t*)0x7fff001fef8e = v2358;
    *(uint8_t*)0x7fff001fef8d = v2359;
    *(uint8_t*)0x7fff001fef8c = v2360;
    *(uint8_t*)0x7fff001fef8b = v2361;
    *(uint8_t*)0x7fff001fef8a = v2362;
    *(uint8_t*)0x7fff001fef89 = v2363;
    *(uint128_t*)0x7fff001fef88 = v6685;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t635;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2365;
    *(uint8_t*)0x7fff001fef86 = v2366;
    *(uint8_t*)0x7fff001fef85 = v2367;
    *(uint8_t*)0x7fff001fef84 = v2368;
    *(uint8_t*)0x7fff001fef83 = v2369;
    *(uint8_t*)0x7fff001fef82 = v2370;
    *(uint8_t*)0x7fff001fef81 = v2371;
    *(uint8_t*)0x7fff001fef7f = v2346;
    *(uint8_t*)0x7fff001fef7e = v2347;
    *(uint8_t*)0x7fff001fef7d = v2348;
    *(uint8_t*)0x7fff001fef7c = v2349;
    *(uint8_t*)0x7fff001fef7b = v2350;
    *(uint8_t*)0x7fff001fef7a = v2351;
    *(uint8_t*)0x7fff001fef79 = v2352;
    *(uint128_t*)0x7fff001fef78 = v6716;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t636;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2316;
    *(uint8_t*)0x7fff001fef66 = v2317;
    *(uint8_t*)0x7fff001fef65 = v2318;
    *(uint8_t*)0x7fff001fef64 = v2319;
    *(uint8_t*)0x7fff001fef63 = v2320;
    *(uint8_t*)0x7fff001fef62 = v2321;
    *(uint8_t*)0x7fff001fef61 = v2322;
    *(uint8_t*)0x7fff001fef5f = v5935;
    *(uint8_t*)0x7fff001fef5e = v5936;
    *(uint8_t*)0x7fff001fef5d = v5937;
    *(uint8_t*)0x7fff001fef5c = v5938;
    *(uint8_t*)0x7fff001fef5b = v5939;
    *(uint8_t*)0x7fff001fef5a = v5940;
    *(uint8_t*)0x7fff001fef59 = v5941;
    *(uint128_t*)0x7fff001fef58 = v6777;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t637;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v5924;
    *(uint8_t*)0x7fff001fef56 = v5925;
    *(uint8_t*)0x7fff001fef55 = v5926;
    *(uint8_t*)0x7fff001fef54 = v5927;
    *(uint8_t*)0x7fff001fef53 = v5928;
    *(uint8_t*)0x7fff001fef52 = v5929;
    *(uint8_t*)0x7fff001fef51 = v5930;
    *(uint8_t*)0x7fff001fef4f = v2275;
    *(uint8_t*)0x7fff001fef4e = v2276;
    *(uint8_t*)0x7fff001fef4d = v2277;
    *(uint8_t*)0x7fff001fef4c = v2278;
    *(uint8_t*)0x7fff001fef4b = v2279;
    *(uint8_t*)0x7fff001fef4a = v2280;
    *(uint8_t*)0x7fff001fef49 = v2281;
    *(uint128_t*)0x7fff001fef48 = v6808;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xff;
    *(uint8_t*)0x7fff001fef29 = 0xb6;
    *(uint128_t*)0x7fff001fef28 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t638;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v5913;
    *(uint8_t*)0x7fff001fef16 = v5914;
    *(uint8_t*)0x7fff001fef15 = v5915;
    *(uint8_t*)0x7fff001fef14 = v5916;
    *(uint8_t*)0x7fff001fef13 = v5917;
    *(uint8_t*)0x7fff001fef12 = v5918;
    *(uint8_t*)0x7fff001fef11 = v5919;
    *(uint8_t*)0x7fff001fef0f = v2146;
    *(uint8_t*)0x7fff001fef0e = v2147;
    *(uint8_t*)0x7fff001fef0d = v2148;
    *(uint8_t*)0x7fff001fef0c = v2149;
    *(uint8_t*)0x7fff001fef0b = v2150;
    *(uint8_t*)0x7fff001fef0a = v2151;
    *(uint8_t*)0x7fff001fef09 = v2152;
    *(uint128_t*)0x7fff001fef08 = v6929;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint128_t*)0x7fff001feee8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t639;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v5900;
    *(uint8_t*)0x7fff001feee6 = v5901;
    *(uint8_t*)0x7fff001feee5 = v5902;
    *(uint8_t*)0x7fff001feee4 = v5903;
    *(uint8_t*)0x7fff001feee3 = v5904;
    *(uint8_t*)0x7fff001feee2 = v5905;
    *(uint8_t*)0x7fff001feee1 = v5906;
    *(uint8_t*)0x7fff001feedf = v5889;
    *(uint8_t*)0x7fff001feede = v5890;
    *(uint8_t*)0x7fff001feedd = v5891;
    *(uint8_t*)0x7fff001feedc = v5892;
    *(uint8_t*)0x7fff001feedb = v5893;
    *(uint8_t*)0x7fff001feeda = v5894;
    *(uint8_t*)0x7fff001feed9 = v5895;
    *(uint128_t*)0x7fff001feed8 = v7020;

    // 0x180189b78: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feedf = t640;
    *(uint8_t*)0x7fff001feede = t641;
    *(uint8_t*)0x7fff001feedd = t642;
    *(uint8_t*)0x7fff001feedc = t643;
    *(uint8_t*)0x7fff001feedb = t644;
    *(uint8_t*)0x7fff001feeda = t645;
    *(uint8_t*)0x7fff001feed9 = t646;
    *(uint64_t*)0x7fff001feed8 = v7075;

    // 0x180189b89: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff07f = t647;
    *(uint8_t*)0x7fff001ff07e = t648;
    *(uint8_t*)0x7fff001ff07d = t649;
    *(uint8_t*)0x7fff001ff07c = t650;
    *(uint8_t*)0x7fff001ff07b = t651;
    *(uint8_t*)0x7fff001ff07a = t652;
    *(uint8_t*)0x7fff001ff079 = t653;
    *(uint64_t*)0x7fff001ff078 = v7096;

    // 0x1806a4205: push rbp
    *(uint8_t*)0x7fff001feec7 = t654;
    *(uint8_t*)0x7fff001feec6 = t655;
    *(uint8_t*)0x7fff001feec5 = t656;
    *(uint8_t*)0x7fff001feec4 = t657;
    *(uint8_t*)0x7fff001feec3 = t658;
    *(uint8_t*)0x7fff001feec2 = t659;
    *(uint8_t*)0x7fff001feec1 = t660;
    *(uint64_t*)0x7fff001feec0 = v6230;

    // 0x1806a422f: cmp rdi, rax
    *(bytes<0>*)<sym> = t661;

    // 0x1806a4232: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feebe = t662;
    *(uint8_t*)0x7fff001feebe = t662;

    // 0x1806a4242: cmp rdi, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1806a4254: cmp rdi, rcx
    *(bytes<0>*)<sym> = t664;

    // 0x1806a425d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001feeb0 = v7218;

    // 0x1806a4273: cmp rdi, rsi
    *(bytes<0>*)<sym> = t665;

    // 0x1806a4284: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001feea8 = v7199;

    // 0x1806a4288: movzx r9d, bl
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x1806a4301: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedef = t668;
    *(uint8_t*)0x7fff001fedee = t669;
    *(uint8_t*)0x7fff001feded = t670;
    *(uint8_t*)0x7fff001fedec = t671;
    *(uint8_t*)0x7fff001fedeb = t672;
    *(uint8_t*)0x7fff001fedea = t673;
    *(uint8_t*)0x7fff001fede9 = t674;
    *(uint64_t*)0x7fff001fede8 = v7381;

    // 0x1806a431b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee97 = t675;
    *(uint8_t*)0x7fff001fee96 = t676;
    *(uint8_t*)0x7fff001fee95 = t677;
    *(uint8_t*)0x7fff001fee94 = t678;
    *(uint8_t*)0x7fff001fee93 = t679;
    *(uint8_t*)0x7fff001fee92 = t680;
    *(uint8_t*)0x7fff001fee91 = t681;
    *(uint64_t*)0x7fff001fee90 = v7245;

    // 0x1806a4352: cmp rdx, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x1806a435b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001feea0 = v7507;

    // 0x1806a4496: cmp r13, rcx
    *(bytes<0>*)<sym> = t683;

    // 0x1806a44c8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v7631;

    // 0x1806a44d2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee67 = t684;
    *(uint8_t*)0x7fff001fee66 = t685;
    *(uint8_t*)0x7fff001fee65 = t686;
    *(uint8_t*)0x7fff001fee64 = t687;
    *(uint8_t*)0x7fff001fee63 = t688;
    *(uint8_t*)0x7fff001fee62 = t689;
    *(uint8_t*)0x7fff001fee61 = t690;
    *(uint64_t*)0x7fff001fee60 = v7943;

    // 0x1806a44da: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7956;

    // 0x1806a44e2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee87 = t691;
    *(uint8_t*)0x7fff001fee86 = t692;
    *(uint8_t*)0x7fff001fee85 = t693;
    *(uint8_t*)0x7fff001fee84 = t694;
    *(uint8_t*)0x7fff001fee83 = t695;
    *(uint8_t*)0x7fff001fee82 = t696;
    *(uint8_t*)0x7fff001fee81 = t697;
    *(uint64_t*)0x7fff001fee80 = v7969;

    // 0x1806a44ea: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x7f;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v7982;

    // 0x1806a44f5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee27 = t698;
    *(uint8_t*)0x7fff001fee26 = t699;
    *(uint8_t*)0x7fff001fee25 = t700;
    *(uint8_t*)0x7fff001fee24 = t701;
    *(uint8_t*)0x7fff001fee23 = t702;
    *(uint8_t*)0x7fff001fee22 = t703;
    *(uint8_t*)0x7fff001fee21 = t704;
    *(uint64_t*)0x7fff001fee20 = v7995;

    // 0x1806a4503: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee0f = t705;
    *(uint8_t*)0x7fff001fee0e = t706;
    *(uint8_t*)0x7fff001fee0d = t707;
    *(uint8_t*)0x7fff001fee0c = t708;
    *(uint8_t*)0x7fff001fee0b = t709;
    *(uint8_t*)0x7fff001fee0a = t710;
    *(uint8_t*)0x7fff001fee09 = t711;
    *(uint64_t*)0x7fff001fee08 = v8008;

    // 0x1806a4511: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8021;

    // 0x1806a4522: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001fede7 = t712;
    *(uint8_t*)0x7fff001fede6 = t713;
    *(uint8_t*)0x7fff001fede5 = t714;
    *(uint8_t*)0x7fff001fede4 = t715;
    *(uint8_t*)0x7fff001fede3 = t716;
    *(uint8_t*)0x7fff001fede2 = t717;
    *(uint8_t*)0x7fff001fede1 = t718;
    *(uint64_t*)0x7fff001fede0 = v7340;

    // 0x1806a4526: and edx, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x1806a4529: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee6f = t720;
    *(uint8_t*)0x7fff001fee6e = t721;
    *(uint8_t*)0x7fff001fee6d = t722;
    *(uint8_t*)0x7fff001fee6c = t723;
    *(uint8_t*)0x7fff001fee6b = t724;
    *(uint8_t*)0x7fff001fee6a = t725;
    *(uint8_t*)0x7fff001fee69 = t726;
    *(uint64_t*)0x7fff001fee68 = v8048;

    // 0x1806a4598: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee47 = 0x49;
    *(uint8_t*)0x7fff001fee46 = 0x30;
    *(uint8_t*)0x7fff001fee45 = 0x62;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint8_t*)0x7fff001fee43 = 0x2f;
    *(uint8_t*)0x7fff001fee42 = 0xfb;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v8177;

    // 0x1806a45b3: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fee3f = 0xed;
    *(uint8_t*)0x7fff001fee3e = 0xb1;
    *(uint8_t*)0x7fff001fee3d = 0x92;
    *(uint8_t*)0x7fff001fee3c = 0xc;
    *(uint8_t*)0x7fff001fee3b = 0xd8;
    *(uint8_t*)0x7fff001fee3a = 0x92;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = v8217;

    // 0x1806a45c6: and eax, edx
    *(bytes<0>*)<sym> = t727;

    // 0x1806a45c8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee8f = t728;
    *(uint8_t*)0x7fff001fee8e = t729;
    *(uint8_t*)0x7fff001fee8d = t730;
    *(uint8_t*)0x7fff001fee8c = t731;
    *(uint8_t*)0x7fff001fee8b = t732;
    *(uint8_t*)0x7fff001fee8a = t733;
    *(uint8_t*)0x7fff001fee89 = t734;
    *(uint64_t*)0x7fff001fee88 = v8244;

    // 0x1806a45f1: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7890;

    // 0x1806a461e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee4f = t735;
    *(uint8_t*)0x7fff001fee4e = t736;
    *(uint8_t*)0x7fff001fee4d = t737;
    *(uint8_t*)0x7fff001fee4c = t738;
    *(uint8_t*)0x7fff001fee4b = t739;
    *(uint8_t*)0x7fff001fee4a = t740;
    *(uint8_t*)0x7fff001fee49 = t741;
    *(uint64_t*)0x7fff001fee48 = v8338;

    // 0x1806a4643: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee57 = 0xd0;
    *(uint8_t*)0x7fff001fee56 = 0x28;
    *(uint8_t*)0x7fff001fee55 = 0xf5;
    *(uint8_t*)0x7fff001fee54 = 0xd;
    *(uint8_t*)0x7fff001fee53 = 0xd3;
    *(uint8_t*)0x7fff001fee52 = 0x7e;
    *(uint8_t*)0x7fff001fee51 = 0x47;
    *(uint64_t*)0x7fff001fee50 = v8382;

    // 0x1806a4657: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8406;

    // 0x1806a468a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee17 = 0xde;
    *(uint8_t*)0x7fff001fee16 = 0x63;
    *(uint8_t*)0x7fff001fee15 = 0x45;
    *(uint8_t*)0x7fff001fee14 = 0x5a;
    *(uint8_t*)0x7fff001fee13 = 0x60;
    *(uint8_t*)0x7fff001fee12 = 0x6c;
    *(uint8_t*)0x7fff001fee11 = 0xf6;
    *(uint64_t*)0x7fff001fee10 = v8477;

    // 0x1806a4756: mov ebx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1806a475b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001feebf = t743;
    *(uint8_t*)0x7fff001feebf = t743;

    // 0x1806a475e: mov esi, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1806a4777: movzx esi, sil
    *(bytes<0>*)<sym> = t744;
    *(bytes<0>*)<sym> = t745;

    // 0x1806a477b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fee7f = t746;
    *(uint8_t*)0x7fff001fee7e = t747;
    *(uint8_t*)0x7fff001fee7d = t748;
    *(uint8_t*)0x7fff001fee7c = t749;
    *(uint8_t*)0x7fff001fee7b = t750;
    *(uint8_t*)0x7fff001fee7a = t751;
    *(uint8_t*)0x7fff001fee79 = t752;
    *(uint64_t*)0x7fff001fee78 = v8762;

    // 0x1806a4786: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fee2f = t753;
    *(uint8_t*)0x7fff001fee2e = t754;
    *(uint8_t*)0x7fff001fee2d = t755;
    *(uint8_t*)0x7fff001fee2c = t756;
    *(uint8_t*)0x7fff001fee2b = t757;
    *(uint8_t*)0x7fff001fee2a = t758;
    *(uint8_t*)0x7fff001fee29 = t759;
    *(uint64_t*)0x7fff001fee28 = v8779;

    // 0x1806a479e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fee37 = t760;
    *(uint8_t*)0x7fff001fee36 = t761;
    *(uint8_t*)0x7fff001fee35 = t762;
    *(uint8_t*)0x7fff001fee34 = t763;
    *(uint8_t*)0x7fff001fee33 = t764;
    *(uint8_t*)0x7fff001fee32 = t765;
    *(uint8_t*)0x7fff001fee31 = t766;
    *(uint64_t*)0x7fff001fee30 = v8351;

    // 0x1806a47d7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feeaf = t767;
    *(uint8_t*)0x7fff001feeae = t768;
    *(uint8_t*)0x7fff001feead = t769;
    *(uint8_t*)0x7fff001feeac = t770;
    *(uint8_t*)0x7fff001feeab = t771;
    *(uint8_t*)0x7fff001feeaa = t772;
    *(uint8_t*)0x7fff001feea9 = t773;
    *(uint64_t*)0x7fff001feea8 = v8877;

    // 0x1806a47e3: movzx eax, sil
    *(bytes<0>*)<sym> = t774;
    *(bytes<0>*)<sym> = t775;

    // 0x1806a47e7: and ecx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x1806a47ec: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee5f = t777;
    *(uint8_t*)0x7fff001fee5e = t778;
    *(uint8_t*)0x7fff001fee5d = t779;
    *(uint8_t*)0x7fff001fee5c = t780;
    *(uint8_t*)0x7fff001fee5b = t781;
    *(uint8_t*)0x7fff001fee5a = t782;
    *(uint8_t*)0x7fff001fee59 = t783;
    *(uint64_t*)0x7fff001fee58 = v8904;

    // 0x1806a4921: mov edx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x1806a493a: movzx ebx, dl
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x1806a49b1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feea7 = t787;
    *(uint8_t*)0x7fff001feea6 = t788;
    *(uint8_t*)0x7fff001feea5 = t789;
    *(uint8_t*)0x7fff001feea4 = t790;
    *(uint8_t*)0x7fff001feea3 = t791;
    *(uint8_t*)0x7fff001feea2 = t792;
    *(uint8_t*)0x7fff001feea1 = t793;
    *(uint64_t*)0x7fff001feea0 = v9466;

    // 0x1806a49ce: mov eax, edi
    *(bytes<0>*)<sym> = t794;

    // 0x1806a49f0: movzx r9d, dl
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x1806a4a12: movzx edx, r10b
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t797;

    // 0x1806a4a16: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee9f = t798;
    *(uint8_t*)0x7fff001fee9e = t799;
    *(uint8_t*)0x7fff001fee9d = t800;
    *(uint8_t*)0x7fff001fee9c = t801;
    *(uint8_t*)0x7fff001fee9b = t802;
    *(uint8_t*)0x7fff001fee9a = t803;
    *(uint8_t*)0x7fff001fee99 = t804;
    *(uint64_t*)0x7fff001fee98 = v9604;

    // 0x1806a4a1a: and edx, 1
    *(bytes<0>*)<sym> = t805;

    // 0x1806a4a70: cmp r11, rdi
    *(bytes<0>*)<sym> = t806;

    // 0x1806a4a7a: cmp r11, rdx
    *(bytes<0>*)<sym> = t807;

    // 0x1806a4a7d: sbb r12d, 0
    *(bytes<0>*)<sym> = t808;

    // 0x1806a4ab1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee87 = t809;
    *(uint8_t*)0x7fff001fee86 = t810;
    *(uint8_t*)0x7fff001fee85 = t811;
    *(uint8_t*)0x7fff001fee84 = t812;
    *(uint8_t*)0x7fff001fee83 = t813;
    *(uint8_t*)0x7fff001fee82 = t814;
    *(uint8_t*)0x7fff001fee81 = t815;
    *(uint64_t*)0x7fff001fee80 = v9808;

    // 0x1806a4aea: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee8f = t816;
    *(uint8_t*)0x7fff001fee8e = t817;
    *(uint8_t*)0x7fff001fee8d = t818;
    *(uint8_t*)0x7fff001fee8c = t819;
    *(uint8_t*)0x7fff001fee8b = t732;
    *(uint8_t*)0x7fff001fee8a = t733;
    *(uint8_t*)0x7fff001fee89 = t734;
    *(uint64_t*)0x7fff001fee88 = v9869;

    // 0x1806a4b63: mov ecx, r14d
    *(bytes<0>*)<sym> = t820;

    // 0x1806a4b7d: cmp r12, r10
    *(bytes<0>*)<sym> = v10013;

    // 0x1806a4b84: cmp r12, rbx
    *(bytes<0>*)<sym> = t821;

    // 0x1806a4b87: sbb r11d, edi
    *(bytes<0>*)<sym> = t822;

    // 0x1806a4b8a: add r11d, 0x1b0085d
    *(bytes<0>*)<sym> = t823;

    // 0x1806a4c13: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001feedf = t824;
    *(uint8_t*)0x7fff001feede = t825;
    *(uint8_t*)0x7fff001feedd = t826;
    *(uint8_t*)0x7fff001feedc = t827;
    *(uint8_t*)0x7fff001feedb = t828;
    *(uint8_t*)0x7fff001feeda = t829;
    *(uint8_t*)0x7fff001feed9 = t830;
    *(uint64_t*)0x7fff001feed8 = v10256;

    // 0x1806a4c17: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001feee7 = t831;
    *(uint8_t*)0x7fff001feee6 = t832;
    *(uint8_t*)0x7fff001feee5 = t833;
    *(uint8_t*)0x7fff001feee4 = t834;
    *(uint8_t*)0x7fff001feee3 = t835;
    *(uint8_t*)0x7fff001feee2 = t836;
    *(uint8_t*)0x7fff001feee1 = t837;
    *(uint64_t*)0x7fff001feee0 = v9585;

    // 0x1806a4c20: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fef17 = t838;
    *(uint8_t*)0x7fff001fef16 = t839;
    *(uint8_t*)0x7fff001fef15 = t840;
    *(uint8_t*)0x7fff001fef14 = t841;
    *(uint8_t*)0x7fff001fef13 = t842;
    *(uint8_t*)0x7fff001fef12 = t843;
    *(uint8_t*)0x7fff001fef11 = t844;
    *(uint64_t*)0x7fff001fef10 = v10280;

    // 0x1806a4c25: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001fef57 = t845;
    *(uint8_t*)0x7fff001fef56 = t846;
    *(uint8_t*)0x7fff001fef55 = t847;
    *(uint8_t*)0x7fff001fef54 = t848;
    *(uint8_t*)0x7fff001fef53 = t849;
    *(uint8_t*)0x7fff001fef52 = t850;
    *(uint8_t*)0x7fff001fef51 = t851;
    *(uint64_t*)0x7fff001fef50 = v9987;

    // 0x1806a4c2a: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001fef5f = t852;
    *(uint8_t*)0x7fff001fef5e = t853;
    *(uint8_t*)0x7fff001fef5d = t854;
    *(uint8_t*)0x7fff001fef5c = t855;
    *(uint8_t*)0x7fff001fef5b = t856;
    *(uint8_t*)0x7fff001fef5a = t857;
    *(uint8_t*)0x7fff001fef59 = t858;
    *(uint64_t*)0x7fff001fef58 = v10214;

    // 0x1806a4c32: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fefff = t859;
    *(uint8_t*)0x7fff001feffe = t860;
    *(uint8_t*)0x7fff001feffd = t861;
    *(uint8_t*)0x7fff001feffc = t862;
    *(uint8_t*)0x7fff001feffb = t863;
    *(uint8_t*)0x7fff001feffa = t864;
    *(uint8_t*)0x7fff001feff9 = t865;
    *(uint64_t*)0x7fff001feff8 = v10162;

    // 0x1806a4c42: movzx eax, al
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1806a4c4f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff04f = t868;
    *(uint8_t*)0x7fff001ff04e = t869;
    *(uint8_t*)0x7fff001ff04d = t870;
    *(uint8_t*)0x7fff001ff04c = t871;
    *(uint8_t*)0x7fff001ff04b = t872;
    *(uint8_t*)0x7fff001ff04a = t873;
    *(uint8_t*)0x7fff001ff049 = t874;
    *(uint64_t*)0x7fff001ff048 = v10357;

    // 0x1806a4c57: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff077 = t875;
    *(uint8_t*)0x7fff001ff076 = t876;
    *(uint8_t*)0x7fff001ff075 = t877;
    *(uint8_t*)0x7fff001ff074 = t878;
    *(uint8_t*)0x7fff001ff073 = t879;
    *(uint8_t*)0x7fff001ff072 = t880;
    *(uint8_t*)0x7fff001ff071 = t881;
    *(uint64_t*)0x7fff001ff070 = v10224;

    // 0x1806a4c79: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff07f = t882;
    *(uint8_t*)0x7fff001ff07e = t883;
    *(uint8_t*)0x7fff001ff07d = t884;
    *(uint8_t*)0x7fff001ff07c = t885;
    *(uint8_t*)0x7fff001ff07b = t886;
    *(uint8_t*)0x7fff001ff07a = t887;
    *(uint8_t*)0x7fff001ff079 = t888;
    *(uint64_t*)0x7fff001ff078 = v10398;

    // 0x1806a4cb5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff087 = t889;
    *(uint8_t*)0x7fff001ff086 = t890;
    *(uint8_t*)0x7fff001ff085 = t891;
    *(uint8_t*)0x7fff001ff084 = t892;
    *(uint8_t*)0x7fff001ff083 = t893;
    *(uint8_t*)0x7fff001ff082 = t894;
    *(uint8_t*)0x7fff001ff081 = t895;
    *(uint64_t*)0x7fff001ff080 = v10453;

    // 0x1803aa93b: call 0x180390039
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x3a;
    *(uint8_t*)0x7fff001feed1 = 0xa9;
    *(uint64_t*)0x7fff001feed0 = 0x1803aa940;
```
