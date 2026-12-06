# Devirtualized pseudocode — chain bdll_18039335e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039335e` |
| seed | `0xeb2119089b3d022b` |
| insns_emulated | `4646` |
| expected_insns | `1608` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b250e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1539 |
| raw mem_writes | 7431 |
| stmts after lifting | 3186 |
| constant-only writes before fold | 1278 |
| constant-only writes after fold  | 1278 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.83 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b2510
```

## CSE common sub-expressions

```
    t1 = (v2796 * v2792)
    t2 = (v2802 * v2792)
    t3 = (v2804 + v2808)
    t4 = concat(extract<63:8>(v2247), 0x0)
    t5 = (v2980 & v2976)
    t6 = (v2798 + 0x8)
    t7 = (v2989 & v2976)
    t8 = (v3004 >> 0x22)
    t9 = zext<?>(v3021)
   t10 = zext<?>(v3024)
   t11 = (v3025 << 0x22)
   t12 = (v3033 | v2997)
   t13 = (v3058 - v3040)
   t14 = (0x10 + v2978)
   t15 = (v3083 & v2976)
   t16 = zext<?>(v3122)
   t17 = zext<?>(v3125)
   t18 = (v3126 << 0x22)
   t19 = (v3134 | v3096)
   t20 = (v3159 - v3141)
   t21 = (0x18 + v2978)
   t22 = (v3184 & v2976)
   t23 = zext<?>(v3201)
   t24 = zext<?>(v3204)
   t25 = (v3205 << 0x22)
   t26 = (v3213 | v3186)
   t27 = (v2808 - v3220)
   t28 = (v4127 * v4112)
   t29 = (v4135 ^ v4133)
   t30 = (v4139 * v4133)
   t31 = (v4150 >> 0x3c)
   t32 = (v4159 >> 0x20)
   t33 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t34 = (v4168 ^ v4146)
   t35 = (v4183 * v4133)
   t36 = (v4196 ^ v4194)
   t37 = (v4198 * v4194)
   t38 = (v4209 >> 0x3c)
   t39 = (v4218 >> 0x20)
   t40 = (v4220 >> (zext<64>(extract<7:0>(v4211)) & 0x3f))
   t41 = (v4227 ^ v4205)
   t42 = (v4234 * v4194)
   t43 = (v4241 ^ v4190)
   t44 = (v4297 ^ v4290)
   t45 = concat(0x0, ((v4311 == 0) ? 0x1 : 0x0))
   t46 = (v4330 ^ v4326)
   t47 = (v4332 * v4326)
   t48 = (v4343 >> 0x3c)
   t49 = (v4352 >> 0x20)
   t50 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t51 = (v4361 ^ v4339)
   t52 = (v4368 * v4326)
   t53 = (v4375 ^ v4190)
   t54 = (v4386 ^ v4379)
   t55 = concat(0x0, ((v4400 == 0) ? 0x1 : 0x0))
   t56 = (v4417 ^ v4415)
   t57 = (v4430 * v4415)
   t58 = (v4441 >> 0x3c)
   t59 = (v4450 >> 0x20)
   t60 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
   t61 = (v4459 ^ v4437)
   t62 = (v4466 * v4415)
   t63 = (v4473 ^ v4190)
   t64 = (v4484 ^ v4477)
   t65 = concat(0x0, ((v4498 == 0) ? 0x1 : 0x0))
   t66 = (v4395 | v4306)
   t67 = (v4513 | v4493)
   t68 = concat(0x0, ((v4532 == 1) ? 0x1 : 0x0))
   t69 = (v4540 ^ v4538)
   t70 = (v4542 * v4538)
   t71 = (v4553 >> 0x3c)
   t72 = (v4562 >> 0x20)
   t73 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t74 = (v4571 ^ v4549)
   t75 = (v4596 * v4538)
   t76 = (v4603 ^ v4190)
   t77 = (v4665 + v4657)
   t78 = concat(extract<63:8>(v4549), 0x0)
   t79 = zext<?>(v4681)
   t80 = concat(extract<63:8>(v4682), 0x0)
   t81 = (v5495 * v5072)
   t82 = (v5502 >> 0x21)
   t83 = -(v5072)
   t84 = (v5615 & v5613)
   t85 = (v5544 & v5624)
   t86 = (v5525 & v5624)
   t87 = (v5546 >> 0x22)
   t88 = zext<?>(v5662)
   t89 = (v5527 & v5624)
   t90 = (v5686 << 0x22)
   t91 = (v5696 | v5671)
   t92 = (v5710 & v5613)
   t93 = (v5719 * v5617)
   t94 = (v5725 >> 0x17)
   t95 = (v5738 & v5613)
   t96 = (v5752 * v5745)
   t97 = (v5769 << 0x17)
   t98 = (v5703 >> 0x17)
   t99 = (v5778 & v5613)
  t100 = (v5792 * v5617)
  t101 = (v5798 << 0x17)
  t102 = (v5800 + v5721)
  t103 = (v5807 + v5771)
  t104 = zext<?>(v5827)
  t105 = (v5815 & v5835)
  t106 = (v5844 & v5835)
  t107 = (v5853 & v5855)
  t108 = (v5785 * v5745)
  t109 = (v5139 >> 0x2e)
  t110 = (v5712 * v5879)
  t111 = zext<?>(v5901)
  t112 = (v5902 * v5617)
  t113 = (v5754 >> 0x17)
  t114 = (v5794 >> 0x17)
  t115 = concat(0x0, (((~(v5936) & ~(v5940)) == 1) ? 0x1 : 0x0))
  t116 = (v5909 + v5897)
  t117 = (v5944 + v5875)
  t118 = (v5952 + v5913)
  t119 = (v5960 + v5920)
  t120 = ((v5968 + v5942) + zext<?>(v5978))
  t121 = zext<?>(v5992)
  t122 = zext<?>(v5995)
  t123 = concat(extract<63:8>(v5996), (extract<7:0>(v5995) & 0xf))
  t124 = (v6033 << 0x2e)
  t125 = (v6035 | v5846)
  t126 = (v6042 >> 0x8)
  t127 = zext<?>(v6056)
  t128 = (v6049 >> (zext<64>((extract<7:0>(v5995) & 0xf)) & 0x3f))
  t129 = (v6059 + v5817)
  t130 = (v5817 & v6059)
  t131 = (v6068 + v6068)
  t132 = (v6066 - v6075)
  t133 = (v5846 >> 0x21)
  t134 = zext<?>(v6102)
  t135 = zext<?>(v6105)
  t136 = zext<?>(v6113)
  t137 = (v6059 >> 0x21)
  t138 = zext<?>(v6130)
  t139 = (v6093 >> 0x22)
  t140 = zext<?>(v6145)
  t141 = zext<?>(v6153)
  t142 = (v6083 & v6161)
  t143 = (v6121 >> 0x22)
  t144 = zext<?>(v6185)
  t145 = (v6085 & v6161)
  t146 = zext<?>(v6209)
  t147 = (v6210 << 0x22)
  t148 = (v6220 | v6194)
  t149 = (v6234 & v6236)
  t150 = (v6245 * v5617)
  t151 = (v6227 >> 0x17)
  t152 = (v6251 & v6236)
  t153 = (v6265 * v5617)
  t154 = (v6282 << 0x17)
  t155 = (v6291 * v6293)
  t156 = (v6299 << 0x17)
  t157 = (v6301 + v6247)
  t158 = (v6308 + v6284)
  t159 = zext<?>(v6328)
  t160 = (v6316 & v6336)
  t161 = (v6318 & v6336)
  t162 = zext<?>(v6352)
  t163 = zext<?>(v6357)
  t164 = zext<?>(v6362)
  t165 = zext<?>(v6370)
  t166 = (v6267 >> 0x17)
  t167 = (v6295 >> 0x17)
  t168 = concat(0x0, (((~(v6398) & ~(v6402)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6406)
  t170 = zext<?>(v6415)
  t171 = zext<?>(v6424)
  t172 = zext<?>(v6433)
  t173 = zext<?>(v6450)
  t174 = (v6451 << 0x2e)
  t175 = (v6459 | v6345)
  t176 = (v6473 * v6466)
  t177 = (v6475 + v5594)
  t178 = (v6513 * v6515)
  t179 = (v6611 * v6466)
  t180 = (v6617 * v6466)
  t181 = (v6619 + v5074)
  t182 = (v6709 + v6613)
  t183 = (v6515 ^ v6751)
  t184 = (v6771 - v6753)
  t185 = (v6743 ^ v6751)
  t186 = (v6805 - v6812)
  t187 = (v6838 - v6812)
  t188 = (v6919 - v6921)
  t189 = (v6917 + 0x20)
  t190 = (v6937 & v6945)
  t191 = zext<?>(v6964)
  t192 = (v6965 << 0x22)
  t193 = (v6973 | v6947)
  t194 = (v6987 * v6980)
  t195 = (v6989 - v6993)
  t196 = (v7046 - v6993)
  t197 = (v7034 ^ v6751)
  t198 = (v7072 - v6993)
  t199 = (v7354 * v7356)
  t200 = (v7376 * v7356)
  t201 = (v7382 << 0x17)
  t202 = (v7391 * v7393)
  t203 = (v7399 << 0x17)
  t204 = (v7401 + v7358)
  t205 = (v7408 + v7384)
  t206 = (v7416 & v7435)
  t207 = (v7444 & v7435)
  t208 = (v7453 & v7309)
  t209 = (v7369 * v7393)
  t210 = (v7347 * v5879)
  t211 = (v7470 * v7356)
  t212 = (v7395 >> 0x17)
  t213 = (v7378 >> 0x17)
  t214 = concat(0x0, (((~(v7504) & ~(v7508)) == 1) ? 0x1 : 0x0))
  t215 = (v7477 + v7466)
  t216 = (v7512 + v7462)
  t217 = (v7520 + v7481)
  t218 = (v7528 + v7488)
  t219 = ((v7536 + v7510) + zext<?>(v7546))
  t220 = zext<?>(v7560)
  t221 = zext<?>(v7563)
  t222 = concat(extract<63:8>(v7564), (extract<7:0>(v7563) & 0xf))
  t223 = zext<?>(v7578)
  t224 = concat(extract<63:8>(v7579), (extract<7:0>((0xffffffffffffffff + v7571)) & 0x1f))
  t225 = concat(extract<63:8>(v7488), ((v7594 == 0) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v7488), (((v7594 == 0) ? 0x1 : 0x0) - zext<?>(v7600)))
  t227 = concat(extract<63:8>(v7488), ((((v7594 == 0) ? 0x1 : 0x0) - zext<?>(v7600)) << 0x5))
  t228 = concat(extract<63:8>(v7488), (((((v7594 == 0) ? 0x1 : 0x0) - zext<?>(v7600)) << 0x5) | (extract<7:0>(v7563) & 0xf)))
  t229 = (v7628 << 0x2e)
  t230 = (v7630 | v7446)
  t231 = concat(extract<63:8>(v7579), 0x88)
  t232 = (v7637 >> 0x8)
  t233 = zext<?>(v7653)
  t234 = (v7646 >> (zext<64>((((((v7594 == 0) ? 0x1 : 0x0) - zext<?>(v7600)) << 0x5) | (extract<7:0>(v7563) & 0xf))) & 0x3f))
  t235 = (v7656 + v7418)
  t236 = (v7418 & v7656)
  t237 = (v7671 + v7671)
  t238 = (v7669 - v7678)
  t239 = (v7446 >> 0x21)
  t240 = zext<?>(v7705)
  t241 = zext<?>(v7708)
  t242 = zext<?>(v7716)
  t243 = (v7656 >> 0x21)
  t244 = zext<?>(v7733)
  t245 = (v7696 >> 0x22)
  t246 = zext<?>(v7748)
  t247 = zext<?>(v7756)
  t248 = (v7686 & v7764)
  t249 = (v7724 >> 0x22)
  t250 = zext<?>(v7788)
  t251 = (v7688 & v7764)
  t252 = zext<?>(v7812)
  t253 = (v7813 << 0x22)
  t254 = (v7823 | v7797)
  t255 = (v7837 & v7839)
  t256 = (v7848 * v7356)
  t257 = (v7830 >> 0x17)
  t258 = (v7854 & v7839)
  t259 = (v7868 * v7356)
  t260 = (v7876 << 0x17)
  t261 = (v7885 * v7887)
  t262 = (v7893 << 0x17)
  t263 = (v7895 + v7850)
  t264 = (v7902 + v7878)
  t265 = zext<?>(v7922)
  t266 = zext<?>(v7930)
  t267 = zext<?>(v7938)
  t268 = zext<?>(v7945)
  t269 = zext<?>(v7950)
  t270 = zext<?>(v7959)
  t271 = zext<?>(v7964)
  t272 = (v7889 >> 0x17)
  t273 = zext<?>(v7980)
  t274 = (v7870 >> 0x17)
  t275 = zext<?>(v7996)
  t276 = (v7910 & v8005)
  t277 = (v7912 & v8005)
  t278 = concat(0x0, (((~(v8030) & ~(v8034)) == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v8046)
  t280 = (v8047 << 0x2e)
  t281 = (v8055 | v8014)
  t282 = (v8078 * v8069)
  t283 = (v8115 * v8084)
  t284 = (v8117 + v8130)
  t285 = (v8107 - v8130)
  t286 = (v8105 - v8130)
  t287 = (v8207 * v8209)
  t288 = (v8221 * v8219)
  t289 = (v8223 + v8211)
  t290 = (v8215 * v8205)
  t291 = (v8239 * v8209)
  t292 = (v8209 * v8219)
  t293 = (v8241 + v8235)
  t294 = (v8245 + v8235)
  t295 = (v8310 >> 0x21)
  t296 = -(v8370)
  t297 = (v8329 & v8417)
  t298 = (v8350 >> 0x22)
  t299 = zext<?>(v8455)
  t300 = (v8331 & v8417)
  t301 = (v8479 << 0x22)
  t302 = (v8489 | v8464)
  t303 = zext<?>(v8505)
  t304 = (v8513 & v8515)
  t305 = zext<?>(v8524)
  t306 = (v8525 * v8532)
  t307 = (v8517 * v7943)
  t308 = (v8542 + v8534)
  t309 = (v8496 >> 0x17)
  t310 = (v8554 & v8515)
  t311 = (v8561 * v7887)
  t312 = (v8546 + v8570)
  t313 = (v8540 * v7887)
  t314 = (v8582 >> 0x17)
  t315 = (v8588 + v8574)
  t316 = (v8568 * v8532)
  t317 = (v8603 >> 0x17)
  t318 = (v8609 + v8595)
  t319 = (v8538 * v8532)
  t320 = (v8607 << 0x17)
  t321 = (v8628 + v8624)
  t322 = (v8586 << 0x17)
  t323 = (v8643 + v8635)
  t324 = (v8658 & v8660)
  t325 = (v8669 & v8660)
  t326 = (v8678 & v8417)
  t327 = concat(0x0, (((~(v8696) & ~(v8700)) == 1) ? 0x1 : 0x0))
  t328 = ((v8717 + v8616) + zext<?>(v8734))
  t329 = zext<?>(v8763)
  t330 = zext<?>(v8766)
  t331 = concat(extract<63:8>(v8767), (extract<7:0>(v8766) & 0xf))
  t332 = zext<?>(v8781)
  t333 = concat(extract<63:8>(v8782), (extract<7:0>((0xffffffffffffffff + v8774)) & 0x1f))
  t334 = concat(extract<63:8>(v8616), ((v8797 == 0) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v8616), (((v8797 == 0) ? 0x1 : 0x0) - zext<?>(v8803)))
  t336 = concat(extract<63:8>(v8616), ((((v8797 == 0) ? 0x1 : 0x0) - zext<?>(v8803)) << 0x5))
  t337 = concat(extract<63:8>(v8616), (((((v8797 == 0) ? 0x1 : 0x0) - zext<?>(v8803)) << 0x5) | (extract<7:0>(v8766) & 0xf)))
  t338 = (v8831 << 0x2e)
  t339 = (v8833 | v8671)
  t340 = concat(extract<63:8>(v8767), 0x88)
  t341 = (v8840 >> 0x8)
  t342 = zext<?>(v8856)
  t343 = (v8849 >> (zext<64>((((((v8797 == 0) ? 0x1 : 0x0) - zext<?>(v8803)) << 0x5) | (extract<7:0>(v8766) & 0xf))) & 0x3f))
  t344 = (v8859 + v8650)
  t345 = (v8650 & v8859)
  t346 = (v8881 + v8881)
  t347 = (v8879 - v8888)
  t348 = (v8671 >> 0x21)
  t349 = zext<?>(v8915)
  t350 = zext<?>(v8918)
  t351 = zext<?>(v8926)
  t352 = (v8859 >> 0x21)
  t353 = zext<?>(v8943)
  t354 = (v8906 >> 0x22)
  t355 = zext<?>(v8958)
  t356 = zext<?>(v8966)
  t357 = (v8896 & v8417)
  t358 = (v8934 >> 0x22)
  t359 = zext<?>(v8996)
  t360 = (v8898 & v8417)
  t361 = zext<?>(v9020)
  t362 = (v9021 << 0x22)
  t363 = (v9031 | v9005)
  t364 = (v9045 & v9047)
  t365 = (v9056 * v8532)
  t366 = (v9038 >> 0x17)
  t367 = (v9064 & v9047)
  t368 = (v9078 * v8532)
  t369 = (v9084 << 0x17)
  t370 = (v9093 * v9095)
  t371 = (v9101 << 0x17)
  t372 = (v9103 + v9060)
  t373 = (v9110 + v9086)
  t374 = zext<?>(v9130)
  t375 = zext<?>(v9138)
  t376 = zext<?>(v9146)
  t377 = zext<?>(v9153)
  t378 = zext<?>(v9158)
  t379 = zext<?>(v9167)
  t380 = zext<?>(v9172)
  t381 = (v9097 >> 0x17)
  t382 = zext<?>(v9188)
  t383 = (v9080 >> 0x17)
  t384 = zext<?>(v9204)
  t385 = (v9118 & v9213)
  t386 = (v9120 & v9213)
  t387 = concat(0x0, (((~(v9238) & ~(v9242)) == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v9254)
  t389 = (v9255 << 0x2e)
  t390 = (v9263 | v9222)
  t391 = (v9288 * v9270)
  t392 = (v9290 + v8398)
  t393 = (v8370 * v9302)
  t394 = (v9370 * v9372)
  t395 = (v9374 >> 0x21)
  t396 = -(v9372)
  t397 = (v9399 & v9492)
  t398 = (v9420 >> 0x22)
  t399 = zext<?>(v9530)
  t400 = (v9401 & v9492)
  t401 = (v9554 << 0x22)
  t402 = (v9579 | v9539)
  t403 = (v9593 & v9595)
  t404 = (v9604 * v9151)
  t405 = (v9586 >> 0x17)
  t406 = (v9610 & v9595)
  t407 = (v9624 * v9151)
  t408 = (v9630 << 0x17)
  t409 = (v9639 * v9095)
  t410 = (v9647 << 0x17)
  t411 = (v9649 + v9606)
  t412 = (v9656 + v9632)
  t413 = zext<?>(v9676)
  t414 = zext<?>(v9684)
  t415 = (v9685 * v9151)
  t416 = (v9597 * v5879)
  t417 = (v9696 + v9692)
  t418 = (v9617 * v9641)
  t419 = (v9700 + v9708)
  t420 = (v9626 >> 0x17)
  t421 = (v9720 + v9712)
  t422 = (v9643 >> 0x17)
  t423 = (v9735 + v9727)
  t424 = (v9664 & v9750)
  t425 = (v9759 & v9750)
  t426 = concat(0x0, (((~(v9777) & ~(v9781)) == 1) ? 0x1 : 0x0))
  t427 = ((v9783 + v9742) + zext<?>(v9787))
  t428 = zext<?>(v9801)
  t429 = zext<?>(v9804)
  t430 = concat(extract<63:8>(v9805), (extract<7:0>(v9804) & 0xf))
  t431 = (v9819 << 0x2e)
  t432 = (v9821 | v9761)
  t433 = concat(extract<63:8>(v9708), 0x88)
  t434 = (v9828 >> 0x8)
  t435 = zext<?>(v9844)
  t436 = (v9837 >> (zext<64>((extract<7:0>(v9804) & 0xf)) & 0x3f))
  t437 = (v9666 + v9847)
  t438 = (v9666 & v9847)
  t439 = (v9869 + v9869)
  t440 = (v9867 - v9876)
  t441 = (v9761 >> 0x21)
  t442 = zext<?>(v9903)
  t443 = zext<?>(v9906)
  t444 = zext<?>(v9914)
  t445 = (v9847 >> 0x21)
  t446 = zext<?>(v9933)
  t447 = (v9894 >> 0x22)
  t448 = zext<?>(v9948)
  t449 = zext<?>(v9956)
  t450 = (v9922 & v9964)
  t451 = (v9884 & v9964)
  t452 = (v9924 >> 0x22)
  t453 = zext<?>(v9995)
  t454 = (v9886 & v9964)
  t455 = zext<?>(v10019)
  t456 = zext<?>(v10030)
  t457 = (v10020 << 0x22)
  t458 = (v10038 | v10004)
  t459 = (v10052 & v10054)
  t460 = (v10045 >> 0x17)
  t461 = (v10063 & v10054)
  t462 = (v10077 * v9151)
  t463 = zext<?>(v10083)
  t464 = zext<?>(v10091)
  t465 = (v9151 * v10070)
  t466 = zext<?>(v10104)
  t467 = (v10102 * v10056)
  t468 = (v10113 << 0x17)
  t469 = (v10122 << 0x17)
  t470 = (v10124 + v10079)
  t471 = (v10131 + v10115)
  t472 = (v10139 & v10149)
  t473 = (v10141 & v10149)
  t474 = zext<?>(v10165)
  t475 = zext<?>(v10170)
  t476 = zext<?>(v10179)
  t477 = (v10109 >> 0x17)
  t478 = zext<?>(v10195)
  t479 = (v10098 >> 0x17)
  t480 = zext<?>(v10211)
  t481 = concat(0x0, (((~(v10229) & ~(v10233)) == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v10258)
  t483 = (v10259 << 0x2e)
  t484 = (v10280 | v10158)
  t485 = (v10294 * v10287)
  t486 = (v10296 + v9473)
  t487 = (v10308 * v10310)
  t488 = (v10415 * v8069)
  t489 = (v10417 + v10423)
  t490 = (v10532 - v10530)
  t491 = (v10574 | v4313)
  t492 = (v10587 | v10576)
  t493 = (v10594 | v4402)
  t494 = (v10608 * v10601)
  t495 = (v10614 + v10610)
  t496 = (v10616 * v5167)
  t497 = (v10785 * v10287)
  t498 = (v10791 * v10287)
  t499 = (v10793 + v5180)
  t500 = (v10807 + v10787)
  t501 = (v10830 * v10832)
  t502 = (v10838 * v10832)
  t503 = (v10852 + v10834)
  t504 = (v10875 + v4607)
  t505 = (v10877 + v10911)
  t506 = (v11376 * v11374)
  t507 = (v11382 >> 0x20)
  t508 = (v11391 >> 0x3c)
  t509 = (v11384 >> (zext<64>(extract<7:0>(v11393)) & 0x3f))
  t510 = (v11400 ^ v11378)
  t511 = (v11409 * v11374)
  t512 = (v11416 ^ v11372)
  t513 = (v11427 * v11420)
  t514 = -(v11429)
  t515 = (v11445 * v11420)
  t516 = -(v11447)
  t517 = (v11463 * v11420)
  t518 = -(v11465)
  t519 = (v11481 * v11420)
  t520 = (v11487 ^ v11372)
  t521 = (v11489 ^ v11483)
  t522 = (v11503 * v11420)
  t523 = (v11509 - v11505)
  t524 = extract<63:56>(v2059)
  t525 = extract<55:48>(v2059)
  t526 = extract<47:40>(v2059)
  t527 = extract<39:32>(v2059)
  t528 = extract<31:24>(v2059)
  t529 = extract<23:16>(v2059)
  t530 = extract<15:8>(v2059)
  t531 = extract<63:56>(v2050)
  t532 = extract<55:48>(v2050)
  t533 = extract<47:40>(v2050)
  t534 = extract<39:32>(v2050)
  t535 = extract<31:24>(v2050)
  t536 = extract<23:16>(v2050)
  t537 = extract<15:8>(v2050)
  t538 = extract<63:56>(v2056)
  t539 = extract<55:48>(v2056)
  t540 = extract<47:40>(v2056)
  t541 = extract<39:32>(v2056)
  t542 = extract<31:24>(v2056)
  t543 = extract<23:16>(v2056)
  t544 = extract<15:8>(v2056)
  t545 = extract<63:56>(v2048)
  t546 = extract<55:48>(v2048)
  t547 = extract<47:40>(v2048)
  t548 = extract<39:32>(v2048)
  t549 = extract<31:24>(v2048)
  t550 = extract<23:16>(v2048)
  t551 = extract<15:8>(v2048)
  t552 = extract<63:56>(v2049)
  t553 = extract<55:48>(v2049)
  t554 = extract<47:40>(v2049)
  t555 = extract<39:32>(v2049)
  t556 = extract<31:24>(v2049)
  t557 = extract<23:16>(v2049)
  t558 = extract<15:8>(v2049)
  t559 = extract<63:56>(v2055)
  t560 = extract<55:48>(v2055)
  t561 = extract<47:40>(v2055)
  t562 = extract<39:32>(v2055)
  t563 = extract<31:24>(v2055)
  t564 = extract<23:16>(v2055)
  t565 = extract<15:8>(v2055)
  t566 = extract<63:56>(v2054)
  t567 = extract<55:48>(v2054)
  t568 = extract<47:40>(v2054)
  t569 = extract<39:32>(v2054)
  t570 = extract<31:24>(v2054)
  t571 = extract<23:16>(v2054)
  t572 = extract<15:8>(v2054)
  t573 = extract<63:56>(v2051)
  t574 = extract<55:48>(v2051)
  t575 = extract<47:40>(v2051)
  t576 = extract<39:32>(v2051)
  t577 = extract<31:24>(v2051)
  t578 = extract<23:16>(v2051)
  t579 = extract<15:8>(v2051)
  t580 = extract<63:56>(v2247)
  t581 = extract<55:48>(v2247)
  t582 = extract<47:40>(v2247)
  t583 = extract<39:32>(v2247)
  t584 = extract<31:24>(v2247)
  t585 = extract<23:16>(v2247)
  t586 = extract<15:8>(v2247)
  t587 = extract<63:56>(v2058)
  t588 = extract<55:48>(v2058)
  t589 = extract<47:40>(v2058)
  t590 = extract<39:32>(v2058)
  t591 = extract<31:24>(v2058)
  t592 = extract<23:16>(v2058)
  t593 = extract<15:8>(v2058)
  t594 = extract<63:56>(v2053)
  t595 = extract<55:48>(v2053)
  t596 = extract<47:40>(v2053)
  t597 = extract<39:32>(v2053)
  t598 = extract<31:24>(v2053)
  t599 = extract<23:16>(v2053)
  t600 = extract<15:8>(v2053)
  t601 = extract<63:56>(v2057)
  t602 = extract<55:48>(v2057)
  t603 = extract<47:40>(v2057)
  t604 = extract<39:32>(v2057)
  t605 = extract<31:24>(v2057)
  t606 = extract<23:16>(v2057)
  t607 = extract<15:8>(v2057)
  t608 = extract<63:56>(v2961)
  t609 = extract<55:48>(v2961)
  t610 = extract<47:40>(v2961)
  t611 = extract<39:32>(v2961)
  t612 = extract<31:24>(v2961)
  t613 = extract<23:16>(v2961)
  t614 = extract<15:8>(v2961)
  t615 = (v2997 - v2982)
  t616 = extract<31:0>(v3006)
  t617 = (v3021 + zext<?>(v3015))
  t618 = extract<63:56>(v3040)
  t619 = extract<55:48>(v3040)
  t620 = extract<47:40>(v3040)
  t621 = extract<39:32>(v3040)
  t622 = extract<31:24>(v3040)
  t623 = extract<23:16>(v3040)
  t624 = extract<15:8>(v3040)
  t625 = extract<63:56>(v3068)
  t626 = extract<55:48>(v3068)
  t627 = extract<47:40>(v3068)
  t628 = extract<39:32>(v3068)
  t629 = extract<31:24>(v3068)
  t630 = extract<23:16>(v3068)
  t631 = extract<15:8>(v3068)
  t632 = extract<63:56>(v2978)
  t633 = extract<55:48>(v2978)
  t634 = extract<47:40>(v2978)
  t635 = extract<39:32>(v2978)
  t636 = extract<31:24>(v2978)
  t637 = extract<23:16>(v2978)
  t638 = extract<15:8>(v2978)
  t639 = (v3096 - 0x10)
  t640 = extract<63:56>(v3006)
  t641 = extract<55:48>(v3006)
  t642 = extract<47:40>(v3006)
  t643 = extract<39:32>(v3006)
  t644 = extract<31:24>(v3006)
  t645 = extract<23:16>(v3006)
  t646 = extract<15:8>(v3006)
  t647 = (v3122 + zext<?>(v3105))
  t648 = extract<63:56>(v3141)
  t649 = extract<55:48>(v3141)
  t650 = extract<47:40>(v3141)
  t651 = extract<39:32>(v3141)
  t652 = extract<31:24>(v3141)
  t653 = extract<23:16>(v3141)
  t654 = extract<15:8>(v3141)
  t655 = extract<63:56>(v3169)
  t656 = extract<55:48>(v3169)
  t657 = extract<47:40>(v3169)
  t658 = extract<39:32>(v3169)
  t659 = extract<31:24>(v3169)
  t660 = extract<23:16>(v3169)
  t661 = extract<15:8>(v3169)
  t662 = (v3186 - 0x18)
  t663 = (v3201 + zext<?>(v3195))
  t664 = extract<63:56>(v3220)
  t665 = extract<55:48>(v3220)
  t666 = extract<47:40>(v3220)
  t667 = extract<39:32>(v3220)
  t668 = extract<31:24>(v3220)
  t669 = extract<23:16>(v3220)
  t670 = extract<15:8>(v3220)
  t671 = extract<63:56>(v3246)
  t672 = extract<55:48>(v3246)
  t673 = extract<47:40>(v3246)
  t674 = extract<39:32>(v3246)
  t675 = extract<31:24>(v3246)
  t676 = extract<23:16>(v3246)
  t677 = extract<15:8>(v3246)
  t678 = extract<63:56>(v4112)
  t679 = extract<55:48>(v4112)
  t680 = extract<47:40>(v4112)
  t681 = extract<39:32>(v4112)
  t682 = extract<31:24>(v4112)
  t683 = extract<23:16>(v4112)
  t684 = extract<15:8>(v4112)
  t685 = extract<63:56>(v4328)
  t686 = extract<55:48>(v4328)
  t687 = extract<47:40>(v4328)
  t688 = extract<39:32>(v4328)
  t689 = extract<31:24>(v4328)
  t690 = extract<23:16>(v4328)
  t691 = extract<15:8>(v4328)
  t692 = extract<63:56>(v4607)
  t693 = extract<55:48>(v4607)
  t694 = extract<47:40>(v4607)
  t695 = extract<39:32>(v4607)
  t696 = extract<31:24>(v4607)
  t697 = extract<23:16>(v4607)
  t698 = extract<15:8>(v4607)
  t699 = extract<31:0>(v4679)
  t700 = extract<63:56>(v5074)
  t701 = extract<55:48>(v5074)
  t702 = extract<47:40>(v5074)
  t703 = extract<39:32>(v5074)
  t704 = extract<31:24>(v5074)
  t705 = extract<23:16>(v5074)
  t706 = extract<15:8>(v5074)
  t707 = extract<63:56>(v5087)
  t708 = extract<55:48>(v5087)
  t709 = extract<47:40>(v5087)
  t710 = extract<39:32>(v5087)
  t711 = extract<31:24>(v5087)
  t712 = extract<23:16>(v5087)
  t713 = extract<15:8>(v5087)
  t714 = extract<63:56>(v5113)
  t715 = extract<55:48>(v5113)
  t716 = extract<47:40>(v5113)
  t717 = extract<39:32>(v5113)
  t718 = extract<31:24>(v5113)
  t719 = extract<23:16>(v5113)
  t720 = extract<15:8>(v5113)
  t721 = extract<63:56>(v5126)
  t722 = extract<55:48>(v5126)
  t723 = extract<47:40>(v5126)
  t724 = extract<39:32>(v5126)
  t725 = extract<31:24>(v5126)
  t726 = extract<23:16>(v5126)
  t727 = extract<15:8>(v5126)
  t728 = extract<63:56>(v5154)
  t729 = extract<55:48>(v5154)
  t730 = extract<47:40>(v5154)
  t731 = extract<39:32>(v5154)
  t732 = extract<31:24>(v5154)
  t733 = extract<23:16>(v5154)
  t734 = extract<15:8>(v5154)
  t735 = extract<63:56>(v5167)
  t736 = extract<55:48>(v5167)
  t737 = extract<47:40>(v5167)
  t738 = extract<39:32>(v5167)
  t739 = extract<31:24>(v5167)
  t740 = extract<23:16>(v5167)
  t741 = extract<15:8>(v5167)
  t742 = extract<63:56>(v5180)
  t743 = extract<55:48>(v5180)
  t744 = extract<47:40>(v5180)
  t745 = extract<39:32>(v5180)
  t746 = extract<31:24>(v5180)
  t747 = extract<23:16>(v5180)
  t748 = extract<15:8>(v5180)
  t749 = extract<63:56>(v5072)
  t750 = extract<55:48>(v5072)
  t751 = extract<47:40>(v5072)
  t752 = extract<39:32>(v5072)
  t753 = extract<31:24>(v5072)
  t754 = extract<23:16>(v5072)
  t755 = extract<15:8>(v5072)
  t756 = extract<63:56>(v5573)
  t757 = extract<55:48>(v5573)
  t758 = extract<47:40>(v5573)
  t759 = extract<39:32>(v5573)
  t760 = extract<31:24>(v5573)
  t761 = extract<23:16>(v5573)
  t762 = extract<15:8>(v5573)
  t763 = extract<63:56>(v5594)
  t764 = extract<55:48>(v5594)
  t765 = extract<47:40>(v5594)
  t766 = extract<39:32>(v5594)
  t767 = extract<31:24>(v5594)
  t768 = extract<23:16>(v5594)
  t769 = extract<15:8>(v5594)
  t770 = (v5633 - v5626)
  t771 = (extract<31:0>(v5647) + zext<?>(v5656))
  t772 = extract<63:56>(v5139)
  t773 = extract<55:48>(v5139)
  t774 = extract<47:40>(v5139)
  t775 = extract<39:32>(v5139)
  t776 = extract<31:24>(v5139)
  t777 = extract<23:16>(v5139)
  t778 = extract<15:8>(v5139)
  t779 = extract<63:56>(v5745)
  t780 = extract<55:48>(v5745)
  t781 = extract<47:40>(v5745)
  t782 = extract<39:32>(v5745)
  t783 = extract<31:24>(v5745)
  t784 = extract<23:16>(v5745)
  t785 = extract<15:8>(v5745)
  t786 = (v5662 & 0x3ffff000)
  t787 = extract<63:56>(v5857)
  t788 = extract<55:48>(v5857)
  t789 = extract<47:40>(v5857)
  t790 = extract<39:32>(v5857)
  t791 = extract<31:24>(v5857)
  t792 = extract<23:16>(v5857)
  t793 = extract<15:8>(v5857)
  t794 = extract<63:56>(v5879)
  t795 = extract<55:48>(v5879)
  t796 = extract<47:40>(v5879)
  t797 = extract<39:32>(v5879)
  t798 = extract<31:24>(v5879)
  t799 = extract<23:16>(v5879)
  t800 = extract<15:8>(v5879)
  t801 = (v5827 >> 0xc)
  t802 = (v5721 - v5837)
  t803 = (v5846 - v5837)
  t804 = extract<31:0>(v5984)
  t805 = (v5992 >> 0xe)
  t806 = extract<31:0>(v6003)
  t807 = (extract<31:0>(v5984) << 0xd)
  t808 = (extract<31:0>(v6095) | v6105)
  t809 = (extract<31:0>(v6123) & v6113)
  t810 = (v6102 << 0xc)
  t811 = (extract<31:0>(v6138) | v6145)
  t812 = (v6163 - v5857)
  t813 = ((v6153 + extract<31:0>(v6170)) + zext<?>(v6179))
  t814 = (v6163 - v6194)
  t815 = (v6185 - (v6130 + zext<?>(v6203)))
  t816 = extract<63:56>(v5617)
  t817 = extract<55:48>(v5617)
  t818 = extract<47:40>(v5617)
  t819 = extract<39:32>(v5617)
  t820 = extract<31:24>(v5617)
  t821 = extract<23:16>(v5617)
  t822 = extract<15:8>(v5617)
  t823 = (v6209 & 0x3ffff000)
  t824 = (extract<31:0>(v6238) * extract<31:0>(v5879))
  t825 = (extract<31:0>(v6258) * extract<31:0>(v6293))
  t826 = (v6328 >> 0xc)
  t827 = (v6362 * extract<31:0>(v5617))
  t828 = (v6247 - v6338)
  t829 = (v6370 + v6352)
  t830 = (v6406 + v6357)
  t831 = (extract<31:0>(v6375) + v6415)
  t832 = (extract<31:0>(v6382) + v6424)
  t833 = (v6345 - v6338)
  t834 = ((extract<31:0>(v6404) + v6433) + zext<?>(v6444))
  t835 = extract<63:56>(v6592)
  t836 = extract<55:48>(v6592)
  t837 = extract<47:40>(v6592)
  t838 = extract<39:32>(v6592)
  t839 = extract<31:24>(v6592)
  t840 = extract<23:16>(v6592)
  t841 = extract<15:8>(v6592)
  t842 = extract<63:56>(v6713)
  t843 = extract<55:48>(v6713)
  t844 = extract<47:40>(v6713)
  t845 = extract<39:32>(v6713)
  t846 = extract<31:24>(v6713)
  t847 = extract<23:16>(v6713)
  t848 = extract<15:8>(v6713)
  t849 = extract<63:56>(v6753)
  t850 = extract<55:48>(v6753)
  t851 = extract<47:40>(v6753)
  t852 = extract<39:32>(v6753)
  t853 = extract<31:24>(v6753)
  t854 = extract<23:16>(v6753)
  t855 = extract<15:8>(v6753)
  t856 = extract<63:56>(v6898)
  t857 = extract<55:48>(v6898)
  t858 = extract<47:40>(v6898)
  t859 = extract<39:32>(v6898)
  t860 = extract<31:24>(v6898)
  t861 = extract<23:16>(v6898)
  t862 = extract<15:8>(v6898)
  t863 = (v6947 - 0x20)
  t864 = (extract<31:0>(v6962) + zext<?>(v6956))
  t865 = extract<63:56>(v7173)
  t866 = extract<55:48>(v7173)
  t867 = extract<47:40>(v7173)
  t868 = extract<39:32>(v7173)
  t869 = extract<31:24>(v7173)
  t870 = extract<23:16>(v7173)
  t871 = extract<15:8>(v7173)
  t872 = (v7358 - v7437)
  t873 = (v7446 - v7437)
  t874 = extract<31:0>(v7552)
  t875 = (v7560 >> 0xe)
  t876 = extract<31:0>((0xffffffffffffffff + v7571))
  t877 = ((extract<7:0>((0xffffffffffffffff + v7571)) & 0x1f) - 0x1f)
  t878 = ((extract<7:0>((0xffffffffffffffff + v7571)) & 0x1f) - (extract<7:0>(v7563) & 0xf))
  t879 = extract<31:0>(v7621)
  t880 = (extract<31:0>(v7552) << 0xd)
  t881 = (extract<31:0>(v7698) | v7708)
  t882 = (extract<31:0>(v7726) & v7716)
  t883 = (v7705 << 0xc)
  t884 = (extract<31:0>(v7741) | v7748)
  t885 = (v7766 - v7455)
  t886 = ((v7756 + extract<31:0>(v7773)) + zext<?>(v7782))
  t887 = (v7766 - v7797)
  t888 = (v7788 - (v7733 + zext<?>(v7806)))
  t889 = (v7812 & 0x3ffff000)
  t890 = (v7922 >> 0xc)
  t891 = (v7930 * extract<31:0>(v7874))
  t892 = (extract<31:0>(v7841) * extract<31:0>(v7943))
  t893 = (v7945 + v7938)
  t894 = (extract<31:0>(v7861) * extract<31:0>(v7887))
  t895 = (v7950 + v7959)
  t896 = (extract<31:0>(v7973) + v7964)
  t897 = (extract<31:0>(v7989) + v7980)
  t898 = (v7850 - v8007)
  t899 = (v8014 - v8007)
  t900 = ((extract<31:0>(v8036) + v7996) + zext<?>(v8040))
  t901 = extract<63:56>(v8069)
  t902 = extract<55:48>(v8069)
  t903 = extract<47:40>(v8069)
  t904 = extract<39:32>(v8069)
  t905 = extract<31:24>(v8069)
  t906 = extract<23:16>(v8069)
  t907 = extract<15:8>(v8069)
  t908 = extract<63:56>(v8186)
  t909 = extract<55:48>(v8186)
  t910 = extract<47:40>(v8186)
  t911 = extract<39:32>(v8186)
  t912 = extract<31:24>(v8186)
  t913 = extract<23:16>(v8186)
  t914 = extract<15:8>(v8186)
  t915 = extract<63:56>(v8289)
  t916 = extract<55:48>(v8289)
  t917 = extract<47:40>(v8289)
  t918 = extract<39:32>(v8289)
  t919 = extract<31:24>(v8289)
  t920 = extract<23:16>(v8289)
  t921 = extract<15:8>(v8289)
  t922 = extract<63:56>(v8398)
  t923 = extract<55:48>(v8398)
  t924 = extract<47:40>(v8398)
  t925 = extract<39:32>(v8398)
  t926 = extract<31:24>(v8398)
  t927 = extract<23:16>(v8398)
  t928 = extract<15:8>(v8398)
  t929 = (extract<31:0>(v8440) + zext<?>(v8449))
  t930 = (v8455 & 0x3ffff000)
  t931 = (v8505 >> 0xc)
  t932 = (v8624 - v8662)
  t933 = extract<63:56>(v8719)
  t934 = extract<55:48>(v8719)
  t935 = extract<47:40>(v8719)
  t936 = extract<39:32>(v8719)
  t937 = extract<31:24>(v8719)
  t938 = extract<23:16>(v8719)
  t939 = extract<15:8>(v8719)
  t940 = (v8671 - v8662)
  t941 = extract<63:56>(v8748)
  t942 = extract<55:48>(v8748)
  t943 = extract<47:40>(v8748)
  t944 = extract<39:32>(v8748)
  t945 = extract<31:24>(v8748)
  t946 = extract<23:16>(v8748)
  t947 = extract<15:8>(v8748)
  t948 = extract<31:0>(v8740)
  t949 = (v8763 >> 0xe)
  t950 = extract<31:0>((0xffffffffffffffff + v8774))
  t951 = ((extract<7:0>((0xffffffffffffffff + v8774)) & 0x1f) - 0x1f)
  t952 = ((extract<7:0>((0xffffffffffffffff + v8774)) & 0x1f) - (extract<7:0>(v8766) & 0xf))
  t953 = extract<31:0>(v8824)
  t954 = extract<63:56>(v8866)
  t955 = extract<55:48>(v8866)
  t956 = extract<47:40>(v8866)
  t957 = extract<39:32>(v8866)
  t958 = extract<31:24>(v8866)
  t959 = extract<23:16>(v8866)
  t960 = extract<15:8>(v8866)
  t961 = (extract<31:0>(v8740) << 0xd)
  t962 = (extract<31:0>(v8908) | v8918)
  t963 = (extract<31:0>(v8936) & v8926)
  t964 = (v8915 << 0xc)
  t965 = (extract<31:0>(v8951) | v8958)
  t966 = (v8974 - v8680)
  t967 = ((v8966 + extract<31:0>(v8981)) + zext<?>(v8990))
  t968 = (v8974 - v9005)
  t969 = (v8996 - (v8943 + zext<?>(v9014)))
  t970 = (v9020 & 0x3ffff000)
  t971 = (v9130 >> 0xc)
  t972 = (v9138 * extract<31:0>(v9058))
  t973 = (extract<31:0>(v9049) * extract<31:0>(v5879))
  t974 = (v9153 + v9146)
  t975 = (extract<31:0>(v9071) * extract<31:0>(v9095))
  t976 = (v9158 + v9167)
  t977 = (extract<31:0>(v9181) + v9172)
  t978 = (extract<31:0>(v9197) + v9188)
  t979 = (v9060 - v9215)
  t980 = (v9222 - v9215)
  t981 = ((extract<31:0>(v9244) + v9204) + zext<?>(v9248))
  t982 = extract<63:56>(v9270)
  t983 = extract<55:48>(v9270)
  t984 = extract<47:40>(v9270)
  t985 = extract<39:32>(v9270)
  t986 = extract<31:24>(v9270)
  t987 = extract<23:16>(v9270)
  t988 = extract<15:8>(v9270)
  t989 = extract<63:56>(v9452)
  t990 = extract<55:48>(v9452)
  t991 = extract<47:40>(v9452)
  t992 = extract<39:32>(v9452)
  t993 = extract<31:24>(v9452)
  t994 = extract<23:16>(v9452)
  t995 = extract<15:8>(v9452)
  t996 = extract<63:56>(v9473)
  t997 = extract<55:48>(v9473)
  t998 = extract<47:40>(v9473)
  t999 = extract<39:32>(v9473)
  t1000 = extract<31:24>(v9473)
  t1001 = extract<23:16>(v9473)
  t1002 = extract<15:8>(v9473)
  t1003 = (extract<31:0>(v9515) + zext<?>(v9524))
  t1004 = extract<63:56>(v9564)
  t1005 = extract<55:48>(v9564)
  t1006 = extract<47:40>(v9564)
  t1007 = extract<39:32>(v9564)
  t1008 = extract<31:24>(v9564)
  t1009 = extract<23:16>(v9564)
  t1010 = extract<15:8>(v9564)
  t1011 = (v9530 & 0x3ffff000)
  t1012 = (v9676 >> 0xc)
  t1013 = (v9606 - v9752)
  t1014 = (v9761 - v9752)
  t1015 = extract<31:0>(v9793)
  t1016 = (v9801 >> 0xe)
  t1017 = extract<31:0>(v9812)
  t1018 = extract<63:56>(v9854)
  t1019 = extract<55:48>(v9854)
  t1020 = extract<47:40>(v9854)
  t1021 = extract<39:32>(v9854)
  t1022 = extract<31:24>(v9854)
  t1023 = extract<23:16>(v9854)
  t1024 = extract<15:8>(v9854)
  t1025 = (extract<31:0>(v9793) << 0xd)
  t1026 = (extract<31:0>(v9896) | v9906)
  t1027 = (extract<31:0>(v9926) & v9914)
  t1028 = (v9903 << 0xc)
  t1029 = (extract<31:0>(v9941) | v9948)
  t1030 = (v9973 - v9966)
  t1031 = ((v9956 + extract<31:0>(v9980)) + zext<?>(v9989))
  t1032 = (v9973 - v10004)
  t1033 = (v9995 - (v9933 + zext<?>(v10013)))
  t1034 = (0x3ffff000 & v10019)
  t1035 = (v10030 >> 0xc)
  t1036 = (v10083 * extract<31:0>(v9151))
  t1037 = (extract<31:0>(v10070) * extract<31:0>(v10102))
  t1038 = (extract<31:0>(v10056) * extract<31:0>(v5879))
  t1039 = (v10165 + v10091)
  t1040 = (v10170 + v10104)
  t1041 = (extract<31:0>(v10188) + v10179)
  t1042 = (extract<31:0>(v10204) + v10195)
  t1043 = (v10079 - v10151)
  t1044 = extract<63:56>(v10237)
  t1045 = extract<55:48>(v10237)
  t1046 = extract<47:40>(v10237)
  t1047 = extract<39:32>(v10237)
  t1048 = extract<31:24>(v10237)
  t1049 = extract<23:16>(v10237)
  t1050 = extract<15:8>(v10237)
  t1051 = (v10158 - v10151)
  t1052 = ((extract<31:0>(v10235) + v10211) + zext<?>(v10252))
  t1053 = extract<63:56>(v9360)
  t1054 = extract<55:48>(v9360)
  t1055 = extract<47:40>(v9360)
  t1056 = extract<39:32>(v9360)
  t1057 = extract<31:24>(v9360)
  t1058 = extract<23:16>(v9360)
  t1059 = extract<15:8>(v9360)
  t1060 = extract<63:56>(v10374)
  t1061 = extract<55:48>(v10374)
  t1062 = extract<47:40>(v10374)
  t1063 = extract<39:32>(v10374)
  t1064 = extract<31:24>(v10374)
  t1065 = extract<23:16>(v10374)
  t1066 = extract<15:8>(v10374)
  t1067 = extract<63:56>(v10555)
  t1068 = extract<55:48>(v10555)
  t1069 = extract<47:40>(v10555)
  t1070 = extract<39:32>(v10555)
  t1071 = extract<31:24>(v10555)
  t1072 = extract<23:16>(v10555)
  t1073 = extract<15:8>(v10555)
  t1074 = extract<63:56>(v10624)
  t1075 = extract<55:48>(v10624)
  t1076 = extract<47:40>(v10624)
  t1077 = extract<39:32>(v10624)
  t1078 = extract<31:24>(v10624)
  t1079 = extract<23:16>(v10624)
  t1080 = extract<15:8>(v10624)
  t1081 = extract<63:56>(v10811)
  t1082 = extract<55:48>(v10811)
  t1083 = extract<47:40>(v10811)
  t1084 = extract<39:32>(v10811)
  t1085 = extract<31:24>(v10811)
  t1086 = extract<23:16>(v10811)
  t1087 = extract<15:8>(v10811)
  t1088 = extract<63:56>(v10856)
  t1089 = extract<55:48>(v10856)
  t1090 = extract<47:40>(v10856)
  t1091 = extract<39:32>(v10856)
  t1092 = extract<31:24>(v10856)
  t1093 = extract<23:16>(v10856)
  t1094 = extract<15:8>(v10856)
  t1095 = extract<63:56>(v11248)
  t1096 = extract<55:48>(v11248)
  t1097 = extract<47:40>(v11248)
  t1098 = extract<39:32>(v11248)
  t1099 = extract<31:24>(v11248)
  t1100 = extract<23:16>(v11248)
  t1101 = extract<15:8>(v11248)
  t1102 = extract<63:56>(v11252)
  t1103 = extract<55:48>(v11252)
  t1104 = extract<47:40>(v11252)
  t1105 = extract<39:32>(v11252)
  t1106 = extract<31:24>(v11252)
  t1107 = extract<23:16>(v11252)
  t1108 = extract<15:8>(v11252)
  t1109 = extract<63:56>(v11268)
  t1110 = extract<55:48>(v11268)
  t1111 = extract<47:40>(v11268)
  t1112 = extract<39:32>(v11268)
  t1113 = extract<31:24>(v11268)
  t1114 = extract<23:16>(v11268)
  t1115 = extract<15:8>(v11268)
  t1116 = extract<63:56>(v11226)
  t1117 = extract<55:48>(v11226)
  t1118 = extract<47:40>(v11226)
  t1119 = extract<39:32>(v11226)
  t1120 = extract<31:24>(v11226)
  t1121 = extract<23:16>(v11226)
  t1122 = extract<15:8>(v11226)
  t1123 = extract<63:56>(v11260)
  t1124 = extract<55:48>(v11260)
  t1125 = extract<47:40>(v11260)
  t1126 = extract<39:32>(v11260)
  t1127 = extract<31:24>(v11260)
  t1128 = extract<23:16>(v11260)
  t1129 = extract<15:8>(v11260)
  t1130 = extract<7:0>(v11505)
  t1131 = (0x2 * extract<7:0>(v11505))
  t1132 = (0x3 * extract<7:0>(v11505))
  t1133 = (0x4 * extract<7:0>(v11505))
  t1134 = (0x5 * extract<7:0>(v11505))
  t1135 = (0x6 * extract<7:0>(v11505))
  t1136 = (0x7 * extract<7:0>(v11505))
  t1137 = (0x8 * extract<7:0>(v11505))
  t1138 = (0x9 * extract<7:0>(v11505))
  t1139 = (0xa * extract<7:0>(v11505))
  t1140 = (0xb * extract<7:0>(v11505))
  t1141 = (0xc * extract<7:0>(v11505))
  t1142 = (0xd * extract<7:0>(v11505))
  t1143 = (0xe * extract<7:0>(v11505))
  t1144 = (0xf * extract<7:0>(v11505))
  t1145 = (0x10 * extract<7:0>(v11505))
  t1146 = (0x11 * extract<7:0>(v11505))
  t1147 = (0x12 * extract<7:0>(v11505))
  t1148 = (0x13 * extract<7:0>(v11505))
  t1149 = (0x14 * extract<7:0>(v11505))
  t1150 = (0x15 * extract<7:0>(v11505))
  t1151 = (0x16 * extract<7:0>(v11505))
  t1152 = (0x17 * extract<7:0>(v11505))
  t1153 = (0x18 * extract<7:0>(v11505))
  t1154 = (0x19 * extract<7:0>(v11505))
  t1155 = (0x1a * extract<7:0>(v11505))
  t1156 = (0x1b * extract<7:0>(v11505))
  t1157 = (0x1c * extract<7:0>(v11505))
  t1158 = (0x1d * extract<7:0>(v11505))
  t1159 = (0x1e * extract<7:0>(v11505))
  t1160 = (0x1f * extract<7:0>(v11505))
  t1161 = (0x20 * extract<7:0>(v11505))
  t1162 = (0x21 * extract<7:0>(v11505))
  t1163 = (0x22 * extract<7:0>(v11505))
  t1164 = (0x23 * extract<7:0>(v11505))
  t1165 = (0x24 * extract<7:0>(v11505))
  t1166 = (0x25 * extract<7:0>(v11505))
  t1167 = (0x26 * extract<7:0>(v11505))
  t1168 = (0x27 * extract<7:0>(v11505))
  t1169 = (0x28 * extract<7:0>(v11505))
  t1170 = (0x29 * extract<7:0>(v11505))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a47a82: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f3202b: mov rbp, rsp
    rbp = v2770;

    // 0x180f32035: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f3203d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180f3204f: imul rsi, rax
    rsi = t1;

    // 0x180f3205d: imul rcx, rax
    rcx = t2;

    // 0x180f32068: add rcx, rdi
    rcx = t3;

    // 0x180f3206b: mov r8, rcx
    r8 = v2810;

    // 0x180f3207b: seta bl
    rbx = t4;

    // 0x180f320cb: mov r13, rdx
    r13 = v2916;

    // 0x180f320d2: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f320de: imul r8, rax
    r8 = v2818;

    // 0x180f320f0: mov rdx, rsi
    rdx = v2798;

    // 0x180f320f3: mov rcx, rsi
    rcx = v2798;

    // 0x180f320f6: and rcx, r11
    rcx = t5;

    // 0x180f320f9: add rsi, 8
    rsi = t6;

    // 0x180f320fd: and rsi, r11
    rsi = t7;

    // 0x180f32100: mov r8, rdx
    r8 = v2978;

    // 0x180f32103: shr r8, 0x22
    r8 = t8;

    // 0x180f3210a: mov ecx, r8d
    rcx = t9;

    // 0x180f3210d: adc ecx, 0
    rcx = t10;

    // 0x180f32110: shl rcx, 0x22
    rcx = t11;

    // 0x180f32114: or rcx, rsi
    rcx = t12;

    // 0x180f3211b: mov rsi, rdi
    rsi = v2808;

    // 0x180f3211e: sub rsi, rcx
    rsi = t13;

    // 0x180f32121: imul rsi, rax
    rsi = v3060;

    // 0x180f32129: lea rcx, [rdx + 0x10]
    rcx = t14;

    // 0x180f32131: and rcx, r11
    rcx = t15;

    // 0x180f3213f: mov esi, r8d
    rsi = t16;

    // 0x180f32142: adc esi, 0
    rsi = t17;

    // 0x180f32145: shl rsi, 0x22
    rsi = t18;

    // 0x180f32149: or rsi, rcx
    rsi = t19;

    // 0x180f32150: mov rcx, rdi
    rcx = v2808;

    // 0x180f32153: sub rcx, rsi
    rcx = t20;

    // 0x180f32156: imul rcx, rax
    rcx = v3161;

    // 0x180f3215e: lea rcx, [rdx + 0x18]
    rcx = t21;

    // 0x180f32162: and rcx, r11
    rcx = t22;

    // 0x180f32169: mov edx, r8d
    rdx = t23;

    // 0x180f3216c: adc edx, 0
    rdx = t24;

    // 0x180f3216f: shl rdx, 0x22
    rdx = t25;

    // 0x180f32173: or rdx, rcx
    rdx = t26;

    // 0x180f3217a: sub rdi, rdx
    rdi = t27;

    // 0x180f3217d: imul rdi, rax
    rdi = v3238;

    // 0x180f32188: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180f3219a: mov r8, r15
    r8 = v3261;

    // 0x180f3219d: xor r8, rsi
    r8 = v3263;

    // 0x180f321a4: mov rcx, r8
    rcx = v3274;

    // 0x180f321ab: mov rdi, r8
    rdi = v3274;

    // 0x180f321bf: mov rbx, r15
    rbx = v3261;

    // 0x180f321c2: xor rbx, r9
    rbx = v3303;

    // 0x180f321c9: mov rcx, rbx
    rcx = v3314;

    // 0x180f321d0: mov rax, rbx
    rax = v3314;

    // 0x180f32202: mov r8, r15
    r8 = v3261;

    // 0x180f32205: xor r8, rdi
    r8 = v3382;

    // 0x180f3220c: mov rcx, r8
    rcx = v3393;

    // 0x180f32213: mov r9, r8
    r9 = v3393;

    // 0x180f3223e: mov r9, r15
    r9 = v3261;

    // 0x180f32241: xor r9, rdi
    r9 = v3449;

    // 0x180f32248: mov rcx, r9
    rcx = v3460;

    // 0x180f3224f: mov rbx, r9
    rbx = v3460;

    // 0x180f32283: mov r9, r15
    r9 = v3261;

    // 0x180f32286: xor r9, r8
    r9 = v3532;

    // 0x180f3228d: mov rcx, r9
    rcx = v3543;

    // 0x180f32294: mov rbx, r9
    rbx = v3543;

    // 0x180f322cd: sub r14, r10
    r14 = v3620;

    // 0x180f322ed: mov rax, rdx
    rax = v3646;

    // 0x180f322fe: lea rdi, [rdx + rcx]
    rdi = v3659;

    // 0x180f32320: add rdi, rdx
    rdi = v3702;

    // 0x180f3235f: mov r11, r12
    r11 = v2673;

    // 0x180f32369: mov r12, rdx
    r12 = v3646;

    // 0x180f3236c: xor r12, r9
    r12 = v3803;

    // 0x180f32373: mov rcx, r12
    rcx = v3827;

    // 0x180f3237a: mov r8, r12
    r8 = v3827;

    // 0x180f3238e: mov rax, rdx
    rax = v3646;

    // 0x180f32391: xor rax, r13
    rax = v3856;

    // 0x180f32398: mov rcx, rax
    rcx = v3867;

    // 0x180f3239f: mov rsi, rax
    rsi = v3867;

    // 0x180f323d1: mov r9, rdx
    r9 = v3646;

    // 0x180f323d4: xor r9, rsi
    r9 = v3934;

    // 0x180f323db: mov rcx, r9
    rcx = v3945;

    // 0x180f323e2: mov r12, r9
    r12 = v3945;

    // 0x180f32410: xor rdx, rax
    rdx = v4008;

    // 0x180f32417: mov rcx, rdx
    rcx = v4017;

    // 0x180f3241e: mov rsi, rdx
    rsi = v4017;

    // 0x180f32454: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x180f32470: imul rsi, rcx
    rsi = t28;

    // 0x180f3247e: mov rdx, rsi
    rdx = v4129;

    // 0x180f32481: mov r9, rsi
    r9 = v4129;

    // 0x180f32484: xor rdx, rax
    rdx = t29;

    // 0x180f32487: imul rdx, rax
    rdx = t30;

    // 0x180f3248b: mov rcx, rdx
    rcx = v4146;

    // 0x180f3248e: shr rcx, 0x3c
    rcx = t31;

    // 0x180f32492: mov rsi, rdx
    rsi = v4146;

    // 0x180f32495: shr rsi, 0x20
    rsi = t32;

    // 0x180f32499: shr rsi, cl
    rsi = t33;

    // 0x180f3249c: add r14, r10
    r14 = v3616;

    // 0x180f3249f: xor rsi, rdx
    rsi = t34;

    // 0x180f324a2: imul rsi, rax
    rsi = t35;

    // 0x180f324b0: mov rdx, r9
    rdx = v4137;

    // 0x180f324b3: xor rdx, rax
    rdx = t36;

    // 0x180f324b6: imul rdx, rax
    rdx = t37;

    // 0x180f324ba: mov rcx, rdx
    rcx = v4205;

    // 0x180f324bd: shr rcx, 0x3c
    rcx = t38;

    // 0x180f324c1: mov rdi, rdx
    rdi = v4205;

    // 0x180f324c4: shr rdi, 0x20
    rdi = t39;

    // 0x180f324c8: shr rdi, cl
    rdi = t40;

    // 0x180f324cb: xor rdi, rdx
    rdi = t41;

    // 0x180f324ce: imul rdi, rax
    rdi = t42;

    // 0x180f324eb: sub rcx, r14
    rcx = v4274;

    // 0x180f324f2: mov r11, rcx
    r11 = v4284;

    // 0x180f324f5: xor rdi, rsi
    rdi = t43;

    // 0x180f32504: xor rax, rdi
    rax = t44;

    // 0x180f32507: setne cl
    rcx = t45;

    // 0x180f3251b: mov r8, r9
    r8 = v4137;

    // 0x180f3251e: mov rdi, r9
    rdi = v4137;

    // 0x180f32521: xor rdi, rdx
    rdi = t46;

    // 0x180f32524: imul rdi, rdx
    rdi = t47;

    // 0x180f32528: mov rcx, rdi
    rcx = v4339;

    // 0x180f3252b: shr rcx, 0x3c
    rcx = t48;

    // 0x180f3252f: mov r9, rdi
    r9 = v4339;

    // 0x180f32532: shr r9, 0x20
    r9 = t49;

    // 0x180f32536: shr r9, cl
    r9 = t50;

    // 0x180f32539: xor r9, rdi
    r9 = t51;

    // 0x180f3253c: imul r9, rdx
    r9 = t52;

    // 0x180f32540: xor r9, rsi
    r9 = t53;

    // 0x180f3254f: xor rdi, r9
    rdi = t54;

    // 0x180f32552: setne cl
    rcx = t55;

    // 0x180f32566: mov r9, r8
    r9 = v4328;

    // 0x180f32570: xor r9, rdx
    r9 = t56;

    // 0x180f32573: imul r9, rdx
    r9 = t57;

    // 0x180f32577: mov rcx, r9
    rcx = v4437;

    // 0x180f3257a: shr rcx, 0x3c
    rcx = t58;

    // 0x180f3257e: mov r10, r9
    r10 = v4437;

    // 0x180f32581: shr r10, 0x20
    r10 = t59;

    // 0x180f32585: shr r10, cl
    r10 = t60;

    // 0x180f32588: xor r10, r9
    r10 = t61;

    // 0x180f3258b: imul r10, rdx
    r10 = t62;

    // 0x180f3258f: xor r10, rsi
    r10 = t63;

    // 0x180f3259e: xor rcx, r10
    rcx = t64;

    // 0x180f325a1: setne dl
    rdx = t65;

    // 0x180f325ab: or rdi, rax
    rdi = t66;

    // 0x180f325b0: or rdi, rcx
    rdi = t67;

    // 0x180f325b3: sete al
    rax = t68;

    // 0x180f325b6: mov rdi, rax
    rdi = v4534;

    // 0x180f325c3: mov rdx, r8
    rdx = v4328;

    // 0x180f325c6: xor rdx, rax
    rdx = t69;

    // 0x180f325c9: imul rdx, rax
    rdx = t70;

    // 0x180f325cd: mov rcx, rdx
    rcx = v4549;

    // 0x180f325d0: shr rcx, 0x3c
    rcx = t71;

    // 0x180f325d4: mov r9, rdx
    r9 = v4549;

    // 0x180f325d7: shr r9, 0x20
    r9 = t72;

    // 0x180f325db: shr r9, cl
    r9 = t73;

    // 0x180f325e4: xor r9, rdx
    r9 = t74;

    // 0x180f325e7: imul r9, rax
    r9 = t75;

    // 0x180f325eb: xor r9, rsi
    r9 = t76;

    // 0x180f325f5: mov rax, r9
    rax = v4607;

    // 0x180f325fc: sub rax, r14
    rax = v4625;

    // 0x180f32603: sub rax, r11
    rax = v4638;

    // 0x180f32610: add r9, rax
    r9 = t77;

    // 0x180f32617: mov dl, byte ptr [rbp - 0x40]
    rdx = t78;

    // 0x180f3261a: mov eax, edx
    rax = t79;

    // 0x180f3261c: and al, byte ptr [rbp - 0x38]
    rax = t80;

    // 0x180f32635: sub rdi, rbx
    rdi = v4706;

    // 0x180f32646: add rbx, rdi
    rbx = v4729;

    // 0x180f32653: mov r11, r15
    r11 = v3261;

    // 0x180f32656: xor r15, r10
    r15 = v4741;

    // 0x180f3265d: mov rcx, r15
    rcx = v4752;

    // 0x180f32664: mov rax, r15
    rax = v4752;

    // 0x180f32678: sub rsi, rbx
    rsi = v4781;

    // 0x180f3268c: mov r15, r11
    r15 = v4743;

    // 0x180f3268f: xor r15, r10
    r15 = v4802;

    // 0x180f32696: mov rcx, r15
    rcx = v4813;

    // 0x180f3269d: mov rbx, r15
    rbx = v4813;

    // 0x180f326bb: mov r15, r11
    r15 = v4743;

    // 0x180f326be: xor r15, r10
    r15 = v4860;

    // 0x180f326c5: mov rcx, r15
    rcx = v4871;

    // 0x180f326cc: mov r12, r15
    r12 = v4871;

    // 0x180f3271f: mov rbx, r11
    rbx = v4743;

    // 0x180f32729: xor rbx, r10
    rbx = v4971;

    // 0x180f32730: mov rcx, rbx
    rcx = v4993;

    // 0x180f32737: mov r15, rbx
    r15 = v4993;

    // 0x180f3275b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x180f32762: mov r8, qword ptr [rcx]
    r8 = v2710;

    // 0x180f3276c: mov r15, qword ptr [rcx + 8]
    r15 = v2059;

    // 0x180f32770: mov rdx, qword ptr [rcx + 0x38]
    rdx = v2050;

    // 0x180f3277b: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x180f32794: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x180f327a2: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v2051;

    // 0x180f327b0: mov r12, qword ptr [rcx + 0xf0]
    r12 = v2247;

    // 0x180f327c5: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2058;

    // 0x180f327d3: mov rdx, qword ptr [rcx + 0x138]
    rdx = v2053;

    // 0x180f327e1: mov r10, qword ptr [rcx + 0x178]
    r10 = v2057;

    // 0x180f327fd: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2978;

    // 0x180f32801: mov rdx, qword ptr [rbp - 8]
    rdx = v2961;

    // 0x180f32810: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3040;

    // 0x180f32814: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3068;

    // 0x180f32823: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3169;

    // 0x180f32827: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3141;

    // 0x180f32840: mov rdx, r10
    rdx = v5252;

    // 0x180f32851: xor r11, r10
    r11 = v5272;

    // 0x180f32858: mov rcx, r11
    rcx = v5281;

    // 0x180f3285f: mov rbx, r11
    rbx = v5281;

    // 0x180f3287a: mov rax, rbx
    rax = v5321;

    // 0x180f3287d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4175;

    // 0x180f32881: sub rax, r10
    rax = v5339;

    // 0x180f32884: sub rax, qword ptr [rbp - 0x28]
    rax = v5343;

    // 0x180f32888: sub rax, r9
    rax = v5351;

    // 0x180f3288b: sub rax, rdi
    rax = v5359;

    // 0x180f3288e: sub rax, rsi
    rax = v5367;

    // 0x180f3289e: mov rax, r10
    rax = v5341;

    // 0x180f328a1: add rax, r8
    rax = v5059;

    // 0x180f328a4: add rax, qword ptr [rbp - 0x60]
    rax = v5395;

    // 0x180f328a8: add rax, rdi
    rax = v5403;

    // 0x180f328ab: add rax, rsi
    rax = v5411;

    // 0x180f328bf: add rax, rcx
    rax = v5433;

    // 0x180f328c6: mov rax, qword ptr [rbp - 0x58]
    rax = v2916;

    // 0x180f328dc: mov r10, rcx
    r10 = v5468;

    // 0x180f328e6: mov rcx, rax
    rcx = v5462;

    // 0x180f328f7: mov r9, rcx
    r9 = v5489;

    // 0x180f328fd: imul rax, r15
    rax = t81;

    // 0x180f32901: mov rcx, r14
    rcx = v5244;

    // 0x180f32907: add rcx, rcx
    rcx = v5508;

    // 0x180f3290a: lea rdx, [r14 + rax]
    rdx = v5502;

    // 0x180f3290e: mov rsi, rdx
    rsi = v5523;

    // 0x180f32911: sub rdx, rcx
    rdx = v5523;

    // 0x180f32914: mov rdi, r14
    rdi = v5244;

    // 0x180f3291b: mov r8, rax
    r8 = v5502;

    // 0x180f3291e: mov rcx, rax
    rcx = v5502;

    // 0x180f32921: shr rax, 0x21
    rax = t82;

    // 0x180f3292c: add r9, r15
    r9 = v5072;

    // 0x180f32933: mov r9, r10
    r9 = v5472;

    // 0x180f32936: sub r9, r15
    r9 = t83;

    // 0x180f32943: mov r13, r12
    r13 = v5139;

    // 0x180f32946: and r13, r11
    r13 = t84;

    // 0x180f32953: and r8, r9
    r8 = t85;

    // 0x180f32956: and rsi, r9
    rsi = t86;

    // 0x180f3295d: shr rcx, 0x22
    rcx = t87;

    // 0x180f32964: adc ecx, edi
    rcx = t88;

    // 0x180f32966: and rdx, r9
    rdx = t89;

    // 0x180f3296c: sbb ecx, eax
    rcx = t88;

    // 0x180f3296e: mov eax, ecx
    rax = t88;

    // 0x180f32970: shl rcx, 0x22
    rcx = t90;

    // 0x180f32974: or rcx, rdx
    rcx = t91;

    // 0x180f32977: mov rbx, rcx
    rbx = v5703;

    // 0x180f3297a: and rbx, r11
    rbx = t92;

    // 0x180f3297d: mov r14, rbx
    r14 = v5712;

    // 0x180f32980: imul r14, r13
    r14 = t93;

    // 0x180f32984: mov r15, r12
    r15 = v5139;

    // 0x180f3298e: shr r15, 0x17
    r15 = t94;

    // 0x180f32992: and r15, r11
    r15 = t95;

    // 0x180f32995: mov r10, rbx
    r10 = v5712;

    // 0x180f32998: imul r10, r15
    r10 = t96;

    // 0x180f329a0: mov r9, r10
    r9 = v5754;

    // 0x180f329a3: shl r9, 0x17
    r9 = t97;

    // 0x180f329a7: shr rcx, 0x17
    rcx = t98;

    // 0x180f329ab: and rcx, r11
    rcx = t99;

    // 0x180f329ae: mov rsi, rcx
    rsi = v5785;

    // 0x180f329b1: imul rsi, r13
    rsi = t100;

    // 0x180f329b5: mov rdi, rsi
    rdi = v5794;

    // 0x180f329b8: shl rdi, 0x17
    rdi = t101;

    // 0x180f329bc: add rdi, r14
    rdi = t102;

    // 0x180f329bf: mov r11, rdi
    r11 = v5807;

    // 0x180f329c2: add rdi, r9
    rdi = t103;

    // 0x180f329cb: and eax, r8d
    rax = t104;

    // 0x180f329d8: and r11, r8
    r11 = t105;

    // 0x180f329db: mov r9, rdi
    r9 = v5817;

    // 0x180f329de: and r9, r8
    r9 = t106;

    // 0x180f329e1: mov rdx, rdi
    rdx = v5817;

    // 0x180f329ee: and rdx, r8
    rdx = t107;

    // 0x180f329f8: imul rcx, r15
    rcx = t108;

    // 0x180f329fc: shr r12, 0x2e
    r12 = t109;

    // 0x180f32a04: imul rbx, r12
    rbx = t110;

    // 0x180f32a08: shr eax, 0xc
    rax = t111;

    // 0x180f32a0b: imul rax, r13
    rax = t112;

    // 0x180f32a0f: shr r10, 0x17
    r10 = t113;

    // 0x180f32a13: shr rsi, 0x17
    rsi = t114;

    // 0x180f32a1d: seta r8b
    r8 = t115;

    // 0x180f32a21: add rax, rbx
    rax = t116;

    // 0x180f32a24: add rax, rcx
    rax = t117;

    // 0x180f32a27: add rax, r10
    rax = t118;

    // 0x180f32a2a: add rax, rsi
    rax = t119;

    // 0x180f32a30: adc rax, r8
    rax = t120;

    // 0x180f32a33: mov edx, eax
    rdx = t121;

    // 0x180f32a35: shr edx, 0xe
    rdx = t122;

    // 0x180f32a38: and dl, 0xf
    rdx = t123;

    // 0x180f32a3b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x180f32a4a: mov r8, rax
    r8 = v5984;

    // 0x180f32a4d: shl r8, 0x2e
    r8 = t124;

    // 0x180f32a51: or r8, r9
    r8 = t125;

    // 0x180f32a54: shr r8, cl
    r8 = t126;

    // 0x180f32a57: mov ecx, edx
    rcx = t127;

    // 0x180f32a59: shr r8, cl
    r8 = t128;

    // 0x180f32a5c: lea rsi, [r8 + rdi]
    rsi = t129;

    // 0x180f32a60: and rdi, r8
    rdi = t130;

    // 0x180f32a63: add rdi, rdi
    rdi = t131;

    // 0x180f32a66: mov rdx, rsi
    rdx = v6066;

    // 0x180f32a69: sub rsi, rdi
    rsi = t132;

    // 0x180f32a6c: mov rcx, r9
    rcx = v5846;

    // 0x180f32a6f: shr r9, 0x21
    r9 = t133;

    // 0x180f32a73: mov edi, eax
    rdi = t134;

    // 0x180f32a75: shl eax, 0xd
    rax = t135;

    // 0x180f32a78: or r9d, eax
    r9 = t136;

    // 0x180f32a7b: mov rax, r8
    rax = v6059;

    // 0x180f32a7e: shr r8, 0x21
    r8 = t137;

    // 0x180f32a82: and r8d, r9d
    r8 = t138;

    // 0x180f32a85: shr rcx, 0x22
    rcx = t139;

    // 0x180f32a89: shl edi, 0xc
    rdi = t140;

    // 0x180f32a8c: or ecx, edi
    rcx = t141;

    // 0x180f32a98: and rdx, rdi
    rdx = t142;

    // 0x180f32a9b: shr rax, 0x22
    rax = t143;

    // 0x180f32aa6: adc ecx, eax
    rcx = t144;

    // 0x180f32aa8: and rsi, rdi
    rsi = t145;

    // 0x180f32aae: sbb ecx, r8d
    rcx = t146;

    // 0x180f32ab1: mov edx, ecx
    rdx = t146;

    // 0x180f32ab3: shl rcx, 0x22
    rcx = t147;

    // 0x180f32ab7: or rcx, rsi
    rcx = t148;

    // 0x180f32aba: mov r8, rcx
    r8 = v6227;

    // 0x180f32ac2: and r8, rax
    r8 = t149;

    // 0x180f32ac5: mov r10, r8
    r10 = v6238;

    // 0x180f32ac8: imul r10, r13
    r10 = t150;

    // 0x180f32acc: shr rcx, 0x17
    rcx = t151;

    // 0x180f32ad0: and rcx, rax
    rcx = t152;

    // 0x180f32ad3: mov r9, rcx
    r9 = v6258;

    // 0x180f32ad6: imul r9, r13
    r9 = t153;

    // 0x180f32ade: mov rax, r9
    rax = v6267;

    // 0x180f32ae1: shl rax, 0x17
    rax = t154;

    // 0x180f32ae5: mov rdi, r8
    rdi = v6238;

    // 0x180f32ae8: mov r14, qword ptr [rbp - 0x18]
    r14 = v5745;

    // 0x180f32aec: imul rdi, r14
    rdi = t155;

    // 0x180f32af0: mov rsi, rdi
    rsi = v6295;

    // 0x180f32af3: shl rsi, 0x17
    rsi = t156;

    // 0x180f32af7: add rsi, r10
    rsi = t157;

    // 0x180f32afa: mov r11, rsi
    r11 = v6308;

    // 0x180f32afd: add rsi, rax
    rsi = t158;

    // 0x180f32b05: and edx, eax
    rdx = t159;

    // 0x180f32b11: and r11, rax
    r11 = t160;

    // 0x180f32b14: and rsi, rax
    rsi = t161;

    // 0x180f32b17: imul r8d, dword ptr [rbp - 8]
    r8 = t162;

    // 0x180f32b1c: imul ecx, r14d
    rcx = t163;

    // 0x180f32b20: shr edx, 0xc
    rdx = t164;

    // 0x180f32b23: imul edx, r13d
    rdx = t165;

    // 0x180f32b27: shr r9, 0x17
    r9 = t166;

    // 0x180f32b2b: shr rdi, 0x17
    rdi = t167;

    // 0x180f32b34: seta al
    rax = t168;

    // 0x180f32b37: add edx, r8d
    rdx = t169;

    // 0x180f32b3a: add edx, ecx
    rdx = t170;

    // 0x180f32b3c: add r9d, edx
    r9 = t171;

    // 0x180f32b3f: add edi, r9d
    rdi = t172;

    // 0x180f32b45: adc eax, edi
    rax = t173;

    // 0x180f32b47: shl rax, 0x2e
    rax = t174;

    // 0x180f32b4b: or rax, rsi
    rax = t175;

    // 0x180f32b58: imul rcx, rax
    rcx = t176;

    // 0x180f32b5c: add rcx, qword ptr [rbp - 0x28]
    rcx = t177;

    // 0x180f32b60: mov r10, qword ptr [rbp - 0x50]
    r10 = v4256;

    // 0x180f32b68: mov r12, qword ptr [rbp - 0x90]
    r12 = v5468;

    // 0x180f32b6f: sub r12, rcx
    r12 = v6493;

    // 0x180f32b72: mov r14, rcx
    r14 = v6489;

    // 0x180f32b75: add r14, qword ptr [rbp - 0x10]
    r14 = v5573;

    // 0x180f32b83: mov r15, qword ptr [rbp - 0x40]
    r15 = v5072;

    // 0x180f32b87: imul rcx, r15
    rcx = t178;

    // 0x180f32b8b: add rcx, r12
    rcx = v6517;

    // 0x180f32b8e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4578;

    // 0x180f32b96: sub r12, rcx
    r12 = v6495;

    // 0x180f32b99: add r14, rcx
    r14 = v6505;

    // 0x180f32b9c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4716;

    // 0x180f32ba3: mov rdi, r8
    rdi = v6551;

    // 0x180f32ba6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4945;

    // 0x180f32bad: or rdi, r9
    rdi = v6555;

    // 0x180f32bb0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5252;

    // 0x180f32bb4: mov rcx, rsi
    rcx = v6564;

    // 0x180f32bb7: or rcx, rdi
    rcx = v6557;

    // 0x180f32bbe: mov r11, rdi
    r11 = v6557;

    // 0x180f32bc5: add r14, r12
    r14 = v6543;

    // 0x180f32bd9: imul rcx, rax
    rcx = t179;

    // 0x180f32be7: imul r13, rax
    r13 = t180;

    // 0x180f32beb: add r13, qword ptr [rbp - 0xb0]
    r13 = t181;

    // 0x180f32bf2: mov r14, rbx
    r14 = v6010;

    // 0x180f32bfa: or r11, qword ptr [rbp - 0x78]
    r11 = v2892;

    // 0x180f32c08: mov rbx, r10
    rbx = v6487;

    // 0x180f32c0b: or rbx, rdx
    rbx = v6529;

    // 0x180f32c0e: mov rax, rdi
    rax = v6657;

    // 0x180f32c11: or rax, r11
    rax = v6637;

    // 0x180f32c14: or rax, rsi
    rax = v6675;

    // 0x180f32c17: mov r11, rsi
    r11 = v6564;

    // 0x180f32c1a: or rax, rbx
    rax = v6682;

    // 0x180f32c24: imul r13, rax
    r13 = v6623;

    // 0x180f32c28: add r13, rcx
    r13 = t182;

    // 0x180f32c4c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5154;

    // 0x180f32c53: xor r15, r10
    r15 = t183;

    // 0x180f32c5a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5087;

    // 0x180f32c61: sub r13, r15
    r13 = t184;

    // 0x180f32c64: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2916;

    // 0x180f32c68: or rbx, rsi
    rbx = v6781;

    // 0x180f32c76: xor rax, r10
    rax = t185;

    // 0x180f32c79: add r13, r15
    r13 = v6753;

    // 0x180f32c7c: sub rax, r13
    rax = t186;

    // 0x180f32c7f: mov rdx, rax
    rdx = v6820;

    // 0x180f32c86: mov r14, r8
    r14 = v6551;

    // 0x180f32c89: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5139;

    // 0x180f32c90: mov rcx, r12
    rcx = v6836;

    // 0x180f32c93: sub rcx, r13
    rcx = t187;

    // 0x180f32c96: sub rcx, rdx
    rcx = v6840;

    // 0x180f32c99: sub rax, rdx
    rax = v6820;

    // 0x180f32c9c: add rdx, r13
    rdx = v6812;

    // 0x180f32ca3: mov rbx, r9
    rbx = v6555;

    // 0x180f32ca6: sub rax, rcx
    rax = v6856;

    // 0x180f32ca9: add rdx, rcx
    rdx = v6864;

    // 0x180f32cb0: add rdx, rax
    rdx = v6886;

    // 0x180f32cba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2978;

    // 0x180f32cbe: mov rax, rcx
    rax = v6917;

    // 0x180f32cc1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5167;

    // 0x180f32cc8: sub rax, r8
    rax = t188;

    // 0x180f32ccb: mov rdx, rsi
    rdx = v6781;

    // 0x180f32cd2: add rcx, 0x20
    rcx = t189;

    // 0x180f32ce0: and rcx, r15
    rcx = t190;

    // 0x180f32ce7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3006;

    // 0x180f32cee: adc esi, 0
    rsi = t191;

    // 0x180f32cf1: shl rsi, 0x22
    rsi = t192;

    // 0x180f32cf5: or rsi, rcx
    rsi = t193;

    // 0x180f32d02: imul r9, rsi
    r9 = t194;

    // 0x180f32d06: lea rcx, [rdx + r8]
    rcx = v6921;

    // 0x180f32d0a: sub r9, rcx
    r9 = t195;

    // 0x180f32d12: add rdx, r9
    rdx = v7003;

    // 0x180f32d15: sub rax, rdx
    rax = v6923;

    // 0x180f32d38: mov rsi, r12
    rsi = v6836;

    // 0x180f32d3b: sub rsi, rcx
    rsi = t196;

    // 0x180f32d3e: sub rsi, rax
    rsi = v7048;

    // 0x180f32d41: sub rsi, r9
    rsi = v7056;

    // 0x180f32d44: xor rdx, r10
    rdx = t197;

    // 0x180f32d47: sub rdx, rcx
    rdx = t198;

    // 0x180f32d4a: sub rdx, rax
    rdx = v7079;

    // 0x180f32d4d: sub rdx, r9
    rdx = v7087;

    // 0x180f32d50: add r9, rcx
    r9 = v6993;

    // 0x180f32d53: add r9, rax
    r9 = v7103;

    // 0x180f32d56: mov rax, rsi
    rax = v7064;

    // 0x180f32d5d: sub rdx, rax
    rdx = v7095;

    // 0x180f32d60: sub rsi, rax
    rsi = v7064;

    // 0x180f32d63: add r9, rax
    r9 = v7111;

    // 0x180f32d6a: sub rsi, rdx
    rsi = v7133;

    // 0x180f32d6d: add r9, rdx
    r9 = v7141;

    // 0x180f32d74: add r9, rsi
    r9 = v7161;

    // 0x180f32d94: mov r9, qword ptr [rbp - 0x100]
    r9 = v5227;

    // 0x180f32d9b: mov rax, r9
    rax = v7200;

    // 0x180f32da1: add rax, rax
    rax = v7204;

    // 0x180f32da4: lea rdx, [r9 + rcx]
    rdx = v7196;

    // 0x180f32da8: mov rsi, rdx
    rsi = v7219;

    // 0x180f32dab: sub rdx, rax
    rdx = v7219;

    // 0x180f32dae: mov r8, r9
    r8 = v7200;

    // 0x180f32db5: mov r10, rcx
    r10 = v7196;

    // 0x180f32db8: mov rax, rcx
    rax = v7196;

    // 0x180f32dd9: mov r14, r15
    r14 = v6945;

    // 0x180f32deb: mov rcx, rax
    rcx = v7336;

    // 0x180f32df6: mov r8, rcx
    r8 = v7347;

    // 0x180f32df9: mov r13, qword ptr [rbp - 0x60]
    r13 = v5617;

    // 0x180f32dfd: imul r8, r13
    r8 = t199;

    // 0x180f32e08: mov rdx, rax
    rdx = v7369;

    // 0x180f32e0b: imul rdx, r13
    rdx = t200;

    // 0x180f32e0f: mov rsi, rdx
    rsi = v7378;

    // 0x180f32e12: shl rsi, 0x17
    rsi = t201;

    // 0x180f32e16: mov r15, rcx
    r15 = v7347;

    // 0x180f32e19: mov r9, qword ptr [rbp - 0x18]
    r9 = v5745;

    // 0x180f32e1d: imul r15, r9
    r15 = t202;

    // 0x180f32e21: mov r11, r15
    r11 = v7395;

    // 0x180f32e24: shl r11, 0x17
    r11 = t203;

    // 0x180f32e28: add r11, r8
    r11 = t204;

    // 0x180f32e2b: mov r12, r11
    r12 = v7408;

    // 0x180f32e2e: add r11, rsi
    r11 = t205;

    // 0x180f32e43: and r12, rsi
    r12 = t206;

    // 0x180f32e46: mov rbx, r11
    rbx = v7418;

    // 0x180f32e49: and rbx, rsi
    rbx = t207;

    // 0x180f32e4c: mov rsi, r11
    rsi = v7418;

    // 0x180f32e4f: and rsi, r14
    rsi = t208;

    // 0x180f32e52: imul rax, r9
    rax = t209;

    // 0x180f32e56: imul rcx, qword ptr [rbp - 8]
    rcx = t210;

    // 0x180f32e5f: imul r10, r13
    r10 = t211;

    // 0x180f32e63: shr r15, 0x17
    r15 = t212;

    // 0x180f32e67: shr rdx, 0x17
    rdx = t213;

    // 0x180f32e71: seta r14b
    r14 = t214;

    // 0x180f32e75: add r10, rcx
    r10 = t215;

    // 0x180f32e78: add r10, rax
    r10 = t216;

    // 0x180f32e7b: add r10, r15
    r10 = t217;

    // 0x180f32e7e: add r10, rdx
    r10 = t218;

    // 0x180f32e84: adc r10, r14
    r10 = t219;

    // 0x180f32e87: mov eax, r10d
    rax = t220;

    // 0x180f32e8a: shr eax, 0xe
    rax = t221;

    // 0x180f32e8d: and al, 0xf
    rax = t222;

    // 0x180f32e8f: lea ecx, [rax - 1]
    rcx = t223;

    // 0x180f32e92: and cl, 0x1f
    rcx = t224;

    // 0x180f32e98: setne dl
    rdx = t225;

    // 0x180f32e9d: sbb dl, 0
    rdx = t226;

    // 0x180f32ea0: shl dl, 5
    rdx = t227;

    // 0x180f32ea3: or dl, al
    rdx = t228;

    // 0x180f32ea5: mov r8, r10
    r8 = v7552;

    // 0x180f32ea8: shl r8, 0x2e
    r8 = t229;

    // 0x180f32eac: or r8, rbx
    r8 = t230;

    // 0x180f32eaf: mov cl, byte ptr [rbp - 0x48]
    rcx = t231;

    // 0x180f32eb2: shr r8, cl
    r8 = t232;

    // 0x180f32eb5: mov ecx, edx
    rcx = t233;

    // 0x180f32eb7: shr r8, cl
    r8 = t234;

    // 0x180f32eba: mov rax, qword ptr [rbp - 0x30]
    rax = v3220;

    // 0x180f32ebe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3246;

    // 0x180f32ec9: lea rdx, [r8 + r11]
    rdx = t235;

    // 0x180f32ecd: and r11, r8
    r11 = t236;

    // 0x180f32ed0: add r11, r11
    r11 = t237;

    // 0x180f32ed3: mov r15, rdx
    r15 = v7669;

    // 0x180f32ed6: sub rdx, r11
    rdx = t238;

    // 0x180f32ed9: mov rcx, rbx
    rcx = v7446;

    // 0x180f32edc: shr rbx, 0x21
    rbx = t239;

    // 0x180f32ee0: mov r11d, r10d
    r11 = t240;

    // 0x180f32ee3: shl r10d, 0xd
    r10 = t241;

    // 0x180f32ee7: or ebx, r10d
    rbx = t242;

    // 0x180f32eea: mov r10, r8
    r10 = v7656;

    // 0x180f32eed: shr r8, 0x21
    r8 = t243;

    // 0x180f32ef1: and r8d, ebx
    r8 = t244;

    // 0x180f32ef4: shr rcx, 0x22
    rcx = t245;

    // 0x180f32ef8: shl r11d, 0xc
    r11 = t246;

    // 0x180f32efc: or ecx, r11d
    rcx = t247;

    // 0x180f32f09: and r15, r9
    r15 = t248;

    // 0x180f32f0c: shr r10, 0x22
    r10 = t249;

    // 0x180f32f13: adc ecx, r10d
    rcx = t250;

    // 0x180f32f16: and rdx, r9
    rdx = t251;

    // 0x180f32f1c: sbb ecx, r8d
    rcx = t252;

    // 0x180f32f1f: mov ebx, ecx
    rbx = t252;

    // 0x180f32f21: shl rcx, 0x22
    rcx = t253;

    // 0x180f32f25: or rcx, rdx
    rcx = t254;

    // 0x180f32f28: mov r10, rcx
    r10 = v7830;

    // 0x180f32f30: and r10, rsi
    r10 = t255;

    // 0x180f32f33: mov rdx, r10
    rdx = v7841;

    // 0x180f32f36: imul rdx, r13
    rdx = t256;

    // 0x180f32f3a: shr rcx, 0x17
    rcx = t257;

    // 0x180f32f3e: and rcx, rsi
    rcx = t258;

    // 0x180f32f41: mov rsi, rcx
    rsi = v7861;

    // 0x180f32f44: imul rsi, r13
    rsi = t259;

    // 0x180f32f48: mov r12, r13
    r12 = v7356;

    // 0x180f32f4b: mov r14, rsi
    r14 = v7870;

    // 0x180f32f4e: shl r14, 0x17
    r14 = t260;

    // 0x180f32f52: mov r15, r10
    r15 = v7841;

    // 0x180f32f55: mov r9, qword ptr [rbp - 0x18]
    r9 = v5745;

    // 0x180f32f59: imul r15, r9
    r15 = t261;

    // 0x180f32f5d: mov r8, r15
    r8 = v7889;

    // 0x180f32f60: shl r8, 0x17
    r8 = t262;

    // 0x180f32f64: add r8, rdx
    r8 = t263;

    // 0x180f32f67: mov r11, r8
    r11 = v7902;

    // 0x180f32f6a: add r8, r14
    r8 = t264;

    // 0x180f32f73: and ebx, r14d
    rbx = t265;

    // 0x180f32f76: shr ebx, 0xc
    rbx = t266;

    // 0x180f32f79: imul ebx, r12d
    rbx = t267;

    // 0x180f32f7d: mov r12, qword ptr [rbp - 8]
    r12 = v5879;

    // 0x180f32f81: imul r10d, r12d
    r10 = t268;

    // 0x180f32f85: add r10d, ebx
    r10 = t269;

    // 0x180f32f88: imul ecx, r9d
    rcx = t270;

    // 0x180f32f8c: add r10d, ecx
    r10 = t271;

    // 0x180f32f8f: shr r15, 0x17
    r15 = t272;

    // 0x180f32f93: add r15d, r10d
    r15 = t273;

    // 0x180f32f96: shr rsi, 0x17
    rsi = t274;

    // 0x180f32f9a: add esi, r15d
    rsi = t275;

    // 0x180f32fa7: and r11, rcx
    r11 = t276;

    // 0x180f32faa: and r8, rcx
    r8 = t277;

    // 0x180f32fb2: seta cl
    rcx = t278;

    // 0x180f32fb8: adc ecx, esi
    rcx = t279;

    // 0x180f32fba: shl rcx, 0x2e
    rcx = t280;

    // 0x180f32fbe: or rcx, r8
    rcx = t281;

    // 0x180f32fc1: mov rdx, rcx
    rdx = v8062;

    // 0x180f32fc4: or rdi, qword ptr [rbp - 0x78]
    rdi = v2892;

    // 0x180f32fd2: imul rcx, rdx
    rcx = t282;

    // 0x180f32fd6: mov r8, rdx
    r8 = v8069;

    // 0x180f32fe7: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5100;

    // 0x180f32ff2: lea r11, [rcx + rsi]
    r11 = v8080;

    // 0x180f32ff6: add rdx, rcx
    rdx = v8080;

    // 0x180f33003: imul rcx, r8
    rcx = t283;

    // 0x180f33007: or rdi, qword ptr [rbp - 0x50]
    rdi = v8071;

    // 0x180f3300b: mov rsi, r11
    rsi = v8105;

    // 0x180f3300e: imul rsi, rdi
    rsi = v8128;

    // 0x180f33012: add rcx, rsi
    rcx = t284;

    // 0x180f33015: sub rdx, rsi
    rdx = t285;

    // 0x180f33018: sub r11, rsi
    r11 = t286;

    // 0x180f3301b: mov r10, qword ptr [rbp - 0x20]
    r10 = v4578;

    // 0x180f33023: add rcx, rdx
    rcx = v8134;

    // 0x180f33026: sub r11, rdx
    r11 = v8150;

    // 0x180f33029: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6568;

    // 0x180f33031: add r11, rcx
    r11 = v8164;

    // 0x180f33046: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5113;

    // 0x180f3304d: imul rsi, r11
    rsi = t287;

    // 0x180f33051: imul rdi, r11
    rdi = v8209;

    // 0x180f3305f: mov rcx, rdi
    rcx = v8215;

    // 0x180f33062: imul rcx, r8
    rcx = t288;

    // 0x180f33066: add rcx, rsi
    rcx = t289;

    // 0x180f33069: imul rdi, rdx
    rdi = t290;

    // 0x180f33077: imul rdx, r11
    rdx = t291;

    // 0x180f3307b: imul r11, r8
    r11 = t292;

    // 0x180f3307f: add rdx, rdi
    rdx = t293;

    // 0x180f33082: add r11, rdi
    r11 = t294;

    // 0x180f33089: add rcx, rdx
    rcx = v8227;

    // 0x180f3308c: sub r11, rdx
    r11 = v8257;

    // 0x180f33093: add r11, rcx
    r11 = v8269;

    // 0x180f3309d: mov rcx, rax
    rcx = v7667;

    // 0x180f330a0: mov r10, qword ptr [rbp - 0x118]
    r10 = v4328;

    // 0x180f330aa: add rcx, rcx
    rcx = v8312;

    // 0x180f330ad: lea rdx, [rax + r10]
    rdx = v8310;

    // 0x180f330b1: mov rsi, rdx
    rsi = v8327;

    // 0x180f330b4: sub rdx, rcx
    rdx = v8327;

    // 0x180f330b7: mov r8, rax
    r8 = v7667;

    // 0x180f330ba: mov rdi, rax
    rdi = v7667;

    // 0x180f330c1: mov rcx, r10
    rcx = v8310;

    // 0x180f330c4: shr r10, 0x21
    r10 = t295;

    // 0x180f330cb: mov r11, r10
    r11 = v8359;

    // 0x180f330ce: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2916;

    // 0x180f330d2: mov r14, qword ptr [rbp - 0x120]
    r14 = v4112;

    // 0x180f330f9: add rbx, r14
    rbx = v8370;

    // 0x180f330fc: mov rax, r13
    rax = v8378;

    // 0x180f330ff: sub rax, r14
    rax = t296;

    // 0x180f33113: and rsi, r10
    rsi = t297;

    // 0x180f3311a: shr rcx, 0x22
    rcx = t298;

    // 0x180f33121: adc ecx, edi
    rcx = t299;

    // 0x180f33123: and rdx, r10
    rdx = t300;

    // 0x180f33129: sbb ecx, r11d
    rcx = t299;

    // 0x180f3312c: mov esi, ecx
    rsi = t299;

    // 0x180f3312e: shl rcx, 0x22
    rcx = t301;

    // 0x180f33132: or rcx, rdx
    rcx = t302;

    // 0x180f3313a: and esi, eax
    rsi = t303;

    // 0x180f3313c: mov rax, rcx
    rax = v8496;

    // 0x180f33144: and rax, rdx
    rax = t304;

    // 0x180f33147: shr esi, 0xc
    rsi = t305;

    // 0x180f3314a: mov r15, qword ptr [rbp - 0x60]
    r15 = v5617;

    // 0x180f3314e: imul rsi, r15
    rsi = t306;

    // 0x180f33152: mov rdi, rax
    rdi = v8517;

    // 0x180f33155: mov r8, rax
    r8 = v8517;

    // 0x180f33158: imul rax, r12
    rax = t307;

    // 0x180f3315c: add rax, rsi
    rax = t308;

    // 0x180f3315f: shr rcx, 0x17
    rcx = t309;

    // 0x180f33163: and rcx, rdx
    rcx = t310;

    // 0x180f33166: mov rdx, rcx
    rdx = v8561;

    // 0x180f33169: imul rcx, r9
    rcx = t311;

    // 0x180f3316d: add rax, rcx
    rax = t312;

    // 0x180f33170: imul r8, r9
    r8 = t313;

    // 0x180f33174: mov r12, r8
    r12 = v8582;

    // 0x180f33177: shr r8, 0x17
    r8 = t314;

    // 0x180f3317b: add r8, rax
    r8 = t315;

    // 0x180f3317e: imul rdx, r15
    rdx = t316;

    // 0x180f33182: mov rax, rdx
    rax = v8603;

    // 0x180f33185: shr rdx, 0x17
    rdx = t317;

    // 0x180f33189: add rdx, r8
    rdx = t318;

    // 0x180f3318c: imul rdi, r15
    rdi = t319;

    // 0x180f33190: shl rax, 0x17
    rax = t320;

    // 0x180f33194: add rax, rdi
    rax = t321;

    // 0x180f33197: shl r12, 0x17
    r12 = t322;

    // 0x180f3319b: add r12, rax
    r12 = t323;

    // 0x180f3319e: mov rcx, rax
    rcx = v8635;

    // 0x180f331ab: and rcx, rax
    rcx = t324;

    // 0x180f331ae: mov rsi, r12
    rsi = v8650;

    // 0x180f331b1: and rsi, rax
    rsi = t325;

    // 0x180f331b4: mov r8, r12
    r8 = v8650;

    // 0x180f331b7: and r8, r10
    r8 = t326;

    // 0x180f331bf: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x180f331c6: mov r11, qword ptr [rbp - 0x80]
    r11 = v5441;

    // 0x180f331cd: seta al
    rax = t327;

    // 0x180f331d0: mov r9, qword ptr [rbp - 0x90]
    r9 = v6592;

    // 0x180f331de: adc rax, rdx
    rax = t328;

    // 0x180f331e1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6713;

    // 0x180f331ec: mov r11, rdi
    r11 = v8702;

    // 0x180f331ef: mov ecx, eax
    rcx = t329;

    // 0x180f331f1: shr ecx, 0xe
    rcx = t330;

    // 0x180f331f4: and cl, 0xf
    rcx = t331;

    // 0x180f331f7: lea edi, [rcx - 1]
    rdi = t332;

    // 0x180f331fa: and dil, 0x1f
    rdi = t333;

    // 0x180f33202: setne dl
    rdx = t334;

    // 0x180f33208: sbb dl, 0
    rdx = t335;

    // 0x180f3320b: shl dl, 5
    rdx = t336;

    // 0x180f3320e: or dl, cl
    rdx = t337;

    // 0x180f33210: mov r9, rax
    r9 = v8740;

    // 0x180f33213: shl r9, 0x2e
    r9 = t338;

    // 0x180f33217: or r9, rsi
    r9 = t339;

    // 0x180f3321a: mov cl, byte ptr [rbp - 0x48]
    rcx = t340;

    // 0x180f3321d: shr r9, cl
    r9 = t341;

    // 0x180f33220: mov ecx, edx
    rcx = t342;

    // 0x180f33222: shr r9, cl
    r9 = t343;

    // 0x180f33225: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6898;

    // 0x180f33230: lea rdx, [r9 + r12]
    rdx = t344;

    // 0x180f33234: and r12, r9
    r12 = t345;

    // 0x180f33237: add r12, r12
    r12 = t346;

    // 0x180f3323a: mov rdi, rdx
    rdi = v8879;

    // 0x180f3323d: sub rdx, r12
    rdx = t347;

    // 0x180f33240: mov rcx, rsi
    rcx = v8671;

    // 0x180f33243: shr rsi, 0x21
    rsi = t348;

    // 0x180f33247: mov r11d, eax
    r11 = t349;

    // 0x180f3324a: shl eax, 0xd
    rax = t350;

    // 0x180f3324d: or esi, eax
    rsi = t351;

    // 0x180f3324f: mov rax, r9
    rax = v8859;

    // 0x180f33252: shr r9, 0x21
    r9 = t352;

    // 0x180f33256: and r9d, esi
    r9 = t353;

    // 0x180f33259: shr rcx, 0x22
    rcx = t354;

    // 0x180f3325d: shl r11d, 0xc
    r11 = t355;

    // 0x180f33261: or ecx, r11d
    rcx = t356;

    // 0x180f33264: and rdi, r10
    rdi = t357;

    // 0x180f33267: shr rax, 0x22
    rax = t358;

    // 0x180f3326e: adc ecx, eax
    rcx = t359;

    // 0x180f33270: and rdx, r10
    rdx = t360;

    // 0x180f33276: sbb ecx, r9d
    rcx = t361;

    // 0x180f33279: mov r9d, ecx
    r9 = t361;

    // 0x180f3327c: shl rcx, 0x22
    rcx = t362;

    // 0x180f33280: or rcx, rdx
    rcx = t363;

    // 0x180f33283: mov r8, rcx
    r8 = v9038;

    // 0x180f3328b: and r8, rdx
    r8 = t364;

    // 0x180f3328e: mov r10, r8
    r10 = v9049;

    // 0x180f33291: mov rax, r15
    rax = v8532;

    // 0x180f33294: imul r10, r15
    r10 = t365;

    // 0x180f33298: shr rcx, 0x17
    rcx = t366;

    // 0x180f3329c: and rcx, rdx
    rcx = t367;

    // 0x180f3329f: mov rdx, rcx
    rdx = v9071;

    // 0x180f332a2: imul rdx, r15
    rdx = t368;

    // 0x180f332a6: mov r11, rdx
    r11 = v9080;

    // 0x180f332a9: shl r11, 0x17
    r11 = t369;

    // 0x180f332ad: mov rdi, r8
    rdi = v9049;

    // 0x180f332b0: mov r12, qword ptr [rbp - 0x18]
    r12 = v5745;

    // 0x180f332b4: imul rdi, r12
    rdi = t370;

    // 0x180f332b8: mov rsi, rdi
    rsi = v9097;

    // 0x180f332bb: shl rsi, 0x17
    rsi = t371;

    // 0x180f332bf: add rsi, r10
    rsi = t372;

    // 0x180f332c2: mov r15, rsi
    r15 = v9110;

    // 0x180f332c5: add rsi, r11
    rsi = t373;

    // 0x180f332ce: and r9d, r11d
    r9 = t374;

    // 0x180f332d1: shr r9d, 0xc
    r9 = t375;

    // 0x180f332d5: imul r9d, eax
    r9 = t376;

    // 0x180f332d9: mov r11, rax
    r11 = v9058;

    // 0x180f332dc: imul r8d, dword ptr [rbp - 8]
    r8 = t377;

    // 0x180f332e1: add r8d, r9d
    r8 = t378;

    // 0x180f332e4: imul ecx, r12d
    rcx = t379;

    // 0x180f332e8: add r8d, ecx
    r8 = t380;

    // 0x180f332eb: shr rdi, 0x17
    rdi = t381;

    // 0x180f332ef: add edi, r8d
    rdi = t382;

    // 0x180f332f2: shr rdx, 0x17
    rdx = t383;

    // 0x180f332f6: add edx, edi
    rdx = t384;

    // 0x180f33302: and r15, rcx
    r15 = t385;

    // 0x180f33305: and rsi, rcx
    rsi = t386;

    // 0x180f3330d: seta cl
    rcx = t387;

    // 0x180f33313: adc ecx, edx
    rcx = t388;

    // 0x180f33315: shl rcx, 0x2e
    rcx = t389;

    // 0x180f33319: or rcx, rsi
    rcx = t390;

    // 0x180f3332a: imul r15, rcx
    r15 = t391;

    // 0x180f3332e: add r15, qword ptr [rbp - 0x30]
    r15 = t392;

    // 0x180f3333c: imul r14, rax
    r14 = t393;

    // 0x180f33345: sub r13, r15
    r13 = v8378;

    // 0x180f33348: add r15, rbx
    r15 = v8388;

    // 0x180f3334b: add r14, r13
    r14 = v9304;

    // 0x180f33353: sub r13, r14
    r13 = v9312;

    // 0x180f33356: add r15, r14
    r15 = v9320;

    // 0x180f3335e: add r15, r13
    r15 = v9348;

    // 0x180f3336f: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5126;

    // 0x180f33376: imul rax, r14
    rax = t394;

    // 0x180f3337a: mov r9, qword ptr [rbp - 0x128]
    r9 = v5210;

    // 0x180f33381: mov rcx, r9
    rcx = v9378;

    // 0x180f33387: add rcx, rcx
    rcx = v9382;

    // 0x180f3338a: lea rdx, [r9 + rax]
    rdx = v9374;

    // 0x180f3338e: mov rsi, rdx
    rsi = v9397;

    // 0x180f33391: sub rdx, rcx
    rdx = v9397;

    // 0x180f33394: mov rbx, r9
    rbx = v9378;

    // 0x180f33397: mov r8, r9
    r8 = v9378;

    // 0x180f3339e: mov rcx, rax
    rcx = v9374;

    // 0x180f333a1: shr rax, 0x21
    rax = t395;

    // 0x180f333a8: mov r10, qword ptr [rbp - 0x58]
    r10 = v2916;

    // 0x180f333c2: add r10, r14
    r10 = v9372;

    // 0x180f333c9: mov r10, r9
    r10 = v9444;

    // 0x180f333cc: sub r10, r14
    r10 = t396;

    // 0x180f333e3: and rsi, rdi
    rsi = t397;

    // 0x180f333ea: shr rcx, 0x22
    rcx = t398;

    // 0x180f333f1: adc ecx, r8d
    rcx = t399;

    // 0x180f333f4: and rdx, rdi
    rdx = t400;

    // 0x180f333fa: sbb ecx, eax
    rcx = t399;

    // 0x180f333fc: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2673;

    // 0x180f33403: mov rax, qword ptr [rbp - 0x98]
    rax = v7173;

    // 0x180f33411: mov r8d, ecx
    r8 = t399;

    // 0x180f33414: shl rcx, 0x22
    rcx = t401;

    // 0x180f33418: or rcx, rdx
    rcx = t402;

    // 0x180f3341b: mov rax, rcx
    rax = v9586;

    // 0x180f33423: and rax, rdx
    rax = t403;

    // 0x180f33426: mov rdi, rax
    rdi = v9597;

    // 0x180f33429: imul rdi, r11
    rdi = t404;

    // 0x180f3342d: shr rcx, 0x17
    rcx = t405;

    // 0x180f33431: and rcx, rdx
    rcx = t406;

    // 0x180f33434: mov rbx, rcx
    rbx = v9617;

    // 0x180f33437: imul rbx, r11
    rbx = t407;

    // 0x180f3343b: mov r14, rbx
    r14 = v9626;

    // 0x180f3343e: shl r14, 0x17
    r14 = t408;

    // 0x180f33442: mov r13, rax
    r13 = v9597;

    // 0x180f33445: mov rdx, r12
    rdx = v9095;

    // 0x180f33448: imul r13, r12
    r13 = t409;

    // 0x180f3344c: mov r12, r13
    r12 = v9643;

    // 0x180f3344f: shl r12, 0x17
    r12 = t410;

    // 0x180f33453: add r12, rdi
    r12 = t411;

    // 0x180f33456: mov rsi, r12
    rsi = v9656;

    // 0x180f33459: add r12, r14
    r12 = t412;

    // 0x180f33462: and r8d, r14d
    r8 = t413;

    // 0x180f33465: shr r8d, 0xc
    r8 = t414;

    // 0x180f33469: imul r8, r11
    r8 = t415;

    // 0x180f3346d: imul rax, qword ptr [rbp - 8]
    rax = t416;

    // 0x180f33472: add rax, r8
    rax = t417;

    // 0x180f33475: imul rcx, rdx
    rcx = t418;

    // 0x180f33479: add rax, rcx
    rax = t419;

    // 0x180f3347c: shr rbx, 0x17
    rbx = t420;

    // 0x180f33480: add rbx, rax
    rbx = t421;

    // 0x180f33483: shr r13, 0x17
    r13 = t422;

    // 0x180f33487: add r13, rbx
    r13 = t423;

    // 0x180f33494: and rsi, rax
    rsi = t424;

    // 0x180f33497: mov r8, r12
    r8 = v9666;

    // 0x180f3349a: and r8, rax
    r8 = t425;

    // 0x180f334a2: seta al
    rax = t426;

    // 0x180f334a8: adc rax, r13
    rax = t427;

    // 0x180f334ab: mov edx, eax
    rdx = t428;

    // 0x180f334ad: shr edx, 0xe
    rdx = t429;

    // 0x180f334b0: and dl, 0xf
    rdx = t430;

    // 0x180f334b3: mov r13, rax
    r13 = v9793;

    // 0x180f334b6: shl r13, 0x2e
    r13 = t431;

    // 0x180f334ba: or r13, r8
    r13 = t432;

    // 0x180f334bd: mov cl, byte ptr [rbp - 0x48]
    rcx = t433;

    // 0x180f334c0: shr r13, cl
    r13 = t434;

    // 0x180f334c3: mov ecx, edx
    rcx = t435;

    // 0x180f334c5: shr r13, cl
    r13 = t436;

    // 0x180f334c8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8186;

    // 0x180f334d3: lea rdx, [r12 + r13]
    rdx = t437;

    // 0x180f334d7: and r12, r13
    r12 = t438;

    // 0x180f334da: add r12, r12
    r12 = t439;

    // 0x180f334dd: mov rsi, rdx
    rsi = v9867;

    // 0x180f334e0: sub rdx, r12
    rdx = t440;

    // 0x180f334e3: mov rcx, r8
    rcx = v9761;

    // 0x180f334e6: shr r8, 0x21
    r8 = t441;

    // 0x180f334ea: mov ebx, eax
    rbx = t442;

    // 0x180f334ec: shl eax, 0xd
    rax = t443;

    // 0x180f334ef: or r8d, eax
    r8 = t444;

    // 0x180f334f2: mov rax, r13
    rax = v9847;

    // 0x180f334f5: mov r14, r13
    r14 = v9847;

    // 0x180f334f8: shr r13, 0x21
    r13 = t445;

    // 0x180f334fc: and r13d, r8d
    r13 = t446;

    // 0x180f334ff: shr rcx, 0x22
    rcx = t447;

    // 0x180f33503: shl ebx, 0xc
    rbx = t448;

    // 0x180f33506: or ecx, ebx
    rcx = t449;

    // 0x180f33512: and rax, r8
    rax = t450;

    // 0x180f33515: and rsi, r8
    rsi = t451;

    // 0x180f33518: shr r14, 0x22
    r14 = t452;

    // 0x180f3351f: adc ecx, r14d
    rcx = t453;

    // 0x180f33522: and rdx, r8
    rdx = t454;

    // 0x180f33528: sbb ecx, r13d
    rcx = t455;

    // 0x180f33530: and esi, ecx
    rsi = t456;

    // 0x180f33532: shl rcx, 0x22
    rcx = t457;

    // 0x180f33536: or rcx, rdx
    rcx = t458;

    // 0x180f33539: mov rdx, rcx
    rdx = v10045;

    // 0x180f33541: and rdx, rax
    rdx = t459;

    // 0x180f33544: shr rcx, 0x17
    rcx = t460;

    // 0x180f33548: and rcx, rax
    rcx = t461;

    // 0x180f3354b: mov rax, rdx
    rax = v10056;

    // 0x180f3354e: imul rax, r11
    rax = t462;

    // 0x180f33552: shr esi, 0xc
    rsi = t463;

    // 0x180f33555: imul esi, r11d
    rsi = t464;

    // 0x180f33559: mov r13d, esi
    r13 = t464;

    // 0x180f3355c: imul r11, rcx
    r11 = t465;

    // 0x180f33560: mov r8, qword ptr [rbp - 0x18]
    r8 = v5745;

    // 0x180f33564: imul ecx, r8d
    rcx = t466;

    // 0x180f33568: imul r8, rdx
    r8 = t467;

    // 0x180f3356c: mov rbx, r8
    rbx = v10109;

    // 0x180f3356f: shl rbx, 0x17
    rbx = t468;

    // 0x180f33573: mov rsi, r11
    rsi = v10098;

    // 0x180f33576: shl rsi, 0x17
    rsi = t469;

    // 0x180f3357a: add rsi, rax
    rsi = t470;

    // 0x180f3357d: mov r12, rsi
    r12 = v10131;

    // 0x180f33580: add rsi, rbx
    rsi = t471;

    // 0x180f3358d: and r12, rdi
    r12 = t472;

    // 0x180f33590: and rsi, rdi
    rsi = t473;

    // 0x180f33593: imul edx, dword ptr [rbp - 8]
    rdx = t474;

    // 0x180f33597: add edx, r13d
    rdx = t475;

    // 0x180f3359a: add edx, ecx
    rdx = t476;

    // 0x180f3359c: shr r8, 0x17
    r8 = t477;

    // 0x180f335a0: add r8d, edx
    r8 = t478;

    // 0x180f335a3: shr r11, 0x17
    r11 = t479;

    // 0x180f335a7: add r11d, r8d
    r11 = t480;

    // 0x180f335af: seta cl
    rcx = t481;

    // 0x180f335b2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8289;

    // 0x180f335c3: adc ecx, r11d
    rcx = t482;

    // 0x180f335cd: mov r12, r10
    r12 = v9562;

    // 0x180f335d0: shl rcx, 0x2e
    rcx = t483;

    // 0x180f335d4: or rcx, rsi
    rcx = t484;

    // 0x180f335e1: imul rax, rcx
    rax = t485;

    // 0x180f335e5: add rax, qword ptr [rbp - 0xa8]
    rax = t486;

    // 0x180f335ec: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5126;

    // 0x180f335fd: imul rdx, rsi
    rdx = t487;

    // 0x180f33601: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4256;

    // 0x180f33609: sub r9, rax
    r9 = v9444;

    // 0x180f3360c: add rax, qword ptr [rbp - 0x30]
    rax = v9452;

    // 0x180f33610: add rdx, r9
    rdx = v10312;

    // 0x180f33613: mov r15, qword ptr [rbp - 0x20]
    r15 = v4578;

    // 0x180f3361b: sub r9, rdx
    r9 = v10322;

    // 0x180f3361e: add rax, rdx
    rax = v10330;

    // 0x180f33621: mov r14, qword ptr [rbp - 0x10]
    r14 = v6568;

    // 0x180f33629: add rax, r9
    rax = v10360;

    // 0x180f33633: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2916;

    // 0x180f33637: mov rdx, rbx
    rdx = v10393;

    // 0x180f3363a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5141;

    // 0x180f3366b: imul rdx, qword ptr [rbp - 0x38]
    rdx = t488;

    // 0x180f33670: mov rsi, rax
    rsi = v10411;

    // 0x180f33676: add rdx, rsi
    rdx = t489;

    // 0x180f33679: add r9, r8
    r9 = v10397;

    // 0x180f3367c: mov r10, r9
    r10 = v10439;

    // 0x180f33691: mov r9, rdi
    r9 = v10316;

    // 0x180f33694: sub rax, rdx
    rax = v10411;

    // 0x180f33697: add rdx, r10
    rdx = v10447;

    // 0x180f3369a: add rsi, rax
    rsi = v10451;

    // 0x180f336a1: sub rax, rsi
    rax = v10461;

    // 0x180f336a4: add rdx, rsi
    rdx = v10469;

    // 0x180f336a7: mov r10, r14
    r10 = v10368;

    // 0x180f336ae: add rdx, rax
    rdx = v10497;

    // 0x180f336b9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6753;

    // 0x180f336bd: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5154;

    // 0x180f336c4: sub rsi, rdx
    rsi = t490;

    // 0x180f336c7: mov rax, qword ptr [rbp - 0xa0]
    rax = v6783;

    // 0x180f336ce: or rax, r14
    rax = v10368;

    // 0x180f336d5: add rax, rdx
    rax = v10530;

    // 0x180f336e0: mov rax, qword ptr [rbp - 0x158]
    rax = v4500;

    // 0x180f336e7: or rax, qword ptr [rbp - 0x168]
    rax = t491;

    // 0x180f336ee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6637;

    // 0x180f336f2: mov r14, qword ptr [rbp - 0x70]
    r14 = v5252;

    // 0x180f336f6: or rdx, r14
    rdx = v10583;

    // 0x180f336f9: or rdx, rax
    rdx = t492;

    // 0x180f336fc: or rdx, qword ptr [rbp - 0x160]
    rdx = t493;

    // 0x180f3370d: imul rax, rdx
    rax = t494;

    // 0x180f3371b: add rdx, rax
    rdx = t495;

    // 0x180f3371e: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t496;

    // 0x180f3372e: mov rax, qword ptr [rbp - 0x178]
    rax = v3745;

    // 0x180f33740: mov rdx, rax
    rdx = v10648;

    // 0x180f33751: mov rsi, rbx
    rsi = v10393;

    // 0x180f33754: mov r8, qword ptr [rbp - 0x130]
    r8 = v4743;

    // 0x180f3376d: mov rdi, rdx
    rdi = v10674;

    // 0x180f33770: sub rdi, r8
    rdi = v10678;

    // 0x180f33773: add rax, rdi
    rax = v10660;

    // 0x180f33784: add rsi, r8
    rsi = v10666;

    // 0x180f3378f: sub rdx, rax
    rdx = v10674;

    // 0x180f33792: add r8, rdx
    r8 = v10718;

    // 0x180f33799: sub rdx, r8
    rdx = v10718;

    // 0x180f337a0: add rax, rsi
    rax = v10702;

    // 0x180f337a3: add rax, r8
    rax = v10734;

    // 0x180f337a6: add rax, rdx
    rax = v10746;

    // 0x180f337bb: imul rax, rcx
    rax = t497;

    // 0x180f337c9: imul rdx, rcx
    rdx = t498;

    // 0x180f337cd: add rdx, qword ptr [rbp - 0x140]
    rdx = t499;

    // 0x180f337d4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6691;

    // 0x180f337db: imul rdx, rsi
    rdx = v10797;

    // 0x180f337df: add rdx, rax
    rdx = t500;

    // 0x180f337f4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9270;

    // 0x180f337f8: imul rax, rdx
    rax = t501;

    // 0x180f33806: imul rcx, rdx
    rcx = t502;

    // 0x180f3380a: add rcx, qword ptr [rbp - 0x148]
    rcx = v10840;

    // 0x180f33811: imul rcx, rsi
    rcx = v10844;

    // 0x180f33815: add rcx, rax
    rcx = t503;

    // 0x180f3382a: add rax, qword ptr [rbp - 0x170]
    rax = t504;

    // 0x180f3383b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5059;

    // 0x180f33856: sub rsi, rcx
    rsi = v10887;

    // 0x180f33859: add rax, rsi
    rax = t505;

    // 0x180f33867: sub rsi, rax
    rsi = v10927;

    // 0x180f33877: add rax, rcx
    rax = v10897;

    // 0x180f33884: add rcx, rax
    rcx = v10965;

    // 0x180f3388b: add rcx, rdi
    rcx = v10967;

    // 0x180f338b0: mov rdi, rbx
    rdi = v10393;

    // 0x180f338cb: add rax, rdi
    rax = v11030;

    // 0x180f338d8: sub rdi, rax
    rdi = v11026;

    // 0x180f338e5: add rcx, rdi
    rcx = v11060;

    // 0x180f338ec: sub rdi, rcx
    rdi = v11052;

    // 0x180f338f9: add rdx, rdi
    rdx = v11082;

    // 0x180f33904: sub rdi, rdx
    rdi = v11074;

    // 0x180f33911: add rsi, rdi
    rsi = v11104;

    // 0x180f3391c: sub rdi, rsi
    rdi = v11096;

    // 0x180f3391f: mov r8, rdi
    r8 = v11118;

    // 0x180f3392c: add rdi, r8
    rdi = v11128;

    // 0x180f33933: add rax, qword ptr [rbp - 0x188]
    rax = v2942;

    // 0x180f3393a: add rax, rcx
    rax = v11142;

    // 0x180f3393d: add rax, rdx
    rax = v11150;

    // 0x180f33940: add rax, rsi
    rax = v11158;

    // 0x180f33943: add rax, rdi
    rax = v11166;

    // 0x180f3395e: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v10278;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8719;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8748;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8866;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9564;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9854;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10237;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9360;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10374;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10511;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10555;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10624;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10766;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10811;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10856;

    // 0x180198963: mov rdi, rcx
    rdi = v11240;

    // 0x180198970: mov r8, rcx
    r8 = v11240;

    // 0x180198973: imul r8, rax
    r8 = t506;

    // 0x180198977: mov r14, r8
    r14 = v11378;

    // 0x18019897a: shr r14, 0x20
    r14 = t507;

    // 0x18019897e: mov rcx, r8
    rcx = v11378;

    // 0x180198981: shr rcx, 0x3c
    rcx = t508;

    // 0x180198985: shr r14, cl
    r14 = t509;

    // 0x180198988: mov rsi, rdx
    rsi = v11242;

    // 0x18019898b: xor r14, r8
    r14 = t510;

    // 0x18019898e: imul r14, rax
    r14 = t511;

    // 0x180198992: xor r14, rdi
    r14 = t512;

    // 0x18019899f: imul rax, r14
    rax = t513;

    // 0x1801989aa: neg rax
    rax = t514;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t515;

    // 0x1801989c6: neg rax
    rax = t516;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t517;

    // 0x1801989e2: neg rax
    rax = t518;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t519;

    // 0x180198a01: xor r8, rdi
    r8 = t520;

    // 0x180198a04: xor r8, rax
    r8 = t521;

    // 0x180198a11: imul rax, r14
    rax = t522;

    // 0x180198a1c: sub r9, rax
    r9 = t523;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t524;
    *(uint8_t*)0x7fff001fee4e = t525;
    *(uint8_t*)0x7fff001fee4d = t526;
    *(uint8_t*)0x7fff001fee4c = t527;
    *(uint8_t*)0x7fff001fee4b = t528;
    *(uint8_t*)0x7fff001fee4a = t529;
    *(uint8_t*)0x7fff001fee49 = t530;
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
    *(uint8_t*)0x7fff001fee7f = t531;
    *(uint8_t*)0x7fff001fee7e = t532;
    *(uint8_t*)0x7fff001fee7d = t533;
    *(uint8_t*)0x7fff001fee7c = t534;
    *(uint8_t*)0x7fff001fee7b = t535;
    *(uint8_t*)0x7fff001fee7a = t536;
    *(uint8_t*)0x7fff001fee79 = t537;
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
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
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
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t552;
    *(uint8_t*)0x7fff001feec6 = t553;
    *(uint8_t*)0x7fff001feec5 = t554;
    *(uint8_t*)0x7fff001feec4 = t555;
    *(uint8_t*)0x7fff001feec3 = t556;
    *(uint8_t*)0x7fff001feec2 = t557;
    *(uint8_t*)0x7fff001feec1 = t558;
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
    *(uint8_t*)0x7fff001feee7 = t559;
    *(uint8_t*)0x7fff001feee6 = t560;
    *(uint8_t*)0x7fff001feee5 = t561;
    *(uint8_t*)0x7fff001feee4 = t562;
    *(uint8_t*)0x7fff001feee3 = t563;
    *(uint8_t*)0x7fff001feee2 = t564;
    *(uint8_t*)0x7fff001feee1 = t565;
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
    *(uint8_t*)0x7fff001feeff = t566;
    *(uint8_t*)0x7fff001feefe = t567;
    *(uint8_t*)0x7fff001feefd = t568;
    *(uint8_t*)0x7fff001feefc = t569;
    *(uint8_t*)0x7fff001feefb = t570;
    *(uint8_t*)0x7fff001feefa = t571;
    *(uint8_t*)0x7fff001feef9 = t572;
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
    *(uint8_t*)0x7fff001fef0f = t573;
    *(uint8_t*)0x7fff001fef0e = t574;
    *(uint8_t*)0x7fff001fef0d = t575;
    *(uint8_t*)0x7fff001fef0c = t576;
    *(uint8_t*)0x7fff001fef0b = t577;
    *(uint8_t*)0x7fff001fef0a = t578;
    *(uint8_t*)0x7fff001fef09 = t579;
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
    *(uint8_t*)0x7fff001fef37 = t580;
    *(uint8_t*)0x7fff001fef36 = t581;
    *(uint8_t*)0x7fff001fef35 = t582;
    *(uint8_t*)0x7fff001fef34 = t583;
    *(uint8_t*)0x7fff001fef33 = t584;
    *(uint8_t*)0x7fff001fef32 = t585;
    *(uint8_t*)0x7fff001fef31 = t586;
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
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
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
    *(uint8_t*)0x7fff001fef7f = t594;
    *(uint8_t*)0x7fff001fef7e = t595;
    *(uint8_t*)0x7fff001fef7d = t596;
    *(uint8_t*)0x7fff001fef7c = t597;
    *(uint8_t*)0x7fff001fef7b = t598;
    *(uint8_t*)0x7fff001fef7a = t599;
    *(uint8_t*)0x7fff001fef79 = t600;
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
    *(uint8_t*)0x7fff001fefbf = t601;
    *(uint8_t*)0x7fff001fefbe = t602;
    *(uint8_t*)0x7fff001fefbd = t603;
    *(uint8_t*)0x7fff001fefbc = t604;
    *(uint8_t*)0x7fff001fefbb = t605;
    *(uint8_t*)0x7fff001fefba = t606;
    *(uint8_t*)0x7fff001fefb9 = t607;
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

    // 0x180393375: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a47a93: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a47aa4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f3202a: push rbp
    *(uint8_t*)0x7fff001fee37 = t601;
    *(uint8_t*)0x7fff001fee36 = t602;
    *(uint8_t*)0x7fff001fee35 = t603;
    *(uint8_t*)0x7fff001fee34 = t604;
    *(uint8_t*)0x7fff001fee33 = t605;
    *(uint8_t*)0x7fff001fee32 = t606;
    *(uint8_t*)0x7fff001fee31 = t607;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f32078: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd642f8e147649314;

    // 0x180f3208d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf77bdf0a2b362040;

    // 0x180f32096: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180f320a5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf77bdf0a2b36203f;

    // 0x180f320a8: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x180f320af: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2892;

    // 0x180f320ce: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2916;

    // 0x180f320d7: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v2942;

    // 0x180f320e2: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t608;
    *(uint8_t*)0x7fff001fee2e = t609;
    *(uint8_t*)0x7fff001fee2d = t610;
    *(uint8_t*)0x7fff001fee2c = t611;
    *(uint8_t*)0x7fff001fee2b = t612;
    *(uint8_t*)0x7fff001fee2a = t613;
    *(uint8_t*)0x7fff001fee29 = t614;
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x180f32107: cmp rsi, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x180f3210a: mov ecx, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x180f3210d: adc ecx, 0
    *(bytes<0>*)<sym> = t617;

    // 0x180f32117: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t618;
    *(uint8_t*)0x7fff001fee1e = t619;
    *(uint8_t*)0x7fff001fee1d = t620;
    *(uint8_t*)0x7fff001fee1c = t621;
    *(uint8_t*)0x7fff001fee1b = t622;
    *(uint8_t*)0x7fff001fee1a = t623;
    *(uint8_t*)0x7fff001fee19 = t624;
    *(uint64_t*)0x7fff001fee18 = v3040;

    // 0x180f32125: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t625;
    *(uint8_t*)0x7fff001fedee = t626;
    *(uint8_t*)0x7fff001feded = t627;
    *(uint8_t*)0x7fff001fedec = t628;
    *(uint8_t*)0x7fff001fedeb = t629;
    *(uint8_t*)0x7fff001fedea = t630;
    *(uint8_t*)0x7fff001fede9 = t631;
    *(uint64_t*)0x7fff001fede8 = v3068;

    // 0x180f3212d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t632;
    *(uint8_t*)0x7fff001fedce = t633;
    *(uint8_t*)0x7fff001fedcd = t634;
    *(uint8_t*)0x7fff001fedcc = t635;
    *(uint8_t*)0x7fff001fedcb = t636;
    *(uint8_t*)0x7fff001fedca = t637;
    *(uint8_t*)0x7fff001fedc9 = t638;
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x180f32134: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t639;

    // 0x180f32138: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t640;
    *(uint8_t*)0x7fff001fed9e = t641;
    *(uint8_t*)0x7fff001fed9d = t642;
    *(uint8_t*)0x7fff001fed9c = t643;
    *(uint8_t*)0x7fff001fed9b = t644;
    *(uint8_t*)0x7fff001fed9a = t645;
    *(uint8_t*)0x7fff001fed99 = t646;
    *(uint64_t*)0x7fff001fed98 = v3006;

    // 0x180f3213f: mov esi, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x180f32142: adc esi, 0
    *(bytes<0>*)<sym> = t647;

    // 0x180f3214c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t648;
    *(uint8_t*)0x7fff001fedc6 = t649;
    *(uint8_t*)0x7fff001fedc5 = t650;
    *(uint8_t*)0x7fff001fedc4 = t651;
    *(uint8_t*)0x7fff001fedc3 = t652;
    *(uint8_t*)0x7fff001fedc2 = t653;
    *(uint8_t*)0x7fff001fedc1 = t654;
    *(uint64_t*)0x7fff001fedc0 = v3141;

    // 0x180f3215a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t655;
    *(uint8_t*)0x7fff001fee26 = t656;
    *(uint8_t*)0x7fff001fee25 = t657;
    *(uint8_t*)0x7fff001fee24 = t658;
    *(uint8_t*)0x7fff001fee23 = t659;
    *(uint8_t*)0x7fff001fee22 = t660;
    *(uint8_t*)0x7fff001fee21 = t661;
    *(uint64_t*)0x7fff001fee20 = v3169;

    // 0x180f32165: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t662;

    // 0x180f32169: mov edx, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x180f3216c: adc edx, 0
    *(bytes<0>*)<sym> = t663;

    // 0x180f32176: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t664;
    *(uint8_t*)0x7fff001fee06 = t665;
    *(uint8_t*)0x7fff001fee05 = t666;
    *(uint8_t*)0x7fff001fee04 = t667;
    *(uint8_t*)0x7fff001fee03 = t668;
    *(uint8_t*)0x7fff001fee02 = t669;
    *(uint8_t*)0x7fff001fee01 = t670;
    *(uint64_t*)0x7fff001fee00 = v3220;

    // 0x180f32181: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t671;
    *(uint8_t*)0x7fff001fed8e = t672;
    *(uint8_t*)0x7fff001fed8d = t673;
    *(uint8_t*)0x7fff001fed8c = t674;
    *(uint8_t*)0x7fff001fed8b = t675;
    *(uint8_t*)0x7fff001fed8a = t676;
    *(uint8_t*)0x7fff001fed89 = t677;
    *(uint64_t*)0x7fff001fed88 = v3246;

    // 0x180f322b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1022e15f307f8cbd;

    // 0x180f32305: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f32326: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x3;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v3712;

    // 0x180f32331: cmp edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f3233c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x3f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v3745;

    // 0x180f32362: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180f3245b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t678;
    *(uint8_t*)0x7fff001fed16 = t679;
    *(uint8_t*)0x7fff001fed15 = t680;
    *(uint8_t*)0x7fff001fed14 = t681;
    *(uint8_t*)0x7fff001fed13 = t682;
    *(uint8_t*)0x7fff001fed12 = t683;
    *(uint8_t*)0x7fff001fed11 = t684;
    *(uint64_t*)0x7fff001fed10 = v4112;

    // 0x180f324dd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4256;

    // 0x180f3250a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4313;

    // 0x180f32555: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4402;

    // 0x180f32569: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t685;
    *(uint8_t*)0x7fff001fed1e = t686;
    *(uint8_t*)0x7fff001fed1d = t687;
    *(uint8_t*)0x7fff001fed1c = t688;
    *(uint8_t*)0x7fff001fed1b = t689;
    *(uint8_t*)0x7fff001fed1a = t690;
    *(uint8_t*)0x7fff001fed19 = t691;
    *(uint64_t*)0x7fff001fed18 = v4328;

    // 0x180f325a4: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4500;

    // 0x180f325e0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4578;

    // 0x180f325ee: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t692;
    *(uint8_t*)0x7fff001fecc6 = t693;
    *(uint8_t*)0x7fff001fecc5 = t694;
    *(uint8_t*)0x7fff001fecc4 = t695;
    *(uint8_t*)0x7fff001fecc3 = t696;
    *(uint8_t*)0x7fff001fecc2 = t697;
    *(uint8_t*)0x7fff001fecc1 = t698;
    *(uint64_t*)0x7fff001fecc0 = v4607;

    // 0x180f325f8: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4175;

    // 0x180f325ff: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4288;

    // 0x180f3261a: mov eax, edx
    *(bytes<0>*)<sym> = t699;

    // 0x180f32623: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4691;

    // 0x180f3263b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4716;

    // 0x180f32703: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4945;

    // 0x180f32722: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4743;

    // 0x180f32758: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd58a6fee776a8fd7;

    // 0x180f32765: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x7e;
    *(uint8_t*)0x7fff001fecfe = 0xa2;
    *(uint8_t*)0x7fff001fecfd = 0x4a;
    *(uint8_t*)0x7fff001fecfc = 0x4c;
    *(uint8_t*)0x7fff001fecfb = 0xd4;
    *(uint8_t*)0x7fff001fecfa = 0x58;
    *(uint8_t*)0x7fff001fecf9 = 0x28;
    *(uint64_t*)0x7fff001fecf8 = v5059;

    // 0x180f32774: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t700;
    *(uint8_t*)0x7fff001fed86 = t701;
    *(uint8_t*)0x7fff001fed85 = t702;
    *(uint8_t*)0x7fff001fed84 = t703;
    *(uint8_t*)0x7fff001fed83 = t704;
    *(uint8_t*)0x7fff001fed82 = t705;
    *(uint8_t*)0x7fff001fed81 = t706;
    *(uint64_t*)0x7fff001fed80 = v5074;

    // 0x180f3277f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t707;
    *(uint8_t*)0x7fff001fed96 = t708;
    *(uint8_t*)0x7fff001fed95 = t709;
    *(uint8_t*)0x7fff001fed94 = t710;
    *(uint8_t*)0x7fff001fed93 = t711;
    *(uint8_t*)0x7fff001fed92 = t712;
    *(uint8_t*)0x7fff001fed91 = t713;
    *(uint64_t*)0x7fff001fed90 = v5087;

    // 0x180f3278d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5100;

    // 0x180f3279b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t714;
    *(uint8_t*)0x7fff001fed7e = t715;
    *(uint8_t*)0x7fff001fed7d = t716;
    *(uint8_t*)0x7fff001fed7c = t717;
    *(uint8_t*)0x7fff001fed7b = t718;
    *(uint8_t*)0x7fff001fed7a = t719;
    *(uint8_t*)0x7fff001fed79 = t720;
    *(uint64_t*)0x7fff001fed78 = v5113;

    // 0x180f327a9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t721;
    *(uint8_t*)0x7fff001fed4e = t722;
    *(uint8_t*)0x7fff001fed4d = t723;
    *(uint8_t*)0x7fff001fed4c = t724;
    *(uint8_t*)0x7fff001fed4b = t725;
    *(uint8_t*)0x7fff001fed4a = t726;
    *(uint8_t*)0x7fff001fed49 = t727;
    *(uint64_t*)0x7fff001fed48 = v5126;

    // 0x180f327be: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v5141;

    // 0x180f327cc: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t728;
    *(uint8_t*)0x7fff001fed6e = t729;
    *(uint8_t*)0x7fff001fed6d = t730;
    *(uint8_t*)0x7fff001fed6c = t731;
    *(uint8_t*)0x7fff001fed6b = t732;
    *(uint8_t*)0x7fff001fed6a = t733;
    *(uint8_t*)0x7fff001fed69 = t734;
    *(uint64_t*)0x7fff001fed68 = v5154;

    // 0x180f327da: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t735;
    *(uint8_t*)0x7fff001fed66 = t736;
    *(uint8_t*)0x7fff001fed65 = t737;
    *(uint8_t*)0x7fff001fed64 = t738;
    *(uint8_t*)0x7fff001fed63 = t739;
    *(uint8_t*)0x7fff001fed62 = t740;
    *(uint8_t*)0x7fff001fed61 = t741;
    *(uint64_t*)0x7fff001fed60 = v5167;

    // 0x180f327e8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t742;
    *(uint8_t*)0x7fff001fecf6 = t743;
    *(uint8_t*)0x7fff001fecf5 = t744;
    *(uint8_t*)0x7fff001fecf4 = t745;
    *(uint8_t*)0x7fff001fecf3 = t746;
    *(uint8_t*)0x7fff001fecf2 = t747;
    *(uint8_t*)0x7fff001fecf1 = t748;
    *(uint64_t*)0x7fff001fecf0 = v5180;

    // 0x180f327f6: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5193;

    // 0x180f32809: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5210;

    // 0x180f3281c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5227;

    // 0x180f32843: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5252;

    // 0x180f32873: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x56;
    *(uint8_t*)0x7fff001fece6 = 0x51;
    *(uint8_t*)0x7fff001fece5 = 0xa1;
    *(uint8_t*)0x7fff001fece4 = 0x8e;
    *(uint8_t*)0x7fff001fece3 = 0x3e;
    *(uint8_t*)0x7fff001fece2 = 0x5d;
    *(uint8_t*)0x7fff001fece1 = 0x4d;
    *(uint64_t*)0x7fff001fece0 = v5321;

    // 0x180f328c2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x78;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0xa;
    *(uint8_t*)0x7fff001fedb4 = 0x9b;
    *(uint8_t*)0x7fff001fedb3 = 0x13;
    *(uint8_t*)0x7fff001fedb2 = 0x7;
    *(uint8_t*)0x7fff001fedb1 = 0xf;
    *(uint64_t*)0x7fff001fedb0 = v5441;

    // 0x180f328df: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5468;

    // 0x180f32928: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t749;
    *(uint8_t*)0x7fff001fedf6 = t750;
    *(uint8_t*)0x7fff001fedf5 = t751;
    *(uint8_t*)0x7fff001fedf4 = t752;
    *(uint8_t*)0x7fff001fedf3 = t753;
    *(uint8_t*)0x7fff001fedf2 = t754;
    *(uint8_t*)0x7fff001fedf1 = t755;
    *(uint64_t*)0x7fff001fedf0 = v5072;

    // 0x180f3292f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t756;
    *(uint8_t*)0x7fff001fee26 = t757;
    *(uint8_t*)0x7fff001fee25 = t758;
    *(uint8_t*)0x7fff001fee24 = t759;
    *(uint8_t*)0x7fff001fee23 = t760;
    *(uint8_t*)0x7fff001fee22 = t761;
    *(uint8_t*)0x7fff001fee21 = t762;
    *(uint64_t*)0x7fff001fee20 = v5573;

    // 0x180f32939: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t763;
    *(uint8_t*)0x7fff001fee0e = t764;
    *(uint8_t*)0x7fff001fee0d = t765;
    *(uint8_t*)0x7fff001fee0c = t766;
    *(uint8_t*)0x7fff001fee0b = t767;
    *(uint8_t*)0x7fff001fee0a = t768;
    *(uint8_t*)0x7fff001fee09 = t769;
    *(uint64_t*)0x7fff001fee08 = v5594;

    // 0x180f32961: cmp rsi, r8
    *(bytes<0>*)<sym> = t770;

    // 0x180f32964: adc ecx, edi
    *(bytes<0>*)<sym> = t771;

    // 0x180f32969: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f32987: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t772;
    *(uint8_t*)0x7fff001fed3e = t773;
    *(uint8_t*)0x7fff001fed3d = t774;
    *(uint8_t*)0x7fff001fed3c = t775;
    *(uint8_t*)0x7fff001fed3b = t776;
    *(uint8_t*)0x7fff001fed3a = t777;
    *(uint8_t*)0x7fff001fed39 = t778;
    *(uint64_t*)0x7fff001fed38 = v5139;

    // 0x180f3299c: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t779;
    *(uint8_t*)0x7fff001fee1e = t780;
    *(uint8_t*)0x7fff001fee1d = t781;
    *(uint8_t*)0x7fff001fee1c = t782;
    *(uint8_t*)0x7fff001fee1b = t783;
    *(uint8_t*)0x7fff001fee1a = t784;
    *(uint8_t*)0x7fff001fee19 = t785;
    *(uint64_t*)0x7fff001fee18 = v5745;

    // 0x180f329cb: and eax, r8d
    *(bytes<0>*)<sym> = t786;

    // 0x180f329f1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t787;
    *(uint8_t*)0x7fff001fedae = t788;
    *(uint8_t*)0x7fff001fedad = t789;
    *(uint8_t*)0x7fff001fedac = t790;
    *(uint8_t*)0x7fff001fedab = t791;
    *(uint8_t*)0x7fff001fedaa = t792;
    *(uint8_t*)0x7fff001feda9 = t793;
    *(uint64_t*)0x7fff001feda8 = v5857;

    // 0x180f32a00: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t794;
    *(uint8_t*)0x7fff001fee2e = t795;
    *(uint8_t*)0x7fff001fee2d = t796;
    *(uint8_t*)0x7fff001fee2c = t797;
    *(uint8_t*)0x7fff001fee2b = t798;
    *(uint8_t*)0x7fff001fee2a = t799;
    *(uint8_t*)0x7fff001fee29 = t800;
    *(uint64_t*)0x7fff001fee28 = v5879;

    // 0x180f32a08: shr eax, 0xc
    *(bytes<0>*)<sym> = t801;

    // 0x180f32a1a: cmp r14, r11
    *(bytes<0>*)<sym> = t802;

    // 0x180f32a2d: cmp r9, r11
    *(bytes<0>*)<sym> = t803;

    // 0x180f32a33: mov edx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x180f32a35: shr edx, 0xe
    *(bytes<0>*)<sym> = t805;

    // 0x180f32a57: mov ecx, edx
    *(bytes<0>*)<sym> = t806;

    // 0x180f32a73: mov edi, eax
    *(bytes<0>*)<sym> = t804;

    // 0x180f32a75: shl eax, 0xd
    *(bytes<0>*)<sym> = t807;

    // 0x180f32a78: or r9d, eax
    *(bytes<0>*)<sym> = t808;

    // 0x180f32a82: and r8d, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x180f32a89: shl edi, 0xc
    *(bytes<0>*)<sym> = t810;

    // 0x180f32a8c: or ecx, edi
    *(bytes<0>*)<sym> = t811;

    // 0x180f32a9f: cmp rdx, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t812;

    // 0x180f32aa6: adc ecx, eax
    *(bytes<0>*)<sym> = t813;

    // 0x180f32aab: cmp rdx, rsi
    *(bytes<0>*)<sym> = t814;

    // 0x180f32aae: sbb ecx, r8d
    *(bytes<0>*)<sym> = t815;

    // 0x180f32ada: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t816;
    *(uint8_t*)0x7fff001fedd6 = t817;
    *(uint8_t*)0x7fff001fedd5 = t818;
    *(uint8_t*)0x7fff001fedd4 = t819;
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint64_t*)0x7fff001fedd0 = v5617;

    // 0x180f32b05: and edx, eax
    *(bytes<0>*)<sym> = t823;

    // 0x180f32b17: imul r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t824;

    // 0x180f32b1c: imul ecx, r14d
    *(bytes<0>*)<sym> = t825;

    // 0x180f32b20: shr edx, 0xc
    *(bytes<0>*)<sym> = t826;

    // 0x180f32b23: imul edx, r13d
    *(bytes<0>*)<sym> = t827;

    // 0x180f32b31: cmp r10, r11
    *(bytes<0>*)<sym> = t828;

    // 0x180f32b37: add edx, r8d
    *(bytes<0>*)<sym> = t829;

    // 0x180f32b3a: add edx, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x180f32b3c: add r9d, edx
    *(bytes<0>*)<sym> = t831;

    // 0x180f32b3f: add edi, r9d
    *(bytes<0>*)<sym> = t832;

    // 0x180f32b42: cmp rsi, r11
    *(bytes<0>*)<sym> = t833;

    // 0x180f32b45: adc eax, edi
    *(bytes<0>*)<sym> = t834;

    // 0x180f32bba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6568;

    // 0x180f32bc8: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t835;
    *(uint8_t*)0x7fff001feda6 = t836;
    *(uint8_t*)0x7fff001feda5 = t837;
    *(uint8_t*)0x7fff001feda4 = t838;
    *(uint8_t*)0x7fff001feda3 = t839;
    *(uint8_t*)0x7fff001feda2 = t840;
    *(uint8_t*)0x7fff001feda1 = t841;
    *(uint64_t*)0x7fff001feda0 = v6592;

    // 0x180f32bfe: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6637;

    // 0x180f32c1d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6691;

    // 0x180f32c2b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t842;
    *(uint8_t*)0x7fff001fedae = t843;
    *(uint8_t*)0x7fff001fedad = t844;
    *(uint8_t*)0x7fff001fedac = t845;
    *(uint8_t*)0x7fff001fedab = t846;
    *(uint8_t*)0x7fff001fedaa = t847;
    *(uint8_t*)0x7fff001feda9 = t848;
    *(uint64_t*)0x7fff001feda8 = v6713;

    // 0x180f32c56: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t849;
    *(uint8_t*)0x7fff001fedf6 = t850;
    *(uint8_t*)0x7fff001fedf5 = t851;
    *(uint8_t*)0x7fff001fedf4 = t852;
    *(uint8_t*)0x7fff001fedf3 = t853;
    *(uint8_t*)0x7fff001fedf2 = t854;
    *(uint8_t*)0x7fff001fedf1 = t855;
    *(uint64_t*)0x7fff001fedf0 = v6753;

    // 0x180f32c6b: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6783;

    // 0x180f32cb3: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t856;
    *(uint8_t*)0x7fff001fed2e = t857;
    *(uint8_t*)0x7fff001fed2d = t858;
    *(uint8_t*)0x7fff001fed2c = t859;
    *(uint8_t*)0x7fff001fed2b = t860;
    *(uint8_t*)0x7fff001fed2a = t861;
    *(uint8_t*)0x7fff001fed29 = t862;
    *(uint64_t*)0x7fff001fed28 = v6898;

    // 0x180f32ce3: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t863;

    // 0x180f32cee: adc esi, 0
    *(bytes<0>*)<sym> = t864;

    // 0x180f32d77: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t865;
    *(uint8_t*)0x7fff001fed9e = t866;
    *(uint8_t*)0x7fff001fed9d = t867;
    *(uint8_t*)0x7fff001fed9c = t868;
    *(uint8_t*)0x7fff001fed9b = t869;
    *(uint8_t*)0x7fff001fed9a = t870;
    *(uint8_t*)0x7fff001fed99 = t871;
    *(uint64_t*)0x7fff001fed98 = v7173;

    // 0x180f32dd0: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f32ddc: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f32e6e: cmp r8, r12
    *(bytes<0>*)<sym> = t872;

    // 0x180f32e81: cmp rbx, r12
    *(bytes<0>*)<sym> = t873;

    // 0x180f32e87: mov eax, r10d
    *(bytes<0>*)<sym> = t874;

    // 0x180f32e8a: shr eax, 0xe
    *(bytes<0>*)<sym> = t875;

    // 0x180f32e8f: lea ecx, [rax - 1]
    *(bytes<0>*)<sym> = t876;

    // 0x180f32e95: cmp cl, 0x1f
    *(bytes<0>*)<sym> = t877;

    // 0x180f32e9b: cmp cl, al
    *(bytes<0>*)<sym> = t878;

    // 0x180f32eb5: mov ecx, edx
    *(bytes<0>*)<sym> = t879;

    // 0x180f32ee0: mov r11d, r10d
    *(bytes<0>*)<sym> = t874;

    // 0x180f32ee3: shl r10d, 0xd
    *(bytes<0>*)<sym> = t880;

    // 0x180f32ee7: or ebx, r10d
    *(bytes<0>*)<sym> = t881;

    // 0x180f32ef1: and r8d, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x180f32ef8: shl r11d, 0xc
    *(bytes<0>*)<sym> = t883;

    // 0x180f32efc: or ecx, r11d
    *(bytes<0>*)<sym> = t884;

    // 0x180f32f10: cmp r15, rsi
    *(bytes<0>*)<sym> = t885;

    // 0x180f32f13: adc ecx, r10d
    *(bytes<0>*)<sym> = t886;

    // 0x180f32f19: cmp r15, rdx
    *(bytes<0>*)<sym> = t887;

    // 0x180f32f1c: sbb ecx, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x180f32f73: and ebx, r14d
    *(bytes<0>*)<sym> = t889;

    // 0x180f32f76: shr ebx, 0xc
    *(bytes<0>*)<sym> = t890;

    // 0x180f32f79: imul ebx, r12d
    *(bytes<0>*)<sym> = t891;

    // 0x180f32f81: imul r10d, r12d
    *(bytes<0>*)<sym> = t892;

    // 0x180f32f85: add r10d, ebx
    *(bytes<0>*)<sym> = t893;

    // 0x180f32f88: imul ecx, r9d
    *(bytes<0>*)<sym> = t894;

    // 0x180f32f8c: add r10d, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x180f32f93: add r15d, r10d
    *(bytes<0>*)<sym> = t896;

    // 0x180f32f9a: add esi, r15d
    *(bytes<0>*)<sym> = t897;

    // 0x180f32faf: cmp rdx, r11
    *(bytes<0>*)<sym> = t898;

    // 0x180f32fb5: cmp r8, r11
    *(bytes<0>*)<sym> = t899;

    // 0x180f32fb8: adc ecx, esi
    *(bytes<0>*)<sym> = t900;

    // 0x180f32fd9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t901;
    *(uint8_t*)0x7fff001fedfe = t902;
    *(uint8_t*)0x7fff001fedfd = t903;
    *(uint8_t*)0x7fff001fedfc = t904;
    *(uint8_t*)0x7fff001fedfb = t905;
    *(uint8_t*)0x7fff001fedfa = t906;
    *(uint8_t*)0x7fff001fedf9 = t907;
    *(uint64_t*)0x7fff001fedf8 = v8069;

    // 0x180f33034: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t908;
    *(uint8_t*)0x7fff001fedbe = t909;
    *(uint8_t*)0x7fff001fedbd = t910;
    *(uint8_t*)0x7fff001fedbc = t911;
    *(uint8_t*)0x7fff001fedbb = t912;
    *(uint8_t*)0x7fff001fedba = t913;
    *(uint8_t*)0x7fff001fedb9 = t914;
    *(uint64_t*)0x7fff001fedb8 = v8186;

    // 0x180f33096: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t915;
    *(uint8_t*)0x7fff001fed7e = t916;
    *(uint8_t*)0x7fff001fed7d = t917;
    *(uint8_t*)0x7fff001fed7c = t918;
    *(uint8_t*)0x7fff001fed7b = t919;
    *(uint8_t*)0x7fff001fed7a = t920;
    *(uint8_t*)0x7fff001fed79 = t921;
    *(uint64_t*)0x7fff001fed78 = v8289;

    // 0x180f33102: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t922;
    *(uint8_t*)0x7fff001fee06 = t923;
    *(uint8_t*)0x7fff001fee05 = t924;
    *(uint8_t*)0x7fff001fee04 = t925;
    *(uint8_t*)0x7fff001fee03 = t926;
    *(uint8_t*)0x7fff001fee02 = t927;
    *(uint8_t*)0x7fff001fee01 = t928;
    *(uint64_t*)0x7fff001fee00 = v8398;

    // 0x180f3311e: cmp rsi, r8
    *(bytes<0>*)<sym> = v8426;

    // 0x180f33121: adc ecx, edi
    *(bytes<0>*)<sym> = t929;

    // 0x180f33126: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f3313a: and esi, eax
    *(bytes<0>*)<sym> = t930;

    // 0x180f33147: shr esi, 0xc
    *(bytes<0>*)<sym> = t931;

    // 0x180f331bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t932;

    // 0x180f331ca: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v8704;

    // 0x180f331d7: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t933;
    *(uint8_t*)0x7fff001fee4e = t934;
    *(uint8_t*)0x7fff001fee4d = t935;
    *(uint8_t*)0x7fff001fee4c = t936;
    *(uint8_t*)0x7fff001fee4b = t937;
    *(uint8_t*)0x7fff001fee4a = t938;
    *(uint8_t*)0x7fff001fee49 = t939;
    *(uint64_t*)0x7fff001fee48 = v8719;

    // 0x180f331db: cmp rsi, rcx
    *(bytes<0>*)<sym> = t940;

    // 0x180f331e8: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t941;
    *(uint8_t*)0x7fff001fee7e = t942;
    *(uint8_t*)0x7fff001fee7d = t943;
    *(uint8_t*)0x7fff001fee7c = t944;
    *(uint8_t*)0x7fff001fee7b = t945;
    *(uint8_t*)0x7fff001fee7a = t946;
    *(uint8_t*)0x7fff001fee79 = t947;
    *(uint64_t*)0x7fff001fee78 = v8748;

    // 0x180f331ef: mov ecx, eax
    *(bytes<0>*)<sym> = t948;

    // 0x180f331f1: shr ecx, 0xe
    *(bytes<0>*)<sym> = t949;

    // 0x180f331f7: lea edi, [rcx - 1]
    *(bytes<0>*)<sym> = t950;

    // 0x180f331fe: cmp dil, 0x1f
    *(bytes<0>*)<sym> = t951;

    // 0x180f33205: cmp dil, cl
    *(bytes<0>*)<sym> = t952;

    // 0x180f33220: mov ecx, edx
    *(bytes<0>*)<sym> = t953;

    // 0x180f3322c: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t954;
    *(uint8_t*)0x7fff001feebe = t955;
    *(uint8_t*)0x7fff001feebd = t956;
    *(uint8_t*)0x7fff001feebc = t957;
    *(uint8_t*)0x7fff001feebb = t958;
    *(uint8_t*)0x7fff001feeba = t959;
    *(uint8_t*)0x7fff001feeb9 = t960;
    *(uint64_t*)0x7fff001feeb8 = v8866;

    // 0x180f33247: mov r11d, eax
    *(bytes<0>*)<sym> = t948;

    // 0x180f3324a: shl eax, 0xd
    *(bytes<0>*)<sym> = t961;

    // 0x180f3324d: or esi, eax
    *(bytes<0>*)<sym> = t962;

    // 0x180f33256: and r9d, esi
    *(bytes<0>*)<sym> = t963;

    // 0x180f3325d: shl r11d, 0xc
    *(bytes<0>*)<sym> = t964;

    // 0x180f33261: or ecx, r11d
    *(bytes<0>*)<sym> = t965;

    // 0x180f3326b: cmp rdi, r8
    *(bytes<0>*)<sym> = t966;

    // 0x180f3326e: adc ecx, eax
    *(bytes<0>*)<sym> = t967;

    // 0x180f33273: cmp rdi, rdx
    *(bytes<0>*)<sym> = t968;

    // 0x180f33276: sbb ecx, r9d
    *(bytes<0>*)<sym> = t969;

    // 0x180f332ce: and r9d, r11d
    *(bytes<0>*)<sym> = t970;

    // 0x180f332d1: shr r9d, 0xc
    *(bytes<0>*)<sym> = t971;

    // 0x180f332d5: imul r9d, eax
    *(bytes<0>*)<sym> = t972;

    // 0x180f332dc: imul r8d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t973;

    // 0x180f332e1: add r8d, r9d
    *(bytes<0>*)<sym> = t974;

    // 0x180f332e4: imul ecx, r12d
    *(bytes<0>*)<sym> = t975;

    // 0x180f332e8: add r8d, ecx
    *(bytes<0>*)<sym> = t976;

    // 0x180f332ef: add edi, r8d
    *(bytes<0>*)<sym> = t977;

    // 0x180f332f6: add edx, edi
    *(bytes<0>*)<sym> = t978;

    // 0x180f3330a: cmp r10, r15
    *(bytes<0>*)<sym> = t979;

    // 0x180f33310: cmp rsi, r15
    *(bytes<0>*)<sym> = t980;

    // 0x180f33313: adc ecx, edx
    *(bytes<0>*)<sym> = t981;

    // 0x180f3331c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t982;
    *(uint8_t*)0x7fff001fedce = t983;
    *(uint8_t*)0x7fff001fedcd = t984;
    *(uint8_t*)0x7fff001fedcc = t985;
    *(uint8_t*)0x7fff001fedcb = t986;
    *(uint8_t*)0x7fff001fedca = t987;
    *(uint8_t*)0x7fff001fedc9 = t988;
    *(uint64_t*)0x7fff001fedc8 = v9270;

    // 0x180f333c5: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t989;
    *(uint8_t*)0x7fff001fee06 = t990;
    *(uint8_t*)0x7fff001fee05 = t991;
    *(uint8_t*)0x7fff001fee04 = t992;
    *(uint8_t*)0x7fff001fee03 = t993;
    *(uint8_t*)0x7fff001fee02 = t994;
    *(uint8_t*)0x7fff001fee01 = t995;
    *(uint64_t*)0x7fff001fee00 = v9452;

    // 0x180f333cf: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t996;
    *(uint8_t*)0x7fff001fed8e = t997;
    *(uint8_t*)0x7fff001fed8d = t998;
    *(uint8_t*)0x7fff001fed8c = t999;
    *(uint8_t*)0x7fff001fed8b = t1000;
    *(uint8_t*)0x7fff001fed8a = t1001;
    *(uint8_t*)0x7fff001fed89 = t1002;
    *(uint64_t*)0x7fff001fed88 = v9473;

    // 0x180f333ee: cmp rsi, rbx
    *(bytes<0>*)<sym> = v9501;

    // 0x180f333f1: adc ecx, r8d
    *(bytes<0>*)<sym> = t1003;

    // 0x180f333f7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f3340a: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1004;
    *(uint8_t*)0x7fff001feec6 = t1005;
    *(uint8_t*)0x7fff001feec5 = t1006;
    *(uint8_t*)0x7fff001feec4 = t1007;
    *(uint8_t*)0x7fff001feec3 = t1008;
    *(uint8_t*)0x7fff001feec2 = t1009;
    *(uint8_t*)0x7fff001feec1 = t1010;
    *(uint64_t*)0x7fff001feec0 = v9564;

    // 0x180f33462: and r8d, r14d
    *(bytes<0>*)<sym> = t1011;

    // 0x180f33465: shr r8d, 0xc
    *(bytes<0>*)<sym> = t1012;

    // 0x180f3349f: cmp rdi, rsi
    *(bytes<0>*)<sym> = t1013;

    // 0x180f334a5: cmp r8, rsi
    *(bytes<0>*)<sym> = t1014;

    // 0x180f334ab: mov edx, eax
    *(bytes<0>*)<sym> = t1015;

    // 0x180f334ad: shr edx, 0xe
    *(bytes<0>*)<sym> = t1016;

    // 0x180f334c3: mov ecx, edx
    *(bytes<0>*)<sym> = t1017;

    // 0x180f334cc: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1018;
    *(uint8_t*)0x7fff001feece = t1019;
    *(uint8_t*)0x7fff001feecd = t1020;
    *(uint8_t*)0x7fff001feecc = t1021;
    *(uint8_t*)0x7fff001feecb = t1022;
    *(uint8_t*)0x7fff001feeca = t1023;
    *(uint8_t*)0x7fff001feec9 = t1024;
    *(uint64_t*)0x7fff001feec8 = v9854;

    // 0x180f334ea: mov ebx, eax
    *(bytes<0>*)<sym> = t1015;

    // 0x180f334ec: shl eax, 0xd
    *(bytes<0>*)<sym> = t1025;

    // 0x180f334ef: or r8d, eax
    *(bytes<0>*)<sym> = t1026;

    // 0x180f334fc: and r13d, r8d
    *(bytes<0>*)<sym> = t1027;

    // 0x180f33503: shl ebx, 0xc
    *(bytes<0>*)<sym> = t1028;

    // 0x180f33506: or ecx, ebx
    *(bytes<0>*)<sym> = t1029;

    // 0x180f3351c: cmp rsi, rax
    *(bytes<0>*)<sym> = t1030;

    // 0x180f3351f: adc ecx, r14d
    *(bytes<0>*)<sym> = t1031;

    // 0x180f33525: cmp rsi, rdx
    *(bytes<0>*)<sym> = t1032;

    // 0x180f33528: sbb ecx, r13d
    *(bytes<0>*)<sym> = t1033;

    // 0x180f33530: and esi, ecx
    *(bytes<0>*)<sym> = t1034;

    // 0x180f33552: shr esi, 0xc
    *(bytes<0>*)<sym> = t1035;

    // 0x180f33555: imul esi, r11d
    *(bytes<0>*)<sym> = t1036;

    // 0x180f33564: imul ecx, r8d
    *(bytes<0>*)<sym> = t1037;

    // 0x180f33593: imul edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1038;

    // 0x180f33597: add edx, r13d
    *(bytes<0>*)<sym> = t1039;

    // 0x180f3359a: add edx, ecx
    *(bytes<0>*)<sym> = t1040;

    // 0x180f335a0: add r8d, edx
    *(bytes<0>*)<sym> = t1041;

    // 0x180f335a7: add r11d, r8d
    *(bytes<0>*)<sym> = t1042;

    // 0x180f335ac: cmp rax, r12
    *(bytes<0>*)<sym> = t1043;

    // 0x180f335b9: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t1044;
    *(uint8_t*)0x7fff001feee6 = t1045;
    *(uint8_t*)0x7fff001feee5 = t1046;
    *(uint8_t*)0x7fff001feee4 = t1047;
    *(uint8_t*)0x7fff001feee3 = t1048;
    *(uint8_t*)0x7fff001feee2 = t1049;
    *(uint8_t*)0x7fff001feee1 = t1050;
    *(uint64_t*)0x7fff001feee0 = v10237;

    // 0x180f335c0: cmp rsi, r12
    *(bytes<0>*)<sym> = t1051;

    // 0x180f335c3: adc ecx, r11d
    *(bytes<0>*)<sym> = t1052;

    // 0x180f335c6: mov qword ptr [r10 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t1053;
    *(uint8_t*)0x7fff001feefe = t1054;
    *(uint8_t*)0x7fff001feefd = t1055;
    *(uint8_t*)0x7fff001feefc = t1056;
    *(uint8_t*)0x7fff001feefb = t1057;
    *(uint8_t*)0x7fff001feefa = t1058;
    *(uint8_t*)0x7fff001feef9 = t1059;
    *(uint64_t*)0x7fff001feef8 = v9360;

    // 0x180f3362c: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1060;
    *(uint8_t*)0x7fff001fef0e = t1061;
    *(uint8_t*)0x7fff001fef0d = t1062;
    *(uint8_t*)0x7fff001fef0c = t1063;
    *(uint8_t*)0x7fff001fef0b = t1064;
    *(uint8_t*)0x7fff001fef0a = t1065;
    *(uint8_t*)0x7fff001fef09 = t1066;
    *(uint64_t*)0x7fff001fef08 = v10374;

    // 0x180f336b1: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10511;

    // 0x180f336d8: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t1067;
    *(uint8_t*)0x7fff001fef66 = t1068;
    *(uint8_t*)0x7fff001fef65 = t1069;
    *(uint8_t*)0x7fff001fef64 = t1070;
    *(uint8_t*)0x7fff001fef63 = t1071;
    *(uint8_t*)0x7fff001fef62 = t1072;
    *(uint8_t*)0x7fff001fef61 = t1073;
    *(uint64_t*)0x7fff001fef60 = v10555;

    // 0x180f33726: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t1074;
    *(uint8_t*)0x7fff001fef7e = t1075;
    *(uint8_t*)0x7fff001fef7d = t1076;
    *(uint8_t*)0x7fff001fef7c = t1077;
    *(uint8_t*)0x7fff001fef7b = t1078;
    *(uint8_t*)0x7fff001fef7a = t1079;
    *(uint8_t*)0x7fff001fef79 = t1080;
    *(uint64_t*)0x7fff001fef78 = v10624;

    // 0x180f337a9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10766;

    // 0x180f337e2: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t1081;
    *(uint8_t*)0x7fff001fefbe = t1082;
    *(uint8_t*)0x7fff001fefbd = t1083;
    *(uint8_t*)0x7fff001fefbc = t1084;
    *(uint8_t*)0x7fff001fefbb = t1085;
    *(uint8_t*)0x7fff001fefba = t1086;
    *(uint8_t*)0x7fff001fefb9 = t1087;
    *(uint64_t*)0x7fff001fefb8 = v10811;

    // 0x180f33818: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t1088;
    *(uint8_t*)0x7fff001fefd6 = t1089;
    *(uint8_t*)0x7fff001fefd5 = t1090;
    *(uint8_t*)0x7fff001fefd4 = t1091;
    *(uint8_t*)0x7fff001fefd3 = t1092;
    *(uint8_t*)0x7fff001fefd2 = t1093;
    *(uint8_t*)0x7fff001fefd1 = t1094;
    *(uint64_t*)0x7fff001fefd0 = v10856;

    // 0x180f3388e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10979;

    // 0x180f338a0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10998;

    // 0x180f338a8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10903;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t1095;
    *(uint8_t*)0x7fff001feff6 = t1096;
    *(uint8_t*)0x7fff001feff5 = t1097;
    *(uint8_t*)0x7fff001feff4 = t1098;
    *(uint8_t*)0x7fff001feff3 = t1099;
    *(uint8_t*)0x7fff001feff2 = t1100;
    *(uint8_t*)0x7fff001feff1 = t1101;
    *(uint64_t*)0x7fff001feff0 = v11248;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1102;
    *(uint8_t*)0x7fff001fefee = t1103;
    *(uint8_t*)0x7fff001fefed = t1104;
    *(uint8_t*)0x7fff001fefec = t1105;
    *(uint8_t*)0x7fff001fefeb = t1106;
    *(uint8_t*)0x7fff001fefea = t1107;
    *(uint8_t*)0x7fff001fefe9 = t1108;
    *(uint64_t*)0x7fff001fefe8 = v11252;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1109;
    *(uint8_t*)0x7fff001fefe6 = t1110;
    *(uint8_t*)0x7fff001fefe5 = t1111;
    *(uint8_t*)0x7fff001fefe4 = t1112;
    *(uint8_t*)0x7fff001fefe3 = t1113;
    *(uint8_t*)0x7fff001fefe2 = t1114;
    *(uint8_t*)0x7fff001fefe1 = t1115;
    *(uint64_t*)0x7fff001fefe0 = v11268;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1116;
    *(uint8_t*)0x7fff001fefde = t1117;
    *(uint8_t*)0x7fff001fefdd = t1118;
    *(uint8_t*)0x7fff001fefdc = t1119;
    *(uint8_t*)0x7fff001fefdb = t1120;
    *(uint8_t*)0x7fff001fefda = t1121;
    *(uint8_t*)0x7fff001fefd9 = t1122;
    *(uint64_t*)0x7fff001fefd8 = v11226;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1123;
    *(uint8_t*)0x7fff001fefd6 = t1124;
    *(uint8_t*)0x7fff001fefd5 = t1125;
    *(uint8_t*)0x7fff001fefd4 = t1126;
    *(uint8_t*)0x7fff001fefd3 = t1127;
    *(uint8_t*)0x7fff001fefd2 = t1128;
    *(uint8_t*)0x7fff001fefd1 = t1129;
    *(uint64_t*)0x7fff001fefd0 = v11260;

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
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;
```
