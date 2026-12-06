# Devirtualized pseudocode — chain driver_1403f0e6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0e6c` |
| seed | `0xf14f6682017f6cb0` |
| insns_emulated | `3662` |
| expected_insns | `2318` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25922` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 6252 |
| stmts after lifting | 2536 |
| constant-only writes before fold | 1414 |
| constant-only writes after fold  | 1414 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 768 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25924
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3387 ^ v3385)
    t3 = (v3389 * v3385)
    t4 = (v3400 >> 0x3c)
    t5 = (v3409 >> 0x20)
    t6 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
    t7 = (v3418 ^ v3396)
    t8 = (v3425 * v3385)
    t9 = (v3438 ^ v3436)
   t10 = (v3440 * v3436)
   t11 = (v3451 >> 0x3c)
   t12 = (v3460 >> 0x20)
   t13 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t14 = (v3469 ^ v3447)
   t15 = (v3476 * v3436)
   t16 = (v3483 ^ v3432)
   t17 = (v3514 ^ v3507)
   t18 = concat(0x0, ((v3528 == 0) ? 0x1 : 0x0))
   t19 = (v3545 ^ v3543)
   t20 = (v3547 * v3543)
   t21 = (v3558 >> 0x3c)
   t22 = (v3567 >> 0x20)
   t23 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t24 = (v3576 ^ v3554)
   t25 = (v3583 * v3543)
   t26 = (v3590 ^ v3432)
   t27 = (v3612 ^ v3594)
   t28 = concat(0x0, ((v3626 == 0) ? 0x1 : 0x0))
   t29 = (v3621 | v3523)
   t30 = concat(0x0, ((v3653 == 1) ? 0x1 : 0x0))
   t31 = (v3659 ^ v3657)
   t32 = (v3661 * v3657)
   t33 = (v3672 >> 0x3c)
   t34 = (v3681 >> 0x20)
   t35 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t36 = (v3690 ^ v3668)
   t37 = (v3697 * v3657)
   t38 = (v3704 ^ v3432)
   t39 = concat(0x0, ((v3737 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3737 == 1) ? 0x1 : 0x0))
   t41 = (v3745 ^ v3743)
   t42 = (v3747 * v3743)
   t43 = (v3758 >> 0x3c)
   t44 = (v3767 >> 0x20)
   t45 = (v3769 >> (zext<64>(extract<7:0>(v3760)) & 0x3f))
   t46 = zext<?>(v3783)
   t47 = (v3776 ^ v3754)
   t48 = (v3802 * v3743)
   t49 = (v3815 ^ v3813)
   t50 = (v3819 * v3813)
   t51 = (v3830 >> 0x3c)
   t52 = (v3839 >> 0x20)
   t53 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t54 = (v3848 ^ v3826)
   t55 = (v3855 * v3813)
   t56 = (v3809 ^ v3862)
   t57 = concat(0x4b97494e7733b7, ((v3896 == 1) ? 0x1 : 0x0))
   t58 = (v3917 ^ v3904)
   t59 = (v3919 * v3904)
   t60 = (v3930 >> 0x3c)
   t61 = (v3939 >> 0x20)
   t62 = (v3941 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
   t63 = (v3948 ^ v3926)
   t64 = (v3955 * v3904)
   t65 = (v3962 ^ v3862)
   t66 = concat(0x26db62e8c72c8d, ((v3992 == 1) ? 0x1 : 0x0))
   t67 = (v4002 ^ v4000)
   t68 = (v4004 * v4000)
   t69 = (v4015 >> 0x3c)
   t70 = (v4024 >> 0x20)
   t71 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
   t72 = (v4033 ^ v4011)
   t73 = (v4040 * v4000)
   t74 = (v4047 ^ v3862)
   t75 = concat(extract<63:8>(v3862), ((v4066 == 1) ? 0x1 : 0x0))
   t76 = concat(0x26db62e8c72c8d, (((v3992 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)))
   t77 = concat(0x26db62e8c72c8d, ((((v3992 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) & ((v4066 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v4370)
   t79 = zext<?>(v4373)
   t80 = (v4732 | v3628)
   t81 = (v3739 | v4734)
   t82 = (v4741 | v4856)
   t83 = (v4887 | v4793)
   t84 = (v4894 | v4771)
   t85 = (v4908 * v4901)
   t86 = (v4914 + v4910)
   t87 = (v4926 * v4901)
   t88 = (v4932 + v4928)
   t89 = (v4924 * v2053)
   t90 = (v5168 + v6089)
   t91 = (v6130 | v4786)
   t92 = (v6097 * v6132)
   t93 = (v6105 - v6150)
   t94 = (v6558 * v6566)
   t95 = (v6583 - v6568)
   t96 = (v6603 ^ v6599)
   t97 = (v6605 * v6599)
   t98 = (v6616 >> 0x3c)
   t99 = (v6625 >> 0x20)
  t100 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t101 = (v6641 + v6591)
  t102 = (v6634 ^ v6612)
  t103 = (v6651 * v6599)
  t104 = (v6658 ^ v3432)
  t105 = (v6601 ^ v6680)
  t106 = (v6682 * v6680)
  t107 = (v6693 >> 0x3c)
  t108 = (v6702 >> 0x20)
  t109 = (v6704 >> (zext<64>(extract<7:0>(v6695)) & 0x3f))
  t110 = (v6711 ^ v6689)
  t111 = (v6718 * v6680)
  t112 = (v6725 ^ v3862)
  t113 = (v6736 + v6662)
  t114 = (v6738 * v6566)
  t115 = (v6750 - v6746)
  t116 = (v6760 + v6746)
  t117 = (v6729 - v6764)
  t118 = (v6780 + v6772)
  t119 = (v6782 * v4374)
  t120 = (v6790 + v6764)
  t121 = (v6860 - v6794)
  t122 = (v6853 - v6794)
  t123 = (v6874 - v6870)
  t124 = (v6890 + v6882)
  t125 = (v6964 + v6794)
  t126 = (v6953 - v6794)
  t127 = (v6974 - v6870)
  t128 = (v6998 - v6966)
  t129 = (v6990 - v7010)
  t130 = (v7022 + v7014)
  t131 = (v6966 + v5049)
  t132 = (v7032 + v7010)
  t133 = (v7048 + v7040)
  t134 = (v7050 + v7060)
  t135 = (v7089 - v6568)
  t136 = (v7091 - v7085)
  t137 = (v7135 + v7099)
  t138 = (v7137 * v7145)
  t139 = (v7099 - v7147)
  t140 = (v6568 + v7169)
  t141 = (v7188 + v7085)
  t142 = (v7196 + v7147)
  t143 = (v7204 + v7212)
  t144 = (v7294 + v7286)
  t145 = (v7296 - v7304)
  t146 = (v7308 * v7145)
  t147 = (v7286 + v5103)
  t148 = (v7320 - v7304)
  t149 = (v7328 - v7316)
  t150 = (v7336 + v7316)
  t151 = (v7360 + v7352)
  t152 = (v7362 + v7370)
  t153 = (v7393 - v7395)
  t154 = (v7397 - v6574)
  t155 = (v7415 + v7413)
  t156 = (v7450 | v7457)
  t157 = (v7459 | v7058)
  t158 = (v7417 * v7466)
  t159 = (v7435 + v7473)
  t160 = (v7511 & v7521)
  t161 = (v7546 >> 0x23)
  t162 = zext<?>(v7557)
  t163 = zext<?>(v7573)
  t164 = zext<?>(v7597)
  t165 = (v7598 << 0x23)
  t166 = -(v7613)
  t167 = (v7615 + v7606)
  t168 = (v7631 + v7613)
  t169 = (v7658 * v7676)
  t170 = (v7668 - v7678)
  t171 = (v7692 + v7690)
  t172 = (v7702 | v7457)
  t173 = (v7704 | v7058)
  t174 = (v7711 * v7694)
  t175 = (v7678 + v5589)
  t176 = (v7722 + v7718)
  t177 = (v7500 - v4981)
  t178 = (v7778 * v7676)
  t179 = (v7786 - v7794)
  t180 = (v7800 + v7808)
  t181 = (v7818 | v4852)
  t182 = (v7820 * v7810)
  t183 = (v7853 - v7794)
  t184 = (v7855 - v7827)
  t185 = (v7810 - v7827)
  t186 = (v7882 - v7871)
  t187 = (v7794 + v7169)
  t188 = (v7902 + v7827)
  t189 = (v7910 + v7871)
  t190 = (v7918 + v7898)
  t191 = (v7958 - v7960)
  t192 = (v7962 * v7466)
  t193 = (v7970 + v7960)
  t194 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((v4066 == 1) ? 0x1 : 0x0) & ((v3992 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, ((((v4066 == 1) ? 0x1 : 0x0) & ((v3992 == 1) ? 0x1 : 0x0)) & ((v3896 == 1) ? 0x1 : 0x0)))
  t197 = zext<?>(v8083)
  t198 = zext<?>(v8086)
  t199 = zext<?>(v8144)
  t200 = zext<?>(v8152)
  t201 = zext<?>(v8167)
  t202 = (v8168 * v8001)
  t203 = extract<127:64>((zext<?>(v8168) * 0xfa86fca878c7867))
  t204 = (v8013 * v8175)
  t205 = (v8182 + v8178)
  t206 = (v8177 + v7997)
  t207 = (v8186 + zext<?>(v8196))
  t208 = (v8232 + v5880)
  t209 = (v8242 + v8234)
  t210 = (v8244 + v8256)
  t211 = (v8279 - v8281)
  t212 = (v8281 + v5049)
  t213 = (v8301 + v8299)
  t214 = (v8303 + v8313)
  t215 = (v8336 * v7798)
  t216 = (v8342 * v7798)
  t217 = (v8348 + v8344)
  t218 = (v8344 - v8358)
  t219 = (v8370 + v8362)
  t220 = (v8372 * v4374)
  t221 = (v8362 - v8380)
  t222 = (v8392 + v8384)
  t223 = (v8384 - v8402)
  t224 = (v8414 + v8406)
  t225 = (v8406 - v8424)
  t226 = (v8436 + v8428)
  t227 = (v8338 + v5075)
  t228 = (v8450 + v8358)
  t229 = (v8458 + v8380)
  t230 = (v8466 + v8402)
  t231 = (v8474 + v8424)
  t232 = (v8482 + v8446)
  t233 = (v8498 + v8490)
  t234 = (v8500 + v7064)
  t235 = zext<?>(v8598)
  t236 = (v8685 * v8683)
  t237 = (v8691 >> 0x20)
  t238 = (v8700 >> 0x3c)
  t239 = (v8693 >> (zext<64>(extract<7:0>(v8702)) & 0x3f))
  t240 = (v8709 ^ v8687)
  t241 = (v8718 * v8683)
  t242 = (v8725 ^ v8679)
  t243 = (v8681 << 0x30)
  t244 = (v8736 | v8574)
  t245 = (v8750 * v8729)
  t246 = -(v8752)
  t247 = (v8768 * v8729)
  t248 = (v8774 ^ v8679)
  t249 = (v8776 ^ v8770)
  t250 = (v8790 * v8729)
  t251 = (v8796 - v8792)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v3432)
  t337 = extract<55:48>(v3432)
  t338 = extract<47:40>(v3432)
  t339 = extract<39:32>(v3432)
  t340 = extract<31:24>(v3432)
  t341 = extract<23:16>(v3432)
  t342 = extract<15:8>(v3432)
  t343 = (v3708 - v3715)
  t344 = (extract<31:0>(v3741) & extract<31:0>(v3655))
  t345 = extract<63:56>(v3784)
  t346 = extract<55:48>(v3784)
  t347 = extract<47:40>(v3784)
  t348 = extract<39:32>(v3784)
  t349 = extract<31:24>(v3783)
  t350 = extract<23:16>(v3783)
  t351 = extract<15:8>(v3783)
  t352 = (v3881 - v3888)
  t353 = ((v3896 == 1) ? 0x1 : 0x0)
  t354 = extract<63:56>(v3817)
  t355 = extract<55:48>(v3817)
  t356 = extract<47:40>(v3817)
  t357 = extract<39:32>(v3817)
  t358 = extract<31:24>(v3817)
  t359 = extract<23:16>(v3817)
  t360 = extract<15:8>(v3817)
  t361 = extract<63:56>(v3862)
  t362 = extract<55:48>(v3862)
  t363 = extract<47:40>(v3862)
  t364 = extract<39:32>(v3862)
  t365 = extract<31:24>(v3862)
  t366 = extract<23:16>(v3862)
  t367 = extract<15:8>(v3862)
  t368 = (v3966 - v3984)
  t369 = ((v3992 == 1) ? 0x1 : 0x0)
  t370 = (v4051 - v4058)
  t371 = ((v4066 == 1) ? 0x1 : 0x0)
  t372 = ((((v3992 == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) & ((v4066 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v4369)
  t374 = (v4370 & 0x1)
  t375 = extract<63:56>(v4374)
  t376 = extract<55:48>(v4374)
  t377 = extract<47:40>(v4374)
  t378 = extract<39:32>(v4374)
  t379 = extract<31:24>(v4373)
  t380 = extract<23:16>(v4373)
  t381 = extract<15:8>(v4373)
  t382 = extract<63:56>(v4786)
  t383 = extract<55:48>(v4786)
  t384 = extract<47:40>(v4786)
  t385 = extract<39:32>(v4786)
  t386 = extract<63:56>(v4944)
  t387 = extract<55:48>(v4944)
  t388 = extract<47:40>(v4944)
  t389 = extract<39:32>(v4944)
  t390 = extract<31:24>(v4944)
  t391 = extract<23:16>(v4944)
  t392 = extract<15:8>(v4944)
  t393 = extract<63:56>(v5062)
  t394 = extract<55:48>(v5062)
  t395 = extract<47:40>(v5062)
  t396 = extract<39:32>(v5062)
  t397 = extract<31:24>(v5062)
  t398 = extract<23:16>(v5062)
  t399 = extract<15:8>(v5062)
  t400 = extract<63:56>(v5077)
  t401 = extract<55:48>(v5077)
  t402 = extract<47:40>(v5077)
  t403 = extract<39:32>(v5077)
  t404 = extract<31:24>(v5077)
  t405 = extract<23:16>(v5077)
  t406 = extract<15:8>(v5077)
  t407 = extract<63:56>(v5090)
  t408 = extract<55:48>(v5090)
  t409 = extract<47:40>(v5090)
  t410 = extract<39:32>(v5090)
  t411 = extract<31:24>(v5090)
  t412 = extract<23:16>(v5090)
  t413 = extract<15:8>(v5090)
  t414 = extract<63:56>(v5103)
  t415 = extract<55:48>(v5103)
  t416 = extract<47:40>(v5103)
  t417 = extract<39:32>(v5103)
  t418 = extract<31:24>(v5103)
  t419 = extract<23:16>(v5103)
  t420 = extract<15:8>(v5103)
  t421 = extract<63:56>(v5142)
  t422 = extract<55:48>(v5142)
  t423 = extract<47:40>(v5142)
  t424 = extract<39:32>(v5142)
  t425 = extract<31:24>(v5142)
  t426 = extract<23:16>(v5142)
  t427 = extract<15:8>(v5142)
  t428 = extract<63:56>(v5155)
  t429 = extract<55:48>(v5155)
  t430 = extract<47:40>(v5155)
  t431 = extract<39:32>(v5155)
  t432 = extract<31:24>(v5155)
  t433 = extract<23:16>(v5155)
  t434 = extract<15:8>(v5155)
  t435 = extract<63:56>(v6132)
  t436 = extract<55:48>(v6132)
  t437 = extract<47:40>(v6132)
  t438 = extract<39:32>(v6132)
  t439 = extract<31:24>(v6132)
  t440 = extract<23:16>(v6132)
  t441 = extract<15:8>(v6132)
  t442 = extract<63:56>(v6150)
  t443 = extract<55:48>(v6150)
  t444 = extract<47:40>(v6150)
  t445 = extract<39:32>(v6150)
  t446 = extract<31:24>(v6150)
  t447 = extract<23:16>(v6150)
  t448 = extract<15:8>(v6150)
  t449 = extract<63:56>(v6173)
  t450 = extract<55:48>(v6173)
  t451 = extract<47:40>(v6173)
  t452 = extract<39:32>(v6173)
  t453 = extract<31:24>(v6173)
  t454 = extract<23:16>(v6173)
  t455 = extract<15:8>(v6173)
  t456 = extract<63:56>(v6662)
  t457 = extract<55:48>(v6662)
  t458 = extract<47:40>(v6662)
  t459 = extract<39:32>(v6662)
  t460 = extract<31:24>(v6662)
  t461 = extract<23:16>(v6662)
  t462 = extract<15:8>(v6662)
  t463 = extract<63:56>(v7064)
  t464 = extract<55:48>(v7064)
  t465 = extract<47:40>(v7064)
  t466 = extract<39:32>(v7064)
  t467 = extract<31:24>(v7064)
  t468 = extract<23:16>(v7064)
  t469 = extract<15:8>(v7064)
  t470 = extract<63:56>(v7216)
  t471 = extract<55:48>(v7216)
  t472 = extract<47:40>(v7216)
  t473 = extract<39:32>(v7216)
  t474 = extract<31:24>(v7216)
  t475 = extract<23:16>(v7216)
  t476 = extract<15:8>(v7216)
  t477 = extract<63:56>(v7374)
  t478 = extract<55:48>(v7374)
  t479 = extract<47:40>(v7374)
  t480 = extract<39:32>(v7374)
  t481 = extract<31:24>(v7374)
  t482 = extract<23:16>(v7374)
  t483 = extract<15:8>(v7374)
  t484 = extract<63:56>(v7477)
  t485 = extract<55:48>(v7477)
  t486 = extract<47:40>(v7477)
  t487 = extract<39:32>(v7477)
  t488 = extract<31:24>(v7477)
  t489 = extract<23:16>(v7477)
  t490 = extract<15:8>(v7477)
  t491 = extract<31:0>(v7548)
  t492 = (extract<31:0>(v7548) + zext<?>(v7567))
  t493 = (v7573 - (v7557 + zext<?>(v7591)))
  t494 = extract<63:56>(v7635)
  t495 = extract<55:48>(v7635)
  t496 = extract<47:40>(v7635)
  t497 = extract<39:32>(v7635)
  t498 = extract<31:24>(v7635)
  t499 = extract<23:16>(v7635)
  t500 = extract<15:8>(v7635)
  t501 = extract<63:56>(v7730)
  t502 = extract<55:48>(v7730)
  t503 = extract<47:40>(v7730)
  t504 = extract<39:32>(v7730)
  t505 = extract<31:24>(v7730)
  t506 = extract<23:16>(v7730)
  t507 = extract<15:8>(v7730)
  t508 = extract<63:56>(v7749)
  t509 = extract<55:48>(v7749)
  t510 = extract<47:40>(v7749)
  t511 = extract<39:32>(v7749)
  t512 = extract<31:24>(v7749)
  t513 = extract<23:16>(v7749)
  t514 = extract<15:8>(v7749)
  t515 = extract<63:56>(v7926)
  t516 = extract<55:48>(v7926)
  t517 = extract<47:40>(v7926)
  t518 = extract<39:32>(v7926)
  t519 = extract<31:24>(v7926)
  t520 = extract<23:16>(v7926)
  t521 = extract<15:8>(v7926)
  t522 = extract<63:56>(v7974)
  t523 = extract<55:48>(v7974)
  t524 = extract<47:40>(v7974)
  t525 = extract<39:32>(v7974)
  t526 = extract<31:24>(v7974)
  t527 = extract<23:16>(v7974)
  t528 = extract<15:8>(v7974)
  t529 = ((((v4066 == 1) ? 0x1 : 0x0) & ((v3992 == 1) ? 0x1 : 0x0)) & ((v3896 == 1) ? 0x1 : 0x0))
  t530 = zext<?>(v8082)
  t531 = (v8083 & 0x1)
  t532 = (0x1 | v3783)
  t533 = (v8144 | v8086)
  t534 = (v8152 | 0x1)
  t535 = extract<63:56>(v8202)
  t536 = extract<55:48>(v8202)
  t537 = extract<47:40>(v8202)
  t538 = extract<39:32>(v8202)
  t539 = extract<31:24>(v8202)
  t540 = extract<23:16>(v8202)
  t541 = extract<15:8>(v8202)
  t542 = extract<63:56>(v8194)
  t543 = extract<55:48>(v8194)
  t544 = extract<47:40>(v8194)
  t545 = extract<39:32>(v8194)
  t546 = extract<31:24>(v8194)
  t547 = extract<23:16>(v8194)
  t548 = extract<15:8>(v8194)
  t549 = extract<63:56>(v8260)
  t550 = extract<55:48>(v8260)
  t551 = extract<47:40>(v8260)
  t552 = extract<39:32>(v8260)
  t553 = extract<31:24>(v8260)
  t554 = extract<23:16>(v8260)
  t555 = extract<15:8>(v8260)
  t556 = extract<63:56>(v8317)
  t557 = extract<55:48>(v8317)
  t558 = extract<47:40>(v8317)
  t559 = extract<39:32>(v8317)
  t560 = extract<31:24>(v8317)
  t561 = extract<23:16>(v8317)
  t562 = extract<15:8>(v8317)
  t563 = concat(v8211, v8212, v8213, v8214, v8215, v8216, v8217, v8218, v8222, v8223, v8224, v8225, v8226, v8227, v8228, v8229)
  t564 = extract<63:56>(v8556)
  t565 = extract<55:48>(v8556)
  t566 = extract<47:40>(v8556)
  t567 = extract<39:32>(v8556)
  t568 = extract<31:24>(v8556)
  t569 = extract<23:16>(v8556)
  t570 = extract<15:8>(v8556)
  t571 = extract<63:56>(v8564)
  t572 = extract<55:48>(v8564)
  t573 = extract<47:40>(v8564)
  t574 = extract<39:32>(v8564)
  t575 = extract<31:24>(v8564)
  t576 = extract<23:16>(v8564)
  t577 = extract<15:8>(v8564)
  t578 = extract<63:56>(v8596)
  t579 = extract<55:48>(v8596)
  t580 = extract<47:40>(v8596)
  t581 = extract<39:32>(v8596)
  t582 = extract<31:24>(v8596)
  t583 = extract<23:16>(v8596)
  t584 = extract<15:8>(v8596)
  t585 = extract<63:56>(v8594)
  t586 = extract<55:48>(v8594)
  t587 = extract<47:40>(v8594)
  t588 = extract<39:32>(v8594)
  t589 = extract<31:24>(v8594)
  t590 = extract<23:16>(v8594)
  t591 = extract<15:8>(v8594)
  t592 = extract<7:0>(v8743)
  t593 = (0x2 * extract<7:0>(v8743))
  t594 = (0x3 * extract<7:0>(v8743))
  t595 = (0x4 * extract<7:0>(v8743))
  t596 = (0x5 * extract<7:0>(v8743))
  t597 = (0x6 * extract<7:0>(v8743))
  t598 = (0x7 * extract<7:0>(v8743))
  t599 = (0x8 * extract<7:0>(v8743))
  t600 = (0x9 * extract<7:0>(v8743))
  t601 = (0xa * extract<7:0>(v8743))
  t602 = (0xb * extract<7:0>(v8743))
  t603 = (0xc * extract<7:0>(v8743))
  t604 = (0xd * extract<7:0>(v8743))
  t605 = (0xe * extract<7:0>(v8743))
  t606 = (0xf * extract<7:0>(v8743))
  t607 = (0x10 * extract<7:0>(v8743))
  t608 = (0x11 * extract<7:0>(v8743))
  t609 = (0x12 * extract<7:0>(v8743))
  t610 = (0x13 * extract<7:0>(v8743))
  t611 = (0x14 * extract<7:0>(v8743))
  t612 = (0x15 * extract<7:0>(v8743))
  t613 = (0x16 * extract<7:0>(v8743))
  t614 = (0x17 * extract<7:0>(v8743))
  t615 = (0x18 * extract<7:0>(v8743))
  t616 = (0x19 * extract<7:0>(v8743))
  t617 = (0x1a * extract<7:0>(v8743))
  t618 = (0x1b * extract<7:0>(v8743))
  t619 = (0x1c * extract<7:0>(v8743))
  t620 = (0x1d * extract<7:0>(v8743))
  t621 = (0x1e * extract<7:0>(v8743))
  t622 = (0x1f * extract<7:0>(v8743))
  t623 = (0x20 * extract<7:0>(v8743))
  t624 = (0x21 * extract<7:0>(v8743))
  t625 = (0x22 * extract<7:0>(v8743))
  t626 = (0x23 * extract<7:0>(v8743))
  t627 = (0x24 * extract<7:0>(v8743))
  t628 = (0x25 * extract<7:0>(v8743))
  t629 = (0x26 * extract<7:0>(v8743))
  t630 = (0x27 * extract<7:0>(v8743))
  t631 = (0x28 * extract<7:0>(v8743))
  t632 = (0x29 * extract<7:0>(v8743))
  t633 = (0x2a * extract<7:0>(v8743))
  t634 = (0x2b * extract<7:0>(v8743))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14258645e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412cd879: mov rbp, rsp
    rbp = v2783;

    // 0x1412cd883: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412cd88b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1412cd893: mov rax, r12
    rax = v2673;

    // 0x1412cd896: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1412cd89e: mov r9, rax
    r9 = v2809;

    // 0x1412cd8da: mov rsi, rax
    rsi = v2882;

    // 0x1412cd8e8: mov rax, rdx
    rax = v2805;

    // 0x1412cd8f2: mov rcx, r13
    rcx = v2912;

    // 0x1412cd905: imul rdx, rsi
    rdx = v2932;

    // 0x1412cd96a: mov rsi, rcx
    rsi = v3061;

    // 0x1412cd96d: mov r14, rcx
    r14 = v3061;

    // 0x1412cd970: xor rsi, rdx
    rsi = v3063;

    // 0x1412cd977: mov rcx, rsi
    rcx = v3076;

    // 0x1412cd97e: mov rdi, rsi
    rdi = v3076;

    // 0x1412cd992: mov r10, r14
    r10 = v3067;

    // 0x1412cd995: xor r10, r8
    r10 = v3105;

    // 0x1412cd99c: mov rcx, r10
    rcx = v3116;

    // 0x1412cd9a3: mov r11, r10
    r11 = v3116;

    // 0x1412cd9cb: sete bl
    rbx = t1;

    // 0x1412cd9e2: mov rsi, r14
    rsi = v3067;

    // 0x1412cd9e5: xor rsi, rdx
    rsi = v3190;

    // 0x1412cd9ec: mov rcx, rsi
    rcx = v3212;

    // 0x1412cd9f3: mov r8, rsi
    r8 = v3212;

    // 0x1412cda04: mov rax, rdi
    rax = v3152;

    // 0x1412cda30: mov rsi, r14
    rsi = v3067;

    // 0x1412cda33: xor rsi, rdx
    rsi = v3288;

    // 0x1412cda3a: mov rcx, rsi
    rcx = v3299;

    // 0x1412cda41: mov r8, rsi
    r8 = v3299;

    // 0x1412cda74: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x1412cda85: mov r8, rax
    r8 = v3383;

    // 0x1412cda88: xor r8, rsi
    r8 = t2;

    // 0x1412cda8b: imul r8, rsi
    r8 = t3;

    // 0x1412cda8f: mov rcx, r8
    rcx = v3396;

    // 0x1412cda92: shr rcx, 0x3c
    rcx = t4;

    // 0x1412cda96: mov r9, r8
    r9 = v3396;

    // 0x1412cda99: shr r9, 0x20
    r9 = t5;

    // 0x1412cda9d: shr r9, cl
    r9 = t6;

    // 0x1412cdaa0: xor r9, r8
    r9 = t7;

    // 0x1412cdaa3: imul r9, rsi
    r9 = t8;

    // 0x1412cdab1: mov r8, rax
    r8 = v3383;

    // 0x1412cdab4: xor r8, rsi
    r8 = t9;

    // 0x1412cdab7: imul r8, rsi
    r8 = t10;

    // 0x1412cdabb: mov rcx, r8
    rcx = v3447;

    // 0x1412cdabe: shr rcx, 0x3c
    rcx = t11;

    // 0x1412cdac2: mov r10, r8
    r10 = v3447;

    // 0x1412cdac5: shr r10, 0x20
    r10 = t12;

    // 0x1412cdac9: shr r10, cl
    r10 = t13;

    // 0x1412cdacc: xor r10, r8
    r10 = t14;

    // 0x1412cdacf: imul r10, rsi
    r10 = t15;

    // 0x1412cdadc: xor r10, r9
    r10 = t16;

    // 0x1412cdaeb: xor rsi, r10
    rsi = t17;

    // 0x1412cdaee: setne cl
    rcx = t18;

    // 0x1412cdaff: mov r10, rax
    r10 = v3383;

    // 0x1412cdb02: xor r10, r8
    r10 = t19;

    // 0x1412cdb05: imul r10, r8
    r10 = t20;

    // 0x1412cdb09: mov rcx, r10
    rcx = v3554;

    // 0x1412cdb0c: shr rcx, 0x3c
    rcx = t21;

    // 0x1412cdb10: mov r11, r10
    r11 = v3554;

    // 0x1412cdb13: shr r11, 0x20
    r11 = t22;

    // 0x1412cdb17: shr r11, cl
    r11 = t23;

    // 0x1412cdb1a: xor r11, r10
    r11 = t24;

    // 0x1412cdb1d: imul r11, r8
    r11 = t25;

    // 0x1412cdb21: xor r11, r9
    r11 = t26;

    // 0x1412cdb34: xor rcx, r11
    rcx = t27;

    // 0x1412cdb37: setne dl
    rdx = t28;

    // 0x1412cdb40: or rcx, rsi
    rcx = t29;

    // 0x1412cdb43: sete bl
    rbx = t30;

    // 0x1412cdb50: mov r10, rax
    r10 = v3383;

    // 0x1412cdb53: xor r10, rsi
    r10 = t31;

    // 0x1412cdb56: imul r10, rsi
    r10 = t32;

    // 0x1412cdb5a: mov rcx, r10
    rcx = v3668;

    // 0x1412cdb5d: shr rcx, 0x3c
    rcx = t33;

    // 0x1412cdb61: mov r11, r10
    r11 = v3668;

    // 0x1412cdb64: shr r11, 0x20
    r11 = t34;

    // 0x1412cdb68: shr r11, cl
    r11 = t35;

    // 0x1412cdb6b: xor r11, r10
    r11 = t36;

    // 0x1412cdb6e: imul r11, rsi
    r11 = t37;

    // 0x1412cdb72: xor r11, r9
    r11 = t38;

    // 0x1412cdb86: setne dil
    rdi = t39;

    // 0x1412cdb8a: sete dl
    rdx = t40;

    // 0x1412cdb97: mov r14, rax
    r14 = v3383;

    // 0x1412cdb9a: xor r14, r10
    r14 = t41;

    // 0x1412cdb9d: imul r14, r10
    r14 = t42;

    // 0x1412cdba1: mov rcx, r14
    rcx = v3754;

    // 0x1412cdba4: shr rcx, 0x3c
    rcx = t43;

    // 0x1412cdba8: mov r11, r14
    r11 = v3754;

    // 0x1412cdbab: shr r11, 0x20
    r11 = t44;

    // 0x1412cdbaf: shr r11, cl
    r11 = t45;

    // 0x1412cdbb2: and edx, ebx
    rdx = t46;

    // 0x1412cdbbb: xor r11, r14
    r11 = t47;

    // 0x1412cdbbe: imul r11, r10
    r11 = t48;

    // 0x1412cdbcc: mov rbx, rax
    rbx = v3383;

    // 0x1412cdbcf: mov rdx, rax
    rdx = v3383;

    // 0x1412cdbd2: xor rbx, r10
    rbx = t49;

    // 0x1412cdbd5: imul rbx, r10
    rbx = t50;

    // 0x1412cdbd9: mov rcx, rbx
    rcx = v3826;

    // 0x1412cdbdc: shr rcx, 0x3c
    rcx = t51;

    // 0x1412cdbe0: mov rax, rbx
    rax = v3826;

    // 0x1412cdbe3: shr rax, 0x20
    rax = t52;

    // 0x1412cdbe7: shr rax, cl
    rax = t53;

    // 0x1412cdbea: xor rax, rbx
    rax = t54;

    // 0x1412cdbed: imul rax, r10
    rax = t55;

    // 0x1412cdbf1: mov r10, qword ptr [rbp - 0x68]
    r10 = v2882;

    // 0x1412cdbfe: xor r11, rax
    r11 = t56;

    // 0x1412cdc0e: sete r8b
    r8 = t57;

    // 0x1412cdc27: mov rbx, rdx
    rbx = v3817;

    // 0x1412cdc2a: xor rbx, r11
    rbx = t58;

    // 0x1412cdc2d: imul rbx, r11
    rbx = t59;

    // 0x1412cdc31: mov rcx, rbx
    rcx = v3926;

    // 0x1412cdc34: shr rcx, 0x3c
    rcx = t60;

    // 0x1412cdc38: mov r14, rbx
    r14 = v3926;

    // 0x1412cdc3b: shr r14, 0x20
    r14 = t61;

    // 0x1412cdc3f: shr r14, cl
    r14 = t62;

    // 0x1412cdc42: xor r14, rbx
    r14 = t63;

    // 0x1412cdc45: imul r14, r11
    r14 = t64;

    // 0x1412cdc49: xor r14, rax
    r14 = t65;

    // 0x1412cdc60: sete sil
    rsi = t66;

    // 0x1412cdc72: mov rbx, rdx
    rbx = v3817;

    // 0x1412cdc75: xor rbx, r11
    rbx = t67;

    // 0x1412cdc78: imul rbx, r11
    rbx = t68;

    // 0x1412cdc7c: mov rcx, rbx
    rcx = v4011;

    // 0x1412cdc7f: shr rcx, 0x3c
    rcx = t69;

    // 0x1412cdc83: mov r14, rbx
    r14 = v4011;

    // 0x1412cdc86: shr r14, 0x20
    r14 = t70;

    // 0x1412cdc8a: shr r14, cl
    r14 = t71;

    // 0x1412cdc8d: xor r14, rbx
    r14 = t72;

    // 0x1412cdc90: imul r14, r11
    r14 = t73;

    // 0x1412cdc94: xor r14, rax
    r14 = t74;

    // 0x1412cdca4: sete al
    rax = t75;

    // 0x1412cdcb4: mov rdx, r15
    rdx = v2807;

    // 0x1412cdcb7: mov r14, r15
    r14 = v2807;

    // 0x1412cdcba: xor r14, rbx
    r14 = v4074;

    // 0x1412cdcc1: mov rcx, r14
    rcx = v4087;

    // 0x1412cdcc8: mov r11, r14
    r11 = v4087;

    // 0x1412cdcdf: xor r15, r14
    r15 = v4123;

    // 0x1412cdce6: mov rcx, r15
    rcx = v4132;

    // 0x1412cdced: mov r9, r15
    r9 = v4132;

    // 0x1412cdd0f: mov r14, rdx
    r14 = v4076;

    // 0x1412cdd19: xor r14, rbx
    r14 = v4183;

    // 0x1412cdd20: mov rcx, r14
    rcx = v4205;

    // 0x1412cdd27: mov r15, r14
    r15 = v4205;

    // 0x1412cdd69: mov r14, rdx
    r14 = v4076;

    // 0x1412cdd6c: xor r14, rbx
    r14 = v4288;

    // 0x1412cdd73: mov rcx, r14
    rcx = v4299;

    // 0x1412cdd7a: mov r15, r14
    r15 = v4299;

    // 0x1412cdd9b: and sil, r8b
    rsi = t76;

    // 0x1412cdd9e: and sil, al
    rsi = t77;

    // 0x1412cdda1: movzx eax, sil
    rax = t78;

    // 0x1412cdda5: and eax, r10d
    rax = t79;

    // 0x1412cddac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3018;

    // 0x1412cddbf: mov rax, qword ptr [rbp - 0x80]
    rax = v2809;

    // 0x1412cddd1: mov r15, rsi
    r15 = v4421;

    // 0x1412cdddb: mov rcx, r15
    rcx = v4434;

    // 0x1412cdde2: mov rax, r15
    rax = v4434;

    // 0x1412cddfd: mov r11, rsi
    r11 = v4421;

    // 0x1412cde07: mov rcx, r11
    rcx = v4485;

    // 0x1412cde0e: mov r15, r11
    r15 = v4485;

    // 0x1412cde29: mov r9, qword ptr [rbp - 0x40]
    r9 = v3048;

    // 0x1412cde55: mov rdx, rsi
    rdx = v4421;

    // 0x1412cde5f: mov rcx, rdx
    rcx = v4588;

    // 0x1412cde66: mov r15, rdx
    r15 = v4588;

    // 0x1412cdea0: mov rcx, rsi
    rcx = v4660;

    // 0x1412cdea7: mov r11, rsi
    r11 = v4660;

    // 0x1412cded4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3530;

    // 0x1412cded8: or rdx, qword ptr [rbp - 0x18]
    rdx = t80;

    // 0x1412cdedc: or rdi, rdx
    rdi = t81;

    // 0x1412cdeea: mov r8, rax
    r8 = v4764;

    // 0x1412cdef4: mov rax, qword ptr [rbp - 0x48]
    rax = v4374;

    // 0x1412cdef8: or rax, r10
    rax = v4784;

    // 0x1412cdefb: mov rdx, rax
    rdx = v4786;

    // 0x1412cdf17: mov rsi, rax
    rsi = v4819;

    // 0x1412cdf25: mov rcx, rsi
    rcx = v4834;

    // 0x1412cdf32: mov r11, rax
    r11 = v4852;

    // 0x1412cdf39: or rdi, rcx
    rdi = t82;

    // 0x1412cdf3c: or rdi, rdx
    rdi = t83;

    // 0x1412cdf3f: or rdi, r8
    rdi = t84;

    // 0x1412cdf4c: imul rax, rdi
    rax = t85;

    // 0x1412cdf5a: add rcx, rax
    rcx = t86;

    // 0x1412cdf5d: mov rdx, rcx
    rdx = v4916;

    // 0x1412cdf6a: imul rax, rdi
    rax = t87;

    // 0x1412cdf78: add rcx, rax
    rcx = t88;

    // 0x1412cdf7b: mov r9, qword ptr [rbp - 0x80]
    r9 = v2809;

    // 0x1412cdf7f: imul rdx, qword ptr [r9 + 0xf8]
    rdx = t89;

    // 0x1412cdfa2: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x1412cdfe2: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1412cdfe9: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x1412cdff4: mov r15, qword ptr [r9 + 0xc0]
    r15 = v2390;

    // 0x1412cdffb: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x1412ce009: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x1412ce017: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x1412ce041: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x1412ce04c: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x1412ce057: mov r14, qword ptr [r9 + 0x170]
    r14 = v2049;

    // 0x1412ce068: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2952;

    // 0x1412ce06c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2982;

    // 0x1412ce08b: mov rdx, rax
    rdx = v5198;

    // 0x1412ce09e: mov r9, qword ptr [rbp - 0x68]
    r9 = v2882;

    // 0x1412ce0a2: imul rsi, r9
    rsi = v5218;

    // 0x1412ce0c7: mov rdx, r13
    rdx = v2912;

    // 0x1412ce0da: imul rsi, r9
    rsi = v5273;

    // 0x1412ce0ff: mov rdx, rax
    rdx = v5198;

    // 0x1412ce112: imul rsi, r9
    rsi = v5343;

    // 0x1412ce138: mov rdx, r13
    rdx = v2912;

    // 0x1412ce14b: imul rsi, r9
    rsi = v5396;

    // 0x1412ce171: mov rdx, r13
    rdx = v2912;

    // 0x1412ce184: imul rsi, r9
    rsi = v5466;

    // 0x1412ce1b8: mov rdx, r13
    rdx = v2912;

    // 0x1412ce1cb: imul rsi, r9
    rsi = v5539;

    // 0x1412ce215: mov rdx, r13
    rdx = v2912;

    // 0x1412ce228: imul rsi, r9
    rsi = v5642;

    // 0x1412ce25c: mov rdx, r13
    rdx = v2912;

    // 0x1412ce26f: imul rsi, r9
    rsi = v5715;

    // 0x1412ce2a3: mov rdx, r13
    rdx = v2912;

    // 0x1412ce2b6: imul rsi, r9
    rsi = v5788;

    // 0x1412ce307: imul r8, r11
    r8 = v5868;

    // 0x1412ce332: mov rax, qword ptr [rbp - 0x30]
    rax = v2852;

    // 0x1412ce336: mov r11, qword ptr [rbp - 0x70]
    r11 = v3018;

    // 0x1412ce33a: or rax, r11
    rax = v5928;

    // 0x1412ce33d: imul rax, rdx
    rax = v5918;

    // 0x1412ce362: mov rcx, r15
    rcx = v5075;

    // 0x1412ce3a9: mov rsi, rax
    rsi = v5972;

    // 0x1412ce3b6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3489;

    // 0x1412ce3ba: imul rdx, rbx
    rdx = v6014;

    // 0x1412ce3c1: imul rcx, rbx
    rcx = v6041;

    // 0x1412ce3d5: add r14, rsi
    r14 = t90;

    // 0x1412ce3d8: mov r8, rsi
    r8 = v6089;

    // 0x1412ce3db: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3048;

    // 0x1412ce3df: imul rdx, rsi
    rdx = v6067;

    // 0x1412ce3eb: imul rcx, rsi
    rcx = v6079;

    // 0x1412ce3ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4834;

    // 0x1412ce3f3: or rsi, qword ptr [rbp - 0xb8]
    rsi = t91;

    // 0x1412ce3fe: imul r14, rsi
    r14 = t92;

    // 0x1412ce409: sub r8, r14
    r8 = t93;

    // 0x1412ce40c: add r8, qword ptr [rcx + rdi]
    r8 = v6165;

    // 0x1412ce417: mov rdx, r10
    rdx = v4979;

    // 0x1412ce477: imul rax, rbx
    rax = v6283;

    // 0x1412ce47b: mov r8, r9
    r8 = v5226;

    // 0x1412ce47e: imul rdi, r9
    rdi = v6256;

    // 0x1412ce494: imul r13, r11
    r13 = v6325;

    // 0x1412ce49e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3048;

    // 0x1412ce4a2: imul rsi, r9
    rsi = v6353;

    // 0x1412ce4d3: imul rsi, r8
    rsi = v6411;

    // 0x1412ce50a: imul rdi, r9
    rdi = v6450;

    // 0x1412ce531: or rbx, qword ptr [rbp - 0x30]
    rbx = v2852;

    // 0x1412ce543: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4961;

    // 0x1412ce55a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3784;

    // 0x1412ce561: imul r8, rax
    r8 = t94;

    // 0x1412ce572: mov r13, r14
    r13 = v6574;

    // 0x1412ce578: sub r13, r8
    r13 = t95;

    // 0x1412ce585: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3817;

    // 0x1412ce58c: mov r9, rdx
    r9 = v6601;

    // 0x1412ce58f: xor r9, rsi
    r9 = t96;

    // 0x1412ce592: imul r9, rsi
    r9 = t97;

    // 0x1412ce596: mov rcx, r9
    rcx = v6612;

    // 0x1412ce599: shr rcx, 0x3c
    rcx = t98;

    // 0x1412ce59d: mov rdi, r9
    rdi = v6612;

    // 0x1412ce5a0: shr rdi, 0x20
    rdi = t99;

    // 0x1412ce5a4: shr rdi, cl
    rdi = t100;

    // 0x1412ce5b1: add r12, r13
    r12 = t101;

    // 0x1412ce5b4: xor rdi, r9
    rdi = t102;

    // 0x1412ce5b7: imul rdi, rsi
    rdi = t103;

    // 0x1412ce5bb: xor rdi, qword ptr [rbp - 0x58]
    rdi = t104;

    // 0x1412ce5cd: xor rdx, rsi
    rdx = t105;

    // 0x1412ce5d0: imul rdx, rsi
    rdx = t106;

    // 0x1412ce5d4: mov rcx, rdx
    rcx = v6689;

    // 0x1412ce5d7: shr rcx, 0x3c
    rcx = t107;

    // 0x1412ce5db: mov r9, rdx
    r9 = v6689;

    // 0x1412ce5de: shr r9, 0x20
    r9 = t108;

    // 0x1412ce5e2: shr r9, cl
    r9 = t109;

    // 0x1412ce5e5: xor r9, rdx
    r9 = t110;

    // 0x1412ce5e8: imul r9, rsi
    r9 = t111;

    // 0x1412ce5ec: xor r9, qword ptr [rbp - 0x180]
    r9 = t112;

    // 0x1412ce5fd: add rcx, rdi
    rcx = t113;

    // 0x1412ce600: imul rcx, rax
    rcx = t114;

    // 0x1412ce60e: sub rsi, rcx
    rsi = t115;

    // 0x1412ce611: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6752;

    // 0x1412ce616: add rsi, rcx
    rsi = t116;

    // 0x1412ce619: sub r9, rsi
    r9 = t117;

    // 0x1412ce626: add r13, r9
    r13 = t118;

    // 0x1412ce629: imul r13, qword ptr [rbp - 0x48]
    r13 = t119;

    // 0x1412ce62e: add r13, rsi
    r13 = t120;

    // 0x1412ce63b: mov rax, qword ptr [rbp - 0xd8]
    rax = v4076;

    // 0x1412ce642: xor rax, rsi
    rax = v6802;

    // 0x1412ce649: mov rcx, rax
    rcx = v6813;

    // 0x1412ce650: mov r9, rax
    r9 = v6813;

    // 0x1412ce672: sub rdx, r13
    rdx = t121;

    // 0x1412ce675: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6862;

    // 0x1412ce67a: sub r9, r13
    r9 = t122;

    // 0x1412ce67d: sub r9, rdx
    r9 = t123;

    // 0x1412ce68a: add rsi, r9
    rsi = t124;

    // 0x1412ce697: mov r9, qword ptr [rbp - 0x190]
    r9 = v3067;

    // 0x1412ce69e: xor r9, r11
    r9 = v6900;

    // 0x1412ce6a5: mov rdi, r9
    rdi = v6911;

    // 0x1412ce6ac: mov rax, r9
    rax = v6911;

    // 0x1412ce6ce: lea rcx, [rdx + rsi]
    rcx = v6870;

    // 0x1412ce6d2: add rcx, r13
    rcx = t125;

    // 0x1412ce6d5: sub rax, r13
    rax = t126;

    // 0x1412ce6d8: sub rax, rdx
    rax = t127;

    // 0x1412ce6db: sub rax, rsi
    rax = v6982;

    // 0x1412ce6e8: sub rdx, rcx
    rdx = t128;

    // 0x1412ce6eb: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4819;

    // 0x1412ce6f2: imul rdx, r13
    rdx = v7000;

    // 0x1412ce6f6: sub rax, rdx
    rax = t129;

    // 0x1412ce703: add rsi, rax
    rsi = t130;

    // 0x1412ce706: add rcx, qword ptr [rbp - 0x38]
    rcx = t131;

    // 0x1412ce70a: add rcx, rdx
    rcx = t132;

    // 0x1412ce717: add r10, rcx
    r10 = t133;

    // 0x1412ce71a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4764;

    // 0x1412ce721: imul rsi, r15
    rsi = v7024;

    // 0x1412ce725: add r10, rsi
    r10 = t134;

    // 0x1412ce72c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4852;

    // 0x1412ce730: imul r12, rdi
    r12 = v6643;

    // 0x1412ce734: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4996;

    // 0x1412ce73b: sub rsi, r8
    rsi = t135;

    // 0x1412ce73e: sub rsi, r12
    rsi = t136;

    // 0x1412ce741: mov r9, qword ptr [rbp - 0x90]
    r9 = v2811;

    // 0x1412ce751: mov rax, qword ptr [rbp - 0x20]
    rax = v6113;

    // 0x1412ce758: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5142;

    // 0x1412ce75f: add rcx, rsi
    rcx = t137;

    // 0x1412ce762: mov r11, qword ptr [rbp - 0x60]
    r11 = v6132;

    // 0x1412ce766: imul rcx, r11
    rcx = t138;

    // 0x1412ce76a: sub rsi, rcx
    rsi = t139;

    // 0x1412ce76d: add rsi, rax
    rsi = v7151;

    // 0x1412ce785: add r8, rax
    r8 = t140;

    // 0x1412ce788: add r8, r12
    r8 = t141;

    // 0x1412ce78b: add r8, rcx
    r8 = t142;

    // 0x1412ce78e: imul rsi, r15
    rsi = v7159;

    // 0x1412ce792: add r8, rsi
    r8 = t143;

    // 0x1412ce795: mov r12, qword ptr [rbp - 0x80]
    r12 = v2809;

    // 0x1412ce7d9: mov r8, qword ptr [rbp - 0x120]
    r8 = v5155;

    // 0x1412ce7e0: add r8, rdx
    r8 = t144;

    // 0x1412ce7e3: imul rsi, rdi
    rsi = v7276;

    // 0x1412ce7e7: sub r8, rsi
    r8 = t145;

    // 0x1412ce7ea: imul r8, r11
    r8 = t146;

    // 0x1412ce7ee: add rdx, qword ptr [rbp - 0xc8]
    rdx = t147;

    // 0x1412ce7f5: sub rdx, rsi
    rdx = t148;

    // 0x1412ce7fb: sub rdx, r8
    rdx = t149;

    // 0x1412ce7fe: add rsi, r8
    rsi = t150;

    // 0x1412ce80b: add rax, rsi
    rax = t151;

    // 0x1412ce80e: imul rdx, r15
    rdx = v7344;

    // 0x1412ce812: add rax, rdx
    rax = t152;

    // 0x1412ce81a: mov rax, qword ptr [rbp - 0x128]
    rax = v5062;

    // 0x1412ce821: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2805;

    // 0x1412ce825: sub rax, rcx
    rax = t153;

    // 0x1412ce828: sub rax, r14
    rax = t154;

    // 0x1412ce82b: mov rdx, rax
    rdx = v7405;

    // 0x1412ce838: add rax, rdx
    rax = t155;

    // 0x1412ce84b: or rbx, qword ptr [rbp - 0x10]
    rbx = v4806;

    // 0x1412ce84f: or rbx, r13
    rbx = v7443;

    // 0x1412ce852: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4786;

    // 0x1412ce859: or rbx, r14
    rbx = t156;

    // 0x1412ce85c: or rbx, r15
    rbx = t157;

    // 0x1412ce85f: imul rax, rbx
    rax = t158;

    // 0x1412ce863: add rdx, rax
    rdx = t159;

    // 0x1412ce86b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6113;

    // 0x1412ce86f: mov rdx, r8
    rdx = v7496;

    // 0x1412ce872: mov r10, qword ptr [rbp - 0x130]
    r10 = v5090;

    // 0x1412ce879: or rdx, r10
    rdx = v7500;

    // 0x1412ce87c: lea rax, [r8 + r10]
    rax = v7500;

    // 0x1412ce880: mov rsi, rax
    rsi = v7509;

    // 0x1412ce890: mov rdi, r8
    rdi = v7496;

    // 0x1412ce896: and rsi, rdx
    rsi = t160;

    // 0x1412ce89d: mov rcx, r10
    rcx = v7500;

    // 0x1412ce8a0: shr rcx, 0x23
    rcx = t161;

    // 0x1412ce8a7: or r9d, ecx
    r9 = t162;

    // 0x1412ce8ad: adc r8d, ecx
    r8 = t163;

    // 0x1412ce8b6: sbb r8d, r9d
    r8 = t164;

    // 0x1412ce8b9: shl r8, 0x23
    r8 = t165;

    // 0x1412ce8bd: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5077;

    // 0x1412ce8c4: sub rax, rdx
    rax = t166;

    // 0x1412ce8c7: add rax, r8
    rax = t167;

    // 0x1412ce8ca: imul rax, r15
    rax = v7623;

    // 0x1412ce8ce: add rax, rdx
    rax = t168;

    // 0x1412ce8e3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5569;

    // 0x1412ce8ed: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4076;

    // 0x1412ce8f7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3784;

    // 0x1412ce8fe: imul rax, rdi
    rax = t169;

    // 0x1412ce902: sub rdx, rax
    rdx = t170;

    // 0x1412ce905: mov rsi, rdx
    rsi = v7682;

    // 0x1412ce912: add rdx, rsi
    rdx = t171;

    // 0x1412ce915: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4856;

    // 0x1412ce91c: or rsi, r14
    rsi = t172;

    // 0x1412ce91f: or rsi, r15
    rsi = t173;

    // 0x1412ce922: imul rsi, rdx
    rsi = t174;

    // 0x1412ce926: add rax, qword ptr [rbp - 0x50]
    rax = t175;

    // 0x1412ce92a: add rax, rsi
    rax = t176;

    // 0x1412ce935: mov rax, qword ptr [rbp - 0x140]
    rax = v4944;

    // 0x1412ce967: sub r10, qword ptr [rbp - 0xc0]
    r10 = t177;

    // 0x1412ce96e: imul rax, rdi
    rax = t178;

    // 0x1412ce972: mov r14, rdi
    r14 = v7676;

    // 0x1412ce975: sub r10, rax
    r10 = t179;

    // 0x1412ce982: add r10, rdx
    r10 = t180;

    // 0x1412ce985: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4374;

    // 0x1412ce989: or rdx, qword ptr [rbp - 0x18]
    rdx = t181;

    // 0x1412ce98d: imul rdx, r10
    rdx = t182;

    // 0x1412ce991: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4525;

    // 0x1412ce998: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4806;

    // 0x1412ce99c: or rsi, r8
    rsi = v7833;

    // 0x1412ce9a3: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5015;

    // 0x1412ce9aa: sub rdi, rax
    rdi = t183;

    // 0x1412ce9ad: sub rdi, rdx
    rdi = t184;

    // 0x1412ce9b0: imul rdi, rsi
    rdi = v7863;

    // 0x1412ce9b4: or r15, r13
    r15 = v7058;

    // 0x1412ce9b7: sub r10, rdx
    r10 = t185;

    // 0x1412ce9ba: sub r10, rdi
    r10 = t186;

    // 0x1412ce9bd: imul r10, r15
    r10 = v7890;

    // 0x1412ce9c1: add rax, qword ptr [rbp - 0x28]
    rax = t187;

    // 0x1412ce9c5: add rax, rdx
    rax = t188;

    // 0x1412ce9c8: add rax, rdi
    rax = t189;

    // 0x1412ce9cb: add rax, r10
    rax = t190;

    // 0x1412ce9d6: mov rax, qword ptr [rbp - 0x158]
    rax = v5034;

    // 0x1412ce9e5: mov rax, qword ptr [rbp - 0xc8]
    rax = v5103;

    // 0x1412ce9ec: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5959;

    // 0x1412ce9f3: sub rax, rcx
    rax = t191;

    // 0x1412ce9f6: imul rax, rbx
    rax = t192;

    // 0x1412ce9fa: add rax, rcx
    rax = t193;

    // 0x1412cea05: mov r11, r12
    r11 = v7224;

    // 0x1412cea12: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5129;

    // 0x1412cea21: mov r9, qword ptr [rbp - 0x170]
    r9 = v5116;

    // 0x1412cea2b: mov rax, qword ptr [rbp - 0x90]
    rax = v2811;

    // 0x1412cea34: mov r13, qword ptr [rbp - 0x68]
    r13 = v2882;

    // 0x1412cea3b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3018;

    // 0x1412cea43: mov r12, qword ptr [rbp - 0x40]
    r12 = v3048;

    // 0x1412cea4c: mov dl, byte ptr [rbp - 4]
    rdx = t194;

    // 0x1412cea4f: and dl, byte ptr [rbp - 5]
    rdx = t195;

    // 0x1412cea52: and dl, byte ptr [rbp - 6]
    rdx = t196;

    // 0x1412cea55: movzx r10d, dl
    r10 = t197;

    // 0x1412cea59: and r10d, r13d
    r10 = t198;

    // 0x1412cea7b: or eax, r14d
    rax = t199;

    // 0x1412cea7e: or eax, r10d
    rax = t200;

    // 0x1412cea81: or eax, r8d
    rax = t200;

    // 0x1412cea84: or eax, edx
    rax = t201;

    // 0x1412cea86: mov r8, rax
    r8 = v8168;

    // 0x1412cea89: mul rcx
    rax = t202;
    rdx = t203;

    // 0x1412cea8c: imul r9, r8
    r9 = t204;

    // 0x1412cea90: add r9, rdx
    r9 = t205;

    // 0x1412cea93: add rax, rdi
    rax = t206;

    // 0x1412cea96: adc r9, rsi
    r9 = t207;

    // 0x1412ceaa7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6150;

    // 0x1412ceaae: add rcx, qword ptr [rbp - 0x108]
    rcx = t208;

    // 0x1412ceabf: add rax, rcx
    rax = t209;

    // 0x1412ceac2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6173;

    // 0x1412ceac9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4764;

    // 0x1412cead0: imul rcx, r10
    rcx = v8252;

    // 0x1412cead4: add rax, rcx
    rax = t210;

    // 0x1412ceae8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6662;

    // 0x1412ceaec: sub rax, rcx
    rax = t211;

    // 0x1412ceaef: add rcx, qword ptr [rbp - 0x38]
    rcx = t212;

    // 0x1412ceaf3: mov rdx, rcx
    rdx = v8291;

    // 0x1412ceb00: add rcx, rdx
    rcx = t213;

    // 0x1412ceb03: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4819;

    // 0x1412ceb0a: imul rax, r9
    rax = v8283;

    // 0x1412ceb0e: add rcx, rax
    rcx = t214;

    // 0x1412ceb22: imul rax, r14
    rax = t215;

    // 0x1412ceb30: imul rdx, r14
    rdx = t216;

    // 0x1412ceb3e: add rcx, rdx
    rcx = t217;

    // 0x1412ceb41: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8350;

    // 0x1412ceb46: sub rdx, rcx
    rdx = t218;

    // 0x1412ceb53: add rsi, rdx
    rsi = t219;

    // 0x1412ceb56: imul rsi, qword ptr [rbp - 0x48]
    rsi = t220;

    // 0x1412ceb5b: sub rdx, rsi
    rdx = t221;

    // 0x1412ceb68: add rdi, rdx
    rdi = t222;

    // 0x1412ceb6b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8394;

    // 0x1412ceb70: sub rdx, rdi
    rdx = t223;

    // 0x1412ceb7d: add r8, rdx
    r8 = t224;

    // 0x1412ceb80: imul r8, r9
    r8 = v8416;

    // 0x1412ceb84: sub rdx, r8
    rdx = t225;

    // 0x1412ceb91: add r9, rdx
    r9 = t226;

    // 0x1412ceb94: imul r9, r10
    r9 = v8438;

    // 0x1412ceb98: add rax, qword ptr [rbp - 0xf0]
    rax = t227;

    // 0x1412ceb9f: add rax, rcx
    rax = t228;

    // 0x1412ceba2: add rax, rsi
    rax = t229;

    // 0x1412ceba5: add rax, rdi
    rax = t230;

    // 0x1412ceba8: add rax, r8
    rax = t231;

    // 0x1412cebab: add rax, r9
    rax = t232;

    // 0x1412cebb8: add rcx, rax
    rcx = t233;

    // 0x1412cebbb: add rcx, qword ptr [rbp - 0x30]
    rcx = t234;

    // 0x1412cebbf: mov r12, r11
    r12 = v7993;

    // 0x1412cebc9: pop rbp
    rbp = v2057;

    // 0x1403cd7d4: mov rsp, r12
    rsp = v8516;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7216;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7374;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7477;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7635;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7730;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7749;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7926;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7945;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7974;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t235;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8260;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8550;

    // 0x14014ff7b: mov rax, rcx
    rax = v8544;

    // 0x14014ff88: mov r10, rsi
    r10 = v8679;

    // 0x14014ff8b: imul r10, r8
    r10 = t236;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8687;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t237;

    // 0x14014ff96: mov rcx, r10
    rcx = v8687;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t238;

    // 0x14014ff9d: shr rbx, cl
    rbx = t239;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8601;

    // 0x14014ffa3: xor rbx, r10
    rbx = t240;

    // 0x14014ffa6: imul rbx, r8
    rbx = t241;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t242;

    // 0x14014ffad: shl rax, 0x30
    rax = t243;

    // 0x14014ffb1: or rax, r9
    rax = t244;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t245;

    // 0x14014ffc9: neg rcx
    rcx = t246;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t247;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t248;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t249;

    // 0x14014fff8: imul rdx, rbx
    rdx = t250;

    // 0x140150003: sub r9, rdx
    r9 = t251;

    // 0x140150006: mov rdx, rax
    rdx = v8743;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x1403f0e83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14258646f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14258647d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142586492: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1412cd878: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412cd8a1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x1412cd8be: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb671ebb50cea5657;

    // 0x1412cd8c4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2852;

    // 0x1412cd8d4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb671ebb50cea5658;

    // 0x1412cd8dd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2882;

    // 0x1412cd8eb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1412cd90f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2952;

    // 0x1412cd92d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2982;

    // 0x1412cd93d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5a854e7b3382f108;

    // 0x1412cd943: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3018;

    // 0x1412cd953: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x165d1bb46267e76c;

    // 0x1412cd959: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3048;

    // 0x1412cd9c8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412cd9ce: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1412cd9db: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3067;

    // 0x1412cda07: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x5e;
    *(uint8_t*)0x7fff001fecae = 0xa7;
    *(uint8_t*)0x7fff001fecad = 0x33;
    *(uint8_t*)0x7fff001fecac = 0x19;
    *(uint8_t*)0x7fff001fecab = 0x5b;
    *(uint8_t*)0x7fff001fecaa = 0x3a;
    *(uint8_t*)0x7fff001feca9 = 0x6e;
    *(uint64_t*)0x7fff001feca8 = v3152;

    // 0x1412cda1b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412cda65: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412cda6e: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x1412cdad8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3489;

    // 0x1412cdaf1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3530;

    // 0x1412cdb24: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t336;
    *(uint8_t*)0x7fff001fedde = t337;
    *(uint8_t*)0x7fff001feddd = t338;
    *(uint8_t*)0x7fff001feddc = t339;
    *(uint8_t*)0x7fff001feddb = t340;
    *(uint8_t*)0x7fff001fedda = t341;
    *(uint8_t*)0x7fff001fedd9 = t342;
    *(uint64_t*)0x7fff001fedd8 = v3432;

    // 0x1412cdb3a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3628;

    // 0x1412cdb83: cmp r11, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x1412cdbb2: and edx, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x1412cdbb4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v3784;

    // 0x1412cdc0b: cmp r11, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x1412cdc12: mov byte ptr [rbp - 6], r8b
    *(uint8_t*)0x7fff001fee2a = t353;
    *(uint8_t*)0x7fff001fee2a = t353;

    // 0x1412cdc20: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t354;
    *(uint8_t*)0x7fff001fecbe = t355;
    *(uint8_t*)0x7fff001fecbd = t356;
    *(uint8_t*)0x7fff001fecbc = t357;
    *(uint8_t*)0x7fff001fecbb = t358;
    *(uint8_t*)0x7fff001fecba = t359;
    *(uint8_t*)0x7fff001fecb9 = t360;
    *(uint64_t*)0x7fff001fecb8 = v3817;

    // 0x1412cdc4c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t361;
    *(uint8_t*)0x7fff001fecb6 = t362;
    *(uint8_t*)0x7fff001fecb5 = t363;
    *(uint8_t*)0x7fff001fecb4 = t364;
    *(uint8_t*)0x7fff001fecb3 = t365;
    *(uint8_t*)0x7fff001fecb2 = t366;
    *(uint8_t*)0x7fff001fecb1 = t367;
    *(uint64_t*)0x7fff001fecb0 = v3862;

    // 0x1412cdc5d: cmp r14, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x1412cdc64: mov byte ptr [rbp - 5], sil
    *(uint8_t*)0x7fff001fee2b = t369;
    *(uint8_t*)0x7fff001fee2b = t369;

    // 0x1412cdca1: cmp r14, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x1412cdca7: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = t371;
    *(uint8_t*)0x7fff001fee2c = t371;

    // 0x1412cdd12: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4076;

    // 0x1412cdd48: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x68;
    *(uint8_t*)0x7fff001fecce = 0xdf;
    *(uint8_t*)0x7fff001feccd = 0x4;
    *(uint8_t*)0x7fff001feccc = 0xfd;
    *(uint8_t*)0x7fff001feccb = 0x64;
    *(uint8_t*)0x7fff001fecca = 0xa5;
    *(uint8_t*)0x7fff001fecc9 = 0xe4;
    *(uint64_t*)0x7fff001fecc8 = v4172;

    // 0x1412cdda1: movzx eax, sil
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1412cdda5: and eax, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x1412cdda8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v4374;

    // 0x1412cde22: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4525;

    // 0x1412cde40: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x58a5536e39e454ad;

    // 0x1412cde47: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1412cde84: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xba77251bed3022da;

    // 0x1412cde8b: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1412cdecb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3ade1561ab84d04e;

    // 0x1412cded1: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412cdeed: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4764;

    // 0x1412cdefe: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t379;
    *(uint8_t*)0x7fff001fed7a = t380;
    *(uint8_t*)0x7fff001fed79 = t381;
    *(uint64_t*)0x7fff001fed78 = v4786;

    // 0x1412cdf08: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4806;

    // 0x1412cdf10: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4819;

    // 0x1412cdf1d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4834;

    // 0x1412cdf2b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4856;

    // 0x1412cdf35: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4852;

    // 0x1412cdf87: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t386;
    *(uint8_t*)0x7fff001fecf6 = t387;
    *(uint8_t*)0x7fff001fecf5 = t388;
    *(uint8_t*)0x7fff001fecf4 = t389;
    *(uint8_t*)0x7fff001fecf3 = t390;
    *(uint8_t*)0x7fff001fecf2 = t391;
    *(uint8_t*)0x7fff001fecf1 = t392;
    *(uint64_t*)0x7fff001fecf0 = v4944;

    // 0x1412cdf9b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x6b;
    *(uint8_t*)0x7fff001fed9e = 0x43;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x9;
    *(uint8_t*)0x7fff001fed9b = 0x9;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0x69;
    *(uint64_t*)0x7fff001fed98 = v4961;

    // 0x1412cdfaa: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x6b;
    *(uint8_t*)0x7fff001fed76 = 0x43;
    *(uint8_t*)0x7fff001fed75 = 0xe9;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0x9;
    *(uint8_t*)0x7fff001fed72 = 0xd7;
    *(uint8_t*)0x7fff001fed71 = 0x59;
    *(uint64_t*)0x7fff001fed70 = v4981;

    // 0x1412cdfbe: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2f;
    *(uint8_t*)0x7fff001fed1e = 0xd3;
    *(uint8_t*)0x7fff001fed1d = 0xf0;
    *(uint8_t*)0x7fff001fed1c = 0x8d;
    *(uint8_t*)0x7fff001fed1b = 0xe7;
    *(uint8_t*)0x7fff001fed1a = 0xf8;
    *(uint8_t*)0x7fff001fed19 = 0x83;
    *(uint64_t*)0x7fff001fed18 = v4996;

    // 0x1412cdfcc: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x59;
    *(uint8_t*)0x7fff001fece6 = 0x7d;
    *(uint8_t*)0x7fff001fece5 = 0xfa;
    *(uint8_t*)0x7fff001fece4 = 0x4c;
    *(uint8_t*)0x7fff001fece3 = 0x24;
    *(uint8_t*)0x7fff001fece2 = 0xbf;
    *(uint8_t*)0x7fff001fece1 = 0x6e;
    *(uint64_t*)0x7fff001fece0 = v5015;

    // 0x1412cdfdb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5034;

    // 0x1412cdfe5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xd0;
    *(uint8_t*)0x7fff001fedfe = 0xc;
    *(uint8_t*)0x7fff001fedfd = 0x42;
    *(uint8_t*)0x7fff001fedfc = 0x37;
    *(uint8_t*)0x7fff001fedfb = 0xeb;
    *(uint8_t*)0x7fff001fedfa = 0x2c;
    *(uint8_t*)0x7fff001fedf9 = 0x2;
    *(uint64_t*)0x7fff001fedf8 = v5049;

    // 0x1412cdfed: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t393;
    *(uint8_t*)0x7fff001fed0e = t394;
    *(uint8_t*)0x7fff001fed0d = t395;
    *(uint8_t*)0x7fff001fed0c = t396;
    *(uint8_t*)0x7fff001fed0b = t397;
    *(uint8_t*)0x7fff001fed0a = t398;
    *(uint8_t*)0x7fff001fed09 = t399;
    *(uint64_t*)0x7fff001fed08 = v5062;

    // 0x1412ce002: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v5077;

    // 0x1412ce010: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t407;
    *(uint8_t*)0x7fff001fed06 = t408;
    *(uint8_t*)0x7fff001fed05 = t409;
    *(uint8_t*)0x7fff001fed04 = t410;
    *(uint8_t*)0x7fff001fed03 = t411;
    *(uint8_t*)0x7fff001fed02 = t412;
    *(uint8_t*)0x7fff001fed01 = t413;
    *(uint64_t*)0x7fff001fed00 = v5090;

    // 0x1412ce01e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t414;
    *(uint8_t*)0x7fff001fed6e = t415;
    *(uint8_t*)0x7fff001fed6d = t416;
    *(uint8_t*)0x7fff001fed6c = t417;
    *(uint8_t*)0x7fff001fed6b = t418;
    *(uint8_t*)0x7fff001fed6a = t419;
    *(uint8_t*)0x7fff001fed69 = t420;
    *(uint64_t*)0x7fff001fed68 = v5103;

    // 0x1412ce02c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5116;

    // 0x1412ce03a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5129;

    // 0x1412ce045: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v5142;

    // 0x1412ce050: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t428;
    *(uint8_t*)0x7fff001fed16 = t429;
    *(uint8_t*)0x7fff001fed15 = t430;
    *(uint8_t*)0x7fff001fed14 = t431;
    *(uint8_t*)0x7fff001fed13 = t432;
    *(uint8_t*)0x7fff001fed12 = t433;
    *(uint8_t*)0x7fff001fed11 = t434;
    *(uint64_t*)0x7fff001fed10 = v5155;

    // 0x1412ce070: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fec90 = v5174;

    // 0x1412ce15f: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0xf057903578738799;

    // 0x1412ce1e2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0xbb;
    *(uint8_t*)0x7fff001fed35 = 0x77;
    *(uint8_t*)0x7fff001fed34 = 0xb0;
    *(uint8_t*)0x7fff001fed33 = 0xbe;
    *(uint8_t*)0x7fff001fed32 = 0x19;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5569;

    // 0x1412ce1f6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x6f;
    *(uint8_t*)0x7fff001fede6 = 0xdb;
    *(uint8_t*)0x7fff001fede5 = 0xb0;
    *(uint8_t*)0x7fff001fede4 = 0xc7;
    *(uint8_t*)0x7fff001fede3 = 0x78;
    *(uint8_t*)0x7fff001fede2 = 0x38;
    *(uint8_t*)0x7fff001fede1 = 0x88;
    *(uint64_t*)0x7fff001fede0 = v5589;

    // 0x1412ce204: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec97 = 0x6f;
    *(uint8_t*)0x7fff001fec96 = 0xdb;
    *(uint8_t*)0x7fff001fec95 = 0xb0;
    *(uint8_t*)0x7fff001fec94 = 0xc7;
    *(uint8_t*)0x7fff001fec93 = 0x78;
    *(uint8_t*)0x7fff001fec92 = 0x38;
    *(uint64_t*)0x7fff001fec90 = v5589;

    // 0x1412ce2d9: mov word ptr [rsi + rcx], dx
    *(uint8_t*)0x7fff001fec91 = 0x88;
    *(uint16_t*)0x7fff001fec90 = 0x88d2;

    // 0x1412ce30e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x22;
    *(uint8_t*)0x7fff001fed2e = 0xc8;
    *(uint8_t*)0x7fff001fed2d = 0xf;
    *(uint8_t*)0x7fff001fed2c = 0xee;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0x66;
    *(uint8_t*)0x7fff001fed29 = 0x8f;
    *(uint64_t*)0x7fff001fed28 = v5880;

    // 0x1412ce354: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x78;
    *(uint8_t*)0x7fff001fed3a = 0x38;
    *(uint8_t*)0x7fff001fed39 = 0x88;
    *(uint64_t*)0x7fff001fed38 = v5959;

    // 0x1412ce365: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v5075;

    // 0x1412ce3e7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6113;

    // 0x1412ce3fa: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t435;
    *(uint8_t*)0x7fff001fedd6 = t436;
    *(uint8_t*)0x7fff001fedd5 = t437;
    *(uint8_t*)0x7fff001fedd4 = t438;
    *(uint8_t*)0x7fff001fedd3 = t439;
    *(uint8_t*)0x7fff001fedd2 = t440;
    *(uint8_t*)0x7fff001fedd1 = t441;
    *(uint64_t*)0x7fff001fedd0 = v6132;

    // 0x1412ce402: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t442;
    *(uint8_t*)0x7fff001fed56 = t443;
    *(uint8_t*)0x7fff001fed55 = t444;
    *(uint8_t*)0x7fff001fed54 = t445;
    *(uint8_t*)0x7fff001fed53 = t446;
    *(uint8_t*)0x7fff001fed52 = t447;
    *(uint8_t*)0x7fff001fed51 = t448;
    *(uint64_t*)0x7fff001fed50 = v6150;

    // 0x1412ce410: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t449;
    *(uint8_t*)0x7fff001fed4e = t450;
    *(uint8_t*)0x7fff001fed4d = t451;
    *(uint8_t*)0x7fff001fed4c = t452;
    *(uint8_t*)0x7fff001fed4b = t453;
    *(uint8_t*)0x7fff001fed4a = t454;
    *(uint8_t*)0x7fff001fed49 = t455;
    *(uint64_t*)0x7fff001fed48 = v6173;

    // 0x1412ce51b: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6488;

    // 0x1412ce51f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0x75;
    *(uint8_t*)0x7fff001feda5 = 0x93;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0x92;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0x21;
    *(uint64_t*)0x7fff001feda0 = v2811;

    // 0x1412ce5bf: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v6662;

    // 0x1412ce728: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t463;
    *(uint8_t*)0x7fff001fee06 = t464;
    *(uint8_t*)0x7fff001fee05 = t465;
    *(uint8_t*)0x7fff001fee04 = t466;
    *(uint8_t*)0x7fff001fee03 = t467;
    *(uint8_t*)0x7fff001fee02 = t468;
    *(uint8_t*)0x7fff001fee01 = t469;
    *(uint64_t*)0x7fff001fee00 = v7064;

    // 0x1412ce781: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xd0;
    *(uint8_t*)0x7fff001fee0e = 0x2c;
    *(uint8_t*)0x7fff001fee0d = 0xf;
    *(uint8_t*)0x7fff001fee0c = 0x72;
    *(uint8_t*)0x7fff001fee0b = 0x18;
    *(uint8_t*)0x7fff001fee0a = 0x7;
    *(uint8_t*)0x7fff001fee09 = 0x7c;
    *(uint64_t*)0x7fff001fee08 = v7169;

    // 0x1412ce799: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v7064;

    // 0x1412ce79d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v7216;

    // 0x1412ce815: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v7374;

    // 0x1412ce866: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
    *(uint64_t*)0x7fff001fee90 = v7477;

    // 0x1412ce8a7: or r9d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1412ce8aa: cmp rsi, rdi
    *(bytes<0>*)<sym> = v7532;

    // 0x1412ce8ad: adc r8d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1412ce8b3: cmp rsi, rax
    *(bytes<0>*)<sym> = v7532;

    // 0x1412ce8b6: sbb r8d, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x1412ce8d1: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t494;
    *(uint8_t*)0x7fff001fef2e = t495;
    *(uint8_t*)0x7fff001fef2d = t496;
    *(uint8_t*)0x7fff001fef2c = t497;
    *(uint8_t*)0x7fff001fef2b = t498;
    *(uint8_t*)0x7fff001fef2a = t499;
    *(uint8_t*)0x7fff001fef29 = t500;
    *(uint64_t*)0x7fff001fef28 = v7635;

    // 0x1412ce92d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v7730;

    // 0x1412ce93c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t508;
    *(uint8_t*)0x7fff001fef3e = t509;
    *(uint8_t*)0x7fff001fef3d = t510;
    *(uint8_t*)0x7fff001fef3c = t511;
    *(uint8_t*)0x7fff001fef3b = t512;
    *(uint8_t*)0x7fff001fef3a = t513;
    *(uint8_t*)0x7fff001fef39 = t514;
    *(uint64_t*)0x7fff001fef38 = v7749;

    // 0x1412ce99f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7835;

    // 0x1412ce9ce: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t515;
    *(uint8_t*)0x7fff001fef46 = t516;
    *(uint8_t*)0x7fff001fef45 = t517;
    *(uint8_t*)0x7fff001fef44 = t518;
    *(uint8_t*)0x7fff001fef43 = t519;
    *(uint8_t*)0x7fff001fef42 = t520;
    *(uint8_t*)0x7fff001fef41 = t521;
    *(uint64_t*)0x7fff001fef40 = v7926;

    // 0x1412ce9dd: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7945;

    // 0x1412ce9fd: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t522;
    *(uint8_t*)0x7fff001fef9e = t523;
    *(uint8_t*)0x7fff001fef9d = t524;
    *(uint8_t*)0x7fff001fef9c = t525;
    *(uint8_t*)0x7fff001fef9b = t526;
    *(uint8_t*)0x7fff001fef9a = t527;
    *(uint8_t*)0x7fff001fef99 = t528;
    *(uint64_t*)0x7fff001fef98 = v7974;

    // 0x1412cea55: movzx r10d, dl
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x1412cea59: and r10d, r13d
    *(bytes<0>*)<sym> = t531;

    // 0x1412cea7b: or eax, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x1412cea7e: or eax, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1412cea84: or eax, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1412cea99: mov qword ptr [r11 + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t535;
    *(uint8_t*)0x7fff001fefae = t536;
    *(uint8_t*)0x7fff001fefad = t537;
    *(uint8_t*)0x7fff001fefac = t538;
    *(uint8_t*)0x7fff001fefab = t539;
    *(uint8_t*)0x7fff001fefaa = t540;
    *(uint8_t*)0x7fff001fefa9 = t541;
    *(uint64_t*)0x7fff001fefa8 = v8202;

    // 0x1412ceaa0: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t542;
    *(uint8_t*)0x7fff001fefa6 = t543;
    *(uint8_t*)0x7fff001fefa5 = t544;
    *(uint8_t*)0x7fff001fefa4 = t545;
    *(uint8_t*)0x7fff001fefa3 = t546;
    *(uint8_t*)0x7fff001fefa2 = t547;
    *(uint8_t*)0x7fff001fefa1 = t548;
    *(uint64_t*)0x7fff001fefa0 = v8194;

    // 0x1412cead7: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v8260;

    // 0x1412ceb11: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t556;
    *(uint8_t*)0x7fff001fefde = t557;
    *(uint8_t*)0x7fff001fefdd = t558;
    *(uint8_t*)0x7fff001fefdc = t559;
    *(uint8_t*)0x7fff001fefdb = t560;
    *(uint8_t*)0x7fff001fefda = t561;
    *(uint8_t*)0x7fff001fefd9 = t562;
    *(uint64_t*)0x7fff001fefd8 = v8317;

    // 0x1403cd7d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403cd7dc;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t563;

    // 0x1403cd7e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403cd7e8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v8556;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v8564;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v8596;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v8594;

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
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;
```
