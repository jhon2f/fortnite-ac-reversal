# Devirtualized pseudocode — chain driver_1403bb8c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb8c9` |
| seed | `0xbee04adb8c91be63` |
| insns_emulated | `3871` |
| expected_insns | `1391` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108092a56730cc26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1344 |
| raw mem_writes | 6079 |
| stmts after lifting | 2741 |
| constant-only writes before fold | 1560 |
| constant-only writes after fold  | 1560 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 917 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3019d7e465605b75
   rdx = 0x0
   r12 = 0xa3a320eb363df573
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108092a56730cc28
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = (v2830 ^ v2828)
    t3 = (v2834 * v2828)
    t4 = (v2845 >> 0x3c)
    t5 = (v2854 >> 0x20)
    t6 = (v2856 >> (zext<64>(extract<7:0>(v2847)) & 0x3f))
    t7 = (v2863 ^ v2841)
    t8 = (v2879 ^ v2877)
    t9 = (v2883 * v2877)
   t10 = (v2894 >> 0x3c)
   t11 = (v2903 >> 0x20)
   t12 = (v2905 >> (zext<64>(extract<7:0>(v2896)) & 0x3f))
   t13 = (v2870 * v2828)
   t14 = (v2912 ^ v2890)
   t15 = (v2923 * v2877)
   t16 = (v2919 ^ v2930)
   t17 = (v2941 ^ v2934)
   t18 = concat(0x0, ((v2955 == 0) ? 0x1 : 0x0))
   t19 = (v2983 ^ v2970)
   t20 = (v2985 * v2970)
   t21 = (v2996 >> 0x3c)
   t22 = (v3005 >> 0x20)
   t23 = (v3007 >> (zext<64>(extract<7:0>(v2998)) & 0x3f))
   t24 = (v3014 ^ v2992)
   t25 = (v3021 * v2970)
   t26 = (v3028 ^ v2930)
   t27 = (v3050 ^ v3032)
   t28 = concat(0x0, ((v3064 == 0) ? 0x1 : 0x0))
   t29 = (v3059 | v2950)
   t30 = concat(0x0, ((v3091 == 1) ? 0x1 : 0x0))
   t31 = (v3097 ^ v3095)
   t32 = (v3099 * v3095)
   t33 = (v3110 >> 0x3c)
   t34 = (v3119 >> 0x20)
   t35 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t36 = (v3128 ^ v3106)
   t37 = (v3135 * v3095)
   t38 = (v3142 ^ v2930)
   t39 = concat(0x0, ((v3168 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3168 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3187)
   t42 = (v3195 * v3188)
   t43 = (v3236 - v3197)
   t44 = (v3252 + v3197)
   t45 = (v3291 ^ v2055)
   t46 = (v3490 * v3201)
   t47 = (v3496 - v3492)
   t48 = (v3512 + v3492)
   t49 = zext<?>(v3543)
   t50 = (v3565 * v3201)
   t51 = (v3573 - v3581)
   t52 = (v3593 + v3581)
   t53 = (v3630 & v3628)
   t54 = (0x1 + v3382)
   t55 = (v3639 & v3628)
   t56 = (v3648 >> 0x23)
   t57 = zext<?>(v3665)
   t58 = zext<?>(v3668)
   t59 = (v3669 << 0x23)
   t60 = (v3641 - v3684)
   t61 = (v3686 + v3677)
   t62 = (v3694 * v3201)
   t63 = (v3714 - v3702)
   t64 = (v3702 + v3684)
   t65 = (0x2 + v3382)
   t66 = (v3738 & v3628)
   t67 = zext<?>(v3755)
   t68 = (v3756 << 0x23)
   t69 = (v3740 - v3684)
   t70 = (v3771 + v3764)
   t71 = (v3779 * v3201)
   t72 = (v3804 - v3800)
   t73 = (v3800 + v3684)
   t74 = concat(extract<63:8>(v3201), 0x0)
   t75 = zext<?>(v3889)
   t76 = concat(extract<63:8>(v3890), 0x0)
   t77 = zext<?>(v3906)
   t78 = zext<?>(v3909)
   t79 = (v3881 * v3787)
   t80 = (v3806 - v3933)
   t81 = (v3933 + v3684)
   t82 = concat(extract<63:8>(v3910), (extract<7:0>((v3841 + v3841)) & 0x2))
   t83 = concat(extract<63:8>(v3907), 0x0)
   t84 = concat(extract<63:8>(v3201), zext<?>(v4004))
   t85 = concat(extract<63:8>(v3201), (zext<?>(v4004) << 0x6))
   t86 = concat(extract<63:8>(v3907), (zext<?>(v4004) << 0x6))
   t87 = zext<?>(v4058)
   t88 = zext<?>(v4099)
   t89 = zext<?>(v4107)
   t90 = concat(0x0, (((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4183)
   t92 = concat(extract<63:16>(v4186), extract<15:0>(v4173))
   t93 = zext<?>(v4196)
   t94 = zext<?>(v4199)
   t95 = zext<?>(v4207)
   t96 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4248)
   t98 = concat(extract<63:16>(v4249), extract<15:0>(v4248))
   t99 = zext<?>(v4282)
  t100 = zext<?>(v4285)
  t101 = zext<?>(v4293)
  t102 = zext<?>(v4301)
  t103 = concat(extract<63:16>(v4184), (extract<15:0>(v4173) | extract<15:0>(v4248)))
  t104 = concat(extract<63:8>(v4286), ((v4314 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4314 == 1) ? 0x1 : 0x0)))
  t106 = zext<?>(v4342)
  t107 = zext<?>(v4345)
  t108 = zext<?>(v4353)
  t109 = zext<?>(v4361)
  t110 = (v3382 - v3684)
  t111 = (v4376 * v4384)
  t112 = (v4411 - v4386)
  t113 = (v4427 + v4419)
  t114 = (v4386 + v3684)
  t115 = (v4474 * v4384)
  t116 = (v4873 - v4867)
  t117 = (v4867 + v4883)
  t118 = (v4501 * v4865)
  t119 = (v4871 - v4899)
  t120 = (v4899 + v4883)
  t121 = (v4559 * v4865)
  t122 = (v5065 - v4923)
  t123 = (v4923 + v5129)
  t124 = (v5179 * v5187)
  t125 = (v4883 + v5189)
  t126 = (v5212 - v5189)
  t127 = (v5655 ^ v5651)
  t128 = (v5657 * v5651)
  t129 = (v5668 >> 0x3c)
  t130 = (v5677 >> 0x20)
  t131 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t132 = (v5695 ^ v5693)
  t133 = (v5697 * v5693)
  t134 = (v5708 >> 0x3c)
  t135 = (v5717 >> 0x20)
  t136 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
  t137 = (v5686 ^ v5664)
  t138 = (v5733 * v5651)
  t139 = (v5726 ^ v5704)
  t140 = (v5744 * v5693)
  t141 = (v5740 ^ v5751)
  t142 = (v5762 ^ v5755)
  t143 = (v5773 ^ v5771)
  t144 = (v5775 * v5771)
  t145 = (v5786 >> 0x3c)
  t146 = (v5795 >> 0x20)
  t147 = (v5797 >> (zext<64>(extract<7:0>(v5788)) & 0x3f))
  t148 = (v5804 ^ v5782)
  t149 = (v5811 * v5771)
  t150 = (v5818 ^ v5751)
  t151 = (v5829 ^ v5822)
  t152 = (v5831 | v5764)
  t153 = concat(0x0, ((v5854 == 1) ? 0x1 : 0x0))
  t154 = (v5860 ^ v5858)
  t155 = (v5862 * v5858)
  t156 = (v5873 >> 0x3c)
  t157 = (v5882 >> 0x20)
  t158 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
  t159 = (v5891 ^ v5869)
  t160 = (v5898 * v5858)
  t161 = (v5905 ^ v5751)
  t162 = concat(0x0, ((v5924 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v5930)
  t164 = (v5953 ^ v5951)
  t165 = (v5955 * v5951)
  t166 = (v5966 >> 0x3c)
  t167 = (v5975 >> 0x20)
  t168 = (v5977 >> (zext<64>(extract<7:0>(v5968)) & 0x3f))
  t169 = (v5984 ^ v5962)
  t170 = (v5991 * v5951)
  t171 = (v5998 ^ v5751)
  t172 = (v6017 + v6009)
  t173 = (v6029 ^ v6027)
  t174 = (v6031 * v6027)
  t175 = (v6042 >> 0x3c)
  t176 = (v6051 >> 0x20)
  t177 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t178 = (v6060 ^ v6038)
  t179 = (v6067 * v6027)
  t180 = (v6074 ^ v2930)
  t181 = (v6019 * v5938)
  t182 = (v6078 - v6089)
  t183 = (v6105 + v6097)
  t184 = (v6107 * v5187)
  t185 = (v6155 + v6089)
  t186 = (v6253 - v6159)
  t187 = (v6558 - v6159)
  t188 = (v6576 + v6568)
  t189 = (v6663 - v6159)
  t190 = (v6721 + v6671)
  t191 = (v7071 - v6159)
  t192 = (v7110 + v7102)
  t193 = (v6159 + v3330)
  t194 = (v7144 + v7136)
  t195 = (v7203 + v7250)
  t196 = (v7252 * v7213)
  t197 = (v7258 - v7254)
  t198 = (v7266 * v7274)
  t199 = (v7194 + v7254)
  t200 = (v7282 - v7291)
  t201 = (v7299 - v7276)
  t202 = (v7315 + v7307)
  t203 = (v7325 * v7250)
  t204 = (v7327 + v7203)
  t205 = (v7331 - v7254)
  t206 = (v7339 - v7276)
  t207 = (v7291 + v7276)
  t208 = (v7411 + v7403)
  t209 = (v7440 | v3170)
  t210 = (v7449 | v7442)
  t211 = (v7458 - v7460)
  t212 = (v7462 * v7499)
  t213 = (v7506 + v7460)
  t214 = (v7529 - v7460)
  t215 = (v7531 * v7499)
  t216 = (v7539 + v7460)
  t217 = (v7667 * v7499)
  t218 = (v9008 - v9015)
  t219 = (v9025 + v9017)
  t220 = (v9027 * v9035)
  t221 = (v9041 * v9015)
  t222 = (v9015 + v9037)
  t223 = (v9043 - v9037)
  t224 = (v9280 + v9278)
  t225 = (v9282 + v9270)
  t226 = (v9298 * v9300)
  t227 = (v9254 - v9302)
  t228 = (v9322 + v9278)
  t229 = (v9330 * v9035)
  t230 = (v9290 - v9302)
  t231 = (v9344 - v9338)
  t232 = (v9364 + v9302)
  t233 = (v9372 + v9338)
  t234 = (v9388 + v9380)
  t235 = (v9709 * v9300)
  t236 = -(v9717)
  t237 = (v9729 + v9721)
  t238 = (v9731 * v9342)
  t239 = (v9721 - v9739)
  t240 = (v9751 + v9743)
  t241 = (v9773 + v9765)
  t242 = (v9795 + v9787)
  t243 = (v9817 + v9809)
  t244 = (v9831 + v9717)
  t245 = (v9839 + v9739)
  t246 = (v9887 + v9879)
  t247 = (v9889 + v7171)
  t248 = (v10071 * v10069)
  t249 = (v10077 >> 0x20)
  t250 = (v10086 >> 0x3c)
  t251 = (v10079 >> (zext<64>(extract<7:0>(v10088)) & 0x3f))
  t252 = (v10095 ^ v10073)
  t253 = (v10104 * v10069)
  t254 = (v10111 ^ v10065)
  t255 = (v10067 << 0x30)
  t256 = (v10122 | v9961)
  t257 = (v10136 * v10115)
  t258 = -(v10138)
  t259 = (v10154 * v10115)
  t260 = (v10160 ^ v10065)
  t261 = (v10162 ^ v10156)
  t262 = (v10176 * v10115)
  t263 = (v10182 - v10178)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = zext<?>(v2479)
  t349 = extract<63:56>(v2881)
  t350 = extract<55:48>(v2881)
  t351 = extract<47:40>(v2881)
  t352 = extract<39:32>(v2881)
  t353 = extract<31:24>(v2794)
  t354 = extract<23:16>(v2794)
  t355 = extract<15:8>(v2794)
  t356 = extract<63:56>(v2930)
  t357 = extract<55:48>(v2930)
  t358 = extract<47:40>(v2930)
  t359 = extract<39:32>(v2930)
  t360 = extract<31:24>(v2930)
  t361 = extract<23:16>(v2930)
  t362 = extract<15:8>(v2930)
  t363 = (v3146 - v3153)
  t364 = (extract<31:0>(v3185) & extract<31:0>(v3093))
  t365 = extract<63:56>(v3312)
  t366 = extract<55:48>(v3312)
  t367 = extract<47:40>(v3312)
  t368 = extract<39:32>(v3312)
  t369 = extract<31:24>(v3312)
  t370 = extract<23:16>(v3312)
  t371 = extract<15:8>(v3312)
  t372 = extract<63:56>(v3343)
  t373 = extract<55:48>(v3343)
  t374 = extract<47:40>(v3343)
  t375 = extract<39:32>(v3343)
  t376 = extract<31:24>(v3343)
  t377 = extract<23:16>(v3343)
  t378 = extract<15:8>(v3343)
  t379 = extract<63:56>(v3356)
  t380 = extract<55:48>(v3356)
  t381 = extract<47:40>(v3356)
  t382 = extract<39:32>(v3356)
  t383 = extract<31:24>(v3356)
  t384 = extract<23:16>(v3356)
  t385 = extract<15:8>(v3356)
  t386 = extract<63:56>(v3384)
  t387 = extract<55:48>(v3384)
  t388 = extract<47:40>(v3384)
  t389 = extract<39:32>(v3384)
  t390 = extract<31:24>(v3384)
  t391 = extract<23:16>(v3384)
  t392 = extract<15:8>(v3384)
  t393 = extract<63:56>(v3410)
  t394 = extract<55:48>(v3410)
  t395 = extract<47:40>(v3410)
  t396 = extract<39:32>(v3410)
  t397 = extract<31:24>(v3410)
  t398 = extract<23:16>(v3410)
  t399 = extract<15:8>(v3410)
  t400 = extract<63:56>(v3436)
  t401 = extract<55:48>(v3436)
  t402 = extract<47:40>(v3436)
  t403 = extract<39:32>(v3436)
  t404 = extract<31:24>(v3436)
  t405 = extract<23:16>(v3436)
  t406 = extract<15:8>(v3436)
  t407 = extract<63:56>(v3449)
  t408 = extract<55:48>(v3449)
  t409 = extract<47:40>(v3449)
  t410 = extract<39:32>(v3449)
  t411 = extract<31:24>(v3449)
  t412 = extract<23:16>(v3449)
  t413 = extract<15:8>(v3449)
  t414 = extract<7:0>(v3436)
  t415 = extract<15:0>(v3436)
  t416 = zext<?>(v3542)
  t417 = (v3641 - v3632)
  t418 = extract<31:0>(v3650)
  t419 = (v3665 + zext<?>(v3659))
  t420 = (v3740 - v3632)
  t421 = (extract<31:0>(v3650) + zext<?>(v3749))
  t422 = extract<63:56>(v3201)
  t423 = extract<55:48>(v3201)
  t424 = extract<47:40>(v3201)
  t425 = extract<39:32>(v3201)
  t426 = extract<31:24>(v3187)
  t427 = extract<23:16>(v3187)
  t428 = extract<15:8>(v3187)
  t429 = extract<31:0>(v3841)
  t430 = extract<31:0>((v3841 + v3841))
  t431 = (extract<7:0>((v3841 + v3841)) & 0x2)
  t432 = (zext<?>(v4004) << 0x6)
  t433 = zext<?>(v4057)
  t434 = (v4058 & 0x3ff)
  t435 = (extract<15:0>(v4058) - extract<15:0>(v4099))
  t436 = extract<31:0>(v4173)
  t437 = extract<31:0>(v4188)
  t438 = (v4196 << 0xa)
  t439 = (v4199 | v4107)
  t440 = extract<15:0>(v4173)
  t441 = (extract<31:0>(v4246) & extract<31:0>(v4173))
  t442 = extract<31:0>(v4274)
  t443 = (v4282 << 0x14)
  t444 = (v4207 & 0xfffff)
  t445 = (v4293 | v4285)
  t446 = ((((~(v4167) & ~(v4171)) == 1) ? 0x1 : 0x0) & ((v4314 == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v4341)
  t448 = (v4342 << 0x1e)
  t449 = (v4301 & 0x3fffffff)
  t450 = (v4353 | v4345)
  t451 = extract<31:24>(v4361)
  t452 = extract<23:16>(v4361)
  t453 = extract<15:8>(v4361)
  t454 = extract<7:0>(v4361)
  t455 = extract<63:56>(v5193)
  t456 = extract<55:48>(v5193)
  t457 = extract<47:40>(v5193)
  t458 = extract<39:32>(v5193)
  t459 = extract<31:24>(v5193)
  t460 = extract<23:16>(v5193)
  t461 = extract<15:8>(v5193)
  t462 = (v5909 - v5916)
  t463 = (extract<31:0>(v5928) & extract<31:0>(v5856))
  t464 = extract<63:56>(v5931)
  t465 = extract<55:48>(v5931)
  t466 = extract<47:40>(v5931)
  t467 = extract<39:32>(v5931)
  t468 = extract<31:24>(v5930)
  t469 = extract<23:16>(v5930)
  t470 = extract<15:8>(v5930)
  t471 = extract<63:56>(v7171)
  t472 = extract<55:48>(v7171)
  t473 = extract<47:40>(v7171)
  t474 = extract<39:32>(v7171)
  t475 = extract<31:24>(v7171)
  t476 = extract<23:16>(v7171)
  t477 = extract<15:8>(v7171)
  t478 = extract<63:56>(v7421)
  t479 = extract<55:48>(v7421)
  t480 = extract<47:40>(v7421)
  t481 = extract<39:32>(v7421)
  t482 = extract<31:24>(v7421)
  t483 = extract<23:16>(v7421)
  t484 = extract<15:8>(v7421)
  t485 = extract<63:56>(v7510)
  t486 = extract<55:48>(v7510)
  t487 = extract<47:40>(v7510)
  t488 = extract<39:32>(v7510)
  t489 = extract<31:24>(v7510)
  t490 = extract<23:16>(v7510)
  t491 = extract<15:8>(v7510)
  t492 = extract<63:56>(v7543)
  t493 = extract<55:48>(v7543)
  t494 = extract<47:40>(v7543)
  t495 = extract<39:32>(v7543)
  t496 = extract<31:24>(v7543)
  t497 = extract<23:16>(v7543)
  t498 = extract<15:8>(v7543)
  t499 = extract<63:56>(v7679)
  t500 = extract<55:48>(v7679)
  t501 = extract<47:40>(v7679)
  t502 = extract<39:32>(v7679)
  t503 = extract<31:24>(v7679)
  t504 = extract<23:16>(v7679)
  t505 = extract<15:8>(v7679)
  t506 = extract<63:56>(v8665)
  t507 = extract<55:48>(v8665)
  t508 = extract<47:40>(v8665)
  t509 = extract<39:32>(v8665)
  t510 = extract<31:24>(v8665)
  t511 = extract<23:16>(v8665)
  t512 = extract<15:8>(v8665)
  t513 = extract<63:56>(v8678)
  t514 = extract<55:48>(v8678)
  t515 = extract<47:40>(v8678)
  t516 = extract<39:32>(v8678)
  t517 = extract<31:24>(v8678)
  t518 = extract<23:16>(v8678)
  t519 = extract<15:8>(v8678)
  t520 = extract<63:56>(v8691)
  t521 = extract<55:48>(v8691)
  t522 = extract<47:40>(v8691)
  t523 = extract<39:32>(v8691)
  t524 = extract<31:24>(v8691)
  t525 = extract<23:16>(v8691)
  t526 = extract<15:8>(v8691)
  t527 = extract<63:56>(v8704)
  t528 = extract<55:48>(v8704)
  t529 = extract<47:40>(v8704)
  t530 = extract<39:32>(v8704)
  t531 = extract<31:24>(v8704)
  t532 = extract<23:16>(v8704)
  t533 = extract<15:8>(v8704)
  t534 = extract<63:56>(v8817)
  t535 = extract<55:48>(v8817)
  t536 = extract<47:40>(v8817)
  t537 = extract<39:32>(v8817)
  t538 = extract<31:24>(v8817)
  t539 = extract<23:16>(v8817)
  t540 = extract<15:8>(v8817)
  t541 = extract<63:56>(v9078)
  t542 = extract<55:48>(v9078)
  t543 = extract<47:40>(v9078)
  t544 = extract<39:32>(v9078)
  t545 = extract<31:24>(v9078)
  t546 = extract<23:16>(v9078)
  t547 = extract<15:8>(v9078)
  t548 = extract<63:56>(v9398)
  t549 = extract<55:48>(v9398)
  t550 = extract<47:40>(v9398)
  t551 = extract<39:32>(v9398)
  t552 = extract<31:24>(v9398)
  t553 = extract<23:16>(v9398)
  t554 = extract<15:8>(v9398)
  t555 = extract<63:56>(v9943)
  t556 = extract<55:48>(v9943)
  t557 = extract<47:40>(v9943)
  t558 = extract<39:32>(v9943)
  t559 = extract<31:24>(v9943)
  t560 = extract<23:16>(v9943)
  t561 = extract<15:8>(v9943)
  t562 = extract<63:56>(v9951)
  t563 = extract<55:48>(v9951)
  t564 = extract<47:40>(v9951)
  t565 = extract<39:32>(v9951)
  t566 = extract<31:24>(v9951)
  t567 = extract<23:16>(v9951)
  t568 = extract<15:8>(v9951)
  t569 = extract<63:56>(v9983)
  t570 = extract<55:48>(v9983)
  t571 = extract<47:40>(v9983)
  t572 = extract<39:32>(v9983)
  t573 = extract<31:24>(v9983)
  t574 = extract<23:16>(v9983)
  t575 = extract<15:8>(v9983)
  t576 = extract<63:56>(v9981)
  t577 = extract<55:48>(v9981)
  t578 = extract<47:40>(v9981)
  t579 = extract<39:32>(v9981)
  t580 = extract<31:24>(v9981)
  t581 = extract<23:16>(v9981)
  t582 = extract<15:8>(v9981)
  t583 = extract<7:0>(v10129)
  t584 = (0x2 * extract<7:0>(v10129))
  t585 = (0x3 * extract<7:0>(v10129))
  t586 = (0x4 * extract<7:0>(v10129))
  t587 = (0x5 * extract<7:0>(v10129))
  t588 = (0x6 * extract<7:0>(v10129))
  t589 = (0x7 * extract<7:0>(v10129))
  t590 = (0x8 * extract<7:0>(v10129))
  t591 = (0x9 * extract<7:0>(v10129))
  t592 = (0xa * extract<7:0>(v10129))
  t593 = (0xb * extract<7:0>(v10129))
  t594 = (0xc * extract<7:0>(v10129))
  t595 = (0xd * extract<7:0>(v10129))
  t596 = (0xe * extract<7:0>(v10129))
  t597 = (0xf * extract<7:0>(v10129))
  t598 = (0x10 * extract<7:0>(v10129))
  t599 = (0x11 * extract<7:0>(v10129))
  t600 = (0x12 * extract<7:0>(v10129))
  t601 = (0x13 * extract<7:0>(v10129))
  t602 = (0x14 * extract<7:0>(v10129))
  t603 = (0x15 * extract<7:0>(v10129))
  t604 = (0x16 * extract<7:0>(v10129))
  t605 = (0x17 * extract<7:0>(v10129))
  t606 = (0x18 * extract<7:0>(v10129))
  t607 = (0x19 * extract<7:0>(v10129))
  t608 = (0x1a * extract<7:0>(v10129))
  t609 = (0x1b * extract<7:0>(v10129))
  t610 = (0x1c * extract<7:0>(v10129))
  t611 = (0x1d * extract<7:0>(v10129))
  t612 = (0x1e * extract<7:0>(v10129))
  t613 = (0x1f * extract<7:0>(v10129))
  t614 = (0x20 * extract<7:0>(v10129))
  t615 = (0x21 * extract<7:0>(v10129))
  t616 = (0x22 * extract<7:0>(v10129))
  t617 = (0x23 * extract<7:0>(v10129))
  t618 = (0x24 * extract<7:0>(v10129))
  t619 = (0x25 * extract<7:0>(v10129))
  t620 = (0x26 * extract<7:0>(v10129))
  t621 = (0x27 * extract<7:0>(v10129))
  t622 = (0x28 * extract<7:0>(v10129))
  t623 = (0x29 * extract<7:0>(v10129))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422054e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14136069c: mov rbp, rsp
    rbp = v2770;

    // 0x1413606a6: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1413606ae: movzx ecx, byte ptr [r12 + 0xf8]
    rcx = t1;

    // 0x1413606b7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1413606ed: mov r10, rcx
    r10 = v2795;

    // 0x1413606f0: mov rbx, rcx
    rbx = v2795;

    // 0x1413606f3: xor r10, rdx
    r10 = t2;

    // 0x1413606f6: imul r10, rdx
    r10 = t3;

    // 0x1413606fa: mov rcx, r10
    rcx = v2841;

    // 0x1413606fd: shr rcx, 0x3c
    rcx = t4;

    // 0x141360701: mov rax, r10
    rax = v2841;

    // 0x141360704: shr rax, 0x20
    rax = t5;

    // 0x141360708: shr rax, cl
    rax = t6;

    // 0x14136070b: xor rax, r10
    rax = t7;

    // 0x141360718: mov r11, rbx
    r11 = v2832;

    // 0x14136071b: mov r14, rbx
    r14 = v2832;

    // 0x14136071e: xor r11, r10
    r11 = t8;

    // 0x141360721: imul r11, r10
    r11 = t9;

    // 0x141360725: mov rcx, r11
    rcx = v2890;

    // 0x141360728: shr rcx, 0x3c
    rcx = t10;

    // 0x14136072c: mov rbx, r11
    rbx = v2890;

    // 0x14136072f: shr rbx, 0x20
    rbx = t11;

    // 0x141360733: shr rbx, cl
    rbx = t12;

    // 0x141360736: imul rax, rdx
    rax = t13;

    // 0x14136073a: xor rbx, r11
    rbx = t14;

    // 0x14136073d: imul rbx, r10
    rbx = t15;

    // 0x141360741: xor rax, rbx
    rax = t16;

    // 0x141360750: xor rdx, rax
    rdx = t17;

    // 0x141360753: setne cl
    rcx = t18;

    // 0x141360768: mov r10, r14
    r10 = v2881;

    // 0x14136076b: xor r10, rax
    r10 = t19;

    // 0x14136076e: imul r10, rax
    r10 = t20;

    // 0x141360772: mov rcx, r10
    rcx = v2992;

    // 0x141360775: shr rcx, 0x3c
    rcx = t21;

    // 0x141360779: mov r11, r10
    r11 = v2992;

    // 0x14136077c: shr r11, 0x20
    r11 = t22;

    // 0x141360780: shr r11, cl
    r11 = t23;

    // 0x141360783: xor r11, r10
    r11 = t24;

    // 0x141360786: imul r11, rax
    r11 = t25;

    // 0x14136078a: xor r11, rbx
    r11 = t26;

    // 0x14136079d: xor rcx, r11
    rcx = t27;

    // 0x1413607a0: setne al
    rax = t28;

    // 0x1413607ac: or rcx, rdx
    rcx = t29;

    // 0x1413607af: sete al
    rax = t30;

    // 0x1413607bc: mov r10, r14
    r10 = v2881;

    // 0x1413607bf: xor r10, rdx
    r10 = t31;

    // 0x1413607c2: imul r10, rdx
    r10 = t32;

    // 0x1413607c6: mov rcx, r10
    rcx = v3106;

    // 0x1413607c9: shr rcx, 0x3c
    rcx = t33;

    // 0x1413607cd: mov r11, r10
    r11 = v3106;

    // 0x1413607d0: shr r11, 0x20
    r11 = t34;

    // 0x1413607d4: shr r11, cl
    r11 = t35;

    // 0x1413607d7: xor r11, r10
    r11 = t36;

    // 0x1413607da: imul r11, rdx
    r11 = t37;

    // 0x1413607de: xor r11, rbx
    r11 = t38;

    // 0x1413607f0: setne dl
    rdx = t39;

    // 0x1413607ff: sete cl
    rcx = t40;

    // 0x141360802: and ecx, eax
    rcx = t41;

    // 0x141360808: imul rax, rcx
    rax = t42;

    // 0x14136080c: mov rbx, rcx
    rbx = v3188;

    // 0x141360821: mov r14, rdx
    r14 = v3220;

    // 0x14136082b: mov r10, r11
    r10 = v3224;

    // 0x141360834: sub rsi, rax
    rsi = t43;

    // 0x14136083a: add r8, rax
    r8 = t44;

    // 0x141360841: add r8, rsi
    r8 = v3260;

    // 0x14136085e: mov rsi, r12
    rsi = v2673;

    // 0x141360868: xor rcx, qword ptr [r12 + 0x100]
    rcx = t45;

    // 0x141360874: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14136087f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141360888: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1413608a0: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x1413608a5: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1413608b0: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x1413608be: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x1413608cc: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x1413608da: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2057;

    // 0x1413608e8: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x141360912: mov rcx, r9
    rcx = v2797;

    // 0x141360926: imul rsi, rbx
    rsi = t46;

    // 0x14136092d: sub rdx, rsi
    rdx = t47;

    // 0x141360933: add rax, rsi
    rax = t48;

    // 0x14136093a: add rax, rdx
    rax = v3520;

    // 0x141360947: movzx eax, word ptr [rdx + rax]
    rax = t49;

    // 0x14136096b: imul rdi, rbx
    rdi = t50;

    // 0x14136096f: sub rsi, rdi
    rsi = t51;

    // 0x141360975: add rdx, rdi
    rdx = t52;

    // 0x14136097c: add rdx, rsi
    rdx = v3601;

    // 0x141360997: mov rax, r12
    rax = v3382;

    // 0x14136099a: and rax, r8
    rax = t53;

    // 0x14136099d: lea rdx, [r12 + 1]
    rdx = t54;

    // 0x1413609a2: and rdx, r8
    rdx = t55;

    // 0x1413609a5: mov rdi, r12
    rdi = v3382;

    // 0x1413609a8: shr rdi, 0x23
    rdi = t56;

    // 0x1413609af: mov esi, edi
    rsi = t57;

    // 0x1413609b1: adc esi, 0
    rsi = t58;

    // 0x1413609b4: shl rsi, 0x23
    rsi = t59;

    // 0x1413609bf: sub rdx, r9
    rdx = t60;

    // 0x1413609c2: add rdx, rsi
    rdx = t61;

    // 0x1413609c5: imul rdx, rbx
    rdx = t62;

    // 0x1413609cc: mov rsi, r11
    rsi = v3706;

    // 0x1413609cf: sub rsi, rdx
    rsi = t63;

    // 0x1413609d2: add rdx, r9
    rdx = t64;

    // 0x1413609de: lea rdx, [r12 + 2]
    rdx = t65;

    // 0x1413609e3: and rdx, r8
    rdx = t66;

    // 0x1413609e9: adc edi, 0
    rdi = t67;

    // 0x1413609ec: shl rdi, 0x23
    rdi = t68;

    // 0x1413609f0: sub rdx, r9
    rdx = t69;

    // 0x1413609f3: add rdx, rdi
    rdx = t70;

    // 0x1413609f6: mov rsi, rbx
    rsi = v3201;

    // 0x1413609fd: imul rdx, rbx
    rdx = t71;

    // 0x141360a01: mov rax, r11
    rax = v3706;

    // 0x141360a04: mov r8, r11
    r8 = v3706;

    // 0x141360a0b: sub rax, rdx
    rax = t72;

    // 0x141360a0e: add rdx, r9
    rdx = t73;

    // 0x141360a15: mov r15, r14
    r15 = v3222;

    // 0x141360a18: mov bl, byte ptr [rax + rdx]
    rbx = t74;

    // 0x141360a3f: mov eax, ebx
    rax = t75;

    // 0x141360a41: and al, 2
    rax = t76;

    // 0x141360a43: shr al, 1
    rax = t76;

    // 0x141360a45: mov r14d, ebx
    r14 = t77;

    // 0x141360a48: lea edx, [rbx + rbx]
    rdx = t78;

    // 0x141360a4b: shr bl, 1
    rbx = t74;

    // 0x141360a4d: and bl, 2
    rbx = t74;

    // 0x141360a50: or bl, al
    rbx = t74;

    // 0x141360a52: imul rdi, rsi
    rdi = t79;

    // 0x141360a56: sub r8, rdi
    r8 = t80;

    // 0x141360a59: add rdi, r9
    rdi = t81;

    // 0x141360a60: mov r11, r15
    r11 = v3839;

    // 0x141360a6d: and dl, 2
    rdx = t82;

    // 0x141360a70: shl r14b, 5
    r14 = t83;

    // 0x141360a7e: adc bl, 0
    rbx = t84;

    // 0x141360a81: shl bl, 6
    rbx = t85;

    // 0x141360a84: and r14b, 0x20
    r14 = t83;

    // 0x141360a88: or r14b, bl
    r14 = t86;

    // 0x141360a94: movzx r14d, r14b
    r14 = t87;

    // 0x141360a98: mov edx, r14d
    rdx = t87;

    // 0x141360a9f: add ebx, r14d
    rbx = t87;

    // 0x141360aa2: mov eax, ebx
    rax = t87;

    // 0x141360aa4: sub ebx, edx
    rbx = t87;

    // 0x141360aad: and eax, edx
    rax = t88;

    // 0x141360aaf: and ebx, edx
    rbx = t89;

    // 0x141360ad0: seta r10b
    r10 = t90;

    // 0x141360ad7: lea r15d, [r10 + rsi]
    r15 = t91;

    // 0x141360adb: mov eax, r15d
    rax = t91;

    // 0x141360ade: sbb ax, 0
    rax = t92;

    // 0x141360ae2: mov r14d, eax
    r14 = t93;

    // 0x141360ae5: shl r14d, 0xa
    r14 = t94;

    // 0x141360ae9: or r14d, ebx
    r14 = t95;

    // 0x141360afa: sete dl
    rdx = t96;

    // 0x141360afd: and edx, r10d
    rdx = t97;

    // 0x141360b00: mov esi, edx
    rsi = t97;

    // 0x141360b02: sub esi, ebx
    rsi = t97;

    // 0x141360b08: sbb dx, bx
    rdx = t98;

    // 0x141360b0b: mov eax, edx
    rax = t99;

    // 0x141360b0d: shl eax, 0x14
    rax = t100;

    // 0x141360b10: and r14d, 0xfffff
    r14 = t101;

    // 0x141360b17: or r14d, eax
    r14 = t102;

    // 0x141360b1a: or r15w, si
    r15 = t103;

    // 0x141360b1e: sete al
    rax = t104;

    // 0x141360b21: and r10b, al
    r10 = t105;

    // 0x141360b27: sbb r10b, bl
    r10 = t105;

    // 0x141360b2a: movzx eax, r10b
    rax = t106;

    // 0x141360b2e: shl eax, 0x1e
    rax = t107;

    // 0x141360b31: and r14d, 0x3fffffff
    r14 = t108;

    // 0x141360b38: or r14d, eax
    r14 = t109;

    // 0x141360b3f: sub r12, r9
    r12 = t110;

    // 0x141360b42: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3201;

    // 0x141360b46: imul r12, rdi
    r12 = t111;

    // 0x141360b4a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3397;

    // 0x141360b51: mov r8, r10
    r8 = v4390;

    // 0x141360b67: sub rax, r12
    rax = t112;

    // 0x141360b74: add rdx, rax
    rdx = t113;

    // 0x141360b77: add r12, r9
    r12 = t114;

    // 0x141360b7a: mov rbx, r9
    rbx = v3684;

    // 0x141360b93: mov rsi, rcx
    rsi = v3478;

    // 0x141360bf8: mov rcx, rdx
    rcx = v4451;

    // 0x141360c20: mov rdx, rbx
    rdx = v4445;

    // 0x141360c37: mov r8, r11
    r8 = v4644;

    // 0x141360c41: mov rcx, r8
    rcx = v4657;

    // 0x141360c48: mov rax, r8
    rax = v4657;

    // 0x141360c70: mov rsi, r11
    rsi = v4644;

    // 0x141360c7a: mov rcx, rsi
    rcx = v4718;

    // 0x141360c81: mov r8, rsi
    r8 = v4718;

    // 0x141360c95: mov rbx, r8
    rbx = v4754;

    // 0x141360cb3: mov rdx, r11
    rdx = v4644;

    // 0x141360cc1: mov rcx, rdx
    rcx = v4809;

    // 0x141360cc8: mov rsi, rdx
    rsi = v4809;

    // 0x141360ccf: shr rsi, cl
    rsi = v4824;

    // 0x141360ce9: mov rax, rdi
    rax = v4384;

    // 0x141360cec: imul r9, rdi
    r9 = t115;

    // 0x141360cf0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3706;

    // 0x141360cf4: mov rsi, rdi
    rsi = v4871;

    // 0x141360cf7: sub rsi, r9
    rsi = t116;

    // 0x141360d01: add r9, r10
    r9 = t117;

    // 0x141360d04: mov rdx, qword ptr [rbp - 8]
    rdx = v3839;

    // 0x141360d0c: imul r15, rax
    r15 = t118;

    // 0x141360d10: sub rdi, r15
    rdi = t119;

    // 0x141360d13: add r15, r10
    r15 = t120;

    // 0x141360d1a: imul r14, rax
    r14 = t121;

    // 0x141360d3b: mov rcx, r11
    rcx = v4960;

    // 0x141360d42: mov rax, r11
    rax = v4960;

    // 0x141360d4c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4451;

    // 0x141360d7e: mov rcx, rax
    rcx = v5043;

    // 0x141360d9d: sub rax, r14
    rax = t122;

    // 0x141360da0: add rax, r13
    rax = v5088;

    // 0x141360da3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3397;

    // 0x141360daa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4522;

    // 0x141360db9: mov r11, qword ptr [rbp - 8]
    r11 = v3839;

    // 0x141360dd5: add r14, rcx
    r14 = t123;

    // 0x141360de6: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4462;

    // 0x141360e01: mov r15, qword ptr [rbp - 0x48]
    r15 = v3201;

    // 0x141360e05: imul rcx, r15
    rcx = t124;

    // 0x141360e09: add r10, rcx
    r10 = t125;

    // 0x141360e13: mov r10, qword ptr [rbp - 0x58]
    r10 = v3706;

    // 0x141360e17: sub r10, rcx
    r10 = t126;

    // 0x141360e48: mov rdx, rdi
    rdx = v5156;

    // 0x141360e4b: xor rdx, rax
    rdx = v5260;

    // 0x141360e52: mov rcx, rdx
    rcx = v5271;

    // 0x141360e59: mov rsi, rdx
    rsi = v5271;

    // 0x141360e66: mov r8, rsi
    r8 = v5300;

    // 0x141360e73: mov rsi, rdi
    rsi = v5156;

    // 0x141360e76: mov rbx, rdi
    rbx = v5156;

    // 0x141360e79: xor rsi, rdx
    rsi = v5309;

    // 0x141360e80: mov rcx, rsi
    rcx = v5322;

    // 0x141360e87: mov r9, rsi
    r9 = v5322;

    // 0x141360e8e: shr r9, cl
    r9 = v5337;

    // 0x141360ea6: mov rdx, rdi
    rdx = v5156;

    // 0x141360ea9: xor rdx, rax
    rdx = v5366;

    // 0x141360eb0: mov rcx, rdx
    rcx = v5377;

    // 0x141360eb7: mov rsi, rdx
    rsi = v5377;

    // 0x141360ee2: mov rsi, rdi
    rsi = v5156;

    // 0x141360ee5: xor rsi, rax
    rsi = v5433;

    // 0x141360eec: mov rcx, rsi
    rcx = v5444;

    // 0x141360ef3: mov rdi, rsi
    rdi = v5444;

    // 0x141360f45: mov rsi, rbx
    rsi = v5313;

    // 0x141360f48: xor rsi, rdx
    rsi = v5559;

    // 0x141360f4f: mov rcx, rsi
    rcx = v5570;

    // 0x141360f56: mov r8, rsi
    r8 = v5570;

    // 0x141360f81: mov r11, rcx
    r11 = v5631;

    // 0x141360f92: mov r14, qword ptr [rbp - 0x68]
    r14 = v3384;

    // 0x141360f96: mov rsi, r14
    rsi = v5653;

    // 0x141360f99: xor rsi, rdx
    rsi = t127;

    // 0x141360f9c: imul rsi, rdx
    rsi = t128;

    // 0x141360fa0: mov rcx, rsi
    rcx = v5664;

    // 0x141360fa3: shr rcx, 0x3c
    rcx = t129;

    // 0x141360fa7: mov rax, rsi
    rax = v5664;

    // 0x141360faa: shr rax, 0x20
    rax = t130;

    // 0x141360fae: shr rax, cl
    rax = t131;

    // 0x141360fbb: mov r10, r14
    r10 = v5653;

    // 0x141360fbe: xor r10, r8
    r10 = t132;

    // 0x141360fc1: imul r10, r8
    r10 = t133;

    // 0x141360fc5: mov rcx, r10
    rcx = v5704;

    // 0x141360fc8: shr rcx, 0x3c
    rcx = t134;

    // 0x141360fcc: mov r9, r10
    r9 = v5704;

    // 0x141360fcf: shr r9, 0x20
    r9 = t135;

    // 0x141360fd3: shr r9, cl
    r9 = t136;

    // 0x141360fd6: xor rax, rsi
    rax = t137;

    // 0x141360fd9: imul rax, rdx
    rax = t138;

    // 0x141360fdd: xor r9, r10
    r9 = t139;

    // 0x141360fe0: imul r9, r8
    r9 = t140;

    // 0x141360fe4: xor rax, r9
    rax = t141;

    // 0x141360ff1: xor rdx, rax
    rdx = t142;

    // 0x141360ffe: mov rsi, r14
    rsi = v5653;

    // 0x141361001: xor rsi, rax
    rsi = t143;

    // 0x141361004: imul rsi, rax
    rsi = t144;

    // 0x141361008: mov rcx, rsi
    rcx = v5782;

    // 0x14136100b: shr rcx, 0x3c
    rcx = t145;

    // 0x14136100f: mov r8, rsi
    r8 = v5782;

    // 0x141361012: shr r8, 0x20
    r8 = t146;

    // 0x141361016: shr r8, cl
    r8 = t147;

    // 0x141361019: xor r8, rsi
    r8 = t148;

    // 0x14136101c: imul r8, rax
    r8 = t149;

    // 0x141361020: xor r8, r9
    r8 = t150;

    // 0x14136102d: xor rcx, r8
    rcx = t151;

    // 0x141361036: or rcx, rdx
    rcx = t152;

    // 0x141361039: sete al
    rax = t153;

    // 0x141361046: mov rsi, r14
    rsi = v5653;

    // 0x141361049: xor rsi, rdx
    rsi = t154;

    // 0x14136104c: imul rsi, rdx
    rsi = t155;

    // 0x141361050: mov rcx, rsi
    rcx = v5869;

    // 0x141361053: shr rcx, 0x3c
    rcx = t156;

    // 0x141361057: mov r8, rsi
    r8 = v5869;

    // 0x14136105a: shr r8, 0x20
    r8 = t157;

    // 0x14136105e: shr r8, cl
    r8 = t158;

    // 0x141361061: xor r8, rsi
    r8 = t159;

    // 0x141361064: imul r8, rdx
    r8 = t160;

    // 0x141361068: xor r8, r9
    r8 = t161;

    // 0x14136107d: sete cl
    rcx = t162;

    // 0x141361080: and ecx, eax
    rcx = t163;

    // 0x141361082: mov r10, rcx
    r10 = v5931;

    // 0x141361096: mov rsi, r14
    rsi = v5653;

    // 0x141361099: xor rsi, rax
    rsi = t164;

    // 0x14136109c: imul rsi, rax
    rsi = t165;

    // 0x1413610a0: mov rcx, rsi
    rcx = v5962;

    // 0x1413610a3: shr rcx, 0x3c
    rcx = t166;

    // 0x1413610a7: mov rdx, rsi
    rdx = v5962;

    // 0x1413610aa: shr rdx, 0x20
    rdx = t167;

    // 0x1413610ae: shr rdx, cl
    rdx = t168;

    // 0x1413610b1: xor rdx, rsi
    rdx = t169;

    // 0x1413610b4: imul rdx, rax
    rdx = t170;

    // 0x1413610b8: xor rdx, r9
    rdx = t171;

    // 0x1413610bb: sub rdx, rdi
    rdx = v6002;

    // 0x1413610c8: add rsi, rdx
    rsi = t172;

    // 0x1413610d5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2881;

    // 0x1413610d9: xor rdx, rax
    rdx = t173;

    // 0x1413610dc: imul rdx, rax
    rdx = t174;

    // 0x1413610e0: mov rcx, rdx
    rcx = v6038;

    // 0x1413610e3: shr rcx, 0x3c
    rcx = t175;

    // 0x1413610e7: mov r8, rdx
    r8 = v6038;

    // 0x1413610ea: shr r8, 0x20
    r8 = t176;

    // 0x1413610ee: shr r8, cl
    r8 = t177;

    // 0x1413610f1: xor r8, rdx
    r8 = t178;

    // 0x1413610f4: imul r8, rax
    r8 = t179;

    // 0x1413610f8: xor r8, qword ptr [rbp - 0x70]
    r8 = t180;

    // 0x1413610fc: imul rsi, r10
    rsi = t181;

    // 0x141361100: add rsi, rdi
    rsi = v6085;

    // 0x141361103: sub r8, rsi
    r8 = t182;

    // 0x141361110: add r13, r8
    r13 = t183;

    // 0x14136111d: mov r8, rbx
    r8 = v5313;

    // 0x141361120: xor r8, rax
    r8 = v6115;

    // 0x141361127: mov rcx, r8
    rcx = v6126;

    // 0x14136112e: mov rdi, r8
    rdi = v6126;

    // 0x141361138: imul r13, r15
    r13 = t184;

    // 0x14136113c: add r13, rsi
    r13 = t185;

    // 0x141361150: mov rsi, rbx
    rsi = v5313;

    // 0x141361153: mov r9, rbx
    r9 = v5313;

    // 0x141361156: xor rsi, rax
    rsi = v6178;

    // 0x14136115d: mov rcx, rsi
    rcx = v6191;

    // 0x141361164: mov r8, rsi
    r8 = v6191;

    // 0x141361178: mov r15, qword ptr [rbp - 8]
    r15 = v3839;

    // 0x14136118d: sub rsi, r13
    rsi = t186;

    // 0x1413611b3: mov r8, r9
    r8 = v6182;

    // 0x1413611b6: mov rdx, r9
    rdx = v6182;

    // 0x1413611b9: xor r8, rax
    r8 = v6293;

    // 0x1413611c0: mov rcx, r8
    rcx = v6306;

    // 0x1413611c7: mov r9, r8
    r9 = v6306;

    // 0x1413611fa: mov r9, rdx
    r9 = v6297;

    // 0x141361204: xor r9, r8
    r9 = v6379;

    // 0x14136120b: mov rcx, r9
    rcx = v6401;

    // 0x141361212: mov r10, r9
    r10 = v6401;

    // 0x14136123f: mov r10, rcx
    r10 = v6469;

    // 0x141361250: mov r8, rdx
    r8 = v6297;

    // 0x141361253: xor r8, rax
    r8 = v6489;

    // 0x14136125a: mov rcx, r8
    rcx = v6500;

    // 0x141361261: mov r9, r8
    r9 = v6500;

    // 0x141361279: mov rax, r9
    rax = v6540;

    // 0x14136127c: sub rax, r13
    rax = t187;

    // 0x14136127f: sub rax, rsi
    rax = v6560;

    // 0x14136128c: add rdi, rax
    rdi = t188;

    // 0x141361299: mov r8, qword ptr [rbp - 0x28]
    r8 = v4644;

    // 0x1413612a4: mov rcx, r8
    rcx = v6597;

    // 0x1413612ab: mov r9, r8
    r9 = v6597;

    // 0x1413612cc: mov r10, r9
    r10 = v6637;

    // 0x1413612cf: sub r10, r8
    r10 = v6661;

    // 0x1413612d2: sub r10, r13
    r10 = t189;

    // 0x1413612df: mov r12, qword ptr [rbp - 0x18]
    r12 = v4451;

    // 0x1413612e3: mov rbx, r12
    rbx = v6681;

    // 0x1413612e6: xor rbx, r11
    rbx = v6679;

    // 0x1413612ed: mov rcx, rbx
    rcx = v6692;

    // 0x1413612f4: mov rax, rbx
    rax = v6692;

    // 0x141361308: add r9, r10
    r9 = t190;

    // 0x14136131c: mov rbx, r12
    rbx = v6681;

    // 0x14136131f: xor rbx, r11
    rbx = v6742;

    // 0x141361326: mov rcx, rbx
    rcx = v6753;

    // 0x14136132d: mov r10, rbx
    r10 = v6753;

    // 0x14136133e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5043;

    // 0x14136136c: mov r11, r12
    r11 = v6681;

    // 0x14136136f: xor r11, rax
    r11 = v6843;

    // 0x141361376: mov rcx, r11
    rcx = v6854;

    // 0x14136137d: mov r14, r11
    r14 = v6854;

    // 0x1413613b0: mov r14, r12
    r14 = v6681;

    // 0x1413613b3: xor r14, r11
    r14 = v6927;

    // 0x1413613ba: mov rcx, r14
    rcx = v6938;

    // 0x1413613c1: mov r15, r14
    r15 = v6938;

    // 0x1413613f1: mov r14, r12
    r14 = v6681;

    // 0x1413613f4: xor r14, r11
    r14 = v7004;

    // 0x1413613fb: mov rcx, r14
    rcx = v7015;

    // 0x141361402: mov r15, r14
    r15 = v7015;

    // 0x141361410: mov rcx, rax
    rcx = v7051;

    // 0x14136141d: sub r15, r13
    r15 = t191;

    // 0x141361420: sub r15, rsi
    r15 = v7078;

    // 0x141361423: sub r15, rdi
    r15 = v7086;

    // 0x141361426: sub r15, r9
    r15 = v7094;

    // 0x141361433: add rax, r15
    rax = t192;

    // 0x141361436: add r13, qword ptr [rbp - 0xe0]
    r13 = t193;

    // 0x14136143d: add r13, r8
    r13 = v7120;

    // 0x141361440: add r13, r9
    r13 = v7128;

    // 0x14136144d: add rdx, r13
    rdx = t194;

    // 0x141361454: mov rbx, rcx
    rbx = v7058;

    // 0x14136145b: add rdx, rax
    rdx = v7146;

    // 0x14136146c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4462;

    // 0x141361483: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5631;

    // 0x141361487: or rdx, qword ptr [rbp - 0xd8]
    rdx = v5931;

    // 0x141361490: mov r9, rsi
    r9 = v7192;

    // 0x141361499: mov r14, qword ptr [rbp - 0x60]
    r14 = v5026;

    // 0x14136149d: mov rsi, r14
    rsi = v7239;

    // 0x1413614a3: mov r11, qword ptr [rbp - 0x78]
    r11 = v3343;

    // 0x1413614a7: lea rcx, [rdi + r11]
    rcx = t195;

    // 0x1413614ab: imul rcx, rdx
    rcx = t196;

    // 0x1413614af: add rsi, rdi
    rsi = v7203;

    // 0x1413614b2: sub rsi, rcx
    rsi = t197;

    // 0x1413614b5: mov r12, qword ptr [rbp - 0x48]
    r12 = v3201;

    // 0x1413614b9: imul rsi, r12
    rsi = t198;

    // 0x1413614ca: mov r15, r9
    r15 = v7222;

    // 0x1413614cd: add rax, rcx
    rax = t199;

    // 0x1413614d0: sub r8, rax
    r8 = t200;

    // 0x1413614d3: sub r8, rsi
    r8 = t201;

    // 0x1413614e0: add r9, r8
    r9 = t202;

    // 0x1413614ed: imul r8, r11
    r8 = t203;

    // 0x1413614f1: add r8, rdi
    r8 = t204;

    // 0x1413614f4: sub r8, rcx
    r8 = t205;

    // 0x1413614f7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6235;

    // 0x1413614ff: sub r8, rsi
    r8 = t206;

    // 0x141361502: sub r8, r9
    r8 = v7353;

    // 0x141361505: mov r11, qword ptr [rbp - 0x10]
    r11 = v6469;

    // 0x141361509: or r11, rbx
    r11 = v7158;

    // 0x14136150c: mov rcx, r11
    rcx = v7371;

    // 0x14136150f: mov r10, r11
    r10 = v7371;

    // 0x141361512: mov r11, qword ptr [rbp - 0x50]
    r11 = v6795;

    // 0x141361516: or rcx, r11
    rcx = v7382;

    // 0x14136151d: add rax, rsi
    rax = t207;

    // 0x141361520: add rax, r9
    rax = v7395;

    // 0x14136152d: add rsi, rax
    rsi = t208;

    // 0x141361530: add rsi, rcx
    rsi = v7413;

    // 0x141361537: mov rax, qword ptr [rbp - 0x90]
    rax = v3066;

    // 0x14136153e: or rax, qword ptr [rbp - 0x88]
    rax = t209;

    // 0x141361545: mov r9, qword ptr [rbp - 0x30]
    r9 = v2957;

    // 0x141361549: or r9, rax
    r9 = t210;

    // 0x14136154c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3356;

    // 0x141361553: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3312;

    // 0x141361557: sub rax, rcx
    rax = t211;

    // 0x14136155a: mov rsi, r10
    rsi = v7380;

    // 0x14136155d: or rsi, rdi
    rsi = v7347;

    // 0x141361567: mov r10, rdi
    r10 = v7347;

    // 0x14136156a: or r9, r11
    r9 = v7451;

    // 0x14136156d: or r9, rsi
    r9 = v7492;

    // 0x141361570: imul rax, r9
    rax = t212;

    // 0x141361574: add rax, rcx
    rax = t213;

    // 0x14136157e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3369;

    // 0x141361585: sub rax, rcx
    rax = t214;

    // 0x141361588: imul rax, r9
    rax = t215;

    // 0x14136158c: add rax, rcx
    rax = t216;

    // 0x141361596: mov rax, r14
    rax = v7239;

    // 0x1413615b4: and rdi, r11
    rdi = v7584;

    // 0x1413615c4: mov rax, r14
    rax = v7239;

    // 0x1413615d7: or r8, rax
    r8 = v7620;

    // 0x1413615da: mov rax, qword ptr [rbp - 0xb8]
    rax = v3410;

    // 0x1413615e1: sub rax, r8
    rax = v7665;

    // 0x1413615e4: imul rax, r9
    rax = t217;

    // 0x1413615e8: add rax, r8
    rax = v7675;

    // 0x141361609: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3423;

    // 0x141361628: add rdi, rax
    rdi = v7700;

    // 0x14136162b: mov rax, rcx
    rax = v7723;

    // 0x14136163f: mov r8, qword ptr [rbp - 0x18]
    r8 = v4451;

    // 0x141361643: mov r9, r8
    r9 = v7777;

    // 0x141361646: add r9, rax
    r9 = v7747;

    // 0x141361664: sub rax, r9
    rax = v7813;

    // 0x14136167f: sub r13, r9
    r13 = v7854;

    // 0x141361682: sub r13, rdx
    r13 = v7862;

    // 0x141361692: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4644;

    // 0x141361696: mov rdx, rdi
    rdx = v7888;

    // 0x1413616a0: mov rcx, rdx
    rcx = v7899;

    // 0x1413616a7: mov rsi, rdx
    rsi = v7899;

    // 0x1413616c9: mov rcx, rdi
    rcx = v7948;

    // 0x1413616d0: mov rax, rdi
    rax = v7948;

    // 0x141361701: mov rdx, r8
    rdx = v7777;

    // 0x141361810: mov rax, r13
    rax = v7878;

    // 0x141361842: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8080;

    // 0x14136187c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5193;

    // 0x141361883: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5241;

    // 0x14136188a: mov r9, qword ptr [rbp - 0x58]
    r9 = v5500;

    // 0x1413618a9: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1413618b0: mov rax, qword ptr [rbp - 8]
    rax = v7171;

    // 0x1413618b8: mov rax, qword ptr [rbp - 0x78]
    rax = v7421;

    // 0x1413618c1: mov rax, qword ptr [rbp - 0xa8]
    rax = v7510;

    // 0x1413618cd: mov rax, qword ptr [rbp - 0xb0]
    rax = v7543;

    // 0x141361911: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7679;

    // 0x14136193a: mov rax, qword ptr [rbp - 0x88]
    rax = v7747;

    // 0x141361941: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7789;

    // 0x141361948: sub rax, rdi
    rax = v8873;

    // 0x14136194b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7839;

    // 0x14136194f: sub rax, rdx
    rax = v8877;

    // 0x141361952: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8417;

    // 0x141361959: sub rax, rsi
    rax = v8887;

    // 0x14136195c: add rax, rcx
    rax = v8869;

    // 0x14136195f: mov rcx, rdi
    rcx = v8875;

    // 0x141361962: add rcx, qword ptr [rbp - 0x98]
    rcx = v7737;

    // 0x141361969: add rcx, rdx
    rcx = v8915;

    // 0x14136196c: mov rdx, rcx
    rdx = v8923;

    // 0x14136196f: sub r13, rsi
    r13 = v7878;

    // 0x141361972: add rdx, rsi
    rdx = v8931;

    // 0x141361975: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6795;

    // 0x14136197d: sub r13, rax
    r13 = v8933;

    // 0x141361980: add rdx, rax
    rdx = v8941;

    // 0x141361995: add rax, r13
    rax = v8981;

    // 0x1413619aa: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4462;

    // 0x1413619b4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3436;

    // 0x1413619bb: sub rax, rdx
    rax = t218;

    // 0x1413619c8: add rcx, rax
    rcx = t219;

    // 0x1413619cb: mov r11, qword ptr [rbp - 0x48]
    r11 = v3201;

    // 0x1413619cf: imul rcx, r11
    rcx = t220;

    // 0x1413619dd: imul rax, rdx
    rax = t221;

    // 0x1413619e1: add rdx, rcx
    rdx = t222;

    // 0x1413619e4: sub rax, rcx
    rax = t223;

    // 0x1413619e7: mov r15, qword ptr [rbp - 0x90]
    r15 = v7472;

    // 0x1413619ee: or r15, rsi
    r15 = v8949;

    // 0x1413619f1: mov r13, rsi
    r13 = v8949;

    // 0x1413619f8: add rax, rdx
    rax = v9047;

    // 0x141361a1a: mov r10, qword ptr [rbp - 0x100]
    r10 = v6297;

    // 0x141361a21: mov rdi, r10
    rdi = v9108;

    // 0x141361a24: xor rdi, rdx
    rdi = v9106;

    // 0x141361a2b: mov rcx, rdi
    rcx = v9119;

    // 0x141361a32: mov rsi, rdi
    rsi = v9119;

    // 0x141361a46: mov r9, r10
    r9 = v9108;

    // 0x141361a49: mov rbx, r10
    rbx = v9108;

    // 0x141361a4c: xor r9, r8
    r9 = v9148;

    // 0x141361a53: mov rcx, r9
    rcx = v9161;

    // 0x141361a5a: mov r10, r9
    r10 = v9161;

    // 0x141361aa0: mov rdx, rax
    rdx = v9099;

    // 0x141361aa6: mov r10, qword ptr [rbp - 0x40]
    r10 = v5631;

    // 0x141361aae: mov rsi, rdx
    rsi = v9254;

    // 0x141361ab1: sub rsi, rcx
    rsi = v9268;

    // 0x141361abe: mov r8, qword ptr [rbp - 0x148]
    r8 = v3449;

    // 0x141361ac5: add r8, rdi
    r8 = t224;

    // 0x141361ac8: add r8, rsi
    r8 = t225;

    // 0x141361acb: mov rsi, r8
    rsi = v9290;

    // 0x141361ace: mov r14, qword ptr [rbp - 0xd8]
    r14 = v5931;

    // 0x141361ad5: imul rsi, r14
    rsi = t226;

    // 0x141361ad9: sub rdx, rsi
    rdx = t227;

    // 0x141361adc: add rdx, rbx
    rdx = v9306;

    // 0x141361adf: sub rdx, rcx
    rdx = v9314;

    // 0x141361ae2: add rdx, rdi
    rdx = t228;

    // 0x141361ae5: imul rdx, r11
    rdx = t229;

    // 0x141361ae9: mov rdi, r11
    rdi = v9035;

    // 0x141361aec: sub r8, rsi
    r8 = t230;

    // 0x141361aef: sub r8, rdx
    r8 = t231;

    // 0x141361af6: add rcx, rax
    rcx = v9099;

    // 0x141361af9: add rcx, rsi
    rcx = t232;

    // 0x141361afc: add rcx, rdx
    rcx = t233;

    // 0x141361b09: add rax, rcx
    rax = t234;

    // 0x141361b0c: add rax, r8
    rax = v9390;

    // 0x141361b17: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3330;

    // 0x141361b1e: mov rcx, rsi
    rcx = v9417;

    // 0x141361b21: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5108;

    // 0x141361b43: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5065;

    // 0x141361b4a: sub rcx, rax
    rcx = v9453;

    // 0x141361b4d: mov r11, qword ptr [rbp - 0x38]
    r11 = v6235;

    // 0x141361b55: add rdx, rax
    rdx = v9421;

    // 0x141361b58: add rdx, rcx
    rdx = v9469;

    // 0x141361b5b: mov r8, rcx
    r8 = v9465;

    // 0x141361b6b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6469;

    // 0x141361b73: add rdx, rcx
    rdx = v9477;

    // 0x141361b76: mov r9, rdx
    r9 = v9503;

    // 0x141361b86: add rax, qword ptr [rbp - 0x138]
    rax = v5129;

    // 0x141361b8d: add rax, r8
    rax = v9523;

    // 0x141361b90: add rax, rcx
    rax = v9531;

    // 0x141361b97: add rax, rdx
    rax = v9539;

    // 0x141361ba2: mov r8, r11
    r8 = v9463;

    // 0x141361bac: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3397;

    // 0x141361bd9: sub rax, rcx
    rax = v9578;

    // 0x141361be9: add rsi, rax
    rsi = v9634;

    // 0x141361bec: add rsi, rcx
    rsi = v9646;

    // 0x141361c00: add rax, rdx
    rax = v9664;

    // 0x141361c31: add rcx, rdx
    rcx = v9707;

    // 0x141361c34: imul rcx, r14
    rcx = t235;

    // 0x141361c38: sub rdx, rcx
    rdx = t236;

    // 0x141361c45: add rsi, rdx
    rsi = t237;

    // 0x141361c48: imul rsi, rdi
    rsi = t238;

    // 0x141361c4c: sub rdx, rsi
    rdx = t239;

    // 0x141361c59: add rdi, rdx
    rdi = t240;

    // 0x141361c60: sub rdx, rdi
    rdx = v9743;

    // 0x141361c6d: add r8, rdx
    r8 = t241;

    // 0x141361c74: sub rdx, r8
    rdx = v9765;

    // 0x141361c81: add r9, rdx
    r9 = t242;

    // 0x141361c88: sub rdx, r9
    rdx = v9787;

    // 0x141361c95: add r10, rdx
    r10 = t243;

    // 0x141361c9d: add rax, r11
    rax = v9576;

    // 0x141361ca0: add rax, rcx
    rax = t244;

    // 0x141361ca3: add rax, rsi
    rax = t245;

    // 0x141361ca6: add rax, rdi
    rax = v9847;

    // 0x141361ca9: add rax, r8
    rax = v9855;

    // 0x141361cac: add rax, r9
    rax = v9863;

    // 0x141361caf: add rax, r10
    rax = v9871;

    // 0x141361cbc: add rcx, rax
    rcx = t246;

    // 0x141361cbf: add rcx, qword ptr [rbp - 8]
    rcx = t247;

    // 0x141361cca: pop rbp
    rbp = v2057;

    // 0x140470112: mov rsp, r12
    rsp = v8663;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8678;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8691;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8704;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8817;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8985;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9078;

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
    rdx = v9398;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9937;

    // 0x14014ff7b: mov rax, rcx
    rax = v9931;

    // 0x14014ff88: mov r10, rsi
    r10 = v10065;

    // 0x14014ff8b: imul r10, r8
    r10 = t248;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10073;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t249;

    // 0x14014ff96: mov rcx, r10
    rcx = v10073;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t250;

    // 0x14014ff9d: shr rbx, cl
    rbx = t251;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9987;

    // 0x14014ffa3: xor rbx, r10
    rbx = t252;

    // 0x14014ffa6: imul rbx, r8
    rbx = t253;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t254;

    // 0x14014ffad: shl rax, 0x30
    rax = t255;

    // 0x14014ffb1: or rax, r9
    rax = t256;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t257;

    // 0x14014ffc9: neg rcx
    rcx = t258;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t259;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t260;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t261;

    // 0x14014fff8: imul rdx, rbx
    rdx = t262;

    // 0x140150003: sub r9, rdx
    r9 = t263;

    // 0x140150006: mov rdx, rax
    rdx = v10129;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x1403bb8e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422054f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14220550a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14136069b: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413606ae: movzx ecx, byte ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t348;

    // 0x141360756: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2957;

    // 0x141360764: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v2881;

    // 0x14136078d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t356;
    *(uint8_t*)0x7fff001fedc6 = t357;
    *(uint8_t*)0x7fff001fedc5 = t358;
    *(uint8_t*)0x7fff001fedc4 = t359;
    *(uint8_t*)0x7fff001fedc3 = t360;
    *(uint8_t*)0x7fff001fedc2 = t361;
    *(uint8_t*)0x7fff001fedc1 = t362;
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x1413607a3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3066;

    // 0x1413607ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x1413607f3: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3170;

    // 0x141360802: and ecx, eax
    *(bytes<0>*)<sym> = t364;

    // 0x14136081b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xae80ad441d05f45a;

    // 0x141360861: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141360870: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v3312;

    // 0x141360878: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0xc8;
    *(uint8_t*)0x7fff001fed55 = 0x3e;
    *(uint8_t*)0x7fff001fed54 = 0x93;
    *(uint8_t*)0x7fff001fed53 = 0xd2;
    *(uint8_t*)0x7fff001fed52 = 0xdf;
    *(uint8_t*)0x7fff001fed51 = 0x8f;
    *(uint64_t*)0x7fff001fed50 = v3330;

    // 0x141360884: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v3343;

    // 0x14136088d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v3356;

    // 0x141360899: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3369;

    // 0x1413608ac: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v3384;

    // 0x1413608b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3397;

    // 0x1413608c5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t393;
    *(uint8_t*)0x7fff001fed7e = t394;
    *(uint8_t*)0x7fff001fed7d = t395;
    *(uint8_t*)0x7fff001fed7c = t396;
    *(uint8_t*)0x7fff001fed7b = t397;
    *(uint8_t*)0x7fff001fed7a = t398;
    *(uint8_t*)0x7fff001fed79 = t399;
    *(uint64_t*)0x7fff001fed78 = v3410;

    // 0x1413608d3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3423;

    // 0x1413608e1: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t400;
    *(uint8_t*)0x7fff001fecf6 = t401;
    *(uint8_t*)0x7fff001fecf5 = t402;
    *(uint8_t*)0x7fff001fecf4 = t403;
    *(uint8_t*)0x7fff001fecf3 = t404;
    *(uint8_t*)0x7fff001fecf2 = t405;
    *(uint8_t*)0x7fff001fecf1 = t406;
    *(uint64_t*)0x7fff001fecf0 = v3436;

    // 0x1413608ef: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t407;
    *(uint8_t*)0x7fff001fecee = t408;
    *(uint8_t*)0x7fff001feced = t409;
    *(uint8_t*)0x7fff001fecec = t410;
    *(uint8_t*)0x7fff001feceb = t411;
    *(uint8_t*)0x7fff001fecea = t412;
    *(uint8_t*)0x7fff001fece9 = t413;
    *(uint64_t*)0x7fff001fece8 = v3449;

    // 0x141360900: mov word ptr [rax + r8], dx
    *(uint8_t*)0x7fff001fed49 = t406;
    *(uint8_t*)0x7fff001fed48 = t414;
    *(uint16_t*)0x7fff001fed48 = t415;

    // 0x141360947: movzx eax, word ptr [rdx + rax]
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x141360989: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0x7fff001fed49 = t406;
    *(uint8_t*)0x7fff001fed48 = t414;
    *(uint16_t*)0x7fff001fed48 = v3542;

    // 0x1413609ac: cmp rdx, rax
    *(bytes<0>*)<sym> = t417;

    // 0x1413609af: mov esi, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1413609b1: adc esi, 0
    *(bytes<0>*)<sym> = t419;

    // 0x1413609e6: cmp rdx, rax
    *(bytes<0>*)<sym> = t420;

    // 0x1413609e9: adc edi, 0
    *(bytes<0>*)<sym> = t421;

    // 0x1413609f9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t422;
    *(uint8_t*)0x7fff001fedee = t423;
    *(uint8_t*)0x7fff001feded = t424;
    *(uint8_t*)0x7fff001fedec = t425;
    *(uint8_t*)0x7fff001fedeb = t426;
    *(uint8_t*)0x7fff001fedea = t427;
    *(uint8_t*)0x7fff001fede9 = t428;
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x141360a07: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3706;

    // 0x141360a2e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3843;

    // 0x141360a3f: mov eax, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x141360a45: mov r14d, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x141360a48: lea edx, [rbx + rbx]
    *(bytes<0>*)<sym> = t430;

    // 0x141360a63: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3839;

    // 0x141360a7b: cmp dl, sil
    *(bytes<0>*)<sym> = t431;

    // 0x141360a94: movzx r14d, r14b
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x141360aad: and eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x141360aaf: and ebx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x141360ab7: cmp r10w, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141360abf: cmp r10w, si
    *(bytes<0>*)<sym> = 0x1f;

    // 0x141360acc: cmp r14w, ax
    *(bytes<0>*)<sym> = t435;

    // 0x141360ad4: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141360ad7: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t436;

    // 0x141360ae2: mov r14d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x141360ae5: shl r14d, 0xa
    *(bytes<0>*)<sym> = t438;

    // 0x141360ae9: or r14d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141360aee: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141360af6: test r15w, r15w
    *(bytes<0>*)<sym> = t440;

    // 0x141360afd: and edx, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x141360b04: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141360b0b: mov eax, edx
    *(bytes<0>*)<sym> = t442;

    // 0x141360b0d: shl eax, 0x14
    *(bytes<0>*)<sym> = t443;

    // 0x141360b10: and r14d, 0xfffff
    *(bytes<0>*)<sym> = t444;

    // 0x141360b17: or r14d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x141360b24: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141360b2a: movzx eax, r10b
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x141360b2e: shl eax, 0x1e
    *(bytes<0>*)<sym> = t448;

    // 0x141360b31: and r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t449;

    // 0x141360b38: or r14d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141360b3b: mov dword ptr [r8 + rdi], r14d
    *(uint8_t*)0x7fff001ff043 = t451;
    *(uint8_t*)0x7fff001ff042 = t452;
    *(uint8_t*)0x7fff001ff041 = t453;
    *(uint8_t*)0x7fff001ff040 = t454;
    *(uint32_t*)0x7fff001ff040 = v4361;

    // 0x141360bcd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x69;
    *(uint8_t*)0x7fff001fed96 = 0xaf;
    *(uint8_t*)0x7fff001fed95 = 0x18;
    *(uint8_t*)0x7fff001fed94 = 0x73;
    *(uint8_t*)0x7fff001fed93 = 0xb4;
    *(uint8_t*)0x7fff001fed92 = 0x55;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v4462;

    // 0x141360bd7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x141360bfb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4451;

    // 0x141360c98: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4754;

    // 0x141360cb6: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4644;

    // 0x141360d50: mov dword ptr [rsi + r9], ecx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint32_t*)0x7fff001ff04c = 0x0;

    // 0x141360d69: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe7d151bfef1c8dc5;

    // 0x141360d70: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5026;

    // 0x141360d81: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5043;

    // 0x141360d92: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x98;
    *(uint8_t*)0x7fff001fed06 = 0x5d;
    *(uint8_t*)0x7fff001fed05 = 0x59;
    *(uint8_t*)0x7fff001fed04 = 0x86;
    *(uint8_t*)0x7fff001fed03 = 0x62;
    *(uint8_t*)0x7fff001fed02 = 0x5;
    *(uint8_t*)0x7fff001fed01 = 0x1e;
    *(uint64_t*)0x7fff001fed00 = v5065;

    // 0x141360db2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x1f;
    *(uint8_t*)0x7fff001fed0e = 0x1c;
    *(uint8_t*)0x7fff001fed0d = 0xf3;
    *(uint8_t*)0x7fff001fed0c = 0xa7;
    *(uint8_t*)0x7fff001fed0b = 0x84;
    *(uint8_t*)0x7fff001fed0a = 0x13;
    *(uint8_t*)0x7fff001fed09 = 0x6d;
    *(uint64_t*)0x7fff001fed08 = v5108;

    // 0x141360dce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x32;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v5129;

    // 0x141360e0c: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t455;
    *(uint8_t*)0x7fff001fed26 = t456;
    *(uint8_t*)0x7fff001fed25 = t457;
    *(uint8_t*)0x7fff001fed24 = t458;
    *(uint8_t*)0x7fff001fed23 = t459;
    *(uint8_t*)0x7fff001fed22 = t460;
    *(uint8_t*)0x7fff001fed21 = t461;
    *(uint64_t*)0x7fff001fed20 = v5193;

    // 0x141360e37: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5241;

    // 0x141360f18: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5500;

    // 0x141360f1f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x2f;
    *(uint8_t*)0x7fff001fed1e = 0xcb;
    *(uint8_t*)0x7fff001fed1d = 0x84;
    *(uint8_t*)0x7fff001fed1c = 0x9;
    *(uint8_t*)0x7fff001fed1b = 0xc8;
    *(uint8_t*)0x7fff001fed1a = 0xb4;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v5515;

    // 0x141360f74: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6519826d48713557;

    // 0x141360f84: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5631;

    // 0x141361075: cmp r8, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x141361080: and ecx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x141361085: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t464;
    *(uint8_t*)0x7fff001fed5e = t465;
    *(uint8_t*)0x7fff001fed5d = t466;
    *(uint8_t*)0x7fff001fed5c = t467;
    *(uint8_t*)0x7fff001fed5b = t468;
    *(uint8_t*)0x7fff001fed5a = t469;
    *(uint8_t*)0x7fff001fed59 = t470;
    *(uint64_t*)0x7fff001fed58 = v5931;

    // 0x14136117f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6235;

    // 0x1413611a3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xae8534e7361153ce;

    // 0x1413611ea: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa0f23ae08b2df4a4;

    // 0x1413611fd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6297;

    // 0x141361230: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe642882c9b631e80;

    // 0x141361242: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6469;

    // 0x141361275: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xc;
    *(uint8_t*)0x7fff001fedc6 = 0xcd;
    *(uint8_t*)0x7fff001fedc5 = 0x46;
    *(uint8_t*)0x7fff001fedc4 = 0x27;
    *(uint8_t*)0x7fff001fedc3 = 0xdd;
    *(uint8_t*)0x7fff001fedc2 = 0xdf;
    *(uint8_t*)0x7fff001fedc1 = 0x69;
    *(uint64_t*)0x7fff001fedc0 = v6540;

    // 0x1413612c0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xd0;
    *(uint8_t*)0x7fff001fedce = 0xc3;
    *(uint8_t*)0x7fff001fedcd = 0xaa;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0x87;
    *(uint8_t*)0x7fff001fedca = 0xe5;
    *(uint8_t*)0x7fff001fedc9 = 0x41;
    *(uint64_t*)0x7fff001fedc8 = v6637;

    // 0x141361345: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6795;

    // 0x14136135c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x19a201b12d5baf49;

    // 0x1413613a0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31ceecadb0771a2a;

    // 0x1413613e1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x816d122f477b7e20;

    // 0x141361457: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7058;

    // 0x14136145e: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t471;
    *(uint8_t*)0x7fff001fee2e = t472;
    *(uint8_t*)0x7fff001fee2d = t473;
    *(uint8_t*)0x7fff001fee2c = t474;
    *(uint8_t*)0x7fff001fee2b = t475;
    *(uint8_t*)0x7fff001fee2a = t476;
    *(uint8_t*)0x7fff001fee29 = t477;
    *(uint64_t*)0x7fff001fee28 = v7171;

    // 0x141361533: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t478;
    *(uint8_t*)0x7fff001fedbe = t479;
    *(uint8_t*)0x7fff001fedbd = t480;
    *(uint8_t*)0x7fff001fedbc = t481;
    *(uint8_t*)0x7fff001fedbb = t482;
    *(uint8_t*)0x7fff001fedba = t483;
    *(uint8_t*)0x7fff001fedb9 = t484;
    *(uint64_t*)0x7fff001fedb8 = v7421;

    // 0x141361560: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7472;

    // 0x141361577: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t485;
    *(uint8_t*)0x7fff001fed8e = t486;
    *(uint8_t*)0x7fff001fed8d = t487;
    *(uint8_t*)0x7fff001fed8c = t488;
    *(uint8_t*)0x7fff001fed8b = t489;
    *(uint8_t*)0x7fff001fed8a = t490;
    *(uint8_t*)0x7fff001fed89 = t491;
    *(uint64_t*)0x7fff001fed88 = v7510;

    // 0x14136158f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t492;
    *(uint8_t*)0x7fff001fed86 = t493;
    *(uint8_t*)0x7fff001fed85 = t494;
    *(uint8_t*)0x7fff001fed84 = t495;
    *(uint8_t*)0x7fff001fed83 = t496;
    *(uint8_t*)0x7fff001fed82 = t497;
    *(uint8_t*)0x7fff001fed81 = t498;
    *(uint64_t*)0x7fff001fed80 = v7543;

    // 0x1413615ba: cmp rdi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413615ca: cmp rdi, rax
    *(bytes<0>*)<sym> = v7586;

    // 0x1413615eb: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t499;
    *(uint8_t*)0x7fff001fed7e = t500;
    *(uint8_t*)0x7fff001fed7d = t501;
    *(uint8_t*)0x7fff001fed7c = t502;
    *(uint8_t*)0x7fff001fed7b = t503;
    *(uint8_t*)0x7fff001fed7a = t504;
    *(uint8_t*)0x7fff001fed79 = t505;
    *(uint64_t*)0x7fff001fed78 = v7679;

    // 0x141361631: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7747;

    // 0x141361638: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x27;
    *(uint8_t*)0x7fff001fed9e = 0xbe;
    *(uint8_t*)0x7fff001fed9d = 0xcb;
    *(uint8_t*)0x7fff001fed9c = 0x98;
    *(uint8_t*)0x7fff001fed9b = 0xed;
    *(uint8_t*)0x7fff001fed9a = 0x5;
    *(uint8_t*)0x7fff001fed99 = 0x71;
    *(uint64_t*)0x7fff001fed98 = v7737;

    // 0x14136164d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7789;

    // 0x141361678: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7839;

    // 0x141361747: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x90;
    *(uint8_t*)0x7fff001fee06 = 0x8b;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0x82;
    *(uint8_t*)0x7fff001fee03 = 0x59;
    *(uint8_t*)0x7fff001fee02 = 0x62;
    *(uint8_t*)0x7fff001fee01 = 0xaf;
    *(uint64_t*)0x7fff001fee00 = v8080;

    // 0x14136176e: mov dword ptr [rbp - 0x28], r12d
    *(uint8_t*)0x7fff001fee0b = 0xed;
    *(uint8_t*)0x7fff001fee0a = 0x24;
    *(uint8_t*)0x7fff001fee09 = 0xd0;
    *(uint32_t*)0x7fff001fee08 = 0xed24d05d;

    // 0x14136177b: mov dword ptr [rbp - 0xd0], r12d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x10;
    *(uint8_t*)0x7fff001fed60 = 0x5d;
    *(uint32_t*)0x7fff001fed60 = 0x105d;

    // 0x141361785: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x3;
    *(uint8_t*)0x7fff001fedd2 = 0x4;
    *(uint8_t*)0x7fff001fedd1 = 0x55;
    *(uint32_t*)0x7fff001fedd0 = 0x3045587;

    // 0x1413617b2: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x96;
    *(uint8_t*)0x7fff001fed65 = 0x95;
    *(uint8_t*)0x7fff001fed64 = 0x87;
    *(uint32_t*)0x7fff001fed64 = 0x969587;

    // 0x1413617ba: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x1;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0x15;
    *(uint8_t*)0x7fff001fed6c = 0x87;
    *(uint32_t*)0x7fff001fed6c = 0x15f1587;

    // 0x1413617ca: mov dword ptr [rbp - 0xc8], r8d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint8_t*)0x7fff001fed68 = 0x4a;
    *(uint32_t*)0x7fff001fed68 = 0x324a;

    // 0x141361818: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8417;

    // 0x14136182a: and dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0xd;
    *(uint8_t*)0x7fff001fee1a = 0x24;
    *(uint8_t*)0x7fff001fee19 = 0xd0;
    *(uint32_t*)0x7fff001fee18 = 0xd24d05d;

    // 0x141361834: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfc8a0000;

    // 0x141361839: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x1c30000;

    // 0x141361868: cmp dword ptr [rbp - 0x60], esi
    *(bytes<0>*)<sym> = 0x26dc000;

    // 0x141361873: cmp esi, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = 0xff378000;

    // 0x14136188e: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8598;

    // 0x1413618a0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413618a7: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413618b4: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v8665;

    // 0x1413618bc: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v8678;

    // 0x1413618c8: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v8691;

    // 0x1413618d4: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t527;
    *(uint8_t*)0x7fff001fee8e = t528;
    *(uint8_t*)0x7fff001fee8d = t529;
    *(uint8_t*)0x7fff001fee8c = t530;
    *(uint8_t*)0x7fff001fee8b = t531;
    *(uint8_t*)0x7fff001fee8a = t532;
    *(uint8_t*)0x7fff001fee89 = t533;
    *(uint64_t*)0x7fff001fee88 = v8704;

    // 0x14136190b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x12db2fa3;

    // 0x141361918: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v8817;

    // 0x141361998: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8985;

    // 0x1413619fb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v9078;

    // 0x141361b0f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
    *(uint64_t*)0x7fff001fefb0 = v9398;

    // 0x141361b9a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9551;

    // 0x141361c03: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9676;

    // 0x140470115: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x14047011a;

    // 0x140470122: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x140470126;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t555;
    *(uint8_t*)0x7fff001feff6 = t556;
    *(uint8_t*)0x7fff001feff5 = t557;
    *(uint8_t*)0x7fff001feff4 = t558;
    *(uint8_t*)0x7fff001feff3 = t559;
    *(uint8_t*)0x7fff001feff2 = t560;
    *(uint8_t*)0x7fff001feff1 = t561;
    *(uint64_t*)0x7fff001feff0 = v9943;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t562;
    *(uint8_t*)0x7fff001fefee = t563;
    *(uint8_t*)0x7fff001fefed = t564;
    *(uint8_t*)0x7fff001fefec = t565;
    *(uint8_t*)0x7fff001fefeb = t566;
    *(uint8_t*)0x7fff001fefea = t567;
    *(uint8_t*)0x7fff001fefe9 = t568;
    *(uint64_t*)0x7fff001fefe8 = v9951;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t569;
    *(uint8_t*)0x7fff001fefe6 = t570;
    *(uint8_t*)0x7fff001fefe5 = t571;
    *(uint8_t*)0x7fff001fefe4 = t572;
    *(uint8_t*)0x7fff001fefe3 = t573;
    *(uint8_t*)0x7fff001fefe2 = t574;
    *(uint8_t*)0x7fff001fefe1 = t575;
    *(uint64_t*)0x7fff001fefe0 = v9983;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v9981;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108092a56730b98c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x108092a56730b98e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x108092a56730b990: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x108092a56730b992: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x108092a56730b994: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x108092a56730b996: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x108092a56730b998: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x108092a56730b99a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x108092a56730b99c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x108092a56730b99e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x108092a56730b9a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x108092a56730b9a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x108092a56730b9a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x108092a56730b9a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x108092a56730b9a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x108092a56730b9aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x108092a56730b9ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x108092a56730b9ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108092a56730b9b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108092a56730b9b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108092a56730b9b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108092a56730b9b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108092a56730b9b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108092a56730b9ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108092a56730b9bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x108092a56730b9be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x108092a56730b9c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x108092a56730b9c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x108092a56730b9c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x108092a56730b9c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x108092a56730b9c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x108092a56730b9ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x108092a56730b9cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x108092a56730b9ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x108092a56730b9d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x108092a56730b9d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x108092a56730b9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x108092a56730b9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x108092a56730b9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x108092a56730b9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x108092a56730b9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;
```
