# Devirtualized pseudocode — chain driver_1404947f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404947f3` |
| seed | `0x6af14b2b0cd67573` |
| insns_emulated | `3857` |
| expected_insns | `871` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0d0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 825 |
| raw mem_writes | 7101 |
| stmts after lifting | 2216 |
| constant-only writes before fold | 1185 |
| constant-only writes after fold  | 1185 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 575 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.95 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0d0c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3770 ^ v3768)
    t4 = (v3772 * v3768)
    t5 = (v3783 >> 0x3c)
    t6 = (v3792 >> 0x20)
    t7 = (v3794 >> (zext<64>(extract<7:0>(v3785)) & 0x3f))
    t8 = (v3810 ^ v3808)
    t9 = (v3812 * v3808)
   t10 = (v3823 >> 0x3c)
   t11 = (v3832 >> 0x20)
   t12 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t13 = (v3801 ^ v3779)
   t14 = (v3848 * v3768)
   t15 = (v3841 ^ v3819)
   t16 = (v3859 * v3808)
   t17 = (v3874 ^ v3872)
   t18 = (v3876 * v3872)
   t19 = (v3887 >> 0x3c)
   t20 = (v3896 >> 0x20)
   t21 = (v3898 >> (zext<64>(extract<7:0>(v3889)) & 0x3f))
   t22 = (v3905 ^ v3883)
   t23 = (v3912 * v3872)
   t24 = (v3919 ^ v3855)
   t25 = (v3932 ^ v3930)
   t26 = (v3945 * v3930)
   t27 = (v3956 >> 0x3c)
   t28 = (v3965 >> 0x20)
   t29 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t30 = (v3981 ^ v3923)
   t31 = (v3974 ^ v3952)
   t32 = (v3990 * v3930)
   t33 = (v3997 ^ v3855)
   t34 = (v4008 ^ v4001)
   t35 = (v3870 ^ v3855)
   t36 = (v4035 + v4017)
   t37 = (v4010 | v3983)
   t38 = concat(0x0, ((v4057 == 1) ? 0x1 : 0x0))
   t39 = (v3766 ^ v4061)
   t40 = (v4063 * v4061)
   t41 = (v4074 >> 0x3c)
   t42 = (v4085 >> 0x20)
   t43 = (v4087 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t44 = (v4094 ^ v4070)
   t45 = (v4101 * v4061)
   t46 = (v4108 ^ v3855)
   t47 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t48 = (v4146 ^ v4144)
   t49 = (v4148 * v4144)
   t50 = (v4159 >> 0x3c)
   t51 = (v4168 >> 0x20)
   t52 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t53 = zext<?>(v4312)
   t54 = (v4177 ^ v4155)
   t55 = (v4320 * v4144)
   t56 = (v4333 ^ v4331)
   t57 = (v4335 * v4331)
   t58 = (v4346 >> 0x3c)
   t59 = (v4355 >> 0x20)
   t60 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
   t61 = (v4364 ^ v4342)
   t62 = (v4371 * v4331)
   t63 = (v4378 ^ v4327)
   t64 = (v4391 ^ v4389)
   t65 = (v4393 * v4389)
   t66 = (v4404 >> 0x3c)
   t67 = (v4413 >> 0x20)
   t68 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t69 = (v4429 ^ v4382)
   t70 = (v4422 ^ v4400)
   t71 = (v4451 * v4389)
   t72 = (v4458 ^ v4327)
   t73 = (v4471 ^ v4469)
   t74 = (v4486 * v4469)
   t75 = (v4497 >> 0x3c)
   t76 = (v4506 >> 0x20)
   t77 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t78 = (v4522 ^ v4462)
   t79 = (v4515 ^ v4493)
   t80 = (v4542 * v4469)
   t81 = (v4549 ^ v4327)
   t82 = (v4560 ^ v4553)
   t83 = (v4037 * v4313)
   t84 = (v4623 - v4582)
   t85 = (v4524 | v4438)
   t86 = (v4637 | v4569)
   t87 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4655)
   t89 = (v4678 ^ v4676)
   t90 = (v4680 * v4676)
   t91 = (v4691 >> 0x3c)
   t92 = (v4700 >> 0x20)
   t93 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t94 = (v4709 ^ v4687)
   t95 = (v4716 * v4676)
   t96 = (v4723 ^ v4327)
   t97 = (v4633 + v4582)
   t98 = (v4753 - v4745)
   t99 = (v4763 + v4755)
  t100 = (v4765 * v4663)
  t101 = (v4773 + v4745)
  t102 = (v4998 - v4817)
  t103 = (v5211 - v4817)
  t104 = (v5213 - v5025)
  t105 = (v5282 + v5221)
  t106 = (v5452 + v4817)
  t107 = (v5462 - v5454)
  t108 = (v5750 * v4586)
  t109 = (v5729 - v5758)
  t110 = (v5860 - v4817)
  t111 = (v5862 - v5025)
  t112 = (v5878 - v5485)
  t113 = (v5894 + v5886)
  t114 = (v5454 + v5725)
  t115 = (v5904 + v5485)
  t116 = (v5934 | v4524)
  t117 = (v5945 - v5943)
  t118 = concat(extract<63:8>(v5886), 0x0)
  t119 = concat(extract<63:8>(v5886), 0xe4)
  t120 = concat(extract<63:8>(v5943), 0x0)
  t121 = (v5936 | v4431)
  t122 = (0x6dd3b + (v6046 + v5926))
  t123 = concat(0x0, ((v6044 == 0) ? 0x1 : 0x0))
  t124 = (v6087 + v5774)
  t125 = (v6097 | v4656)
  t126 = (v6089 * v6099)
  t127 = (v6106 + v5758)
  t128 = (v6137 - v4017)
  t129 = (v6129 + v6139)
  t130 = concat(0x0, (((v6044 == 0) ? 0x1 : 0x0) & 0xe4))
  t131 = (v6180 - v6110)
  t132 = (v6155 * v6099)
  t133 = (v6218 * v4313)
  t134 = (v6224 + v6220)
  t135 = (v6226 * v6099)
  t136 = (v6251 * v6253)
  t137 = (v6265 * v6255)
  t138 = (v6261 + v6267)
  t139 = (v6267 - v6290)
  t140 = zext<?>(v6356)
  t141 = (v6348 | v6357)
  t142 = (v6022 * v6359)
  t143 = (v6395 * v6359)
  t144 = (v6430 * v6359)
  t145 = (v6461 * v6255)
  t146 = (v6463 + v2792)
  t147 = (v6467 + v6290)
  t148 = (v6302 + v6475)
  t149 = (v6547 - v6549)
  t150 = (v6577 * v6359)
  t151 = (v6357 | v6620)
  t152 = (v6622 * v6612)
  t153 = -(v6629)
  t154 = (v6612 - v6629)
  t155 = (v6643 + v6669)
  t156 = (v6659 - v6669)
  t157 = (v6718 * v6359)
  t158 = (v6753 * v6359)
  t159 = (v6795 - v6110)
  t160 = (v6797 - v6192)
  t161 = (v6815 + v6813)
  t162 = (v6829 - v6110)
  t163 = (v6831 - v6192)
  t164 = (v6857 + v6855)
  t165 = (v6110 + v6867)
  t166 = (v6869 + v6192)
  t167 = (v6893 + v6885)
  t168 = (v6926 + v6867)
  t169 = (v6936 + v6928)
  t170 = (v6938 + v6203)
  t171 = (v6965 + v4727)
  t172 = (v6967 * v4656)
  t173 = (v6991 + v6975)
  t174 = (v7018 * v4313)
  t175 = (v6220 - v7024)
  t176 = (v7034 + v7026)
  t177 = (v7026 - v7044)
  t178 = (v7058 + v7048)
  t179 = (v7048 - v7068)
  t180 = (v7080 + v7072)
  t181 = (v7020 + v6979)
  t182 = (v7094 + v7024)
  t183 = (v7102 + v7056)
  t184 = (v7110 + v7068)
  t185 = (v7134 + v7126)
  t186 = (v7136 + v6048)
  t187 = (v7292 * v7290)
  t188 = (v7298 >> 0x20)
  t189 = (v7307 >> 0x3c)
  t190 = (v7300 >> (zext<64>(extract<7:0>(v7309)) & 0x3f))
  t191 = (v7316 ^ v7294)
  t192 = (v7323 * v7290)
  t193 = (v7330 ^ v7234)
  t194 = concat(extract<63:8>(v7228), 0x0)
  t195 = (v7345 * v7334)
  t196 = (v7351 ^ v7234)
  t197 = (v7353 ^ v7347)
  t198 = (v7367 * v7334)
  t199 = (v7373 - v7369)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v3766)
  t285 = extract<55:48>(v3766)
  t286 = extract<47:40>(v3766)
  t287 = extract<39:32>(v3766)
  t288 = extract<31:24>(v3766)
  t289 = extract<23:16>(v3766)
  t290 = extract<15:8>(v3766)
  t291 = extract<63:56>(v4017)
  t292 = extract<55:48>(v4017)
  t293 = extract<47:40>(v4017)
  t294 = extract<39:32>(v4017)
  t295 = extract<31:24>(v4017)
  t296 = extract<23:16>(v4017)
  t297 = extract<15:8>(v4017)
  t298 = (v4112 - v4119)
  t299 = extract<63:56>(v4208)
  t300 = extract<55:48>(v4208)
  t301 = extract<47:40>(v4208)
  t302 = extract<39:32>(v4208)
  t303 = extract<31:24>(v4208)
  t304 = extract<23:16>(v4208)
  t305 = extract<15:8>(v4208)
  t306 = extract<63:56>(v4236)
  t307 = extract<55:48>(v4236)
  t308 = extract<47:40>(v4236)
  t309 = extract<39:32>(v4236)
  t310 = extract<31:24>(v4236)
  t311 = extract<23:16>(v4236)
  t312 = extract<15:8>(v4236)
  t313 = extract<63:56>(v4249)
  t314 = extract<55:48>(v4249)
  t315 = extract<47:40>(v4249)
  t316 = extract<39:32>(v4249)
  t317 = extract<31:24>(v4249)
  t318 = extract<23:16>(v4249)
  t319 = extract<15:8>(v4249)
  t320 = extract<63:56>(v4262)
  t321 = extract<55:48>(v4262)
  t322 = extract<47:40>(v4262)
  t323 = extract<39:32>(v4262)
  t324 = extract<31:24>(v4262)
  t325 = extract<23:16>(v4262)
  t326 = extract<15:8>(v4262)
  t327 = extract<63:56>(v4275)
  t328 = extract<55:48>(v4275)
  t329 = extract<47:40>(v4275)
  t330 = extract<39:32>(v4275)
  t331 = extract<31:24>(v4275)
  t332 = extract<23:16>(v4275)
  t333 = extract<15:8>(v4275)
  t334 = extract<63:56>(v4288)
  t335 = extract<55:48>(v4288)
  t336 = extract<47:40>(v4288)
  t337 = extract<39:32>(v4288)
  t338 = extract<31:24>(v4288)
  t339 = extract<23:16>(v4288)
  t340 = extract<15:8>(v4288)
  t341 = (extract<31:0>(v4140) & extract<31:0>(v4059))
  t342 = extract<63:56>(v4431)
  t343 = extract<55:48>(v4431)
  t344 = extract<47:40>(v4431)
  t345 = extract<39:32>(v4431)
  t346 = extract<31:24>(v4431)
  t347 = extract<23:16>(v4431)
  t348 = extract<15:8>(v4431)
  t349 = extract<63:56>(v4142)
  t350 = extract<55:48>(v4142)
  t351 = extract<47:40>(v4142)
  t352 = extract<39:32>(v4142)
  t353 = extract<31:24>(v4142)
  t354 = extract<23:16>(v4142)
  t355 = extract<15:8>(v4142)
  t356 = extract<63:56>(v4524)
  t357 = extract<55:48>(v4524)
  t358 = extract<47:40>(v4524)
  t359 = extract<39:32>(v4524)
  t360 = extract<31:24>(v4524)
  t361 = extract<23:16>(v4524)
  t362 = extract<15:8>(v4524)
  t363 = extract<63:56>(v4562)
  t364 = extract<55:48>(v4562)
  t365 = extract<47:40>(v4562)
  t366 = extract<39:32>(v4562)
  t367 = extract<31:24>(v4562)
  t368 = extract<23:16>(v4562)
  t369 = extract<15:8>(v4562)
  t370 = extract<63:56>(v4313)
  t371 = extract<55:48>(v4313)
  t372 = extract<47:40>(v4313)
  t373 = extract<39:32>(v4313)
  t374 = extract<31:24>(v4312)
  t375 = extract<23:16>(v4312)
  t376 = extract<15:8>(v4312)
  t377 = (extract<31:0>(v4653) & 0x1)
  t378 = extract<63:56>(v4656)
  t379 = extract<55:48>(v4656)
  t380 = extract<47:40>(v4656)
  t381 = extract<39:32>(v4656)
  t382 = extract<31:24>(v4655)
  t383 = extract<23:16>(v4655)
  t384 = extract<15:8>(v4655)
  t385 = extract<63:56>(v4727)
  t386 = extract<55:48>(v4727)
  t387 = extract<47:40>(v4727)
  t388 = extract<39:32>(v4727)
  t389 = extract<31:24>(v4727)
  t390 = extract<23:16>(v4727)
  t391 = extract<15:8>(v4727)
  t392 = extract<63:56>(v5025)
  t393 = extract<55:48>(v5025)
  t394 = extract<47:40>(v5025)
  t395 = extract<39:32>(v5025)
  t396 = extract<31:24>(v5025)
  t397 = extract<23:16>(v5025)
  t398 = extract<15:8>(v5025)
  t399 = extract<63:56>(v6048)
  t400 = extract<55:48>(v6048)
  t401 = extract<47:40>(v6048)
  t402 = extract<39:32>(v6048)
  t403 = extract<31:24>(v6048)
  t404 = extract<23:16>(v6048)
  t405 = extract<15:8>(v6048)
  t406 = extract<63:56>(v6010)
  t407 = extract<55:48>(v6010)
  t408 = extract<47:40>(v6010)
  t409 = extract<39:32>(v6010)
  t410 = extract<31:24>(v6010)
  t411 = extract<23:16>(v6010)
  t412 = extract<15:8>(v6010)
  t413 = extract<63:56>(v6203)
  t414 = extract<55:48>(v6203)
  t415 = extract<47:40>(v6203)
  t416 = extract<39:32>(v6203)
  t417 = extract<31:24>(v6203)
  t418 = extract<23:16>(v6203)
  t419 = extract<15:8>(v6203)
  t420 = extract<63:56>(v6234)
  t421 = extract<55:48>(v6234)
  t422 = extract<47:40>(v6234)
  t423 = extract<39:32>(v6234)
  t424 = extract<31:24>(v6234)
  t425 = extract<23:16>(v6234)
  t426 = extract<15:8>(v6234)
  t427 = (((v6044 == 0) ? 0x1 : 0x0) & 0xe4)
  t428 = zext<?>(v6355)
  t429 = extract<63:56>(v6370)
  t430 = extract<55:48>(v6370)
  t431 = extract<47:40>(v6370)
  t432 = extract<39:32>(v6370)
  t433 = extract<31:24>(v6370)
  t434 = extract<23:16>(v6370)
  t435 = extract<15:8>(v6370)
  t436 = extract<63:56>(v6407)
  t437 = extract<55:48>(v6407)
  t438 = extract<47:40>(v6407)
  t439 = extract<39:32>(v6407)
  t440 = extract<31:24>(v6407)
  t441 = extract<23:16>(v6407)
  t442 = extract<15:8>(v6407)
  t443 = extract<63:56>(v6442)
  t444 = extract<55:48>(v6442)
  t445 = extract<47:40>(v6442)
  t446 = extract<39:32>(v6442)
  t447 = extract<31:24>(v6442)
  t448 = extract<23:16>(v6442)
  t449 = extract<15:8>(v6442)
  t450 = extract<63:56>(v6483)
  t451 = extract<55:48>(v6483)
  t452 = extract<47:40>(v6483)
  t453 = extract<39:32>(v6483)
  t454 = extract<31:24>(v6483)
  t455 = extract<23:16>(v6483)
  t456 = extract<15:8>(v6483)
  t457 = extract<63:56>(v6589)
  t458 = extract<55:48>(v6589)
  t459 = extract<47:40>(v6589)
  t460 = extract<39:32>(v6589)
  t461 = extract<31:24>(v6589)
  t462 = extract<23:16>(v6589)
  t463 = extract<15:8>(v6589)
  t464 = extract<63:56>(v6695)
  t465 = extract<55:48>(v6695)
  t466 = extract<47:40>(v6695)
  t467 = extract<39:32>(v6695)
  t468 = extract<31:24>(v6695)
  t469 = extract<23:16>(v6695)
  t470 = extract<15:8>(v6695)
  t471 = extract<63:56>(v6730)
  t472 = extract<55:48>(v6730)
  t473 = extract<47:40>(v6730)
  t474 = extract<39:32>(v6730)
  t475 = extract<31:24>(v6730)
  t476 = extract<23:16>(v6730)
  t477 = extract<15:8>(v6730)
  t478 = extract<63:56>(v6765)
  t479 = extract<55:48>(v6765)
  t480 = extract<47:40>(v6765)
  t481 = extract<39:32>(v6765)
  t482 = extract<31:24>(v6765)
  t483 = extract<23:16>(v6765)
  t484 = extract<15:8>(v6765)
  t485 = extract<63:56>(v6571)
  t486 = extract<55:48>(v6571)
  t487 = extract<47:40>(v6571)
  t488 = extract<39:32>(v6571)
  t489 = extract<31:24>(v6571)
  t490 = extract<23:16>(v6571)
  t491 = extract<15:8>(v6571)
  t492 = extract<63:56>(v6907)
  t493 = extract<55:48>(v6907)
  t494 = extract<47:40>(v6907)
  t495 = extract<39:32>(v6907)
  t496 = extract<31:24>(v6907)
  t497 = extract<23:16>(v6907)
  t498 = extract<15:8>(v6907)
  t499 = extract<63:56>(v6946)
  t500 = extract<55:48>(v6946)
  t501 = extract<47:40>(v6946)
  t502 = extract<39:32>(v6946)
  t503 = extract<31:24>(v6946)
  t504 = extract<23:16>(v6946)
  t505 = extract<15:8>(v6946)
  t506 = extract<63:56>(v6999)
  t507 = extract<55:48>(v6999)
  t508 = extract<47:40>(v6999)
  t509 = extract<39:32>(v6999)
  t510 = extract<31:24>(v6999)
  t511 = extract<23:16>(v6999)
  t512 = extract<15:8>(v6999)
  t513 = extract<63:56>(v7198)
  t514 = extract<55:48>(v7198)
  t515 = extract<47:40>(v7198)
  t516 = extract<39:32>(v7198)
  t517 = extract<31:24>(v7198)
  t518 = extract<23:16>(v7198)
  t519 = extract<15:8>(v7198)
  t520 = extract<63:56>(v7228)
  t521 = extract<55:48>(v7228)
  t522 = extract<47:40>(v7228)
  t523 = extract<39:32>(v7228)
  t524 = extract<31:24>(v7228)
  t525 = extract<23:16>(v7228)
  t526 = extract<15:8>(v7228)
  t527 = extract<7:0>(v7369)
  t528 = (0x2 * extract<7:0>(v7369))
  t529 = (0x3 * extract<7:0>(v7369))
  t530 = (0x4 * extract<7:0>(v7369))
  t531 = (0x5 * extract<7:0>(v7369))
  t532 = (0x6 * extract<7:0>(v7369))
  t533 = (0x7 * extract<7:0>(v7369))
  t534 = (0x8 * extract<7:0>(v7369))
  t535 = (0x9 * extract<7:0>(v7369))
  t536 = (0xa * extract<7:0>(v7369))
  t537 = (0xb * extract<7:0>(v7369))
  t538 = (0xc * extract<7:0>(v7369))
  t539 = (0xd * extract<7:0>(v7369))
  t540 = (0xe * extract<7:0>(v7369))
  t541 = (0xf * extract<7:0>(v7369))
  t542 = (0x10 * extract<7:0>(v7369))
  t543 = (0x11 * extract<7:0>(v7369))
  t544 = (0x12 * extract<7:0>(v7369))
  t545 = (0x13 * extract<7:0>(v7369))
  t546 = (0x14 * extract<7:0>(v7369))
  t547 = (0x15 * extract<7:0>(v7369))
  t548 = (0x16 * extract<7:0>(v7369))
  t549 = (0x17 * extract<7:0>(v7369))
  t550 = (0x18 * extract<7:0>(v7369))
  t551 = (0x19 * extract<7:0>(v7369))
  t552 = (0x1a * extract<7:0>(v7369))
  t553 = (0x1b * extract<7:0>(v7369))
  t554 = (0x1c * extract<7:0>(v7369))
  t555 = (0x1d * extract<7:0>(v7369))
  t556 = (0x1e * extract<7:0>(v7369))
  t557 = (0x1f * extract<7:0>(v7369))
  t558 = (0x20 * extract<7:0>(v7369))
  t559 = (0x21 * extract<7:0>(v7369))
  t560 = (0x22 * extract<7:0>(v7369))
  t561 = (0x23 * extract<7:0>(v7369))
  t562 = (0x24 * extract<7:0>(v7369))
  t563 = (0x25 * extract<7:0>(v7369))
  t564 = (0x26 * extract<7:0>(v7369))
  t565 = (0x27 * extract<7:0>(v7369))
  t566 = (0x28 * extract<7:0>(v7369))
  t567 = (0x29 * extract<7:0>(v7369))
  t568 = (0x2a * extract<7:0>(v7369))
  t569 = (0x2b * extract<7:0>(v7369))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f2666: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14081c6a5: mov rbp, rsp
    rbp = v2770;

    // 0x14081c6af: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14081c6b7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14081c6e6: mov r9, rcx
    r9 = v2811;

    // 0x14081c6f6: mov rdx, rcx
    rdx = v2811;

    // 0x14081c744: setb bl
    rbx = t1;

    // 0x14081c74d: or bl, al
    rbx = t2;

    // 0x14081c756: mov r8, rdi
    r8 = v2952;

    // 0x14081c75f: imul r8, rbx
    r8 = v2956;

    // 0x14081c7c6: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14081c7f9: imul r15, rax
    r15 = v3095;

    // 0x14081c800: imul rsi, rax
    rsi = v3038;

    // 0x14081c821: mov r14, rdi
    r14 = v2952;

    // 0x14081c827: imul r14, rbx
    r14 = v3194;

    // 0x14081c84f: mov r14, rdi
    r14 = v2952;

    // 0x14081c855: imul r14, rbx
    r14 = v3273;

    // 0x14081c87a: mov r14, rdi
    r14 = v2952;

    // 0x14081c880: imul r14, rbx
    r14 = v3350;

    // 0x14081c8a5: mov r14, rdi
    r14 = v2952;

    // 0x14081c8ab: imul r14, rbx
    r14 = v3427;

    // 0x14081c8d3: mov r14, rdi
    r14 = v2952;

    // 0x14081c8d9: imul r14, rbx
    r14 = v3506;

    // 0x14081c904: mov r14, rdi
    r14 = v2952;

    // 0x14081c90a: imul r14, rbx
    r14 = v3585;

    // 0x14081c942: mov r11, rdi
    r11 = v2952;

    // 0x14081c948: imul r11, rbx
    r11 = v3679;

    // 0x14081c967: imul rdi, rbx
    rdi = v3743;

    // 0x14081c972: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14081c981: mov rbx, rdx
    rbx = v3766;

    // 0x14081c984: xor rbx, r9
    rbx = t3;

    // 0x14081c987: imul rbx, r9
    rbx = t4;

    // 0x14081c98b: mov rcx, rbx
    rcx = v3779;

    // 0x14081c98e: shr rcx, 0x3c
    rcx = t5;

    // 0x14081c992: mov r11, rbx
    r11 = v3779;

    // 0x14081c995: shr r11, 0x20
    r11 = t6;

    // 0x14081c999: shr r11, cl
    r11 = t7;

    // 0x14081c9a6: mov rax, rdx
    rax = v3766;

    // 0x14081c9a9: xor rax, r14
    rax = t8;

    // 0x14081c9ac: imul rax, r14
    rax = t9;

    // 0x14081c9b0: mov rcx, rax
    rcx = v3819;

    // 0x14081c9b3: shr rcx, 0x3c
    rcx = t10;

    // 0x14081c9b7: mov r15, rax
    r15 = v3819;

    // 0x14081c9ba: shr r15, 0x20
    r15 = t11;

    // 0x14081c9be: shr r15, cl
    r15 = t12;

    // 0x14081c9c1: xor r11, rbx
    r11 = t13;

    // 0x14081c9c4: imul r11, r9
    r11 = t14;

    // 0x14081c9c8: xor r15, rax
    r15 = t15;

    // 0x14081c9cb: imul r15, r14
    r15 = t16;

    // 0x14081c9cf: mov rax, r15
    rax = v3866;

    // 0x14081c9dc: mov r14, rdx
    r14 = v3766;

    // 0x14081c9df: xor r14, rbx
    r14 = t17;

    // 0x14081c9e2: imul r14, rbx
    r14 = t18;

    // 0x14081c9e6: mov rcx, r14
    rcx = v3883;

    // 0x14081c9e9: shr rcx, 0x3c
    rcx = t19;

    // 0x14081c9ed: mov r9, r14
    r9 = v3883;

    // 0x14081c9f0: shr r9, 0x20
    r9 = t20;

    // 0x14081c9f4: shr r9, cl
    r9 = t21;

    // 0x14081c9f7: xor r9, r14
    r9 = t22;

    // 0x14081c9fa: imul r9, rbx
    r9 = t23;

    // 0x14081c9fe: xor r9, r11
    r9 = t24;

    // 0x14081ca0b: mov r14, rdx
    r14 = v3766;

    // 0x14081ca15: xor r14, rbx
    r14 = t25;

    // 0x14081ca18: imul r14, rbx
    r14 = t26;

    // 0x14081ca1c: mov rcx, r14
    rcx = v3952;

    // 0x14081ca1f: shr rcx, 0x3c
    rcx = t27;

    // 0x14081ca23: mov r15, r14
    r15 = v3952;

    // 0x14081ca26: shr r15, 0x20
    r15 = t28;

    // 0x14081ca2a: shr r15, cl
    r15 = t29;

    // 0x14081ca37: xor rcx, r9
    rcx = t30;

    // 0x14081ca3a: xor r15, r14
    r15 = t31;

    // 0x14081ca3d: imul r15, rbx
    r15 = t32;

    // 0x14081ca41: xor r15, r11
    r15 = t33;

    // 0x14081ca4e: xor r14, r15
    r14 = t34;

    // 0x14081ca51: xor rax, r11
    rax = t35;

    // 0x14081ca65: add r9, rax
    r9 = t36;

    // 0x14081ca6a: or r14, rcx
    r14 = t37;

    // 0x14081ca6d: sete bl
    rbx = t38;

    // 0x14081ca7a: xor rdx, r14
    rdx = t39;

    // 0x14081ca7d: imul rdx, r14
    rdx = t40;

    // 0x14081ca81: mov rcx, rdx
    rcx = v4070;

    // 0x14081ca84: shr rcx, 0x3c
    rcx = t41;

    // 0x14081ca88: mov rax, r12
    rax = v2673;

    // 0x14081ca8b: mov r12, rdx
    r12 = v4070;

    // 0x14081ca8e: shr r12, 0x20
    r12 = t42;

    // 0x14081ca92: shr r12, cl
    r12 = t43;

    // 0x14081ca95: xor r12, rdx
    r12 = t44;

    // 0x14081ca98: imul r12, r14
    r12 = t45;

    // 0x14081ca9c: xor r12, r11
    r12 = t46;

    // 0x14081cab2: sete dl
    rdx = t47;

    // 0x14081cab5: mov r15, rdx
    r15 = v4138;

    // 0x14081cab8: mov r13, qword ptr [rax + 0x88]
    r13 = v2058;

    // 0x14081cac9: mov r14, r13
    r14 = v4142;

    // 0x14081cacc: xor r14, r11
    r14 = t48;

    // 0x14081cacf: imul r14, r11
    r14 = t49;

    // 0x14081cad3: mov rcx, r14
    rcx = v4155;

    // 0x14081cad6: shr rcx, 0x3c
    rcx = t50;

    // 0x14081cada: mov rdx, r14
    rdx = v4155;

    // 0x14081cadd: shr rdx, 0x20
    rdx = t51;

    // 0x14081cae1: shr rdx, cl
    rdx = t52;

    // 0x14081caeb: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14081caf5: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14081cb0b: mov r12, qword ptr [rax + 0xf0]
    r12 = v2406;

    // 0x14081cb12: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x14081cb20: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x14081cb2e: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14081cb3c: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14081cb4a: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14081cb5c: and r15d, ebx
    r15 = t53;

    // 0x14081cb5f: xor rdx, r14
    rdx = t54;

    // 0x14081cb62: imul rdx, r11
    rdx = t55;

    // 0x14081cb70: mov r10, r13
    r10 = v4142;

    // 0x14081cb73: xor r10, rsi
    r10 = t56;

    // 0x14081cb76: imul r10, rsi
    r10 = t57;

    // 0x14081cb7a: mov rcx, r10
    rcx = v4342;

    // 0x14081cb7d: shr rcx, 0x3c
    rcx = t58;

    // 0x14081cb81: mov rdi, r10
    rdi = v4342;

    // 0x14081cb84: shr rdi, 0x20
    rdi = t59;

    // 0x14081cb88: shr rdi, cl
    rdi = t60;

    // 0x14081cb8b: xor rdi, r10
    rdi = t61;

    // 0x14081cb8e: imul rdi, rsi
    rdi = t62;

    // 0x14081cb92: xor rdi, rdx
    rdi = t63;

    // 0x14081cb9f: mov r11, r13
    r11 = v4142;

    // 0x14081cba2: xor r11, r10
    r11 = t64;

    // 0x14081cba5: imul r11, r10
    r11 = t65;

    // 0x14081cba9: mov rcx, r11
    rcx = v4400;

    // 0x14081cbac: shr rcx, 0x3c
    rcx = t66;

    // 0x14081cbb0: mov rsi, r11
    rsi = v4400;

    // 0x14081cbb3: shr rsi, 0x20
    rsi = t67;

    // 0x14081cbb7: shr rsi, cl
    rsi = t68;

    // 0x14081cbc4: xor rax, rdi
    rax = t69;

    // 0x14081cbc7: mov r14, rax
    r14 = v4431;

    // 0x14081cbd1: xor rsi, r11
    rsi = t70;

    // 0x14081cbd4: imul rsi, r10
    rsi = t71;

    // 0x14081cbd8: xor rsi, rdx
    rsi = t72;

    // 0x14081cbe5: mov r10, r13
    r10 = v4142;

    // 0x14081cbe8: mov r8, r13
    r8 = v4142;

    // 0x14081cbf2: xor r10, rdi
    r10 = t73;

    // 0x14081cbf5: imul r10, rdi
    r10 = t74;

    // 0x14081cbf9: mov rcx, r10
    rcx = v4493;

    // 0x14081cbfc: shr rcx, 0x3c
    rcx = t75;

    // 0x14081cc00: mov r11, r10
    r11 = v4493;

    // 0x14081cc03: shr r11, 0x20
    r11 = t76;

    // 0x14081cc07: shr r11, cl
    r11 = t77;

    // 0x14081cc14: xor rcx, rsi
    rcx = t78;

    // 0x14081cc1e: xor r11, r10
    r11 = t79;

    // 0x14081cc21: imul r11, rdi
    r11 = t80;

    // 0x14081cc25: xor r11, rdx
    r11 = t81;

    // 0x14081cc32: xor rax, r11
    rax = t82;

    // 0x14081cc35: mov r10, rax
    r10 = v4562;

    // 0x14081cc3f: imul r9, r15
    r9 = t83;

    // 0x14081cc43: mov r13, r15
    r13 = v4313;

    // 0x14081cc4d: mov r15, qword ptr [rbp - 0x18]
    r15 = v2794;

    // 0x14081cc6a: sub rsi, r9
    rsi = t84;

    // 0x14081cc6d: imul rsi, rax
    rsi = v4625;

    // 0x14081cc71: or rcx, r14
    rcx = t85;

    // 0x14081cc74: or rcx, r10
    rcx = t86;

    // 0x14081cc7c: sete al
    rax = t87;

    // 0x14081cc7f: and eax, edi
    rax = t88;

    // 0x14081cc81: mov r10, rax
    r10 = v4656;

    // 0x14081cc92: mov rdi, r8
    rdi = v4473;

    // 0x14081cc95: xor rdi, rax
    rdi = t89;

    // 0x14081cc98: imul rdi, rax
    rdi = t90;

    // 0x14081cc9c: mov rcx, rdi
    rcx = v4687;

    // 0x14081cc9f: shr rcx, 0x3c
    rcx = t91;

    // 0x14081cca3: mov r11, rdi
    r11 = v4687;

    // 0x14081cca6: shr r11, 0x20
    r11 = t92;

    // 0x14081ccaa: shr r11, cl
    r11 = t93;

    // 0x14081ccad: xor r11, rdi
    r11 = t94;

    // 0x14081ccb0: imul r11, rax
    r11 = t95;

    // 0x14081ccb4: xor r11, rdx
    r11 = t96;

    // 0x14081ccbe: add rsi, r9
    rsi = t97;

    // 0x14081ccc1: mov rax, r11
    rax = v4727;

    // 0x14081ccc4: sub rax, rsi
    rax = t98;

    // 0x14081ccd1: add r14, rax
    r14 = t99;

    // 0x14081ccd4: imul r14, r10
    r14 = t100;

    // 0x14081cce2: mov rdi, r12
    rdi = v4234;

    // 0x14081cce5: xor rdi, rdx
    rdi = v4777;

    // 0x14081ccec: mov rcx, rdi
    rcx = v4788;

    // 0x14081ccf3: mov rax, rdi
    rax = v4788;

    // 0x14081ccfd: add r14, rsi
    r14 = t101;

    // 0x14081cd11: mov rsi, r12
    rsi = v4234;

    // 0x14081cd14: xor rsi, rdx
    rsi = v4836;

    // 0x14081cd1b: mov rcx, rsi
    rcx = v4847;

    // 0x14081cd22: mov rdi, rsi
    rdi = v4847;

    // 0x14081cd4d: mov rdi, r12
    rdi = v4234;

    // 0x14081cd50: xor rdi, rsi
    rdi = v4903;

    // 0x14081cd57: mov rcx, rdi
    rcx = v4914;

    // 0x14081cd5e: mov r10, rdi
    r10 = v4914;

    // 0x14081cd7f: mov r8, r15
    r8 = v4599;

    // 0x14081cd8e: mov r9, r15
    r9 = v4599;

    // 0x14081cda2: sub rdi, r14
    rdi = t102;

    // 0x14081cdaf: imul rdi, rsi
    rdi = v5000;

    // 0x14081cdb3: mov rbx, rdi
    rbx = v5021;

    // 0x14081cdc6: mov rdi, r12
    rdi = v4234;

    // 0x14081cdc9: xor rdi, rsi
    rdi = v5036;

    // 0x14081cdd0: mov rcx, rdi
    rcx = v5047;

    // 0x14081cdd7: mov r10, rdi
    r10 = v5047;

    // 0x14081ce01: mov r8, rsi
    r8 = v5118;

    // 0x14081ce0e: mov rdi, r12
    rdi = v4234;

    // 0x14081ce11: xor rdi, rsi
    rdi = v5122;

    // 0x14081ce18: mov rcx, rdi
    rcx = v5133;

    // 0x14081ce1f: mov r10, rdi
    r10 = v5133;

    // 0x14081ce44: mov rdx, r10
    rdx = v5193;

    // 0x14081ce47: sub rdx, r14
    rdx = t103;

    // 0x14081ce4a: sub rdx, rbx
    rdx = t104;

    // 0x14081ce4d: mov r15, rbx
    r15 = v5025;

    // 0x14081ce61: mov r10, r12
    r10 = v4234;

    // 0x14081ce64: xor r10, rsi
    r10 = v5242;

    // 0x14081ce6b: mov rcx, r10
    rcx = v5253;

    // 0x14081ce72: mov rax, r10
    rax = v5253;

    // 0x14081ce86: add rdi, rdx
    rdi = t105;

    // 0x14081ce9a: mov rsi, r12
    rsi = v4234;

    // 0x14081ce9d: xor rsi, rdx
    rsi = v5303;

    // 0x14081cea4: mov rcx, rsi
    rcx = v5314;

    // 0x14081ceab: mov r11, rsi
    r11 = v5314;

    // 0x14081ced6: mov rsi, r12
    rsi = v4234;

    // 0x14081ced9: xor rsi, rdx
    rsi = v5370;

    // 0x14081cee0: mov rcx, rsi
    rcx = v5381;

    // 0x14081cee7: mov r11, rsi
    r11 = v5381;

    // 0x14081cf0f: mov r8, qword ptr [rbp - 0x68]
    r8 = v3001;

    // 0x14081cf16: lea rdx, [r15 + rdi]
    rdx = v5229;

    // 0x14081cf1a: add rdx, r14
    rdx = t106;

    // 0x14081cf27: sub rsi, rdx
    rsi = t107;

    // 0x14081cf35: imul rsi, r11
    rsi = v5464;

    // 0x14081cf49: mov r11, r12
    r11 = v4234;

    // 0x14081cf4c: mov r9, r12
    r9 = v4234;

    // 0x14081cf56: xor r11, r10
    r11 = v5498;

    // 0x14081cf5d: mov rcx, r11
    rcx = v5522;

    // 0x14081cf64: mov r15, r11
    r15 = v5522;

    // 0x14081cf8b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3174;

    // 0x14081cf8f: mov r8, qword ptr [rbp - 0x80]
    r8 = v3202;

    // 0x14081cf9b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3253;

    // 0x14081cf9f: mov r8, qword ptr [rbp - 0x70]
    r8 = v3281;

    // 0x14081cfab: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3330;

    // 0x14081cfaf: mov r8, qword ptr [rbp - 0x58]
    r8 = v3358;

    // 0x14081cfbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3407;

    // 0x14081cfbf: mov r8, qword ptr [rbp - 0x48]
    r8 = v3435;

    // 0x14081cfcb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3486;

    // 0x14081cfcf: mov r8, qword ptr [rbp - 0x30]
    r8 = v3514;

    // 0x14081cfdb: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3565;

    // 0x14081cfe2: mov r8, qword ptr [rbp - 0x130]
    r8 = v3593;

    // 0x14081cff1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3644;

    // 0x14081cff8: mov r8, qword ptr [rbp - 0x110]
    r8 = v3687;

    // 0x14081d00f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4195;

    // 0x14081d016: mov r15, r12
    r15 = v5725;

    // 0x14081d02d: imul r10, r13
    r10 = t108;

    // 0x14081d031: sub r15, r10
    r15 = t109;

    // 0x14081d034: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3725;

    // 0x14081d038: mov r8, qword ptr [rbp - 0x140]
    r8 = v3751;

    // 0x14081d03f: add r15, qword ptr [r8 + rcx]
    r15 = v5762;

    // 0x14081d04d: xor r9, r11
    r9 = v5782;

    // 0x14081d054: mov rcx, r9
    rcx = v5791;

    // 0x14081d05b: mov r8, r9
    r8 = v5791;

    // 0x14081d062: shr r8, cl
    r8 = v5806;

    // 0x14081d068: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5712;

    // 0x14081d07c: mov rax, r8
    rax = v5842;

    // 0x14081d07f: sub rax, r14
    rax = t110;

    // 0x14081d082: sub rax, qword ptr [rbp - 0xd8]
    rax = t111;

    // 0x14081d089: sub rax, rdi
    rax = v5870;

    // 0x14081d08c: sub rax, rsi
    rax = t112;

    // 0x14081d099: add rcx, rax
    rcx = t113;

    // 0x14081d09c: add rdx, r12
    rdx = t114;

    // 0x14081d09f: add rdx, rsi
    rdx = t115;

    // 0x14081d0a6: mov r8, rbx
    r8 = v5824;

    // 0x14081d0a9: add rdx, rcx
    rdx = v5912;

    // 0x14081d0ac: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4562;

    // 0x14081d0b3: or rdi, qword ptr [rbp - 0xe8]
    rdi = t116;

    // 0x14081d0ba: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4262;

    // 0x14081d0c1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4208;

    // 0x14081d0c8: sub rsi, rcx
    rsi = t117;

    // 0x14081d0cb: mov al, byte ptr [rbp - 0x88]
    rax = t118;

    // 0x14081d0d4: or al, bl
    rax = t119;

    // 0x14081d0dc: or rax, r8
    rax = v5924;

    // 0x14081d0e3: mov r14, r8
    r14 = v5924;

    // 0x14081d0ee: add rsi, rcx
    rsi = v5943;

    // 0x14081d0f1: mov r11, qword ptr [rbp - 0x100]
    r11 = v4221;

    // 0x14081d0f8: mov r9, qword ptr [rbp - 0x30]
    r9 = v5665;

    // 0x14081d0fc: sub r11, r9
    r11 = v6018;

    // 0x14081d0ff: mov cl, byte ptr [rbp - 0x90]
    rcx = t120;

    // 0x14081d107: or rdi, qword ptr [rbp - 0xf0]
    rdi = t121;

    // 0x14081d118: lea rdx, [rax + rdx + 0x6dd3b]
    rdx = t122;

    // 0x14081d127: mov rax, qword ptr [rbp - 0xc0]
    rax = v4083;

    // 0x14081d135: setne r8b
    r8 = t123;

    // 0x14081d143: add r13, r15
    r13 = t124;

    // 0x14081d146: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4605;

    // 0x14081d14d: or rdx, qword ptr [rbp - 0x28]
    rdx = t125;

    // 0x14081d151: imul r13, rdx
    r13 = t126;

    // 0x14081d155: add r13, r10
    r13 = t127;

    // 0x14081d173: mov rax, qword ptr [rbp - 0x38]
    rax = v5729;

    // 0x14081d177: sub rax, qword ptr [rbp - 0xc8]
    rax = t128;

    // 0x14081d17e: add rdi, rax
    rdi = t129;

    // 0x14081d181: mov r15, rdi
    r15 = v6147;

    // 0x14081d184: or r8b, cl
    r8 = t123;

    // 0x14081d187: and r8b, bl
    r8 = t130;

    // 0x14081d18a: mov r10, r14
    r10 = v5993;

    // 0x14081d18d: or r10, qword ptr [rbp - 0xb0]
    r10 = v5472;

    // 0x14081d19e: sub r14, r13
    r14 = t131;

    // 0x14081d1a1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5008;

    // 0x14081d1a8: imul r14, rdi
    r14 = v6182;

    // 0x14081d1ac: or rdi, qword ptr [rbp - 0x20]
    rdi = v6190;

    // 0x14081d1b0: imul r15, rdx
    r15 = t132;

    // 0x14081d1c2: imul rbx, qword ptr [rbp - 0xa0]
    rbx = t133;

    // 0x14081d1d4: add rax, rbx
    rax = t134;

    // 0x14081d1d7: imul rax, rdx
    rax = t135;

    // 0x14081d1e2: mov r15, rdx
    r15 = v6099;

    // 0x14081d1e5: mov r12, rdx
    r12 = v6099;

    // 0x14081d1e8: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x14081d1ef: imul r12, rax
    r12 = t136;

    // 0x14081d20b: imul rcx, r12
    rcx = t137;

    // 0x14081d20f: add rsi, rcx
    rsi = t138;

    // 0x14081d216: imul rsi, rdi
    rsi = v6271;

    // 0x14081d21a: sub rcx, rsi
    rcx = t139;

    // 0x14081d21d: imul rcx, r10
    rcx = v6294;

    // 0x14081d221: mov rax, qword ptr [rbp - 0x98]
    rax = v4234;

    // 0x14081d248: add rdx, rax
    rdx = v6320;

    // 0x14081d24f: sub rax, rdx
    rax = v6320;

    // 0x14081d259: movzx edi, r8b
    rdi = t140;

    // 0x14081d25d: or r10, rdi
    r10 = t141;

    // 0x14081d260: imul r11, r10
    r11 = t142;

    // 0x14081d264: add r11, r9
    r11 = v6366;

    // 0x14081d267: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4083;

    // 0x14081d272: mov r11, qword ptr [rbp - 0x178]
    r11 = v3766;

    // 0x14081d279: mov r9, qword ptr [rbp - 0x58]
    r9 = v5699;

    // 0x14081d27d: sub r11, r9
    r11 = v6391;

    // 0x14081d280: imul r11, r10
    r11 = t143;

    // 0x14081d284: add r11, r9
    r11 = v6403;

    // 0x14081d28b: mov r11, qword ptr [rbp - 0x148]
    r11 = v4142;

    // 0x14081d292: mov r9, qword ptr [rbp - 0x60]
    r9 = v5648;

    // 0x14081d296: sub r11, r9
    r11 = v6426;

    // 0x14081d299: imul r11, r10
    r11 = t144;

    // 0x14081d29d: add r11, r9
    r11 = v6438;

    // 0x14081d2b1: imul r11, r12
    r11 = t145;

    // 0x14081d2b5: add r11, qword ptr [rbp - 0xd0]
    r11 = t146;

    // 0x14081d2bc: add r11, rsi
    r11 = t147;

    // 0x14081d2bf: add rcx, r11
    rcx = t148;

    // 0x14081d2c2: mov r12, r8
    r12 = v6378;

    // 0x14081d2da: mov r8, qword ptr [rbp - 0x98]
    r8 = v4234;

    // 0x14081d2e1: add rcx, r8
    rcx = v6510;

    // 0x14081d2e4: add rcx, rdx
    rcx = v6332;

    // 0x14081d2e7: add rax, rcx
    rax = v6520;

    // 0x14081d2f2: mov rax, qword ptr [rbp - 0x158]
    rax = v4288;

    // 0x14081d2f9: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4236;

    // 0x14081d300: sub rax, rcx
    rax = t149;

    // 0x14081d308: add rax, rcx
    rax = v6549;

    // 0x14081d30b: mov rdx, rax
    rdx = v6563;

    // 0x14081d30e: mov rax, rcx
    rax = v6549;

    // 0x14081d311: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5682;

    // 0x14081d315: sub rax, rcx
    rax = v6573;

    // 0x14081d318: imul rax, r10
    rax = t150;

    // 0x14081d31c: add rax, rcx
    rax = v6585;

    // 0x14081d327: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4249;

    // 0x14081d32e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5614;

    // 0x14081d332: sub rsi, rcx
    rsi = v6608;

    // 0x14081d335: mov r9, qword ptr [rbp - 0x40]
    r9 = v6196;

    // 0x14081d339: or rdi, r9
    rdi = t151;

    // 0x14081d33c: imul rdi, rsi
    rdi = t152;

    // 0x14081d343: sub rax, rcx
    rax = v6633;

    // 0x14081d346: add rcx, rdi
    rcx = v6629;

    // 0x14081d349: sub rax, rdi
    rax = t153;

    // 0x14081d34c: sub rsi, rdi
    rsi = t154;

    // 0x14081d34f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5472;

    // 0x14081d356: imul rax, rdi
    rax = v6651;

    // 0x14081d35a: add rcx, rax
    rcx = t155;

    // 0x14081d35d: sub rsi, rax
    rsi = t156;

    // 0x14081d360: mov r8, qword ptr [rbp - 0x10]
    r8 = v5924;

    // 0x14081d368: add rsi, rcx
    rsi = v6673;

    // 0x14081d373: mov rax, qword ptr [rbp - 0xb8]
    rax = v4262;

    // 0x14081d37a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5597;

    // 0x14081d37e: sub rax, rcx
    rax = v6714;

    // 0x14081d381: imul rax, r10
    rax = t157;

    // 0x14081d385: add rax, rcx
    rax = v6726;

    // 0x14081d390: mov rax, qword ptr [rbp - 0x170]
    rax = v4275;

    // 0x14081d397: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5631;

    // 0x14081d39b: sub rax, rcx
    rax = v6749;

    // 0x14081d39e: imul rax, r10
    rax = t158;

    // 0x14081d3a2: add rax, rcx
    rax = v6761;

    // 0x14081d3b5: mov rax, qword ptr [rbp - 0x120]
    rax = v5193;

    // 0x14081d3bc: sub rax, r13
    rax = t159;

    // 0x14081d3bf: sub rax, r14
    rax = t160;

    // 0x14081d3c2: mov rcx, rax
    rcx = v6805;

    // 0x14081d3cf: add rax, rcx
    rax = t161;

    // 0x14081d3d7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5842;

    // 0x14081d3db: sub rcx, r13
    rcx = t162;

    // 0x14081d3de: sub rcx, r14
    rcx = t163;

    // 0x14081d3e1: sub rcx, rax
    rcx = v6839;

    // 0x14081d3e4: mov rdx, rcx
    rdx = v6847;

    // 0x14081d3f1: add rcx, rdx
    rcx = t164;

    // 0x14081d3f4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4195;

    // 0x14081d3fb: add r13, rdx
    r13 = t165;

    // 0x14081d3fe: add r13, r14
    r13 = t166;

    // 0x14081d401: add r13, rax
    r13 = v6877;

    // 0x14081d40e: add rax, r13
    rax = t167;

    // 0x14081d415: add rax, rcx
    rax = v6895;

    // 0x14081d420: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4017;

    // 0x14081d427: add rcx, rdx
    rcx = t168;

    // 0x14081d434: add rax, rcx
    rax = t169;

    // 0x14081d437: add rax, qword ptr [rbp - 0x18]
    rax = t170;

    // 0x14081d44d: add rax, qword ptr [rbp - 0x150]
    rax = t171;

    // 0x14081d454: imul rax, qword ptr [rbp - 0x28]
    rax = t172;

    // 0x14081d459: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3064;

    // 0x14081d470: add rcx, rax
    rcx = t173;

    // 0x14081d485: imul rax, qword ptr [rbp - 0xa0]
    rax = t174;

    // 0x14081d48d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6234;

    // 0x14081d494: sub rbx, r10
    rbx = t175;

    // 0x14081d4a1: add rcx, rbx
    rcx = t176;

    // 0x14081d4a4: imul rcx, r9
    rcx = v7036;

    // 0x14081d4a8: sub rbx, rcx
    rbx = t177;

    // 0x14081d4ab: mov r9, rcx
    r9 = v7044;

    // 0x14081d4b8: add rcx, rbx
    rcx = t178;

    // 0x14081d4bb: imul rcx, rdi
    rcx = v7060;

    // 0x14081d4bf: sub rbx, rcx
    rbx = t179;

    // 0x14081d4cc: add rdx, rbx
    rdx = t180;

    // 0x14081d4d3: add rax, rsi
    rax = t181;

    // 0x14081d4d6: add rax, r10
    rax = t182;

    // 0x14081d4d9: add rax, r9
    rax = t183;

    // 0x14081d4dc: add rax, rcx
    rax = t184;

    // 0x14081d4df: add rax, rdx
    rax = v7118;

    // 0x14081d4ec: add rcx, rax
    rcx = t185;

    // 0x14081d4ef: add rcx, qword ptr [rbp - 0x88]
    rcx = t186;

    // 0x14081d4fd: pop rbp
    rbp = v2057;

    // 0x14047895d: mov rsp, r12
    rsp = v6491;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6010;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6370;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6407;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6442;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6528;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6589;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6695;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6730;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6765;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6571;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v7178;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v7234;

    // 0x14000b692: imul r9, r8
    r9 = t187;

    // 0x14000b696: mov r10, r9
    r10 = v7294;

    // 0x14000b699: shr r10, 0x20
    r10 = t188;

    // 0x14000b69d: mov rcx, r9
    rcx = v7294;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t189;

    // 0x14000b6a4: shr r10, cl
    r10 = t190;

    // 0x14000b6a7: xor r10, r9
    r10 = t191;

    // 0x14000b6aa: imul r10, r8
    r10 = t192;

    // 0x14000b6ae: xor r10, rdx
    r10 = t193;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t194;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t195;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t196;

    // 0x14000b6d8: xor rcx, rax
    rcx = t197;

    // 0x14000b6e5: imul rax, r10
    rax = t198;

    // 0x14000b6f0: sub rdx, rax
    rdx = t199;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x14049480a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f2677: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f2688: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14081c6a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14081c6bf: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14081c6d5: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14081c6fd: cmp rax, r9
    *(bytes<0>*)<sym> = 0xa0;

    // 0x14081c718: cmp r15, rax
    *(bytes<0>*)<sym> = 0x568f36cae092c682;

    // 0x14081c72d: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xa0f3b9fc95193074;

    // 0x14081c734: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x14081c741: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xa0f3b9fc95193073;

    // 0x14081c76d: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x139f15a664cc759d;

    // 0x14081c783: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x139f15a664cc759e;

    // 0x14081c7ce: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3064;

    // 0x14081c7f5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3001;

    // 0x14081c80e: cmp r14, r9
    *(bytes<0>*)<sym> = 0xa8;

    // 0x14081c81d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x14081c82b: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v3202;

    // 0x14081c83c: cmp r15, r14
    *(bytes<0>*)<sym> = 0x197c1427000;

    // 0x14081c84b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3253;

    // 0x14081c859: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3281;

    // 0x14081c867: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb8;

    // 0x14081c876: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3330;

    // 0x14081c884: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3358;

    // 0x14081c892: cmp r14, r9
    *(bytes<0>*)<sym> = 0xc0;

    // 0x14081c8a1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3407;

    // 0x14081c8af: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3435;

    // 0x14081c8c0: cmp r15, r14
    *(bytes<0>*)<sym> = 0x197c1427000;

    // 0x14081c8cf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3486;

    // 0x14081c8dd: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3514;

    // 0x14081c8ee: cmp r15, r14
    *(bytes<0>*)<sym> = 0x197c1427000;

    // 0x14081c8fd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xc2;
    *(uint8_t*)0x7fff001fecfe = 0x80;
    *(uint8_t*)0x7fff001fecfd = 0x39;
    *(uint8_t*)0x7fff001fecfc = 0x97;
    *(uint8_t*)0x7fff001fecfb = 0xc1;
    *(uint8_t*)0x7fff001fecfa = 0x42;
    *(uint8_t*)0x7fff001fecf9 = 0x70;
    *(uint64_t*)0x7fff001fecf8 = v3565;

    // 0x14081c90e: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x3d;
    *(uint8_t*)0x7fff001fed06 = 0x80;
    *(uint8_t*)0x7fff001fed05 = 0x46;
    *(uint8_t*)0x7fff001fed04 = 0x67;
    *(uint8_t*)0x7fff001fed03 = 0x3e;
    *(uint8_t*)0x7fff001fed02 = 0xdd;
    *(uint8_t*)0x7fff001fed01 = 0x7b;
    *(uint64_t*)0x7fff001fed00 = v3593;

    // 0x14081c922: cmp r15, r14
    *(bytes<0>*)<sym> = 0x197c1427000;

    // 0x14081c931: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc2;
    *(uint8_t*)0x7fff001fed1e = 0x80;
    *(uint8_t*)0x7fff001fed1d = 0x39;
    *(uint8_t*)0x7fff001fed1c = 0x97;
    *(uint8_t*)0x7fff001fed1b = 0xc1;
    *(uint8_t*)0x7fff001fed1a = 0x42;
    *(uint8_t*)0x7fff001fed19 = 0x70;
    *(uint64_t*)0x7fff001fed18 = v3644;

    // 0x14081c94c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x3d;
    *(uint8_t*)0x7fff001fed26 = 0x80;
    *(uint8_t*)0x7fff001fed25 = 0x46;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0x3e;
    *(uint8_t*)0x7fff001fed22 = 0xdd;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v3687;

    // 0x14081c953: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xe0;

    // 0x14081c960: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3725;

    // 0x14081c96b: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x3d;
    *(uint8_t*)0x7fff001fecf6 = 0x80;
    *(uint8_t*)0x7fff001fecf5 = 0x46;
    *(uint8_t*)0x7fff001fecf4 = 0x67;
    *(uint8_t*)0x7fff001fecf3 = 0x3e;
    *(uint8_t*)0x7fff001fecf2 = 0xdd;
    *(uint8_t*)0x7fff001fecf1 = 0x7b;
    *(uint64_t*)0x7fff001fecf0 = v3751;

    // 0x14081ca0e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t284;
    *(uint8_t*)0x7fff001fecbe = t285;
    *(uint8_t*)0x7fff001fecbd = t286;
    *(uint8_t*)0x7fff001fecbc = t287;
    *(uint8_t*)0x7fff001fecbb = t288;
    *(uint8_t*)0x7fff001fecba = t289;
    *(uint8_t*)0x7fff001fecb9 = t290;
    *(uint64_t*)0x7fff001fecb8 = v3766;

    // 0x14081ca54: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t291;
    *(uint8_t*)0x7fff001fed6e = t292;
    *(uint8_t*)0x7fff001fed6d = t293;
    *(uint8_t*)0x7fff001fed6c = t294;
    *(uint8_t*)0x7fff001fed6b = t295;
    *(uint8_t*)0x7fff001fed6a = t296;
    *(uint8_t*)0x7fff001fed69 = t297;
    *(uint64_t*)0x7fff001fed68 = v4017;

    // 0x14081caab: cmp r12, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x14081cae4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v4083;

    // 0x14081caee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc1;
    *(uint8_t*)0x7fff001fed8e = 0x45;
    *(uint8_t*)0x7fff001fed8d = 0xcf;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0x8c;
    *(uint8_t*)0x7fff001fed8a = 0xed;
    *(uint8_t*)0x7fff001fed89 = 0x14;
    *(uint64_t*)0x7fff001fed88 = v4195;

    // 0x14081caf9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t299;
    *(uint8_t*)0x7fff001fed3e = t300;
    *(uint8_t*)0x7fff001fed3d = t301;
    *(uint8_t*)0x7fff001fed3c = t302;
    *(uint8_t*)0x7fff001fed3b = t303;
    *(uint8_t*)0x7fff001fed3a = t304;
    *(uint8_t*)0x7fff001fed39 = t305;
    *(uint64_t*)0x7fff001fed38 = v4208;

    // 0x14081cb04: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v4221;

    // 0x14081cb19: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t306;
    *(uint8_t*)0x7fff001fecd6 = t307;
    *(uint8_t*)0x7fff001fecd5 = t308;
    *(uint8_t*)0x7fff001fecd4 = t309;
    *(uint8_t*)0x7fff001fecd3 = t310;
    *(uint8_t*)0x7fff001fecd2 = t311;
    *(uint8_t*)0x7fff001fecd1 = t312;
    *(uint64_t*)0x7fff001fecd0 = v4236;

    // 0x14081cb27: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t313;
    *(uint8_t*)0x7fff001fecce = t314;
    *(uint8_t*)0x7fff001feccd = t315;
    *(uint8_t*)0x7fff001feccc = t316;
    *(uint8_t*)0x7fff001feccb = t317;
    *(uint8_t*)0x7fff001fecca = t318;
    *(uint8_t*)0x7fff001fecc9 = t319;
    *(uint64_t*)0x7fff001fecc8 = v4249;

    // 0x14081cb35: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t320;
    *(uint8_t*)0x7fff001fed7e = t321;
    *(uint8_t*)0x7fff001fed7d = t322;
    *(uint8_t*)0x7fff001fed7c = t323;
    *(uint8_t*)0x7fff001fed7b = t324;
    *(uint8_t*)0x7fff001fed7a = t325;
    *(uint8_t*)0x7fff001fed79 = t326;
    *(uint64_t*)0x7fff001fed78 = v4262;

    // 0x14081cb43: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t327;
    *(uint8_t*)0x7fff001fecc6 = t328;
    *(uint8_t*)0x7fff001fecc5 = t329;
    *(uint8_t*)0x7fff001fecc4 = t330;
    *(uint8_t*)0x7fff001fecc3 = t331;
    *(uint8_t*)0x7fff001fecc2 = t332;
    *(uint8_t*)0x7fff001fecc1 = t333;
    *(uint64_t*)0x7fff001fecc0 = v4275;

    // 0x14081cb51: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t334;
    *(uint8_t*)0x7fff001fecde = t335;
    *(uint8_t*)0x7fff001fecdd = t336;
    *(uint8_t*)0x7fff001fecdc = t337;
    *(uint8_t*)0x7fff001fecdb = t338;
    *(uint8_t*)0x7fff001fecda = t339;
    *(uint8_t*)0x7fff001fecd9 = t340;
    *(uint64_t*)0x7fff001fecd8 = v4288;

    // 0x14081cb58: mov qword ptr [rsi + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v3128;

    // 0x14081cb5c: and r15d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x14081cbca: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t342;
    *(uint8_t*)0x7fff001fed46 = t343;
    *(uint8_t*)0x7fff001fed45 = t344;
    *(uint8_t*)0x7fff001fed44 = t345;
    *(uint8_t*)0x7fff001fed43 = t346;
    *(uint8_t*)0x7fff001fed42 = t347;
    *(uint8_t*)0x7fff001fed41 = t348;
    *(uint64_t*)0x7fff001fed40 = v4431;

    // 0x14081cbeb: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = t349;
    *(uint8_t*)0x7fff001fecee = t350;
    *(uint8_t*)0x7fff001feced = t351;
    *(uint8_t*)0x7fff001fecec = t352;
    *(uint8_t*)0x7fff001feceb = t353;
    *(uint8_t*)0x7fff001fecea = t354;
    *(uint8_t*)0x7fff001fece9 = t355;
    *(uint64_t*)0x7fff001fece8 = v4142;

    // 0x14081cc17: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v4524;

    // 0x14081cc38: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t363;
    *(uint8_t*)0x7fff001fed56 = t364;
    *(uint8_t*)0x7fff001fed55 = t365;
    *(uint8_t*)0x7fff001fed54 = t366;
    *(uint8_t*)0x7fff001fed53 = t367;
    *(uint8_t*)0x7fff001fed52 = t368;
    *(uint8_t*)0x7fff001fed51 = t369;
    *(uint64_t*)0x7fff001fed50 = v4562;

    // 0x14081cc46: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v4313;

    // 0x14081cc59: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4605;

    // 0x14081cc7f: and eax, edi
    *(bytes<0>*)<sym> = t377;

    // 0x14081cc84: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t378;
    *(uint8_t*)0x7fff001fee0e = t379;
    *(uint8_t*)0x7fff001fee0d = t380;
    *(uint8_t*)0x7fff001fee0c = t381;
    *(uint8_t*)0x7fff001fee0b = t382;
    *(uint8_t*)0x7fff001fee0a = t383;
    *(uint8_t*)0x7fff001fee09 = t384;
    *(uint64_t*)0x7fff001fee08 = v4656;

    // 0x14081ccb7: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t385;
    *(uint8_t*)0x7fff001fece6 = t386;
    *(uint8_t*)0x7fff001fece5 = t387;
    *(uint8_t*)0x7fff001fece4 = t388;
    *(uint8_t*)0x7fff001fece3 = t389;
    *(uint8_t*)0x7fff001fece2 = t390;
    *(uint8_t*)0x7fff001fece1 = t391;
    *(uint64_t*)0x7fff001fece0 = v4727;

    // 0x14081cd88: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe4;

    // 0x14081cda8: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5008;

    // 0x14081cdfa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x138928239a2b8848;

    // 0x14081ce2f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5164;

    // 0x14081ce3d: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xe9;
    *(uint8_t*)0x7fff001fed16 = 0xe6;
    *(uint8_t*)0x7fff001fed15 = 0x14;
    *(uint8_t*)0x7fff001fed14 = 0xe7;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0x9b;
    *(uint8_t*)0x7fff001fed11 = 0xd6;
    *(uint64_t*)0x7fff001fed10 = v5193;

    // 0x14081ce50: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t392;
    *(uint8_t*)0x7fff001fed5e = t393;
    *(uint8_t*)0x7fff001fed5d = t394;
    *(uint8_t*)0x7fff001fed5c = t395;
    *(uint8_t*)0x7fff001fed5b = t396;
    *(uint8_t*)0x7fff001fed5a = t397;
    *(uint8_t*)0x7fff001fed59 = t398;
    *(uint64_t*)0x7fff001fed58 = v5025;

    // 0x14081cf2e: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5472;

    // 0x14081cf4f: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4234;

    // 0x14081cf88: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x29e3e40206218bee;

    // 0x14081cf97: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5597;

    // 0x14081cfa7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5614;

    // 0x14081cfb7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5631;

    // 0x14081cfc7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5648;

    // 0x14081cfd7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5665;

    // 0x14081cfed: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5682;

    // 0x14081d003: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5699;

    // 0x14081d00b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5712;

    // 0x14081d01c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x3e;
    *(uint8_t*)0x7fff001fedfe = 0xba;
    *(uint8_t*)0x7fff001fedfd = 0x30;
    *(uint8_t*)0x7fff001fedfc = 0x9b;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0x12;
    *(uint8_t*)0x7fff001fedf9 = 0xeb;
    *(uint64_t*)0x7fff001fedf8 = v5729;

    // 0x14081d078: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x70;
    *(uint8_t*)0x7fff001fedee = 0xeb;
    *(uint8_t*)0x7fff001feded = 0x8e;
    *(uint8_t*)0x7fff001fedec = 0x2b;
    *(uint8_t*)0x7fff001fedeb = 0x61;
    *(uint8_t*)0x7fff001fedea = 0xb9;
    *(uint8_t*)0x7fff001fede9 = 0x7f;
    *(uint64_t*)0x7fff001fede8 = v5842;

    // 0x14081d0df: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5975;

    // 0x14081d0e6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5924;

    // 0x14081d120: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v6048;

    // 0x14081d12e: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t399;
    *(uint8_t*)0x7fff001fee46 = t400;
    *(uint8_t*)0x7fff001fee45 = t401;
    *(uint8_t*)0x7fff001fee44 = t402;
    *(uint8_t*)0x7fff001fee43 = t403;
    *(uint8_t*)0x7fff001fee42 = t404;
    *(uint8_t*)0x7fff001fee41 = t405;
    *(uint64_t*)0x7fff001fee40 = v6048;

    // 0x14081d131: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v6010;

    // 0x14081d1b4: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v6203;

    // 0x14081d1db: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t420;
    *(uint8_t*)0x7fff001feda6 = t421;
    *(uint8_t*)0x7fff001feda5 = t422;
    *(uint8_t*)0x7fff001feda4 = t423;
    *(uint8_t*)0x7fff001feda3 = t424;
    *(uint8_t*)0x7fff001feda2 = t425;
    *(uint8_t*)0x7fff001feda1 = t426;
    *(uint64_t*)0x7fff001feda0 = v6234;

    // 0x14081d212: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6196;

    // 0x14081d259: movzx edi, r8b
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x14081d26e: mov qword ptr [r8 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t429;
    *(uint8_t*)0x7fff001fee8e = t430;
    *(uint8_t*)0x7fff001fee8d = t431;
    *(uint8_t*)0x7fff001fee8c = t432;
    *(uint8_t*)0x7fff001fee8b = t433;
    *(uint8_t*)0x7fff001fee8a = t434;
    *(uint8_t*)0x7fff001fee89 = t435;
    *(uint64_t*)0x7fff001fee88 = v6370;

    // 0x14081d287: mov qword ptr [r8 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
    *(uint64_t*)0x7fff001fee90 = v6407;

    // 0x14081d2a0: mov qword ptr [r8 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t443;
    *(uint8_t*)0x7fff001feece = t444;
    *(uint8_t*)0x7fff001feecd = t445;
    *(uint8_t*)0x7fff001feecc = t446;
    *(uint8_t*)0x7fff001feecb = t447;
    *(uint8_t*)0x7fff001feeca = t448;
    *(uint8_t*)0x7fff001feec9 = t449;
    *(uint64_t*)0x7fff001feec8 = v6442;

    // 0x14081d2c5: mov qword ptr [r8 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t450;
    *(uint8_t*)0x7fff001feeee = t451;
    *(uint8_t*)0x7fff001feeed = t452;
    *(uint8_t*)0x7fff001feeec = t453;
    *(uint8_t*)0x7fff001feeeb = t454;
    *(uint8_t*)0x7fff001feeea = t455;
    *(uint8_t*)0x7fff001feee9 = t456;
    *(uint64_t*)0x7fff001feee8 = v6483;

    // 0x14081d2ea: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6528;

    // 0x14081d31f: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t457;
    *(uint8_t*)0x7fff001fef3e = t458;
    *(uint8_t*)0x7fff001fef3d = t459;
    *(uint8_t*)0x7fff001fef3c = t460;
    *(uint8_t*)0x7fff001fef3b = t461;
    *(uint8_t*)0x7fff001fef3a = t462;
    *(uint8_t*)0x7fff001fef39 = t463;
    *(uint64_t*)0x7fff001fef38 = v6589;

    // 0x14081d36b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
    *(uint64_t*)0x7fff001fef60 = v6695;

    // 0x14081d388: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v6730;

    // 0x14081d3a5: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v6765;

    // 0x14081d3ad: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v6571;

    // 0x14081d418: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t492;
    *(uint8_t*)0x7fff001fefde = t493;
    *(uint8_t*)0x7fff001fefdd = t494;
    *(uint8_t*)0x7fff001fefdc = t495;
    *(uint8_t*)0x7fff001fefdb = t496;
    *(uint8_t*)0x7fff001fefda = t497;
    *(uint8_t*)0x7fff001fefd9 = t498;
    *(uint64_t*)0x7fff001fefd8 = v6907;

    // 0x14081d43b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t499;
    *(uint8_t*)0x7fff001fefe6 = t500;
    *(uint8_t*)0x7fff001fefe5 = t501;
    *(uint8_t*)0x7fff001fefe4 = t502;
    *(uint8_t*)0x7fff001fefe3 = t503;
    *(uint8_t*)0x7fff001fefe2 = t504;
    *(uint8_t*)0x7fff001fefe1 = t505;
    *(uint64_t*)0x7fff001fefe0 = v6946;

    // 0x14081d473: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t506;
    *(uint8_t*)0x7fff001fefee = t507;
    *(uint8_t*)0x7fff001fefed = t508;
    *(uint8_t*)0x7fff001fefec = t509;
    *(uint8_t*)0x7fff001fefeb = t510;
    *(uint8_t*)0x7fff001fefea = t511;
    *(uint8_t*)0x7fff001fefe9 = t512;
    *(uint64_t*)0x7fff001fefe8 = v6999;

    // 0x140478960: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x140478965;

    // 0x14047896d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x140478971;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t513;
    *(uint8_t*)0x7fff001feff6 = t514;
    *(uint8_t*)0x7fff001feff5 = t515;
    *(uint8_t*)0x7fff001feff4 = t516;
    *(uint8_t*)0x7fff001feff3 = t517;
    *(uint8_t*)0x7fff001feff2 = t518;
    *(uint8_t*)0x7fff001feff1 = t519;
    *(uint64_t*)0x7fff001feff0 = v7198;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t520;
    *(uint8_t*)0x7fff001fefee = t521;
    *(uint8_t*)0x7fff001fefed = t522;
    *(uint8_t*)0x7fff001fefec = t523;
    *(uint8_t*)0x7fff001fefeb = t524;
    *(uint8_t*)0x7fff001fefea = t525;
    *(uint8_t*)0x7fff001fefe9 = t526;
    *(uint64_t*)0x7fff001fefe8 = v7228;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;
```
