# Devirtualized pseudocode — chain driver_1404776bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404776bf` |
| seed | `0xdd89b4daf6861855` |
| insns_emulated | `1187` |
| expected_insns | `781` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 971 |
| raw mem_writes | 2177 |
| stmts after lifting | 3148 |
| constant-only writes before fold | 1947 |
| constant-only writes after fold  | 1947 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 1381 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3020 * v2403)
    t2 = (v3090 & v3088)
    t3 = (v3030 + v3075)
    t4 = (v3099 & v3088)
    t5 = (v3030 >> 0x29)
    t6 = zext<?>(v3193)
    t7 = (v3194 << 0x29)
    t8 = (v3202 | v3101)
    t9 = (v3218 ^ v3216)
   t10 = (v3220 * v3216)
   t11 = (v3231 >> 0x3c)
   t12 = (v3240 >> 0x20)
   t13 = (v3242 >> (zext<64>(extract<7:0>(v3233)) & 0x3f))
   t14 = (v3249 ^ v3227)
   t15 = (v3256 * v3216)
   t16 = (v3280 ^ v3267)
   t17 = (v3282 * v3267)
   t18 = (v3293 >> 0x3c)
   t19 = (v3302 >> 0x20)
   t20 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t21 = (v3311 ^ v3289)
   t22 = (v3318 * v3267)
   t23 = (v3263 ^ v3325)
   t24 = (v3336 ^ v3329)
   t25 = (v3347 ^ v3345)
   t26 = (v3349 * v3345)
   t27 = (v3360 >> 0x3c)
   t28 = (v3369 >> 0x20)
   t29 = (v3371 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t30 = (v3378 ^ v3356)
   t31 = (v3385 * v3345)
   t32 = (v3392 ^ v3325)
   t33 = (v3403 ^ v3396)
   t34 = (v3405 | v3338)
   t35 = concat(0x0, ((v3424 == 1) ? 0x1 : 0x0))
   t36 = (v3430 ^ v3428)
   t37 = (v3432 * v3428)
   t38 = (v3443 >> 0x3c)
   t39 = (v3452 >> 0x20)
   t40 = (v3454 >> (zext<64>(extract<7:0>(v3445)) & 0x3f))
   t41 = (v3461 ^ v3439)
   t42 = (v3468 * v3428)
   t43 = (v3475 ^ v3325)
   t44 = concat(0x0, ((v3494 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3500)
   t46 = (v3161 * v3501)
   t47 = (v3533 - v3529)
   t48 = (v3549 + v3529)
   t49 = (v3598 ^ v3596)
   t50 = (v3600 * v3596)
   t51 = (v3611 >> 0x3c)
   t52 = (v3620 >> 0x20)
   t53 = (v3622 >> (zext<64>(extract<7:0>(v3613)) & 0x3f))
   t54 = (v3629 ^ v3607)
   t55 = (v3644 * v3596)
   t56 = (v3657 ^ v3655)
   t57 = (v3659 * v3655)
   t58 = (v3670 >> 0x3c)
   t59 = (v3679 >> 0x20)
   t60 = (v3681 >> (zext<64>(extract<7:0>(v3672)) & 0x3f))
   t61 = (v3688 ^ v3666)
   t62 = (v3695 * v3655)
   t63 = (v3702 ^ v3651)
   t64 = (v3713 + v3706)
   t65 = (v3725 ^ v3723)
   t66 = (v3727 * v3723)
   t67 = (v3738 >> 0x3c)
   t68 = (v3747 >> 0x20)
   t69 = (v3749 >> (zext<64>(extract<7:0>(v3740)) & 0x3f))
   t70 = (v3756 ^ v3734)
   t71 = (v3763 * v3723)
   t72 = (v3770 ^ v3651)
   t73 = (v3783 ^ v3781)
   t74 = (v3785 * v3781)
   t75 = (v3796 >> 0x3c)
   t76 = (v3805 >> 0x20)
   t77 = (v3807 >> (zext<64>(extract<7:0>(v3798)) & 0x3f))
   t78 = (v3821 ^ v3774)
   t79 = (v3814 ^ v3792)
   t80 = (v3830 * v3781)
   t81 = (v3837 ^ v3651)
   t82 = (v3848 ^ v3841)
   t83 = (v3850 | v3823)
   t84 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t85 = (v3028 ^ v3873)
   t86 = (v3875 * v3873)
   t87 = (v3886 >> 0x3c)
   t88 = (v3895 >> 0x20)
   t89 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t90 = (v3904 ^ v3882)
   t91 = (v3924 * v3873)
   t92 = (v3931 ^ v3651)
   t93 = concat(0x0, ((v3957 == 1) ? 0x1 : 0x0))
   t94 = (v3209 ^ v3961)
   t95 = (v3963 * v3961)
   t96 = (v3974 >> 0x3c)
   t97 = (v3983 >> 0x20)
   t98 = (v3985 >> (zext<64>(extract<7:0>(v3976)) & 0x3f))
   t99 = zext<?>(v3999)
  t100 = (v3992 ^ v3970)
  t101 = (v4018 * v3961)
  t102 = (v4025 ^ v3325)
  t103 = (v3715 * v4000)
  t104 = (v4040 - v4036)
  t105 = (v4050 + v4042)
  t106 = (v4052 * v3501)
  t107 = (v4060 + v4036)
  t108 = (v4355 - v4064)
  t109 = (v4461 - v4064)
  t110 = (v4521 + v4471)
  t111 = (v4584 - v4576)
  t112 = (v4951 - v4064)
  t113 = (v4985 + v4977)
  t114 = (v5361 - v4029)
  t115 = (v5396 * v5398)
  t116 = (v5400 + v5404)
  t117 = (v5404 - v5377)
  t118 = (v5425 + v5354)
  t119 = (v5354 - v4064)
  t120 = (v5492 + v5484)
  t121 = (v4064 + v2792)
  t122 = (v5534 + v5526)
  t123 = (v5578 - v5571)
  t124 = (v5580 + v5601)
  t125 = (v5624 * v5398)
  t126 = (v5648 | v5650)
  t127 = (v5652 * v5611)
  t128 = (v5672 - v5659)
  t129 = (v5730 + v5680)
  t130 = (v4454 - v5896)
  t131 = (v5906 + v5898)
  t132 = (v5932 + v5924)
  t133 = (v5948 - v5896)
  t134 = (v5974 + v5966)
  t135 = (v6023 + v6015)
  t136 = (v6044 + v5628)
  t137 = (v6046 * v5650)
  t138 = (v5628 - v6054)
  t139 = (v6077 + v6069)
  t140 = (v6110 + v6102)
  t141 = (v6145 + v6137)
  t142 = (v6167 + v6159)
  t143 = (v6189 + v6181)
  t144 = (v6268 - v5659)
  t145 = (v6402 - v6292)
  t146 = (v6404 + v6412)
  t147 = (v6222 | v3501)
  t148 = (v6414 * v6422)
  t149 = (v6461 - v6454)
  t150 = (v6471 + v6463)
  t151 = (v6473 * v6422)
  t152 = (v6487 + v6481)
  t153 = (v6514 + v2792)
  t154 = (v6550 + v6548)
  t155 = (v6579 + v6054)
  t156 = (v6631 + v6629)
  t157 = (v6633 + v5548)
  t158 = zext<?>(v7457)
  t159 = zext<?>(v7534)
  t160 = zext<?>(v7611)
  t161 = zext<?>(v7764)
  t162 = zext<?>(v7993)
  t163 = zext<?>(v8032)
  t164 = zext<?>(v8109)
  t165 = zext<?>(v8224)
  t166 = zext<?>(v8263)
  t167 = zext<?>(v8302)
  t168 = (v8557 ^ v8450)
  t169 = (v8826 * v8824)
  t170 = (v8832 >> 0x20)
  t171 = (v8841 >> 0x3c)
  t172 = (v8834 >> (zext<64>(extract<7:0>(v8843)) & 0x3f))
  t173 = (v8850 ^ v8828)
  t174 = (v8859 * v8824)
  t175 = (v8866 ^ v8820)
  t176 = (v8891 * v8870)
  t177 = -(v8893)
  t178 = (v8909 * v8870)
  t179 = (v8915 ^ v8820)
  t180 = (v8917 ^ v8911)
  t181 = (v8931 * v8870)
  t182 = (v8937 - v8933)
  t183 = (v9003 * v9001)
  t184 = (v9009 >> 0x20)
  t185 = (v9018 >> 0x3c)
  t186 = (v9011 >> (zext<64>(extract<7:0>(v9020)) & 0x3f))
  t187 = (v9027 ^ v9005)
  t188 = (v9034 * v9001)
  t189 = (v9041 ^ v8999)
  t190 = (v9052 * v9045)
  t191 = (v9058 ^ v9054)
  t192 = (v9067 * v9045)
  t193 = (v9073 ^ v9069)
  t194 = (v9082 * v9045)
  t195 = (v9088 ^ v9084)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v3047)
  t288 = extract<55:48>(v3047)
  t289 = extract<47:40>(v3047)
  t290 = extract<39:32>(v3047)
  t291 = extract<31:24>(v3047)
  t292 = extract<23:16>(v3047)
  t293 = extract<15:8>(v3047)
  t294 = extract<63:56>(v3060)
  t295 = extract<55:48>(v3060)
  t296 = extract<47:40>(v3060)
  t297 = extract<39:32>(v3060)
  t298 = extract<31:24>(v3060)
  t299 = extract<23:16>(v3060)
  t300 = extract<15:8>(v3060)
  t301 = (v3101 - v3092)
  t302 = ((extract<31:0>(v3178) + 0x5d8015) + zext<?>(v3187))
  t303 = (v3479 - v3486)
  t304 = (extract<31:0>(v3498) & extract<31:0>(v3426))
  t305 = extract<63:56>(v3501)
  t306 = extract<55:48>(v3501)
  t307 = extract<47:40>(v3501)
  t308 = extract<39:32>(v3501)
  t309 = extract<31:24>(v3500)
  t310 = extract<23:16>(v3500)
  t311 = extract<15:8>(v3500)
  t312 = (v3935 - v3942)
  t313 = (extract<31:0>(v3959) & extract<31:0>(v3871))
  t314 = extract<63:56>(v4000)
  t315 = extract<55:48>(v4000)
  t316 = extract<47:40>(v4000)
  t317 = extract<39:32>(v4000)
  t318 = extract<31:24>(v3999)
  t319 = extract<23:16>(v3999)
  t320 = extract<15:8>(v3999)
  t321 = extract<63:56>(v5377)
  t322 = extract<55:48>(v5377)
  t323 = extract<47:40>(v5377)
  t324 = extract<39:32>(v5377)
  t325 = extract<31:24>(v5377)
  t326 = extract<23:16>(v5377)
  t327 = extract<15:8>(v5377)
  t328 = extract<63:56>(v5406)
  t329 = extract<55:48>(v5406)
  t330 = extract<47:40>(v5406)
  t331 = extract<39:32>(v5406)
  t332 = extract<31:24>(v5406)
  t333 = extract<23:16>(v5406)
  t334 = extract<15:8>(v5406)
  t335 = extract<63:56>(v5425)
  t336 = extract<55:48>(v5425)
  t337 = extract<47:40>(v5425)
  t338 = extract<39:32>(v5425)
  t339 = extract<31:24>(v5425)
  t340 = extract<23:16>(v5425)
  t341 = extract<15:8>(v5425)
  t342 = extract<63:56>(v5548)
  t343 = extract<55:48>(v5548)
  t344 = extract<47:40>(v5548)
  t345 = extract<39:32>(v5548)
  t346 = extract<31:24>(v5548)
  t347 = extract<23:16>(v5548)
  t348 = extract<15:8>(v5548)
  t349 = extract<63:56>(v5603)
  t350 = extract<55:48>(v5603)
  t351 = extract<47:40>(v5603)
  t352 = extract<39:32>(v5603)
  t353 = extract<31:24>(v5603)
  t354 = extract<23:16>(v5603)
  t355 = extract<15:8>(v5603)
  t356 = extract<63:56>(v5732)
  t357 = extract<55:48>(v5732)
  t358 = extract<47:40>(v5732)
  t359 = extract<39:32>(v5732)
  t360 = extract<31:24>(v5732)
  t361 = extract<23:16>(v5732)
  t362 = extract<15:8>(v5732)
  t363 = extract<63:56>(v6025)
  t364 = extract<55:48>(v6025)
  t365 = extract<47:40>(v6025)
  t366 = extract<39:32>(v6025)
  t367 = extract<31:24>(v6025)
  t368 = extract<23:16>(v6025)
  t369 = extract<15:8>(v6025)
  t370 = extract<63:56>(v6054)
  t371 = extract<55:48>(v6054)
  t372 = extract<47:40>(v6054)
  t373 = extract<39:32>(v6054)
  t374 = extract<31:24>(v6054)
  t375 = extract<23:16>(v6054)
  t376 = extract<15:8>(v6054)
  t377 = extract<63:56>(v6328)
  t378 = extract<55:48>(v6328)
  t379 = extract<47:40>(v6328)
  t380 = extract<39:32>(v6328)
  t381 = extract<31:24>(v6328)
  t382 = extract<23:16>(v6328)
  t383 = extract<15:8>(v6328)
  t384 = extract<63:56>(v6318)
  t385 = extract<55:48>(v6318)
  t386 = extract<47:40>(v6318)
  t387 = extract<39:32>(v6318)
  t388 = extract<31:24>(v6318)
  t389 = extract<23:16>(v6318)
  t390 = extract<15:8>(v6318)
  t391 = extract<63:56>(v6433)
  t392 = extract<55:48>(v6433)
  t393 = extract<47:40>(v6433)
  t394 = extract<39:32>(v6433)
  t395 = extract<31:24>(v6433)
  t396 = extract<23:16>(v6433)
  t397 = extract<15:8>(v6433)
  t398 = extract<63:56>(v6495)
  t399 = extract<55:48>(v6495)
  t400 = extract<47:40>(v6495)
  t401 = extract<39:32>(v6495)
  t402 = extract<31:24>(v6495)
  t403 = extract<23:16>(v6495)
  t404 = extract<15:8>(v6495)
  t405 = extract<63:56>(v6560)
  t406 = extract<55:48>(v6560)
  t407 = extract<47:40>(v6560)
  t408 = extract<39:32>(v6560)
  t409 = extract<31:24>(v6560)
  t410 = extract<23:16>(v6560)
  t411 = extract<15:8>(v6560)
  t412 = extract<63:56>(v6677)
  t413 = extract<55:48>(v6677)
  t414 = extract<47:40>(v6677)
  t415 = extract<39:32>(v6677)
  t416 = extract<31:24>(v6677)
  t417 = extract<23:16>(v6677)
  t418 = extract<15:8>(v6677)
  t419 = extract<63:56>(v6683)
  t420 = extract<55:48>(v6683)
  t421 = extract<47:40>(v6683)
  t422 = extract<39:32>(v6683)
  t423 = extract<31:24>(v6683)
  t424 = extract<23:16>(v6683)
  t425 = extract<15:8>(v6683)
  t426 = extract<63:56>(v6689)
  t427 = extract<55:48>(v6689)
  t428 = extract<47:40>(v6689)
  t429 = extract<39:32>(v6689)
  t430 = extract<31:24>(v6689)
  t431 = extract<23:16>(v6689)
  t432 = extract<15:8>(v6689)
  t433 = extract<63:56>(v6697)
  t434 = extract<55:48>(v6697)
  t435 = extract<47:40>(v6697)
  t436 = extract<39:32>(v6697)
  t437 = extract<31:24>(v6697)
  t438 = extract<23:16>(v6697)
  t439 = extract<15:8>(v6697)
  t440 = extract<63:56>(v6727)
  t441 = extract<55:48>(v6727)
  t442 = extract<47:40>(v6727)
  t443 = extract<39:32>(v6727)
  t444 = extract<31:24>(v6727)
  t445 = extract<23:16>(v6727)
  t446 = extract<15:8>(v6727)
  t447 = extract<63:56>(v6707)
  t448 = extract<55:48>(v6707)
  t449 = extract<47:40>(v6707)
  t450 = extract<39:32>(v6707)
  t451 = extract<31:24>(v6707)
  t452 = extract<23:16>(v6707)
  t453 = extract<15:8>(v6707)
  t454 = extract<63:56>(v6711)
  t455 = extract<55:48>(v6711)
  t456 = extract<47:40>(v6711)
  t457 = extract<39:32>(v6711)
  t458 = extract<31:24>(v6711)
  t459 = extract<23:16>(v6711)
  t460 = extract<15:8>(v6711)
  t461 = extract<63:56>(v6713)
  t462 = extract<55:48>(v6713)
  t463 = extract<47:40>(v6713)
  t464 = extract<39:32>(v6713)
  t465 = extract<31:24>(v6713)
  t466 = extract<23:16>(v6713)
  t467 = extract<15:8>(v6713)
  t468 = extract<63:56>(v6719)
  t469 = extract<55:48>(v6719)
  t470 = extract<47:40>(v6719)
  t471 = extract<39:32>(v6719)
  t472 = extract<31:24>(v6719)
  t473 = extract<23:16>(v6719)
  t474 = extract<15:8>(v6719)
  t475 = extract<63:56>(v7099)
  t476 = extract<55:48>(v7099)
  t477 = extract<47:40>(v7099)
  t478 = extract<39:32>(v7099)
  t479 = extract<31:24>(v7099)
  t480 = extract<23:16>(v7099)
  t481 = extract<15:8>(v7099)
  t482 = extract<63:56>(v6729)
  t483 = extract<55:48>(v6729)
  t484 = extract<47:40>(v6729)
  t485 = extract<39:32>(v6729)
  t486 = extract<31:24>(v6729)
  t487 = extract<23:16>(v6729)
  t488 = extract<15:8>(v6729)
  t489 = extract<63:56>(v6733)
  t490 = extract<55:48>(v6733)
  t491 = extract<47:40>(v6733)
  t492 = extract<39:32>(v6733)
  t493 = extract<31:24>(v6733)
  t494 = extract<23:16>(v6733)
  t495 = extract<15:8>(v6733)
  t496 = concat(v6790, v6791, v6792, v6793, v6794, v6795, v6796, v6797, v6771, v6772, v6773, v6774, v6775, v6776, v6777, v6778)
  t497 = concat(v6820, v6821, v6822, v6823, v6824, v6825, v6826, v6827, v6801, v6802, v6803, v6804, v6805, v6806, v6807, v6808)
  t498 = concat(v6861, v6862, v6863, v6864, v6865, v6866, v6867, v6868, v6850, v6851, v6852, v6853, v6854, v6855, v6856, v6857)
  t499 = concat(v6967, v6968, v6969, v6970, v6971, v6972, v6973, v6974, v6929, v6930, v6931, v6932, v6933, v6934, v6935, v6936)
  t500 = concat(v7157, v7158, v7159, v7160, v7161, v7162, v7163, v7164, v7146, v7147, v7148, v7149, v7150, v7151, v7152, v7153)
  t501 = concat(v7179, v7180, v7181, v7182, v7183, v7184, v7185, v7186, v7168, v7169, v7170, v7171, v7172, v7173, v7174, v7175)
  t502 = concat(v7220, v7221, v7222, v7223, v7224, v7225, v7226, v7227, v7201, v7202, v7203, v7204, v7205, v7206, v7207, v7208)
  t503 = concat(v7280, v7281, v7282, v7283, v7284, v7285, v7286, v7287, v7261, v7262, v7263, v7264, v7265, v7266, v7267, v7268)
  t504 = concat(v7310, v7311, v7312, v7313, v7314, v7315, v7316, v7317, v7291, v7292, v7293, v7294, v7295, v7296, v7297, v7298)
  t505 = concat(v7321, v7322, v7323, v7324, v7325, v7326, v7327, v7328, v7302, v7303, v7304, v7305, v7306, v7307, v7308, v7309)
  t506 = extract<63:56>(v8438)
  t507 = extract<55:48>(v8438)
  t508 = extract<47:40>(v8438)
  t509 = extract<39:32>(v8438)
  t510 = extract<31:24>(v8438)
  t511 = extract<23:16>(v8438)
  t512 = extract<15:8>(v8438)
  t513 = extract<63:56>(v8440)
  t514 = extract<55:48>(v8440)
  t515 = extract<47:40>(v8440)
  t516 = extract<39:32>(v8440)
  t517 = extract<31:24>(v8440)
  t518 = extract<23:16>(v8440)
  t519 = extract<15:8>(v8440)
  t520 = extract<63:56>(v8448)
  t521 = extract<55:48>(v8448)
  t522 = extract<47:40>(v8448)
  t523 = extract<39:32>(v8448)
  t524 = extract<31:24>(v8448)
  t525 = extract<23:16>(v8448)
  t526 = extract<15:8>(v8448)
  t527 = extract<63:56>(v8446)
  t528 = extract<55:48>(v8446)
  t529 = extract<47:40>(v8446)
  t530 = extract<39:32>(v8446)
  t531 = extract<31:24>(v8446)
  t532 = extract<23:16>(v8446)
  t533 = extract<15:8>(v8446)
  t534 = extract<63:56>(v8559)
  t535 = extract<55:48>(v8559)
  t536 = extract<47:40>(v8559)
  t537 = extract<39:32>(v8559)
  t538 = extract<31:24>(v8559)
  t539 = extract<23:16>(v8559)
  t540 = extract<15:8>(v8559)
  t541 = extract<63:56>(v8450)
  t542 = extract<55:48>(v8450)
  t543 = extract<47:40>(v8450)
  t544 = extract<39:32>(v8450)
  t545 = extract<31:24>(v8450)
  t546 = extract<23:16>(v8450)
  t547 = extract<15:8>(v8450)
  t548 = extract<63:56>(v8436)
  t549 = extract<55:48>(v8436)
  t550 = extract<47:40>(v8436)
  t551 = extract<39:32>(v8436)
  t552 = extract<31:24>(v8436)
  t553 = extract<23:16>(v8436)
  t554 = extract<15:8>(v8436)
  t555 = extract<63:56>(v8698)
  t556 = extract<55:48>(v8698)
  t557 = extract<47:40>(v8698)
  t558 = extract<39:32>(v8698)
  t559 = extract<31:24>(v8698)
  t560 = extract<23:16>(v8698)
  t561 = extract<15:8>(v8698)
  t562 = extract<63:56>(v8738)
  t563 = extract<55:48>(v8738)
  t564 = extract<47:40>(v8738)
  t565 = extract<39:32>(v8738)
  t566 = extract<31:24>(v8738)
  t567 = extract<23:16>(v8738)
  t568 = extract<15:8>(v8738)
  t569 = extract<63:56>(v8736)
  t570 = extract<55:48>(v8736)
  t571 = extract<47:40>(v8736)
  t572 = extract<39:32>(v8736)
  t573 = extract<31:24>(v8736)
  t574 = extract<23:16>(v8736)
  t575 = extract<15:8>(v8736)
  t576 = extract<63:56>(v8820)
  t577 = extract<55:48>(v8820)
  t578 = extract<47:40>(v8820)
  t579 = extract<39:32>(v8820)
  t580 = extract<31:24>(v8820)
  t581 = extract<23:16>(v8820)
  t582 = extract<15:8>(v8820)
  t583 = extract<63:56>(v8870)
  t584 = extract<55:48>(v8870)
  t585 = extract<47:40>(v8870)
  t586 = extract<39:32>(v8870)
  t587 = extract<31:24>(v8870)
  t588 = extract<23:16>(v8870)
  t589 = extract<15:8>(v8870)
  t590 = (v9075 & v9060)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401685f7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b8fa7e: mov rbp, rsp
    rbp = v2770;

    // 0x142b8fa88: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b8fa90: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b8fa99: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142b8faa1: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142b8faad: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x142b8fb0b: mov r10, rdi
    r10 = v2923;

    // 0x142b8fb1f: mov r9, rax
    r9 = v2833;

    // 0x142b8fb22: mov rdi, r8
    rdi = v2818;

    // 0x142b8fb25: mov r14, r8
    r14 = v2818;

    // 0x142b8fb2e: sub rdi, rcx
    rdi = v2961;

    // 0x142b8fb47: add rcx, rdx
    rcx = v2874;

    // 0x142b8fb4a: add rcx, rsi
    rcx = v2993;

    // 0x142b8fb67: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142b8fb6c: imul rdx, qword ptr [r12 + 0x150]
    rdx = t1;

    // 0x142b8fb75: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142b8fb81: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142b8fb90: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142b8fbbb: mov r10, rdx
    r10 = v3030;

    // 0x142b8fbbe: and r10, rcx
    r10 = t2;

    // 0x142b8fbc1: lea rbx, [rdx + r15]
    rbx = t3;

    // 0x142b8fbc5: and rbx, rcx
    rbx = t4;

    // 0x142b8fbe6: mov rax, r14
    rax = v2951;

    // 0x142b8fbfa: mov rcx, r15
    rcx = v3075;

    // 0x142b8fc01: shr rdx, 0x29
    rdx = t5;

    // 0x142b8fc08: adc edx, ecx
    rdx = t6;

    // 0x142b8fc0a: shl rdx, 0x29
    rdx = t7;

    // 0x142b8fc0e: or rdx, rbx
    rdx = t8;

    // 0x142b8fc1b: mov r15, rdx
    r15 = v3209;

    // 0x142b8fc1e: xor r15, r10
    r15 = t9;

    // 0x142b8fc21: imul r15, r10
    r15 = t10;

    // 0x142b8fc25: mov rcx, r15
    rcx = v3227;

    // 0x142b8fc28: shr rcx, 0x3c
    rcx = t11;

    // 0x142b8fc2c: mov rbx, r15
    rbx = v3227;

    // 0x142b8fc2f: shr rbx, 0x20
    rbx = t12;

    // 0x142b8fc33: shr rbx, cl
    rbx = t13;

    // 0x142b8fc36: xor rbx, r15
    rbx = t14;

    // 0x142b8fc39: imul rbx, r10
    rbx = t15;

    // 0x142b8fc4e: mov r12, rdx
    r12 = v3209;

    // 0x142b8fc51: xor r12, r15
    r12 = t16;

    // 0x142b8fc54: imul r12, r15
    r12 = t17;

    // 0x142b8fc58: mov rcx, r12
    rcx = v3289;

    // 0x142b8fc5b: shr rcx, 0x3c
    rcx = t18;

    // 0x142b8fc5f: mov r10, r12
    r10 = v3289;

    // 0x142b8fc62: shr r10, 0x20
    r10 = t19;

    // 0x142b8fc66: shr r10, cl
    r10 = t20;

    // 0x142b8fc69: xor r10, r12
    r10 = t21;

    // 0x142b8fc6c: imul r10, r15
    r10 = t22;

    // 0x142b8fc70: xor rbx, r10
    rbx = t23;

    // 0x142b8fc7d: xor r15, rbx
    r15 = t24;

    // 0x142b8fc8a: mov r12, rdx
    r12 = v3209;

    // 0x142b8fc8d: xor r12, rbx
    r12 = t25;

    // 0x142b8fc90: imul r12, rbx
    r12 = t26;

    // 0x142b8fc94: mov rcx, r12
    rcx = v3356;

    // 0x142b8fc97: shr rcx, 0x3c
    rcx = t27;

    // 0x142b8fc9b: mov r13, r12
    r13 = v3356;

    // 0x142b8fc9e: shr r13, 0x20
    r13 = t28;

    // 0x142b8fca2: shr r13, cl
    r13 = t29;

    // 0x142b8fca5: xor r13, r12
    r13 = t30;

    // 0x142b8fca8: imul r13, rbx
    r13 = t31;

    // 0x142b8fcac: xor r13, r10
    r13 = t32;

    // 0x142b8fcb9: xor rcx, r13
    rcx = t33;

    // 0x142b8fcbe: or rcx, r15
    rcx = t34;

    // 0x142b8fcc1: sete bl
    rbx = t35;

    // 0x142b8fcce: mov r12, rdx
    r12 = v3209;

    // 0x142b8fcd1: xor r12, r15
    r12 = t36;

    // 0x142b8fcd4: imul r12, r15
    r12 = t37;

    // 0x142b8fcd8: mov rcx, r12
    rcx = v3439;

    // 0x142b8fcdb: shr rcx, 0x3c
    rcx = t38;

    // 0x142b8fcdf: mov r13, r12
    r13 = v3439;

    // 0x142b8fce2: shr r13, 0x20
    r13 = t39;

    // 0x142b8fce6: shr r13, cl
    r13 = t40;

    // 0x142b8fce9: xor r13, r12
    r13 = t41;

    // 0x142b8fcec: imul r13, r15
    r13 = t42;

    // 0x142b8fcf0: xor r13, r10
    r13 = t43;

    // 0x142b8fd05: sete cl
    rcx = t44;

    // 0x142b8fd08: and ecx, ebx
    rcx = t45;

    // 0x142b8fd18: imul r14, rcx
    r14 = t46;

    // 0x142b8fd1f: sub r11, r14
    r11 = t47;

    // 0x142b8fd25: add r8, r14
    r8 = t48;

    // 0x142b8fd2d: add r8, r11
    r8 = v3557;

    // 0x142b8fd55: mov r15, rsi
    r15 = v3028;

    // 0x142b8fd58: xor r15, rbx
    r15 = t49;

    // 0x142b8fd5b: imul r15, rbx
    r15 = t50;

    // 0x142b8fd5f: mov rcx, r15
    rcx = v3607;

    // 0x142b8fd62: shr rcx, 0x3c
    rcx = t51;

    // 0x142b8fd66: mov r14, r15
    r14 = v3607;

    // 0x142b8fd69: shr r14, 0x20
    r14 = t52;

    // 0x142b8fd6d: shr r14, cl
    r14 = t53;

    // 0x142b8fd73: xor r14, r15
    r14 = t54;

    // 0x142b8fd76: imul r14, rbx
    r14 = t55;

    // 0x142b8fd84: mov rbx, rsi
    rbx = v3028;

    // 0x142b8fd87: xor rbx, r11
    rbx = t56;

    // 0x142b8fd8a: imul rbx, r11
    rbx = t57;

    // 0x142b8fd8e: mov rcx, rbx
    rcx = v3666;

    // 0x142b8fd91: shr rcx, 0x3c
    rcx = t58;

    // 0x142b8fd95: mov r15, rbx
    r15 = v3666;

    // 0x142b8fd98: shr r15, 0x20
    r15 = t59;

    // 0x142b8fd9c: shr r15, cl
    r15 = t60;

    // 0x142b8fd9f: xor r15, rbx
    r15 = t61;

    // 0x142b8fda2: imul r15, r11
    r15 = t62;

    // 0x142b8fda6: xor r15, r14
    r15 = t63;

    // 0x142b8fdb3: add r11, r15
    r11 = t64;

    // 0x142b8fdc0: mov r12, rsi
    r12 = v3028;

    // 0x142b8fdc3: xor r12, r15
    r12 = t65;

    // 0x142b8fdc6: imul r12, r15
    r12 = t66;

    // 0x142b8fdca: mov rcx, r12
    rcx = v3734;

    // 0x142b8fdcd: shr rcx, 0x3c
    rcx = t67;

    // 0x142b8fdd1: mov rbx, r12
    rbx = v3734;

    // 0x142b8fdd4: shr rbx, 0x20
    rbx = t68;

    // 0x142b8fdd8: shr rbx, cl
    rbx = t69;

    // 0x142b8fddb: xor rbx, r12
    rbx = t70;

    // 0x142b8fdde: imul rbx, r15
    rbx = t71;

    // 0x142b8fde2: xor rbx, r14
    rbx = t72;

    // 0x142b8fdef: mov r12, rsi
    r12 = v3028;

    // 0x142b8fdf2: xor r12, r15
    r12 = t73;

    // 0x142b8fdf5: imul r12, r15
    r12 = t74;

    // 0x142b8fdf9: mov rcx, r12
    rcx = v3792;

    // 0x142b8fdfc: shr rcx, 0x3c
    rcx = t75;

    // 0x142b8fe00: mov r13, r12
    r13 = v3792;

    // 0x142b8fe03: shr r13, 0x20
    r13 = t76;

    // 0x142b8fe07: shr r13, cl
    r13 = t77;

    // 0x142b8fe14: xor rcx, rbx
    rcx = t78;

    // 0x142b8fe17: xor r13, r12
    r13 = t79;

    // 0x142b8fe1a: imul r13, r15
    r13 = t80;

    // 0x142b8fe1e: xor r13, r14
    r13 = t81;

    // 0x142b8fe2b: xor r15, r13
    r15 = t82;

    // 0x142b8fe30: or r15, rcx
    r15 = t83;

    // 0x142b8fe33: sete bl
    rbx = t84;

    // 0x142b8fe40: xor rsi, r15
    rsi = t85;

    // 0x142b8fe43: imul rsi, r15
    rsi = t86;

    // 0x142b8fe47: mov rcx, rsi
    rcx = v3882;

    // 0x142b8fe4a: shr rcx, 0x3c
    rcx = t87;

    // 0x142b8fe4e: mov r12, rsi
    r12 = v3882;

    // 0x142b8fe51: shr r12, 0x20
    r12 = t88;

    // 0x142b8fe55: shr r12, cl
    r12 = t89;

    // 0x142b8fe66: xor r12, rsi
    r12 = t90;

    // 0x142b8fe69: imul r12, r15
    r12 = t91;

    // 0x142b8fe6d: xor r12, r14
    r12 = t92;

    // 0x142b8fe7f: sete al
    rax = t93;

    // 0x142b8fe8c: xor rdx, rsi
    rdx = t94;

    // 0x142b8fe8f: imul rdx, rsi
    rdx = t95;

    // 0x142b8fe93: mov rcx, rdx
    rcx = v3970;

    // 0x142b8fe96: shr rcx, 0x3c
    rcx = t96;

    // 0x142b8fe9a: mov r12, rdx
    r12 = v3970;

    // 0x142b8fe9d: shr r12, 0x20
    r12 = t97;

    // 0x142b8fea1: shr r12, cl
    r12 = t98;

    // 0x142b8fea4: and eax, ebx
    rax = t99;

    // 0x142b8feaa: xor r12, rdx
    r12 = t100;

    // 0x142b8fead: imul r12, rsi
    r12 = t101;

    // 0x142b8feb1: xor r12, r10
    r12 = t102;

    // 0x142b8feb4: imul r11, rax
    r11 = t103;

    // 0x142b8feb8: mov rcx, r12
    rcx = v4029;

    // 0x142b8febb: sub rcx, r11
    rcx = t104;

    // 0x142b8fec8: add r13, rcx
    r13 = t105;

    // 0x142b8fecb: imul r13, qword ptr [rbp - 0x58]
    r13 = t106;

    // 0x142b8fed0: add r13, r11
    r13 = t107;

    // 0x142b8fedd: mov r8, rdi
    r8 = v2987;

    // 0x142b8fee7: mov rcx, r8
    rcx = v4083;

    // 0x142b8feee: mov rdx, r8
    rdx = v4083;

    // 0x142b8ff05: mov r11, rdi
    r11 = v2987;

    // 0x142b8ff0f: mov rcx, r11
    rcx = v4130;

    // 0x142b8ff16: mov r8, r11
    r8 = v4130;

    // 0x142b8ff38: mov r10, rdi
    r10 = v2987;

    // 0x142b8ff42: mov rcx, r10
    rcx = v4192;

    // 0x142b8ff49: mov r11, r10
    r11 = v4192;

    // 0x142b8ff84: mov r10, rdi
    r10 = v2987;

    // 0x142b8ff8e: mov rcx, r10
    rcx = v4275;

    // 0x142b8ff95: mov r11, r10
    r11 = v4275;

    // 0x142b8ffb6: mov r11, qword ptr [rbp - 0x50]
    r11 = v2947;

    // 0x142b8ffbd: mov r9, qword ptr [rbp - 0x10]
    r9 = v2861;

    // 0x142b8ffd2: sub r14, r13
    r14 = t108;

    // 0x142b8fff2: mov rcx, rdi
    rcx = v4394;

    // 0x142b8fff9: mov r15, rdi
    r15 = v4394;

    // 0x142b90000: shr r15, cl
    r15 = v4409;

    // 0x142b90006: mov rbx, rax
    rbx = v4423;

    // 0x142b90017: mov rdx, r15
    rdx = v4454;

    // 0x142b9001a: sub rdx, r13
    rdx = t109;

    // 0x142b9001d: sub rdx, r14
    rdx = v4463;

    // 0x142b9002a: mov r10, qword ptr [rbp - 0x30]
    r10 = v3075;

    // 0x142b9002e: mov rdi, r10
    rdi = v4481;

    // 0x142b90038: mov rcx, rdi
    rcx = v4492;

    // 0x142b9003f: mov rax, rdi
    rax = v4492;

    // 0x142b90053: add rcx, rdx
    rcx = t110;

    // 0x142b9005e: add rcx, r14
    rcx = v4365;

    // 0x142b90069: add rcx, r13
    rcx = v4064;

    // 0x142b90076: sub r9, rcx
    r9 = t111;

    // 0x142b9008a: mov rdi, r10
    rdi = v4481;

    // 0x142b9008d: mov r8, r10
    r8 = v4481;

    // 0x142b90097: mov rcx, rdi
    rcx = v4618;

    // 0x142b9009e: mov rdx, rdi
    rdx = v4618;

    // 0x142b900bc: mov rdi, r10
    rdi = v4481;

    // 0x142b900c6: mov rcx, rdi
    rcx = v4676;

    // 0x142b900cd: mov r10, rdi
    r10 = v4676;

    // 0x142b900fe: mov r11, qword ptr [rbp - 0x18]
    r11 = v2923;

    // 0x142b90123: mov rdi, r8
    rdi = v4609;

    // 0x142b9012d: mov rcx, rdi
    rcx = v4789;

    // 0x142b90134: mov r10, rdi
    r10 = v4789;

    // 0x142b90168: mov r10, r8
    r10 = v4609;

    // 0x142b90172: mov rcx, r10
    rcx = v4873;

    // 0x142b90179: mov r11, r10
    r11 = v4873;

    // 0x142b901a0: mov rax, r11
    rax = v4933;

    // 0x142b901a3: sub rax, r13
    rax = t112;

    // 0x142b901a6: sub rax, r14
    rax = v4953;

    // 0x142b901a9: sub rax, qword ptr [rbp - 0x10]
    rax = v4961;

    // 0x142b901ad: sub rax, r9
    rax = v4969;

    // 0x142b901ba: add r11, rax
    r11 = t113;

    // 0x142b901c7: mov rsi, r8
    rsi = v4609;

    // 0x142b901d1: mov rcx, rsi
    rcx = v5006;

    // 0x142b901d8: mov rax, rsi
    rax = v5006;

    // 0x142b901ec: mov rbx, r8
    rbx = v4609;

    // 0x142b901f6: mov rcx, rbx
    rcx = v5046;

    // 0x142b901fd: mov r14, rbx
    r14 = v5046;

    // 0x142b9022f: mov r10, r8
    r10 = v4609;

    // 0x142b90239: mov rcx, r10
    rcx = v5124;

    // 0x142b90240: mov rbx, r10
    rbx = v5124;

    // 0x142b90278: mov r10, r8
    r10 = v4609;

    // 0x142b9027b: mov r14, r8
    r14 = v4609;

    // 0x142b90285: mov rcx, r10
    rcx = v5213;

    // 0x142b9028c: mov rbx, r10
    rbx = v5213;

    // 0x142b902b3: mov rdi, rsi
    rdi = v5277;

    // 0x142b902c0: mov rbx, r8
    rbx = v4609;

    // 0x142b902ca: mov rcx, rbx
    rcx = v5292;

    // 0x142b902d1: mov rsi, rbx
    rsi = v5292;

    // 0x142b902e0: mov r8, rdi
    r8 = v5323;

    // 0x142b902fe: sub rax, r12
    rax = t114;

    // 0x142b90301: mov r10, qword ptr [rbp - 0x20]
    r10 = v4337;

    // 0x142b90309: add rax, r12
    rax = v4029;

    // 0x142b9031a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4000;

    // 0x142b9031e: imul rcx, rdi
    rcx = t115;

    // 0x142b90322: mov rdx, qword ptr [rbp - 8]
    rdx = v2820;

    // 0x142b90326: add rcx, rdx
    rcx = t116;

    // 0x142b90330: sub rdx, rax
    rdx = t117;

    // 0x142b90337: add rdx, rsi
    rdx = t118;

    // 0x142b9033a: sub rsi, r13
    rsi = t119;

    // 0x142b9033d: sub rsi, qword ptr [rbp - 0x28]
    rsi = v5452;

    // 0x142b90341: sub rsi, qword ptr [rbp - 0x10]
    rsi = v5460;

    // 0x142b90345: sub rsi, r9
    rsi = v5468;

    // 0x142b90348: sub rsi, r11
    rsi = v5476;

    // 0x142b90355: add rax, rsi
    rax = t120;

    // 0x142b90358: add r13, qword ptr [rbp - 0x80]
    r13 = t121;

    // 0x142b9035c: add r13, qword ptr [rbp - 0x38]
    r13 = v5502;

    // 0x142b90360: add r13, r9
    r13 = v5510;

    // 0x142b90363: add r13, r11
    r13 = v5518;

    // 0x142b90370: add rcx, r13
    rcx = t122;

    // 0x142b90377: add rcx, rax
    rcx = v5536;

    // 0x142b90388: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2947;

    // 0x142b9038f: mov rax, qword ptr [rbp - 0x60]
    rax = v2805;

    // 0x142b90393: sub rax, rsi
    rax = t123;

    // 0x142b90396: mov r8, rsi
    r8 = v5571;

    // 0x142b903a7: add rax, rsi
    rax = t124;

    // 0x142b903aa: mov rsi, rax
    rsi = v5603;

    // 0x142b903bb: mov r11, rdi
    r11 = v5398;

    // 0x142b903be: imul rax, rdi
    rax = t125;

    // 0x142b903c2: or r11, r10
    r11 = v5626;

    // 0x142b903c5: mov r9, qword ptr [rbp - 0x40]
    r9 = v4423;

    // 0x142b903c9: or r11, r9
    r11 = v5632;

    // 0x142b903cc: mov r13, r11
    r13 = v5641;

    // 0x142b903cf: mov r12, qword ptr [rbp - 0x58]
    r12 = v3501;

    // 0x142b903d3: or r13, r12
    r13 = t126;

    // 0x142b903d6: imul r13, rsi
    r13 = t127;

    // 0x142b903ea: sub rsi, r13
    rsi = t128;

    // 0x142b903f7: mov rdi, r14
    rdi = v5204;

    // 0x142b903fa: mov r10, r14
    r10 = v5204;

    // 0x142b90404: mov rcx, r10
    rcx = v5701;

    // 0x142b9040b: mov r14, r10
    r14 = v5701;

    // 0x142b9041f: add rcx, rsi
    rcx = t129;

    // 0x142b9043e: mov rcx, rdi
    rcx = v5771;

    // 0x142b90445: mov r8, rdi
    r8 = v5771;

    // 0x142b90474: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3034;

    // 0x142b90478: sub rcx, rdi
    rcx = v5829;

    // 0x142b90488: mov r10, qword ptr [rbp - 0x98]
    r10 = v4904;

    // 0x142b90497: sub rsi, rdi
    rsi = v5820;

    // 0x142b9049a: sub rsi, r8
    rsi = v5870;

    // 0x142b904aa: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5377;

    // 0x142b904ae: sub r15, rcx
    r15 = t130;

    // 0x142b904bb: add rbx, r15
    rbx = t131;

    // 0x142b904be: mov rsi, r9
    rsi = v5639;

    // 0x142b904c5: mov r8, qword ptr [rbp - 8]
    r8 = v5425;

    // 0x142b904c9: sub r8, rbx
    r8 = v5922;

    // 0x142b904d6: add r15, r8
    r15 = t132;

    // 0x142b904d9: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4752;

    // 0x142b904e4: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4933;

    // 0x142b904eb: sub r9, rcx
    r9 = t133;

    // 0x142b904ee: sub r9, rbx
    r9 = v5950;

    // 0x142b904f1: sub r9, r15
    r9 = v5958;

    // 0x142b904fe: add rcx, r9
    rcx = t134;

    // 0x142b90509: sub rdx, rbx
    rdx = v5444;

    // 0x142b9050c: sub rdx, r15
    rdx = v5999;

    // 0x142b9050f: sub rdx, rcx
    rdx = v6007;

    // 0x142b9051c: add rcx, rdx
    rcx = t135;

    // 0x142b9052d: add rcx, rax
    rcx = t136;

    // 0x142b90530: imul rcx, r12
    rcx = t137;

    // 0x142b90538: sub rax, rcx
    rax = t138;

    // 0x142b90545: add rcx, rax
    rcx = t139;

    // 0x142b90551: sub rax, rcx
    rax = v6069;

    // 0x142b9055e: add r14, rax
    r14 = t140;

    // 0x142b90565: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5732;

    // 0x142b9056d: or r11, r8
    r11 = v5641;

    // 0x142b90570: sub rax, r14
    rax = v6102;

    // 0x142b9057d: add r9, rax
    r9 = t141;

    // 0x142b90584: sub rax, r9
    rax = v6137;

    // 0x142b90591: add r8, rax
    r8 = t142;

    // 0x142b90598: sub rax, r8
    rax = v6159;

    // 0x142b905a5: add rdx, rax
    rdx = t143;

    // 0x142b905b7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5323;

    // 0x142b905c6: or r11, r10
    r11 = v6130;

    // 0x142b905c9: or r11, rcx
    r11 = v6215;

    // 0x142b905cc: mov r12, qword ptr [rbp - 8]
    r12 = v6025;

    // 0x142b905e0: or rcx, r10
    rcx = v5853;

    // 0x142b905e3: mov r12, qword ptr [rbp - 0x60]
    r12 = v5603;

    // 0x142b905e7: sub r12, r13
    r12 = t144;

    // 0x142b905ea: sub r12, rsi
    r12 = v6270;

    // 0x142b905fb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5571;

    // 0x142b90602: add r13, rcx
    r13 = v5659;

    // 0x142b90605: add r13, rsi
    r13 = v6302;

    // 0x142b90608: add r13, r12
    r13 = v6310;

    // 0x142b9060b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x142b90612: mov r12, qword ptr [rbp - 0x18]
    r12 = v5548;

    // 0x142b9061d: add rax, qword ptr [rbp - 0x70]
    rax = v2951;

    // 0x142b90628: mov rax, qword ptr [rbp - 0x78]
    rax = v3034;

    // 0x142b9062c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5855;

    // 0x142b90630: add rax, rsi
    rax = v6373;

    // 0x142b90633: add rdi, rax
    rdi = v6375;

    // 0x142b9063d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3047;

    // 0x142b90644: sub rax, rdx
    rax = t145;

    // 0x142b90651: add rax, rdi
    rax = t146;

    // 0x142b90654: or r11, qword ptr [rbp - 0x58]
    r11 = t147;

    // 0x142b90658: imul rax, r11
    rax = t148;

    // 0x142b9065c: add rax, rcx
    rax = v6429;

    // 0x142b90674: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3060;

    // 0x142b9067b: sub rdi, rax
    rdi = t149;

    // 0x142b90688: add rcx, rdi
    rcx = t150;

    // 0x142b9068b: imul rcx, r11
    rcx = t151;

    // 0x142b9069c: add rdi, rcx
    rdi = t152;

    // 0x142b906a6: mov rax, qword ptr [rbp - 0x68]
    rax = v5377;

    // 0x142b906aa: add rax, qword ptr [rbp - 0x80]
    rax = t153;

    // 0x142b906ae: add rax, rbx
    rax = v6516;

    // 0x142b906b1: add rax, r15
    rax = v6524;

    // 0x142b906b4: add rax, qword ptr [rbp - 0x48]
    rax = v6532;

    // 0x142b906b8: mov rsi, rax
    rsi = v6540;

    // 0x142b906c5: add rax, rsi
    rax = t154;

    // 0x142b906c8: add rax, qword ptr [rbp - 8]
    rax = v6552;

    // 0x142b906d3: mov rax, qword ptr [rbp - 0x90]
    rax = v5406;

    // 0x142b906da: add rax, qword ptr [rbp - 0x38]
    rax = t155;

    // 0x142b906de: add rax, qword ptr [rbp - 0x20]
    rax = v6581;

    // 0x142b906e2: add rax, r14
    rax = v6589;

    // 0x142b906e5: add rax, r9
    rax = v6597;

    // 0x142b906e8: add rax, r8
    rax = v6605;

    // 0x142b906eb: add rax, qword ptr [rbp - 0x40]
    rax = v6613;

    // 0x142b906ef: mov rdx, rax
    rdx = v6621;

    // 0x142b906fc: add rax, rdx
    rax = t156;

    // 0x142b906ff: add rax, qword ptr [rbp - 0x18]
    rax = t157;

    // 0x142b90703: mov r12, r10
    r12 = v6326;

    // 0x142b9070d: pop rbp
    rbp = v2057;

    // 0x1403c0641: mov rsp, r12
    rsp = v6649;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6318;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6383;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6433;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6495;

    // 0x14038d2f8: pop rax
    rax = v6709;

    // 0x14038d313: pop rax
    rax = v6977;

    // 0x14038d3d5: pop rbx
    rbx = v6727;

    // 0x14038d3d6: pop rax
    rax = v7024;

    // 0x141487c14: mov rax, qword ptr [r12 + 0xb8]
    rax = v7086;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7402;

    // 0x14038efcd: mov rsp, r12
    rsp = v7369;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;

    // 0x14038f004: mov r12, rsp
    r12 = v7442;

    // 0x142af7275: mov rcx, qword ptr [r12]
    rcx = v6677;

    // 0x142af7279: mov rdx, qword ptr [r12 + 0x48]
    rdx = v6689;

    // 0x142af727e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v6697;

    // 0x142af7296: mov r8, qword ptr [r12 + 0x148]
    r8 = v7099;

    // 0x142af729e: mov r9, qword ptr [r12 + 0x150]
    r9 = v6729;

    // 0x142af72a6: mov r10, qword ptr [r12 + 0x168]
    r10 = v6733;

    // 0x142af72ea: mov rdi, rsi
    rdi = v8520;

    // 0x142af72ff: xor rdi, r10
    rdi = t168;

    // 0x140422d9f: mov rsp, r12
    rsp = v8417;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8539;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8559;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8450;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8588;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8601;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8496;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6711;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6713;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6719;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8436;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8559;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8522;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8692;

    // 0x14014ff7b: mov rax, rcx
    rax = v8686;

    // 0x14014ff88: mov r10, rsi
    r10 = v8820;

    // 0x14014ff8b: imul r10, r8
    r10 = t169;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8828;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t170;

    // 0x14014ff96: mov rcx, r10
    rcx = v8828;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t171;

    // 0x14014ff9d: shr rbx, cl
    rbx = t172;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8742;

    // 0x14014ffa3: xor rbx, r10
    rbx = t173;

    // 0x14014ffa6: imul rbx, r8
    rbx = t174;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t175;

    // 0x14014ffb1: or rax, r9
    rax = v8716;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t176;

    // 0x14014ffc9: neg rcx
    rcx = t177;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t178;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t179;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t180;

    // 0x14014fff8: imul rdx, rbx
    rdx = t181;

    // 0x140150003: sub r9, rdx
    r9 = t182;

    // 0x140150006: mov rdx, rax
    rdx = v8884;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef20;

    // 0x140097d91: mov r9, rdx
    r9 = v8947;

    // 0x140097d94: mov rax, rcx
    rax = v8924;

    // 0x140097da1: mov r10, rcx
    r10 = v8924;

    // 0x140097da4: imul r10, rdx
    r10 = t183;

    // 0x140097da8: mov rsi, r10
    rsi = v9005;

    // 0x140097dab: shr rsi, 0x20
    rsi = t184;

    // 0x140097daf: mov rcx, r10
    rcx = v9005;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t185;

    // 0x140097db6: shr rsi, cl
    rsi = t186;

    // 0x140097db9: xor rsi, r10
    rsi = t187;

    // 0x140097dbc: imul rsi, rdx
    rsi = t188;

    // 0x140097dc0: xor rsi, rax
    rsi = t189;

    // 0x140097dcd: imul rax, rsi
    rax = t190;

    // 0x140097ddb: xor rcx, rax
    rcx = t191;

    // 0x140097de8: imul rax, rsi
    rax = t192;

    // 0x140097df6: xor r11, rax
    r11 = t193;

    // 0x140097e03: imul rax, rsi
    rax = t194;

    // 0x140097e11: xor rsi, rax
    rsi = t195;

    // 0x140097e14: mov r10, rcx
    r10 = v9060;

    // 0x140097e1c: mov rax, r10
    rax = v9097;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404776d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140168608: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140168619: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b8fa7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b8fa8c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x6f;
    *(uint8_t*)0x7fff001fedb6 = 0x69;
    *(uint8_t*)0x7fff001fedb5 = 0x72;
    *(uint8_t*)0x7fff001fedb4 = 0xa8;
    *(uint8_t*)0x7fff001fedb3 = 0x5e;
    *(uint8_t*)0x7fff001fedb2 = 0xf5;
    *(uint8_t*)0x7fff001fedb1 = 0x98;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x142b8fa95: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142b8faa9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2820;

    // 0x142b8facf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xcbe256a7518a258a;

    // 0x142b8fad6: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x142b8fb04: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xaa5a89891ec6d614;

    // 0x142b8fb0e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x142b8fb7d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3034;

    // 0x142b8fb89: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t287;
    *(uint8_t*)0x7fff001fed7e = t288;
    *(uint8_t*)0x7fff001fed7d = t289;
    *(uint8_t*)0x7fff001fed7c = t290;
    *(uint8_t*)0x7fff001fed7b = t291;
    *(uint8_t*)0x7fff001fed7a = t292;
    *(uint8_t*)0x7fff001fed79 = t293;
    *(uint64_t*)0x7fff001fed78 = v3047;

    // 0x142b8fb98: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t294;
    *(uint8_t*)0x7fff001fed76 = t295;
    *(uint8_t*)0x7fff001fed75 = t296;
    *(uint8_t*)0x7fff001fed74 = t297;
    *(uint8_t*)0x7fff001fed73 = t298;
    *(uint8_t*)0x7fff001fed72 = t299;
    *(uint8_t*)0x7fff001fed71 = t300;
    *(uint64_t*)0x7fff001fed70 = v3060;

    // 0x142b8fbad: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3075;

    // 0x142b8fbd5: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2947;

    // 0x142b8fbe9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2951;

    // 0x142b8fc05: cmp rbx, r10
    *(bytes<0>*)<sym> = t301;

    // 0x142b8fc08: adc edx, ecx
    *(bytes<0>*)<sym> = t302;

    // 0x142b8fc47: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142b8fcfd: cmp r13, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x142b8fd08: and ecx, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x142b8fd0a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t305;
    *(uint8_t*)0x7fff001fedde = t306;
    *(uint8_t*)0x7fff001feddd = t307;
    *(uint8_t*)0x7fff001feddc = t308;
    *(uint8_t*)0x7fff001feddb = t309;
    *(uint8_t*)0x7fff001fedda = t310;
    *(uint8_t*)0x7fff001fedd9 = t311;
    *(uint64_t*)0x7fff001fedd8 = v3501;

    // 0x142b8fe62: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v3636;

    // 0x142b8fe7c: cmp r12, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x142b8fea4: and eax, ebx
    *(bytes<0>*)<sym> = t313;

    // 0x142b8fea6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t314;
    *(uint8_t*)0x7fff001fedee = t315;
    *(uint8_t*)0x7fff001feded = t316;
    *(uint8_t*)0x7fff001fedec = t317;
    *(uint8_t*)0x7fff001fedeb = t318;
    *(uint8_t*)0x7fff001fedea = t319;
    *(uint8_t*)0x7fff001fede9 = t320;
    *(uint64_t*)0x7fff001fede8 = v4000;

    // 0x142b8ffc4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4337;

    // 0x142b90009: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4423;

    // 0x142b9005a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4531;

    // 0x142b90061: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4546;

    // 0x142b90065: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4365;

    // 0x142b90108: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4752;

    // 0x142b90157: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba30d33d2d6741bb;

    // 0x142b90188: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4904;

    // 0x142b90199: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x89;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x3b;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0x91;
    *(uint8_t*)0x7fff001fed92 = 0x35;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v4933;

    // 0x142b902ac: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xaeb2d12cc350d506;

    // 0x142b902e3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5323;

    // 0x142b9030c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v5377;

    // 0x142b90329: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v5406;

    // 0x142b90333: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t335;
    *(uint8_t*)0x7fff001fee2e = t336;
    *(uint8_t*)0x7fff001fee2d = t337;
    *(uint8_t*)0x7fff001fee2c = t338;
    *(uint8_t*)0x7fff001fee2b = t339;
    *(uint8_t*)0x7fff001fee2a = t340;
    *(uint8_t*)0x7fff001fee29 = t341;
    *(uint64_t*)0x7fff001fee28 = v5425;

    // 0x142b9037a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t342;
    *(uint8_t*)0x7fff001fee1e = t343;
    *(uint8_t*)0x7fff001fee1d = t344;
    *(uint8_t*)0x7fff001fee1c = t345;
    *(uint8_t*)0x7fff001fee1b = t346;
    *(uint8_t*)0x7fff001fee1a = t347;
    *(uint8_t*)0x7fff001fee19 = t348;
    *(uint64_t*)0x7fff001fee18 = v5548;

    // 0x142b90399: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5571;

    // 0x142b903ad: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v5603;

    // 0x142b90422: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v5732;

    // 0x142b90493: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5855;

    // 0x142b90505: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5984;

    // 0x142b9051f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t363;
    *(uint8_t*)0x7fff001fee2e = t364;
    *(uint8_t*)0x7fff001fee2d = t365;
    *(uint8_t*)0x7fff001fee2c = t366;
    *(uint8_t*)0x7fff001fee2b = t367;
    *(uint8_t*)0x7fff001fee2a = t368;
    *(uint8_t*)0x7fff001fee29 = t369;
    *(uint64_t*)0x7fff001fee28 = v6025;

    // 0x142b90534: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v6054;

    // 0x142b9054d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6087;

    // 0x142b905d4: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v6231;

    // 0x142b905dc: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6246;

    // 0x142b90616: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = t377;
    *(uint8_t*)0x7fff001fee46 = t378;
    *(uint8_t*)0x7fff001fee45 = t379;
    *(uint8_t*)0x7fff001fee44 = t380;
    *(uint8_t*)0x7fff001fee43 = t381;
    *(uint8_t*)0x7fff001fee42 = t382;
    *(uint8_t*)0x7fff001fee41 = t383;
    *(uint64_t*)0x7fff001fee40 = v6328;

    // 0x142b90619: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v6318;

    // 0x142b90621: mov qword ptr [r10 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v6352;

    // 0x142b90636: mov qword ptr [r10 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6383;

    // 0x142b9065f: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
    *(uint64_t*)0x7fff001fef98 = v6433;

    // 0x142b9069f: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
    *(uint64_t*)0x7fff001fefb0 = v6495;

    // 0x142b906cc: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t405;
    *(uint8_t*)0x7fff001fefde = t406;
    *(uint8_t*)0x7fff001fefdd = t407;
    *(uint8_t*)0x7fff001fefdc = t408;
    *(uint8_t*)0x7fff001fefdb = t409;
    *(uint8_t*)0x7fff001fefda = t410;
    *(uint8_t*)0x7fff001fefd9 = t411;
    *(uint64_t*)0x7fff001fefd8 = v6560;

    // 0x1403c0651: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403c0655;

    // 0x1404044a4: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1404044a9;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t412;
    *(uint8_t*)0x7fff001fee3e = t413;
    *(uint8_t*)0x7fff001fee3d = t414;
    *(uint8_t*)0x7fff001fee3c = t415;
    *(uint8_t*)0x7fff001fee3b = t416;
    *(uint8_t*)0x7fff001fee3a = t417;
    *(uint8_t*)0x7fff001fee39 = t418;
    *(uint64_t*)0x7fff001fee38 = v6677;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t419;
    *(uint8_t*)0x7fff001fee66 = t420;
    *(uint8_t*)0x7fff001fee65 = t421;
    *(uint8_t*)0x7fff001fee64 = t422;
    *(uint8_t*)0x7fff001fee63 = t423;
    *(uint8_t*)0x7fff001fee62 = t424;
    *(uint8_t*)0x7fff001fee61 = t425;
    *(uint64_t*)0x7fff001fee60 = v6683;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6687;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t426;
    *(uint8_t*)0x7fff001fee86 = t427;
    *(uint8_t*)0x7fff001fee85 = t428;
    *(uint8_t*)0x7fff001fee84 = t429;
    *(uint8_t*)0x7fff001fee83 = t430;
    *(uint8_t*)0x7fff001fee82 = t431;
    *(uint8_t*)0x7fff001fee81 = t432;
    *(uint64_t*)0x7fff001fee80 = v6689;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t433;
    *(uint8_t*)0x7fff001feebe = t434;
    *(uint8_t*)0x7fff001feebd = t435;
    *(uint8_t*)0x7fff001feebc = t436;
    *(uint8_t*)0x7fff001feebb = t437;
    *(uint8_t*)0x7fff001feeba = t438;
    *(uint8_t*)0x7fff001feeb9 = t439;
    *(uint64_t*)0x7fff001feeb8 = v6697;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6709;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6963;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v6977;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7011;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v7024;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v6727;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7086;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t447;
    *(uint8_t*)0x7fff001fef1e = t448;
    *(uint8_t*)0x7fff001fef1d = t449;
    *(uint8_t*)0x7fff001fef1c = t450;
    *(uint8_t*)0x7fff001fef1b = t451;
    *(uint8_t*)0x7fff001fef1a = t452;
    *(uint8_t*)0x7fff001fef19 = t453;
    *(uint64_t*)0x7fff001fef18 = v6707;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v7102;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v6711;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t461;
    *(uint8_t*)0x7fff001fef36 = t462;
    *(uint8_t*)0x7fff001fef35 = t463;
    *(uint8_t*)0x7fff001fef34 = t464;
    *(uint8_t*)0x7fff001fef33 = t465;
    *(uint8_t*)0x7fff001fef32 = t466;
    *(uint8_t*)0x7fff001fef31 = t467;
    *(uint64_t*)0x7fff001fef30 = v6713;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6715;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t468;
    *(uint8_t*)0x7fff001fef56 = t469;
    *(uint8_t*)0x7fff001fef55 = t470;
    *(uint8_t*)0x7fff001fef54 = t471;
    *(uint8_t*)0x7fff001fef53 = t472;
    *(uint8_t*)0x7fff001fef52 = t473;
    *(uint8_t*)0x7fff001fef51 = t474;
    *(uint64_t*)0x7fff001fef50 = v6719;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6721;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t475;
    *(uint8_t*)0x7fff001fef86 = t476;
    *(uint8_t*)0x7fff001fef85 = t477;
    *(uint8_t*)0x7fff001fef84 = t478;
    *(uint8_t*)0x7fff001fef83 = t479;
    *(uint8_t*)0x7fff001fef82 = t480;
    *(uint8_t*)0x7fff001fef81 = t481;
    *(uint64_t*)0x7fff001fef80 = v7099;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t482;
    *(uint8_t*)0x7fff001fef8e = t483;
    *(uint8_t*)0x7fff001fef8d = t484;
    *(uint8_t*)0x7fff001fef8c = t485;
    *(uint8_t*)0x7fff001fef8b = t486;
    *(uint8_t*)0x7fff001fef8a = t487;
    *(uint8_t*)0x7fff001fef89 = t488;
    *(uint64_t*)0x7fff001fef88 = v6729;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t489;
    *(uint8_t*)0x7fff001fefa6 = t490;
    *(uint8_t*)0x7fff001fefa5 = t491;
    *(uint8_t*)0x7fff001fefa4 = t492;
    *(uint8_t*)0x7fff001fefa3 = t493;
    *(uint8_t*)0x7fff001fefa2 = t494;
    *(uint8_t*)0x7fff001fefa1 = t495;
    *(uint64_t*)0x7fff001fefa0 = v6733;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x141487c1c: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141487c2f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7402;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7424;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t496;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6790;
    *(uint8_t*)0x7fff001fedde = v6791;
    *(uint8_t*)0x7fff001feddd = v6792;
    *(uint8_t*)0x7fff001feddc = v6793;
    *(uint8_t*)0x7fff001feddb = v6794;
    *(uint8_t*)0x7fff001fedda = v6795;
    *(uint8_t*)0x7fff001fedd9 = v6796;
    *(uint8_t*)0x7fff001fedd7 = v6771;
    *(uint8_t*)0x7fff001fedd6 = v6772;
    *(uint8_t*)0x7fff001fedd5 = v6773;
    *(uint8_t*)0x7fff001fedd4 = v6774;
    *(uint8_t*)0x7fff001fedd3 = v6775;
    *(uint8_t*)0x7fff001fedd2 = v6776;
    *(uint8_t*)0x7fff001fedd1 = v6777;
    *(uint128_t*)0x7fff001fedd0 = v7457;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t497;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v6820;
    *(uint8_t*)0x7fff001fedfe = v6821;
    *(uint8_t*)0x7fff001fedfd = v6822;
    *(uint8_t*)0x7fff001fedfc = v6823;
    *(uint8_t*)0x7fff001fedfb = v6824;
    *(uint8_t*)0x7fff001fedfa = v6825;
    *(uint8_t*)0x7fff001fedf9 = v6826;
    *(uint8_t*)0x7fff001fedf7 = v6801;
    *(uint8_t*)0x7fff001fedf6 = v6802;
    *(uint8_t*)0x7fff001fedf5 = v6803;
    *(uint8_t*)0x7fff001fedf4 = v6804;
    *(uint8_t*)0x7fff001fedf3 = v6805;
    *(uint8_t*)0x7fff001fedf2 = v6806;
    *(uint8_t*)0x7fff001fedf1 = v6807;
    *(uint128_t*)0x7fff001fedf0 = v7534;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t498;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v6861;
    *(uint8_t*)0x7fff001fee1e = v6862;
    *(uint8_t*)0x7fff001fee1d = v6863;
    *(uint8_t*)0x7fff001fee1c = v6864;
    *(uint8_t*)0x7fff001fee1b = v6865;
    *(uint8_t*)0x7fff001fee1a = v6866;
    *(uint8_t*)0x7fff001fee19 = v6867;
    *(uint8_t*)0x7fff001fee17 = v6850;
    *(uint8_t*)0x7fff001fee16 = v6851;
    *(uint8_t*)0x7fff001fee15 = v6852;
    *(uint8_t*)0x7fff001fee14 = v6853;
    *(uint8_t*)0x7fff001fee13 = v6854;
    *(uint8_t*)0x7fff001fee12 = v6855;
    *(uint8_t*)0x7fff001fee11 = v6856;
    *(uint128_t*)0x7fff001fee10 = v7611;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t499;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v6967;
    *(uint8_t*)0x7fff001fee5e = v6968;
    *(uint8_t*)0x7fff001fee5d = v6969;
    *(uint8_t*)0x7fff001fee5c = v6970;
    *(uint8_t*)0x7fff001fee5b = v6971;
    *(uint8_t*)0x7fff001fee5a = v6972;
    *(uint8_t*)0x7fff001fee59 = v6973;
    *(uint8_t*)0x7fff001fee58 = v6974;
    *(uint8_t*)0x7fff001fee57 = v6929;
    *(uint8_t*)0x7fff001fee56 = v6930;
    *(uint8_t*)0x7fff001fee55 = v6931;
    *(uint8_t*)0x7fff001fee54 = v6932;
    *(uint8_t*)0x7fff001fee53 = v6933;
    *(uint8_t*)0x7fff001fee52 = v6934;
    *(uint8_t*)0x7fff001fee51 = v6935;
    *(uint128_t*)0x7fff001fee50 = v7764;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t500;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7157;
    *(uint8_t*)0x7fff001feebe = v7158;
    *(uint8_t*)0x7fff001feebd = v7159;
    *(uint8_t*)0x7fff001feebc = v7160;
    *(uint8_t*)0x7fff001feebb = v7161;
    *(uint8_t*)0x7fff001feeba = v7162;
    *(uint8_t*)0x7fff001feeb9 = v7163;
    *(uint8_t*)0x7fff001feeb7 = v7146;
    *(uint8_t*)0x7fff001feeb6 = v7147;
    *(uint8_t*)0x7fff001feeb5 = v7148;
    *(uint8_t*)0x7fff001feeb4 = v7149;
    *(uint8_t*)0x7fff001feeb3 = v7150;
    *(uint8_t*)0x7fff001feeb2 = v7151;
    *(uint8_t*)0x7fff001feeb1 = v7152;
    *(uint128_t*)0x7fff001feeb0 = v7993;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t501;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v7179;
    *(uint8_t*)0x7fff001feece = v7180;
    *(uint8_t*)0x7fff001feecd = v7181;
    *(uint8_t*)0x7fff001feecc = v7182;
    *(uint8_t*)0x7fff001feecb = v7183;
    *(uint8_t*)0x7fff001feeca = v7184;
    *(uint8_t*)0x7fff001feec9 = v7185;
    *(uint8_t*)0x7fff001feec7 = v7168;
    *(uint8_t*)0x7fff001feec6 = v7169;
    *(uint8_t*)0x7fff001feec5 = v7170;
    *(uint8_t*)0x7fff001feec4 = v7171;
    *(uint8_t*)0x7fff001feec3 = v7172;
    *(uint8_t*)0x7fff001feec2 = v7173;
    *(uint8_t*)0x7fff001feec1 = v7174;
    *(uint128_t*)0x7fff001feec0 = v8032;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t502;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7220;
    *(uint8_t*)0x7fff001feeee = v7221;
    *(uint8_t*)0x7fff001feeed = v7222;
    *(uint8_t*)0x7fff001feeec = v7223;
    *(uint8_t*)0x7fff001feeeb = v7224;
    *(uint8_t*)0x7fff001feeea = v7225;
    *(uint8_t*)0x7fff001feee9 = v7226;
    *(uint8_t*)0x7fff001feee7 = v7201;
    *(uint8_t*)0x7fff001feee6 = v7202;
    *(uint8_t*)0x7fff001feee5 = v7203;
    *(uint8_t*)0x7fff001feee4 = v7204;
    *(uint8_t*)0x7fff001feee3 = v7205;
    *(uint8_t*)0x7fff001feee2 = v7206;
    *(uint8_t*)0x7fff001feee1 = v7207;
    *(uint128_t*)0x7fff001feee0 = v8109;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t503;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v7280;
    *(uint8_t*)0x7fff001fef1e = v7281;
    *(uint8_t*)0x7fff001fef1d = v7282;
    *(uint8_t*)0x7fff001fef1c = v7283;
    *(uint8_t*)0x7fff001fef1b = v7284;
    *(uint8_t*)0x7fff001fef1a = v7285;
    *(uint8_t*)0x7fff001fef19 = v7286;
    *(uint8_t*)0x7fff001fef17 = v7261;
    *(uint8_t*)0x7fff001fef16 = v7262;
    *(uint8_t*)0x7fff001fef15 = v7263;
    *(uint8_t*)0x7fff001fef14 = v7264;
    *(uint8_t*)0x7fff001fef13 = v7265;
    *(uint8_t*)0x7fff001fef12 = v7266;
    *(uint8_t*)0x7fff001fef11 = v7267;
    *(uint128_t*)0x7fff001fef10 = v8224;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t504;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v7310;
    *(uint8_t*)0x7fff001fef2e = v7311;
    *(uint8_t*)0x7fff001fef2d = v7312;
    *(uint8_t*)0x7fff001fef2c = v7313;
    *(uint8_t*)0x7fff001fef2b = v7314;
    *(uint8_t*)0x7fff001fef2a = v7315;
    *(uint8_t*)0x7fff001fef29 = v7316;
    *(uint8_t*)0x7fff001fef27 = v7291;
    *(uint8_t*)0x7fff001fef26 = v7292;
    *(uint8_t*)0x7fff001fef25 = v7293;
    *(uint8_t*)0x7fff001fef24 = v7294;
    *(uint8_t*)0x7fff001fef23 = v7295;
    *(uint8_t*)0x7fff001fef22 = v7296;
    *(uint8_t*)0x7fff001fef21 = v7297;
    *(uint128_t*)0x7fff001fef20 = v8263;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t505;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v7321;
    *(uint8_t*)0x7fff001fef3e = v7322;
    *(uint8_t*)0x7fff001fef3d = v7323;
    *(uint8_t*)0x7fff001fef3c = v7324;
    *(uint8_t*)0x7fff001fef3b = v7325;
    *(uint8_t*)0x7fff001fef3a = v7326;
    *(uint8_t*)0x7fff001fef39 = v7327;
    *(uint8_t*)0x7fff001fef37 = v7302;
    *(uint8_t*)0x7fff001fef36 = v7303;
    *(uint8_t*)0x7fff001fef35 = v7304;
    *(uint8_t*)0x7fff001fef34 = v7305;
    *(uint8_t*)0x7fff001fef33 = v7306;
    *(uint8_t*)0x7fff001fef32 = v7307;
    *(uint8_t*)0x7fff001fef31 = v7308;
    *(uint128_t*)0x7fff001fef30 = v8302;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af72ae: mov qword ptr [rdi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t506;
    *(uint8_t*)0x7fff001feff6 = t507;
    *(uint8_t*)0x7fff001feff5 = t508;
    *(uint8_t*)0x7fff001feff4 = t509;
    *(uint8_t*)0x7fff001feff3 = t510;
    *(uint8_t*)0x7fff001feff2 = t511;
    *(uint8_t*)0x7fff001feff1 = t512;
    *(uint64_t*)0x7fff001feff0 = v8438;

    // 0x142af72b2: mov qword ptr [rdi - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t513;
    *(uint8_t*)0x7fff001fefee = t514;
    *(uint8_t*)0x7fff001fefed = t515;
    *(uint8_t*)0x7fff001fefec = t516;
    *(uint8_t*)0x7fff001fefeb = t517;
    *(uint8_t*)0x7fff001fefea = t518;
    *(uint8_t*)0x7fff001fefe9 = t519;
    *(uint64_t*)0x7fff001fefe8 = v8440;

    // 0x142af72b6: mov qword ptr [rdi - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t520;
    *(uint8_t*)0x7fff001fefe6 = t521;
    *(uint8_t*)0x7fff001fefe5 = t522;
    *(uint8_t*)0x7fff001fefe4 = t523;
    *(uint8_t*)0x7fff001fefe3 = t524;
    *(uint8_t*)0x7fff001fefe2 = t525;
    *(uint8_t*)0x7fff001fefe1 = t526;
    *(uint64_t*)0x7fff001fefe0 = v8448;

    // 0x142af72ba: mov qword ptr [rdi - 0x20], r8
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v8446;

    // 0x142af72c2: mov qword ptr [rdi - 0x28], 0xeac5f88
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0x5f;
    *(uint64_t*)0x7fff001fefd0 = 0xeac5f88;

    // 0x142af72ca: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8496;

    // 0x142af72e6: mov qword ptr [rdi - 0x60], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v8524;

    // 0x142af72f1: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8539;

    // 0x142af7302: mov qword ptr [r12 + 0x28], rdi
    *(uint8_t*)0x7fff001fedff = t534;
    *(uint8_t*)0x7fff001fedfe = t535;
    *(uint8_t*)0x7fff001fedfd = t536;
    *(uint8_t*)0x7fff001fedfc = t537;
    *(uint8_t*)0x7fff001fedfb = t538;
    *(uint8_t*)0x7fff001fedfa = t539;
    *(uint8_t*)0x7fff001fedf9 = t540;
    *(uint64_t*)0x7fff001fedf8 = v8559;

    // 0x142af7307: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v8450;

    // 0x142af7316: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0xff;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0xff;
    *(uint8_t*)0x7fff001fee52 = 0xff;
    *(uint8_t*)0x7fff001fee51 = 0xff;
    *(uint64_t*)0x7fff001fee50 = v8588;

    // 0x142af7321: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8601;

    // 0x142af7329: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v8496;

    // 0x142af7331: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fef1f = t548;
    *(uint8_t*)0x7fff001fef1e = t549;
    *(uint8_t*)0x7fff001fef1d = t550;
    *(uint8_t*)0x7fff001fef1c = t551;
    *(uint8_t*)0x7fff001fef1b = t552;
    *(uint8_t*)0x7fff001fef1a = t553;
    *(uint8_t*)0x7fff001fef19 = t554;
    *(uint64_t*)0x7fff001fef18 = v8436;

    // 0x142af7339: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef27 = t534;
    *(uint8_t*)0x7fff001fef26 = t535;
    *(uint8_t*)0x7fff001fef25 = t536;
    *(uint8_t*)0x7fff001fef24 = t537;
    *(uint8_t*)0x7fff001fef23 = t538;
    *(uint8_t*)0x7fff001fef22 = t539;
    *(uint8_t*)0x7fff001fef21 = t540;
    *(uint64_t*)0x7fff001fef20 = v8559;

    // 0x142af7341: mov qword ptr [r12 + 0x168], r8
    *(uint64_t*)0x7fff001fef38 = v8522;

    // 0x140422da2: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x42;
    *(uint8_t*)0x7fff001fedc9 = 0x2d;
    *(uint64_t*)0x7fff001fedc8 = 0x140422da7;

    // 0x140422daf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x42;
    *(uint8_t*)0x7fff001fef89 = 0x2d;
    *(uint64_t*)0x7fff001fef88 = 0x140422db3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t555;
    *(uint8_t*)0x7fff001fef86 = t556;
    *(uint8_t*)0x7fff001fef85 = t557;
    *(uint8_t*)0x7fff001fef84 = t558;
    *(uint8_t*)0x7fff001fef83 = t559;
    *(uint8_t*)0x7fff001fef82 = t560;
    *(uint8_t*)0x7fff001fef81 = t561;
    *(uint64_t*)0x7fff001fef80 = v8698;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0xff;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint8_t*)0x7fff001fef7b = 0xff;
    *(uint8_t*)0x7fff001fef7a = 0xff;
    *(uint8_t*)0x7fff001fef79 = 0xff;
    *(uint64_t*)0x7fff001fef78 = v8706;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t562;
    *(uint8_t*)0x7fff001fef76 = t563;
    *(uint8_t*)0x7fff001fef75 = t564;
    *(uint8_t*)0x7fff001fef74 = t565;
    *(uint8_t*)0x7fff001fef73 = t566;
    *(uint8_t*)0x7fff001fef72 = t567;
    *(uint8_t*)0x7fff001fef71 = t568;
    *(uint64_t*)0x7fff001fef70 = v8738;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t569;
    *(uint8_t*)0x7fff001fef6e = t570;
    *(uint8_t*)0x7fff001fef6d = t571;
    *(uint8_t*)0x7fff001fef6c = t572;
    *(uint8_t*)0x7fff001fef6b = t573;
    *(uint8_t*)0x7fff001fef6a = t574;
    *(uint8_t*)0x7fff001fef69 = t575;
    *(uint64_t*)0x7fff001fef68 = v8736;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef37 = t576;
    *(uint8_t*)0x7fff001fef36 = t577;
    *(uint8_t*)0x7fff001fef35 = t578;
    *(uint8_t*)0x7fff001fef34 = t579;
    *(uint8_t*)0x7fff001fef33 = t580;
    *(uint8_t*)0x7fff001fef32 = t581;
    *(uint8_t*)0x7fff001fef31 = t582;
    *(uint64_t*)0x7fff001fef30 = v8820;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8857;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef27 = t583;
    *(uint8_t*)0x7fff001fef26 = t584;
    *(uint8_t*)0x7fff001fef25 = t585;
    *(uint8_t*)0x7fff001fef24 = t586;
    *(uint8_t*)0x7fff001fef23 = t587;
    *(uint8_t*)0x7fff001fef22 = t588;
    *(uint8_t*)0x7fff001fef21 = t589;
    *(uint64_t*)0x7fff001fef20 = v8870;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t590;
```
