# Devirtualized pseudocode — chain bdll_1803c35ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c35ca` |
| seed | `0x2e131dbbedaa853e` |
| insns_emulated | `3533` |
| expected_insns | `821` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7cf239bc23e11dac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 823 |
| raw mem_writes | 6329 |
| stmts after lifting | 2044 |
| constant-only writes before fold | 1103 |
| constant-only writes after fold  | 1103 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 531 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x7cf239bc23e10964
   rcx = 0x5397ff5d5b3c69c3
   rdx = 0xd5c11cf303e7c0f4
   r12 = 0x5397ff5d5b3c69c3
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x7cf239bc23e11dae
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
   t49 = (v3988 + v3937)
   t50 = (v4167 - v4174)
   t51 = (v4190 + v4182)
   t52 = (v4408 - v4204)
   t53 = (v4763 - v4204)
   t54 = (v4781 + v4773)
   t55 = (v4822 ^ v4820)
   t56 = (v4824 * v4820)
   t57 = (v4835 >> 0x3c)
   t58 = (v4844 >> 0x20)
   t59 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t60 = (v4853 ^ v4831)
   t61 = (v4899 * v4820)
   t62 = (v4912 ^ v4910)
   t63 = (v4914 * v4910)
   t64 = (v4925 >> 0x3c)
   t65 = (v4934 >> 0x20)
   t66 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t67 = (v4943 ^ v4921)
   t68 = (v4950 * v4910)
   t69 = (v4957 ^ v4906)
   t70 = (v4970 ^ v4968)
   t71 = (v4972 * v4968)
   t72 = (v4983 >> 0x3c)
   t73 = (v4992 >> 0x20)
   t74 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
   t75 = (v5008 ^ v4961)
   t76 = (v5001 ^ v4979)
   t77 = (v5017 * v4968)
   t78 = (v5024 ^ v4906)
   t79 = (v5035 ^ v5028)
   t80 = (v5063 - v5055)
   t81 = (v5037 | v5010)
   t82 = concat(0x0, ((v5095 == 1) ? 0x1 : 0x0))
   t83 = (v5101 ^ v5099)
   t84 = (v5103 * v5099)
   t85 = (v5114 >> 0x3c)
   t86 = (v5123 >> 0x20)
   t87 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t88 = (v5132 ^ v5110)
   t89 = (v5139 * v5099)
   t90 = (v5146 ^ v4906)
   t91 = concat(0x0, ((v5179 == 1) ? 0x1 : 0x0))
   t92 = (v4601 ^ v5185)
   t93 = (v5187 * v5185)
   t94 = (v5198 >> 0x3c)
   t95 = (v5207 >> 0x20)
   t96 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t97 = (v5216 ^ v5194)
   t98 = (v5232 * v5185)
   t99 = (v5239 ^ v4906)
  t100 = (v5243 - v4204)
  t101 = (v5282 + v5274)
  t102 = (v5055 + v4521)
  t103 = (v5308 + v5300)
  t104 = (v5367 ^ v3362)
  t105 = (v5393 - v5384)
  t106 = concat(extract<63:8>(v5274), 0xa2)
  t107 = concat(extract<63:8>(v5335), 0x0)
  t108 = (v5432 * v5391)
  t109 = (v5434 - v5384)
  t110 = (v5551 * v5553)
  t111 = (v5559 * v5553)
  t112 = (v5553 - v5565)
  t113 = (v5577 * v5567)
  t114 = (v5579 + v5565)
  t115 = (v5384 - v5583)
  t116 = (v5555 - v5583)
  t117 = (v5561 - v5583)
  t118 = (v5583 + v5593)
  t119 = (v5608 - v5593)
  t120 = (v5616 - v5593)
  t121 = (v5593 + v5579)
  t122 = (v5567 - v5648)
  t123 = (v5750 - v5743)
  t124 = (v5752 + v5760)
  t125 = (v5770 * v5762)
  t126 = (v4599 - v5772)
  t127 = (v5776 - v5743)
  t128 = (v5784 + v5760)
  t129 = (v5762 - v5772)
  t130 = (v5772 + v5743)
  t131 = (v5800 - v5816)
  t132 = (v5808 + v5816)
  t133 = (v5836 + v5828)
  t134 = (v5880 & v5876)
  t135 = (v5882 * 0x2)
  t136 = (v5876 + v5878)
  t137 = (v5900 - v5898)
  t138 = (v5920 & v5918)
  t139 = (v5908 & v5918)
  t140 = (v5910 & v5918)
  t141 = (v5943 >> 0x26)
  t142 = (v5878 >> 0x25)
  t143 = zext<?>(v5959)
  t144 = concat(0x0, (((~(v5976) & ~(v5980)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v5995)
  t146 = zext<?>(v6048)
  t147 = zext<?>(v6068)
  t148 = zext<?>(v6077)
  t149 = (v6078 << 0x26)
  t150 = (v6086 | v5936)
  t151 = (v6121 * v6123)
  t152 = (v6123 - v6093)
  t153 = (v6137 * v6139)
  t154 = (v6093 + v6141)
  t155 = (v6162 - v6145)
  t156 = (v6113 + v6172)
  t157 = (v6125 - v6145)
  t158 = (v6145 + v6188)
  t159 = (v6192 - v6188)
  t160 = (v6188 + v6141)
  t161 = (v6129 - v6216)
  t162 = (v6302 * v6139)
  t163 = (v6310 * v6139)
  t164 = (v6294 + v6316)
  t165 = (v6304 * v6318)
  t166 = (v6324 - v6164)
  t167 = (v6344 - v6320)
  t168 = (v6360 + v6352)
  t169 = (v6370 * v6316)
  t170 = (v6376 * v6316)
  t171 = (v6372 + v6294)
  t172 = (v6378 + v6294)
  t173 = (v6382 - v6320)
  t174 = (v6390 - v6320)
  t175 = (v6318 - v6320)
  t176 = (v6320 + v6284)
  t177 = (v6398 - v6432)
  t178 = (v6406 - v6432)
  t179 = (v6414 - v6432)
  t180 = (v6422 + v6432)
  t181 = (v6520 + v6512)
  t182 = (v6555 + v6326)
  t183 = (v6630 - v6632)
  t184 = (v6654 - v6646)
  t185 = (v6664 + v6656)
  t186 = (v6686 - v6678)
  t187 = (v6678 + v4521)
  t188 = (v6704 + v6696)
  t189 = (v6737 + v6312)
  t190 = (v6312 - v6747)
  t191 = (v6759 + v6751)
  t192 = (v6781 + v6773)
  t193 = (v6803 + v6795)
  t194 = (v6306 + v4560)
  t195 = (v6817 + v6747)
  t196 = (v6857 + v6849)
  t197 = (v6859 + v5335)
  t198 = (v7093 * v7091)
  t199 = (v7099 >> 0x20)
  t200 = (v7108 >> 0x3c)
  t201 = (v7101 >> (zext<64>(extract<7:0>(v7110)) & 0x3f))
  t202 = (v7117 ^ v7095)
  t203 = (v7124 * v7091)
  t204 = (v7131 ^ v7085)
  t205 = (v7210 * v7135)
  t206 = (v7216 ^ v7085)
  t207 = (v7218 ^ v7212)
  t208 = (v7232 * v7135)
  t209 = (v7238 ^ v7234)
  t210 = (v7247 * v7135)
  t211 = (v7253 - v7249)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2247)
  t269 = extract<55:48>(v2247)
  t270 = extract<47:40>(v2247)
  t271 = extract<39:32>(v2247)
  t272 = extract<31:24>(v2247)
  t273 = extract<23:16>(v2247)
  t274 = extract<15:8>(v2247)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v3362)
  t297 = extract<55:48>(v3362)
  t298 = extract<47:40>(v3362)
  t299 = extract<39:32>(v3362)
  t300 = extract<31:24>(v3362)
  t301 = extract<23:16>(v3362)
  t302 = extract<15:8>(v3362)
  t303 = extract<63:56>(v3582)
  t304 = extract<55:48>(v3582)
  t305 = extract<47:40>(v3582)
  t306 = extract<39:32>(v3582)
  t307 = extract<31:24>(v3582)
  t308 = extract<23:16>(v3582)
  t309 = extract<15:8>(v3582)
  t310 = (v3677 - v3684)
  t311 = (extract<31:0>(v3703) & extract<31:0>(v3624))
  t312 = extract<63:56>(v3746)
  t313 = extract<55:48>(v3746)
  t314 = extract<47:40>(v3746)
  t315 = extract<39:32>(v3746)
  t316 = extract<31:24>(v3745)
  t317 = extract<23:16>(v3745)
  t318 = extract<15:8>(v3745)
  t319 = extract<63:56>(v4534)
  t320 = extract<55:48>(v4534)
  t321 = extract<47:40>(v4534)
  t322 = extract<39:32>(v4534)
  t323 = extract<31:24>(v4534)
  t324 = extract<23:16>(v4534)
  t325 = extract<15:8>(v4534)
  t326 = extract<63:56>(v4547)
  t327 = extract<55:48>(v4547)
  t328 = extract<47:40>(v4547)
  t329 = extract<39:32>(v4547)
  t330 = extract<31:24>(v4547)
  t331 = extract<23:16>(v4547)
  t332 = extract<15:8>(v4547)
  t333 = extract<63:56>(v4573)
  t334 = extract<55:48>(v4573)
  t335 = extract<47:40>(v4573)
  t336 = extract<39:32>(v4573)
  t337 = extract<31:24>(v4573)
  t338 = extract<23:16>(v4573)
  t339 = extract<15:8>(v4573)
  t340 = extract<63:56>(v4586)
  t341 = extract<55:48>(v4586)
  t342 = extract<47:40>(v4586)
  t343 = extract<39:32>(v4586)
  t344 = extract<31:24>(v4586)
  t345 = extract<23:16>(v4586)
  t346 = extract<15:8>(v4586)
  t347 = extract<63:56>(v4616)
  t348 = extract<55:48>(v4616)
  t349 = extract<47:40>(v4616)
  t350 = extract<39:32>(v4616)
  t351 = extract<31:24>(v4616)
  t352 = extract<23:16>(v4616)
  t353 = extract<15:8>(v4616)
  t354 = extract<63:56>(v4629)
  t355 = extract<55:48>(v4629)
  t356 = extract<47:40>(v4629)
  t357 = extract<39:32>(v4629)
  t358 = extract<31:24>(v4629)
  t359 = extract<23:16>(v4629)
  t360 = extract<15:8>(v4629)
  t361 = extract<63:56>(v4642)
  t362 = extract<55:48>(v4642)
  t363 = extract<47:40>(v4642)
  t364 = extract<39:32>(v4642)
  t365 = extract<31:24>(v4642)
  t366 = extract<23:16>(v4642)
  t367 = extract<15:8>(v4642)
  t368 = (v5157 - v5164)
  t369 = extract<63:56>(v5335)
  t370 = extract<55:48>(v5335)
  t371 = extract<47:40>(v5335)
  t372 = extract<39:32>(v5335)
  t373 = extract<31:24>(v5335)
  t374 = extract<23:16>(v5335)
  t375 = extract<15:8>(v5335)
  t376 = (extract<31:0>(v5952) & 0x62faaa)
  t377 = (v5936 - v5929)
  t378 = (extract<31:0>(v5982) | v5959)
  t379 = (v5929 - v5922)
  t380 = extract<63:56>(v6013)
  t381 = extract<55:48>(v6013)
  t382 = extract<47:40>(v6013)
  t383 = extract<39:32>(v6013)
  t384 = extract<31:24>(v6013)
  t385 = extract<23:16>(v6013)
  t386 = extract<15:8>(v6013)
  t387 = extract<63:56>(v5534)
  t388 = extract<55:48>(v5534)
  t389 = extract<47:40>(v5534)
  t390 = extract<39:32>(v5534)
  t391 = extract<31:24>(v5534)
  t392 = extract<23:16>(v5534)
  t393 = extract<15:8>(v5534)
  t394 = extract<63:56>(v5733)
  t395 = extract<55:48>(v5733)
  t396 = extract<47:40>(v5733)
  t397 = extract<39:32>(v5733)
  t398 = extract<31:24>(v5733)
  t399 = extract<23:16>(v5733)
  t400 = extract<15:8>(v5733)
  t401 = (extract<31:0>(v5945) + zext<?>(v6005))
  t402 = extract<63:56>(v5868)
  t403 = extract<55:48>(v5868)
  t404 = extract<47:40>(v5868)
  t405 = extract<39:32>(v5868)
  t406 = extract<31:24>(v5868)
  t407 = extract<23:16>(v5868)
  t408 = extract<15:8>(v5868)
  t409 = (v6048 - v5995)
  t410 = (v6068 + 0x317d55)
  t411 = extract<63:56>(v6256)
  t412 = extract<55:48>(v6256)
  t413 = extract<47:40>(v6256)
  t414 = extract<39:32>(v6256)
  t415 = extract<31:24>(v6256)
  t416 = extract<23:16>(v6256)
  t417 = extract<15:8>(v6256)
  t418 = extract<63:56>(v6536)
  t419 = extract<55:48>(v6536)
  t420 = extract<47:40>(v6536)
  t421 = extract<39:32>(v6536)
  t422 = extract<31:24>(v6536)
  t423 = extract<23:16>(v6536)
  t424 = extract<15:8>(v6536)
  t425 = extract<63:56>(v6718)
  t426 = extract<55:48>(v6718)
  t427 = extract<47:40>(v6718)
  t428 = extract<39:32>(v6718)
  t429 = extract<31:24>(v6718)
  t430 = extract<23:16>(v6718)
  t431 = extract<15:8>(v6718)
  t432 = extract<63:56>(v6923)
  t433 = extract<55:48>(v6923)
  t434 = extract<47:40>(v6923)
  t435 = extract<39:32>(v6923)
  t436 = extract<31:24>(v6923)
  t437 = extract<23:16>(v6923)
  t438 = extract<15:8>(v6923)
  t439 = extract<63:56>(v6927)
  t440 = extract<55:48>(v6927)
  t441 = extract<47:40>(v6927)
  t442 = extract<39:32>(v6927)
  t443 = extract<31:24>(v6927)
  t444 = extract<23:16>(v6927)
  t445 = extract<15:8>(v6927)
  t446 = extract<63:56>(v6947)
  t447 = extract<55:48>(v6947)
  t448 = extract<47:40>(v6947)
  t449 = extract<39:32>(v6947)
  t450 = extract<31:24>(v6947)
  t451 = extract<23:16>(v6947)
  t452 = extract<15:8>(v6947)
  t453 = extract<63:56>(v6901)
  t454 = extract<55:48>(v6901)
  t455 = extract<47:40>(v6901)
  t456 = extract<39:32>(v6901)
  t457 = extract<31:24>(v6901)
  t458 = extract<23:16>(v6901)
  t459 = extract<15:8>(v6901)
  t460 = extract<63:56>(v6957)
  t461 = extract<55:48>(v6957)
  t462 = extract<47:40>(v6957)
  t463 = extract<39:32>(v6957)
  t464 = extract<31:24>(v6957)
  t465 = extract<23:16>(v6957)
  t466 = extract<15:8>(v6957)
  t467 = extract<63:56>(v7089)
  t468 = extract<55:48>(v7089)
  t469 = extract<47:40>(v7089)
  t470 = extract<39:32>(v7089)
  t471 = extract<31:24>(v7089)
  t472 = extract<23:16>(v7089)
  t473 = extract<15:8>(v7089)
  t474 = extract<63:56>(v7085)
  t475 = extract<55:48>(v7085)
  t476 = extract<47:40>(v7085)
  t477 = extract<39:32>(v7085)
  t478 = extract<31:24>(v7085)
  t479 = extract<23:16>(v7085)
  t480 = extract<15:8>(v7085)
  t481 = extract<7:0>(v7255)
  t482 = (0x2 * extract<7:0>(v7255))
  t483 = (0x3 * extract<7:0>(v7255))
  t484 = (0x4 * extract<7:0>(v7255))
  t485 = (0x5 * extract<7:0>(v7255))
  t486 = (0x6 * extract<7:0>(v7255))
  t487 = (0x7 * extract<7:0>(v7255))
  t488 = (0x8 * extract<7:0>(v7255))
  t489 = (0x9 * extract<7:0>(v7255))
  t490 = (0xa * extract<7:0>(v7255))
  t491 = (0xb * extract<7:0>(v7255))
  t492 = (0xc * extract<7:0>(v7255))
  t493 = (0xd * extract<7:0>(v7255))
  t494 = (0xe * extract<7:0>(v7255))
  t495 = (0xf * extract<7:0>(v7255))
  t496 = (0x10 * extract<7:0>(v7255))
  t497 = (0x11 * extract<7:0>(v7255))
  t498 = (0x12 * extract<7:0>(v7255))
  t499 = (0x13 * extract<7:0>(v7255))
  t500 = (0x14 * extract<7:0>(v7255))
  t501 = (0x15 * extract<7:0>(v7255))
  t502 = (0x16 * extract<7:0>(v7255))
  t503 = (0x17 * extract<7:0>(v7255))
  t504 = (0x18 * extract<7:0>(v7255))
  t505 = (0x19 * extract<7:0>(v7255))
  t506 = (0x1a * extract<7:0>(v7255))
  t507 = (0x1b * extract<7:0>(v7255))
  t508 = (0x1c * extract<7:0>(v7255))
  t509 = (0x1d * extract<7:0>(v7255))
  t510 = (0x1e * extract<7:0>(v7255))
  t511 = (0x1f * extract<7:0>(v7255))
  t512 = (0x20 * extract<7:0>(v7255))
  t513 = (0x21 * extract<7:0>(v7255))
  t514 = (0x22 * extract<7:0>(v7255))
  t515 = (0x23 * extract<7:0>(v7255))
  t516 = (0x24 * extract<7:0>(v7255))
  t517 = (0x25 * extract<7:0>(v7255))
  t518 = (0x26 * extract<7:0>(v7255))
  t519 = (0x27 * extract<7:0>(v7255))
  t520 = (0x28 * extract<7:0>(v7255))
  t521 = (0x29 * extract<7:0>(v7255))
  t522 = (0x2a * extract<7:0>(v7255))
  t523 = (0x2b * extract<7:0>(v7255))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021ba23: mov rax, qword ptr [r12]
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

    // 0x1810fa0d4: or r15, r11
    r15 = v3074;

    // 0x1810fa0ec: or r15, rax
    r15 = v3149;

    // 0x1810fa0ef: mov rax, r13
    rax = v2809;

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

    // 0x1810fa37a: imul r8, rax
    r8 = v3980;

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
    r8 = t49;

    // 0x1810fa416: sub r10, r8
    r10 = t50;

    // 0x1810fa423: add r11, r10
    r11 = t51;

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
    r12 = t52;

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
    rax = t53;

    // 0x1810fa618: sub rax, r12
    rax = v4765;

    // 0x1810fa625: add rdi, rax
    rdi = t54;

    // 0x1810fa636: mov rsi, r13
    rsi = v3956;

    // 0x1810fa64d: mov rax, r9
    rax = v4601;

    // 0x1810fa650: xor rax, rdx
    rax = t55;

    // 0x1810fa653: imul rax, rdx
    rax = t56;

    // 0x1810fa657: mov rcx, rax
    rcx = v4831;

    // 0x1810fa65a: shr rcx, 0x3c
    rcx = t57;

    // 0x1810fa65e: mov r13, rax
    r13 = v4831;

    // 0x1810fa661: shr r13, 0x20
    r13 = t58;

    // 0x1810fa665: shr r13, cl
    r13 = t59;

    // 0x1810fa66f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3029;

    // 0x1810fa673: mov r8, qword ptr [rbp - 0x28]
    r8 = v3057;

    // 0x1810fa67b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3173;

    // 0x1810fa683: xor r13, rax
    r13 = t60;

    // 0x1810fa686: imul r13, rdx
    r13 = t61;

    // 0x1810fa694: mov r14, r9
    r14 = v4601;

    // 0x1810fa697: xor r14, rax
    r14 = t62;

    // 0x1810fa69a: imul r14, rax
    r14 = t63;

    // 0x1810fa69e: mov rcx, r14
    rcx = v4921;

    // 0x1810fa6a1: shr rcx, 0x3c
    rcx = t64;

    // 0x1810fa6a5: mov rdx, r14
    rdx = v4921;

    // 0x1810fa6a8: shr rdx, 0x20
    rdx = t65;

    // 0x1810fa6ac: shr rdx, cl
    rdx = t66;

    // 0x1810fa6af: xor rdx, r14
    rdx = t67;

    // 0x1810fa6b2: imul rdx, rax
    rdx = t68;

    // 0x1810fa6b6: xor rdx, r13
    rdx = t69;

    // 0x1810fa6c3: mov r14, r9
    r14 = v4601;

    // 0x1810fa6c6: xor r14, rax
    r14 = t70;

    // 0x1810fa6c9: imul r14, rax
    r14 = t71;

    // 0x1810fa6cd: mov rcx, r14
    rcx = v4979;

    // 0x1810fa6d0: shr rcx, 0x3c
    rcx = t72;

    // 0x1810fa6d4: mov r15, r14
    r15 = v4979;

    // 0x1810fa6d7: shr r15, 0x20
    r15 = t73;

    // 0x1810fa6db: shr r15, cl
    r15 = t74;

    // 0x1810fa6e8: xor rcx, rdx
    rcx = t75;

    // 0x1810fa6eb: xor r15, r14
    r15 = t76;

    // 0x1810fa6ee: imul r15, rax
    r15 = t77;

    // 0x1810fa6f2: xor r15, r13
    r15 = t78;

    // 0x1810fa6ff: xor rax, r15
    rax = t79;

    // 0x1810fa70a: add r14, r11
    r14 = v4204;

    // 0x1810fa717: sub r15, r14
    r15 = t80;

    // 0x1810fa725: or rax, rcx
    rax = t81;

    // 0x1810fa728: sete dl
    rdx = t82;

    // 0x1810fa735: mov r8, r9
    r8 = v4601;

    // 0x1810fa738: xor r8, rax
    r8 = t83;

    // 0x1810fa73b: imul r8, rax
    r8 = t84;

    // 0x1810fa73f: mov rcx, r8
    rcx = v5110;

    // 0x1810fa742: shr rcx, 0x3c
    rcx = t85;

    // 0x1810fa746: mov rsi, r8
    rsi = v5110;

    // 0x1810fa749: shr rsi, 0x20
    rsi = t86;

    // 0x1810fa74d: shr rsi, cl
    rsi = t87;

    // 0x1810fa750: xor rsi, r8
    rsi = t88;

    // 0x1810fa753: imul rsi, rax
    rsi = t89;

    // 0x1810fa759: xor rsi, r13
    rsi = t90;

    // 0x1810fa76b: sete cl
    rcx = t91;

    // 0x1810fa76e: mov r8, rcx
    r8 = v5181;

    // 0x1810fa77b: xor r9, rax
    r9 = t92;

    // 0x1810fa77e: imul r9, rax
    r9 = t93;

    // 0x1810fa782: mov rcx, r9
    rcx = v5194;

    // 0x1810fa785: shr rcx, 0x3c
    rcx = t94;

    // 0x1810fa789: mov rsi, r9
    rsi = v5194;

    // 0x1810fa78c: shr rsi, 0x20
    rsi = t95;

    // 0x1810fa790: shr rsi, cl
    rsi = t96;

    // 0x1810fa799: xor rsi, r9
    rsi = t97;

    // 0x1810fa79c: imul rsi, rax
    rsi = t98;

    // 0x1810fa7a0: xor rsi, r13
    rsi = t99;

    // 0x1810fa7a3: sub rsi, r11
    rsi = t100;

    // 0x1810fa7a6: sub rsi, r12
    rsi = v5250;

    // 0x1810fa7a9: sub rsi, rdi
    rsi = v5258;

    // 0x1810fa7ac: sub rsi, r15
    rsi = v5266;

    // 0x1810fa7b9: add rax, rsi
    rax = t101;

    // 0x1810fa7bc: add r14, qword ptr [rbp - 0x40]
    r14 = t102;

    // 0x1810fa7c0: add r14, r15
    r14 = v5292;

    // 0x1810fa7cd: add rcx, r14
    rcx = t103;

    // 0x1810fa7d4: mov r14, r8
    r14 = v5225;

    // 0x1810fa7db: add rcx, rax
    rcx = v5310;

    // 0x1810fa7ec: mov r15, qword ptr [rbp - 0x58]
    r15 = v3956;

    // 0x1810fa800: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4072;

    // 0x1810fa80b: xor rax, qword ptr [rbp - 0x78]
    rax = t104;

    // 0x1810fa80f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4534;

    // 0x1810fa816: mov rdx, r8
    rdx = v5391;

    // 0x1810fa819: sub rdx, rax
    rdx = t105;

    // 0x1810fa81c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4674;

    // 0x1810fa820: or rbx, qword ptr [rbp - 0x88]
    rbx = v4418;

    // 0x1810fa827: mov sil, byte ptr [rbp - 1]
    rsi = t106;

    // 0x1810fa82b: mov cl, byte ptr [rbp - 0x48]
    rcx = t107;

    // 0x1810fa82e: or sil, cl
    rsi = t106;

    // 0x1810fa846: imul r9, r8
    r9 = t108;

    // 0x1810fa858: or rsi, rbx
    rsi = v5405;

    // 0x1810fa85f: sub r9, rax
    r9 = t109;

    // 0x1810fa862: sub r9, rsi
    r9 = v5476;

    // 0x1810fa865: sub rdx, rsi
    rdx = v5395;

    // 0x1810fa868: add rsi, rax
    rsi = v5384;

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
    rsi = t110;

    // 0x1810fa8aa: imul r9, rdi
    r9 = t111;

    // 0x1810fa8ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4642;

    // 0x1810fa8b2: sub rdi, rcx
    rdi = t112;

    // 0x1810fa8b5: mov r12, qword ptr [rbp - 0x70]
    r12 = v3746;

    // 0x1810fa8b9: mov r11, r12
    r11 = v5575;

    // 0x1810fa8bc: imul r11, rdi
    r11 = t113;

    // 0x1810fa8c0: lea r14, [r11 + rcx]
    r14 = t114;

    // 0x1810fa8c4: sub rax, r14
    rax = t115;

    // 0x1810fa8c7: imul rax, r13
    rax = v5585;

    // 0x1810fa8cf: sub rsi, r14
    rsi = t116;

    // 0x1810fa8d2: sub r9, r14
    r9 = t117;

    // 0x1810fa8d5: add r14, rax
    r14 = t118;

    // 0x1810fa8d8: sub rsi, rax
    rsi = t119;

    // 0x1810fa8db: sub r9, rax
    r9 = t120;

    // 0x1810fa8de: add rax, r11
    rax = t121;

    // 0x1810fa8e1: sub rdi, rax
    rdi = t122;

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
    rbx = t123;

    // 0x1810fa931: add rbx, rsi
    rbx = t124;

    // 0x1810fa934: mov r9, r12
    r9 = v5575;

    // 0x1810fa937: imul r9, rbx
    r9 = t125;

    // 0x1810fa93b: sub r10, r9
    r10 = t126;

    // 0x1810fa93e: sub r10, rax
    r10 = t127;

    // 0x1810fa941: add r10, rsi
    r10 = t128;

    // 0x1810fa944: sub rbx, r9
    rbx = t129;

    // 0x1810fa947: add r9, rax
    r9 = t130;

    // 0x1810fa94a: imul r10, r13
    r10 = v5792;

    // 0x1810fa94e: sub rbx, r10
    rbx = t131;

    // 0x1810fa951: add r9, r10
    r9 = t132;

    // 0x1810fa95e: add r10, r9
    r10 = t133;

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
    r9 = t134;

    // 0x1810fa991: lea r9, [r11 + r9*2]
    r9 = t135;

    // 0x1810fa995: add r14, rax
    r14 = t136;

    // 0x1810fa998: mov r11, r14
    r11 = v5900;

    // 0x1810fa99b: sub r14, r9
    r14 = t137;

    // 0x1810fa9a8: mov rbx, rax
    rbx = v5878;

    // 0x1810fa9ab: and rbx, r9
    rbx = t138;

    // 0x1810fa9ae: and r11, r9
    r11 = t139;

    // 0x1810fa9b1: and r14, r9
    r14 = t140;

    // 0x1810fa9b4: mov r9, rax
    r9 = v5878;

    // 0x1810fa9b7: shr r9, 0x26
    r9 = t141;

    // 0x1810fa9bb: shr rax, 0x25
    rax = t142;

    // 0x1810fa9bf: and eax, 0x62faaa
    rax = t143;

    // 0x1810fa9ca: seta r15b
    r15 = t144;

    // 0x1810fa9ce: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3266;

    // 0x1810fa9d5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3334;

    // 0x1810fa9e4: or r15d, eax
    r15 = t145;

    // 0x1810fa9ea: mov r12, qword ptr [rbp - 0x68]
    r12 = v2792;

    // 0x1810fa9ee: mov rax, qword ptr [rbp - 0x30]
    rax = v5335;

    // 0x1810faa00: adc r9d, 0
    r9 = t146;

    // 0x1810faa09: sub r9d, r15d
    r9 = t147;

    // 0x1810faa0c: add r9d, 0x317d55
    r9 = t148;

    // 0x1810faa13: shl r9, 0x26
    r9 = t149;

    // 0x1810faa17: or r9, r14
    r9 = t150;

    // 0x1810faa24: mov rax, qword ptr [rbp - 0x58]
    rax = v3956;

    // 0x1810faa42: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4586;

    // 0x1810faa49: imul r10, r14
    r10 = t151;

    // 0x1810faa4d: sub r14, r9
    r14 = t152;

    // 0x1810faa50: mov r15, r14
    r15 = v6129;

    // 0x1810faa53: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3746;

    // 0x1810faa57: imul r15, rcx
    r15 = t153;

    // 0x1810faa5b: add r9, r15
    r9 = t154;

    // 0x1810faa6b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4603;

    // 0x1810faa75: sub r11, r9
    r11 = t155;

    // 0x1810faa78: add rdi, r11
    rdi = t156;

    // 0x1810faa7b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6180;

    // 0x1810faa80: sub r10, r9
    r10 = t157;

    // 0x1810faa83: add r9, rdi
    r9 = t158;

    // 0x1810faa86: sub r10, rdi
    r10 = t159;

    // 0x1810faa89: add rdi, r15
    rdi = t160;

    // 0x1810faa8c: sub r14, rdi
    r14 = t161;

    // 0x1810faa94: add r9, r10
    r9 = v6200;

    // 0x1810faa97: sub r14, r10
    r14 = v6224;

    // 0x1810faa9e: add r14, r9
    r14 = v6236;

    // 0x1810faad1: mov r15, rcx
    r15 = v6139;

    // 0x1810faad4: imul r9, rcx
    r9 = t162;

    // 0x1810faae2: imul r10, rcx
    r10 = t163;

    // 0x1810faae6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4616;

    // 0x1810faaed: lea r14, [r8 + rcx]
    r14 = t164;

    // 0x1810faaf1: imul r15, r14
    r15 = t165;

    // 0x1810faaf5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4629;

    // 0x1810faafc: sub rsi, rdx
    rsi = t166;

    // 0x1810fab0f: sub rdx, r15
    rdx = t167;

    // 0x1810fab1c: add rbx, rdx
    rbx = t168;

    // 0x1810fab29: imul rdx, rcx
    rdx = t169;

    // 0x1810fab37: imul rax, rcx
    rax = t170;

    // 0x1810fab3b: add rdx, r8
    rdx = t171;

    // 0x1810fab3e: add rax, r8
    rax = t172;

    // 0x1810fab41: sub rdx, r15
    rdx = t173;

    // 0x1810fab44: sub rax, r15
    rax = t174;

    // 0x1810fab47: sub r14, r15
    r14 = t175;

    // 0x1810fab4a: add r15, rdi
    r15 = t176;

    // 0x1810fab4d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5544;

    // 0x1810fab51: imul rbx, r8
    rbx = v6362;

    // 0x1810fab55: sub rdx, rbx
    rdx = t177;

    // 0x1810fab58: sub rax, rbx
    rax = t178;

    // 0x1810fab5b: sub r14, rbx
    r14 = t179;

    // 0x1810fab5e: add r15, rbx
    r15 = t180;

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
    rdx = t181;

    // 0x1810fab8d: mov r15, qword ptr [rbp - 0x28]
    r15 = v5225;

    // 0x1810fab95: add rdx, r14
    rdx = v6522;

    // 0x1810fabaa: add rdx, rsi
    rdx = t182;

    // 0x1810fabad: or r13, qword ptr [rbp - 0x48]
    r13 = v5452;

    // 0x1810fabb5: add r11, rdx
    r11 = v6336;

    // 0x1810fabc0: mov rax, qword ptr [rbp - 0x60]
    rax = v4642;

    // 0x1810fabc4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2794;

    // 0x1810fabcb: sub rax, rcx
    rax = v6595;

    // 0x1810fabd2: add rax, rcx
    rax = v6597;

    // 0x1810fabe7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3582;

    // 0x1810fabee: sub rax, rdx
    rax = t183;

    // 0x1810fabf9: add rax, rdx
    rax = v6632;

    // 0x1810fabfc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4745;

    // 0x1810fac03: sub rcx, rax
    rcx = t184;

    // 0x1810fac10: add rdx, rcx
    rdx = t185;

    // 0x1810fac18: add rdx, rax
    rdx = v6646;

    // 0x1810fac25: sub rax, rdx
    rax = t186;

    // 0x1810fac28: add rdx, qword ptr [rbp - 0x40]
    rdx = t187;

    // 0x1810fac36: add rsi, rdx
    rsi = t188;

    // 0x1810fac3d: add rsi, rax
    rsi = v6706;

    // 0x1810fac52: add rax, r10
    rax = t189;

    // 0x1810fac55: imul rax, r8
    rax = v6739;

    // 0x1810fac59: sub r10, rax
    r10 = t190;

    // 0x1810fac66: add rdx, r10
    rdx = t191;

    // 0x1810fac6d: sub r10, rdx
    r10 = v6751;

    // 0x1810fac7a: add rsi, r10
    rsi = t192;

    // 0x1810fac81: sub r10, rsi
    r10 = v6773;

    // 0x1810fac8e: add rdi, r10
    rdi = t193;

    // 0x1810fac95: add r9, qword ptr [rbp - 0x80]
    r9 = t194;

    // 0x1810fac99: add r9, rax
    r9 = t195;

    // 0x1810fac9c: add r9, rdx
    r9 = v6825;

    // 0x1810fac9f: add r9, rsi
    r9 = v6833;

    // 0x1810faca2: add r9, rdi
    r9 = v6841;

    // 0x1810facaf: add rax, r9
    rax = t196;

    // 0x1810facb2: add rax, qword ptr [rbp - 0x30]
    rax = t197;

    // 0x1810facbd: pop rbp
    rbp = v2057;

    // 0x18039d4a8: mov rsp, r12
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

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005dc72: mov rbx, r9
    rbx = v6929;

    // 0x18005dc75: mov r14, r8
    r14 = v6907;

    // 0x18005dc78: mov r15, rdx
    r15 = v6917;

    // 0x18005dc7b: mov r8, rcx
    r8 = v6915;

    // 0x18005dc88: mov rdx, r14
    rdx = v7085;

    // 0x18005dc8b: imul rdx, rax
    rdx = t198;

    // 0x18005dc8f: mov rbp, rdx
    rbp = v7095;

    // 0x18005dc92: shr rbp, 0x20
    rbp = t199;

    // 0x18005dc96: mov rcx, rdx
    rcx = v7095;

    // 0x18005dc99: shr rcx, 0x3c
    rcx = t200;

    // 0x18005dc9d: shr rbp, cl
    rbp = t201;

    // 0x18005dca0: xor rbp, rdx
    rbp = t202;

    // 0x18005dca3: imul rbp, rax
    rbp = t203;

    // 0x18005dca7: xor rbp, r14
    rbp = t204;

    // 0x18005dcaf: mov rdi, qword ptr [r8]
    rdi = v2794;

    // 0x18005dcb2: mov rcx, qword ptr [rdi + 8]
    rcx = v2794;

    // 0x18005dcc4: mov rsi, rcx
    rsi = v7155;

    // 0x18005dddb: mov rax, qword ptr [rsp + 0x30]
    rax = v7089;

    // 0x18005dde0: mov rax, qword ptr [rax]
    rax = v2794;

    // 0x18005ddf2: imul rax, rbp
    rax = t205;

    // 0x18005de00: xor r12, r14
    r12 = t206;

    // 0x18005de03: xor r12, rax
    r12 = t207;

    // 0x18005de10: imul rax, rbp
    rax = t208;

    // 0x18005de1e: xor rdx, rax
    rdx = t209;

    // 0x18005de2b: imul r14, rbp
    r14 = t210;

    // 0x18005de36: sub rax, r14
    rax = t211;

    // 0x18005de39: mov rcx, r12
    rcx = v7225;

    // 0x18005de3c: call rax
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee7f = t219;
    *(uint8_t*)0x7fff001fee7e = t220;
    *(uint8_t*)0x7fff001fee7d = t221;
    *(uint8_t*)0x7fff001fee7c = t222;
    *(uint8_t*)0x7fff001fee7b = t223;
    *(uint8_t*)0x7fff001fee7a = t224;
    *(uint8_t*)0x7fff001fee79 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001feebf = t233;
    *(uint8_t*)0x7fff001feebe = t234;
    *(uint8_t*)0x7fff001feebd = t235;
    *(uint8_t*)0x7fff001feebc = t236;
    *(uint8_t*)0x7fff001feebb = t237;
    *(uint8_t*)0x7fff001feeba = t238;
    *(uint8_t*)0x7fff001feeb9 = t239;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t240;
    *(uint8_t*)0x7fff001feec6 = t241;
    *(uint8_t*)0x7fff001feec5 = t242;
    *(uint8_t*)0x7fff001feec4 = t243;
    *(uint8_t*)0x7fff001feec3 = t244;
    *(uint8_t*)0x7fff001feec2 = t245;
    *(uint8_t*)0x7fff001feec1 = t246;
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
    *(uint8_t*)0x7fff001feee7 = t247;
    *(uint8_t*)0x7fff001feee6 = t248;
    *(uint8_t*)0x7fff001feee5 = t249;
    *(uint8_t*)0x7fff001feee4 = t250;
    *(uint8_t*)0x7fff001feee3 = t251;
    *(uint8_t*)0x7fff001feee2 = t252;
    *(uint8_t*)0x7fff001feee1 = t253;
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
    *(uint8_t*)0x7fff001feeff = t254;
    *(uint8_t*)0x7fff001feefe = t255;
    *(uint8_t*)0x7fff001feefd = t256;
    *(uint8_t*)0x7fff001feefc = t257;
    *(uint8_t*)0x7fff001feefb = t258;
    *(uint8_t*)0x7fff001feefa = t259;
    *(uint8_t*)0x7fff001feef9 = t260;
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
    *(uint8_t*)0x7fff001fef0f = t261;
    *(uint8_t*)0x7fff001fef0e = t262;
    *(uint8_t*)0x7fff001fef0d = t263;
    *(uint8_t*)0x7fff001fef0c = t264;
    *(uint8_t*)0x7fff001fef0b = t265;
    *(uint8_t*)0x7fff001fef0a = t266;
    *(uint8_t*)0x7fff001fef09 = t267;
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
    *(uint8_t*)0x7fff001fef37 = t268;
    *(uint8_t*)0x7fff001fef36 = t269;
    *(uint8_t*)0x7fff001fef35 = t270;
    *(uint8_t*)0x7fff001fef34 = t271;
    *(uint8_t*)0x7fff001fef33 = t272;
    *(uint8_t*)0x7fff001fef32 = t273;
    *(uint8_t*)0x7fff001fef31 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef7f = t282;
    *(uint8_t*)0x7fff001fef7e = t283;
    *(uint8_t*)0x7fff001fef7d = t284;
    *(uint8_t*)0x7fff001fef7c = t285;
    *(uint8_t*)0x7fff001fef7b = t286;
    *(uint8_t*)0x7fff001fef7a = t287;
    *(uint8_t*)0x7fff001fef79 = t288;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t289;
    *(uint8_t*)0x7fff001fefbe = t290;
    *(uint8_t*)0x7fff001fefbd = t291;
    *(uint8_t*)0x7fff001fefbc = t292;
    *(uint8_t*)0x7fff001fefbb = t293;
    *(uint8_t*)0x7fff001fefba = t294;
    *(uint8_t*)0x7fff001fefb9 = t295;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c35e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021ba34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021ba45: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810f9fd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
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
    *(bytes<0>*)<sym> = 0xde747aa59e3a649e;

    // 0x1810fa023: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b3c84cc4b98c04e;

    // 0x1810fa029: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1810fa036: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1b3c84cc4b98c04d;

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
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3334;

    // 0x1810fa1db: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t296;
    *(uint8_t*)0x7fff001fedbe = t297;
    *(uint8_t*)0x7fff001fedbd = t298;
    *(uint8_t*)0x7fff001fedbc = t299;
    *(uint8_t*)0x7fff001fedbb = t300;
    *(uint8_t*)0x7fff001fedba = t301;
    *(uint8_t*)0x7fff001fedb9 = t302;
    *(uint64_t*)0x7fff001fedb8 = v3362;

    // 0x1810fa22a: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x4;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x4030101;

    // 0x1810fa230: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t303;
    *(uint8_t*)0x7fff001fed36 = t304;
    *(uint8_t*)0x7fff001fed35 = t305;
    *(uint8_t*)0x7fff001fed34 = t306;
    *(uint8_t*)0x7fff001fed33 = t307;
    *(uint8_t*)0x7fff001fed32 = t308;
    *(uint8_t*)0x7fff001fed31 = t309;
    *(uint64_t*)0x7fff001fed30 = v3582;

    // 0x1810fa287: cmp r9, rax
    *(bytes<0>*)<sym> = t310;

    // 0x1810fa2b5: and r9d, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x1810fa2bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t312;
    *(uint8_t*)0x7fff001fedc6 = t313;
    *(uint8_t*)0x7fff001fedc5 = t314;
    *(uint8_t*)0x7fff001fedc4 = t315;
    *(uint8_t*)0x7fff001fedc3 = t316;
    *(uint8_t*)0x7fff001fedc2 = t317;
    *(uint8_t*)0x7fff001fedc1 = t318;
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
    *(uint8_t*)0x7fff001fee2f = 0xa2;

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
    *(uint8_t*)0x7fff001fed9f = t319;
    *(uint8_t*)0x7fff001fed9e = t320;
    *(uint8_t*)0x7fff001fed9d = t321;
    *(uint8_t*)0x7fff001fed9c = t322;
    *(uint8_t*)0x7fff001fed9b = t323;
    *(uint8_t*)0x7fff001fed9a = t324;
    *(uint8_t*)0x7fff001fed99 = t325;
    *(uint64_t*)0x7fff001fed98 = v4534;

    // 0x1810fa555: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t326;
    *(uint8_t*)0x7fff001fed96 = t327;
    *(uint8_t*)0x7fff001fed95 = t328;
    *(uint8_t*)0x7fff001fed94 = t329;
    *(uint8_t*)0x7fff001fed93 = t330;
    *(uint8_t*)0x7fff001fed92 = t331;
    *(uint8_t*)0x7fff001fed91 = t332;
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
    *(uint8_t*)0x7fff001feda7 = t333;
    *(uint8_t*)0x7fff001feda6 = t334;
    *(uint8_t*)0x7fff001feda5 = t335;
    *(uint8_t*)0x7fff001feda4 = t336;
    *(uint8_t*)0x7fff001feda3 = t337;
    *(uint8_t*)0x7fff001feda2 = t338;
    *(uint8_t*)0x7fff001feda1 = t339;
    *(uint64_t*)0x7fff001feda0 = v4573;

    // 0x1810fa576: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t340;
    *(uint8_t*)0x7fff001fed76 = t341;
    *(uint8_t*)0x7fff001fed75 = t342;
    *(uint8_t*)0x7fff001fed74 = t343;
    *(uint8_t*)0x7fff001fed73 = t344;
    *(uint8_t*)0x7fff001fed72 = t345;
    *(uint8_t*)0x7fff001fed71 = t346;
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
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v4616;

    // 0x1810fa5ae: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v4629;

    // 0x1810fa5bc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v4642;

    // 0x1810fa5c4: mov qword ptr [rcx + r14], r14
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2794;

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
    *(uint8_t*)0x7fff001feddf = 0x54;
    *(uint8_t*)0x7fff001fedde = 0xb;
    *(uint8_t*)0x7fff001feddd = 0x14;
    *(uint8_t*)0x7fff001feddc = 0xb4;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0xfc;
    *(uint8_t*)0x7fff001fedd9 = 0xdf;
    *(uint64_t*)0x7fff001fedd8 = v3956;

    // 0x1810fa63d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9504bf1a8596412a;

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
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2794;

    // 0x1810fa67f: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v2794;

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
    *(bytes<0>*)<sym> = t368;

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
    *(uint8_t*)0x7fff001fee07 = t369;
    *(uint8_t*)0x7fff001fee06 = t370;
    *(uint8_t*)0x7fff001fee05 = t371;
    *(uint8_t*)0x7fff001fee04 = t372;
    *(uint8_t*)0x7fff001fee03 = t373;
    *(uint8_t*)0x7fff001fee02 = t374;
    *(uint8_t*)0x7fff001fee01 = t375;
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
    *(bytes<0>*)<sym> = t376;

    // 0x1810fa9c7: cmp r14, r11
    *(bytes<0>*)<sym> = t377;

    // 0x1810fa9df: mov word ptr [r8 + r12], cx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x1810fa9e4: or r15d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1810fa9e7: cmp r11, rbx
    *(bytes<0>*)<sym> = t379;

    // 0x1810fa9f2: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t380;
    *(uint8_t*)0x7fff001fee46 = t381;
    *(uint8_t*)0x7fff001fee45 = t382;
    *(uint8_t*)0x7fff001fee44 = t383;
    *(uint8_t*)0x7fff001fee43 = t384;
    *(uint8_t*)0x7fff001fee42 = t385;
    *(uint8_t*)0x7fff001fee41 = t386;
    *(uint64_t*)0x7fff001fee40 = v6013;

    // 0x1810fa9f6: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v5534;

    // 0x1810fa9fb: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t394;
    *(uint8_t*)0x7fff001fee7e = t395;
    *(uint8_t*)0x7fff001fee7d = t396;
    *(uint8_t*)0x7fff001fee7c = t397;
    *(uint8_t*)0x7fff001fee7b = t398;
    *(uint8_t*)0x7fff001fee7a = t399;
    *(uint8_t*)0x7fff001fee79 = t400;
    *(uint64_t*)0x7fff001fee78 = v5733;

    // 0x1810faa00: adc r9d, 0
    *(bytes<0>*)<sym> = t401;

    // 0x1810faa04: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t402;
    *(uint8_t*)0x7fff001feebe = t403;
    *(uint8_t*)0x7fff001feebd = t404;
    *(uint8_t*)0x7fff001feebc = t405;
    *(uint8_t*)0x7fff001feebb = t406;
    *(uint8_t*)0x7fff001feeba = t407;
    *(uint8_t*)0x7fff001feeb9 = t408;
    *(uint64_t*)0x7fff001feeb8 = v5868;

    // 0x1810faa09: sub r9d, r15d
    *(bytes<0>*)<sym> = t409;

    // 0x1810faa0c: add r9d, 0x317d55
    *(bytes<0>*)<sym> = t410;

    // 0x1810faaa1: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t411;
    *(uint8_t*)0x7fff001feec6 = t412;
    *(uint8_t*)0x7fff001feec5 = t413;
    *(uint8_t*)0x7fff001feec4 = t414;
    *(uint8_t*)0x7fff001feec3 = t415;
    *(uint8_t*)0x7fff001feec2 = t416;
    *(uint8_t*)0x7fff001feec1 = t417;
    *(uint64_t*)0x7fff001feec0 = v6256;

    // 0x1810fab98: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t418;
    *(uint8_t*)0x7fff001fef0e = t419;
    *(uint8_t*)0x7fff001fef0d = t420;
    *(uint8_t*)0x7fff001fef0c = t421;
    *(uint8_t*)0x7fff001fef0b = t422;
    *(uint8_t*)0x7fff001fef0a = t423;
    *(uint8_t*)0x7fff001fef09 = t424;
    *(uint64_t*)0x7fff001fef08 = v6536;

    // 0x1810fabb8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v6576;

    // 0x1810fabd5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v6611;

    // 0x1810fac40: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t425;
    *(uint8_t*)0x7fff001fefde = t426;
    *(uint8_t*)0x7fff001fefdd = t427;
    *(uint8_t*)0x7fff001fefdc = t428;
    *(uint8_t*)0x7fff001fefdb = t429;
    *(uint8_t*)0x7fff001fefda = t430;
    *(uint8_t*)0x7fff001fefd9 = t431;
    *(uint64_t*)0x7fff001fefd8 = v6718;

    // 0x18039d4ab: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x18039d4b0;

    // 0x18039d4b8: call 0x18005dc62
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x18039d4bd;

    // 0x18005dc62: push r15
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v6923;

    // 0x18005dc64: push r14
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v6927;

    // 0x18005dc66: push r13
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v6947;

    // 0x18005dc68: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6937;

    // 0x18005dc6a: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6943;

    // 0x18005dc6b: push rdi
    *(uint8_t*)0x7fff001fefcf = t453;
    *(uint8_t*)0x7fff001fefce = t454;
    *(uint8_t*)0x7fff001fefcd = t455;
    *(uint8_t*)0x7fff001fefcc = t456;
    *(uint8_t*)0x7fff001fefcb = t457;
    *(uint8_t*)0x7fff001fefca = t458;
    *(uint8_t*)0x7fff001fefc9 = t459;
    *(uint64_t*)0x7fff001fefc8 = v6901;

    // 0x18005dc6c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t460;
    *(uint8_t*)0x7fff001fefc6 = t461;
    *(uint8_t*)0x7fff001fefc5 = t462;
    *(uint8_t*)0x7fff001fefc4 = t463;
    *(uint8_t*)0x7fff001fefc3 = t464;
    *(uint8_t*)0x7fff001fefc2 = t465;
    *(uint8_t*)0x7fff001fefc1 = t466;
    *(uint64_t*)0x7fff001fefc0 = v6957;

    // 0x18005dc6d: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x7f;
    *(uint8_t*)0x7fff001fefbc = 0xff;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x1f;
    *(uint8_t*)0x7fff001fefb9 = 0xf0;
    *(uint64_t*)0x7fff001fefb8 = v6935;

    // 0x18005dcaa: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v7089;

    // 0x18005dcb9: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = v5991;

    // 0x18005dcbd: mov qword ptr [rsp + 0x38], r14
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
    *(uint64_t*)0x7fff001fef98 = v7085;

    // 0x18005dd67: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = v5991;

    // 0x18005dde3: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7197;

    // 0x18005de3c: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xde;
    *(uint64_t*)0x7fff001fef58 = 0x18005de3e;

    // 0x7cf239bc23e10964: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t481;
    *(uint8_t*)0x7cf239bc23e10964 = t481;

    // 0x7cf239bc23e10966: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t482;
    *(uint8_t*)0x7cf239bc23e10964 = t482;

    // 0x7cf239bc23e10968: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t483;
    *(uint8_t*)0x7cf239bc23e10964 = t483;

    // 0x7cf239bc23e1096a: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t484;
    *(uint8_t*)0x7cf239bc23e10964 = t484;

    // 0x7cf239bc23e1096c: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t485;
    *(uint8_t*)0x7cf239bc23e10964 = t485;

    // 0x7cf239bc23e1096e: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t486;
    *(uint8_t*)0x7cf239bc23e10964 = t486;

    // 0x7cf239bc23e10970: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t487;
    *(uint8_t*)0x7cf239bc23e10964 = t487;

    // 0x7cf239bc23e10972: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t488;
    *(uint8_t*)0x7cf239bc23e10964 = t488;

    // 0x7cf239bc23e10974: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t489;
    *(uint8_t*)0x7cf239bc23e10964 = t489;

    // 0x7cf239bc23e10976: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t490;
    *(uint8_t*)0x7cf239bc23e10964 = t490;

    // 0x7cf239bc23e10978: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t491;
    *(uint8_t*)0x7cf239bc23e10964 = t491;

    // 0x7cf239bc23e1097a: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t492;
    *(uint8_t*)0x7cf239bc23e10964 = t492;

    // 0x7cf239bc23e1097c: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t493;
    *(uint8_t*)0x7cf239bc23e10964 = t493;

    // 0x7cf239bc23e1097e: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t494;
    *(uint8_t*)0x7cf239bc23e10964 = t494;

    // 0x7cf239bc23e10980: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t495;
    *(uint8_t*)0x7cf239bc23e10964 = t495;

    // 0x7cf239bc23e10982: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t496;
    *(uint8_t*)0x7cf239bc23e10964 = t496;

    // 0x7cf239bc23e10984: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t497;
    *(uint8_t*)0x7cf239bc23e10964 = t497;

    // 0x7cf239bc23e10986: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t498;
    *(uint8_t*)0x7cf239bc23e10964 = t498;

    // 0x7cf239bc23e10988: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t499;
    *(uint8_t*)0x7cf239bc23e10964 = t499;

    // 0x7cf239bc23e1098a: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t500;
    *(uint8_t*)0x7cf239bc23e10964 = t500;

    // 0x7cf239bc23e1098c: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t501;
    *(uint8_t*)0x7cf239bc23e10964 = t501;

    // 0x7cf239bc23e1098e: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t502;
    *(uint8_t*)0x7cf239bc23e10964 = t502;

    // 0x7cf239bc23e10990: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t503;
    *(uint8_t*)0x7cf239bc23e10964 = t503;

    // 0x7cf239bc23e10992: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t504;
    *(uint8_t*)0x7cf239bc23e10964 = t504;

    // 0x7cf239bc23e10994: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t505;
    *(uint8_t*)0x7cf239bc23e10964 = t505;

    // 0x7cf239bc23e10996: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t506;
    *(uint8_t*)0x7cf239bc23e10964 = t506;

    // 0x7cf239bc23e10998: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t507;
    *(uint8_t*)0x7cf239bc23e10964 = t507;

    // 0x7cf239bc23e1099a: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t508;
    *(uint8_t*)0x7cf239bc23e10964 = t508;

    // 0x7cf239bc23e1099c: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t509;
    *(uint8_t*)0x7cf239bc23e10964 = t509;

    // 0x7cf239bc23e1099e: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t510;
    *(uint8_t*)0x7cf239bc23e10964 = t510;

    // 0x7cf239bc23e109a0: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t511;
    *(uint8_t*)0x7cf239bc23e10964 = t511;

    // 0x7cf239bc23e109a2: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t512;
    *(uint8_t*)0x7cf239bc23e10964 = t512;

    // 0x7cf239bc23e109a4: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t513;
    *(uint8_t*)0x7cf239bc23e10964 = t513;

    // 0x7cf239bc23e109a6: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t514;
    *(uint8_t*)0x7cf239bc23e10964 = t514;

    // 0x7cf239bc23e109a8: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t515;
    *(uint8_t*)0x7cf239bc23e10964 = t515;

    // 0x7cf239bc23e109aa: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t516;
    *(uint8_t*)0x7cf239bc23e10964 = t516;

    // 0x7cf239bc23e109ac: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t517;
    *(uint8_t*)0x7cf239bc23e10964 = t517;

    // 0x7cf239bc23e109ae: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t518;
    *(uint8_t*)0x7cf239bc23e10964 = t518;

    // 0x7cf239bc23e109b0: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t519;
    *(uint8_t*)0x7cf239bc23e10964 = t519;

    // 0x7cf239bc23e109b2: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t520;
    *(uint8_t*)0x7cf239bc23e10964 = t520;

    // 0x7cf239bc23e109b4: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t521;
    *(uint8_t*)0x7cf239bc23e10964 = t521;

    // 0x7cf239bc23e109b6: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t522;
    *(uint8_t*)0x7cf239bc23e10964 = t522;

    // 0x7cf239bc23e109b8: add byte ptr [rax], al
    *(uint8_t*)0x7cf239bc23e10964 = t523;
    *(uint8_t*)0x7cf239bc23e10964 = t523;
```
