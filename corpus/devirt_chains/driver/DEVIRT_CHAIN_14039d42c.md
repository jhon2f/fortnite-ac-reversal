# Devirtualized pseudocode — chain driver_14039d42c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039d42c` |
| seed | `0x4b213462f583010` |
| insns_emulated | `3821` |
| expected_insns | `1448` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1376 |
| raw mem_writes | 6235 |
| stmts after lifting | 3143 |
| constant-only writes before fold | 1637 |
| constant-only writes after fold  | 1637 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 941 |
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
   rip = 0x17d7a31d5cd257d8
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2792)
    t2 = (v2934 * v2792)
    t3 = (v2936 + v2940)
    t4 = (v2979 + v2964)
    t5 = zext<?>(v3023)
    t6 = zext<?>(v3026)
    t7 = (v3034 >> 0x19)
    t8 = concat(0x0, ((v3052 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3060)
   t10 = (v3069 << 0x19)
   t11 = (v3027 | v3071)
   t12 = (v3021 >> 0x32)
   t13 = concat(0x0, ((v3104 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3108)
   t15 = zext<?>(v3116)
   t16 = (v3125 & v3078)
   t17 = (v3117 << 0x32)
   t18 = (v3127 | v3134)
   t19 = (v3252 - v3141)
   t20 = (v3749 * v3537)
   t21 = zext<?>(v3768)
   t22 = zext<?>(v3771)
   t23 = zext<?>(v3796)
   t24 = zext<?>(v3814)
   t25 = zext<?>(v3838)
   t26 = concat(extract<63:16>(v3815), extract<15:0>(v3814))
   t27 = zext<?>(v3862)
   t28 = zext<?>(v3871)
   t29 = zext<?>(v3879)
   t30 = (v3889 ^ v3887)
   t31 = (v3891 * v3887)
   t32 = (v3902 >> 0x3c)
   t33 = (v3911 >> 0x20)
   t34 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t35 = (v3929 ^ v3927)
   t36 = (v3931 * v3927)
   t37 = (v3942 >> 0x3c)
   t38 = (v3951 >> 0x20)
   t39 = (v3953 >> (zext<64>(extract<7:0>(v3944)) & 0x3f))
   t40 = (v3920 ^ v3898)
   t41 = (v3967 * v3887)
   t42 = (v3960 ^ v3938)
   t43 = (v3978 * v3927)
   t44 = (v3974 ^ v3985)
   t45 = (v3998 ^ v3989)
   t46 = concat(extract<63:8>(v3938), ((v4005 == 1) ? 0x1 : 0x0))
   t47 = (v4026 ^ v4024)
   t48 = (v4039 * v4024)
   t49 = (v4050 >> 0x3c)
   t50 = (v4059 >> 0x20)
   t51 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
   t52 = (v4068 ^ v4046)
   t53 = (v4075 * v4024)
   t54 = (v4082 ^ v3996)
   t55 = (v4106 ^ v4086)
   t56 = concat(0x0, ((v4120 == 1) ? 0x1 : 0x0))
   t57 = (v4150 ^ v4148)
   t58 = (v4152 * v4148)
   t59 = (v4163 >> 0x3c)
   t60 = (v4172 >> 0x20)
   t61 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t62 = (v4181 ^ v4159)
   t63 = (v4188 * v4148)
   t64 = zext<?>(v4199)
   t65 = concat(extract<63:8>(v4200), (((v4120 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)))
   t66 = (v4195 ^ v4093)
   t67 = (v4216 ^ v4209)
   t68 = concat(0x0, ((v4223 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4248)
   t70 = zext<?>(v4251)
   t71 = (v4252 | v3731)
   t72 = (v3254 * v4270)
   t73 = (v4283 - v3141)
   t74 = (v4277 + v3141)
   t75 = (v4285 - v4277)
   t76 = (v4381 * v4270)
   t77 = (v4395 - v4383)
   t78 = (v4413 + v4383)
   t79 = (v4421 + v4429)
   t80 = (v4503 * v4270)
   t81 = (v4509 - v4505)
   t82 = (v4525 + v4505)
   t83 = (v4533 + v4541)
   t84 = (v4666 * v4270)
   t85 = (v4672 - v4668)
   t86 = (v4688 + v4668)
   t87 = (v4696 + v4704)
   t88 = (v4756 * v4270)
   t89 = (v4762 - v4758)
   t90 = (v4778 + v4758)
   t91 = (v4786 + v4794)
   t92 = (v4846 * v4270)
   t93 = (v4852 - v4848)
   t94 = (v4868 + v4848)
   t95 = (v4887 + v4895)
   t96 = (v4947 * v4270)
   t97 = (v4949 - v4957)
   t98 = (v4969 + v4957)
   t99 = (v4977 + v4985)
  t100 = (v5345 * v4270)
  t101 = (v5384 - v5353)
  t102 = (v5400 + v5392)
  t103 = (v5839 - v5353)
  t104 = (v5847 - v5574)
  t105 = (v5863 + v5855)
  t106 = (v5873 + v5353)
  t107 = (v5881 + v5574)
  t108 = (v5947 * v5943)
  t109 = (v5949 + v2794)
  t110 = (v5935 + v5953)
  t111 = (v5971 + v5953)
  t112 = (v5978 - v5988)
  t113 = (v6000 + v5992)
  t114 = (v6010 * v5945)
  t115 = (v5988 + v6012)
  t116 = (v6179 ^ v6177)
  t117 = (v6181 * v6177)
  t118 = (v6192 >> 0x3c)
  t119 = (v6201 >> 0x20)
  t120 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
  t121 = (v6210 ^ v6188)
  t122 = (v6217 * v6177)
  t123 = (v6224 ^ v3996)
  t124 = (v6260 + v6252)
  t125 = (v6262 * v4252)
  t126 = (v6489 - v6316)
  t127 = (v6688 - v6316)
  t128 = (v6690 - v6503)
  t129 = (v6708 + v6700)
  t130 = (v6316 + v6722)
  t131 = (v6724 + v6726)
  t132 = (v6726 + v6316)
  t133 = (v6797 - v6749)
  t134 = (v6864 - v6316)
  t135 = (v6866 - v6728)
  t136 = (v6898 + v6890)
  t137 = (v7337 - v6316)
  t138 = (v7339 - v6698)
  t139 = (v7379 + v7371)
  t140 = (v7439 - v7437)
  t141 = (v7455 * v7437)
  t142 = (v7461 * v7469)
  t143 = -(v7477)
  t144 = (v7493 - v7437)
  t145 = (v7485 - v7539)
  t146 = (v7572 - v7539)
  t147 = (v7471 + v7475)
  t148 = (v7600 + v7539)
  t149 = (v7710 * v7684)
  t150 = (v7716 * v7469)
  t151 = -(v7724)
  t152 = (v7738 - v7684)
  t153 = (v7724 + v7702)
  t154 = (v7756 + v7740)
  t155 = (v7730 - v7766)
  t156 = zext<?>(v7778)
  t157 = (v7740 + v7779)
  t158 = (v7792 - v7766)
  t159 = (v7748 + v7766)
  t160 = (v7993 + v7991)
  t161 = (v8024 | v7728)
  t162 = (v8031 * v7995)
  t163 = (v8042 - v8038)
  t164 = (v8005 + v8044)
  t165 = (v8070 - v8038)
  t166 = (v8038 + v8062)
  t167 = (v8102 + v8094)
  t168 = (v8146 | v4000)
  t169 = (v8148 | v4115)
  t170 = concat(0x0, ((v8214 == 0) ? 0x1 : 0x0))
  t171 = zext<?>(v8218)
  t172 = (v8237 * v3537)
  t173 = (v8243 | v8195)
  t174 = (v8239 * v8245)
  t175 = (v8263 + v3751)
  t176 = (v8309 * v7728)
  t177 = (v8295 + v8317)
  t178 = -(v8317)
  t179 = (v8337 + v8321)
  t180 = zext<?>(v8355)
  t181 = zext<?>(v8363)
  t182 = zext<?>(v8378)
  t183 = zext<?>(v8381)
  t184 = zext<?>(v8389)
  t185 = (v8404 >> 0x18)
  t186 = zext<?>(v8413)
  t187 = zext<?>(v8416)
  t188 = zext<?>(v8433)
  t189 = zext<?>(v8436)
  t190 = concat(0x0, (((~(v8470) & ~(v8474)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8488)
  t192 = zext<?>(v8504)
  t193 = zext<?>(v8513)
  t194 = (v8505 << 0x18)
  t195 = (v8353 >> 0x30)
  t196 = zext<?>(v8562)
  t197 = concat(0x0, (((~(v8634) & ~(v8638)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v8729)
  t199 = zext<?>(v8738)
  t200 = concat(0x0, ((v8759 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v8763)
  t202 = zext<?>(v8771)
  t203 = zext<?>(v8779)
  t204 = zext<?>(v8788)
  t205 = zext<?>(v8805)
  t206 = (v8814 & v8528)
  t207 = (v8806 << 0x30)
  t208 = (v8816 | v8823)
  t209 = (v8873 - v8830)
  t210 = (v8966 * v8974)
  t211 = (v8944 - v8976)
  t212 = (v8980 - v8976)
  t213 = (v8996 - v9014)
  t214 = (v8988 - v9014)
  t215 = (v9004 + v9014)
  t216 = (v9062 + v9054)
  t217 = (v9103 | v8219)
  t218 = (v9119 * v9121)
  t219 = (v9110 * v9121)
  t220 = (v9133 * v9131)
  t221 = (v9135 + v9123)
  t222 = (v9147 * v9121)
  t223 = (v9149 + v7779)
  t224 = (v9127 * v9117)
  t225 = (v9121 * v9131)
  t226 = (v9153 + v9161)
  t227 = (v9165 + v9161)
  t228 = (v9246 | v8974)
  t229 = (v9253 * v3002)
  t230 = (v9264 + v9260)
  t231 = (v9276 * v3602)
  t232 = (v9283 * v8245)
  t233 = (v9287 + v6012)
  t234 = zext<?>(v9356)
  t235 = concat(extract<63:8>(v9357), (((v4223 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0)))
  t236 = zext<?>(v9367)
  t237 = zext<?>(v9372)
  t238 = (v9425 | v9373)
  t239 = (v9432 * v9340)
  t240 = extract<127:64>((zext<?>(v9432) * 0x8bd08ae9c28852a4))
  t241 = -(v9450)
  t242 = -((v9454 + zext<?>(v9526)))
  t243 = (v9524 - v9314)
  t244 = (v9532 - (v9324 + zext<?>(v9555)))
  t245 = (v9553 + v9569)
  t246 = ((v9561 + v9324) + zext<?>(v9573))
  t247 = (v9622 - v9450)
  t248 = -((v9454 + zext<?>(v9640)))
  t249 = (v9662 + v9450)
  t250 = ((v9670 + v9454) + zext<?>(v9693))
  t251 = (v9699 + zext<?>(v9709))
  t252 = (v9771 + v9763)
  t253 = (v9773 * v9781)
  t254 = (v9795 * v9781)
  t255 = (v9781 * v9801)
  t256 = (v9807 * v9803)
  t257 = (v9813 * v9803)
  t258 = (v9836 - v9801)
  t259 = (v9828 + v9838)
  t260 = (v9815 - v9866)
  t261 = (v9856 - v9866)
  t262 = (v9902 + v9894)
  t263 = (v9809 + v9801)
  t264 = (v9936 + v9866)
  t265 = (v9991 - v9989)
  t266 = (v10001 + v9993)
  t267 = (v10015 - v9989)
  t268 = (v10035 + v10033)
  t269 = (v10045 - v9989)
  t270 = (v10077 + v10069)
  t271 = (v10087 + v9783)
  t272 = (v10119 + v10111)
  t273 = -(v9797)
  t274 = (v10168 + v10160)
  t275 = (v10160 - v10178)
  t276 = (v9793 + v10182)
  t277 = (v10210 + v10202)
  t278 = (v10232 + v10224)
  t279 = (v10254 + v10246)
  t280 = (v10268 + v9797)
  t281 = (v10276 + v10178)
  t282 = (v10324 + v10316)
  t283 = (v10326 + v7418)
  t284 = zext<?>(v10424)
  t285 = (v10511 * v10509)
  t286 = (v10517 >> 0x20)
  t287 = (v10526 >> 0x3c)
  t288 = (v10519 >> (zext<64>(extract<7:0>(v10528)) & 0x3f))
  t289 = (v10535 ^ v10513)
  t290 = (v10544 * v10509)
  t291 = (v10551 ^ v10505)
  t292 = (v10507 << 0x30)
  t293 = (v10562 | v10400)
  t294 = (v10576 * v10555)
  t295 = -(v10578)
  t296 = (v10594 * v10555)
  t297 = (v10600 ^ v10505)
  t298 = (v10602 ^ v10596)
  t299 = (v10616 * v10555)
  t300 = (v10622 - v10618)
  t301 = extract<63:56>(v2048)
  t302 = extract<55:48>(v2048)
  t303 = extract<47:40>(v2048)
  t304 = extract<39:32>(v2048)
  t305 = extract<31:24>(v2048)
  t306 = extract<23:16>(v2048)
  t307 = extract<15:8>(v2048)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2054)
  t316 = extract<55:48>(v2054)
  t317 = extract<47:40>(v2054)
  t318 = extract<39:32>(v2054)
  t319 = extract<31:24>(v2054)
  t320 = extract<23:16>(v2054)
  t321 = extract<15:8>(v2054)
  t322 = extract<63:56>(v2058)
  t323 = extract<55:48>(v2058)
  t324 = extract<47:40>(v2058)
  t325 = extract<39:32>(v2058)
  t326 = extract<31:24>(v2058)
  t327 = extract<23:16>(v2058)
  t328 = extract<15:8>(v2058)
  t329 = extract<63:56>(v2056)
  t330 = extract<55:48>(v2056)
  t331 = extract<47:40>(v2056)
  t332 = extract<39:32>(v2056)
  t333 = extract<31:24>(v2056)
  t334 = extract<23:16>(v2056)
  t335 = extract<15:8>(v2056)
  t336 = extract<63:56>(v2051)
  t337 = extract<55:48>(v2051)
  t338 = extract<47:40>(v2051)
  t339 = extract<39:32>(v2051)
  t340 = extract<31:24>(v2051)
  t341 = extract<23:16>(v2051)
  t342 = extract<15:8>(v2051)
  t343 = extract<63:56>(v2053)
  t344 = extract<55:48>(v2053)
  t345 = extract<47:40>(v2053)
  t346 = extract<39:32>(v2053)
  t347 = extract<31:24>(v2053)
  t348 = extract<23:16>(v2053)
  t349 = extract<15:8>(v2053)
  t350 = extract<63:56>(v2055)
  t351 = extract<55:48>(v2055)
  t352 = extract<47:40>(v2055)
  t353 = extract<39:32>(v2055)
  t354 = extract<31:24>(v2055)
  t355 = extract<23:16>(v2055)
  t356 = extract<15:8>(v2055)
  t357 = extract<63:56>(v2057)
  t358 = extract<55:48>(v2057)
  t359 = extract<47:40>(v2057)
  t360 = extract<39:32>(v2057)
  t361 = extract<31:24>(v2057)
  t362 = extract<23:16>(v2057)
  t363 = extract<15:8>(v2057)
  t364 = extract<63:56>(v2403)
  t365 = extract<55:48>(v2403)
  t366 = extract<47:40>(v2403)
  t367 = extract<39:32>(v2403)
  t368 = extract<31:24>(v2403)
  t369 = extract<23:16>(v2403)
  t370 = extract<15:8>(v2403)
  t371 = extract<63:56>(v2059)
  t372 = extract<55:48>(v2059)
  t373 = extract<47:40>(v2059)
  t374 = extract<39:32>(v2059)
  t375 = extract<31:24>(v2059)
  t376 = extract<23:16>(v2059)
  t377 = extract<15:8>(v2059)
  t378 = extract<63:56>(v2049)
  t379 = extract<55:48>(v2049)
  t380 = extract<47:40>(v2049)
  t381 = extract<39:32>(v2049)
  t382 = extract<31:24>(v2049)
  t383 = extract<23:16>(v2049)
  t384 = extract<15:8>(v2049)
  t385 = extract<63:56>(v2792)
  t386 = extract<55:48>(v2792)
  t387 = extract<47:40>(v2792)
  t388 = extract<39:32>(v2792)
  t389 = extract<31:24>(v2792)
  t390 = extract<23:16>(v2792)
  t391 = extract<15:8>(v2792)
  t392 = extract<63:56>(v2981)
  t393 = extract<55:48>(v2981)
  t394 = extract<47:40>(v2981)
  t395 = extract<39:32>(v2981)
  t396 = extract<31:24>(v2981)
  t397 = extract<23:16>(v2981)
  t398 = extract<15:8>(v2981)
  t399 = extract<31:0>((0x34 + v3021))
  t400 = (v3023 & 0x1ffffff)
  t401 = (v3026 - 0x34)
  t402 = (extract<31:0>(v3036) + extract<31:0>(v3058))
  t403 = (v3060 & 0x1ffffff)
  t404 = (extract<31:0>(v3106) & extract<31:0>(v3058))
  t405 = (v3108 + extract<31:0>(v3085))
  t406 = extract<63:56>(v3511)
  t407 = extract<55:48>(v3511)
  t408 = extract<47:40>(v3511)
  t409 = extract<39:32>(v3511)
  t410 = extract<31:24>(v3511)
  t411 = extract<23:16>(v3511)
  t412 = extract<15:8>(v3511)
  t413 = extract<63:56>(v3537)
  t414 = extract<55:48>(v3537)
  t415 = extract<47:40>(v3537)
  t416 = extract<39:32>(v3537)
  t417 = extract<31:24>(v3537)
  t418 = extract<23:16>(v3537)
  t419 = extract<15:8>(v3537)
  t420 = extract<63:56>(v3563)
  t421 = extract<55:48>(v3563)
  t422 = extract<47:40>(v3563)
  t423 = extract<39:32>(v3563)
  t424 = extract<31:24>(v3563)
  t425 = extract<23:16>(v3563)
  t426 = extract<15:8>(v3563)
  t427 = extract<63:56>(v3576)
  t428 = extract<55:48>(v3576)
  t429 = extract<47:40>(v3576)
  t430 = extract<39:32>(v3576)
  t431 = extract<31:24>(v3576)
  t432 = extract<23:16>(v3576)
  t433 = extract<15:8>(v3576)
  t434 = extract<63:56>(v3589)
  t435 = extract<55:48>(v3589)
  t436 = extract<47:40>(v3589)
  t437 = extract<39:32>(v3589)
  t438 = extract<31:24>(v3589)
  t439 = extract<23:16>(v3589)
  t440 = extract<15:8>(v3589)
  t441 = extract<63:56>(v3602)
  t442 = extract<55:48>(v3602)
  t443 = extract<47:40>(v3602)
  t444 = extract<39:32>(v3602)
  t445 = extract<31:24>(v3602)
  t446 = extract<23:16>(v3602)
  t447 = extract<15:8>(v3602)
  t448 = extract<63:56>(v3615)
  t449 = extract<55:48>(v3615)
  t450 = extract<47:40>(v3615)
  t451 = extract<39:32>(v3615)
  t452 = extract<31:24>(v3615)
  t453 = extract<23:16>(v3615)
  t454 = extract<15:8>(v3615)
  t455 = extract<63:56>(v3654)
  t456 = extract<55:48>(v3654)
  t457 = extract<47:40>(v3654)
  t458 = extract<39:32>(v3654)
  t459 = extract<31:24>(v3654)
  t460 = extract<23:16>(v3654)
  t461 = extract<15:8>(v3654)
  t462 = extract<63:56>(v3751)
  t463 = extract<55:48>(v3751)
  t464 = extract<47:40>(v3751)
  t465 = extract<39:32>(v3751)
  t466 = extract<31:24>(v3751)
  t467 = extract<23:16>(v3751)
  t468 = extract<15:8>(v3751)
  t469 = extract<31:0>(v3751)
  t470 = (v3768 & 0x3ffff)
  t471 = (extract<31:0>(v3751) >> 0x12)
  t472 = (v3796 & 0x3ffff)
  t473 = extract<31:0>(v3854)
  t474 = (v3862 << 0x12)
  t475 = (v3871 | v3838)
  t476 = extract<63:56>(v4000)
  t477 = extract<55:48>(v4000)
  t478 = extract<47:40>(v4000)
  t479 = extract<39:32>(v4000)
  t480 = extract<31:24>(v4000)
  t481 = extract<23:16>(v4000)
  t482 = extract<15:8>(v4000)
  t483 = ((v4005 == 1) ? 0x1 : 0x0)
  t484 = extract<63:56>(v3880)
  t485 = extract<55:48>(v3880)
  t486 = extract<47:40>(v3880)
  t487 = extract<39:32>(v3880)
  t488 = extract<31:24>(v3879)
  t489 = extract<23:16>(v3879)
  t490 = extract<15:8>(v3879)
  t491 = extract<63:56>(v3996)
  t492 = extract<55:48>(v3996)
  t493 = extract<47:40>(v3996)
  t494 = extract<39:32>(v3996)
  t495 = extract<31:24>(v3996)
  t496 = extract<23:16>(v3996)
  t497 = extract<15:8>(v3996)
  t498 = extract<63:56>(v4115)
  t499 = extract<55:48>(v4115)
  t500 = extract<47:40>(v4115)
  t501 = extract<39:32>(v4115)
  t502 = extract<31:24>(v4115)
  t503 = extract<23:16>(v4115)
  t504 = extract<15:8>(v4115)
  t505 = extract<31:0>(v4135)
  t506 = extract<63:56>(v4218)
  t507 = extract<55:48>(v4218)
  t508 = extract<47:40>(v4218)
  t509 = extract<39:32>(v4218)
  t510 = extract<31:24>(v4218)
  t511 = extract<23:16>(v4218)
  t512 = extract<15:8>(v4218)
  t513 = ((v4223 == 1) ? 0x1 : 0x0)
  t514 = extract<31:0>(v4238)
  t515 = (((v4120 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0))
  t516 = zext<?>(v4247)
  t517 = (v4248 & extract<31:0>(v4238))
  t518 = extract<63:56>(v4252)
  t519 = extract<55:48>(v4252)
  t520 = extract<47:40>(v4252)
  t521 = extract<39:32>(v4252)
  t522 = extract<31:24>(v4251)
  t523 = extract<23:16>(v4251)
  t524 = extract<15:8>(v4251)
  t525 = extract<63:56>(v5903)
  t526 = extract<55:48>(v5903)
  t527 = extract<47:40>(v5903)
  t528 = extract<39:32>(v5903)
  t529 = extract<31:24>(v5903)
  t530 = extract<23:16>(v5903)
  t531 = extract<15:8>(v5903)
  t532 = extract<63:56>(v6012)
  t533 = extract<55:48>(v6012)
  t534 = extract<47:40>(v6012)
  t535 = extract<39:32>(v6012)
  t536 = extract<31:24>(v6012)
  t537 = extract<23:16>(v6012)
  t538 = extract<15:8>(v6012)
  t539 = extract<63:56>(v6041)
  t540 = extract<55:48>(v6041)
  t541 = extract<47:40>(v6041)
  t542 = extract<39:32>(v6041)
  t543 = extract<31:24>(v6041)
  t544 = extract<23:16>(v6041)
  t545 = extract<15:8>(v6041)
  t546 = extract<63:56>(v6228)
  t547 = extract<55:48>(v6228)
  t548 = extract<47:40>(v6228)
  t549 = extract<39:32>(v6228)
  t550 = extract<31:24>(v6228)
  t551 = extract<23:16>(v6228)
  t552 = extract<15:8>(v6228)
  t553 = extract<63:56>(v6698)
  t554 = extract<55:48>(v6698)
  t555 = extract<47:40>(v6698)
  t556 = extract<39:32>(v6698)
  t557 = extract<31:24>(v6698)
  t558 = extract<23:16>(v6698)
  t559 = extract<15:8>(v6698)
  t560 = extract<63:56>(v7044)
  t561 = extract<55:48>(v7044)
  t562 = extract<47:40>(v7044)
  t563 = extract<39:32>(v7044)
  t564 = extract<31:24>(v7044)
  t565 = extract<23:16>(v7044)
  t566 = extract<15:8>(v7044)
  t567 = extract<63:56>(v7295)
  t568 = extract<55:48>(v7295)
  t569 = extract<47:40>(v7295)
  t570 = extract<39:32>(v7295)
  t571 = extract<31:24>(v7295)
  t572 = extract<23:16>(v7295)
  t573 = extract<15:8>(v7295)
  t574 = extract<63:56>(v7418)
  t575 = extract<55:48>(v7418)
  t576 = extract<47:40>(v7418)
  t577 = extract<39:32>(v7418)
  t578 = extract<31:24>(v7418)
  t579 = extract<23:16>(v7418)
  t580 = extract<15:8>(v7418)
  t581 = extract<63:56>(v7663)
  t582 = extract<55:48>(v7663)
  t583 = extract<47:40>(v7663)
  t584 = extract<39:32>(v7663)
  t585 = extract<31:24>(v7663)
  t586 = extract<23:16>(v7663)
  t587 = extract<15:8>(v7663)
  t588 = extract<31:0>(v3576)
  t589 = extract<63:56>(v7779)
  t590 = extract<55:48>(v7779)
  t591 = extract<47:40>(v7779)
  t592 = extract<39:32>(v7779)
  t593 = extract<63:56>(v8127)
  t594 = extract<55:48>(v8127)
  t595 = extract<47:40>(v8127)
  t596 = extract<39:32>(v8127)
  t597 = extract<31:24>(v8127)
  t598 = extract<23:16>(v8127)
  t599 = extract<15:8>(v8127)
  t600 = (0x1 & extract<31:0>(v8216))
  t601 = extract<63:56>(v8219)
  t602 = extract<55:48>(v8219)
  t603 = extract<47:40>(v8219)
  t604 = extract<39:32>(v8219)
  t605 = extract<31:24>(v8218)
  t606 = extract<23:16>(v8218)
  t607 = extract<15:8>(v8218)
  t608 = extract<63:56>(v8245)
  t609 = extract<55:48>(v8245)
  t610 = extract<47:40>(v8245)
  t611 = extract<39:32>(v8245)
  t612 = extract<31:24>(v8245)
  t613 = extract<23:16>(v8245)
  t614 = extract<15:8>(v8245)
  t615 = extract<31:0>(v8353)
  t616 = (v8378 & 0xffffff)
  t617 = (v8363 & 0xffffff)
  t618 = extract<31:0>(v8406)
  t619 = (v8413 & 0xffffff)
  t620 = -(v8389)
  t621 = (v8433 & 0xffffff)
  t622 = -(extract<31:0>(v8476))
  t623 = (0xffffff & v8504)
  t624 = extract<63:56>(v8542)
  t625 = extract<55:48>(v8542)
  t626 = extract<47:40>(v8542)
  t627 = extract<39:32>(v8542)
  t628 = extract<31:24>(v8542)
  t629 = extract<23:16>(v8542)
  t630 = extract<15:8>(v8542)
  t631 = extract<31:0>(v8542)
  t632 = (v8513 - v8488)
  t633 = extract<63:56>(v8642)
  t634 = extract<55:48>(v8642)
  t635 = extract<47:40>(v8642)
  t636 = extract<39:32>(v8642)
  t637 = extract<31:24>(v8642)
  t638 = extract<23:16>(v8642)
  t639 = extract<15:8>(v8642)
  t640 = extract<63:56>(v8655)
  t641 = extract<55:48>(v8655)
  t642 = extract<47:40>(v8655)
  t643 = extract<39:32>(v8655)
  t644 = extract<31:24>(v8655)
  t645 = extract<23:16>(v8655)
  t646 = extract<15:8>(v8655)
  t647 = extract<63:56>(v7877)
  t648 = extract<55:48>(v7877)
  t649 = extract<47:40>(v7877)
  t650 = extract<39:32>(v7877)
  t651 = extract<31:24>(v7877)
  t652 = extract<23:16>(v7877)
  t653 = extract<15:8>(v7877)
  t654 = extract<63:56>(v8692)
  t655 = extract<55:48>(v8692)
  t656 = extract<47:40>(v8692)
  t657 = extract<39:32>(v8692)
  t658 = extract<31:24>(v8692)
  t659 = extract<23:16>(v8692)
  t660 = extract<15:8>(v8692)
  t661 = extract<63:56>(v8267)
  t662 = extract<55:48>(v8267)
  t663 = extract<47:40>(v8267)
  t664 = extract<39:32>(v8267)
  t665 = extract<31:24>(v8267)
  t666 = extract<23:16>(v8267)
  t667 = extract<15:8>(v8267)
  t668 = extract<63:56>(v8341)
  t669 = extract<55:48>(v8341)
  t670 = extract<47:40>(v8341)
  t671 = extract<39:32>(v8341)
  t672 = extract<31:24>(v8341)
  t673 = extract<23:16>(v8341)
  t674 = extract<15:8>(v8341)
  t675 = (v8436 + extract<31:0>(v8476))
  t676 = -(v8729)
  t677 = (v8738 & 0xffffff)
  t678 = (extract<31:0>(v8761) & extract<31:0>(v8476))
  t679 = (v8763 | extract<31:0>(v8727))
  t680 = (v8771 + v8562)
  t681 = (v8788 - v8779)
  t682 = extract<63:56>(v8887)
  t683 = extract<55:48>(v8887)
  t684 = extract<47:40>(v8887)
  t685 = extract<39:32>(v8887)
  t686 = extract<31:24>(v8887)
  t687 = extract<23:16>(v8887)
  t688 = extract<15:8>(v8887)
  t689 = extract<63:56>(v9076)
  t690 = extract<55:48>(v9076)
  t691 = extract<47:40>(v9076)
  t692 = extract<39:32>(v9076)
  t693 = extract<31:24>(v9076)
  t694 = extract<23:16>(v9076)
  t695 = extract<15:8>(v9076)
  t696 = extract<63:56>(v9209)
  t697 = extract<55:48>(v9209)
  t698 = extract<47:40>(v9209)
  t699 = extract<39:32>(v9209)
  t700 = extract<31:24>(v9209)
  t701 = extract<23:16>(v9209)
  t702 = extract<15:8>(v9209)
  t703 = extract<63:56>(v9291)
  t704 = extract<55:48>(v9291)
  t705 = extract<47:40>(v9291)
  t706 = extract<39:32>(v9291)
  t707 = extract<31:24>(v9291)
  t708 = extract<23:16>(v9291)
  t709 = extract<15:8>(v9291)
  t710 = (((v4223 == 1) ? 0x1 : 0x0) & ((v4005 == 1) ? 0x1 : 0x0))
  t711 = zext<?>(v9366)
  t712 = (extract<31:0>(v9370) & v9367)
  t713 = extract<63:56>(v9266)
  t714 = extract<55:48>(v9266)
  t715 = extract<47:40>(v9266)
  t716 = extract<39:32>(v9266)
  t717 = extract<31:24>(v9266)
  t718 = extract<23:16>(v9266)
  t719 = extract<15:8>(v9266)
  t720 = extract<63:56>(v9678)
  t721 = extract<55:48>(v9678)
  t722 = extract<47:40>(v9678)
  t723 = extract<39:32>(v9678)
  t724 = extract<31:24>(v9678)
  t725 = extract<23:16>(v9678)
  t726 = extract<15:8>(v9678)
  t727 = extract<63:56>(v9707)
  t728 = extract<55:48>(v9707)
  t729 = extract<47:40>(v9707)
  t730 = extract<39:32>(v9707)
  t731 = extract<31:24>(v9707)
  t732 = extract<23:16>(v9707)
  t733 = extract<15:8>(v9707)
  t734 = extract<63:56>(v9715)
  t735 = extract<55:48>(v9715)
  t736 = extract<47:40>(v9715)
  t737 = extract<39:32>(v9715)
  t738 = extract<31:24>(v9715)
  t739 = extract<23:16>(v9715)
  t740 = extract<15:8>(v9715)
  t741 = extract<63:56>(v9968)
  t742 = extract<55:48>(v9968)
  t743 = extract<47:40>(v9968)
  t744 = extract<39:32>(v9968)
  t745 = extract<31:24>(v9968)
  t746 = extract<23:16>(v9968)
  t747 = extract<15:8>(v9968)
  t748 = extract<63:56>(v10135)
  t749 = extract<55:48>(v10135)
  t750 = extract<47:40>(v10135)
  t751 = extract<39:32>(v10135)
  t752 = extract<31:24>(v10135)
  t753 = extract<23:16>(v10135)
  t754 = extract<15:8>(v10135)
  t755 = concat(v9735, v9736, v9737, v9738, v9739, v9740, v9741, v9742, v9724, v9725, v9726, v9727, v9728, v9729, v9730, v9731)
  t756 = extract<63:56>(v10382)
  t757 = extract<55:48>(v10382)
  t758 = extract<47:40>(v10382)
  t759 = extract<39:32>(v10382)
  t760 = extract<31:24>(v10382)
  t761 = extract<23:16>(v10382)
  t762 = extract<15:8>(v10382)
  t763 = extract<63:56>(v10390)
  t764 = extract<55:48>(v10390)
  t765 = extract<47:40>(v10390)
  t766 = extract<39:32>(v10390)
  t767 = extract<31:24>(v10390)
  t768 = extract<23:16>(v10390)
  t769 = extract<15:8>(v10390)
  t770 = extract<63:56>(v10422)
  t771 = extract<55:48>(v10422)
  t772 = extract<47:40>(v10422)
  t773 = extract<39:32>(v10422)
  t774 = extract<31:24>(v10422)
  t775 = extract<23:16>(v10422)
  t776 = extract<15:8>(v10422)
  t777 = extract<63:56>(v10420)
  t778 = extract<55:48>(v10420)
  t779 = extract<47:40>(v10420)
  t780 = extract<39:32>(v10420)
  t781 = extract<31:24>(v10420)
  t782 = extract<23:16>(v10420)
  t783 = extract<15:8>(v10420)
  t784 = extract<7:0>(v10569)
  t785 = (0x2 * extract<7:0>(v10569))
  t786 = (0x3 * extract<7:0>(v10569))
  t787 = (0x4 * extract<7:0>(v10569))
  t788 = (0x5 * extract<7:0>(v10569))
  t789 = (0x6 * extract<7:0>(v10569))
  t790 = (0x7 * extract<7:0>(v10569))
  t791 = (0x8 * extract<7:0>(v10569))
  t792 = (0x9 * extract<7:0>(v10569))
  t793 = (0xa * extract<7:0>(v10569))
  t794 = (0xb * extract<7:0>(v10569))
  t795 = (0xc * extract<7:0>(v10569))
  t796 = (0xd * extract<7:0>(v10569))
  t797 = (0xe * extract<7:0>(v10569))
  t798 = (0xf * extract<7:0>(v10569))
  t799 = (0x10 * extract<7:0>(v10569))
  t800 = (0x11 * extract<7:0>(v10569))
  t801 = (0x12 * extract<7:0>(v10569))
  t802 = (0x13 * extract<7:0>(v10569))
  t803 = (0x14 * extract<7:0>(v10569))
  t804 = (0x15 * extract<7:0>(v10569))
  t805 = (0x16 * extract<7:0>(v10569))
  t806 = (0x17 * extract<7:0>(v10569))
  t807 = (0x18 * extract<7:0>(v10569))
  t808 = (0x19 * extract<7:0>(v10569))
  t809 = (0x1a * extract<7:0>(v10569))
  t810 = (0x1b * extract<7:0>(v10569))
  t811 = (0x1c * extract<7:0>(v10569))
  t812 = (0x1d * extract<7:0>(v10569))
  t813 = (0x1e * extract<7:0>(v10569))
  t814 = (0x1f * extract<7:0>(v10569))
  t815 = (0x20 * extract<7:0>(v10569))
  t816 = (0x21 * extract<7:0>(v10569))
  t817 = (0x22 * extract<7:0>(v10569))
  t818 = (0x23 * extract<7:0>(v10569))
  t819 = (0x24 * extract<7:0>(v10569))
  t820 = (0x25 * extract<7:0>(v10569))
  t821 = (0x26 * extract<7:0>(v10569))
  t822 = (0x27 * extract<7:0>(v10569))
  t823 = (0x28 * extract<7:0>(v10569))
  t824 = (0x29 * extract<7:0>(v10569))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140098f6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a8b90f: mov rbp, rsp
    rbp = v2770;

    // 0x142a8b919: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142a8b91e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x142a8b92a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142a8b93c: imul rdi, rdx
    rdi = t1;

    // 0x142a8b959: add rdi, rax
    rdi = v2811;

    // 0x142a8b95c: mov r10, rax
    r10 = v2828;

    // 0x142a8b95f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142a8b996: mov r11, rcx
    r11 = v2913;

    // 0x142a8b9b5: imul r8, rdx
    r8 = t2;

    // 0x142a8b9c0: add r8, rcx
    r8 = t3;

    // 0x142a8b9c3: add r8, rax
    r8 = v2942;

    // 0x142a8b9c6: imul r8, r11
    r8 = v2950;

    // 0x142a8b9df: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142a8b9e4: add rcx, rax
    rcx = t4;

    // 0x142a8b9f8: add rax, qword ptr [r12 + 0x128]
    rax = v3000;

    // 0x142a8ba07: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142a8ba0f: lea ecx, [rax + 0x34]
    rcx = t5;

    // 0x142a8ba12: and ecx, 0x1ffffff
    rcx = t6;

    // 0x142a8ba18: mov rdx, rax
    rdx = v3021;

    // 0x142a8ba1b: shr rdx, 0x19
    rdx = t7;

    // 0x142a8ba24: setb sil
    rsi = t8;

    // 0x142a8ba28: add edx, esi
    rdx = t9;

    // 0x142a8ba2a: mov r9, rdx
    r9 = v3061;

    // 0x142a8ba2d: shl r9, 0x19
    r9 = t10;

    // 0x142a8ba31: or rcx, r9
    rcx = t11;

    // 0x142a8ba34: shr rax, 0x32
    rax = t12;

    // 0x142a8ba41: sete r9b
    r9 = t13;

    // 0x142a8ba45: and r9d, esi
    r9 = t14;

    // 0x142a8ba48: add r9d, eax
    r9 = t15;

    // 0x142a8ba55: and r14, rcx
    r14 = t16;

    // 0x142a8ba58: shl r9, 0x32
    r9 = t17;

    // 0x142a8ba5c: or r14, r9
    r14 = t18;

    // 0x142a8ba69: mov rsi, r10
    rsi = v2851;

    // 0x142a8ba6c: xor rsi, rdx
    rsi = v3148;

    // 0x142a8ba73: mov rcx, rsi
    rcx = v3159;

    // 0x142a8ba7a: mov rbx, rsi
    rbx = v3159;

    // 0x142a8ba8e: mov r15, r10
    r15 = v2851;

    // 0x142a8ba91: xor r10, r9
    r10 = v3188;

    // 0x142a8ba98: mov rcx, r10
    rcx = v3199;

    // 0x142a8ba9f: mov r11, r10
    r11 = v3199;

    // 0x142a8babe: mov rsi, rdx
    rsi = v3250;

    // 0x142a8bac1: sub rsi, r14
    rsi = t19;

    // 0x142a8bac7: mov r13, rbx
    r13 = v3235;

    // 0x142a8bae0: mov rbx, rcx
    rbx = v3298;

    // 0x142a8baf4: mov rax, r15
    rax = v3190;

    // 0x142a8bafb: mov r10, r15
    r10 = v3190;

    // 0x142a8bafe: xor r10, r9
    r10 = v3313;

    // 0x142a8bb05: mov rcx, r10
    rcx = v3337;

    // 0x142a8bb0c: mov r11, r10
    r11 = v3337;

    // 0x142a8bb43: mov r15, r10
    r15 = v3432;

    // 0x142a8bb57: mov r11, rax
    r11 = v3315;

    // 0x142a8bb5a: xor r11, r10
    r11 = v3447;

    // 0x142a8bb61: mov rcx, r11
    rcx = v3458;

    // 0x142a8bb68: mov r9, r11
    r9 = v3458;

    // 0x142a8bb79: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a8bb84: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142a8bb9c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a8bbab: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142a8bbba: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a8bbc9: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142a8bbd8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a8bbe4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142a8bbf3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a8bc20: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a8bc3a: mov rdi, r15
    rdi = v3434;

    // 0x142a8bc65: or r13, rdi
    r13 = v3718;

    // 0x142a8bc79: imul rbx, rax
    rbx = t20;

    // 0x142a8bc89: mov r8d, ebx
    r8 = t21;

    // 0x142a8bc8c: and r8d, edi
    r8 = t22;

    // 0x142a8bc98: mov r10d, ebx
    r10 = t23;

    // 0x142a8bc9b: sub r10d, ecx
    r10 = t23;

    // 0x142a8bca1: shr ebx, 0x12
    rbx = t24;

    // 0x142a8bcac: and r10d, edi
    r10 = t25;

    // 0x142a8bcb2: adc bx, 0
    rbx = t26;

    // 0x142a8bcb6: sub ebx, ecx
    rbx = t27;

    // 0x142a8bcb8: shl ebx, 0x12
    rbx = t28;

    // 0x142a8bcbb: or ebx, r10d
    rbx = t29;

    // 0x142a8bcc8: mov r9, rbx
    r9 = v3880;

    // 0x142a8bccb: xor r9, r8
    r9 = t30;

    // 0x142a8bcce: imul r9, r8
    r9 = t31;

    // 0x142a8bcd2: mov rcx, r9
    rcx = v3898;

    // 0x142a8bcd5: shr rcx, 0x3c
    rcx = t32;

    // 0x142a8bcd9: mov rdi, r9
    rdi = v3898;

    // 0x142a8bcdc: shr rdi, 0x20
    rdi = t33;

    // 0x142a8bce0: shr rdi, cl
    rdi = t34;

    // 0x142a8bced: mov r15, rbx
    r15 = v3880;

    // 0x142a8bcf0: xor r15, r10
    r15 = t35;

    // 0x142a8bcf3: imul r15, r10
    r15 = t36;

    // 0x142a8bcf7: mov rcx, r15
    rcx = v3938;

    // 0x142a8bcfa: shr rcx, 0x3c
    rcx = t37;

    // 0x142a8bcfe: mov rax, r15
    rax = v3938;

    // 0x142a8bd01: shr rax, 0x20
    rax = t38;

    // 0x142a8bd05: shr rax, cl
    rax = t39;

    // 0x142a8bd08: xor rdi, r9
    rdi = t40;

    // 0x142a8bd0b: imul rdi, r8
    rdi = t41;

    // 0x142a8bd0f: xor rax, r15
    rax = t42;

    // 0x142a8bd12: imul rax, r10
    rax = t43;

    // 0x142a8bd16: xor rdi, rax
    rdi = t44;

    // 0x142a8bd19: mov r10, rax
    r10 = v3985;

    // 0x142a8bd26: xor rax, rdi
    rax = t45;

    // 0x142a8bd30: sete r15b
    r15 = t46;

    // 0x142a8bd42: mov r8, rbx
    r8 = v3880;

    // 0x142a8bd4c: xor r8, rdi
    r8 = t47;

    // 0x142a8bd4f: imul r8, rdi
    r8 = t48;

    // 0x142a8bd53: mov rcx, r8
    rcx = v4046;

    // 0x142a8bd56: shr rcx, 0x3c
    rcx = t49;

    // 0x142a8bd5a: mov r9, r8
    r9 = v4046;

    // 0x142a8bd5d: shr r9, 0x20
    r9 = t50;

    // 0x142a8bd61: shr r9, cl
    r9 = t51;

    // 0x142a8bd64: xor r9, r8
    r9 = t52;

    // 0x142a8bd67: imul r9, rdi
    r9 = t53;

    // 0x142a8bd6b: xor r9, r10
    r9 = t54;

    // 0x142a8bd6e: mov r11, r10
    r11 = v3996;

    // 0x142a8bd84: xor rax, r9
    rax = t55;

    // 0x142a8bd8e: sete cl
    rcx = t56;

    // 0x142a8bd91: mov r10, rcx
    r10 = v4133;

    // 0x142a8bda5: mov r8, rbx
    r8 = v3880;

    // 0x142a8bda8: xor r8, rdi
    r8 = t57;

    // 0x142a8bdab: imul r8, rdi
    r8 = t58;

    // 0x142a8bdaf: mov rcx, r8
    rcx = v4159;

    // 0x142a8bdb2: shr rcx, 0x3c
    rcx = t59;

    // 0x142a8bdb6: mov r9, r8
    r9 = v4159;

    // 0x142a8bdb9: shr r9, 0x20
    r9 = t60;

    // 0x142a8bdbd: shr r9, cl
    r9 = t61;

    // 0x142a8bdc0: xor r9, r8
    r9 = t62;

    // 0x142a8bdc3: imul r9, rdi
    r9 = t63;

    // 0x142a8bdc7: mov ecx, r10d
    rcx = t64;

    // 0x142a8bdca: and cl, r15b
    rcx = t65;

    // 0x142a8bdcd: xor r9, r11
    r9 = t66;

    // 0x142a8bdda: xor rax, r9
    rax = t67;

    // 0x142a8bdea: sete r8b
    r8 = t68;

    // 0x142a8bdf5: movzx ecx, cl
    rcx = t69;

    // 0x142a8bdf8: and ecx, r8d
    rcx = t70;

    // 0x142a8bdff: or rcx, r13
    rcx = t71;

    // 0x142a8be02: imul rsi, rcx
    rsi = t72;

    // 0x142a8be0d: mov rdi, rbx
    rdi = v4281;

    // 0x142a8be10: sub rdi, r14
    rdi = t73;

    // 0x142a8be13: lea rax, [rsi + r14]
    rax = t74;

    // 0x142a8be17: sub rdi, rsi
    rdi = t75;

    // 0x142a8be1a: mov r11, qword ptr [rbp - 0x10]
    r11 = v2913;

    // 0x142a8be1e: imul rdi, r11
    rdi = v4295;

    // 0x142a8be3a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3550;

    // 0x142a8be45: mov r9, rax
    r9 = v4333;

    // 0x142a8be52: mov r14, qword ptr [rbp - 0x28]
    r14 = v2853;

    // 0x142a8be7e: imul r8, rcx
    r8 = t76;

    // 0x142a8be88: sub rdi, r8
    rdi = t77;

    // 0x142a8be8b: mov r15, r9
    r15 = v4337;

    // 0x142a8be91: add rax, r8
    rax = t78;

    // 0x142a8be94: imul rdi, r11
    rdi = v4403;

    // 0x142a8be98: add rax, rdi
    rax = t79;

    // 0x142a8bee8: imul r9, rcx
    r9 = t80;

    // 0x142a8beef: sub rdi, r9
    rdi = t81;

    // 0x142a8bef5: add rax, r9
    rax = t82;

    // 0x142a8bef8: imul rdi, r11
    rdi = v4517;

    // 0x142a8befc: add rax, rdi
    rax = t83;

    // 0x142a8bf6f: imul r9, rcx
    r9 = t84;

    // 0x142a8bf76: sub rdi, r9
    rdi = t85;

    // 0x142a8bf7c: add rax, r9
    rax = t86;

    // 0x142a8bf7f: imul rdi, r11
    rdi = v4680;

    // 0x142a8bf83: add rax, rdi
    rax = t87;

    // 0x142a8bfb3: imul r9, rcx
    r9 = t88;

    // 0x142a8bfba: sub rdi, r9
    rdi = t89;

    // 0x142a8bfc0: add rax, r9
    rax = t90;

    // 0x142a8bfc3: imul rdi, r11
    rdi = v4770;

    // 0x142a8bfc7: add rax, rdi
    rax = t91;

    // 0x142a8bff7: imul r9, rcx
    r9 = t92;

    // 0x142a8bffe: sub rdi, r9
    rdi = t93;

    // 0x142a8c00b: add rax, r9
    rax = t94;

    // 0x142a8c00e: imul rdi, r11
    rdi = v4860;

    // 0x142a8c012: add rax, rdi
    rax = t95;

    // 0x142a8c045: imul r9, rcx
    r9 = t96;

    // 0x142a8c049: sub rdi, r9
    rdi = t97;

    // 0x142a8c04f: add rax, r9
    rax = t98;

    // 0x142a8c052: imul rdi, r11
    rdi = v4961;

    // 0x142a8c056: add rax, rdi
    rax = t99;

    // 0x142a8c070: mov r13, qword ptr [rbp - 0x78]
    r13 = v2794;

    // 0x142a8c0be: mov r15, r14
    r15 = v4341;

    // 0x142a8c0c5: mov r8, rdi
    r8 = v5097;

    // 0x142a8c0cb: mov r9, rbx
    r9 = v4281;

    // 0x142a8c0ce: mov rsi, rbx
    rsi = v4281;

    // 0x142a8c0e1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2883;

    // 0x142a8c0e8: or rsi, r8
    rsi = v5099;

    // 0x142a8c0eb: mov rbx, r8
    rbx = v5099;

    // 0x142a8c0f6: add rdi, rax
    rdi = v5101;

    // 0x142a8c10e: mov r14, r10
    r14 = v4331;

    // 0x142a8c111: mov rax, r10
    rax = v4331;

    // 0x142a8c117: mov r8, r9
    r8 = v5109;

    // 0x142a8c144: mov r9, r13
    r9 = v5008;

    // 0x142a8c173: imul rsi, r11
    rsi = v5250;

    // 0x142a8c177: mov r10, r11
    r10 = v4303;

    // 0x142a8c19b: mov rsi, r15
    rsi = v5095;

    // 0x142a8c1b1: imul r15, rcx
    r15 = t100;

    // 0x142a8c1b5: mov rcx, r14
    rcx = v5180;

    // 0x142a8c1b8: mov r13, r14
    r13 = v5180;

    // 0x142a8c1dc: sub rax, r15
    rax = t101;

    // 0x142a8c1e9: add r14, rax
    r14 = t102;

    // 0x142a8c214: mov rax, rbx
    rax = v5279;

    // 0x142a8c21e: mov rcx, rax
    rcx = v5456;

    // 0x142a8c225: mov r9, rax
    r9 = v5456;

    // 0x142a8c243: mov rax, r9
    rax = v5502;

    // 0x142a8c250: mov rdi, rbx
    rdi = v5279;

    // 0x142a8c25a: mov rcx, rdi
    rcx = v5519;

    // 0x142a8c261: mov r9, rdi
    r9 = v5519;

    // 0x142a8c268: shr r9, cl
    r9 = v5534;

    // 0x142a8c27e: imul r14, r10
    r14 = v5402;

    // 0x142a8c285: mov r10, rax
    r10 = v5506;

    // 0x142a8c2ad: mov rdi, rbx
    rdi = v5279;

    // 0x142a8c2b0: mov rax, rbx
    rax = v5279;

    // 0x142a8c2c1: mov rcx, rdi
    rcx = v5637;

    // 0x142a8c2c8: mov r9, rdi
    r9 = v5637;

    // 0x142a8c2d9: mov rbx, r10
    rbx = v5585;

    // 0x142a8c310: mov rcx, rax
    rcx = v5732;

    // 0x142a8c317: mov r9, rax
    r9 = v5732;

    // 0x142a8c358: add rdx, r8
    rdx = v5809;

    // 0x142a8c35b: sub rdx, r15
    rdx = t103;

    // 0x142a8c35e: sub rdx, r14
    rdx = t104;

    // 0x142a8c36b: add rcx, rdx
    rcx = t105;

    // 0x142a8c375: add r12, r15
    r12 = t106;

    // 0x142a8c378: add r12, r14
    r12 = t107;

    // 0x142a8c37b: mov r14, qword ptr [rbp - 0x68]
    r14 = v5099;

    // 0x142a8c383: add r12, rcx
    r12 = v5889;

    // 0x142a8c394: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2853;

    // 0x142a8c3b2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3602;

    // 0x142a8c3b9: mov rax, rsi
    rax = v5945;

    // 0x142a8c3bc: imul rax, rdx
    rax = t108;

    // 0x142a8c3c0: add rax, qword ptr [rbp - 0x78]
    rax = t109;

    // 0x142a8c3c4: add rcx, rax
    rcx = t110;

    // 0x142a8c3d4: add rdx, rax
    rdx = t111;

    // 0x142a8c3d7: mov r11, qword ptr [rbp - 0x10]
    r11 = v2913;

    // 0x142a8c3db: imul rcx, r11
    rcx = v5961;

    // 0x142a8c3df: sub rdx, rcx
    rdx = t112;

    // 0x142a8c3ec: add rax, rdx
    rax = t113;

    // 0x142a8c3f9: imul rdx, rsi
    rdx = t114;

    // 0x142a8c404: add rcx, rdx
    rcx = t115;

    // 0x142a8c40b: mov r12, r14
    r12 = v5897;

    // 0x142a8c40e: add rax, rcx
    rax = v6027;

    // 0x142a8c422: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3190;

    // 0x142a8c426: xor rdi, rdx
    rdi = v6060;

    // 0x142a8c42d: mov rcx, rdi
    rcx = v6071;

    // 0x142a8c434: mov rsi, rdi
    rsi = v6071;

    // 0x142a8c45f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3698;

    // 0x142a8c46a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3419;

    // 0x142a8c47e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3880;

    // 0x142a8c485: xor r9, rsi
    r9 = t116;

    // 0x142a8c488: imul r9, rsi
    r9 = t117;

    // 0x142a8c48c: mov rcx, r9
    rcx = v6188;

    // 0x142a8c48f: shr rcx, 0x3c
    rcx = t118;

    // 0x142a8c493: mov r8, r9
    r8 = v6188;

    // 0x142a8c496: shr r8, 0x20
    r8 = t119;

    // 0x142a8c49a: shr r8, cl
    r8 = t120;

    // 0x142a8c49d: xor r8, r9
    r8 = t121;

    // 0x142a8c4a0: imul r8, rsi
    r8 = t122;

    // 0x142a8c4a4: xor r8, qword ptr [rbp - 0xb8]
    r8 = t123;

    // 0x142a8c4b6: mov rcx, r8
    rcx = v6228;

    // 0x142a8c4b9: sub rcx, rdx
    rcx = v6250;

    // 0x142a8c4c6: add r14, rcx
    r14 = t124;

    // 0x142a8c4c9: imul r14, qword ptr [rbp - 0x70]
    r14 = t125;

    // 0x142a8c4d8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5167;

    // 0x142a8c4df: mov r8, r9
    r8 = v6276;

    // 0x142a8c4e2: xor r8, rdi
    r8 = v6274;

    // 0x142a8c4e9: mov rcx, r8
    rcx = v6287;

    // 0x142a8c4f0: mov rsi, r8
    rsi = v6287;

    // 0x142a8c4fa: add r14, rdx
    r14 = v6270;

    // 0x142a8c50e: mov r8, r9
    r8 = v6276;

    // 0x142a8c511: xor r8, rdi
    r8 = v6335;

    // 0x142a8c518: mov rcx, r8
    rcx = v6346;

    // 0x142a8c51f: mov rdx, r8
    rdx = v6346;

    // 0x142a8c54a: mov rdi, r9
    rdi = v6276;

    // 0x142a8c54d: xor rdi, rsi
    rdi = v6402;

    // 0x142a8c554: mov rcx, rdi
    rcx = v6413;

    // 0x142a8c55b: mov r8, rdi
    r8 = v6413;

    // 0x142a8c58f: sub rdi, r14
    rdi = t126;

    // 0x142a8c592: imul rdi, rsi
    rdi = v6491;

    // 0x142a8c596: mov r15, rdi
    r15 = v6499;

    // 0x142a8c5aa: mov r10, r9
    r10 = v6276;

    // 0x142a8c5ad: mov r8, r9
    r8 = v6276;

    // 0x142a8c5b0: xor r8, rdi
    r8 = v6514;

    // 0x142a8c5b7: mov rcx, r8
    rcx = v6527;

    // 0x142a8c5be: mov r9, r8
    r9 = v6527;

    // 0x142a8c5cf: mov rdi, r11
    rdi = v5986;

    // 0x142a8c5f4: mov r9, rsi
    r9 = v6599;

    // 0x142a8c605: mov rdi, r10
    rdi = v6516;

    // 0x142a8c608: xor rdi, rsi
    rdi = v6619;

    // 0x142a8c60f: mov rcx, rdi
    rcx = v6630;

    // 0x142a8c616: mov r8, rdi
    r8 = v6630;

    // 0x142a8c631: mov rcx, r8
    rcx = v6670;

    // 0x142a8c634: sub rcx, r14
    rcx = t127;

    // 0x142a8c637: mov rsi, r15
    rsi = v6503;

    // 0x142a8c63a: sub rcx, r15
    rcx = t128;

    // 0x142a8c647: add r15, rcx
    r15 = t129;

    // 0x142a8c64e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3498;

    // 0x142a8c655: lea rax, [r14 + rcx]
    rax = t130;

    // 0x142a8c659: lea rdx, [rsi + r15]
    rdx = v6698;

    // 0x142a8c65d: mov r9, rsi
    r9 = v6698;

    // 0x142a8c664: add rax, rdx
    rax = t131;

    // 0x142a8c667: add rdx, r14
    rdx = t132;

    // 0x142a8c674: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5279;

    // 0x142a8c682: mov rcx, r8
    rcx = v6768;

    // 0x142a8c689: mov rdi, r8
    rdi = v6768;

    // 0x142a8c69d: sub r10, rdx
    r10 = t133;

    // 0x142a8c6b7: mov r11, r12
    r11 = v6039;

    // 0x142a8c6c8: mov rcx, rdi
    rcx = v6818;

    // 0x142a8c6cb: sub rcx, r14
    rcx = t134;

    // 0x142a8c6ce: sub rcx, r9
    rcx = t135;

    // 0x142a8c6d1: sub rcx, r15
    rcx = v6874;

    // 0x142a8c6d4: sub rcx, r10
    rcx = v6882;

    // 0x142a8c6e1: add rdx, rcx
    rdx = t136;

    // 0x142a8c6ee: mov rbx, qword ptr [rbp - 0x128]
    rbx = v2807;

    // 0x142a8c6f5: mov r12, rbx
    r12 = v6910;

    // 0x142a8c6f8: xor r12, rdi
    r12 = v6908;

    // 0x142a8c6ff: mov rcx, r12
    rcx = v6921;

    // 0x142a8c706: mov rsi, r12
    rsi = v6921;

    // 0x142a8c71a: mov r9, rbx
    r9 = v6910;

    // 0x142a8c71d: xor r9, r8
    r9 = v6950;

    // 0x142a8c724: mov rcx, r9
    rcx = v6961;

    // 0x142a8c72b: mov r13, r9
    r13 = v6961;

    // 0x142a8c732: shr r13, cl
    r13 = v6976;

    // 0x142a8c743: add rax, r10
    rax = v6741;

    // 0x142a8c746: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5817;

    // 0x142a8c755: add rax, rdx
    rax = v7012;

    // 0x142a8c784: mov r8, rbx
    r8 = v6910;

    // 0x142a8c787: xor r8, rdi
    r8 = v7086;

    // 0x142a8c78e: mov rcx, r8
    rcx = v7097;

    // 0x142a8c795: mov r9, r8
    r9 = v7097;

    // 0x142a8c7c8: mov r8, rbx
    r8 = v6910;

    // 0x142a8c7cb: xor r8, rdi
    r8 = v7160;

    // 0x142a8c7d2: mov rcx, r8
    rcx = v7171;

    // 0x142a8c7d9: mov r9, r8
    r9 = v7171;

    // 0x142a8c7fa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5287;

    // 0x142a8c7fe: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5559;

    // 0x142a8c81f: mov r8, rbx
    r8 = v6910;

    // 0x142a8c822: xor r8, rdi
    r8 = v7251;

    // 0x142a8c829: mov rcx, r8
    rcx = v7262;

    // 0x142a8c830: mov r9, r8
    r9 = v7262;

    // 0x142a8c844: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5903;

    // 0x142a8c848: mov rax, qword ptr [rbp - 0x158]
    rax = v6041;

    // 0x142a8c864: mov rax, r9
    rax = v7319;

    // 0x142a8c867: sub rax, r14
    rax = t137;

    // 0x142a8c86a: sub rax, qword ptr [rbp - 0x20]
    rax = t138;

    // 0x142a8c86e: sub rax, r15
    rax = v7347;

    // 0x142a8c871: sub rax, r10
    rax = v7355;

    // 0x142a8c874: sub rax, rdx
    rax = v7363;

    // 0x142a8c881: add rcx, rax
    rcx = t139;

    // 0x142a8c895: mov rbx, rax
    rbx = v7405;

    // 0x142a8c898: add rcx, qword ptr [rbp - 0x150]
    rcx = v7044;

    // 0x142a8c8a3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x142a8c8a7: mov r11, qword ptr [rbp - 0x90]
    r11 = v4452;

    // 0x142a8c8ae: sub r11, rcx
    r11 = t140;

    // 0x142a8c8b1: mov r9, qword ptr [rbp - 0x18]
    r9 = v6159;

    // 0x142a8c8c3: imul r15, rcx
    r15 = t141;

    // 0x142a8c8c7: sub r15, r11
    r15 = v7457;

    // 0x142a8c8ca: mov r8, qword ptr [rbp - 0x70]
    r8 = v4252;

    // 0x142a8c8ce: imul r15, r8
    r15 = t142;

    // 0x142a8c8d2: lea rax, [r11 + rcx]
    rax = v7437;

    // 0x142a8c8d6: add r11, r15
    r11 = v7471;

    // 0x142a8c8d9: neg r11
    r11 = t143;

    // 0x142a8c8dc: mov rdx, r11
    rdx = v7485;

    // 0x142a8c8df: sub rdx, rcx
    rdx = t144;

    // 0x142a8c8e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2853;

    // 0x142a8c8ec: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5167;

    // 0x142a8c8f6: add rsi, rdx
    rsi = v7495;

    // 0x142a8c8f9: mov r13, qword ptr [rbp - 0x38]
    r13 = v6471;

    // 0x142a8c8fd: imul rsi, r13
    rsi = v7529;

    // 0x142a8c901: sub r11, rsi
    r11 = t145;

    // 0x142a8c904: mov rcx, r11
    rcx = v7543;

    // 0x142a8c907: mov r14, qword ptr [rbp - 0x30]
    r14 = v6599;

    // 0x142a8c90f: mov r10, qword ptr [rbp - 0x48]
    r10 = v7022;

    // 0x142a8c913: mov rdi, r10
    rdi = v7559;

    // 0x142a8c916: mov r12, qword ptr [rbp - 0x10]
    r12 = v6847;

    // 0x142a8c91a: or rdi, r12
    rdi = v7563;

    // 0x142a8c91d: add rdx, qword ptr [rbp - 0x60]
    rdx = v7495;

    // 0x142a8c921: sub rdx, rsi
    rdx = t146;

    // 0x142a8c924: sub rdx, rcx
    rdx = v7580;

    // 0x142a8c92b: add r15, rax
    r15 = t147;

    // 0x142a8c92e: add r15, rsi
    r15 = t148;

    // 0x142a8c931: sub r11, rcx
    r11 = v7543;

    // 0x142a8c934: add r15, rcx
    r15 = v7608;

    // 0x142a8c937: sub r11, rdx
    r11 = v7616;

    // 0x142a8c93a: add r15, rdx
    r15 = v7624;

    // 0x142a8c945: add r15, r11
    r15 = v7640;

    // 0x142a8c94f: mov rdx, r9
    rdx = v7449;

    // 0x142a8c952: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3511;

    // 0x142a8c979: add rcx, rsi
    rcx = v7684;

    // 0x142a8c986: imul r15, rsi
    r15 = t149;

    // 0x142a8c98a: add r15, rax
    r15 = v7712;

    // 0x142a8c98d: imul r15, r8
    r15 = t150;

    // 0x142a8c991: mov r11, r8
    r11 = v7469;

    // 0x142a8c994: sub rax, r15
    rax = t151;

    // 0x142a8c997: mov rdx, rax
    rdx = v7730;

    // 0x142a8c99a: sub rdx, rsi
    rdx = t152;

    // 0x142a8c99d: add r15, rcx
    r15 = t153;

    // 0x142a8c9a0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3615;

    // 0x142a8c9a7: add rcx, rdx
    rcx = t154;

    // 0x142a8c9aa: imul rcx, r13
    rcx = v7758;

    // 0x142a8c9ae: sub rax, rcx
    rax = t155;

    // 0x142a8c9b1: mov esi, dword ptr [rbp - 0x138]
    rsi = t156;

    // 0x142a8c9be: add rdx, rsi
    rdx = t157;

    // 0x142a8c9c1: sub rdx, rcx
    rdx = t158;

    // 0x142a8c9c4: add r15, rcx
    r15 = t159;

    // 0x142a8c9c7: mov rcx, rax
    rcx = v7770;

    // 0x142a8c9ce: sub rdx, rcx
    rdx = v7800;

    // 0x142a8c9d1: sub rax, rcx
    rax = v7770;

    // 0x142a8c9d4: add r15, rcx
    r15 = v7808;

    // 0x142a8c9db: sub rax, rdx
    rax = v7830;

    // 0x142a8c9de: add r15, rdx
    r15 = v7838;

    // 0x142a8c9e1: or r10, rbx
    r10 = v7416;

    // 0x142a8c9e8: add r15, rax
    r15 = v7858;

    // 0x142a8c9f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2853;

    // 0x142a8c9fc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3524;

    // 0x142a8ca03: mov rcx, r8
    rcx = v7896;

    // 0x142a8ca27: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5065;

    // 0x142a8ca2e: or rcx, rsi
    rcx = v7942;

    // 0x142a8ca31: or rcx, r10
    rcx = v7944;

    // 0x142a8ca34: imul rcx, rdx
    rcx = v7910;

    // 0x142a8ca59: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2981;

    // 0x142a8ca60: add rsi, rax
    rsi = t160;

    // 0x142a8ca63: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2964;

    // 0x142a8ca6d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3731;

    // 0x142a8ca74: mov rax, rdx
    rax = v8013;

    // 0x142a8ca7a: or rax, r14
    rax = v8017;

    // 0x142a8ca7d: or rax, r11
    rax = t161;

    // 0x142a8ca80: imul rax, rsi
    rax = t162;

    // 0x142a8ca84: mov rcx, r8
    rcx = v7896;

    // 0x142a8ca87: sub rcx, rax
    rcx = t163;

    // 0x142a8ca8a: add rdi, rcx
    rdi = t164;

    // 0x142a8caa0: sub rsi, rdi
    rsi = v7995;

    // 0x142a8caa3: sub rsi, rax
    rsi = t165;

    // 0x142a8caa6: add rax, rcx
    rax = t166;

    // 0x142a8caa9: add rax, rdi
    rax = v8086;

    // 0x142a8cab6: add rcx, rax
    rcx = t167;

    // 0x142a8cac1: add rcx, rsi
    rcx = v8104;

    // 0x142a8cac8: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4218;

    // 0x142a8cacf: or rsi, qword ptr [rbp - 0xd8]
    rsi = t168;

    // 0x142a8cad6: or r12, r13
    r12 = v7537;

    // 0x142a8cae0: mov rcx, r14
    rcx = v7553;

    // 0x142a8cae3: or rcx, r12
    rcx = v8155;

    // 0x142a8caed: mov rax, r10
    rax = v7866;

    // 0x142a8caf0: or rax, rcx
    rax = v8175;

    // 0x142a8caf5: or rsi, qword ptr [rbp - 0x170]
    rsi = t169;

    // 0x142a8cafc: setne cl
    rcx = t170;

    // 0x142a8caff: and edx, ecx
    rdx = t171;

    // 0x142a8cb12: imul r13, qword ptr [rbp - 0x180]
    r13 = t172;

    // 0x142a8cb1a: mov rcx, rdx
    rcx = v8219;

    // 0x142a8cb1d: or rcx, rax
    rcx = t173;

    // 0x142a8cb27: imul r13, rcx
    r13 = t174;

    // 0x142a8cb2b: add r13, qword ptr [rbp - 0x178]
    r13 = t175;

    // 0x142a8cb32: mov r9, qword ptr [rbp - 0x18]
    r9 = v6159;

    // 0x142a8cb36: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3550;

    // 0x142a8cb5d: add rsi, rdx
    rsi = v8277;

    // 0x142a8cb6e: add rcx, r9
    rcx = v8305;

    // 0x142a8cb71: imul rcx, r11
    rcx = t176;

    // 0x142a8cb75: add rsi, rcx
    rsi = t177;

    // 0x142a8cb78: sub r9, rcx
    r9 = t178;

    // 0x142a8cb7b: imul r9, rax
    r9 = v8329;

    // 0x142a8cb7f: add r9, rsi
    r9 = t179;

    // 0x142a8cb82: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5167;

    // 0x142a8cb8c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3589;

    // 0x142a8cb90: or eax, ecx
    rax = t180;

    // 0x142a8cb92: lea r10d, [r12 + rcx]
    r10 = t181;

    // 0x142a8cb96: mov esi, r10d
    rsi = t181;

    // 0x142a8cba1: mov ebx, ecx
    rbx = t182;

    // 0x142a8cba3: and ebx, edx
    rbx = t183;

    // 0x142a8cba5: and esi, edx
    rsi = t184;

    // 0x142a8cbaa: mov r8, rcx
    r8 = v8353;

    // 0x142a8cbad: shr r8, 0x18
    r8 = t185;

    // 0x142a8cbb1: mov r14d, r8d
    r14 = t186;

    // 0x142a8cbb4: and r14d, edx
    r14 = t187;

    // 0x142a8cbb7: mov rax, r12
    rax = v8349;

    // 0x142a8cbbe: lea r11d, [rax + r8]
    r11 = t188;

    // 0x142a8cbc2: or r8d, eax
    r8 = t189;

    // 0x142a8cbd2: seta bl
    rbx = t190;

    // 0x142a8cbd5: add r11d, edi
    r11 = t188;

    // 0x142a8cbd8: mov esi, r11d
    rsi = t188;

    // 0x142a8cbdb: and esi, edx
    rsi = t191;

    // 0x142a8cbe0: sub r11d, ebx
    r11 = t192;

    // 0x142a8cbe3: and edx, r11d
    rdx = t193;

    // 0x142a8cbe6: shl r11, 0x18
    r11 = t194;

    // 0x142a8cbea: or r10, r11
    r10 = v8521;

    // 0x142a8cbf1: shr rcx, 0x30
    rcx = t195;

    // 0x142a8cbfc: or r11d, ecx
    r11 = t196;

    // 0x142a8cc1f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x142a8cc26: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7418;

    // 0x142a8cc2d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7663;

    // 0x142a8cc3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7972;

    // 0x142a8cc47: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8127;

    // 0x142a8cc5d: seta al
    rax = t197;

    // 0x142a8cc60: add r8d, ebx
    r8 = t198;

    // 0x142a8cc63: neg r8d
    r8 = t199;

    // 0x142a8cc6f: sete cl
    rcx = t200;

    // 0x142a8cc72: and ecx, ebx
    rcx = t201;

    // 0x142a8cc74: or ecx, eax
    rcx = t202;

    // 0x142a8cc76: add ecx, r11d
    rcx = t203;

    // 0x142a8cc79: add r12d, dword ptr [rbp - 0x40]
    r12 = t204;

    // 0x142a8cc7d: add r12d, r14d
    r12 = t204;

    // 0x142a8cc80: sub r12d, ecx
    r12 = t205;

    // 0x142a8cc8d: and rax, r10
    rax = t206;

    // 0x142a8cc90: shl r12, 0x30
    r12 = t207;

    // 0x142a8cc94: or rax, r12
    rax = t208;

    // 0x142a8cc97: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2883;

    // 0x142a8cc9e: or rcx, qword ptr [rbp - 0xc0]
    rcx = v7924;

    // 0x142a8cca5: mov r9, qword ptr [rbp - 0x10]
    r9 = v6847;

    // 0x142a8cca9: or rcx, r9
    rcx = v8846;

    // 0x142a8ccac: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7866;

    // 0x142a8ccb0: or rcx, rbx
    rcx = v8855;

    // 0x142a8ccb3: mov r8, qword ptr [rbp - 0x30]
    r8 = v6599;

    // 0x142a8ccb7: or rcx, r8
    rcx = v8864;

    // 0x142a8ccba: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3563;

    // 0x142a8ccc1: sub rdx, rax
    rdx = t209;

    // 0x142a8ccc8: add rdx, rax
    rdx = v8830;

    // 0x142a8cccb: mov r10, rsi
    r10 = v8640;

    // 0x142a8cce7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2807;

    // 0x142a8ccee: sub rax, rdi
    rax = v8910;

    // 0x142a8ccfb: add rax, rcx
    rax = v8924;

    // 0x142a8cd11: sub rcx, rax
    rcx = v8924;

    // 0x142a8cd22: add rax, rdi
    rax = v8914;

    // 0x142a8cd25: add rdx, rcx
    rdx = v8944;

    // 0x142a8cd28: mov r14, qword ptr [rbp - 0x70]
    r14 = v4252;

    // 0x142a8cd2c: imul rdx, r14
    rdx = t210;

    // 0x142a8cd30: add rsi, rcx
    rsi = v8944;

    // 0x142a8cd33: sub rcx, rdx
    rcx = t211;

    // 0x142a8cd36: sub rsi, rdx
    rsi = t212;

    // 0x142a8cd39: add rax, rdx
    rax = v8976;

    // 0x142a8cd3c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8175;

    // 0x142a8cd43: imul rdx, rcx
    rdx = v8988;

    // 0x142a8cd47: sub rsi, rdx
    rsi = t213;

    // 0x142a8cd4a: sub rcx, rdx
    rcx = t214;

    // 0x142a8cd4d: add rax, rdx
    rax = t215;

    // 0x142a8cd55: sub rcx, rsi
    rcx = v9026;

    // 0x142a8cd58: add rax, rsi
    rax = v9034;

    // 0x142a8cd65: add rdx, rax
    rdx = t216;

    // 0x142a8cd6d: add rdx, rcx
    rdx = v9064;

    // 0x142a8cd77: mov r15, r10
    r15 = v8895;

    // 0x142a8cd7a: mov rax, r8
    rax = v8864;

    // 0x142a8cd7d: mov r10, r8
    r10 = v8864;

    // 0x142a8cd80: mov r11, qword ptr [rbp - 0x38]
    r11 = v6471;

    // 0x142a8cd84: or rax, r11
    rax = v9101;

    // 0x142a8cd87: or rax, qword ptr [rbp - 0xe0]
    rax = t217;

    // 0x142a8cd9c: mov r8, qword ptr [rbp - 0x138]
    r8 = v3576;

    // 0x142a8cda3: imul rsi, r8
    rsi = t218;

    // 0x142a8cda7: imul rax, r8
    rax = t219;

    // 0x142a8cdb5: mov rcx, rax
    rcx = v9127;

    // 0x142a8cdb8: imul rcx, rdi
    rcx = t220;

    // 0x142a8cdbc: add rcx, rsi
    rcx = t221;

    // 0x142a8cdc3: imul rsi, r8
    rsi = t222;

    // 0x142a8cdc7: add rsi, qword ptr [rbp - 0xd0]
    rsi = t223;

    // 0x142a8cdce: imul rax, rdx
    rax = t224;

    // 0x142a8cdd2: imul r8, rdi
    r8 = t225;

    // 0x142a8cdd6: add rsi, rax
    rsi = t226;

    // 0x142a8cdd9: add r8, rax
    r8 = t227;

    // 0x142a8cde0: add rcx, rsi
    rcx = v9139;

    // 0x142a8cde3: sub r8, rsi
    r8 = v9177;

    // 0x142a8cdea: add r8, rcx
    r8 = v9189;

    // 0x142a8cdf4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8155;

    // 0x142a8ce02: or rcx, rbx
    rcx = v9230;

    // 0x142a8ce05: mov rdi, r10
    rdi = v9099;

    // 0x142a8ce08: or rcx, r10
    rcx = v9237;

    // 0x142a8ce0b: or rcx, r14
    rcx = t228;

    // 0x142a8ce0e: imul rcx, qword ptr [rbp - 0x1e0]
    rcx = t229;

    // 0x142a8ce20: add r8, rcx
    r8 = t230;

    // 0x142a8ce30: imul rax, qword ptr [rbp - 0x120]
    rax = t231;

    // 0x142a8ce38: imul rax, qword ptr [rbp - 0xe8]
    rax = t232;

    // 0x142a8ce40: add rax, qword ptr [rbp - 0x160]
    rax = t233;

    // 0x142a8ce4b: mov r15, qword ptr [rbp - 0x1b8]
    r15 = v3641;

    // 0x142a8ce52: mov rsi, r15
    rsi = v9310;

    // 0x142a8ce55: mov rbx, qword ptr [rbp - 0x190]
    rbx = v4555;

    // 0x142a8ce69: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3628;

    // 0x142a8ce70: mov r9, r13
    r9 = v9326;

    // 0x142a8ce86: mov eax, dword ptr [rbp - 0x118]
    rax = t234;

    // 0x142a8ce8c: and al, byte ptr [rbp - 3]
    rax = t235;

    // 0x142a8ce8f: movzx eax, al
    rax = t236;

    // 0x142a8ce92: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4133;

    // 0x142a8ce99: and edx, eax
    rdx = t237;

    // 0x142a8ce9b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3432;

    // 0x142a8cea8: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3718;

    // 0x142a8ceb1: mov rax, qword ptr [rbp - 0x28]
    rax = v2853;

    // 0x142a8ceb5: mov r10, qword ptr [rbp - 0x68]
    r10 = v5099;

    // 0x142a8cebf: or rax, r11
    rax = v9101;

    // 0x142a8cec5: or rax, rdi
    rax = v9418;

    // 0x142a8cec8: or rax, rdx
    rax = t238;

    // 0x142a8cecb: mov r11, rax
    r11 = v9432;

    // 0x142a8ced2: mul rsi
    rax = t239;
    rdx = t240;

    // 0x142a8ced5: mov rdi, rax
    rdi = v9445;

    // 0x142a8ced8: mov rcx, rdx
    rcx = v9446;

    // 0x142a8cedb: add rcx, r11
    rcx = v9452;

    // 0x142a8cf02: mov rax, r15
    rax = v9310;

    // 0x142a8cf16: add rdx, r14
    rdx = v9491;

    // 0x142a8cf19: mov r14, r13
    r14 = v9326;

    // 0x142a8cf20: add r14, rdx
    r14 = v9502;

    // 0x142a8cf23: sub rax, rdi
    rax = t241;

    // 0x142a8cf26: sbb r14, rcx
    r14 = t242;

    // 0x142a8cf29: mov r15, qword ptr [rbp - 0x108]
    r15 = v2673;

    // 0x142a8cf37: sub rax, rbx
    rax = t243;

    // 0x142a8cf3a: sbb r14, r12
    r14 = t244;

    // 0x142a8cf47: add rax, rdx
    rax = t245;

    // 0x142a8cf4a: adc r14, r12
    r14 = t246;

    // 0x142a8cf51: mov r8, r14
    r8 = v9587;

    // 0x142a8cf6a: sub rsi, rax
    rsi = v9340;

    // 0x142a8cf6d: sbb r9, r14
    r9 = v9348;

    // 0x142a8cf70: sub rsi, rdi
    rsi = t247;

    // 0x142a8cf73: sbb r9, rcx
    r9 = t248;

    // 0x142a8cf7e: add rax, qword ptr [rbp - 0x1a0]
    rax = v4582;

    // 0x142a8cf85: adc r8, qword ptr [rbp - 0x1a8]
    r8 = v4601;

    // 0x142a8cf8c: mov r10, qword ptr [rbp - 0x40]
    r10 = v9291;

    // 0x142a8cf97: add rax, rdi
    rax = t249;

    // 0x142a8cf9a: adc r8, rcx
    r8 = t250;

    // 0x142a8cf9d: add rax, rsi
    rax = v9691;

    // 0x142a8cfa0: adc r8, r9
    r8 = t251;

    // 0x142a8cfc2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6159;

    // 0x142a8cfca: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6228;

    // 0x142a8cfd1: sub rdx, rax
    rdx = v9761;

    // 0x142a8cfde: add r14, rdx
    r14 = t252;

    // 0x142a8cfe1: mov r8, qword ptr [rbp - 0x70]
    r8 = v4252;

    // 0x142a8cfe5: imul r14, r8
    r14 = t253;

    // 0x142a8d001: lea r15, [rdi + rdx]
    r15 = v9793;

    // 0x142a8d005: imul r15, r8
    r15 = t254;

    // 0x142a8d009: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3654;

    // 0x142a8d010: imul r8, rsi
    r8 = t255;

    // 0x142a8d01e: imul r9, r8
    r9 = t256;

    // 0x142a8d02c: imul r10, r8
    r10 = t257;

    // 0x142a8d045: mov r11, r10
    r11 = v9815;

    // 0x142a8d048: sub r11, rsi
    r11 = t258;

    // 0x142a8d04b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7232;

    // 0x142a8d04f: add rcx, r11
    rcx = v9838;

    // 0x142a8d052: add r8, r11
    r8 = t259;

    // 0x142a8d055: mov r12, qword ptr [rbp - 0x38]
    r12 = v6471;

    // 0x142a8d059: imul rcx, r12
    rcx = v9848;

    // 0x142a8d05d: sub r10, rcx
    r10 = t260;

    // 0x142a8d060: mov r11, r10
    r11 = v9870;

    // 0x142a8d063: mov r13, qword ptr [rbp - 0x30]
    r13 = v6599;

    // 0x142a8d06b: sub r8, rcx
    r8 = t261;

    // 0x142a8d06e: sub r8, r11
    r8 = v9886;

    // 0x142a8d07b: add rbx, r8
    rbx = t262;

    // 0x142a8d083: sub r10, r11
    r10 = v9870;

    // 0x142a8d086: sub r10, rbx
    r10 = v9916;

    // 0x142a8d08e: add r9, rsi
    r9 = t263;

    // 0x142a8d091: add r9, rcx
    r9 = t264;

    // 0x142a8d094: add r9, r11
    r9 = v9944;

    // 0x142a8d097: add r9, rbx
    r9 = v9952;

    // 0x142a8d09a: add r9, r10
    r9 = v9960;

    // 0x142a8d09d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x142a8d0ab: lea r8, [rax + r14]
    r8 = v9783;

    // 0x142a8d0af: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6670;

    // 0x142a8d0b6: sub r10, r8
    r10 = t265;

    // 0x142a8d0c3: add r9, r10
    r9 = t266;

    // 0x142a8d0ca: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6818;

    // 0x142a8d0d1: sub r10, r8
    r10 = t267;

    // 0x142a8d0d4: sub r10, r9
    r10 = v10017;

    // 0x142a8d0d7: mov rbx, r10
    rbx = v10025;

    // 0x142a8d0e4: add r10, rbx
    r10 = t268;

    // 0x142a8d0e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7319;

    // 0x142a8d0ee: sub rcx, r8
    rcx = t269;

    // 0x142a8d0f1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7022;

    // 0x142a8d0f9: sub rcx, r9
    rcx = v10047;

    // 0x142a8d0fc: sub rcx, r10
    rcx = v10061;

    // 0x142a8d109: add r8, rcx
    r8 = t270;

    // 0x142a8d10c: add rax, qword ptr [rbp - 0x148]
    rax = v3498;

    // 0x142a8d113: add rax, r14
    rax = t271;

    // 0x142a8d116: add rax, r9
    rax = v10095;

    // 0x142a8d119: add rax, r10
    rax = v10103;

    // 0x142a8d126: add rcx, rax
    rcx = t272;

    // 0x142a8d129: mov r14, qword ptr [rbp - 0x58]
    r14 = v7416;

    // 0x142a8d131: add rcx, r8
    rcx = v10121;

    // 0x142a8d14a: sub rdi, r15
    rdi = t273;

    // 0x142a8d157: add rcx, rdi
    rcx = t274;

    // 0x142a8d15a: imul rcx, r12
    rcx = v10170;

    // 0x142a8d15e: sub rdi, rcx
    rdi = t275;

    // 0x142a8d161: add rdx, rdi
    rdx = t276;

    // 0x142a8d168: sub rdi, rdx
    rdi = v10182;

    // 0x142a8d175: add r8, rdi
    r8 = t277;

    // 0x142a8d17d: sub rdi, r8
    rdi = v10202;

    // 0x142a8d18a: add r9, rdi
    r9 = t278;

    // 0x142a8d191: sub rdi, r9
    rdi = v10224;

    // 0x142a8d19e: add r10, rdi
    r10 = t279;

    // 0x142a8d1a5: add rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x142a8d1a9: add rax, r15
    rax = t280;

    // 0x142a8d1ac: add rax, rcx
    rax = t281;

    // 0x142a8d1af: add rax, rdx
    rax = v10284;

    // 0x142a8d1b2: add rax, r8
    rax = v10292;

    // 0x142a8d1b5: add rax, r9
    rax = v10300;

    // 0x142a8d1b8: add rax, r10
    rax = v10308;

    // 0x142a8d1c5: add rcx, rax
    rcx = t282;

    // 0x142a8d1c8: add rcx, qword ptr [rbp - 0x20]
    rcx = t283;

    // 0x142a8d1cc: mov r12, rsi
    r12 = v9976;

    // 0x142a8d1d6: pop rbp
    rbp = v2057;

    // 0x14048c7f5: mov rsp, r12
    rsp = v10342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8655;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7877;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8679;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8692;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8267;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8887;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9076;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9209;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9266;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9678;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t284;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9968;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10376;

    // 0x14014ff7b: mov rax, rcx
    rax = v10370;

    // 0x14014ff88: mov r10, rsi
    r10 = v10505;

    // 0x14014ff8b: imul r10, r8
    r10 = t285;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10513;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t286;

    // 0x14014ff96: mov rcx, r10
    rcx = v10513;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t287;

    // 0x14014ff9d: shr rbx, cl
    rbx = t288;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10427;

    // 0x14014ffa3: xor rbx, r10
    rbx = t289;

    // 0x14014ffa6: imul rbx, r8
    rbx = t290;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t291;

    // 0x14014ffad: shl rax, 0x30
    rax = t292;

    // 0x14014ffb1: or rax, r9
    rax = t293;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t294;

    // 0x14014ffc9: neg rcx
    rcx = t295;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t296;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t297;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t298;

    // 0x14014fff8: imul rdx, rbx
    rdx = t299;

    // 0x140150003: sub r9, rdx
    r9 = t300;

    // 0x140150006: mov rdx, rax
    rdx = v10569;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee77 = t308;
    *(uint8_t*)0x7fff001fee76 = t309;
    *(uint8_t*)0x7fff001fee75 = t310;
    *(uint8_t*)0x7fff001fee74 = t311;
    *(uint8_t*)0x7fff001fee73 = t312;
    *(uint8_t*)0x7fff001fee72 = t313;
    *(uint8_t*)0x7fff001fee71 = t314;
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
    *(uint8_t*)0x7fff001fee97 = t315;
    *(uint8_t*)0x7fff001fee96 = t316;
    *(uint8_t*)0x7fff001fee95 = t317;
    *(uint8_t*)0x7fff001fee94 = t318;
    *(uint8_t*)0x7fff001fee93 = t319;
    *(uint8_t*)0x7fff001fee92 = t320;
    *(uint8_t*)0x7fff001fee91 = t321;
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
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t329;
    *(uint8_t*)0x7fff001fee26 = t330;
    *(uint8_t*)0x7fff001fee25 = t331;
    *(uint8_t*)0x7fff001fee24 = t332;
    *(uint8_t*)0x7fff001fee23 = t333;
    *(uint8_t*)0x7fff001fee22 = t334;
    *(uint8_t*)0x7fff001fee21 = t335;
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
    *(uint8_t*)0x7fff001fef2f = t336;
    *(uint8_t*)0x7fff001fef2e = t337;
    *(uint8_t*)0x7fff001fef2d = t338;
    *(uint8_t*)0x7fff001fef2c = t339;
    *(uint8_t*)0x7fff001fef2b = t340;
    *(uint8_t*)0x7fff001fef2a = t341;
    *(uint8_t*)0x7fff001fef29 = t342;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t343;
    *(uint8_t*)0x7fff001fef3e = t344;
    *(uint8_t*)0x7fff001fef3d = t345;
    *(uint8_t*)0x7fff001fef3c = t346;
    *(uint8_t*)0x7fff001fef3b = t347;
    *(uint8_t*)0x7fff001fef3a = t348;
    *(uint8_t*)0x7fff001fef39 = t349;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t350;
    *(uint8_t*)0x7fff001fef46 = t351;
    *(uint8_t*)0x7fff001fef45 = t352;
    *(uint8_t*)0x7fff001fef44 = t353;
    *(uint8_t*)0x7fff001fef43 = t354;
    *(uint8_t*)0x7fff001fef42 = t355;
    *(uint8_t*)0x7fff001fef41 = t356;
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
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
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
    *(uint8_t*)0x7fff001fef97 = t364;
    *(uint8_t*)0x7fff001fef96 = t365;
    *(uint8_t*)0x7fff001fef95 = t366;
    *(uint8_t*)0x7fff001fef94 = t367;
    *(uint8_t*)0x7fff001fef93 = t368;
    *(uint8_t*)0x7fff001fef92 = t369;
    *(uint8_t*)0x7fff001fef91 = t370;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t371;
    *(uint8_t*)0x7fff001fef9e = t372;
    *(uint8_t*)0x7fff001fef9d = t373;
    *(uint8_t*)0x7fff001fef9c = t374;
    *(uint8_t*)0x7fff001fef9b = t375;
    *(uint8_t*)0x7fff001fef9a = t376;
    *(uint8_t*)0x7fff001fef99 = t377;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t378;
    *(uint8_t*)0x7fff001fefb6 = t379;
    *(uint8_t*)0x7fff001fefb5 = t380;
    *(uint8_t*)0x7fff001fefb4 = t381;
    *(uint8_t*)0x7fff001fefb3 = t382;
    *(uint8_t*)0x7fff001fefb2 = t383;
    *(uint8_t*)0x7fff001fefb1 = t384;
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

    // 0x14039d443: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140098f7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140098f8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a8b90e: push rbp
    *(uint8_t*)0x7fff001fee37 = t357;
    *(uint8_t*)0x7fff001fee36 = t358;
    *(uint8_t*)0x7fff001fee35 = t359;
    *(uint8_t*)0x7fff001fee34 = t360;
    *(uint8_t*)0x7fff001fee33 = t361;
    *(uint8_t*)0x7fff001fee32 = t362;
    *(uint8_t*)0x7fff001fee31 = t363;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a8b926: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x142a8b940: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t385;
    *(uint8_t*)0x7fff001fede6 = t386;
    *(uint8_t*)0x7fff001fede5 = t387;
    *(uint8_t*)0x7fff001fede4 = t388;
    *(uint8_t*)0x7fff001fede3 = t389;
    *(uint8_t*)0x7fff001fede2 = t390;
    *(uint8_t*)0x7fff001fede1 = t391;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x142a8b952: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2807;

    // 0x142a8b967: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x92;
    *(uint8_t*)0x7fff001fee0e = 0x2a;
    *(uint8_t*)0x7fff001fee0d = 0xc6;
    *(uint8_t*)0x7fff001fee0c = 0x3;
    *(uint8_t*)0x7fff001fee0b = 0x1b;
    *(uint8_t*)0x7fff001fee0a = 0xda;
    *(uint8_t*)0x7fff001fee09 = 0x2e;
    *(uint64_t*)0x7fff001fee08 = v2853;

    // 0x142a8b977: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1f28618f31b650d3;

    // 0x142a8b97d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2883;

    // 0x142a8b990: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1f28618f31b650d4;

    // 0x142a8b999: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x142a8b9d8: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v2964;

    // 0x142a8b9e7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t392;
    *(uint8_t*)0x7fff001fed4e = t393;
    *(uint8_t*)0x7fff001fed4d = t394;
    *(uint8_t*)0x7fff001fed4c = t395;
    *(uint8_t*)0x7fff001fed4b = t396;
    *(uint8_t*)0x7fff001fed4a = t397;
    *(uint8_t*)0x7fff001fed49 = t398;
    *(uint64_t*)0x7fff001fed48 = v2981;

    // 0x142a8ba00: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x92;
    *(uint8_t*)0x7fff001fec56 = 0xca;
    *(uint8_t*)0x7fff001fec55 = 0xce;
    *(uint8_t*)0x7fff001fec54 = 0x91;
    *(uint8_t*)0x7fff001fec53 = 0x80;
    *(uint8_t*)0x7fff001fec52 = 0x5f;
    *(uint8_t*)0x7fff001fec51 = 0x8;
    *(uint64_t*)0x7fff001fec50 = v3002;

    // 0x142a8ba0f: lea ecx, [rax + 0x34]
    *(bytes<0>*)<sym> = t399;

    // 0x142a8ba12: and ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t400;

    // 0x142a8ba21: cmp ecx, 0x34
    *(bytes<0>*)<sym> = t401;

    // 0x142a8ba28: add edx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x142a8ba3b: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t403;

    // 0x142a8ba45: and r9d, esi
    *(bytes<0>*)<sym> = t404;

    // 0x142a8ba48: add r9d, eax
    *(bytes<0>*)<sym> = t405;

    // 0x142a8bad9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3280;

    // 0x142a8bae3: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3298;

    // 0x142a8baf7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3190;

    // 0x142a8bb20: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3269;

    // 0x142a8bb34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcf846f85d6ef0633;

    // 0x142a8bb3b: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3419;

    // 0x142a8bb46: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3432;

    // 0x142a8bb72: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x142a8bb7d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x24;
    *(uint8_t*)0x7fff001fecee = 0xd0;
    *(uint8_t*)0x7fff001feced = 0xb2;
    *(uint8_t*)0x7fff001fecec = 0x9f;
    *(uint8_t*)0x7fff001feceb = 0x5e;
    *(uint8_t*)0x7fff001fecea = 0x42;
    *(uint8_t*)0x7fff001fece9 = 0x3b;
    *(uint64_t*)0x7fff001fece8 = v3498;

    // 0x142a8bb89: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t406;
    *(uint8_t*)0x7fff001fed76 = t407;
    *(uint8_t*)0x7fff001fed75 = t408;
    *(uint8_t*)0x7fff001fed74 = t409;
    *(uint8_t*)0x7fff001fed73 = t410;
    *(uint8_t*)0x7fff001fed72 = t411;
    *(uint8_t*)0x7fff001fed71 = t412;
    *(uint64_t*)0x7fff001fed70 = v3511;

    // 0x142a8bb95: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3524;

    // 0x142a8bba4: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t413;
    *(uint8_t*)0x7fff001fecb6 = t414;
    *(uint8_t*)0x7fff001fecb5 = t415;
    *(uint8_t*)0x7fff001fecb4 = t416;
    *(uint8_t*)0x7fff001fecb3 = t417;
    *(uint8_t*)0x7fff001fecb2 = t418;
    *(uint8_t*)0x7fff001fecb1 = t419;
    *(uint64_t*)0x7fff001fecb0 = v3537;

    // 0x142a8bbb3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3550;

    // 0x142a8bbc2: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t420;
    *(uint8_t*)0x7fff001fec9e = t421;
    *(uint8_t*)0x7fff001fec9d = t422;
    *(uint8_t*)0x7fff001fec9c = t423;
    *(uint8_t*)0x7fff001fec9b = t424;
    *(uint8_t*)0x7fff001fec9a = t425;
    *(uint8_t*)0x7fff001fec99 = t426;
    *(uint64_t*)0x7fff001fec98 = v3563;

    // 0x142a8bbd1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t427;
    *(uint8_t*)0x7fff001fecfe = t428;
    *(uint8_t*)0x7fff001fecfd = t429;
    *(uint8_t*)0x7fff001fecfc = t430;
    *(uint8_t*)0x7fff001fecfb = t431;
    *(uint8_t*)0x7fff001fecfa = t432;
    *(uint8_t*)0x7fff001fecf9 = t433;
    *(uint64_t*)0x7fff001fecf8 = v3576;

    // 0x142a8bbe0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v3589;

    // 0x142a8bbec: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t441;
    *(uint8_t*)0x7fff001fed16 = t442;
    *(uint8_t*)0x7fff001fed15 = t443;
    *(uint8_t*)0x7fff001fed14 = t444;
    *(uint8_t*)0x7fff001fed13 = t445;
    *(uint8_t*)0x7fff001fed12 = t446;
    *(uint8_t*)0x7fff001fed11 = t447;
    *(uint64_t*)0x7fff001fed10 = v3602;

    // 0x142a8bbfb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t448;
    *(uint8_t*)0x7fff001fed66 = t449;
    *(uint8_t*)0x7fff001fed65 = t450;
    *(uint8_t*)0x7fff001fed64 = t451;
    *(uint8_t*)0x7fff001fed63 = t452;
    *(uint8_t*)0x7fff001fed62 = t453;
    *(uint8_t*)0x7fff001fed61 = t454;
    *(uint64_t*)0x7fff001fed60 = v3615;

    // 0x142a8bc0a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3628;

    // 0x142a8bc19: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3641;

    // 0x142a8bc28: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t455;
    *(uint8_t*)0x7fff001fec4e = t456;
    *(uint8_t*)0x7fff001fec4d = t457;
    *(uint8_t*)0x7fff001fec4c = t458;
    *(uint8_t*)0x7fff001fec4b = t459;
    *(uint8_t*)0x7fff001fec4a = t460;
    *(uint8_t*)0x7fff001fec49 = t461;
    *(uint64_t*)0x7fff001fec48 = v3654;

    // 0x142a8bc50: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3698;

    // 0x142a8bc5e: mov qword ptr [rbp - 0x1c8], r13
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3718;

    // 0x142a8bc68: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3731;

    // 0x142a8bc7d: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t462;
    *(uint8_t*)0x7fff001fecbe = t463;
    *(uint8_t*)0x7fff001fecbd = t464;
    *(uint8_t*)0x7fff001fecbc = t465;
    *(uint8_t*)0x7fff001fecbb = t466;
    *(uint8_t*)0x7fff001fecba = t467;
    *(uint8_t*)0x7fff001fecb9 = t468;
    *(uint64_t*)0x7fff001fecb8 = v3751;

    // 0x142a8bc89: mov r8d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x142a8bc8c: and r8d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x142a8bc98: mov r10d, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x142a8bca1: shr ebx, 0x12
    *(bytes<0>*)<sym> = t471;

    // 0x142a8bca4: cmp r9d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142a8bcac: and r10d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x142a8bcaf: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8bcb6: sub ebx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x142a8bcb8: shl ebx, 0x12
    *(bytes<0>*)<sym> = t474;

    // 0x142a8bcbb: or ebx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x142a8bd29: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t476;
    *(uint8_t*)0x7fff001fed5e = t477;
    *(uint8_t*)0x7fff001fed5d = t478;
    *(uint8_t*)0x7fff001fed5c = t479;
    *(uint8_t*)0x7fff001fed5b = t480;
    *(uint8_t*)0x7fff001fed5a = t481;
    *(uint8_t*)0x7fff001fed59 = t482;
    *(uint64_t*)0x7fff001fed58 = v4000;

    // 0x142a8bd34: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t483;
    *(uint8_t*)0x7fff001fee2d = t483;

    // 0x142a8bd45: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t484;
    *(uint8_t*)0x7fff001fed86 = t485;
    *(uint8_t*)0x7fff001fed85 = t486;
    *(uint8_t*)0x7fff001fed84 = t487;
    *(uint8_t*)0x7fff001fed83 = t488;
    *(uint8_t*)0x7fff001fed82 = t489;
    *(uint8_t*)0x7fff001fed81 = t490;
    *(uint64_t*)0x7fff001fed80 = v3880;

    // 0x142a8bd71: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t491;
    *(uint8_t*)0x7fff001fed7e = t492;
    *(uint8_t*)0x7fff001fed7d = t493;
    *(uint8_t*)0x7fff001fed7c = t494;
    *(uint8_t*)0x7fff001fed7b = t495;
    *(uint8_t*)0x7fff001fed7a = t496;
    *(uint8_t*)0x7fff001fed79 = t497;
    *(uint64_t*)0x7fff001fed78 = v3996;

    // 0x142a8bd87: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t498;
    *(uint8_t*)0x7fff001fecc6 = t499;
    *(uint8_t*)0x7fff001fecc5 = t500;
    *(uint8_t*)0x7fff001fecc4 = t501;
    *(uint8_t*)0x7fff001fecc3 = t502;
    *(uint8_t*)0x7fff001fecc2 = t503;
    *(uint8_t*)0x7fff001fecc1 = t504;
    *(uint64_t*)0x7fff001fecc0 = v4115;

    // 0x142a8bd94: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4133;

    // 0x142a8bdc7: mov ecx, r10d
    *(bytes<0>*)<sym> = t505;

    // 0x142a8bddd: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t506;
    *(uint8_t*)0x7fff001fecce = t507;
    *(uint8_t*)0x7fff001feccd = t508;
    *(uint8_t*)0x7fff001feccc = t509;
    *(uint8_t*)0x7fff001feccb = t510;
    *(uint8_t*)0x7fff001fecca = t511;
    *(uint8_t*)0x7fff001fecc9 = t512;
    *(uint64_t*)0x7fff001fecc8 = v4218;

    // 0x142a8bdee: mov dword ptr [rbp - 0x118], r8d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t513;
    *(uint32_t*)0x7fff001fed18 = t514;

    // 0x142a8bdf5: movzx ecx, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x142a8bdf8: and ecx, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x142a8bdfb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t518;
    *(uint8_t*)0x7fff001fedc6 = t519;
    *(uint8_t*)0x7fff001fedc5 = t520;
    *(uint8_t*)0x7fff001fedc4 = t521;
    *(uint8_t*)0x7fff001fedc3 = t522;
    *(uint8_t*)0x7fff001fedc2 = t523;
    *(uint8_t*)0x7fff001fedc1 = t524;
    *(uint64_t*)0x7fff001fedc0 = v4252;

    // 0x142a8be26: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4309;

    // 0x142a8beb5: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4452;

    // 0x142a8bec6: mov qword ptr [rdi + rax], r8
    *(uint64_t*)0x7fff001fec20 = v4452;

    // 0x142a8bf0c: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x1d;
    *(uint8_t*)0x7fff001feca6 = 0x34;
    *(uint8_t*)0x7fff001feca5 = 0x91;
    *(uint8_t*)0x7fff001feca4 = 0x32;
    *(uint8_t*)0x7fff001feca3 = 0x7e;
    *(uint8_t*)0x7fff001feca2 = 0x73;
    *(uint8_t*)0x7fff001feca1 = 0x7d;
    *(uint64_t*)0x7fff001feca0 = v4555;

    // 0x142a8bf22: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x74;
    *(uint8_t*)0x7fff001fec96 = 0x2f;
    *(uint8_t*)0x7fff001fec95 = 0x75;
    *(uint8_t*)0x7fff001fec94 = 0x16;
    *(uint8_t*)0x7fff001fec93 = 0x3d;
    *(uint8_t*)0x7fff001fec92 = 0x77;
    *(uint8_t*)0x7fff001fec91 = 0xad;
    *(uint64_t*)0x7fff001fec90 = v4582;

    // 0x142a8bf2d: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v4601;

    // 0x142a8c004: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4411;

    // 0x142a8c01f: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint8_t*)0x7fff001fec28 = 0xff;
    *(uint128_t*)0x7fff001fec20 = 0xffffffffffffffff742f75163d77ad5c;

    // 0x142a8c084: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fec27 = 0xb3;
    *(uint8_t*)0x7fff001fec26 = 0xef;
    *(uint8_t*)0x7fff001fec25 = 0x75;
    *(uint8_t*)0x7fff001fec24 = 0x27;
    *(uint8_t*)0x7fff001fec23 = 0x2d;
    *(uint8_t*)0x7fff001fec22 = 0xb5;
    *(uint8_t*)0x7fff001fec21 = 0x93;
    *(uint64_t*)0x7fff001fec20 = v5018;

    // 0x142a8c0a1: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf4f833ce27a7a195;

    // 0x142a8c0a8: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5065;

    // 0x142a8c0bb: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf4f833ce27a7a196;

    // 0x142a8c0ee: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5099;

    // 0x142a8c107: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5167;

    // 0x142a8c17d: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5287;

    // 0x142a8c277: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5559;

    // 0x142a8c295: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x471d319df61d672f;

    // 0x142a8c29c: mov dword ptr [rbp - 0x114], r11d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x142a8c2b3: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5279;

    // 0x142a8c2dc: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xf5;
    *(uint8_t*)0x7fff001fedae = 0x2a;
    *(uint8_t*)0x7fff001fedad = 0x40;
    *(uint8_t*)0x7fff001fedac = 0xe9;
    *(uint8_t*)0x7fff001fedab = 0xbe;
    *(uint8_t*)0x7fff001fedaa = 0x29;
    *(uint8_t*)0x7fff001feda9 = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v5585;

    // 0x142a8c2f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7abf1dc7bed62802;

    // 0x142a8c2f9: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142a8c33a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1496abdede81f80c;

    // 0x142a8c345: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x142a8c350: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5817;

    // 0x142a8c386: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t525;
    *(uint8_t*)0x7fff001fedb6 = t526;
    *(uint8_t*)0x7fff001fedb5 = t527;
    *(uint8_t*)0x7fff001fedb4 = t528;
    *(uint8_t*)0x7fff001fedb3 = t529;
    *(uint8_t*)0x7fff001fedb2 = t530;
    *(uint8_t*)0x7fff001fedb1 = t531;
    *(uint64_t*)0x7fff001fedb0 = v5903;

    // 0x142a8c3fd: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t532;
    *(uint8_t*)0x7fff001fecd6 = t533;
    *(uint8_t*)0x7fff001fecd5 = t534;
    *(uint8_t*)0x7fff001fecd4 = t535;
    *(uint8_t*)0x7fff001fecd3 = t536;
    *(uint8_t*)0x7fff001fecd2 = t537;
    *(uint8_t*)0x7fff001fecd1 = t538;
    *(uint64_t*)0x7fff001fecd0 = v6012;

    // 0x142a8c411: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t539;
    *(uint8_t*)0x7fff001fecde = t540;
    *(uint8_t*)0x7fff001fecdd = t541;
    *(uint8_t*)0x7fff001fecdc = t542;
    *(uint8_t*)0x7fff001fecdb = t543;
    *(uint8_t*)0x7fff001fecda = t544;
    *(uint8_t*)0x7fff001fecd9 = t545;
    *(uint64_t*)0x7fff001fecd8 = v6041;

    // 0x142a8c449: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x4d;
    *(uint8_t*)0x7fff001fed6e = 0x57;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0xa8;
    *(uint8_t*)0x7fff001fed6b = 0xb6;
    *(uint8_t*)0x7fff001fed6a = 0x6a;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6111;

    // 0x142a8c470: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6159;

    // 0x142a8c4ab: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t546;
    *(uint8_t*)0x7fff001fed7e = t547;
    *(uint8_t*)0x7fff001fed7d = t548;
    *(uint8_t*)0x7fff001fed7c = t549;
    *(uint8_t*)0x7fff001fed7b = t550;
    *(uint8_t*)0x7fff001fed7a = t551;
    *(uint8_t*)0x7fff001fed79 = t552;
    *(uint64_t*)0x7fff001fed78 = v6228;

    // 0x142a8c581: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6471;

    // 0x142a8c5e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ddb9135bff771bb;

    // 0x142a8c5f7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6599;

    // 0x142a8c62a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x66;
    *(uint8_t*)0x7fff001fed86 = 0xf0;
    *(uint8_t*)0x7fff001fed85 = 0x85;
    *(uint8_t*)0x7fff001fed84 = 0x6f;
    *(uint8_t*)0x7fff001fed83 = 0x2c;
    *(uint8_t*)0x7fff001fed82 = 0x3f;
    *(uint8_t*)0x7fff001fed81 = 0x56;
    *(uint64_t*)0x7fff001fed80 = v6670;

    // 0x142a8c660: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t553;
    *(uint8_t*)0x7fff001fee16 = t554;
    *(uint8_t*)0x7fff001fee15 = t555;
    *(uint8_t*)0x7fff001fee14 = t556;
    *(uint8_t*)0x7fff001fee13 = t557;
    *(uint8_t*)0x7fff001fee12 = t558;
    *(uint8_t*)0x7fff001fee11 = t559;
    *(uint64_t*)0x7fff001fee10 = v6698;

    // 0x142a8c6ae: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x75;
    *(uint8_t*)0x7fff001fed8e = 0x8b;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0x52;
    *(uint8_t*)0x7fff001fed8b = 0x76;
    *(uint8_t*)0x7fff001fed8a = 0xda;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v6818;

    // 0x142a8c6c0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6847;

    // 0x142a8c74d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7022;

    // 0x142a8c758: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t560;
    *(uint8_t*)0x7fff001fece6 = t561;
    *(uint8_t*)0x7fff001fece5 = t562;
    *(uint8_t*)0x7fff001fece4 = t563;
    *(uint8_t*)0x7fff001fece3 = t564;
    *(uint8_t*)0x7fff001fece2 = t565;
    *(uint8_t*)0x7fff001fece1 = t566;
    *(uint64_t*)0x7fff001fece0 = v7044;

    // 0x142a8c76c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7fd725612aad0c6e;

    // 0x142a8c7b3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x29fc530782139890;

    // 0x142a8c7ba: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142a8c7f7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x11ddf569643273b6;

    // 0x142a8c809: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7232;

    // 0x142a8c811: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142a8c84f: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = t567;
    *(uint8_t*)0x7fff001ff00e = t568;
    *(uint8_t*)0x7fff001ff00d = t569;
    *(uint8_t*)0x7fff001ff00c = t570;
    *(uint8_t*)0x7fff001ff00b = t571;
    *(uint8_t*)0x7fff001ff00a = t572;
    *(uint8_t*)0x7fff001ff009 = t573;
    *(uint64_t*)0x7fff001ff008 = v7295;

    // 0x142a8c85d: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0x57;
    *(uint8_t*)0x7fff001fed95 = 0x14;
    *(uint8_t*)0x7fff001fed94 = 0xe2;
    *(uint8_t*)0x7fff001fed93 = 0x18;
    *(uint8_t*)0x7fff001fed92 = 0x2e;
    *(uint8_t*)0x7fff001fed91 = 0xfa;
    *(uint64_t*)0x7fff001fed90 = v7319;

    // 0x142a8c89f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t574;
    *(uint8_t*)0x7fff001fee16 = t575;
    *(uint8_t*)0x7fff001fee15 = t576;
    *(uint8_t*)0x7fff001fee14 = t577;
    *(uint8_t*)0x7fff001fee13 = t578;
    *(uint8_t*)0x7fff001fee12 = t579;
    *(uint8_t*)0x7fff001fee11 = t580;
    *(uint64_t*)0x7fff001fee10 = v7418;

    // 0x142a8c93d: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7416;

    // 0x142a8c948: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t581;
    *(uint8_t*)0x7fff001feda6 = t582;
    *(uint8_t*)0x7fff001feda5 = t583;
    *(uint8_t*)0x7fff001feda4 = t584;
    *(uint8_t*)0x7fff001feda3 = t585;
    *(uint8_t*)0x7fff001feda2 = t586;
    *(uint8_t*)0x7fff001feda1 = t587;
    *(uint64_t*)0x7fff001feda0 = v7663;

    // 0x142a8c9b1: mov esi, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t588;

    // 0x142a8c9b7: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t589;
    *(uint8_t*)0x7fff001fed66 = t590;
    *(uint8_t*)0x7fff001fed65 = t591;
    *(uint8_t*)0x7fff001fed64 = t592;
    *(uint8_t*)0x7fff001fed63 = t431;
    *(uint8_t*)0x7fff001fed62 = t432;
    *(uint8_t*)0x7fff001fed61 = t433;
    *(uint64_t*)0x7fff001fed60 = v7779;

    // 0x142a8ca20: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7924;

    // 0x142a8ca48: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v7972;

    // 0x142a8cab9: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7866;

    // 0x142a8cac4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t593;
    *(uint8_t*)0x7fff001fedb6 = t594;
    *(uint8_t*)0x7fff001fedb5 = t595;
    *(uint8_t*)0x7fff001fedb4 = t596;
    *(uint8_t*)0x7fff001fedb3 = t597;
    *(uint8_t*)0x7fff001fedb2 = t598;
    *(uint8_t*)0x7fff001fedb1 = t599;
    *(uint64_t*)0x7fff001fedb0 = v8127;

    // 0x142a8cad9: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8155;

    // 0x142a8cae6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8175;

    // 0x142a8caff: and edx, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x142a8cb01: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t601;
    *(uint8_t*)0x7fff001fed56 = t602;
    *(uint8_t*)0x7fff001fed55 = t603;
    *(uint8_t*)0x7fff001fed54 = t604;
    *(uint8_t*)0x7fff001fed53 = t605;
    *(uint8_t*)0x7fff001fed52 = t606;
    *(uint8_t*)0x7fff001fed51 = t607;
    *(uint64_t*)0x7fff001fed50 = v8219;

    // 0x142a8cb20: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t608;
    *(uint8_t*)0x7fff001fed4e = t609;
    *(uint8_t*)0x7fff001fed4d = t610;
    *(uint8_t*)0x7fff001fed4c = t611;
    *(uint8_t*)0x7fff001fed4b = t612;
    *(uint8_t*)0x7fff001fed4a = t613;
    *(uint8_t*)0x7fff001fed49 = t614;
    *(uint64_t*)0x7fff001fed48 = v8245;

    // 0x142a8cb90: or eax, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x142a8cb92: lea r10d, [r12 + rcx]
    *(bytes<0>*)<sym> = t615;

    // 0x142a8cba1: mov ebx, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x142a8cba3: and ebx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x142a8cba5: and esi, edx
    *(bytes<0>*)<sym> = t617;

    // 0x142a8cbb1: mov r14d, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x142a8cbb4: and r14d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x142a8cbbe: lea r11d, [rax + r8]
    *(bytes<0>*)<sym> = t618;

    // 0x142a8cbc2: or r8d, eax
    *(bytes<0>*)<sym> = t618;

    // 0x142a8cbc7: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8cbcf: cmp r10d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x142a8cbdb: and esi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x142a8cbe0: sub r11d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x142a8cbe3: and edx, r11d
    *(bytes<0>*)<sym> = t623;

    // 0x142a8cbf5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t624;
    *(uint8_t*)0x7fff001fedf6 = t625;
    *(uint8_t*)0x7fff001fedf5 = t626;
    *(uint8_t*)0x7fff001fedf4 = t627;
    *(uint8_t*)0x7fff001fedf3 = t628;
    *(uint8_t*)0x7fff001fedf2 = t629;
    *(uint8_t*)0x7fff001fedf1 = t630;
    *(uint64_t*)0x7fff001fedf0 = v8542;

    // 0x142a8cbfc: or r11d, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x142a8cc01: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8cc0c: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a8cc1d: cmp edx, esi
    *(bytes<0>*)<sym> = t632;

    // 0x142a8cc2a: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t633;
    *(uint8_t*)0x7fff001fee46 = t634;
    *(uint8_t*)0x7fff001fee45 = t635;
    *(uint8_t*)0x7fff001fee44 = t636;
    *(uint8_t*)0x7fff001fee43 = t637;
    *(uint8_t*)0x7fff001fee42 = t638;
    *(uint8_t*)0x7fff001fee41 = t639;
    *(uint64_t*)0x7fff001fee40 = v8642;

    // 0x142a8cc34: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t640;
    *(uint8_t*)0x7fff001fee4e = t641;
    *(uint8_t*)0x7fff001fee4d = t642;
    *(uint8_t*)0x7fff001fee4c = t643;
    *(uint8_t*)0x7fff001fee4b = t644;
    *(uint8_t*)0x7fff001fee4a = t645;
    *(uint8_t*)0x7fff001fee49 = t646;
    *(uint64_t*)0x7fff001fee48 = v8655;

    // 0x142a8cc38: mov qword ptr [rsi + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t647;
    *(uint8_t*)0x7fff001fee76 = t648;
    *(uint8_t*)0x7fff001fee75 = t649;
    *(uint8_t*)0x7fff001fee74 = t650;
    *(uint8_t*)0x7fff001fee73 = t651;
    *(uint8_t*)0x7fff001fee72 = t652;
    *(uint8_t*)0x7fff001fee71 = t653;
    *(uint64_t*)0x7fff001fee70 = v7877;

    // 0x142a8cc43: mov qword ptr [rsi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8679;

    // 0x142a8cc4b: mov qword ptr [rsi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t654;
    *(uint8_t*)0x7fff001fee96 = t655;
    *(uint8_t*)0x7fff001fee95 = t656;
    *(uint8_t*)0x7fff001fee94 = t657;
    *(uint8_t*)0x7fff001fee93 = t658;
    *(uint8_t*)0x7fff001fee92 = t659;
    *(uint8_t*)0x7fff001fee91 = t660;
    *(uint64_t*)0x7fff001fee90 = v8692;

    // 0x142a8cc4f: mov qword ptr [rsi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t661;
    *(uint8_t*)0x7fff001feece = t662;
    *(uint8_t*)0x7fff001feecd = t663;
    *(uint8_t*)0x7fff001feecc = t664;
    *(uint8_t*)0x7fff001feecb = t665;
    *(uint8_t*)0x7fff001feeca = t666;
    *(uint8_t*)0x7fff001feec9 = t667;
    *(uint64_t*)0x7fff001feec8 = v8267;

    // 0x142a8cc56: mov qword ptr [rsi + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t668;
    *(uint8_t*)0x7fff001feeee = t669;
    *(uint8_t*)0x7fff001feeed = t670;
    *(uint8_t*)0x7fff001feeec = t671;
    *(uint8_t*)0x7fff001feeeb = t672;
    *(uint8_t*)0x7fff001feeea = t673;
    *(uint8_t*)0x7fff001feee9 = t674;
    *(uint64_t*)0x7fff001feee8 = v8341;

    // 0x142a8cc60: add r8d, ebx
    *(bytes<0>*)<sym> = t675;

    // 0x142a8cc63: neg r8d
    *(bytes<0>*)<sym> = t676;

    // 0x142a8cc68: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t677;

    // 0x142a8cc72: and ecx, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x142a8cc74: or ecx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x142a8cc76: add ecx, r11d
    *(bytes<0>*)<sym> = t680;

    // 0x142a8cc79: add r12d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t631;

    // 0x142a8cc80: sub r12d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x142a8ccce: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t682;
    *(uint8_t*)0x7fff001fef2e = t683;
    *(uint8_t*)0x7fff001fef2d = t684;
    *(uint8_t*)0x7fff001fef2c = t685;
    *(uint8_t*)0x7fff001fef2b = t686;
    *(uint8_t*)0x7fff001fef2a = t687;
    *(uint8_t*)0x7fff001fef29 = t688;
    *(uint64_t*)0x7fff001fef28 = v8887;

    // 0x142a8cd70: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t689;
    *(uint8_t*)0x7fff001fef36 = t690;
    *(uint8_t*)0x7fff001fef35 = t691;
    *(uint8_t*)0x7fff001fef34 = t692;
    *(uint8_t*)0x7fff001fef33 = t693;
    *(uint8_t*)0x7fff001fef32 = t694;
    *(uint8_t*)0x7fff001fef31 = t695;
    *(uint64_t*)0x7fff001fef30 = v9076;

    // 0x142a8cded: mov qword ptr [r15 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t696;
    *(uint8_t*)0x7fff001fef3e = t697;
    *(uint8_t*)0x7fff001fef3d = t698;
    *(uint8_t*)0x7fff001fef3c = t699;
    *(uint8_t*)0x7fff001fef3b = t700;
    *(uint8_t*)0x7fff001fef3a = t701;
    *(uint8_t*)0x7fff001fef39 = t702;
    *(uint64_t*)0x7fff001fef38 = v9209;

    // 0x142a8ce47: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t703;
    *(uint8_t*)0x7fff001fedf6 = t704;
    *(uint8_t*)0x7fff001fedf5 = t705;
    *(uint8_t*)0x7fff001fedf4 = t706;
    *(uint8_t*)0x7fff001fedf3 = t707;
    *(uint8_t*)0x7fff001fedf2 = t708;
    *(uint8_t*)0x7fff001fedf1 = t709;
    *(uint64_t*)0x7fff001fedf0 = v9291;

    // 0x142a8ce86: mov eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t514;

    // 0x142a8ce8f: movzx eax, al
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x142a8ce99: and edx, eax
    *(bytes<0>*)<sym> = t712;

    // 0x142a8cf30: mov qword ptr [r15 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = t713;
    *(uint8_t*)0x7fff001fef6e = t714;
    *(uint8_t*)0x7fff001fef6d = t715;
    *(uint8_t*)0x7fff001fef6c = t716;
    *(uint8_t*)0x7fff001fef6b = t717;
    *(uint8_t*)0x7fff001fef6a = t718;
    *(uint8_t*)0x7fff001fef69 = t719;
    *(uint64_t*)0x7fff001fef68 = v9266;

    // 0x142a8cf90: mov qword ptr [r15 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t720;
    *(uint8_t*)0x7fff001fef96 = t721;
    *(uint8_t*)0x7fff001fef95 = t722;
    *(uint8_t*)0x7fff001fef94 = t723;
    *(uint8_t*)0x7fff001fef93 = t724;
    *(uint8_t*)0x7fff001fef92 = t725;
    *(uint8_t*)0x7fff001fef91 = t726;
    *(uint64_t*)0x7fff001fef90 = v9678;

    // 0x142a8cfa3: mov qword ptr [r15 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t727;
    *(uint8_t*)0x7fff001fefa6 = t728;
    *(uint8_t*)0x7fff001fefa5 = t729;
    *(uint8_t*)0x7fff001fefa4 = t730;
    *(uint8_t*)0x7fff001fefa3 = t731;
    *(uint8_t*)0x7fff001fefa2 = t732;
    *(uint8_t*)0x7fff001fefa1 = t733;
    *(uint64_t*)0x7fff001fefa0 = v9707;

    // 0x142a8cfaa: mov qword ptr [r15 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t734;
    *(uint8_t*)0x7fff001fefae = t735;
    *(uint8_t*)0x7fff001fefad = t736;
    *(uint8_t*)0x7fff001fefac = t737;
    *(uint8_t*)0x7fff001fefab = t738;
    *(uint8_t*)0x7fff001fefaa = t739;
    *(uint8_t*)0x7fff001fefa9 = t740;
    *(uint64_t*)0x7fff001fefa8 = v9715;

    // 0x142a8d0a4: mov qword ptr [rsi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t741;
    *(uint8_t*)0x7fff001fefb6 = t742;
    *(uint8_t*)0x7fff001fefb5 = t743;
    *(uint8_t*)0x7fff001fefb4 = t744;
    *(uint8_t*)0x7fff001fefb3 = t745;
    *(uint8_t*)0x7fff001fefb2 = t746;
    *(uint8_t*)0x7fff001fefb1 = t747;
    *(uint64_t*)0x7fff001fefb0 = v9968;

    // 0x142a8d134: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t748;
    *(uint8_t*)0x7fff001fefde = t749;
    *(uint8_t*)0x7fff001fefdd = t750;
    *(uint8_t*)0x7fff001fefdc = t751;
    *(uint8_t*)0x7fff001fefdb = t752;
    *(uint8_t*)0x7fff001fefda = t753;
    *(uint8_t*)0x7fff001fefd9 = t754;
    *(uint64_t*)0x7fff001fefd8 = v10135;

    // 0x14048c7f8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x14048c7fd;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t755;

    // 0x14048c805: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14048c809;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t756;
    *(uint8_t*)0x7fff001feff6 = t757;
    *(uint8_t*)0x7fff001feff5 = t758;
    *(uint8_t*)0x7fff001feff4 = t759;
    *(uint8_t*)0x7fff001feff3 = t760;
    *(uint8_t*)0x7fff001feff2 = t761;
    *(uint8_t*)0x7fff001feff1 = t762;
    *(uint64_t*)0x7fff001feff0 = v10382;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t763;
    *(uint8_t*)0x7fff001fefee = t764;
    *(uint8_t*)0x7fff001fefed = t765;
    *(uint8_t*)0x7fff001fefec = t766;
    *(uint8_t*)0x7fff001fefeb = t767;
    *(uint8_t*)0x7fff001fefea = t768;
    *(uint8_t*)0x7fff001fefe9 = t769;
    *(uint64_t*)0x7fff001fefe8 = v10390;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t770;
    *(uint8_t*)0x7fff001fefe6 = t771;
    *(uint8_t*)0x7fff001fefe5 = t772;
    *(uint8_t*)0x7fff001fefe4 = t773;
    *(uint8_t*)0x7fff001fefe3 = t774;
    *(uint8_t*)0x7fff001fefe2 = t775;
    *(uint8_t*)0x7fff001fefe1 = t776;
    *(uint64_t*)0x7fff001fefe0 = v10422;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t777;
    *(uint8_t*)0x7fff001fefde = t778;
    *(uint8_t*)0x7fff001fefdd = t779;
    *(uint8_t*)0x7fff001fefdc = t780;
    *(uint8_t*)0x7fff001fefdb = t781;
    *(uint8_t*)0x7fff001fefda = t782;
    *(uint8_t*)0x7fff001fefd9 = t783;
    *(uint64_t*)0x7fff001fefd8 = v10420;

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
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;
```
