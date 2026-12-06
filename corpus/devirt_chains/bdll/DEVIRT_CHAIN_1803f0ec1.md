# Devirtualized pseudocode — chain bdll_1803f0ec1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f0ec1` |
| seed | `0xb63f5edae0d793ba` |
| insns_emulated | `3560` |
| expected_insns | `821` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95a8f85e1067c3cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 840 |
| raw mem_writes | 6355 |
| stmts after lifting | 2071 |
| constant-only writes before fold | 1066 |
| constant-only writes after fold  | 1066 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xe19ba9162b2f1129
   rcx = 0xec70df3beeb07217
   rdx = 0x2141c70a4ca2b9f5
   r12 = 0x0
   r13 = 0xa612a2090e019f7c
   rsp = 0x7fff001fef68
   rip = 0x95a8f85e1067c3ce
```

## CSE common sub-expressions

```
    t1 = (v3296 ^ v3294)
    t2 = (v3298 * v3294)
    t3 = (v3309 >> 0x3c)
    t4 = (v3318 >> 0x20)
    t5 = (v3320 >> (zext<64>(extract<7:0>(v3311)) & 0x3f))
    t6 = (v3327 ^ v3305)
    t7 = (v3349 * v3294)
    t8 = (v3364 ^ v3360)
    t9 = (v3366 * v3360)
   t10 = (v3377 >> 0x3c)
   t11 = (v3386 >> 0x20)
   t12 = (v3388 >> (zext<64>(extract<7:0>(v3379)) & 0x3f))
   t13 = (v3395 ^ v3373)
   t14 = (v3292 ^ v3411)
   t15 = (v3413 * v3411)
   t16 = (v3424 >> 0x3c)
   t17 = (v3433 >> 0x20)
   t18 = (v3435 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t19 = (v3409 * v3360)
   t20 = (v3442 ^ v3420)
   t21 = (v3453 * v3411)
   t22 = (v3460 ^ v3356)
   t23 = (v3473 ^ v3471)
   t24 = (v3486 * v3471)
   t25 = (v3497 >> 0x3c)
   t26 = (v3506 >> 0x20)
   t27 = (v3508 >> (zext<64>(extract<7:0>(v3499)) & 0x3f))
   t28 = (v3522 ^ v3464)
   t29 = (v3515 ^ v3493)
   t30 = (v3531 * v3471)
   t31 = (v3538 ^ v3356)
   t32 = (v3549 ^ v3542)
   t33 = (v3449 ^ v3356)
   t34 = (v3600 + v3582)
   t35 = (v3551 | v3524)
   t36 = concat(0x0, ((v3622 == 1) ? 0x1 : 0x0))
   t37 = (v3628 ^ v3626)
   t38 = (v3630 * v3626)
   t39 = (v3641 >> 0x3c)
   t40 = (v3650 >> 0x20)
   t41 = (v3652 >> (zext<64>(extract<7:0>(v3643)) & 0x3f))
   t42 = (v3659 ^ v3637)
   t43 = (v3666 * v3626)
   t44 = (v3673 ^ v3356)
   t45 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3745)
   t47 = (v3602 * v3753)
   t48 = (v3978 - v3937)
   t49 = (v4167 - v4174)
   t50 = (v4190 + v4182)
   t51 = (v4408 - v4204)
   t52 = (v4763 - v4204)
   t53 = (v4781 + v4773)
   t54 = (v4822 ^ v4820)
   t55 = (v4824 * v4820)
   t56 = (v4835 >> 0x3c)
   t57 = (v4844 >> 0x20)
   t58 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t59 = (v4853 ^ v4831)
   t60 = (v4899 * v4820)
   t61 = (v4912 ^ v4910)
   t62 = (v4914 * v4910)
   t63 = (v4925 >> 0x3c)
   t64 = (v4934 >> 0x20)
   t65 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t66 = (v4943 ^ v4921)
   t67 = (v4950 * v4910)
   t68 = (v4957 ^ v4906)
   t69 = (v4970 ^ v4968)
   t70 = (v4972 * v4968)
   t71 = (v4983 >> 0x3c)
   t72 = (v4992 >> 0x20)
   t73 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t74 = (v5008 ^ v4961)
   t75 = (v5001 ^ v4979)
   t76 = (v5017 * v4968)
   t77 = (v5024 ^ v4906)
   t78 = (v5035 ^ v5028)
   t79 = (v5063 - v5055)
   t80 = (v5037 | v5010)
   t81 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t82 = (v5101 ^ v5099)
   t83 = (v5103 * v5099)
   t84 = (v5114 >> 0x3c)
   t85 = (v5123 >> 0x20)
   t86 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t87 = (v5132 ^ v5110)
   t88 = (v5139 * v5099)
   t89 = (v5146 ^ v4906)
   t90 = concat(0x0, ((v5179 == 1) ? 0x1 : 0x0))
   t91 = (v4601 ^ v5185)
   t92 = (v5187 * v5185)
   t93 = (v5198 >> 0x3c)
   t94 = (v5207 >> 0x20)
   t95 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t96 = (v5216 ^ v5194)
   t97 = (v5232 * v5185)
   t98 = (v5239 ^ v4906)
   t99 = (v5243 - v4204)
  t100 = (v5282 + v5274)
  t101 = (v5055 + v4521)
  t102 = (v5308 + v5300)
  t103 = (v5367 ^ v3362)
  t104 = (v5393 - v5384)
  t105 = concat(extract<63:8>(v5274), 0x0)
  t106 = concat(extract<63:8>(v5335), 0x1)
  t107 = concat(extract<63:8>(v5274), 0x1)
  t108 = (v5432 * v5391)
  t109 = (v5434 - v5384)
  t110 = (v5476 - v5472)
  t111 = (v5395 - v5472)
  t112 = (v5472 + v5384)
  t113 = (v5551 * v5553)
  t114 = (v5559 * v5553)
  t115 = (v5553 - v5565)
  t116 = (v5577 * v5567)
  t117 = (v5579 + v5565)
  t118 = (v5384 - v5583)
  t119 = (v5555 - v5583)
  t120 = (v5561 - v5583)
  t121 = (v5567 - v5648)
  t122 = (v5750 - v5743)
  t123 = (v5752 + v5760)
  t124 = (v5770 * v5762)
  t125 = (v4599 - v5772)
  t126 = (v5776 - v5743)
  t127 = (v5784 + v5760)
  t128 = (v5762 - v5772)
  t129 = (v5772 + v5743)
  t130 = (v5836 + v5828)
  t131 = (v5880 & v5876)
  t132 = (v5882 * 0x2)
  t133 = (v5876 + v5878)
  t134 = (v5900 - v5898)
  t135 = (v5920 & v5918)
  t136 = (v5908 & v5918)
  t137 = (v5910 & v5918)
  t138 = (v5943 >> 0x26)
  t139 = (v5878 >> 0x25)
  t140 = zext<?>(v5959)
  t141 = concat(0x0, (((~(v5976) & ~(v5980)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5995)
  t143 = zext<?>(v6048)
  t144 = zext<?>(v6068)
  t145 = zext<?>(v6077)
  t146 = (v6078 << 0x26)
  t147 = (v6086 | v5936)
  t148 = (v6121 * v6123)
  t149 = (v6123 - v6093)
  t150 = (v6137 * v6139)
  t151 = (v6093 + v6141)
  t152 = (v6162 - v6145)
  t153 = (v6113 + v6172)
  t154 = (v6125 - v6145)
  t155 = (v6129 - v6216)
  t156 = (v6302 * v6139)
  t157 = (v6310 * v6139)
  t158 = (v6294 + v6316)
  t159 = (v6304 * v6318)
  t160 = (v6324 - v6164)
  t161 = (v6344 - v6320)
  t162 = (v6360 + v6352)
  t163 = (v6370 * v6316)
  t164 = (v6376 * v6316)
  t165 = (v6372 + v6294)
  t166 = (v6378 + v6294)
  t167 = (v6382 - v6320)
  t168 = (v6390 - v6320)
  t169 = (v6318 - v6320)
  t170 = (v6320 + v6284)
  t171 = (v6520 + v6512)
  t172 = (v6555 + v6326)
  t173 = (v6336 + v6572)
  t174 = (v6630 - v6632)
  t175 = (v6654 - v6646)
  t176 = (v6664 + v6656)
  t177 = (v6686 - v6678)
  t178 = (v6678 + v4521)
  t179 = (v6704 + v6696)
  t180 = (v6737 + v6312)
  t181 = (v6759 + v6751)
  t182 = (v6781 + v6773)
  t183 = (v6803 + v6795)
  t184 = (v6306 + v4560)
  t185 = (v6857 + v6849)
  t186 = (v6859 + v5335)
  t187 = (v7095 * v7093)
  t188 = (v7101 >> 0x20)
  t189 = (v7110 >> 0x3c)
  t190 = (v7103 >> (zext<64>(extract<7:0>(v7112)) & 0x3f))
  t191 = (v7119 ^ v7097)
  t192 = (v7126 * v7093)
  t193 = (v7133 ^ v7085)
  t194 = (v7091 * v7137)
  t195 = (v7182 ^ v7089)
  t196 = (v7193 * v7137)
  t197 = (v7199 ^ v7180)
  t198 = (v7208 * v7137)
  t199 = (v7214 ^ v7210)
  t200 = zext<?>(v7244)
  t201 = (v7195 ^ v7180)
  t202 = (v7277 | v7186)
  t203 = (((~(v7296) & ~(v7300)) == 1) ? v7279 : v7286)
  t204 = (v7304 + v7216)
  t205 = (v7308 * v7137)
  t206 = (v7314 ^ v7085)
  t207 = (v7327 ^ v7310)
  t208 = (v7341 * v7137)
  t209 = (v7347 - v7343)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2049)
  t239 = extract<55:48>(v2049)
  t240 = extract<47:40>(v2049)
  t241 = extract<39:32>(v2049)
  t242 = extract<31:24>(v2049)
  t243 = extract<23:16>(v2049)
  t244 = extract<15:8>(v2049)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2247)
  t267 = extract<55:48>(v2247)
  t268 = extract<47:40>(v2247)
  t269 = extract<39:32>(v2247)
  t270 = extract<31:24>(v2247)
  t271 = extract<23:16>(v2247)
  t272 = extract<15:8>(v2247)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v3362)
  t295 = extract<55:48>(v3362)
  t296 = extract<47:40>(v3362)
  t297 = extract<39:32>(v3362)
  t298 = extract<31:24>(v3362)
  t299 = extract<23:16>(v3362)
  t300 = extract<15:8>(v3362)
  t301 = extract<63:56>(v3582)
  t302 = extract<55:48>(v3582)
  t303 = extract<47:40>(v3582)
  t304 = extract<39:32>(v3582)
  t305 = extract<31:24>(v3582)
  t306 = extract<23:16>(v3582)
  t307 = extract<15:8>(v3582)
  t308 = (v3677 - v3684)
  t309 = (extract<31:0>(v3703) & extract<31:0>(v3624))
  t310 = extract<63:56>(v3746)
  t311 = extract<55:48>(v3746)
  t312 = extract<47:40>(v3746)
  t313 = extract<39:32>(v3746)
  t314 = extract<31:24>(v3745)
  t315 = extract<23:16>(v3745)
  t316 = extract<15:8>(v3745)
  t317 = extract<63:56>(v4534)
  t318 = extract<55:48>(v4534)
  t319 = extract<47:40>(v4534)
  t320 = extract<39:32>(v4534)
  t321 = extract<31:24>(v4534)
  t322 = extract<23:16>(v4534)
  t323 = extract<15:8>(v4534)
  t324 = extract<63:56>(v4547)
  t325 = extract<55:48>(v4547)
  t326 = extract<47:40>(v4547)
  t327 = extract<39:32>(v4547)
  t328 = extract<31:24>(v4547)
  t329 = extract<23:16>(v4547)
  t330 = extract<15:8>(v4547)
  t331 = extract<63:56>(v4573)
  t332 = extract<55:48>(v4573)
  t333 = extract<47:40>(v4573)
  t334 = extract<39:32>(v4573)
  t335 = extract<31:24>(v4573)
  t336 = extract<23:16>(v4573)
  t337 = extract<15:8>(v4573)
  t338 = extract<63:56>(v4586)
  t339 = extract<55:48>(v4586)
  t340 = extract<47:40>(v4586)
  t341 = extract<39:32>(v4586)
  t342 = extract<31:24>(v4586)
  t343 = extract<23:16>(v4586)
  t344 = extract<15:8>(v4586)
  t345 = extract<63:56>(v4616)
  t346 = extract<55:48>(v4616)
  t347 = extract<47:40>(v4616)
  t348 = extract<39:32>(v4616)
  t349 = extract<31:24>(v4616)
  t350 = extract<23:16>(v4616)
  t351 = extract<15:8>(v4616)
  t352 = extract<63:56>(v4629)
  t353 = extract<55:48>(v4629)
  t354 = extract<47:40>(v4629)
  t355 = extract<39:32>(v4629)
  t356 = extract<31:24>(v4629)
  t357 = extract<23:16>(v4629)
  t358 = extract<15:8>(v4629)
  t359 = extract<63:56>(v4642)
  t360 = extract<55:48>(v4642)
  t361 = extract<47:40>(v4642)
  t362 = extract<39:32>(v4642)
  t363 = extract<31:24>(v4642)
  t364 = extract<23:16>(v4642)
  t365 = extract<15:8>(v4642)
  t366 = (v5157 - v5164)
  t367 = extract<63:56>(v5335)
  t368 = extract<55:48>(v5335)
  t369 = extract<47:40>(v5335)
  t370 = extract<39:32>(v5335)
  t371 = extract<31:24>(v5335)
  t372 = extract<23:16>(v5335)
  t373 = extract<15:8>(v5335)
  t374 = (extract<31:0>(v5952) & 0x62faaa)
  t375 = (v5936 - v5929)
  t376 = (extract<31:0>(v5982) | v5959)
  t377 = (v5929 - v5922)
  t378 = extract<63:56>(v6013)
  t379 = extract<55:48>(v6013)
  t380 = extract<47:40>(v6013)
  t381 = extract<39:32>(v6013)
  t382 = extract<31:24>(v6013)
  t383 = extract<23:16>(v6013)
  t384 = extract<15:8>(v6013)
  t385 = extract<63:56>(v5534)
  t386 = extract<55:48>(v5534)
  t387 = extract<47:40>(v5534)
  t388 = extract<39:32>(v5534)
  t389 = extract<31:24>(v5534)
  t390 = extract<23:16>(v5534)
  t391 = extract<15:8>(v5534)
  t392 = extract<63:56>(v5733)
  t393 = extract<55:48>(v5733)
  t394 = extract<47:40>(v5733)
  t395 = extract<39:32>(v5733)
  t396 = extract<31:24>(v5733)
  t397 = extract<23:16>(v5733)
  t398 = extract<15:8>(v5733)
  t399 = (extract<31:0>(v5945) + zext<?>(v6005))
  t400 = extract<63:56>(v5868)
  t401 = extract<55:48>(v5868)
  t402 = extract<47:40>(v5868)
  t403 = extract<39:32>(v5868)
  t404 = extract<31:24>(v5868)
  t405 = extract<23:16>(v5868)
  t406 = extract<15:8>(v5868)
  t407 = (v6048 - v5995)
  t408 = (v6068 + 0x317d55)
  t409 = extract<63:56>(v6256)
  t410 = extract<55:48>(v6256)
  t411 = extract<47:40>(v6256)
  t412 = extract<39:32>(v6256)
  t413 = extract<31:24>(v6256)
  t414 = extract<23:16>(v6256)
  t415 = extract<15:8>(v6256)
  t416 = extract<63:56>(v6536)
  t417 = extract<55:48>(v6536)
  t418 = extract<47:40>(v6536)
  t419 = extract<39:32>(v6536)
  t420 = extract<31:24>(v6536)
  t421 = extract<23:16>(v6536)
  t422 = extract<15:8>(v6536)
  t423 = extract<63:56>(v6576)
  t424 = extract<55:48>(v6576)
  t425 = extract<47:40>(v6576)
  t426 = extract<39:32>(v6576)
  t427 = extract<31:24>(v6576)
  t428 = extract<23:16>(v6576)
  t429 = extract<15:8>(v6576)
  t430 = extract<63:56>(v6611)
  t431 = extract<55:48>(v6611)
  t432 = extract<47:40>(v6611)
  t433 = extract<39:32>(v6611)
  t434 = extract<31:24>(v6611)
  t435 = extract<23:16>(v6611)
  t436 = extract<15:8>(v6611)
  t437 = extract<63:56>(v6718)
  t438 = extract<55:48>(v6718)
  t439 = extract<47:40>(v6718)
  t440 = extract<39:32>(v6718)
  t441 = extract<31:24>(v6718)
  t442 = extract<23:16>(v6718)
  t443 = extract<15:8>(v6718)
  t444 = extract<63:56>(v6923)
  t445 = extract<55:48>(v6923)
  t446 = extract<47:40>(v6923)
  t447 = extract<39:32>(v6923)
  t448 = extract<31:24>(v6923)
  t449 = extract<23:16>(v6923)
  t450 = extract<15:8>(v6923)
  t451 = extract<63:56>(v6927)
  t452 = extract<55:48>(v6927)
  t453 = extract<47:40>(v6927)
  t454 = extract<39:32>(v6927)
  t455 = extract<31:24>(v6927)
  t456 = extract<23:16>(v6927)
  t457 = extract<15:8>(v6927)
  t458 = extract<63:56>(v6947)
  t459 = extract<55:48>(v6947)
  t460 = extract<47:40>(v6947)
  t461 = extract<39:32>(v6947)
  t462 = extract<31:24>(v6947)
  t463 = extract<23:16>(v6947)
  t464 = extract<15:8>(v6947)
  t465 = extract<63:56>(v6943)
  t466 = extract<55:48>(v6943)
  t467 = extract<47:40>(v6943)
  t468 = extract<39:32>(v6943)
  t469 = extract<31:24>(v6943)
  t470 = extract<23:16>(v6943)
  t471 = extract<15:8>(v6943)
  t472 = extract<63:56>(v6901)
  t473 = extract<55:48>(v6901)
  t474 = extract<47:40>(v6901)
  t475 = extract<39:32>(v6901)
  t476 = extract<31:24>(v6901)
  t477 = extract<23:16>(v6901)
  t478 = extract<15:8>(v6901)
  t479 = extract<63:56>(v6957)
  t480 = extract<55:48>(v6957)
  t481 = extract<47:40>(v6957)
  t482 = extract<39:32>(v6957)
  t483 = extract<31:24>(v6957)
  t484 = extract<23:16>(v6957)
  t485 = extract<15:8>(v6957)
  t486 = extract<63:56>(v6935)
  t487 = extract<55:48>(v6935)
  t488 = extract<47:40>(v6935)
  t489 = extract<39:32>(v6935)
  t490 = extract<31:24>(v6935)
  t491 = extract<23:16>(v6935)
  t492 = extract<15:8>(v6935)
  t493 = extract<63:56>(v7087)
  t494 = extract<55:48>(v7087)
  t495 = extract<47:40>(v7087)
  t496 = extract<39:32>(v7087)
  t497 = extract<31:24>(v7087)
  t498 = extract<23:16>(v7087)
  t499 = extract<15:8>(v7087)
  t500 = extract<63:56>(v6929)
  t501 = extract<55:48>(v6929)
  t502 = extract<47:40>(v6929)
  t503 = extract<39:32>(v6929)
  t504 = extract<31:24>(v6929)
  t505 = extract<23:16>(v6929)
  t506 = extract<15:8>(v6929)
  t507 = extract<31:0>(v7216)
  t508 = -(v7261)
  t509 = extract<63:56>(v7085)
  t510 = extract<55:48>(v7085)
  t511 = extract<47:40>(v7085)
  t512 = extract<39:32>(v7085)
  t513 = extract<31:24>(v7085)
  t514 = extract<23:16>(v7085)
  t515 = extract<15:8>(v7085)
  t516 = extract<63:56>(v7216)
  t517 = extract<55:48>(v7216)
  t518 = extract<47:40>(v7216)
  t519 = extract<39:32>(v7216)
  t520 = extract<31:24>(v7216)
  t521 = extract<23:16>(v7216)
  t522 = extract<15:8>(v7216)
  t523 = extract<7:0>(v7343)
  t524 = (0x2 * extract<7:0>(v7343))
  t525 = (0x3 * extract<7:0>(v7343))
  t526 = (0x4 * extract<7:0>(v7343))
  t527 = (0x5 * extract<7:0>(v7343))
  t528 = (0x6 * extract<7:0>(v7343))
  t529 = (0x7 * extract<7:0>(v7343))
  t530 = (0x8 * extract<7:0>(v7343))
  t531 = (0x9 * extract<7:0>(v7343))
  t532 = (0xa * extract<7:0>(v7343))
  t533 = (0xb * extract<7:0>(v7343))
  t534 = (0xc * extract<7:0>(v7343))
  t535 = (0xd * extract<7:0>(v7343))
  t536 = (0xe * extract<7:0>(v7343))
  t537 = (0xf * extract<7:0>(v7343))
  t538 = (0x10 * extract<7:0>(v7343))
  t539 = (0x11 * extract<7:0>(v7343))
  t540 = (0x12 * extract<7:0>(v7343))
  t541 = (0x13 * extract<7:0>(v7343))
  t542 = (0x14 * extract<7:0>(v7343))
  t543 = (0x15 * extract<7:0>(v7343))
  t544 = (0x16 * extract<7:0>(v7343))
  t545 = (0x17 * extract<7:0>(v7343))
  t546 = (0x18 * extract<7:0>(v7343))
  t547 = (0x19 * extract<7:0>(v7343))
  t548 = (0x1a * extract<7:0>(v7343))
  t549 = (0x1b * extract<7:0>(v7343))
  t550 = (0x1c * extract<7:0>(v7343))
  t551 = (0x1d * extract<7:0>(v7343))
  t552 = (0x1e * extract<7:0>(v7343))
  t553 = (0x1f * extract<7:0>(v7343))
  t554 = (0x20 * extract<7:0>(v7343))
  t555 = (0x21 * extract<7:0>(v7343))
  t556 = (0x22 * extract<7:0>(v7343))
  t557 = (0x23 * extract<7:0>(v7343))
  t558 = (0x24 * extract<7:0>(v7343))
  t559 = (0x25 * extract<7:0>(v7343))
  t560 = (0x26 * extract<7:0>(v7343))
  t561 = (0x27 * extract<7:0>(v7343))
  t562 = (0x28 * extract<7:0>(v7343))
  t563 = (0x29 * extract<7:0>(v7343))
  t564 = (0x2a * extract<7:0>(v7343))
  t565 = (0x2b * extract<7:0>(v7343))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801c0c77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810f9fd3: mov rbp, rsp
    rbp = v2770;

    // 0x1810f9fdd: mov rsi, r12
    rsi = v2673;

    // 0x1810f9fe0: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1810f9fe8: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1810f9ffb: mov rcx, r13
    rcx = v2809;

    // 0x1810f9ffe: sub rcx, r14
    rcx = v2811;

    // 0x1810fa001: mov r8, rcx
    r8 = v2813;

    // 0x1810fa044: imul r8, rdx
    r8 = v2821;

    // 0x1810fa05e: mov rdi, r14
    rdi = v2794;

    // 0x1810fa07a: or r15, r9
    r15 = v2918;

    // 0x1810fa080: mov r9, r14
    r9 = v2794;

    // 0x1810fa0a7: or r15, r11
    r15 = v3022;

    // 0x1810fa0ae: mov rax, r13
    rax = v2809;

    // 0x1810fa0b4: imul rax, rdx
    rax = v3049;

    // 0x1810fa0d4: or r15, r11
    r15 = v3074;

    // 0x1810fa0ec: or r15, rax
    r15 = v3149;

    // 0x1810fa0ef: mov rax, r13
    rax = v2809;

    // 0x1810fa0f5: imul rax, rdx
    rax = v3165;

    // 0x1810fa110: or r11, rdi
    r11 = v3190;

    // 0x1810fa125: or r11, rax
    r11 = v3250;

    // 0x1810fa132: mov r9, qword ptr [rsi + 0x178]
    r9 = v2057;

    // 0x1810fa143: mov r8, r9
    r8 = v3292;

    // 0x1810fa146: xor r8, rax
    r8 = t1;

    // 0x1810fa149: imul r8, rax
    r8 = t2;

    // 0x1810fa14d: mov rcx, r8
    rcx = v3305;

    // 0x1810fa150: shr rcx, 0x3c
    rcx = t3;

    // 0x1810fa154: mov rdi, r8
    rdi = v3305;

    // 0x1810fa157: shr rdi, 0x20
    rdi = t4;

    // 0x1810fa15b: shr rdi, cl
    rdi = t5;

    // 0x1810fa15e: imul r13, rdx
    r13 = v3284;

    // 0x1810fa169: xor rdi, r8
    rdi = t6;

    // 0x1810fa16c: imul rdi, rax
    rdi = t7;

    // 0x1810fa17a: mov r11, r9
    r11 = v3292;

    // 0x1810fa17d: mov rax, r9
    rax = v3292;

    // 0x1810fa180: xor rax, rdx
    rax = t8;

    // 0x1810fa183: imul rax, rdx
    rax = t9;

    // 0x1810fa187: mov rcx, rax
    rcx = v3373;

    // 0x1810fa18a: shr rcx, 0x3c
    rcx = t10;

    // 0x1810fa18e: mov r8, rax
    r8 = v3373;

    // 0x1810fa191: shr r8, 0x20
    r8 = t11;

    // 0x1810fa195: shr r8, cl
    r8 = t12;

    // 0x1810fa198: xor r8, rax
    r8 = t13;

    // 0x1810fa19b: mov r10, r8
    r10 = v3402;

    // 0x1810fa1a8: xor r9, rax
    r9 = t14;

    // 0x1810fa1ab: imul r9, rax
    r9 = t15;

    // 0x1810fa1af: mov rcx, r9
    rcx = v3420;

    // 0x1810fa1b2: shr rcx, 0x3c
    rcx = t16;

    // 0x1810fa1b6: mov r8, r9
    r8 = v3420;

    // 0x1810fa1b9: shr r8, 0x20
    r8 = t17;

    // 0x1810fa1bd: shr r8, cl
    r8 = t18;

    // 0x1810fa1c0: imul r10, rdx
    r10 = t19;

    // 0x1810fa1c4: xor r8, r9
    r8 = t20;

    // 0x1810fa1c7: imul r8, rax
    r8 = t21;

    // 0x1810fa1cb: xor r8, rdi
    r8 = t22;

    // 0x1810fa1d8: mov rdx, r11
    rdx = v3362;

    // 0x1810fa1df: xor rdx, rax
    rdx = t23;

    // 0x1810fa1e2: imul rdx, rax
    rdx = t24;

    // 0x1810fa1e6: mov rcx, rdx
    rcx = v3493;

    // 0x1810fa1e9: shr rcx, 0x3c
    rcx = t25;

    // 0x1810fa1ed: mov r9, rdx
    r9 = v3493;

    // 0x1810fa1f0: shr r9, 0x20
    r9 = t26;

    // 0x1810fa1f4: shr r9, cl
    r9 = t27;

    // 0x1810fa201: xor rcx, r8
    rcx = t28;

    // 0x1810fa204: xor r9, rdx
    r9 = t29;

    // 0x1810fa207: imul r9, rax
    r9 = t30;

    // 0x1810fa20b: xor r9, rdi
    r9 = t31;

    // 0x1810fa218: xor rax, r9
    rax = t32;

    // 0x1810fa22d: xor r10, rdi
    r10 = t33;

    // 0x1810fa241: add rdx, r10
    rdx = t34;

    // 0x1810fa246: or rax, rcx
    rax = t35;

    // 0x1810fa249: sete bl
    rbx = t36;

    // 0x1810fa256: mov r8, r11
    r8 = v3362;

    // 0x1810fa259: xor r8, rax
    r8 = t37;

    // 0x1810fa25c: imul r8, rax
    r8 = t38;

    // 0x1810fa260: mov rcx, r8
    rcx = v3637;

    // 0x1810fa263: shr rcx, 0x3c
    rcx = t39;

    // 0x1810fa267: mov r9, r8
    r9 = v3637;

    // 0x1810fa26a: shr r9, 0x20
    r9 = t40;

    // 0x1810fa26e: shr r9, cl
    r9 = t41;

    // 0x1810fa271: xor r9, r8
    r9 = t42;

    // 0x1810fa274: imul r9, rax
    r9 = t43;

    // 0x1810fa278: xor r9, rdi
    r9 = t44;

    // 0x1810fa28a: sete cl
    rcx = t45;

    // 0x1810fa28d: mov r9, rcx
    r9 = v3701;

    // 0x1810fa29a: mov rdi, r14
    rdi = v2794;

    // 0x1810fa29d: xor rdi, rax
    rdi = v3705;

    // 0x1810fa2a4: mov rcx, rdi
    rcx = v3716;

    // 0x1810fa2ab: mov r8, rdi
    r8 = v3716;

    // 0x1810fa2b2: shr r8, cl
    r8 = v3731;

    // 0x1810fa2b5: and r9d, ebx
    r9 = t46;

    // 0x1810fa2b8: mov r10, r9
    r10 = v3746;

    // 0x1810fa2d0: mov r9, r14
    r9 = v2794;

    // 0x1810fa2d3: xor r9, rax
    r9 = v3777;

    // 0x1810fa2da: mov rcx, r9
    rcx = v3788;

    // 0x1810fa2e1: mov rdi, r9
    rdi = v3788;

    // 0x1810fa302: mov rsi, rax
    rsi = v3837;

    // 0x1810fa313: mov r8, r14
    r8 = v2794;

    // 0x1810fa316: xor r8, rax
    r8 = v3857;

    // 0x1810fa31d: mov rcx, r8
    rcx = v3868;

    // 0x1810fa324: mov r9, r8
    r9 = v3868;

    // 0x1810fa345: mov rcx, rax
    rcx = v3917;

    // 0x1810fa34f: imul rdx, r10
    rdx = t47;

    // 0x1810fa35e: mov r13, r12
    r13 = v2796;

    // 0x1810fa377: sub r8, rdx
    r8 = t48;

    // 0x1810fa37e: mov rax, rsi
    rax = v3844;

    // 0x1810fa391: mov r10, r14
    r10 = v2794;

    // 0x1810fa394: xor r10, r9
    r10 = v4003;

    // 0x1810fa39b: mov rcx, r10
    rcx = v4014;

    // 0x1810fa3a2: mov r11, r10
    r11 = v4014;

    // 0x1810fa3dd: mov r9, rcx
    r9 = v4096;

    // 0x1810fa3ee: mov rsi, r14
    rsi = v2794;

    // 0x1810fa3f1: xor rsi, rax
    rsi = v4116;

    // 0x1810fa3f8: mov rcx, rsi
    rcx = v4127;

    // 0x1810fa3ff: mov r10, rsi
    r10 = v4127;

    // 0x1810fa413: add r8, rdx
    r8 = v3937;

    // 0x1810fa416: sub r10, r8
    r10 = t49;

    // 0x1810fa423: add r11, r10
    r11 = t50;

    // 0x1810fa42a: add r11, r8
    r11 = v4174;

    // 0x1810fa437: mov rdi, r14
    rdi = v2794;

    // 0x1810fa43a: xor rdi, rax
    rdi = v4212;

    // 0x1810fa441: mov rcx, rdi
    rcx = v4223;

    // 0x1810fa448: mov rdx, rdi
    rdx = v4223;

    // 0x1810fa44f: shr rdx, cl
    rdx = v4238;

    // 0x1810fa45c: mov r8, r14
    r8 = v2794;

    // 0x1810fa45f: xor r8, rsi
    r8 = v4252;

    // 0x1810fa466: mov rcx, r8
    rcx = v4263;

    // 0x1810fa46d: mov r10, r8
    r10 = v4263;

    // 0x1810fa49f: mov rdi, r14
    rdi = v2794;

    // 0x1810fa4a2: xor rdi, rsi
    rdi = v4330;

    // 0x1810fa4a9: mov rcx, rdi
    rcx = v4341;

    // 0x1810fa4b0: mov r8, rdi
    r8 = v4341;

    // 0x1810fa4e5: sub r12, r11
    r12 = t51;

    // 0x1810fa506: mov rdi, r14
    rdi = v2794;

    // 0x1810fa509: xor rdi, rsi
    rdi = v4444;

    // 0x1810fa510: mov rcx, rdi
    rcx = v4455;

    // 0x1810fa517: mov r10, rdi
    r10 = v4455;

    // 0x1810fa53b: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x1810fa53f: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x1810fa546: mov rcx, qword ptr [r8 + 8]
    rcx = v2059;

    // 0x1810fa551: mov rcx, qword ptr [r8 + 0x38]
    rcx = v2050;

    // 0x1810fa55c: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x1810fa564: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x1810fa56f: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x1810fa57d: mov r10, qword ptr [r8 + 0xa0]
    r10 = v2055;

    // 0x1810fa584: mov r9, qword ptr [r8 + 0xb8]
    r9 = v2054;

    // 0x1810fa58b: mov rcx, qword ptr [r8 + 0xc0]
    rcx = v2398;

    // 0x1810fa599: mov rcx, qword ptr [r8 + 0xc8]
    rcx = v2051;

    // 0x1810fa5a7: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x1810fa5b5: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2058;

    // 0x1810fa5c0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2890;

    // 0x1810fa5d5: mov rsi, rcx
    rsi = v4674;

    // 0x1810fa5e6: mov rdi, r14
    rdi = v2794;

    // 0x1810fa5e9: xor rdi, rax
    rdi = v4694;

    // 0x1810fa5f0: mov rcx, rdi
    rcx = v4705;

    // 0x1810fa5f7: mov r8, rdi
    r8 = v4705;

    // 0x1810fa612: mov rax, r8
    rax = v4745;

    // 0x1810fa615: sub rax, r11
    rax = t52;

    // 0x1810fa618: sub rax, r12
    rax = v4765;

    // 0x1810fa625: add rdi, rax
    rdi = t53;

    // 0x1810fa636: mov rsi, r13
    rsi = v3956;

    // 0x1810fa64d: mov rax, r9
    rax = v4601;

    // 0x1810fa650: xor rax, rdx
    rax = t54;

    // 0x1810fa653: imul rax, rdx
    rax = t55;

    // 0x1810fa657: mov rcx, rax
    rcx = v4831;

    // 0x1810fa65a: shr rcx, 0x3c
    rcx = t56;

    // 0x1810fa65e: mov r13, rax
    r13 = v4831;

    // 0x1810fa661: shr r13, 0x20
    r13 = t57;

    // 0x1810fa665: shr r13, cl
    r13 = t58;

    // 0x1810fa66f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3029;

    // 0x1810fa673: mov r8, qword ptr [rbp - 0x28]
    r8 = v3057;

    // 0x1810fa67b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3173;

    // 0x1810fa683: xor r13, rax
    r13 = t59;

    // 0x1810fa686: imul r13, rdx
    r13 = t60;

    // 0x1810fa694: mov r14, r9
    r14 = v4601;

    // 0x1810fa697: xor r14, rax
    r14 = t61;

    // 0x1810fa69a: imul r14, rax
    r14 = t62;

    // 0x1810fa69e: mov rcx, r14
    rcx = v4921;

    // 0x1810fa6a1: shr rcx, 0x3c
    rcx = t63;

    // 0x1810fa6a5: mov rdx, r14
    rdx = v4921;

    // 0x1810fa6a8: shr rdx, 0x20
    rdx = t64;

    // 0x1810fa6ac: shr rdx, cl
    rdx = t65;

    // 0x1810fa6af: xor rdx, r14
    rdx = t66;

    // 0x1810fa6b2: imul rdx, rax
    rdx = t67;

    // 0x1810fa6b6: xor rdx, r13
    rdx = t68;

    // 0x1810fa6c3: mov r14, r9
    r14 = v4601;

    // 0x1810fa6c6: xor r14, rax
    r14 = t69;

    // 0x1810fa6c9: imul r14, rax
    r14 = t70;

    // 0x1810fa6cd: mov rcx, r14
    rcx = v4979;

    // 0x1810fa6d0: shr rcx, 0x3c
    rcx = t71;

    // 0x1810fa6d4: mov r15, r14
    r15 = v4979;

    // 0x1810fa6d7: shr r15, 0x20
    r15 = t72;

    // 0x1810fa6db: shr r15, cl
    r15 = t73;

    // 0x1810fa6e8: xor rcx, rdx
    rcx = t74;

    // 0x1810fa6eb: xor r15, r14
    r15 = t75;

    // 0x1810fa6ee: imul r15, rax
    r15 = t76;

    // 0x1810fa6f2: xor r15, r13
    r15 = t77;

    // 0x1810fa6ff: xor rax, r15
    rax = t78;

    // 0x1810fa70a: add r14, r11
    r14 = v4204;

    // 0x1810fa717: sub r15, r14
    r15 = t79;

    // 0x1810fa725: or rax, rcx
    rax = t80;

    // 0x1810fa728: sete dl
    rdx = t81;

    // 0x1810fa735: mov r8, r9
    r8 = v4601;

    // 0x1810fa738: xor r8, rax
    r8 = t82;

    // 0x1810fa73b: imul r8, rax
    r8 = t83;

    // 0x1810fa73f: mov rcx, r8
    rcx = v5110;

    // 0x1810fa742: shr rcx, 0x3c
    rcx = t84;

    // 0x1810fa746: mov rsi, r8
    rsi = v5110;

    // 0x1810fa749: shr rsi, 0x20
    rsi = t85;

    // 0x1810fa74d: shr rsi, cl
    rsi = t86;

    // 0x1810fa750: xor rsi, r8
    rsi = t87;

    // 0x1810fa753: imul rsi, rax
    rsi = t88;

    // 0x1810fa759: xor rsi, r13
    rsi = t89;

    // 0x1810fa76b: sete cl
    rcx = t90;

    // 0x1810fa76e: mov r8, rcx
    r8 = v5181;

    // 0x1810fa77b: xor r9, rax
    r9 = t91;

    // 0x1810fa77e: imul r9, rax
    r9 = t92;

    // 0x1810fa782: mov rcx, r9
    rcx = v5194;

    // 0x1810fa785: shr rcx, 0x3c
    rcx = t93;

    // 0x1810fa789: mov rsi, r9
    rsi = v5194;

    // 0x1810fa78c: shr rsi, 0x20
    rsi = t94;

    // 0x1810fa790: shr rsi, cl
    rsi = t95;

    // 0x1810fa799: xor rsi, r9
    rsi = t96;

    // 0x1810fa79c: imul rsi, rax
    rsi = t97;

    // 0x1810fa7a0: xor rsi, r13
    rsi = t98;

    // 0x1810fa7a3: sub rsi, r11
    rsi = t99;

    // 0x1810fa7a6: sub rsi, r12
    rsi = v5250;

    // 0x1810fa7a9: sub rsi, rdi
    rsi = v5258;

    // 0x1810fa7ac: sub rsi, r15
    rsi = v5266;

    // 0x1810fa7b9: add rax, rsi
    rax = t100;

    // 0x1810fa7bc: add r14, qword ptr [rbp - 0x40]
    r14 = t101;

    // 0x1810fa7c0: add r14, r15
    r14 = v5292;

    // 0x1810fa7cd: add rcx, r14
    rcx = t102;

    // 0x1810fa7d4: mov r14, r8
    r14 = v5225;

    // 0x1810fa7db: add rcx, rax
    rcx = v5310;

    // 0x1810fa7ec: mov r15, qword ptr [rbp - 0x58]
    r15 = v3956;

    // 0x1810fa800: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4072;

    // 0x1810fa80b: xor rax, qword ptr [rbp - 0x78]
    rax = t103;

    // 0x1810fa80f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4534;

    // 0x1810fa816: mov rdx, r8
    rdx = v5391;

    // 0x1810fa819: sub rdx, rax
    rdx = t104;

    // 0x1810fa81c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4674;

    // 0x1810fa820: or rbx, qword ptr [rbp - 0x88]
    rbx = v4418;

    // 0x1810fa827: mov sil, byte ptr [rbp - 1]
    rsi = t105;

    // 0x1810fa82b: mov cl, byte ptr [rbp - 0x48]
    rcx = t106;

    // 0x1810fa82e: or sil, cl
    rsi = t107;

    // 0x1810fa846: imul r9, r8
    r9 = t108;

    // 0x1810fa858: or rsi, rbx
    rsi = v5452;

    // 0x1810fa85b: imul rsi, rdx
    rsi = v5395;

    // 0x1810fa85f: sub r9, rax
    r9 = t109;

    // 0x1810fa862: sub r9, rsi
    r9 = t110;

    // 0x1810fa865: sub rdx, rsi
    rdx = t111;

    // 0x1810fa868: add rsi, rax
    rsi = t112;

    // 0x1810fa86b: mov r8, qword ptr [rbp - 0x20]
    r8 = v5073;

    // 0x1810fa873: add rsi, r9
    rsi = v5500;

    // 0x1810fa876: sub rdx, r9
    rdx = v5492;

    // 0x1810fa87d: add rdx, rsi
    rdx = v5514;

    // 0x1810fa880: mov r13, qword ptr [rbp - 0x10]
    r13 = v4096;

    // 0x1810fa884: or r13, qword ptr [rbp - 0xb8]
    r13 = v3960;

    // 0x1810fa895: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4547;

    // 0x1810fa89c: imul rsi, rdi
    rsi = t113;

    // 0x1810fa8aa: imul r9, rdi
    r9 = t114;

    // 0x1810fa8ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4642;

    // 0x1810fa8b2: sub rdi, rcx
    rdi = t115;

    // 0x1810fa8b5: mov r12, qword ptr [rbp - 0x70]
    r12 = v3746;

    // 0x1810fa8b9: mov r11, r12
    r11 = v5575;

    // 0x1810fa8bc: imul r11, rdi
    r11 = t116;

    // 0x1810fa8c0: lea r14, [r11 + rcx]
    r14 = t117;

    // 0x1810fa8c4: sub rax, r14
    rax = t118;

    // 0x1810fa8cf: sub rsi, r14
    rsi = t119;

    // 0x1810fa8d2: sub r9, r14
    r9 = t120;

    // 0x1810fa8d5: add r14, rax
    r14 = v5583;

    // 0x1810fa8d8: sub rsi, rax
    rsi = v5608;

    // 0x1810fa8db: sub r9, rax
    r9 = v5616;

    // 0x1810fa8de: add rax, r11
    rax = v5579;

    // 0x1810fa8e1: sub rdi, rax
    rdi = t121;

    // 0x1810fa8e4: mov r11, rbx
    r11 = v5405;

    // 0x1810fa8ef: add r14, rsi
    r14 = v5624;

    // 0x1810fa8f2: sub r9, rsi
    r9 = v5640;

    // 0x1810fa8f5: sub rdi, rsi
    rdi = v5656;

    // 0x1810fa8f8: mov rcx, r8
    rcx = v5508;

    // 0x1810fa8ff: add r14, r9
    r14 = v5681;

    // 0x1810fa902: sub rdi, r9
    rdi = v5697;

    // 0x1810fa905: mov r8, qword ptr [rbp - 0x28]
    r8 = v5225;

    // 0x1810fa90d: add rdi, r14
    rdi = v5711;

    // 0x1810fa91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4573;

    // 0x1810fa924: sub rbx, rax
    rbx = t122;

    // 0x1810fa931: add rbx, rsi
    rbx = t123;

    // 0x1810fa934: mov r9, r12
    r9 = v5575;

    // 0x1810fa937: imul r9, rbx
    r9 = t124;

    // 0x1810fa93b: sub r10, r9
    r10 = t125;

    // 0x1810fa93e: sub r10, rax
    r10 = t126;

    // 0x1810fa941: add r10, rsi
    r10 = t127;

    // 0x1810fa944: sub rbx, r9
    rbx = t128;

    // 0x1810fa947: add r9, rax
    r9 = t129;

    // 0x1810fa94e: sub rbx, r10
    rbx = v5800;

    // 0x1810fa951: add r9, r10
    r9 = v5808;

    // 0x1810fa95e: add r10, r9
    r10 = t130;

    // 0x1810fa961: mov rsi, r8
    rsi = v5727;

    // 0x1810fa964: or rsi, rcx
    rsi = v5705;

    // 0x1810fa967: mov r13, rsi
    r13 = v5848;

    // 0x1810fa96a: or r13, r11
    r13 = v5664;

    // 0x1810fa971: add r10, rbx
    r10 = v5838;

    // 0x1810fa97e: mov rax, qword ptr [rbp - 0x78]
    rax = v3362;

    // 0x1810fa982: mov r9, rax
    r9 = v5878;

    // 0x1810fa985: and r9, r14
    r9 = t131;

    // 0x1810fa991: lea r9, [r11 + r9*2]
    r9 = t132;

    // 0x1810fa995: add r14, rax
    r14 = t133;

    // 0x1810fa998: mov r11, r14
    r11 = v5900;

    // 0x1810fa99b: sub r14, r9
    r14 = t134;

    // 0x1810fa9a8: mov rbx, rax
    rbx = v5878;

    // 0x1810fa9ab: and rbx, r9
    rbx = t135;

    // 0x1810fa9ae: and r11, r9
    r11 = t136;

    // 0x1810fa9b1: and r14, r9
    r14 = t137;

    // 0x1810fa9b4: mov r9, rax
    r9 = v5878;

    // 0x1810fa9b7: shr r9, 0x26
    r9 = t138;

    // 0x1810fa9bb: shr rax, 0x25
    rax = t139;

    // 0x1810fa9bf: and eax, 0x62faaa
    rax = t140;

    // 0x1810fa9ca: seta r15b
    r15 = t141;

    // 0x1810fa9ce: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3266;

    // 0x1810fa9d5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3334;

    // 0x1810fa9e4: or r15d, eax
    r15 = t142;

    // 0x1810fa9ea: mov r12, qword ptr [rbp - 0x68]
    r12 = v2792;

    // 0x1810fa9ee: mov rax, qword ptr [rbp - 0x30]
    rax = v5335;

    // 0x1810faa00: adc r9d, 0
    r9 = t143;

    // 0x1810faa09: sub r9d, r15d
    r9 = t144;

    // 0x1810faa0c: add r9d, 0x317d55
    r9 = t145;

    // 0x1810faa13: shl r9, 0x26
    r9 = t146;

    // 0x1810faa17: or r9, r14
    r9 = t147;

    // 0x1810faa24: mov rax, qword ptr [rbp - 0x58]
    rax = v3956;

    // 0x1810faa42: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4586;

    // 0x1810faa49: imul r10, r14
    r10 = t148;

    // 0x1810faa4d: sub r14, r9
    r14 = t149;

    // 0x1810faa50: mov r15, r14
    r15 = v6129;

    // 0x1810faa53: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3746;

    // 0x1810faa57: imul r15, rcx
    r15 = t150;

    // 0x1810faa5b: add r9, r15
    r9 = t151;

    // 0x1810faa6b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4603;

    // 0x1810faa75: sub r11, r9
    r11 = t152;

    // 0x1810faa78: add rdi, r11
    rdi = t153;

    // 0x1810faa80: sub r10, r9
    r10 = t154;

    // 0x1810faa83: add r9, rdi
    r9 = v6145;

    // 0x1810faa86: sub r10, rdi
    r10 = v6192;

    // 0x1810faa89: add rdi, r15
    rdi = v6141;

    // 0x1810faa8c: sub r14, rdi
    r14 = t155;

    // 0x1810faa94: add r9, r10
    r9 = v6200;

    // 0x1810faa97: sub r14, r10
    r14 = v6224;

    // 0x1810faa9e: add r14, r9
    r14 = v6236;

    // 0x1810faad1: mov r15, rcx
    r15 = v6139;

    // 0x1810faad4: imul r9, rcx
    r9 = t156;

    // 0x1810faae2: imul r10, rcx
    r10 = t157;

    // 0x1810faae6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4616;

    // 0x1810faaed: lea r14, [r8 + rcx]
    r14 = t158;

    // 0x1810faaf1: imul r15, r14
    r15 = t159;

    // 0x1810faaf5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4629;

    // 0x1810faafc: sub rsi, rdx
    rsi = t160;

    // 0x1810fab0f: sub rdx, r15
    rdx = t161;

    // 0x1810fab1c: add rbx, rdx
    rbx = t162;

    // 0x1810fab29: imul rdx, rcx
    rdx = t163;

    // 0x1810fab37: imul rax, rcx
    rax = t164;

    // 0x1810fab3b: add rdx, r8
    rdx = t165;

    // 0x1810fab3e: add rax, r8
    rax = t166;

    // 0x1810fab41: sub rdx, r15
    rdx = t167;

    // 0x1810fab44: sub rax, r15
    rax = t168;

    // 0x1810fab47: sub r14, r15
    r14 = t169;

    // 0x1810fab4a: add r15, rdi
    r15 = t170;

    // 0x1810fab4d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5544;

    // 0x1810fab55: sub rdx, rbx
    rdx = v6398;

    // 0x1810fab58: sub rax, rbx
    rax = v6406;

    // 0x1810fab5b: sub r14, rbx
    r14 = v6414;

    // 0x1810fab5e: add r15, rbx
    r15 = v6422;

    // 0x1810fab61: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5405;

    // 0x1810fab69: sub rax, rdx
    rax = v6444;

    // 0x1810fab6c: sub r14, rdx
    r14 = v6452;

    // 0x1810fab6f: add r15, rdx
    r15 = v6460;

    // 0x1810fab72: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5073;

    // 0x1810fab7a: sub r14, rax
    r14 = v6482;

    // 0x1810fab7d: add r15, rax
    r15 = v6490;

    // 0x1810fab8a: add rdx, r15
    rdx = t171;

    // 0x1810fab8d: mov r15, qword ptr [rbp - 0x28]
    r15 = v5225;

    // 0x1810fab95: add rdx, r14
    rdx = v6522;

    // 0x1810fabaa: add rdx, rsi
    rdx = t172;

    // 0x1810fabad: or r13, qword ptr [rbp - 0x48]
    r13 = v5452;

    // 0x1810fabb1: imul rdx, r13
    rdx = v6557;

    // 0x1810fabb5: add r11, rdx
    r11 = t173;

    // 0x1810fabc0: mov rax, qword ptr [rbp - 0x60]
    rax = v4642;

    // 0x1810fabc4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2794;

    // 0x1810fabcb: sub rax, rcx
    rax = v6595;

    // 0x1810fabce: imul rax, r13
    rax = v6599;

    // 0x1810fabd2: add rax, rcx
    rax = v6607;

    // 0x1810fabe7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3582;

    // 0x1810fabee: sub rax, rdx
    rax = t174;

    // 0x1810fabf9: add rax, rdx
    rax = v6632;

    // 0x1810fabfc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4745;

    // 0x1810fac03: sub rcx, rax
    rcx = t175;

    // 0x1810fac10: add rdx, rcx
    rdx = t176;

    // 0x1810fac18: add rdx, rax
    rdx = v6646;

    // 0x1810fac25: sub rax, rdx
    rax = t177;

    // 0x1810fac28: add rdx, qword ptr [rbp - 0x40]
    rdx = t178;

    // 0x1810fac36: add rsi, rdx
    rsi = t179;

    // 0x1810fac3d: add rsi, rax
    rsi = v6706;

    // 0x1810fac52: add rax, r10
    rax = t180;

    // 0x1810fac59: sub r10, rax
    r10 = v6312;

    // 0x1810fac66: add rdx, r10
    rdx = t181;

    // 0x1810fac6d: sub r10, rdx
    r10 = v6751;

    // 0x1810fac7a: add rsi, r10
    rsi = t182;

    // 0x1810fac81: sub r10, rsi
    r10 = v6773;

    // 0x1810fac8e: add rdi, r10
    rdi = t183;

    // 0x1810fac95: add r9, qword ptr [rbp - 0x80]
    r9 = t184;

    // 0x1810fac99: add r9, rax
    r9 = v6817;

    // 0x1810fac9c: add r9, rdx
    r9 = v6825;

    // 0x1810fac9f: add r9, rsi
    r9 = v6833;

    // 0x1810faca2: add r9, rdi
    r9 = v6841;

    // 0x1810facaf: add rax, r9
    rax = t185;

    // 0x1810facb2: add rax, qword ptr [rbp - 0x30]
    rax = t186;

    // 0x1810facbd: pop rbp
    rbp = v2057;

    // 0x1803fbac7: mov rsp, r12
    rsp = v6011;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5534;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5733;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5868;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6256;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6536;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6576;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6611;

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

    // 0x180006dfe: mov rsi, r8
    rsi = v6907;

    // 0x180006e01: mov r10, rdx
    r10 = v6917;

    // 0x180006e04: mov r11, rcx
    r11 = v6915;

    // 0x180006e25: mov r8, r10
    r8 = v7085;

    // 0x180006e28: imul r8, rdx
    r8 = t187;

    // 0x180006e2c: mov r14, r8
    r14 = v7097;

    // 0x180006e2f: shr r14, 0x20
    r14 = t188;

    // 0x180006e33: mov rcx, r8
    rcx = v7097;

    // 0x180006e36: shr rcx, 0x3c
    rcx = t189;

    // 0x180006e3a: shr r14, cl
    r14 = t190;

    // 0x180006e3d: xor r14, r8
    r14 = t191;

    // 0x180006e40: imul r14, rdx
    r14 = t192;

    // 0x180006e44: xor r14, r10
    r14 = t193;

    // 0x180006e47: mov r12, qword ptr [rsi + 0x10]
    r12 = 0x0;

    // 0x180006e4b: mov r15, qword ptr [rsi + 0x18]
    r15 = 0x0;

    // 0x180006e4f: mov rcx, r15
    rcx = v7146;

    // 0x180006e52: sub rcx, r12
    rcx = v7148;

    // 0x180006e55: lea rbp, [r12 + r11]
    rbp = v7087;

    // 0x180006e71: imul r13, r14
    r13 = t194;

    // 0x180006e75: xor r13, rax
    r13 = t195;

    // 0x180006e82: imul rax, r14
    rax = t196;

    // 0x180006e86: mov rdi, rax
    rdi = v7195;

    // 0x180006e89: xor rdi, rdx
    rdi = t197;

    // 0x180006e96: imul rcx, r14
    rcx = t198;

    // 0x180006ea4: xor r11, rcx
    r11 = t199;

    // 0x180006eb1: mov r8, r15
    r8 = v7146;

    // 0x180006eb4: mov ecx, r11d
    rcx = t200;

    // 0x180006eba: xor rax, rdx
    rax = t201;

    // 0x180006ebd: xor rax, r8
    rax = v7254;

    // 0x180006ec5: mov rax, rbp
    rax = v7158;

    // 0x180006ec8: or rax, r13
    rax = t202;

    // 0x180006ecb: add r8, r15
    r8 = v7146;

    // 0x180006ed1: cmova r8, rax
    r8 = t203;

    // 0x180006ed5: mov rdi, r8
    rdi = v7302;

    // 0x180006ed8: lea rdx, [rdi + r11]
    rdx = t204;

    // 0x180006ee6: imul rax, r14
    rax = t205;

    // 0x180006ef9: xor rcx, r10
    rcx = t206;

    // 0x180006efc: xor rcx, rax
    rcx = t207;

    // 0x180006f09: imul rax, r14
    rax = t208;

    // 0x180006f14: sub r8, rax
    r8 = t209;

    // 0x180006f1c: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee7f = t217;
    *(uint8_t*)0x7fff001fee7e = t218;
    *(uint8_t*)0x7fff001fee7d = t219;
    *(uint8_t*)0x7fff001fee7c = t220;
    *(uint8_t*)0x7fff001fee7b = t221;
    *(uint8_t*)0x7fff001fee7a = t222;
    *(uint8_t*)0x7fff001fee79 = t223;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001feebf = t231;
    *(uint8_t*)0x7fff001feebe = t232;
    *(uint8_t*)0x7fff001feebd = t233;
    *(uint8_t*)0x7fff001feebc = t234;
    *(uint8_t*)0x7fff001feebb = t235;
    *(uint8_t*)0x7fff001feeba = t236;
    *(uint8_t*)0x7fff001feeb9 = t237;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t238;
    *(uint8_t*)0x7fff001feec6 = t239;
    *(uint8_t*)0x7fff001feec5 = t240;
    *(uint8_t*)0x7fff001feec4 = t241;
    *(uint8_t*)0x7fff001feec3 = t242;
    *(uint8_t*)0x7fff001feec2 = t243;
    *(uint8_t*)0x7fff001feec1 = t244;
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
    *(uint8_t*)0x7fff001feee7 = t245;
    *(uint8_t*)0x7fff001feee6 = t246;
    *(uint8_t*)0x7fff001feee5 = t247;
    *(uint8_t*)0x7fff001feee4 = t248;
    *(uint8_t*)0x7fff001feee3 = t249;
    *(uint8_t*)0x7fff001feee2 = t250;
    *(uint8_t*)0x7fff001feee1 = t251;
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
    *(uint8_t*)0x7fff001feeff = t252;
    *(uint8_t*)0x7fff001feefe = t253;
    *(uint8_t*)0x7fff001feefd = t254;
    *(uint8_t*)0x7fff001feefc = t255;
    *(uint8_t*)0x7fff001feefb = t256;
    *(uint8_t*)0x7fff001feefa = t257;
    *(uint8_t*)0x7fff001feef9 = t258;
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
    *(uint8_t*)0x7fff001fef0f = t259;
    *(uint8_t*)0x7fff001fef0e = t260;
    *(uint8_t*)0x7fff001fef0d = t261;
    *(uint8_t*)0x7fff001fef0c = t262;
    *(uint8_t*)0x7fff001fef0b = t263;
    *(uint8_t*)0x7fff001fef0a = t264;
    *(uint8_t*)0x7fff001fef09 = t265;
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
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef7f = t280;
    *(uint8_t*)0x7fff001fef7e = t281;
    *(uint8_t*)0x7fff001fef7d = t282;
    *(uint8_t*)0x7fff001fef7c = t283;
    *(uint8_t*)0x7fff001fef7b = t284;
    *(uint8_t*)0x7fff001fef7a = t285;
    *(uint8_t*)0x7fff001fef79 = t286;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t287;
    *(uint8_t*)0x7fff001fefbe = t288;
    *(uint8_t*)0x7fff001fefbd = t289;
    *(uint8_t*)0x7fff001fefbc = t290;
    *(uint8_t*)0x7fff001fefbb = t291;
    *(uint8_t*)0x7fff001fefba = t292;
    *(uint8_t*)0x7fff001fefb9 = t293;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f0ed8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801c0c88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801c0c99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810f9fd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810f9ff0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x1810fa00e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb67201f57f29f6fc;

    // 0x1810fa023: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf33a0c1c2c8852ac;

    // 0x1810fa029: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1810fa036: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf33a0c1c2c8852ab;

    // 0x1810fa048: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2890;

    // 0x1810fa069: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1810fa087: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa0aa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3029;

    // 0x1810fa0b8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3057;

    // 0x1810fa0c3: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1810fa0d9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa0f9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3173;

    // 0x1810fa104: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1810fa113: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fa128: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3266;

    // 0x1810fa162: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xed;
    *(uint64_t*)0x7fff001fed40 = v3334;

    // 0x1810fa1db: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t294;
    *(uint8_t*)0x7fff001fedbe = t295;
    *(uint8_t*)0x7fff001fedbd = t296;
    *(uint8_t*)0x7fff001fedbc = t297;
    *(uint8_t*)0x7fff001fedbb = t298;
    *(uint8_t*)0x7fff001fedba = t299;
    *(uint8_t*)0x7fff001fedb9 = t300;
    *(uint64_t*)0x7fff001fedb8 = v3362;

    // 0x1810fa22a: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x23;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0x6b;
    *(uint8_t*)0x7fff001fede4 = 0x5f;
    *(uint32_t*)0x7fff001fede4 = 0x23136b5f;

    // 0x1810fa230: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t301;
    *(uint8_t*)0x7fff001fed36 = t302;
    *(uint8_t*)0x7fff001fed35 = t303;
    *(uint8_t*)0x7fff001fed34 = t304;
    *(uint8_t*)0x7fff001fed33 = t305;
    *(uint8_t*)0x7fff001fed32 = t306;
    *(uint8_t*)0x7fff001fed31 = t307;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x1810fa287: cmp r9, rax
    *(bytes<0>*)<sym> = t308;

    // 0x1810fa2b5: and r9d, ebx
    *(bytes<0>*)<sym> = t309;

    // 0x1810fa2bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t310;
    *(uint8_t*)0x7fff001fedc6 = t311;
    *(uint8_t*)0x7fff001fedc5 = t312;
    *(uint8_t*)0x7fff001fedc4 = t313;
    *(uint8_t*)0x7fff001fedc3 = t314;
    *(uint8_t*)0x7fff001fedc2 = t315;
    *(uint8_t*)0x7fff001fedc1 = t316;
    *(uint64_t*)0x7fff001fedc0 = v3746;

    // 0x1810fa305: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3837;

    // 0x1810fa348: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x4b;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0xc8;
    *(uint8_t*)0x7fff001fed84 = 0x32;
    *(uint8_t*)0x7fff001fed83 = 0x95;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0xf6;
    *(uint64_t*)0x7fff001fed80 = v3917;

    // 0x1810fa358: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810fa366: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3960;

    // 0x1810fa3c8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x70;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0xdd;
    *(uint8_t*)0x7fff001fed8c = 0x3c;
    *(uint8_t*)0x7fff001fed8b = 0x8d;
    *(uint8_t*)0x7fff001fed8a = 0x4e;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v4072;

    // 0x1810fa3e0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4096;

    // 0x1810fa4eb: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4418;

    // 0x1810fa538: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xedec1f69576b4d8f;

    // 0x1810fa542: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x18;
    *(uint8_t*)0x7fff001fedf6 = 0x60;
    *(uint8_t*)0x7fff001fedf5 = 0x8a;
    *(uint8_t*)0x7fff001fedf4 = 0x88;
    *(uint8_t*)0x7fff001fedf3 = 0xd1;
    *(uint8_t*)0x7fff001fedf2 = 0xd9;
    *(uint8_t*)0x7fff001fedf1 = 0xdf;
    *(uint64_t*)0x7fff001fedf0 = v4521;

    // 0x1810fa54a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t317;
    *(uint8_t*)0x7fff001fed9e = t318;
    *(uint8_t*)0x7fff001fed9d = t319;
    *(uint8_t*)0x7fff001fed9c = t320;
    *(uint8_t*)0x7fff001fed9b = t321;
    *(uint8_t*)0x7fff001fed9a = t322;
    *(uint8_t*)0x7fff001fed99 = t323;
    *(uint64_t*)0x7fff001fed98 = v4534;

    // 0x1810fa555: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t324;
    *(uint8_t*)0x7fff001fed96 = t325;
    *(uint8_t*)0x7fff001fed95 = t326;
    *(uint8_t*)0x7fff001fed94 = t327;
    *(uint8_t*)0x7fff001fed93 = t328;
    *(uint8_t*)0x7fff001fed92 = t329;
    *(uint8_t*)0x7fff001fed91 = t330;
    *(uint64_t*)0x7fff001fed90 = v4547;

    // 0x1810fa560: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v4560;

    // 0x1810fa568: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t331;
    *(uint8_t*)0x7fff001feda6 = t332;
    *(uint8_t*)0x7fff001feda5 = t333;
    *(uint8_t*)0x7fff001feda4 = t334;
    *(uint8_t*)0x7fff001feda3 = t335;
    *(uint8_t*)0x7fff001feda2 = t336;
    *(uint8_t*)0x7fff001feda1 = t337;
    *(uint64_t*)0x7fff001feda0 = v4573;

    // 0x1810fa576: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v4586;

    // 0x1810fa592: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v4603;

    // 0x1810fa5a0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t345;
    *(uint8_t*)0x7fff001fed5e = t346;
    *(uint8_t*)0x7fff001fed5d = t347;
    *(uint8_t*)0x7fff001fed5c = t348;
    *(uint8_t*)0x7fff001fed5b = t349;
    *(uint8_t*)0x7fff001fed5a = t350;
    *(uint8_t*)0x7fff001fed59 = t351;
    *(uint64_t*)0x7fff001fed58 = v4616;

    // 0x1810fa5ae: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t352;
    *(uint8_t*)0x7fff001fed56 = t353;
    *(uint8_t*)0x7fff001fed55 = t354;
    *(uint8_t*)0x7fff001fed54 = t355;
    *(uint8_t*)0x7fff001fed53 = t356;
    *(uint8_t*)0x7fff001fed52 = t357;
    *(uint8_t*)0x7fff001fed51 = t358;
    *(uint64_t*)0x7fff001fed50 = v4629;

    // 0x1810fa5bc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v4642;

    // 0x1810fa5c4: mov qword ptr [rcx + r14], r14
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa5d8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4674;

    // 0x1810fa60b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xfe;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xde;
    *(uint8_t*)0x7fff001fed4c = 0xb1;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0xd8;
    *(uint8_t*)0x7fff001fed49 = 0x69;
    *(uint64_t*)0x7fff001fed48 = v4745;

    // 0x1810fa639: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x2c;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0x4;
    *(uint8_t*)0x7fff001feddb = 0xdc;
    *(uint8_t*)0x7fff001fedda = 0xec;
    *(uint8_t*)0x7fff001fedd9 = 0x72;
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1810fa63d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6d02466a6685d388;

    // 0x1810fa668: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x1810fa677: mov qword ptr [r8 + rcx], r14
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa67f: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x1810fa71d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5073;

    // 0x1810fa768: cmp rsi, rax
    *(bytes<0>*)<sym> = t366;

    // 0x1810fa7d7: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5225;

    // 0x1810fa7de: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t367;
    *(uint8_t*)0x7fff001fee06 = t368;
    *(uint8_t*)0x7fff001fee05 = t369;
    *(uint8_t*)0x7fff001fee04 = t370;
    *(uint8_t*)0x7fff001fee03 = t371;
    *(uint8_t*)0x7fff001fee02 = t372;
    *(uint8_t*)0x7fff001fee01 = t373;
    *(uint64_t*)0x7fff001fee00 = v5335;

    // 0x1810fa854: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5452;

    // 0x1810fa8cb: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5544;

    // 0x1810fa8e7: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5405;

    // 0x1810fa9bf: and eax, 0x62faaa
    *(bytes<0>*)<sym> = t374;

    // 0x1810fa9c7: cmp r14, r11
    *(bytes<0>*)<sym> = t375;

    // 0x1810fa9df: mov word ptr [r8 + r12], cx
    *(uint8_t*)0x7fff001fed29 = 0x6b;
    *(uint16_t*)0x7fff001fed28 = 0x6b5f;

    // 0x1810fa9e4: or r15d, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1810fa9e7: cmp r11, rbx
    *(bytes<0>*)<sym> = t377;

    // 0x1810fa9f2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6013;

    // 0x1810fa9f6: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v5534;

    // 0x1810fa9fb: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v5733;

    // 0x1810faa00: adc r9d, 0
    *(bytes<0>*)<sym> = t399;

    // 0x1810faa04: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t400;
    *(uint8_t*)0x7fff001feebe = t401;
    *(uint8_t*)0x7fff001feebd = t402;
    *(uint8_t*)0x7fff001feebc = t403;
    *(uint8_t*)0x7fff001feebb = t404;
    *(uint8_t*)0x7fff001feeba = t405;
    *(uint8_t*)0x7fff001feeb9 = t406;
    *(uint64_t*)0x7fff001feeb8 = v5868;

    // 0x1810faa09: sub r9d, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1810faa0c: add r9d, 0x317d55
    *(bytes<0>*)<sym> = t408;

    // 0x1810faaa1: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t409;
    *(uint8_t*)0x7fff001feec6 = t410;
    *(uint8_t*)0x7fff001feec5 = t411;
    *(uint8_t*)0x7fff001feec4 = t412;
    *(uint8_t*)0x7fff001feec3 = t413;
    *(uint8_t*)0x7fff001feec2 = t414;
    *(uint8_t*)0x7fff001feec1 = t415;
    *(uint64_t*)0x7fff001feec0 = v6256;

    // 0x1810fab98: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t416;
    *(uint8_t*)0x7fff001fef0e = t417;
    *(uint8_t*)0x7fff001fef0d = t418;
    *(uint8_t*)0x7fff001fef0c = t419;
    *(uint8_t*)0x7fff001fef0b = t420;
    *(uint8_t*)0x7fff001fef0a = t421;
    *(uint8_t*)0x7fff001fef09 = t422;
    *(uint64_t*)0x7fff001fef08 = v6536;

    // 0x1810fabb8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v6576;

    // 0x1810fabd5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
    *(uint64_t*)0x7fff001fef60 = v6611;

    // 0x1810fac40: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v6718;

    // 0x1803fbaca: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x1803fbacf;

    // 0x1803fbad7: call 0x180006dee
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x1803fbadc;

    // 0x180006dee: push r15
    *(uint8_t*)0x7fff001feff7 = t444;
    *(uint8_t*)0x7fff001feff6 = t445;
    *(uint8_t*)0x7fff001feff5 = t446;
    *(uint8_t*)0x7fff001feff4 = t447;
    *(uint8_t*)0x7fff001feff3 = t448;
    *(uint8_t*)0x7fff001feff2 = t449;
    *(uint8_t*)0x7fff001feff1 = t450;
    *(uint64_t*)0x7fff001feff0 = v6923;

    // 0x180006df0: push r14
    *(uint8_t*)0x7fff001fefef = t451;
    *(uint8_t*)0x7fff001fefee = t452;
    *(uint8_t*)0x7fff001fefed = t453;
    *(uint8_t*)0x7fff001fefec = t454;
    *(uint8_t*)0x7fff001fefeb = t455;
    *(uint8_t*)0x7fff001fefea = t456;
    *(uint8_t*)0x7fff001fefe9 = t457;
    *(uint64_t*)0x7fff001fefe8 = v6927;

    // 0x180006df2: push r13
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v6947;

    // 0x180006df4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6937;

    // 0x180006df6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t465;
    *(uint8_t*)0x7fff001fefd6 = t466;
    *(uint8_t*)0x7fff001fefd5 = t467;
    *(uint8_t*)0x7fff001fefd4 = t468;
    *(uint8_t*)0x7fff001fefd3 = t469;
    *(uint8_t*)0x7fff001fefd2 = t470;
    *(uint8_t*)0x7fff001fefd1 = t471;
    *(uint64_t*)0x7fff001fefd0 = v6943;

    // 0x180006df7: push rdi
    *(uint8_t*)0x7fff001fefcf = t472;
    *(uint8_t*)0x7fff001fefce = t473;
    *(uint8_t*)0x7fff001fefcd = t474;
    *(uint8_t*)0x7fff001fefcc = t475;
    *(uint8_t*)0x7fff001fefcb = t476;
    *(uint8_t*)0x7fff001fefca = t477;
    *(uint8_t*)0x7fff001fefc9 = t478;
    *(uint64_t*)0x7fff001fefc8 = v6901;

    // 0x180006df8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t479;
    *(uint8_t*)0x7fff001fefc6 = t480;
    *(uint8_t*)0x7fff001fefc5 = t481;
    *(uint8_t*)0x7fff001fefc4 = t482;
    *(uint8_t*)0x7fff001fefc3 = t483;
    *(uint8_t*)0x7fff001fefc2 = t484;
    *(uint8_t*)0x7fff001fefc1 = t485;
    *(uint64_t*)0x7fff001fefc0 = v6957;

    // 0x180006df9: push rbx
    *(uint8_t*)0x7fff001fefbf = t486;
    *(uint8_t*)0x7fff001fefbe = t487;
    *(uint8_t*)0x7fff001fefbd = t488;
    *(uint8_t*)0x7fff001fefbc = t489;
    *(uint8_t*)0x7fff001fefbb = t490;
    *(uint8_t*)0x7fff001fefba = t491;
    *(uint8_t*)0x7fff001fefb9 = t492;
    *(uint64_t*)0x7fff001fefb8 = v6935;

    // 0x180006e59: cmp r11, rcx
    *(bytes<0>*)<sym> = v7087;

    // 0x180006e62: mov qword ptr [rsp + 0x30], r11
    *(uint8_t*)0x7fff001fefa7 = t493;
    *(uint8_t*)0x7fff001fefa6 = t494;
    *(uint8_t*)0x7fff001fefa5 = t495;
    *(uint8_t*)0x7fff001fefa4 = t496;
    *(uint8_t*)0x7fff001fefa3 = t497;
    *(uint8_t*)0x7fff001fefa2 = t498;
    *(uint8_t*)0x7fff001fefa1 = t499;
    *(uint64_t*)0x7fff001fefa0 = v7087;

    // 0x180006ea7: test rbp, rbp
    *(bytes<0>*)<sym> = v7158;

    // 0x180006eaa: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fefaf = t500;
    *(uint8_t*)0x7fff001fefae = t501;
    *(uint8_t*)0x7fff001fefad = t502;
    *(uint8_t*)0x7fff001fefac = t503;
    *(uint8_t*)0x7fff001fefab = t504;
    *(uint8_t*)0x7fff001fefaa = t505;
    *(uint8_t*)0x7fff001fefa9 = t506;
    *(uint64_t*)0x7fff001fefa8 = v6929;

    // 0x180006eb4: mov ecx, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x180006ec0: cmp r15, rax
    *(bytes<0>*)<sym> = t508;

    // 0x180006ece: cmp rax, r8
    *(bytes<0>*)<sym> = v7279;

    // 0x180006ef4: mov qword ptr [rsp + 0x28], r10
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
    *(uint64_t*)0x7fff001fef98 = v7085;

    // 0x180006f17: mov qword ptr [rsp + 0x40], r11
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v7216;

    // 0x180006f1c: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x6f;
    *(uint64_t*)0x7fff001fef68 = 0x180006f1f;

    // 0x95a8f85e1067af74: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t523;
    *(uint8_t*)0xe19ba9162b2f1129 = t523;

    // 0x95a8f85e1067af76: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t524;
    *(uint8_t*)0xe19ba9162b2f1129 = t524;

    // 0x95a8f85e1067af78: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t525;
    *(uint8_t*)0xe19ba9162b2f1129 = t525;

    // 0x95a8f85e1067af7a: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t526;
    *(uint8_t*)0xe19ba9162b2f1129 = t526;

    // 0x95a8f85e1067af7c: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t527;
    *(uint8_t*)0xe19ba9162b2f1129 = t527;

    // 0x95a8f85e1067af7e: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t528;
    *(uint8_t*)0xe19ba9162b2f1129 = t528;

    // 0x95a8f85e1067af80: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t529;
    *(uint8_t*)0xe19ba9162b2f1129 = t529;

    // 0x95a8f85e1067af82: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t530;
    *(uint8_t*)0xe19ba9162b2f1129 = t530;

    // 0x95a8f85e1067af84: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t531;
    *(uint8_t*)0xe19ba9162b2f1129 = t531;

    // 0x95a8f85e1067af86: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t532;
    *(uint8_t*)0xe19ba9162b2f1129 = t532;

    // 0x95a8f85e1067af88: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t533;
    *(uint8_t*)0xe19ba9162b2f1129 = t533;

    // 0x95a8f85e1067af8a: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t534;
    *(uint8_t*)0xe19ba9162b2f1129 = t534;

    // 0x95a8f85e1067af8c: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t535;
    *(uint8_t*)0xe19ba9162b2f1129 = t535;

    // 0x95a8f85e1067af8e: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t536;
    *(uint8_t*)0xe19ba9162b2f1129 = t536;

    // 0x95a8f85e1067af90: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t537;
    *(uint8_t*)0xe19ba9162b2f1129 = t537;

    // 0x95a8f85e1067af92: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t538;
    *(uint8_t*)0xe19ba9162b2f1129 = t538;

    // 0x95a8f85e1067af94: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t539;
    *(uint8_t*)0xe19ba9162b2f1129 = t539;

    // 0x95a8f85e1067af96: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t540;
    *(uint8_t*)0xe19ba9162b2f1129 = t540;

    // 0x95a8f85e1067af98: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t541;
    *(uint8_t*)0xe19ba9162b2f1129 = t541;

    // 0x95a8f85e1067af9a: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t542;
    *(uint8_t*)0xe19ba9162b2f1129 = t542;

    // 0x95a8f85e1067af9c: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t543;
    *(uint8_t*)0xe19ba9162b2f1129 = t543;

    // 0x95a8f85e1067af9e: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t544;
    *(uint8_t*)0xe19ba9162b2f1129 = t544;

    // 0x95a8f85e1067afa0: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t545;
    *(uint8_t*)0xe19ba9162b2f1129 = t545;

    // 0x95a8f85e1067afa2: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t546;
    *(uint8_t*)0xe19ba9162b2f1129 = t546;

    // 0x95a8f85e1067afa4: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t547;
    *(uint8_t*)0xe19ba9162b2f1129 = t547;

    // 0x95a8f85e1067afa6: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t548;
    *(uint8_t*)0xe19ba9162b2f1129 = t548;

    // 0x95a8f85e1067afa8: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t549;
    *(uint8_t*)0xe19ba9162b2f1129 = t549;

    // 0x95a8f85e1067afaa: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t550;
    *(uint8_t*)0xe19ba9162b2f1129 = t550;

    // 0x95a8f85e1067afac: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t551;
    *(uint8_t*)0xe19ba9162b2f1129 = t551;

    // 0x95a8f85e1067afae: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t552;
    *(uint8_t*)0xe19ba9162b2f1129 = t552;

    // 0x95a8f85e1067afb0: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t553;
    *(uint8_t*)0xe19ba9162b2f1129 = t553;

    // 0x95a8f85e1067afb2: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t554;
    *(uint8_t*)0xe19ba9162b2f1129 = t554;

    // 0x95a8f85e1067afb4: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t555;
    *(uint8_t*)0xe19ba9162b2f1129 = t555;

    // 0x95a8f85e1067afb6: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t556;
    *(uint8_t*)0xe19ba9162b2f1129 = t556;

    // 0x95a8f85e1067afb8: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t557;
    *(uint8_t*)0xe19ba9162b2f1129 = t557;

    // 0x95a8f85e1067afba: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t558;
    *(uint8_t*)0xe19ba9162b2f1129 = t558;

    // 0x95a8f85e1067afbc: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t559;
    *(uint8_t*)0xe19ba9162b2f1129 = t559;

    // 0x95a8f85e1067afbe: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t560;
    *(uint8_t*)0xe19ba9162b2f1129 = t560;

    // 0x95a8f85e1067afc0: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t561;
    *(uint8_t*)0xe19ba9162b2f1129 = t561;

    // 0x95a8f85e1067afc2: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t562;
    *(uint8_t*)0xe19ba9162b2f1129 = t562;

    // 0x95a8f85e1067afc4: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t563;
    *(uint8_t*)0xe19ba9162b2f1129 = t563;

    // 0x95a8f85e1067afc6: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t564;
    *(uint8_t*)0xe19ba9162b2f1129 = t564;

    // 0x95a8f85e1067afc8: add byte ptr [rax], al
    *(uint8_t*)0xe19ba9162b2f1129 = t565;
    *(uint8_t*)0xe19ba9162b2f1129 = t565;
```
