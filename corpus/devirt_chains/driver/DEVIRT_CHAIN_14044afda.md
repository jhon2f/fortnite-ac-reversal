# Devirtualized pseudocode — chain driver_14044afda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044afda` |
| seed | `0x113759ef7116a92` |
| insns_emulated | `3614` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a56` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 903 |
| raw mem_writes | 6438 |
| stmts after lifting | 2237 |
| constant-only writes before fold | 1160 |
| constant-only writes after fold  | 1160 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 547 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a58
```

## CSE common sub-expressions

```
    t1 = (v2999 + v2883)
    t2 = (v3033 - v3015)
    t3 = (v3025 + v3035)
    t4 = (v3055 - v3015)
    t5 = (v3057 - v3051)
    t6 = (v3073 + v3065)
    t7 = (v3051 + v3015)
    t8 = (v3413 * v3426)
    t9 = (v3428 + 0x600000000400)
   t10 = (v3705 ^ v3703)
   t11 = (v3707 * v3703)
   t12 = (v3718 >> 0x3c)
   t13 = (v3727 >> 0x20)
   t14 = (v3729 >> (zext<64>(extract<7:0>(v3720)) & 0x3f))
   t15 = (v3745 ^ v3743)
   t16 = (v3747 * v3743)
   t17 = (v3758 >> 0x3c)
   t18 = (v3767 >> 0x20)
   t19 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t20 = (v3736 ^ v3714)
   t21 = (v3783 * v3703)
   t22 = (v3776 ^ v3754)
   t23 = (v3794 * v3743)
   t24 = (v3807 ^ v3805)
   t25 = (v3809 * v3805)
   t26 = (v3820 >> 0x3c)
   t27 = (v3829 >> 0x20)
   t28 = (v3831 >> (zext<64>(extract<7:0>(v3822)) & 0x3f))
   t29 = (v3838 ^ v3816)
   t30 = (v3845 * v3805)
   t31 = (v3852 ^ v3801)
   t32 = (v3865 ^ v3863)
   t33 = (v3867 * v3863)
   t34 = (v3878 >> 0x3c)
   t35 = (v3887 >> 0x20)
   t36 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t37 = (v3903 ^ v3856)
   t38 = (v3896 ^ v3874)
   t39 = (v3912 * v3863)
   t40 = (v3919 ^ v3801)
   t41 = (v3930 ^ v3923)
   t42 = (v3790 ^ v3801)
   t43 = (v3972 + v3954)
   t44 = (v3932 | v3905)
   t45 = concat(0x0, ((v3994 == 1) ? 0x1 : 0x0))
   t46 = (v3701 ^ v3998)
   t47 = (v4000 * v3998)
   t48 = (v4011 >> 0x3c)
   t49 = (v4020 >> 0x20)
   t50 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t51 = (v4029 ^ v4007)
   t52 = (v4036 * v3998)
   t53 = (v4043 ^ v3801)
   t54 = concat(0x0, ((v4062 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4206)
   t56 = (v3974 * v4207)
   t57 = (v4436 - v4399)
   t58 = (v4446 + v4399)
   t59 = (v4676 - v4668)
   t60 = (v4728 + v4678)
   t61 = (v4742 - v4668)
   t62 = (v5219 - v4668)
   t63 = (v5237 + v5245)
   t64 = (v5259 - v4668)
   t65 = (v5293 + v5285)
   t66 = (v4668 + v4064)
   t67 = (v5335 + v5327)
   t68 = (v5374 * v5370)
   t69 = (v4207 * v5372)
   t70 = (v5386 * v5380)
   t71 = (v5392 * v5394)
   t72 = (v5396 + v5376)
   t73 = (v5430 ^ v2883)
   t74 = (v5471 * v5384)
   t75 = (v5473 + v5388)
   t76 = (v5477 + v5438)
   t77 = (v5438 * v5370)
   t78 = (v5487 + v5477)
   t79 = (v5384 * v5394)
   t80 = (v5388 - v5519)
   t81 = (v5523 + v5515)
   t82 = (v5499 - v5519)
   t83 = (v5485 - v5519)
   t84 = (v5507 - v5519)
   t85 = (v5519 + v5400)
   t86 = (v5697 - v5695)
   t87 = zext<?>(v5817)
   t88 = zext<?>(v5825)
   t89 = (v5901 * v3413)
   t90 = (v5956 + v5903)
   t91 = zext<?>(v5983)
   t92 = zext<?>(v5986)
   t93 = zext<?>(v5994)
   t94 = (v5830 >> 0x18)
   t95 = zext<?>(v6027)
   t96 = zext<?>(v6030)
   t97 = zext<?>(v6038)
   t98 = zext<?>(v6041)
   t99 = concat(0x0, (((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((~(v6075) & ~(v6079)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6083)
  t102 = zext<?>(v6094)
  t103 = zext<?>(v6102)
  t104 = zext<?>(v6111)
  t105 = zext<?>(v6120)
  t106 = (v6112 << 0x18)
  t107 = (v6142 >> 0x30)
  t108 = zext<?>(v6171)
  t109 = concat(0x0, (((~(v6195) & ~(v6199)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6220)
  t111 = concat(0x0, ((v6241 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v6245)
  t113 = zext<?>(v6253)
  t114 = concat(0x0, (((~(v6270) & ~(v6274)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6278)
  t116 = zext<?>(v6287)
  t117 = concat(0x0, ((v6308 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6312)
  t119 = zext<?>(v6320)
  t120 = zext<?>(v6328)
  t121 = zext<?>(v6339)
  t122 = zext<?>(v6348)
  t123 = zext<?>(v6357)
  t124 = (v6366 & v6135)
  t125 = (v6358 << 0x30)
  t126 = (v6368 | v6375)
  t127 = (v6423 - v6382)
  t128 = concat(extract<63:8>(v6446), 0x1)
  t129 = concat(extract<63:8>(v6221), 0x1)
  t130 = zext<?>(v6537)
  t131 = zext<?>(v6556)
  t132 = (v6573 * v6566)
  t133 = (v6579 + v6575)
  t134 = (v6581 * v4116)
  t135 = (v6604 * v6382)
  t136 = (v6382 - v6610)
  t137 = (v6606 - v6610)
  t138 = (v6626 - v6622)
  t139 = (v6610 + v6646)
  t140 = -(v6646)
  t141 = zext<?>(v6695)
  t142 = concat(extract<63:8>(v6696), 0xad)
  t143 = (v6844 + v3954)
  t144 = (v6856 * v6858)
  t145 = (v6846 * v6535)
  t146 = (v6868 * v6535)
  t147 = (v6874 * v6535)
  t148 = (v6535 | v6767)
  t149 = (v6887 * v6858)
  t150 = (v6900 * v6898)
  t151 = (v6902 + v6860)
  t152 = (v6894 * v6854)
  t153 = (v6937 * v6858)
  t154 = (v6939 + v6923)
  t155 = (v6929 + v6943)
  t156 = (v6973 + v6965)
  t157 = (v6983 * v6898)
  t158 = (v6989 + v6985)
  t159 = (v7073 * v3413)
  t160 = (v7084 + v5903)
  t161 = (v7142 - v6864)
  t162 = (v7152 + v7144)
  t163 = (v7166 - v6864)
  t164 = (v7176 + v7184)
  t165 = (v7206 - v7194)
  t166 = (v7226 + v7224)
  t167 = (v7194 + v4064)
  t168 = (v7252 + v7244)
  t169 = (v7285 + v6876)
  t170 = (v6876 - v7295)
  t171 = (v7307 + v7299)
  t172 = (v7329 + v7321)
  t173 = (v7367 + v7357)
  t174 = (v6870 + v2792)
  t175 = (v7381 + v7295)
  t176 = (v7429 + v7421)
  t177 = (v7431 + v5351)
  t178 = (v7615 * v7613)
  t179 = (v7621 >> 0x20)
  t180 = (v7630 >> 0x3c)
  t181 = (v7623 >> (zext<64>(extract<7:0>(v7632)) & 0x3f))
  t182 = (v7639 ^ v7617)
  t183 = (v7648 * v7613)
  t184 = (v7655 ^ v7609)
  t185 = (v7611 << 0x30)
  t186 = (v7666 | v7505)
  t187 = (v7680 * v7659)
  t188 = -(v7682)
  t189 = (v7698 * v7659)
  t190 = (v7704 ^ v7609)
  t191 = (v7706 ^ v7700)
  t192 = (v7720 * v7659)
  t193 = (v7726 - v7722)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2403)
  t258 = extract<55:48>(v2403)
  t259 = extract<47:40>(v2403)
  t260 = extract<39:32>(v2403)
  t261 = extract<31:24>(v2403)
  t262 = extract<23:16>(v2403)
  t263 = extract<15:8>(v2403)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2049)
  t272 = extract<55:48>(v2049)
  t273 = extract<47:40>(v2049)
  t274 = extract<39:32>(v2049)
  t275 = extract<31:24>(v2049)
  t276 = extract<23:16>(v2049)
  t277 = extract<15:8>(v2049)
  t278 = extract<63:56>(v2883)
  t279 = extract<55:48>(v2883)
  t280 = extract<47:40>(v2883)
  t281 = extract<39:32>(v2883)
  t282 = extract<31:24>(v2883)
  t283 = extract<23:16>(v2883)
  t284 = extract<15:8>(v2883)
  t285 = extract<63:56>(v3413)
  t286 = extract<55:48>(v3413)
  t287 = extract<47:40>(v3413)
  t288 = extract<39:32>(v3413)
  t289 = extract<31:24>(v3413)
  t290 = extract<23:16>(v3413)
  t291 = extract<15:8>(v3413)
  t292 = extract<63:56>(v3432)
  t293 = extract<55:48>(v3432)
  t294 = extract<47:40>(v3432)
  t295 = extract<39:32>(v3432)
  t296 = extract<31:24>(v3432)
  t297 = extract<23:16>(v3432)
  t298 = extract<15:8>(v3432)
  t299 = extract<63:56>(v3954)
  t300 = extract<55:48>(v3954)
  t301 = extract<47:40>(v3954)
  t302 = extract<39:32>(v3954)
  t303 = extract<31:24>(v3954)
  t304 = extract<23:16>(v3954)
  t305 = extract<15:8>(v3954)
  t306 = (v4047 - v4054)
  t307 = extract<63:56>(v4077)
  t308 = extract<55:48>(v4077)
  t309 = extract<47:40>(v4077)
  t310 = extract<39:32>(v4077)
  t311 = extract<31:24>(v4077)
  t312 = extract<23:16>(v4077)
  t313 = extract<15:8>(v4077)
  t314 = extract<63:56>(v4090)
  t315 = extract<55:48>(v4090)
  t316 = extract<47:40>(v4090)
  t317 = extract<39:32>(v4090)
  t318 = extract<31:24>(v4090)
  t319 = extract<23:16>(v4090)
  t320 = extract<15:8>(v4090)
  t321 = extract<63:56>(v4103)
  t322 = extract<55:48>(v4103)
  t323 = extract<47:40>(v4103)
  t324 = extract<39:32>(v4103)
  t325 = extract<31:24>(v4103)
  t326 = extract<23:16>(v4103)
  t327 = extract<15:8>(v4103)
  t328 = extract<63:56>(v4116)
  t329 = extract<55:48>(v4116)
  t330 = extract<47:40>(v4116)
  t331 = extract<39:32>(v4116)
  t332 = extract<31:24>(v4116)
  t333 = extract<23:16>(v4116)
  t334 = extract<15:8>(v4116)
  t335 = extract<63:56>(v4129)
  t336 = extract<55:48>(v4129)
  t337 = extract<47:40>(v4129)
  t338 = extract<39:32>(v4129)
  t339 = extract<31:24>(v4129)
  t340 = extract<23:16>(v4129)
  t341 = extract<15:8>(v4129)
  t342 = extract<63:56>(v4142)
  t343 = extract<55:48>(v4142)
  t344 = extract<47:40>(v4142)
  t345 = extract<39:32>(v4142)
  t346 = extract<31:24>(v4142)
  t347 = extract<23:16>(v4142)
  t348 = extract<15:8>(v4142)
  t349 = extract<63:56>(v4155)
  t350 = extract<55:48>(v4155)
  t351 = extract<47:40>(v4155)
  t352 = extract<39:32>(v4155)
  t353 = extract<31:24>(v4155)
  t354 = extract<23:16>(v4155)
  t355 = extract<15:8>(v4155)
  t356 = extract<63:56>(v4168)
  t357 = extract<55:48>(v4168)
  t358 = extract<47:40>(v4168)
  t359 = extract<39:32>(v4168)
  t360 = extract<31:24>(v4168)
  t361 = extract<23:16>(v4168)
  t362 = extract<15:8>(v4168)
  t363 = (extract<31:0>(v4204) & extract<31:0>(v3996))
  t364 = extract<63:56>(v4207)
  t365 = extract<55:48>(v4207)
  t366 = extract<47:40>(v4207)
  t367 = extract<39:32>(v4207)
  t368 = extract<31:24>(v4206)
  t369 = extract<23:16>(v4206)
  t370 = extract<15:8>(v4206)
  t371 = extract<63:56>(v5351)
  t372 = extract<55:48>(v5351)
  t373 = extract<47:40>(v5351)
  t374 = extract<39:32>(v5351)
  t375 = extract<31:24>(v5351)
  t376 = extract<23:16>(v5351)
  t377 = extract<15:8>(v5351)
  t378 = extract<31:0>(v5815)
  t379 = extract<63:56>(v5882)
  t380 = extract<55:48>(v5882)
  t381 = extract<47:40>(v5882)
  t382 = extract<39:32>(v5882)
  t383 = extract<31:24>(v5882)
  t384 = extract<23:16>(v5882)
  t385 = extract<15:8>(v5882)
  t386 = extract<63:56>(v5903)
  t387 = extract<55:48>(v5903)
  t388 = extract<47:40>(v5903)
  t389 = extract<39:32>(v5903)
  t390 = extract<31:24>(v5903)
  t391 = extract<23:16>(v5903)
  t392 = extract<15:8>(v5903)
  t393 = extract<63:56>(v5960)
  t394 = extract<55:48>(v5960)
  t395 = extract<47:40>(v5960)
  t396 = extract<39:32>(v5960)
  t397 = extract<31:24>(v5960)
  t398 = extract<23:16>(v5960)
  t399 = extract<15:8>(v5960)
  t400 = extract<31:0>(v5981)
  t401 = (v5983 & 0xffffff)
  t402 = (v5825 & 0xffffff)
  t403 = extract<31:0>(v6020)
  t404 = (v6027 & 0xffffff)
  t405 = (v5986 - v5994)
  t406 = -(v5994)
  t407 = (v6038 + extract<31:0>(v6064))
  t408 = (v6083 & 0xffffff)
  t409 = (v6083 - v6041)
  t410 = (v6102 - extract<31:0>(v6081))
  t411 = (0xffffff & v6111)
  t412 = extract<31:0>(v6144)
  t413 = extract<31:24>(v6144)
  t414 = extract<23:16>(v6144)
  t415 = extract<15:8>(v6144)
  t416 = extract<7:0>(v6144)
  t417 = (v6030 - v6094)
  t418 = extract<31:0>(v6064)
  t419 = (v6220 & 0xffffff)
  t420 = (extract<31:0>(v6243) & extract<31:0>(v6064))
  t421 = (v6245 | extract<31:0>(v6201))
  t422 = (v6120 - v6094)
  t423 = (v6041 + extract<31:0>(v6081))
  t424 = -(v6278)
  t425 = (v6287 & 0xffffff)
  t426 = (extract<31:0>(v6310) & extract<31:0>(v6081))
  t427 = (v6312 | extract<31:0>(v6276))
  t428 = (v6320 + v6171)
  t429 = (v6339 + v6253)
  t430 = (v6348 - v6328)
  t431 = extract<63:56>(v6463)
  t432 = extract<55:48>(v6463)
  t433 = extract<47:40>(v6463)
  t434 = extract<39:32>(v6463)
  t435 = extract<31:24>(v6463)
  t436 = extract<23:16>(v6463)
  t437 = extract<15:8>(v6463)
  t438 = extract<63:56>(v5687)
  t439 = extract<55:48>(v5687)
  t440 = extract<47:40>(v5687)
  t441 = extract<39:32>(v5687)
  t442 = extract<31:24>(v5687)
  t443 = extract<23:16>(v5687)
  t444 = extract<15:8>(v5687)
  t445 = extract<63:56>(v6487)
  t446 = extract<55:48>(v6487)
  t447 = extract<47:40>(v6487)
  t448 = extract<39:32>(v6487)
  t449 = extract<31:24>(v6487)
  t450 = extract<23:16>(v6487)
  t451 = extract<15:8>(v6487)
  t452 = extract<63:56>(v6500)
  t453 = extract<55:48>(v6500)
  t454 = extract<47:40>(v6500)
  t455 = extract<39:32>(v6500)
  t456 = extract<31:24>(v6500)
  t457 = extract<23:16>(v6500)
  t458 = extract<15:8>(v6500)
  t459 = extract<63:56>(v6446)
  t460 = extract<55:48>(v6446)
  t461 = extract<47:40>(v6446)
  t462 = extract<39:32>(v6446)
  t463 = extract<31:24>(v6446)
  t464 = extract<23:16>(v6446)
  t465 = extract<15:8>(v6446)
  t466 = (0x1 | v4206)
  t467 = (v6537 & 0x1)
  t468 = extract<63:56>(v6589)
  t469 = extract<55:48>(v6589)
  t470 = extract<47:40>(v6589)
  t471 = extract<39:32>(v6589)
  t472 = extract<31:24>(v6589)
  t473 = extract<23:16>(v6589)
  t474 = extract<15:8>(v6589)
  t475 = extract<63:56>(v6676)
  t476 = extract<55:48>(v6676)
  t477 = extract<47:40>(v6676)
  t478 = extract<39:32>(v6676)
  t479 = extract<31:24>(v6676)
  t480 = extract<23:16>(v6676)
  t481 = extract<15:8>(v6676)
  t482 = extract<31:0>(v6526)
  t483 = extract<63:56>(v7041)
  t484 = extract<55:48>(v7041)
  t485 = extract<47:40>(v7041)
  t486 = extract<39:32>(v7041)
  t487 = extract<31:24>(v7041)
  t488 = extract<23:16>(v7041)
  t489 = extract<15:8>(v7041)
  t490 = extract<63:56>(v6743)
  t491 = extract<55:48>(v6743)
  t492 = extract<47:40>(v6743)
  t493 = extract<39:32>(v6743)
  t494 = extract<31:24>(v6743)
  t495 = extract<23:16>(v6743)
  t496 = extract<15:8>(v6743)
  t497 = extract<63:56>(v7088)
  t498 = extract<55:48>(v7088)
  t499 = extract<47:40>(v7088)
  t500 = extract<39:32>(v7088)
  t501 = extract<31:24>(v7088)
  t502 = extract<23:16>(v7088)
  t503 = extract<15:8>(v7088)
  t504 = extract<63:56>(v7266)
  t505 = extract<55:48>(v7266)
  t506 = extract<47:40>(v7266)
  t507 = extract<39:32>(v7266)
  t508 = extract<31:24>(v7266)
  t509 = extract<23:16>(v7266)
  t510 = extract<15:8>(v7266)
  t511 = extract<63:56>(v7487)
  t512 = extract<55:48>(v7487)
  t513 = extract<47:40>(v7487)
  t514 = extract<39:32>(v7487)
  t515 = extract<31:24>(v7487)
  t516 = extract<23:16>(v7487)
  t517 = extract<15:8>(v7487)
  t518 = extract<63:56>(v7495)
  t519 = extract<55:48>(v7495)
  t520 = extract<47:40>(v7495)
  t521 = extract<39:32>(v7495)
  t522 = extract<31:24>(v7495)
  t523 = extract<23:16>(v7495)
  t524 = extract<15:8>(v7495)
  t525 = extract<63:56>(v7527)
  t526 = extract<55:48>(v7527)
  t527 = extract<47:40>(v7527)
  t528 = extract<39:32>(v7527)
  t529 = extract<31:24>(v7527)
  t530 = extract<23:16>(v7527)
  t531 = extract<15:8>(v7527)
  t532 = extract<63:56>(v7525)
  t533 = extract<55:48>(v7525)
  t534 = extract<47:40>(v7525)
  t535 = extract<39:32>(v7525)
  t536 = extract<31:24>(v7525)
  t537 = extract<23:16>(v7525)
  t538 = extract<15:8>(v7525)
  t539 = extract<7:0>(v7673)
  t540 = (0x2 * extract<7:0>(v7673))
  t541 = (0x3 * extract<7:0>(v7673))
  t542 = (0x4 * extract<7:0>(v7673))
  t543 = (0x5 * extract<7:0>(v7673))
  t544 = (0x6 * extract<7:0>(v7673))
  t545 = (0x7 * extract<7:0>(v7673))
  t546 = (0x8 * extract<7:0>(v7673))
  t547 = (0x9 * extract<7:0>(v7673))
  t548 = (0xa * extract<7:0>(v7673))
  t549 = (0xb * extract<7:0>(v7673))
  t550 = (0xc * extract<7:0>(v7673))
  t551 = (0xd * extract<7:0>(v7673))
  t552 = (0xe * extract<7:0>(v7673))
  t553 = (0xf * extract<7:0>(v7673))
  t554 = (0x10 * extract<7:0>(v7673))
  t555 = (0x11 * extract<7:0>(v7673))
  t556 = (0x12 * extract<7:0>(v7673))
  t557 = (0x13 * extract<7:0>(v7673))
  t558 = (0x14 * extract<7:0>(v7673))
  t559 = (0x15 * extract<7:0>(v7673))
  t560 = (0x16 * extract<7:0>(v7673))
  t561 = (0x17 * extract<7:0>(v7673))
  t562 = (0x18 * extract<7:0>(v7673))
  t563 = (0x19 * extract<7:0>(v7673))
  t564 = (0x1a * extract<7:0>(v7673))
  t565 = (0x1b * extract<7:0>(v7673))
  t566 = (0x1c * extract<7:0>(v7673))
  t567 = (0x1d * extract<7:0>(v7673))
  t568 = (0x1e * extract<7:0>(v7673))
  t569 = (0x1f * extract<7:0>(v7673))
  t570 = (0x20 * extract<7:0>(v7673))
  t571 = (0x21 * extract<7:0>(v7673))
  t572 = (0x22 * extract<7:0>(v7673))
  t573 = (0x23 * extract<7:0>(v7673))
  t574 = (0x24 * extract<7:0>(v7673))
  t575 = (0x25 * extract<7:0>(v7673))
  t576 = (0x26 * extract<7:0>(v7673))
  t577 = (0x27 * extract<7:0>(v7673))
  t578 = (0x28 * extract<7:0>(v7673))
  t579 = (0x29 * extract<7:0>(v7673))
  t580 = (0x2a * extract<7:0>(v7673))
  t581 = (0x2b * extract<7:0>(v7673))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14198f25e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a537ef: mov rbp, rsp
    rbp = v2770;

    // 0x141a537f9: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141a53801: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141a53827: mov rcx, rsi
    rcx = v2824;

    // 0x141a5382a: mov rdx, rsi
    rdx = v2824;

    // 0x141a53862: mov r10, r8
    r10 = v2879;

    // 0x141a53865: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141a538a4: or r13, r10
    r13 = v2881;

    // 0x141a538af: add r13, rax
    r13 = v2805;

    // 0x141a538d0: add rax, r8
    rax = t1;

    // 0x141a538e0: mov rcx, rdi
    rcx = v2792;

    // 0x141a538e3: sub rcx, rax
    rcx = t2;

    // 0x141a538e6: add r8, rcx
    r8 = t3;

    // 0x141a538e9: imul r8, r11
    r8 = v3043;

    // 0x141a538ed: mov rcx, rdx
    rcx = v2828;

    // 0x141a538f0: sub rcx, rax
    rcx = t4;

    // 0x141a538f3: sub rcx, r8
    rcx = t5;

    // 0x141a53900: add rsi, rcx
    rsi = t6;

    // 0x141a53903: add r8, rax
    r8 = t7;

    // 0x141a53906: mov rax, r12
    rax = v2673;

    // 0x141a5390d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a53919: add r8, rsi
    r8 = v3083;

    // 0x141a53929: mov r13, rcx
    r13 = v3104;

    // 0x141a5392f: mov r12, rdx
    r12 = v2828;

    // 0x141a53960: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;

    // 0x141a53971: mov r14, rax
    r14 = v3192;

    // 0x141a53974: xor r14, rdi
    r14 = v3194;

    // 0x141a5397b: mov rcx, r14
    rcx = v3205;

    // 0x141a53982: mov r10, r14
    r10 = v3205;

    // 0x141a539aa: mov r14, rax
    r14 = v3192;

    // 0x141a539ad: xor r14, rsi
    r14 = v3255;

    // 0x141a539b4: mov rcx, r14
    rcx = v3266;

    // 0x141a539bb: mov rdi, r14
    rdi = v3266;

    // 0x141a539e6: mov r14, rax
    r14 = v3192;

    // 0x141a539f0: xor r14, r10
    r14 = v3322;

    // 0x141a539f7: mov rcx, r14
    rcx = v3344;

    // 0x141a539fe: mov r15, r14
    r15 = v3344;

    // 0x141a53a23: mov r15, qword ptr [rbp - 0x60]
    r15 = v2673;

    // 0x141a53a27: mov r10, qword ptr [r15 + 0x120]
    r10 = v2057;

    // 0x141a53a3f: imul r10, r14
    r10 = t8;

    // 0x141a53a43: add r10, qword ptr [r15 + 0x48]
    r10 = t9;

    // 0x141a53a4b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v3149;

    // 0x141a53a5d: or rcx, rsi
    rcx = v3315;

    // 0x141a53a6e: xor rax, rsi
    rax = v3490;

    // 0x141a53a75: mov rcx, rax
    rcx = v3499;

    // 0x141a53a7c: mov r15, rax
    r15 = v3499;

    // 0x141a53aaf: imul rbx, rcx
    rbx = v3236;

    // 0x141a53ac6: mov rdi, rax
    rdi = v3608;

    // 0x141a53ad3: mov r14, r9
    r14 = v2794;

    // 0x141a53b0a: mov r15, qword ptr [rbp - 0x20]
    r15 = v2881;

    // 0x141a53b12: add rcx, rsi
    rcx = v3666;

    // 0x141a53b1c: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x141a53b20: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141a53b32: mov r10, rax
    r10 = v3701;

    // 0x141a53b35: xor r10, r9
    r10 = t10;

    // 0x141a53b38: imul r10, r9
    r10 = t11;

    // 0x141a53b3c: mov rcx, r10
    rcx = v3714;

    // 0x141a53b3f: shr rcx, 0x3c
    rcx = t12;

    // 0x141a53b43: mov rdx, r10
    rdx = v3714;

    // 0x141a53b46: shr rdx, 0x20
    rdx = t13;

    // 0x141a53b4a: shr rdx, cl
    rdx = t14;

    // 0x141a53b57: mov rbx, rax
    rbx = v3701;

    // 0x141a53b5a: xor rbx, r11
    rbx = t15;

    // 0x141a53b5d: imul rbx, r11
    rbx = t16;

    // 0x141a53b61: mov rcx, rbx
    rcx = v3754;

    // 0x141a53b64: shr rcx, 0x3c
    rcx = t17;

    // 0x141a53b68: mov rsi, rbx
    rsi = v3754;

    // 0x141a53b6b: shr rsi, 0x20
    rsi = t18;

    // 0x141a53b6f: shr rsi, cl
    rsi = t19;

    // 0x141a53b72: xor rdx, r10
    rdx = t20;

    // 0x141a53b75: imul rdx, r9
    rdx = t21;

    // 0x141a53b79: xor rsi, rbx
    rsi = t22;

    // 0x141a53b7c: imul rsi, r11
    rsi = t23;

    // 0x141a53b8a: mov r11, rax
    r11 = v3701;

    // 0x141a53b8d: xor r11, r10
    r11 = t24;

    // 0x141a53b90: imul r11, r10
    r11 = t25;

    // 0x141a53b94: mov rcx, r11
    rcx = v3816;

    // 0x141a53b97: shr rcx, 0x3c
    rcx = t26;

    // 0x141a53b9b: mov r9, r11
    r9 = v3816;

    // 0x141a53b9e: shr r9, 0x20
    r9 = t27;

    // 0x141a53ba2: shr r9, cl
    r9 = t28;

    // 0x141a53ba5: xor r9, r11
    r9 = t29;

    // 0x141a53ba8: imul r9, r10
    r9 = t30;

    // 0x141a53bac: xor r9, rsi
    r9 = t31;

    // 0x141a53bb9: mov r11, rax
    r11 = v3701;

    // 0x141a53bbc: xor r11, r10
    r11 = t32;

    // 0x141a53bbf: imul r11, r10
    r11 = t33;

    // 0x141a53bc3: mov rcx, r11
    rcx = v3874;

    // 0x141a53bc6: shr rcx, 0x3c
    rcx = t34;

    // 0x141a53bca: mov rbx, r11
    rbx = v3874;

    // 0x141a53bcd: shr rbx, 0x20
    rbx = t35;

    // 0x141a53bd1: shr rbx, cl
    rbx = t36;

    // 0x141a53bde: xor rcx, r9
    rcx = t37;

    // 0x141a53be1: xor rbx, r11
    rbx = t38;

    // 0x141a53be4: imul rbx, r10
    rbx = t39;

    // 0x141a53be8: xor rbx, rsi
    rbx = t40;

    // 0x141a53bf5: xor r9, rbx
    r9 = t41;

    // 0x141a53c03: xor rdx, rsi
    rdx = t42;

    // 0x141a53c17: add r15, rdx
    r15 = t43;

    // 0x141a53c1c: or r9, rcx
    r9 = t44;

    // 0x141a53c1f: sete bl
    rbx = t45;

    // 0x141a53c2c: xor rax, r9
    rax = t46;

    // 0x141a53c2f: imul rax, r9
    rax = t47;

    // 0x141a53c33: mov rcx, rax
    rcx = v4007;

    // 0x141a53c36: shr rcx, 0x3c
    rcx = t48;

    // 0x141a53c3a: mov r10, rax
    r10 = v4007;

    // 0x141a53c3d: shr r10, 0x20
    r10 = t49;

    // 0x141a53c41: shr r10, cl
    r10 = t50;

    // 0x141a53c44: xor r10, rax
    r10 = t51;

    // 0x141a53c47: imul r10, r9
    r10 = t52;

    // 0x141a53c4b: xor r10, rsi
    r10 = t53;

    // 0x141a53c5b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a53c66: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a53c6f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a53c78: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141a53c84: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a53c93: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141a53ca2: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141a53cb1: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141a53cc0: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141a53cd9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2978;

    // 0x141a53cf9: sete r12b
    r12 = t54;

    // 0x141a53cfd: and r12d, ebx
    r12 = t55;

    // 0x141a53d0a: mov rsi, r11
    rsi = v4200;

    // 0x141a53d0d: xor rsi, rax
    rsi = v4214;

    // 0x141a53d14: mov rcx, rsi
    rcx = v4225;

    // 0x141a53d1b: mov rdx, rsi
    rdx = v4225;

    // 0x141a53d32: mov r9, r11
    r9 = v4200;

    // 0x141a53d35: xor r9, r8
    r9 = v4261;

    // 0x141a53d3c: mov rcx, r9
    rcx = v4272;

    // 0x141a53d43: mov rsi, r9
    rsi = v4272;

    // 0x141a53d65: mov r8, r11
    r8 = v4200;

    // 0x141a53d68: xor r8, rax
    r8 = v4323;

    // 0x141a53d6f: mov rcx, r8
    rcx = v4334;

    // 0x141a53d76: mov r9, r8
    r9 = v4334;

    // 0x141a53d7d: shr r9, cl
    r9 = v4349;

    // 0x141a53da4: imul r15, r12
    r15 = t56;

    // 0x141a53db2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2913;

    // 0x141a53dc6: sub rsi, r15
    rsi = t57;

    // 0x141a53dc9: imul rsi, rax
    rsi = v4438;

    // 0x141a53de1: mov r9, r11
    r9 = v4200;

    // 0x141a53deb: xor r9, r8
    r9 = v4470;

    // 0x141a53df2: mov rcx, r9
    rcx = v4492;

    // 0x141a53df9: mov r10, r9
    r10 = v4492;

    // 0x141a53e0a: mov rcx, rdi
    rcx = v4416;

    // 0x141a53e28: mov rdi, rax
    rdi = v4575;

    // 0x141a53e38: mov r9, r11
    r9 = v4200;

    // 0x141a53e3b: xor r9, r8
    r9 = v4581;

    // 0x141a53e42: mov rcx, r9
    rcx = v4592;

    // 0x141a53e49: mov r10, r9
    r10 = v4592;

    // 0x141a53e6a: add rsi, r15
    rsi = t58;

    // 0x141a53e6d: mov rax, r10
    rax = v4650;

    // 0x141a53e70: sub rax, rsi
    rax = t59;

    // 0x141a53e7d: mov r11, qword ptr [rbp - 0x98]
    r11 = v3192;

    // 0x141a53e84: mov r10, r11
    r10 = v4688;

    // 0x141a53e87: xor r10, r9
    r10 = v4686;

    // 0x141a53e8e: mov rcx, r10
    rcx = v4699;

    // 0x141a53e95: mov r8, r10
    r8 = v4699;

    // 0x141a53ea9: add r13, rax
    r13 = t60;

    // 0x141a53eba: sub rdx, rsi
    rdx = t61;

    // 0x141a53ebd: sub rdx, r13
    rdx = v4744;

    // 0x141a53ed1: mov r10, r11
    r10 = v4688;

    // 0x141a53ed4: xor r10, r9
    r10 = v4771;

    // 0x141a53edb: mov rcx, r10
    rcx = v4782;

    // 0x141a53ee2: mov rax, r10
    rax = v4782;

    // 0x141a53f03: mov rbx, rcx
    rbx = v4831;

    // 0x141a53f17: mov r9, r11
    r9 = v4688;

    // 0x141a53f1a: xor r9, r8
    r9 = v4851;

    // 0x141a53f21: mov rcx, r9
    rcx = v4862;

    // 0x141a53f28: mov r10, r9
    r10 = v4862;

    // 0x141a53f53: mov r15, r14
    r15 = v3620;

    // 0x141a53f56: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2881;

    // 0x141a53f68: mov rcx, rbx
    rcx = v4838;

    // 0x141a53f7b: mov r9, r11
    r9 = v4688;

    // 0x141a53f7e: xor r9, r8
    r9 = v4970;

    // 0x141a53f85: mov rcx, r9
    rcx = v4981;

    // 0x141a53f8c: mov r10, r9
    r10 = v4981;

    // 0x141a53fc7: mov r10, r8
    r10 = v5061;

    // 0x141a53fd4: mov rbx, r11
    rbx = v4688;

    // 0x141a53fd7: mov r9, r11
    r9 = v4688;

    // 0x141a53fda: xor r9, r8
    r9 = v5070;

    // 0x141a53fe1: mov rcx, r9
    rcx = v5083;

    // 0x141a53fe8: mov r11, r9
    r11 = v5083;

    // 0x141a54003: mov r9, qword ptr [rbp - 0x38]
    r9 = v3560;

    // 0x141a54014: mov r8, rbx
    r8 = v5072;

    // 0x141a54017: xor r8, rax
    r8 = v5150;

    // 0x141a5401e: mov rcx, r8
    rcx = v5161;

    // 0x141a54025: mov rdi, r8
    rdi = v5161;

    // 0x141a5402c: shr rdi, cl
    rdi = v5176;

    // 0x141a5403e: mov rax, r11
    rax = v5123;

    // 0x141a54041: sub rax, rsi
    rax = t62;

    // 0x141a54044: sub rax, r13
    rax = v5221;

    // 0x141a54047: sub rax, rdx
    rax = v5229;

    // 0x141a54054: add rax, rcx
    rax = t63;

    // 0x141a5405b: mov rcx, rdi
    rcx = v5201;

    // 0x141a5405e: sub rcx, rsi
    rcx = t64;

    // 0x141a54061: sub rcx, r13
    rcx = v5261;

    // 0x141a54064: sub rcx, rdx
    rcx = v5269;

    // 0x141a54067: sub rcx, rax
    rcx = v5277;

    // 0x141a54074: add rdi, rcx
    rdi = t65;

    // 0x141a54077: add rsi, qword ptr [rbp - 0xa8]
    rsi = t66;

    // 0x141a5407e: add rsi, r13
    rsi = v5303;

    // 0x141a54081: add rsi, rdx
    rsi = v5311;

    // 0x141a54084: add rsi, rax
    rsi = v5319;

    // 0x141a54091: add rax, rsi
    rax = t67;

    // 0x141a54098: mov r14, r9
    r14 = v5143;

    // 0x141a5409b: add rax, rdi
    rax = v5337;

    // 0x141a540ac: mov rax, qword ptr [rbp - 0x40]
    rax = v4077;

    // 0x141a540b0: mov rcx, rax
    rcx = v5372;

    // 0x141a540b3: imul rcx, rdi
    rcx = t68;

    // 0x141a540b7: imul r12, rax
    r12 = t69;

    // 0x141a540bb: mov rbx, rax
    rbx = v5372;

    // 0x141a540c2: imul rax, r12
    rax = t70;

    // 0x141a540c6: mov rdx, r12
    rdx = v5380;

    // 0x141a540d3: imul rdx, r8
    rdx = t71;

    // 0x141a540d7: add rdx, rcx
    rdx = t72;

    // 0x141a540fb: xor rsi, qword ptr [rbp - 0x28]
    rsi = t73;

    // 0x141a54108: mov r9, qword ptr [rbp - 0x10]
    r9 = v4185;

    // 0x141a54113: imul r11, rbx
    r11 = t74;

    // 0x141a54117: add r11, rax
    r11 = t75;

    // 0x141a5411a: lea rcx, [r11 + rsi]
    rcx = t76;

    // 0x141a5411e: imul rsi, rdi
    rsi = t77;

    // 0x141a54130: lea r12, [r11 + r9]
    r12 = v5477;

    // 0x141a54134: add rdi, r11
    rdi = v5477;

    // 0x141a54137: add rsi, r11
    rsi = t78;

    // 0x141a5413a: imul rbx, r8
    rbx = t79;

    // 0x141a5413e: imul r12, qword ptr [rbp - 0x30]
    r12 = v5497;

    // 0x141a54143: sub rax, r12
    rax = t80;

    // 0x141a54146: add rax, rbx
    rax = t81;

    // 0x141a54149: sub rdi, r12
    rdi = t82;

    // 0x141a5414c: sub rcx, r12
    rcx = t83;

    // 0x141a5414f: sub rsi, r12
    rsi = t84;

    // 0x141a54152: add r12, rdx
    r12 = t85;

    // 0x141a54155: mov r9, qword ptr [rbp - 0x80]
    r9 = v4621;

    // 0x141a5415d: sub rcx, rdi
    rcx = v5547;

    // 0x141a54160: sub rsi, rdi
    rsi = v5555;

    // 0x141a54163: sub rax, rdi
    rax = v5531;

    // 0x141a54166: add r12, rdi
    r12 = v5563;

    // 0x141a54169: mov r15, qword ptr [rbp - 0x18]
    r15 = v4942;

    // 0x141a54171: sub rsi, rcx
    rsi = v5585;

    // 0x141a54174: sub rax, rcx
    rax = v5593;

    // 0x141a54177: add r12, rcx
    r12 = v5601;

    // 0x141a54185: sub rax, rsi
    rax = v5623;

    // 0x141a54188: add r12, rsi
    r12 = v5631;

    // 0x141a5418b: mov rcx, r14
    rcx = v5349;

    // 0x141a54196: add r12, rax
    r12 = v5662;

    // 0x141a54199: mov r8, qword ptr [rbp - 0x90]
    r8 = v4116;

    // 0x141a541a0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4090;

    // 0x141a541a4: sub rbx, r8
    rbx = t86;

    // 0x141a541a7: or rcx, r10
    rcx = v5068;

    // 0x141a541ae: mov rax, rcx
    rax = v5707;

    // 0x141a541b1: or rax, r15
    rax = v5609;

    // 0x141a541b4: mov r14, rax
    r14 = v5727;

    // 0x141a541be: mov rax, qword ptr [rbp - 0x88]
    rax = v4931;

    // 0x141a541df: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2943;

    // 0x141a541e9: mov rax, qword ptr [rbp - 0x48]
    rax = v4557;

    // 0x141a541f4: mov r11, qword ptr [rbp - 0x10]
    r11 = v4185;

    // 0x141a541fb: mov rax, qword ptr [rbp - 0xa0]
    rax = v4103;

    // 0x141a54202: or esi, eax
    rsi = t87;

    // 0x141a54204: lea r10d, [r11 + rax]
    r10 = t88;

    // 0x141a54208: mov r13, r11
    r13 = v5811;

    // 0x141a5420b: mov r11, rax
    r11 = v5815;

    // 0x141a5420e: mov eax, r10d
    rax = t88;

    // 0x141a5421c: or rdx, r14
    rdx = v5734;

    // 0x141a54223: mov rcx, rbx
    rcx = v5699;

    // 0x141a5422a: add rcx, r8
    rcx = v5695;

    // 0x141a5423b: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t89;

    // 0x141a54247: mov r8, qword ptr [rbp - 0x30]
    r8 = v4418;

    // 0x141a5424b: or r8, r15
    r8 = v5918;

    // 0x141a5424e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5707;

    // 0x141a54252: or rsi, r8
    rsi = v5920;

    // 0x141a54255: or rsi, r9
    rsi = v5929;

    // 0x141a5425c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3432;

    // 0x141a54260: imul rcx, rsi
    rcx = v5954;

    // 0x141a54264: add rcx, rdx
    rcx = t90;

    // 0x141a54270: mov rdx, r11
    rdx = v5830;

    // 0x141a54273: mov edi, edx
    rdi = t91;

    // 0x141a54275: and edi, ecx
    rdi = t92;

    // 0x141a54277: and eax, ecx
    rax = t93;

    // 0x141a5427c: mov rbx, r13
    rbx = v5828;

    // 0x141a54283: mov r13, r11
    r13 = v5830;

    // 0x141a54286: shr r11, 0x18
    r11 = t94;

    // 0x141a5428a: mov r15d, r11d
    r15 = t95;

    // 0x141a5428d: and r15d, ecx
    r15 = t96;

    // 0x141a54290: lea r14d, [rbx + r11]
    r14 = t97;

    // 0x141a54294: or r11d, ebx
    r11 = t98;

    // 0x141a5429b: seta dl
    rdx = t99;

    // 0x141a542a4: seta r9b
    r9 = t100;

    // 0x141a542a8: add r14d, edx
    r14 = t101;

    // 0x141a542ab: mov esi, r14d
    rsi = t101;

    // 0x141a542ae: and esi, ecx
    rsi = t102;

    // 0x141a542b0: sub r14d, r11d
    r14 = t103;

    // 0x141a542b3: sub r14d, r9d
    r14 = t104;

    // 0x141a542b6: and ecx, r14d
    rcx = t105;

    // 0x141a542b9: shl r14, 0x18
    r14 = t106;

    // 0x141a542bd: or r10, r14
    r10 = v6128;

    // 0x141a542c0: mov rdi, r13
    rdi = v6018;

    // 0x141a542c3: shr rdi, 0x30
    rdi = t107;

    // 0x141a542c7: mov rax, qword ptr [rbp - 0x10]
    rax = v4185;

    // 0x141a542d3: or eax, edi
    rax = t108;

    // 0x141a542dd: seta al
    rax = t109;

    // 0x141a542e0: mov r15, qword ptr [rbp - 0x138]
    r15 = v3455;

    // 0x141a542e7: mov r13, qword ptr [rbp - 0x128]
    r13 = v3680;

    // 0x141a542ee: mov r14, qword ptr [rbp - 0x118]
    r14 = v3939;

    // 0x141a542f9: add ebx, edx
    rbx = t110;

    // 0x141a54304: sete r15b
    r15 = t111;

    // 0x141a54308: and r15d, edx
    r15 = t112;

    // 0x141a5430b: or r15d, eax
    r15 = t113;

    // 0x141a54312: seta al
    rax = t114;

    // 0x141a54315: add r11d, r9d
    r11 = t115;

    // 0x141a54318: neg r11d
    r11 = t116;

    // 0x141a54324: sete cl
    rcx = t117;

    // 0x141a54327: and ecx, r9d
    rcx = t118;

    // 0x141a5432a: or ecx, eax
    rcx = t119;

    // 0x141a5432c: add ecx, dword ptr [rbp - 0x74]
    rcx = t120;

    // 0x141a5432f: mov rax, qword ptr [rbp - 0x10]
    rax = v6153;

    // 0x141a54333: add eax, edi
    rax = t121;

    // 0x141a54335: add eax, r15d
    rax = t122;

    // 0x141a54338: sub eax, ecx
    rax = t123;

    // 0x141a54344: and rcx, r10
    rcx = t124;

    // 0x141a54347: shl rax, 0x30
    rax = t125;

    // 0x141a5434b: or rcx, rax
    rcx = t126;

    // 0x141a5434e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5771;

    // 0x141a54355: or rax, qword ptr [rbp - 0xb8]
    rax = v2943;

    // 0x141a5435c: or rax, qword ptr [rbp - 0x18]
    rax = v4942;

    // 0x141a54360: or rax, qword ptr [rbp - 0x28]
    rax = v5707;

    // 0x141a54364: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4621;

    // 0x141a54368: or rax, rdx
    rax = v6412;

    // 0x141a5436b: mov rsi, rax
    rsi = v6414;

    // 0x141a5436e: mov rax, qword ptr [rbp - 0xa0]
    rax = v4103;

    // 0x141a54375: sub rax, rcx
    rax = t127;

    // 0x141a5437c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5037;

    // 0x141a5438a: add rax, rcx
    rax = v6382;

    // 0x141a54394: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x141a54398: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5351;

    // 0x141a543a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5882;

    // 0x141a543ac: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5960;

    // 0x141a543b8: setne al
    rax = t128;

    // 0x141a543bb: mov bl, byte ptr [rbp - 1]
    rbx = t129;

    // 0x141a543be: or al, bl
    rax = t128;

    // 0x141a543c0: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4207;

    // 0x141a543c7: or r8d, r9d
    r8 = t130;

    // 0x141a543ca: or r8d, edx
    r8 = t130;

    // 0x141a543cd: mov r12, rdx
    r12 = v6412;

    // 0x141a543d3: and r8d, eax
    r8 = t131;

    // 0x141a543d6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5349;

    // 0x141a543da: or r8d, edi
    r8 = t131;

    // 0x141a543e7: imul rdx, r8
    rdx = t132;

    // 0x141a543f5: add rsi, rdx
    rsi = t133;

    // 0x141a543f8: imul rsi, qword ptr [rbp - 0x90]
    rsi = t134;

    // 0x141a54411: imul rdx, rcx
    rdx = t135;

    // 0x141a54415: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4129;

    // 0x141a5441c: sub rcx, rsi
    rcx = t136;

    // 0x141a5441f: mov r8, qword ptr [rbp - 0x30]
    r8 = v4418;

    // 0x141a54423: imul rcx, r8
    rcx = v6612;

    // 0x141a54427: sub rdx, rsi
    rdx = t137;

    // 0x141a5442a: sub rdx, rcx
    rdx = t138;

    // 0x141a54431: add rdx, rcx
    rdx = v6622;

    // 0x141a54434: add rsi, rdx
    rsi = t139;

    // 0x141a54437: neg rdx
    rdx = t140;

    // 0x141a5443a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5727;

    // 0x141a54445: add rdx, rsi
    rdx = v6654;

    // 0x141a5444f: mov ecx, ebx
    rcx = t141;

    // 0x141a54451: or cl, byte ptr [rbp - 0xe0]
    rcx = t142;

    // 0x141a54459: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3192;

    // 0x141a54460: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4155;

    // 0x141a54467: sub rcx, rdx
    rcx = v6714;

    // 0x141a5446d: or rax, rdi
    rax = v6724;

    // 0x141a54470: imul rax, rcx
    rax = v6716;

    // 0x141a54482: add rax, rdx
    rax = v6733;

    // 0x141a54485: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4200;

    // 0x141a5448c: sub rdx, rdi
    rdx = v6712;

    // 0x141a5448f: mov rsi, rdx
    rsi = v6753;

    // 0x141a54496: mov rbx, r8
    rbx = v6620;

    // 0x141a54499: sub rcx, rdi
    rcx = v6739;

    // 0x141a5449c: sub rcx, rsi
    rcx = v6769;

    // 0x141a5449f: sub rdx, rsi
    rdx = v6753;

    // 0x141a544a2: add rsi, rdi
    rsi = v6751;

    // 0x141a544a9: add rsi, rcx
    rsi = v6801;

    // 0x141a544ac: sub rdx, rcx
    rdx = v6785;

    // 0x141a544b3: add rdx, rsi
    rdx = v6805;

    // 0x141a544c7: add rdx, qword ptr [rbp - 0x150]
    rdx = t143;

    // 0x141a544dc: mov r15, qword ptr [rbp - 0x148]
    r15 = v4142;

    // 0x141a544e3: imul r8, r15
    r8 = t144;

    // 0x141a544e7: imul rdx, r9
    rdx = t145;

    // 0x141a544f5: imul rcx, r9
    rcx = t146;

    // 0x141a54503: imul rsi, r9
    rsi = t147;

    // 0x141a54507: or r9, rbx
    r9 = t148;

    // 0x141a5450a: or r9, r12
    r9 = v6880;

    // 0x141a5450d: imul r9, r15
    r9 = t149;

    // 0x141a5451b: mov r11, r9
    r11 = v6894;

    // 0x141a5451e: imul r11, r10
    r11 = t150;

    // 0x141a54522: add r11, r8
    r11 = t151;

    // 0x141a54536: imul r9, rdi
    r9 = t152;

    // 0x141a5454b: imul r8, r15
    r8 = t153;

    // 0x141a5454f: add r8, r9
    r8 = t154;

    // 0x141a54552: add rdi, r8
    rdi = t155;

    // 0x141a54555: mov r14, qword ptr [rbp - 0x18]
    r14 = v4942;

    // 0x141a5455d: sub r8, rdi
    r8 = v6943;

    // 0x141a5456a: add rbx, r8
    rbx = t156;

    // 0x141a5456d: mov r8, r15
    r8 = v6858;

    // 0x141a54570: imul r8, r10
    r8 = t157;

    // 0x141a54574: sub r9, rdi
    r9 = v6923;

    // 0x141a54577: add r9, r8
    r9 = t158;

    // 0x141a5457a: add rdi, r11
    rdi = v6906;

    // 0x141a5457d: mov r11, qword ptr [rbp - 0x108]
    r11 = v5068;

    // 0x141a54588: sub r9, rbx
    r9 = v6997;

    // 0x141a5458b: add rdi, rbx
    rdi = v7005;

    // 0x141a5458e: mov r10, qword ptr [rbp - 0x38]
    r10 = v5349;

    // 0x141a54596: add rdi, r9
    rdi = v7027;

    // 0x141a545b4: imul rax, qword ptr [rbp - 0xc0]
    rax = t159;

    // 0x141a545bc: imul rax, qword ptr [rbp - 0x40]
    rax = v7080;

    // 0x141a545c1: add rax, qword ptr [rbp - 0x48]
    rax = t160;

    // 0x141a545cc: mov rax, qword ptr [rbp - 0x158]
    rax = v4168;

    // 0x141a545d3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4200;

    // 0x141a545da: sub rax, rdi
    rax = v7107;

    // 0x141a545e2: add rax, rdi
    rax = v7109;

    // 0x141a545ec: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4650;

    // 0x141a545f3: sub rdi, rdx
    rdi = t161;

    // 0x141a54600: add rax, rdi
    rax = t162;

    // 0x141a54607: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5123;

    // 0x141a5460e: sub rdi, rdx
    rdi = t163;

    // 0x141a54611: sub rdi, rax
    rdi = v7168;

    // 0x141a5461e: add rdi, r8
    rdi = t164;

    // 0x141a54621: add rax, rdx
    rax = v6864;

    // 0x141a54628: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5201;

    // 0x141a5462c: sub rdx, rax
    rdx = t165;

    // 0x141a5462f: sub rdx, rdi
    rdx = v7208;

    // 0x141a54632: mov r8, rdx
    r8 = v7216;

    // 0x141a5463f: add rdx, r8
    rdx = t166;

    // 0x141a54642: add rax, qword ptr [rbp - 0xa8]
    rax = t167;

    // 0x141a54649: add rax, rdi
    rax = v7236;

    // 0x141a54656: add rdi, rax
    rdi = t168;

    // 0x141a5465d: add rdi, rdx
    rdi = v7254;

    // 0x141a54671: add rax, rsi
    rax = t169;

    // 0x141a54674: imul rax, qword ptr [rbp - 0x30]
    rax = v7287;

    // 0x141a54679: sub rsi, rax
    rsi = t170;

    // 0x141a54686: add rdx, rsi
    rdx = t171;

    // 0x141a5468d: sub rsi, rdx
    rsi = v7299;

    // 0x141a5469a: add rdi, rsi
    rdi = t172;

    // 0x141a546a1: sub rsi, rdi
    rsi = v7321;

    // 0x141a546a4: mov r8, r11
    r8 = v7013;

    // 0x141a546ab: sub rsi, r8
    rsi = v7343;

    // 0x141a546ae: mov r9, r8
    r9 = v7353;

    // 0x141a546bb: add r8, rsi
    r8 = t173;

    // 0x141a546c2: add rcx, qword ptr [rbp - 0xc8]
    rcx = t174;

    // 0x141a546c9: add rcx, rax
    rcx = t175;

    // 0x141a546cc: add rcx, rdx
    rcx = v7389;

    // 0x141a546cf: add rcx, rdi
    rcx = v7397;

    // 0x141a546d2: add rcx, r9
    rcx = v7405;

    // 0x141a546d5: add rcx, r8
    rcx = v7413;

    // 0x141a546e2: add rax, rcx
    rax = t176;

    // 0x141a546e5: add rax, qword ptr [rbp - 0x20]
    rax = t177;

    // 0x141a546e9: mov r12, r13
    r12 = v6461;

    // 0x141a546f3: pop rbp
    rbp = v2057;

    // 0x1403d172a: mov rsp, r12
    rsp = v7447;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6487;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6500;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6446;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6589;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6676;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6825;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7041;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6743;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7088;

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
    rdx = v7123;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7481;

    // 0x14014ff7b: mov rax, rcx
    rax = v7475;

    // 0x14014ff88: mov r10, rsi
    r10 = v7609;

    // 0x14014ff8b: imul r10, r8
    r10 = t178;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7617;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t179;

    // 0x14014ff96: mov rcx, r10
    rcx = v7617;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t180;

    // 0x14014ff9d: shr rbx, cl
    rbx = t181;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7531;

    // 0x14014ffa3: xor rbx, r10
    rbx = t182;

    // 0x14014ffa6: imul rbx, r8
    rbx = t183;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t184;

    // 0x14014ffad: shl rax, 0x30
    rax = t185;

    // 0x14014ffb1: or rax, r9
    rax = t186;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t187;

    // 0x14014ffc9: neg rcx
    rcx = t188;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t189;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t190;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t191;

    // 0x14014fff8: imul rdx, rbx
    rdx = t192;

    // 0x140150003: sub r9, rdx
    r9 = t193;

    // 0x140150006: mov rdx, rax
    rdx = v7673;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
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
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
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
    *(uint8_t*)0x7fff001feecf = t215;
    *(uint8_t*)0x7fff001feece = t216;
    *(uint8_t*)0x7fff001feecd = t217;
    *(uint8_t*)0x7fff001feecc = t218;
    *(uint8_t*)0x7fff001feecb = t219;
    *(uint8_t*)0x7fff001feeca = t220;
    *(uint8_t*)0x7fff001feec9 = t221;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001fef2f = t229;
    *(uint8_t*)0x7fff001fef2e = t230;
    *(uint8_t*)0x7fff001fef2d = t231;
    *(uint8_t*)0x7fff001fef2c = t232;
    *(uint8_t*)0x7fff001fef2b = t233;
    *(uint8_t*)0x7fff001fef2a = t234;
    *(uint8_t*)0x7fff001fef29 = t235;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t236;
    *(uint8_t*)0x7fff001fef3e = t237;
    *(uint8_t*)0x7fff001fef3d = t238;
    *(uint8_t*)0x7fff001fef3c = t239;
    *(uint8_t*)0x7fff001fef3b = t240;
    *(uint8_t*)0x7fff001fef3a = t241;
    *(uint8_t*)0x7fff001fef39 = t242;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t243;
    *(uint8_t*)0x7fff001fef46 = t244;
    *(uint8_t*)0x7fff001fef45 = t245;
    *(uint8_t*)0x7fff001fef44 = t246;
    *(uint8_t*)0x7fff001fef43 = t247;
    *(uint8_t*)0x7fff001fef42 = t248;
    *(uint8_t*)0x7fff001fef41 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef97 = t257;
    *(uint8_t*)0x7fff001fef96 = t258;
    *(uint8_t*)0x7fff001fef95 = t259;
    *(uint8_t*)0x7fff001fef94 = t260;
    *(uint8_t*)0x7fff001fef93 = t261;
    *(uint8_t*)0x7fff001fef92 = t262;
    *(uint8_t*)0x7fff001fef91 = t263;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t264;
    *(uint8_t*)0x7fff001fef9e = t265;
    *(uint8_t*)0x7fff001fef9d = t266;
    *(uint8_t*)0x7fff001fef9c = t267;
    *(uint8_t*)0x7fff001fef9b = t268;
    *(uint8_t*)0x7fff001fef9a = t269;
    *(uint8_t*)0x7fff001fef99 = t270;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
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

    // 0x14044aff1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14198f26f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14198f280: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a537ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a53819: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141a53847: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe27e7e68e28c1d1;

    // 0x141a5384a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141a5385b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe27e7e68e28c1d2;

    // 0x141a5386d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x141a5387e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f514b312aa0f900;

    // 0x141a53885: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x141a53896: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f514b312aa0f8ff;

    // 0x141a5389d: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2943;

    // 0x141a538a7: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2881;

    // 0x141a538b2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2978;

    // 0x141a53909: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141a539e9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3192;

    // 0x141a53a12: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3302;

    // 0x141a53a2e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t285;
    *(uint8_t*)0x7fff001fed76 = t286;
    *(uint8_t*)0x7fff001fed75 = t287;
    *(uint8_t*)0x7fff001fed74 = t288;
    *(uint8_t*)0x7fff001fed73 = t289;
    *(uint8_t*)0x7fff001fed72 = t290;
    *(uint8_t*)0x7fff001fed71 = t291;
    *(uint64_t*)0x7fff001fed70 = v3413;

    // 0x141a53a47: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t292;
    *(uint8_t*)0x7fff001fedc6 = t293;
    *(uint8_t*)0x7fff001fedc5 = t294;
    *(uint8_t*)0x7fff001fedc4 = t295;
    *(uint8_t*)0x7fff001fedc3 = t296;
    *(uint8_t*)0x7fff001fedc2 = t297;
    *(uint8_t*)0x7fff001fedc1 = t298;
    *(uint64_t*)0x7fff001fedc0 = v3432;

    // 0x141a53a53: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3455;

    // 0x141a53a9a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a53aa8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3560;

    // 0x141a53b15: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v3680;

    // 0x141a53bfc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3939;

    // 0x141a53c06: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t299;
    *(uint8_t*)0x7fff001fece6 = t300;
    *(uint8_t*)0x7fff001fece5 = t301;
    *(uint8_t*)0x7fff001fece4 = t302;
    *(uint8_t*)0x7fff001fece3 = t303;
    *(uint8_t*)0x7fff001fece2 = t304;
    *(uint8_t*)0x7fff001fece1 = t305;
    *(uint64_t*)0x7fff001fece0 = v3954;

    // 0x141a53c58: cmp r10, rax
    *(bytes<0>*)<sym> = t306;

    // 0x141a53c5f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xb0;
    *(uint8_t*)0x7fff001fed8d = 0x3b;
    *(uint8_t*)0x7fff001fed8c = 0x92;
    *(uint8_t*)0x7fff001fed8b = 0xe9;
    *(uint8_t*)0x7fff001fed8a = 0x98;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v4064;

    // 0x141a53c6b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t307;
    *(uint8_t*)0x7fff001fedf6 = t308;
    *(uint8_t*)0x7fff001fedf5 = t309;
    *(uint8_t*)0x7fff001fedf4 = t310;
    *(uint8_t*)0x7fff001fedf3 = t311;
    *(uint8_t*)0x7fff001fedf2 = t312;
    *(uint8_t*)0x7fff001fedf1 = t313;
    *(uint64_t*)0x7fff001fedf0 = v4077;

    // 0x141a53c74: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t314;
    *(uint8_t*)0x7fff001fedce = t315;
    *(uint8_t*)0x7fff001fedcd = t316;
    *(uint8_t*)0x7fff001fedcc = t317;
    *(uint8_t*)0x7fff001fedcb = t318;
    *(uint8_t*)0x7fff001fedca = t319;
    *(uint8_t*)0x7fff001fedc9 = t320;
    *(uint64_t*)0x7fff001fedc8 = v4090;

    // 0x141a53c7d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t321;
    *(uint8_t*)0x7fff001fed96 = t322;
    *(uint8_t*)0x7fff001fed95 = t323;
    *(uint8_t*)0x7fff001fed94 = t324;
    *(uint8_t*)0x7fff001fed93 = t325;
    *(uint8_t*)0x7fff001fed92 = t326;
    *(uint8_t*)0x7fff001fed91 = t327;
    *(uint64_t*)0x7fff001fed90 = v4103;

    // 0x141a53c8c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v4116;

    // 0x141a53c9b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v4129;

    // 0x141a53caa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t342;
    *(uint8_t*)0x7fff001fecee = t343;
    *(uint8_t*)0x7fff001feced = t344;
    *(uint8_t*)0x7fff001fecec = t345;
    *(uint8_t*)0x7fff001feceb = t346;
    *(uint8_t*)0x7fff001fecea = t347;
    *(uint8_t*)0x7fff001fece9 = t348;
    *(uint64_t*)0x7fff001fece8 = v4142;

    // 0x141a53cb9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t349;
    *(uint8_t*)0x7fff001fecf6 = t350;
    *(uint8_t*)0x7fff001fecf5 = t351;
    *(uint8_t*)0x7fff001fecf4 = t352;
    *(uint8_t*)0x7fff001fecf3 = t353;
    *(uint8_t*)0x7fff001fecf2 = t354;
    *(uint8_t*)0x7fff001fecf1 = t355;
    *(uint64_t*)0x7fff001fecf0 = v4155;

    // 0x141a53cc8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t356;
    *(uint8_t*)0x7fff001fecde = t357;
    *(uint8_t*)0x7fff001fecdd = t358;
    *(uint8_t*)0x7fff001fecdc = t359;
    *(uint8_t*)0x7fff001fecdb = t360;
    *(uint8_t*)0x7fff001fecda = t361;
    *(uint8_t*)0x7fff001fecd9 = t362;
    *(uint64_t*)0x7fff001fecd8 = v4168;

    // 0x141a53ce1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4185;

    // 0x141a53cfd: and r12d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x141a53da8: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t364;
    *(uint8_t*)0x7fff001fed4e = t365;
    *(uint8_t*)0x7fff001fed4d = t366;
    *(uint8_t*)0x7fff001fed4c = t367;
    *(uint8_t*)0x7fff001fed4b = t368;
    *(uint8_t*)0x7fff001fed4a = t369;
    *(uint8_t*)0x7fff001fed49 = t370;
    *(uint64_t*)0x7fff001fed48 = v4207;

    // 0x141a53db8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4418;

    // 0x141a53dd0: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4450;

    // 0x141a53de4: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4200;

    // 0x141a53e21: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x141a53e55: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4621;

    // 0x141a53e63: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xc0;
    *(uint8_t*)0x7fff001fed06 = 0xfa;
    *(uint8_t*)0x7fff001fed05 = 0x83;
    *(uint8_t*)0x7fff001fed04 = 0x67;
    *(uint8_t*)0x7fff001fed03 = 0x7b;
    *(uint8_t*)0x7fff001fed02 = 0xf9;
    *(uint8_t*)0x7fff001fed01 = 0xe9;
    *(uint64_t*)0x7fff001fed00 = v4650;

    // 0x141a53f06: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x1f;
    *(uint8_t*)0x7fff001fed3e = 0xd8;
    *(uint8_t*)0x7fff001fed3d = 0x1f;
    *(uint8_t*)0x7fff001fed3c = 0x2a;
    *(uint8_t*)0x7fff001fed3b = 0x9f;
    *(uint8_t*)0x7fff001fed3a = 0xb4;
    *(uint8_t*)0x7fff001fed39 = 0x7f;
    *(uint64_t*)0x7fff001fed38 = v4831;

    // 0x141a53f49: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x7f;
    *(uint8_t*)0x7fff001fed36 = 0x91;
    *(uint8_t*)0x7fff001fed35 = 0x8e;
    *(uint8_t*)0x7fff001fed34 = 0x43;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0xb1;
    *(uint8_t*)0x7fff001fed31 = 0x71;
    *(uint64_t*)0x7fff001fed30 = v4911;

    // 0x141a53f60: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4942;

    // 0x141a53fb0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x32;
    *(uint8_t*)0x7fff001fed46 = 0x30;
    *(uint8_t*)0x7fff001fed45 = 0x9c;
    *(uint8_t*)0x7fff001fed44 = 0x5b;
    *(uint8_t*)0x7fff001fed43 = 0x12;
    *(uint8_t*)0x7fff001fed42 = 0x41;
    *(uint8_t*)0x7fff001fed41 = 0x6e;
    *(uint64_t*)0x7fff001fed40 = v5037;

    // 0x141a53ffc: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xab;
    *(uint8_t*)0x7fff001fed26 = 0x4c;
    *(uint8_t*)0x7fff001fed25 = 0xc6;
    *(uint8_t*)0x7fff001fed24 = 0xc6;
    *(uint8_t*)0x7fff001fed23 = 0x9a;
    *(uint8_t*)0x7fff001fed22 = 0xa5;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v5123;

    // 0x141a5403a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xc4;
    *(uint8_t*)0x7fff001fedde = 0xdd;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0xbb;
    *(uint8_t*)0x7fff001fedd9 = 0x74;
    *(uint64_t*)0x7fff001fedd8 = v5201;

    // 0x141a5409e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t371;
    *(uint8_t*)0x7fff001fee16 = t372;
    *(uint8_t*)0x7fff001fee15 = t373;
    *(uint8_t*)0x7fff001fee14 = t374;
    *(uint8_t*)0x7fff001fee13 = t375;
    *(uint8_t*)0x7fff001fee12 = t376;
    *(uint8_t*)0x7fff001fee11 = t377;
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x141a540e4: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x2b;
    *(uint8_t*)0x7fff001fedad = 0x76;
    *(uint8_t*)0x7fff001fedac = 0xda;
    *(uint8_t*)0x7fff001fedab = 0x85;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x8b;
    *(uint64_t*)0x7fff001feda8 = v4931;

    // 0x141a5417a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5068;

    // 0x141a5418e: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5349;

    // 0x141a541aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5707;

    // 0x141a541b7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5727;

    // 0x141a541ca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5756;

    // 0x141a541d6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5771;

    // 0x141a54202: or esi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x141a54204: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t378;

    // 0x141a5421f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5858;

    // 0x141a5422d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v5882;

    // 0x141a54243: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t386;
    *(uint8_t*)0x7fff001fedee = t387;
    *(uint8_t*)0x7fff001feded = t388;
    *(uint8_t*)0x7fff001fedec = t389;
    *(uint8_t*)0x7fff001fedeb = t390;
    *(uint8_t*)0x7fff001fedea = t391;
    *(uint8_t*)0x7fff001fede9 = t392;
    *(uint64_t*)0x7fff001fede8 = v5903;

    // 0x141a54258: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5936;

    // 0x141a54267: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v5960;

    // 0x141a54273: mov edi, edx
    *(bytes<0>*)<sym> = t400;

    // 0x141a54275: and edi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x141a54277: and eax, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x141a5428a: mov r15d, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x141a5428d: and r15d, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x141a54290: lea r14d, [rbx + r11]
    *(bytes<0>*)<sym> = t403;

    // 0x141a54294: or r11d, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x141a54299: cmp edi, eax
    *(bytes<0>*)<sym> = t405;

    // 0x141a542a1: cmp r10d, eax
    *(bytes<0>*)<sym> = t406;

    // 0x141a542a8: add r14d, edx
    *(bytes<0>*)<sym> = t407;

    // 0x141a542ae: and esi, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x141a542b0: sub r14d, r11d
    *(bytes<0>*)<sym> = t409;

    // 0x141a542b3: sub r14d, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x141a542b6: and ecx, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x141a542cf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6153;

    // 0x141a542d3: or eax, edi
    *(bytes<0>*)<sym> = t412;

    // 0x141a542d5: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint32_t*)0x7fff001fedbc = v6171;

    // 0x141a542da: cmp r15d, esi
    *(bytes<0>*)<sym> = t417;

    // 0x141a542f5: mov qword ptr [r14 + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6205;

    // 0x141a542f9: add ebx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x141a542fe: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t419;

    // 0x141a54308: and r15d, edx
    *(bytes<0>*)<sym> = t420;

    // 0x141a5430b: or r15d, eax
    *(bytes<0>*)<sym> = t421;

    // 0x141a54310: cmp ecx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x141a54315: add r11d, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x141a54318: neg r11d
    *(bytes<0>*)<sym> = t424;

    // 0x141a5431d: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t425;

    // 0x141a54327: and ecx, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x141a5432a: or ecx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x141a5432c: add ecx, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t428;

    // 0x141a54333: add eax, edi
    *(bytes<0>*)<sym> = t412;

    // 0x141a54335: add eax, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x141a54338: sub eax, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x141a5439c: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t431;
    *(uint8_t*)0x7fff001fee46 = t432;
    *(uint8_t*)0x7fff001fee45 = t433;
    *(uint8_t*)0x7fff001fee44 = t434;
    *(uint8_t*)0x7fff001fee43 = t435;
    *(uint8_t*)0x7fff001fee42 = t436;
    *(uint8_t*)0x7fff001fee41 = t437;
    *(uint64_t*)0x7fff001fee40 = v6463;

    // 0x141a543a0: mov qword ptr [r13 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v5687;

    // 0x141a543a8: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
    *(uint64_t*)0x7fff001fee70 = v6487;

    // 0x141a543b0: mov qword ptr [r13 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t452;
    *(uint8_t*)0x7fff001fee8e = t453;
    *(uint8_t*)0x7fff001fee8d = t454;
    *(uint8_t*)0x7fff001fee8c = t455;
    *(uint8_t*)0x7fff001fee8b = t456;
    *(uint8_t*)0x7fff001fee8a = t457;
    *(uint8_t*)0x7fff001fee89 = t458;
    *(uint64_t*)0x7fff001fee88 = v6500;

    // 0x141a543b4: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v6446;

    // 0x141a543c7: or r8d, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x141a543d3: and r8d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x141a54400: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v6589;

    // 0x141a54448: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t475;
    *(uint8_t*)0x7fff001fef2e = t476;
    *(uint8_t*)0x7fff001fef2d = t477;
    *(uint8_t*)0x7fff001fef2c = t478;
    *(uint8_t*)0x7fff001fef2b = t479;
    *(uint8_t*)0x7fff001fef2a = t480;
    *(uint8_t*)0x7fff001fef29 = t481;
    *(uint64_t*)0x7fff001fef28 = v6676;

    // 0x141a5444f: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x141a544b6: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6825;

    // 0x141a54599: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v7041;

    // 0x141a545a0: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
    *(uint64_t*)0x7fff001fef40 = v6743;

    // 0x141a545c5: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
    *(uint64_t*)0x7fff001fef60 = v7088;

    // 0x141a545e5: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7123;

    // 0x141a54660: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t504;
    *(uint8_t*)0x7fff001fefde = t505;
    *(uint8_t*)0x7fff001fefdd = t506;
    *(uint8_t*)0x7fff001fefdc = t507;
    *(uint8_t*)0x7fff001fefdb = t508;
    *(uint8_t*)0x7fff001fefda = t509;
    *(uint8_t*)0x7fff001fefd9 = t510;
    *(uint64_t*)0x7fff001fefd8 = v7266;

    // 0x1403d172d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1732;

    // 0x1403d173a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403d173e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t511;
    *(uint8_t*)0x7fff001feff6 = t512;
    *(uint8_t*)0x7fff001feff5 = t513;
    *(uint8_t*)0x7fff001feff4 = t514;
    *(uint8_t*)0x7fff001feff3 = t515;
    *(uint8_t*)0x7fff001feff2 = t516;
    *(uint8_t*)0x7fff001feff1 = t517;
    *(uint64_t*)0x7fff001feff0 = v7487;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t518;
    *(uint8_t*)0x7fff001fefee = t519;
    *(uint8_t*)0x7fff001fefed = t520;
    *(uint8_t*)0x7fff001fefec = t521;
    *(uint8_t*)0x7fff001fefeb = t522;
    *(uint8_t*)0x7fff001fefea = t523;
    *(uint8_t*)0x7fff001fefe9 = t524;
    *(uint64_t*)0x7fff001fefe8 = v7495;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint8_t*)0x7fff001fefe3 = t529;
    *(uint8_t*)0x7fff001fefe2 = t530;
    *(uint8_t*)0x7fff001fefe1 = t531;
    *(uint64_t*)0x7fff001fefe0 = v7527;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t532;
    *(uint8_t*)0x7fff001fefde = t533;
    *(uint8_t*)0x7fff001fefdd = t534;
    *(uint8_t*)0x7fff001fefdc = t535;
    *(uint8_t*)0x7fff001fefdb = t536;
    *(uint8_t*)0x7fff001fefda = t537;
    *(uint8_t*)0x7fff001fefd9 = t538;
    *(uint64_t*)0x7fff001fefd8 = v7525;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;
```
