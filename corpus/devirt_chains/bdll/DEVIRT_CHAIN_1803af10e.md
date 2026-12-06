# Devirtualized pseudocode — chain bdll_1803af10e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af10e` |
| seed | `0xddfa6798e36922df` |
| insns_emulated | `3582` |
| expected_insns | `1045` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7a9e26ed39487f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 6133 |
| stmts after lifting | 2444 |
| constant-only writes before fold | 1108 |
| constant-only writes after fold  | 1108 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0xa7a9e26ed394751e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xa7a9e26ed39487f4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v3203 * v3006)
    t4 = zext<?>(v3298)
    t5 = zext<?>(v3424)
    t6 = zext<?>(v3507)
    t7 = zext<?>(v3515)
    t8 = zext<?>(v3529)
    t9 = zext<?>(v3534)
   t10 = zext<?>(v3594)
   t11 = zext<?>(v3602)
   t12 = zext<?>(v3610)
   t13 = zext<?>(v3620)
   t14 = zext<?>(v3630)
   t15 = zext<?>(v3653)
   t16 = zext<?>(v3661)
   t17 = zext<?>(v3672)
   t18 = concat(0x0, (((~(v3689) & ~(v3693)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3714)
   t21 = zext<?>(v3725)
   t22 = zext<?>(v3733)
   t23 = zext<?>(v3742)
   t24 = zext<?>(v3751)
   t25 = zext<?>(v3759)
   t26 = zext<?>(v3767)
   t27 = zext<?>(v3777)
   t28 = zext<?>(v3785)
   t29 = zext<?>(v3793)
   t30 = concat(0x0, (((~(v3810) & ~(v3814)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3818)
   t32 = concat(0x0, ((v3839 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3843)
   t34 = zext<?>(v3851)
   t35 = concat(0x0, (((~(v3868) & ~(v3872)) == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3876)
   t37 = zext<?>(v3885)
   t38 = concat(0x0, ((v3906 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3910)
   t40 = zext<?>(v3918)
   t41 = zext<?>(v3926)
   t42 = zext<?>(v3935)
   t43 = zext<?>(v3944)
   t44 = zext<?>(v3953)
   t45 = zext<?>(v3962)
   t46 = zext<?>(v4017)
   t47 = zext<?>(v4071)
   t48 = zext<?>(v4080)
   t49 = zext<?>(v4089)
   t50 = (v4426 ^ v4422)
   t51 = (v4428 * v4422)
   t52 = (v4458 >> 0x32)
   t53 = (v4469 >> 0x20)
   t54 = zext<?>(v4478)
   t55 = (v4471 >> (zext<64>(extract<7:0>(v4462)) & 0x3f))
   t56 = (v4490 ^ v4488)
   t57 = (v4492 * v4488)
   t58 = (v4503 >> 0x32)
   t59 = (v4534 >> 0x20)
   t60 = zext<?>(v4543)
   t61 = (v4536 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t62 = (v4481 ^ v4435)
   t63 = (v4553 * v4422)
   t64 = (v4546 ^ v4499)
   t65 = (v4573 ^ v4571)
   t66 = (v4575 * v4571)
   t67 = (v4586 >> 0x32)
   t68 = (v4564 * v4488)
   t69 = (v4560 ^ v4597)
   t70 = (v4608 >> 0x20)
   t71 = zext<?>(v4617)
   t72 = (v4610 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t73 = (v4627 ^ v4601)
   t74 = (v4620 ^ v4582)
   t75 = (v4636 * v4571)
   t76 = (v4643 ^ v4597)
   t77 = (v4654 ^ v4647)
   t78 = (v4656 | v4629)
   t79 = concat(0x538dd98ba4a2ae, ((v4708 == 1) ? 0x1 : 0x0))
   t80 = (v4714 ^ v4712)
   t81 = (v4716 * v4712)
   t82 = (v4727 >> 0x32)
   t83 = (v4738 >> 0x20)
   t84 = zext<?>(v4747)
   t85 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t86 = (v4750 ^ v4723)
   t87 = (v4757 * v4712)
   t88 = concat(0x0, (0x1 & ((v4708 == 1) ? 0x1 : 0x0)))
   t89 = (v4764 ^ v4597)
   t90 = concat(0x0, ((v4797 == 1) ? 0x1 : 0x0))
   t91 = (v4805 ^ v4803)
   t92 = (v4807 * v4803)
   t93 = (v4818 >> 0x32)
   t94 = zext<?>(v4832)
   t95 = (v4835 >> 0x20)
   t96 = zext<?>(v4844)
   t97 = (v4837 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t98 = zext<?>(v4854)
   t99 = (v4847 ^ v4820)
  t100 = (v4875 * v4803)
  t101 = (v4882 ^ v4597)
  t102 = (v4912 - v4904)
  t103 = (v4926 ^ v4922)
  t104 = (v4928 * v4922)
  t105 = (v4958 >> 0x16)
  t106 = (v4969 + v4914)
  t107 = (v4979 >> 0x20)
  t108 = zext<?>(v4988)
  t109 = (v4981 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t110 = (v5000 ^ v4998)
  t111 = (v5002 * v4998)
  t112 = (v5013 >> 0x16)
  t113 = (v4971 * v4862)
  t114 = (v5024 + v4904)
  t115 = (v5036 >> 0x20)
  t116 = zext<?>(v5045)
  t117 = (v5038 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
  t118 = (v4991 ^ v4935)
  t119 = (v5055 * v4922)
  t120 = (v5048 ^ v5009)
  t121 = (v5066 * v4998)
  t122 = (v5090 - v5028)
  t123 = (v5073 ^ v5062)
  t124 = concat(0x0, ((v5141 == 1) ? 0x1 : 0x0))
  t125 = (v5147 ^ v5145)
  t126 = (v5149 * v5145)
  t127 = (v5160 >> 0x16)
  t128 = zext<?>(v5171)
  t129 = (v5179 >> 0x20)
  t130 = zext<?>(v5188)
  t131 = (v5181 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t132 = (v5191 ^ v5156)
  t133 = (v5198 * v5145)
  t134 = (v5205 ^ v5062)
  t135 = concat(0x0, ((v5231 == 1) ? 0x1 : 0x0))
  t136 = (v5237 ^ v5235)
  t137 = (v5239 * v5235)
  t138 = (v5250 >> 0x16)
  t139 = (v5261 >> 0x20)
  t140 = zext<?>(v5270)
  t141 = (v5263 >> (zext<64>(extract<7:0>(v5254)) & 0x3f))
  t142 = (v5273 ^ v5246)
  t143 = (v5280 * v5235)
  t144 = (v5287 ^ v5062)
  t145 = concat(0x0, ((v5313 == 1) ? 0x1 : 0x0))
  t146 = (v4924 ^ v5317)
  t147 = (v5319 * v5317)
  t148 = (v5330 >> 0x16)
  t149 = zext<?>(v5341)
  t150 = zext<?>(v5349)
  t151 = (v5370 >> 0x20)
  t152 = zext<?>(v5379)
  t153 = (v5372 >> (zext<64>(extract<7:0>(v5334)) & 0x3f))
  t154 = (v5382 ^ v5326)
  t155 = (v5389 * v5317)
  t156 = (v5396 ^ v5062)
  t157 = (v5407 - v5028)
  t158 = (v5476 - v5117)
  t159 = (v5523 + v5497)
  t160 = (v5525 * v5357)
  t161 = (v5484 + v5686)
  t162 = (v5701 + v5028)
  t163 = (v5711 - v5703)
  t164 = zext<?>(v5865)
  t165 = zext<?>(v5874)
  t166 = (v5961 - v5028)
  t167 = (v5963 - v5117)
  t168 = (v5971 - v5686)
  t169 = (v5979 - v5734)
  t170 = (v5995 + v5987)
  t171 = (v5703 + v2792)
  t172 = (v6005 + v5734)
  t173 = (v6021 + v6013)
  t174 = (v6056 * v6058)
  t175 = (v6064 * v6058)
  t176 = (v6070 * v6058)
  t177 = (v6078 - v6118)
  t178 = (v6134 * v6136)
  t179 = (v6142 - v6114)
  t180 = (v6150 - v6138)
  t181 = (v6138 + v6168)
  t182 = (v6172 + v6174)
  t183 = (v6126 - v6174)
  t184 = (v6192 - v6114)
  t185 = (v6200 - v6114)
  t186 = (v6208 - v6138)
  t187 = (v6216 - v6138)
  t188 = (v6224 - v6168)
  t189 = (v6232 - v6168)
  t190 = (v6240 * v6256)
  t191 = (v6176 + v6258)
  t192 = (v6184 - v6258)
  t193 = (v6248 - v6258)
  t194 = (v6262 + v6288)
  t195 = (v6278 - v6288)
  t196 = (v6367 | v6136)
  t197 = (v6392 - v6357)
  t198 = (v6394 + v6402)
  t199 = (v6385 | v6256)
  t200 = (v6412 * v6404)
  t201 = (v6425 - v6357)
  t202 = (v6427 - v6421)
  t203 = (v6435 + v6402)
  t204 = (v6404 - v6421)
  t205 = (v6421 + v6357)
  t206 = (v6451 - v6467)
  t207 = (v6459 + v6467)
  t208 = (v6489 + v6481)
  t209 = (v6562 * v6564)
  t210 = (v6570 * v6564)
  t211 = (v6576 * v6564)
  t212 = (v6564 - v6582)
  t213 = (v6566 - v6596)
  t214 = (v6584 - v6616)
  t215 = (v6632 - v6596)
  t216 = (v6634 - v6612)
  t217 = (v6572 - v6596)
  t218 = (v6650 - v6612)
  t219 = (v6578 - v6596)
  t220 = (v6666 - v6612)
  t221 = (v6682 - v6596)
  t222 = (v6684 - v6612)
  t223 = (v6612 + v6596)
  t224 = (v6642 * v6383)
  t225 = (v6658 - v6708)
  t226 = (v6674 - v6708)
  t227 = (v6692 - v6708)
  t228 = (v6624 - v6708)
  t229 = (v6700 + v6708)
  t230 = (v6720 - v6752)
  t231 = (v6728 - v6752)
  t232 = (v6736 - v6752)
  t233 = (v6744 + v6752)
  t234 = (v6756 * v6419)
  t235 = (v6764 - v6788)
  t236 = (v6772 - v6788)
  t237 = (v6780 + v6788)
  t238 = (v6800 - v6816)
  t239 = (v6808 + v6816)
  t240 = (v6956 * v6958)
  t241 = (v6964 * v6958)
  t242 = (v6958 - v6877)
  t243 = (v6989 + v6970)
  t244 = (v6991 * v6949)
  t245 = (v6949 * v6930)
  t246 = -(v7014)
  t247 = (v7018 - v6915)
  t248 = (v7026 + v6928)
  t249 = (v7068 - v7060)
  t250 = (v7078 + v7070)
  t251 = (v7080 * v6947)
  t252 = (v7107 - v7088)
  t253 = (v7138 - v7060)
  t254 = (v7140 - v7088)
  t255 = (v7148 - v7123)
  t256 = (v7164 + v7156)
  t257 = (v7256 * v7240)
  t258 = (v7287 - v6999)
  t259 = (v6960 + v7289)
  t260 = (v7308 - v6870)
  t261 = (v7264 - v7266)
  t262 = (v7375 + v7367)
  t263 = (v7428 * v7422)
  t264 = (v7445 - v7385)
  t265 = (v7466 + v7447)
  t266 = (v7468 * v7422)
  t267 = (v7422 | v5721)
  t268 = (v7498 + v7500)
  t269 = (v7502 - v7510)
  t270 = (v7512 * v7491)
  t271 = (v6930 - v7283)
  t272 = (v7531 - v7014)
  t273 = (v7539 * v7524)
  t274 = (v7014 + v6861)
  t275 = (v7551 + v7283)
  t276 = (v7567 + v7559)
  t277 = (v7569 + v7547)
  t278 = (v6966 + v7500)
  t279 = (v7598 - v7606)
  t280 = (v7616 + v7606)
  t281 = (v7608 - v7510)
  t282 = (v7618 + v7510)
  t283 = (v7626 - v7520)
  t284 = (v7634 + v7520)
  t285 = (v7658 + v7650)
  t286 = (v7804 - v7812)
  t287 = (v7814 - v7822)
  t288 = (v7824 - v7832)
  t289 = (v7844 + v7842)
  t290 = (v7854 + v7812)
  t291 = (v7862 + v7822)
  t292 = (v7870 + v7832)
  t293 = (v7886 + v7878)
  t294 = (v7929 - v7931)
  t295 = (v7941 + v7933)
  t296 = (v7933 - v7951)
  t297 = (v7965 + v7963)
  t298 = (v7979 + v7266)
  t299 = (v7987 + v7385)
  t300 = (v7995 + v7931)
  t301 = (v8003 + v7951)
  t302 = (v8027 + v8019)
  t303 = (v8029 + v6035)
  t304 = (v8271 * v8269)
  t305 = (v8277 >> 0x20)
  t306 = (v8286 >> 0x3c)
  t307 = (v8279 >> (zext<64>(extract<7:0>(v8288)) & 0x3f))
  t308 = (v8295 ^ v8273)
  t309 = (v8306 * v8269)
  t310 = (v8315 ^ v8253)
  t311 = (v8313 * v8319)
  t312 = (v8304 ^ v8253)
  t313 = (v8349 ^ v8345)
  t314 = (v8302 * v8319)
  t315 = (v8261 ^ v8253)
  t316 = (v8367 ^ v8363)
  t317 = (v8259 * v8319)
  t318 = (v8381 ^ v8257)
  t319 = (v8267 * v8319)
  t320 = -(v8392)
  t321 = (v8408 * v8319)
  t322 = -(v8410)
  t323 = (v8426 * v8319)
  t324 = -(v8428)
  t325 = (v8265 * v8319)
  t326 = -(v8444)
  t327 = (v8263 * v8319)
  t328 = (v8464 - v8460)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2247)
  t386 = extract<55:48>(v2247)
  t387 = extract<47:40>(v2247)
  t388 = extract<39:32>(v2247)
  t389 = extract<31:24>(v2247)
  t390 = extract<23:16>(v2247)
  t391 = extract<15:8>(v2247)
  t392 = extract<63:56>(v2058)
  t393 = extract<55:48>(v2058)
  t394 = extract<47:40>(v2058)
  t395 = extract<39:32>(v2058)
  t396 = extract<31:24>(v2058)
  t397 = extract<23:16>(v2058)
  t398 = extract<15:8>(v2058)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2805)
  t414 = extract<55:48>(v2805)
  t415 = extract<47:40>(v2805)
  t416 = extract<39:32>(v2805)
  t417 = extract<31:24>(v2805)
  t418 = extract<23:16>(v2805)
  t419 = extract<15:8>(v2805)
  t420 = extract<63:56>(v2993)
  t421 = extract<55:48>(v2993)
  t422 = extract<47:40>(v2993)
  t423 = extract<39:32>(v2993)
  t424 = extract<31:24>(v2993)
  t425 = extract<23:16>(v2993)
  t426 = extract<15:8>(v2993)
  t427 = extract<63:56>(v3006)
  t428 = extract<55:48>(v3006)
  t429 = extract<47:40>(v3006)
  t430 = extract<39:32>(v3006)
  t431 = extract<31:24>(v3006)
  t432 = extract<23:16>(v3006)
  t433 = extract<15:8>(v3006)
  t434 = extract<63:56>(v3032)
  t435 = extract<55:48>(v3032)
  t436 = extract<47:40>(v3032)
  t437 = extract<39:32>(v3032)
  t438 = extract<31:24>(v3032)
  t439 = extract<23:16>(v3032)
  t440 = extract<15:8>(v3032)
  t441 = extract<63:56>(v3045)
  t442 = extract<55:48>(v3045)
  t443 = extract<47:40>(v3045)
  t444 = extract<39:32>(v3045)
  t445 = extract<31:24>(v3045)
  t446 = extract<23:16>(v3045)
  t447 = extract<15:8>(v3045)
  t448 = extract<63:56>(v3058)
  t449 = extract<55:48>(v3058)
  t450 = extract<47:40>(v3058)
  t451 = extract<39:32>(v3058)
  t452 = extract<31:24>(v3058)
  t453 = extract<23:16>(v3058)
  t454 = extract<15:8>(v3058)
  t455 = extract<63:56>(v3071)
  t456 = extract<55:48>(v3071)
  t457 = extract<47:40>(v3071)
  t458 = extract<39:32>(v3071)
  t459 = extract<31:24>(v3071)
  t460 = extract<23:16>(v3071)
  t461 = extract<15:8>(v3071)
  t462 = extract<63:56>(v3086)
  t463 = extract<55:48>(v3086)
  t464 = extract<47:40>(v3086)
  t465 = extract<39:32>(v3086)
  t466 = extract<31:24>(v3086)
  t467 = extract<23:16>(v3086)
  t468 = extract<15:8>(v3086)
  t469 = extract<63:56>(v3205)
  t470 = extract<55:48>(v3205)
  t471 = extract<47:40>(v3205)
  t472 = extract<39:32>(v3205)
  t473 = extract<31:24>(v3205)
  t474 = extract<23:16>(v3205)
  t475 = extract<15:8>(v3205)
  t476 = extract<7:0>(v3205)
  t477 = extract<31:0>(v3205)
  t478 = (v3424 & v3298)
  t479 = extract<31:0>((v3508 * 0x2))
  t480 = extract<31:0>((v3425 + v3299))
  t481 = (v3529 - v3515)
  t482 = (v3424 & 0x7ff)
  t483 = (v3529 & 0x7ff)
  t484 = (v3534 & 0x7ff)
  t485 = (v3424 >> 0xb)
  t486 = (v3620 & 0x7ff)
  t487 = extract<63:56>(v3299)
  t488 = extract<55:48>(v3299)
  t489 = extract<47:40>(v3299)
  t490 = extract<39:32>(v3299)
  t491 = (v3298 >> 0xb)
  t492 = (v3620 + v3653)
  t493 = (v3507 >> 0xa)
  t494 = (extract<15:0>(v3594) - extract<15:0>(v3602))
  t495 = (extract<15:0>(v3610) - extract<15:0>(v3602))
  t496 = (v3661 + extract<31:0>(v3695))
  t497 = (v3714 & 0x7ff)
  t498 = (v3714 - v3672)
  t499 = (v3733 - extract<31:0>(v3712))
  t500 = (0x7ff & v3742)
  t501 = (v3742 << 0xb)
  t502 = (v3759 | v3610)
  t503 = (v3298 >> 0x16)
  t504 = (v3424 >> 0x16)
  t505 = (v3507 >> 0x15)
  t506 = (extract<15:0>(v3630) - extract<15:0>(v3725))
  t507 = (v3653 + extract<31:0>(v3695))
  t508 = (v3818 & 0x7ff)
  t509 = (extract<31:0>(v3841) & extract<31:0>(v3695))
  t510 = (v3843 | extract<31:0>(v3816))
  t511 = (extract<15:0>(v3751) - extract<15:0>(v3725))
  t512 = (v3672 + extract<31:0>(v3712))
  t513 = -(v3876)
  t514 = (v3885 & 0x7ff)
  t515 = (extract<31:0>(v3908) & extract<31:0>(v3712))
  t516 = (v3910 | extract<31:0>(v3874))
  t517 = (v3918 + v3793)
  t518 = (v3785 + v3777)
  t519 = (v3935 + v3851)
  t520 = (v3944 - v3926)
  t521 = (v3953 << 0x16)
  t522 = (v3767 & 0x3fffff)
  t523 = (v4017 - 0x227dd4a3)
  t524 = (v3962 + v4071)
  t525 = (v4080 + 0x72bc5f58)
  t526 = extract<63:56>(v4280)
  t527 = extract<55:48>(v4280)
  t528 = extract<47:40>(v4280)
  t529 = extract<39:32>(v4280)
  t530 = extract<31:24>(v4089)
  t531 = extract<23:16>(v4089)
  t532 = extract<15:8>(v4089)
  t533 = extract<31:0>(v4462)
  t534 = extract<31:0>(v4507)
  t535 = extract<31:0>(v4590)
  t536 = extract<31:0>(v4731)
  t537 = (v4775 - v4782)
  t538 = (0x1 & ((v4708 == 1) ? 0x1 : 0x0))
  t539 = zext<?>(v4831)
  t540 = extract<31:0>(v4824)
  t541 = (extract<31:0>(v4801) & v4832)
  t542 = extract<63:56>(v4855)
  t543 = extract<55:48>(v4855)
  t544 = extract<47:40>(v4855)
  t545 = extract<39:32>(v4855)
  t546 = extract<31:24>(v4854)
  t547 = extract<23:16>(v4854)
  t548 = extract<15:8>(v4854)
  t549 = extract<63:56>(v4886)
  t550 = extract<55:48>(v4886)
  t551 = extract<47:40>(v4886)
  t552 = extract<39:32>(v4886)
  t553 = extract<31:24>(v4886)
  t554 = extract<23:16>(v4886)
  t555 = extract<15:8>(v4886)
  t556 = extract<31:0>(v4962)
  t557 = extract<31:0>(v5017)
  t558 = (v5119 - v5126)
  t559 = (extract<31:0>(v5143) & 0x1)
  t560 = extract<31:0>(v5164)
  t561 = (v5209 - v5216)
  t562 = extract<31:0>(v5254)
  t563 = (v5291 - v5298)
  t564 = (extract<31:0>(v5315) & extract<31:0>(v5233))
  t565 = (v5341 & v5171)
  t566 = extract<63:56>(v5350)
  t567 = extract<55:48>(v5350)
  t568 = extract<47:40>(v5350)
  t569 = extract<39:32>(v5350)
  t570 = extract<31:24>(v5349)
  t571 = extract<23:16>(v5349)
  t572 = extract<15:8>(v5349)
  t573 = extract<31:0>(v5334)
  t574 = extract<63:56>(v5400)
  t575 = extract<55:48>(v5400)
  t576 = extract<47:40>(v5400)
  t577 = extract<39:32>(v5400)
  t578 = extract<31:24>(v5400)
  t579 = extract<23:16>(v5400)
  t580 = extract<15:8>(v5400)
  t581 = extract<63:56>(v5117)
  t582 = extract<55:48>(v5117)
  t583 = extract<47:40>(v5117)
  t584 = extract<39:32>(v5117)
  t585 = extract<31:24>(v5117)
  t586 = extract<23:16>(v5117)
  t587 = extract<15:8>(v5117)
  t588 = (0x227dd4a3 + v4089)
  t589 = (v5865 + 0x8d43a0a8)
  t590 = extract<31:24>(v5874)
  t591 = extract<23:16>(v5874)
  t592 = extract<15:8>(v5874)
  t593 = extract<7:0>(v5874)
  t594 = extract<63:56>(v6035)
  t595 = extract<55:48>(v6035)
  t596 = extract<47:40>(v6035)
  t597 = extract<39:32>(v6035)
  t598 = extract<31:24>(v6035)
  t599 = extract<23:16>(v6035)
  t600 = extract<15:8>(v6035)
  t601 = extract<63:56>(v6043)
  t602 = extract<55:48>(v6043)
  t603 = extract<47:40>(v6043)
  t604 = extract<39:32>(v6043)
  t605 = extract<31:24>(v6043)
  t606 = extract<23:16>(v6043)
  t607 = extract<15:8>(v6043)
  t608 = extract<63:56>(v6314)
  t609 = extract<55:48>(v6314)
  t610 = extract<47:40>(v6314)
  t611 = extract<39:32>(v6314)
  t612 = extract<31:24>(v6314)
  t613 = extract<23:16>(v6314)
  t614 = extract<15:8>(v6314)
  t615 = extract<63:56>(v6505)
  t616 = extract<55:48>(v6505)
  t617 = extract<47:40>(v6505)
  t618 = extract<39:32>(v6505)
  t619 = extract<31:24>(v6505)
  t620 = extract<23:16>(v6505)
  t621 = extract<15:8>(v6505)
  t622 = extract<63:56>(v6840)
  t623 = extract<55:48>(v6840)
  t624 = extract<47:40>(v6840)
  t625 = extract<39:32>(v6840)
  t626 = extract<31:24>(v6840)
  t627 = extract<23:16>(v6840)
  t628 = extract<15:8>(v6840)
  t629 = extract<63:56>(v6970)
  t630 = extract<55:48>(v6970)
  t631 = extract<47:40>(v6970)
  t632 = extract<39:32>(v6970)
  t633 = extract<31:24>(v6970)
  t634 = extract<23:16>(v6970)
  t635 = extract<15:8>(v6970)
  t636 = extract<63:56>(v6999)
  t637 = extract<55:48>(v6999)
  t638 = extract<47:40>(v6999)
  t639 = extract<39:32>(v6999)
  t640 = extract<31:24>(v6999)
  t641 = extract<23:16>(v6999)
  t642 = extract<15:8>(v6999)
  t643 = extract<63:56>(v7088)
  t644 = extract<55:48>(v7088)
  t645 = extract<47:40>(v7088)
  t646 = extract<39:32>(v7088)
  t647 = extract<31:24>(v7088)
  t648 = extract<23:16>(v7088)
  t649 = extract<15:8>(v7088)
  t650 = extract<63:56>(v7123)
  t651 = extract<55:48>(v7123)
  t652 = extract<47:40>(v7123)
  t653 = extract<39:32>(v7123)
  t654 = extract<31:24>(v7123)
  t655 = extract<23:16>(v7123)
  t656 = extract<15:8>(v7123)
  t657 = extract<63:56>(v7166)
  t658 = extract<55:48>(v7166)
  t659 = extract<47:40>(v7166)
  t660 = extract<39:32>(v7166)
  t661 = extract<31:24>(v7166)
  t662 = extract<23:16>(v7166)
  t663 = extract<15:8>(v7166)
  t664 = extract<63:56>(v7266)
  t665 = extract<55:48>(v7266)
  t666 = extract<47:40>(v7266)
  t667 = extract<39:32>(v7266)
  t668 = extract<31:24>(v7266)
  t669 = extract<23:16>(v7266)
  t670 = extract<15:8>(v7266)
  t671 = extract<63:56>(v7289)
  t672 = extract<55:48>(v7289)
  t673 = extract<47:40>(v7289)
  t674 = extract<39:32>(v7289)
  t675 = extract<31:24>(v7289)
  t676 = extract<23:16>(v7289)
  t677 = extract<15:8>(v7289)
  t678 = extract<63:56>(v7324)
  t679 = extract<55:48>(v7324)
  t680 = extract<47:40>(v7324)
  t681 = extract<39:32>(v7324)
  t682 = extract<31:24>(v7324)
  t683 = extract<23:16>(v7324)
  t684 = extract<15:8>(v7324)
  t685 = extract<63:56>(v7385)
  t686 = extract<55:48>(v7385)
  t687 = extract<47:40>(v7385)
  t688 = extract<39:32>(v7385)
  t689 = extract<31:24>(v7385)
  t690 = extract<23:16>(v7385)
  t691 = extract<15:8>(v7385)
  t692 = extract<63:56>(v7430)
  t693 = extract<55:48>(v7430)
  t694 = extract<47:40>(v7430)
  t695 = extract<39:32>(v7430)
  t696 = extract<31:24>(v7430)
  t697 = extract<23:16>(v7430)
  t698 = extract<15:8>(v7430)
  t699 = extract<63:56>(v7447)
  t700 = extract<55:48>(v7447)
  t701 = extract<47:40>(v7447)
  t702 = extract<39:32>(v7447)
  t703 = extract<31:24>(v7447)
  t704 = extract<23:16>(v7447)
  t705 = extract<15:8>(v7447)
  t706 = extract<63:56>(v7476)
  t707 = extract<55:48>(v7476)
  t708 = extract<47:40>(v7476)
  t709 = extract<39:32>(v7476)
  t710 = extract<31:24>(v7476)
  t711 = extract<23:16>(v7476)
  t712 = extract<15:8>(v7476)
  t713 = extract<63:56>(v7577)
  t714 = extract<55:48>(v7577)
  t715 = extract<47:40>(v7577)
  t716 = extract<39:32>(v7577)
  t717 = extract<31:24>(v7577)
  t718 = extract<23:16>(v7577)
  t719 = extract<15:8>(v7577)
  t720 = extract<63:56>(v7674)
  t721 = extract<55:48>(v7674)
  t722 = extract<47:40>(v7674)
  t723 = extract<39:32>(v7674)
  t724 = extract<31:24>(v7674)
  t725 = extract<23:16>(v7674)
  t726 = extract<15:8>(v7674)
  t727 = extract<63:56>(v7900)
  t728 = extract<55:48>(v7900)
  t729 = extract<47:40>(v7900)
  t730 = extract<39:32>(v7900)
  t731 = extract<31:24>(v7900)
  t732 = extract<23:16>(v7900)
  t733 = extract<15:8>(v7900)
  t734 = extract<63:56>(v8093)
  t735 = extract<55:48>(v8093)
  t736 = extract<47:40>(v8093)
  t737 = extract<39:32>(v8093)
  t738 = extract<31:24>(v8093)
  t739 = extract<23:16>(v8093)
  t740 = extract<15:8>(v8093)
  t741 = extract<63:56>(v8097)
  t742 = extract<55:48>(v8097)
  t743 = extract<47:40>(v8097)
  t744 = extract<39:32>(v8097)
  t745 = extract<31:24>(v8097)
  t746 = extract<23:16>(v8097)
  t747 = extract<15:8>(v8097)
  t748 = extract<63:56>(v8117)
  t749 = extract<55:48>(v8117)
  t750 = extract<47:40>(v8117)
  t751 = extract<39:32>(v8117)
  t752 = extract<31:24>(v8117)
  t753 = extract<23:16>(v8117)
  t754 = extract<15:8>(v8117)
  t755 = extract<63:56>(v8113)
  t756 = extract<55:48>(v8113)
  t757 = extract<47:40>(v8113)
  t758 = extract<39:32>(v8113)
  t759 = extract<31:24>(v8113)
  t760 = extract<23:16>(v8113)
  t761 = extract<15:8>(v8113)
  t762 = extract<63:56>(v8071)
  t763 = extract<55:48>(v8071)
  t764 = extract<47:40>(v8071)
  t765 = extract<39:32>(v8071)
  t766 = extract<31:24>(v8071)
  t767 = extract<23:16>(v8071)
  t768 = extract<15:8>(v8071)
  t769 = extract<63:56>(v8127)
  t770 = extract<55:48>(v8127)
  t771 = extract<47:40>(v8127)
  t772 = extract<39:32>(v8127)
  t773 = extract<31:24>(v8127)
  t774 = extract<23:16>(v8127)
  t775 = extract<15:8>(v8127)
  t776 = extract<63:56>(v8105)
  t777 = extract<55:48>(v8105)
  t778 = extract<47:40>(v8105)
  t779 = extract<39:32>(v8105)
  t780 = extract<31:24>(v8105)
  t781 = extract<23:16>(v8105)
  t782 = extract<15:8>(v8105)
  t783 = extract<63:56>(v8255)
  t784 = extract<55:48>(v8255)
  t785 = extract<47:40>(v8255)
  t786 = extract<39:32>(v8255)
  t787 = extract<31:24>(v8255)
  t788 = extract<23:16>(v8255)
  t789 = extract<15:8>(v8255)
  t790 = extract<7:0>(v8466)
  t791 = (0x2 * extract<7:0>(v8466))
  t792 = (0x3 * extract<7:0>(v8466))
  t793 = (0x4 * extract<7:0>(v8466))
  t794 = (0x5 * extract<7:0>(v8466))
  t795 = (0x6 * extract<7:0>(v8466))
  t796 = (0x7 * extract<7:0>(v8466))
  t797 = (0x8 * extract<7:0>(v8466))
  t798 = (0x9 * extract<7:0>(v8466))
  t799 = (0xa * extract<7:0>(v8466))
  t800 = (0xb * extract<7:0>(v8466))
  t801 = (0xc * extract<7:0>(v8466))
  t802 = (0xd * extract<7:0>(v8466))
  t803 = (0xe * extract<7:0>(v8466))
  t804 = (0xf * extract<7:0>(v8466))
  t805 = (0x10 * extract<7:0>(v8466))
  t806 = (0x11 * extract<7:0>(v8466))
  t807 = (0x12 * extract<7:0>(v8466))
  t808 = (0x13 * extract<7:0>(v8466))
  t809 = (0x14 * extract<7:0>(v8466))
  t810 = (0x15 * extract<7:0>(v8466))
  t811 = (0x16 * extract<7:0>(v8466))
  t812 = (0x17 * extract<7:0>(v8466))
  t813 = (0x18 * extract<7:0>(v8466))
  t814 = (0x19 * extract<7:0>(v8466))
  t815 = (0x1a * extract<7:0>(v8466))
  t816 = (0x1b * extract<7:0>(v8466))
  t817 = (0x1c * extract<7:0>(v8466))
  t818 = (0x1d * extract<7:0>(v8466))
  t819 = (0x1e * extract<7:0>(v8466))
  t820 = (0x1f * extract<7:0>(v8466))
  t821 = (0x20 * extract<7:0>(v8466))
  t822 = (0x21 * extract<7:0>(v8466))
  t823 = (0x22 * extract<7:0>(v8466))
  t824 = (0x23 * extract<7:0>(v8466))
  t825 = (0x24 * extract<7:0>(v8466))
  t826 = (0x25 * extract<7:0>(v8466))
  t827 = (0x26 * extract<7:0>(v8466))
  t828 = (0x27 * extract<7:0>(v8466))
  t829 = (0x28 * extract<7:0>(v8466))
  t830 = (0x29 * extract<7:0>(v8466))
  t831 = (0x2a * extract<7:0>(v8466))
  t832 = (0x2b * extract<7:0>(v8466))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c2505: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811dfb56: mov rbp, rsp
    rbp = v2770;

    // 0x1811dfb60: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811dfb6b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811dfb77: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1811dfb7f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1811dfba1: setb bl
    rbx = t1;

    // 0x1811dfbc8: mov rcx, rax
    rcx = v2868;

    // 0x1811dfbdb: imul rdx, r15
    rdx = v2888;

    // 0x1811dfc19: mov r11, rdi
    r11 = v2965;

    // 0x1811dfc20: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1811dfc2c: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1811dfc35: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x1811dfc50: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1811dfc5f: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1811dfc6b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1811dfc7a: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1811dfc86: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x1811dfc8e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1811dfcbb: mov rsi, rax
    rsi = v2868;

    // 0x1811dfcce: or bl, r11b
    rbx = t2;

    // 0x1811dfcd4: imul rdi, rsi
    rdi = v3139;

    // 0x1811dfd05: imul rbx, r9
    rbx = t3;

    // 0x1811dfd1d: mov r8, r10
    r8 = v2820;

    // 0x1811dfd41: imul rdi, rax
    rdi = v3195;

    // 0x1811dfd5c: mov edi, dword ptr [rcx + rsi]
    rdi = t4;

    // 0x1811dfd70: mov rdx, r13
    rdx = v3084;

    // 0x1811dfd7d: mov rbx, r13
    rbx = v3084;

    // 0x1811dfd8e: or rbx, rsi
    rbx = v3325;

    // 0x1811dfd98: mov rcx, rsi
    rcx = v3371;

    // 0x1811dfd9e: imul rcx, rax
    rcx = v3375;

    // 0x1811dfdaf: mov rdx, r14
    rdx = v2818;

    // 0x1811dfdc5: mov r10d, dword ptr [rcx + rbx]
    r10 = t5;

    // 0x1811dfdc9: imul rax, r15
    rax = v3416;

    // 0x1811dfdcd: mov r15, rsi
    r15 = v3371;

    // 0x1811dfdd6: imul rbx, qword ptr [rbp - 8]
    rbx = v3441;

    // 0x1811dfdf3: mov r9d, r10d
    r9 = t5;

    // 0x1811dfdf6: and r9d, edi
    r9 = t6;

    // 0x1811dfdf9: lea eax, [rax + r9*2]
    rax = t7;

    // 0x1811dfe04: lea r12d, [r10 + rdi]
    r12 = t8;

    // 0x1811dfe08: mov esi, r12d
    rsi = t8;

    // 0x1811dfe0b: sub r12d, eax
    r12 = t9;

    // 0x1811dfe11: imul rbx, r11
    rbx = v3543;

    // 0x1811dfe1c: mov r14, r8
    r14 = v3230;

    // 0x1811dfe24: mov r11, rax
    r11 = v3570;

    // 0x1811dfe33: mov r8d, r10d
    r8 = t5;

    // 0x1811dfe36: and r8d, ecx
    r8 = t10;

    // 0x1811dfe39: and esi, ecx
    rsi = t11;

    // 0x1811dfe3b: and r12d, ecx
    r12 = t12;

    // 0x1811dfe3e: mov r15d, r10d
    r15 = t5;

    // 0x1811dfe41: shr r15d, 0xb
    r15 = t13;

    // 0x1811dfe45: mov ebx, r15d
    rbx = t13;

    // 0x1811dfe48: and ebx, ecx
    rbx = t14;

    // 0x1811dfe4a: mov rax, rdi
    rax = v3299;

    // 0x1811dfe51: mov r13d, eax
    r13 = t4;

    // 0x1811dfe54: shr r13d, 0xb
    r13 = t15;

    // 0x1811dfe58: add r15d, r13d
    r15 = t16;

    // 0x1811dfe5b: mov edx, r9d
    rdx = t6;

    // 0x1811dfe5e: shr edx, 0xa
    rdx = t17;

    // 0x1811dfe67: seta dil
    rdi = t18;

    // 0x1811dfe72: seta r8b
    r8 = t19;

    // 0x1811dfe76: add r15d, edi
    r15 = t20;

    // 0x1811dfe79: mov esi, r15d
    rsi = t20;

    // 0x1811dfe7c: and esi, ecx
    rsi = t21;

    // 0x1811dfe7e: sub r15d, edx
    r15 = t22;

    // 0x1811dfe81: sub r15d, r8d
    r15 = t23;

    // 0x1811dfe84: and ecx, r15d
    rcx = t24;

    // 0x1811dfe87: shl r15d, 0xb
    r15 = t25;

    // 0x1811dfe8b: or r15d, r12d
    r15 = t26;

    // 0x1811dfe8e: mov r12d, eax
    r12 = t4;

    // 0x1811dfe91: shr r12d, 0x16
    r12 = t27;

    // 0x1811dfe95: shr r10d, 0x16
    r10 = t28;

    // 0x1811dfe99: shr r9d, 0x15
    r9 = t29;

    // 0x1811dfea2: seta al
    rax = t30;

    // 0x1811dfea5: add r13d, edi
    r13 = t31;

    // 0x1811dfeb1: sete bl
    rbx = t32;

    // 0x1811dfeb4: and ebx, edi
    rbx = t33;

    // 0x1811dfeb6: or ebx, eax
    rbx = t34;

    // 0x1811dfebd: seta al
    rax = t35;

    // 0x1811dfec0: add edx, r8d
    rdx = t36;

    // 0x1811dfec3: neg edx
    rdx = t37;

    // 0x1811dfecd: sete cl
    rcx = t38;

    // 0x1811dfed0: and ecx, r8d
    rcx = t39;

    // 0x1811dfed3: or ecx, eax
    rcx = t40;

    // 0x1811dfed5: add ecx, r9d
    rcx = t41;

    // 0x1811dfed8: add r10d, r12d
    r10 = t42;

    // 0x1811dfedb: add r10d, ebx
    r10 = t43;

    // 0x1811dfede: sub r10d, ecx
    r10 = t44;

    // 0x1811dfee1: shl r10d, 0x16
    r10 = t45;

    // 0x1811dfeef: mov r8, qword ptr [rbp - 0x18]
    r8 = v3114;

    // 0x1811dfef3: mov rdi, r8
    rdi = v3972;

    // 0x1811dfef6: xor rdi, rsi
    rdi = v3970;

    // 0x1811dff00: mov r13, r14
    r13 = v3568;

    // 0x1811dff07: mov rdx, rdi
    rdx = v3983;

    // 0x1811dff0f: and r15d, 0x3fffff
    r15 = t46;

    // 0x1811dff16: mov r12, rdi
    r12 = v3983;

    // 0x1811dff2c: mov r9, r8
    r9 = v3972;

    // 0x1811dff2f: mov r14, r8
    r14 = v3972;

    // 0x1811dff32: xor r9, rbx
    r9 = v4043;

    // 0x1811dff39: mov rdx, r9
    rdx = v4056;

    // 0x1811dff41: sub r15d, r11d
    r15 = t47;

    // 0x1811dff44: add r10d, r15d
    r10 = t48;

    // 0x1811dff47: add r10d, 0x72bc5f58
    r10 = t49;

    // 0x1811dff4e: mov r8, r9
    r8 = v4056;

    // 0x1811dff5a: xor r12, rdi
    r12 = v3983;

    // 0x1811dff61: xor r8, r9
    r8 = v4056;

    // 0x1811dff6e: mov rdi, r14
    rdi = v4047;

    // 0x1811dff71: xor rdi, rsi
    rdi = v4134;

    // 0x1811dff78: mov rdx, rdi
    rdx = v4145;

    // 0x1811dff84: mov r9, rdi
    r9 = v4145;

    // 0x1811dffa4: mov rdi, r14
    rdi = v4047;

    // 0x1811dffa7: xor rdi, rsi
    rdi = v4200;

    // 0x1811dffae: mov rdx, rdi
    rdx = v4211;

    // 0x1811dffc3: mov r9, rdi
    r9 = v4211;

    // 0x1811dffcf: xor r9, rdi
    r9 = v4211;

    // 0x1811dffe6: imul r10d, dword ptr [rbp - 8]
    r10 = t49;

    // 0x1811e001a: mov rdi, r14
    rdi = v4047;

    // 0x1811e001d: xor rdi, rsi
    rdi = v4339;

    // 0x1811e0024: mov rdx, rdi
    rdx = v4350;

    // 0x1811e002c: mov rax, rdi
    rax = v4350;

    // 0x1811e0054: mov r8, rdx
    r8 = v4418;

    // 0x1811e0061: mov r11, qword ptr [rbp - 0x10]
    r11 = v3086;

    // 0x1811e0065: mov rdi, r11
    rdi = v4424;

    // 0x1811e0068: xor rdi, rsi
    rdi = t50;

    // 0x1811e006b: imul rdi, rsi
    rdi = t51;

    // 0x1811e006f: mov r14, r13
    r14 = v3989;

    // 0x1811e0079: mov rdx, rdi
    rdx = v4435;

    // 0x1811e007e: shr rdx, cl
    rdx = t52;

    // 0x1811e0081: mov r12, rdi
    r12 = v4435;

    // 0x1811e0084: shr r12, 0x20
    r12 = t53;

    // 0x1811e0088: mov ecx, edx
    rcx = t54;

    // 0x1811e008a: shr r12, cl
    r12 = t55;

    // 0x1811e0097: mov r9, r11
    r9 = v4424;

    // 0x1811e009a: xor r9, rbx
    r9 = t56;

    // 0x1811e009d: imul r9, rbx
    r9 = t57;

    // 0x1811e00a1: mov rdx, r9
    rdx = v4499;

    // 0x1811e00a6: shr rdx, cl
    rdx = t58;

    // 0x1811e00ac: mov r10, r8
    r10 = v4514;

    // 0x1811e00b3: mov r8, r9
    r8 = v4499;

    // 0x1811e00b6: shr r8, 0x20
    r8 = t59;

    // 0x1811e00ba: mov ecx, edx
    rcx = t60;

    // 0x1811e00bc: shr r8, cl
    r8 = t61;

    // 0x1811e00bf: xor r12, rdi
    r12 = t62;

    // 0x1811e00c2: imul r12, rsi
    r12 = t63;

    // 0x1811e00c6: xor r8, r9
    r8 = t64;

    // 0x1811e00d3: mov rdi, r11
    rdi = v4424;

    // 0x1811e00d6: xor rdi, rsi
    rdi = t65;

    // 0x1811e00d9: imul rdi, rsi
    rdi = t66;

    // 0x1811e00dd: mov rdx, rdi
    rdx = v4582;

    // 0x1811e00e2: shr rdx, cl
    rdx = t67;

    // 0x1811e00e5: imul r8, rbx
    r8 = t68;

    // 0x1811e00e9: xor r12, r8
    r12 = t69;

    // 0x1811e00ec: mov r9, rdi
    r9 = v4582;

    // 0x1811e00ef: shr r9, 0x20
    r9 = t70;

    // 0x1811e00f3: mov ecx, edx
    rcx = t71;

    // 0x1811e00f5: shr r9, cl
    r9 = t72;

    // 0x1811e0102: xor rcx, r12
    rcx = t73;

    // 0x1811e0105: xor r9, rdi
    r9 = t74;

    // 0x1811e0108: imul r9, rsi
    r9 = t75;

    // 0x1811e010c: xor r9, r8
    r9 = t76;

    // 0x1811e0119: xor rdx, r9
    rdx = t77;

    // 0x1811e0123: mov r10, qword ptr [rbp - 0x48]
    r10 = v2864;

    // 0x1811e0138: sub r13, r15
    r13 = v4689;

    // 0x1811e013b: imul r13, rsi
    r13 = v4691;

    // 0x1811e013f: or rdx, rcx
    rdx = t78;

    // 0x1811e0142: sete bl
    rbx = t79;

    // 0x1811e014f: mov rdi, r11
    rdi = v4424;

    // 0x1811e0152: xor rdi, rsi
    rdi = t80;

    // 0x1811e0155: imul rdi, rsi
    rdi = t81;

    // 0x1811e0159: mov rdx, rdi
    rdx = v4723;

    // 0x1811e015e: shr rdx, cl
    rdx = t82;

    // 0x1811e0161: mov r9, rdi
    r9 = v4723;

    // 0x1811e0164: shr r9, 0x20
    r9 = t83;

    // 0x1811e0168: mov ecx, edx
    rcx = t84;

    // 0x1811e016a: shr r9, cl
    r9 = t85;

    // 0x1811e016d: xor r9, rdi
    r9 = t86;

    // 0x1811e0170: imul r9, rsi
    r9 = t87;

    // 0x1811e0174: and r10b, bl
    r10 = t88;

    // 0x1811e0177: xor r9, r8
    r9 = t89;

    // 0x1811e0189: sete dl
    rdx = t90;

    // 0x1811e018c: mov r9, rdx
    r9 = v4799;

    // 0x1811e0199: mov rcx, r11
    rcx = v4424;

    // 0x1811e019c: xor rcx, rsi
    rcx = t91;

    // 0x1811e019f: imul rcx, rsi
    rcx = t92;

    // 0x1811e01a3: mov rdx, rcx
    rdx = v4814;

    // 0x1811e01a6: mov r11, rcx
    r11 = v4814;

    // 0x1811e01ab: shr rdx, cl
    rdx = t93;

    // 0x1811e01ae: movzx eax, r10b
    rax = t94;

    // 0x1811e01b2: mov rdi, r11
    rdi = v4820;

    // 0x1811e01b5: shr rdi, 0x20
    rdi = t95;

    // 0x1811e01b9: mov ecx, edx
    rcx = t96;

    // 0x1811e01bb: shr rdi, cl
    rdi = t97;

    // 0x1811e01be: and r9d, eax
    r9 = t98;

    // 0x1811e01c1: mov rbx, r9
    rbx = v4855;

    // 0x1811e01cb: xor rdi, r11
    rdi = t99;

    // 0x1811e01ce: imul rdi, rsi
    rdi = t100;

    // 0x1811e01d2: xor rdi, r8
    rdi = t101;

    // 0x1811e01dc: add r13, r15
    r13 = v4699;

    // 0x1811e01df: mov r8, rdi
    r8 = v4886;

    // 0x1811e01e2: sub r8, r13
    r8 = t102;

    // 0x1811e01ef: mov r11, qword ptr [rbp - 0x58]
    r11 = v3299;

    // 0x1811e01f3: mov rdi, r11
    rdi = v4924;

    // 0x1811e01f6: xor rdi, rsi
    rdi = t103;

    // 0x1811e01f9: imul rdi, rsi
    rdi = t104;

    // 0x1811e01fd: mov r15, r14
    r15 = v4439;

    // 0x1811e0207: mov rdx, rdi
    rdx = v4935;

    // 0x1811e020c: shr rdx, cl
    rdx = t105;

    // 0x1811e0219: add r14, r8
    r14 = t106;

    // 0x1811e021c: mov r8, rdi
    r8 = v4935;

    // 0x1811e021f: shr r8, 0x20
    r8 = t107;

    // 0x1811e0223: mov ecx, edx
    rcx = t108;

    // 0x1811e0225: shr r8, cl
    r8 = t109;

    // 0x1811e0232: mov r10, r11
    r10 = v4924;

    // 0x1811e0235: xor r10, r9
    r10 = t110;

    // 0x1811e0238: imul r10, r9
    r10 = t111;

    // 0x1811e023c: mov rdx, r10
    rdx = v5009;

    // 0x1811e0241: shr rdx, cl
    rdx = t112;

    // 0x1811e0244: imul r14, rbx
    r14 = t113;

    // 0x1811e0248: add r14, r13
    r14 = t114;

    // 0x1811e024b: mov rbx, r10
    rbx = v5009;

    // 0x1811e024e: shr rbx, 0x20
    rbx = t115;

    // 0x1811e0252: mov ecx, edx
    rcx = t116;

    // 0x1811e0254: shr rbx, cl
    rbx = t117;

    // 0x1811e0257: xor r8, rdi
    r8 = t118;

    // 0x1811e025a: imul r8, rsi
    r8 = t119;

    // 0x1811e025e: xor rbx, r10
    rbx = t120;

    // 0x1811e0261: imul rbx, r9
    rbx = t121;

    // 0x1811e0265: mov r10, qword ptr [rbp - 8]
    r10 = v2965;

    // 0x1811e026f: mov r12, r15
    r12 = v4939;

    // 0x1811e027c: sub rdx, r14
    rdx = t122;

    // 0x1811e0286: imul rdx, rcx
    rdx = v5092;

    // 0x1811e028a: mov r13, rdx
    r13 = v5113;

    // 0x1811e028d: xor rbx, r8
    rbx = t123;

    // 0x1811e029f: sete dil
    rdi = t124;

    // 0x1811e02ad: mov r9, r11
    r9 = v4924;

    // 0x1811e02b0: xor r9, rsi
    r9 = t125;

    // 0x1811e02b3: imul r9, rsi
    r9 = t126;

    // 0x1811e02b7: mov rdx, r9
    rdx = v5156;

    // 0x1811e02bc: shr rdx, cl
    rdx = t127;

    // 0x1811e02bf: and edi, r10d
    rdi = t128;

    // 0x1811e02c2: mov r10, r9
    r10 = v5156;

    // 0x1811e02c5: shr r10, 0x20
    r10 = t129;

    // 0x1811e02c9: mov ecx, edx
    rcx = t130;

    // 0x1811e02cb: shr r10, cl
    r10 = t131;

    // 0x1811e02ce: xor r10, r9
    r10 = t132;

    // 0x1811e02d1: imul r10, rsi
    r10 = t133;

    // 0x1811e02d5: xor r10, r8
    r10 = t134;

    // 0x1811e02e7: sete sil
    rsi = t135;

    // 0x1811e02f5: mov r10, r11
    r10 = v4924;

    // 0x1811e02f8: xor r10, r9
    r10 = t136;

    // 0x1811e02fb: imul r10, r9
    r10 = t137;

    // 0x1811e02ff: mov rdx, r10
    rdx = v5246;

    // 0x1811e0304: shr rdx, cl
    rdx = t138;

    // 0x1811e0307: mov rbx, r10
    rbx = v5246;

    // 0x1811e030a: shr rbx, 0x20
    rbx = t139;

    // 0x1811e030e: mov ecx, edx
    rcx = t140;

    // 0x1811e0310: shr rbx, cl
    rbx = t141;

    // 0x1811e0313: xor rbx, r10
    rbx = t142;

    // 0x1811e0316: imul rbx, r9
    rbx = t143;

    // 0x1811e031a: xor rbx, r8
    rbx = t144;

    // 0x1811e032d: sete r10b
    r10 = t145;

    // 0x1811e033b: xor r11, r9
    r11 = t146;

    // 0x1811e033e: imul r11, r9
    r11 = t147;

    // 0x1811e0342: mov rdx, r11
    rdx = v5326;

    // 0x1811e0347: shr rdx, cl
    rdx = t148;

    // 0x1811e034a: and r10d, esi
    r10 = t149;

    // 0x1811e034d: and r10d, edi
    r10 = t150;

    // 0x1811e0350: mov rdi, r10
    rdi = v5350;

    // 0x1811e0357: mov rax, r11
    rax = v5326;

    // 0x1811e035a: shr rax, 0x20
    rax = t151;

    // 0x1811e035e: mov ecx, edx
    rcx = t152;

    // 0x1811e0360: shr rax, cl
    rax = t153;

    // 0x1811e0363: xor rax, r11
    rax = t154;

    // 0x1811e0366: imul rax, r9
    rax = t155;

    // 0x1811e036a: xor rax, r8
    rax = t156;

    // 0x1811e036d: mov r10, rax
    r10 = v5400;

    // 0x1811e037e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3084;

    // 0x1811e0385: mov r9, r15
    r9 = v5422;

    // 0x1811e0388: xor r9, rsi
    r9 = v5420;

    // 0x1811e039d: mov rdx, r9
    rdx = v5433;

    // 0x1811e03a5: sub r10, r14
    r10 = t157;

    // 0x1811e03a8: mov r11, r13
    r11 = v5117;

    // 0x1811e03b2: sub r10, r13
    r10 = t158;

    // 0x1811e03b5: mov r8, r9
    r8 = v5433;

    // 0x1811e03cb: add r13, r10
    r13 = t159;

    // 0x1811e03db: mov r10, r15
    r10 = v5422;

    // 0x1811e03de: xor r10, r9
    r10 = v5540;

    // 0x1811e03e5: mov rdx, r10
    rdx = v5551;

    // 0x1811e03f1: mov rsi, r10
    rsi = v5551;

    // 0x1811e0411: mov r10, r15
    r10 = v5422;

    // 0x1811e0414: xor r10, r9
    r10 = v5606;

    // 0x1811e041b: mov rdx, r10
    rdx = v5617;

    // 0x1811e0430: mov rsi, r10
    rsi = v5617;

    // 0x1811e0453: imul r13, rdi
    r13 = t160;

    // 0x1811e045a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3234;

    // 0x1811e0461: lea rsi, [r11 + r13]
    rsi = t161;

    // 0x1811e0465: add rsi, r14
    rsi = t162;

    // 0x1811e0472: sub r10, rsi
    r10 = t163;

    // 0x1811e047c: imul r10, rdx
    r10 = v5713;

    // 0x1811e0490: mov rdx, r15
    rdx = v5422;

    // 0x1811e0493: xor rdx, r11
    rdx = v5747;

    // 0x1811e049a: mov r9, rdx
    r9 = v5758;

    // 0x1811e04a2: mov r12, rdx
    r12 = v5758;

    // 0x1811e04ce: mov r12, rdx
    r12 = v5833;

    // 0x1811e04db: xor r15, rdi
    r15 = v5837;

    // 0x1811e04e2: mov rdx, r15
    rdx = v5846;

    // 0x1811e04ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v3570;

    // 0x1811e04f1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4280;

    // 0x1811e04f8: add eax, ecx
    rax = t164;

    // 0x1811e04fa: add eax, 0x8d43a0a8
    rax = t165;

    // 0x1811e04ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3453;

    // 0x1811e0503: mov r11, qword ptr [rbp - 0x60]
    r11 = v3551;

    // 0x1811e050b: mov r11, r15
    r11 = v5846;

    // 0x1811e052f: mov rax, r11
    rax = v5943;

    // 0x1811e0532: sub rax, r14
    rax = t166;

    // 0x1811e0535: sub rax, qword ptr [rbp - 0xc8]
    rax = t167;

    // 0x1811e053c: sub rax, r13
    rax = t168;

    // 0x1811e053f: sub rax, r10
    rax = t169;

    // 0x1811e054c: add rcx, rax
    rcx = t170;

    // 0x1811e054f: add rsi, qword ptr [rbp - 0xc0]
    rsi = t171;

    // 0x1811e0556: add rsi, r10
    rsi = t172;

    // 0x1811e0563: add rax, rsi
    rax = t173;

    // 0x1811e056a: add rax, rcx
    rax = v6023;

    // 0x1811e056d: mov r13, rax
    r13 = v6035;

    // 0x1811e057e: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2805;

    // 0x1811e0585: imul rax, rsi
    rax = t174;

    // 0x1811e0593: imul rcx, rsi
    rcx = t175;

    // 0x1811e05a1: imul rdx, rsi
    rdx = t176;

    // 0x1811e05a5: mov r11, qword ptr [rbp - 0x18]
    r11 = v3114;

    // 0x1811e05a9: sub rsi, r11
    rsi = v6058;

    // 0x1811e05ac: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4514;

    // 0x1811e05b0: mov rdi, rbx
    rdi = v6086;

    // 0x1811e05b7: add r11, rdi
    r11 = v6090;

    // 0x1811e05c4: sub r8, r11
    r8 = v6102;

    // 0x1811e05c7: mov r14, qword ptr [rbp - 0x20]
    r14 = v4671;

    // 0x1811e05cb: imul r8, r14
    r8 = v6104;

    // 0x1811e05cf: add rdi, r8
    rdi = v6114;

    // 0x1811e05d2: sub rsi, rdi
    rsi = t177;

    // 0x1811e05d5: mov rdi, rsi
    rdi = v6126;

    // 0x1811e05d8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4855;

    // 0x1811e05df: imul rdi, r15
    rdi = t178;

    // 0x1811e05e3: sub rax, r11
    rax = v6060;

    // 0x1811e05e6: sub rax, r8
    rax = t179;

    // 0x1811e05e9: sub rax, rdi
    rax = t180;

    // 0x1811e05ec: mov r12, qword ptr [rbp - 0x10]
    r12 = v5100;

    // 0x1811e05f0: imul rax, r12
    rax = v6158;

    // 0x1811e05f4: lea r9, [r11 + r8]
    r9 = v6114;

    // 0x1811e05f8: lea r10, [rdi + rax]
    r10 = t181;

    // 0x1811e05fc: add r9, r10
    r9 = t182;

    // 0x1811e05ff: sub rsi, r10
    rsi = t183;

    // 0x1811e0602: sub rcx, r11
    rcx = v6066;

    // 0x1811e0605: sub rdx, r11
    rdx = v6072;

    // 0x1811e0608: sub rcx, r8
    rcx = t184;

    // 0x1811e060b: sub rdx, r8
    rdx = t185;

    // 0x1811e060e: sub rcx, rdi
    rcx = t186;

    // 0x1811e0611: sub rdx, rdi
    rdx = t187;

    // 0x1811e0614: sub rcx, rax
    rcx = t188;

    // 0x1811e0617: sub rdx, rax
    rdx = t189;

    // 0x1811e061a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5350;

    // 0x1811e061e: imul rcx, rdi
    rcx = t190;

    // 0x1811e0622: add r9, rcx
    r9 = t191;

    // 0x1811e0625: sub rsi, rcx
    rsi = t192;

    // 0x1811e0628: sub rdx, rcx
    rdx = t193;

    // 0x1811e062b: mov r11, qword ptr [rbp - 8]
    r11 = v5721;

    // 0x1811e062f: imul rsi, r11
    rsi = v6270;

    // 0x1811e0633: add r9, rsi
    r9 = t194;

    // 0x1811e0636: sub rdx, rsi
    rdx = t195;

    // 0x1811e0639: mov r8, qword ptr [rbp - 0x38]
    r8 = v5914;

    // 0x1811e0641: add rdx, r9
    rdx = v6292;

    // 0x1811e0644: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x1811e065c: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5088;

    // 0x1811e066d: mov rcx, r14
    rcx = v6112;

    // 0x1811e0673: mov r10, r12
    r10 = v6166;

    // 0x1811e0676: or rcx, r15
    rcx = t196;

    // 0x1811e0679: mov r14, r15
    r14 = v6136;

    // 0x1811e067c: or rcx, rbx
    rcx = v6376;

    // 0x1811e067f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2993;

    // 0x1811e0683: sub rsi, rax
    rsi = t197;

    // 0x1811e0690: add rsi, rdx
    rsi = t198;

    // 0x1811e0693: or rcx, rdi
    rcx = t199;

    // 0x1811e0696: mov r12, rdi
    r12 = v6256;

    // 0x1811e0699: imul rcx, rsi
    rcx = t200;

    // 0x1811e069d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3071;

    // 0x1811e06a1: sub rdi, rax
    rdi = t201;

    // 0x1811e06a4: sub rdi, rcx
    rdi = t202;

    // 0x1811e06a7: add rdi, rdx
    rdi = t203;

    // 0x1811e06aa: sub rsi, rcx
    rsi = t204;

    // 0x1811e06ad: add rcx, rax
    rcx = t205;

    // 0x1811e06b0: imul rdi, r11
    rdi = v6443;

    // 0x1811e06b4: mov rbx, r11
    rbx = v6286;

    // 0x1811e06b7: sub rsi, rdi
    rsi = t206;

    // 0x1811e06ba: add rcx, rdi
    rcx = t207;

    // 0x1811e06c7: add rax, rcx
    rax = t208;

    // 0x1811e06ce: mov r15, r8
    r15 = v6308;

    // 0x1811e06d1: add rax, rsi
    rax = v6491;

    // 0x1811e06d8: mov r11, r9
    r11 = v6322;

    // 0x1811e06e5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4514;

    // 0x1811e070d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3006;

    // 0x1811e0711: imul rax, rcx
    rax = t209;

    // 0x1811e071f: imul rsi, rcx
    rsi = t210;

    // 0x1811e072d: imul rdx, rcx
    rdx = t211;

    // 0x1811e0731: mov r8, qword ptr [rbp - 0x90]
    r8 = v3058;

    // 0x1811e0738: sub rcx, r8
    rcx = t212;

    // 0x1811e073f: add r8, rdi
    r8 = v6582;

    // 0x1811e0742: sub rax, r8
    rax = t213;

    // 0x1811e0745: imul rax, qword ptr [rbp - 0x20]
    rax = v6604;

    // 0x1811e074a: add rdi, rax
    rdi = v6612;

    // 0x1811e074d: sub rcx, rdi
    rcx = t214;

    // 0x1811e0750: mov r9, qword ptr [rbp - 0x88]
    r9 = v3205;

    // 0x1811e0757: sub r9, r8
    r9 = t215;

    // 0x1811e075a: sub r9, rax
    r9 = t216;

    // 0x1811e075d: sub rsi, r8
    rsi = t217;

    // 0x1811e0760: sub rsi, rax
    rsi = t218;

    // 0x1811e0763: sub rdx, r8
    rdx = t219;

    // 0x1811e0766: sub rdx, rax
    rdx = t220;

    // 0x1811e0769: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3032;

    // 0x1811e0770: sub rdi, r8
    rdi = t221;

    // 0x1811e0773: sub rdi, rax
    rdi = t222;

    // 0x1811e0776: add rax, r8
    rax = t223;

    // 0x1811e0779: imul r9, r14
    r9 = t224;

    // 0x1811e077d: sub rsi, r9
    rsi = t225;

    // 0x1811e0780: sub rdx, r9
    rdx = t226;

    // 0x1811e0783: sub rdi, r9
    rdi = t227;

    // 0x1811e0786: sub rcx, r9
    rcx = t228;

    // 0x1811e0789: add rax, r9
    rax = t229;

    // 0x1811e078c: imul rsi, r10
    rsi = v6712;

    // 0x1811e0790: sub rdx, rsi
    rdx = t230;

    // 0x1811e0793: sub rdi, rsi
    rdi = t231;

    // 0x1811e0796: sub rcx, rsi
    rcx = t232;

    // 0x1811e0799: add rax, rsi
    rax = t233;

    // 0x1811e079c: imul rdx, r12
    rdx = t234;

    // 0x1811e07a0: sub rdi, rdx
    rdi = t235;

    // 0x1811e07a3: sub rcx, rdx
    rcx = t236;

    // 0x1811e07a6: add rax, rdx
    rax = t237;

    // 0x1811e07a9: imul rdi, rbx
    rdi = v6792;

    // 0x1811e07ad: sub rcx, rdi
    rcx = t238;

    // 0x1811e07b0: add rax, rdi
    rax = t239;

    // 0x1811e07b7: add rax, rcx
    rax = v6828;

    // 0x1811e07db: mov rdx, rcx
    rdx = v6870;

    // 0x1811e07f5: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3019;

    // 0x1811e0803: mov rdi, rsi
    rdi = v6861;

    // 0x1811e0822: mov rsi, r14
    rsi = v6383;

    // 0x1811e0825: or r15, r14
    r15 = v6383;

    // 0x1811e0832: mov r14, qword ptr [rbp - 0x40]
    r14 = v3045;

    // 0x1811e0836: imul r13, r14
    r13 = t240;

    // 0x1811e0844: imul r9, r14
    r9 = t241;

    // 0x1811e0848: sub r14, rdx
    r14 = t242;

    // 0x1811e085c: add rcx, r14
    rcx = t243;

    // 0x1811e085f: imul rcx, r15
    rcx = t244;

    // 0x1811e0867: imul r15, r11
    r15 = t245;

    // 0x1811e086b: sub r12, r15
    r12 = t246;

    // 0x1811e086e: sub r12, rdi
    r12 = t247;

    // 0x1811e0871: add r12, rax
    r12 = t248;

    // 0x1811e087e: mov rax, qword ptr [rbp - 0x70]
    rax = v4295;

    // 0x1811e0885: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4671;

    // 0x1811e0889: imul r8, rdx
    r8 = v7046;

    // 0x1811e0890: mov rax, qword ptr [rbp - 0xf8]
    rax = v4886;

    // 0x1811e0897: sub rax, r8
    rax = t249;

    // 0x1811e08a4: add rcx, rax
    rcx = t250;

    // 0x1811e08a7: imul rcx, rsi
    rcx = t251;

    // 0x1811e08b2: mov r14, rsi
    r14 = v6947;

    // 0x1811e08c2: sub rsi, rcx
    rsi = t252;

    // 0x1811e08c5: imul rsi, r10
    rsi = v7115;

    // 0x1811e08d0: mov rax, qword ptr [rbp - 0x58]
    rax = v5400;

    // 0x1811e08d4: sub rax, r8
    rax = t253;

    // 0x1811e08d7: sub rax, rcx
    rax = t254;

    // 0x1811e08da: sub rax, rsi
    rax = t255;

    // 0x1811e08e7: add rcx, rax
    rcx = t256;

    // 0x1811e08f8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6547;

    // 0x1811e08fc: add rbx, rcx
    rbx = v7185;

    // 0x1811e08ff: mov rax, rdx
    rax = v7054;

    // 0x1811e0902: imul rbx, rdx
    rbx = v7189;

    // 0x1811e0906: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3099;

    // 0x1811e0931: add rsi, rdx
    rsi = v7228;

    // 0x1811e0934: mov r10, r14
    r10 = v7103;

    // 0x1811e094b: mov r14, rcx
    r14 = v7246;

    // 0x1811e094e: imul rax, r10
    rax = t257;

    // 0x1811e0959: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5100;

    // 0x1811e095d: imul r12, rcx
    r12 = v7034;

    // 0x1811e096b: sub r10, qword ptr [rbp - 0x40]
    r10 = t258;

    // 0x1811e0973: add r13, r10
    r13 = t259;

    // 0x1811e0976: sub r13, qword ptr [rbp - 0x28]
    r13 = t260;

    // 0x1811e097a: imul r13, rcx
    r13 = v7316;

    // 0x1811e098c: mov r13, rdi
    r13 = v7203;

    // 0x1811e0993: sub rdx, rsi
    rdx = v7228;

    // 0x1811e0996: add r10, rdx
    r10 = v7347;

    // 0x1811e099d: sub r14, rax
    r14 = t261;

    // 0x1811e09aa: add rax, r14
    rax = t262;

    // 0x1811e09ad: imul rax, rcx
    rax = v7377;

    // 0x1811e09c3: sub rdx, r10
    rdx = v7347;

    // 0x1811e09c6: add rdi, rdx
    rdi = v7406;

    // 0x1811e09c9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5350;

    // 0x1811e09d1: mov r13, qword ptr [rbp - 0x18]
    r13 = v7166;

    // 0x1811e09d5: imul r13, rcx
    r13 = t263;

    // 0x1811e09dd: mov rax, r14
    rax = v7367;

    // 0x1811e09e0: sub rax, qword ptr [rbp - 0x20]
    rax = t264;

    // 0x1811e09f2: add r14, rax
    r14 = t265;

    // 0x1811e09f5: imul r14, rcx
    r14 = t266;

    // 0x1811e09fd: or rcx, qword ptr [rbp - 8]
    rcx = t267;

    // 0x1811e0a01: mov rax, qword ptr [rbp - 0x88]
    rax = v6970;

    // 0x1811e0a08: mov r14, qword ptr [rbp - 0x78]
    r14 = v7289;

    // 0x1811e0a0c: add rax, r14
    rax = t268;

    // 0x1811e0a0f: mov r13, qword ptr [rbp - 0x70]
    r13 = v7324;

    // 0x1811e0a13: sub rax, r13
    rax = t269;

    // 0x1811e0a16: imul rax, rcx
    rax = t270;

    // 0x1811e0a1a: or rcx, qword ptr [rbp - 0x38]
    rcx = v7491;

    // 0x1811e0a1e: sub r11, r12
    r11 = t271;

    // 0x1811e0a21: sub r11, r15
    r11 = t272;

    // 0x1811e0a24: imul r11, rcx
    r11 = t273;

    // 0x1811e0a28: add r15, qword ptr [rbp - 0x90]
    r15 = t274;

    // 0x1811e0a2f: add r15, r12
    r15 = t275;

    // 0x1811e0a3c: add rcx, r15
    rcx = t276;

    // 0x1811e0a3f: add rcx, r11
    rcx = t277;

    // 0x1811e0a42: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1811e0a51: add r9, r14
    r9 = t278;

    // 0x1811e0a54: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6870;

    // 0x1811e0a58: sub r9, rcx
    r9 = t279;

    // 0x1811e0a5b: mov r11, qword ptr [rbp - 0x40]
    r11 = v6999;

    // 0x1811e0a5f: add r11, rcx
    r11 = t280;

    // 0x1811e0a62: sub r9, r13
    r9 = t281;

    // 0x1811e0a65: add r11, r13
    r11 = t282;

    // 0x1811e0a68: sub r9, rax
    r9 = t283;

    // 0x1811e0a6b: add r11, rax
    r11 = t284;

    // 0x1811e0a78: add rcx, r11
    rcx = t285;

    // 0x1811e0a7b: mov r11, qword ptr [rbp - 0x38]
    r11 = v5914;

    // 0x1811e0a83: add rcx, r9
    rcx = v7660;

    // 0x1811e0a9d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3099;

    // 0x1811e0aa4: add rcx, rax
    rcx = v7699;

    // 0x1811e0ab5: add rsi, rcx
    rsi = v7701;

    // 0x1811e0ab8: add rsi, r10
    rsi = v7363;

    // 0x1811e0abb: sub rdx, rdi
    rdx = v7406;

    // 0x1811e0abe: add rsi, rdi
    rsi = v7424;

    // 0x1811e0ac1: add r9, rdx
    r9 = v7731;

    // 0x1811e0ac4: mov r10, qword ptr [rbp - 8]
    r10 = v5721;

    // 0x1811e0acc: sub r9, rdx
    r9 = v7747;

    // 0x1811e0acf: add rsi, rdx
    rsi = v7757;

    // 0x1811e0ad2: mov rdx, r11
    rdx = v7668;

    // 0x1811e0ad9: add rsi, r9
    rsi = v7779;

    // 0x1811e0ae4: mov rax, qword ptr [rbp - 0x60]
    rax = v5943;

    // 0x1811e0aeb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7088;

    // 0x1811e0af2: sub rax, r9
    rax = t286;

    // 0x1811e0af5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7123;

    // 0x1811e0afc: sub rax, rsi
    rax = t287;

    // 0x1811e0aff: mov r11, qword ptr [rbp - 0x18]
    r11 = v7430;

    // 0x1811e0b03: sub rax, r11
    rax = t288;

    // 0x1811e0b06: mov rcx, rax
    rcx = v7834;

    // 0x1811e0b13: add rax, rcx
    rax = t289;

    // 0x1811e0b1d: add r8, r9
    r8 = t290;

    // 0x1811e0b20: add r8, rsi
    r8 = t291;

    // 0x1811e0b23: add r8, r11
    r8 = t292;

    // 0x1811e0b30: add rcx, r8
    rcx = t293;

    // 0x1811e0b37: add rcx, rax
    rcx = v7888;

    // 0x1811e0b42: mov r8, qword ptr [rbp - 0x68]
    r8 = v6530;

    // 0x1811e0b46: add r8, qword ptr [rbp - 0x110]
    r8 = v2980;

    // 0x1811e0b4d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7447;

    // 0x1811e0b51: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7476;

    // 0x1811e0b55: sub rcx, rdi
    rcx = t294;

    // 0x1811e0b62: add rax, rcx
    rax = t295;

    // 0x1811e0b65: imul rax, r10
    rax = v7943;

    // 0x1811e0b69: sub rcx, rax
    rcx = t296;

    // 0x1811e0b6c: mov rsi, rcx
    rsi = v7955;

    // 0x1811e0b79: add rcx, rsi
    rcx = t297;

    // 0x1811e0b83: add rbx, qword ptr [rbp - 0x98]
    rbx = t298;

    // 0x1811e0b8a: add rbx, qword ptr [rbp - 0x20]
    rbx = t299;

    // 0x1811e0b8e: add rbx, rdi
    rbx = t300;

    // 0x1811e0b91: add rbx, rax
    rbx = t301;

    // 0x1811e0b94: add rbx, rcx
    rbx = v8011;

    // 0x1811e0ba1: add rax, rbx
    rax = t302;

    // 0x1811e0ba4: add rax, qword ptr [rbp - 0x50]
    rax = t303;

    // 0x1811e0baf: pop rbp
    rbp = v2057;

    // 0x180403873: mov rsp, r12
    rsp = v7585;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6314;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6505;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6840;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7577;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7674;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7783;

    // 0x180185c29: mov r15, rdx
    r15 = v8087;

    // 0x180185c2c: mov r8, rcx
    r8 = v8085;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v8253;

    // 0x180185c78: imul rax, rdx
    rax = t304;

    // 0x180185c7c: mov rbp, rax
    rbp = v8273;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t305;

    // 0x180185c83: mov rcx, rax
    rcx = v8273;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t306;

    // 0x180185c8a: shr rbp, cl
    rbp = t307;

    // 0x180185ca1: xor rbp, rax
    rbp = t308;

    // 0x180185cae: imul rbp, rdx
    rbp = t309;

    // 0x180185cb2: xor rbp, r15
    rbp = t310;

    // 0x180185e2a: imul rax, rbp
    rax = t311;

    // 0x180185e2e: xor r14, r15
    r14 = t312;

    // 0x180185e31: xor r14, rax
    r14 = t313;

    // 0x180185e34: imul rsi, rbp
    rsi = t314;

    // 0x180185e38: xor rbx, r15
    rbx = t315;

    // 0x180185e3b: xor rbx, rsi
    rbx = t316;

    // 0x180185e3e: imul rdi, rbp
    rdi = t317;

    // 0x180185e42: xor rdi, r10
    rdi = t318;

    // 0x180185e45: imul r12, rbp
    r12 = t319;

    // 0x180185e50: neg r12
    r12 = t320;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t321;

    // 0x180185e6c: neg rax
    rax = t322;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t323;

    // 0x180185e88: neg rax
    rax = t324;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t325;

    // 0x180185e9a: neg r13
    r13 = t326;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t327;

    // 0x180185eac: sub rax, r9
    rax = t328;

    // 0x180185eaf: mov r8, r14
    r8 = v8356;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee7f = t336;
    *(uint8_t*)0x7fff001fee7e = t337;
    *(uint8_t*)0x7fff001fee7d = t338;
    *(uint8_t*)0x7fff001fee7c = t339;
    *(uint8_t*)0x7fff001fee7b = t340;
    *(uint8_t*)0x7fff001fee7a = t341;
    *(uint8_t*)0x7fff001fee79 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001feebf = t350;
    *(uint8_t*)0x7fff001feebe = t351;
    *(uint8_t*)0x7fff001feebd = t352;
    *(uint8_t*)0x7fff001feebc = t353;
    *(uint8_t*)0x7fff001feebb = t354;
    *(uint8_t*)0x7fff001feeba = t355;
    *(uint8_t*)0x7fff001feeb9 = t356;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t357;
    *(uint8_t*)0x7fff001feec6 = t358;
    *(uint8_t*)0x7fff001feec5 = t359;
    *(uint8_t*)0x7fff001feec4 = t360;
    *(uint8_t*)0x7fff001feec3 = t361;
    *(uint8_t*)0x7fff001feec2 = t362;
    *(uint8_t*)0x7fff001feec1 = t363;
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
    *(uint8_t*)0x7fff001feee7 = t364;
    *(uint8_t*)0x7fff001feee6 = t365;
    *(uint8_t*)0x7fff001feee5 = t366;
    *(uint8_t*)0x7fff001feee4 = t367;
    *(uint8_t*)0x7fff001feee3 = t368;
    *(uint8_t*)0x7fff001feee2 = t369;
    *(uint8_t*)0x7fff001feee1 = t370;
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
    *(uint8_t*)0x7fff001feeff = t371;
    *(uint8_t*)0x7fff001feefe = t372;
    *(uint8_t*)0x7fff001feefd = t373;
    *(uint8_t*)0x7fff001feefc = t374;
    *(uint8_t*)0x7fff001feefb = t375;
    *(uint8_t*)0x7fff001feefa = t376;
    *(uint8_t*)0x7fff001feef9 = t377;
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
    *(uint8_t*)0x7fff001fef0f = t378;
    *(uint8_t*)0x7fff001fef0e = t379;
    *(uint8_t*)0x7fff001fef0d = t380;
    *(uint8_t*)0x7fff001fef0c = t381;
    *(uint8_t*)0x7fff001fef0b = t382;
    *(uint8_t*)0x7fff001fef0a = t383;
    *(uint8_t*)0x7fff001fef09 = t384;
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
    *(uint8_t*)0x7fff001fef37 = t385;
    *(uint8_t*)0x7fff001fef36 = t386;
    *(uint8_t*)0x7fff001fef35 = t387;
    *(uint8_t*)0x7fff001fef34 = t388;
    *(uint8_t*)0x7fff001fef33 = t389;
    *(uint8_t*)0x7fff001fef32 = t390;
    *(uint8_t*)0x7fff001fef31 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t399;
    *(uint8_t*)0x7fff001fef7e = t400;
    *(uint8_t*)0x7fff001fef7d = t401;
    *(uint8_t*)0x7fff001fef7c = t402;
    *(uint8_t*)0x7fff001fef7b = t403;
    *(uint8_t*)0x7fff001fef7a = t404;
    *(uint8_t*)0x7fff001fef79 = t405;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t406;
    *(uint8_t*)0x7fff001fefbe = t407;
    *(uint8_t*)0x7fff001fefbd = t408;
    *(uint8_t*)0x7fff001fefbc = t409;
    *(uint8_t*)0x7fff001fefbb = t410;
    *(uint8_t*)0x7fff001fefba = t411;
    *(uint8_t*)0x7fff001fefb9 = t412;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803af125: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c2516: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c2527: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811dfb55: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811dfb64: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x87;
    *(uint8_t*)0x7fff001fed76 = 0x2a;
    *(uint8_t*)0x7fff001fed75 = 0xa5;
    *(uint8_t*)0x7fff001fed74 = 0xb2;
    *(uint8_t*)0x7fff001fed73 = 0x2b;
    *(uint8_t*)0x7fff001fed72 = 0xe3;
    *(uint8_t*)0x7fff001fed71 = 0xab;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1811dfb70: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t413;
    *(uint8_t*)0x7fff001fed2e = t414;
    *(uint8_t*)0x7fff001fed2d = t415;
    *(uint8_t*)0x7fff001fed2c = t416;
    *(uint8_t*)0x7fff001fed2b = t417;
    *(uint8_t*)0x7fff001fed2a = t418;
    *(uint8_t*)0x7fff001fed29 = t419;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1811dfb9e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7c06edf2074d8a51;

    // 0x1811dfbb7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7c06edf2074d8a52;

    // 0x1811dfbdf: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2864;

    // 0x1811dfc00: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5fe2a461c40a012d;

    // 0x1811dfc12: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x5fe2a461c40a012e;

    // 0x1811dfc1c: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2965;

    // 0x1811dfc25: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2980;

    // 0x1811dfc31: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t420;
    *(uint8_t*)0x7fff001fedce = t421;
    *(uint8_t*)0x7fff001fedcd = t422;
    *(uint8_t*)0x7fff001fedcc = t423;
    *(uint8_t*)0x7fff001fedcb = t424;
    *(uint8_t*)0x7fff001fedca = t425;
    *(uint8_t*)0x7fff001fedc9 = t426;
    *(uint64_t*)0x7fff001fedc8 = v2993;

    // 0x1811dfc3d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x1811dfc49: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3019;

    // 0x1811dfc58: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t434;
    *(uint8_t*)0x7fff001fed9e = t435;
    *(uint8_t*)0x7fff001fed9d = t436;
    *(uint8_t*)0x7fff001fed9c = t437;
    *(uint8_t*)0x7fff001fed9b = t438;
    *(uint8_t*)0x7fff001fed9a = t439;
    *(uint8_t*)0x7fff001fed99 = t440;
    *(uint64_t*)0x7fff001fed98 = v3032;

    // 0x1811dfc67: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v3045;

    // 0x1811dfc73: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t448;
    *(uint8_t*)0x7fff001feda6 = t449;
    *(uint8_t*)0x7fff001feda5 = t450;
    *(uint8_t*)0x7fff001feda4 = t451;
    *(uint8_t*)0x7fff001feda3 = t452;
    *(uint8_t*)0x7fff001feda2 = t453;
    *(uint8_t*)0x7fff001feda1 = t454;
    *(uint64_t*)0x7fff001feda0 = v3058;

    // 0x1811dfc82: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v3071;

    // 0x1811dfc96: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v3086;

    // 0x1811dfca2: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3099;

    // 0x1811dfcb7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3114;

    // 0x1811dfd09: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t469;
    *(uint8_t*)0x7fff001fedae = t470;
    *(uint8_t*)0x7fff001fedad = t471;
    *(uint8_t*)0x7fff001fedac = t472;
    *(uint8_t*)0x7fff001fedab = t473;
    *(uint8_t*)0x7fff001fedaa = t474;
    *(uint8_t*)0x7fff001feda9 = t475;
    *(uint64_t*)0x7fff001feda8 = v3205;

    // 0x1811dfd1a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa3f12e6ac5416c;

    // 0x1811dfd34: mov dword ptr [rax + rdx], ebx
    *(uint8_t*)0x7fff001fed1b = t473;
    *(uint8_t*)0x7fff001fed1a = t474;
    *(uint8_t*)0x7fff001fed19 = t475;
    *(uint8_t*)0x7fff001fed18 = t476;
    *(uint32_t*)0x7fff001fed18 = t477;

    // 0x1811dfd3a: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3234;

    // 0x1811dfd45: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1811dfd5c: mov edi, dword ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t477;

    // 0x1811dfd69: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3084;

    // 0x1811dfd84: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3325;

    // 0x1811dfdc5: mov r10d, dword ptr [rcx + rbx]
    *(bytes<0>*)<sym> = t477;

    // 0x1811dfdde: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3453;

    // 0x1811dfded: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0xfa;

    // 0x1811dfdf6: and r9d, edi
    *(bytes<0>*)<sym> = t478;

    // 0x1811dfdf9: lea eax, [rax + r9*2]
    *(bytes<0>*)<sym> = t479;

    // 0x1811dfdfd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1811dfe04: lea r12d, [r10 + rdi]
    *(bytes<0>*)<sym> = t480;

    // 0x1811dfe0b: sub r12d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1811dfe15: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3551;

    // 0x1811dfe27: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x22;
    *(uint8_t*)0x7fff001fed4a = 0x7d;
    *(uint8_t*)0x7fff001fed49 = 0xd4;
    *(uint64_t*)0x7fff001fed48 = v3570;

    // 0x1811dfe36: and r8d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1811dfe39: and esi, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1811dfe3b: and r12d, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x1811dfe41: shr r15d, 0xb
    *(bytes<0>*)<sym> = t485;

    // 0x1811dfe48: and ebx, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1811dfe4d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t473;
    *(uint8_t*)0x7fff001fedda = t474;
    *(uint8_t*)0x7fff001fedd9 = t475;
    *(uint64_t*)0x7fff001fedd8 = v3299;

    // 0x1811dfe54: shr r13d, 0xb
    *(bytes<0>*)<sym> = t491;

    // 0x1811dfe58: add r15d, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x1811dfe5e: shr edx, 0xa
    *(bytes<0>*)<sym> = t493;

    // 0x1811dfe63: cmp r8w, si
    *(bytes<0>*)<sym> = t494;

    // 0x1811dfe6e: cmp r12w, si
    *(bytes<0>*)<sym> = t495;

    // 0x1811dfe76: add r15d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1811dfe7c: and esi, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1811dfe7e: sub r15d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1811dfe81: sub r15d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1811dfe84: and ecx, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1811dfe87: shl r15d, 0xb
    *(bytes<0>*)<sym> = t501;

    // 0x1811dfe8b: or r15d, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1811dfe91: shr r12d, 0x16
    *(bytes<0>*)<sym> = t503;

    // 0x1811dfe95: shr r10d, 0x16
    *(bytes<0>*)<sym> = t504;

    // 0x1811dfe99: shr r9d, 0x15
    *(bytes<0>*)<sym> = t505;

    // 0x1811dfe9f: cmp bx, si
    *(bytes<0>*)<sym> = t506;

    // 0x1811dfea5: add r13d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x1811dfeaa: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t508;

    // 0x1811dfeb4: and ebx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x1811dfeb6: or ebx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1811dfeba: cmp cx, si
    *(bytes<0>*)<sym> = t511;

    // 0x1811dfec0: add edx, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1811dfec3: neg edx
    *(bytes<0>*)<sym> = t513;

    // 0x1811dfec7: test edx, 0x7ff
    *(bytes<0>*)<sym> = t514;

    // 0x1811dfed0: and ecx, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1811dfed3: or ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1811dfed5: add ecx, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x1811dfed8: add r10d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x1811dfedb: add r10d, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1811dfede: sub r10d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1811dfee1: shl r10d, 0x16
    *(bytes<0>*)<sym> = t521;

    // 0x1811dff0f: and r15d, 0x3fffff
    *(bytes<0>*)<sym> = t522;

    // 0x1811dff41: sub r15d, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1811dff44: add r10d, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x1811dff47: add r10d, 0x72bc5f58
    *(bytes<0>*)<sym> = t525;

    // 0x1811dffeb: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t526;
    *(uint8_t*)0x7fff001fed56 = t527;
    *(uint8_t*)0x7fff001fed55 = t528;
    *(uint8_t*)0x7fff001fed54 = t529;
    *(uint8_t*)0x7fff001fed53 = t530;
    *(uint8_t*)0x7fff001fed52 = t531;
    *(uint8_t*)0x7fff001fed51 = t532;
    *(uint64_t*)0x7fff001fed50 = v4280;

    // 0x1811dfff5: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4295;

    // 0x1811e004e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x806f1d69b9185c77;

    // 0x1811e0088: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1811e00af: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4514;

    // 0x1811e00ba: mov ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1811e00f3: mov ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1811e012a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4671;

    // 0x1811e0168: mov ecx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1811e0186: cmp r9, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x1811e01ae: movzx eax, r10b
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x1811e01b9: mov ecx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1811e01be: and r9d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1811e01c4: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t542;
    *(uint8_t*)0x7fff001fed5e = t543;
    *(uint8_t*)0x7fff001fed5d = t544;
    *(uint8_t*)0x7fff001fed5c = t545;
    *(uint8_t*)0x7fff001fed5b = t546;
    *(uint8_t*)0x7fff001fed5a = t547;
    *(uint8_t*)0x7fff001fed59 = t548;
    *(uint64_t*)0x7fff001fed58 = v4855;

    // 0x1811e01d5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t549;
    *(uint8_t*)0x7fff001fed3e = t550;
    *(uint8_t*)0x7fff001fed3d = t551;
    *(uint8_t*)0x7fff001fed3c = t552;
    *(uint8_t*)0x7fff001fed3b = t553;
    *(uint8_t*)0x7fff001fed3a = t554;
    *(uint8_t*)0x7fff001fed39 = t555;
    *(uint64_t*)0x7fff001fed38 = v4886;

    // 0x1811e0223: mov ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1811e0252: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x1811e0282: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5100;

    // 0x1811e029c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x1811e02bf: and edi, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x1811e02c9: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1811e02e4: cmp r10, rcx
    *(bytes<0>*)<sym> = t561;

    // 0x1811e030e: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1811e032a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x1811e034a: and r10d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1811e034d: and r10d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1811e0353: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v5350;

    // 0x1811e035e: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1811e0370: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t574;
    *(uint8_t*)0x7fff001fedde = t575;
    *(uint8_t*)0x7fff001feddd = t576;
    *(uint8_t*)0x7fff001feddc = t577;
    *(uint8_t*)0x7fff001feddb = t578;
    *(uint8_t*)0x7fff001fedda = t579;
    *(uint8_t*)0x7fff001fedd9 = t580;
    *(uint64_t*)0x7fff001fedd8 = v5400;

    // 0x1811e038f: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xf5;
    *(uint8_t*)0x7fff001fed66 = 0x47;
    *(uint8_t*)0x7fff001fed65 = 0xa9;
    *(uint8_t*)0x7fff001fed64 = 0x9e;
    *(uint8_t*)0x7fff001fed63 = 0x20;
    *(uint8_t*)0x7fff001fed62 = 0x37;
    *(uint8_t*)0x7fff001fed61 = 0xa5;
    *(uint64_t*)0x7fff001fed60 = v5088;

    // 0x1811e03ab: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t581;
    *(uint8_t*)0x7fff001fed6e = t582;
    *(uint8_t*)0x7fff001fed6d = t583;
    *(uint8_t*)0x7fff001fed6c = t584;
    *(uint8_t*)0x7fff001fed6b = t585;
    *(uint8_t*)0x7fff001fed6a = t586;
    *(uint8_t*)0x7fff001fed69 = t587;
    *(uint64_t*)0x7fff001fed68 = v5117;

    // 0x1811e0478: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5721;

    // 0x1811e04c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8799bd74669d8d47;

    // 0x1811e04f8: add eax, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1811e04fa: add eax, 0x8d43a0a8
    *(bytes<0>*)<sym> = t589;

    // 0x1811e0507: mov dword ptr [r11 + rcx], eax
    *(uint8_t*)0x7fff001fed1b = t590;
    *(uint8_t*)0x7fff001fed1a = t591;
    *(uint8_t*)0x7fff001fed19 = t592;
    *(uint8_t*)0x7fff001fed18 = t593;
    *(uint32_t*)0x7fff001fed18 = v5874;

    // 0x1811e051d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5914;

    // 0x1811e052b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xbb;
    *(uint8_t*)0x7fff001fedd6 = 0x7c;
    *(uint8_t*)0x7fff001fedd5 = 0xe1;
    *(uint8_t*)0x7fff001fedd4 = 0xc6;
    *(uint8_t*)0x7fff001fedd3 = 0x70;
    *(uint8_t*)0x7fff001fedd2 = 0x36;
    *(uint8_t*)0x7fff001fedd1 = 0x2f;
    *(uint64_t*)0x7fff001fedd0 = v5943;

    // 0x1811e0570: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t594;
    *(uint8_t*)0x7fff001fede6 = t595;
    *(uint8_t*)0x7fff001fede5 = t596;
    *(uint8_t*)0x7fff001fede4 = t597;
    *(uint8_t*)0x7fff001fede3 = t598;
    *(uint8_t*)0x7fff001fede2 = t599;
    *(uint8_t*)0x7fff001fede1 = t600;
    *(uint64_t*)0x7fff001fede0 = v6035;

    // 0x1811e064b: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v6043;

    // 0x1811e064e: mov qword ptr [r9 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t608;
    *(uint8_t*)0x7fff001fee7e = t609;
    *(uint8_t*)0x7fff001fee7d = t610;
    *(uint8_t*)0x7fff001fee7c = t611;
    *(uint8_t*)0x7fff001fee7b = t612;
    *(uint8_t*)0x7fff001fee7a = t613;
    *(uint8_t*)0x7fff001fee79 = t614;
    *(uint64_t*)0x7fff001fee78 = v6314;

    // 0x1811e06d4: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t615;
    *(uint8_t*)0x7fff001feebe = t616;
    *(uint8_t*)0x7fff001feebd = t617;
    *(uint8_t*)0x7fff001feebc = t618;
    *(uint8_t*)0x7fff001feebb = t619;
    *(uint8_t*)0x7fff001feeba = t620;
    *(uint8_t*)0x7fff001feeb9 = t621;
    *(uint64_t*)0x7fff001feeb8 = v6505;

    // 0x1811e06ed: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6530;

    // 0x1811e06ff: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6547;

    // 0x1811e07ba: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t622;
    *(uint8_t*)0x7fff001feec6 = t623;
    *(uint8_t*)0x7fff001feec5 = t624;
    *(uint8_t*)0x7fff001feec4 = t625;
    *(uint8_t*)0x7fff001feec3 = t626;
    *(uint8_t*)0x7fff001feec2 = t627;
    *(uint8_t*)0x7fff001feec1 = t628;
    *(uint64_t*)0x7fff001feec0 = v6840;

    // 0x1811e07de: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb9;
    *(uint8_t*)0x7fff001fee0e = 0x5c;
    *(uint8_t*)0x7fff001fee0d = 0x51;
    *(uint8_t*)0x7fff001fee0c = 0x58;
    *(uint8_t*)0x7fff001fee0b = 0x21;
    *(uint8_t*)0x7fff001fee0a = 0x29;
    *(uint8_t*)0x7fff001fee09 = 0x51;
    *(uint64_t*)0x7fff001fee08 = v6870;

    // 0x1811e0806: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x4b;
    *(uint8_t*)0x7fff001feda6 = 0x72;
    *(uint8_t*)0x7fff001feda5 = 0xa4;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0x3f;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xf3;
    *(uint64_t*)0x7fff001feda0 = v6861;

    // 0x1811e084b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t629;
    *(uint8_t*)0x7fff001fedae = t630;
    *(uint8_t*)0x7fff001fedad = t631;
    *(uint8_t*)0x7fff001fedac = t632;
    *(uint8_t*)0x7fff001fedab = t633;
    *(uint8_t*)0x7fff001fedaa = t634;
    *(uint8_t*)0x7fff001feda9 = t635;
    *(uint64_t*)0x7fff001feda8 = v6970;

    // 0x1811e0863: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v6999;

    // 0x1811e08ab: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t643;
    *(uint8_t*)0x7fff001fed96 = t644;
    *(uint8_t*)0x7fff001fed95 = t645;
    *(uint8_t*)0x7fff001fed94 = t646;
    *(uint8_t*)0x7fff001fed93 = t647;
    *(uint8_t*)0x7fff001fed92 = t648;
    *(uint8_t*)0x7fff001fed91 = t649;
    *(uint64_t*)0x7fff001fed90 = v7088;

    // 0x1811e08c9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t650;
    *(uint8_t*)0x7fff001fed8e = t651;
    *(uint8_t*)0x7fff001fed8d = t652;
    *(uint8_t*)0x7fff001fed8c = t653;
    *(uint8_t*)0x7fff001fed8b = t654;
    *(uint8_t*)0x7fff001fed8a = t655;
    *(uint8_t*)0x7fff001fed89 = t656;
    *(uint64_t*)0x7fff001fed88 = v7123;

    // 0x1811e08ea: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t657;
    *(uint8_t*)0x7fff001fee1e = t658;
    *(uint8_t*)0x7fff001fee1d = t659;
    *(uint8_t*)0x7fff001fee1c = t660;
    *(uint8_t*)0x7fff001fee1b = t661;
    *(uint8_t*)0x7fff001fee1a = t662;
    *(uint8_t*)0x7fff001fee19 = t663;
    *(uint64_t*)0x7fff001fee18 = v7166;

    // 0x1811e0911: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7205;

    // 0x1811e0952: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t664;
    *(uint8_t*)0x7fff001fed9e = t665;
    *(uint8_t*)0x7fff001fed9d = t666;
    *(uint8_t*)0x7fff001fed9c = t667;
    *(uint8_t*)0x7fff001fed9b = t668;
    *(uint8_t*)0x7fff001fed9a = t669;
    *(uint8_t*)0x7fff001fed99 = t670;
    *(uint64_t*)0x7fff001fed98 = v7266;

    // 0x1811e096f: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t671;
    *(uint8_t*)0x7fff001fedbe = t672;
    *(uint8_t*)0x7fff001fedbd = t673;
    *(uint8_t*)0x7fff001fedbc = t674;
    *(uint8_t*)0x7fff001fedbb = t675;
    *(uint8_t*)0x7fff001fedba = t676;
    *(uint8_t*)0x7fff001fedb9 = t677;
    *(uint64_t*)0x7fff001fedb8 = v7289;

    // 0x1811e097e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t678;
    *(uint8_t*)0x7fff001fedc6 = t679;
    *(uint8_t*)0x7fff001fedc5 = t680;
    *(uint8_t*)0x7fff001fedc4 = t681;
    *(uint8_t*)0x7fff001fedc3 = t682;
    *(uint8_t*)0x7fff001fedc2 = t683;
    *(uint8_t*)0x7fff001fedc1 = t684;
    *(uint64_t*)0x7fff001fedc0 = v7324;

    // 0x1811e09b1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t685;
    *(uint8_t*)0x7fff001fee16 = t686;
    *(uint8_t*)0x7fff001fee15 = t687;
    *(uint8_t*)0x7fff001fee14 = t688;
    *(uint8_t*)0x7fff001fee13 = t689;
    *(uint8_t*)0x7fff001fee12 = t690;
    *(uint8_t*)0x7fff001fee11 = t691;
    *(uint64_t*)0x7fff001fee10 = v7385;

    // 0x1811e09d9: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t692;
    *(uint8_t*)0x7fff001fee1e = t693;
    *(uint8_t*)0x7fff001fee1d = t694;
    *(uint8_t*)0x7fff001fee1c = t695;
    *(uint8_t*)0x7fff001fee1b = t696;
    *(uint8_t*)0x7fff001fee1a = t697;
    *(uint8_t*)0x7fff001fee19 = t698;
    *(uint64_t*)0x7fff001fee18 = v7430;

    // 0x1811e09e4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t699;
    *(uint8_t*)0x7fff001fee06 = t700;
    *(uint8_t*)0x7fff001fee05 = t701;
    *(uint8_t*)0x7fff001fee04 = t702;
    *(uint8_t*)0x7fff001fee03 = t703;
    *(uint8_t*)0x7fff001fee02 = t704;
    *(uint8_t*)0x7fff001fee01 = t705;
    *(uint64_t*)0x7fff001fee00 = v7447;

    // 0x1811e09f9: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v7476;

    // 0x1811e0a49: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t713;
    *(uint8_t*)0x7fff001feece = t714;
    *(uint8_t*)0x7fff001feecd = t715;
    *(uint8_t*)0x7fff001feecc = t716;
    *(uint8_t*)0x7fff001feecb = t717;
    *(uint8_t*)0x7fff001feeca = t718;
    *(uint8_t*)0x7fff001feec9 = t719;
    *(uint64_t*)0x7fff001feec8 = v7577;

    // 0x1811e0a86: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t720;
    *(uint8_t*)0x7fff001fef0e = t721;
    *(uint8_t*)0x7fff001fef0d = t722;
    *(uint8_t*)0x7fff001fef0c = t723;
    *(uint8_t*)0x7fff001fef0b = t724;
    *(uint8_t*)0x7fff001fef0a = t725;
    *(uint8_t*)0x7fff001fef09 = t726;
    *(uint64_t*)0x7fff001fef08 = v7674;

    // 0x1811e0adc: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v7783;

    // 0x1811e0b3a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t727;
    *(uint8_t*)0x7fff001fefde = t728;
    *(uint8_t*)0x7fff001fefdd = t729;
    *(uint8_t*)0x7fff001fefdc = t730;
    *(uint8_t*)0x7fff001fefdb = t731;
    *(uint8_t*)0x7fff001fefda = t732;
    *(uint8_t*)0x7fff001fefd9 = t733;
    *(uint64_t*)0x7fff001fefd8 = v7900;

    // 0x180403876: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x38;
    *(uint64_t*)0x7fff001fee38 = 0x18040387b;

    // 0x180403883: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x38;
    *(uint64_t*)0x7fff001feff8 = 0x180403888;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t734;
    *(uint8_t*)0x7fff001feff6 = t735;
    *(uint8_t*)0x7fff001feff5 = t736;
    *(uint8_t*)0x7fff001feff4 = t737;
    *(uint8_t*)0x7fff001feff3 = t738;
    *(uint8_t*)0x7fff001feff2 = t739;
    *(uint8_t*)0x7fff001feff1 = t740;
    *(uint64_t*)0x7fff001feff0 = v8093;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t741;
    *(uint8_t*)0x7fff001fefee = t742;
    *(uint8_t*)0x7fff001fefed = t743;
    *(uint8_t*)0x7fff001fefec = t744;
    *(uint8_t*)0x7fff001fefeb = t745;
    *(uint8_t*)0x7fff001fefea = t746;
    *(uint8_t*)0x7fff001fefe9 = t747;
    *(uint64_t*)0x7fff001fefe8 = v8097;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t748;
    *(uint8_t*)0x7fff001fefe6 = t749;
    *(uint8_t*)0x7fff001fefe5 = t750;
    *(uint8_t*)0x7fff001fefe4 = t751;
    *(uint8_t*)0x7fff001fefe3 = t752;
    *(uint8_t*)0x7fff001fefe2 = t753;
    *(uint8_t*)0x7fff001fefe1 = t754;
    *(uint64_t*)0x7fff001fefe0 = v8117;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8107;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t755;
    *(uint8_t*)0x7fff001fefd6 = t756;
    *(uint8_t*)0x7fff001fefd5 = t757;
    *(uint8_t*)0x7fff001fefd4 = t758;
    *(uint8_t*)0x7fff001fefd3 = t759;
    *(uint8_t*)0x7fff001fefd2 = t760;
    *(uint8_t*)0x7fff001fefd1 = t761;
    *(uint64_t*)0x7fff001fefd0 = v8113;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t762;
    *(uint8_t*)0x7fff001fefce = t763;
    *(uint8_t*)0x7fff001fefcd = t764;
    *(uint8_t*)0x7fff001fefcc = t765;
    *(uint8_t*)0x7fff001fefcb = t766;
    *(uint8_t*)0x7fff001fefca = t767;
    *(uint8_t*)0x7fff001fefc9 = t768;
    *(uint64_t*)0x7fff001fefc8 = v8071;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t769;
    *(uint8_t*)0x7fff001fefc6 = t770;
    *(uint8_t*)0x7fff001fefc5 = t771;
    *(uint8_t*)0x7fff001fefc4 = t772;
    *(uint8_t*)0x7fff001fefc3 = t773;
    *(uint8_t*)0x7fff001fefc2 = t774;
    *(uint8_t*)0x7fff001fefc1 = t775;
    *(uint64_t*)0x7fff001fefc0 = v8127;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t776;
    *(uint8_t*)0x7fff001fefbe = t777;
    *(uint8_t*)0x7fff001fefbd = t778;
    *(uint8_t*)0x7fff001fefbc = t779;
    *(uint8_t*)0x7fff001fefbb = t780;
    *(uint8_t*)0x7fff001fefba = t781;
    *(uint8_t*)0x7fff001fefb9 = t782;
    *(uint64_t*)0x7fff001fefb8 = v8105;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v8255;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t783;
    *(uint8_t*)0x7fff001fef9e = t784;
    *(uint8_t*)0x7fff001fef9d = t785;
    *(uint8_t*)0x7fff001fef9c = t786;
    *(uint8_t*)0x7fff001fef9b = t787;
    *(uint8_t*)0x7fff001fef9a = t788;
    *(uint8_t*)0x7fff001fef99 = t789;
    *(uint64_t*)0x7fff001fef98 = v8255;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xa7a9e26ed394751e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t790;
    *(uint8_t*)0xa7a9e26ed394751e = t790;

    // 0xa7a9e26ed3947520: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t791;
    *(uint8_t*)0xa7a9e26ed394751e = t791;

    // 0xa7a9e26ed3947522: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t792;
    *(uint8_t*)0xa7a9e26ed394751e = t792;

    // 0xa7a9e26ed3947524: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t793;
    *(uint8_t*)0xa7a9e26ed394751e = t793;

    // 0xa7a9e26ed3947526: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t794;
    *(uint8_t*)0xa7a9e26ed394751e = t794;

    // 0xa7a9e26ed3947528: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t795;
    *(uint8_t*)0xa7a9e26ed394751e = t795;

    // 0xa7a9e26ed394752a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t796;
    *(uint8_t*)0xa7a9e26ed394751e = t796;

    // 0xa7a9e26ed394752c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t797;
    *(uint8_t*)0xa7a9e26ed394751e = t797;

    // 0xa7a9e26ed394752e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t798;
    *(uint8_t*)0xa7a9e26ed394751e = t798;

    // 0xa7a9e26ed3947530: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t799;
    *(uint8_t*)0xa7a9e26ed394751e = t799;

    // 0xa7a9e26ed3947532: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t800;
    *(uint8_t*)0xa7a9e26ed394751e = t800;

    // 0xa7a9e26ed3947534: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t801;
    *(uint8_t*)0xa7a9e26ed394751e = t801;

    // 0xa7a9e26ed3947536: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t802;
    *(uint8_t*)0xa7a9e26ed394751e = t802;

    // 0xa7a9e26ed3947538: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t803;
    *(uint8_t*)0xa7a9e26ed394751e = t803;

    // 0xa7a9e26ed394753a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t804;
    *(uint8_t*)0xa7a9e26ed394751e = t804;

    // 0xa7a9e26ed394753c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t805;
    *(uint8_t*)0xa7a9e26ed394751e = t805;

    // 0xa7a9e26ed394753e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t806;
    *(uint8_t*)0xa7a9e26ed394751e = t806;

    // 0xa7a9e26ed3947540: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t807;
    *(uint8_t*)0xa7a9e26ed394751e = t807;

    // 0xa7a9e26ed3947542: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t808;
    *(uint8_t*)0xa7a9e26ed394751e = t808;

    // 0xa7a9e26ed3947544: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t809;
    *(uint8_t*)0xa7a9e26ed394751e = t809;

    // 0xa7a9e26ed3947546: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t810;
    *(uint8_t*)0xa7a9e26ed394751e = t810;

    // 0xa7a9e26ed3947548: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t811;
    *(uint8_t*)0xa7a9e26ed394751e = t811;

    // 0xa7a9e26ed394754a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t812;
    *(uint8_t*)0xa7a9e26ed394751e = t812;

    // 0xa7a9e26ed394754c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t813;
    *(uint8_t*)0xa7a9e26ed394751e = t813;

    // 0xa7a9e26ed394754e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t814;
    *(uint8_t*)0xa7a9e26ed394751e = t814;

    // 0xa7a9e26ed3947550: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t815;
    *(uint8_t*)0xa7a9e26ed394751e = t815;

    // 0xa7a9e26ed3947552: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t816;
    *(uint8_t*)0xa7a9e26ed394751e = t816;

    // 0xa7a9e26ed3947554: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t817;
    *(uint8_t*)0xa7a9e26ed394751e = t817;

    // 0xa7a9e26ed3947556: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t818;
    *(uint8_t*)0xa7a9e26ed394751e = t818;

    // 0xa7a9e26ed3947558: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t819;
    *(uint8_t*)0xa7a9e26ed394751e = t819;

    // 0xa7a9e26ed394755a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t820;
    *(uint8_t*)0xa7a9e26ed394751e = t820;

    // 0xa7a9e26ed394755c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t821;
    *(uint8_t*)0xa7a9e26ed394751e = t821;

    // 0xa7a9e26ed394755e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t822;
    *(uint8_t*)0xa7a9e26ed394751e = t822;

    // 0xa7a9e26ed3947560: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t823;
    *(uint8_t*)0xa7a9e26ed394751e = t823;

    // 0xa7a9e26ed3947562: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t824;
    *(uint8_t*)0xa7a9e26ed394751e = t824;

    // 0xa7a9e26ed3947564: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t825;
    *(uint8_t*)0xa7a9e26ed394751e = t825;

    // 0xa7a9e26ed3947566: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t826;
    *(uint8_t*)0xa7a9e26ed394751e = t826;

    // 0xa7a9e26ed3947568: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t827;
    *(uint8_t*)0xa7a9e26ed394751e = t827;

    // 0xa7a9e26ed394756a: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t828;
    *(uint8_t*)0xa7a9e26ed394751e = t828;

    // 0xa7a9e26ed394756c: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t829;
    *(uint8_t*)0xa7a9e26ed394751e = t829;

    // 0xa7a9e26ed394756e: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t830;
    *(uint8_t*)0xa7a9e26ed394751e = t830;

    // 0xa7a9e26ed3947570: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t831;
    *(uint8_t*)0xa7a9e26ed394751e = t831;

    // 0xa7a9e26ed3947572: add byte ptr [rax], al
    *(uint8_t*)0xa7a9e26ed394751e = t832;
    *(uint8_t*)0xa7a9e26ed394751e = t832;
```
