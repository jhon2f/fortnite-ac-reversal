# Devirtualized pseudocode — chain bdll_1803c54fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c54fa` |
| seed | `0x5265757ae748686e` |
| insns_emulated | `3372` |
| expected_insns | `663` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x910e2cf873b0e5f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 676 |
| raw mem_writes | 6339 |
| stmts after lifting | 1909 |
| constant-only writes before fold | 1053 |
| constant-only writes after fold  | 1053 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 546 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x910e2cf873b0d1ae
   rcx = 0x0
   rdx = 0x7fff001fefc6
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x910e2cf873b0e5f6
```

## CSE common sub-expressions

```
    t1 = (v3964 ^ v3962)
    t2 = (v3966 * v3962)
    t3 = (v3977 >> 0x3c)
    t4 = (v3986 >> 0x20)
    t5 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
    t6 = (v3995 ^ v3973)
    t7 = (v4030 * v3962)
    t8 = (v4043 ^ v4041)
    t9 = (v4045 * v4041)
   t10 = (v4056 >> 0x3c)
   t11 = (v4065 >> 0x20)
   t12 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t13 = (v4074 ^ v4052)
   t14 = (v4081 * v4041)
   t15 = (v4037 ^ v4088)
   t16 = (v4101 ^ v4099)
   t17 = (v4103 * v4099)
   t18 = (v4114 >> 0x3c)
   t19 = (v4123 >> 0x20)
   t20 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
   t21 = (v4139 ^ v4092)
   t22 = (v4132 ^ v4110)
   t23 = (v4148 * v4099)
   t24 = (v4155 ^ v4088)
   t25 = (v4166 ^ v4159)
   t26 = (v4168 | v4141)
   t27 = (v4184 ^ v4182)
   t28 = (v4186 * v4182)
   t29 = (v4197 >> 0x3c)
   t30 = (v4206 >> 0x20)
   t31 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t32 = (v4215 ^ v4193)
   t33 = (v4222 * v4182)
   t34 = (v4229 ^ v4088)
   t35 = (v4240 ^ v4233)
   t36 = (v4242 | v4175)
   t37 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4320)
   t39 = (v2844 ^ v4339)
   t40 = (v4341 * v4339)
   t41 = (v4352 >> 0x3c)
   t42 = (v4361 >> 0x20)
   t43 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t44 = (v4370 ^ v4348)
   t45 = (v4377 * v4339)
   t46 = (v4384 ^ v4088)
   t47 = (v4395 - v4022)
   t48 = (v4397 - v4298)
   t49 = (v4437 + v4416)
   t50 = (v4439 * v4321)
   t51 = (v4424 + v4447)
   t52 = (v4696 + v4022)
   t53 = (v4706 - v4698)
   t54 = concat(extract<63:8>(v4447), 0x0)
   t55 = (v5004 - v4447)
   t56 = (v5012 - v4716)
   t57 = (v5028 + v5020)
   t58 = (v4698 + v2831)
   t59 = (v5038 + v4716)
   t60 = (v5054 + v5046)
   t61 = (v4388 - v5105)
   t62 = (v5175 - v5127)
   t63 = (v5183 - v5160)
   t64 = (v5199 + v5191)
   t65 = (v5285 | v5292)
   t66 = (v5209 * v5292)
   t67 = (v5324 * v5292)
   t68 = (v5292 | v5158)
   t69 = (v5316 - v5332)
   t70 = (v5362 + v5354)
   t71 = (v5354 - v5372)
   t72 = (v5395 + v5387)
   t73 = (v5436 - v5438)
   t74 = (v5448 + v5438)
   t75 = (v5478 * v5452)
   t76 = (v5484 * v5452)
   t77 = (v5495 - v5497)
   t78 = -(v5460)
   t79 = (v5480 + v5507)
   t80 = (v5491 + v5507)
   t81 = (v5561 - v5523)
   t82 = (v5434 + v5507)
   t83 = (v5581 - v5523)
   t84 = (v5589 - v5577)
   t85 = (v5597 * v5347)
   t86 = (v5347 | v5554)
   t87 = (v5499 * v5620)
   t88 = (v5633 - v5631)
   t89 = (v5635 - v5627)
   t90 = (v5627 + v5631)
   t91 = (v5659 + v5651)
   t92 = (v5701 * v5620)
   t93 = (v5713 - v5709)
   t94 = (v5729 + v5709)
   t95 = (v5507 + v3071)
   t96 = (v5760 - v5523)
   t97 = (v5768 - v5577)
   t98 = (v5776 - v5784)
   t99 = (v5798 + v5523)
  t100 = (v5806 + v5577)
  t101 = (v5814 + v5784)
  t102 = (v5822 + v5794)
  t103 = (v5849 - v5851)
  t104 = (v5554 | v5405)
  t105 = (v5861 * v5853)
  t106 = (v5868 + v5851)
  t107 = (v5994 + v5301)
  t108 = (v6039 + v5332)
  t109 = (v6047 + v5372)
  t110 = (v6071 + v6063)
  t111 = (v6073 + v5068)
  t112 = (v6277 * v6275)
  t113 = (v6283 >> 0x20)
  t114 = (v6292 >> 0x3c)
  t115 = (v6285 >> (zext<64>(extract<7:0>(v6294)) & 0x3f))
  t116 = (v6301 ^ v6279)
  t117 = (v6310 * v6275)
  t118 = (v6317 ^ v6121)
  t119 = (v6330 * v6321)
  t120 = (v6336 ^ v6332)
  t121 = zext<?>(v6345)
  t122 = concat(extract<63:8>(v6346), (extract<7:0>(v6345) ^ 0xa5))
  t123 = (v6393 * v6321)
  t124 = (v6399 ^ v6121)
  t125 = (v6401 ^ v6395)
  t126 = (v6415 * v6321)
  t127 = (v6421 ^ v6417)
  t128 = (v6382 * v6321)
  t129 = (v6434 - v6430)
  t130 = extract<63:56>(v2059)
  t131 = extract<55:48>(v2059)
  t132 = extract<47:40>(v2059)
  t133 = extract<39:32>(v2059)
  t134 = extract<31:24>(v2059)
  t135 = extract<23:16>(v2059)
  t136 = extract<15:8>(v2059)
  t137 = extract<63:56>(v2050)
  t138 = extract<55:48>(v2050)
  t139 = extract<47:40>(v2050)
  t140 = extract<39:32>(v2050)
  t141 = extract<31:24>(v2050)
  t142 = extract<23:16>(v2050)
  t143 = extract<15:8>(v2050)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2048)
  t152 = extract<55:48>(v2048)
  t153 = extract<47:40>(v2048)
  t154 = extract<39:32>(v2048)
  t155 = extract<31:24>(v2048)
  t156 = extract<23:16>(v2048)
  t157 = extract<15:8>(v2048)
  t158 = extract<63:56>(v2049)
  t159 = extract<55:48>(v2049)
  t160 = extract<47:40>(v2049)
  t161 = extract<39:32>(v2049)
  t162 = extract<31:24>(v2049)
  t163 = extract<23:16>(v2049)
  t164 = extract<15:8>(v2049)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2051)
  t180 = extract<55:48>(v2051)
  t181 = extract<47:40>(v2051)
  t182 = extract<39:32>(v2051)
  t183 = extract<31:24>(v2051)
  t184 = extract<23:16>(v2051)
  t185 = extract<15:8>(v2051)
  t186 = extract<63:56>(v2247)
  t187 = extract<55:48>(v2247)
  t188 = extract<47:40>(v2247)
  t189 = extract<39:32>(v2247)
  t190 = extract<31:24>(v2247)
  t191 = extract<23:16>(v2247)
  t192 = extract<15:8>(v2247)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2057)
  t208 = extract<55:48>(v2057)
  t209 = extract<47:40>(v2057)
  t210 = extract<39:32>(v2057)
  t211 = extract<31:24>(v2057)
  t212 = extract<23:16>(v2057)
  t213 = extract<15:8>(v2057)
  t214 = extract<63:56>(v2846)
  t215 = extract<55:48>(v2846)
  t216 = extract<47:40>(v2846)
  t217 = extract<39:32>(v2846)
  t218 = extract<31:24>(v2846)
  t219 = extract<23:16>(v2846)
  t220 = extract<15:8>(v2846)
  t221 = extract<63:56>(v2872)
  t222 = extract<55:48>(v2872)
  t223 = extract<47:40>(v2872)
  t224 = extract<39:32>(v2872)
  t225 = extract<31:24>(v2872)
  t226 = extract<23:16>(v2872)
  t227 = extract<15:8>(v2872)
  t228 = extract<63:56>(v2947)
  t229 = extract<55:48>(v2947)
  t230 = extract<47:40>(v2947)
  t231 = extract<39:32>(v2947)
  t232 = extract<31:24>(v2947)
  t233 = extract<23:16>(v2947)
  t234 = extract<15:8>(v2947)
  t235 = extract<63:56>(v2980)
  t236 = extract<55:48>(v2980)
  t237 = extract<47:40>(v2980)
  t238 = extract<39:32>(v2980)
  t239 = extract<31:24>(v2980)
  t240 = extract<23:16>(v2980)
  t241 = extract<15:8>(v2980)
  t242 = extract<63:56>(v2993)
  t243 = extract<55:48>(v2993)
  t244 = extract<47:40>(v2993)
  t245 = extract<39:32>(v2993)
  t246 = extract<31:24>(v2993)
  t247 = extract<23:16>(v2993)
  t248 = extract<15:8>(v2993)
  t249 = extract<63:56>(v3006)
  t250 = extract<55:48>(v3006)
  t251 = extract<47:40>(v3006)
  t252 = extract<39:32>(v3006)
  t253 = extract<31:24>(v3006)
  t254 = extract<23:16>(v3006)
  t255 = extract<15:8>(v3006)
  t256 = extract<63:56>(v3032)
  t257 = extract<55:48>(v3032)
  t258 = extract<47:40>(v3032)
  t259 = extract<39:32>(v3032)
  t260 = extract<31:24>(v3032)
  t261 = extract<23:16>(v3032)
  t262 = extract<15:8>(v3032)
  t263 = extract<63:56>(v3045)
  t264 = extract<55:48>(v3045)
  t265 = extract<47:40>(v3045)
  t266 = extract<39:32>(v3045)
  t267 = extract<31:24>(v3045)
  t268 = extract<23:16>(v3045)
  t269 = extract<15:8>(v3045)
  t270 = extract<63:56>(v3071)
  t271 = extract<55:48>(v3071)
  t272 = extract<47:40>(v3071)
  t273 = extract<39:32>(v3071)
  t274 = extract<31:24>(v3071)
  t275 = extract<23:16>(v3071)
  t276 = extract<15:8>(v3071)
  t277 = (0x1 & extract<31:0>(v4316))
  t278 = extract<63:56>(v4321)
  t279 = extract<55:48>(v4321)
  t280 = extract<47:40>(v4321)
  t281 = extract<39:32>(v4321)
  t282 = extract<31:24>(v4320)
  t283 = extract<23:16>(v4320)
  t284 = extract<15:8>(v4320)
  t285 = extract<63:56>(v4447)
  t286 = extract<55:48>(v4447)
  t287 = extract<47:40>(v4447)
  t288 = extract<39:32>(v4447)
  t289 = extract<31:24>(v4447)
  t290 = extract<23:16>(v4447)
  t291 = extract<15:8>(v4447)
  t292 = extract<63:56>(v4518)
  t293 = extract<55:48>(v4518)
  t294 = extract<47:40>(v4518)
  t295 = extract<39:32>(v4518)
  t296 = extract<31:24>(v4518)
  t297 = extract<23:16>(v4518)
  t298 = extract<15:8>(v4518)
  t299 = extract<63:56>(v5068)
  t300 = extract<55:48>(v5068)
  t301 = extract<47:40>(v5068)
  t302 = extract<39:32>(v5068)
  t303 = extract<31:24>(v5068)
  t304 = extract<23:16>(v5068)
  t305 = extract<15:8>(v5068)
  t306 = extract<63:56>(v5301)
  t307 = extract<55:48>(v5301)
  t308 = extract<47:40>(v5301)
  t309 = extract<39:32>(v5301)
  t310 = extract<31:24>(v5301)
  t311 = extract<23:16>(v5301)
  t312 = extract<15:8>(v5301)
  t313 = extract<63:56>(v5332)
  t314 = extract<55:48>(v5332)
  t315 = extract<47:40>(v5332)
  t316 = extract<39:32>(v5332)
  t317 = extract<31:24>(v5332)
  t318 = extract<23:16>(v5332)
  t319 = extract<15:8>(v5332)
  t320 = extract<63:56>(v5372)
  t321 = extract<55:48>(v5372)
  t322 = extract<47:40>(v5372)
  t323 = extract<39:32>(v5372)
  t324 = extract<31:24>(v5372)
  t325 = extract<23:16>(v5372)
  t326 = extract<15:8>(v5372)
  t327 = extract<63:56>(v5605)
  t328 = extract<55:48>(v5605)
  t329 = extract<47:40>(v5605)
  t330 = extract<39:32>(v5605)
  t331 = extract<31:24>(v5605)
  t332 = extract<23:16>(v5605)
  t333 = extract<15:8>(v5605)
  t334 = extract<63:56>(v5673)
  t335 = extract<55:48>(v5673)
  t336 = extract<47:40>(v5673)
  t337 = extract<39:32>(v5673)
  t338 = extract<31:24>(v5673)
  t339 = extract<23:16>(v5673)
  t340 = extract<15:8>(v5673)
  t341 = extract<63:56>(v5663)
  t342 = extract<55:48>(v5663)
  t343 = extract<47:40>(v5663)
  t344 = extract<39:32>(v5663)
  t345 = extract<31:24>(v5663)
  t346 = extract<23:16>(v5663)
  t347 = extract<15:8>(v5663)
  t348 = extract<63:56>(v5741)
  t349 = extract<55:48>(v5741)
  t350 = extract<47:40>(v5741)
  t351 = extract<39:32>(v5741)
  t352 = extract<31:24>(v5741)
  t353 = extract<23:16>(v5741)
  t354 = extract<15:8>(v5741)
  t355 = extract<63:56>(v5830)
  t356 = extract<55:48>(v5830)
  t357 = extract<47:40>(v5830)
  t358 = extract<39:32>(v5830)
  t359 = extract<31:24>(v5830)
  t360 = extract<23:16>(v5830)
  t361 = extract<15:8>(v5830)
  t362 = extract<63:56>(v5872)
  t363 = extract<55:48>(v5872)
  t364 = extract<47:40>(v5872)
  t365 = extract<39:32>(v5872)
  t366 = extract<31:24>(v5872)
  t367 = extract<23:16>(v5872)
  t368 = extract<15:8>(v5872)
  t369 = extract<63:56>(v6002)
  t370 = extract<55:48>(v6002)
  t371 = extract<47:40>(v6002)
  t372 = extract<39:32>(v6002)
  t373 = extract<31:24>(v6002)
  t374 = extract<23:16>(v6002)
  t375 = extract<15:8>(v6002)
  t376 = extract<63:56>(v6137)
  t377 = extract<55:48>(v6137)
  t378 = extract<47:40>(v6137)
  t379 = extract<39:32>(v6137)
  t380 = extract<31:24>(v6137)
  t381 = extract<23:16>(v6137)
  t382 = extract<15:8>(v6137)
  t383 = extract<63:56>(v6141)
  t384 = extract<55:48>(v6141)
  t385 = extract<47:40>(v6141)
  t386 = extract<39:32>(v6141)
  t387 = extract<31:24>(v6141)
  t388 = extract<23:16>(v6141)
  t389 = extract<15:8>(v6141)
  t390 = extract<63:56>(v6157)
  t391 = extract<55:48>(v6157)
  t392 = extract<47:40>(v6157)
  t393 = extract<39:32>(v6157)
  t394 = extract<31:24>(v6157)
  t395 = extract<23:16>(v6157)
  t396 = extract<15:8>(v6157)
  t397 = extract<63:56>(v6115)
  t398 = extract<55:48>(v6115)
  t399 = extract<47:40>(v6115)
  t400 = extract<39:32>(v6115)
  t401 = extract<31:24>(v6115)
  t402 = extract<23:16>(v6115)
  t403 = extract<15:8>(v6115)
  t404 = extract<63:56>(v6171)
  t405 = extract<55:48>(v6171)
  t406 = extract<47:40>(v6171)
  t407 = extract<39:32>(v6171)
  t408 = extract<31:24>(v6171)
  t409 = extract<23:16>(v6171)
  t410 = extract<15:8>(v6171)
  t411 = extract<63:56>(v6149)
  t412 = extract<55:48>(v6149)
  t413 = extract<47:40>(v6149)
  t414 = extract<39:32>(v6149)
  t415 = extract<31:24>(v6149)
  t416 = extract<23:16>(v6149)
  t417 = extract<15:8>(v6149)
  t418 = (extract<31:0>(v6321) * 0x3c)
  t419 = extract<63:56>(v6423)
  t420 = extract<55:48>(v6423)
  t421 = extract<47:40>(v6423)
  t422 = extract<39:32>(v6423)
  t423 = extract<31:24>(v6423)
  t424 = extract<23:16>(v6423)
  t425 = extract<15:8>(v6423)
  t426 = extract<7:0>(v6436)
  t427 = (0x2 * extract<7:0>(v6436))
  t428 = (0x3 * extract<7:0>(v6436))
  t429 = (0x4 * extract<7:0>(v6436))
  t430 = (0x5 * extract<7:0>(v6436))
  t431 = (0x6 * extract<7:0>(v6436))
  t432 = (0x7 * extract<7:0>(v6436))
  t433 = (0x8 * extract<7:0>(v6436))
  t434 = (0x9 * extract<7:0>(v6436))
  t435 = (0xa * extract<7:0>(v6436))
  t436 = (0xb * extract<7:0>(v6436))
  t437 = (0xc * extract<7:0>(v6436))
  t438 = (0xd * extract<7:0>(v6436))
  t439 = (0xe * extract<7:0>(v6436))
  t440 = (0xf * extract<7:0>(v6436))
  t441 = (0x10 * extract<7:0>(v6436))
  t442 = (0x11 * extract<7:0>(v6436))
  t443 = (0x12 * extract<7:0>(v6436))
  t444 = (0x13 * extract<7:0>(v6436))
  t445 = (0x14 * extract<7:0>(v6436))
  t446 = (0x15 * extract<7:0>(v6436))
  t447 = (0x16 * extract<7:0>(v6436))
  t448 = (0x17 * extract<7:0>(v6436))
  t449 = (0x18 * extract<7:0>(v6436))
  t450 = (0x19 * extract<7:0>(v6436))
  t451 = (0x1a * extract<7:0>(v6436))
  t452 = (0x1b * extract<7:0>(v6436))
  t453 = (0x1c * extract<7:0>(v6436))
  t454 = (0x1d * extract<7:0>(v6436))
  t455 = (0x1e * extract<7:0>(v6436))
  t456 = (0x1f * extract<7:0>(v6436))
  t457 = (0x20 * extract<7:0>(v6436))
  t458 = (0x21 * extract<7:0>(v6436))
  t459 = (0x22 * extract<7:0>(v6436))
  t460 = (0x23 * extract<7:0>(v6436))
  t461 = (0x24 * extract<7:0>(v6436))
  t462 = (0x25 * extract<7:0>(v6436))
  t463 = (0x26 * extract<7:0>(v6436))
  t464 = (0x27 * extract<7:0>(v6436))
  t465 = (0x28 * extract<7:0>(v6436))
  t466 = (0x29 * extract<7:0>(v6436))
  t467 = (0x2a * extract<7:0>(v6436))
  t468 = (0x2b * extract<7:0>(v6436))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801de79b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810da3a1: mov rbp, rsp
    rbp = v2809;

    // 0x1810da3ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810da3b3: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x1810da3b8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1810da3c4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1810da3d0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1810da3dc: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x1810da403: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1810da415: mov rdi, r10
    rdi = v2919;

    // 0x1810da428: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1810da434: imul r9, rdx
    r9 = v2939;

    // 0x1810da43e: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1810da44d: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x1810da45c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1810da477: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1810da486: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1810da492: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810da49e: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1810da4ad: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1810da4b9: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2742;

    // 0x1810da4fe: imul rsi, rdx
    rsi = v3135;

    // 0x1810da50f: mov r10, rbx
    r10 = v3114;

    // 0x1810da512: xor rbx, rsi
    rbx = v3163;

    // 0x1810da519: mov rcx, rbx
    rcx = v3174;

    // 0x1810da520: mov rax, rbx
    rax = v3174;

    // 0x1810da534: mov r15, r10
    r15 = v3165;

    // 0x1810da537: mov r13, r10
    r13 = v3165;

    // 0x1810da53a: xor r15, r14
    r15 = v3203;

    // 0x1810da541: mov rcx, r15
    rcx = v3216;

    // 0x1810da548: mov r10, r15
    r10 = v3216;

    // 0x1810da54f: shr r10, cl
    r10 = v3231;

    // 0x1810da56a: mov r14, r13
    r14 = v3207;

    // 0x1810da56d: xor r14, rbx
    r14 = v3267;

    // 0x1810da574: mov rcx, r14
    rcx = v3278;

    // 0x1810da57b: mov rsi, r14
    rsi = v3278;

    // 0x1810da599: mov r14, r13
    r14 = v3207;

    // 0x1810da5a3: xor r14, rbx
    r14 = v3325;

    // 0x1810da5aa: mov rcx, r14
    rcx = v3347;

    // 0x1810da5b1: mov r15, r14
    r15 = v3347;

    // 0x1810da605: mov r15, r13
    r15 = v3207;

    // 0x1810da608: xor r15, r14
    r15 = v3456;

    // 0x1810da60f: mov rcx, r15
    rcx = v3467;

    // 0x1810da61d: mov r12, r15
    r12 = v3467;

    // 0x1810da624: shr r12, cl
    r12 = v3493;

    // 0x1810da666: sub rcx, rsi
    rcx = v3581;

    // 0x1810da669: imul rcx, rax
    rcx = v3583;

    // 0x1810da691: mov rax, qword ptr [rbp - 0x20]
    rax = v3058;

    // 0x1810da695: mov r14, rax
    r14 = v3638;

    // 0x1810da698: xor r14, rbx
    r14 = v3636;

    // 0x1810da69f: mov rcx, r14
    rcx = v3649;

    // 0x1810da6a6: mov r10, r14
    r10 = v3649;

    // 0x1810da6ad: shr r10, cl
    r10 = v3664;

    // 0x1810da6ba: mov r12, rax
    r12 = v3638;

    // 0x1810da6bd: xor r12, r15
    r12 = v3678;

    // 0x1810da6c4: mov rcx, r12
    rcx = v3689;

    // 0x1810da6cb: mov r13, r12
    r13 = v3689;

    // 0x1810da6fd: mov r15, rax
    r15 = v3638;

    // 0x1810da700: xor r15, r14
    r15 = v3756;

    // 0x1810da707: mov rcx, r15
    rcx = v3767;

    // 0x1810da70e: mov r12, r15
    r12 = v3767;

    // 0x1810da739: mov r12, rax
    r12 = v3638;

    // 0x1810da73c: xor r12, r15
    r12 = v3823;

    // 0x1810da743: mov rcx, r12
    rcx = v3834;

    // 0x1810da74a: mov r13, r12
    r13 = v3834;

    // 0x1810da771: mov r13, r11
    r13 = v2885;

    // 0x1810da774: mov r11, qword ptr [rbp - 0x18]
    r11 = v3623;

    // 0x1810da7a2: mov r14, r8
    r14 = v2844;

    // 0x1810da7a5: xor r14, rdx
    r14 = t1;

    // 0x1810da7a8: imul r14, rdx
    r14 = t2;

    // 0x1810da7ac: mov rcx, r14
    rcx = v3973;

    // 0x1810da7af: shr rcx, 0x3c
    rcx = t3;

    // 0x1810da7b3: mov rdi, r14
    rdi = v3973;

    // 0x1810da7b6: shr rdi, 0x20
    rdi = t4;

    // 0x1810da7ba: shr rdi, cl
    rdi = t5;

    // 0x1810da7c3: mov r12, qword ptr [rbp - 8]
    r12 = v3591;

    // 0x1810da7c7: add r12, rsi
    r12 = v4020;

    // 0x1810da7ca: xor rdi, r14
    rdi = t6;

    // 0x1810da7cd: imul rdi, rdx
    rdi = t7;

    // 0x1810da7db: mov rbx, r8
    rbx = v2844;

    // 0x1810da7de: xor rbx, rsi
    rbx = t8;

    // 0x1810da7e1: imul rbx, rsi
    rbx = t9;

    // 0x1810da7e5: mov rcx, rbx
    rcx = v4052;

    // 0x1810da7e8: shr rcx, 0x3c
    rcx = t10;

    // 0x1810da7ec: mov rdx, rbx
    rdx = v4052;

    // 0x1810da7ef: shr rdx, 0x20
    rdx = t11;

    // 0x1810da7f3: shr rdx, cl
    rdx = t12;

    // 0x1810da7f6: xor rdx, rbx
    rdx = t13;

    // 0x1810da7f9: imul rdx, rsi
    rdx = t14;

    // 0x1810da7fd: xor rdi, rdx
    rdi = t15;

    // 0x1810da80a: mov rbx, r8
    rbx = v2844;

    // 0x1810da80d: xor rbx, rsi
    rbx = t16;

    // 0x1810da810: imul rbx, rsi
    rbx = t17;

    // 0x1810da814: mov rcx, rbx
    rcx = v4110;

    // 0x1810da817: shr rcx, 0x3c
    rcx = t18;

    // 0x1810da81b: mov r14, rbx
    r14 = v4110;

    // 0x1810da81e: shr r14, 0x20
    r14 = t19;

    // 0x1810da822: shr r14, cl
    r14 = t20;

    // 0x1810da82f: xor rcx, rdi
    rcx = t21;

    // 0x1810da832: xor r14, rbx
    r14 = t22;

    // 0x1810da835: imul r14, rsi
    r14 = t23;

    // 0x1810da839: xor r14, rdx
    r14 = t24;

    // 0x1810da846: xor rsi, r14
    rsi = t25;

    // 0x1810da849: or rsi, rcx
    rsi = t26;

    // 0x1810da856: mov rbx, r8
    rbx = v2844;

    // 0x1810da859: xor rbx, rdi
    rbx = t27;

    // 0x1810da85c: imul rbx, rdi
    rbx = t28;

    // 0x1810da860: mov rcx, rbx
    rcx = v4193;

    // 0x1810da863: shr rcx, 0x3c
    rcx = t29;

    // 0x1810da867: mov r14, rbx
    r14 = v4193;

    // 0x1810da86a: shr r14, 0x20
    r14 = t30;

    // 0x1810da86e: shr r14, cl
    r14 = t31;

    // 0x1810da871: xor r14, rbx
    r14 = t32;

    // 0x1810da874: imul r14, rdi
    r14 = t33;

    // 0x1810da878: xor r14, rdx
    r14 = t34;

    // 0x1810da885: xor rcx, r14
    rcx = t35;

    // 0x1810da890: or rax, rdi
    rax = v4002;

    // 0x1810da8ab: imul r10, rax
    r10 = v4290;

    // 0x1810da8b1: or rcx, rsi
    rcx = t36;

    // 0x1810da8b4: sete dil
    rdi = t37;

    // 0x1810da8b8: mov rbx, r11
    rbx = v3901;

    // 0x1810da8bb: and ebx, edi
    rbx = t38;

    // 0x1810da8cb: xor r8, rdi
    r8 = t39;

    // 0x1810da8ce: imul r8, rdi
    r8 = t40;

    // 0x1810da8d2: mov rcx, r8
    rcx = v4348;

    // 0x1810da8d5: shr rcx, 0x3c
    rcx = t41;

    // 0x1810da8d9: mov rsi, r8
    rsi = v4348;

    // 0x1810da8dc: shr rsi, 0x20
    rsi = t42;

    // 0x1810da8e0: shr rsi, cl
    rsi = t43;

    // 0x1810da8e3: xor rsi, r8
    rsi = t44;

    // 0x1810da8e6: imul rsi, rdi
    rsi = t45;

    // 0x1810da8ea: xor rsi, rdx
    rsi = t46;

    // 0x1810da8ed: mov rax, rsi
    rax = v4388;

    // 0x1810da8f0: sub rax, r12
    rax = t47;

    // 0x1810da8f7: sub rax, r10
    rax = t48;

    // 0x1810da8fa: mov r11, r10
    r11 = v4298;

    // 0x1810da90b: add r10, rax
    r10 = t49;

    // 0x1810da90e: imul r10, rbx
    r10 = t50;

    // 0x1810da930: mov r15, qword ptr [rbp - 0x20]
    r15 = v3058;

    // 0x1810da934: mov rbx, r15
    rbx = v4476;

    // 0x1810da937: xor rbx, rdi
    rbx = v4474;

    // 0x1810da93e: mov rcx, rbx
    rcx = v4487;

    // 0x1810da945: mov rdx, rbx
    rdx = v4487;

    // 0x1810da959: mov r8, qword ptr [rbp - 0x28]
    r8 = v3006;

    // 0x1810da972: mov rbx, r15
    rbx = v4476;

    // 0x1810da975: xor rbx, rdi
    rbx = v4542;

    // 0x1810da97c: mov rcx, rbx
    rcx = v4553;

    // 0x1810da983: mov r9, rbx
    r9 = v4553;

    // 0x1810da9a1: mov rbx, r15
    rbx = v4476;

    // 0x1810da9a4: xor rbx, rdi
    rbx = v4600;

    // 0x1810da9ab: mov rcx, rbx
    rcx = v4611;

    // 0x1810da9b2: mov r14, rbx
    r14 = v4611;

    // 0x1810da9ee: lea rdx, [r11 + r10]
    rdx = t51;

    // 0x1810da9f2: add rdx, r12
    rdx = t52;

    // 0x1810da9ff: sub rdi, rdx
    rdi = t53;

    // 0x1810daa02: imul rdi, r8
    rdi = v4708;

    // 0x1810daa09: sete r10b
    r10 = t54;

    // 0x1810daa17: mov rbx, r15
    rbx = v4476;

    // 0x1810daa1a: mov r11, r15
    r11 = v4476;

    // 0x1810daa1d: xor rbx, r8
    rbx = v4729;

    // 0x1810daa24: mov rcx, rbx
    rcx = v4742;

    // 0x1810daa2b: mov r14, rbx
    r14 = v4742;

    // 0x1810daa3c: and r10b, al
    r10 = t54;

    // 0x1810daa56: mov rax, r11
    rax = v4733;

    // 0x1810daa59: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3084;

    // 0x1810daa60: mov r12, qword ptr [rbp - 0x98]
    r12 = v3926;

    // 0x1810daa67: imul rax, r12
    rax = v4819;

    // 0x1810daa7c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3539;

    // 0x1810daa80: mov r13, rbx
    r13 = v4847;

    // 0x1810daaa7: sub rcx, r11
    rcx = v4843;

    // 0x1810daab9: add r13, r11
    r13 = v4733;

    // 0x1810daaca: xor r11, rax
    r11 = v4931;

    // 0x1810daad1: mov rcx, r11
    rcx = v4940;

    // 0x1810daad8: mov r8, r11
    r8 = v4940;

    // 0x1810daafb: sub r8, qword ptr [rbp - 0x30]
    r8 = t55;

    // 0x1810daaff: sub r8, rdi
    r8 = t56;

    // 0x1810dab0c: add rax, r8
    rax = t57;

    // 0x1810dab0f: add rdx, qword ptr [rbp - 0x78]
    rdx = t58;

    // 0x1810dab13: add rdx, rdi
    rdx = t59;

    // 0x1810dab20: add rcx, rdx
    rcx = t60;

    // 0x1810dab27: add rcx, rax
    rcx = v5056;

    // 0x1810dab38: mov rax, qword ptr [rbp - 0x58]
    rax = v3412;

    // 0x1810dab3f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3563;

    // 0x1810dab46: imul r14, r8
    r14 = v5091;

    // 0x1810dab5a: imul rcx, qword ptr [rbp - 0x60]
    rcx = v5115;

    // 0x1810dab5f: mov rdi, rcx
    rdi = v5123;

    // 0x1810dab76: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4249;

    // 0x1810dab7a: imul rdx, rcx
    rdx = v5150;

    // 0x1810dab82: sub rsi, r14
    rsi = t61;

    // 0x1810dab85: sub rsi, rdi
    rsi = t62;

    // 0x1810dab88: sub rsi, rdx
    rsi = t63;

    // 0x1810dab95: add rax, rsi
    rax = t64;

    // 0x1810dab98: mov rsi, rax
    rsi = v5201;

    // 0x1810dab9b: mov rax, rbx
    rax = v4847;

    // 0x1810dab9e: mov r11, rbx
    r11 = v4847;

    // 0x1810daba1: mov rdi, rbx
    rdi = v4847;

    // 0x1810dabce: lea r10, [rax + r9]
    r10 = v5240;

    // 0x1810dabd2: imul r10, r8
    r10 = v5242;

    // 0x1810dabd9: mov rdi, rdx
    rdi = v5223;

    // 0x1810dabdf: imul rdi, qword ptr [rbp - 0x48]
    rdi = v5258;

    // 0x1810dabe8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4683;

    // 0x1810dabef: mov r13, rdx
    r13 = v5281;

    // 0x1810dabf5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4321;

    // 0x1810dabf9: or r13, rbx
    r13 = t65;

    // 0x1810dabfc: imul rsi, rbx
    rsi = t66;

    // 0x1810dac0a: imul r9, rbx
    r9 = t67;

    // 0x1810dac12: or rbx, rcx
    rbx = t68;

    // 0x1810dac15: sub rax, r9
    rax = t69;

    // 0x1810dac22: add rcx, rax
    rcx = t70;

    // 0x1810dac25: imul rcx, rdx
    rcx = v5364;

    // 0x1810dac2d: sub rax, rcx
    rax = t71;

    // 0x1810dac3a: add rcx, rax
    rcx = t72;

    // 0x1810dac3d: or r13, r15
    r13 = v5294;

    // 0x1810dac48: or r15, rdx
    r15 = v5281;

    // 0x1810dac4b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2947;

    // 0x1810dac4f: mov rax, rcx
    rax = v5434;

    // 0x1810dac52: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3097;

    // 0x1810dac59: sub rax, rdx
    rax = t73;

    // 0x1810dac5c: imul rax, r12
    rax = v5440;

    // 0x1810dac60: add rax, rdx
    rax = t74;

    // 0x1810dac63: mov r12, qword ptr [rbp - 0x70]
    r12 = v3045;

    // 0x1810dac91: imul r9, rax
    r9 = t75;

    // 0x1810dac98: imul rsi, rax
    rsi = t76;

    // 0x1810dac9c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2846;

    // 0x1810daca3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3032;

    // 0x1810dacaa: sub rdi, rax
    rdi = t77;

    // 0x1810dacad: sub rdx, r12
    rdx = t78;

    // 0x1810dacb0: add r9, rdx
    r9 = t79;

    // 0x1810dacb3: imul r9, r8
    r9 = v5515;

    // 0x1810dacb7: mov r12, qword ptr [rbp - 0x10]
    r12 = v4878;

    // 0x1810dacbb: add r12, qword ptr [rbp - 0x28]
    r12 = v4857;

    // 0x1810dacc7: mov r12, qword ptr [rbp - 0x60]
    r12 = v4002;

    // 0x1810daccb: or r8, r12
    r8 = v5099;

    // 0x1810dacce: add rsi, rdx
    rsi = t80;

    // 0x1810dacd1: sub rsi, r9
    rsi = t81;

    // 0x1810dacd4: imul rsi, r12
    rsi = v5569;

    // 0x1810dacd8: add rcx, rdx
    rcx = t82;

    // 0x1810dacdb: sub rcx, r9
    rcx = t83;

    // 0x1810dacde: sub rcx, rsi
    rcx = t84;

    // 0x1810dace1: imul rcx, rbx
    rcx = t85;

    // 0x1810dace9: or rbx, r8
    rbx = t86;

    // 0x1810dacec: imul rdi, rbx
    rdi = t87;

    // 0x1810dacf0: mov rcx, rax
    rcx = v5497;

    // 0x1810dacf3: mov rax, qword ptr [rbp - 0xc8]
    rax = v2980;

    // 0x1810dacfa: sub rax, rcx
    rax = t88;

    // 0x1810dacfd: sub rax, rdi
    rax = t89;

    // 0x1810dad00: add rdi, rcx
    rdi = t90;

    // 0x1810dad03: imul rax, r15
    rax = v5643;

    // 0x1810dad07: add rax, rdi
    rax = t91;

    // 0x1810dad0a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1810dad11: mov rdi, qword ptr [rbp - 8]
    rdi = v5068;

    // 0x1810dad1e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2872;

    // 0x1810dad25: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3207;

    // 0x1810dad2c: sub rax, rdi
    rax = v5697;

    // 0x1810dad2f: imul rax, rbx
    rax = t92;

    // 0x1810dad33: sub rcx, rdi
    rcx = v5631;

    // 0x1810dad36: sub rcx, rax
    rcx = t93;

    // 0x1810dad39: imul rcx, r15
    rcx = v5721;

    // 0x1810dad3d: add rcx, rax
    rcx = t94;

    // 0x1810dad40: add rcx, rdi
    rcx = v5733;

    // 0x1810dad48: add rdx, qword ptr [rbp - 0xd0]
    rdx = t95;

    // 0x1810dad4f: sub rdx, r9
    rdx = t96;

    // 0x1810dad52: sub rdx, rsi
    rdx = t97;

    // 0x1810dad55: mov rax, qword ptr [rbp - 0x68]
    rax = v5605;

    // 0x1810dad59: sub rdx, rax
    rdx = t98;

    // 0x1810dad5c: imul rdx, r15
    rdx = v5786;

    // 0x1810dad60: add r11, qword ptr [rbp - 0x70]
    r11 = v3045;

    // 0x1810dad64: add r11, r9
    r11 = t99;

    // 0x1810dad67: add r11, rsi
    r11 = t100;

    // 0x1810dad6a: add r11, rax
    r11 = t101;

    // 0x1810dad6d: add r11, rdx
    r11 = t102;

    // 0x1810dad78: mov rax, qword ptr [rbp - 0xe0]
    rax = v2993;

    // 0x1810dad7f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3019;

    // 0x1810dad86: sub rax, rcx
    rax = t103;

    // 0x1810dad89: or r8, r13
    r8 = t104;

    // 0x1810dad8c: imul r8, rax
    r8 = t105;

    // 0x1810dad90: add r8, rcx
    r8 = t106;

    // 0x1810dad9b: mov rax, qword ptr [rbp - 0x28]
    rax = v4857;

    // 0x1810dad9f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5537;

    // 0x1810dada3: sub rax, rsi
    rax = v5891;

    // 0x1810dada6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4897;

    // 0x1810dadad: add rcx, rax
    rcx = v5895;

    // 0x1810dadb5: sub rax, rcx
    rax = v5895;

    // 0x1810dadb8: mov rdx, rcx
    rdx = v5913;

    // 0x1810dadbf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4912;

    // 0x1810dadc3: add rcx, rsi
    rcx = v5893;

    // 0x1810dadc6: add rcx, rdx
    rcx = v5925;

    // 0x1810dadc9: add rcx, rax
    rcx = v5927;

    // 0x1810daded: add rax, qword ptr [rbp - 0x38]
    rax = t107;

    // 0x1810dadf9: mov rax, qword ptr [rbp - 0x50]
    rax = v5225;

    // 0x1810dadfd: add rax, qword ptr [rbp - 0xf8]
    rax = v2859;

    // 0x1810dae0b: add r10, qword ptr [rbp - 0x30]
    r10 = t108;

    // 0x1810dae0f: add r10, qword ptr [rbp - 0x18]
    r10 = t109;

    // 0x1810dae13: add r10, qword ptr [rbp - 0x40]
    r10 = v6055;

    // 0x1810dae21: add rax, r10
    rax = t110;

    // 0x1810dae24: add rax, qword ptr [rbp - 8]
    rax = t111;

    // 0x1810dae2f: pop rbp
    rbp = v2057;

    // 0x1803e7ddc: mov rsp, r12
    rsp = v5671;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5663;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5741;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5830;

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
    r9 = v5872;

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
    rax = v5949;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180032a7c: mov rsi, rcx
    rsi = v6129;

    // 0x180032a89: mov r9, r8
    r9 = v6121;

    // 0x180032a8c: imul r9, rax
    r9 = t112;

    // 0x180032a90: mov r14, r9
    r14 = v6279;

    // 0x180032a93: shr r14, 0x20
    r14 = t113;

    // 0x180032a97: mov rcx, r9
    rcx = v6279;

    // 0x180032a9a: shr rcx, 0x3c
    rcx = t114;

    // 0x180032a9e: shr r14, cl
    r14 = t115;

    // 0x180032aa1: mov rdi, rdx
    rdi = v6131;

    // 0x180032aa4: xor r14, r9
    r14 = t116;

    // 0x180032aa7: imul r14, rax
    r14 = t117;

    // 0x180032aab: xor r14, r8
    r14 = t118;

    // 0x180032abc: imul rcx, r14
    rcx = t119;

    // 0x180032aca: xor rdx, rcx
    rdx = t120;

    // 0x180032acd: imul ecx, r14d, 0x3c
    rcx = t121;

    // 0x180032ad1: xor cl, 0xa5
    rcx = t122;

    // 0x180032adf: cmove ebp, r9d
    rbp = 0x0;

    // 0x180032aed: lea rdx, [rsp + 0x36]
    rdx = 0x7fff001fefc6;

    // 0x180032af5: mov rcx, qword ptr [rsi + 8]
    rcx = 0x0;

    // 0x180032b03: imul rax, r14
    rax = t123;

    // 0x180032b11: xor rbx, r8
    rbx = t124;

    // 0x180032b14: xor rbx, rax
    rbx = t125;

    // 0x180032b21: imul rax, r14
    rax = t126;

    // 0x180032b2f: xor r8, rax
    r8 = t127;

    // 0x180032b32: imul r15, r14
    r15 = t128;

    // 0x180032b3d: sub rax, r15
    rax = t129;

    // 0x180032b45: mov r8, rsi
    r8 = v6273;

    // 0x180032b48: mov r9, rbx
    r9 = v6408;

    // 0x180032b4b: call rax
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t130;
    *(uint8_t*)0x7fff001fee4e = t131;
    *(uint8_t*)0x7fff001fee4d = t132;
    *(uint8_t*)0x7fff001fee4c = t133;
    *(uint8_t*)0x7fff001fee4b = t134;
    *(uint8_t*)0x7fff001fee4a = t135;
    *(uint8_t*)0x7fff001fee49 = t136;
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
    *(uint8_t*)0x7fff001fee7f = t137;
    *(uint8_t*)0x7fff001fee7e = t138;
    *(uint8_t*)0x7fff001fee7d = t139;
    *(uint8_t*)0x7fff001fee7c = t140;
    *(uint8_t*)0x7fff001fee7b = t141;
    *(uint8_t*)0x7fff001fee7a = t142;
    *(uint8_t*)0x7fff001fee79 = t143;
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
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint8_t*)0x7fff001feebf = t151;
    *(uint8_t*)0x7fff001feebe = t152;
    *(uint8_t*)0x7fff001feebd = t153;
    *(uint8_t*)0x7fff001feebc = t154;
    *(uint8_t*)0x7fff001feebb = t155;
    *(uint8_t*)0x7fff001feeba = t156;
    *(uint8_t*)0x7fff001feeb9 = t157;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t158;
    *(uint8_t*)0x7fff001feec6 = t159;
    *(uint8_t*)0x7fff001feec5 = t160;
    *(uint8_t*)0x7fff001feec4 = t161;
    *(uint8_t*)0x7fff001feec3 = t162;
    *(uint8_t*)0x7fff001feec2 = t163;
    *(uint8_t*)0x7fff001feec1 = t164;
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
    *(uint8_t*)0x7fff001feee7 = t165;
    *(uint8_t*)0x7fff001feee6 = t166;
    *(uint8_t*)0x7fff001feee5 = t167;
    *(uint8_t*)0x7fff001feee4 = t168;
    *(uint8_t*)0x7fff001feee3 = t169;
    *(uint8_t*)0x7fff001feee2 = t170;
    *(uint8_t*)0x7fff001feee1 = t171;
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
    *(uint8_t*)0x7fff001feeff = t172;
    *(uint8_t*)0x7fff001feefe = t173;
    *(uint8_t*)0x7fff001feefd = t174;
    *(uint8_t*)0x7fff001feefc = t175;
    *(uint8_t*)0x7fff001feefb = t176;
    *(uint8_t*)0x7fff001feefa = t177;
    *(uint8_t*)0x7fff001feef9 = t178;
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
    *(uint8_t*)0x7fff001fef0f = t179;
    *(uint8_t*)0x7fff001fef0e = t180;
    *(uint8_t*)0x7fff001fef0d = t181;
    *(uint8_t*)0x7fff001fef0c = t182;
    *(uint8_t*)0x7fff001fef0b = t183;
    *(uint8_t*)0x7fff001fef0a = t184;
    *(uint8_t*)0x7fff001fef09 = t185;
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
    *(uint8_t*)0x7fff001fef37 = t186;
    *(uint8_t*)0x7fff001fef36 = t187;
    *(uint8_t*)0x7fff001fef35 = t188;
    *(uint8_t*)0x7fff001fef34 = t189;
    *(uint8_t*)0x7fff001fef33 = t190;
    *(uint8_t*)0x7fff001fef32 = t191;
    *(uint8_t*)0x7fff001fef31 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef7f = t200;
    *(uint8_t*)0x7fff001fef7e = t201;
    *(uint8_t*)0x7fff001fef7d = t202;
    *(uint8_t*)0x7fff001fef7c = t203;
    *(uint8_t*)0x7fff001fef7b = t204;
    *(uint8_t*)0x7fff001fef7a = t205;
    *(uint8_t*)0x7fff001fef79 = t206;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t207;
    *(uint8_t*)0x7fff001fefbe = t208;
    *(uint8_t*)0x7fff001fefbd = t209;
    *(uint8_t*)0x7fff001fefbc = t210;
    *(uint8_t*)0x7fff001fefbb = t211;
    *(uint8_t*)0x7fff001fefba = t212;
    *(uint8_t*)0x7fff001fefb9 = t213;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c5511: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801de7ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801de7ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801de7cc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1801de7de: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1801de7f3: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1810da3a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t207;
    *(uint8_t*)0x7fff001fee36 = t208;
    *(uint8_t*)0x7fff001fee35 = t209;
    *(uint8_t*)0x7fff001fee34 = t210;
    *(uint8_t*)0x7fff001fee33 = t211;
    *(uint8_t*)0x7fff001fee32 = t212;
    *(uint8_t*)0x7fff001fee31 = t213;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810da3af: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd5;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0x39;
    *(uint8_t*)0x7fff001fedbc = 0x4c;
    *(uint8_t*)0x7fff001fedbb = 0x3e;
    *(uint8_t*)0x7fff001fedba = 0xba;
    *(uint8_t*)0x7fff001fedb9 = 0x23;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1810da3bd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t214;
    *(uint8_t*)0x7fff001fed4e = t215;
    *(uint8_t*)0x7fff001fed4d = t216;
    *(uint8_t*)0x7fff001fed4c = t217;
    *(uint8_t*)0x7fff001fed4b = t218;
    *(uint8_t*)0x7fff001fed4a = t219;
    *(uint8_t*)0x7fff001fed49 = t220;
    *(uint64_t*)0x7fff001fed48 = v2846;

    // 0x1810da3c9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2859;

    // 0x1810da3d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t221;
    *(uint8_t*)0x7fff001fed46 = t222;
    *(uint8_t*)0x7fff001fed45 = t223;
    *(uint8_t*)0x7fff001fed44 = t224;
    *(uint8_t*)0x7fff001fed43 = t225;
    *(uint8_t*)0x7fff001fed42 = t226;
    *(uint8_t*)0x7fff001fed41 = t227;
    *(uint64_t*)0x7fff001fed40 = v2872;

    // 0x1810da3fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe223dad90892feda;

    // 0x1810da430: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t228;
    *(uint8_t*)0x7fff001fedce = t229;
    *(uint8_t*)0x7fff001fedcd = t230;
    *(uint8_t*)0x7fff001fedcc = t231;
    *(uint8_t*)0x7fff001fedcb = t232;
    *(uint8_t*)0x7fff001fedca = t233;
    *(uint8_t*)0x7fff001fedc9 = t234;
    *(uint64_t*)0x7fff001fedc8 = v2947;

    // 0x1810da446: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t235;
    *(uint8_t*)0x7fff001fed6e = t236;
    *(uint8_t*)0x7fff001fed6d = t237;
    *(uint8_t*)0x7fff001fed6c = t238;
    *(uint8_t*)0x7fff001fed6b = t239;
    *(uint8_t*)0x7fff001fed6a = t240;
    *(uint8_t*)0x7fff001fed69 = t241;
    *(uint64_t*)0x7fff001fed68 = v2980;

    // 0x1810da455: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t242;
    *(uint8_t*)0x7fff001fed56 = t243;
    *(uint8_t*)0x7fff001fed55 = t244;
    *(uint8_t*)0x7fff001fed54 = t245;
    *(uint8_t*)0x7fff001fed53 = t246;
    *(uint8_t*)0x7fff001fed52 = t247;
    *(uint8_t*)0x7fff001fed51 = t248;
    *(uint64_t*)0x7fff001fed50 = v2993;

    // 0x1810da464: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t249;
    *(uint8_t*)0x7fff001fee0e = t250;
    *(uint8_t*)0x7fff001fee0d = t251;
    *(uint8_t*)0x7fff001fee0c = t252;
    *(uint8_t*)0x7fff001fee0b = t253;
    *(uint8_t*)0x7fff001fee0a = t254;
    *(uint8_t*)0x7fff001fee09 = t255;
    *(uint64_t*)0x7fff001fee08 = v3006;

    // 0x1810da470: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3019;

    // 0x1810da47f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t256;
    *(uint8_t*)0x7fff001fed76 = t257;
    *(uint8_t*)0x7fff001fed75 = t258;
    *(uint8_t*)0x7fff001fed74 = t259;
    *(uint8_t*)0x7fff001fed73 = t260;
    *(uint8_t*)0x7fff001fed72 = t261;
    *(uint8_t*)0x7fff001fed71 = t262;
    *(uint64_t*)0x7fff001fed70 = v3032;

    // 0x1810da48e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t263;
    *(uint8_t*)0x7fff001fedc6 = t264;
    *(uint8_t*)0x7fff001fedc5 = t265;
    *(uint8_t*)0x7fff001fedc4 = t266;
    *(uint8_t*)0x7fff001fedc3 = t267;
    *(uint8_t*)0x7fff001fedc2 = t268;
    *(uint8_t*)0x7fff001fedc1 = t269;
    *(uint64_t*)0x7fff001fedc0 = v3045;

    // 0x1810da49a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3058;

    // 0x1810da4a6: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t270;
    *(uint8_t*)0x7fff001fed66 = t271;
    *(uint8_t*)0x7fff001fed65 = t272;
    *(uint8_t*)0x7fff001fed64 = t273;
    *(uint8_t*)0x7fff001fed63 = t274;
    *(uint8_t*)0x7fff001fed62 = t275;
    *(uint8_t*)0x7fff001fed61 = t276;
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x1810da4b5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3084;

    // 0x1810da4c1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0x38;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0x95;
    *(uint8_t*)0x7fff001fed7a = 0xbd;
    *(uint8_t*)0x7fff001fed79 = 0x24;
    *(uint64_t*)0x7fff001fed78 = v3097;

    // 0x1810da59c: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3207;

    // 0x1810da5e2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x1810da616: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1810da63b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa40f4d5a455b79a;

    // 0x1810da648: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3539;

    // 0x1810da655: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3563;

    // 0x1810da66d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3591;

    // 0x1810da67d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x42c5597be661326e;

    // 0x1810da683: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3623;

    // 0x1810da786: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3926;

    // 0x1810da7bf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4002;

    // 0x1810da88c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4249;

    // 0x1810da893: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4262;

    // 0x1810da8bb: and ebx, edi
    *(bytes<0>*)<sym> = t277;

    // 0x1810da8bd: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t278;
    *(uint8_t*)0x7fff001fee1e = t279;
    *(uint8_t*)0x7fff001fee1d = t280;
    *(uint8_t*)0x7fff001fee1c = t281;
    *(uint8_t*)0x7fff001fee1b = t282;
    *(uint8_t*)0x7fff001fee1a = t283;
    *(uint8_t*)0x7fff001fee19 = t284;
    *(uint64_t*)0x7fff001fee18 = v4321;

    // 0x1810da8f3: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4022;

    // 0x1810da8fd: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4298;

    // 0x1810da912: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t285;
    *(uint8_t*)0x7fff001fee06 = t286;
    *(uint8_t*)0x7fff001fee05 = t287;
    *(uint8_t*)0x7fff001fee04 = t288;
    *(uint8_t*)0x7fff001fee03 = t289;
    *(uint8_t*)0x7fff001fee02 = t290;
    *(uint8_t*)0x7fff001fee01 = t291;
    *(uint64_t*)0x7fff001fee00 = v4447;

    // 0x1810da920: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14a857d03374b42e;

    // 0x1810da95d: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001fed37 = t292;
    *(uint8_t*)0x7fff001fed36 = t293;
    *(uint8_t*)0x7fff001fed35 = t294;
    *(uint8_t*)0x7fff001fed34 = t295;
    *(uint8_t*)0x7fff001fed33 = t296;
    *(uint8_t*)0x7fff001fed32 = t297;
    *(uint8_t*)0x7fff001fed31 = t298;
    *(uint64_t*)0x7fff001fed30 = v4518;

    // 0x1810da9e7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4683;

    // 0x1810daa4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1d0289db9f3237d;

    // 0x1810daa95: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4857;

    // 0x1810daaaa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4878;

    // 0x1810daab2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4897;

    // 0x1810daabc: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4912;

    // 0x1810dab2a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t299;
    *(uint8_t*)0x7fff001fee2e = t300;
    *(uint8_t*)0x7fff001fee2d = t301;
    *(uint8_t*)0x7fff001fee2c = t302;
    *(uint8_t*)0x7fff001fee2b = t303;
    *(uint8_t*)0x7fff001fee2a = t304;
    *(uint8_t*)0x7fff001fee29 = t305;
    *(uint64_t*)0x7fff001fee28 = v5068;

    // 0x1810dab62: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x9;
    *(uint8_t*)0x7fff001fee16 = 0x1a;
    *(uint8_t*)0x7fff001fee15 = 0x75;
    *(uint8_t*)0x7fff001fee14 = 0xab;
    *(uint8_t*)0x7fff001fee13 = 0x95;
    *(uint8_t*)0x7fff001fee12 = 0xba;
    *(uint8_t*)0x7fff001fee11 = 0xf6;
    *(uint64_t*)0x7fff001fee10 = v5123;

    // 0x1810dab7e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xdc;
    *(uint8_t*)0x7fff001fedde = 0x4d;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0xda;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5160;

    // 0x1810dabc0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5225;

    // 0x1810dabe4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xaf;
    *(uint8_t*)0x7fff001fedee = 0x23;
    *(uint8_t*)0x7fff001feded = 0x4c;
    *(uint8_t*)0x7fff001fedec = 0xd7;
    *(uint8_t*)0x7fff001fedeb = 0x92;
    *(uint8_t*)0x7fff001fedea = 0x10;
    *(uint8_t*)0x7fff001fede9 = 0xb0;
    *(uint64_t*)0x7fff001fede8 = v5266;

    // 0x1810dac00: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v5301;

    // 0x1810dac0e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t313;
    *(uint8_t*)0x7fff001fee06 = t314;
    *(uint8_t*)0x7fff001fee05 = t315;
    *(uint8_t*)0x7fff001fee04 = t316;
    *(uint8_t*)0x7fff001fee03 = t317;
    *(uint8_t*)0x7fff001fee02 = t318;
    *(uint8_t*)0x7fff001fee01 = t319;
    *(uint64_t*)0x7fff001fee00 = v5332;

    // 0x1810dac29: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t320;
    *(uint8_t*)0x7fff001fee1e = t321;
    *(uint8_t*)0x7fff001fee1d = t322;
    *(uint8_t*)0x7fff001fee1c = t323;
    *(uint8_t*)0x7fff001fee1b = t324;
    *(uint8_t*)0x7fff001fee1a = t325;
    *(uint8_t*)0x7fff001fee19 = t326;
    *(uint64_t*)0x7fff001fee18 = v5372;

    // 0x1810dac44: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5412;

    // 0x1810dacc3: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x1810dace5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t327;
    *(uint8_t*)0x7fff001fedce = t328;
    *(uint8_t*)0x7fff001fedcd = t329;
    *(uint8_t*)0x7fff001fedcc = t330;
    *(uint8_t*)0x7fff001fedcb = t331;
    *(uint8_t*)0x7fff001fedca = t332;
    *(uint8_t*)0x7fff001fedc9 = t333;
    *(uint64_t*)0x7fff001fedc8 = v5605;

    // 0x1810dad15: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t334;
    *(uint8_t*)0x7fff001fee46 = t335;
    *(uint8_t*)0x7fff001fee45 = t336;
    *(uint8_t*)0x7fff001fee44 = t337;
    *(uint8_t*)0x7fff001fee43 = t338;
    *(uint8_t*)0x7fff001fee42 = t339;
    *(uint8_t*)0x7fff001fee41 = t340;
    *(uint64_t*)0x7fff001fee40 = v5673;

    // 0x1810dad19: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t341;
    *(uint8_t*)0x7fff001fee7e = t342;
    *(uint8_t*)0x7fff001fee7d = t343;
    *(uint8_t*)0x7fff001fee7c = t344;
    *(uint8_t*)0x7fff001fee7b = t345;
    *(uint8_t*)0x7fff001fee7a = t346;
    *(uint8_t*)0x7fff001fee79 = t347;
    *(uint64_t*)0x7fff001fee78 = v5663;

    // 0x1810dad43: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t348;
    *(uint8_t*)0x7fff001feebe = t349;
    *(uint8_t*)0x7fff001feebd = t350;
    *(uint8_t*)0x7fff001feebc = t351;
    *(uint8_t*)0x7fff001feebb = t352;
    *(uint8_t*)0x7fff001feeba = t353;
    *(uint8_t*)0x7fff001feeb9 = t354;
    *(uint64_t*)0x7fff001feeb8 = v5741;

    // 0x1810dad70: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t355;
    *(uint8_t*)0x7fff001feec6 = t356;
    *(uint8_t*)0x7fff001feec5 = t357;
    *(uint8_t*)0x7fff001feec4 = t358;
    *(uint8_t*)0x7fff001feec3 = t359;
    *(uint8_t*)0x7fff001feec2 = t360;
    *(uint8_t*)0x7fff001feec1 = t361;
    *(uint64_t*)0x7fff001feec0 = v5830;

    // 0x1810dad93: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
    *(uint64_t*)0x7fff001fef08 = v5872;

    // 0x1810dadcc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5949;

    // 0x1810dadf1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t369;
    *(uint8_t*)0x7fff001fefde = t370;
    *(uint8_t*)0x7fff001fefdd = t371;
    *(uint8_t*)0x7fff001fefdc = t372;
    *(uint8_t*)0x7fff001fefdb = t373;
    *(uint8_t*)0x7fff001fefda = t374;
    *(uint8_t*)0x7fff001fefd9 = t375;
    *(uint64_t*)0x7fff001fefd8 = v6002;

    // 0x1803e7ddf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7de4;

    // 0x1803e7dec: call 0x180032a70
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x1803e7df1;

    // 0x180032a70: push r15
    *(uint8_t*)0x7fff001feff7 = t376;
    *(uint8_t*)0x7fff001feff6 = t377;
    *(uint8_t*)0x7fff001feff5 = t378;
    *(uint8_t*)0x7fff001feff4 = t379;
    *(uint8_t*)0x7fff001feff3 = t380;
    *(uint8_t*)0x7fff001feff2 = t381;
    *(uint8_t*)0x7fff001feff1 = t382;
    *(uint64_t*)0x7fff001feff0 = v6137;

    // 0x180032a72: push r14
    *(uint8_t*)0x7fff001fefef = t383;
    *(uint8_t*)0x7fff001fefee = t384;
    *(uint8_t*)0x7fff001fefed = t385;
    *(uint8_t*)0x7fff001fefec = t386;
    *(uint8_t*)0x7fff001fefeb = t387;
    *(uint8_t*)0x7fff001fefea = t388;
    *(uint8_t*)0x7fff001fefe9 = t389;
    *(uint64_t*)0x7fff001fefe8 = v6141;

    // 0x180032a74: push rsi
    *(uint8_t*)0x7fff001fefe7 = t390;
    *(uint8_t*)0x7fff001fefe6 = t391;
    *(uint8_t*)0x7fff001fefe5 = t392;
    *(uint8_t*)0x7fff001fefe4 = t393;
    *(uint8_t*)0x7fff001fefe3 = t394;
    *(uint8_t*)0x7fff001fefe2 = t395;
    *(uint8_t*)0x7fff001fefe1 = t396;
    *(uint64_t*)0x7fff001fefe0 = v6157;

    // 0x180032a75: push rdi
    *(uint8_t*)0x7fff001fefdf = t397;
    *(uint8_t*)0x7fff001fefde = t398;
    *(uint8_t*)0x7fff001fefdd = t399;
    *(uint8_t*)0x7fff001fefdc = t400;
    *(uint8_t*)0x7fff001fefdb = t401;
    *(uint8_t*)0x7fff001fefda = t402;
    *(uint8_t*)0x7fff001fefd9 = t403;
    *(uint64_t*)0x7fff001fefd8 = v6115;

    // 0x180032a76: push rbp
    *(uint8_t*)0x7fff001fefd7 = t404;
    *(uint8_t*)0x7fff001fefd6 = t405;
    *(uint8_t*)0x7fff001fefd5 = t406;
    *(uint8_t*)0x7fff001fefd4 = t407;
    *(uint8_t*)0x7fff001fefd3 = t408;
    *(uint8_t*)0x7fff001fefd2 = t409;
    *(uint8_t*)0x7fff001fefd1 = t410;
    *(uint64_t*)0x7fff001fefd0 = v6171;

    // 0x180032a77: push rbx
    *(uint8_t*)0x7fff001fefcf = t411;
    *(uint8_t*)0x7fff001fefce = t412;
    *(uint8_t*)0x7fff001fefcd = t413;
    *(uint8_t*)0x7fff001fefcc = t414;
    *(uint8_t*)0x7fff001fefcb = t415;
    *(uint8_t*)0x7fff001fefca = t416;
    *(uint8_t*)0x7fff001fefc9 = t417;
    *(uint64_t*)0x7fff001fefc8 = v6149;

    // 0x180032acd: imul ecx, r14d, 0x3c
    *(bytes<0>*)<sym> = t418;

    // 0x180032adc: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032af2: mov word ptr [rdx], bp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint16_t*)0x7fff001fefc6 = 0x0;

    // 0x180032b40: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v6423;

    // 0x180032b4b: call rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x3;
    *(uint8_t*)0x7fff001fef89 = 0x2b;
    *(uint64_t*)0x7fff001fef88 = 0x180032b4d;

    // 0x910e2cf873b0d1ae: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t426;
    *(uint8_t*)0x910e2cf873b0d1ae = t426;

    // 0x910e2cf873b0d1b0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t427;
    *(uint8_t*)0x910e2cf873b0d1ae = t427;

    // 0x910e2cf873b0d1b2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t428;
    *(uint8_t*)0x910e2cf873b0d1ae = t428;

    // 0x910e2cf873b0d1b4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t429;
    *(uint8_t*)0x910e2cf873b0d1ae = t429;

    // 0x910e2cf873b0d1b6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t430;
    *(uint8_t*)0x910e2cf873b0d1ae = t430;

    // 0x910e2cf873b0d1b8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t431;
    *(uint8_t*)0x910e2cf873b0d1ae = t431;

    // 0x910e2cf873b0d1ba: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t432;
    *(uint8_t*)0x910e2cf873b0d1ae = t432;

    // 0x910e2cf873b0d1bc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t433;
    *(uint8_t*)0x910e2cf873b0d1ae = t433;

    // 0x910e2cf873b0d1be: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t434;
    *(uint8_t*)0x910e2cf873b0d1ae = t434;

    // 0x910e2cf873b0d1c0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t435;
    *(uint8_t*)0x910e2cf873b0d1ae = t435;

    // 0x910e2cf873b0d1c2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t436;
    *(uint8_t*)0x910e2cf873b0d1ae = t436;

    // 0x910e2cf873b0d1c4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t437;
    *(uint8_t*)0x910e2cf873b0d1ae = t437;

    // 0x910e2cf873b0d1c6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t438;
    *(uint8_t*)0x910e2cf873b0d1ae = t438;

    // 0x910e2cf873b0d1c8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t439;
    *(uint8_t*)0x910e2cf873b0d1ae = t439;

    // 0x910e2cf873b0d1ca: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t440;
    *(uint8_t*)0x910e2cf873b0d1ae = t440;

    // 0x910e2cf873b0d1cc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t441;
    *(uint8_t*)0x910e2cf873b0d1ae = t441;

    // 0x910e2cf873b0d1ce: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t442;
    *(uint8_t*)0x910e2cf873b0d1ae = t442;

    // 0x910e2cf873b0d1d0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t443;
    *(uint8_t*)0x910e2cf873b0d1ae = t443;

    // 0x910e2cf873b0d1d2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t444;
    *(uint8_t*)0x910e2cf873b0d1ae = t444;

    // 0x910e2cf873b0d1d4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t445;
    *(uint8_t*)0x910e2cf873b0d1ae = t445;

    // 0x910e2cf873b0d1d6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t446;
    *(uint8_t*)0x910e2cf873b0d1ae = t446;

    // 0x910e2cf873b0d1d8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t447;
    *(uint8_t*)0x910e2cf873b0d1ae = t447;

    // 0x910e2cf873b0d1da: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t448;
    *(uint8_t*)0x910e2cf873b0d1ae = t448;

    // 0x910e2cf873b0d1dc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t449;
    *(uint8_t*)0x910e2cf873b0d1ae = t449;

    // 0x910e2cf873b0d1de: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t450;
    *(uint8_t*)0x910e2cf873b0d1ae = t450;

    // 0x910e2cf873b0d1e0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t451;
    *(uint8_t*)0x910e2cf873b0d1ae = t451;

    // 0x910e2cf873b0d1e2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t452;
    *(uint8_t*)0x910e2cf873b0d1ae = t452;

    // 0x910e2cf873b0d1e4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t453;
    *(uint8_t*)0x910e2cf873b0d1ae = t453;

    // 0x910e2cf873b0d1e6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t454;
    *(uint8_t*)0x910e2cf873b0d1ae = t454;

    // 0x910e2cf873b0d1e8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t455;
    *(uint8_t*)0x910e2cf873b0d1ae = t455;

    // 0x910e2cf873b0d1ea: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t456;
    *(uint8_t*)0x910e2cf873b0d1ae = t456;

    // 0x910e2cf873b0d1ec: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t457;
    *(uint8_t*)0x910e2cf873b0d1ae = t457;

    // 0x910e2cf873b0d1ee: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t458;
    *(uint8_t*)0x910e2cf873b0d1ae = t458;

    // 0x910e2cf873b0d1f0: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t459;
    *(uint8_t*)0x910e2cf873b0d1ae = t459;

    // 0x910e2cf873b0d1f2: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t460;
    *(uint8_t*)0x910e2cf873b0d1ae = t460;

    // 0x910e2cf873b0d1f4: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t461;
    *(uint8_t*)0x910e2cf873b0d1ae = t461;

    // 0x910e2cf873b0d1f6: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t462;
    *(uint8_t*)0x910e2cf873b0d1ae = t462;

    // 0x910e2cf873b0d1f8: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t463;
    *(uint8_t*)0x910e2cf873b0d1ae = t463;

    // 0x910e2cf873b0d1fa: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t464;
    *(uint8_t*)0x910e2cf873b0d1ae = t464;

    // 0x910e2cf873b0d1fc: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t465;
    *(uint8_t*)0x910e2cf873b0d1ae = t465;

    // 0x910e2cf873b0d1fe: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t466;
    *(uint8_t*)0x910e2cf873b0d1ae = t466;

    // 0x910e2cf873b0d200: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t467;
    *(uint8_t*)0x910e2cf873b0d1ae = t467;

    // 0x910e2cf873b0d202: add byte ptr [rax], al
    *(uint8_t*)0x910e2cf873b0d1ae = t468;
    *(uint8_t*)0x910e2cf873b0d1ae = t468;
```
