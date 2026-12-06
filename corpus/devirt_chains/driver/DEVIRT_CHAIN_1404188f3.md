# Devirtualized pseudocode — chain driver_1404188f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404188f3` |
| seed | `0x767bcb4656e11b8` |
| insns_emulated | `3934` |
| expected_insns | `1320` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1246 |
| raw mem_writes | 6376 |
| stmts after lifting | 2602 |
| constant-only writes before fold | 1116 |
| constant-only writes after fold  | 1116 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13f2
```

## CSE common sub-expressions

```
    t1 = (v2885 - v2792)
    t2 = (v2887 + v2878)
    t3 = (v2895 - v2811)
    t4 = (v2911 + v2903)
    t5 = (v2983 - v2921)
    t6 = (v2999 + v2991)
    t7 = (v3009 + v2921)
    t8 = (v3017 + v3038)
    t9 = (v3223 * v3104)
   t10 = zext<?>(v3231)
   t11 = zext<?>(v3234)
   t12 = zext<?>(v3242)
   t13 = zext<?>(v3245)
   t14 = (v3286 >> 0x1f)
   t15 = zext<?>(v3306)
   t16 = zext<?>(v3309)
   t17 = zext<?>(v3342)
   t18 = (v3343 << 0x1f)
   t19 = (v3246 | v3353)
   t20 = (v3225 >> 0x3e)
   t21 = zext<?>(v3389)
   t22 = concat(extract<63:8>(v3310), 0x1)
   t23 = concat(0x0, extract<7:0>(v3381))
   t24 = (v3360 & v3438)
   t25 = (v3470 + v3440)
   t26 = zext<?>(v3487)
   t27 = (v3488 << 0x3e)
   t28 = (v3478 + v3490)
   t29 = (v3505 - v3513)
   t30 = (v3525 + v3513)
   t31 = (v3533 + v3541)
   t32 = (v4251 >> 0x29)
   t33 = (v4293 & v4249)
   t34 = (v4350 >> 0x24)
   t35 = (v4369 & v4429)
   t36 = (v4402 >> 0x25)
   t37 = zext<?>(v4460)
   t38 = (v4371 & v4429)
   t39 = (v4484 << 0x25)
   t40 = (v4492 | v4469)
   t41 = (v4533 - v4525)
   t42 = (v4543 + v4535)
   t43 = (v4555 + v4563)
   t44 = (v4590 ^ v4586)
   t45 = (v4592 * v4586)
   t46 = (v4603 >> 0x3c)
   t47 = (v4612 >> 0x20)
   t48 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t49 = (v4630 ^ v4628)
   t50 = (v4634 * v4628)
   t51 = (v4645 >> 0x3c)
   t52 = (v4654 >> 0x20)
   t53 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t54 = (v4621 ^ v4599)
   t55 = (v4670 * v4586)
   t56 = (v4663 ^ v4641)
   t57 = (v4681 * v4628)
   t58 = (v4694 ^ v4692)
   t59 = (v4696 * v4692)
   t60 = (v4707 >> 0x3c)
   t61 = (v4716 >> 0x20)
   t62 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t63 = (v4725 ^ v4703)
   t64 = (v4732 * v4692)
   t65 = (v4739 ^ v4677)
   t66 = (v4752 ^ v4750)
   t67 = (v4754 * v4750)
   t68 = (v4765 >> 0x3c)
   t69 = (v4774 >> 0x20)
   t70 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t71 = (v4790 ^ v4743)
   t72 = (v4783 ^ v4761)
   t73 = (v4799 * v4750)
   t74 = (v4806 ^ v4677)
   t75 = (v4817 ^ v4810)
   t76 = (v4688 ^ v4677)
   t77 = (v4844 + v4826)
   t78 = (v4819 | v4792)
   t79 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t80 = (v4872 ^ v4870)
   t81 = (v4874 * v4870)
   t82 = (v4885 >> 0x3c)
   t83 = (v4894 >> 0x20)
   t84 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t85 = (v4903 ^ v4881)
   t86 = (v4910 * v4870)
   t87 = (v4917 ^ v4677)
   t88 = concat(0x0, ((v4943 == 1) ? 0x1 : 0x0))
   t89 = (v4953 ^ v4949)
   t90 = (v4955 * v4949)
   t91 = (v4966 >> 0x3c)
   t92 = (v4975 >> 0x20)
   t93 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t94 = zext<?>(v4991)
   t95 = (v4984 ^ v4962)
   t96 = (v5012 * v4949)
   t97 = (v5025 ^ v5023)
   t98 = (v5027 * v5023)
   t99 = (v5038 >> 0x3c)
  t100 = (v5047 >> 0x20)
  t101 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
  t102 = (v5056 ^ v5034)
  t103 = (v5063 * v5023)
  t104 = (v5019 ^ v5070)
  t105 = (v5083 ^ v5081)
  t106 = (v5085 * v5081)
  t107 = (v5096 >> 0x3c)
  t108 = (v5105 >> 0x20)
  t109 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
  t110 = (v5121 ^ v5074)
  t111 = (v5114 ^ v5092)
  t112 = (v5130 * v5081)
  t113 = (v5137 ^ v5070)
  t114 = (v5148 ^ v5141)
  t115 = (v5150 | v5123)
  t116 = (v5179 ^ v5177)
  t117 = (v5181 * v5177)
  t118 = (v5192 >> 0x3c)
  t119 = (v5201 >> 0x20)
  t120 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t121 = (v5210 ^ v5188)
  t122 = (v5217 * v5177)
  t123 = (v5224 ^ v5070)
  t124 = (v4846 * v4999)
  t125 = (v5239 ^ v5228)
  t126 = concat(0x0, ((v5253 == 1) ? 0x1 : 0x0))
  t127 = (v5248 | v5164)
  t128 = concat(0x0, ((v5269 == 0) ? 0x1 : 0x0))
  t129 = zext<?>(v5275)
  t130 = (v5387 - v5235)
  t131 = (v5389 * v5283)
  t132 = (v5397 + v5235)
  t133 = (v5409 - v5401)
  t134 = (v5419 + v5411)
  t135 = (v5429 + v5401)
  t136 = (v5654 - v5475)
  t137 = (v5831 - v5475)
  t138 = (v5838 - v5664)
  t139 = (v5894 + v5846)
  t140 = (v6149 ^ v6145)
  t141 = (v6151 * v6145)
  t142 = (v6162 >> 0x3c)
  t143 = (v6171 >> 0x20)
  t144 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
  t145 = (v6180 ^ v6158)
  t146 = (v6204 * v6145)
  t147 = (v6217 ^ v6215)
  t148 = (v6219 * v6215)
  t149 = (v6230 >> 0x3c)
  t150 = (v6239 >> 0x20)
  t151 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
  t152 = (v6248 ^ v6226)
  t153 = (v6255 * v6215)
  t154 = (v6262 ^ v6211)
  t155 = (v6275 ^ v6273)
  t156 = (v6277 * v6273)
  t157 = (v6288 >> 0x3c)
  t158 = (v6297 >> 0x20)
  t159 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t160 = (v6313 ^ v6266)
  t161 = (v6306 ^ v6284)
  t162 = (v6322 * v6273)
  t163 = (v6329 ^ v6211)
  t164 = (v6340 ^ v6333)
  t165 = (v6369 + v5475)
  t166 = (v6379 - v6371)
  t167 = (v6342 | v6315)
  t168 = concat(extract<63:8>(v6393), ((v6398 == 1) ? 0x1 : 0x0))
  t169 = concat(extract<63:8>(v6393), 0x0)
  t170 = (v6411 ^ v6409)
  t171 = (v6413 * v6409)
  t172 = (v6424 >> 0x3c)
  t173 = (v6433 >> 0x20)
  t174 = (v6435 >> (zext<64>(extract<7:0>(v6426)) & 0x3f))
  t175 = (v6442 ^ v6420)
  t176 = (v6449 * v6409)
  t177 = (v6456 ^ v6211)
  t178 = concat(0x0, ((v6475 == 1) ? 0x1 : 0x0))
  t179 = (v6147 ^ v6503)
  t180 = (v6505 * v6503)
  t181 = (v6516 >> 0x3c)
  t182 = (v6525 >> 0x20)
  t183 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t184 = (v6534 ^ v6512)
  t185 = (v6541 * v6503)
  t186 = (v6548 ^ v6211)
  t187 = (v6570 - v5475)
  t188 = (v6572 - v5664)
  t189 = (v6604 + v6596)
  t190 = (v6371 + v3025)
  t191 = zext<?>(v6659)
  t192 = zext<?>(v6667)
  t193 = (v6729 * v6710)
  t194 = zext<?>(v6765)
  t195 = (v6798 >> 0x1f)
  t196 = zext<?>(v6809)
  t197 = zext<?>(v6812)
  t198 = concat(0x0, (((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6854)
  t201 = zext<?>(v6865)
  t202 = zext<?>(v6873)
  t203 = zext<?>(v6882)
  t204 = zext<?>(v6891)
  t205 = (v6883 << 0x1f)
  t206 = (v6922 >> 0x3e)
  t207 = concat(0x0, extract<7:0>(v6924))
  t208 = concat(extract<63:8>(v6899), (((~(v6942) & ~(v6946)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6950)
  t210 = concat(extract<63:8>(v6951), ((v6964 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, ((((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) | (((~(v6942) & ~(v6946)) == 1) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v6899), (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v6992)
  t215 = zext<?>(v7001)
  t216 = concat(extract<63:8>(v7002), ((v7015 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (extract<7:0>(v6924) + (((((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) | (((~(v6942) & ~(v6946)) == 1) ? 0x1 : 0x0))))
  t218 = concat(0x0, ((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7015 == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, (((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7015 == 1) ? 0x1 : 0x0)) | (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0)))
  t220 = concat(0x0, ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7015 == 1) ? 0x1 : 0x0)) | (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6924)))
  t221 = concat(0x0, ((extract<7:0>(v6924) + (((((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) | (((~(v6942) & ~(v6946)) == 1) ? 0x1 : 0x0))) - ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7015 == 1) ? 0x1 : 0x0)) | (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6924))))
  t222 = (v6906 & v7065)
  t223 = zext<?>(v7075)
  t224 = (v7076 << 0x3e)
  t225 = (v7067 - v6746)
  t226 = (v7085 + v7078)
  t227 = (v7093 * v7101)
  t228 = (v7107 + v7103)
  t229 = (v7117 - v7109)
  t230 = (v7135 - v6746)
  t231 = (v7137 - v7131)
  t232 = (v7145 - v7103)
  t233 = (v7119 - v7131)
  t234 = (v7202 - v7167)
  t235 = (v7103 + v6746)
  t236 = (v7222 + v7131)
  t237 = (v7230 + v7167)
  t238 = (v7265 - v7267)
  t239 = (v7303 * v7269)
  t240 = (v7311 + v7305)
  t241 = -(v7313)
  t242 = (v7321 * v7101)
  t243 = (v7305 + v7329)
  t244 = (v7309 - v7333)
  t245 = (v7349 - v7329)
  t246 = (v7329 + v7313)
  t247 = (v7341 - v7373)
  t248 = (v7365 + v7373)
  t249 = (v7385 + v7440)
  t250 = concat(0x0, ((v7476 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v7480)
  t252 = zext<?>(v7483)
  t253 = (v7553 * v7547)
  t254 = (v7551 * v7545)
  t255 = zext<?>(v7576)
  t256 = zext<?>(v7579)
  t257 = zext<?>(v7587)
  t258 = zext<?>(v7590)
  t259 = (v7598 >> 0x1b)
  t260 = zext<?>(v7607)
  t261 = zext<?>(v7610)
  t262 = concat(0x0, (((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v7652)
  t264 = zext<?>(v7655)
  t265 = (v7656 << 0x1b)
  t266 = (v7591 | v7666)
  t267 = zext<?>(v7680)
  t268 = (v7545 >> 0x36)
  t269 = concat(extract<63:8>(v7666), (((~(v7697) & ~(v7701)) == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0) | (((~(v7697) & ~(v7701)) == 1) ? 0x1 : 0x0)))
  t271 = zext<?>(v7713)
  t272 = zext<?>(v7716)
  t273 = zext<?>(v7725)
  t274 = (v7726 << 0x36)
  t275 = (v7673 & v7740)
  t276 = (v7742 | v7733)
  t277 = (v7756 * v7749)
  t278 = (v7547 * v7762)
  t279 = (v7764 + v7570)
  t280 = (v7780 ^ v7776)
  t281 = (v7782 * v7776)
  t282 = (v7793 >> 0x3c)
  t283 = (v7802 >> 0x20)
  t284 = (v7804 >> (zext<64>(extract<7:0>(v7795)) & 0x3f))
  t285 = (v7811 ^ v7789)
  t286 = (v7778 ^ v7825)
  t287 = (v7827 * v7825)
  t288 = (v7838 >> 0x3c)
  t289 = (v7847 >> 0x20)
  t290 = (v7849 >> (zext<64>(extract<7:0>(v7840)) & 0x3f))
  t291 = (v7818 * v7776)
  t292 = (v7856 ^ v7834)
  t293 = (v7867 * v7825)
  t294 = (v7874 ^ v7863)
  t295 = (v7885 ^ v7878)
  t296 = (v7894 + v7887)
  t297 = (v7758 + v7768)
  t298 = zext<?>(v7926)
  t299 = zext<?>(v7935)
  t300 = (v7943 >> 0x1b)
  t301 = concat(0x0, (((~(v7961) & ~(v7965)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7969)
  t303 = zext<?>(v7978)
  t304 = (v7979 << 0x1b)
  t305 = (v7936 | v7989)
  t306 = (v7896 >> 0x36)
  t307 = zext<?>(v8010)
  t308 = zext<?>(v8019)
  t309 = concat(0x0, (((~(v8036) & ~(v8040)) == 1) ? 0x1 : 0x0))
  t310 = concat(0x0, ((v8056 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v8060)
  t312 = zext<?>(v8068)
  t313 = zext<?>(v8076)
  t314 = (v8077 << 0x36)
  t315 = (v7996 & v8092)
  t316 = (v8094 | v8085)
  t317 = (v8108 * v8101)
  t318 = (v8110 + v7916)
  t319 = (v8122 + v3225)
  t320 = (v8180 & v8190)
  t321 = (v8169 >> 0x28)
  t322 = zext<?>(v8228)
  t323 = zext<?>(v8244)
  t324 = zext<?>(v8268)
  t325 = (v8269 << 0x28)
  t326 = (v8295 | v7393)
  t327 = (v8311 | v8302)
  t328 = (v8325 - v8284)
  t329 = (v8318 | v8335)
  t330 = (v8337 * v8327)
  t331 = (v8344 + v8284)
  t332 = (v8366 | v8291)
  t333 = -(v8401)
  t334 = (v8467 * v8474)
  t335 = (v8508 * v8491)
  t336 = (v8506 * v8474)
  t337 = zext<?>(v8518)
  t338 = zext<?>(v8521)
  t339 = zext<?>(v8529)
  t340 = zext<?>(v8532)
  t341 = (v8540 >> 0x1b)
  t342 = zext<?>(v8551)
  t343 = zext<?>(v8554)
  t344 = concat(0x0, (((~(v8571) & ~(v8575)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v8579)
  t346 = zext<?>(v8582)
  t347 = (v8583 << 0x1b)
  t348 = (v8533 | v8593)
  t349 = zext<?>(v8607)
  t350 = (v8615 >> 0x36)
  t351 = concat(extract<63:8>(v8555), (((~(v8626) & ~(v8630)) == 1) ? 0x1 : 0x0))
  t352 = concat(0x0, ((((~(v8571) & ~(v8575)) == 1) ? 0x1 : 0x0) | (((~(v8626) & ~(v8630)) == 1) ? 0x1 : 0x0)))
  t353 = zext<?>(v8642)
  t354 = zext<?>(v8645)
  t355 = zext<?>(v8654)
  t356 = (v8655 << 0x36)
  t357 = (v8600 & v8669)
  t358 = (v8671 | v8662)
  t359 = (v8685 * v8678)
  t360 = (v8691 * v8693)
  t361 = (v8695 + v8514)
  t362 = (v8707 ^ v7878)
  t363 = (v8716 + v8709)
  t364 = (v8687 + v8699)
  t365 = zext<?>(v8757)
  t366 = zext<?>(v8760)
  t367 = zext<?>(v8768)
  t368 = zext<?>(v8771)
  t369 = (v8779 >> 0x1b)
  t370 = zext<?>(v8788)
  t371 = zext<?>(v8791)
  t372 = concat(0x0, (((~(v8808) & ~(v8812)) == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v8816)
  t374 = zext<?>(v8825)
  t375 = zext<?>(v8834)
  t376 = (v8826 << 0x1b)
  t377 = (v8772 | v8842)
  t378 = (v8718 >> 0x36)
  t379 = zext<?>(v8863)
  t380 = (0x844f4 + (v8887 + v8889))
  t381 = concat(0x0, (((~(v8881) & ~(v8885)) == 1) ? 0x1 : 0x0))
  t382 = concat(0x0, ((v8983 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v8987)
  t384 = zext<?>(v8995)
  t385 = zext<?>(v9003)
  t386 = (v8849 & v9012)
  t387 = (v9004 << 0x36)
  t388 = (v9014 | v9021)
  t389 = (v9035 * v9028)
  t390 = (v9037 + v8738)
  t391 = (v8510 + v8476)
  t392 = (v9102 * v9104)
  t393 = (v9110 * v9104)
  t394 = (v9104 * v9094)
  t395 = (v9122 - v9116)
  t396 = (v9094 - v9116)
  t397 = (v9138 * v9154)
  t398 = (v9130 + v9156)
  t399 = (v9168 - v9156)
  t400 = (v9189 + v9160)
  t401 = (v9214 - v9212)
  t402 = (v9224 + v9216)
  t403 = (v9234 + v9212)
  t404 = (v9248 - v9240)
  t405 = (v9264 - v9240)
  t406 = (v9284 + v9282)
  t407 = (v9240 + v3025)
  t408 = (v9310 + v9302)
  t409 = (v9343 + v9112)
  t410 = (v9345 * v9154)
  t411 = (v9112 - v9353)
  t412 = (v9357 + v8887)
  t413 = (v9357 - v9367)
  t414 = (v9379 + v9371)
  t415 = (v9371 - v9389)
  t416 = (v9401 + v9393)
  t417 = (v8887 + v9415)
  t418 = (v9443 + v9435)
  t419 = (v9106 + v2792)
  t420 = (v9457 + v9353)
  t421 = (v9465 + v9367)
  t422 = (v9473 + v9389)
  t423 = (v9513 + v9505)
  t424 = (v9515 + v8891)
  t425 = extract<63:56>(v2048)
  t426 = extract<55:48>(v2048)
  t427 = extract<47:40>(v2048)
  t428 = extract<39:32>(v2048)
  t429 = extract<31:24>(v2048)
  t430 = extract<23:16>(v2048)
  t431 = extract<15:8>(v2048)
  t432 = extract<63:56>(v2050)
  t433 = extract<55:48>(v2050)
  t434 = extract<47:40>(v2050)
  t435 = extract<39:32>(v2050)
  t436 = extract<31:24>(v2050)
  t437 = extract<23:16>(v2050)
  t438 = extract<15:8>(v2050)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2403)
  t489 = extract<55:48>(v2403)
  t490 = extract<47:40>(v2403)
  t491 = extract<39:32>(v2403)
  t492 = extract<31:24>(v2403)
  t493 = extract<23:16>(v2403)
  t494 = extract<15:8>(v2403)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2049)
  t503 = extract<55:48>(v2049)
  t504 = extract<47:40>(v2049)
  t505 = extract<39:32>(v2049)
  t506 = extract<31:24>(v2049)
  t507 = extract<23:16>(v2049)
  t508 = extract<15:8>(v2049)
  t509 = extract<63:56>(v2794)
  t510 = extract<55:48>(v2794)
  t511 = extract<47:40>(v2794)
  t512 = extract<39:32>(v2794)
  t513 = extract<31:24>(v2794)
  t514 = extract<23:16>(v2794)
  t515 = extract<15:8>(v2794)
  t516 = extract<63:56>(v3052)
  t517 = extract<55:48>(v3052)
  t518 = extract<47:40>(v3052)
  t519 = extract<39:32>(v3052)
  t520 = extract<31:24>(v3052)
  t521 = extract<23:16>(v3052)
  t522 = extract<15:8>(v3052)
  t523 = extract<63:56>(v3065)
  t524 = extract<55:48>(v3065)
  t525 = extract<47:40>(v3065)
  t526 = extract<39:32>(v3065)
  t527 = extract<31:24>(v3065)
  t528 = extract<23:16>(v3065)
  t529 = extract<15:8>(v3065)
  t530 = extract<63:56>(v3091)
  t531 = extract<55:48>(v3091)
  t532 = extract<47:40>(v3091)
  t533 = extract<39:32>(v3091)
  t534 = extract<31:24>(v3091)
  t535 = extract<23:16>(v3091)
  t536 = extract<15:8>(v3091)
  t537 = extract<63:56>(v3104)
  t538 = extract<55:48>(v3104)
  t539 = extract<47:40>(v3104)
  t540 = extract<39:32>(v3104)
  t541 = extract<31:24>(v3104)
  t542 = extract<23:16>(v3104)
  t543 = extract<15:8>(v3104)
  t544 = extract<63:56>(v3130)
  t545 = extract<55:48>(v3130)
  t546 = extract<47:40>(v3130)
  t547 = extract<39:32>(v3130)
  t548 = extract<31:24>(v3130)
  t549 = extract<23:16>(v3130)
  t550 = extract<15:8>(v3130)
  t551 = extract<63:56>(v3156)
  t552 = extract<55:48>(v3156)
  t553 = extract<47:40>(v3156)
  t554 = extract<39:32>(v3156)
  t555 = extract<31:24>(v3156)
  t556 = extract<23:16>(v3156)
  t557 = extract<15:8>(v3156)
  t558 = extract<63:56>(v3169)
  t559 = extract<55:48>(v3169)
  t560 = extract<47:40>(v3169)
  t561 = extract<39:32>(v3169)
  t562 = extract<31:24>(v3169)
  t563 = extract<23:16>(v3169)
  t564 = extract<15:8>(v3169)
  t565 = extract<63:56>(v3182)
  t566 = extract<55:48>(v3182)
  t567 = extract<47:40>(v3182)
  t568 = extract<39:32>(v3182)
  t569 = extract<31:24>(v3182)
  t570 = extract<23:16>(v3182)
  t571 = extract<15:8>(v3182)
  t572 = extract<63:56>(v3195)
  t573 = extract<55:48>(v3195)
  t574 = extract<47:40>(v3195)
  t575 = extract<39:32>(v3195)
  t576 = extract<31:24>(v3195)
  t577 = extract<23:16>(v3195)
  t578 = extract<15:8>(v3195)
  t579 = extract<31:0>(v3225)
  t580 = (v3231 & 0x7fffffff)
  t581 = (v3242 & 0x7fffffff)
  t582 = extract<63:56>(v3225)
  t583 = extract<55:48>(v3225)
  t584 = extract<47:40>(v3225)
  t585 = extract<39:32>(v3225)
  t586 = extract<31:24>(v3225)
  t587 = extract<23:16>(v3225)
  t588 = extract<15:8>(v3225)
  t589 = extract<31:0>(v3299)
  t590 = (v3306 & 0x7fffffff)
  t591 = (v3342 & 0x7fffffff)
  t592 = extract<7:0>(v3381)
  t593 = zext<?>(v3486)
  t594 = (extract<31:0>(v4445) + zext<?>(v4454))
  t595 = extract<63:56>(v4499)
  t596 = extract<55:48>(v4499)
  t597 = extract<47:40>(v4499)
  t598 = extract<39:32>(v4499)
  t599 = extract<31:24>(v4499)
  t600 = extract<23:16>(v4499)
  t601 = extract<15:8>(v4499)
  t602 = extract<63:56>(v4567)
  t603 = extract<55:48>(v4567)
  t604 = extract<47:40>(v4567)
  t605 = extract<39:32>(v4567)
  t606 = extract<31:24>(v4567)
  t607 = extract<23:16>(v4567)
  t608 = extract<15:8>(v4567)
  t609 = extract<63:56>(v4826)
  t610 = extract<55:48>(v4826)
  t611 = extract<47:40>(v4826)
  t612 = extract<39:32>(v4826)
  t613 = extract<31:24>(v4826)
  t614 = extract<23:16>(v4826)
  t615 = extract<15:8>(v4826)
  t616 = (v4921 - v4928)
  t617 = (extract<31:0>(v4947) & extract<31:0>(v4868))
  t618 = extract<63:56>(v4992)
  t619 = extract<55:48>(v4992)
  t620 = extract<47:40>(v4992)
  t621 = extract<39:32>(v4992)
  t622 = extract<31:24>(v4991)
  t623 = extract<23:16>(v4991)
  t624 = extract<15:8>(v4991)
  t625 = extract<63:56>(v5157)
  t626 = extract<55:48>(v5157)
  t627 = extract<47:40>(v5157)
  t628 = extract<39:32>(v5157)
  t629 = extract<31:24>(v5157)
  t630 = extract<23:16>(v5157)
  t631 = extract<15:8>(v5157)
  t632 = ((v5253 == 1) ? 0x1 : 0x0)
  t633 = extract<31:0>(v5255)
  t634 = (extract<31:0>(v5273) & 0x1)
  t635 = extract<63:56>(v5276)
  t636 = extract<55:48>(v5276)
  t637 = extract<47:40>(v5276)
  t638 = extract<39:32>(v5276)
  t639 = extract<31:24>(v5275)
  t640 = extract<23:16>(v5275)
  t641 = extract<15:8>(v5275)
  t642 = extract<63:56>(v6189)
  t643 = extract<55:48>(v6189)
  t644 = extract<47:40>(v6189)
  t645 = extract<39:32>(v6189)
  t646 = extract<31:24>(v6189)
  t647 = extract<23:16>(v6189)
  t648 = extract<15:8>(v6189)
  t649 = (v6460 - v6467)
  t650 = extract<63:56>(v6552)
  t651 = extract<55:48>(v6552)
  t652 = extract<47:40>(v6552)
  t653 = extract<39:32>(v6552)
  t654 = extract<31:24>(v6552)
  t655 = extract<23:16>(v6552)
  t656 = extract<15:8>(v6552)
  t657 = extract<63:56>(v6634)
  t658 = extract<55:48>(v6634)
  t659 = extract<47:40>(v6634)
  t660 = extract<39:32>(v6634)
  t661 = extract<31:24>(v6634)
  t662 = extract<23:16>(v6634)
  t663 = extract<15:8>(v6634)
  t664 = extract<31:0>(v6657)
  t665 = extract<63:56>(v6710)
  t666 = extract<55:48>(v6710)
  t667 = extract<47:40>(v6710)
  t668 = extract<39:32>(v6710)
  t669 = extract<31:24>(v6710)
  t670 = extract<23:16>(v6710)
  t671 = extract<15:8>(v6710)
  t672 = extract<63:56>(v6731)
  t673 = extract<55:48>(v6731)
  t674 = extract<47:40>(v6731)
  t675 = extract<39:32>(v6731)
  t676 = extract<31:24>(v6731)
  t677 = extract<23:16>(v6731)
  t678 = extract<15:8>(v6731)
  t679 = (v6667 & 0x7fffffff)
  t680 = extract<31:0>(v6802)
  t681 = -(v6765)
  t682 = (v6809 + extract<31:0>(v6835))
  t683 = (v6854 & 0x7fffffff)
  t684 = (v6854 - v6812)
  t685 = (v6873 - extract<31:0>(v6852))
  t686 = (0x7fffffff & v6882)
  t687 = -(v6865)
  t688 = (extract<31:0>(v6802) + extract<31:0>(v6835))
  t689 = (v6950 & 0x7fffffff)
  t690 = (v6891 - v6865)
  t691 = (v6812 + extract<31:0>(v6852))
  t692 = -(v6992)
  t693 = (v7001 & 0x7fffffff)
  t694 = ((extract<7:0>(v6924) + (((((~(v6829) & ~(v6833)) == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) | (((~(v6942) & ~(v6946)) == 1) ? 0x1 : 0x0))) - ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7015 == 1) ? 0x1 : 0x0)) | (((~(v6984) & ~(v6988)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6924)))
  t695 = zext<?>(v7074)
  t696 = extract<63:56>(v7246)
  t697 = extract<55:48>(v7246)
  t698 = extract<47:40>(v7246)
  t699 = extract<39:32>(v7246)
  t700 = extract<31:24>(v7246)
  t701 = extract<23:16>(v7246)
  t702 = extract<15:8>(v7246)
  t703 = extract<63:56>(v7444)
  t704 = extract<55:48>(v7444)
  t705 = extract<47:40>(v7444)
  t706 = extract<39:32>(v7444)
  t707 = extract<31:24>(v7444)
  t708 = extract<23:16>(v7444)
  t709 = extract<15:8>(v7444)
  t710 = (v7480 & extract<31:0>(v7478))
  t711 = extract<63:56>(v7555)
  t712 = extract<55:48>(v7555)
  t713 = extract<47:40>(v7555)
  t714 = extract<39:32>(v7555)
  t715 = extract<31:24>(v7555)
  t716 = extract<23:16>(v7555)
  t717 = extract<15:8>(v7555)
  t718 = extract<31:0>(v7545)
  t719 = (v7576 & 0x7ffffff)
  t720 = extract<31:0>((0x7ffffe8 + v7545))
  t721 = (v7587 & 0x7ffffff)
  t722 = extract<31:0>(v7600)
  t723 = (v7607 & 0x7ffffff)
  t724 = (v7579 - v7590)
  t725 = extract<63:56>(v7639)
  t726 = extract<55:48>(v7639)
  t727 = extract<47:40>(v7639)
  t728 = extract<39:32>(v7639)
  t729 = extract<31:24>(v7639)
  t730 = extract<23:16>(v7639)
  t731 = extract<15:8>(v7639)
  t732 = extract<31:0>((v7600 + v7574))
  t733 = (v7652 + extract<31:0>(v7633))
  t734 = (v7655 & 0x7ffffff)
  t735 = (v7610 - v7680)
  t736 = ((((~(v7627) & ~(v7631)) == 1) ? 0x1 : 0x0) | (((~(v7697) & ~(v7701)) == 1) ? 0x1 : 0x0))
  t737 = zext<?>(v7712)
  t738 = (v7713 + extract<31:0>(v7688))
  t739 = (v7716 - 0x1)
  t740 = (extract<31:0>(v7924) + extract<31:0>(v7896))
  t741 = (v7926 & 0x7ffffff)
  t742 = (v7579 - v7935)
  t743 = (extract<31:0>(v7945) + extract<31:0>(v7967))
  t744 = (extract<31:0>(v7600) + v7969)
  t745 = (extract<31:0>(v8003) + extract<31:0>(v7688))
  t746 = (v7978 & 0x7ffffff)
  t747 = (v7610 - v8019)
  t748 = (v7969 & 0x7ffffff)
  t749 = (extract<31:0>(v8058) & extract<31:0>(v7967))
  t750 = (v8060 | extract<31:0>(v8042))
  t751 = (v8068 + v8010)
  t752 = extract<63:56>(v8146)
  t753 = extract<55:48>(v8146)
  t754 = extract<47:40>(v8146)
  t755 = extract<39:32>(v8146)
  t756 = extract<31:24>(v8146)
  t757 = extract<23:16>(v8146)
  t758 = extract<15:8>(v8146)
  t759 = extract<31:0>(v8219)
  t760 = (extract<31:0>(v8219) + zext<?>(v8238))
  t761 = (v8244 - (v8228 + zext<?>(v8262)))
  t762 = extract<63:56>(v8476)
  t763 = extract<55:48>(v8476)
  t764 = extract<47:40>(v8476)
  t765 = extract<39:32>(v8476)
  t766 = extract<31:24>(v8476)
  t767 = extract<23:16>(v8476)
  t768 = extract<15:8>(v8476)
  t769 = extract<63:56>(v8491)
  t770 = extract<55:48>(v8491)
  t771 = extract<47:40>(v8491)
  t772 = extract<39:32>(v8491)
  t773 = extract<31:24>(v8491)
  t774 = extract<23:16>(v8491)
  t775 = extract<15:8>(v8491)
  t776 = extract<31:0>(v8474)
  t777 = (v8518 & 0x7ffffff)
  t778 = extract<31:0>((0xffffffffffffffff + v8474))
  t779 = (v8529 & 0x7ffffff)
  t780 = extract<31:0>(v8544)
  t781 = (v8551 & 0x7ffffff)
  t782 = (v8521 - v8532)
  t783 = extract<31:0>((v8544 + v7574))
  t784 = (v8579 + extract<31:0>(v8577))
  t785 = (v8582 & 0x7ffffff)
  t786 = (v8554 - v8607)
  t787 = ((((~(v8571) & ~(v8575)) == 1) ? 0x1 : 0x0) | (((~(v8626) & ~(v8630)) == 1) ? 0x1 : 0x0))
  t788 = zext<?>(v8641)
  t789 = (v8642 + extract<31:0>(v8617))
  t790 = (v8645 - 0x1)
  t791 = extract<63:56>(v8738)
  t792 = extract<55:48>(v8738)
  t793 = extract<47:40>(v8738)
  t794 = extract<39:32>(v8738)
  t795 = extract<31:24>(v8738)
  t796 = extract<23:16>(v8738)
  t797 = extract<15:8>(v8738)
  t798 = extract<31:0>(v8718)
  t799 = (v8757 & 0x7ffffff)
  t800 = extract<31:0>((v8718 + v8542))
  t801 = (v8768 & 0x7ffffff)
  t802 = extract<31:0>(v8781)
  t803 = (v8788 & 0x7ffffff)
  t804 = (v8760 - v8771)
  t805 = (extract<31:0>(v8544) + extract<31:0>(v8814))
  t806 = (extract<31:0>(v8781) + v8816)
  t807 = (0x7ffffff & v8825)
  t808 = (extract<31:0>(v8856) + extract<31:0>(v8617))
  t809 = (v8791 - v8834)
  t810 = extract<63:56>(v8891)
  t811 = extract<55:48>(v8891)
  t812 = extract<47:40>(v8891)
  t813 = extract<39:32>(v8891)
  t814 = extract<31:24>(v8891)
  t815 = extract<23:16>(v8891)
  t816 = extract<15:8>(v8891)
  t817 = extract<63:56>(v8906)
  t818 = extract<55:48>(v8906)
  t819 = extract<47:40>(v8906)
  t820 = extract<39:32>(v8906)
  t821 = extract<31:24>(v8906)
  t822 = extract<23:16>(v8906)
  t823 = extract<15:8>(v8906)
  t824 = extract<63:56>(v8919)
  t825 = extract<55:48>(v8919)
  t826 = extract<47:40>(v8919)
  t827 = extract<39:32>(v8919)
  t828 = extract<31:24>(v8919)
  t829 = extract<23:16>(v8919)
  t830 = extract<15:8>(v8919)
  t831 = extract<63:56>(v8932)
  t832 = extract<55:48>(v8932)
  t833 = extract<47:40>(v8932)
  t834 = extract<39:32>(v8932)
  t835 = extract<31:24>(v8932)
  t836 = extract<23:16>(v8932)
  t837 = extract<15:8>(v8932)
  t838 = extract<63:56>(v8348)
  t839 = extract<55:48>(v8348)
  t840 = extract<47:40>(v8348)
  t841 = extract<39:32>(v8348)
  t842 = extract<31:24>(v8348)
  t843 = extract<23:16>(v8348)
  t844 = extract<15:8>(v8348)
  t845 = extract<63:56>(v8457)
  t846 = extract<55:48>(v8457)
  t847 = extract<47:40>(v8457)
  t848 = extract<39:32>(v8457)
  t849 = extract<31:24>(v8457)
  t850 = extract<23:16>(v8457)
  t851 = extract<15:8>(v8457)
  t852 = (v8816 & 0x7ffffff)
  t853 = (extract<31:0>(v8985) & extract<31:0>(v8814))
  t854 = (v8987 | extract<31:0>(v8969))
  t855 = (v8995 + v8863)
  t856 = extract<63:56>(v9071)
  t857 = extract<55:48>(v9071)
  t858 = extract<47:40>(v9071)
  t859 = extract<39:32>(v9071)
  t860 = extract<31:24>(v9071)
  t861 = extract<23:16>(v9071)
  t862 = extract<15:8>(v9071)
  t863 = extract<63:56>(v9193)
  t864 = extract<55:48>(v9193)
  t865 = extract<47:40>(v9193)
  t866 = extract<39:32>(v9193)
  t867 = extract<31:24>(v9193)
  t868 = extract<23:16>(v9193)
  t869 = extract<15:8>(v9193)
  t870 = extract<63:56>(v9324)
  t871 = extract<55:48>(v9324)
  t872 = extract<47:40>(v9324)
  t873 = extract<39:32>(v9324)
  t874 = extract<31:24>(v9324)
  t875 = extract<23:16>(v9324)
  t876 = extract<15:8>(v9324)
  t877 = extract<7:0>(v9591)
  t878 = (0x2 * extract<7:0>(v9591))
  t879 = (0x3 * extract<7:0>(v9591))
  t880 = (0x4 * extract<7:0>(v9591))
  t881 = (0x5 * extract<7:0>(v9591))
  t882 = (0x6 * extract<7:0>(v9591))
  t883 = (0x7 * extract<7:0>(v9591))
  t884 = (0x8 * extract<7:0>(v9591))
  t885 = (0x9 * extract<7:0>(v9591))
  t886 = (0xa * extract<7:0>(v9591))
  t887 = (0xb * extract<7:0>(v9591))
  t888 = (0xc * extract<7:0>(v9591))
  t889 = (0xd * extract<7:0>(v9591))
  t890 = (0xe * extract<7:0>(v9591))
  t891 = (0xf * extract<7:0>(v9591))
  t892 = (0x10 * extract<7:0>(v9591))
  t893 = (0x11 * extract<7:0>(v9591))
  t894 = (0x12 * extract<7:0>(v9591))
  t895 = (0x13 * extract<7:0>(v9591))
  t896 = (0x14 * extract<7:0>(v9591))
  t897 = (0x15 * extract<7:0>(v9591))
  t898 = (0x16 * extract<7:0>(v9591))
  t899 = (0x17 * extract<7:0>(v9591))
  t900 = (0x18 * extract<7:0>(v9591))
  t901 = (0x19 * extract<7:0>(v9591))
  t902 = (0x1a * extract<7:0>(v9591))
  t903 = (0x1b * extract<7:0>(v9591))
  t904 = (0x1c * extract<7:0>(v9591))
  t905 = (0x1d * extract<7:0>(v9591))
  t906 = (0x1e * extract<7:0>(v9591))
  t907 = (0x1f * extract<7:0>(v9591))
  t908 = (0x20 * extract<7:0>(v9591))
  t909 = (0x21 * extract<7:0>(v9591))
  t910 = (0x22 * extract<7:0>(v9591))
  t911 = (0x23 * extract<7:0>(v9591))
  t912 = (0x24 * extract<7:0>(v9591))
  t913 = (0x25 * extract<7:0>(v9591))
  t914 = (0x26 * extract<7:0>(v9591))
  t915 = (0x27 * extract<7:0>(v9591))
  t916 = (0x28 * extract<7:0>(v9591))
  t917 = (0x29 * extract<7:0>(v9591))
  t918 = (0x2a * extract<7:0>(v9591))
  t919 = (0x2b * extract<7:0>(v9591))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d64c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb8340: mov rbp, rsp
    rbp = v2770;

    // 0x140bb834a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140bb8352: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140bb835e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bb839d: mov r8, rcx
    r8 = v2861;

    // 0x140bb83b1: mov rcx, rsi
    rcx = v2794;

    // 0x140bb83b4: sub rcx, r13
    rcx = t1;

    // 0x140bb83b7: add rcx, rax
    rcx = t2;

    // 0x140bb83ba: sub rcx, r10
    rcx = t3;

    // 0x140bb83c7: add rdx, rcx
    rdx = t4;

    // 0x140bb83ca: imul rdx, r8
    rdx = v2913;

    // 0x140bb83ee: mov rsi, r9
    rsi = v2807;

    // 0x140bb8402: mov r8, r9
    r8 = v2973;

    // 0x140bb8408: sub r8, rdx
    r8 = t5;

    // 0x140bb8415: add r11, r8
    r11 = t6;

    // 0x140bb841b: add r10, rdx
    r10 = t7;

    // 0x140bb841e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bb8429: imul r11, rcx
    r11 = v3001;

    // 0x140bb842d: mov r8, rcx
    r8 = v2969;

    // 0x140bb8430: add r10, r11
    r10 = t8;

    // 0x140bb8433: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bb843c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bb8451: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140bb845d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140bb8469: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bb8475: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bb8484: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140bb8490: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140bb849f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140bb84ab: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140bb84b7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140bb84ef: imul rdi, rdx
    rdi = t9;

    // 0x140bb84f8: mov r15d, edi
    r15 = t10;

    // 0x140bb84fb: and r15d, ebx
    r15 = t11;

    // 0x140bb84fe: lea r11d, [rax + rdi]
    r11 = t12;

    // 0x140bb8502: and r11d, ebx
    r11 = t13;

    // 0x140bb850c: mov r12, rax
    r12 = v3210;

    // 0x140bb850f: mov rsi, rax
    rsi = v3210;

    // 0x140bb851d: mov rax, rdi
    rax = v3225;

    // 0x140bb8527: shr rax, 0x1f
    rax = t14;

    // 0x140bb852b: mov edx, eax
    rdx = t15;

    // 0x140bb852d: and edx, ebx
    rdx = t16;

    // 0x140bb853c: add eax, r12d
    rax = t17;

    // 0x140bb853f: mov r15d, eax
    r15 = t17;

    // 0x140bb8542: shl rax, 0x1f
    rax = t18;

    // 0x140bb8546: or r11, rax
    r11 = t19;

    // 0x140bb854d: shr rdi, 0x3e
    rdi = t20;

    // 0x140bb8551: add dil, sil
    rdi = v3374;

    // 0x140bb8554: and r15d, ebx
    r15 = t21;

    // 0x140bb8564: sete dl
    rdx = t22;

    // 0x140bb856d: add r14b, dil
    r14 = t23;

    // 0x140bb857a: and r11, rax
    r11 = t24;

    // 0x140bb858a: mov rcx, rax
    rcx = v3449;

    // 0x140bb8597: add rcx, r11
    rcx = t25;

    // 0x140bb859a: movzx edx, r14b
    rdx = t26;

    // 0x140bb859e: shl rdx, 0x3e
    rdx = t27;

    // 0x140bb85a2: add rcx, rdx
    rcx = t28;

    // 0x140bb85a8: imul rcx, qword ptr [rbp - 8]
    rcx = v3497;

    // 0x140bb85ad: sub rax, rcx
    rax = t29;

    // 0x140bb85b3: add r10, rcx
    r10 = t30;

    // 0x140bb85b6: imul rax, r8
    rax = v3517;

    // 0x140bb85ba: add r10, rax
    r10 = t31;

    // 0x140bb85c7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x140bb85e0: mov rdx, rcx
    rdx = v3581;

    // 0x140bb85fc: mov r13, qword ptr [rbp - 0x40]
    r13 = v3117;

    // 0x140bb8603: mov rax, rcx
    rax = v3604;

    // 0x140bb8606: mov r12, rcx
    r12 = v3604;

    // 0x140bb8628: add r9, rcx
    r9 = v3649;

    // 0x140bb8653: mov rbx, rdi
    rbx = v3598;

    // 0x140bb8656: xor rbx, rdx
    rbx = v3703;

    // 0x140bb865d: mov rcx, rbx
    rcx = v3714;

    // 0x140bb8664: mov r14, rbx
    r14 = v3714;

    // 0x140bb868c: mov rdx, rdi
    rdx = v3598;

    // 0x140bb868f: xor rdx, rax
    rdx = v3764;

    // 0x140bb8696: mov rcx, rdx
    rcx = v3775;

    // 0x140bb869d: mov r15, rdx
    r15 = v3775;

    // 0x140bb86bb: mov rdx, rdi
    rdx = v3598;

    // 0x140bb86be: mov r9, rdi
    r9 = v3598;

    // 0x140bb86c8: xor rdx, rax
    rdx = v3822;

    // 0x140bb86cf: mov rcx, rdx
    rcx = v3846;

    // 0x140bb86d6: mov rbx, rdx
    rbx = v3846;

    // 0x140bb8722: or rax, rcx
    rax = v3877;

    // 0x140bb8733: mov rdx, r9
    rdx = v3826;

    // 0x140bb8736: xor rdx, rax
    rdx = v3958;

    // 0x140bb873d: mov rcx, rdx
    rcx = v3969;

    // 0x140bb8744: mov rbx, rdx
    rbx = v3969;

    // 0x140bb878b: imul r11, rax
    r11 = v3745;

    // 0x140bb8792: mov rbx, qword ptr [rbp - 8]
    rbx = v2861;

    // 0x140bb8796: imul rcx, rbx
    rcx = v4080;

    // 0x140bb87be: mov r9, r8
    r9 = v3042;

    // 0x140bb87c5: imul r10, r8
    r10 = v4115;

    // 0x140bb87e7: add rdi, rax
    rdi = v4182;

    // 0x140bb881b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3104;

    // 0x140bb881f: mov rax, rsi
    rax = v4249;

    // 0x140bb8822: shr rax, 0x29
    rax = t32;

    // 0x140bb8826: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3143;

    // 0x140bb882e: mov r11, rdx
    r11 = v4260;

    // 0x140bb8831: mov rdi, rdx
    rdi = v4260;

    // 0x140bb883c: add r11, rax
    r11 = v4262;

    // 0x140bb883f: imul r10, rbx
    r10 = v4241;

    // 0x140bb884d: mov rax, rdi
    rax = v4268;

    // 0x140bb8853: and rdx, rsi
    rdx = t33;

    // 0x140bb8859: mov r12, r11
    r12 = v4281;

    // 0x140bb8864: add r11, rax
    r11 = v4311;

    // 0x140bb886a: mov rsi, r11
    rsi = v4332;

    // 0x140bb886d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3169;

    // 0x140bb8874: add rsi, rsi
    rsi = v4352;

    // 0x140bb8877: lea rax, [r11 + rdi]
    rax = v4350;

    // 0x140bb887b: mov rdx, rax
    rdx = v4367;

    // 0x140bb887e: sub rax, rsi
    rax = v4367;

    // 0x140bb8885: mov r15, r11
    r15 = v4332;

    // 0x140bb888f: mov rsi, rdi
    rsi = v4350;

    // 0x140bb8892: shr rdi, 0x24
    rdi = t34;

    // 0x140bb8896: mov r8, rdi
    r8 = v4404;

    // 0x140bb8899: mov rdi, r11
    rdi = v4332;

    // 0x140bb88b0: and rdx, r8
    rdx = t35;

    // 0x140bb88b3: shr rsi, 0x25
    rsi = t36;

    // 0x140bb88ba: adc r15d, esi
    r15 = t37;

    // 0x140bb88bd: and rax, r8
    rax = t38;

    // 0x140bb88c3: sbb r15d, r11d
    r15 = t37;

    // 0x140bb88c6: shl r15, 0x25
    r15 = t39;

    // 0x140bb88ca: or r15, rax
    r15 = t40;

    // 0x140bb88de: mov rax, r15
    rax = v4499;

    // 0x140bb88e1: sub rax, rcx
    rax = t41;

    // 0x140bb88ee: add rdx, rax
    rdx = t42;

    // 0x140bb88fe: imul rdx, r9
    rdx = v4545;

    // 0x140bb8902: add rax, rdx
    rax = t43;

    // 0x140bb8916: mov r10, qword ptr [rbp - 0x60]
    r10 = v3182;

    // 0x140bb891a: mov r8, r10
    r8 = v4588;

    // 0x140bb891d: xor r8, rdx
    r8 = t44;

    // 0x140bb8920: imul r8, rdx
    r8 = t45;

    // 0x140bb8924: mov rcx, r8
    rcx = v4599;

    // 0x140bb8927: shr rcx, 0x3c
    rcx = t46;

    // 0x140bb892b: mov rax, r8
    rax = v4599;

    // 0x140bb892e: shr rax, 0x20
    rax = t47;

    // 0x140bb8932: shr rax, cl
    rax = t48;

    // 0x140bb893f: mov rdi, r10
    rdi = v4588;

    // 0x140bb8942: mov r11, r10
    r11 = v4588;

    // 0x140bb8945: xor rdi, rsi
    rdi = t49;

    // 0x140bb8948: imul rdi, rsi
    rdi = t50;

    // 0x140bb894c: mov rcx, rdi
    rcx = v4641;

    // 0x140bb894f: shr rcx, 0x3c
    rcx = t51;

    // 0x140bb8953: mov r10, rdi
    r10 = v4641;

    // 0x140bb8956: shr r10, 0x20
    r10 = t52;

    // 0x140bb895a: shr r10, cl
    r10 = t53;

    // 0x140bb895d: xor rax, r8
    rax = t54;

    // 0x140bb8960: imul rax, rdx
    rax = t55;

    // 0x140bb8964: xor r10, rdi
    r10 = t56;

    // 0x140bb8967: imul r10, rsi
    r10 = t57;

    // 0x140bb8975: mov rdi, r11
    rdi = v4632;

    // 0x140bb8978: xor rdi, rsi
    rdi = t58;

    // 0x140bb897b: imul rdi, rsi
    rdi = t59;

    // 0x140bb897f: mov rcx, rdi
    rcx = v4703;

    // 0x140bb8982: shr rcx, 0x3c
    rcx = t60;

    // 0x140bb8986: mov rdx, rdi
    rdx = v4703;

    // 0x140bb8989: shr rdx, 0x20
    rdx = t61;

    // 0x140bb898d: shr rdx, cl
    rdx = t62;

    // 0x140bb8990: xor rdx, rdi
    rdx = t63;

    // 0x140bb8993: imul rdx, rsi
    rdx = t64;

    // 0x140bb8997: xor rdx, rax
    rdx = t65;

    // 0x140bb89a4: mov rdi, r11
    rdi = v4632;

    // 0x140bb89a7: xor rdi, rsi
    rdi = t66;

    // 0x140bb89aa: imul rdi, rsi
    rdi = t67;

    // 0x140bb89ae: mov rcx, rdi
    rcx = v4761;

    // 0x140bb89b1: shr rcx, 0x3c
    rcx = t68;

    // 0x140bb89b5: mov r8, rdi
    r8 = v4761;

    // 0x140bb89b8: shr r8, 0x20
    r8 = t69;

    // 0x140bb89bc: shr r8, cl
    r8 = t70;

    // 0x140bb89c9: xor rcx, rdx
    rcx = t71;

    // 0x140bb89cc: xor r8, rdi
    r8 = t72;

    // 0x140bb89cf: imul r8, rsi
    r8 = t73;

    // 0x140bb89d3: xor r8, rax
    r8 = t74;

    // 0x140bb89e0: xor rsi, r8
    rsi = t75;

    // 0x140bb89e3: xor r10, rax
    r10 = t76;

    // 0x140bb89f7: add rdx, r10
    rdx = t77;

    // 0x140bb89fd: or rsi, rcx
    rsi = t78;

    // 0x140bb8a00: sete r8b
    r8 = t79;

    // 0x140bb8a0e: mov rdi, r11
    rdi = v4632;

    // 0x140bb8a11: xor rdi, rsi
    rdi = t80;

    // 0x140bb8a14: imul rdi, rsi
    rdi = t81;

    // 0x140bb8a18: mov rcx, rdi
    rcx = v4881;

    // 0x140bb8a1b: shr rcx, 0x3c
    rcx = t82;

    // 0x140bb8a1f: mov r10, rdi
    r10 = v4881;

    // 0x140bb8a22: shr r10, 0x20
    r10 = t83;

    // 0x140bb8a26: shr r10, cl
    r10 = t84;

    // 0x140bb8a29: xor r10, rdi
    r10 = t85;

    // 0x140bb8a2c: imul r10, rsi
    r10 = t86;

    // 0x140bb8a30: xor r10, rax
    r10 = t87;

    // 0x140bb8a42: sete cl
    rcx = t88;

    // 0x140bb8a45: mov rdi, rcx
    rdi = v4945;

    // 0x140bb8a52: mov r15, qword ptr [rbp - 0x58]
    r15 = v3065;

    // 0x140bb8a56: mov rsi, r15
    rsi = v4951;

    // 0x140bb8a59: xor rsi, rax
    rsi = t89;

    // 0x140bb8a5c: imul rsi, rax
    rsi = t90;

    // 0x140bb8a60: mov rcx, rsi
    rcx = v4962;

    // 0x140bb8a63: shr rcx, 0x3c
    rcx = t91;

    // 0x140bb8a67: mov r10, rsi
    r10 = v4962;

    // 0x140bb8a6a: shr r10, 0x20
    r10 = t92;

    // 0x140bb8a6e: shr r10, cl
    r10 = t93;

    // 0x140bb8a71: and edi, r8d
    rdi = t94;

    // 0x140bb8a74: mov r11, rdi
    r11 = v4992;

    // 0x140bb8a7b: xor r10, rsi
    r10 = t95;

    // 0x140bb8a7e: imul r10, rax
    r10 = t96;

    // 0x140bb8a8c: mov rdi, r15
    rdi = v4951;

    // 0x140bb8a8f: xor rdi, rsi
    rdi = t97;

    // 0x140bb8a92: imul rdi, rsi
    rdi = t98;

    // 0x140bb8a96: mov rcx, rdi
    rcx = v5034;

    // 0x140bb8a99: shr rcx, 0x3c
    rcx = t99;

    // 0x140bb8a9d: mov rax, rdi
    rax = v5034;

    // 0x140bb8aa0: shr rax, 0x20
    rax = t100;

    // 0x140bb8aa4: shr rax, cl
    rax = t101;

    // 0x140bb8aa7: xor rax, rdi
    rax = t102;

    // 0x140bb8aaa: imul rax, rsi
    rax = t103;

    // 0x140bb8aae: xor r10, rax
    r10 = t104;

    // 0x140bb8abb: mov rdi, r15
    rdi = v4951;

    // 0x140bb8abe: xor rdi, rsi
    rdi = t105;

    // 0x140bb8ac1: imul rdi, rsi
    rdi = t106;

    // 0x140bb8ac5: mov rcx, rdi
    rcx = v5092;

    // 0x140bb8ac8: shr rcx, 0x3c
    rcx = t107;

    // 0x140bb8acc: mov r8, rdi
    r8 = v5092;

    // 0x140bb8acf: shr r8, 0x20
    r8 = t108;

    // 0x140bb8ad3: shr r8, cl
    r8 = t109;

    // 0x140bb8ae0: xor rcx, r10
    rcx = t110;

    // 0x140bb8ae3: xor r8, rdi
    r8 = t111;

    // 0x140bb8ae6: imul r8, rsi
    r8 = t112;

    // 0x140bb8aea: xor r8, rax
    r8 = t113;

    // 0x140bb8af7: xor rsi, r8
    rsi = t114;

    // 0x140bb8afa: or rsi, rcx
    rsi = t115;

    // 0x140bb8afd: mov r9, rsi
    r9 = v5157;

    // 0x140bb8b11: mov rdi, r15
    rdi = v4951;

    // 0x140bb8b14: xor rdi, rsi
    rdi = t116;

    // 0x140bb8b17: imul rdi, rsi
    rdi = t117;

    // 0x140bb8b1b: mov rcx, rdi
    rcx = v5188;

    // 0x140bb8b1e: shr rcx, 0x3c
    rcx = t118;

    // 0x140bb8b22: mov r8, rdi
    r8 = v5188;

    // 0x140bb8b25: shr r8, 0x20
    r8 = t119;

    // 0x140bb8b29: shr r8, cl
    r8 = t120;

    // 0x140bb8b2c: xor r8, rdi
    r8 = t121;

    // 0x140bb8b2f: imul r8, rsi
    r8 = t122;

    // 0x140bb8b33: xor r8, rax
    r8 = t123;

    // 0x140bb8b36: imul rdx, r11
    rdx = t124;

    // 0x140bb8b46: xor rax, r8
    rax = t125;

    // 0x140bb8b49: sete cl
    rcx = t126;

    // 0x140bb8b52: or rax, r9
    rax = t127;

    // 0x140bb8b5a: setne al
    rax = t128;

    // 0x140bb8b5d: and eax, ebx
    rax = t129;

    // 0x140bb8b5f: mov r9, rax
    r9 = v5276;

    // 0x140bb8b66: mov r10, qword ptr [rbp - 0x20]
    r10 = v4040;

    // 0x140bb8b7b: mov r13, qword ptr [rbp - 0x98]
    r13 = v3598;

    // 0x140bb8b82: mov rsi, r13
    rsi = v5318;

    // 0x140bb8b85: xor rsi, rax
    rsi = v5316;

    // 0x140bb8b8c: mov rcx, rsi
    rcx = v5329;

    // 0x140bb8b93: mov r8, rsi
    r8 = v5329;

    // 0x140bb8bb8: sub rdi, rdx
    rdi = t130;

    // 0x140bb8bbb: imul rdi, r9
    rdi = t131;

    // 0x140bb8bbf: add rdi, rdx
    rdi = t132;

    // 0x140bb8bc2: mov rax, r8
    rax = v5369;

    // 0x140bb8bc5: sub rax, rdi
    rax = t133;

    // 0x140bb8bd2: add r11, rax
    r11 = t134;

    // 0x140bb8bd5: imul r11, r10
    r11 = v5421;

    // 0x140bb8be3: mov r9, qword ptr [rbp - 0x48]
    r9 = v3143;

    // 0x140bb8be7: mov rsi, r9
    rsi = v5435;

    // 0x140bb8bea: xor rsi, rax
    rsi = v5433;

    // 0x140bb8bf1: mov rcx, rsi
    rcx = v5446;

    // 0x140bb8bf8: mov r8, rsi
    r8 = v5446;

    // 0x140bb8c02: add r11, rdi
    r11 = t135;

    // 0x140bb8c16: mov rsi, r9
    rsi = v5435;

    // 0x140bb8c19: mov r10, r9
    r10 = v5435;

    // 0x140bb8c1c: xor rsi, rax
    rsi = v5494;

    // 0x140bb8c23: mov rcx, rsi
    rcx = v5507;

    // 0x140bb8c2a: mov rdi, rsi
    rdi = v5507;

    // 0x140bb8c55: mov r8, r9
    r8 = v5435;

    // 0x140bb8c58: xor r8, rsi
    r8 = v5563;

    // 0x140bb8c5f: mov rcx, r8
    rcx = v5574;

    // 0x140bb8c66: mov r9, r8
    r9 = v5574;

    // 0x140bb8c87: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x140bb8c8e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3042;

    // 0x140bb8ca2: sub r15, r11
    r15 = t136;

    // 0x140bb8ca5: imul r15, rsi
    r15 = v5656;

    // 0x140bb8cb9: mov r8, r10
    r8 = v5498;

    // 0x140bb8cbc: xor r8, rsi
    r8 = v5677;

    // 0x140bb8cc3: mov rcx, r8
    rcx = v5688;

    // 0x140bb8cca: mov r9, r8
    r9 = v5688;

    // 0x140bb8cdb: mov rsi, rbx
    rsi = v5634;

    // 0x140bb8cff: mov rdx, rcx
    rdx = v5760;

    // 0x140bb8d10: mov rsi, r10
    rsi = v5498;

    // 0x140bb8d13: xor rsi, rax
    rsi = v5780;

    // 0x140bb8d1a: mov rcx, rsi
    rcx = v5791;

    // 0x140bb8d21: mov r9, rsi
    r9 = v5791;

    // 0x140bb8d35: sub r9, r11
    r9 = t137;

    // 0x140bb8d38: sub r9, r15
    r9 = t138;

    // 0x140bb8d45: mov rdi, r10
    rdi = v5498;

    // 0x140bb8d48: xor rdi, rax
    rdi = v5854;

    // 0x140bb8d4f: mov rcx, rdi
    rcx = v5865;

    // 0x140bb8d56: mov r8, rdi
    r8 = v5865;

    // 0x140bb8d6a: add rsi, r9
    rsi = t139;

    // 0x140bb8d7e: mov r9, r10
    r9 = v5498;

    // 0x140bb8d81: xor r9, rax
    r9 = v5915;

    // 0x140bb8d88: mov rcx, r9
    rcx = v5926;

    // 0x140bb8d8f: mov rdi, r9
    rdi = v5926;

    // 0x140bb8dad: mov r9, r10
    r9 = v5498;

    // 0x140bb8db0: mov rbx, r10
    rbx = v5498;

    // 0x140bb8db3: xor r9, rax
    r9 = v5973;

    // 0x140bb8dba: mov rcx, r9
    rcx = v5986;

    // 0x140bb8dc1: mov r10, r9
    r10 = v5986;

    // 0x140bb8dfc: mov r9, rbx
    r9 = v5977;

    // 0x140bb8dff: xor r9, r8
    r9 = v6058;

    // 0x140bb8e06: mov rcx, r9
    rcx = v6069;

    // 0x140bb8e0d: mov r10, r9
    r10 = v6069;

    // 0x140bb8e44: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3156;

    // 0x140bb8e4b: mov r8, rdx
    r8 = v6147;

    // 0x140bb8e4e: xor r8, rax
    r8 = t140;

    // 0x140bb8e51: imul r8, rax
    r8 = t141;

    // 0x140bb8e55: mov rcx, r8
    rcx = v6158;

    // 0x140bb8e58: shr rcx, 0x3c
    rcx = t142;

    // 0x140bb8e5c: mov rdi, r8
    rdi = v6158;

    // 0x140bb8e5f: shr rdi, 0x20
    rdi = t143;

    // 0x140bb8e63: shr rdi, cl
    rdi = t144;

    // 0x140bb8e70: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x140bb8e74: mov r14, qword ptr [rbp - 0x78]
    r14 = v3657;

    // 0x140bb8e7c: xor rdi, r8
    rdi = t145;

    // 0x140bb8e7f: imul rdi, rax
    rdi = t146;

    // 0x140bb8e8d: mov r9, rdx
    r9 = v6147;

    // 0x140bb8e90: xor r9, r8
    r9 = t147;

    // 0x140bb8e93: imul r9, r8
    r9 = t148;

    // 0x140bb8e97: mov rcx, r9
    rcx = v6226;

    // 0x140bb8e9a: shr rcx, 0x3c
    rcx = t149;

    // 0x140bb8e9e: mov rax, r9
    rax = v6226;

    // 0x140bb8ea1: shr rax, 0x20
    rax = t150;

    // 0x140bb8ea5: shr rax, cl
    rax = t151;

    // 0x140bb8ea8: xor rax, r9
    rax = t152;

    // 0x140bb8eab: imul rax, r8
    rax = t153;

    // 0x140bb8eaf: xor rax, rdi
    rax = t154;

    // 0x140bb8ebc: mov r9, rdx
    r9 = v6147;

    // 0x140bb8ebf: xor r9, r8
    r9 = t155;

    // 0x140bb8ec2: imul r9, r8
    r9 = t156;

    // 0x140bb8ec6: mov rcx, r9
    rcx = v6284;

    // 0x140bb8ec9: shr rcx, 0x3c
    rcx = t157;

    // 0x140bb8ecd: mov r10, r9
    r10 = v6284;

    // 0x140bb8ed0: shr r10, 0x20
    r10 = t158;

    // 0x140bb8ed4: shr r10, cl
    r10 = t159;

    // 0x140bb8ee1: xor rcx, rax
    rcx = t160;

    // 0x140bb8ee4: xor r10, r9
    r10 = t161;

    // 0x140bb8ee7: imul r10, r8
    r10 = t162;

    // 0x140bb8eeb: xor r10, rdi
    r10 = t163;

    // 0x140bb8ef8: xor rax, r10
    rax = t164;

    // 0x140bb8efb: mov r9, qword ptr [rbp - 0x28]
    r9 = v3581;

    // 0x140bb8f06: lea r14, [r15 + rsi]
    r14 = v5664;

    // 0x140bb8f0a: add r14, r11
    r14 = t165;

    // 0x140bb8f17: sub r8, r14
    r8 = t166;

    // 0x140bb8f1e: or rax, rcx
    rax = t167;

    // 0x140bb8f21: sete al
    rax = t168;

    // 0x140bb8f24: and al, r9b
    rax = t169;

    // 0x140bb8f31: mov r10, rdx
    r10 = v6147;

    // 0x140bb8f34: xor r10, r9
    r10 = t170;

    // 0x140bb8f37: imul r10, r9
    r10 = t171;

    // 0x140bb8f3b: mov rcx, r10
    rcx = v6420;

    // 0x140bb8f3e: shr rcx, 0x3c
    rcx = t172;

    // 0x140bb8f42: mov rbx, r10
    rbx = v6420;

    // 0x140bb8f45: shr rbx, 0x20
    rbx = t173;

    // 0x140bb8f49: shr rbx, cl
    rbx = t174;

    // 0x140bb8f4c: xor rbx, r10
    rbx = t175;

    // 0x140bb8f4f: imul rbx, r9
    rbx = t176;

    // 0x140bb8f53: xor rbx, rdi
    rbx = t177;

    // 0x140bb8f68: sete cl
    rcx = t178;

    // 0x140bb8f70: mov rbx, rcx
    rbx = v6483;

    // 0x140bb8f81: xor rdx, rax
    rdx = t179;

    // 0x140bb8f84: imul rdx, rax
    rdx = t180;

    // 0x140bb8f88: mov rcx, rdx
    rcx = v6512;

    // 0x140bb8f8b: shr rcx, 0x3c
    rcx = t181;

    // 0x140bb8f8f: mov r10, rdx
    r10 = v6512;

    // 0x140bb8f92: shr r10, 0x20
    r10 = t182;

    // 0x140bb8f96: shr r10, cl
    r10 = t183;

    // 0x140bb8f99: xor r10, rdx
    r10 = t184;

    // 0x140bb8f9c: imul r10, rax
    r10 = t185;

    // 0x140bb8fa0: xor r10, rdi
    r10 = t186;

    // 0x140bb8fa7: mov rax, r10
    rax = v6552;

    // 0x140bb8faa: sub rax, r11
    rax = t187;

    // 0x140bb8fad: sub rax, r15
    rax = t188;

    // 0x140bb8fb0: sub rax, rsi
    rax = v6580;

    // 0x140bb8fb3: sub rax, r8
    rax = v6588;

    // 0x140bb8fc0: add rcx, rax
    rcx = t189;

    // 0x140bb8fc3: add r14, qword ptr [rbp - 0xb8]
    r14 = t190;

    // 0x140bb8fca: add r14, r8
    r14 = v6614;

    // 0x140bb8fd1: add r14, rcx
    r14 = v6622;

    // 0x140bb8fdb: mov r15, r13
    r15 = v5318;

    // 0x140bb8fe1: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3091;

    // 0x140bb8fe8: or eax, edx
    rax = t191;

    // 0x140bb8fea: lea r14d, [rdx + r13]
    r14 = t192;

    // 0x140bb8fee: mov r8, rdx
    r8 = v6657;

    // 0x140bb8ff1: mov r9d, r14d
    r9 = t192;

    // 0x140bb9000: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3210;

    // 0x140bb900a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3052;

    // 0x140bb900e: sub rcx, r13
    rcx = v6708;

    // 0x140bb9015: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb9019: imul rax, rcx
    rax = t193;

    // 0x140bb9021: add r13, rax
    r13 = v6731;

    // 0x140bb902e: and r9d, ecx
    r9 = t194;

    // 0x140bb9034: mov rsi, r15
    rsi = v6653;

    // 0x140bb903f: mov r11, r8
    r11 = v6670;

    // 0x140bb9042: mov r12, r8
    r12 = v6670;

    // 0x140bb9045: shr r11, 0x1f
    r11 = t195;

    // 0x140bb9049: lea ebx, [rsi + r11]
    rbx = t196;

    // 0x140bb904d: or esi, r11d
    rsi = t197;

    // 0x140bb9055: seta dil
    rdi = t198;

    // 0x140bb905f: seta r8b
    r8 = t199;

    // 0x140bb9063: add ebx, edi
    rbx = t200;

    // 0x140bb9065: mov r10d, ebx
    r10 = t200;

    // 0x140bb9068: and r10d, ecx
    r10 = t201;

    // 0x140bb906b: sub ebx, esi
    rbx = t202;

    // 0x140bb906d: sub ebx, r8d
    rbx = t203;

    // 0x140bb9070: and ecx, ebx
    rcx = t204;

    // 0x140bb9072: shl rbx, 0x1f
    rbx = t205;

    // 0x140bb9076: or r14, rbx
    r14 = v6899;

    // 0x140bb9079: mov r9, r15
    r9 = v6653;

    // 0x140bb9080: mov rax, r12
    rax = v6800;

    // 0x140bb9083: shr rax, 0x3e
    rax = t206;

    // 0x140bb908a: or r12b, al
    r12 = t207;

    // 0x140bb9090: seta bl
    rbx = t208;

    // 0x140bb9093: add r11d, edi
    r11 = t209;

    // 0x140bb909d: sete r11b
    r11 = t210;

    // 0x140bb90a1: and dil, r11b
    rdi = t211;

    // 0x140bb90a4: or dil, bl
    rdi = t212;

    // 0x140bb90aa: seta bl
    rbx = t213;

    // 0x140bb90ad: add esi, r8d
    rsi = t214;

    // 0x140bb90b0: neg esi
    rsi = t215;

    // 0x140bb90b8: sete sil
    rsi = t216;

    // 0x140bb90bc: add r9b, al
    r9 = t207;

    // 0x140bb90bf: add r9b, dil
    r9 = t217;

    // 0x140bb90c2: and r8b, sil
    r8 = t218;

    // 0x140bb90c5: or r8b, bl
    r8 = t219;

    // 0x140bb90c8: add r8b, r12b
    r8 = t220;

    // 0x140bb90cb: sub r9b, r8b
    r9 = t221;

    // 0x140bb90d8: and r14, rax
    r14 = t222;

    // 0x140bb90db: movzx eax, r9b
    rax = t223;

    // 0x140bb90df: shl rax, 0x3e
    rax = t224;

    // 0x140bb90e3: sub r14, r13
    r14 = t225;

    // 0x140bb90e6: add r14, rax
    r14 = t226;

    // 0x140bb90e9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5276;

    // 0x140bb90ed: imul r14, r10
    r14 = t227;

    // 0x140bb90f1: mov rax, qword ptr [rbp - 0x70]
    rax = v6731;

    // 0x140bb90f5: add rax, r14
    rax = t228;

    // 0x140bb90f8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6710;

    // 0x140bb90fc: sub rdi, rax
    rdi = t229;

    // 0x140bb90ff: mov r9, qword ptr [rbp - 0x20]
    r9 = v5298;

    // 0x140bb9103: mov rax, r9
    rax = v7127;

    // 0x140bb9106: imul rax, rdi
    rax = v7119;

    // 0x140bb910a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x140bb910e: sub rcx, r13
    rcx = t230;

    // 0x140bb9111: sub rcx, rax
    rcx = t231;

    // 0x140bb9114: sub rcx, r14
    rcx = t232;

    // 0x140bb9117: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5636;

    // 0x140bb911b: imul rcx, rbx
    rcx = v7153;

    // 0x140bb911f: mov rsi, rcx
    rsi = v7163;

    // 0x140bb9122: mov r11, qword ptr [rbp - 8]
    r11 = v6351;

    // 0x140bb9126: mov rcx, r11
    rcx = v7169;

    // 0x140bb9129: mov r8, qword ptr [rbp - 0x50]
    r8 = v5760;

    // 0x140bb912d: or rcx, r8
    rcx = v7173;

    // 0x140bb9134: mov r12, qword ptr [rbp - 0x28]
    r12 = v6483;

    // 0x140bb9138: or rcx, r12
    rcx = v7193;

    // 0x140bb913b: sub rdi, rax
    rdi = t233;

    // 0x140bb913e: sub rdi, rsi
    rdi = t234;

    // 0x140bb9145: add r14, r13
    r14 = t235;

    // 0x140bb9148: add r14, rax
    r14 = t236;

    // 0x140bb914b: add r14, rsi
    r14 = t237;

    // 0x140bb914e: add r14, rdi
    r14 = v7238;

    // 0x140bb9155: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3065;

    // 0x140bb9159: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3182;

    // 0x140bb915d: sub rdx, rsi
    rdx = t238;

    // 0x140bb9160: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140bb916a: mov rdi, r15
    rdi = v6653;

    // 0x140bb9170: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb9174: imul rax, rdx
    rax = t239;

    // 0x140bb9178: mov rcx, rdx
    rcx = v7269;

    // 0x140bb917b: mov rdx, rsi
    rdx = v7267;

    // 0x140bb917e: add rdx, rax
    rdx = t240;

    // 0x140bb9181: sub rdi, rdx
    rdi = t241;

    // 0x140bb9184: imul rdi, r10
    rdi = t242;

    // 0x140bb9188: add rax, rdi
    rax = t243;

    // 0x140bb918b: sub rcx, rax
    rcx = t244;

    // 0x140bb918e: sub r15, rdx
    r15 = t241;

    // 0x140bb9191: sub r15, rdi
    r15 = t245;

    // 0x140bb9194: add rdi, rdx
    rdi = t246;

    // 0x140bb9197: imul r15, r9
    r15 = v7357;

    // 0x140bb919b: sub rcx, r15
    rcx = t247;

    // 0x140bb919e: add rdi, r15
    rdi = t248;

    // 0x140bb91a1: or r8, rbx
    r8 = v7161;

    // 0x140bb91a4: mov rdx, r12
    rdx = v7193;

    // 0x140bb91a7: or rdx, r11
    rdx = v7169;

    // 0x140bb91aa: or rdx, r8
    rdx = v7393;

    // 0x140bb91b5: mov rax, rcx
    rax = v7377;

    // 0x140bb91b8: imul rax, rdx
    rax = v7438;

    // 0x140bb91bc: add rdi, rax
    rdi = t249;

    // 0x140bb91cd: sete al
    rax = t250;

    // 0x140bb91d0: mov edx, dword ptr [rbp - 0x8c]
    rdx = t251;

    // 0x140bb91d6: and edx, eax
    rdx = t252;

    // 0x140bb91d8: mov rax, qword ptr [rbp - 0xe0]
    rax = v4018;

    // 0x140bb91df: or rax, qword ptr [rbp - 0xe8]
    rax = v3877;

    // 0x140bb91ec: or edx, ecx
    rdx = t252;

    // 0x140bb91ee: or rax, qword ptr [rbp - 0xf0]
    rax = v3915;

    // 0x140bb91ff: or rax, r8
    rax = v7393;

    // 0x140bb9202: mov rbx, rax
    rbx = v7534;

    // 0x140bb9205: mov r13, rax
    r13 = v7534;

    // 0x140bb9208: mov r11, qword ptr [rbp - 0x10]
    r11 = v3104;

    // 0x140bb920c: imul rbx, r11
    rbx = v7545;

    // 0x140bb921e: imul rax, rbx
    rax = t253;

    // 0x140bb9226: imul rcx, r11
    rcx = t254;

    // 0x140bb9230: mov r14d, r11d
    r14 = t255;

    // 0x140bb9233: and r14d, r15d
    r14 = t256;

    // 0x140bb9236: lea eax, [r11 + 0x7ffffe8]
    rax = t257;

    // 0x140bb923d: and eax, r15d
    rax = t258;

    // 0x140bb9240: mov rdi, r11
    rdi = v7545;

    // 0x140bb9243: shr rdi, 0x1b
    rdi = t259;

    // 0x140bb9247: mov r12d, edi
    r12 = t260;

    // 0x140bb924a: and r12d, r15d
    r12 = t261;

    // 0x140bb9252: seta dl
    rdx = t262;

    // 0x140bb925f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4194;

    // 0x140bb9266: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4567;

    // 0x140bb9271: lea esi, [rdi + r15]
    rsi = t263;

    // 0x140bb9275: add esi, edx
    rsi = t264;

    // 0x140bb9277: mov r8d, esi
    r8 = t264;

    // 0x140bb927a: shl rsi, 0x1b
    rsi = t265;

    // 0x140bb927e: or rax, rsi
    rax = t266;

    // 0x140bb9281: and r8d, r15d
    r8 = t267;

    // 0x140bb9284: shr r11, 0x36
    r11 = t268;

    // 0x140bb928b: seta sil
    rsi = t269;

    // 0x140bb928f: or dl, sil
    rdx = t270;

    // 0x140bb9292: movzx edx, dl
    rdx = t271;

    // 0x140bb9295: add edx, r11d
    rdx = t272;

    // 0x140bb9298: dec edx
    rdx = t273;

    // 0x140bb929a: shl rdx, 0x36
    rdx = t274;

    // 0x140bb92a8: and rax, rsi
    rax = t275;

    // 0x140bb92ab: or rax, rdx
    rax = t276;

    // 0x140bb92b8: imul r8, rax
    r8 = t277;

    // 0x140bb92c6: imul rbx, rax
    rbx = t278;

    // 0x140bb92ca: add rbx, rcx
    rbx = t279;

    // 0x140bb92d7: mov r9, qword ptr [rbp - 0x88]
    r9 = v3156;

    // 0x140bb92de: mov rsi, r9
    rsi = v7778;

    // 0x140bb92e1: xor rsi, rax
    rsi = t280;

    // 0x140bb92e4: imul rsi, rax
    rsi = t281;

    // 0x140bb92e8: mov rcx, rsi
    rcx = v7789;

    // 0x140bb92eb: shr rcx, 0x3c
    rcx = t282;

    // 0x140bb92ef: mov rdx, rsi
    rdx = v7789;

    // 0x140bb92f2: shr rdx, 0x20
    rdx = t283;

    // 0x140bb92f6: shr rdx, cl
    rdx = t284;

    // 0x140bb92f9: xor rdx, rsi
    rdx = t285;

    // 0x140bb9306: xor r9, rsi
    r9 = t286;

    // 0x140bb9309: imul r9, rsi
    r9 = t287;

    // 0x140bb930d: mov rcx, r9
    rcx = v7834;

    // 0x140bb9310: shr rcx, 0x3c
    rcx = t288;

    // 0x140bb9314: mov r10, r9
    r10 = v7834;

    // 0x140bb9317: shr r10, 0x20
    r10 = t289;

    // 0x140bb931b: shr r10, cl
    r10 = t290;

    // 0x140bb931e: imul rdx, rax
    rdx = t291;

    // 0x140bb9322: xor r10, r9
    r10 = t292;

    // 0x140bb9325: imul r10, rsi
    r10 = t293;

    // 0x140bb9329: xor r10, rdx
    r10 = t294;

    // 0x140bb9336: xor rcx, r10
    rcx = t295;

    // 0x140bb9343: add rax, rcx
    rax = t296;

    // 0x140bb9346: add r8, rbx
    r8 = t297;

    // 0x140bb934e: sub rbx, r8
    rbx = v7768;

    // 0x140bb9351: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3104;

    // 0x140bb9355: add ecx, eax
    rcx = t298;

    // 0x140bb9357: and ecx, r15d
    rcx = t299;

    // 0x140bb935a: mov rdx, rax
    rdx = v7896;

    // 0x140bb935d: shr rdx, 0x1b
    rdx = t300;

    // 0x140bb9366: seta sil
    rsi = t301;

    // 0x140bb936a: add edx, esi
    rdx = t302;

    // 0x140bb936c: add edi, edx
    rdi = t303;

    // 0x140bb936e: mov r9d, edi
    r9 = t303;

    // 0x140bb9371: shl rdi, 0x1b
    rdi = t304;

    // 0x140bb9375: or rcx, rdi
    rcx = t305;

    // 0x140bb9378: shr rax, 0x36
    rax = t306;

    // 0x140bb937c: add eax, r11d
    rax = t307;

    // 0x140bb937f: and r9d, r15d
    r9 = t308;

    // 0x140bb9387: seta dil
    rdi = t309;

    // 0x140bb9394: sete r9b
    r9 = t310;

    // 0x140bb9398: and r9d, esi
    r9 = t311;

    // 0x140bb939b: or r9d, edi
    r9 = t312;

    // 0x140bb939e: add r9d, eax
    r9 = t313;

    // 0x140bb93a1: shl r9, 0x36
    r9 = t314;

    // 0x140bb93af: and rcx, rax
    rcx = t315;

    // 0x140bb93b2: or rcx, r9
    rcx = t316;

    // 0x140bb93bf: imul rax, rcx
    rax = t317;

    // 0x140bb93c3: add rax, rbx
    rax = t318;

    // 0x140bb93c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7555;

    // 0x140bb93ca: add rcx, qword ptr [rbp - 0x110]
    rcx = t319;

    // 0x140bb93d1: add rcx, r8
    rcx = v8124;

    // 0x140bb93d4: mov r14, qword ptr [rbp - 0x28]
    r14 = v6483;

    // 0x140bb93dc: add rcx, rax
    rcx = v8132;

    // 0x140bb93e3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3210;

    // 0x140bb93ea: mov rax, r8
    rax = v8165;

    // 0x140bb93ed: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3091;

    // 0x140bb93f4: or rax, r11
    rax = v8169;

    // 0x140bb93f7: lea rcx, [r8 + r11]
    rcx = v8169;

    // 0x140bb93fb: mov rdx, rcx
    rdx = v8178;

    // 0x140bb940b: mov rdi, r8
    rdi = v8165;

    // 0x140bb9411: and rdx, rsi
    rdx = t320;

    // 0x140bb9414: mov rax, r8
    rax = v8165;

    // 0x140bb9417: mov r9, r8
    r9 = v8165;

    // 0x140bb941e: shr r11, 0x28
    r11 = t321;

    // 0x140bb9424: or ebx, r11d
    rbx = t322;

    // 0x140bb942a: adc eax, r11d
    rax = t323;

    // 0x140bb9433: sbb eax, ebx
    rax = t324;

    // 0x140bb9435: shl rax, 0x28
    rax = t325;

    // 0x140bb9439: or rax, rcx
    rax = v8277;

    // 0x140bb943c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5276;

    // 0x140bb9440: mov rcx, rsi
    rcx = v8291;

    // 0x140bb9443: or rcx, qword ptr [rbp - 8]
    rcx = v8293;

    // 0x140bb9447: or rcx, qword ptr [rbp - 0x58]
    rcx = t326;

    // 0x140bb944b: mov r8, r14
    r8 = v8140;

    // 0x140bb944e: or r8, qword ptr [rbp - 0x30]
    r8 = v4992;

    // 0x140bb9452: or r8, rcx
    r8 = t327;

    // 0x140bb9455: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3130;

    // 0x140bb945c: sub rdx, rax
    rdx = t328;

    // 0x140bb945f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5298;

    // 0x140bb9463: or r8, rcx
    r8 = t329;

    // 0x140bb9466: imul r8, rdx
    r8 = t330;

    // 0x140bb946a: add r8, rax
    r8 = t331;

    // 0x140bb946d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3143;

    // 0x140bb9471: sub r9, rdx
    r9 = v8210;

    // 0x140bb9474: mov rax, rcx
    rax = v8335;

    // 0x140bb9477: or rax, rsi
    rax = t332;

    // 0x140bb947e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4499;

    // 0x140bb9485: sub rcx, rdx
    rcx = v8379;

    // 0x140bb9488: sub rcx, rax
    rcx = v8381;

    // 0x140bb948b: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8389;

    // 0x140bb9490: add rcx, rax
    rcx = v8397;

    // 0x140bb94a1: lea rax, [rcx + rdx]
    rax = v8401;

    // 0x140bb94a5: sub rbx, rcx
    rbx = t333;

    // 0x140bb94a8: neg rcx
    rcx = t333;

    // 0x140bb94b0: add rax, rcx
    rax = v8415;

    // 0x140bb94b3: sub rbx, rcx
    rbx = v8417;

    // 0x140bb94ba: add rbx, rax
    rbx = v8437;

    // 0x140bb94ca: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3156;

    // 0x140bb94d1: imul rax, rdi
    rax = t334;

    // 0x140bb94d9: imul r13, rdi
    r13 = v8474;

    // 0x140bb94ef: imul r11, r13
    r11 = t335;

    // 0x140bb94f3: imul rcx, rdi
    rcx = t336;

    // 0x140bb94f7: mov edx, edi
    rdx = t337;

    // 0x140bb94f9: and edx, r15d
    rdx = t338;

    // 0x140bb94fc: lea esi, [rdi - 1]
    rsi = t339;

    // 0x140bb94ff: and esi, r15d
    rsi = t340;

    // 0x140bb9502: mov r14, rdi
    r14 = v8474;

    // 0x140bb9505: mov r13, rdi
    r13 = v8474;

    // 0x140bb9508: shr r14, 0x1b
    r14 = t341;

    // 0x140bb950c: mov edi, r14d
    rdi = t342;

    // 0x140bb950f: and edi, r15d
    rdi = t343;

    // 0x140bb9517: seta r9b
    r9 = t344;

    // 0x140bb951b: lea edx, [r14 + r15]
    rdx = t345;

    // 0x140bb951f: add edx, r9d
    rdx = t346;

    // 0x140bb9522: mov r12d, edx
    r12 = t346;

    // 0x140bb9525: shl rdx, 0x1b
    rdx = t347;

    // 0x140bb9529: or rsi, rdx
    rsi = t348;

    // 0x140bb952c: and r12d, r15d
    r12 = t349;

    // 0x140bb952f: mov rdx, r13
    rdx = v8542;

    // 0x140bb9532: shr rdx, 0x36
    rdx = t350;

    // 0x140bb9539: seta dil
    rdi = t351;

    // 0x140bb953d: or r9b, dil
    r9 = t352;

    // 0x140bb9540: movzx edi, r9b
    rdi = t353;

    // 0x140bb9544: add edi, edx
    rdi = t354;

    // 0x140bb9546: dec edi
    rdi = t355;

    // 0x140bb9548: shl rdi, 0x36
    rdi = t356;

    // 0x140bb9556: and rsi, r9
    rsi = t357;

    // 0x140bb9559: or rsi, rdi
    rsi = t358;

    // 0x140bb9566: imul r12, rsi
    r12 = t359;

    // 0x140bb956a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8491;

    // 0x140bb9578: imul rsi, rax
    rsi = t360;

    // 0x140bb957c: add rsi, rcx
    rsi = t361;

    // 0x140bb9589: xor rax, r10
    rax = t362;

    // 0x140bb9596: add rcx, rax
    rcx = t363;

    // 0x140bb9599: add r12, rsi
    r12 = t364;

    // 0x140bb95a1: sub rsi, r12
    rsi = v8699;

    // 0x140bb95a8: mov edi, ecx
    rdi = t365;

    // 0x140bb95aa: and edi, r15d
    rdi = t366;

    // 0x140bb95ad: lea esi, [rcx + r13]
    rsi = t367;

    // 0x140bb95b1: and esi, r15d
    rsi = t368;

    // 0x140bb95b4: mov r9, rcx
    r9 = v8718;

    // 0x140bb95b7: shr r9, 0x1b
    r9 = t369;

    // 0x140bb95bb: mov r10d, r9d
    r10 = t370;

    // 0x140bb95be: and r10d, r15d
    r10 = t371;

    // 0x140bb95c5: seta al
    rax = t372;

    // 0x140bb95c8: add r14d, eax
    r14 = t373;

    // 0x140bb95cb: add r9d, r14d
    r9 = t374;

    // 0x140bb95ce: and r15d, r9d
    r15 = t375;

    // 0x140bb95d1: shl r9, 0x1b
    r9 = t376;

    // 0x140bb95d5: or rsi, r9
    rsi = t377;

    // 0x140bb95d8: shr rcx, 0x36
    rcx = t378;

    // 0x140bb95dc: add ecx, edx
    rcx = t379;

    // 0x140bb95ed: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6634;

    // 0x140bb95f4: lea r9, [rdi + r9 + 0x844f4]
    r9 = t380;

    // 0x140bb95fc: mov r10, qword ptr [rbp - 0x120]
    r10 = v2673;

    // 0x140bb9606: mov r15, qword ptr [rbp - 0x68]
    r15 = v7246;

    // 0x140bb960e: mov r15, qword ptr [rbp - 0x60]
    r15 = v7444;

    // 0x140bb9616: mov r15, qword ptr [rbp - 0x18]
    r15 = v8146;

    // 0x140bb962f: mov rbx, r10
    rbx = v8893;

    // 0x140bb9632: seta dl
    rdx = t381;

    // 0x140bb963f: sete r8b
    r8 = t382;

    // 0x140bb9643: and r8d, eax
    r8 = t383;

    // 0x140bb9646: or r8d, edx
    r8 = t384;

    // 0x140bb9649: add r8d, ecx
    r8 = t385;

    // 0x140bb9656: and rsi, rax
    rsi = t386;

    // 0x140bb9659: shl r8, 0x36
    r8 = t387;

    // 0x140bb965d: or rsi, r8
    rsi = t388;

    // 0x140bb966a: imul rax, rsi
    rax = t389;

    // 0x140bb966e: add rax, qword ptr [rbp - 0x10]
    rax = t390;

    // 0x140bb9672: add r11, qword ptr [rbp - 0x48]
    r11 = t391;

    // 0x140bb9676: add r11, r12
    r11 = v9049;

    // 0x140bb9679: mov r12, qword ptr [rbp - 0x28]
    r12 = v6483;

    // 0x140bb9681: add r11, rax
    r11 = v9057;

    // 0x140bb968b: mov r10, qword ptr [rbp - 0x128]
    r10 = v3195;

    // 0x140bb9692: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3598;

    // 0x140bb9699: sub r10, rcx
    r10 = v9090;

    // 0x140bb96a6: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb96aa: imul rdx, rax
    rdx = t392;

    // 0x140bb96b8: imul rsi, rax
    rsi = t393;

    // 0x140bb96bc: imul rax, r10
    rax = t394;

    // 0x140bb96c0: mov r8, qword ptr [rbp - 0x130]
    r8 = v3078;

    // 0x140bb96c7: sub r8, rcx
    r8 = v9120;

    // 0x140bb96ca: add rcx, rax
    rcx = v9116;

    // 0x140bb96cd: sub r8, rax
    r8 = t395;

    // 0x140bb96d0: sub r10, rax
    r10 = t396;

    // 0x140bb96d3: mov r15, qword ptr [rbp - 0x80]
    r15 = v5276;

    // 0x140bb96d7: imul r8, r15
    r8 = t397;

    // 0x140bb96db: add rcx, r8
    rcx = t398;

    // 0x140bb96de: mov rax, r10
    rax = v9146;

    // 0x140bb96e1: sub rax, r8
    rax = t399;

    // 0x140bb96e4: mov r8, qword ptr [rbp - 0x20]
    r8 = v5298;

    // 0x140bb96e8: mov r10, qword ptr [rbp - 0x38]
    r10 = v7409;

    // 0x140bb96ef: imul rax, r10
    rax = v9170;

    // 0x140bb96f3: add rax, rcx
    rax = t400;

    // 0x140bb96fd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4826;

    // 0x140bb9704: mov r10, qword ptr [rbp - 0x100]
    r10 = v5369;

    // 0x140bb970b: sub r10, rcx
    r10 = t401;

    // 0x140bb9718: add rax, r10
    rax = t402;

    // 0x140bb971b: imul rax, r8
    rax = v9226;

    // 0x140bb971f: mov r10, r8
    r10 = v9178;

    // 0x140bb9722: add rax, rcx
    rax = t403;

    // 0x140bb972f: sub rcx, rax
    rcx = t404;

    // 0x140bb9732: mov r11, qword ptr [rbp - 8]
    r11 = v6351;

    // 0x140bb973a: mov r8, qword ptr [rbp - 0x78]
    r8 = v6552;

    // 0x140bb973e: sub r8, rax
    r8 = t405;

    // 0x140bb9741: sub r8, rcx
    r8 = v9266;

    // 0x140bb9744: mov r14, r8
    r14 = v9274;

    // 0x140bb9751: add r8, r14
    r8 = t406;

    // 0x140bb9754: add rax, qword ptr [rbp - 0xb8]
    rax = t407;

    // 0x140bb975b: add rax, rcx
    rax = v9294;

    // 0x140bb9768: add rcx, rax
    rcx = t408;

    // 0x140bb976f: add rcx, r8
    rcx = v9312;

    // 0x140bb9783: add rax, rsi
    rax = t409;

    // 0x140bb9786: imul rax, r15
    rax = t410;

    // 0x140bb978a: sub rsi, rax
    rsi = t411;

    // 0x140bb978d: lea rcx, [rsi + rdi]
    rcx = t412;

    // 0x140bb9791: imul rcx, r10
    rcx = v9365;

    // 0x140bb9795: sub rsi, rcx
    rsi = t413;

    // 0x140bb97a2: add r8, rsi
    r8 = t414;

    // 0x140bb97a5: imul r8, qword ptr [rbp - 0x40]
    r8 = v9381;

    // 0x140bb97aa: sub rsi, r8
    rsi = t415;

    // 0x140bb97b7: add r10, rsi
    r10 = t416;

    // 0x140bb97bf: sub rsi, r10
    rsi = v9393;

    // 0x140bb97c2: add rdi, rsi
    rdi = t417;

    // 0x140bb97c9: sub rsi, rdi
    rsi = v9415;

    // 0x140bb97d6: add r11, rsi
    r11 = t418;

    // 0x140bb97dd: add rdx, qword ptr [rbp - 0xb0]
    rdx = t419;

    // 0x140bb97e4: add rdx, rax
    rdx = t420;

    // 0x140bb97e7: add rdx, rcx
    rdx = t421;

    // 0x140bb97ea: add rdx, r8
    rdx = t422;

    // 0x140bb97ed: add rdx, r10
    rdx = v9481;

    // 0x140bb97f0: add rdx, rdi
    rdx = v9489;

    // 0x140bb97f3: add rdx, r11
    rdx = v9497;

    // 0x140bb9800: add rax, rdx
    rax = t423;

    // 0x140bb9803: add rax, r9
    rax = t424;

    // 0x140bb9806: mov r12, rbx
    r12 = v8967;

    // 0x140bb9810: pop rbp
    rbp = v2057;

    // 0x1403c4e21: mov rsp, r12
    rsp = v9531;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8906;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8919;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8932;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8348;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8457;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9071;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9193;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c4e31: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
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
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t439;
    *(uint8_t*)0x7fff001fee96 = t440;
    *(uint8_t*)0x7fff001fee95 = t441;
    *(uint8_t*)0x7fff001fee94 = t442;
    *(uint8_t*)0x7fff001fee93 = t443;
    *(uint8_t*)0x7fff001fee92 = t444;
    *(uint8_t*)0x7fff001fee91 = t445;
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
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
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
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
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
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t467;
    *(uint8_t*)0x7fff001fef3e = t468;
    *(uint8_t*)0x7fff001fef3d = t469;
    *(uint8_t*)0x7fff001fef3c = t470;
    *(uint8_t*)0x7fff001fef3b = t471;
    *(uint8_t*)0x7fff001fef3a = t472;
    *(uint8_t*)0x7fff001fef39 = t473;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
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
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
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
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t495;
    *(uint8_t*)0x7fff001fef9e = t496;
    *(uint8_t*)0x7fff001fef9d = t497;
    *(uint8_t*)0x7fff001fef9c = t498;
    *(uint8_t*)0x7fff001fef9b = t499;
    *(uint8_t*)0x7fff001fef9a = t500;
    *(uint8_t*)0x7fff001fef99 = t501;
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
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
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

    // 0x14041890a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d65d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d66e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb833f: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb835a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t509;
    *(uint8_t*)0x7fff001fedce = t510;
    *(uint8_t*)0x7fff001fedcd = t511;
    *(uint8_t*)0x7fff001fedcc = t512;
    *(uint8_t*)0x7fff001fedcb = t513;
    *(uint8_t*)0x7fff001fedca = t514;
    *(uint8_t*)0x7fff001fedc9 = t515;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140bb837f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f8cc33ae09dec49;

    // 0x140bb8385: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140bb8397: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f8cc33ae09dec4a;

    // 0x140bb83a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2861;

    // 0x140bb83d8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2959f4150c769921;

    // 0x140bb83eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2959f4150c769922;

    // 0x140bb83f1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140bb8422: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xcc;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0xec;
    *(uint8_t*)0x7fff001fed7a = 0x25;
    *(uint8_t*)0x7fff001fed79 = 0x4e;
    *(uint64_t*)0x7fff001fed78 = v3025;

    // 0x140bb8438: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t516;
    *(uint8_t*)0x7fff001fee1e = t517;
    *(uint8_t*)0x7fff001fee1d = t518;
    *(uint8_t*)0x7fff001fee1c = t519;
    *(uint8_t*)0x7fff001fee1b = t520;
    *(uint8_t*)0x7fff001fee1a = t521;
    *(uint8_t*)0x7fff001fee19 = t522;
    *(uint64_t*)0x7fff001fee18 = v3052;

    // 0x140bb8441: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t523;
    *(uint8_t*)0x7fff001fedde = t524;
    *(uint8_t*)0x7fff001feddd = t525;
    *(uint8_t*)0x7fff001feddc = t526;
    *(uint8_t*)0x7fff001feddb = t527;
    *(uint8_t*)0x7fff001fedda = t528;
    *(uint8_t*)0x7fff001fedd9 = t529;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x140bb844a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x140bb8456: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t530;
    *(uint8_t*)0x7fff001fed96 = t531;
    *(uint8_t*)0x7fff001fed95 = t532;
    *(uint8_t*)0x7fff001fed94 = t533;
    *(uint8_t*)0x7fff001fed93 = t534;
    *(uint8_t*)0x7fff001fed92 = t535;
    *(uint8_t*)0x7fff001fed91 = t536;
    *(uint64_t*)0x7fff001fed90 = v3091;

    // 0x140bb8465: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x140bb8471: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3117;

    // 0x140bb847d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t544;
    *(uint8_t*)0x7fff001fed1e = t545;
    *(uint8_t*)0x7fff001fed1d = t546;
    *(uint8_t*)0x7fff001fed1c = t547;
    *(uint8_t*)0x7fff001fed1b = t548;
    *(uint8_t*)0x7fff001fed1a = t549;
    *(uint8_t*)0x7fff001fed19 = t550;
    *(uint64_t*)0x7fff001fed18 = v3130;

    // 0x140bb848c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3143;

    // 0x140bb8498: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t551;
    *(uint8_t*)0x7fff001fedae = t552;
    *(uint8_t*)0x7fff001fedad = t553;
    *(uint8_t*)0x7fff001fedac = t554;
    *(uint8_t*)0x7fff001fedab = t555;
    *(uint8_t*)0x7fff001fedaa = t556;
    *(uint8_t*)0x7fff001feda9 = t557;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x140bb84a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t558;
    *(uint8_t*)0x7fff001fee06 = t559;
    *(uint8_t*)0x7fff001fee05 = t560;
    *(uint8_t*)0x7fff001fee04 = t561;
    *(uint8_t*)0x7fff001fee03 = t562;
    *(uint8_t*)0x7fff001fee02 = t563;
    *(uint8_t*)0x7fff001fee01 = t564;
    *(uint64_t*)0x7fff001fee00 = v3169;

    // 0x140bb84b3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t565;
    *(uint8_t*)0x7fff001fedd6 = t566;
    *(uint8_t*)0x7fff001fedd5 = t567;
    *(uint8_t*)0x7fff001fedd4 = t568;
    *(uint8_t*)0x7fff001fedd3 = t569;
    *(uint8_t*)0x7fff001fedd2 = t570;
    *(uint8_t*)0x7fff001fedd1 = t571;
    *(uint64_t*)0x7fff001fedd0 = v3182;

    // 0x140bb84bf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t572;
    *(uint8_t*)0x7fff001fed0e = t573;
    *(uint8_t*)0x7fff001fed0d = t574;
    *(uint8_t*)0x7fff001fed0c = t575;
    *(uint8_t*)0x7fff001fed0b = t576;
    *(uint8_t*)0x7fff001fed0a = t577;
    *(uint8_t*)0x7fff001fed09 = t578;
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x140bb84f8: mov r15d, edi
    *(bytes<0>*)<sym> = t579;

    // 0x140bb84fb: and r15d, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x140bb84fe: lea r11d, [rax + rdi]
    *(bytes<0>*)<sym> = t579;

    // 0x140bb8502: and r11d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x140bb8505: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140bb8512: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3210;

    // 0x140bb8520: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t582;
    *(uint8_t*)0x7fff001fed26 = t583;
    *(uint8_t*)0x7fff001fed25 = t584;
    *(uint8_t*)0x7fff001fed24 = t585;
    *(uint8_t*)0x7fff001fed23 = t586;
    *(uint8_t*)0x7fff001fed22 = t587;
    *(uint8_t*)0x7fff001fed21 = t588;
    *(uint64_t*)0x7fff001fed20 = v3225;

    // 0x140bb852b: mov edx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140bb852d: and edx, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140bb8532: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb853c: add eax, r12d
    *(bytes<0>*)<sym> = t589;

    // 0x140bb8554: and r15d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x140bb8557: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb855d: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb858d: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140bb859a: movzx edx, r14b
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x140bb85da: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe3e6fd40f6ef6df0;

    // 0x140bb85e3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3581;

    // 0x140bb862b: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x140bb86c1: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3598;

    // 0x140bb86ed: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3877;

    // 0x140bb870b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3915;

    // 0x140bb8765: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4018;

    // 0x140bb8777: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4040;

    // 0x140bb87c1: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x140bb87ea: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0xcb;
    *(uint8_t*)0x7fff001fed5d = 0xb4;
    *(uint8_t*)0x7fff001fed5c = 0xd9;
    *(uint8_t*)0x7fff001fed5b = 0x50;
    *(uint8_t*)0x7fff001fed5a = 0xb0;
    *(uint8_t*)0x7fff001fed59 = 0x92;
    *(uint64_t*)0x7fff001fed58 = v4194;

    // 0x140bb88b7: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4438;

    // 0x140bb88ba: adc r15d, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140bb88c0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb88cd: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v4499;

    // 0x140bb8905: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t602;
    *(uint8_t*)0x7fff001fed66 = t603;
    *(uint8_t*)0x7fff001fed65 = t604;
    *(uint8_t*)0x7fff001fed64 = t605;
    *(uint8_t*)0x7fff001fed63 = t606;
    *(uint8_t*)0x7fff001fed62 = t607;
    *(uint8_t*)0x7fff001fed61 = t608;
    *(uint64_t*)0x7fff001fed60 = v4567;

    // 0x140bb89e6: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t609;
    *(uint8_t*)0x7fff001fed2e = t610;
    *(uint8_t*)0x7fff001fed2d = t611;
    *(uint8_t*)0x7fff001fed2c = t612;
    *(uint8_t*)0x7fff001fed2b = t613;
    *(uint8_t*)0x7fff001fed2a = t614;
    *(uint8_t*)0x7fff001fed29 = t615;
    *(uint64_t*)0x7fff001fed28 = v4826;

    // 0x140bb8a3f: cmp r10, rax
    *(bytes<0>*)<sym> = t616;

    // 0x140bb8a71: and edi, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x140bb8a77: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t618;
    *(uint8_t*)0x7fff001fee06 = t619;
    *(uint8_t*)0x7fff001fee05 = t620;
    *(uint8_t*)0x7fff001fee04 = t621;
    *(uint8_t*)0x7fff001fee03 = t622;
    *(uint8_t*)0x7fff001fee02 = t623;
    *(uint8_t*)0x7fff001fee01 = t624;
    *(uint64_t*)0x7fff001fee00 = v4992;

    // 0x140bb8b00: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t625;
    *(uint8_t*)0x7fff001fed6e = t626;
    *(uint8_t*)0x7fff001fed6d = t627;
    *(uint8_t*)0x7fff001fed6c = t628;
    *(uint8_t*)0x7fff001fed6b = t629;
    *(uint8_t*)0x7fff001fed6a = t630;
    *(uint8_t*)0x7fff001fed69 = t631;
    *(uint64_t*)0x7fff001fed68 = v5157;

    // 0x140bb8b4c: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t632;
    *(uint32_t*)0x7fff001feda4 = t633;

    // 0x140bb8b5d: and eax, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x140bb8b62: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t635;
    *(uint8_t*)0x7fff001fedb6 = t636;
    *(uint8_t*)0x7fff001fedb5 = t637;
    *(uint8_t*)0x7fff001fedb4 = t638;
    *(uint8_t*)0x7fff001fedb3 = t639;
    *(uint8_t*)0x7fff001fedb2 = t640;
    *(uint8_t*)0x7fff001fedb1 = t641;
    *(uint64_t*)0x7fff001fedb0 = v5276;

    // 0x140bb8b6d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5298;

    // 0x140bb8ba7: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0x43;
    *(uint8_t*)0x7fff001fed35 = 0x3c;
    *(uint8_t*)0x7fff001fed34 = 0x62;
    *(uint8_t*)0x7fff001fed33 = 0xa9;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v5369;

    // 0x140bb8c94: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5636;

    // 0x140bb8cee: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89b9292d23b24bac;

    // 0x140bb8d02: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5760;

    // 0x140bb8e78: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff03f = t642;
    *(uint8_t*)0x7fff001ff03e = t643;
    *(uint8_t*)0x7fff001ff03d = t644;
    *(uint8_t*)0x7fff001ff03c = t645;
    *(uint8_t*)0x7fff001ff03b = t646;
    *(uint8_t*)0x7fff001ff03a = t647;
    *(uint8_t*)0x7fff001ff039 = t648;
    *(uint64_t*)0x7fff001ff038 = v6189;

    // 0x140bb8f02: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6351;

    // 0x140bb8f60: cmp rbx, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x140bb8f73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6483;

    // 0x140bb8fa3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t650;
    *(uint8_t*)0x7fff001fedbe = t651;
    *(uint8_t*)0x7fff001fedbd = t652;
    *(uint8_t*)0x7fff001fedbc = t653;
    *(uint8_t*)0x7fff001fedbb = t654;
    *(uint8_t*)0x7fff001fedba = t655;
    *(uint8_t*)0x7fff001fedb9 = t656;
    *(uint64_t*)0x7fff001fedb8 = v6552;

    // 0x140bb8fd4: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t657;
    *(uint8_t*)0x7fff001fed76 = t658;
    *(uint8_t*)0x7fff001fed75 = t659;
    *(uint8_t*)0x7fff001fed74 = t660;
    *(uint8_t*)0x7fff001fed73 = t661;
    *(uint8_t*)0x7fff001fed72 = t662;
    *(uint8_t*)0x7fff001fed71 = t663;
    *(uint64_t*)0x7fff001fed70 = v6634;

    // 0x140bb8fe8: or eax, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140bb8fea: lea r14d, [rdx + r13]
    *(bytes<0>*)<sym> = t664;

    // 0x140bb9011: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t665;
    *(uint8_t*)0x7fff001fee1e = t666;
    *(uint8_t*)0x7fff001fee1d = t667;
    *(uint8_t*)0x7fff001fee1c = t668;
    *(uint8_t*)0x7fff001fee1b = t669;
    *(uint8_t*)0x7fff001fee1a = t670;
    *(uint8_t*)0x7fff001fee19 = t671;
    *(uint64_t*)0x7fff001fee18 = v6710;

    // 0x140bb901d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t672;
    *(uint8_t*)0x7fff001fedc6 = t673;
    *(uint8_t*)0x7fff001fedc5 = t674;
    *(uint8_t*)0x7fff001fedc4 = t675;
    *(uint8_t*)0x7fff001fedc3 = t676;
    *(uint8_t*)0x7fff001fedc2 = t677;
    *(uint8_t*)0x7fff001fedc1 = t678;
    *(uint64_t*)0x7fff001fedc0 = v6731;

    // 0x140bb902e: and r9d, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x140bb9049: lea ebx, [rsi + r11]
    *(bytes<0>*)<sym> = t680;

    // 0x140bb904d: or esi, r11d
    *(bytes<0>*)<sym> = t680;

    // 0x140bb9052: cmp eax, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x140bb905c: cmp r14d, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x140bb9063: add ebx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x140bb9068: and r10d, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x140bb906b: sub ebx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x140bb906d: sub ebx, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x140bb9070: and ecx, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x140bb908d: cmp edx, r10d
    *(bytes<0>*)<sym> = t687;

    // 0x140bb9093: add r11d, edi
    *(bytes<0>*)<sym> = t688;

    // 0x140bb9096: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t689;

    // 0x140bb90a7: cmp ecx, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x140bb90ad: add esi, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x140bb90b0: neg esi
    *(bytes<0>*)<sym> = t692;

    // 0x140bb90b2: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t693;

    // 0x140bb90db: movzx eax, r9b
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x140bb9130: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7175;

    // 0x140bb9151: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t696;
    *(uint8_t*)0x7fff001fedce = t697;
    *(uint8_t*)0x7fff001fedcd = t698;
    *(uint8_t*)0x7fff001fedcc = t699;
    *(uint8_t*)0x7fff001fedcb = t700;
    *(uint8_t*)0x7fff001fedca = t701;
    *(uint8_t*)0x7fff001fedc9 = t702;
    *(uint64_t*)0x7fff001fedc8 = v7246;

    // 0x140bb91ad: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7393;

    // 0x140bb91b1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7409;

    // 0x140bb91bf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t703;
    *(uint8_t*)0x7fff001fedd6 = t704;
    *(uint8_t*)0x7fff001fedd5 = t705;
    *(uint8_t*)0x7fff001fedd4 = t706;
    *(uint8_t*)0x7fff001fedd3 = t707;
    *(uint8_t*)0x7fff001fedd2 = t708;
    *(uint8_t*)0x7fff001fedd1 = t709;
    *(uint64_t*)0x7fff001fedd0 = v7444;

    // 0x140bb91c5: cmp qword ptr [rbp - 0xc8], 0
    *(bytes<0>*)<sym> = v5157;

    // 0x140bb91d0: mov edx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t633;

    // 0x140bb91d6: and edx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x140bb9222: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t711;
    *(uint8_t*)0x7fff001fee1e = t712;
    *(uint8_t*)0x7fff001fee1d = t713;
    *(uint8_t*)0x7fff001fee1c = t714;
    *(uint8_t*)0x7fff001fee1b = t715;
    *(uint8_t*)0x7fff001fee1a = t716;
    *(uint8_t*)0x7fff001fee19 = t717;
    *(uint64_t*)0x7fff001fee18 = v7555;

    // 0x140bb9230: mov r14d, r11d
    *(bytes<0>*)<sym> = t718;

    // 0x140bb9233: and r14d, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x140bb9236: lea eax, [r11 + 0x7ffffe8]
    *(bytes<0>*)<sym> = t720;

    // 0x140bb923d: and eax, r15d
    *(bytes<0>*)<sym> = t721;

    // 0x140bb9247: mov r12d, edi
    *(bytes<0>*)<sym> = t722;

    // 0x140bb924a: and r12d, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x140bb924f: cmp r14d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x140bb926d: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = t725;
    *(uint8_t*)0x7fff001ff00e = t726;
    *(uint8_t*)0x7fff001ff00d = t727;
    *(uint8_t*)0x7fff001ff00c = t728;
    *(uint8_t*)0x7fff001ff00b = t729;
    *(uint8_t*)0x7fff001ff00a = t730;
    *(uint8_t*)0x7fff001ff009 = t731;
    *(uint64_t*)0x7fff001ff008 = v7639;

    // 0x140bb9271: lea esi, [rdi + r15]
    *(bytes<0>*)<sym> = t732;

    // 0x140bb9275: add esi, edx
    *(bytes<0>*)<sym> = t733;

    // 0x140bb9281: and r8d, r15d
    *(bytes<0>*)<sym> = t734;

    // 0x140bb9288: cmp r12d, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x140bb9292: movzx edx, dl
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x140bb9295: add edx, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x140bb9298: dec edx
    *(bytes<0>*)<sym> = t739;

    // 0x140bb9355: add ecx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x140bb9357: and ecx, r15d
    *(bytes<0>*)<sym> = t741;

    // 0x140bb9363: cmp r14d, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x140bb936a: add edx, esi
    *(bytes<0>*)<sym> = t743;

    // 0x140bb936c: add edi, edx
    *(bytes<0>*)<sym> = t744;

    // 0x140bb937c: add eax, r11d
    *(bytes<0>*)<sym> = t745;

    // 0x140bb937f: and r9d, r15d
    *(bytes<0>*)<sym> = t746;

    // 0x140bb9384: cmp r12d, r9d
    *(bytes<0>*)<sym> = t747;

    // 0x140bb938e: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t748;

    // 0x140bb9398: and r9d, esi
    *(bytes<0>*)<sym> = t749;

    // 0x140bb939b: or r9d, edi
    *(bytes<0>*)<sym> = t750;

    // 0x140bb939e: add r9d, eax
    *(bytes<0>*)<sym> = t751;

    // 0x140bb93df: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t752;
    *(uint8_t*)0x7fff001fee1e = t753;
    *(uint8_t*)0x7fff001fee1d = t754;
    *(uint8_t*)0x7fff001fee1c = t755;
    *(uint8_t*)0x7fff001fee1b = t756;
    *(uint8_t*)0x7fff001fee1a = t757;
    *(uint8_t*)0x7fff001fee19 = t758;
    *(uint64_t*)0x7fff001fee18 = v8146;

    // 0x140bb9424: or ebx, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x140bb9427: cmp rdx, rdi
    *(bytes<0>*)<sym> = v8201;

    // 0x140bb942a: adc eax, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x140bb9430: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8201;

    // 0x140bb9433: sbb eax, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x140bb94d5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t762;
    *(uint8_t*)0x7fff001fedee = t763;
    *(uint8_t*)0x7fff001feded = t764;
    *(uint8_t*)0x7fff001fedec = t765;
    *(uint8_t*)0x7fff001fedeb = t766;
    *(uint8_t*)0x7fff001fedea = t767;
    *(uint8_t*)0x7fff001fede9 = t768;
    *(uint64_t*)0x7fff001fede8 = v8476;

    // 0x140bb94dd: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t769;
    *(uint8_t*)0x7fff001fee26 = t770;
    *(uint8_t*)0x7fff001fee25 = t771;
    *(uint8_t*)0x7fff001fee24 = t772;
    *(uint8_t*)0x7fff001fee23 = t773;
    *(uint8_t*)0x7fff001fee22 = t774;
    *(uint8_t*)0x7fff001fee21 = t775;
    *(uint64_t*)0x7fff001fee20 = v8491;

    // 0x140bb94f7: mov edx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x140bb94f9: and edx, r15d
    *(bytes<0>*)<sym> = t777;

    // 0x140bb94fc: lea esi, [rdi - 1]
    *(bytes<0>*)<sym> = t778;

    // 0x140bb94ff: and esi, r15d
    *(bytes<0>*)<sym> = t779;

    // 0x140bb950c: mov edi, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x140bb950f: and edi, r15d
    *(bytes<0>*)<sym> = t781;

    // 0x140bb9515: cmp edx, esi
    *(bytes<0>*)<sym> = t782;

    // 0x140bb951b: lea edx, [r14 + r15]
    *(bytes<0>*)<sym> = t783;

    // 0x140bb951f: add edx, r9d
    *(bytes<0>*)<sym> = t784;

    // 0x140bb952c: and r12d, r15d
    *(bytes<0>*)<sym> = t785;

    // 0x140bb9536: cmp edi, r12d
    *(bytes<0>*)<sym> = t786;

    // 0x140bb9540: movzx edi, r9b
    *(bytes<0>*)<sym> = t787;
    *(bytes<0>*)<sym> = t788;

    // 0x140bb9544: add edi, edx
    *(bytes<0>*)<sym> = t789;

    // 0x140bb9546: dec edi
    *(bytes<0>*)<sym> = t790;

    // 0x140bb95a4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t791;
    *(uint8_t*)0x7fff001fee26 = t792;
    *(uint8_t*)0x7fff001fee25 = t793;
    *(uint8_t*)0x7fff001fee24 = t794;
    *(uint8_t*)0x7fff001fee23 = t795;
    *(uint8_t*)0x7fff001fee22 = t796;
    *(uint8_t*)0x7fff001fee21 = t797;
    *(uint64_t*)0x7fff001fee20 = v8738;

    // 0x140bb95a8: mov edi, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x140bb95aa: and edi, r15d
    *(bytes<0>*)<sym> = t799;

    // 0x140bb95ad: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t800;

    // 0x140bb95b1: and esi, r15d
    *(bytes<0>*)<sym> = t801;

    // 0x140bb95bb: mov r10d, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x140bb95be: and r10d, r15d
    *(bytes<0>*)<sym> = t803;

    // 0x140bb95c3: cmp edi, esi
    *(bytes<0>*)<sym> = t804;

    // 0x140bb95c8: add r14d, eax
    *(bytes<0>*)<sym> = t805;

    // 0x140bb95cb: add r9d, r14d
    *(bytes<0>*)<sym> = t806;

    // 0x140bb95ce: and r15d, r9d
    *(bytes<0>*)<sym> = t807;

    // 0x140bb95dc: add ecx, edx
    *(bytes<0>*)<sym> = t808;

    // 0x140bb95e0: cmp r10d, r15d
    *(bytes<0>*)<sym> = t809;

    // 0x140bb9603: mov qword ptr [r10], r9
    *(uint8_t*)0x7fff001fee47 = t810;
    *(uint8_t*)0x7fff001fee46 = t811;
    *(uint8_t*)0x7fff001fee45 = t812;
    *(uint8_t*)0x7fff001fee44 = t813;
    *(uint8_t*)0x7fff001fee43 = t814;
    *(uint8_t*)0x7fff001fee42 = t815;
    *(uint8_t*)0x7fff001fee41 = t816;
    *(uint64_t*)0x7fff001fee40 = v8891;

    // 0x140bb960a: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t817;
    *(uint8_t*)0x7fff001fee4e = t818;
    *(uint8_t*)0x7fff001fee4d = t819;
    *(uint8_t*)0x7fff001fee4c = t820;
    *(uint8_t*)0x7fff001fee4b = t821;
    *(uint8_t*)0x7fff001fee4a = t822;
    *(uint8_t*)0x7fff001fee49 = t823;
    *(uint64_t*)0x7fff001fee48 = v8906;

    // 0x140bb9612: mov qword ptr [r10 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t824;
    *(uint8_t*)0x7fff001fee76 = t825;
    *(uint8_t*)0x7fff001fee75 = t826;
    *(uint8_t*)0x7fff001fee74 = t827;
    *(uint8_t*)0x7fff001fee73 = t828;
    *(uint8_t*)0x7fff001fee72 = t829;
    *(uint8_t*)0x7fff001fee71 = t830;
    *(uint64_t*)0x7fff001fee70 = v8919;

    // 0x140bb961a: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t831;
    *(uint8_t*)0x7fff001feece = t832;
    *(uint8_t*)0x7fff001feecd = t833;
    *(uint8_t*)0x7fff001feecc = t834;
    *(uint8_t*)0x7fff001feecb = t835;
    *(uint8_t*)0x7fff001feeca = t836;
    *(uint8_t*)0x7fff001feec9 = t837;
    *(uint64_t*)0x7fff001feec8 = v8932;

    // 0x140bb9621: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t838;
    *(uint8_t*)0x7fff001fef2e = t839;
    *(uint8_t*)0x7fff001fef2d = t840;
    *(uint8_t*)0x7fff001fef2c = t841;
    *(uint8_t*)0x7fff001fef2b = t842;
    *(uint8_t*)0x7fff001fef2a = t843;
    *(uint8_t*)0x7fff001fef29 = t844;
    *(uint64_t*)0x7fff001fef28 = v8348;

    // 0x140bb9628: mov qword ptr [r10 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t845;
    *(uint8_t*)0x7fff001fef36 = t846;
    *(uint8_t*)0x7fff001fef35 = t847;
    *(uint8_t*)0x7fff001fef34 = t848;
    *(uint8_t*)0x7fff001fef33 = t849;
    *(uint8_t*)0x7fff001fef32 = t850;
    *(uint8_t*)0x7fff001fef31 = t851;
    *(uint64_t*)0x7fff001fef30 = v8457;

    // 0x140bb9638: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t852;

    // 0x140bb9643: and r8d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x140bb9646: or r8d, edx
    *(bytes<0>*)<sym> = t854;

    // 0x140bb9649: add r8d, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x140bb9684: mov qword ptr [r10 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t856;
    *(uint8_t*)0x7fff001fef46 = t857;
    *(uint8_t*)0x7fff001fef45 = t858;
    *(uint8_t*)0x7fff001fef44 = t859;
    *(uint8_t*)0x7fff001fef43 = t860;
    *(uint8_t*)0x7fff001fef42 = t861;
    *(uint8_t*)0x7fff001fef41 = t862;
    *(uint64_t*)0x7fff001fef40 = v9071;

    // 0x140bb96f6: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v9193;

    // 0x140bb9772: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdc = t873;
    *(uint8_t*)0x7fff001fefdb = t874;
    *(uint8_t*)0x7fff001fefda = t875;
    *(uint8_t*)0x7fff001fefd9 = t876;
    *(uint64_t*)0x7fff001fefd8 = v9324;

    // 0x1403c4e24: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4e29;

    // 0x1403c4e31: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4e35;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;
```
