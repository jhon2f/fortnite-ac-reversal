# Devirtualized pseudocode — chain driver_1403d3806

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3806` |
| seed | `0x85913aa8cfd6ce7a` |
| insns_emulated | `4000` |
| expected_insns | `1444` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5c7713d040e11f5a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1345 |
| raw mem_writes | 6669 |
| stmts after lifting | 3164 |
| constant-only writes before fold | 1644 |
| constant-only writes after fold  | 1644 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 938 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0xe7b7ee3c5bbdedc0
   rcx = 0x6dab4cb3bec99829
   rdx = 0x5c7713d040e10c18
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5c7713d040e11f5c
```

## CSE common sub-expressions

```
    t1 = (v3605 ^ v3603)
    t2 = (v3607 * v3603)
    t3 = (v3618 >> 0x3c)
    t4 = (v3644 >> 0x1e)
    t5 = zext<?>(v3655)
    t6 = (v3648 >> (zext<64>(extract<7:0>(v3620)) & 0x3f))
    t7 = (v3658 ^ v3614)
    t8 = (v3665 * v3603)
    t9 = (v3678 ^ v3676)
   t10 = (v3693 * v3676)
   t11 = (v3704 >> 0x3c)
   t12 = (v3713 >> 0x1e)
   t13 = zext<?>(v3724)
   t14 = (v3717 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t15 = (v3727 ^ v3700)
   t16 = (v3743 ^ v3741)
   t17 = (v3745 * v3741)
   t18 = (v3756 >> 0x3c)
   t19 = (v3765 >> 0x1e)
   t20 = zext<?>(v3780)
   t21 = (v3773 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t22 = (v3734 * v3676)
   t23 = (v3680 ^ v3794)
   t24 = (v3796 * v3794)
   t25 = (v3807 >> 0x3c)
   t26 = (v3816 >> 0x1e)
   t27 = zext<?>(v3827)
   t28 = (v3820 >> (zext<64>(extract<7:0>(v3809)) & 0x3f))
   t29 = (v3783 ^ v3752)
   t30 = (v3837 * v3741)
   t31 = (v3830 ^ v3803)
   t32 = (v3848 * v3794)
   t33 = (v3790 ^ v3672)
   t34 = (v3844 ^ v3672)
   t35 = (v3855 ^ v3672)
   t36 = (v3913 ^ v3906)
   t37 = concat(0x0, ((v3927 == 0) ? 0x1 : 0x0))
   t38 = (v3942 ^ v3899)
   t39 = concat(0x0, ((v3956 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3993 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3993 == 1) ? 0x1 : 0x0))
   t42 = (v3951 | v3922)
   t43 = concat(0x0, ((v4022 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4139)
   t45 = (v4140 | v3868)
   t46 = (v4257 * v4259)
   t47 = (v4278 * v4259)
   t48 = (v4291 * v4289)
   t49 = (v4285 + v4293)
   t50 = (v3594 + v4308)
   t51 = (v5528 ^ v5526)
   t52 = (v5530 * v5526)
   t53 = (v5541 >> 0x3c)
   t54 = (v5550 >> 0x1e)
   t55 = zext<?>(v5561)
   t56 = (v5554 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
   t57 = (v5564 ^ v5537)
   t58 = (v5596 * v5526)
   t59 = (v5603 ^ v3672)
   t60 = (v5614 | v3958)
   t61 = (v5623 | v3861)
   t62 = (v5616 | v5625)
   t63 = (v5933 * v5935)
   t64 = (v5952 * v5937)
   t65 = (v5971 * v5969)
   t66 = (v5973 + v5954)
   t67 = (v5594 + v5977)
   t68 = (v6015 - v5607)
   t69 = (v6017 * v5639)
   t70 = (v6175 + v5607)
   t71 = (v5607 + v6044)
   t72 = (v6168 - v6196)
   t73 = (v6275 + v6204)
   t74 = (v6387 - v6379)
   t75 = (v6696 - v6379)
   t76 = (v6703 - v6414)
   t77 = (v6730 + v6722)
   t78 = (v6764 + v6379)
   t79 = (v6785 - v6777)
   t80 = (v6801 ^ v6797)
   t81 = (v6803 * v6797)
   t82 = (v6814 >> 0x3c)
   t83 = (v6842 >> 0xc)
   t84 = zext<?>(v6853)
   t85 = (v6846 >> (zext<64>(extract<7:0>(v6816)) & 0x3f))
   t86 = (v6856 ^ v6810)
   t87 = (v6872 ^ v6870)
   t88 = (v6876 * v6870)
   t89 = (v6887 >> 0x3c)
   t90 = (v6896 >> 0xc)
   t91 = zext<?>(v6907)
   t92 = (v6900 >> (zext<64>(extract<7:0>(v6889)) & 0x3f))
   t93 = (v6863 * v6797)
   t94 = (v6910 ^ v6883)
   t95 = (v6921 * v6870)
   t96 = (v6928 ^ v6917)
   t97 = concat(0x0, ((v6993 == 1) ? 0x1 : 0x0))
   t98 = (v7010 ^ v7008)
   t99 = (v7014 * v7008)
  t100 = (v7025 >> 0x3c)
  t101 = (v7034 >> 0xc)
  t102 = zext<?>(v7045)
  t103 = (v7038 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
  t104 = (v7048 ^ v7021)
  t105 = (v7055 * v7008)
  t106 = (v7062 ^ v6917)
  t107 = concat(extract<63:8>(v6874), ((v7081 == 1) ? 0x1 : 0x0))
  t108 = (v7091 ^ v7089)
  t109 = (v7095 * v7089)
  t110 = (v7106 >> 0x3c)
  t111 = (v7115 >> 0xc)
  t112 = zext<?>(v7126)
  t113 = (v7119 >> (zext<64>(extract<7:0>(v7108)) & 0x3f))
  t114 = (v7129 ^ v7102)
  t115 = (v7136 * v7089)
  t116 = zext<?>(v7147)
  t117 = concat(extract<63:8>(v7148), (((v6993 == 1) ? 0x1 : 0x0) & ((v7081 == 1) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v7148), 0x0)
  t119 = (v7143 ^ v6917)
  t120 = concat(0x0, ((v7186 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7190)
  t122 = (v7093 ^ v7200)
  t123 = (v7202 * v7200)
  t124 = (v7213 >> 0x3c)
  t125 = (v7222 >> 0xc)
  t126 = zext<?>(v7233)
  t127 = (v7226 >> (zext<64>(extract<7:0>(v7215)) & 0x3f))
  t128 = (v7236 ^ v7209)
  t129 = (v7243 * v7200)
  t130 = (v7250 ^ v6917)
  t131 = (v7254 - v6379)
  t132 = (v7261 - v6414)
  t133 = (v7295 + v7287)
  t134 = (v7305 + v6177)
  t135 = (v7315 + v6764)
  t136 = (v7341 + v7339)
  t137 = (v7385 * v7387)
  t138 = (v7393 * v7387)
  t139 = (v7401 * v7399)
  t140 = (v7403 + v7389)
  t141 = (v7395 * v7383)
  t142 = (v7419 * v7387)
  t143 = (v7387 * v7399)
  t144 = (v7421 + v7415)
  t145 = (v7452 + v7459)
  t146 = (v7481 + v7425)
  t147 = (v7518 >> 0x1c)
  t148 = (v7520 + v7459)
  t149 = (v7560 + v7586)
  t150 = (v7598 - v7586)
  t151 = (v7576 - v7586)
  t152 = (v7695 * v7702)
  t153 = (v7708 * v7710)
  t154 = (v7712 + v7704)
  t155 = zext<?>(v7741)
  t156 = (v7742 + v4308)
  t157 = (v7702 * v7710)
  t158 = (v7789 + v7761)
  t159 = (v7769 + v7805)
  t160 = (v7797 - v7805)
  t161 = (v7901 - v4089)
  t162 = (v7911 + v7903)
  t163 = (v8000 + v4109)
  t164 = (v8085 * v8092)
  t165 = (v8098 * v8092)
  t166 = (v8117 * v8115)
  t167 = (v8119 + v8094)
  t168 = zext<?>(v8137)
  t169 = zext<?>(v8145)
  t170 = zext<?>(v8156)
  t171 = (v8180 * v8092)
  t172 = zext<?>(v8197)
  t173 = zext<?>(v8205)
  t174 = (v8213 >> 0x18)
  t175 = zext<?>(v8240)
  t176 = zext<?>(v8243)
  t177 = concat(0x0, (((~(v8260) & ~(v8264)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v8277) & ~(v8281)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v8285)
  t180 = zext<?>(v8296)
  t181 = zext<?>(v8304)
  t182 = zext<?>(v8313)
  t183 = zext<?>(v8322)
  t184 = (v8314 << 0x18)
  t185 = (v8206 | v8330)
  t186 = (v8135 >> 0x30)
  t187 = zext<?>(v8360)
  t188 = concat(0x0, (((~(v8377) & ~(v8381)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v8385)
  t190 = concat(0x0, ((v8406 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8410)
  t192 = zext<?>(v8418)
  t193 = concat(0x0, (((~(v8435) & ~(v8439)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v8460)
  t195 = zext<?>(v8469)
  t196 = concat(0x0, ((v8490 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v8494)
  t198 = zext<?>(v8502)
  t199 = zext<?>(v8510)
  t200 = zext<?>(v8519)
  t201 = zext<?>(v8528)
  t202 = zext<?>(v8537)
  t203 = (v8546 & v8337)
  t204 = (v8555 * v8557)
  t205 = (v8182 + v8559)
  t206 = (v8563 + v8548)
  t207 = (v8538 << 0x30)
  t208 = (v8571 + v8579)
  t209 = (v8594 * v8596)
  t210 = (v8598 + v8559)
  t211 = (v8632 + v8616)
  t212 = (v8675 * v8683)
  t213 = (v8659 - v8685)
  t214 = (v8697 + v8689)
  t215 = (v8715 - v8685)
  t216 = (v8685 + v8725)
  t217 = (v8729 - v8774)
  t218 = (v8705 - v8774)
  t219 = (v8737 + v8774)
  t220 = (v8824 + v8816)
  t221 = (v8751 | v8683)
  t222 = (v8887 * v8880)
  t223 = (v8893 + v8889)
  t224 = (v8895 * v3505)
  t225 = (v8920 - v8928)
  t226 = -(v8928)
  t227 = (v8928 + v8966)
  t228 = -(v8966)
  t229 = zext<?>(v9078)
  t230 = concat(extract<63:8>(v9079), (((v7186 == 1) ? 0x1 : 0x0) & ((v7081 == 1) ? 0x1 : 0x0)))
  t231 = concat(extract<63:8>(v9079), 0x0)
  t232 = zext<?>(v9097)
  t233 = (v9228 * v5937)
  t234 = (v9234 * v9236)
  t235 = (v9230 + v9238)
  t236 = (v9252 * v9236)
  t237 = (v9259 + v5954)
  t238 = (v9288 - v9273)
  t239 = (v9242 + v9313)
  t240 = zext<?>(v9342)
  t241 = zext<?>(v9345)
  t242 = zext<?>(v9353)
  t243 = zext<?>(v9364)
  t244 = zext<?>(v9369)
  t245 = zext<?>(v9377)
  t246 = zext<?>(v9386)
  t247 = zext<?>(v9389)
  t248 = zext<?>(v9398)
  t249 = (v9406 >> 0x1e)
  t250 = (v9415 >> 0x1d)
  t251 = zext<?>(v9424)
  t252 = concat(0x0, ((v9441 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, (((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v9466)
  t255 = zext<?>(v9477)
  t256 = zext<?>(v9482)
  t257 = zext<?>(v9490)
  t258 = zext<?>(v9499)
  t259 = zext<?>(v9508)
  t260 = (v9500 << 0x1e)
  t261 = (v9399 | v9516)
  t262 = (v9530 >> 0x3c)
  t263 = (v9340 >> 0x3b)
  t264 = concat(extract<63:8>(v9539), (extract<7:0>(v9539) & 0xa))
  t265 = concat(0x1dc32e, ((v9555 == 1) ? 0x1 : 0x0))
  t266 = concat(extract<63:8>(v9467), ((v9568 == 1) ? 0x1 : 0x0))
  t267 = concat(0x0, (((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, ((((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)) | ((v9555 == 1) ? 0x1 : 0x0)))
  t269 = zext<?>(v9586)
  t270 = zext<?>(v9595)
  t271 = concat(extract<63:8>(v9596), ((v9609 == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0)))
  t273 = concat(extract<63:8>(v9721), (((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0))
  t274 = concat(extract<63:8>(v9721), ((((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0) | ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0))))
  t275 = concat(extract<63:8>(v9721), (((((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0) | ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9539) & 0xa)))
  t276 = concat(0x0, (((((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)) | ((v9555 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9532)))
  t277 = (v9795 & v9523)
  t278 = concat(0x0, ((((((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)) | ((v9555 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9532)) - (((((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0) | ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9539) & 0xa))))
  t279 = concat(0x0, (((((((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)) | ((v9555 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9532)) - (((((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0) | ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9539) & 0xa))) + 0x5))
  t280 = zext<?>(v9821)
  t281 = (v9822 << 0x3c)
  t282 = (v9797 + v9824)
  t283 = (v9831 + v5977)
  t284 = (v9839 - v9273)
  t285 = (v9263 - v9313)
  t286 = (v9332 + v9873)
  t287 = (v9863 - v9873)
  t288 = (v9920 * v4140)
  t289 = (v9932 - v9928)
  t290 = (v9928 + v9918)
  t291 = (v9954 + v9946)
  t292 = (v9956 + v9942)
  t293 = (v9983 + v6177)
  t294 = (v10004 * v10006)
  t295 = (v10012 * v10006)
  t296 = (v10018 + v10014)
  t297 = (v10040 + v10032)
  t298 = (v10032 - v10050)
  t299 = (v10062 + v10054)
  t300 = (v10084 + v10076)
  t301 = (v10106 + v10098)
  t302 = (v10008 + v3479)
  t303 = (v10128 + v10050)
  t304 = (v10168 + v10160)
  t305 = (v10170 + v9630)
  t306 = (v10328 * v10326)
  t307 = (v10334 >> 0x20)
  t308 = (v10343 >> 0x3c)
  t309 = (v10336 >> (zext<64>(extract<7:0>(v10345)) & 0x3f))
  t310 = (v10352 ^ v10330)
  t311 = (v10359 * v10326)
  t312 = (v10366 ^ v10270)
  t313 = (v10324 << 0x1c)
  t314 = (v10377 | v10220)
  t315 = concat(extract<63:8>(v10264), 0x0)
  t316 = (v10395 * v10370)
  t317 = (v10401 ^ v10270)
  t318 = (v10403 ^ v10397)
  t319 = (v10417 * v10370)
  t320 = (v10423 - v10419)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2054)
  t336 = extract<55:48>(v2054)
  t337 = extract<47:40>(v2054)
  t338 = extract<39:32>(v2054)
  t339 = extract<31:24>(v2054)
  t340 = extract<23:16>(v2054)
  t341 = extract<15:8>(v2054)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2053)
  t364 = extract<55:48>(v2053)
  t365 = extract<47:40>(v2053)
  t366 = extract<39:32>(v2053)
  t367 = extract<31:24>(v2053)
  t368 = extract<23:16>(v2053)
  t369 = extract<15:8>(v2053)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2403)
  t385 = extract<55:48>(v2403)
  t386 = extract<47:40>(v2403)
  t387 = extract<39:32>(v2403)
  t388 = extract<31:24>(v2403)
  t389 = extract<23:16>(v2403)
  t390 = extract<15:8>(v2403)
  t391 = extract<63:56>(v2059)
  t392 = extract<55:48>(v2059)
  t393 = extract<47:40>(v2059)
  t394 = extract<39:32>(v2059)
  t395 = extract<31:24>(v2059)
  t396 = extract<23:16>(v2059)
  t397 = extract<15:8>(v2059)
  t398 = extract<63:56>(v2049)
  t399 = extract<55:48>(v2049)
  t400 = extract<47:40>(v2049)
  t401 = extract<39:32>(v2049)
  t402 = extract<31:24>(v2049)
  t403 = extract<23:16>(v2049)
  t404 = extract<15:8>(v2049)
  t405 = extract<63:56>(v3425)
  t406 = extract<55:48>(v3425)
  t407 = extract<47:40>(v3425)
  t408 = extract<39:32>(v3425)
  t409 = extract<31:24>(v3425)
  t410 = extract<23:16>(v3425)
  t411 = extract<15:8>(v3425)
  t412 = extract<63:56>(v3438)
  t413 = extract<55:48>(v3438)
  t414 = extract<47:40>(v3438)
  t415 = extract<39:32>(v3438)
  t416 = extract<31:24>(v3438)
  t417 = extract<23:16>(v3438)
  t418 = extract<15:8>(v3438)
  t419 = extract<63:56>(v3466)
  t420 = extract<55:48>(v3466)
  t421 = extract<47:40>(v3466)
  t422 = extract<39:32>(v3466)
  t423 = extract<31:24>(v3466)
  t424 = extract<23:16>(v3466)
  t425 = extract<15:8>(v3466)
  t426 = extract<63:56>(v3492)
  t427 = extract<55:48>(v3492)
  t428 = extract<47:40>(v3492)
  t429 = extract<39:32>(v3492)
  t430 = extract<31:24>(v3492)
  t431 = extract<23:16>(v3492)
  t432 = extract<15:8>(v3492)
  t433 = extract<63:56>(v3505)
  t434 = extract<55:48>(v3505)
  t435 = extract<47:40>(v3505)
  t436 = extract<39:32>(v3505)
  t437 = extract<31:24>(v3505)
  t438 = extract<23:16>(v3505)
  t439 = extract<15:8>(v3505)
  t440 = extract<63:56>(v3518)
  t441 = extract<55:48>(v3518)
  t442 = extract<47:40>(v3518)
  t443 = extract<39:32>(v3518)
  t444 = extract<31:24>(v3518)
  t445 = extract<23:16>(v3518)
  t446 = extract<15:8>(v3518)
  t447 = extract<63:56>(v3531)
  t448 = extract<55:48>(v3531)
  t449 = extract<47:40>(v3531)
  t450 = extract<39:32>(v3531)
  t451 = extract<31:24>(v3531)
  t452 = extract<23:16>(v3531)
  t453 = extract<15:8>(v3531)
  t454 = extract<63:56>(v3570)
  t455 = extract<55:48>(v3570)
  t456 = extract<47:40>(v3570)
  t457 = extract<39:32>(v3570)
  t458 = extract<31:24>(v3570)
  t459 = extract<23:16>(v3570)
  t460 = extract<15:8>(v3570)
  t461 = extract<31:0>(v3620)
  t462 = extract<63:56>(v3464)
  t463 = extract<55:48>(v3464)
  t464 = extract<47:40>(v3464)
  t465 = extract<39:32>(v3464)
  t466 = extract<31:24>(v3464)
  t467 = extract<23:16>(v3464)
  t468 = extract<15:8>(v3464)
  t469 = extract<31:0>(v3706)
  t470 = extract<31:0>(v3758)
  t471 = extract<31:0>(v3809)
  t472 = extract<63:56>(v3672)
  t473 = extract<55:48>(v3672)
  t474 = extract<47:40>(v3672)
  t475 = extract<39:32>(v3672)
  t476 = extract<31:24>(v3672)
  t477 = extract<23:16>(v3672)
  t478 = extract<15:8>(v3672)
  t479 = (v3892 - v3971)
  t480 = (extract<31:0>(v4008) & extract<31:0>(v4024))
  t481 = extract<63:56>(v4140)
  t482 = extract<55:48>(v4140)
  t483 = extract<47:40>(v4140)
  t484 = extract<39:32>(v4140)
  t485 = extract<31:24>(v4139)
  t486 = extract<23:16>(v4139)
  t487 = extract<15:8>(v4139)
  t488 = extract<63:56>(v4239)
  t489 = extract<55:48>(v4239)
  t490 = extract<47:40>(v4239)
  t491 = extract<39:32>(v4239)
  t492 = extract<31:24>(v4239)
  t493 = extract<23:16>(v4239)
  t494 = extract<15:8>(v4239)
  t495 = extract<63:56>(v4261)
  t496 = extract<55:48>(v4261)
  t497 = extract<47:40>(v4261)
  t498 = extract<39:32>(v4261)
  t499 = extract<31:24>(v4261)
  t500 = extract<23:16>(v4261)
  t501 = extract<15:8>(v4261)
  t502 = extract<63:56>(v4293)
  t503 = extract<55:48>(v4293)
  t504 = extract<47:40>(v4293)
  t505 = extract<39:32>(v4293)
  t506 = extract<31:24>(v4293)
  t507 = extract<23:16>(v4293)
  t508 = extract<15:8>(v4293)
  t509 = extract<63:56>(v4308)
  t510 = extract<55:48>(v4308)
  t511 = extract<47:40>(v4308)
  t512 = extract<39:32>(v4308)
  t513 = extract<31:24>(v4308)
  t514 = extract<23:16>(v4308)
  t515 = extract<15:8>(v4308)
  t516 = extract<63:56>(v4327)
  t517 = extract<55:48>(v4327)
  t518 = extract<47:40>(v4327)
  t519 = extract<39:32>(v4327)
  t520 = extract<31:24>(v4327)
  t521 = extract<23:16>(v4327)
  t522 = extract<15:8>(v4327)
  t523 = extract<63:56>(v5298)
  t524 = extract<55:48>(v5298)
  t525 = extract<47:40>(v5298)
  t526 = extract<39:32>(v5298)
  t527 = extract<31:24>(v5298)
  t528 = extract<23:16>(v5298)
  t529 = extract<15:8>(v5298)
  t530 = extract<31:0>(v5543)
  t531 = extract<63:56>(v5632)
  t532 = extract<55:48>(v5632)
  t533 = extract<47:40>(v5632)
  t534 = extract<39:32>(v5632)
  t535 = extract<31:24>(v5632)
  t536 = extract<23:16>(v5632)
  t537 = extract<15:8>(v5632)
  t538 = extract<63:56>(v5937)
  t539 = extract<55:48>(v5937)
  t540 = extract<47:40>(v5937)
  t541 = extract<39:32>(v5937)
  t542 = extract<31:24>(v5937)
  t543 = extract<23:16>(v5937)
  t544 = extract<15:8>(v5937)
  t545 = extract<63:56>(v5954)
  t546 = extract<55:48>(v5954)
  t547 = extract<47:40>(v5954)
  t548 = extract<39:32>(v5954)
  t549 = extract<31:24>(v5954)
  t550 = extract<23:16>(v5954)
  t551 = extract<15:8>(v5954)
  t552 = extract<63:56>(v5977)
  t553 = extract<55:48>(v5977)
  t554 = extract<47:40>(v5977)
  t555 = extract<39:32>(v5977)
  t556 = extract<31:24>(v5977)
  t557 = extract<23:16>(v5977)
  t558 = extract<15:8>(v5977)
  t559 = extract<63:56>(v5996)
  t560 = extract<55:48>(v5996)
  t561 = extract<47:40>(v5996)
  t562 = extract<39:32>(v5996)
  t563 = extract<31:24>(v5996)
  t564 = extract<23:16>(v5996)
  t565 = extract<15:8>(v5996)
  t566 = extract<63:56>(v6040)
  t567 = extract<55:48>(v6040)
  t568 = extract<47:40>(v6040)
  t569 = extract<39:32>(v6040)
  t570 = extract<31:24>(v6040)
  t571 = extract<23:16>(v6040)
  t572 = extract<15:8>(v6040)
  t573 = extract<63:56>(v6177)
  t574 = extract<55:48>(v6177)
  t575 = extract<47:40>(v6177)
  t576 = extract<39:32>(v6177)
  t577 = extract<31:24>(v6177)
  t578 = extract<23:16>(v6177)
  t579 = extract<15:8>(v6177)
  t580 = extract<63:56>(v6414)
  t581 = extract<55:48>(v6414)
  t582 = extract<47:40>(v6414)
  t583 = extract<39:32>(v6414)
  t584 = extract<31:24>(v6414)
  t585 = extract<23:16>(v6414)
  t586 = extract<15:8>(v6414)
  t587 = extract<63:56>(v6764)
  t588 = extract<55:48>(v6764)
  t589 = extract<47:40>(v6764)
  t590 = extract<39:32>(v6764)
  t591 = extract<31:24>(v6764)
  t592 = extract<23:16>(v6764)
  t593 = extract<15:8>(v6764)
  t594 = extract<31:0>(v6816)
  t595 = extract<31:0>(v6889)
  t596 = (v6971 - v6978)
  t597 = extract<31:0>(v7027)
  t598 = (v7066 - v7073)
  t599 = ((v7081 == 1) ? 0x1 : 0x0)
  t600 = extract<31:0>(v7108)
  t601 = extract<31:0>(v6995)
  t602 = (v7164 - v7171)
  t603 = extract<31:0>(v7188)
  t604 = ((v7186 == 1) ? 0x1 : 0x0)
  t605 = extract<31:0>(v7215)
  t606 = extract<63:56>(v7364)
  t607 = extract<55:48>(v7364)
  t608 = extract<47:40>(v7364)
  t609 = extract<39:32>(v7364)
  t610 = extract<31:24>(v7364)
  t611 = extract<23:16>(v7364)
  t612 = extract<15:8>(v7364)
  t613 = extract<63:56>(v7674)
  t614 = extract<55:48>(v7674)
  t615 = extract<47:40>(v7674)
  t616 = extract<39:32>(v7674)
  t617 = extract<31:24>(v7674)
  t618 = extract<23:16>(v7674)
  t619 = extract<15:8>(v7674)
  t620 = (0xfffffff & extract<31:0>(v7516))
  t621 = extract<63:56>(v7882)
  t622 = extract<55:48>(v7882)
  t623 = extract<47:40>(v7882)
  t624 = extract<39:32>(v7882)
  t625 = extract<31:24>(v7882)
  t626 = extract<23:16>(v7882)
  t627 = extract<15:8>(v7882)
  t628 = extract<63:56>(v8004)
  t629 = extract<55:48>(v8004)
  t630 = extract<47:40>(v8004)
  t631 = extract<39:32>(v8004)
  t632 = extract<31:24>(v8004)
  t633 = extract<23:16>(v8004)
  t634 = extract<15:8>(v8004)
  t635 = extract<63:56>(v8100)
  t636 = extract<55:48>(v8100)
  t637 = extract<47:40>(v8100)
  t638 = extract<39:32>(v8100)
  t639 = extract<31:24>(v8100)
  t640 = extract<23:16>(v8100)
  t641 = extract<15:8>(v8100)
  t642 = (0x2307aa94 | extract<31:0>(v8135))
  t643 = (0x2307aa94 + extract<31:0>(v8135))
  t644 = (v8145 - v8137)
  t645 = (v8145 & 0xffffff)
  t646 = (v8156 & 0xffffff)
  t647 = extract<31:0>((v8224 + v8215))
  t648 = (0xa808f023 | extract<31:0>(v8215))
  t649 = (0x7aa94 - v8197)
  t650 = (v8205 - v8197)
  t651 = (v8240 + extract<31:0>(v8266))
  t652 = (v8285 & 0xffffff)
  t653 = (v8285 - v8243)
  t654 = (v8304 - extract<31:0>(v8283))
  t655 = (0xffffff & v8313)
  t656 = (0xada8 | extract<31:0>(v8351))
  t657 = (0x8f023 - v8296)
  t658 = (extract<31:0>(v8215) + extract<31:0>(v8266))
  t659 = (v8385 & 0xffffff)
  t660 = (extract<31:0>(v8408) & extract<31:0>(v8266))
  t661 = (v8410 | extract<31:0>(v8383))
  t662 = (v8322 - v8296)
  t663 = (v8243 + extract<31:0>(v8283))
  t664 = -(v8460)
  t665 = (v8469 & 0xffffff)
  t666 = (extract<31:0>(v8492) & extract<31:0>(v8283))
  t667 = (v8494 | extract<31:0>(v8441))
  t668 = (v8502 + v8360)
  t669 = (0xada8 + extract<31:0>(v8351))
  t670 = (v8519 + v8418)
  t671 = (v8528 - v8510)
  t672 = extract<63:56>(v8636)
  t673 = extract<55:48>(v8636)
  t674 = extract<47:40>(v8636)
  t675 = extract<39:32>(v8636)
  t676 = extract<31:24>(v8636)
  t677 = extract<23:16>(v8636)
  t678 = extract<15:8>(v8636)
  t679 = extract<63:56>(v8840)
  t680 = extract<55:48>(v8840)
  t681 = extract<47:40>(v8840)
  t682 = extract<39:32>(v8840)
  t683 = extract<31:24>(v8840)
  t684 = extract<23:16>(v8840)
  t685 = extract<15:8>(v8840)
  t686 = extract<63:56>(v8903)
  t687 = extract<55:48>(v8903)
  t688 = extract<47:40>(v8903)
  t689 = extract<39:32>(v8903)
  t690 = extract<31:24>(v8903)
  t691 = extract<23:16>(v8903)
  t692 = extract<15:8>(v8903)
  t693 = extract<31:0>(v9090)
  t694 = extract<63:56>(v9273)
  t695 = extract<55:48>(v9273)
  t696 = extract<47:40>(v9273)
  t697 = extract<39:32>(v9273)
  t698 = extract<31:24>(v9273)
  t699 = extract<23:16>(v9273)
  t700 = extract<15:8>(v9273)
  t701 = extract<63:56>(v9313)
  t702 = extract<55:48>(v9313)
  t703 = extract<47:40>(v9313)
  t704 = extract<39:32>(v9313)
  t705 = extract<31:24>(v9313)
  t706 = extract<23:16>(v9313)
  t707 = extract<15:8>(v9313)
  t708 = extract<31:0>(v9340)
  t709 = (v9342 & 0xe366fd1)
  t710 = (v9345 + v9345)
  t711 = extract<31:0>((v9340 + v9362))
  t712 = (v9364 & 0x3fffffff)
  t713 = -(v9353)
  t714 = extract<31:0>((v9340 + v9378))
  t715 = (v9386 + 0x2e366fd1)
  t716 = (v9389 & 0x3fffffff)
  t717 = (extract<31:0>(v9417) & 0x3b865cef)
  t718 = (v9369 - 0x2e366fd1)
  t719 = (v9398 - v9369)
  t720 = (extract<31:0>(v9408) + extract<31:0>(v9447))
  t721 = extract<31:0>((v9467 + v9475))
  t722 = (v9477 & 0x3fffffff)
  t723 = (v9477 - v9424)
  t724 = (v9490 - extract<31:0>(v9464))
  t725 = (0x3fffffff & v9499)
  t726 = (v9482 - 0x1dc32e77)
  t727 = (v9466 & 0x3fffffff)
  t728 = (v9424 + extract<31:0>(v9464))
  t729 = -(v9586)
  t730 = (v9595 & 0x3fffffff)
  t731 = (v9508 - v9482)
  t732 = extract<63:56>(v9630)
  t733 = extract<55:48>(v9630)
  t734 = extract<47:40>(v9630)
  t735 = extract<39:32>(v9630)
  t736 = extract<31:24>(v9630)
  t737 = extract<23:16>(v9630)
  t738 = extract<15:8>(v9630)
  t739 = extract<63:56>(v9643)
  t740 = extract<55:48>(v9643)
  t741 = extract<47:40>(v9643)
  t742 = extract<39:32>(v9643)
  t743 = extract<31:24>(v9643)
  t744 = extract<23:16>(v9643)
  t745 = extract<15:8>(v9643)
  t746 = extract<63:56>(v9656)
  t747 = extract<55:48>(v9656)
  t748 = extract<47:40>(v9656)
  t749 = extract<39:32>(v9656)
  t750 = extract<31:24>(v9656)
  t751 = extract<23:16>(v9656)
  t752 = extract<15:8>(v9656)
  t753 = extract<63:56>(v9669)
  t754 = extract<55:48>(v9669)
  t755 = extract<47:40>(v9669)
  t756 = extract<39:32>(v9669)
  t757 = extract<31:24>(v9669)
  t758 = extract<23:16>(v9669)
  t759 = extract<15:8>(v9669)
  t760 = extract<63:56>(v9695)
  t761 = extract<55:48>(v9695)
  t762 = extract<47:40>(v9695)
  t763 = extract<39:32>(v9695)
  t764 = extract<31:24>(v9695)
  t765 = extract<23:16>(v9695)
  t766 = extract<15:8>(v9695)
  t767 = extract<63:56>(v9708)
  t768 = extract<55:48>(v9708)
  t769 = extract<47:40>(v9708)
  t770 = extract<39:32>(v9708)
  t771 = extract<31:24>(v9708)
  t772 = extract<23:16>(v9708)
  t773 = extract<15:8>(v9708)
  t774 = extract<63:56>(v9721)
  t775 = extract<55:48>(v9721)
  t776 = extract<47:40>(v9721)
  t777 = extract<39:32>(v9721)
  t778 = extract<31:24>(v9721)
  t779 = extract<23:16>(v9721)
  t780 = extract<15:8>(v9721)
  t781 = extract<63:56>(v8994)
  t782 = extract<55:48>(v8994)
  t783 = extract<47:40>(v8994)
  t784 = extract<39:32>(v8994)
  t785 = extract<31:24>(v8994)
  t786 = extract<23:16>(v8994)
  t787 = extract<15:8>(v8994)
  t788 = (((((((v9441 == 1) ? 0x1 : 0x0) & ((v9568 == 1) ? 0x1 : 0x0)) | ((v9555 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9532)) - (((((~(v9622) & ~(v9626)) == 1) ? 0x1 : 0x0) | ((((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0) & ((v9609 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9539) & 0xa))) + 0x5)
  t789 = zext<?>(v9820)
  t790 = extract<63:56>(v9897)
  t791 = extract<55:48>(v9897)
  t792 = extract<47:40>(v9897)
  t793 = extract<39:32>(v9897)
  t794 = extract<31:24>(v9897)
  t795 = extract<23:16>(v9897)
  t796 = extract<15:8>(v9897)
  t797 = extract<63:56>(v9964)
  t798 = extract<55:48>(v9964)
  t799 = extract<47:40>(v9964)
  t800 = extract<39:32>(v9964)
  t801 = extract<31:24>(v9964)
  t802 = extract<23:16>(v9964)
  t803 = extract<15:8>(v9964)
  t804 = extract<63:56>(v9985)
  t805 = extract<55:48>(v9985)
  t806 = extract<47:40>(v9985)
  t807 = extract<39:32>(v9985)
  t808 = extract<31:24>(v9985)
  t809 = extract<23:16>(v9985)
  t810 = extract<15:8>(v9985)
  t811 = extract<63:56>(v10234)
  t812 = extract<55:48>(v10234)
  t813 = extract<47:40>(v10234)
  t814 = extract<39:32>(v10234)
  t815 = extract<31:24>(v10234)
  t816 = extract<23:16>(v10234)
  t817 = extract<15:8>(v10234)
  t818 = extract<63:56>(v10264)
  t819 = extract<55:48>(v10264)
  t820 = extract<47:40>(v10264)
  t821 = extract<39:32>(v10264)
  t822 = extract<31:24>(v10264)
  t823 = extract<23:16>(v10264)
  t824 = extract<15:8>(v10264)
  t825 = extract<7:0>(v10419)
  t826 = (0x2 * extract<7:0>(v10419))
  t827 = (0x3 * extract<7:0>(v10419))
  t828 = (0x4 * extract<7:0>(v10419))
  t829 = (0x5 * extract<7:0>(v10419))
  t830 = (0x6 * extract<7:0>(v10419))
  t831 = (0x7 * extract<7:0>(v10419))
  t832 = (0x8 * extract<7:0>(v10419))
  t833 = (0x9 * extract<7:0>(v10419))
  t834 = (0xa * extract<7:0>(v10419))
  t835 = (0xb * extract<7:0>(v10419))
  t836 = (0xc * extract<7:0>(v10419))
  t837 = (0xd * extract<7:0>(v10419))
  t838 = (0xe * extract<7:0>(v10419))
  t839 = (0xf * extract<7:0>(v10419))
  t840 = (0x10 * extract<7:0>(v10419))
  t841 = (0x11 * extract<7:0>(v10419))
  t842 = (0x12 * extract<7:0>(v10419))
  t843 = (0x13 * extract<7:0>(v10419))
  t844 = (0x14 * extract<7:0>(v10419))
  t845 = (0x15 * extract<7:0>(v10419))
  t846 = (0x16 * extract<7:0>(v10419))
  t847 = (0x17 * extract<7:0>(v10419))
  t848 = (0x18 * extract<7:0>(v10419))
  t849 = (0x19 * extract<7:0>(v10419))
  t850 = (0x1a * extract<7:0>(v10419))
  t851 = (0x1b * extract<7:0>(v10419))
  t852 = (0x1c * extract<7:0>(v10419))
  t853 = (0x1d * extract<7:0>(v10419))
  t854 = (0x1e * extract<7:0>(v10419))
  t855 = (0x1f * extract<7:0>(v10419))
  t856 = (0x20 * extract<7:0>(v10419))
  t857 = (0x21 * extract<7:0>(v10419))
  t858 = (0x22 * extract<7:0>(v10419))
  t859 = (0x23 * extract<7:0>(v10419))
  t860 = (0x24 * extract<7:0>(v10419))
  t861 = (0x25 * extract<7:0>(v10419))
  t862 = (0x26 * extract<7:0>(v10419))
  t863 = (0x27 * extract<7:0>(v10419))
  t864 = (0x28 * extract<7:0>(v10419))
  t865 = (0x29 * extract<7:0>(v10419))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140effecc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14079a188: mov rbp, rsp
    rbp = v2770;

    // 0x14079a192: mov rdi, r12
    rdi = v2673;

    // 0x14079a195: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14079a1a1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14079a1b7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14079a1d9: mov r12, rcx
    r12 = v2835;

    // 0x14079a1f0: mov r8, rax
    r8 = v2856;

    // 0x14079a1f3: mov r11, rax
    r11 = v2856;

    // 0x14079a1f6: xor r8, rsi
    r8 = v2858;

    // 0x14079a1fd: mov rdx, r8
    rdx = v2871;

    // 0x14079a20f: mov rax, r8
    rax = v2871;

    // 0x14079a21a: shr rax, cl
    rax = v2905;

    // 0x14079a22e: mov r8, r11
    r8 = v2862;

    // 0x14079a231: mov rbx, r11
    rbx = v2862;

    // 0x14079a234: xor r8, rsi
    r8 = v2932;

    // 0x14079a23b: mov rdx, r8
    rdx = v2945;

    // 0x14079a242: mov r11, r8
    r11 = v2945;

    // 0x14079a253: mov r13, r9
    r13 = v2978;

    // 0x14079a283: mov r8, rbx
    r8 = v2936;

    // 0x14079a286: xor r8, rax
    r8 = v3030;

    // 0x14079a28d: mov rdx, r8
    rdx = v3052;

    // 0x14079a294: mov r9, r8
    r9 = v3052;

    // 0x14079a2d7: mov r8, rbx
    r8 = v2936;

    // 0x14079a2da: xor r8, rsi
    r8 = v3147;

    // 0x14079a2e1: mov rdx, r8
    rdx = v3158;

    // 0x14079a2e8: mov r9, r8
    r9 = v3158;

    // 0x14079a333: mov r12, r10
    r12 = v2822;

    // 0x14079a36a: mov r13, rsi
    r13 = v3330;

    // 0x14079a389: sub rax, rcx
    rax = v3349;

    // 0x14079a38c: add rcx, r8
    rcx = v3347;

    // 0x14079a38f: or r13, rdx
    r13 = v3270;

    // 0x14079a392: imul rax, r13
    rax = v3368;

    // 0x14079a3a5: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x14079a3af: mov rsi, qword ptr [rdi + 8]
    rsi = v2048;

    // 0x14079a3ba: mov rsi, qword ptr [rdi + 0x30]
    rsi = v2050;

    // 0x14079a3ca: mov r9, qword ptr [rdi + 0x50]
    r9 = v2054;

    // 0x14079a3ce: mov rsi, qword ptr [rdi + 0x88]
    rsi = v2058;

    // 0x14079a3dc: mov rsi, qword ptr [rdi + 0xc0]
    rsi = v2390;

    // 0x14079a3ea: mov rsi, qword ptr [rdi + 0xe8]
    rsi = v2051;

    // 0x14079a3f8: mov rsi, qword ptr [rdi + 0xf8]
    rsi = v2053;

    // 0x14079a403: mov rsi, qword ptr [rdi + 0x120]
    rsi = v2057;

    // 0x14079a411: mov rsi, qword ptr [rdi + 0x158]
    rsi = v2059;

    // 0x14079a43b: mov rsi, qword ptr [rdi + 0x170]
    rsi = v2049;

    // 0x14079a450: mov r15, qword ptr [rdi + 0x150]
    r15 = v2403;

    // 0x14079a464: mov rdx, r9
    rdx = v3464;

    // 0x14079a467: xor rdx, rax
    rdx = t1;

    // 0x14079a46a: imul rdx, rax
    rdx = t2;

    // 0x14079a46e: mov rsi, rdx
    rsi = v3614;

    // 0x14079a471: shr rsi, 0x3c
    rsi = t3;

    // 0x14079a480: mov r14, rdx
    r14 = v3614;

    // 0x14079a485: shr r14, cl
    r14 = t4;

    // 0x14079a488: mov ecx, esi
    rcx = t5;

    // 0x14079a48a: shr r14, cl
    r14 = t6;

    // 0x14079a48d: xor r14, rdx
    r14 = t7;

    // 0x14079a490: imul r14, rax
    r14 = t8;

    // 0x14079a49e: mov rdx, r9
    rdx = v3464;

    // 0x14079a4a1: mov r11, r9
    r11 = v3464;

    // 0x14079a4ab: xor rdx, r8
    rdx = t9;

    // 0x14079a4ae: imul rdx, r8
    rdx = t10;

    // 0x14079a4b2: mov rsi, rdx
    rsi = v3700;

    // 0x14079a4b5: shr rsi, 0x3c
    rsi = t11;

    // 0x14079a4b9: mov rax, rdx
    rax = v3700;

    // 0x14079a4be: shr rax, cl
    rax = t12;

    // 0x14079a4c1: mov ecx, esi
    rcx = t13;

    // 0x14079a4c3: shr rax, cl
    rax = t14;

    // 0x14079a4c6: xor rax, rdx
    rax = t15;

    // 0x14079a4d3: mov r10, r11
    r10 = v3680;

    // 0x14079a4d6: xor r10, r9
    r10 = t16;

    // 0x14079a4d9: imul r10, r9
    r10 = t17;

    // 0x14079a4dd: mov rsi, r10
    rsi = v3752;

    // 0x14079a4e0: shr rsi, 0x3c
    rsi = t18;

    // 0x14079a4e4: mov rdx, r10
    rdx = v3752;

    // 0x14079a4f0: shr rdx, cl
    rdx = t19;

    // 0x14079a4f3: mov ecx, esi
    rcx = t20;

    // 0x14079a4f5: shr rdx, cl
    rdx = t21;

    // 0x14079a4f8: imul rax, r8
    rax = t22;

    // 0x14079a506: xor r11, r8
    r11 = t23;

    // 0x14079a509: imul r11, r8
    r11 = t24;

    // 0x14079a50d: mov rsi, r11
    rsi = v3803;

    // 0x14079a510: shr rsi, 0x3c
    rsi = t25;

    // 0x14079a514: mov rbx, r11
    rbx = v3803;

    // 0x14079a519: shr rbx, cl
    rbx = t26;

    // 0x14079a51c: mov ecx, esi
    rcx = t27;

    // 0x14079a51e: shr rbx, cl
    rbx = t28;

    // 0x14079a521: xor rdx, r10
    rdx = t29;

    // 0x14079a524: imul rdx, r9
    rdx = t30;

    // 0x14079a528: xor rbx, r11
    rbx = t31;

    // 0x14079a52b: imul rbx, r8
    rbx = t32;

    // 0x14079a535: mov r8, rcx
    r8 = v3861;

    // 0x14079a546: xor rax, r14
    rax = t33;

    // 0x14079a549: xor rdx, r14
    rdx = t34;

    // 0x14079a54c: xor rbx, r14
    rbx = t35;

    // 0x14079a55b: xor rcx, rbx
    rcx = t36;

    // 0x14079a55e: setne sil
    rsi = t37;

    // 0x14079a575: xor rsi, rdx
    rsi = t38;

    // 0x14079a578: setne dil
    rdi = t39;

    // 0x14079a592: setne dil
    rdi = t40;

    // 0x14079a59d: sete r9b
    r9 = t41;

    // 0x14079a5a3: or rsi, rcx
    rsi = t42;

    // 0x14079a5a6: sete al
    rax = t43;

    // 0x14079a5b6: mov r11, qword ptr [rbp - 0x20]
    r11 = v2978;

    // 0x14079a5ca: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3227;

    // 0x14079a5d2: mov r14, qword ptr [rbp - 0x18]
    r14 = v3349;

    // 0x14079a5d6: mov rcx, r14
    rcx = v4061;

    // 0x14079a5d9: sub rcx, rdx
    rcx = v4063;

    // 0x14079a5e3: add rdx, rsi
    rdx = v4073;

    // 0x14079a5e6: imul rcx, r13
    rcx = v4065;

    // 0x14079a616: and r9d, eax
    r9 = t44;

    // 0x14079a677: or r9, r8
    r9 = t45;

    // 0x14079a67e: mov rsi, r9
    rsi = v4239;

    // 0x14079a681: mov rax, qword ptr [rbp - 0x50]
    rax = v3438;

    // 0x14079a685: imul rsi, rax
    rsi = t46;

    // 0x14079a69d: imul rdx, rax
    rdx = t47;

    // 0x14079a6ab: mov rax, rsi
    rax = v4261;

    // 0x14079a6ae: imul rax, r8
    rax = t48;

    // 0x14079a6b9: add rdx, rax
    rdx = t49;

    // 0x14079a6c3: add r15, rdx
    r15 = t50;

    // 0x14079a6cd: mov rax, rdi
    rax = v4177;

    // 0x14079a6d4: mov rdx, r14
    rdx = v4061;

    // 0x14079a6d7: sub rdx, rax
    rdx = v4352;

    // 0x14079a6e1: add rax, rdi
    rax = v4362;

    // 0x14079a6eb: imul rdx, r13
    rdx = v4354;

    // 0x14079a70d: mov rax, r14
    rax = v4061;

    // 0x14079a710: sub rax, rcx
    rax = v4426;

    // 0x14079a713: add rcx, rdi
    rcx = v4362;

    // 0x14079a71d: imul rax, r13
    rax = v4428;

    // 0x14079a72c: mov rax, r14
    rax = v4061;

    // 0x14079a72f: sub rax, r10
    rax = v4474;

    // 0x14079a732: add r10, rdi
    r10 = v4362;

    // 0x14079a739: imul rax, r13
    rax = v4476;

    // 0x14079a779: mov rax, qword ptr [rbp - 0x90]
    rax = v3479;

    // 0x14079a7c1: mov rax, r14
    rax = v4061;

    // 0x14079a7c4: mov rcx, r14
    rcx = v4061;

    // 0x14079a7c7: sub rcx, r15
    rcx = v4655;

    // 0x14079a7ca: imul rcx, r13
    rcx = v4657;

    // 0x14079a7d9: sub rax, rdx
    rax = v4653;

    // 0x14079a7dc: imul rax, r13
    rax = v4684;

    // 0x14079a801: mov rax, rdi
    rax = v4362;

    // 0x14079a804: add r15, rdi
    r15 = v4362;

    // 0x14079a807: add rdx, rdi
    rdx = v4362;

    // 0x14079a81f: add rcx, rax
    rcx = v4765;

    // 0x14079a822: mov r8, rcx
    r8 = v4777;

    // 0x14079a83f: imul r8, qword ptr [rbp - 0x10]
    r8 = v4785;

    // 0x14079a844: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x14079a851: imul rax, qword ptr [rbp - 0x40]
    rax = v4828;

    // 0x14079a8d7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2807;

    // 0x14079a8de: mov rbx, rdx
    rbx = v4992;

    // 0x14079a8e4: mov rcx, rdx
    rcx = v4992;

    // 0x14079a8e7: mov r12, rdx
    r12 = v4992;

    // 0x14079a8f8: mov r9, rdx
    r9 = v5021;

    // 0x14079a906: add r9, r14
    r9 = v5034;

    // 0x14079a910: mov r8, rsi
    r8 = v5046;

    // 0x14079a917: add r8, r9
    r8 = v5038;

    // 0x14079a92a: mov rdi, rax
    rdi = v5076;

    // 0x14079a935: add rax, rax
    rax = v5087;

    // 0x14079a942: add r8, r10
    r8 = v5102;

    // 0x14079a945: mov r10, r8
    r10 = v5104;

    // 0x14079a948: sub r8, rax
    r8 = v5104;

    // 0x14079a959: add rcx, rax
    rcx = v5122;

    // 0x14079a960: add rdx, rcx
    rdx = v5130;

    // 0x14079a967: mov rax, r12
    rax = v5005;

    // 0x14079a975: add rax, rsi
    rax = v5153;

    // 0x14079a978: add rax, rdx
    rax = v5145;

    // 0x14079a97b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4857;

    // 0x14079a982: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4897;

    // 0x14079a98e: imul r11, qword ptr [rbp - 0x40]
    r11 = v4982;

    // 0x14079a9a0: mov rdx, rdi
    rdx = v5083;

    // 0x14079a9af: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4364;

    // 0x14079a9b6: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4383;

    // 0x14079a9db: mov rax, qword ptr [rbp - 0x68]
    rax = v3505;

    // 0x14079a9df: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4436;

    // 0x14079a9e6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4455;

    // 0x14079aa04: mov rax, qword ptr [rbp - 0x48]
    rax = v4484;

    // 0x14079aa08: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4503;

    // 0x14079aa13: mov rax, rdx
    rax = v5221;

    // 0x14079aa4d: mov rax, qword ptr [rbp - 0xa0]
    rax = v4665;

    // 0x14079aa9a: mov r8, rcx
    r8 = v5512;

    // 0x14079aaab: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3464;

    // 0x14079aab2: xor rdi, rdx
    rdi = t51;

    // 0x14079aab5: imul rdi, rdx
    rdi = t52;

    // 0x14079aab9: mov rsi, rdi
    rsi = v5537;

    // 0x14079aabc: shr rsi, 0x3c
    rsi = t53;

    // 0x14079aac0: mov r13, rdi
    r13 = v5537;

    // 0x14079aac9: shr r13, cl
    r13 = t54;

    // 0x14079aacc: mov ecx, esi
    rcx = t55;

    // 0x14079aace: shr r13, cl
    r13 = t56;

    // 0x14079aad1: add r8, rax
    r8 = v5520;

    // 0x14079aadb: mov rax, qword ptr [rbp - 0x18]
    rax = v4692;

    // 0x14079aadf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4744;

    // 0x14079aaea: xor r13, rdi
    r13 = t57;

    // 0x14079aaed: imul r13, rdx
    r13 = t58;

    // 0x14079aaf1: xor r13, qword ptr [rbp - 0xf0]
    r13 = t59;

    // 0x14079aaf8: mov rax, qword ptr [rbp - 0x138]
    rax = v3929;

    // 0x14079aaff: or rax, qword ptr [rbp - 0x78]
    rax = t60;

    // 0x14079ab03: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3995;

    // 0x14079ab0a: or rcx, qword ptr [rbp - 0x148]
    rcx = t61;

    // 0x14079ab11: or rax, rcx
    rax = t62;

    // 0x14079ab14: mov r10, rax
    r10 = v5632;

    // 0x14079ab28: mov r15, qword ptr [rbp - 0x58]
    r15 = v3451;

    // 0x14079ab2c: mov rdi, r15
    rdi = v5654;

    // 0x14079ab36: mov rdx, rdi
    rdx = v5665;

    // 0x14079ab3d: mov rsi, rdi
    rsi = v5665;

    // 0x14079ab60: mov r8, r15
    r8 = v5654;

    // 0x14079ab6a: mov rdx, r8
    rdx = v5722;

    // 0x14079ab71: mov rax, r8
    rax = v5722;

    // 0x14079ab7c: shr rax, cl
    rax = v5739;

    // 0x14079aba0: mov rdi, r15
    rdi = v5654;

    // 0x14079abaa: mov rdx, rdi
    rdx = v5793;

    // 0x14079abb1: mov r9, rdi
    r9 = v5793;

    // 0x14079abe3: mov rcx, r15
    rcx = v5654;

    // 0x14079abed: mov rdx, rcx
    rdx = v5871;

    // 0x14079abf4: mov r8, rcx
    r8 = v5871;

    // 0x14079abf7: mov r9, rcx
    r9 = v5871;

    // 0x14079ac1c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4140;

    // 0x14079ac23: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3570;

    // 0x14079ac2a: imul rdx, rcx
    rdx = t63;

    // 0x14079ac3f: imul rsi, rdx
    rsi = t64;

    // 0x14079ac54: mov rdx, rcx
    rdx = v5935;

    // 0x14079ac57: imul rdx, r8
    rdx = t65;

    // 0x14079ac5b: add rdx, rsi
    rdx = t66;

    // 0x14079ac65: add r11, rdx
    r11 = t67;

    // 0x14079ac76: sub rdx, r13
    rdx = t68;

    // 0x14079ac79: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3260;

    // 0x14079ac88: imul rdx, r10
    rdx = t69;

    // 0x14079ac8c: mov r8, rdx
    r8 = v6040;

    // 0x14079acac: mov r9, rax
    r9 = v6091;

    // 0x14079acbd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2936;

    // 0x14079acc1: xor rcx, rax
    rcx = v6111;

    // 0x14079acc8: mov rdx, rcx
    rdx = v6122;

    // 0x14079accf: mov rdi, rcx
    rdi = v6122;

    // 0x14079acd2: mov rsi, rcx
    rsi = v6122;

    // 0x14079aceb: mov rax, qword ptr [rbp - 0x180]
    rax = v3412;

    // 0x14079acf2: add rax, r13
    rax = t70;

    // 0x14079acf9: add r13, r8
    r13 = t71;

    // 0x14079acfc: sub rdi, r13
    rdi = t72;

    // 0x14079ad09: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2807;

    // 0x14079ad10: mov r11, rsi
    r11 = v6214;

    // 0x14079ad13: xor r11, r10
    r11 = v6212;

    // 0x14079ad1a: mov rdx, r11
    rdx = v6225;

    // 0x14079ad27: mov r8, r11
    r8 = v6225;

    // 0x14079ad3e: add r15, rdi
    r15 = t73;

    // 0x14079ad52: mov r10, rsi
    r10 = v6214;

    // 0x14079ad55: mov r14, rsi
    r14 = v6214;

    // 0x14079ad58: xor r10, rdi
    r10 = v6296;

    // 0x14079ad5f: mov rdx, r10
    rdx = v6309;

    // 0x14079ad66: mov r11, r10
    r11 = v6309;

    // 0x14079ad84: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3270;

    // 0x14079ad8b: add r13, r15
    r13 = v6196;

    // 0x14079ad98: sub rdx, r13
    rdx = t74;

    // 0x14079ada2: imul rdx, rcx
    rdx = v6389;

    // 0x14079ada6: mov r9, rdx
    r9 = v6410;

    // 0x14079adce: mov r11, r14
    r11 = v6300;

    // 0x14079add1: mov r12, r14
    r12 = v6300;

    // 0x14079add4: xor r11, r10
    r11 = v6439;

    // 0x14079addb: mov rdx, r11
    rdx = v6452;

    // 0x14079ade2: mov r14, r11
    r14 = v6452;

    // 0x14079adec: shr r14, cl
    r14 = v6469;

    // 0x14079ae0b: mov r15, rdx
    r15 = v6520;

    // 0x14079ae1f: mov r11, r12
    r11 = v6443;

    // 0x14079ae22: xor r11, r10
    r11 = v6535;

    // 0x14079ae29: mov rdx, r11
    rdx = v6546;

    // 0x14079ae30: mov r14, r11
    r14 = v6546;

    // 0x14079ae74: mov r14, r12
    r14 = v6443;

    // 0x14079ae77: xor r14, r11
    r14 = v6641;

    // 0x14079ae7e: mov rdx, r14
    rdx = v6652;

    // 0x14079ae85: mov r15, r14
    r15 = v6652;

    // 0x14079ae9c: sub r15, r13
    r15 = t75;

    // 0x14079aea6: sub r15, r9
    r15 = t76;

    // 0x14079aeb3: add r12, r15
    r12 = t77;

    // 0x14079aec4: lea rax, [r9 + r12]
    rax = v6414;

    // 0x14079aecf: add rax, r13
    rax = t78;

    // 0x14079aedc: sub rcx, rax
    rcx = t79;

    // 0x14079aedf: mov r8, rcx
    r8 = v6787;

    // 0x14079aeec: mov r11, qword ptr [rbp - 0x158]
    r11 = v3531;

    // 0x14079aef3: mov r15, r11
    r15 = v6799;

    // 0x14079aef6: xor r15, rdi
    r15 = t80;

    // 0x14079aef9: imul r15, rdi
    r15 = t81;

    // 0x14079aefd: mov rdx, r15
    rdx = v6810;

    // 0x14079af00: shr rdx, 0x3c
    rdx = t82;

    // 0x14079af04: mov rsi, rbx
    rsi = v6025;

    // 0x14079af0d: mov r14, r15
    r14 = v6810;

    // 0x14079af12: shr r14, cl
    r14 = t83;

    // 0x14079af15: mov ecx, edx
    rcx = t84;

    // 0x14079af17: shr r14, cl
    r14 = t85;

    // 0x14079af1a: xor r14, r15
    r14 = t86;

    // 0x14079af27: mov r10, r11
    r10 = v6799;

    // 0x14079af2a: mov rbx, r11
    rbx = v6799;

    // 0x14079af2d: xor r10, r15
    r10 = t87;

    // 0x14079af30: imul r10, r15
    r10 = t88;

    // 0x14079af34: mov r11, r10
    r11 = v6883;

    // 0x14079af37: shr r11, 0x3c
    r11 = t89;

    // 0x14079af3b: mov rdx, r10
    rdx = v6883;

    // 0x14079af40: shr rdx, cl
    rdx = t90;

    // 0x14079af43: mov ecx, r11d
    rcx = t91;

    // 0x14079af46: shr rdx, cl
    rdx = t92;

    // 0x14079af49: imul r14, rdi
    r14 = t93;

    // 0x14079af4d: xor rdx, r10
    rdx = t94;

    // 0x14079af50: imul rdx, r15
    rdx = t95;

    // 0x14079af56: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4857;

    // 0x14079af72: xor rdx, r14
    rdx = t96;

    // 0x14079af85: sete r9b
    r9 = t97;

    // 0x14079af9a: mov r10, rbx
    r10 = v6874;

    // 0x14079af9d: mov r15, rbx
    r15 = v6874;

    // 0x14079afa0: xor r10, rdi
    r10 = t98;

    // 0x14079afa3: imul r10, rdi
    r10 = t99;

    // 0x14079afa7: mov rdx, r10
    rdx = v7021;

    // 0x14079afaa: shr rdx, 0x3c
    rdx = t100;

    // 0x14079afae: mov r11, r10
    r11 = v7021;

    // 0x14079afb3: shr r11, cl
    r11 = t101;

    // 0x14079afb6: mov ecx, edx
    rcx = t102;

    // 0x14079afb8: shr r11, cl
    r11 = t103;

    // 0x14079afbb: xor r11, r10
    r11 = t104;

    // 0x14079afbe: imul r11, rdi
    r11 = t105;

    // 0x14079afc2: xor r11, r14
    r11 = t106;

    // 0x14079afd2: sete bl
    rbx = t107;

    // 0x14079afe2: mov r10, r15
    r10 = v7012;

    // 0x14079afe5: mov rdi, r15
    rdi = v7012;

    // 0x14079afe8: xor r10, r8
    r10 = t108;

    // 0x14079afeb: imul r10, r8
    r10 = t109;

    // 0x14079afef: mov rdx, r10
    rdx = v7102;

    // 0x14079aff2: shr rdx, 0x3c
    rdx = t110;

    // 0x14079aff6: mov r11, r10
    r11 = v7102;

    // 0x14079affb: shr r11, cl
    r11 = t111;

    // 0x14079affe: mov ecx, edx
    rcx = t112;

    // 0x14079b000: shr r11, cl
    r11 = t113;

    // 0x14079b003: xor r11, r10
    r11 = t114;

    // 0x14079b006: imul r11, r8
    r11 = t115;

    // 0x14079b00a: mov r15d, r9d
    r15 = t116;

    // 0x14079b00d: and r15b, bl
    r15 = t117;

    // 0x14079b010: and r15b, sil
    r15 = t118;

    // 0x14079b013: xor r11, r14
    r11 = t119;

    // 0x14079b025: sete dl
    rdx = t120;

    // 0x14079b028: mov esi, edx
    rsi = t121;

    // 0x14079b03a: xor rdi, r8
    rdi = t122;

    // 0x14079b03d: imul rdi, r8
    rdi = t123;

    // 0x14079b041: mov rdx, rdi
    rdx = v7209;

    // 0x14079b044: shr rdx, 0x3c
    rdx = t124;

    // 0x14079b048: mov r11, rdi
    r11 = v7209;

    // 0x14079b04d: shr r11, cl
    r11 = t125;

    // 0x14079b050: mov ecx, edx
    rcx = t126;

    // 0x14079b052: shr r11, cl
    r11 = t127;

    // 0x14079b055: xor r11, rdi
    r11 = t128;

    // 0x14079b058: imul r11, r8
    r11 = t129;

    // 0x14079b05c: xor r11, r14
    r11 = t130;

    // 0x14079b05f: sub r11, r13
    r11 = t131;

    // 0x14079b062: sub r11, qword ptr [rbp - 0x1a0]
    r11 = t132;

    // 0x14079b069: sub r11, r12
    r11 = v7269;

    // 0x14079b06c: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6956;

    // 0x14079b073: sub r11, rdx
    r11 = v7277;

    // 0x14079b080: add rax, r11
    rax = t133;

    // 0x14079b083: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6040;

    // 0x14079b087: add rcx, qword ptr [rbp - 0x80]
    rcx = t134;

    // 0x14079b08b: add rcx, qword ptr [rbp - 0x28]
    rcx = v7307;

    // 0x14079b08f: add rcx, qword ptr [rbp - 0x1a8]
    rcx = t135;

    // 0x14079b096: add rcx, rdx
    rcx = v7323;

    // 0x14079b099: mov rdx, rcx
    rdx = v7331;

    // 0x14079b0a6: add rcx, rdx
    rcx = t136;

    // 0x14079b0b4: add rcx, rax
    rcx = v7343;

    // 0x14079b0c9: mov r8, qword ptr [rbp - 0x110]
    r8 = v3425;

    // 0x14079b0d0: imul rsi, r8
    rsi = t137;

    // 0x14079b0d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v4239;

    // 0x14079b0d8: imul r10, r8
    r10 = t138;

    // 0x14079b0e6: mov rax, r10
    rax = v7395;

    // 0x14079b0e9: imul rax, rcx
    rax = t139;

    // 0x14079b0ed: add rax, rsi
    rax = t140;

    // 0x14079b0f0: imul r10, rdx
    r10 = t141;

    // 0x14079b0f8: imul rdx, r8
    rdx = t142;

    // 0x14079b0fc: imul r8, rcx
    r8 = t143;

    // 0x14079b100: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3260;

    // 0x14079b10f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5430;

    // 0x14079b116: mov rsi, r14
    rsi = v7448;

    // 0x14079b11c: add rdx, r10
    rdx = t144;

    // 0x14079b11f: add rsi, rdx
    rsi = t145;

    // 0x14079b122: mov r15, qword ptr [rbp - 0x58]
    r15 = v6091;

    // 0x14079b12a: sub r10, rsi
    r10 = v7415;

    // 0x14079b12d: add r10, r8
    r10 = t146;

    // 0x14079b132: mov r13, rdi
    r13 = v7429;

    // 0x14079b13b: mov r8, qword ptr [rbp - 0x68]
    r8 = v3505;

    // 0x14079b13f: mov rdi, r8
    rdi = v7516;

    // 0x14079b142: shr rdi, cl
    rdi = t147;

    // 0x14079b145: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5279;

    // 0x14079b150: add rbx, qword ptr [rbp - 0x1b0]
    rbx = v5221;

    // 0x14079b157: add rdi, rdx
    rdi = t148;

    // 0x14079b15a: add rbx, rdx
    rbx = v7459;

    // 0x14079b15d: add rax, rsi
    rax = v7407;

    // 0x14079b160: sub rdi, rsi
    rdi = v7544;

    // 0x14079b163: sub rbx, rsi
    rbx = v7552;

    // 0x14079b166: mov r12, qword ptr [rbp - 0x60]
    r12 = v6397;

    // 0x14079b16a: imul rdi, r12
    rdi = v7568;

    // 0x14079b16e: add rax, rdi
    rax = t149;

    // 0x14079b171: mov rdx, r10
    rdx = v7489;

    // 0x14079b174: sub rdx, rdi
    rdx = t150;

    // 0x14079b177: sub rbx, rdi
    rbx = t151;

    // 0x14079b17a: mov rcx, rdx
    rcx = v7600;

    // 0x14079b17d: mov r10, qword ptr [rbp - 0x30]
    r10 = v6742;

    // 0x14079b185: add rax, rcx
    rax = v7590;

    // 0x14079b188: sub rbx, rcx
    rbx = v7608;

    // 0x14079b18b: sub rdx, rcx
    rdx = v7600;

    // 0x14079b18e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6943;

    // 0x14079b196: add rax, rbx
    rax = v7624;

    // 0x14079b199: sub rdx, rbx
    rdx = v7640;

    // 0x14079b1a0: add rdx, rax
    rdx = v7654;

    // 0x14079b1b7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3438;

    // 0x14079b1bb: imul rax, rcx
    rax = t152;

    // 0x14079b1bf: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4261;

    // 0x14079b1d0: imul rsi, rdx
    rsi = t153;

    // 0x14079b1d4: add rsi, rax
    rsi = t154;

    // 0x14079b1e4: and eax, r8d
    rax = t155;

    // 0x14079b1e7: add rax, qword ptr [rbp - 0x1c0]
    rax = t156;

    // 0x14079b1ee: imul rcx, rdx
    rcx = t157;

    // 0x14079b1f2: mov rdi, rcx
    rdi = v7757;

    // 0x14079b1f5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4327;

    // 0x14079b200: add rsi, rcx
    rsi = v7716;

    // 0x14079b203: sub rax, rcx
    rax = v7749;

    // 0x14079b206: mov rdx, rcx
    rdx = v7765;

    // 0x14079b209: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4293;

    // 0x14079b210: sub rcx, rdx
    rcx = v7787;

    // 0x14079b213: add rcx, rdi
    rcx = t158;

    // 0x14079b216: imul rax, r12
    rax = v7777;

    // 0x14079b21a: add rsi, rax
    rsi = t159;

    // 0x14079b21d: sub rcx, rax
    rcx = t160;

    // 0x14079b220: or r10, r11
    r10 = v7648;

    // 0x14079b223: mov rax, r10
    rax = v7825;

    // 0x14079b226: mov r11, r10
    r11 = v7825;

    // 0x14079b234: or rax, r9
    rax = v7353;

    // 0x14079b23b: mov rdi, rax
    rdi = v7858;

    // 0x14079b242: add rcx, rsi
    rcx = v7809;

    // 0x14079b24c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3464;

    // 0x14079b253: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t161;

    // 0x14079b264: add rax, rcx
    rax = t162;

    // 0x14079b26d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3330;

    // 0x14079b286: mov r10, rsi
    r10 = v7925;

    // 0x14079b28b: or rdi, r12
    rdi = v7584;

    // 0x14079b298: or rsi, rdi
    rsi = v7973;

    // 0x14079b29b: imul rsi, rax
    rsi = v7913;

    // 0x14079b29f: add rsi, qword ptr [rbp - 0x100]
    rsi = t163;

    // 0x14079b2b0: or rcx, r10
    rcx = v7964;

    // 0x14079b2b3: or rcx, r12
    rcx = v7584;

    // 0x14079b2b6: or rcx, r9
    rcx = v8037;

    // 0x14079b2b9: or rcx, r11
    rcx = v8044;

    // 0x14079b2bc: or rcx, r15
    rcx = v8051;

    // 0x14079b2c9: imul rax, rcx
    rax = v8065;

    // 0x14079b2da: mov rdx, rcx
    rdx = v8073;

    // 0x14079b2ea: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3492;

    // 0x14079b2f1: imul rax, rdi
    rax = t164;

    // 0x14079b2f5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4239;

    // 0x14079b2f9: imul rcx, rdi
    rcx = t165;

    // 0x14079b30b: mov r13, rcx
    r13 = v8100;

    // 0x14079b30e: imul r13, r9
    r13 = t166;

    // 0x14079b312: add r13, rax
    r13 = t167;

    // 0x14079b315: mov r10, r14
    r10 = v7448;

    // 0x14079b31b: mov r8, qword ptr [rbp - 0x158]
    r8 = v3531;

    // 0x14079b322: or ecx, r8d
    rcx = t168;

    // 0x14079b325: add r14d, r8d
    r14 = t169;

    // 0x14079b328: mov esi, r14d
    rsi = t169;

    // 0x14079b32b: sub r14d, ecx
    r14 = t170;

    // 0x14079b32e: imul rdx, qword ptr [rbp - 0x70]
    rdx = v2794;

    // 0x14079b33e: imul r11, rdi
    r11 = t171;

    // 0x14079b34c: and esi, edi
    rsi = t172;

    // 0x14079b34e: and r14d, edi
    r14 = t173;

    // 0x14079b351: mov r12, r8
    r12 = v8135;

    // 0x14079b354: shr r12, 0x18
    r12 = t174;

    // 0x14079b358: mov rcx, r10
    rcx = v8131;

    // 0x14079b365: lea eax, [rcx + r12]
    rax = t175;

    // 0x14079b369: or ecx, r12d
    rcx = t176;

    // 0x14079b370: seta bl
    rbx = t177;

    // 0x14079b379: seta r15b
    r15 = t178;

    // 0x14079b37d: add eax, ebx
    rax = t179;

    // 0x14079b37f: mov edx, eax
    rdx = t179;

    // 0x14079b381: and edx, edi
    rdx = t180;

    // 0x14079b383: sub eax, ecx
    rax = t181;

    // 0x14079b385: sub eax, r15d
    rax = t182;

    // 0x14079b388: and edi, eax
    rdi = t183;

    // 0x14079b38a: shl rax, 0x18
    rax = t184;

    // 0x14079b38e: or r14, rax
    r14 = t185;

    // 0x14079b395: shr r8, 0x30
    r8 = t186;

    // 0x14079b39c: or eax, r8d
    rax = t187;

    // 0x14079b3a4: seta sil
    rsi = t188;

    // 0x14079b3a8: add r12d, ebx
    r12 = t189;

    // 0x14079b3b5: sete r9b
    r9 = t190;

    // 0x14079b3b9: and r9d, ebx
    r9 = t191;

    // 0x14079b3bc: or r9d, esi
    r9 = t192;

    // 0x14079b3c3: seta sil
    rsi = t193;

    // 0x14079b3c7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5193;

    // 0x14079b3cb: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v4924;

    // 0x14079b3d2: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5571;

    // 0x14079b3dd: add ecx, r15d
    rcx = t194;

    // 0x14079b3e0: neg ecx
    rcx = t195;

    // 0x14079b3ea: sete dl
    rdx = t196;

    // 0x14079b3ed: and edx, r15d
    rdx = t197;

    // 0x14079b3f0: or edx, esi
    rdx = t198;

    // 0x14079b3f2: add edx, eax
    rdx = t199;

    // 0x14079b3f4: add r10d, r8d
    r10 = t200;

    // 0x14079b3f7: add r10d, r9d
    r10 = t201;

    // 0x14079b3fa: sub r10d, edx
    r10 = t202;

    // 0x14079b407: and rax, r14
    rax = t203;

    // 0x14079b40a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8100;

    // 0x14079b418: imul rcx, rsi
    rcx = t204;

    // 0x14079b41c: add r11, rcx
    r11 = t205;

    // 0x14079b41f: add r11, rax
    r11 = t206;

    // 0x14079b422: shl r10, 0x30
    r10 = t207;

    // 0x14079b426: add r11, r10
    r11 = t208;

    // 0x14079b429: mov rax, qword ptr [rbp - 0x98]
    rax = v3492;

    // 0x14079b43a: imul rax, rdx
    rax = t209;

    // 0x14079b43e: add rax, rcx
    rax = t210;

    // 0x14079b441: mov r14, qword ptr [rbp - 0x58]
    r14 = v6091;

    // 0x14079b449: add r13, r11
    r13 = v8123;

    // 0x14079b44c: sub rax, r11
    rax = v8602;

    // 0x14079b44f: imul rax, qword ptr [rbp - 0xf8]
    rax = v8624;

    // 0x14079b457: add rax, r13
    rax = t211;

    // 0x14079b46b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3479;

    // 0x14079b480: mov r8, qword ptr [rbp - 0x128]
    r8 = v2807;

    // 0x14079b499: add rcx, rsi
    rcx = v8673;

    // 0x14079b49c: mov r9, qword ptr [rbp - 0x140]
    r9 = v4140;

    // 0x14079b4a3: imul rcx, r9
    rcx = t212;

    // 0x14079b4a7: sub rax, rcx
    rax = t213;

    // 0x14079b4aa: add rdx, r8
    rdx = v8671;

    // 0x14079b4ad: add rdx, rax
    rdx = t214;

    // 0x14079b4b0: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5458;

    // 0x14079b4c8: sub r10, rcx
    r10 = t215;

    // 0x14079b4cb: add rcx, rax
    rcx = t216;

    // 0x14079b4ce: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3861;

    // 0x14079b4d5: mov rax, rdi
    rax = v8745;

    // 0x14079b4d8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6397;

    // 0x14079b4df: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6742;

    // 0x14079b4e3: or rsi, rax
    rsi = v8751;

    // 0x14079b4e6: or rsi, r14
    rsi = v8760;

    // 0x14079b4e9: imul rsi, rdx
    rsi = v8705;

    // 0x14079b4ed: sub r10, rsi
    r10 = t217;

    // 0x14079b4f0: sub rdx, rsi
    rdx = t218;

    // 0x14079b4f3: add rcx, rsi
    rcx = t219;

    // 0x14079b4f6: mov rsi, r10
    rsi = v8778;

    // 0x14079b4fe: sub rdx, rsi
    rdx = v8786;

    // 0x14079b501: add rcx, rsi
    rcx = v8794;

    // 0x14079b50e: add rsi, rcx
    rsi = t220;

    // 0x14079b511: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7353;

    // 0x14079b519: add rsi, rdx
    rsi = v8826;

    // 0x14079b520: or rax, r9
    rax = t221;

    // 0x14079b523: or rax, rcx
    rax = v8859;

    // 0x14079b526: or rax, qword ptr [rbp - 0xe0]
    rax = v8866;

    // 0x14079b52d: or rax, r14
    rax = v8873;

    // 0x14079b53a: imul rcx, rax
    rcx = t222;

    // 0x14079b548: add rax, rcx
    rax = t223;

    // 0x14079b54b: imul rax, qword ptr [rbp - 0x68]
    rax = t224;

    // 0x14079b554: mov rax, qword ptr [rbp - 0x1f8]
    rax = v2835;

    // 0x14079b55f: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3518;

    // 0x14079b566: sub rax, rcx
    rax = t225;

    // 0x14079b56d: mov r15, r14
    r15 = v8610;

    // 0x14079b573: sub r10, rcx
    r10 = t226;

    // 0x14079b576: sub r10, rax
    r10 = v8946;

    // 0x14079b579: imul r10, rbx
    r10 = v8954;

    // 0x14079b57d: add r10, rax
    r10 = v8962;

    // 0x14079b580: add rcx, r10
    rcx = t227;

    // 0x14079b583: neg r10
    r10 = t228;

    // 0x14079b58b: add r10, rcx
    r10 = v8974;

    // 0x14079b58e: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3557;

    // 0x14079b5a6: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3544;

    // 0x14079b5cc: mov rax, qword ptr [rbp - 0x40]
    rax = v3270;

    // 0x14079b5d4: mov r11, qword ptr [rbp - 0x118]
    r11 = v3260;

    // 0x14079b5de: or rax, qword ptr [rbp - 0x168]
    rax = v9064;

    // 0x14079b5e5: mov r8d, dword ptr [rbp - 0x14c]
    r8 = t229;

    // 0x14079b5ec: and r8b, byte ptr [rbp - 5]
    r8 = t230;

    // 0x14079b5f0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4857;

    // 0x14079b5f7: and r8b, dl
    r8 = t231;

    // 0x14079b5fa: mov r9d, r8d
    r9 = t232;

    // 0x14079b600: or rdx, rax
    rdx = v9071;

    // 0x14079b606: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6520;

    // 0x14079b610: or r8, rdx
    r8 = v9107;

    // 0x14079b617: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6995;

    // 0x14079b620: or rdx, r8
    rdx = v9125;

    // 0x14079b639: mul rcx
    rax = v9026;

    // 0x14079b63c: mov r13, rdx
    r13 = v9187;

    // 0x14079b63f: add r13, rsi
    r13 = v9182;

    // 0x14079b65e: imul r14, qword ptr [rbp - 0xe8]
    r14 = t233;

    // 0x14079b670: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3570;

    // 0x14079b677: imul rax, rcx
    rax = t234;

    // 0x14079b67b: add r14, rax
    r14 = t235;

    // 0x14079b68b: imul r11, rcx
    r11 = t236;

    // 0x14079b68f: add r11, qword ptr [rbp - 0xf0]
    r11 = t237;

    // 0x14079b696: mov rcx, r11
    rcx = v9263;

    // 0x14079b699: imul rcx, rdi
    rcx = v9271;

    // 0x14079b6a1: mov rax, qword ptr [rbp - 0x18]
    rax = v5996;

    // 0x14079b6a5: sub rax, rcx
    rax = t238;

    // 0x14079b6b0: add rcx, rax
    rcx = v9273;

    // 0x14079b6b7: add r14, rcx
    r14 = t239;

    // 0x14079b6ba: mov r9, qword ptr [rbp - 0x200]
    r9 = v3466;

    // 0x14079b6c1: mov eax, r9d
    rax = t240;

    // 0x14079b6c4: and eax, 0xe366fd1
    rax = t241;

    // 0x14079b6c9: add eax, eax
    rax = t242;

    // 0x14079b6d0: lea edi, [r9 + rsi]
    rdi = t243;

    // 0x14079b6d9: and edi, ebx
    rdi = t244;

    // 0x14079b6db: neg eax
    rax = t245;

    // 0x14079b6dd: lea r12d, [r9 + rax]
    r12 = t246;

    // 0x14079b6e1: add r12d, 0x2e366fd1
    r12 = t247;

    // 0x14079b6e8: and r12d, ebx
    r12 = t248;

    // 0x14079b6eb: mov rdx, r9
    rdx = v9340;

    // 0x14079b6ee: shr rdx, 0x1e
    rdx = t249;

    // 0x14079b6f2: mov rax, r9
    rax = v9340;

    // 0x14079b6f5: shr rax, 0x1d
    rax = t250;

    // 0x14079b6f9: and eax, 0x3b865cef
    rax = t251;

    // 0x14079b702: setb cl
    rcx = t252;

    // 0x14079b70a: seta sil
    rsi = t253;

    // 0x14079b70e: add edx, ecx
    rdx = t254;

    // 0x14079b716: lea r8d, [rdx + r15]
    r8 = t255;

    // 0x14079b71a: mov edi, r8d
    rdi = t255;

    // 0x14079b71d: and edi, ebx
    rdi = t256;

    // 0x14079b71f: sub r8d, eax
    r8 = t257;

    // 0x14079b722: sub r8d, esi
    r8 = t258;

    // 0x14079b725: and ebx, r8d
    rbx = t259;

    // 0x14079b728: shl r8, 0x1e
    r8 = t260;

    // 0x14079b72c: or r12, r8
    r12 = t261;

    // 0x14079b72f: mov r8, r9
    r8 = v9340;

    // 0x14079b732: shr r8, 0x3c
    r8 = t262;

    // 0x14079b736: shr r9, 0x3b
    r9 = t263;

    // 0x14079b73a: and r9b, 0xa
    r9 = t264;

    // 0x14079b741: setb r15b
    r15 = t265;

    // 0x14079b74b: sete dl
    rdx = t266;

    // 0x14079b74e: and cl, dl
    rcx = t267;

    // 0x14079b750: or cl, r15b
    rcx = t268;

    // 0x14079b753: add eax, esi
    rax = t269;

    // 0x14079b755: neg eax
    rax = t270;

    // 0x14079b75c: sete al
    rax = t271;

    // 0x14079b75f: and sil, al
    rsi = t272;

    // 0x14079b764: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v2792;

    // 0x14079b76b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7364;

    // 0x14079b772: mov rax, qword ptr [rbp - 0x110]
    rax = v7674;

    // 0x14079b77d: mov rax, qword ptr [rbp - 0x130]
    rax = v7882;

    // 0x14079b788: mov rax, qword ptr [rbp - 0x88]
    rax = v8004;

    // 0x14079b793: mov rax, qword ptr [rbp - 0x100]
    rax = v8165;

    // 0x14079b7a1: mov rax, qword ptr [rbp - 0x98]
    rax = v8636;

    // 0x14079b7af: mov rax, qword ptr [rbp - 0x38]
    rax = v8840;

    // 0x14079b7ba: mov rax, qword ptr [rbp - 0x68]
    rax = v8903;

    // 0x14079b7d3: seta al
    rax = t273;

    // 0x14079b7d6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9201;

    // 0x14079b7e1: mov r10, rdx
    r10 = v9628;

    // 0x14079b7e4: or al, sil
    rax = t274;

    // 0x14079b7e7: or al, r9b
    rax = t275;

    // 0x14079b7ea: add cl, r8b
    rcx = t276;

    // 0x14079b7f7: and rdx, r12
    rdx = t277;

    // 0x14079b7fa: sub cl, al
    rcx = t278;

    // 0x14079b7fc: add cl, 5
    rcx = t279;

    // 0x14079b7ff: movzx eax, cl
    rax = t280;

    // 0x14079b802: shl rax, 0x3c
    rax = t281;

    // 0x14079b806: add rdx, rax
    rdx = t282;

    // 0x14079b809: add rdx, qword ptr [rbp - 0x108]
    rdx = t283;

    // 0x14079b810: sub rdx, qword ptr [rbp - 0x70]
    rdx = t284;

    // 0x14079b814: sub rdx, qword ptr [rbp - 0x18]
    rdx = v9847;

    // 0x14079b818: sub r11, qword ptr [rbp - 0x40]
    r11 = t285;

    // 0x14079b81c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6397;

    // 0x14079b820: imul rdx, rdi
    rdx = v9855;

    // 0x14079b824: add r14, rdx
    r14 = t286;

    // 0x14079b827: sub r11, rdx
    r11 = t287;

    // 0x14079b82f: add r11, r14
    r11 = v9877;

    // 0x14079b843: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3412;

    // 0x14079b84d: imul rax, qword ptr [rbp - 0x140]
    rax = t288;

    // 0x14079b85f: sub rcx, rax
    rcx = t289;

    // 0x14079b862: imul rcx, qword ptr [rbp - 0x148]
    rcx = v9934;

    // 0x14079b86a: add rax, rdx
    rax = t290;

    // 0x14079b877: add rdx, rax
    rdx = t291;

    // 0x14079b87a: add rdx, rcx
    rdx = t292;

    // 0x14079b88e: add rax, qword ptr [rbp - 0x80]
    rax = t293;

    // 0x14079b8a3: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5632;

    // 0x14079b8aa: imul rax, rcx
    rax = t294;

    // 0x14079b8b8: imul rdx, rcx
    rdx = t295;

    // 0x14079b8c6: add rcx, rdx
    rcx = t296;

    // 0x14079b8ce: sub rdx, rcx
    rdx = v10014;

    // 0x14079b8db: add rsi, rdx
    rsi = t297;

    // 0x14079b8de: imul rsi, rdi
    rsi = v10042;

    // 0x14079b8e2: sub rdx, rsi
    rdx = t298;

    // 0x14079b8ef: add rdi, rdx
    rdi = t299;

    // 0x14079b8f7: sub rdx, rdi
    rdx = v10054;

    // 0x14079b904: add r8, rdx
    r8 = t300;

    // 0x14079b90c: sub rdx, r8
    rdx = v10076;

    // 0x14079b919: add r9, rdx
    r9 = t301;

    // 0x14079b921: add rax, qword ptr [rbp - 0x90]
    rax = t302;

    // 0x14079b928: add rax, rcx
    rax = v10120;

    // 0x14079b92b: add rax, rsi
    rax = t303;

    // 0x14079b92e: add rax, rdi
    rax = v10136;

    // 0x14079b931: add rax, r8
    rax = v10144;

    // 0x14079b934: add rax, r9
    rax = v10152;

    // 0x14079b941: add rcx, rax
    rcx = t304;

    // 0x14079b944: add rcx, rbx
    rcx = t305;

    // 0x14079b947: mov r12, r10
    r12 = v9771;

    // 0x14079b951: pop rbp
    rbp = v2057;

    // 0x140429048: mov rsp, r12
    rsp = v10186;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9643;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9656;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9669;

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
    r9 = v9695;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9708;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9721;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8994;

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
    rdx = v9897;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ed4e: mov rax, rcx
    rax = v10214;

    // 0x14008ed51: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ed5b: mov r10, rdx
    r10 = v10270;

    // 0x14008ed5e: imul r10, r9
    r10 = t306;

    // 0x14008ed62: mov r11, r10
    r11 = v10330;

    // 0x14008ed65: shr r11, 0x20
    r11 = t307;

    // 0x14008ed69: mov rcx, r10
    rcx = v10330;

    // 0x14008ed6c: shr rcx, 0x3c
    rcx = t308;

    // 0x14008ed70: shr r11, cl
    r11 = t309;

    // 0x14008ed73: xor r11, r10
    r11 = t310;

    // 0x14008ed76: imul r11, r9
    r11 = t311;

    // 0x14008ed7a: xor r11, rdx
    r11 = t312;

    // 0x14008ed7d: shl rax, 0x1c
    rax = t313;

    // 0x14008ed81: or rax, r8
    rax = t314;

    // 0x14008ed84: mov bl, byte ptr [rax + 8]
    rbx = t315;

    // 0x14008ed87: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008ed9a: imul rax, r11
    rax = t316;

    // 0x14008eda8: xor rcx, rdx
    rcx = t317;

    // 0x14008edab: xor rcx, rax
    rcx = t318;

    // 0x14008edb8: imul rax, r11
    rax = t319;

    // 0x14008edc3: sub rdx, rax
    rdx = t320;

    // 0x14008edc6: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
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
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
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
    *(uint8_t*)0x7fff001feecf = t342;
    *(uint8_t*)0x7fff001feece = t343;
    *(uint8_t*)0x7fff001feecd = t344;
    *(uint8_t*)0x7fff001feecc = t345;
    *(uint8_t*)0x7fff001feecb = t346;
    *(uint8_t*)0x7fff001feeca = t347;
    *(uint8_t*)0x7fff001feec9 = t348;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t370;
    *(uint8_t*)0x7fff001fef46 = t371;
    *(uint8_t*)0x7fff001fef45 = t372;
    *(uint8_t*)0x7fff001fef44 = t373;
    *(uint8_t*)0x7fff001fef43 = t374;
    *(uint8_t*)0x7fff001fef42 = t375;
    *(uint8_t*)0x7fff001fef41 = t376;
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
    *(uint8_t*)0x7fff001fef67 = t377;
    *(uint8_t*)0x7fff001fef66 = t378;
    *(uint8_t*)0x7fff001fef65 = t379;
    *(uint8_t*)0x7fff001fef64 = t380;
    *(uint8_t*)0x7fff001fef63 = t381;
    *(uint8_t*)0x7fff001fef62 = t382;
    *(uint8_t*)0x7fff001fef61 = t383;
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
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t391;
    *(uint8_t*)0x7fff001fef9e = t392;
    *(uint8_t*)0x7fff001fef9d = t393;
    *(uint8_t*)0x7fff001fef9c = t394;
    *(uint8_t*)0x7fff001fef9b = t395;
    *(uint8_t*)0x7fff001fef9a = t396;
    *(uint8_t*)0x7fff001fef99 = t397;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t398;
    *(uint8_t*)0x7fff001fefb6 = t399;
    *(uint8_t*)0x7fff001fefb5 = t400;
    *(uint8_t*)0x7fff001fefb4 = t401;
    *(uint8_t*)0x7fff001fefb3 = t402;
    *(uint8_t*)0x7fff001fefb2 = t403;
    *(uint8_t*)0x7fff001fefb1 = t404;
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

    // 0x1403d381d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140effedd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140effeee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14079a187: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14079a19d: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14079a1a9: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2807;

    // 0x14079a1dc: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0xd6;
    *(uint8_t*)0x7fff001fec3e = 0xa7;
    *(uint8_t*)0x7fff001fec3d = 0xf7;
    *(uint8_t*)0x7fff001fec3c = 0xf;
    *(uint8_t*)0x7fff001fec3b = 0xe5;
    *(uint8_t*)0x7fff001fec3a = 0x17;
    *(uint8_t*)0x7fff001fec39 = 0xd3;
    *(uint64_t*)0x7fff001fec38 = v2835;

    // 0x14079a256: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2978;

    // 0x14079a271: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14079a27f: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2936;

    // 0x14079a2b0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x14079a2c1: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14079a30a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x474aac7664647821;

    // 0x14079a30d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14079a31b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3227;

    // 0x14079a336: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2afe34abc36f27ce;

    // 0x14079a33c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3270;

    // 0x14079a34c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69ace395d83f94f6;

    // 0x14079a353: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3300;

    // 0x14079a363: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69ace395d83f94f5;

    // 0x14079a36d: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3330;

    // 0x14079a385: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3349;

    // 0x14079a3a8: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x50;
    *(uint8_t*)0x7fff001fecb6 = 0x83;
    *(uint8_t*)0x7fff001fecb5 = 0x5f;
    *(uint8_t*)0x7fff001fecb4 = 0x3c;
    *(uint8_t*)0x7fff001fecb3 = 0xba;
    *(uint8_t*)0x7fff001fecb2 = 0x2b;
    *(uint8_t*)0x7fff001fecb1 = 0xe4;
    *(uint64_t*)0x7fff001fecb0 = v3412;

    // 0x14079a3b3: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t405;
    *(uint8_t*)0x7fff001fed26 = t406;
    *(uint8_t*)0x7fff001fed25 = t407;
    *(uint8_t*)0x7fff001fed24 = t408;
    *(uint8_t*)0x7fff001fed23 = t409;
    *(uint8_t*)0x7fff001fed22 = t410;
    *(uint8_t*)0x7fff001fed21 = t411;
    *(uint64_t*)0x7fff001fed20 = v3425;

    // 0x14079a3be: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t412;
    *(uint8_t*)0x7fff001fede6 = t413;
    *(uint8_t*)0x7fff001fede5 = t414;
    *(uint8_t*)0x7fff001fede4 = t415;
    *(uint8_t*)0x7fff001fede3 = t416;
    *(uint8_t*)0x7fff001fede2 = t417;
    *(uint8_t*)0x7fff001fede1 = t418;
    *(uint64_t*)0x7fff001fede0 = v3438;

    // 0x14079a3c6: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3451;

    // 0x14079a3d5: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t419;
    *(uint8_t*)0x7fff001fec36 = t420;
    *(uint8_t*)0x7fff001fec35 = t421;
    *(uint8_t*)0x7fff001fec34 = t422;
    *(uint8_t*)0x7fff001fec33 = t423;
    *(uint8_t*)0x7fff001fec32 = t424;
    *(uint8_t*)0x7fff001fec31 = t425;
    *(uint64_t*)0x7fff001fec30 = v3466;

    // 0x14079a3e3: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3479;

    // 0x14079a3f1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t426;
    *(uint8_t*)0x7fff001fed9e = t427;
    *(uint8_t*)0x7fff001fed9d = t428;
    *(uint8_t*)0x7fff001fed9c = t429;
    *(uint8_t*)0x7fff001fed9b = t430;
    *(uint8_t*)0x7fff001fed9a = t431;
    *(uint8_t*)0x7fff001fed99 = t432;
    *(uint64_t*)0x7fff001fed98 = v3492;

    // 0x14079a3ff: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3505;

    // 0x14079a40a: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t440;
    *(uint8_t*)0x7fff001fec56 = t441;
    *(uint8_t*)0x7fff001fec55 = t442;
    *(uint8_t*)0x7fff001fec54 = t443;
    *(uint8_t*)0x7fff001fec53 = t444;
    *(uint8_t*)0x7fff001fec52 = t445;
    *(uint8_t*)0x7fff001fec51 = t446;
    *(uint64_t*)0x7fff001fec50 = v3518;

    // 0x14079a418: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t447;
    *(uint8_t*)0x7fff001fecde = t448;
    *(uint8_t*)0x7fff001fecdd = t449;
    *(uint8_t*)0x7fff001fecdc = t450;
    *(uint8_t*)0x7fff001fecdb = t451;
    *(uint8_t*)0x7fff001fecda = t452;
    *(uint8_t*)0x7fff001fecd9 = t453;
    *(uint64_t*)0x7fff001fecd8 = v3531;

    // 0x14079a426: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3544;

    // 0x14079a434: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3557;

    // 0x14079a442: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2792;

    // 0x14079a449: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t454;
    *(uint8_t*)0x7fff001fecd6 = t455;
    *(uint8_t*)0x7fff001fecd5 = t456;
    *(uint8_t*)0x7fff001fecd4 = t457;
    *(uint8_t*)0x7fff001fecd3 = t458;
    *(uint8_t*)0x7fff001fecd2 = t459;
    *(uint8_t*)0x7fff001fecd1 = t460;
    *(uint64_t*)0x7fff001fecd0 = v3570;

    // 0x14079a488: mov ecx, esi
    *(bytes<0>*)<sym> = t461;

    // 0x14079a4a4: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t462;
    *(uint8_t*)0x7fff001fedae = t463;
    *(uint8_t*)0x7fff001fedad = t464;
    *(uint8_t*)0x7fff001fedac = t465;
    *(uint8_t*)0x7fff001fedab = t466;
    *(uint8_t*)0x7fff001fedaa = t467;
    *(uint8_t*)0x7fff001feda9 = t468;
    *(uint64_t*)0x7fff001feda8 = v3464;

    // 0x14079a4c1: mov ecx, esi
    *(bytes<0>*)<sym> = t469;

    // 0x14079a4f3: mov ecx, esi
    *(bytes<0>*)<sym> = t470;

    // 0x14079a51c: mov ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14079a538: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3861;

    // 0x14079a53f: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t472;
    *(uint8_t*)0x7fff001fed46 = t473;
    *(uint8_t*)0x7fff001fed45 = t474;
    *(uint8_t*)0x7fff001fed44 = t475;
    *(uint8_t*)0x7fff001fed43 = t476;
    *(uint8_t*)0x7fff001fed42 = t477;
    *(uint8_t*)0x7fff001fed41 = t478;
    *(uint64_t*)0x7fff001fed40 = v3672;

    // 0x14079a562: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3929;

    // 0x14079a57c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3958;

    // 0x14079a58f: cmp rax, rdx
    *(bytes<0>*)<sym> = t479;

    // 0x14079a596: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3995;

    // 0x14079a5f7: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4089;

    // 0x14079a60b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4109;

    // 0x14079a612: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fec20 = v4109;

    // 0x14079a616: and r9d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x14079a619: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t481;
    *(uint8_t*)0x7fff001fecf6 = t482;
    *(uint8_t*)0x7fff001fecf5 = t483;
    *(uint8_t*)0x7fff001fecf4 = t484;
    *(uint8_t*)0x7fff001fecf3 = t485;
    *(uint8_t*)0x7fff001fecf2 = t486;
    *(uint8_t*)0x7fff001fecf1 = t487;
    *(uint64_t*)0x7fff001fecf0 = v4140;

    // 0x14079a67a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t488;
    *(uint8_t*)0x7fff001fedfe = t489;
    *(uint8_t*)0x7fff001fedfd = t490;
    *(uint8_t*)0x7fff001fedfc = t491;
    *(uint8_t*)0x7fff001fedfb = t492;
    *(uint8_t*)0x7fff001fedfa = t493;
    *(uint8_t*)0x7fff001fedf9 = t494;
    *(uint64_t*)0x7fff001fedf8 = v4239;

    // 0x14079a689: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t495;
    *(uint8_t*)0x7fff001fec7e = t496;
    *(uint8_t*)0x7fff001fec7d = t497;
    *(uint8_t*)0x7fff001fec7c = t498;
    *(uint8_t*)0x7fff001fec7b = t499;
    *(uint8_t*)0x7fff001fec7a = t500;
    *(uint8_t*)0x7fff001fec79 = t501;
    *(uint64_t*)0x7fff001fec78 = v4261;

    // 0x14079a6b2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t502;
    *(uint8_t*)0x7fff001fed06 = t503;
    *(uint8_t*)0x7fff001fed05 = t504;
    *(uint8_t*)0x7fff001fed04 = t505;
    *(uint8_t*)0x7fff001fed03 = t506;
    *(uint8_t*)0x7fff001fed02 = t507;
    *(uint8_t*)0x7fff001fed01 = t508;
    *(uint64_t*)0x7fff001fed00 = v4293;

    // 0x14079a6bc: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t509;
    *(uint8_t*)0x7fff001fec76 = t510;
    *(uint8_t*)0x7fff001fec75 = t511;
    *(uint8_t*)0x7fff001fec74 = t512;
    *(uint8_t*)0x7fff001fec73 = t513;
    *(uint8_t*)0x7fff001fec72 = t514;
    *(uint8_t*)0x7fff001fec71 = t515;
    *(uint64_t*)0x7fff001fec70 = v4308;

    // 0x14079a6c6: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t516;
    *(uint8_t*)0x7fff001fed56 = t517;
    *(uint8_t*)0x7fff001fed55 = t518;
    *(uint8_t*)0x7fff001fed54 = t519;
    *(uint8_t*)0x7fff001fed53 = t520;
    *(uint8_t*)0x7fff001fed52 = t521;
    *(uint8_t*)0x7fff001fed51 = t522;
    *(uint64_t*)0x7fff001fed50 = v4327;

    // 0x14079a6e4: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4364;

    // 0x14079a6ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v4383;

    // 0x14079a703: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x3518686c;

    // 0x14079a716: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4436;

    // 0x14079a721: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint64_t*)0x7fff001fed78 = v4455;

    // 0x14079a735: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4484;

    // 0x14079a73d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4503;

    // 0x14079a751: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x62;
    *(uint8_t*)0x7fff001fec66 = 0x45;
    *(uint8_t*)0x7fff001fec65 = 0xbe;
    *(uint8_t*)0x7fff001fec64 = 0xea;
    *(uint8_t*)0x7fff001fec63 = 0xb2;
    *(uint8_t*)0x7fff001fec62 = 0xf0;
    *(uint8_t*)0x7fff001fec61 = 0x1c;
    *(uint64_t*)0x7fff001fec60 = v4520;

    // 0x14079a767: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xad;
    *(uint8_t*)0x7fff001fecbe = 0xa8;
    *(uint8_t*)0x7fff001fecbd = 0x8;
    *(uint8_t*)0x7fff001fecbc = 0xf0;
    *(uint8_t*)0x7fff001fecbb = 0x23;
    *(uint8_t*)0x7fff001fecba = 0x7;
    *(uint8_t*)0x7fff001fecb9 = 0xaa;
    *(uint64_t*)0x7fff001fecb8 = v4547;

    // 0x14079a772: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v4566;

    // 0x14079a7ce: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4665;

    // 0x14079a7e0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4692;

    // 0x14079a80a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4744;

    // 0x14079a862: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xce0559b0150fda28;

    // 0x14079a869: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4857;

    // 0x14079a890: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4897;

    // 0x14079a89a: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v4924;

    // 0x14079a8ab: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0xa7;
    *(uint8_t*)0x7fff001fed1e = 0xde;
    *(uint8_t*)0x7fff001fed1d = 0x6a;
    *(uint8_t*)0x7fff001fed1c = 0x2;
    *(uint8_t*)0x7fff001fed1b = 0xea;
    *(uint8_t*)0x7fff001fed1a = 0x8f;
    *(uint8_t*)0x7fff001fed19 = 0x58;
    *(uint64_t*)0x7fff001fed18 = v3260;

    // 0x14079a98a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5193;

    // 0x14079a9a9: cmp r14, r9
    *(bytes<0>*)<sym> = v5034;

    // 0x14079a9c3: mov dword ptr [r12 + r14], ecx
    *(uint32_t*)0x7fff001fec20 = 0x3518686c;

    // 0x14079a9c7: cmp rdx, r9
    *(bytes<0>*)<sym> = v5221;

    // 0x14079a9ca: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5221;

    // 0x14079a9d4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5279;

    // 0x14079a9ed: mov qword ptr [r14 + r9], rax
    *(uint8_t*)0x7fff001fec27 = t523;
    *(uint8_t*)0x7fff001fec26 = t524;
    *(uint8_t*)0x7fff001fec25 = t525;
    *(uint8_t*)0x7fff001fec24 = t526;
    *(uint8_t*)0x7fff001fec23 = t527;
    *(uint8_t*)0x7fff001fec22 = t528;
    *(uint8_t*)0x7fff001fec21 = t529;
    *(uint64_t*)0x7fff001fec20 = v5298;

    // 0x14079aa0f: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint8_t*)0x7fff001fec28 = 0xff;
    *(uint8_t*)0x7fff001fec27 = 0xad;
    *(uint8_t*)0x7fff001fec26 = 0xa8;
    *(uint8_t*)0x7fff001fec25 = 0x8;
    *(uint8_t*)0x7fff001fec24 = 0xf0;
    *(uint8_t*)0x7fff001fec23 = 0x23;
    *(uint8_t*)0x7fff001fec22 = 0x7;
    *(uint8_t*)0x7fff001fec21 = 0xaa;
    *(uint128_t*)0x7fff001fec20 = 0xffffffffffffffffada808f02307aa94;

    // 0x14079aa36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079aa48: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079aa58: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0xa8;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x23;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0xaa;
    *(uint64_t*)0x7fff001fed88 = v5430;

    // 0x14079aa6c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x71;
    *(uint8_t*)0x7fff001fed5e = 0xc6;
    *(uint8_t*)0x7fff001fed5d = 0xb5;
    *(uint8_t*)0x7fff001fed5c = 0x87;
    *(uint8_t*)0x7fff001fed5b = 0x9f;
    *(uint8_t*)0x7fff001fed5a = 0x11;
    *(uint8_t*)0x7fff001fed59 = 0x1a;
    *(uint64_t*)0x7fff001fed58 = v5458;

    // 0x14079aacc: mov ecx, esi
    *(bytes<0>*)<sym> = t530;

    // 0x14079aad4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v5571;

    // 0x14079ab17: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t531;
    *(uint8_t*)0x7fff001fecfe = t532;
    *(uint8_t*)0x7fff001fecfd = t533;
    *(uint8_t*)0x7fff001fecfc = t534;
    *(uint8_t*)0x7fff001fecfb = t535;
    *(uint8_t*)0x7fff001fecfa = t536;
    *(uint8_t*)0x7fff001fecf9 = t537;
    *(uint64_t*)0x7fff001fecf8 = v5632;

    // 0x14079ac2e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t538;
    *(uint8_t*)0x7fff001fed4e = t539;
    *(uint8_t*)0x7fff001fed4d = t540;
    *(uint8_t*)0x7fff001fed4c = t541;
    *(uint8_t*)0x7fff001fed4b = t542;
    *(uint8_t*)0x7fff001fed4a = t543;
    *(uint8_t*)0x7fff001fed49 = t544;
    *(uint64_t*)0x7fff001fed48 = v5937;

    // 0x14079ac43: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t545;
    *(uint8_t*)0x7fff001fed46 = t546;
    *(uint8_t*)0x7fff001fed45 = t547;
    *(uint8_t*)0x7fff001fed44 = t548;
    *(uint8_t*)0x7fff001fed43 = t549;
    *(uint8_t*)0x7fff001fed42 = t550;
    *(uint8_t*)0x7fff001fed41 = t551;
    *(uint64_t*)0x7fff001fed40 = v5954;

    // 0x14079ac5e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t552;
    *(uint8_t*)0x7fff001fed2e = t553;
    *(uint8_t*)0x7fff001fed2d = t554;
    *(uint8_t*)0x7fff001fed2c = t555;
    *(uint8_t*)0x7fff001fed2b = t556;
    *(uint8_t*)0x7fff001fed2a = t557;
    *(uint8_t*)0x7fff001fed29 = t558;
    *(uint64_t*)0x7fff001fed28 = v5977;

    // 0x14079ac68: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t559;
    *(uint8_t*)0x7fff001fee1e = t560;
    *(uint8_t*)0x7fff001fee1d = t561;
    *(uint8_t*)0x7fff001fee1c = t562;
    *(uint8_t*)0x7fff001fee1b = t563;
    *(uint8_t*)0x7fff001fee1a = t564;
    *(uint8_t*)0x7fff001fee19 = t565;
    *(uint64_t*)0x7fff001fee18 = v5996;

    // 0x14079ac85: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x8;

    // 0x14079ac8f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v6040;

    // 0x14079aca3: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14079acaf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6091;

    // 0x14079acf5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t573;
    *(uint8_t*)0x7fff001fedb6 = t574;
    *(uint8_t*)0x7fff001fedb5 = t575;
    *(uint8_t*)0x7fff001fedb4 = t576;
    *(uint8_t*)0x7fff001fedb3 = t577;
    *(uint8_t*)0x7fff001fedb2 = t578;
    *(uint8_t*)0x7fff001fedb1 = t579;
    *(uint64_t*)0x7fff001fedb0 = v6177;

    // 0x14079ad7e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6353;

    // 0x14079ad9e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6397;

    // 0x14079adb6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c03533d6da3a576;

    // 0x14079ae05: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23c65da4d3b44a1c;

    // 0x14079ae0e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6520;

    // 0x14079ae5c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x17e5321f84a4fc83;

    // 0x14079ae64: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14079ae9f: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t580;
    *(uint8_t*)0x7fff001fec96 = t581;
    *(uint8_t*)0x7fff001fec95 = t582;
    *(uint8_t*)0x7fff001fec94 = t583;
    *(uint8_t*)0x7fff001fec93 = t584;
    *(uint8_t*)0x7fff001fec92 = t585;
    *(uint8_t*)0x7fff001fec91 = t586;
    *(uint64_t*)0x7fff001fec90 = v6414;

    // 0x14079aebc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6742;

    // 0x14079aec8: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t587;
    *(uint8_t*)0x7fff001fec8e = t588;
    *(uint8_t*)0x7fff001fec8d = t589;
    *(uint8_t*)0x7fff001fec8c = t590;
    *(uint8_t*)0x7fff001fec8b = t591;
    *(uint8_t*)0x7fff001fec8a = t592;
    *(uint8_t*)0x7fff001fec89 = t593;
    *(uint64_t*)0x7fff001fec88 = v6764;

    // 0x14079af15: mov ecx, edx
    *(bytes<0>*)<sym> = t594;

    // 0x14079af43: mov ecx, r11d
    *(bytes<0>*)<sym> = t595;

    // 0x14079af63: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6943;

    // 0x14079af6b: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6956;

    // 0x14079af82: cmp rdx, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x14079af89: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6995;

    // 0x14079afb6: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x14079afcf: cmp r11, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x14079afd5: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t599;
    *(uint8_t*)0x7fff001fee2b = t599;

    // 0x14079affe: mov ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x14079b00a: mov r15d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x14079b022: cmp r11, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x14079b028: mov esi, edx
    *(bytes<0>*)<sym> = t603;

    // 0x14079b02a: mov dword ptr [rbp - 0x14c], edx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = t604;
    *(uint32_t*)0x7fff001fece4 = t603;

    // 0x14079b050: mov ecx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x14079b0b7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t606;
    *(uint8_t*)0x7fff001fedee = t607;
    *(uint8_t*)0x7fff001feded = t608;
    *(uint8_t*)0x7fff001fedec = t609;
    *(uint8_t*)0x7fff001fedeb = t610;
    *(uint8_t*)0x7fff001fedea = t611;
    *(uint8_t*)0x7fff001fede9 = t612;
    *(uint64_t*)0x7fff001fede8 = v7364;

    // 0x14079b1a3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t613;
    *(uint8_t*)0x7fff001fed26 = t614;
    *(uint8_t*)0x7fff001fed25 = t615;
    *(uint8_t*)0x7fff001fed24 = t616;
    *(uint8_t*)0x7fff001fed23 = t617;
    *(uint8_t*)0x7fff001fed22 = t618;
    *(uint8_t*)0x7fff001fed21 = t619;
    *(uint64_t*)0x7fff001fed20 = v7674;

    // 0x14079b1e4: and eax, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x14079b229: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7825;

    // 0x14079b230: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7353;

    // 0x14079b23e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7858;

    // 0x14079b245: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t621;
    *(uint8_t*)0x7fff001fed06 = t622;
    *(uint8_t*)0x7fff001fed05 = t623;
    *(uint8_t*)0x7fff001fed04 = t624;
    *(uint8_t*)0x7fff001fed03 = t625;
    *(uint8_t*)0x7fff001fed02 = t626;
    *(uint8_t*)0x7fff001fed01 = t627;
    *(uint64_t*)0x7fff001fed00 = v7882;

    // 0x14079b28e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7973;

    // 0x14079b2a6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v8004;

    // 0x14079b2fd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t635;
    *(uint8_t*)0x7fff001fedfe = t636;
    *(uint8_t*)0x7fff001fedfd = t637;
    *(uint8_t*)0x7fff001fedfc = t638;
    *(uint8_t*)0x7fff001fedfb = t639;
    *(uint8_t*)0x7fff001fedfa = t640;
    *(uint8_t*)0x7fff001fedf9 = t641;
    *(uint64_t*)0x7fff001fedf8 = v8100;

    // 0x14079b322: or ecx, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x14079b325: add r14d, r8d
    *(bytes<0>*)<sym> = t643;

    // 0x14079b32b: sub r14d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x14079b333: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v8165;

    // 0x14079b34c: and esi, edi
    *(bytes<0>*)<sym> = t645;

    // 0x14079b34e: and r14d, edi
    *(bytes<0>*)<sym> = t646;

    // 0x14079b365: lea eax, [rcx + r12]
    *(bytes<0>*)<sym> = t647;

    // 0x14079b369: or ecx, r12d
    *(bytes<0>*)<sym> = t648;

    // 0x14079b36e: cmp edx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x14079b376: cmp r14d, esi
    *(bytes<0>*)<sym> = t650;

    // 0x14079b37d: add eax, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x14079b381: and edx, edi
    *(bytes<0>*)<sym> = t652;

    // 0x14079b383: sub eax, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x14079b385: sub eax, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x14079b388: and edi, eax
    *(bytes<0>*)<sym> = t655;

    // 0x14079b39c: or eax, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x14079b3a1: cmp r9d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x14079b3a8: add r12d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x14079b3ae: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t659;

    // 0x14079b3b9: and r9d, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x14079b3bc: or r9d, esi
    *(bytes<0>*)<sym> = t661;

    // 0x14079b3c1: cmp edi, edx
    *(bytes<0>*)<sym> = t662;

    // 0x14079b3d9: mov qword ptr [rdx + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v8447;

    // 0x14079b3dd: add ecx, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x14079b3e0: neg ecx
    *(bytes<0>*)<sym> = t664;

    // 0x14079b3e4: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t665;

    // 0x14079b3ed: and edx, r15d
    *(bytes<0>*)<sym> = t666;

    // 0x14079b3f0: or edx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x14079b3f2: add edx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x14079b3f4: add r10d, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x14079b3f7: add r10d, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x14079b3fa: sub r10d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x14079b45a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t672;
    *(uint8_t*)0x7fff001fed9e = t673;
    *(uint8_t*)0x7fff001fed9d = t674;
    *(uint8_t*)0x7fff001fed9c = t675;
    *(uint8_t*)0x7fff001fed9b = t676;
    *(uint8_t*)0x7fff001fed9a = t677;
    *(uint8_t*)0x7fff001fed99 = t678;
    *(uint64_t*)0x7fff001fed98 = v8636;

    // 0x14079b51c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t679;
    *(uint8_t*)0x7fff001fedfe = t680;
    *(uint8_t*)0x7fff001fedfd = t681;
    *(uint8_t*)0x7fff001fedfc = t682;
    *(uint8_t*)0x7fff001fedfb = t683;
    *(uint8_t*)0x7fff001fedfa = t684;
    *(uint8_t*)0x7fff001fedf9 = t685;
    *(uint64_t*)0x7fff001fedf8 = v8840;

    // 0x14079b550: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t686;
    *(uint8_t*)0x7fff001fedce = t687;
    *(uint8_t*)0x7fff001fedcd = t688;
    *(uint8_t*)0x7fff001fedcc = t689;
    *(uint8_t*)0x7fff001fedcb = t690;
    *(uint8_t*)0x7fff001fedca = t691;
    *(uint8_t*)0x7fff001fedc9 = t692;
    *(uint64_t*)0x7fff001fedc8 = v8903;

    // 0x14079b5e5: mov r8d, dword ptr [rbp - 0x14c]
    *(bytes<0>*)<sym> = t603;

    // 0x14079b5fa: mov r9d, r8d
    *(bytes<0>*)<sym> = t693;

    // 0x14079b649: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9201;

    // 0x14079b69d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t694;
    *(uint8_t*)0x7fff001fedc6 = t695;
    *(uint8_t*)0x7fff001fedc5 = t696;
    *(uint8_t*)0x7fff001fedc4 = t697;
    *(uint8_t*)0x7fff001fedc3 = t698;
    *(uint8_t*)0x7fff001fedc2 = t699;
    *(uint8_t*)0x7fff001fedc1 = t700;
    *(uint64_t*)0x7fff001fedc0 = v9273;

    // 0x14079b6ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9298;

    // 0x14079b6b3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t701;
    *(uint8_t*)0x7fff001fedf6 = t702;
    *(uint8_t*)0x7fff001fedf5 = t703;
    *(uint8_t*)0x7fff001fedf4 = t704;
    *(uint8_t*)0x7fff001fedf3 = t705;
    *(uint8_t*)0x7fff001fedf2 = t706;
    *(uint8_t*)0x7fff001fedf1 = t707;
    *(uint64_t*)0x7fff001fedf0 = v9313;

    // 0x14079b6c1: mov eax, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x14079b6c4: and eax, 0xe366fd1
    *(bytes<0>*)<sym> = t709;

    // 0x14079b6c9: add eax, eax
    *(bytes<0>*)<sym> = t710;

    // 0x14079b6d0: lea edi, [r9 + rsi]
    *(bytes<0>*)<sym> = t711;

    // 0x14079b6d9: and edi, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x14079b6db: neg eax
    *(bytes<0>*)<sym> = t713;

    // 0x14079b6dd: lea r12d, [r9 + rax]
    *(bytes<0>*)<sym> = t714;

    // 0x14079b6e1: add r12d, 0x2e366fd1
    *(bytes<0>*)<sym> = t715;

    // 0x14079b6e8: and r12d, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x14079b6f9: and eax, 0x3b865cef
    *(bytes<0>*)<sym> = t717;

    // 0x14079b700: cmp edi, esi
    *(bytes<0>*)<sym> = t718;

    // 0x14079b707: cmp r12d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x14079b70e: add edx, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x14079b716: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t721;

    // 0x14079b71d: and edi, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x14079b71f: sub r8d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x14079b722: sub r8d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x14079b725: and ebx, r8d
    *(bytes<0>*)<sym> = t725;

    // 0x14079b73e: cmp edi, r15d
    *(bytes<0>*)<sym> = t726;

    // 0x14079b745: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t727;

    // 0x14079b753: add eax, esi
    *(bytes<0>*)<sym> = t728;

    // 0x14079b755: neg eax
    *(bytes<0>*)<sym> = t729;

    // 0x14079b757: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t730;

    // 0x14079b762: cmp ebx, edi
    *(bytes<0>*)<sym> = t731;

    // 0x14079b76f: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t732;
    *(uint8_t*)0x7fff001fee46 = t733;
    *(uint8_t*)0x7fff001fee45 = t734;
    *(uint8_t*)0x7fff001fee44 = t735;
    *(uint8_t*)0x7fff001fee43 = t736;
    *(uint8_t*)0x7fff001fee42 = t737;
    *(uint8_t*)0x7fff001fee41 = t738;
    *(uint64_t*)0x7fff001fee40 = v9630;

    // 0x14079b779: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t739;
    *(uint8_t*)0x7fff001fee4e = t740;
    *(uint8_t*)0x7fff001fee4d = t741;
    *(uint8_t*)0x7fff001fee4c = t742;
    *(uint8_t*)0x7fff001fee4b = t743;
    *(uint8_t*)0x7fff001fee4a = t744;
    *(uint8_t*)0x7fff001fee49 = t745;
    *(uint64_t*)0x7fff001fee48 = v9643;

    // 0x14079b784: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t746;
    *(uint8_t*)0x7fff001fee76 = t747;
    *(uint8_t*)0x7fff001fee75 = t748;
    *(uint8_t*)0x7fff001fee74 = t749;
    *(uint8_t*)0x7fff001fee73 = t750;
    *(uint8_t*)0x7fff001fee72 = t751;
    *(uint8_t*)0x7fff001fee71 = t752;
    *(uint64_t*)0x7fff001fee70 = v9656;

    // 0x14079b78f: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t753;
    *(uint8_t*)0x7fff001fee96 = t754;
    *(uint8_t*)0x7fff001fee95 = t755;
    *(uint8_t*)0x7fff001fee94 = t756;
    *(uint8_t*)0x7fff001fee93 = t757;
    *(uint8_t*)0x7fff001fee92 = t758;
    *(uint8_t*)0x7fff001fee91 = t759;
    *(uint64_t*)0x7fff001fee90 = v9669;

    // 0x14079b79a: mov qword ptr [rdx + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9682;

    // 0x14079b7a8: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t760;
    *(uint8_t*)0x7fff001fef2e = t761;
    *(uint8_t*)0x7fff001fef2d = t762;
    *(uint8_t*)0x7fff001fef2c = t763;
    *(uint8_t*)0x7fff001fef2b = t764;
    *(uint8_t*)0x7fff001fef2a = t765;
    *(uint8_t*)0x7fff001fef29 = t766;
    *(uint64_t*)0x7fff001fef28 = v9695;

    // 0x14079b7b3: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t767;
    *(uint8_t*)0x7fff001fef36 = t768;
    *(uint8_t*)0x7fff001fef35 = t769;
    *(uint8_t*)0x7fff001fef34 = t770;
    *(uint8_t*)0x7fff001fef33 = t771;
    *(uint8_t*)0x7fff001fef32 = t772;
    *(uint8_t*)0x7fff001fef31 = t773;
    *(uint64_t*)0x7fff001fef30 = v9708;

    // 0x14079b7be: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t774;
    *(uint8_t*)0x7fff001fef3e = t775;
    *(uint8_t*)0x7fff001fef3d = t776;
    *(uint8_t*)0x7fff001fef3c = t777;
    *(uint8_t*)0x7fff001fef3b = t778;
    *(uint8_t*)0x7fff001fef3a = t779;
    *(uint8_t*)0x7fff001fef39 = t780;
    *(uint64_t*)0x7fff001fef38 = v9721;

    // 0x14079b7c5: mov qword ptr [rdx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t781;
    *(uint8_t*)0x7fff001fef66 = t782;
    *(uint8_t*)0x7fff001fef65 = t783;
    *(uint8_t*)0x7fff001fef64 = t784;
    *(uint8_t*)0x7fff001fef63 = t785;
    *(uint8_t*)0x7fff001fef62 = t786;
    *(uint8_t*)0x7fff001fef61 = t787;
    *(uint64_t*)0x7fff001fef60 = v8994;

    // 0x14079b7cc: mov qword ptr [rdx + 0x168], r13
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9220;

    // 0x14079b7da: mov qword ptr [rdx + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9758;

    // 0x14079b7ff: movzx eax, cl
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x14079b832: mov qword ptr [r10 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t790;
    *(uint8_t*)0x7fff001fefb6 = t791;
    *(uint8_t*)0x7fff001fefb5 = t792;
    *(uint8_t*)0x7fff001fefb4 = t793;
    *(uint8_t*)0x7fff001fefb3 = t794;
    *(uint8_t*)0x7fff001fefb2 = t795;
    *(uint8_t*)0x7fff001fefb1 = t796;
    *(uint64_t*)0x7fff001fefb0 = v9897;

    // 0x14079b87d: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t797;
    *(uint8_t*)0x7fff001fefde = t798;
    *(uint8_t*)0x7fff001fefdd = t799;
    *(uint8_t*)0x7fff001fefdc = t800;
    *(uint8_t*)0x7fff001fefdb = t801;
    *(uint8_t*)0x7fff001fefda = t802;
    *(uint8_t*)0x7fff001fefd9 = t803;
    *(uint64_t*)0x7fff001fefd8 = v9964;

    // 0x14079b892: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t804;
    *(uint8_t*)0x7fff001fefe6 = t805;
    *(uint8_t*)0x7fff001fefe5 = t806;
    *(uint8_t*)0x7fff001fefe4 = t807;
    *(uint8_t*)0x7fff001fefe3 = t808;
    *(uint8_t*)0x7fff001fefe2 = t809;
    *(uint8_t*)0x7fff001fefe1 = t810;
    *(uint64_t*)0x7fff001fefe0 = v9985;

    // 0x14042904b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x140429050;

    // 0x140429058: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x14042905c;

    // 0x14008ed48: push rsi
    *(uint8_t*)0x7fff001feff7 = t811;
    *(uint8_t*)0x7fff001feff6 = t812;
    *(uint8_t*)0x7fff001feff5 = t813;
    *(uint8_t*)0x7fff001feff4 = t814;
    *(uint8_t*)0x7fff001feff3 = t815;
    *(uint8_t*)0x7fff001feff2 = t816;
    *(uint8_t*)0x7fff001feff1 = t817;
    *(uint64_t*)0x7fff001feff0 = v10234;

    // 0x14008ed49: push rbx
    *(uint8_t*)0x7fff001fefef = t818;
    *(uint8_t*)0x7fff001fefee = t819;
    *(uint8_t*)0x7fff001fefed = t820;
    *(uint8_t*)0x7fff001fefec = t821;
    *(uint8_t*)0x7fff001fefeb = t822;
    *(uint8_t*)0x7fff001fefea = t823;
    *(uint8_t*)0x7fff001fefe9 = t824;
    *(uint64_t*)0x7fff001fefe8 = v10264;

    // 0x14008edc6: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xed;
    *(uint64_t*)0x7fff001fefb8 = 0x14008edc8;

    // 0x5c7713d040e10c18: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t825;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t825;

    // 0x5c7713d040e10c1a: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t826;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t826;

    // 0x5c7713d040e10c1c: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t827;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t827;

    // 0x5c7713d040e10c1e: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t828;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t828;

    // 0x5c7713d040e10c20: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t829;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t829;

    // 0x5c7713d040e10c22: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t830;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t830;

    // 0x5c7713d040e10c24: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t831;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t831;

    // 0x5c7713d040e10c26: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t832;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t832;

    // 0x5c7713d040e10c28: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t833;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t833;

    // 0x5c7713d040e10c2a: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t834;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t834;

    // 0x5c7713d040e10c2c: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t835;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t835;

    // 0x5c7713d040e10c2e: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t836;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t836;

    // 0x5c7713d040e10c30: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t837;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t837;

    // 0x5c7713d040e10c32: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t838;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t838;

    // 0x5c7713d040e10c34: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t839;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t839;

    // 0x5c7713d040e10c36: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t840;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t840;

    // 0x5c7713d040e10c38: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t841;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t841;

    // 0x5c7713d040e10c3a: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t842;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t842;

    // 0x5c7713d040e10c3c: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t843;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t843;

    // 0x5c7713d040e10c3e: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t844;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t844;

    // 0x5c7713d040e10c40: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t845;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t845;

    // 0x5c7713d040e10c42: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t846;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t846;

    // 0x5c7713d040e10c44: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t847;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t847;

    // 0x5c7713d040e10c46: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t848;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t848;

    // 0x5c7713d040e10c48: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t849;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t849;

    // 0x5c7713d040e10c4a: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t850;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t850;

    // 0x5c7713d040e10c4c: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t851;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t851;

    // 0x5c7713d040e10c4e: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t852;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t852;

    // 0x5c7713d040e10c50: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t853;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t853;

    // 0x5c7713d040e10c52: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t854;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t854;

    // 0x5c7713d040e10c54: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t855;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t855;

    // 0x5c7713d040e10c56: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t856;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t856;

    // 0x5c7713d040e10c58: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t857;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t857;

    // 0x5c7713d040e10c5a: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t858;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t858;

    // 0x5c7713d040e10c5c: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t859;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t859;

    // 0x5c7713d040e10c5e: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t860;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t860;

    // 0x5c7713d040e10c60: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t861;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t861;

    // 0x5c7713d040e10c62: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t862;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t862;

    // 0x5c7713d040e10c64: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t863;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t863;

    // 0x5c7713d040e10c66: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t864;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t864;

    // 0x5c7713d040e10c68: add byte ptr [rax], al
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t865;
    *(uint8_t*)0xe7b7ee3c5bbdedc0 = t865;
```
