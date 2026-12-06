# Devirtualized pseudocode — chain driver_1403a0755

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a0755` |
| seed | `0x8d8242bac6a28ab8` |
| insns_emulated | `3718` |
| expected_insns | `3177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25872` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 6104 |
| stmts after lifting | 2711 |
| constant-only writes before fold | 1254 |
| constant-only writes after fold  | 1254 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 636 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25874
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2822)
    t2 = (v2847 & v2845)
    t3 = (v2867 & v2792)
    t4 = (v2792 >> 0x26)
    t5 = (v2917 & v2845)
    t6 = -(v3012)
    t7 = (v3068 >> 0x22)
    t8 = (v2987 * v2057)
    t9 = (v3024 & v2845)
   t10 = (v3102 & v2845)
   t11 = (v3026 + v3091)
   t12 = (v3111 & v2845)
   t13 = (v3126 >> 0x23)
   t14 = (v3091 >> 0x23)
   t15 = concat(0x0, (((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, (((~(v3179) & ~(v3183)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3187)
   t18 = zext<?>(v3206)
   t19 = zext<?>(v3215)
   t20 = zext<?>(v3243)
   t21 = (v3244 << 0x23)
   t22 = (v3252 | v3119)
   t23 = (v3268 ^ v3266)
   t24 = (v3270 * v3266)
   t25 = (v3281 >> 0x3c)
   t26 = (v3290 >> 0x20)
   t27 = (v3292 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t28 = (v3308 ^ v3306)
   t29 = (v3310 * v3306)
   t30 = (v3321 >> 0x3c)
   t31 = (v3341 >> 0x20)
   t32 = (v3343 >> (zext<64>(extract<7:0>(v3323)) & 0x3f))
   t33 = (v3299 ^ v3277)
   t34 = (v3357 * v3266)
   t35 = (v3350 ^ v3317)
   t36 = (v3368 * v3306)
   t37 = (v3364 ^ v3375)
   t38 = concat(0x2ecd6d25114744, ((v3394 == 1) ? 0x1 : 0x0))
   t39 = (v3400 ^ v3398)
   t40 = (v3402 * v3398)
   t41 = (v3413 >> 0x3c)
   t42 = (v3422 >> 0x20)
   t43 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t44 = (v3431 ^ v3409)
   t45 = (v3438 * v3398)
   t46 = (v3445 ^ v3375)
   t47 = concat(0x0, ((v3471 == 1) ? 0x1 : 0x0))
   t48 = (v3259 ^ v3475)
   t49 = (v3477 * v3475)
   t50 = (v3488 >> 0x3c)
   t51 = (v3497 >> 0x20)
   t52 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t53 = (v3506 ^ v3484)
   t54 = (v3513 * v3475)
   t55 = (v3520 ^ v3375)
   t56 = zext<?>(v3531)
   t57 = concat(extract<63:8>(v3532), (((v3471 == 1) ? 0x1 : 0x0) & ((v3394 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((v3556 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3560)
   t60 = zext<?>(v3569)
   t61 = zext<?>(v3578)
   t62 = zext<?>(v3588)
   t63 = zext<?>(v3591)
   t64 = concat(0x0, (((v3556 == 1) ? 0x1 : 0x0) & ((v3394 == 1) ? 0x1 : 0x0)))
   t65 = zext<?>(v3607)
   t66 = zext<?>(v3610)
   t67 = (v3592 * v3016)
   t68 = (v3016 + v3622)
   t69 = (v3624 - v3618)
   t70 = (v3016 - v3618)
   t71 = (v3622 >> 0x23)
   t72 = zext<?>(v3660)
   t73 = (v3634 & v3665)
   t74 = (v3626 & v3665)
   t75 = zext<?>(v3689)
   t76 = zext<?>(v3706)
   t77 = zext<?>(v3715)
   t78 = (v3716 << 0x23)
   t79 = (v3724 | v3674)
   t80 = (v3740 ^ v3738)
   t81 = (v3742 * v3738)
   t82 = (v3753 >> 0x3c)
   t83 = (v3762 >> 0x20)
   t84 = (v3764 >> (zext<64>(extract<7:0>(v3755)) & 0x3f))
   t85 = (v3771 ^ v3749)
   t86 = (v3787 ^ v3785)
   t87 = (v3789 * v3785)
   t88 = (v3800 >> 0x3c)
   t89 = (v3809 >> 0x20)
   t90 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t91 = (v3778 * v3738)
   t92 = (v3818 ^ v3796)
   t93 = (v3829 * v3785)
   t94 = (v3825 ^ v3836)
   t95 = (v3851 ^ v3849)
   t96 = (v3853 * v3849)
   t97 = (v3864 >> 0x3c)
   t98 = (v3873 >> 0x20)
   t99 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
  t100 = (v3889 ^ v3840)
  t101 = (v3882 ^ v3860)
  t102 = (v3911 * v3849)
  t103 = (v3918 ^ v3847)
  t104 = (v3940 ^ v3922)
  t105 = concat(0x0, ((v3954 == 0) ? 0x1 : 0x0))
  t106 = (v3949 | v3898)
  t107 = concat(0x0, ((v3981 == 1) ? 0x1 : 0x0))
  t108 = (v3987 ^ v3985)
  t109 = (v3989 * v3985)
  t110 = (v4000 >> 0x3c)
  t111 = (v4009 >> 0x20)
  t112 = (v4011 >> (zext<64>(extract<7:0>(v4002)) & 0x3f))
  t113 = (v4018 ^ v3996)
  t114 = (v4025 * v3985)
  t115 = (v4032 ^ v3847)
  t116 = (v4043 ^ v4036)
  t117 = concat(0x0, ((v4050 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4067)
  t119 = (v2837 * v4068)
  t120 = (v4134 - v4138)
  t121 = (v4138 + v4075)
  t122 = (v4140 - v4075)
  t123 = (v4208 * v4079)
  t124 = (v4283 - v4269)
  t125 = (v4269 + v4188)
  t126 = (v4235 * v4079)
  t127 = (v4275 - v4316)
  t128 = (v4316 + v4188)
  t129 = (v4372 * v4359)
  t130 = (v4391 & v4389)
  t131 = (v4400 & v4389)
  t132 = (v4374 >> 0x25)
  t133 = zext<?>(v4431)
  t134 = (v4432 << 0x25)
  t135 = (v4402 - v4136)
  t136 = (v4566 + v4559)
  t137 = -(v5010)
  t138 = (v5063 + 0x30)
  t139 = (v5065 & v5073)
  t140 = zext<?>(v5092)
  t141 = (v5093 << 0x23)
  t142 = (v5105 | v5075)
  t143 = (v5132 - v5112)
  t144 = (v5134 + v5123)
  t145 = (v5163 - v5112)
  t146 = (v5142 - v5173)
  t147 = (v5185 + v5177)
  t148 = (v5173 + v5112)
  t149 = (v5165 - v5173)
  t150 = (v5187 * v4079)
  t151 = (v5195 + v5462)
  t152 = (v5593 * v4980)
  t153 = (v5610 * v4359)
  t154 = (v5616 & v5618)
  t155 = (v5612 + v5595)
  t156 = (v5627 & v5618)
  t157 = (v5612 >> 0x25)
  t158 = (v5595 >> 0x25)
  t159 = zext<?>(v5658)
  t160 = (v5659 << 0x25)
  t161 = (v5667 | v5629)
  t162 = (v5683 ^ v5681)
  t163 = (v5685 * v5681)
  t164 = (v5696 >> 0x3c)
  t165 = (v5705 >> 0x20)
  t166 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
  t167 = (v5723 ^ v5721)
  t168 = (v5725 * v5721)
  t169 = (v5736 >> 0x3c)
  t170 = (v5745 >> 0x20)
  t171 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
  t172 = (v5714 ^ v5692)
  t173 = (v5761 * v5681)
  t174 = (v5754 ^ v5732)
  t175 = (v5772 * v5721)
  t176 = (v5768 ^ v5779)
  t177 = (v5790 ^ v5783)
  t178 = (v5801 ^ v5799)
  t179 = (v5803 * v5799)
  t180 = (v5814 >> 0x3c)
  t181 = (v5823 >> 0x20)
  t182 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t183 = (v5832 ^ v5810)
  t184 = (v5839 * v5799)
  t185 = (v5846 ^ v5779)
  t186 = (v5868 ^ v5850)
  t187 = (v5870 | v5792)
  t188 = concat(0x0, ((v5889 == 1) ? 0x1 : 0x0))
  t189 = (v5895 ^ v5893)
  t190 = (v5897 * v5893)
  t191 = (v5908 >> 0x3c)
  t192 = (v5917 >> 0x20)
  t193 = (v5919 >> (zext<64>(extract<7:0>(v5910)) & 0x3f))
  t194 = (v5926 ^ v5904)
  t195 = (v5933 * v5893)
  t196 = (v5940 ^ v5779)
  t197 = concat(0x0, ((v5959 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5965)
  t199 = zext<?>(v5984)
  t200 = (v5245 * v5985)
  t201 = (v5992 + v5197)
  t202 = (v5996 - v5462)
  t203 = (v6073 * v5985)
  t204 = (v6046 * v6085)
  t205 = (v6081 - v6087)
  t206 = (v3731 ^ v6266)
  t207 = (v6268 * v6266)
  t208 = (v6279 >> 0x3c)
  t209 = (v6288 >> 0x20)
  t210 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
  t211 = (v6297 ^ v6275)
  t212 = (v6304 * v6266)
  t213 = (v6311 ^ v3847)
  t214 = (v6315 - v6332)
  t215 = (v6399 + v6336)
  t216 = (v6401 * v6085)
  t217 = (v6344 + v6568)
  t218 = (v6773 - v6760)
  t219 = (v6783 + v6775)
  t220 = (v6797 - v6760)
  t221 = (v6817 ^ v6819)
  t222 = (v6821 * v6819)
  t223 = (v6832 >> 0x3c)
  t224 = (v6841 >> 0x20)
  t225 = (v6843 >> (zext<64>(extract<7:0>(v6834)) & 0x3f))
  t226 = (v6850 ^ v6828)
  t227 = (v6864 ^ v6866)
  t228 = (v6868 * v6866)
  t229 = (v6879 >> 0x3c)
  t230 = (v6888 >> 0x20)
  t231 = (v6890 >> (zext<64>(extract<7:0>(v6881)) & 0x3f))
  t232 = (v6857 * v6819)
  t233 = (v6897 ^ v6875)
  t234 = (v6908 * v6866)
  t235 = (v6904 ^ v6915)
  t236 = (v6952 ^ v6945)
  t237 = concat(0x0, ((v6966 == 0) ? 0x1 : 0x0))
  t238 = (v6981 ^ v6983)
  t239 = (v6985 * v6983)
  t240 = (v6996 >> 0x3c)
  t241 = (v7005 >> 0x20)
  t242 = (v7007 >> (zext<64>(extract<7:0>(v6998)) & 0x3f))
  t243 = (v7014 ^ v6992)
  t244 = (v7021 * v6983)
  t245 = (v7028 ^ v6915)
  t246 = (v7039 ^ v7032)
  t247 = concat(0x0, ((v7053 == 0) ? 0x1 : 0x0))
  t248 = (v7048 | v6961)
  t249 = concat(extract<63:8>(v7068), ((v7073 == 1) ? 0x1 : 0x0))
  t250 = (v7077 ^ v7079)
  t251 = (v7081 * v7079)
  t252 = (v7092 >> 0x3c)
  t253 = (v7101 >> 0x20)
  t254 = (v7103 >> (zext<64>(extract<7:0>(v7094)) & 0x3f))
  t255 = (v5150 + v6087)
  t256 = (v7110 ^ v7088)
  t257 = (v7147 * v7079)
  t258 = (v7154 ^ v6915)
  t259 = concat(0x0, ((v7189 == 0) ? 0x1 : 0x0))
  t260 = concat(0x0, ((v7189 == 1) ? 0x1 : 0x0))
  t261 = (v6815 ^ v7219)
  t262 = (v7221 * v7219)
  t263 = (v7232 >> 0x3c)
  t264 = (v7241 >> 0x20)
  t265 = (v7243 >> (zext<64>(extract<7:0>(v7234)) & 0x3f))
  t266 = (v7250 ^ v7228)
  t267 = (v7257 * v7219)
  t268 = (v7264 ^ v6915)
  t269 = (v7275 - v7277)
  t270 = (v7303 + v7295)
  t271 = (v5674 ^ v7313)
  t272 = (v7315 * v7313)
  t273 = (v7326 >> 0x3c)
  t274 = (v7335 >> 0x20)
  t275 = (v7337 >> (zext<64>(extract<7:0>(v7328)) & 0x3f))
  t276 = (v7344 ^ v7322)
  t277 = (v7351 * v7313)
  t278 = (v7358 ^ v5779)
  t279 = (v7362 - v7277)
  t280 = (v7418 + v7410)
  t281 = (v7499 - v7277)
  t282 = (v7563 + v7555)
  t283 = (v7575 + v6568)
  t284 = (v7615 + v7640)
  t285 = -(v7713)
  t286 = (v7675 - v7713)
  t287 = (v7725 * v7743)
  t288 = (v7741 + v7745)
  t289 = (v7733 - v7745)
  t290 = (v7858 | v3891)
  t291 = concat(0x0, ((v7865 == 0) ? 0x1 : 0x0))
  t292 = (v7895 | v7893)
  t293 = (v7902 * v7843)
  t294 = (v7909 - v7911)
  t295 = (v7925 + v7923)
  t296 = zext<?>(v7935)
  t297 = zext<?>(v7938)
  t298 = (v7953 * v7936)
  t299 = (v7955 - v7941)
  t300 = (v7939 - v7941)
  t301 = (v7936 - v7941)
  t302 = (v8140 * v8133)
  t303 = (v8146 + v8142)
  t304 = (v8148 * v2794)
  t305 = (v8292 | v7893)
  t306 = (v8308 * v8299)
  t307 = (v8358 << 0x23)
  t308 = (v8369 + v8360)
  t309 = (v8405 * v8131)
  t310 = -(v8413)
  t311 = (v8479 + v8413)
  t312 = (v8555 + v8547)
  t313 = (v8594 * v8299)
  t314 = (v8625 * v8627)
  t315 = (v8656 | v4100)
  t316 = (v8665 | v8658)
  t317 = (v8674 | v8667)
  t318 = (v8690 * v8683)
  t319 = (v8696 + v8692)
  t320 = (v8721 * v8683)
  t321 = (v8727 + v8723)
  t322 = (v8729 * v2820)
  t323 = (v8758 * v4544)
  t324 = (v8764 * v8766)
  t325 = (v8772 + v8768)
  t326 = (v8792 - v8790)
  t327 = (v8760 + v8802)
  t328 = (v8804 - v8768)
  t329 = (v8818 - v8768)
  t330 = (v8826 - v8768)
  t331 = (v7268 - v9015)
  t332 = (v9053 + v9045)
  t333 = (v9126 * v8766)
  t334 = (v9120 - v9134)
  t335 = (v9146 + v9138)
  t336 = (v9160 + v9168)
  t337 = (v9170 + 0x1db7f)
  t338 = (v9192 + v9184)
  t339 = (v9214 + v9206)
  t340 = (v9228 + v9134)
  t341 = (v9276 + v9268)
  t342 = (v9278 + v7650)
  t343 = (v9462 * v9460)
  t344 = (v9468 >> 0x20)
  t345 = (v9477 >> 0x3c)
  t346 = (v9470 >> (zext<64>(extract<7:0>(v9479)) & 0x3f))
  t347 = (v9486 ^ v9464)
  t348 = (v9495 * v9460)
  t349 = (v9502 ^ v9456)
  t350 = (v9458 << 0x30)
  t351 = (v9513 | v9352)
  t352 = (v9527 * v9506)
  t353 = -(v9529)
  t354 = (v9545 * v9506)
  t355 = (v9551 ^ v9456)
  t356 = (v9553 ^ v9547)
  t357 = (v9567 * v9506)
  t358 = (v9573 - v9569)
  t359 = extract<63:56>(v2048)
  t360 = extract<55:48>(v2048)
  t361 = extract<47:40>(v2048)
  t362 = extract<39:32>(v2048)
  t363 = extract<31:24>(v2048)
  t364 = extract<23:16>(v2048)
  t365 = extract<15:8>(v2048)
  t366 = extract<63:56>(v2050)
  t367 = extract<55:48>(v2050)
  t368 = extract<47:40>(v2050)
  t369 = extract<39:32>(v2050)
  t370 = extract<31:24>(v2050)
  t371 = extract<23:16>(v2050)
  t372 = extract<15:8>(v2050)
  t373 = extract<63:56>(v2054)
  t374 = extract<55:48>(v2054)
  t375 = extract<47:40>(v2054)
  t376 = extract<39:32>(v2054)
  t377 = extract<31:24>(v2054)
  t378 = extract<23:16>(v2054)
  t379 = extract<15:8>(v2054)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2056)
  t388 = extract<55:48>(v2056)
  t389 = extract<47:40>(v2056)
  t390 = extract<39:32>(v2056)
  t391 = extract<31:24>(v2056)
  t392 = extract<23:16>(v2056)
  t393 = extract<15:8>(v2056)
  t394 = extract<63:56>(v2051)
  t395 = extract<55:48>(v2051)
  t396 = extract<47:40>(v2051)
  t397 = extract<39:32>(v2051)
  t398 = extract<31:24>(v2051)
  t399 = extract<23:16>(v2051)
  t400 = extract<15:8>(v2051)
  t401 = extract<63:56>(v2053)
  t402 = extract<55:48>(v2053)
  t403 = extract<47:40>(v2053)
  t404 = extract<39:32>(v2053)
  t405 = extract<31:24>(v2053)
  t406 = extract<23:16>(v2053)
  t407 = extract<15:8>(v2053)
  t408 = extract<63:56>(v2055)
  t409 = extract<55:48>(v2055)
  t410 = extract<47:40>(v2055)
  t411 = extract<39:32>(v2055)
  t412 = extract<31:24>(v2055)
  t413 = extract<23:16>(v2055)
  t414 = extract<15:8>(v2055)
  t415 = extract<63:56>(v2057)
  t416 = extract<55:48>(v2057)
  t417 = extract<47:40>(v2057)
  t418 = extract<39:32>(v2057)
  t419 = extract<31:24>(v2057)
  t420 = extract<23:16>(v2057)
  t421 = extract<15:8>(v2057)
  t422 = extract<63:56>(v2403)
  t423 = extract<55:48>(v2403)
  t424 = extract<47:40>(v2403)
  t425 = extract<39:32>(v2403)
  t426 = extract<31:24>(v2403)
  t427 = extract<23:16>(v2403)
  t428 = extract<15:8>(v2403)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2049)
  t437 = extract<55:48>(v2049)
  t438 = extract<47:40>(v2049)
  t439 = extract<39:32>(v2049)
  t440 = extract<31:24>(v2049)
  t441 = extract<23:16>(v2049)
  t442 = extract<15:8>(v2049)
  t443 = extract<63:56>(v2794)
  t444 = extract<55:48>(v2794)
  t445 = extract<47:40>(v2794)
  t446 = extract<39:32>(v2794)
  t447 = extract<31:24>(v2794)
  t448 = extract<23:16>(v2794)
  t449 = extract<15:8>(v2794)
  t450 = extract<63:56>(v2822)
  t451 = extract<55:48>(v2822)
  t452 = extract<47:40>(v2822)
  t453 = extract<39:32>(v2822)
  t454 = extract<31:24>(v2822)
  t455 = extract<23:16>(v2822)
  t456 = extract<15:8>(v2822)
  t457 = extract<63:56>(v2849)
  t458 = extract<55:48>(v2849)
  t459 = extract<47:40>(v2849)
  t460 = extract<39:32>(v2849)
  t461 = extract<31:24>(v2849)
  t462 = extract<23:16>(v2849)
  t463 = extract<15:8>(v2849)
  t464 = extract<63:56>(v2820)
  t465 = extract<55:48>(v2820)
  t466 = extract<47:40>(v2820)
  t467 = extract<39:32>(v2820)
  t468 = extract<31:24>(v2820)
  t469 = extract<23:16>(v2820)
  t470 = extract<15:8>(v2820)
  t471 = (v2919 - v3095)
  t472 = extract<63:56>(v3104)
  t473 = extract<55:48>(v3104)
  t474 = extract<47:40>(v3104)
  t475 = extract<39:32>(v3104)
  t476 = extract<31:24>(v3104)
  t477 = extract<23:16>(v3104)
  t478 = extract<15:8>(v3104)
  t479 = (v3104 - v3095)
  t480 = extract<31:0>(v3128)
  t481 = (v3187 + extract<31:0>(v3157))
  t482 = (v3206 - extract<31:0>(v3185))
  t483 = extract<63:56>(v3216)
  t484 = extract<55:48>(v3216)
  t485 = extract<47:40>(v3216)
  t486 = extract<39:32>(v3216)
  t487 = extract<31:24>(v3215)
  t488 = extract<23:16>(v3215)
  t489 = extract<15:8>(v3215)
  t490 = (v3119 - v3104)
  t491 = ((extract<31:0>(v3135) + v3215) + zext<?>(v3237))
  t492 = (v3379 - v3386)
  t493 = (v3449 - v3456)
  t494 = extract<31:0>(v3473)
  t495 = (v3524 - v3541)
  t496 = -(v3187)
  t497 = (v3560 - extract<31:0>(v3157))
  t498 = (v3569 + extract<31:0>(v3185))
  t499 = (((v3471 == 1) ? 0x1 : 0x0) & ((v3394 == 1) ? 0x1 : 0x0))
  t500 = zext<?>(v3587)
  t501 = (v3588 & extract<31:0>(v3558))
  t502 = (((v3556 == 1) ? 0x1 : 0x0) & ((v3394 == 1) ? 0x1 : 0x0))
  t503 = zext<?>(v3606)
  t504 = (extract<31:0>(v3473) & v3607)
  t505 = extract<63:56>(v3642)
  t506 = extract<55:48>(v3642)
  t507 = extract<47:40>(v3642)
  t508 = extract<39:32>(v3642)
  t509 = extract<31:24>(v3642)
  t510 = extract<23:16>(v3642)
  t511 = extract<15:8>(v3642)
  t512 = (v3610 * v3578)
  t513 = (v3674 - v2849)
  t514 = ((v3578 + extract<31:0>(v3642)) + zext<?>(v3683))
  t515 = (v3667 - 0x1)
  t516 = ((v3689 + 0xffffffff) + zext<?>(v3700))
  t517 = (v3706 - v3660)
  t518 = extract<63:56>(v3891)
  t519 = extract<55:48>(v3891)
  t520 = extract<47:40>(v3891)
  t521 = extract<39:32>(v3891)
  t522 = extract<31:24>(v3891)
  t523 = extract<23:16>(v3891)
  t524 = extract<15:8>(v3891)
  t525 = extract<63:56>(v3847)
  t526 = extract<55:48>(v3847)
  t527 = extract<47:40>(v3847)
  t528 = extract<39:32>(v3847)
  t529 = extract<31:24>(v3847)
  t530 = extract<23:16>(v3847)
  t531 = extract<15:8>(v3847)
  t532 = extract<63:56>(v4045)
  t533 = extract<55:48>(v4045)
  t534 = extract<47:40>(v4045)
  t535 = extract<39:32>(v4045)
  t536 = extract<31:24>(v4045)
  t537 = extract<23:16>(v4045)
  t538 = extract<15:8>(v4045)
  t539 = (extract<31:0>(v4065) & extract<31:0>(v3983))
  t540 = extract<63:56>(v4079)
  t541 = extract<55:48>(v4079)
  t542 = extract<47:40>(v4079)
  t543 = extract<39:32>(v4079)
  t544 = extract<31:24>(v4067)
  t545 = extract<23:16>(v4067)
  t546 = extract<15:8>(v4067)
  t547 = extract<63:56>(v4359)
  t548 = extract<55:48>(v4359)
  t549 = extract<47:40>(v4359)
  t550 = extract<39:32>(v4359)
  t551 = extract<31:24>(v4359)
  t552 = extract<23:16>(v4359)
  t553 = extract<15:8>(v4359)
  t554 = extract<63:56>(v4374)
  t555 = extract<55:48>(v4374)
  t556 = extract<47:40>(v4374)
  t557 = extract<39:32>(v4374)
  t558 = extract<31:24>(v4374)
  t559 = extract<23:16>(v4374)
  t560 = extract<15:8>(v4374)
  t561 = extract<31:0>(v4416)
  t562 = extract<63:56>(v4453)
  t563 = extract<55:48>(v4453)
  t564 = extract<47:40>(v4453)
  t565 = extract<39:32>(v4453)
  t566 = extract<31:24>(v4453)
  t567 = extract<23:16>(v4453)
  t568 = extract<15:8>(v4453)
  t569 = extract<63:56>(v4492)
  t570 = extract<55:48>(v4492)
  t571 = extract<47:40>(v4492)
  t572 = extract<39:32>(v4492)
  t573 = extract<31:24>(v4492)
  t574 = extract<23:16>(v4492)
  t575 = extract<15:8>(v4492)
  t576 = extract<63:56>(v4505)
  t577 = extract<55:48>(v4505)
  t578 = extract<47:40>(v4505)
  t579 = extract<39:32>(v4505)
  t580 = extract<31:24>(v4505)
  t581 = extract<23:16>(v4505)
  t582 = extract<15:8>(v4505)
  t583 = extract<63:56>(v4518)
  t584 = extract<55:48>(v4518)
  t585 = extract<47:40>(v4518)
  t586 = extract<39:32>(v4518)
  t587 = extract<31:24>(v4518)
  t588 = extract<23:16>(v4518)
  t589 = extract<15:8>(v4518)
  t590 = extract<63:56>(v4544)
  t591 = extract<55:48>(v4544)
  t592 = extract<47:40>(v4544)
  t593 = extract<39:32>(v4544)
  t594 = extract<31:24>(v4544)
  t595 = extract<23:16>(v4544)
  t596 = extract<15:8>(v4544)
  t597 = extract<63:56>(v4982)
  t598 = extract<55:48>(v4982)
  t599 = extract<47:40>(v4982)
  t600 = extract<39:32>(v4982)
  t601 = extract<31:24>(v4982)
  t602 = extract<23:16>(v4982)
  t603 = extract<15:8>(v4982)
  t604 = extract<63:56>(v5010)
  t605 = extract<55:48>(v5010)
  t606 = extract<47:40>(v5010)
  t607 = extract<39:32>(v5010)
  t608 = extract<31:24>(v5010)
  t609 = extract<23:16>(v5010)
  t610 = extract<15:8>(v5010)
  t611 = extract<63:56>(v5025)
  t612 = extract<55:48>(v5025)
  t613 = extract<47:40>(v5025)
  t614 = extract<39:32>(v5025)
  t615 = extract<31:24>(v5025)
  t616 = extract<23:16>(v5025)
  t617 = extract<15:8>(v5025)
  t618 = extract<63:56>(v5044)
  t619 = extract<55:48>(v5044)
  t620 = extract<47:40>(v5044)
  t621 = extract<39:32>(v5044)
  t622 = extract<31:24>(v5044)
  t623 = extract<23:16>(v5044)
  t624 = extract<15:8>(v5044)
  t625 = (v5075 - 0x30)
  t626 = (extract<31:0>(v5090) + zext<?>(v5084))
  t627 = extract<63:56>(v5466)
  t628 = extract<55:48>(v5466)
  t629 = extract<47:40>(v5466)
  t630 = extract<39:32>(v5466)
  t631 = extract<31:24>(v5466)
  t632 = extract<23:16>(v5466)
  t633 = extract<15:8>(v5466)
  t634 = extract<63:56>(v5595)
  t635 = extract<55:48>(v5595)
  t636 = extract<47:40>(v5595)
  t637 = extract<39:32>(v5595)
  t638 = extract<31:24>(v5595)
  t639 = extract<23:16>(v5595)
  t640 = extract<15:8>(v5595)
  t641 = (v5629 - v5620)
  t642 = ((extract<31:0>(v5643) + extract<31:0>(v5636)) + zext<?>(v5652))
  t643 = extract<63:56>(v5779)
  t644 = extract<55:48>(v5779)
  t645 = extract<47:40>(v5779)
  t646 = extract<39:32>(v5779)
  t647 = extract<31:24>(v5779)
  t648 = extract<23:16>(v5779)
  t649 = extract<15:8>(v5779)
  t650 = (v5944 - v5951)
  t651 = (extract<31:0>(v5963) & extract<31:0>(v5891))
  t652 = extract<63:56>(v5966)
  t653 = extract<55:48>(v5966)
  t654 = extract<47:40>(v5966)
  t655 = extract<39:32>(v5966)
  t656 = extract<31:24>(v5965)
  t657 = extract<23:16>(v5965)
  t658 = extract<15:8>(v5965)
  t659 = (v5965 | 0x1)
  t660 = extract<63:56>(v6004)
  t661 = extract<55:48>(v6004)
  t662 = extract<47:40>(v6004)
  t663 = extract<39:32>(v6004)
  t664 = extract<31:24>(v6004)
  t665 = extract<23:16>(v6004)
  t666 = extract<15:8>(v6004)
  t667 = extract<63:56>((v5150 + v6087))
  t668 = extract<55:48>((v5150 + v6087))
  t669 = extract<47:40>((v5150 + v6087))
  t670 = extract<39:32>((v5150 + v6087))
  t671 = extract<31:24>((v5150 + v6087))
  t672 = extract<23:16>((v5150 + v6087))
  t673 = extract<15:8>((v5150 + v6087))
  t674 = extract<63:56>(v6568)
  t675 = extract<55:48>(v6568)
  t676 = extract<47:40>(v6568)
  t677 = extract<39:32>(v6568)
  t678 = extract<31:24>(v6568)
  t679 = extract<23:16>(v6568)
  t680 = extract<15:8>(v6568)
  t681 = extract<63:56>(v6760)
  t682 = extract<55:48>(v6760)
  t683 = extract<47:40>(v6760)
  t684 = extract<39:32>(v6760)
  t685 = extract<31:24>(v6760)
  t686 = extract<23:16>(v6760)
  t687 = extract<15:8>(v6760)
  t688 = (v7167 - v7174)
  t689 = extract<63:56>(v7650)
  t690 = extract<55:48>(v7650)
  t691 = extract<47:40>(v7650)
  t692 = extract<39:32>(v7650)
  t693 = extract<31:24>(v7650)
  t694 = extract<23:16>(v7650)
  t695 = extract<15:8>(v7650)
  t696 = extract<63:56>(v7658)
  t697 = extract<55:48>(v7658)
  t698 = extract<47:40>(v7658)
  t699 = extract<39:32>(v7658)
  t700 = extract<31:24>(v7658)
  t701 = extract<23:16>(v7658)
  t702 = extract<15:8>(v7658)
  t703 = extract<63:56>(v7839)
  t704 = extract<55:48>(v7839)
  t705 = extract<47:40>(v7839)
  t706 = extract<39:32>(v7839)
  t707 = extract<31:24>(v7839)
  t708 = extract<23:16>(v7839)
  t709 = extract<15:8>(v7839)
  t710 = extract<31:0>(v4374)
  t711 = extract<31:0>(v5595)
  t712 = extract<63:56>(v8069)
  t713 = extract<55:48>(v8069)
  t714 = extract<47:40>(v8069)
  t715 = extract<39:32>(v8069)
  t716 = extract<31:24>(v8069)
  t717 = extract<23:16>(v8069)
  t718 = extract<15:8>(v8069)
  t719 = extract<63:56>(v8156)
  t720 = extract<55:48>(v8156)
  t721 = extract<47:40>(v8156)
  t722 = extract<39:32>(v8156)
  t723 = extract<31:24>(v8156)
  t724 = extract<23:16>(v8156)
  t725 = extract<15:8>(v8156)
  t726 = extract<63:56>(v8320)
  t727 = extract<55:48>(v8320)
  t728 = extract<47:40>(v8320)
  t729 = extract<39:32>(v8320)
  t730 = extract<31:24>(v8320)
  t731 = extract<23:16>(v8320)
  t732 = extract<15:8>(v8320)
  t733 = extract<63:56>(v8569)
  t734 = extract<55:48>(v8569)
  t735 = extract<47:40>(v8569)
  t736 = extract<39:32>(v8569)
  t737 = extract<31:24>(v8569)
  t738 = extract<23:16>(v8569)
  t739 = extract<15:8>(v8569)
  t740 = extract<63:56>(v8606)
  t741 = extract<55:48>(v8606)
  t742 = extract<47:40>(v8606)
  t743 = extract<39:32>(v8606)
  t744 = extract<31:24>(v8606)
  t745 = extract<23:16>(v8606)
  t746 = extract<15:8>(v8606)
  t747 = extract<63:56>(v8637)
  t748 = extract<55:48>(v8637)
  t749 = extract<47:40>(v8637)
  t750 = extract<39:32>(v8637)
  t751 = extract<31:24>(v8637)
  t752 = extract<23:16>(v8637)
  t753 = extract<15:8>(v8637)
  t754 = extract<63:56>(v8737)
  t755 = extract<55:48>(v8737)
  t756 = extract<47:40>(v8737)
  t757 = extract<39:32>(v8737)
  t758 = extract<31:24>(v8737)
  t759 = extract<23:16>(v8737)
  t760 = extract<15:8>(v8737)
  t761 = extract<63:56>(v8956)
  t762 = extract<55:48>(v8956)
  t763 = extract<47:40>(v8956)
  t764 = extract<39:32>(v8956)
  t765 = extract<31:24>(v8956)
  t766 = extract<23:16>(v8956)
  t767 = extract<15:8>(v8956)
  t768 = extract<63:56>(v9334)
  t769 = extract<55:48>(v9334)
  t770 = extract<47:40>(v9334)
  t771 = extract<39:32>(v9334)
  t772 = extract<31:24>(v9334)
  t773 = extract<23:16>(v9334)
  t774 = extract<15:8>(v9334)
  t775 = extract<63:56>(v9342)
  t776 = extract<55:48>(v9342)
  t777 = extract<47:40>(v9342)
  t778 = extract<39:32>(v9342)
  t779 = extract<31:24>(v9342)
  t780 = extract<23:16>(v9342)
  t781 = extract<15:8>(v9342)
  t782 = extract<63:56>(v9374)
  t783 = extract<55:48>(v9374)
  t784 = extract<47:40>(v9374)
  t785 = extract<39:32>(v9374)
  t786 = extract<31:24>(v9374)
  t787 = extract<23:16>(v9374)
  t788 = extract<15:8>(v9374)
  t789 = extract<63:56>(v9372)
  t790 = extract<55:48>(v9372)
  t791 = extract<47:40>(v9372)
  t792 = extract<39:32>(v9372)
  t793 = extract<31:24>(v9372)
  t794 = extract<23:16>(v9372)
  t795 = extract<15:8>(v9372)
  t796 = extract<7:0>(v9520)
  t797 = (0x2 * extract<7:0>(v9520))
  t798 = (0x3 * extract<7:0>(v9520))
  t799 = (0x4 * extract<7:0>(v9520))
  t800 = (0x5 * extract<7:0>(v9520))
  t801 = (0x6 * extract<7:0>(v9520))
  t802 = (0x7 * extract<7:0>(v9520))
  t803 = (0x8 * extract<7:0>(v9520))
  t804 = (0x9 * extract<7:0>(v9520))
  t805 = (0xa * extract<7:0>(v9520))
  t806 = (0xb * extract<7:0>(v9520))
  t807 = (0xc * extract<7:0>(v9520))
  t808 = (0xd * extract<7:0>(v9520))
  t809 = (0xe * extract<7:0>(v9520))
  t810 = (0xf * extract<7:0>(v9520))
  t811 = (0x10 * extract<7:0>(v9520))
  t812 = (0x11 * extract<7:0>(v9520))
  t813 = (0x12 * extract<7:0>(v9520))
  t814 = (0x13 * extract<7:0>(v9520))
  t815 = (0x14 * extract<7:0>(v9520))
  t816 = (0x15 * extract<7:0>(v9520))
  t817 = (0x16 * extract<7:0>(v9520))
  t818 = (0x17 * extract<7:0>(v9520))
  t819 = (0x18 * extract<7:0>(v9520))
  t820 = (0x19 * extract<7:0>(v9520))
  t821 = (0x1a * extract<7:0>(v9520))
  t822 = (0x1b * extract<7:0>(v9520))
  t823 = (0x1c * extract<7:0>(v9520))
  t824 = (0x1d * extract<7:0>(v9520))
  t825 = (0x1e * extract<7:0>(v9520))
  t826 = (0x1f * extract<7:0>(v9520))
  t827 = (0x20 * extract<7:0>(v9520))
  t828 = (0x21 * extract<7:0>(v9520))
  t829 = (0x22 * extract<7:0>(v9520))
  t830 = (0x23 * extract<7:0>(v9520))
  t831 = (0x24 * extract<7:0>(v9520))
  t832 = (0x25 * extract<7:0>(v9520))
  t833 = (0x26 * extract<7:0>(v9520))
  t834 = (0x27 * extract<7:0>(v9520))
  t835 = (0x28 * extract<7:0>(v9520))
  t836 = (0x29 * extract<7:0>(v9520))
  t837 = (0x2a * extract<7:0>(v9520))
  t838 = (0x2b * extract<7:0>(v9520))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b32e20: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415d1f7e: mov rbp, rsp
    rbp = v2770;

    // 0x1415d1f88: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1415d1f8d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1415d1f99: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415d1fa5: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1415d1fad: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1415d1fc0: sub r13, rax
    r13 = t1;

    // 0x1415d1fcd: mov rax, rdx
    rax = v2794;

    // 0x1415d1fd0: and rax, rbx
    rax = t2;

    // 0x1415d1fe1: mov rax, rsi
    rax = v2807;

    // 0x1415d1fe7: and rdx, rcx
    rdx = t3;

    // 0x1415d1fea: mov r15, rsi
    r15 = v2807;

    // 0x1415d1ff5: shr rcx, 0x26
    rcx = t4;

    // 0x1415d1ffd: add r15, rcx
    r15 = v2905;

    // 0x1415d2000: mov rcx, rdi
    rcx = v2820;

    // 0x1415d2003: and rcx, rbx
    rcx = t5;

    // 0x1415d2009: mov r10, r15
    r10 = v2909;

    // 0x1415d2014: add r15, rax
    r15 = v2926;

    // 0x1415d201a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1415d2040: mov rsi, r15
    rsi = v2947;

    // 0x1415d2046: add rsi, rsi
    rsi = v2997;

    // 0x1415d2049: lea r11, [r15 + rdi]
    r11 = v2820;

    // 0x1415d204d: mov rax, rsi
    rax = v3004;

    // 0x1415d2050: sub rax, r11
    rax = t6;

    // 0x1415d2053: mov r14, r11
    r14 = v3012;

    // 0x1415d2056: sub r11, rsi
    r11 = v3012;

    // 0x1415d205d: mov r9, r15
    r9 = v2947;

    // 0x1415d206e: mov rsi, rdi
    rsi = v2820;

    // 0x1415d2071: shr rsi, 0x22
    rsi = t7;

    // 0x1415d207c: imul r8, qword ptr [r12 + 0x120]
    r8 = t8;

    // 0x1415d2085: and r14, rbx
    r14 = t9;

    // 0x1415d2088: mov rdx, r11
    rdx = v3026;

    // 0x1415d208b: and rdx, rbx
    rdx = t10;

    // 0x1415d208e: add r11, r8
    r11 = t11;

    // 0x1415d2091: and r11, rbx
    r11 = t12;

    // 0x1415d2094: mov rsi, rdi
    rsi = v2820;

    // 0x1415d2097: shr rsi, 0x23
    rsi = t13;

    // 0x1415d209b: shr r8, 0x23
    r8 = t14;

    // 0x1415d20a4: seta bl
    rbx = t15;

    // 0x1415d20b4: seta r10b
    r10 = t16;

    // 0x1415d20b8: add r9d, esi
    r9 = t17;

    // 0x1415d20bb: mov ecx, r9d
    rcx = t17;

    // 0x1415d20be: sub ecx, r15d
    rcx = t17;

    // 0x1415d20c1: add ecx, ebx
    rcx = t18;

    // 0x1415d20c3: sub ecx, r10d
    rcx = t19;

    // 0x1415d20d0: adc r8d, ecx
    r8 = t20;

    // 0x1415d20d3: shl r8, 0x23
    r8 = t21;

    // 0x1415d20d7: or r8, r11
    r8 = t22;

    // 0x1415d20e4: mov rsi, r8
    rsi = v3259;

    // 0x1415d20e7: xor rsi, r11
    rsi = t23;

    // 0x1415d20ea: imul rsi, r11
    rsi = t24;

    // 0x1415d20ee: mov rcx, rsi
    rcx = v3277;

    // 0x1415d20f1: shr rcx, 0x3c
    rcx = t25;

    // 0x1415d20f5: mov rdi, rsi
    rdi = v3277;

    // 0x1415d20f8: shr rdi, 0x20
    rdi = t26;

    // 0x1415d20fc: shr rdi, cl
    rdi = t27;

    // 0x1415d2109: mov rdx, r8
    rdx = v3259;

    // 0x1415d210c: xor rdx, r14
    rdx = t28;

    // 0x1415d210f: imul rdx, r14
    rdx = t29;

    // 0x1415d2113: mov rcx, rdx
    rcx = v3317;

    // 0x1415d2116: shr rcx, 0x3c
    rcx = t30;

    // 0x1415d2121: mov r12, rdx
    r12 = v3317;

    // 0x1415d2124: shr r12, 0x20
    r12 = t31;

    // 0x1415d2128: shr r12, cl
    r12 = t32;

    // 0x1415d212b: xor rdi, rsi
    rdi = t33;

    // 0x1415d212e: imul rdi, r11
    rdi = t34;

    // 0x1415d2132: xor r12, rdx
    r12 = t35;

    // 0x1415d2135: imul r12, r14
    r12 = t36;

    // 0x1415d2139: xor rdi, r12
    rdi = t37;

    // 0x1415d2149: sete r14b
    r14 = t38;

    // 0x1415d2157: mov rsi, r8
    rsi = v3259;

    // 0x1415d215a: xor rsi, rdx
    rsi = t39;

    // 0x1415d215d: imul rsi, rdx
    rsi = t40;

    // 0x1415d2161: mov rcx, rsi
    rcx = v3409;

    // 0x1415d2164: shr rcx, 0x3c
    rcx = t41;

    // 0x1415d2168: mov rdi, rsi
    rdi = v3409;

    // 0x1415d216b: shr rdi, 0x20
    rdi = t42;

    // 0x1415d216f: shr rdi, cl
    rdi = t43;

    // 0x1415d2172: xor rdi, rsi
    rdi = t44;

    // 0x1415d2175: imul rdi, rdx
    rdi = t45;

    // 0x1415d2179: xor rdi, r12
    rdi = t46;

    // 0x1415d218c: sete r11b
    r11 = t47;

    // 0x1415d219a: xor r8, rdx
    r8 = t48;

    // 0x1415d219d: imul r8, rdx
    r8 = t49;

    // 0x1415d21a1: mov rcx, r8
    rcx = v3484;

    // 0x1415d21a4: shr rcx, 0x3c
    rcx = t50;

    // 0x1415d21a8: mov rsi, r8
    rsi = v3484;

    // 0x1415d21ab: shr rsi, 0x20
    rsi = t51;

    // 0x1415d21af: shr rsi, cl
    rsi = t52;

    // 0x1415d21b2: xor rsi, r8
    rsi = t53;

    // 0x1415d21b5: imul rsi, rdx
    rsi = t54;

    // 0x1415d21b9: xor rsi, r12
    rsi = t55;

    // 0x1415d21bc: mov ecx, r11d
    rcx = t56;

    // 0x1415d21bf: and cl, r14b
    rcx = t57;

    // 0x1415d21d1: sete dil
    rdi = t58;

    // 0x1415d21d5: sub r15d, r9d
    r15 = t59;

    // 0x1415d21d8: sub r15d, ebx
    r15 = t60;

    // 0x1415d21db: add r15d, r10d
    r15 = t61;

    // 0x1415d21de: movzx ecx, cl
    rcx = t62;

    // 0x1415d21e1: and ecx, edi
    rcx = t63;

    // 0x1415d21e3: and dil, r14b
    rdi = t64;

    // 0x1415d21e6: movzx edx, dil
    rdx = t65;

    // 0x1415d21ea: and r11d, edx
    r11 = t66;

    // 0x1415d21ed: imul rcx, rax
    rcx = t67;

    // 0x1415d21f1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2794;

    // 0x1415d21f5: lea rdx, [rax + rsi]
    rdx = t68;

    // 0x1415d21f9: sub rdx, rcx
    rdx = t69;

    // 0x1415d21fc: sub rax, rcx
    rax = t70;

    // 0x1415d21ff: shr rsi, 0x23
    rsi = t71;

    // 0x1415d2207: imul r11d, r15d
    r11 = t72;

    // 0x1415d2215: and rax, rcx
    rax = t73;

    // 0x1415d2218: and rdx, rcx
    rdx = t74;

    // 0x1415d221f: adc r15d, esi
    r15 = t75;

    // 0x1415d2226: adc r15d, -1
    r15 = t76;

    // 0x1415d222a: sub r15d, r11d
    r15 = t77;

    // 0x1415d222d: shl r15, 0x23
    r15 = t78;

    // 0x1415d2231: or r15, rdx
    r15 = t79;

    // 0x1415d223e: mov rdi, r15
    rdi = v3731;

    // 0x1415d2241: xor rdi, rdx
    rdi = t80;

    // 0x1415d2244: imul rdi, rdx
    rdi = t81;

    // 0x1415d2248: mov rcx, rdi
    rcx = v3749;

    // 0x1415d224b: shr rcx, 0x3c
    rcx = t82;

    // 0x1415d224f: mov rax, rdi
    rax = v3749;

    // 0x1415d2252: shr rax, 0x20
    rax = t83;

    // 0x1415d2256: shr rax, cl
    rax = t84;

    // 0x1415d2259: xor rax, rdi
    rax = t85;

    // 0x1415d2266: mov r9, r15
    r9 = v3731;

    // 0x1415d2269: xor r9, rdi
    r9 = t86;

    // 0x1415d226c: imul r9, rdi
    r9 = t87;

    // 0x1415d2270: mov rcx, r9
    rcx = v3796;

    // 0x1415d2273: shr rcx, 0x3c
    rcx = t88;

    // 0x1415d2277: mov rsi, r9
    rsi = v3796;

    // 0x1415d227a: shr rsi, 0x20
    rsi = t89;

    // 0x1415d227e: shr rsi, cl
    rsi = t90;

    // 0x1415d2281: imul rax, rdx
    rax = t91;

    // 0x1415d2285: xor rsi, r9
    rsi = t92;

    // 0x1415d2288: imul rsi, rdi
    rsi = t93;

    // 0x1415d228c: xor rax, rsi
    rax = t94;

    // 0x1415d228f: mov r8, rsi
    r8 = v3836;

    // 0x1415d229c: mov rdi, r15
    rdi = v3731;

    // 0x1415d229f: xor rdi, rdx
    rdi = t95;

    // 0x1415d22a2: imul rdi, rdx
    rdi = t96;

    // 0x1415d22a6: mov rcx, rdi
    rcx = v3860;

    // 0x1415d22a9: shr rcx, 0x3c
    rcx = t97;

    // 0x1415d22ad: mov r9, rdi
    r9 = v3860;

    // 0x1415d22b0: shr r9, 0x20
    r9 = t98;

    // 0x1415d22b4: shr r9, cl
    r9 = t99;

    // 0x1415d22c1: xor rcx, rax
    rcx = t100;

    // 0x1415d22c4: mov rsi, rcx
    rsi = v3891;

    // 0x1415d22ce: xor r9, rdi
    r9 = t101;

    // 0x1415d22d1: imul r9, rdx
    r9 = t102;

    // 0x1415d22d5: xor r9, r8
    r9 = t103;

    // 0x1415d22e8: xor rcx, r9
    rcx = t104;

    // 0x1415d22eb: setne al
    rax = t105;

    // 0x1415d22f7: or rcx, rsi
    rcx = t106;

    // 0x1415d22fa: sete al
    rax = t107;

    // 0x1415d2307: mov rdi, r15
    rdi = v3731;

    // 0x1415d230a: xor rdi, rdx
    rdi = t108;

    // 0x1415d230d: imul rdi, rdx
    rdi = t109;

    // 0x1415d2311: mov rcx, rdi
    rcx = v3996;

    // 0x1415d2314: shr rcx, 0x3c
    rcx = t110;

    // 0x1415d2318: mov r9, rdi
    r9 = v3996;

    // 0x1415d231b: shr r9, 0x20
    r9 = t111;

    // 0x1415d231f: shr r9, cl
    r9 = t112;

    // 0x1415d2322: xor r9, rdi
    r9 = t113;

    // 0x1415d2325: imul r9, rdx
    r9 = t114;

    // 0x1415d2329: xor r9, r8
    r9 = t115;

    // 0x1415d2336: xor rcx, r9
    rcx = t116;

    // 0x1415d2345: sete cl
    rcx = t117;

    // 0x1415d2348: and ecx, eax
    rcx = t118;

    // 0x1415d234a: imul r13, rcx
    r13 = t119;

    // 0x1415d234e: mov rsi, rcx
    rsi = v4068;

    // 0x1415d235d: mov r11, qword ptr [rbp - 0x20]
    r11 = v2963;

    // 0x1415d2389: mov rcx, rax
    rcx = v4132;

    // 0x1415d238c: mov r12, rax
    r12 = v4132;

    // 0x1415d238f: mov rax, qword ptr [rbp - 0x10]
    rax = v2822;

    // 0x1415d2393: sub rcx, rax
    rcx = t120;

    // 0x1415d2396: add rax, r13
    rax = t121;

    // 0x1415d2399: sub rcx, r13
    rcx = t122;

    // 0x1415d23a9: mov r14, qword ptr [rbp - 0x98]
    r14 = v2673;

    // 0x1415d23b0: mov rdi, qword ptr [r14 + 0xc0]
    rdi = v2390;

    // 0x1415d2401: imul r10, rsi
    r10 = t123;

    // 0x1415d2405: mov rbx, r12
    rbx = v4136;

    // 0x1415d240b: mov rdi, rbx
    rdi = v4275;

    // 0x1415d240e: sub rdi, r10
    rdi = t124;

    // 0x1415d2411: add r10, r9
    r10 = t125;

    // 0x1415d241c: imul r11, rsi
    r11 = t126;

    // 0x1415d2420: sub rbx, r11
    rbx = t127;

    // 0x1415d2423: add r11, r9
    r11 = t128;

    // 0x1415d2440: mov r8, r14
    r8 = v4173;

    // 0x1415d2443: mov rdx, qword ptr [r14 + 0x30]
    rdx = v2050;

    // 0x1415d2458: imul r9, rdx
    r9 = t129;

    // 0x1415d246d: mov rdx, r9
    rdx = v4374;

    // 0x1415d2470: and rdx, rsi
    rdx = t130;

    // 0x1415d2473: lea r14, [rdi + r9]
    r14 = v4374;

    // 0x1415d2477: and r14, rsi
    r14 = t131;

    // 0x1415d247e: shr r9, 0x25
    r9 = t132;

    // 0x1415d2485: adc r9d, edi
    r9 = t133;

    // 0x1415d2488: mov rsi, qword ptr [r8]
    rsi = v2710;

    // 0x1415d2492: mov rsi, qword ptr [r8 + 8]
    rsi = v2048;

    // 0x1415d24a5: mov rsi, qword ptr [r8 + 0xa8]
    rsi = v2315;

    // 0x1415d24b0: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x1415d24be: mov rsi, qword ptr [r8 + 0xf8]
    rsi = v2053;

    // 0x1415d24cc: mov rsi, qword ptr [r8 + 0x100]
    rsi = v2055;

    // 0x1415d24e8: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x1415d24f9: shl r9, 0x25
    r9 = t134;

    // 0x1415d24fd: sub r14, r12
    r14 = t135;

    // 0x1415d2500: add r14, r9
    r14 = t136;

    // 0x1415d250d: mov rdx, rcx
    rdx = v4557;

    // 0x1415d2510: mov rsi, rcx
    rsi = v4557;

    // 0x1415d2513: xor rdx, rax
    rdx = v4582;

    // 0x1415d251a: mov rcx, rdx
    rcx = v4595;

    // 0x1415d2521: mov r9, rdx
    r9 = v4595;

    // 0x1415d2535: mov r13, rsi
    r13 = v4586;

    // 0x1415d2538: xor r13, rdi
    r13 = v4624;

    // 0x1415d253f: mov rcx, r13
    rcx = v4635;

    // 0x1415d2546: mov r8, r13
    r8 = v4635;

    // 0x1415d2568: mov rdi, rsi
    rdi = v4586;

    // 0x1415d256b: mov rdx, rsi
    rdx = v4586;

    // 0x1415d2572: xor rdi, r12
    rdi = v4686;

    // 0x1415d2579: mov rcx, rdi
    rcx = v4710;

    // 0x1415d2580: mov rsi, rdi
    rsi = v4710;

    // 0x1415d2594: xor rdx, r13
    rdx = v4739;

    // 0x1415d259b: mov rcx, rdx
    rcx = v4748;

    // 0x1415d25a2: mov rax, rdx
    rax = v4748;

    // 0x1415d25eb: mov rdi, rdx
    rdi = v4872;

    // 0x1415d2622: or rcx, rax
    rcx = v4885;

    // 0x1415d2625: mov rax, qword ptr [rbp - 0x10]
    rax = v4301;

    // 0x1415d264c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4544;

    // 0x1415d2653: lea rcx, [rax + r9]
    rcx = v4980;

    // 0x1415d265e: mov r8, rdi
    r8 = v4965;

    // 0x1415d2661: mov rdx, rdi
    rdx = v4965;

    // 0x1415d2668: imul r8, rcx
    r8 = v4982;

    // 0x1415d2673: sub rax, r8
    rax = t137;

    // 0x1415d267d: add rsi, rax
    rsi = v5025;

    // 0x1415d2687: mov rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x1415d268b: add rax, 0x30
    rax = t138;

    // 0x1415d2699: and rax, rcx
    rax = t139;

    // 0x1415d26a0: mov r8, qword ptr [rbp - 0x30]
    r8 = v3642;

    // 0x1415d26a4: adc r8d, 0
    r8 = t140;

    // 0x1415d26b4: shl r8, 0x23
    r8 = t141;

    // 0x1415d26b8: or r8, rax
    r8 = t142;

    // 0x1415d26c5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2963;

    // 0x1415d26cc: mov rbx, qword ptr [rbp - 8]
    rbx = v4479;

    // 0x1415d26d0: mov rcx, rbx
    rcx = v5130;

    // 0x1415d26d3: sub rcx, r8
    rcx = t143;

    // 0x1415d26d6: add rcx, rax
    rcx = t144;

    // 0x1415d26e4: mov rax, rsi
    rax = v5150;

    // 0x1415d26e7: sub rax, r8
    rax = t145;

    // 0x1415d26ea: imul rdx, rax
    rdx = v5165;

    // 0x1415d26ee: sub rcx, rdx
    rcx = t146;

    // 0x1415d26fb: add r11, rcx
    r11 = t147;

    // 0x1415d26fe: lea r14, [rdx + r8]
    r14 = t148;

    // 0x1415d2702: sub rax, rdx
    rax = t149;

    // 0x1415d2705: mov rdx, rbx
    rdx = v5130;

    // 0x1415d2736: mov rsi, r10
    rsi = v5103;

    // 0x1415d2739: xor rsi, rdx
    rsi = v5253;

    // 0x1415d2740: mov rcx, rsi
    rcx = v5264;

    // 0x1415d2747: mov rdi, rsi
    rdi = v5264;

    // 0x1415d2754: mov rbx, rdi
    rbx = v5293;

    // 0x1415d2761: mov r8, r10
    r8 = v5103;

    // 0x1415d2764: xor r8, rdi
    r8 = v5302;

    // 0x1415d276b: mov rcx, r8
    rcx = v5313;

    // 0x1415d2772: mov rsi, r8
    rsi = v5313;

    // 0x1415d2794: mov rdi, r10
    rdi = v5103;

    // 0x1415d279e: xor rdi, rdx
    rdi = v5364;

    // 0x1415d27a5: mov rcx, rdi
    rcx = v5386;

    // 0x1415d27ac: mov r8, rdi
    r8 = v5386;

    // 0x1415d27e1: imul r11, qword ptr [rbp - 0x18]
    r11 = t150;

    // 0x1415d27e6: add r14, r11
    r14 = t151;

    // 0x1415d27ef: or rsi, rcx
    rsi = v5417;

    // 0x1415d27ff: mov rdi, r10
    rdi = v5103;

    // 0x1415d2802: xor rdi, rsi
    rdi = v5501;

    // 0x1415d2809: mov rcx, rdi
    rcx = v5512;

    // 0x1415d2810: mov r8, rdi
    r8 = v5512;

    // 0x1415d283b: mov r10, rcx
    r10 = v5573;

    // 0x1415d284c: imul r13, r9
    r13 = t152;

    // 0x1415d2861: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t153;

    // 0x1415d2869: mov rdx, rcx
    rdx = v5612;

    // 0x1415d2876: and rdx, rdi
    rdx = t154;

    // 0x1415d2879: lea rsi, [rcx + r13]
    rsi = t155;

    // 0x1415d287d: and rsi, rdi
    rsi = t156;

    // 0x1415d2880: shr rcx, 0x25
    rcx = t157;

    // 0x1415d2884: shr r13, 0x25
    r13 = t158;

    // 0x1415d288b: adc r13d, ecx
    r13 = t159;

    // 0x1415d288e: shl r13, 0x25
    r13 = t160;

    // 0x1415d2892: or r13, rsi
    r13 = t161;

    // 0x1415d289f: mov rbx, r13
    rbx = v5674;

    // 0x1415d28a2: xor rbx, rsi
    rbx = t162;

    // 0x1415d28a5: imul rbx, rsi
    rbx = t163;

    // 0x1415d28a9: mov rcx, rbx
    rcx = v5692;

    // 0x1415d28ac: shr rcx, 0x3c
    rcx = t164;

    // 0x1415d28b0: mov rdx, rbx
    rdx = v5692;

    // 0x1415d28b3: shr rdx, 0x20
    rdx = t165;

    // 0x1415d28b7: shr rdx, cl
    rdx = t166;

    // 0x1415d28c4: mov r8, r13
    r8 = v5674;

    // 0x1415d28c7: xor r8, rdi
    r8 = t167;

    // 0x1415d28ca: imul r8, rdi
    r8 = t168;

    // 0x1415d28ce: mov rcx, r8
    rcx = v5732;

    // 0x1415d28d1: shr rcx, 0x3c
    rcx = t169;

    // 0x1415d28d5: mov r9, r8
    r9 = v5732;

    // 0x1415d28d8: shr r9, 0x20
    r9 = t170;

    // 0x1415d28dc: shr r9, cl
    r9 = t171;

    // 0x1415d28df: xor rdx, rbx
    rdx = t172;

    // 0x1415d28e2: imul rdx, rsi
    rdx = t173;

    // 0x1415d28e6: xor r9, r8
    r9 = t174;

    // 0x1415d28e9: imul r9, rdi
    r9 = t175;

    // 0x1415d28ed: xor rdx, r9
    rdx = t176;

    // 0x1415d28fa: xor rsi, rdx
    rsi = t177;

    // 0x1415d2907: mov rdi, r13
    rdi = v5674;

    // 0x1415d290a: xor rdi, rdx
    rdi = t178;

    // 0x1415d290d: imul rdi, rdx
    rdi = t179;

    // 0x1415d2911: mov rcx, rdi
    rcx = v5810;

    // 0x1415d2914: shr rcx, 0x3c
    rcx = t180;

    // 0x1415d2918: mov r8, rdi
    r8 = v5810;

    // 0x1415d291b: shr r8, 0x20
    r8 = t181;

    // 0x1415d291f: shr r8, cl
    r8 = t182;

    // 0x1415d2922: xor r8, rdi
    r8 = t183;

    // 0x1415d2925: imul r8, rdx
    r8 = t184;

    // 0x1415d2929: xor r8, r9
    r8 = t185;

    // 0x1415d293d: xor rcx, r8
    rcx = t186;

    // 0x1415d2942: or rcx, rsi
    rcx = t187;

    // 0x1415d2945: sete dl
    rdx = t188;

    // 0x1415d2952: mov rdi, r13
    rdi = v5674;

    // 0x1415d2955: xor rdi, rsi
    rdi = t189;

    // 0x1415d2958: imul rdi, rsi
    rdi = t190;

    // 0x1415d295c: mov rcx, rdi
    rcx = v5904;

    // 0x1415d295f: shr rcx, 0x3c
    rcx = t191;

    // 0x1415d2963: mov r8, rdi
    r8 = v5904;

    // 0x1415d2966: shr r8, 0x20
    r8 = t192;

    // 0x1415d296a: shr r8, cl
    r8 = t193;

    // 0x1415d296d: xor r8, rdi
    r8 = t194;

    // 0x1415d2970: imul r8, rsi
    r8 = t195;

    // 0x1415d2974: xor r8, r9
    r8 = t196;

    // 0x1415d2989: sete cl
    rcx = t197;

    // 0x1415d298c: and ecx, edx
    rcx = t198;

    // 0x1415d2992: or ecx, r10d
    rcx = t199;

    // 0x1415d2995: imul r12, rcx
    r12 = t200;

    // 0x1415d2999: add r12, rax
    r12 = t201;

    // 0x1415d299c: sub r12, r11
    r12 = t202;

    // 0x1415d29ad: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2963;

    // 0x1415d29b4: mov rdi, qword ptr [rbp - 8]
    rdi = v5207;

    // 0x1415d29e5: imul r14, rcx
    r14 = t203;

    // 0x1415d29e9: mov r11, qword ptr [rbp - 0x18]
    r11 = v4079;

    // 0x1415d29ed: imul rdx, r11
    rdx = t204;

    // 0x1415d29f5: sub r14, rdx
    r14 = t205;

    // 0x1415d2a36: mov r8, rcx
    r8 = v6162;

    // 0x1415d2a43: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4586;

    // 0x1415d2a47: xor rsi, rax
    rsi = v6172;

    // 0x1415d2a4e: mov rcx, rsi
    rcx = v6183;

    // 0x1415d2a55: mov rdi, rsi
    rdi = v6183;

    // 0x1415d2a5f: mov r12, qword ptr [rbp - 0x38]
    r12 = v4130;

    // 0x1415d2a67: add r8, rdx
    r8 = v6170;

    // 0x1415d2a8a: xor r15, rax
    r15 = t206;

    // 0x1415d2a8d: imul r15, rax
    r15 = t207;

    // 0x1415d2a91: mov rcx, r15
    rcx = v6275;

    // 0x1415d2a94: shr rcx, 0x3c
    rcx = t208;

    // 0x1415d2a98: mov rdx, r15
    rdx = v6275;

    // 0x1415d2a9b: shr rdx, 0x20
    rdx = t209;

    // 0x1415d2a9f: shr rdx, cl
    rdx = t210;

    // 0x1415d2aa2: xor rdx, r15
    rdx = t211;

    // 0x1415d2aa5: imul rdx, rax
    rdx = t212;

    // 0x1415d2aa9: xor rdx, qword ptr [rbp - 0x28]
    rdx = t213;

    // 0x1415d2aba: imul rax, qword ptr [rbp - 0x10]
    rax = v6324;

    // 0x1415d2abf: sub rdx, rax
    rdx = t214;

    // 0x1415d2ac2: mov r10, rax
    r10 = v6332;

    // 0x1415d2ad3: mov r8, qword ptr [rbp - 0x70]
    r8 = v2807;

    // 0x1415d2ad7: mov rdi, r8
    rdi = v6359;

    // 0x1415d2ada: xor rdi, rsi
    rdi = v6357;

    // 0x1415d2ae1: mov rcx, rdi
    rcx = v6370;

    // 0x1415d2ae8: mov rax, rdi
    rax = v6370;

    // 0x1415d2afc: add r9, rdx
    r9 = t215;

    // 0x1415d2b10: mov rsi, r8
    rsi = v6359;

    // 0x1415d2b13: xor rsi, rdx
    rsi = v6420;

    // 0x1415d2b1a: mov rcx, rsi
    rcx = v6431;

    // 0x1415d2b21: mov rdi, rsi
    rdi = v6431;

    // 0x1415d2b4c: mov rdi, r8
    rdi = v6359;

    // 0x1415d2b4f: mov rbx, r8
    rbx = v6359;

    // 0x1415d2b52: xor rdi, rdx
    rdi = v6487;

    // 0x1415d2b59: mov rcx, rdi
    rcx = v6500;

    // 0x1415d2b60: mov r8, rdi
    r8 = v6500;

    // 0x1415d2b81: mov rdx, r12
    rdx = v6212;

    // 0x1415d2b84: mov r12, qword ptr [rbp - 0x48]
    r12 = v6004;

    // 0x1415d2b90: imul r9, r11
    r9 = t216;

    // 0x1415d2bad: mov rdi, rbx
    rdi = v6491;

    // 0x1415d2bb0: xor rdi, rsi
    rdi = v6599;

    // 0x1415d2bb7: mov rcx, rdi
    rcx = v6610;

    // 0x1415d2bbe: mov r8, rdi
    r8 = v6610;

    // 0x1415d2be9: mov r8, rcx
    r8 = v6671;

    // 0x1415d2bfa: mov rsi, rbx
    rsi = v6491;

    // 0x1415d2bfd: xor rsi, rdx
    rsi = v6691;

    // 0x1415d2c04: mov rcx, rsi
    rcx = v6702;

    // 0x1415d2c0b: mov rdi, rsi
    rdi = v6702;

    // 0x1415d2c26: lea rcx, [r10 + r9]
    rcx = t217;

    // 0x1415d2c31: mov rax, rdi
    rax = v6742;

    // 0x1415d2c34: sub rax, rcx
    rax = t218;

    // 0x1415d2c41: add rbx, rax
    rbx = t219;

    // 0x1415d2c52: sub r15, rcx
    r15 = t220;

    // 0x1415d2c55: sub r15, rbx
    r15 = v6799;

    // 0x1415d2c58: mov r10, qword ptr [rbp - 0x88]
    r10 = v5595;

    // 0x1415d2c5f: mov rdx, r10
    rdx = v6815;

    // 0x1415d2c6c: xor rdx, r9
    rdx = t221;

    // 0x1415d2c6f: imul rdx, r9
    rdx = t222;

    // 0x1415d2c73: mov rcx, rdx
    rcx = v6828;

    // 0x1415d2c76: shr rcx, 0x3c
    rcx = t223;

    // 0x1415d2c7a: mov rax, rdx
    rax = v6828;

    // 0x1415d2c7d: shr rax, 0x20
    rax = t224;

    // 0x1415d2c81: shr rax, cl
    rax = t225;

    // 0x1415d2c84: xor rax, rdx
    rax = t226;

    // 0x1415d2c87: mov rdx, r10
    rdx = v6815;

    // 0x1415d2c94: xor rdx, r8
    rdx = t227;

    // 0x1415d2c97: imul rdx, r8
    rdx = t228;

    // 0x1415d2c9b: mov rcx, rdx
    rcx = v6875;

    // 0x1415d2c9e: shr rcx, 0x3c
    rcx = t229;

    // 0x1415d2ca2: mov rsi, rdx
    rsi = v6875;

    // 0x1415d2ca5: shr rsi, 0x20
    rsi = t230;

    // 0x1415d2ca9: shr rsi, cl
    rsi = t231;

    // 0x1415d2cac: imul rax, r9
    rax = t232;

    // 0x1415d2cb0: xor rsi, rdx
    rsi = t233;

    // 0x1415d2cb3: imul rsi, r8
    rsi = t234;

    // 0x1415d2cb7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2963;

    // 0x1415d2cbb: mov r11, qword ptr [rbp - 0x38]
    r11 = v4130;

    // 0x1415d2cca: xor rax, rsi
    rax = t235;

    // 0x1415d2cd9: xor rdx, rax
    rdx = t236;

    // 0x1415d2cdc: setne cl
    rcx = t237;

    // 0x1415d2ce6: mov rax, r10
    rax = v6815;

    // 0x1415d2cf3: xor rax, rdi
    rax = t238;

    // 0x1415d2cf6: imul rax, rdi
    rax = t239;

    // 0x1415d2cfa: mov rcx, rax
    rcx = v6992;

    // 0x1415d2cfd: shr rcx, 0x3c
    rcx = t240;

    // 0x1415d2d01: mov r9, rax
    r9 = v6992;

    // 0x1415d2d04: shr r9, 0x20
    r9 = t241;

    // 0x1415d2d08: shr r9, cl
    r9 = t242;

    // 0x1415d2d0b: xor r9, rax
    r9 = t243;

    // 0x1415d2d0e: imul r9, rdi
    r9 = t244;

    // 0x1415d2d12: xor r9, rsi
    r9 = t245;

    // 0x1415d2d21: xor rax, r9
    rax = t246;

    // 0x1415d2d24: setne cl
    rcx = t247;

    // 0x1415d2d2e: or rax, rdx
    rax = t248;

    // 0x1415d2d31: sete al
    rax = t249;

    // 0x1415d2d34: mov r9, r10
    r9 = v6815;

    // 0x1415d2d41: xor r9, rdi
    r9 = t250;

    // 0x1415d2d44: imul r9, rdi
    r9 = t251;

    // 0x1415d2d48: mov rcx, r9
    rcx = v7088;

    // 0x1415d2d4b: shr rcx, 0x3c
    rcx = t252;

    // 0x1415d2d4f: mov rdx, r9
    rdx = v7088;

    // 0x1415d2d52: shr rdx, 0x20
    rdx = t253;

    // 0x1415d2d56: shr rdx, cl
    rdx = t254;

    // 0x1415d2d59: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5466;

    // 0x1415d2d65: mov rcx, qword ptr [rbp - 0x58]
    rcx = t255;

    // 0x1415d2d69: mov r8, qword ptr [rbp - 8]
    r8 = v6218;

    // 0x1415d2d71: xor rdx, r9
    rdx = t256;

    // 0x1415d2d74: imul rdx, rdi
    rdx = t257;

    // 0x1415d2d7d: xor rdx, rsi
    rdx = t258;

    // 0x1415d2d8f: setne dil
    rdi = t259;

    // 0x1415d2d9c: sete dl
    rdx = t260;

    // 0x1415d2da4: mov rdi, rdx
    rdi = v7210;

    // 0x1415d2db1: xor r10, rdx
    r10 = t261;

    // 0x1415d2db4: imul r10, rdx
    r10 = t262;

    // 0x1415d2db8: mov rcx, r10
    rcx = v7228;

    // 0x1415d2dbb: shr rcx, 0x3c
    rcx = t263;

    // 0x1415d2dbf: mov r12, r10
    r12 = v7228;

    // 0x1415d2dc2: shr r12, 0x20
    r12 = t264;

    // 0x1415d2dc6: shr r12, cl
    r12 = t265;

    // 0x1415d2dc9: xor r12, r10
    r12 = t266;

    // 0x1415d2dcc: imul r12, rdx
    r12 = t267;

    // 0x1415d2dd0: xor r12, rsi
    r12 = t268;

    // 0x1415d2dd3: mov rcx, r12
    rcx = v7268;

    // 0x1415d2dd6: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6760;

    // 0x1415d2ddd: sub rcx, r9
    rcx = t269;

    // 0x1415d2de0: sub rcx, rbx
    rcx = v7279;

    // 0x1415d2de3: sub rcx, r15
    rcx = v7287;

    // 0x1415d2df0: add rax, rcx
    rax = t270;

    // 0x1415d2dfd: xor r13, rdx
    r13 = t271;

    // 0x1415d2e00: imul r13, rdx
    r13 = t272;

    // 0x1415d2e04: mov rcx, r13
    rcx = v7322;

    // 0x1415d2e07: shr rcx, 0x3c
    rcx = t273;

    // 0x1415d2e0b: mov rsi, r13
    rsi = v7322;

    // 0x1415d2e0e: shr rsi, 0x20
    rsi = t274;

    // 0x1415d2e12: shr rsi, cl
    rsi = t275;

    // 0x1415d2e15: xor rsi, r13
    rsi = t276;

    // 0x1415d2e18: imul rsi, rdx
    rsi = t277;

    // 0x1415d2e1c: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t278;

    // 0x1415d2e27: mov r13, rdi
    r13 = v7217;

    // 0x1415d2e2e: sub rsi, r9
    rsi = t279;

    // 0x1415d2e31: sub rsi, rbx
    rsi = v7386;

    // 0x1415d2e34: sub rsi, r15
    rsi = v7394;

    // 0x1415d2e37: sub rsi, rax
    rsi = v7402;

    // 0x1415d2e44: add r10, rsi
    r10 = t280;

    // 0x1415d2e51: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5103;

    // 0x1415d2e58: xor rdi, rdx
    rdi = v7428;

    // 0x1415d2e5f: mov rcx, rdi
    rcx = v7439;

    // 0x1415d2e66: mov rsi, rdi
    rsi = v7439;

    // 0x1415d2e69: mov r14, rdi
    r14 = v7439;

    // 0x1415d2e70: shr rsi, cl
    rsi = v7456;

    // 0x1415d2e73: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5966;

    // 0x1415d2e7a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5573;

    // 0x1415d2e8f: sub rsi, r9
    rsi = t281;

    // 0x1415d2e96: mov r8, rcx
    r8 = v7472;

    // 0x1415d2e9d: sub rsi, rbx
    rsi = v7506;

    // 0x1415d2ea0: sub rsi, r15
    rsi = v7531;

    // 0x1415d2ea3: sub rsi, rax
    rsi = v7539;

    // 0x1415d2ea6: sub rsi, r10
    rsi = v7547;

    // 0x1415d2eb3: add rcx, rsi
    rcx = t282;

    // 0x1415d2eb6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6332;

    // 0x1415d2ec1: add rdx, qword ptr [rbp - 0xd8]
    rdx = t283;

    // 0x1415d2ec8: add rdx, rbx
    rdx = v7583;

    // 0x1415d2ecb: add rdx, r15
    rdx = v7591;

    // 0x1415d2ece: add rdx, rax
    rdx = v7599;

    // 0x1415d2ed1: add rdx, r10
    rdx = v7607;

    // 0x1415d2ed8: mov r10, rdi
    r10 = v7481;

    // 0x1415d2ee9: add rdx, rax
    rdx = t284;

    // 0x1415d2eec: add rdx, rcx
    rdx = v7642;

    // 0x1415d2eef: mov r11, rdx
    r11 = v7650;

    // 0x1415d2ef6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4453;

    // 0x1415d2efa: mov r15, qword ptr [rbp - 0x40]
    r15 = v7119;

    // 0x1415d2efe: sub rsi, r15
    rsi = v7671;

    // 0x1415d2f01: mov rax, qword ptr [rbp - 0x20]
    rax = v2963;

    // 0x1415d2f0d: mov rax, qword ptr [rbp - 0x90]
    rax = v4950;

    // 0x1415d2f17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4965;

    // 0x1415d2f1b: imul rcx, rsi
    rcx = v7675;

    // 0x1415d2f1f: sub rax, r15
    rax = v7704;

    // 0x1415d2f22: sub rax, rcx
    rax = t285;

    // 0x1415d2f25: sub rsi, rcx
    rsi = t286;

    // 0x1415d2f28: lea rdi, [rcx + r15]
    rdi = v7713;

    // 0x1415d2f2c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4079;

    // 0x1415d2f30: imul rax, r14
    rax = t287;

    // 0x1415d2f34: add rdi, rax
    rdi = t288;

    // 0x1415d2f37: sub rsi, rax
    rsi = t289;

    // 0x1415d2f3a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6671;

    // 0x1415d2f3e: mov r9, rbx
    r9 = v7765;

    // 0x1415d2f41: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6923;

    // 0x1415d2f45: or r9, rdx
    r9 = v7769;

    // 0x1415d2f48: mov rax, r8
    rax = v7518;

    // 0x1415d2f4b: or rax, r10
    rax = v7627;

    // 0x1415d2f52: mov r10, rax
    r10 = v7780;

    // 0x1415d2f55: or r10, r13
    r10 = v7373;

    // 0x1415d2f5c: or r10, r9
    r10 = v7771;

    // 0x1415d2f5f: mov rax, rsi
    rax = v7757;

    // 0x1415d2f66: add rax, rdi
    rax = v7749;

    // 0x1415d2f69: mov rsi, rax
    rsi = v7831;

    // 0x1415d2f6c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4359;

    // 0x1415d2f73: sub rcx, r15
    rcx = v7841;

    // 0x1415d2f79: mov rax, qword ptr [rbp - 0x138]
    rax = v4045;

    // 0x1415d2f80: or rax, qword ptr [rbp - 0x148]
    rax = t290;

    // 0x1415d2f87: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x1415d2f95: mov rsi, rax
    rsi = v7867;

    // 0x1415d2f98: setne r8b
    r8 = t291;

    // 0x1415d2f9c: or rbx, qword ptr [rbp - 0xb0]
    rbx = v3956;

    // 0x1415d2fa3: or rbx, r8
    rbx = t292;

    // 0x1415d2fa6: mov rax, rcx
    rax = v7843;

    // 0x1415d2fa9: imul rbx, rcx
    rbx = t293;

    // 0x1415d2fad: sub rax, rbx
    rax = t294;

    // 0x1415d2fb0: mov rdi, rax
    rdi = v7915;

    // 0x1415d2fbd: add rax, rdi
    rax = t295;

    // 0x1415d2fc0: mov r13d, dword ptr [rbp - 0x130]
    r13 = t296;

    // 0x1415d2fc7: mov edi, dword ptr [rbp - 0x88]
    rdi = t297;

    // 0x1415d2fcd: add rbx, r15
    rbx = v7911;

    // 0x1415d2fde: imul r11, r13
    r11 = t298;

    // 0x1415d2fe2: sub r11, rbx
    r11 = t299;

    // 0x1415d2fe5: sub r11, rax
    r11 = v7959;

    // 0x1415d2fe8: mov rdx, qword ptr [rbp - 8]
    rdx = v7217;

    // 0x1415d2ff0: sub rdi, rbx
    rdi = t300;

    // 0x1415d2ff3: sub rdi, rax
    rdi = v7981;

    // 0x1415d2ff6: sub rdi, r11
    rdi = v7989;

    // 0x1415d2ffe: sub r13, rbx
    r13 = t301;

    // 0x1415d3001: add rbx, rax
    rbx = v7941;

    // 0x1415d3004: sub r13, rax
    r13 = v8009;

    // 0x1415d3007: add rbx, r11
    rbx = v8017;

    // 0x1415d300a: sub r13, r11
    r13 = v8025;

    // 0x1415d300d: add rbx, rdi
    rbx = v8033;

    // 0x1415d3010: sub r13, rdi
    r13 = v8041;

    // 0x1415d3018: add r13, rbx
    r13 = v8049;

    // 0x1415d301f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4892;

    // 0x1415d3026: or rcx, qword ptr [rbp - 0x128]
    rcx = v4859;

    // 0x1415d302d: mov r15, qword ptr [rbp - 0x60]
    r15 = v7780;

    // 0x1415d3031: mov rax, r15
    rax = v8097;

    // 0x1415d3034: or rax, r9
    rax = v7771;

    // 0x1415d3037: or rax, qword ptr [rbp - 0x118]
    rax = v4921;

    // 0x1415d303e: or rax, rcx
    rax = v8090;

    // 0x1415d3041: mov rdi, rdx
    rdi = v7975;

    // 0x1415d3044: or rdi, r14
    rdi = v7743;

    // 0x1415d3047: mov rdx, r14
    rdx = v7743;

    // 0x1415d304a: or rdi, rax
    rdi = v8124;

    // 0x1415d3057: imul rax, rdi
    rax = t302;

    // 0x1415d3065: add rdi, rax
    rdi = t303;

    // 0x1415d3068: imul rdi, qword ptr [rbp - 0x80]
    rdi = t304;

    // 0x1415d3074: mov rax, qword ptr [rbp - 0x90]
    rax = v4950;

    // 0x1415d307b: mov rbx, rax
    rbx = v8171;

    // 0x1415d307e: mov r13, qword ptr [rbp - 0x140]
    r13 = v4466;

    // 0x1415d3085: or rbx, r13
    rbx = v8175;

    // 0x1415d3088: lea rdi, [rax + r13]
    rdi = v8175;

    // 0x1415d308c: mov r11, rdi
    r11 = v8184;

    // 0x1415d3092: mov rcx, rax
    rcx = v8171;

    // 0x1415d30c4: or rax, rdi
    rax = v8253;

    // 0x1415d30c7: mov rcx, rax
    rcx = v8283;

    // 0x1415d30ca: or r10, qword ptr [rbp - 0xb0]
    r10 = v3956;

    // 0x1415d30d1: or r10, r8
    r10 = t305;

    // 0x1415d30d4: mov rax, qword ptr [rbp - 0x150]
    rax = v4492;

    // 0x1415d30db: sub rax, rcx
    rax = v8306;

    // 0x1415d30de: imul rax, r10
    rax = t306;

    // 0x1415d30e2: add rax, rcx
    rax = v8316;

    // 0x1415d3107: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3216;

    // 0x1415d310e: shl rax, 0x23
    rax = t307;

    // 0x1415d3112: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3104;

    // 0x1415d3119: add r11, r8
    r11 = v8367;

    // 0x1415d311c: add r11, rax
    r11 = t308;

    // 0x1415d3129: mov r14, qword ptr [rbp - 0x78]
    r14 = v4586;

    // 0x1415d3131: add r13, r8
    r13 = v8350;

    // 0x1415d3139: sub r11, r13
    r11 = v8377;

    // 0x1415d313c: imul r11, rdx
    r11 = t309;

    // 0x1415d3140: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2807;

    // 0x1415d3148: sub rax, r13
    rax = v8419;

    // 0x1415d314b: sub rax, r11
    rax = t310;

    // 0x1415d3160: add rdx, r8
    rdx = v8350;

    // 0x1415d3163: add r8, qword ptr [rbp - 0x178]
    r8 = v4342;

    // 0x1415d316a: sub rdx, r13
    rdx = v8447;

    // 0x1415d316d: sub r8, r13
    r8 = v8455;

    // 0x1415d3170: add r13, rbx
    r13 = v8341;

    // 0x1415d3173: sub rdx, r11
    rdx = t310;

    // 0x1415d3176: sub r8, r11
    r8 = t310;

    // 0x1415d3179: add r13, r11
    r13 = t311;

    // 0x1415d317c: sub rdx, rax
    rdx = v8487;

    // 0x1415d317f: sub r8, rax
    r8 = v8495;

    // 0x1415d3182: add r13, rax
    r13 = v8503;

    // 0x1415d318a: sub r8, rdx
    r8 = v8519;

    // 0x1415d318d: add r13, rdx
    r13 = v8527;

    // 0x1415d319a: add rax, r13
    rax = t312;

    // 0x1415d31a1: add rax, r8
    rax = v8557;

    // 0x1415d31a4: mov r11, rsi
    r11 = v7891;

    // 0x1415d31ae: mov rax, qword ptr [rbp - 0x180]
    rax = v4505;

    // 0x1415d31b5: mov r9, qword ptr [rbp - 0x40]
    r9 = v7119;

    // 0x1415d31b9: sub rax, r9
    rax = v8590;

    // 0x1415d31bc: imul rax, r10
    rax = t313;

    // 0x1415d31c0: add rax, r9
    rax = v8602;

    // 0x1415d31d4: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4518;

    // 0x1415d31db: imul rax, rcx
    rax = t314;

    // 0x1415d31e4: add rax, rcx
    rax = v8627;

    // 0x1415d31ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7055;

    // 0x1415d31f5: or rcx, qword ptr [rbp - 0x198]
    rcx = t315;

    // 0x1415d31fc: mov rax, qword ptr [rbp - 0xf0]
    rax = v6968;

    // 0x1415d3203: or rax, rcx
    rax = t316;

    // 0x1415d3206: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7191;

    // 0x1415d320a: or rcx, rax
    rcx = t317;

    // 0x1415d320d: or rcx, r15
    rcx = v8676;

    // 0x1415d321a: imul rax, rcx
    rax = t318;

    // 0x1415d3228: add rdx, rax
    rdx = t319;

    // 0x1415d3244: imul rax, rcx
    rax = t320;

    // 0x1415d3252: add rdx, rax
    rdx = t321;

    // 0x1415d3255: imul rdx, qword ptr [rbp - 0x1b0]
    rdx = t322;

    // 0x1415d327c: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t323;

    // 0x1415d3284: mov r8, qword ptr [rbp - 0x158]
    r8 = v5044;

    // 0x1415d328b: mov r14, qword ptr [rbp - 0x18]
    r14 = v4079;

    // 0x1415d328f: imul r8, r14
    r8 = t324;

    // 0x1415d3293: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5010;

    // 0x1415d329a: add rcx, r8
    rcx = t325;

    // 0x1415d329d: add rax, rcx
    rax = v8774;

    // 0x1415d32a0: mov rsi, rcx
    rsi = v8774;

    // 0x1415d32a3: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4982;

    // 0x1415d32aa: sub rcx, rsi
    rcx = t326;

    // 0x1415d32ad: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5025;

    // 0x1415d32b4: add rdx, rdi
    rdx = t327;

    // 0x1415d32c5: add rsi, rdi
    rsi = v8802;

    // 0x1415d32c8: add rdi, r9
    rdi = v8802;

    // 0x1415d32cb: sub rdx, r8
    rdx = t328;

    // 0x1415d32ce: sub rsi, r8
    rsi = t329;

    // 0x1415d32d1: sub rdi, r8
    rdi = t330;

    // 0x1415d32d4: mov r8, qword ptr [rbp - 0x50]
    r8 = v6671;

    // 0x1415d32dc: add rax, rdx
    rax = v8782;

    // 0x1415d32df: sub rcx, rdx
    rcx = v8794;

    // 0x1415d32e2: sub rsi, rdx
    rsi = v8842;

    // 0x1415d32e5: sub rdi, rdx
    rdi = v8850;

    // 0x1415d32e8: mov r10, qword ptr [rbp - 0x48]
    r10 = v6923;

    // 0x1415d32f0: add rax, rcx
    rax = v8864;

    // 0x1415d32f3: sub rsi, rcx
    rsi = v8880;

    // 0x1415d32f6: mov rdx, rcx
    rdx = v8898;

    // 0x1415d32f9: mov rcx, rdi
    rcx = v8888;

    // 0x1415d32fc: sub rcx, rdx
    rcx = v8920;

    // 0x1415d32ff: mov r9, qword ptr [rbp - 8]
    r9 = v7217;

    // 0x1415d3307: add rax, rsi
    rax = v8902;

    // 0x1415d330a: sub rcx, rsi
    rcx = v8922;

    // 0x1415d3311: add rcx, rax
    rcx = v8936;

    // 0x1415d332c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4965;

    // 0x1415d3330: imul rax, rcx
    rax = v8977;

    // 0x1415d3334: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6742;

    // 0x1415d334f: add rdx, rax
    rdx = v8987;

    // 0x1415d3363: sub r12, rdx
    r12 = t331;

    // 0x1415d3366: sub r12, rax
    r12 = v9037;

    // 0x1415d3373: add rsi, r12
    rsi = t332;

    // 0x1415d337d: add rdx, rax
    rdx = v9063;

    // 0x1415d3391: add rax, rsi
    rax = v9081;

    // 0x1415d33a5: imul rax, rcx
    rax = v9112;

    // 0x1415d33b3: imul rsi, rcx
    rsi = v9118;

    // 0x1415d33c4: imul rdx, r14
    rdx = t333;

    // 0x1415d33c8: sub rsi, rdx
    rsi = t334;

    // 0x1415d33d5: add rdi, rsi
    rdi = t335;

    // 0x1415d33dc: sub rsi, rdi
    rsi = v9138;

    // 0x1415d33e9: lea r8, [rsi + rcx]
    r8 = t336;

    // 0x1415d33ed: add r8, 0x1db7f
    r8 = t337;

    // 0x1415d33f8: sub rsi, r8
    rsi = v9160;

    // 0x1415d3405: add r10, rsi
    r10 = t338;

    // 0x1415d340c: sub rsi, r10
    rsi = v9184;

    // 0x1415d3419: add r9, rsi
    r9 = t339;

    // 0x1415d3427: add rax, rdx
    rax = t340;

    // 0x1415d342a: add rax, rdi
    rax = v9236;

    // 0x1415d342d: add rax, r8
    rax = v9244;

    // 0x1415d3430: add rax, r10
    rax = v9252;

    // 0x1415d3433: add rax, r9
    rax = v9260;

    // 0x1415d3440: add rcx, rax
    rcx = t341;

    // 0x1415d3443: add rcx, qword ptr [rbp - 0x28]
    rcx = t342;

    // 0x1415d3447: mov r12, r11
    r12 = v8577;

    // 0x1415d3451: pop rbp
    rbp = v2057;

    // 0x140466b3d: mov rsp, r12
    rsp = v9294;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7839;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8069;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8156;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8320;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8569;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8606;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8637;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8706;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8737;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8956;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9328;

    // 0x14014ff7b: mov rax, rcx
    rax = v9322;

    // 0x14014ff88: mov r10, rsi
    r10 = v9456;

    // 0x14014ff8b: imul r10, r8
    r10 = t343;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9464;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t344;

    // 0x14014ff96: mov rcx, r10
    rcx = v9464;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t345;

    // 0x14014ff9d: shr rbx, cl
    rbx = t346;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9378;

    // 0x14014ffa3: xor rbx, r10
    rbx = t347;

    // 0x14014ffa6: imul rbx, r8
    rbx = t348;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t349;

    // 0x14014ffad: shl rax, 0x30
    rax = t350;

    // 0x14014ffb1: or rax, r9
    rax = t351;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t352;

    // 0x14014ffc9: neg rcx
    rcx = t353;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t354;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t355;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t356;

    // 0x14014fff8: imul rdx, rbx
    rdx = t357;

    // 0x140150003: sub r9, rdx
    r9 = t358;

    // 0x140150006: mov rdx, rax
    rdx = v9520;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t359;
    *(uint8_t*)0x7fff001fee4e = t360;
    *(uint8_t*)0x7fff001fee4d = t361;
    *(uint8_t*)0x7fff001fee4c = t362;
    *(uint8_t*)0x7fff001fee4b = t363;
    *(uint8_t*)0x7fff001fee4a = t364;
    *(uint8_t*)0x7fff001fee49 = t365;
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
    *(uint8_t*)0x7fff001fee77 = t366;
    *(uint8_t*)0x7fff001fee76 = t367;
    *(uint8_t*)0x7fff001fee75 = t368;
    *(uint8_t*)0x7fff001fee74 = t369;
    *(uint8_t*)0x7fff001fee73 = t370;
    *(uint8_t*)0x7fff001fee72 = t371;
    *(uint8_t*)0x7fff001fee71 = t372;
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
    *(uint8_t*)0x7fff001fee97 = t373;
    *(uint8_t*)0x7fff001fee96 = t374;
    *(uint8_t*)0x7fff001fee95 = t375;
    *(uint8_t*)0x7fff001fee94 = t376;
    *(uint8_t*)0x7fff001fee93 = t377;
    *(uint8_t*)0x7fff001fee92 = t378;
    *(uint8_t*)0x7fff001fee91 = t379;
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
    *(uint8_t*)0x7fff001feecf = t380;
    *(uint8_t*)0x7fff001feece = t381;
    *(uint8_t*)0x7fff001feecd = t382;
    *(uint8_t*)0x7fff001feecc = t383;
    *(uint8_t*)0x7fff001feecb = t384;
    *(uint8_t*)0x7fff001feeca = t385;
    *(uint8_t*)0x7fff001feec9 = t386;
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
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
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
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t401;
    *(uint8_t*)0x7fff001fef3e = t402;
    *(uint8_t*)0x7fff001fef3d = t403;
    *(uint8_t*)0x7fff001fef3c = t404;
    *(uint8_t*)0x7fff001fef3b = t405;
    *(uint8_t*)0x7fff001fef3a = t406;
    *(uint8_t*)0x7fff001fef39 = t407;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t408;
    *(uint8_t*)0x7fff001fef46 = t409;
    *(uint8_t*)0x7fff001fef45 = t410;
    *(uint8_t*)0x7fff001fef44 = t411;
    *(uint8_t*)0x7fff001fef43 = t412;
    *(uint8_t*)0x7fff001fef42 = t413;
    *(uint8_t*)0x7fff001fef41 = t414;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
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
    *(uint8_t*)0x7fff001fef97 = t422;
    *(uint8_t*)0x7fff001fef96 = t423;
    *(uint8_t*)0x7fff001fef95 = t424;
    *(uint8_t*)0x7fff001fef94 = t425;
    *(uint8_t*)0x7fff001fef93 = t426;
    *(uint8_t*)0x7fff001fef92 = t427;
    *(uint8_t*)0x7fff001fef91 = t428;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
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
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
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

    // 0x1403a076c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b32e31: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b32e42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415d1f7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t415;
    *(uint8_t*)0x7fff001fee36 = t416;
    *(uint8_t*)0x7fff001fee35 = t417;
    *(uint8_t*)0x7fff001fee34 = t418;
    *(uint8_t*)0x7fff001fee33 = t419;
    *(uint8_t*)0x7fff001fee32 = t420;
    *(uint8_t*)0x7fff001fee31 = t421;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415d1f95: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x1415d1fa1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1415d1fb5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v2822;

    // 0x1415d1fd3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v2849;

    // 0x1415d2022: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x46;
    *(uint8_t*)0x7fff001fee16 = 0x7f;
    *(uint8_t*)0x7fff001fee15 = 0x5e;
    *(uint8_t*)0x7fff001fee14 = 0xa7;
    *(uint8_t*)0x7fff001fee13 = 0xfd;
    *(uint8_t*)0x7fff001fee12 = 0x32;
    *(uint8_t*)0x7fff001fee11 = 0xde;
    *(uint64_t*)0x7fff001fee10 = v2963;

    // 0x1415d2067: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t464;
    *(uint8_t*)0x7fff001fec86 = t465;
    *(uint8_t*)0x7fff001fec85 = t466;
    *(uint8_t*)0x7fff001fec84 = t467;
    *(uint8_t*)0x7fff001fec83 = t468;
    *(uint8_t*)0x7fff001fec82 = t469;
    *(uint8_t*)0x7fff001fec81 = t470;
    *(uint64_t*)0x7fff001fec80 = v2820;

    // 0x1415d20a1: cmp rcx, r14
    *(bytes<0>*)<sym> = t471;

    // 0x1415d20aa: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t472;
    *(uint8_t*)0x7fff001fec8e = t473;
    *(uint8_t*)0x7fff001fec8d = t474;
    *(uint8_t*)0x7fff001fec8c = t475;
    *(uint8_t*)0x7fff001fec8b = t476;
    *(uint8_t*)0x7fff001fec8a = t477;
    *(uint8_t*)0x7fff001fec89 = t478;
    *(uint64_t*)0x7fff001fec88 = v3104;

    // 0x1415d20b1: cmp rdx, r14
    *(bytes<0>*)<sym> = t479;

    // 0x1415d20b8: add r9d, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1415d20c1: add ecx, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1415d20c3: sub ecx, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x1415d20c6: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t483;
    *(uint8_t*)0x7fff001fec96 = t484;
    *(uint8_t*)0x7fff001fec95 = t485;
    *(uint8_t*)0x7fff001fec94 = t486;
    *(uint8_t*)0x7fff001fec93 = t487;
    *(uint8_t*)0x7fff001fec92 = t488;
    *(uint8_t*)0x7fff001fec91 = t489;
    *(uint64_t*)0x7fff001fec90 = v3216;

    // 0x1415d20cd: cmp r11, rdx
    *(bytes<0>*)<sym> = t490;

    // 0x1415d20d0: adc r8d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1415d211a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1415d2146: cmp rdi, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x1415d2189: cmp rdi, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1415d21bc: mov ecx, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1415d21ce: cmp rsi, rdx
    *(bytes<0>*)<sym> = t495;

    // 0x1415d21d5: sub r15d, r9d
    *(bytes<0>*)<sym> = t496;

    // 0x1415d21d8: sub r15d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1415d21db: add r15d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x1415d21de: movzx ecx, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1415d21e1: and ecx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1415d21e6: movzx edx, dil
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x1415d21ea: and r11d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x1415d2203: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t505;
    *(uint8_t*)0x7fff001fee06 = t506;
    *(uint8_t*)0x7fff001fee05 = t507;
    *(uint8_t*)0x7fff001fee04 = t508;
    *(uint8_t*)0x7fff001fee03 = t509;
    *(uint8_t*)0x7fff001fee02 = t510;
    *(uint8_t*)0x7fff001fee01 = t511;
    *(uint64_t*)0x7fff001fee00 = v3642;

    // 0x1415d2207: imul r11d, r15d
    *(bytes<0>*)<sym> = t512;

    // 0x1415d221b: cmp rdx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t513;

    // 0x1415d221f: adc r15d, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1415d2222: cmp rax, 1
    *(bytes<0>*)<sym> = t515;

    // 0x1415d2226: adc r15d, -1
    *(bytes<0>*)<sym> = t516;

    // 0x1415d222a: sub r15d, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x1415d22c7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t518;
    *(uint8_t*)0x7fff001fecee = t519;
    *(uint8_t*)0x7fff001feced = t520;
    *(uint8_t*)0x7fff001fecec = t521;
    *(uint8_t*)0x7fff001feceb = t522;
    *(uint8_t*)0x7fff001fecea = t523;
    *(uint8_t*)0x7fff001fece9 = t524;
    *(uint64_t*)0x7fff001fece8 = v3891;

    // 0x1415d22d8: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v3847;

    // 0x1415d22ee: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3956;

    // 0x1415d2339: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t532;
    *(uint8_t*)0x7fff001fecfe = t533;
    *(uint8_t*)0x7fff001fecfd = t534;
    *(uint8_t*)0x7fff001fecfc = t535;
    *(uint8_t*)0x7fff001fecfb = t536;
    *(uint8_t*)0x7fff001fecfa = t537;
    *(uint8_t*)0x7fff001fecf9 = t538;
    *(uint64_t*)0x7fff001fecf8 = v4045;

    // 0x1415d2348: and ecx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1415d2361: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf15270f9c13f11f9;

    // 0x1415d2367: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4100;

    // 0x1415d237b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf15270f9c13f11fa;

    // 0x1415d23b7: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x1415d23f5: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4130;

    // 0x1415d23fd: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t540;
    *(uint8_t*)0x7fff001fee1e = t541;
    *(uint8_t*)0x7fff001fee1d = t542;
    *(uint8_t*)0x7fff001fee1c = t543;
    *(uint8_t*)0x7fff001fee1b = t544;
    *(uint8_t*)0x7fff001fee1a = t545;
    *(uint8_t*)0x7fff001fee19 = t546;
    *(uint64_t*)0x7fff001fee18 = v4079;

    // 0x1415d2418: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4301;

    // 0x1415d2439: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4342;

    // 0x1415d2447: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t547;
    *(uint8_t*)0x7fff001fed8e = t548;
    *(uint8_t*)0x7fff001fed8d = t549;
    *(uint8_t*)0x7fff001fed8c = t550;
    *(uint8_t*)0x7fff001fed8b = t551;
    *(uint8_t*)0x7fff001fed8a = t552;
    *(uint8_t*)0x7fff001fed89 = t553;
    *(uint64_t*)0x7fff001fed88 = v4359;

    // 0x1415d245c: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t554;
    *(uint8_t*)0x7fff001fed06 = t555;
    *(uint8_t*)0x7fff001fed05 = t556;
    *(uint8_t*)0x7fff001fed04 = t557;
    *(uint8_t*)0x7fff001fed03 = t558;
    *(uint8_t*)0x7fff001fed02 = t559;
    *(uint8_t*)0x7fff001fed01 = t560;
    *(uint64_t*)0x7fff001fed00 = v4374;

    // 0x1415d2482: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d2485: adc r9d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x1415d248b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xd7;
    *(uint8_t*)0x7fff001fed7e = 0xba;
    *(uint8_t*)0x7fff001fed7d = 0xdc;
    *(uint8_t*)0x7fff001fed7c = 0xc3;
    *(uint8_t*)0x7fff001fed7b = 0x8a;
    *(uint8_t*)0x7fff001fed7a = 0xda;
    *(uint8_t*)0x7fff001fed79 = 0xe1;
    *(uint64_t*)0x7fff001fed78 = v4440;

    // 0x1415d2496: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v4453;

    // 0x1415d249e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v4466;

    // 0x1415d24ac: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4479;

    // 0x1415d24b7: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t569;
    *(uint8_t*)0x7fff001fece6 = t570;
    *(uint8_t*)0x7fff001fece5 = t571;
    *(uint8_t*)0x7fff001fece4 = t572;
    *(uint8_t*)0x7fff001fece3 = t573;
    *(uint8_t*)0x7fff001fece2 = t574;
    *(uint8_t*)0x7fff001fece1 = t575;
    *(uint64_t*)0x7fff001fece0 = v4492;

    // 0x1415d24c5: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t576;
    *(uint8_t*)0x7fff001fecb6 = t577;
    *(uint8_t*)0x7fff001fecb5 = t578;
    *(uint8_t*)0x7fff001fecb4 = t579;
    *(uint8_t*)0x7fff001fecb3 = t580;
    *(uint8_t*)0x7fff001fecb2 = t581;
    *(uint8_t*)0x7fff001fecb1 = t582;
    *(uint64_t*)0x7fff001fecb0 = v4505;

    // 0x1415d24d3: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t583;
    *(uint8_t*)0x7fff001fecae = t584;
    *(uint8_t*)0x7fff001fecad = t585;
    *(uint8_t*)0x7fff001fecac = t586;
    *(uint8_t*)0x7fff001fecab = t587;
    *(uint8_t*)0x7fff001fecaa = t588;
    *(uint8_t*)0x7fff001feca9 = t589;
    *(uint64_t*)0x7fff001feca8 = v4518;

    // 0x1415d24e1: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4531;

    // 0x1415d24ef: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v4544;

    // 0x1415d256e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4586;

    // 0x1415d25bf: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4671;

    // 0x1415d25da: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d25e1: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4859;

    // 0x1415d2600: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4892;

    // 0x1415d2619: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4921;

    // 0x1415d262d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4950;

    // 0x1415d2657: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t597;
    *(uint8_t*)0x7fff001fecc6 = t598;
    *(uint8_t*)0x7fff001fecc5 = t599;
    *(uint8_t*)0x7fff001fecc4 = t600;
    *(uint8_t*)0x7fff001fecc3 = t601;
    *(uint8_t*)0x7fff001fecc2 = t602;
    *(uint8_t*)0x7fff001fecc1 = t603;
    *(uint64_t*)0x7fff001fecc0 = v4982;

    // 0x1415d2664: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4965;

    // 0x1415d266c: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t604;
    *(uint8_t*)0x7fff001fecd6 = t605;
    *(uint8_t*)0x7fff001fecd5 = t606;
    *(uint8_t*)0x7fff001fecd4 = t607;
    *(uint8_t*)0x7fff001fecd3 = t608;
    *(uint8_t*)0x7fff001fecd2 = t609;
    *(uint8_t*)0x7fff001fecd1 = t610;
    *(uint64_t*)0x7fff001fecd0 = v5010;

    // 0x1415d2676: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t611;
    *(uint8_t*)0x7fff001fecce = t612;
    *(uint8_t*)0x7fff001feccd = t613;
    *(uint8_t*)0x7fff001feccc = t614;
    *(uint8_t*)0x7fff001feccb = t615;
    *(uint8_t*)0x7fff001fecca = t616;
    *(uint8_t*)0x7fff001fecc9 = t617;
    *(uint64_t*)0x7fff001fecc8 = v5025;

    // 0x1415d2680: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t618;
    *(uint8_t*)0x7fff001fecde = t619;
    *(uint8_t*)0x7fff001fecdd = t620;
    *(uint8_t*)0x7fff001fecdc = t621;
    *(uint8_t*)0x7fff001fecdb = t622;
    *(uint8_t*)0x7fff001fecda = t623;
    *(uint8_t*)0x7fff001fecd9 = t624;
    *(uint64_t*)0x7fff001fecd8 = v5044;

    // 0x1415d269c: cmp rax, 0x30
    *(bytes<0>*)<sym> = t625;

    // 0x1415d26a4: adc r8d, 0
    *(bytes<0>*)<sym> = t626;

    // 0x1415d26e0: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5150;

    // 0x1415d270b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5207;

    // 0x1415d2797: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5103;

    // 0x1415d27cd: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xa;
    *(uint8_t*)0x7fff001fed36 = 0xfc;
    *(uint8_t*)0x7fff001fed35 = 0x1e;
    *(uint8_t*)0x7fff001fed34 = 0xb5;
    *(uint8_t*)0x7fff001fed33 = 0xe9;
    *(uint8_t*)0x7fff001fed32 = 0x41;
    *(uint8_t*)0x7fff001fed31 = 0x28;
    *(uint64_t*)0x7fff001fed30 = v5342;

    // 0x1415d27e9: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t627;
    *(uint8_t*)0x7fff001fedf6 = t628;
    *(uint8_t*)0x7fff001fedf5 = t629;
    *(uint8_t*)0x7fff001fedf4 = t630;
    *(uint8_t*)0x7fff001fedf3 = t631;
    *(uint8_t*)0x7fff001fedf2 = t632;
    *(uint8_t*)0x7fff001fedf1 = t633;
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x1415d282e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415d283e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5573;

    // 0x1415d2850: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t634;
    *(uint8_t*)0x7fff001fedae = t635;
    *(uint8_t*)0x7fff001fedad = t636;
    *(uint8_t*)0x7fff001fedac = t637;
    *(uint8_t*)0x7fff001fedab = t638;
    *(uint8_t*)0x7fff001fedaa = t639;
    *(uint8_t*)0x7fff001feda9 = t640;
    *(uint64_t*)0x7fff001feda8 = v5595;

    // 0x1415d2888: cmp rsi, rdx
    *(bytes<0>*)<sym> = t641;

    // 0x1415d288b: adc r13d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1415d292c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t643;
    *(uint8_t*)0x7fff001fed56 = t644;
    *(uint8_t*)0x7fff001fed55 = t645;
    *(uint8_t*)0x7fff001fed54 = t646;
    *(uint8_t*)0x7fff001fed53 = t647;
    *(uint8_t*)0x7fff001fed52 = t648;
    *(uint8_t*)0x7fff001fed51 = t649;
    *(uint64_t*)0x7fff001fed50 = v5779;

    // 0x1415d2981: cmp r8, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x1415d298c: and ecx, edx
    *(bytes<0>*)<sym> = t651;

    // 0x1415d298e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t652;
    *(uint8_t*)0x7fff001fee06 = t653;
    *(uint8_t*)0x7fff001fee05 = t654;
    *(uint8_t*)0x7fff001fee04 = t655;
    *(uint8_t*)0x7fff001fee03 = t656;
    *(uint8_t*)0x7fff001fee02 = t657;
    *(uint8_t*)0x7fff001fee01 = t658;
    *(uint64_t*)0x7fff001fee00 = v5966;

    // 0x1415d2992: or ecx, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x1415d299f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t660;
    *(uint8_t*)0x7fff001fedee = t661;
    *(uint8_t*)0x7fff001feded = t662;
    *(uint8_t*)0x7fff001fedec = t663;
    *(uint8_t*)0x7fff001fedeb = t664;
    *(uint8_t*)0x7fff001fedea = t665;
    *(uint8_t*)0x7fff001fede9 = t666;
    *(uint64_t*)0x7fff001fede8 = v6004;

    // 0x1415d29f1: add qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t667;
    *(uint8_t*)0x7fff001fedde = t668;
    *(uint8_t*)0x7fff001feddd = t669;
    *(uint8_t*)0x7fff001feddc = t670;
    *(uint8_t*)0x7fff001feddb = t671;
    *(uint8_t*)0x7fff001fedda = t672;
    *(uint8_t*)0x7fff001fedd9 = t673;
    *(uint64_t*)0x7fff001fedd8 = t255;

    // 0x1415d2a6a: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6218;

    // 0x1415d2a79: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x4c;
    *(uint8_t*)0x7fff001fed26 = 0x61;
    *(uint8_t*)0x7fff001fed25 = 0x93;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0xa4;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v6248;

    // 0x1415d2ac5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6332;

    // 0x1415d2b94: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t674;
    *(uint8_t*)0x7fff001fed5e = t675;
    *(uint8_t*)0x7fff001fed5d = t676;
    *(uint8_t*)0x7fff001fed5c = t677;
    *(uint8_t*)0x7fff001fed5b = t678;
    *(uint8_t*)0x7fff001fed5a = t679;
    *(uint8_t*)0x7fff001fed59 = t680;
    *(uint64_t*)0x7fff001fed58 = v6568;

    // 0x1415d2bdc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb12d3f765a0c598;

    // 0x1415d2bec: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6671;

    // 0x1415d2c1f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xac;
    *(uint8_t*)0x7fff001fed2e = 0x90;
    *(uint8_t*)0x7fff001fed2d = 0xd1;
    *(uint8_t*)0x7fff001fed2c = 0xcd;
    *(uint8_t*)0x7fff001fed2b = 0xfb;
    *(uint8_t*)0x7fff001fed2a = 0x46;
    *(uint8_t*)0x7fff001fed29 = 0x79;
    *(uint64_t*)0x7fff001fed28 = v6742;

    // 0x1415d2c2a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t681;
    *(uint8_t*)0x7fff001fed66 = t682;
    *(uint8_t*)0x7fff001fed65 = t683;
    *(uint8_t*)0x7fff001fed64 = t684;
    *(uint8_t*)0x7fff001fed63 = t685;
    *(uint8_t*)0x7fff001fed62 = t686;
    *(uint8_t*)0x7fff001fed61 = t687;
    *(uint64_t*)0x7fff001fed60 = v6760;

    // 0x1415d2cc2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6923;

    // 0x1415d2cdf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6968;

    // 0x1415d2d27: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7055;

    // 0x1415d2d61: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7119;

    // 0x1415d2d6d: mov qword ptr [r14 + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7134;

    // 0x1415d2d8c: cmp rdx, rax
    *(bytes<0>*)<sym> = t688;

    // 0x1415d2d93: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7191;

    // 0x1415d2e2a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7217;

    // 0x1415d2e99: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7472;

    // 0x1415d2edb: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7481;

    // 0x1415d2ef2: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t689;
    *(uint8_t*)0x7fff001fee0e = t690;
    *(uint8_t*)0x7fff001fee0d = t691;
    *(uint8_t*)0x7fff001fee0c = t692;
    *(uint8_t*)0x7fff001fee0b = t693;
    *(uint8_t*)0x7fff001fee0a = t694;
    *(uint8_t*)0x7fff001fee09 = t695;
    *(uint64_t*)0x7fff001fee08 = v7650;

    // 0x1415d2f4e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7780;

    // 0x1415d2f58: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7800;

    // 0x1415d2f8e: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7658;

    // 0x1415d2f91: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v7839;

    // 0x1415d2fc0: mov r13d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t710;

    // 0x1415d2fc7: mov edi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t711;

    // 0x1415d301b: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t712;
    *(uint8_t*)0x7fff001fee76 = t713;
    *(uint8_t*)0x7fff001fee75 = t714;
    *(uint8_t*)0x7fff001fee74 = t715;
    *(uint8_t*)0x7fff001fee73 = t716;
    *(uint8_t*)0x7fff001fee72 = t717;
    *(uint8_t*)0x7fff001fee71 = t718;
    *(uint64_t*)0x7fff001fee70 = v8069;

    // 0x1415d306d: mov qword ptr [rsi + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t719;
    *(uint8_t*)0x7fff001feece = t720;
    *(uint8_t*)0x7fff001feecd = t721;
    *(uint8_t*)0x7fff001feecc = t722;
    *(uint8_t*)0x7fff001feecb = t723;
    *(uint8_t*)0x7fff001feeca = t724;
    *(uint8_t*)0x7fff001feec9 = t725;
    *(uint64_t*)0x7fff001feec8 = v8156;

    // 0x1415d30b2: cmp r11, rcx
    *(bytes<0>*)<sym> = v8207;

    // 0x1415d30bb: cmp r11, rdi
    *(bytes<0>*)<sym> = v8207;

    // 0x1415d30e5: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t726;
    *(uint8_t*)0x7fff001fef2e = t727;
    *(uint8_t*)0x7fff001fef2d = t728;
    *(uint8_t*)0x7fff001fef2c = t729;
    *(uint8_t*)0x7fff001fef2b = t730;
    *(uint8_t*)0x7fff001fef2a = t731;
    *(uint8_t*)0x7fff001fef29 = t732;
    *(uint64_t*)0x7fff001fef28 = v8320;

    // 0x1415d31a7: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t733;
    *(uint8_t*)0x7fff001fef36 = t734;
    *(uint8_t*)0x7fff001fef35 = t735;
    *(uint8_t*)0x7fff001fef34 = t736;
    *(uint8_t*)0x7fff001fef33 = t737;
    *(uint8_t*)0x7fff001fef32 = t738;
    *(uint8_t*)0x7fff001fef31 = t739;
    *(uint64_t*)0x7fff001fef30 = v8569;

    // 0x1415d31c3: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t740;
    *(uint8_t*)0x7fff001fef3e = t741;
    *(uint8_t*)0x7fff001fef3d = t742;
    *(uint8_t*)0x7fff001fef3c = t743;
    *(uint8_t*)0x7fff001fef3b = t744;
    *(uint8_t*)0x7fff001fef3a = t745;
    *(uint8_t*)0x7fff001fef39 = t746;
    *(uint64_t*)0x7fff001fef38 = v8606;

    // 0x1415d31e7: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t747;
    *(uint8_t*)0x7fff001fef46 = t748;
    *(uint8_t*)0x7fff001fef45 = t749;
    *(uint8_t*)0x7fff001fef44 = t750;
    *(uint8_t*)0x7fff001fef43 = t751;
    *(uint8_t*)0x7fff001fef42 = t752;
    *(uint8_t*)0x7fff001fef41 = t753;
    *(uint64_t*)0x7fff001fef40 = v8637;

    // 0x1415d3233: mov qword ptr [rsi + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8706;

    // 0x1415d325d: mov qword ptr [rsi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t754;
    *(uint8_t*)0x7fff001fef96 = t755;
    *(uint8_t*)0x7fff001fef95 = t756;
    *(uint8_t*)0x7fff001fef94 = t757;
    *(uint8_t*)0x7fff001fef93 = t758;
    *(uint8_t*)0x7fff001fef92 = t759;
    *(uint8_t*)0x7fff001fef91 = t760;
    *(uint64_t*)0x7fff001fef90 = v8737;

    // 0x1415d3314: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t761;
    *(uint8_t*)0x7fff001fefb6 = t762;
    *(uint8_t*)0x7fff001fefb5 = t763;
    *(uint8_t*)0x7fff001fefb4 = t764;
    *(uint8_t*)0x7fff001fefb3 = t765;
    *(uint8_t*)0x7fff001fefb2 = t766;
    *(uint8_t*)0x7fff001fefb1 = t767;
    *(uint64_t*)0x7fff001fefb0 = v8956;

    // 0x1415d3394: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9093;

    // 0x140466b40: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140466b45;

    // 0x140466b4d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140466b51;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t768;
    *(uint8_t*)0x7fff001feff6 = t769;
    *(uint8_t*)0x7fff001feff5 = t770;
    *(uint8_t*)0x7fff001feff4 = t771;
    *(uint8_t*)0x7fff001feff3 = t772;
    *(uint8_t*)0x7fff001feff2 = t773;
    *(uint8_t*)0x7fff001feff1 = t774;
    *(uint64_t*)0x7fff001feff0 = v9334;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t775;
    *(uint8_t*)0x7fff001fefee = t776;
    *(uint8_t*)0x7fff001fefed = t777;
    *(uint8_t*)0x7fff001fefec = t778;
    *(uint8_t*)0x7fff001fefeb = t779;
    *(uint8_t*)0x7fff001fefea = t780;
    *(uint8_t*)0x7fff001fefe9 = t781;
    *(uint64_t*)0x7fff001fefe8 = v9342;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v9374;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t789;
    *(uint8_t*)0x7fff001fefde = t790;
    *(uint8_t*)0x7fff001fefdd = t791;
    *(uint8_t*)0x7fff001fefdc = t792;
    *(uint8_t*)0x7fff001fefdb = t793;
    *(uint8_t*)0x7fff001fefda = t794;
    *(uint8_t*)0x7fff001fefd9 = t795;
    *(uint64_t*)0x7fff001fefd8 = v9372;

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
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;
```
