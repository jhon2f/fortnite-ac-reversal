# Devirtualized pseudocode — chain driver_1403fba30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fba30` |
| seed | `0x8e48311025044cf0` |
| insns_emulated | `3775` |
| expected_insns | `1144` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922f90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1061 |
| raw mem_writes | 6504 |
| stmts after lifting | 2511 |
| constant-only writes before fold | 1362 |
| constant-only writes after fold  | 1362 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 740 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x14017994c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922f92
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3653)
    t2 = zext<?>(v3656)
    t3 = (v3664 >> 0x1e)
    t4 = concat(0x0, ((v3693 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3701)
    t6 = (v3710 << 0x1e)
    t7 = (v3657 | v3712)
    t8 = (v3726 >> 0x3c)
    t9 = concat(extract<63:8>(v3702), ((v3740 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v3693 == 1) ? 0x1 : 0x0) & ((v3740 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v3693 == 1) ? 0x1 : 0x0) & ((v3740 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3728)))
   t12 = (v3759 & v3719)
   t13 = zext<?>(v3769)
   t14 = (v3770 << 0x3c)
   t15 = (v3761 | v3772)
   t16 = (v3874 - v3779)
   t17 = concat(extract<63:8>(v5711), 0x0)
   t18 = (v6036 ^ v6032)
   t19 = (v6038 * v6032)
   t20 = (v6049 >> 0x3c)
   t21 = (v6058 >> 0x20)
   t22 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t23 = (v6067 ^ v6045)
   t24 = (v6086 * v6032)
   t25 = (v6099 ^ v6097)
   t26 = (v6101 * v6097)
   t27 = (v6112 >> 0x3c)
   t28 = (v6121 >> 0x20)
   t29 = (v6123 >> (zext<64>(extract<7:0>(v6114)) & 0x3f))
   t30 = (v6130 ^ v6108)
   t31 = (v6137 * v6097)
   t32 = (v6144 ^ v6093)
   t33 = (v6209 ^ v6207)
   t34 = (v6211 * v6207)
   t35 = (v6222 >> 0x3c)
   t36 = (v6231 >> 0x20)
   t37 = (v6233 >> (zext<64>(extract<7:0>(v6224)) & 0x3f))
   t38 = (v6240 ^ v6218)
   t39 = (v6262 * v6207)
   t40 = (v6269 ^ v6093)
   t41 = concat(0xd98ce3f6561926, ((v6288 == 1) ? 0x1 : 0x0))
   t42 = (v6298 ^ v6296)
   t43 = (v6300 * v6296)
   t44 = (v6311 >> 0x3c)
   t45 = (v6320 >> 0x20)
   t46 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
   t47 = (v6329 ^ v6307)
   t48 = (v6353 * v6296)
   t49 = (v6360 ^ v6093)
   t50 = concat(0x0, ((v6379 == 1) ? 0x1 : 0x0))
   t51 = (v6389 ^ v6387)
   t52 = (v6391 * v6387)
   t53 = (v6402 >> 0x3c)
   t54 = (v6411 >> 0x20)
   t55 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
   t56 = (v6420 ^ v6398)
   t57 = (v6427 * v6387)
   t58 = (v6434 ^ v6093)
   t59 = (v6438 - v6078)
   t60 = (v6445 - v6182)
   t61 = (v6461 + v6453)
   t62 = (v6475 ^ v6471)
   t63 = (v6477 * v6471)
   t64 = (v6488 >> 0x3c)
   t65 = (v6497 >> 0x20)
   t66 = (v6499 >> (zext<64>(extract<7:0>(v6490)) & 0x3f))
   t67 = (v6506 ^ v6484)
   t68 = (v6522 ^ v6520)
   t69 = (v6524 * v6520)
   t70 = (v6535 >> 0x3c)
   t71 = (v6544 >> 0x20)
   t72 = (v6546 >> (zext<64>(extract<7:0>(v6537)) & 0x3f))
   t73 = (v6513 * v6471)
   t74 = (v6553 ^ v6531)
   t75 = (v6564 * v6520)
   t76 = (v6560 ^ v6571)
   t77 = (v6584 ^ v6582)
   t78 = (v6588 * v6582)
   t79 = (v6599 >> 0x3c)
   t80 = (v6608 >> 0x20)
   t81 = (v6610 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
   t82 = (v6624 ^ v6575)
   t83 = (v6617 ^ v6595)
   t84 = (v6633 * v6582)
   t85 = (v6640 ^ v6571)
   t86 = (v6651 ^ v6644)
   t87 = zext<?>(v6660)
   t88 = concat(extract<63:8>(v6661), (((v6288 == 1) ? 0x1 : 0x0) & ((v6201 == 1) ? 0x1 : 0x0)))
   t89 = concat(extract<63:8>(v6661), ((((v6288 == 1) ? 0x1 : 0x0) & ((v6201 == 1) ? 0x1 : 0x0)) & ((v6379 == 1) ? 0x1 : 0x0)))
   t90 = zext<?>(v6678)
   t91 = zext<?>(v6681)
   t92 = (v6463 * v6682)
   t93 = (v6182 + v6700)
   t94 = (v6717 + v6078)
   t95 = (v6727 - v6719)
   t96 = (v6653 | v6626)
   t97 = concat(0x8052bc, ((v6759 == 1) ? 0x1 : 0x0))
   t98 = (v6765 ^ v6763)
   t99 = (v6767 * v6763)
  t100 = (v6778 >> 0x3c)
  t101 = (v6787 >> 0x20)
  t102 = (v6789 >> (zext<64>(extract<7:0>(v6780)) & 0x3f))
  t103 = (v6796 ^ v6774)
  t104 = (v6803 * v6763)
  t105 = concat(0x8052bc, (((v6759 == 1) ? 0x1 : 0x0) & 0x1))
  t106 = (v6810 ^ v6571)
  t107 = concat(0x0, ((v6843 == 1) ? 0x1 : 0x0))
  t108 = (v6851 ^ v6849)
  t109 = (v6853 * v6849)
  t110 = (v6864 >> 0x3c)
  t111 = (v6873 >> 0x20)
  t112 = (v6875 >> (zext<64>(extract<7:0>(v6866)) & 0x3f))
  t113 = (v6882 ^ v6860)
  t114 = (v6889 * v6849)
  t115 = (v6896 ^ v6571)
  t116 = (v6918 - v6078)
  t117 = (v6920 - v6182)
  t118 = (v6928 - v6700)
  t119 = (v6936 - v6750)
  t120 = (v6952 + v6944)
  t121 = zext<?>(v6963)
  t122 = zext<?>(v6966)
  t123 = (v6719 + v3404)
  t124 = (v6985 + v6750)
  t125 = (v7001 + v6993)
  t126 = (v6954 * v6967)
  t127 = (v7003 + v7011)
  t128 = (v7049 * v7045)
  t129 = (v7051 - v7038)
  t130 = (v7055 + v7063)
  t131 = (v7075 + v7038)
  t132 = (v7063 - v7079)
  t133 = (v7087 + v7095)
  t134 = (v7045 * v7095)
  t135 = (v7103 + v7087)
  t136 = (v7107 - v7099)
  t137 = (v7129 - v7079)
  t138 = (v7136 - v7099)
  t139 = (v7160 + v7152)
  t140 = (v7181 - v7079)
  t141 = (v7183 + v7172)
  t142 = (v7087 + v7047)
  t143 = (v7205 - v7099)
  t144 = (v7221 - v7201)
  t145 = (v7229 * v7237)
  t146 = (v7191 - v7099)
  t147 = (v7251 - v7201)
  t148 = (v7259 - v7239)
  t149 = (v7275 + v7267)
  t150 = (v7293 - v7079)
  t151 = (v7297 - v7099)
  t152 = (v7313 - v7201)
  t153 = (v7321 - v7239)
  t154 = (v7329 - v7287)
  t155 = (v7345 + v7337)
  t156 = (v7099 + v7079)
  t157 = (v7363 + v7201)
  t158 = (v7371 + v7239)
  t159 = (v7379 + v7287)
  t160 = (v7395 + v7387)
  t161 = (v7347 * v7405)
  t162 = (v7397 + v7407)
  t163 = (v7454 - v7456)
  t164 = (v7458 - v7447)
  t165 = (v7474 + v7466)
  t166 = (v7405 | v7285)
  t167 = (v7527 | v7502)
  t168 = (v7534 | v7237)
  t169 = (v7476 * v7543)
  t170 = (v7494 + v7550)
  t171 = (v7577 - v7579)
  t172 = (v7614 | v7607)
  t173 = (v7581 * v7627)
  t174 = (v7634 + v7579)
  t175 = (v7659 - v7657)
  t176 = (v7661 * v7627)
  t177 = (v7669 + v7657)
  t178 = (v7696 * v7543)
  t179 = (v7729 * v7543)
  t180 = (v7777 * v7759)
  t181 = (v7769 - v7779)
  t182 = (v7783 + v5318)
  t183 = (v7759 - v7779)
  t184 = (v7779 + v5010)
  t185 = (v7799 - v7815)
  t186 = (v7807 + v7815)
  t187 = (v7819 * v7835)
  t188 = (v7827 + v7837)
  t189 = concat(extract<63:8>(v7815), 0xfa)
  t190 = concat(extract<63:8>(v7871), 0xfa)
  t191 = (v7869 - v7875)
  t192 = (v7892 | v7541)
  t193 = (v7899 | v7237)
  t194 = (v7906 * v7877)
  t195 = (v7913 + v7875)
  t196 = (v7947 - v7940)
  t197 = (v7957 + v7949)
  t198 = (v7959 * v7543)
  t199 = (v7973 + v7967)
  t200 = concat(0x0, ((v6288 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, (((v6288 == 1) ? 0x1 : 0x0) & ((v6379 == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((v6288 == 1) ? 0x1 : 0x0) & ((v6379 == 1) ? 0x1 : 0x0)) & ((v6201 == 1) ? 0x1 : 0x0)))
  t203 = zext<?>(v8127)
  t204 = zext<?>(v8130)
  t205 = zext<?>(v8138)
  t206 = zext<?>(v8146)
  t207 = (v8147 * v8013)
  t208 = extract<127:64>((zext<?>(v8147) * 0xd60a24032d2e6f06))
  t209 = (v8158 + v3352)
  t210 = ((v8163 + v3371) + zext<?>(v8173))
  t211 = (v8310 - v8308)
  t212 = (v8308 + v8320)
  t213 = (v8332 - v8324)
  t214 = (v8301 - v8324)
  t215 = (v8346 - v8342)
  t216 = (v8362 + v8354)
  t217 = (v8342 + v8374)
  t218 = (v8342 + v8320)
  t219 = (v8312 - v8380)
  t220 = (v8388 - v8374)
  t221 = (v8324 + v8378)
  t222 = (v8412 - v8378)
  t223 = (v8396 * v8422)
  t224 = (v8404 + v8424)
  t225 = (v8414 - v8424)
  t226 = (v8436 * v7541)
  t227 = (v8444 + v8428)
  t228 = (v8491 * v8509)
  t229 = (v8501 + v8511)
  t230 = (v8536 + v6900)
  t231 = (v8593 * v8422)
  t232 = (v8585 - v8601)
  t233 = (v8613 + v8605)
  t234 = (v8605 - v8623)
  t235 = (v8635 + v8627)
  t236 = (v8637 * v8509)
  t237 = (v8673 + v8601)
  t238 = (v8681 + v8623)
  t239 = (v8689 + v8645)
  t240 = (v8705 + v8697)
  t241 = (v8707 + v7015)
  t242 = zext<?>(v8803)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v3417)
  t328 = extract<55:48>(v3417)
  t329 = extract<47:40>(v3417)
  t330 = extract<39:32>(v3417)
  t331 = extract<31:24>(v3417)
  t332 = extract<23:16>(v3417)
  t333 = extract<15:8>(v3417)
  t334 = extract<63:56>(v3430)
  t335 = extract<55:48>(v3430)
  t336 = extract<47:40>(v3430)
  t337 = extract<39:32>(v3430)
  t338 = extract<31:24>(v3430)
  t339 = extract<23:16>(v3430)
  t340 = extract<15:8>(v3430)
  t341 = extract<63:56>(v3456)
  t342 = extract<55:48>(v3456)
  t343 = extract<47:40>(v3456)
  t344 = extract<39:32>(v3456)
  t345 = extract<31:24>(v3456)
  t346 = extract<23:16>(v3456)
  t347 = extract<15:8>(v3456)
  t348 = extract<63:56>(v3469)
  t349 = extract<55:48>(v3469)
  t350 = extract<47:40>(v3469)
  t351 = extract<39:32>(v3469)
  t352 = extract<31:24>(v3469)
  t353 = extract<23:16>(v3469)
  t354 = extract<15:8>(v3469)
  t355 = extract<63:56>(v3497)
  t356 = extract<55:48>(v3497)
  t357 = extract<47:40>(v3497)
  t358 = extract<39:32>(v3497)
  t359 = extract<31:24>(v3497)
  t360 = extract<23:16>(v3497)
  t361 = extract<15:8>(v3497)
  t362 = extract<63:56>(v3512)
  t363 = extract<55:48>(v3512)
  t364 = extract<47:40>(v3512)
  t365 = extract<39:32>(v3512)
  t366 = extract<31:24>(v3512)
  t367 = extract<23:16>(v3512)
  t368 = extract<15:8>(v3512)
  t369 = extract<63:56>(v3525)
  t370 = extract<55:48>(v3525)
  t371 = extract<47:40>(v3525)
  t372 = extract<39:32>(v3525)
  t373 = extract<31:24>(v3525)
  t374 = extract<23:16>(v3525)
  t375 = extract<15:8>(v3525)
  t376 = extract<63:56>(v3566)
  t377 = extract<55:48>(v3566)
  t378 = extract<47:40>(v3566)
  t379 = extract<39:32>(v3566)
  t380 = extract<31:24>(v3566)
  t381 = extract<23:16>(v3566)
  t382 = extract<15:8>(v3566)
  t383 = extract<31:0>((0x18 + v3538))
  t384 = (v3653 & 0x3fffffff)
  t385 = extract<63:56>(v3538)
  t386 = extract<55:48>(v3538)
  t387 = extract<47:40>(v3538)
  t388 = extract<39:32>(v3538)
  t389 = extract<31:24>(v3538)
  t390 = extract<23:16>(v3538)
  t391 = extract<15:8>(v3538)
  t392 = (v3656 - 0x18)
  t393 = (extract<31:0>(v3677) + extract<31:0>(v3699))
  t394 = (v3701 & 0x3fffffff)
  t395 = ((((v3693 == 1) ? 0x1 : 0x0) & ((v3740 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3728))
  t396 = zext<?>(v3768)
  t397 = extract<63:56>(v3510)
  t398 = extract<55:48>(v3510)
  t399 = extract<47:40>(v3510)
  t400 = extract<39:32>(v3510)
  t401 = extract<31:24>(v3510)
  t402 = extract<23:16>(v3510)
  t403 = extract<15:8>(v3510)
  t404 = extract<63:56>(v4062)
  t405 = extract<55:48>(v4062)
  t406 = extract<47:40>(v4062)
  t407 = extract<39:32>(v4062)
  t408 = extract<31:24>(v4062)
  t409 = extract<23:16>(v4062)
  t410 = extract<15:8>(v4062)
  t411 = extract<63:56>(v5288)
  t412 = extract<55:48>(v5288)
  t413 = extract<47:40>(v5288)
  t414 = extract<39:32>(v5288)
  t415 = extract<31:24>(v5288)
  t416 = extract<23:16>(v5288)
  t417 = extract<15:8>(v5288)
  t418 = extract<63:56>(v5711)
  t419 = extract<55:48>(v5711)
  t420 = extract<47:40>(v5711)
  t421 = extract<39:32>(v5711)
  t422 = extract<31:24>(v5711)
  t423 = extract<23:16>(v5711)
  t424 = extract<15:8>(v5711)
  t425 = extract<63:56>(v5804)
  t426 = extract<55:48>(v5804)
  t427 = extract<47:40>(v5804)
  t428 = extract<39:32>(v5804)
  t429 = extract<31:24>(v5804)
  t430 = extract<23:16>(v5804)
  t431 = extract<15:8>(v5804)
  t432 = extract<63:56>(v5921)
  t433 = extract<55:48>(v5921)
  t434 = extract<47:40>(v5921)
  t435 = extract<39:32>(v5921)
  t436 = extract<31:24>(v5921)
  t437 = extract<23:16>(v5921)
  t438 = extract<15:8>(v5921)
  t439 = (v6186 - v6193)
  t440 = (v6273 - v6280)
  t441 = ((v6288 == 1) ? 0x1 : 0x0)
  t442 = (v6364 - v6371)
  t443 = ((v6379 == 1) ? 0x1 : 0x0)
  t444 = extract<31:0>(v6290)
  t445 = ((((v6288 == 1) ? 0x1 : 0x0) & ((v6201 == 1) ? 0x1 : 0x0)) & ((v6379 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v6677)
  t447 = (v6678 & 0x1)
  t448 = extract<63:56>(v6682)
  t449 = extract<55:48>(v6682)
  t450 = extract<47:40>(v6682)
  t451 = extract<39:32>(v6682)
  t452 = extract<31:24>(v6681)
  t453 = extract<23:16>(v6681)
  t454 = extract<15:8>(v6681)
  t455 = (v6821 - v6828)
  t456 = extract<63:56>(v6900)
  t457 = extract<55:48>(v6900)
  t458 = extract<47:40>(v6900)
  t459 = extract<39:32>(v6900)
  t460 = extract<31:24>(v6900)
  t461 = extract<23:16>(v6900)
  t462 = extract<15:8>(v6900)
  t463 = (((v6759 == 1) ? 0x1 : 0x0) & 0x1)
  t464 = zext<?>(v6962)
  t465 = (extract<31:0>(v6847) & v6963)
  t466 = extract<63:56>(v6967)
  t467 = extract<55:48>(v6967)
  t468 = extract<47:40>(v6967)
  t469 = extract<39:32>(v6967)
  t470 = extract<31:24>(v6966)
  t471 = extract<23:16>(v6966)
  t472 = extract<15:8>(v6966)
  t473 = extract<63:56>(v7015)
  t474 = extract<55:48>(v7015)
  t475 = extract<47:40>(v7015)
  t476 = extract<39:32>(v7015)
  t477 = extract<31:24>(v7015)
  t478 = extract<23:16>(v7015)
  t479 = extract<15:8>(v7015)
  t480 = extract<63:56>(v7421)
  t481 = extract<55:48>(v7421)
  t482 = extract<47:40>(v7421)
  t483 = extract<39:32>(v7421)
  t484 = extract<31:24>(v7421)
  t485 = extract<23:16>(v7421)
  t486 = extract<15:8>(v7421)
  t487 = extract<63:56>(v7411)
  t488 = extract<55:48>(v7411)
  t489 = extract<47:40>(v7411)
  t490 = extract<39:32>(v7411)
  t491 = extract<31:24>(v7411)
  t492 = extract<23:16>(v7411)
  t493 = extract<15:8>(v7411)
  t494 = extract<63:56>(v7554)
  t495 = extract<55:48>(v7554)
  t496 = extract<47:40>(v7554)
  t497 = extract<39:32>(v7554)
  t498 = extract<31:24>(v7554)
  t499 = extract<23:16>(v7554)
  t500 = extract<15:8>(v7554)
  t501 = extract<63:56>(v7541)
  t502 = extract<55:48>(v7541)
  t503 = extract<47:40>(v7541)
  t504 = extract<39:32>(v7541)
  t505 = extract<31:24>(v7541)
  t506 = extract<23:16>(v7541)
  t507 = extract<15:8>(v7541)
  t508 = extract<63:56>(v7638)
  t509 = extract<55:48>(v7638)
  t510 = extract<47:40>(v7638)
  t511 = extract<39:32>(v7638)
  t512 = extract<31:24>(v7638)
  t513 = extract<23:16>(v7638)
  t514 = extract<15:8>(v7638)
  t515 = extract<63:56>(v7673)
  t516 = extract<55:48>(v7673)
  t517 = extract<47:40>(v7673)
  t518 = extract<39:32>(v7673)
  t519 = extract<31:24>(v7673)
  t520 = extract<23:16>(v7673)
  t521 = extract<15:8>(v7673)
  t522 = extract<63:56>(v7708)
  t523 = extract<55:48>(v7708)
  t524 = extract<47:40>(v7708)
  t525 = extract<39:32>(v7708)
  t526 = extract<31:24>(v7708)
  t527 = extract<23:16>(v7708)
  t528 = extract<15:8>(v7708)
  t529 = extract<63:56>(v7841)
  t530 = extract<55:48>(v7841)
  t531 = extract<47:40>(v7841)
  t532 = extract<39:32>(v7841)
  t533 = extract<31:24>(v7841)
  t534 = extract<23:16>(v7841)
  t535 = extract<15:8>(v7841)
  t536 = extract<63:56>(v7917)
  t537 = extract<55:48>(v7917)
  t538 = extract<47:40>(v7917)
  t539 = extract<39:32>(v7917)
  t540 = extract<31:24>(v7917)
  t541 = extract<23:16>(v7917)
  t542 = extract<15:8>(v7917)
  t543 = extract<63:56>(v7981)
  t544 = extract<55:48>(v7981)
  t545 = extract<47:40>(v7981)
  t546 = extract<39:32>(v7981)
  t547 = extract<31:24>(v7981)
  t548 = extract<23:16>(v7981)
  t549 = extract<15:8>(v7981)
  t550 = ((((v6288 == 1) ? 0x1 : 0x0) & ((v6379 == 1) ? 0x1 : 0x0)) & ((v6201 == 1) ? 0x1 : 0x0))
  t551 = zext<?>(v8126)
  t552 = (v8127 & 0x1)
  t553 = (v8130 | v6966)
  t554 = (v8138 | 0x1)
  t555 = extract<63:56>(v7741)
  t556 = extract<55:48>(v7741)
  t557 = extract<47:40>(v7741)
  t558 = extract<39:32>(v7741)
  t559 = extract<31:24>(v7741)
  t560 = extract<23:16>(v7741)
  t561 = extract<15:8>(v7741)
  t562 = extract<63:56>(v8179)
  t563 = extract<55:48>(v8179)
  t564 = extract<47:40>(v8179)
  t565 = extract<39:32>(v8179)
  t566 = extract<31:24>(v8179)
  t567 = extract<23:16>(v8179)
  t568 = extract<15:8>(v8179)
  t569 = extract<63:56>(v8171)
  t570 = extract<55:48>(v8171)
  t571 = extract<47:40>(v8171)
  t572 = extract<39:32>(v8171)
  t573 = extract<31:24>(v8171)
  t574 = extract<23:16>(v8171)
  t575 = extract<15:8>(v8171)
  t576 = extract<63:56>(v8448)
  t577 = extract<55:48>(v8448)
  t578 = extract<47:40>(v8448)
  t579 = extract<39:32>(v8448)
  t580 = extract<31:24>(v8448)
  t581 = extract<23:16>(v8448)
  t582 = extract<15:8>(v8448)
  t583 = extract<63:56>(v8515)
  t584 = extract<55:48>(v8515)
  t585 = extract<47:40>(v8515)
  t586 = extract<39:32>(v8515)
  t587 = extract<31:24>(v8515)
  t588 = extract<23:16>(v8515)
  t589 = extract<15:8>(v8515)
  t590 = extract<63:56>(v8544)
  t591 = extract<55:48>(v8544)
  t592 = extract<47:40>(v8544)
  t593 = extract<39:32>(v8544)
  t594 = extract<31:24>(v8544)
  t595 = extract<23:16>(v8544)
  t596 = extract<15:8>(v8544)
  t597 = concat(v8199, v8200, v8201, v8202, v8203, v8204, v8205, v8206, v8210, v8211, v8212, v8213, v8214, v8215, v8216, v8217)
  t598 = extract<7:0>(v8781)
  t599 = (0x2 * extract<7:0>(v8781))
  t600 = (0x3 * extract<7:0>(v8781))
  t601 = (0x4 * extract<7:0>(v8781))
  t602 = (0x5 * extract<7:0>(v8781))
  t603 = (0x6 * extract<7:0>(v8781))
  t604 = (0x7 * extract<7:0>(v8781))
  t605 = (0x8 * extract<7:0>(v8781))
  t606 = (0x9 * extract<7:0>(v8781))
  t607 = (0xa * extract<7:0>(v8781))
  t608 = (0xb * extract<7:0>(v8781))
  t609 = (0xc * extract<7:0>(v8781))
  t610 = (0xd * extract<7:0>(v8781))
  t611 = (0xe * extract<7:0>(v8781))
  t612 = (0xf * extract<7:0>(v8781))
  t613 = (0x10 * extract<7:0>(v8781))
  t614 = (0x11 * extract<7:0>(v8781))
  t615 = (0x12 * extract<7:0>(v8781))
  t616 = (0x13 * extract<7:0>(v8781))
  t617 = (0x14 * extract<7:0>(v8781))
  t618 = (0x15 * extract<7:0>(v8781))
  t619 = (0x16 * extract<7:0>(v8781))
  t620 = (0x17 * extract<7:0>(v8781))
  t621 = (0x18 * extract<7:0>(v8781))
  t622 = (0x19 * extract<7:0>(v8781))
  t623 = (0x1a * extract<7:0>(v8781))
  t624 = (0x1b * extract<7:0>(v8781))
  t625 = (0x1c * extract<7:0>(v8781))
  t626 = (0x1d * extract<7:0>(v8781))
  t627 = (0x1e * extract<7:0>(v8781))
  t628 = (0x1f * extract<7:0>(v8781))
  t629 = (0x20 * extract<7:0>(v8781))
  t630 = (0x21 * extract<7:0>(v8781))
  t631 = (0x22 * extract<7:0>(v8781))
  t632 = (0x23 * extract<7:0>(v8781))
  t633 = (0x24 * extract<7:0>(v8781))
  t634 = (0x25 * extract<7:0>(v8781))
  t635 = (0x26 * extract<7:0>(v8781))
  t636 = (0x27 * extract<7:0>(v8781))
  t637 = (0x28 * extract<7:0>(v8781))
  t638 = (0x29 * extract<7:0>(v8781))
  t639 = (0x2a * extract<7:0>(v8781))
  t640 = (0x2b * extract<7:0>(v8781))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f2347: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14190caae: mov rbp, rsp
    rbp = v2770;

    // 0x14190cab8: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14190cad0: mov rsi, r11
    rsi = v2792;

    // 0x14190cae6: or rax, rsi
    rax = v2807;

    // 0x14190cae9: mov rdx, r11
    rdx = v2792;

    // 0x14190cb09: or rdx, rcx
    rdx = v2905;

    // 0x14190cb1d: mov r8, r11
    r8 = v2792;

    // 0x14190cb20: xor r8, rdi
    r8 = v2921;

    // 0x14190cb27: mov rcx, r8
    rcx = v2932;

    // 0x14190cb2e: mov rax, r8
    rax = v2932;

    // 0x14190cb4c: mov r8, r11
    r8 = v2792;

    // 0x14190cb4f: xor r8, rdi
    r8 = v2980;

    // 0x14190cb56: mov rcx, r8
    rcx = v2991;

    // 0x14190cb5d: mov r9, r8
    r9 = v2991;

    // 0x14190cb71: mov r10, r9
    r10 = v3027;

    // 0x14190cb8b: mov r8, r11
    r8 = v2792;

    // 0x14190cb8e: xor r8, rax
    r8 = v3049;

    // 0x14190cb95: mov rcx, r8
    rcx = v3060;

    // 0x14190cb9c: mov r9, r8
    r9 = v3060;

    // 0x14190cbc3: or rcx, rdi
    rcx = v3042;

    // 0x14190cbd3: mov r8, r11
    r8 = v2792;

    // 0x14190cbd6: xor r8, rdi
    r8 = v3143;

    // 0x14190cbdd: mov rcx, r8
    rcx = v3154;

    // 0x14190cbe4: mov r9, r8
    r9 = v3154;

    // 0x14190cbeb: shr r9, cl
    r9 = v3169;

    // 0x14190cc12: imul rsi, r10
    rsi = v2961;

    // 0x14190cc1a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14190cc58: mov rdi, r14
    rdi = v3288;

    // 0x14190cc61: imul rdi, r8
    rdi = v3300;

    // 0x14190ccb2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14190ccbd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14190ccc9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14190cce1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14190ccea: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14190ccf9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14190cd01: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14190cd0d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14190cd1c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14190cd24: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x14190cd33: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14190cd42: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14190cd68: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14190cd8a: sub rsi, r11
    rsi = v3598;

    // 0x14190cd8d: imul rsi, r10
    rsi = v3611;

    // 0x14190cd91: mov rdi, r14
    rdi = v3288;

    // 0x14190cd94: sub rdi, r11
    rdi = v3623;

    // 0x14190cd9a: add rsi, r11
    rsi = v3619;

    // 0x14190cd9d: imul rdi, r8
    rdi = v3633;

    // 0x14190cda1: lea r9d, [rax + 0x18]
    r9 = t1;

    // 0x14190cda5: and r9d, 0x3fffffff
    r9 = t2;

    // 0x14190cdac: mov r8, rax
    r8 = v3538;

    // 0x14190cdb3: shr r8, 0x1e
    r8 = t3;

    // 0x14190cdbd: setb bl
    rbx = t4;

    // 0x14190cdc0: add r8d, ebx
    r8 = t5;

    // 0x14190cdc3: mov r11, r8
    r11 = v3702;

    // 0x14190cdc6: shl r11, 0x1e
    r11 = t6;

    // 0x14190cdca: or r9, r11
    r9 = t7;

    // 0x14190cdcd: mov r11, rax
    r11 = v3538;

    // 0x14190cdd0: shr r11, 0x3c
    r11 = t8;

    // 0x14190cddb: sete r8b
    r8 = t9;

    // 0x14190cddf: and bl, r8b
    rbx = t10;

    // 0x14190cde2: add bl, r11b
    rbx = t11;

    // 0x14190cdef: and r8, r9
    r8 = t12;

    // 0x14190cdf2: movzx r9d, bl
    r9 = t13;

    // 0x14190cdf6: shl r9, 0x3c
    r9 = t14;

    // 0x14190cdfa: or r8, r9
    r8 = t15;

    // 0x14190ce2f: or r13, r11
    r13 = v3833;

    // 0x14190ce32: mov r10, r11
    r10 = v3833;

    // 0x14190ce3c: mov rsi, r14
    rsi = v3288;

    // 0x14190ce3f: sub rsi, r8
    rsi = t16;

    // 0x14190ce42: imul rsi, r13
    rsi = v3876;

    // 0x14190ce6e: mov r8, r14
    r8 = v3288;

    // 0x14190ce74: mov rsi, r8
    rsi = v3924;

    // 0x14190ce77: mov rbx, r8
    rbx = v3924;

    // 0x14190ce8a: mov rsi, rax
    rsi = v3803;

    // 0x14190ce8d: or rsi, r9
    rsi = v3920;

    // 0x14190ce90: mov r11, r9
    r11 = v3920;

    // 0x14190ce9a: imul r8, rsi
    r8 = v3946;

    // 0x14190cea1: mov r9, rcx
    r9 = v3482;

    // 0x14190cec2: mov rdi, rbx
    rdi = v3934;

    // 0x14190ced5: imul r8, rsi
    r8 = v4032;

    // 0x14190cee9: mov rax, qword ptr [rbp - 0x28]
    rax = v3456;

    // 0x14190cefe: mov rdx, rbx
    rdx = v3934;

    // 0x14190cf11: imul rdi, rsi
    rdi = v4096;

    // 0x14190cf25: mov rax, qword ptr [rbp - 0xc8]
    rax = v3443;

    // 0x14190cf3d: mov rcx, rbx
    rcx = v3934;

    // 0x14190cf50: imul rdx, rsi
    rdx = v4160;

    // 0x14190cf6b: mov rcx, rbx
    rcx = v3934;

    // 0x14190cf7e: imul rdx, rsi
    rdx = v4220;

    // 0x14190cf99: mov rcx, rbx
    rcx = v3934;

    // 0x14190cfac: imul rdx, rsi
    rdx = v4280;

    // 0x14190cfc7: mov rcx, rbx
    rcx = v3934;

    // 0x14190cfda: imul rdx, rsi
    rdx = v4340;

    // 0x14190d013: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3484;

    // 0x14190d052: imul rbx, rsi
    rbx = v4487;

    // 0x14190d05a: imul rcx, rsi
    rcx = v4438;

    // 0x14190d096: imul r8, qword ptr [rbp - 0x78]
    r8 = v4581;

    // 0x14190d0bb: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3286;

    // 0x14190d0c2: imul rax, rdi
    rax = v4620;

    // 0x14190d0e6: imul rdx, r10
    rdx = v4661;

    // 0x14190d116: imul rsi, r11
    rsi = v4708;

    // 0x14190d14f: imul r10, rdi
    r10 = v4802;

    // 0x14190d17a: mov r15, rcx
    r15 = v4852;

    // 0x14190d182: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14190d189: mov r11, rcx
    r11 = v4864;

    // 0x14190d18f: mov r9, rcx
    r9 = v4864;

    // 0x14190d192: mov rdi, rcx
    rdi = v4864;

    // 0x14190d1a3: mov r8, rdx
    r8 = v4893;

    // 0x14190d1b8: add r8, rax
    r8 = v4906;

    // 0x14190d1c2: mov rbx, rsi
    rbx = v4929;

    // 0x14190d1c9: add rbx, r8
    rbx = v4921;

    // 0x14190d1d9: add rax, rax
    rax = v4952;

    // 0x14190d1e6: add r13, rbx
    r13 = v4967;

    // 0x14190d1e9: mov r14, r13
    r14 = v4969;

    // 0x14190d1ec: sub r13, rax
    r13 = v4969;

    // 0x14190d1ef: mov rax, qword ptr [rbp - 0x28]
    rax = v4448;

    // 0x14190d212: imul r15, qword ptr [rbp - 0xa0]
    r15 = v4860;

    // 0x14190d231: mov r15, rbx
    r15 = v4942;

    // 0x14190d244: mov rbx, rcx
    rbx = v5053;

    // 0x14190d24b: mov rax, rdi
    rax = v4877;

    // 0x14190d2d5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3469;

    // 0x14190d2dc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4180;

    // 0x14190d320: mov rsi, rax
    rsi = v5372;

    // 0x14190d32d: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2792;

    // 0x14190d334: mov rdi, r13
    rdi = v5384;

    // 0x14190d337: xor rdi, rax
    rdi = v5382;

    // 0x14190d33e: mov rcx, rdi
    rcx = v5395;

    // 0x14190d345: mov r8, rdi
    r8 = v5395;

    // 0x14190d34f: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v5362;

    // 0x14190d365: mov rdi, r8
    rdi = v5454;

    // 0x14190d372: mov rdx, r13
    rdx = v5384;

    // 0x14190d375: xor rdx, rax
    rdx = v5460;

    // 0x14190d37c: mov rcx, rdx
    rcx = v5471;

    // 0x14190d383: mov r8, rdx
    r8 = v5471;

    // 0x14190d391: mov r9, rdi
    r9 = v5500;

    // 0x14190d3a9: mov rdi, r13
    rdi = v5384;

    // 0x14190d3ac: xor rdi, rdx
    rdi = v5531;

    // 0x14190d3b3: mov rcx, rdi
    rcx = v5542;

    // 0x14190d3ba: mov rax, rdi
    rax = v5542;

    // 0x14190d3d8: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5584;

    // 0x14190d3dd: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3286;

    // 0x14190d3e7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3237;

    // 0x14190d402: imul rdi, rcx
    rdi = v5611;

    // 0x14190d42b: mov r9, r13
    r9 = v5384;

    // 0x14190d42e: xor r9, r8
    r9 = v5669;

    // 0x14190d435: mov rcx, r9
    rcx = v5680;

    // 0x14190d43c: mov r10, r9
    r10 = v5680;

    // 0x14190d450: mov r15, qword ptr [rbp - 0x68]
    r15 = v3538;

    // 0x14190d454: mov r12, qword ptr [rbp - 0x38]
    r12 = v4240;

    // 0x14190d473: sete r15b
    r15 = t17;

    // 0x14190d485: mov r9, r13
    r9 = v5384;

    // 0x14190d488: mov r12, r13
    r12 = v5384;

    // 0x14190d48b: xor r9, r8
    r9 = v5760;

    // 0x14190d492: mov rcx, r9
    rcx = v5773;

    // 0x14190d499: mov r10, r9
    r10 = v5773;

    // 0x14190d4ad: mov r11, qword ptr [rbp - 0x110]
    r11 = v3512;

    // 0x14190d4b4: mov r13, qword ptr [rbp - 0x50]
    r13 = v4300;

    // 0x14190d4f4: mov r9, r12
    r9 = v5764;

    // 0x14190d4f7: xor r9, r8
    r9 = v5879;

    // 0x14190d4fe: mov rcx, r9
    rcx = v5890;

    // 0x14190d505: mov r10, r9
    r10 = v5890;

    // 0x14190d519: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3525;

    // 0x14190d520: mov r14, qword ptr [rbp - 0x18]
    r14 = v4360;

    // 0x14190d528: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5010;

    // 0x14190d52f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4390;

    // 0x14190d533: mov r11, qword ptr [rbp - 0x30]
    r11 = v4495;

    // 0x14190d54f: mov rax, r10
    rax = v5964;

    // 0x14190d568: mov r9, rax
    r9 = v6012;

    // 0x14190d579: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3497;

    // 0x14190d580: mov rdx, r8
    rdx = v6034;

    // 0x14190d583: xor rdx, rax
    rdx = t18;

    // 0x14190d586: imul rdx, rax
    rdx = t19;

    // 0x14190d58a: mov rcx, rdx
    rcx = v6045;

    // 0x14190d58d: shr rcx, 0x3c
    rcx = t20;

    // 0x14190d591: mov r11, rdx
    r11 = v6045;

    // 0x14190d594: shr r11, 0x20
    r11 = t21;

    // 0x14190d598: shr r11, cl
    r11 = t22;

    // 0x14190d59f: add r14, rdi
    r14 = v5982;

    // 0x14190d5a2: xor r11, rdx
    r11 = t23;

    // 0x14190d5a5: imul r11, rax
    r11 = t24;

    // 0x14190d5b3: mov rdx, r8
    rdx = v6034;

    // 0x14190d5b6: xor rdx, rax
    rdx = t25;

    // 0x14190d5b9: imul rdx, rax
    rdx = t26;

    // 0x14190d5bd: mov rcx, rdx
    rcx = v6108;

    // 0x14190d5c0: shr rcx, 0x3c
    rcx = t27;

    // 0x14190d5c4: mov rdi, rdx
    rdi = v6108;

    // 0x14190d5c7: shr rdi, 0x20
    rdi = t28;

    // 0x14190d5cb: shr rdi, cl
    rdi = t29;

    // 0x14190d5ce: xor rdi, rdx
    rdi = t30;

    // 0x14190d5d1: imul rdi, rax
    rdi = t31;

    // 0x14190d5d5: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3833;

    // 0x14190d5f6: imul r9, rax
    r9 = v6161;

    // 0x14190d5fa: xor rdi, r11
    rdi = t32;

    // 0x14190d618: mov rdx, r8
    rdx = v6034;

    // 0x14190d61b: xor rdx, rax
    rdx = t33;

    // 0x14190d61e: imul rdx, rax
    rdx = t34;

    // 0x14190d622: mov rcx, rdx
    rcx = v6218;

    // 0x14190d625: shr rcx, 0x3c
    rcx = t35;

    // 0x14190d629: mov rdi, rdx
    rdi = v6218;

    // 0x14190d62c: shr rdi, 0x20
    rdi = t36;

    // 0x14190d630: shr rdi, cl
    rdi = t37;

    // 0x14190d63d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4522;

    // 0x14190d645: xor rdi, rdx
    rdi = t38;

    // 0x14190d648: imul rdi, rax
    rdi = t39;

    // 0x14190d64c: xor rdi, r11
    rdi = t40;

    // 0x14190d65c: sete r12b
    r12 = t41;

    // 0x14190d66e: mov rdx, r8
    rdx = v6034;

    // 0x14190d671: xor rdx, rax
    rdx = t42;

    // 0x14190d674: imul rdx, rax
    rdx = t43;

    // 0x14190d678: mov rcx, rdx
    rcx = v6307;

    // 0x14190d67b: shr rcx, 0x3c
    rcx = t44;

    // 0x14190d67f: mov rdi, rdx
    rdi = v6307;

    // 0x14190d682: shr rdi, 0x20
    rdi = t45;

    // 0x14190d686: shr rdi, cl
    rdi = t46;

    // 0x14190d693: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4744;

    // 0x14190d697: mov r10, qword ptr [rbp - 0x80]
    r10 = v5428;

    // 0x14190d69f: xor rdi, rdx
    rdi = t47;

    // 0x14190d6a2: imul rdi, rax
    rdi = t48;

    // 0x14190d6a6: xor rdi, r11
    rdi = t49;

    // 0x14190d6b6: sete r15b
    r15 = t50;

    // 0x14190d6c8: mov rdx, r8
    rdx = v6034;

    // 0x14190d6cb: xor rdx, rax
    rdx = t51;

    // 0x14190d6ce: imul rdx, rax
    rdx = t52;

    // 0x14190d6d2: mov rcx, rdx
    rcx = v6398;

    // 0x14190d6d5: shr rcx, 0x3c
    rcx = t53;

    // 0x14190d6d9: mov rsi, rdx
    rsi = v6398;

    // 0x14190d6dc: shr rsi, 0x20
    rsi = t54;

    // 0x14190d6e0: shr rsi, cl
    rsi = t55;

    // 0x14190d6e3: xor rsi, rdx
    rsi = t56;

    // 0x14190d6e6: imul rsi, rax
    rsi = t57;

    // 0x14190d6ea: xor rsi, r11
    rsi = t58;

    // 0x14190d6ed: sub rsi, r14
    rsi = t59;

    // 0x14190d6f0: sub rsi, r9
    rsi = t60;

    // 0x14190d6fd: add rax, rsi
    rax = t61;

    // 0x14190d70a: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3538;

    // 0x14190d70e: mov rdx, rbx
    rdx = v6473;

    // 0x14190d711: xor rdx, rdi
    rdx = t62;

    // 0x14190d714: imul rdx, rdi
    rdx = t63;

    // 0x14190d718: mov rcx, rdx
    rcx = v6484;

    // 0x14190d71b: shr rcx, 0x3c
    rcx = t64;

    // 0x14190d71f: mov rsi, rdx
    rsi = v6484;

    // 0x14190d722: shr rsi, 0x20
    rsi = t65;

    // 0x14190d726: shr rsi, cl
    rsi = t66;

    // 0x14190d729: xor rsi, rdx
    rsi = t67;

    // 0x14190d736: mov r11, rbx
    r11 = v6473;

    // 0x14190d739: xor r11, r8
    r11 = t68;

    // 0x14190d73c: imul r11, r8
    r11 = t69;

    // 0x14190d740: mov rcx, r11
    rcx = v6531;

    // 0x14190d743: shr rcx, 0x3c
    rcx = t70;

    // 0x14190d747: mov rdx, r11
    rdx = v6531;

    // 0x14190d74a: shr rdx, 0x20
    rdx = t71;

    // 0x14190d74e: shr rdx, cl
    rdx = t72;

    // 0x14190d751: imul rsi, rdi
    rsi = t73;

    // 0x14190d755: xor rdx, r11
    rdx = t74;

    // 0x14190d758: imul rdx, r8
    rdx = t75;

    // 0x14190d75c: xor rsi, rdx
    rsi = t76;

    // 0x14190d769: mov r8, rbx
    r8 = v6473;

    // 0x14190d76c: mov r10, rbx
    r10 = v6473;

    // 0x14190d76f: xor r8, rdi
    r8 = t77;

    // 0x14190d772: imul r8, rdi
    r8 = t78;

    // 0x14190d776: mov rcx, r8
    rcx = v6595;

    // 0x14190d779: shr rcx, 0x3c
    rcx = t79;

    // 0x14190d77d: mov r11, r8
    r11 = v6595;

    // 0x14190d780: shr r11, 0x20
    r11 = t80;

    // 0x14190d784: shr r11, cl
    r11 = t81;

    // 0x14190d791: xor rcx, rsi
    rcx = t82;

    // 0x14190d794: xor r11, r8
    r11 = t83;

    // 0x14190d797: imul r11, rdi
    r11 = t84;

    // 0x14190d79b: xor r11, rdx
    r11 = t85;

    // 0x14190d7a8: xor rsi, r11
    rsi = t86;

    // 0x14190d7ab: mov ebx, r12d
    rbx = t87;

    // 0x14190d7ae: and bl, byte ptr [rbp - 0x50]
    rbx = t88;

    // 0x14190d7b1: and bl, r15b
    rbx = t89;

    // 0x14190d7b4: movzx edi, bl
    rdi = t90;

    // 0x14190d7b7: and edi, r13d
    rdi = t91;

    // 0x14190d7be: imul rax, rdi
    rax = t92;

    // 0x14190d7c2: mov r13, qword ptr [rbp - 0x60]
    r13 = v3237;

    // 0x14190d7c9: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3920;

    // 0x14190d7d3: lea r8, [r9 + rax]
    r8 = t93;

    // 0x14190d7d7: add r8, r14
    r8 = t94;

    // 0x14190d7e4: sub r15, r8
    r15 = t95;

    // 0x14190d7ee: imul r15, rdi
    r15 = v6729;

    // 0x14190d7f2: or rsi, rcx
    rsi = t96;

    // 0x14190d7f5: sete bl
    rbx = t97;

    // 0x14190d802: mov rdi, r10
    rdi = v6586;

    // 0x14190d805: xor rdi, rsi
    rdi = t98;

    // 0x14190d808: imul rdi, rsi
    rdi = t99;

    // 0x14190d80c: mov rcx, rdi
    rcx = v6774;

    // 0x14190d80f: shr rcx, 0x3c
    rcx = t100;

    // 0x14190d813: mov r12, rdi
    r12 = v6774;

    // 0x14190d816: shr r12, 0x20
    r12 = t101;

    // 0x14190d81a: shr r12, cl
    r12 = t102;

    // 0x14190d81d: xor r12, rdi
    r12 = t103;

    // 0x14190d820: imul r12, rsi
    r12 = t104;

    // 0x14190d824: and bl, r11b
    rbx = t105;

    // 0x14190d827: xor r12, rdx
    r12 = t106;

    // 0x14190d839: sete sil
    rsi = t107;

    // 0x14190d83d: mov rdi, rsi
    rdi = v6845;

    // 0x14190d84a: mov rsi, r10
    rsi = v6586;

    // 0x14190d84d: xor rsi, r12
    rsi = t108;

    // 0x14190d850: imul rsi, r12
    rsi = t109;

    // 0x14190d854: mov rcx, rsi
    rcx = v6860;

    // 0x14190d857: shr rcx, 0x3c
    rcx = t110;

    // 0x14190d85b: mov r10, rsi
    r10 = v6860;

    // 0x14190d85e: shr r10, 0x20
    r10 = t111;

    // 0x14190d862: shr r10, cl
    r10 = t112;

    // 0x14190d865: xor r10, rsi
    r10 = t113;

    // 0x14190d868: imul r10, r12
    r10 = t114;

    // 0x14190d86c: xor r10, rdx
    r10 = t115;

    // 0x14190d873: mov rcx, r10
    rcx = v6900;

    // 0x14190d876: sub rcx, r14
    rcx = t116;

    // 0x14190d879: sub rcx, r9
    rcx = t117;

    // 0x14190d87c: sub rcx, rax
    rcx = t118;

    // 0x14190d87f: sub rcx, r15
    rcx = t119;

    // 0x14190d88c: add rax, rcx
    rax = t120;

    // 0x14190d88f: movzx ecx, bl
    rcx = t121;

    // 0x14190d892: and edi, ecx
    rdi = t122;

    // 0x14190d898: add r8, qword ptr [rbp - 0x118]
    r8 = t123;

    // 0x14190d89f: add r8, r15
    r8 = t124;

    // 0x14190d8ac: add rcx, r8
    rcx = t125;

    // 0x14190d8af: imul rax, rdi
    rax = t126;

    // 0x14190d8b3: add rcx, rax
    rcx = t127;

    // 0x14190d8c4: mov r11, r13
    r11 = v6704;

    // 0x14190d8d4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3417;

    // 0x14190d8db: mov r8, rdi
    r8 = v7047;

    // 0x14190d8de: imul r8, rax
    r8 = t128;

    // 0x14190d8e2: sub r8, rsi
    r8 = t129;

    // 0x14190d8ef: add r8, rdx
    r8 = t130;

    // 0x14190d8f2: mov r10, qword ptr [rbp - 0x78]
    r10 = v3215;

    // 0x14190d8f6: imul r8, r10
    r8 = v7065;

    // 0x14190d8fa: add r8, rsi
    r8 = t131;

    // 0x14190d8fd: sub rdx, r8
    rdx = t132;

    // 0x14190d900: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3525;

    // 0x14190d907: lea rbx, [rdx + rsi]
    rbx = t133;

    // 0x14190d90b: imul rbx, qword ptr [rbp - 0x20]
    rbx = v7097;

    // 0x14190d910: imul rax, rsi
    rax = t134;

    // 0x14190d914: add rax, rdx
    rax = t135;

    // 0x14190d917: sub rax, rbx
    rax = t136;

    // 0x14190d92c: sub rsi, r8
    rsi = t137;

    // 0x14190d92f: sub rsi, rbx
    rsi = t138;

    // 0x14190d932: sub rsi, rax
    rsi = v7144;

    // 0x14190d93f: add r9, rsi
    r9 = t139;

    // 0x14190d94f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3484;

    // 0x14190d953: mov r15, rcx
    r15 = v7179;

    // 0x14190d956: sub r15, r8
    r15 = t140;

    // 0x14190d959: add r15, rsi
    r15 = t141;

    // 0x14190d95c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6169;

    // 0x14190d960: imul r9, r13
    r9 = v7162;

    // 0x14190d964: add rdx, rdi
    rdx = t142;

    // 0x14190d967: sub rdx, rbx
    rdx = t143;

    // 0x14190d96a: sub rdx, rax
    rdx = v7213;

    // 0x14190d96d: sub rdx, r9
    rdx = t144;

    // 0x14190d970: mov r12, qword ptr [rbp - 0x30]
    r12 = v6682;

    // 0x14190d974: imul rdx, r12
    rdx = t145;

    // 0x14190d978: sub r15, rbx
    r15 = t146;

    // 0x14190d97b: sub r15, rax
    r15 = v7243;

    // 0x14190d97e: sub r15, r9
    r15 = t147;

    // 0x14190d981: sub r15, rdx
    r15 = t148;

    // 0x14190d98e: add r14, r15
    r14 = t149;

    // 0x14190d991: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6737;

    // 0x14190d995: imul r14, rdi
    r14 = v7277;

    // 0x14190d9a7: sub rsi, r8
    rsi = t150;

    // 0x14190d9aa: sub rsi, rbx
    rsi = t151;

    // 0x14190d9ad: sub rsi, rax
    rsi = v7305;

    // 0x14190d9b0: sub rsi, r9
    rsi = t152;

    // 0x14190d9b3: sub rsi, rdx
    rsi = t153;

    // 0x14190d9b6: sub rsi, r14
    rsi = t154;

    // 0x14190d9c3: add r15, rsi
    r15 = t155;

    // 0x14190d9c6: add rbx, r8
    rbx = t156;

    // 0x14190d9c9: add rbx, rax
    rbx = v7355;

    // 0x14190d9cc: add rbx, r9
    rbx = t157;

    // 0x14190d9cf: add rbx, rdx
    rbx = t158;

    // 0x14190d9d2: add rbx, r14
    rbx = t159;

    // 0x14190d9df: add rax, rbx
    rax = t160;

    // 0x14190d9e2: mov r9, qword ptr [rbp - 0x10]
    r9 = v6967;

    // 0x14190d9e6: imul r15, r9
    r15 = t161;

    // 0x14190d9ea: add rax, r15
    rax = t162;

    // 0x14190d9ed: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2673;

    // 0x14190d9f4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7015;

    // 0x14190da0c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3430;

    // 0x14190da13: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3988;

    // 0x14190da1a: sub rcx, r14
    rcx = t163;

    // 0x14190da1d: sub rcx, rax
    rcx = t164;

    // 0x14190da2a: add rdx, rcx
    rdx = t165;

    // 0x14190da3d: or r9, rdi
    r9 = t166;

    // 0x14190da40: mov rax, r13
    rax = v7199;

    // 0x14190da4a: mov r13, qword ptr [rbp - 0x40]
    r13 = v6012;

    // 0x14190da4e: or rax, r13
    rax = v7518;

    // 0x14190da51: or rax, r9
    rax = t167;

    // 0x14190da54: mov r10, r9
    r10 = v7502;

    // 0x14190da57: or rax, r12
    rax = t168;

    // 0x14190da5a: imul rdx, rax
    rdx = t169;

    // 0x14190da5e: add rsi, rdx
    rsi = t170;

    // 0x14190da6a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3443;

    // 0x14190da71: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3417;

    // 0x14190da78: sub rsi, rcx
    rsi = t171;

    // 0x14190da81: mov r9, qword ptr [rbp - 0x130]
    r9 = v3803;

    // 0x14190da88: or r9, rdx
    r9 = v7591;

    // 0x14190da8b: or r9, r12
    r9 = v7237;

    // 0x14190da8e: mov r8, r10
    r8 = v7541;

    // 0x14190da98: or r8, r9
    r8 = t172;

    // 0x14190da9b: imul rsi, r8
    rsi = t173;

    // 0x14190da9f: add rsi, rcx
    rsi = t174;

    // 0x14190daa6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3566;

    // 0x14190daad: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3469;

    // 0x14190dab4: sub rsi, rcx
    rsi = t175;

    // 0x14190dab7: imul rsi, r8
    rsi = t176;

    // 0x14190dabb: add rsi, rcx
    rsi = t177;

    // 0x14190dac5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3497;

    // 0x14190dacc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x14190dad3: sub rcx, rsi
    rcx = v7692;

    // 0x14190dad6: imul rcx, rax
    rcx = t178;

    // 0x14190dada: add rcx, rsi
    rcx = v7704;

    // 0x14190dae4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3538;

    // 0x14190dae8: sub rbx, rsi
    rbx = v7727;

    // 0x14190daeb: imul rbx, rax
    rbx = t179;

    // 0x14190daef: add rbx, rsi
    rbx = v7737;

    // 0x14190db03: mov r8, qword ptr [rbp - 0x128]
    r8 = v4468;

    // 0x14190db0d: mov rcx, r9
    rcx = v7607;

    // 0x14190db10: imul rcx, rsi
    rcx = t180;

    // 0x14190db14: sub r8, rcx
    r8 = t181;

    // 0x14190db17: add r8, qword ptr [rbp - 0x90]
    r8 = t182;

    // 0x14190db1e: sub rsi, rcx
    rsi = t183;

    // 0x14190db21: add rcx, qword ptr [rbp - 0xd8]
    rcx = t184;

    // 0x14190db28: imul r8, rdi
    r8 = v7791;

    // 0x14190db2c: sub rsi, r8
    rsi = t185;

    // 0x14190db2f: add rcx, r8
    rcx = t186;

    // 0x14190db32: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6967;

    // 0x14190db36: imul rsi, rdi
    rsi = t187;

    // 0x14190db3a: add rcx, rsi
    rcx = t188;

    // 0x14190db44: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3256;

    // 0x14190db4b: or rcx, rdx
    rcx = v7591;

    // 0x14190db4e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3512;

    // 0x14190db55: mov rdx, rsi
    rdx = v7869;

    // 0x14190db58: mov r8b, byte ptr [rbp - 4]
    r8 = t189;

    // 0x14190db5c: mov dl, r8b
    rdx = t190;

    // 0x14190db5f: sub rsi, rdx
    rsi = t191;

    // 0x14190db62: or rcx, qword ptr [rbp - 0x18]
    rcx = v6169;

    // 0x14190db66: or rcx, r13
    rcx = v7885;

    // 0x14190db69: or rcx, r10
    rcx = t192;

    // 0x14190db6c: or rcx, r12
    rcx = t193;

    // 0x14190db6f: imul rcx, rsi
    rcx = t194;

    // 0x14190db73: add rcx, rdx
    rcx = t195;

    // 0x14190db87: mov r10, qword ptr [rbp - 0x60]
    r10 = v3237;

    // 0x14190db8e: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3525;

    // 0x14190db95: sub rcx, rdx
    rcx = t196;

    // 0x14190dba2: add rsi, rcx
    rsi = t197;

    // 0x14190dba5: imul rsi, rax
    rsi = t198;

    // 0x14190dbb6: add rax, rsi
    rax = t199;

    // 0x14190dbb9: mov r8, qword ptr [rbp - 0x140]
    r8 = v3553;

    // 0x14190dbd1: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3540;

    // 0x14190dbfc: mov rax, qword ptr [rbp - 0xb8]
    rax = v3286;

    // 0x14190dc06: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3833;

    // 0x14190dc2a: mov r11, qword ptr [rbp - 0x78]
    r11 = v3215;

    // 0x14190dc34: mov al, byte ptr [rbp - 2]
    rax = t200;

    // 0x14190dc37: and al, byte ptr [rbp - 1]
    rax = t201;

    // 0x14190dc3a: and al, byte ptr [rbp - 0x50]
    rax = t202;

    // 0x14190dc3d: movzx eax, al
    rax = t203;

    // 0x14190dc40: and eax, r8d
    rax = t204;

    // 0x14190dc43: or eax, edi
    rax = t205;

    // 0x14190dc45: or eax, r9d
    rax = t206;

    // 0x14190dc4c: mul rdx
    rax = t207;
    rdx = t208;

    // 0x14190dc4f: add rdx, rcx
    rdx = v8159;

    // 0x14190dc52: add rax, qword ptr [rbp - 0x158]
    rax = t209;

    // 0x14190dc59: adc rdx, qword ptr [rbp - 0x160]
    rdx = t210;

    // 0x14190dc75: mov rax, qword ptr [rbp - 0x120]
    rax = v5964;

    // 0x14190dc8d: mov rsi, r13
    rsi = v7525;

    // 0x14190dc9e: mov rdx, r11
    rdx = v8094;

    // 0x14190dca1: imul rdx, r10
    rdx = v8246;

    // 0x14190dcaf: imul rbx, r11
    rbx = v8254;

    // 0x14190dcb3: mov r12, r11
    r12 = v8094;

    // 0x14190dcc4: mov rax, qword ptr [rbp - 0x20]
    rax = v5619;

    // 0x14190dcc8: imul r13, rax
    r13 = v8264;

    // 0x14190dcd6: or rsi, rax
    rsi = v8266;

    // 0x14190dce7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3443;

    // 0x14190dcee: mov r11, qword ptr [rbp - 0x100]
    r11 = v3566;

    // 0x14190dcf5: sub r11, rcx
    r11 = t211;

    // 0x14190dcf8: imul r12, r11
    r12 = v8312;

    // 0x14190dcfc: add rcx, r12
    rcx = t212;

    // 0x14190dcff: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3538;

    // 0x14190dd03: sub rdi, rcx
    rdi = t213;

    // 0x14190dd06: imul rsi, rdi
    rsi = v8334;

    // 0x14190dd0a: sub r9, rcx
    r9 = t214;

    // 0x14190dd0d: sub r9, rsi
    r9 = t215;

    // 0x14190dd1a: add rax, r9
    rax = t216;

    // 0x14190dd1d: mov r15, qword ptr [rbp - 0x18]
    r15 = v6169;

    // 0x14190dd21: imul rax, r15
    rax = v8364;

    // 0x14190dd25: lea r9, [rsi + rax]
    r9 = t217;

    // 0x14190dd29: add rsi, r12
    rsi = t218;

    // 0x14190dd2c: sub r11, rsi
    r11 = t219;

    // 0x14190dd2f: sub r11, rax
    r11 = t220;

    // 0x14190dd32: add rcx, r9
    rcx = t221;

    // 0x14190dd35: mov rax, rdi
    rax = v8334;

    // 0x14190dd38: sub rax, r9
    rax = t222;

    // 0x14190dd3b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6682;

    // 0x14190dd3f: imul r11, rdi
    r11 = t223;

    // 0x14190dd43: add rcx, r11
    rcx = t224;

    // 0x14190dd46: sub rax, r11
    rax = t225;

    // 0x14190dd49: imul rax, qword ptr [rbp - 0x98]
    rax = t226;

    // 0x14190dd51: add rax, rcx
    rax = t227;

    // 0x14190dd54: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x14190dd63: mov r9, qword ptr [rbp - 0x118]
    r9 = v3404;

    // 0x14190dd6a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5500;

    // 0x14190dd71: add rcx, r14
    rcx = v8473;

    // 0x14190dd8e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6967;

    // 0x14190dd92: imul rax, rcx
    rax = t228;

    // 0x14190dd96: add rsi, rax
    rsi = t229;

    // 0x14190ddae: add rax, qword ptr [rbp - 0x80]
    rax = t230;

    // 0x14190ddba: sub rbx, r10
    rbx = v8272;

    // 0x14190ddca: imul rsi, r15
    rsi = v8573;

    // 0x14190ddd4: imul r8, rdi
    r8 = t231;

    // 0x14190ddd8: sub rbx, r8
    rbx = t232;

    // 0x14190dde5: add rax, rbx
    rax = t233;

    // 0x14190dde8: imul rax, qword ptr [rbp - 0x38]
    rax = v8615;

    // 0x14190dded: sub rbx, rax
    rbx = t234;

    // 0x14190ddfa: add rdi, rbx
    rdi = t235;

    // 0x14190ddfd: imul rdi, rcx
    rdi = t236;

    // 0x14190de08: add rdx, r10
    rdx = v8657;

    // 0x14190de0e: add rdx, r8
    rdx = t237;

    // 0x14190de11: add rdx, rax
    rdx = t238;

    // 0x14190de14: add rdx, rdi
    rdx = t239;

    // 0x14190de21: add rax, rdx
    rax = t240;

    // 0x14190de24: add rax, qword ptr [rbp - 0x48]
    rax = t241;

    // 0x14190de2f: pop rbp
    rbp = v2057;

    // 0x1403a9585: mov rsp, r12
    rsp = v8456;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7411;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7554;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7638;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7673;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7708;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7841;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7917;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7981;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7741;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t242;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8448;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a9595: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x1403fba47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f2358: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f2369: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14190caad: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14190cadb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x14190caf0: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190cbb0: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3038;

    // 0x14190cc02: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190cc16: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3215;

    // 0x14190cc2f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ef0f225e1903b63;

    // 0x14190cc36: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3256;

    // 0x14190cc4a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ef0f225e1903b64;

    // 0x14190cc65: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3286;

    // 0x14190cc79: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x5;
    *(uint8_t*)0x7fff001fece6 = 0x47;
    *(uint8_t*)0x7fff001fece5 = 0x68;
    *(uint8_t*)0x7fff001fece4 = 0x34;
    *(uint8_t*)0x7fff001fece3 = 0xa6;
    *(uint8_t*)0x7fff001fece2 = 0x5e;
    *(uint8_t*)0x7fff001fece1 = 0x9d;
    *(uint64_t*)0x7fff001fece0 = v3325;

    // 0x14190cc8f: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x29;
    *(uint8_t*)0x7fff001fecde = 0xf5;
    *(uint8_t*)0x7fff001fecdd = 0xdb;
    *(uint8_t*)0x7fff001fecdc = 0xfc;
    *(uint8_t*)0x7fff001fecdb = 0xd2;
    *(uint8_t*)0x7fff001fecda = 0xd1;
    *(uint8_t*)0x7fff001fecd9 = 0x90;
    *(uint64_t*)0x7fff001fecd8 = v3352;

    // 0x14190cc9a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xff;
    *(uint8_t*)0x7fff001fecd6 = 0xff;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v3371;

    // 0x14190ccb6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x41;
    *(uint8_t*)0x7fff001fed1e = 0x28;
    *(uint8_t*)0x7fff001fed1d = 0xb;
    *(uint8_t*)0x7fff001fed1c = 0xd1;
    *(uint8_t*)0x7fff001fed1b = 0x11;
    *(uint8_t*)0x7fff001fed1a = 0x68;
    *(uint8_t*)0x7fff001fed19 = 0x8e;
    *(uint64_t*)0x7fff001fed18 = v3404;

    // 0x14190ccc2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t327;
    *(uint8_t*)0x7fff001fed3e = t328;
    *(uint8_t*)0x7fff001fed3d = t329;
    *(uint8_t*)0x7fff001fed3c = t330;
    *(uint8_t*)0x7fff001fed3b = t331;
    *(uint8_t*)0x7fff001fed3a = t332;
    *(uint8_t*)0x7fff001fed39 = t333;
    *(uint64_t*)0x7fff001fed38 = v3417;

    // 0x14190ccce: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t334;
    *(uint8_t*)0x7fff001fed9e = t335;
    *(uint8_t*)0x7fff001fed9d = t336;
    *(uint8_t*)0x7fff001fed9c = t337;
    *(uint8_t*)0x7fff001fed9b = t338;
    *(uint8_t*)0x7fff001fed9a = t339;
    *(uint8_t*)0x7fff001fed99 = t340;
    *(uint64_t*)0x7fff001fed98 = v3430;

    // 0x14190ccda: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3443;

    // 0x14190cce6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t341;
    *(uint8_t*)0x7fff001fee0e = t342;
    *(uint8_t*)0x7fff001fee0d = t343;
    *(uint8_t*)0x7fff001fee0c = t344;
    *(uint8_t*)0x7fff001fee0b = t345;
    *(uint8_t*)0x7fff001fee0a = t346;
    *(uint8_t*)0x7fff001fee09 = t347;
    *(uint64_t*)0x7fff001fee08 = v3456;

    // 0x14190ccf2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t348;
    *(uint8_t*)0x7fff001fed2e = t349;
    *(uint8_t*)0x7fff001fed2d = t350;
    *(uint8_t*)0x7fff001fed2c = t351;
    *(uint8_t*)0x7fff001fed2b = t352;
    *(uint8_t*)0x7fff001fed2a = t353;
    *(uint8_t*)0x7fff001fed29 = t354;
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x14190cd09: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3484;

    // 0x14190cd15: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v3497;

    // 0x14190cd2c: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t362;
    *(uint8_t*)0x7fff001fed26 = t363;
    *(uint8_t*)0x7fff001fed25 = t364;
    *(uint8_t*)0x7fff001fed24 = t365;
    *(uint8_t*)0x7fff001fed23 = t366;
    *(uint8_t*)0x7fff001fed22 = t367;
    *(uint8_t*)0x7fff001fed21 = t368;
    *(uint64_t*)0x7fff001fed20 = v3512;

    // 0x14190cd3b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v3525;

    // 0x14190cd52: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3540;

    // 0x14190cd61: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3553;

    // 0x14190cd70: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x14190cd83: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14190cda1: lea r9d, [rax + 0x18]
    *(bytes<0>*)<sym> = t383;

    // 0x14190cda5: and r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t384;

    // 0x14190cdaf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v3538;

    // 0x14190cdb9: cmp r9d, 0x18
    *(bytes<0>*)<sym> = t392;

    // 0x14190cdc0: add r8d, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x14190cdd4: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t394;

    // 0x14190cdf2: movzx r9d, bl
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x14190ce09: cmp r15, r9
    *(bytes<0>*)<sym> = 0x9214e9ca00b046b7;

    // 0x14190ce0f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3803;

    // 0x14190ce23: cmp r15, r9
    *(bytes<0>*)<sym> = 0x9214e9ca00b046b8;

    // 0x14190ce2a: movdqu xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff29f5dbfcd2d190fa;

    // 0x14190ce35: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3833;

    // 0x14190ce4a: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0xfa;

    // 0x14190ce67: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x4a3c3a6c86f9e1d0;

    // 0x14190ce93: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3920;

    // 0x14190ceb1: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fecb7 = t397;
    *(uint8_t*)0x7fff001fecb6 = t398;
    *(uint8_t*)0x7fff001fecb5 = t399;
    *(uint8_t*)0x7fff001fecb4 = t400;
    *(uint8_t*)0x7fff001fecb3 = t401;
    *(uint8_t*)0x7fff001fecb2 = t402;
    *(uint8_t*)0x7fff001fecb1 = t403;
    *(uint64_t*)0x7fff001fecb0 = v3510;

    // 0x14190ceed: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fecb7 = t404;
    *(uint8_t*)0x7fff001fecb6 = t405;
    *(uint8_t*)0x7fff001fecb5 = t406;
    *(uint8_t*)0x7fff001fecb4 = t407;
    *(uint8_t*)0x7fff001fecb3 = t408;
    *(uint8_t*)0x7fff001fecb2 = t409;
    *(uint8_t*)0x7fff001fecb1 = t410;
    *(uint64_t*)0x7fff001fecb0 = v4062;

    // 0x14190cf2c: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fecb0 = v4126;

    // 0x14190cf5a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4180;

    // 0x14190cf88: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4240;

    // 0x14190cfb6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0xac;
    *(uint8_t*)0x7fff001fede4 = 0xbd;
    *(uint8_t*)0x7fff001fede3 = 0x16;
    *(uint8_t*)0x7fff001fede2 = 0x80;
    *(uint8_t*)0x7fff001fede1 = 0x77;
    *(uint64_t*)0x7fff001fede0 = v4300;

    // 0x14190cfe4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4360;

    // 0x14190d002: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4390;

    // 0x14190d037: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4448;

    // 0x14190d048: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x26;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x9c;
    *(uint8_t*)0x7fff001fed0c = 0x8;
    *(uint8_t*)0x7fff001fed0b = 0xaa;
    *(uint8_t*)0x7fff001fed0a = 0x6;
    *(uint8_t*)0x7fff001fed09 = 0xc9;
    *(uint64_t*)0x7fff001fed08 = v4468;

    // 0x14190d056: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4495;

    // 0x14190d064: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x14190d075: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v3988;

    // 0x14190d11d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4744;

    // 0x14190d13b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xf3;
    *(uint8_t*)0x7fff001fedd6 = 0x88;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0xa6;
    *(uint8_t*)0x7fff001fedd3 = 0x80;
    *(uint8_t*)0x7fff001fedd2 = 0x52;
    *(uint8_t*)0x7fff001fedd1 = 0xbc;
    *(uint64_t*)0x7fff001fedd0 = v3237;

    // 0x14190d166: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x14190d1b1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4906;

    // 0x14190d1fa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xb4;
    *(uint8_t*)0x7fff001fee0e = 0xbc;
    *(uint8_t*)0x7fff001fee0d = 0x7e;
    *(uint8_t*)0x7fff001fee0c = 0xb3;
    *(uint8_t*)0x7fff001fee0b = 0x81;
    *(uint8_t*)0x7fff001fee0a = 0x67;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v4989;

    // 0x14190d20b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd9;
    *(uint8_t*)0x7fff001fed5e = 0x8c;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0xf6;
    *(uint8_t*)0x7fff001fed5b = 0x56;
    *(uint8_t*)0x7fff001fed5a = 0x19;
    *(uint8_t*)0x7fff001fed59 = 0x26;
    *(uint64_t*)0x7fff001fed58 = v5010;

    // 0x14190d21a: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0xb2;
    *(uint8_t*)0x7fff001fedae = 0x2;
    *(uint8_t*)0x7fff001fedad = 0xc;
    *(uint8_t*)0x7fff001fedac = 0xca;
    *(uint64_t*)0x7fff001feda8 = v5029;

    // 0x14190d26e: cmp qword ptr [rbp - 0x90], r8
    *(bytes<0>*)<sym> = v4906;

    // 0x14190d299: cmp rcx, r8
    *(bytes<0>*)<sym> = v5053;

    // 0x14190d2b4: cmp r14, r15
    *(bytes<0>*)<sym> = v5071;

    // 0x14190d2c6: cmp r14, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14190d2e0: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fecb7 = t411;
    *(uint8_t*)0x7fff001fecb6 = t412;
    *(uint8_t*)0x7fff001fecb5 = t413;
    *(uint8_t*)0x7fff001fecb4 = t414;
    *(uint8_t*)0x7fff001fecb3 = t415;
    *(uint8_t*)0x7fff001fecb2 = t416;
    *(uint8_t*)0x7fff001fecb1 = t417;
    *(uint64_t*)0x7fff001fecb0 = v5288;

    // 0x14190d2f1: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x46;
    *(uint8_t*)0x7fff001feda6 = 0x50;
    *(uint8_t*)0x7fff001feda5 = 0x54;
    *(uint8_t*)0x7fff001feda4 = 0x5b;
    *(uint8_t*)0x7fff001feda3 = 0x62;
    *(uint8_t*)0x7fff001feda2 = 0x92;
    *(uint8_t*)0x7fff001feda1 = 0x1b;
    *(uint64_t*)0x7fff001feda0 = v5318;

    // 0x14190d35a: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5428;

    // 0x14190d394: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xbd;
    *(uint8_t*)0x7fff001fedde = 0xfa;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0x60;
    *(uint8_t*)0x7fff001feddb = 0xd3;
    *(uint8_t*)0x7fff001fedda = 0xbc;
    *(uint8_t*)0x7fff001fedd9 = 0xaf;
    *(uint64_t*)0x7fff001fedd8 = v5500;

    // 0x14190d3fe: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5619;

    // 0x14190d415: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x32b396a0435c4910;

    // 0x14190d41b: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14190d458: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fecb7 = t418;
    *(uint8_t*)0x7fff001fecb6 = t419;
    *(uint8_t*)0x7fff001fecb5 = t420;
    *(uint8_t*)0x7fff001fecb4 = t421;
    *(uint8_t*)0x7fff001fecb3 = t422;
    *(uint8_t*)0x7fff001fecb2 = t423;
    *(uint8_t*)0x7fff001fecb1 = t424;
    *(uint64_t*)0x7fff001fecb0 = v5711;

    // 0x14190d470: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x643a73d1c2d18435;

    // 0x14190d477: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14190d4b8: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001fecb7 = t425;
    *(uint8_t*)0x7fff001fecb6 = t426;
    *(uint8_t*)0x7fff001fecb5 = t427;
    *(uint8_t*)0x7fff001fecb4 = t428;
    *(uint8_t*)0x7fff001fecb3 = t429;
    *(uint8_t*)0x7fff001fecb2 = t430;
    *(uint8_t*)0x7fff001fecb1 = t431;
    *(uint64_t*)0x7fff001fecb0 = v5804;

    // 0x14190d4d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f1ad1b2111244a9;

    // 0x14190d4e3: mov dword ptr [rbp - 0xcc], r8d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x14190d524: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001fecb7 = t432;
    *(uint8_t*)0x7fff001fecb6 = t433;
    *(uint8_t*)0x7fff001fecb5 = t434;
    *(uint8_t*)0x7fff001fecb4 = t435;
    *(uint8_t*)0x7fff001fecb3 = t436;
    *(uint8_t*)0x7fff001fecb2 = t437;
    *(uint8_t*)0x7fff001fecb1 = t438;
    *(uint64_t*)0x7fff001fecb0 = v5921;

    // 0x14190d537: mov qword ptr [r11 + r12], rcx
    *(uint64_t*)0x7fff001fecb0 = v5938;

    // 0x14190d545: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xcb;
    *(uint8_t*)0x7fff001fed16 = 0x6f;
    *(uint8_t*)0x7fff001fed15 = 0x7e;
    *(uint8_t*)0x7fff001fed14 = 0x46;
    *(uint8_t*)0x7fff001fed13 = 0x8a;
    *(uint8_t*)0x7fff001fed12 = 0x41;
    *(uint8_t*)0x7fff001fed11 = 0x66;
    *(uint64_t*)0x7fff001fed10 = v5964;

    // 0x14190d56b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6012;

    // 0x14190d5f2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6169;

    // 0x14190d607: cmp rdi, rax
    *(bytes<0>*)<sym> = t439;

    // 0x14190d641: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001fecb7 = 0xd9;
    *(uint8_t*)0x7fff001fecb6 = 0x8c;
    *(uint8_t*)0x7fff001fecb5 = 0xe3;
    *(uint8_t*)0x7fff001fecb4 = 0xf6;
    *(uint8_t*)0x7fff001fecb3 = 0x56;
    *(uint8_t*)0x7fff001fecb2 = 0x19;
    *(uint8_t*)0x7fff001fecb1 = 0x26;
    *(uint64_t*)0x7fff001fecb0 = v5936;

    // 0x14190d659: cmp rdi, rax
    *(bytes<0>*)<sym> = t440;

    // 0x14190d660: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t441;
    *(uint8_t*)0x7fff001fee2e = t441;

    // 0x14190d69b: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v6340;

    // 0x14190d6b3: cmp rdi, rax
    *(bytes<0>*)<sym> = t442;

    // 0x14190d6ba: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t443;
    *(uint8_t*)0x7fff001fee2f = t443;

    // 0x14190d7ab: mov ebx, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x14190d7b4: movzx edi, bl
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x14190d7b7: and edi, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x14190d7ba: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v6682;

    // 0x14190d7ea: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6737;

    // 0x14190d836: cmp r12, rcx
    *(bytes<0>*)<sym> = t455;

    // 0x14190d86f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v6900;

    // 0x14190d88f: movzx ecx, bl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x14190d892: and edi, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x14190d894: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v6967;

    // 0x14190d8b6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t473;
    *(uint8_t*)0x7fff001fedee = t474;
    *(uint8_t*)0x7fff001feded = t475;
    *(uint8_t*)0x7fff001fedec = t476;
    *(uint8_t*)0x7fff001fedeb = t477;
    *(uint8_t*)0x7fff001fedea = t478;
    *(uint8_t*)0x7fff001fede9 = t479;
    *(uint64_t*)0x7fff001fede8 = v7015;

    // 0x14190d9f8: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v7421;

    // 0x14190d9fb: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v7411;

    // 0x14190da61: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t494;
    *(uint8_t*)0x7fff001fee76 = t495;
    *(uint8_t*)0x7fff001fee75 = t496;
    *(uint8_t*)0x7fff001fee74 = t497;
    *(uint8_t*)0x7fff001fee73 = t498;
    *(uint8_t*)0x7fff001fee72 = t499;
    *(uint8_t*)0x7fff001fee71 = t500;
    *(uint64_t*)0x7fff001fee70 = v7554;

    // 0x14190da91: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t501;
    *(uint8_t*)0x7fff001fed9e = t502;
    *(uint8_t*)0x7fff001fed9d = t503;
    *(uint8_t*)0x7fff001fed9c = t504;
    *(uint8_t*)0x7fff001fed9b = t505;
    *(uint8_t*)0x7fff001fed9a = t506;
    *(uint8_t*)0x7fff001fed99 = t507;
    *(uint64_t*)0x7fff001fed98 = v7541;

    // 0x14190daa2: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t508;
    *(uint8_t*)0x7fff001fee8e = t509;
    *(uint8_t*)0x7fff001fee8d = t510;
    *(uint8_t*)0x7fff001fee8c = t511;
    *(uint8_t*)0x7fff001fee8b = t512;
    *(uint8_t*)0x7fff001fee8a = t513;
    *(uint8_t*)0x7fff001fee89 = t514;
    *(uint64_t*)0x7fff001fee88 = v7638;

    // 0x14190dabe: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t515;
    *(uint8_t*)0x7fff001feece = t516;
    *(uint8_t*)0x7fff001feecd = t517;
    *(uint8_t*)0x7fff001feecc = t518;
    *(uint8_t*)0x7fff001feecb = t519;
    *(uint8_t*)0x7fff001feeca = t520;
    *(uint8_t*)0x7fff001feec9 = t521;
    *(uint64_t*)0x7fff001feec8 = v7673;

    // 0x14190dadd: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t522;
    *(uint8_t*)0x7fff001fef2e = t523;
    *(uint8_t*)0x7fff001fef2d = t524;
    *(uint8_t*)0x7fff001fef2c = t525;
    *(uint8_t*)0x7fff001fef2b = t526;
    *(uint8_t*)0x7fff001fef2a = t527;
    *(uint8_t*)0x7fff001fef29 = t528;
    *(uint64_t*)0x7fff001fef28 = v7708;

    // 0x14190db3d: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t529;
    *(uint8_t*)0x7fff001fef36 = t530;
    *(uint8_t*)0x7fff001fef35 = t531;
    *(uint8_t*)0x7fff001fef34 = t532;
    *(uint8_t*)0x7fff001fef33 = t533;
    *(uint8_t*)0x7fff001fef32 = t534;
    *(uint8_t*)0x7fff001fef31 = t535;
    *(uint64_t*)0x7fff001fef30 = v7841;

    // 0x14190db76: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v7917;

    // 0x14190dbeb: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t543;
    *(uint8_t*)0x7fff001fef96 = t544;
    *(uint8_t*)0x7fff001fef95 = t545;
    *(uint8_t*)0x7fff001fef94 = t546;
    *(uint8_t*)0x7fff001fef93 = t547;
    *(uint8_t*)0x7fff001fef92 = t548;
    *(uint8_t*)0x7fff001fef91 = t549;
    *(uint64_t*)0x7fff001fef90 = v7981;

    // 0x14190dc3d: movzx eax, al
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x14190dc40: and eax, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x14190dc43: or eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x14190dc45: or eax, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x14190dc60: mov qword ptr [r15 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v7741;

    // 0x14190dc67: mov qword ptr [r15 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t562;
    *(uint8_t*)0x7fff001fefae = t563;
    *(uint8_t*)0x7fff001fefad = t564;
    *(uint8_t*)0x7fff001fefac = t565;
    *(uint8_t*)0x7fff001fefab = t566;
    *(uint8_t*)0x7fff001fefaa = t567;
    *(uint8_t*)0x7fff001fefa9 = t568;
    *(uint64_t*)0x7fff001fefa8 = v8179;

    // 0x14190dc6e: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t569;
    *(uint8_t*)0x7fff001fefa6 = t570;
    *(uint8_t*)0x7fff001fefa5 = t571;
    *(uint8_t*)0x7fff001fefa4 = t572;
    *(uint8_t*)0x7fff001fefa3 = t573;
    *(uint8_t*)0x7fff001fefa2 = t574;
    *(uint8_t*)0x7fff001fefa1 = t575;
    *(uint64_t*)0x7fff001fefa0 = v8171;

    // 0x14190dd5b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
    *(uint64_t*)0x7fff001fefb0 = v8448;

    // 0x14190dd99: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t583;
    *(uint8_t*)0x7fff001fefde = t584;
    *(uint8_t*)0x7fff001fefdd = t585;
    *(uint8_t*)0x7fff001fefdc = t586;
    *(uint8_t*)0x7fff001fefdb = t587;
    *(uint8_t*)0x7fff001fefda = t588;
    *(uint8_t*)0x7fff001fefd9 = t589;
    *(uint64_t*)0x7fff001fefd8 = v8515;

    // 0x14190ddb2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t590;
    *(uint8_t*)0x7fff001fefe6 = t591;
    *(uint8_t*)0x7fff001fefe5 = t592;
    *(uint8_t*)0x7fff001fefe4 = t593;
    *(uint8_t*)0x7fff001fefe3 = t594;
    *(uint8_t*)0x7fff001fefe2 = t595;
    *(uint8_t*)0x7fff001fefe1 = t596;
    *(uint64_t*)0x7fff001fefe0 = v8544;

    // 0x1403a9588: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x1403a958d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t597;

    // 0x1403a9595: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1403a9599;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t598;
    *(uint8_t*)0x4650545b62921b7e = t598;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t599;
    *(uint8_t*)0x4650545b62921b7e = t599;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t600;
    *(uint8_t*)0x4650545b62921b7e = t600;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t601;
    *(uint8_t*)0x4650545b62921b7e = t601;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t602;
    *(uint8_t*)0x4650545b62921b7e = t602;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t603;
    *(uint8_t*)0x4650545b62921b7e = t603;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t604;
    *(uint8_t*)0x4650545b62921b7e = t604;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t605;
    *(uint8_t*)0x4650545b62921b7e = t605;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t606;
    *(uint8_t*)0x4650545b62921b7e = t606;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t607;
    *(uint8_t*)0x4650545b62921b7e = t607;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t608;
    *(uint8_t*)0x4650545b62921b7e = t608;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t609;
    *(uint8_t*)0x4650545b62921b7e = t609;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t610;
    *(uint8_t*)0x4650545b62921b7e = t610;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t611;
    *(uint8_t*)0x4650545b62921b7e = t611;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t612;
    *(uint8_t*)0x4650545b62921b7e = t612;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t613;
    *(uint8_t*)0x4650545b62921b7e = t613;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t614;
    *(uint8_t*)0x4650545b62921b7e = t614;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t615;
    *(uint8_t*)0x4650545b62921b7e = t615;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t616;
    *(uint8_t*)0x4650545b62921b7e = t616;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t617;
    *(uint8_t*)0x4650545b62921b7e = t617;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t618;
    *(uint8_t*)0x4650545b62921b7e = t618;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t619;
    *(uint8_t*)0x4650545b62921b7e = t619;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t620;
    *(uint8_t*)0x4650545b62921b7e = t620;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t621;
    *(uint8_t*)0x4650545b62921b7e = t621;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t622;
    *(uint8_t*)0x4650545b62921b7e = t622;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t623;
    *(uint8_t*)0x4650545b62921b7e = t623;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t624;
    *(uint8_t*)0x4650545b62921b7e = t624;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t625;
    *(uint8_t*)0x4650545b62921b7e = t625;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t626;
    *(uint8_t*)0x4650545b62921b7e = t626;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t627;
    *(uint8_t*)0x4650545b62921b7e = t627;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t628;
    *(uint8_t*)0x4650545b62921b7e = t628;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t629;
    *(uint8_t*)0x4650545b62921b7e = t629;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t630;
    *(uint8_t*)0x4650545b62921b7e = t630;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t631;
    *(uint8_t*)0x4650545b62921b7e = t631;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t632;
    *(uint8_t*)0x4650545b62921b7e = t632;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t633;
    *(uint8_t*)0x4650545b62921b7e = t633;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t634;
    *(uint8_t*)0x4650545b62921b7e = t634;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t635;
    *(uint8_t*)0x4650545b62921b7e = t635;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t636;
    *(uint8_t*)0x4650545b62921b7e = t636;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t637;
    *(uint8_t*)0x4650545b62921b7e = t637;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t638;
    *(uint8_t*)0x4650545b62921b7e = t638;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t639;
    *(uint8_t*)0x4650545b62921b7e = t639;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t640;
    *(uint8_t*)0x4650545b62921b7e = t640;
```
