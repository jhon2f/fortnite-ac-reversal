# Devirtualized pseudocode — chain bdll_1803a0c7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a0c7f` |
| seed | `0x149ac3f74789d640` |
| insns_emulated | `3839` |
| expected_insns | `1393` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b206e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 6332 |
| stmts after lifting | 3067 |
| constant-only writes before fold | 1326 |
| constant-only writes after fold  | 1326 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 831 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2070
```

## CSE common sub-expressions

```
    t1 = (v3323 * v3310)
    t2 = (v3331 ^ v3329)
    t3 = (v3333 * v3329)
    t4 = (v3344 >> 0x3c)
    t5 = (v3353 >> 0x20)
    t6 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
    t7 = (v3362 ^ v3340)
    t8 = (v3387 * v3329)
    t9 = (v3400 ^ v3398)
   t10 = (v3402 * v3398)
   t11 = (v3413 >> 0x3c)
   t12 = (v3422 >> 0x20)
   t13 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t14 = (v3431 ^ v3409)
   t15 = (v3438 * v3398)
   t16 = (v3394 ^ v3445)
   t17 = (v3460 ^ v3458)
   t18 = (v3473 * v3458)
   t19 = (v3484 >> 0x3c)
   t20 = (v3493 >> 0x20)
   t21 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t22 = (v3509 ^ v3449)
   t23 = (v3502 ^ v3480)
   t24 = (v3531 * v3458)
   t25 = (v3538 ^ v3456)
   t26 = (v3562 ^ v3560)
   t27 = (v3564 * v3560)
   t28 = (v3575 >> 0x3c)
   t29 = (v3584 >> 0x20)
   t30 = (v3586 >> (zext<64>(extract<7:0>(v3577)) & 0x3f))
   t31 = (v3600 ^ v3542)
   t32 = (v3593 ^ v3571)
   t33 = (v3622 * v3560)
   t34 = (v3629 ^ v3456)
   t35 = (v3640 ^ v3633)
   t36 = (v3609 | v3518)
   t37 = (v3686 | v3642)
   t38 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t39 = (v3713 ^ v3711)
   t40 = (v3717 * v3711)
   t41 = (v3728 >> 0x3c)
   t42 = (v3737 >> 0x20)
   t43 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t44 = (v3746 ^ v3724)
   t45 = (v3762 ^ v3760)
   t46 = (v3764 * v3760)
   t47 = (v3775 >> 0x3c)
   t48 = (v3784 >> 0x20)
   t49 = (v3786 >> (zext<64>(extract<7:0>(v3777)) & 0x3f))
   t50 = (v3753 * v3711)
   t51 = (v3793 ^ v3771)
   t52 = (v3804 * v3760)
   t53 = (v3800 ^ v3811)
   t54 = (v3824 ^ v3822)
   t55 = (v3837 * v3822)
   t56 = (v3848 >> 0x3c)
   t57 = (v3857 >> 0x20)
   t58 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t59 = (v3873 ^ v3815)
   t60 = (v3866 ^ v3844)
   t61 = (v3882 * v3822)
   t62 = (v3889 ^ v3811)
   t63 = (v3911 ^ v3893)
   t64 = (v3913 | v3875)
   t65 = (v3929 ^ v3927)
   t66 = (v3931 * v3927)
   t67 = (v3942 >> 0x3c)
   t68 = (v3951 >> 0x20)
   t69 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t70 = (v3960 ^ v3938)
   t71 = (v3967 * v3927)
   t72 = (v3974 ^ v3811)
   t73 = (v3985 ^ v3978)
   t74 = zext<?>(v3994)
   t75 = (v3987 | v3920)
   t76 = concat(0x0, ((v4038 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4229)
   t78 = (v4475 | v4468)
   t79 = (v4488 | v3995)
   t80 = (v4513 * v4506)
   t81 = (v4519 + v4515)
   t82 = (v4529 * v4506)
   t83 = (v4535 + v4531)
   t84 = (v4556 | v4409)
   t85 = (v4563 | v3995)
   t86 = (v4577 * v4570)
   t87 = (v4583 + v4579)
   t88 = (v4624 + v2051)
   t89 = (v4521 * v2053)
   t90 = -(v4593)
   t91 = (v4696 + v4662)
   t92 = (v5099 * v5095)
   t93 = (v5107 * v4593)
   t94 = (v5125 + v5101)
   t95 = (v5152 * v4593)
   t96 = (v5154 + v5101)
   t97 = (v5166 * v5097)
   t98 = (v5158 - v5148)
   t99 = (v5148 + v5168)
  t100 = (v5321 ^ v5319)
  t101 = (v5323 * v5319)
  t102 = (v5334 >> 0x3c)
  t103 = (v5343 >> 0x20)
  t104 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t105 = (v5352 ^ v5330)
  t106 = (v5377 * v5319)
  t107 = (v5384 ^ v3456)
  t108 = (v5444 - v5436)
  t109 = (v5454 + v5446)
  t110 = (v5456 * v5464)
  t111 = (v5472 ^ v5470)
  t112 = (v5474 * v5470)
  t113 = (v5485 >> 0x3c)
  t114 = (v5494 >> 0x20)
  t115 = (v5496 >> (zext<64>(extract<7:0>(v5487)) & 0x3f))
  t116 = (v5466 + v5436)
  t117 = (v5503 ^ v5481)
  t118 = (v5518 * v5470)
  t119 = (v5525 ^ v3811)
  t120 = (v5536 - v5510)
  t121 = (v5550 - v5510)
  t122 = (v5552 - v5546)
  t123 = (v5568 + v5560)
  t124 = (v5570 * v5634)
  t125 = (v5546 + v5636)
  t126 = (v5640 + v5510)
  t127 = (v5650 - v5510)
  t128 = (v5652 - v5546)
  t129 = (v5660 - v5636)
  t130 = (v5676 - v5642)
  t131 = (v5700 + v5692)
  t132 = (v5642 + v4849)
  t133 = (v5726 + v5718)
  t134 = (v5761 * v5763)
  t135 = (v5769 | v5430)
  t136 = (v5778 * v5763)
  t137 = (v5786 * v5782)
  t138 = (v5788 + v5765)
  t139 = (v5800 * v5782)
  t140 = (v5808 * v5763)
  t141 = (v5763 * v5806)
  t142 = (v5810 + v5802)
  t143 = (v5818 + v5802)
  t144 = (v5634 | v4411)
  t145 = (v5826 * v5844)
  t146 = (v5792 + v5851)
  t147 = (v5842 - v5851)
  t148 = (v5901 | v4409)
  t149 = (v4862 - v5910)
  t150 = (v5928 * v4905)
  t151 = (v5930 - v5910)
  t152 = (v5942 * v5780)
  t153 = (v5958 + v5966)
  t154 = (v5950 - v5966)
  t155 = (v5978 * v5903)
  t156 = (v5986 + v5970)
  t157 = (v4877 - v5998)
  t158 = (v6016 * v6014)
  t159 = (v6022 * v5780)
  t160 = (v6038 + v6057)
  t161 = (v6030 - v6057)
  t162 = (v6069 * v5903)
  t163 = (v6077 + v6061)
  t164 = (v6114 * v5910)
  t165 = (v6120 + v6116)
  t166 = (v6122 * v5780)
  t167 = (v6106 + v6130)
  t168 = (v6144 - v6142)
  t169 = (v6146 * v5903)
  t170 = (v6154 + v6134)
  t171 = (v6166 | v3511)
  t172 = concat(extract<63:8>(v6142), 0x0)
  t173 = (v6168 | v3602)
  t174 = concat(extract<63:8>(v5893), ((v6193 == 0) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v5893), (((v6193 == 0) ? 0x1 : 0x0) & 0x14))
  t176 = (v6276 * v5910)
  t177 = (v6291 | v3995)
  t178 = (v6298 * v4044)
  t179 = (v6311 * v6305)
  t180 = (v6305 * v6322)
  t181 = (v6324 + v4628)
  t182 = (v6338 * v6336)
  t183 = (v6346 * v6336)
  t184 = (v6359 * v6340)
  t185 = (v6361 + v6357)
  t186 = (v6328 * v6373)
  t187 = (v6365 * v6373)
  t188 = zext<?>(v6384)
  t189 = (v6373 | v6385)
  t190 = (v6278 * v6387)
  t191 = (v6394 + v6116)
  t192 = (v6417 * v3310)
  t193 = (v6419 * v6387)
  t194 = (v6423 + v3325)
  t195 = (v6318 + v6455)
  t196 = (v6375 + v6459)
  t197 = (v5844 | v6385)
  t198 = (v6486 * v6493)
  t199 = (v6499 * v6495)
  t200 = (v6501 + v5125)
  t201 = (v6513 * v6493)
  t202 = (v6495 * v6519)
  t203 = (v6521 + v6515)
  t204 = (v6199 - v6453)
  t205 = (v6589 * v6387)
  t206 = (v6591 + v6595)
  t207 = (v6597 + 0x1)
  t208 = (v6605 * v4892)
  t209 = (v6653 * v6340)
  t210 = (v6655 + v5168)
  t211 = (v6379 + v6659)
  t212 = (v6701 - v6699)
  t213 = (v6711 + v6703)
  t214 = (v6713 * v6721)
  t215 = (v6723 + v6699)
  t216 = (v6735 - v6727)
  t217 = (v5529 - v6727)
  t218 = (v6751 - v6747)
  t219 = (v6767 + v6759)
  t220 = (v6769 * v6777)
  t221 = (v6747 + v6779)
  t222 = (v6785 - v6783)
  t223 = (v6787 - v6727)
  t224 = (v5627 - v6727)
  t225 = (v6803 - v6747)
  t226 = (v6811 - v6779)
  t227 = (v6841 + v6833)
  t228 = (v6727 + v4849)
  t229 = (v6851 + v6783)
  t230 = (v6875 + v6867)
  t231 = (v6940 * v6721)
  t232 = (v6930 - v6948)
  t233 = (v6960 + v6952)
  t234 = (v6952 - v6970)
  t235 = (v6974 + v6982)
  t236 = (v6984 * v6777)
  t237 = (v6974 - v6986)
  t238 = (v6998 + v6990)
  t239 = (v7012 + v6982)
  t240 = (v7032 + v6948)
  t241 = (v7040 + v6970)
  t242 = (v7048 + v6986)
  t243 = (v7080 + v7072)
  t244 = (v7082 + v5742)
  t245 = (v7141 ^ v7139)
  t246 = concat(0x0, (((~(v7175) & ~(v7179)) == 1) ? 0x1 : 0x0))
  t247 = (v7196 - v7143)
  t248 = (v7234 + v7226)
  t249 = (v7236 * v7181)
  t250 = concat(0x0, (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t251 = (v7280 ^ v7139)
  t252 = (v7282 - v7143)
  t253 = (v7289 - v7244)
  t254 = (v7305 + v7297)
  t255 = (v7307 * v7267)
  t256 = (v7143 + v7137)
  t257 = (v7319 + v7244)
  t258 = (v7327 + v7315)
  t259 = (v7343 ^ v7139)
  t260 = (v7352 + v7345)
  t261 = (v7375 ^ v7373)
  t262 = (v7377 * v7373)
  t263 = (v7388 >> 0x3c)
  t264 = (v7397 >> 0x20)
  t265 = (v7399 >> (zext<64>(extract<7:0>(v7390)) & 0x3f))
  t266 = (v7415 ^ v7413)
  t267 = (v7417 * v7413)
  t268 = (v7428 >> 0x3c)
  t269 = (v7437 >> 0x20)
  t270 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
  t271 = (v7406 ^ v7384)
  t272 = (v7453 * v7373)
  t273 = (v7446 ^ v7424)
  t274 = (v7464 * v7413)
  t275 = (v7471 ^ v7460)
  t276 = (v7482 ^ v7475)
  t277 = (v7515 ^ v7502)
  t278 = (v7517 * v7502)
  t279 = (v7528 >> 0x3c)
  t280 = (v7537 >> 0x20)
  t281 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
  t282 = (v7546 ^ v7524)
  t283 = (v7553 * v7502)
  t284 = (v7560 ^ v7460)
  t285 = (v7571 ^ v7564)
  t286 = (v7582 ^ v7580)
  t287 = (v7584 * v7580)
  t288 = (v7595 >> 0x3c)
  t289 = (v7604 >> 0x20)
  t290 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
  t291 = (v7613 ^ v7591)
  t292 = (v7620 * v7580)
  t293 = (v7627 ^ v7460)
  t294 = (v7642 ^ v7640)
  t295 = (v7646 * v7640)
  t296 = (v7657 >> 0x3c)
  t297 = (v7666 >> 0x20)
  t298 = (v7668 >> (zext<64>(extract<7:0>(v7659)) & 0x3f))
  t299 = (v7682 ^ v7631)
  t300 = (v7675 ^ v7653)
  t301 = (v7691 * v7640)
  t302 = (v7704 ^ v7702)
  t303 = (v7706 * v7702)
  t304 = (v7717 >> 0x3c)
  t305 = (v7726 >> 0x20)
  t306 = (v7728 >> (zext<64>(extract<7:0>(v7719)) & 0x3f))
  t307 = (v7735 ^ v7713)
  t308 = (v7742 * v7702)
  t309 = (v7749 ^ v7698)
  t310 = (v7775 ^ v7760)
  t311 = (v7790 * v7760)
  t312 = (v7801 >> 0x3c)
  t313 = (v7810 >> 0x20)
  t314 = (v7812 >> (zext<64>(extract<7:0>(v7803)) & 0x3f))
  t315 = (v7826 ^ v7753)
  t316 = (v7819 ^ v7797)
  t317 = (v7835 * v7760)
  t318 = (v7842 ^ v7698)
  t319 = (v7864 ^ v7846)
  t320 = (v7873 ^ v6570)
  t321 = zext<?>(v7895)
  t322 = concat(extract<63:8>(v7896), (extract<7:0>(v7893) & (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0)))
  t323 = (v7866 | v7828)
  t324 = concat(extract<63:8>(v7907), ((v7912 == 1) ? 0x1 : 0x0))
  t325 = (v7777 ^ v7916)
  t326 = (v7918 * v7916)
  t327 = (v7929 >> 0x3c)
  t328 = (v7938 >> 0x20)
  t329 = (v7940 >> (zext<64>(extract<7:0>(v7931)) & 0x3f))
  t330 = (v7947 ^ v7925)
  t331 = (v7954 * v7916)
  t332 = concat(extract<63:8>(v7907), (((v7912 == 1) ? 0x1 : 0x0) & (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0)))
  t333 = (v7961 ^ v7698)
  t334 = concat(0x0, ((v7987 == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v7994)
  t336 = zext<?>(v7997)
  t337 = (v7573 | v7484)
  t338 = zext<?>(v8025)
  t339 = concat(extract<63:8>(v8026), ~(extract<7:0>(v7893)))
  t340 = zext<?>(v8031)
  t341 = (v8045 | v8032)
  t342 = concat(extract<63:8>(v7925), ((v7154 == 1) ? 0x1 : 0x0))
  t343 = concat(extract<63:8>(v8026), (~(extract<7:0>(v7893)) | ((v7154 == 1) ? 0x1 : 0x0)))
  t344 = (v8018 | v7684)
  t345 = concat(0x0, ((v8086 == 1) ? 0x1 : 0x0))
  t346 = concat(0x0, ((v8086 == 0) ? 0x1 : 0x0))
  t347 = concat(0x0, (((v8086 == 0) ? 0x1 : 0x0) | ((v7154 == 1) ? 0x1 : 0x0)))
  t348 = zext<?>(v8110)
  t349 = concat(0x0, ((((v8086 == 0) ? 0x1 : 0x0) | ((v7154 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v7893)) | ((v7154 == 1) ? 0x1 : 0x0))))
  t350 = zext<?>(v8121)
  t351 = (v8122 | v8047)
  t352 = (v8142 * v8124)
  t353 = (v8148 + v8144)
  t354 = (v8150 * v6612)
  t355 = (v8270 ^ v7893)
  t356 = (v8279 - v8272)
  t357 = (v8289 + v8281)
  t358 = concat(extract<63:8>(v8111), (((v7154 == 1) ? 0x1 : 0x0) | (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0)))
  t359 = zext<?>(v8307)
  t360 = (v8291 * v8308)
  t361 = (v8272 + v8314)
  t362 = (v8316 + v8310)
  t363 = (v8332 ^ v7893)
  t364 = (v8341 ^ v7893)
  t365 = (v8343 - v8334)
  t366 = (v8369 + v8361)
  t367 = (v8371 * v8379)
  t368 = (v8385 ^ v7893)
  t369 = (v8387 - v8334)
  t370 = (v8394 - v8381)
  t371 = (v8410 + v8402)
  t372 = (v8412 * v7898)
  t373 = (v8334 + v8314)
  t374 = (v8424 + v8381)
  t375 = (v8472 + v8420)
  t376 = (v8895 ^ v8893)
  t377 = (v8897 * v8893)
  t378 = (v8908 >> 0x3c)
  t379 = (v8917 >> 0x20)
  t380 = (v8919 >> (zext<64>(extract<7:0>(v8910)) & 0x3f))
  t381 = zext<?>(v8937)
  t382 = zext<?>(v8947)
  t383 = (v8926 ^ v8904)
  t384 = (v8955 * v8893)
  t385 = (v8962 ^ v7460)
  t386 = (v8979 * v8938)
  t387 = (v8966 - v8991)
  t388 = (v9007 + v8999)
  t389 = (v9009 * v8948)
  t390 = (v9021 - v8991)
  t391 = (v9023 - v9017)
  t392 = (v9041 ^ v9039)
  t393 = (v9043 * v9039)
  t394 = (v9054 >> 0x3c)
  t395 = (v9063 >> 0x20)
  t396 = (v9065 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t397 = (v9072 ^ v9050)
  t398 = (v9079 * v9039)
  t399 = (v9086 ^ v7698)
  t400 = (v9031 * v9097)
  t401 = (v9103 - v8991)
  t402 = (v9105 - v9017)
  t403 = (v9113 - v9099)
  t404 = (v9129 + v9121)
  t405 = (v8991 + v8175)
  t406 = (v9139 + v9017)
  t407 = (v9147 + v9099)
  t408 = (v9163 + v9155)
  t409 = (v9131 * v7998)
  t410 = (v9165 + v9173)
  t411 = (v9196 | v9097)
  t412 = (v8654 | v9198)
  t413 = (v9212 | v9205)
  t414 = (v9219 | v8948)
  t415 = (v9252 * v8938)
  t416 = -(v9260)
  t417 = (v9272 + v9264)
  t418 = (v9274 * v8948)
  t419 = (v9286 | v8938)
  t420 = (v9317 * v9297)
  t421 = (v9329 * v9288)
  t422 = (v9309 + v9337)
  t423 = -(v9337)
  t424 = (v9349 * v8047)
  t425 = (v9357 + v9341)
  t426 = (v9431 * v9288)
  t427 = -(v9439)
  t428 = (v9443 - v9439)
  t429 = (v9459 * v8032)
  t430 = (v9467 - v9483)
  t431 = (v9475 + v9483)
  t432 = (v9487 * v9503)
  t433 = (v9495 + v9505)
  t434 = (v9578 * v9503)
  t435 = (v9626 * v8124)
  t436 = (v9538 | v9586)
  t437 = (v9664 * v9657)
  t438 = (v9670 + v9666)
  t439 = (v9090 - v9695)
  t440 = (v9705 + v9697)
  t441 = (v9695 + v8175)
  t442 = (v9723 + v9715)
  t443 = (v9707 * v9586)
  t444 = (v9725 + v9733)
  t445 = (v9264 - v9282)
  t446 = (v9772 + v9764)
  t447 = (v9774 * v8032)
  t448 = (v9764 - v9782)
  t449 = (v9794 + v9786)
  t450 = (v9796 * v9586)
  t451 = (v9260 + v9756)
  t452 = (v9808 + v9282)
  t453 = (v9816 + v9782)
  t454 = (v9824 + v9804)
  t455 = (v9840 + v9832)
  t456 = (v9842 + v9177)
  t457 = (v10036 * v10034)
  t458 = (v10042 >> 0x20)
  t459 = (v10051 >> 0x3c)
  t460 = (v10044 >> (zext<64>(extract<7:0>(v10053)) & 0x3f))
  t461 = (v10060 ^ v10038)
  t462 = (v10069 * v10034)
  t463 = (v10076 ^ v10032)
  t464 = (v10087 * v10080)
  t465 = -(v10089)
  t466 = (v10105 * v10080)
  t467 = -(v10107)
  t468 = (v10123 * v10080)
  t469 = -(v10125)
  t470 = (v10141 * v10080)
  t471 = (v10147 ^ v10032)
  t472 = (v10149 ^ v10143)
  t473 = (v10163 * v10080)
  t474 = (v10169 - v10165)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2050)
  t483 = extract<55:48>(v2050)
  t484 = extract<47:40>(v2050)
  t485 = extract<39:32>(v2050)
  t486 = extract<31:24>(v2050)
  t487 = extract<23:16>(v2050)
  t488 = extract<15:8>(v2050)
  t489 = extract<63:56>(v2056)
  t490 = extract<55:48>(v2056)
  t491 = extract<47:40>(v2056)
  t492 = extract<39:32>(v2056)
  t493 = extract<31:24>(v2056)
  t494 = extract<23:16>(v2056)
  t495 = extract<15:8>(v2056)
  t496 = extract<63:56>(v2048)
  t497 = extract<55:48>(v2048)
  t498 = extract<47:40>(v2048)
  t499 = extract<39:32>(v2048)
  t500 = extract<31:24>(v2048)
  t501 = extract<23:16>(v2048)
  t502 = extract<15:8>(v2048)
  t503 = extract<63:56>(v2049)
  t504 = extract<55:48>(v2049)
  t505 = extract<47:40>(v2049)
  t506 = extract<39:32>(v2049)
  t507 = extract<31:24>(v2049)
  t508 = extract<23:16>(v2049)
  t509 = extract<15:8>(v2049)
  t510 = extract<63:56>(v2055)
  t511 = extract<55:48>(v2055)
  t512 = extract<47:40>(v2055)
  t513 = extract<39:32>(v2055)
  t514 = extract<31:24>(v2055)
  t515 = extract<23:16>(v2055)
  t516 = extract<15:8>(v2055)
  t517 = extract<63:56>(v2054)
  t518 = extract<55:48>(v2054)
  t519 = extract<47:40>(v2054)
  t520 = extract<39:32>(v2054)
  t521 = extract<31:24>(v2054)
  t522 = extract<23:16>(v2054)
  t523 = extract<15:8>(v2054)
  t524 = extract<63:56>(v2051)
  t525 = extract<55:48>(v2051)
  t526 = extract<47:40>(v2051)
  t527 = extract<39:32>(v2051)
  t528 = extract<31:24>(v2051)
  t529 = extract<23:16>(v2051)
  t530 = extract<15:8>(v2051)
  t531 = extract<63:56>(v2247)
  t532 = extract<55:48>(v2247)
  t533 = extract<47:40>(v2247)
  t534 = extract<39:32>(v2247)
  t535 = extract<31:24>(v2247)
  t536 = extract<23:16>(v2247)
  t537 = extract<15:8>(v2247)
  t538 = extract<63:56>(v2058)
  t539 = extract<55:48>(v2058)
  t540 = extract<47:40>(v2058)
  t541 = extract<39:32>(v2058)
  t542 = extract<31:24>(v2058)
  t543 = extract<23:16>(v2058)
  t544 = extract<15:8>(v2058)
  t545 = extract<63:56>(v2053)
  t546 = extract<55:48>(v2053)
  t547 = extract<47:40>(v2053)
  t548 = extract<39:32>(v2053)
  t549 = extract<31:24>(v2053)
  t550 = extract<23:16>(v2053)
  t551 = extract<15:8>(v2053)
  t552 = extract<63:56>(v2057)
  t553 = extract<55:48>(v2057)
  t554 = extract<47:40>(v2057)
  t555 = extract<39:32>(v2057)
  t556 = extract<31:24>(v2057)
  t557 = extract<23:16>(v2057)
  t558 = extract<15:8>(v2057)
  t559 = extract<63:56>(v3310)
  t560 = extract<55:48>(v3310)
  t561 = extract<47:40>(v3310)
  t562 = extract<39:32>(v3310)
  t563 = extract<31:24>(v3310)
  t564 = extract<23:16>(v3310)
  t565 = extract<15:8>(v3310)
  t566 = extract<63:56>(v3325)
  t567 = extract<55:48>(v3325)
  t568 = extract<47:40>(v3325)
  t569 = extract<39:32>(v3325)
  t570 = extract<31:24>(v3325)
  t571 = extract<23:16>(v3325)
  t572 = extract<15:8>(v3325)
  t573 = extract<63:56>(v3511)
  t574 = extract<55:48>(v3511)
  t575 = extract<47:40>(v3511)
  t576 = extract<39:32>(v3511)
  t577 = extract<31:24>(v3511)
  t578 = extract<23:16>(v3511)
  t579 = extract<15:8>(v3511)
  t580 = extract<63:56>(v3456)
  t581 = extract<55:48>(v3456)
  t582 = extract<47:40>(v3456)
  t583 = extract<39:32>(v3456)
  t584 = extract<31:24>(v3456)
  t585 = extract<23:16>(v3456)
  t586 = extract<15:8>(v3456)
  t587 = extract<63:56>(v3602)
  t588 = extract<55:48>(v3602)
  t589 = extract<47:40>(v3602)
  t590 = extract<39:32>(v3602)
  t591 = extract<31:24>(v3602)
  t592 = extract<23:16>(v3602)
  t593 = extract<15:8>(v3602)
  t594 = extract<63:56>(v3642)
  t595 = extract<55:48>(v3642)
  t596 = extract<47:40>(v3642)
  t597 = extract<39:32>(v3642)
  t598 = extract<31:24>(v3642)
  t599 = extract<23:16>(v3642)
  t600 = extract<15:8>(v3642)
  t601 = extract<63:56>(v3715)
  t602 = extract<55:48>(v3715)
  t603 = extract<47:40>(v3715)
  t604 = extract<39:32>(v3715)
  t605 = extract<31:24>(v3715)
  t606 = extract<23:16>(v3715)
  t607 = extract<15:8>(v3715)
  t608 = extract<63:56>(v3811)
  t609 = extract<55:48>(v3811)
  t610 = extract<47:40>(v3811)
  t611 = extract<39:32>(v3811)
  t612 = extract<31:24>(v3811)
  t613 = extract<23:16>(v3811)
  t614 = extract<15:8>(v3811)
  t615 = (extract<31:0>(v3707) & 0x1)
  t616 = (extract<31:0>(v4040) & 0x1)
  t617 = extract<63:56>(v4230)
  t618 = extract<55:48>(v4230)
  t619 = extract<47:40>(v4230)
  t620 = extract<39:32>(v4230)
  t621 = extract<31:24>(v4229)
  t622 = extract<23:16>(v4229)
  t623 = extract<15:8>(v4229)
  t624 = extract<63:56>(v4409)
  t625 = extract<55:48>(v4409)
  t626 = extract<47:40>(v4409)
  t627 = extract<39:32>(v4409)
  t628 = extract<63:56>(v3995)
  t629 = extract<55:48>(v3995)
  t630 = extract<47:40>(v3995)
  t631 = extract<39:32>(v3995)
  t632 = extract<31:24>(v3994)
  t633 = extract<23:16>(v3994)
  t634 = extract<15:8>(v3994)
  t635 = extract<63:56>(v4628)
  t636 = extract<55:48>(v4628)
  t637 = extract<47:40>(v4628)
  t638 = extract<39:32>(v4628)
  t639 = extract<31:24>(v4628)
  t640 = extract<23:16>(v4628)
  t641 = extract<15:8>(v4628)
  t642 = extract<63:56>(v4647)
  t643 = extract<55:48>(v4647)
  t644 = extract<47:40>(v4647)
  t645 = extract<39:32>(v4647)
  t646 = extract<31:24>(v4647)
  t647 = extract<23:16>(v4647)
  t648 = extract<15:8>(v4647)
  t649 = extract<63:56>(v4662)
  t650 = extract<55:48>(v4662)
  t651 = extract<47:40>(v4662)
  t652 = extract<39:32>(v4662)
  t653 = extract<31:24>(v4662)
  t654 = extract<23:16>(v4662)
  t655 = extract<15:8>(v4662)
  t656 = extract<63:56>(v4698)
  t657 = extract<55:48>(v4698)
  t658 = extract<47:40>(v4698)
  t659 = extract<39:32>(v4698)
  t660 = extract<31:24>(v4698)
  t661 = extract<23:16>(v4698)
  t662 = extract<15:8>(v4698)
  t663 = extract<63:56>(v4879)
  t664 = extract<55:48>(v4879)
  t665 = extract<47:40>(v4879)
  t666 = extract<39:32>(v4879)
  t667 = extract<31:24>(v4879)
  t668 = extract<23:16>(v4879)
  t669 = extract<15:8>(v4879)
  t670 = extract<63:56>(v4892)
  t671 = extract<55:48>(v4892)
  t672 = extract<47:40>(v4892)
  t673 = extract<39:32>(v4892)
  t674 = extract<31:24>(v4892)
  t675 = extract<23:16>(v4892)
  t676 = extract<15:8>(v4892)
  t677 = extract<63:56>(v4905)
  t678 = extract<55:48>(v4905)
  t679 = extract<47:40>(v4905)
  t680 = extract<39:32>(v4905)
  t681 = extract<31:24>(v4905)
  t682 = extract<23:16>(v4905)
  t683 = extract<15:8>(v4905)
  t684 = extract<63:56>(v4593)
  t685 = extract<55:48>(v4593)
  t686 = extract<47:40>(v4593)
  t687 = extract<39:32>(v4593)
  t688 = extract<31:24>(v4593)
  t689 = extract<23:16>(v4593)
  t690 = extract<15:8>(v4593)
  t691 = extract<63:56>(v5125)
  t692 = extract<55:48>(v5125)
  t693 = extract<47:40>(v5125)
  t694 = extract<39:32>(v5125)
  t695 = extract<31:24>(v5125)
  t696 = extract<23:16>(v5125)
  t697 = extract<15:8>(v5125)
  t698 = extract<63:56>(v5168)
  t699 = extract<55:48>(v5168)
  t700 = extract<47:40>(v5168)
  t701 = extract<39:32>(v5168)
  t702 = extract<31:24>(v5168)
  t703 = extract<23:16>(v5168)
  t704 = extract<15:8>(v5168)
  t705 = extract<63:56>(v5203)
  t706 = extract<55:48>(v5203)
  t707 = extract<47:40>(v5203)
  t708 = extract<39:32>(v5203)
  t709 = extract<31:24>(v5203)
  t710 = extract<23:16>(v5203)
  t711 = extract<15:8>(v5203)
  t712 = extract<63:56>(v5388)
  t713 = extract<55:48>(v5388)
  t714 = extract<47:40>(v5388)
  t715 = extract<39:32>(v5388)
  t716 = extract<31:24>(v5388)
  t717 = extract<23:16>(v5388)
  t718 = extract<15:8>(v5388)
  t719 = extract<63:56>(v5742)
  t720 = extract<55:48>(v5742)
  t721 = extract<47:40>(v5742)
  t722 = extract<39:32>(v5742)
  t723 = extract<31:24>(v5742)
  t724 = extract<23:16>(v5742)
  t725 = extract<15:8>(v5742)
  t726 = extract<63:56>(v5780)
  t727 = extract<55:48>(v5780)
  t728 = extract<47:40>(v5780)
  t729 = extract<39:32>(v5780)
  t730 = extract<31:24>(v5780)
  t731 = extract<23:16>(v5780)
  t732 = extract<15:8>(v5780)
  t733 = extract<63:56>(v5903)
  t734 = extract<55:48>(v5903)
  t735 = extract<47:40>(v5903)
  t736 = extract<39:32>(v5903)
  t737 = extract<31:24>(v5903)
  t738 = extract<23:16>(v5903)
  t739 = extract<15:8>(v5903)
  t740 = extract<63:56>(v6203)
  t741 = extract<55:48>(v6203)
  t742 = extract<47:40>(v6203)
  t743 = extract<39:32>(v6203)
  t744 = extract<31:24>(v6203)
  t745 = extract<23:16>(v6203)
  t746 = extract<15:8>(v6203)
  t747 = extract<63:56>(v5893)
  t748 = extract<55:48>(v5893)
  t749 = extract<47:40>(v5893)
  t750 = extract<39:32>(v5893)
  t751 = extract<31:24>(v5893)
  t752 = extract<23:16>(v5893)
  t753 = extract<15:8>(v5893)
  t754 = extract<63:56>(v5990)
  t755 = extract<55:48>(v5990)
  t756 = extract<47:40>(v5990)
  t757 = extract<39:32>(v5990)
  t758 = extract<31:24>(v5990)
  t759 = extract<23:16>(v5990)
  t760 = extract<15:8>(v5990)
  t761 = extract<63:56>(v6092)
  t762 = extract<55:48>(v6092)
  t763 = extract<47:40>(v6092)
  t764 = extract<39:32>(v6092)
  t765 = extract<31:24>(v6092)
  t766 = extract<23:16>(v6092)
  t767 = extract<15:8>(v6092)
  t768 = extract<63:56>(v6158)
  t769 = extract<55:48>(v6158)
  t770 = extract<47:40>(v6158)
  t771 = extract<39:32>(v6158)
  t772 = extract<31:24>(v6158)
  t773 = extract<23:16>(v6158)
  t774 = extract<15:8>(v6158)
  t775 = (((v6193 == 0) ? 0x1 : 0x0) & 0x14)
  t776 = zext<?>(v6383)
  t777 = extract<63:56>(v6398)
  t778 = extract<55:48>(v6398)
  t779 = extract<47:40>(v6398)
  t780 = extract<39:32>(v6398)
  t781 = extract<31:24>(v6398)
  t782 = extract<23:16>(v6398)
  t783 = extract<15:8>(v6398)
  t784 = extract<63:56>(v6427)
  t785 = extract<55:48>(v6427)
  t786 = extract<47:40>(v6427)
  t787 = extract<39:32>(v6427)
  t788 = extract<31:24>(v6427)
  t789 = extract<23:16>(v6427)
  t790 = extract<15:8>(v6427)
  t791 = extract<63:56>(v6467)
  t792 = extract<55:48>(v6467)
  t793 = extract<47:40>(v6467)
  t794 = extract<39:32>(v6467)
  t795 = extract<31:24>(v6467)
  t796 = extract<23:16>(v6467)
  t797 = extract<15:8>(v6467)
  t798 = extract<63:56>(v6539)
  t799 = extract<55:48>(v6539)
  t800 = extract<47:40>(v6539)
  t801 = extract<39:32>(v6539)
  t802 = extract<31:24>(v6539)
  t803 = extract<23:16>(v6539)
  t804 = extract<15:8>(v6539)
  t805 = extract<63:56>(v6612)
  t806 = extract<55:48>(v6612)
  t807 = extract<47:40>(v6612)
  t808 = extract<39:32>(v6612)
  t809 = extract<31:24>(v6612)
  t810 = extract<23:16>(v6612)
  t811 = extract<15:8>(v6612)
  t812 = extract<63:56>(v6627)
  t813 = extract<55:48>(v6627)
  t814 = extract<47:40>(v6627)
  t815 = extract<39:32>(v6627)
  t816 = extract<31:24>(v6627)
  t817 = extract<23:16>(v6627)
  t818 = extract<15:8>(v6627)
  t819 = extract<63:56>(v6667)
  t820 = extract<55:48>(v6667)
  t821 = extract<47:40>(v6667)
  t822 = extract<39:32>(v6667)
  t823 = extract<31:24>(v6667)
  t824 = extract<23:16>(v6667)
  t825 = extract<15:8>(v6667)
  t826 = extract<63:56>(v6891)
  t827 = extract<55:48>(v6891)
  t828 = extract<47:40>(v6891)
  t829 = extract<39:32>(v6891)
  t830 = extract<31:24>(v6891)
  t831 = extract<23:16>(v6891)
  t832 = extract<15:8>(v6891)
  t833 = extract<63:56>(v7108)
  t834 = extract<55:48>(v7108)
  t835 = extract<47:40>(v7108)
  t836 = extract<39:32>(v7108)
  t837 = extract<31:24>(v7108)
  t838 = extract<23:16>(v7108)
  t839 = extract<15:8>(v7108)
  t840 = (v7139 - v7150)
  t841 = (v7139 - v7164)
  t842 = (v7139 - v7248)
  t843 = extract<63:56>(v7354)
  t844 = extract<55:48>(v7354)
  t845 = extract<47:40>(v7354)
  t846 = extract<39:32>(v7354)
  t847 = extract<31:24>(v7354)
  t848 = extract<23:16>(v7354)
  t849 = extract<15:8>(v7354)
  t850 = extract<63:56>(v7484)
  t851 = extract<55:48>(v7484)
  t852 = extract<47:40>(v7484)
  t853 = extract<39:32>(v7484)
  t854 = extract<31:24>(v7484)
  t855 = extract<23:16>(v7484)
  t856 = extract<15:8>(v7484)
  t857 = extract<63:56>(v7135)
  t858 = extract<55:48>(v7135)
  t859 = extract<47:40>(v7135)
  t860 = extract<39:32>(v7135)
  t861 = extract<31:24>(v7135)
  t862 = extract<23:16>(v7135)
  t863 = extract<15:8>(v7135)
  t864 = extract<63:56>(v7644)
  t865 = extract<55:48>(v7644)
  t866 = extract<47:40>(v7644)
  t867 = extract<39:32>(v7644)
  t868 = extract<31:24>(v7644)
  t869 = extract<23:16>(v7644)
  t870 = extract<15:8>(v7644)
  t871 = extract<63:56>(v7698)
  t872 = extract<55:48>(v7698)
  t873 = extract<47:40>(v7698)
  t874 = extract<39:32>(v7698)
  t875 = extract<31:24>(v7698)
  t876 = extract<23:16>(v7698)
  t877 = extract<15:8>(v7698)
  t878 = extract<63:56>(v7875)
  t879 = extract<55:48>(v7875)
  t880 = extract<47:40>(v7875)
  t881 = extract<39:32>(v7875)
  t882 = extract<31:24>(v7875)
  t883 = extract<23:16>(v7875)
  t884 = extract<15:8>(v7875)
  t885 = extract<31:0>(v7893)
  t886 = (v7972 - v7979)
  t887 = (((v7912 == 1) ? 0x1 : 0x0) & (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v7993)
  t889 = (extract<31:0>(v7991) & v7994)
  t890 = extract<63:56>(v7998)
  t891 = extract<55:48>(v7998)
  t892 = extract<47:40>(v7998)
  t893 = extract<39:32>(v7998)
  t894 = extract<31:24>(v7997)
  t895 = extract<23:16>(v7997)
  t896 = extract<15:8>(v7997)
  t897 = (extract<7:0>(v7893) & (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t898 = zext<?>(v8030)
  t899 = extract<63:56>(v8032)
  t900 = extract<55:48>(v8032)
  t901 = extract<47:40>(v8032)
  t902 = extract<39:32>(v8032)
  t903 = extract<31:24>(v8031)
  t904 = extract<23:16>(v8031)
  t905 = extract<15:8>(v8031)
  t906 = extract<63:56>(v8047)
  t907 = extract<55:48>(v8047)
  t908 = extract<47:40>(v8047)
  t909 = extract<39:32>(v8047)
  t910 = extract<31:24>(v8047)
  t911 = extract<23:16>(v8047)
  t912 = extract<15:8>(v8047)
  t913 = extract<31:0>(v8065)
  t914 = ((((v8086 == 0) ? 0x1 : 0x0) | ((v7154 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v7893)) | ((v7154 == 1) ? 0x1 : 0x0)))
  t915 = zext<?>(v8120)
  t916 = extract<63:56>(v8124)
  t917 = extract<55:48>(v8124)
  t918 = extract<47:40>(v8124)
  t919 = extract<39:32>(v8124)
  t920 = extract<31:24>(v8124)
  t921 = extract<23:16>(v8124)
  t922 = extract<15:8>(v8124)
  t923 = extract<63:56>(v8160)
  t924 = extract<55:48>(v8160)
  t925 = extract<47:40>(v8160)
  t926 = extract<39:32>(v8160)
  t927 = extract<31:24>(v8160)
  t928 = extract<23:16>(v8160)
  t929 = extract<15:8>(v8160)
  t930 = extract<63:56>(v8175)
  t931 = extract<55:48>(v8175)
  t932 = extract<47:40>(v8175)
  t933 = extract<39:32>(v8175)
  t934 = extract<31:24>(v8175)
  t935 = extract<23:16>(v8175)
  t936 = extract<15:8>(v8175)
  t937 = extract<63:56>(v8188)
  t938 = extract<55:48>(v8188)
  t939 = extract<47:40>(v8188)
  t940 = extract<39:32>(v8188)
  t941 = extract<31:24>(v8188)
  t942 = extract<23:16>(v8188)
  t943 = extract<15:8>(v8188)
  t944 = extract<63:56>(v8214)
  t945 = extract<55:48>(v8214)
  t946 = extract<47:40>(v8214)
  t947 = extract<39:32>(v8214)
  t948 = extract<31:24>(v8214)
  t949 = extract<23:16>(v8214)
  t950 = extract<15:8>(v8214)
  t951 = extract<63:56>(v8227)
  t952 = extract<55:48>(v8227)
  t953 = extract<47:40>(v8227)
  t954 = extract<39:32>(v8227)
  t955 = extract<31:24>(v8227)
  t956 = extract<23:16>(v8227)
  t957 = extract<15:8>(v8227)
  t958 = extract<63:56>(v8240)
  t959 = extract<55:48>(v8240)
  t960 = extract<47:40>(v8240)
  t961 = extract<39:32>(v8240)
  t962 = extract<31:24>(v8240)
  t963 = extract<23:16>(v8240)
  t964 = extract<15:8>(v8240)
  t965 = (((v7154 == 1) ? 0x1 : 0x0) | (((~(v7259) & ~(v7263)) == 1) ? 0x1 : 0x0))
  t966 = zext<?>(v8306)
  t967 = extract<63:56>(v7893)
  t968 = extract<55:48>(v7893)
  t969 = extract<47:40>(v7893)
  t970 = extract<39:32>(v7893)
  t971 = extract<31:24>(v7893)
  t972 = extract<23:16>(v7893)
  t973 = extract<15:8>(v7893)
  t974 = extract<63:56>(v8812)
  t975 = extract<55:48>(v8812)
  t976 = extract<47:40>(v8812)
  t977 = extract<39:32>(v8812)
  t978 = extract<31:24>(v8812)
  t979 = extract<23:16>(v8812)
  t980 = extract<15:8>(v8812)
  t981 = (extract<31:0>(v8935) & extract<31:0>(v8933))
  t982 = (extract<31:0>(v8945) & extract<31:0>(v8933))
  t983 = extract<63:56>(v9177)
  t984 = extract<55:48>(v9177)
  t985 = extract<47:40>(v9177)
  t986 = extract<39:32>(v9177)
  t987 = extract<31:24>(v9177)
  t988 = extract<23:16>(v9177)
  t989 = extract<15:8>(v9177)
  t990 = extract<63:56>(v9226)
  t991 = extract<55:48>(v9226)
  t992 = extract<47:40>(v9226)
  t993 = extract<39:32>(v9226)
  t994 = extract<31:24>(v9226)
  t995 = extract<23:16>(v9226)
  t996 = extract<15:8>(v9226)
  t997 = extract<63:56>(v9371)
  t998 = extract<55:48>(v9371)
  t999 = extract<47:40>(v9371)
  t1000 = extract<39:32>(v9371)
  t1001 = extract<31:24>(v9371)
  t1002 = extract<23:16>(v9371)
  t1003 = extract<15:8>(v9371)
  t1004 = extract<63:56>(v9361)
  t1005 = extract<55:48>(v9361)
  t1006 = extract<47:40>(v9361)
  t1007 = extract<39:32>(v9361)
  t1008 = extract<31:24>(v9361)
  t1009 = extract<23:16>(v9361)
  t1010 = extract<15:8>(v9361)
  t1011 = extract<63:56>(v9509)
  t1012 = extract<55:48>(v9509)
  t1013 = extract<47:40>(v9509)
  t1014 = extract<39:32>(v9509)
  t1015 = extract<31:24>(v9509)
  t1016 = extract<23:16>(v9509)
  t1017 = extract<15:8>(v9509)
  t1018 = extract<63:56>(v9592)
  t1019 = extract<55:48>(v9592)
  t1020 = extract<47:40>(v9592)
  t1021 = extract<39:32>(v9592)
  t1022 = extract<31:24>(v9592)
  t1023 = extract<23:16>(v9592)
  t1024 = extract<15:8>(v9592)
  t1025 = extract<63:56>(v9611)
  t1026 = extract<55:48>(v9611)
  t1027 = extract<47:40>(v9611)
  t1028 = extract<39:32>(v9611)
  t1029 = extract<31:24>(v9611)
  t1030 = extract<23:16>(v9611)
  t1031 = extract<15:8>(v9611)
  t1032 = extract<63:56>(v9638)
  t1033 = extract<55:48>(v9638)
  t1034 = extract<47:40>(v9638)
  t1035 = extract<39:32>(v9638)
  t1036 = extract<31:24>(v9638)
  t1037 = extract<23:16>(v9638)
  t1038 = extract<15:8>(v9638)
  t1039 = extract<63:56>(v9737)
  t1040 = extract<55:48>(v9737)
  t1041 = extract<47:40>(v9737)
  t1042 = extract<39:32>(v9737)
  t1043 = extract<31:24>(v9737)
  t1044 = extract<23:16>(v9737)
  t1045 = extract<15:8>(v9737)
  t1046 = extract<63:56>(v9908)
  t1047 = extract<55:48>(v9908)
  t1048 = extract<47:40>(v9908)
  t1049 = extract<39:32>(v9908)
  t1050 = extract<31:24>(v9908)
  t1051 = extract<23:16>(v9908)
  t1052 = extract<15:8>(v9908)
  t1053 = extract<63:56>(v9912)
  t1054 = extract<55:48>(v9912)
  t1055 = extract<47:40>(v9912)
  t1056 = extract<39:32>(v9912)
  t1057 = extract<31:24>(v9912)
  t1058 = extract<23:16>(v9912)
  t1059 = extract<15:8>(v9912)
  t1060 = extract<63:56>(v9928)
  t1061 = extract<55:48>(v9928)
  t1062 = extract<47:40>(v9928)
  t1063 = extract<39:32>(v9928)
  t1064 = extract<31:24>(v9928)
  t1065 = extract<23:16>(v9928)
  t1066 = extract<15:8>(v9928)
  t1067 = extract<63:56>(v9886)
  t1068 = extract<55:48>(v9886)
  t1069 = extract<47:40>(v9886)
  t1070 = extract<39:32>(v9886)
  t1071 = extract<31:24>(v9886)
  t1072 = extract<23:16>(v9886)
  t1073 = extract<15:8>(v9886)
  t1074 = extract<63:56>(v9920)
  t1075 = extract<55:48>(v9920)
  t1076 = extract<47:40>(v9920)
  t1077 = extract<39:32>(v9920)
  t1078 = extract<31:24>(v9920)
  t1079 = extract<23:16>(v9920)
  t1080 = extract<15:8>(v9920)
  t1081 = extract<7:0>(v10165)
  t1082 = (0x2 * extract<7:0>(v10165))
  t1083 = (0x3 * extract<7:0>(v10165))
  t1084 = (0x4 * extract<7:0>(v10165))
  t1085 = (0x5 * extract<7:0>(v10165))
  t1086 = (0x6 * extract<7:0>(v10165))
  t1087 = (0x7 * extract<7:0>(v10165))
  t1088 = (0x8 * extract<7:0>(v10165))
  t1089 = (0x9 * extract<7:0>(v10165))
  t1090 = (0xa * extract<7:0>(v10165))
  t1091 = (0xb * extract<7:0>(v10165))
  t1092 = (0xc * extract<7:0>(v10165))
  t1093 = (0xd * extract<7:0>(v10165))
  t1094 = (0xe * extract<7:0>(v10165))
  t1095 = (0xf * extract<7:0>(v10165))
  t1096 = (0x10 * extract<7:0>(v10165))
  t1097 = (0x11 * extract<7:0>(v10165))
  t1098 = (0x12 * extract<7:0>(v10165))
  t1099 = (0x13 * extract<7:0>(v10165))
  t1100 = (0x14 * extract<7:0>(v10165))
  t1101 = (0x15 * extract<7:0>(v10165))
  t1102 = (0x16 * extract<7:0>(v10165))
  t1103 = (0x17 * extract<7:0>(v10165))
  t1104 = (0x18 * extract<7:0>(v10165))
  t1105 = (0x19 * extract<7:0>(v10165))
  t1106 = (0x1a * extract<7:0>(v10165))
  t1107 = (0x1b * extract<7:0>(v10165))
  t1108 = (0x1c * extract<7:0>(v10165))
  t1109 = (0x1d * extract<7:0>(v10165))
  t1110 = (0x1e * extract<7:0>(v10165))
  t1111 = (0x1f * extract<7:0>(v10165))
  t1112 = (0x20 * extract<7:0>(v10165))
  t1113 = (0x21 * extract<7:0>(v10165))
  t1114 = (0x22 * extract<7:0>(v10165))
  t1115 = (0x23 * extract<7:0>(v10165))
  t1116 = (0x24 * extract<7:0>(v10165))
  t1117 = (0x25 * extract<7:0>(v10165))
  t1118 = (0x26 * extract<7:0>(v10165))
  t1119 = (0x27 * extract<7:0>(v10165))
  t1120 = (0x28 * extract<7:0>(v10165))
  t1121 = (0x29 * extract<7:0>(v10165))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c84d87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ea3c2: mov rbp, rsp
    rbp = v2770;

    // 0x1806ea3cc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1806ea3e0: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1806ea3fa: mov r8, rcx
    r8 = v2826;

    // 0x1806ea415: mov rcx, rdx
    rcx = v2792;

    // 0x1806ea449: mov rbx, rcx
    rbx = v2923;

    // 0x1806ea46c: mov rdx, r10
    rdx = v2805;

    // 0x1806ea476: mov rcx, rdx
    rcx = v2968;

    // 0x1806ea47d: mov rsi, rdx
    rsi = v2968;

    // 0x1806ea48a: mov r8, rsi
    r8 = v2997;

    // 0x1806ea497: mov rsi, r10
    rsi = v2805;

    // 0x1806ea4a1: mov rcx, rsi
    rcx = v3017;

    // 0x1806ea4a8: mov rdi, rsi
    rdi = v3017;

    // 0x1806ea4e3: mov rsi, r10
    rsi = v2805;

    // 0x1806ea4ed: mov rcx, rsi
    rcx = v3108;

    // 0x1806ea4f4: mov rdi, rsi
    rdi = v3108;

    // 0x1806ea537: mov rsi, r10
    rsi = v2805;

    // 0x1806ea541: mov rcx, rsi
    rcx = v3222;

    // 0x1806ea548: mov rdi, rsi
    rdi = v3222;

    // 0x1806ea578: mov r9, rsi
    r9 = v3306;

    // 0x1806ea57b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1806ea594: imul rax, rcx
    rax = t1;

    // 0x1806ea5a2: mov r8, rax
    r8 = v3325;

    // 0x1806ea5a5: xor r8, rdi
    r8 = t2;

    // 0x1806ea5a8: imul r8, rdi
    r8 = t3;

    // 0x1806ea5ac: mov rcx, r8
    rcx = v3340;

    // 0x1806ea5af: shr rcx, 0x3c
    rcx = t4;

    // 0x1806ea5b3: mov rsi, r8
    rsi = v3340;

    // 0x1806ea5b6: shr rsi, 0x20
    rsi = t5;

    // 0x1806ea5ba: shr rsi, cl
    rsi = t6;

    // 0x1806ea5c4: xor rsi, r8
    rsi = t7;

    // 0x1806ea5c7: imul rsi, rdi
    rsi = t8;

    // 0x1806ea5d5: mov rdi, rax
    rdi = v3325;

    // 0x1806ea5d8: xor rdi, rdx
    rdi = t9;

    // 0x1806ea5db: imul rdi, rdx
    rdi = t10;

    // 0x1806ea5df: mov rcx, rdi
    rcx = v3409;

    // 0x1806ea5e2: shr rcx, 0x3c
    rcx = t11;

    // 0x1806ea5e6: mov r8, rdi
    r8 = v3409;

    // 0x1806ea5e9: shr r8, 0x20
    r8 = t12;

    // 0x1806ea5ed: shr r8, cl
    r8 = t13;

    // 0x1806ea5f0: xor r8, rdi
    r8 = t14;

    // 0x1806ea5f3: imul r8, rdx
    r8 = t15;

    // 0x1806ea5f7: xor rsi, r8
    rsi = t16;

    // 0x1806ea5fa: mov r11, r8
    r11 = v3445;

    // 0x1806ea607: mov r8, rax
    r8 = v3325;

    // 0x1806ea611: xor r8, rdi
    r8 = t17;

    // 0x1806ea614: imul r8, rdi
    r8 = t18;

    // 0x1806ea618: mov rcx, r8
    rcx = v3480;

    // 0x1806ea61b: shr rcx, 0x3c
    rcx = t19;

    // 0x1806ea61f: mov rdx, r8
    rdx = v3480;

    // 0x1806ea622: shr rdx, 0x20
    rdx = t20;

    // 0x1806ea626: shr rdx, cl
    rdx = t21;

    // 0x1806ea633: xor rcx, rsi
    rcx = t22;

    // 0x1806ea636: mov r9, rcx
    r9 = v3511;

    // 0x1806ea640: xor rdx, r8
    rdx = t23;

    // 0x1806ea643: imul rdx, rdi
    rdx = t24;

    // 0x1806ea647: xor rdx, r11
    rdx = t25;

    // 0x1806ea658: mov rdi, rax
    rdi = v3325;

    // 0x1806ea65b: xor rdi, rsi
    rdi = t26;

    // 0x1806ea65e: imul rdi, rsi
    rdi = t27;

    // 0x1806ea662: mov rcx, rdi
    rcx = v3571;

    // 0x1806ea665: shr rcx, 0x3c
    rcx = t28;

    // 0x1806ea669: mov r8, rdi
    r8 = v3571;

    // 0x1806ea66c: shr r8, 0x20
    r8 = t29;

    // 0x1806ea670: shr r8, cl
    r8 = t30;

    // 0x1806ea67d: xor rax, rdx
    rax = t31;

    // 0x1806ea680: mov rcx, rax
    rcx = v3602;

    // 0x1806ea68a: xor r8, rdi
    r8 = t32;

    // 0x1806ea68d: imul r8, rsi
    r8 = t33;

    // 0x1806ea691: xor r8, r11
    r8 = t34;

    // 0x1806ea69e: xor rdx, r8
    rdx = t35;

    // 0x1806ea6a8: mov r15, rbx
    r15 = v2925;

    // 0x1806ea6b8: or rcx, r9
    rcx = t36;

    // 0x1806ea6be: or rcx, rdx
    rcx = t37;

    // 0x1806ea6c1: sete r13b
    r13 = t38;

    // 0x1806ea6c5: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806ea6d4: mov r8, rcx
    r8 = v3709;

    // 0x1806ea6d7: mov r11, rcx
    r11 = v3709;

    // 0x1806ea6da: xor r8, rdi
    r8 = t39;

    // 0x1806ea6dd: imul r8, rdi
    r8 = t40;

    // 0x1806ea6e1: mov rcx, r8
    rcx = v3724;

    // 0x1806ea6e4: shr rcx, 0x3c
    rcx = t41;

    // 0x1806ea6e8: mov rsi, r8
    rsi = v3724;

    // 0x1806ea6eb: shr rsi, 0x20
    rsi = t42;

    // 0x1806ea6ef: shr rsi, cl
    rsi = t43;

    // 0x1806ea6f2: xor rsi, r8
    rsi = t44;

    // 0x1806ea6ff: mov r9, r11
    r9 = v3715;

    // 0x1806ea702: xor r9, r8
    r9 = t45;

    // 0x1806ea705: imul r9, r8
    r9 = t46;

    // 0x1806ea709: mov rcx, r9
    rcx = v3771;

    // 0x1806ea70c: shr rcx, 0x3c
    rcx = t47;

    // 0x1806ea710: mov rax, r9
    rax = v3771;

    // 0x1806ea713: shr rax, 0x20
    rax = t48;

    // 0x1806ea717: shr rax, cl
    rax = t49;

    // 0x1806ea71a: imul rsi, rdi
    rsi = t50;

    // 0x1806ea71e: xor rax, r9
    rax = t51;

    // 0x1806ea721: imul rax, r8
    rax = t52;

    // 0x1806ea725: xor rsi, rax
    rsi = t53;

    // 0x1806ea732: mov r8, r11
    r8 = v3715;

    // 0x1806ea739: xor r8, rdi
    r8 = t54;

    // 0x1806ea73c: imul r8, rdi
    r8 = t55;

    // 0x1806ea740: mov rcx, r8
    rcx = v3844;

    // 0x1806ea743: shr rcx, 0x3c
    rcx = t56;

    // 0x1806ea747: mov r9, r8
    r9 = v3844;

    // 0x1806ea74a: shr r9, 0x20
    r9 = t57;

    // 0x1806ea74e: shr r9, cl
    r9 = t58;

    // 0x1806ea75b: xor rcx, rsi
    rcx = t59;

    // 0x1806ea75e: xor r9, r8
    r9 = t60;

    // 0x1806ea761: imul r9, rdi
    r9 = t61;

    // 0x1806ea765: xor r9, rax
    r9 = t62;

    // 0x1806ea779: xor rdi, r9
    rdi = t63;

    // 0x1806ea77c: or rdi, rcx
    rdi = t64;

    // 0x1806ea789: mov r8, r11
    r8 = v3715;

    // 0x1806ea78c: xor r8, rsi
    r8 = t65;

    // 0x1806ea78f: imul r8, rsi
    r8 = t66;

    // 0x1806ea793: mov rcx, r8
    rcx = v3938;

    // 0x1806ea796: shr rcx, 0x3c
    rcx = t67;

    // 0x1806ea79a: mov r9, r8
    r9 = v3938;

    // 0x1806ea79d: shr r9, 0x20
    r9 = t68;

    // 0x1806ea7a1: shr r9, cl
    r9 = t69;

    // 0x1806ea7a4: xor r9, r8
    r9 = t70;

    // 0x1806ea7a7: imul r9, rsi
    r9 = t71;

    // 0x1806ea7ab: xor r9, rax
    r9 = t72;

    // 0x1806ea7b8: xor rcx, r9
    rcx = t73;

    // 0x1806ea7bb: and r13d, r15d
    r13 = t74;

    // 0x1806ea7be: mov r9, qword ptr [rbp - 0x10]
    r9 = v2944;

    // 0x1806ea7c5: mov rax, r14
    rax = v2807;

    // 0x1806ea7d4: or rcx, rdi
    rcx = t75;

    // 0x1806ea7d7: sete dl
    rdx = t76;

    // 0x1806ea7e4: mov r15, r10
    r15 = v2805;

    // 0x1806ea7e7: mov r8, r10
    r8 = v2805;

    // 0x1806ea7f1: mov rcx, r8
    rcx = v4055;

    // 0x1806ea7f8: mov rbx, r8
    rbx = v4055;

    // 0x1806ea80f: mov r14, r15
    r14 = v4044;

    // 0x1806ea819: mov rcx, r14
    rcx = v4102;

    // 0x1806ea820: mov r8, r14
    r8 = v4102;

    // 0x1806ea842: mov r10, r15
    r10 = v4044;

    // 0x1806ea84c: mov rcx, r10
    rcx = v4164;

    // 0x1806ea853: mov r14, r10
    r14 = v4164;

    // 0x1806ea881: and edx, r9d
    rdx = t77;

    // 0x1806ea88b: mov r9, qword ptr [rbp - 0x18]
    r9 = v2826;

    // 0x1806ea8a6: mov r14, r15
    r14 = v4044;

    // 0x1806ea8a9: mov r11, r15
    r11 = v4044;

    // 0x1806ea8b7: mov rcx, r14
    rcx = v4292;

    // 0x1806ea8be: mov r15, r14
    r15 = v4292;

    // 0x1806ea8fa: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3182;

    // 0x1806ea90c: mov rax, r10
    rax = v4362;

    // 0x1806ea90f: or rax, rdx
    rax = v4230;

    // 0x1806ea912: mov r9, rax
    r9 = v4402;

    // 0x1806ea928: or rax, rcx
    rax = v4411;

    // 0x1806ea93a: mov rcx, r9
    rcx = v4409;

    // 0x1806ea944: or rcx, rax
    rcx = t78;

    // 0x1806ea94b: or rcx, r13
    rcx = t79;

    // 0x1806ea958: imul rdx, rcx
    rdx = t80;

    // 0x1806ea966: add r8, rdx
    r8 = t81;

    // 0x1806ea973: imul rdx, rcx
    rdx = t82;

    // 0x1806ea981: add rcx, rdx
    rcx = t83;

    // 0x1806ea984: mov rdx, rcx
    rdx = v4537;

    // 0x1806ea987: mov rcx, rdi
    rcx = v4382;

    // 0x1806ea991: or rcx, rax
    rcx = v4549;

    // 0x1806ea994: or rcx, r9
    rcx = t84;

    // 0x1806ea997: or rcx, r13
    rcx = t85;

    // 0x1806ea9a4: imul rax, rcx
    rax = t86;

    // 0x1806ea9b2: add rcx, rax
    rcx = t87;

    // 0x1806ea9b5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1806ea9bd: mov r9, qword ptr [rbp - 0x40]
    r9 = v3369;

    // 0x1806ea9c1: mov rax, r9
    rax = v4595;

    // 0x1806ea9e7: mov rax, r11
    rax = v4272;

    // 0x1806ea9ee: add rax, qword ptr [r12 + 0xc8]
    rax = t88;

    // 0x1806ea9fd: imul r8, qword ptr [r12 + 0x138]
    r8 = t89;

    // 0x1806eaa0d: sub rdi, r10
    rdi = t90;

    // 0x1806eaa27: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806eaa2f: add rax, rdi
    rax = t91;

    // 0x1806eaa57: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806eaa6d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2807;

    // 0x1806eaaa9: mov r11, qword ptr [rbp - 0x48]
    r11 = v2925;

    // 0x1806eaaad: imul rdx, r11
    rdx = v4801;

    // 0x1806eaacc: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4843;

    // 0x1806eaad1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1806eaad9: mov r15, qword ptr [r12 + 0x38]
    r15 = v2050;

    // 0x1806eaade: mov rdx, r12
    rdx = v2673;

    // 0x1806eaae8: mov r12, qword ptr [r12 + 0x78]
    r12 = v2048;

    // 0x1806eaaed: mov rdi, qword ptr [rdx + 0xa0]
    rdi = v2055;

    // 0x1806eaafb: mov rdi, qword ptr [rdx + 0x120]
    rdi = v2058;

    // 0x1806eab09: mov rdx, qword ptr [rdx + 0x178]
    rdx = v2057;

    // 0x1806eab14: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2891;

    // 0x1806eab30: mov r13, r9
    r13 = v4920;

    // 0x1806eab51: or rdx, r13
    rdx = v4935;

    // 0x1806eab7a: add r8, rax
    r8 = v5048;

    // 0x1806eab80: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2826;

    // 0x1806eab88: add rsi, r8
    rsi = v5073;

    // 0x1806eab95: mov r8, qword ptr [rbp - 0x10]
    r8 = v4905;

    // 0x1806eab99: mov rax, r8
    rax = v5097;

    // 0x1806eab9c: imul rax, rcx
    rax = t92;

    // 0x1806eabb4: imul rcx, r10
    rcx = t93;

    // 0x1806eabbf: add rcx, rax
    rcx = t94;

    // 0x1806eabc2: imul rcx, r11
    rcx = v5140;

    // 0x1806eabd0: imul rdx, r10
    rdx = t95;

    // 0x1806eabd4: add rdx, rax
    rdx = t96;

    // 0x1806eabe1: imul rax, r8
    rax = t97;

    // 0x1806eabe9: sub rdx, rcx
    rdx = t98;

    // 0x1806eabec: add rcx, rax
    rcx = t99;

    // 0x1806eabf3: add rdx, rcx
    rdx = v5191;

    // 0x1806eac23: mov r13, qword ptr [rbp - 0x78]
    r13 = v4044;

    // 0x1806eac27: mov rsi, r13
    rsi = v5243;

    // 0x1806eac31: mov rcx, rsi
    rcx = v5254;

    // 0x1806eac38: mov r9, rsi
    r9 = v5254;

    // 0x1806eac68: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3325;

    // 0x1806eac6f: xor rdx, rax
    rdx = t100;

    // 0x1806eac72: imul rdx, rax
    rdx = t101;

    // 0x1806eac76: mov rcx, rdx
    rcx = v5330;

    // 0x1806eac79: shr rcx, 0x3c
    rcx = t102;

    // 0x1806eac7d: mov rsi, rdx
    rsi = v5330;

    // 0x1806eac80: shr rsi, 0x20
    rsi = t103;

    // 0x1806eac84: shr rsi, cl
    rsi = t104;

    // 0x1806eac8f: xor rsi, rdx
    rsi = t105;

    // 0x1806eac92: imul rsi, rax
    rsi = t106;

    // 0x1806eac96: xor rsi, qword ptr [rbp - 0x50]
    rsi = t107;

    // 0x1806eacba: sub rax, rcx
    rax = v5420;

    // 0x1806eacbd: mov r10, qword ptr [rbp - 0x20]
    r10 = v4455;

    // 0x1806eacc1: imul rax, r10
    rax = v5422;

    // 0x1806eacc5: add rax, rcx
    rax = v5432;

    // 0x1806eacc8: mov rcx, rsi
    rcx = v5388;

    // 0x1806eaccb: sub rcx, rax
    rcx = t108;

    // 0x1806eacd8: add r14, rcx
    r14 = t109;

    // 0x1806eacdb: mov r8, qword ptr [rbp - 0x70]
    r8 = v3995;

    // 0x1806eacdf: imul r14, r8
    r14 = t110;

    // 0x1806eaced: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3715;

    // 0x1806eacf1: xor rsi, rdx
    rsi = t111;

    // 0x1806eacf4: imul rsi, rdx
    rsi = t112;

    // 0x1806eacf8: mov rcx, rsi
    rcx = v5481;

    // 0x1806eacfb: shr rcx, 0x3c
    rcx = t113;

    // 0x1806eacff: mov r9, rsi
    r9 = v5481;

    // 0x1806ead02: shr r9, 0x20
    r9 = t114;

    // 0x1806ead06: shr r9, cl
    r9 = t115;

    // 0x1806ead09: add r14, rax
    r14 = t116;

    // 0x1806ead0c: xor r9, rsi
    r9 = t117;

    // 0x1806ead0f: imul r9, rdx
    r9 = t118;

    // 0x1806ead13: xor r9, qword ptr [rbp - 0xe0]
    r9 = t119;

    // 0x1806ead24: sub rax, r14
    rax = t120;

    // 0x1806ead27: imul rax, qword ptr [rbp - 0x80]
    rax = v5538;

    // 0x1806ead2c: mov rcx, r9
    rcx = v5529;

    // 0x1806ead2f: sub rcx, r14
    rcx = t121;

    // 0x1806ead32: sub rcx, rax
    rcx = t122;

    // 0x1806ead3f: add rdx, rcx
    rdx = t123;

    // 0x1806ead53: mov rcx, r13
    rcx = v5587;

    // 0x1806ead5a: mov r11, r13
    r11 = v5587;

    // 0x1806ead6e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4230;

    // 0x1806ead75: imul rdx, r13
    rdx = t124;

    // 0x1806ead79: lea rcx, [rax + rdx]
    rcx = t125;

    // 0x1806ead7d: add rcx, r14
    rcx = t126;

    // 0x1806ead80: mov rsi, r11
    rsi = v5627;

    // 0x1806ead83: sub rsi, r14
    rsi = t127;

    // 0x1806ead86: sub rsi, rax
    rsi = t128;

    // 0x1806ead89: sub rsi, rdx
    rsi = t129;

    // 0x1806ead96: sub rax, rcx
    rax = t130;

    // 0x1806ead99: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4424;

    // 0x1806eada4: sub rsi, rax
    rsi = v5668;

    // 0x1806eadb1: add rdx, rsi
    rdx = t131;

    // 0x1806eadb4: add rcx, qword ptr [rbp - 0x38]
    rcx = t132;

    // 0x1806eadb8: add rcx, rax
    rcx = v5710;

    // 0x1806eadc5: add rax, rcx
    rax = t133;

    // 0x1806eadc8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4362;

    // 0x1806eadd3: add rax, rdx
    rax = v5728;

    // 0x1806eade4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3715;

    // 0x1806eade8: imul rcx, rbx
    rcx = t134;

    // 0x1806eadec: mov rax, r8
    rax = v5464;

    // 0x1806eadef: or rax, r10
    rax = t135;

    // 0x1806eadf2: mov rdx, rax
    rdx = v5771;

    // 0x1806eadf5: mov r10, rax
    r10 = v5771;

    // 0x1806eadf8: imul rdx, rbx
    rdx = t136;

    // 0x1806eae06: imul rax, rdx
    rax = t137;

    // 0x1806eae0a: add rax, rcx
    rax = t138;

    // 0x1806eae17: imul rcx, rdx
    rcx = t139;

    // 0x1806eae29: imul rsi, rbx
    rsi = t140;

    // 0x1806eae2d: imul rbx, rdx
    rbx = t141;

    // 0x1806eae31: add rbx, qword ptr [rbp - 0xd8]
    rbx = v5814;

    // 0x1806eae38: add rsi, rcx
    rsi = t142;

    // 0x1806eae3b: add rbx, rcx
    rbx = t143;

    // 0x1806eae3e: mov rdx, rbx
    rdx = v5834;

    // 0x1806eae41: or r13, qword ptr [rbp - 0x80]
    r13 = t144;

    // 0x1806eae45: imul rsi, r13
    rsi = t145;

    // 0x1806eae49: add rax, rsi
    rax = t146;

    // 0x1806eae4c: sub rdx, rsi
    rdx = t147;

    // 0x1806eae4f: or r14, rdi
    r14 = v5686;

    // 0x1806eae5a: add rdx, rax
    rdx = v5855;

    // 0x1806eae5d: mov r8, qword ptr [rbp - 0x28]
    r8 = v4437;

    // 0x1806eae61: or r8, qword ptr [rbp - 0xf0]
    r8 = t148;

    // 0x1806eae68: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4879;

    // 0x1806eae6f: sub r15, r14
    r15 = t149;

    // 0x1806eae72: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3369;

    // 0x1806eae76: mov rax, rsi
    rax = v5920;

    // 0x1806eae87: imul rcx, qword ptr [rbp - 0x10]
    rcx = t150;

    // 0x1806eae8c: sub rcx, r14
    rcx = t151;

    // 0x1806eae8f: sub rcx, rax
    rcx = v5934;

    // 0x1806eae92: sub r15, rax
    r15 = v5912;

    // 0x1806eae95: add rax, r14
    rax = v5910;

    // 0x1806eae98: imul rcx, r10
    rcx = t152;

    // 0x1806eae9c: add rax, rcx
    rax = t153;

    // 0x1806eae9f: sub r15, rcx
    r15 = t154;

    // 0x1806eaea2: imul r15, r8
    r15 = t155;

    // 0x1806eaea6: add r15, rax
    r15 = t156;

    // 0x1806eaea9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4892;

    // 0x1806eaeb0: sub r12, rdi
    r12 = t157;

    // 0x1806eaeb3: mov rax, rsi
    rax = v5920;

    // 0x1806eaec4: mov rcx, rdi
    rcx = v5998;

    // 0x1806eaec7: imul rcx, rsi
    rcx = t158;

    // 0x1806eaecb: sub rcx, rax
    rcx = v6018;

    // 0x1806eaece: sub r12, rax
    r12 = v6000;

    // 0x1806eaed1: add rax, rdi
    rax = v5998;

    // 0x1806eaed8: imul rcx, r10
    rcx = t159;

    // 0x1806eaedc: add rax, rcx
    rax = t160;

    // 0x1806eaedf: sub r12, rcx
    r12 = t161;

    // 0x1806eaee2: imul r12, r8
    r12 = t162;

    // 0x1806eaeea: add r12, rax
    r12 = t163;

    // 0x1806eaeff: add rax, qword ptr [rbp - 0xb8]
    rax = v4593;

    // 0x1806eaf10: imul rcx, r14
    rcx = t164;

    // 0x1806eaf14: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4662;

    // 0x1806eaf1b: add rsi, rcx
    rsi = t165;

    // 0x1806eaf1e: imul rsi, r10
    rsi = t166;

    // 0x1806eaf22: add rax, rsi
    rax = t167;

    // 0x1806eaf25: mov rdi, rsi
    rdi = v6130;

    // 0x1806eaf28: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4698;

    // 0x1806eaf2f: sub rsi, rdi
    rsi = t168;

    // 0x1806eaf32: imul rsi, r8
    rsi = t169;

    // 0x1806eaf36: add rsi, rax
    rsi = t170;

    // 0x1806eaf39: mov rax, qword ptr [rbp - 0x148]
    rax = v3642;

    // 0x1806eaf40: or rax, qword ptr [rbp - 0x150]
    rax = t171;

    // 0x1806eaf47: mov r8, qword ptr [rbp - 0x88]
    r8 = v2807;

    // 0x1806eaf51: mov dil, byte ptr [rbp - 1]
    rdi = t172;

    // 0x1806eaf58: or rax, qword ptr [rbp - 0x158]
    rax = t173;

    // 0x1806eaf66: mov r10, qword ptr [rbp - 0x48]
    r10 = v5293;

    // 0x1806eaf6a: mov r10, qword ptr [r10 + rax]
    r10 = v5203;

    // 0x1806eaf6e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2673;

    // 0x1806eaf75: mov rax, qword ptr [rbp - 0x18]
    rax = v5742;

    // 0x1806eaf8f: setne dl
    rdx = t174;

    // 0x1806eaf92: or dl, dil
    rdx = t174;

    // 0x1806eaf95: and dl, r8b
    rdx = t175;

    // 0x1806eafa2: imul rsi, r14
    rsi = t176;

    // 0x1806eafa6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3084;

    // 0x1806eafb1: or rdi, qword ptr [rbp - 0x90]
    rdi = v6284;

    // 0x1806eafb8: or rdi, qword ptr [rbp - 0x70]
    rdi = t177;

    // 0x1806eafbc: imul rdi, qword ptr [rbp - 0x78]
    rdi = t178;

    // 0x1806eafce: imul r8, rdi
    r8 = t179;

    // 0x1806eafdc: imul rdi, rax
    rdi = t180;

    // 0x1806eafe0: add rdi, qword ptr [rbp - 0x120]
    rdi = t181;

    // 0x1806eafe7: mov r12, qword ptr [rbp - 0x10]
    r12 = v4905;

    // 0x1806eafeb: mov r14, qword ptr [rbp - 0x50]
    r14 = v5780;

    // 0x1806eafef: imul r14, r12
    r14 = t182;

    // 0x1806eb000: imul r15, r12
    r15 = t183;

    // 0x1806eb004: mov r12, r15
    r12 = v6353;

    // 0x1806eb011: imul r15, r14
    r15 = t184;

    // 0x1806eb015: add r15, r12
    r15 = t185;

    // 0x1806eb018: mov r12, qword ptr [rbp - 0x28]
    r12 = v5903;

    // 0x1806eb01c: imul rdi, r12
    rdi = t186;

    // 0x1806eb020: imul r15, r12
    r15 = t187;

    // 0x1806eb024: movzx edx, dl
    rdx = t188;

    // 0x1806eb027: or r12, rdx
    r12 = t189;

    // 0x1806eb02a: imul rsi, r12
    rsi = t190;

    // 0x1806eb02e: add rsi, rcx
    rsi = t191;

    // 0x1806eb042: imul rcx, qword ptr [rbp - 0x160]
    rcx = t192;

    // 0x1806eb04a: imul rcx, r12
    rcx = t193;

    // 0x1806eb04e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t194;

    // 0x1806eb05f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4044;

    // 0x1806eb067: add r8, rax
    r8 = t195;

    // 0x1806eb06a: add rdi, r8
    rdi = t196;

    // 0x1806eb074: or r13, rdx
    r13 = t197;

    // 0x1806eb077: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4593;

    // 0x1806eb07e: imul r13, rdx
    r13 = t198;

    // 0x1806eb08c: imul rax, r13
    rax = t199;

    // 0x1806eb090: add rax, qword ptr [rbp - 0x118]
    rax = t200;

    // 0x1806eb0a1: imul rcx, rdx
    rcx = t201;

    // 0x1806eb0af: imul r13, rdx
    r13 = t202;

    // 0x1806eb0b3: add r13, rcx
    r13 = t203;

    // 0x1806eb0b6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5871;

    // 0x1806eb0be: add r13, rax
    r13 = v6505;

    // 0x1806eb0c8: sub r10, rsi
    r10 = t204;

    // 0x1806eb0cf: add r10, rsi
    r10 = v6453;

    // 0x1806eb0e3: imul rax, r12
    rax = t205;

    // 0x1806eb0f1: add rax, rcx
    rax = t206;

    // 0x1806eb0f4: inc rax
    rax = t207;

    // 0x1806eb0f7: imul rax, qword ptr [rbp - 0xa8]
    rax = t208;

    // 0x1806eb106: mov rax, qword ptr [rbp - 0x130]
    rax = v4647;

    // 0x1806eb114: mov rax, qword ptr [rbp - 0x128]
    rax = v4681;

    // 0x1806eb12c: imul rax, r14
    rax = t209;

    // 0x1806eb130: add rax, qword ptr [rbp - 0x58]
    rax = t210;

    // 0x1806eb134: add r15, rax
    r15 = t211;

    // 0x1806eb13e: mov rax, qword ptr [rbp - 0x138]
    rax = v4717;

    // 0x1806eb14c: mov rax, qword ptr [rbp - 0x68]
    rax = v5359;

    // 0x1806eb150: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5388;

    // 0x1806eb154: sub rdx, rax
    rdx = t212;

    // 0x1806eb161: add rcx, rdx
    rcx = t213;

    // 0x1806eb164: mov r15, qword ptr [rbp - 0x70]
    r15 = v3995;

    // 0x1806eb168: imul rcx, r15
    rcx = t214;

    // 0x1806eb16c: add rcx, rax
    rcx = t215;

    // 0x1806eb179: sub rax, rcx
    rax = t216;

    // 0x1806eb17c: mov r12, qword ptr [rbp - 0x80]
    r12 = v4411;

    // 0x1806eb180: imul rax, r12
    rax = v6737;

    // 0x1806eb184: sub r9, rcx
    r9 = t217;

    // 0x1806eb187: sub r9, rax
    r9 = t218;

    // 0x1806eb194: add rdx, r9
    rdx = t219;

    // 0x1806eb197: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4230;

    // 0x1806eb19e: imul rdx, r9
    rdx = t220;

    // 0x1806eb1a2: lea rsi, [rax + rdx]
    rsi = t221;

    // 0x1806eb1b0: sub r8, rsi
    r8 = t222;

    // 0x1806eb1b3: sub r8, rcx
    r8 = t223;

    // 0x1806eb1b6: sub r11, rcx
    r11 = t224;

    // 0x1806eb1b9: sub r11, rax
    r11 = t225;

    // 0x1806eb1bc: sub r11, rdx
    r11 = t226;

    // 0x1806eb1bf: mov r13, qword ptr [rbp - 0x98]
    r13 = v4424;

    // 0x1806eb1ca: sub r11, r8
    r11 = v6819;

    // 0x1806eb1d7: add rax, r11
    rax = t227;

    // 0x1806eb1da: add rcx, qword ptr [rbp - 0x38]
    rcx = t228;

    // 0x1806eb1de: add rcx, rsi
    rcx = t229;

    // 0x1806eb1e1: add rcx, r8
    rcx = v6859;

    // 0x1806eb1ee: add rdx, rcx
    rdx = t230;

    // 0x1806eb1f1: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4362;

    // 0x1806eb1fc: add rdx, rax
    rdx = v6877;

    // 0x1806eb21f: add rax, rcx
    rax = v6916;

    // 0x1806eb222: imul rax, qword ptr [rbp - 0x20]
    rax = v6918;

    // 0x1806eb237: imul rdx, r15
    rdx = t231;

    // 0x1806eb23b: sub rcx, rdx
    rcx = t232;

    // 0x1806eb248: add rsi, rcx
    rsi = t233;

    // 0x1806eb24b: imul rsi, r12
    rsi = v6962;

    // 0x1806eb24f: sub rcx, rsi
    rcx = t234;

    // 0x1806eb25c: lea r8, [rcx + rdi]
    r8 = t235;

    // 0x1806eb260: imul r8, r9
    r8 = t236;

    // 0x1806eb264: sub rcx, r8
    rcx = t237;

    // 0x1806eb271: add r9, rcx
    r9 = t238;

    // 0x1806eb278: sub rcx, r9
    rcx = v6990;

    // 0x1806eb27b: add rcx, rdi
    rcx = t239;

    // 0x1806eb289: add rax, rdx
    rax = t240;

    // 0x1806eb28c: add rax, rsi
    rax = t241;

    // 0x1806eb28f: add rax, r8
    rax = t242;

    // 0x1806eb292: add rax, r9
    rax = v7056;

    // 0x1806eb295: add rax, rcx
    rax = v7064;

    // 0x1806eb2a2: add rcx, rax
    rcx = t243;

    // 0x1806eb2a5: add rcx, qword ptr [rbp - 0x18]
    rcx = t244;

    // 0x1806eb2a9: mov r12, rbx
    r12 = v6201;

    // 0x1806eb2b3: pop rbp
    rbp = v2057;

    // 0x18168415a: mov rbp, rsp
    rbp = v7113;

    // 0x181684164: mov r8, qword ptr [r12 + 8]
    r8 = v5893;

    // 0x181684169: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181684171: mov r9, qword ptr [r12 + 0x198]
    r9 = v6891;

    // 0x181684183: xor r15, r9
    r15 = t245;

    // 0x1816841a6: seta dl
    rdx = t246;

    // 0x1816841bf: sub rax, r15
    rax = t247;

    // 0x1816841cc: add rcx, rax
    rcx = t248;

    // 0x1816841cf: imul rcx, rdx
    rcx = t249;

    // 0x1816841e2: seta dl
    rdx = t250;

    // 0x1816841e5: mov rdi, rdx
    rdi = v7265;

    // 0x1816841f6: xor rax, r9
    rax = t251;

    // 0x1816841f9: sub rax, r15
    rax = t252;

    // 0x1816841fc: sub rax, rcx
    rax = t253;

    // 0x181684209: add rdx, rax
    rdx = t254;

    // 0x18168420c: imul rdx, rdi
    rdx = t255;

    // 0x181684210: add r15, rsi
    r15 = t256;

    // 0x181684213: add r15, rcx
    r15 = t257;

    // 0x181684216: add r15, rdx
    r15 = t258;

    // 0x181684223: xor rax, r9
    rax = t259;

    // 0x181684230: add rcx, rax
    rcx = t260;

    // 0x181684241: mov rdx, r8
    rdx = v7135;

    // 0x181684244: xor rdx, rax
    rdx = t261;

    // 0x181684247: imul rdx, rax
    rdx = t262;

    // 0x18168424b: mov rcx, rdx
    rcx = v7384;

    // 0x18168424e: shr rcx, 0x3c
    rcx = t263;

    // 0x181684252: mov r13, rdx
    r13 = v7384;

    // 0x181684255: shr r13, 0x20
    r13 = t264;

    // 0x181684259: shr r13, cl
    r13 = t265;

    // 0x181684266: mov r10, r8
    r10 = v7135;

    // 0x181684269: xor r10, rdi
    r10 = t266;

    // 0x18168426c: imul r10, rdi
    r10 = t267;

    // 0x181684270: mov rcx, r10
    rcx = v7424;

    // 0x181684273: shr rcx, 0x3c
    rcx = t268;

    // 0x181684277: mov r11, r10
    r11 = v7424;

    // 0x18168427a: shr r11, 0x20
    r11 = t269;

    // 0x18168427e: shr r11, cl
    r11 = t270;

    // 0x181684281: xor r13, rdx
    r13 = t271;

    // 0x181684284: imul r13, rax
    r13 = t272;

    // 0x181684288: xor r11, r10
    r11 = t273;

    // 0x18168428b: imul r11, rdi
    r11 = t274;

    // 0x18168428f: xor r11, r13
    r11 = t275;

    // 0x18168429c: xor rax, r11
    rax = t276;

    // 0x1816842b1: mov rdx, r8
    rdx = v7135;

    // 0x1816842b4: xor rdx, rax
    rdx = t277;

    // 0x1816842b7: imul rdx, rax
    rdx = t278;

    // 0x1816842bb: mov rcx, rdx
    rcx = v7524;

    // 0x1816842be: shr rcx, 0x3c
    rcx = t279;

    // 0x1816842c2: mov rdi, rdx
    rdi = v7524;

    // 0x1816842c5: shr rdi, 0x20
    rdi = t280;

    // 0x1816842c9: shr rdi, cl
    rdi = t281;

    // 0x1816842cc: xor rdi, rdx
    rdi = t282;

    // 0x1816842cf: imul rdi, rax
    rdi = t283;

    // 0x1816842d3: xor rdi, r13
    rdi = t284;

    // 0x1816842e0: xor rbx, rdi
    rbx = t285;

    // 0x1816842ed: mov rdi, r8
    rdi = v7135;

    // 0x1816842f0: xor rdi, rdx
    rdi = t286;

    // 0x1816842f3: imul rdi, rdx
    rdi = t287;

    // 0x1816842f7: mov rcx, rdi
    rcx = v7591;

    // 0x1816842fa: shr rcx, 0x3c
    rcx = t288;

    // 0x1816842fe: mov rax, rdi
    rax = v7591;

    // 0x181684301: shr rax, 0x20
    rax = t289;

    // 0x181684305: shr rax, cl
    rax = t290;

    // 0x181684308: xor rax, rdi
    rax = t291;

    // 0x18168430b: imul rax, rdx
    rax = t292;

    // 0x18168430f: xor rax, r13
    rax = t293;

    // 0x181684312: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v6398;

    // 0x181684324: mov r10, rcx
    r10 = v7638;

    // 0x181684327: mov rdx, rcx
    rdx = v7638;

    // 0x18168432a: xor r10, rdi
    r10 = t294;

    // 0x18168432d: imul r10, rdi
    r10 = t295;

    // 0x181684331: mov rcx, r10
    rcx = v7653;

    // 0x181684334: shr rcx, 0x3c
    rcx = t296;

    // 0x181684338: mov r8, r10
    r8 = v7653;

    // 0x18168433b: shr r8, 0x20
    r8 = t297;

    // 0x18168433f: shr r8, cl
    r8 = t298;

    // 0x18168434c: xor r14, rax
    r14 = t299;

    // 0x18168434f: xor r8, r10
    r8 = t300;

    // 0x181684352: imul r8, rdi
    r8 = t301;

    // 0x181684360: mov r10, rdx
    r10 = v7644;

    // 0x181684363: xor r10, rdi
    r10 = t302;

    // 0x181684366: imul r10, rdi
    r10 = t303;

    // 0x18168436a: mov rcx, r10
    rcx = v7713;

    // 0x18168436d: shr rcx, 0x3c
    rcx = t304;

    // 0x181684371: mov rax, r10
    rax = v7713;

    // 0x181684374: shr rax, 0x20
    rax = t305;

    // 0x181684378: shr rax, cl
    rax = t306;

    // 0x18168437b: xor rax, r10
    rax = t307;

    // 0x18168437e: imul rax, rdi
    rax = t308;

    // 0x181684382: xor rax, r8
    rax = t309;

    // 0x18168438f: mov r11, r12
    r11 = v7098;

    // 0x181684396: mov r12, rdx
    r12 = v7644;

    // 0x181684399: mov rsi, rdx
    rsi = v7644;

    // 0x1816843a0: xor r12, rdi
    r12 = t310;

    // 0x1816843a3: imul r12, rdi
    r12 = t311;

    // 0x1816843a7: mov rcx, r12
    rcx = v7797;

    // 0x1816843aa: shr rcx, 0x3c
    rcx = t312;

    // 0x1816843ae: mov r10, r12
    r10 = v7797;

    // 0x1816843b1: shr r10, 0x20
    r10 = t313;

    // 0x1816843b5: shr r10, cl
    r10 = t314;

    // 0x1816843c2: xor rcx, rax
    rcx = t315;

    // 0x1816843c5: xor r10, r12
    r10 = t316;

    // 0x1816843c8: imul r10, rdi
    r10 = t317;

    // 0x1816843cc: xor r10, r8
    r10 = t318;

    // 0x1816843dd: xor rdi, r10
    rdi = t319;

    // 0x1816843e0: mov rax, qword ptr [rbp - 0x18]
    rax = v7354;

    // 0x1816843e4: xor rax, qword ptr [r11 + 0xf8]
    rax = t320;

    // 0x1816843ef: mov r11, r9
    r11 = v7139;

    // 0x1816843f2: mov edx, r11d
    rdx = t321;

    // 0x1816843f5: mov r10, qword ptr [rbp - 0x58]
    r10 = v7265;

    // 0x1816843f9: and dl, r10b
    rdx = t322;

    // 0x1816843fc: or rdi, rcx
    rdi = t323;

    // 0x1816843ff: sete dil
    rdi = t324;

    // 0x18168440d: xor rsi, r9
    rsi = t325;

    // 0x181684410: imul rsi, r9
    rsi = t326;

    // 0x181684414: mov rcx, rsi
    rcx = v7925;

    // 0x181684417: shr rcx, 0x3c
    rcx = t327;

    // 0x18168441b: mov r12, rsi
    r12 = v7925;

    // 0x18168441e: shr r12, 0x20
    r12 = t328;

    // 0x181684422: shr r12, cl
    r12 = t329;

    // 0x181684425: xor r12, rsi
    r12 = t330;

    // 0x181684428: imul r12, r9
    r12 = t331;

    // 0x18168442c: and dil, r10b
    rdi = t332;

    // 0x18168442f: xor r12, r8
    r12 = t333;

    // 0x181684444: sete cl
    rcx = t334;

    // 0x181684447: movzx eax, dil
    rax = t335;

    // 0x18168444b: and ecx, eax
    rcx = t336;

    // 0x18168444d: mov rdi, rcx
    rdi = v7998;

    // 0x181684454: or rbx, qword ptr [rbp - 8]
    rbx = t337;

    // 0x181684458: mov eax, r11d
    rax = t338;

    // 0x18168445b: not al
    rax = t339;

    // 0x18168445d: movzx ecx, dl
    rcx = t340;

    // 0x181684464: mov rdx, rdi
    rdx = v8005;

    // 0x181684467: or rdx, rcx
    rdx = t341;

    // 0x181684471: mov sil, byte ptr [rbp - 0x20]
    rsi = t342;

    // 0x181684475: or al, sil
    rax = t343;

    // 0x18168447a: or rbx, r14
    rbx = t344;

    // 0x18168447d: sete cl
    rcx = t345;

    // 0x181684484: setne cl
    rcx = t346;

    // 0x181684487: or cl, sil
    rcx = t347;

    // 0x18168448a: mov ebx, esi
    rbx = t348;

    // 0x18168448c: and cl, al
    rcx = t349;

    // 0x18168448e: movzx ecx, cl
    rcx = t350;

    // 0x181684491: or rcx, rdx
    rcx = t351;

    // 0x1816844a5: imul rax, rcx
    rax = t352;

    // 0x1816844b3: add rcx, rax
    rcx = t353;

    // 0x1816844b6: mov r14, qword ptr [rbp - 0x40]
    r14 = v7098;

    // 0x1816844ba: imul rcx, qword ptr [r14 + 0x120]
    rcx = t354;

    // 0x1816844c9: mov rax, qword ptr [r14]
    rax = v6203;

    // 0x1816844d0: mov rax, qword ptr [r14 + 0x38]
    rax = v5990;

    // 0x1816844db: mov rax, qword ptr [r14 + 0x50]
    rax = v2234;

    // 0x1816844e6: mov rax, qword ptr [r14 + 0x78]
    rax = v6092;

    // 0x1816844f1: mov rax, qword ptr [r14 + 0x80]
    rax = v6158;

    // 0x1816844ff: mov rax, qword ptr [r14 + 0x138]
    rax = v6627;

    // 0x18168450d: mov rax, qword ptr [r14 + 0x170]
    rax = v6640;

    // 0x181684533: xor rdi, r11
    rdi = t355;

    // 0x181684536: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7196;

    // 0x18168453a: sub rcx, rdi
    rcx = t356;

    // 0x181684547: add rax, rcx
    rax = t357;

    // 0x18168454a: or bl, r10b
    rbx = t358;

    // 0x18168454d: movzx ecx, bl
    rcx = t359;

    // 0x181684550: imul rax, rcx
    rax = t360;

    // 0x181684554: mov r8, qword ptr [rbp - 0x28]
    r8 = v7137;

    // 0x181684558: add rdi, r8
    rdi = t361;

    // 0x18168455b: add rdi, rax
    rdi = t362;

    // 0x181684568: xor r15, r11
    r15 = t363;

    // 0x181684575: xor rcx, r11
    rcx = t364;

    // 0x18168457c: sub rcx, r15
    rcx = t365;

    // 0x181684589: add rax, rcx
    rax = t366;

    // 0x18168458c: mov r9, qword ptr [rbp - 0x78]
    r9 = v7181;

    // 0x181684590: imul rax, r9
    rax = t367;

    // 0x18168459e: xor rcx, r11
    rcx = t368;

    // 0x1816845a1: sub rcx, r15
    rcx = t369;

    // 0x1816845a4: sub rcx, rax
    rcx = t370;

    // 0x1816845b1: add rsi, rcx
    rsi = t371;

    // 0x1816845b4: imul rsi, r10
    rsi = t372;

    // 0x1816845b8: add r15, r8
    r15 = t373;

    // 0x1816845c5: mov r10, r14
    r10 = v8268;

    // 0x1816845c8: xor r10, r8
    r10 = v8432;

    // 0x1816845cf: mov rcx, r10
    rcx = v8443;

    // 0x1816845d6: mov rdx, r10
    rdx = v8443;

    // 0x1816845dd: shr rdx, cl
    rdx = v8458;

    // 0x1816845e0: add r15, rax
    r15 = t374;

    // 0x1816845e3: add r15, rsi
    r15 = t375;

    // 0x1816845f7: mov rbx, r14
    rbx = v8268;

    // 0x1816845fa: mov r12, r14
    r12 = v8268;

    // 0x1816845fd: xor rbx, rax
    rbx = v8499;

    // 0x181684604: mov rcx, rbx
    rcx = v8512;

    // 0x18168460b: mov r8, rbx
    r8 = v8512;

    // 0x18168461f: mov r10, r14
    r10 = v8268;

    // 0x181684622: xor r10, rsi
    r10 = v8541;

    // 0x181684629: mov rcx, r10
    rcx = v8552;

    // 0x181684630: mov r14, r10
    r14 = v8552;

    // 0x181684681: mov rbx, r12
    rbx = v8503;

    // 0x181684684: xor rbx, r10
    rbx = v8656;

    // 0x18168468b: mov rcx, rbx
    rcx = v8678;

    // 0x181684692: mov r14, rbx
    r14 = v8678;

    // 0x1816846d2: mov r10, r12
    r10 = v8503;

    // 0x1816846d5: xor r10, rax
    r10 = v8770;

    // 0x1816846dc: mov rcx, r10
    rcx = v8781;

    // 0x1816846e3: mov r12, r10
    r12 = v8781;

    // 0x1816846f7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7875;

    // 0x181684741: mov r10, qword ptr [rbp - 0x10]
    r10 = v7135;

    // 0x181684745: xor r10, rax
    r10 = t376;

    // 0x181684748: imul r10, rax
    r10 = t377;

    // 0x18168474c: mov rcx, r10
    rcx = v8904;

    // 0x18168474f: shr rcx, 0x3c
    rcx = t378;

    // 0x181684753: mov rdi, r10
    rdi = v8904;

    // 0x181684756: shr rdi, 0x20
    rdi = t379;

    // 0x18168475a: shr rdi, cl
    rdi = t380;

    // 0x18168475d: mov rcx, r9
    rcx = v8379;

    // 0x181684760: mov r12, qword ptr [rbp - 0x60]
    r12 = v7893;

    // 0x181684764: and r12d, ecx
    r12 = t381;

    // 0x181684767: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8088;

    // 0x18168476b: and edx, ecx
    rdx = t382;

    // 0x18168476d: xor rdi, r10
    rdi = t383;

    // 0x181684770: imul rdi, rax
    rdi = t384;

    // 0x181684774: xor rdi, r13
    rdi = t385;

    // 0x181684785: sub r14, rsi
    r14 = v8977;

    // 0x181684788: imul r14, r12
    r14 = t386;

    // 0x18168478c: add r14, rsi
    r14 = v8987;

    // 0x18168478f: sub rdi, r14
    rdi = t387;

    // 0x18168479c: add rax, rdi
    rax = t388;

    // 0x18168479f: imul rax, rdx
    rax = t389;

    // 0x1816847ad: sub r13, r14
    r13 = t390;

    // 0x1816847b0: sub r13, rax
    r13 = t391;

    // 0x1816847bd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7644;

    // 0x1816847c1: xor rdi, rsi
    rdi = t392;

    // 0x1816847c4: imul rdi, rsi
    rdi = t393;

    // 0x1816847c8: mov rcx, rdi
    rcx = v9050;

    // 0x1816847cb: shr rcx, 0x3c
    rcx = t394;

    // 0x1816847cf: mov r9, rdi
    r9 = v9050;

    // 0x1816847d2: shr r9, 0x20
    r9 = t395;

    // 0x1816847d6: shr r9, cl
    r9 = t396;

    // 0x1816847d9: xor r9, rdi
    r9 = t397;

    // 0x1816847dc: imul r9, rsi
    r9 = t398;

    // 0x1816847e0: xor r9, qword ptr [rbp - 0x70]
    r9 = t399;

    // 0x1816847e4: mov rdi, qword ptr [rbp - 8]
    rdi = v8032;

    // 0x1816847e8: imul r13, rdi
    r13 = t400;

    // 0x1816847ec: mov rcx, r9
    rcx = v9090;

    // 0x1816847ef: sub rcx, r14
    rcx = t401;

    // 0x1816847f2: sub rcx, rax
    rcx = t402;

    // 0x1816847f5: sub rcx, r13
    rcx = t403;

    // 0x181684802: add rsi, rcx
    rsi = t404;

    // 0x181684805: add r14, qword ptr [rbp - 0x50]
    r14 = t405;

    // 0x181684809: add r14, rax
    r14 = t406;

    // 0x18168480c: add r14, r13
    r14 = t407;

    // 0x181684819: add rax, r14
    rax = t408;

    // 0x18168481c: imul rsi, qword ptr [rbp - 0x48]
    rsi = t409;

    // 0x181684821: add rax, rsi
    rax = t410;

    // 0x181684828: mov rax, r12
    rax = v8938;

    // 0x18168482b: or rax, rdi
    rax = t411;

    // 0x18168482e: or r11, rax
    r11 = t412;

    // 0x181684831: or r8, qword ptr [rbp - 0x20]
    r8 = v8882;

    // 0x181684835: or r8, r11
    r8 = t413;

    // 0x181684838: or r8, rdx
    r8 = t414;

    // 0x181684857: add rdi, r8
    rdi = v9250;

    // 0x18168485a: imul rdi, r12
    rdi = t415;

    // 0x18168485e: sub r8, rdi
    r8 = t416;

    // 0x18168486b: add r10, r8
    r10 = t417;

    // 0x18168486e: imul r10, rdx
    r10 = t418;

    // 0x181684872: mov rsi, rdx
    rsi = v8948;

    // 0x181684875: or rsi, r12
    rsi = t419;

    // 0x181684878: mov r11, rbx
    r11 = v8886;

    // 0x18168487b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8188;

    // 0x181684894: add r14, rcx
    r14 = v9297;

    // 0x1816848a1: imul r12, rcx
    r12 = t420;

    // 0x1816848b3: add r12, r13
    r12 = v9319;

    // 0x1816848b6: imul r12, rsi
    r12 = t421;

    // 0x1816848ba: add r14, r12
    r14 = t422;

    // 0x1816848bd: sub r13, r12
    r13 = t423;

    // 0x1816848c0: imul r13, qword ptr [rbp - 0x90]
    r13 = t424;

    // 0x1816848c8: add r13, r14
    r13 = t425;

    // 0x1816848cb: mov r15, qword ptr [rbp - 0x40]
    r15 = v7098;

    // 0x1816848cf: mov rax, qword ptr [rbp - 0x10]
    rax = v9177;

    // 0x1816848e8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8503;

    // 0x18168490c: mov rbx, r12
    rbx = v9415;

    // 0x18168490f: sub rbx, rcx
    rbx = v9419;

    // 0x181684912: mov r13, qword ptr [rbp - 0x18]
    r13 = v7875;

    // 0x181684916: add r13, rbx
    r13 = v9429;

    // 0x181684919: imul r13, rsi
    r13 = t426;

    // 0x18168491d: add rbx, qword ptr [rbp - 0x98]
    rbx = v8214;

    // 0x181684924: add r14, rcx
    r14 = v9401;

    // 0x181684927: sub r12, r13
    r12 = t427;

    // 0x18168492a: sub rbx, r13
    rbx = t428;

    // 0x18168492d: add r14, r13
    r14 = v9439;

    // 0x181684930: imul r12, qword ptr [rbp - 8]
    r12 = t429;

    // 0x181684935: sub rbx, r12
    rbx = t430;

    // 0x181684938: add r14, r12
    r14 = t431;

    // 0x18168493b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7998;

    // 0x18168493f: imul rbx, rcx
    rbx = t432;

    // 0x181684943: add r14, rbx
    r14 = t433;

    // 0x181684958: mov rax, qword ptr [rbp - 0x28]
    rax = v8869;

    // 0x181684960: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9226;

    // 0x181684964: mov r14, rdx
    r14 = v9538;

    // 0x18168497e: add r13, rbx
    r13 = v9534;

    // 0x181684985: add r12, qword ptr [rbp - 0xa0]
    r12 = v8227;

    // 0x181684990: add r14, r12
    r14 = v9566;

    // 0x181684993: mov rbx, rcx
    rbx = v9503;

    // 0x181684996: imul r14, rcx
    r14 = t434;

    // 0x18168499a: add r14, r13
    r14 = v9588;

    // 0x1816849a4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8160;

    // 0x1816849b2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8240;

    // 0x1816849b9: sub rcx, rax
    rcx = v9624;

    // 0x1816849bc: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t435;

    // 0x1816849c4: add rcx, rax
    rcx = v9634;

    // 0x1816849ce: or rdx, rbx
    rdx = t436;

    // 0x1816849db: imul rsi, rdx
    rsi = t437;

    // 0x1816849e9: add rdx, rsi
    rdx = t438;

    // 0x1816849fb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8603;

    // 0x1816849ff: sub r9, rcx
    r9 = t439;

    // 0x181684a0c: add rdx, r9
    rdx = t440;

    // 0x181684a0f: add rcx, qword ptr [rbp - 0x50]
    rcx = t441;

    // 0x181684a1d: add rsi, rcx
    rsi = t442;

    // 0x181684a20: imul rdx, rbx
    rdx = t443;

    // 0x181684a24: add rsi, rdx
    rsi = t444;

    // 0x181684a2e: add r11, qword ptr [rbp - 0xc8]
    r11 = v8201;

    // 0x181684a35: sub r8, r10
    r8 = t445;

    // 0x181684a42: add rdx, r8
    rdx = t446;

    // 0x181684a45: imul rdx, qword ptr [rbp - 8]
    rdx = t447;

    // 0x181684a4a: sub r8, rdx
    r8 = t448;

    // 0x181684a57: add rsi, r8
    rsi = t449;

    // 0x181684a5a: imul rsi, rbx
    rsi = t450;

    // 0x181684a5e: add rdi, r11
    rdi = t451;

    // 0x181684a61: add rdi, r10
    rdi = t452;

    // 0x181684a64: add rdi, rdx
    rdi = t453;

    // 0x181684a67: add rdi, rsi
    rdi = t454;

    // 0x181684a74: add rax, rdi
    rax = t455;

    // 0x181684a77: add rax, qword ptr [rbp - 0x10]
    rax = t456;

    // 0x181684a7b: mov r12, r15
    r12 = v9369;

    // 0x181684a85: pop rbp
    rbp = v7108;

    // 0x1803ead2f: mov rsp, r12
    rsp = v9858;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5893;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9361;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9509;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9592;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6398;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6427;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6467;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6539;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6570;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9611;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9638;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9680;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6667;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6686;

    // 0x180198963: mov rdi, rcx
    rdi = v9900;

    // 0x180198970: mov r8, rcx
    r8 = v9900;

    // 0x180198973: imul r8, rax
    r8 = t457;

    // 0x180198977: mov r14, r8
    r14 = v10038;

    // 0x18019897a: shr r14, 0x20
    r14 = t458;

    // 0x18019897e: mov rcx, r8
    rcx = v10038;

    // 0x180198981: shr rcx, 0x3c
    rcx = t459;

    // 0x180198985: shr r14, cl
    r14 = t460;

    // 0x180198988: mov rsi, rdx
    rsi = v9902;

    // 0x18019898b: xor r14, r8
    r14 = t461;

    // 0x18019898e: imul r14, rax
    r14 = t462;

    // 0x180198992: xor r14, rdi
    r14 = t463;

    // 0x18019899f: imul rax, r14
    rax = t464;

    // 0x1801989aa: neg rax
    rax = t465;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t466;

    // 0x1801989c6: neg rax
    rax = t467;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t468;

    // 0x1801989e2: neg rax
    rax = t469;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t470;

    // 0x180198a01: xor r8, rdi
    r8 = t471;

    // 0x180198a04: xor r8, rax
    r8 = t472;

    // 0x180198a11: imul rax, r14
    rax = t473;

    // 0x180198a1c: sub r9, rax
    r9 = t474;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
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
    *(uint8_t*)0x7fff001fee7f = t482;
    *(uint8_t*)0x7fff001fee7e = t483;
    *(uint8_t*)0x7fff001fee7d = t484;
    *(uint8_t*)0x7fff001fee7c = t485;
    *(uint8_t*)0x7fff001fee7b = t486;
    *(uint8_t*)0x7fff001fee7a = t487;
    *(uint8_t*)0x7fff001fee79 = t488;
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
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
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
    *(uint8_t*)0x7fff001feebf = t496;
    *(uint8_t*)0x7fff001feebe = t497;
    *(uint8_t*)0x7fff001feebd = t498;
    *(uint8_t*)0x7fff001feebc = t499;
    *(uint8_t*)0x7fff001feebb = t500;
    *(uint8_t*)0x7fff001feeba = t501;
    *(uint8_t*)0x7fff001feeb9 = t502;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t503;
    *(uint8_t*)0x7fff001feec6 = t504;
    *(uint8_t*)0x7fff001feec5 = t505;
    *(uint8_t*)0x7fff001feec4 = t506;
    *(uint8_t*)0x7fff001feec3 = t507;
    *(uint8_t*)0x7fff001feec2 = t508;
    *(uint8_t*)0x7fff001feec1 = t509;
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
    *(uint8_t*)0x7fff001feee7 = t510;
    *(uint8_t*)0x7fff001feee6 = t511;
    *(uint8_t*)0x7fff001feee5 = t512;
    *(uint8_t*)0x7fff001feee4 = t513;
    *(uint8_t*)0x7fff001feee3 = t514;
    *(uint8_t*)0x7fff001feee2 = t515;
    *(uint8_t*)0x7fff001feee1 = t516;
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
    *(uint8_t*)0x7fff001feeff = t517;
    *(uint8_t*)0x7fff001feefe = t518;
    *(uint8_t*)0x7fff001feefd = t519;
    *(uint8_t*)0x7fff001feefc = t520;
    *(uint8_t*)0x7fff001feefb = t521;
    *(uint8_t*)0x7fff001feefa = t522;
    *(uint8_t*)0x7fff001feef9 = t523;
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
    *(uint8_t*)0x7fff001fef0f = t524;
    *(uint8_t*)0x7fff001fef0e = t525;
    *(uint8_t*)0x7fff001fef0d = t526;
    *(uint8_t*)0x7fff001fef0c = t527;
    *(uint8_t*)0x7fff001fef0b = t528;
    *(uint8_t*)0x7fff001fef0a = t529;
    *(uint8_t*)0x7fff001fef09 = t530;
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
    *(uint8_t*)0x7fff001fef37 = t531;
    *(uint8_t*)0x7fff001fef36 = t532;
    *(uint8_t*)0x7fff001fef35 = t533;
    *(uint8_t*)0x7fff001fef34 = t534;
    *(uint8_t*)0x7fff001fef33 = t535;
    *(uint8_t*)0x7fff001fef32 = t536;
    *(uint8_t*)0x7fff001fef31 = t537;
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
    *(uint8_t*)0x7fff001fef67 = t538;
    *(uint8_t*)0x7fff001fef66 = t539;
    *(uint8_t*)0x7fff001fef65 = t540;
    *(uint8_t*)0x7fff001fef64 = t541;
    *(uint8_t*)0x7fff001fef63 = t542;
    *(uint8_t*)0x7fff001fef62 = t543;
    *(uint8_t*)0x7fff001fef61 = t544;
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
    *(uint8_t*)0x7fff001fef7f = t545;
    *(uint8_t*)0x7fff001fef7e = t546;
    *(uint8_t*)0x7fff001fef7d = t547;
    *(uint8_t*)0x7fff001fef7c = t548;
    *(uint8_t*)0x7fff001fef7b = t549;
    *(uint8_t*)0x7fff001fef7a = t550;
    *(uint8_t*)0x7fff001fef79 = t551;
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
    *(uint8_t*)0x7fff001fefbf = t552;
    *(uint8_t*)0x7fff001fefbe = t553;
    *(uint8_t*)0x7fff001fefbd = t554;
    *(uint8_t*)0x7fff001fefbc = t555;
    *(uint8_t*)0x7fff001fefbb = t556;
    *(uint8_t*)0x7fff001fefba = t557;
    *(uint8_t*)0x7fff001fefb9 = t558;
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

    // 0x1803a0c96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c84d98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c84da9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806ea3c1: push rbp
    *(uint8_t*)0x7fff001fee37 = t552;
    *(uint8_t*)0x7fff001fee36 = t553;
    *(uint8_t*)0x7fff001fee35 = t554;
    *(uint8_t*)0x7fff001fee34 = t555;
    *(uint8_t*)0x7fff001fee33 = t556;
    *(uint8_t*)0x7fff001fee32 = t557;
    *(uint8_t*)0x7fff001fee31 = t558;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ea3d4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1806ea3f4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdebcb369325f7e12;

    // 0x1806ea3fd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x1806ea41b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2854;

    // 0x1806ea433: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2891;

    // 0x1806ea443: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4f4116ecbd6cdd20;

    // 0x1806ea458: cmp r14, rax
    *(bytes<0>*)<sym> = 0x86afa5f5cdd4fec;

    // 0x1806ea45e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2944;

    // 0x1806ea4d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3084;

    // 0x1806ea508: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3046;

    // 0x1806ea51e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3182;

    // 0x1806ea56a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8f843c7eeec218f1;

    // 0x1806ea570: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3293;

    // 0x1806ea583: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t559;
    *(uint8_t*)0x7fff001fecd6 = t560;
    *(uint8_t*)0x7fff001fecd5 = t561;
    *(uint8_t*)0x7fff001fecd4 = t562;
    *(uint8_t*)0x7fff001fecd3 = t563;
    *(uint8_t*)0x7fff001fecd2 = t564;
    *(uint8_t*)0x7fff001fecd1 = t565;
    *(uint64_t*)0x7fff001fecd0 = v3310;

    // 0x1806ea5c0: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3369;

    // 0x1806ea60a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t566;
    *(uint8_t*)0x7fff001fed76 = t567;
    *(uint8_t*)0x7fff001fed75 = t568;
    *(uint8_t*)0x7fff001fed74 = t569;
    *(uint8_t*)0x7fff001fed73 = t570;
    *(uint8_t*)0x7fff001fed72 = t571;
    *(uint8_t*)0x7fff001fed71 = t572;
    *(uint64_t*)0x7fff001fed70 = v3325;

    // 0x1806ea639: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t573;
    *(uint8_t*)0x7fff001fece6 = t574;
    *(uint8_t*)0x7fff001fece5 = t575;
    *(uint8_t*)0x7fff001fece4 = t576;
    *(uint8_t*)0x7fff001fece3 = t577;
    *(uint8_t*)0x7fff001fece2 = t578;
    *(uint8_t*)0x7fff001fece1 = t579;
    *(uint64_t*)0x7fff001fece0 = v3511;

    // 0x1806ea64a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t580;
    *(uint8_t*)0x7fff001fede6 = t581;
    *(uint8_t*)0x7fff001fede5 = t582;
    *(uint8_t*)0x7fff001fede4 = t583;
    *(uint8_t*)0x7fff001fede3 = t584;
    *(uint8_t*)0x7fff001fede2 = t585;
    *(uint8_t*)0x7fff001fede1 = t586;
    *(uint64_t*)0x7fff001fede0 = v3456;

    // 0x1806ea683: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t587;
    *(uint8_t*)0x7fff001fecde = t588;
    *(uint8_t*)0x7fff001fecdd = t589;
    *(uint8_t*)0x7fff001fecdc = t590;
    *(uint8_t*)0x7fff001fecdb = t591;
    *(uint8_t*)0x7fff001fecda = t592;
    *(uint8_t*)0x7fff001fecd9 = t593;
    *(uint64_t*)0x7fff001fecd8 = v3602;

    // 0x1806ea6a1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t594;
    *(uint8_t*)0x7fff001fecee = t595;
    *(uint8_t*)0x7fff001feced = t596;
    *(uint8_t*)0x7fff001fecec = t597;
    *(uint8_t*)0x7fff001feceb = t598;
    *(uint8_t*)0x7fff001fecea = t599;
    *(uint8_t*)0x7fff001fece9 = t600;
    *(uint64_t*)0x7fff001fece8 = v3642;

    // 0x1806ea6ab: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2925;

    // 0x1806ea735: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t601;
    *(uint8_t*)0x7fff001fee06 = t602;
    *(uint8_t*)0x7fff001fee05 = t603;
    *(uint8_t*)0x7fff001fee04 = t604;
    *(uint8_t*)0x7fff001fee03 = t605;
    *(uint8_t*)0x7fff001fee02 = t606;
    *(uint8_t*)0x7fff001fee01 = t607;
    *(uint64_t*)0x7fff001fee00 = v3715;

    // 0x1806ea768: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t608;
    *(uint8_t*)0x7fff001fed56 = t609;
    *(uint8_t*)0x7fff001fed55 = t610;
    *(uint8_t*)0x7fff001fed54 = t611;
    *(uint8_t*)0x7fff001fed53 = t612;
    *(uint8_t*)0x7fff001fed52 = t613;
    *(uint8_t*)0x7fff001fed51 = t614;
    *(uint64_t*)0x7fff001fed50 = v3811;

    // 0x1806ea7bb: and r13d, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x1806ea7c8: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x1806ea881: and edx, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x1806ea884: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t617;
    *(uint8_t*)0x7fff001fed96 = t618;
    *(uint8_t*)0x7fff001fed95 = t619;
    *(uint8_t*)0x7fff001fed94 = t620;
    *(uint8_t*)0x7fff001fed93 = t621;
    *(uint8_t*)0x7fff001fed92 = t622;
    *(uint8_t*)0x7fff001fed91 = t623;
    *(uint64_t*)0x7fff001fed90 = v4230;

    // 0x1806ea8ac: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v4044;

    // 0x1806ea8df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd547186ab187af41;

    // 0x1806ea8f3: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4362;

    // 0x1806ea905: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4382;

    // 0x1806ea919: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4411;

    // 0x1806ea921: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4424;

    // 0x1806ea92b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4437;

    // 0x1806ea933: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4455;

    // 0x1806ea93d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t624;
    *(uint8_t*)0x7fff001fed46 = t625;
    *(uint8_t*)0x7fff001fed45 = t626;
    *(uint8_t*)0x7fff001fed44 = t627;
    *(uint8_t*)0x7fff001fed43 = t621;
    *(uint8_t*)0x7fff001fed42 = t622;
    *(uint8_t*)0x7fff001fed41 = t623;
    *(uint64_t*)0x7fff001fed40 = v4409;

    // 0x1806ea947: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t628;
    *(uint8_t*)0x7fff001fedc6 = t629;
    *(uint8_t*)0x7fff001fedc5 = t630;
    *(uint8_t*)0x7fff001fedc4 = t631;
    *(uint8_t*)0x7fff001fedc3 = t632;
    *(uint8_t*)0x7fff001fedc2 = t633;
    *(uint8_t*)0x7fff001fedc1 = t634;
    *(uint64_t*)0x7fff001fedc0 = v3995;

    // 0x1806ea9c8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4599;

    // 0x1806ea9f6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t635;
    *(uint8_t*)0x7fff001fed16 = t636;
    *(uint8_t*)0x7fff001fed15 = t637;
    *(uint8_t*)0x7fff001fed14 = t638;
    *(uint8_t*)0x7fff001fed13 = t639;
    *(uint8_t*)0x7fff001fed12 = t640;
    *(uint8_t*)0x7fff001fed11 = t641;
    *(uint64_t*)0x7fff001fed10 = v4628;

    // 0x1806eaa06: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t642;
    *(uint8_t*)0x7fff001fed06 = t643;
    *(uint8_t*)0x7fff001fed05 = t644;
    *(uint8_t*)0x7fff001fed04 = t645;
    *(uint8_t*)0x7fff001fed03 = t646;
    *(uint8_t*)0x7fff001fed02 = t647;
    *(uint8_t*)0x7fff001fed01 = t648;
    *(uint64_t*)0x7fff001fed00 = v4647;

    // 0x1806eaa10: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t649;
    *(uint8_t*)0x7fff001fed36 = t650;
    *(uint8_t*)0x7fff001fed35 = t651;
    *(uint8_t*)0x7fff001fed34 = t652;
    *(uint8_t*)0x7fff001fed33 = t653;
    *(uint8_t*)0x7fff001fed32 = t654;
    *(uint8_t*)0x7fff001fed31 = t655;
    *(uint64_t*)0x7fff001fed30 = v4662;

    // 0x1806eaa20: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4681;

    // 0x1806eaa32: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t656;
    *(uint8_t*)0x7fff001fed26 = t657;
    *(uint8_t*)0x7fff001fed25 = t658;
    *(uint8_t*)0x7fff001fed24 = t659;
    *(uint8_t*)0x7fff001fed23 = t660;
    *(uint8_t*)0x7fff001fed22 = t661;
    *(uint8_t*)0x7fff001fed21 = t662;
    *(uint64_t*)0x7fff001fed20 = v4698;

    // 0x1806eaa42: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4717;

    // 0x1806eaa5c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v4738;

    // 0x1806eaa81: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4f4116ecbd6cdd1f;

    // 0x1806eaad5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4849;

    // 0x1806eaae1: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1806eaaf4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t663;
    *(uint8_t*)0x7fff001fed4e = t664;
    *(uint8_t*)0x7fff001fed4d = t665;
    *(uint8_t*)0x7fff001fed4c = t666;
    *(uint8_t*)0x7fff001fed4b = t667;
    *(uint8_t*)0x7fff001fed4a = t668;
    *(uint8_t*)0x7fff001fed49 = t669;
    *(uint64_t*)0x7fff001fed48 = v4879;

    // 0x1806eab02: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t670;
    *(uint8_t*)0x7fff001fed8e = t671;
    *(uint8_t*)0x7fff001fed8d = t672;
    *(uint8_t*)0x7fff001fed8c = t673;
    *(uint8_t*)0x7fff001fed8b = t674;
    *(uint8_t*)0x7fff001fed8a = t675;
    *(uint8_t*)0x7fff001fed89 = t676;
    *(uint64_t*)0x7fff001fed88 = v4892;

    // 0x1806eab10: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v4905;

    // 0x1806eab33: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4920;

    // 0x1806eab43: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x110;

    // 0x1806eab58: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806eabad: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t684;
    *(uint8_t*)0x7fff001fed7e = t685;
    *(uint8_t*)0x7fff001fed7d = t686;
    *(uint8_t*)0x7fff001fed7c = t687;
    *(uint8_t*)0x7fff001fed7b = t688;
    *(uint8_t*)0x7fff001fed7a = t689;
    *(uint8_t*)0x7fff001fed79 = t690;
    *(uint64_t*)0x7fff001fed78 = v4593;

    // 0x1806eabb8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t691;
    *(uint8_t*)0x7fff001fed1e = t692;
    *(uint8_t*)0x7fff001fed1d = t693;
    *(uint8_t*)0x7fff001fed1c = t694;
    *(uint8_t*)0x7fff001fed1b = t695;
    *(uint8_t*)0x7fff001fed1a = t696;
    *(uint8_t*)0x7fff001fed19 = t697;
    *(uint64_t*)0x7fff001fed18 = v5125;

    // 0x1806eabe5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t698;
    *(uint8_t*)0x7fff001fedde = t699;
    *(uint8_t*)0x7fff001feddd = t700;
    *(uint8_t*)0x7fff001feddc = t701;
    *(uint8_t*)0x7fff001feddb = t702;
    *(uint8_t*)0x7fff001fedda = t703;
    *(uint8_t*)0x7fff001fedd9 = t704;
    *(uint64_t*)0x7fff001fedd8 = v5168;

    // 0x1806eac00: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fed67 = t705;
    *(uint8_t*)0x7fff001fed66 = t706;
    *(uint8_t*)0x7fff001fed65 = t707;
    *(uint8_t*)0x7fff001fed64 = t708;
    *(uint8_t*)0x7fff001fed63 = t709;
    *(uint8_t*)0x7fff001fed62 = t710;
    *(uint8_t*)0x7fff001fed61 = t711;
    *(uint64_t*)0x7fff001fed60 = v5203;

    // 0x1806eac53: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5293;

    // 0x1806eac8b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5359;

    // 0x1806eac9a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t712;
    *(uint8_t*)0x7fff001fedd6 = t713;
    *(uint8_t*)0x7fff001fedd5 = t714;
    *(uint8_t*)0x7fff001fedd4 = t715;
    *(uint8_t*)0x7fff001fedd3 = t716;
    *(uint8_t*)0x7fff001fedd2 = t717;
    *(uint8_t*)0x7fff001fedd1 = t718;
    *(uint64_t*)0x7fff001fedd0 = v5388;

    // 0x1806eadd6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t719;
    *(uint8_t*)0x7fff001fee1e = t720;
    *(uint8_t*)0x7fff001fee1d = t721;
    *(uint8_t*)0x7fff001fee1c = t722;
    *(uint8_t*)0x7fff001fee1b = t723;
    *(uint8_t*)0x7fff001fee1a = t724;
    *(uint8_t*)0x7fff001fee19 = t725;
    *(uint64_t*)0x7fff001fee18 = v5742;

    // 0x1806eae52: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5871;

    // 0x1806eaed4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t726;
    *(uint8_t*)0x7fff001fede6 = t727;
    *(uint8_t*)0x7fff001fede5 = t728;
    *(uint8_t*)0x7fff001fede4 = t729;
    *(uint8_t*)0x7fff001fede3 = t730;
    *(uint8_t*)0x7fff001fede2 = t731;
    *(uint8_t*)0x7fff001fede1 = t732;
    *(uint64_t*)0x7fff001fede0 = v5780;

    // 0x1806eaee6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v5903;

    // 0x1806eaf79: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v6203;

    // 0x1806eaf7c: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t747;
    *(uint8_t*)0x7fff001fee4e = t748;
    *(uint8_t*)0x7fff001fee4d = t749;
    *(uint8_t*)0x7fff001fee4c = t750;
    *(uint8_t*)0x7fff001fee4b = t751;
    *(uint8_t*)0x7fff001fee4a = t752;
    *(uint8_t*)0x7fff001fee49 = t753;
    *(uint64_t*)0x7fff001fee48 = v5893;

    // 0x1806eaf80: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t754;
    *(uint8_t*)0x7fff001fee7e = t755;
    *(uint8_t*)0x7fff001fee7d = t756;
    *(uint8_t*)0x7fff001fee7c = t757;
    *(uint8_t*)0x7fff001fee7b = t758;
    *(uint8_t*)0x7fff001fee7a = t759;
    *(uint8_t*)0x7fff001fee79 = t760;
    *(uint64_t*)0x7fff001fee78 = v5990;

    // 0x1806eaf84: mov qword ptr [rbx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t761;
    *(uint8_t*)0x7fff001feebe = t762;
    *(uint8_t*)0x7fff001feebd = t763;
    *(uint8_t*)0x7fff001feebc = t764;
    *(uint8_t*)0x7fff001feebb = t765;
    *(uint8_t*)0x7fff001feeba = t766;
    *(uint8_t*)0x7fff001feeb9 = t767;
    *(uint64_t*)0x7fff001feeb8 = v6092;

    // 0x1806eaf88: mov qword ptr [rbx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t768;
    *(uint8_t*)0x7fff001feec6 = t769;
    *(uint8_t*)0x7fff001feec5 = t770;
    *(uint8_t*)0x7fff001feec4 = t771;
    *(uint8_t*)0x7fff001feec3 = t772;
    *(uint8_t*)0x7fff001feec2 = t773;
    *(uint8_t*)0x7fff001feec1 = t774;
    *(uint64_t*)0x7fff001feec0 = v6158;

    // 0x1806eb024: movzx edx, dl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x1806eb031: mov qword ptr [rbx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t777;
    *(uint8_t*)0x7fff001feee6 = t778;
    *(uint8_t*)0x7fff001feee5 = t779;
    *(uint8_t*)0x7fff001feee4 = t780;
    *(uint8_t*)0x7fff001feee3 = t781;
    *(uint8_t*)0x7fff001feee2 = t782;
    *(uint8_t*)0x7fff001feee1 = t783;
    *(uint64_t*)0x7fff001feee0 = v6398;

    // 0x1806eb055: mov qword ptr [rbx + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t784;
    *(uint8_t*)0x7fff001feefe = t785;
    *(uint8_t*)0x7fff001feefd = t786;
    *(uint8_t*)0x7fff001feefc = t787;
    *(uint8_t*)0x7fff001feefb = t788;
    *(uint8_t*)0x7fff001feefa = t789;
    *(uint8_t*)0x7fff001feef9 = t790;
    *(uint64_t*)0x7fff001feef8 = v6427;

    // 0x1806eb06d: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t791;
    *(uint8_t*)0x7fff001fef0e = t792;
    *(uint8_t*)0x7fff001fef0d = t793;
    *(uint8_t*)0x7fff001fef0c = t794;
    *(uint8_t*)0x7fff001fef0b = t795;
    *(uint8_t*)0x7fff001fef0a = t796;
    *(uint8_t*)0x7fff001fef09 = t797;
    *(uint64_t*)0x7fff001fef08 = v6467;

    // 0x1806eb0c1: mov qword ptr [rbx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t798;
    *(uint8_t*)0x7fff001fef36 = t799;
    *(uint8_t*)0x7fff001fef35 = t800;
    *(uint8_t*)0x7fff001fef34 = t801;
    *(uint8_t*)0x7fff001fef33 = t802;
    *(uint8_t*)0x7fff001fef32 = t803;
    *(uint8_t*)0x7fff001fef31 = t804;
    *(uint64_t*)0x7fff001fef30 = v6539;

    // 0x1806eb0d2: mov qword ptr [rbx + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6570;

    // 0x1806eb0ff: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t805;
    *(uint8_t*)0x7fff001fef66 = t806;
    *(uint8_t*)0x7fff001fef65 = t807;
    *(uint8_t*)0x7fff001fef64 = t808;
    *(uint8_t*)0x7fff001fef63 = t809;
    *(uint8_t*)0x7fff001fef62 = t810;
    *(uint8_t*)0x7fff001fef61 = t811;
    *(uint64_t*)0x7fff001fef60 = v6612;

    // 0x1806eb10d: mov qword ptr [rbx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t812;
    *(uint8_t*)0x7fff001fef7e = t813;
    *(uint8_t*)0x7fff001fef7d = t814;
    *(uint8_t*)0x7fff001fef7c = t815;
    *(uint8_t*)0x7fff001fef7b = t816;
    *(uint8_t*)0x7fff001fef7a = t817;
    *(uint8_t*)0x7fff001fef79 = t818;
    *(uint64_t*)0x7fff001fef78 = v6627;

    // 0x1806eb11b: mov qword ptr [rbx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6640;

    // 0x1806eb137: mov qword ptr [rbx + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t819;
    *(uint8_t*)0x7fff001fefbe = t820;
    *(uint8_t*)0x7fff001fefbd = t821;
    *(uint8_t*)0x7fff001fefbc = t822;
    *(uint8_t*)0x7fff001fefbb = t823;
    *(uint8_t*)0x7fff001fefba = t824;
    *(uint8_t*)0x7fff001fefb9 = t825;
    *(uint64_t*)0x7fff001fefb8 = v6667;

    // 0x1806eb145: mov qword ptr [rbx + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6686;

    // 0x1806eb1ff: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t826;
    *(uint8_t*)0x7fff001fefde = t827;
    *(uint8_t*)0x7fff001fefdd = t828;
    *(uint8_t*)0x7fff001fefdc = t829;
    *(uint8_t*)0x7fff001fefdb = t830;
    *(uint8_t*)0x7fff001fefda = t831;
    *(uint8_t*)0x7fff001fefd9 = t832;
    *(uint64_t*)0x7fff001fefd8 = v6891;

    // 0x181684159: push rbp
    *(uint8_t*)0x7fff001fee37 = t833;
    *(uint8_t*)0x7fff001fee36 = t834;
    *(uint8_t*)0x7fff001fee35 = t835;
    *(uint8_t*)0x7fff001fee34 = t836;
    *(uint8_t*)0x7fff001fee33 = t837;
    *(uint8_t*)0x7fff001fee32 = t838;
    *(uint8_t*)0x7fff001fee31 = t839;
    *(uint64_t*)0x7fff001fee30 = v7108;

    // 0x181684190: cmp r9, rax
    *(bytes<0>*)<sym> = t840;

    // 0x1816841a3: cmp r9, rax
    *(bytes<0>*)<sym> = t841;

    // 0x1816841a9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7181;

    // 0x1816841b7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7196;

    // 0x1816841bb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7137;

    // 0x1816841df: cmp r9, rax
    *(bytes<0>*)<sym> = t842;

    // 0x1816841e8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7265;

    // 0x181684233: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t843;
    *(uint8_t*)0x7fff001fee1e = t844;
    *(uint8_t*)0x7fff001fee1d = t845;
    *(uint8_t*)0x7fff001fee1c = t846;
    *(uint8_t*)0x7fff001fee1b = t847;
    *(uint8_t*)0x7fff001fee1a = t848;
    *(uint8_t*)0x7fff001fee19 = t849;
    *(uint64_t*)0x7fff001fee18 = v7354;

    // 0x18168429f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t850;
    *(uint8_t*)0x7fff001fee2e = t851;
    *(uint8_t*)0x7fff001fee2d = t852;
    *(uint8_t*)0x7fff001fee2c = t853;
    *(uint8_t*)0x7fff001fee2b = t854;
    *(uint8_t*)0x7fff001fee2a = t855;
    *(uint8_t*)0x7fff001fee29 = t856;
    *(uint64_t*)0x7fff001fee28 = v7484;

    // 0x1816842ad: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t857;
    *(uint8_t*)0x7fff001fee26 = t858;
    *(uint8_t*)0x7fff001fee25 = t859;
    *(uint8_t*)0x7fff001fee24 = t860;
    *(uint8_t*)0x7fff001fee23 = t861;
    *(uint8_t*)0x7fff001fee22 = t862;
    *(uint8_t*)0x7fff001fee21 = t863;
    *(uint64_t*)0x7fff001fee20 = v7135;

    // 0x181684392: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7098;

    // 0x18168439c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t864;
    *(uint8_t*)0x7fff001fee06 = t865;
    *(uint8_t*)0x7fff001fee05 = t866;
    *(uint8_t*)0x7fff001fee04 = t867;
    *(uint8_t*)0x7fff001fee03 = t868;
    *(uint8_t*)0x7fff001fee02 = t869;
    *(uint8_t*)0x7fff001fee01 = t870;
    *(uint64_t*)0x7fff001fee00 = v7644;

    // 0x1816843cf: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t871;
    *(uint8_t*)0x7fff001fedc6 = t872;
    *(uint8_t*)0x7fff001fedc5 = t873;
    *(uint8_t*)0x7fff001fedc4 = t874;
    *(uint8_t*)0x7fff001fedc3 = t875;
    *(uint8_t*)0x7fff001fedc2 = t876;
    *(uint8_t*)0x7fff001fedc1 = t877;
    *(uint64_t*)0x7fff001fedc0 = v7698;

    // 0x1816843eb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t878;
    *(uint8_t*)0x7fff001fee1e = t879;
    *(uint8_t*)0x7fff001fee1d = t880;
    *(uint8_t*)0x7fff001fee1c = t881;
    *(uint8_t*)0x7fff001fee1b = t882;
    *(uint8_t*)0x7fff001fee1a = t883;
    *(uint8_t*)0x7fff001fee19 = t884;
    *(uint64_t*)0x7fff001fee18 = v7875;

    // 0x1816843f2: mov edx, r11d
    *(bytes<0>*)<sym> = t885;

    // 0x18168443c: cmp r12, rax
    *(bytes<0>*)<sym> = t886;

    // 0x181684447: movzx eax, dil
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x18168444b: and ecx, eax
    *(bytes<0>*)<sym> = t889;

    // 0x181684450: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t890;
    *(uint8_t*)0x7fff001fedee = t891;
    *(uint8_t*)0x7fff001feded = t892;
    *(uint8_t*)0x7fff001fedec = t893;
    *(uint8_t*)0x7fff001fedeb = t894;
    *(uint8_t*)0x7fff001fedea = t895;
    *(uint8_t*)0x7fff001fede9 = t896;
    *(uint64_t*)0x7fff001fede8 = v7998;

    // 0x181684458: mov eax, r11d
    *(bytes<0>*)<sym> = t885;

    // 0x18168445d: movzx ecx, dl
    *(bytes<0>*)<sym> = t897;
    *(bytes<0>*)<sym> = t898;

    // 0x181684460: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t899;
    *(uint8_t*)0x7fff001fee2e = t900;
    *(uint8_t*)0x7fff001fee2d = t901;
    *(uint8_t*)0x7fff001fee2c = t902;
    *(uint8_t*)0x7fff001fee2b = t903;
    *(uint8_t*)0x7fff001fee2a = t904;
    *(uint8_t*)0x7fff001fee29 = t905;
    *(uint64_t*)0x7fff001fee28 = v8032;

    // 0x18168446a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t906;
    *(uint8_t*)0x7fff001feda6 = t907;
    *(uint8_t*)0x7fff001feda5 = t908;
    *(uint8_t*)0x7fff001feda4 = t909;
    *(uint8_t*)0x7fff001feda3 = t910;
    *(uint8_t*)0x7fff001feda2 = t911;
    *(uint8_t*)0x7fff001feda1 = t912;
    *(uint64_t*)0x7fff001feda0 = v8047;

    // 0x181684480: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8088;

    // 0x18168448a: mov ebx, esi
    *(bytes<0>*)<sym> = t913;

    // 0x18168448e: movzx ecx, cl
    *(bytes<0>*)<sym> = t914;
    *(bytes<0>*)<sym> = t915;

    // 0x181684494: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t916;
    *(uint8_t*)0x7fff001fed76 = t917;
    *(uint8_t*)0x7fff001fed75 = t918;
    *(uint8_t*)0x7fff001fed74 = t919;
    *(uint8_t*)0x7fff001fed73 = t920;
    *(uint8_t*)0x7fff001fed72 = t921;
    *(uint8_t*)0x7fff001fed71 = t922;
    *(uint64_t*)0x7fff001fed70 = v8124;

    // 0x1816844c2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t923;
    *(uint8_t*)0x7fff001fed86 = t924;
    *(uint8_t*)0x7fff001fed85 = t925;
    *(uint8_t*)0x7fff001fed84 = t926;
    *(uint8_t*)0x7fff001fed83 = t927;
    *(uint8_t*)0x7fff001fed82 = t928;
    *(uint8_t*)0x7fff001fed81 = t929;
    *(uint64_t*)0x7fff001fed80 = v8160;

    // 0x1816844cc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t930;
    *(uint8_t*)0x7fff001fede6 = t931;
    *(uint8_t*)0x7fff001fede5 = t932;
    *(uint8_t*)0x7fff001fede4 = t933;
    *(uint8_t*)0x7fff001fede3 = t934;
    *(uint8_t*)0x7fff001fede2 = t935;
    *(uint8_t*)0x7fff001fede1 = t936;
    *(uint64_t*)0x7fff001fede0 = v8175;

    // 0x1816844d4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t937;
    *(uint8_t*)0x7fff001fedae = t938;
    *(uint8_t*)0x7fff001fedad = t939;
    *(uint8_t*)0x7fff001fedac = t940;
    *(uint8_t*)0x7fff001fedab = t941;
    *(uint8_t*)0x7fff001fedaa = t942;
    *(uint8_t*)0x7fff001feda9 = t943;
    *(uint64_t*)0x7fff001feda8 = v8188;

    // 0x1816844df: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v8201;

    // 0x1816844ea: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t944;
    *(uint8_t*)0x7fff001fed9e = t945;
    *(uint8_t*)0x7fff001fed9d = t946;
    *(uint8_t*)0x7fff001fed9c = t947;
    *(uint8_t*)0x7fff001fed9b = t948;
    *(uint8_t*)0x7fff001fed9a = t949;
    *(uint8_t*)0x7fff001fed99 = t950;
    *(uint64_t*)0x7fff001fed98 = v8214;

    // 0x1816844f8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t951;
    *(uint8_t*)0x7fff001fed96 = t952;
    *(uint8_t*)0x7fff001fed95 = t953;
    *(uint8_t*)0x7fff001fed94 = t954;
    *(uint8_t*)0x7fff001fed93 = t955;
    *(uint8_t*)0x7fff001fed92 = t956;
    *(uint8_t*)0x7fff001fed91 = t957;
    *(uint64_t*)0x7fff001fed90 = v8227;

    // 0x181684506: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t958;
    *(uint8_t*)0x7fff001fed8e = t959;
    *(uint8_t*)0x7fff001fed8d = t960;
    *(uint8_t*)0x7fff001fed8c = t961;
    *(uint8_t*)0x7fff001fed8b = t962;
    *(uint8_t*)0x7fff001fed8a = t963;
    *(uint8_t*)0x7fff001fed89 = t964;
    *(uint64_t*)0x7fff001fed88 = v8240;

    // 0x181684514: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8253;

    // 0x18168454d: movzx ecx, bl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x181684578: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t967;
    *(uint8_t*)0x7fff001fedd6 = t968;
    *(uint8_t*)0x7fff001fedd5 = t969;
    *(uint8_t*)0x7fff001fedd4 = t970;
    *(uint8_t*)0x7fff001fedd3 = t971;
    *(uint8_t*)0x7fff001fedd2 = t972;
    *(uint8_t*)0x7fff001fedd1 = t973;
    *(uint64_t*)0x7fff001fedd0 = v7893;

    // 0x18168464b: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x40;
    *(uint8_t*)0x7fff001fedfe = 0x39;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0xe1;
    *(uint8_t*)0x7fff001fedfb = 0xad;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xe6;
    *(uint64_t*)0x7fff001fedf8 = v8603;

    // 0x18168467d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8503;

    // 0x1816846ba: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8741;

    // 0x1816846fb: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fed67 = t974;
    *(uint8_t*)0x7fff001fed66 = t975;
    *(uint8_t*)0x7fff001fed65 = t976;
    *(uint8_t*)0x7fff001fed64 = t977;
    *(uint8_t*)0x7fff001fed63 = t978;
    *(uint8_t*)0x7fff001fed62 = t979;
    *(uint8_t*)0x7fff001fed61 = t980;
    *(uint64_t*)0x7fff001fed60 = v8812;

    // 0x181684718: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbc3fa79bddb71b37;

    // 0x181684729: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8869;

    // 0x181684764: and r12d, ecx
    *(bytes<0>*)<sym> = t981;

    // 0x18168476b: and edx, ecx
    *(bytes<0>*)<sym> = t982;

    // 0x181684824: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t983;
    *(uint8_t*)0x7fff001fee26 = t984;
    *(uint8_t*)0x7fff001fee25 = t985;
    *(uint8_t*)0x7fff001fee24 = t986;
    *(uint8_t*)0x7fff001fee23 = t987;
    *(uint8_t*)0x7fff001fee22 = t988;
    *(uint8_t*)0x7fff001fee21 = t989;
    *(uint64_t*)0x7fff001fee20 = v9177;

    // 0x18168483b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t990;
    *(uint8_t*)0x7fff001fee06 = t991;
    *(uint8_t*)0x7fff001fee05 = t992;
    *(uint8_t*)0x7fff001fee04 = t993;
    *(uint8_t*)0x7fff001fee03 = t994;
    *(uint8_t*)0x7fff001fee02 = t995;
    *(uint8_t*)0x7fff001fee01 = t996;
    *(uint64_t*)0x7fff001fee00 = v9226;

    // 0x1816848d3: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t997;
    *(uint8_t*)0x7fff001fee46 = t998;
    *(uint8_t*)0x7fff001fee45 = t999;
    *(uint8_t*)0x7fff001fee44 = t1000;
    *(uint8_t*)0x7fff001fee43 = t1001;
    *(uint8_t*)0x7fff001fee42 = t1002;
    *(uint8_t*)0x7fff001fee41 = t1003;
    *(uint64_t*)0x7fff001fee40 = v9371;

    // 0x1816848d6: mov qword ptr [r15 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t1004;
    *(uint8_t*)0x7fff001fee7e = t1005;
    *(uint8_t*)0x7fff001fee7d = t1006;
    *(uint8_t*)0x7fff001fee7c = t1007;
    *(uint8_t*)0x7fff001fee7b = t1008;
    *(uint8_t*)0x7fff001fee7a = t1009;
    *(uint8_t*)0x7fff001fee79 = t1010;
    *(uint64_t*)0x7fff001fee78 = v9361;

    // 0x181684946: mov qword ptr [r15 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t1011;
    *(uint8_t*)0x7fff001feebe = t1012;
    *(uint8_t*)0x7fff001feebd = t1013;
    *(uint8_t*)0x7fff001feebc = t1014;
    *(uint8_t*)0x7fff001feebb = t1015;
    *(uint8_t*)0x7fff001feeba = t1016;
    *(uint8_t*)0x7fff001feeb9 = t1017;
    *(uint64_t*)0x7fff001feeb8 = v9509;

    // 0x18168499d: mov qword ptr [r15 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t1018;
    *(uint8_t*)0x7fff001feec6 = t1019;
    *(uint8_t*)0x7fff001feec5 = t1020;
    *(uint8_t*)0x7fff001feec4 = t1021;
    *(uint8_t*)0x7fff001feec3 = t1022;
    *(uint8_t*)0x7fff001feec2 = t1023;
    *(uint8_t*)0x7fff001feec1 = t1024;
    *(uint64_t*)0x7fff001feec0 = v9592;

    // 0x1816849ab: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1025;
    *(uint8_t*)0x7fff001fef66 = t1026;
    *(uint8_t*)0x7fff001fef65 = t1027;
    *(uint8_t*)0x7fff001fef64 = t1028;
    *(uint8_t*)0x7fff001fef63 = t1029;
    *(uint8_t*)0x7fff001fef62 = t1030;
    *(uint8_t*)0x7fff001fef61 = t1031;
    *(uint64_t*)0x7fff001fef60 = v9611;

    // 0x1816849c7: mov qword ptr [r15 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1032;
    *(uint8_t*)0x7fff001fef7e = t1033;
    *(uint8_t*)0x7fff001fef7d = t1034;
    *(uint8_t*)0x7fff001fef7c = t1035;
    *(uint8_t*)0x7fff001fef7b = t1036;
    *(uint8_t*)0x7fff001fef7a = t1037;
    *(uint8_t*)0x7fff001fef79 = t1038;
    *(uint64_t*)0x7fff001fef78 = v9638;

    // 0x1816849f4: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9680;

    // 0x181684a27: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1039;
    *(uint8_t*)0x7fff001fefde = t1040;
    *(uint8_t*)0x7fff001fefdd = t1041;
    *(uint8_t*)0x7fff001fefdc = t1042;
    *(uint8_t*)0x7fff001fefdb = t1043;
    *(uint8_t*)0x7fff001fefda = t1044;
    *(uint8_t*)0x7fff001fefd9 = t1045;
    *(uint64_t*)0x7fff001fefd8 = v9737;

    // 0x1803ead32: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x1803ead37;

    // 0x1803ead3f: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x1803ead44;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t1046;
    *(uint8_t*)0x7fff001feff6 = t1047;
    *(uint8_t*)0x7fff001feff5 = t1048;
    *(uint8_t*)0x7fff001feff4 = t1049;
    *(uint8_t*)0x7fff001feff3 = t1050;
    *(uint8_t*)0x7fff001feff2 = t1051;
    *(uint8_t*)0x7fff001feff1 = t1052;
    *(uint64_t*)0x7fff001feff0 = v9908;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1053;
    *(uint8_t*)0x7fff001fefee = t1054;
    *(uint8_t*)0x7fff001fefed = t1055;
    *(uint8_t*)0x7fff001fefec = t1056;
    *(uint8_t*)0x7fff001fefeb = t1057;
    *(uint8_t*)0x7fff001fefea = t1058;
    *(uint8_t*)0x7fff001fefe9 = t1059;
    *(uint64_t*)0x7fff001fefe8 = v9912;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1060;
    *(uint8_t*)0x7fff001fefe6 = t1061;
    *(uint8_t*)0x7fff001fefe5 = t1062;
    *(uint8_t*)0x7fff001fefe4 = t1063;
    *(uint8_t*)0x7fff001fefe3 = t1064;
    *(uint8_t*)0x7fff001fefe2 = t1065;
    *(uint8_t*)0x7fff001fefe1 = t1066;
    *(uint64_t*)0x7fff001fefe0 = v9928;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1067;
    *(uint8_t*)0x7fff001fefde = t1068;
    *(uint8_t*)0x7fff001fefdd = t1069;
    *(uint8_t*)0x7fff001fefdc = t1070;
    *(uint8_t*)0x7fff001fefdb = t1071;
    *(uint8_t*)0x7fff001fefda = t1072;
    *(uint8_t*)0x7fff001fefd9 = t1073;
    *(uint64_t*)0x7fff001fefd8 = v9886;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1074;
    *(uint8_t*)0x7fff001fefd6 = t1075;
    *(uint8_t*)0x7fff001fefd5 = t1076;
    *(uint8_t*)0x7fff001fefd4 = t1077;
    *(uint8_t*)0x7fff001fefd3 = t1078;
    *(uint8_t*)0x7fff001fefd2 = t1079;
    *(uint8_t*)0x7fff001fefd1 = t1080;
    *(uint64_t*)0x7fff001fefd0 = v9920;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;
```
