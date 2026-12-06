# Devirtualized pseudocode — chain bdll_180409be5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409be5` |
| seed | `0xa7b919a566ba7d15` |
| insns_emulated | `4000` |
| expected_insns | `1008` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9ffeb17ccc679a63` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1003 |
| raw mem_writes | 7084 |
| stmts after lifting | 8087 |
| constant-only writes before fold | 7148 |
| constant-only writes after fold  | 7148 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 6526 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x9ffeb17ccc678401
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xb410fd66a147a547
   rsp = 0x7fff001fef68
   rip = 0x9ffeb17ccc679a65
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = zext<?>(v3295)
    t3 = concat(extract<63:8>(v3296), 0x1)
    t4 = (v4064 ^ v4062)
    t5 = (v4066 * v4062)
    t6 = (v4077 >> 0x3c)
    t7 = (v4086 >> 0x20)
    t8 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
    t9 = (v4095 ^ v4073)
   t10 = (v4113 ^ v4111)
   t11 = (v4115 * v4111)
   t12 = (v4126 >> 0x3c)
   t13 = (v4135 >> 0x20)
   t14 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t15 = (v4109 * v4062)
   t16 = (v4144 ^ v4122)
   t17 = (v4155 * v4111)
   t18 = (v4168 ^ v4166)
   t19 = (v4170 * v4166)
   t20 = (v4181 >> 0x3c)
   t21 = (v4190 >> 0x20)
   t22 = (v4192 >> (zext<64>(extract<7:0>(v4183)) & 0x3f))
   t23 = (v4199 ^ v4177)
   t24 = (v4206 * v4166)
   t25 = (v4213 ^ v4162)
   t26 = (v4224 ^ v4217)
   t27 = (v4235 ^ v4233)
   t28 = (v4248 * v4233)
   t29 = (v4259 >> 0x3c)
   t30 = (v4268 >> 0x20)
   t31 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t32 = (v4277 ^ v4255)
   t33 = (v4284 * v4233)
   t34 = (v4291 ^ v4162)
   t35 = (v4302 ^ v4295)
   t36 = (v4151 ^ v4162)
   t37 = (v4329 + v4311)
   t38 = (v4304 | v4226)
   t39 = concat(0x0, ((v4351 == 1) ? 0x1 : 0x0))
   t40 = (v3141 ^ v4355)
   t41 = (v4357 * v4355)
   t42 = (v4368 >> 0x3c)
   t43 = (v4377 >> 0x20)
   t44 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t45 = (v4386 ^ v4364)
   t46 = (v4393 * v4355)
   t47 = (v4400 ^ v4162)
   t48 = concat(0x0, ((v4419 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4425)
   t50 = (v4331 * v4426)
   t51 = (v4655 - v4631)
   t52 = (v4665 + v4631)
   t53 = (v4832 - v4839)
   t54 = (v4855 + v4847)
   t55 = (v5018 - v4877)
   t56 = (v5332 - v4877)
   t57 = (v5361 + v5353)
   t58 = (v5373 * v3141)
   t59 = (v5381 ^ v5379)
   t60 = (v5383 * v5379)
   t61 = (v5394 >> 0x3c)
   t62 = (v5403 >> 0x20)
   t63 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t64 = (v5421 ^ v5419)
   t65 = (v5423 * v5419)
   t66 = (v5434 >> 0x3c)
   t67 = (v5443 >> 0x20)
   t68 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
   t69 = (v5412 ^ v5390)
   t70 = (v5459 * v5379)
   t71 = (v5452 ^ v5430)
   t72 = (v5470 * v5419)
   t73 = (v5466 ^ v5477)
   t74 = (v5488 ^ v5481)
   t75 = (v5499 ^ v5497)
   t76 = (v5501 * v5497)
   t77 = (v5512 >> 0x3c)
   t78 = (v5521 >> 0x20)
   t79 = (v5523 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
   t80 = (v5530 ^ v5508)
   t81 = (v5537 * v5497)
   t82 = (v5544 ^ v5477)
   t83 = (v5555 ^ v5548)
   t84 = (v5566 ^ v5564)
   t85 = (v5568 * v5564)
   t86 = (v5579 >> 0x3c)
   t87 = (v5588 >> 0x20)
   t88 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
   t89 = (v5557 | v5490)
   t90 = (v5597 ^ v5575)
   t91 = (v5611 * v5564)
   t92 = (v5618 ^ v5477)
   t93 = (v5629 ^ v5622)
   t94 = (v5663 - v5655)
   t95 = (v5631 | v5604)
   t96 = concat(0x0, ((v5704 == 1) ? 0x1 : 0x0))
   t97 = (v5375 ^ v5827)
   t98 = (v5829 * v5827)
   t99 = (v5840 >> 0x3c)
  t100 = (v5849 >> 0x20)
  t101 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t102 = (v5858 ^ v5836)
  t103 = (v5871 * v5827)
  t104 = (v5878 ^ v5477)
  t105 = (v5882 - v4877)
  t106 = (v5932 + v5924)
  t107 = (v5655 + v2989)
  t108 = zext<?>(v5958)
  t109 = (v5950 + v5985)
  t110 = (v6061 - v6063)
  t111 = (v6115 + v6063)
  t112 = (v6513 * v6515)
  t113 = (v6529 - v6539)
  t114 = (v6521 - v6539)
  t115 = zext<?>(v6651)
  t116 = (v6719 - v5812)
  t117 = (v6740 + v5812)
  t118 = (v6752 * v6754)
  t119 = (v6754 - v6744)
  t120 = (v6756 - v6744)
  t121 = (v6858 + v6889)
  t122 = (v6891 - v6874)
  t123 = (v6905 * v6889)
  t124 = (v6907 + v6858)
  t125 = (v6911 - v6874)
  t126 = (v6986 * v6988)
  t127 = (v5812 - v7019)
  t128 = (v7019 * v7035)
  t129 = (v7072 - v7074)
  t130 = (v7084 + v7074)
  t131 = (v7168 - v7166)
  t132 = (v7182 * v7166)
  t133 = (v7229 - v7227)
  t134 = (v7243 * v7227)
  t135 = (v7433 - v7431)
  t136 = (v7447 * v7431)
  t137 = (v7492 + v7494)
  t138 = (v7498 - v7496)
  t139 = (v7508 + v7500)
  t140 = (v7532 - v7530)
  t141 = (v7562 - v7554)
  t142 = (v7572 + v7554)
  t143 = (v7614 + v7492)
  t144 = (v7616 - v7607)
  t145 = (v7634 + v7632)
  t146 = (v7732 * v7740)
  t147 = (v7746 * v7740)
  t148 = (v7752 + v7748)
  t149 = (v7748 - v7762)
  t150 = (v7774 + v7766)
  t151 = (v7796 + v7788)
  t152 = (v7818 + v7810)
  t153 = (v7742 + v7691)
  t154 = (v7832 + v7762)
  t155 = (v7872 + v7864)
  t156 = (v7874 + v5995)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2247)
  t214 = extract<55:48>(v2247)
  t215 = extract<47:40>(v2247)
  t216 = extract<39:32>(v2247)
  t217 = extract<31:24>(v2247)
  t218 = extract<23:16>(v2247)
  t219 = extract<15:8>(v2247)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v3025)
  t242 = extract<55:48>(v3025)
  t243 = extract<47:40>(v3025)
  t244 = extract<39:32>(v3025)
  t245 = extract<31:24>(v3025)
  t246 = extract<23:16>(v3025)
  t247 = extract<15:8>(v3025)
  t248 = extract<63:56>(v3050)
  t249 = extract<55:48>(v3050)
  t250 = extract<47:40>(v3050)
  t251 = extract<39:32>(v3050)
  t252 = extract<31:24>(v3050)
  t253 = extract<23:16>(v3050)
  t254 = extract<15:8>(v3050)
  t255 = extract<63:56>(v3102)
  t256 = extract<55:48>(v3102)
  t257 = extract<47:40>(v3102)
  t258 = extract<39:32>(v3102)
  t259 = extract<31:24>(v3102)
  t260 = extract<23:16>(v3102)
  t261 = extract<15:8>(v3102)
  t262 = extract<63:56>(v3115)
  t263 = extract<55:48>(v3115)
  t264 = extract<47:40>(v3115)
  t265 = extract<39:32>(v3115)
  t266 = extract<31:24>(v3115)
  t267 = extract<23:16>(v3115)
  t268 = extract<15:8>(v3115)
  t269 = extract<63:56>(v3128)
  t270 = extract<55:48>(v3128)
  t271 = extract<47:40>(v3128)
  t272 = extract<39:32>(v3128)
  t273 = extract<31:24>(v3128)
  t274 = extract<23:16>(v3128)
  t275 = extract<15:8>(v3128)
  t276 = extract<63:56>(v3143)
  t277 = extract<55:48>(v3143)
  t278 = extract<47:40>(v3143)
  t279 = extract<39:32>(v3143)
  t280 = extract<31:24>(v3143)
  t281 = extract<23:16>(v3143)
  t282 = extract<15:8>(v3143)
  t283 = extract<63:56>(v3169)
  t284 = extract<55:48>(v3169)
  t285 = extract<47:40>(v3169)
  t286 = extract<39:32>(v3169)
  t287 = extract<31:24>(v3169)
  t288 = extract<23:16>(v3169)
  t289 = extract<15:8>(v3169)
  t290 = extract<63:56>(v3182)
  t291 = extract<55:48>(v3182)
  t292 = extract<47:40>(v3182)
  t293 = extract<39:32>(v3182)
  t294 = extract<31:24>(v3182)
  t295 = extract<23:16>(v3182)
  t296 = extract<15:8>(v3182)
  t297 = extract<63:56>(v3234)
  t298 = extract<55:48>(v3234)
  t299 = extract<47:40>(v3234)
  t300 = extract<39:32>(v3234)
  t301 = extract<31:24>(v3234)
  t302 = extract<23:16>(v3234)
  t303 = extract<15:8>(v3234)
  t304 = extract<31:0>(v2806)
  t305 = extract<63:56>(v3141)
  t306 = extract<55:48>(v3141)
  t307 = extract<47:40>(v3141)
  t308 = extract<39:32>(v3141)
  t309 = extract<31:24>(v3141)
  t310 = extract<23:16>(v3141)
  t311 = extract<15:8>(v3141)
  t312 = extract<63:56>(v4311)
  t313 = extract<55:48>(v4311)
  t314 = extract<47:40>(v4311)
  t315 = extract<39:32>(v4311)
  t316 = extract<31:24>(v4311)
  t317 = extract<23:16>(v4311)
  t318 = extract<15:8>(v4311)
  t319 = (v4404 - v4411)
  t320 = (extract<31:0>(v4423) & extract<31:0>(v4353))
  t321 = extract<63:56>(v4426)
  t322 = extract<55:48>(v4426)
  t323 = extract<47:40>(v4426)
  t324 = extract<39:32>(v4426)
  t325 = extract<31:24>(v4425)
  t326 = extract<23:16>(v4425)
  t327 = extract<15:8>(v4425)
  t328 = extract<63:56>(v4877)
  t329 = extract<55:48>(v4877)
  t330 = extract<47:40>(v4877)
  t331 = extract<39:32>(v4877)
  t332 = extract<31:24>(v4877)
  t333 = extract<23:16>(v4877)
  t334 = extract<15:8>(v4877)
  t335 = extract<63:56>(v5882)
  t336 = extract<55:48>(v5882)
  t337 = extract<47:40>(v5882)
  t338 = extract<39:32>(v5882)
  t339 = extract<31:24>(v5882)
  t340 = extract<23:16>(v5882)
  t341 = extract<15:8>(v5882)
  t342 = extract<31:0>(v5814)
  t343 = extract<63:56>(v5995)
  t344 = extract<55:48>(v5995)
  t345 = extract<47:40>(v5995)
  t346 = extract<39:32>(v5995)
  t347 = extract<31:24>(v5995)
  t348 = extract<23:16>(v5995)
  t349 = extract<15:8>(v5995)
  t350 = extract<63:56>(v6119)
  t351 = extract<55:48>(v6119)
  t352 = extract<47:40>(v6119)
  t353 = extract<39:32>(v6119)
  t354 = extract<31:24>(v6119)
  t355 = extract<23:16>(v6119)
  t356 = extract<15:8>(v6119)
  t357 = extract<63:56>(v6602)
  t358 = extract<55:48>(v6602)
  t359 = extract<47:40>(v6602)
  t360 = extract<39:32>(v6602)
  t361 = extract<31:24>(v6602)
  t362 = extract<23:16>(v6602)
  t363 = extract<15:8>(v6602)
  t364 = (extract<31:0>(v6649) | 0xc35068f)
  t365 = extract<63:56>(v6800)
  t366 = extract<55:48>(v6800)
  t367 = extract<47:40>(v6800)
  t368 = extract<39:32>(v6800)
  t369 = extract<31:24>(v6800)
  t370 = extract<23:16>(v6800)
  t371 = extract<15:8>(v6800)
  t372 = extract<63:56>(v7000)
  t373 = extract<55:48>(v7000)
  t374 = extract<47:40>(v7000)
  t375 = extract<39:32>(v7000)
  t376 = extract<31:24>(v7000)
  t377 = extract<23:16>(v7000)
  t378 = extract<15:8>(v7000)
  t379 = extract<63:56>(v7053)
  t380 = extract<55:48>(v7053)
  t381 = extract<47:40>(v7053)
  t382 = extract<39:32>(v7053)
  t383 = extract<31:24>(v7053)
  t384 = extract<23:16>(v7053)
  t385 = extract<15:8>(v7053)
  t386 = extract<63:56>(v7088)
  t387 = extract<55:48>(v7088)
  t388 = extract<47:40>(v7088)
  t389 = extract<39:32>(v7088)
  t390 = extract<31:24>(v7088)
  t391 = extract<23:16>(v7088)
  t392 = extract<15:8>(v7088)
  t393 = extract<63:56>(v7208)
  t394 = extract<55:48>(v7208)
  t395 = extract<47:40>(v7208)
  t396 = extract<39:32>(v7208)
  t397 = extract<31:24>(v7208)
  t398 = extract<23:16>(v7208)
  t399 = extract<15:8>(v7208)
  t400 = extract<63:56>(v7269)
  t401 = extract<55:48>(v7269)
  t402 = extract<47:40>(v7269)
  t403 = extract<39:32>(v7269)
  t404 = extract<31:24>(v7269)
  t405 = extract<23:16>(v7269)
  t406 = extract<15:8>(v7269)
  t407 = extract<63:56>(v7473)
  t408 = extract<55:48>(v7473)
  t409 = extract<47:40>(v7473)
  t410 = extract<39:32>(v7473)
  t411 = extract<31:24>(v7473)
  t412 = extract<23:16>(v7473)
  t413 = extract<15:8>(v7473)
  t414 = extract<63:56>(v7586)
  t415 = extract<55:48>(v7586)
  t416 = extract<47:40>(v7586)
  t417 = extract<39:32>(v7586)
  t418 = extract<31:24>(v7586)
  t419 = extract<23:16>(v7586)
  t420 = extract<15:8>(v7586)
  t421 = extract<63:56>(v7938)
  t422 = extract<55:48>(v7938)
  t423 = extract<47:40>(v7938)
  t424 = extract<39:32>(v7938)
  t425 = extract<31:24>(v7938)
  t426 = extract<23:16>(v7938)
  t427 = extract<15:8>(v7938)
  t428 = extract<63:56>(v7942)
  t429 = extract<55:48>(v7942)
  t430 = extract<47:40>(v7942)
  t431 = extract<39:32>(v7942)
  t432 = extract<31:24>(v7942)
  t433 = extract<23:16>(v7942)
  t434 = extract<15:8>(v7942)
  t435 = extract<63:56>(v7962)
  t436 = extract<55:48>(v7962)
  t437 = extract<47:40>(v7962)
  t438 = extract<39:32>(v7962)
  t439 = extract<31:24>(v7962)
  t440 = extract<23:16>(v7962)
  t441 = extract<15:8>(v7962)
  t442 = extract<63:56>(v7958)
  t443 = extract<55:48>(v7958)
  t444 = extract<47:40>(v7958)
  t445 = extract<39:32>(v7958)
  t446 = extract<31:24>(v7958)
  t447 = extract<23:16>(v7958)
  t448 = extract<15:8>(v7958)
  t449 = extract<63:56>(v7916)
  t450 = extract<55:48>(v7916)
  t451 = extract<47:40>(v7916)
  t452 = extract<39:32>(v7916)
  t453 = extract<31:24>(v7916)
  t454 = extract<23:16>(v7916)
  t455 = extract<15:8>(v7916)
  t456 = extract<63:56>(v7972)
  t457 = extract<55:48>(v7972)
  t458 = extract<47:40>(v7972)
  t459 = extract<39:32>(v7972)
  t460 = extract<31:24>(v7972)
  t461 = extract<23:16>(v7972)
  t462 = extract<15:8>(v7972)
  t463 = extract<63:56>(v7950)
  t464 = extract<55:48>(v7950)
  t465 = extract<47:40>(v7950)
  t466 = extract<39:32>(v7950)
  t467 = extract<31:24>(v7950)
  t468 = extract<23:16>(v7950)
  t469 = extract<15:8>(v7950)
  t470 = extract<63:56>(v8100)
  t471 = extract<55:48>(v8100)
  t472 = extract<47:40>(v8100)
  t473 = extract<39:32>(v8100)
  t474 = extract<31:24>(v8100)
  t475 = extract<23:16>(v8100)
  t476 = extract<15:8>(v8100)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813decbb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814a114a: mov rbp, rsp
    rbp = v2770;

    // 0x1814a1154: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1814a115c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1814a1171: setb bl
    rbx = t1;

    // 0x1814a1189: mov rdi, rdx
    rdi = v2829;

    // 0x1814a11a0: mov rsi, rcx
    rsi = v2792;

    // 0x1814a11ba: mov r13, rdi
    r13 = v2831;

    // 0x1814a11e1: sub rdi, rax
    rdi = v2906;

    // 0x1814a122f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1814a123e: add rdi, r8
    rdi = v2981;

    // 0x1814a1248: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1814a1254: add rax, r11
    rax = v2842;

    // 0x1814a125b: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1814a1267: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1814a128b: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1814a1297: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1814a12a6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814a12b5: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1814a12bd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1814a12db: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1814a12ea: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1814a1317: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1814a1323: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1814a1346: mov rax, r11
    rax = v3267;

    // 0x1814a1359: mov eax, ebx
    rax = t2;

    // 0x1814a135b: or al, r9b
    rax = t3;

    // 0x1814a135e: mov rbx, r9
    rbx = v2895;

    // 0x1814a1364: imul rdi, rdx
    rdi = v3287;

    // 0x1814a137b: mov rdi, r11
    rdi = v3267;

    // 0x1814a138e: imul r8, rdx
    r8 = v3350;

    // 0x1814a13a9: mov rdi, r11
    rdi = v3267;

    // 0x1814a13bc: imul r8, rdx
    r8 = v3410;

    // 0x1814a13d7: mov rdi, r11
    rdi = v3267;

    // 0x1814a13ea: imul r8, rdx
    r8 = v3470;

    // 0x1814a1405: mov rdi, r11
    rdi = v3267;

    // 0x1814a1418: imul r8, rdx
    r8 = v3530;

    // 0x1814a1433: mov rdi, r11
    rdi = v3267;

    // 0x1814a1446: imul r8, rdx
    r8 = v3590;

    // 0x1814a1461: mov rdi, r11
    rdi = v3267;

    // 0x1814a1474: imul r8, rdx
    r8 = v3650;

    // 0x1814a148f: mov rdi, r11
    rdi = v3267;

    // 0x1814a14a2: imul r8, rdx
    r8 = v3710;

    // 0x1814a14d1: mov rdi, r11
    rdi = v3267;

    // 0x1814a14e4: mov rdi, rdx
    rdi = v3789;

    // 0x1814a14e7: imul rdi, r10
    rdi = v3797;

    // 0x1814a151c: sub rdx, r9
    rdx = v3838;

    // 0x1814a151f: add rax, r9
    rax = v3854;

    // 0x1814a152a: add rax, rdx
    rax = v3885;

    // 0x1814a154e: mov rdi, rdx
    rdi = v3946;

    // 0x1814a1551: imul rdi, r10
    rdi = v3954;

    // 0x1814a1582: sub rdx, r9
    rdx = v4003;

    // 0x1814a1585: add rax, r9
    rax = v4011;

    // 0x1814a158c: add rax, rdx
    rax = v4031;

    // 0x1814a159d: mov rdi, r14
    rdi = v3141;

    // 0x1814a15a0: xor rdi, rdx
    rdi = t4;

    // 0x1814a15a3: imul rdi, rdx
    rdi = t5;

    // 0x1814a15a7: mov rcx, rdi
    rcx = v4073;

    // 0x1814a15aa: shr rcx, 0x3c
    rcx = t6;

    // 0x1814a15ae: mov r9, rdi
    r9 = v4073;

    // 0x1814a15b1: shr r9, 0x20
    r9 = t7;

    // 0x1814a15b5: shr r9, cl
    r9 = t8;

    // 0x1814a15b8: xor r9, rdi
    r9 = t9;

    // 0x1814a15bb: mov rbx, r9
    rbx = v4102;

    // 0x1814a15c8: mov r9, r14
    r9 = v3141;

    // 0x1814a15cb: xor r9, rdi
    r9 = t10;

    // 0x1814a15ce: imul r9, rdi
    r9 = t11;

    // 0x1814a15d2: mov rcx, r9
    rcx = v4122;

    // 0x1814a15d5: shr rcx, 0x3c
    rcx = t12;

    // 0x1814a15d9: mov r8, r9
    r8 = v4122;

    // 0x1814a15dc: shr r8, 0x20
    r8 = t13;

    // 0x1814a15e0: shr r8, cl
    r8 = t14;

    // 0x1814a15e3: imul rbx, rdx
    rbx = t15;

    // 0x1814a15e7: xor r8, r9
    r8 = t16;

    // 0x1814a15ea: imul r8, rdi
    r8 = t17;

    // 0x1814a15f8: mov rdi, r14
    rdi = v3141;

    // 0x1814a15fb: xor rdi, rdx
    rdi = t18;

    // 0x1814a15fe: imul rdi, rdx
    rdi = t19;

    // 0x1814a1602: mov rcx, rdi
    rcx = v4177;

    // 0x1814a1605: shr rcx, 0x3c
    rcx = t20;

    // 0x1814a1609: mov r11, rdi
    r11 = v4177;

    // 0x1814a160c: shr r11, 0x20
    r11 = t21;

    // 0x1814a1610: shr r11, cl
    r11 = t22;

    // 0x1814a1613: xor r11, rdi
    r11 = t23;

    // 0x1814a1616: imul r11, rdx
    r11 = t24;

    // 0x1814a161a: xor r11, r8
    r11 = t25;

    // 0x1814a1627: xor r9, r11
    r9 = t26;

    // 0x1814a1634: mov rdi, r14
    rdi = v3141;

    // 0x1814a163e: xor rdi, rdx
    rdi = t27;

    // 0x1814a1641: imul rdi, rdx
    rdi = t28;

    // 0x1814a1645: mov rcx, rdi
    rcx = v4255;

    // 0x1814a1648: shr rcx, 0x3c
    rcx = t29;

    // 0x1814a164c: mov r11, rdi
    r11 = v4255;

    // 0x1814a164f: shr r11, 0x20
    r11 = t30;

    // 0x1814a1653: shr r11, cl
    r11 = t31;

    // 0x1814a1656: xor r11, rdi
    r11 = t32;

    // 0x1814a1659: imul r11, rdx
    r11 = t33;

    // 0x1814a165d: xor r11, r8
    r11 = t34;

    // 0x1814a166a: xor rcx, r11
    rcx = t35;

    // 0x1814a166d: xor rbx, r8
    rbx = t36;

    // 0x1814a1681: add rdx, rbx
    rdx = t37;

    // 0x1814a1686: or rcx, r9
    rcx = t38;

    // 0x1814a1689: sete dil
    rdi = t39;

    // 0x1814a1697: xor r14, r9
    r14 = t40;

    // 0x1814a169a: imul r14, r9
    r14 = t41;

    // 0x1814a169e: mov rcx, r14
    rcx = v4364;

    // 0x1814a16a1: shr rcx, 0x3c
    rcx = t42;

    // 0x1814a16a5: mov rbx, r14
    rbx = v4364;

    // 0x1814a16a8: shr rbx, 0x20
    rbx = t43;

    // 0x1814a16ac: shr rbx, cl
    rbx = t44;

    // 0x1814a16af: xor rbx, r14
    rbx = t45;

    // 0x1814a16b2: imul rbx, r9
    rbx = t46;

    // 0x1814a16b6: xor rbx, r8
    rbx = t47;

    // 0x1814a16cb: sete al
    rax = t48;

    // 0x1814a16ce: and eax, edi
    rax = t49;

    // 0x1814a16e1: mov r12, qword ptr [rbp - 0x80]
    r12 = v3221;

    // 0x1814a16e5: mov r9, r12
    r9 = v4446;

    // 0x1814a16e8: xor r9, rdi
    r9 = v4444;

    // 0x1814a16ef: mov rcx, r9
    rcx = v4457;

    // 0x1814a16f6: mov r8, r9
    r8 = v4457;

    // 0x1814a170d: mov rbx, r12
    rbx = v4446;

    // 0x1814a1710: xor rbx, r11
    rbx = v4493;

    // 0x1814a1717: mov rcx, rbx
    rcx = v4504;

    // 0x1814a171e: mov r9, rbx
    r9 = v4504;

    // 0x1814a1740: mov r11, r12
    r11 = v4446;

    // 0x1814a1743: xor r11, rdi
    r11 = v4555;

    // 0x1814a174a: mov rcx, r11
    rcx = v4566;

    // 0x1814a1751: mov rbx, r11
    rbx = v4566;

    // 0x1814a177f: imul rdx, rax
    rdx = t50;

    // 0x1814a179a: sub r9, rdx
    r9 = t51;

    // 0x1814a179d: imul r9, rax
    r9 = v4657;

    // 0x1814a17b1: mov r11, r12
    r11 = v4446;

    // 0x1814a17b4: xor r11, rdi
    r11 = v4678;

    // 0x1814a17bb: mov rcx, r11
    rcx = v4689;

    // 0x1814a17c2: mov r14, r11
    r14 = v4689;

    // 0x1814a1811: mov rdi, r12
    rdi = v4446;

    // 0x1814a1814: xor rdi, rsi
    rdi = v4781;

    // 0x1814a181b: mov rcx, rdi
    rcx = v4792;

    // 0x1814a1822: mov r10, rdi
    r10 = v4792;

    // 0x1814a1836: add r9, rdx
    r9 = t52;

    // 0x1814a1839: sub r10, r9
    r10 = t53;

    // 0x1814a1846: add rcx, r10
    rcx = t54;

    // 0x1814a184d: add rcx, r9
    rcx = v4839;

    // 0x1814a1850: mov r11, rcx
    r11 = v4869;

    // 0x1814a185d: mov r8, r12
    r8 = v4446;

    // 0x1814a1860: xor r8, rdi
    r8 = v4879;

    // 0x1814a1867: mov rcx, r8
    rcx = v4890;

    // 0x1814a186e: mov rsi, r8
    rsi = v4890;

    // 0x1814a1882: mov r10, r12
    r10 = v4446;

    // 0x1814a1885: xor r10, r9
    r10 = v4919;

    // 0x1814a188c: mov rcx, r10
    rcx = v4930;

    // 0x1814a1893: mov rdx, r10
    rdx = v4930;

    // 0x1814a18ab: mov r13, r15
    r13 = v2794;

    // 0x1814a18bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2876;

    // 0x1814a18ce: sub r15, r11
    r15 = t55;

    // 0x1814a18fd: mov r8, r12
    r8 = v4446;

    // 0x1814a1900: xor r8, rsi
    r8 = v5065;

    // 0x1814a1907: mov rcx, r8
    rcx = v5076;

    // 0x1814a190e: mov r9, r8
    r9 = v5076;

    // 0x1814a1922: mov rax, qword ptr [rbp - 0x20]
    rax = v3370;

    // 0x1814a1959: mov rdi, r12
    rdi = v4446;

    // 0x1814a195c: xor rdi, rsi
    rdi = v5158;

    // 0x1814a1963: mov rcx, rdi
    rcx = v5169;

    // 0x1814a196a: mov r8, rdi
    r8 = v5169;

    // 0x1814a1991: mov r8, rsi
    r8 = v5233;

    // 0x1814a19a2: mov rdi, r12
    rdi = v4446;

    // 0x1814a19a5: xor rdi, rsi
    rdi = v5241;

    // 0x1814a19ac: mov rcx, rdi
    rcx = v5252;

    // 0x1814a19b3: mov r9, rdi
    r9 = v5252;

    // 0x1814a19c3: mov r12, r8
    r12 = v5283;

    // 0x1814a19db: mov rax, r9
    rax = v5314;

    // 0x1814a19de: sub rax, r11
    rax = t56;

    // 0x1814a19e8: sub rax, r15
    rax = v5334;

    // 0x1814a19f5: add rbx, rax
    rbx = t57;

    // 0x1814a1a06: imul rdx, qword ptr [rbp - 0x90]
    rdx = t58;

    // 0x1814a1a18: mov r9, rdx
    r9 = v5375;

    // 0x1814a1a1b: xor r9, rsi
    r9 = t59;

    // 0x1814a1a1e: imul r9, rsi
    r9 = t60;

    // 0x1814a1a22: mov rcx, r9
    rcx = v5390;

    // 0x1814a1a25: shr rcx, 0x3c
    rcx = t61;

    // 0x1814a1a29: mov r8, r9
    r8 = v5390;

    // 0x1814a1a2c: shr r8, 0x20
    r8 = t62;

    // 0x1814a1a30: shr r8, cl
    r8 = t63;

    // 0x1814a1a3d: mov r14, rdx
    r14 = v5375;

    // 0x1814a1a40: xor r14, r10
    r14 = t64;

    // 0x1814a1a43: imul r14, r10
    r14 = t65;

    // 0x1814a1a47: mov rcx, r14
    rcx = v5430;

    // 0x1814a1a4a: shr rcx, 0x3c
    rcx = t66;

    // 0x1814a1a4e: mov rax, r14
    rax = v5430;

    // 0x1814a1a51: shr rax, 0x20
    rax = t67;

    // 0x1814a1a55: shr rax, cl
    rax = t68;

    // 0x1814a1a58: xor r8, r9
    r8 = t69;

    // 0x1814a1a5b: imul r8, rsi
    r8 = t70;

    // 0x1814a1a5f: xor rax, r14
    rax = t71;

    // 0x1814a1a62: imul rax, r10
    rax = t72;

    // 0x1814a1a66: xor r8, rax
    r8 = t73;

    // 0x1814a1a73: xor rsi, r8
    rsi = t74;

    // 0x1814a1a80: mov r9, rdx
    r9 = v5375;

    // 0x1814a1a83: xor r9, r8
    r9 = t75;

    // 0x1814a1a86: imul r9, r8
    r9 = t76;

    // 0x1814a1a8a: mov rcx, r9
    rcx = v5508;

    // 0x1814a1a8d: shr rcx, 0x3c
    rcx = t77;

    // 0x1814a1a91: mov r10, r9
    r10 = v5508;

    // 0x1814a1a94: shr r10, 0x20
    r10 = t78;

    // 0x1814a1a98: shr r10, cl
    r10 = t79;

    // 0x1814a1a9b: xor r10, r9
    r10 = t80;

    // 0x1814a1a9e: imul r10, r8
    r10 = t81;

    // 0x1814a1aa2: xor r10, rax
    r10 = t82;

    // 0x1814a1aaf: xor r8, r10
    r8 = t83;

    // 0x1814a1abc: mov r10, rdx
    r10 = v5375;

    // 0x1814a1abf: xor r10, r9
    r10 = t84;

    // 0x1814a1ac2: imul r10, r9
    r10 = t85;

    // 0x1814a1ac6: mov rcx, r10
    rcx = v5575;

    // 0x1814a1ac9: shr rcx, 0x3c
    rcx = t86;

    // 0x1814a1acd: mov r14, r10
    r14 = v5575;

    // 0x1814a1ad0: shr r14, 0x20
    r14 = t87;

    // 0x1814a1ad4: shr r14, cl
    r14 = t88;

    // 0x1814a1ad7: or r8, rsi
    r8 = t89;

    // 0x1814a1ada: xor r14, r10
    r14 = t90;

    // 0x1814a1add: imul r14, r9
    r14 = t91;

    // 0x1814a1ae1: xor r14, rax
    r14 = t92;

    // 0x1814a1aee: xor rcx, r14
    rcx = t93;

    // 0x1814a1af8: mov r13, qword ptr [rbp - 0x78]
    r13 = v3305;

    // 0x1814a1b03: add rdi, r11
    rdi = v4877;

    // 0x1814a1b10: sub r11, rdi
    r11 = t94;

    // 0x1814a1b1f: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1814a1b29: or rcx, r8
    rcx = t95;

    // 0x1814a1b36: mov r8, qword ptr [rbp - 0x60]
    r8 = v3430;

    // 0x1814a1b3a: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1b4f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3490;

    // 0x1814a1b53: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1b65: mov r8, qword ptr [rbp - 0x50]
    r8 = v3550;

    // 0x1814a1b69: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1b7e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3610;

    // 0x1814a1b82: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1b94: mov r8, qword ptr [rbp - 0x40]
    r8 = v3670;

    // 0x1814a1b98: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1baa: mov r8, qword ptr [rbp - 0x38]
    r8 = v3730;

    // 0x1814a1bae: mov rcx, qword ptr [rcx + r8]
    rcx = v3006;

    // 0x1814a1bc0: mov r8, qword ptr [rbp - 0x30]
    r8 = v3908;

    // 0x1814a1bc4: mov r9, qword ptr [rcx + r8]
    r9 = v3006;

    // 0x1814a1bc8: sete r10b
    r10 = t96;

    // 0x1814a1bdd: xor rdx, r8
    rdx = t97;

    // 0x1814a1be0: imul rdx, r8
    rdx = t98;

    // 0x1814a1be4: mov rcx, rdx
    rcx = v5836;

    // 0x1814a1be7: shr rcx, 0x3c
    rcx = t99;

    // 0x1814a1beb: mov rsi, rdx
    rsi = v5836;

    // 0x1814a1bee: shr rsi, 0x20
    rsi = t100;

    // 0x1814a1bf2: shr rsi, cl
    rsi = t101;

    // 0x1814a1bff: mov r14, qword ptr [rbp - 0x28]
    r14 = v4043;

    // 0x1814a1c03: mov r14, qword ptr [rcx + r14]
    r14 = v3006;

    // 0x1814a1c07: xor rsi, rdx
    rsi = t102;

    // 0x1814a1c0a: imul rsi, r8
    rsi = t103;

    // 0x1814a1c0e: xor rsi, rax
    rsi = t104;

    // 0x1814a1c18: sub rsi, qword ptr [rbp - 0xa8]
    rsi = t105;

    // 0x1814a1c1f: sub rsi, r15
    rsi = v5900;

    // 0x1814a1c22: sub rsi, rbx
    rsi = v5908;

    // 0x1814a1c25: sub rsi, r11
    rsi = v5916;

    // 0x1814a1c32: add rcx, rsi
    rcx = t106;

    // 0x1814a1c35: add rdi, qword ptr [rbp - 0x98]
    rdi = t107;

    // 0x1814a1c3c: add rdi, r11
    rdi = v5942;

    // 0x1814a1c3f: mov eax, r10d
    rax = t108;

    // 0x1814a1c49: mov rdx, rax
    rdx = v5961;

    // 0x1814a1c5a: add rdi, r11
    rdi = t109;

    // 0x1814a1c5d: add rdi, rcx
    rdi = v5987;

    // 0x1814a1c7f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3025;

    // 0x1814a1c86: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5744;

    // 0x1814a1c8d: sub rax, rsi
    rax = t110;

    // 0x1814a1c90: mov rcx, rdx
    rcx = v5972;

    // 0x1814a1c93: or rcx, qword ptr [rbp - 0x18]
    rcx = v5673;

    // 0x1814a1c9f: mov rdx, r10
    rdx = v6093;

    // 0x1814a1ca2: or rdx, rcx
    rdx = v6095;

    // 0x1814a1ca9: imul rax, rdx
    rax = v6065;

    // 0x1814a1cad: add rax, rsi
    rax = t111;

    // 0x1814a1cb9: mov rsi, r14
    rsi = v5869;

    // 0x1814a1ccf: mov r15, r14
    r15 = v5869;

    // 0x1814a1cda: mov rbx, r9
    rbx = v5812;

    // 0x1814a1d04: or rdx, rax
    rdx = v6277;

    // 0x1814a1d15: mov r8, r9
    r8 = v5812;

    // 0x1814a1d5e: or rsi, rcx
    rsi = v6456;

    // 0x1814a1d61: mov r15, qword ptr [rbp - 0x68]
    r15 = v4763;

    // 0x1814a1d65: or r15, qword ptr [rbp - 0xd8]
    r15 = v4637;

    // 0x1814a1d6c: mov rcx, rsi
    rcx = v6463;

    // 0x1814a1d93: add rax, rsi
    rax = v6463;

    // 0x1814a1d96: sub rdx, rsi
    rdx = v6493;

    // 0x1814a1da3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3050;

    // 0x1814a1daa: imul rcx, rsi
    rcx = t112;

    // 0x1814a1dae: add rsi, rdx
    rsi = v6515;

    // 0x1814a1db1: add rcx, rdx
    rcx = v6517;

    // 0x1814a1db4: mov rdx, rsi
    rdx = v6521;

    // 0x1814a1db7: imul rdx, r15
    rdx = v6537;

    // 0x1814a1dbb: add rax, rdx
    rax = v6539;

    // 0x1814a1dbe: sub rcx, rdx
    rcx = t113;

    // 0x1814a1dc1: sub rsi, rdx
    rsi = t114;

    // 0x1814a1dc4: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5028;

    // 0x1814a1dcb: or r13, qword ptr [rbp - 0x20]
    r13 = v5283;

    // 0x1814a1dd3: add rax, rcx
    rax = v6543;

    // 0x1814a1dd6: sub rsi, rcx
    rsi = v6559;

    // 0x1814a1dd9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6075;

    // 0x1814a1de1: add rsi, rax
    rsi = v6580;

    // 0x1814a1df3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3089;

    // 0x1814a1e02: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3076;

    // 0x1814a1e0c: mov r14, qword ptr [rbp - 0x70]
    r14 = v2794;

    // 0x1814a1e10: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5814;

    // 0x1814a1e17: or edi, r14d
    rdi = t115;

    // 0x1814a1e1d: or r10, rdi
    r10 = v6093;

    // 0x1814a1e20: imul rdx, r10
    rdx = v6639;

    // 0x1814a1e24: imul rsi, r10
    rsi = v6627;

    // 0x1814a1e38: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3025;

    // 0x1814a1e3f: sub rdx, r9
    rdx = t116;

    // 0x1814a1e46: imul rdx, r15
    rdx = v6721;

    // 0x1814a1e4a: add rdx, r9
    rdx = t117;

    // 0x1814a1e57: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3102;

    // 0x1814a1e5e: imul rax, rcx
    rax = t118;

    // 0x1814a1e62: sub rcx, rdx
    rcx = t119;

    // 0x1814a1e69: sub rax, rdx
    rax = t120;

    // 0x1814a1e6c: add rdx, rcx
    rdx = v6744;

    // 0x1814a1e6f: sub rax, rcx
    rax = v6772;

    // 0x1814a1e76: add rax, rdx
    rax = v6780;

    // 0x1814a1ea5: mov r8, qword ptr [rbp - 0x118]
    r8 = v3156;

    // 0x1814a1ebf: imul rax, r15
    rax = v6866;

    // 0x1814a1ec3: mov rsi, r13
    rsi = v6569;

    // 0x1814a1ec6: mov r15, qword ptr [rbp - 0x18]
    r15 = v5673;

    // 0x1814a1eca: or rsi, r15
    rsi = v6880;

    // 0x1814a1ecd: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3115;

    // 0x1814a1ed4: lea rdi, [rdx + rbx]
    rdi = t121;

    // 0x1814a1ed8: sub rdi, rax
    rdi = t122;

    // 0x1814a1ee9: imul rsi, rbx
    rsi = t123;

    // 0x1814a1eed: add rsi, rdx
    rsi = t124;

    // 0x1814a1ef0: sub rsi, rax
    rsi = t125;

    // 0x1814a1ef6: sub rsi, rdi
    rsi = v6919;

    // 0x1814a1ef9: add rax, rdi
    rax = v6927;

    // 0x1814a1f09: mov r14, qword ptr [rbp - 0x28]
    r14 = v5961;

    // 0x1814a1f11: add rcx, rsi
    rcx = v6953;

    // 0x1814a1f26: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3128;

    // 0x1814a1f2d: imul rax, rcx
    rax = t126;

    // 0x1814a1f31: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6075;

    // 0x1814a1f39: add rax, rcx
    rax = v6988;

    // 0x1814a1f44: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3141;

    // 0x1814a1f4b: sub r9, rcx
    r9 = t127;

    // 0x1814a1f52: lea rax, [r9 + rcx]
    rax = v7019;

    // 0x1814a1f60: imul rcx, rdx
    rcx = t128;

    // 0x1814a1f64: sub rcx, r9
    rcx = v7037;

    // 0x1814a1f6b: add rcx, rax
    rcx = v7033;

    // 0x1814a1f76: mov rax, qword ptr [rbp - 0x130]
    rax = v3143;

    // 0x1814a1f7d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5710;

    // 0x1814a1f84: sub rax, rcx
    rax = t129;

    // 0x1814a1f87: imul rax, qword ptr [rbp - 0x30]
    rax = v7076;

    // 0x1814a1f8c: add rax, rcx
    rax = t130;

    // 0x1814a1f97: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5778;

    // 0x1814a1fb0: sub rax, rdx
    rax = v7123;

    // 0x1814a1fb7: add rax, rdx
    rax = v7117;

    // 0x1814a1fba: add rax, r8
    rax = v6847;

    // 0x1814a1fc5: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3169;

    // 0x1814a1fcc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5761;

    // 0x1814a1fd0: sub rdx, rcx
    rdx = t131;

    // 0x1814a1fe1: imul rax, rcx
    rax = t132;

    // 0x1814a1fe5: add rcx, rdx
    rcx = v7166;

    // 0x1814a1fe8: sub rax, rdx
    rax = v7184;

    // 0x1814a1fef: add rax, rcx
    rax = v7188;

    // 0x1814a1ffa: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3182;

    // 0x1814a2001: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5795;

    // 0x1814a2005: sub rdx, rcx
    rdx = t133;

    // 0x1814a2016: imul rax, rcx
    rax = t134;

    // 0x1814a201a: add rcx, rdx
    rcx = v7227;

    // 0x1814a201d: sub rax, rdx
    rax = v7245;

    // 0x1814a2024: add rax, rcx
    rax = v7249;

    // 0x1814a2031: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3208;

    // 0x1814a2040: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3195;

    // 0x1814a204a: imul rsi, r10
    rsi = v7295;

    // 0x1814a204e: imul rdi, r10
    rdi = v7283;

    // 0x1814a2070: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2943;

    // 0x1814a2077: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3221;

    // 0x1814a207b: sub rcx, rdx
    rcx = v7360;

    // 0x1814a209d: add rdx, rax
    rdx = v7382;

    // 0x1814a20a0: sub rcx, rax
    rcx = v7388;

    // 0x1814a20a7: add rcx, rdx
    rcx = v7392;

    // 0x1814a20b2: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3234;

    // 0x1814a20b9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5727;

    // 0x1814a20bd: sub rdx, rcx
    rdx = t135;

    // 0x1814a20ce: imul rax, rcx
    rax = t136;

    // 0x1814a20d2: add rcx, rdx
    rcx = v7431;

    // 0x1814a20d5: sub rax, rdx
    rax = v7449;

    // 0x1814a20dc: add rax, rcx
    rax = v7453;

    // 0x1814a20e7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2989;

    // 0x1814a20ee: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4311;

    // 0x1814a20f5: lea rax, [rsi + rdx]
    rax = t137;

    // 0x1814a20f9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5869;

    // 0x1814a20fd: sub rdi, rax
    rdi = t138;

    // 0x1814a210a: add rcx, rdi
    rcx = t139;

    // 0x1814a2111: add rdx, rcx
    rdx = v7494;

    // 0x1814a2114: mov rdi, rdx
    rdi = v7522;

    // 0x1814a2121: sub rdx, rdi
    rdx = t140;

    // 0x1814a2124: add rcx, rax
    rcx = v7496;

    // 0x1814a212b: add rcx, rdx
    rcx = v7542;

    // 0x1814a2138: sub rax, rcx
    rax = t141;

    // 0x1814a2145: add rdx, rcx
    rdx = t142;

    // 0x1814a214c: add rdx, rax
    rdx = v7574;

    // 0x1814a2165: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5882;

    // 0x1814a216c: add rcx, rsi
    rcx = t143;

    // 0x1814a216f: sub rcx, rax
    rcx = t144;

    // 0x1814a2172: mov rdx, rcx
    rdx = v7624;

    // 0x1814a217f: add rcx, rdx
    rcx = t145;

    // 0x1814a2193: add rdx, rcx
    rdx = v7646;

    // 0x1814a21b4: mov r8, qword ptr [rbp - 0x168]
    r8 = v3063;

    // 0x1814a21bb: mov rdx, rsi
    rdx = v7492;

    // 0x1814a21ce: add rcx, rax
    rcx = v7705;

    // 0x1814a21e0: mov rax, qword ptr [rbp - 0x88]
    rax = v4426;

    // 0x1814a21e7: imul r11, rax
    r11 = t146;

    // 0x1814a21f5: imul rcx, rax
    rcx = t147;

    // 0x1814a2203: add rax, rcx
    rax = t148;

    // 0x1814a2206: imul rax, qword ptr [rbp - 0x68]
    rax = v7754;

    // 0x1814a220b: sub rcx, rax
    rcx = t149;

    // 0x1814a2218: add rdx, rcx
    rdx = t150;

    // 0x1814a221f: sub rcx, rdx
    rcx = v7766;

    // 0x1814a222c: add rsi, rcx
    rsi = t151;

    // 0x1814a2233: sub rcx, rsi
    rcx = v7788;

    // 0x1814a2240: add rdi, rcx
    rdi = t152;

    // 0x1814a2247: add r11, r8
    r11 = t153;

    // 0x1814a224a: add r11, rax
    r11 = t154;

    // 0x1814a224d: add r11, rdx
    r11 = v7840;

    // 0x1814a2250: add r11, rsi
    r11 = v7848;

    // 0x1814a2253: add r11, rdi
    r11 = v7856;

    // 0x1814a2260: add rax, r11
    rax = t155;

    // 0x1814a2263: add rax, qword ptr [rbp - 0x60]
    rax = t156;

    // 0x1814a226e: pop rbp
    rbp = v2057;

    // 0x1803ab851: mov rsp, r12
    rsp = v5690;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6119;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6602;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6800;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6967;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7000;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7053;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7088;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7147;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7208;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7269;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7412;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7473;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7932;

    // 0x180185c2c: mov r8, rcx
    r8 = v7930;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v8098;

    // 0x180185c7c: mov rbp, rax
    rbp = v8118;

    // 0x180185c83: mov rcx, rax
    rcx = v8118;

    // 0x180185cb2: xor rbp, r15
    rbp = 0xe36996f7eeb93f2d;

    // 0x180185e31: xor r14, rax
    r14 = 0x1db9142681d2b64e;

    // 0x180185e34: imul rsi, rbp
    rsi = 0x505d971feca34b79;

    // 0x180185e3b: xor rbx, rsi
    rbx = 0xb3889de9cf0702af;

    // 0x180185e42: xor rdi, r10
    rdi = 0x2b4b1201ad4c660a;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e9a: neg r13
    r13 = 0xb410fd66a147a547;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = 0x7ab30f2072cf11d;

    // 0x180185eac: sub rax, r9
    rax = 0x9ffeb17ccc678401;

    // 0x180185eaf: mov r8, r14
    r8 = v8201;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee7f = t164;
    *(uint8_t*)0x7fff001fee7e = t165;
    *(uint8_t*)0x7fff001fee7d = t166;
    *(uint8_t*)0x7fff001fee7c = t167;
    *(uint8_t*)0x7fff001fee7b = t168;
    *(uint8_t*)0x7fff001fee7a = t169;
    *(uint8_t*)0x7fff001fee79 = t170;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t178;
    *(uint8_t*)0x7fff001feebe = t179;
    *(uint8_t*)0x7fff001feebd = t180;
    *(uint8_t*)0x7fff001feebc = t181;
    *(uint8_t*)0x7fff001feebb = t182;
    *(uint8_t*)0x7fff001feeba = t183;
    *(uint8_t*)0x7fff001feeb9 = t184;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t185;
    *(uint8_t*)0x7fff001feec6 = t186;
    *(uint8_t*)0x7fff001feec5 = t187;
    *(uint8_t*)0x7fff001feec4 = t188;
    *(uint8_t*)0x7fff001feec3 = t189;
    *(uint8_t*)0x7fff001feec2 = t190;
    *(uint8_t*)0x7fff001feec1 = t191;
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
    *(uint8_t*)0x7fff001feee7 = t192;
    *(uint8_t*)0x7fff001feee6 = t193;
    *(uint8_t*)0x7fff001feee5 = t194;
    *(uint8_t*)0x7fff001feee4 = t195;
    *(uint8_t*)0x7fff001feee3 = t196;
    *(uint8_t*)0x7fff001feee2 = t197;
    *(uint8_t*)0x7fff001feee1 = t198;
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
    *(uint8_t*)0x7fff001feeff = t199;
    *(uint8_t*)0x7fff001feefe = t200;
    *(uint8_t*)0x7fff001feefd = t201;
    *(uint8_t*)0x7fff001feefc = t202;
    *(uint8_t*)0x7fff001feefb = t203;
    *(uint8_t*)0x7fff001feefa = t204;
    *(uint8_t*)0x7fff001feef9 = t205;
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
    *(uint8_t*)0x7fff001fef0f = t206;
    *(uint8_t*)0x7fff001fef0e = t207;
    *(uint8_t*)0x7fff001fef0d = t208;
    *(uint8_t*)0x7fff001fef0c = t209;
    *(uint8_t*)0x7fff001fef0b = t210;
    *(uint8_t*)0x7fff001fef0a = t211;
    *(uint8_t*)0x7fff001fef09 = t212;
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
    *(uint8_t*)0x7fff001fef37 = t213;
    *(uint8_t*)0x7fff001fef36 = t214;
    *(uint8_t*)0x7fff001fef35 = t215;
    *(uint8_t*)0x7fff001fef34 = t216;
    *(uint8_t*)0x7fff001fef33 = t217;
    *(uint8_t*)0x7fff001fef32 = t218;
    *(uint8_t*)0x7fff001fef31 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef7f = t227;
    *(uint8_t*)0x7fff001fef7e = t228;
    *(uint8_t*)0x7fff001fef7d = t229;
    *(uint8_t*)0x7fff001fef7c = t230;
    *(uint8_t*)0x7fff001fef7b = t231;
    *(uint8_t*)0x7fff001fef7a = t232;
    *(uint8_t*)0x7fff001fef79 = t233;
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
    *(uint8_t*)0x7fff001fefbf = t234;
    *(uint8_t*)0x7fff001fefbe = t235;
    *(uint8_t*)0x7fff001fefbd = t236;
    *(uint8_t*)0x7fff001fefbc = t237;
    *(uint8_t*)0x7fff001fefbb = t238;
    *(uint8_t*)0x7fff001fefba = t239;
    *(uint8_t*)0x7fff001fefb9 = t240;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180409bfc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813deccc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813decdd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814a1149: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814a116e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa9267fdcef9ec31;

    // 0x1814a1183: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa9267fdcef9ec32;

    // 0x1814a11ca: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xef7cf8b31a65c22c;

    // 0x1814a120b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x9c;
    *(uint8_t*)0x7fff001fecd6 = 0x3a;
    *(uint8_t*)0x7fff001fecd5 = 0xad;
    *(uint8_t*)0x7fff001fecd4 = 0x5b;
    *(uint8_t*)0x7fff001fecd3 = 0xf4;
    *(uint8_t*)0x7fff001fecd2 = 0x3f;
    *(uint8_t*)0x7fff001fecd1 = 0x61;
    *(uint64_t*)0x7fff001fecd0 = v2943;

    // 0x1814a1233: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0x32;
    *(uint8_t*)0x7fff001fed9d = 0x85;
    *(uint8_t*)0x7fff001fed9c = 0xf0;
    *(uint8_t*)0x7fff001fed9b = 0x7e;
    *(uint8_t*)0x7fff001fed9a = 0xc1;
    *(uint8_t*)0x7fff001fed99 = 0xae;
    *(uint64_t*)0x7fff001fed98 = v2989;

    // 0x1814a1241: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1814a124d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t241;
    *(uint8_t*)0x7fff001fed96 = t242;
    *(uint8_t*)0x7fff001fed95 = t243;
    *(uint8_t*)0x7fff001fed94 = t244;
    *(uint8_t*)0x7fff001fed93 = t245;
    *(uint8_t*)0x7fff001fed92 = t246;
    *(uint8_t*)0x7fff001fed91 = t247;
    *(uint64_t*)0x7fff001fed90 = v3025;

    // 0x1814a1260: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t248;
    *(uint8_t*)0x7fff001fed3e = t249;
    *(uint8_t*)0x7fff001fed3d = t250;
    *(uint8_t*)0x7fff001fed3c = t251;
    *(uint8_t*)0x7fff001fed3b = t252;
    *(uint8_t*)0x7fff001fed3a = t253;
    *(uint8_t*)0x7fff001fed39 = t254;
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x1814a126c: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3063;

    // 0x1814a1278: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3076;

    // 0x1814a1284: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3089;

    // 0x1814a1290: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x1814a129f: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t262;
    *(uint8_t*)0x7fff001fed16 = t263;
    *(uint8_t*)0x7fff001fed15 = t264;
    *(uint8_t*)0x7fff001fed14 = t265;
    *(uint8_t*)0x7fff001fed13 = t266;
    *(uint8_t*)0x7fff001fed12 = t267;
    *(uint8_t*)0x7fff001fed11 = t268;
    *(uint64_t*)0x7fff001fed10 = v3115;

    // 0x1814a12ae: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t269;
    *(uint8_t*)0x7fff001fed0e = t270;
    *(uint8_t*)0x7fff001fed0d = t271;
    *(uint8_t*)0x7fff001fed0c = t272;
    *(uint8_t*)0x7fff001fed0b = t273;
    *(uint8_t*)0x7fff001fed0a = t274;
    *(uint8_t*)0x7fff001fed09 = t275;
    *(uint64_t*)0x7fff001fed08 = v3128;

    // 0x1814a12c5: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t276;
    *(uint8_t*)0x7fff001fed06 = t277;
    *(uint8_t*)0x7fff001fed05 = t278;
    *(uint8_t*)0x7fff001fed04 = t279;
    *(uint8_t*)0x7fff001fed03 = t280;
    *(uint8_t*)0x7fff001fed02 = t281;
    *(uint8_t*)0x7fff001fed01 = t282;
    *(uint64_t*)0x7fff001fed00 = v3143;

    // 0x1814a12d4: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3156;

    // 0x1814a12e3: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t283;
    *(uint8_t*)0x7fff001fecfe = t284;
    *(uint8_t*)0x7fff001fecfd = t285;
    *(uint8_t*)0x7fff001fecfc = t286;
    *(uint8_t*)0x7fff001fecfb = t287;
    *(uint8_t*)0x7fff001fecfa = t288;
    *(uint8_t*)0x7fff001fecf9 = t289;
    *(uint64_t*)0x7fff001fecf8 = v3169;

    // 0x1814a12f2: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t290;
    *(uint8_t*)0x7fff001fecf6 = t291;
    *(uint8_t*)0x7fff001fecf5 = t292;
    *(uint8_t*)0x7fff001fecf4 = t293;
    *(uint8_t*)0x7fff001fecf3 = t294;
    *(uint8_t*)0x7fff001fecf2 = t295;
    *(uint8_t*)0x7fff001fecf1 = t296;
    *(uint64_t*)0x7fff001fecf0 = v3182;

    // 0x1814a1301: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3195;

    // 0x1814a1310: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3208;

    // 0x1814a131f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3221;

    // 0x1814a132b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t297;
    *(uint8_t*)0x7fff001fecde = t298;
    *(uint8_t*)0x7fff001fecdd = t299;
    *(uint8_t*)0x7fff001fecdc = t300;
    *(uint8_t*)0x7fff001fecdb = t301;
    *(uint8_t*)0x7fff001fecda = t302;
    *(uint8_t*)0x7fff001fecd9 = t303;
    *(uint64_t*)0x7fff001fecd8 = v3234;

    // 0x1814a1332: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fecb7 = 0xc;
    *(uint8_t*)0x7fff001fecb6 = 0x74;
    *(uint8_t*)0x7fff001fecb5 = 0xea;
    *(uint8_t*)0x7fff001fecb4 = 0x8;
    *(uint8_t*)0x7fff001fecb3 = 0x54;
    *(uint8_t*)0x7fff001fecb2 = 0x8d;
    *(uint8_t*)0x7fff001fecb1 = 0xc1;
    *(uint64_t*)0x7fff001fecb0 = v3006;

    // 0x1814a1359: mov eax, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x1814a1398: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3370;

    // 0x1814a13c6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3430;

    // 0x1814a13f4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3490;

    // 0x1814a1422: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3550;

    // 0x1814a1450: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3610;

    // 0x1814a147e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3670;

    // 0x1814a14ac: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x1814a14ca: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x251821c406b40494;

    // 0x1814a1514: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x1814a1522: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3305;

    // 0x1814a152d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3908;

    // 0x1814a158f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4043;

    // 0x1814a1637: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t305;
    *(uint8_t*)0x7fff001feda6 = t306;
    *(uint8_t*)0x7fff001feda5 = t307;
    *(uint8_t*)0x7fff001feda4 = t308;
    *(uint8_t*)0x7fff001feda3 = t309;
    *(uint8_t*)0x7fff001feda2 = t310;
    *(uint8_t*)0x7fff001feda1 = t311;
    *(uint64_t*)0x7fff001feda0 = v3141;

    // 0x1814a1670: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t312;
    *(uint8_t*)0x7fff001fed46 = t313;
    *(uint8_t*)0x7fff001fed45 = t314;
    *(uint8_t*)0x7fff001fed44 = t315;
    *(uint8_t*)0x7fff001fed43 = t316;
    *(uint8_t*)0x7fff001fed42 = t317;
    *(uint8_t*)0x7fff001fed41 = t318;
    *(uint64_t*)0x7fff001fed40 = v4311;

    // 0x1814a16c3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x1814a16ce: and eax, edi
    *(bytes<0>*)<sym> = t320;

    // 0x1814a16d0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v4426;

    // 0x1814a1789: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4637;

    // 0x1814a17f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbd54e016d27538a6;

    // 0x1814a1803: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4763;

    // 0x1814a18b3: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x8e;

    // 0x1814a18b9: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x66;
    *(uint8_t*)0x7fff001fedc6 = 0xc7;
    *(uint8_t*)0x7fff001fedc5 = 0x45;
    *(uint8_t*)0x7fff001fedc4 = 0x43;
    *(uint8_t*)0x7fff001fedc3 = 0xc;
    *(uint8_t*)0x7fff001fedc2 = 0x35;
    *(uint8_t*)0x7fff001fedc1 = 0x6;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1814a18d4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5028;

    // 0x1814a18ef: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1814a1942: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1814a198a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x52032a2ba5155b02;

    // 0x1814a1994: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1814a19c6: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5283;

    // 0x1814a19d4: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0x2;
    *(uint8_t*)0x7fff001fed55 = 0x7e;
    *(uint8_t*)0x7fff001fed54 = 0x5d;
    *(uint8_t*)0x7fff001fed53 = 0xb5;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0xd5;
    *(uint64_t*)0x7fff001fed50 = v5314;

    // 0x1814a19e1: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t328;
    *(uint8_t*)0x7fff001fed8e = t329;
    *(uint8_t*)0x7fff001fed8d = t330;
    *(uint8_t*)0x7fff001fed8c = t331;
    *(uint8_t*)0x7fff001fed8b = t332;
    *(uint8_t*)0x7fff001fed8a = t333;
    *(uint8_t*)0x7fff001fed89 = t334;
    *(uint64_t*)0x7fff001fed88 = v4877;

    // 0x1814a1b17: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5673;

    // 0x1814a1b3e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0x74;
    *(uint8_t*)0x7fff001fed6d = 0xea;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint8_t*)0x7fff001fed6b = 0x54;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0xc1;
    *(uint64_t*)0x7fff001fed68 = v5710;

    // 0x1814a1b57: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xc;
    *(uint8_t*)0x7fff001fedde = 0x74;
    *(uint8_t*)0x7fff001feddd = 0xea;
    *(uint8_t*)0x7fff001feddc = 0x8;
    *(uint8_t*)0x7fff001feddb = 0x54;
    *(uint8_t*)0x7fff001fedda = 0x8d;
    *(uint8_t*)0x7fff001fedd9 = 0xc1;
    *(uint64_t*)0x7fff001fedd8 = v5727;

    // 0x1814a1b6d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc;
    *(uint8_t*)0x7fff001fed86 = 0x74;
    *(uint8_t*)0x7fff001fed85 = 0xea;
    *(uint8_t*)0x7fff001fed84 = 0x8;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0xc1;
    *(uint64_t*)0x7fff001fed80 = v5744;

    // 0x1814a1b86: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xc;
    *(uint8_t*)0x7fff001fedee = 0x74;
    *(uint8_t*)0x7fff001feded = 0xea;
    *(uint8_t*)0x7fff001fedec = 0x8;
    *(uint8_t*)0x7fff001fedeb = 0x54;
    *(uint8_t*)0x7fff001fedea = 0x8d;
    *(uint8_t*)0x7fff001fede9 = 0xc1;
    *(uint64_t*)0x7fff001fede8 = v5761;

    // 0x1814a1b9c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc;
    *(uint8_t*)0x7fff001fedf6 = 0x74;
    *(uint8_t*)0x7fff001fedf5 = 0xea;
    *(uint8_t*)0x7fff001fedf4 = 0x8;
    *(uint8_t*)0x7fff001fedf3 = 0x54;
    *(uint8_t*)0x7fff001fedf2 = 0x8d;
    *(uint8_t*)0x7fff001fedf1 = 0xc1;
    *(uint64_t*)0x7fff001fedf0 = v5778;

    // 0x1814a1bb2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xc;
    *(uint8_t*)0x7fff001fede6 = 0x74;
    *(uint8_t*)0x7fff001fede5 = 0xea;
    *(uint8_t*)0x7fff001fede4 = 0x8;
    *(uint8_t*)0x7fff001fede3 = 0x54;
    *(uint8_t*)0x7fff001fede2 = 0x8d;
    *(uint8_t*)0x7fff001fede1 = 0xc1;
    *(uint64_t*)0x7fff001fede0 = v5795;

    // 0x1814a1bcc: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5814;

    // 0x1814a1c11: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
    *(uint64_t*)0x7fff001fed70 = v5882;

    // 0x1814a1c3f: mov eax, r10d
    *(bytes<0>*)<sym> = t342;

    // 0x1814a1c4c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5961;

    // 0x1814a1c60: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v5995;

    // 0x1814a1c97: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6075;

    // 0x1814a1ca5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6097;

    // 0x1814a1cb0: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v5995;

    // 0x1814a1cb4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v6119;

    // 0x1814a1cd2: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xc;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0xea;
    *(uint8_t*)0x7fff001fedfc = 0x8;
    *(uint8_t*)0x7fff001fedfb = 0x54;
    *(uint8_t*)0x7fff001fedfa = 0x8d;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v5869;

    // 0x1814a1ce3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x723ee8;

    // 0x1814a1cec: test eax, eax
    *(bytes<0>*)<sym> = 0x723ee8;

    // 0x1814a1d1e: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x2bef56;

    // 0x1814a1d26: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x5410aa;

    // 0x1814a1d38: test ebx, ebx
    *(bytes<0>*)<sym> = 0x2bef56;

    // 0x1814a1de4: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t357;
    *(uint8_t*)0x7fff001fee7e = t358;
    *(uint8_t*)0x7fff001fee7d = t359;
    *(uint8_t*)0x7fff001fee7c = t360;
    *(uint8_t*)0x7fff001fee7b = t361;
    *(uint8_t*)0x7fff001fee7a = t362;
    *(uint8_t*)0x7fff001fee79 = t363;
    *(uint64_t*)0x7fff001fee78 = v6602;

    // 0x1814a1e17: or edi, r14d
    *(bytes<0>*)<sym> = t364;

    // 0x1814a1e2e: mov qword ptr [r12 + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6681;

    // 0x1814a1e33: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v6689;

    // 0x1814a1e42: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6472;

    // 0x1814a1e79: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v6800;

    // 0x1814a1f14: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x50;
    *(uint8_t*)0x7fff001feec6 = 0x5e;
    *(uint8_t*)0x7fff001feec5 = 0x6c;
    *(uint8_t*)0x7fff001feec4 = 0x9d;
    *(uint8_t*)0x7fff001feec3 = 0x52;
    *(uint8_t*)0x7fff001feec2 = 0x60;
    *(uint8_t*)0x7fff001feec1 = 0xf3;
    *(uint64_t*)0x7fff001feec0 = v6967;

    // 0x1814a1f3c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t372;
    *(uint8_t*)0x7fff001feee6 = t373;
    *(uint8_t*)0x7fff001feee5 = t374;
    *(uint8_t*)0x7fff001feee4 = t375;
    *(uint8_t*)0x7fff001feee3 = t376;
    *(uint8_t*)0x7fff001feee2 = t377;
    *(uint8_t*)0x7fff001feee1 = t378;
    *(uint64_t*)0x7fff001feee0 = v7000;

    // 0x1814a1f6e: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t379;
    *(uint8_t*)0x7fff001feefe = t380;
    *(uint8_t*)0x7fff001feefd = t381;
    *(uint8_t*)0x7fff001feefc = t382;
    *(uint8_t*)0x7fff001feefb = t383;
    *(uint8_t*)0x7fff001feefa = t384;
    *(uint8_t*)0x7fff001feef9 = t385;
    *(uint64_t*)0x7fff001feef8 = v7053;

    // 0x1814a1f8f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
    *(uint64_t*)0x7fff001fef30 = v7088;

    // 0x1814a1fbd: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7147;

    // 0x1814a1ff2: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
    *(uint64_t*)0x7fff001fef60 = v7208;

    // 0x1814a2058: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t400;
    *(uint8_t*)0x7fff001fef7e = t401;
    *(uint8_t*)0x7fff001fef7d = t402;
    *(uint8_t*)0x7fff001fef7c = t403;
    *(uint8_t*)0x7fff001fef7b = t404;
    *(uint8_t*)0x7fff001fef7a = t405;
    *(uint8_t*)0x7fff001fef79 = t406;
    *(uint64_t*)0x7fff001fef78 = v7269;

    // 0x1814a2060: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7311;

    // 0x1814a2068: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v7319;

    // 0x1814a20aa: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7412;

    // 0x1814a20df: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t407;
    *(uint8_t*)0x7fff001fefbe = t408;
    *(uint8_t*)0x7fff001fefbd = t409;
    *(uint8_t*)0x7fff001fefbc = t410;
    *(uint8_t*)0x7fff001fefbb = t411;
    *(uint8_t*)0x7fff001fefba = t412;
    *(uint8_t*)0x7fff001fefb9 = t413;
    *(uint64_t*)0x7fff001fefb8 = v7473;

    // 0x1814a214f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t414;
    *(uint8_t*)0x7fff001fefde = t415;
    *(uint8_t*)0x7fff001fefdd = t416;
    *(uint8_t*)0x7fff001fefdc = t417;
    *(uint8_t*)0x7fff001fefdb = t418;
    *(uint8_t*)0x7fff001fefda = t419;
    *(uint8_t*)0x7fff001fefd9 = t420;
    *(uint64_t*)0x7fff001fefd8 = v7586;

    // 0x1814a2196: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7658;

    // 0x1814a21d1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7713;

    // 0x1803ab854: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ab859;

    // 0x1803ab861: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ab866;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t421;
    *(uint8_t*)0x7fff001feff6 = t422;
    *(uint8_t*)0x7fff001feff5 = t423;
    *(uint8_t*)0x7fff001feff4 = t424;
    *(uint8_t*)0x7fff001feff3 = t425;
    *(uint8_t*)0x7fff001feff2 = t426;
    *(uint8_t*)0x7fff001feff1 = t427;
    *(uint64_t*)0x7fff001feff0 = v7938;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t428;
    *(uint8_t*)0x7fff001fefee = t429;
    *(uint8_t*)0x7fff001fefed = t430;
    *(uint8_t*)0x7fff001fefec = t431;
    *(uint8_t*)0x7fff001fefeb = t432;
    *(uint8_t*)0x7fff001fefea = t433;
    *(uint8_t*)0x7fff001fefe9 = t434;
    *(uint64_t*)0x7fff001fefe8 = v7942;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t435;
    *(uint8_t*)0x7fff001fefe6 = t436;
    *(uint8_t*)0x7fff001fefe5 = t437;
    *(uint8_t*)0x7fff001fefe4 = t438;
    *(uint8_t*)0x7fff001fefe3 = t439;
    *(uint8_t*)0x7fff001fefe2 = t440;
    *(uint8_t*)0x7fff001fefe1 = t441;
    *(uint64_t*)0x7fff001fefe0 = v7962;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7952;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t442;
    *(uint8_t*)0x7fff001fefd6 = t443;
    *(uint8_t*)0x7fff001fefd5 = t444;
    *(uint8_t*)0x7fff001fefd4 = t445;
    *(uint8_t*)0x7fff001fefd3 = t446;
    *(uint8_t*)0x7fff001fefd2 = t447;
    *(uint8_t*)0x7fff001fefd1 = t448;
    *(uint64_t*)0x7fff001fefd0 = v7958;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t449;
    *(uint8_t*)0x7fff001fefce = t450;
    *(uint8_t*)0x7fff001fefcd = t451;
    *(uint8_t*)0x7fff001fefcc = t452;
    *(uint8_t*)0x7fff001fefcb = t453;
    *(uint8_t*)0x7fff001fefca = t454;
    *(uint8_t*)0x7fff001fefc9 = t455;
    *(uint64_t*)0x7fff001fefc8 = v7916;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t456;
    *(uint8_t*)0x7fff001fefc6 = t457;
    *(uint8_t*)0x7fff001fefc5 = t458;
    *(uint8_t*)0x7fff001fefc4 = t459;
    *(uint8_t*)0x7fff001fefc3 = t460;
    *(uint8_t*)0x7fff001fefc2 = t461;
    *(uint8_t*)0x7fff001fefc1 = t462;
    *(uint64_t*)0x7fff001fefc0 = v7972;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t463;
    *(uint8_t*)0x7fff001fefbe = t464;
    *(uint8_t*)0x7fff001fefbd = t465;
    *(uint8_t*)0x7fff001fefbc = t466;
    *(uint8_t*)0x7fff001fefbb = t467;
    *(uint8_t*)0x7fff001fefba = t468;
    *(uint8_t*)0x7fff001fefb9 = t469;
    *(uint64_t*)0x7fff001fefb8 = v7950;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v8100;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t470;
    *(uint8_t*)0x7fff001fef9e = t471;
    *(uint8_t*)0x7fff001fef9d = t472;
    *(uint8_t*)0x7fff001fef9c = t473;
    *(uint8_t*)0x7fff001fef9b = t474;
    *(uint8_t*)0x7fff001fef9a = t475;
    *(uint8_t*)0x7fff001fef99 = t476;
    *(uint64_t*)0x7fff001fef98 = v8100;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0x9ffeb17ccc679a63: add byte ptr [rax], al
    *(uint8_t*)0x9ffeb17ccc678401 = 0x32;
```
