# Devirtualized pseudocode — chain driver_1403f208c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f208c` |
| seed | `0xfd7347d7918ac9f5` |
| insns_emulated | `3918` |
| expected_insns | `3105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b26a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1153 |
| raw mem_writes | 7534 |
| stmts after lifting | 3767 |
| constant-only writes before fold | 2196 |
| constant-only writes after fold  | 2196 |
| byte-stores coalesced | 277 |
| stmts killed by DCE | 1611 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b26c
```

## CSE common sub-expressions

```
    t1 = (v2888 - v2866)
    t2 = (v2920 - v2870)
    t3 = (v2930 + v2922)
    t4 = (v2866 - v3180)
    t5 = (v2870 + v3182)
    t6 = (v3313 + v3305)
    t7 = (v3315 + v3323)
    t8 = (v3714 ^ v3712)
    t9 = (v3716 * v3712)
   t10 = (v3727 >> 0x3c)
   t11 = (v3736 >> 0x20)
   t12 = zext<?>(v3747)
   t13 = (v3740 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t14 = (v3759 ^ v3757)
   t15 = (v3761 * v3757)
   t16 = (v3772 >> 0x3c)
   t17 = (v3781 >> 0x20)
   t18 = zext<?>(v3792)
   t19 = (v3785 >> (zext<64>(extract<7:0>(v3774)) & 0x3f))
   t20 = (v3750 ^ v3723)
   t21 = (v3802 * v3712)
   t22 = (v3795 ^ v3768)
   t23 = (v3813 * v3757)
   t24 = (v3809 ^ v3820)
   t25 = concat(0x0, ((v3846 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3850)
   t27 = (v3710 ^ v3860)
   t28 = (v3875 * v3860)
   t29 = (v3886 >> 0x3c)
   t30 = (v3895 >> 0x20)
   t31 = zext<?>(v3910)
   t32 = (v3903 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t33 = (v3913 ^ v3882)
   t34 = (v3920 * v3860)
   t35 = (v3927 ^ v3820)
   t36 = concat(0x0, ((v3953 == 1) ? 0x1 : 0x0))
   t37 = (v3972 ^ v3970)
   t38 = (v3974 * v3970)
   t39 = (v3985 >> 0x3c)
   t40 = (v3994 >> 0x20)
   t41 = zext<?>(v4005)
   t42 = (v3998 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t43 = (v4008 ^ v3981)
   t44 = (v4015 * v3970)
   t45 = (v4022 ^ v3820)
   t46 = concat(0x0, ((v4048 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4059)
   t48 = zext<?>(v4064)
   t49 = zext<?>(v4072)
   t50 = zext<?>(v4080)
   t51 = (v4126 | v4158)
   t52 = (v4192 * v4190)
   t53 = extract<127:64>((zext<?>(v4192) * 0x3eaf692040f9011a))
   t54 = (v4203 * v4183)
   t55 = (v4201 | v4205)
   t56 = (v4218 * v4183)
   t57 = (v4226 * v4224)
   t58 = extract<127:64>((zext<?>(v4226) * 0xe151e7615eb1d834))
   t59 = (v4235 + v4220)
   t60 = (v4245 * v4183)
   t61 = (v4253 * v4251)
   t62 = extract<127:64>((zext<?>(v4253) * 0x177c5de405761d72))
   t63 = (v4256 | v4247)
   t64 = (v4255 + v4267)
   t65 = ((v4290 + v4260) + zext<?>(v4271))
   t66 = (v4311 + v4233)
   t67 = ((v4334 + v4237) + zext<?>(v4315))
   t68 = (v4355 + v4199)
   t69 = ((v4378 + v4209) + zext<?>(v4359))
   t70 = (v4410 - v4403)
   t71 = (v4420 + v4412)
   t72 = (v4403 + v3182)
   t73 = (v4691 + v4683)
   t74 = (v4693 + v4679)
   t75 = (v4720 - v4722)
   t76 = (v4713 + v4724)
   t77 = (v4740 + v4732)
   t78 = (v4770 + v4724)
   t79 = (v4810 + v4802)
   t80 = (v4846 + v4838)
   t81 = zext<?>(v5866)
   t82 = zext<?>(v5874)
   t83 = zext<?>(v5877)
   t84 = (v5887 ^ v5885)
   t85 = (v5889 * v5885)
   t86 = (v5900 >> 0x3c)
   t87 = (v5909 >> 0x20)
   t88 = zext<?>(v5922)
   t89 = (v5915 >> (zext<64>(extract<7:0>(v5902)) & 0x3f))
   t90 = zext<?>(v5932)
   t91 = (v5925 ^ v5896)
   t92 = (v5951 * v5885)
   t93 = (v5958 ^ v3820)
   t94 = (v6029 + v5962)
   t95 = (v6056 - v6021)
   t96 = (v6118 + v6064)
   t97 = (v6120 * v6146)
   t98 = (v6160 - v6148)
   t99 = (v6222 + v6168)
  t100 = (v6264 - v6148)
  t101 = (v6288 + v6280)
  t102 = (v6308 + v6148)
  t103 = (v6332 + v6324)
  t104 = (v6334 + v6344)
  t105 = zext<?>(v6371)
  t106 = zext<?>(v6390)
  t107 = zext<?>(v6410)
  t108 = (v6411 * v6402)
  t109 = -(v6459)
  t110 = (v6497 + v6459)
  t111 = (v6550 + v6557)
  t112 = (v6557 - v6567)
  t113 = (v6569 + v6541)
  t114 = -(v6567)
  t115 = (v6617 + v6609)
  t116 = (v6627 + v6601)
  t117 = (v6767 - v6559)
  t118 = (v6777 + v6769)
  t119 = (v6779 + v5209)
  t120 = (v6811 - v6801)
  t121 = (v6836 + v6828)
  t122 = (v6911 - v6852)
  t123 = (v6923 + v6852)
  t124 = (v7132 - v7080)
  t125 = (v7134 * v7142)
  t126 = (v7098 * v7142)
  t127 = (v7124 * v7142)
  t128 = (v7166 * v7142)
  t129 = (v7187 | v7178)
  t130 = (v7194 * v6440)
  t131 = (v7201 + v6813)
  t132 = -(v7281)
  t133 = (v7297 - v7281)
  t134 = (v7325 + v7307)
  t135 = (v7348 + v7080)
  t136 = (v7350 + v7144)
  t137 = (v7397 + v7148)
  t138 = (v7446 + v7152)
  t139 = (v7156 - v7174)
  t140 = (v7500 + v7492)
  t141 = (v7522 + v7514)
  t142 = (v7552 + v7174)
  t143 = (v7568 + v7532)
  t144 = (v7584 + v7576)
  t145 = (v7586 + v6348)
  t146 = zext<?>(v8410)
  t147 = zext<?>(v8487)
  t148 = zext<?>(v8564)
  t149 = zext<?>(v8717)
  t150 = zext<?>(v8946)
  t151 = zext<?>(v8985)
  t152 = zext<?>(v9062)
  t153 = zext<?>(v9177)
  t154 = zext<?>(v9216)
  t155 = zext<?>(v9255)
  t156 = (0x20 + v9424)
  t157 = ((v9537 == 1) ? v9539 : v9530)
  t158 = concat(extract<63:8>(v9456), ((v9537 == 1) ? 0x1 : 0x0))
  t159 = concat(0x140400b, ((v9537 == 1) ? 0x1 : 0x0))
  t160 = (v9411 ^ v9577)
  t161 = ((v9591 == 0) ? v9543 : v9577)
  t162 = ((v9591 == 0) ? v9597 : v9595)
  t163 = ((v9591 == 0) ? v9614 : v9612)
  t164 = ((v9591 == 0) ? v9614 : v9618)
  t165 = ((v9591 == 1) ? v9424 : v9469)
  t166 = ((v9591 == 1) ? v9579 : v9471)
  t167 = ((v9591 == 0) ? v9473 : v9630)
  t168 = ((v9650 == 0) ? v9622 : v9579)
  t169 = ((v9650 == 0) ? v9426 : v9634)
  t170 = ((v9650 == 0) ? v9439 : v9473)
  t171 = ((v9650 == 0) ? v9456 : v9638)
  t172 = ((v9672 == 0) ? v9411 : v9660)
  t173 = ((v9681 == 0) ? v9685 : v9683)
  t174 = (v9994 * v9992)
  t175 = (v10000 >> 0x20)
  t176 = (v10009 >> 0x3c)
  t177 = (v10002 >> (zext<64>(extract<7:0>(v10011)) & 0x3f))
  t178 = (v10018 ^ v9996)
  t179 = (v10027 * v9992)
  t180 = (v10034 ^ v9988)
  t181 = (v9990 << 0x30)
  t182 = (v10045 | v9884)
  t183 = (v10059 * v10038)
  t184 = -(v10061)
  t185 = (v10077 * v10038)
  t186 = (v10083 ^ v9988)
  t187 = (v10085 ^ v10079)
  t188 = (v10099 * v10038)
  t189 = (v10105 - v10101)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v2890)
  t275 = extract<55:48>(v2890)
  t276 = extract<47:40>(v2890)
  t277 = extract<39:32>(v2890)
  t278 = extract<31:24>(v2890)
  t279 = extract<23:16>(v2890)
  t280 = extract<15:8>(v2890)
  t281 = extract<63:56>(v2866)
  t282 = extract<55:48>(v2866)
  t283 = extract<47:40>(v2866)
  t284 = extract<39:32>(v2866)
  t285 = extract<31:24>(v2866)
  t286 = extract<23:16>(v2866)
  t287 = extract<15:8>(v2866)
  t288 = extract<63:56>(v3182)
  t289 = extract<55:48>(v3182)
  t290 = extract<47:40>(v3182)
  t291 = extract<39:32>(v3182)
  t292 = extract<31:24>(v3182)
  t293 = extract<23:16>(v3182)
  t294 = extract<15:8>(v3182)
  t295 = extract<31:0>(v3729)
  t296 = extract<31:0>(v3774)
  t297 = (v3824 - v3831)
  t298 = extract<31:0>(v3848)
  t299 = ((v3846 == 1) ? 0x1 : 0x0)
  t300 = extract<63:56>(v3710)
  t301 = extract<55:48>(v3710)
  t302 = extract<47:40>(v3710)
  t303 = extract<39:32>(v3710)
  t304 = extract<31:24>(v3710)
  t305 = extract<23:16>(v3710)
  t306 = extract<15:8>(v3710)
  t307 = extract<31:0>(v3888)
  t308 = (v3931 - v3938)
  t309 = extract<31:0>(v3987)
  t310 = (v4026 - v4033)
  t311 = ((v4048 == 1) ? 0x1 : 0x0)
  t312 = extract<31:0>(v4050)
  t313 = extract<31:0>(v3957)
  t314 = (v4059 & 0x1)
  t315 = (extract<31:0>(v4050) & v3850)
  t316 = (v4072 & v4064)
  t317 = extract<63:56>(v4269)
  t318 = extract<55:48>(v4269)
  t319 = extract<47:40>(v4269)
  t320 = extract<39:32>(v4269)
  t321 = extract<31:24>(v4269)
  t322 = extract<23:16>(v4269)
  t323 = extract<15:8>(v4269)
  t324 = extract<63:56>(v4292)
  t325 = extract<55:48>(v4292)
  t326 = extract<47:40>(v4292)
  t327 = extract<39:32>(v4292)
  t328 = extract<31:24>(v4292)
  t329 = extract<23:16>(v4292)
  t330 = extract<15:8>(v4292)
  t331 = extract<63:56>(v4313)
  t332 = extract<55:48>(v4313)
  t333 = extract<47:40>(v4313)
  t334 = extract<39:32>(v4313)
  t335 = extract<31:24>(v4313)
  t336 = extract<23:16>(v4313)
  t337 = extract<15:8>(v4313)
  t338 = extract<63:56>(v4336)
  t339 = extract<55:48>(v4336)
  t340 = extract<47:40>(v4336)
  t341 = extract<39:32>(v4336)
  t342 = extract<31:24>(v4336)
  t343 = extract<23:16>(v4336)
  t344 = extract<15:8>(v4336)
  t345 = extract<63:56>(v4357)
  t346 = extract<55:48>(v4357)
  t347 = extract<47:40>(v4357)
  t348 = extract<39:32>(v4357)
  t349 = extract<31:24>(v4357)
  t350 = extract<23:16>(v4357)
  t351 = extract<15:8>(v4357)
  t352 = extract<63:56>(v4380)
  t353 = extract<55:48>(v4380)
  t354 = extract<47:40>(v4380)
  t355 = extract<39:32>(v4380)
  t356 = extract<31:24>(v4380)
  t357 = extract<23:16>(v4380)
  t358 = extract<15:8>(v4380)
  t359 = extract<63:56>(v4514)
  t360 = extract<55:48>(v4514)
  t361 = extract<47:40>(v4514)
  t362 = extract<39:32>(v4514)
  t363 = extract<31:24>(v4514)
  t364 = extract<23:16>(v4514)
  t365 = extract<15:8>(v4514)
  t366 = extract<63:56>(v4527)
  t367 = extract<55:48>(v4527)
  t368 = extract<47:40>(v4527)
  t369 = extract<39:32>(v4527)
  t370 = extract<31:24>(v4527)
  t371 = extract<23:16>(v4527)
  t372 = extract<15:8>(v4527)
  t373 = extract<63:56>(v4553)
  t374 = extract<55:48>(v4553)
  t375 = extract<47:40>(v4553)
  t376 = extract<39:32>(v4553)
  t377 = extract<31:24>(v4553)
  t378 = extract<23:16>(v4553)
  t379 = extract<15:8>(v4553)
  t380 = extract<63:56>(v4607)
  t381 = extract<55:48>(v4607)
  t382 = extract<47:40>(v4607)
  t383 = extract<39:32>(v4607)
  t384 = extract<31:24>(v4607)
  t385 = extract<23:16>(v4607)
  t386 = extract<15:8>(v4607)
  t387 = (extract<31:0>(v5864) & extract<31:0>(v4050))
  t388 = (v5874 & 0x1)
  t389 = extract<31:0>(v5902)
  t390 = (v5866 & v5877)
  t391 = extract<63:56>(v5933)
  t392 = extract<55:48>(v5933)
  t393 = extract<47:40>(v5933)
  t394 = extract<39:32>(v5933)
  t395 = extract<31:24>(v5932)
  t396 = extract<23:16>(v5932)
  t397 = extract<15:8>(v5932)
  t398 = extract<63:56>(v6037)
  t399 = extract<55:48>(v6037)
  t400 = extract<47:40>(v6037)
  t401 = extract<39:32>(v6037)
  t402 = extract<31:24>(v6037)
  t403 = extract<23:16>(v6037)
  t404 = extract<15:8>(v6037)
  t405 = extract<63:56>(v6348)
  t406 = extract<55:48>(v6348)
  t407 = extract<47:40>(v6348)
  t408 = extract<39:32>(v6348)
  t409 = extract<31:24>(v6348)
  t410 = extract<23:16>(v6348)
  t411 = extract<15:8>(v6348)
  t412 = (v5932 | 0xcc)
  t413 = (0x1 & v6371)
  t414 = (v6390 | 0x1)
  t415 = extract<63:56>(v6356)
  t416 = extract<55:48>(v6356)
  t417 = extract<47:40>(v6356)
  t418 = extract<39:32>(v6356)
  t419 = extract<31:24>(v6356)
  t420 = extract<23:16>(v6356)
  t421 = extract<15:8>(v6356)
  t422 = extract<63:56>(v6505)
  t423 = extract<55:48>(v6505)
  t424 = extract<47:40>(v6505)
  t425 = extract<39:32>(v6505)
  t426 = extract<31:24>(v6505)
  t427 = extract<23:16>(v6505)
  t428 = extract<15:8>(v6505)
  t429 = extract<63:56>(v6631)
  t430 = extract<55:48>(v6631)
  t431 = extract<47:40>(v6631)
  t432 = extract<39:32>(v6631)
  t433 = extract<31:24>(v6631)
  t434 = extract<23:16>(v6631)
  t435 = extract<15:8>(v6631)
  t436 = extract<63:56>(v6424)
  t437 = extract<55:48>(v6424)
  t438 = extract<47:40>(v6424)
  t439 = extract<39:32>(v6424)
  t440 = extract<31:24>(v6424)
  t441 = extract<23:16>(v6424)
  t442 = extract<15:8>(v6424)
  t443 = extract<63:56>(v7205)
  t444 = extract<55:48>(v7205)
  t445 = extract<47:40>(v7205)
  t446 = extract<39:32>(v7205)
  t447 = extract<31:24>(v7205)
  t448 = extract<23:16>(v7205)
  t449 = extract<15:8>(v7205)
  t450 = extract<63:56>(v7329)
  t451 = extract<55:48>(v7329)
  t452 = extract<47:40>(v7329)
  t453 = extract<39:32>(v7329)
  t454 = extract<31:24>(v7329)
  t455 = extract<23:16>(v7329)
  t456 = extract<15:8>(v7329)
  t457 = extract<63:56>(v7358)
  t458 = extract<55:48>(v7358)
  t459 = extract<47:40>(v7358)
  t460 = extract<39:32>(v7358)
  t461 = extract<31:24>(v7358)
  t462 = extract<23:16>(v7358)
  t463 = extract<15:8>(v7358)
  t464 = extract<63:56>(v7405)
  t465 = extract<55:48>(v7405)
  t466 = extract<47:40>(v7405)
  t467 = extract<39:32>(v7405)
  t468 = extract<31:24>(v7405)
  t469 = extract<23:16>(v7405)
  t470 = extract<15:8>(v7405)
  t471 = extract<63:56>(v7454)
  t472 = extract<55:48>(v7454)
  t473 = extract<47:40>(v7454)
  t474 = extract<39:32>(v7454)
  t475 = extract<31:24>(v7454)
  t476 = extract<23:16>(v7454)
  t477 = extract<15:8>(v7454)
  t478 = extract<63:56>(v7473)
  t479 = extract<55:48>(v7473)
  t480 = extract<47:40>(v7473)
  t481 = extract<39:32>(v7473)
  t482 = extract<31:24>(v7473)
  t483 = extract<23:16>(v7473)
  t484 = extract<15:8>(v7473)
  t485 = extract<63:56>(v7630)
  t486 = extract<55:48>(v7630)
  t487 = extract<47:40>(v7630)
  t488 = extract<39:32>(v7630)
  t489 = extract<31:24>(v7630)
  t490 = extract<23:16>(v7630)
  t491 = extract<15:8>(v7630)
  t492 = extract<63:56>(v7636)
  t493 = extract<55:48>(v7636)
  t494 = extract<47:40>(v7636)
  t495 = extract<39:32>(v7636)
  t496 = extract<31:24>(v7636)
  t497 = extract<23:16>(v7636)
  t498 = extract<15:8>(v7636)
  t499 = extract<63:56>(v7642)
  t500 = extract<55:48>(v7642)
  t501 = extract<47:40>(v7642)
  t502 = extract<39:32>(v7642)
  t503 = extract<31:24>(v7642)
  t504 = extract<23:16>(v7642)
  t505 = extract<15:8>(v7642)
  t506 = extract<63:56>(v7650)
  t507 = extract<55:48>(v7650)
  t508 = extract<47:40>(v7650)
  t509 = extract<39:32>(v7650)
  t510 = extract<31:24>(v7650)
  t511 = extract<23:16>(v7650)
  t512 = extract<15:8>(v7650)
  t513 = extract<63:56>(v7662)
  t514 = extract<55:48>(v7662)
  t515 = extract<47:40>(v7662)
  t516 = extract<39:32>(v7662)
  t517 = extract<31:24>(v7662)
  t518 = extract<23:16>(v7662)
  t519 = extract<15:8>(v7662)
  t520 = extract<63:56>(v7930)
  t521 = extract<55:48>(v7930)
  t522 = extract<47:40>(v7930)
  t523 = extract<39:32>(v7930)
  t524 = extract<31:24>(v7930)
  t525 = extract<23:16>(v7930)
  t526 = extract<15:8>(v7930)
  t527 = extract<63:56>(v7977)
  t528 = extract<55:48>(v7977)
  t529 = extract<47:40>(v7977)
  t530 = extract<39:32>(v7977)
  t531 = extract<31:24>(v7977)
  t532 = extract<23:16>(v7977)
  t533 = extract<15:8>(v7977)
  t534 = extract<63:56>(v7680)
  t535 = extract<55:48>(v7680)
  t536 = extract<47:40>(v7680)
  t537 = extract<39:32>(v7680)
  t538 = extract<31:24>(v7680)
  t539 = extract<23:16>(v7680)
  t540 = extract<15:8>(v7680)
  t541 = extract<63:56>(v7660)
  t542 = extract<55:48>(v7660)
  t543 = extract<47:40>(v7660)
  t544 = extract<39:32>(v7660)
  t545 = extract<31:24>(v7660)
  t546 = extract<23:16>(v7660)
  t547 = extract<15:8>(v7660)
  t548 = extract<63:56>(v8055)
  t549 = extract<55:48>(v8055)
  t550 = extract<47:40>(v8055)
  t551 = extract<39:32>(v8055)
  t552 = extract<31:24>(v8055)
  t553 = extract<23:16>(v8055)
  t554 = extract<15:8>(v8055)
  t555 = extract<63:56>(v7664)
  t556 = extract<55:48>(v7664)
  t557 = extract<47:40>(v7664)
  t558 = extract<39:32>(v7664)
  t559 = extract<31:24>(v7664)
  t560 = extract<23:16>(v7664)
  t561 = extract<15:8>(v7664)
  t562 = extract<63:56>(v7666)
  t563 = extract<55:48>(v7666)
  t564 = extract<47:40>(v7666)
  t565 = extract<39:32>(v7666)
  t566 = extract<31:24>(v7666)
  t567 = extract<23:16>(v7666)
  t568 = extract<15:8>(v7666)
  t569 = extract<63:56>(v7672)
  t570 = extract<55:48>(v7672)
  t571 = extract<47:40>(v7672)
  t572 = extract<39:32>(v7672)
  t573 = extract<31:24>(v7672)
  t574 = extract<23:16>(v7672)
  t575 = extract<15:8>(v7672)
  t576 = extract<63:56>(v8052)
  t577 = extract<55:48>(v8052)
  t578 = extract<47:40>(v8052)
  t579 = extract<39:32>(v8052)
  t580 = extract<31:24>(v8052)
  t581 = extract<23:16>(v8052)
  t582 = extract<15:8>(v8052)
  t583 = extract<63:56>(v7682)
  t584 = extract<55:48>(v7682)
  t585 = extract<47:40>(v7682)
  t586 = extract<39:32>(v7682)
  t587 = extract<31:24>(v7682)
  t588 = extract<23:16>(v7682)
  t589 = extract<15:8>(v7682)
  t590 = extract<63:56>(v7686)
  t591 = extract<55:48>(v7686)
  t592 = extract<47:40>(v7686)
  t593 = extract<39:32>(v7686)
  t594 = extract<31:24>(v7686)
  t595 = extract<23:16>(v7686)
  t596 = extract<15:8>(v7686)
  t597 = concat(v7743, v7744, v7745, v7746, v7747, v7748, v7749, v7750, v7724, v7725, v7726, v7727, v7728, v7729, v7730, v7731)
  t598 = concat(v7773, v7774, v7775, v7776, v7777, v7778, v7779, v7780, v7754, v7755, v7756, v7757, v7758, v7759, v7760, v7761)
  t599 = concat(v7814, v7815, v7816, v7817, v7818, v7819, v7820, v7821, v7803, v7804, v7805, v7806, v7807, v7808, v7809, v7810)
  t600 = concat(v7920, v7921, v7922, v7923, v7924, v7925, v7926, v7927, v7882, v7883, v7884, v7885, v7886, v7887, v7888, v7889)
  t601 = concat(v8110, v8111, v8112, v8113, v8114, v8115, v8116, v8117, v8099, v8100, v8101, v8102, v8103, v8104, v8105, v8106)
  t602 = concat(v8132, v8133, v8134, v8135, v8136, v8137, v8138, v8139, v8121, v8122, v8123, v8124, v8125, v8126, v8127, v8128)
  t603 = concat(v8173, v8174, v8175, v8176, v8177, v8178, v8179, v8180, v8154, v8155, v8156, v8157, v8158, v8159, v8160, v8161)
  t604 = concat(v8233, v8234, v8235, v8236, v8237, v8238, v8239, v8240, v8214, v8215, v8216, v8217, v8218, v8219, v8220, v8221)
  t605 = concat(v8263, v8264, v8265, v8266, v8267, v8268, v8269, v8270, v8244, v8245, v8246, v8247, v8248, v8249, v8250, v8251)
  t606 = concat(v8274, v8275, v8276, v8277, v8278, v8279, v8280, v8281, v8255, v8256, v8257, v8258, v8259, v8260, v8261, v8262)
  t607 = extract<63:56>(v9411)
  t608 = extract<55:48>(v9411)
  t609 = extract<47:40>(v9411)
  t610 = extract<39:32>(v9411)
  t611 = extract<31:24>(v9411)
  t612 = extract<23:16>(v9411)
  t613 = extract<15:8>(v9411)
  t614 = extract<63:56>(v9426)
  t615 = extract<55:48>(v9426)
  t616 = extract<47:40>(v9426)
  t617 = extract<39:32>(v9426)
  t618 = extract<31:24>(v9426)
  t619 = extract<23:16>(v9426)
  t620 = extract<15:8>(v9426)
  t621 = extract<63:56>(v9439)
  t622 = extract<55:48>(v9439)
  t623 = extract<47:40>(v9439)
  t624 = extract<39:32>(v9439)
  t625 = extract<31:24>(v9439)
  t626 = extract<23:16>(v9439)
  t627 = extract<15:8>(v9439)
  t628 = extract<63:56>(v9456)
  t629 = extract<55:48>(v9456)
  t630 = extract<47:40>(v9456)
  t631 = extract<39:32>(v9456)
  t632 = extract<31:24>(v9456)
  t633 = extract<23:16>(v9456)
  t634 = extract<15:8>(v9456)
  t635 = extract<63:56>(v9471)
  t636 = extract<55:48>(v9471)
  t637 = extract<47:40>(v9471)
  t638 = extract<39:32>(v9471)
  t639 = extract<31:24>(v9471)
  t640 = extract<23:16>(v9471)
  t641 = extract<15:8>(v9471)
  t642 = extract<63:56>(v9469)
  t643 = extract<55:48>(v9469)
  t644 = extract<47:40>(v9469)
  t645 = extract<39:32>(v9469)
  t646 = extract<31:24>(v9469)
  t647 = extract<23:16>(v9469)
  t648 = extract<15:8>(v9469)
  t649 = ((v9537 == 1) ? 0x1 : 0x0)
  t650 = extract<63:56>(v9599)
  t651 = extract<55:48>(v9599)
  t652 = extract<47:40>(v9599)
  t653 = extract<39:32>(v9599)
  t654 = extract<31:24>(v9599)
  t655 = extract<23:16>(v9599)
  t656 = extract<15:8>(v9599)
  t657 = extract<63:56>(v9674)
  t658 = extract<55:48>(v9674)
  t659 = extract<47:40>(v9674)
  t660 = extract<39:32>(v9674)
  t661 = extract<31:24>(v9674)
  t662 = extract<23:16>(v9674)
  t663 = extract<15:8>(v9674)
  t664 = extract<63:56>(v9652)
  t665 = extract<55:48>(v9652)
  t666 = extract<47:40>(v9652)
  t667 = extract<39:32>(v9652)
  t668 = extract<31:24>(v9652)
  t669 = extract<23:16>(v9652)
  t670 = extract<15:8>(v9652)
  t671 = extract<63:56>(v9654)
  t672 = extract<55:48>(v9654)
  t673 = extract<47:40>(v9654)
  t674 = extract<39:32>(v9654)
  t675 = extract<31:24>(v9654)
  t676 = extract<23:16>(v9654)
  t677 = extract<15:8>(v9654)
  t678 = extract<63:56>(v9656)
  t679 = extract<55:48>(v9656)
  t680 = extract<47:40>(v9656)
  t681 = extract<39:32>(v9656)
  t682 = extract<31:24>(v9656)
  t683 = extract<23:16>(v9656)
  t684 = extract<15:8>(v9656)
  t685 = extract<63:56>(v9658)
  t686 = extract<55:48>(v9658)
  t687 = extract<47:40>(v9658)
  t688 = extract<39:32>(v9658)
  t689 = extract<31:24>(v9658)
  t690 = extract<23:16>(v9658)
  t691 = extract<15:8>(v9658)
  t692 = extract<63:56>(v9593)
  t693 = extract<55:48>(v9593)
  t694 = extract<47:40>(v9593)
  t695 = extract<39:32>(v9593)
  t696 = extract<31:24>(v9593)
  t697 = extract<23:16>(v9593)
  t698 = extract<15:8>(v9593)
  t699 = extract<63:56>(v9624)
  t700 = extract<55:48>(v9624)
  t701 = extract<47:40>(v9624)
  t702 = extract<39:32>(v9624)
  t703 = extract<31:24>(v9624)
  t704 = extract<23:16>(v9624)
  t705 = extract<15:8>(v9624)
  t706 = extract<63:56>(v9628)
  t707 = extract<55:48>(v9628)
  t708 = extract<47:40>(v9628)
  t709 = extract<39:32>(v9628)
  t710 = extract<31:24>(v9628)
  t711 = extract<23:16>(v9628)
  t712 = extract<15:8>(v9628)
  t713 = extract<63:56>(v9632)
  t714 = extract<55:48>(v9632)
  t715 = extract<47:40>(v9632)
  t716 = extract<39:32>(v9632)
  t717 = extract<31:24>(v9632)
  t718 = extract<23:16>(v9632)
  t719 = extract<15:8>(v9632)
  t720 = extract<63:56>(v9866)
  t721 = extract<55:48>(v9866)
  t722 = extract<47:40>(v9866)
  t723 = extract<39:32>(v9866)
  t724 = extract<31:24>(v9866)
  t725 = extract<23:16>(v9866)
  t726 = extract<15:8>(v9866)
  t727 = extract<63:56>(v9874)
  t728 = extract<55:48>(v9874)
  t729 = extract<47:40>(v9874)
  t730 = extract<39:32>(v9874)
  t731 = extract<31:24>(v9874)
  t732 = extract<23:16>(v9874)
  t733 = extract<15:8>(v9874)
  t734 = extract<63:56>(v9906)
  t735 = extract<55:48>(v9906)
  t736 = extract<47:40>(v9906)
  t737 = extract<39:32>(v9906)
  t738 = extract<31:24>(v9906)
  t739 = extract<23:16>(v9906)
  t740 = extract<15:8>(v9906)
  t741 = extract<63:56>(v9904)
  t742 = extract<55:48>(v9904)
  t743 = extract<47:40>(v9904)
  t744 = extract<39:32>(v9904)
  t745 = extract<31:24>(v9904)
  t746 = extract<23:16>(v9904)
  t747 = extract<15:8>(v9904)
  t748 = extract<7:0>(v10052)
  t749 = (0x2 * extract<7:0>(v10052))
  t750 = (0x3 * extract<7:0>(v10052))
  t751 = (0x4 * extract<7:0>(v10052))
  t752 = (0x5 * extract<7:0>(v10052))
  t753 = (0x6 * extract<7:0>(v10052))
  t754 = (0x7 * extract<7:0>(v10052))
  t755 = (0x8 * extract<7:0>(v10052))
  t756 = (0x9 * extract<7:0>(v10052))
  t757 = (0xa * extract<7:0>(v10052))
  t758 = (0xb * extract<7:0>(v10052))
  t759 = (0xc * extract<7:0>(v10052))
  t760 = (0xd * extract<7:0>(v10052))
  t761 = (0xe * extract<7:0>(v10052))
  t762 = (0xf * extract<7:0>(v10052))
  t763 = (0x10 * extract<7:0>(v10052))
  t764 = (0x11 * extract<7:0>(v10052))
  t765 = (0x12 * extract<7:0>(v10052))
  t766 = (0x13 * extract<7:0>(v10052))
  t767 = (0x14 * extract<7:0>(v10052))
  t768 = (0x15 * extract<7:0>(v10052))
  t769 = (0x16 * extract<7:0>(v10052))
  t770 = (0x17 * extract<7:0>(v10052))
  t771 = (0x18 * extract<7:0>(v10052))
  t772 = (0x19 * extract<7:0>(v10052))
  t773 = (0x1a * extract<7:0>(v10052))
  t774 = (0x1b * extract<7:0>(v10052))
  t775 = (0x1c * extract<7:0>(v10052))
  t776 = (0x1d * extract<7:0>(v10052))
  t777 = (0x1e * extract<7:0>(v10052))
  t778 = (0x1f * extract<7:0>(v10052))
  t779 = (0x20 * extract<7:0>(v10052))
  t780 = (0x21 * extract<7:0>(v10052))
  t781 = (0x22 * extract<7:0>(v10052))
  t782 = (0x23 * extract<7:0>(v10052))
  t783 = (0x24 * extract<7:0>(v10052))
  t784 = (0x25 * extract<7:0>(v10052))
  t785 = (0x26 * extract<7:0>(v10052))
  t786 = (0x27 * extract<7:0>(v10052))
  t787 = (0x28 * extract<7:0>(v10052))
  t788 = (0x29 * extract<7:0>(v10052))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141724a1f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429f0be0: mov rbp, rsp
    rbp = v2796;

    // 0x1429f0bea: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1429f0bf2: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2757;

    // 0x1429f0c21: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1429f0c41: sub rsi, r13
    rsi = t1;

    // 0x1429f0c4c: mov rax, rsi
    rax = v2890;

    // 0x1429f0c4f: sub rax, rdx
    rax = t2;

    // 0x1429f0c5c: add rsi, rax
    rsi = t3;

    // 0x1429f0c69: mov r8, rcx
    r8 = v2818;

    // 0x1429f0c6c: mov rbx, rcx
    rbx = v2818;

    // 0x1429f0c6f: xor r8, rdi
    r8 = v2940;

    // 0x1429f0c76: mov rax, r8
    rax = v2953;

    // 0x1429f0c88: mov r9, r8
    r9 = v2953;

    // 0x1429f0c99: mov r15, r9
    r15 = v3003;

    // 0x1429f0ca6: mov r10, rbx
    r10 = v2944;

    // 0x1429f0ca9: xor r10, r9
    r10 = v3012;

    // 0x1429f0cb0: mov rax, r10
    rax = v3023;

    // 0x1429f0cb7: mov r8, r10
    r8 = v3023;

    // 0x1429f0cdd: mov r9, rbx
    r9 = v2944;

    // 0x1429f0ce4: xor r9, rdi
    r9 = v3078;

    // 0x1429f0ceb: mov rax, r9
    rax = v3100;

    // 0x1429f0cf2: mov r10, r9
    r10 = v3100;

    // 0x1429f0d32: sub r13, rdi
    r13 = t4;

    // 0x1429f0d3b: or rcx, rax
    rcx = v3135;

    // 0x1429f0d4c: mov r9, rbx
    r9 = v2944;

    // 0x1429f0d4f: xor r9, r8
    r9 = v3217;

    // 0x1429f0d56: mov rax, r9
    rax = v3228;

    // 0x1429f0d5d: mov r10, r9
    r10 = v3228;

    // 0x1429f0d68: shr r10, cl
    r10 = v3245;

    // 0x1429f0d8c: add rdx, r13
    rdx = t5;

    // 0x1429f0d99: add r14, rdx
    r14 = t6;

    // 0x1429f0d9c: imul rsi, r15
    rsi = v2932;

    // 0x1429f0da0: add r14, rsi
    r14 = t7;

    // 0x1429f0db2: mov rsi, rax
    rsi = v3335;

    // 0x1429f0db5: mov r10, rax
    r10 = v3335;

    // 0x1429f0dbf: mov rax, rsi
    rax = v3350;

    // 0x1429f0dc6: mov r8, rsi
    r8 = v3350;

    // 0x1429f0dd7: mov rbx, r8
    rbx = v3383;

    // 0x1429f0de4: mov r8, r10
    r8 = v3341;

    // 0x1429f0dee: mov rax, r8
    rax = v3403;

    // 0x1429f0df5: mov r9, r8
    r9 = v3403;

    // 0x1429f0e0e: imul r14, qword ptr [rbp - 0x28]
    r14 = v3327;

    // 0x1429f0e43: mov rsi, r10
    rsi = v3341;

    // 0x1429f0e4d: mov rax, rsi
    rax = v3520;

    // 0x1429f0e54: mov r8, rsi
    r8 = v3520;

    // 0x1429f0e96: mov rsi, r10
    rsi = v3341;

    // 0x1429f0ea0: mov rax, rsi
    rax = v3629;

    // 0x1429f0ea7: mov r8, rsi
    r8 = v3629;

    // 0x1429f0ed8: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1429f0ee7: mov r8, rsi
    r8 = v3710;

    // 0x1429f0eea: xor r8, rdi
    r8 = t8;

    // 0x1429f0eed: imul r8, rdi
    r8 = t9;

    // 0x1429f0ef1: mov rax, r8
    rax = v3723;

    // 0x1429f0ef4: shr rax, 0x3c
    rax = t10;

    // 0x1429f0ef8: mov rdx, r8
    rdx = v3723;

    // 0x1429f0efe: shr rdx, cl
    rdx = t11;

    // 0x1429f0f01: mov ecx, eax
    rcx = t12;

    // 0x1429f0f03: shr rdx, cl
    rdx = t13;

    // 0x1429f0f10: mov r10, rsi
    r10 = v3710;

    // 0x1429f0f13: xor r10, r9
    r10 = t14;

    // 0x1429f0f16: imul r10, r9
    r10 = t15;

    // 0x1429f0f1a: mov rax, r10
    rax = v3768;

    // 0x1429f0f1d: shr rax, 0x3c
    rax = t16;

    // 0x1429f0f21: mov r13, r10
    r13 = v3768;

    // 0x1429f0f27: shr r13, cl
    r13 = t17;

    // 0x1429f0f2a: mov ecx, eax
    rcx = t18;

    // 0x1429f0f2c: shr r13, cl
    r13 = t19;

    // 0x1429f0f2f: xor rdx, r8
    rdx = t20;

    // 0x1429f0f32: imul rdx, rdi
    rdx = t21;

    // 0x1429f0f36: xor r13, r10
    r13 = t22;

    // 0x1429f0f39: imul r13, r9
    r13 = t23;

    // 0x1429f0f3d: xor rdx, r13
    rdx = t24;

    // 0x1429f0f4f: sete cl
    rcx = t25;

    // 0x1429f0f52: mov edi, ecx
    rdi = t26;

    // 0x1429f0f64: mov r9, rsi
    r9 = v3710;

    // 0x1429f0f6b: xor rsi, rdx
    rsi = t27;

    // 0x1429f0f6e: imul rsi, rdx
    rsi = t28;

    // 0x1429f0f72: mov rax, rsi
    rax = v3882;

    // 0x1429f0f75: shr rax, 0x3c
    rax = t29;

    // 0x1429f0f79: mov r8, rsi
    r8 = v3882;

    // 0x1429f0f83: shr r8, cl
    r8 = t30;

    // 0x1429f0f86: mov ecx, eax
    rcx = t31;

    // 0x1429f0f88: shr r8, cl
    r8 = t32;

    // 0x1429f0f8b: xor r8, rsi
    r8 = t33;

    // 0x1429f0f8e: imul r8, rdx
    r8 = t34;

    // 0x1429f0f92: xor r8, r13
    r8 = t35;

    // 0x1429f0fa4: sete cl
    rcx = t36;

    // 0x1429f0fa7: mov r10, rcx
    r10 = v3955;

    // 0x1429f0fb8: mov rsi, r9
    rsi = v3862;

    // 0x1429f0fbb: xor rsi, rdx
    rsi = t37;

    // 0x1429f0fbe: imul rsi, rdx
    rsi = t38;

    // 0x1429f0fc2: mov rax, rsi
    rax = v3981;

    // 0x1429f0fc5: shr rax, 0x3c
    rax = t39;

    // 0x1429f0fc9: mov r8, rsi
    r8 = v3981;

    // 0x1429f0fcf: shr r8, cl
    r8 = t40;

    // 0x1429f0fd2: mov ecx, eax
    rcx = t41;

    // 0x1429f0fd4: shr r8, cl
    r8 = t42;

    // 0x1429f0fd7: xor r8, rsi
    r8 = t43;

    // 0x1429f0fda: imul r8, rdx
    r8 = t44;

    // 0x1429f0fde: xor r8, r13
    r8 = t45;

    // 0x1429f0ff0: sete cl
    rcx = t46;

    // 0x1429f0ff9: mov eax, r10d
    rax = t47;

    // 0x1429f0ffc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2853;

    // 0x1429f1000: and eax, edx
    rax = t48;

    // 0x1429f1002: and ecx, edi
    rcx = t49;

    // 0x1429f1004: and ecx, eax
    rcx = t50;

    // 0x1429f1006: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2820;

    // 0x1429f101b: or rcx, rax
    rcx = v4081;

    // 0x1429f1034: or rcx, rax
    rcx = t51;

    // 0x1429f1037: or rsi, rcx
    rsi = v4176;

    // 0x1429f1044: mov rax, rsi
    rax = v4183;

    // 0x1429f1047: mul rcx
    rax = t52;
    rdx = t53;

    // 0x1429f104a: mov r8, rax
    r8 = v4194;

    // 0x1429f104d: mov rcx, rdx
    rcx = v4195;

    // 0x1429f105a: imul rax, rsi
    rax = t54;

    // 0x1429f105e: or rcx, rax
    rcx = t55;

    // 0x1429f1061: mov r11, r12
    r11 = v2673;

    // 0x1429f106e: imul r12, rsi
    r12 = t56;

    // 0x1429f107c: mov rax, rsi
    rax = v4183;

    // 0x1429f107f: mul rdx
    rax = t57;
    rdx = t58;

    // 0x1429f1082: mov r10, rax
    r10 = v4228;

    // 0x1429f1085: mov r9, rdx
    r9 = v4229;

    // 0x1429f1088: add r9, r12
    r9 = t59;

    // 0x1429f1095: imul r12, rsi
    r12 = t60;

    // 0x1429f10a3: mov rax, rsi
    rax = v4183;

    // 0x1429f10a6: mul rdx
    rax = t61;
    rdx = t62;

    // 0x1429f10a9: or rdx, r12
    rdx = t63;

    // 0x1429f10b6: add rax, rsi
    rax = t64;

    // 0x1429f10b9: mov rsi, rax
    rsi = v4269;

    // 0x1429f10cd: adc rax, rdx
    rax = t65;

    // 0x1429f10e1: add rax, r10
    rax = t66;

    // 0x1429f10e4: mov r10, rax
    r10 = v4313;

    // 0x1429f10f8: adc rax, r9
    rax = t67;

    // 0x1429f110c: add rax, r8
    rax = t68;

    // 0x1429f110f: mov r8, rax
    r8 = v4357;

    // 0x1429f1123: adc rax, rcx
    rax = t69;

    // 0x1429f1137: mov r9, rdi
    r9 = v4088;

    // 0x1429f113d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2890;

    // 0x1429f1141: sub rcx, rdx
    rcx = t70;

    // 0x1429f114e: add rax, rcx
    rax = t71;

    // 0x1429f118b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3591;

    // 0x1429f1196: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x1429f11a0: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x1429f11ab: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x1429f11c1: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x1429f11cf: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x1429f11e4: mov r10, qword ptr [r11 + 0xc0]
    r10 = v2390;

    // 0x1429f11fa: mov rsi, qword ptr [r11 + 0x170]
    rsi = v2049;

    // 0x1429f1208: mov rsi, qword ptr [r11 + 0x198]
    rsi = v2729;

    // 0x1429f1216: mov rsi, qword ptr [r11 + 0x1a0]
    rsi = v2742;

    // 0x1429f121d: mov r8, qword ptr [rbp - 0x48]
    r8 = v2944;

    // 0x1429f123f: or rdi, r15
    rdi = v4659;

    // 0x1429f1242: imul rdi, rax
    rdi = v4422;

    // 0x1429f1246: add rdx, qword ptr [rbp - 0x38]
    rdx = t72;

    // 0x1429f1254: add rax, rdx
    rax = t73;

    // 0x1429f1257: add rax, rdi
    rax = t74;

    // 0x1429f1264: mov r14, r9
    r14 = v4401;

    // 0x1429f126a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2866;

    // 0x1429f1275: sub r8, r12
    r8 = t75;

    // 0x1429f1278: add rdx, r8
    rdx = t76;

    // 0x1429f1285: add rdi, rdx
    rdi = t77;

    // 0x1429f12a1: add r9, r8
    r9 = t78;

    // 0x1429f12a8: mov r11, rdx
    r11 = v4761;

    // 0x1429f12af: sub r9, rdi
    r9 = v4777;

    // 0x1429f12bc: add rdx, r9
    rdx = t79;

    // 0x1429f12bf: mov r8, r12
    r8 = v4722;

    // 0x1429f12c8: add rdi, r8
    rdi = v4830;

    // 0x1429f12cb: imul rdx, r15
    rdx = v4812;

    // 0x1429f12cf: add rdx, rdi
    rdx = t80;

    // 0x1429f12ef: mov rdi, r11
    rdi = v4789;

    // 0x1429f12f2: or rdi, r15
    rdi = v3298;

    // 0x1429f12f5: imul rdi, r9
    rdi = v4877;

    // 0x1429f1316: mov r12, r14
    r12 = v4711;

    // 0x1429f1329: imul r9, r15
    r9 = v4936;

    // 0x1429f1340: mov r11, qword ptr [rbp - 0x28]
    r11 = v2853;

    // 0x1429f1344: imul rax, r11
    rax = v4701;

    // 0x1429f1348: mov rax, qword ptr [rax + rbx]
    rax = v4635;

    // 0x1429f1350: imul rdx, r11
    rdx = v4850;

    // 0x1429f1358: mov r15, rbx
    r15 = v4637;

    // 0x1429f1362: imul rdi, r11
    rdi = v4898;

    // 0x1429f1370: mov r14, rsi
    r14 = v4633;

    // 0x1429f137a: mov r8, r14
    r8 = v5027;

    // 0x1429f138a: mov r9, r14
    r9 = v5027;

    // 0x1429f1395: shr r9, cl
    r9 = v5061;

    // 0x1429f13a6: mov r15, rsi
    r15 = v4633;

    // 0x1429f13b0: mov r8, r15
    r8 = v5099;

    // 0x1429f13b7: mov r10, r15
    r10 = v5099;

    // 0x1429f13dd: mov rbx, rsi
    rbx = v4633;

    // 0x1429f13e7: mov r8, rbx
    r8 = v5165;

    // 0x1429f13ee: mov r15, rbx
    r15 = v5165;

    // 0x1429f1431: mov r15, rsi
    r15 = v4633;

    // 0x1429f143b: mov r8, r15
    r8 = v5257;

    // 0x1429f1442: mov r12, r15
    r12 = v5257;

    // 0x1429f147d: mov r15, rsi
    r15 = v4633;

    // 0x1429f1487: mov r8, r15
    r8 = v5348;

    // 0x1429f148e: mov r12, r15
    r12 = v5348;

    // 0x1429f14cf: mov r14, rsi
    r14 = v4633;

    // 0x1429f14d9: mov r8, r14
    r8 = v5446;

    // 0x1429f14e0: mov rbx, r14
    rbx = v5446;

    // 0x1429f14ff: mov r14, rsi
    r14 = v4633;

    // 0x1429f1509: mov r8, r14
    r8 = v5501;

    // 0x1429f1510: mov r15, r14
    r15 = v5501;

    // 0x1429f153f: mov r15, rsi
    r15 = v4633;

    // 0x1429f1549: mov r8, r15
    r8 = v5572;

    // 0x1429f1550: mov r12, r15
    r12 = v5572;

    // 0x1429f155b: shr r12, cl
    r12 = v5589;

    // 0x1429f158d: mov r15, rsi
    r15 = v4633;

    // 0x1429f159e: mov r8, r15
    r8 = v5674;

    // 0x1429f15a5: mov r12, r15
    r12 = v5674;

    // 0x1429f15d5: mov r15, rax
    r15 = v5739;

    // 0x1429f15e9: mov r14, rsi
    r14 = v4633;

    // 0x1429f15f3: mov r8, r14
    r8 = v5770;

    // 0x1429f15fa: mov rax, r14
    rax = v5770;

    // 0x1429f1616: mov rcx, rax
    rcx = v5814;

    // 0x1429f1619: sub rcx, rdi
    rcx = v5832;

    // 0x1429f162d: add r8, rdi
    r8 = v5632;

    // 0x1429f1630: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3955;

    // 0x1429f1634: and esi, dword ptr [rbp - 0xa8]
    rsi = t81;

    // 0x1429f163a: mov ebx, dword ptr [rbp - 0xa4]
    rbx = t82;

    // 0x1429f1640: and ebx, r11d
    rbx = t83;

    // 0x1429f164d: mov rax, qword ptr [rbp - 0x68]
    rax = v3710;

    // 0x1429f1651: xor rax, rdi
    rax = t84;

    // 0x1429f1654: imul rax, rdi
    rax = t85;

    // 0x1429f1658: mov rdx, rax
    rdx = v5896;

    // 0x1429f165b: shr rdx, 0x3c
    rdx = t86;

    // 0x1429f165f: mov r15, rax
    r15 = v5896;

    // 0x1429f1669: shr r15, cl
    r15 = t87;

    // 0x1429f166c: mov ecx, edx
    rcx = t88;

    // 0x1429f166e: shr r15, cl
    r15 = t89;

    // 0x1429f1671: and esi, ebx
    rsi = t90;

    // 0x1429f1677: xor r15, rax
    r15 = t91;

    // 0x1429f167a: imul r15, rdi
    r15 = t92;

    // 0x1429f167e: xor r15, r13
    r15 = t93;

    // 0x1429f1681: mov rax, qword ptr [rbp - 0x10]
    rax = v4761;

    // 0x1429f169c: sub r11, r8
    r11 = v5998;

    // 0x1429f16a6: imul r11, rax
    r11 = v6000;

    // 0x1429f16b4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4501;

    // 0x1429f16be: add rax, r15
    rax = t94;

    // 0x1429f16c5: sub r15, r8
    r15 = v5962;

    // 0x1429f16c8: sub r15, r11
    r15 = t95;

    // 0x1429f16d5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3341;

    // 0x1429f16e3: mov rdx, rbx
    rdx = v6083;

    // 0x1429f16ea: mov r14, rbx
    r14 = v6083;

    // 0x1429f1705: add rdi, r15
    rdi = t96;

    // 0x1429f1716: mov rax, qword ptr [rbp - 0x60]
    rax = v5933;

    // 0x1429f171a: imul rdi, rax
    rdi = t97;

    // 0x1429f171e: sub r14, r8
    r14 = v6139;

    // 0x1429f1724: sub r14, rdi
    r14 = t98;

    // 0x1429f1731: mov r12, qword ptr [rbp - 0x48]
    r12 = v2944;

    // 0x1429f1735: mov rbx, r12
    rbx = v6178;

    // 0x1429f1738: xor rbx, r10
    rbx = v6176;

    // 0x1429f173f: mov rdx, rbx
    rdx = v6189;

    // 0x1429f1746: mov r15, rbx
    r15 = v6189;

    // 0x1429f175e: add rcx, r14
    rcx = t99;

    // 0x1429f176f: mov r10, qword ptr [rbp - 0x10]
    r10 = v5971;

    // 0x1429f1777: sub r15, r8
    r15 = v6243;

    // 0x1429f177d: sub r15, rdi
    r15 = t100;

    // 0x1429f1780: sub r15, rcx
    r15 = v6272;

    // 0x1429f178d: add rdx, r15
    rdx = t101;

    // 0x1429f1790: add r8, rsi
    r8 = v6027;

    // 0x1429f1793: mov rbx, rsi
    rbx = v6027;

    // 0x1429f1799: add r8, rdi
    r8 = t102;

    // 0x1429f179c: add r8, rcx
    r8 = v6316;

    // 0x1429f17a9: add rcx, r8
    rcx = t103;

    // 0x1429f17ac: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4158;

    // 0x1429f17b3: imul rdx, rdi
    rdx = v6290;

    // 0x1429f17b7: add rcx, rdx
    rcx = t104;

    // 0x1429f17ba: mov rsi, rcx
    rsi = v6348;

    // 0x1429f17c4: mov edx, eax
    rdx = t90;

    // 0x1429f17c6: or edx, dword ptr [rbp - 0x78]
    rdx = t105;

    // 0x1429f17c9: mov rax, qword ptr [rbp - 0xe0]
    rax = v4659;

    // 0x1429f17d6: and ecx, edx
    rcx = t106;

    // 0x1429f17d8: mov rdx, r12
    rdx = v6178;

    // 0x1429f17db: mov rax, qword ptr [rbp - 0xf0]
    rax = v4553;

    // 0x1429f17e2: sub rax, r12
    rax = v6400;

    // 0x1429f17e5: or ecx, edi
    rcx = t107;

    // 0x1429f17e7: mov r15, rdi
    r15 = v6342;

    // 0x1429f17ea: imul rcx, rax
    rcx = t108;

    // 0x1429f17ee: add rcx, r12
    rcx = v6420;

    // 0x1429f17fb: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4620;

    // 0x1429f1806: add rax, r12
    rax = v6436;

    // 0x1429f180d: mov rax, qword ptr [rbp - 0xf8]
    rax = v4514;

    // 0x1429f1814: sub rdx, rax
    rdx = t109;

    // 0x1429f181b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4997;

    // 0x1429f1822: mov rdi, r14
    rdi = v6473;

    // 0x1429f1825: sub rdi, rax
    rdi = t109;

    // 0x1429f1828: sub rdi, rdx
    rdi = v6477;

    // 0x1429f182b: imul rdi, r15
    rdi = v6485;

    // 0x1429f182f: add rdi, rdx
    rdi = v6493;

    // 0x1429f1832: add rdi, rax
    rdi = t110;

    // 0x1429f1835: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4216;

    // 0x1429f184f: mov rax, qword ptr [rbp - 0x30]
    rax = v2820;

    // 0x1429f1863: mov r8, qword ptr [rbp - 0x50]
    r8 = v2866;

    // 0x1429f1867: add rdi, r8
    rdi = t111;

    // 0x1429f186a: mov rax, qword ptr [rbp - 0x100]
    rax = v4527;

    // 0x1429f1871: sub r8, rax
    r8 = t112;

    // 0x1429f1874: add r8, rdx
    r8 = t113;

    // 0x1429f1877: mov rdx, r14
    rdx = v6473;

    // 0x1429f187a: sub rdx, rax
    rdx = t114;

    // 0x1429f1881: mov r14, rdx
    r14 = v6595;

    // 0x1429f1884: add rdx, rax
    rdx = v6567;

    // 0x1429f1887: sub r8, r14
    r8 = v6577;

    // 0x1429f1894: add rax, r8
    rax = t115;

    // 0x1429f1897: imul rax, r15
    rax = v6619;

    // 0x1429f189b: add rax, rdx
    rax = t116;

    // 0x1429f18a3: mov r8, qword ptr [rbp - 0x138]
    r8 = v4380;

    // 0x1429f18aa: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4540;

    // 0x1429f18b5: mov rax, qword ptr [rbp - 0x118]
    rax = v4357;

    // 0x1429f18bf: add rdx, r8
    rdx = v6654;

    // 0x1429f18c2: add rdx, qword ptr [rbp - 0x120]
    rdx = v4443;

    // 0x1429f18db: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4336;

    // 0x1429f18e2: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4568;

    // 0x1429f18ed: mov rax, qword ptr [rbp - 0x128]
    rax = v4313;

    // 0x1429f18f7: add rdx, rcx
    rdx = v6718;

    // 0x1429f18fa: add rdx, qword ptr [rbp - 0x130]
    rdx = v4460;

    // 0x1429f1911: mov rax, rbx
    rax = v6306;

    // 0x1429f1914: sub rax, rdi
    rax = t117;

    // 0x1429f1921: add rcx, rax
    rcx = t118;

    // 0x1429f1924: add rcx, r9
    rcx = t119;

    // 0x1429f1927: mov r10, qword ptr [rbp - 0x20]
    r10 = v5417;

    // 0x1429f192f: add rcx, rdi
    rcx = v6559;

    // 0x1429f193c: mov rax, r11
    rax = v6434;

    // 0x1429f1947: sub rax, rcx
    rax = t120;

    // 0x1429f1954: add rdx, rax
    rdx = t121;

    // 0x1429f1957: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5739;

    // 0x1429f1962: add rdx, rcx
    rdx = v6801;

    // 0x1429f1965: mov rax, qword ptr [rbp - 0x40]
    rax = v4581;

    // 0x1429f196d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4633;

    // 0x1429f1988: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5814;

    // 0x1429f199d: mov rdi, rax
    rdi = v6901;

    // 0x1429f19aa: sub r9, rdx
    r9 = t122;

    // 0x1429f19ad: mov rax, qword ptr [rbp - 0x28]
    rax = v6008;

    // 0x1429f19b1: imul r9, rax
    r9 = v6913;

    // 0x1429f19bc: mov rcx, r8
    rcx = v6927;

    // 0x1429f19bf: sub rcx, r13
    rcx = v6939;

    // 0x1429f19cf: imul r12, rax
    r12 = v6951;

    // 0x1429f19d3: imul rdi, rax
    rdi = v6909;

    // 0x1429f19d7: mov rbx, rdi
    rbx = v6963;

    // 0x1429f19f6: add rdi, r11
    rdi = v6986;

    // 0x1429f1a01: sub r11, rdi
    r11 = v6982;

    // 0x1429f1a0e: add rdi, r11
    rdi = v7019;

    // 0x1429f1a11: imul rdi, rax
    rdi = v7021;

    // 0x1429f1a15: mov r15, rdi
    r15 = v7029;

    // 0x1429f1a31: or rax, r14
    rax = v7071;

    // 0x1429f1a34: add r9, rdx
    r9 = t123;

    // 0x1429f1a64: sub rdi, r9
    rdi = t124;

    // 0x1429f1a67: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5933;

    // 0x1429f1a6b: imul rdi, rdx
    rdi = t125;

    // 0x1429f1a6f: imul r10, rdx
    r10 = t126;

    // 0x1429f1a73: imul rbx, rdx
    rbx = t127;

    // 0x1429f1a87: imul r15, rdx
    r15 = t128;

    // 0x1429f1a92: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5971;

    // 0x1429f1a96: or rdx, rsi
    rdx = v7142;

    // 0x1429f1a99: or rdx, rax
    rdx = t129;

    // 0x1429f1a9c: imul rdx, qword ptr [rbp - 0x58]
    rdx = t130;

    // 0x1429f1aa1: add rdx, qword ptr [rbp - 0x48]
    rdx = t131;

    // 0x1429f1aa5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4216;

    // 0x1429f1ab3: mov rax, qword ptr [rbp - 0x148]
    rax = v4269;

    // 0x1429f1aba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4594;

    // 0x1429f1ac1: mov r14, qword ptr [rbp - 0x158]
    r14 = v4292;

    // 0x1429f1acc: add rdx, r14
    rdx = v7237;

    // 0x1429f1acf: add rdx, qword ptr [rbp - 0x150]
    rdx = v4477;

    // 0x1429f1ae4: mov r14, r8
    r14 = v7213;

    // 0x1429f1ae7: mov rax, qword ptr [rbp - 0x88]
    rax = v4607;

    // 0x1429f1aee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4980;

    // 0x1429f1af2: sub rcx, rax
    rcx = t132;

    // 0x1429f1af9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3341;

    // 0x1429f1b00: sub rdx, rax
    rdx = t133;

    // 0x1429f1b03: add rax, rcx
    rax = v7281;

    // 0x1429f1b06: sub rdx, rcx
    rdx = v7299;

    // 0x1429f1b09: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4158;

    // 0x1429f1b10: imul rdx, r8
    rdx = v7315;

    // 0x1429f1b14: add rdx, rax
    rdx = t134;

    // 0x1429f1b28: add rax, r9
    rax = t135;

    // 0x1429f1b2b: add rax, rdi
    rax = t136;

    // 0x1429f1b35: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6862;

    // 0x1429f1b39: add r13, rcx
    r13 = v7377;

    // 0x1429f1b4c: add rax, r10
    rax = t137;

    // 0x1429f1b56: mov rax, qword ptr [rbp - 0x38]
    rax = v5814;

    // 0x1429f1b61: mov rcx, rax
    rcx = v7434;

    // 0x1429f1b71: add rax, rbx
    rax = t138;

    // 0x1429f1b7b: mov rax, qword ptr [rbp - 0x68]
    rax = v6037;

    // 0x1429f1b95: sub r11, r15
    r11 = t139;

    // 0x1429f1ba2: add rcx, r11
    rcx = t140;

    // 0x1429f1baa: sub r11, rcx
    r11 = v7492;

    // 0x1429f1bb7: add rdx, r11
    rdx = t141;

    // 0x1429f1bba: imul rdx, r8
    rdx = v7524;

    // 0x1429f1bbe: add rax, qword ptr [rbp - 0x40]
    rax = v4581;

    // 0x1429f1bc2: add rax, qword ptr [rbp - 0x30]
    rax = v7536;

    // 0x1429f1bcd: add rax, r15
    rax = t142;

    // 0x1429f1bd0: add rax, rcx
    rax = v7560;

    // 0x1429f1bd3: add rax, rdx
    rax = t143;

    // 0x1429f1be0: add rcx, rax
    rcx = t144;

    // 0x1429f1be3: add rcx, qword ptr [rbp - 0x98]
    rcx = t145;

    // 0x1429f1bea: mov r12, r14
    r12 = v7279;

    // 0x1429f1bf4: pop rbp
    rbp = v2057;

    // 0x14045e64e: mov rsp, r12
    rsp = v7602;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6505;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6631;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6424;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7205;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7329;

    // 0x14038d2f8: pop rax
    rax = v7662;

    // 0x14038d313: pop rax
    rax = v7930;

    // 0x14038d3d5: pop rbx
    rbx = v7680;

    // 0x14038d3d6: pop rax
    rax = v7977;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v8039;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8355;

    // 0x14038efcd: mov rsp, r12
    rsp = v8322;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;

    // 0x14038f004: mov r12, rsp
    r12 = v8395;

    // 0x141407120: mov rbp, rsp
    rbp = v9389;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v7630;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v7636;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7642;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v7650;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v7660;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v8052;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v7682;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v7686;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t156;

    // 0x1414071a0: cmove rax, rcx
    rax = t157;

    // 0x1414071b2: sete dl
    rdx = t158;

    // 0x1414071bc: or bl, dl
    rbx = t159;

    // 0x1414071c8: xor r8, r15
    r8 = t160;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t161;

    // 0x1414071df: cmovne rcx, rax
    rcx = t162;

    // 0x1414071f2: cmovne rax, rdx
    rax = t163;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t164;

    // 0x141407201: mov rdi, r10
    rdi = v9424;

    // 0x141407204: cmove r14, r10
    r14 = t165;

    // 0x14140720b: cmove r13, r8
    r13 = t166;

    // 0x141407212: cmovne r10, r11
    r10 = t167;

    // 0x141407220: mov rcx, rax
    rcx = v9626;

    // 0x141407228: cmovne r8, rdi
    r8 = t168;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t169;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t170;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t171;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t172;

    // 0x141407250: cmovne rbx, rdi
    rbx = t173;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v9599;

    // 0x1414072b0: pop rbp
    rbp = v7672;

    // 0x14040cf83: mov rsp, r12
    rsp = v9370;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9674;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v9652;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9654;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9656;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9658;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9593;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7664;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7666;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7672;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9624;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v9628;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9632;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9860;

    // 0x14014ff7b: mov rax, rcx
    rax = v9854;

    // 0x14014ff88: mov r10, rsi
    r10 = v9988;

    // 0x14014ff8b: imul r10, r8
    r10 = t174;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9996;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t175;

    // 0x14014ff96: mov rcx, r10
    rcx = v9996;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t176;

    // 0x14014ff9d: shr rbx, cl
    rbx = t177;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9910;

    // 0x14014ffa3: xor rbx, r10
    rbx = t178;

    // 0x14014ffa6: imul rbx, r8
    rbx = t179;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t180;

    // 0x14014ffad: shl rax, 0x30
    rax = t181;

    // 0x14014ffb1: or rax, r9
    rax = t182;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t183;

    // 0x14014ffc9: neg rcx
    rcx = t184;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t185;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t186;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t187;

    // 0x14014fff8: imul rdx, rbx
    rdx = t188;

    // 0x140150003: sub r9, rdx
    r9 = t189;

    // 0x140150006: mov rdx, rax
    rdx = v10052;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f20a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141724a30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141724a3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141724a50: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141724a65: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1429f0bdf: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429f0c04: cmp r9, rax
    *(bytes<0>*)<sym> = 0x26be23026084bc9b;

    // 0x1429f0c17: cmp r9, rax
    *(bytes<0>*)<sym> = 0x26be23026084bc9c;

    // 0x1429f0c1d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2853;

    // 0x1429f0c36: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1429f0c44: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v2890;

    // 0x1429f0c48: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t281;
    *(uint8_t*)0x7fff001fede6 = t282;
    *(uint8_t*)0x7fff001fede5 = t283;
    *(uint8_t*)0x7fff001fede4 = t284;
    *(uint8_t*)0x7fff001fede3 = t285;
    *(uint8_t*)0x7fff001fede2 = t286;
    *(uint8_t*)0x7fff001fede1 = t287;
    *(uint64_t*)0x7fff001fede0 = v2866;

    // 0x1429f0ce0: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2944;

    // 0x1429f0d14: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3056;

    // 0x1429f0d35: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t288;
    *(uint8_t*)0x7fff001fedfe = t289;
    *(uint8_t*)0x7fff001fedfd = t290;
    *(uint8_t*)0x7fff001fedfc = t291;
    *(uint8_t*)0x7fff001fedfb = t292;
    *(uint8_t*)0x7fff001fedfa = t293;
    *(uint8_t*)0x7fff001fedf9 = t294;
    *(uint64_t*)0x7fff001fedf8 = v3182;

    // 0x1429f0d82: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429f0e25: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3471;

    // 0x1429f0e2f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1429f0e3c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3341;

    // 0x1429f0e69: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3436;

    // 0x1429f0e82: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x1429f0e89: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1429f0ecb: cmp r8, rax
    *(bytes<0>*)<sym> = 0x93c769e3f35ef8c5;

    // 0x1429f0ed1: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1429f0f01: mov ecx, eax
    *(bytes<0>*)<sym> = t295;

    // 0x1429f0f2a: mov ecx, eax
    *(bytes<0>*)<sym> = t296;

    // 0x1429f0f4c: cmp rdx, rax
    *(bytes<0>*)<sym> = t297;

    // 0x1429f0f52: mov edi, ecx
    *(bytes<0>*)<sym> = t298;

    // 0x1429f0f54: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t299;
    *(uint32_t*)0x7fff001fed8c = t298;

    // 0x1429f0f67: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t300;
    *(uint8_t*)0x7fff001fedce = t301;
    *(uint8_t*)0x7fff001fedcd = t302;
    *(uint8_t*)0x7fff001fedcc = t303;
    *(uint8_t*)0x7fff001fedcb = t304;
    *(uint8_t*)0x7fff001fedca = t305;
    *(uint8_t*)0x7fff001fedc9 = t306;
    *(uint64_t*)0x7fff001fedc8 = v3710;

    // 0x1429f0f86: mov ecx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1429f0fa1: cmp r8, rax
    *(bytes<0>*)<sym> = t308;

    // 0x1429f0faa: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3955;

    // 0x1429f0fd2: mov ecx, eax
    *(bytes<0>*)<sym> = t309;

    // 0x1429f0fed: cmp r8, rax
    *(bytes<0>*)<sym> = t310;

    // 0x1429f0ff3: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = t311;
    *(uint32_t*)0x7fff001fed88 = t312;

    // 0x1429f0ff9: mov eax, r10d
    *(bytes<0>*)<sym> = t313;

    // 0x1429f1000: and eax, edx
    *(bytes<0>*)<sym> = t314;

    // 0x1429f1002: and ecx, edi
    *(bytes<0>*)<sym> = t315;

    // 0x1429f1004: and ecx, eax
    *(bytes<0>*)<sym> = t316;

    // 0x1429f1014: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4106;

    // 0x1429f102d: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4158;

    // 0x1429f10bc: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t317;
    *(uint8_t*)0x7fff001fecee = t318;
    *(uint8_t*)0x7fff001feced = t319;
    *(uint8_t*)0x7fff001fecec = t320;
    *(uint8_t*)0x7fff001feceb = t321;
    *(uint8_t*)0x7fff001fecea = t322;
    *(uint8_t*)0x7fff001fece9 = t323;
    *(uint64_t*)0x7fff001fece8 = v4269;

    // 0x1429f10d0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t324;
    *(uint8_t*)0x7fff001fecde = t325;
    *(uint8_t*)0x7fff001fecdd = t326;
    *(uint8_t*)0x7fff001fecdc = t327;
    *(uint8_t*)0x7fff001fecdb = t328;
    *(uint8_t*)0x7fff001fecda = t329;
    *(uint8_t*)0x7fff001fecd9 = t330;
    *(uint64_t*)0x7fff001fecd8 = v4292;

    // 0x1429f10e7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t331;
    *(uint8_t*)0x7fff001fed0e = t332;
    *(uint8_t*)0x7fff001fed0d = t333;
    *(uint8_t*)0x7fff001fed0c = t334;
    *(uint8_t*)0x7fff001fed0b = t335;
    *(uint8_t*)0x7fff001fed0a = t336;
    *(uint8_t*)0x7fff001fed09 = t337;
    *(uint64_t*)0x7fff001fed08 = v4313;

    // 0x1429f10fb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t338;
    *(uint8_t*)0x7fff001fecf6 = t339;
    *(uint8_t*)0x7fff001fecf5 = t340;
    *(uint8_t*)0x7fff001fecf4 = t341;
    *(uint8_t*)0x7fff001fecf3 = t342;
    *(uint8_t*)0x7fff001fecf2 = t343;
    *(uint8_t*)0x7fff001fecf1 = t344;
    *(uint64_t*)0x7fff001fecf0 = v4336;

    // 0x1429f1112: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v4357;

    // 0x1429f1126: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t352;
    *(uint8_t*)0x7fff001fecfe = t353;
    *(uint8_t*)0x7fff001fecfd = t354;
    *(uint8_t*)0x7fff001fecfc = t355;
    *(uint8_t*)0x7fff001fecfb = t356;
    *(uint8_t*)0x7fff001fecfa = t357;
    *(uint8_t*)0x7fff001fecf9 = t358;
    *(uint64_t*)0x7fff001fecf8 = v4380;

    // 0x1429f1151: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v4216;

    // 0x1429f1160: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4443;

    // 0x1429f1172: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4460;

    // 0x1429f1184: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4477;

    // 0x1429f1199: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x9;
    *(uint8_t*)0x7fff001fed5e = 0xb6;
    *(uint8_t*)0x7fff001fed5d = 0x48;
    *(uint8_t*)0x7fff001fed5c = 0x57;
    *(uint8_t*)0x7fff001fed5b = 0xd;
    *(uint8_t*)0x7fff001fed5a = 0x68;
    *(uint8_t*)0x7fff001fed59 = 0x9a;
    *(uint64_t*)0x7fff001fed58 = v4501;

    // 0x1429f11a4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t359;
    *(uint8_t*)0x7fff001fed3e = t360;
    *(uint8_t*)0x7fff001fed3d = t361;
    *(uint8_t*)0x7fff001fed3c = t362;
    *(uint8_t*)0x7fff001fed3b = t363;
    *(uint8_t*)0x7fff001fed3a = t364;
    *(uint8_t*)0x7fff001fed39 = t365;
    *(uint64_t*)0x7fff001fed38 = v4514;

    // 0x1429f11af: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
    *(uint64_t*)0x7fff001fed30 = v4527;

    // 0x1429f11ba: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4540;

    // 0x1429f11c8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t373;
    *(uint8_t*)0x7fff001fed46 = t374;
    *(uint8_t*)0x7fff001fed45 = t375;
    *(uint8_t*)0x7fff001fed44 = t376;
    *(uint8_t*)0x7fff001fed43 = t377;
    *(uint8_t*)0x7fff001fed42 = t378;
    *(uint8_t*)0x7fff001fed41 = t379;
    *(uint64_t*)0x7fff001fed40 = v4553;

    // 0x1429f11dd: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4568;

    // 0x1429f11eb: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4581;

    // 0x1429f11f6: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4594;

    // 0x1429f1201: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t380;
    *(uint8_t*)0x7fff001fedae = t381;
    *(uint8_t*)0x7fff001fedad = t382;
    *(uint8_t*)0x7fff001fedac = t383;
    *(uint8_t*)0x7fff001fedab = t384;
    *(uint8_t*)0x7fff001fedaa = t385;
    *(uint8_t*)0x7fff001feda9 = t386;
    *(uint64_t*)0x7fff001feda8 = v4607;

    // 0x1429f120f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xfa;
    *(uint8_t*)0x7fff001fed4e = 0xb4;
    *(uint8_t*)0x7fff001fed4d = 0x93;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0x9;
    *(uint8_t*)0x7fff001fed4a = 0x8b;
    *(uint8_t*)0x7fff001fed49 = 0xb;
    *(uint64_t*)0x7fff001fed48 = v4620;

    // 0x1429f1228: mov qword ptr [r14 + rbx], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4635;

    // 0x1429f1238: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4659;

    // 0x1429f12ab: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4761;

    // 0x1429f134c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4980;

    // 0x1429f135b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4997;

    // 0x1429f1398: mov qword ptr [rdi + r15], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v4966;

    // 0x1429f14b0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xce43971277afc154;

    // 0x1429f14c1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5417;

    // 0x1429f1590: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0xc8;
    *(uint8_t*)0x7fff001fed6e = 0x92;
    *(uint8_t*)0x7fff001fed6d = 0x62;
    *(uint8_t*)0x7fff001fed6c = 0xb3;
    *(uint8_t*)0x7fff001fed6b = 0x3a;
    *(uint8_t*)0x7fff001fed6a = 0x4;
    *(uint8_t*)0x7fff001fed69 = 0x7f;
    *(uint64_t*)0x7fff001fed68 = v4633;

    // 0x1429f15c7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc46de9532224e470;

    // 0x1429f15d8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5739;

    // 0x1429f1612: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5814;

    // 0x1429f1634: and esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t387;

    // 0x1429f163a: mov ebx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t298;

    // 0x1429f1640: and ebx, r11d
    *(bytes<0>*)<sym> = t388;

    // 0x1429f166c: mov ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1429f1671: and esi, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x1429f1673: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t391;
    *(uint8_t*)0x7fff001fedd6 = t392;
    *(uint8_t*)0x7fff001fedd5 = t393;
    *(uint8_t*)0x7fff001fedd4 = t394;
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint64_t*)0x7fff001fedd0 = v5933;

    // 0x1429f1688: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5971;

    // 0x1429f16a2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6008;

    // 0x1429f16c1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v6037;

    // 0x1429f17bd: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t405;
    *(uint8_t*)0x7fff001fed9e = t406;
    *(uint8_t*)0x7fff001fed9d = t407;
    *(uint8_t*)0x7fff001fed9c = t408;
    *(uint8_t*)0x7fff001fed9b = t409;
    *(uint8_t*)0x7fff001fed9a = t410;
    *(uint8_t*)0x7fff001fed99 = t411;
    *(uint64_t*)0x7fff001fed98 = v6348;

    // 0x1429f17c6: or edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t412;

    // 0x1429f17d6: and ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1429f17e5: or ecx, edi
    *(bytes<0>*)<sym> = t414;

    // 0x1429f1809: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6440;

    // 0x1429f183c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v6356;

    // 0x1429f1840: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v6505;

    // 0x1429f189e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v6631;

    // 0x1429f18c9: mov qword ptr [r12 + 0x68], rax
    *(uint64_t*)0x7fff001feea8 = v6660;

    // 0x1429f18ce: mov qword ptr [r12 + 0x70], rdx
    *(uint64_t*)0x7fff001feeb0 = v6673;

    // 0x1429f18d3: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t436;
    *(uint8_t*)0x7fff001feece = t437;
    *(uint8_t*)0x7fff001feecd = t438;
    *(uint8_t*)0x7fff001feecc = t439;
    *(uint8_t*)0x7fff001feecb = t440;
    *(uint8_t*)0x7fff001feeca = t441;
    *(uint8_t*)0x7fff001feec9 = t442;
    *(uint64_t*)0x7fff001feec8 = v6424;

    // 0x1429f1901: mov qword ptr [r12 + 0xb0], rax
    *(uint64_t*)0x7fff001feef0 = v6724;

    // 0x1429f1909: mov qword ptr [r12 + 0xb8], rdx
    *(uint64_t*)0x7fff001feef8 = v6737;

    // 0x1429f1943: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6813;

    // 0x1429f1977: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6862;

    // 0x1429f19da: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0xa8;
    *(uint8_t*)0x7fff001fedbe = 0x37;
    *(uint8_t*)0x7fff001fedbd = 0x68;
    *(uint8_t*)0x7fff001fedbc = 0xad;
    *(uint8_t*)0x7fff001fedbb = 0x8f;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0x54;
    *(uint64_t*)0x7fff001fedb8 = v6963;

    // 0x1429f19fd: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6996;

    // 0x1429f1a18: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7029;

    // 0x1429f1aac: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v7205;

    // 0x1429f1ad6: mov qword ptr [r8 + 0x118], rdx
    *(uint64_t*)0x7fff001fef58 = v7249;

    // 0x1429f1add: mov qword ptr [r8 + 0x110], rax
    *(uint64_t*)0x7fff001fef50 = v7230;

    // 0x1429f1b17: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v7329;

    // 0x1429f1b2e: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v7358;

    // 0x1429f1b4f: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v7405;

    // 0x1429f1b74: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t471;
    *(uint8_t*)0x7fff001fefee = t472;
    *(uint8_t*)0x7fff001fefed = t473;
    *(uint8_t*)0x7fff001fefec = t474;
    *(uint8_t*)0x7fff001fefeb = t475;
    *(uint8_t*)0x7fff001fefea = t476;
    *(uint8_t*)0x7fff001fefe9 = t477;
    *(uint64_t*)0x7fff001fefe8 = v7454;

    // 0x1429f1b7f: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t478;
    *(uint8_t*)0x7fff001feff6 = t479;
    *(uint8_t*)0x7fff001feff5 = t480;
    *(uint8_t*)0x7fff001feff4 = t481;
    *(uint8_t*)0x7fff001feff3 = t482;
    *(uint8_t*)0x7fff001feff2 = t483;
    *(uint8_t*)0x7fff001feff1 = t484;
    *(uint64_t*)0x7fff001feff0 = v7473;

    // 0x14045e65e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14045e662;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t485;
    *(uint8_t*)0x7fff001fee3e = t486;
    *(uint8_t*)0x7fff001fee3d = t487;
    *(uint8_t*)0x7fff001fee3c = t488;
    *(uint8_t*)0x7fff001fee3b = t489;
    *(uint8_t*)0x7fff001fee3a = t490;
    *(uint8_t*)0x7fff001fee39 = t491;
    *(uint64_t*)0x7fff001fee38 = v7630;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t492;
    *(uint8_t*)0x7fff001fee66 = t493;
    *(uint8_t*)0x7fff001fee65 = t494;
    *(uint8_t*)0x7fff001fee64 = t495;
    *(uint8_t*)0x7fff001fee63 = t496;
    *(uint8_t*)0x7fff001fee62 = t497;
    *(uint8_t*)0x7fff001fee61 = t498;
    *(uint64_t*)0x7fff001fee60 = v7636;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7640;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t499;
    *(uint8_t*)0x7fff001fee86 = t500;
    *(uint8_t*)0x7fff001fee85 = t501;
    *(uint8_t*)0x7fff001fee84 = t502;
    *(uint8_t*)0x7fff001fee83 = t503;
    *(uint8_t*)0x7fff001fee82 = t504;
    *(uint8_t*)0x7fff001fee81 = t505;
    *(uint64_t*)0x7fff001fee80 = v7642;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v7650;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t513;
    *(uint8_t*)0x7fff001fee2e = t514;
    *(uint8_t*)0x7fff001fee2d = t515;
    *(uint8_t*)0x7fff001fee2c = t516;
    *(uint8_t*)0x7fff001fee2b = t517;
    *(uint8_t*)0x7fff001fee2a = t518;
    *(uint8_t*)0x7fff001fee29 = t519;
    *(uint64_t*)0x7fff001fee28 = v7662;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7916;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t520;
    *(uint8_t*)0x7fff001fee2e = t521;
    *(uint8_t*)0x7fff001fee2d = t522;
    *(uint8_t*)0x7fff001fee2c = t523;
    *(uint8_t*)0x7fff001fee2b = t524;
    *(uint8_t*)0x7fff001fee2a = t525;
    *(uint8_t*)0x7fff001fee29 = t526;
    *(uint64_t*)0x7fff001fee28 = v7930;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7964;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
    *(uint64_t*)0x7fff001fee20 = v7977;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t534;
    *(uint8_t*)0x7fff001fee1e = t535;
    *(uint8_t*)0x7fff001fee1d = t536;
    *(uint8_t*)0x7fff001fee1c = t537;
    *(uint8_t*)0x7fff001fee1b = t538;
    *(uint8_t*)0x7fff001fee1a = t539;
    *(uint8_t*)0x7fff001fee19 = t540;
    *(uint64_t*)0x7fff001fee18 = v7680;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8039;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t541;
    *(uint8_t*)0x7fff001fef1e = t542;
    *(uint8_t*)0x7fff001fef1d = t543;
    *(uint8_t*)0x7fff001fef1c = t544;
    *(uint8_t*)0x7fff001fef1b = t545;
    *(uint8_t*)0x7fff001fef1a = t546;
    *(uint8_t*)0x7fff001fef19 = t547;
    *(uint64_t*)0x7fff001fef18 = v7660;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t548;
    *(uint8_t*)0x7fff001fef26 = t549;
    *(uint8_t*)0x7fff001fef25 = t550;
    *(uint8_t*)0x7fff001fef24 = t551;
    *(uint8_t*)0x7fff001fef23 = t552;
    *(uint8_t*)0x7fff001fef22 = t553;
    *(uint8_t*)0x7fff001fef21 = t554;
    *(uint64_t*)0x7fff001fef20 = v8055;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t555;
    *(uint8_t*)0x7fff001fef2e = t556;
    *(uint8_t*)0x7fff001fef2d = t557;
    *(uint8_t*)0x7fff001fef2c = t558;
    *(uint8_t*)0x7fff001fef2b = t559;
    *(uint8_t*)0x7fff001fef2a = t560;
    *(uint8_t*)0x7fff001fef29 = t561;
    *(uint64_t*)0x7fff001fef28 = v7664;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v7666;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7668;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t569;
    *(uint8_t*)0x7fff001fef56 = t570;
    *(uint8_t*)0x7fff001fef55 = t571;
    *(uint8_t*)0x7fff001fef54 = t572;
    *(uint8_t*)0x7fff001fef53 = t573;
    *(uint8_t*)0x7fff001fef52 = t574;
    *(uint8_t*)0x7fff001fef51 = t575;
    *(uint64_t*)0x7fff001fef50 = v7672;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7674;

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
    *(uint8_t*)0x7fff001fef87 = t576;
    *(uint8_t*)0x7fff001fef86 = t577;
    *(uint8_t*)0x7fff001fef85 = t578;
    *(uint8_t*)0x7fff001fef84 = t579;
    *(uint8_t*)0x7fff001fef83 = t580;
    *(uint8_t*)0x7fff001fef82 = t581;
    *(uint8_t*)0x7fff001fef81 = t582;
    *(uint64_t*)0x7fff001fef80 = v8052;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t583;
    *(uint8_t*)0x7fff001fef8e = t584;
    *(uint8_t*)0x7fff001fef8d = t585;
    *(uint8_t*)0x7fff001fef8c = t586;
    *(uint8_t*)0x7fff001fef8b = t587;
    *(uint8_t*)0x7fff001fef8a = t588;
    *(uint8_t*)0x7fff001fef89 = t589;
    *(uint64_t*)0x7fff001fef88 = v7682;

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
    *(uint8_t*)0x7fff001fefa7 = t590;
    *(uint8_t*)0x7fff001fefa6 = t591;
    *(uint8_t*)0x7fff001fefa5 = t592;
    *(uint8_t*)0x7fff001fefa4 = t593;
    *(uint8_t*)0x7fff001fefa3 = t594;
    *(uint8_t*)0x7fff001fefa2 = t595;
    *(uint8_t*)0x7fff001fefa1 = t596;
    *(uint64_t*)0x7fff001fefa0 = v7686;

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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8355;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8377;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t597;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v7743;
    *(uint8_t*)0x7fff001fedde = v7744;
    *(uint8_t*)0x7fff001feddd = v7745;
    *(uint8_t*)0x7fff001feddc = v7746;
    *(uint8_t*)0x7fff001feddb = v7747;
    *(uint8_t*)0x7fff001fedda = v7748;
    *(uint8_t*)0x7fff001fedd9 = v7749;
    *(uint8_t*)0x7fff001fedd7 = v7724;
    *(uint8_t*)0x7fff001fedd6 = v7725;
    *(uint8_t*)0x7fff001fedd5 = v7726;
    *(uint8_t*)0x7fff001fedd4 = v7727;
    *(uint8_t*)0x7fff001fedd3 = v7728;
    *(uint8_t*)0x7fff001fedd2 = v7729;
    *(uint8_t*)0x7fff001fedd1 = v7730;
    *(uint128_t*)0x7fff001fedd0 = v8410;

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
    *(bytes<0>*)<sym> = t598;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v7773;
    *(uint8_t*)0x7fff001fedfe = v7774;
    *(uint8_t*)0x7fff001fedfd = v7775;
    *(uint8_t*)0x7fff001fedfc = v7776;
    *(uint8_t*)0x7fff001fedfb = v7777;
    *(uint8_t*)0x7fff001fedfa = v7778;
    *(uint8_t*)0x7fff001fedf9 = v7779;
    *(uint8_t*)0x7fff001fedf7 = v7754;
    *(uint8_t*)0x7fff001fedf6 = v7755;
    *(uint8_t*)0x7fff001fedf5 = v7756;
    *(uint8_t*)0x7fff001fedf4 = v7757;
    *(uint8_t*)0x7fff001fedf3 = v7758;
    *(uint8_t*)0x7fff001fedf2 = v7759;
    *(uint8_t*)0x7fff001fedf1 = v7760;
    *(uint128_t*)0x7fff001fedf0 = v8487;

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
    *(bytes<0>*)<sym> = t599;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7814;
    *(uint8_t*)0x7fff001fee1e = v7815;
    *(uint8_t*)0x7fff001fee1d = v7816;
    *(uint8_t*)0x7fff001fee1c = v7817;
    *(uint8_t*)0x7fff001fee1b = v7818;
    *(uint8_t*)0x7fff001fee1a = v7819;
    *(uint8_t*)0x7fff001fee19 = v7820;
    *(uint8_t*)0x7fff001fee17 = v7803;
    *(uint8_t*)0x7fff001fee16 = v7804;
    *(uint8_t*)0x7fff001fee15 = v7805;
    *(uint8_t*)0x7fff001fee14 = v7806;
    *(uint8_t*)0x7fff001fee13 = v7807;
    *(uint8_t*)0x7fff001fee12 = v7808;
    *(uint8_t*)0x7fff001fee11 = v7809;
    *(uint128_t*)0x7fff001fee10 = v8564;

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
    *(bytes<0>*)<sym> = t600;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v7920;
    *(uint8_t*)0x7fff001fee5e = v7921;
    *(uint8_t*)0x7fff001fee5d = v7922;
    *(uint8_t*)0x7fff001fee5c = v7923;
    *(uint8_t*)0x7fff001fee5b = v7924;
    *(uint8_t*)0x7fff001fee5a = v7925;
    *(uint8_t*)0x7fff001fee59 = v7926;
    *(uint8_t*)0x7fff001fee58 = v7927;
    *(uint8_t*)0x7fff001fee57 = v7882;
    *(uint8_t*)0x7fff001fee56 = v7883;
    *(uint8_t*)0x7fff001fee55 = v7884;
    *(uint8_t*)0x7fff001fee54 = v7885;
    *(uint8_t*)0x7fff001fee53 = v7886;
    *(uint8_t*)0x7fff001fee52 = v7887;
    *(uint8_t*)0x7fff001fee51 = v7888;
    *(uint128_t*)0x7fff001fee50 = v8717;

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
    *(bytes<0>*)<sym> = t601;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v8110;
    *(uint8_t*)0x7fff001feebe = v8111;
    *(uint8_t*)0x7fff001feebd = v8112;
    *(uint8_t*)0x7fff001feebc = v8113;
    *(uint8_t*)0x7fff001feebb = v8114;
    *(uint8_t*)0x7fff001feeba = v8115;
    *(uint8_t*)0x7fff001feeb9 = v8116;
    *(uint8_t*)0x7fff001feeb7 = v8099;
    *(uint8_t*)0x7fff001feeb6 = v8100;
    *(uint8_t*)0x7fff001feeb5 = v8101;
    *(uint8_t*)0x7fff001feeb4 = v8102;
    *(uint8_t*)0x7fff001feeb3 = v8103;
    *(uint8_t*)0x7fff001feeb2 = v8104;
    *(uint8_t*)0x7fff001feeb1 = v8105;
    *(uint128_t*)0x7fff001feeb0 = v8946;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t602;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v8132;
    *(uint8_t*)0x7fff001feece = v8133;
    *(uint8_t*)0x7fff001feecd = v8134;
    *(uint8_t*)0x7fff001feecc = v8135;
    *(uint8_t*)0x7fff001feecb = v8136;
    *(uint8_t*)0x7fff001feeca = v8137;
    *(uint8_t*)0x7fff001feec9 = v8138;
    *(uint8_t*)0x7fff001feec7 = v8121;
    *(uint8_t*)0x7fff001feec6 = v8122;
    *(uint8_t*)0x7fff001feec5 = v8123;
    *(uint8_t*)0x7fff001feec4 = v8124;
    *(uint8_t*)0x7fff001feec3 = v8125;
    *(uint8_t*)0x7fff001feec2 = v8126;
    *(uint8_t*)0x7fff001feec1 = v8127;
    *(uint128_t*)0x7fff001feec0 = v8985;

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
    *(bytes<0>*)<sym> = t603;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v8173;
    *(uint8_t*)0x7fff001feeee = v8174;
    *(uint8_t*)0x7fff001feeed = v8175;
    *(uint8_t*)0x7fff001feeec = v8176;
    *(uint8_t*)0x7fff001feeeb = v8177;
    *(uint8_t*)0x7fff001feeea = v8178;
    *(uint8_t*)0x7fff001feee9 = v8179;
    *(uint8_t*)0x7fff001feee7 = v8154;
    *(uint8_t*)0x7fff001feee6 = v8155;
    *(uint8_t*)0x7fff001feee5 = v8156;
    *(uint8_t*)0x7fff001feee4 = v8157;
    *(uint8_t*)0x7fff001feee3 = v8158;
    *(uint8_t*)0x7fff001feee2 = v8159;
    *(uint8_t*)0x7fff001feee1 = v8160;
    *(uint128_t*)0x7fff001feee0 = v9062;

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
    *(bytes<0>*)<sym> = t604;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v8233;
    *(uint8_t*)0x7fff001fef1e = v8234;
    *(uint8_t*)0x7fff001fef1d = v8235;
    *(uint8_t*)0x7fff001fef1c = v8236;
    *(uint8_t*)0x7fff001fef1b = v8237;
    *(uint8_t*)0x7fff001fef1a = v8238;
    *(uint8_t*)0x7fff001fef19 = v8239;
    *(uint8_t*)0x7fff001fef17 = v8214;
    *(uint8_t*)0x7fff001fef16 = v8215;
    *(uint8_t*)0x7fff001fef15 = v8216;
    *(uint8_t*)0x7fff001fef14 = v8217;
    *(uint8_t*)0x7fff001fef13 = v8218;
    *(uint8_t*)0x7fff001fef12 = v8219;
    *(uint8_t*)0x7fff001fef11 = v8220;
    *(uint128_t*)0x7fff001fef10 = v9177;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v8263;
    *(uint8_t*)0x7fff001fef2e = v8264;
    *(uint8_t*)0x7fff001fef2d = v8265;
    *(uint8_t*)0x7fff001fef2c = v8266;
    *(uint8_t*)0x7fff001fef2b = v8267;
    *(uint8_t*)0x7fff001fef2a = v8268;
    *(uint8_t*)0x7fff001fef29 = v8269;
    *(uint8_t*)0x7fff001fef27 = v8244;
    *(uint8_t*)0x7fff001fef26 = v8245;
    *(uint8_t*)0x7fff001fef25 = v8246;
    *(uint8_t*)0x7fff001fef24 = v8247;
    *(uint8_t*)0x7fff001fef23 = v8248;
    *(uint8_t*)0x7fff001fef22 = v8249;
    *(uint8_t*)0x7fff001fef21 = v8250;
    *(uint128_t*)0x7fff001fef20 = v9216;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t606;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v8274;
    *(uint8_t*)0x7fff001fef3e = v8275;
    *(uint8_t*)0x7fff001fef3d = v8276;
    *(uint8_t*)0x7fff001fef3c = v8277;
    *(uint8_t*)0x7fff001fef3b = v8278;
    *(uint8_t*)0x7fff001fef3a = v8279;
    *(uint8_t*)0x7fff001fef39 = v8280;
    *(uint8_t*)0x7fff001fef37 = v8255;
    *(uint8_t*)0x7fff001fef36 = v8256;
    *(uint8_t*)0x7fff001fef35 = v8257;
    *(uint8_t*)0x7fff001fef34 = v8258;
    *(uint8_t*)0x7fff001fef33 = v8259;
    *(uint8_t*)0x7fff001fef32 = v8260;
    *(uint8_t*)0x7fff001fef31 = v8261;
    *(uint128_t*)0x7fff001fef30 = v9255;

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

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v7672;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v9411;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t614;
    *(uint8_t*)0x7fff001feda6 = t615;
    *(uint8_t*)0x7fff001feda5 = t616;
    *(uint8_t*)0x7fff001feda4 = t617;
    *(uint8_t*)0x7fff001feda3 = t618;
    *(uint8_t*)0x7fff001feda2 = t619;
    *(uint8_t*)0x7fff001feda1 = t620;
    *(uint64_t*)0x7fff001feda0 = v9426;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t621;
    *(uint8_t*)0x7fff001fed9e = t622;
    *(uint8_t*)0x7fff001fed9d = t623;
    *(uint8_t*)0x7fff001fed9c = t624;
    *(uint8_t*)0x7fff001fed9b = t625;
    *(uint8_t*)0x7fff001fed9a = t626;
    *(uint8_t*)0x7fff001fed99 = t627;
    *(uint64_t*)0x7fff001fed98 = v9439;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t628;
    *(uint8_t*)0x7fff001fed96 = t629;
    *(uint8_t*)0x7fff001fed95 = t630;
    *(uint8_t*)0x7fff001fed94 = t631;
    *(uint8_t*)0x7fff001fed93 = t632;
    *(uint8_t*)0x7fff001fed92 = t633;
    *(uint8_t*)0x7fff001fed91 = t634;
    *(uint64_t*)0x7fff001fed90 = v9456;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t614;
    *(uint8_t*)0x7fff001feff6 = t615;
    *(uint8_t*)0x7fff001feff5 = t616;
    *(uint8_t*)0x7fff001feff4 = t617;
    *(uint8_t*)0x7fff001feff3 = t618;
    *(uint8_t*)0x7fff001feff2 = t619;
    *(uint8_t*)0x7fff001feff1 = t620;
    *(uint64_t*)0x7fff001feff0 = v9426;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t621;
    *(uint8_t*)0x7fff001fefee = t622;
    *(uint8_t*)0x7fff001fefed = t623;
    *(uint8_t*)0x7fff001fefec = t624;
    *(uint8_t*)0x7fff001fefeb = t625;
    *(uint8_t*)0x7fff001fefea = t626;
    *(uint8_t*)0x7fff001fefe9 = t627;
    *(uint64_t*)0x7fff001fefe8 = v9439;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t635;
    *(uint8_t*)0x7fff001fefe6 = t636;
    *(uint8_t*)0x7fff001fefe5 = t637;
    *(uint8_t*)0x7fff001fefe4 = t638;
    *(uint8_t*)0x7fff001fefe3 = t639;
    *(uint8_t*)0x7fff001fefe2 = t640;
    *(uint8_t*)0x7fff001fefe1 = t641;
    *(uint64_t*)0x7fff001fefe0 = v9471;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t642;
    *(uint8_t*)0x7fff001fefde = t643;
    *(uint8_t*)0x7fff001fefdd = t644;
    *(uint8_t*)0x7fff001fefdc = t645;
    *(uint8_t*)0x7fff001fefdb = t646;
    *(uint8_t*)0x7fff001fefda = t647;
    *(uint8_t*)0x7fff001fefd9 = t648;
    *(uint64_t*)0x7fff001fefd8 = v9469;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v9473;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9543;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t649;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t650;
    *(uint8_t*)0x7fff001fedb6 = t651;
    *(uint8_t*)0x7fff001fedb5 = t652;
    *(uint8_t*)0x7fff001fedb4 = t653;
    *(uint8_t*)0x7fff001fedb3 = t654;
    *(uint8_t*)0x7fff001fedb2 = t655;
    *(uint8_t*)0x7fff001fedb1 = t656;
    *(uint64_t*)0x7fff001fedb0 = v9599;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t649;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t649;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t649;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v9689;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t657;
    *(uint8_t*)0x7fff001fedd6 = t658;
    *(uint8_t*)0x7fff001fedd5 = t659;
    *(uint8_t*)0x7fff001fedd4 = t660;
    *(uint8_t*)0x7fff001fedd3 = t661;
    *(uint8_t*)0x7fff001fedd2 = t662;
    *(uint8_t*)0x7fff001fedd1 = t663;
    *(uint64_t*)0x7fff001fedd0 = v9674;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t664;
    *(uint8_t*)0x7fff001fedfe = t665;
    *(uint8_t*)0x7fff001fedfd = t666;
    *(uint8_t*)0x7fff001fedfc = t667;
    *(uint8_t*)0x7fff001fedfb = t668;
    *(uint8_t*)0x7fff001fedfa = t669;
    *(uint8_t*)0x7fff001fedf9 = t670;
    *(uint64_t*)0x7fff001fedf8 = v9652;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t671;
    *(uint8_t*)0x7fff001fee1e = t672;
    *(uint8_t*)0x7fff001fee1d = t673;
    *(uint8_t*)0x7fff001fee1c = t674;
    *(uint8_t*)0x7fff001fee1b = t675;
    *(uint8_t*)0x7fff001fee1a = t676;
    *(uint8_t*)0x7fff001fee19 = t677;
    *(uint64_t*)0x7fff001fee18 = v9654;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t678;
    *(uint8_t*)0x7fff001fee56 = t679;
    *(uint8_t*)0x7fff001fee55 = t680;
    *(uint8_t*)0x7fff001fee54 = t681;
    *(uint8_t*)0x7fff001fee53 = t682;
    *(uint8_t*)0x7fff001fee52 = t683;
    *(uint8_t*)0x7fff001fee51 = t684;
    *(uint64_t*)0x7fff001fee50 = v9656;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v9752;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t685;
    *(uint8_t*)0x7fff001feeb6 = t686;
    *(uint8_t*)0x7fff001feeb5 = t687;
    *(uint8_t*)0x7fff001feeb4 = t688;
    *(uint8_t*)0x7fff001feeb3 = t689;
    *(uint8_t*)0x7fff001feeb2 = t690;
    *(uint8_t*)0x7fff001feeb1 = t691;
    *(uint64_t*)0x7fff001feeb0 = v9658;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t692;
    *(uint8_t*)0x7fff001feebe = t693;
    *(uint8_t*)0x7fff001feebd = t694;
    *(uint8_t*)0x7fff001feebc = t695;
    *(uint8_t*)0x7fff001feebb = t696;
    *(uint8_t*)0x7fff001feeba = t697;
    *(uint8_t*)0x7fff001feeb9 = t698;
    *(uint64_t*)0x7fff001feeb8 = v9593;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t699;
    *(uint8_t*)0x7fff001fef1e = t700;
    *(uint8_t*)0x7fff001fef1d = t701;
    *(uint8_t*)0x7fff001fef1c = t702;
    *(uint8_t*)0x7fff001fef1b = t703;
    *(uint8_t*)0x7fff001fef1a = t704;
    *(uint8_t*)0x7fff001fef19 = t705;
    *(uint64_t*)0x7fff001fef18 = v9624;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t706;
    *(uint8_t*)0x7fff001fef26 = t707;
    *(uint8_t*)0x7fff001fef25 = t708;
    *(uint8_t*)0x7fff001fef24 = t709;
    *(uint8_t*)0x7fff001fef23 = t710;
    *(uint8_t*)0x7fff001fef22 = t711;
    *(uint8_t*)0x7fff001fef21 = t712;
    *(uint64_t*)0x7fff001fef20 = v9628;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t713;
    *(uint8_t*)0x7fff001fef3e = t714;
    *(uint8_t*)0x7fff001fef3d = t715;
    *(uint8_t*)0x7fff001fef3c = t716;
    *(uint8_t*)0x7fff001fef3b = t717;
    *(uint8_t*)0x7fff001fef3a = t718;
    *(uint8_t*)0x7fff001fef39 = t719;
    *(uint64_t*)0x7fff001fef38 = v9632;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t720;
    *(uint8_t*)0x7fff001fef86 = t721;
    *(uint8_t*)0x7fff001fef85 = t722;
    *(uint8_t*)0x7fff001fef84 = t723;
    *(uint8_t*)0x7fff001fef83 = t724;
    *(uint8_t*)0x7fff001fef82 = t725;
    *(uint8_t*)0x7fff001fef81 = t726;
    *(uint64_t*)0x7fff001fef80 = v9866;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t727;
    *(uint8_t*)0x7fff001fef7e = t728;
    *(uint8_t*)0x7fff001fef7d = t729;
    *(uint8_t*)0x7fff001fef7c = t730;
    *(uint8_t*)0x7fff001fef7b = t731;
    *(uint8_t*)0x7fff001fef7a = t732;
    *(uint8_t*)0x7fff001fef79 = t733;
    *(uint64_t*)0x7fff001fef78 = v9874;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t734;
    *(uint8_t*)0x7fff001fef76 = t735;
    *(uint8_t*)0x7fff001fef75 = t736;
    *(uint8_t*)0x7fff001fef74 = t737;
    *(uint8_t*)0x7fff001fef73 = t738;
    *(uint8_t*)0x7fff001fef72 = t739;
    *(uint8_t*)0x7fff001fef71 = t740;
    *(uint64_t*)0x7fff001fef70 = v9906;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t741;
    *(uint8_t*)0x7fff001fef6e = t742;
    *(uint8_t*)0x7fff001fef6d = t743;
    *(uint8_t*)0x7fff001fef6c = t744;
    *(uint8_t*)0x7fff001fef6b = t745;
    *(uint8_t*)0x7fff001fef6a = t746;
    *(uint8_t*)0x7fff001fef69 = t747;
    *(uint64_t*)0x7fff001fef68 = v9904;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0xa58138fe62a09ee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;
```
