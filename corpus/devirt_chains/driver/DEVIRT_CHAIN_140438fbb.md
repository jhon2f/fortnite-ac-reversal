# Devirtualized pseudocode — chain driver_140438fbb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438fbb` |
| seed | `0x6602e2d9682abfb0` |
| insns_emulated | `3518` |
| expected_insns | `841` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd8421b1babeb2682` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 825 |
| raw mem_writes | 6306 |
| stmts after lifting | 2045 |
| constant-only writes before fold | 1129 |
| constant-only writes after fold  | 1129 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 584 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xd8421b1babeb1250
   rcx = 0xcd182d62d5d8e4fe
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd8421b1babeb2684
```

## CSE common sub-expressions

```
    t1 = (v3587 ^ v3585)
    t2 = (v3589 * v3585)
    t3 = (v3600 >> 0x3c)
    t4 = (v3609 >> 0x20)
    t5 = (v3611 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
    t6 = (v3618 ^ v3596)
    t7 = (v3634 ^ v3632)
    t8 = (v3636 * v3632)
    t9 = (v3647 >> 0x3c)
   t10 = (v3656 >> 0x20)
   t11 = (v3658 >> (zext<64>(extract<7:0>(v3649)) & 0x3f))
   t12 = (v3625 * v3585)
   t13 = (v3665 ^ v3643)
   t14 = (v3676 * v3632)
   t15 = (v3683 ^ v3672)
   t16 = concat(0x0, ((v3709 == 1) ? 0x1 : 0x0))
   t17 = (v3715 ^ v3713)
   t18 = (v3728 * v3713)
   t19 = (v3739 >> 0x3c)
   t20 = (v3748 >> 0x20)
   t21 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t22 = (v3757 ^ v3735)
   t23 = (v3764 * v3713)
   t24 = (v3771 ^ v3672)
   t25 = concat(extract<63:8>(v2403), ((v3790 == 1) ? 0x1 : 0x0))
   t26 = (v3583 ^ v3798)
   t27 = (v3800 * v3798)
   t28 = (v3811 >> 0x3c)
   t29 = (v3820 >> 0x20)
   t30 = (v3822 >> (zext<64>(extract<7:0>(v3813)) & 0x3f))
   t31 = (v3829 ^ v3807)
   t32 = (v3836 * v3798)
   t33 = (v3843 ^ v3672)
   t34 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v2403), (((v3790 == 1) ? 0x1 : 0x0) & ((v3869 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v2403), ((((v3790 == 1) ? 0x1 : 0x0) & ((v3869 == 1) ? 0x1 : 0x0)) & 0x1))
   t37 = zext<?>(v3985)
   t38 = zext<?>(v3988)
   t39 = (v3989 | v3963)
   t40 = (v4003 * v3996)
   t41 = (v3996 * v4009)
   t42 = extract<127:64>((zext<?>(v3996) * 0x1ea2a348b09e46e2))
   t43 = (v4012 + v4005)
   t44 = (v4011 + v4024)
   t45 = ((v4047 + v4016) + zext<?>(v4028))
   t46 = (v4220 - v4136)
   t47 = (v4236 - v4136)
   t48 = (v4238 - v4232)
   t49 = (v4232 + v4136)
   t50 = concat(0x0, (((v3709 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((v3709 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)) & 0x1))
   t52 = (v5005 ^ v5001)
   t53 = (v5007 * v5001)
   t54 = (v5018 >> 0x3c)
   t55 = (v5027 >> 0x20)
   t56 = (v5029 >> (zext<64>(extract<7:0>(v5020)) & 0x3f))
   t57 = zext<?>(v5044)
   t58 = zext<?>(v5049)
   t59 = (v5036 ^ v5014)
   t60 = (v5057 * v5001)
   t61 = (v5064 ^ v3672)
   t62 = (v5092 - v4959)
   t63 = (v5110 - v5141)
   t64 = (v5155 + v5147)
   t65 = (v5157 * v5050)
   t66 = (v5183 + v5191)
   t67 = (v5245 ^ v5247)
   t68 = (v5256 - v5249)
   t69 = (v5299 - v5249)
   t70 = (v5301 - v5295)
   t71 = (v5258 - v5295)
   t72 = (v5295 + v5249)
   t73 = (v5325 + v5344)
   t74 = (v5317 - v5344)
   t75 = (v5356 * v5195)
   t76 = (v5366 + v5348)
   t77 = (v5402 ^ v5247)
   t78 = (v5430 - v5410)
   t79 = (v5449 * v5432)
   t80 = (v5469 + v5410)
   t81 = (v5490 - v5483)
   t82 = (v5500 + v5492)
   t83 = (v5520 | v5456)
   t84 = (v5529 | v5522)
   t85 = (v5502 * v5531)
   t86 = (v5512 + v5549)
   t87 = (v6110 - v6106)
   t88 = (v6083 - v6106)
   t89 = (v6118 + v6142)
   t90 = (v6134 - v6142)
   t91 = (v6154 * v5364)
   t92 = (v6162 + v6146)
   t93 = (v6185 - v5249)
   t94 = (v6187 * v5531)
   t95 = (v6195 + v5249)
   t96 = (v6392 - v4136)
   t97 = (v6641 - v6679)
   t98 = (v6681 - v6413)
   t99 = (v6689 + v6672)
  t100 = (v6679 + v6413)
  t101 = (v6705 + v6725)
  t102 = -(v6725)
  t103 = (v6737 * v6745)
  t104 = (v6747 + v6729)
  t105 = (v6820 - v6788)
  t106 = (v6840 + v6838)
  t107 = (v6842 * v6745)
  t108 = (v6868 + v6876)
  t109 = (v6939 * v6745)
  t110 = (v6959 + v6947)
  t111 = (v6975 + v6967)
  t112 = (v6977 + v5197)
  t113 = (v7159 * v7157)
  t114 = (v7165 >> 0x20)
  t115 = (v7174 >> 0x3c)
  t116 = (v7167 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t117 = (v7183 ^ v7161)
  t118 = (v7190 * v7157)
  t119 = (v7197 ^ v7025)
  t120 = (v7221 * v7201)
  t121 = (v7227 ^ v7025)
  t122 = (v7229 ^ v7223)
  t123 = (v7201 * v7155)
  t124 = (v7247 - v7243)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = (v3687 - v3694)
  t210 = extract<63:56>(v3583)
  t211 = extract<55:48>(v3583)
  t212 = extract<47:40>(v3583)
  t213 = extract<39:32>(v3583)
  t214 = extract<31:24>(v3583)
  t215 = extract<23:16>(v3583)
  t216 = extract<15:8>(v3583)
  t217 = (v3775 - v3782)
  t218 = (v3847 - v3854)
  t219 = ((((v3790 == 1) ? 0x1 : 0x0) & ((v3869 == 1) ? 0x1 : 0x0)) & 0x1)
  t220 = zext<?>(v3984)
  t221 = (v3985 & extract<31:0>(v3711))
  t222 = extract<63:56>(v4026)
  t223 = extract<55:48>(v4026)
  t224 = extract<47:40>(v4026)
  t225 = extract<39:32>(v4026)
  t226 = extract<31:24>(v4026)
  t227 = extract<23:16>(v4026)
  t228 = extract<15:8>(v4026)
  t229 = extract<63:56>(v4049)
  t230 = extract<55:48>(v4049)
  t231 = extract<47:40>(v4049)
  t232 = extract<39:32>(v4049)
  t233 = extract<31:24>(v4049)
  t234 = extract<23:16>(v4049)
  t235 = extract<15:8>(v4049)
  t236 = extract<63:56>(v4097)
  t237 = extract<55:48>(v4097)
  t238 = extract<47:40>(v4097)
  t239 = extract<39:32>(v4097)
  t240 = extract<31:24>(v4097)
  t241 = extract<23:16>(v4097)
  t242 = extract<15:8>(v4097)
  t243 = extract<63:56>(v4110)
  t244 = extract<55:48>(v4110)
  t245 = extract<47:40>(v4110)
  t246 = extract<39:32>(v4110)
  t247 = extract<31:24>(v4110)
  t248 = extract<23:16>(v4110)
  t249 = extract<15:8>(v4110)
  t250 = extract<63:56>(v4123)
  t251 = extract<55:48>(v4123)
  t252 = extract<47:40>(v4123)
  t253 = extract<39:32>(v4123)
  t254 = extract<31:24>(v4123)
  t255 = extract<23:16>(v4123)
  t256 = extract<15:8>(v4123)
  t257 = extract<63:56>(v4136)
  t258 = extract<55:48>(v4136)
  t259 = extract<47:40>(v4136)
  t260 = extract<39:32>(v4136)
  t261 = extract<31:24>(v4136)
  t262 = extract<23:16>(v4136)
  t263 = extract<15:8>(v4136)
  t264 = extract<63:56>(v4164)
  t265 = extract<55:48>(v4164)
  t266 = extract<47:40>(v4164)
  t267 = extract<39:32>(v4164)
  t268 = extract<31:24>(v4164)
  t269 = extract<23:16>(v4164)
  t270 = extract<15:8>(v4164)
  t271 = extract<63:56>(v4177)
  t272 = extract<55:48>(v4177)
  t273 = extract<47:40>(v4177)
  t274 = extract<39:32>(v4177)
  t275 = extract<31:24>(v4177)
  t276 = extract<23:16>(v4177)
  t277 = extract<15:8>(v4177)
  t278 = extract<63:56>(v4203)
  t279 = extract<55:48>(v4203)
  t280 = extract<47:40>(v4203)
  t281 = extract<39:32>(v4203)
  t282 = extract<31:24>(v4203)
  t283 = extract<23:16>(v4203)
  t284 = extract<15:8>(v4203)
  t285 = ((((v3709 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)) & 0x1)
  t286 = zext<?>(v5043)
  t287 = (extract<31:0>(v5047) & v5044)
  t288 = extract<63:56>(v5068)
  t289 = extract<55:48>(v5068)
  t290 = extract<47:40>(v5068)
  t291 = extract<39:32>(v5068)
  t292 = extract<31:24>(v5068)
  t293 = extract<23:16>(v5068)
  t294 = extract<15:8>(v5068)
  t295 = extract<63:56>(v5197)
  t296 = extract<55:48>(v5197)
  t297 = extract<47:40>(v5197)
  t298 = extract<39:32>(v5197)
  t299 = extract<31:24>(v5197)
  t300 = extract<23:16>(v5197)
  t301 = extract<15:8>(v5197)
  t302 = extract<63:56>(v5370)
  t303 = extract<55:48>(v5370)
  t304 = extract<47:40>(v5370)
  t305 = extract<39:32>(v5370)
  t306 = extract<31:24>(v5370)
  t307 = extract<23:16>(v5370)
  t308 = extract<15:8>(v5370)
  t309 = extract<63:56>(v5364)
  t310 = extract<55:48>(v5364)
  t311 = extract<47:40>(v5364)
  t312 = extract<39:32>(v5364)
  t313 = extract<31:24>(v5049)
  t314 = extract<23:16>(v5049)
  t315 = extract<15:8>(v5049)
  t316 = extract<63:56>(v5531)
  t317 = extract<55:48>(v5531)
  t318 = extract<47:40>(v5531)
  t319 = extract<39:32>(v5531)
  t320 = extract<31:24>(v5531)
  t321 = extract<23:16>(v5531)
  t322 = extract<15:8>(v5531)
  t323 = extract<63:56>(v5858)
  t324 = extract<55:48>(v5858)
  t325 = extract<47:40>(v5858)
  t326 = extract<39:32>(v5858)
  t327 = extract<31:24>(v5858)
  t328 = extract<23:16>(v5858)
  t329 = extract<15:8>(v5858)
  t330 = extract<63:56>(v5871)
  t331 = extract<55:48>(v5871)
  t332 = extract<47:40>(v5871)
  t333 = extract<39:32>(v5871)
  t334 = extract<31:24>(v5871)
  t335 = extract<23:16>(v5871)
  t336 = extract<15:8>(v5871)
  t337 = extract<63:56>(v5473)
  t338 = extract<55:48>(v5473)
  t339 = extract<47:40>(v5473)
  t340 = extract<39:32>(v5473)
  t341 = extract<31:24>(v5473)
  t342 = extract<23:16>(v5473)
  t343 = extract<15:8>(v5473)
  t344 = extract<63:56>(v5553)
  t345 = extract<55:48>(v5553)
  t346 = extract<47:40>(v5553)
  t347 = extract<39:32>(v5553)
  t348 = extract<31:24>(v5553)
  t349 = extract<23:16>(v5553)
  t350 = extract<15:8>(v5553)
  t351 = extract<63:56>(v6166)
  t352 = extract<55:48>(v6166)
  t353 = extract<47:40>(v6166)
  t354 = extract<39:32>(v6166)
  t355 = extract<31:24>(v6166)
  t356 = extract<23:16>(v6166)
  t357 = extract<15:8>(v6166)
  t358 = extract<63:56>(v6199)
  t359 = extract<55:48>(v6199)
  t360 = extract<47:40>(v6199)
  t361 = extract<39:32>(v6199)
  t362 = extract<31:24>(v6199)
  t363 = extract<23:16>(v6199)
  t364 = extract<15:8>(v6199)
  t365 = extract<63:56>(v6394)
  t366 = extract<55:48>(v6394)
  t367 = extract<47:40>(v6394)
  t368 = extract<39:32>(v6394)
  t369 = extract<31:24>(v6394)
  t370 = extract<23:16>(v6394)
  t371 = extract<15:8>(v6394)
  t372 = extract<63:56>(v6751)
  t373 = extract<55:48>(v6751)
  t374 = extract<47:40>(v6751)
  t375 = extract<39:32>(v6751)
  t376 = extract<31:24>(v6751)
  t377 = extract<23:16>(v6751)
  t378 = extract<15:8>(v6751)
  t379 = extract<63:56>(v6880)
  t380 = extract<55:48>(v6880)
  t381 = extract<47:40>(v6880)
  t382 = extract<39:32>(v6880)
  t383 = extract<31:24>(v6880)
  t384 = extract<23:16>(v6880)
  t385 = extract<15:8>(v6880)
  t386 = extract<63:56>(v7031)
  t387 = extract<55:48>(v7031)
  t388 = extract<47:40>(v7031)
  t389 = extract<39:32>(v7031)
  t390 = extract<31:24>(v7031)
  t391 = extract<23:16>(v7031)
  t392 = extract<15:8>(v7031)
  t393 = extract<63:56>(v7039)
  t394 = extract<55:48>(v7039)
  t395 = extract<47:40>(v7039)
  t396 = extract<39:32>(v7039)
  t397 = extract<31:24>(v7039)
  t398 = extract<23:16>(v7039)
  t399 = extract<15:8>(v7039)
  t400 = extract<63:56>(v7071)
  t401 = extract<55:48>(v7071)
  t402 = extract<47:40>(v7071)
  t403 = extract<39:32>(v7071)
  t404 = extract<31:24>(v7071)
  t405 = extract<23:16>(v7071)
  t406 = extract<15:8>(v7071)
  t407 = extract<63:56>(v7069)
  t408 = extract<55:48>(v7069)
  t409 = extract<47:40>(v7069)
  t410 = extract<39:32>(v7069)
  t411 = extract<31:24>(v7069)
  t412 = extract<23:16>(v7069)
  t413 = extract<15:8>(v7069)
  t414 = extract<63:56>(v7075)
  t415 = extract<55:48>(v7075)
  t416 = extract<47:40>(v7075)
  t417 = extract<39:32>(v7075)
  t418 = extract<31:24>(v7075)
  t419 = extract<23:16>(v7075)
  t420 = extract<15:8>(v7075)
  t421 = extract<7:0>(v7249)
  t422 = (0x2 * extract<7:0>(v7249))
  t423 = (0x3 * extract<7:0>(v7249))
  t424 = (0x4 * extract<7:0>(v7249))
  t425 = (0x5 * extract<7:0>(v7249))
  t426 = (0x6 * extract<7:0>(v7249))
  t427 = (0x7 * extract<7:0>(v7249))
  t428 = (0x8 * extract<7:0>(v7249))
  t429 = (0x9 * extract<7:0>(v7249))
  t430 = (0xa * extract<7:0>(v7249))
  t431 = (0xb * extract<7:0>(v7249))
  t432 = (0xc * extract<7:0>(v7249))
  t433 = (0xd * extract<7:0>(v7249))
  t434 = (0xe * extract<7:0>(v7249))
  t435 = (0xf * extract<7:0>(v7249))
  t436 = (0x10 * extract<7:0>(v7249))
  t437 = (0x11 * extract<7:0>(v7249))
  t438 = (0x12 * extract<7:0>(v7249))
  t439 = (0x13 * extract<7:0>(v7249))
  t440 = (0x14 * extract<7:0>(v7249))
  t441 = (0x15 * extract<7:0>(v7249))
  t442 = (0x16 * extract<7:0>(v7249))
  t443 = (0x17 * extract<7:0>(v7249))
  t444 = (0x18 * extract<7:0>(v7249))
  t445 = (0x19 * extract<7:0>(v7249))
  t446 = (0x1a * extract<7:0>(v7249))
  t447 = (0x1b * extract<7:0>(v7249))
  t448 = (0x1c * extract<7:0>(v7249))
  t449 = (0x1d * extract<7:0>(v7249))
  t450 = (0x1e * extract<7:0>(v7249))
  t451 = (0x1f * extract<7:0>(v7249))
  t452 = (0x20 * extract<7:0>(v7249))
  t453 = (0x21 * extract<7:0>(v7249))
  t454 = (0x22 * extract<7:0>(v7249))
  t455 = (0x23 * extract<7:0>(v7249))
  t456 = (0x24 * extract<7:0>(v7249))
  t457 = (0x25 * extract<7:0>(v7249))
  t458 = (0x26 * extract<7:0>(v7249))
  t459 = (0x27 * extract<7:0>(v7249))
  t460 = (0x28 * extract<7:0>(v7249))
  t461 = (0x29 * extract<7:0>(v7249))
  t462 = (0x2a * extract<7:0>(v7249))
  t463 = (0x2b * extract<7:0>(v7249))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140179448: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b513ff: mov rbp, rsp
    rbp = v2770;

    // 0x141b51409: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b51411: mov r14, r12
    r14 = v2673;

    // 0x141b5141b: mov rcx, r12
    rcx = v2796;

    // 0x141b5141e: sub rcx, rax
    rcx = v2798;

    // 0x141b51421: mov r15, rcx
    r15 = v2800;

    // 0x141b5142e: mov rdi, rax
    rdi = v2792;

    // 0x141b51431: mov r13, rax
    r13 = v2792;

    // 0x141b51434: xor rdi, rdx
    rdi = v2810;

    // 0x141b5143b: mov rcx, rdi
    rcx = v2823;

    // 0x141b51442: mov rax, rdi
    rax = v2823;

    // 0x141b51459: mov r8, r13
    r8 = v2814;

    // 0x141b5145c: xor r8, rdi
    r8 = v2859;

    // 0x141b51463: mov rcx, r8
    rcx = v2870;

    // 0x141b5146a: mov rsi, r8
    rsi = v2870;

    // 0x141b514a0: mov rdi, r13
    rdi = v2814;

    // 0x141b514a3: xor rdi, rax
    rdi = v2939;

    // 0x141b514aa: mov rcx, rdi
    rcx = v2950;

    // 0x141b514b1: mov r10, rdi
    r10 = v2950;

    // 0x141b514e1: or rcx, r8
    rcx = v2930;

    // 0x141b514f2: mov r10, r13
    r10 = v2814;

    // 0x141b514f5: xor r10, r8
    r10 = v3053;

    // 0x141b514fc: mov rcx, r10
    rcx = v3064;

    // 0x141b51503: mov r11, r10
    r11 = v3064;

    // 0x141b5153b: imul r15, rax
    r15 = v2808;

    // 0x141b51543: mov rdx, r14
    rdx = v2794;

    // 0x141b5154a: mov rsi, qword ptr [r14 + 0x198]
    rsi = v2731;

    // 0x141b5156e: sub r14, r13
    r14 = v3223;

    // 0x141b51574: imul r14, rax
    r14 = v3233;

    // 0x141b51578: mov r15, rax
    r15 = v3221;

    // 0x141b5159b: mov r10, r13
    r10 = v2814;

    // 0x141b5159e: xor r10, rdi
    r10 = v3277;

    // 0x141b515a5: mov rcx, r10
    rcx = v3288;

    // 0x141b515ac: mov rax, r10
    rax = v3288;

    // 0x141b515c7: mov r11, r13
    r11 = v2814;

    // 0x141b515ca: xor r11, r10
    r11 = v3328;

    // 0x141b515d1: mov rcx, r11
    rcx = v3339;

    // 0x141b515d8: mov rdi, r11
    rdi = v3339;

    // 0x141b515ec: mov rsi, rax
    rsi = v3324;

    // 0x141b515f9: mov r11, r13
    r11 = v2814;

    // 0x141b515fc: mov rax, r13
    rax = v2814;

    // 0x141b51603: xor r11, r10
    r11 = v3388;

    // 0x141b5160a: mov rcx, r11
    rcx = v3412;

    // 0x141b51611: mov r13, r11
    r13 = v3412;

    // 0x141b51654: mov r11, rax
    r11 = v3392;

    // 0x141b51657: xor r11, r10
    r11 = v3497;

    // 0x141b5165e: mov rcx, r11
    rcx = v3508;

    // 0x141b51665: mov r13, r11
    r13 = v3508;

    // 0x141b51693: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x141b516a4: mov r13, rsi
    r13 = v3583;

    // 0x141b516a7: xor r13, r10
    r13 = t1;

    // 0x141b516aa: imul r13, r10
    r13 = t2;

    // 0x141b516ae: mov rcx, r13
    rcx = v3596;

    // 0x141b516b1: shr rcx, 0x3c
    rcx = t3;

    // 0x141b516b5: mov rdi, r13
    rdi = v3596;

    // 0x141b516b8: shr rdi, 0x20
    rdi = t4;

    // 0x141b516bc: shr rdi, cl
    rdi = t5;

    // 0x141b516bf: xor rdi, r13
    rdi = t6;

    // 0x141b516cc: mov rdx, rsi
    rdx = v3583;

    // 0x141b516cf: xor rdx, r13
    rdx = t7;

    // 0x141b516d2: imul rdx, r13
    rdx = t8;

    // 0x141b516d6: mov rcx, rdx
    rcx = v3643;

    // 0x141b516d9: shr rcx, 0x3c
    rcx = t9;

    // 0x141b516dd: mov rax, rdx
    rax = v3643;

    // 0x141b516e0: shr rax, 0x20
    rax = t10;

    // 0x141b516e4: shr rax, cl
    rax = t11;

    // 0x141b516e7: imul rdi, r10
    rdi = t12;

    // 0x141b516eb: xor rax, rdx
    rax = t13;

    // 0x141b516ee: imul rax, r13
    rax = t14;

    // 0x141b516f2: xor rax, rdi
    rax = t15;

    // 0x141b51705: sete r13b
    r13 = t16;

    // 0x141b51713: mov rdx, rsi
    rdx = v3583;

    // 0x141b5171a: xor rdx, rax
    rdx = t17;

    // 0x141b5171d: imul rdx, rax
    rdx = t18;

    // 0x141b51721: mov rcx, rdx
    rcx = v3735;

    // 0x141b51724: shr rcx, 0x3c
    rcx = t19;

    // 0x141b51728: mov r10, rdx
    r10 = v3735;

    // 0x141b5172b: shr r10, 0x20
    r10 = t20;

    // 0x141b5172f: shr r10, cl
    r10 = t21;

    // 0x141b51732: xor r10, rdx
    r10 = t22;

    // 0x141b51735: imul r10, rax
    r10 = t23;

    // 0x141b51739: xor r10, rdi
    r10 = t24;

    // 0x141b51749: sete bl
    rbx = t25;

    // 0x141b51759: xor rsi, rax
    rsi = t26;

    // 0x141b5175c: imul rsi, rax
    rsi = t27;

    // 0x141b51760: mov rcx, rsi
    rcx = v3807;

    // 0x141b51763: shr rcx, 0x3c
    rcx = t28;

    // 0x141b51767: mov r10, rsi
    r10 = v3807;

    // 0x141b5176a: shr r10, 0x20
    r10 = t29;

    // 0x141b5176e: shr r10, cl
    r10 = t30;

    // 0x141b51771: xor r10, rsi
    r10 = t31;

    // 0x141b51774: imul r10, rax
    r10 = t32;

    // 0x141b51778: xor r10, rdi
    r10 = t33;

    // 0x141b5178a: sete cl
    rcx = t34;

    // 0x141b5178d: mov rsi, rcx
    rsi = v3871;

    // 0x141b51794: mov rax, qword ptr [rbp - 0x20]
    rax = v3191;

    // 0x141b5179b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3264;

    // 0x141b517a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3128;

    // 0x141b517ac: or rcx, rax
    rcx = v3913;

    // 0x141b517af: or r9, qword ptr [rbp - 0x28]
    r9 = v3024;

    // 0x141b517b3: or r9, rcx
    r9 = v3922;

    // 0x141b517c4: or r9, r8
    r9 = v3936;

    // 0x141b517c7: and bl, sil
    rbx = t35;

    // 0x141b517ca: and bl, dl
    rbx = t36;

    // 0x141b517cc: movzx eax, bl
    rax = t37;

    // 0x141b517cf: and eax, r13d
    rax = t38;

    // 0x141b517d2: or rax, r9
    rax = t39;

    // 0x141b517df: imul rcx, rax
    rcx = t40;

    // 0x141b517ed: mul rdx
    rax = t41;
    rdx = t42;

    // 0x141b517f0: add rdx, rcx
    rdx = t43;

    // 0x141b517fd: add rax, rcx
    rax = t44;

    // 0x141b51800: mov r10, rax
    r10 = v4026;

    // 0x141b51814: adc rax, rdx
    rax = t45;

    // 0x141b5181e: mov rax, qword ptr [rbp - 0x68]
    rax = v2814;

    // 0x141b51822: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3163;

    // 0x141b51826: add rax, rcx
    rax = v4070;

    // 0x141b51829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2794;

    // 0x141b5182d: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141b51834: mov rcx, rdx
    rcx = v4080;

    // 0x141b51837: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x141b5183f: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141b5184a: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x141b51852: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x141b51860: mov rsi, qword ptr [rcx + 0xa8]
    rsi = v2315;

    // 0x141b51867: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x141b51875: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x141b51883: mov r8, qword ptr [rcx + 0x150]
    r8 = v2403;

    // 0x141b5189f: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x141b518b5: mov rax, r12
    rax = v2796;

    // 0x141b518b8: sub rax, rdx
    rax = t46;

    // 0x141b518bb: mov r9, qword ptr [rbp - 0x78]
    r9 = v3145;

    // 0x141b518bf: imul rax, r9
    rax = v4222;

    // 0x141b518ca: sub rcx, rdx
    rcx = t47;

    // 0x141b518cd: sub rcx, rax
    rcx = t48;

    // 0x141b518d0: add rax, rdx
    rax = t49;

    // 0x141b518d3: imul rcx, r15
    rcx = v4246;

    // 0x141b518ef: mov rcx, r14
    rcx = v4218;

    // 0x141b5191c: or rdx, rax
    rdx = v4328;

    // 0x141b51933: add rdx, r14
    rdx = v4218;

    // 0x141b51939: mov rcx, r14
    rcx = v4218;

    // 0x141b51951: or rcx, rdx
    rcx = v4389;

    // 0x141b51954: mov rdx, r12
    rdx = v2796;

    // 0x141b51957: sub rdx, rcx
    rdx = v4446;

    // 0x141b5195a: imul rdx, r9
    rdx = v4448;

    // 0x141b5195e: mov r8, r9
    r8 = v4230;

    // 0x141b5197f: sub r9, rcx
    r9 = v4491;

    // 0x141b51982: add rcx, rdx
    rcx = v4456;

    // 0x141b51988: imul r9, r15
    r9 = v4517;

    // 0x141b519a1: mov r10, qword ptr [rbp - 0x20]
    r10 = v3191;

    // 0x141b519ab: imul r12, r8
    r12 = v4553;

    // 0x141b519af: mov rbx, r8
    rbx = v4460;

    // 0x141b519b8: imul rax, r15
    rax = v4575;

    // 0x141b519bc: mov r9, r15
    r9 = v3245;

    // 0x141b519f9: mov r14, qword ptr [rbp - 0x10]
    r14 = v3264;

    // 0x141b519fd: imul rdx, r14
    rdx = v4638;

    // 0x141b51a1e: mov r15, r10
    r15 = v4544;

    // 0x141b51a41: imul rdx, r14
    rdx = v4706;

    // 0x141b51a52: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2814;

    // 0x141b51a56: mov rdx, rsi
    rdx = v4746;

    // 0x141b51a59: xor rdx, rax
    rdx = v4744;

    // 0x141b51a60: mov rcx, rdx
    rcx = v4757;

    // 0x141b51a67: mov r8, rdx
    r8 = v4757;

    // 0x141b51a90: mov rdx, rsi
    rdx = v4746;

    // 0x141b51a93: xor rdx, rax
    rdx = v4810;

    // 0x141b51a9a: mov rcx, rdx
    rcx = v4821;

    // 0x141b51aa1: mov rsi, rdx
    rsi = v4821;

    // 0x141b51aa8: shr rsi, cl
    rsi = v4836;

    // 0x141b51ad2: mov r10, rbx
    r10 = v4565;

    // 0x141b51ad5: imul rcx, rbx
    rcx = v4899;

    // 0x141b51ad9: mov rdx, r9
    rdx = v4587;

    // 0x141b51adc: mov r12, r15
    r12 = v4694;

    // 0x141b51af9: mov rbx, rdx
    rbx = v4917;

    // 0x141b51b03: add rax, rcx
    rax = v4909;

    // 0x141b51b06: mov rcx, rsi
    rcx = v4879;

    // 0x141b51b19: and r13b, byte ptr [rbp - 0x58]
    r13 = t50;

    // 0x141b51b1d: and r13b, r14b
    r13 = t51;

    // 0x141b51b2a: mov r9, qword ptr [rbp - 0x80]
    r9 = v3583;

    // 0x141b51b2e: mov r8, r9
    r8 = v5003;

    // 0x141b51b31: xor r8, rsi
    r8 = t52;

    // 0x141b51b34: imul r8, rsi
    r8 = t53;

    // 0x141b51b38: mov rcx, r8
    rcx = v5014;

    // 0x141b51b3b: shr rcx, 0x3c
    rcx = t54;

    // 0x141b51b3f: mov r15, r8
    r15 = v5014;

    // 0x141b51b42: shr r15, 0x20
    r15 = t55;

    // 0x141b51b46: shr r15, cl
    r15 = t56;

    // 0x141b51b49: movzx ecx, r13b
    rcx = t57;

    // 0x141b51b4d: mov r13, qword ptr [rbp - 0x40]
    r13 = v3871;

    // 0x141b51b51: and r13d, ecx
    r13 = t58;

    // 0x141b51b54: xor r15, r8
    r15 = t59;

    // 0x141b51b57: imul r15, rsi
    r15 = t60;

    // 0x141b51b5b: xor r15, rdi
    r15 = t61;

    // 0x141b51b62: mov r11, qword ptr [rbp - 0x88]
    r11 = v3945;

    // 0x141b51b6d: mov rcx, r15
    rcx = v5068;

    // 0x141b51b70: sub rcx, rax
    rcx = t62;

    // 0x141b51b73: add rax, rdx
    rax = v4959;

    // 0x141b51b76: sub rcx, rdx
    rcx = v5094;

    // 0x141b51b7c: mov r15, r12
    r15 = v4915;

    // 0x141b51b92: imul rsi, rdx
    rsi = v5131;

    // 0x141b51b96: mov rdi, rdx
    rdi = v5139;

    // 0x141b51b99: sub rcx, rsi
    rcx = t63;

    // 0x141b51ba6: add rdx, rcx
    rdx = t64;

    // 0x141b51bbd: imul rdx, r13
    rdx = t65;

    // 0x141b51bc1: mov r8, r13
    r8 = v5050;

    // 0x141b51bc4: add rcx, rdx
    rcx = t66;

    // 0x141b51be6: mov r13, r12
    r13 = v4915;

    // 0x141b51bec: mov r15, r9
    r15 = v5003;

    // 0x141b51bef: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4177;

    // 0x141b51bf6: xor r15, r9
    r15 = t67;

    // 0x141b51bf9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4097;

    // 0x141b51bfd: sub rsi, r15
    rsi = t68;

    // 0x141b51c00: mov r12, r11
    r12 = v5086;

    // 0x141b51c03: or r12, rbx
    r12 = v4946;

    // 0x141b51c0d: mov rax, r12
    rax = v5286;

    // 0x141b51c10: imul rax, rsi
    rax = v5258;

    // 0x141b51c14: mov rcx, r14
    rcx = v5237;

    // 0x141b51c17: sub rcx, r15
    rcx = t69;

    // 0x141b51c1a: sub rcx, rax
    rcx = t70;

    // 0x141b51c1d: sub rsi, rax
    rsi = t71;

    // 0x141b51c20: add rax, r15
    rax = t72;

    // 0x141b51c27: imul rcx, rdi
    rcx = v5309;

    // 0x141b51c2b: add rax, rcx
    rax = t73;

    // 0x141b51c2e: sub rsi, rcx
    rsi = t74;

    // 0x141b51c31: mov rdx, r8
    rdx = v5195;

    // 0x141b51c34: imul rsi, r8
    rsi = t75;

    // 0x141b51c38: add rsi, rax
    rsi = t76;

    // 0x141b51c49: mov rsi, r13
    rsi = v5235;

    // 0x141b51c5c: xor rcx, r9
    rcx = t77;

    // 0x141b51c61: mov r8, r13
    r8 = v5235;

    // 0x141b51c69: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4110;

    // 0x141b51c70: sub rsi, rcx
    rsi = t78;

    // 0x141b51c7b: or r13, rdx
    r13 = v5364;

    // 0x141b51c7e: mov r10, rdx
    r10 = v5364;

    // 0x141b51c85: imul r13, rsi
    r13 = t79;

    // 0x141b51c89: add r13, rcx
    r13 = t80;

    // 0x141b51c99: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4123;

    // 0x141b51c9d: sub rdx, rax
    rdx = t81;

    // 0x141b51caa: add rcx, rdx
    rcx = t82;

    // 0x141b51cba: mov r9, rdi
    r9 = v5145;

    // 0x141b51cbd: or r9, r10
    r9 = t83;

    // 0x141b51cc0: mov rax, r12
    rax = v5286;

    // 0x141b51cc3: or rax, r9
    rax = t84;

    // 0x141b51cca: imul rcx, rax
    rcx = t85;

    // 0x141b51cce: add r8, rcx
    r8 = t86;

    // 0x141b51cdb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2814;

    // 0x141b51cdf: mov r10, rdi
    r10 = v5563;

    // 0x141b51ce2: xor r10, rsi
    r10 = v5561;

    // 0x141b51ce9: mov rcx, r10
    rcx = v5574;

    // 0x141b51cf0: mov rdx, r10
    rdx = v5574;

    // 0x141b51cf7: shr rdx, cl
    rdx = v5589;

    // 0x141b51d04: mov rax, rdi
    rax = v5563;

    // 0x141b51d07: xor rax, r11
    rax = v5603;

    // 0x141b51d0e: mov rcx, rax
    rcx = v5614;

    // 0x141b51d15: mov rbx, rax
    rbx = v5614;

    // 0x141b51d47: mov r10, rdi
    r10 = v5563;

    // 0x141b51d4a: xor r10, rax
    r10 = v5681;

    // 0x141b51d51: mov rcx, r10
    rcx = v5692;

    // 0x141b51d58: mov r11, r10
    r11 = v5692;

    // 0x141b51d83: mov r11, rdi
    r11 = v5563;

    // 0x141b51d86: xor r11, rax
    r11 = v5748;

    // 0x141b51d8d: mov rcx, r11
    rcx = v5759;

    // 0x141b51d94: mov rbx, r11
    rbx = v5759;

    // 0x141b51d9e: or r10, rsi
    r10 = v5674;

    // 0x141b51db8: mov rsi, rdi
    rsi = v5563;

    // 0x141b51dbb: mov rax, rdi
    rax = v5563;

    // 0x141b51dbe: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4218;

    // 0x141b51dc5: sub rax, rbx
    rax = v5824;

    // 0x141b51dc8: mov r11, qword ptr [rbp - 0x78]
    r11 = v3145;

    // 0x141b51dd2: or rcx, r10
    rcx = v5788;

    // 0x141b51dd5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x141b51dd9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5197;

    // 0x141b51de0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5370;

    // 0x141b51df0: mov r8, rcx
    r8 = v5856;

    // 0x141b51df6: mov rcx, rsi
    rcx = v5822;

    // 0x141b51df9: mov r13, rsi
    r13 = v5822;

    // 0x141b51e03: or rcx, rdx
    rcx = v5908;

    // 0x141b51e18: sub rdx, rcx
    rdx = v5930;

    // 0x141b51e20: sub rax, r11
    rax = v5828;

    // 0x141b51e23: add rcx, rdx
    rcx = v5944;

    // 0x141b51e26: sub rax, rdx
    rax = v5948;

    // 0x141b51e2d: add rax, rcx
    rax = v5956;

    // 0x141b51e30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3191;

    // 0x141b51e3a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4529;

    // 0x141b51e4f: add rax, rbx
    rax = v5826;

    // 0x141b51e5f: mov rcx, rsi
    rcx = v6001;

    // 0x141b51e76: or rcx, rax
    rcx = v6035;

    // 0x141b51e79: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4164;

    // 0x141b51e80: sub rdx, rcx
    rdx = v6081;

    // 0x141b51e83: mov rax, rdx
    rax = v6083;

    // 0x141b51e86: mov rbx, r12
    rbx = v5286;

    // 0x141b51e90: imul rax, r12
    rax = v6091;

    // 0x141b51e94: sub r14, rcx
    r14 = v5237;

    // 0x141b51e97: add rcx, rax
    rcx = v6106;

    // 0x141b51e9a: sub r14, rax
    r14 = t87;

    // 0x141b51e9d: sub rdx, rax
    rdx = t88;

    // 0x141b51ea0: imul r14, qword ptr [rbp - 0x30]
    r14 = v6126;

    // 0x141b51ea5: add rcx, r14
    rcx = t89;

    // 0x141b51ea8: sub rdx, r14
    rdx = t90;

    // 0x141b51eab: imul rdx, qword ptr [rbp - 0x40]
    rdx = t91;

    // 0x141b51eb0: add rdx, rcx
    rdx = t92;

    // 0x141b51eba: mov rax, qword ptr [rbp - 0x80]
    rax = v3583;

    // 0x141b51ebe: sub rax, r15
    rax = t93;

    // 0x141b51ec1: imul rax, qword ptr [rbp - 0x50]
    rax = t94;

    // 0x141b51ec6: add rax, r15
    rax = t95;

    // 0x141b51ed0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4049;

    // 0x141b51ed7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4190;

    // 0x141b51ee2: mov rax, qword ptr [rbp - 0xf0]
    rax = v4026;

    // 0x141b51eec: add rdx, rcx
    rdx = v6222;

    // 0x141b51eef: add rdx, qword ptr [rbp - 0xf8]
    rdx = v4268;

    // 0x141b51f09: mov r8, r13
    r8 = v5912;

    // 0x141b51f0f: mov r12, r13
    r12 = v5912;

    // 0x141b51f20: mov rdi, rdx
    rdi = v6298;

    // 0x141b51f32: add rdi, rax
    rdi = v6311;

    // 0x141b51f3c: mov r10, r15
    r10 = v6334;

    // 0x141b51f43: add r10, rdi
    r10 = v6326;

    // 0x141b51f53: add rcx, rcx
    rcx = v6357;

    // 0x141b51f60: add rax, r10
    rax = v6372;

    // 0x141b51f63: mov r11, rax
    r11 = v6374;

    // 0x141b51f66: sub rax, rcx
    rax = v6374;

    // 0x141b51f69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4203;

    // 0x141b51f6d: sub rcx, qword ptr [rbp - 0x90]
    rcx = t96;

    // 0x141b51f78: imul rbx, rcx
    rbx = v6394;

    // 0x141b51f9c: mov r9, r14
    r9 = v6426;

    // 0x141b51fa7: mov rcx, r13
    rcx = v5912;

    // 0x141b5202e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4136;

    // 0x141b52035: sub rax, rcx
    rax = t97;

    // 0x141b52038: sub rax, rbx
    rax = t98;

    // 0x141b5203b: add rax, r9
    rax = t99;

    // 0x141b5203e: add rcx, rbx
    rcx = t100;

    // 0x141b52041: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6394;

    // 0x141b52048: mov r8, qword ptr [rbp - 0x30]
    r8 = v5145;

    // 0x141b5204c: imul rax, r8
    rax = v6697;

    // 0x141b52050: add rcx, rax
    rcx = t101;

    // 0x141b52053: sub rdx, rax
    rdx = t102;

    // 0x141b52056: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5364;

    // 0x141b5205a: imul rdx, rdi
    rdx = t103;

    // 0x141b5205e: add rdx, rcx
    rdx = t104;

    // 0x141b52061: mov r12, qword ptr [rbp - 0x70]
    r12 = v2794;

    // 0x141b52077: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4850;

    // 0x141b52081: imul rax, qword ptr [rbp - 0xc0]
    rax = v6776;

    // 0x141b5208c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4879;

    // 0x141b520a8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5068;

    // 0x141b520ac: sub rdx, rax
    rdx = t105;

    // 0x141b520af: sub rdx, rcx
    rdx = v6822;

    // 0x141b520b2: mov rsi, rdx
    rsi = v6830;

    // 0x141b520bf: add rdx, rsi
    rdx = t106;

    // 0x141b520c6: add rax, rcx
    rax = v6850;

    // 0x141b520d6: imul rdx, rdi
    rdx = t107;

    // 0x141b520da: add rcx, rdx
    rcx = t108;

    // 0x141b520ef: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5286;

    // 0x141b520f6: imul rax, rdx
    rax = v6899;

    // 0x141b52104: imul rdx, rcx
    rdx = v6907;

    // 0x141b52115: imul rcx, r8
    rcx = v6915;

    // 0x141b5211c: mov rsi, rdx
    rsi = v6927;

    // 0x141b5212c: imul rdx, rdi
    rdx = t109;

    // 0x141b5213a: add rax, rdx
    rax = t110;

    // 0x141b52147: add rcx, rax
    rcx = t111;

    // 0x141b5214a: add rcx, qword ptr [rbp - 0x10]
    rcx = t112;

    // 0x141b52155: pop rbp
    rbp = v2057;

    // 0x14049d318: mov rsp, r12
    rsp = v6759;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5871;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5473;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5553;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5976;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6166;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6199;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6751;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7019;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7025;

    // 0x14000fb9f: imul r10, r9
    r10 = t113;

    // 0x14000fba3: mov rbx, r10
    rbx = v7161;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t114;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7161;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t115;

    // 0x14000fbb1: shr rbx, cl
    rbx = t116;

    // 0x14000fbb4: xor rbx, r10
    rbx = t117;

    // 0x14000fbb7: imul rbx, r9
    rbx = t118;

    // 0x14000fbbb: xor rbx, r8
    rbx = t119;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t120;

    // 0x14000fbe2: xor rdi, r8
    rdi = t121;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t122;

    // 0x14000fbe8: imul rbx, rax
    rbx = t123;

    // 0x14000fbf3: sub rax, rbx
    rax = t124;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v7236;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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

    // 0x140438fd2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140179459: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017946a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b513fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b514c2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2910;

    // 0x141b514db: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x141b51523: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b51529: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3128;

    // 0x141b51537: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3145;

    // 0x141b5153f: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3163;

    // 0x141b51546: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141b5155d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x588fb7263189a9aa;

    // 0x141b51560: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3191;

    // 0x141b51587: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3dc5a9300edef0a6;

    // 0x141b5158d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x141b515ff: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2814;

    // 0x141b51632: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3386;

    // 0x141b5168c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xda74f68d30a4e9d2;

    // 0x141b51702: cmp rax, rcx
    *(bytes<0>*)<sym> = t209;

    // 0x141b51716: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t210;
    *(uint8_t*)0x7fff001fedb6 = t211;
    *(uint8_t*)0x7fff001fedb5 = t212;
    *(uint8_t*)0x7fff001fedb4 = t213;
    *(uint8_t*)0x7fff001fedb3 = t214;
    *(uint8_t*)0x7fff001fedb2 = t215;
    *(uint8_t*)0x7fff001fedb1 = t216;
    *(uint64_t*)0x7fff001fedb0 = v3583;

    // 0x141b51746: cmp r10, rax
    *(bytes<0>*)<sym> = t217;

    // 0x141b51787: cmp r10, rax
    *(bytes<0>*)<sym> = t218;

    // 0x141b51790: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3871;

    // 0x141b517bd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3945;

    // 0x141b517cc: movzx eax, bl
    *(bytes<0>*)<sym> = t219;
    *(bytes<0>*)<sym> = t220;

    // 0x141b517cf: and eax, r13d
    *(bytes<0>*)<sym> = t221;

    // 0x141b51803: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t222;
    *(uint8_t*)0x7fff001fed46 = t223;
    *(uint8_t*)0x7fff001fed45 = t224;
    *(uint8_t*)0x7fff001fed44 = t225;
    *(uint8_t*)0x7fff001fed43 = t226;
    *(uint8_t*)0x7fff001fed42 = t227;
    *(uint8_t*)0x7fff001fed41 = t228;
    *(uint64_t*)0x7fff001fed40 = v4026;

    // 0x141b51817: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t229;
    *(uint8_t*)0x7fff001fed2e = t230;
    *(uint8_t*)0x7fff001fed2d = t231;
    *(uint8_t*)0x7fff001fed2c = t232;
    *(uint8_t*)0x7fff001fed2b = t233;
    *(uint8_t*)0x7fff001fed2a = t234;
    *(uint8_t*)0x7fff001fed29 = t235;
    *(uint64_t*)0x7fff001fed28 = v4049;

    // 0x141b51830: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xcb;
    *(uint8_t*)0x7fff001fedfe = 0x76;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x25;
    *(uint8_t*)0x7fff001fedfb = 0x9;
    *(uint8_t*)0x7fff001fedfa = 0x99;
    *(uint8_t*)0x7fff001fedf9 = 0x99;
    *(uint64_t*)0x7fff001fedf8 = v4082;

    // 0x141b5183b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t236;
    *(uint8_t*)0x7fff001fee1e = t237;
    *(uint8_t*)0x7fff001fee1d = t238;
    *(uint8_t*)0x7fff001fee1c = t239;
    *(uint8_t*)0x7fff001fee1b = t240;
    *(uint8_t*)0x7fff001fee1a = t241;
    *(uint8_t*)0x7fff001fee19 = t242;
    *(uint64_t*)0x7fff001fee18 = v4097;

    // 0x141b51843: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t243;
    *(uint8_t*)0x7fff001fed7e = t244;
    *(uint8_t*)0x7fff001fed7d = t245;
    *(uint8_t*)0x7fff001fed7c = t246;
    *(uint8_t*)0x7fff001fed7b = t247;
    *(uint8_t*)0x7fff001fed7a = t248;
    *(uint8_t*)0x7fff001fed79 = t249;
    *(uint64_t*)0x7fff001fed78 = v4110;

    // 0x141b5184e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t250;
    *(uint8_t*)0x7fff001fede6 = t251;
    *(uint8_t*)0x7fff001fede5 = t252;
    *(uint8_t*)0x7fff001fede4 = t253;
    *(uint8_t*)0x7fff001fede3 = t254;
    *(uint8_t*)0x7fff001fede2 = t255;
    *(uint8_t*)0x7fff001fede1 = t256;
    *(uint64_t*)0x7fff001fede0 = v4123;

    // 0x141b51859: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t257;
    *(uint8_t*)0x7fff001feda6 = t258;
    *(uint8_t*)0x7fff001feda5 = t259;
    *(uint8_t*)0x7fff001feda4 = t260;
    *(uint8_t*)0x7fff001feda3 = t261;
    *(uint8_t*)0x7fff001feda2 = t262;
    *(uint8_t*)0x7fff001feda1 = t263;
    *(uint64_t*)0x7fff001feda0 = v4136;

    // 0x141b5186e: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v4151;

    // 0x141b5187c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t264;
    *(uint8_t*)0x7fff001fed4e = t265;
    *(uint8_t*)0x7fff001fed4d = t266;
    *(uint8_t*)0x7fff001fed4c = t267;
    *(uint8_t*)0x7fff001fed4b = t268;
    *(uint8_t*)0x7fff001fed4a = t269;
    *(uint8_t*)0x7fff001fed49 = t270;
    *(uint64_t*)0x7fff001fed48 = v4164;

    // 0x141b5188a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t271;
    *(uint8_t*)0x7fff001fed8e = t272;
    *(uint8_t*)0x7fff001fed8d = t273;
    *(uint8_t*)0x7fff001fed8c = t274;
    *(uint8_t*)0x7fff001fed8b = t275;
    *(uint8_t*)0x7fff001fed8a = t276;
    *(uint8_t*)0x7fff001fed89 = t277;
    *(uint64_t*)0x7fff001fed88 = v4177;

    // 0x141b51898: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4190;

    // 0x141b518a6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t278;
    *(uint8_t*)0x7fff001fee0e = t279;
    *(uint8_t*)0x7fff001fee0d = t280;
    *(uint8_t*)0x7fff001fee0c = t281;
    *(uint8_t*)0x7fff001fee0b = t282;
    *(uint8_t*)0x7fff001fee0a = t283;
    *(uint8_t*)0x7fff001fee09 = t284;
    *(uint64_t*)0x7fff001fee08 = v4203;

    // 0x141b518de: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4268;

    // 0x141b518f5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4287;

    // 0x141b51912: cmp rcx, rax
    *(bytes<0>*)<sym> = v4314;

    // 0x141b5192c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4218;

    // 0x141b51940: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4398;

    // 0x141b51947: cmp rdx, rax
    *(bytes<0>*)<sym> = v4389;

    // 0x141b5196b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4149;

    // 0x141b51990: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4529;

    // 0x141b519c9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x3dc5a9300edef0a5;

    // 0x141b519cc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b51a7b: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v4736;

    // 0x141b51aaf: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x6d;
    *(uint8_t*)0x7fff001fed56 = 0x64;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0x15;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0x95;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v4850;

    // 0x141b51ac1: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xd;
    *(uint8_t*)0x7fff001fedd6 = 0xba;
    *(uint8_t*)0x7fff001fedd5 = 0xeb;
    *(uint8_t*)0x7fff001fedd4 = 0xb4;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0x15;
    *(uint8_t*)0x7fff001fedd1 = 0x45;
    *(uint64_t*)0x7fff001fedd0 = v4879;

    // 0x141b51afc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4917;

    // 0x141b51b49: movzx ecx, r13b
    *(bytes<0>*)<sym> = t285;
    *(bytes<0>*)<sym> = t286;

    // 0x141b51b51: and r13d, ecx
    *(bytes<0>*)<sym> = t287;

    // 0x141b51b5e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t288;
    *(uint8_t*)0x7fff001fedde = t289;
    *(uint8_t*)0x7fff001feddd = t290;
    *(uint8_t*)0x7fff001feddc = t291;
    *(uint8_t*)0x7fff001feddb = t292;
    *(uint8_t*)0x7fff001fedda = t293;
    *(uint8_t*)0x7fff001fedd9 = t294;
    *(uint64_t*)0x7fff001fedd8 = v5068;

    // 0x141b51bc7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
    *(uint64_t*)0x7fff001fee20 = v5197;

    // 0x141b51c06: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5268;

    // 0x141b51c23: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5145;

    // 0x141b51c3b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t302;
    *(uint8_t*)0x7fff001fee1e = t303;
    *(uint8_t*)0x7fff001fee1d = t304;
    *(uint8_t*)0x7fff001fee1c = t305;
    *(uint8_t*)0x7fff001fee1b = t306;
    *(uint8_t*)0x7fff001fee1a = t307;
    *(uint8_t*)0x7fff001fee19 = t308;
    *(uint64_t*)0x7fff001fee18 = v5370;

    // 0x141b51c81: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t309;
    *(uint8_t*)0x7fff001fedf6 = t310;
    *(uint8_t*)0x7fff001fedf5 = t311;
    *(uint8_t*)0x7fff001fedf4 = t312;
    *(uint8_t*)0x7fff001fedf3 = t313;
    *(uint8_t*)0x7fff001fedf2 = t314;
    *(uint8_t*)0x7fff001fedf1 = t315;
    *(uint64_t*)0x7fff001fedf0 = v5364;

    // 0x141b51cc6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t316;
    *(uint8_t*)0x7fff001fede6 = t317;
    *(uint8_t*)0x7fff001fede5 = t318;
    *(uint8_t*)0x7fff001fede4 = t319;
    *(uint8_t*)0x7fff001fede3 = t320;
    *(uint8_t*)0x7fff001fede2 = t321;
    *(uint8_t*)0x7fff001fede1 = t322;
    *(uint64_t*)0x7fff001fede0 = v5531;

    // 0x141b51ddd: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t323;
    *(uint8_t*)0x7fff001fee46 = t324;
    *(uint8_t*)0x7fff001fee45 = t325;
    *(uint8_t*)0x7fff001fee44 = t326;
    *(uint8_t*)0x7fff001fee43 = t327;
    *(uint8_t*)0x7fff001fee42 = t328;
    *(uint8_t*)0x7fff001fee41 = t329;
    *(uint64_t*)0x7fff001fee40 = v5858;

    // 0x141b51de4: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
    *(uint64_t*)0x7fff001fee48 = v5871;

    // 0x141b51de8: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v5473;

    // 0x141b51dec: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
    *(uint64_t*)0x7fff001fee90 = v5553;

    // 0x141b51e45: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5976;

    // 0x141b51e65: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = v6035;

    // 0x141b51e89: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5286;

    // 0x141b51eb3: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
    *(uint64_t*)0x7fff001fef40 = v6166;

    // 0x141b51ec9: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
    *(uint64_t*)0x7fff001fef98 = v6199;

    // 0x141b51ef6: mov qword ptr [r8 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6241;

    // 0x141b51efd: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6228;

    // 0x141b51f2e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6311;

    // 0x141b51f74: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v6394;

    // 0x141b51fc6: cmp qword ptr [rbp - 0x20], rdi
    *(bytes<0>*)<sym> = v6311;

    // 0x141b51fef: cmp r14, rdi
    *(bytes<0>*)<sym> = v6426;

    // 0x141b5200a: cmp r11, r10
    *(bytes<0>*)<sym> = v6442;

    // 0x141b5201d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b52065: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v6751;

    // 0x141b520dd: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v6880;

    // 0x14049d31b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14049d320;

    // 0x14049d328: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x14049d32c;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v7031;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v7039;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v7071;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v7069;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff077 = t414;
    *(uint8_t*)0x7fff001ff076 = t415;
    *(uint8_t*)0x7fff001ff075 = t416;
    *(uint8_t*)0x7fff001ff074 = t417;
    *(uint8_t*)0x7fff001ff073 = t418;
    *(uint8_t*)0x7fff001ff072 = t419;
    *(uint8_t*)0x7fff001ff071 = t420;
    *(uint64_t*)0x7fff001ff070 = v7075;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0xd8421b1babeb1250: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t421;
    *(uint8_t*)0xd8421b1babeb1250 = t421;

    // 0xd8421b1babeb1252: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t422;
    *(uint8_t*)0xd8421b1babeb1250 = t422;

    // 0xd8421b1babeb1254: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t423;
    *(uint8_t*)0xd8421b1babeb1250 = t423;

    // 0xd8421b1babeb1256: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t424;
    *(uint8_t*)0xd8421b1babeb1250 = t424;

    // 0xd8421b1babeb1258: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t425;
    *(uint8_t*)0xd8421b1babeb1250 = t425;

    // 0xd8421b1babeb125a: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t426;
    *(uint8_t*)0xd8421b1babeb1250 = t426;

    // 0xd8421b1babeb125c: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t427;
    *(uint8_t*)0xd8421b1babeb1250 = t427;

    // 0xd8421b1babeb125e: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t428;
    *(uint8_t*)0xd8421b1babeb1250 = t428;

    // 0xd8421b1babeb1260: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t429;
    *(uint8_t*)0xd8421b1babeb1250 = t429;

    // 0xd8421b1babeb1262: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t430;
    *(uint8_t*)0xd8421b1babeb1250 = t430;

    // 0xd8421b1babeb1264: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t431;
    *(uint8_t*)0xd8421b1babeb1250 = t431;

    // 0xd8421b1babeb1266: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t432;
    *(uint8_t*)0xd8421b1babeb1250 = t432;

    // 0xd8421b1babeb1268: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t433;
    *(uint8_t*)0xd8421b1babeb1250 = t433;

    // 0xd8421b1babeb126a: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t434;
    *(uint8_t*)0xd8421b1babeb1250 = t434;

    // 0xd8421b1babeb126c: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t435;
    *(uint8_t*)0xd8421b1babeb1250 = t435;

    // 0xd8421b1babeb126e: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t436;
    *(uint8_t*)0xd8421b1babeb1250 = t436;

    // 0xd8421b1babeb1270: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t437;
    *(uint8_t*)0xd8421b1babeb1250 = t437;

    // 0xd8421b1babeb1272: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t438;
    *(uint8_t*)0xd8421b1babeb1250 = t438;

    // 0xd8421b1babeb1274: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t439;
    *(uint8_t*)0xd8421b1babeb1250 = t439;

    // 0xd8421b1babeb1276: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t440;
    *(uint8_t*)0xd8421b1babeb1250 = t440;

    // 0xd8421b1babeb1278: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t441;
    *(uint8_t*)0xd8421b1babeb1250 = t441;

    // 0xd8421b1babeb127a: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t442;
    *(uint8_t*)0xd8421b1babeb1250 = t442;

    // 0xd8421b1babeb127c: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t443;
    *(uint8_t*)0xd8421b1babeb1250 = t443;

    // 0xd8421b1babeb127e: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t444;
    *(uint8_t*)0xd8421b1babeb1250 = t444;

    // 0xd8421b1babeb1280: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t445;
    *(uint8_t*)0xd8421b1babeb1250 = t445;

    // 0xd8421b1babeb1282: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t446;
    *(uint8_t*)0xd8421b1babeb1250 = t446;

    // 0xd8421b1babeb1284: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t447;
    *(uint8_t*)0xd8421b1babeb1250 = t447;

    // 0xd8421b1babeb1286: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t448;
    *(uint8_t*)0xd8421b1babeb1250 = t448;

    // 0xd8421b1babeb1288: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t449;
    *(uint8_t*)0xd8421b1babeb1250 = t449;

    // 0xd8421b1babeb128a: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t450;
    *(uint8_t*)0xd8421b1babeb1250 = t450;

    // 0xd8421b1babeb128c: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t451;
    *(uint8_t*)0xd8421b1babeb1250 = t451;

    // 0xd8421b1babeb128e: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t452;
    *(uint8_t*)0xd8421b1babeb1250 = t452;

    // 0xd8421b1babeb1290: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t453;
    *(uint8_t*)0xd8421b1babeb1250 = t453;

    // 0xd8421b1babeb1292: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t454;
    *(uint8_t*)0xd8421b1babeb1250 = t454;

    // 0xd8421b1babeb1294: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t455;
    *(uint8_t*)0xd8421b1babeb1250 = t455;

    // 0xd8421b1babeb1296: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t456;
    *(uint8_t*)0xd8421b1babeb1250 = t456;

    // 0xd8421b1babeb1298: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t457;
    *(uint8_t*)0xd8421b1babeb1250 = t457;

    // 0xd8421b1babeb129a: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t458;
    *(uint8_t*)0xd8421b1babeb1250 = t458;

    // 0xd8421b1babeb129c: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t459;
    *(uint8_t*)0xd8421b1babeb1250 = t459;

    // 0xd8421b1babeb129e: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t460;
    *(uint8_t*)0xd8421b1babeb1250 = t460;

    // 0xd8421b1babeb12a0: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t461;
    *(uint8_t*)0xd8421b1babeb1250 = t461;

    // 0xd8421b1babeb12a2: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t462;
    *(uint8_t*)0xd8421b1babeb1250 = t462;

    // 0xd8421b1babeb12a4: add byte ptr [rax], al
    *(uint8_t*)0xd8421b1babeb1250 = t463;
    *(uint8_t*)0xd8421b1babeb1250 = t463;
```
