# Devirtualized pseudocode — chain driver_1403b1221

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b1221` |
| seed | `0x35d1b97b800f63f7` |
| insns_emulated | `3329` |
| expected_insns | `915` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1260` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 864 |
| raw mem_writes | 5827 |
| stmts after lifting | 2071 |
| constant-only writes before fold | 925 |
| constant-only writes after fold  | 925 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 455 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1403356e8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1262
```

## CSE common sub-expressions

```
    t1 = (v2965 ^ v2963)
    t2 = (v2967 * v2963)
    t3 = (v2978 >> 0x3c)
    t4 = (v2987 >> 0x20)
    t5 = (v2989 >> (zext<64>(extract<7:0>(v2980)) & 0x3f))
    t6 = (v2996 ^ v2974)
    t7 = (v2794 ^ v3010)
    t8 = (v3014 * v3010)
    t9 = (v3025 >> 0x3c)
   t10 = (v3034 >> 0x20)
   t11 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t12 = (v3003 * v2963)
   t13 = (v3043 ^ v3021)
   t14 = (v3054 * v3010)
   t15 = (v3050 ^ v3061)
   t16 = (v3076 ^ v3074)
   t17 = (v3089 * v3074)
   t18 = (v3100 >> 0x3c)
   t19 = (v3109 >> 0x20)
   t20 = (v3111 >> (zext<64>(extract<7:0>(v3102)) & 0x3f))
   t21 = (v3125 ^ v3065)
   t22 = (v3118 ^ v3096)
   t23 = (v3145 * v3074)
   t24 = (v3152 ^ v3072)
   t25 = (v3176 ^ v3156)
   t26 = (v3227 | v3178)
   t27 = concat(extract<63:8>(v3072), ((v3234 == 1) ? 0x1 : 0x0))
   t28 = (v3240 ^ v3238)
   t29 = (v3242 * v3238)
   t30 = (v3253 >> 0x3c)
   t31 = (v3262 >> 0x20)
   t32 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t33 = (v3271 ^ v3249)
   t34 = (v3278 * v3238)
   t35 = concat(0x0, (0x1 & ((v3234 == 1) ? 0x1 : 0x0)))
   t36 = (v3285 ^ v3163)
   t37 = (v3305 ^ v3298)
   t38 = concat(0x0, ((v3312 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3330)
   t40 = zext<?>(v3333)
   t41 = (v3686 ^ v3684)
   t42 = (v3688 * v3684)
   t43 = (v3699 >> 0x3c)
   t44 = (v3708 >> 0x20)
   t45 = (v3710 >> (zext<64>(extract<7:0>(v3701)) & 0x3f))
   t46 = (v3726 ^ v3724)
   t47 = (v3728 * v3724)
   t48 = (v3739 >> 0x3c)
   t49 = (v3748 >> 0x20)
   t50 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t51 = (v3717 ^ v3695)
   t52 = (v3764 * v3684)
   t53 = (v3757 ^ v3735)
   t54 = (v3775 * v3724)
   t55 = (v3782 ^ v3771)
   t56 = (v3793 ^ v3786)
   t57 = (v3815 ^ v3802)
   t58 = (v3817 * v3802)
   t59 = (v3828 >> 0x3c)
   t60 = (v3837 >> 0x20)
   t61 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t62 = (v3846 ^ v3824)
   t63 = (v3853 * v3802)
   t64 = (v3860 ^ v3771)
   t65 = (v3882 ^ v3864)
   t66 = (v3682 ^ v3891)
   t67 = (v3893 * v3891)
   t68 = (v3904 >> 0x3c)
   t69 = (v3913 >> 0x20)
   t70 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t71 = (v3884 | v3795)
   t72 = (v3922 ^ v3900)
   t73 = (v3936 * v3891)
   t74 = (v3943 ^ v3771)
   t75 = (v3954 ^ v3947)
   t76 = (v3956 | v3929)
   t77 = concat(0x0, ((v3979 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v3985)
   t79 = (v4050 | v3334)
   t80 = (v4077 | v4059)
   t81 = (v4091 * v4084)
   t82 = (v4108 + v4093)
   t83 = (v4129 * v4084)
   t84 = (v4135 + v4131)
   t85 = (v4610 * 0x600000000400)
   t86 = (v4642 * v2057)
   t87 = (v4527 & v4668)
   t88 = (v4686 >> 0x27)
   t89 = (v4684 >> 0x26)
   t90 = zext<?>(v4789)
   t91 = (v4529 & v4668)
   t92 = (v4821 << 0x27)
   t93 = (v4829 | v4806)
   t94 = (v4836 + v4875)
   t95 = (v4932 & v4906)
   t96 = (v4941 >> 0x1a)
   t97 = (v4954 & v4906)
   t98 = (v4982 >> 0x34)
   t99 = (v5093 & v5166)
  t100 = (v5184 >> 0x29)
  t101 = (v5074 >> 0x28)
  t102 = zext<?>(v5287)
  t103 = (v5095 & v5166)
  t104 = (v5319 << 0x29)
  t105 = (v5327 | v5304)
  t106 = (v4875 + v5334)
  t107 = (v5352 - v5360)
  t108 = (v5360 + v4854)
  t109 = (v5382 + v5374)
  t110 = (v5384 + v5370)
  t111 = (v5404 ^ v5400)
  t112 = (v5406 * v5400)
  t113 = (v5417 >> 0x3c)
  t114 = (v5426 >> 0x20)
  t115 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
  t116 = (v5444 ^ v5442)
  t117 = (v5448 * v5442)
  t118 = (v5459 >> 0x3c)
  t119 = (v5468 >> 0x20)
  t120 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t121 = (v5435 ^ v5413)
  t122 = (v5484 * v5400)
  t123 = (v5477 ^ v5455)
  t124 = (v5495 * v5442)
  t125 = (v5508 ^ v5506)
  t126 = (v5510 * v5506)
  t127 = (v5521 >> 0x3c)
  t128 = (v5530 >> 0x20)
  t129 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t130 = (v5539 ^ v5517)
  t131 = (v5546 * v5506)
  t132 = (v5553 ^ v5491)
  t133 = (v5566 ^ v5564)
  t134 = (v5568 * v5564)
  t135 = (v5579 >> 0x3c)
  t136 = (v5588 >> 0x20)
  t137 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
  t138 = (v5604 ^ v5557)
  t139 = (v5597 ^ v5575)
  t140 = (v5613 * v5564)
  t141 = (v5620 ^ v5491)
  t142 = (v5631 ^ v5624)
  t143 = (v5502 ^ v5491)
  t144 = (v5658 + v5640)
  t145 = (v5633 | v5606)
  t146 = concat(0x0, ((v5680 == 1) ? 0x1 : 0x0))
  t147 = (v5686 ^ v5684)
  t148 = (v5690 * v5684)
  t149 = (v5701 >> 0x3c)
  t150 = (v5710 >> 0x20)
  t151 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
  t152 = (v5719 ^ v5697)
  t153 = (v5726 * v5684)
  t154 = (v5733 ^ v5491)
  t155 = concat(0x0, ((v5759 == 1) ? 0x1 : 0x0))
  t156 = (v5688 ^ v5855)
  t157 = (v5857 * v5855)
  t158 = (v5868 >> 0x3c)
  t159 = (v5877 >> 0x20)
  t160 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
  t161 = zext<?>(v5908)
  t162 = (v5886 ^ v5864)
  t163 = (v5916 * v5855)
  t164 = (v5923 ^ v3072)
  t165 = (v5660 * v5909)
  t166 = (v5953 - v5947)
  t167 = (v5963 + v5947)
  t168 = (v5934 - v5967)
  t169 = (v5983 + v5975)
  t170 = (v5985 * v3334)
  t171 = (v5993 + v5967)
  t172 = (v6063 - v5997)
  t173 = (v6077 - v5997)
  t174 = (v6079 - v6073)
  t175 = (v6097 ^ v6095)
  t176 = (v6099 * v6095)
  t177 = (v6110 >> 0x3c)
  t178 = (v6119 >> 0x20)
  t179 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
  t180 = (v6135 + v6087)
  t181 = (v6128 ^ v6106)
  t182 = (v6145 * v6095)
  t183 = (v6152 ^ v3771)
  t184 = (v6169 + v5997)
  t185 = (v6179 - v5997)
  t186 = (v6181 - v6073)
  t187 = (v6205 - v6171)
  t188 = (v6197 - v6215)
  t189 = (v6227 + v6219)
  t190 = (v6171 + v5763)
  t191 = (v6237 + v6215)
  t192 = (v6253 + v6245)
  t193 = (v6229 * v6263)
  t194 = (v6255 + v6265)
  t195 = (v6337 * v6316)
  t196 = (v6362 - v6339)
  t197 = (v6378 + v6370)
  t198 = (v6388 | v3209)
  t199 = (v6380 * v6390)
  t200 = (v6339 + v6397)
  t201 = (v6316 - v6401)
  t202 = (v6428 - v6339)
  t203 = (v6436 - v6397)
  t204 = (v6444 - v6461)
  t205 = (v6473 + v6465)
  t206 = (v6403 + v6461)
  t207 = (v6411 - v6461)
  t208 = (v6483 + v6499)
  t209 = (v6491 - v6499)
  t210 = (v6511 * v6263)
  t211 = (v6519 + v6503)
  t212 = (v6531 - v6533)
  t213 = (v6543 | v6324)
  t214 = (v6535 * v6545)
  t215 = (v6552 + v6533)
  t216 = (v6575 - v6568)
  t217 = (v6585 + v6577)
  t218 = (v6595 | v3178)
  t219 = concat(extract<63:8>(v6577), 0x0)
  t220 = (v6597 | v3127)
  t221 = concat(extract<63:8>(v6661), ((v6622 == 0) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v6661), (((v6622 == 0) ? 0x1 : 0x0) & 0x44))
  t223 = (v6690 | v4059)
  t224 = zext<?>(v6700)
  t225 = (v6692 | v6701)
  t226 = (v6703 * v6587)
  t227 = (v6716 + v6710)
  t228 = (v6768 & v6766)
  t229 = (v6756 & v6766)
  t230 = (v6745 >> 0x26)
  t231 = zext<?>(v6800)
  t232 = zext<?>(v6816)
  t233 = zext<?>(v6840)
  t234 = (v6841 << 0x26)
  t235 = (v6863 - v6856)
  t236 = (v6865 * v6545)
  t237 = (v6873 + v6856)
  t238 = (v6701 | v6452)
  t239 = -(v6905)
  t240 = (v6896 * v6907)
  t241 = (v6919 - v6905)
  t242 = (v6905 + v6915)
  t243 = (v6921 - v6915)
  t244 = (v6907 - v6915)
  t245 = (v6929 + v6955)
  t246 = (v6945 - v6955)
  t247 = (v6967 * v6975)
  t248 = (v6977 + v6959)
  t249 = (v7017 * v6545)
  t250 = (v7050 + v7048)
  t251 = (v7060 - v7052)
  t252 = (v7062 * v7072)
  t253 = (v7074 + v7070)
  t254 = (v7088 | v7086)
  t255 = (v7097 - v7078)
  t256 = (v7099 * v7090)
  t257 = (v7111 + v7078)
  t258 = (v7113 + v7107)
  t259 = (v7140 - v7142)
  t260 = (v7152 + v7142)
  t261 = (v6056 - v7156)
  t262 = (v7172 + v7164)
  t263 = (v6156 - v7156)
  t264 = (v7202 + v7194)
  t265 = (v7156 + v7048)
  t266 = (v7204 * v6975)
  t267 = (v7234 + v7226)
  t268 = (v7236 + v7220)
  t269 = (v7263 * v7265)
  t270 = (v7271 * v7265)
  t271 = (v7277 + v7273)
  t272 = (v7273 - v7287)
  t273 = (v7299 + v7291)
  t274 = (v7301 * v7072)
  t275 = (v7291 - v7309)
  t276 = (v7313 + v7321)
  t277 = (v7313 - v7325)
  t278 = (v7337 + v7329)
  t279 = (v7329 - v7347)
  t280 = (v7351 + v7321)
  t281 = (v7359 * v7224)
  t282 = (v7267 + v2792)
  t283 = (v7371 + v7287)
  t284 = (v7379 + v7309)
  t285 = (v7387 + v7325)
  t286 = (v7395 + v7347)
  t287 = (v7403 + v7367)
  t288 = (v7419 + v7411)
  t289 = (v7421 + v6269)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v3012)
  t375 = extract<55:48>(v3012)
  t376 = extract<47:40>(v3012)
  t377 = extract<39:32>(v3012)
  t378 = extract<31:24>(v3012)
  t379 = extract<23:16>(v3012)
  t380 = extract<15:8>(v3012)
  t381 = extract<63:56>(v3127)
  t382 = extract<55:48>(v3127)
  t383 = extract<47:40>(v3127)
  t384 = extract<39:32>(v3127)
  t385 = extract<31:24>(v3127)
  t386 = extract<23:16>(v3127)
  t387 = extract<15:8>(v3127)
  t388 = extract<63:56>(v3072)
  t389 = extract<55:48>(v3072)
  t390 = extract<47:40>(v3072)
  t391 = extract<39:32>(v3072)
  t392 = extract<31:24>(v3072)
  t393 = extract<23:16>(v3072)
  t394 = extract<15:8>(v3072)
  t395 = extract<63:56>(v3178)
  t396 = extract<55:48>(v3178)
  t397 = extract<47:40>(v3178)
  t398 = extract<39:32>(v3178)
  t399 = extract<31:24>(v3178)
  t400 = extract<23:16>(v3178)
  t401 = extract<15:8>(v3178)
  t402 = extract<63:56>(v3307)
  t403 = extract<55:48>(v3307)
  t404 = extract<47:40>(v3307)
  t405 = extract<39:32>(v3307)
  t406 = extract<31:24>(v3307)
  t407 = extract<23:16>(v3307)
  t408 = extract<15:8>(v3307)
  t409 = (0x1 & ((v3234 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v3329)
  t411 = (extract<31:0>(v3327) & v3330)
  t412 = extract<63:56>(v3334)
  t413 = extract<55:48>(v3334)
  t414 = extract<47:40>(v3334)
  t415 = extract<39:32>(v3334)
  t416 = extract<31:24>(v3333)
  t417 = extract<23:16>(v3333)
  t418 = extract<15:8>(v3333)
  t419 = extract<63:56>(v3682)
  t420 = extract<55:48>(v3682)
  t421 = extract<47:40>(v3682)
  t422 = extract<39:32>(v3682)
  t423 = extract<31:24>(v3682)
  t424 = extract<23:16>(v3682)
  t425 = extract<15:8>(v3682)
  t426 = extract<63:56>(v3771)
  t427 = extract<55:48>(v3771)
  t428 = extract<47:40>(v3771)
  t429 = extract<39:32>(v3771)
  t430 = extract<31:24>(v3771)
  t431 = extract<23:16>(v3771)
  t432 = extract<15:8>(v3771)
  t433 = (extract<31:0>(v3983) & 0x1)
  t434 = extract<63:56>(v3986)
  t435 = extract<55:48>(v3986)
  t436 = extract<47:40>(v3986)
  t437 = extract<39:32>(v3986)
  t438 = extract<31:24>(v3985)
  t439 = extract<23:16>(v3985)
  t440 = extract<15:8>(v3985)
  t441 = extract<63:56>(v4059)
  t442 = extract<55:48>(v4059)
  t443 = extract<47:40>(v4059)
  t444 = extract<39:32>(v4059)
  t445 = extract<63:56>(v4084)
  t446 = extract<55:48>(v4084)
  t447 = extract<47:40>(v4084)
  t448 = extract<39:32>(v4084)
  t449 = extract<31:24>(v4084)
  t450 = extract<23:16>(v4084)
  t451 = extract<15:8>(v4084)
  t452 = extract<63:56>(v4110)
  t453 = extract<55:48>(v4110)
  t454 = extract<47:40>(v4110)
  t455 = extract<39:32>(v4110)
  t456 = extract<31:24>(v4110)
  t457 = extract<23:16>(v4110)
  t458 = extract<15:8>(v4110)
  t459 = extract<63:56>(v4137)
  t460 = extract<55:48>(v4137)
  t461 = extract<47:40>(v4137)
  t462 = extract<39:32>(v4137)
  t463 = extract<31:24>(v4137)
  t464 = extract<23:16>(v4137)
  t465 = extract<15:8>(v4137)
  t466 = extract<63:56>(v4495)
  t467 = extract<55:48>(v4495)
  t468 = extract<47:40>(v4495)
  t469 = extract<39:32>(v4495)
  t470 = extract<31:24>(v4495)
  t471 = extract<23:16>(v4495)
  t472 = extract<15:8>(v4495)
  t473 = extract<63:56>(v4612)
  t474 = extract<55:48>(v4612)
  t475 = extract<47:40>(v4612)
  t476 = extract<39:32>(v4612)
  t477 = extract<31:24>(v4612)
  t478 = extract<23:16>(v4612)
  t479 = extract<15:8>(v4612)
  t480 = extract<63:56>(v4644)
  t481 = extract<55:48>(v4644)
  t482 = extract<47:40>(v4644)
  t483 = extract<39:32>(v4644)
  t484 = extract<31:24>(v4644)
  t485 = extract<23:16>(v4644)
  t486 = extract<15:8>(v4644)
  t487 = (extract<31:0>(v4688) + zext<?>(v4783))
  t488 = extract<63:56>(v4836)
  t489 = extract<55:48>(v4836)
  t490 = extract<47:40>(v4836)
  t491 = extract<39:32>(v4836)
  t492 = extract<31:24>(v4836)
  t493 = extract<23:16>(v4836)
  t494 = extract<15:8>(v4836)
  t495 = extract<63:56>(v4891)
  t496 = extract<55:48>(v4891)
  t497 = extract<47:40>(v4891)
  t498 = extract<39:32>(v4891)
  t499 = extract<31:24>(v4891)
  t500 = extract<23:16>(v4891)
  t501 = extract<15:8>(v4891)
  t502 = extract<63:56>(v4930)
  t503 = extract<55:48>(v4930)
  t504 = extract<47:40>(v4930)
  t505 = extract<39:32>(v4930)
  t506 = extract<31:24>(v4930)
  t507 = extract<23:16>(v4930)
  t508 = extract<15:8>(v4930)
  t509 = (extract<31:0>(v5186) + zext<?>(v5281))
  t510 = extract<63:56>(v5334)
  t511 = extract<55:48>(v5334)
  t512 = extract<47:40>(v5334)
  t513 = extract<39:32>(v5334)
  t514 = extract<31:24>(v5334)
  t515 = extract<23:16>(v5334)
  t516 = extract<15:8>(v5334)
  t517 = extract<63:56>(v5640)
  t518 = extract<55:48>(v5640)
  t519 = extract<47:40>(v5640)
  t520 = extract<39:32>(v5640)
  t521 = extract<31:24>(v5640)
  t522 = extract<23:16>(v5640)
  t523 = extract<15:8>(v5640)
  t524 = (v5737 - v5744)
  t525 = extract<63:56>(v5778)
  t526 = extract<55:48>(v5778)
  t527 = extract<47:40>(v5778)
  t528 = extract<39:32>(v5778)
  t529 = extract<31:24>(v5778)
  t530 = extract<23:16>(v5778)
  t531 = extract<15:8>(v5778)
  t532 = extract<63:56>(v5791)
  t533 = extract<55:48>(v5791)
  t534 = extract<47:40>(v5791)
  t535 = extract<39:32>(v5791)
  t536 = extract<31:24>(v5791)
  t537 = extract<23:16>(v5791)
  t538 = extract<15:8>(v5791)
  t539 = extract<63:56>(v5804)
  t540 = extract<55:48>(v5804)
  t541 = extract<47:40>(v5804)
  t542 = extract<39:32>(v5804)
  t543 = extract<31:24>(v5804)
  t544 = extract<23:16>(v5804)
  t545 = extract<15:8>(v5804)
  t546 = extract<63:56>(v5817)
  t547 = extract<55:48>(v5817)
  t548 = extract<47:40>(v5817)
  t549 = extract<39:32>(v5817)
  t550 = extract<31:24>(v5817)
  t551 = extract<23:16>(v5817)
  t552 = extract<15:8>(v5817)
  t553 = extract<63:56>(v5392)
  t554 = extract<55:48>(v5392)
  t555 = extract<47:40>(v5392)
  t556 = extract<39:32>(v5392)
  t557 = extract<31:24>(v5392)
  t558 = extract<23:16>(v5392)
  t559 = extract<15:8>(v5392)
  t560 = (extract<31:0>(v5853) & extract<31:0>(v5682))
  t561 = extract<63:56>(v5927)
  t562 = extract<55:48>(v5927)
  t563 = extract<47:40>(v5927)
  t564 = extract<39:32>(v5927)
  t565 = extract<31:24>(v5927)
  t566 = extract<23:16>(v5927)
  t567 = extract<15:8>(v5927)
  t568 = extract<63:56>(v6269)
  t569 = extract<55:48>(v6269)
  t570 = extract<47:40>(v6269)
  t571 = extract<39:32>(v6269)
  t572 = extract<31:24>(v6269)
  t573 = extract<23:16>(v6269)
  t574 = extract<15:8>(v6269)
  t575 = extract<63:56>(v5951)
  t576 = extract<55:48>(v5951)
  t577 = extract<47:40>(v5951)
  t578 = extract<39:32>(v5951)
  t579 = extract<31:24>(v5908)
  t580 = extract<23:16>(v5908)
  t581 = extract<15:8>(v5908)
  t582 = extract<63:56>(v6626)
  t583 = extract<55:48>(v6626)
  t584 = extract<47:40>(v6626)
  t585 = extract<39:32>(v6626)
  t586 = extract<31:24>(v6626)
  t587 = extract<23:16>(v6626)
  t588 = extract<15:8>(v6626)
  t589 = extract<63:56>(v6523)
  t590 = extract<55:48>(v6523)
  t591 = extract<47:40>(v6523)
  t592 = extract<39:32>(v6523)
  t593 = extract<31:24>(v6523)
  t594 = extract<23:16>(v6523)
  t595 = extract<15:8>(v6523)
  t596 = extract<63:56>(v6564)
  t597 = extract<55:48>(v6564)
  t598 = extract<47:40>(v6564)
  t599 = extract<39:32>(v6564)
  t600 = extract<31:24>(v6564)
  t601 = extract<23:16>(v6564)
  t602 = extract<15:8>(v6564)
  t603 = extract<63:56>(v6661)
  t604 = extract<55:48>(v6661)
  t605 = extract<47:40>(v6661)
  t606 = extract<39:32>(v6661)
  t607 = extract<31:24>(v6661)
  t608 = extract<23:16>(v6661)
  t609 = extract<15:8>(v6661)
  t610 = (((v6622 == 0) ? 0x1 : 0x0) & 0x44)
  t611 = zext<?>(v6699)
  t612 = extract<63:56>(v6724)
  t613 = extract<55:48>(v6724)
  t614 = extract<47:40>(v6724)
  t615 = extract<39:32>(v6724)
  t616 = extract<31:24>(v6724)
  t617 = extract<23:16>(v6724)
  t618 = extract<15:8>(v6724)
  t619 = extract<31:0>(v6784)
  t620 = (v6777 - v6770)
  t621 = (extract<31:0>(v6784) + zext<?>(v6810))
  t622 = (v6816 - (v6800 + zext<?>(v6834)))
  t623 = extract<63:56>(v6877)
  t624 = extract<55:48>(v6877)
  t625 = extract<47:40>(v6877)
  t626 = extract<39:32>(v6877)
  t627 = extract<31:24>(v6877)
  t628 = extract<23:16>(v6877)
  t629 = extract<15:8>(v6877)
  t630 = extract<63:56>(v6981)
  t631 = extract<55:48>(v6981)
  t632 = extract<47:40>(v6981)
  t633 = extract<39:32>(v6981)
  t634 = extract<31:24>(v6981)
  t635 = extract<23:16>(v6981)
  t636 = extract<15:8>(v6981)
  t637 = extract<63:56>(v7000)
  t638 = extract<55:48>(v7000)
  t639 = extract<47:40>(v7000)
  t640 = extract<39:32>(v7000)
  t641 = extract<31:24>(v7000)
  t642 = extract<23:16>(v7000)
  t643 = extract<15:8>(v7000)
  t644 = extract<63:56>(v7029)
  t645 = extract<55:48>(v7029)
  t646 = extract<47:40>(v7029)
  t647 = extract<39:32>(v7029)
  t648 = extract<31:24>(v7029)
  t649 = extract<23:16>(v7029)
  t650 = extract<15:8>(v7029)
  t651 = extract<63:56>(v7121)
  t652 = extract<55:48>(v7121)
  t653 = extract<47:40>(v7121)
  t654 = extract<39:32>(v7121)
  t655 = extract<31:24>(v7121)
  t656 = extract<23:16>(v7121)
  t657 = extract<15:8>(v7121)
  t658 = extract<63:56>(v7244)
  t659 = extract<55:48>(v7244)
  t660 = extract<47:40>(v7244)
  t661 = extract<39:32>(v7244)
  t662 = extract<31:24>(v7244)
  t663 = extract<23:16>(v7244)
  t664 = extract<15:8>(v7244)
  t665 = extract<7:0>(v7497)
  t666 = (0x2 * extract<7:0>(v7497))
  t667 = (0x3 * extract<7:0>(v7497))
  t668 = (0x4 * extract<7:0>(v7497))
  t669 = (0x5 * extract<7:0>(v7497))
  t670 = (0x6 * extract<7:0>(v7497))
  t671 = (0x7 * extract<7:0>(v7497))
  t672 = (0x8 * extract<7:0>(v7497))
  t673 = (0x9 * extract<7:0>(v7497))
  t674 = (0xa * extract<7:0>(v7497))
  t675 = (0xb * extract<7:0>(v7497))
  t676 = (0xc * extract<7:0>(v7497))
  t677 = (0xd * extract<7:0>(v7497))
  t678 = (0xe * extract<7:0>(v7497))
  t679 = (0xf * extract<7:0>(v7497))
  t680 = (0x10 * extract<7:0>(v7497))
  t681 = (0x11 * extract<7:0>(v7497))
  t682 = (0x12 * extract<7:0>(v7497))
  t683 = (0x13 * extract<7:0>(v7497))
  t684 = (0x14 * extract<7:0>(v7497))
  t685 = (0x15 * extract<7:0>(v7497))
  t686 = (0x16 * extract<7:0>(v7497))
  t687 = (0x17 * extract<7:0>(v7497))
  t688 = (0x18 * extract<7:0>(v7497))
  t689 = (0x19 * extract<7:0>(v7497))
  t690 = (0x1a * extract<7:0>(v7497))
  t691 = (0x1b * extract<7:0>(v7497))
  t692 = (0x1c * extract<7:0>(v7497))
  t693 = (0x1d * extract<7:0>(v7497))
  t694 = (0x1e * extract<7:0>(v7497))
  t695 = (0x1f * extract<7:0>(v7497))
  t696 = (0x20 * extract<7:0>(v7497))
  t697 = (0x21 * extract<7:0>(v7497))
  t698 = (0x22 * extract<7:0>(v7497))
  t699 = (0x23 * extract<7:0>(v7497))
  t700 = (0x24 * extract<7:0>(v7497))
  t701 = (0x25 * extract<7:0>(v7497))
  t702 = (0x26 * extract<7:0>(v7497))
  t703 = (0x27 * extract<7:0>(v7497))
  t704 = (0x28 * extract<7:0>(v7497))
  t705 = (0x29 * extract<7:0>(v7497))
  t706 = (0x2a * extract<7:0>(v7497))
  t707 = (0x2b * extract<7:0>(v7497))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428e9dc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14288134f: mov rbp, rsp
    rbp = v2770;

    // 0x142881359: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142881361: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142881369: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1428813af: mov rcx, rsi
    rcx = v2853;

    // 0x1428813c2: imul rdi, rax
    rdi = v2873;

    // 0x1428813c6: mov r13, rax
    r13 = v2838;

    // 0x142881406: mov r10, r11
    r10 = v2794;

    // 0x142881409: xor r10, r9
    r10 = t1;

    // 0x14288140c: imul r10, r9
    r10 = t2;

    // 0x142881410: mov rcx, r10
    rcx = v2974;

    // 0x142881413: shr rcx, 0x3c
    rcx = t3;

    // 0x142881417: mov r8, r10
    r8 = v2974;

    // 0x14288141a: shr r8, 0x20
    r8 = t4;

    // 0x14288141e: shr r8, cl
    r8 = t5;

    // 0x142881421: xor r8, r10
    r8 = t6;

    // 0x14288142e: mov rdx, r11
    rdx = v2794;

    // 0x142881431: xor r11, r10
    r11 = t7;

    // 0x142881434: imul r11, r10
    r11 = t8;

    // 0x142881438: mov rcx, r11
    rcx = v3021;

    // 0x14288143b: shr rcx, 0x3c
    rcx = t9;

    // 0x14288143f: mov rax, r11
    rax = v3021;

    // 0x142881442: shr rax, 0x20
    rax = t10;

    // 0x142881446: shr rax, cl
    rax = t11;

    // 0x142881449: imul r8, r9
    r8 = t12;

    // 0x14288144d: xor rax, r11
    rax = t13;

    // 0x142881450: imul rax, r10
    rax = t14;

    // 0x142881454: xor r8, rax
    r8 = t15;

    // 0x142881457: mov rbx, rax
    rbx = v3061;

    // 0x142881464: mov r10, rdx
    r10 = v3012;

    // 0x14288146e: xor r10, r9
    r10 = t16;

    // 0x142881471: imul r10, r9
    r10 = t17;

    // 0x142881475: mov rcx, r10
    rcx = v3096;

    // 0x142881478: shr rcx, 0x3c
    rcx = t18;

    // 0x14288147c: mov r11, r10
    r11 = v3096;

    // 0x14288147f: shr r11, 0x20
    r11 = t19;

    // 0x142881483: shr r11, cl
    r11 = t20;

    // 0x142881490: xor rax, r8
    rax = t21;

    // 0x14288149a: xor r11, r10
    r11 = t22;

    // 0x14288149d: imul r11, r9
    r11 = t23;

    // 0x1428814a1: xor r11, rbx
    r11 = t24;

    // 0x1428814a4: mov r14, rbx
    r14 = v3072;

    // 0x1428814b5: xor r8, r11
    r8 = t25;

    // 0x1428814cd: mov rcx, rax
    rcx = v3127;

    // 0x1428814d0: or rcx, r8
    rcx = t26;

    // 0x1428814d3: sete bl
    rbx = t27;

    // 0x1428814e0: mov r9, rdx
    r9 = v3012;

    // 0x1428814e3: xor r9, r8
    r9 = t28;

    // 0x1428814e6: imul r9, r8
    r9 = t29;

    // 0x1428814ea: mov rcx, r9
    rcx = v3249;

    // 0x1428814ed: shr rcx, 0x3c
    rcx = t30;

    // 0x1428814f1: mov r10, r9
    r10 = v3249;

    // 0x1428814f4: shr r10, 0x20
    r10 = t31;

    // 0x1428814f8: shr r10, cl
    r10 = t32;

    // 0x1428814fb: xor r10, r9
    r10 = t33;

    // 0x1428814fe: imul r10, r8
    r10 = t34;

    // 0x142881505: and cl, bl
    rcx = t35;

    // 0x142881507: xor r10, r14
    r10 = t36;

    // 0x142881514: xor rax, r10
    rax = t37;

    // 0x142881523: sete al
    rax = t38;

    // 0x142881526: movzx ecx, cl
    rcx = t39;

    // 0x142881529: and eax, ecx
    rax = t40;

    // 0x14288152f: mov rax, r12
    rax = v2673;

    // 0x142881536: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142881548: mov r10, r12
    r10 = v3365;

    // 0x14288154b: xor r10, r9
    r10 = v3367;

    // 0x142881552: mov rcx, r10
    rcx = v3378;

    // 0x142881559: mov r8, r10
    r8 = v3378;

    // 0x14288156d: mov rbx, r12
    rbx = v3365;

    // 0x142881570: xor rbx, r11
    rbx = v3407;

    // 0x142881577: mov rcx, rbx
    rcx = v3418;

    // 0x14288157e: mov r14, rbx
    r14 = v3418;

    // 0x1428815b0: mov r10, r12
    r10 = v3365;

    // 0x1428815b3: xor r10, r8
    r10 = v3485;

    // 0x1428815ba: mov rcx, r10
    rcx = v3496;

    // 0x1428815c1: mov r11, r10
    r11 = v3496;

    // 0x1428815ff: mov r10, r12
    r10 = v3365;

    // 0x142881602: xor r10, r9
    r10 = v3581;

    // 0x142881609: mov rcx, r10
    rcx = v3592;

    // 0x142881610: mov r11, r10
    r11 = v3592;

    // 0x142881645: mov r13, r9
    r13 = v3662;

    // 0x14288164f: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x142881660: mov r9, rdx
    r9 = v3682;

    // 0x142881663: xor r9, r8
    r9 = t41;

    // 0x142881666: imul r9, r8
    r9 = t42;

    // 0x14288166a: mov rcx, r9
    rcx = v3695;

    // 0x14288166d: shr rcx, 0x3c
    rcx = t43;

    // 0x142881671: mov rax, r9
    rax = v3695;

    // 0x142881674: shr rax, 0x20
    rax = t44;

    // 0x142881678: shr rax, cl
    rax = t45;

    // 0x142881685: mov r11, rdx
    r11 = v3682;

    // 0x142881688: xor r11, r10
    r11 = t46;

    // 0x14288168b: imul r11, r10
    r11 = t47;

    // 0x14288168f: mov rcx, r11
    rcx = v3735;

    // 0x142881692: shr rcx, 0x3c
    rcx = t48;

    // 0x142881696: mov r14, r11
    r14 = v3735;

    // 0x142881699: shr r14, 0x20
    r14 = t49;

    // 0x14288169d: shr r14, cl
    r14 = t50;

    // 0x1428816a0: xor rax, r9
    rax = t51;

    // 0x1428816a3: imul rax, r8
    rax = t52;

    // 0x1428816a7: xor r14, r11
    r14 = t53;

    // 0x1428816aa: imul r14, r10
    r14 = t54;

    // 0x1428816ae: xor r14, rax
    r14 = t55;

    // 0x1428816bb: xor r8, r14
    r8 = t56;

    // 0x1428816cf: mov r10, rdx
    r10 = v3682;

    // 0x1428816d2: xor r10, r9
    r10 = t57;

    // 0x1428816d5: imul r10, r9
    r10 = t58;

    // 0x1428816d9: mov rcx, r10
    rcx = v3824;

    // 0x1428816dc: shr rcx, 0x3c
    rcx = t59;

    // 0x1428816e0: mov r11, r10
    r11 = v3824;

    // 0x1428816e3: shr r11, 0x20
    r11 = t60;

    // 0x1428816e7: shr r11, cl
    r11 = t61;

    // 0x1428816ea: xor r11, r10
    r11 = t62;

    // 0x1428816ed: imul r11, r9
    r11 = t63;

    // 0x1428816f1: xor r11, rax
    r11 = t64;

    // 0x142881705: xor r9, r11
    r9 = t65;

    // 0x142881712: xor rdx, r10
    rdx = t66;

    // 0x142881715: imul rdx, r10
    rdx = t67;

    // 0x142881719: mov rcx, rdx
    rcx = v3900;

    // 0x14288171c: shr rcx, 0x3c
    rcx = t68;

    // 0x142881720: mov r14, rdx
    r14 = v3900;

    // 0x142881723: shr r14, 0x20
    r14 = t69;

    // 0x142881727: shr r14, cl
    r14 = t70;

    // 0x14288172a: or r9, r8
    r9 = t71;

    // 0x14288172d: xor r14, rdx
    r14 = t72;

    // 0x142881730: imul r14, r10
    r14 = t73;

    // 0x142881734: xor r14, rax
    r14 = t74;

    // 0x142881741: xor rcx, r14
    rcx = t75;

    // 0x142881744: mov rax, qword ptr [rbp - 0x10]
    rax = v2950;

    // 0x14288174e: or rcx, r9
    rcx = t76;

    // 0x142881756: sete cl
    rcx = t77;

    // 0x142881759: and ecx, eax
    rcx = t78;

    // 0x14288175b: mov r10, rax
    r10 = v3963;

    // 0x14288177b: or r9, rax
    r9 = v4006;

    // 0x142881789: mov r8, r13
    r8 = v3669;

    // 0x14288178c: or r8, rcx
    r8 = v3986;

    // 0x142881796: or r9, qword ptr [rbp - 0x30]
    r9 = t79;

    // 0x14288179a: or r9, r8
    r9 = t80;

    // 0x1428817a7: imul rcx, r9
    rcx = t81;

    // 0x1428817bc: add r8, rcx
    r8 = t82;

    // 0x1428817d0: imul rcx, r9
    rcx = t83;

    // 0x1428817de: add rax, rcx
    rax = t84;

    // 0x142881805: mov rax, qword ptr [rbp - 0x20]
    rax = v2885;

    // 0x142881809: imul rcx, rax
    rcx = v4175;

    // 0x142881849: imul rdx, rax
    rdx = v4255;

    // 0x14288185a: mov rax, rdx
    rax = v4267;

    // 0x14288185d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x142881861: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x14288186b: mov rdx, rsi
    rdx = v4291;

    // 0x14288187b: imul rsi, rdi
    rsi = v4303;

    // 0x1428818a5: imul rdi, r10
    rdi = v4342;

    // 0x1428818b8: mov r13, r12
    r13 = v3365;

    // 0x1428818bb: mov rdx, r12
    rdx = v3365;

    // 0x1428818c1: mov r11, r12
    r11 = v3365;

    // 0x1428818dd: mov rcx, rdx
    rcx = v4433;

    // 0x1428818eb: mov rbx, r10
    rbx = v4446;

    // 0x1428818f2: add rbx, rax
    rbx = v4418;

    // 0x1428818f5: mov r15, r8
    r15 = v4287;

    // 0x1428818f8: mov r12, rbx
    r12 = v4459;

    // 0x1428818fb: add rbx, rcx
    rbx = v4439;

    // 0x14288190e: mov rax, qword ptr [r8 + 0xf8]
    rax = v2053;

    // 0x142881919: mov r14, rbx
    r14 = v4471;

    // 0x14288191c: lea rdi, [rbx + rax]
    rdi = v4495;

    // 0x142881923: add rbx, rbx
    rbx = v4512;

    // 0x142881926: mov r9, rdi
    r9 = v4510;

    // 0x142881929: sub rdi, rbx
    rdi = v4510;

    // 0x142881945: mov r11, r13
    r11 = v4391;

    // 0x142881957: mov rax, qword ptr [rbp - 0x98]
    rax = v4110;

    // 0x14288195e: imul rax, qword ptr [r8 + 0x48]
    rax = t85;

    // 0x142881971: mov rax, qword ptr [rbp - 0x88]
    rax = v4137;

    // 0x142881978: imul rax, qword ptr [r8 + 0x120]
    rax = t86;

    // 0x1428819a5: and r9, rdx
    r9 = t87;

    // 0x1428819a8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4495;

    // 0x1428819ac: mov rcx, r11
    rcx = v4684;

    // 0x1428819af: shr rcx, 0x27
    rcx = t88;

    // 0x1428819b3: mov rax, rsi
    rax = v4488;

    // 0x1428819d5: shr r11, 0x26
    r11 = t89;

    // 0x1428819e3: adc eax, ecx
    rax = t90;

    // 0x1428819e5: add eax, r10d
    rax = t90;

    // 0x1428819e8: and rdi, rdx
    rdi = t91;

    // 0x1428819ee: sbb eax, esi
    rax = t90;

    // 0x1428819f0: shl rax, 0x27
    rax = t92;

    // 0x1428819f4: or rax, rdi
    rax = t93;

    // 0x142881a10: add rax, r12
    rax = t94;

    // 0x142881a13: imul rax, qword ptr [rbp - 0x20]
    rax = v4883;

    // 0x142881a21: mov rcx, r13
    rcx = v4391;

    // 0x142881a28: mov rbx, r13
    rbx = v4391;

    // 0x142881a2e: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2054;

    // 0x142881a32: mov r13, rsi
    r13 = v4930;

    // 0x142881a35: and r13, rax
    r13 = t95;

    // 0x142881a38: mov r9, rsi
    r9 = v4930;

    // 0x142881a3f: shr r9, 0x1a
    r9 = t96;

    // 0x142881a43: and r9, rax
    r9 = t97;

    // 0x142881a4d: mov rax, rsi
    rax = v4930;

    // 0x142881a50: shr rax, 0x34
    rax = t98;

    // 0x142881a57: mov r10, rbx
    r10 = v4923;

    // 0x142881a62: mov rdi, r10
    rdi = v5001;

    // 0x142881a69: mov r8, rcx
    r8 = v4975;

    // 0x142881a70: mov rdx, r8
    rdx = v5016;

    // 0x142881a77: add rdx, rbx
    rdx = v4997;

    // 0x142881a7a: mov rsi, rdx
    rsi = v5029;

    // 0x142881a7d: add rdx, rdi
    rdx = v5007;

    // 0x142881a94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4495;

    // 0x142881a98: lea r11, [rdx + rdi]
    r11 = v5074;

    // 0x142881a9f: add rdx, rdx
    rdx = v5078;

    // 0x142881aa2: mov r14, r11
    r14 = v5076;

    // 0x142881aa5: sub r11, rdx
    r11 = v5076;

    // 0x142881aac: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4391;

    // 0x142881ad4: mov r10, qword ptr [rbp - 0x40]
    r10 = v5039;

    // 0x142881adb: and r14, rax
    r14 = t99;

    // 0x142881ade: mov rcx, rdi
    rcx = v5074;

    // 0x142881ae1: shr rcx, 0x29
    rcx = t100;

    // 0x142881ae5: mov r9, r15
    r9 = v5056;

    // 0x142881b06: shr rdi, 0x28
    rdi = t101;

    // 0x142881b13: adc r9d, ecx
    r9 = t102;

    // 0x142881b16: add r9d, esi
    r9 = t102;

    // 0x142881b19: and r11, rax
    r11 = t103;

    // 0x142881b1f: sbb r9d, r15d
    r9 = t102;

    // 0x142881b22: shl r9, 0x29
    r9 = t104;

    // 0x142881b26: or r9, r11
    r9 = t105;

    // 0x142881b2d: add r12, r9
    r12 = t106;

    // 0x142881b30: mov rax, qword ptr [rbp - 0x48]
    rax = v4891;

    // 0x142881b34: sub r12, rax
    r12 = t107;

    // 0x142881b37: imul r12, qword ptr [rbp - 0x10]
    r12 = v5362;

    // 0x142881b3c: add rax, qword ptr [rbp - 0x50]
    rax = t108;

    // 0x142881b4a: add rdx, rax
    rdx = t109;

    // 0x142881b4d: add rdx, r12
    rdx = t110;

    // 0x142881b5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3012;

    // 0x142881b61: mov rdi, r9
    rdi = v5402;

    // 0x142881b64: xor rdi, rsi
    rdi = t111;

    // 0x142881b67: imul rdi, rsi
    rdi = t112;

    // 0x142881b6b: mov rcx, rdi
    rcx = v5413;

    // 0x142881b6e: shr rcx, 0x3c
    rcx = t113;

    // 0x142881b72: mov rax, rdi
    rax = v5413;

    // 0x142881b75: shr rax, 0x20
    rax = t114;

    // 0x142881b79: shr rax, cl
    rax = t115;

    // 0x142881b86: mov r11, r9
    r11 = v5402;

    // 0x142881b89: mov r10, r9
    r10 = v5402;

    // 0x142881b8c: xor r11, r8
    r11 = t116;

    // 0x142881b8f: imul r11, r8
    r11 = t117;

    // 0x142881b93: mov rcx, r11
    rcx = v5455;

    // 0x142881b96: shr rcx, 0x3c
    rcx = t118;

    // 0x142881b9a: mov r9, r11
    r9 = v5455;

    // 0x142881b9d: shr r9, 0x20
    r9 = t119;

    // 0x142881ba1: shr r9, cl
    r9 = t120;

    // 0x142881ba4: xor rax, rdi
    rax = t121;

    // 0x142881ba7: imul rax, rsi
    rax = t122;

    // 0x142881bab: xor r9, r11
    r9 = t123;

    // 0x142881bae: imul r9, r8
    r9 = t124;

    // 0x142881bbc: mov r8, r10
    r8 = v5446;

    // 0x142881bbf: xor r8, rdi
    r8 = t125;

    // 0x142881bc2: imul r8, rdi
    r8 = t126;

    // 0x142881bc6: mov rcx, r8
    rcx = v5517;

    // 0x142881bc9: shr rcx, 0x3c
    rcx = t127;

    // 0x142881bcd: mov rsi, r8
    rsi = v5517;

    // 0x142881bd0: shr rsi, 0x20
    rsi = t128;

    // 0x142881bd4: shr rsi, cl
    rsi = t129;

    // 0x142881bd7: xor rsi, r8
    rsi = t130;

    // 0x142881bda: imul rsi, rdi
    rsi = t131;

    // 0x142881bde: xor rsi, rax
    rsi = t132;

    // 0x142881beb: mov r8, r10
    r8 = v5446;

    // 0x142881bee: xor r8, rdi
    r8 = t133;

    // 0x142881bf1: imul r8, rdi
    r8 = t134;

    // 0x142881bf5: mov rcx, r8
    rcx = v5575;

    // 0x142881bf8: shr rcx, 0x3c
    rcx = t135;

    // 0x142881bfc: mov r11, r8
    r11 = v5575;

    // 0x142881bff: shr r11, 0x20
    r11 = t136;

    // 0x142881c03: shr r11, cl
    r11 = t137;

    // 0x142881c10: xor rcx, rsi
    rcx = t138;

    // 0x142881c13: xor r11, r8
    r11 = t139;

    // 0x142881c16: imul r11, rdi
    r11 = t140;

    // 0x142881c1a: xor r11, rax
    r11 = t141;

    // 0x142881c27: xor r8, r11
    r8 = t142;

    // 0x142881c2a: xor r9, rax
    r9 = t143;

    // 0x142881c3b: add rdi, r9
    rdi = t144;

    // 0x142881c40: or r8, rcx
    r8 = t145;

    // 0x142881c43: sete sil
    rsi = t146;

    // 0x142881c51: mov r11, r10
    r11 = v5446;

    // 0x142881c54: mov r13, r10
    r13 = v5446;

    // 0x142881c57: xor r11, r8
    r11 = t147;

    // 0x142881c5a: imul r11, r8
    r11 = t148;

    // 0x142881c5e: mov rcx, r11
    rcx = v5697;

    // 0x142881c61: shr rcx, 0x3c
    rcx = t149;

    // 0x142881c65: mov rbx, r11
    rbx = v5697;

    // 0x142881c68: shr rbx, 0x20
    rbx = t150;

    // 0x142881c6c: shr rbx, cl
    rbx = t151;

    // 0x142881c6f: xor rbx, r11
    rbx = t152;

    // 0x142881c72: imul rbx, r8
    rbx = t153;

    // 0x142881c76: xor rbx, rax
    rbx = t154;

    // 0x142881c89: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x142881c8d: mov r11, qword ptr [rax]
    r11 = v2710;

    // 0x142881c97: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x142881c9b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142881ca6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142881cb1: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142881cbf: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142881cd4: mov rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x142881ce6: mov rax, qword ptr [rbp - 0x58]
    rax = v4197;

    // 0x142881cf2: sete r10b
    r10 = t155;

    // 0x142881d00: xor r13, r14
    r13 = t156;

    // 0x142881d03: imul r13, r14
    r13 = t157;

    // 0x142881d07: mov rcx, r13
    rcx = v5864;

    // 0x142881d0a: shr rcx, 0x3c
    rcx = t158;

    // 0x142881d0e: mov rbx, r13
    rbx = v5864;

    // 0x142881d11: shr rbx, 0x20
    rbx = t159;

    // 0x142881d15: shr rbx, cl
    rbx = t160;

    // 0x142881d22: mov rax, qword ptr [rbp - 0xe8]
    rax = v4370;

    // 0x142881d2d: and r10d, esi
    r10 = t161;

    // 0x142881d30: xor rbx, r13
    rbx = t162;

    // 0x142881d33: imul rbx, r14
    rbx = t163;

    // 0x142881d37: xor rbx, qword ptr [rbp - 0x68]
    rbx = t164;

    // 0x142881d3b: mov rdx, rbx
    rdx = v5927;

    // 0x142881d42: imul rdi, r10
    rdi = t165;

    // 0x142881d46: mov r15, r10
    r15 = v5909;

    // 0x142881d53: sub rcx, rdi
    rcx = t166;

    // 0x142881d56: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5955;

    // 0x142881d5b: add rcx, rdi
    rcx = t167;

    // 0x142881d5e: sub rdx, rcx
    rdx = t168;

    // 0x142881d6b: add r13, rdx
    r13 = t169;

    // 0x142881d6e: imul r13, qword ptr [rbp - 0x30]
    r13 = t170;

    // 0x142881d73: add r13, rcx
    r13 = t171;

    // 0x142881d80: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4391;

    // 0x142881d84: xor rsi, rdx
    rsi = v6005;

    // 0x142881d8b: mov rcx, rsi
    rcx = v6016;

    // 0x142881d92: mov r10, rsi
    r10 = v6016;

    // 0x142881db4: sub rsi, r13
    rsi = t172;

    // 0x142881db7: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v6065;

    // 0x142881dbf: mov r14, r10
    r14 = v6056;

    // 0x142881dc2: sub r14, r13
    r14 = t173;

    // 0x142881dc5: sub r14, rsi
    r14 = t174;

    // 0x142881dd2: mov rax, qword ptr [rbp - 0xf0]
    rax = v3682;

    // 0x142881dd9: xor rax, rdi
    rax = t175;

    // 0x142881ddc: imul rax, rdi
    rax = t176;

    // 0x142881de0: mov rcx, rax
    rcx = v6106;

    // 0x142881de3: shr rcx, 0x3c
    rcx = t177;

    // 0x142881de7: mov rdx, rax
    rdx = v6106;

    // 0x142881dea: shr rdx, 0x20
    rdx = t178;

    // 0x142881dee: shr rdx, cl
    rdx = t179;

    // 0x142881dfb: add rcx, r14
    rcx = t180;

    // 0x142881dfe: xor rdx, rax
    rdx = t181;

    // 0x142881e01: imul rdx, rdi
    rdx = t182;

    // 0x142881e05: xor rdx, qword ptr [rbp - 0xf8]
    rdx = t183;

    // 0x142881e0c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3662;

    // 0x142881e17: lea rdi, [rsi + rcx]
    rdi = v6073;

    // 0x142881e1b: add rdi, r13
    rdi = t184;

    // 0x142881e1e: mov r14, rdx
    r14 = v6156;

    // 0x142881e21: sub r14, r13
    r14 = t185;

    // 0x142881e24: sub r14, rsi
    r14 = t186;

    // 0x142881e27: sub r14, rcx
    r14 = v6189;

    // 0x142881e34: sub rcx, rdi
    rcx = t187;

    // 0x142881e37: imul rcx, qword ptr [rbp - 0x90]
    rcx = v6207;

    // 0x142881e3f: sub r14, rcx
    r14 = t188;

    // 0x142881e4c: add rsi, r14
    rsi = t189;

    // 0x142881e4f: add rdi, r11
    rdi = t190;

    // 0x142881e52: add rdi, rcx
    rdi = t191;

    // 0x142881e5f: add rax, rdi
    rax = t192;

    // 0x142881e62: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3986;

    // 0x142881e69: imul rsi, rbx
    rsi = t193;

    // 0x142881e6d: add rax, rsi
    rax = t194;

    // 0x142881e74: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x142881e84: mov rsi, r9
    rsi = v5834;

    // 0x142881e8a: sub r8, rsi
    r8 = v5776;

    // 0x142881e8d: mov r11, r15
    r11 = v5951;

    // 0x142881e94: mov rcx, r15
    rcx = v5951;

    // 0x142881e97: imul rcx, r8
    rcx = t195;

    // 0x142881ea8: mov r14, qword ptr [rbp - 0x28]
    r14 = v2792;

    // 0x142881eac: sub r14, rsi
    r14 = v6352;

    // 0x142881eb2: sub rdi, rcx
    rdi = t196;

    // 0x142881ebf: add rax, rdi
    rax = t197;

    // 0x142881ec2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3334;

    // 0x142881ec6: or rdi, qword ptr [rbp - 0x38]
    rdi = t198;

    // 0x142881eca: imul rax, rdi
    rax = t199;

    // 0x142881ece: lea rdi, [rcx + rax]
    rdi = t200;

    // 0x142881ed2: add rsi, rdi
    rsi = v6401;

    // 0x142881ed5: sub r8, rdi
    r8 = t201;

    // 0x142881ee8: sub rdi, rcx
    rdi = t202;

    // 0x142881eeb: sub rdi, rax
    rdi = t203;

    // 0x142881eee: or r12, qword ptr [rbp - 0xa0]
    r12 = v4006;

    // 0x142881ef5: mov rax, r8
    rax = v6411;

    // 0x142881ef8: imul rax, r12
    rax = v6459;

    // 0x142881efc: sub rdi, rax
    rdi = t204;

    // 0x142881f09: add r14, rdi
    r14 = t205;

    // 0x142881f0c: add rsi, rax
    rsi = t206;

    // 0x142881f0f: sub r8, rax
    r8 = t207;

    // 0x142881f12: imul r14, qword ptr [rbp - 0x90]
    r14 = v6475;

    // 0x142881f1a: add rsi, r14
    rsi = t208;

    // 0x142881f1d: sub r8, r14
    r8 = t209;

    // 0x142881f20: imul r8, rbx
    r8 = t210;

    // 0x142881f24: add r8, rsi
    r8 = t211;

    // 0x142881f27: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5778;

    // 0x142881f2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5804;

    // 0x142881f35: sub rcx, rsi
    rcx = t212;

    // 0x142881f38: mov r15, qword ptr [rbp - 0x108]
    r15 = v4084;

    // 0x142881f3f: or r15, r11
    r15 = t213;

    // 0x142881f42: imul rcx, r15
    rcx = t214;

    // 0x142881f46: add rcx, rsi
    rcx = t215;

    // 0x142881f49: mov rbx, rcx
    rbx = v6556;

    // 0x142881f59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4930;

    // 0x142881f5d: sub rcx, rsi
    rcx = t216;

    // 0x142881f6a: add r14, rcx
    r14 = t217;

    // 0x142881f6d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3307;

    // 0x142881f74: or r11, qword ptr [rbp - 0x120]
    r11 = t218;

    // 0x142881f7e: mov cl, byte ptr [rbp - 1]
    rcx = t219;

    // 0x142881f84: mov rdi, r13
    rdi = v6608;

    // 0x142881f87: or r11, qword ptr [rbp - 0x128]
    r11 = t220;

    // 0x142881f8e: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x142881f92: mov rax, qword ptr [rbp - 0x10]
    rax = v6269;

    // 0x142881fa2: mov rax, qword ptr [rbp - 0x98]
    rax = v4612;

    // 0x142881fad: setne al
    rax = t221;

    // 0x142881fb0: or al, cl
    rax = t221;

    // 0x142881fb2: and al, dil
    rax = t222;

    // 0x142881fb5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4032;

    // 0x142881fbc: or rcx, qword ptr [rbp - 0xc8]
    rcx = t223;

    // 0x142881fc3: movzx eax, al
    rax = t224;

    // 0x142881fc6: or rcx, rax
    rcx = t225;

    // 0x142881fc9: imul rcx, r14
    rcx = t226;

    // 0x142881fda: add rdi, rcx
    rdi = t227;

    // 0x142881fe1: mov rsi, r9
    rsi = v5834;

    // 0x142881fe4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3012;

    // 0x142881feb: or rsi, rcx
    rsi = v6745;

    // 0x142881fee: lea rdi, [r9 + rcx]
    rdi = v6745;

    // 0x142881ff2: mov r8, rdi
    r8 = v6754;

    // 0x142882002: mov r11, rcx
    r11 = v6745;

    // 0x142882005: and r11, rsi
    r11 = t228;

    // 0x142882008: and r8, rsi
    r8 = t229;

    // 0x14288200b: shr rcx, 0x26
    rcx = t230;

    // 0x142882016: or r14d, ecx
    r14 = t231;

    // 0x14288201c: adc r9d, ecx
    r9 = t232;

    // 0x142882025: sbb r9d, r14d
    r9 = t233;

    // 0x142882028: shl r9, 0x26
    r9 = t234;

    // 0x14288202c: or r9, rdi
    r9 = v6849;

    // 0x14288202f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5791;

    // 0x142882033: sub rcx, r9
    rcx = t235;

    // 0x142882036: imul rcx, r15
    rcx = t236;

    // 0x14288203a: add rcx, r9
    rcx = t237;

    // 0x142882044: or rax, r12
    rax = t238;

    // 0x142882047: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4391;

    // 0x14288204b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4836;

    // 0x14288204f: sub rcx, rsi
    rcx = t239;

    // 0x142882052: imul rax, rcx
    rax = t240;

    // 0x142882056: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5334;

    // 0x14288205a: sub rdi, rsi
    rdi = t241;

    // 0x14288205d: add rsi, rax
    rsi = t242;

    // 0x142882060: sub rdi, rax
    rdi = t243;

    // 0x142882063: sub rcx, rax
    rcx = t244;

    // 0x142882066: mov r11, qword ptr [rbp - 0x90]
    r11 = v4019;

    // 0x14288206d: imul rdi, r11
    rdi = v6937;

    // 0x142882071: add rsi, rdi
    rsi = t245;

    // 0x142882074: sub rcx, rdi
    rcx = t246;

    // 0x142882077: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3986;

    // 0x14288207e: imul rcx, r8
    rcx = t247;

    // 0x142882082: add rcx, rsi
    rcx = t248;

    // 0x14288208c: mov rax, qword ptr [rbp - 0x88]
    rax = v4644;

    // 0x14288209a: mov rax, qword ptr [rbp - 0x50]
    rax = v5817;

    // 0x14288209e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5840;

    // 0x1428820a2: sub rax, rcx
    rax = v7013;

    // 0x1428820a5: imul rax, r15
    rax = t249;

    // 0x1428820a9: add rax, rcx
    rax = v7025;

    // 0x1428820b3: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5763;

    // 0x1428820ba: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5640;

    // 0x1428820be: add rcx, rbx
    rcx = t250;

    // 0x1428820cb: sub rax, rcx
    rax = t251;

    // 0x1428820ce: mov rsi, rcx
    rsi = v7052;

    // 0x1428820d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3334;

    // 0x1428820d5: imul rax, rcx
    rax = t252;

    // 0x1428820d9: add rax, rsi
    rax = t253;

    // 0x1428820dc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4006;

    // 0x1428820e3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4059;

    // 0x1428820ea: or rdi, r9
    rdi = t254;

    // 0x1428820f7: sub rsi, rax
    rsi = t255;

    // 0x1428820fa: imul rsi, rdi
    rsi = t256;

    // 0x142882108: add rdi, rax
    rdi = t257;

    // 0x14288210b: add rdi, rsi
    rdi = t258;

    // 0x14288211f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5927;

    // 0x142882123: sub rax, rsi
    rax = t259;

    // 0x142882126: imul rax, r9
    rax = v7144;

    // 0x14288212a: add rax, rsi
    rax = t260;

    // 0x14288212d: sub r10, rax
    r10 = t261;

    // 0x14288213a: add rsi, r10
    rsi = t262;

    // 0x142882145: sub rdx, rax
    rdx = t263;

    // 0x142882148: sub rdx, rsi
    rdx = v7186;

    // 0x142882155: add rdi, rdx
    rdi = t264;

    // 0x142882158: add rax, rbx
    rax = t265;

    // 0x14288215b: imul rdi, r8
    rdi = t266;

    // 0x14288215f: mov r10, r8
    r10 = v6975;

    // 0x142882162: add rax, rsi
    rax = v7212;

    // 0x14288216f: add rdx, rax
    rdx = t267;

    // 0x142882172: add rdx, rdi
    rdx = t268;

    // 0x142882186: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5951;

    // 0x14288218a: imul rax, rsi
    rax = t269;

    // 0x142882198: imul rdx, rsi
    rdx = t270;

    // 0x1428821a6: add rsi, rdx
    rsi = t271;

    // 0x1428821a9: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7279;

    // 0x1428821ae: sub rdx, rsi
    rdx = t272;

    // 0x1428821bb: add rdi, rdx
    rdi = t273;

    // 0x1428821be: imul rdi, rcx
    rdi = t274;

    // 0x1428821c2: sub rdx, rdi
    rdx = t275;

    // 0x1428821cf: lea r9, [rdx + r8]
    r9 = t276;

    // 0x1428821d3: imul r9, r12
    r9 = v7323;

    // 0x1428821d7: sub rdx, r9
    rdx = t277;

    // 0x1428821e4: add rcx, rdx
    rcx = t278;

    // 0x1428821e7: imul rcx, r11
    rcx = v7339;

    // 0x1428821eb: sub rdx, rcx
    rdx = t279;

    // 0x1428821ee: add rdx, r8
    rdx = t280;

    // 0x1428821f1: imul rdx, r10
    rdx = t281;

    // 0x1428821f5: add rax, qword ptr [rbp - 0x28]
    rax = t282;

    // 0x1428821f9: add rax, rsi
    rax = t283;

    // 0x1428821fc: add rax, rdi
    rax = t284;

    // 0x1428821ff: add rax, r9
    rax = t285;

    // 0x142882202: add rax, rcx
    rax = t286;

    // 0x142882205: add rax, rdx
    rax = t287;

    // 0x142882212: add rcx, rax
    rcx = t288;

    // 0x142882215: add rcx, qword ptr [rbp - 0x10]
    rcx = t289;

    // 0x142882219: mov r12, r13
    r12 = v6624;

    // 0x142882223: pop rbp
    rbp = v2057;

    // 0x140470821: mov rsp, r12
    rsp = v7437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6523;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6564;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6661;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6724;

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
    r9 = v6877;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6981;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7000;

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
    rdx = v7029;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140470831: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x1403b1238: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428e9dd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428e9de6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14288134e: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142881388: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa3ec8d7cac2b38ed;

    // 0x14288138b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14288139b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa3ec8d7cac2b38ee;

    // 0x1428813a8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1428813cf: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x1428813df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x80d611ef3f3aab96;

    // 0x1428813f2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6a527e1fcc4b752;

    // 0x1428813f8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x142881467: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t374;
    *(uint8_t*)0x7fff001fed7e = t375;
    *(uint8_t*)0x7fff001fed7d = t376;
    *(uint8_t*)0x7fff001fed7c = t377;
    *(uint8_t*)0x7fff001fed7b = t378;
    *(uint8_t*)0x7fff001fed7a = t379;
    *(uint8_t*)0x7fff001fed79 = t380;
    *(uint64_t*)0x7fff001fed78 = v3012;

    // 0x142881493: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t381;
    *(uint8_t*)0x7fff001fed0e = t382;
    *(uint8_t*)0x7fff001fed0d = t383;
    *(uint8_t*)0x7fff001fed0c = t384;
    *(uint8_t*)0x7fff001fed0b = t385;
    *(uint8_t*)0x7fff001fed0a = t386;
    *(uint8_t*)0x7fff001fed09 = t387;
    *(uint64_t*)0x7fff001fed08 = v3127;

    // 0x1428814a7: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x1428814b8: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t395;
    *(uint8_t*)0x7fff001fed16 = t396;
    *(uint8_t*)0x7fff001fed15 = t397;
    *(uint8_t*)0x7fff001fed14 = t398;
    *(uint8_t*)0x7fff001fed13 = t399;
    *(uint8_t*)0x7fff001fed12 = t400;
    *(uint8_t*)0x7fff001fed11 = t401;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x1428814c2: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x1428814c9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3209;

    // 0x142881517: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t402;
    *(uint8_t*)0x7fff001fed1e = t403;
    *(uint8_t*)0x7fff001fed1d = t404;
    *(uint8_t*)0x7fff001fed1c = t405;
    *(uint8_t*)0x7fff001fed1b = t406;
    *(uint8_t*)0x7fff001fed1a = t407;
    *(uint8_t*)0x7fff001fed19 = t408;
    *(uint64_t*)0x7fff001fed18 = v3307;

    // 0x142881526: movzx ecx, cl
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x142881529: and eax, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x14288152b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t412;
    *(uint8_t*)0x7fff001fee06 = t413;
    *(uint8_t*)0x7fff001fee05 = t414;
    *(uint8_t*)0x7fff001fee04 = t415;
    *(uint8_t*)0x7fff001fee03 = t416;
    *(uint8_t*)0x7fff001fee02 = t417;
    *(uint8_t*)0x7fff001fee01 = t418;
    *(uint64_t*)0x7fff001fee00 = v3334;

    // 0x142881532: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1428815d5: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x15;
    *(uint8_t*)0x7fff001fed36 = 0x2e;
    *(uint8_t*)0x7fff001fed35 = 0x71;
    *(uint8_t*)0x7fff001fed34 = 0x4e;
    *(uint8_t*)0x7fff001fed33 = 0x83;
    *(uint8_t*)0x7fff001fed32 = 0x4a;
    *(uint8_t*)0x7fff001fed31 = 0xb0;
    *(uint64_t*)0x7fff001fed30 = v3465;

    // 0x142881631: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa1bdd606d77ccfe8;

    // 0x142881648: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3662;

    // 0x1428816c8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t419;
    *(uint8_t*)0x7fff001fed46 = t420;
    *(uint8_t*)0x7fff001fed45 = t421;
    *(uint8_t*)0x7fff001fed44 = t422;
    *(uint8_t*)0x7fff001fed43 = t423;
    *(uint8_t*)0x7fff001fed42 = t424;
    *(uint8_t*)0x7fff001fed41 = t425;
    *(uint64_t*)0x7fff001fed40 = v3682;

    // 0x1428816f4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v3771;

    // 0x142881759: and ecx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x14288175e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t434;
    *(uint8_t*)0x7fff001fed76 = t435;
    *(uint8_t*)0x7fff001fed75 = t436;
    *(uint8_t*)0x7fff001fed74 = t437;
    *(uint8_t*)0x7fff001fed73 = t438;
    *(uint8_t*)0x7fff001fed72 = t439;
    *(uint8_t*)0x7fff001fed71 = t440;
    *(uint64_t*)0x7fff001fed70 = v3986;

    // 0x142881769: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4006;

    // 0x142881774: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4019;

    // 0x14288177e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4032;

    // 0x14288178f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t441;
    *(uint8_t*)0x7fff001fed6e = t442;
    *(uint8_t*)0x7fff001fed6d = t443;
    *(uint8_t*)0x7fff001fed6c = t444;
    *(uint8_t*)0x7fff001fed6b = t438;
    *(uint8_t*)0x7fff001fed6a = t439;
    *(uint8_t*)0x7fff001fed69 = t440;
    *(uint64_t*)0x7fff001fed68 = v4059;

    // 0x1428817ab: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v4084;

    // 0x1428817bf: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v4110;

    // 0x1428817e1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t459;
    *(uint8_t*)0x7fff001fedae = t460;
    *(uint8_t*)0x7fff001fedad = t461;
    *(uint8_t*)0x7fff001fedac = t462;
    *(uint8_t*)0x7fff001fedab = t463;
    *(uint8_t*)0x7fff001fedaa = t464;
    *(uint8_t*)0x7fff001feda9 = t465;
    *(uint64_t*)0x7fff001feda8 = v4137;

    // 0x142881814: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4197;

    // 0x142881832: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xee;
    *(uint8_t*)0x7fff001fed8e = 0x58;
    *(uint8_t*)0x7fff001fed8d = 0x1f;
    *(uint8_t*)0x7fff001fed8c = 0x6;
    *(uint8_t*)0x7fff001fed8b = 0xf2;
    *(uint8_t*)0x7fff001fed8a = 0x84;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x1428818ac: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x88;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x4;
    *(uint8_t*)0x7fff001fed4a = 0x3b;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v4370;

    // 0x1428818d2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4418;

    // 0x142881915: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v4495;

    // 0x142881963: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t473;
    *(uint8_t*)0x7fff001fed9e = t474;
    *(uint8_t*)0x7fff001fed9d = t475;
    *(uint8_t*)0x7fff001fed9c = t476;
    *(uint8_t*)0x7fff001fed9b = t477;
    *(uint8_t*)0x7fff001fed9a = t478;
    *(uint8_t*)0x7fff001fed99 = t479;
    *(uint64_t*)0x7fff001fed98 = v4612;

    // 0x142881980: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t480;
    *(uint8_t*)0x7fff001fedae = t481;
    *(uint8_t*)0x7fff001fedad = t482;
    *(uint8_t*)0x7fff001fedac = t483;
    *(uint8_t*)0x7fff001fedab = t484;
    *(uint8_t*)0x7fff001fedaa = t485;
    *(uint8_t*)0x7fff001feda9 = t486;
    *(uint64_t*)0x7fff001feda8 = v4644;

    // 0x1428819bc: cmp qword ptr [rbp - 0x60], r12
    *(bytes<0>*)<sym> = v4418;

    // 0x1428819c3: cmp rsi, r12
    *(bytes<0>*)<sym> = v4488;

    // 0x1428819e0: cmp r9, r14
    *(bytes<0>*)<sym> = v4677;

    // 0x1428819e3: adc eax, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1428819eb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428819f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v4836;

    // 0x1428819ff: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4854;

    // 0x142881a18: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v4891;

    // 0x142881a24: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4391;

    // 0x142881a3b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v4930;

    // 0x142881a90: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5039;

    // 0x142881aee: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4997;

    // 0x142881af4: cmp r15, rsi
    *(bytes<0>*)<sym> = v5056;

    // 0x142881b10: cmp r14, r10
    *(bytes<0>*)<sym> = v5177;

    // 0x142881b13: adc r9d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x142881b1c: cmp r14, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142881b29: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t510;
    *(uint8_t*)0x7fff001fedf6 = t511;
    *(uint8_t*)0x7fff001fedf5 = t512;
    *(uint8_t*)0x7fff001fedf4 = t513;
    *(uint8_t*)0x7fff001fedf3 = t514;
    *(uint8_t*)0x7fff001fedf2 = t515;
    *(uint8_t*)0x7fff001fedf1 = t516;
    *(uint64_t*)0x7fff001fedf0 = v5334;

    // 0x142881c2d: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v5640;

    // 0x142881c86: cmp rbx, rax
    *(bytes<0>*)<sym> = t524;

    // 0x142881c90: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x88;
    *(uint8_t*)0x7fff001fed66 = 0x7d;
    *(uint8_t*)0x7fff001fed65 = 0x14;
    *(uint8_t*)0x7fff001fed64 = 0xd2;
    *(uint8_t*)0x7fff001fed63 = 0x97;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v5763;

    // 0x142881c9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t525;
    *(uint8_t*)0x7fff001fed56 = t526;
    *(uint8_t*)0x7fff001fed55 = t527;
    *(uint8_t*)0x7fff001fed54 = t528;
    *(uint8_t*)0x7fff001fed53 = t529;
    *(uint8_t*)0x7fff001fed52 = t530;
    *(uint8_t*)0x7fff001fed51 = t531;
    *(uint64_t*)0x7fff001fed50 = v5778;

    // 0x142881cad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v5791;

    // 0x142881cb8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t539;
    *(uint8_t*)0x7fff001fed5e = t540;
    *(uint8_t*)0x7fff001fed5d = t541;
    *(uint8_t*)0x7fff001fed5c = t542;
    *(uint8_t*)0x7fff001fed5b = t543;
    *(uint8_t*)0x7fff001fed5a = t544;
    *(uint8_t*)0x7fff001fed59 = t545;
    *(uint64_t*)0x7fff001fed58 = v5804;

    // 0x142881cc6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t546;
    *(uint8_t*)0x7fff001fede6 = t547;
    *(uint8_t*)0x7fff001fede5 = t548;
    *(uint8_t*)0x7fff001fede4 = t549;
    *(uint8_t*)0x7fff001fede3 = t550;
    *(uint8_t*)0x7fff001fede2 = t551;
    *(uint8_t*)0x7fff001fede1 = t552;
    *(uint64_t*)0x7fff001fede0 = v5817;

    // 0x142881cee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5840;

    // 0x142881d29: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t553;
    *(uint8_t*)0x7fff001ff00e = t554;
    *(uint8_t*)0x7fff001ff00d = t555;
    *(uint8_t*)0x7fff001ff00c = t556;
    *(uint8_t*)0x7fff001ff00b = t557;
    *(uint8_t*)0x7fff001ff00a = t558;
    *(uint8_t*)0x7fff001ff009 = t559;
    *(uint64_t*)0x7fff001ff008 = v5392;

    // 0x142881d2d: and r10d, esi
    *(bytes<0>*)<sym> = t560;

    // 0x142881d3e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v5927;

    // 0x142881e70: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v6269;

    // 0x142881e90: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v5951;

    // 0x142881f96: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t582;
    *(uint8_t*)0x7fff001fee46 = t583;
    *(uint8_t*)0x7fff001fee45 = t584;
    *(uint8_t*)0x7fff001fee44 = t585;
    *(uint8_t*)0x7fff001fee43 = t586;
    *(uint8_t*)0x7fff001fee42 = t587;
    *(uint8_t*)0x7fff001fee41 = t588;
    *(uint64_t*)0x7fff001fee40 = v6626;

    // 0x142881f9a: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t589;
    *(uint8_t*)0x7fff001fee4e = t590;
    *(uint8_t*)0x7fff001fee4d = t591;
    *(uint8_t*)0x7fff001fee4c = t592;
    *(uint8_t*)0x7fff001fee4b = t593;
    *(uint8_t*)0x7fff001fee4a = t594;
    *(uint8_t*)0x7fff001fee49 = t595;
    *(uint64_t*)0x7fff001fee48 = v6523;

    // 0x142881f9e: mov qword ptr [r13 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v6564;

    // 0x142881fa9: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t603;
    *(uint8_t*)0x7fff001fee8e = t604;
    *(uint8_t*)0x7fff001fee8d = t605;
    *(uint8_t*)0x7fff001fee8c = t606;
    *(uint8_t*)0x7fff001fee8b = t607;
    *(uint8_t*)0x7fff001fee8a = t608;
    *(uint8_t*)0x7fff001fee89 = t609;
    *(uint64_t*)0x7fff001fee88 = v6661;

    // 0x142881fc3: movzx eax, al
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x142881fdd: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t612;
    *(uint8_t*)0x7fff001fee96 = t613;
    *(uint8_t*)0x7fff001fee95 = t614;
    *(uint8_t*)0x7fff001fee94 = t615;
    *(uint8_t*)0x7fff001fee93 = t616;
    *(uint8_t*)0x7fff001fee92 = t617;
    *(uint8_t*)0x7fff001fee91 = t618;
    *(uint64_t*)0x7fff001fee90 = v6724;

    // 0x142882016: or r14d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x142882019: cmp r8, r11
    *(bytes<0>*)<sym> = t620;

    // 0x14288201c: adc r9d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x142882022: cmp r8, rdi
    *(bytes<0>*)<sym> = v6777;

    // 0x142882025: sbb r9d, r14d
    *(bytes<0>*)<sym> = t622;

    // 0x14288203d: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v6877;

    // 0x142882085: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t630;
    *(uint8_t*)0x7fff001fef36 = t631;
    *(uint8_t*)0x7fff001fef35 = t632;
    *(uint8_t*)0x7fff001fef34 = t633;
    *(uint8_t*)0x7fff001fef33 = t634;
    *(uint8_t*)0x7fff001fef32 = t635;
    *(uint8_t*)0x7fff001fef31 = t636;
    *(uint64_t*)0x7fff001fef30 = v6981;

    // 0x142882093: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t637;
    *(uint8_t*)0x7fff001fef66 = t638;
    *(uint8_t*)0x7fff001fef65 = t639;
    *(uint8_t*)0x7fff001fef64 = t640;
    *(uint8_t*)0x7fff001fef63 = t641;
    *(uint8_t*)0x7fff001fef62 = t642;
    *(uint8_t*)0x7fff001fef61 = t643;
    *(uint64_t*)0x7fff001fef60 = v7000;

    // 0x1428820ac: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v7029;

    // 0x14288210e: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v7121;

    // 0x142882175: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t658;
    *(uint8_t*)0x7fff001fefe6 = t659;
    *(uint8_t*)0x7fff001fefe5 = t660;
    *(uint8_t*)0x7fff001fefe4 = t661;
    *(uint8_t*)0x7fff001fefe3 = t662;
    *(uint8_t*)0x7fff001fefe2 = t663;
    *(uint8_t*)0x7fff001fefe1 = t664;
    *(uint64_t*)0x7fff001fefe0 = v7244;

    // 0x140470824: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x140470829;

    // 0x140470831: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x140470835;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;
```
