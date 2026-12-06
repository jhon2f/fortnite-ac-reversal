# Devirtualized pseudocode — chain driver_140433a6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433a6c` |
| seed | `0x20789c25848937ff` |
| insns_emulated | `4000` |
| expected_insns | `10471` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1417db219` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3589 |
| raw mem_writes | 2659 |
| stmts after lifting | 6248 |
| constant-only writes before fold | 4511 |
| constant-only writes after fold  | 4511 |
| byte-stores coalesced | 264 |
| stmts killed by DCE | 3035 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa
   rdx = 0xb5c96d1453334aab
   r12 = 0xffffffffffffffff
   r13 = 0xffffffffffff
   rsp = 0x7fff001fea80
   rip = 0x1417db21d
```

## CSE common sub-expressions

```
    t1 = (v3142 & v3140)
    t2 = (0x26 + v3138)
    t3 = (v3151 & v3140)
    t4 = (v3160 >> 0x27)
    t5 = zext<?>(v3190)
    t6 = zext<?>(v3193)
    t7 = (v3194 << 0x27)
    t8 = (v3202 | v3153)
    t9 = (v3162 ^ v3216)
   t10 = (v3220 * v3216)
   t11 = (v3231 >> 0x3c)
   t12 = (v3240 >> 0x20)
   t13 = (v3242 >> (zext<64>(extract<7:0>(v3233)) & 0x3f))
   t14 = (v3249 ^ v3227)
   t15 = (v3265 ^ v3263)
   t16 = (v3267 * v3263)
   t17 = (v3278 >> 0x3c)
   t18 = (v3289 >> 0x20)
   t19 = (v3291 >> (zext<64>(extract<7:0>(v3280)) & 0x3f))
   t20 = (v3256 * v3216)
   t21 = (v3298 ^ v3274)
   t22 = (v3309 * v3263)
   t23 = (v3320 - v3209)
   t24 = (v3209 - v2840)
   t25 = (v3316 ^ v3305)
   t26 = concat(0x0, ((v3371 == 1) ? 0x1 : 0x0))
   t27 = (v3377 ^ v3375)
   t28 = (v3390 * v3375)
   t29 = (v3401 >> 0x3c)
   t30 = (v3410 >> 0x20)
   t31 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
   t32 = (v3419 ^ v3397)
   t33 = (v3426 * v3375)
   t34 = (v3433 ^ v3305)
   t35 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3474)
   t37 = (v3493 ^ v3491)
   t38 = (v3495 * v3491)
   t39 = (v3506 >> 0x3c)
   t40 = (v3515 >> 0x20)
   t41 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t42 = (v3524 ^ v3502)
   t43 = (v3531 * v3491)
   t44 = (v3538 ^ v3305)
   t45 = concat(0x0, ((v3564 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3575)
   t47 = (v3580 ^ v3578)
   t48 = (v3582 * v3578)
   t49 = (v3593 >> 0x3c)
   t50 = (v3602 >> 0x20)
   t51 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t52 = (v3611 ^ v3589)
   t53 = (v3627 ^ v3625)
   t54 = (v3629 * v3625)
   t55 = (v3640 >> 0x3c)
   t56 = (v3649 >> 0x20)
   t57 = (v3651 >> (zext<64>(extract<7:0>(v3642)) & 0x3f))
   t58 = (v3618 * v3578)
   t59 = (v3658 ^ v3636)
   t60 = (v3669 * v3625)
   t61 = (v3665 ^ v3676)
   t62 = (v3689 ^ v3687)
   t63 = (v3702 * v3687)
   t64 = (v3713 >> 0x3c)
   t65 = (v3722 >> 0x20)
   t66 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t67 = (v3738 ^ v3680)
   t68 = (v3731 ^ v3709)
   t69 = (v3747 * v3687)
   t70 = (v3754 ^ v3676)
   t71 = (v3776 ^ v3758)
   t72 = zext<?>(v3785)
   t73 = (v3778 | v3740)
   t74 = concat(0x0, ((v3816 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v3965)
   t76 = (v3977 ^ v3975)
   t77 = (v3979 * v3975)
   t78 = (v3990 >> 0x3c)
   t79 = (v3999 >> 0x20)
   t80 = (v4001 >> (zext<64>(extract<7:0>(v3992)) & 0x3f))
   t81 = (v4008 ^ v3986)
   t82 = (v4041 * v3975)
   t83 = (v4048 ^ v3676)
   t84 = concat(0x0, ((v4067 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4082)
   t86 = zext<?>(v4103)
   t87 = (v4104 * v3322)
   t88 = (v4111 + v3341)
   t89 = (v5333 ^ v5329)
   t90 = (v5335 * v5329)
   t91 = (v5346 >> 0x3c)
   t92 = (v5355 >> 0x20)
   t93 = (v5357 >> (zext<64>(extract<7:0>(v5348)) & 0x3f))
   t94 = (v5364 ^ v5342)
   t95 = (v5380 ^ v5378)
   t96 = (v5382 * v5378)
   t97 = (v5393 >> 0x3c)
   t98 = (v5402 >> 0x20)
   t99 = (v5404 >> (zext<64>(extract<7:0>(v5395)) & 0x3f))
  t100 = (v5371 * v5329)
  t101 = (v5411 ^ v5389)
  t102 = (v5422 * v5378)
  t103 = (v5418 ^ v5429)
  t104 = (v5474 ^ v5467)
  t105 = (v5489 ^ v5487)
  t106 = (v5491 * v5487)
  t107 = (v5502 >> 0x3c)
  t108 = (v5511 >> 0x20)
  t109 = (v5513 >> (zext<64>(extract<7:0>(v5504)) & 0x3f))
  t110 = (v5520 ^ v5498)
  t111 = (v5527 * v5487)
  t112 = (v5534 ^ v5429)
  t113 = (v5545 ^ v5538)
  t114 = (v5547 | v5476)
  t115 = concat(0x8b39458e966725, ((v5563 == 1) ? 0x1 : 0x0))
  t116 = (v5569 ^ v5567)
  t117 = (v5571 * v5567)
  t118 = (v5582 >> 0x3c)
  t119 = (v5591 >> 0x20)
  t120 = (v5593 >> (zext<64>(extract<7:0>(v5584)) & 0x3f))
  t121 = (v5600 ^ v5578)
  t122 = (v5607 * v5567)
  t123 = (v5614 ^ v5429)
  t124 = concat(0x0, ((v5640 == 1) ? 0x1 : 0x0))
  t125 = (v5661 ^ v5659)
  t126 = (v5663 * v5659)
  t127 = (v5674 >> 0x3c)
  t128 = (v5683 >> 0x20)
  t129 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
  t130 = (v5692 ^ v5670)
  t131 = (v5699 * v5659)
  t132 = (v5706 ^ v5429)
  t133 = (v5754 + v5746)
  t134 = (v5766 ^ v5764)
  t135 = (v5768 * v5764)
  t136 = (v5779 >> 0x3c)
  t137 = (v5788 >> 0x20)
  t138 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
  t139 = (v5797 ^ v5775)
  t140 = (v5804 * v5764)
  t141 = (v5811 ^ v3676)
  t142 = (v5832 ^ v5830)
  t143 = (v5834 * v5830)
  t144 = (v5845 >> 0x3c)
  t145 = (v5854 >> 0x20)
  t146 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t147 = (v5863 ^ v5841)
  t148 = (v5870 * v5830)
  t149 = (v5877 ^ v3305)
  t150 = (v5957 + v6010)
  t151 = (v6026 + v6061)
  t152 = (v6213 * v6215)
  t153 = (v6217 + v6195)
  t154 = (v6195 + v6215)
  t155 = (v6189 + v6304)
  t156 = (v6221 - v6304)
  t157 = (v6229 - v6304)
  t158 = zext<?>(v6410)
  t159 = zext<?>(v6429)
  t160 = concat(extract<63:8>(v6430), (((v4067 == 1) ? 0x1 : 0x0) & v3972))
  t161 = zext<?>(v6440)
  t162 = concat(0x0, ((v5481 == 0) ? 0x1 : 0x0))
  t163 = concat(0x0, (((v5481 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0)))
  t164 = concat(0x0, (0x1 | ((v5640 == 0) ? 0x1 : 0x0)))
  t165 = concat(0x0, ((0x1 | ((v5640 == 0) ? 0x1 : 0x0)) | (((v5481 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0))))
  t166 = zext<?>(v6483)
  t167 = zext<?>(v6486)
  t168 = zext<?>(v6495)
  t169 = (v6639 * v6635)
  t170 = (v6641 - v6628)
  t171 = (v6645 + v6653)
  t172 = (v6637 & 0xffffffffffffff00)
  t173 = (v6715 | v6708)
  t174 = (v6726 * v6717)
  t175 = (v6732 + v6628)
  t176 = (v6653 - v6734)
  t177 = (v6728 + v6753)
  t178 = (v6773 - v6734)
  t179 = (v6791 + v6783)
  t180 = (v6805 ^ v6801)
  t181 = (v6807 * v6801)
  t182 = (v6818 >> 0x3c)
  t183 = (v6827 >> 0x20)
  t184 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t185 = zext<?>(v6843)
  t186 = zext<?>(v6851)
  t187 = (v6858 ^ v6856)
  t188 = (v6860 * v6856)
  t189 = (v6871 >> 0x3c)
  t190 = (v6867 >> 0x20)
  t191 = (v6882 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t192 = zext<?>(v6896)
  t193 = zext<?>(v6904)
  t194 = zext<?>(v6909)
  t195 = concat(extract<63:8>(v6910), (extract<7:0>(v6909) ^ 0xcc))
  t196 = concat(extract<63:8>(v6910), ((extract<7:0>(v6909) ^ 0xcc) + 0xe8))
  t197 = zext<?>(v6933)
  t198 = (v6934 | v6724)
  t199 = (v6943 * v6936)
  t200 = (v6945 + v6753)
  t201 = (v6936 * v6635)
  t202 = (v6957 + v6753)
  t203 = (v6973 ^ v6969)
  t204 = (v6975 * v6969)
  t205 = (v6986 >> 0x3c)
  t206 = (v6995 >> 0x20)
  t207 = (v6997 >> (zext<64>(extract<7:0>(v6988)) & 0x3f))
  t208 = (v6971 ^ v7011)
  t209 = (v7013 * v7011)
  t210 = (v7024 >> 0x3c)
  t211 = (v7033 >> 0x20)
  t212 = (v7035 >> (zext<64>(extract<7:0>(v7026)) & 0x3f))
  t213 = (v7004 ^ v6982)
  t214 = (v7049 * v6969)
  t215 = (v7042 ^ v7020)
  t216 = (v7060 * v7011)
  t217 = (v7067 ^ v7056)
  t218 = (v7078 ^ v7071)
  t219 = (v7080 * v6635)
  t220 = (v7087 - v7158)
  t221 = (v7200 + v7192)
  t222 = (v7242 + v7234)
  t223 = (v7361 ^ v7071)
  t224 = (v7370 + v7363)
  t225 = (v7404 & v7406)
  t226 = (v7372 + v7279)
  t227 = (v7415 & v7406)
  t228 = (v7372 >> 0x27)
  t229 = zext<?>(v7448)
  t230 = (v7449 << 0x27)
  t231 = (v7457 | v7417)
  t232 = (v7279 - v7464)
  t233 = (v7479 * v7471)
  t234 = (v7541 + v7539)
  t235 = (v7543 & v7406)
  t236 = (v7552 + 0x28)
  t237 = (v7554 & v7406)
  t238 = concat(0x0, (((~(v7578) & ~(v7582)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7607)
  t240 = (v7608 << 0x27)
  t241 = (v7616 | v7562)
  t242 = (v7630 * v7623)
  t243 = (v7636 * v7623)
  t244 = (v7638 + v3894)
  t245 = (v7679 + v7632)
  t246 = (v7757 * v7759)
  t247 = (v7759 - v7765)
  t248 = (v7761 - v7765)
  t249 = (v7765 + v7779)
  t250 = (v7783 - v7779)
  t251 = (v7767 - v7779)
  t252 = concat(extract<63:8>(v7839), ((v5640 == 0) ? 0x1 : 0x0))
  t253 = concat(extract<63:8>(v7839), (((v5640 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0)))
  t254 = concat(0x0, (0x1 | ((v5481 == 0) ? 0x1 : 0x0)))
  t255 = concat(0x0, ((0x1 | ((v5481 == 0) ? 0x1 : 0x0)) | (((v5640 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0))))
  t256 = zext<?>(v7884)
  t257 = (v7896 * v7889)
  t258 = (v7902 + v7898)
  t259 = (v7904 * v7539)
  t260 = (v8044 - v8040)
  t261 = (v8054 + v8046)
  t262 = (v8141 + v8149)
  t263 = (v8171 + v8179)
  t264 = zext<?>(v8242)
  t265 = (v8250 * v8257)
  t266 = (v8259 + v3008)
  t267 = (v8271 + v8263)
  t268 = (v8273 + v6088)
  t269 = (v8647 - v8574)
  t270 = (v8651 + v8708)
  t271 = (v8684 + v8718)
  t272 = (v8770 - v8576)
  t273 = (v8772 + v8708)
  t274 = (v8718 + v8576)
  t275 = concat(extract<63:8>(v8576), 0x0)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2403)
  t340 = extract<55:48>(v2403)
  t341 = extract<47:40>(v2403)
  t342 = extract<39:32>(v2403)
  t343 = extract<31:24>(v2403)
  t344 = extract<23:16>(v2403)
  t345 = extract<15:8>(v2403)
  t346 = extract<63:56>(v2059)
  t347 = extract<55:48>(v2059)
  t348 = extract<47:40>(v2059)
  t349 = extract<39:32>(v2059)
  t350 = extract<31:24>(v2059)
  t351 = extract<23:16>(v2059)
  t352 = extract<15:8>(v2059)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = extract<63:56>(v3164)
  t361 = extract<55:48>(v3164)
  t362 = extract<47:40>(v3164)
  t363 = extract<39:32>(v3164)
  t364 = extract<31:24>(v3164)
  t365 = extract<23:16>(v3164)
  t366 = extract<15:8>(v3164)
  t367 = (v3153 - v3144)
  t368 = extract<31:0>(v3164)
  t369 = (v3190 + zext<?>(v3184))
  t370 = extract<63:56>(v3322)
  t371 = extract<55:48>(v3322)
  t372 = extract<47:40>(v3322)
  t373 = extract<39:32>(v3322)
  t374 = extract<31:24>(v3322)
  t375 = extract<23:16>(v3322)
  t376 = extract<15:8>(v3322)
  t377 = (v3349 - v3356)
  t378 = extract<63:56>(v3218)
  t379 = extract<55:48>(v3218)
  t380 = extract<47:40>(v3218)
  t381 = extract<39:32>(v3218)
  t382 = extract<31:24>(v3218)
  t383 = extract<23:16>(v3218)
  t384 = extract<15:8>(v3218)
  t385 = extract<63:56>(v3305)
  t386 = extract<55:48>(v3305)
  t387 = extract<47:40>(v3305)
  t388 = extract<39:32>(v3305)
  t389 = extract<31:24>(v3305)
  t390 = extract<23:16>(v3305)
  t391 = extract<15:8>(v3305)
  t392 = (v3437 - v3455)
  t393 = (extract<31:0>(v3373) & extract<31:0>(v3472))
  t394 = extract<31:24>(v3474)
  t395 = extract<23:16>(v3474)
  t396 = extract<15:8>(v3474)
  t397 = (v3542 - v3549)
  t398 = ((v3564 == 1) ? 0x1 : 0x0)
  t399 = extract<31:0>(v3566)
  t400 = extract<31:0>(v2050)
  t401 = extract<63:56>(v3576)
  t402 = extract<55:48>(v3576)
  t403 = extract<47:40>(v3576)
  t404 = extract<39:32>(v3576)
  t405 = extract<63:56>(v3676)
  t406 = extract<55:48>(v3676)
  t407 = extract<47:40>(v3676)
  t408 = extract<39:32>(v3676)
  t409 = extract<31:24>(v3676)
  t410 = extract<23:16>(v3676)
  t411 = extract<15:8>(v3676)
  t412 = (v3474 & extract<31:0>(v3566))
  t413 = extract<63:56>(v3786)
  t414 = extract<55:48>(v3786)
  t415 = extract<47:40>(v3786)
  t416 = extract<39:32>(v3786)
  t417 = extract<31:24>(v3785)
  t418 = extract<23:16>(v3785)
  t419 = extract<15:8>(v3785)
  t420 = extract<63:56>(v3842)
  t421 = extract<55:48>(v3842)
  t422 = extract<47:40>(v3842)
  t423 = extract<39:32>(v3842)
  t424 = extract<31:24>(v3842)
  t425 = extract<23:16>(v3842)
  t426 = extract<15:8>(v3842)
  t427 = extract<63:56>(v3881)
  t428 = extract<55:48>(v3881)
  t429 = extract<47:40>(v3881)
  t430 = extract<39:32>(v3881)
  t431 = extract<31:24>(v3881)
  t432 = extract<23:16>(v3881)
  t433 = extract<15:8>(v3881)
  t434 = extract<63:56>(v3894)
  t435 = extract<55:48>(v3894)
  t436 = extract<47:40>(v3894)
  t437 = extract<39:32>(v3894)
  t438 = extract<31:24>(v3894)
  t439 = extract<23:16>(v3894)
  t440 = extract<15:8>(v3894)
  t441 = extract<63:56>(v3911)
  t442 = extract<55:48>(v3911)
  t443 = extract<47:40>(v3911)
  t444 = extract<39:32>(v3911)
  t445 = extract<31:24>(v3911)
  t446 = extract<23:16>(v3911)
  t447 = extract<15:8>(v3911)
  t448 = extract<31:0>(v3963)
  t449 = extract<63:56>(v3909)
  t450 = extract<55:48>(v3909)
  t451 = extract<47:40>(v3909)
  t452 = extract<39:32>(v3909)
  t453 = extract<31:24>(v3909)
  t454 = extract<23:16>(v3909)
  t455 = extract<15:8>(v3909)
  t456 = (v4052 - v4059)
  t457 = ((v4067 == 1) ? 0x1 : 0x0)
  t458 = extract<31:0>(v4071)
  t459 = (v3965 & extract<31:0>(v4071))
  t460 = extract<63:56>(v4083)
  t461 = extract<55:48>(v4083)
  t462 = extract<47:40>(v4083)
  t463 = extract<39:32>(v4083)
  t464 = extract<31:24>(v4082)
  t465 = extract<23:16>(v4082)
  t466 = extract<15:8>(v4082)
  t467 = (v3785 | v4082)
  t468 = (v5625 - v5632)
  t469 = ((v5640 == 0) ? 0x1 : 0x0)
  t470 = extract<63:56>(v5710)
  t471 = extract<55:48>(v5710)
  t472 = extract<47:40>(v5710)
  t473 = extract<39:32>(v5710)
  t474 = extract<31:24>(v5710)
  t475 = extract<23:16>(v5710)
  t476 = extract<15:8>(v5710)
  t477 = extract<63:56>(v5888)
  t478 = extract<55:48>(v5888)
  t479 = extract<47:40>(v5888)
  t480 = extract<39:32>(v5888)
  t481 = extract<31:24>(v5888)
  t482 = extract<23:16>(v5888)
  t483 = extract<15:8>(v5888)
  t484 = extract<63:56>(v6378)
  t485 = extract<55:48>(v6378)
  t486 = extract<47:40>(v6378)
  t487 = extract<39:32>(v6378)
  t488 = extract<31:24>(v6378)
  t489 = extract<23:16>(v6378)
  t490 = extract<15:8>(v6378)
  t491 = (((v4067 == 1) ? 0x1 : 0x0) & v3972)
  t492 = zext<?>(v6439)
  t493 = ((0x1 | ((v5640 == 0) ? 0x1 : 0x0)) | (((v5481 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0)))
  t494 = zext<?>(v6482)
  t495 = (0x53 & v6483)
  t496 = extract<7:0>(v6486)
  t497 = zext<?>(v6494)
  t498 = extract<63:56>(v6498)
  t499 = extract<55:48>(v6498)
  t500 = extract<47:40>(v6498)
  t501 = extract<39:32>(v6498)
  t502 = extract<31:24>(v6495)
  t503 = extract<23:16>(v6495)
  t504 = extract<15:8>(v6495)
  t505 = extract<63:56>(v6734)
  t506 = extract<55:48>(v6734)
  t507 = extract<47:40>(v6734)
  t508 = extract<39:32>(v6734)
  t509 = extract<31:24>(v6734)
  t510 = extract<23:16>(v6734)
  t511 = extract<15:8>(v6734)
  t512 = (extract<31:0>(v6814) ^ extract<31:0>(v6836))
  t513 = (0x723b5dd7 * v6843)
  t514 = (extract<31:0>(v6873) ^ extract<31:0>(v6889))
  t515 = (0xcd68a2c5 * v6896)
  t516 = (v6904 ^ v6851)
  t517 = ((extract<7:0>(v6909) ^ 0xcc) + 0xe8)
  t518 = zext<?>(v6932)
  t519 = extract<63:56>(v7256)
  t520 = extract<55:48>(v7256)
  t521 = extract<47:40>(v7256)
  t522 = extract<39:32>(v7256)
  t523 = extract<31:24>(v7256)
  t524 = extract<23:16>(v7256)
  t525 = extract<15:8>(v7256)
  t526 = (v7417 - v7408)
  t527 = ((extract<31:0>(v7433) + 0xff) + zext<?>(v7442))
  t528 = (v7541 - v7545)
  t529 = (v7562 - v7545)
  t530 = ((extract<31:0>(v7584) + extract<31:0>(v3164)) + zext<?>(v7601))
  t531 = extract<63:56>(v7683)
  t532 = extract<55:48>(v7683)
  t533 = extract<47:40>(v7683)
  t534 = extract<39:32>(v7683)
  t535 = extract<31:24>(v7683)
  t536 = extract<23:16>(v7683)
  t537 = extract<15:8>(v7683)
  t538 = extract<63:56>(v7839)
  t539 = extract<55:48>(v7839)
  t540 = extract<47:40>(v7839)
  t541 = extract<39:32>(v7839)
  t542 = extract<31:24>(v7839)
  t543 = extract<23:16>(v7839)
  t544 = extract<15:8>(v7839)
  t545 = ((0x1 | ((v5481 == 0) ? 0x1 : 0x0)) | (((v5640 == 0) ? 0x1 : 0x0) | ((v5552 == 0) ? 0x1 : 0x0)))
  t546 = zext<?>(v7883)
  t547 = extract<63:56>(v7912)
  t548 = extract<55:48>(v7912)
  t549 = extract<47:40>(v7912)
  t550 = extract<39:32>(v7912)
  t551 = extract<31:24>(v7912)
  t552 = extract<23:16>(v7912)
  t553 = extract<15:8>(v7912)
  t554 = (0x1 & v7884)
  t555 = extract<63:56>(v8299)
  t556 = extract<55:48>(v8299)
  t557 = extract<47:40>(v8299)
  t558 = extract<39:32>(v8299)
  t559 = extract<31:24>(v8299)
  t560 = extract<23:16>(v8299)
  t561 = extract<15:8>(v8299)
  t562 = extract<63:56>(v8546)
  t563 = extract<55:48>(v8546)
  t564 = extract<47:40>(v8546)
  t565 = extract<39:32>(v8546)
  t566 = extract<31:24>(v8546)
  t567 = extract<23:16>(v8546)
  t568 = extract<15:8>(v8546)
  t569 = extract<63:56>(v8574)
  t570 = extract<55:48>(v8574)
  t571 = extract<47:40>(v8574)
  t572 = extract<39:32>(v8574)
  t573 = extract<31:24>(v8574)
  t574 = extract<23:16>(v8574)
  t575 = extract<15:8>(v8574)
  t576 = extract<63:56>(v8576)
  t577 = extract<55:48>(v8576)
  t578 = extract<47:40>(v8576)
  t579 = extract<39:32>(v8576)
  t580 = extract<31:24>(v8576)
  t581 = extract<23:16>(v8576)
  t582 = extract<15:8>(v8576)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141670cc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14275c976: mov rbp, rsp
    rbp = v2770;

    // 0x14275c980: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14275c988: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14275c9c3: mov r13, rcx
    r13 = v2792;

    // 0x14275c9c6: mov rdx, rcx
    rdx = v2792;

    // 0x14275ca0d: mov r10, rcx
    r10 = v2911;

    // 0x14275ca2d: mov r11, rcx
    r11 = v2940;

    // 0x14275ca75: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14275cac8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14275cada: mov rax, rdx
    rax = v3138;

    // 0x14275cadd: and rax, rsi
    rax = t1;

    // 0x14275cae0: lea rcx, [rdx + 0x26]
    rcx = t2;

    // 0x14275cae4: and rcx, rsi
    rcx = t3;

    // 0x14275cae7: mov rdi, rdx
    rdi = v3138;

    // 0x14275caea: mov r8, rdx
    r8 = v3138;

    // 0x14275caed: shr rdi, 0x27
    rdi = t4;

    // 0x14275cafb: mov edx, edi
    rdx = t5;

    // 0x14275cafd: adc edx, 0
    rdx = t6;

    // 0x14275cb00: shl rdx, 0x27
    rdx = t7;

    // 0x14275cb04: or rdx, rcx
    rdx = t8;

    // 0x14275cb11: mov rax, r8
    rax = v3162;

    // 0x14275cb14: xor r8, rdi
    r8 = t9;

    // 0x14275cb17: imul r8, rdi
    r8 = t10;

    // 0x14275cb1b: mov rcx, r8
    rcx = v3227;

    // 0x14275cb1e: shr rcx, 0x3c
    rcx = t11;

    // 0x14275cb22: mov rsi, r8
    rsi = v3227;

    // 0x14275cb25: shr rsi, 0x20
    rsi = t12;

    // 0x14275cb29: shr rsi, cl
    rsi = t13;

    // 0x14275cb2c: xor rsi, r8
    rsi = t14;

    // 0x14275cb39: mov r9, rax
    r9 = v3218;

    // 0x14275cb3c: xor r9, r8
    r9 = t15;

    // 0x14275cb3f: imul r9, r8
    r9 = t16;

    // 0x14275cb43: mov rcx, r9
    rcx = v3274;

    // 0x14275cb46: shr rcx, 0x3c
    rcx = t17;

    // 0x14275cb4a: mov r11, r12
    r11 = v2673;

    // 0x14275cb4d: mov r12, r9
    r12 = v3274;

    // 0x14275cb50: shr r12, 0x20
    r12 = t18;

    // 0x14275cb54: shr r12, cl
    r12 = t19;

    // 0x14275cb57: imul rsi, rdi
    rsi = t20;

    // 0x14275cb5b: xor r12, r9
    r12 = t21;

    // 0x14275cb5e: imul r12, r8
    r12 = t22;

    // 0x14275cb69: sub rcx, rdx
    rcx = t23;

    // 0x14275cb70: sub rdx, rbx
    rdx = t24;

    // 0x14275cb73: xor r12, rsi
    r12 = t25;

    // 0x14275cb85: sete dil
    rdi = t26;

    // 0x14275cb93: mov r9, rax
    r9 = v3218;

    // 0x14275cb9a: xor r9, r8
    r9 = t27;

    // 0x14275cb9d: imul r9, r8
    r9 = t28;

    // 0x14275cba1: mov rcx, r9
    rcx = v3397;

    // 0x14275cba4: shr rcx, 0x3c
    rcx = t29;

    // 0x14275cba8: mov r12, r9
    r12 = v3397;

    // 0x14275cbab: shr r12, 0x20
    r12 = t30;

    // 0x14275cbaf: shr r12, cl
    r12 = t31;

    // 0x14275cbb2: xor r12, r9
    r12 = t32;

    // 0x14275cbb5: imul r12, r8
    r12 = t33;

    // 0x14275cbb9: xor r12, rsi
    r12 = t34;

    // 0x14275cbd0: sete r8b
    r8 = t35;

    // 0x14275cbd4: and edi, r8d
    rdi = t36;

    // 0x14275cbd7: mov r10d, edi
    r10 = t36;

    // 0x14275cbe7: mov r9, rax
    r9 = v3218;

    // 0x14275cbea: xor r9, r8
    r9 = t37;

    // 0x14275cbed: imul r9, r8
    r9 = t38;

    // 0x14275cbf1: mov rcx, r9
    rcx = v3502;

    // 0x14275cbf4: shr rcx, 0x3c
    rcx = t39;

    // 0x14275cbf8: mov r12, r9
    r12 = v3502;

    // 0x14275cbfb: shr r12, 0x20
    r12 = t40;

    // 0x14275cbff: shr r12, cl
    r12 = t41;

    // 0x14275cc02: xor r12, r9
    r12 = t42;

    // 0x14275cc05: imul r12, r8
    r12 = t43;

    // 0x14275cc09: xor r12, rsi
    r12 = t44;

    // 0x14275cc1b: sete sil
    rsi = t45;

    // 0x14275cc25: mov edi, dword ptr [r11 + 0x30]
    rdi = t46;

    // 0x14275cc33: mov r8, rdi
    r8 = v3576;

    // 0x14275cc36: xor r8, r12
    r8 = t47;

    // 0x14275cc39: imul r8, r12
    r8 = t48;

    // 0x14275cc3d: mov rcx, r8
    rcx = v3589;

    // 0x14275cc40: shr rcx, 0x3c
    rcx = t49;

    // 0x14275cc44: mov r9, r8
    r9 = v3589;

    // 0x14275cc47: shr r9, 0x20
    r9 = t50;

    // 0x14275cc4b: shr r9, cl
    r9 = t51;

    // 0x14275cc4e: xor r9, r8
    r9 = t52;

    // 0x14275cc5b: mov r8, rdi
    r8 = v3576;

    // 0x14275cc5e: xor r8, rax
    r8 = t53;

    // 0x14275cc61: imul r8, rax
    r8 = t54;

    // 0x14275cc65: mov rcx, r8
    rcx = v3636;

    // 0x14275cc68: shr rcx, 0x3c
    rcx = t55;

    // 0x14275cc6c: mov rbx, r8
    rbx = v3636;

    // 0x14275cc6f: shr rbx, 0x20
    rbx = t56;

    // 0x14275cc73: shr rbx, cl
    rbx = t57;

    // 0x14275cc76: imul r9, r12
    r9 = t58;

    // 0x14275cc7a: xor rbx, r8
    rbx = t59;

    // 0x14275cc7d: imul rbx, rax
    rbx = t60;

    // 0x14275cc81: xor r9, rbx
    r9 = t61;

    // 0x14275cc8e: mov r8, rdi
    r8 = v3576;

    // 0x14275cc98: xor r8, rax
    r8 = t62;

    // 0x14275cc9b: imul r8, rax
    r8 = t63;

    // 0x14275cc9f: mov rcx, r8
    rcx = v3709;

    // 0x14275cca2: shr rcx, 0x3c
    rcx = t64;

    // 0x14275cca6: mov r12, r8
    r12 = v3709;

    // 0x14275cca9: shr r12, 0x20
    r12 = t65;

    // 0x14275ccad: shr r12, cl
    r12 = t66;

    // 0x14275ccba: xor rcx, r9
    rcx = t67;

    // 0x14275ccbd: xor r12, r8
    r12 = t68;

    // 0x14275ccc0: imul r12, rax
    r12 = t69;

    // 0x14275ccc4: xor r12, rbx
    r12 = t70;

    // 0x14275ccd5: xor rax, r12
    rax = t71;

    // 0x14275ccd8: and r10d, esi
    r10 = t72;

    // 0x14275cce2: or rax, rcx
    rax = t73;

    // 0x14275cce9: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x14275ccf3: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x14275cd11: mov rsi, qword ptr [r11 + 0x88]
    rsi = v2058;

    // 0x14275cd1f: mov rax, qword ptr [r11 + 0xe8]
    rax = v2051;

    // 0x14275cd2d: mov r14, qword ptr [r11 + 0xf0]
    r14 = v2406;

    // 0x14275cd34: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x14275cd3b: mov r12, qword ptr [r11 + 0x158]
    r12 = v2059;

    // 0x14275cd70: sete r8b
    r8 = t74;

    // 0x14275cd74: mov esi, r8d
    rsi = t75;

    // 0x14275cd85: mov r9, rdi
    r9 = v3576;

    // 0x14275cd88: xor r9, r8
    r9 = t76;

    // 0x14275cd8b: imul r9, r8
    r9 = t77;

    // 0x14275cd8f: mov rcx, r9
    rcx = v3986;

    // 0x14275cd92: shr rcx, 0x3c
    rcx = t78;

    // 0x14275cd96: mov r15, r9
    r15 = v3986;

    // 0x14275cd99: shr r15, 0x20
    r15 = t79;

    // 0x14275cd9d: shr r15, cl
    r15 = t80;

    // 0x14275cda0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3062;

    // 0x14275cda8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3077;

    // 0x14275cdb0: xor r15, r9
    r15 = t81;

    // 0x14275cdb3: imul r15, r8
    r15 = t82;

    // 0x14275cdb7: xor r15, rbx
    r15 = t83;

    // 0x14275cdcc: sete cl
    rcx = t84;

    // 0x14275cdd2: mov eax, esi
    rax = t75;

    // 0x14275cdd4: and eax, ecx
    rax = t85;

    // 0x14275cdda: mov esi, r10d
    rsi = t72;

    // 0x14275cddd: or esi, eax
    rsi = t86;

    // 0x14275cddf: imul rsi, qword ptr [rbp - 0x28]
    rsi = t87;

    // 0x14275cde4: add rsi, rdx
    rsi = t88;

    // 0x14275cdf1: mov rdx, r14
    rdx = v3907;

    // 0x14275cdf4: xor rdx, rax
    rdx = v4123;

    // 0x14275cdfb: mov rcx, rdx
    rcx = v4134;

    // 0x14275ce02: mov r9, rdx
    r9 = v4134;

    // 0x14275ce19: mov r8, r14
    r8 = v3907;

    // 0x14275ce1c: xor r8, rdx
    r8 = v4170;

    // 0x14275ce23: mov rcx, r8
    rcx = v4181;

    // 0x14275ce2a: mov rdi, r8
    rdi = v4181;

    // 0x14275ce4c: mov r8, r14
    r8 = v3907;

    // 0x14275ce4f: xor r8, rdx
    r8 = v4232;

    // 0x14275ce56: mov rcx, r8
    rcx = v4243;

    // 0x14275ce5d: mov r15, r8
    r15 = v4243;

    // 0x14275ce95: mov r9, r14
    r9 = v3907;

    // 0x14275ce98: xor r9, r8
    r9 = v4309;

    // 0x14275ce9f: mov rcx, r9
    rcx = v4320;

    // 0x14275cea6: mov r15, r9
    r15 = v4320;

    // 0x14275cec7: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2838;

    // 0x14275cee6: mov r8, r14
    r8 = v3907;

    // 0x14275cee9: mov r11, r14
    r11 = v3907;

    // 0x14275cef3: xor r8, rdx
    r8 = v4398;

    // 0x14275cefa: mov rcx, r8
    rcx = v4422;

    // 0x14275cf01: mov r15, r8
    r15 = v4422;

    // 0x14275cf12: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2980;

    // 0x14275cf1b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3104;

    // 0x14275cf1f: mov r10, qword ptr [rbp - 0x38]
    r10 = v3119;

    // 0x14275cf49: mov rbx, rcx
    rbx = v4513;

    // 0x14275cf60: mov rdi, rdx
    rdi = v4533;

    // 0x14275cf63: xor rdi, r10
    rdi = v4535;

    // 0x14275cf6a: mov rcx, rdi
    rcx = v4546;

    // 0x14275cf71: mov r9, rdi
    r9 = v4546;

    // 0x14275cf88: mov r11, rdx
    r11 = v4533;

    // 0x14275cf8b: xor r11, r8
    r11 = v4582;

    // 0x14275cf92: mov rcx, r11
    rcx = v4593;

    // 0x14275cf99: mov rdi, r11
    rdi = v4593;

    // 0x14275cfbb: mov r10, rdx
    r10 = v4533;

    // 0x14275cfbe: xor r10, r8
    r10 = v4644;

    // 0x14275cfc5: mov rcx, r10
    rcx = v4655;

    // 0x14275cfcc: mov r11, r10
    r11 = v4655;

    // 0x14275d001: or r8, rcx
    r8 = v4686;

    // 0x14275d012: mov r10, rdx
    r10 = v4533;

    // 0x14275d015: xor r10, r8
    r10 = v4740;

    // 0x14275d01c: mov rcx, r10
    rcx = v4751;

    // 0x14275d023: mov r11, r10
    r11 = v4751;

    // 0x14275d054: mov r9, rcx
    r9 = v4814;

    // 0x14275d065: xor rdx, rsi
    rdx = v4834;

    // 0x14275d06c: mov rcx, rdx
    rcx = v4843;

    // 0x14275d073: mov r8, rdx
    r8 = v4843;

    // 0x14275d087: sub r8, rax
    r8 = v4883;

    // 0x14275d09b: add r15, rax
    r15 = v4720;

    // 0x14275d09e: mov r14, r12
    r14 = v4376;

    // 0x14275d0aa: mov rcx, r15
    rcx = v4912;

    // 0x14275d0b0: mov r13, rcx
    r13 = v4933;

    // 0x14275d0c4: sub rsi, r15
    rsi = v4954;

    // 0x14275d105: mov rbx, r10
    rbx = v4808;

    // 0x14275d10f: mov rcx, r10
    rcx = v5036;

    // 0x14275d116: mov r9, r10
    r9 = v5036;

    // 0x14275d12a: mov r11, rbx
    r11 = v5027;

    // 0x14275d134: mov rcx, r11
    rcx = v5076;

    // 0x14275d13b: mov rax, r11
    rax = v5076;

    // 0x14275d174: mov r9, rbx
    r9 = v5027;

    // 0x14275d17e: mov rcx, r9
    rcx = v5165;

    // 0x14275d185: mov r10, r9
    r10 = v5165;

    // 0x14275d1b0: mov r10, rbx
    r10 = v5027;

    // 0x14275d1ba: mov rcx, r10
    rcx = v5232;

    // 0x14275d1c1: mov r11, r10
    r11 = v5232;

    // 0x14275d202: mov r12, qword ptr [rbp - 0x98]
    r12 = v3894;

    // 0x14275d209: mov rdi, r12
    rdi = v5331;

    // 0x14275d20c: xor rdi, r10
    rdi = t89;

    // 0x14275d20f: imul rdi, r10
    rdi = t90;

    // 0x14275d213: mov rcx, rdi
    rcx = v5342;

    // 0x14275d216: shr rcx, 0x3c
    rcx = t91;

    // 0x14275d21a: mov r9, rdi
    r9 = v5342;

    // 0x14275d21d: shr r9, 0x20
    r9 = t92;

    // 0x14275d221: shr r9, cl
    r9 = t93;

    // 0x14275d224: xor r9, rdi
    r9 = t94;

    // 0x14275d231: mov r11, r12
    r11 = v5331;

    // 0x14275d234: xor r11, r8
    r11 = t95;

    // 0x14275d237: imul r11, r8
    r11 = t96;

    // 0x14275d23b: mov rcx, r11
    rcx = v5389;

    // 0x14275d23e: shr rcx, 0x3c
    rcx = t97;

    // 0x14275d242: mov rdi, r11
    rdi = v5389;

    // 0x14275d245: shr rdi, 0x20
    rdi = t98;

    // 0x14275d249: shr rdi, cl
    rdi = t99;

    // 0x14275d24c: imul r9, r10
    r9 = t100;

    // 0x14275d250: xor rdi, r11
    rdi = t101;

    // 0x14275d253: imul rdi, r8
    rdi = t102;

    // 0x14275d260: mov rax, r13
    rax = v4941;

    // 0x14275d263: sub rax, rsi
    rax = v5453;

    // 0x14275d26a: xor r9, rdi
    r9 = t103;

    // 0x14275d277: xor r8, r9
    r8 = t104;

    // 0x14275d288: mov r10, r12
    r10 = v5331;

    // 0x14275d28b: xor r10, r9
    r10 = t105;

    // 0x14275d28e: imul r10, r9
    r10 = t106;

    // 0x14275d292: mov rcx, r10
    rcx = v5498;

    // 0x14275d295: shr rcx, 0x3c
    rcx = t107;

    // 0x14275d299: mov r11, r10
    r11 = v5498;

    // 0x14275d29c: shr r11, 0x20
    r11 = t108;

    // 0x14275d2a0: shr r11, cl
    r11 = t109;

    // 0x14275d2a3: xor r11, r10
    r11 = t110;

    // 0x14275d2a6: imul r11, r9
    r11 = t111;

    // 0x14275d2aa: xor r11, rdi
    r11 = t112;

    // 0x14275d2b7: xor rcx, r11
    rcx = t113;

    // 0x14275d2be: or rcx, r8
    rcx = t114;

    // 0x14275d2c1: sete r9b
    r9 = t115;

    // 0x14275d2cf: mov r10, r12
    r10 = v5331;

    // 0x14275d2d2: xor r10, r8
    r10 = t116;

    // 0x14275d2d5: imul r10, r8
    r10 = t117;

    // 0x14275d2d9: mov rcx, r10
    rcx = v5578;

    // 0x14275d2dc: shr rcx, 0x3c
    rcx = t118;

    // 0x14275d2e0: mov r11, r10
    r11 = v5578;

    // 0x14275d2e3: shr r11, 0x20
    r11 = t119;

    // 0x14275d2e7: shr r11, cl
    r11 = t120;

    // 0x14275d2ea: xor r11, r10
    r11 = t121;

    // 0x14275d2ed: imul r11, r8
    r11 = t122;

    // 0x14275d2f4: xor r11, rdi
    r11 = t123;

    // 0x14275d309: sete bl
    rbx = t124;

    // 0x14275d320: mov r9, r12
    r9 = v5331;

    // 0x14275d323: xor r9, r8
    r9 = t125;

    // 0x14275d326: imul r9, r8
    r9 = t126;

    // 0x14275d32a: mov rcx, r9
    rcx = v5670;

    // 0x14275d32d: shr rcx, 0x3c
    rcx = t127;

    // 0x14275d331: mov r10, r9
    r10 = v5670;

    // 0x14275d334: shr r10, 0x20
    r10 = t128;

    // 0x14275d338: shr r10, cl
    r10 = t129;

    // 0x14275d33b: xor r10, r9
    r10 = t130;

    // 0x14275d33e: imul r10, r8
    r10 = t131;

    // 0x14275d342: xor r10, rdi
    r10 = t132;

    // 0x14275d34c: mov rcx, r10
    rcx = v5710;

    // 0x14275d34f: sub rcx, r15
    rcx = v5728;

    // 0x14275d352: sub rcx, rsi
    rcx = v5730;

    // 0x14275d355: sub rcx, rax
    rcx = v5738;

    // 0x14275d362: add r11, rcx
    r11 = t133;

    // 0x14275d36f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3576;

    // 0x14275d376: xor r8, rdi
    r8 = t134;

    // 0x14275d379: imul r8, rdi
    r8 = t135;

    // 0x14275d37d: mov rcx, r8
    rcx = v5775;

    // 0x14275d380: shr rcx, 0x3c
    rcx = t136;

    // 0x14275d384: mov r9, r8
    r9 = v5775;

    // 0x14275d387: shr r9, 0x20
    r9 = t137;

    // 0x14275d38b: shr r9, cl
    r9 = t138;

    // 0x14275d38e: xor r9, r8
    r9 = t139;

    // 0x14275d391: imul r9, rdi
    r9 = t140;

    // 0x14275d395: xor r9, qword ptr [rbp - 0x50]
    r9 = t141;

    // 0x14275d399: add rax, rsi
    rax = v4985;

    // 0x14275d3a6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3218;

    // 0x14275d3aa: xor rdi, rsi
    rdi = t142;

    // 0x14275d3ad: imul rdi, rsi
    rdi = t143;

    // 0x14275d3b1: mov rcx, rdi
    rcx = v5841;

    // 0x14275d3b4: shr rcx, 0x3c
    rcx = t144;

    // 0x14275d3b8: mov r13, rdi
    r13 = v5841;

    // 0x14275d3bb: shr r13, 0x20
    r13 = t145;

    // 0x14275d3bf: shr r13, cl
    r13 = t146;

    // 0x14275d3c2: xor r13, rdi
    r13 = t147;

    // 0x14275d3c5: imul r13, rsi
    r13 = t148;

    // 0x14275d3c9: xor r13, qword ptr [rbp - 0x58]
    r13 = t149;

    // 0x14275d3cd: sub r9, r15
    r9 = v5815;

    // 0x14275d3d7: sub r13, r15
    r13 = v5881;

    // 0x14275d3da: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3829;

    // 0x14275d3e1: lea rdi, [r15 + rcx]
    rdi = v5915;

    // 0x14275d3e9: mov r10, rbx
    r10 = v5652;

    // 0x14275d3f7: mov rsi, r9
    rsi = v5888;

    // 0x14275d3fa: sub rsi, rax
    rsi = v5947;

    // 0x14275d3fd: sub rsi, r11
    rsi = v5949;

    // 0x14275d400: mov rcx, r13
    rcx = v5907;

    // 0x14275d403: sub rcx, rax
    rcx = v5965;

    // 0x14275d406: sub rcx, r11
    rcx = v5967;

    // 0x14275d409: add rax, rdi
    rax = v5917;

    // 0x14275d40c: add rax, r11
    rax = v5983;

    // 0x14275d40f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4083;

    // 0x14275d413: mov r8, r14
    r8 = v4920;

    // 0x14275d423: add rsi, r9
    rsi = t150;

    // 0x14275d42a: mov r12, rdi
    r12 = v6003;

    // 0x14275d42d: sub rcx, rsi
    rcx = v5975;

    // 0x14275d430: add rax, rsi
    rax = v5991;

    // 0x14275d440: mov rax, qword ptr [rbp - 0x40]
    rax = v3786;

    // 0x14275d451: add rcx, rdi
    rcx = t151;

    // 0x14275d458: mov r15, rax
    r15 = v6054;

    // 0x14275d45f: add rsi, rcx
    rsi = v6044;

    // 0x14275d462: mov r14, rsi
    r14 = v6088;

    // 0x14275d469: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5027;

    // 0x14275d470: mov rax, rcx
    rax = v6109;

    // 0x14275d4cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3842;

    // 0x14275d4d4: imul rsi, rdi
    rsi = t152;

    // 0x14275d4d8: add rsi, rcx
    rsi = t153;

    // 0x14275d4db: add rcx, rdi
    rcx = t154;

    // 0x14275d4de: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2794;

    // 0x14275d504: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5435;

    // 0x14275d508: or rdi, r11
    rdi = v6266;

    // 0x14275d50f: imul rdi, rcx
    rdi = v6229;

    // 0x14275d513: add rax, rdi
    rax = t155;

    // 0x14275d516: sub rsi, rdi
    rsi = t156;

    // 0x14275d519: sub rcx, rdi
    rcx = t157;

    // 0x14275d520: add rax, rsi
    rax = v6308;

    // 0x14275d523: sub rcx, rsi
    rcx = v6324;

    // 0x14275d526: mov rsi, r15
    rsi = v6075;

    // 0x14275d529: or rsi, r12
    rsi = v6024;

    // 0x14275d52c: mov r15, r12
    r15 = v6024;

    // 0x14275d53a: add rcx, rax
    rcx = v6336;

    // 0x14275d53d: mov r10, qword ptr [rbp - 0x70]
    r10 = v3287;

    // 0x14275d548: mov eax, dword ptr [rbp - 0x84]
    rax = t158;

    // 0x14275d556: mov eax, dword ptr [rbp - 0x7c]
    rax = t159;

    // 0x14275d559: and al, byte ptr [rbp - 0x80]
    rax = t160;

    // 0x14275d55c: movzx eax, al
    rax = t161;

    // 0x14275d564: mov cl, byte ptr [rbp - 0x38]
    rcx = t162;

    // 0x14275d567: or cl, byte ptr [rbp - 0x28]
    rcx = t163;

    // 0x14275d56c: or sil, byte ptr [rbp - 1]
    rsi = t164;

    // 0x14275d570: or sil, cl
    rsi = t165;

    // 0x14275d573: movzx ecx, sil
    rcx = t166;

    // 0x14275d577: and edx, ecx
    rdx = t167;

    // 0x14275d579: movzx ecx, dl
    rcx = t168;

    // 0x14275d57c: or ecx, eax
    rcx = t168;

    // 0x14275d582: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3868;

    // 0x14275d589: mov rsi, rdi
    rsi = v6516;

    // 0x14275d590: mov r11, qword ptr [rbp - 0x68]
    r11 = v3855;

    // 0x14275d594: mov rax, r11
    rax = v6524;

    // 0x14275d59a: mov rcx, rax
    rcx = v6528;

    // 0x14275d59d: mov r8, rdx
    r8 = v6529;

    // 0x14275d5a0: or r8, rsi
    r8 = v6520;

    // 0x14275d5c2: add rdx, rsi
    rdx = v6557;

    // 0x14275d5c5: add rdx, r8
    rdx = v6546;

    // 0x14275d5c8: add rax, r11
    rax = v6524;

    // 0x14275d5d6: mov r8, qword ptr [rbp - 0x10]
    r8 = v4814;

    // 0x14275d5da: or r8, qword ptr [rbp - 0xf0]
    r8 = v6615;

    // 0x14275d5eb: mov rsi, r9
    rsi = v6237;

    // 0x14275d5fb: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3881;

    // 0x14275d602: mov rcx, rdi
    rcx = v6637;

    // 0x14275d605: imul rcx, r12
    rcx = t169;

    // 0x14275d609: sub rcx, rax
    rcx = t170;

    // 0x14275d616: add rcx, rdx
    rcx = t171;

    // 0x14275d619: imul r8, rcx
    r8 = v6655;

    // 0x14275d61d: mov r9, r8
    r9 = v6663;

    // 0x14275d62a: mov rcx, rsi
    rcx = v6626;

    // 0x14275d630: mov rsi, r8
    rsi = v6673;

    // 0x14275d63d: and rdi, 0xffffffffffffff00
    rdi = t172;

    // 0x14275d647: or rcx, rdi
    rcx = t173;

    // 0x14275d64a: mov r11, rdi
    r11 = v6708;

    // 0x14275d657: imul r8, rcx
    r8 = t174;

    // 0x14275d65b: mov rcx, r9
    rcx = v6667;

    // 0x14275d65e: add rcx, rax
    rcx = t175;

    // 0x14275d665: sub rdx, rcx
    rdx = t176;

    // 0x14275d668: add r8, rdx
    r8 = t177;

    // 0x14275d670: mov rax, rsi
    rax = v6680;

    // 0x14275d673: sub rax, rcx
    rax = t178;

    // 0x14275d676: sub rax, r8
    rax = v6775;

    // 0x14275d683: add r14, rax
    r14 = t179;

    // 0x14275d690: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3576;

    // 0x14275d697: mov rsi, r9
    rsi = v6803;

    // 0x14275d69a: xor rsi, rax
    rsi = t180;

    // 0x14275d69d: imul rsi, rax
    rsi = t181;

    // 0x14275d6a1: mov rcx, rsi
    rcx = v6814;

    // 0x14275d6a4: shr rcx, 0x3c
    rcx = t182;

    // 0x14275d6a8: mov rdi, rsi
    rdi = v6814;

    // 0x14275d6ab: shr rdi, 0x20
    rdi = t183;

    // 0x14275d6af: shr rdi, cl
    rdi = t184;

    // 0x14275d6b2: xor esi, edi
    rsi = t185;

    // 0x14275d6b4: imul eax, esi
    rax = t186;

    // 0x14275d6c1: mov rdi, r9
    rdi = v6803;

    // 0x14275d6c4: xor rdi, rsi
    rdi = t187;

    // 0x14275d6c7: imul rdi, rsi
    rdi = t188;

    // 0x14275d6cb: mov rcx, rdi
    rcx = v6867;

    // 0x14275d6ce: mov r9, rdi
    r9 = v6867;

    // 0x14275d6d1: shr rcx, 0x3c
    rcx = t189;

    // 0x14275d6d5: shr rdi, 0x20
    rdi = t190;

    // 0x14275d6d9: shr rdi, cl
    rdi = t191;

    // 0x14275d6dc: xor r9d, edi
    r9 = t192;

    // 0x14275d6df: imul esi, r9d
    rsi = t193;

    // 0x14275d6e3: xor esi, eax
    rsi = t194;

    // 0x14275d6e5: xor sil, 0xcc
    rsi = t195;

    // 0x14275d6e9: add sil, 0xe8
    rsi = t196;

    // 0x14275d6ed: movzx esi, sil
    rsi = t197;

    // 0x14275d6f1: or rsi, r11
    rsi = t198;

    // 0x14275d6fe: imul rdi, rsi
    rdi = t199;

    // 0x14275d702: add rdi, rdx
    rdi = t200;

    // 0x14275d705: imul rsi, r12
    rsi = t201;

    // 0x14275d709: add rsi, rdx
    rsi = t202;

    // 0x14275d716: mov r9, qword ptr [rbp - 0x78]
    r9 = v3218;

    // 0x14275d71a: mov rdx, r9
    rdx = v6971;

    // 0x14275d71d: xor rdx, rbx
    rdx = t203;

    // 0x14275d720: imul rdx, rbx
    rdx = t204;

    // 0x14275d724: mov rcx, rdx
    rcx = v6982;

    // 0x14275d727: shr rcx, 0x3c
    rcx = t205;

    // 0x14275d72b: mov rax, rdx
    rax = v6982;

    // 0x14275d72e: shr rax, 0x20
    rax = t206;

    // 0x14275d732: shr rax, cl
    rax = t207;

    // 0x14275d73f: xor r9, r11
    r9 = t208;

    // 0x14275d742: imul r9, r11
    r9 = t209;

    // 0x14275d746: mov rcx, r9
    rcx = v7020;

    // 0x14275d749: shr rcx, 0x3c
    rcx = t210;

    // 0x14275d74d: mov r10, r9
    r10 = v7020;

    // 0x14275d750: shr r10, 0x20
    r10 = t211;

    // 0x14275d754: shr r10, cl
    r10 = t212;

    // 0x14275d757: xor rax, rdx
    rax = t213;

    // 0x14275d75a: imul rax, rbx
    rax = t214;

    // 0x14275d75e: xor r10, r9
    r10 = t215;

    // 0x14275d761: imul r10, r11
    r10 = t216;

    // 0x14275d765: xor r10, rax
    r10 = t217;

    // 0x14275d772: xor rax, r10
    rax = t218;

    // 0x14275d775: imul rax, r12
    rax = t219;

    // 0x14275d779: mov r9, qword ptr [rbp - 0x18]
    r9 = v5435;

    // 0x14275d781: sub rdi, r8
    rdi = v6949;

    // 0x14275d784: sub rdi, r14
    rdi = v7097;

    // 0x14275d787: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5652;

    // 0x14275d792: sub rsi, r8
    rsi = v6961;

    // 0x14275d795: sub rsi, r14
    rsi = v7119;

    // 0x14275d798: sub rsi, rdi
    rsi = v7127;

    // 0x14275d7a3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6734;

    // 0x14275d7a7: sub rax, rdx
    rax = t220;

    // 0x14275d7aa: sub rax, r8
    rax = v7160;

    // 0x14275d7ad: sub rax, r14
    rax = v7168;

    // 0x14275d7b0: sub rax, rdi
    rax = v7176;

    // 0x14275d7b3: sub rax, rsi
    rax = v7184;

    // 0x14275d7c0: add rcx, rax
    rcx = t221;

    // 0x14275d7c3: add r8, rdx
    r8 = v7158;

    // 0x14275d7c6: add r8, r14
    r8 = v7210;

    // 0x14275d7c9: add r8, rdi
    r8 = v7218;

    // 0x14275d7cc: add r8, rsi
    r8 = v7226;

    // 0x14275d7d9: add rax, r8
    rax = t222;

    // 0x14275d7e1: add rax, rcx
    rax = v7244;

    // 0x14275d7e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3287;

    // 0x14275d7f9: mov r11, qword ptr [rbp - 0x138]
    r11 = v2792;

    // 0x14275d824: add rdx, r8
    rdx = v7301;

    // 0x14275d831: mov rax, rcx
    rax = v7313;

    // 0x14275d834: sub rax, r8
    rax = v7315;

    // 0x14275d849: add r8, rax
    r8 = v7325;

    // 0x14275d84c: sub rsi, r8
    rsi = v7331;

    // 0x14275d866: xor rsi, r10
    rsi = t223;

    // 0x14275d873: add rdi, rsi
    rdi = t224;

    // 0x14275d87a: add r8, rbx
    r8 = v7380;

    // 0x14275d87d: sub rcx, r8
    rcx = v7313;

    // 0x14275d884: mov rsi, rdi
    rsi = v7372;

    // 0x14275d891: and rsi, r14
    rsi = t225;

    // 0x14275d894: lea r9, [rdi + r11]
    r9 = t226;

    // 0x14275d898: and r9, r14
    r9 = t227;

    // 0x14275d89b: mov r10, r11
    r10 = v7279;

    // 0x14275d8a2: shr rdi, 0x27
    rdi = t228;

    // 0x14275d8a9: adc edi, r10d
    rdi = t229;

    // 0x14275d8ac: shl rdi, 0x27
    rdi = t230;

    // 0x14275d8b0: or rdi, r9
    rdi = t231;

    // 0x14275d8b3: sub r11, rdi
    r11 = t232;

    // 0x14275d8c0: imul rsi, r11
    rsi = t233;

    // 0x14275d8c4: sub rsi, r8
    rsi = v7481;

    // 0x14275d8c7: add rax, rdx
    rax = v7305;

    // 0x14275d8ca: add rax, rbx
    rax = v7493;

    // 0x14275d8cd: sub rsi, rcx
    rsi = v7485;

    // 0x14275d8d0: add rax, rcx
    rax = v7501;

    // 0x14275d8d3: mov r15, qword ptr [rbp - 0x40]
    r15 = v6054;

    // 0x14275d8db: add rax, rsi
    rax = v7517;

    // 0x14275d8de: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3218;

    // 0x14275d8e2: mov r8, qword ptr [rbp - 0x90]
    r8 = v5027;

    // 0x14275d8e9: lea rcx, [r8 + rdi]
    rcx = t234;

    // 0x14275d8ed: and rcx, r14
    rcx = t235;

    // 0x14275d8f0: lea rdx, [r8 + rdi]
    rdx = t234;

    // 0x14275d8f4: add rdx, 0x28
    rdx = t236;

    // 0x14275d8f8: and rdx, r14
    rdx = t237;

    // 0x14275d900: seta sil
    rsi = t238;

    // 0x14275d904: mov r14, qword ptr [rbp - 0x70]
    r14 = v3287;

    // 0x14275d912: adc esi, dword ptr [rbp - 0x140]
    rsi = t239;

    // 0x14275d918: shl rsi, 0x27
    rsi = t240;

    // 0x14275d91c: or rsi, rdx
    rsi = t241;

    // 0x14275d929: imul rax, rsi
    rax = t242;

    // 0x14275d937: imul rcx, rsi
    rcx = t243;

    // 0x14275d93b: add rcx, qword ptr [rbp - 0x98]
    rcx = t244;

    // 0x14275d942: mov r10, r12
    r10 = v7113;

    // 0x14275d945: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6266;

    // 0x14275d94c: or rdx, r12
    rdx = v7652;

    // 0x14275d94f: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6354;

    // 0x14275d956: or rdx, rbx
    rdx = v7654;

    // 0x14275d959: mov r12, qword ptr [rbp - 0x18]
    r12 = v5435;

    // 0x14275d95d: or rdx, r12
    rdx = v7663;

    // 0x14275d960: imul rcx, rdx
    rcx = v7642;

    // 0x14275d964: add rcx, rax
    rcx = t245;

    // 0x14275d96e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3907;

    // 0x14275d975: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6673;

    // 0x14275d989: imul rax, rdx
    rax = v7716;

    // 0x14275d9ae: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3911;

    // 0x14275d9b5: imul rax, rcx
    rax = t246;

    // 0x14275d9b9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3842;

    // 0x14275d9c0: sub rcx, rsi
    rcx = t247;

    // 0x14275d9c3: mov r11, qword ptr [rbp - 0x48]
    r11 = v6286;

    // 0x14275d9c7: mov rdx, r11
    rdx = v7775;

    // 0x14275d9ca: imul rdx, rcx
    rdx = v7767;

    // 0x14275d9ce: sub rax, rsi
    rax = t248;

    // 0x14275d9d1: add rsi, rdx
    rsi = t249;

    // 0x14275d9d4: sub rax, rdx
    rax = t250;

    // 0x14275d9d7: sub rcx, rdx
    rcx = t251;

    // 0x14275d9de: add rsi, rax
    rsi = v7791;

    // 0x14275d9e1: sub rcx, rax
    rcx = v7807;

    // 0x14275d9e8: add rcx, rsi
    rcx = v7819;

    // 0x14275d9f2: mov cl, byte ptr [rbp - 1]
    rcx = t252;

    // 0x14275d9f5: or cl, byte ptr [rbp - 0x28]
    rcx = t253;

    // 0x14275d9fb: or al, byte ptr [rbp - 0x38]
    rax = t254;

    // 0x14275d9fe: or al, cl
    rax = t255;

    // 0x14275da00: movzx r8d, al
    r8 = t256;

    // 0x14275da04: mov rax, r8
    rax = v7885;

    // 0x14275da07: or rax, rbx
    rax = v7887;

    // 0x14275da14: imul rcx, rax
    rcx = t257;

    // 0x14275da22: add rax, rcx
    rax = t258;

    // 0x14275da25: imul rax, rdi
    rax = t259;

    // 0x14275da30: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3937;

    // 0x14275da37: mov rsi, rdi
    rsi = v7927;

    // 0x14275da3a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6498;

    // 0x14275da42: mov r9, qword ptr [rbp - 0x130]
    r9 = v3924;

    // 0x14275da49: mov rax, r9
    rax = v7937;

    // 0x14275da4f: mov rcx, rdx
    rcx = v7942;

    // 0x14275da52: or rcx, rsi
    rcx = v7933;

    // 0x14275da74: add rdx, rsi
    rdx = v7963;

    // 0x14275da77: add rdx, rcx
    rdx = v7957;

    // 0x14275da7a: add rax, r9
    rax = v7937;

    // 0x14275da98: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3829;

    // 0x14275daa2: mov rcx, r11
    rcx = v7775;

    // 0x14275daa5: imul rcx, rax
    rcx = v8030;

    // 0x14275daa9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5710;

    // 0x14275dab0: sub rdi, rcx
    rdi = t260;

    // 0x14275dabd: add rdx, rdi
    rdx = t261;

    // 0x14275daca: sub rax, rdx
    rax = v8068;

    // 0x14275dacd: add rcx, rdx
    rcx = v8076;

    // 0x14275dae1: add rdx, rax
    rdx = v8102;

    // 0x14275daeb: mov rax, qword ptr [rbp - 0x108]
    rax = v4933;

    // 0x14275daf6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5888;

    // 0x14275dafd: sub rdx, rax
    rdx = v8139;

    // 0x14275db0a: add rdx, rcx
    rdx = t262;

    // 0x14275db12: sub r13, rax
    r13 = v5907;

    // 0x14275db15: sub r13, rdx
    r13 = v8163;

    // 0x14275db22: add r13, rcx
    r13 = t263;

    // 0x14275db29: add rax, qword ptr [rbp - 0x58]
    rax = v5917;

    // 0x14275db2d: add rax, rdx
    rax = v8193;

    // 0x14275db30: mov rcx, rax
    rcx = v8201;

    // 0x14275db40: add rax, r13
    rax = v8213;

    // 0x14275db4a: mov rcx, r11
    rcx = v7775;

    // 0x14275db4d: and ecx, r8d
    rcx = t264;

    // 0x14275db50: or rcx, rbx
    rcx = v8243;

    // 0x14275db5d: imul rcx, rax
    rcx = t265;

    // 0x14275db61: add rcx, qword ptr [rbp - 0x148]
    rcx = t266;

    // 0x14275db72: add rax, rcx
    rax = t267;

    // 0x14275db75: add rax, qword ptr [rbp - 0x50]
    rax = t268;

    // 0x14275db79: mov r12, r14
    r12 = v7586;

    // 0x14275db83: pop rbp
    rbp = v2057;

    // 0x1417d86b1: mov rbp, rsp
    rbp = v8304;

    // 0x1417d86b4: sub rsp, 0x3b0
    rsp = 0x7fff001fea80;

    // 0x1417d86bb: mov r11, r12
    r11 = v8289;

    // 0x1417d86be: mov rax, qword ptr [r12 + 0x18]
    rax = v6585;

    // 0x1417d86ca: mov rax, qword ptr [r12]
    rax = v6096;

    // 0x1417d86d5: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x1417d86dd: mov r10, qword ptr [r11 + 0x1a0]
    r10 = v8221;

    // 0x1417d8704: mov r13, rsi
    r13 = v8384;

    // 0x1417d8730: mov r8, rsi
    r8 = v8431;

    // 0x1417d8741: mov rax, rcx
    rax = v8446;

    // 0x1417d8744: mov r9, rcx
    r9 = v8446;

    // 0x1417d874a: mov rcx, rax
    rcx = v8452;

    // 0x1417d8766: imul rsi, rcx
    rsi = v8472;

    // 0x1417d877e: mov rsi, qword ptr [r11 + 0x10]
    rsi = v6577;

    // 0x1417d8789: mov rsi, qword ptr [r11 + 0x88]
    rsi = v7256;

    // 0x1417d8797: mov r15, qword ptr [r11 + 0xa8]
    r15 = v7531;

    // 0x1417d87a5: mov r14, qword ptr [r11 + 0xf0]
    r14 = v7738;

    // 0x1417d87ac: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x1417d87b3: mov rbx, qword ptr [r11 + 0x158]
    rbx = v7839;

    // 0x1417d87d6: mov rsi, qword ptr [r11 + 0x180]
    rsi = v7996;

    // 0x1417d87e4: mov rsi, qword ptr [r11 + 0x178]
    rsi = v7988;

    // 0x1417d87f2: mov rsi, qword ptr [r11 + 0x198]
    rsi = v8114;

    // 0x1417d880f: mov rsi, r9
    rsi = v8450;

    // 0x1417d8812: mov r11, r9
    r11 = v8450;

    // 0x1417d8815: sub rsi, rdi
    rsi = t269;

    // 0x1417d8818: mov rdx, rcx
    rdx = v8489;

    // 0x1417d881b: imul rdx, rsi
    rdx = v8651;

    // 0x1417d8824: mov r9, rdi
    r9 = v8574;

    // 0x1417d8855: add rsi, rdx
    rsi = t270;

    // 0x1417d8858: imul rsi, rcx
    rsi = v8726;

    // 0x1417d886b: add r9, r8
    r9 = t271;

    // 0x1417d8872: mov rsi, r11
    rsi = v8649;

    // 0x1417d8875: sub rsi, rbx
    rsi = t272;

    // 0x1417d8878: mov rdi, rcx
    rdi = v8489;

    // 0x1417d887b: imul rdi, rsi
    rdi = v8772;

    // 0x1417d888b: add rsi, rdx
    rsi = t273;

    // 0x1417d888e: imul rsi, rcx
    rsi = v8799;

    // 0x1417d8892: add r8, rbx
    r8 = t274;

    // 0x1417d88be: imul rsi, rcx
    rsi = v8862;

    // 0x1417d88d2: movdqu xmm2, xmmword ptr [rax + rdx]
    zmm2 = 0x1aab2983;

    // 0x1417d88fa: mov rax, rcx
    rax = v8898;

    // 0x1417d890d: mov rdx, rdi
    rdx = v8941;

    // 0x1417d8917: mov rdx, rcx
    rdx = v8898;

    // 0x1417d8924: sete bl
    rbx = t275;

    // 0x1417d8945: add r8, rdi
    r8 = v9010;

    // 0x1417d8966: imul r8, r13
    r8 = v9018;

    // 0x1417d898e: mov r9, rdi
    r9 = v9101;

    // 0x1417d899e: sete bl
    rbx = t275;

    // 0x1417d89b5: add r10, rdi
    r10 = v9159;

    // 0x1417d89b8: imul r10, r13
    r10 = v9167;

    // 0x1417d89da: mov r9, rdi
    r9 = v9218;

    // 0x1417d89ea: sete bl
    rbx = t275;

    // 0x1417d8a01: add r10, rdi
    r10 = v9276;

    // 0x1417d8a0d: imul r10, r13
    r10 = v9284;

    // 0x1417d8a2c: mov rdi, rax
    rdi = v9346;

    // 0x1417d8a56: mov rdi, r14
    rdi = v8572;

    // 0x1417d8a59: xor rdi, rdx
    rdi = v9410;

    // 0x1417d8a60: mov rcx, rdi
    rcx = v9421;

    // 0x1417d8a67: mov rsi, rdi
    rsi = v9421;

    // 0x1417d8a74: add r9, rax
    r9 = v9450;

    // 0x1417d8a77: mov rbx, r9
    rbx = v9458;

    // 0x1417d8a8b: mov rdi, r14
    rdi = v8572;

    // 0x1417d8a8e: xor rdi, rdx
    rdi = v9479;

    // 0x1417d8a95: mov rcx, rdi
    rcx = v9490;

    // 0x1417d8a9c: mov rax, rdi
    rax = v9490;

    // 0x1417d8aba: mov r9, r14
    r9 = v8572;

    // 0x1417d8abd: xor r9, r8
    r9 = v9537;

    // 0x1417d8ac4: mov rcx, r9
    rcx = v9548;

    // 0x1417d8acb: mov rdi, r9
    rdi = v9548;

    // 0x1417d8af6: mov r8, r14
    r8 = v8572;

    // 0x1417d8b00: xor r8, rsi
    r8 = v9605;

    // 0x1417d8b07: mov rcx, r8
    rcx = v9627;

    // 0x1417d8b0e: mov r9, r8
    r9 = v9627;

    // 0x1417d8b3c: imul rbx, r13
    rbx = v9466;

    // 0x1417d8b5a: mov r8, r14
    r8 = v8572;

    // 0x1417d8b5d: xor r8, rdi
    r8 = v9723;

    // 0x1417d8b64: mov rcx, r8
    rcx = v9734;

    // 0x1417d8b6b: mov r9, r8
    r9 = v9734;

    // 0x1417d8ba4: pshufd xmm3, xmm2, 0xee
    zmm3 = 0x0;

    // 0x1417d8bae: mov rax, rsi
    rax = v9819;

    // 0x1417d8bb5: mov rcx, rax
    rcx = v9823;

    // 0x1417d8bc4: mov rax, rsi
    rax = v9819;

    // 0x1417d8bdf: mov rcx, rsi
    rcx = v9819;

    // 0x1417d8bfe: mov rax, rsi
    rax = v9819;

    // 0x1417d8c10: or rdi, rax
    rdi = v9955;

    // 0x1417d8c13: mov rax, rsi
    rax = v9819;

    // 0x1417d8c16: mov rbx, rsi
    rbx = v9819;

    // 0x1417d8c35: or rdi, rax
    rdi = v9991;

    // 0x1417d8c38: mov rax, rsi
    rax = v9819;

    // 0x1417d8c57: or rdi, rax
    rdi = v10034;

    // 0x1417d8c5a: mov rax, r8
    rax = v9843;

    // 0x1417d8c5d: mov r15, r8
    r15 = v9843;

    // 0x1417d8c68: mov r14, rax
    r14 = v10072;

    // 0x1417d8c7c: or rdi, rax
    rdi = v10081;

    // 0x1417d8c89: mov rdx, rdi
    rdx = v10097;

    // 0x1417d8c93: xor rdx, rax
    rdx = v10104;

    // 0x1417d8c9a: mov rcx, rdx
    rcx = v10126;

    // 0x1417d8ca1: mov r9, rdx
    r9 = v10126;

    // 0x1417d8cb5: xor rdi, rsi
    rdi = v10155;

    // 0x1417d8cbc: mov rcx, rdi
    rcx = v10164;

    // 0x1417d8cc3: mov r8, rdi
    r8 = v10164;

    // 0x1417d8ce2: mov rcx, r15
    rcx = v10059;

    // 0x1417d8cf0: mov r13, rbx
    r13 = v9971;

    // 0x1417d8cfa: mov rax, rbx
    rax = v9971;

    // 0x1417d8d14: mov rax, rbx
    rax = v9971;

    // 0x1417d8d5b: mov rax, rbx
    rax = v10407;

    // 0x1417d8d62: or r13, rax
    r13 = v10411;

    // 0x1417d8d65: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1417d8d6a: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x1417d8d6f: mov r11, qword ptr [rbp - 0x40]
    r11 = v8356;

    // 0x1417d8d8c: sub rdx, r12
    rdx = v10458;

    // 0x1417d8d96: imul rdx, rax
    rdx = v10468;

    // 0x1417d8ded: mov r9, rdx
    r9 = v10553;

    // 0x1417d8ec2: mov rax, r9
    rax = v10606;

    // 0x1417d8ec9: mov rsi, r11
    rsi = v10571;

    // 0x1417d8ed6: mov rax, rdi
    rax = v10979;

    // 0x1417d8eea: or r13, rax
    r13 = v10992;

    // 0x1417d8ef4: mov rdx, r9
    rdx = v10606;

    // 0x1417d8efb: mov rax, r11
    rax = v10571;

    // 0x1417d8f3f: or r13, rdi
    r13 = v11124;

    // 0x1417d8f4a: mov rdi, r9
    rdi = v10606;

    // 0x1417d8f51: mov r8, r11
    r8 = v10571;

    // 0x1417d8f9b: or r13, rax
    r13 = v11290;

    // 0x1417d8faf: mov rax, rsi
    rax = v11330;

    // 0x1417d8fc3: or r13, rax
    r13 = v11343;

    // 0x1417d9013: or r13, rdi
    r13 = v11475;

    // 0x1417d906c: or r13, rax
    r13 = v11641;

    // 0x1417d906f: mov rcx, r15
    rcx = v10377;

    // 0x1417d9076: mov rax, r10
    rax = v10388;

    // 0x1417d9084: mov rcx, rdx
    rcx = v11683;

    // 0x1417d9087: mov rsi, rdx
    rsi = v11683;

    // 0x1417d909b: or r13, rcx
    r13 = v11698;

    // 0x1417d909e: mov rcx, r9
    rcx = v10606;

    // 0x1417d90af: mov rcx, r11
    rcx = v10571;

    // 0x1417d90bc: mov rcx, r9
    rcx = v10606;

    // 0x1417d90bf: mov r14, r9
    r14 = v10606;

    // 0x1417d90ca: mov rcx, r15
    rcx = v10377;

    // 0x1417d90cd: mov r9, r15
    r9 = v10377;

    // 0x1417d90dd: mov rdi, r11
    rdi = v10571;

    // 0x1417d90eb: mov r15, r10
    r15 = v10388;

    // 0x1417d912b: or r13, rsi
    r13 = v11932;

    // 0x1417d9137: mov rsi, r14
    rsi = v11769;

    // 0x1417d9145: mov rsi, r9
    rsi = v11791;

    // 0x1417d914c: mov r8, r11
    r8 = v10571;

    // 0x1417d9157: mov r8, r15
    r8 = v11840;

    // 0x1417d91a8: or r13, rax
    r13 = v12135;

    // 0x1417d91b5: mov rdx, r13
    rdx = v12142;

    // 0x1417d91c3: mov rcx, rdx
    rcx = v12171;

    // 0x1417d91ca: mov rsi, rdx
    rsi = v12171;

    // 0x1417d91f3: mov rcx, r13
    rcx = v12231;

    // 0x1417d91fa: mov rdi, r13
    rdi = v12231;

    // 0x1417d9215: mov rax, qword ptr [rbp - 0x18]
    rax = v8819;

    // 0x1417d921e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9843;

    // 0x1417d9231: mov r9, rax
    r9 = v12289;

    // 0x1417d9239: mov r10, rdx
    r10 = v12300;

    // 0x1417d92d8: mov rdx, r11
    rdx = v10571;

    // 0x1417d92e4: mov rax, r14
    rax = v11769;

    // 0x1417d932d: mov r10, r11
    r10 = v10571;

    // 0x1417d9334: mov r12, r14
    r12 = v11769;

    // 0x1417d9377: mov rax, r15
    rax = v11840;

    // 0x1417d937e: mov r10, qword ptr [rbp - 8]
    r10 = v10377;

    // 0x1417d9382: mov rdx, r10
    rdx = v12921;

    // 0x1417d939e: mov r13, r11
    r13 = v10571;

    // 0x1417d93a1: mov rax, r11
    rax = v10571;

    // 0x1417d93ac: mov rax, r14
    rax = v11769;

    // 0x1417d93bf: mov rax, r11
    rax = v10571;

    // 0x1417d93ca: mov rax, r15
    rax = v11840;

    // 0x1417d93cd: mov r11, r15
    r11 = v11840;

    // 0x1417d93d4: mov rcx, r14
    rcx = v11769;

    // 0x1417d93d7: mov r15, r14
    r15 = v11769;

    // 0x1417d93e5: mov rcx, r10
    rcx = v12921;

    // 0x1417d9425: mov rsi, r13
    rsi = v12967;

    // 0x1417d9433: mov rdi, r11
    rdi = v13046;

    // 0x1417d943a: mov rsi, r14
    rsi = v11769;

    // 0x1417d9448: mov r8, r10
    r8 = v12921;

    // 0x1417d9490: mov r8, r10
    r8 = v12921;

    // 0x1417d9493: mov rcx, r10
    rcx = v12921;

    // 0x1417d949a: mov r10, r11
    r10 = v13046;

    // 0x1417d949d: mov rax, r11
    rax = v13046;

    // 0x1417d94c1: mov rcx, r14
    rcx = v11769;

    // 0x1417d94c9: mov r11, r8
    r11 = v13379;

    // 0x1417d94d3: mov rdx, r13
    rdx = v12967;

    // 0x1417d9521: mov rdi, r11
    rdi = v13456;

    // 0x1417d9570: mov rax, r13
    rax = v12967;

    // 0x1417d9577: mov rdi, r15
    rdi = v13057;

    // 0x1417d9584: mov rax, rsi
    rax = v13761;

    // 0x1417d958b: or r9, rax
    r9 = v13765;

    // 0x1417d9595: mov rdx, r13
    rdx = v12967;

    // 0x1417d959c: mov rax, r15
    rax = v13057;

    // 0x1417d95e0: or r9, rdi
    r9 = v13888;

    // 0x1417d95e7: mov rdi, r13
    rdi = v12967;

    // 0x1417d95ee: mov r8, r15
    r8 = v13057;

    // 0x1417d963c: or r9, rax
    r9 = v14054;

    // 0x1417d963f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8819;

    // 0x1417d9645: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9843;

    // 0x1417d9650: mov rax, r8
    rax = v14091;

    // 0x1417d9664: or r9, rax
    r9 = v14095;

    // 0x1417d9672: mov r11, rdx
    r11 = v14077;

    // 0x1417d967f: mov r14, rsi
    r14 = v14081;

    // 0x1417d96c2: or r9, rsi
    r9 = v14244;

    // 0x1417d971c: or r9, rax
    r9 = v14395;

    // 0x1417d9728: mov rax, rcx
    rax = v14428;

    // 0x1417d972b: mov rsi, rcx
    rsi = v14428;

    // 0x1417d973f: or r9, rax
    r9 = v14434;

    // 0x1417d9799: or r9, rsi
    r9 = v14579;

    // 0x1417d97ef: or r9, rax
    r9 = v14743;

    // 0x1417d97f2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11714;

    // 0x1417d97f9: mov rax, qword ptr [rbp - 0x60]
    rax = v11741;

    // 0x1417d9803: mov rax, rcx
    rax = v14778;

    // 0x1417d9817: or r9, rax
    r9 = v14782;

    // 0x1417d981a: mov rax, rsi
    rax = v14766;

    // 0x1417d9835: mov rsi, qword ptr [rbp - 0x118]
    rsi = v11822;

    // 0x1417d9841: mov r8, rsi
    r8 = v14861;

    // 0x1417d9844: mov r10, qword ptr [rbp - 0x58]
    r10 = v11771;

    // 0x1417d9868: or r9, rsi
    r9 = v14904;

    // 0x1417d986e: mov rsi, r10
    rsi = v14873;

    // 0x1417d98bf: or r9, rax
    r9 = v15054;

    // 0x1417d98cc: mov rdx, r9
    rdx = v15070;

    // 0x1417d98cf: xor rdx, rax
    rdx = v15077;

    // 0x1417d98d6: mov rcx, rdx
    rcx = v15088;

    // 0x1417d98dd: mov r12, rdx
    r12 = v15088;

    // 0x1417d98f4: mov rsi, r9
    rsi = v15070;

    // 0x1417d98f7: xor rsi, rdx
    rsi = v15124;

    // 0x1417d98fe: mov rcx, rsi
    rcx = v15135;

    // 0x1417d9905: mov rdi, rsi
    rdi = v15135;

    // 0x1417d9927: mov r15, qword ptr [rbp - 8]
    r15 = v10377;

    // 0x1417d992b: mov rax, r15
    rax = v15203;

    // 0x1417d9937: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v13390;

    // 0x1417d993e: mov rsi, r8
    rsi = v15223;

    // 0x1417d994b: mov rcx, r15
    rcx = v15203;

    // 0x1417d994e: mov r14, r15
    r14 = v15203;

    // 0x1417d995b: mov rdx, r8
    rdx = v15223;

    // 0x1417d995e: mov r15, r8
    r15 = v15223;

    // 0x1417d998d: mov rax, r14
    rax = v15252;

    // 0x1417d9994: mov r11, r15
    r11 = v15272;

    // 0x1417d9a9e: mov r14, qword ptr [rbp - 0x10]
    r14 = v9843;

    // 0x1417d9aa8: mov r8, qword ptr [rbp - 0x18]
    r8 = v8819;

    // 0x1417d9ad8: mov r13, r8
    r13 = v15835;

    // 0x1417d9b68: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12971;

    // 0x1417d9b6e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12991;

    // 0x1417d9b8e: mov r10, qword ptr [rbp - 0x70]
    r10 = v13026;

    // 0x1417d9bb6: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13059;

    // 0x1417d9bda: mov rdi, r10
    rdi = v16298;

    // 0x1417d9c29: mov rcx, qword ptr [rbp - 8]
    rcx = v10377;

    // 0x1417d9c3e: mov rax, rsi
    rax = v16488;

    // 0x1417d9c4f: mov r10, rcx
    r10 = v16460;

    // 0x1417d9c52: mov r8, rcx
    r8 = v16460;

    // 0x1417d9c59: mov rcx, r15
    rcx = v15272;

    // 0x1417d9caa: mov rdi, r8
    rdi = v16523;

    // 0x1417d9cb1: mov r8, r15
    r8 = v15272;

    // 0x1417d9d02: or rdx, rax
    rdx = v16764;

    // 0x1417d9d0b: mov r8, r13
    r8 = v15909;

    // 0x1417d9d1a: mov rax, rsi
    rax = v16834;

    // 0x1417d9d2e: or rdx, rax
    rdx = v16847;

    // 0x1417d9d38: mov r11, r14
    r11 = v15824;

    // 0x1417d9d83: or rdx, rdi
    rdx = v16933;

    // 0x1417d9de3: or rdx, rax
    rdx = v17115;

    // 0x1417d9df9: mov rax, rdi
    rax = v17171;

    // 0x1417d9e0d: or rdx, rax
    rdx = v17184;

    // 0x1417d9e66: or rdx, rdi
    rdx = v17263;

    // 0x1417d9ec6: or rdx, rax
    rdx = v17398;

    // 0x1417d9ecc: mov r10, qword ptr [rbp - 8]
    r10 = v10377;

    // 0x1417d9ed6: mov rax, rsi
    rax = v17476;

    // 0x1417d9ed9: mov rdi, rsi
    rdi = v17476;

    // 0x1417d9eff: mov r8, r15
    r8 = v15272;

    // 0x1417d9fb2: mov rsi, rdx
    rsi = v17794;

    // 0x1417d9fbc: mov rcx, rsi
    rcx = v17812;

    // 0x1417d9fc3: mov r8, rsi
    r8 = v17812;

    // 0x1417d9fde: mov rsi, rdx
    rsi = v17794;

    // 0x1417d9fe8: mov rcx, rsi
    rcx = v17863;

    // 0x1417d9fef: mov rdi, rsi
    rdi = v17863;

    // 0x1417da01a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10476;

    // 0x1417da01e: add rcx, qword ptr [rbp - 0xe0]
    rcx = v17947;

    // 0x1417da029: mov rax, qword ptr [rbp - 0x1c0]
    rax = v10511;

    // 0x1417da03d: mov rbx, r13
    rbx = v15909;

    // 0x1417da047: mov rcx, rbx
    rcx = v17989;

    // 0x1417da04e: mov r11, rbx
    r11 = v17989;

    // 0x1417da076: mov rsi, r13
    rsi = v15909;

    // 0x1417da080: mov rcx, rsi
    rcx = v18050;

    // 0x1417da087: mov rbx, rsi
    rbx = v18050;

    // 0x1417da0a5: mov r14, r13
    r14 = v15909;

    // 0x1417da0af: mov rcx, r14
    rcx = v18108;

    // 0x1417da0b6: mov r15, r14
    r15 = v18108;

    // 0x1417da0fd: mov rdi, r13
    rdi = v15909;

    // 0x1417da107: mov rcx, rdi
    rcx = v18212;

    // 0x1417da10e: mov r14, rdi
    r14 = v18212;

    // 0x1417da149: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10097;

    // 0x1417da150: mov r11, r14
    r11 = v18297;

    // 0x1417da153: xor r11, rsi
    r11 = v18295;

    // 0x1417da15a: mov rcx, r11
    rcx = v18308;

    // 0x1417da161: mov rbx, r11
    rbx = v18308;

    // 0x1417da178: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10200;

    // 0x1417da1b0: mov rsi, r14
    rsi = v18297;

    // 0x1417da1b3: xor rsi, rax
    rsi = v18411;

    // 0x1417da1ba: mov rcx, rsi
    rcx = v18422;

    // 0x1417da1c1: mov r11, rsi
    r11 = v18422;

    // 0x1417da204: mov rsi, r14
    rsi = v18297;

    // 0x1417da207: xor rsi, rax
    rsi = v18517;

    // 0x1417da20e: mov rcx, rsi
    rcx = v18528;

    // 0x1417da211: mov rbx, rsi
    rbx = v18528;

    // 0x1417da257: mov r15, qword ptr [rbp - 0x50]
    r15 = v12142;

    // 0x1417da25b: mov rsi, r15
    rsi = v18625;

    // 0x1417da265: mov rcx, rsi
    rcx = v18636;

    // 0x1417da26c: mov rbx, rsi
    rbx = v18636;

    // 0x1417da283: mov r14, qword ptr [rbp - 0xb0]
    r14 = v12207;

    // 0x1417da2bb: mov rsi, r15
    rsi = v18625;

    // 0x1417da2c5: mov rcx, rsi
    rcx = v18758;

    // 0x1417da2cc: mov rbx, rsi
    rbx = v18758;

    // 0x1417da314: mov rbx, r15
    rbx = v18625;

    // 0x1417da31e: mov rcx, rbx
    rcx = v18871;

    // 0x1417da325: mov rsi, rbx
    rsi = v18871;

    // 0x1417da367: mov rsi, r9
    rsi = v15070;

    // 0x1417da36a: xor rsi, rax
    rsi = v18966;

    // 0x1417da371: mov rcx, rsi
    rcx = v18977;

    // 0x1417da378: mov r14, rsi
    r14 = v18977;

    // 0x1417da37f: shr r14, cl
    r14 = v18992;

    // 0x1417da391: mov rdi, qword ptr [rbp - 0x28]
    rdi = v15175;

    // 0x1417da3c5: mov rsi, r9
    rsi = v15070;

    // 0x1417da3c8: xor rsi, rax
    rsi = v19092;

    // 0x1417da3cf: mov rcx, rsi
    rcx = v19103;

    // 0x1417da3d6: mov r11, rsi
    r11 = v19103;

    // 0x1417da41c: xor r9, rax
    r9 = v19198;

    // 0x1417da423: mov rcx, r9
    rcx = v19207;

    // 0x1417da42a: mov rsi, r9
    rsi = v19207;

    // 0x1417da472: mov rsi, rdx
    rsi = v17794;

    // 0x1417da47c: mov rcx, rsi
    rcx = v19313;

    // 0x1417da483: mov r9, rsi
    r9 = v19313;

    // 0x1417da4c6: mov rsi, rdx
    rsi = v17794;

    // 0x1417da4d0: mov rcx, rsi
    rcx = v19419;

    // 0x1417da4d7: mov r9, rsi
    r9 = v19419;

    // 0x1417da4de: shr r9, cl
    r9 = v19434;

    // 0x1417da524: mov rcx, rdx
    rcx = v19523;

    // 0x1417da52b: mov rsi, rdx
    rsi = v19523;

    // 0x1417da53c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9037;

    // 0x1417da540: mov r9, qword ptr [rbp - 0x78]
    r9 = v9056;

    // 0x1417da563: mov rax, qword ptr [rbp - 0x48]
    rax = v9175;

    // 0x1417da586: mov rsi, r8
    rsi = v19613;

    // 0x1417da589: xor rsi, rdx
    rsi = v19637;

    // 0x1417da590: mov rcx, rsi
    rcx = v19648;

    // 0x1417da597: mov rax, rsi
    rax = v19648;

    // 0x1417da5b2: mov rsi, r8
    rsi = v19613;

    // 0x1417da5b5: mov r9, r8
    r9 = v19613;

    // 0x1417da5b8: xor rsi, rdx
    rsi = v19688;

    // 0x1417da5bf: mov rcx, rsi
    rcx = v19701;

    // 0x1417da5c6: mov r8, rsi
    r8 = v19701;

    // 0x1417da5cd: shr r8, cl
    r8 = v19716;

    // 0x1417da5f1: mov r8, r9
    r8 = v19692;

    // 0x1417da5f4: mov r15, r9
    r15 = v19692;

    // 0x1417da5f7: xor r8, rdx
    r8 = v19757;

    // 0x1417da5fe: mov rcx, r8
    rcx = v19770;

    // 0x1417da605: mov r9, r8
    r9 = v19770;

    // 0x1417da645: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8356;

    // 0x1417da64b: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v8386;

    // 0x1417da655: mov r12, qword ptr [rbp - 0x20]
    r12 = v17949;

    // 0x1417da659: lea r14, [r12 + r10]
    r14 = v19900;

    // 0x1417da671: imul rdx, rdi
    rdx = v19906;

    // 0x1417da685: mov r8, r15
    r8 = v19761;

    // 0x1417da68f: xor r8, rsi
    r8 = v19940;

    // 0x1417da696: mov rcx, r8
    rcx = v19962;

    // 0x1417da69d: mov r9, r8
    r9 = v19962;

    // 0x1417da6c7: mov rdi, rsi
    rdi = v20033;

    // 0x1417da6d4: mov r8, r15
    r8 = v19761;

    // 0x1417da6d7: xor r8, rsi
    r8 = v20037;

    // 0x1417da6de: mov rcx, r8
    rcx = v20048;

    // 0x1417da6e5: mov r9, r8
    r9 = v20048;

    // 0x1417da709: mov rax, r9
    rax = v20108;

    // 0x1417da70f: sub rax, r10
    rax = v20128;

    // 0x1417da72c: mov rax, qword ptr [rbp - 0x1f0]
    rax = v14231;

    // 0x1417da73c: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v14382;

    // 0x1417da75b: mov r8, rax
    r8 = v20222;

    // 0x1417da75e: xor r8, rdi
    r8 = v20224;

    // 0x1417da765: mov rcx, r8
    rcx = v20235;

    // 0x1417da76c: mov rdx, r8
    rdx = v20235;

    // 0x1417da783: add r14, rsi
    r14 = v20266;

    // 0x1417da79b: mov r8, rax
    r8 = v20222;

    // 0x1417da79e: xor r8, rsi
    r8 = v20304;

    // 0x1417da7a5: mov rcx, r8
    rcx = v20315;

    // 0x1417da7ac: mov rdi, r8
    rdi = v20315;

    // 0x1417da7ca: mov r9, rax
    r9 = v20222;

    // 0x1417da7cd: xor r9, r8
    r9 = v20362;

    // 0x1417da7d4: mov rcx, r9
    rcx = v20373;

    // 0x1417da7db: mov rsi, r9
    rsi = v20373;

    // 0x1417da806: xor rax, rdi
    rax = v20429;

    // 0x1417da80d: mov rcx, rax
    rcx = v20438;

    // 0x1417da814: mov r8, rax
    r8 = v20438;

    // 0x1417da82b: or rcx, r11
    rcx = v20404;

    // 0x1417da845: or rax, rcx
    rax = v20476;

    // 0x1417da875: mov r8, rdx
    r8 = v20559;

    // 0x1417da878: xor r8, rdi
    r8 = v20561;

    // 0x1417da87f: mov rcx, r8
    rcx = v20572;

    // 0x1417da886: mov rsi, r8
    rsi = v20572;

    // 0x1417da89d: mov r11, rdx
    r11 = v20559;

    // 0x1417da8a0: xor r11, r9
    r11 = v20608;

    // 0x1417da8a7: mov rcx, r11
    rcx = v20619;

    // 0x1417da8ae: mov r8, r11
    r8 = v20619;

    // 0x1417da8d0: mov r9, rdx
    r9 = v20559;

    // 0x1417da8d3: xor r9, rdi
    r9 = v20670;

    // 0x1417da8da: mov rcx, r9
    rcx = v20681;

    // 0x1417da8e1: mov r11, r9
    r11 = v20681;

    // 0x1417da90f: or rdi, rcx
    rdi = v20712;

    // 0x1417da91c: xor rdx, r8
    rdx = v20753;

    // 0x1417da923: mov rcx, rdx
    rcx = v20762;

    // 0x1417da92a: mov r9, rdx
    r9 = v20762;

    // 0x1417da94f: or rcx, rdi
    rcx = v20746;

    // 0x1417da96a: mov rdx, qword ptr [rbp - 0x210]
    rdx = v12627;

    // 0x1417da971: mov rax, rdx
    rax = v20861;

    // 0x1417da974: xor rax, rdi
    rax = v20859;

    // 0x1417da97b: mov rcx, rax
    rcx = v20872;

    // 0x1417da982: mov rsi, rax
    rsi = v20872;

    // 0x1417da999: mov r9, rdx
    r9 = v20861;

    // 0x1417da99c: xor r9, r8
    r9 = v20908;

    // 0x1417da9a3: mov rcx, r9
    rcx = v20919;

    // 0x1417da9aa: mov rax, r9
    rax = v20919;

    // 0x1417da9cc: mov r8, rdx
    r8 = v20861;

    // 0x1417da9cf: xor r8, rdi
    r8 = v20970;

    // 0x1417da9d6: mov rcx, r8
    rcx = v20981;

    // 0x1417da9dd: mov r9, r8
    r9 = v20981;

    // 0x1417daa0b: or rsi, rcx
    rsi = v21012;

    // 0x1417daa18: xor rdx, rdi
    rdx = v21053;

    // 0x1417daa1f: mov rcx, rdx
    rcx = v21062;

    // 0x1417daa26: mov r8, rdx
    r8 = v21062;

    // 0x1417daa49: or rax, rsi
    rax = v21046;

    // 0x1417daa5d: mov rax, qword ptr [rbp - 0x1d8]
    rax = v16966;

    // 0x1417daa6d: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v17130;

    // 0x1417daa88: mov r8, rax
    r8 = v21198;

    // 0x1417daa8b: xor r8, rdi
    r8 = v21200;

    // 0x1417daa92: mov rcx, r8
    rcx = v21211;

    // 0x1417daa99: mov rsi, r8
    rsi = v21211;

    // 0x1417daaad: mov r10, rax
    r10 = v21198;

    // 0x1417daab0: xor r10, r9
    r10 = v21240;

    // 0x1417daab7: mov rcx, r10
    rcx = v21251;

    // 0x1417daabe: mov r11, r10
    r11 = v21251;

    // 0x1417daaf0: mov r9, rax
    r9 = v21198;

    // 0x1417daaf3: xor r9, rdi
    r9 = v21318;

    // 0x1417daafa: mov rcx, r9
    rcx = v21329;

    // 0x1417dab01: mov r10, r9
    r10 = v21329;

    // 0x1417dab22: or rdi, r8
    rdi = v21311;

    // 0x1417dab2f: xor rax, r8
    rax = v21392;

    // 0x1417dab36: mov rcx, rax
    rcx = v21401;

    // 0x1417dab3d: mov r9, rax
    r9 = v21401;

    // 0x1417dab60: or rax, rdi
    rax = v21385;

    // 0x1417dab74: mov r11, qword ptr [rbp - 0x250]
    r11 = v10228;

    // 0x1417dab8d: mov r8, r11
    r8 = v21501;

    // 0x1417dab90: xor r8, rdi
    r8 = v21508;

    // 0x1417dab97: mov rcx, r8
    rcx = v21519;

    // 0x1417dab9e: mov rsi, r8
    rsi = v21519;

    // 0x1417dabb2: mov r10, r11
    r10 = v21501;

    // 0x1417dabb5: xor r10, r9
    r10 = v21548;

    // 0x1417dabbc: mov rcx, r10
    rcx = v21559;

    // 0x1417dabc3: mov rax, r10
    rax = v21559;

    // 0x1417dabf5: mov r8, r11
    r8 = v21501;

    // 0x1417dabf8: xor r8, rsi
    r8 = v21626;

    // 0x1417dabff: mov rcx, r8
    rcx = v21637;

    // 0x1417dac06: mov r9, r8
    r9 = v21637;

    // 0x1417dac27: or rsi, rdi
    rsi = v21619;

    // 0x1417dac34: mov r9, r11
    r9 = v21501;

    // 0x1417dac37: xor r9, rdi
    r9 = v21700;

    // 0x1417dac3e: mov rcx, r9
    rcx = v21711;

    // 0x1417dac45: mov r8, r9
    r8 = v21711;

    // 0x1417dac68: or rax, rsi
    rax = v21693;

    // 0x1417dac81: mov r10, qword ptr [rbp - 0x258]
    r10 = v10493;

    // 0x1417dac88: mov rax, r10
    rax = v21807;

    // 0x1417dac8b: xor rax, rdi
    rax = v21805;

    // 0x1417dac92: mov rcx, rax
    rcx = v21818;

    // 0x1417dac99: mov rsi, rax
    rsi = v21818;

    // 0x1417dacb0: mov r9, r10
    r9 = v21807;

    // 0x1417dacb3: xor r9, r8
    r9 = v21854;

    // 0x1417dacba: mov rcx, r9
    rcx = v21865;

    // 0x1417dacc1: mov rax, r9
    rax = v21865;

    // 0x1417dace3: mov r8, r10
    r8 = v21807;

    // 0x1417dace6: xor r8, rdi
    r8 = v21916;

    // 0x1417daced: mov rcx, r8
    rcx = v21927;

    // 0x1417dacf4: mov r9, r8
    r9 = v21927;

    // 0x1417dad22: or rsi, rcx
    rsi = v21958;

    // 0x1417dad2f: mov r9, r10
    r9 = v21807;

    // 0x1417dad32: xor r9, rdi
    r9 = v21999;

    // 0x1417dad39: mov rcx, r9
    rcx = v22010;

    // 0x1417dad40: mov r8, r9
    r8 = v22010;

    // 0x1417dad63: or rax, rsi
    rax = v21992;

    // 0x1417dad79: and r12, rax
    r12 = v22097;

    // 0x1417dad84: mov r11, qword ptr [rbp - 0x260]
    r11 = v9885;

    // 0x1417dad8e: movabs rdx, 0xb5c96d1453334aab
    rdx = 0xb5c96d1453334aab;

    // 0x1417dad98: mov r8, r11
    r8 = v22117;

    // 0x1417dad9b: xor r8, rdx
    r8 = v22124;

    // 0x1417dada2: mov rcx, r8
    rcx = v22135;

    // 0x1417dada9: mov rdi, r8
    rdi = v22135;

    // 0x1417dadbd: mov r10, r11
    r10 = v22117;

    // 0x1417dadc0: xor r10, r9
    r10 = v22164;

    // 0x1417dadc7: mov rcx, r10
    rcx = v22175;

    // 0x1417dadce: mov rsi, r10
    rsi = v22175;

    // 0x1417dae00: mov r8, r11
    r8 = v22117;

    // 0x1417dae03: xor r8, rdi
    r8 = v22242;

    // 0x1417dae0a: mov rcx, r8
    rcx = v22253;

    // 0x1417dae11: mov r10, r8
    r10 = v22253;

    // 0x1417dae32: or r8, r9
    r8 = v22235;

    // 0x1417dae3f: mov r10, r11
    r10 = v22117;

    // 0x1417dae42: xor r10, rdi
    r10 = v22316;

    // 0x1417dae49: mov rcx, r10
    rcx = v22327;

    // 0x1417dae50: mov r9, r10
    r9 = v22327;

    // 0x1417dae73: or rcx, r8
    rcx = v22309;

    // 0x1417dae80: movabs r13, 0xffffffffffff
    r13 = 0xffffffffffff;

    // 0x1417dae8a: and r12, r13
    r12 = v22414;

    // 0x1417dae8d: mov rcx, qword ptr [rbp - 0x270]
    rcx = v9847;

    // 0x1417dae97: mov ebx, 0xff
    rbx = 0xff;

    // 0x1417daea6: mov r9, rcx
    r9 = v22425;

    // 0x1417daea9: mov rax, rcx
    rax = v22425;

    // 0x1417daeac: xor r9, r8
    r9 = v22434;

    // 0x1417daeb3: mov rcx, r9
    rcx = v22447;

    // 0x1417daeba: mov rsi, r9
    rsi = v22447;

    // 0x1417daed8: mov r8, rax
    r8 = v22438;

    // 0x1417daedb: xor r8, rdi
    r8 = v22494;

    // 0x1417daee2: mov rcx, r8
    rcx = v22505;

    // 0x1417daee9: mov r9, r8
    r9 = v22505;

    // 0x1417daf14: mov r9, rax
    r9 = v22438;

    // 0x1417daf17: xor r9, r8
    r9 = v22561;

    // 0x1417daf1e: mov rcx, r9
    rcx = v22572;

    // 0x1417daf25: mov r10, r9
    r10 = v22572;

    // 0x1417daf50: xor rax, r9
    rax = v22628;

    // 0x1417daf57: mov rcx, rax
    rcx = v22637;

    // 0x1417daf5e: mov r10, rax
    r10 = v22637;

    // 0x1417daf68: or r8, rdi
    r8 = v22554;

    // 0x1417daf84: or rcx, r8
    rcx = v22666;

    // 0x1417daf91: mov rax, qword ptr [rbp - 0x268]
    rax = v9971;

    // 0x1417dafa5: mov r9, rax
    r9 = v22733;

    // 0x1417dafa8: xor r9, r8
    r9 = v22740;

    // 0x1417dafaf: mov rcx, r9
    rcx = v22751;

    // 0x1417dafb6: mov rsi, r9
    rsi = v22751;

    // 0x1417dafca: and r12, rcx
    r12 = v22780;

    // 0x1417dafcd: or r12, rdi
    r12 = 0xffffffffffffffff;

    // 0x1417dafe1: mov r9, rax
    r9 = v22733;

    // 0x1417dafe4: xor r9, rdi
    r9 = v22807;

    // 0x1417dafeb: mov rcx, r9
    rcx = v22818;

    // 0x1417daff2: mov r8, r9
    r8 = v22818;

    // 0x1417db010: mov r10, rax
    r10 = v22733;

    // 0x1417db013: xor r10, r9
    r10 = v22865;

    // 0x1417db01a: mov rcx, r10
    rcx = v22876;

    // 0x1417db021: mov rdi, r10
    rdi = v22876;

    // 0x1417db04c: xor rax, r8
    rax = v22932;

    // 0x1417db053: mov rcx, rax
    rcx = v22941;

    // 0x1417db05a: mov r9, rax
    r9 = v22941;

    // 0x1417db071: or rcx, r11
    rcx = v22907;

    // 0x1417db08d: or rsi, rcx
    rsi = v22979;

    // 0x1417db094: mov rax, qword ptr [rbp - 0x298]
    rax = v10016;

    // 0x1417db0a8: mov r9, rax
    r9 = v23031;

    // 0x1417db0ab: xor r9, r8
    r9 = v23038;

    // 0x1417db0b2: mov rcx, r9
    rcx = v23049;

    // 0x1417db0b9: mov rsi, r9
    rsi = v23049;

    // 0x1417db0d0: mov r11, rax
    r11 = v23031;

    // 0x1417db0d3: xor r11, r10
    r11 = v23085;

    // 0x1417db0da: mov rcx, r11
    rcx = v23096;

    // 0x1417db0e1: mov r9, r11
    r9 = v23096;

    // 0x1417db103: mov r10, rax
    r10 = v23031;

    // 0x1417db106: xor r10, r8
    r10 = v23147;

    // 0x1417db10d: mov rcx, r10
    rcx = v23158;

    // 0x1417db114: mov r11, r10
    r11 = v23158;

    // 0x1417db132: xor r11, rsi
    r11 = 0x79e61b9abebf7f8e;

    // 0x1417db142: or r8, rcx
    r8 = v23189;

    // 0x1417db14f: xor rax, r9
    rax = v23230;

    // 0x1417db156: mov rcx, rax
    rcx = v23239;

    // 0x1417db15d: mov r10, rax
    r10 = v23239;

    // 0x1417db182: or rcx, r8
    rcx = v23223;

    // 0x1417db195: mov rax, qword ptr [rbp - 0x2a8]
    rax = v9937;

    // 0x1417db19c: and rax, rbx
    rax = 0x0;

    // 0x1417db1a9: mov r10, rax
    r10 = v23345;

    // 0x1417db1ac: xor r10, r8
    r10 = v23352;

    // 0x1417db1b3: mov rcx, r10
    rcx = v23363;

    // 0x1417db1ba: mov r9, r10
    r9 = v23363;

    // 0x1417db1c1: shr r9, cl
    r9 = v23378;

    // 0x1417db1c4: or edi, esi
    rdi = 0xffffffff;

    // 0x1417db1d7: mov r10, rax
    r10 = v23345;

    // 0x1417db1da: xor r10, r8
    r10 = v23410;

    // 0x1417db1e1: mov rcx, r10
    rcx = v23421;

    // 0x1417db1e4: shr rcx, 0x3c
    rcx = 0xa;

    // 0x1417db1e8: mov rsi, r10
    rsi = v23421;

    // 0x1417db1f5: imul rsi, r8
    rsi = 0x991670cfb9f581f0;

    // 0x1417db206: xor r8, r9
    r8 = 0x0;

    // 0x1417db209: movabs r9, 0x8b1d44ad6456555b
    r9 = 0x8b1d44ad6456555b;

    // 0x1417db213: mov r10, rax
    r10 = v23345;

    // 0x1417db216: xor r10, r9
    r10 = v23477;

    // 0x1417db219: imul r10, r9
    r10 = 0xc9f944ca8d998e59;

    // 0x140433a74: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140433a79;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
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
    *(uint8_t*)0x7fff001fee97 = t290;
    *(uint8_t*)0x7fff001fee96 = t291;
    *(uint8_t*)0x7fff001fee95 = t292;
    *(uint8_t*)0x7fff001fee94 = t293;
    *(uint8_t*)0x7fff001fee93 = t294;
    *(uint8_t*)0x7fff001fee92 = t295;
    *(uint8_t*)0x7fff001fee91 = t296;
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
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t318;
    *(uint8_t*)0x7fff001fef3e = t319;
    *(uint8_t*)0x7fff001fef3d = t320;
    *(uint8_t*)0x7fff001fef3c = t321;
    *(uint8_t*)0x7fff001fef3b = t322;
    *(uint8_t*)0x7fff001fef3a = t323;
    *(uint8_t*)0x7fff001fef39 = t324;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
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
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140433a83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141670cd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141670ce5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14275c975: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14275c99a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa4e6d727765b3e77;

    // 0x14275c9ae: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa4e6d727765b3e78;

    // 0x14275c9b1: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x14275c9c9: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x14275ca64: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2980;

    // 0x14275ca7d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3008;

    // 0x14275ca97: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v2838;

    // 0x14275caa6: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3062;

    // 0x14275caae: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3077;

    // 0x14275cabd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x14275cac4: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3119;

    // 0x14275caf1: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t360;
    *(uint8_t*)0x7fff001fecf6 = t361;
    *(uint8_t*)0x7fff001fecf5 = t362;
    *(uint8_t*)0x7fff001fecf4 = t363;
    *(uint8_t*)0x7fff001fecf3 = t364;
    *(uint8_t*)0x7fff001fecf2 = t365;
    *(uint8_t*)0x7fff001fecf1 = t366;
    *(uint64_t*)0x7fff001fecf0 = v3164;

    // 0x14275caf8: cmp rcx, rax
    *(bytes<0>*)<sym> = t367;

    // 0x14275cafb: mov edx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x14275cafd: adc edx, 0
    *(bytes<0>*)<sym> = t369;

    // 0x14275cb6c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v3322;

    // 0x14275cb82: cmp r12, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x14275cb96: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t378;
    *(uint8_t*)0x7fff001fedbe = t379;
    *(uint8_t*)0x7fff001fedbd = t380;
    *(uint8_t*)0x7fff001fedbc = t381;
    *(uint8_t*)0x7fff001fedbb = t382;
    *(uint8_t*)0x7fff001fedba = t383;
    *(uint8_t*)0x7fff001fedb9 = t384;
    *(uint64_t*)0x7fff001fedb8 = v3218;

    // 0x14275cbbc: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t385;
    *(uint8_t*)0x7fff001fedde = t386;
    *(uint8_t*)0x7fff001feddd = t387;
    *(uint8_t*)0x7fff001feddc = t388;
    *(uint8_t*)0x7fff001feddb = t389;
    *(uint8_t*)0x7fff001fedda = t390;
    *(uint8_t*)0x7fff001fedd9 = t391;
    *(uint64_t*)0x7fff001fedd8 = v3305;

    // 0x14275cbcd: cmp r12, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x14275cbd4: and edi, r8d
    *(bytes<0>*)<sym> = t393;

    // 0x14275cbda: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint32_t*)0x7fff001fedd0 = v3474;

    // 0x14275cc18: cmp r12, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x14275cc1f: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedac = t398;
    *(uint32_t*)0x7fff001fedac = t399;

    // 0x14275cc25: mov edi, dword ptr [r11 + 0x30]
    *(bytes<0>*)<sym> = t400;

    // 0x14275cc91: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t401;
    *(uint8_t*)0x7fff001fed96 = t402;
    *(uint8_t*)0x7fff001fed95 = t403;
    *(uint8_t*)0x7fff001fed94 = t404;
    *(uint8_t*)0x7fff001fed93 = t287;
    *(uint8_t*)0x7fff001fed92 = t288;
    *(uint8_t*)0x7fff001fed91 = t289;
    *(uint64_t*)0x7fff001fed90 = v3576;

    // 0x14275ccc7: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t405;
    *(uint8_t*)0x7fff001fede6 = t406;
    *(uint8_t*)0x7fff001fede5 = t407;
    *(uint8_t*)0x7fff001fede4 = t408;
    *(uint8_t*)0x7fff001fede3 = t409;
    *(uint8_t*)0x7fff001fede2 = t410;
    *(uint8_t*)0x7fff001fede1 = t411;
    *(uint64_t*)0x7fff001fede0 = v3676;

    // 0x14275ccd8: and r10d, esi
    *(bytes<0>*)<sym> = t412;

    // 0x14275ccdb: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t416;
    *(uint8_t*)0x7fff001fedf3 = t417;
    *(uint8_t*)0x7fff001fedf2 = t418;
    *(uint8_t*)0x7fff001fedf1 = t419;
    *(uint64_t*)0x7fff001fedf0 = v3786;

    // 0x14275cce5: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3287;

    // 0x14275ccec: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3829;

    // 0x14275ccf7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v3842;

    // 0x14275cd02: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3855;

    // 0x14275cd0a: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3868;

    // 0x14275cd18: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t427;
    *(uint8_t*)0x7fff001fed26 = t428;
    *(uint8_t*)0x7fff001fed25 = t429;
    *(uint8_t*)0x7fff001fed24 = t430;
    *(uint8_t*)0x7fff001fed23 = t431;
    *(uint8_t*)0x7fff001fed22 = t432;
    *(uint8_t*)0x7fff001fed21 = t433;
    *(uint64_t*)0x7fff001fed20 = v3881;

    // 0x14275cd26: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t434;
    *(uint8_t*)0x7fff001fed9e = t435;
    *(uint8_t*)0x7fff001fed9d = t436;
    *(uint8_t*)0x7fff001fed9c = t437;
    *(uint8_t*)0x7fff001fed9b = t438;
    *(uint8_t*)0x7fff001fed9a = t439;
    *(uint8_t*)0x7fff001fed99 = t440;
    *(uint64_t*)0x7fff001fed98 = v3894;

    // 0x14275cd42: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t441;
    *(uint8_t*)0x7fff001fed16 = t442;
    *(uint8_t*)0x7fff001fed15 = t443;
    *(uint8_t*)0x7fff001fed14 = t444;
    *(uint8_t*)0x7fff001fed13 = t445;
    *(uint8_t*)0x7fff001fed12 = t446;
    *(uint8_t*)0x7fff001fed11 = t447;
    *(uint64_t*)0x7fff001fed10 = v3911;

    // 0x14275cd50: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3924;

    // 0x14275cd5e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3937;

    // 0x14275cd6c: mov qword ptr [r15 + r11], rsi
    *(uint8_t*)0x7fff001fed77 = t427;
    *(uint8_t*)0x7fff001fed76 = t428;
    *(uint8_t*)0x7fff001fed75 = t429;
    *(uint8_t*)0x7fff001fed74 = t430;
    *(uint8_t*)0x7fff001fed73 = t431;
    *(uint8_t*)0x7fff001fed72 = t432;
    *(uint8_t*)0x7fff001fed71 = t433;
    *(uint64_t*)0x7fff001fed70 = v3881;

    // 0x14275cd74: mov esi, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x14275cd77: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = t448;

    // 0x14275cda4: mov qword ptr [rdi + r11], r12
    *(uint8_t*)0x7fff001fed77 = t441;
    *(uint8_t*)0x7fff001fed76 = t442;
    *(uint8_t*)0x7fff001fed75 = t443;
    *(uint8_t*)0x7fff001fed74 = t444;
    *(uint8_t*)0x7fff001fed73 = t445;
    *(uint8_t*)0x7fff001fed72 = t446;
    *(uint8_t*)0x7fff001fed71 = t447;
    *(uint64_t*)0x7fff001fed70 = v3911;

    // 0x14275cdac: mov qword ptr [rdi + r11], rax
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v3909;

    // 0x14275cdc4: cmp r15, rax
    *(bytes<0>*)<sym> = t456;

    // 0x14275cdcf: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb4 = t457;
    *(uint32_t*)0x7fff001fedb4 = t458;

    // 0x14275cdd4: and eax, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x14275cdd6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v4083;

    // 0x14275cddd: or esi, eax
    *(bytes<0>*)<sym> = t467;

    // 0x14275ceec: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v3907;

    // 0x14275cf16: mov qword ptr [r13 + r14], rcx
    *(uint64_t*)0x7fff001fed70 = v4453;

    // 0x14275cf23: mov qword ptr [rcx + r14], r10
    *(uint64_t*)0x7fff001fed70 = v4468;

    // 0x14275cf3b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6e2e8c851132bac7;

    // 0x14275cf4c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4513;

    // 0x14275d041: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14275d057: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4814;

    // 0x14275d0b3: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4933;

    // 0x14275d0d1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4972;

    // 0x14275d0f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff;

    // 0x14275d16d: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5027;

    // 0x14275d1f5: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x14275d25c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x14275d301: cmp r11, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x14275d30c: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t469;
    *(uint8_t*)0x7fff001fee2f = t469;

    // 0x14275d345: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t470;
    *(uint8_t*)0x7fff001fed3e = t471;
    *(uint8_t*)0x7fff001fed3d = t472;
    *(uint8_t*)0x7fff001fed3c = t473;
    *(uint8_t*)0x7fff001fed3b = t474;
    *(uint8_t*)0x7fff001fed3a = t475;
    *(uint8_t*)0x7fff001fed39 = t476;
    *(uint64_t*)0x7fff001fed38 = v5710;

    // 0x14275d3d0: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v5888;

    // 0x14275d3e5: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5917;

    // 0x14275d3ec: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v5652;

    // 0x14275d45b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6054;

    // 0x14275d465: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6088;

    // 0x14275d480: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14275d486: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffd5e9;

    // 0x14275d4fd: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v6266;

    // 0x14275d50b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6286;

    // 0x14275d52f: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v6354;

    // 0x14275d541: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xbd;
    *(uint8_t*)0x7fff001fee42 = 0x2f;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v6096;

    // 0x14275d544: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t484;
    *(uint8_t*)0x7fff001fee4e = t485;
    *(uint8_t*)0x7fff001fee4d = t486;
    *(uint8_t*)0x7fff001fee4c = t487;
    *(uint8_t*)0x7fff001fee4b = t488;
    *(uint8_t*)0x7fff001fee4a = t489;
    *(uint8_t*)0x7fff001fee49 = t490;
    *(uint64_t*)0x7fff001fee48 = v6378;

    // 0x14275d548: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t399;

    // 0x14275d556: mov eax, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t458;

    // 0x14275d55c: movzx eax, al
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x14275d573: movzx ecx, sil
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x14275d577: and edx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14275d579: movzx ecx, dl
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x14275d57e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = t502;
    *(uint8_t*)0x7fff001fedd2 = t503;
    *(uint8_t*)0x7fff001fedd1 = t504;
    *(uint64_t*)0x7fff001fedd0 = v6498;

    // 0x14275d5ce: mov qword ptr [r10 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6577;

    // 0x14275d5d2: mov qword ptr [r10 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6585;

    // 0x14275d633: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v6673;

    // 0x14275d661: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
    *(uint64_t*)0x7fff001fee20 = v6734;

    // 0x14275d6b2: xor esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x14275d6b4: imul eax, esi
    *(bytes<0>*)<sym> = t513;

    // 0x14275d6dc: xor r9d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x14275d6df: imul esi, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x14275d6e3: xor esi, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14275d6ed: movzx esi, sil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x14275d79b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v6361;

    // 0x14275d7e8: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t519;
    *(uint8_t*)0x7fff001feece = t520;
    *(uint8_t*)0x7fff001feecd = t521;
    *(uint8_t*)0x7fff001feecc = t522;
    *(uint8_t*)0x7fff001feecb = t523;
    *(uint8_t*)0x7fff001feeca = t524;
    *(uint8_t*)0x7fff001feec9 = t525;
    *(uint64_t*)0x7fff001feec8 = v7256;

    // 0x14275d8a6: cmp r9, rsi
    *(bytes<0>*)<sym> = t526;

    // 0x14275d8a9: adc edi, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x14275d8fd: cmp r8, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x14275d908: mov qword ptr [r14 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0xf7;
    *(uint8_t*)0x7fff001feeee = 0x20;
    *(uint8_t*)0x7fff001feeed = 0xf6;
    *(uint8_t*)0x7fff001feeec = 0x95;
    *(uint8_t*)0x7fff001feeeb = 0xcb;
    *(uint8_t*)0x7fff001feeea = 0x8a;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7531;

    // 0x14275d90f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t529;

    // 0x14275d912: adc esi, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t530;

    // 0x14275d967: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t531;
    *(uint8_t*)0x7fff001fef2e = t532;
    *(uint8_t*)0x7fff001fef2d = t533;
    *(uint8_t*)0x7fff001fef2c = t534;
    *(uint8_t*)0x7fff001fef2b = t535;
    *(uint8_t*)0x7fff001fef2a = t536;
    *(uint8_t*)0x7fff001fef29 = t537;
    *(uint64_t*)0x7fff001fef28 = v7683;

    // 0x14275d99d: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7738;

    // 0x14275d9eb: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v7839;

    // 0x14275da00: movzx r8d, al
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x14275da29: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v7912;

    // 0x14275da80: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7988;

    // 0x14275da87: mov qword ptr [r14 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7996;

    // 0x14275dae4: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbb;
    *(uint8_t*)0x7fff001fefde = 0xe2;
    *(uint8_t*)0x7fff001fefdd = 0x2f;
    *(uint8_t*)0x7fff001fefdc = 0x9e;
    *(uint8_t*)0x7fff001fefdb = 0xf6;
    *(uint8_t*)0x7fff001fefda = 0x23;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v8114;

    // 0x14275db43: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xbf;
    *(uint8_t*)0x7fff001fefe6 = 0x35;
    *(uint8_t*)0x7fff001fefe5 = 0x13;
    *(uint8_t*)0x7fff001fefe4 = 0xfa;
    *(uint8_t*)0x7fff001fefe3 = 0xec;
    *(uint8_t*)0x7fff001fefe2 = 0x8f;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v8221;

    // 0x14275db4d: and ecx, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x1417d86b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t555;
    *(uint8_t*)0x7fff001fee36 = t556;
    *(uint8_t*)0x7fff001fee35 = t557;
    *(uint8_t*)0x7fff001fee34 = t558;
    *(uint8_t*)0x7fff001fee33 = t559;
    *(uint8_t*)0x7fff001fee32 = t560;
    *(uint8_t*)0x7fff001fee31 = t561;
    *(uint64_t*)0x7fff001fee30 = v8299;

    // 0x1417d86c3: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8328;

    // 0x1417d86ce: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xf7;
    *(uint8_t*)0x7fff001fec6e = 0x59;
    *(uint8_t*)0x7fff001fec6d = 0x2e;
    *(uint8_t*)0x7fff001fec6c = 0x75;
    *(uint8_t*)0x7fff001fec6b = 0xbd;
    *(uint8_t*)0x7fff001fec6a = 0x2f;
    *(uint8_t*)0x7fff001fec69 = 0x1a;
    *(uint64_t*)0x7fff001fec68 = v8341;

    // 0x1417d86fd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ff0115f14aec4e;

    // 0x1417d8713: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7f5d86afef28eef2;

    // 0x1417d871a: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1417d8729: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7f5d86afef28eef1;

    // 0x1417d8733: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v8431;

    // 0x1417d876d: mov qword ptr [rbp - 0x3a0], r12
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x1;
    *(uint8_t*)0x7fff001fea93 = 0x40;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x3d;
    *(uint64_t*)0x7fff001fea90 = v8354;

    // 0x1417d8777: mov qword ptr [rbp - 0x320], r11
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x7f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xee;
    *(uint64_t*)0x7fff001feb10 = v8326;

    // 0x1417d8782: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8533;

    // 0x1417d8790: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = t562;
    *(uint8_t*)0x7fff001feade = t563;
    *(uint8_t*)0x7fff001feadd = t564;
    *(uint8_t*)0x7fff001feadc = t565;
    *(uint8_t*)0x7fff001feadb = t566;
    *(uint8_t*)0x7fff001feada = t567;
    *(uint8_t*)0x7fff001fead9 = t568;
    *(uint64_t*)0x7fff001fead8 = v8546;

    // 0x1417d879e: mov qword ptr [rbp - 0x348], r15
    *(uint8_t*)0x7fff001feaef = 0xf7;
    *(uint8_t*)0x7fff001feaee = 0x20;
    *(uint8_t*)0x7fff001feaed = 0xf6;
    *(uint8_t*)0x7fff001feaec = 0x95;
    *(uint8_t*)0x7fff001feaeb = 0xcb;
    *(uint8_t*)0x7fff001feaea = 0x8a;
    *(uint8_t*)0x7fff001feae9 = 0xf0;
    *(uint64_t*)0x7fff001feae8 = v8559;

    // 0x1417d87c1: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8578;

    // 0x1417d87cf: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v8591;

    // 0x1417d87dd: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v8604;

    // 0x1417d87eb: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v8617;

    // 0x1417d87f9: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0xbb;
    *(uint8_t*)0x7fff001fead6 = 0xe2;
    *(uint8_t*)0x7fff001fead5 = 0x2f;
    *(uint8_t*)0x7fff001fead4 = 0x9e;
    *(uint8_t*)0x7fff001fead3 = 0xf6;
    *(uint8_t*)0x7fff001fead2 = 0x23;
    *(uint8_t*)0x7fff001fead1 = 0x10;
    *(uint64_t*)0x7fff001fead0 = v8630;

    // 0x1417d881f: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint8_t*)0x7fff001fea88 = 0x0;
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint128_t*)0x7fff001fea80 = 0x0;

    // 0x1417d8827: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = t569;
    *(uint8_t*)0x7fff001feac6 = t570;
    *(uint8_t*)0x7fff001feac5 = t571;
    *(uint8_t*)0x7fff001feac4 = t572;
    *(uint8_t*)0x7fff001feac3 = t573;
    *(uint8_t*)0x7fff001feac2 = t574;
    *(uint8_t*)0x7fff001feac1 = t575;
    *(uint64_t*)0x7fff001feac0 = v8574;

    // 0x1417d886e: mov dword ptr [rsi + r9], edi
    *(uint8_t*)0x7fff001fea83 = 0x1a;
    *(uint8_t*)0x7fff001fea82 = 0xab;
    *(uint8_t*)0x7fff001fea81 = 0x29;
    *(uint32_t*)0x7fff001fea80 = 0x1aab2983;

    // 0x1417d8884: mov qword ptr [rbp - 0x368], rbx
    *(uint8_t*)0x7fff001feacf = t576;
    *(uint8_t*)0x7fff001feace = t577;
    *(uint8_t*)0x7fff001feacd = t578;
    *(uint8_t*)0x7fff001feacc = t579;
    *(uint8_t*)0x7fff001feacb = t580;
    *(uint8_t*)0x7fff001feaca = t581;
    *(uint8_t*)0x7fff001feac9 = t582;
    *(uint64_t*)0x7fff001feac8 = v8576;

    // 0x1417d8899: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8819;

    // 0x1417d88a7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xbf;
    *(uint8_t*)0x7fff001fedf6 = 0x35;
    *(uint8_t*)0x7fff001fedf5 = 0x13;
    *(uint8_t*)0x7fff001fedf4 = 0xfa;
    *(uint8_t*)0x7fff001fedf3 = 0xec;
    *(uint8_t*)0x7fff001fedf2 = 0x8f;
    *(uint8_t*)0x7fff001fedf1 = 0xe2;
    *(uint64_t*)0x7fff001fedf0 = v8356;

    // 0x1417d8903: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1417d891e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1417d8962: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v9037;

    // 0x1417d896a: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v9056;

    // 0x1417d8983: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1417d8998: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1417d89bc: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v9175;

    // 0x1417d89cf: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1417d89e4: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1417d8a11: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8386;

    // 0x1417d8a18: mov qword ptr [rbp - 0x338], r10
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x7;
    *(uint64_t*)0x7fff001feaf8 = v9296;

    // 0x1417d8a24: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1417d8a36: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1417d8af9: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v8572;

    // 0x1417d8b40: mov qword ptr [rbp - 0x328], rbx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x8;
    *(uint64_t*)0x7fff001feb08 = v9692;

    // 0x1417d8b89: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9e9510c110b3da4f;

    // 0x1417d8b9d: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v9802;

    // 0x1417d8bb8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9823;

    // 0x1417d8bcc: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v9847;

    // 0x1417d8be7: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9885;

    // 0x1417d8c05: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9937;

    // 0x1417d8c1d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9973;

    // 0x1417d8c3f: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10016;

    // 0x1417d8c60: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9843;

    // 0x1417d8c8c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v10097;

    // 0x1417d8cd4: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v10200;

    // 0x1417d8ce9: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10228;

    // 0x1417d8cf3: mov qword ptr [rbp - 0x268], rbx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v9971;

    // 0x1417d8d01: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10261;

    // 0x1417d8d1b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10304;

    // 0x1417d8d32: mov qword ptr [rbp - 0x300], r13
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v10345;

    // 0x1417d8d7b: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10440;

    // 0x1417d8d9a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10476;

    // 0x1417d8da6: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10493;

    // 0x1417d8db0: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0xb8;
    *(uint8_t*)0x7fff001fec76 = 0xd3;
    *(uint8_t*)0x7fff001fec75 = 0xe5;
    *(uint8_t*)0x7fff001fec74 = 0xd3;
    *(uint8_t*)0x7fff001fec73 = 0x76;
    *(uint8_t*)0x7fff001fec72 = 0xc5;
    *(uint8_t*)0x7fff001fec71 = 0x8c;
    *(uint64_t*)0x7fff001fec70 = v10511;

    // 0x1417d8dc2: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x64d4eafd;

    // 0x1417d8dcf: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1417d8de0: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1417d8df3: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1417d8e05: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1417d8e14: mov qword ptr [rbp - 0x2c8], rbx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10656;

    // 0x1417d8e1b: cmp cl, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1417d8e20: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8e30: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v10719;

    // 0x1417d8e59: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1417d8e6c: mov dword ptr [rbp - 0xc8], r8d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1417d8e7d: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d8e88: cmp dl, cl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1417d8e90: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8ea7: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v10917;

    // 0x1417d8f02: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f0c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11048;

    // 0x1417d8f13: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f27: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v11102;

    // 0x1417d8f58: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f61: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f6c: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8f83: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11268;

    // 0x1417d8fdb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11390;

    // 0x1417d8fe2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8fe8: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d8ffb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11453;

    // 0x1417d902d: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9035: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d903d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9054: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11619;

    // 0x1417d90a5: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v11714;

    // 0x1417d90b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11741;

    // 0x1417d90c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11771;

    // 0x1417d90d0: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10377;

    // 0x1417d90e4: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v11822;

    // 0x1417d90f2: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d90fb: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11858;

    // 0x1417d9102: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9113: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v11910;

    // 0x1417d913e: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v11965;

    // 0x1417d9153: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11994;

    // 0x1417d915e: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9170: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d917a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9190: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v12113;

    // 0x1417d91b8: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0xab;
    *(uint64_t*)0x7fff001fede0 = v12142;

    // 0x1417d91db: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v12207;

    // 0x1417d920e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v12271;

    // 0x1417d923f: test cl, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9248: cmp cl, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d926e: test dil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d927f: cmp al, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9288: test al, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d92ce: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12627;

    // 0x1417d92eb: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d92f6: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1417d92fc: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9312: mov dword ptr [rbp - 0x198], r10d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1417d933b: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9340: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d934c: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9363: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1417d93a8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12971;

    // 0x1417d93b3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12991;

    // 0x1417d93c6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13026;

    // 0x1417d93de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13059;

    // 0x1417d93ec: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d93f5: mov dword ptr [rbp - 0x184], esi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1417d93fb: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d940e: mov dword ptr [rbp - 0x180], edi
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1417d942c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13186;

    // 0x1417d9441: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v13215;

    // 0x1417d944f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d945e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9465: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d947c: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1417d94db: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13390;

    // 0x1417d94e6: mov dword ptr [rbp - 0x18c], esi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1417d94ec: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d94f3: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9508: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1417d952c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d953a: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d953f: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d955c: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1417d95a3: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d95ad: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13821;

    // 0x1417d95b4: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d95c8: mov qword ptr [rbp - 0x2f0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v13875;

    // 0x1417d95fb: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9602: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d960d: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9624: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v14041;

    // 0x1417d9689: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14168;

    // 0x1417d9690: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9696: test bl, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d96aa: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v14231;

    // 0x1417d96d7: test dil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d96e9: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d96ee: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9704: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v14382;

    // 0x1417d9753: mov qword ptr [rbp - 0x308], r13
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v12967;

    // 0x1417d975d: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9766: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v14512;

    // 0x1417d976d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9781: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14566;

    // 0x1417d97b0: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d97b8: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d97c0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d97d7: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v14730;

    // 0x1417d9824: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14822;

    // 0x1417d982b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9830: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9850: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14891;

    // 0x1417d987b: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9881: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d988c: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d98a7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15041;

    // 0x1417d991a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v15175;

    // 0x1417d9967: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d996d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d999b: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d99a2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d99b0: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d99f3: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15539;

    // 0x1417d9a13: mov dword ptr [rbp - 0x160], edi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x1417d9a19: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9a1f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9a3d: mov dword ptr [rbp - 0x15c], r8d
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x65;
    *(uint32_t*)0x7fff001fecd4 = 0x65;

    // 0x1417d9a5d: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9a63: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9a71: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9a93: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0xac;
    *(uint32_t*)0x7fff001fecd8 = 0xac;

    // 0x1417d9ade: test dil, dil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9ae8: mov dword ptr [rbp - 0x154], esi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x1417d9aee: cmp dil, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9b0a: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1417d9b2b: test al, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9b33: cmp cl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9b3d: test cl, cl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1417d9b5d: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1417d9b9c: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1417d9ba2: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9ba8: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9bcc: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1417d9be1: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9be7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9bf5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9c1e: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1417d9c64: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v16541;

    // 0x1417d9c6b: cmp dil, sil
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1417d9c71: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9c93: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v16613;

    // 0x1417d9cbb: test r10b, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x1417d9cc6: cmp cl, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1417d9ccf: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9cf7: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v16779;

    // 0x1417d9d49: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v16894;

    // 0x1417d9d50: cmp dil, sil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9d56: test dil, dil
    *(bytes<0>*)<sym> = 0x6;

    // 0x1417d9d78: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16966;

    // 0x1417d9d9c: test r11b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9da7: cmp cl, sil
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9db0: test cl, cl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1417d9dd8: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17130;

    // 0x1417d9e25: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17224;

    // 0x1417d9e2c: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9e32: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9e5b: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v17298;

    // 0x1417d9e76: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9e88: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9e8e: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d9ebb: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17437;

    // 0x1417d9f16: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17553;

    // 0x1417d9f1a: cmp bl, dil
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1417d9f21: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1417d9f43: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17625;

    // 0x1417d9f5f: cmp r11b, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1417d9f65: test sil, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9f73: test cl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1417d9f9a: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17774;

    // 0x1417da016: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x2b;
    *(uint8_t*)0x7fff001fedfe = 0xc6;
    *(uint8_t*)0x7fff001fedfd = 0x63;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0x50;
    *(uint8_t*)0x7fff001fedfa = 0x50;
    *(uint8_t*)0x7fff001fedf9 = 0xc8;
    *(uint64_t*)0x7fff001fedf8 = v17932;

    // 0x1417da025: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17949;

    // 0x1417da0ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18188;

    // 0x1417da132: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xf1;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0xbe;
    *(uint8_t*)0x7fff001fed64 = 0x7d;
    *(uint8_t*)0x7fff001fed63 = 0xfb;
    *(uint8_t*)0x7fff001fed62 = 0x77;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v18268;

    // 0x1417da18e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da194: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18383;

    // 0x1417da1e3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da1e9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18493;

    // 0x1417da1f7: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1417da237: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da23d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18599;

    // 0x1417da24a: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1417da29b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x385f94b8ef24b956;

    // 0x1417da2a1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18723;

    // 0x1417da2ae: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1417da2f1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2bf6d589672764a8;

    // 0x1417da2f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18836;

    // 0x1417da304: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1417da347: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7f21d6530819c04a;

    // 0x1417da34d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18942;

    // 0x1417da35a: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1417da3a6: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da3ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19066;

    // 0x1417da3b7: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19079;

    // 0x1417da3f8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da3fe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19174;

    // 0x1417da40c: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x1;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x1417da44d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417da453: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19278;

    // 0x1417da461: mov dword ptr [rbp - 0x174], r9d
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x1417da4a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcf2a945e0a02f4fa;

    // 0x1417da4ab: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19384;

    // 0x1417da4b6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1417da4f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb6b3c88c893d8f0c;

    // 0x1417da4ff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19490;

    // 0x1417da50d: mov dword ptr [rbp - 0x16c], esi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1417da544: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v19554;

    // 0x1417da560: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x804500bdbc87c4c;

    // 0x1417da56e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19615;

    // 0x1417da576: mov dword ptr [rbp - 0x168], edi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1417da63d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19865;

    // 0x1417da66d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19914;

    // 0x1417da688: mov qword ptr [rbp - 0x2a0], r15
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v19761;

    // 0x1417da6c0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed09e5b3532dcf48;

    // 0x1417da6f4: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v20079;

    // 0x1417da705: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x8f;
    *(uint8_t*)0x7fff001fedb6 = 0x54;
    *(uint8_t*)0x7fff001fedb5 = 0x46;
    *(uint8_t*)0x7fff001fedb4 = 0x34;
    *(uint8_t*)0x7fff001fedb3 = 0x2a;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0xed;
    *(uint64_t*)0x7fff001fedb0 = v20108;

    // 0x1417da786: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x45;
    *(uint8_t*)0x7fff001fee16 = 0xdd;
    *(uint8_t*)0x7fff001fee15 = 0xec;
    *(uint8_t*)0x7fff001fee14 = 0xa9;
    *(uint8_t*)0x7fff001fee13 = 0x88;
    *(uint8_t*)0x7fff001fee12 = 0x9c;
    *(uint8_t*)0x7fff001fee11 = 0xcc;
    *(uint64_t*)0x7fff001fee10 = v20274;
```
