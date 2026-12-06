# Devirtualized pseudocode — chain driver_14044b8b4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044b8b4` |
| seed | `0xd5b18488577a9067` |
| insns_emulated | `4000` |
| expected_insns | `1315` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x28d12407730c7b7b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 7214 |
| stmts after lifting | 3357 |
| constant-only writes before fold | 1387 |
| constant-only writes after fold  | 1387 |
| byte-stores coalesced | 203 |
| stmts killed by DCE | 896 |
| CSE duplicate RHS avoided | 136 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x28d12407730c676f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x861722b0fe153e0
   r13 = 0x5ef6c1a6e000cdb5
   rsp = 0x7fff001fee80
   rip = 0x28d12407730c7b7d
```

## CSE common sub-expressions

```
    t1 = (v2834 ^ v2832)
    t2 = (v2836 * v2832)
    t3 = (v2847 >> 0x3c)
    t4 = (v2856 >> 0x20)
    t5 = (v2858 >> (zext<64>(extract<7:0>(v2849)) & 0x3f))
    t6 = (v2796 - v2830)
    t7 = (v2865 ^ v2843)
    t8 = (v2884 * v2832)
    t9 = (v2897 ^ v2895)
   t10 = (v2899 * v2895)
   t11 = (v2910 >> 0x3c)
   t12 = (v2919 >> 0x20)
   t13 = (v2921 >> (zext<64>(extract<7:0>(v2912)) & 0x3f))
   t14 = (v2928 ^ v2906)
   t15 = (v2935 * v2895)
   t16 = (v2942 ^ v2891)
   t17 = (v2957 ^ v2955)
   t18 = (v2959 * v2955)
   t19 = (v2970 >> 0x3c)
   t20 = (v2979 >> 0x20)
   t21 = (v2981 >> (zext<64>(extract<7:0>(v2972)) & 0x3f))
   t22 = (v2953 + v2946)
   t23 = (v2988 ^ v2966)
   t24 = (v3003 * v2955)
   t25 = (v3010 ^ v2891)
   t26 = (v3021 ^ v3014)
   t27 = (v3032 ^ v3030)
   t28 = (v3034 * v3030)
   t29 = (v3045 >> 0x3c)
   t30 = (v3054 >> 0x20)
   t31 = (v3056 >> (zext<64>(extract<7:0>(v3047)) & 0x3f))
   t32 = (v3076 ^ v3041)
   t33 = (v3083 * v3030)
   t34 = (v3090 ^ v2891)
   t35 = (v3101 ^ v3094)
   t36 = (v3103 | v3023)
   t37 = concat(0x0, ((v3122 == 1) ? 0x1 : 0x0))
   t38 = (v2794 ^ v3126)
   t39 = (v3128 * v3126)
   t40 = (v3139 >> 0x3c)
   t41 = (v3148 >> 0x20)
   t42 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t43 = (v3170 ^ v3135)
   t44 = (v3177 * v3126)
   t45 = (v3197 ^ v2891)
   t46 = concat(0x0, ((v3223 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3227)
   t48 = (v3228 * v2995)
   t49 = zext<?>(v3243)
   t50 = zext<?>(v3280)
   t51 = zext<?>(v3288)
   t52 = (v3239 + v3235)
   t53 = zext<?>(v3324)
   t54 = concat(extract<63:16>(v3325), (extract<15:0>(v3324) + zext<?>(v3359)))
   t55 = zext<?>(v3373)
   t56 = zext<?>(v3382)
   t57 = zext<?>(v3430)
   t58 = (v3592 - v3235)
   t59 = (v3773 - v3235)
   t60 = (v3791 + v3783)
   t61 = (v3811 + v3803)
   t62 = (v3235 + v3833)
   t63 = (v3843 - v3835)
   t64 = (v3766 - v3835)
   t65 = (v3873 + v3865)
   t66 = (v3905 * v3907)
   t67 = (v4064 + v3833)
   t68 = (v4082 + v4074)
   t69 = (v3825 + v3833)
   t70 = (v4127 + v4117)
   t71 = zext<?>(v4190)
   t72 = zext<?>(v4305)
   t73 = zext<?>(v4382)
   t74 = zext<?>(v4497)
   t75 = zext<?>(v4726)
   t76 = zext<?>(v4765)
   t77 = zext<?>(v4804)
   t78 = zext<?>(v4881)
   t79 = zext<?>(v4996)
   t80 = zext<?>(v5073)
   t81 = (v5209 + v5207)
   t82 = (v5230 + v5207)
   t83 = (v5211 + 0x140003dc3)
   t84 = (v5259 + v5251)
   t85 = concat(0x0, (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
   t86 = (v5383 ^ v5360)
   t87 = (v5385 + v5398)
   t88 = (v5414 + v5406)
   t89 = (v5416 * v5379)
   t90 = (v5532 ^ v5360)
   t91 = (v5534 + v5398)
   t92 = (v5549 + v5541)
   t93 = (v5551 * v5379)
   t94 = (v5574 ^ v5360)
   t95 = (v5576 + v5398)
   t96 = (v5591 + v5583)
   t97 = (v5593 * v5379)
   t98 = (v5616 ^ v5360)
   t99 = (v5618 + v5398)
  t100 = (v5633 + v5625)
  t101 = (v5635 * v5379)
  t102 = (v5658 ^ v5360)
  t103 = (v5680 + v5660)
  t104 = (v5696 ^ v5360)
  t105 = (v5705 + v5698)
  t106 = (v5715 ^ v5360)
  t107 = (v5739 + v5717)
  t108 = (v5755 + v5747)
  t109 = (v5767 ^ v5360)
  t110 = (v5769 + v5398)
  t111 = (v5784 + v5776)
  t112 = (v5794 ^ v5360)
  t113 = (v5805 + v5796)
  t114 = (v5832 - v5392)
  t115 = (v5834 * v5379)
  t116 = (v5765 * v5379)
  t117 = (v5786 * v5379)
  t118 = zext<?>(v5876)
  t119 = zext<?>(v5879)
  t120 = zext<?>(v5887)
  t121 = (v5813 - v5392)
  t122 = (v5903 * v5379)
  t123 = (v5928 ^ v5360)
  t124 = (v5944 + v5930)
  t125 = (0xffffffffffffffff + zext<?>(v5948))
  t126 = (v5995 ^ v5360)
  t127 = (v5997 + v5398)
  t128 = (v6012 + v6004)
  t129 = (v6033 ^ v5360)
  t130 = (v6035 + v5398)
  t131 = (v6050 + v6042)
  t132 = (v6060 ^ v5360)
  t133 = (v6069 + v6062)
  t134 = (v6090 ^ v5360)
  t135 = (v6092 + v5398)
  t136 = (v6118 + v6110)
  t137 = (v6139 ^ v5360)
  t138 = (v6141 + v5398)
  t139 = (v6156 + v6148)
  t140 = (v6177 ^ v5360)
  t141 = (v6179 + v5398)
  t142 = (v6194 + v6186)
  t143 = (v6215 ^ v5360)
  t144 = (v6217 + v5398)
  t145 = (v6232 + v6224)
  t146 = (v6242 ^ v5360)
  t147 = (v6244 + v5398)
  t148 = (v6259 + v6251)
  t149 = (v6269 ^ v5360)
  t150 = (v6288 + v6271)
  t151 = (v6475 * v5379)
  t152 = (v6052 * v5379)
  t153 = (v6507 * v5379)
  t154 = (v6524 * v5379)
  t155 = (v6541 * v5379)
  t156 = zext<?>(v6558)
  t157 = zext<?>(v6561)
  t158 = zext<?>(v6569)
  t159 = (v6234 * v5379)
  t160 = zext<?>(v6600)
  t161 = zext<?>(v6603)
  t162 = zext<?>(v6611)
  t163 = (v6261 * v5379)
  t164 = concat(0x0, (((~(v6964) & ~(v6968)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7183)
  t166 = zext<?>(v7186)
  t167 = zext<?>(v7195)
  t168 = (v7211 * v7196)
  t169 = zext<?>(v7285)
  t170 = concat(extract<63:8>(v7286), ((((~(v6964) & ~(v6968)) == 1) ? 0x1 : 0x0) & 0x1))
  t171 = zext<?>(v7372)
  t172 = zext<?>(v7375)
  t173 = (v7433 - v7425)
  t174 = (v7447 ^ v7443)
  t175 = (v7449 * v7443)
  t176 = (v7460 >> 0x3c)
  t177 = (v7469 >> 0x20)
  t178 = (v7471 >> (zext<64>(extract<7:0>(v7462)) & 0x3f))
  t179 = (v7485 + v7435)
  t180 = (v7478 ^ v7456)
  t181 = (v7495 * v7443)
  t182 = (v7508 ^ v7506)
  t183 = (v7510 * v7506)
  t184 = (v7521 >> 0x3c)
  t185 = (v7530 >> 0x20)
  t186 = (v7532 >> (zext<64>(extract<7:0>(v7523)) & 0x3f))
  t187 = (v7539 ^ v7517)
  t188 = (v7546 * v7506)
  t189 = (v7502 ^ v7553)
  t190 = (v7566 ^ v7564)
  t191 = (v7568 * v7564)
  t192 = (v7579 >> 0x3c)
  t193 = (v7588 >> 0x20)
  t194 = (v7590 >> (zext<64>(extract<7:0>(v7581)) & 0x3f))
  t195 = (v7604 ^ v7557)
  t196 = (v7597 ^ v7575)
  t197 = (v7613 * v7564)
  t198 = (v7620 ^ v7553)
  t199 = (v7631 ^ v7624)
  t200 = (v7633 | v7606)
  t201 = (v7649 ^ v7647)
  t202 = (v7651 * v7647)
  t203 = (v7662 >> 0x3c)
  t204 = (v7671 >> 0x20)
  t205 = (v7673 >> (zext<64>(extract<7:0>(v7664)) & 0x3f))
  t206 = (v7680 ^ v7658)
  t207 = (v7687 * v7647)
  t208 = (v7694 ^ v7553)
  t209 = (v7705 ^ v7698)
  t210 = (v7487 * v7383)
  t211 = (v7707 | v7640)
  t212 = concat(0x0, ((v7730 == 1) ? 0x1 : 0x0))
  t213 = (v7738 ^ v7736)
  t214 = (v7740 * v7736)
  t215 = (v7751 >> 0x3c)
  t216 = (v7760 >> 0x20)
  t217 = (v7762 >> (zext<64>(extract<7:0>(v7753)) & 0x3f))
  t218 = zext<?>(v7789)
  t219 = (v7769 ^ v7747)
  t220 = (v7808 * v7736)
  t221 = (v7815 ^ v7553)
  t222 = (v7714 + v7425)
  t223 = (v7845 - v7837)
  t224 = (v7872 ^ v7868)
  t225 = (v7874 * v7868)
  t226 = (v7885 >> 0x3c)
  t227 = (v7894 >> 0x20)
  t228 = (v7896 >> (zext<64>(extract<7:0>(v7887)) & 0x3f))
  t229 = (v7910 + v7847)
  t230 = (v7903 ^ v7881)
  t231 = (v7920 * v7868)
  t232 = (v7933 ^ v7931)
  t233 = (v7935 * v7931)
  t234 = (v7946 >> 0x3c)
  t235 = (v7955 >> 0x20)
  t236 = (v7957 >> (zext<64>(extract<7:0>(v7948)) & 0x3f))
  t237 = (v7964 ^ v7942)
  t238 = (v7971 * v7931)
  t239 = (v7912 * v7790)
  t240 = zext<?>(v7997)
  t241 = concat(extract<63:8>(v7998), (extract<7:0>(v5360) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)))
  t242 = (v7855 + v7982)
  t243 = (v8011 - v8009)
  t244 = (v8009 + v5293)
  t245 = zext<?>(v8030)
  t246 = (v8013 * v8031)
  t247 = (v8021 + v8044)
  t248 = (v7927 ^ v7978)
  t249 = zext<?>(v8080)
  t250 = zext<?>(v8083)
  t251 = zext<?>(v8086)
  t252 = concat(0x0, ((v8078 == 1) ? 0x1 : 0x0))
  t253 = (v8178 ^ v8176)
  t254 = (v8180 * v8176)
  t255 = (v8191 >> 0x3c)
  t256 = (v8200 >> 0x20)
  t257 = (v8202 >> (zext<64>(extract<7:0>(v8193)) & 0x3f))
  t258 = (v8209 ^ v8187)
  t259 = (v8242 * v8176)
  t260 = (v8249 ^ v7978)
  t261 = concat(0xa1763e2490bc59, ((v8268 == 1) ? 0x1 : 0x0))
  t262 = (v8278 ^ v8276)
  t263 = (v8280 * v8276)
  t264 = (v8291 >> 0x3c)
  t265 = (v8300 >> 0x20)
  t266 = (v8302 >> (zext<64>(extract<7:0>(v8293)) & 0x3f))
  t267 = (v8309 ^ v8287)
  t268 = (v8342 * v8276)
  t269 = zext<?>(v8353)
  t270 = concat(extract<63:8>(v8354), (((v8078 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)))
  t271 = concat(extract<63:8>(v8354), ((((v8078 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)))
  t272 = (v8349 ^ v7978)
  t273 = concat(0x0, ((v8392 == 1) ? 0x1 : 0x0))
  t274 = (v7870 ^ v8396)
  t275 = (v8398 * v8396)
  t276 = (v8409 >> 0x3c)
  t277 = (v8418 >> 0x20)
  t278 = (v8420 >> (zext<64>(extract<7:0>(v8411)) & 0x3f))
  t279 = (v8427 ^ v8405)
  t280 = (v8434 * v8396)
  t281 = (v8441 ^ v7978)
  t282 = (v8445 - v7837)
  t283 = (v8452 - v7982)
  t284 = (v8460 - v8044)
  t285 = (v8476 + v8468)
  t286 = zext<?>(v8487)
  t287 = zext<?>(v8490)
  t288 = (v8478 * v8491)
  t289 = (v8498 + v8048)
  t290 = (v8534 ^ v8536)
  t291 = (v8547 - v8538)
  t292 = (v8549 + v8557)
  t293 = (v8573 * v8545)
  t294 = (v8575 - v8579)
  t295 = (v8587 + v8557)
  t296 = (v8603 * v8605)
  t297 = (v8559 - v8607)
  t298 = (v8627 - v8579)
  t299 = (v8629 + v6092)
  t300 = (v8619 * v7376)
  t301 = (v8595 - v8607)
  t302 = (v8649 - v8645)
  t303 = (v8657 * v7790)
  t304 = (v8637 - v8607)
  t305 = (v8669 - v8645)
  t306 = (v8677 - v8665)
  t307 = (v8693 + v8685)
  t308 = (v8607 + v8579)
  t309 = (v8703 + v8645)
  t310 = (v8711 + v8665)
  t311 = (v8727 + v8719)
  t312 = (v8502 | v8031)
  t313 = (v8695 * v8737)
  t314 = (v8729 + v8744)
  t315 = (v8758 & v8756)
  t316 = (v8760 + v8760)
  t317 = (v8756 + v8545)
  t318 = (v8775 - v8767)
  t319 = (v8777 & v8787)
  t320 = (v8779 & v8787)
  t321 = (v8803 >> 0x28)
  t322 = (v8812 >> 0x27)
  t323 = zext<?>(v8821)
  t324 = concat(0x0, (((~(v8838) & ~(v8842)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v8846)
  t326 = zext<?>(v8862)
  t327 = zext<?>(v8871)
  t328 = zext<?>(v8880)
  t329 = (v8881 << 0x28)
  t330 = (v8796 - v8896)
  t331 = (v8898 + v8889)
  t332 = (v8914 - v8916)
  t333 = (v8918 * v8737)
  t334 = (v8926 + v8916)
  t335 = (v8906 * v8737)
  t336 = (v8949 + v8896)
  t337 = (v8896 - v8961)
  t338 = (v8963 * v8737)
  t339 = (v8971 + v8961)
  t340 = (v8983 ^ v8536)
  t341 = (v8985 - v8992)
  t342 = (v9002 + v8994)
  t343 = zext<?>(v9023)
  t344 = zext<?>(v9031)
  t345 = (v9004 * v8737)
  t346 = (v9048 + v8992)
  t347 = concat(extract<63:8>(v9114), 0x0)
  t348 = concat(extract<63:8>(v9114), ((v6943 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v9159)
  t350 = zext<?>(v9162)
  t351 = zext<?>(v9172)
  t352 = (v9216 * v8737)
  t353 = (v9249 - v9251)
  t354 = (v9253 * v8737)
  t355 = (v9261 + v9251)
  t356 = (v9284 - v9286)
  t357 = (v9288 * v8737)
  t358 = (v9296 + v9286)
  t359 = (v9333 - zext<?>(v9325))
  t360 = concat(0x0, (((v8392 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)))
  t361 = concat(0x0, ((((v8392 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0)))
  t362 = zext<?>(v9359)
  t363 = zext<?>(v9368)
  t364 = zext<?>(v9373)
  t365 = zext<?>(v9381)
  t366 = (v9335 * v9382)
  t367 = (v9393 * v9382)
  t368 = (v9389 + zext<?>(v9401))
  t369 = (v9437 - v9247)
  t370 = (v9439 * v8737)
  t371 = (v9447 + v9247)
  t372 = (v9470 - v9472)
  t373 = (v9492 * v9500)
  t374 = (v9506 - v9502)
  t375 = (v9514 * v9530)
  t376 = (v9536 - v9522)
  t377 = (v9538 - v9532)
  t378 = (v9556 + v9554)
  t379 = (v9522 + v9472)
  t380 = (v9566 + v9532)
  t381 = (v9582 + v9574)
  t382 = (v9558 * v9170)
  t383 = (v9584 + v9592)
  t384 = (v9615 + v9472)
  t385 = (v9645 + v9637)
  t386 = (v9629 * v9530)
  t387 = (v9647 + v9663)
  t388 = (v9688 * v9500)
  t389 = -(v9690)
  t390 = (v9694 + v9700)
  t391 = (v9708 * v9530)
  t392 = (v9700 - v9716)
  t393 = (v9686 + v9720)
  t394 = (v9728 * v9170)
  t395 = (v9720 - v9736)
  t396 = (v9748 + v9740)
  t397 = (v9750 * v8031)
  t398 = (v9740 - v9758)
  t399 = (v9770 + v9762)
  t400 = (v9772 * v8491)
  t401 = (v9784 + v9690)
  t402 = (v9792 + v9716)
  t403 = (v9800 + v9736)
  t404 = (v9808 + v9758)
  t405 = (v9816 + v9780)
  t406 = (v9832 + v9824)
  t407 = (v9834 + v8515)
  t408 = zext<?>(v9932)
  t409 = (v9884 * v10065)
  t410 = (v10071 >> 0x20)
  t411 = (v10080 >> 0x3c)
  t412 = (v10073 >> (zext<64>(extract<7:0>(v10082)) & 0x3f))
  t413 = (v10089 ^ v10067)
  t414 = (v10098 * v10065)
  t415 = (v10105 ^ v10061)
  t416 = (v10118 * v10109)
  t417 = (v10124 ^ v10120)
  t418 = zext<?>(v10133)
  t419 = zext<?>(v10138)
  t420 = zext<?>(v10154)
  t421 = (v10161 * v10109)
  t422 = -(v10163)
  t423 = (v10179 * v10109)
  t424 = -(v10181)
  t425 = (v10197 * v10109)
  t426 = (v10061 ^ v10203)
  t427 = (v10205 ^ v10199)
  t428 = (v10157 * v10109)
  t429 = (v10239 - v10235)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2054)
  t445 = extract<55:48>(v2054)
  t446 = extract<47:40>(v2054)
  t447 = extract<39:32>(v2054)
  t448 = extract<31:24>(v2054)
  t449 = extract<23:16>(v2054)
  t450 = extract<15:8>(v2054)
  t451 = extract<63:56>(v2058)
  t452 = extract<55:48>(v2058)
  t453 = extract<47:40>(v2058)
  t454 = extract<39:32>(v2058)
  t455 = extract<31:24>(v2058)
  t456 = extract<23:16>(v2058)
  t457 = extract<15:8>(v2058)
  t458 = extract<63:56>(v2056)
  t459 = extract<55:48>(v2056)
  t460 = extract<47:40>(v2056)
  t461 = extract<39:32>(v2056)
  t462 = extract<31:24>(v2056)
  t463 = extract<23:16>(v2056)
  t464 = extract<15:8>(v2056)
  t465 = extract<63:56>(v2051)
  t466 = extract<55:48>(v2051)
  t467 = extract<47:40>(v2051)
  t468 = extract<39:32>(v2051)
  t469 = extract<31:24>(v2051)
  t470 = extract<23:16>(v2051)
  t471 = extract<15:8>(v2051)
  t472 = extract<63:56>(v2053)
  t473 = extract<55:48>(v2053)
  t474 = extract<47:40>(v2053)
  t475 = extract<39:32>(v2053)
  t476 = extract<31:24>(v2053)
  t477 = extract<23:16>(v2053)
  t478 = extract<15:8>(v2053)
  t479 = extract<63:56>(v2055)
  t480 = extract<55:48>(v2055)
  t481 = extract<47:40>(v2055)
  t482 = extract<39:32>(v2055)
  t483 = extract<31:24>(v2055)
  t484 = extract<23:16>(v2055)
  t485 = extract<15:8>(v2055)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2403)
  t494 = extract<55:48>(v2403)
  t495 = extract<47:40>(v2403)
  t496 = extract<39:32>(v2403)
  t497 = extract<31:24>(v2403)
  t498 = extract<23:16>(v2403)
  t499 = extract<15:8>(v2403)
  t500 = extract<63:56>(v2059)
  t501 = extract<55:48>(v2059)
  t502 = extract<47:40>(v2059)
  t503 = extract<39:32>(v2059)
  t504 = extract<31:24>(v2059)
  t505 = extract<23:16>(v2059)
  t506 = extract<15:8>(v2059)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v3063)
  t515 = extract<55:48>(v3063)
  t516 = extract<47:40>(v3063)
  t517 = extract<39:32>(v3063)
  t518 = extract<31:24>(v3063)
  t519 = extract<23:16>(v3063)
  t520 = extract<15:8>(v3063)
  t521 = (v3201 - v3208)
  t522 = (extract<31:0>(v3225) & extract<31:0>(v3124))
  t523 = (extract<31:0>(v3063) * 0xc14e0e3f)
  t524 = (v3243 & 0x7ffff)
  t525 = extract<63:56>(v3296)
  t526 = extract<55:48>(v3296)
  t527 = extract<47:40>(v3296)
  t528 = extract<39:32>(v3296)
  t529 = extract<31:24>(v3296)
  t530 = extract<23:16>(v3296)
  t531 = extract<15:8>(v3296)
  t532 = (v3243 >> 0x13)
  t533 = extract<31:0>(v3365)
  t534 = (v3373 << 0x13)
  t535 = (v3382 | v3288)
  t536 = extract<31:24>(v3430)
  t537 = extract<23:16>(v3430)
  t538 = extract<15:8>(v3430)
  t539 = extract<7:0>(v3430)
  t540 = extract<63:56>(v3825)
  t541 = extract<55:48>(v3825)
  t542 = extract<47:40>(v3825)
  t543 = extract<39:32>(v3825)
  t544 = extract<31:24>(v3825)
  t545 = extract<23:16>(v3825)
  t546 = extract<15:8>(v3825)
  t547 = extract<63:56>(v3917)
  t548 = extract<55:48>(v3917)
  t549 = extract<47:40>(v3917)
  t550 = extract<39:32>(v3917)
  t551 = extract<31:24>(v3917)
  t552 = extract<23:16>(v3917)
  t553 = extract<15:8>(v3917)
  t554 = extract<63:56>(v4092)
  t555 = extract<55:48>(v4092)
  t556 = extract<47:40>(v4092)
  t557 = extract<39:32>(v4092)
  t558 = extract<31:24>(v4092)
  t559 = extract<23:16>(v4092)
  t560 = extract<15:8>(v4092)
  t561 = concat(v3926, v3927, v3928, v3929, v3930, v3931, v3932, v3933, v3884, v3885, v3886, v3887, v3888, v3889, v3890, v3891)
  t562 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t563 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t564 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t565 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t566 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v4011, v4012, v4013, v4014, v4015, v4016, v4017, v4018)
  t567 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t568 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t569 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t570 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t571 = extract<63:56>(v5211)
  t572 = extract<55:48>(v5211)
  t573 = extract<47:40>(v5211)
  t574 = extract<39:32>(v5211)
  t575 = extract<31:24>(v5211)
  t576 = extract<23:16>(v5211)
  t577 = extract<15:8>(v5211)
  t578 = extract<63:56>(v5232)
  t579 = extract<55:48>(v5232)
  t580 = extract<47:40>(v5232)
  t581 = extract<39:32>(v5232)
  t582 = extract<31:24>(v5232)
  t583 = extract<23:16>(v5232)
  t584 = extract<15:8>(v5232)
  t585 = extract<63:56>(v4153)
  t586 = extract<55:48>(v4153)
  t587 = extract<47:40>(v4153)
  t588 = extract<39:32>(v4153)
  t589 = extract<31:24>(v4153)
  t590 = extract<23:16>(v4153)
  t591 = extract<15:8>(v4153)
  t592 = extract<63:56>(v5293)
  t593 = extract<55:48>(v5293)
  t594 = extract<47:40>(v5293)
  t595 = extract<39:32>(v5293)
  t596 = extract<31:24>(v5293)
  t597 = extract<23:16>(v5293)
  t598 = extract<15:8>(v5293)
  t599 = extract<63:56>(v5306)
  t600 = extract<55:48>(v5306)
  t601 = extract<47:40>(v5306)
  t602 = extract<39:32>(v5306)
  t603 = extract<31:24>(v5306)
  t604 = extract<23:16>(v5306)
  t605 = extract<15:8>(v5306)
  t606 = extract<63:56>(v5319)
  t607 = extract<55:48>(v5319)
  t608 = extract<47:40>(v5319)
  t609 = extract<39:32>(v5319)
  t610 = extract<31:24>(v5319)
  t611 = extract<23:16>(v5319)
  t612 = extract<15:8>(v5319)
  t613 = extract<63:56>(v5332)
  t614 = extract<55:48>(v5332)
  t615 = extract<47:40>(v5332)
  t616 = extract<39:32>(v5332)
  t617 = extract<31:24>(v5332)
  t618 = extract<23:16>(v5332)
  t619 = extract<15:8>(v5332)
  t620 = extract<63:56>(v5345)
  t621 = extract<55:48>(v5345)
  t622 = extract<47:40>(v5345)
  t623 = extract<39:32>(v5345)
  t624 = extract<31:24>(v5345)
  t625 = extract<23:16>(v5345)
  t626 = extract<15:8>(v5345)
  t627 = (v5360 - v5362)
  t628 = extract<63:56>(v5441)
  t629 = extract<55:48>(v5441)
  t630 = extract<47:40>(v5441)
  t631 = extract<39:32>(v5441)
  t632 = extract<31:24>(v5441)
  t633 = extract<23:16>(v5441)
  t634 = extract<15:8>(v5441)
  t635 = extract<63:56>(v5456)
  t636 = extract<55:48>(v5456)
  t637 = extract<47:40>(v5456)
  t638 = extract<39:32>(v5456)
  t639 = extract<31:24>(v5456)
  t640 = extract<23:16>(v5456)
  t641 = extract<15:8>(v5456)
  t642 = extract<63:56>(v5469)
  t643 = extract<55:48>(v5469)
  t644 = extract<47:40>(v5469)
  t645 = extract<39:32>(v5469)
  t646 = extract<31:24>(v5469)
  t647 = extract<23:16>(v5469)
  t648 = extract<15:8>(v5469)
  t649 = extract<63:56>(v5508)
  t650 = extract<55:48>(v5508)
  t651 = extract<47:40>(v5508)
  t652 = extract<39:32>(v5508)
  t653 = extract<31:24>(v5508)
  t654 = extract<23:16>(v5508)
  t655 = extract<15:8>(v5508)
  t656 = extract<63:56>(v5813)
  t657 = extract<55:48>(v5813)
  t658 = extract<47:40>(v5813)
  t659 = extract<39:32>(v5813)
  t660 = extract<31:24>(v5813)
  t661 = extract<23:16>(v5813)
  t662 = extract<15:8>(v5813)
  t663 = extract<63:56>(v5846)
  t664 = extract<55:48>(v5846)
  t665 = extract<47:40>(v5846)
  t666 = extract<39:32>(v5846)
  t667 = extract<31:24>(v5846)
  t668 = extract<23:16>(v5846)
  t669 = extract<15:8>(v5846)
  t670 = extract<63:56>(v5861)
  t671 = extract<55:48>(v5861)
  t672 = extract<47:40>(v5861)
  t673 = extract<39:32>(v5861)
  t674 = extract<31:24>(v5861)
  t675 = extract<23:16>(v5861)
  t676 = extract<15:8>(v5861)
  t677 = extract<31:0>(v5360)
  t678 = (v5876 ^ 0x398060d1)
  t679 = (v5879 + 0x4588f8d2)
  t680 = extract<31:24>(v5887)
  t681 = extract<23:16>(v5887)
  t682 = extract<15:8>(v5887)
  t683 = extract<63:56>(v5913)
  t684 = extract<55:48>(v5913)
  t685 = extract<47:40>(v5913)
  t686 = extract<39:32>(v5913)
  t687 = extract<31:24>(v5913)
  t688 = extract<23:16>(v5913)
  t689 = extract<15:8>(v5913)
  t690 = extract<63:56>(v5946)
  t691 = extract<55:48>(v5946)
  t692 = extract<47:40>(v5946)
  t693 = extract<39:32>(v5946)
  t694 = extract<31:24>(v5946)
  t695 = extract<23:16>(v5946)
  t696 = extract<15:8>(v5946)
  t697 = extract<63:56>(v5965)
  t698 = extract<55:48>(v5965)
  t699 = extract<47:40>(v5965)
  t700 = extract<39:32>(v5965)
  t701 = extract<31:24>(v5965)
  t702 = extract<23:16>(v5965)
  t703 = extract<15:8>(v5965)
  t704 = extract<63:56>(v5707)
  t705 = extract<55:48>(v5707)
  t706 = extract<47:40>(v5707)
  t707 = extract<39:32>(v5707)
  t708 = extract<31:24>(v5707)
  t709 = extract<23:16>(v5707)
  t710 = extract<15:8>(v5707)
  t711 = extract<63:56>(v6014)
  t712 = extract<55:48>(v6014)
  t713 = extract<47:40>(v6014)
  t714 = extract<39:32>(v6014)
  t715 = extract<31:24>(v6014)
  t716 = extract<23:16>(v6014)
  t717 = extract<15:8>(v6014)
  t718 = extract<63:56>(v6071)
  t719 = extract<55:48>(v6071)
  t720 = extract<47:40>(v6071)
  t721 = extract<39:32>(v6071)
  t722 = extract<31:24>(v6071)
  t723 = extract<23:16>(v6071)
  t724 = extract<15:8>(v6071)
  t725 = extract<63:56>(v6092)
  t726 = extract<55:48>(v6092)
  t727 = extract<47:40>(v6092)
  t728 = extract<39:32>(v6092)
  t729 = extract<31:24>(v6092)
  t730 = extract<23:16>(v6092)
  t731 = extract<15:8>(v6092)
  t732 = extract<63:56>(v6120)
  t733 = extract<55:48>(v6120)
  t734 = extract<47:40>(v6120)
  t735 = extract<39:32>(v6120)
  t736 = extract<31:24>(v6120)
  t737 = extract<23:16>(v6120)
  t738 = extract<15:8>(v6120)
  t739 = extract<63:56>(v6158)
  t740 = extract<55:48>(v6158)
  t741 = extract<47:40>(v6158)
  t742 = extract<39:32>(v6158)
  t743 = extract<31:24>(v6158)
  t744 = extract<23:16>(v6158)
  t745 = extract<15:8>(v6158)
  t746 = extract<63:56>(v6196)
  t747 = extract<55:48>(v6196)
  t748 = extract<47:40>(v6196)
  t749 = extract<39:32>(v6196)
  t750 = extract<31:24>(v6196)
  t751 = extract<23:16>(v6196)
  t752 = extract<15:8>(v6196)
  t753 = extract<63:56>(v6330)
  t754 = extract<55:48>(v6330)
  t755 = extract<47:40>(v6330)
  t756 = extract<39:32>(v6330)
  t757 = extract<31:24>(v6330)
  t758 = extract<23:16>(v6330)
  t759 = extract<15:8>(v6330)
  t760 = extract<63:56>(v6477)
  t761 = extract<55:48>(v6477)
  t762 = extract<47:40>(v6477)
  t763 = extract<39:32>(v6477)
  t764 = extract<31:24>(v6477)
  t765 = extract<23:16>(v6477)
  t766 = extract<15:8>(v6477)
  t767 = extract<63:56>(v6492)
  t768 = extract<55:48>(v6492)
  t769 = extract<47:40>(v6492)
  t770 = extract<39:32>(v6492)
  t771 = extract<31:24>(v6492)
  t772 = extract<23:16>(v6492)
  t773 = extract<15:8>(v6492)
  t774 = extract<63:56>(v6509)
  t775 = extract<55:48>(v6509)
  t776 = extract<47:40>(v6509)
  t777 = extract<39:32>(v6509)
  t778 = extract<31:24>(v6509)
  t779 = extract<23:16>(v6509)
  t780 = extract<15:8>(v6509)
  t781 = extract<63:56>(v6526)
  t782 = extract<55:48>(v6526)
  t783 = extract<47:40>(v6526)
  t784 = extract<39:32>(v6526)
  t785 = extract<31:24>(v6526)
  t786 = extract<23:16>(v6526)
  t787 = extract<15:8>(v6526)
  t788 = extract<63:56>(v6543)
  t789 = extract<55:48>(v6543)
  t790 = extract<47:40>(v6543)
  t791 = extract<39:32>(v6543)
  t792 = extract<31:24>(v6543)
  t793 = extract<23:16>(v6543)
  t794 = extract<15:8>(v6543)
  t795 = (v6558 ^ 0xa86dcc15)
  t796 = (v6561 + 0xd4926816)
  t797 = extract<31:24>(v6569)
  t798 = extract<23:16>(v6569)
  t799 = extract<15:8>(v6569)
  t800 = extract<7:0>(v6569)
  t801 = extract<63:56>(v6585)
  t802 = extract<55:48>(v6585)
  t803 = extract<47:40>(v6585)
  t804 = extract<39:32>(v6585)
  t805 = extract<31:24>(v6585)
  t806 = extract<23:16>(v6585)
  t807 = extract<15:8>(v6585)
  t808 = (v6600 ^ 0x6a4d7fff)
  t809 = (v6603 + 0x1645e80c)
  t810 = extract<31:24>(v6611)
  t811 = extract<23:16>(v6611)
  t812 = extract<15:8>(v6611)
  t813 = extract<7:0>(v6611)
  t814 = extract<63:56>(v6627)
  t815 = extract<55:48>(v6627)
  t816 = extract<47:40>(v6627)
  t817 = extract<39:32>(v6627)
  t818 = extract<31:24>(v6627)
  t819 = extract<23:16>(v6627)
  t820 = extract<15:8>(v6627)
  t821 = extract<63:56>(v5688)
  t822 = extract<55:48>(v5688)
  t823 = extract<47:40>(v5688)
  t824 = extract<39:32>(v5688)
  t825 = extract<31:24>(v5688)
  t826 = extract<23:16>(v5688)
  t827 = extract<15:8>(v5688)
  t828 = (v5360 - v6939)
  t829 = ((v6943 == 1) ? 0x1 : 0x0)
  t830 = (v5360 - v6953)
  t831 = (v7183 & extract<31:0>(v6970))
  t832 = extract<7:0>(v7186)
  t833 = zext<?>(v7194)
  t834 = extract<63:56>(v7196)
  t835 = extract<55:48>(v7196)
  t836 = extract<47:40>(v7196)
  t837 = extract<39:32>(v7196)
  t838 = extract<31:24>(v7195)
  t839 = extract<23:16>(v7195)
  t840 = extract<15:8>(v7195)
  t841 = extract<31:0>(v6970)
  t842 = ((((~(v6964) & ~(v6968)) == 1) ? 0x1 : 0x0) & 0x1)
  t843 = zext<?>(v7371)
  t844 = (0x1 & v7372)
  t845 = extract<63:56>(v7376)
  t846 = extract<55:48>(v7376)
  t847 = extract<47:40>(v7376)
  t848 = extract<39:32>(v7376)
  t849 = extract<31:24>(v7375)
  t850 = extract<23:16>(v7375)
  t851 = extract<15:8>(v7375)
  t852 = extract<7:0>(v5887)
  t853 = (extract<31:0>(v7734) & extract<31:0>(v6970))
  t854 = extract<63:56>(v7790)
  t855 = extract<55:48>(v7790)
  t856 = extract<47:40>(v7790)
  t857 = extract<39:32>(v7790)
  t858 = extract<31:24>(v7789)
  t859 = extract<23:16>(v7789)
  t860 = extract<15:8>(v7789)
  t861 = extract<63:56>(v7819)
  t862 = extract<55:48>(v7819)
  t863 = extract<47:40>(v7819)
  t864 = extract<39:32>(v7819)
  t865 = extract<31:24>(v7819)
  t866 = extract<23:16>(v7819)
  t867 = extract<15:8>(v7819)
  t868 = extract<63:56>(v7837)
  t869 = extract<55:48>(v7837)
  t870 = extract<47:40>(v7837)
  t871 = extract<39:32>(v7837)
  t872 = extract<31:24>(v7837)
  t873 = extract<23:16>(v7837)
  t874 = extract<15:8>(v7837)
  t875 = extract<63:56>(v5360)
  t876 = extract<55:48>(v5360)
  t877 = extract<47:40>(v5360)
  t878 = extract<39:32>(v5360)
  t879 = extract<31:24>(v5360)
  t880 = extract<23:16>(v5360)
  t881 = extract<15:8>(v5360)
  t882 = (extract<7:0>(v5360) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t883 = zext<?>(v8029)
  t884 = extract<63:56>(v8031)
  t885 = extract<55:48>(v8031)
  t886 = extract<47:40>(v8031)
  t887 = extract<39:32>(v8031)
  t888 = extract<31:24>(v8030)
  t889 = extract<23:16>(v8030)
  t890 = extract<15:8>(v8030)
  t891 = (v8056 - v8063)
  t892 = concat(0xffffffffffffff48, v5946)
  t893 = concat(0x0, v5965)
  t894 = concat(v5965, v5946)
  t895 = extract<7:0>(v5965)
  t896 = extract<63:56>(v8133)
  t897 = extract<55:48>(v8133)
  t898 = extract<47:40>(v8133)
  t899 = extract<39:32>(v8133)
  t900 = extract<31:24>(v8133)
  t901 = extract<23:16>(v8133)
  t902 = extract<15:8>(v8133)
  t903 = extract<63:56>(v8216)
  t904 = extract<55:48>(v8216)
  t905 = extract<47:40>(v8216)
  t906 = extract<39:32>(v8216)
  t907 = extract<31:24>(v8216)
  t908 = extract<23:16>(v8216)
  t909 = extract<15:8>(v8216)
  t910 = (v8253 - v8260)
  t911 = extract<63:56>(v8327)
  t912 = extract<55:48>(v8327)
  t913 = extract<47:40>(v8327)
  t914 = extract<39:32>(v8327)
  t915 = extract<31:24>(v8327)
  t916 = extract<23:16>(v8327)
  t917 = extract<15:8>(v8327)
  t918 = extract<31:0>(v8163)
  t919 = (v8370 - v8377)
  t920 = ((((v8078 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t921 = zext<?>(v8486)
  t922 = (v8487 & extract<31:0>(v8394))
  t923 = extract<63:56>(v8491)
  t924 = extract<55:48>(v8491)
  t925 = extract<47:40>(v8491)
  t926 = extract<39:32>(v8491)
  t927 = extract<31:24>(v8490)
  t928 = extract<23:16>(v8490)
  t929 = extract<15:8>(v8490)
  t930 = extract<63:56>(v8515)
  t931 = extract<55:48>(v8515)
  t932 = extract<47:40>(v8515)
  t933 = extract<39:32>(v8515)
  t934 = extract<31:24>(v8515)
  t935 = extract<23:16>(v8515)
  t936 = extract<15:8>(v8515)
  t937 = (extract<31:0>(v8814) & 0x127898)
  t938 = (v8796 - v8789)
  t939 = (extract<31:0>(v8844) | v8821)
  t940 = (v8789 - v8756)
  t941 = (extract<31:0>(v8805) + zext<?>(v8856))
  t942 = (v8862 - v8846)
  t943 = (v8871 + 0x93c4c)
  t944 = extract<63:56>(v8930)
  t945 = extract<55:48>(v8930)
  t946 = extract<47:40>(v8930)
  t947 = extract<39:32>(v8930)
  t948 = extract<31:24>(v8930)
  t949 = extract<23:16>(v8930)
  t950 = extract<15:8>(v8930)
  t951 = (0x1 | v7195)
  t952 = (0x1 | v9023)
  t953 = extract<63:56>(v9079)
  t954 = extract<55:48>(v9079)
  t955 = extract<47:40>(v9079)
  t956 = extract<39:32>(v9079)
  t957 = extract<31:24>(v9079)
  t958 = extract<23:16>(v9079)
  t959 = extract<15:8>(v9079)
  t960 = extract<63:56>(v8748)
  t961 = extract<55:48>(v8748)
  t962 = extract<47:40>(v8748)
  t963 = extract<39:32>(v8748)
  t964 = extract<31:24>(v8748)
  t965 = extract<23:16>(v8748)
  t966 = extract<15:8>(v8748)
  t967 = extract<63:56>(v8953)
  t968 = extract<55:48>(v8953)
  t969 = extract<47:40>(v8953)
  t970 = extract<39:32>(v8953)
  t971 = extract<31:24>(v8953)
  t972 = extract<23:16>(v8953)
  t973 = extract<15:8>(v8953)
  t974 = extract<63:56>(v9114)
  t975 = extract<55:48>(v9114)
  t976 = extract<47:40>(v9114)
  t977 = extract<39:32>(v9114)
  t978 = extract<31:24>(v9114)
  t979 = extract<23:16>(v9114)
  t980 = extract<15:8>(v9114)
  t981 = extract<63:56>(v8975)
  t982 = extract<55:48>(v8975)
  t983 = extract<47:40>(v8975)
  t984 = extract<39:32>(v8975)
  t985 = extract<31:24>(v8975)
  t986 = extract<23:16>(v8975)
  t987 = extract<15:8>(v8975)
  t988 = extract<63:56>(v9052)
  t989 = extract<55:48>(v9052)
  t990 = extract<47:40>(v9052)
  t991 = extract<39:32>(v9052)
  t992 = extract<31:24>(v9052)
  t993 = extract<23:16>(v9052)
  t994 = extract<15:8>(v9052)
  t995 = zext<?>(v9158)
  t996 = (v9159 & v9031)
  t997 = (v9162 | v7789)
  t998 = extract<63:56>(v9228)
  t999 = extract<55:48>(v9228)
  t1000 = extract<47:40>(v9228)
  t1001 = extract<39:32>(v9228)
  t1002 = extract<31:24>(v9228)
  t1003 = extract<23:16>(v9228)
  t1004 = extract<15:8>(v9228)
  t1005 = extract<63:56>(v9265)
  t1006 = extract<55:48>(v9265)
  t1007 = extract<47:40>(v9265)
  t1008 = extract<39:32>(v9265)
  t1009 = extract<31:24>(v9265)
  t1010 = extract<23:16>(v9265)
  t1011 = extract<15:8>(v9265)
  t1012 = extract<63:56>(v9300)
  t1013 = extract<55:48>(v9300)
  t1014 = extract<47:40>(v9300)
  t1015 = extract<39:32>(v9300)
  t1016 = extract<31:24>(v9300)
  t1017 = extract<23:16>(v9300)
  t1018 = extract<15:8>(v9300)
  t1019 = (extract<31:0>(v9350) & extract<31:0>(v8536))
  t1020 = ((((v8392 == 1) ? 0x1 : 0x0) & ((v8268 == 1) ? 0x1 : 0x0)) & (((~(v5373) & ~(v5377)) == 1) ? 0x1 : 0x0))
  t1021 = zext<?>(v9367)
  t1022 = (extract<31:0>(v9371) & v9368)
  t1023 = (v9373 | v9359)
  t1024 = extract<63:56>(v9407)
  t1025 = extract<55:48>(v9407)
  t1026 = extract<47:40>(v9407)
  t1027 = extract<39:32>(v9407)
  t1028 = extract<31:24>(v9407)
  t1029 = extract<23:16>(v9407)
  t1030 = extract<15:8>(v9407)
  t1031 = extract<63:56>(v9399)
  t1032 = extract<55:48>(v9399)
  t1033 = extract<47:40>(v9399)
  t1034 = extract<39:32>(v9399)
  t1035 = extract<31:24>(v9399)
  t1036 = extract<23:16>(v9399)
  t1037 = extract<15:8>(v9399)
  t1038 = extract<63:56>(v9451)
  t1039 = extract<55:48>(v9451)
  t1040 = extract<47:40>(v9451)
  t1041 = extract<39:32>(v9451)
  t1042 = extract<31:24>(v9451)
  t1043 = extract<23:16>(v9451)
  t1044 = extract<15:8>(v9451)
  t1045 = extract<63:56>(v9596)
  t1046 = extract<55:48>(v9596)
  t1047 = extract<47:40>(v9596)
  t1048 = extract<39:32>(v9596)
  t1049 = extract<31:24>(v9596)
  t1050 = extract<23:16>(v9596)
  t1051 = extract<15:8>(v9596)
  t1052 = extract<63:56>(v9667)
  t1053 = extract<55:48>(v9667)
  t1054 = extract<47:40>(v9667)
  t1055 = extract<39:32>(v9667)
  t1056 = extract<31:24>(v9667)
  t1057 = extract<23:16>(v9667)
  t1058 = extract<15:8>(v9667)
  t1059 = concat(v9416, v9417, v9418, v9419, v9420, v9421, v9422, v9423, v9427, v9428, v9429, v9430, v9431, v9432, v9433, v9434)
  t1060 = extract<63:56>(v9914)
  t1061 = extract<55:48>(v9914)
  t1062 = extract<47:40>(v9914)
  t1063 = extract<39:32>(v9914)
  t1064 = extract<31:24>(v9914)
  t1065 = extract<23:16>(v9914)
  t1066 = extract<15:8>(v9914)
  t1067 = extract<63:56>(v9890)
  t1068 = extract<55:48>(v9890)
  t1069 = extract<47:40>(v9890)
  t1070 = extract<39:32>(v9890)
  t1071 = extract<31:24>(v9890)
  t1072 = extract<23:16>(v9890)
  t1073 = extract<15:8>(v9890)
  t1074 = extract<63:56>(v9912)
  t1075 = extract<55:48>(v9912)
  t1076 = extract<47:40>(v9912)
  t1077 = extract<39:32>(v9912)
  t1078 = extract<31:24>(v9912)
  t1079 = extract<23:16>(v9912)
  t1080 = extract<15:8>(v9912)
  t1081 = extract<63:56>(v9898)
  t1082 = extract<55:48>(v9898)
  t1083 = extract<47:40>(v9898)
  t1084 = extract<39:32>(v9898)
  t1085 = extract<31:24>(v9898)
  t1086 = extract<23:16>(v9898)
  t1087 = extract<15:8>(v9898)
  t1088 = extract<63:56>(v9930)
  t1089 = extract<55:48>(v9930)
  t1090 = extract<47:40>(v9930)
  t1091 = extract<39:32>(v9930)
  t1092 = extract<31:24>(v9930)
  t1093 = extract<23:16>(v9930)
  t1094 = extract<15:8>(v9930)
  t1095 = extract<63:56>(v9920)
  t1096 = extract<55:48>(v9920)
  t1097 = extract<47:40>(v9920)
  t1098 = extract<39:32>(v9920)
  t1099 = extract<31:24>(v9920)
  t1100 = extract<23:16>(v9920)
  t1101 = extract<15:8>(v9920)
  t1102 = extract<63:56>(v9928)
  t1103 = extract<55:48>(v9928)
  t1104 = extract<47:40>(v9928)
  t1105 = extract<39:32>(v9928)
  t1106 = extract<31:24>(v9928)
  t1107 = extract<23:16>(v9928)
  t1108 = extract<15:8>(v9928)
  t1109 = (extract<31:0>(v10109) * 0x7a5a3bfa)
  t1110 = (v10133 ^ 0xcd6b620a)
  t1111 = extract<31:0>(v9908)
  t1112 = extract<7:0>(v10241)
  t1113 = (0x2 * extract<7:0>(v10241))
  t1114 = (0x3 * extract<7:0>(v10241))
  t1115 = (0x4 * extract<7:0>(v10241))
  t1116 = (0x5 * extract<7:0>(v10241))
  t1117 = (0x6 * extract<7:0>(v10241))
  t1118 = (0x7 * extract<7:0>(v10241))
  t1119 = (0x8 * extract<7:0>(v10241))
  t1120 = (0x9 * extract<7:0>(v10241))
  t1121 = (0xa * extract<7:0>(v10241))
  t1122 = (0xb * extract<7:0>(v10241))
  t1123 = (0xc * extract<7:0>(v10241))
  t1124 = (0xd * extract<7:0>(v10241))
  t1125 = (0xe * extract<7:0>(v10241))
  t1126 = (0xf * extract<7:0>(v10241))
  t1127 = (0x10 * extract<7:0>(v10241))
  t1128 = (0x11 * extract<7:0>(v10241))
  t1129 = (0x12 * extract<7:0>(v10241))
  t1130 = (0x13 * extract<7:0>(v10241))
  t1131 = (0x14 * extract<7:0>(v10241))
  t1132 = (0x15 * extract<7:0>(v10241))
  t1133 = (0x16 * extract<7:0>(v10241))
  t1134 = (0x17 * extract<7:0>(v10241))
  t1135 = (0x18 * extract<7:0>(v10241))
  t1136 = (0x19 * extract<7:0>(v10241))
  t1137 = (0x1a * extract<7:0>(v10241))
  t1138 = (0x1b * extract<7:0>(v10241))
  t1139 = (0x1c * extract<7:0>(v10241))
  t1140 = (0x1d * extract<7:0>(v10241))
  t1141 = (0x1e * extract<7:0>(v10241))
  t1142 = (0x1f * extract<7:0>(v10241))
  t1143 = (0x20 * extract<7:0>(v10241))
  t1144 = (0x21 * extract<7:0>(v10241))
  t1145 = (0x22 * extract<7:0>(v10241))
  t1146 = (0x23 * extract<7:0>(v10241))
  t1147 = (0x24 * extract<7:0>(v10241))
  t1148 = (0x25 * extract<7:0>(v10241))
  t1149 = (0x26 * extract<7:0>(v10241))
  t1150 = (0x27 * extract<7:0>(v10241))
  t1151 = (0x28 * extract<7:0>(v10241))
  t1152 = (0x29 * extract<7:0>(v10241))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fa13a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143bfe0: mov rbp, rsp
    rbp = v2770;

    // 0x14143bfe7: mov r11, r12
    r11 = v2673;

    // 0x14143bfea: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14143bfef: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14143bff7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14143c025: mov rdx, rdi
    rdx = v2794;

    // 0x14143c028: xor rdx, rax
    rdx = t1;

    // 0x14143c02b: imul rdx, rax
    rdx = t2;

    // 0x14143c02f: mov rcx, rdx
    rcx = v2843;

    // 0x14143c032: shr rcx, 0x3c
    rcx = t3;

    // 0x14143c036: mov r8, rdx
    r8 = v2843;

    // 0x14143c039: shr r8, 0x20
    r8 = t4;

    // 0x14143c03d: shr r8, cl
    r8 = t5;

    // 0x14143c040: sub r10, r15
    r10 = t6;

    // 0x14143c047: xor r8, rdx
    r8 = t7;

    // 0x14143c04a: imul r8, rax
    r8 = t8;

    // 0x14143c058: mov rdx, rdi
    rdx = v2794;

    // 0x14143c05b: xor rdx, rax
    rdx = t9;

    // 0x14143c05e: imul rdx, rax
    rdx = t10;

    // 0x14143c062: mov rcx, rdx
    rcx = v2906;

    // 0x14143c065: shr rcx, 0x3c
    rcx = t11;

    // 0x14143c069: mov rsi, rdx
    rsi = v2906;

    // 0x14143c06c: shr rsi, 0x20
    rsi = t12;

    // 0x14143c070: shr rsi, cl
    rsi = t13;

    // 0x14143c073: xor rsi, rdx
    rsi = t14;

    // 0x14143c076: imul rsi, rax
    rsi = t15;

    // 0x14143c07a: xor rsi, r8
    rsi = t16;

    // 0x14143c091: mov rbx, rdi
    rbx = v2794;

    // 0x14143c094: xor rbx, rdx
    rbx = t17;

    // 0x14143c097: imul rbx, rdx
    rbx = t18;

    // 0x14143c09b: mov rcx, rbx
    rcx = v2966;

    // 0x14143c09e: shr rcx, 0x3c
    rcx = t19;

    // 0x14143c0a2: mov r14, rbx
    r14 = v2966;

    // 0x14143c0a5: shr r14, 0x20
    r14 = t20;

    // 0x14143c0a9: shr r14, cl
    r14 = t21;

    // 0x14143c0ac: add rax, rsi
    rax = t22;

    // 0x14143c0af: xor r14, rbx
    r14 = t23;

    // 0x14143c0b2: imul r14, rdx
    r14 = t24;

    // 0x14143c0b6: xor r14, r8
    r14 = t25;

    // 0x14143c0c3: xor rsi, r14
    rsi = t26;

    // 0x14143c0d0: mov rbx, rdi
    rbx = v2794;

    // 0x14143c0d3: xor rbx, rdx
    rbx = t27;

    // 0x14143c0d6: imul rbx, rdx
    rbx = t28;

    // 0x14143c0da: mov rcx, rbx
    rcx = v3041;

    // 0x14143c0dd: shr rcx, 0x3c
    rcx = t29;

    // 0x14143c0e1: mov r14, rbx
    r14 = v3041;

    // 0x14143c0e4: shr r14, 0x20
    r14 = t30;

    // 0x14143c0e8: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x14143c0f1: shr r14, cl
    r14 = t31;

    // 0x14143c0f4: xor r14, rbx
    r14 = t32;

    // 0x14143c0f7: imul r14, rdx
    r14 = t33;

    // 0x14143c0fb: xor r14, r8
    r14 = t34;

    // 0x14143c108: xor rcx, r14
    rcx = t35;

    // 0x14143c10d: or rcx, rsi
    rcx = t36;

    // 0x14143c110: sete dl
    rdx = t37;

    // 0x14143c11d: xor rdi, rsi
    rdi = t38;

    // 0x14143c120: imul rdi, rsi
    rdi = t39;

    // 0x14143c124: mov rcx, rdi
    rcx = v3135;

    // 0x14143c127: shr rcx, 0x3c
    rcx = t40;

    // 0x14143c12b: mov r14, rdi
    r14 = v3135;

    // 0x14143c12e: shr r14, 0x20
    r14 = t41;

    // 0x14143c132: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14143c13e: shr r14, cl
    r14 = t42;

    // 0x14143c141: xor r14, rdi
    r14 = t43;

    // 0x14143c144: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14143c150: imul r14, rsi
    r14 = t44;

    // 0x14143c154: xor r14, r8
    r14 = t45;

    // 0x14143c166: sete bl
    rbx = t46;

    // 0x14143c169: and ebx, edx
    rbx = t47;

    // 0x14143c16b: imul rbx, rax
    rbx = t48;

    // 0x14143c16f: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14143c177: imul r15d, r13d, 0xc14e0e3f
    r15 = t49;

    // 0x14143c184: lea eax, [r12 + r15]
    rax = t49;

    // 0x14143c188: mov edx, eax
    rdx = t49;

    // 0x14143c18a: sub eax, ecx
    rax = t49;

    // 0x14143c196: and edx, ecx
    rdx = t50;

    // 0x14143c198: and eax, ecx
    rax = t51;

    // 0x14143c19a: add rdi, rbx
    rdi = t52;

    // 0x14143c1a7: shr r15d, 0x13
    r15 = t53;

    // 0x14143c1ab: mov r13d, r15d
    r13 = t53;

    // 0x14143c1ba: adc r15w, cx
    r15 = t54;

    // 0x14143c1be: sub r15d, r13d
    r15 = t55;

    // 0x14143c1c1: shl r15d, 0x13
    r15 = t56;

    // 0x14143c1cf: mov r13, r12
    r13 = v3241;

    // 0x14143c1d2: xor r13, rsi
    r13 = v3390;

    // 0x14143c1d9: mov rcx, r13
    rcx = v3401;

    // 0x14143c1e0: mov rdx, r13
    rdx = v3401;

    // 0x14143c1ea: or r15d, eax
    r15 = t57;

    // 0x14143c1fe: mov r13, r12
    r13 = v3241;

    // 0x14143c201: xor r13, rsi
    r13 = v3449;

    // 0x14143c208: mov rcx, r13
    rcx = v3460;

    // 0x14143c20f: mov rax, r13
    rax = v3460;

    // 0x14143c23a: mov r14, r12
    r14 = v3241;

    // 0x14143c23d: xor r14, rdx
    r14 = v3516;

    // 0x14143c244: mov rcx, r14
    rcx = v3527;

    // 0x14143c24b: mov r13, r14
    r13 = v3527;

    // 0x14143c26c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2798;

    // 0x14143c27d: sub rdx, rbx
    rdx = t58;

    // 0x14143c295: mov r8, r12
    r8 = v3241;

    // 0x14143c298: xor r8, r14
    r8 = v3615;

    // 0x14143c29f: mov rcx, r8
    rcx = v3626;

    // 0x14143c2a6: mov rdi, r8
    rdi = v3626;

    // 0x14143c2ea: xor r12, rsi
    r12 = v3717;

    // 0x14143c2f1: mov rcx, r12
    rcx = v3726;

    // 0x14143c2f8: mov r9, r12
    r9 = v3726;

    // 0x14143c30c: mov rax, r9
    rax = v3766;

    // 0x14143c30f: sub rax, rbx
    rax = t59;

    // 0x14143c312: sub rax, rdx
    rax = v3775;

    // 0x14143c31f: add rsi, rax
    rsi = t60;

    // 0x14143c322: mov r15, qword ptr [rbp - 0x18]
    r15 = v3296;

    // 0x14143c326: add rdx, r15
    rdx = v3801;

    // 0x14143c333: add rcx, rdx
    rcx = t61;

    // 0x14143c33a: add rcx, rsi
    rcx = v3813;

    // 0x14143c33d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3157;

    // 0x14143c341: add rbx, r14
    rbx = t62;

    // 0x14143c34e: sub rax, rbx
    rax = t63;

    // 0x14143c355: sub r9, rbx
    r9 = t64;

    // 0x14143c358: sub r9, rax
    r9 = v3857;

    // 0x14143c365: add rdx, r9
    rdx = t65;

    // 0x14143c36f: or r10, r13
    r10 = v3585;

    // 0x14143c37c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3063;

    // 0x14143c380: imul rsi, rdi
    rsi = t66;

    // 0x14143c388: add rsi, rdi
    rsi = v3907;

    // 0x14143c399: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2798;

    // 0x14143c3a8: mov r9, qword ptr [rbp - 0x30]
    r9 = v3184;

    // 0x14143c3ac: mov rdi, r9
    rdi = v3964;

    // 0x14143c3ba: or r8, rdi
    r8 = v3975;

    // 0x14143c3c7: imul rdi, r8
    rdi = v3984;

    // 0x14143c3cb: sub rdi, r9
    rdi = v3986;

    // 0x14143c3d2: add rdi, r9
    rdi = v3964;

    // 0x14143c3fa: add r8, rdi
    r8 = v4033;

    // 0x14143c404: mov rdi, r15
    rdi = v3801;

    // 0x14143c407: add rdi, r14
    rdi = t67;

    // 0x14143c40a: add rdi, rax
    rdi = v4066;

    // 0x14143c417: add rax, rdi
    rax = t68;

    // 0x14143c41a: add rax, rdx
    rax = v4084;

    // 0x14143c432: add rcx, r14
    rcx = t69;

    // 0x14143c43f: add rdx, rax
    rdx = v4125;

    // 0x14143c442: add rdx, rcx
    rdx = t70;

    // 0x14143c445: mov r12, r11
    r12 = v2792;

    // 0x14143c44c: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v4045;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v4092;

    // 0x14038d534: mov rsp, r12
    rsp = v4143;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t71;
    zmm0 = t72;
    zmm0 = t73;
    zmm0 = t74;
    zmm0 = t75;
    zmm0 = t76;
    zmm0 = t77;
    zmm0 = t78;
    zmm0 = t79;
    zmm0 = t80;

    // 0x14038d56b: mov r12, rsp
    r12 = v4175;

    // 0x1401b6b83: mov rax, qword ptr [r12]
    rax = v3825;

    // 0x1401b6b91: add rcx, rax
    rcx = t81;

    // 0x1401b6ba2: add rdx, rax
    rdx = t82;

    // 0x1401b6bad: add rcx, qword ptr [r12 + 0xc0]
    rcx = t83;

    // 0x1401b6bbf: add rax, rcx
    rax = t84;

    // 0x1419d8ed4: mov rbp, rsp
    rbp = v5271;

    // 0x1419d8ede: mov rax, qword ptr [r12]
    rax = v5211;

    // 0x1419d8ee9: mov rax, qword ptr [r12 + 8]
    rax = v3917;

    // 0x1419d8ef2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419d8efe: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1419d8f0a: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1419d8f16: mov rsi, r12
    rsi = v5188;

    // 0x1419d8f19: mov r12, qword ptr [r12 + 0x198]
    r12 = v5232;

    // 0x1419d8f31: seta r10b
    r10 = t85;

    // 0x1419d8f46: xor rax, r12
    rax = t86;

    // 0x1419d8f50: mov rcx, rdx
    rcx = v5381;

    // 0x1419d8f53: mov r14, rdx
    r14 = v5381;

    // 0x1419d8f59: add rax, rcx
    rax = t87;

    // 0x1419d8f66: add rdx, rax
    rdx = t88;

    // 0x1419d8f77: imul rdx, r10
    rdx = t89;

    // 0x1419d8f7b: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x1419d8f90: mov r9, qword ptr [rsi + 0x150]
    r9 = v2403;

    // 0x1419d8f9e: mov rdi, qword ptr [rsi + 0x158]
    rdi = v2059;

    // 0x1419d8fc8: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x1419d8fe4: xor rax, r12
    rax = t90;

    // 0x1419d8fe7: add rax, rcx
    rax = t91;

    // 0x1419d8ff4: add rdx, rax
    rdx = t92;

    // 0x1419d8ff7: imul rdx, r10
    rdx = t93;

    // 0x1419d9009: xor rax, r12
    rax = t94;

    // 0x1419d900c: add rax, rcx
    rax = t95;

    // 0x1419d9019: add rdx, rax
    rdx = t96;

    // 0x1419d901c: imul rdx, r10
    rdx = t97;

    // 0x1419d902e: xor rax, r12
    rax = t98;

    // 0x1419d9031: add rax, rcx
    rax = t99;

    // 0x1419d903e: add rdx, rax
    rdx = t100;

    // 0x1419d9041: imul rdx, r10
    rdx = t101;

    // 0x1419d9053: xor rdx, r12
    rdx = t102;

    // 0x1419d906a: add r13, rdx
    r13 = t103;

    // 0x1419d9077: xor rdx, r12
    rdx = t104;

    // 0x1419d9084: add rsi, rdx
    rsi = t105;

    // 0x1419d9091: xor rdx, r12
    rdx = t106;

    // 0x1419d9094: mov rdi, r8
    rdi = v5435;

    // 0x1419d9097: mov r9, r8
    r9 = v5435;

    // 0x1419d90a4: add rdi, rdx
    rdi = t107;

    // 0x1419d90b1: add rax, rdi
    rax = t108;

    // 0x1419d90b4: mov rdx, rax
    rdx = v5757;

    // 0x1419d90c1: xor rdi, r12
    rdi = t109;

    // 0x1419d90c4: add rdi, rcx
    rdi = t110;

    // 0x1419d90d1: add rax, rdi
    rax = t111;

    // 0x1419d90de: xor rdi, r12
    rdi = t112;

    // 0x1419d90ee: add r8, rdi
    r8 = t113;

    // 0x1419d90f8: mov rdi, r13
    rdi = v5688;

    // 0x1419d90fb: sub rdi, r15
    rdi = t114;

    // 0x1419d90fe: imul rdi, r10
    rdi = t115;

    // 0x1419d9102: imul rdx, r10
    rdx = t116;

    // 0x1419d910a: imul rax, r10
    rax = t117;

    // 0x1419d9112: mov eax, r12d
    rax = t118;

    // 0x1419d9115: xor eax, 0x398060d1
    rax = t119;

    // 0x1419d911a: add eax, 0x4588f8d2
    rax = t120;

    // 0x1419d9122: sub r8, r15
    r8 = t121;

    // 0x1419d9125: mov rax, r15
    rax = v5392;

    // 0x1419d9128: imul r8, r10
    r8 = t122;

    // 0x1419d913d: xor r8, r12
    r8 = t123;

    // 0x1419d914d: add rbx, r8
    rbx = t124;

    // 0x1419d9157: adc r15, -1
    r15 = t125;

    // 0x1419d9170: xor rsi, r12
    rsi = t126;

    // 0x1419d9173: add rsi, rcx
    rsi = t127;

    // 0x1419d9180: add rax, rsi
    rax = t128;

    // 0x1419d9191: xor rsi, r12
    rsi = t129;

    // 0x1419d9194: add rsi, rcx
    rsi = t130;

    // 0x1419d91a1: add r14, rsi
    r14 = t131;

    // 0x1419d91ae: xor rsi, r12
    rsi = t132;

    // 0x1419d91bb: add rdi, rsi
    rdi = t133;

    // 0x1419d91cf: xor rsi, r12
    rsi = t134;

    // 0x1419d91d9: add rsi, rcx
    rsi = t135;

    // 0x1419d91e6: add rax, rsi
    rax = t136;

    // 0x1419d91f7: xor rsi, r12
    rsi = t137;

    // 0x1419d91fa: add rsi, rcx
    rsi = t138;

    // 0x1419d9207: add rax, rsi
    rax = t139;

    // 0x1419d9218: xor rsi, r12
    rsi = t140;

    // 0x1419d921b: add rsi, rcx
    rsi = t141;

    // 0x1419d9228: add rax, rsi
    rax = t142;

    // 0x1419d9239: xor rsi, r12
    rsi = t143;

    // 0x1419d923c: add rsi, rcx
    rsi = t144;

    // 0x1419d9249: add rdx, rsi
    rdx = t145;

    // 0x1419d9256: xor rsi, r12
    rsi = t146;

    // 0x1419d9259: add rsi, rcx
    rsi = t147;

    // 0x1419d9266: add rax, rsi
    rax = t148;

    // 0x1419d9273: xor rdi, r12
    rdi = t149;

    // 0x1419d9283: mov rbx, rcx
    rbx = v6280;

    // 0x1419d9290: mov r9, r11
    r9 = v5454;

    // 0x1419d9293: xor r9, r8
    r9 = v6290;

    // 0x1419d929a: mov rcx, r9
    rcx = v6301;

    // 0x1419d92a1: mov rsi, r9
    rsi = v6301;

    // 0x1419d92ab: add rbx, rdi
    rbx = t150;

    // 0x1419d92c6: mov r8, r11
    r8 = v5454;

    // 0x1419d92c9: mov r15, r11
    r15 = v5454;

    // 0x1419d92cc: xor r8, rdi
    r8 = v6360;

    // 0x1419d92d3: mov rcx, r8
    rcx = v6373;

    // 0x1419d92da: mov r9, r8
    r9 = v6373;

    // 0x1419d92e7: mov rbx, r9
    rbx = v6402;

    // 0x1419d92f4: xor r11, r9
    r11 = v6411;

    // 0x1419d92fb: mov rcx, r11
    rcx = v6420;

    // 0x1419d9302: mov r8, r11
    r8 = v6420;

    // 0x1419d931b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6014;

    // 0x1419d931f: imul rcx, r10
    rcx = t151;

    // 0x1419d9327: imul r14, r10
    r14 = t152;

    // 0x1419d9332: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6120;

    // 0x1419d9336: imul rcx, r10
    rcx = t153;

    // 0x1419d933e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6158;

    // 0x1419d9342: imul rcx, r10
    rcx = t154;

    // 0x1419d934a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6196;

    // 0x1419d934e: imul rcx, r10
    rcx = t155;

    // 0x1419d9356: mov ecx, r12d
    rcx = t156;

    // 0x1419d9359: xor ecx, 0xa86dcc15
    rcx = t157;

    // 0x1419d935f: add ecx, 0xd4926816
    rcx = t158;

    // 0x1419d9368: imul rdx, r10
    rdx = t159;

    // 0x1419d9373: mov ecx, r12d
    rcx = t160;

    // 0x1419d9376: xor ecx, 0x6a4d7fff
    rcx = t161;

    // 0x1419d937c: add ecx, 0x1645e80c
    rcx = t162;

    // 0x1419d9385: imul rax, r10
    rax = t163;

    // 0x1419d9390: mov rcx, rbx
    rcx = v6449;

    // 0x1419d93cc: mov r9, r15
    r9 = v6364;

    // 0x1419d93cf: xor r9, r8
    r9 = v6704;

    // 0x1419d93d6: mov rcx, r9
    rcx = v6715;

    // 0x1419d93dd: mov r11, r9
    r11 = v6715;

    // 0x1419d93ee: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5846;

    // 0x1419d9427: mov rdi, r15
    rdi = v6364;

    // 0x1419d9431: xor rdi, rdx
    rdi = v6818;

    // 0x1419d9438: mov rcx, rdi
    rcx = v6840;

    // 0x1419d943f: mov r8, rdi
    r8 = v6840;

    // 0x1419d949a: seta al
    rax = t164;

    // 0x1419d94ab: mov rsi, rdx
    rsi = v6972;

    // 0x1419d94ae: xor rsi, r8
    rsi = v6974;

    // 0x1419d94b5: mov rcx, rsi
    rcx = v6985;

    // 0x1419d94bc: mov rdi, rsi
    rdi = v6985;

    // 0x1419d94d3: mov r11, rdx
    r11 = v6972;

    // 0x1419d94d6: xor r11, r9
    r11 = v7021;

    // 0x1419d94dd: mov rcx, r11
    rcx = v7032;

    // 0x1419d94e4: mov rsi, r11
    rsi = v7032;

    // 0x1419d9506: mov r9, rdx
    r9 = v6972;

    // 0x1419d9509: xor r9, r8
    r9 = v7083;

    // 0x1419d9510: mov rcx, r9
    rcx = v7094;

    // 0x1419d9517: mov r11, r9
    r11 = v7094;

    // 0x1419d952e: mov r10, rcx
    r10 = v7125;

    // 0x1419d9556: mov ecx, r12d
    rcx = t165;

    // 0x1419d9559: and ecx, eax
    rcx = t166;

    // 0x1419d955b: movzx ecx, cl
    rcx = t167;

    // 0x1419d956c: sub rdi, rbx
    rdi = v7209;

    // 0x1419d956f: imul rdi, rcx
    rdi = t168;

    // 0x1419d9573: mov rcx, r10
    rcx = v7132;

    // 0x1419d9576: or rcx, r8
    rcx = v7165;

    // 0x1419d9587: mov r11, rdx
    r11 = v6972;

    // 0x1419d958a: xor r11, r9
    r11 = v7234;

    // 0x1419d9591: mov rcx, r11
    rcx = v7245;

    // 0x1419d9598: mov r15, r11
    r15 = v7245;

    // 0x1419d95a9: mov r9d, eax
    r9 = t169;

    // 0x1419d95ac: and r9b, r8b
    r9 = t170;

    // 0x1419d95cb: mov r10, rcx
    r10 = v7329;

    // 0x1419d95d8: xor rdx, r8
    rdx = v7333;

    // 0x1419d95df: mov rcx, rdx
    rcx = v7342;

    // 0x1419d95e6: mov r11, rdx
    r11 = v7342;

    // 0x1419d95f0: movzx ecx, r9b
    rcx = t171;

    // 0x1419d95f4: and r10d, ecx
    r10 = t172;

    // 0x1419d95f7: mov r14, r10
    r14 = v7376;

    // 0x1419d960f: add rdi, rbx
    rdi = v7219;

    // 0x1419d9612: mov rdx, r11
    rdx = v7407;

    // 0x1419d9615: sub rdx, rdi
    rdx = t173;

    // 0x1419d9622: mov r10, qword ptr [rbp - 0x80]
    r10 = v5345;

    // 0x1419d9626: mov r9, r10
    r9 = v7445;

    // 0x1419d9629: xor r9, r8
    r9 = t174;

    // 0x1419d962c: imul r9, r8
    r9 = t175;

    // 0x1419d9630: mov rcx, r9
    rcx = v7456;

    // 0x1419d9633: shr rcx, 0x3c
    rcx = t176;

    // 0x1419d9637: mov rsi, r9
    rsi = v7456;

    // 0x1419d963a: shr rsi, 0x20
    rsi = t177;

    // 0x1419d963e: shr rsi, cl
    rsi = t178;

    // 0x1419d964b: add r15, rdx
    r15 = t179;

    // 0x1419d964e: xor rsi, r9
    rsi = t180;

    // 0x1419d9651: imul rsi, r8
    rsi = t181;

    // 0x1419d965f: mov r9, r10
    r9 = v7445;

    // 0x1419d9662: xor r9, r8
    r9 = t182;

    // 0x1419d9665: imul r9, r8
    r9 = t183;

    // 0x1419d9669: mov rcx, r9
    rcx = v7517;

    // 0x1419d966c: shr rcx, 0x3c
    rcx = t184;

    // 0x1419d9670: mov rdx, r9
    rdx = v7517;

    // 0x1419d9673: shr rdx, 0x20
    rdx = t185;

    // 0x1419d9677: shr rdx, cl
    rdx = t186;

    // 0x1419d967a: xor rdx, r9
    rdx = t187;

    // 0x1419d967d: imul rdx, r8
    rdx = t188;

    // 0x1419d9681: xor rsi, rdx
    rsi = t189;

    // 0x1419d968e: mov r9, r10
    r9 = v7445;

    // 0x1419d9691: xor r9, r8
    r9 = t190;

    // 0x1419d9694: imul r9, r8
    r9 = t191;

    // 0x1419d9698: mov rcx, r9
    rcx = v7575;

    // 0x1419d969b: shr rcx, 0x3c
    rcx = t192;

    // 0x1419d969f: mov r11, r9
    r11 = v7575;

    // 0x1419d96a2: shr r11, 0x20
    r11 = t193;

    // 0x1419d96a6: shr r11, cl
    r11 = t194;

    // 0x1419d96b3: xor rcx, rsi
    rcx = t195;

    // 0x1419d96b6: xor r11, r9
    r11 = t196;

    // 0x1419d96b9: imul r11, r8
    r11 = t197;

    // 0x1419d96bd: xor r11, rdx
    r11 = t198;

    // 0x1419d96ca: xor rsi, r11
    rsi = t199;

    // 0x1419d96cd: or rsi, rcx
    rsi = t200;

    // 0x1419d96da: mov r9, r10
    r9 = v7445;

    // 0x1419d96dd: xor r9, r8
    r9 = t201;

    // 0x1419d96e0: imul r9, r8
    r9 = t202;

    // 0x1419d96e4: mov rcx, r9
    rcx = v7658;

    // 0x1419d96e7: shr rcx, 0x3c
    rcx = t203;

    // 0x1419d96eb: mov r11, r9
    r11 = v7658;

    // 0x1419d96ee: shr r11, 0x20
    r11 = t204;

    // 0x1419d96f2: shr r11, cl
    r11 = t205;

    // 0x1419d96f5: xor r11, r9
    r11 = t206;

    // 0x1419d96f8: imul r11, r8
    r11 = t207;

    // 0x1419d96fc: xor r11, rdx
    r11 = t208;

    // 0x1419d9709: xor rcx, r11
    rcx = t209;

    // 0x1419d970c: imul r15, r14
    r15 = t210;

    // 0x1419d9713: or rcx, rsi
    rcx = t211;

    // 0x1419d9716: sete r8b
    r8 = t212;

    // 0x1419d971a: mov r9, r8
    r9 = v7732;

    // 0x1419d9727: mov r8, r10
    r8 = v7445;

    // 0x1419d972a: xor r8, rsi
    r8 = t213;

    // 0x1419d972d: imul r8, rsi
    r8 = t214;

    // 0x1419d9731: mov rcx, r8
    rcx = v7747;

    // 0x1419d9734: shr rcx, 0x3c
    rcx = t215;

    // 0x1419d9738: mov r14, r8
    r14 = v7747;

    // 0x1419d973b: shr r14, 0x20
    r14 = t216;

    // 0x1419d973f: shr r14, cl
    r14 = t217;

    // 0x1419d9749: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5861;

    // 0x1419d974d: mov ebx, dword ptr [rbp - 0x30]
    rbx = t120;

    // 0x1419d9754: and r9d, eax
    r9 = t218;

    // 0x1419d975b: xor r14, r8
    r14 = t219;

    // 0x1419d975e: imul r14, rsi
    r14 = t220;

    // 0x1419d9762: xor r14, rdx
    r14 = t221;

    // 0x1419d976c: add r15, rdi
    r15 = t222;

    // 0x1419d976f: mov rax, r14
    rax = v7819;

    // 0x1419d9772: sub rax, r15
    rax = t223;

    // 0x1419d9775: mov r8, r15
    r8 = v7837;

    // 0x1419d9789: mov r14, qword ptr [rbp - 0x90]
    r14 = v5508;

    // 0x1419d9790: mov rsi, r14
    rsi = v7870;

    // 0x1419d9793: xor rsi, rdx
    rsi = t224;

    // 0x1419d9796: imul rsi, rdx
    rsi = t225;

    // 0x1419d979a: mov rcx, rsi
    rcx = v7881;

    // 0x1419d979d: shr rcx, 0x3c
    rcx = t226;

    // 0x1419d97a1: mov rbx, rsi
    rbx = v7881;

    // 0x1419d97a4: shr rbx, 0x20
    rbx = t227;

    // 0x1419d97a8: shr rbx, cl
    rbx = t228;

    // 0x1419d97b5: add r10, rax
    r10 = t229;

    // 0x1419d97b8: xor rbx, rsi
    rbx = t230;

    // 0x1419d97bb: imul rbx, rdx
    rbx = t231;

    // 0x1419d97c9: mov rsi, r14
    rsi = v7870;

    // 0x1419d97cc: xor rsi, rax
    rsi = t232;

    // 0x1419d97cf: imul rsi, rax
    rsi = t233;

    // 0x1419d97d3: mov rcx, rsi
    rcx = v7942;

    // 0x1419d97d6: shr rcx, 0x3c
    rcx = t234;

    // 0x1419d97da: mov rdx, rsi
    rdx = v7942;

    // 0x1419d97dd: shr rdx, 0x20
    rdx = t235;

    // 0x1419d97e1: shr rdx, cl
    rdx = t236;

    // 0x1419d97e4: xor rdx, rsi
    rdx = t237;

    // 0x1419d97e7: imul rdx, rax
    rdx = t238;

    // 0x1419d97eb: imul r10, r9
    r10 = t239;

    // 0x1419d97f6: mov ecx, r12d
    rcx = t240;

    // 0x1419d97f9: mov r15, qword ptr [rbp - 0x70]
    r15 = v5379;

    // 0x1419d97fd: and cl, r15b
    rcx = t241;

    // 0x1419d9800: lea rdi, [r8 + r10]
    rdi = t242;

    // 0x1419d980e: sub rsi, rdi
    rsi = t243;

    // 0x1419d9811: add rdi, qword ptr [rbp - 0xb0]
    rdi = t244;

    // 0x1419d9818: movzx eax, cl
    rax = t245;

    // 0x1419d981f: imul rsi, rax
    rsi = t246;

    // 0x1419d9823: add rdi, rsi
    rdi = t247;

    // 0x1419d9826: xor rbx, rdx
    rbx = t248;

    // 0x1419d9839: movsd xmm0, qword ptr [rbp - 0xa0]
    zmm0 = t249;

    // 0x1419d9841: movsd xmm1, qword ptr [rbp - 0x98]
    zmm1 = t250;

    // 0x1419d9849: movlhps xmm0, xmm1
    zmm0 = t251;

    // 0x1419d984c: mov r12, r11
    r12 = v7776;

    // 0x1419d984f: mov rax, qword ptr [rbp - 0x120]
    rax = v5913;

    // 0x1419d985b: mov rax, qword ptr [rbp - 0x18]
    rax = v6477;

    // 0x1419d9864: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6071;

    // 0x1419d986b: mov rax, qword ptr [rbp - 0xd0]
    rax = v6492;

    // 0x1419d9876: mov rax, qword ptr [rbp - 0x28]
    rax = v6509;

    // 0x1419d987e: sete r8b
    r8 = t252;

    // 0x1419d9882: mov r11, r8
    r11 = v8161;

    // 0x1419d9893: mov rax, r14
    rax = v7870;

    // 0x1419d9896: xor rax, r8
    rax = t253;

    // 0x1419d9899: imul rax, r8
    rax = t254;

    // 0x1419d989d: mov rcx, rax
    rcx = v8187;

    // 0x1419d98a0: shr rcx, 0x3c
    rcx = t255;

    // 0x1419d98a4: mov rbx, rax
    rbx = v8187;

    // 0x1419d98a7: shr rbx, 0x20
    rbx = t256;

    // 0x1419d98ab: shr rbx, cl
    rbx = t257;

    // 0x1419d98ae: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5441;

    // 0x1419d98b5: mov r13, qword ptr [rbp - 0x10]
    r13 = v6526;

    // 0x1419d98be: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6543;

    // 0x1419d98c2: mov r13d, dword ptr [rbp - 0x4c]
    r13 = t158;

    // 0x1419d98ca: xor rbx, rax
    rbx = t258;

    // 0x1419d98cd: imul rbx, r8
    rbx = t259;

    // 0x1419d98d1: xor rbx, rdx
    rbx = t260;

    // 0x1419d98e1: sete al
    rax = t261;

    // 0x1419d98f1: mov rbx, r14
    rbx = v7870;

    // 0x1419d98f4: xor rbx, r9
    rbx = t262;

    // 0x1419d98f7: imul rbx, r9
    rbx = t263;

    // 0x1419d98fb: mov rcx, rbx
    rcx = v8287;

    // 0x1419d98fe: shr rcx, 0x3c
    rcx = t264;

    // 0x1419d9902: mov r8, rbx
    r8 = v8287;

    // 0x1419d9905: shr r8, 0x20
    r8 = t265;

    // 0x1419d9909: shr r8, cl
    r8 = t266;

    // 0x1419d990c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6585;

    // 0x1419d9913: mov r13d, dword ptr [rbp - 0x50]
    r13 = t162;

    // 0x1419d991b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6330;

    // 0x1419d9922: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6627;

    // 0x1419d992e: xor r8, rbx
    r8 = t267;

    // 0x1419d9931: imul r8, r9
    r8 = t268;

    // 0x1419d9935: mov ebx, r11d
    rbx = t269;

    // 0x1419d9938: and bl, al
    rbx = t270;

    // 0x1419d993a: and bl, r15b
    rbx = t271;

    // 0x1419d993d: xor r8, rdx
    r8 = t272;

    // 0x1419d9950: sete r11b
    r11 = t273;

    // 0x1419d995e: xor r14, r8
    r14 = t274;

    // 0x1419d9961: imul r14, r8
    r14 = t275;

    // 0x1419d9965: mov rcx, r14
    rcx = v8405;

    // 0x1419d9968: shr rcx, 0x3c
    rcx = t276;

    // 0x1419d996c: mov r13, r14
    r13 = v8405;

    // 0x1419d996f: shr r13, 0x20
    r13 = t277;

    // 0x1419d9973: shr r13, cl
    r13 = t278;

    // 0x1419d9976: xor r13, r14
    r13 = t279;

    // 0x1419d9979: imul r13, r8
    r13 = t280;

    // 0x1419d997d: xor r13, rdx
    r13 = t281;

    // 0x1419d9980: sub r13, qword ptr [rbp - 0xb8]
    r13 = t282;

    // 0x1419d9987: sub r13, r10
    r13 = t283;

    // 0x1419d998a: sub r13, rsi
    r13 = t284;

    // 0x1419d9997: add rax, r13
    rax = t285;

    // 0x1419d999a: movzx ecx, bl
    rcx = t286;

    // 0x1419d999d: and ecx, r11d
    rcx = t287;

    // 0x1419d99a0: imul rax, rcx
    rax = t288;

    // 0x1419d99a4: mov r14, rcx
    r14 = v8491;

    // 0x1419d99ab: add rax, rdi
    rax = t289;

    // 0x1419d99bc: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5360;

    // 0x1419d99c3: xor rax, r12
    rax = t290;

    // 0x1419d99c6: mov r13, qword ptr [rbp - 0x48]
    r13 = v5306;

    // 0x1419d99ca: mov rdx, r13
    rdx = v8545;

    // 0x1419d99cd: sub rdx, rax
    rdx = t291;

    // 0x1419d99da: add rdx, rdi
    rdx = t292;

    // 0x1419d99dd: mov r8, qword ptr [rbp - 0x40]
    r8 = v6917;

    // 0x1419d99ef: imul rsi, r13
    rsi = t293;

    // 0x1419d99f3: add rax, r8
    rax = v8538;

    // 0x1419d99f6: sub rsi, rax
    rsi = t294;

    // 0x1419d99f9: add rsi, rdi
    rsi = t295;

    // 0x1419d99fc: mov rdi, rsi
    rdi = v8595;

    // 0x1419d99ff: mov r15, qword ptr [rbp - 0x68]
    r15 = v7196;

    // 0x1419d9a03: imul rdi, r15
    rdi = t296;

    // 0x1419d9a07: sub rdx, rdi
    rdx = t297;

    // 0x1419d9a0a: sub rdx, r8
    rdx = v8611;

    // 0x1419d9a0d: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5396;

    // 0x1419d9a14: sub rcx, rax
    rcx = t298;

    // 0x1419d9a17: add rcx, qword ptr [rbp - 0x128]
    rcx = t299;

    // 0x1419d9a1e: imul rdx, qword ptr [rbp - 0x78]
    rdx = t300;

    // 0x1419d9a23: sub rsi, rdi
    rsi = t301;

    // 0x1419d9a26: sub rsi, rdx
    rsi = t302;

    // 0x1419d9a29: imul rsi, qword ptr [rbp - 0x30]
    rsi = t303;

    // 0x1419d9a2e: sub rcx, rdi
    rcx = t304;

    // 0x1419d9a31: sub rcx, rdx
    rcx = t305;

    // 0x1419d9a34: sub rcx, rsi
    rcx = t306;

    // 0x1419d9a41: add r8, rcx
    r8 = t307;

    // 0x1419d9a44: add rdi, rax
    rdi = t308;

    // 0x1419d9a47: add rdi, rdx
    rdi = t309;

    // 0x1419d9a4a: add rdi, rsi
    rdi = t310;

    // 0x1419d9a57: add rax, rdi
    rax = t311;

    // 0x1419d9a5a: or r14, qword ptr [rbp - 0x38]
    r14 = t312;

    // 0x1419d9a5e: imul r8, r14
    r8 = t313;

    // 0x1419d9a62: add rax, r8
    rax = t314;

    // 0x1419d9a6f: mov rdi, r13
    rdi = v8545;

    // 0x1419d9a72: and rdi, rsi
    rdi = t315;

    // 0x1419d9a75: add rdi, rdi
    rdi = t316;

    // 0x1419d9a78: lea rdx, [rsi + r13]
    rdx = t317;

    // 0x1419d9a7c: mov r8, rdx
    r8 = v8775;

    // 0x1419d9a7f: sub rdx, rdi
    rdx = t318;

    // 0x1419d9a8c: and r8, rdi
    r8 = t319;

    // 0x1419d9a8f: and rdx, rdi
    rdx = t320;

    // 0x1419d9a92: mov rdi, r13
    rdi = v8545;

    // 0x1419d9a95: shr rdi, 0x28
    rdi = t321;

    // 0x1419d9a99: mov r9, r13
    r9 = v8545;

    // 0x1419d9a9c: shr r9, 0x27
    r9 = t322;

    // 0x1419d9aa0: and r9d, 0x127898
    r9 = t323;

    // 0x1419d9aac: seta bl
    rbx = t324;

    // 0x1419d9aaf: or ebx, r9d
    rbx = t325;

    // 0x1419d9ab5: adc edi, 0
    rdi = t326;

    // 0x1419d9ab8: sub edi, ebx
    rdi = t327;

    // 0x1419d9aba: add edi, 0x93c4c
    rdi = t328;

    // 0x1419d9ac0: shl rdi, 0x28
    rdi = t329;

    // 0x1419d9ac4: mov r10, qword ptr [rbp - 0x148]
    r10 = v5319;

    // 0x1419d9acb: sub rdx, r10
    rdx = t330;

    // 0x1419d9ace: add rdx, rdi
    rdx = t331;

    // 0x1419d9ad1: mov rdi, r13
    rdi = v8545;

    // 0x1419d9ad4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5332;

    // 0x1419d9adb: sub rdi, rsi
    rdi = t332;

    // 0x1419d9ade: imul rdi, r14
    rdi = t333;

    // 0x1419d9ae2: add rdi, rsi
    rdi = t334;

    // 0x1419d9ae9: imul rdx, r14
    rdx = t335;

    // 0x1419d9aed: add rdx, r10
    rdx = t336;

    // 0x1419d9af0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5345;

    // 0x1419d9af4: sub r10, rsi
    r10 = t337;

    // 0x1419d9af7: imul r10, r14
    r10 = t338;

    // 0x1419d9afb: add r10, rsi
    r10 = t339;

    // 0x1419d9b08: xor rdi, r12
    rdi = t340;

    // 0x1419d9b0b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5441;

    // 0x1419d9b12: sub rdi, r9
    rdi = t341;

    // 0x1419d9b1f: add rsi, rdi
    rsi = t342;

    // 0x1419d9b2b: or ecx, r15d
    rcx = t343;

    // 0x1419d9b2e: or edi, ecx
    rdi = t344;

    // 0x1419d9b30: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v7311;

    // 0x1419d9b37: or rbx, qword ptr [rbp - 0xf8]
    rbx = v7125;

    // 0x1419d9b3e: imul rsi, r14
    rsi = t345;

    // 0x1419d9b42: add rsi, r9
    rsi = t346;

    // 0x1419d9b53: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6364;

    // 0x1419d9b5e: or rbx, qword ptr [rbp - 0x100]
    rbx = v7165;

    // 0x1419d9b65: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5358;

    // 0x1419d9b6c: mov r15, qword ptr [rbp - 0x10]
    r15 = v8515;

    // 0x1419d9b7b: mov rax, qword ptr [rbp - 0x48]
    rax = v8930;

    // 0x1419d9b91: setne al
    rax = t347;

    // 0x1419d9b94: or al, byte ptr [rbp - 1]
    rax = t348;

    // 0x1419d9b97: movzx eax, al
    rax = t349;

    // 0x1419d9b9a: and eax, edi
    rax = t350;

    // 0x1419d9b9c: mov r10, qword ptr [rbp - 0x30]
    r10 = v7790;

    // 0x1419d9ba0: or eax, r10d
    rax = t351;

    // 0x1419d9bb9: add rsi, r8
    rsi = v9066;

    // 0x1419d9bc4: add rcx, qword ptr [rbp - 0x88]
    rcx = v6071;

    // 0x1419d9bcb: add rcx, rax
    rcx = v9208;

    // 0x1419d9bce: imul rcx, r14
    rcx = t352;

    // 0x1419d9bd2: add rcx, rsi
    rcx = v9224;

    // 0x1419d9bdc: mov r15, qword ptr [rbp - 0x90]
    r15 = v5508;

    // 0x1419d9be3: mov rax, r15
    rax = v9247;

    // 0x1419d9be6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5456;

    // 0x1419d9bed: sub rax, rdx
    rax = t353;

    // 0x1419d9bf0: imul rax, r14
    rax = t354;

    // 0x1419d9bf4: add rax, rdx
    rax = t355;

    // 0x1419d9bfe: mov rax, r9
    rax = v8992;

    // 0x1419d9c01: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5469;

    // 0x1419d9c08: sub rax, rdx
    rax = t356;

    // 0x1419d9c0b: imul rax, r14
    rax = t357;

    // 0x1419d9c0f: add rax, rdx
    rax = t358;

    // 0x1419d9c19: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5495;

    // 0x1419d9c20: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5946;

    // 0x1419d9c27: sub r8, rdi
    r8 = v9321;

    // 0x1419d9c2a: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5482;

    // 0x1419d9c31: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5965;

    // 0x1419d9c38: sbb rcx, rsi
    rcx = t359;

    // 0x1419d9c3b: and r11b, byte ptr [rbp - 0x20]
    r11 = t360;

    // 0x1419d9c3f: mov rax, qword ptr [rbp - 0x70]
    rax = v5379;

    // 0x1419d9c43: and r11b, al
    r11 = t361;

    // 0x1419d9c46: and eax, r12d
    rax = t362;

    // 0x1419d9c49: movzx edx, r11b
    rdx = t363;

    // 0x1419d9c4d: mov r9, qword ptr [rbp - 0x18]
    r9 = v8161;

    // 0x1419d9c51: and r9d, edx
    r9 = t364;

    // 0x1419d9c54: or r9d, eax
    r9 = t365;

    // 0x1419d9c57: imul rcx, r9
    rcx = t366;

    // 0x1419d9c5b: mov rax, r8
    rax = v9323;

    // 0x1419d9c5e: imul rax, r9
    rax = t367;

    // 0x1419d9c62: add rax, rdi
    rax = v9395;

    // 0x1419d9c65: adc rcx, rsi
    rcx = t368;

    // 0x1419d9c76: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5813;

    // 0x1419d9c7d: sub rcx, r15
    rcx = t369;

    // 0x1419d9c80: imul rcx, r14
    rcx = t370;

    // 0x1419d9c84: add rcx, r15
    rcx = t371;

    // 0x1419d9c98: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5293;

    // 0x1419d9c9f: sub rax, rdi
    rax = t372;

    // 0x1419d9ca2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6917;

    // 0x1419d9ca6: mov rsi, rcx
    rsi = v9482;

    // 0x1419d9cb7: sub rdx, rsi
    rdx = v9490;

    // 0x1419d9cba: mov r8, qword ptr [rbp - 0x68]
    r8 = v7196;

    // 0x1419d9cbe: imul rdx, r8
    rdx = t373;

    // 0x1419d9cc2: sub rax, rsi
    rax = v9474;

    // 0x1419d9cc5: sub rax, rdx
    rax = t374;

    // 0x1419d9cc8: add rdx, rsi
    rdx = v9502;

    // 0x1419d9ccb: mov r9, qword ptr [rbp - 0x78]
    r9 = v7376;

    // 0x1419d9ccf: imul rax, r9
    rax = t375;

    // 0x1419d9cd3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7819;

    // 0x1419d9cda: sub rsi, rdx
    rsi = t376;

    // 0x1419d9cdd: sub rsi, rax
    rsi = t377;

    // 0x1419d9ce0: mov r11, rsi
    r11 = v9546;

    // 0x1419d9ced: add rsi, r11
    rsi = t378;

    // 0x1419d9cf0: add rdx, rdi
    rdx = t379;

    // 0x1419d9cf3: add rdx, rax
    rdx = t380;

    // 0x1419d9d00: add rax, rdx
    rax = t381;

    // 0x1419d9d03: imul rsi, r10
    rsi = t382;

    // 0x1419d9d07: add rax, rsi
    rax = t383;

    // 0x1419d9d11: mov rax, qword ptr [rbp - 0x130]
    rax = v6644;

    // 0x1419d9d18: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7407;

    // 0x1419d9d2f: add rax, rdi
    rax = t384;

    // 0x1419d9d3c: add rdi, rax
    rdi = t385;

    // 0x1419d9d49: mov rax, rcx
    rax = v9482;

    // 0x1419d9d50: imul rdx, r9
    rdx = t386;

    // 0x1419d9d54: add rdi, rdx
    rdi = t387;

    // 0x1419d9d68: lea rdi, [rsi + rdx]
    rdi = v9686;

    // 0x1419d9d6c: imul rdi, r8
    rdi = t388;

    // 0x1419d9d7e: sub rsi, rdi
    rsi = t389;

    // 0x1419d9d81: add r8, rsi
    r8 = t390;

    // 0x1419d9d84: imul r8, r9
    r8 = t391;

    // 0x1419d9d88: sub rsi, r8
    rsi = t392;

    // 0x1419d9d8b: add rdx, rsi
    rdx = t393;

    // 0x1419d9d8e: imul rdx, r10
    rdx = t394;

    // 0x1419d9d92: sub rsi, rdx
    rsi = t395;

    // 0x1419d9d9f: add r9, rsi
    r9 = t396;

    // 0x1419d9da2: imul r9, qword ptr [rbp - 0x38]
    r9 = t397;

    // 0x1419d9da7: sub rsi, r9
    rsi = t398;

    // 0x1419d9db4: add r10, rsi
    r10 = t399;

    // 0x1419d9db7: imul r10, qword ptr [rbp - 0x28]
    r10 = t400;

    // 0x1419d9dbc: add rax, qword ptr [rbp - 0x140]
    rax = v5435;

    // 0x1419d9dc3: add rax, rdi
    rax = t401;

    // 0x1419d9dc6: add rax, r8
    rax = t402;

    // 0x1419d9dc9: add rax, rdx
    rax = t403;

    // 0x1419d9dcc: add rax, r9
    rax = t404;

    // 0x1419d9dcf: add rax, r10
    rax = t405;

    // 0x1419d9ddc: add rdx, rax
    rdx = t406;

    // 0x1419d9ddf: add rdx, qword ptr [rbp - 0x10]
    rdx = t407;

    // 0x1419d9de3: mov r12, rbx
    r12 = v9077;

    // 0x1419d9ded: pop rbp
    rbp = v4153;

    // 0x1403d0d3d: mov rsp, r12
    rsp = v9850;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8748;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8953;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9114;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8975;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9052;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9228;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9265;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9300;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t408;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9451;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140225c7c: mov rsi, r8
    rsi = v9884;

    // 0x140225c7f: mov rbx, rcx
    rbx = v9878;

    // 0x140225c8c: imul r8, rax
    r8 = t409;

    // 0x140225c90: mov r13, r8
    r13 = v10067;

    // 0x140225c93: shr r13, 0x20
    r13 = t410;

    // 0x140225c97: mov rcx, r8
    rcx = v10067;

    // 0x140225c9a: shr rcx, 0x3c
    rcx = t411;

    // 0x140225c9e: shr r13, cl
    r13 = t412;

    // 0x140225ca1: mov r15, rdx
    r15 = v9935;

    // 0x140225ca4: xor r13, r8
    r13 = t413;

    // 0x140225ca7: imul r13, rax
    r13 = t414;

    // 0x140225cab: xor r13, rsi
    r13 = t415;

    // 0x140225cbc: imul rcx, r13
    rcx = t416;

    // 0x140225cca: xor rdx, rcx
    rdx = t417;

    // 0x140225ccd: imul r14d, r13d, 0x7a5a3bfa
    r14 = t418;

    // 0x140225cd4: xor r14d, 0xcd6b620a
    r14 = t419;

    // 0x140225ce4: mov ebp, r9d
    rbp = t420;

    // 0x140225cf1: movabs rdi, 0xffffffffffff
    rdi = 0xffffffffffff;

    // 0x140225d05: imul rax, r13
    rax = t421;

    // 0x140225d10: neg rax
    rax = t422;

    // 0x140225d21: imul rax, r13
    rax = t423;

    // 0x140225d2c: neg rax
    rax = t424;

    // 0x140225d2f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140225d3d: imul rax, r13
    rax = t425;

    // 0x140225d4b: xor rsi, r8
    rsi = t426;

    // 0x140225d4e: xor rsi, rax
    rsi = t427;

    // 0x140225d51: mov r9, rcx
    r9 = v10177;

    // 0x140225d54: and r9, rdi
    r9 = 0x0;

    // 0x140225d57: shr rcx, 0x30
    rcx = 0x0;

    // 0x140225d5b: imul r12, r13
    r12 = t428;

    // 0x140225d66: sub rax, r12
    rax = t429;

    // 0x140225d69: mov r8, rsi
    r8 = v10212;

    // 0x140225d6c: call rax
    rsp = 0x7fff001fee80;

    // 0x14044b8bc: call 0x14038d063
    *(uint64_t*)0x7fff001fee38 = 0x14044b8c1;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t465;
    *(uint8_t*)0x7fff001fef2e = t466;
    *(uint8_t*)0x7fff001fef2d = t467;
    *(uint8_t*)0x7fff001fef2c = t468;
    *(uint8_t*)0x7fff001fef2b = t469;
    *(uint8_t*)0x7fff001fef2a = t470;
    *(uint8_t*)0x7fff001fef29 = t471;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t472;
    *(uint8_t*)0x7fff001fef3e = t473;
    *(uint8_t*)0x7fff001fef3d = t474;
    *(uint8_t*)0x7fff001fef3c = t475;
    *(uint8_t*)0x7fff001fef3b = t476;
    *(uint8_t*)0x7fff001fef3a = t477;
    *(uint8_t*)0x7fff001fef39 = t478;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t479;
    *(uint8_t*)0x7fff001fef46 = t480;
    *(uint8_t*)0x7fff001fef45 = t481;
    *(uint8_t*)0x7fff001fef44 = t482;
    *(uint8_t*)0x7fff001fef43 = t483;
    *(uint8_t*)0x7fff001fef42 = t484;
    *(uint8_t*)0x7fff001fef41 = t485;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t486;
    *(uint8_t*)0x7fff001fef66 = t487;
    *(uint8_t*)0x7fff001fef65 = t488;
    *(uint8_t*)0x7fff001fef64 = t489;
    *(uint8_t*)0x7fff001fef63 = t490;
    *(uint8_t*)0x7fff001fef62 = t491;
    *(uint8_t*)0x7fff001fef61 = t492;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t493;
    *(uint8_t*)0x7fff001fef96 = t494;
    *(uint8_t*)0x7fff001fef95 = t495;
    *(uint8_t*)0x7fff001fef94 = t496;
    *(uint8_t*)0x7fff001fef93 = t497;
    *(uint8_t*)0x7fff001fef92 = t498;
    *(uint8_t*)0x7fff001fef91 = t499;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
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
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14044b8cb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fa13b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fa13c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143bfdf: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143bfff: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2798;

    // 0x14143c010: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc8b4cef1093cd07e;

    // 0x14143c0ed: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v3063;

    // 0x14143c13a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3157;

    // 0x14143c14c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3184;

    // 0x14143c163: cmp r14, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x14143c169: and ebx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x14143c177: imul r15d, r13d, 0xc14e0e3f
    *(bytes<0>*)<sym> = t523;

    // 0x14143c196: and edx, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x14143c198: and eax, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x14143c19d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v3296;

    // 0x14143c1a7: shr r15d, 0x13
    *(bytes<0>*)<sym> = t532;

    // 0x14143c1b1: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143c1b8: cmp edx, esi
    *(bytes<0>*)<sym> = v3280;

    // 0x14143c1be: sub r15d, r13d
    *(bytes<0>*)<sym> = t533;

    // 0x14143c1c1: shl r15d, 0x13
    *(bytes<0>*)<sym> = t534;

    // 0x14143c1ea: or r15d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x14143c2b4: mov dword ptr [r10 + rcx], r15d
    *(uint8_t*)0x7fff001fee2f = t536;
    *(uint8_t*)0x7fff001fee2e = t537;
    *(uint8_t*)0x7fff001fee2d = t538;
    *(uint8_t*)0x7fff001fee2c = t539;
    *(uint32_t*)0x7fff001fee2c = v3430;

    // 0x14143c2d2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7d41175cf2388a01;

    // 0x14143c368: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v3825;

    // 0x14143c38b: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v3917;

    // 0x14143c3d5: mov qword ptr [r11 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v4002;

    // 0x14143c3fd: mov qword ptr [r11 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v4045;

    // 0x14143c41d: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t554;
    *(uint8_t*)0x7fff001fefe6 = t555;
    *(uint8_t*)0x7fff001fefe5 = t556;
    *(uint8_t*)0x7fff001fefe4 = t557;
    *(uint8_t*)0x7fff001fefe3 = t558;
    *(uint8_t*)0x7fff001fefe2 = t559;
    *(uint8_t*)0x7fff001fefe1 = t560;
    *(uint64_t*)0x7fff001fefe0 = v4092;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v4157;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t561;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = v3926;
    *(uint8_t*)0x7fff001fed96 = v3927;
    *(uint8_t*)0x7fff001fed95 = v3928;
    *(uint8_t*)0x7fff001fed94 = v3929;
    *(uint8_t*)0x7fff001fed93 = v3930;
    *(uint8_t*)0x7fff001fed92 = v3931;
    *(uint8_t*)0x7fff001fed91 = v3932;
    *(uint8_t*)0x7fff001fed8f = v3884;
    *(uint8_t*)0x7fff001fed8e = v3885;
    *(uint8_t*)0x7fff001fed8d = v3886;
    *(uint8_t*)0x7fff001fed8c = v3887;
    *(uint8_t*)0x7fff001fed8b = v3888;
    *(uint8_t*)0x7fff001fed8a = v3889;
    *(uint8_t*)0x7fff001fed89 = v3890;
    *(uint128_t*)0x7fff001fed88 = v4190;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t562;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = v2143;
    *(uint8_t*)0x7fff001fedc6 = v2144;
    *(uint8_t*)0x7fff001fedc5 = v2145;
    *(uint8_t*)0x7fff001fedc4 = v2146;
    *(uint8_t*)0x7fff001fedc3 = v2147;
    *(uint8_t*)0x7fff001fedc2 = v2148;
    *(uint8_t*)0x7fff001fedc1 = v2149;
    *(uint8_t*)0x7fff001fedc0 = v2150;
    *(uint8_t*)0x7fff001fedbf = v2124;
    *(uint8_t*)0x7fff001fedbe = v2125;
    *(uint8_t*)0x7fff001fedbd = v2126;
    *(uint8_t*)0x7fff001fedbc = v2127;
    *(uint8_t*)0x7fff001fedbb = v2128;
    *(uint8_t*)0x7fff001fedba = v2129;
    *(uint8_t*)0x7fff001fedb9 = v2130;
    *(uint128_t*)0x7fff001fedb8 = v4305;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t563;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fede7 = v2184;
    *(uint8_t*)0x7fff001fede6 = v2185;
    *(uint8_t*)0x7fff001fede5 = v2186;
    *(uint8_t*)0x7fff001fede4 = v2187;
    *(uint8_t*)0x7fff001fede3 = v2188;
    *(uint8_t*)0x7fff001fede2 = v2189;
    *(uint8_t*)0x7fff001fede1 = v2190;
    *(uint8_t*)0x7fff001fede0 = v2191;
    *(uint8_t*)0x7fff001feddf = v2165;
    *(uint8_t*)0x7fff001fedde = v2166;
    *(uint8_t*)0x7fff001feddd = v2167;
    *(uint8_t*)0x7fff001feddc = v2168;
    *(uint8_t*)0x7fff001feddb = v2169;
    *(uint8_t*)0x7fff001fedda = v2170;
    *(uint8_t*)0x7fff001fedd9 = v2171;
    *(uint128_t*)0x7fff001fedd8 = v4382;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t564;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v2233;
    *(uint8_t*)0x7fff001fee16 = v2234;
    *(uint8_t*)0x7fff001fee15 = v2235;
    *(uint8_t*)0x7fff001fee14 = v2236;
    *(uint8_t*)0x7fff001fee13 = v2237;
    *(uint8_t*)0x7fff001fee12 = v2238;
    *(uint8_t*)0x7fff001fee11 = v2239;
    *(uint8_t*)0x7fff001fee0f = v2214;
    *(uint8_t*)0x7fff001fee0e = v2215;
    *(uint8_t*)0x7fff001fee0d = v2216;
    *(uint8_t*)0x7fff001fee0c = v2217;
    *(uint8_t*)0x7fff001fee0b = v2218;
    *(uint8_t*)0x7fff001fee0a = v2219;
    *(uint8_t*)0x7fff001fee09 = v2220;
    *(uint128_t*)0x7fff001fee08 = v4497;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x2;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x7f;
    *(uint8_t*)0x7fff001fee34 = 0xff;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x1f;
    *(uint8_t*)0x7fff001fee31 = 0xf0;
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x7fff001ff0000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x3d;
    *(uint128_t*)0x7fff001fee48 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t565;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = v2450;
    *(uint8_t*)0x7fff001fee76 = v2451;
    *(uint8_t*)0x7fff001fee75 = v2452;
    *(uint8_t*)0x7fff001fee74 = v2453;
    *(uint8_t*)0x7fff001fee73 = v2454;
    *(uint8_t*)0x7fff001fee72 = v2455;
    *(uint8_t*)0x7fff001fee71 = v2456;
    *(uint8_t*)0x7fff001fee6f = v2431;
    *(uint8_t*)0x7fff001fee6e = v2432;
    *(uint8_t*)0x7fff001fee6d = v2433;
    *(uint8_t*)0x7fff001fee6c = v2434;
    *(uint8_t*)0x7fff001fee6b = v2435;
    *(uint8_t*)0x7fff001fee6a = v2436;
    *(uint8_t*)0x7fff001fee69 = v2437;
    *(uint128_t*)0x7fff001fee68 = v4726;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t566;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = v2472;
    *(uint8_t*)0x7fff001fee86 = v2473;
    *(uint8_t*)0x7fff001fee85 = v2474;
    *(uint8_t*)0x7fff001fee84 = v2475;
    *(uint8_t*)0x7fff001fee83 = v2476;
    *(uint8_t*)0x7fff001fee82 = v2477;
    *(uint8_t*)0x7fff001fee81 = v2478;
    *(uint8_t*)0x7fff001fee7f = v4011;
    *(uint8_t*)0x7fff001fee7e = v4012;
    *(uint8_t*)0x7fff001fee7d = v4013;
    *(uint8_t*)0x7fff001fee7c = v4014;
    *(uint8_t*)0x7fff001fee7b = v4015;
    *(uint8_t*)0x7fff001fee7a = v4016;
    *(uint8_t*)0x7fff001fee79 = v4017;
    *(uint128_t*)0x7fff001fee78 = v4765;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t567;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v2494;
    *(uint8_t*)0x7fff001fee96 = v2495;
    *(uint8_t*)0x7fff001fee95 = v2496;
    *(uint8_t*)0x7fff001fee94 = v2497;
    *(uint8_t*)0x7fff001fee93 = v2498;
    *(uint8_t*)0x7fff001fee92 = v2499;
    *(uint8_t*)0x7fff001fee91 = v2500;
    *(uint8_t*)0x7fff001fee8f = v2483;
    *(uint8_t*)0x7fff001fee8e = v2484;
    *(uint8_t*)0x7fff001fee8d = v2485;
    *(uint8_t*)0x7fff001fee8c = v2486;
    *(uint8_t*)0x7fff001fee8b = v2487;
    *(uint8_t*)0x7fff001fee8a = v2488;
    *(uint8_t*)0x7fff001fee89 = v2489;
    *(uint128_t*)0x7fff001fee88 = v4804;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t568;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2535;
    *(uint8_t*)0x7fff001feeb6 = v2536;
    *(uint8_t*)0x7fff001feeb5 = v2537;
    *(uint8_t*)0x7fff001feeb4 = v2538;
    *(uint8_t*)0x7fff001feeb3 = v2539;
    *(uint8_t*)0x7fff001feeb2 = v2540;
    *(uint8_t*)0x7fff001feeb1 = v2541;
    *(uint8_t*)0x7fff001feeb0 = v2542;
    *(uint8_t*)0x7fff001feeaf = v2524;
    *(uint8_t*)0x7fff001feeae = v2525;
    *(uint8_t*)0x7fff001feead = v2526;
    *(uint8_t*)0x7fff001feeac = v2527;
    *(uint8_t*)0x7fff001feeab = v2528;
    *(uint8_t*)0x7fff001feeaa = v2529;
    *(uint8_t*)0x7fff001feea9 = v2530;
    *(uint128_t*)0x7fff001feea8 = v4881;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t569;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = v2595;
    *(uint8_t*)0x7fff001feee6 = v2596;
    *(uint8_t*)0x7fff001feee5 = v2597;
    *(uint8_t*)0x7fff001feee4 = v2598;
    *(uint8_t*)0x7fff001feee3 = v2599;
    *(uint8_t*)0x7fff001feee2 = v2600;
    *(uint8_t*)0x7fff001feee1 = v2601;
    *(uint8_t*)0x7fff001feedf = v2584;
    *(uint8_t*)0x7fff001feede = v2585;
    *(uint8_t*)0x7fff001feedd = v2586;
    *(uint8_t*)0x7fff001feedc = v2587;
    *(uint8_t*)0x7fff001feedb = v2588;
    *(uint8_t*)0x7fff001feeda = v2589;
    *(uint8_t*)0x7fff001feed9 = v2590;
    *(uint128_t*)0x7fff001feed8 = v4996;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t570;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v2644;
    *(uint8_t*)0x7fff001fef06 = v2645;
    *(uint8_t*)0x7fff001fef05 = v2646;
    *(uint8_t*)0x7fff001fef04 = v2647;
    *(uint8_t*)0x7fff001fef03 = v2648;
    *(uint8_t*)0x7fff001fef02 = v2649;
    *(uint8_t*)0x7fff001fef01 = v2650;
    *(uint8_t*)0x7fff001feeff = v2625;
    *(uint8_t*)0x7fff001feefe = v2626;
    *(uint8_t*)0x7fff001feefd = v2627;
    *(uint8_t*)0x7fff001feefc = v2628;
    *(uint8_t*)0x7fff001feefb = v2629;
    *(uint8_t*)0x7fff001feefa = v2630;
    *(uint8_t*)0x7fff001feef9 = v2631;
    *(uint128_t*)0x7fff001feef8 = v5073;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef18 = 0xffffffffffffff480000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401b6b94: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed8f = t571;
    *(uint8_t*)0x7fff001fed8e = t572;
    *(uint8_t*)0x7fff001fed8d = t573;
    *(uint8_t*)0x7fff001fed8c = t574;
    *(uint8_t*)0x7fff001fed8b = t575;
    *(uint8_t*)0x7fff001fed8a = t576;
    *(uint8_t*)0x7fff001fed89 = t577;
    *(uint64_t*)0x7fff001fed88 = v5211;

    // 0x1401b6ba5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef27 = t578;
    *(uint8_t*)0x7fff001fef26 = t579;
    *(uint8_t*)0x7fff001fef25 = t580;
    *(uint8_t*)0x7fff001fef24 = t581;
    *(uint8_t*)0x7fff001fef23 = t582;
    *(uint8_t*)0x7fff001fef22 = t583;
    *(uint8_t*)0x7fff001fef21 = t584;
    *(uint64_t*)0x7fff001fef20 = v5232;

    // 0x1419d8ed3: push rbp
    *(uint8_t*)0x7fff001fed77 = t585;
    *(uint8_t*)0x7fff001fed76 = t586;
    *(uint8_t*)0x7fff001fed75 = t587;
    *(uint8_t*)0x7fff001fed74 = t588;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v4153;

    // 0x1419d8ee2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fecc7 = t592;
    *(uint8_t*)0x7fff001fecc6 = t593;
    *(uint8_t*)0x7fff001fecc5 = t594;
    *(uint8_t*)0x7fff001fecc4 = t595;
    *(uint8_t*)0x7fff001fecc3 = t596;
    *(uint8_t*)0x7fff001fecc2 = t597;
    *(uint8_t*)0x7fff001fecc1 = t598;
    *(uint64_t*)0x7fff001fecc0 = v5293;

    // 0x1419d8eee: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fed2f = t599;
    *(uint8_t*)0x7fff001fed2e = t600;
    *(uint8_t*)0x7fff001fed2d = t601;
    *(uint8_t*)0x7fff001fed2c = t602;
    *(uint8_t*)0x7fff001fed2b = t603;
    *(uint8_t*)0x7fff001fed2a = t604;
    *(uint8_t*)0x7fff001fed29 = t605;
    *(uint64_t*)0x7fff001fed28 = v5306;

    // 0x1419d8ef7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fec2f = t606;
    *(uint8_t*)0x7fff001fec2e = t607;
    *(uint8_t*)0x7fff001fec2d = t608;
    *(uint8_t*)0x7fff001fec2c = t609;
    *(uint8_t*)0x7fff001fec2b = t610;
    *(uint8_t*)0x7fff001fec2a = t611;
    *(uint8_t*)0x7fff001fec29 = t612;
    *(uint64_t*)0x7fff001fec28 = v5319;

    // 0x1419d8f03: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fec3f = t613;
    *(uint8_t*)0x7fff001fec3e = t614;
    *(uint8_t*)0x7fff001fec3d = t615;
    *(uint8_t*)0x7fff001fec3c = t616;
    *(uint8_t*)0x7fff001fec3b = t617;
    *(uint8_t*)0x7fff001fec3a = t618;
    *(uint8_t*)0x7fff001fec39 = t619;
    *(uint64_t*)0x7fff001fec38 = v5332;

    // 0x1419d8f12: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fecf7 = t620;
    *(uint8_t*)0x7fff001fecf6 = t621;
    *(uint8_t*)0x7fff001fecf5 = t622;
    *(uint8_t*)0x7fff001fecf4 = t623;
    *(uint8_t*)0x7fff001fecf3 = t624;
    *(uint8_t*)0x7fff001fecf2 = t625;
    *(uint8_t*)0x7fff001fecf1 = t626;
    *(uint64_t*)0x7fff001fecf0 = v5345;

    // 0x1419d8f2e: cmp r12, rax
    *(bytes<0>*)<sym> = t627;

    // 0x1419d8f69: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xed;
    *(uint64_t*)0x7fff001fec18 = v5358;

    // 0x1419d8f82: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feccf = t628;
    *(uint8_t*)0x7fff001fecce = t629;
    *(uint8_t*)0x7fff001feccd = t630;
    *(uint8_t*)0x7fff001feccc = t631;
    *(uint8_t*)0x7fff001feccb = t632;
    *(uint8_t*)0x7fff001fecca = t633;
    *(uint8_t*)0x7fff001fecc9 = t634;
    *(uint64_t*)0x7fff001fecc8 = v5441;

    // 0x1419d8f97: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fec17 = t635;
    *(uint8_t*)0x7fff001fec16 = t636;
    *(uint8_t*)0x7fff001fec15 = t637;
    *(uint8_t*)0x7fff001fec14 = t638;
    *(uint8_t*)0x7fff001fec13 = t639;
    *(uint8_t*)0x7fff001fec12 = t640;
    *(uint8_t*)0x7fff001fec11 = t641;
    *(uint64_t*)0x7fff001fec10 = v5456;

    // 0x1419d8fa5: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001fec0f = t642;
    *(uint8_t*)0x7fff001fec0e = t643;
    *(uint8_t*)0x7fff001fec0d = t644;
    *(uint8_t*)0x7fff001fec0c = t645;
    *(uint8_t*)0x7fff001fec0b = t646;
    *(uint8_t*)0x7fff001fec0a = t647;
    *(uint8_t*)0x7fff001fec09 = t648;
    *(uint64_t*)0x7fff001fec08 = v5469;

    // 0x1419d8fb3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v5482;

    // 0x1419d8fc1: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v5495;

    // 0x1419d8fcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fece7 = t649;
    *(uint8_t*)0x7fff001fece6 = t650;
    *(uint8_t*)0x7fff001fece5 = t651;
    *(uint8_t*)0x7fff001fece4 = t652;
    *(uint8_t*)0x7fff001fece3 = t653;
    *(uint8_t*)0x7fff001fece2 = t654;
    *(uint8_t*)0x7fff001fece1 = t655;
    *(uint64_t*)0x7fff001fece0 = v5508;

    // 0x1419d8fd6: mov qword ptr [rdx + r15], rbx
    *(uint8_t*)0x7fff001fefff = t613;
    *(uint8_t*)0x7fff001feffe = t614;
    *(uint8_t*)0x7fff001feffd = t615;
    *(uint8_t*)0x7fff001feffc = t616;
    *(uint8_t*)0x7fff001feffb = t617;
    *(uint8_t*)0x7fff001feffa = t618;
    *(uint8_t*)0x7fff001feff9 = t619;
    *(uint64_t*)0x7fff001feff8 = v5332;

    // 0x1419d8ffb: mov qword ptr [rdx + r15], r13
    *(uint8_t*)0x7fff001feff7 = t620;
    *(uint8_t*)0x7fff001feff6 = t621;
    *(uint8_t*)0x7fff001feff5 = t622;
    *(uint8_t*)0x7fff001feff4 = t623;
    *(uint8_t*)0x7fff001feff3 = t624;
    *(uint8_t*)0x7fff001feff2 = t625;
    *(uint8_t*)0x7fff001feff1 = t626;
    *(uint64_t*)0x7fff001feff0 = v5345;

    // 0x1419d9020: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001fefef = t642;
    *(uint8_t*)0x7fff001fefee = t643;
    *(uint8_t*)0x7fff001fefed = t644;
    *(uint8_t*)0x7fff001fefec = t645;
    *(uint8_t*)0x7fff001fefeb = t646;
    *(uint8_t*)0x7fff001fefea = t647;
    *(uint8_t*)0x7fff001fefe9 = t648;
    *(uint64_t*)0x7fff001fefe8 = v5469;

    // 0x1419d9045: mov qword ptr [rdx + r15], r9
    *(uint8_t*)0x7fff001fefe7 = t635;
    *(uint8_t*)0x7fff001fefe6 = t636;
    *(uint8_t*)0x7fff001fefe5 = t637;
    *(uint8_t*)0x7fff001fefe4 = t638;
    *(uint8_t*)0x7fff001fefe3 = t639;
    *(uint8_t*)0x7fff001fefe2 = t640;
    *(uint8_t*)0x7fff001fefe1 = t641;
    *(uint64_t*)0x7fff001fefe0 = v5456;

    // 0x1419d9060: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v5396;

    // 0x1419d909a: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x3d;
    *(uint64_t*)0x7fff001fec30 = v5435;

    // 0x1419d90f1: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fec27 = t656;
    *(uint8_t*)0x7fff001fec26 = t657;
    *(uint8_t*)0x7fff001fec25 = t658;
    *(uint8_t*)0x7fff001fec24 = t659;
    *(uint8_t*)0x7fff001fec23 = t660;
    *(uint8_t*)0x7fff001fec22 = t661;
    *(uint8_t*)0x7fff001fec21 = t662;
    *(uint64_t*)0x7fff001fec20 = v5813;

    // 0x1419d9106: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fed37 = t663;
    *(uint8_t*)0x7fff001fed36 = t664;
    *(uint8_t*)0x7fff001fed35 = t665;
    *(uint8_t*)0x7fff001fed34 = t666;
    *(uint8_t*)0x7fff001fed33 = t667;
    *(uint8_t*)0x7fff001fed32 = t668;
    *(uint8_t*)0x7fff001fed31 = t669;
    *(uint64_t*)0x7fff001fed30 = v5846;

    // 0x1419d910e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed3f = t670;
    *(uint8_t*)0x7fff001fed3e = t671;
    *(uint8_t*)0x7fff001fed3d = t672;
    *(uint8_t*)0x7fff001fed3c = t673;
    *(uint8_t*)0x7fff001fed3b = t674;
    *(uint8_t*)0x7fff001fed3a = t675;
    *(uint8_t*)0x7fff001fed39 = t676;
    *(uint64_t*)0x7fff001fed38 = v5861;

    // 0x1419d9112: mov eax, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1419d9115: xor eax, 0x398060d1
    *(bytes<0>*)<sym> = t678;

    // 0x1419d911a: add eax, 0x4588f8d2
    *(bytes<0>*)<sym> = t679;

    // 0x1419d911f: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fed43 = t680;
    *(uint8_t*)0x7fff001fed42 = t681;
    *(uint8_t*)0x7fff001fed41 = t682;
    *(uint32_t*)0x7fff001fed40 = v5887;

    // 0x1419d912c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fec57 = t683;
    *(uint8_t*)0x7fff001fec56 = t684;
    *(uint8_t*)0x7fff001fec55 = t685;
    *(uint8_t*)0x7fff001fec54 = t686;
    *(uint8_t*)0x7fff001fec53 = t687;
    *(uint8_t*)0x7fff001fec52 = t688;
    *(uint8_t*)0x7fff001fec51 = t689;
    *(uint64_t*)0x7fff001fec50 = v5913;

    // 0x1419d9150: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fecd7 = t690;
    *(uint8_t*)0x7fff001fecd6 = t691;
    *(uint8_t*)0x7fff001fecd5 = t692;
    *(uint8_t*)0x7fff001fecd4 = t693;
    *(uint8_t*)0x7fff001fecd3 = t694;
    *(uint8_t*)0x7fff001fecd2 = t695;
    *(uint8_t*)0x7fff001fecd1 = t696;
    *(uint64_t*)0x7fff001fecd0 = v5946;

    // 0x1419d915b: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fecdf = t697;
    *(uint8_t*)0x7fff001fecde = t698;
    *(uint8_t*)0x7fff001fecdd = t699;
    *(uint8_t*)0x7fff001fecdc = t700;
    *(uint8_t*)0x7fff001fecdb = t701;
    *(uint8_t*)0x7fff001fecda = t702;
    *(uint8_t*)0x7fff001fecd9 = t703;
    *(uint64_t*)0x7fff001fecd8 = v5965;

    // 0x1419d9162: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fefb7 = t704;
    *(uint8_t*)0x7fff001fefb6 = t705;
    *(uint8_t*)0x7fff001fefb5 = t706;
    *(uint8_t*)0x7fff001fefb4 = t707;
    *(uint8_t*)0x7fff001fefb3 = t708;
    *(uint8_t*)0x7fff001fefb2 = t709;
    *(uint8_t*)0x7fff001fefb1 = t710;
    *(uint64_t*)0x7fff001fefb0 = v5707;

    // 0x1419d9183: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fed5f = t711;
    *(uint8_t*)0x7fff001fed5e = t712;
    *(uint8_t*)0x7fff001fed5d = t713;
    *(uint8_t*)0x7fff001fed5c = t714;
    *(uint8_t*)0x7fff001fed5b = t715;
    *(uint8_t*)0x7fff001fed5a = t716;
    *(uint8_t*)0x7fff001fed59 = t717;
    *(uint64_t*)0x7fff001fed58 = v6014;

    // 0x1419d91be: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fecef = t718;
    *(uint8_t*)0x7fff001fecee = t719;
    *(uint8_t*)0x7fff001feced = t720;
    *(uint8_t*)0x7fff001fecec = t721;
    *(uint8_t*)0x7fff001feceb = t722;
    *(uint8_t*)0x7fff001fecea = t723;
    *(uint8_t*)0x7fff001fece9 = t724;
    *(uint64_t*)0x7fff001fece8 = v6071;

    // 0x1419d91d2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fec4f = t725;
    *(uint8_t*)0x7fff001fec4e = t726;
    *(uint8_t*)0x7fff001fec4d = t727;
    *(uint8_t*)0x7fff001fec4c = t728;
    *(uint8_t*)0x7fff001fec4b = t729;
    *(uint8_t*)0x7fff001fec4a = t730;
    *(uint8_t*)0x7fff001fec49 = t731;
    *(uint64_t*)0x7fff001fec48 = v6092;

    // 0x1419d91e9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed4f = t732;
    *(uint8_t*)0x7fff001fed4e = t733;
    *(uint8_t*)0x7fff001fed4d = t734;
    *(uint8_t*)0x7fff001fed4c = t735;
    *(uint8_t*)0x7fff001fed4b = t736;
    *(uint8_t*)0x7fff001fed4a = t737;
    *(uint8_t*)0x7fff001fed49 = t738;
    *(uint64_t*)0x7fff001fed48 = v6120;

    // 0x1419d920a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed67 = t739;
    *(uint8_t*)0x7fff001fed66 = t740;
    *(uint8_t*)0x7fff001fed65 = t741;
    *(uint8_t*)0x7fff001fed64 = t742;
    *(uint8_t*)0x7fff001fed63 = t743;
    *(uint8_t*)0x7fff001fed62 = t744;
    *(uint8_t*)0x7fff001fed61 = t745;
    *(uint64_t*)0x7fff001fed60 = v6158;

    // 0x1419d922b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fed57 = t746;
    *(uint8_t*)0x7fff001fed56 = t747;
    *(uint8_t*)0x7fff001fed55 = t748;
    *(uint8_t*)0x7fff001fed54 = t749;
    *(uint8_t*)0x7fff001fed53 = t750;
    *(uint8_t*)0x7fff001fed52 = t751;
    *(uint8_t*)0x7fff001fed51 = t752;
    *(uint64_t*)0x7fff001fed50 = v6196;

    // 0x1419d92ae: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fec87 = t753;
    *(uint8_t*)0x7fff001fec86 = t754;
    *(uint8_t*)0x7fff001fec85 = t755;
    *(uint8_t*)0x7fff001fec84 = t756;
    *(uint8_t*)0x7fff001fec83 = t757;
    *(uint8_t*)0x7fff001fec82 = t758;
    *(uint8_t*)0x7fff001fec81 = t759;
    *(uint64_t*)0x7fff001fec80 = v6330;

    // 0x1419d9317: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5379;

    // 0x1419d9323: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed5f = t760;
    *(uint8_t*)0x7fff001fed5e = t761;
    *(uint8_t*)0x7fff001fed5d = t762;
    *(uint8_t*)0x7fff001fed5c = t763;
    *(uint8_t*)0x7fff001fed5b = t764;
    *(uint8_t*)0x7fff001fed5a = t765;
    *(uint8_t*)0x7fff001fed59 = t766;
    *(uint64_t*)0x7fff001fed58 = v6477;

    // 0x1419d932b: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001feca7 = t767;
    *(uint8_t*)0x7fff001feca6 = t768;
    *(uint8_t*)0x7fff001feca5 = t769;
    *(uint8_t*)0x7fff001feca4 = t770;
    *(uint8_t*)0x7fff001feca3 = t771;
    *(uint8_t*)0x7fff001feca2 = t772;
    *(uint8_t*)0x7fff001feca1 = t773;
    *(uint64_t*)0x7fff001feca0 = v6492;

    // 0x1419d933a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fed4f = t774;
    *(uint8_t*)0x7fff001fed4e = t775;
    *(uint8_t*)0x7fff001fed4d = t776;
    *(uint8_t*)0x7fff001fed4c = t777;
    *(uint8_t*)0x7fff001fed4b = t778;
    *(uint8_t*)0x7fff001fed4a = t779;
    *(uint8_t*)0x7fff001fed49 = t780;
    *(uint64_t*)0x7fff001fed48 = v6509;

    // 0x1419d9346: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fed67 = t781;
    *(uint8_t*)0x7fff001fed66 = t782;
    *(uint8_t*)0x7fff001fed65 = t783;
    *(uint8_t*)0x7fff001fed64 = t784;
    *(uint8_t*)0x7fff001fed63 = t785;
    *(uint8_t*)0x7fff001fed62 = t786;
    *(uint8_t*)0x7fff001fed61 = t787;
    *(uint64_t*)0x7fff001fed60 = v6526;

    // 0x1419d9352: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fed57 = t788;
    *(uint8_t*)0x7fff001fed56 = t789;
    *(uint8_t*)0x7fff001fed55 = t790;
    *(uint8_t*)0x7fff001fed54 = t791;
    *(uint8_t*)0x7fff001fed53 = t792;
    *(uint8_t*)0x7fff001fed52 = t793;
    *(uint8_t*)0x7fff001fed51 = t794;
    *(uint64_t*)0x7fff001fed50 = v6543;

    // 0x1419d9356: mov ecx, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1419d9359: xor ecx, 0xa86dcc15
    *(bytes<0>*)<sym> = t795;

    // 0x1419d935f: add ecx, 0xd4926816
    *(bytes<0>*)<sym> = t796;

    // 0x1419d9365: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fed27 = t797;
    *(uint8_t*)0x7fff001fed26 = t798;
    *(uint8_t*)0x7fff001fed25 = t799;
    *(uint8_t*)0x7fff001fed24 = t800;
    *(uint32_t*)0x7fff001fed24 = v6569;

    // 0x1419d936c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fec97 = t801;
    *(uint8_t*)0x7fff001fec96 = t802;
    *(uint8_t*)0x7fff001fec95 = t803;
    *(uint8_t*)0x7fff001fec94 = t804;
    *(uint8_t*)0x7fff001fec93 = t805;
    *(uint8_t*)0x7fff001fec92 = t806;
    *(uint8_t*)0x7fff001fec91 = t807;
    *(uint64_t*)0x7fff001fec90 = v6585;

    // 0x1419d9373: mov ecx, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1419d9376: xor ecx, 0x6a4d7fff
    *(bytes<0>*)<sym> = t808;

    // 0x1419d937c: add ecx, 0x1645e80c
    *(bytes<0>*)<sym> = t809;

    // 0x1419d9382: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fed23 = t810;
    *(uint8_t*)0x7fff001fed22 = t811;
    *(uint8_t*)0x7fff001fed21 = t812;
    *(uint8_t*)0x7fff001fed20 = t813;
    *(uint32_t*)0x7fff001fed20 = v6611;

    // 0x1419d9389: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fec9f = t814;
    *(uint8_t*)0x7fff001fec9e = t815;
    *(uint8_t*)0x7fff001fec9d = t816;
    *(uint8_t*)0x7fff001fec9c = t817;
    *(uint8_t*)0x7fff001fec9b = t818;
    *(uint8_t*)0x7fff001fec9a = t819;
    *(uint8_t*)0x7fff001fec99 = t820;
    *(uint64_t*)0x7fff001fec98 = v6627;

    // 0x1419d9396: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fec47 = 0xe8;
    *(uint8_t*)0x7fff001fec46 = 0x68;
    *(uint8_t*)0x7fff001fec45 = 0xc5;
    *(uint8_t*)0x7fff001fec44 = 0x8;
    *(uint8_t*)0x7fff001fec43 = 0x5;
    *(uint8_t*)0x7fff001fec42 = 0x39;
    *(uint8_t*)0x7fff001fec41 = 0x94;
    *(uint64_t*)0x7fff001fec40 = v6644;

    // 0x1419d93bf: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x1419d93f2: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x140377d1f = t821;
    *(uint8_t*)0x140377d1e = t822;
    *(uint8_t*)0x140377d1d = t823;
    *(uint8_t*)0x140377d1c = t824;
    *(uint8_t*)0x140377d1b = t825;
    *(uint8_t*)0x140377d1a = t826;
    *(uint8_t*)0x140377d19 = t827;
    *(uint64_t*)0x140377d18 = v5688;

    // 0x1419d9412: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x1;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x1419d942a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6364;

    // 0x1419d945f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x330ce37434955f11;

    // 0x1419d9465: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x1419d9472: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6917;

    // 0x1419d9484: cmp r12, rax
    *(bytes<0>*)<sym> = t828;

    // 0x1419d9487: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fed6f = t829;
    *(uint8_t*)0x7fff001fed6f = t829;

    // 0x1419d9497: cmp r12, rcx
    *(bytes<0>*)<sym> = t830;

    // 0x1419d9531: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7125;

    // 0x1419d954f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7165;

    // 0x1419d9556: mov ecx, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1419d9559: and ecx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x1419d955b: movzx ecx, cl
    *(bytes<0>*)<sym> = t832;
    *(bytes<0>*)<sym> = t833;

    // 0x1419d955e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed0f = t834;
    *(uint8_t*)0x7fff001fed0e = t835;
    *(uint8_t*)0x7fff001fed0d = t836;
    *(uint8_t*)0x7fff001fed0c = t837;
    *(uint8_t*)0x7fff001fed0b = t838;
    *(uint8_t*)0x7fff001fed0a = t839;
    *(uint8_t*)0x7fff001fed09 = t840;
    *(uint64_t*)0x7fff001fed08 = v7196;

    // 0x1419d95a9: mov r9d, eax
    *(bytes<0>*)<sym> = t841;

    // 0x1419d95c1: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7311;

    // 0x1419d95f0: movzx ecx, r9b
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x1419d95f4: and r10d, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1419d95fa: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fecff = t845;
    *(uint8_t*)0x7fff001fecfe = t846;
    *(uint8_t*)0x7fff001fecfd = t847;
    *(uint8_t*)0x7fff001fecfc = t848;
    *(uint8_t*)0x7fff001fecfb = t849;
    *(uint8_t*)0x7fff001fecfa = t850;
    *(uint8_t*)0x7fff001fecf9 = t851;
    *(uint64_t*)0x7fff001fecf8 = v7376;

    // 0x1419d9608: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fec6f = 0x3b;
    *(uint8_t*)0x7fff001fec6e = 0x67;
    *(uint8_t*)0x7fff001fec6d = 0x33;
    *(uint8_t*)0x7fff001fec6c = 0xd3;
    *(uint8_t*)0x7fff001fec6b = 0x7c;
    *(uint8_t*)0x7fff001fec6a = 0xe3;
    *(uint8_t*)0x7fff001fec69 = 0xd;
    *(uint64_t*)0x7fff001fec68 = v7407;

    // 0x1419d9750: mov dword ptr [rcx + r11], ebx
    *(uint8_t*)0x7fff001fef8f = t680;
    *(uint8_t*)0x7fff001fef8e = t681;
    *(uint8_t*)0x7fff001fef8d = t682;
    *(uint8_t*)0x7fff001fef8c = t852;
    *(uint32_t*)0x7fff001fef8c = v5887;

    // 0x1419d9754: and r9d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x1419d9757: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fed47 = t854;
    *(uint8_t*)0x7fff001fed46 = t855;
    *(uint8_t*)0x7fff001fed45 = t856;
    *(uint8_t*)0x7fff001fed44 = t857;
    *(uint8_t*)0x7fff001fed43 = t858;
    *(uint8_t*)0x7fff001fed42 = t859;
    *(uint8_t*)0x7fff001fed41 = t860;
    *(uint64_t*)0x7fff001fed40 = v7790;

    // 0x1419d9765: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fecaf = t861;
    *(uint8_t*)0x7fff001fecae = t862;
    *(uint8_t*)0x7fff001fecad = t863;
    *(uint8_t*)0x7fff001fecac = t864;
    *(uint8_t*)0x7fff001fecab = t865;
    *(uint8_t*)0x7fff001fecaa = t866;
    *(uint8_t*)0x7fff001feca9 = t867;
    *(uint64_t*)0x7fff001feca8 = v7819;

    // 0x1419d9778: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fecbf = t868;
    *(uint8_t*)0x7fff001fecbe = t869;
    *(uint8_t*)0x7fff001fecbd = t870;
    *(uint8_t*)0x7fff001fecbc = t871;
    *(uint8_t*)0x7fff001fecbb = t872;
    *(uint8_t*)0x7fff001fecba = t873;
    *(uint8_t*)0x7fff001fecb9 = t874;
    *(uint64_t*)0x7fff001fecb8 = v7837;

    // 0x1419d97ef: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fecb7 = t875;
    *(uint8_t*)0x7fff001fecb6 = t876;
    *(uint8_t*)0x7fff001fecb5 = t877;
    *(uint8_t*)0x7fff001fecb4 = t878;
    *(uint8_t*)0x7fff001fecb3 = t879;
    *(uint8_t*)0x7fff001fecb2 = t880;
    *(uint8_t*)0x7fff001fecb1 = t881;
    *(uint64_t*)0x7fff001fecb0 = v5360;

    // 0x1419d97f6: mov ecx, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1419d9818: movzx eax, cl
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x1419d981b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed3f = t884;
    *(uint8_t*)0x7fff001fed3e = t885;
    *(uint8_t*)0x7fff001fed3d = t886;
    *(uint8_t*)0x7fff001fed3c = t887;
    *(uint8_t*)0x7fff001fed3b = t888;
    *(uint8_t*)0x7fff001fed3a = t889;
    *(uint8_t*)0x7fff001fed39 = t890;
    *(uint64_t*)0x7fff001fed38 = v8031;

    // 0x1419d9836: cmp rbx, rcx
    *(bytes<0>*)<sym> = t891;

    // 0x1419d9839: movsd xmm0, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t892;

    // 0x1419d9841: movsd xmm1, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t893;

    // 0x1419d9849: movlhps xmm0, xmm1
    *(bytes<0>*)<sym> = t894;

    // 0x1419d9856: movups xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x7fff001fefc7 = t697;
    *(uint8_t*)0x7fff001fefc6 = t698;
    *(uint8_t*)0x7fff001fefc5 = t699;
    *(uint8_t*)0x7fff001fefc4 = t700;
    *(uint8_t*)0x7fff001fefc3 = t701;
    *(uint8_t*)0x7fff001fefc2 = t702;
    *(uint8_t*)0x7fff001fefc1 = t703;
    *(uint8_t*)0x7fff001fefc0 = t895;
    *(uint8_t*)0x7fff001fefbf = t690;
    *(uint8_t*)0x7fff001fefbe = t691;
    *(uint8_t*)0x7fff001fefbd = t692;
    *(uint8_t*)0x7fff001fefbc = t693;
    *(uint8_t*)0x7fff001fefbb = t694;
    *(uint8_t*)0x7fff001fefba = t695;
    *(uint8_t*)0x7fff001fefb9 = t696;
    *(uint128_t*)0x7fff001fefb8 = v8086;

    // 0x1419d985f: movups xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x7fff001fefd7 = t697;
    *(uint8_t*)0x7fff001fefd6 = t698;
    *(uint8_t*)0x7fff001fefd5 = t699;
    *(uint8_t*)0x7fff001fefd4 = t700;
    *(uint8_t*)0x7fff001fefd3 = t701;
    *(uint8_t*)0x7fff001fefd2 = t702;
    *(uint8_t*)0x7fff001fefd1 = t703;
    *(uint8_t*)0x7fff001fefd0 = t895;
    *(uint8_t*)0x7fff001fefcf = t690;
    *(uint8_t*)0x7fff001fefce = t691;
    *(uint8_t*)0x7fff001fefcd = t692;
    *(uint8_t*)0x7fff001fefcc = t693;
    *(uint8_t*)0x7fff001fefcb = t694;
    *(uint8_t*)0x7fff001fefca = t695;
    *(uint8_t*)0x7fff001fefc9 = t696;
    *(uint128_t*)0x7fff001fefc8 = v8086;

    // 0x1419d9872: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fefdf = t896;
    *(uint8_t*)0x7fff001fefde = t897;
    *(uint8_t*)0x7fff001fefdd = t898;
    *(uint8_t*)0x7fff001fefdc = t899;
    *(uint8_t*)0x7fff001fefdb = t900;
    *(uint8_t*)0x7fff001fefda = t901;
    *(uint8_t*)0x7fff001fefd9 = t902;
    *(uint64_t*)0x7fff001fefd8 = v8133;

    // 0x1419d987a: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fef8b = t896;
    *(uint8_t*)0x7fff001fef8a = t897;
    *(uint8_t*)0x7fff001fef89 = t898;
    *(uint8_t*)0x7fff001fef88 = t899;
    *(uint8_t*)0x7fff001fef87 = t900;
    *(uint8_t*)0x7fff001fef86 = t901;
    *(uint8_t*)0x7fff001fef85 = t902;
    *(uint64_t*)0x7fff001fef84 = v8133;

    // 0x1419d9885: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8161;

    // 0x1419d98b9: mov qword ptr [r13 + r12], rcx
    *(uint8_t*)0x7fff001fef6f = t903;
    *(uint8_t*)0x7fff001fef6e = t904;
    *(uint8_t*)0x7fff001fef6d = t905;
    *(uint8_t*)0x7fff001fef6c = t906;
    *(uint8_t*)0x7fff001fef6b = t907;
    *(uint8_t*)0x7fff001fef6a = t908;
    *(uint8_t*)0x7fff001fef69 = t909;
    *(uint64_t*)0x7fff001fef68 = v8216;

    // 0x1419d98c6: mov dword ptr [rcx + r12], r13d
    *(uint8_t*)0x7fff001fef7b = t797;
    *(uint8_t*)0x7fff001fef7a = t798;
    *(uint8_t*)0x7fff001fef79 = t799;
    *(uint8_t*)0x7fff001fef78 = t800;
    *(uint32_t*)0x7fff001fef78 = v6569;

    // 0x1419d98de: cmp rbx, rax
    *(bytes<0>*)<sym> = t910;

    // 0x1419d9917: mov dword ptr [rcx + r12], r13d
    *(uint8_t*)0x7fff001fef73 = t810;
    *(uint8_t*)0x7fff001fef72 = t811;
    *(uint8_t*)0x7fff001fef71 = t812;
    *(uint32_t*)0x7fff001fef70 = v6611;

    // 0x1419d9929: mov qword ptr [r13 + r12], rcx
    *(uint8_t*)0x7fff001fef57 = t911;
    *(uint8_t*)0x7fff001fef56 = t912;
    *(uint8_t*)0x7fff001fef55 = t913;
    *(uint8_t*)0x7fff001fef54 = t914;
    *(uint8_t*)0x7fff001fef53 = t915;
    *(uint8_t*)0x7fff001fef52 = t916;
    *(uint8_t*)0x7fff001fef51 = t917;
    *(uint64_t*)0x7fff001fef50 = v8327;

    // 0x1419d9935: mov ebx, r11d
    *(bytes<0>*)<sym> = t918;

    // 0x1419d994d: cmp r8, rcx
    *(bytes<0>*)<sym> = t919;

    // 0x1419d999a: movzx ecx, bl
    *(bytes<0>*)<sym> = t920;
    *(bytes<0>*)<sym> = t921;

    // 0x1419d999d: and ecx, r11d
    *(bytes<0>*)<sym> = t922;

    // 0x1419d99a7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fed4f = t923;
    *(uint8_t*)0x7fff001fed4e = t924;
    *(uint8_t*)0x7fff001fed4d = t925;
    *(uint8_t*)0x7fff001fed4c = t926;
    *(uint8_t*)0x7fff001fed4b = t927;
    *(uint8_t*)0x7fff001fed4a = t928;
    *(uint8_t*)0x7fff001fed49 = t929;
    *(uint64_t*)0x7fff001fed48 = v8491;

    // 0x1419d99ae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed67 = t930;
    *(uint8_t*)0x7fff001fed66 = t931;
    *(uint8_t*)0x7fff001fed65 = t932;
    *(uint8_t*)0x7fff001fed64 = t933;
    *(uint8_t*)0x7fff001fed63 = t934;
    *(uint8_t*)0x7fff001fed62 = t935;
    *(uint8_t*)0x7fff001fed61 = t936;
    *(uint64_t*)0x7fff001fed60 = v8515;

    // 0x1419d9aa0: and r9d, 0x127898
    *(bytes<0>*)<sym> = t937;

    // 0x1419d9aa9: cmp rdx, r8
    *(bytes<0>*)<sym> = t938;

    // 0x1419d9aaf: or ebx, r9d
    *(bytes<0>*)<sym> = t939;

    // 0x1419d9ab2: cmp r8, rsi
    *(bytes<0>*)<sym> = t940;

    // 0x1419d9ab5: adc edi, 0
    *(bytes<0>*)<sym> = t941;

    // 0x1419d9ab8: sub edi, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x1419d9aba: add edi, 0x93c4c
    *(bytes<0>*)<sym> = t943;

    // 0x1419d9ae5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fed2f = t944;
    *(uint8_t*)0x7fff001fed2e = t945;
    *(uint8_t*)0x7fff001fed2d = t946;
    *(uint8_t*)0x7fff001fed2c = t947;
    *(uint8_t*)0x7fff001fed2b = t948;
    *(uint8_t*)0x7fff001fed2a = t949;
    *(uint8_t*)0x7fff001fed29 = t950;
    *(uint64_t*)0x7fff001fed28 = v8930;

    // 0x1419d9b2b: or ecx, r15d
    *(bytes<0>*)<sym> = t951;

    // 0x1419d9b2e: or edi, ecx
    *(bytes<0>*)<sym> = t952;

    // 0x1419d9b70: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fed8f = t953;
    *(uint8_t*)0x7fff001fed8e = t954;
    *(uint8_t*)0x7fff001fed8d = t955;
    *(uint8_t*)0x7fff001fed8c = t956;
    *(uint8_t*)0x7fff001fed8b = t957;
    *(uint8_t*)0x7fff001fed8a = t958;
    *(uint8_t*)0x7fff001fed89 = t959;
    *(uint64_t*)0x7fff001fed88 = v9079;

    // 0x1419d9b73: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fed97 = t960;
    *(uint8_t*)0x7fff001fed96 = t961;
    *(uint8_t*)0x7fff001fed95 = t962;
    *(uint8_t*)0x7fff001fed94 = t963;
    *(uint8_t*)0x7fff001fed93 = t964;
    *(uint8_t*)0x7fff001fed92 = t965;
    *(uint8_t*)0x7fff001fed91 = t966;
    *(uint64_t*)0x7fff001fed90 = v8748;

    // 0x1419d9b77: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fedbf = t967;
    *(uint8_t*)0x7fff001fedbe = t968;
    *(uint8_t*)0x7fff001fedbd = t969;
    *(uint8_t*)0x7fff001fedbc = t970;
    *(uint8_t*)0x7fff001fedbb = t971;
    *(uint8_t*)0x7fff001fedba = t972;
    *(uint8_t*)0x7fff001fedb9 = t973;
    *(uint64_t*)0x7fff001fedb8 = v8953;

    // 0x1419d9b7f: mov qword ptr [rbx + 0x50], rax
    *(uint8_t*)0x7fff001feddf = t974;
    *(uint8_t*)0x7fff001fedde = t975;
    *(uint8_t*)0x7fff001feddd = t976;
    *(uint8_t*)0x7fff001feddc = t977;
    *(uint8_t*)0x7fff001feddb = t978;
    *(uint8_t*)0x7fff001fedda = t979;
    *(uint8_t*)0x7fff001fedd9 = t980;
    *(uint64_t*)0x7fff001fedd8 = v9114;

    // 0x1419d9b83: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001fee17 = t981;
    *(uint8_t*)0x7fff001fee16 = t982;
    *(uint8_t*)0x7fff001fee15 = t983;
    *(uint8_t*)0x7fff001fee14 = t984;
    *(uint8_t*)0x7fff001fee13 = t985;
    *(uint8_t*)0x7fff001fee12 = t986;
    *(uint8_t*)0x7fff001fee11 = t987;
    *(uint64_t*)0x7fff001fee10 = v8975;

    // 0x1419d9b8a: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fee77 = t988;
    *(uint8_t*)0x7fff001fee76 = t989;
    *(uint8_t*)0x7fff001fee75 = t990;
    *(uint8_t*)0x7fff001fee74 = t991;
    *(uint8_t*)0x7fff001fee73 = t992;
    *(uint8_t*)0x7fff001fee72 = t993;
    *(uint8_t*)0x7fff001fee71 = t994;
    *(uint64_t*)0x7fff001fee70 = v9052;

    // 0x1419d9b97: movzx eax, al
    *(bytes<0>*)<sym> = t829;
    *(bytes<0>*)<sym> = t995;

    // 0x1419d9b9a: and eax, edi
    *(bytes<0>*)<sym> = t996;

    // 0x1419d9ba0: or eax, r10d
    *(bytes<0>*)<sym> = t997;

    // 0x1419d9bd5: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fee7f = t998;
    *(uint8_t*)0x7fff001fee7e = t999;
    *(uint8_t*)0x7fff001fee7d = t1000;
    *(uint8_t*)0x7fff001fee7c = t1001;
    *(uint8_t*)0x7fff001fee7b = t1002;
    *(uint8_t*)0x7fff001fee7a = t1003;
    *(uint8_t*)0x7fff001fee79 = t1004;
    *(uint64_t*)0x7fff001fee78 = v9228;

    // 0x1419d9bf7: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001feedf = t1005;
    *(uint8_t*)0x7fff001feede = t1006;
    *(uint8_t*)0x7fff001feedd = t1007;
    *(uint8_t*)0x7fff001feedc = t1008;
    *(uint8_t*)0x7fff001feedb = t1009;
    *(uint8_t*)0x7fff001feeda = t1010;
    *(uint8_t*)0x7fff001feed9 = t1011;
    *(uint64_t*)0x7fff001feed8 = v9265;

    // 0x1419d9c12: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001feee7 = t1012;
    *(uint8_t*)0x7fff001feee6 = t1013;
    *(uint8_t*)0x7fff001feee5 = t1014;
    *(uint8_t*)0x7fff001feee4 = t1015;
    *(uint8_t*)0x7fff001feee3 = t1016;
    *(uint8_t*)0x7fff001feee2 = t1017;
    *(uint8_t*)0x7fff001feee1 = t1018;
    *(uint64_t*)0x7fff001feee0 = v9300;

    // 0x1419d9c46: and eax, r12d
    *(bytes<0>*)<sym> = t1019;

    // 0x1419d9c49: movzx edx, r11b
    *(bytes<0>*)<sym> = t1020;
    *(bytes<0>*)<sym> = t1021;

    // 0x1419d9c51: and r9d, edx
    *(bytes<0>*)<sym> = t1022;

    // 0x1419d9c54: or r9d, eax
    *(bytes<0>*)<sym> = t1023;

    // 0x1419d9c68: mov qword ptr [rbx + 0x168], rcx
    *(uint8_t*)0x7fff001feef7 = t1024;
    *(uint8_t*)0x7fff001feef6 = t1025;
    *(uint8_t*)0x7fff001feef5 = t1026;
    *(uint8_t*)0x7fff001feef4 = t1027;
    *(uint8_t*)0x7fff001feef3 = t1028;
    *(uint8_t*)0x7fff001feef2 = t1029;
    *(uint8_t*)0x7fff001feef1 = t1030;
    *(uint64_t*)0x7fff001feef0 = v9407;

    // 0x1419d9c6f: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001feeef = t1031;
    *(uint8_t*)0x7fff001feeee = t1032;
    *(uint8_t*)0x7fff001feeed = t1033;
    *(uint8_t*)0x7fff001feeec = t1034;
    *(uint8_t*)0x7fff001feeeb = t1035;
    *(uint8_t*)0x7fff001feeea = t1036;
    *(uint8_t*)0x7fff001feee9 = t1037;
    *(uint64_t*)0x7fff001feee8 = v9399;

    // 0x1419d9c87: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001feeff = t1038;
    *(uint8_t*)0x7fff001feefe = t1039;
    *(uint8_t*)0x7fff001feefd = t1040;
    *(uint8_t*)0x7fff001feefc = t1041;
    *(uint8_t*)0x7fff001feefb = t1042;
    *(uint8_t*)0x7fff001feefa = t1043;
    *(uint8_t*)0x7fff001feef9 = t1044;
    *(uint64_t*)0x7fff001feef8 = v9451;

    // 0x1419d9d0a: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fef27 = t1045;
    *(uint8_t*)0x7fff001fef26 = t1046;
    *(uint8_t*)0x7fff001fef25 = t1047;
    *(uint8_t*)0x7fff001fef24 = t1048;
    *(uint8_t*)0x7fff001fef23 = t1049;
    *(uint8_t*)0x7fff001fef22 = t1050;
    *(uint8_t*)0x7fff001fef21 = t1051;
    *(uint64_t*)0x7fff001fef20 = v9596;

    // 0x1419d9d57: mov qword ptr [rbx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fef2f = t1052;
    *(uint8_t*)0x7fff001fef2e = t1053;
    *(uint8_t*)0x7fff001fef2d = t1054;
    *(uint8_t*)0x7fff001fef2c = t1055;
    *(uint8_t*)0x7fff001fef2b = t1056;
    *(uint8_t*)0x7fff001fef2a = t1057;
    *(uint8_t*)0x7fff001fef29 = t1058;
    *(uint64_t*)0x7fff001fef28 = v9667;

    // 0x1403d0d40: call 0x14038d18e
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x3d;
    *(uint8_t*)0x7fff001fed81 = 0xd;
    *(uint64_t*)0x7fff001fed80 = 0x1403d0d45;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1059;

    // 0x1403d0d4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x1;
    *(uint8_t*)0x7fff001fef43 = 0x40;
    *(uint8_t*)0x7fff001fef42 = 0x3d;
    *(uint8_t*)0x7fff001fef41 = 0xd;
    *(uint64_t*)0x7fff001fef40 = 0x1403d0d51;

    // 0x140225c6c: push r15
    *(uint8_t*)0x7fff001fef3f = t1060;
    *(uint8_t*)0x7fff001fef3e = t1061;
    *(uint8_t*)0x7fff001fef3d = t1062;
    *(uint8_t*)0x7fff001fef3c = t1063;
    *(uint8_t*)0x7fff001fef3b = t1064;
    *(uint8_t*)0x7fff001fef3a = t1065;
    *(uint8_t*)0x7fff001fef39 = t1066;
    *(uint64_t*)0x7fff001fef38 = v9914;

    // 0x140225c6e: push r14
    *(uint8_t*)0x7fff001fef37 = t1067;
    *(uint8_t*)0x7fff001fef36 = t1068;
    *(uint8_t*)0x7fff001fef35 = t1069;
    *(uint8_t*)0x7fff001fef34 = t1070;
    *(uint8_t*)0x7fff001fef33 = t1071;
    *(uint8_t*)0x7fff001fef32 = t1072;
    *(uint8_t*)0x7fff001fef31 = t1073;
    *(uint64_t*)0x7fff001fef30 = v9890;

    // 0x140225c70: push r13
    *(uint8_t*)0x7fff001fef2f = t1074;
    *(uint8_t*)0x7fff001fef2e = t1075;
    *(uint8_t*)0x7fff001fef2d = t1076;
    *(uint8_t*)0x7fff001fef2c = t1077;
    *(uint8_t*)0x7fff001fef2b = t1078;
    *(uint8_t*)0x7fff001fef2a = t1079;
    *(uint8_t*)0x7fff001fef29 = t1080;
    *(uint64_t*)0x7fff001fef28 = v9912;

    // 0x140225c72: push r12
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x60;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x4;
    *(uint64_t*)0x7fff001fef20 = v9888;

    // 0x140225c74: push rsi
    *(uint8_t*)0x7fff001fef1f = t1081;
    *(uint8_t*)0x7fff001fef1e = t1082;
    *(uint8_t*)0x7fff001fef1d = t1083;
    *(uint8_t*)0x7fff001fef1c = t1084;
    *(uint8_t*)0x7fff001fef1b = t1085;
    *(uint8_t*)0x7fff001fef1a = t1086;
    *(uint8_t*)0x7fff001fef19 = t1087;
    *(uint64_t*)0x7fff001fef18 = v9898;

    // 0x140225c75: push rdi
    *(uint8_t*)0x7fff001fef17 = t1088;
    *(uint8_t*)0x7fff001fef16 = t1089;
    *(uint8_t*)0x7fff001fef15 = t1090;
    *(uint8_t*)0x7fff001fef14 = t1091;
    *(uint8_t*)0x7fff001fef13 = t1092;
    *(uint8_t*)0x7fff001fef12 = t1093;
    *(uint8_t*)0x7fff001fef11 = t1094;
    *(uint64_t*)0x7fff001fef10 = v9930;

    // 0x140225c76: push rbp
    *(uint8_t*)0x7fff001fef0f = t1095;
    *(uint8_t*)0x7fff001fef0e = t1096;
    *(uint8_t*)0x7fff001fef0d = t1097;
    *(uint8_t*)0x7fff001fef0c = t1098;
    *(uint8_t*)0x7fff001fef0b = t1099;
    *(uint8_t*)0x7fff001fef0a = t1100;
    *(uint8_t*)0x7fff001fef09 = t1101;
    *(uint64_t*)0x7fff001fef08 = v9920;

    // 0x140225c77: push rbx
    *(uint8_t*)0x7fff001fef07 = t1102;
    *(uint8_t*)0x7fff001fef06 = t1103;
    *(uint8_t*)0x7fff001fef05 = t1104;
    *(uint8_t*)0x7fff001fef04 = t1105;
    *(uint8_t*)0x7fff001fef03 = t1106;
    *(uint8_t*)0x7fff001fef02 = t1107;
    *(uint8_t*)0x7fff001fef01 = t1108;
    *(uint64_t*)0x7fff001fef00 = v9928;

    // 0x140225ccd: imul r14d, r13d, 0x7a5a3bfa
    *(bytes<0>*)<sym> = t1109;

    // 0x140225cd4: xor r14d, 0xcd6b620a
    *(bytes<0>*)<sym> = t1110;

    // 0x140225cdb: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140225ce4: mov ebp, r9d
    *(bytes<0>*)<sym> = t1111;

    // 0x140225d6c: call rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x22;
    *(uint8_t*)0x7fff001fee81 = 0x5d;
    *(uint64_t*)0x7fff001fee80 = 0x140225d6e;

    // 0x28d12407730c676f: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1112;
    *(uint8_t*)0x28d12407730c676f = t1112;

    // 0x28d12407730c6771: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1113;
    *(uint8_t*)0x28d12407730c676f = t1113;

    // 0x28d12407730c6773: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1114;
    *(uint8_t*)0x28d12407730c676f = t1114;

    // 0x28d12407730c6775: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1115;
    *(uint8_t*)0x28d12407730c676f = t1115;

    // 0x28d12407730c6777: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1116;
    *(uint8_t*)0x28d12407730c676f = t1116;

    // 0x28d12407730c6779: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1117;
    *(uint8_t*)0x28d12407730c676f = t1117;

    // 0x28d12407730c677b: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1118;
    *(uint8_t*)0x28d12407730c676f = t1118;

    // 0x28d12407730c677d: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1119;
    *(uint8_t*)0x28d12407730c676f = t1119;

    // 0x28d12407730c677f: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1120;
    *(uint8_t*)0x28d12407730c676f = t1120;

    // 0x28d12407730c6781: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1121;
    *(uint8_t*)0x28d12407730c676f = t1121;

    // 0x28d12407730c6783: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1122;
    *(uint8_t*)0x28d12407730c676f = t1122;

    // 0x28d12407730c6785: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1123;
    *(uint8_t*)0x28d12407730c676f = t1123;

    // 0x28d12407730c6787: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1124;
    *(uint8_t*)0x28d12407730c676f = t1124;

    // 0x28d12407730c6789: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1125;
    *(uint8_t*)0x28d12407730c676f = t1125;

    // 0x28d12407730c678b: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1126;
    *(uint8_t*)0x28d12407730c676f = t1126;

    // 0x28d12407730c678d: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1127;
    *(uint8_t*)0x28d12407730c676f = t1127;

    // 0x28d12407730c678f: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1128;
    *(uint8_t*)0x28d12407730c676f = t1128;

    // 0x28d12407730c6791: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1129;
    *(uint8_t*)0x28d12407730c676f = t1129;

    // 0x28d12407730c6793: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1130;
    *(uint8_t*)0x28d12407730c676f = t1130;

    // 0x28d12407730c6795: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1131;
    *(uint8_t*)0x28d12407730c676f = t1131;

    // 0x28d12407730c6797: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1132;
    *(uint8_t*)0x28d12407730c676f = t1132;

    // 0x28d12407730c6799: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1133;
    *(uint8_t*)0x28d12407730c676f = t1133;

    // 0x28d12407730c679b: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1134;
    *(uint8_t*)0x28d12407730c676f = t1134;

    // 0x28d12407730c679d: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1135;
    *(uint8_t*)0x28d12407730c676f = t1135;

    // 0x28d12407730c679f: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1136;
    *(uint8_t*)0x28d12407730c676f = t1136;

    // 0x28d12407730c67a1: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1137;
    *(uint8_t*)0x28d12407730c676f = t1137;

    // 0x28d12407730c67a3: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1138;
    *(uint8_t*)0x28d12407730c676f = t1138;

    // 0x28d12407730c67a5: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1139;
    *(uint8_t*)0x28d12407730c676f = t1139;

    // 0x28d12407730c67a7: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1140;
    *(uint8_t*)0x28d12407730c676f = t1140;

    // 0x28d12407730c67a9: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1141;
    *(uint8_t*)0x28d12407730c676f = t1141;

    // 0x28d12407730c67ab: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1142;
    *(uint8_t*)0x28d12407730c676f = t1142;

    // 0x28d12407730c67ad: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1143;
    *(uint8_t*)0x28d12407730c676f = t1143;

    // 0x28d12407730c67af: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1144;
    *(uint8_t*)0x28d12407730c676f = t1144;

    // 0x28d12407730c67b1: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1145;
    *(uint8_t*)0x28d12407730c676f = t1145;

    // 0x28d12407730c67b3: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1146;
    *(uint8_t*)0x28d12407730c676f = t1146;

    // 0x28d12407730c67b5: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1147;
    *(uint8_t*)0x28d12407730c676f = t1147;

    // 0x28d12407730c67b7: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1148;
    *(uint8_t*)0x28d12407730c676f = t1148;

    // 0x28d12407730c67b9: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1149;
    *(uint8_t*)0x28d12407730c676f = t1149;

    // 0x28d12407730c67bb: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1150;
    *(uint8_t*)0x28d12407730c676f = t1150;

    // 0x28d12407730c67bd: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1151;
    *(uint8_t*)0x28d12407730c676f = t1151;

    // 0x28d12407730c67bf: add byte ptr [rax], al
    *(uint8_t*)0x28d12407730c676f = t1152;
    *(uint8_t*)0x28d12407730c676f = t1152;
```
