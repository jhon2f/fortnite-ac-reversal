# Devirtualized pseudocode — chain driver_1403c28b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c28b1` |
| seed | `0x2da740fef930d1ae` |
| insns_emulated | `4000` |
| expected_insns | `1187` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcd75` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1094 |
| raw mem_writes | 6951 |
| stmts after lifting | 8045 |
| constant-only writes before fold | 6970 |
| constant-only writes after fold  | 6970 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 6305 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x120089
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcd77
```

## CSE common sub-expressions

```
    t1 = (v2843 - v2805)
    t2 = zext<?>(v2909)
    t3 = zext<?>(v2912)
    t4 = (v2920 >> 0x18)
    t5 = concat(0x0, ((v2949 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v2957)
    t7 = (v2966 << 0x18)
    t8 = (v2913 | v2968)
    t9 = (v2982 >> 0x30)
   t10 = concat(0x0, ((v3003 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3020)
   t12 = zext<?>(v3028)
   t13 = (v3029 << 0x30)
   t14 = (v3044 & v2975)
   t15 = (v3046 | v3037)
   t16 = (v3231 - v3053)
   t17 = (v3629 - v4183)
   t18 = (v4198 + v4190)
   t19 = (v4811 + v4815)
   t20 = (v5951 ^ v5947)
   t21 = (v5953 * v5947)
   t22 = (v5964 >> 0x3c)
   t23 = (v5973 >> 0x20)
   t24 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
   t25 = (v5982 ^ v5960)
   t26 = (v6026 * v5947)
   t27 = (v6039 ^ v6037)
   t28 = (v6041 * v6037)
   t29 = (v6052 >> 0x3c)
   t30 = (v6061 >> 0x20)
   t31 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
   t32 = (v6070 ^ v6048)
   t33 = (v6077 * v6037)
   t34 = (v6084 ^ v6033)
   t35 = (v6097 ^ v6095)
   t36 = (v6099 * v6095)
   t37 = (v6110 >> 0x3c)
   t38 = (v6119 >> 0x20)
   t39 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
   t40 = (v6135 ^ v6088)
   t41 = (v6128 ^ v6106)
   t42 = (v6144 * v6095)
   t43 = (v6151 ^ v6033)
   t44 = (v6162 ^ v6155)
   t45 = (v6164 | v6137)
   t46 = (v6180 ^ v6178)
   t47 = (v6182 * v6178)
   t48 = (v6193 >> 0x3c)
   t49 = (v6202 >> 0x20)
   t50 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t51 = (v6211 ^ v6189)
   t52 = (v6218 * v6178)
   t53 = (v6225 ^ v6033)
   t54 = (v6236 ^ v6229)
   t55 = (v6238 | v6171)
   t56 = concat(0x0, ((v6299 == 1) ? 0x1 : 0x0))
   t57 = (v6307 ^ v6305)
   t58 = (v6309 * v6305)
   t59 = (v6320 >> 0x3c)
   t60 = (v6329 >> 0x20)
   t61 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
   t62 = zext<?>(v6362)
   t63 = (v6338 ^ v6316)
   t64 = (v6381 * v6305)
   t65 = (v6388 ^ v6033)
   t66 = (v6418 - v6410)
   t67 = (v6428 + v6420)
   t68 = (v6430 * v6363)
   t69 = (v6438 + v6410)
   t70 = (v6452 ^ v6450)
   t71 = (v6454 * v6450)
   t72 = (v6465 >> 0x3c)
   t73 = (v6474 >> 0x20)
   t74 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
   t75 = (v6492 ^ v6490)
   t76 = (v6494 * v6490)
   t77 = (v6505 >> 0x3c)
   t78 = (v6514 >> 0x20)
   t79 = (v6516 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
   t80 = (v6483 ^ v6461)
   t81 = (v6530 * v6450)
   t82 = (v6523 ^ v6501)
   t83 = (v6541 * v6490)
   t84 = (v6548 ^ v6537)
   t85 = (v6559 ^ v6552)
   t86 = (v6581 ^ v6568)
   t87 = (v6583 * v6568)
   t88 = (v6594 >> 0x3c)
   t89 = (v6603 >> 0x20)
   t90 = (v6605 >> (zext<64>(extract<7:0>(v6596)) & 0x3f))
   t91 = (v6612 ^ v6590)
   t92 = (v6619 * v6568)
   t93 = (v6626 ^ v6537)
   t94 = (v6637 ^ v6630)
   t95 = (v6648 ^ v6646)
   t96 = (v6650 * v6646)
   t97 = (v6661 >> 0x3c)
   t98 = (v6670 >> 0x20)
   t99 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t100 = (v6639 | v6561)
  t101 = (v6679 ^ v6657)
  t102 = (v6706 * v6646)
  t103 = (v6713 ^ v6537)
  t104 = (v6737 - v6442)
  t105 = (v6764 ^ v6717)
  t106 = concat(0x0, ((v6778 == 1) ? 0x1 : 0x0))
  t107 = (v6773 | v6693)
  t108 = concat(0x0, ((v6798 == 0) ? 0x1 : 0x0))
  t109 = (v6889 - v6442)
  t110 = (v6896 - v6760)
  t111 = (v6912 + v6904)
  t112 = (v6926 + v6442)
  t113 = (v6936 - v6928)
  t114 = (v7338 - v6442)
  t115 = (v7345 - v6760)
  t116 = (v7353 - v7220)
  t117 = (v7377 + v7369)
  t118 = (v6442 + v3486)
  t119 = (v7387 + v6760)
  t120 = (v7403 + v7220)
  t121 = (v7419 + v7411)
  t122 = (v7480 >> 0x16)
  t123 = (v7482 - v7489)
  t124 = (v7505 - v7489)
  t125 = (v7540 + v7515)
  t126 = (v7558 & v7554)
  t127 = (v7560 + v7560)
  t128 = (v7556 + v7554)
  t129 = (v7575 - v7567)
  t130 = (v7577 & v7587)
  t131 = (v7556 >> 0x24)
  t132 = zext<?>(v7605)
  t133 = zext<?>(v7615)
  t134 = (v7579 & v7587)
  t135 = concat(0x0, (((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7664)
  t137 = zext<?>(v7673)
  t138 = zext<?>(v7684)
  t139 = zext<?>(v7726)
  t140 = zext<?>(v7731)
  t141 = zext<?>(v7740)
  t142 = zext<?>(v7749)
  t143 = (v7750 << 0x24)
  t144 = (v7758 | v7623)
  t145 = (v7772 - v7774)
  t146 = (v7792 - v7774)
  t147 = (v7818 + v7802)
  t148 = concat(0x0, ((v7883 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7889)
  t150 = (v7920 | v7890)
  t151 = (v7862 * v7927)
  t152 = (v7936 + v7944)
  t153 = (v7976 - v7969)
  t154 = (v7986 + v7978)
  t155 = (v7988 * v7927)
  t156 = (v7998 + v8006)
  t157 = (v8031 >> 0x24)
  t158 = zext<?>(v8042)
  t159 = zext<?>(v8045)
  t160 = zext<?>(v8053)
  t161 = zext<?>(v8062)
  t162 = (v8063 << 0x24)
  t163 = (v8029 & v8078)
  t164 = (v8080 - v8087)
  t165 = (v8089 + v8071)
  t166 = (v8140 & 0xffffffffffffff00)
  t167 = (v8142 - v8087)
  t168 = (v8149 + v8157)
  t169 = (v8183 + v8087)
  t170 = (v8315 & v8317)
  t171 = (v7674 << 0x24)
  t172 = (v8319 | v8326)
  t173 = (v8340 - v8333)
  t174 = (v8342 * v7927)
  t175 = (v8350 + v8333)
  t176 = (v8373 - v8107)
  t177 = (v8383 + v8375)
  t178 = (v8385 * v7927)
  t179 = (v8395 + v8403)
  t180 = (v8426 * v7927)
  t181 = (v8428 + v4310)
  t182 = (v8451 - v7765)
  t183 = (v8453 * v7927)
  t184 = (v8461 + v7765)
  t185 = (v8486 - v8484)
  t186 = (v8116 - v8484)
  t187 = (v8524 + v8516)
  t188 = (v8534 + v8508)
  t189 = (v8579 + v6392)
  t190 = (v8581 + v8621)
  t191 = (v8629 * v8637)
  t192 = (v8621 - v8639)
  t193 = (v8653 + v8651)
  t194 = (v8681 + v8639)
  t195 = (v8697 + v8689)
  t196 = (v8699 + v8707)
  t197 = (v8756 | v8232)
  t198 = (v8775 * v8758)
  t199 = (v8765 - v8783)
  t200 = (v8795 + v8787)
  t201 = (v8817 + v8809)
  t202 = (v8809 - v8827)
  t203 = (v8839 + v8831)
  t204 = (v8861 + v8783)
  t205 = (v8877 + v8827)
  t206 = (v8901 + v8893)
  t207 = (v8903 + v7444)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2855)
  t293 = extract<55:48>(v2855)
  t294 = extract<47:40>(v2855)
  t295 = extract<39:32>(v2855)
  t296 = extract<31:24>(v2855)
  t297 = extract<23:16>(v2855)
  t298 = extract<15:8>(v2855)
  t299 = extract<31:0>((0x8 + v2805))
  t300 = (v2909 & 0xffffff)
  t301 = extract<63:56>(v2805)
  t302 = extract<55:48>(v2805)
  t303 = extract<47:40>(v2805)
  t304 = extract<39:32>(v2805)
  t305 = extract<31:24>(v2805)
  t306 = extract<23:16>(v2805)
  t307 = extract<15:8>(v2805)
  t308 = (v2912 - 0x8)
  t309 = (extract<31:0>(v2933) + extract<31:0>(v2955))
  t310 = (v2957 & 0xffffff)
  t311 = (extract<31:0>(v3018) & extract<31:0>(v2955))
  t312 = (v3020 + extract<31:0>(v2984))
  t313 = extract<63:56>(v3499)
  t314 = extract<55:48>(v3499)
  t315 = extract<47:40>(v3499)
  t316 = extract<39:32>(v3499)
  t317 = extract<31:24>(v3499)
  t318 = extract<23:16>(v3499)
  t319 = extract<15:8>(v3499)
  t320 = extract<63:56>(v3512)
  t321 = extract<55:48>(v3512)
  t322 = extract<47:40>(v3512)
  t323 = extract<39:32>(v3512)
  t324 = extract<31:24>(v3512)
  t325 = extract<23:16>(v3512)
  t326 = extract<15:8>(v3512)
  t327 = extract<63:56>(v3538)
  t328 = extract<55:48>(v3538)
  t329 = extract<47:40>(v3538)
  t330 = extract<39:32>(v3538)
  t331 = extract<31:24>(v3538)
  t332 = extract<23:16>(v3538)
  t333 = extract<15:8>(v3538)
  t334 = extract<63:56>(v3564)
  t335 = extract<55:48>(v3564)
  t336 = extract<47:40>(v3564)
  t337 = extract<39:32>(v3564)
  t338 = extract<31:24>(v3564)
  t339 = extract<23:16>(v3564)
  t340 = extract<15:8>(v3564)
  t341 = extract<63:56>(v3590)
  t342 = extract<55:48>(v3590)
  t343 = extract<47:40>(v3590)
  t344 = extract<39:32>(v3590)
  t345 = extract<31:24>(v3590)
  t346 = extract<23:16>(v3590)
  t347 = extract<15:8>(v3590)
  t348 = extract<63:56>(v3603)
  t349 = extract<55:48>(v3603)
  t350 = extract<47:40>(v3603)
  t351 = extract<39:32>(v3603)
  t352 = extract<31:24>(v3603)
  t353 = extract<23:16>(v3603)
  t354 = extract<15:8>(v3603)
  t355 = extract<63:56>(v3616)
  t356 = extract<55:48>(v3616)
  t357 = extract<47:40>(v3616)
  t358 = extract<39:32>(v3616)
  t359 = extract<31:24>(v3616)
  t360 = extract<23:16>(v3616)
  t361 = extract<15:8>(v3616)
  t362 = extract<63:56>(v3631)
  t363 = extract<55:48>(v3631)
  t364 = extract<47:40>(v3631)
  t365 = extract<39:32>(v3631)
  t366 = extract<31:24>(v3631)
  t367 = extract<23:16>(v3631)
  t368 = extract<15:8>(v3631)
  t369 = extract<63:56>(v3644)
  t370 = extract<55:48>(v3644)
  t371 = extract<47:40>(v3644)
  t372 = extract<39:32>(v3644)
  t373 = extract<31:24>(v3644)
  t374 = extract<23:16>(v3644)
  t375 = extract<15:8>(v3644)
  t376 = extract<63:56>(v3946)
  t377 = extract<55:48>(v3946)
  t378 = extract<47:40>(v3946)
  t379 = extract<39:32>(v3946)
  t380 = extract<31:24>(v3946)
  t381 = extract<23:16>(v3946)
  t382 = extract<15:8>(v3946)
  t383 = extract<63:56>(v4200)
  t384 = extract<55:48>(v4200)
  t385 = extract<47:40>(v4200)
  t386 = extract<39:32>(v4200)
  t387 = extract<31:24>(v4200)
  t388 = extract<23:16>(v4200)
  t389 = extract<15:8>(v4200)
  t390 = extract<63:56>(v4817)
  t391 = extract<55:48>(v4817)
  t392 = extract<47:40>(v4817)
  t393 = extract<39:32>(v4817)
  t394 = extract<31:24>(v4817)
  t395 = extract<23:16>(v4817)
  t396 = extract<15:8>(v4817)
  t397 = extract<63:56>(v5924)
  t398 = extract<55:48>(v5924)
  t399 = extract<47:40>(v5924)
  t400 = extract<39:32>(v5924)
  t401 = extract<31:24>(v5924)
  t402 = extract<23:16>(v5924)
  t403 = extract<15:8>(v5924)
  t404 = extract<63:56>(v5993)
  t405 = extract<55:48>(v5993)
  t406 = extract<47:40>(v5993)
  t407 = extract<39:32>(v5993)
  t408 = extract<31:24>(v5993)
  t409 = extract<23:16>(v5993)
  t410 = extract<15:8>(v5993)
  t411 = (extract<31:0>(v6303) & 0x1)
  t412 = extract<63:56>(v6363)
  t413 = extract<55:48>(v6363)
  t414 = extract<47:40>(v6363)
  t415 = extract<39:32>(v6363)
  t416 = extract<31:24>(v6362)
  t417 = extract<23:16>(v6362)
  t418 = extract<15:8>(v6362)
  t419 = extract<63:56>(v6392)
  t420 = extract<55:48>(v6392)
  t421 = extract<47:40>(v6392)
  t422 = extract<39:32>(v6392)
  t423 = extract<31:24>(v6392)
  t424 = extract<23:16>(v6392)
  t425 = extract<15:8>(v6392)
  t426 = extract<63:56>(v5941)
  t427 = extract<55:48>(v5941)
  t428 = extract<47:40>(v5941)
  t429 = extract<39:32>(v5941)
  t430 = extract<31:24>(v5941)
  t431 = extract<23:16>(v5941)
  t432 = extract<15:8>(v5941)
  t433 = extract<63:56>(v6686)
  t434 = extract<55:48>(v6686)
  t435 = extract<47:40>(v6686)
  t436 = extract<39:32>(v6686)
  t437 = extract<31:24>(v6686)
  t438 = extract<23:16>(v6686)
  t439 = extract<15:8>(v6686)
  t440 = extract<63:56>(v7248)
  t441 = extract<55:48>(v7248)
  t442 = extract<47:40>(v7248)
  t443 = extract<39:32>(v7248)
  t444 = extract<31:24>(v7248)
  t445 = extract<23:16>(v7248)
  t446 = extract<15:8>(v7248)
  t447 = extract<63:56>(v7265)
  t448 = extract<55:48>(v7265)
  t449 = extract<47:40>(v7265)
  t450 = extract<39:32>(v7265)
  t451 = extract<31:24>(v7265)
  t452 = extract<23:16>(v7265)
  t453 = extract<15:8>(v7265)
  t454 = extract<63:56>(v7444)
  t455 = extract<55:48>(v7444)
  t456 = extract<47:40>(v7444)
  t457 = extract<39:32>(v7444)
  t458 = extract<31:24>(v7444)
  t459 = extract<23:16>(v7444)
  t460 = extract<15:8>(v7444)
  t461 = (extract<31:0>(v7603) << 0xb)
  t462 = (v7605 & extract<31:0>(v7596))
  t463 = (v7623 - v7589)
  t464 = (v7605 + extract<31:0>(v7596))
  t465 = (v7664 - v7615)
  t466 = (v7673 & 0x4c40804)
  t467 = (v7589 - v7554)
  t468 = extract<63:56>(v7702)
  t469 = extract<55:48>(v7702)
  t470 = extract<47:40>(v7702)
  t471 = extract<39:32>(v7702)
  t472 = extract<31:24>(v7702)
  t473 = extract<23:16>(v7702)
  t474 = extract<15:8>(v7702)
  t475 = extract<63:56>(v7552)
  t476 = extract<55:48>(v7552)
  t477 = extract<47:40>(v7552)
  t478 = extract<39:32>(v7552)
  t479 = extract<31:24>(v7552)
  t480 = extract<23:16>(v7552)
  t481 = extract<15:8>(v7552)
  t482 = extract<31:0>((v7645 + (v7685 * 0x2)))
  t483 = (v7673 + zext<?>(v7694))
  t484 = (v7731 - v7726)
  t485 = (v7740 + 0x4c40804)
  t486 = extract<63:56>(v7822)
  t487 = extract<55:48>(v7822)
  t488 = extract<47:40>(v7822)
  t489 = extract<39:32>(v7822)
  t490 = extract<31:24>(v7822)
  t491 = extract<23:16>(v7822)
  t492 = extract<15:8>(v7822)
  t493 = (extract<31:0>(v7887) & extract<31:0>(v7885))
  t494 = extract<63:56>(v7948)
  t495 = extract<55:48>(v7948)
  t496 = extract<47:40>(v7948)
  t497 = extract<39:32>(v7948)
  t498 = extract<31:24>(v7948)
  t499 = extract<23:16>(v7948)
  t500 = extract<15:8>(v7948)
  t501 = extract<63:56>(v8010)
  t502 = extract<55:48>(v8010)
  t503 = extract<47:40>(v8010)
  t504 = extract<39:32>(v8010)
  t505 = extract<31:24>(v8010)
  t506 = extract<23:16>(v8010)
  t507 = extract<15:8>(v8010)
  t508 = extract<31:0>(v8033)
  t509 = (v8042 | 0xfff)
  t510 = (extract<31:0>(v8033) - v8045)
  t511 = (v8053 + 0xfff)
  t512 = extract<63:56>(v8191)
  t513 = extract<55:48>(v8191)
  t514 = extract<47:40>(v8191)
  t515 = extract<39:32>(v8191)
  t516 = extract<31:24>(v8191)
  t517 = extract<23:16>(v8191)
  t518 = extract<15:8>(v8191)
  t519 = extract<63:56>(v8354)
  t520 = extract<55:48>(v8354)
  t521 = extract<47:40>(v8354)
  t522 = extract<39:32>(v8354)
  t523 = extract<31:24>(v8354)
  t524 = extract<23:16>(v8354)
  t525 = extract<15:8>(v8354)
  t526 = extract<63:56>(v8407)
  t527 = extract<55:48>(v8407)
  t528 = extract<47:40>(v8407)
  t529 = extract<39:32>(v8407)
  t530 = extract<31:24>(v8407)
  t531 = extract<23:16>(v8407)
  t532 = extract<15:8>(v8407)
  t533 = extract<63:56>(v8432)
  t534 = extract<55:48>(v8432)
  t535 = extract<47:40>(v8432)
  t536 = extract<39:32>(v8432)
  t537 = extract<31:24>(v8432)
  t538 = extract<23:16>(v8432)
  t539 = extract<15:8>(v8432)
  t540 = extract<63:56>(v8465)
  t541 = extract<55:48>(v8465)
  t542 = extract<47:40>(v8465)
  t543 = extract<39:32>(v8465)
  t544 = extract<31:24>(v8465)
  t545 = extract<23:16>(v8465)
  t546 = extract<15:8>(v8465)
  t547 = extract<63:56>(v8538)
  t548 = extract<55:48>(v8538)
  t549 = extract<47:40>(v8538)
  t550 = extract<39:32>(v8538)
  t551 = extract<31:24>(v8538)
  t552 = extract<23:16>(v8538)
  t553 = extract<15:8>(v8538)
  t554 = extract<63:56>(v8711)
  t555 = extract<55:48>(v8711)
  t556 = extract<47:40>(v8711)
  t557 = extract<39:32>(v8711)
  t558 = extract<31:24>(v8711)
  t559 = extract<23:16>(v8711)
  t560 = extract<15:8>(v8711)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142719cbd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14153b5f2: mov rbp, rsp
    rbp = v2783;

    // 0x14153b5fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14153b601: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14153b610: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x14153b631: mov rdi, rax
    rdi = v2841;

    // 0x14153b634: mov r13, rax
    r13 = v2841;

    // 0x14153b637: sub rdi, rdx
    rdi = t1;

    // 0x14153b63a: imul rdi, rcx
    rdi = v2847;

    // 0x14153b642: mov rax, rcx
    rax = v2839;

    // 0x14153b64b: mov rbx, rsi
    rbx = v2820;

    // 0x14153b65d: lea ecx, [rdx + 8]
    rcx = t2;

    // 0x14153b660: and ecx, 0xffffff
    rcx = t3;

    // 0x14153b666: mov rsi, rdx
    rsi = v2805;

    // 0x14153b66d: shr rsi, 0x18
    rsi = t4;

    // 0x14153b676: setb dil
    rdi = t5;

    // 0x14153b67a: add esi, edi
    rsi = t6;

    // 0x14153b67c: mov r8, rsi
    r8 = v2958;

    // 0x14153b67f: shl r8, 0x18
    r8 = t7;

    // 0x14153b683: or rcx, r8
    rcx = t8;

    // 0x14153b686: mov r8, rdx
    r8 = v2805;

    // 0x14153b689: shr r8, 0x30
    r8 = t9;

    // 0x14153b696: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x14153b6a5: sete r9b
    r9 = t10;

    // 0x14153b6a9: and r9d, edi
    r9 = t11;

    // 0x14153b6ac: add r9d, r8d
    r9 = t12;

    // 0x14153b6af: shl r9, 0x30
    r9 = t13;

    // 0x14153b6bd: and r8, rcx
    r8 = t14;

    // 0x14153b6c0: or r8, r9
    r8 = t15;

    // 0x14153b6ca: mov rcx, r10
    rcx = v2807;

    // 0x14153b6de: mov rdx, rbx
    rdx = v2885;

    // 0x14153b6fc: mov r11, rcx
    r11 = v3113;

    // 0x14153b6ff: mov r14, rcx
    r14 = v3113;

    // 0x14153b709: mov rcx, r11
    rcx = v3128;

    // 0x14153b710: mov rbx, r11
    rbx = v3128;

    // 0x14153b738: mov r9, r14
    r9 = v3119;

    // 0x14153b73b: mov r15, r14
    r15 = v3119;

    // 0x14153b745: mov rcx, r9
    rcx = v3191;

    // 0x14153b74c: mov r11, r9
    r11 = v3191;

    // 0x14153b75d: mov rsi, r13
    rsi = v2845;

    // 0x14153b760: sub rsi, r8
    rsi = t16;

    // 0x14153b763: imul rsi, rax
    rsi = v3233;

    // 0x14153b77b: mov rdx, r11
    rdx = v3227;

    // 0x14153b7aa: mov r14, r15
    r14 = v3182;

    // 0x14153b7ad: mov rax, r15
    rax = v3182;

    // 0x14153b7be: mov rcx, r14
    rcx = v3334;

    // 0x14153b7c5: mov r15, r14
    r15 = v3334;

    // 0x14153b80a: mov rbx, r12
    rbx = v2673;

    // 0x14153b80d: mov r12, rax
    r12 = v3314;

    // 0x14153b817: mov rcx, r12
    rcx = v3444;

    // 0x14153b81e: mov r15, r12
    r15 = v3444;

    // 0x14153b828: mov rcx, rbx
    rcx = v3433;

    // 0x14153b832: mov rbx, qword ptr [rbx]
    rbx = v2710;

    // 0x14153b83c: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x14153b847: mov rbx, qword ptr [rcx + 0x30]
    rbx = v2050;

    // 0x14153b85d: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x14153b86b: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x14153b876: mov rbx, qword ptr [rcx + 0xe8]
    rbx = v2051;

    // 0x14153b884: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x14153b892: mov rbx, qword ptr [rcx + 0xf8]
    rbx = v2053;

    // 0x14153b8a0: mov rbx, qword ptr [rcx + 0x100]
    rbx = v2055;

    // 0x14153b8ae: mov rbx, qword ptr [rcx + 0x120]
    rbx = v2057;

    // 0x14153b8bc: mov rbx, qword ptr [rcx + 0x150]
    rbx = v2403;

    // 0x14153b8c3: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x14153b8d1: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x14153b8df: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x14153b8e3: mov rcx, qword ptr [rbp - 8]
    rcx = v2855;

    // 0x14153b93d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2885;

    // 0x14153b960: mov r12, rdx
    r12 = v3805;

    // 0x14153b979: mov r11, rdx
    r11 = v3833;

    // 0x14153b98a: mov r9, r8
    r9 = v3848;

    // 0x14153b997: mov rax, r9
    rax = v3854;

    // 0x14153b99a: sub rax, rdi
    rax = v3862;

    // 0x14153b99d: lea rdx, [rdi + rsi]
    rdx = v3852;

    // 0x14153b9a1: or r11, rcx
    r11 = v3775;

    // 0x14153b9a4: imul rax, r11
    rax = v3864;

    // 0x14153b9b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3064;

    // 0x14153b9d0: mov rax, r9
    rax = v3854;

    // 0x14153b9d3: sub rax, rdx
    rax = v3922;

    // 0x14153b9d6: add rdx, rsi
    rdx = v3852;

    // 0x14153b9d9: mov rdi, rsi
    rdi = v3852;

    // 0x14153b9dc: imul rax, r11
    rax = v3924;

    // 0x14153b9e0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3538;

    // 0x14153ba4a: mov rsi, rdi
    rsi = v3940;

    // 0x14153ba4d: mov rdi, r8
    rdi = v3848;

    // 0x14153ba57: mov r8, rcx
    r8 = v3898;

    // 0x14153ba5e: add rax, rsi
    rax = v4058;

    // 0x14153ba61: mov rcx, rsi
    rcx = v4058;

    // 0x14153ba6c: imul rax, r12
    rax = v4074;

    // 0x14153ba70: mov rdx, rax
    rdx = v4106;

    // 0x14153ba84: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2807;

    // 0x14153ba8b: mov r13, rsi
    r13 = v4132;

    // 0x14153bab5: sub rbx, rax
    rbx = t17;

    // 0x14153bac2: add rdx, rbx
    rdx = t18;

    // 0x14153baed: add r8, rcx
    r8 = v4082;

    // 0x14153baf0: imul r8, r12
    r8 = v4250;

    // 0x14153bb4c: mov rax, qword ptr [rbp - 0x50]
    rax = v3551;

    // 0x14153bb94: mov r12, qword ptr [rbp - 0x18]
    r12 = v3978;

    // 0x14153bb9c: mov rsi, r9
    rsi = v3854;

    // 0x14153bb9f: sub rsi, r12
    rsi = v4436;

    // 0x14153bba2: mov rdx, rcx
    rdx = v4366;

    // 0x14153bba5: add r12, rcx
    r12 = v4366;

    // 0x14153bbb0: mov rcx, r9
    rcx = v3854;

    // 0x14153bbb3: sub rcx, r15
    rcx = v4471;

    // 0x14153bbb6: add r15, rdx
    r15 = v4446;

    // 0x14153bbc4: mov r12, r9
    r12 = v3854;

    // 0x14153bbc7: sub r12, rbx
    r12 = v4504;

    // 0x14153bbca: add rbx, rdx
    rbx = v4446;

    // 0x14153bbd8: add rdx, rax
    rdx = v4446;

    // 0x14153bbe2: sub r9, rax
    r9 = v3854;

    // 0x14153bbe5: imul rsi, r11
    rsi = v4438;

    // 0x14153bbed: imul rcx, r11
    rcx = v4473;

    // 0x14153bbf8: imul r12, r11
    r12 = v4506;

    // 0x14153bc03: imul r9, r11
    r9 = v4556;

    // 0x14153bc30: add rdx, qword ptr [rbp - 0x20]
    rdx = v4058;

    // 0x14153bc41: mov r9, r10
    r9 = v3765;

    // 0x14153bc59: imul rdx, qword ptr [rbp - 0x40]
    rdx = v4655;

    // 0x14153bc78: mov rdx, rcx
    rdx = v4753;

    // 0x14153bc80: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3577;

    // 0x14153bc87: mov r13, r10
    r13 = v4765;

    // 0x14153bc94: mov r15, qword ptr [rbp - 8]
    r15 = v3775;

    // 0x14153bc98: mov rax, qword ptr [rbp - 0x30]
    rax = v4162;

    // 0x14153bc9c: imul rax, r15
    rax = v4792;

    // 0x14153bca4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4200;

    // 0x14153bcab: imul rax, r15
    rax = v4809;

    // 0x14153bcaf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4310;

    // 0x14153bcb6: add rax, r8
    rax = t19;

    // 0x14153bcc0: mov rax, qword ptr [rbp - 0x10]
    rax = v4289;

    // 0x14153bcc4: imul rax, r15
    rax = v4836;

    // 0x14153bccc: imul rdi, r15
    rdi = v4356;

    // 0x14153bcd7: imul rdx, r15
    rdx = v4761;

    // 0x14153bcf3: mov rax, qword ptr [rbp - 0x50]
    rax = v3551;

    // 0x14153bd05: mov r12, r14
    r12 = v4932;

    // 0x14153bd17: add r12, rax
    r12 = v4945;

    // 0x14153bd21: mov r11, rsi
    r11 = v4968;

    // 0x14153bd28: add r11, r12
    r11 = v4960;

    // 0x14153bd67: mov rcx, rdi
    rcx = v4998;

    // 0x14153bdca: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3577;

    // 0x14153bdd1: mov rdx, r13
    rdx = v5234;

    // 0x14153bdf6: mov rax, rdi
    rax = v4998;

    // 0x14153be5b: mov rdx, rcx
    rdx = v5470;

    // 0x14153be62: mov rax, qword ptr [rbp - 0x28]
    rax = v4913;

    // 0x14153be66: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4893;

    // 0x14153be8e: imul rcx, qword ptr [rbp - 8]
    rcx = v5530;

    // 0x14153bea7: mov rsi, r13
    rsi = v5234;

    // 0x14153beaa: xor rsi, rdx
    rsi = v5561;

    // 0x14153beb1: mov rcx, rsi
    rcx = v5572;

    // 0x14153beb8: mov rax, rsi
    rax = v5572;

    // 0x14153becf: mov rdi, r13
    rdi = v5234;

    // 0x14153bed2: mov r15, r13
    r15 = v5234;

    // 0x14153bed5: xor rdi, rsi
    rdi = v5608;

    // 0x14153bedc: mov rcx, rdi
    rcx = v5621;

    // 0x14153bee3: mov r8, rdi
    r8 = v5621;

    // 0x14153beea: shr r8, cl
    r8 = v5636;

    // 0x14153bef8: mov r9, r8
    r9 = v5661;

    // 0x14153bf05: mov rsi, r13
    rsi = v5234;

    // 0x14153bf08: xor rsi, rdx
    rsi = v5667;

    // 0x14153bf0f: mov rcx, rsi
    rcx = v5678;

    // 0x14153bf16: mov rdi, rsi
    rdi = v5678;

    // 0x14153bf1d: shr rdi, cl
    rdi = v5693;

    // 0x14153bf41: mov rdi, r13
    rdi = v5234;

    // 0x14153bf44: xor rdi, rdx
    rdi = v5734;

    // 0x14153bf4b: mov rcx, rdi
    rcx = v5745;

    // 0x14153bf52: mov r8, rdi
    r8 = v5745;

    // 0x14153bf99: mov rdi, r13
    rdi = v5234;

    // 0x14153bf9c: xor rdi, rsi
    rdi = v5845;

    // 0x14153bfa3: mov rcx, rdi
    rcx = v5856;

    // 0x14153bfaa: mov r8, rdi
    r8 = v5856;

    // 0x14153bfcd: mov rax, qword ptr [rbp - 0x18]
    rax = v4448;

    // 0x14153bfd1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4564;

    // 0x14153bfd5: mov rax, qword ptr [rsi + rax]
    rax = v3946;

    // 0x14153bfdd: mov rax, qword ptr [rbp - 0xf8]
    rax = v4481;

    // 0x14153bfe4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4579;

    // 0x14153bfeb: mov r14, qword ptr [rsi + rax]
    r14 = v3946;

    // 0x14153bff2: mov r8, rcx
    r8 = v5943;

    // 0x14153bfff: mov r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x14153c003: mov rdi, r9
    rdi = v5949;

    // 0x14153c006: xor rdi, rsi
    rdi = t20;

    // 0x14153c009: imul rdi, rsi
    rdi = t21;

    // 0x14153c00d: mov rcx, rdi
    rcx = v5960;

    // 0x14153c010: shr rcx, 0x3c
    rcx = t22;

    // 0x14153c014: mov rax, rdi
    rax = v5960;

    // 0x14153c017: shr rax, 0x20
    rax = t23;

    // 0x14153c01b: shr rax, cl
    rax = t24;

    // 0x14153c022: mov r11, qword ptr [rbp - 0x30]
    r11 = v4794;

    // 0x14153c026: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4817;

    // 0x14153c034: mov r11, r8
    r11 = v6006;

    // 0x14153c03b: xor rax, rdi
    rax = t25;

    // 0x14153c03e: imul rax, rsi
    rax = t26;

    // 0x14153c04c: mov rdi, r9
    rdi = v5949;

    // 0x14153c04f: xor rdi, rsi
    rdi = t27;

    // 0x14153c052: imul rdi, rsi
    rdi = t28;

    // 0x14153c056: mov rcx, rdi
    rcx = v6048;

    // 0x14153c059: shr rcx, 0x3c
    rcx = t29;

    // 0x14153c05d: mov rdx, rdi
    rdx = v6048;

    // 0x14153c060: shr rdx, 0x20
    rdx = t30;

    // 0x14153c064: shr rdx, cl
    rdx = t31;

    // 0x14153c067: xor rdx, rdi
    rdx = t32;

    // 0x14153c06a: imul rdx, rsi
    rdx = t33;

    // 0x14153c06e: xor rdx, rax
    rdx = t34;

    // 0x14153c07b: mov rdi, r9
    rdi = v5949;

    // 0x14153c07e: xor rdi, rsi
    rdi = t35;

    // 0x14153c081: imul rdi, rsi
    rdi = t36;

    // 0x14153c085: mov rcx, rdi
    rcx = v6106;

    // 0x14153c088: shr rcx, 0x3c
    rcx = t37;

    // 0x14153c08c: mov r8, rdi
    r8 = v6106;

    // 0x14153c08f: shr r8, 0x20
    r8 = t38;

    // 0x14153c093: shr r8, cl
    r8 = t39;

    // 0x14153c0a0: xor rcx, rdx
    rcx = t40;

    // 0x14153c0a3: xor r8, rdi
    r8 = t41;

    // 0x14153c0a6: imul r8, rsi
    r8 = t42;

    // 0x14153c0aa: xor r8, rax
    r8 = t43;

    // 0x14153c0b7: xor rsi, r8
    rsi = t44;

    // 0x14153c0ba: or rsi, rcx
    rsi = t45;

    // 0x14153c0c7: mov rdi, r9
    rdi = v5949;

    // 0x14153c0ca: xor rdi, rdx
    rdi = t46;

    // 0x14153c0cd: imul rdi, rdx
    rdi = t47;

    // 0x14153c0d1: mov rcx, rdi
    rcx = v6189;

    // 0x14153c0d4: shr rcx, 0x3c
    rcx = t48;

    // 0x14153c0d8: mov r8, rdi
    r8 = v6189;

    // 0x14153c0db: shr r8, 0x20
    r8 = t49;

    // 0x14153c0df: shr r8, cl
    r8 = t50;

    // 0x14153c0e2: xor r8, rdi
    r8 = t51;

    // 0x14153c0e5: imul r8, rdx
    r8 = t52;

    // 0x14153c0e9: xor r8, rax
    r8 = t53;

    // 0x14153c0f6: xor rcx, r8
    rcx = t54;

    // 0x14153c0fd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2885;

    // 0x14153c107: mov r8, qword ptr [rbp - 0x70]
    r8 = v2839;

    // 0x14153c11c: sub rdx, r10
    rdx = v6273;

    // 0x14153c11f: imul rdx, rdi
    rdx = v6275;

    // 0x14153c125: or rcx, rsi
    rcx = t55;

    // 0x14153c128: sete dil
    rdi = t56;

    // 0x14153c12c: mov rbx, rdi
    rbx = v6301;

    // 0x14153c139: mov rdi, r9
    rdi = v5949;

    // 0x14153c13c: xor rdi, rsi
    rdi = t57;

    // 0x14153c13f: imul rdi, rsi
    rdi = t58;

    // 0x14153c143: mov rcx, rdi
    rcx = v6316;

    // 0x14153c146: shr rcx, 0x3c
    rcx = t59;

    // 0x14153c14a: mov r9, rdi
    r9 = v6316;

    // 0x14153c14d: shr r9, 0x20
    r9 = t60;

    // 0x14153c151: shr r9, cl
    r9 = t61;

    // 0x14153c154: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4838;

    // 0x14153c158: mov r11, qword ptr [rbp - 0x60]
    r11 = v4701;

    // 0x14153c15c: mov r13, qword ptr [rbp - 0x58]
    r13 = v4857;

    // 0x14153c164: and ebx, r8d
    rbx = t62;

    // 0x14153c16b: xor r9, rdi
    r9 = t63;

    // 0x14153c16e: imul r9, rsi
    r9 = t64;

    // 0x14153c172: xor r9, rax
    r9 = t65;

    // 0x14153c179: add rdx, r10
    rdx = v6283;

    // 0x14153c17c: mov rcx, r9
    rcx = v6392;

    // 0x14153c17f: sub rcx, rdx
    rcx = t66;

    // 0x14153c18c: add r11, rcx
    r11 = t67;

    // 0x14153c18f: imul r11, rbx
    r11 = t68;

    // 0x14153c193: add r11, rdx
    r11 = t69;

    // 0x14153c1a0: mov rdi, r14
    rdi = v5941;

    // 0x14153c1a3: xor rdi, rsi
    rdi = t70;

    // 0x14153c1a6: imul rdi, rsi
    rdi = t71;

    // 0x14153c1aa: mov rcx, rdi
    rcx = v6461;

    // 0x14153c1ad: shr rcx, 0x3c
    rcx = t72;

    // 0x14153c1b1: mov rdx, rdi
    rdx = v6461;

    // 0x14153c1b4: shr rdx, 0x20
    rdx = t73;

    // 0x14153c1b8: shr rdx, cl
    rdx = t74;

    // 0x14153c1c5: mov r9, r14
    r9 = v5941;

    // 0x14153c1c8: xor r9, r8
    r9 = t75;

    // 0x14153c1cb: imul r9, r8
    r9 = t76;

    // 0x14153c1cf: mov rcx, r9
    rcx = v6501;

    // 0x14153c1d2: shr rcx, 0x3c
    rcx = t77;

    // 0x14153c1d6: mov r10, r9
    r10 = v6501;

    // 0x14153c1d9: shr r10, 0x20
    r10 = t78;

    // 0x14153c1dd: shr r10, cl
    r10 = t79;

    // 0x14153c1e0: xor rdx, rdi
    rdx = t80;

    // 0x14153c1e3: imul rdx, rsi
    rdx = t81;

    // 0x14153c1e7: xor r10, r9
    r10 = t82;

    // 0x14153c1ea: imul r10, r8
    r10 = t83;

    // 0x14153c1ee: xor r10, rdx
    r10 = t84;

    // 0x14153c1fb: xor rsi, r10
    rsi = t85;

    // 0x14153c20c: mov r8, r14
    r8 = v5941;

    // 0x14153c20f: xor r8, rdi
    r8 = t86;

    // 0x14153c212: imul r8, rdi
    r8 = t87;

    // 0x14153c216: mov rcx, r8
    rcx = v6590;

    // 0x14153c219: shr rcx, 0x3c
    rcx = t88;

    // 0x14153c21d: mov r10, r8
    r10 = v6590;

    // 0x14153c220: shr r10, 0x20
    r10 = t89;

    // 0x14153c224: shr r10, cl
    r10 = t90;

    // 0x14153c227: xor r10, r8
    r10 = t91;

    // 0x14153c22a: imul r10, rdi
    r10 = t92;

    // 0x14153c22e: xor r10, rdx
    r10 = t93;

    // 0x14153c23b: xor rax, r10
    rax = t94;

    // 0x14153c248: mov r8, r14
    r8 = v5941;

    // 0x14153c24b: xor r8, rdi
    r8 = t95;

    // 0x14153c24e: imul r8, rdi
    r8 = t96;

    // 0x14153c252: mov rcx, r8
    rcx = v6657;

    // 0x14153c255: shr rcx, 0x3c
    rcx = t97;

    // 0x14153c259: mov rbx, r8
    rbx = v6657;

    // 0x14153c25c: shr rbx, 0x20
    rbx = t98;

    // 0x14153c260: shr rbx, cl
    rbx = t99;

    // 0x14153c263: or rax, rsi
    rax = t100;

    // 0x14153c266: mov rsi, rax
    rsi = v6686;

    // 0x14153c26d: xor rbx, r8
    rbx = t101;

    // 0x14153c270: imul rbx, rdi
    rbx = t102;

    // 0x14153c274: xor rbx, rdx
    rbx = t103;

    // 0x14153c277: mov rax, qword ptr [rbp - 0x40]
    rax = v3807;

    // 0x14153c280: mov r8, r12
    r8 = v6249;

    // 0x14153c28d: sub r10, r11
    r10 = t104;

    // 0x14153c297: imul r10, rcx
    r10 = v6739;

    // 0x14153c2a7: xor rcx, rbx
    rcx = t105;

    // 0x14153c2aa: sete dl
    rdx = t106;

    // 0x14153c2b1: or rcx, rsi
    rcx = t107;

    // 0x14153c2b9: setne cl
    rcx = t108;

    // 0x14153c2c7: mov rdi, rcx
    rdi = v6818;

    // 0x14153c2db: mov rax, qword ptr [rbp - 0x98]
    rax = v3182;

    // 0x14153c2e9: mov rcx, rax
    rcx = v6849;

    // 0x14153c2f0: mov rsi, rax
    rsi = v6849;

    // 0x14153c308: sub rsi, r11
    rsi = t109;

    // 0x14153c30b: sub rsi, r10
    rsi = t110;

    // 0x14153c318: add rdx, rsi
    rdx = t111;

    // 0x14153c31f: lea rcx, [r10 + rdx]
    rcx = v6760;

    // 0x14153c323: add rcx, r11
    rcx = t112;

    // 0x14153c330: sub rsi, rcx
    rsi = t113;

    // 0x14153c33d: mov r9, r15
    r9 = v5612;

    // 0x14153c340: mov rbx, r15
    rbx = v5612;

    // 0x14153c343: xor rbx, rdi
    rbx = v6946;

    // 0x14153c34a: mov rcx, rbx
    rcx = v6959;

    // 0x14153c351: mov r12, rbx
    r12 = v6959;

    // 0x14153c368: mov r13, r9
    r13 = v6948;

    // 0x14153c36b: xor r13, r15
    r13 = v6995;

    // 0x14153c372: mov rcx, r13
    rcx = v7006;

    // 0x14153c379: mov rbx, r13
    rbx = v7006;

    // 0x14153c39b: mov r15, r9
    r15 = v6948;

    // 0x14153c39e: xor r15, rdi
    r15 = v7057;

    // 0x14153c3a5: mov rcx, r15
    rcx = v7068;

    // 0x14153c3ac: mov r13, r15
    r13 = v7068;

    // 0x14153c3e7: mov r15, r9
    r15 = v6948;

    // 0x14153c3ea: xor r15, rbx
    r15 = v7140;

    // 0x14153c3f1: mov rcx, r15
    rcx = v7151;

    // 0x14153c3f8: mov r13, r15
    r13 = v7151;

    // 0x14153c419: mov r15, qword ptr [rbp - 8]
    r15 = v3775;

    // 0x14153c426: imul rsi, rax
    rsi = v6938;

    // 0x14153c42a: mov r13, rax
    r13 = v7218;

    // 0x14153c437: mov rax, qword ptr [rbp - 0x120]
    rax = v4514;

    // 0x14153c43e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4594;

    // 0x14153c445: mov rdi, qword ptr [rcx + rax]
    rdi = v3946;

    // 0x14153c44d: mov rax, qword ptr [rbp - 0x118]
    rax = v4537;

    // 0x14153c454: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4609;

    // 0x14153c45b: mov rax, qword ptr [rcx + rax]
    rax = v3946;

    // 0x14153c47d: xor r9, rbx
    r9 = v7289;

    // 0x14153c484: mov rcx, r9
    rcx = v7298;

    // 0x14153c48b: mov r15, r9
    r15 = v7298;

    // 0x14153c49f: sub r15, r11
    r15 = t114;

    // 0x14153c4a2: sub r15, r10
    r15 = t115;

    // 0x14153c4a5: sub r15, rsi
    r15 = t116;

    // 0x14153c4a8: sub r15, rdx
    r15 = v7361;

    // 0x14153c4b5: add rax, r15
    rax = t117;

    // 0x14153c4b8: add r11, qword ptr [rbp - 0xd0]
    r11 = t118;

    // 0x14153c4bf: add r11, r10
    r11 = t119;

    // 0x14153c4c2: add r11, rdx
    r11 = v7395;

    // 0x14153c4c5: add r11, rsi
    r11 = t120;

    // 0x14153c4d2: add rcx, r11
    rcx = t121;

    // 0x14153c4dd: add rcx, rax
    rcx = v7421;

    // 0x14153c4ed: mov rax, rdi
    rax = v7248;

    // 0x14153c4f0: shr rax, cl
    rax = t122;

    // 0x14153c4f3: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3499;

    // 0x14153c4fa: sub rax, rcx
    rax = t123;

    // 0x14153c4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6818;

    // 0x14153c508: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3603;

    // 0x14153c50f: sub rdx, rcx
    rdx = t124;

    // 0x14153c512: add rcx, rax
    rcx = v7489;

    // 0x14153c515: sub rdx, rax
    rdx = v7507;

    // 0x14153c518: mov r8, r14
    r8 = v7282;

    // 0x14153c51b: or r8, r13
    r8 = v7224;

    // 0x14153c51e: imul rdx, r8
    rdx = v7523;

    // 0x14153c522: add rdx, rcx
    rdx = t125;

    // 0x14153c525: mov rax, rdx
    rax = v7544;

    // 0x14153c532: mov r11, qword ptr [rbp - 0x18]
    r11 = v5941;

    // 0x14153c536: mov rcx, r11
    rcx = v7556;

    // 0x14153c539: and rcx, rsi
    rcx = t126;

    // 0x14153c53c: add rcx, rcx
    rcx = t127;

    // 0x14153c53f: lea rdx, [r11 + rsi]
    rdx = t128;

    // 0x14153c543: mov r10, rdx
    r10 = v7575;

    // 0x14153c546: sub rdx, rcx
    rdx = t129;

    // 0x14153c553: and r10, rcx
    r10 = t130;

    // 0x14153c556: shr r11, 0x24
    r11 = t131;

    // 0x14153c55a: mov r13, qword ptr [rbp - 0x68]
    r13 = v5924;

    // 0x14153c55e: shl r13d, 0xb
    r13 = t132;

    // 0x14153c562: mov ebx, r13d
    rbx = t132;

    // 0x14153c565: and ebx, r11d
    rbx = t133;

    // 0x14153c568: and rdx, rcx
    rdx = t134;

    // 0x14153c571: seta r15b
    r15 = t135;

    // 0x14153c575: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4724;

    // 0x14153c57c: mov r12, qword ptr [rbp - 0x128]
    r12 = v4876;

    // 0x14153c583: mov r14, qword ptr [rbp - 0x100]
    r14 = v5542;

    // 0x14153c58e: add r13d, r11d
    r13 = t136;

    // 0x14153c591: sub r13d, ebx
    r13 = t137;

    // 0x14153c594: mov r11d, r13d
    r11 = t137;

    // 0x14153c597: and r11d, 0x4c40804
    r11 = t138;

    // 0x14153c5a1: mov r12, qword ptr [rbp - 0x148]
    r12 = v3433;

    // 0x14153c5a8: mov rcx, qword ptr [rbp - 8]
    rcx = v7444;

    // 0x14153c5b5: lea esi, [r15 + r11*2]
    rsi = t139;

    // 0x14153c5b9: mov r10d, r13d
    r10 = t137;

    // 0x14153c5bc: adc r10d, 0
    r10 = t140;

    // 0x14153c5c0: sub r10d, esi
    r10 = t141;

    // 0x14153c5c3: add r10d, 0x4c40804
    r10 = t142;

    // 0x14153c5ca: shl r10, 0x24
    r10 = t143;

    // 0x14153c5ce: or r10, rdx
    r10 = t144;

    // 0x14153c5d1: mov rdx, r10
    rdx = v7765;

    // 0x14153c5d4: mov r11, qword ptr [rbp - 0x158]
    r11 = v3512;

    // 0x14153c5db: sub rdx, r11
    rdx = t145;

    // 0x14153c5e2: mov r14, rdi
    r14 = v7499;

    // 0x14153c5e5: mov rax, qword ptr [rbp - 0x160]
    rax = v3525;

    // 0x14153c5ec: mov rsi, rax
    rsi = v7790;

    // 0x14153c5ef: sub rsi, r11
    rsi = t146;

    // 0x14153c5f2: add r11, rdx
    r11 = v7774;

    // 0x14153c5f5: sub rsi, rdx
    rsi = v7794;

    // 0x14153c5f8: imul rsi, r8
    rsi = v7810;

    // 0x14153c5fc: add rsi, r11
    rsi = t147;

    // 0x14153c60e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2885;

    // 0x14153c62f: sete bl
    rbx = t148;

    // 0x14153c632: mov rax, qword ptr [rbp - 0x60]
    rax = v6780;

    // 0x14153c636: and eax, ebx
    rax = t149;

    // 0x14153c638: mov r15, qword ptr [rbp - 0x168]
    r15 = v3719;

    // 0x14153c63f: or r15, qword ptr [rbp - 0x150]
    r15 = v7897;

    // 0x14153c64d: or r15, qword ptr [rbp - 0x188]
    r15 = v7906;

    // 0x14153c657: or r15, rax
    r15 = t150;

    // 0x14153c667: imul rsi, r15
    rsi = t151;

    // 0x14153c66b: add r9, rsi
    r9 = t152;

    // 0x14153c680: mov rax, qword ptr [rbp - 0xc8]
    rax = v3538;

    // 0x14153c687: sub rax, rdx
    rax = t153;

    // 0x14153c694: add rsi, rax
    rsi = t154;

    // 0x14153c6a4: imul rsi, r15
    rsi = t155;

    // 0x14153c6a8: add r9, rsi
    r9 = t156;

    // 0x14153c6b3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7248;

    // 0x14153c6b7: mov rdx, rdi
    rdx = v8029;

    // 0x14153c6ba: shr rdx, 0x24
    rdx = t157;

    // 0x14153c6c3: mov ebx, edx
    rbx = t158;

    // 0x14153c6c5: or ebx, esi
    rbx = t159;

    // 0x14153c6c7: sub edx, ebx
    rdx = t160;

    // 0x14153c6c9: add edx, esi
    rdx = t161;

    // 0x14153c6cb: shl rdx, 0x24
    rdx = t162;

    // 0x14153c6d9: and rdi, rax
    rdi = t163;

    // 0x14153c6dc: mov rax, qword ptr [rbp - 0x180]
    rax = v3564;

    // 0x14153c6e3: sub rdi, rax
    rdi = t164;

    // 0x14153c6e6: add rdi, rdx
    rdi = t165;

    // 0x14153c70b: mov r9, rax
    r9 = v8087;

    // 0x14153c70e: and r9, 0xffffffffffffff00
    r9 = t166;

    // 0x14153c715: sub r9, rax
    r9 = t167;

    // 0x14153c71c: add r9, r11
    r9 = t168;

    // 0x14153c723: sub r9, rdi
    r9 = v8159;

    // 0x14153c726: imul r9, r8
    r9 = v8171;

    // 0x14153c72a: add r9, rdi
    r9 = v8179;

    // 0x14153c72d: add r9, rax
    r9 = t169;

    // 0x14153c738: mov rax, qword ptr [rbp - 0x178]
    rax = v4035;

    // 0x14153c746: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3005;

    // 0x14153c74d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3577;

    // 0x14153c754: sub r9, rdi
    r9 = v8220;

    // 0x14153c757: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6747;

    // 0x14153c75b: imul r9, rbx
    r9 = v8224;

    // 0x14153c75f: sub rax, rdi
    rax = v8212;

    // 0x14153c762: add rdi, r9
    rdi = v8234;

    // 0x14153c76c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5470;

    // 0x14153c773: add rdi, rax
    rdi = v8246;

    // 0x14153c776: sub rcx, rax
    rcx = v8268;

    // 0x14153c779: imul rcx, r8
    rcx = v8284;

    // 0x14153c788: mov rax, qword ptr [rbp - 0x18]
    rax = v5941;

    // 0x14153c796: and rax, rcx
    rax = t170;

    // 0x14153c799: shl r13, 0x24
    r13 = t171;

    // 0x14153c79d: or rax, r13
    rax = t172;

    // 0x14153c7a0: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3590;

    // 0x14153c7a7: sub rcx, rax
    rcx = t173;

    // 0x14153c7aa: imul rcx, r15
    rcx = t174;

    // 0x14153c7ae: add rcx, rax
    rcx = t175;

    // 0x14153c7b9: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3616;

    // 0x14153c7c0: sub rdi, rdx
    rdi = t176;

    // 0x14153c7cd: add rcx, rdi
    rcx = t177;

    // 0x14153c7dd: imul rcx, r15
    rcx = t178;

    // 0x14153c7e1: add rdi, rcx
    rdi = t179;

    // 0x14153c7ec: mov rax, qword ptr [rbp - 0xb8]
    rax = v4200;

    // 0x14153c7f3: imul rax, r15
    rax = t180;

    // 0x14153c7f7: add rax, qword ptr [rbp - 0xb0]
    rax = t181;

    // 0x14153c806: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3631;

    // 0x14153c80d: sub rcx, r10
    rcx = t182;

    // 0x14153c810: imul rcx, r15
    rcx = t183;

    // 0x14153c814: add rcx, r10
    rcx = t184;

    // 0x14153c81f: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3644;

    // 0x14153c826: mov rax, qword ptr [rbp - 0x90]
    rax = v7265;

    // 0x14153c82d: sub rax, rcx
    rax = t185;

    // 0x14153c834: sub rsi, rcx
    rsi = t186;

    // 0x14153c837: add rcx, rax
    rcx = v8484;

    // 0x14153c83a: sub rsi, rax
    rsi = v8500;

    // 0x14153c847: add rdx, rsi
    rdx = t187;

    // 0x14153c84a: imul rdx, r8
    rdx = v8526;

    // 0x14153c84e: add rdx, rcx
    rdx = t188;

    // 0x14153c859: mov r10, qword ptr [rbp - 0x50]
    r10 = v3551;

    // 0x14153c85d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5801;

    // 0x14153c87b: add rcx, qword ptr [rbp - 0x48]
    rcx = t189;

    // 0x14153c87f: mov r8, qword ptr [rbp - 0x30]
    r8 = v6006;

    // 0x14153c887: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4913;

    // 0x14153c88b: sub rsi, rax
    rsi = v8595;

    // 0x14153c89b: mov r9, qword ptr [rbp - 0x38]
    r9 = v6255;

    // 0x14153c89f: imul rdx, r9
    rdx = v8607;

    // 0x14153c8a6: add rcx, rsi
    rcx = t190;

    // 0x14153c8a9: mov r11, qword ptr [rbp - 0x10]
    r11 = v6363;

    // 0x14153c8ad: imul rcx, r11
    rcx = t191;

    // 0x14153c8b1: sub rsi, rcx
    rsi = t192;

    // 0x14153c8b4: mov rdi, rsi
    rdi = v8643;

    // 0x14153c8c1: add rsi, rdi
    rsi = t193;

    // 0x14153c8c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3486;

    // 0x14153c8ce: add rdi, rax
    rdi = v8665;

    // 0x14153c8d4: add rdi, rcx
    rdi = t194;

    // 0x14153c8e1: add rax, rdi
    rax = t195;

    // 0x14153c8e4: imul rsi, rbx
    rsi = v8655;

    // 0x14153c8e8: add rax, rsi
    rax = t196;

    // 0x14153c919: add rcx, rdx
    rcx = v8742;

    // 0x14153c91c: imul rcx, r9
    rcx = v8744;

    // 0x14153c920: mov rdi, r11
    rdi = v8637;

    // 0x14153c923: or rdi, rbx
    rdi = t197;

    // 0x14153c936: imul rsi, rdi
    rsi = t198;

    // 0x14153c93a: sub rdx, rsi
    rdx = t199;

    // 0x14153c947: add rdi, rdx
    rdi = t200;

    // 0x14153c94e: sub rdx, rdi
    rdx = v8787;

    // 0x14153c95b: add r8, rdx
    r8 = t201;

    // 0x14153c95e: imul r8, qword ptr [rbp - 0x98]
    r8 = v8819;

    // 0x14153c966: sub rdx, r8
    rdx = t202;

    // 0x14153c973: add r9, rdx
    r9 = t203;

    // 0x14153c97b: add rax, r10
    rax = v8557;

    // 0x14153c981: add rax, rsi
    rax = t204;

    // 0x14153c984: add rax, rdi
    rax = v8869;

    // 0x14153c987: add rax, r8
    rax = t205;

    // 0x14153c98a: add rax, r9
    rax = v8885;

    // 0x14153c997: add rcx, rax
    rcx = t206;

    // 0x14153c99a: add rcx, qword ptr [rbp - 8]
    rcx = t207;

    // 0x14153c9a5: pop rbp
    rbp = v2057;

    // 0x14048ba7e: mov rsp, r12
    rsp = v7700;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7552;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7822;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7948;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8010;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8191;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8296;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8354;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8407;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8432;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8465;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8538;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048ba8e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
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
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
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
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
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
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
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

    // 0x1403c28c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142719cce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142719cdc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142719cf1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xd4;
    *(uint8_t*)0x7fff001fefe6 = 0xf3;
    *(uint8_t*)0x7fff001fefe5 = 0x98;
    *(uint8_t*)0x7fff001fefe4 = 0x8c;
    *(uint8_t*)0x7fff001fefe3 = 0x3b;
    *(uint8_t*)0x7fff001fefe2 = 0x2c;
    *(uint8_t*)0x7fff001fefe1 = 0x1a;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14153b5f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14153b609: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x14153b624: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x86a7496866b9cfd0;

    // 0x14153b63e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t292;
    *(uint8_t*)0x7fff001fee2e = t293;
    *(uint8_t*)0x7fff001fee2d = t294;
    *(uint8_t*)0x7fff001fee2c = t295;
    *(uint8_t*)0x7fff001fee2b = t296;
    *(uint8_t*)0x7fff001fee2a = t297;
    *(uint8_t*)0x7fff001fee29 = t298;
    *(uint64_t*)0x7fff001fee28 = v2855;

    // 0x14153b645: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2839;

    // 0x14153b65a: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x80c06ef;

    // 0x14153b65d: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t299;

    // 0x14153b660: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t300;

    // 0x14153b669: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14153b673: cmp ecx, 8
    *(bytes<0>*)<sym> = t308;

    // 0x14153b67a: add esi, edi
    *(bytes<0>*)<sym> = t309;

    // 0x14153b690: test esi, 0xffffff
    *(bytes<0>*)<sym> = t310;

    // 0x14153b69e: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x12;
    *(uint8_t*)0x7fff001fec86 = 0x33;
    *(uint8_t*)0x7fff001fec85 = 0x58;
    *(uint8_t*)0x7fff001fec84 = 0xe3;
    *(uint8_t*)0x7fff001fec83 = 0xee;
    *(uint8_t*)0x7fff001fec82 = 0x3c;
    *(uint8_t*)0x7fff001fec81 = 0x83;
    *(uint64_t*)0x7fff001fec80 = v3005;

    // 0x14153b6a9: and r9d, edi
    *(bytes<0>*)<sym> = t311;

    // 0x14153b6ac: add r9d, r8d
    *(bytes<0>*)<sym> = t312;

    // 0x14153b6d0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x14153b6e1: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xd4;
    *(uint8_t*)0x7fff001fed8e = 0xf3;
    *(uint8_t*)0x7fff001fed8d = 0x98;
    *(uint8_t*)0x7fff001fed8c = 0x8c;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0x2c;
    *(uint8_t*)0x7fff001fed89 = 0x1a;
    *(uint64_t*)0x7fff001fed88 = v2885;

    // 0x14153b78e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbdb0afaf6da6df9e;

    // 0x14153b795: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3295;

    // 0x14153b7b0: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3182;

    // 0x14153b7d9: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3269;

    // 0x14153b7ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd7d93d2d8d6bfa6b;

    // 0x14153b7f5: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3416;

    // 0x14153b82b: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v3433;

    // 0x14153b835: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x27;
    *(uint8_t*)0x7fff001fed66 = 0x66;
    *(uint8_t*)0x7fff001fed65 = 0x24;
    *(uint8_t*)0x7fff001fed64 = 0x3c;
    *(uint8_t*)0x7fff001fed63 = 0x45;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v3486;

    // 0x14153b840: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t313;
    *(uint8_t*)0x7fff001fecf6 = t314;
    *(uint8_t*)0x7fff001fecf5 = t315;
    *(uint8_t*)0x7fff001fecf4 = t316;
    *(uint8_t*)0x7fff001fecf3 = t317;
    *(uint8_t*)0x7fff001fecf2 = t318;
    *(uint8_t*)0x7fff001fecf1 = t319;
    *(uint64_t*)0x7fff001fecf0 = v3499;

    // 0x14153b84b: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t320;
    *(uint8_t*)0x7fff001fecde = t321;
    *(uint8_t*)0x7fff001fecdd = t322;
    *(uint8_t*)0x7fff001fecdc = t323;
    *(uint8_t*)0x7fff001fecdb = t324;
    *(uint8_t*)0x7fff001fecda = t325;
    *(uint8_t*)0x7fff001fecd9 = t326;
    *(uint64_t*)0x7fff001fecd8 = v3512;

    // 0x14153b856: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3525;

    // 0x14153b864: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t327;
    *(uint8_t*)0x7fff001fed6e = t328;
    *(uint8_t*)0x7fff001fed6d = t329;
    *(uint8_t*)0x7fff001fed6c = t330;
    *(uint8_t*)0x7fff001fed6b = t331;
    *(uint8_t*)0x7fff001fed6a = t332;
    *(uint8_t*)0x7fff001fed69 = t333;
    *(uint64_t*)0x7fff001fed68 = v3538;

    // 0x14153b872: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3551;

    // 0x14153b87d: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t334;
    *(uint8_t*)0x7fff001fecb6 = t335;
    *(uint8_t*)0x7fff001fecb5 = t336;
    *(uint8_t*)0x7fff001fecb4 = t337;
    *(uint8_t*)0x7fff001fecb3 = t338;
    *(uint8_t*)0x7fff001fecb2 = t339;
    *(uint8_t*)0x7fff001fecb1 = t340;
    *(uint64_t*)0x7fff001fecb0 = v3564;

    // 0x14153b88b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3577;

    // 0x14153b899: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = t341;
    *(uint8_t*)0x7fff001feca6 = t342;
    *(uint8_t*)0x7fff001feca5 = t343;
    *(uint8_t*)0x7fff001feca4 = t344;
    *(uint8_t*)0x7fff001feca3 = t345;
    *(uint8_t*)0x7fff001feca2 = t346;
    *(uint8_t*)0x7fff001feca1 = t347;
    *(uint64_t*)0x7fff001feca0 = v3590;

    // 0x14153b8a7: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t348;
    *(uint8_t*)0x7fff001fecfe = t349;
    *(uint8_t*)0x7fff001fecfd = t350;
    *(uint8_t*)0x7fff001fecfc = t351;
    *(uint8_t*)0x7fff001fecfb = t352;
    *(uint8_t*)0x7fff001fecfa = t353;
    *(uint8_t*)0x7fff001fecf9 = t354;
    *(uint64_t*)0x7fff001fecf8 = v3603;

    // 0x14153b8b5: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t355;
    *(uint8_t*)0x7fff001fec9e = t356;
    *(uint8_t*)0x7fff001fec9d = t357;
    *(uint8_t*)0x7fff001fec9c = t358;
    *(uint8_t*)0x7fff001fec9b = t359;
    *(uint8_t*)0x7fff001fec9a = t360;
    *(uint8_t*)0x7fff001fec99 = t361;
    *(uint64_t*)0x7fff001fec98 = v3616;

    // 0x14153b8ca: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t362;
    *(uint8_t*)0x7fff001fec96 = t363;
    *(uint8_t*)0x7fff001fec95 = t364;
    *(uint8_t*)0x7fff001fec94 = t365;
    *(uint8_t*)0x7fff001fec93 = t366;
    *(uint8_t*)0x7fff001fec92 = t367;
    *(uint8_t*)0x7fff001fec91 = t368;
    *(uint64_t*)0x7fff001fec90 = v3631;

    // 0x14153b8d8: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t369;
    *(uint8_t*)0x7fff001fec8e = t370;
    *(uint8_t*)0x7fff001fec8d = t371;
    *(uint8_t*)0x7fff001fec8c = t372;
    *(uint8_t*)0x7fff001fec8b = t373;
    *(uint8_t*)0x7fff001fec8a = t374;
    *(uint8_t*)0x7fff001fec89 = t375;
    *(uint64_t*)0x7fff001fec88 = v3644;

    // 0x14153b8f2: mov dword ptr [rbp - 0x88], r10d
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14153b90f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x332eef82e888ca40;

    // 0x14153b915: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3719;

    // 0x14153b924: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14153b944: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4ecd6a7250d76232;

    // 0x14153b94a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3775;

    // 0x14153b95a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x56d639130833871a;

    // 0x14153b963: mov dword ptr [rsi + r8], r9d
    *(uint32_t*)0x7fff001fed50 = 0x1803e710;

    // 0x14153b973: cmp r10, rax
    *(bytes<0>*)<sym> = 0x56d6391308338719;

    // 0x14153b97c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3833;

    // 0x14153b9e7: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fed57 = t376;
    *(uint8_t*)0x7fff001fed56 = t377;
    *(uint8_t*)0x7fff001fed55 = t378;
    *(uint8_t*)0x7fff001fed54 = t379;
    *(uint8_t*)0x7fff001fed53 = t380;
    *(uint8_t*)0x7fff001fed52 = t381;
    *(uint8_t*)0x7fff001fed51 = t382;
    *(uint64_t*)0x7fff001fed50 = v3946;

    // 0x14153ba08: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3978;

    // 0x14153ba43: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xb1;
    *(uint8_t*)0x7fff001fecbe = 0x3;
    *(uint8_t*)0x7fff001fecbd = 0x34;
    *(uint8_t*)0x7fff001fecbc = 0x2b;
    *(uint8_t*)0x7fff001fecbb = 0xfe;
    *(uint8_t*)0x7fff001fecba = 0x44;
    *(uint8_t*)0x7fff001fecb9 = 0xf;
    *(uint64_t*)0x7fff001fecb8 = v4035;

    // 0x14153ba64: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4058;

    // 0x14153ba68: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3807;

    // 0x14153ba73: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4106;

    // 0x14153baa4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4162;

    // 0x14153bac5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t383;
    *(uint8_t*)0x7fff001fed7e = t384;
    *(uint8_t*)0x7fff001fed7d = t385;
    *(uint8_t*)0x7fff001fed7c = t386;
    *(uint8_t*)0x7fff001fed7b = t387;
    *(uint8_t*)0x7fff001fed7a = t388;
    *(uint8_t*)0x7fff001fed79 = t389;
    *(uint64_t*)0x7fff001fed78 = v4200;

    // 0x14153bb14: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4289;

    // 0x14153bb25: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xd5;
    *(uint8_t*)0x7fff001fed86 = 0x2c;
    *(uint8_t*)0x7fff001fed85 = 0x3d;
    *(uint8_t*)0x7fff001fed84 = 0x1b;
    *(uint8_t*)0x7fff001fed83 = 0xf8;
    *(uint8_t*)0x7fff001fed82 = 0xc3;
    *(uint8_t*)0x7fff001fed81 = 0xef;
    *(uint64_t*)0x7fff001fed80 = v4310;

    // 0x14153bba8: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4448;

    // 0x14153bbb9: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xed;
    *(uint64_t*)0x7fff001fed38 = v4481;

    // 0x14153bbcd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v4514;

    // 0x14153bbdb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xed;
    *(uint64_t*)0x7fff001fed18 = v4537;

    // 0x14153bbe9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4564;

    // 0x14153bbf1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4579;

    // 0x14153bbfc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v4594;

    // 0x14153bc07: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v4609;

    // 0x14153bc55: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4701;

    // 0x14153bc61: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v4724;

    // 0x14153bca0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4794;

    // 0x14153bcb9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v4817;

    // 0x14153bcc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x14153bcd3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4857;

    // 0x14153bcdb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v4876;

    // 0x14153bcef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4893;

    // 0x14153bcfa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xfe;
    *(uint8_t*)0x7fff001fee0b = 0xbf;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xc2;
    *(uint64_t*)0x7fff001fee08 = v4913;

    // 0x14153bd13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4945;

    // 0x14153bd7b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bd83: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bda9: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdbb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdff: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v4945;

    // 0x14153be07: cmp rdi, r12
    *(bytes<0>*)<sym> = v4998;

    // 0x14153be22: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be31: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be5e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x92;
    *(uint8_t*)0x7fff001fee16 = 0x3a;
    *(uint8_t*)0x7fff001fee15 = 0xce;
    *(uint8_t*)0x7fff001fee14 = 0x79;
    *(uint8_t*)0x7fff001fee13 = 0x2e;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0xb7;
    *(uint64_t*)0x7fff001fee10 = v5470;

    // 0x14153be96: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x92;
    *(uint8_t*)0x7fff001fed36 = 0x3a;
    *(uint8_t*)0x7fff001fed35 = 0xce;
    *(uint8_t*)0x7fff001fed34 = 0x79;
    *(uint8_t*)0x7fff001fed33 = 0x2e;
    *(uint8_t*)0x7fff001fed32 = 0xcd;
    *(uint8_t*)0x7fff001fed31 = 0xb7;
    *(uint64_t*)0x7fff001fed30 = v5542;

    // 0x14153bf76: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xd1;
    *(uint8_t*)0x7fff001fedbe = 0x32;
    *(uint8_t*)0x7fff001fedbd = 0x6d;
    *(uint8_t*)0x7fff001fedbc = 0xab;
    *(uint8_t*)0x7fff001fedbb = 0x6e;
    *(uint8_t*)0x7fff001fedba = 0x52;
    *(uint8_t*)0x7fff001fedb9 = 0xde;
    *(uint64_t*)0x7fff001fedb8 = v5801;

    // 0x14153bfca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1aa741c5cab05cd4;

    // 0x14153bfd9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v5924;

    // 0x14153c02d: mov qword ptr [r11 + rcx], rbx
    *(uint8_t*)0x7fff001ff02f = t404;
    *(uint8_t*)0x7fff001ff02e = t405;
    *(uint8_t*)0x7fff001ff02d = t406;
    *(uint8_t*)0x7fff001ff02c = t407;
    *(uint8_t*)0x7fff001ff02b = t408;
    *(uint8_t*)0x7fff001ff02a = t409;
    *(uint8_t*)0x7fff001ff029 = t410;
    *(uint64_t*)0x7fff001ff028 = v5993;

    // 0x14153c037: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6006;

    // 0x14153c10e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6255;

    // 0x14153c160: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v6349;

    // 0x14153c164: and ebx, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x14153c167: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
    *(uint64_t*)0x7fff001fee20 = v6363;

    // 0x14153c175: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t419;
    *(uint8_t*)0x7fff001fedee = t420;
    *(uint8_t*)0x7fff001feded = t421;
    *(uint8_t*)0x7fff001fedec = t422;
    *(uint8_t*)0x7fff001fedeb = t423;
    *(uint8_t*)0x7fff001fedea = t424;
    *(uint8_t*)0x7fff001fede9 = t425;
    *(uint64_t*)0x7fff001fede8 = v6392;

    // 0x14153c208: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t426;
    *(uint8_t*)0x7fff001fee1e = t427;
    *(uint8_t*)0x7fff001fee1d = t428;
    *(uint8_t*)0x7fff001fee1c = t429;
    *(uint8_t*)0x7fff001fee1b = t430;
    *(uint8_t*)0x7fff001fee1a = t431;
    *(uint8_t*)0x7fff001fee19 = t432;
    *(uint64_t*)0x7fff001fee18 = v5941;

    // 0x14153c269: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v6686;

    // 0x14153c293: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6747;

    // 0x14153c2ad: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6780;

    // 0x14153c2ca: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6818;

    // 0x14153c42d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7218;

    // 0x14153c449: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t440;
    *(uint8_t*)0x7fff001fedb6 = t441;
    *(uint8_t*)0x7fff001fedb5 = t442;
    *(uint8_t*)0x7fff001fedb4 = t443;
    *(uint8_t*)0x7fff001fedb3 = t444;
    *(uint8_t*)0x7fff001fedb2 = t445;
    *(uint8_t*)0x7fff001fedb1 = t446;
    *(uint64_t*)0x7fff001fedb0 = v7248;

    // 0x14153c45f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t447;
    *(uint8_t*)0x7fff001feda6 = t448;
    *(uint8_t*)0x7fff001feda5 = t449;
    *(uint8_t*)0x7fff001feda4 = t450;
    *(uint8_t*)0x7fff001feda3 = t451;
    *(uint8_t*)0x7fff001feda2 = t452;
    *(uint8_t*)0x7fff001feda1 = t453;
    *(uint64_t*)0x7fff001feda0 = v7265;

    // 0x14153c4d5: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7282;

    // 0x14153c4e0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2e = t455;
    *(uint8_t*)0x7fff001fee2d = t456;
    *(uint8_t*)0x7fff001fee2c = t457;
    *(uint8_t*)0x7fff001fee2b = t458;
    *(uint8_t*)0x7fff001fee2a = t459;
    *(uint8_t*)0x7fff001fee29 = t460;
    *(uint64_t*)0x7fff001fee28 = v7444;

    // 0x14153c55e: shl r13d, 0xb
    *(bytes<0>*)<sym> = t461;

    // 0x14153c565: and ebx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x14153c56e: cmp rdx, r10
    *(bytes<0>*)<sym> = t463;

    // 0x14153c58a: mov qword ptr [r12 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v7651;

    // 0x14153c58e: add r13d, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x14153c591: sub r13d, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x14153c597: and r11d, 0x4c40804
    *(bytes<0>*)<sym> = t466;

    // 0x14153c59e: cmp r10, rsi
    *(bytes<0>*)<sym> = t467;

    // 0x14153c5ac: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v7702;

    // 0x14153c5b0: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v7552;

    // 0x14153c5b5: lea esi, [r15 + r11*2]
    *(bytes<0>*)<sym> = t482;

    // 0x14153c5bc: adc r10d, 0
    *(bytes<0>*)<sym> = t483;

    // 0x14153c5c0: sub r10d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x14153c5c3: add r10d, 0x4c40804
    *(bytes<0>*)<sym> = t485;

    // 0x14153c5ff: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t486;
    *(uint8_t*)0x7fff001fee76 = t487;
    *(uint8_t*)0x7fff001fee75 = t488;
    *(uint8_t*)0x7fff001fee74 = t489;
    *(uint8_t*)0x7fff001fee73 = t490;
    *(uint8_t*)0x7fff001fee72 = t491;
    *(uint8_t*)0x7fff001fee71 = t492;
    *(uint64_t*)0x7fff001fee70 = v7822;

    // 0x14153c62a: cmp qword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = v6686;

    // 0x14153c636: and eax, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x14153c66e: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t494;
    *(uint8_t*)0x7fff001fee8e = t495;
    *(uint8_t*)0x7fff001fee8d = t496;
    *(uint8_t*)0x7fff001fee8c = t497;
    *(uint8_t*)0x7fff001fee8b = t498;
    *(uint8_t*)0x7fff001fee8a = t499;
    *(uint8_t*)0x7fff001fee89 = t500;
    *(uint64_t*)0x7fff001fee88 = v7948;

    // 0x14153c6ab: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t501;
    *(uint8_t*)0x7fff001feece = t502;
    *(uint8_t*)0x7fff001feecd = t503;
    *(uint8_t*)0x7fff001feecc = t504;
    *(uint8_t*)0x7fff001feecb = t505;
    *(uint8_t*)0x7fff001feeca = t506;
    *(uint8_t*)0x7fff001feec9 = t507;
    *(uint64_t*)0x7fff001feec8 = v8010;

    // 0x14153c6c3: mov ebx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x14153c6c5: or ebx, esi
    *(bytes<0>*)<sym> = t509;

    // 0x14153c6c7: sub edx, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x14153c6c9: add edx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x14153c730: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v8191;

    // 0x14153c780: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x92;
    *(uint8_t*)0x7fff001fef36 = 0x3a;
    *(uint8_t*)0x7fff001fef35 = 0xce;
    *(uint8_t*)0x7fff001fef34 = 0x79;
    *(uint8_t*)0x7fff001fef33 = 0x2e;
    *(uint8_t*)0x7fff001fef32 = 0xcd;
    *(uint8_t*)0x7fff001fef31 = 0xb7;
    *(uint64_t*)0x7fff001fef30 = v8296;

    // 0x14153c7b1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t519;
    *(uint8_t*)0x7fff001fef3e = t520;
    *(uint8_t*)0x7fff001fef3d = t521;
    *(uint8_t*)0x7fff001fef3c = t522;
    *(uint8_t*)0x7fff001fef3b = t523;
    *(uint8_t*)0x7fff001fef3a = t524;
    *(uint8_t*)0x7fff001fef39 = t525;
    *(uint64_t*)0x7fff001fef38 = v8354;

    // 0x14153c7e4: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v8407;

    // 0x14153c7fe: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v8432;

    // 0x14153c817: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t540;
    *(uint8_t*)0x7fff001fef9e = t541;
    *(uint8_t*)0x7fff001fef9d = t542;
    *(uint8_t*)0x7fff001fef9c = t543;
    *(uint8_t*)0x7fff001fef9b = t544;
    *(uint8_t*)0x7fff001fef9a = t545;
    *(uint8_t*)0x7fff001fef99 = t546;
    *(uint64_t*)0x7fff001fef98 = v8465;

    // 0x14153c851: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v8538;

    // 0x14153c8eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v8711;

    // 0x14048ba81: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14048ba86;

    // 0x14048ba8e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14048ba92;

    // 0x923ace792ecdcd75: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = 0x40;
```
