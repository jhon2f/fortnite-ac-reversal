# Devirtualized pseudocode — chain driver_14049340b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049340b` |
| seed | `0x4d96f9be2e366759` |
| insns_emulated | `4000` |
| expected_insns | `1379` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf976` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1269 |
| raw mem_writes | 6512 |
| stmts after lifting | 2743 |
| constant-only writes before fold | 1713 |
| constant-only writes after fold  | 1713 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 1027 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.79 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf978
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3430)
    t2 = (v3444 + v3209)
    t3 = (v3446 + v3209)
    t4 = zext<?>(v6533)
    t5 = zext<?>(v6568)
    t6 = zext<?>(v6593)
    t7 = zext<?>(v6601)
    t8 = zext<?>(v6609)
    t9 = (v6581 << 0x1e)
   t10 = zext<?>(v6636)
   t11 = zext<?>(v6687)
   t12 = concat(extract<63:8>(v6688), extract<7:0>(v6687))
   t13 = (v6626 & v6727)
   t14 = zext<?>(v6737)
   t15 = (v6738 << 0x3c)
   t16 = (v6729 | v6740)
   t17 = (v6747 - v6662)
   t18 = (v6951 - v6683)
   t19 = (v7269 ^ v7265)
   t20 = (v7271 * v7265)
   t21 = (v7282 >> 0x3c)
   t22 = (v7291 >> 0x20)
   t23 = (v7293 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
   t24 = (v7300 ^ v7278)
   t25 = (v7331 * v7265)
   t26 = (v7344 ^ v7342)
   t27 = (v7346 * v7342)
   t28 = (v7357 >> 0x3c)
   t29 = (v7366 >> 0x20)
   t30 = (v7368 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
   t31 = (v7375 ^ v7353)
   t32 = (v7382 * v7342)
   t33 = (v7389 ^ v7338)
   t34 = (v7402 ^ v7400)
   t35 = (v7404 * v7400)
   t36 = (v7415 >> 0x3c)
   t37 = (v7424 >> 0x20)
   t38 = (v7426 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
   t39 = (v7440 ^ v7393)
   t40 = (v7433 ^ v7411)
   t41 = (v7449 * v7400)
   t42 = (v7456 ^ v7338)
   t43 = (v7467 ^ v7460)
   t44 = (v7469 | v7442)
   t45 = (v7485 ^ v7483)
   t46 = (v7487 * v7483)
   t47 = (v7498 >> 0x3c)
   t48 = (v7507 >> 0x20)
   t49 = (v7509 >> (zext<64>(extract<7:0>(v7500)) & 0x3f))
   t50 = (v7516 ^ v7494)
   t51 = (v7523 * v7483)
   t52 = (v7530 ^ v7338)
   t53 = (v7541 ^ v7534)
   t54 = (v7543 | v7476)
   t55 = concat(0x0, ((v7614 == 1) ? 0x1 : 0x0))
   t56 = (v7622 ^ v7620)
   t57 = (v7624 * v7620)
   t58 = (v7635 >> 0x3c)
   t59 = (v7644 >> 0x20)
   t60 = (v7646 >> (zext<64>(extract<7:0>(v7637)) & 0x3f))
   t61 = zext<?>(v7677)
   t62 = (v7653 ^ v7631)
   t63 = (v7696 * v7620)
   t64 = (v7703 ^ v7338)
   t65 = (v7733 - v7725)
   t66 = (v7743 + v7735)
   t67 = (v7745 * v7678)
   t68 = (v7753 + v7725)
   t69 = (v7769 ^ v7767)
   t70 = (v7771 * v7767)
   t71 = (v7782 >> 0x3c)
   t72 = (v7791 >> 0x20)
   t73 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
   t74 = (v7809 ^ v7807)
   t75 = (v7811 * v7807)
   t76 = (v7822 >> 0x3c)
   t77 = (v7831 >> 0x20)
   t78 = (v7833 >> (zext<64>(extract<7:0>(v7824)) & 0x3f))
   t79 = (v7800 ^ v7778)
   t80 = (v7847 * v7767)
   t81 = (v7840 ^ v7818)
   t82 = (v7858 * v7807)
   t83 = (v7854 ^ v7865)
   t84 = (v7876 ^ v7869)
   t85 = (v7887 ^ v7885)
   t86 = (v7889 * v7885)
   t87 = (v7900 >> 0x3c)
   t88 = (v7909 >> 0x20)
   t89 = (v7911 >> (zext<64>(extract<7:0>(v7902)) & 0x3f))
   t90 = (v7918 ^ v7896)
   t91 = (v7925 * v7885)
   t92 = (v7932 ^ v7865)
   t93 = (v7943 ^ v7936)
   t94 = (v7954 ^ v7952)
   t95 = (v7958 * v7952)
   t96 = (v7969 >> 0x3c)
   t97 = (v7978 >> 0x20)
   t98 = (v7980 >> (zext<64>(extract<7:0>(v7971)) & 0x3f))
   t99 = (v7945 | v7878)
  t100 = (v7987 ^ v7965)
  t101 = (v8001 * v7952)
  t102 = (v8008 ^ v7865)
  t103 = (v8019 ^ v8012)
  t104 = (v8039 - v7765)
  t105 = (v8021 | v7994)
  t106 = concat(0x0, ((v8071 == 1) ? 0x1 : 0x0))
  t107 = (v7956 ^ v8097)
  t108 = (v8099 * v8097)
  t109 = (v8110 >> 0x3c)
  t110 = (v8119 >> 0x20)
  t111 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t112 = (v8128 ^ v8106)
  t113 = (v8135 * v8097)
  t114 = (v8142 ^ v7865)
  t115 = (v8164 - v7765)
  t116 = (v8195 + v8187)
  t117 = (v8417 - v8409)
  t118 = (v8631 - v7765)
  t119 = (v8665 + v8657)
  t120 = (v8409 + v3352)
  t121 = (v8691 + v8683)
  t122 = (v8730 - v7311)
  t123 = (v8740 + v8732)
  t124 = (v8756 - v8758)
  t125 = (v8770 + v8758)
  t126 = (v8782 - v8774)
  t127 = (v8830 * v8838)
  t128 = (v8742 * v8838)
  t129 = (v8883 * v8838)
  t130 = (v8920 * v8784)
  t131 = (v8926 - v8774)
  t132 = (v8774 + v8922)
  t133 = (v8928 - v8922)
  t134 = (v8784 - v8922)
  t135 = (v8913 | v8768)
  t136 = (v9047 * v9049)
  t137 = (v9055 - v9051)
  t138 = (v9049 - v9051)
  t139 = (v9051 + v9085)
  t140 = (v8758 - v9130)
  t141 = (v9145 + v9137)
  t142 = (v9157 + v9201)
  t143 = (v9233 - v9226)
  t144 = (v9243 + v9235)
  t145 = (v9259 + v9253)
  t146 = (v9286 * v9288)
  t147 = (v9288 + v9294)
  t148 = (v9290 + v9294)
  t149 = (v9296 * v9020)
  t150 = (v9039 - v9312)
  t151 = (v9304 - v9312)
  t152 = (v9312 + v9085)
  t153 = (v9387 + v9389)
  t154 = (v9393 - v9391)
  t155 = (v9418 - v9389)
  t156 = (v9442 + v9434)
  t157 = (v9452 + v9389)
  t158 = (v9462 - v9454)
  t159 = (v9474 - v9389)
  t160 = (v9020 * v9608)
  t161 = (v9600 - v9610)
  t162 = (v9622 + v9614)
  t163 = (v9608 - v9610)
  t164 = (v9610 + v9344)
  t165 = (v8855 + v7311)
  t166 = (v9703 - v9695)
  t167 = (v9719 - v9695)
  t168 = (v9739 + v9737)
  t169 = (v9755 - v9695)
  t170 = (v9781 + v9773)
  t171 = (v9695 + v3352)
  t172 = (v9815 + v9807)
  t173 = (v8873 - v9848)
  t174 = (v9858 + v9850)
  t175 = (v9880 + v9872)
  t176 = (v9902 + v9894)
  t177 = (v9924 + v9916)
  t178 = (v9938 + v9848)
  t179 = (v9986 + v9978)
  t180 = (v9988 + v8705)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v3365)
  t266 = extract<55:48>(v3365)
  t267 = extract<47:40>(v3365)
  t268 = extract<39:32>(v3365)
  t269 = extract<31:24>(v3365)
  t270 = extract<23:16>(v3365)
  t271 = extract<15:8>(v3365)
  t272 = extract<63:56>(v3391)
  t273 = extract<55:48>(v3391)
  t274 = extract<47:40>(v3391)
  t275 = extract<39:32>(v3391)
  t276 = extract<31:24>(v3391)
  t277 = extract<23:16>(v3391)
  t278 = extract<15:8>(v3391)
  t279 = extract<63:56>(v3404)
  t280 = extract<55:48>(v3404)
  t281 = extract<47:40>(v3404)
  t282 = extract<39:32>(v3404)
  t283 = extract<31:24>(v3404)
  t284 = extract<23:16>(v3404)
  t285 = extract<15:8>(v3404)
  t286 = extract<63:56>(v3417)
  t287 = extract<55:48>(v3417)
  t288 = extract<47:40>(v3417)
  t289 = extract<39:32>(v3417)
  t290 = extract<31:24>(v3417)
  t291 = extract<23:16>(v3417)
  t292 = extract<15:8>(v3417)
  t293 = extract<31:0>(v2053)
  t294 = extract<63:56>(v3431)
  t295 = extract<55:48>(v3431)
  t296 = extract<47:40>(v3431)
  t297 = extract<39:32>(v3431)
  t298 = extract<63:56>(v3463)
  t299 = extract<55:48>(v3463)
  t300 = extract<47:40>(v3463)
  t301 = extract<39:32>(v3463)
  t302 = extract<31:24>(v3463)
  t303 = extract<23:16>(v3463)
  t304 = extract<15:8>(v3463)
  t305 = extract<63:56>(v3482)
  t306 = extract<55:48>(v3482)
  t307 = extract<47:40>(v3482)
  t308 = extract<39:32>(v3482)
  t309 = extract<31:24>(v3482)
  t310 = extract<23:16>(v3482)
  t311 = extract<15:8>(v3482)
  t312 = extract<31:0>((v6531 * 0x8))
  t313 = extract<31:0>((v6531 * 0x4))
  t314 = (v6568 & 0x3fffffff)
  t315 = (0x3fffffff & v6568)
  t316 = (v3430 >> 0x1b)
  t317 = (v3430 >> 0x1c)
  t318 = extract<7:0>(v6687)
  t319 = zext<?>(v6736)
  t320 = (extract<31:0>(v7618) & 0x1)
  t321 = extract<63:56>(v7678)
  t322 = extract<55:48>(v7678)
  t323 = extract<47:40>(v7678)
  t324 = extract<39:32>(v7678)
  t325 = extract<31:24>(v7677)
  t326 = extract<23:16>(v7677)
  t327 = extract<15:8>(v7677)
  t328 = extract<63:56>(v7707)
  t329 = extract<55:48>(v7707)
  t330 = extract<47:40>(v7707)
  t331 = extract<39:32>(v7707)
  t332 = extract<31:24>(v7707)
  t333 = extract<23:16>(v7707)
  t334 = extract<15:8>(v7707)
  t335 = extract<63:56>(v8146)
  t336 = extract<55:48>(v8146)
  t337 = extract<47:40>(v8146)
  t338 = extract<39:32>(v8146)
  t339 = extract<31:24>(v8146)
  t340 = extract<23:16>(v8146)
  t341 = extract<15:8>(v8146)
  t342 = extract<63:56>(v7765)
  t343 = extract<55:48>(v7765)
  t344 = extract<47:40>(v7765)
  t345 = extract<39:32>(v7765)
  t346 = extract<31:24>(v7765)
  t347 = extract<23:16>(v7765)
  t348 = extract<15:8>(v7765)
  t349 = extract<63:56>(v8705)
  t350 = extract<55:48>(v8705)
  t351 = extract<47:40>(v8705)
  t352 = extract<39:32>(v8705)
  t353 = extract<31:24>(v8705)
  t354 = extract<23:16>(v8705)
  t355 = extract<15:8>(v8705)
  t356 = extract<63:56>(v8840)
  t357 = extract<55:48>(v8840)
  t358 = extract<47:40>(v8840)
  t359 = extract<39:32>(v8840)
  t360 = extract<31:24>(v8840)
  t361 = extract<23:16>(v8840)
  t362 = extract<15:8>(v8840)
  t363 = extract<63:56>(v8891)
  t364 = extract<55:48>(v8891)
  t365 = extract<47:40>(v8891)
  t366 = extract<39:32>(v8891)
  t367 = extract<31:24>(v8891)
  t368 = extract<23:16>(v8891)
  t369 = extract<15:8>(v8891)
  t370 = extract<63:56>(v8996)
  t371 = extract<55:48>(v8996)
  t372 = extract<47:40>(v8996)
  t373 = extract<39:32>(v8996)
  t374 = extract<31:24>(v8996)
  t375 = extract<23:16>(v8996)
  t376 = extract<15:8>(v8996)
  t377 = extract<63:56>(v8986)
  t378 = extract<55:48>(v8986)
  t379 = extract<47:40>(v8986)
  t380 = extract<39:32>(v8986)
  t381 = extract<31:24>(v8986)
  t382 = extract<23:16>(v8986)
  t383 = extract<15:8>(v8986)
  t384 = extract<63:56>(v9107)
  t385 = extract<55:48>(v9107)
  t386 = extract<47:40>(v9107)
  t387 = extract<39:32>(v9107)
  t388 = extract<31:24>(v9107)
  t389 = extract<23:16>(v9107)
  t390 = extract<15:8>(v9107)
  t391 = extract<63:56>(v9205)
  t392 = extract<55:48>(v9205)
  t393 = extract<47:40>(v9205)
  t394 = extract<39:32>(v9205)
  t395 = extract<31:24>(v9205)
  t396 = extract<23:16>(v9205)
  t397 = extract<15:8>(v9205)
  t398 = extract<63:56>(v9267)
  t399 = extract<55:48>(v9267)
  t400 = extract<47:40>(v9267)
  t401 = extract<39:32>(v9267)
  t402 = extract<31:24>(v9267)
  t403 = extract<23:16>(v9267)
  t404 = extract<15:8>(v9267)
  t405 = extract<63:56>(v9366)
  t406 = extract<55:48>(v9366)
  t407 = extract<47:40>(v9366)
  t408 = extract<39:32>(v9366)
  t409 = extract<31:24>(v9366)
  t410 = extract<23:16>(v9366)
  t411 = extract<15:8>(v9366)
  t412 = extract<63:56>(v9572)
  t413 = extract<55:48>(v9572)
  t414 = extract<47:40>(v9572)
  t415 = extract<39:32>(v9572)
  t416 = extract<31:24>(v9572)
  t417 = extract<23:16>(v9572)
  t418 = extract<15:8>(v9572)
  t419 = extract<63:56>(v9676)
  t420 = extract<55:48>(v9676)
  t421 = extract<47:40>(v9676)
  t422 = extract<39:32>(v9676)
  t423 = extract<31:24>(v9676)
  t424 = extract<23:16>(v9676)
  t425 = extract<15:8>(v9676)
  t426 = extract<63:56>(v9829)
  t427 = extract<55:48>(v9829)
  t428 = extract<47:40>(v9829)
  t429 = extract<39:32>(v9829)
  t430 = extract<31:24>(v9829)
  t431 = extract<23:16>(v9829)
  t432 = extract<15:8>(v9829)
  t433 = extract<7:0>(v10064)
  t434 = (0x2 * extract<7:0>(v10064))
  t435 = (0x3 * extract<7:0>(v10064))
  t436 = (0x4 * extract<7:0>(v10064))
  t437 = (0x5 * extract<7:0>(v10064))
  t438 = (0x6 * extract<7:0>(v10064))
  t439 = (0x7 * extract<7:0>(v10064))
  t440 = (0x8 * extract<7:0>(v10064))
  t441 = (0x9 * extract<7:0>(v10064))
  t442 = (0xa * extract<7:0>(v10064))
  t443 = (0xb * extract<7:0>(v10064))
  t444 = (0xc * extract<7:0>(v10064))
  t445 = (0xd * extract<7:0>(v10064))
  t446 = (0xe * extract<7:0>(v10064))
  t447 = (0xf * extract<7:0>(v10064))
  t448 = (0x10 * extract<7:0>(v10064))
  t449 = (0x11 * extract<7:0>(v10064))
  t450 = (0x12 * extract<7:0>(v10064))
  t451 = (0x13 * extract<7:0>(v10064))
  t452 = (0x14 * extract<7:0>(v10064))
  t453 = (0x15 * extract<7:0>(v10064))
  t454 = (0x16 * extract<7:0>(v10064))
  t455 = (0x17 * extract<7:0>(v10064))
  t456 = (0x18 * extract<7:0>(v10064))
  t457 = (0x19 * extract<7:0>(v10064))
  t458 = (0x1a * extract<7:0>(v10064))
  t459 = (0x1b * extract<7:0>(v10064))
  t460 = (0x1c * extract<7:0>(v10064))
  t461 = (0x1d * extract<7:0>(v10064))
  t462 = (0x1e * extract<7:0>(v10064))
  t463 = (0x1f * extract<7:0>(v10064))
  t464 = (0x20 * extract<7:0>(v10064))
  t465 = (0x21 * extract<7:0>(v10064))
  t466 = (0x22 * extract<7:0>(v10064))
  t467 = (0x23 * extract<7:0>(v10064))
  t468 = (0x24 * extract<7:0>(v10064))
  t469 = (0x25 * extract<7:0>(v10064))
  t470 = (0x26 * extract<7:0>(v10064))
  t471 = (0x27 * extract<7:0>(v10064))
  t472 = (0x28 * extract<7:0>(v10064))
  t473 = (0x29 * extract<7:0>(v10064))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141588ac3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14122c273: mov rbp, rsp
    rbp = v2770;

    // 0x14122c27d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14122c285: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14122c2a1: mov rsi, rdi
    rsi = v2805;

    // 0x14122c2a4: mov r14, rdi
    r14 = v2805;

    // 0x14122c2b2: mov rcx, rsi
    rcx = v2811;

    // 0x14122c302: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14122c325: imul rdi, r15
    rdi = v2853;

    // 0x14122c336: mov r9, rsi
    r9 = v2924;

    // 0x14122c339: xor r9, r8
    r9 = v2970;

    // 0x14122c340: mov rcx, r9
    rcx = v2981;

    // 0x14122c347: mov rdx, r9
    rdx = v2981;

    // 0x14122c365: mov r8, rsi
    r8 = v2924;

    // 0x14122c368: xor r8, rdi
    r8 = v3029;

    // 0x14122c36f: mov rcx, r8
    rcx = v3040;

    // 0x14122c376: mov r9, r8
    r9 = v3040;

    // 0x14122c3a1: mov r9, rsi
    r9 = v2924;

    // 0x14122c3a8: xor r9, rdi
    r9 = v3096;

    // 0x14122c3af: mov rcx, r9
    rcx = v3118;

    // 0x14122c3b6: mov r10, r9
    r10 = v3118;

    // 0x14122c3ca: mov rbx, rdx
    rbx = v3025;

    // 0x14122c412: mov r9, rsi
    r9 = v2924;

    // 0x14122c415: xor r9, r8
    r9 = v3233;

    // 0x14122c41c: mov rcx, r9
    rcx = v3244;

    // 0x14122c423: mov r10, r9
    r10 = v3244;

    // 0x14122c44e: mov rdx, rcx
    rdx = v3305;

    // 0x14122c463: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14122c47b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14122c486: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14122c49e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14122c4aa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14122c4b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14122c4c8: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x14122c4d4: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14122c4d9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14122c4f6: add rdi, r11
    rdi = t2;

    // 0x14122c500: add rdx, r11
    rdx = t3;

    // 0x14122c50a: mov r11, r14
    r11 = v2809;

    // 0x14122c50d: mov rax, r14
    rax = v2809;

    // 0x14122c510: sub rax, rcx
    rax = v3503;

    // 0x14122c517: imul rax, r15
    rax = v3505;

    // 0x14122c530: mov rax, rcx
    rax = v3450;

    // 0x14122c54f: mov r8, r10
    r8 = v3596;

    // 0x14122c556: or rdx, r8
    rdx = v3552;

    // 0x14122c559: mov r8, rcx
    r8 = v3450;

    // 0x14122c589: or rdx, r9
    rdx = v3669;

    // 0x14122c590: mov r9, r11
    r9 = v3501;

    // 0x14122c596: imul r9, r15
    r9 = v3696;

    // 0x14122c5b2: or rdx, rax
    rdx = v3721;

    // 0x14122c5cc: add rdx, rax
    rdx = v3799;

    // 0x14122c5d9: mov r9, qword ptr [rbp - 0x28]
    r9 = v2794;

    // 0x14122c5e0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2792;

    // 0x14122c5ef: sub rcx, rdx
    rcx = v3836;

    // 0x14122c5ff: mov r8, rax
    r8 = v3858;

    // 0x14122c648: add rcx, rdi
    rcx = v3917;

    // 0x14122c652: add rdx, r11
    rdx = v3501;

    // 0x14122c655: mov r15, r11
    r15 = v3501;

    // 0x14122c66a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3378;

    // 0x14122c687: mov r11, rcx
    r11 = v3995;

    // 0x14122c68a: mov r8, rcx
    r8 = v3995;

    // 0x14122c6a4: mov rax, rdi
    rax = v4070;

    // 0x14122c6ae: mov rdx, r8
    rdx = v4028;

    // 0x14122c6cc: or rsi, rcx
    rsi = v4130;

    // 0x14122c6d6: mov rax, r15
    rax = v3967;

    // 0x14122c6dc: mov r14, qword ptr [rbp - 0x10]
    r14 = v2956;

    // 0x14122c6e0: imul rax, r14
    rax = v4157;

    // 0x14122c6eb: mov rsi, r9
    rsi = v3817;

    // 0x14122c719: mov r8, rcx
    r8 = v4237;

    // 0x14122c73d: or rax, rcx
    rax = v4288;

    // 0x14122c747: mov r10, qword ptr [rbp - 0x40]
    r10 = v2924;

    // 0x14122c770: imul r15, r14
    r15 = v4367;

    // 0x14122c77b: mov rax, r10
    rax = v4313;

    // 0x14122c855: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3378;

    // 0x14122c86e: mov rdi, rax
    rdi = v4773;

    // 0x14122c898: or rsi, rax
    rsi = v4826;

    // 0x14122c8ac: imul rax, qword ptr [rbp - 0x10]
    rax = v4853;

    // 0x14122c8b8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2794;

    // 0x14122c8eb: mov rdi, rsi
    rdi = v4876;

    // 0x14122c8f2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2811;

    // 0x14122c906: imul r10, r8
    r10 = v4944;

    // 0x14122c90a: mov rbx, r8
    rbx = v4930;

    // 0x14122c931: mov r8, qword ptr [rbp - 0x20]
    r8 = v2911;

    // 0x14122c949: sub rax, rcx
    rax = v5019;

    // 0x14122c959: mov r14, qword ptr [rbp - 0x18]
    r14 = v2792;

    // 0x14122c960: add r10, rcx
    r10 = v5047;

    // 0x14122c963: mov r9, qword ptr [rbp - 0x60]
    r9 = v2892;

    // 0x14122c96b: add r10, rsi
    r10 = v5055;

    // 0x14122c99d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3524;

    // 0x14122c9a4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3450;

    // 0x14122c9b7: or rcx, rax
    rcx = v5186;

    // 0x14122c9ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122c9cc: sub rax, r10
    rax = v5208;

    // 0x14122c9eb: add r10, rdx
    r10 = v5230;

    // 0x14122c9ee: add r10, rax
    r10 = v5249;

    // 0x14122ca1f: imul rsi, rbx
    rsi = v5304;

    // 0x14122ca26: mov rax, r14
    rax = v5045;

    // 0x14122ca2f: mov r10, rax
    r10 = v5326;

    // 0x14122ca53: sub rax, rdx
    rax = v5363;

    // 0x14122ca63: add rdx, r10
    rdx = v5342;

    // 0x14122ca6a: add rdx, rcx
    rdx = v5393;

    // 0x14122ca77: mov rax, qword ptr [rbp - 0x40]
    rax = v2924;

    // 0x14122ca7b: mov rdx, rax
    rdx = v5426;

    // 0x14122ca85: mov r13, rax
    r13 = v5426;

    // 0x14122ca88: mov r12, rax
    r12 = v5426;

    // 0x14122ca99: mov rcx, r8
    rcx = v5466;

    // 0x14122caa7: mov rax, rsi
    rax = v5479;

    // 0x14122cab5: add rax, r10
    rax = v5492;

    // 0x14122cab8: mov r9, rax
    r9 = v5496;

    // 0x14122cabb: add rax, rcx
    rax = v5472;

    // 0x14122cac8: mov rbx, rax
    rbx = v5506;

    // 0x14122cace: add rbx, rbx
    rbx = v5518;

    // 0x14122cad1: mov rcx, rax
    rcx = v5506;

    // 0x14122cad4: add rax, rdx
    rax = v5514;

    // 0x14122cad7: mov rdi, rax
    rdi = v5535;

    // 0x14122cada: sub rax, rbx
    rax = v5535;

    // 0x14122cafb: mov r14, r12
    r14 = v5450;

    // 0x14122cb2f: mov r11, rcx
    r11 = v5576;

    // 0x14122cb89: mov rdx, r12
    rdx = v5450;

    // 0x14122cb8c: mov rbx, r12
    rbx = v5450;

    // 0x14122cba0: mov r12, r9
    r12 = v5850;

    // 0x14122cbb5: add r12, rax
    r12 = v5863;

    // 0x14122cbbf: mov rsi, rdi
    rsi = v5886;

    // 0x14122cbc6: add rsi, r12
    rsi = v5878;

    // 0x14122cc09: mov r12, rcx
    r12 = v5988;

    // 0x14122cc0c: mov r10, rsi
    r10 = v5899;

    // 0x14122cc35: mov rax, qword ptr [rbp - 0x58]
    rax = v3676;

    // 0x14122cc39: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3704;

    // 0x14122cc6c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2924;

    // 0x14122cc91: mov rdx, r8
    rdx = v5927;

    // 0x14122cc9a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5909;

    // 0x14122ccab: mov rax, qword ptr [rbp - 0x98]
    rax = v3940;

    // 0x14122ccb2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3959;

    // 0x14122ccb9: mov r12, qword ptr [rbp - 0x88]
    r12 = v3980;

    // 0x14122cd21: mov r9, qword ptr [rbp - 0x128]
    r9 = v4137;

    // 0x14122cd28: mov r10, qword ptr [rbp - 0x120]
    r10 = v4167;

    // 0x14122cd5c: mov r8, rax
    r8 = v6500;

    // 0x14122cd66: mov r9, qword ptr [rbp - 0x40]
    r9 = v2924;

    // 0x14122cd6a: mov rax, r9
    rax = v6520;

    // 0x14122cd71: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3431;

    // 0x14122cd75: lea edx, [rsi*8]
    rdx = t4;

    // 0x14122cd7e: mov rax, qword ptr [rbp - 0x28]
    rax = v2794;

    // 0x14122cd8d: lea eax, [rax + rsi*4]
    rax = t5;

    // 0x14122cd90: add r13d, eax
    r13 = t5;

    // 0x14122cd93: mov ecx, r13d
    rcx = t5;

    // 0x14122cd96: sub r13d, edx
    r13 = t5;

    // 0x14122cd99: mov edx, eax
    rdx = t5;

    // 0x14122cda0: and edx, eax
    rdx = t6;

    // 0x14122cda2: and ecx, eax
    rcx = t7;

    // 0x14122cda4: and eax, r13d
    rax = t8;

    // 0x14122cda7: mov ebx, eax
    rbx = t8;

    // 0x14122cda9: shl r13, 0x1e
    r13 = t9;

    // 0x14122cdad: add r13, qword ptr [rbp - 0x10]
    r13 = v6619;

    // 0x14122cdb1: mov rax, rsi
    rax = v6531;

    // 0x14122cdb4: shr eax, 0x1b
    rax = t10;

    // 0x14122cdb7: mov rdi, r9
    rdi = v6520;

    // 0x14122cdc0: mov rax, r8
    rax = v6507;

    // 0x14122cdc3: mov r12, qword ptr [rbp - 0x18]
    r12 = v5805;

    // 0x14122cdce: imul rax, qword ptr [rbp - 0x38]
    rax = v6664;

    // 0x14122cdd3: shr esi, 0x1c
    rsi = t11;

    // 0x14122cdd8: adc sil, byte ptr [rbp - 0x80]
    rsi = t12;

    // 0x14122cdde: sbb sil, dil
    rsi = t12;

    // 0x14122cdeb: and r13, rcx
    r13 = t13;

    // 0x14122cdee: movzx ecx, sil
    rcx = t14;

    // 0x14122cdf2: shl rcx, 0x3c
    rcx = t15;

    // 0x14122cdf6: or r13, rcx
    r13 = t16;

    // 0x14122cdfe: mov r14, r9
    r14 = v6520;

    // 0x14122ce04: mov rbx, r9
    rbx = v6520;

    // 0x14122ce07: mov r8, r9
    r8 = v6520;

    // 0x14122ce18: mov rdx, rsi
    rdx = v6783;

    // 0x14122ce26: mov rcx, r9
    rcx = v6796;

    // 0x14122ce34: add rcx, r11
    rcx = v6809;

    // 0x14122ce37: mov r10, rcx
    r10 = v6813;

    // 0x14122ce3a: add rcx, rdx
    rcx = v6789;

    // 0x14122ce57: add r15, r15
    r15 = v6849;

    // 0x14122ce64: add rcx, rdi
    rcx = v6864;

    // 0x14122ce67: mov rdi, rcx
    rdi = v6866;

    // 0x14122ce6a: sub rcx, r15
    rcx = v6866;

    // 0x14122ce74: mov r15, r8
    r15 = v6767;

    // 0x14122ce9c: sub r13, r12
    r13 = t17;

    // 0x14122ce9f: sub r13, rax
    r13 = t18;

    // 0x14122ceab: add rbx, r13
    rbx = v6971;

    // 0x14122cebb: mov r14, rdx
    r14 = v6840;

    // 0x14122cecc: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4295;

    // 0x14122ced3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4375;

    // 0x14122ceec: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4833;

    // 0x14122cef3: mov r8, qword ptr [rbp - 0x110]
    r8 = v4861;

    // 0x14122cf5b: sub r14, r13
    r14 = v7175;

    // 0x14122cf63: add r14, rbx
    r14 = v6973;

    // 0x14122cf77: mov r13, qword ptr [rbp - 0x40]
    r13 = v2924;

    // 0x14122cf7b: mov rax, r13
    rax = v7216;

    // 0x14122cf7e: xor rax, rdx
    rax = v7214;

    // 0x14122cf85: mov rcx, rax
    rcx = v7227;

    // 0x14122cf8c: mov rsi, rax
    rsi = v7227;

    // 0x14122cf99: mov r9, rsi
    r9 = v7256;

    // 0x14122cfa6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3404;

    // 0x14122cfad: mov r8, rsi
    r8 = v7267;

    // 0x14122cfb0: xor r8, rdi
    r8 = t19;

    // 0x14122cfb3: imul r8, rdi
    r8 = t20;

    // 0x14122cfb7: mov rcx, r8
    rcx = v7278;

    // 0x14122cfba: shr rcx, 0x3c
    rcx = t21;

    // 0x14122cfbe: mov rax, r8
    rax = v7278;

    // 0x14122cfc1: shr rax, 0x20
    rax = t22;

    // 0x14122cfc5: shr rax, cl
    rax = t23;

    // 0x14122cfd0: mov r10, r9
    r10 = v7311;

    // 0x14122cfd7: xor rax, r8
    rax = t24;

    // 0x14122cfda: imul rax, rdi
    rax = t25;

    // 0x14122cfe8: mov r8, rsi
    r8 = v7267;

    // 0x14122cfeb: xor r8, rdi
    r8 = t26;

    // 0x14122cfee: imul r8, rdi
    r8 = t27;

    // 0x14122cff2: mov rcx, r8
    rcx = v7353;

    // 0x14122cff5: shr rcx, 0x3c
    rcx = t28;

    // 0x14122cff9: mov rdx, r8
    rdx = v7353;

    // 0x14122cffc: shr rdx, 0x20
    rdx = t29;

    // 0x14122d000: shr rdx, cl
    rdx = t30;

    // 0x14122d003: xor rdx, r8
    rdx = t31;

    // 0x14122d006: imul rdx, rdi
    rdx = t32;

    // 0x14122d00a: xor rdx, rax
    rdx = t33;

    // 0x14122d017: mov r8, rsi
    r8 = v7267;

    // 0x14122d01a: xor r8, rdi
    r8 = t34;

    // 0x14122d01d: imul r8, rdi
    r8 = t35;

    // 0x14122d021: mov rcx, r8
    rcx = v7411;

    // 0x14122d024: shr rcx, 0x3c
    rcx = t36;

    // 0x14122d028: mov r9, r8
    r9 = v7411;

    // 0x14122d02b: shr r9, 0x20
    r9 = t37;

    // 0x14122d02f: shr r9, cl
    r9 = t38;

    // 0x14122d03c: xor rcx, rdx
    rcx = t39;

    // 0x14122d03f: xor r9, r8
    r9 = t40;

    // 0x14122d042: imul r9, rdi
    r9 = t41;

    // 0x14122d046: xor r9, rax
    r9 = t42;

    // 0x14122d053: xor r8, r9
    r8 = t43;

    // 0x14122d056: or r8, rcx
    r8 = t44;

    // 0x14122d063: mov rdi, rsi
    rdi = v7267;

    // 0x14122d066: xor rdi, rdx
    rdi = t45;

    // 0x14122d069: imul rdi, rdx
    rdi = t46;

    // 0x14122d06d: mov rcx, rdi
    rcx = v7494;

    // 0x14122d070: shr rcx, 0x3c
    rcx = t47;

    // 0x14122d074: mov r9, rdi
    r9 = v7494;

    // 0x14122d077: shr r9, 0x20
    r9 = t48;

    // 0x14122d07b: shr r9, cl
    r9 = t49;

    // 0x14122d07e: xor r9, rdi
    r9 = t50;

    // 0x14122d081: imul r9, rdx
    r9 = t51;

    // 0x14122d085: xor r9, rax
    r9 = t52;

    // 0x14122d092: xor rcx, r9
    rcx = t53;

    // 0x14122d0a7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x14122d0ae: mov r10, qword ptr [rbp - 0x38]
    r10 = v4930;

    // 0x14122d0c6: sub rdx, rdi
    rdx = v7588;

    // 0x14122d0c9: imul rdx, r9
    rdx = v7590;

    // 0x14122d0d0: or rcx, r8
    rcx = t54;

    // 0x14122d0d3: sete r9b
    r9 = t55;

    // 0x14122d0d7: mov r15, r9
    r15 = v7616;

    // 0x14122d0e4: mov r9, rsi
    r9 = v7267;

    // 0x14122d0e7: xor r9, r8
    r9 = t56;

    // 0x14122d0ea: imul r9, r8
    r9 = t57;

    // 0x14122d0ee: mov rcx, r9
    rcx = v7631;

    // 0x14122d0f1: shr rcx, 0x3c
    rcx = t58;

    // 0x14122d0f5: mov r12, r9
    r12 = v7631;

    // 0x14122d0f8: shr r12, 0x20
    r12 = t59;

    // 0x14122d0fc: shr r12, cl
    r12 = t60;

    // 0x14122d109: mov r11, qword ptr [rbp - 0x30]
    r11 = v5069;

    // 0x14122d10d: mov r14, qword ptr [rbp - 0x48]
    r14 = v5257;

    // 0x14122d115: and r15d, r10d
    r15 = t61;

    // 0x14122d11c: xor r12, r9
    r12 = t62;

    // 0x14122d11f: imul r12, r8
    r12 = t63;

    // 0x14122d123: xor r12, rax
    r12 = t64;

    // 0x14122d12d: add rdx, rdi
    rdx = v7598;

    // 0x14122d130: mov rax, r12
    rax = v7707;

    // 0x14122d133: sub rax, rdx
    rax = t65;

    // 0x14122d140: add rcx, rax
    rcx = t66;

    // 0x14122d143: imul rcx, r15
    rcx = t67;

    // 0x14122d147: add rcx, rdx
    rcx = t68;

    // 0x14122d14a: mov r14, rcx
    r14 = v7757;

    // 0x14122d157: mov r10, rsi
    r10 = v7267;

    // 0x14122d15a: xor r10, rdx
    r10 = t69;

    // 0x14122d15d: imul r10, rdx
    r10 = t70;

    // 0x14122d161: mov rcx, r10
    rcx = v7778;

    // 0x14122d164: shr rcx, 0x3c
    rcx = t71;

    // 0x14122d168: mov rdi, r10
    rdi = v7778;

    // 0x14122d16b: shr rdi, 0x20
    rdi = t72;

    // 0x14122d16f: shr rdi, cl
    rdi = t73;

    // 0x14122d17c: mov r11, rsi
    r11 = v7267;

    // 0x14122d17f: xor r11, r8
    r11 = t74;

    // 0x14122d182: imul r11, r8
    r11 = t75;

    // 0x14122d186: mov rcx, r11
    rcx = v7818;

    // 0x14122d189: shr rcx, 0x3c
    rcx = t76;

    // 0x14122d18d: mov rax, r11
    rax = v7818;

    // 0x14122d190: shr rax, 0x20
    rax = t77;

    // 0x14122d194: shr rax, cl
    rax = t78;

    // 0x14122d197: xor rdi, r10
    rdi = t79;

    // 0x14122d19a: imul rdi, rdx
    rdi = t80;

    // 0x14122d19e: xor rax, r11
    rax = t81;

    // 0x14122d1a1: imul rax, r8
    rax = t82;

    // 0x14122d1a5: xor rdi, rax
    rdi = t83;

    // 0x14122d1b2: xor rdx, rdi
    rdx = t84;

    // 0x14122d1bf: mov r8, rsi
    r8 = v7267;

    // 0x14122d1c2: xor r8, rdi
    r8 = t85;

    // 0x14122d1c5: imul r8, rdi
    r8 = t86;

    // 0x14122d1c9: mov rcx, r8
    rcx = v7896;

    // 0x14122d1cc: shr rcx, 0x3c
    rcx = t87;

    // 0x14122d1d0: mov r10, r8
    r10 = v7896;

    // 0x14122d1d3: shr r10, 0x20
    r10 = t88;

    // 0x14122d1d7: shr r10, cl
    r10 = t89;

    // 0x14122d1da: xor r10, r8
    r10 = t90;

    // 0x14122d1dd: imul r10, rdi
    r10 = t91;

    // 0x14122d1e1: xor r10, rax
    r10 = t92;

    // 0x14122d1ee: xor rdi, r10
    rdi = t93;

    // 0x14122d1fb: mov r10, rsi
    r10 = v7267;

    // 0x14122d1fe: mov r8, rsi
    r8 = v7267;

    // 0x14122d201: xor r10, r9
    r10 = t94;

    // 0x14122d204: imul r10, r9
    r10 = t95;

    // 0x14122d208: mov rcx, r10
    rcx = v7965;

    // 0x14122d20b: shr rcx, 0x3c
    rcx = t96;

    // 0x14122d20f: mov r11, r10
    r11 = v7965;

    // 0x14122d212: shr r11, 0x20
    r11 = t97;

    // 0x14122d216: shr r11, cl
    r11 = t98;

    // 0x14122d219: or rdi, rdx
    rdi = t99;

    // 0x14122d21c: xor r11, r10
    r11 = t100;

    // 0x14122d21f: imul r11, r9
    r11 = t101;

    // 0x14122d223: xor r11, rax
    r11 = t102;

    // 0x14122d230: xor rcx, r11
    rcx = t103;

    // 0x14122d233: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2911;

    // 0x14122d245: sub r12, r14
    r12 = t104;

    // 0x14122d253: or rcx, rdi
    rcx = t105;

    // 0x14122d25b: sete cl
    rcx = t106;

    // 0x14122d260: mov r15, rcx
    r15 = v8077;

    // 0x14122d271: xor r8, rdx
    r8 = t107;

    // 0x14122d274: imul r8, rdx
    r8 = t108;

    // 0x14122d278: mov rcx, r8
    rcx = v8106;

    // 0x14122d27b: shr rcx, 0x3c
    rcx = t109;

    // 0x14122d27f: mov rsi, r8
    rsi = v8106;

    // 0x14122d282: shr rsi, 0x20
    rsi = t110;

    // 0x14122d286: shr rsi, cl
    rsi = t111;

    // 0x14122d289: xor rsi, r8
    rsi = t112;

    // 0x14122d28c: imul rsi, rdx
    rsi = t113;

    // 0x14122d290: xor rsi, rax
    rsi = t114;

    // 0x14122d29a: mov rax, rsi
    rax = v8146;

    // 0x14122d29d: sub rax, r14
    rax = t115;

    // 0x14122d2a0: mov r8, r14
    r8 = v7765;

    // 0x14122d2aa: sub rax, r12
    rax = v8166;

    // 0x14122d2b7: add r14, rax
    r14 = t116;

    // 0x14122d2c4: mov rbx, r13
    rbx = v7216;

    // 0x14122d2c7: xor rbx, r10
    rbx = v8205;

    // 0x14122d2ce: mov rcx, rbx
    rcx = v8216;

    // 0x14122d2d5: mov r11, rbx
    r11 = v8216;

    // 0x14122d2e9: mov rax, r13
    rax = v7216;

    // 0x14122d2ec: xor rax, rsi
    rax = v8245;

    // 0x14122d2f3: mov rcx, rax
    rcx = v8256;

    // 0x14122d2fa: mov rdx, rax
    rdx = v8256;

    // 0x14122d301: shr rdx, cl
    rdx = v8271;

    // 0x14122d32c: mov rsi, r13
    rsi = v7216;

    // 0x14122d32f: mov rdi, r13
    rdi = v7216;

    // 0x14122d332: xor rsi, rax
    rsi = v8323;

    // 0x14122d339: mov rcx, rsi
    rcx = v8336;

    // 0x14122d340: mov r11, rsi
    r11 = v8336;

    // 0x14122d365: mov r13, qword ptr [rbp - 0x60]
    r13 = v2892;

    // 0x14122d373: add r11, r8
    r11 = v8174;

    // 0x14122d380: sub rsi, r11
    rsi = t117;

    // 0x14122d39e: mov rax, rdi
    rax = v8327;

    // 0x14122d3a1: mov r8, rdi
    r8 = v8327;

    // 0x14122d3a4: xor rax, r9
    rax = v8453;

    // 0x14122d3ab: mov rcx, rax
    rcx = v8466;

    // 0x14122d3b2: mov r10, rax
    r10 = v8466;

    // 0x14122d3c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v5405;

    // 0x14122d3ca: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7195;

    // 0x14122d3fc: mov r13, rcx
    r13 = v8553;

    // 0x14122d409: mov rdi, r8
    rdi = v8457;

    // 0x14122d40c: xor rdi, rax
    rdi = v8562;

    // 0x14122d413: mov rcx, rdi
    rcx = v8573;

    // 0x14122d41a: mov r8, rdi
    r8 = v8573;

    // 0x14122d432: mov rax, r8
    rax = v8613;

    // 0x14122d435: sub rax, qword ptr [rbp - 0x88]
    rax = t118;

    // 0x14122d43c: sub rax, r12
    rax = v8633;

    // 0x14122d43f: sub rax, r14
    rax = v8641;

    // 0x14122d442: sub rax, rsi
    rax = v8649;

    // 0x14122d44f: add rcx, rax
    rcx = t119;

    // 0x14122d452: add r11, qword ptr [rbp - 0xf8]
    r11 = t120;

    // 0x14122d459: add r11, rsi
    r11 = v8675;

    // 0x14122d466: add rax, r11
    rax = t121;

    // 0x14122d46d: add rax, rcx
    rax = v8693;

    // 0x14122d486: mov rax, qword ptr [rbp - 0x98]
    rax = v7707;

    // 0x14122d48d: sub rax, qword ptr [rbp - 0x70]
    rax = t122;

    // 0x14122d49b: add rbx, rax
    rbx = t123;

    // 0x14122d4ad: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3404;

    // 0x14122d4b4: mov r11, qword ptr [rbp - 0x140]
    r11 = v3391;

    // 0x14122d4bb: sub r8, r11
    r8 = t124;

    // 0x14122d4be: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7570;

    // 0x14122d4c5: imul r8, r14
    r8 = v8760;

    // 0x14122d4c9: add r8, r11
    r8 = t125;

    // 0x14122d4cc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3365;

    // 0x14122d4d3: sub rax, r8
    rax = t126;

    // 0x14122d4d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6664;

    // 0x14122d4da: imul rsi, r14
    rsi = v8792;

    // 0x14122d4e2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5805;

    // 0x14122d4f0: mov r15, qword ptr [rbp - 0x48]
    r15 = v7678;

    // 0x14122d4f4: imul rcx, r15
    rcx = t127;

    // 0x14122d4ff: imul rbx, r15
    rbx = t128;

    // 0x14122d50d: add r12, rdi
    r12 = v8859;

    // 0x14122d510: imul r12, r14
    r12 = v8861;

    // 0x14122d524: imul rcx, r15
    rcx = t129;

    // 0x14122d52c: or r15, qword ptr [rbp - 0x38]
    r15 = v8838;

    // 0x14122d530: or r15, qword ptr [rbp - 0x68]
    r15 = v8906;

    // 0x14122d534: mov rsi, r15
    rsi = v8913;

    // 0x14122d537: imul rsi, rax
    rsi = t130;

    // 0x14122d53b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3378;

    // 0x14122d542: sub r9, r8
    r9 = t131;

    // 0x14122d545: add r8, rsi
    r8 = t132;

    // 0x14122d548: sub r9, rsi
    r9 = t133;

    // 0x14122d54b: sub rax, rsi
    rax = t134;

    // 0x14122d54e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8427;

    // 0x14122d556: add r8, r9
    r8 = v8936;

    // 0x14122d559: sub rax, r9
    rax = v8952;

    // 0x14122d560: add rax, r8
    rax = v8966;

    // 0x14122d563: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x14122d56a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8705;

    // 0x14122d575: or r15, r14
    r15 = t135;

    // 0x14122d578: mov rax, qword ptr [rbp - 0x138]
    rax = v3879;

    // 0x14122d593: mov rsi, r15
    rsi = v9020;

    // 0x14122d596: mov rax, qword ptr [rbp - 0x148]
    rax = v3463;

    // 0x14122d59d: imul rsi, rax
    rsi = t136;

    // 0x14122d5a1: mov r9, r8
    r9 = v9039;

    // 0x14122d5a4: sub r9, rsi
    r9 = t137;

    // 0x14122d5ab: sub rax, rsi
    rax = t138;

    // 0x14122d5ae: sub rax, r9
    rax = v9069;

    // 0x14122d5b1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5230;

    // 0x14122d5b8: add rsi, rdx
    rsi = t139;

    // 0x14122d5bb: add rsi, r9
    rsi = v9087;

    // 0x14122d5c2: add rsi, rax
    rsi = v9095;

    // 0x14122d5d3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x14122d5da: sub r11, rsi
    r11 = t140;

    // 0x14122d5e7: add r9, r11
    r9 = t141;

    // 0x14122d603: or rsi, r13
    rsi = v9176;

    // 0x14122d60a: imul r9, rsi
    r9 = v9147;

    // 0x14122d60e: add r11, r9
    r11 = t142;

    // 0x14122d622: mov rax, qword ptr [rbp - 0xd0]
    rax = v3404;

    // 0x14122d629: sub rax, r9
    rax = t143;

    // 0x14122d636: add r11, rax
    r11 = t144;

    // 0x14122d639: imul r11, rsi
    r11 = v9245;

    // 0x14122d64a: add rsi, r11
    rsi = t145;

    // 0x14122d65e: mov r9, qword ptr [rbp - 0x150]
    r9 = v3417;

    // 0x14122d665: imul rsi, r9
    rsi = t146;

    // 0x14122d669: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122d670: add r9, rax
    r9 = t147;

    // 0x14122d673: add rsi, rax
    rsi = t148;

    // 0x14122d676: imul r9, r15
    r9 = t149;

    // 0x14122d67a: sub r8, r9
    r8 = t150;

    // 0x14122d681: sub rsi, r9
    rsi = t151;

    // 0x14122d684: sub rsi, r8
    rsi = v9328;

    // 0x14122d687: mov r14, rdx
    r14 = v9085;

    // 0x14122d68a: add r9, rdx
    r9 = t152;

    // 0x14122d68d: add r9, r8
    r9 = v9346;

    // 0x14122d694: add r9, rsi
    r9 = v9354;

    // 0x14122d69e: mov r13, r10
    r13 = v8994;

    // 0x14122d6a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8811;

    // 0x14122d6a5: mov rax, qword ptr [rbp - 0xc8]
    rax = v8840;

    // 0x14122d6ac: lea rsi, [rcx + rax]
    rsi = t153;

    // 0x14122d6ba: sub r8, rsi
    r8 = t154;

    // 0x14122d6cc: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x14122d6d6: sub r9, rax
    r9 = t155;

    // 0x14122d6d9: sub r9, r8
    r9 = v9426;

    // 0x14122d6e6: add r11, r9
    r11 = t156;

    // 0x14122d6e9: mov r9, qword ptr [rbp - 0x10]
    r9 = v8794;

    // 0x14122d6ed: add r9, rax
    r9 = t157;

    // 0x14122d6f0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7156;

    // 0x14122d6f7: sub rdx, r9
    rdx = t158;

    // 0x14122d6fa: mov r9, qword ptr [rbp - 0x40]
    r9 = v2924;

    // 0x14122d701: sub r9, rax
    r9 = t159;

    // 0x14122d704: add rsi, r8
    rsi = v9391;

    // 0x14122d707: sub rdx, r8
    rdx = v9464;

    // 0x14122d70a: sub r9, r8
    r9 = v9482;

    // 0x14122d70d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8077;

    // 0x14122d715: add rsi, r11
    rsi = v9490;

    // 0x14122d718: sub rdx, r11
    rdx = v9498;

    // 0x14122d71b: sub r9, r11
    r9 = v9506;

    // 0x14122d71e: mov r11, qword ptr [rbp - 0x30]
    r11 = v8427;

    // 0x14122d726: add rsi, rdx
    rsi = v9520;

    // 0x14122d729: sub r9, rdx
    r9 = v9536;

    // 0x14122d72c: mov rax, qword ptr [rbp - 0x50]
    rax = v8560;

    // 0x14122d734: add r9, rsi
    r9 = v9550;

    // 0x14122d752: mov r8, qword ptr [rbp - 0x158]
    r8 = v3482;

    // 0x14122d759: imul r15, r8
    r15 = t160;

    // 0x14122d75d: sub rdx, r15
    rdx = t161;

    // 0x14122d76a: add rsi, rdx
    rsi = t162;

    // 0x14122d76d: sub r8, r15
    r8 = t163;

    // 0x14122d770: add r15, r14
    r15 = t164;

    // 0x14122d777: mov r9, r11
    r9 = v9544;

    // 0x14122d77a: sub r8, rsi
    r8 = v9632;

    // 0x14122d77d: add r15, rsi
    r15 = v9640;

    // 0x14122d780: mov r11, rax
    r11 = v9566;

    // 0x14122d787: add r15, r8
    r15 = v9662;

    // 0x14122d791: add rbx, qword ptr [rbp - 0x70]
    rbx = t165;

    // 0x14122d79f: sub rdx, rbx
    rdx = t166;

    // 0x14122d7a2: mov rax, qword ptr [rbp - 0x38]
    rax = v8049;

    // 0x14122d7aa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8146;

    // 0x14122d7b1: sub rsi, rbx
    rsi = t167;

    // 0x14122d7b4: sub rsi, rdx
    rsi = v9721;

    // 0x14122d7b7: mov r8, rsi
    r8 = v9729;

    // 0x14122d7c4: add rsi, r8
    rsi = t168;

    // 0x14122d7cb: mov r14, rcx
    r14 = v9514;

    // 0x14122d7ce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8613;

    // 0x14122d7d2: sub rcx, rbx
    rcx = t169;

    // 0x14122d7d5: sub rcx, rdx
    rcx = v9757;

    // 0x14122d7d8: sub rcx, rsi
    rcx = v9765;

    // 0x14122d7e5: add r8, rcx
    r8 = t170;

    // 0x14122d7e8: add rbx, qword ptr [rbp - 0xf8]
    rbx = t171;

    // 0x14122d7ef: add rbx, rdx
    rbx = v9791;

    // 0x14122d7f2: add rbx, rsi
    rbx = v9799;

    // 0x14122d7ff: add rdx, rbx
    rdx = t172;

    // 0x14122d806: add rdx, r8
    rdx = v9817;

    // 0x14122d810: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8891;

    // 0x14122d814: sub rdi, rbx
    rdi = t173;

    // 0x14122d821: add rcx, rdi
    rcx = t174;

    // 0x14122d828: sub rdi, rcx
    rdi = v9850;

    // 0x14122d835: add rdx, rdi
    rdx = t175;

    // 0x14122d83c: sub rdi, rdx
    rdi = v9872;

    // 0x14122d849: add rsi, rdi
    rsi = t176;

    // 0x14122d850: sub rdi, rsi
    rdi = v9894;

    // 0x14122d85d: add r8, rdi
    r8 = t177;

    // 0x14122d86b: add r12, rbx
    r12 = t178;

    // 0x14122d86e: add r12, rcx
    r12 = v9946;

    // 0x14122d871: add r12, rdx
    r12 = v9954;

    // 0x14122d874: add r12, rsi
    r12 = v9962;

    // 0x14122d877: add r12, r8
    r12 = v9970;

    // 0x14122d884: add rax, r12
    rax = t179;

    // 0x14122d887: add rax, qword ptr [rbp - 0x20]
    rax = t180;

    // 0x14122d88b: mov r12, r13
    r12 = v9385;

    // 0x14122d895: pop rbp
    rbp = v2057;

    // 0x1403bf1e5: mov rsp, r12
    rsp = v10004;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8986;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9107;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9205;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9267;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9366;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9572;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v9676;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bf1f5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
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
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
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
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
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
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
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

    // 0x140493422: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141588ad4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141588ae5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14122c272: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14122c2aa: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x14122c2ae: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14122c2cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd0e7da7ef119c537;

    // 0x14122c2d2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14122c2e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd0e7da7ef119c538;

    // 0x14122c2f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6653d06a9637560;

    // 0x14122c2fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2911;

    // 0x14122c314: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6653d06a963755f;

    // 0x14122c317: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x4d;
    *(uint8_t*)0x7fff001fee0e = 0x8a;
    *(uint8_t*)0x7fff001fee0d = 0x55;
    *(uint8_t*)0x7fff001fee0c = 0xe3;
    *(uint8_t*)0x7fff001fee0b = 0x25;
    *(uint8_t*)0x7fff001fee0a = 0x1b;
    *(uint8_t*)0x7fff001fee09 = 0x77;
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x14122c3a4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2924;

    // 0x14122c3cd: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3025;

    // 0x14122c3eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x30;
    *(uint8_t*)0x7fff001fed55 = 0xf;
    *(uint8_t*)0x7fff001fed54 = 0xac;
    *(uint8_t*)0x7fff001fed53 = 0xa2;
    *(uint8_t*)0x7fff001fed52 = 0xd1;
    *(uint8_t*)0x7fff001fed51 = 0x96;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x14122c441: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x813819ecf3ea43aa;

    // 0x14122c451: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3305;

    // 0x14122c46b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3331;

    // 0x14122c47f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9;
    *(uint8_t*)0x7fff001fed3e = 0xc4;
    *(uint8_t*)0x7fff001fed3d = 0xb6;
    *(uint8_t*)0x7fff001fed3c = 0xd7;
    *(uint8_t*)0x7fff001fed3b = 0xae;
    *(uint8_t*)0x7fff001fed3a = 0xc9;
    *(uint8_t*)0x7fff001fed39 = 0xf2;
    *(uint64_t*)0x7fff001fed38 = v3352;

    // 0x14122c48b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t265;
    *(uint8_t*)0x7fff001fed6e = t266;
    *(uint8_t*)0x7fff001fed6d = t267;
    *(uint8_t*)0x7fff001fed6c = t268;
    *(uint8_t*)0x7fff001fed6b = t269;
    *(uint8_t*)0x7fff001fed6a = t270;
    *(uint8_t*)0x7fff001fed69 = t271;
    *(uint64_t*)0x7fff001fed68 = v3365;

    // 0x14122c497: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3378;

    // 0x14122c4a3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t272;
    *(uint8_t*)0x7fff001fecf6 = t273;
    *(uint8_t*)0x7fff001fecf5 = t274;
    *(uint8_t*)0x7fff001fecf4 = t275;
    *(uint8_t*)0x7fff001fecf3 = t276;
    *(uint8_t*)0x7fff001fecf2 = t277;
    *(uint8_t*)0x7fff001fecf1 = t278;
    *(uint64_t*)0x7fff001fecf0 = v3391;

    // 0x14122c4b2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t279;
    *(uint8_t*)0x7fff001fed66 = t280;
    *(uint8_t*)0x7fff001fed65 = t281;
    *(uint8_t*)0x7fff001fed64 = t282;
    *(uint8_t*)0x7fff001fed63 = t283;
    *(uint8_t*)0x7fff001fed62 = t284;
    *(uint8_t*)0x7fff001fed61 = t285;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x14122c4c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t286;
    *(uint8_t*)0x7fff001fece6 = t287;
    *(uint8_t*)0x7fff001fece5 = t288;
    *(uint8_t*)0x7fff001fece4 = t289;
    *(uint8_t*)0x7fff001fece3 = t290;
    *(uint8_t*)0x7fff001fece2 = t291;
    *(uint8_t*)0x7fff001fece1 = t292;
    *(uint64_t*)0x7fff001fece0 = v3417;

    // 0x14122c4c8: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t293;

    // 0x14122c4d0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t227;
    *(uint8_t*)0x7fff001fedca = t228;
    *(uint8_t*)0x7fff001fedc9 = t229;
    *(uint64_t*)0x7fff001fedc8 = v3431;

    // 0x14122c4ef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x5b;
    *(uint8_t*)0x7fff001fed46 = 0xcc;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0x3a;
    *(uint8_t*)0x7fff001fed43 = 0x5b;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint64_t*)0x7fff001fed40 = v3209;

    // 0x14122c4f9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t298;
    *(uint8_t*)0x7fff001fecee = t299;
    *(uint8_t*)0x7fff001feced = t300;
    *(uint8_t*)0x7fff001fecec = t301;
    *(uint8_t*)0x7fff001feceb = t302;
    *(uint8_t*)0x7fff001fecea = t303;
    *(uint8_t*)0x7fff001fece9 = t304;
    *(uint64_t*)0x7fff001fece8 = v3463;

    // 0x14122c503: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t305;
    *(uint8_t*)0x7fff001fecde = t306;
    *(uint8_t*)0x7fff001fecdd = t307;
    *(uint8_t*)0x7fff001fecdc = t308;
    *(uint8_t*)0x7fff001fecdb = t309;
    *(uint8_t*)0x7fff001fecda = t310;
    *(uint8_t*)0x7fff001fecd9 = t311;
    *(uint64_t*)0x7fff001fecd8 = v3482;

    // 0x14122c513: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x14122c51b: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x14122c544: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c55c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3450;

    // 0x14122c564: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c58c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3676;

    // 0x14122c59a: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3704;

    // 0x14122c5a7: cmp edx, edi
    *(bytes<0>*)<sym> = 0x20;

    // 0x14122c5b8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c61c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xd6;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0xac;
    *(uint8_t*)0x7fff001fecfc = 0x69;
    *(uint8_t*)0x7fff001fecfb = 0x31;
    *(uint8_t*)0x7fff001fecfa = 0xd0;
    *(uint8_t*)0x7fff001fecf9 = 0x89;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x14122c640: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2892;

    // 0x14122c64b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3940;

    // 0x14122c658: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3959;

    // 0x14122c663: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3980;

    // 0x14122c67a: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x400;

    // 0x14122c696: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x18000;

    // 0x14122c69b: cmp esi, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c6b5: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c6cf: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v4137;

    // 0x14122c6e4: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x1f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xe8;
    *(uint64_t*)0x7fff001fed10 = v4167;

    // 0x14122c6f4: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xcc;

    // 0x14122c70f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c723: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c740: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4295;

    // 0x14122c774: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4375;

    // 0x14122c790: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x14122c7b1: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c7e5: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c805: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c823: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c82b: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c836: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c84a: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0xc;

    // 0x14122c865: cmp esi, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x14122c878: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x14122c89b: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v4833;

    // 0x14122c8b1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x1f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xe8;
    *(uint64_t*)0x7fff001fed20 = v4861;

    // 0x14122c8c8: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0xda;
    *(uint8_t*)0x7fff001fed4a = 0xe4;
    *(uint8_t*)0x7fff001fed49 = 0x92;
    *(uint8_t*)0x7fff001fed48 = 0xb4;
    *(uint32_t*)0x7fff001fed48 = 0xdae492b4;

    // 0x14122c8e8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1d3a0cface4ec0e8;

    // 0x14122c90d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4930;

    // 0x14122c96e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5069;

    // 0x14122c983: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xbc;

    // 0x14122c997: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c9e4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xa4;
    *(uint8_t*)0x7fff001fed76 = 0x33;
    *(uint8_t*)0x7fff001fed75 = 0x9b;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0xa4;
    *(uint8_t*)0x7fff001fed72 = 0x5;
    *(uint8_t*)0x7fff001fed71 = 0x5;
    *(uint64_t*)0x7fff001fed70 = v5230;

    // 0x14122c9f1: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5257;

    // 0x14122ca6d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5405;

    // 0x14122ca81: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5430;

    // 0x14122caf5: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cb02: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5602;

    // 0x14122cb39: cmp r10, r9
    *(bytes<0>*)<sym> = v5492;

    // 0x14122cb40: cmp rcx, r9
    *(bytes<0>*)<sym> = v5576;

    // 0x14122cb69: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cb80: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5805;

    // 0x14122cbae: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5863;

    // 0x14122cbd6: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5909;

    // 0x14122cc1f: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cc25: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14122cc2e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cc40: movups xmmword ptr [r14 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14122cc65: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint64_t*)0x7fff001fedd8 = v6141;

    // 0x14122cca1: cmp qword ptr [rbp - 0x108], rcx
    *(bytes<0>*)<sym> = v5863;

    // 0x14122ccc0: mov qword ptr [r12 + rdi], rax
    *(uint64_t*)0x7fff001fecc0 = v6254;

    // 0x14122ccc4: cmp r8, rcx
    *(bytes<0>*)<sym> = v5927;

    // 0x14122ccd7: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cce0: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd0c: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd1a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cd5f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x8c;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0xd6;
    *(uint8_t*)0x7fff001fed83 = 0x46;
    *(uint8_t*)0x7fff001fed82 = 0x2b;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v6500;

    // 0x14122cd75: lea edx, [rsi*8]
    *(bytes<0>*)<sym> = t312;

    // 0x14122cd87: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0xe4;

    // 0x14122cd8d: lea eax, [rax + rsi*4]
    *(bytes<0>*)<sym> = t313;

    // 0x14122cda0: and edx, eax
    *(bytes<0>*)<sym> = t314;

    // 0x14122cda2: and ecx, eax
    *(bytes<0>*)<sym> = t314;

    // 0x14122cda4: and eax, r13d
    *(bytes<0>*)<sym> = t315;

    // 0x14122cdb4: shr eax, 0x1b
    *(bytes<0>*)<sym> = t316;

    // 0x14122cdca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6664;

    // 0x14122cdd3: shr esi, 0x1c
    *(bytes<0>*)<sym> = t317;

    // 0x14122cdd6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cddc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cdee: movzx ecx, sil
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x14122cec5: cmp r11, r10
    *(bytes<0>*)<sym> = v6809;

    // 0x14122cee6: cmp rdx, r10
    *(bytes<0>*)<sym> = v6840;

    // 0x14122cf01: mov word ptr [r8 + rsi], r9w
    *(uint16_t*)0x7fff001fecc0 = 0x92b4;

    // 0x14122cf27: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cf3a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cf51: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xb3;
    *(uint8_t*)0x7fff001fed7e = 0x9f;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0x76;
    *(uint8_t*)0x7fff001fed7b = 0xfa;
    *(uint8_t*)0x7fff001fed7a = 0xf3;
    *(uint8_t*)0x7fff001fed79 = 0x81;
    *(uint64_t*)0x7fff001fed78 = v7156;

    // 0x14122cf66: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x8c;
    *(uint8_t*)0x7fff001feda6 = 0x6;
    *(uint8_t*)0x7fff001feda5 = 0x26;
    *(uint8_t*)0x7fff001feda4 = 0xd6;
    *(uint8_t*)0x7fff001feda3 = 0x46;
    *(uint8_t*)0x7fff001feda2 = 0x2b;
    *(uint8_t*)0x7fff001feda1 = 0xe5;
    *(uint64_t*)0x7fff001feda0 = v7195;

    // 0x14122cfd3: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x60;
    *(uint8_t*)0x7fff001fedc6 = 0xf7;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0x39;
    *(uint8_t*)0x7fff001fedc3 = 0xc0;
    *(uint8_t*)0x7fff001fedc2 = 0x6b;
    *(uint8_t*)0x7fff001fedc1 = 0x46;
    *(uint64_t*)0x7fff001fedc0 = v7311;

    // 0x14122d0b5: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7570;

    // 0x14122d111: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001fecc7 = 0xa4;
    *(uint8_t*)0x7fff001fecc6 = 0x33;
    *(uint8_t*)0x7fff001fecc5 = 0x9b;
    *(uint8_t*)0x7fff001fecc4 = 0xc5;
    *(uint8_t*)0x7fff001fecc3 = 0xa4;
    *(uint8_t*)0x7fff001fecc2 = 0x5;
    *(uint8_t*)0x7fff001fecc1 = 0x5;
    *(uint64_t*)0x7fff001fecc0 = v7664;

    // 0x14122d115: and r15d, r10d
    *(bytes<0>*)<sym> = t320;

    // 0x14122d118: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v7678;

    // 0x14122d126: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t328;
    *(uint8_t*)0x7fff001fed9e = t329;
    *(uint8_t*)0x7fff001fed9d = t330;
    *(uint8_t*)0x7fff001fed9c = t331;
    *(uint8_t*)0x7fff001fed9b = t332;
    *(uint8_t*)0x7fff001fed9a = t333;
    *(uint8_t*)0x7fff001fed99 = t334;
    *(uint64_t*)0x7fff001fed98 = v7707;

    // 0x14122d24b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8049;

    // 0x14122d263: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8077;

    // 0x14122d293: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t335;
    *(uint8_t*)0x7fff001fed96 = t336;
    *(uint8_t*)0x7fff001fed95 = t337;
    *(uint8_t*)0x7fff001fed94 = t338;
    *(uint8_t*)0x7fff001fed93 = t339;
    *(uint8_t*)0x7fff001fed92 = t340;
    *(uint8_t*)0x7fff001fed91 = t341;
    *(uint64_t*)0x7fff001fed90 = v8146;

    // 0x14122d2a3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v7765;

    // 0x14122d386: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8427;

    // 0x14122d3d1: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v8499;

    // 0x14122d3ec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd87d117809da1a7a;

    // 0x14122d42e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x71;
    *(uint8_t*)0x7fff001fedd6 = 0xab;
    *(uint8_t*)0x7fff001fedd5 = 0xb0;
    *(uint8_t*)0x7fff001fedd4 = 0xf6;
    *(uint8_t*)0x7fff001fedd3 = 0xd1;
    *(uint8_t*)0x7fff001fedd2 = 0x38;
    *(uint8_t*)0x7fff001fedd1 = 0xc7;
    *(uint64_t*)0x7fff001fedd0 = v8613;

    // 0x14122d470: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t349;
    *(uint8_t*)0x7fff001fee16 = t350;
    *(uint8_t*)0x7fff001fee15 = t351;
    *(uint8_t*)0x7fff001fee14 = t352;
    *(uint8_t*)0x7fff001fee13 = t353;
    *(uint8_t*)0x7fff001fee12 = t354;
    *(uint8_t*)0x7fff001fee11 = t355;
    *(uint64_t*)0x7fff001fee10 = v8705;

    // 0x14122d4de: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x78;
    *(uint8_t*)0x7fff001fee26 = 0x2e;
    *(uint8_t*)0x7fff001fee25 = 0xd1;
    *(uint8_t*)0x7fff001fee24 = 0xb8;
    *(uint8_t*)0x7fff001fee23 = 0xd;
    *(uint8_t*)0x7fff001fee22 = 0x59;
    *(uint8_t*)0x7fff001fee21 = 0xa3;
    *(uint64_t*)0x7fff001fee20 = v8794;

    // 0x14122d4e9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x8c;
    *(uint8_t*)0x7fff001fee1e = 0x6;
    *(uint8_t*)0x7fff001fee1d = 0x26;
    *(uint8_t*)0x7fff001fee1c = 0xd6;
    *(uint8_t*)0x7fff001fee1b = 0x46;
    *(uint8_t*)0x7fff001fee1a = 0x2b;
    *(uint8_t*)0x7fff001fee19 = 0xe5;
    *(uint64_t*)0x7fff001fee18 = v8811;

    // 0x14122d4f8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t356;
    *(uint8_t*)0x7fff001fed6e = t357;
    *(uint8_t*)0x7fff001fed6d = t358;
    *(uint8_t*)0x7fff001fed6c = t359;
    *(uint8_t*)0x7fff001fed6b = t360;
    *(uint8_t*)0x7fff001fed6a = t361;
    *(uint8_t*)0x7fff001fed69 = t362;
    *(uint64_t*)0x7fff001fed68 = v8840;

    // 0x14122d528: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v8891;

    // 0x14122d56e: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t370;
    *(uint8_t*)0x7fff001fee46 = t371;
    *(uint8_t*)0x7fff001fee45 = t372;
    *(uint8_t*)0x7fff001fee44 = t373;
    *(uint8_t*)0x7fff001fee43 = t374;
    *(uint8_t*)0x7fff001fee42 = t375;
    *(uint8_t*)0x7fff001fee41 = t376;
    *(uint64_t*)0x7fff001fee40 = v8996;

    // 0x14122d571: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v8986;

    // 0x14122d5c5: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
    *(uint64_t*)0x7fff001fee70 = v9107;

    // 0x14122d606: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8560;

    // 0x14122d611: mov qword ptr [r10 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
    *(uint64_t*)0x7fff001fee90 = v9205;

    // 0x14122d64d: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
    *(uint64_t*)0x7fff001feec8 = v9267;

    // 0x14122d697: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v9366;

    // 0x14122d737: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t412;
    *(uint8_t*)0x7fff001fef36 = t413;
    *(uint8_t*)0x7fff001fef35 = t414;
    *(uint8_t*)0x7fff001fef34 = t415;
    *(uint8_t*)0x7fff001fef33 = t416;
    *(uint8_t*)0x7fff001fef32 = t417;
    *(uint8_t*)0x7fff001fef31 = t418;
    *(uint64_t*)0x7fff001fef30 = v9572;

    // 0x14122d78a: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v9676;

    // 0x14122d809: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t426;
    *(uint8_t*)0x7fff001fefde = t427;
    *(uint8_t*)0x7fff001fefdd = t428;
    *(uint8_t*)0x7fff001fefdc = t429;
    *(uint8_t*)0x7fff001fefdb = t430;
    *(uint8_t*)0x7fff001fefda = t431;
    *(uint8_t*)0x7fff001fefd9 = t432;
    *(uint64_t*)0x7fff001fefd8 = v9829;

    // 0x1403bf1e8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf1ed;

    // 0x1403bf1f5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x1403bf1f9;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t433;
    *(uint8_t*)0x8c0626d6462be578 = t433;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t434;
    *(uint8_t*)0x8c0626d6462be578 = t434;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t435;
    *(uint8_t*)0x8c0626d6462be578 = t435;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t436;
    *(uint8_t*)0x8c0626d6462be578 = t436;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t437;
    *(uint8_t*)0x8c0626d6462be578 = t437;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t438;
    *(uint8_t*)0x8c0626d6462be578 = t438;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t439;
    *(uint8_t*)0x8c0626d6462be578 = t439;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t440;
    *(uint8_t*)0x8c0626d6462be578 = t440;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t441;
    *(uint8_t*)0x8c0626d6462be578 = t441;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t442;
    *(uint8_t*)0x8c0626d6462be578 = t442;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t443;
    *(uint8_t*)0x8c0626d6462be578 = t443;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t444;
    *(uint8_t*)0x8c0626d6462be578 = t444;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t445;
    *(uint8_t*)0x8c0626d6462be578 = t445;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t446;
    *(uint8_t*)0x8c0626d6462be578 = t446;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t447;
    *(uint8_t*)0x8c0626d6462be578 = t447;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t448;
    *(uint8_t*)0x8c0626d6462be578 = t448;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t449;
    *(uint8_t*)0x8c0626d6462be578 = t449;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t450;
    *(uint8_t*)0x8c0626d6462be578 = t450;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t451;
    *(uint8_t*)0x8c0626d6462be578 = t451;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t452;
    *(uint8_t*)0x8c0626d6462be578 = t452;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t453;
    *(uint8_t*)0x8c0626d6462be578 = t453;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t454;
    *(uint8_t*)0x8c0626d6462be578 = t454;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t455;
    *(uint8_t*)0x8c0626d6462be578 = t455;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t456;
    *(uint8_t*)0x8c0626d6462be578 = t456;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t457;
    *(uint8_t*)0x8c0626d6462be578 = t457;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t458;
    *(uint8_t*)0x8c0626d6462be578 = t458;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t459;
    *(uint8_t*)0x8c0626d6462be578 = t459;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t460;
    *(uint8_t*)0x8c0626d6462be578 = t460;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t461;
    *(uint8_t*)0x8c0626d6462be578 = t461;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t462;
    *(uint8_t*)0x8c0626d6462be578 = t462;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t463;
    *(uint8_t*)0x8c0626d6462be578 = t463;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t464;
    *(uint8_t*)0x8c0626d6462be578 = t464;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t465;
    *(uint8_t*)0x8c0626d6462be578 = t465;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t466;
    *(uint8_t*)0x8c0626d6462be578 = t466;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t467;
    *(uint8_t*)0x8c0626d6462be578 = t467;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t468;
    *(uint8_t*)0x8c0626d6462be578 = t468;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t469;
    *(uint8_t*)0x8c0626d6462be578 = t469;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t470;
    *(uint8_t*)0x8c0626d6462be578 = t470;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t471;
    *(uint8_t*)0x8c0626d6462be578 = t471;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t472;
    *(uint8_t*)0x8c0626d6462be578 = t472;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t473;
    *(uint8_t*)0x8c0626d6462be578 = t473;
```
