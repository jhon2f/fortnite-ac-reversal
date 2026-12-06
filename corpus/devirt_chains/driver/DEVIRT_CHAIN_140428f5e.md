# Devirtualized pseudocode — chain driver_140428f5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140428f5e` |
| seed | `0xaacf6cfb04a4c24` |
| insns_emulated | `4000` |
| expected_insns | `1379` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d74d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1269 |
| raw mem_writes | 6513 |
| stmts after lifting | 2744 |
| constant-only writes before fold | 1691 |
| constant-only writes after fold  | 1691 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 997 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x600000000400
   rdx = 0x28
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d74f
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
   t19 = (v6971 + v6967)
   t20 = (v7175 - v6967)
   t21 = (v7191 + v6973)
   t22 = (v7269 ^ v7265)
   t23 = (v7271 * v7265)
   t24 = (v7282 >> 0x3c)
   t25 = (v7291 >> 0x20)
   t26 = (v7293 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
   t27 = (v7300 ^ v7278)
   t28 = (v7331 * v7265)
   t29 = (v7344 ^ v7342)
   t30 = (v7346 * v7342)
   t31 = (v7357 >> 0x3c)
   t32 = (v7366 >> 0x20)
   t33 = (v7368 >> (zext<64>(extract<7:0>(v7359)) & 0x3f))
   t34 = (v7375 ^ v7353)
   t35 = (v7382 * v7342)
   t36 = (v7389 ^ v7338)
   t37 = (v7402 ^ v7400)
   t38 = (v7404 * v7400)
   t39 = (v7415 >> 0x3c)
   t40 = (v7424 >> 0x20)
   t41 = (v7426 >> (zext<64>(extract<7:0>(v7417)) & 0x3f))
   t42 = (v7440 ^ v7393)
   t43 = (v7433 ^ v7411)
   t44 = (v7449 * v7400)
   t45 = (v7456 ^ v7338)
   t46 = (v7467 ^ v7460)
   t47 = (v7469 | v7442)
   t48 = (v7485 ^ v7483)
   t49 = (v7487 * v7483)
   t50 = (v7498 >> 0x3c)
   t51 = (v7507 >> 0x20)
   t52 = (v7509 >> (zext<64>(extract<7:0>(v7500)) & 0x3f))
   t53 = (v7516 ^ v7494)
   t54 = (v7523 * v7483)
   t55 = (v7530 ^ v7338)
   t56 = (v7541 ^ v7534)
   t57 = (v7543 | v7476)
   t58 = concat(0x0, ((v7614 == 1) ? 0x1 : 0x0))
   t59 = (v7622 ^ v7620)
   t60 = (v7624 * v7620)
   t61 = (v7635 >> 0x3c)
   t62 = (v7644 >> 0x20)
   t63 = (v7646 >> (zext<64>(extract<7:0>(v7637)) & 0x3f))
   t64 = zext<?>(v7677)
   t65 = (v7653 ^ v7631)
   t66 = (v7696 * v7620)
   t67 = (v7703 ^ v7338)
   t68 = (v7733 - v7725)
   t69 = (v7743 + v7735)
   t70 = (v7745 * v7678)
   t71 = (v7753 + v7725)
   t72 = (v7769 ^ v7767)
   t73 = (v7771 * v7767)
   t74 = (v7782 >> 0x3c)
   t75 = (v7791 >> 0x20)
   t76 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
   t77 = (v7809 ^ v7807)
   t78 = (v7811 * v7807)
   t79 = (v7822 >> 0x3c)
   t80 = (v7831 >> 0x20)
   t81 = (v7833 >> (zext<64>(extract<7:0>(v7824)) & 0x3f))
   t82 = (v7800 ^ v7778)
   t83 = (v7847 * v7767)
   t84 = (v7840 ^ v7818)
   t85 = (v7858 * v7807)
   t86 = (v7854 ^ v7865)
   t87 = (v7876 ^ v7869)
   t88 = (v7887 ^ v7885)
   t89 = (v7889 * v7885)
   t90 = (v7900 >> 0x3c)
   t91 = (v7909 >> 0x20)
   t92 = (v7911 >> (zext<64>(extract<7:0>(v7902)) & 0x3f))
   t93 = (v7918 ^ v7896)
   t94 = (v7925 * v7885)
   t95 = (v7932 ^ v7865)
   t96 = (v7943 ^ v7936)
   t97 = (v7954 ^ v7952)
   t98 = (v7958 * v7952)
   t99 = (v7969 >> 0x3c)
  t100 = (v7978 >> 0x20)
  t101 = (v7980 >> (zext<64>(extract<7:0>(v7971)) & 0x3f))
  t102 = (v7945 | v7878)
  t103 = (v7987 ^ v7965)
  t104 = (v8001 * v7952)
  t105 = (v8008 ^ v7865)
  t106 = (v8019 ^ v8012)
  t107 = (v8039 - v7765)
  t108 = (v8021 | v7994)
  t109 = concat(0x0, ((v8071 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v8077)
  t111 = (v7956 ^ v8098)
  t112 = (v8100 * v8098)
  t113 = (v8111 >> 0x3c)
  t114 = (v8120 >> 0x20)
  t115 = (v8122 >> (zext<64>(extract<7:0>(v8113)) & 0x3f))
  t116 = (v8129 ^ v8107)
  t117 = (v8136 * v8098)
  t118 = (v8143 ^ v7865)
  t119 = (v8165 - v7765)
  t120 = (v8167 - v8062)
  t121 = (v8196 + v8188)
  t122 = (v8198 * v8085)
  t123 = (v8062 + v8393)
  t124 = (v8408 + v8175)
  t125 = (v8418 - v8410)
  t126 = (v8632 - v7765)
  t127 = (v8634 - v8062)
  t128 = (v8642 - v8393)
  t129 = (v8650 - v8441)
  t130 = (v8666 + v8658)
  t131 = (v8410 + v3352)
  t132 = (v8676 + v8441)
  t133 = (v8692 + v8684)
  t134 = (v8731 - v7311)
  t135 = (v8741 + v8733)
  t136 = (v8757 - v8759)
  t137 = (v8771 + v8759)
  t138 = (v8783 - v8775)
  t139 = (v8831 * v8839)
  t140 = (v8743 * v8839)
  t141 = (v8884 * v8839)
  t142 = (v8839 | v8049)
  t143 = (v8907 | v8078)
  t144 = (v8921 * v8785)
  t145 = (v8927 - v8775)
  t146 = (v8775 + v8923)
  t147 = (v8929 - v8923)
  t148 = (v8785 - v8923)
  t149 = (v8937 + v8963)
  t150 = (v8953 - v8963)
  t151 = (v8914 | v8769)
  t152 = (v9048 * v9050)
  t153 = (v9056 - v9052)
  t154 = (v9050 - v9052)
  t155 = (v9070 - v9066)
  t156 = (v9052 + v9086)
  t157 = (v9088 + v9066)
  t158 = (v8759 - v9131)
  t159 = (v9146 + v9138)
  t160 = (v9234 - v9227)
  t161 = (v9244 + v9236)
  t162 = (v9287 * v9289)
  t163 = (v9289 + v9295)
  t164 = (v9291 + v9295)
  t165 = (v9297 * v9021)
  t166 = (v9040 - v9313)
  t167 = (v9305 - v9313)
  t168 = (v9329 - v9325)
  t169 = (v9313 + v9086)
  t170 = (v9347 + v9325)
  t171 = (v9388 + v9390)
  t172 = (v9394 - v9392)
  t173 = (v9419 - v9390)
  t174 = (v9427 - v9404)
  t175 = (v9443 + v9435)
  t176 = (v9453 + v9390)
  t177 = (v9463 - v9455)
  t178 = (v9475 - v9390)
  t179 = (v9392 + v9404)
  t180 = (v9465 - v9404)
  t181 = (v9483 - v9404)
  t182 = (v9445 * v9515)
  t183 = (v9491 + v9517)
  t184 = (v9499 - v9517)
  t185 = (v9507 - v9517)
  t186 = (v9521 + v9547)
  t187 = (v9537 - v9547)
  t188 = (v9021 * v9609)
  t189 = (v9601 - v9611)
  t190 = (v9623 + v9615)
  t191 = (v9609 - v9611)
  t192 = (v9611 + v9345)
  t193 = (v9633 - v9649)
  t194 = (v9641 + v9649)
  t195 = (v8856 + v7311)
  t196 = (v9704 - v9696)
  t197 = (v9720 - v9696)
  t198 = (v9722 - v9716)
  t199 = (v9740 + v9738)
  t200 = (v9742 * v9515)
  t201 = (v9756 - v9696)
  t202 = (v9758 - v9716)
  t203 = (v9766 - v9750)
  t204 = (v9782 + v9774)
  t205 = (v9696 + v3352)
  t206 = (v9792 + v9716)
  t207 = (v9800 + v9750)
  t208 = (v9816 + v9808)
  t209 = (v8874 - v9849)
  t210 = (v9859 + v9851)
  t211 = (v9851 - v9869)
  t212 = (v9881 + v9873)
  t213 = (v9883 * v9754)
  t214 = (v9873 - v9891)
  t215 = (v9903 + v9895)
  t216 = (v9895 - v9913)
  t217 = (v9925 + v9917)
  t218 = (v9939 + v9849)
  t219 = (v9947 + v9869)
  t220 = (v9955 + v9891)
  t221 = (v9963 + v9913)
  t222 = (v9987 + v9979)
  t223 = (v9989 + v8706)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v3365)
  t309 = extract<55:48>(v3365)
  t310 = extract<47:40>(v3365)
  t311 = extract<39:32>(v3365)
  t312 = extract<31:24>(v3365)
  t313 = extract<23:16>(v3365)
  t314 = extract<15:8>(v3365)
  t315 = extract<63:56>(v3391)
  t316 = extract<55:48>(v3391)
  t317 = extract<47:40>(v3391)
  t318 = extract<39:32>(v3391)
  t319 = extract<31:24>(v3391)
  t320 = extract<23:16>(v3391)
  t321 = extract<15:8>(v3391)
  t322 = extract<63:56>(v3404)
  t323 = extract<55:48>(v3404)
  t324 = extract<47:40>(v3404)
  t325 = extract<39:32>(v3404)
  t326 = extract<31:24>(v3404)
  t327 = extract<23:16>(v3404)
  t328 = extract<15:8>(v3404)
  t329 = extract<63:56>(v3417)
  t330 = extract<55:48>(v3417)
  t331 = extract<47:40>(v3417)
  t332 = extract<39:32>(v3417)
  t333 = extract<31:24>(v3417)
  t334 = extract<23:16>(v3417)
  t335 = extract<15:8>(v3417)
  t336 = extract<31:0>(v2053)
  t337 = extract<63:56>(v3431)
  t338 = extract<55:48>(v3431)
  t339 = extract<47:40>(v3431)
  t340 = extract<39:32>(v3431)
  t341 = extract<63:56>(v3463)
  t342 = extract<55:48>(v3463)
  t343 = extract<47:40>(v3463)
  t344 = extract<39:32>(v3463)
  t345 = extract<31:24>(v3463)
  t346 = extract<23:16>(v3463)
  t347 = extract<15:8>(v3463)
  t348 = extract<63:56>(v3482)
  t349 = extract<55:48>(v3482)
  t350 = extract<47:40>(v3482)
  t351 = extract<39:32>(v3482)
  t352 = extract<31:24>(v3482)
  t353 = extract<23:16>(v3482)
  t354 = extract<15:8>(v3482)
  t355 = extract<31:0>((v6531 * 0x8))
  t356 = extract<31:0>((v6531 * 0x4))
  t357 = (v6568 & 0x3fffffff)
  t358 = (0x3fffffff & v6568)
  t359 = (v3430 >> 0x1b)
  t360 = (v3430 >> 0x1c)
  t361 = extract<7:0>(v6687)
  t362 = zext<?>(v6736)
  t363 = extract<63:56>(v7195)
  t364 = extract<55:48>(v7195)
  t365 = extract<47:40>(v7195)
  t366 = extract<39:32>(v7195)
  t367 = extract<31:24>(v7195)
  t368 = extract<23:16>(v7195)
  t369 = extract<15:8>(v7195)
  t370 = (extract<31:0>(v7618) & 0x1)
  t371 = extract<63:56>(v7678)
  t372 = extract<55:48>(v7678)
  t373 = extract<47:40>(v7678)
  t374 = extract<39:32>(v7678)
  t375 = extract<31:24>(v7677)
  t376 = extract<23:16>(v7677)
  t377 = extract<15:8>(v7677)
  t378 = extract<63:56>(v7707)
  t379 = extract<55:48>(v7707)
  t380 = extract<47:40>(v7707)
  t381 = extract<39:32>(v7707)
  t382 = extract<31:24>(v7707)
  t383 = extract<23:16>(v7707)
  t384 = extract<15:8>(v7707)
  t385 = (extract<31:0>(v8075) & 0x1)
  t386 = extract<63:56>(v8078)
  t387 = extract<55:48>(v8078)
  t388 = extract<47:40>(v8078)
  t389 = extract<39:32>(v8078)
  t390 = extract<31:24>(v8077)
  t391 = extract<23:16>(v8077)
  t392 = extract<15:8>(v8077)
  t393 = extract<63:56>(v8147)
  t394 = extract<55:48>(v8147)
  t395 = extract<47:40>(v8147)
  t396 = extract<39:32>(v8147)
  t397 = extract<31:24>(v8147)
  t398 = extract<23:16>(v8147)
  t399 = extract<15:8>(v8147)
  t400 = extract<63:56>(v7765)
  t401 = extract<55:48>(v7765)
  t402 = extract<47:40>(v7765)
  t403 = extract<39:32>(v7765)
  t404 = extract<31:24>(v7765)
  t405 = extract<23:16>(v7765)
  t406 = extract<15:8>(v7765)
  t407 = extract<63:56>(v8500)
  t408 = extract<55:48>(v8500)
  t409 = extract<47:40>(v8500)
  t410 = extract<39:32>(v8500)
  t411 = extract<31:24>(v8500)
  t412 = extract<23:16>(v8500)
  t413 = extract<15:8>(v8500)
  t414 = extract<63:56>(v8706)
  t415 = extract<55:48>(v8706)
  t416 = extract<47:40>(v8706)
  t417 = extract<39:32>(v8706)
  t418 = extract<31:24>(v8706)
  t419 = extract<23:16>(v8706)
  t420 = extract<15:8>(v8706)
  t421 = extract<63:56>(v8841)
  t422 = extract<55:48>(v8841)
  t423 = extract<47:40>(v8841)
  t424 = extract<39:32>(v8841)
  t425 = extract<31:24>(v8841)
  t426 = extract<23:16>(v8841)
  t427 = extract<15:8>(v8841)
  t428 = extract<63:56>(v8892)
  t429 = extract<55:48>(v8892)
  t430 = extract<47:40>(v8892)
  t431 = extract<39:32>(v8892)
  t432 = extract<31:24>(v8892)
  t433 = extract<23:16>(v8892)
  t434 = extract<15:8>(v8892)
  t435 = extract<63:56>(v8997)
  t436 = extract<55:48>(v8997)
  t437 = extract<47:40>(v8997)
  t438 = extract<39:32>(v8997)
  t439 = extract<31:24>(v8997)
  t440 = extract<23:16>(v8997)
  t441 = extract<15:8>(v8997)
  t442 = extract<63:56>(v8987)
  t443 = extract<55:48>(v8987)
  t444 = extract<47:40>(v8987)
  t445 = extract<39:32>(v8987)
  t446 = extract<31:24>(v8987)
  t447 = extract<23:16>(v8987)
  t448 = extract<15:8>(v8987)
  t449 = extract<63:56>(v9108)
  t450 = extract<55:48>(v9108)
  t451 = extract<47:40>(v9108)
  t452 = extract<39:32>(v9108)
  t453 = extract<31:24>(v9108)
  t454 = extract<23:16>(v9108)
  t455 = extract<15:8>(v9108)
  t456 = extract<63:56>(v9367)
  t457 = extract<55:48>(v9367)
  t458 = extract<47:40>(v9367)
  t459 = extract<39:32>(v9367)
  t460 = extract<31:24>(v9367)
  t461 = extract<23:16>(v9367)
  t462 = extract<15:8>(v9367)
  t463 = extract<63:56>(v9573)
  t464 = extract<55:48>(v9573)
  t465 = extract<47:40>(v9573)
  t466 = extract<39:32>(v9573)
  t467 = extract<31:24>(v9573)
  t468 = extract<23:16>(v9573)
  t469 = extract<15:8>(v9573)
  t470 = extract<63:56>(v9677)
  t471 = extract<55:48>(v9677)
  t472 = extract<47:40>(v9677)
  t473 = extract<39:32>(v9677)
  t474 = extract<31:24>(v9677)
  t475 = extract<23:16>(v9677)
  t476 = extract<15:8>(v9677)
  t477 = extract<63:56>(v9830)
  t478 = extract<55:48>(v9830)
  t479 = extract<47:40>(v9830)
  t480 = extract<39:32>(v9830)
  t481 = extract<31:24>(v9830)
  t482 = extract<23:16>(v9830)
  t483 = extract<15:8>(v9830)
  t484 = extract<7:0>(v10065)
  t485 = (0x2 * extract<7:0>(v10065))
  t486 = (0x3 * extract<7:0>(v10065))
  t487 = (0x4 * extract<7:0>(v10065))
  t488 = (0x5 * extract<7:0>(v10065))
  t489 = (0x6 * extract<7:0>(v10065))
  t490 = (0x7 * extract<7:0>(v10065))
  t491 = (0x8 * extract<7:0>(v10065))
  t492 = (0x9 * extract<7:0>(v10065))
  t493 = (0xa * extract<7:0>(v10065))
  t494 = (0xb * extract<7:0>(v10065))
  t495 = (0xc * extract<7:0>(v10065))
  t496 = (0xd * extract<7:0>(v10065))
  t497 = (0xe * extract<7:0>(v10065))
  t498 = (0xf * extract<7:0>(v10065))
  t499 = (0x10 * extract<7:0>(v10065))
  t500 = (0x11 * extract<7:0>(v10065))
  t501 = (0x12 * extract<7:0>(v10065))
  t502 = (0x13 * extract<7:0>(v10065))
  t503 = (0x14 * extract<7:0>(v10065))
  t504 = (0x15 * extract<7:0>(v10065))
  t505 = (0x16 * extract<7:0>(v10065))
  t506 = (0x17 * extract<7:0>(v10065))
  t507 = (0x18 * extract<7:0>(v10065))
  t508 = (0x19 * extract<7:0>(v10065))
  t509 = (0x1a * extract<7:0>(v10065))
  t510 = (0x1b * extract<7:0>(v10065))
  t511 = (0x1c * extract<7:0>(v10065))
  t512 = (0x1d * extract<7:0>(v10065))
  t513 = (0x1e * extract<7:0>(v10065))
  t514 = (0x1f * extract<7:0>(v10065))
  t515 = (0x20 * extract<7:0>(v10065))
  t516 = (0x21 * extract<7:0>(v10065))
  t517 = (0x22 * extract<7:0>(v10065))
  t518 = (0x23 * extract<7:0>(v10065))
  t519 = (0x24 * extract<7:0>(v10065))
  t520 = (0x25 * extract<7:0>(v10065))
  t521 = (0x26 * extract<7:0>(v10065))
  t522 = (0x27 * extract<7:0>(v10065))
  t523 = (0x28 * extract<7:0>(v10065))
  t524 = (0x29 * extract<7:0>(v10065))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423847bc: mov rax, qword ptr [r12]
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

    // 0x14122c5ea: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3807;

    // 0x14122c5ff: mov r8, rax
    r8 = v3858;

    // 0x14122c644: imul rdi, r13
    rdi = v3907;

    // 0x14122c655: mov r15, r11
    r15 = v3501;

    // 0x14122c65f: imul r8, r13
    r8 = v3866;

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

    // 0x14122c935: imul rcx, r8
    rcx = v4996;

    // 0x14122c959: mov r14, qword ptr [rbp - 0x18]
    r14 = v2792;

    // 0x14122c963: mov r9, qword ptr [rbp - 0x60]
    r9 = v2892;

    // 0x14122c967: imul rsi, r9
    rsi = v5037;

    // 0x14122c99d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3524;

    // 0x14122c9a4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3450;

    // 0x14122c9b7: or rcx, rax
    rcx = v5186;

    // 0x14122c9ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122c9c5: imul r10, r8
    r10 = v5202;

    // 0x14122c9cf: imul rax, r9
    rax = v5216;

    // 0x14122ca1f: imul rsi, rbx
    rsi = v5304;

    // 0x14122ca26: mov rax, r14
    rax = v5045;

    // 0x14122ca2f: mov r10, rax
    r10 = v5326;

    // 0x14122ca4f: imul rdx, r8
    rdx = v5346;

    // 0x14122ca66: imul rcx, r9
    rcx = v5385;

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

    // 0x14122cea2: imul r13, qword ptr [rbp - 0x20]
    r13 = v6959;

    // 0x14122ceab: add rbx, r13
    rbx = t19;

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
    r14 = t20;

    // 0x14122cf5e: imul r14, qword ptr [rbp - 0x60]
    r14 = v7183;

    // 0x14122cf63: add r14, rbx
    r14 = t21;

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
    r8 = t22;

    // 0x14122cfb3: imul r8, rdi
    r8 = t23;

    // 0x14122cfb7: mov rcx, r8
    rcx = v7278;

    // 0x14122cfba: shr rcx, 0x3c
    rcx = t24;

    // 0x14122cfbe: mov rax, r8
    rax = v7278;

    // 0x14122cfc1: shr rax, 0x20
    rax = t25;

    // 0x14122cfc5: shr rax, cl
    rax = t26;

    // 0x14122cfd0: mov r10, r9
    r10 = v7311;

    // 0x14122cfd7: xor rax, r8
    rax = t27;

    // 0x14122cfda: imul rax, rdi
    rax = t28;

    // 0x14122cfe8: mov r8, rsi
    r8 = v7267;

    // 0x14122cfeb: xor r8, rdi
    r8 = t29;

    // 0x14122cfee: imul r8, rdi
    r8 = t30;

    // 0x14122cff2: mov rcx, r8
    rcx = v7353;

    // 0x14122cff5: shr rcx, 0x3c
    rcx = t31;

    // 0x14122cff9: mov rdx, r8
    rdx = v7353;

    // 0x14122cffc: shr rdx, 0x20
    rdx = t32;

    // 0x14122d000: shr rdx, cl
    rdx = t33;

    // 0x14122d003: xor rdx, r8
    rdx = t34;

    // 0x14122d006: imul rdx, rdi
    rdx = t35;

    // 0x14122d00a: xor rdx, rax
    rdx = t36;

    // 0x14122d017: mov r8, rsi
    r8 = v7267;

    // 0x14122d01a: xor r8, rdi
    r8 = t37;

    // 0x14122d01d: imul r8, rdi
    r8 = t38;

    // 0x14122d021: mov rcx, r8
    rcx = v7411;

    // 0x14122d024: shr rcx, 0x3c
    rcx = t39;

    // 0x14122d028: mov r9, r8
    r9 = v7411;

    // 0x14122d02b: shr r9, 0x20
    r9 = t40;

    // 0x14122d02f: shr r9, cl
    r9 = t41;

    // 0x14122d03c: xor rcx, rdx
    rcx = t42;

    // 0x14122d03f: xor r9, r8
    r9 = t43;

    // 0x14122d042: imul r9, rdi
    r9 = t44;

    // 0x14122d046: xor r9, rax
    r9 = t45;

    // 0x14122d053: xor r8, r9
    r8 = t46;

    // 0x14122d056: or r8, rcx
    r8 = t47;

    // 0x14122d063: mov rdi, rsi
    rdi = v7267;

    // 0x14122d066: xor rdi, rdx
    rdi = t48;

    // 0x14122d069: imul rdi, rdx
    rdi = t49;

    // 0x14122d06d: mov rcx, rdi
    rcx = v7494;

    // 0x14122d070: shr rcx, 0x3c
    rcx = t50;

    // 0x14122d074: mov r9, rdi
    r9 = v7494;

    // 0x14122d077: shr r9, 0x20
    r9 = t51;

    // 0x14122d07b: shr r9, cl
    r9 = t52;

    // 0x14122d07e: xor r9, rdi
    r9 = t53;

    // 0x14122d081: imul r9, rdx
    r9 = t54;

    // 0x14122d085: xor r9, rax
    r9 = t55;

    // 0x14122d092: xor rcx, r9
    rcx = t56;

    // 0x14122d0a7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2794;

    // 0x14122d0ae: mov r10, qword ptr [rbp - 0x38]
    r10 = v4930;

    // 0x14122d0c6: sub rdx, rdi
    rdx = v7588;

    // 0x14122d0c9: imul rdx, r9
    rdx = v7590;

    // 0x14122d0d0: or rcx, r8
    rcx = t57;

    // 0x14122d0d3: sete r9b
    r9 = t58;

    // 0x14122d0d7: mov r15, r9
    r15 = v7616;

    // 0x14122d0e4: mov r9, rsi
    r9 = v7267;

    // 0x14122d0e7: xor r9, r8
    r9 = t59;

    // 0x14122d0ea: imul r9, r8
    r9 = t60;

    // 0x14122d0ee: mov rcx, r9
    rcx = v7631;

    // 0x14122d0f1: shr rcx, 0x3c
    rcx = t61;

    // 0x14122d0f5: mov r12, r9
    r12 = v7631;

    // 0x14122d0f8: shr r12, 0x20
    r12 = t62;

    // 0x14122d0fc: shr r12, cl
    r12 = t63;

    // 0x14122d109: mov r11, qword ptr [rbp - 0x30]
    r11 = v5069;

    // 0x14122d10d: mov r14, qword ptr [rbp - 0x48]
    r14 = v5257;

    // 0x14122d115: and r15d, r10d
    r15 = t64;

    // 0x14122d11c: xor r12, r9
    r12 = t65;

    // 0x14122d11f: imul r12, r8
    r12 = t66;

    // 0x14122d123: xor r12, rax
    r12 = t67;

    // 0x14122d12d: add rdx, rdi
    rdx = v7598;

    // 0x14122d130: mov rax, r12
    rax = v7707;

    // 0x14122d133: sub rax, rdx
    rax = t68;

    // 0x14122d140: add rcx, rax
    rcx = t69;

    // 0x14122d143: imul rcx, r15
    rcx = t70;

    // 0x14122d147: add rcx, rdx
    rcx = t71;

    // 0x14122d14a: mov r14, rcx
    r14 = v7757;

    // 0x14122d157: mov r10, rsi
    r10 = v7267;

    // 0x14122d15a: xor r10, rdx
    r10 = t72;

    // 0x14122d15d: imul r10, rdx
    r10 = t73;

    // 0x14122d161: mov rcx, r10
    rcx = v7778;

    // 0x14122d164: shr rcx, 0x3c
    rcx = t74;

    // 0x14122d168: mov rdi, r10
    rdi = v7778;

    // 0x14122d16b: shr rdi, 0x20
    rdi = t75;

    // 0x14122d16f: shr rdi, cl
    rdi = t76;

    // 0x14122d17c: mov r11, rsi
    r11 = v7267;

    // 0x14122d17f: xor r11, r8
    r11 = t77;

    // 0x14122d182: imul r11, r8
    r11 = t78;

    // 0x14122d186: mov rcx, r11
    rcx = v7818;

    // 0x14122d189: shr rcx, 0x3c
    rcx = t79;

    // 0x14122d18d: mov rax, r11
    rax = v7818;

    // 0x14122d190: shr rax, 0x20
    rax = t80;

    // 0x14122d194: shr rax, cl
    rax = t81;

    // 0x14122d197: xor rdi, r10
    rdi = t82;

    // 0x14122d19a: imul rdi, rdx
    rdi = t83;

    // 0x14122d19e: xor rax, r11
    rax = t84;

    // 0x14122d1a1: imul rax, r8
    rax = t85;

    // 0x14122d1a5: xor rdi, rax
    rdi = t86;

    // 0x14122d1b2: xor rdx, rdi
    rdx = t87;

    // 0x14122d1bf: mov r8, rsi
    r8 = v7267;

    // 0x14122d1c2: xor r8, rdi
    r8 = t88;

    // 0x14122d1c5: imul r8, rdi
    r8 = t89;

    // 0x14122d1c9: mov rcx, r8
    rcx = v7896;

    // 0x14122d1cc: shr rcx, 0x3c
    rcx = t90;

    // 0x14122d1d0: mov r10, r8
    r10 = v7896;

    // 0x14122d1d3: shr r10, 0x20
    r10 = t91;

    // 0x14122d1d7: shr r10, cl
    r10 = t92;

    // 0x14122d1da: xor r10, r8
    r10 = t93;

    // 0x14122d1dd: imul r10, rdi
    r10 = t94;

    // 0x14122d1e1: xor r10, rax
    r10 = t95;

    // 0x14122d1ee: xor rdi, r10
    rdi = t96;

    // 0x14122d1fb: mov r10, rsi
    r10 = v7267;

    // 0x14122d1fe: mov r8, rsi
    r8 = v7267;

    // 0x14122d201: xor r10, r9
    r10 = t97;

    // 0x14122d204: imul r10, r9
    r10 = t98;

    // 0x14122d208: mov rcx, r10
    rcx = v7965;

    // 0x14122d20b: shr rcx, 0x3c
    rcx = t99;

    // 0x14122d20f: mov r11, r10
    r11 = v7965;

    // 0x14122d212: shr r11, 0x20
    r11 = t100;

    // 0x14122d216: shr r11, cl
    r11 = t101;

    // 0x14122d219: or rdi, rdx
    rdi = t102;

    // 0x14122d21c: xor r11, r10
    r11 = t103;

    // 0x14122d21f: imul r11, r9
    r11 = t104;

    // 0x14122d223: xor r11, rax
    r11 = t105;

    // 0x14122d230: xor rcx, r11
    rcx = t106;

    // 0x14122d233: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2911;

    // 0x14122d245: sub r12, r14
    r12 = t107;

    // 0x14122d24f: imul r12, rdx
    r12 = v8041;

    // 0x14122d253: or rcx, rdi
    rcx = t108;

    // 0x14122d25b: sete cl
    rcx = t109;

    // 0x14122d25e: and ecx, esi
    rcx = t110;

    // 0x14122d260: mov r15, rcx
    r15 = v8078;

    // 0x14122d271: xor r8, rdx
    r8 = t111;

    // 0x14122d274: imul r8, rdx
    r8 = t112;

    // 0x14122d278: mov rcx, r8
    rcx = v8107;

    // 0x14122d27b: shr rcx, 0x3c
    rcx = t113;

    // 0x14122d27f: mov rsi, r8
    rsi = v8107;

    // 0x14122d282: shr rsi, 0x20
    rsi = t114;

    // 0x14122d286: shr rsi, cl
    rsi = t115;

    // 0x14122d289: xor rsi, r8
    rsi = t116;

    // 0x14122d28c: imul rsi, rdx
    rsi = t117;

    // 0x14122d290: xor rsi, rax
    rsi = t118;

    // 0x14122d29a: mov rax, rsi
    rax = v8147;

    // 0x14122d29d: sub rax, r14
    rax = t119;

    // 0x14122d2a0: mov r8, r14
    r8 = v7765;

    // 0x14122d2aa: sub rax, r12
    rax = t120;

    // 0x14122d2b7: add r14, rax
    r14 = t121;

    // 0x14122d2c4: mov rbx, r13
    rbx = v7216;

    // 0x14122d2c7: xor rbx, r10
    rbx = v8206;

    // 0x14122d2ce: mov rcx, rbx
    rcx = v8217;

    // 0x14122d2d5: mov r11, rbx
    r11 = v8217;

    // 0x14122d2e9: mov rax, r13
    rax = v7216;

    // 0x14122d2ec: xor rax, rsi
    rax = v8246;

    // 0x14122d2f3: mov rcx, rax
    rcx = v8257;

    // 0x14122d2fa: mov rdx, rax
    rdx = v8257;

    // 0x14122d301: shr rdx, cl
    rdx = v8272;

    // 0x14122d32c: mov rsi, r13
    rsi = v7216;

    // 0x14122d32f: mov rdi, r13
    rdi = v7216;

    // 0x14122d332: xor rsi, rax
    rsi = v8324;

    // 0x14122d339: mov rcx, rsi
    rcx = v8337;

    // 0x14122d340: mov r11, rsi
    r11 = v8337;

    // 0x14122d361: imul r14, r15
    r14 = t122;

    // 0x14122d365: mov r13, qword ptr [rbp - 0x60]
    r13 = v2892;

    // 0x14122d36f: lea r11, [r12 + r14]
    r11 = t123;

    // 0x14122d373: add r11, r8
    r11 = t124;

    // 0x14122d380: sub rsi, r11
    rsi = t125;

    // 0x14122d38a: imul rsi, rcx
    rsi = v8420;

    // 0x14122d39e: mov rax, rdi
    rax = v8328;

    // 0x14122d3a1: mov r8, rdi
    r8 = v8328;

    // 0x14122d3a4: xor rax, r9
    rax = v8454;

    // 0x14122d3ab: mov rcx, rax
    rcx = v8467;

    // 0x14122d3b2: mov r10, rax
    r10 = v8467;

    // 0x14122d3c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v5405;

    // 0x14122d3ca: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7195;

    // 0x14122d3fc: mov r13, rcx
    r13 = v8554;

    // 0x14122d409: mov rdi, r8
    rdi = v8458;

    // 0x14122d40c: xor rdi, rax
    rdi = v8563;

    // 0x14122d413: mov rcx, rdi
    rcx = v8574;

    // 0x14122d41a: mov r8, rdi
    r8 = v8574;

    // 0x14122d432: mov rax, r8
    rax = v8614;

    // 0x14122d435: sub rax, qword ptr [rbp - 0x88]
    rax = t126;

    // 0x14122d43c: sub rax, r12
    rax = t127;

    // 0x14122d43f: sub rax, r14
    rax = t128;

    // 0x14122d442: sub rax, rsi
    rax = t129;

    // 0x14122d44f: add rcx, rax
    rcx = t130;

    // 0x14122d452: add r11, qword ptr [rbp - 0xf8]
    r11 = t131;

    // 0x14122d459: add r11, rsi
    r11 = t132;

    // 0x14122d466: add rax, r11
    rax = t133;

    // 0x14122d46d: add rax, rcx
    rax = v8694;

    // 0x14122d486: mov rax, qword ptr [rbp - 0x98]
    rax = v7707;

    // 0x14122d48d: sub rax, qword ptr [rbp - 0x70]
    rax = t134;

    // 0x14122d49b: add rbx, rax
    rbx = t135;

    // 0x14122d4ad: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3404;

    // 0x14122d4b4: mov r11, qword ptr [rbp - 0x140]
    r11 = v3391;

    // 0x14122d4bb: sub r8, r11
    r8 = t136;

    // 0x14122d4be: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7570;

    // 0x14122d4c5: imul r8, r14
    r8 = v8761;

    // 0x14122d4c9: add r8, r11
    r8 = t137;

    // 0x14122d4cc: mov rax, qword ptr [rbp - 0xc8]
    rax = v3365;

    // 0x14122d4d3: sub rax, r8
    rax = t138;

    // 0x14122d4d6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6664;

    // 0x14122d4da: imul rsi, r14
    rsi = v8793;

    // 0x14122d4e2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5805;

    // 0x14122d4f0: mov r15, qword ptr [rbp - 0x48]
    r15 = v7678;

    // 0x14122d4f4: imul rcx, r15
    rcx = t139;

    // 0x14122d4ff: imul rbx, r15
    rbx = t140;

    // 0x14122d50d: add r12, rdi
    r12 = v8860;

    // 0x14122d510: imul r12, r14
    r12 = v8862;

    // 0x14122d524: imul rcx, r15
    rcx = t141;

    // 0x14122d52c: or r15, qword ptr [rbp - 0x38]
    r15 = t142;

    // 0x14122d530: or r15, qword ptr [rbp - 0x68]
    r15 = t143;

    // 0x14122d534: mov rsi, r15
    rsi = v8914;

    // 0x14122d537: imul rsi, rax
    rsi = t144;

    // 0x14122d53b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3378;

    // 0x14122d542: sub r9, r8
    r9 = t145;

    // 0x14122d545: add r8, rsi
    r8 = t146;

    // 0x14122d548: sub r9, rsi
    r9 = t147;

    // 0x14122d54b: sub rax, rsi
    rax = t148;

    // 0x14122d54e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8428;

    // 0x14122d552: imul r9, rcx
    r9 = v8945;

    // 0x14122d556: add r8, r9
    r8 = t149;

    // 0x14122d559: sub rax, r9
    rax = t150;

    // 0x14122d560: add rax, r8
    rax = v8967;

    // 0x14122d563: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x14122d56a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8706;

    // 0x14122d575: or r15, r14
    r15 = t151;

    // 0x14122d578: mov rax, qword ptr [rbp - 0x138]
    rax = v3879;

    // 0x14122d593: mov rsi, r15
    rsi = v9021;

    // 0x14122d596: mov rax, qword ptr [rbp - 0x148]
    rax = v3463;

    // 0x14122d59d: imul rsi, rax
    rsi = t152;

    // 0x14122d5a1: mov r9, r8
    r9 = v9040;

    // 0x14122d5a4: sub r9, rsi
    r9 = t153;

    // 0x14122d5a7: imul r9, rcx
    r9 = v9058;

    // 0x14122d5ab: sub rax, rsi
    rax = t154;

    // 0x14122d5ae: sub rax, r9
    rax = t155;

    // 0x14122d5b1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5230;

    // 0x14122d5b8: add rsi, rdx
    rsi = t156;

    // 0x14122d5bb: add rsi, r9
    rsi = t157;

    // 0x14122d5c2: add rsi, rax
    rsi = v9096;

    // 0x14122d5d3: mov r14, qword ptr [rbp - 0x28]
    r14 = v2794;

    // 0x14122d5da: sub r11, rsi
    r11 = t158;

    // 0x14122d5e7: add r9, r11
    r9 = t159;

    // 0x14122d603: or rsi, r13
    rsi = v8561;

    // 0x14122d60e: add r11, r9
    r11 = v9158;

    // 0x14122d622: mov rax, qword ptr [rbp - 0xd0]
    rax = v3404;

    // 0x14122d629: sub rax, r9
    rax = t160;

    // 0x14122d636: add r11, rax
    r11 = t161;

    // 0x14122d64a: add rsi, r11
    rsi = v9260;

    // 0x14122d65e: mov r9, qword ptr [rbp - 0x150]
    r9 = v3417;

    // 0x14122d665: imul rsi, r9
    rsi = t162;

    // 0x14122d669: mov rax, qword ptr [rbp - 0xf0]
    rax = v3209;

    // 0x14122d670: add r9, rax
    r9 = t163;

    // 0x14122d673: add rsi, rax
    rsi = t164;

    // 0x14122d676: imul r9, r15
    r9 = t165;

    // 0x14122d67a: sub r8, r9
    r8 = t166;

    // 0x14122d67d: imul r8, rcx
    r8 = v9317;

    // 0x14122d681: sub rsi, r9
    rsi = t167;

    // 0x14122d684: sub rsi, r8
    rsi = t168;

    // 0x14122d687: mov r14, rdx
    r14 = v9086;

    // 0x14122d68a: add r9, rdx
    r9 = t169;

    // 0x14122d68d: add r9, r8
    r9 = t170;

    // 0x14122d694: add r9, rsi
    r9 = v9355;

    // 0x14122d69e: mov r13, r10
    r13 = v8995;

    // 0x14122d6a1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8812;

    // 0x14122d6a5: mov rax, qword ptr [rbp - 0xc8]
    rax = v8841;

    // 0x14122d6ac: lea rsi, [rcx + rax]
    rsi = t171;

    // 0x14122d6ba: sub r8, rsi
    r8 = t172;

    // 0x14122d6bd: imul r8, qword ptr [rbp - 0x38]
    r8 = v9396;

    // 0x14122d6cc: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x14122d6d6: sub r9, rax
    r9 = t173;

    // 0x14122d6d9: sub r9, r8
    r9 = t174;

    // 0x14122d6e6: add r11, r9
    r11 = t175;

    // 0x14122d6e9: mov r9, qword ptr [rbp - 0x10]
    r9 = v8795;

    // 0x14122d6ed: add r9, rax
    r9 = t176;

    // 0x14122d6f0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7156;

    // 0x14122d6f7: sub rdx, r9
    rdx = t177;

    // 0x14122d6fa: mov r9, qword ptr [rbp - 0x40]
    r9 = v2924;

    // 0x14122d701: sub r9, rax
    r9 = t178;

    // 0x14122d704: add rsi, r8
    rsi = t179;

    // 0x14122d707: sub rdx, r8
    rdx = t180;

    // 0x14122d70a: sub r9, r8
    r9 = t181;

    // 0x14122d70d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8078;

    // 0x14122d711: imul r11, rcx
    r11 = t182;

    // 0x14122d715: add rsi, r11
    rsi = t183;

    // 0x14122d718: sub rdx, r11
    rdx = t184;

    // 0x14122d71b: sub r9, r11
    r9 = t185;

    // 0x14122d71e: mov r11, qword ptr [rbp - 0x30]
    r11 = v8428;

    // 0x14122d722: imul rdx, r11
    rdx = v9529;

    // 0x14122d726: add rsi, rdx
    rsi = t186;

    // 0x14122d729: sub r9, rdx
    r9 = t187;

    // 0x14122d72c: mov rax, qword ptr [rbp - 0x50]
    rax = v8561;

    // 0x14122d734: add r9, rsi
    r9 = v9551;

    // 0x14122d752: mov r8, qword ptr [rbp - 0x158]
    r8 = v3482;

    // 0x14122d759: imul r15, r8
    r15 = t188;

    // 0x14122d75d: sub rdx, r15
    rdx = t189;

    // 0x14122d76a: add rsi, rdx
    rsi = t190;

    // 0x14122d76d: sub r8, r15
    r8 = t191;

    // 0x14122d770: add r15, r14
    r15 = t192;

    // 0x14122d773: imul rsi, r11
    rsi = v9625;

    // 0x14122d777: mov r9, r11
    r9 = v9545;

    // 0x14122d77a: sub r8, rsi
    r8 = t193;

    // 0x14122d77d: add r15, rsi
    r15 = t194;

    // 0x14122d780: mov r11, rax
    r11 = v9567;

    // 0x14122d787: add r15, r8
    r15 = v9663;

    // 0x14122d791: add rbx, qword ptr [rbp - 0x70]
    rbx = t195;

    // 0x14122d79f: sub rdx, rbx
    rdx = t196;

    // 0x14122d7a2: mov rax, qword ptr [rbp - 0x38]
    rax = v8049;

    // 0x14122d7a6: imul rdx, rax
    rdx = v9706;

    // 0x14122d7aa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8147;

    // 0x14122d7b1: sub rsi, rbx
    rsi = t197;

    // 0x14122d7b4: sub rsi, rdx
    rsi = t198;

    // 0x14122d7b7: mov r8, rsi
    r8 = v9730;

    // 0x14122d7c4: add rsi, r8
    rsi = t199;

    // 0x14122d7c7: imul rsi, rcx
    rsi = t200;

    // 0x14122d7cb: mov r14, rcx
    r14 = v9515;

    // 0x14122d7ce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8614;

    // 0x14122d7d2: sub rcx, rbx
    rcx = t201;

    // 0x14122d7d5: sub rcx, rdx
    rcx = t202;

    // 0x14122d7d8: sub rcx, rsi
    rcx = t203;

    // 0x14122d7e5: add r8, rcx
    r8 = t204;

    // 0x14122d7e8: add rbx, qword ptr [rbp - 0xf8]
    rbx = t205;

    // 0x14122d7ef: add rbx, rdx
    rbx = t206;

    // 0x14122d7f2: add rbx, rsi
    rbx = t207;

    // 0x14122d7ff: add rdx, rbx
    rdx = t208;

    // 0x14122d806: add rdx, r8
    rdx = v9818;

    // 0x14122d810: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8892;

    // 0x14122d814: sub rdi, rbx
    rdi = t209;

    // 0x14122d821: add rcx, rdi
    rcx = t210;

    // 0x14122d824: imul rcx, rax
    rcx = v9861;

    // 0x14122d828: sub rdi, rcx
    rdi = t211;

    // 0x14122d835: add rdx, rdi
    rdx = t212;

    // 0x14122d838: imul rdx, r14
    rdx = t213;

    // 0x14122d83c: sub rdi, rdx
    rdi = t214;

    // 0x14122d849: add rsi, rdi
    rsi = t215;

    // 0x14122d84c: imul rsi, r9
    rsi = v9905;

    // 0x14122d850: sub rdi, rsi
    rdi = t216;

    // 0x14122d85d: add r8, rdi
    r8 = t217;

    // 0x14122d86b: add r12, rbx
    r12 = t218;

    // 0x14122d86e: add r12, rcx
    r12 = t219;

    // 0x14122d871: add r12, rdx
    r12 = t220;

    // 0x14122d874: add r12, rsi
    r12 = t221;

    // 0x14122d877: add r12, r8
    r12 = v9971;

    // 0x14122d884: add rax, r12
    rax = t222;

    // 0x14122d887: add rax, qword ptr [rbp - 0x20]
    rax = t223;

    // 0x14122d88b: mov r12, r13
    r12 = v9386;

    // 0x14122d895: pop rbp
    rbp = v2057;

    // 0x1403feb05: mov rsp, r12
    rsp = v10005;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9108;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9206;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9268;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9367;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9573;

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
    rdx = v9677;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403feb15: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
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
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x140428f75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423847cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423847de: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14122c272: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14122c2aa: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x14122c2ae: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14122c2cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x436aff34aa20b517;

    // 0x14122c2d2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14122c2e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x436aff34aa20b518;

    // 0x14122c2f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68e861bc626a6540;

    // 0x14122c2fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2911;

    // 0x14122c314: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x68e861bc626a653f;

    // 0x14122c317: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0xc0;
    *(uint8_t*)0x7fff001fee0e = 0xd;
    *(uint8_t*)0x7fff001fee0d = 0x7a;
    *(uint8_t*)0x7fff001fee0c = 0x98;
    *(uint8_t*)0x7fff001fee0b = 0xde;
    *(uint8_t*)0x7fff001fee0a = 0x22;
    *(uint8_t*)0x7fff001fee09 = 0x67;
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
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0xb7;
    *(uint8_t*)0x7fff001fed55 = 0x20;
    *(uint8_t*)0x7fff001fed54 = 0xd7;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0xe8;
    *(uint8_t*)0x7fff001fed51 = 0x86;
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
    *(uint8_t*)0x7fff001fed6f = t308;
    *(uint8_t*)0x7fff001fed6e = t309;
    *(uint8_t*)0x7fff001fed6d = t310;
    *(uint8_t*)0x7fff001fed6c = t311;
    *(uint8_t*)0x7fff001fed6b = t312;
    *(uint8_t*)0x7fff001fed6a = t313;
    *(uint8_t*)0x7fff001fed69 = t314;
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
    *(uint8_t*)0x7fff001fecf7 = t315;
    *(uint8_t*)0x7fff001fecf6 = t316;
    *(uint8_t*)0x7fff001fecf5 = t317;
    *(uint8_t*)0x7fff001fecf4 = t318;
    *(uint8_t*)0x7fff001fecf3 = t319;
    *(uint8_t*)0x7fff001fecf2 = t320;
    *(uint8_t*)0x7fff001fecf1 = t321;
    *(uint64_t*)0x7fff001fecf0 = v3391;

    // 0x14122c4b2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t322;
    *(uint8_t*)0x7fff001fed66 = t323;
    *(uint8_t*)0x7fff001fed65 = t324;
    *(uint8_t*)0x7fff001fed64 = t325;
    *(uint8_t*)0x7fff001fed63 = t326;
    *(uint8_t*)0x7fff001fed62 = t327;
    *(uint8_t*)0x7fff001fed61 = t328;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x14122c4c1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t329;
    *(uint8_t*)0x7fff001fece6 = t330;
    *(uint8_t*)0x7fff001fece5 = t331;
    *(uint8_t*)0x7fff001fece4 = t332;
    *(uint8_t*)0x7fff001fece3 = t333;
    *(uint8_t*)0x7fff001fece2 = t334;
    *(uint8_t*)0x7fff001fece1 = t335;
    *(uint64_t*)0x7fff001fece0 = v3417;

    // 0x14122c4c8: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t336;

    // 0x14122c4d0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t337;
    *(uint8_t*)0x7fff001fedce = t338;
    *(uint8_t*)0x7fff001fedcd = t339;
    *(uint8_t*)0x7fff001fedcc = t340;
    *(uint8_t*)0x7fff001fedcb = t270;
    *(uint8_t*)0x7fff001fedca = t271;
    *(uint8_t*)0x7fff001fedc9 = t272;
    *(uint64_t*)0x7fff001fedc8 = v3431;

    // 0x14122c4ef: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0xd6;
    *(uint8_t*)0x7fff001fed46 = 0x45;
    *(uint8_t*)0x7fff001fed45 = 0x53;
    *(uint8_t*)0x7fff001fed44 = 0xf;
    *(uint8_t*)0x7fff001fed43 = 0xa4;
    *(uint8_t*)0x7fff001fed42 = 0xe4;
    *(uint8_t*)0x7fff001fed41 = 0xa;
    *(uint64_t*)0x7fff001fed40 = v3209;

    // 0x14122c4f9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t341;
    *(uint8_t*)0x7fff001fecee = t342;
    *(uint8_t*)0x7fff001feced = t343;
    *(uint8_t*)0x7fff001fecec = t344;
    *(uint8_t*)0x7fff001feceb = t345;
    *(uint8_t*)0x7fff001fecea = t346;
    *(uint8_t*)0x7fff001fece9 = t347;
    *(uint64_t*)0x7fff001fece8 = v3463;

    // 0x14122c503: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t348;
    *(uint8_t*)0x7fff001fecde = t349;
    *(uint8_t*)0x7fff001fecdd = t350;
    *(uint8_t*)0x7fff001fecdc = t351;
    *(uint8_t*)0x7fff001fecdb = t352;
    *(uint8_t*)0x7fff001fecda = t353;
    *(uint8_t*)0x7fff001fecd9 = t354;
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
    *(uint8_t*)0x7fff001fecff = 0x5b;
    *(uint8_t*)0x7fff001fecfe = 0xd7;
    *(uint8_t*)0x7fff001fecfd = 0x83;
    *(uint8_t*)0x7fff001fecfc = 0x12;
    *(uint8_t*)0x7fff001fecfb = 0xca;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0x99;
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
    *(uint8_t*)0x7fff001fee2f = 0xac;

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
    *(uint32_t*)0x7fff001fed90 = 0x2c;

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
    *(uint8_t*)0x7fff001fed4b = 0x21;
    *(uint8_t*)0x7fff001fed4a = 0xdd;
    *(uint8_t*)0x7fff001fed49 = 0x82;
    *(uint8_t*)0x7fff001fed48 = 0xd4;
    *(uint32_t*)0x7fff001fed48 = 0x21dd82d4;

    // 0x14122c8e8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8fbd31b08755b0c8;

    // 0x14122c90d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4930;

    // 0x14122c96e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5069;

    // 0x14122c983: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xbc;

    // 0x14122c997: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122c9e4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0xba;
    *(uint8_t*)0x7fff001fed75 = 0xac;
    *(uint8_t*)0x7fff001fed74 = 0xf0;
    *(uint8_t*)0x7fff001fed73 = 0x5b;
    *(uint8_t*)0x7fff001fed72 = 0x1b;
    *(uint8_t*)0x7fff001fed71 = 0xf5;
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
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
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
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6254;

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
    *(bytes<0>*)<sym> = t355;

    // 0x14122cd87: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0xc4;

    // 0x14122cd8d: lea eax, [rax + rsi*4]
    *(bytes<0>*)<sym> = t356;

    // 0x14122cda0: and edx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x14122cda2: and ecx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x14122cda4: and eax, r13d
    *(bytes<0>*)<sym> = t358;

    // 0x14122cdb4: shr eax, 0x1b
    *(bytes<0>*)<sym> = t359;

    // 0x14122cdca: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6664;

    // 0x14122cdd3: shr esi, 0x1c
    *(bytes<0>*)<sym> = t360;

    // 0x14122cdd6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cddc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14122cdee: movzx ecx, sil
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x14122cec5: cmp r11, r10
    *(bytes<0>*)<sym> = v6809;

    // 0x14122cee6: cmp rdx, r10
    *(bytes<0>*)<sym> = v6840;

    // 0x14122cf01: mov word ptr [r8 + rsi], r9w
    *(uint8_t*)0x7fff001fecc1 = 0x82;
    *(uint16_t*)0x7fff001fecc0 = 0x82d4;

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
    *(uint8_t*)0x7fff001feda7 = t363;
    *(uint8_t*)0x7fff001feda6 = t364;
    *(uint8_t*)0x7fff001feda5 = t365;
    *(uint8_t*)0x7fff001feda4 = t366;
    *(uint8_t*)0x7fff001feda3 = t367;
    *(uint8_t*)0x7fff001feda2 = t368;
    *(uint8_t*)0x7fff001feda1 = t369;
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
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x60;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x4;
    *(uint64_t*)0x7fff001ff0c0 = v7664;

    // 0x14122d115: and r15d, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x14122d118: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t371;
    *(uint8_t*)0x7fff001fedee = t372;
    *(uint8_t*)0x7fff001feded = t373;
    *(uint8_t*)0x7fff001fedec = t374;
    *(uint8_t*)0x7fff001fedeb = t375;
    *(uint8_t*)0x7fff001fedea = t376;
    *(uint8_t*)0x7fff001fede9 = t377;
    *(uint64_t*)0x7fff001fede8 = v7678;

    // 0x14122d126: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t378;
    *(uint8_t*)0x7fff001fed9e = t379;
    *(uint8_t*)0x7fff001fed9d = t380;
    *(uint8_t*)0x7fff001fed9c = t381;
    *(uint8_t*)0x7fff001fed9b = t382;
    *(uint8_t*)0x7fff001fed9a = t383;
    *(uint8_t*)0x7fff001fed99 = t384;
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

    // 0x14122d25e: and ecx, esi
    *(bytes<0>*)<sym> = t385;

    // 0x14122d263: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v8078;

    // 0x14122d293: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v8147;

    // 0x14122d2a3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t400;
    *(uint8_t*)0x7fff001fedae = t401;
    *(uint8_t*)0x7fff001fedad = t402;
    *(uint8_t*)0x7fff001fedac = t403;
    *(uint8_t*)0x7fff001fedab = t404;
    *(uint8_t*)0x7fff001fedaa = t405;
    *(uint8_t*)0x7fff001feda9 = t406;
    *(uint64_t*)0x7fff001feda8 = v7765;

    // 0x14122d386: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8428;

    // 0x14122d3d1: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001ff00f = t407;
    *(uint8_t*)0x7fff001ff00e = t408;
    *(uint8_t*)0x7fff001ff00d = t409;
    *(uint8_t*)0x7fff001ff00c = t410;
    *(uint8_t*)0x7fff001ff00b = t411;
    *(uint8_t*)0x7fff001ff00a = t412;
    *(uint8_t*)0x7fff001ff009 = t413;
    *(uint64_t*)0x7fff001ff008 = v8500;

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
    *(uint64_t*)0x7fff001fedd0 = v8614;

    // 0x14122d470: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t414;
    *(uint8_t*)0x7fff001fee16 = t415;
    *(uint8_t*)0x7fff001fee15 = t416;
    *(uint8_t*)0x7fff001fee14 = t417;
    *(uint8_t*)0x7fff001fee13 = t418;
    *(uint8_t*)0x7fff001fee12 = t419;
    *(uint8_t*)0x7fff001fee11 = t420;
    *(uint64_t*)0x7fff001fee10 = v8706;

    // 0x14122d4de: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x78;
    *(uint8_t*)0x7fff001fee26 = 0x2e;
    *(uint8_t*)0x7fff001fee25 = 0xd1;
    *(uint8_t*)0x7fff001fee24 = 0xb8;
    *(uint8_t*)0x7fff001fee23 = 0xd;
    *(uint8_t*)0x7fff001fee22 = 0x59;
    *(uint8_t*)0x7fff001fee21 = 0xa3;
    *(uint64_t*)0x7fff001fee20 = v8795;

    // 0x14122d4e9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x8c;
    *(uint8_t*)0x7fff001fee1e = 0x6;
    *(uint8_t*)0x7fff001fee1d = 0x26;
    *(uint8_t*)0x7fff001fee1c = 0xd6;
    *(uint8_t*)0x7fff001fee1b = 0x46;
    *(uint8_t*)0x7fff001fee1a = 0x2b;
    *(uint8_t*)0x7fff001fee19 = 0xe5;
    *(uint64_t*)0x7fff001fee18 = v8812;

    // 0x14122d4f8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t421;
    *(uint8_t*)0x7fff001fed6e = t422;
    *(uint8_t*)0x7fff001fed6d = t423;
    *(uint8_t*)0x7fff001fed6c = t424;
    *(uint8_t*)0x7fff001fed6b = t425;
    *(uint8_t*)0x7fff001fed6a = t426;
    *(uint8_t*)0x7fff001fed69 = t427;
    *(uint64_t*)0x7fff001fed68 = v8841;

    // 0x14122d528: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t428;
    *(uint8_t*)0x7fff001fedbe = t429;
    *(uint8_t*)0x7fff001fedbd = t430;
    *(uint8_t*)0x7fff001fedbc = t431;
    *(uint8_t*)0x7fff001fedbb = t432;
    *(uint8_t*)0x7fff001fedba = t433;
    *(uint8_t*)0x7fff001fedb9 = t434;
    *(uint64_t*)0x7fff001fedb8 = v8892;

    // 0x14122d56e: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v8997;

    // 0x14122d571: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v8987;

    // 0x14122d5c5: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v9108;

    // 0x14122d606: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8561;

    // 0x14122d611: mov qword ptr [r10 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0xc7;
    *(uint8_t*)0x7fff001fee96 = 0x76;
    *(uint8_t*)0x7fff001fee95 = 0xea;
    *(uint8_t*)0x7fff001fee94 = 0x95;
    *(uint8_t*)0x7fff001fee93 = 0x33;
    *(uint8_t*)0x7fff001fee92 = 0xc5;
    *(uint8_t*)0x7fff001fee91 = 0xc3;
    *(uint64_t*)0x7fff001fee90 = v9206;

    // 0x14122d64d: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x80;
    *(uint8_t*)0x7fff001feece = 0xb8;
    *(uint8_t*)0x7fff001feecd = 0xf0;
    *(uint8_t*)0x7fff001feecc = 0xa;
    *(uint8_t*)0x7fff001feecb = 0x55;
    *(uint8_t*)0x7fff001feeca = 0x64;
    *(uint8_t*)0x7fff001feec9 = 0xb1;
    *(uint64_t*)0x7fff001feec8 = v9268;

    // 0x14122d697: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t456;
    *(uint8_t*)0x7fff001fef2e = t457;
    *(uint8_t*)0x7fff001fef2d = t458;
    *(uint8_t*)0x7fff001fef2c = t459;
    *(uint8_t*)0x7fff001fef2b = t460;
    *(uint8_t*)0x7fff001fef2a = t461;
    *(uint8_t*)0x7fff001fef29 = t462;
    *(uint64_t*)0x7fff001fef28 = v9367;

    // 0x14122d737: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t463;
    *(uint8_t*)0x7fff001fef36 = t464;
    *(uint8_t*)0x7fff001fef35 = t465;
    *(uint8_t*)0x7fff001fef34 = t466;
    *(uint8_t*)0x7fff001fef33 = t467;
    *(uint8_t*)0x7fff001fef32 = t468;
    *(uint8_t*)0x7fff001fef31 = t469;
    *(uint64_t*)0x7fff001fef30 = v9573;

    // 0x14122d78a: mov qword ptr [r13 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v9677;

    // 0x14122d809: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v9830;

    // 0x1403feb08: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x1403feb0d;

    // 0x1403feb15: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x1403feb19;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t484;
    *(uint8_t*)0xc776ea9533c5c34f = t484;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t485;
    *(uint8_t*)0xc776ea9533c5c34f = t485;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t486;
    *(uint8_t*)0xc776ea9533c5c34f = t486;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t487;
    *(uint8_t*)0xc776ea9533c5c34f = t487;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t488;
    *(uint8_t*)0xc776ea9533c5c34f = t488;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t489;
    *(uint8_t*)0xc776ea9533c5c34f = t489;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t490;
    *(uint8_t*)0xc776ea9533c5c34f = t490;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t491;
    *(uint8_t*)0xc776ea9533c5c34f = t491;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t492;
    *(uint8_t*)0xc776ea9533c5c34f = t492;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t493;
    *(uint8_t*)0xc776ea9533c5c34f = t493;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t494;
    *(uint8_t*)0xc776ea9533c5c34f = t494;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t495;
    *(uint8_t*)0xc776ea9533c5c34f = t495;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t496;
    *(uint8_t*)0xc776ea9533c5c34f = t496;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t497;
    *(uint8_t*)0xc776ea9533c5c34f = t497;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t498;
    *(uint8_t*)0xc776ea9533c5c34f = t498;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t499;
    *(uint8_t*)0xc776ea9533c5c34f = t499;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t500;
    *(uint8_t*)0xc776ea9533c5c34f = t500;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t501;
    *(uint8_t*)0xc776ea9533c5c34f = t501;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t502;
    *(uint8_t*)0xc776ea9533c5c34f = t502;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t503;
    *(uint8_t*)0xc776ea9533c5c34f = t503;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t504;
    *(uint8_t*)0xc776ea9533c5c34f = t504;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t505;
    *(uint8_t*)0xc776ea9533c5c34f = t505;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t506;
    *(uint8_t*)0xc776ea9533c5c34f = t506;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t507;
    *(uint8_t*)0xc776ea9533c5c34f = t507;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t508;
    *(uint8_t*)0xc776ea9533c5c34f = t508;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t509;
    *(uint8_t*)0xc776ea9533c5c34f = t509;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t510;
    *(uint8_t*)0xc776ea9533c5c34f = t510;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t511;
    *(uint8_t*)0xc776ea9533c5c34f = t511;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t512;
    *(uint8_t*)0xc776ea9533c5c34f = t512;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t513;
    *(uint8_t*)0xc776ea9533c5c34f = t513;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t514;
    *(uint8_t*)0xc776ea9533c5c34f = t514;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t515;
    *(uint8_t*)0xc776ea9533c5c34f = t515;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t516;
    *(uint8_t*)0xc776ea9533c5c34f = t516;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t517;
    *(uint8_t*)0xc776ea9533c5c34f = t517;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t518;
    *(uint8_t*)0xc776ea9533c5c34f = t518;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t519;
    *(uint8_t*)0xc776ea9533c5c34f = t519;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t520;
    *(uint8_t*)0xc776ea9533c5c34f = t520;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t521;
    *(uint8_t*)0xc776ea9533c5c34f = t521;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t522;
    *(uint8_t*)0xc776ea9533c5c34f = t522;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t523;
    *(uint8_t*)0xc776ea9533c5c34f = t523;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t524;
    *(uint8_t*)0xc776ea9533c5c34f = t524;
```
