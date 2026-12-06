# Devirtualized pseudocode — chain driver_1403ae3d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae3d1` |
| seed | `0xe251dfc27d251ef4` |
| insns_emulated | `2617` |
| expected_insns | `2556` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043444e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2303 |
| raw mem_writes | 2570 |
| stmts after lifting | 4873 |
| constant-only writes before fold | 2790 |
| constant-only writes after fold  | 2790 |
| byte-stores coalesced | 261 |
| stmts killed by DCE | 2134 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3908 ^ v3906)
    t2 = (v3912 * v3906)
    t3 = (v3923 >> 0x3c)
    t4 = (v3932 >> 0x20)
    t5 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
    t6 = (v3941 ^ v3919)
    t7 = (v3956 * v3906)
    t8 = (v3969 ^ v3967)
    t9 = (v3971 * v3967)
   t10 = (v3982 >> 0x3c)
   t11 = (v3991 >> 0x20)
   t12 = (v3993 >> (zext<64>(extract<7:0>(v3984)) & 0x3f))
   t13 = (v4000 ^ v3978)
   t14 = (v4007 * v3967)
   t15 = (v4014 ^ v3963)
   t16 = (v4025 ^ v4018)
   t17 = (v4049 ^ v4047)
   t18 = (v4051 * v4047)
   t19 = (v4062 >> 0x3c)
   t20 = (v4071 >> 0x20)
   t21 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t22 = (v4080 ^ v4058)
   t23 = (v4087 * v4047)
   t24 = (v4094 ^ v3963)
   t25 = (v4107 ^ v4105)
   t26 = (v4122 * v4105)
   t27 = (v4133 >> 0x3c)
   t28 = (v4142 >> 0x20)
   t29 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t30 = (v4158 ^ v4098)
   t31 = (v4151 ^ v4129)
   t32 = (v4180 * v4105)
   t33 = (v4187 ^ v3963)
   t34 = (v4198 ^ v4191)
   t35 = (v4282 | v4034)
   t36 = (v4284 | v4207)
   t37 = concat(0x0, ((v4303 == 1) ? 0x1 : 0x0))
   t38 = (v4109 ^ v4307)
   t39 = (v4309 * v4307)
   t40 = (v4320 >> 0x3c)
   t41 = (v4329 >> 0x20)
   t42 = (v4331 >> (zext<64>(extract<7:0>(v4322)) & 0x3f))
   t43 = (v4338 ^ v4316)
   t44 = (v4363 * v4307)
   t45 = (v4370 ^ v3963)
   t46 = (v4397 + v4389)
   t47 = (v4436 ^ v4434)
   t48 = (v4438 * v4434)
   t49 = (v4449 >> 0x3c)
   t50 = (v4458 >> 0x20)
   t51 = (v4460 >> (zext<64>(extract<7:0>(v4451)) & 0x3f))
   t52 = (v4467 ^ v4445)
   t53 = (v4484 * v4434)
   t54 = (v4497 ^ v4495)
   t55 = (v4499 * v4495)
   t56 = (v4510 >> 0x3c)
   t57 = (v4519 >> 0x20)
   t58 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t59 = (v4528 ^ v4506)
   t60 = (v4535 * v4495)
   t61 = (v4542 ^ v4491)
   t62 = (v4555 ^ v4553)
   t63 = (v4557 * v4553)
   t64 = (v4568 >> 0x3c)
   t65 = (v4577 >> 0x20)
   t66 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t67 = (v4593 ^ v4546)
   t68 = (v4586 ^ v4564)
   t69 = (v4602 * v4553)
   t70 = (v4609 ^ v4491)
   t71 = (v4620 ^ v4613)
   t72 = (v4622 | v4595)
   t73 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
   t74 = (v4668 ^ v4666)
   t75 = (v4670 * v4666)
   t76 = (v4681 >> 0x3c)
   t77 = (v4690 >> 0x20)
   t78 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
   t79 = (v4699 ^ v4677)
   t80 = (v4713 * v4666)
   t81 = (v4720 ^ v4491)
   t82 = concat(0x0, ((v4746 == 1) ? 0x1 : 0x0))
   t83 = (v4754 ^ v4752)
   t84 = (v4756 * v4752)
   t85 = (v4767 >> 0x3c)
   t86 = (v4776 >> 0x20)
   t87 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t88 = (v4785 ^ v4763)
   t89 = (v4812 * v4752)
   t90 = (v4819 ^ v4491)
   t91 = (v4923 + v4939)
   t92 = (v5015 * v5011)
   t93 = (v5011 * v5059)
   t94 = zext<?>(v5087)
   t95 = zext<?>(v5090)
   t96 = zext<?>(v5098)
   t97 = zext<?>(v5101)
   t98 = zext<?>(v5109)
   t99 = zext<?>(v5118)
  t100 = zext<?>(v5121)
  t101 = zext<?>(v5129)
  t102 = zext<?>(v5138)
  t103 = zext<?>(v5147)
  t104 = zext<?>(v5156)
  t105 = (v5164 >> 0x18)
  t106 = zext<?>(v5173)
  t107 = zext<?>(v5176)
  t108 = (v5184 >> 0x17)
  t109 = zext<?>(v5195)
  t110 = concat(0x0, (((~(v5212) & ~(v5216)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v5228)
  t112 = zext<?>(v5239)
  t113 = zext<?>(v5248)
  t114 = (v5249 << 0x18)
  t115 = (v5157 | v5259)
  t116 = zext<?>(v5273)
  t117 = zext<?>(v5281)
  t118 = (v5302 >> 0x30)
  t119 = (v5289 >> 0x2f)
  t120 = zext<?>(v5318)
  t121 = zext<?>(v5326)
  t122 = zext<?>(v5335)
  t123 = concat(0x0, ((v5356 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5360)
  t125 = concat(0x0, (((~(v5377) & ~(v5381)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5385)
  t127 = zext<?>(v5393)
  t128 = concat(extract<63:16>(v5304), (extract<15:0>(v5304) + zext<?>(v5403)))
  t129 = zext<?>(v5475)
  t130 = (v5484 & v5266)
  t131 = zext<?>(v5493)
  t132 = (v5494 << 0x30)
  t133 = (v5486 | v5502)
  t134 = (v5075 + v5509)
  t135 = concat(extract<63:8>(v5538), 0x48)
  t136 = (v5828 | v4027)
  t137 = (v5837 - v5839)
  t138 = zext<?>(v5849)
  t139 = concat(extract<63:8>(v5850), 0x49)
  t140 = (v5830 | v4160)
  t141 = concat(extract<63:8>(v5861), ((v5866 == 0) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v5861), (((v5866 == 0) ? 0x1 : 0x0) | 0x1))
  t143 = concat(extract<63:8>(v5861), ((((v5866 == 0) ? 0x1 : 0x0) | 0x1) & 0x49))
  t144 = concat(0x0, ((((v5866 == 0) ? 0x1 : 0x0) | 0x1) & 0x49))
  t145 = zext<?>(v5994)
  t146 = (v5999 * v5841)
  t147 = (v6006 + v5839)
  t148 = concat(extract<63:8>(v6010), 0x48)
  t149 = concat(extract<63:8>(v6010), 0x49)
  t150 = (v6056 - v5509)
  t151 = (v6066 + v5509)
  t152 = (v6091 - v6089)
  t153 = (v6101 + v6089)
  t154 = (v6162 + v6170)
  t155 = (v7025 - v6951)
  t156 = (v7773 ^ v7771)
  t157 = (v7775 * v7771)
  t158 = (v7786 >> 0x3c)
  t159 = (v7795 >> 0x20)
  t160 = (v7797 >> (zext<64>(extract<7:0>(v7788)) & 0x3f))
  t161 = (v7804 ^ v7782)
  t162 = (v7830 * v7771)
  t163 = (v7843 ^ v7841)
  t164 = (v7845 * v7841)
  t165 = (v7856 >> 0x3c)
  t166 = (v7865 >> 0x20)
  t167 = (v7867 >> (zext<64>(extract<7:0>(v7858)) & 0x3f))
  t168 = (v7874 ^ v7852)
  t169 = (v7881 * v7841)
  t170 = (v7837 ^ v7888)
  t171 = (v7899 + v7892)
  t172 = (v7911 ^ v7909)
  t173 = (v7913 * v7909)
  t174 = (v7924 >> 0x3c)
  t175 = (v7933 >> 0x20)
  t176 = (v7935 >> (zext<64>(extract<7:0>(v7926)) & 0x3f))
  t177 = (v7942 ^ v7920)
  t178 = (v7949 * v7909)
  t179 = (v7956 ^ v7888)
  t180 = (v7969 ^ v7967)
  t181 = (v7971 * v7967)
  t182 = (v7982 >> 0x3c)
  t183 = (v7991 >> 0x20)
  t184 = (v7993 >> (zext<64>(extract<7:0>(v7984)) & 0x3f))
  t185 = (v8007 ^ v7960)
  t186 = (v8000 ^ v7978)
  t187 = (v8016 * v7967)
  t188 = (v8023 ^ v7888)
  t189 = (v8034 ^ v8027)
  t190 = (v8036 | v8009)
  t191 = concat(0x0, ((v8055 == 1) ? 0x1 : 0x0))
  t192 = (v7767 ^ v8059)
  t193 = (v8061 * v8059)
  t194 = (v8072 >> 0x3c)
  t195 = (v8081 >> 0x20)
  t196 = (v8083 >> (zext<64>(extract<7:0>(v8074)) & 0x3f))
  t197 = (v8090 ^ v8068)
  t198 = (v8205 * v8059)
  t199 = (v8212 ^ v7888)
  t200 = concat(0x0, ((v8238 == 1) ? 0x1 : 0x0))
  t201 = (v8244 ^ v8242)
  t202 = (v8246 * v8242)
  t203 = (v8257 >> 0x3c)
  t204 = (v8266 >> 0x20)
  t205 = (v8268 >> (zext<64>(extract<7:0>(v8259)) & 0x3f))
  t206 = zext<?>(v8282)
  t207 = (v8283 * v7901)
  t208 = (v8275 ^ v8253)
  t209 = (v8296 * v8242)
  t210 = (v8309 ^ v8307)
  t211 = (v8311 * v8307)
  t212 = (v8322 >> 0x3c)
  t213 = (v8331 >> 0x20)
  t214 = (v8333 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t215 = (v8340 ^ v8318)
  t216 = (v8347 * v8307)
  t217 = (v8303 ^ v8354)
  t218 = (v8367 ^ v8365)
  t219 = (v8369 * v8365)
  t220 = (v8380 >> 0x3c)
  t221 = (v8389 >> 0x20)
  t222 = (v8391 >> (zext<64>(extract<7:0>(v8382)) & 0x3f))
  t223 = (v8405 ^ v8358)
  t224 = (v8398 ^ v8376)
  t225 = (v8414 * v8365)
  t226 = (v8421 ^ v8354)
  t227 = (v8432 ^ v8425)
  t228 = (v8434 | v8407)
  t229 = (v8450 ^ v8448)
  t230 = (v8452 * v8448)
  t231 = (v8463 >> 0x3c)
  t232 = (v8472 >> 0x20)
  t233 = (v8474 >> (zext<64>(extract<7:0>(v8465)) & 0x3f))
  t234 = (v8481 ^ v8459)
  t235 = (v8488 * v8448)
  t236 = (v8495 ^ v8354)
  t237 = (v8506 ^ v8499)
  t238 = (v8537 - v8294)
  t239 = (v8508 | v8441)
  t240 = concat(0x0, ((v8567 == 1) ? 0x1 : 0x0))
  t241 = (v8671 ^ v8669)
  t242 = (v8673 * v8669)
  t243 = (v8684 >> 0x3c)
  t244 = (v8693 >> 0x20)
  t245 = (v8695 >> (zext<64>(extract<7:0>(v8686)) & 0x3f))
  t246 = (v8702 ^ v8680)
  t247 = (v8709 * v8669)
  t248 = (v8716 ^ v8354)
  t249 = (v8746 - v8738)
  t250 = (v8756 + v8748)
  t251 = -(v8985)
  t252 = (v8995 - v8821)
  t253 = (v9229 + v9221)
  t254 = (v9231 + v9201)
  t255 = (v9267 + v9259)
  t256 = (v9281 ^ v9277)
  t257 = (v9283 * v9277)
  t258 = (v9294 >> 0x3c)
  t259 = (v9303 >> 0x20)
  t260 = (v9305 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t261 = (v9312 ^ v9290)
  t262 = (v9328 ^ v9326)
  t263 = (v9330 * v9326)
  t264 = (v9341 >> 0x3c)
  t265 = (v9350 >> 0x20)
  t266 = (v9352 >> (zext<64>(extract<7:0>(v9343)) & 0x3f))
  t267 = (v9319 * v9277)
  t268 = (v9359 ^ v9337)
  t269 = (v9370 * v9326)
  t270 = (v9366 ^ v9377)
  t271 = (v9390 ^ v9388)
  t272 = (v9392 * v9388)
  t273 = (v9403 >> 0x3c)
  t274 = (v9412 >> 0x20)
  t275 = (v9414 >> (zext<64>(extract<7:0>(v9405)) & 0x3f))
  t276 = (v9428 ^ v9381)
  t277 = (v9421 ^ v9399)
  t278 = (v9437 * v9388)
  t279 = (v9444 ^ v9377)
  t280 = (v9455 ^ v9448)
  t281 = (v9457 | v9430)
  t282 = (v9473 ^ v9471)
  t283 = (v9475 * v9471)
  t284 = (v9486 >> 0x3c)
  t285 = (v9495 >> 0x20)
  t286 = (v9497 >> (zext<64>(extract<7:0>(v9488)) & 0x3f))
  t287 = (v9504 ^ v9482)
  t288 = (v9511 * v9471)
  t289 = (v9518 ^ v9377)
  t290 = (v9529 ^ v9522)
  t291 = (v9531 | v9464)
  t292 = concat(0x0, ((v9578 == 1) ? 0x1 : 0x0))
  t293 = (v9584 ^ v9582)
  t294 = (v9586 * v9582)
  t295 = (v9597 >> 0x3c)
  t296 = (v9606 >> 0x20)
  t297 = (v9608 >> (zext<64>(extract<7:0>(v9599)) & 0x3f))
  t298 = (v9615 ^ v9593)
  t299 = (v9629 * v9582)
  t300 = (v9636 ^ v9377)
  t301 = (v9658 - v8821)
  t302 = (v9692 + v9684)
  t303 = (v8821 + v8097)
  t304 = (v9726 + v9738)
  t305 = (v9769 * v8110)
  t306 = zext<?>(v9808)
  t307 = zext<?>(v9811)
  t308 = zext<?>(v9819)
  t309 = (v9828 + v9806)
  t310 = (v9830 - v9820)
  t311 = (v9842 * v8110)
  t312 = (v9832 & v9848)
  t313 = (v9857 >> 0x22)
  t314 = (v9806 >> 0x21)
  t315 = zext<?>(v9873)
  t316 = zext<?>(v9889)
  t317 = (v9834 & v9848)
  t318 = zext<?>(v9913)
  t319 = zext<?>(v9922)
  t320 = (v9923 << 0x22)
  t321 = (v9931 | v9898)
  t322 = (v9957 * v9938)
  t323 = (v9938 + v9949)
  t324 = (v9959 + v9949)
  t325 = (v9990 + v9949)
  t326 = (v10042 + v10034)
  t327 = (v8110 * v9790)
  t328 = (v11190 - v11125)
  t329 = (v11200 + v11125)
  t330 = (v11412 - v11410)
  t331 = (v11431 + v11410)
  t332 = (v11468 + v9640)
  t333 = (v11524 + v11516)
  t334 = (v11579 + v8720)
  t335 = (v11617 + v11609)
  t336 = (v11571 + v8294)
  t337 = (v11821 + v9748)
  t338 = zext<?>(v11937)
  t339 = zext<?>(v12088)
  t340 = zext<?>(v12149)
  t341 = zext<?>(v12180)
  t342 = zext<?>(v12211)
  t343 = zext<?>(v12542)
  t344 = zext<?>(v12633)
  t345 = (v12686 + v12684)
  t346 = (v12707 + v12684)
  t347 = (v12688 + 0x140003dc3)
  t348 = (v12736 + v12728)
  t349 = concat(0x0, (((~(v12814) & ~(v12818)) == 1) ? 0x1 : 0x0))
  t350 = (v12835 ^ v12787)
  t351 = (v12860 + v12837)
  t352 = (v12862 + v12852)
  t353 = (v12880 ^ v12787)
  t354 = (v12944 + v12882)
  t355 = (v12878 * v12822)
  t356 = concat(0x0, (((~(v13328) & ~(v13332)) == 1) ? 0x1 : 0x0))
  t357 = zext<?>(v13549)
  t358 = zext<?>(v13552)
  t359 = zext<?>(v13561)
  t360 = (v13587 * v13562)
  t361 = (v13807 - v13595)
  t362 = concat(0x0, (((~(v13863) & ~(v13867)) == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v14189)
  t364 = concat(extract<63:8>(v14190), (extract<7:0>(v12787) ^ 0x1))
  t365 = zext<?>(v14203)
  t366 = concat(extract<63:8>(v14204), (extract<7:0>(v12787) & (((~(v13863) & ~(v13867)) == 1) ? 0x1 : 0x0)))
  t367 = (v14226 - v14224)
  t368 = zext<?>(v14237)
  t369 = (v14228 * v14238)
  t370 = (v14347 - v14224)
  t371 = (v14354 - v14251)
  t372 = (v14370 + v14362)
  t373 = (v14224 + v14384)
  t374 = (v14447 - v14397)
  t375 = zext<?>(v14602)
  t376 = concat(extract<63:8>(v14603), (extract<7:0>(v12787) & (((~(v12814) & ~(v12818)) == 1) ? 0x1 : 0x0)))
  t377 = zext<?>(v14615)
  t378 = (v14449 * v14616)
  t379 = concat(extract<63:8>(v14616), 0x0)
  t380 = (v14814 - v13917)
  t381 = (v14816 - v14251)
  t382 = (v13917 + v14864)
  t383 = (v14883 + v14384)
  t384 = (v14832 - v14629)
  t385 = (v14891 + v14629)
  t386 = (v14899 + v14915)
  t387 = (v14907 + v14929)
  t388 = (v14991 * v14987)
  t389 = concat(0x0, (0x1 | ((v13307 == 1) ? 0x1 : 0x0)))
  t390 = zext<?>(v15014)
  t391 = zext<?>(v15017)
  t392 = (v15018 | v14960)
  t393 = (v15032 * v14987)
  t394 = (v15040 * v15034)
  t395 = (v15042 + v14993)
  t396 = (v14987 * v15038)
  t397 = (v15034 * v14989)
  t398 = (v15054 + v15461)
  t399 = (v15468 + v15058)
  t400 = (v15476 * v15484)
  t401 = (v15046 + v15486)
  t402 = (v15058 - v15486)
  t403 = concat(0x7fff001fed, ((v13307 == 1) ? 0x1 : 0x0))
  t404 = concat(extract<63:8>(v15490), (extract<7:0>(v12787) ^ 0x1))
  t405 = concat(0x7fff001fed, (((v13307 == 1) ? 0x1 : 0x0) | (extract<7:0>(v12787) ^ 0x1)))
  t406 = zext<?>(v15540)
  t407 = zext<?>(v15543)
  t408 = (v15558 * v15522)
  t409 = (v15564 * v15560)
  t410 = (v15566 + v15524)
  t411 = (v15578 * v15560)
  t412 = (v15586 + v15580)
  t413 = (v15590 * v14960)
  t414 = (v15570 + v15598)
  t415 = (v15580 - v15598)
  t416 = (v15620 + v15610)
  t417 = (v15626 + v15610)
  t418 = (v15630 * v15484)
  t419 = (v15602 + v15646)
  t420 = (v15638 - v15646)
  t421 = (v15712 ^ v12787)
  t422 = (v15733 + v15721)
  t423 = (v15743 * v15484)
  t424 = -(v15751)
  t425 = zext<?>(v15804)
  t426 = concat(0x0, ((v13842 == 1) ? 0x1 : 0x0))
  t427 = concat(extract<63:8>(v15805), ((extract<7:0>(v12787) ^ 0x1) | ((v13842 == 1) ? 0x1 : 0x0)))
  t428 = (v15877 * v15551)
  t429 = (v15889 + v15885)
  t430 = (v15891 * v14960)
  t431 = concat(0xff7f5bffeffcdf, (0x1 | ((v13842 == 1) ? 0x1 : 0x0)))
  t432 = concat(0xff7f5bffeffcdf, ((0x1 | ((v13842 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v12787) ^ 0x1) | ((v13842 == 1) ? 0x1 : 0x0))))
  t433 = (v15885 - v15899)
  t434 = (v15925 + v15917)
  t435 = (v15927 * v15935)
  t436 = concat(extract<63:8>(v15935), (v14614 | ((0x1 | ((v13842 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v12787) ^ 0x1) | ((v13842 == 1) ? 0x1 : 0x0)))))
  t437 = zext<?>(v15949)
  t438 = (v15954 * v15796)
  t439 = concat(extract<63:8>(v15965), (extract<7:0>(v12787) ^ 0x1))
  t440 = concat(extract<63:8>(v15965), ((extract<7:0>(v12787) ^ 0x1) | ((v12793 == 1) ? 0x1 : 0x0)))
  t441 = zext<?>(v15994)
  t442 = zext<?>(v15997)
  t443 = (v16016 * v16005)
  t444 = (v16024 + v15461)
  t445 = (v16051 * v16005)
  t446 = (v16082 - v16084)
  t447 = (v16086 * v13562)
  t448 = (v16098 - v16094)
  t449 = (v14806 - v16094)
  t450 = (v16120 + v16128)
  t451 = (v16094 + v16084)
  t452 = (v16154 + v16146)
  t453 = (v16187 + v14851)
  t454 = (v15551 * v16208)
  t455 = (v15917 - v15937)
  t456 = (v16214 + v16208)
  t457 = (v16210 + v12922)
  t458 = (v16234 + v15899)
  t459 = (v16242 + v15937)
  t460 = (v16266 + v16258)
  t461 = (v16268 + v15823)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2054)
  t477 = extract<55:48>(v2054)
  t478 = extract<47:40>(v2054)
  t479 = extract<39:32>(v2054)
  t480 = extract<31:24>(v2054)
  t481 = extract<23:16>(v2054)
  t482 = extract<15:8>(v2054)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2056)
  t491 = extract<55:48>(v2056)
  t492 = extract<47:40>(v2056)
  t493 = extract<39:32>(v2056)
  t494 = extract<31:24>(v2056)
  t495 = extract<23:16>(v2056)
  t496 = extract<15:8>(v2056)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2053)
  t505 = extract<55:48>(v2053)
  t506 = extract<47:40>(v2053)
  t507 = extract<39:32>(v2053)
  t508 = extract<31:24>(v2053)
  t509 = extract<23:16>(v2053)
  t510 = extract<15:8>(v2053)
  t511 = extract<63:56>(v2055)
  t512 = extract<55:48>(v2055)
  t513 = extract<47:40>(v2055)
  t514 = extract<39:32>(v2055)
  t515 = extract<31:24>(v2055)
  t516 = extract<23:16>(v2055)
  t517 = extract<15:8>(v2055)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2403)
  t526 = extract<55:48>(v2403)
  t527 = extract<47:40>(v2403)
  t528 = extract<39:32>(v2403)
  t529 = extract<31:24>(v2403)
  t530 = extract<23:16>(v2403)
  t531 = extract<15:8>(v2403)
  t532 = extract<63:56>(v2059)
  t533 = extract<55:48>(v2059)
  t534 = extract<47:40>(v2059)
  t535 = extract<39:32>(v2059)
  t536 = extract<31:24>(v2059)
  t537 = extract<23:16>(v2059)
  t538 = extract<15:8>(v2059)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v4027)
  t547 = extract<55:48>(v4027)
  t548 = extract<47:40>(v4027)
  t549 = extract<39:32>(v4027)
  t550 = extract<31:24>(v4027)
  t551 = extract<23:16>(v4027)
  t552 = extract<15:8>(v4027)
  t553 = extract<63:56>(v3910)
  t554 = extract<55:48>(v3910)
  t555 = extract<47:40>(v3910)
  t556 = extract<39:32>(v3910)
  t557 = extract<31:24>(v3910)
  t558 = extract<23:16>(v3910)
  t559 = extract<15:8>(v3910)
  t560 = extract<63:56>(v4160)
  t561 = extract<55:48>(v4160)
  t562 = extract<47:40>(v4160)
  t563 = extract<39:32>(v4160)
  t564 = extract<31:24>(v4160)
  t565 = extract<23:16>(v4160)
  t566 = extract<15:8>(v4160)
  t567 = extract<63:56>(v4200)
  t568 = extract<55:48>(v4200)
  t569 = extract<47:40>(v4200)
  t570 = extract<39:32>(v4200)
  t571 = extract<31:24>(v4200)
  t572 = extract<23:16>(v4200)
  t573 = extract<15:8>(v4200)
  t574 = (v4724 - v4731)
  t575 = extract<31:0>(v5085)
  t576 = (v5087 & 0xffffff)
  t577 = (v5098 & 0x6718ca)
  t578 = (v5101 + v5101)
  t579 = extract<31:0>((0xffffffffffe718ca + v4432))
  t580 = (v5118 & 0xffffff)
  t581 = -(v5109)
  t582 = (extract<31:0>(v4432) + v5129)
  t583 = (v5138 + 0xffe718ca)
  t584 = (v5147 & 0xffffff)
  t585 = extract<31:0>(v5166)
  t586 = (v5173 & 0xffffff)
  t587 = (extract<31:0>(v5188) & 0xffc69edf)
  t588 = (v5156 - v5121)
  t589 = (v5121 - v5090)
  t590 = ((extract<31:0>(v5166) + 0x634f6f) + zext<?>(v5222))
  t591 = (v5228 - v5195)
  t592 = (v5239 - extract<31:0>(v5218))
  t593 = (v5248 & 0xffffff)
  t594 = (v5228 & 0xffffff)
  t595 = extract<63:56>(v5186)
  t596 = extract<55:48>(v5186)
  t597 = extract<47:40>(v5186)
  t598 = extract<39:32>(v5186)
  t599 = extract<31:24>(v5186)
  t600 = extract<23:16>(v5186)
  t601 = extract<15:8>(v5186)
  t602 = (extract<31:0>(v5311) & 0x1876c)
  t603 = (v5195 + extract<31:0>(v5218))
  t604 = -(v5326)
  t605 = (v5335 & 0xffffff)
  t606 = (extract<31:0>(v5358) & extract<31:0>(v5218))
  t607 = (v5273 - v5281)
  t608 = (extract<31:0>(v5383) | v5360)
  t609 = (v5385 | v5318)
  t610 = (v5281 - v5176)
  t611 = extract<63:56>(v5419)
  t612 = extract<55:48>(v5419)
  t613 = extract<47:40>(v5419)
  t614 = extract<39:32>(v5419)
  t615 = extract<31:24>(v5419)
  t616 = extract<23:16>(v5419)
  t617 = extract<15:8>(v5419)
  t618 = extract<63:56>(v5432)
  t619 = extract<55:48>(v5432)
  t620 = extract<47:40>(v5432)
  t621 = extract<39:32>(v5432)
  t622 = extract<31:24>(v5432)
  t623 = extract<23:16>(v5432)
  t624 = extract<15:8>(v5432)
  t625 = (extract<31:0>(v5409) - v5393)
  t626 = (v5475 + 0xffffc3b6)
  t627 = extract<31:0>(v5578)
  t628 = extract<63:56>(v5560)
  t629 = extract<55:48>(v5560)
  t630 = extract<47:40>(v5560)
  t631 = extract<39:32>(v5560)
  t632 = extract<31:24>(v5560)
  t633 = extract<23:16>(v5560)
  t634 = extract<15:8>(v5560)
  t635 = ((((v5866 == 0) ? 0x1 : 0x0) | 0x1) & 0x49)
  t636 = zext<?>(v5993)
  t637 = extract<63:56>(v6010)
  t638 = extract<55:48>(v6010)
  t639 = extract<47:40>(v6010)
  t640 = extract<39:32>(v6010)
  t641 = extract<31:24>(v6010)
  t642 = extract<23:16>(v6010)
  t643 = extract<15:8>(v6010)
  t644 = extract<63:56>(v6070)
  t645 = extract<55:48>(v6070)
  t646 = extract<47:40>(v6070)
  t647 = extract<39:32>(v6070)
  t648 = extract<31:24>(v6070)
  t649 = extract<23:16>(v6070)
  t650 = extract<15:8>(v6070)
  t651 = extract<63:56>(v6105)
  t652 = extract<55:48>(v6105)
  t653 = extract<47:40>(v6105)
  t654 = extract<39:32>(v6105)
  t655 = extract<31:24>(v6105)
  t656 = extract<23:16>(v6105)
  t657 = extract<15:8>(v6105)
  t658 = extract<63:56>(v6334)
  t659 = extract<55:48>(v6334)
  t660 = extract<47:40>(v6334)
  t661 = extract<39:32>(v6334)
  t662 = extract<31:24>(v6334)
  t663 = extract<23:16>(v6334)
  t664 = extract<15:8>(v6334)
  t665 = extract<63:56>(v7025)
  t666 = extract<55:48>(v7025)
  t667 = extract<47:40>(v7025)
  t668 = extract<39:32>(v7025)
  t669 = extract<31:24>(v7025)
  t670 = extract<23:16>(v7025)
  t671 = extract<15:8>(v7025)
  t672 = extract<63:56>(v8125)
  t673 = extract<55:48>(v8125)
  t674 = extract<47:40>(v8125)
  t675 = extract<39:32>(v8125)
  t676 = extract<31:24>(v8125)
  t677 = extract<23:16>(v8125)
  t678 = extract<15:8>(v8125)
  t679 = extract<63:56>(v8138)
  t680 = extract<55:48>(v8138)
  t681 = extract<47:40>(v8138)
  t682 = extract<39:32>(v8138)
  t683 = extract<31:24>(v8138)
  t684 = extract<23:16>(v8138)
  t685 = extract<15:8>(v8138)
  t686 = extract<63:56>(v8151)
  t687 = extract<55:48>(v8151)
  t688 = extract<47:40>(v8151)
  t689 = extract<39:32>(v8151)
  t690 = extract<31:24>(v8151)
  t691 = extract<23:16>(v8151)
  t692 = extract<15:8>(v8151)
  t693 = extract<63:56>(v8164)
  t694 = extract<55:48>(v8164)
  t695 = extract<47:40>(v8164)
  t696 = extract<39:32>(v8164)
  t697 = extract<31:24>(v8164)
  t698 = extract<23:16>(v8164)
  t699 = extract<15:8>(v8164)
  t700 = extract<63:56>(v8177)
  t701 = extract<55:48>(v8177)
  t702 = extract<47:40>(v8177)
  t703 = extract<39:32>(v8177)
  t704 = extract<31:24>(v8177)
  t705 = extract<23:16>(v8177)
  t706 = extract<15:8>(v8177)
  t707 = (v8216 - v8223)
  t708 = (extract<31:0>(v8240) & extract<31:0>(v8057))
  t709 = extract<63:56>(v8294)
  t710 = extract<55:48>(v8294)
  t711 = extract<47:40>(v8294)
  t712 = extract<39:32>(v8294)
  t713 = extract<31:24>(v8294)
  t714 = extract<23:16>(v8294)
  t715 = extract<15:8>(v8294)
  t716 = extract<63:56>(v8720)
  t717 = extract<55:48>(v8720)
  t718 = extract<47:40>(v8720)
  t719 = extract<39:32>(v8720)
  t720 = extract<31:24>(v8720)
  t721 = extract<23:16>(v8720)
  t722 = extract<15:8>(v8720)
  t723 = extract<63:56>(v9640)
  t724 = extract<55:48>(v9640)
  t725 = extract<47:40>(v9640)
  t726 = extract<39:32>(v9640)
  t727 = extract<31:24>(v9640)
  t728 = extract<23:16>(v9640)
  t729 = extract<15:8>(v9640)
  t730 = extract<63:56>(v9748)
  t731 = extract<55:48>(v9748)
  t732 = extract<47:40>(v9748)
  t733 = extract<39:32>(v9748)
  t734 = extract<31:24>(v9748)
  t735 = extract<23:16>(v9748)
  t736 = extract<15:8>(v9748)
  t737 = extract<31:0>(v9806)
  t738 = (v9808 & 0x38dd7f13)
  t739 = (v9811 + v9811)
  t740 = (extract<31:0>(v9866) & 0xcb3629d)
  t741 = (v9850 - v9828)
  t742 = (extract<31:0>(v9859) + zext<?>(v9883))
  t743 = (v9850 - v9898)
  t744 = (v9889 - (v9873 + zext<?>(v9907)))
  t745 = (v9913 + 0x2659b14e)
  t746 = extract<63:56>(v10919)
  t747 = extract<55:48>(v10919)
  t748 = extract<47:40>(v10919)
  t749 = extract<39:32>(v10919)
  t750 = extract<31:24>(v10919)
  t751 = extract<23:16>(v10919)
  t752 = extract<15:8>(v10919)
  t753 = extract<63:56>(v10135)
  t754 = extract<55:48>(v10135)
  t755 = extract<47:40>(v10135)
  t756 = extract<39:32>(v10135)
  t757 = extract<31:24>(v10135)
  t758 = extract<23:16>(v10135)
  t759 = extract<15:8>(v10135)
  t760 = extract<63:56>(v11204)
  t761 = extract<55:48>(v11204)
  t762 = extract<47:40>(v11204)
  t763 = extract<39:32>(v11204)
  t764 = extract<31:24>(v11204)
  t765 = extract<23:16>(v11204)
  t766 = extract<15:8>(v11204)
  t767 = extract<63:56>(v11435)
  t768 = extract<55:48>(v11435)
  t769 = extract<47:40>(v11435)
  t770 = extract<39:32>(v11435)
  t771 = extract<31:24>(v11435)
  t772 = extract<23:16>(v11435)
  t773 = extract<15:8>(v11435)
  t774 = extract<63:56>(v11668)
  t775 = extract<55:48>(v11668)
  t776 = extract<47:40>(v11668)
  t777 = extract<39:32>(v11668)
  t778 = extract<31:24>(v11668)
  t779 = extract<23:16>(v11668)
  t780 = extract<15:8>(v11668)
  t781 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v11444, v11445, v11446, v11447, v11448, v11449, v11450, v11451)
  t782 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t783 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v11213, v11214, v11215, v11216, v11217, v11218, v11219, v11220)
  t784 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11108, v11109, v11110, v11111, v11112, v11113, v11114, v11115)
  t785 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t786 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t787 = concat(v10933, v10934, v10935, v10936, v10937, v10938, v10939, v10940, v10922, v10923, v10924, v10925, v10926, v10927, v10928, v10929)
  t788 = extract<63:56>(v12688)
  t789 = extract<55:48>(v12688)
  t790 = extract<47:40>(v12688)
  t791 = extract<39:32>(v12688)
  t792 = extract<31:24>(v12688)
  t793 = extract<23:16>(v12688)
  t794 = extract<15:8>(v12688)
  t795 = extract<63:56>(v12709)
  t796 = extract<55:48>(v12709)
  t797 = extract<47:40>(v12709)
  t798 = extract<39:32>(v12709)
  t799 = extract<31:24>(v12709)
  t800 = extract<23:16>(v12709)
  t801 = extract<15:8>(v12709)
  t802 = extract<63:56>(v11847)
  t803 = extract<55:48>(v11847)
  t804 = extract<47:40>(v11847)
  t805 = extract<39:32>(v11847)
  t806 = extract<31:24>(v11847)
  t807 = extract<23:16>(v11847)
  t808 = extract<15:8>(v11847)
  t809 = (v12787 - v12789)
  t810 = ((v12793 == 1) ? 0x1 : 0x0)
  t811 = (v12787 - v12803)
  t812 = extract<63:56>(v12952)
  t813 = extract<55:48>(v12952)
  t814 = extract<47:40>(v12952)
  t815 = extract<39:32>(v12952)
  t816 = extract<31:24>(v12952)
  t817 = extract<23:16>(v12952)
  t818 = extract<15:8>(v12952)
  t819 = extract<63:56>(v13184)
  t820 = extract<55:48>(v13184)
  t821 = extract<47:40>(v13184)
  t822 = extract<39:32>(v13184)
  t823 = extract<31:24>(v13184)
  t824 = extract<23:16>(v13184)
  t825 = extract<15:8>(v13184)
  t826 = (v12787 - v13303)
  t827 = ((v13307 == 1) ? 0x1 : 0x0)
  t828 = (v12787 - v13317)
  t829 = extract<31:0>(v12787)
  t830 = (v13549 & extract<31:0>(v13334))
  t831 = extract<7:0>(v13552)
  t832 = zext<?>(v13560)
  t833 = extract<63:56>(v13562)
  t834 = extract<55:48>(v13562)
  t835 = extract<47:40>(v13562)
  t836 = extract<39:32>(v13562)
  t837 = extract<31:24>(v13561)
  t838 = extract<23:16>(v13561)
  t839 = extract<15:8>(v13561)
  t840 = (v12787 - v13838)
  t841 = ((v13842 == 1) ? 0x1 : 0x0)
  t842 = (v12787 - v13852)
  t843 = (extract<7:0>(v12787) ^ 0x1)
  t844 = extract<63:56>(v12787)
  t845 = extract<55:48>(v12787)
  t846 = extract<47:40>(v12787)
  t847 = extract<39:32>(v12787)
  t848 = extract<31:24>(v12787)
  t849 = extract<23:16>(v12787)
  t850 = extract<15:8>(v12787)
  t851 = (extract<7:0>(v12787) & (((~(v13863) & ~(v13867)) == 1) ? 0x1 : 0x0))
  t852 = zext<?>(v14236)
  t853 = extract<63:56>(v14238)
  t854 = extract<55:48>(v14238)
  t855 = extract<47:40>(v14238)
  t856 = extract<39:32>(v14238)
  t857 = extract<31:24>(v14237)
  t858 = extract<23:16>(v14237)
  t859 = extract<15:8>(v14237)
  t860 = extract<63:56>(v14384)
  t861 = extract<55:48>(v14384)
  t862 = extract<47:40>(v14384)
  t863 = extract<39:32>(v14384)
  t864 = extract<31:24>(v14384)
  t865 = extract<23:16>(v14384)
  t866 = extract<15:8>(v14384)
  t867 = (extract<7:0>(v12787) & (((~(v12814) & ~(v12818)) == 1) ? 0x1 : 0x0))
  t868 = zext<?>(v14614)
  t869 = extract<63:56>(v14616)
  t870 = extract<55:48>(v14616)
  t871 = extract<47:40>(v14616)
  t872 = extract<39:32>(v14616)
  t873 = extract<31:24>(v14615)
  t874 = extract<23:16>(v14615)
  t875 = extract<15:8>(v14615)
  t876 = extract<63:56>(v14851)
  t877 = extract<55:48>(v14851)
  t878 = extract<47:40>(v14851)
  t879 = extract<39:32>(v14851)
  t880 = extract<31:24>(v14851)
  t881 = extract<23:16>(v14851)
  t882 = extract<15:8>(v14851)
  t883 = extract<63:56>(v14864)
  t884 = extract<55:48>(v14864)
  t885 = extract<47:40>(v14864)
  t886 = extract<39:32>(v14864)
  t887 = extract<31:24>(v14864)
  t888 = extract<23:16>(v14864)
  t889 = extract<15:8>(v14864)
  t890 = extract<63:56>(v14939)
  t891 = extract<55:48>(v14939)
  t892 = extract<47:40>(v14939)
  t893 = extract<39:32>(v14939)
  t894 = extract<31:24>(v14939)
  t895 = extract<23:16>(v14939)
  t896 = extract<15:8>(v14939)
  t897 = extract<63:56>(v14960)
  t898 = extract<55:48>(v14960)
  t899 = extract<47:40>(v14960)
  t900 = extract<39:32>(v14960)
  t901 = (0x1 | ((v13307 == 1) ? 0x1 : 0x0))
  t902 = zext<?>(v15013)
  t903 = (v15014 & concat(v13569, v13570, v13571, v13572))
  t904 = extract<63:56>(v15373)
  t905 = extract<55:48>(v15373)
  t906 = extract<47:40>(v15373)
  t907 = extract<39:32>(v15373)
  t908 = extract<31:24>(v15373)
  t909 = extract<23:16>(v15373)
  t910 = extract<15:8>(v15373)
  t911 = extract<63:56>(v15386)
  t912 = extract<55:48>(v15386)
  t913 = extract<47:40>(v15386)
  t914 = extract<39:32>(v15386)
  t915 = extract<31:24>(v15386)
  t916 = extract<23:16>(v15386)
  t917 = extract<15:8>(v15386)
  t918 = extract<63:56>(v15414)
  t919 = extract<55:48>(v15414)
  t920 = extract<47:40>(v15414)
  t921 = extract<39:32>(v15414)
  t922 = extract<31:24>(v15414)
  t923 = extract<23:16>(v15414)
  t924 = extract<15:8>(v15414)
  t925 = (((v13307 == 1) ? 0x1 : 0x0) | (extract<7:0>(v12787) ^ 0x1))
  t926 = zext<?>(v15539)
  t927 = (v15540 & 0x1)
  t928 = extract<31:0>(v15530)
  t929 = extract<63:56>(v15823)
  t930 = extract<55:48>(v15823)
  t931 = extract<47:40>(v15823)
  t932 = extract<39:32>(v15823)
  t933 = extract<31:24>(v15823)
  t934 = extract<23:16>(v15823)
  t935 = extract<15:8>(v15823)
  t936 = extract<63:56>(v15512)
  t937 = extract<55:48>(v15512)
  t938 = extract<47:40>(v15512)
  t939 = extract<39:32>(v15512)
  t940 = extract<31:24>(v15512)
  t941 = extract<23:16>(v15512)
  t942 = extract<15:8>(v15512)
  t943 = extract<63:56>(v15670)
  t944 = extract<55:48>(v15670)
  t945 = extract<47:40>(v15670)
  t946 = extract<39:32>(v15670)
  t947 = extract<31:24>(v15670)
  t948 = extract<23:16>(v15670)
  t949 = extract<15:8>(v15670)
  t950 = extract<63:56>(v15775)
  t951 = extract<55:48>(v15775)
  t952 = extract<47:40>(v15775)
  t953 = extract<39:32>(v15775)
  t954 = extract<31:24>(v15775)
  t955 = extract<23:16>(v15775)
  t956 = extract<15:8>(v15775)
  t957 = (v14614 | ((0x1 | ((v13842 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v12787) ^ 0x1) | ((v13842 == 1) ? 0x1 : 0x0))))
  t958 = zext<?>(v15948)
  t959 = extract<63:56>(v15965)
  t960 = extract<55:48>(v15965)
  t961 = extract<47:40>(v15965)
  t962 = extract<39:32>(v15965)
  t963 = extract<31:24>(v15965)
  t964 = extract<23:16>(v15965)
  t965 = extract<15:8>(v15965)
  t966 = ((extract<7:0>(v12787) ^ 0x1) | ((v12793 == 1) ? 0x1 : 0x0))
  t967 = zext<?>(v15993)
  t968 = (v15994 & 0x1)
  t969 = extract<63:56>(v16028)
  t970 = extract<55:48>(v16028)
  t971 = extract<47:40>(v16028)
  t972 = extract<39:32>(v16028)
  t973 = extract<31:24>(v16028)
  t974 = extract<23:16>(v16028)
  t975 = extract<15:8>(v16028)
  t976 = extract<63:56>(v16063)
  t977 = extract<55:48>(v16063)
  t978 = extract<47:40>(v16063)
  t979 = extract<39:32>(v16063)
  t980 = extract<31:24>(v16063)
  t981 = extract<23:16>(v16063)
  t982 = extract<15:8>(v16063)
  t983 = extract<63:56>(v16168)
  t984 = extract<55:48>(v16168)
  t985 = extract<47:40>(v16168)
  t986 = extract<39:32>(v16168)
  t987 = extract<31:24>(v16168)
  t988 = extract<23:16>(v16168)
  t989 = extract<15:8>(v16168)
  t990 = extract<63:56>(v16189)
  t991 = extract<55:48>(v16189)
  t992 = extract<47:40>(v16189)
  t993 = extract<39:32>(v16189)
  t994 = extract<31:24>(v16189)
  t995 = extract<23:16>(v16189)
  t996 = extract<15:8>(v16189)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b45808: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14269b654: mov rbp, rsp
    rbp = v2783;

    // 0x14269b65e: mov r13, r12
    r13 = v2673;

    // 0x14269b661: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14269b670: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14269b678: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x14269b6a3: mov r11, rcx
    r11 = v2855;

    // 0x14269b6df: mov r10, rdx
    r10 = v2905;

    // 0x14269b6f9: mov rdi, rbx
    rdi = v2820;

    // 0x14269b6fc: xor rdi, rsi
    rdi = v2924;

    // 0x14269b703: mov rcx, rdi
    rcx = v2935;

    // 0x14269b70a: mov rax, rdi
    rax = v2935;

    // 0x14269b711: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14269b74b: mov rsi, rbx
    rsi = v2820;

    // 0x14269b74e: xor rsi, rdx
    rsi = v3017;

    // 0x14269b755: mov rcx, rsi
    rcx = v3028;

    // 0x14269b75c: mov rdi, rsi
    rdi = v3028;

    // 0x14269b763: shr rdi, cl
    rdi = v3043;

    // 0x14269b77a: mov r9, rbx
    r9 = v2820;

    // 0x14269b77d: xor r9, r8
    r9 = v3075;

    // 0x14269b784: mov rcx, r9
    rcx = v3086;

    // 0x14269b78b: mov rsi, r9
    rsi = v3086;

    // 0x14269b7b6: mov r8, rbx
    r8 = v2820;

    // 0x14269b7b9: xor r8, rdi
    r8 = v3143;

    // 0x14269b7c0: mov rcx, r8
    rcx = v3154;

    // 0x14269b7c7: mov r9, r8
    r9 = v3154;

    // 0x14269b813: mov r8, rbx
    r8 = v2820;

    // 0x14269b816: xor r8, rdi
    r8 = v3250;

    // 0x14269b81d: mov rcx, r8
    rcx = v3261;

    // 0x14269b824: mov r9, r8
    r9 = v3261;

    // 0x14269b880: mov rdi, rbx
    rdi = v2820;

    // 0x14269b883: xor rdi, rsi
    rdi = v3371;

    // 0x14269b88a: mov rcx, rdi
    rcx = v3382;

    // 0x14269b891: mov rdx, rdi
    rdx = v3382;

    // 0x14269b8a5: mov r9, rbx
    r9 = v2820;

    // 0x14269b8a8: xor r9, r8
    r9 = v3411;

    // 0x14269b8af: mov rcx, r9
    rcx = v3422;

    // 0x14269b8b6: mov r10, r9
    r10 = v3422;

    // 0x14269b8de: mov r10, rcx
    r10 = v3482;

    // 0x14269b8ef: mov r9, rbx
    r9 = v2820;

    // 0x14269b8f2: mov rdi, rbx
    rdi = v2820;

    // 0x14269b8f5: xor rdi, rsi
    rdi = v3502;

    // 0x14269b8fc: mov rcx, rdi
    rcx = v3515;

    // 0x14269b903: mov r8, rdi
    r8 = v3515;

    // 0x14269b924: mov r8, rcx
    r8 = v3564;

    // 0x14269b941: sub rsi, r12
    rsi = v3606;

    // 0x14269b950: mov rcx, r10
    rcx = v3489;

    // 0x14269b963: mov r8, r9
    r8 = v3504;

    // 0x14269b966: mov r11, r9
    r11 = v3504;

    // 0x14269b970: xor r8, rdi
    r8 = v3641;

    // 0x14269b977: mov rcx, r8
    rcx = v3665;

    // 0x14269b97e: mov r9, r8
    r9 = v3665;

    // 0x14269b9aa: mov r10, rcx
    r10 = v3746;

    // 0x14269b9b7: mov r8, r11
    r8 = v3645;

    // 0x14269b9ba: xor r8, rdi
    r8 = v3750;

    // 0x14269b9c1: mov rcx, r8
    rcx = v3761;

    // 0x14269b9c8: mov r9, r8
    r9 = v3761;

    // 0x14269b9cf: shr r9, cl
    r9 = v3776;

    // 0x14269b9e6: sub r9, r12
    r9 = v3821;

    // 0x14269b9fd: sub r11, rsi
    r11 = v3838;

    // 0x14269ba27: mov rbx, rcx
    rbx = v3900;

    // 0x14269ba2a: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x14269ba3b: mov rdi, rax
    rdi = v3904;

    // 0x14269ba3e: mov r8, rax
    r8 = v3904;

    // 0x14269ba41: xor rdi, rdx
    rdi = t1;

    // 0x14269ba44: imul rdi, rdx
    rdi = t2;

    // 0x14269ba48: mov rcx, rdi
    rcx = v3919;

    // 0x14269ba4b: shr rcx, 0x3c
    rcx = t3;

    // 0x14269ba4f: mov rax, rdi
    rax = v3919;

    // 0x14269ba52: shr rax, 0x20
    rax = t4;

    // 0x14269ba56: shr rax, cl
    rax = t5;

    // 0x14269ba59: add r11, rsi
    r11 = v3626;

    // 0x14269ba5c: xor rax, rdi
    rax = t6;

    // 0x14269ba5f: imul rax, rdx
    rax = t7;

    // 0x14269ba6d: mov rsi, r8
    rsi = v3910;

    // 0x14269ba70: xor rsi, rdx
    rsi = t8;

    // 0x14269ba73: imul rsi, rdx
    rsi = t9;

    // 0x14269ba77: mov rcx, rsi
    rcx = v3978;

    // 0x14269ba7a: shr rcx, 0x3c
    rcx = t10;

    // 0x14269ba7e: mov rdi, rsi
    rdi = v3978;

    // 0x14269ba81: shr rdi, 0x20
    rdi = t11;

    // 0x14269ba85: shr rdi, cl
    rdi = t12;

    // 0x14269ba88: xor rdi, rsi
    rdi = t13;

    // 0x14269ba8b: imul rdi, rdx
    rdi = t14;

    // 0x14269ba8f: xor rdi, rax
    rdi = t15;

    // 0x14269ba9c: xor rcx, rdi
    rcx = t16;

    // 0x14269ba9f: mov r10, rcx
    r10 = v4027;

    // 0x14269bab3: mov rdi, r8
    rdi = v3910;

    // 0x14269bab6: xor rdi, rsi
    rdi = t17;

    // 0x14269bab9: imul rdi, rsi
    rdi = t18;

    // 0x14269babd: mov rcx, rdi
    rcx = v4058;

    // 0x14269bac0: shr rcx, 0x3c
    rcx = t19;

    // 0x14269bac4: mov rdx, rdi
    rdx = v4058;

    // 0x14269bac7: shr rdx, 0x20
    rdx = t20;

    // 0x14269bacb: shr rdx, cl
    rdx = t21;

    // 0x14269bace: xor rdx, rdi
    rdx = t22;

    // 0x14269bad1: imul rdx, rsi
    rdx = t23;

    // 0x14269bad5: xor rdx, rax
    rdx = t24;

    // 0x14269bae2: mov rdi, r8
    rdi = v3910;

    // 0x14269bae5: mov r9, r8
    r9 = v3910;

    // 0x14269baef: xor rdi, rsi
    rdi = t25;

    // 0x14269baf2: imul rdi, rsi
    rdi = t26;

    // 0x14269baf6: mov rcx, rdi
    rcx = v4129;

    // 0x14269baf9: shr rcx, 0x3c
    rcx = t27;

    // 0x14269bafd: mov r8, rdi
    r8 = v4129;

    // 0x14269bb00: shr r8, 0x20
    r8 = t28;

    // 0x14269bb04: shr r8, cl
    r8 = t29;

    // 0x14269bb11: xor rcx, rdx
    rcx = t30;

    // 0x14269bb14: mov r14, rcx
    r14 = v4160;

    // 0x14269bb1e: xor r8, rdi
    r8 = t31;

    // 0x14269bb21: imul r8, rsi
    r8 = t32;

    // 0x14269bb25: xor r8, rax
    r8 = t33;

    // 0x14269bb32: xor rcx, r8
    rcx = t34;

    // 0x14269bb35: mov rdi, rcx
    rdi = v4200;

    // 0x14269bb5f: sub r8, rdx
    r8 = v4255;

    // 0x14269bb6d: mov rcx, r14
    rcx = v4167;

    // 0x14269bb70: or rcx, r10
    rcx = t35;

    // 0x14269bb75: or rcx, rdi
    rcx = t36;

    // 0x14269bb78: sete sil
    rsi = t37;

    // 0x14269bb86: xor r9, rdi
    r9 = t38;

    // 0x14269bb89: imul r9, rdi
    r9 = t39;

    // 0x14269bb8d: mov rcx, r9
    rcx = v4316;

    // 0x14269bb90: shr rcx, 0x3c
    rcx = t40;

    // 0x14269bb94: mov r10, r9
    r10 = v4316;

    // 0x14269bb97: shr r10, 0x20
    r10 = t41;

    // 0x14269bb9b: shr r10, cl
    r10 = t42;

    // 0x14269bba4: xor r10, r9
    r10 = t43;

    // 0x14269bba7: imul r10, rdi
    r10 = t44;

    // 0x14269bbab: xor r10, rax
    r10 = t45;

    // 0x14269bbae: sub r10, rdx
    r10 = v4374;

    // 0x14269bbb1: sub r10, r8
    r10 = v4381;

    // 0x14269bbbe: add rdi, r10
    rdi = t46;

    // 0x14269bbcd: add rdx, rax
    rdx = v4411;

    // 0x14269bbd0: mov r14, qword ptr [r13 + 0x158]
    r14 = v2059;

    // 0x14269bbe1: mov r10, r14
    r10 = v4432;

    // 0x14269bbe4: xor r10, r9
    r10 = t47;

    // 0x14269bbe7: imul r10, r9
    r10 = t48;

    // 0x14269bbeb: mov rcx, r10
    rcx = v4445;

    // 0x14269bbee: shr rcx, 0x3c
    rcx = t49;

    // 0x14269bbf2: mov rax, r10
    rax = v4445;

    // 0x14269bbf5: shr rax, 0x20
    rax = t50;

    // 0x14269bbf9: shr rax, cl
    rax = t51;

    // 0x14269bc06: sub rsi, rdx
    rsi = v4474;

    // 0x14269bc09: xor rax, r10
    rax = t52;

    // 0x14269bc0c: imul rax, r9
    rax = t53;

    // 0x14269bc1a: mov r10, r14
    r10 = v4432;

    // 0x14269bc1d: xor r10, r9
    r10 = t54;

    // 0x14269bc20: imul r10, r9
    r10 = t55;

    // 0x14269bc24: mov rcx, r10
    rcx = v4506;

    // 0x14269bc27: shr rcx, 0x3c
    rcx = t56;

    // 0x14269bc2b: mov rdx, r10
    rdx = v4506;

    // 0x14269bc2e: shr rdx, 0x20
    rdx = t57;

    // 0x14269bc32: shr rdx, cl
    rdx = t58;

    // 0x14269bc35: xor rdx, r10
    rdx = t59;

    // 0x14269bc38: imul rdx, r9
    rdx = t60;

    // 0x14269bc3c: xor rdx, rax
    rdx = t61;

    // 0x14269bc49: mov r10, r14
    r10 = v4432;

    // 0x14269bc4c: xor r10, r9
    r10 = t62;

    // 0x14269bc4f: imul r10, r9
    r10 = t63;

    // 0x14269bc53: mov rcx, r10
    rcx = v4564;

    // 0x14269bc56: shr rcx, 0x3c
    rcx = t64;

    // 0x14269bc5a: mov rbx, r10
    rbx = v4564;

    // 0x14269bc5d: shr rbx, 0x20
    rbx = t65;

    // 0x14269bc61: shr rbx, cl
    rbx = t66;

    // 0x14269bc6e: xor rcx, rdx
    rcx = t67;

    // 0x14269bc71: xor rbx, r10
    rbx = t68;

    // 0x14269bc74: imul rbx, r9
    rbx = t69;

    // 0x14269bc78: xor rbx, rax
    rbx = t70;

    // 0x14269bc85: xor rdx, rbx
    rdx = t71;

    // 0x14269bc8b: mov r15, qword ptr [rbp - 0x10]
    r15 = v2855;

    // 0x14269bc9e: or rdx, rcx
    rdx = t72;

    // 0x14269bca1: sete r9b
    r9 = t73;

    // 0x14269bcaf: mov r10, r14
    r10 = v4432;

    // 0x14269bcb2: xor r10, rdx
    r10 = t74;

    // 0x14269bcb5: imul r10, rdx
    r10 = t75;

    // 0x14269bcb9: mov rcx, r10
    rcx = v4677;

    // 0x14269bcbc: shr rcx, 0x3c
    rcx = t76;

    // 0x14269bcc0: mov rbx, r10
    rbx = v4677;

    // 0x14269bcc3: shr rbx, 0x20
    rbx = t77;

    // 0x14269bcc7: shr rbx, cl
    rbx = t78;

    // 0x14269bccd: xor rbx, r10
    rbx = t79;

    // 0x14269bcd0: imul rbx, rdx
    rbx = t80;

    // 0x14269bcd4: xor rbx, rax
    rbx = t81;

    // 0x14269bce6: sete dl
    rdx = t82;

    // 0x14269bce9: mov r10, rdx
    r10 = v4748;

    // 0x14269bcf6: mov rbx, r14
    rbx = v4432;

    // 0x14269bcf9: xor rbx, rdx
    rbx = t83;

    // 0x14269bcfc: imul rbx, rdx
    rbx = t84;

    // 0x14269bd00: mov rcx, rbx
    rcx = v4763;

    // 0x14269bd03: shr rcx, 0x3c
    rcx = t85;

    // 0x14269bd07: mov r15, rbx
    r15 = v4763;

    // 0x14269bd0a: shr r15, 0x20
    r15 = t86;

    // 0x14269bd0e: shr r15, cl
    r15 = t87;

    // 0x14269bd1c: xor r15, rbx
    r15 = t88;

    // 0x14269bd1f: imul r15, rdx
    r15 = t89;

    // 0x14269bd23: xor r15, rax
    r15 = t90;

    // 0x14269bd26: sub r15, r12
    r15 = v4823;

    // 0x14269bd29: mov rax, r15
    rax = v4830;

    // 0x14269bd2c: sub rax, r11
    rax = v4838;

    // 0x14269bd2f: sub rax, r8
    rax = v4840;

    // 0x14269bd32: sub rax, rdi
    rax = v4848;

    // 0x14269bd39: mov rdx, qword ptr [r13]
    rdx = v2710;

    // 0x14269bd41: add rdx, r12
    rdx = v4875;

    // 0x14269bd48: add r11, rdx
    r11 = v4888;

    // 0x14269bd4b: add r11, qword ptr [rbp - 0x20]
    r11 = v4907;

    // 0x14269bd4f: sub rax, rsi
    rax = v4856;

    // 0x14269bd52: add r11, rsi
    r11 = v4915;

    // 0x14269bd5f: add rax, rdx
    rax = t91;

    // 0x14269bd73: add r11, rax
    r11 = v4955;

    // 0x14269bd7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4345;

    // 0x14269bd7e: or rsi, qword ptr [rbp - 0x60]
    rsi = v4265;

    // 0x14269bd86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3728;

    // 0x14269bd8e: mov r8, qword ptr [r13 + 8]
    r8 = v2048;

    // 0x14269bda0: imul rdx, r8
    rdx = t92;

    // 0x14269bdb4: or rdi, rsi
    rdi = v4984;

    // 0x14269bdb7: mov r10, rdi
    r10 = v5046;

    // 0x14269bdd0: add r13, rdx
    r13 = v5017;

    // 0x14269bdd3: imul r8, rsi
    r8 = t93;

    // 0x14269bde0: mov rdx, r14
    rdx = v4432;

    // 0x14269bde3: mov r9d, edx
    r9 = t94;

    // 0x14269bde6: and r9d, ebx
    r9 = t95;

    // 0x14269bde9: mov eax, edx
    rax = t96;

    // 0x14269bdeb: and eax, 0x6718ca
    rax = t97;

    // 0x14269bdf0: add eax, eax
    rax = t98;

    // 0x14269bdf2: lea ecx, [r14 - 0x18e736]
    rcx = t99;

    // 0x14269bdf9: and ecx, ebx
    rcx = t100;

    // 0x14269bdfb: neg eax
    rax = t101;

    // 0x14269bdfd: add r14d, eax
    r14 = t102;

    // 0x14269be00: add r14d, 0xffe718ca
    r14 = t103;

    // 0x14269be07: and r14d, ebx
    r14 = t104;

    // 0x14269be0a: mov rsi, rdx
    rsi = v5085;

    // 0x14269be0d: shr rsi, 0x18
    rsi = t105;

    // 0x14269be11: mov r12d, esi
    r12 = t106;

    // 0x14269be14: and r12d, ebx
    r12 = t107;

    // 0x14269be17: mov r11, rdx
    r11 = v5085;

    // 0x14269be1a: mov rax, rdx
    rax = v5085;

    // 0x14269be1d: shr r11, 0x17
    r11 = t108;

    // 0x14269be21: and r11d, 0xffc69edf
    r11 = t109;

    // 0x14269be2d: seta dl
    rdx = t110;

    // 0x14269be33: adc esi, 0x634f6f
    rsi = t111;

    // 0x14269be39: mov ecx, esi
    rcx = t111;

    // 0x14269be3b: sub ecx, r11d
    rcx = t112;

    // 0x14269be3e: sub ecx, edx
    rcx = t113;

    // 0x14269be40: mov r9d, ecx
    r9 = t113;

    // 0x14269be43: shl rcx, 0x18
    rcx = t114;

    // 0x14269be47: or r14, rcx
    r14 = t115;

    // 0x14269be4a: and r9d, ebx
    r9 = t116;

    // 0x14269be4d: and esi, ebx
    rsi = t117;

    // 0x14269be4f: mov rcx, rax
    rcx = v5186;

    // 0x14269be56: mov rbx, rax
    rbx = v5186;

    // 0x14269be59: shr rbx, 0x30
    rbx = t118;

    // 0x14269be5d: shr rcx, 0x2f
    rcx = t119;

    // 0x14269be61: and ecx, 0x1876c
    rcx = t120;

    // 0x14269be67: add r11d, edx
    r11 = t121;

    // 0x14269be6a: neg r11d
    r11 = t122;

    // 0x14269be76: sete al
    rax = t123;

    // 0x14269be79: and eax, edx
    rax = t124;

    // 0x14269be80: seta dl
    rdx = t125;

    // 0x14269be83: or edx, eax
    rdx = t126;

    // 0x14269be85: or edx, ecx
    rdx = t127;

    // 0x14269be8a: adc bx, 0
    rbx = t128;

    // 0x14269be8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x14269be92: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x14269be9d: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x14269bea8: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x14269beba: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2987;

    // 0x14269bec1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3219;

    // 0x14269becc: sub ebx, edx
    rbx = t129;

    // 0x14269bed8: and r11, r14
    r11 = t130;

    // 0x14269bedb: add ebx, 0xffffc3b6
    rbx = t131;

    // 0x14269bee1: shl rbx, 0x30
    rbx = t132;

    // 0x14269bee5: or r11, rbx
    r11 = t133;

    // 0x14269bee8: add r8, r11
    r8 = t134;

    // 0x14269beeb: add r8, r10
    r8 = v5516;

    // 0x14269beee: mov r12, qword ptr [rbp - 0x48]
    r12 = v4640;

    // 0x14269bef6: add r13, r8
    r13 = v5067;

    // 0x14269bef9: sub r10, r8
    r10 = v5079;

    // 0x14269befc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4794;

    // 0x14269bf04: add r10, r13
    r10 = v5538;

    // 0x14269bf11: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2807;

    // 0x14269bf1f: mov r13b, byte ptr [rbp - 1]
    r13 = t135;

    // 0x14269bf2e: or r8, qword ptr [rbp - 0x50]
    r8 = v5589;

    // 0x14269bf32: mov r9, r8
    r9 = v5596;

    // 0x14269bf35: imul r9, rbx
    r9 = v5570;

    // 0x14269bf6e: add rax, rcx
    rax = v5615;

    // 0x14269bf71: sub rdx, rcx
    rdx = v5625;

    // 0x14269bf9a: add rax, rcx
    rax = v5647;

    // 0x14269bf9d: sub r14, rcx
    r14 = v5683;

    // 0x14269bfa4: add r14, rax
    r14 = v5695;

    // 0x14269bfb5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3504;

    // 0x14269bfd6: add r9, rcx
    r9 = v5729;

    // 0x14269bfeb: add rcx, rbx
    rcx = v5759;

    // 0x14269bfff: add rax, rdi
    rax = v5780;

    // 0x14269c006: add r9, rax
    r9 = v5796;

    // 0x14269c009: sub rdi, rax
    rdi = v5774;

    // 0x14269c010: add rdi, r9
    rdi = v5800;

    // 0x14269c013: mov rax, qword ptr [rbp - 0x88]
    rax = v4200;

    // 0x14269c01a: or rax, qword ptr [rbp - 0x90]
    rax = t136;

    // 0x14269c021: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5419;

    // 0x14269c025: mov r9, qword ptr [rbp - 0x28]
    r9 = v5445;

    // 0x14269c029: sub rsi, r9
    rsi = t137;

    // 0x14269c02c: mov edx, r13d
    rdx = t138;

    // 0x14269c032: or dl, bl
    rdx = t139;

    // 0x14269c034: or rax, qword ptr [rbp - 0x98]
    rax = t140;

    // 0x14269c03b: mov r13, qword ptr [rbp - 0x20]
    r13 = v4963;

    // 0x14269c03f: mov r12, qword ptr [rbp - 0x40]
    r12 = v2805;

    // 0x14269c05c: setne al
    rax = t141;

    // 0x14269c071: imul r10, r8
    r10 = v5922;

    // 0x14269c087: or al, bl
    rax = t142;

    // 0x14269c089: and al, dl
    rax = t143;

    // 0x14269c08b: sub r10, rcx
    r10 = v5930;

    // 0x14269c09b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4640;

    // 0x14269c0a3: or dl, al
    rdx = t144;

    // 0x14269c0a5: movzx eax, dl
    rax = t145;

    // 0x14269c0a8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4794;

    // 0x14269c0ac: or rax, rdx
    rax = v5995;

    // 0x14269c0af: imul rax, rsi
    rax = t146;

    // 0x14269c0b3: add rax, r9
    rax = t147;

    // 0x14269c0be: mov al, byte ptr [rbp - 1]
    rax = t148;

    // 0x14269c0c1: or al, byte ptr [rbp - 4]
    rax = t149;

    // 0x14269c0ca: or rax, rdx
    rax = v6040;

    // 0x14269c0cd: mov r9, rdx
    r9 = v5997;

    // 0x14269c0d0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5186;

    // 0x14269c0d4: sub rdx, r11
    rdx = t150;

    // 0x14269c0d7: imul rdx, rax
    rdx = v6058;

    // 0x14269c0db: add rdx, r11
    rdx = t151;

    // 0x14269c0e6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3910;

    // 0x14269c0ed: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5432;

    // 0x14269c0f1: sub rsi, rdx
    rsi = t152;

    // 0x14269c0f4: imul rsi, rax
    rsi = v6093;

    // 0x14269c0f8: add rsi, rdx
    rsi = t153;

    // 0x14269c10d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4888;

    // 0x14269c119: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3838;

    // 0x14269c120: sub rdx, rax
    rdx = v6140;

    // 0x14269c128: sub r15, rax
    r15 = v4830;

    // 0x14269c12b: sub r15, rdx
    r15 = v6154;

    // 0x14269c138: add r15, r11
    r15 = t154;

    // 0x14269c13b: add rax, rsi
    rax = v6126;

    // 0x14269c13e: add rax, rdx
    rax = v6180;

    // 0x14269c152: add rdx, r15
    rdx = v6198;

    // 0x14269c17d: imul r8, rax
    r8 = v6250;

    // 0x14269c181: sub r10, rdi
    r10 = v5962;

    // 0x14269c192: add r8, rcx
    r8 = v6276;

    // 0x14269c195: add r8, rdi
    r8 = v6284;

    // 0x14269c198: add r8, r10
    r8 = v6292;

    // 0x14269c1b2: pop rbp
    rbp = v2057;

    // 0x140bead3a: mov rbp, rsp
    rbp = v6339;

    // 0x140bead44: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v5715;

    // 0x140bead4c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6210;

    // 0x140bead77: mov rax, r8
    rax = v6369;

    // 0x140bead81: mov rcx, r8
    rcx = v6369;

    // 0x140bead84: mov r9, r8
    r9 = v6369;

    // 0x140beadd9: mov rdx, r8
    rdx = v6466;

    // 0x140beae04: mov rdx, r8
    rdx = v6466;

    // 0x140beae2f: mov rdx, r8
    rdx = v6466;

    // 0x140beae5a: mov rdx, r8
    rdx = v6466;

    // 0x140beae84: mov rdx, r8
    rdx = v6466;

    // 0x140beaeb6: mov rdx, r8
    rdx = v6466;

    // 0x140beaed8: mov r10, r8
    r10 = v6466;

    // 0x140beaede: mov rax, r10
    rax = v6960;

    // 0x140beaf0f: mov rdi, rsi
    rdi = v6363;

    // 0x140beaf16: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140beaf25: sub rdx, rcx
    rdx = t155;

    // 0x140beaf28: add rcx, rax
    rcx = v6951;

    // 0x140beaf2b: sub rdx, rax
    rdx = v7038;

    // 0x140beaf32: mov r15, r9
    r15 = v7023;

    // 0x140beaf39: add rcx, rdx
    rcx = v7046;

    // 0x140beaf6e: sub r10, rax
    r10 = v6960;

    // 0x140beaf71: sub r10, rdx
    r10 = v7147;

    // 0x140beaf81: mov rcx, rbx
    rcx = v6361;

    // 0x140beafb2: add r8, rdx
    r8 = v6466;

    // 0x140beafbc: sub rax, rdx
    rax = v7220;

    // 0x140beafcc: mov rsi, rcx
    rsi = v7261;

    // 0x140beafcf: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5820;

    // 0x140beafde: mov rax, rdx
    rax = v7271;

    // 0x140beb003: add rdx, rcx
    rdx = v7295;

    // 0x140beb05c: mov rax, rdx
    rax = v7307;

    // 0x140beb069: mov rbx, rdx
    rbx = v7307;

    // 0x140beb09f: mov r13, rdx
    r13 = v7307;

    // 0x140beb0fc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5870;

    // 0x140beb103: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x140beb114: mov rax, rcx
    rax = v7690;

    // 0x140beb134: mov r8, rax
    r8 = v7753;

    // 0x140beb13b: mov r13, qword ptr [rdx + 0x30]
    r13 = v2050;

    // 0x140beb13f: mov r9, rdx
    r9 = v7708;

    // 0x140beb14c: mov rdi, r13
    rdi = v7767;

    // 0x140beb14f: xor rdi, rax
    rdi = t156;

    // 0x140beb152: imul rdi, rax
    rdi = t157;

    // 0x140beb156: mov rcx, rdi
    rcx = v7782;

    // 0x140beb159: shr rcx, 0x3c
    rcx = t158;

    // 0x140beb15d: mov rdx, rdi
    rdx = v7782;

    // 0x140beb160: shr rdx, 0x20
    rdx = t159;

    // 0x140beb164: shr rdx, cl
    rdx = t160;

    // 0x140beb167: add r8, rsi
    r8 = v7761;

    // 0x140beb171: xor rdx, rdi
    rdx = t161;

    // 0x140beb174: imul rdx, rax
    rdx = t162;

    // 0x140beb182: mov rdi, r13
    rdi = v7767;

    // 0x140beb185: xor rdi, rsi
    rdi = t163;

    // 0x140beb188: imul rdi, rsi
    rdi = t164;

    // 0x140beb18c: mov rcx, rdi
    rcx = v7852;

    // 0x140beb18f: shr rcx, 0x3c
    rcx = t165;

    // 0x140beb193: mov rax, rdi
    rax = v7852;

    // 0x140beb196: shr rax, 0x20
    rax = t166;

    // 0x140beb19a: shr rax, cl
    rax = t167;

    // 0x140beb19d: xor rax, rdi
    rax = t168;

    // 0x140beb1a0: imul rax, rsi
    rax = t169;

    // 0x140beb1a4: xor rdx, rax
    rdx = t170;

    // 0x140beb1b1: add rbx, rdx
    rbx = t171;

    // 0x140beb1be: mov rdi, r13
    rdi = v7767;

    // 0x140beb1c1: xor rdi, rsi
    rdi = t172;

    // 0x140beb1c4: imul rdi, rsi
    rdi = t173;

    // 0x140beb1c8: mov rcx, rdi
    rcx = v7920;

    // 0x140beb1cb: shr rcx, 0x3c
    rcx = t174;

    // 0x140beb1cf: mov rdx, rdi
    rdx = v7920;

    // 0x140beb1d2: shr rdx, 0x20
    rdx = t175;

    // 0x140beb1d6: shr rdx, cl
    rdx = t176;

    // 0x140beb1d9: xor rdx, rdi
    rdx = t177;

    // 0x140beb1dc: imul rdx, rsi
    rdx = t178;

    // 0x140beb1e0: xor rdx, rax
    rdx = t179;

    // 0x140beb1ed: mov rdi, r13
    rdi = v7767;

    // 0x140beb1f0: xor rdi, rsi
    rdi = t180;

    // 0x140beb1f3: imul rdi, rsi
    rdi = t181;

    // 0x140beb1f7: mov rcx, rdi
    rcx = v7978;

    // 0x140beb1fa: shr rcx, 0x3c
    rcx = t182;

    // 0x140beb1fe: mov r8, rdi
    r8 = v7978;

    // 0x140beb201: shr r8, 0x20
    r8 = t183;

    // 0x140beb205: shr r8, cl
    r8 = t184;

    // 0x140beb212: xor rcx, rdx
    rcx = t185;

    // 0x140beb215: xor r8, rdi
    r8 = t186;

    // 0x140beb218: imul r8, rsi
    r8 = t187;

    // 0x140beb21c: xor r8, rax
    r8 = t188;

    // 0x140beb229: xor rsi, r8
    rsi = t189;

    // 0x140beb22e: or rsi, rcx
    rsi = t190;

    // 0x140beb231: sete dl
    rdx = t191;

    // 0x140beb23e: xor r13, rsi
    r13 = t192;

    // 0x140beb241: imul r13, rsi
    r13 = t193;

    // 0x140beb245: mov rcx, r13
    rcx = v8068;

    // 0x140beb248: shr rcx, 0x3c
    rcx = t194;

    // 0x140beb24c: mov rdi, r13
    rdi = v8068;

    // 0x140beb24f: shr rdi, 0x20
    rdi = t195;

    // 0x140beb253: shr rdi, cl
    rdi = t196;

    // 0x140beb256: mov r8, qword ptr [r9]
    r8 = v5868;

    // 0x140beb260: mov r15, qword ptr [r9 + 8]
    r15 = v5560;

    // 0x140beb26c: mov r8, qword ptr [r9 + 0x50]
    r8 = v2054;

    // 0x140beb277: mov r8, qword ptr [r9 + 0x100]
    r8 = v6010;

    // 0x140beb285: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x140beb293: mov r8, qword ptr [r9 + 0x158]
    r8 = v6070;

    // 0x140beb2a1: mov r8, qword ptr [r9 + 0x170]
    r8 = v6105;

    // 0x140beb2af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6479;

    // 0x140beb2b3: mov r8, qword ptr [rbp - 0x80]
    r8 = v6508;

    // 0x140beb2bb: xor rdi, r13
    rdi = t197;

    // 0x140beb2be: imul rdi, rsi
    rdi = t198;

    // 0x140beb2c2: xor rdi, rax
    rdi = t199;

    // 0x140beb2d5: sete r8b
    r8 = t200;

    // 0x140beb2e3: mov rdi, r15
    rdi = v8110;

    // 0x140beb2e6: xor rdi, rsi
    rdi = t201;

    // 0x140beb2e9: imul rdi, rsi
    rdi = t202;

    // 0x140beb2ed: mov rcx, rdi
    rcx = v8253;

    // 0x140beb2f0: shr rcx, 0x3c
    rcx = t203;

    // 0x140beb2f4: mov rax, rdi
    rax = v8253;

    // 0x140beb2f7: shr rax, 0x20
    rax = t204;

    // 0x140beb2fb: shr rax, cl
    rax = t205;

    // 0x140beb2fe: and r8d, edx
    r8 = t206;

    // 0x140beb301: imul r8, rbx
    r8 = t207;

    // 0x140beb305: mov rbx, r8
    rbx = v8290;

    // 0x140beb308: xor rax, rdi
    rax = t208;

    // 0x140beb30b: imul rax, rsi
    rax = t209;

    // 0x140beb319: mov rdi, r15
    rdi = v8110;

    // 0x140beb31c: xor rdi, rdx
    rdi = t210;

    // 0x140beb31f: imul rdi, rdx
    rdi = t211;

    // 0x140beb323: mov rcx, rdi
    rcx = v8318;

    // 0x140beb326: shr rcx, 0x3c
    rcx = t212;

    // 0x140beb32a: mov rsi, rdi
    rsi = v8318;

    // 0x140beb32d: shr rsi, 0x20
    rsi = t213;

    // 0x140beb331: shr rsi, cl
    rsi = t214;

    // 0x140beb334: xor rsi, rdi
    rsi = t215;

    // 0x140beb337: imul rsi, rdx
    rsi = t216;

    // 0x140beb33b: xor rax, rsi
    rax = t217;

    // 0x140beb348: mov rdi, r15
    rdi = v8110;

    // 0x140beb34b: xor rdi, rdx
    rdi = t218;

    // 0x140beb34e: imul rdi, rdx
    rdi = t219;

    // 0x140beb352: mov rcx, rdi
    rcx = v8376;

    // 0x140beb355: shr rcx, 0x3c
    rcx = t220;

    // 0x140beb359: mov r8, rdi
    r8 = v8376;

    // 0x140beb35c: shr r8, 0x20
    r8 = t221;

    // 0x140beb360: shr r8, cl
    r8 = t222;

    // 0x140beb36d: xor rcx, rax
    rcx = t223;

    // 0x140beb370: xor r8, rdi
    r8 = t224;

    // 0x140beb373: imul r8, rdx
    r8 = t225;

    // 0x140beb377: xor r8, rsi
    r8 = t226;

    // 0x140beb384: xor rax, r8
    rax = t227;

    // 0x140beb387: or rax, rcx
    rax = t228;

    // 0x140beb394: mov rdi, r15
    rdi = v8110;

    // 0x140beb397: xor rdi, rdx
    rdi = t229;

    // 0x140beb39a: imul rdi, rdx
    rdi = t230;

    // 0x140beb39e: mov rcx, rdi
    rcx = v8459;

    // 0x140beb3a1: shr rcx, 0x3c
    rcx = t231;

    // 0x140beb3a5: mov r8, rdi
    r8 = v8459;

    // 0x140beb3a8: shr r8, 0x20
    r8 = t232;

    // 0x140beb3ac: shr r8, cl
    r8 = t233;

    // 0x140beb3af: xor r8, rdi
    r8 = t234;

    // 0x140beb3b2: imul r8, rdx
    r8 = t235;

    // 0x140beb3b6: xor r8, rsi
    r8 = t236;

    // 0x140beb3c3: xor rcx, r8
    rcx = t237;

    // 0x140beb3c6: mov r12, qword ptr [rbp - 0x88]
    r12 = v7021;

    // 0x140beb3e5: sub r11, rbx
    r11 = t238;

    // 0x140beb3ec: or rcx, rax
    rcx = t239;

    // 0x140beb3ef: mov rax, qword ptr [rbp - 0x48]
    rax = v6557;

    // 0x140beb3f3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6585;

    // 0x140beb402: mov rax, qword ptr [rbp - 0x38]
    rax = v6634;

    // 0x140beb406: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6662;

    // 0x140beb415: mov rax, qword ptr [rbp - 0x20]
    rax = v6711;

    // 0x140beb419: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6739;

    // 0x140beb428: mov rax, qword ptr [rbp - 0x78]
    rax = v6788;

    // 0x140beb42c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6816;

    // 0x140beb438: mov rax, qword ptr [rbp - 0x60]
    rax = v6876;

    // 0x140beb43c: mov rcx, qword ptr [rbp - 8]
    rcx = v6904;

    // 0x140beb448: mov rax, qword ptr [rbp - 0x50]
    rax = v7079;

    // 0x140beb456: sete r13b
    r13 = t240;

    // 0x140beb467: mov rdx, r15
    rdx = v8110;

    // 0x140beb46a: xor rdx, rax
    rdx = t241;

    // 0x140beb46d: imul rdx, rax
    rdx = t242;

    // 0x140beb471: mov rcx, rdx
    rcx = v8680;

    // 0x140beb474: shr rcx, 0x3c
    rcx = t243;

    // 0x140beb478: mov r8, rdx
    r8 = v8680;

    // 0x140beb47b: shr r8, 0x20
    r8 = t244;

    // 0x140beb47f: shr r8, cl
    r8 = t245;

    // 0x140beb482: xor r8, rdx
    r8 = t246;

    // 0x140beb485: imul r8, rax
    r8 = t247;

    // 0x140beb489: xor r8, rsi
    r8 = t248;

    // 0x140beb490: add r11, rbx
    r11 = v8294;

    // 0x140beb493: mov rax, r8
    rax = v8720;

    // 0x140beb496: sub rax, r11
    rax = t249;

    // 0x140beb4a3: add r14, rax
    r14 = t250;

    // 0x140beb4b0: mov rsi, r10
    rsi = v8656;

    // 0x140beb4b3: xor rsi, rdx
    rsi = v8766;

    // 0x140beb4ba: mov rcx, rsi
    rcx = v8777;

    // 0x140beb4c1: mov rax, rsi
    rax = v8777;

    // 0x140beb4d3: add r14, r11
    r14 = v8738;

    // 0x140beb4e7: mov rdi, r10
    rdi = v8656;

    // 0x140beb4ea: xor rdi, rsi
    rdi = v8840;

    // 0x140beb4f1: mov rcx, rdi
    rcx = v8851;

    // 0x140beb4f8: mov rdx, rdi
    rdx = v8851;

    // 0x140beb516: mov rdi, r10
    rdi = v8656;

    // 0x140beb519: xor rdi, rsi
    rdi = v8898;

    // 0x140beb520: mov rcx, rdi
    rcx = v8909;

    // 0x140beb527: mov r8, rdi
    r8 = v8909;

    // 0x140beb52e: shr r8, cl
    r8 = v8924;

    // 0x140beb558: mov r11, qword ptr [rbp - 0x28]
    r11 = v7023;

    // 0x140beb55f: mov rdi, r14
    rdi = v8821;

    // 0x140beb562: neg rdi
    rdi = t251;

    // 0x140beb56f: sub rsi, r14
    rsi = t252;

    // 0x140beb58e: mov r9, r10
    r9 = v8656;

    // 0x140beb591: mov rbx, r10
    rbx = v8656;

    // 0x140beb598: xor r9, r8
    r9 = v9031;

    // 0x140beb59f: mov rcx, r9
    rcx = v9055;

    // 0x140beb5a6: mov r10, r9
    r10 = v9055;

    // 0x140beb5d1: mov r10, r8
    r10 = v9126;

    // 0x140beb5de: mov r9, rbx
    r9 = v9035;

    // 0x140beb5e1: xor r9, r8
    r9 = v9130;

    // 0x140beb5e8: mov rcx, r9
    rcx = v9141;

    // 0x140beb5ef: mov r11, r9
    r11 = v9141;

    // 0x140beb611: mov rcx, rdi
    rcx = v8987;

    // 0x140beb614: sub rcx, rsi
    rcx = v9219;

    // 0x140beb621: add rax, rcx
    rax = t253;

    // 0x140beb624: add rax, r11
    rax = t254;

    // 0x140beb62b: sub rdi, rsi
    rdi = v8987;

    // 0x140beb62e: sub rdi, rax
    rdi = v9251;

    // 0x140beb63b: add r8, rdi
    r8 = t255;

    // 0x140beb648: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8125;

    // 0x140beb64f: mov r9, rbx
    r9 = v9279;

    // 0x140beb652: xor r9, rdi
    r9 = t256;

    // 0x140beb655: imul r9, rdi
    r9 = t257;

    // 0x140beb659: mov rcx, r9
    rcx = v9290;

    // 0x140beb65c: shr rcx, 0x3c
    rcx = t258;

    // 0x140beb660: mov rdx, r9
    rdx = v9290;

    // 0x140beb663: shr rdx, 0x20
    rdx = t259;

    // 0x140beb667: shr rdx, cl
    rdx = t260;

    // 0x140beb66a: xor rdx, r9
    rdx = t261;

    // 0x140beb677: mov r11, rbx
    r11 = v9279;

    // 0x140beb67a: xor r11, r10
    r11 = t262;

    // 0x140beb67d: imul r11, r10
    r11 = t263;

    // 0x140beb681: mov rcx, r11
    rcx = v9337;

    // 0x140beb684: shr rcx, 0x3c
    rcx = t264;

    // 0x140beb688: mov r9, r11
    r9 = v9337;

    // 0x140beb68b: shr r9, 0x20
    r9 = t265;

    // 0x140beb68f: shr r9, cl
    r9 = t266;

    // 0x140beb692: imul rdx, rdi
    rdx = t267;

    // 0x140beb696: xor r9, r11
    r9 = t268;

    // 0x140beb699: imul r9, r10
    r9 = t269;

    // 0x140beb69d: xor rdx, r9
    rdx = t270;

    // 0x140beb6aa: mov r10, rbx
    r10 = v9279;

    // 0x140beb6ad: xor r10, rdi
    r10 = t271;

    // 0x140beb6b0: imul r10, rdi
    r10 = t272;

    // 0x140beb6b4: mov rcx, r10
    rcx = v9399;

    // 0x140beb6b7: shr rcx, 0x3c
    rcx = t273;

    // 0x140beb6bb: mov r11, r10
    r11 = v9399;

    // 0x140beb6be: shr r11, 0x20
    r11 = t274;

    // 0x140beb6c2: shr r11, cl
    r11 = t275;

    // 0x140beb6cf: xor rcx, rdx
    rcx = t276;

    // 0x140beb6d2: xor r11, r10
    r11 = t277;

    // 0x140beb6d5: imul r11, rdi
    r11 = t278;

    // 0x140beb6d9: xor r11, r9
    r11 = t279;

    // 0x140beb6e6: xor rdx, r11
    rdx = t280;

    // 0x140beb6e9: or rdx, rcx
    rdx = t281;

    // 0x140beb6f6: mov r10, rbx
    r10 = v9279;

    // 0x140beb6f9: xor r10, rdi
    r10 = t282;

    // 0x140beb6fc: imul r10, rdi
    r10 = t283;

    // 0x140beb700: mov rcx, r10
    rcx = v9482;

    // 0x140beb703: shr rcx, 0x3c
    rcx = t284;

    // 0x140beb707: mov r11, r10
    r11 = v9482;

    // 0x140beb70a: shr r11, 0x20
    r11 = t285;

    // 0x140beb70e: shr r11, cl
    r11 = t286;

    // 0x140beb711: xor r11, r10
    r11 = t287;

    // 0x140beb714: imul r11, rdi
    r11 = t288;

    // 0x140beb718: xor r11, r9
    r11 = t289;

    // 0x140beb725: xor rcx, r11
    rcx = t290;

    // 0x140beb728: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7145;

    // 0x140beb744: or rcx, rdx
    rcx = t291;

    // 0x140beb747: sete r12b
    r12 = t292;

    // 0x140beb755: mov rdi, rbx
    rdi = v9279;

    // 0x140beb758: xor rdi, rdx
    rdi = t293;

    // 0x140beb75b: imul rdi, rdx
    rdi = t294;

    // 0x140beb75f: mov rcx, rdi
    rcx = v9593;

    // 0x140beb762: shr rcx, 0x3c
    rcx = t295;

    // 0x140beb766: mov rbx, rdi
    rbx = v9593;

    // 0x140beb769: shr rbx, 0x20
    rbx = t296;

    // 0x140beb76d: shr rbx, cl
    rbx = t297;

    // 0x140beb773: xor rbx, rdi
    rbx = t298;

    // 0x140beb776: imul rbx, rdx
    rbx = t299;

    // 0x140beb77a: xor rbx, r9
    rbx = t300;

    // 0x140beb781: mov rcx, rbx
    rcx = v9640;

    // 0x140beb784: sub rcx, r14
    rcx = t301;

    // 0x140beb787: sub rcx, rsi
    rcx = v9660;

    // 0x140beb78a: sub rcx, r8
    rcx = v9668;

    // 0x140beb78d: sub rcx, rax
    rcx = v9676;

    // 0x140beb79a: add rdx, rcx
    rdx = t302;

    // 0x140beb79d: add r14, qword ptr [rbp - 0xb8]
    r14 = t303;

    // 0x140beb7a4: add r14, rsi
    r14 = v9702;

    // 0x140beb7a7: add r14, rax
    r14 = v9710;

    // 0x140beb7aa: add r14, r8
    r14 = v9718;

    // 0x140beb7bb: add r14, rax
    r14 = t304;

    // 0x140beb7be: add r14, rdx
    r14 = v9740;

    // 0x140beb7d3: imul rdx, r15
    rdx = t305;

    // 0x140beb7d7: or r13, qword ptr [rbp - 0x10]
    r13 = v8519;

    // 0x140beb7db: mov r14, r13
    r14 = v9775;

    // 0x140beb7de: mov r11, r13
    r11 = v9775;

    // 0x140beb7ef: mov rax, r14
    rax = v9786;

    // 0x140beb7f6: add rax, rdx
    rax = v9771;

    // 0x140beb7f9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v8164;

    // 0x140beb800: mov esi, r13d
    rsi = t306;

    // 0x140beb803: and esi, 0x38dd7f13
    rsi = t307;

    // 0x140beb809: add esi, esi
    rsi = t308;

    // 0x140beb815: lea rdx, [rdi + r13]
    rdx = t309;

    // 0x140beb819: mov r9, rdx
    r9 = v9830;

    // 0x140beb81c: sub rdx, rsi
    rdx = t310;

    // 0x140beb823: imul r10, r15
    r10 = t311;

    // 0x140beb831: and r9, rbx
    r9 = t312;

    // 0x140beb834: mov rsi, r13
    rsi = v9806;

    // 0x140beb837: shr rsi, 0x22
    rsi = t313;

    // 0x140beb83b: shr r13, 0x21
    r13 = t314;

    // 0x140beb83f: and r13d, 0xcb3629d
    r13 = t315;

    // 0x140beb849: adc esi, 0
    rsi = t316;

    // 0x140beb84c: and rdx, rbx
    rdx = t317;

    // 0x140beb852: sbb esi, r13d
    rsi = t318;

    // 0x140beb855: add esi, 0x2659b14e
    rsi = t319;

    // 0x140beb85b: shl rsi, 0x22
    rsi = t320;

    // 0x140beb85f: or rsi, rdx
    rsi = t321;

    // 0x140beb866: add r10, r14
    r10 = v9844;

    // 0x140beb873: imul rdx, rsi
    rdx = t322;

    // 0x140beb877: add rsi, r10
    rsi = t323;

    // 0x140beb87a: add rdx, r10
    rdx = t324;

    // 0x140beb887: mov r9, qword ptr [rbp - 0x88]
    r9 = v7021;

    // 0x140beb898: add rdi, r10
    rdi = t325;

    // 0x140beb89b: mov r13, qword ptr [rbp - 0x30]
    r13 = v9005;

    // 0x140beb8a3: sub rdx, rsi
    rdx = v9971;

    // 0x140beb8a6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9172;

    // 0x140beb8ae: sub rdi, rsi
    rdi = v9998;

    // 0x140beb8b1: sub rdi, rdx
    rdi = v10026;

    // 0x140beb8be: add r8, rdi
    r8 = t326;

    // 0x140beb8c1: imul r15, rcx
    r15 = t327;

    // 0x140beb8c5: add rax, rsi
    rax = v9798;

    // 0x140beb8c8: sub r14, rsi
    r14 = v9945;

    // 0x140beb8cb: add r14, r15
    r14 = v10052;

    // 0x140beb8ce: add rax, rdx
    rax = v10056;

    // 0x140beb8d1: sub r14, rdx
    r14 = v10072;

    // 0x140beb8d4: mov r15, qword ptr [rbp - 0x20]
    r15 = v9549;

    // 0x140beb8dc: add rax, r8
    rax = v10080;

    // 0x140beb8df: sub r14, r8
    r14 = v10088;

    // 0x140beb8e2: mov r8, r12
    r8 = v9622;

    // 0x140beb8ed: add r14, rax
    r14 = v10102;

    // 0x140beb8f0: mov r12, qword ptr [rbp - 0x68]
    r12 = v8112;

    // 0x140beb8f4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8624;

    // 0x140beb8f8: sub r12, rdx
    r12 = v10143;

    // 0x140beb8fb: mov rax, r12
    rax = v10147;

    // 0x140beb8fe: mov r10, r11
    r10 = v9784;

    // 0x140beb90f: mov rsi, r9
    rsi = v9981;

    // 0x140beb915: sub rcx, rdx
    rcx = v10167;

    // 0x140beb918: mov r9, rdx
    r9 = v10145;

    // 0x140beb91b: sub rcx, rax
    rcx = v10174;

    // 0x140beb92f: sub r12, rax
    r12 = v10147;

    // 0x140beb936: add rcx, rdx
    rcx = v10212;

    // 0x140beb939: sub r12, rdx
    r12 = v10204;

    // 0x140beb93c: mov rdx, r8
    rdx = v10118;

    // 0x140beb93f: or rdx, r15
    rdx = v10096;

    // 0x140beb942: mov rdi, rbx
    rdi = v10020;

    // 0x140beb945: mov rax, rbx
    rax = v10020;

    // 0x140beb948: or rax, rdx
    rax = v10234;

    // 0x140beb94b: mov rbx, rdx
    rbx = v10234;

    // 0x140beb952: mov r8, rax
    r8 = v10245;

    // 0x140beb959: add r12, rcx
    r12 = v10216;

    // 0x140beb95c: mov r11, qword ptr [rbp - 0x90]
    r11 = v8125;

    // 0x140beb963: mov rdx, qword ptr [rbp - 8]
    rdx = v8641;

    // 0x140beb967: sub r11, rdx
    r11 = v10279;

    // 0x140beb96a: mov rax, r11
    rax = v10283;

    // 0x140beb971: mov r9, r10
    r9 = v10157;

    // 0x140beb985: sub rcx, rdx
    rcx = v10312;

    // 0x140beb988: mov rsi, rdx
    rsi = v10281;

    // 0x140beb98b: sub rcx, rax
    rcx = v10319;

    // 0x140beb99f: sub r11, rax
    r11 = v10283;

    // 0x140beb9a6: add rcx, rdx
    rcx = v10357;

    // 0x140beb9a9: sub r11, rdx
    r11 = v10349;

    // 0x140beb9b0: add r11, rcx
    r11 = v10361;

    // 0x140beb9b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v7025;

    // 0x140beb9ba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8607;

    // 0x140beb9c1: sub rax, rdx
    rax = v10389;

    // 0x140beb9c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v8519;

    // 0x140beb9c8: or r8, r13
    r8 = v10006;

    // 0x140beb9cb: or r8, qword ptr [rbp - 0x48]
    r8 = v8662;

    // 0x140beb9cf: or r8, rbx
    r8 = v10252;

    // 0x140beb9d6: or r8, rdi
    r8 = v10241;

    // 0x140beb9dd: mov r10, rdi
    r10 = v10241;

    // 0x140beb9e4: add rax, rdx
    rax = v10391;

    // 0x140beb9ee: or r9, r13
    r9 = v10006;

    // 0x140beb9f1: mov rcx, r9
    rcx = v10478;

    // 0x140beb9f4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6361;

    // 0x140beba09: mov rax, rcx
    rax = v10489;

    // 0x140beba10: add rax, qword ptr [rbp - 0x110]
    rax = v6399;

    // 0x140beba37: add rsi, rcx
    rsi = v10517;

    // 0x140beba3a: add rdi, rcx
    rdi = v10521;

    // 0x140beba3d: mov rcx, rdi
    rcx = v10533;

    // 0x140beba44: add rax, rsi
    rax = v10501;

    // 0x140beba47: sub rcx, rsi
    rcx = v10541;

    // 0x140beba4e: add rcx, rax
    rcx = v10547;

    // 0x140beba66: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7271;

    // 0x140beba7f: mov rdx, r9
    rdx = v10596;

    // 0x140beba86: add rdx, rcx
    rdx = v10592;

    // 0x140beba9b: add rax, r9
    rax = v10616;

    // 0x140bebaa2: add rdx, rax
    rdx = v10634;

    // 0x140bebaa5: sub r9, rax
    r9 = v10616;

    // 0x140bebab0: add rax, qword ptr [rbp - 0xe8]
    rax = v7690;

    // 0x140bebab7: add rax, r9
    rax = v10660;

    // 0x140bebabe: add rdi, r9
    rdi = v10646;

    // 0x140bebac5: add rdx, rax
    rdx = v10688;

    // 0x140bebac8: sub rdi, rax
    rdi = v10680;

    // 0x140bebad0: add rdi, rdx
    rdi = v10692;

    // 0x140bebad3: mov r13, qword ptr [rbp - 0x40]
    r13 = v8656;

    // 0x140bebae1: mov rcx, r13
    rcx = v10720;

    // 0x140bebae4: sub rcx, rax
    rcx = v10739;

    // 0x140bebae7: mov r8, r13
    r8 = v10720;

    // 0x140bebaea: mov rdx, r13
    rdx = v10720;

    // 0x140bebb0e: add r10, rcx
    r10 = v10766;

    // 0x140bebb14: mov rbx, r10
    rbx = v10776;

    // 0x140bebb1b: mov r9, rdx
    r9 = v10751;

    // 0x140bebb22: mov rsi, rdx
    rsi = v10751;

    // 0x140bebb2f: add rdx, r13
    rdx = v10764;

    // 0x140bebb3d: add rcx, r13
    rcx = v10764;

    // 0x140bebb43: mov r13, r15
    r13 = v10753;

    // 0x140bebb50: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7232;

    // 0x140bebb57: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7319;

    // 0x140bebb5e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7811;

    // 0x140bebb79: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5870;

    // 0x140bebb80: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9748;

    // 0x140bebb93: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10459;

    // 0x140bebba1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10567;

    // 0x140bebbc4: mov rcx, rax
    rcx = v11022;

    // 0x140bebbf7: or rcx, rsi
    rcx = v11084;

    // 0x140bebc04: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7021;

    // 0x140bebc25: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6991;

    // 0x140bebc2c: or rdi, rsi
    rdi = v11165;

    // 0x140bebc2f: or rdi, qword ptr [rbp - 0x58]
    rdi = v11167;

    // 0x140bebc33: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9172;

    // 0x140bebc37: or rdi, rdx
    rdi = v11174;

    // 0x140bebc3a: mov r8, qword ptr [rbp - 0x100]
    r8 = v8138;

    // 0x140bebc41: sub r8, rcx
    r8 = t328;

    // 0x140bebc44: imul r8, rdi
    r8 = v11192;

    // 0x140bebc48: add r8, rcx
    r8 = t329;

    // 0x140bebc52: mov r13, qword ptr [rbp - 0x40]
    r13 = v8656;

    // 0x140bebc56: sub rax, r13
    rax = v11136;

    // 0x140bebc66: mov r11, qword ptr [rbp - 0x108]
    r11 = v8151;

    // 0x140bebc6d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8573;

    // 0x140bebc74: sub r11, rdi
    r11 = v11243;

    // 0x140bebc77: mov rax, qword ptr [rbp - 0x50]
    rax = v10157;

    // 0x140bebca6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7271;

    // 0x140bebcad: sub r9, rdi
    r9 = v11285;

    // 0x140bebcb0: add rdi, rax
    rdi = v11281;

    // 0x140bebcb3: sub r9, rax
    r9 = v11287;

    // 0x140bebcb6: sub r11, rax
    r11 = v11247;

    // 0x140bebcb9: mov rax, r11
    rax = v11311;

    // 0x140bebcbc: mov r12, qword ptr [rbp - 0x30]
    r12 = v9005;

    // 0x140bebcc4: add rdi, r9
    rdi = v11323;

    // 0x140bebcc7: sub rax, r9
    rax = v11319;

    // 0x140bebccf: add rax, rdi
    rax = v11327;

    // 0x140bebcd9: mov rax, qword ptr [rbp - 0xa8]
    rax = v8164;

    // 0x140bebce0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8590;

    // 0x140bebce7: sub rax, rdi
    rax = v11366;

    // 0x140bebcef: add rax, rdi
    rax = v11368;

    // 0x140bebcf9: mov rax, qword ptr [rbp - 0x138]
    rax = v7115;

    // 0x140bebd00: or rax, rsi
    rax = v11401;

    // 0x140bebd03: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8125;

    // 0x140bebd0a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8177;

    // 0x140bebd11: sub rdi, rsi
    rdi = t330;

    // 0x140bebd14: mov r14, qword ptr [rbp - 0x28]
    r14 = v9622;

    // 0x140bebd18: or rax, r14
    rax = v11403;

    // 0x140bebd1b: imul rax, rdi
    rax = v11414;

    // 0x140bebd1f: add rax, rsi
    rax = t331;

    // 0x140bebd29: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8097;

    // 0x140bebd30: mov rax, r11
    rax = v11454;

    // 0x140bebd33: sub rax, r13
    rax = v11456;

    // 0x140bebd3a: sub rax, r8
    rax = v11458;

    // 0x140bebd4e: add rax, qword ptr [rbp - 0x60]
    rax = t332;

    // 0x140bebd56: mov r13, rdx
    r13 = v11181;

    // 0x140bebd59: add rsi, rdi
    rsi = v11502;

    // 0x140bebd5c: sub rax, rdi
    rax = v11494;

    // 0x140bebd69: add rdi, rax
    rdi = t333;

    // 0x140bebd70: add rdi, rsi
    rdi = v11508;

    // 0x140bebd7a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7710;

    // 0x140bebd81: mov rsi, r11
    rsi = v11454;

    // 0x140bebda9: add rsi, qword ptr [rbp - 0x78]
    rsi = t334;

    // 0x140bebdad: sub rsi, rdi
    rsi = v11601;

    // 0x140bebdba: add r8, rsi
    r8 = t335;

    // 0x140bebdc2: add rdi, r10
    rdi = v11145;

    // 0x140bebdd2: add rdx, r8
    rdx = v11641;

    // 0x140bebddc: add rax, qword ptr [rbp - 0x80]
    rax = t336;

    // 0x140bebdf1: mov rdi, rbx
    rdi = v11277;

    // 0x140bebdf4: add rax, rbx
    rax = v11687;

    // 0x140bebdfb: sub rdi, rax
    rdi = v11689;

    // 0x140bebe08: add rdx, rdi
    rdx = v11711;

    // 0x140bebe16: sub rdi, rdx
    rdi = v11703;

    // 0x140bebe23: add rsi, rdi
    rsi = v11741;

    // 0x140bebe2b: sub rdi, rsi
    rdi = v11733;

    // 0x140bebe2e: mov r8, rdi
    r8 = v11755;

    // 0x140bebe3b: add rdi, r8
    rdi = v11765;

    // 0x140bebe42: add rcx, r9
    rcx = v11557;

    // 0x140bebe45: add rcx, rax
    rcx = v11779;

    // 0x140bebe48: add rcx, rdx
    rcx = v11787;

    // 0x140bebe4b: add rcx, rsi
    rcx = v11795;

    // 0x140bebe4e: add rcx, rdi
    rcx = v11803;

    // 0x140bebe5e: add rax, qword ptr [rbp - 0x38]
    rax = t337;

    // 0x140bebe62: mov r12, r15
    r12 = v10917;

    // 0x140bebe6c: pop rbp
    rbp = v6334;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11649;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11668;

    // 0x14038d65a: mov rsp, r12
    rsp = v11837;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t338;
    zmm0 = t339;
    zmm0 = t340;
    zmm0 = t341;
    zmm0 = t342;
    zmm0 = t343;
    zmm0 = t344;

    // 0x14038d691: mov r12, rsp
    r12 = v12656;

    // 0x14137d497: mov rax, qword ptr [r12]
    rax = v10919;

    // 0x14137d4a5: add rcx, rax
    rcx = t345;

    // 0x14137d4b6: add rdx, rax
    rdx = t346;

    // 0x14137d4c1: add rcx, qword ptr [r12 + 0xc0]
    rcx = t347;

    // 0x14137d4d3: add rax, rcx
    rax = t348;

    // 0x14269b654: mov rbp, rsp
    rbp = v12748;

    // 0x14269b65e: mov r13, r12
    r13 = v12665;

    // 0x14269b678: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v12709;

    // 0x14269b6a0: seta cl
    rcx = t349;

    // 0x14269b6a3: mov r11, rcx
    r11 = v12820;

    // 0x14269b6b4: xor rax, r15
    rax = t350;

    // 0x14269b6d9: add rdx, rax
    rdx = t351;

    // 0x14269b6dc: add rdx, rcx
    rdx = t352;

    // 0x14269b6df: mov r10, rdx
    r10 = v12870;

    // 0x14269b6ec: xor rdx, r15
    rdx = t353;

    // 0x14269b6f9: mov rdi, rbx
    rdi = v12785;

    // 0x14269b6fc: xor rdi, rsi
    rdi = v12889;

    // 0x14269b703: mov rcx, rdi
    rcx = v12900;

    // 0x14269b70a: mov rax, rdi
    rax = v12900;

    // 0x14269b730: add rcx, rdx
    rcx = t354;

    // 0x14269b74b: mov rsi, rbx
    rsi = v12785;

    // 0x14269b74e: xor rsi, rdx
    rsi = v12982;

    // 0x14269b755: mov rcx, rsi
    rcx = v12993;

    // 0x14269b75c: mov rdi, rsi
    rdi = v12993;

    // 0x14269b763: shr rdi, cl
    rdi = v13008;

    // 0x14269b77a: mov r9, rbx
    r9 = v12785;

    // 0x14269b77d: xor r9, r8
    r9 = v13040;

    // 0x14269b784: mov rcx, r9
    rcx = v13051;

    // 0x14269b78b: mov rsi, r9
    rsi = v13051;

    // 0x14269b7b6: mov r8, rbx
    r8 = v12785;

    // 0x14269b7b9: xor r8, rdi
    r8 = v13108;

    // 0x14269b7c0: mov rcx, r8
    rcx = v13119;

    // 0x14269b7c7: mov r9, r8
    r9 = v13119;

    // 0x14269b7f5: imul r10, r11
    r10 = t355;

    // 0x14269b813: mov r8, rbx
    r8 = v12785;

    // 0x14269b816: xor r8, rdi
    r8 = v13215;

    // 0x14269b81d: mov rcx, r8
    rcx = v13226;

    // 0x14269b824: mov r9, r8
    r9 = v13226;

    // 0x14269b873: seta al
    rax = t356;

    // 0x14269b880: mov rdi, rbx
    rdi = v12785;

    // 0x14269b883: xor rdi, rsi
    rdi = v13336;

    // 0x14269b88a: mov rcx, rdi
    rcx = v13347;

    // 0x14269b891: mov rdx, rdi
    rdx = v13347;

    // 0x14269b8a5: mov r9, rbx
    r9 = v12785;

    // 0x14269b8a8: xor r9, r8
    r9 = v13376;

    // 0x14269b8af: mov rcx, r9
    rcx = v13387;

    // 0x14269b8b6: mov r10, r9
    r10 = v13387;

    // 0x14269b8de: mov r10, rcx
    r10 = v13447;

    // 0x14269b8ef: mov r9, rbx
    r9 = v12785;

    // 0x14269b8f2: mov rdi, rbx
    rdi = v12785;

    // 0x14269b8f5: xor rdi, rsi
    rdi = v13467;

    // 0x14269b8fc: mov rcx, rdi
    rcx = v13480;

    // 0x14269b903: mov r8, rdi
    r8 = v13480;

    // 0x14269b924: mov r8, rcx
    r8 = v13529;

    // 0x14269b92b: mov ecx, r15d
    rcx = t357;

    // 0x14269b92e: and ecx, eax
    rcx = t358;

    // 0x14269b930: movzx ecx, cl
    rcx = t359;

    // 0x14269b941: sub rsi, r12
    rsi = v13575;

    // 0x14269b94c: imul rsi, rcx
    rsi = t360;

    // 0x14269b950: mov rcx, r10
    rcx = v13454;

    // 0x14269b963: mov r8, r9
    r8 = v13469;

    // 0x14269b966: mov r11, r9
    r11 = v13469;

    // 0x14269b970: xor r8, rdi
    r8 = v13610;

    // 0x14269b977: mov rcx, r8
    rcx = v13634;

    // 0x14269b97e: mov r9, r8
    r9 = v13634;

    // 0x14269b9aa: mov r10, rcx
    r10 = v13715;

    // 0x14269b9b7: mov r8, r11
    r8 = v13614;

    // 0x14269b9ba: xor r8, rdi
    r8 = v13719;

    // 0x14269b9c1: mov rcx, r8
    rcx = v13730;

    // 0x14269b9c8: mov r9, r8
    r9 = v13730;

    // 0x14269b9cf: shr r9, cl
    r9 = v13745;

    // 0x14269b9e6: sub r9, r12
    r9 = v13790;

    // 0x14269b9fd: sub r11, rsi
    r11 = t361;

    // 0x14269ba24: seta cl
    rcx = t362;

    // 0x14269ba27: mov rbx, rcx
    rbx = v13869;

    // 0x14269ba3b: mov rdi, rax
    rdi = v13873;

    // 0x14269ba3e: mov r8, rax
    r8 = v13873;

    // 0x14269ba41: xor rdi, rdx
    rdi = v13875;

    // 0x14269ba48: mov rcx, rdi
    rcx = v13888;

    // 0x14269ba4f: mov rax, rdi
    rax = v13888;

    // 0x14269ba56: shr rax, cl
    rax = v13903;

    // 0x14269ba59: add r11, rsi
    r11 = v13595;

    // 0x14269ba6d: mov rsi, r8
    rsi = v13879;

    // 0x14269ba70: xor rsi, rdx
    rsi = v13936;

    // 0x14269ba77: mov rcx, rsi
    rcx = v13947;

    // 0x14269ba7e: mov rdi, rsi
    rdi = v13947;

    // 0x14269ba9f: mov r10, rcx
    r10 = v13996;

    // 0x14269bab3: mov rdi, r8
    rdi = v13879;

    // 0x14269bab6: xor rdi, rsi
    rdi = v14016;

    // 0x14269babd: mov rcx, rdi
    rcx = v14027;

    // 0x14269bac4: mov rdx, rdi
    rdx = v14027;

    // 0x14269bae2: mov rdi, r8
    rdi = v13879;

    // 0x14269bae5: mov r9, r8
    r9 = v13879;

    // 0x14269baef: xor rdi, rsi
    rdi = v14074;

    // 0x14269baf6: mov rcx, rdi
    rcx = v14098;

    // 0x14269bafd: mov r8, rdi
    r8 = v14098;

    // 0x14269bb14: mov r14, rcx
    r14 = v14129;

    // 0x14269bb35: mov rdi, rcx
    rdi = v14169;

    // 0x14269bb3f: mov ecx, r15d
    rcx = t363;

    // 0x14269bb42: xor cl, 1
    rcx = t364;

    // 0x14269bb48: mov ecx, r15d
    rcx = t365;

    // 0x14269bb4f: and cl, bl
    rcx = t366;

    // 0x14269bb51: lea rdx, [r11 + r12]
    rdx = v13917;

    // 0x14269bb5f: sub r8, rdx
    r8 = t367;

    // 0x14269bb62: movzx ecx, cl
    rcx = t368;

    // 0x14269bb69: imul r8, rcx
    r8 = t369;

    // 0x14269bb6d: mov rcx, r14
    rcx = v14136;

    // 0x14269bb86: xor r9, rdi
    r9 = v14280;

    // 0x14269bb8d: mov rcx, r9
    rcx = v14289;

    // 0x14269bb94: mov r10, r9
    r10 = v14289;

    // 0x14269bbae: sub r10, rdx
    r10 = t370;

    // 0x14269bbb1: sub r10, r8
    r10 = t371;

    // 0x14269bbbe: add rdi, r10
    rdi = t372;

    // 0x14269bbc5: lea rax, [r8 + rdi]
    rax = v14251;

    // 0x14269bbcd: add rdx, rax
    rdx = t373;

    // 0x14269bbe1: mov r10, r14
    r10 = v14405;

    // 0x14269bbe4: xor r10, r9
    r10 = v14407;

    // 0x14269bbeb: mov rcx, r10
    rcx = v14418;

    // 0x14269bbf2: mov rax, r10
    rax = v14418;

    // 0x14269bc06: sub rsi, rdx
    rsi = t374;

    // 0x14269bc1a: mov r10, r14
    r10 = v14405;

    // 0x14269bc1d: xor r10, r9
    r10 = v14468;

    // 0x14269bc24: mov rcx, r10
    rcx = v14479;

    // 0x14269bc2b: mov rdx, r10
    rdx = v14479;

    // 0x14269bc49: mov r10, r14
    r10 = v14405;

    // 0x14269bc4c: xor r10, r9
    r10 = v14526;

    // 0x14269bc53: mov rcx, r10
    rcx = v14537;

    // 0x14269bc5a: mov rbx, r10
    rbx = v14537;

    // 0x14269bc88: mov ebx, r15d
    rbx = t375;

    // 0x14269bc8b: mov r15, qword ptr [rbp - 0x10]
    r15 = v12820;

    // 0x14269bc8f: and bl, r15b
    rbx = t376;

    // 0x14269bc92: movzx r9d, bl
    r9 = t377;

    // 0x14269bc9a: imul rsi, r9
    rsi = t378;

    // 0x14269bca1: sete r9b
    r9 = t379;

    // 0x14269bcaf: mov r10, r14
    r10 = v14405;

    // 0x14269bcb2: xor r10, rdx
    r10 = v14642;

    // 0x14269bcb9: mov rcx, r10
    rcx = v14653;

    // 0x14269bcc0: mov rbx, r10
    rbx = v14653;

    // 0x14269bcca: and r9b, r15b
    r9 = t379;

    // 0x14269bce9: mov r10, rdx
    r10 = v14724;

    // 0x14269bcf6: mov rbx, r14
    rbx = v14405;

    // 0x14269bcf9: xor rbx, rdx
    rbx = v14728;

    // 0x14269bd00: mov rcx, rbx
    rcx = v14739;

    // 0x14269bd07: mov r15, rbx
    r15 = v14739;

    // 0x14269bd26: sub r15, r12
    r15 = v14799;

    // 0x14269bd29: mov rax, r15
    rax = v14806;

    // 0x14269bd2c: sub rax, r11
    rax = t380;

    // 0x14269bd2f: sub rax, r8
    rax = t381;

    // 0x14269bd32: sub rax, rdi
    rax = v14824;

    // 0x14269bd39: mov rdx, qword ptr [r13]
    rdx = v12688;

    // 0x14269bd41: add rdx, r12
    rdx = v14851;

    // 0x14269bd48: add r11, rdx
    r11 = t382;

    // 0x14269bd4b: add r11, qword ptr [rbp - 0x20]
    r11 = t383;

    // 0x14269bd4f: sub rax, rsi
    rax = t384;

    // 0x14269bd52: add r11, rsi
    r11 = t385;

    // 0x14269bd5f: add rax, rdx
    rax = t386;

    // 0x14269bd70: add r11, rdx
    r11 = t387;

    // 0x14269bd73: add r11, rax
    r11 = v14931;

    // 0x14269bd7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14318;

    // 0x14269bd7e: or rsi, qword ptr [rbp - 0x60]
    rsi = v14238;

    // 0x14269bd86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13697;

    // 0x14269bd8e: mov r8, qword ptr [r13 + 8]
    r8 = v10135;

    // 0x14269bda0: imul rdx, r8
    rdx = t388;

    // 0x14269bdab: or cl, byte ptr [rbp - 2]
    rcx = t389;

    // 0x14269bdae: movzx edi, cl
    rdi = t390;

    // 0x14269bdb1: and edi, dword ptr [rbp - 0x58]
    rdi = t391;

    // 0x14269bdb4: or rdi, rsi
    rdi = t392;

    // 0x14269bdb7: mov r10, rdi
    r10 = v15025;

    // 0x14269bdba: imul r10, r8
    r10 = t393;

    // 0x14269bdcc: imul r13, r10
    r13 = t394;

    // 0x14269bdd0: add r13, rdx
    r13 = t395;

    // 0x14269bdd3: imul r8, rsi
    r8 = t396;

    // 0x14269bdd7: imul r10, rax
    r10 = t397;

    // 0x14269bde0: mov rdx, r14
    rdx = v14405;

    // 0x14269be0a: mov rsi, rdx
    rsi = v15064;

    // 0x14269be17: mov r11, rdx
    r11 = v15064;

    // 0x14269be1a: mov rax, rdx
    rax = v15064;

    // 0x14269be4f: mov rcx, rax
    rcx = v15152;

    // 0x14269be56: mov rbx, rax
    rbx = v15152;

    // 0x14269be8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12770;

    // 0x14269be92: mov rax, qword ptr [rcx + 0x100]
    rax = v11204;

    // 0x14269be9d: mov rax, qword ptr [rcx + 0x170]
    rax = v11435;

    // 0x14269beba: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12952;

    // 0x14269bec1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13184;

    // 0x14269bee8: add r8, r11
    r8 = t398;

    // 0x14269beeb: add r8, r10
    r8 = t399;

    // 0x14269beee: mov r12, qword ptr [rbp - 0x48]
    r12 = v14616;

    // 0x14269bef2: imul r8, r12
    r8 = t400;

    // 0x14269bef6: add r13, r8
    r13 = t401;

    // 0x14269bef9: sub r10, r8
    r10 = t402;

    // 0x14269befc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14770;

    // 0x14269bf04: add r10, r13
    r10 = v15490;

    // 0x14269bf11: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v12772;

    // 0x14269bf1c: mov al, byte ptr [rbp - 2]
    rax = t403;

    // 0x14269bf1f: mov r13b, byte ptr [rbp - 1]
    r13 = t404;

    // 0x14269bf23: or al, r13b
    rax = t405;

    // 0x14269bf26: movzx r8d, al
    r8 = t406;

    // 0x14269bf2a: and r8d, 1
    r8 = t407;

    // 0x14269bf2e: or r8, qword ptr [rbp - 0x50]
    r8 = v15544;

    // 0x14269bf32: mov r9, r8
    r9 = v15551;

    // 0x14269bf35: imul r9, rbx
    r9 = t408;

    // 0x14269bf43: imul rax, r9
    rax = t409;

    // 0x14269bf47: add rax, rcx
    rax = t410;

    // 0x14269bf54: imul rdx, r9
    rdx = t411;

    // 0x14269bf66: add rcx, rdx
    rcx = t412;

    // 0x14269bf69: imul rcx, qword ptr [rbp - 0x18]
    rcx = t413;

    // 0x14269bf6e: add rax, rcx
    rax = t414;

    // 0x14269bf71: sub rdx, rcx
    rdx = t415;

    // 0x14269bf90: add rcx, rdx
    rcx = t416;

    // 0x14269bf93: add r14, rdx
    r14 = t417;

    // 0x14269bf96: imul rcx, r12
    rcx = t418;

    // 0x14269bf9a: add rax, rcx
    rax = t419;

    // 0x14269bf9d: sub r14, rcx
    r14 = t420;

    // 0x14269bfa4: add r14, rax
    r14 = v15650;

    // 0x14269bfb5: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v13469;

    // 0x14269bfd6: add r9, rcx
    r9 = v15684;

    // 0x14269bfe7: xor rcx, qword ptr [rbp - 0x70]
    rcx = t421;

    // 0x14269bfeb: add rcx, rbx
    rcx = v15714;

    // 0x14269bffc: add rax, rcx
    rax = t422;

    // 0x14269bfff: add rax, rdi
    rax = v15735;

    // 0x14269c002: imul rax, r12
    rax = t423;

    // 0x14269c006: add r9, rax
    r9 = v15751;

    // 0x14269c009: sub rdi, rax
    rdi = t424;

    // 0x14269c010: add rdi, r9
    rdi = v15755;

    // 0x14269c013: mov rax, qword ptr [rbp - 0x88]
    rax = v14169;

    // 0x14269c021: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15373;

    // 0x14269c025: mov r9, qword ptr [rbp - 0x28]
    r9 = v15399;

    // 0x14269c029: sub rsi, r9
    rsi = v15792;

    // 0x14269c02c: mov edx, r13d
    rdx = t425;

    // 0x14269c02f: mov bl, byte ptr [rbp - 3]
    rbx = t426;

    // 0x14269c032: or dl, bl
    rdx = t427;

    // 0x14269c03b: mov r13, qword ptr [rbp - 0x20]
    r13 = v14939;

    // 0x14269c03f: mov r12, qword ptr [rbp - 0x40]
    r12 = v12770;

    // 0x14269c071: imul r10, r8
    r10 = t428;

    // 0x14269c07f: add rcx, r10
    rcx = t429;

    // 0x14269c082: imul rcx, qword ptr [rbp - 0x18]
    rcx = t430;

    // 0x14269c087: or al, bl
    rax = t431;

    // 0x14269c089: and al, dl
    rax = t432;

    // 0x14269c08b: sub r10, rcx
    r10 = t433;

    // 0x14269c098: add rdi, r10
    rdi = t434;

    // 0x14269c09b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14616;

    // 0x14269c09f: imul rdi, rdx
    rdi = t435;

    // 0x14269c0a3: or dl, al
    rdx = t436;

    // 0x14269c0a5: movzx eax, dl
    rax = t437;

    // 0x14269c0a8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14770;

    // 0x14269c0ac: or rax, rdx
    rax = v15950;

    // 0x14269c0af: imul rax, rsi
    rax = t438;

    // 0x14269c0b3: add rax, r9
    rax = v15961;

    // 0x14269c0be: mov al, byte ptr [rbp - 1]
    rax = t439;

    // 0x14269c0c1: or al, byte ptr [rbp - 4]
    rax = t440;

    // 0x14269c0c4: movzx eax, al
    rax = t441;

    // 0x14269c0c7: and eax, 1
    rax = t442;

    // 0x14269c0ca: or rax, rdx
    rax = v15998;

    // 0x14269c0cd: mov r9, rdx
    r9 = v15952;

    // 0x14269c0d0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15152;

    // 0x14269c0d7: imul rdx, rax
    rdx = t443;

    // 0x14269c0db: add rdx, r11
    rdx = t444;

    // 0x14269c0e6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13879;

    // 0x14269c0ed: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15386;

    // 0x14269c0f1: sub rsi, rdx
    rsi = v16049;

    // 0x14269c0f4: imul rsi, rax
    rsi = t445;

    // 0x14269c0f8: add rsi, rdx
    rsi = v16059;

    // 0x14269c10d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14864;

    // 0x14269c111: sub rax, rsi
    rax = t446;

    // 0x14269c114: imul rax, qword ptr [rbp - 0x58]
    rax = t447;

    // 0x14269c119: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13807;

    // 0x14269c120: sub rdx, rax
    rdx = t448;

    // 0x14269c128: sub r15, rax
    r15 = t449;

    // 0x14269c12b: sub r15, rdx
    r15 = v16112;

    // 0x14269c138: add r15, r11
    r15 = t450;

    // 0x14269c13b: add rax, rsi
    rax = t451;

    // 0x14269c13e: add rax, rdx
    rax = v16138;

    // 0x14269c14b: add rdx, rax
    rdx = t452;

    // 0x14269c152: add rdx, r15
    rdx = v16156;

    // 0x14269c167: add rax, qword ptr [rbp - 0x80]
    rax = t453;

    // 0x14269c17d: imul r8, rax
    r8 = t454;

    // 0x14269c181: sub r10, rdi
    r10 = t455;

    // 0x14269c184: add r10, rax
    r10 = t456;

    // 0x14269c18b: add r8, qword ptr [rbp - 0xd0]
    r8 = t457;

    // 0x14269c192: add r8, rcx
    r8 = t458;

    // 0x14269c195: add r8, rdi
    r8 = t459;

    // 0x14269c198: add r8, r10
    r8 = v16250;

    // 0x14269c1a5: add rax, r8
    rax = t460;

    // 0x14269c1a8: add rax, r13
    rax = t461;

    // 0x14269c1b2: pop rbp
    rbp = v11847;

    // 0x14043443e: mov rsp, r12
    rsp = v15825;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15512;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15775;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15965;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16028;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16063;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043444e: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t476;
    *(uint8_t*)0x7fff001fee96 = t477;
    *(uint8_t*)0x7fff001fee95 = t478;
    *(uint8_t*)0x7fff001fee94 = t479;
    *(uint8_t*)0x7fff001fee93 = t480;
    *(uint8_t*)0x7fff001fee92 = t481;
    *(uint8_t*)0x7fff001fee91 = t482;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t483;
    *(uint8_t*)0x7fff001feece = t484;
    *(uint8_t*)0x7fff001feecd = t485;
    *(uint8_t*)0x7fff001feecc = t486;
    *(uint8_t*)0x7fff001feecb = t487;
    *(uint8_t*)0x7fff001feeca = t488;
    *(uint8_t*)0x7fff001feec9 = t489;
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
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t511;
    *(uint8_t*)0x7fff001fef46 = t512;
    *(uint8_t*)0x7fff001fef45 = t513;
    *(uint8_t*)0x7fff001fef44 = t514;
    *(uint8_t*)0x7fff001fef43 = t515;
    *(uint8_t*)0x7fff001fef42 = t516;
    *(uint8_t*)0x7fff001fef41 = t517;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403ae3e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b45819: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b45827: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b4583c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14269b653: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14269b669: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2807;

    // 0x14269b68a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f7c743635192abd;

    // 0x14269b69d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f7c743635192abe;

    // 0x14269b6a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x14269b719: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v2957;

    // 0x14269b733: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2987;

    // 0x14269b7f9: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3219;

    // 0x14269b845: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfcc446be85153c1;

    // 0x14269b85d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd68e50c18b644ebf;

    // 0x14269b870: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd68e50c18b644ec0;

    // 0x14269b8e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3482;

    // 0x14269b927: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3564;

    // 0x14269b933: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3593;

    // 0x14269b969: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3504;

    // 0x14269b9a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3728;

    // 0x14269b9d8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3792;

    // 0x14269b9f6: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3838;

    // 0x14269ba0e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb6bd2849e9474301;

    // 0x14269ba21: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb6bd2849e9474302;

    // 0x14269baa2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t546;
    *(uint8_t*)0x7fff001feda6 = t547;
    *(uint8_t*)0x7fff001feda5 = t548;
    *(uint8_t*)0x7fff001feda4 = t549;
    *(uint8_t*)0x7fff001feda3 = t550;
    *(uint8_t*)0x7fff001feda2 = t551;
    *(uint8_t*)0x7fff001feda1 = t552;
    *(uint64_t*)0x7fff001feda0 = v4027;

    // 0x14269bae8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v3910;

    // 0x14269bb17: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v4160;

    // 0x14269bb38: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t567;
    *(uint8_t*)0x7fff001fedae = t568;
    *(uint8_t*)0x7fff001fedad = t569;
    *(uint8_t*)0x7fff001fedac = t570;
    *(uint8_t*)0x7fff001fedab = t571;
    *(uint8_t*)0x7fff001fedaa = t572;
    *(uint8_t*)0x7fff001feda9 = t573;
    *(uint64_t*)0x7fff001feda8 = v4200;

    // 0x14269bb4b: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2822;

    // 0x14269bb65: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4265;

    // 0x14269bba0: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4345;

    // 0x14269bbc9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4411;

    // 0x14269bc96: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4640;

    // 0x14269bce3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x14269bd18: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4794;

    // 0x14269bd35: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x14269bd3d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4875;

    // 0x14269bd44: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4888;

    // 0x14269bd76: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4963;

    // 0x14269bd82: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4984;

    // 0x14269bde3: mov r9d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x14269bde6: and r9d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x14269bde9: mov eax, edx
    *(bytes<0>*)<sym> = t575;

    // 0x14269bdeb: and eax, 0x6718ca
    *(bytes<0>*)<sym> = t577;

    // 0x14269bdf0: add eax, eax
    *(bytes<0>*)<sym> = t578;

    // 0x14269bdf2: lea ecx, [r14 - 0x18e736]
    *(bytes<0>*)<sym> = t579;

    // 0x14269bdf9: and ecx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x14269bdfb: neg eax
    *(bytes<0>*)<sym> = t581;

    // 0x14269bdfd: add r14d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x14269be00: add r14d, 0xffe718ca
    *(bytes<0>*)<sym> = t583;

    // 0x14269be07: and r14d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x14269be11: mov r12d, esi
    *(bytes<0>*)<sym> = t585;

    // 0x14269be14: and r12d, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x14269be21: and r11d, 0xffc69edf
    *(bytes<0>*)<sym> = t587;

    // 0x14269be2a: cmp r14d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x14269be30: cmp ecx, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x14269be33: adc esi, 0x634f6f
    *(bytes<0>*)<sym> = t590;

    // 0x14269be3b: sub ecx, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x14269be3e: sub ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x14269be4a: and r9d, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x14269be4d: and esi, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x14269be52: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v5186;

    // 0x14269be61: and ecx, 0x1876c
    *(bytes<0>*)<sym> = t602;

    // 0x14269be67: add r11d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x14269be6a: neg r11d
    *(bytes<0>*)<sym> = t604;

    // 0x14269be6f: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t605;

    // 0x14269be79: and eax, edx
    *(bytes<0>*)<sym> = t606;

    // 0x14269be7d: cmp r9d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x14269be83: or edx, eax
    *(bytes<0>*)<sym> = t608;

    // 0x14269be85: or edx, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x14269be87: cmp esi, r12d
    *(bytes<0>*)<sym> = t610;

    // 0x14269be99: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t611;
    *(uint8_t*)0x7fff001fee06 = t612;
    *(uint8_t*)0x7fff001fee05 = t613;
    *(uint8_t*)0x7fff001fee04 = t614;
    *(uint8_t*)0x7fff001fee03 = t615;
    *(uint8_t*)0x7fff001fee02 = t616;
    *(uint8_t*)0x7fff001fee01 = t617;
    *(uint64_t*)0x7fff001fee00 = v5419;

    // 0x14269bea4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
    *(uint64_t*)0x7fff001fedf8 = v5432;

    // 0x14269beaf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5445;

    // 0x14269bec8: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed58 = v5460;

    // 0x14269becc: sub ebx, edx
    *(bytes<0>*)<sym> = t625;

    // 0x14269bedb: add ebx, 0xffffc3b6
    *(bytes<0>*)<sym> = t626;

    // 0x14269c02c: mov edx, r13d
    *(bytes<0>*)<sym> = t627;

    // 0x14269c043: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v5868;

    // 0x14269c047: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t628;
    *(uint8_t*)0x7fff001fee4e = t629;
    *(uint8_t*)0x7fff001fee4d = t630;
    *(uint8_t*)0x7fff001fee4c = t631;
    *(uint8_t*)0x7fff001fee4b = t632;
    *(uint8_t*)0x7fff001fee4a = t633;
    *(uint8_t*)0x7fff001fee49 = t634;
    *(uint64_t*)0x7fff001fee48 = v5560;

    // 0x14269c04c: mov qword ptr [r12 + 0xa8], r14
    *(uint64_t*)0x7fff001feee8 = v5715;

    // 0x14269c054: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v5820;

    // 0x14269c0a5: movzx eax, dl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x14269c0b6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t637;
    *(uint8_t*)0x7fff001fef46 = t638;
    *(uint8_t*)0x7fff001fef45 = t639;
    *(uint8_t*)0x7fff001fef44 = t640;
    *(uint8_t*)0x7fff001fef43 = t641;
    *(uint8_t*)0x7fff001fef42 = t642;
    *(uint8_t*)0x7fff001fef41 = t643;
    *(uint64_t*)0x7fff001fef40 = v6010;

    // 0x14269c0de: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t644;
    *(uint8_t*)0x7fff001fef9e = t645;
    *(uint8_t*)0x7fff001fef9d = t646;
    *(uint8_t*)0x7fff001fef9c = t647;
    *(uint8_t*)0x7fff001fef9b = t648;
    *(uint8_t*)0x7fff001fef9a = t649;
    *(uint8_t*)0x7fff001fef99 = t650;
    *(uint64_t*)0x7fff001fef98 = v6070;

    // 0x14269c0fb: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v6105;

    // 0x14269c155: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6210;

    // 0x14269c16b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6231;

    // 0x140bead39: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v6334;

    // 0x140bead66: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6361;

    // 0x140bead8e: cmp rdx, 0x40
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x140beadad: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xffb70c0eeb21e5fe;

    // 0x140beadd5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6479;

    // 0x140beade3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6508;

    // 0x140beadee: cmp rdx, 0x48
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x140beae00: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6557;

    // 0x140beae0e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6585;

    // 0x140beae19: cmp rdx, 0x50
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x140beae2b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6634;

    // 0x140beae39: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6662;

    // 0x140beae44: cmp rdx, 0x58
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x140beae56: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6711;

    // 0x140beae64: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6739;

    // 0x140beae6f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x140beae80: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6788;

    // 0x140beae8e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6816;

    // 0x140beae96: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v6399;

    // 0x140beaea0: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x140beaeb2: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v6876;

    // 0x140beaec0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6904;

    // 0x140beaecb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x70;

    // 0x140beaef1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf73725f763953693;

    // 0x140beaef8: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6991;

    // 0x140beaf0c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf73725f763953694;

    // 0x140beaf1e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t665;
    *(uint8_t*)0x7fff001fed96 = t666;
    *(uint8_t*)0x7fff001fed95 = t667;
    *(uint8_t*)0x7fff001fed94 = t668;
    *(uint8_t*)0x7fff001fed93 = t669;
    *(uint8_t*)0x7fff001fed92 = t670;
    *(uint8_t*)0x7fff001fed91 = t671;
    *(uint64_t*)0x7fff001fed90 = v7025;

    // 0x140beaf35: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7023;

    // 0x140beaf3c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7079;

    // 0x140beaf4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcab29af07b953fb5;

    // 0x140beaf53: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7115;

    // 0x140beaf67: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcab29af07b953fb6;

    // 0x140beafa4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x8e;
    *(uint8_t*)0x7fff001fedae = 0xa1;
    *(uint8_t*)0x7fff001fedad = 0x5;
    *(uint8_t*)0x7fff001fedac = 0x7e;
    *(uint8_t*)0x7fff001fedab = 0xf8;
    *(uint8_t*)0x7fff001fedaa = 0x62;
    *(uint8_t*)0x7fff001feda9 = 0x43;
    *(uint64_t*)0x7fff001feda8 = v7021;

    // 0x140beafb5: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xec;
    *(uint64_t*)0x7fff001fed08 = v7232;

    // 0x140beafd7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7271;

    // 0x140beb00e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7145;

    // 0x140beb015: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7319;

    // 0x140beb034: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v5870;

    // 0x140beb078: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb07e: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x121b7e;

    // 0x140beb0b7: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb0c6: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140beb0d0: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x116d8a;

    // 0x140beb0f5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x5b;
    *(uint8_t*)0x7fff001fed4b = 0x62;
    *(uint8_t*)0x7fff001fed4a = 0x92;
    *(uint8_t*)0x7fff001fed49 = 0x1b;
    *(uint64_t*)0x7fff001fed48 = v7690;

    // 0x140beb10a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v7710;

    // 0x140beb16a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xe9;
    *(uint8_t*)0x7fff001fed3e = 0xc7;
    *(uint8_t*)0x7fff001fed3d = 0x30;
    *(uint8_t*)0x7fff001fed3c = 0xe6;
    *(uint8_t*)0x7fff001fed3b = 0x96;
    *(uint8_t*)0x7fff001fed3a = 0xb2;
    *(uint8_t*)0x7fff001fed39 = 0x24;
    *(uint64_t*)0x7fff001fed38 = v7811;

    // 0x140beb259: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0xba;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xcd;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x7b;
    *(uint8_t*)0x7fff001fed79 = 0x55;
    *(uint64_t*)0x7fff001fed78 = v8097;

    // 0x140beb268: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v8112;

    // 0x140beb270: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t672;
    *(uint8_t*)0x7fff001feda6 = t673;
    *(uint8_t*)0x7fff001feda5 = t674;
    *(uint8_t*)0x7fff001feda4 = t675;
    *(uint8_t*)0x7fff001feda3 = t676;
    *(uint8_t*)0x7fff001feda2 = t677;
    *(uint8_t*)0x7fff001feda1 = t678;
    *(uint64_t*)0x7fff001feda0 = v8125;

    // 0x140beb27e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t679;
    *(uint8_t*)0x7fff001fed36 = t680;
    *(uint8_t*)0x7fff001fed35 = t681;
    *(uint8_t*)0x7fff001fed34 = t682;
    *(uint8_t*)0x7fff001fed33 = t683;
    *(uint8_t*)0x7fff001fed32 = t684;
    *(uint8_t*)0x7fff001fed31 = t685;
    *(uint64_t*)0x7fff001fed30 = v8138;

    // 0x140beb28c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t686;
    *(uint8_t*)0x7fff001fed2e = t687;
    *(uint8_t*)0x7fff001fed2d = t688;
    *(uint8_t*)0x7fff001fed2c = t689;
    *(uint8_t*)0x7fff001fed2b = t690;
    *(uint8_t*)0x7fff001fed2a = t691;
    *(uint8_t*)0x7fff001fed29 = t692;
    *(uint64_t*)0x7fff001fed28 = v8151;

    // 0x140beb29a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t693;
    *(uint8_t*)0x7fff001fed8e = t694;
    *(uint8_t*)0x7fff001fed8d = t695;
    *(uint8_t*)0x7fff001fed8c = t696;
    *(uint8_t*)0x7fff001fed8b = t697;
    *(uint8_t*)0x7fff001fed8a = t698;
    *(uint8_t*)0x7fff001fed89 = t699;
    *(uint64_t*)0x7fff001fed88 = v8164;

    // 0x140beb2a8: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t700;
    *(uint8_t*)0x7fff001fed1e = t701;
    *(uint8_t*)0x7fff001fed1d = t702;
    *(uint8_t*)0x7fff001fed1c = t703;
    *(uint8_t*)0x7fff001fed1b = t704;
    *(uint8_t*)0x7fff001fed1a = t705;
    *(uint8_t*)0x7fff001fed19 = t706;
    *(uint64_t*)0x7fff001fed18 = v8177;

    // 0x140beb2b7: mov qword ptr [r8 + r11], rcx
    *(uint64_t*)0x7fff001ff040 = v8190;

    // 0x140beb2d2: cmp rdi, rax
    *(bytes<0>*)<sym> = t707;

    // 0x140beb2fe: and r8d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x140beb3d3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8519;

    // 0x140beb3e1: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t709;
    *(uint8_t*)0x7fff001fedb6 = t710;
    *(uint8_t*)0x7fff001fedb5 = t711;
    *(uint8_t*)0x7fff001fedb4 = t712;
    *(uint8_t*)0x7fff001fedb3 = t713;
    *(uint8_t*)0x7fff001fedb2 = t714;
    *(uint8_t*)0x7fff001fedb1 = t715;
    *(uint64_t*)0x7fff001fedb0 = v8294;

    // 0x140beb3fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8573;

    // 0x140beb40e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8590;

    // 0x140beb421: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8607;

    // 0x140beb434: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8624;

    // 0x140beb444: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8641;

    // 0x140beb48c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t716;
    *(uint8_t*)0x7fff001fedbe = t717;
    *(uint8_t*)0x7fff001fedbd = t718;
    *(uint8_t*)0x7fff001fedbc = t719;
    *(uint8_t*)0x7fff001fedbb = t720;
    *(uint8_t*)0x7fff001fedba = t721;
    *(uint8_t*)0x7fff001fedb9 = t722;
    *(uint64_t*)0x7fff001fedb8 = v8720;

    // 0x140beb4cf: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v8662;

    // 0x140beb576: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v9005;

    // 0x140beb594: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v8656;

    // 0x140beb5ca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d11ee9aab7f9f4d;

    // 0x140beb5ff: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9172;

    // 0x140beb60d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0x94;
    *(uint8_t*)0x7fff001fedc5 = 0xaf;
    *(uint8_t*)0x7fff001fedc4 = 0x31;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0x9;
    *(uint8_t*)0x7fff001fedc1 = 0x63;
    *(uint64_t*)0x7fff001fedc0 = v9201;

    // 0x140beb739: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9549;

    // 0x140beb77d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t723;
    *(uint8_t*)0x7fff001fedd6 = t724;
    *(uint8_t*)0x7fff001fedd5 = t725;
    *(uint8_t*)0x7fff001fedd4 = t726;
    *(uint8_t*)0x7fff001fedd3 = t727;
    *(uint8_t*)0x7fff001fedd2 = t728;
    *(uint8_t*)0x7fff001fedd1 = t729;
    *(uint64_t*)0x7fff001fedd0 = v9640;

    // 0x140beb7c1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t730;
    *(uint8_t*)0x7fff001fedfe = t731;
    *(uint8_t*)0x7fff001fedfd = t732;
    *(uint8_t*)0x7fff001fedfc = t733;
    *(uint8_t*)0x7fff001fedfb = t734;
    *(uint8_t*)0x7fff001fedfa = t735;
    *(uint8_t*)0x7fff001fedf9 = t736;
    *(uint64_t*)0x7fff001fedf8 = v9748;

    // 0x140beb800: mov esi, r13d
    *(bytes<0>*)<sym> = t737;

    // 0x140beb803: and esi, 0x38dd7f13
    *(bytes<0>*)<sym> = t738;

    // 0x140beb809: add esi, esi
    *(bytes<0>*)<sym> = t739;

    // 0x140beb83f: and r13d, 0xcb3629d
    *(bytes<0>*)<sym> = t740;

    // 0x140beb846: cmp r9, rdi
    *(bytes<0>*)<sym> = t741;

    // 0x140beb849: adc esi, 0
    *(bytes<0>*)<sym> = t742;

    // 0x140beb84f: cmp r9, rdx
    *(bytes<0>*)<sym> = t743;

    // 0x140beb852: sbb esi, r13d
    *(bytes<0>*)<sym> = t744;

    // 0x140beb855: add esi, 0x2659b14e
    *(bytes<0>*)<sym> = t745;

    // 0x140beb8e5: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v9622;

    // 0x140beb955: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10245;

    // 0x140beb974: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v10157;

    // 0x140beb9d2: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v10252;

    // 0x140beb9d9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v10435;

    // 0x140beb9e7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10459;

    // 0x140beba51: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v10567;

    // 0x140bebb37: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffffe30db6be;

    // 0x140bebb49: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bebb65: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fecf7 = 0xe9;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0x30;
    *(uint8_t*)0x7fff001fecf4 = 0xe6;
    *(uint8_t*)0x7fff001fecf3 = 0x96;
    *(uint8_t*)0x7fff001fecf2 = 0xb2;
    *(uint8_t*)0x7fff001fecf1 = 0x24;
    *(uint64_t*)0x7fff001fecf0 = v10887;

    // 0x140bebb76: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1cf24942;

    // 0x140bebb84: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t746;
    *(uint8_t*)0x7fff001fee46 = t747;
    *(uint8_t*)0x7fff001fee45 = t748;
    *(uint8_t*)0x7fff001fee44 = t749;
    *(uint8_t*)0x7fff001fee43 = t750;
    *(uint8_t*)0x7fff001fee42 = t751;
    *(uint8_t*)0x7fff001fee41 = t752;
    *(uint64_t*)0x7fff001fee40 = v10919;

    // 0x140bebb87: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t753;
    *(uint8_t*)0x7fff001fee4e = t754;
    *(uint8_t*)0x7fff001fee4d = t755;
    *(uint8_t*)0x7fff001fee4c = t756;
    *(uint8_t*)0x7fff001fee4b = t757;
    *(uint8_t*)0x7fff001fee4a = t758;
    *(uint8_t*)0x7fff001fee49 = t759;
    *(uint64_t*)0x7fff001fee48 = v10135;

    // 0x140bebb8b: mov qword ptr [r15 + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v10271;

    // 0x140bebb8f: mov qword ptr [r15 + 0x50], r11
    *(uint64_t*)0x7fff001fee90 = v10381;

    // 0x140bebb9a: mov qword ptr [r15 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v10965;

    // 0x140bebba8: mov qword ptr [r15 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v10978;

    // 0x140bebbdd: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xffffffffc0000008;

    // 0x140bebbe6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x3ffffffe;

    // 0x140bebbec: mov qword ptr [r15 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v10712;

    // 0x140bebc4b: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t760;
    *(uint8_t*)0x7fff001fef46 = t761;
    *(uint8_t*)0x7fff001fef45 = t762;
    *(uint8_t*)0x7fff001fef44 = t763;
    *(uint8_t*)0x7fff001fef43 = t764;
    *(uint8_t*)0x7fff001fef42 = t765;
    *(uint8_t*)0x7fff001fef41 = t766;
    *(uint64_t*)0x7fff001fef40 = v11204;

    // 0x140bebcd2: mov qword ptr [r15 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11347;

    // 0x140bebcf2: mov qword ptr [r15 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v11382;

    // 0x140bebd22: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t767;
    *(uint8_t*)0x7fff001fefb6 = t768;
    *(uint8_t*)0x7fff001fefb5 = t769;
    *(uint8_t*)0x7fff001fefb4 = t770;
    *(uint8_t*)0x7fff001fefb3 = t771;
    *(uint8_t*)0x7fff001fefb2 = t772;
    *(uint8_t*)0x7fff001fefb1 = t773;
    *(uint64_t*)0x7fff001fefb0 = v11435;

    // 0x140bebd73: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v11538;

    // 0x140bebdd5: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11649;

    // 0x140bebde0: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t774;
    *(uint8_t*)0x7fff001fefee = t775;
    *(uint8_t*)0x7fff001fefed = t776;
    *(uint8_t*)0x7fff001fefec = t777;
    *(uint8_t*)0x7fff001fefeb = t778;
    *(uint8_t*)0x7fff001fefea = t779;
    *(uint8_t*)0x7fff001fefe9 = t780;
    *(uint64_t*)0x7fff001fefe8 = v11668;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11851;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v11444;
    *(uint8_t*)0x7fff001ff02e = v11445;
    *(uint8_t*)0x7fff001ff02d = v11446;
    *(uint8_t*)0x7fff001ff02c = v11447;
    *(uint8_t*)0x7fff001ff02b = v11448;
    *(uint8_t*)0x7fff001ff02a = v11449;
    *(uint8_t*)0x7fff001ff029 = v11450;
    *(uint128_t*)0x7fff001ff028 = v11937;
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
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v12088;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v11213;
    *(uint8_t*)0x7fff001fefbe = v11214;
    *(uint8_t*)0x7fff001fefbd = v11215;
    *(uint8_t*)0x7fff001fefbc = v11216;
    *(uint8_t*)0x7fff001fefbb = v11217;
    *(uint8_t*)0x7fff001fefba = v11218;
    *(uint8_t*)0x7fff001fefb9 = v11219;
    *(uint128_t*)0x7fff001fefb8 = v12149;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v11108;
    *(uint8_t*)0x7fff001fefae = v11109;
    *(uint8_t*)0x7fff001fefad = v11110;
    *(uint8_t*)0x7fff001fefac = v11111;
    *(uint8_t*)0x7fff001fefab = v11112;
    *(uint8_t*)0x7fff001fefaa = v11113;
    *(uint8_t*)0x7fff001fefa9 = v11114;
    *(uint128_t*)0x7fff001fefa8 = v12180;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t785;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v12211;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;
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
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t786;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v12542;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t787;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10933;
    *(uint8_t*)0x7fff001feec6 = v10934;
    *(uint8_t*)0x7fff001feec5 = v10935;
    *(uint8_t*)0x7fff001feec4 = v10936;
    *(uint8_t*)0x7fff001feec3 = v10937;
    *(uint8_t*)0x7fff001feec2 = v10938;
    *(uint8_t*)0x7fff001feec1 = v10939;
    *(uint8_t*)0x7fff001feebf = v10922;
    *(uint8_t*)0x7fff001feebe = v10923;
    *(uint8_t*)0x7fff001feebd = v10924;
    *(uint8_t*)0x7fff001feebc = v10925;
    *(uint8_t*)0x7fff001feebb = v10926;
    *(uint8_t*)0x7fff001feeba = v10927;
    *(uint8_t*)0x7fff001feeb9 = v10928;
    *(uint128_t*)0x7fff001feeb8 = v12633;

    // 0x14137d4a8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t788;
    *(uint8_t*)0x7fff001feebe = t789;
    *(uint8_t*)0x7fff001feebd = t790;
    *(uint8_t*)0x7fff001feebc = t791;
    *(uint8_t*)0x7fff001feebb = t792;
    *(uint8_t*)0x7fff001feeba = t793;
    *(uint8_t*)0x7fff001feeb9 = t794;
    *(uint64_t*)0x7fff001feeb8 = v12688;

    // 0x14137d4b9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t795;
    *(uint8_t*)0x7fff001ff05e = t796;
    *(uint8_t*)0x7fff001ff05d = t797;
    *(uint8_t*)0x7fff001ff05c = t798;
    *(uint8_t*)0x7fff001ff05b = t799;
    *(uint8_t*)0x7fff001ff05a = t800;
    *(uint8_t*)0x7fff001ff059 = t801;
    *(uint64_t*)0x7fff001ff058 = v12709;

    // 0x14269b653: push rbp
    *(uint8_t*)0x7fff001feea7 = t802;
    *(uint8_t*)0x7fff001feea6 = t803;
    *(uint8_t*)0x7fff001feea5 = t804;
    *(uint8_t*)0x7fff001feea4 = t805;
    *(uint8_t*)0x7fff001feea3 = t806;
    *(uint8_t*)0x7fff001feea2 = t807;
    *(uint8_t*)0x7fff001feea1 = t808;
    *(uint64_t*)0x7fff001feea0 = v11847;

    // 0x14269b669: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v12772;

    // 0x14269b68a: cmp r15, rax
    *(bytes<0>*)<sym> = t809;

    // 0x14269b68d: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee9c = t810;
    *(uint8_t*)0x7fff001fee9c = t810;

    // 0x14269b69d: cmp r15, rax
    *(bytes<0>*)<sym> = t811;

    // 0x14269b6a6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee90 = v12820;

    // 0x14269b719: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v12922;

    // 0x14269b733: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fede7 = t812;
    *(uint8_t*)0x7fff001fede6 = t813;
    *(uint8_t*)0x7fff001fede5 = t814;
    *(uint8_t*)0x7fff001fede4 = t815;
    *(uint8_t*)0x7fff001fede3 = t816;
    *(uint8_t*)0x7fff001fede2 = t817;
    *(uint8_t*)0x7fff001fede1 = t818;
    *(uint64_t*)0x7fff001fede0 = v12952;

    // 0x14269b7f9: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fedf7 = t819;
    *(uint8_t*)0x7fff001fedf6 = t820;
    *(uint8_t*)0x7fff001fedf5 = t821;
    *(uint8_t*)0x7fff001fedf4 = t822;
    *(uint8_t*)0x7fff001fedf3 = t823;
    *(uint8_t*)0x7fff001fedf2 = t824;
    *(uint8_t*)0x7fff001fedf1 = t825;
    *(uint64_t*)0x7fff001fedf0 = v13184;

    // 0x14269b845: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfcc446be85153c1;

    // 0x14269b85d: cmp r15, rax
    *(bytes<0>*)<sym> = t826;

    // 0x14269b860: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee9e = t827;
    *(uint8_t*)0x7fff001fee9e = t827;

    // 0x14269b870: cmp r15, rcx
    *(bytes<0>*)<sym> = t828;

    // 0x14269b8e1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v13447;

    // 0x14269b927: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fee68 = v13529;

    // 0x14269b92b: mov ecx, r15d
    *(bytes<0>*)<sym> = t829;

    // 0x14269b92e: and ecx, eax
    *(bytes<0>*)<sym> = t830;

    // 0x14269b930: movzx ecx, cl
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x14269b933: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee4f = t833;
    *(uint8_t*)0x7fff001fee4e = t834;
    *(uint8_t*)0x7fff001fee4d = t835;
    *(uint8_t*)0x7fff001fee4c = t836;
    *(uint8_t*)0x7fff001fee4b = t837;
    *(uint8_t*)0x7fff001fee4a = t838;
    *(uint8_t*)0x7fff001fee49 = t839;
    *(uint64_t*)0x7fff001fee48 = v13562;

    // 0x14269b969: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13469;

    // 0x14269b9a3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee78 = v13697;

    // 0x14269b9d8: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v13761;

    // 0x14269b9f6: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0x2c;
    *(uint8_t*)0x7fff001feded = 0x6;
    *(uint8_t*)0x7fff001fedec = 0xae;
    *(uint8_t*)0x7fff001fedeb = 0x6e;
    *(uint8_t*)0x7fff001fedea = 0x70;
    *(uint8_t*)0x7fff001fede9 = 0x46;
    *(uint64_t*)0x7fff001fede8 = v13807;

    // 0x14269ba0e: cmp r15, rax
    *(bytes<0>*)<sym> = t840;

    // 0x14269ba11: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee9d = t841;
    *(uint8_t*)0x7fff001fee9d = t841;

    // 0x14269ba21: cmp r15, rax
    *(bytes<0>*)<sym> = t842;

    // 0x14269baa2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee17 = 0x46;
    *(uint8_t*)0x7fff001fee16 = 0x66;
    *(uint8_t*)0x7fff001fee15 = 0x9;
    *(uint8_t*)0x7fff001fee14 = 0xfd;
    *(uint8_t*)0x7fff001fee13 = 0x65;
    *(uint8_t*)0x7fff001fee12 = 0xfc;
    *(uint8_t*)0x7fff001fee11 = 0xd8;
    *(uint64_t*)0x7fff001fee10 = v13996;

    // 0x14269bae8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13879;

    // 0x14269bb17: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee0f = 0x3e;
    *(uint8_t*)0x7fff001fee0e = 0x3b;
    *(uint8_t*)0x7fff001fee0d = 0x1b;
    *(uint8_t*)0x7fff001fee0c = 0xdb;
    *(uint8_t*)0x7fff001fee0b = 0xc9;
    *(uint8_t*)0x7fff001fee0a = 0xa0;
    *(uint8_t*)0x7fff001fee09 = 0xd9;
    *(uint64_t*)0x7fff001fee08 = v14129;

    // 0x14269bb38: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc1;
    *(uint8_t*)0x7fff001fee1e = 0x1a;
    *(uint8_t*)0x7fff001fee1d = 0x42;
    *(uint8_t*)0x7fff001fee1c = 0x85;
    *(uint8_t*)0x7fff001fee1b = 0xa7;
    *(uint8_t*)0x7fff001fee1a = 0x30;
    *(uint8_t*)0x7fff001fee19 = 0x9f;
    *(uint64_t*)0x7fff001fee18 = v14169;

    // 0x14269bb3f: mov ecx, r15d
    *(bytes<0>*)<sym> = t829;

    // 0x14269bb45: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee9f = t843;
    *(uint8_t*)0x7fff001fee9f = t843;

    // 0x14269bb48: mov ecx, r15d
    *(bytes<0>*)<sym> = t829;

    // 0x14269bb4b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fee37 = t844;
    *(uint8_t*)0x7fff001fee36 = t845;
    *(uint8_t*)0x7fff001fee35 = t846;
    *(uint8_t*)0x7fff001fee34 = t847;
    *(uint8_t*)0x7fff001fee33 = t848;
    *(uint8_t*)0x7fff001fee32 = t849;
    *(uint8_t*)0x7fff001fee31 = t850;
    *(uint64_t*)0x7fff001fee30 = v12787;

    // 0x14269bb62: movzx ecx, cl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x14269bb65: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee47 = t853;
    *(uint8_t*)0x7fff001fee46 = t854;
    *(uint8_t*)0x7fff001fee45 = t855;
    *(uint8_t*)0x7fff001fee44 = t856;
    *(uint8_t*)0x7fff001fee43 = t857;
    *(uint8_t*)0x7fff001fee42 = t858;
    *(uint8_t*)0x7fff001fee41 = t859;
    *(uint64_t*)0x7fff001fee40 = v14238;

    // 0x14269bba0: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee88 = v14318;

    // 0x14269bbc9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee87 = t860;
    *(uint8_t*)0x7fff001fee86 = t861;
    *(uint8_t*)0x7fff001fee85 = t862;
    *(uint8_t*)0x7fff001fee84 = t863;
    *(uint8_t*)0x7fff001fee83 = t864;
    *(uint8_t*)0x7fff001fee82 = t865;
    *(uint8_t*)0x7fff001fee81 = t866;
    *(uint64_t*)0x7fff001fee80 = v14384;

    // 0x14269bc88: mov ebx, r15d
    *(bytes<0>*)<sym> = t829;

    // 0x14269bc92: movzx r9d, bl
    *(bytes<0>*)<sym> = t867;
    *(bytes<0>*)<sym> = t868;

    // 0x14269bc96: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee5f = t869;
    *(uint8_t*)0x7fff001fee5e = t870;
    *(uint8_t*)0x7fff001fee5d = t871;
    *(uint8_t*)0x7fff001fee5c = t872;
    *(uint8_t*)0x7fff001fee5b = t873;
    *(uint8_t*)0x7fff001fee5a = t874;
    *(uint8_t*)0x7fff001fee59 = t875;
    *(uint64_t*)0x7fff001fee58 = v14616;

    // 0x14269bce3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x947c4232fe354d65;

    // 0x14269bd18: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14770;

    // 0x14269bd35: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v12770;

    // 0x14269bd3d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fee27 = t876;
    *(uint8_t*)0x7fff001fee26 = t877;
    *(uint8_t*)0x7fff001fee25 = t878;
    *(uint8_t*)0x7fff001fee24 = t879;
    *(uint8_t*)0x7fff001fee23 = t880;
    *(uint8_t*)0x7fff001fee22 = t881;
    *(uint8_t*)0x7fff001fee21 = t882;
    *(uint64_t*)0x7fff001fee20 = v14851;

    // 0x14269bd44: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee2f = t883;
    *(uint8_t*)0x7fff001fee2e = t884;
    *(uint8_t*)0x7fff001fee2d = t885;
    *(uint8_t*)0x7fff001fee2c = t886;
    *(uint8_t*)0x7fff001fee2b = t887;
    *(uint8_t*)0x7fff001fee2a = t888;
    *(uint8_t*)0x7fff001fee29 = t889;
    *(uint64_t*)0x7fff001fee28 = v14864;

    // 0x14269bd76: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee87 = t890;
    *(uint8_t*)0x7fff001fee86 = t891;
    *(uint8_t*)0x7fff001fee85 = t892;
    *(uint8_t*)0x7fff001fee84 = t893;
    *(uint8_t*)0x7fff001fee83 = t894;
    *(uint8_t*)0x7fff001fee82 = t895;
    *(uint8_t*)0x7fff001fee81 = t896;
    *(uint64_t*)0x7fff001fee80 = v14939;

    // 0x14269bd82: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee8f = t897;
    *(uint8_t*)0x7fff001fee8e = t898;
    *(uint8_t*)0x7fff001fee8d = t899;
    *(uint8_t*)0x7fff001fee8c = t900;
    *(uint8_t*)0x7fff001fee8b = t857;
    *(uint8_t*)0x7fff001fee8a = t858;
    *(uint8_t*)0x7fff001fee89 = t859;
    *(uint64_t*)0x7fff001fee88 = v14960;

    // 0x14269bdae: movzx edi, cl
    *(bytes<0>*)<sym> = t901;
    *(bytes<0>*)<sym> = t902;

    // 0x14269bdb1: and edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t903;

    // 0x14269be2a: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269be30: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xe718ca;

    // 0x14269be52: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v15152;

    // 0x14269be6f: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269be7d: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269be87: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x634f6f;

    // 0x14269be99: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t904;
    *(uint8_t*)0x7fff001fee76 = t905;
    *(uint8_t*)0x7fff001fee75 = t906;
    *(uint8_t*)0x7fff001fee74 = t907;
    *(uint8_t*)0x7fff001fee73 = t908;
    *(uint8_t*)0x7fff001fee72 = t909;
    *(uint8_t*)0x7fff001fee71 = t910;
    *(uint64_t*)0x7fff001fee70 = v15373;

    // 0x14269bea4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee6f = t911;
    *(uint8_t*)0x7fff001fee6e = t912;
    *(uint8_t*)0x7fff001fee6d = t913;
    *(uint8_t*)0x7fff001fee6c = t914;
    *(uint8_t*)0x7fff001fee6b = t915;
    *(uint8_t*)0x7fff001fee6a = t916;
    *(uint8_t*)0x7fff001fee69 = t917;
    *(uint64_t*)0x7fff001fee68 = v15386;

    // 0x14269beaf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v15399;

    // 0x14269bec8: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fedcf = t918;
    *(uint8_t*)0x7fff001fedce = t919;
    *(uint8_t*)0x7fff001fedcd = t920;
    *(uint8_t*)0x7fff001fedcc = t921;
    *(uint8_t*)0x7fff001fedcb = t922;
    *(uint8_t*)0x7fff001fedca = t923;
    *(uint8_t*)0x7fff001fedc9 = t924;
    *(uint64_t*)0x7fff001fedc8 = v15414;

    // 0x14269bf26: movzx r8d, al
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x14269bf2a: and r8d, 1
    *(bytes<0>*)<sym> = t927;

    // 0x14269c02c: mov edx, r13d
    *(bytes<0>*)<sym> = t928;

    // 0x14269c043: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001feebf = t929;
    *(uint8_t*)0x7fff001feebe = t930;
    *(uint8_t*)0x7fff001feebd = t931;
    *(uint8_t*)0x7fff001feebc = t932;
    *(uint8_t*)0x7fff001feebb = t933;
    *(uint8_t*)0x7fff001feeba = t934;
    *(uint8_t*)0x7fff001feeb9 = t935;
    *(uint64_t*)0x7fff001feeb8 = v15823;

    // 0x14269c047: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001feec7 = t936;
    *(uint8_t*)0x7fff001feec6 = t937;
    *(uint8_t*)0x7fff001feec5 = t938;
    *(uint8_t*)0x7fff001feec4 = t939;
    *(uint8_t*)0x7fff001feec3 = t940;
    *(uint8_t*)0x7fff001feec2 = t941;
    *(uint8_t*)0x7fff001feec1 = t942;
    *(uint64_t*)0x7fff001feec0 = v15512;

    // 0x14269c04c: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001fef67 = t943;
    *(uint8_t*)0x7fff001fef66 = t944;
    *(uint8_t*)0x7fff001fef65 = t945;
    *(uint8_t*)0x7fff001fef64 = t946;
    *(uint8_t*)0x7fff001fef63 = t947;
    *(uint8_t*)0x7fff001fef62 = t948;
    *(uint8_t*)0x7fff001fef61 = t949;
    *(uint64_t*)0x7fff001fef60 = v15670;

    // 0x14269c054: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fefaf = t950;
    *(uint8_t*)0x7fff001fefae = t951;
    *(uint8_t*)0x7fff001fefad = t952;
    *(uint8_t*)0x7fff001fefac = t953;
    *(uint8_t*)0x7fff001fefab = t954;
    *(uint8_t*)0x7fff001fefaa = t955;
    *(uint8_t*)0x7fff001fefa9 = t956;
    *(uint64_t*)0x7fff001fefa8 = v15775;

    // 0x14269c0a5: movzx eax, dl
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x14269c0b6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fefbf = t959;
    *(uint8_t*)0x7fff001fefbe = t960;
    *(uint8_t*)0x7fff001fefbd = t961;
    *(uint8_t*)0x7fff001fefbc = t962;
    *(uint8_t*)0x7fff001fefbb = t963;
    *(uint8_t*)0x7fff001fefba = t964;
    *(uint8_t*)0x7fff001fefb9 = t965;
    *(uint64_t*)0x7fff001fefb8 = v15965;

    // 0x14269c0c4: movzx eax, al
    *(bytes<0>*)<sym> = t966;
    *(bytes<0>*)<sym> = t967;

    // 0x14269c0c7: and eax, 1
    *(bytes<0>*)<sym> = t968;

    // 0x14269c0de: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001ff017 = t969;
    *(uint8_t*)0x7fff001ff016 = t970;
    *(uint8_t*)0x7fff001ff015 = t971;
    *(uint8_t*)0x7fff001ff014 = t972;
    *(uint8_t*)0x7fff001ff013 = t973;
    *(uint8_t*)0x7fff001ff012 = t974;
    *(uint8_t*)0x7fff001ff011 = t975;
    *(uint64_t*)0x7fff001ff010 = v16028;

    // 0x14269c0fb: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff02f = t976;
    *(uint8_t*)0x7fff001ff02e = t977;
    *(uint8_t*)0x7fff001ff02d = t978;
    *(uint8_t*)0x7fff001ff02c = t979;
    *(uint8_t*)0x7fff001ff02b = t980;
    *(uint8_t*)0x7fff001ff02a = t981;
    *(uint8_t*)0x7fff001ff029 = t982;
    *(uint64_t*)0x7fff001ff028 = v16063;

    // 0x14269c155: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff057 = t983;
    *(uint8_t*)0x7fff001ff056 = t984;
    *(uint8_t*)0x7fff001ff055 = t985;
    *(uint8_t*)0x7fff001ff054 = t986;
    *(uint8_t*)0x7fff001ff053 = t987;
    *(uint8_t*)0x7fff001ff052 = t988;
    *(uint8_t*)0x7fff001ff051 = t989;
    *(uint64_t*)0x7fff001ff050 = v16168;

    // 0x14269c16b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff05f = t990;
    *(uint8_t*)0x7fff001ff05e = t991;
    *(uint8_t*)0x7fff001ff05d = t992;
    *(uint8_t*)0x7fff001ff05c = t993;
    *(uint8_t*)0x7fff001ff05b = t994;
    *(uint8_t*)0x7fff001ff05a = t995;
    *(uint8_t*)0x7fff001ff059 = t996;
    *(uint64_t*)0x7fff001ff058 = v16189;

    // 0x140434441: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x43;
    *(uint8_t*)0x7fff001feeb1 = 0x44;
    *(uint64_t*)0x7fff001feeb0 = 0x140434446;
```
