# Devirtualized pseudocode — chain driver_140409087

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409087` |
| seed | `0x2b0ffdacb5fc5a8d` |
| insns_emulated | `3816` |
| expected_insns | `1133` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7fe14aee19c394e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1115 |
| raw mem_writes | 6460 |
| stmts after lifting | 2521 |
| constant-only writes before fold | 1280 |
| constant-only writes after fold  | 1280 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 755 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x7fe14aee19c380d5
   rcx = 0x0
   rdx = 0x0
   r12 = 0xa7854318dad002c
   r13 = 0xc61da661aeb0b868
   rsp = 0x7fff001fef78
   rip = 0x7fe14aee19c394e9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3189)
    t2 = zext<?>(v3192)
    t3 = (v3202 - v3094)
    t4 = (v3214 + v3204)
    t5 = (v3222 * v3193)
    t6 = (v3258 - v3094)
    t7 = (v3277 - v3224)
    t8 = (v3169 + v3094)
    t9 = (v3293 + v3224)
   t10 = (v3473 * v3193)
   t11 = (v3464 + v3481)
   t12 = (v3498 - v3481)
   t13 = (v3950 * v3939)
   t14 = (v3658 + v3958)
   t15 = (v3964 - v3958)
   t16 = (v3204 - v4009)
   t17 = (v4024 + v4016)
   t18 = (v4034 - v4036)
   t19 = (v4038 + v4009)
   t20 = (v4054 + v4046)
   t21 = (v4026 * v3939)
   t22 = (v4056 + v4064)
   t23 = (v2945 - v4036)
   t24 = (v4078 + v4036)
   t25 = (v4082 - v4078)
   t26 = (v4139 * v3939)
   t27 = (v4170 + v4147)
   t28 = (v4190 - v4186)
   t29 = (v4206 + v4198)
   t30 = (v4216 + v4186)
   t31 = (v4297 ^ v4293)
   t32 = (v4299 * v4293)
   t33 = (v4310 >> 0x3c)
   t34 = (v4319 >> 0x20)
   t35 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t36 = (v4328 ^ v4306)
   t37 = (v4345 * v4293)
   t38 = (v4358 ^ v4356)
   t39 = (v4360 * v4356)
   t40 = (v4371 >> 0x3c)
   t41 = (v4380 >> 0x20)
   t42 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t43 = (v4389 ^ v4367)
   t44 = (v4407 ^ v4405)
   t45 = (v4409 * v4405)
   t46 = (v4420 >> 0x3c)
   t47 = (v4429 >> 0x20)
   t48 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t49 = (v4403 * v4356)
   t50 = (v4438 ^ v4416)
   t51 = (v4449 * v4405)
   t52 = (v4456 ^ v4352)
   t53 = (v4469 ^ v4467)
   t54 = (v4471 * v4467)
   t55 = (v4482 >> 0x3c)
   t56 = (v4491 >> 0x20)
   t57 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t58 = (v4507 ^ v4460)
   t59 = (v4500 ^ v4478)
   t60 = (v4516 * v4467)
   t61 = (v4523 ^ v4352)
   t62 = (v4534 ^ v4527)
   t63 = (v4445 ^ v4352)
   t64 = (v4584 + v4566)
   t65 = (v4536 | v4509)
   t66 = concat(0x0, ((v4606 == 1) ? 0x1 : 0x0))
   t67 = (v4612 ^ v4610)
   t68 = (v4614 * v4610)
   t69 = (v4625 >> 0x3c)
   t70 = (v4634 >> 0x20)
   t71 = (v4636 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t72 = (v4643 ^ v4621)
   t73 = (v4650 * v4610)
   t74 = (v4657 ^ v4352)
   t75 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4682)
   t77 = (v4586 * v4690)
   t78 = (v4798 - v4772)
   t79 = (v4808 + v4772)
   t80 = (v4820 - v4812)
   t81 = (v4830 + v4822)
   t82 = concat(0x0, (0x1 & v3493))
   t83 = zext<?>(v4880)
   t84 = (v4894 - v4862)
   t85 = (v4896 * v4881)
   t86 = (v4908 - v4862)
   t87 = (v4910 - v4904)
   t88 = (v5322 - v4862)
   t89 = (v5324 - v4904)
   t90 = (v5348 + v5340)
   t91 = (v5722 - v4862)
   t92 = (v5724 - v4904)
   t93 = (v5756 + v5748)
   t94 = (v4862 + v2818)
   t95 = (v5766 + v4904)
   t96 = (v5798 + v5790)
   t97 = (v5874 + v5876)
   t98 = (v5878 + v5867)
   t99 = (v5896 + v5876)
  t100 = (v5911 * v5913)
  t101 = (v5913 - v5903)
  t102 = (v5919 + v5927)
  t103 = (v5939 * v5929)
  t104 = (v5927 - v5903)
  t105 = (v5945 - v5941)
  t106 = (v5857 & v5886)
  t107 = (v5961 + v5953)
  t108 = (v5915 + v5953)
  t109 = (v5941 + v5986)
  t110 = (v5976 - v5986)
  t111 = (v5929 - v5990)
  t112 = (v5990 + v5903)
  t113 = (v6030 * v6054)
  t114 = (v6038 - v6056)
  t115 = (v6046 + v6056)
  t116 = (v6076 + v6068)
  t117 = (v6155 * v6157)
  t118 = (v6147 + v6157)
  t119 = (v5886 >> 0x29)
  t120 = (v6182 + v6147)
  t121 = (v6159 + v6147)
  t122 = (v6205 * v5937)
  t123 = (v6189 - v6207)
  t124 = (v6197 - v6207)
  t125 = (v6207 + v6219)
  t126 = (v6223 - v6219)
  t127 = (v6163 - v6231)
  t128 = (v6138 + v6231)
  t129 = (v6269 * v6054)
  t130 = (v6277 - v6295)
  t131 = (v6285 + v6295)
  t132 = (v6315 + v6307)
  t133 = (v6573 * v6566)
  t134 = (v6581 + v6550)
  t135 = (v6674 * v6619)
  t136 = concat(extract<63:8>(v6722), (extract<7:0>(v3192) ^ 0x1))
  t137 = zext<?>(v6732)
  t138 = (v6760 * v6742)
  t139 = (v6766 + v6762)
  t140 = (v6768 * v2932)
  t141 = (v6800 - v6793)
  t142 = (v6802 + v6810)
  t143 = (v6820 * v4683)
  t144 = (v6793 + v6822)
  t145 = (v7182 - v7174)
  t146 = (v7167 + v7184)
  t147 = (v7192 + v7158)
  t148 = (v6822 + v7208)
  t149 = (v6812 - v7212)
  t150 = (v7228 * v3068)
  t151 = (v7230 + v7184)
  t152 = (v7250 - v7208)
  t153 = (v7258 * v7266)
  t154 = (v7272 - v7268)
  t155 = (v7208 + v7174)
  t156 = (v7300 + v7268)
  t157 = (v7316 + v7308)
  t158 = (v7345 - v7338)
  t159 = (v7355 + v7347)
  t160 = (v7357 * v7396)
  t161 = (v7388 + v7403)
  t162 = (v7415 * v7417)
  t163 = (v7423 + v7419)
  t164 = (v7425 * v3094)
  t165 = (v7441 * v7396)
  t166 = (v7481 - v7474)
  t167 = (v7491 + v7483)
  t168 = (v7493 * v7417)
  t169 = (v7532 - v7525)
  t170 = (v7534 + v7542)
  t171 = (v7552 * v4683)
  t172 = concat(extract<63:8>(v7762), 0x0)
  t173 = concat(extract<63:8>(v7716), 0x1)
  t174 = (v7525 + v7556)
  t175 = (v7821 - v7828)
  t176 = (v7836 + v7844)
  t177 = (v7846 + v7863)
  t178 = (v7554 - v7556)
  t179 = (v7878 - v7888)
  t180 = (v7903 * v7896)
  t181 = (v7888 + v7828)
  t182 = (v7923 + v7915)
  t183 = (v7925 + v7911)
  t184 = (v7954 + v7952)
  t185 = (v7964 - v7956)
  t186 = (v7978 - v7956)
  t187 = (v8004 - v7988)
  t188 = (v8006 * v8014)
  t189 = (v7988 + v8016)
  t190 = (v7996 - v8016)
  t191 = (v8036 - v8020)
  t192 = (v8062 + v8060)
  t193 = (v8080 + v8072)
  t194 = (v8115 * v8014)
  t195 = (v8123 + v8117)
  t196 = (v8131 + v5304)
  t197 = (v8117 + v3148)
  t198 = (v8167 + v8159)
  t199 = (v8177 * v8014)
  t200 = (v8191 + v8183)
  t201 = (v8224 * v8014)
  t202 = (v8226 + v7952)
  t203 = (v8232 + v8230)
  t204 = (v8248 + v8240)
  t205 = (v8250 + v5704)
  t206 = (v8266 * v8014)
  t207 = (v8272 + v8268)
  t208 = (v8309 * v8014)
  t209 = (v8329 + v8337)
  t210 = (v8360 * v8362)
  t211 = (v8368 * v8362)
  t212 = (v8374 + v8370)
  t213 = (v8370 - v8384)
  t214 = (v8396 + v8388)
  t215 = (v8418 + v8410)
  t216 = (v8420 * v8014)
  t217 = (v8410 - v8428)
  t218 = (v8440 + v8432)
  t219 = (v8462 + v8454)
  t220 = (v8484 + v8476)
  t221 = (v8364 + v8230)
  t222 = (v8498 + v8384)
  t223 = (v8514 + v8428)
  t224 = (v8546 + v7651)
  t225 = (v8562 + v8554)
  t226 = (v8784 * v8782)
  t227 = (v8790 >> 0x20)
  t228 = (v8799 >> 0x3c)
  t229 = (v8792 >> (zext<64>(extract<7:0>(v8801)) & 0x3f))
  t230 = (v8786 ^ v8808)
  t231 = (v8834 * v8782)
  t232 = (v8841 ^ v8628)
  t233 = (v8604 << 0x29)
  t234 = (v8780 | v8852)
  t235 = (v8870 * v8845)
  t236 = -(v8874)
  t237 = (v8866 * v8845)
  t238 = -(v8890)
  t239 = (v8906 * v8845)
  t240 = (v8912 ^ v8628)
  t241 = (v8925 ^ v8908)
  t242 = (v8868 * v8845)
  t243 = (v8959 - v8955)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2831)
  t329 = extract<55:48>(v2831)
  t330 = extract<47:40>(v2831)
  t331 = extract<39:32>(v2831)
  t332 = extract<31:24>(v2831)
  t333 = extract<23:16>(v2831)
  t334 = extract<15:8>(v2831)
  t335 = extract<63:56>(v2844)
  t336 = extract<55:48>(v2844)
  t337 = extract<47:40>(v2844)
  t338 = extract<39:32>(v2844)
  t339 = extract<31:24>(v2844)
  t340 = extract<23:16>(v2844)
  t341 = extract<15:8>(v2844)
  t342 = extract<63:56>(v3029)
  t343 = extract<55:48>(v3029)
  t344 = extract<47:40>(v3029)
  t345 = extract<39:32>(v3029)
  t346 = extract<31:24>(v3029)
  t347 = extract<23:16>(v3029)
  t348 = extract<15:8>(v3029)
  t349 = extract<63:56>(v3042)
  t350 = extract<55:48>(v3042)
  t351 = extract<47:40>(v3042)
  t352 = extract<39:32>(v3042)
  t353 = extract<31:24>(v3042)
  t354 = extract<23:16>(v3042)
  t355 = extract<15:8>(v3042)
  t356 = extract<63:56>(v3068)
  t357 = extract<55:48>(v3068)
  t358 = extract<47:40>(v3068)
  t359 = extract<39:32>(v3068)
  t360 = extract<31:24>(v3068)
  t361 = extract<23:16>(v3068)
  t362 = extract<15:8>(v3068)
  t363 = extract<63:56>(v3081)
  t364 = extract<55:48>(v3081)
  t365 = extract<47:40>(v3081)
  t366 = extract<39:32>(v3081)
  t367 = extract<31:24>(v3081)
  t368 = extract<23:16>(v3081)
  t369 = extract<15:8>(v3081)
  t370 = extract<63:56>(v3096)
  t371 = extract<55:48>(v3096)
  t372 = extract<47:40>(v3096)
  t373 = extract<39:32>(v3096)
  t374 = extract<31:24>(v3096)
  t375 = extract<23:16>(v3096)
  t376 = extract<15:8>(v3096)
  t377 = extract<63:56>(v3109)
  t378 = extract<55:48>(v3109)
  t379 = extract<47:40>(v3109)
  t380 = extract<39:32>(v3109)
  t381 = extract<31:24>(v3109)
  t382 = extract<23:16>(v3109)
  t383 = extract<15:8>(v3109)
  t384 = extract<63:56>(v3122)
  t385 = extract<55:48>(v3122)
  t386 = extract<47:40>(v3122)
  t387 = extract<39:32>(v3122)
  t388 = extract<31:24>(v3122)
  t389 = extract<23:16>(v3122)
  t390 = extract<15:8>(v3122)
  t391 = extract<31:0>(v3109)
  t392 = (v3189 >> 0x1f)
  t393 = extract<63:56>(v3094)
  t394 = extract<55:48>(v3094)
  t395 = extract<47:40>(v3094)
  t396 = extract<39:32>(v3094)
  t397 = extract<31:24>(v3094)
  t398 = extract<23:16>(v3094)
  t399 = extract<15:8>(v3094)
  t400 = extract<63:56>(v3193)
  t401 = extract<55:48>(v3193)
  t402 = extract<47:40>(v3193)
  t403 = extract<39:32>(v3193)
  t404 = extract<31:24>(v3192)
  t405 = extract<23:16>(v3192)
  t406 = extract<15:8>(v3192)
  t407 = extract<63:56>(v4236)
  t408 = extract<55:48>(v4236)
  t409 = extract<47:40>(v4236)
  t410 = extract<39:32>(v4236)
  t411 = extract<31:24>(v4236)
  t412 = extract<23:16>(v4236)
  t413 = extract<15:8>(v4236)
  t414 = extract<63:56>(v4566)
  t415 = extract<55:48>(v4566)
  t416 = extract<47:40>(v4566)
  t417 = extract<39:32>(v4566)
  t418 = extract<31:24>(v4566)
  t419 = extract<23:16>(v4566)
  t420 = extract<15:8>(v4566)
  t421 = (v4661 - v4668)
  t422 = (extract<31:0>(v4680) & extract<31:0>(v4608))
  t423 = extract<63:56>(v4683)
  t424 = extract<55:48>(v4683)
  t425 = extract<47:40>(v4683)
  t426 = extract<39:32>(v4683)
  t427 = extract<31:24>(v4682)
  t428 = extract<23:16>(v4682)
  t429 = extract<15:8>(v4682)
  t430 = (0x1 & v3493)
  t431 = zext<?>(v4879)
  t432 = extract<63:56>(v4881)
  t433 = extract<55:48>(v4881)
  t434 = extract<47:40>(v4881)
  t435 = extract<39:32>(v4881)
  t436 = extract<31:24>(v4880)
  t437 = extract<23:16>(v4880)
  t438 = extract<15:8>(v4880)
  t439 = extract<63:56>(v5825)
  t440 = extract<55:48>(v5825)
  t441 = extract<47:40>(v5825)
  t442 = extract<39:32>(v5825)
  t443 = extract<31:24>(v5825)
  t444 = extract<23:16>(v5825)
  t445 = extract<15:8>(v5825)
  t446 = extract<63:56>(v6117)
  t447 = extract<55:48>(v6117)
  t448 = extract<47:40>(v6117)
  t449 = extract<39:32>(v6117)
  t450 = extract<31:24>(v6117)
  t451 = extract<23:16>(v6117)
  t452 = extract<15:8>(v6117)
  t453 = extract<63:56>(v6340)
  t454 = extract<55:48>(v6340)
  t455 = extract<47:40>(v6340)
  t456 = extract<39:32>(v6340)
  t457 = extract<31:24>(v6340)
  t458 = extract<23:16>(v6340)
  t459 = extract<15:8>(v6340)
  t460 = extract<63:56>(v6566)
  t461 = extract<55:48>(v6566)
  t462 = extract<47:40>(v6566)
  t463 = extract<39:32>(v6566)
  t464 = extract<63:56>(v6596)
  t465 = extract<55:48>(v6596)
  t466 = extract<47:40>(v6596)
  t467 = extract<39:32>(v6596)
  t468 = extract<31:24>(v6596)
  t469 = extract<23:16>(v6596)
  t470 = extract<15:8>(v6596)
  t471 = extract<63:56>(v6685)
  t472 = extract<55:48>(v6685)
  t473 = extract<47:40>(v6685)
  t474 = extract<39:32>(v6685)
  t475 = extract<31:24>(v6685)
  t476 = extract<23:16>(v6685)
  t477 = extract<15:8>(v6685)
  t478 = (extract<7:0>(v3192) ^ 0x1)
  t479 = zext<?>(v6731)
  t480 = extract<63:56>(v6742)
  t481 = extract<55:48>(v6742)
  t482 = extract<47:40>(v6742)
  t483 = extract<39:32>(v6742)
  t484 = extract<31:24>(v6732)
  t485 = extract<23:16>(v6732)
  t486 = extract<15:8>(v6732)
  t487 = extract<63:56>(v6776)
  t488 = extract<55:48>(v6776)
  t489 = extract<47:40>(v6776)
  t490 = extract<39:32>(v6776)
  t491 = extract<31:24>(v6776)
  t492 = extract<23:16>(v6776)
  t493 = extract<15:8>(v6776)
  t494 = extract<63:56>(v7453)
  t495 = extract<55:48>(v7453)
  t496 = extract<47:40>(v7453)
  t497 = extract<39:32>(v7453)
  t498 = extract<31:24>(v7453)
  t499 = extract<23:16>(v7453)
  t500 = extract<15:8>(v7453)
  t501 = extract<63:56>(v7651)
  t502 = extract<55:48>(v7651)
  t503 = extract<47:40>(v7651)
  t504 = extract<39:32>(v7651)
  t505 = extract<31:24>(v7651)
  t506 = extract<23:16>(v7651)
  t507 = extract<15:8>(v7651)
  t508 = extract<63:56>(v7664)
  t509 = extract<55:48>(v7664)
  t510 = extract<47:40>(v7664)
  t511 = extract<39:32>(v7664)
  t512 = extract<31:24>(v7664)
  t513 = extract<23:16>(v7664)
  t514 = extract<15:8>(v7664)
  t515 = extract<63:56>(v7677)
  t516 = extract<55:48>(v7677)
  t517 = extract<47:40>(v7677)
  t518 = extract<39:32>(v7677)
  t519 = extract<31:24>(v7677)
  t520 = extract<23:16>(v7677)
  t521 = extract<15:8>(v7677)
  t522 = extract<63:56>(v7690)
  t523 = extract<55:48>(v7690)
  t524 = extract<47:40>(v7690)
  t525 = extract<39:32>(v7690)
  t526 = extract<31:24>(v7690)
  t527 = extract<23:16>(v7690)
  t528 = extract<15:8>(v7690)
  t529 = extract<63:56>(v7703)
  t530 = extract<55:48>(v7703)
  t531 = extract<47:40>(v7703)
  t532 = extract<39:32>(v7703)
  t533 = extract<31:24>(v7703)
  t534 = extract<23:16>(v7703)
  t535 = extract<15:8>(v7703)
  t536 = extract<63:56>(v7716)
  t537 = extract<55:48>(v7716)
  t538 = extract<47:40>(v7716)
  t539 = extract<39:32>(v7716)
  t540 = extract<31:24>(v7716)
  t541 = extract<23:16>(v7716)
  t542 = extract<15:8>(v7716)
  t543 = extract<63:56>(v7326)
  t544 = extract<55:48>(v7326)
  t545 = extract<47:40>(v7326)
  t546 = extract<39:32>(v7326)
  t547 = extract<31:24>(v7326)
  t548 = extract<23:16>(v7326)
  t549 = extract<15:8>(v7326)
  t550 = extract<63:56>(v7407)
  t551 = extract<55:48>(v7407)
  t552 = extract<47:40>(v7407)
  t553 = extract<39:32>(v7407)
  t554 = extract<31:24>(v7407)
  t555 = extract<23:16>(v7407)
  t556 = extract<15:8>(v7407)
  t557 = extract<63:56>(v7433)
  t558 = extract<55:48>(v7433)
  t559 = extract<47:40>(v7433)
  t560 = extract<39:32>(v7433)
  t561 = extract<31:24>(v7433)
  t562 = extract<23:16>(v7433)
  t563 = extract<15:8>(v7433)
  t564 = extract<63:56>(v7762)
  t565 = extract<55:48>(v7762)
  t566 = extract<47:40>(v7762)
  t567 = extract<39:32>(v7762)
  t568 = extract<31:24>(v7762)
  t569 = extract<23:16>(v7762)
  t570 = extract<15:8>(v7762)
  t571 = extract<63:56>(v7515)
  t572 = extract<55:48>(v7515)
  t573 = extract<47:40>(v7515)
  t574 = extract<39:32>(v7515)
  t575 = extract<31:24>(v7515)
  t576 = extract<23:16>(v7515)
  t577 = extract<15:8>(v7515)
  t578 = extract<63:56>(v7933)
  t579 = extract<55:48>(v7933)
  t580 = extract<47:40>(v7933)
  t581 = extract<39:32>(v7933)
  t582 = extract<31:24>(v7933)
  t583 = extract<23:16>(v7933)
  t584 = extract<15:8>(v7933)
  t585 = extract<63:56>(v8096)
  t586 = extract<55:48>(v8096)
  t587 = extract<47:40>(v8096)
  t588 = extract<39:32>(v8096)
  t589 = extract<31:24>(v8096)
  t590 = extract<23:16>(v8096)
  t591 = extract<15:8>(v8096)
  t592 = extract<63:56>(v8205)
  t593 = extract<55:48>(v8205)
  t594 = extract<47:40>(v8205)
  t595 = extract<39:32>(v8205)
  t596 = extract<31:24>(v8205)
  t597 = extract<23:16>(v8205)
  t598 = extract<15:8>(v8205)
  t599 = extract<63:56>(v8286)
  t600 = extract<55:48>(v8286)
  t601 = extract<47:40>(v8286)
  t602 = extract<39:32>(v8286)
  t603 = extract<31:24>(v8286)
  t604 = extract<23:16>(v8286)
  t605 = extract<15:8>(v8286)
  t606 = extract<63:56>(v8341)
  t607 = extract<55:48>(v8341)
  t608 = extract<47:40>(v8341)
  t609 = extract<39:32>(v8341)
  t610 = extract<31:24>(v8341)
  t611 = extract<23:16>(v8341)
  t612 = extract<15:8>(v8341)
  t613 = extract<63:56>(v8634)
  t614 = extract<55:48>(v8634)
  t615 = extract<47:40>(v8634)
  t616 = extract<39:32>(v8634)
  t617 = extract<31:24>(v8634)
  t618 = extract<23:16>(v8634)
  t619 = extract<15:8>(v8634)
  t620 = extract<63:56>(v8610)
  t621 = extract<55:48>(v8610)
  t622 = extract<47:40>(v8610)
  t623 = extract<39:32>(v8610)
  t624 = extract<31:24>(v8610)
  t625 = extract<23:16>(v8610)
  t626 = extract<15:8>(v8610)
  t627 = extract<63:56>(v8632)
  t628 = extract<55:48>(v8632)
  t629 = extract<47:40>(v8632)
  t630 = extract<39:32>(v8632)
  t631 = extract<31:24>(v8632)
  t632 = extract<23:16>(v8632)
  t633 = extract<15:8>(v8632)
  t634 = extract<63:56>(v8608)
  t635 = extract<55:48>(v8608)
  t636 = extract<47:40>(v8608)
  t637 = extract<39:32>(v8608)
  t638 = extract<31:24>(v8608)
  t639 = extract<23:16>(v8608)
  t640 = extract<15:8>(v8608)
  t641 = extract<63:56>(v8618)
  t642 = extract<55:48>(v8618)
  t643 = extract<47:40>(v8618)
  t644 = extract<39:32>(v8618)
  t645 = extract<31:24>(v8618)
  t646 = extract<23:16>(v8618)
  t647 = extract<15:8>(v8618)
  t648 = extract<63:56>(v8650)
  t649 = extract<55:48>(v8650)
  t650 = extract<47:40>(v8650)
  t651 = extract<39:32>(v8650)
  t652 = extract<31:24>(v8650)
  t653 = extract<23:16>(v8650)
  t654 = extract<15:8>(v8650)
  t655 = extract<63:56>(v8640)
  t656 = extract<55:48>(v8640)
  t657 = extract<47:40>(v8640)
  t658 = extract<39:32>(v8640)
  t659 = extract<31:24>(v8640)
  t660 = extract<23:16>(v8640)
  t661 = extract<15:8>(v8640)
  t662 = extract<63:56>(v8648)
  t663 = extract<55:48>(v8648)
  t664 = extract<47:40>(v8648)
  t665 = extract<39:32>(v8648)
  t666 = extract<31:24>(v8648)
  t667 = extract<23:16>(v8648)
  t668 = extract<15:8>(v8648)
  t669 = extract<63:56>(v8654)
  t670 = extract<55:48>(v8654)
  t671 = extract<47:40>(v8654)
  t672 = extract<39:32>(v8654)
  t673 = extract<31:24>(v8654)
  t674 = extract<23:16>(v8654)
  t675 = extract<15:8>(v8654)
  t676 = extract<63:56>(v8628)
  t677 = extract<55:48>(v8628)
  t678 = extract<47:40>(v8628)
  t679 = extract<39:32>(v8628)
  t680 = extract<31:24>(v8628)
  t681 = extract<23:16>(v8628)
  t682 = extract<15:8>(v8628)
  t683 = extract<7:0>(v8961)
  t684 = (0x2 * extract<7:0>(v8961))
  t685 = (0x3 * extract<7:0>(v8961))
  t686 = (0x4 * extract<7:0>(v8961))
  t687 = (0x5 * extract<7:0>(v8961))
  t688 = (0x6 * extract<7:0>(v8961))
  t689 = (0x7 * extract<7:0>(v8961))
  t690 = (0x8 * extract<7:0>(v8961))
  t691 = (0x9 * extract<7:0>(v8961))
  t692 = (0xa * extract<7:0>(v8961))
  t693 = (0xb * extract<7:0>(v8961))
  t694 = (0xc * extract<7:0>(v8961))
  t695 = (0xd * extract<7:0>(v8961))
  t696 = (0xe * extract<7:0>(v8961))
  t697 = (0xf * extract<7:0>(v8961))
  t698 = (0x10 * extract<7:0>(v8961))
  t699 = (0x11 * extract<7:0>(v8961))
  t700 = (0x12 * extract<7:0>(v8961))
  t701 = (0x13 * extract<7:0>(v8961))
  t702 = (0x14 * extract<7:0>(v8961))
  t703 = (0x15 * extract<7:0>(v8961))
  t704 = (0x16 * extract<7:0>(v8961))
  t705 = (0x17 * extract<7:0>(v8961))
  t706 = (0x18 * extract<7:0>(v8961))
  t707 = (0x19 * extract<7:0>(v8961))
  t708 = (0x1a * extract<7:0>(v8961))
  t709 = (0x1b * extract<7:0>(v8961))
  t710 = (0x1c * extract<7:0>(v8961))
  t711 = (0x1d * extract<7:0>(v8961))
  t712 = (0x1e * extract<7:0>(v8961))
  t713 = (0x1f * extract<7:0>(v8961))
  t714 = (0x20 * extract<7:0>(v8961))
  t715 = (0x21 * extract<7:0>(v8961))
  t716 = (0x22 * extract<7:0>(v8961))
  t717 = (0x23 * extract<7:0>(v8961))
  t718 = (0x24 * extract<7:0>(v8961))
  t719 = (0x25 * extract<7:0>(v8961))
  t720 = (0x26 * extract<7:0>(v8961))
  t721 = (0x27 * extract<7:0>(v8961))
  t722 = (0x28 * extract<7:0>(v8961))
  t723 = (0x29 * extract<7:0>(v8961))
  t724 = (0x2a * extract<7:0>(v8961))
  t725 = (0x2b * extract<7:0>(v8961))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429a618a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141040c71: mov rbp, rsp
    rbp = v2796;

    // 0x141040c7b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141040c86: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141040c8f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141040c98: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x141040cc0: mov r15, rsi
    r15 = v2885;

    // 0x141040cda: mov rdx, rsi
    rdx = v2917;

    // 0x141040ce1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141040cf7: mov rsi, rdi
    rsi = v2945;

    // 0x141040cfd: mov rcx, rsi
    rcx = v2949;

    // 0x141040d19: imul r8, rdx
    r8 = v2969;

    // 0x141040d23: mov r9, r10
    r9 = v2857;

    // 0x141040d2f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141040d38: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141040d44: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141040d53: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141040d62: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141040d71: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141040d79: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141040d88: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141040d97: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141040da6: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141040db5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x141040ddf: mov r13, r9
    r13 = v3010;

    // 0x141040de6: mov r9d, r10d
    r9 = t1;

    // 0x141040de9: shr r9d, 0x1f
    r9 = t2;

    // 0x141040df4: mov r14, rbx
    r14 = v3200;

    // 0x141040df7: sub r14, rdx
    r14 = t3;

    // 0x141040e07: lea r10, [r8 + r14]
    r10 = t4;

    // 0x141040e0b: imul r10, r9
    r10 = t5;

    // 0x141040e2c: sub r8, rdx
    r8 = t6;

    // 0x141040e2f: sub r8, r10
    r8 = t7;

    // 0x141040e32: add rcx, rdx
    rcx = t8;

    // 0x141040e35: add rcx, r10
    rcx = t9;

    // 0x141040e38: or r15, rax
    r15 = v3245;

    // 0x141040e3f: add rcx, r8
    rcx = v3301;

    // 0x141040e68: mov rcx, rdx
    rcx = v3330;

    // 0x141040e84: mov r11, r10
    r11 = v3384;

    // 0x141040e8b: or r8, r11
    r8 = v3338;

    // 0x141040e8e: mov r11, rdx
    r11 = v3330;

    // 0x141040ebf: or r8, r10
    r8 = v3457;

    // 0x141040ec2: mov r10, rbx
    r10 = v3200;

    // 0x141040ec8: imul r10, r9
    r10 = t10;

    // 0x141040ed0: mov r12, rdi
    r12 = v2945;

    // 0x141040ed6: add r8, r10
    r8 = t11;

    // 0x141040ed9: sub r12, r10
    r12 = t12;

    // 0x141040ef9: mov r13, rcx
    r13 = v3554;

    // 0x141040f00: or r10, r13
    r10 = v3530;

    // 0x141040f27: mov rax, r8
    rax = v3526;

    // 0x141040f2a: xor r8, r13
    r8 = v3618;

    // 0x141040f31: mov rcx, r8
    rcx = v3629;

    // 0x141040f38: mov r12, r8
    r12 = v3629;

    // 0x141040f42: or r10, r11
    r10 = v3611;

    // 0x141040f56: mov r13, rax
    r13 = v3620;

    // 0x141040f59: mov rdx, rax
    rdx = v3620;

    // 0x141040f5c: xor r13, r8
    r13 = v3676;

    // 0x141040f63: mov rcx, r13
    rcx = v3689;

    // 0x141040f6a: mov r11, r13
    r11 = v3689;

    // 0x141040f99: xor rax, r12
    rax = v3745;

    // 0x141040fa0: mov rcx, rax
    rcx = v3765;

    // 0x141040fa7: mov r13, rax
    r13 = v3765;

    // 0x141040fe3: mov r8, rdx
    r8 = v3680;

    // 0x141040fe6: xor r8, rax
    r8 = v3848;

    // 0x141040fed: mov rcx, r8
    rcx = v3859;

    // 0x141040ff4: mov r13, r8
    r13 = v3859;

    // 0x141041027: mov ecx, r9d
    rcx = t2;

    // 0x14104102a: or ecx, eax
    rcx = t2;

    // 0x14104102c: mov r12, rax
    r12 = v3930;

    // 0x14104102f: mov rax, rbx
    rax = v3200;

    // 0x141041035: imul rax, rcx
    rax = t13;

    // 0x141041039: mov r8, rdi
    r8 = v2945;

    // 0x14104103f: add r10, rax
    r10 = t14;

    // 0x141041042: sub r8, rax
    r8 = t15;

    // 0x14104105e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3010;

    // 0x141041065: sub r14, rax
    r14 = t16;

    // 0x141041072: add r8, r14
    r8 = t17;

    // 0x141041075: mov r10, qword ptr [rbp - 0x80]
    r10 = v3094;

    // 0x141041079: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3029;

    // 0x14104107d: sub r10, rdx
    r10 = t18;

    // 0x141041080: add r10, rax
    r10 = t19;

    // 0x14104108d: add rax, r10
    rax = t20;

    // 0x141041090: imul r8, rcx
    r8 = t21;

    // 0x141041094: add rax, r8
    rax = t22;

    // 0x141041097: mov r15, qword ptr [rbp - 0x18]
    r15 = v2917;

    // 0x14104109b: imul rax, r15
    rax = v4068;

    // 0x14104109f: sub rdi, rdx
    rdi = t23;

    // 0x1410410a2: lea r8, [rax + rdx]
    r8 = t24;

    // 0x1410410a6: sub rdi, rax
    rdi = t25;

    // 0x1410410a9: mov r10, qword ptr [rbp - 0x20]
    r10 = v3245;

    // 0x1410410bf: mov r14, r9
    r14 = v4007;

    // 0x1410410c5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2932;

    // 0x1410410df: imul rdi, rcx
    rdi = t26;

    // 0x141041100: add rcx, rdi
    rcx = t27;

    // 0x141041103: imul rcx, r15
    rcx = v4178;

    // 0x14104110a: sub rsi, rcx
    rsi = t28;

    // 0x141041117: add rax, rsi
    rax = t29;

    // 0x14104111d: add rdx, rcx
    rdx = t30;

    // 0x141041124: add rdx, rax
    rdx = v4224;

    // 0x141041142: sub rdi, r8
    rdi = v4264;

    // 0x141041145: mov rbx, r8
    rbx = v4106;

    // 0x141041159: mov r13, qword ptr [rbp - 0x28]
    r13 = v3042;

    // 0x14104115d: mov r8, r13
    r8 = v4295;

    // 0x141041160: xor r8, rax
    r8 = t31;

    // 0x141041163: imul r8, rax
    r8 = t32;

    // 0x141041167: mov rcx, r8
    rcx = v4306;

    // 0x14104116a: shr rcx, 0x3c
    rcx = t33;

    // 0x14104116e: mov rdx, r8
    rdx = v4306;

    // 0x141041171: shr rdx, 0x20
    rdx = t34;

    // 0x141041175: shr rdx, cl
    rdx = t35;

    // 0x141041185: xor rdx, r8
    rdx = t36;

    // 0x141041188: imul rdx, rax
    rdx = t37;

    // 0x141041196: mov rax, r13
    rax = v4295;

    // 0x141041199: xor rax, rdi
    rax = t38;

    // 0x14104119c: imul rax, rdi
    rax = t39;

    // 0x1410411a0: mov rcx, rax
    rcx = v4367;

    // 0x1410411a3: shr rcx, 0x3c
    rcx = t40;

    // 0x1410411a7: mov r8, rax
    r8 = v4367;

    // 0x1410411aa: shr r8, 0x20
    r8 = t41;

    // 0x1410411ae: shr r8, cl
    r8 = t42;

    // 0x1410411b1: xor r8, rax
    r8 = t43;

    // 0x1410411b4: mov r10, r8
    r10 = v4396;

    // 0x1410411c1: mov r8, r13
    r8 = v4295;

    // 0x1410411c4: xor r8, rax
    r8 = t44;

    // 0x1410411c7: imul r8, rax
    r8 = t45;

    // 0x1410411cb: mov rcx, r8
    rcx = v4416;

    // 0x1410411ce: shr rcx, 0x3c
    rcx = t46;

    // 0x1410411d2: mov r9, r8
    r9 = v4416;

    // 0x1410411d5: shr r9, 0x20
    r9 = t47;

    // 0x1410411d9: shr r9, cl
    r9 = t48;

    // 0x1410411dc: imul r10, rdi
    r10 = t49;

    // 0x1410411e0: xor r9, r8
    r9 = t50;

    // 0x1410411e3: imul r9, rax
    r9 = t51;

    // 0x1410411e7: xor r9, rdx
    r9 = t52;

    // 0x1410411f4: mov rdi, r13
    rdi = v4295;

    // 0x1410411f7: xor rdi, rax
    rdi = t53;

    // 0x1410411fa: imul rdi, rax
    rdi = t54;

    // 0x1410411fe: mov rcx, rdi
    rcx = v4478;

    // 0x141041201: shr rcx, 0x3c
    rcx = t55;

    // 0x141041205: mov r8, rdi
    r8 = v4478;

    // 0x141041208: shr r8, 0x20
    r8 = t56;

    // 0x14104120c: shr r8, cl
    r8 = t57;

    // 0x141041219: xor rcx, r9
    rcx = t58;

    // 0x14104121c: xor r8, rdi
    r8 = t59;

    // 0x14104121f: imul r8, rax
    r8 = t60;

    // 0x141041223: xor r8, rdx
    r8 = t61;

    // 0x141041230: xor rax, r8
    rax = t62;

    // 0x141041233: imul rsi, r15
    rsi = v4337;

    // 0x141041237: add rsi, rbx
    rsi = v4543;

    // 0x141041241: xor r10, rdx
    r10 = t63;

    // 0x141041255: add rdi, r10
    rdi = t64;

    // 0x14104125a: or rax, rcx
    rax = t65;

    // 0x14104125d: sete bl
    rbx = t66;

    // 0x14104126a: mov r8, r13
    r8 = v4295;

    // 0x14104126d: xor r8, rax
    r8 = t67;

    // 0x141041270: imul r8, rax
    r8 = t68;

    // 0x141041274: mov rcx, r8
    rcx = v4621;

    // 0x141041277: shr rcx, 0x3c
    rcx = t69;

    // 0x14104127b: mov r9, r8
    r9 = v4621;

    // 0x14104127e: shr r9, 0x20
    r9 = t70;

    // 0x141041282: shr r9, cl
    r9 = t71;

    // 0x141041285: xor r9, r8
    r9 = t72;

    // 0x141041288: imul r9, rax
    r9 = t73;

    // 0x14104128c: xor r9, rdx
    r9 = t74;

    // 0x1410412a1: sete al
    rax = t75;

    // 0x1410412a4: and eax, ebx
    rax = t76;

    // 0x1410412a6: mov r8, rax
    r8 = v4683;

    // 0x1410412b7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3620;

    // 0x1410412bb: xor rdx, rax
    rdx = v4703;

    // 0x1410412c2: mov rcx, rdx
    rcx = v4714;

    // 0x1410412c9: mov rsi, rdx
    rsi = v4714;

    // 0x1410412e4: imul rdi, r8
    rdi = t77;

    // 0x1410412eb: mov rdx, r15
    rdx = v4076;

    // 0x1410412fe: sub rax, rdi
    rax = t78;

    // 0x141041301: imul rax, rcx
    rax = v4800;

    // 0x141041305: add rax, rdi
    rax = t79;

    // 0x141041308: mov rcx, rsi
    rcx = v4754;

    // 0x14104130b: sub rcx, rax
    rcx = t80;

    // 0x141041318: add r11, rcx
    r11 = t81;

    // 0x141041326: add r11, rax
    r11 = v4812;

    // 0x141041329: mov rax, r15
    rax = v4076;

    // 0x14104132c: and al, byte ptr [rbp - 0x38]
    rax = t82;

    // 0x14104132f: movzx eax, al
    rax = t83;

    // 0x141041340: sub rbx, r11
    rbx = t84;

    // 0x141041343: imul rbx, rax
    rbx = t85;

    // 0x141041351: sub r15, r11
    r15 = t86;

    // 0x141041354: sub r15, rbx
    r15 = t87;

    // 0x141041361: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3148;

    // 0x141041368: mov r9, rdx
    r9 = v4928;

    // 0x141041372: mov rcx, r9
    rcx = v4939;

    // 0x141041379: mov rsi, r9
    rsi = v4939;

    // 0x14104138d: mov r8, rdx
    r8 = v4928;

    // 0x141041397: mov rcx, r8
    rcx = v4979;

    // 0x14104139e: mov r10, r8
    r10 = v4979;

    // 0x1410413d0: mov r8, rdx
    r8 = v4928;

    // 0x1410413da: mov rcx, r8
    rcx = v5057;

    // 0x1410413e1: mov r9, r8
    r9 = v5057;

    // 0x141041402: mov r8, r14
    r8 = v4110;

    // 0x141041411: mov r13, qword ptr [rbp - 0x20]
    r13 = v3245;

    // 0x141041436: mov r8, rdx
    r8 = v4928;

    // 0x141041440: mov rcx, r8
    rcx = v5176;

    // 0x141041447: mov r9, r8
    r9 = v5176;

    // 0x141041485: mov rdi, rdx
    rdi = v4928;

    // 0x14104148f: mov rcx, rdi
    rcx = v5264;

    // 0x141041496: mov r8, rdi
    r8 = v5264;

    // 0x1410414b1: mov rax, r8
    rax = v5304;

    // 0x1410414b4: sub rax, r11
    rax = t88;

    // 0x1410414b7: sub rax, rbx
    rax = t89;

    // 0x1410414ba: sub rax, r15
    rax = v5332;

    // 0x1410414c7: add rsi, rax
    rsi = t90;

    // 0x1410414d4: mov r10, rdx
    r10 = v4928;

    // 0x1410414de: mov rcx, r10
    rcx = v5369;

    // 0x1410414e5: mov rdi, r10
    rdi = v5369;

    // 0x1410414f9: mov r8, rdx
    r8 = v4928;

    // 0x141041503: mov rcx, r8
    rcx = v5409;

    // 0x14104150a: mov r14, r8
    r14 = v5409;

    // 0x14104153c: mov r9, rdx
    r9 = v4928;

    // 0x141041546: mov rcx, r9
    rcx = v5487;

    // 0x14104154d: mov r10, r9
    r10 = v5487;

    // 0x141041586: mov r8, rdx
    r8 = v4928;

    // 0x141041589: mov r14, rdx
    r14 = v4928;

    // 0x141041593: mov rcx, r8
    rcx = v5576;

    // 0x14104159a: mov r10, r8
    r10 = v5576;

    // 0x1410415c0: mov rdx, rcx
    rdx = v5640;

    // 0x1410415cd: mov r8, r14
    r8 = v5567;

    // 0x1410415d7: mov rcx, r8
    rcx = v5655;

    // 0x1410415de: mov r10, r8
    r10 = v5655;

    // 0x1410415e5: shr r10, cl
    r10 = v5670;

    // 0x1410415fc: mov rax, r10
    rax = v5704;

    // 0x1410415ff: sub rax, r11
    rax = t91;

    // 0x141041602: sub rax, rbx
    rax = t92;

    // 0x141041605: sub rax, r15
    rax = v5732;

    // 0x141041608: sub rax, rsi
    rax = v5740;

    // 0x141041615: add rcx, rax
    rcx = t93;

    // 0x141041618: add r11, qword ptr [rbp - 0xc0]
    r11 = t94;

    // 0x14104161f: add r11, rbx
    r11 = t95;

    // 0x141041622: add r11, r15
    r11 = v5774;

    // 0x141041625: add r11, rsi
    r11 = v5782;

    // 0x141041632: add rax, r11
    rax = t96;

    // 0x141041639: mov rbx, rdx
    rbx = v5686;

    // 0x141041643: add rax, rcx
    rax = v5800;

    // 0x141041657: mov r14, qword ptr [rbp - 0x40]
    r14 = v3010;

    // 0x141041682: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3094;

    // 0x141041686: add rax, rdx
    rax = t97;

    // 0x141041689: add rax, rcx
    rax = t98;

    // 0x141041699: add rcx, rdx
    rcx = t99;

    // 0x1410416a6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2831;

    // 0x1410416aa: imul rdi, rdx
    rdi = t100;

    // 0x1410416ae: sub rdx, rcx
    rdx = t101;

    // 0x1410416bb: add rdx, r8
    rdx = t102;

    // 0x1410416be: mov r11, qword ptr [rbp - 0x10]
    r11 = v4683;

    // 0x1410416c2: mov r9, r11
    r9 = v5937;

    // 0x1410416c5: imul r9, rdx
    r9 = t103;

    // 0x1410416c9: sub r8, rcx
    r8 = t104;

    // 0x1410416cc: sub r8, r9
    r8 = t105;

    // 0x1410416cf: and rsi, rax
    rsi = t106;

    // 0x1410416d2: add rsi, r8
    rsi = t107;

    // 0x1410416d5: add rdi, r8
    rdi = t108;

    // 0x1410416d8: mov r15, qword ptr [rbp - 0x70]
    r15 = v4780;

    // 0x1410416dc: imul rsi, r15
    rsi = v5968;

    // 0x1410416e0: add r9, rsi
    r9 = t109;

    // 0x1410416e3: sub rdi, rsi
    rdi = t110;

    // 0x1410416e6: sub rdx, r9
    rdx = t111;

    // 0x1410416e9: add r9, rcx
    r9 = t112;

    // 0x1410416ec: mov r10, qword ptr [rbp - 0x78]
    r10 = v4840;

    // 0x1410416f0: mov rcx, r10
    rcx = v6022;

    // 0x1410416f7: sub rdi, rcx
    rdi = v5998;

    // 0x1410416fa: sub rdx, rcx
    rdx = v6006;

    // 0x1410416fd: add r9, rcx
    r9 = v6014;

    // 0x141041700: mov r8, qword ptr [rbp - 0x18]
    r8 = v4881;

    // 0x141041704: imul rdi, r8
    rdi = t113;

    // 0x141041708: sub rdx, rdi
    rdx = t114;

    // 0x14104170b: add r9, rdi
    r9 = t115;

    // 0x141041718: add rcx, r9
    rcx = t116;

    // 0x14104171b: or rbx, qword ptr [rbp - 0xb0]
    rbx = v5139;

    // 0x141041722: mov r13, rbx
    r13 = v6086;

    // 0x141041725: or rbx, r12
    rbx = v5246;

    // 0x141041733: add rcx, rdx
    rcx = v6078;

    // 0x14104175e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2844;

    // 0x141041762: imul rdi, rcx
    rdi = t117;

    // 0x141041766: lea rsi, [r9 + rcx]
    rsi = t118;

    // 0x141041773: shr rax, cl
    rax = t119;

    // 0x141041776: add rax, r9
    rax = t120;

    // 0x141041779: add rdi, r9
    rdi = t121;

    // 0x14104177c: mov rcx, rsi
    rcx = v6163;

    // 0x14104177f: imul rcx, r11
    rcx = t122;

    // 0x141041783: sub rax, rcx
    rax = t123;

    // 0x141041786: imul rax, r15
    rax = v6211;

    // 0x14104178a: sub rdi, rcx
    rdi = t124;

    // 0x14104178d: add rcx, rax
    rcx = t125;

    // 0x141041790: sub rdi, rax
    rdi = t126;

    // 0x141041793: sub rsi, rcx
    rsi = t127;

    // 0x141041796: add rdx, rcx
    rdx = t128;

    // 0x141041799: mov rax, r10
    rax = v6022;

    // 0x1410417a0: sub rdi, rax
    rdi = v6239;

    // 0x1410417a3: sub rsi, rax
    rsi = v6247;

    // 0x1410417a6: add rdx, rax
    rdx = v6255;

    // 0x1410417a9: mov r11, r8
    r11 = v6054;

    // 0x1410417ac: imul rdi, r8
    rdi = t129;

    // 0x1410417b0: sub rsi, rdi
    rsi = t130;

    // 0x1410417b3: add rdx, rdi
    rdx = t131;

    // 0x1410417c0: add rax, rdx
    rax = t132;

    // 0x1410417ce: add rax, rsi
    rax = v6317;

    // 0x1410417e2: mov r8, qword ptr [rbp - 0x60]
    r8 = v2977;

    // 0x141041800: mov r9, qword ptr [rbp - 0x30]
    r9 = v3620;

    // 0x141041804: mov rsi, r9
    rsi = v6390;

    // 0x141041807: xor rsi, rdx
    rsi = v6388;

    // 0x14104180e: mov rcx, rsi
    rcx = v6401;

    // 0x141041815: mov rdi, rsi
    rdi = v6401;

    // 0x141041830: mov rsi, r9
    rsi = v6390;

    // 0x141041833: xor rsi, rdx
    rsi = v6441;

    // 0x14104183a: mov rcx, rsi
    rcx = v6452;

    // 0x14104183d: mov r9, rsi
    r9 = v6452;

    // 0x141041870: imul rax, r15
    rax = v6380;

    // 0x141041874: mov rcx, r8
    rcx = v6368;

    // 0x14104188e: add rcx, rsi
    rcx = v6520;

    // 0x141041891: add rsi, rax
    rsi = v6514;

    // 0x141041894: or rbx, r11
    rbx = v6293;

    // 0x14104189a: imul rsi, rbx
    rsi = t133;

    // 0x1410418a2: add rsi, rcx
    rsi = t134;

    // 0x1410418a9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3330;

    // 0x1410418ad: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3042;

    // 0x1410418b1: sub rdi, rsi
    rdi = v6617;

    // 0x1410418bf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2885;

    // 0x1410418c5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3908;

    // 0x1410418dd: or rax, rbx
    rax = v6566;

    // 0x1410418e0: imul rax, rdi
    rax = t135;

    // 0x1410418e4: add rax, rsi
    rax = v6681;

    // 0x1410418eb: or r13, rdx
    r13 = v6638;

    // 0x1410418f2: mov rax, qword ptr [rbp - 0x38]
    rax = v3193;

    // 0x1410418f6: xor al, 1
    rax = t136;

    // 0x1410418f8: movzx ecx, al
    rcx = t137;

    // 0x1410418fb: or rcx, r12
    rcx = v6733;

    // 0x1410418fe: or rcx, r13
    rcx = v6735;

    // 0x14104190f: imul rax, rcx
    rax = t138;

    // 0x14104191d: add rcx, rax
    rcx = t139;

    // 0x141041920: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t140;

    // 0x14104193a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3068;

    // 0x141041941: sub r9, r12
    r9 = t141;

    // 0x14104194e: add r9, rax
    r9 = t142;

    // 0x141041951: mov r11, r9
    r11 = v6812;

    // 0x141041954: imul r11, qword ptr [rbp - 0x10]
    r11 = t143;

    // 0x141041959: mov r8, qword ptr [rbp - 0x98]
    r8 = v4106;

    // 0x141041988: mov rdi, r8
    rdi = v6826;

    // 0x14104198f: mov r15, r8
    r15 = v6826;

    // 0x1410419d3: mov rdx, r8
    rdx = v6826;

    // 0x141041a1c: mov r10, qword ptr [rbp - 0x108]
    r10 = v4236;

    // 0x141041a23: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4547;

    // 0x141041a4e: add r12, r11
    r12 = t144;

    // 0x141041a5b: sub rdx, r12
    rdx = t145;

    // 0x141041a5e: add rcx, rdx
    rcx = t146;

    // 0x141041a61: add rcx, rax
    rcx = t147;

    // 0x141041a64: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7200;

    // 0x141041a69: add r11, rcx
    r11 = t148;

    // 0x141041a6c: sub r9, r11
    r9 = t149;

    // 0x141041a79: imul rax, qword ptr [rbp - 0xb8]
    rax = t150;

    // 0x141041a81: add rax, rdx
    rax = t151;

    // 0x141041a84: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4840;

    // 0x141041a88: mov rdx, rdi
    rdx = v7242;

    // 0x141041a8f: sub rax, rdx
    rax = v7234;

    // 0x141041a92: sub rax, rcx
    rax = t152;

    // 0x141041a95: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4881;

    // 0x141041a99: imul rax, rsi
    rax = t153;

    // 0x141041a9d: sub r9, rdx
    r9 = v7220;

    // 0x141041aa0: sub r9, rax
    r9 = t154;

    // 0x141041aab: add rcx, r12
    rcx = t155;

    // 0x141041aae: add rcx, rdx
    rcx = v7292;

    // 0x141041ab1: add rcx, rax
    rcx = t156;

    // 0x141041abe: add r15, rcx
    r15 = t157;

    // 0x141041ac1: add r15, r9
    r15 = v7318;

    // 0x141041ace: mov r9, qword ptr [rbp - 0x40]
    r9 = v3010;

    // 0x141041ad5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3081;

    // 0x141041adc: sub rcx, rax
    rcx = t158;

    // 0x141041ae9: add rdx, rcx
    rdx = t159;

    // 0x141041aec: or r14, rsi
    r14 = v7266;

    // 0x141041aef: or r14, qword ptr [rbp - 0x90]
    r14 = v7365;

    // 0x141041af6: or r14, qword ptr [rbp - 0x50]
    r14 = v7372;

    // 0x141041b07: or r14, rdi
    r14 = v7379;

    // 0x141041b0a: imul rdx, r14
    rdx = t160;

    // 0x141041b0e: add rcx, rdx
    rcx = t161;

    // 0x141041b1b: mov r8, qword ptr [rbp - 0x68]
    r8 = v6742;

    // 0x141041b1f: imul rax, r8
    rax = t162;

    // 0x141041b2d: add rdi, rax
    rdi = t163;

    // 0x141041b30: imul rdi, qword ptr [rbp - 0x80]
    rdi = t164;

    // 0x141041b35: mov rax, qword ptr [rbp - 0x88]
    rax = v3096;

    // 0x141041b3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4106;

    // 0x141041b43: sub rax, rdx
    rax = v7437;

    // 0x141041b46: imul rax, r14
    rax = t165;

    // 0x141041b4a: add rax, rdx
    rax = v7449;

    // 0x141041b61: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3109;

    // 0x141041b68: sub rsi, rax
    rsi = t166;

    // 0x141041b75: add rdx, rsi
    rdx = t167;

    // 0x141041b78: imul rdx, r8
    rdx = t168;

    // 0x141041b89: add r8, rdx
    r8 = v7501;

    // 0x141041b99: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3122;

    // 0x141041ba0: sub rsi, rax
    rsi = t169;

    // 0x141041bad: add rsi, rdx
    rsi = t170;

    // 0x141041bb0: mov r9, rsi
    r9 = v7544;

    // 0x141041bb3: mov r13, rsi
    r13 = v7544;

    // 0x141041bb6: imul r9, qword ptr [rbp - 0x10]
    r9 = t171;

    // 0x141041bc0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3992;

    // 0x141041bd3: mov r10, rdx
    r10 = v7562;

    // 0x141041c00: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x141041c07: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5825;

    // 0x141041c12: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6117;

    // 0x141041c1b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6340;

    // 0x141041c24: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6596;

    // 0x141041c2d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6685;

    // 0x141041c39: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6776;

    // 0x141041c5d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7453;

    // 0x141041c74: setb cl
    rcx = t172;

    // 0x141041c7e: sete bl
    rbx = t173;

    // 0x141041c97: add rax, r9
    rax = t174;

    // 0x141041c9a: sub rsi, rax
    rsi = t175;

    // 0x141041ca7: add rsi, rcx
    rsi = t176;

    // 0x141041cb5: add rsi, rcx
    rsi = t177;

    // 0x141041cb8: sub r13, r9
    r13 = t178;

    // 0x141041cbb: mov r15, qword ptr [rbp - 0x70]
    r15 = v4780;

    // 0x141041cbf: imul rsi, r15
    rsi = v7870;

    // 0x141041cc3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4840;

    // 0x141041cc7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6566;

    // 0x141041ccb: or rcx, r8
    rcx = v7894;

    // 0x141041cce: sub r13, rsi
    r13 = t179;

    // 0x141041cd1: imul r13, rcx
    r13 = t180;

    // 0x141041cd5: add rsi, rax
    rsi = t181;

    // 0x141041ce2: add rax, rsi
    rax = t182;

    // 0x141041ce5: add rax, r13
    rax = t183;

    // 0x141041cf0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2818;

    // 0x141041cf7: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4566;

    // 0x141041cfe: add rcx, rsi
    rcx = t184;

    // 0x141041d0b: sub rax, rcx
    rax = t185;

    // 0x141041d12: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3135;

    // 0x141041d19: sub rdx, rcx
    rdx = t186;

    // 0x141041d1c: add rcx, rax
    rcx = v7956;

    // 0x141041d1f: sub rdx, rax
    rdx = v7980;

    // 0x141041d2c: sub rax, rcx
    rax = t187;

    // 0x141041d2f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4881;

    // 0x141041d33: imul rax, r9
    rax = t188;

    // 0x141041d37: add rcx, rax
    rcx = t189;

    // 0x141041d3a: sub rdx, rax
    rdx = t190;

    // 0x141041d47: sub rax, rcx
    rax = t191;

    // 0x141041d4a: mov r10, qword ptr [rbp - 0x90]
    r10 = v5246;

    // 0x141041d55: sub rdx, rax
    rdx = v8028;

    // 0x141041d58: mov rdi, rdx
    rdi = v8052;

    // 0x141041d65: add rdx, rdi
    rdx = t192;

    // 0x141041d68: add rax, rcx
    rax = v8020;

    // 0x141041d75: add rcx, rax
    rcx = t193;

    // 0x141041d78: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5686;

    // 0x141041d83: add rcx, rdx
    rcx = v8082;

    // 0x141041d98: imul rax, r9
    rax = t194;

    // 0x141041da9: add rdx, rax
    rdx = t195;

    // 0x141041dac: add rdx, qword ptr [rbp - 0xf0]
    rdx = t196;

    // 0x141041db3: add rax, qword ptr [rbp - 0xa0]
    rax = t197;

    // 0x141041dbe: sub rax, rdx
    rax = v8147;

    // 0x141041dcb: add rcx, rax
    rcx = t198;

    // 0x141041dd8: imul rax, r9
    rax = t199;

    // 0x141041ddc: add rdx, rax
    rdx = v8179;

    // 0x141041de9: add rax, rdx
    rax = t200;

    // 0x141041df0: add rax, rcx
    rax = v8193;

    // 0x141041e05: imul rax, r9
    rax = t201;

    // 0x141041e09: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3055;

    // 0x141041e10: add rax, rsi
    rax = t202;

    // 0x141041e13: add rax, r11
    rax = t203;

    // 0x141041e20: add rcx, rax
    rcx = t204;

    // 0x141041e23: add rcx, qword ptr [rbp - 0x20]
    rcx = t205;

    // 0x141041e31: imul rax, r9
    rax = t206;

    // 0x141041e3f: add rdx, rax
    rdx = t207;

    // 0x141041e46: add rdx, rcx
    rdx = v8274;

    // 0x141041e5b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4754;

    // 0x141041e68: mov rdx, rcx
    rdx = v8317;

    // 0x141041e78: imul rax, r9
    rax = t208;

    // 0x141041e7c: add rcx, rax
    rcx = t209;

    // 0x141041e91: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4683;

    // 0x141041e95: imul rax, rcx
    rax = t210;

    // 0x141041ea3: imul rdx, rcx
    rdx = t211;

    // 0x141041eb1: add rcx, rdx
    rcx = t212;

    // 0x141041eb4: imul rcx, r15
    rcx = v8376;

    // 0x141041eb8: sub rdx, rcx
    rdx = t213;

    // 0x141041ec5: add rsi, rdx
    rsi = t214;

    // 0x141041ecc: sub rdx, rsi
    rdx = v8388;

    // 0x141041ed9: add rdi, rdx
    rdi = t215;

    // 0x141041edc: imul rdi, r9
    rdi = t216;

    // 0x141041ee0: sub rdx, rdi
    rdx = t217;

    // 0x141041eed: add r8, rdx
    r8 = t218;

    // 0x141041ef8: sub rdx, r8
    rdx = v8432;

    // 0x141041f05: add r9, rdx
    r9 = t219;

    // 0x141041f0c: sub rdx, r9
    rdx = v8454;

    // 0x141041f19: add r10, rdx
    r10 = t220;

    // 0x141041f20: add rax, r11
    rax = t221;

    // 0x141041f23: add rax, rcx
    rax = t222;

    // 0x141041f26: add rax, rsi
    rax = v8506;

    // 0x141041f29: add rax, rdi
    rax = t223;

    // 0x141041f2c: add rax, r8
    rax = v8522;

    // 0x141041f2f: add rax, r9
    rax = v8530;

    // 0x141041f32: add rax, r10
    rax = v8538;

    // 0x141041f35: add rax, r14
    rax = t224;

    // 0x141041f42: add rcx, rax
    rcx = t225;

    // 0x141041f4c: pop rbp
    rbp = v2057;

    // 0x1403b65d0: mov rsp, r12
    rsp = v7649;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7664;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7677;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7690;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7703;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7326;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7407;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7433;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7762;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7515;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7933;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b8913: mov rsi, rcx
    rsi = v8598;

    // 0x1401b8920: mov r12, r9
    r12 = v8628;

    // 0x1401b8923: imul r12, rax
    r12 = t226;

    // 0x1401b8927: mov r11, r12
    r11 = v8786;

    // 0x1401b892a: shr r11, 0x20
    r11 = t227;

    // 0x1401b892e: mov rcx, r12
    rcx = v8786;

    // 0x1401b8931: shr rcx, 0x3c
    rcx = t228;

    // 0x1401b8935: shr r11, cl
    r11 = t229;

    // 0x1401b8946: xor r12, r11
    r12 = t230;

    // 0x1401b8949: imul r12, rax
    r12 = t231;

    // 0x1401b894d: xor r12, r9
    r12 = t232;

    // 0x1401b8950: shl r8, 0x29
    r8 = t233;

    // 0x1401b8954: or rsi, r8
    rsi = t234;

    // 0x1401b897f: imul r14, r12
    r14 = t235;

    // 0x1401b898a: neg r14
    r14 = t236;

    // 0x1401b8991: imul rbp, r12
    rbp = t237;

    // 0x1401b899c: neg rbp
    rbp = t238;

    // 0x1401b899f: mov rdx, qword ptr [rax + rbp]
    rdx = 0x0;

    // 0x1401b89ad: imul rax, r12
    rax = t239;

    // 0x1401b89c0: xor r15, r9
    r15 = t240;

    // 0x1401b89c3: xor r15, rax
    r15 = t241;

    // 0x1401b89c6: mov r9, rcx
    r9 = v8888;

    // 0x1401b89c9: and r9, r8
    r9 = 0x0;

    // 0x1401b89cc: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401b89d0: imul r13, r12
    r13 = t242;

    // 0x1401b89db: sub rax, r13
    rax = t243;

    // 0x1401b89de: mov r8, r15
    r8 = v8932;

    // 0x1401b89e1: call rax
    rsp = 0x7fff001fef78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040909e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429a619b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429a61a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1429a61bb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1429a61d0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141040c70: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141040c7f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xe8;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0x9a;
    *(uint8_t*)0x7fff001fed74 = 0x91;
    *(uint8_t*)0x7fff001fed73 = 0xe2;
    *(uint8_t*)0x7fff001fed72 = 0x61;
    *(uint8_t*)0x7fff001fed71 = 0x85;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x141040c8b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x141040c94: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t335;
    *(uint8_t*)0x7fff001fedde = t336;
    *(uint8_t*)0x7fff001feddd = t337;
    *(uint8_t*)0x7fff001feddc = t338;
    *(uint8_t*)0x7fff001feddb = t339;
    *(uint8_t*)0x7fff001fedda = t340;
    *(uint8_t*)0x7fff001fedd9 = t341;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x141040cb9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74890961a75551d;

    // 0x141040cc3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2885;

    // 0x141040cd3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74890961a75551e;

    // 0x141040cdd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x141040ce9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2932;

    // 0x141040d15: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2977;

    // 0x141040d34: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x141040d40: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v3042;

    // 0x141040d4c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3055;

    // 0x141040d5b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t356;
    *(uint8_t*)0x7fff001fed7e = t357;
    *(uint8_t*)0x7fff001fed7d = t358;
    *(uint8_t*)0x7fff001fed7c = t359;
    *(uint8_t*)0x7fff001fed7b = t360;
    *(uint8_t*)0x7fff001fed7a = t361;
    *(uint8_t*)0x7fff001fed79 = t362;
    *(uint64_t*)0x7fff001fed78 = v3068;

    // 0x141040d6a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t363;
    *(uint8_t*)0x7fff001fed0e = t364;
    *(uint8_t*)0x7fff001fed0d = t365;
    *(uint8_t*)0x7fff001fed0c = t366;
    *(uint8_t*)0x7fff001fed0b = t367;
    *(uint8_t*)0x7fff001fed0a = t368;
    *(uint8_t*)0x7fff001fed09 = t369;
    *(uint64_t*)0x7fff001fed08 = v3081;

    // 0x141040d81: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t370;
    *(uint8_t*)0x7fff001fedae = t371;
    *(uint8_t*)0x7fff001fedad = t372;
    *(uint8_t*)0x7fff001fedac = t373;
    *(uint8_t*)0x7fff001fedab = t374;
    *(uint8_t*)0x7fff001fedaa = t375;
    *(uint8_t*)0x7fff001feda9 = t376;
    *(uint64_t*)0x7fff001feda8 = v3096;

    // 0x141040d90: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t377;
    *(uint8_t*)0x7fff001fed06 = t378;
    *(uint8_t*)0x7fff001fed05 = t379;
    *(uint8_t*)0x7fff001fed04 = t380;
    *(uint8_t*)0x7fff001fed03 = t381;
    *(uint8_t*)0x7fff001fed02 = t382;
    *(uint8_t*)0x7fff001fed01 = t383;
    *(uint64_t*)0x7fff001fed00 = v3109;

    // 0x141040d9f: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t384;
    *(uint8_t*)0x7fff001fecf6 = t385;
    *(uint8_t*)0x7fff001fecf5 = t386;
    *(uint8_t*)0x7fff001fecf4 = t387;
    *(uint8_t*)0x7fff001fecf3 = t388;
    *(uint8_t*)0x7fff001fecf2 = t389;
    *(uint8_t*)0x7fff001fecf1 = t390;
    *(uint64_t*)0x7fff001fecf0 = v3122;

    // 0x141040dae: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x7b;
    *(uint8_t*)0x7fff001fecee = 0x9a;
    *(uint8_t*)0x7fff001feced = 0xa6;
    *(uint8_t*)0x7fff001fecec = 0x4c;
    *(uint8_t*)0x7fff001feceb = 0x86;
    *(uint8_t*)0x7fff001fecea = 0x4;
    *(uint8_t*)0x7fff001fece9 = 0x4f;
    *(uint64_t*)0x7fff001fece8 = v3135;

    // 0x141040dbd: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xdb;
    *(uint8_t*)0x7fff001fed96 = 0x13;
    *(uint8_t*)0x7fff001fed95 = 0x29;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0x13;
    *(uint8_t*)0x7fff001fed91 = 0x9c;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x141040dce: mov byte ptr [r8 + rax], cl
    *(uint8_t*)0x7fff001fecd8 = 0x3a;

    // 0x141040de2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x25;
    *(uint8_t*)0x7fff001fedf6 = 0x5;
    *(uint8_t*)0x7fff001fedf5 = 0x12;
    *(uint8_t*)0x7fff001fedf4 = 0xd5;
    *(uint8_t*)0x7fff001fedf3 = 0x8d;
    *(uint8_t*)0x7fff001fedf2 = 0x32;
    *(uint8_t*)0x7fff001fedf1 = 0xf7;
    *(uint64_t*)0x7fff001fedf0 = v3010;

    // 0x141040de6: mov r9d, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x141040de9: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t392;

    // 0x141040e1b: cmp r13, r11
    *(bytes<0>*)<sym> = 0xc9eca6a87e2c0dea;

    // 0x141040e21: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3245;

    // 0x141040e28: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t393;
    *(uint8_t*)0x7fff001fedb6 = t394;
    *(uint8_t*)0x7fff001fedb5 = t395;
    *(uint8_t*)0x7fff001fedb4 = t396;
    *(uint8_t*)0x7fff001fedb3 = t397;
    *(uint8_t*)0x7fff001fedb2 = t398;
    *(uint8_t*)0x7fff001fedb1 = t399;
    *(uint64_t*)0x7fff001fedb0 = v3094;

    // 0x141040e6f: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x141040e79: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040e91: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3330;

    // 0x141040e99: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040ecc: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint64_t*)0x7fff001fedf8 = v3193;

    // 0x141040eee: cmp r10d, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040f03: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141040f95: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3620;

    // 0x141040fce: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x97;
    *(uint8_t*)0x7fff001fed36 = 0xf6;
    *(uint8_t*)0x7fff001fed35 = 0xf5;
    *(uint8_t*)0x7fff001fed34 = 0x6f;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xad;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v3828;

    // 0x141041015: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0xc0;
    *(uint8_t*)0x7fff001fed3d = 0xac;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0xb7;
    *(uint8_t*)0x7fff001fed3a = 0xd7;
    *(uint8_t*)0x7fff001fed39 = 0xa0;
    *(uint64_t*)0x7fff001fed38 = v3908;

    // 0x14104104d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3992;

    // 0x141041127: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t407;
    *(uint8_t*)0x7fff001fed2e = t408;
    *(uint8_t*)0x7fff001fed2d = t409;
    *(uint8_t*)0x7fff001fed2c = t410;
    *(uint8_t*)0x7fff001fed2b = t411;
    *(uint8_t*)0x7fff001fed2a = t412;
    *(uint8_t*)0x7fff001fed29 = t413;
    *(uint64_t*)0x7fff001fed28 = v4236;

    // 0x141041148: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4106;

    // 0x14104123a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0x89;
    *(uint64_t*)0x7fff001fed48 = v4547;

    // 0x141041244: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t414;
    *(uint8_t*)0x7fff001fed26 = t415;
    *(uint8_t*)0x7fff001fed25 = t416;
    *(uint8_t*)0x7fff001fed24 = t417;
    *(uint8_t*)0x7fff001fed23 = t418;
    *(uint8_t*)0x7fff001fed22 = t419;
    *(uint8_t*)0x7fff001fed21 = t420;
    *(uint64_t*)0x7fff001fed20 = v4566;

    // 0x141041299: cmp r9, rax
    *(bytes<0>*)<sym> = t421;

    // 0x1410412a4: and eax, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x1410412a9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v4683;

    // 0x1410412dd: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa6;
    *(uint8_t*)0x7fff001fed1e = 0xd0;
    *(uint8_t*)0x7fff001fed1d = 0xdd;
    *(uint8_t*)0x7fff001fed1c = 0xe;
    *(uint8_t*)0x7fff001fed1b = 0x63;
    *(uint8_t*)0x7fff001fed1a = 0x63;
    *(uint8_t*)0x7fff001fed19 = 0xe4;
    *(uint64_t*)0x7fff001fed18 = v4754;

    // 0x1410412f0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4780;

    // 0x14104131e: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4840;

    // 0x14104132f: movzx eax, al
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x141041332: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t432;
    *(uint8_t*)0x7fff001fee1e = t433;
    *(uint8_t*)0x7fff001fee1d = t434;
    *(uint8_t*)0x7fff001fee1c = t435;
    *(uint8_t*)0x7fff001fee1b = t436;
    *(uint8_t*)0x7fff001fee1a = t437;
    *(uint8_t*)0x7fff001fee19 = t438;
    *(uint64_t*)0x7fff001fee18 = v4881;

    // 0x14104140b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xb8;

    // 0x14104141b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5139;

    // 0x141041468: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8139712ec347ab85;

    // 0x1410414aa: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0xf7;
    *(uint8_t*)0x7fff001fed45 = 0xed;
    *(uint8_t*)0x7fff001fed44 = 0x39;
    *(uint8_t*)0x7fff001fed43 = 0xd0;
    *(uint8_t*)0x7fff001fed42 = 0x3e;
    *(uint8_t*)0x7fff001fed41 = 0x4f;
    *(uint64_t*)0x7fff001fed40 = v5304;

    // 0x1410415ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf03974e05e85688e;

    // 0x1410415f8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xf3;
    *(uint8_t*)0x7fff001fee16 = 0x7f;
    *(uint8_t*)0x7fff001fee15 = 0xf6;
    *(uint8_t*)0x7fff001fee14 = 0xe7;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0x20;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v5704;

    // 0x14104163c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5686;

    // 0x141041646: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v5825;

    // 0x141041728: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5246;

    // 0x141041736: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t446;
    *(uint8_t*)0x7fff001fedee = t447;
    *(uint8_t*)0x7fff001feded = t448;
    *(uint8_t*)0x7fff001fedec = t449;
    *(uint8_t*)0x7fff001fedeb = t450;
    *(uint8_t*)0x7fff001fedea = t451;
    *(uint8_t*)0x7fff001fede9 = t452;
    *(uint64_t*)0x7fff001fede8 = v6117;

    // 0x1410417c3: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6095;

    // 0x1410417d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v6340;

    // 0x14104189e: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t460;
    *(uint8_t*)0x7fff001fee06 = t461;
    *(uint8_t*)0x7fff001fee05 = t462;
    *(uint8_t*)0x7fff001fee04 = t463;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v6566;

    // 0x1410418a5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t464;
    *(uint8_t*)0x7fff001fedd6 = t465;
    *(uint8_t*)0x7fff001fedd5 = t466;
    *(uint8_t*)0x7fff001fedd4 = t467;
    *(uint8_t*)0x7fff001fedd3 = t468;
    *(uint8_t*)0x7fff001fedd2 = t469;
    *(uint8_t*)0x7fff001fedd1 = t470;
    *(uint64_t*)0x7fff001fedd0 = v6596;

    // 0x1410418e7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t471;
    *(uint8_t*)0x7fff001fee0e = t472;
    *(uint8_t*)0x7fff001fee0d = t473;
    *(uint8_t*)0x7fff001fee0c = t474;
    *(uint8_t*)0x7fff001fee0b = t475;
    *(uint8_t*)0x7fff001fee0a = t476;
    *(uint8_t*)0x7fff001fee09 = t477;
    *(uint64_t*)0x7fff001fee08 = v6685;

    // 0x1410418ee: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6704;

    // 0x1410418f8: movzx ecx, al
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x141041901: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t480;
    *(uint8_t*)0x7fff001fedce = t481;
    *(uint8_t*)0x7fff001fedcd = t482;
    *(uint8_t*)0x7fff001fedcc = t483;
    *(uint8_t*)0x7fff001fedcb = t484;
    *(uint8_t*)0x7fff001fedca = t485;
    *(uint8_t*)0x7fff001fedc9 = t486;
    *(uint64_t*)0x7fff001fedc8 = v6742;

    // 0x141041928: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v6776;

    // 0x14104199f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419a6: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419e1: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419e8: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410419fe: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041a0c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041a2a: mov qword ptr [rdi + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x89;
    *(uint64_t*)0x7fff001ff008 = v7106;

    // 0x141041b4d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t494;
    *(uint8_t*)0x7fff001fedae = t495;
    *(uint8_t*)0x7fff001fedad = t496;
    *(uint8_t*)0x7fff001fedac = t497;
    *(uint8_t*)0x7fff001fedab = t498;
    *(uint8_t*)0x7fff001fedaa = t499;
    *(uint8_t*)0x7fff001feda9 = t500;
    *(uint64_t*)0x7fff001feda8 = v7453;

    // 0x141041bdd: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041bfd: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041c0e: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v7651;

    // 0x141041c16: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7664;

    // 0x141041c1f: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v7677;

    // 0x141041c28: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t522;
    *(uint8_t*)0x7fff001fee8e = t523;
    *(uint8_t*)0x7fff001fee8d = t524;
    *(uint8_t*)0x7fff001fee8c = t525;
    *(uint8_t*)0x7fff001fee8b = t526;
    *(uint8_t*)0x7fff001fee8a = t527;
    *(uint8_t*)0x7fff001fee89 = t528;
    *(uint64_t*)0x7fff001fee88 = v7690;

    // 0x141041c31: mov qword ptr [r12 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t529;
    *(uint8_t*)0x7fff001feece = t530;
    *(uint8_t*)0x7fff001feecd = t531;
    *(uint8_t*)0x7fff001feecc = t532;
    *(uint8_t*)0x7fff001feecb = t533;
    *(uint8_t*)0x7fff001feeca = t534;
    *(uint8_t*)0x7fff001feec9 = t535;
    *(uint64_t*)0x7fff001feec8 = v7703;

    // 0x141041c3d: mov qword ptr [r12 + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t536;
    *(uint8_t*)0x7fff001feeee = t537;
    *(uint8_t*)0x7fff001feeed = t538;
    *(uint8_t*)0x7fff001feeec = t539;
    *(uint8_t*)0x7fff001feeeb = t540;
    *(uint8_t*)0x7fff001feeea = t541;
    *(uint8_t*)0x7fff001feee9 = t542;
    *(uint64_t*)0x7fff001feee8 = v7716;

    // 0x141041c45: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t543;
    *(uint8_t*)0x7fff001fef2e = t544;
    *(uint8_t*)0x7fff001fef2d = t545;
    *(uint8_t*)0x7fff001fef2c = t546;
    *(uint8_t*)0x7fff001fef2b = t547;
    *(uint8_t*)0x7fff001fef2a = t548;
    *(uint8_t*)0x7fff001fef29 = t549;
    *(uint64_t*)0x7fff001fef28 = v7326;

    // 0x141041c4d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t550;
    *(uint8_t*)0x7fff001fef3e = t551;
    *(uint8_t*)0x7fff001fef3d = t552;
    *(uint8_t*)0x7fff001fef3c = t553;
    *(uint8_t*)0x7fff001fef3b = t554;
    *(uint8_t*)0x7fff001fef3a = t555;
    *(uint8_t*)0x7fff001fef39 = t556;
    *(uint64_t*)0x7fff001fef38 = v7407;

    // 0x141041c55: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v7433;

    // 0x141041c64: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v7762;

    // 0x141041c6c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
    *(uint64_t*)0x7fff001fef98 = v7515;

    // 0x141041c77: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141041ce8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v7933;

    // 0x141041d86: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v8096;

    // 0x141041df3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v8205;

    // 0x141041e49: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v8286;

    // 0x141041e7f: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v8341;

    // 0x1403b65d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403b65d8;

    // 0x1403b65e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403b65e4;

    // 0x1401b8903: push r15
    *(uint8_t*)0x7fff001feff7 = t613;
    *(uint8_t*)0x7fff001feff6 = t614;
    *(uint8_t*)0x7fff001feff5 = t615;
    *(uint8_t*)0x7fff001feff4 = t616;
    *(uint8_t*)0x7fff001feff3 = t617;
    *(uint8_t*)0x7fff001feff2 = t618;
    *(uint8_t*)0x7fff001feff1 = t619;
    *(uint64_t*)0x7fff001feff0 = v8634;

    // 0x1401b8905: push r14
    *(uint8_t*)0x7fff001fefef = t620;
    *(uint8_t*)0x7fff001fefee = t621;
    *(uint8_t*)0x7fff001fefed = t622;
    *(uint8_t*)0x7fff001fefec = t623;
    *(uint8_t*)0x7fff001fefeb = t624;
    *(uint8_t*)0x7fff001fefea = t625;
    *(uint8_t*)0x7fff001fefe9 = t626;
    *(uint64_t*)0x7fff001fefe8 = v8610;

    // 0x1401b8907: push r13
    *(uint8_t*)0x7fff001fefe7 = t627;
    *(uint8_t*)0x7fff001fefe6 = t628;
    *(uint8_t*)0x7fff001fefe5 = t629;
    *(uint8_t*)0x7fff001fefe4 = t630;
    *(uint8_t*)0x7fff001fefe3 = t631;
    *(uint8_t*)0x7fff001fefe2 = t632;
    *(uint8_t*)0x7fff001fefe1 = t633;
    *(uint64_t*)0x7fff001fefe0 = v8632;

    // 0x1401b8909: push r12
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v8608;

    // 0x1401b890b: push rsi
    *(uint8_t*)0x7fff001fefd7 = t641;
    *(uint8_t*)0x7fff001fefd6 = t642;
    *(uint8_t*)0x7fff001fefd5 = t643;
    *(uint8_t*)0x7fff001fefd4 = t644;
    *(uint8_t*)0x7fff001fefd3 = t645;
    *(uint8_t*)0x7fff001fefd2 = t646;
    *(uint8_t*)0x7fff001fefd1 = t647;
    *(uint64_t*)0x7fff001fefd0 = v8618;

    // 0x1401b890c: push rdi
    *(uint8_t*)0x7fff001fefcf = t648;
    *(uint8_t*)0x7fff001fefce = t649;
    *(uint8_t*)0x7fff001fefcd = t650;
    *(uint8_t*)0x7fff001fefcc = t651;
    *(uint8_t*)0x7fff001fefcb = t652;
    *(uint8_t*)0x7fff001fefca = t653;
    *(uint8_t*)0x7fff001fefc9 = t654;
    *(uint64_t*)0x7fff001fefc8 = v8650;

    // 0x1401b890d: push rbp
    *(uint8_t*)0x7fff001fefc7 = t655;
    *(uint8_t*)0x7fff001fefc6 = t656;
    *(uint8_t*)0x7fff001fefc5 = t657;
    *(uint8_t*)0x7fff001fefc4 = t658;
    *(uint8_t*)0x7fff001fefc3 = t659;
    *(uint8_t*)0x7fff001fefc2 = t660;
    *(uint8_t*)0x7fff001fefc1 = t661;
    *(uint64_t*)0x7fff001fefc0 = v8640;

    // 0x1401b890e: push rbx
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v8648;

    // 0x1401b8938: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefa7 = t669;
    *(uint8_t*)0x7fff001fefa6 = t670;
    *(uint8_t*)0x7fff001fefa5 = t671;
    *(uint8_t*)0x7fff001fefa4 = t672;
    *(uint8_t*)0x7fff001fefa3 = t673;
    *(uint8_t*)0x7fff001fefa2 = t674;
    *(uint8_t*)0x7fff001fefa1 = t675;
    *(uint64_t*)0x7fff001fefa0 = v8654;

    // 0x1401b893d: test rdx, rdx
    *(bytes<0>*)<sym> = v8654;

    // 0x1401b89bb: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = t676;
    *(uint8_t*)0x7fff001fefb6 = t677;
    *(uint8_t*)0x7fff001fefb5 = t678;
    *(uint8_t*)0x7fff001fefb4 = t679;
    *(uint8_t*)0x7fff001fefb3 = t680;
    *(uint8_t*)0x7fff001fefb2 = t681;
    *(uint8_t*)0x7fff001fefb1 = t682;
    *(uint64_t*)0x7fff001fefb0 = v8628;

    // 0x1401b89e1: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x1b;
    *(uint8_t*)0x7fff001fef79 = 0x89;
    *(uint64_t*)0x7fff001fef78 = 0x1401b89e3;

    // 0x7fe14aee19c380d5: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t683;
    *(uint8_t*)0x7fe14aee19c380d5 = t683;

    // 0x7fe14aee19c380d7: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t684;
    *(uint8_t*)0x7fe14aee19c380d5 = t684;

    // 0x7fe14aee19c380d9: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t685;
    *(uint8_t*)0x7fe14aee19c380d5 = t685;

    // 0x7fe14aee19c380db: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t686;
    *(uint8_t*)0x7fe14aee19c380d5 = t686;

    // 0x7fe14aee19c380dd: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t687;
    *(uint8_t*)0x7fe14aee19c380d5 = t687;

    // 0x7fe14aee19c380df: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t688;
    *(uint8_t*)0x7fe14aee19c380d5 = t688;

    // 0x7fe14aee19c380e1: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t689;
    *(uint8_t*)0x7fe14aee19c380d5 = t689;

    // 0x7fe14aee19c380e3: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t690;
    *(uint8_t*)0x7fe14aee19c380d5 = t690;

    // 0x7fe14aee19c380e5: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t691;
    *(uint8_t*)0x7fe14aee19c380d5 = t691;

    // 0x7fe14aee19c380e7: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t692;
    *(uint8_t*)0x7fe14aee19c380d5 = t692;

    // 0x7fe14aee19c380e9: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t693;
    *(uint8_t*)0x7fe14aee19c380d5 = t693;

    // 0x7fe14aee19c380eb: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t694;
    *(uint8_t*)0x7fe14aee19c380d5 = t694;

    // 0x7fe14aee19c380ed: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t695;
    *(uint8_t*)0x7fe14aee19c380d5 = t695;

    // 0x7fe14aee19c380ef: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t696;
    *(uint8_t*)0x7fe14aee19c380d5 = t696;

    // 0x7fe14aee19c380f1: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t697;
    *(uint8_t*)0x7fe14aee19c380d5 = t697;

    // 0x7fe14aee19c380f3: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t698;
    *(uint8_t*)0x7fe14aee19c380d5 = t698;

    // 0x7fe14aee19c380f5: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t699;
    *(uint8_t*)0x7fe14aee19c380d5 = t699;

    // 0x7fe14aee19c380f7: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t700;
    *(uint8_t*)0x7fe14aee19c380d5 = t700;

    // 0x7fe14aee19c380f9: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t701;
    *(uint8_t*)0x7fe14aee19c380d5 = t701;

    // 0x7fe14aee19c380fb: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t702;
    *(uint8_t*)0x7fe14aee19c380d5 = t702;

    // 0x7fe14aee19c380fd: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t703;
    *(uint8_t*)0x7fe14aee19c380d5 = t703;

    // 0x7fe14aee19c380ff: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t704;
    *(uint8_t*)0x7fe14aee19c380d5 = t704;

    // 0x7fe14aee19c38101: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t705;
    *(uint8_t*)0x7fe14aee19c380d5 = t705;

    // 0x7fe14aee19c38103: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t706;
    *(uint8_t*)0x7fe14aee19c380d5 = t706;

    // 0x7fe14aee19c38105: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t707;
    *(uint8_t*)0x7fe14aee19c380d5 = t707;

    // 0x7fe14aee19c38107: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t708;
    *(uint8_t*)0x7fe14aee19c380d5 = t708;

    // 0x7fe14aee19c38109: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t709;
    *(uint8_t*)0x7fe14aee19c380d5 = t709;

    // 0x7fe14aee19c3810b: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t710;
    *(uint8_t*)0x7fe14aee19c380d5 = t710;

    // 0x7fe14aee19c3810d: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t711;
    *(uint8_t*)0x7fe14aee19c380d5 = t711;

    // 0x7fe14aee19c3810f: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t712;
    *(uint8_t*)0x7fe14aee19c380d5 = t712;

    // 0x7fe14aee19c38111: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t713;
    *(uint8_t*)0x7fe14aee19c380d5 = t713;

    // 0x7fe14aee19c38113: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t714;
    *(uint8_t*)0x7fe14aee19c380d5 = t714;

    // 0x7fe14aee19c38115: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t715;
    *(uint8_t*)0x7fe14aee19c380d5 = t715;

    // 0x7fe14aee19c38117: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t716;
    *(uint8_t*)0x7fe14aee19c380d5 = t716;

    // 0x7fe14aee19c38119: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t717;
    *(uint8_t*)0x7fe14aee19c380d5 = t717;

    // 0x7fe14aee19c3811b: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t718;
    *(uint8_t*)0x7fe14aee19c380d5 = t718;

    // 0x7fe14aee19c3811d: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t719;
    *(uint8_t*)0x7fe14aee19c380d5 = t719;

    // 0x7fe14aee19c3811f: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t720;
    *(uint8_t*)0x7fe14aee19c380d5 = t720;

    // 0x7fe14aee19c38121: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t721;
    *(uint8_t*)0x7fe14aee19c380d5 = t721;

    // 0x7fe14aee19c38123: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t722;
    *(uint8_t*)0x7fe14aee19c380d5 = t722;

    // 0x7fe14aee19c38125: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t723;
    *(uint8_t*)0x7fe14aee19c380d5 = t723;

    // 0x7fe14aee19c38127: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t724;
    *(uint8_t*)0x7fe14aee19c380d5 = t724;

    // 0x7fe14aee19c38129: add byte ptr [rax], al
    *(uint8_t*)0x7fe14aee19c380d5 = t725;
    *(uint8_t*)0x7fe14aee19c380d5 = t725;
```
