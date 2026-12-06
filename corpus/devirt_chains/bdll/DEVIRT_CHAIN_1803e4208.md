# Devirtualized pseudocode — chain bdll_1803e4208

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4208` |
| seed | `0xa086479b88b5849e` |
| insns_emulated | `3684` |
| expected_insns | `980` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9ce34adf57893a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 953 |
| raw mem_writes | 6601 |
| stmts after lifting | 2462 |
| constant-only writes before fold | 1192 |
| constant-only writes after fold  | 1192 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xb9ce34adf5787f70
   rcx = 0x451f6e320bad858e
   rdx = 0x17d087cc3898d1e0
   r12 = 0x87bdfb63775e79db
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9ce34adf57893aa
```

## CSE common sub-expressions

```
    t1 = (v2874 - v2872)
    t2 = (0x10 + v2872)
    t3 = (v3171 & v3169)
    t4 = (v2872 >> 0x23)
    t5 = zext<?>(v3195)
    t6 = (v3196 << 0x23)
    t7 = (v3204 | v3173)
    t8 = (v3254 - v3051)
    t9 = (v3275 + v3051)
   t10 = (v3281 - v3211)
   t11 = (v3496 ^ v3494)
   t12 = (v3498 * v3494)
   t13 = (v3509 >> 0x3c)
   t14 = (v3518 >> 0x20)
   t15 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t16 = (v3527 ^ v3505)
   t17 = (v3543 ^ v3541)
   t18 = (v3545 * v3541)
   t19 = (v3556 >> 0x3c)
   t20 = (v3565 >> 0x20)
   t21 = (v3567 >> (zext<64>(extract<7:0>(v3558)) & 0x3f))
   t22 = (v3534 * v3494)
   t23 = (v3574 ^ v3552)
   t24 = (v3585 * v3541)
   t25 = (v3592 ^ v3581)
   t26 = (v3605 ^ v3603)
   t27 = (v3607 * v3603)
   t28 = (v3618 >> 0x3c)
   t29 = (v3627 >> 0x20)
   t30 = (v3629 >> (zext<64>(extract<7:0>(v3620)) & 0x3f))
   t31 = (v3643 + v3596)
   t32 = (v3636 ^ v3614)
   t33 = (v3653 * v3603)
   t34 = (v3660 ^ v3581)
   t35 = (v3671 ^ v3664)
   t36 = (v3682 ^ v3680)
   t37 = (v3684 * v3680)
   t38 = (v3695 >> 0x3c)
   t39 = (v3704 >> 0x20)
   t40 = (v3706 >> (zext<64>(extract<7:0>(v3697)) & 0x3f))
   t41 = (v3713 ^ v3691)
   t42 = (v3720 * v3680)
   t43 = (v3727 ^ v3581)
   t44 = (v3738 ^ v3731)
   t45 = (v3749 ^ v3747)
   t46 = (v3751 * v3747)
   t47 = (v3762 >> 0x3c)
   t48 = (v3771 >> 0x20)
   t49 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t50 = (v3780 ^ v3758)
   t51 = (v3787 * v3747)
   t52 = (v3794 ^ v3581)
   t53 = (v3252 - v3092)
   t54 = (v3824 + v3092)
   t55 = (v3828 - v3211)
   t56 = concat(0x0, ((v3875 == 1) ? 0x1 : 0x0))
   t57 = (v3740 | v3673)
   t58 = concat(0x0, ((v3893 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3897)
   t60 = (v3645 * v3898)
   t61 = (v3944 - v3916)
   t62 = (v3946 + 0x1254a)
   t63 = (v3964 ^ v3962)
   t64 = (v3966 * v3962)
   t65 = (v3977 >> 0x3c)
   t66 = (v3986 >> 0x20)
   t67 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t68 = (v3995 ^ v3973)
   t69 = (v4014 * v3962)
   t70 = (v4027 ^ v4025)
   t71 = (v4029 * v4025)
   t72 = (v4040 >> 0x3c)
   t73 = (v4049 >> 0x20)
   t74 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t75 = (v4058 ^ v4036)
   t76 = (v4065 * v4025)
   t77 = (v4085 - v4006)
   t78 = (v4072 ^ v4021)
   t79 = concat(0x0, ((v4127 == 1) ? 0x1 : 0x0))
   t80 = (v4137 ^ v4135)
   t81 = (v4139 * v4135)
   t82 = (v4150 >> 0x3c)
   t83 = (v4159 >> 0x20)
   t84 = (v4161 >> (zext<64>(extract<7:0>(v4152)) & 0x3f))
   t85 = (v4168 ^ v4146)
   t86 = (v4175 * v4135)
   t87 = (v4182 ^ v4021)
   t88 = concat(0x8c9217172f25e3, ((v4201 == 1) ? 0x1 : 0x0))
   t89 = (v4211 ^ v4209)
   t90 = (v4213 * v4209)
   t91 = (v4224 >> 0x3c)
   t92 = (v4233 >> 0x20)
   t93 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t94 = (v4242 ^ v4220)
   t95 = (v4249 * v4209)
   t96 = (v4256 ^ v4021)
   t97 = concat(extract<63:8>(v3798), ((v4275 == 1) ? 0x1 : 0x0))
   t98 = (v2844 ^ v4283)
   t99 = (v4285 * v4283)
  t100 = (v4296 >> 0x3c)
  t101 = (v4305 >> 0x20)
  t102 = (v4307 >> (zext<64>(extract<7:0>(v4298)) & 0x3f))
  t103 = (v4314 ^ v4292)
  t104 = (v4321 * v4283)
  t105 = (v4328 ^ v4021)
  t106 = (v4350 - v4006)
  t107 = (v4410 + v4360)
  t108 = concat(0x8c9217172f25e3, (((v4201 == 1) ? 0x1 : 0x0) & ((v4127 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x8c9217172f25e3, ((((v4201 == 1) ? 0x1 : 0x0) & ((v4127 == 1) ? 0x1 : 0x0)) & ((v4275 == 1) ? 0x1 : 0x0)))
  t110 = zext<?>(v4497)
  t111 = (v4550 - v4548)
  t112 = (v4855 - v4006)
  t113 = (v4889 + v4881)
  t114 = (v4948 - v4940)
  t115 = (v4006 + v2831)
  t116 = (v4990 + v4982)
  t117 = (v5038 - v4602)
  t118 = (v5052 + v5040)
  t119 = (v5064 | v5066)
  t120 = (v5056 + v5066)
  t121 = (v5075 - v5068)
  t122 = zext<?>(v5102)
  t123 = (v5103 + v5092)
  t124 = zext<?>(v5112)
  t125 = (v5110 - v5113)
  t126 = (v5139 >> 0x28)
  t127 = zext<?>(v5148)
  t128 = zext<?>(v5161)
  t129 = (v5172 - v5170)
  t130 = (v5182 * v5174)
  t131 = (v5190 & v5188)
  t132 = (v5090 & v5188)
  t133 = (v5100 & v5188)
  t134 = (v5120 & v5188)
  t135 = (v5066 >> 0x28)
  t136 = zext<?>(v5229)
  t137 = concat(0x0, (((~(v5246) & ~(v5250)) == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v5263) & ~(v5267)) == 1) ? 0x1 : 0x0))
  t139 = (v5122 & v5188)
  t140 = zext<?>(v5286)
  t141 = zext<?>(v5295)
  t142 = zext<?>(v5312)
  t143 = zext<?>(v5321)
  t144 = (v5322 << 0x28)
  t145 = (v5184 + v5170)
  t146 = (v5271 - v5337)
  t147 = (v5350 + v5330)
  t148 = (v5174 - v5184)
  t149 = zext<?>(v5387)
  t150 = zext<?>(v5390)
  t151 = zext<?>(v5405)
  t152 = zext<?>(v5414)
  t153 = zext<?>(v5422)
  t154 = zext<?>(v5425)
  t155 = zext<?>(v5436)
  t156 = zext<?>(v5447)
  t157 = zext<?>(v5456)
  t158 = zext<?>(v5459)
  t159 = zext<?>(v5469)
  t160 = zext<?>(v5477)
  t161 = zext<?>(v5487)
  t162 = (v5505 >> 0x19)
  t163 = zext<?>(v5514)
  t164 = zext<?>(v5527)
  t165 = zext<?>(v5649)
  t166 = zext<?>(v5652)
  t167 = zext<?>(v5660)
  t168 = zext<?>(v5668)
  t169 = zext<?>(v5676)
  t170 = zext<?>(v5684)
  t171 = zext<?>(v5692)
  t172 = zext<?>(v5700)
  t173 = (v5708 >> 0x19)
  t174 = zext<?>(v5717)
  t175 = zext<?>(v5720)
  t176 = zext<?>(v5737)
  t177 = concat(0x0, (((~(v5754) & ~(v5758)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v5797)
  t180 = zext<?>(v5807)
  t181 = zext<?>(v5818)
  t182 = zext<?>(v5833)
  t183 = zext<?>(v5842)
  t184 = zext<?>(v5853)
  t185 = concat(0x0, (((~(v5877) & ~(v5881)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5885)
  t187 = zext<?>(v5894)
  t188 = concat(0x0, (((~(v5911) & ~(v5915)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v5919)
  t190 = zext<?>(v5933)
  t191 = zext<?>(v5941)
  t192 = zext<?>(v5946)
  t193 = concat(0x0, (((~(v5963) & ~(v5967)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v5994)
  t195 = zext<?>(v6003)
  t196 = zext<?>(v6012)
  t197 = (v6004 << 0x19)
  t198 = (v5701 | v6020)
  t199 = (v6043 >> 0x32)
  t200 = zext<?>(v6052)
  t201 = zext<?>(v6065)
  t202 = (v6074 >> 0x32)
  t203 = zext<?>(v6096)
  t204 = concat(0x0, (((~(v6113) & ~(v6117)) == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((v6150 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6154)
  t207 = zext<?>(v6162)
  t208 = concat(0x0, ((v6183 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6187)
  t210 = concat(0x0, (((~(v6206) & ~(v6210)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6214)
  t212 = concat(0x0, (((~(v6231) & ~(v6235)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6239)
  t214 = zext<?>(v6242)
  t215 = zext<?>(v6251)
  t216 = concat(0x0, ((v6272 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6276)
  t218 = zext<?>(v6284)
  t219 = concat(0x0, (((~(v6301) & ~(v6305)) == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((v6321 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6325)
  t222 = zext<?>(v6333)
  t223 = zext<?>(v6341)
  t224 = zext<?>(v6350)
  t225 = zext<?>(v6359)
  t226 = zext<?>(v6368)
  t227 = zext<?>(v6377)
  t228 = zext<?>(v6386)
  t229 = (v6395 & v6027)
  t230 = (v6397 - v5337)
  t231 = (v6387 << 0x32)
  t232 = (v6412 + v6420)
  t233 = (v6536 * v6538)
  t234 = (v6546 - v6540)
  t235 = (v6554 + v3396)
  t236 = (v6534 + v6562)
  t237 = (v6631 - v6540)
  t238 = (v6657 - v6540)
  t239 = (v6639 - v6540)
  t240 = (v6540 + v6572)
  t241 = (v6707 - v6700)
  t242 = (v6717 * v6538)
  t243 = (v6723 - v6700)
  t244 = (v6725 - v6719)
  t245 = (v6709 - v6719)
  t246 = (v6719 + v6700)
  t247 = (v6888 - v6890)
  t248 = (v6911 - v6890)
  t249 = (v6890 + v6907)
  t250 = (v6913 - v6907)
  t251 = (v6892 - v6907)
  t252 = (v7026 * v7035)
  t253 = (v7043 + v6700)
  t254 = (v6599 + v6562)
  t255 = concat(0x0, ((v4275 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((v4275 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, ((((v4275 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)) & ((v4127 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v7346)
  t259 = (v7799 + v4332)
  t260 = (v7964 + v5017)
  t261 = (v8182 * v8180)
  t262 = (v8188 >> 0x20)
  t263 = (v8197 >> 0x3c)
  t264 = (v8190 >> (zext<64>(extract<7:0>(v8199)) & 0x3f))
  t265 = (v8206 ^ v8184)
  t266 = (v8213 * v8180)
  t267 = (v8220 ^ v8022)
  t268 = (v8248 * v8224)
  t269 = (v8254 ^ v8022)
  t270 = (v8256 ^ v8250)
  t271 = (v8270 * v8224)
  t272 = (v8276 ^ v8272)
  t273 = (v8224 * v8178)
  t274 = (v8315 - v8311)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2247)
  t332 = extract<55:48>(v2247)
  t333 = extract<47:40>(v2247)
  t334 = extract<39:32>(v2247)
  t335 = extract<31:24>(v2247)
  t336 = extract<23:16>(v2247)
  t337 = extract<15:8>(v2247)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2859)
  t360 = extract<55:48>(v2859)
  t361 = extract<47:40>(v2859)
  t362 = extract<39:32>(v2859)
  t363 = extract<31:24>(v2859)
  t364 = extract<23:16>(v2859)
  t365 = extract<15:8>(v2859)
  t366 = extract<63:56>(v3025)
  t367 = extract<55:48>(v3025)
  t368 = extract<47:40>(v3025)
  t369 = extract<39:32>(v3025)
  t370 = extract<31:24>(v3025)
  t371 = extract<23:16>(v3025)
  t372 = extract<15:8>(v3025)
  t373 = extract<63:56>(v3038)
  t374 = extract<55:48>(v3038)
  t375 = extract<47:40>(v3038)
  t376 = extract<39:32>(v3038)
  t377 = extract<31:24>(v3038)
  t378 = extract<23:16>(v3038)
  t379 = extract<15:8>(v3038)
  t380 = extract<63:56>(v3053)
  t381 = extract<55:48>(v3053)
  t382 = extract<47:40>(v3053)
  t383 = extract<39:32>(v3053)
  t384 = extract<31:24>(v3053)
  t385 = extract<23:16>(v3053)
  t386 = extract<15:8>(v3053)
  t387 = extract<63:56>(v3066)
  t388 = extract<55:48>(v3066)
  t389 = extract<47:40>(v3066)
  t390 = extract<39:32>(v3066)
  t391 = extract<31:24>(v3066)
  t392 = extract<23:16>(v3066)
  t393 = extract<15:8>(v3066)
  t394 = (v3173 - 0x10)
  t395 = (extract<31:0>(v3180) + zext<?>(v3189))
  t396 = extract<63:56>(v3211)
  t397 = extract<55:48>(v3211)
  t398 = extract<47:40>(v3211)
  t399 = extract<39:32>(v3211)
  t400 = extract<31:24>(v3211)
  t401 = extract<23:16>(v3211)
  t402 = extract<15:8>(v3211)
  t403 = extract<63:56>(v3051)
  t404 = extract<55:48>(v3051)
  t405 = extract<47:40>(v3051)
  t406 = extract<39:32>(v3051)
  t407 = extract<31:24>(v3051)
  t408 = extract<23:16>(v3051)
  t409 = extract<15:8>(v3051)
  t410 = extract<63:56>(v3092)
  t411 = extract<55:48>(v3092)
  t412 = extract<47:40>(v3092)
  t413 = extract<39:32>(v3092)
  t414 = extract<31:24>(v3092)
  t415 = extract<23:16>(v3092)
  t416 = extract<15:8>(v3092)
  t417 = (v3798 - v3867)
  t418 = (extract<31:0>(v3879) & extract<31:0>(v3895))
  t419 = extract<63:56>(v3898)
  t420 = extract<55:48>(v3898)
  t421 = extract<47:40>(v3898)
  t422 = extract<39:32>(v3898)
  t423 = extract<31:24>(v3897)
  t424 = extract<23:16>(v3897)
  t425 = extract<15:8>(v3897)
  t426 = (v4112 - v4119)
  t427 = ((v4127 == 1) ? 0x1 : 0x0)
  t428 = (v4186 - v4193)
  t429 = ((v4201 == 1) ? 0x1 : 0x0)
  t430 = (v4260 - v4267)
  t431 = ((v4275 == 1) ? 0x1 : 0x0)
  t432 = extract<63:56>(v4332)
  t433 = extract<55:48>(v4332)
  t434 = extract<47:40>(v4332)
  t435 = extract<39:32>(v4332)
  t436 = extract<31:24>(v4332)
  t437 = extract<23:16>(v4332)
  t438 = extract<15:8>(v4332)
  t439 = ((((v4201 == 1) ? 0x1 : 0x0) & ((v4127 == 1) ? 0x1 : 0x0)) & ((v4275 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v4496)
  t441 = extract<63:56>(v5017)
  t442 = extract<55:48>(v5017)
  t443 = extract<47:40>(v5017)
  t444 = extract<39:32>(v5017)
  t445 = extract<31:24>(v5017)
  t446 = extract<23:16>(v5017)
  t447 = extract<15:8>(v5017)
  t448 = extract<63:56>(v5056)
  t449 = extract<55:48>(v5056)
  t450 = extract<47:40>(v5056)
  t451 = extract<39:32>(v5056)
  t452 = extract<31:24>(v5056)
  t453 = extract<23:16>(v5056)
  t454 = extract<15:8>(v5056)
  t455 = (extract<31:0>(v5077) + 0x1)
  t456 = (extract<31:0>(v5092) & v5102)
  t457 = (extract<31:0>(v5141) - 0xacc1ac)
  t458 = (v5148 + 0xacc1ac)
  t459 = (v5161 | extract<31:0>(v5220))
  t460 = (v5192 - v5199)
  t461 = (v5206 - v5199)
  t462 = (v5213 - v5271)
  t463 = ((extract<31:0>(v5269) + v5229) + zext<?>(v5280))
  t464 = (v5161 + extract<31:0>(v5220))
  t465 = (v5213 - v5206)
  t466 = ((v5295 + extract<31:0>(v5252)) + zext<?>(v5306))
  t467 = (v5312 - v5286)
  t468 = extract<63:56>(v5337)
  t469 = extract<55:48>(v5337)
  t470 = extract<47:40>(v5337)
  t471 = extract<39:32>(v5337)
  t472 = extract<31:24>(v5337)
  t473 = extract<23:16>(v5337)
  t474 = extract<15:8>(v5337)
  t475 = extract<63:56>(v5366)
  t476 = extract<55:48>(v5366)
  t477 = extract<47:40>(v5366)
  t478 = extract<39:32>(v5366)
  t479 = extract<31:24>(v5366)
  t480 = extract<23:16>(v5366)
  t481 = extract<15:8>(v5366)
  t482 = extract<31:0>(v5385)
  t483 = (v5387 - 0xf23ab7d0)
  t484 = extract<31:0>((v5401 + v5040))
  t485 = (v5405 | extract<31:0>(v5412))
  t486 = extract<31:0>((v5412 + (v5406 * 0x2)))
  t487 = (v5422 - v5414)
  t488 = (v5405 + extract<31:0>(v5412))
  t489 = (v5436 - v5414)
  t490 = extract<31:0>((v5401 + v5408))
  t491 = (v5456 + 0x1)
  t492 = (v5447 & v5459)
  t493 = (v5425 + 0x1)
  t494 = (v5477 - v5469)
  t495 = (extract<31:0>(v5507) - 0x60d67679)
  t496 = (v5514 + 0x60d67679)
  t497 = extract<63:56>(v5562)
  t498 = extract<55:48>(v5562)
  t499 = extract<47:40>(v5562)
  t500 = extract<39:32>(v5562)
  t501 = extract<31:24>(v5562)
  t502 = extract<23:16>(v5562)
  t503 = extract<15:8>(v5562)
  t504 = extract<63:56>(v5608)
  t505 = extract<55:48>(v5608)
  t506 = extract<47:40>(v5608)
  t507 = extract<39:32>(v5608)
  t508 = extract<31:24>(v5608)
  t509 = extract<23:16>(v5608)
  t510 = extract<15:8>(v5608)
  t511 = extract<31:0>(v5412)
  t512 = (v5649 & 0x1ffffff)
  t513 = (v5405 & 0x1ffffff)
  t514 = (v5436 & 0x1ffffff)
  t515 = (v5447 & 0x1ffffff)
  t516 = (v5459 & 0x1ffffff)
  t517 = (v5477 & 0x1ffffff)
  t518 = (v5487 & 0x1ffffff)
  t519 = extract<31:0>(v5710)
  t520 = (v5717 & 0x1ffffff)
  t521 = extract<31:24>(v5720)
  t522 = extract<23:16>(v5720)
  t523 = extract<15:8>(v5720)
  t524 = extract<7:0>(v5720)
  t525 = (v5527 | extract<31:0>(v5710))
  t526 = (v5652 - v5668)
  t527 = (v5676 - v5668)
  t528 = (((~(v5782) & ~(v5786)) == 1) ? 0x1 : 0x0)
  t529 = extract<31:0>(v5788)
  t530 = extract<31:0>((v5528 + v5760))
  t531 = extract<31:24>((v5528 + v5760))
  t532 = extract<23:16>((v5528 + v5760))
  t533 = extract<15:8>((v5528 + v5760))
  t534 = extract<7:0>((v5528 + v5760))
  t535 = (extract<31:0>(v5710) + v5797)
  t536 = (v5807 & 0x1ffffff)
  t537 = extract<31:24>(v5818)
  t538 = extract<23:16>(v5818)
  t539 = extract<15:8>(v5818)
  t540 = extract<7:0>(v5818)
  t541 = (v5807 - v5737)
  t542 = (v5833 - extract<31:0>(v5788))
  t543 = (v5842 & 0x1ffffff)
  t544 = extract<31:24>(v5853)
  t545 = extract<23:16>(v5853)
  t546 = extract<15:8>(v5853)
  t547 = extract<7:0>(v5853)
  t548 = (v5660 - v5684)
  t549 = (extract<31:0>(v5883) + v5527)
  t550 = (v5885 & 0x7f)
  t551 = (v5676 - v5692)
  t552 = extract<31:0>((v5895 + v5917))
  t553 = extract<63:56>(v5920)
  t554 = extract<55:48>(v5920)
  t555 = extract<47:40>(v5920)
  t556 = extract<39:32>(v5920)
  t557 = extract<31:24>((v5895 + v5917))
  t558 = extract<23:16>((v5895 + v5917))
  t559 = extract<15:8>((v5895 + v5917))
  t560 = (v5894 & v5842)
  t561 = extract<31:0>((v5920 + v5843))
  t562 = (v5941 & 0x1ffffff)
  t563 = (v5700 - v5692)
  t564 = extract<63:56>(v5975)
  t565 = extract<55:48>(v5975)
  t566 = extract<47:40>(v5975)
  t567 = extract<39:32>(v5975)
  t568 = extract<31:24>(v5975)
  t569 = extract<23:16>(v5975)
  t570 = extract<15:8>(v5975)
  t571 = (v5933 + extract<31:0>(v5969))
  t572 = (v5941 - v5994)
  t573 = (0x1ffffff & v6003)
  t574 = (extract<31:0>(v6045) - 0x2b30)
  t575 = (v6052 + 0x2b30)
  t576 = extract<63:56>(v6076)
  t577 = extract<55:48>(v6076)
  t578 = extract<47:40>(v6076)
  t579 = extract<39:32>(v6076)
  t580 = extract<31:24>(v6076)
  t581 = extract<23:16>(v6076)
  t582 = extract<15:8>(v6076)
  t583 = (v6065 | extract<31:0>(v6076))
  t584 = (v5720 - v5818)
  t585 = (v5797 & 0x1ffffff)
  t586 = (extract<31:0>(v6152) & concat(v5767, v5768, v5769, v5770))
  t587 = (v6154 | extract<31:0>(v6119))
  t588 = (extract<31:0>(v6185) & extract<31:0>(v5917))
  t589 = (v5853 - v5946)
  t590 = (extract<31:0>(v6212) | v6187)
  t591 = (v5853 - v5818)
  t592 = (v5737 + v6239)
  t593 = -(v6242)
  t594 = (v6251 & 0x1ffffff)
  t595 = (extract<31:0>(v6274) & v6239)
  t596 = (v6276 | extract<31:0>(v6237))
  t597 = (v6012 - v5946)
  t598 = (extract<31:0>(v6323) & extract<31:0>(v5969))
  t599 = (v6325 | extract<31:0>(v6307))
  t600 = (v6284 + v6096)
  t601 = (v6341 + v6333)
  t602 = (v6065 + extract<31:0>(v6076))
  t603 = (v6359 + v6162)
  t604 = (v6368 + v6214)
  t605 = (v6377 - v6350)
  t606 = extract<63:56>(v6489)
  t607 = extract<55:48>(v6489)
  t608 = extract<47:40>(v6489)
  t609 = extract<39:32>(v6489)
  t610 = extract<31:24>(v6489)
  t611 = extract<23:16>(v6489)
  t612 = extract<15:8>(v6489)
  t613 = extract<63:56>(v6481)
  t614 = extract<55:48>(v6481)
  t615 = extract<47:40>(v6481)
  t616 = extract<39:32>(v6481)
  t617 = extract<31:24>(v6481)
  t618 = extract<23:16>(v6481)
  t619 = extract<15:8>(v6481)
  t620 = extract<63:56>(v6665)
  t621 = extract<55:48>(v6665)
  t622 = extract<47:40>(v6665)
  t623 = extract<39:32>(v6665)
  t624 = extract<31:24>(v6665)
  t625 = extract<23:16>(v6665)
  t626 = extract<15:8>(v6665)
  t627 = extract<63:56>(v6847)
  t628 = extract<55:48>(v6847)
  t629 = extract<47:40>(v6847)
  t630 = extract<39:32>(v6847)
  t631 = extract<31:24>(v6847)
  t632 = extract<23:16>(v6847)
  t633 = extract<15:8>(v6847)
  t634 = extract<63:56>(v6969)
  t635 = extract<55:48>(v6969)
  t636 = extract<47:40>(v6969)
  t637 = extract<39:32>(v6969)
  t638 = extract<31:24>(v6969)
  t639 = extract<23:16>(v6969)
  t640 = extract<15:8>(v6969)
  t641 = extract<63:56>(v7047)
  t642 = extract<55:48>(v7047)
  t643 = extract<47:40>(v7047)
  t644 = extract<39:32>(v7047)
  t645 = extract<31:24>(v7047)
  t646 = extract<23:16>(v7047)
  t647 = extract<15:8>(v7047)
  t648 = extract<63:56>(v7182)
  t649 = extract<55:48>(v7182)
  t650 = extract<47:40>(v7182)
  t651 = extract<39:32>(v7182)
  t652 = extract<31:24>(v7182)
  t653 = extract<23:16>(v7182)
  t654 = extract<15:8>(v7182)
  t655 = ((((v4275 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)) & ((v4127 == 1) ? 0x1 : 0x0))
  t656 = zext<?>(v7345)
  t657 = extract<63:56>(v7807)
  t658 = extract<55:48>(v7807)
  t659 = extract<47:40>(v7807)
  t660 = extract<39:32>(v7807)
  t661 = extract<31:24>(v7807)
  t662 = extract<23:16>(v7807)
  t663 = extract<15:8>(v7807)
  t664 = extract<63:56>(v8028)
  t665 = extract<55:48>(v8028)
  t666 = extract<47:40>(v8028)
  t667 = extract<39:32>(v8028)
  t668 = extract<31:24>(v8028)
  t669 = extract<23:16>(v8028)
  t670 = extract<15:8>(v8028)
  t671 = extract<63:56>(v8032)
  t672 = extract<55:48>(v8032)
  t673 = extract<47:40>(v8032)
  t674 = extract<39:32>(v8032)
  t675 = extract<31:24>(v8032)
  t676 = extract<23:16>(v8032)
  t677 = extract<15:8>(v8032)
  t678 = extract<63:56>(v8052)
  t679 = extract<55:48>(v8052)
  t680 = extract<47:40>(v8052)
  t681 = extract<39:32>(v8052)
  t682 = extract<31:24>(v8052)
  t683 = extract<23:16>(v8052)
  t684 = extract<15:8>(v8052)
  t685 = extract<63:56>(v8042)
  t686 = extract<55:48>(v8042)
  t687 = extract<47:40>(v8042)
  t688 = extract<39:32>(v8042)
  t689 = extract<31:24>(v8042)
  t690 = extract<23:16>(v8042)
  t691 = extract<15:8>(v8042)
  t692 = extract<63:56>(v8048)
  t693 = extract<55:48>(v8048)
  t694 = extract<47:40>(v8048)
  t695 = extract<39:32>(v8048)
  t696 = extract<31:24>(v8048)
  t697 = extract<23:16>(v8048)
  t698 = extract<15:8>(v8048)
  t699 = extract<63:56>(v8006)
  t700 = extract<55:48>(v8006)
  t701 = extract<47:40>(v8006)
  t702 = extract<39:32>(v8006)
  t703 = extract<31:24>(v8006)
  t704 = extract<23:16>(v8006)
  t705 = extract<15:8>(v8006)
  t706 = extract<63:56>(v8040)
  t707 = extract<55:48>(v8040)
  t708 = extract<47:40>(v8040)
  t709 = extract<39:32>(v8040)
  t710 = extract<31:24>(v8040)
  t711 = extract<23:16>(v8040)
  t712 = extract<15:8>(v8040)
  t713 = extract<7:0>(v8317)
  t714 = (0x2 * extract<7:0>(v8317))
  t715 = (0x3 * extract<7:0>(v8317))
  t716 = (0x4 * extract<7:0>(v8317))
  t717 = (0x5 * extract<7:0>(v8317))
  t718 = (0x6 * extract<7:0>(v8317))
  t719 = (0x7 * extract<7:0>(v8317))
  t720 = (0x8 * extract<7:0>(v8317))
  t721 = (0x9 * extract<7:0>(v8317))
  t722 = (0xa * extract<7:0>(v8317))
  t723 = (0xb * extract<7:0>(v8317))
  t724 = (0xc * extract<7:0>(v8317))
  t725 = (0xd * extract<7:0>(v8317))
  t726 = (0xe * extract<7:0>(v8317))
  t727 = (0xf * extract<7:0>(v8317))
  t728 = (0x10 * extract<7:0>(v8317))
  t729 = (0x11 * extract<7:0>(v8317))
  t730 = (0x12 * extract<7:0>(v8317))
  t731 = (0x13 * extract<7:0>(v8317))
  t732 = (0x14 * extract<7:0>(v8317))
  t733 = (0x15 * extract<7:0>(v8317))
  t734 = (0x16 * extract<7:0>(v8317))
  t735 = (0x17 * extract<7:0>(v8317))
  t736 = (0x18 * extract<7:0>(v8317))
  t737 = (0x19 * extract<7:0>(v8317))
  t738 = (0x1a * extract<7:0>(v8317))
  t739 = (0x1b * extract<7:0>(v8317))
  t740 = (0x1c * extract<7:0>(v8317))
  t741 = (0x1d * extract<7:0>(v8317))
  t742 = (0x1e * extract<7:0>(v8317))
  t743 = (0x1f * extract<7:0>(v8317))
  t744 = (0x20 * extract<7:0>(v8317))
  t745 = (0x21 * extract<7:0>(v8317))
  t746 = (0x22 * extract<7:0>(v8317))
  t747 = (0x23 * extract<7:0>(v8317))
  t748 = (0x24 * extract<7:0>(v8317))
  t749 = (0x25 * extract<7:0>(v8317))
  t750 = (0x26 * extract<7:0>(v8317))
  t751 = (0x27 * extract<7:0>(v8317))
  t752 = (0x28 * extract<7:0>(v8317))
  t753 = (0x29 * extract<7:0>(v8317))
  t754 = (0x2a * extract<7:0>(v8317))
  t755 = (0x2b * extract<7:0>(v8317))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fd1ab2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811ce5e2: mov rbp, rsp
    rbp = v2809;

    // 0x1811ce5ec: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811ce5f7: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1811ce5fc: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811ce608: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1811ce611: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1811ce620: sub rax, r10
    rax = t1;

    // 0x1811ce623: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1811ce65c: mov r14, rdi
    r14 = v2933;

    // 0x1811ce6a9: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1811ce6b5: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1811ce6c1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1811ce6c9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1811ce6d5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1811ce6f3: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1811ce6fb: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1811ce728: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1811ce730: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x1811ce74a: lea rax, [r10 + 0x10]
    rax = t2;

    // 0x1811ce758: and rcx, rax
    rcx = t3;

    // 0x1811ce75b: shr r10, 0x23
    r10 = t4;

    // 0x1811ce763: adc r10d, 0
    r10 = t5;

    // 0x1811ce767: shl r10, 0x23
    r10 = t6;

    // 0x1811ce76b: or r10, rcx
    r10 = t7;

    // 0x1811ce784: mov r12, r13
    r12 = v3252;

    // 0x1811ce78e: sub r12, r8
    r12 = t8;

    // 0x1811ce791: imul r12, rax
    r12 = v3267;

    // 0x1811ce795: mov rbx, rax
    rbx = v3245;

    // 0x1811ce798: add r12, r8
    r12 = t9;

    // 0x1811ce79b: sub r12, r10
    r12 = t10;

    // 0x1811ce79e: mov r8, r14
    r8 = v2939;

    // 0x1811ce7d7: mov rcx, r9
    rcx = v3094;

    // 0x1811ce7e4: imul rcx, rbx
    rcx = v3388;

    // 0x1811ce7e8: mov r14, rbx
    r14 = v3279;

    // 0x1811ce821: add rcx, rdx
    rcx = v3471;

    // 0x1811ce835: mov rdi, rsi
    rdi = v2844;

    // 0x1811ce838: xor rdi, rax
    rdi = t11;

    // 0x1811ce83b: imul rdi, rax
    rdi = t12;

    // 0x1811ce83f: mov rcx, rdi
    rcx = v3505;

    // 0x1811ce842: shr rcx, 0x3c
    rcx = t13;

    // 0x1811ce846: mov rdx, rdi
    rdx = v3505;

    // 0x1811ce849: shr rdx, 0x20
    rdx = t14;

    // 0x1811ce84d: shr rdx, cl
    rdx = t15;

    // 0x1811ce850: xor rdx, rdi
    rdx = t16;

    // 0x1811ce85d: mov r9, rsi
    r9 = v2844;

    // 0x1811ce860: xor r9, r8
    r9 = t17;

    // 0x1811ce863: imul r9, r8
    r9 = t18;

    // 0x1811ce867: mov rcx, r9
    rcx = v3552;

    // 0x1811ce86a: shr rcx, 0x3c
    rcx = t19;

    // 0x1811ce86e: mov rdi, r9
    rdi = v3552;

    // 0x1811ce871: shr rdi, 0x20
    rdi = t20;

    // 0x1811ce875: shr rdi, cl
    rdi = t21;

    // 0x1811ce878: imul rdx, rax
    rdx = t22;

    // 0x1811ce87c: xor rdi, r9
    rdi = t23;

    // 0x1811ce87f: imul rdi, r8
    rdi = t24;

    // 0x1811ce883: xor rdi, rdx
    rdi = t25;

    // 0x1811ce890: mov r9, rsi
    r9 = v2844;

    // 0x1811ce893: xor r9, r8
    r9 = t26;

    // 0x1811ce896: imul r9, r8
    r9 = t27;

    // 0x1811ce89a: mov rcx, r9
    rcx = v3614;

    // 0x1811ce89d: shr rcx, 0x3c
    rcx = t28;

    // 0x1811ce8a1: mov r10, r9
    r10 = v3614;

    // 0x1811ce8a4: shr r10, 0x20
    r10 = t29;

    // 0x1811ce8a8: shr r10, cl
    r10 = t30;

    // 0x1811ce8b5: add rax, rdi
    rax = t31;

    // 0x1811ce8b8: xor r10, r9
    r10 = t32;

    // 0x1811ce8bb: imul r10, r8
    r10 = t33;

    // 0x1811ce8bf: xor r10, rdx
    r10 = t34;

    // 0x1811ce8cc: xor rdi, r10
    rdi = t35;

    // 0x1811ce8d9: mov r9, rsi
    r9 = v2844;

    // 0x1811ce8dc: xor r9, r8
    r9 = t36;

    // 0x1811ce8df: imul r9, r8
    r9 = t37;

    // 0x1811ce8e3: mov rcx, r9
    rcx = v3691;

    // 0x1811ce8e6: shr rcx, 0x3c
    rcx = t38;

    // 0x1811ce8ea: mov r10, r9
    r10 = v3691;

    // 0x1811ce8ed: shr r10, 0x20
    r10 = t39;

    // 0x1811ce8f1: shr r10, cl
    r10 = t40;

    // 0x1811ce8f4: xor r10, r9
    r10 = t41;

    // 0x1811ce8f7: imul r10, r8
    r10 = t42;

    // 0x1811ce8fb: xor r10, rdx
    r10 = t43;

    // 0x1811ce908: xor r8, r10
    r8 = t44;

    // 0x1811ce915: mov r10, rsi
    r10 = v2844;

    // 0x1811ce918: xor r10, r9
    r10 = t45;

    // 0x1811ce91b: imul r10, r9
    r10 = t46;

    // 0x1811ce91f: mov rcx, r10
    rcx = v3758;

    // 0x1811ce922: shr rcx, 0x3c
    rcx = t47;

    // 0x1811ce926: mov rbx, r10
    rbx = v3758;

    // 0x1811ce929: shr rbx, 0x20
    rbx = t48;

    // 0x1811ce92d: shr rbx, cl
    rbx = t49;

    // 0x1811ce930: xor rbx, r10
    rbx = t50;

    // 0x1811ce933: imul rbx, r9
    rbx = t51;

    // 0x1811ce937: xor rbx, rdx
    rbx = t52;

    // 0x1811ce941: sub r13, r11
    r13 = t53;

    // 0x1811ce944: imul r13, r14
    r13 = v3816;

    // 0x1811ce948: add r13, r11
    r13 = t54;

    // 0x1811ce94b: sub r13, qword ptr [rbp - 0x28]
    r13 = t55;

    // 0x1811ce94f: sub r13, r12
    r13 = v3836;

    // 0x1811ce970: sete dl
    rdx = t56;

    // 0x1811ce975: or r8, rdi
    r8 = t57;

    // 0x1811ce978: sete cl
    rcx = t58;

    // 0x1811ce97b: and edx, ecx
    rdx = t59;

    // 0x1811ce981: imul rax, rdx
    rax = t60;

    // 0x1811ce988: mov r11, qword ptr [rbp - 0x70]
    r11 = v2939;

    // 0x1811ce98f: mov r10, rcx
    r10 = v3924;

    // 0x1811ce9a0: sub rdx, rax
    rdx = t61;

    // 0x1811ce9a3: add rdx, 0x1254a
    rdx = t62;

    // 0x1811ce9b4: mov r9, rsi
    r9 = v2844;

    // 0x1811ce9b7: xor r9, r8
    r9 = t63;

    // 0x1811ce9ba: imul r9, r8
    r9 = t64;

    // 0x1811ce9be: mov rcx, r9
    rcx = v3973;

    // 0x1811ce9c1: shr rcx, 0x3c
    rcx = t65;

    // 0x1811ce9c5: mov rdi, r9
    rdi = v3973;

    // 0x1811ce9c8: shr rdi, 0x20
    rdi = t66;

    // 0x1811ce9cc: shr rdi, cl
    rdi = t67;

    // 0x1811ce9d3: add rdx, rax
    rdx = v3916;

    // 0x1811ce9d6: xor rdi, r9
    rdi = t68;

    // 0x1811ce9d9: imul rdi, r8
    rdi = t69;

    // 0x1811ce9e7: mov r8, rsi
    r8 = v2844;

    // 0x1811ce9ea: xor r8, rax
    r8 = t70;

    // 0x1811ce9ed: imul r8, rax
    r8 = t71;

    // 0x1811ce9f1: mov rcx, r8
    rcx = v4036;

    // 0x1811ce9f4: shr rcx, 0x3c
    rcx = t72;

    // 0x1811ce9f8: mov r9, r8
    r9 = v4036;

    // 0x1811ce9fb: shr r9, 0x20
    r9 = t73;

    // 0x1811ce9ff: shr r9, cl
    r9 = t74;

    // 0x1811cea02: xor r9, r8
    r9 = t75;

    // 0x1811cea05: imul r9, rax
    r9 = t76;

    // 0x1811cea19: sub r12, rdx
    r12 = t77;

    // 0x1811cea2a: xor r9, rdi
    r9 = t78;

    // 0x1811cea3a: sete r13b
    r13 = t79;

    // 0x1811cea4c: mov r9, rsi
    r9 = v2844;

    // 0x1811cea4f: xor r9, r8
    r9 = t80;

    // 0x1811cea52: imul r9, r8
    r9 = t81;

    // 0x1811cea56: mov rcx, r9
    rcx = v4146;

    // 0x1811cea59: shr rcx, 0x3c
    rcx = t82;

    // 0x1811cea5d: mov r10, r9
    r10 = v4146;

    // 0x1811cea60: shr r10, 0x20
    r10 = t83;

    // 0x1811cea64: shr r10, cl
    r10 = t84;

    // 0x1811cea67: xor r10, r9
    r10 = t85;

    // 0x1811cea6a: imul r10, r8
    r10 = t86;

    // 0x1811cea6e: xor r10, rdi
    r10 = t87;

    // 0x1811cea7e: sete r15b
    r15 = t88;

    // 0x1811cea90: mov r9, rsi
    r9 = v2844;

    // 0x1811cea93: xor r9, r8
    r9 = t89;

    // 0x1811cea96: imul r9, r8
    r9 = t90;

    // 0x1811cea9a: mov rcx, r9
    rcx = v4220;

    // 0x1811cea9d: shr rcx, 0x3c
    rcx = t91;

    // 0x1811ceaa1: mov r10, r9
    r10 = v4220;

    // 0x1811ceaa4: shr r10, 0x20
    r10 = t92;

    // 0x1811ceaa8: shr r10, cl
    r10 = t93;

    // 0x1811ceaab: xor r10, r9
    r10 = t94;

    // 0x1811ceaae: imul r10, r8
    r10 = t95;

    // 0x1811ceab2: xor r10, rdi
    r10 = t96;

    // 0x1811ceac2: sete bl
    rbx = t97;

    // 0x1811cead2: xor rsi, r8
    rsi = t98;

    // 0x1811cead5: imul rsi, r8
    rsi = t99;

    // 0x1811cead9: mov rcx, rsi
    rcx = v4292;

    // 0x1811ceadc: shr rcx, 0x3c
    rcx = t100;

    // 0x1811ceae0: mov rax, rsi
    rax = v4292;

    // 0x1811ceae3: shr rax, 0x20
    rax = t101;

    // 0x1811ceae7: shr rax, cl
    rax = t102;

    // 0x1811ceaea: xor rax, rsi
    rax = t103;

    // 0x1811ceaed: imul rax, r8
    rax = t104;

    // 0x1811ceaf1: xor rax, rdi
    rax = t105;

    // 0x1811ceafb: mov r8, rax
    r8 = v4332;

    // 0x1811ceafe: sub r8, rdx
    r8 = t106;

    // 0x1811ceb01: sub r8, r12
    r8 = v4352;

    // 0x1811ceb0e: mov r14, qword ptr [rbp - 0x60]
    r14 = v3135;

    // 0x1811ceb12: mov r10, r14
    r10 = v4370;

    // 0x1811ceb1c: mov rcx, r10
    rcx = v4381;

    // 0x1811ceb23: mov rdi, r10
    rdi = v4381;

    // 0x1811ceb37: add r11, r8
    r11 = t107;

    // 0x1811ceb4b: mov r9, r14
    r9 = v4370;

    // 0x1811ceb55: mov rcx, r9
    rcx = v4442;

    // 0x1811ceb5c: mov r10, r9
    r10 = v4442;

    // 0x1811ceb6d: and r15b, r13b
    r15 = t108;

    // 0x1811ceb70: and r15b, bl
    r15 = t109;

    // 0x1811ceb73: movzx eax, r15b
    rax = t110;

    // 0x1811ceb85: mov rax, qword ptr [rbp - 0x50]
    rax = v2884;

    // 0x1811ceb8b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3342;

    // 0x1811ceb9a: lea rbx, [rax + rdx]
    rbx = v4006;

    // 0x1811ceba8: sub r9, rbx
    r9 = t111;

    // 0x1811cebd8: mov r8, r14
    r8 = v4370;

    // 0x1811cebe2: mov rcx, r14
    rcx = v4611;

    // 0x1811cebe9: mov r15, r14
    r15 = v4611;

    // 0x1811cec1f: mov r14, r8
    r14 = v4602;

    // 0x1811cec29: mov rcx, r14
    rcx = v4695;

    // 0x1811cec30: mov r15, r14
    r15 = v4695;

    // 0x1811cec37: shr r15, cl
    r15 = v4710;

    // 0x1811cec72: mov r15, r8
    r15 = v4602;

    // 0x1811cec7c: mov rcx, r15
    rcx = v4797;

    // 0x1811cec83: mov rax, r15
    rax = v4797;

    // 0x1811cec9e: mov rcx, rax
    rcx = v4837;

    // 0x1811ceca1: sub rcx, rdx
    rcx = t112;

    // 0x1811ceca4: sub rcx, r12
    rcx = v4857;

    // 0x1811ceca7: sub rcx, r11
    rcx = v4865;

    // 0x1811cecaa: sub rcx, r9
    rcx = v4873;

    // 0x1811cecb7: add rax, rcx
    rax = t113;

    // 0x1811cecce: add rbx, r9
    rbx = v4548;

    // 0x1811cecd1: add rbx, rax
    rbx = v4932;

    // 0x1811cecde: sub rsi, rbx
    rsi = t114;

    // 0x1811cece1: add rdx, qword ptr [rbp - 0xe8]
    rdx = t115;

    // 0x1811cece8: add rdx, qword ptr [rbp - 0x30]
    rdx = v4958;

    // 0x1811cecec: add rdx, r9
    rdx = v4966;

    // 0x1811cecef: add rdx, rax
    rdx = v4974;

    // 0x1811cecfc: add rax, rdx
    rax = t116;

    // 0x1811ced0d: add rax, rsi
    rax = v4992;

    // 0x1811ced14: mov r9, qword ptr [rbp - 0x40]
    r9 = v3025;

    // 0x1811ced18: mov rcx, r9
    rcx = v5036;

    // 0x1811ced1b: mov r13, r8
    r13 = v4602;

    // 0x1811ced1e: sub rcx, r8
    rcx = t117;

    // 0x1811ced21: mov r8, qword ptr [rbp - 0x38]
    r8 = v3279;

    // 0x1811ced25: imul rcx, r8
    rcx = v5042;

    // 0x1811ced29: add rcx, r13
    rcx = t118;

    // 0x1811ced2c: mov rax, rcx
    rax = v5056;

    // 0x1811ced2f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3053;

    // 0x1811ced33: or rax, r12
    rax = t119;

    // 0x1811ced36: lea rdx, [rcx + r12]
    rdx = t120;

    // 0x1811ced3a: mov rsi, rcx
    rsi = v5056;

    // 0x1811ced44: mov rcx, rdx
    rcx = v5075;

    // 0x1811ced47: sub rdx, rax
    rdx = t121;

    // 0x1811ced4a: mov rax, rdx
    rax = v5092;

    // 0x1811ced4d: inc esi
    rsi = t122;

    // 0x1811ced4f: lea r10, [rsi + rdx]
    r10 = t123;

    // 0x1811ced53: and edx, esi
    rdx = t124;

    // 0x1811ced55: mov rsi, r10
    rsi = v5110;

    // 0x1811ced58: sub r10, rdx
    r10 = t125;

    // 0x1811ced5b: mov rdi, r13
    rdi = v5040;

    // 0x1811ced62: mov rdx, r9
    rdx = v5036;

    // 0x1811ced65: shr rdx, 0x28
    rdx = t126;

    // 0x1811ced69: sub edx, edi
    rdx = t127;

    // 0x1811ced6b: imul edx, r8d
    rdx = t127;

    // 0x1811ced6f: add edx, edi
    rdx = t128;

    // 0x1811ced71: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3092;

    // 0x1811ced78: mov r15, qword ptr [rbp - 0x10]
    r15 = v2859;

    // 0x1811ced7c: sub r15, r11
    r15 = t129;

    // 0x1811ced7f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3898;

    // 0x1811ced83: imul rdi, r15
    rdi = t130;

    // 0x1811ced91: mov r9, r12
    r9 = v5066;

    // 0x1811ced94: and r9, r8
    r9 = t131;

    // 0x1811ced97: and rcx, r8
    rcx = t132;

    // 0x1811ced9a: and rax, r8
    rax = t133;

    // 0x1811ced9d: and rsi, r8
    rsi = t134;

    // 0x1811ceda0: shr r12, 0x28
    r12 = t135;

    // 0x1811ceda4: mov ebx, edx
    rbx = t128;

    // 0x1811ceda6: or ebx, r12d
    rbx = t136;

    // 0x1811cedaf: seta r14b
    r14 = t137;

    // 0x1811cedb9: seta r9b
    r9 = t138;

    // 0x1811cedbd: and r10, r8
    r10 = t139;

    // 0x1811cedc3: adc r9d, ebx
    r9 = t140;

    // 0x1811cedc6: add edx, r12d
    rdx = t141;

    // 0x1811cedcc: adc edx, r14d
    rdx = t142;

    // 0x1811cedcf: sub edx, r9d
    rdx = t143;

    // 0x1811cedd2: shl rdx, 0x28
    rdx = t144;

    // 0x1811cedd6: lea rax, [rdi + r11]
    rax = t145;

    // 0x1811cede1: sub r10, rax
    r10 = t146;

    // 0x1811cede4: add r10, rdx
    r10 = t147;

    // 0x1811cede7: sub r15, rdi
    r15 = t148;

    // 0x1811cedee: mov r11, qword ptr [rbp - 0x40]
    r11 = v3025;

    // 0x1811cedf2: mov ecx, r11d
    rcx = t149;

    // 0x1811cedf5: sub ecx, r13d
    rcx = t150;

    // 0x1811cedf8: mov r9, qword ptr [rbp - 0x38]
    r9 = v3279;

    // 0x1811cedfc: imul ecx, r9d
    rcx = t150;

    // 0x1811cee00: lea edx, [rcx + r13]
    rdx = t151;

    // 0x1811cee04: mov r8, r13
    r8 = v5040;

    // 0x1811cee07: mov esi, edx
    rsi = t151;

    // 0x1811cee09: mov r15, qword ptr [rbp - 0x48]
    r15 = v3038;

    // 0x1811cee0d: or esi, r15d
    rsi = t152;

    // 0x1811cee10: lea edi, [r15 + rdx*2]
    rdi = t153;

    // 0x1811cee14: sub edi, esi
    rdi = t154;

    // 0x1811cee16: mov r13d, edx
    r13 = t151;

    // 0x1811cee19: add edx, r15d
    rdx = t155;

    // 0x1811cee1c: mov eax, edx
    rax = t155;

    // 0x1811cee1e: sub edx, esi
    rdx = t156;

    // 0x1811cee20: lea ebx, [rcx + r8]
    rbx = t157;

    // 0x1811cee24: inc ebx
    rbx = t158;

    // 0x1811cee26: mov r14d, edx
    r14 = t156;

    // 0x1811cee29: and edx, ebx
    rdx = t159;

    // 0x1811cee2b: inc edi
    rdi = t160;

    // 0x1811cee2d: mov r12d, edi
    r12 = t160;

    // 0x1811cee30: sub edi, edx
    rdi = t161;

    // 0x1811cee32: mov rdx, r8
    rdx = v5408;

    // 0x1811cee39: mov r8, r11
    r8 = v5385;

    // 0x1811cee3c: shr r8, 0x19
    r8 = t162;

    // 0x1811cee40: sub r8d, edx
    r8 = t163;

    // 0x1811cee43: imul r8d, r9d
    r8 = t163;

    // 0x1811cee47: add r8d, edx
    r8 = t164;

    // 0x1811cee4f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4500;

    // 0x1811cee56: or rdx, qword ptr [rbp - 0xd0]
    rdx = v4095;

    // 0x1811cee64: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5366;

    // 0x1811cee68: sub rcx, r10
    rcx = v5560;

    // 0x1811cee6f: mov rsi, rcx
    rsi = v5562;

    // 0x1811cee7d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5337;

    // 0x1811cee84: add rcx, r10
    rcx = v5598;

    // 0x1811cee87: add rcx, rsi
    rcx = v5600;

    // 0x1811cee91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4910;

    // 0x1811cee95: or rcx, qword ptr [rbp - 0x80]
    rcx = v4560;

    // 0x1811ceea2: mov r11d, r15d
    r11 = t165;

    // 0x1811ceea5: and r11d, edx
    r11 = t166;

    // 0x1811ceea8: and r13d, edx
    r13 = t167;

    // 0x1811ceeab: and eax, edx
    rax = t168;

    // 0x1811ceead: and r14d, edx
    r14 = t169;

    // 0x1811ceeb0: and ebx, edx
    rbx = t170;

    // 0x1811ceeb2: and r12d, edx
    r12 = t171;

    // 0x1811ceeb5: and edi, edx
    rdi = t172;

    // 0x1811ceeb7: mov r9, r15
    r9 = v5412;

    // 0x1811ceeba: shr r9, 0x19
    r9 = t173;

    // 0x1811ceebe: mov ecx, r9d
    rcx = t174;

    // 0x1811ceec1: and ecx, edx
    rcx = t175;

    // 0x1811ceec9: mov esi, r8d
    rsi = t164;

    // 0x1811ceecc: or esi, r9d
    rsi = t176;

    // 0x1811ceed5: seta r15b
    r15 = t177;

    // 0x1811ceee5: seta cl
    rcx = t178;

    // 0x1811ceeee: lea eax, [r8 + r15]
    rax = t179;

    // 0x1811ceef8: add r9d, eax
    r9 = t180;

    // 0x1811ceefb: mov r11d, r9d
    r11 = t180;

    // 0x1811ceefe: and r11d, edx
    r11 = t181;

    // 0x1811cef08: sub r9d, esi
    r9 = t182;

    // 0x1811cef0b: sub r9d, ecx
    r9 = t183;

    // 0x1811cef0e: mov eax, r9d
    rax = t183;

    // 0x1811cef11: and eax, edx
    rax = t184;

    // 0x1811cef1e: seta cl
    rcx = t185;

    // 0x1811cef21: add ecx, r8d
    rcx = t186;

    // 0x1811cef24: and ecx, 0x7f
    rcx = t187;

    // 0x1811cef2d: seta r8b
    r8 = t188;

    // 0x1811cef31: lea eax, [rcx + r8]
    rax = t189;

    // 0x1811cef3c: and ecx, r9d
    rcx = t190;

    // 0x1811cef3f: lea ebx, [rax + r9]
    rbx = t191;

    // 0x1811cef43: mov r9d, ebx
    r9 = t191;

    // 0x1811cef46: and r9d, edx
    r9 = t192;

    // 0x1811cef4f: seta r13b
    r13 = t193;

    // 0x1811cef53: mov rax, qword ptr [rbp - 0x28]
    rax = v3211;

    // 0x1811cef57: mov r14, qword ptr [rbp - 0x120]
    r14 = v3310;

    // 0x1811cef5e: add rax, r14
    rax = v5971;

    // 0x1811cef65: add ecx, r13d
    rcx = t194;

    // 0x1811cef68: sub ebx, ecx
    rbx = t195;

    // 0x1811cef6a: and edx, ebx
    rdx = t196;

    // 0x1811cef6c: shl rbx, 0x19
    rbx = t197;

    // 0x1811cef70: or rdi, rbx
    rdi = t198;

    // 0x1811cef73: mov r14, qword ptr [rbp - 0x60]
    r14 = v3135;

    // 0x1811cef7b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3025;

    // 0x1811cef7f: shr rbx, 0x32
    rbx = t199;

    // 0x1811cef83: sub ebx, r14d
    rbx = t200;

    // 0x1811cef86: imul ebx, dword ptr [rbp - 0x38]
    rbx = t200;

    // 0x1811cef8a: add ebx, r14d
    rbx = t201;

    // 0x1811cef8d: mov rax, qword ptr [rbp - 0x48]
    rax = v3038;

    // 0x1811cef91: shr rax, 0x32
    rax = t202;

    // 0x1811cef99: mov r14d, ebx
    r14 = t201;

    // 0x1811cef9c: or r14d, eax
    r14 = t203;

    // 0x1811cefa8: seta al
    rax = t204;

    // 0x1811cefab: mov r12, qword ptr [rbp - 0x138]
    r12 = v3475;

    // 0x1811cefb2: mov r15, qword ptr [rbp - 0x128]
    r15 = v3852;

    // 0x1811cefb9: mov r11, qword ptr [rbp - 0x28]
    r11 = v5975;

    // 0x1811cefce: sete r12b
    r12 = t205;

    // 0x1811cefd2: and r12d, dword ptr [rbp - 0xf8]
    r12 = t206;

    // 0x1811cefd9: or r12d, eax
    r12 = t207;

    // 0x1811cefe5: sete al
    rax = t208;

    // 0x1811cefe8: and eax, r8d
    rax = t209;

    // 0x1811cefee: mov r11d, dword ptr [rbp - 0x90]
    r11 = t184;

    // 0x1811ceff8: seta r8b
    r8 = t210;

    // 0x1811ceffc: or r8d, eax
    r8 = t211;

    // 0x1811cf008: seta al
    rax = t212;

    // 0x1811cf00b: mov r15d, dword ptr [rbp - 0x9c]
    r15 = t213;

    // 0x1811cf012: add esi, r15d
    rsi = t214;

    // 0x1811cf015: neg esi
    rsi = t215;

    // 0x1811cf020: sete r11b
    r11 = t216;

    // 0x1811cf024: and r11d, r15d
    r11 = t217;

    // 0x1811cf027: or r11d, eax
    r11 = t218;

    // 0x1811cf02f: seta al
    rax = t219;

    // 0x1811cf036: sete dl
    rdx = t220;

    // 0x1811cf039: and edx, r13d
    rdx = t221;

    // 0x1811cf03c: or edx, eax
    rdx = t222;

    // 0x1811cf03e: add r11d, r14d
    r11 = t223;

    // 0x1811cf041: add r11d, edx
    r11 = t224;

    // 0x1811cf044: add ebx, dword ptr [rbp - 0x48]
    rbx = t225;

    // 0x1811cf047: add ebx, r12d
    rbx = t226;

    // 0x1811cf04a: add ebx, r8d
    rbx = t227;

    // 0x1811cf04d: sub ebx, r11d
    rbx = t228;

    // 0x1811cf05a: and rax, rdi
    rax = t229;

    // 0x1811cf05d: sub rax, qword ptr [rbp - 0xb0]
    rax = t230;

    // 0x1811cf064: sub rax, r10
    rax = v6404;

    // 0x1811cf067: shl rbx, 0x32
    rbx = t231;

    // 0x1811cf06b: add rax, rbx
    rax = t232;

    // 0x1811cf06e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5583;

    // 0x1811cf075: sub rax, rdx
    rax = v6427;

    // 0x1811cf078: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5562;

    // 0x1811cf07c: sub rcx, rdx
    rcx = v6445;

    // 0x1811cf084: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5608;

    // 0x1811cf08b: add rdx, rax
    rdx = v6459;

    // 0x1811cf08e: sub rcx, rax
    rcx = v6447;

    // 0x1811cf099: add rcx, rdx
    rcx = v6461;

    // 0x1811cf09c: mov rax, qword ptr [rbp - 0x30]
    rax = v5017;

    // 0x1811cf0a0: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x1811cf0be: mov r15, qword ptr [rbp - 0x88]
    r15 = v3094;

    // 0x1811cf0d6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3898;

    // 0x1811cf0da: imul rcx, rsi
    rcx = t233;

    // 0x1811cf0de: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3133;

    // 0x1811cf0e8: sub r13, rcx
    r13 = t234;

    // 0x1811cf0eb: add r13, qword ptr [rbp - 0x148]
    r13 = t235;

    // 0x1811cf0ff: lea rdi, [rdx + r13]
    rdi = t236;

    // 0x1811cf103: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3924;

    // 0x1811cf10f: sub rdx, rdi
    rdx = v6534;

    // 0x1811cf112: mov r10, rdx
    r10 = v6599;

    // 0x1811cf122: mov rax, qword ptr [rbp - 0x150]
    rax = v3424;

    // 0x1811cf13b: add rdi, r10
    rdi = v6609;

    // 0x1811cf13e: add r8, r10
    r8 = v6609;

    // 0x1811cf141: sub rdi, rcx
    rdi = t237;

    // 0x1811cf144: mov rax, r15
    rax = v6526;

    // 0x1811cf14a: sub rax, rcx
    rax = t238;

    // 0x1811cf154: sub r8, rcx
    r8 = t239;

    // 0x1811cf157: add rcx, r9
    rcx = t240;

    // 0x1811cf161: mov rax, qword ptr [rbp - 0x40]
    rax = v3025;

    // 0x1811cf165: sub rax, r9
    rax = t241;

    // 0x1811cf168: mov r10, rax
    r10 = v6709;

    // 0x1811cf16b: imul r10, rsi
    r10 = t242;

    // 0x1811cf16f: mov r11, qword ptr [rbp - 0x118]
    r11 = v5056;

    // 0x1811cf176: sub r11, r9
    r11 = t243;

    // 0x1811cf179: sub r11, r10
    r11 = t244;

    // 0x1811cf17c: sub rax, r10
    rax = t245;

    // 0x1811cf17f: add r10, r9
    r10 = t246;

    // 0x1811cf182: mov rsi, r11
    rsi = v6733;

    // 0x1811cf189: add r10, rsi
    r10 = v6749;

    // 0x1811cf18c: sub rax, rsi
    rax = v6741;

    // 0x1811cf18f: sub r11, rsi
    r11 = v6733;

    // 0x1811cf192: mov rsi, rax
    rsi = v6771;

    // 0x1811cf195: mov r14, qword ptr [rbp - 0x110]
    r14 = v5542;

    // 0x1811cf1a0: add r10, rsi
    r10 = v6763;

    // 0x1811cf1a3: sub r11, rsi
    r11 = v6779;

    // 0x1811cf1a6: sub rax, rsi
    rax = v6771;

    // 0x1811cf1a9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5629;

    // 0x1811cf1b1: add r10, r11
    r10 = v6795;

    // 0x1811cf1b4: sub rax, r11
    rax = v6811;

    // 0x1811cf1b7: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5000;

    // 0x1811cf1c2: add rax, r10
    rax = v6825;

    // 0x1811cf1cd: mov rax, qword ptr [rbp - 0x50]
    rax = v2884;

    // 0x1811cf1dd: or r10, qword ptr [rbp - 0x170]
    r10 = v2903;

    // 0x1811cf1e4: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3066;

    // 0x1811cf1eb: mov r11, qword ptr [rbp - 0x160]
    r11 = v3051;

    // 0x1811cf1f2: sub rbx, r11
    rbx = t247;

    // 0x1811cf1f5: or r10, r14
    r10 = v6881;

    // 0x1811cf1f8: imul r10, rbx
    r10 = v6892;

    // 0x1811cf1fc: mov rax, qword ptr [rbp - 0xc0]
    rax = v3092;

    // 0x1811cf203: sub rax, r11
    rax = t248;

    // 0x1811cf206: add r11, r10
    r11 = t249;

    // 0x1811cf209: sub rax, r10
    rax = t250;

    // 0x1811cf20c: sub rbx, r10
    rbx = t251;

    // 0x1811cf213: add r11, rax
    r11 = v6921;

    // 0x1811cf216: sub rbx, rax
    rbx = v6937;

    // 0x1811cf21d: add rbx, r11
    rbx = v6949;

    // 0x1811cf220: mov rsi, r12
    rsi = v6491;

    // 0x1811cf22b: mov r12, qword ptr [rbp - 0x78]
    r12 = v3898;

    // 0x1811cf22f: mov r10, r12
    r10 = v6990;

    // 0x1811cf232: or r10, r15
    r10 = v6992;

    // 0x1811cf235: mov rax, r15
    rax = v6841;

    // 0x1811cf238: or r10, qword ptr [rbp - 0x80]
    r10 = v6994;

    // 0x1811cf23c: or r10, r14
    r10 = v7003;

    // 0x1811cf23f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3924;

    // 0x1811cf243: or r11, qword ptr [rbp - 0x18]
    r11 = v4910;

    // 0x1811cf247: or r11, r10
    r11 = v7010;

    // 0x1811cf24a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3079;

    // 0x1811cf254: imul r11, r10
    r11 = t252;

    // 0x1811cf258: add r11, r9
    r11 = t253;

    // 0x1811cf262: mov r11, rsi
    r11 = v6977;

    // 0x1811cf265: add rdx, r13
    rdx = t254;

    // 0x1811cf268: add rcx, qword ptr [rbp - 0x10]
    rcx = v6692;

    // 0x1811cf26c: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4095;

    // 0x1811cf277: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6665;

    // 0x1811cf27e: sub rsi, rdi
    rsi = v7090;

    // 0x1811cf281: sub rdx, rdi
    rdx = v7068;

    // 0x1811cf284: sub r8, rdi
    r8 = v6684;

    // 0x1811cf287: add rcx, rdi
    rcx = v7076;

    // 0x1811cf28a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4500;

    // 0x1811cf295: sub rdx, rsi
    rdx = v7100;

    // 0x1811cf298: sub r8, rsi
    r8 = v7108;

    // 0x1811cf29b: add rcx, rsi
    rcx = v7116;

    // 0x1811cf29e: mov r15, qword ptr [rbp - 0x20]
    r15 = v5629;

    // 0x1811cf2a6: sub r8, rdx
    r8 = v7138;

    // 0x1811cf2a9: add rcx, rdx
    rcx = v7146;

    // 0x1811cf2b0: mov r13, rax
    r13 = v7001;

    // 0x1811cf2b3: add rcx, r8
    rcx = v7168;

    // 0x1811cf2bd: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3120;

    // 0x1811cf2d5: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3107;

    // 0x1811cf2f8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3342;

    // 0x1811cf303: mov r9, qword ptr [rbp - 0x38]
    r9 = v3279;

    // 0x1811cf30a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2884;

    // 0x1811cf318: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2939;

    // 0x1811cf326: mov rax, r9
    rax = v7320;

    // 0x1811cf329: mov sil, byte ptr [rbp - 2]
    rsi = t255;

    // 0x1811cf32d: and sil, byte ptr [rbp - 3]
    rsi = t256;

    // 0x1811cf331: and sil, byte ptr [rbp - 4]
    rsi = t257;

    // 0x1811cf335: movzx esi, sil
    rsi = t258;

    // 0x1811cf349: or eax, r12d
    rax = t59;

    // 0x1811cf34c: or eax, esi
    rax = t59;

    // 0x1811cf34e: or eax, r9d
    rax = t59;

    // 0x1811cf351: mov rsi, rax
    rsi = v7381;

    // 0x1811cf35b: add rdx, rdi
    rdx = v7395;

    // 0x1811cf35e: add rax, qword ptr [rbp - 0x190]
    rax = v2970;

    // 0x1811cf36c: mov r12, r11
    r12 = v7066;

    // 0x1811cf38a: mov r9, r8
    r9 = v7272;

    // 0x1811cf38d: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v2846;

    // 0x1811cf394: mov rax, r11
    rax = v7458;

    // 0x1811cf39a: mov rdi, rax
    rdi = v7462;

    // 0x1811cf3a0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2831;

    // 0x1811cf3c3: sub rdi, r8
    rdi = v7484;

    // 0x1811cf3e3: sub rdi, r8
    rdi = v7533;

    // 0x1811cf3ea: sub rdi, rsi
    rdi = v7541;

    // 0x1811cf3fa: add rsi, r8
    rsi = v7502;

    // 0x1811cf401: sub rdx, rsi
    rdx = v7482;

    // 0x1811cf404: sub rdx, r9
    rdx = v7583;

    // 0x1811cf417: add rcx, rsi
    rcx = v7609;

    // 0x1811cf41a: add rcx, r9
    rcx = v7617;

    // 0x1811cf42e: add rdx, rdi
    rdx = v7635;

    // 0x1811cf456: sub rax, rcx
    rax = v7696;

    // 0x1811cf45e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4837;

    // 0x1811cf465: sub rdx, rcx
    rdx = v7710;

    // 0x1811cf468: sub rdx, rax
    rdx = v7712;

    // 0x1811cf46b: mov rsi, rdx
    rsi = v7720;

    // 0x1811cf480: add rcx, r10
    rcx = v7480;

    // 0x1811cf486: add rcx, rax
    rcx = v7752;

    // 0x1811cf496: add rax, rdx
    rax = v7770;

    // 0x1811cf4ae: add rax, qword ptr [rbp - 0x158]
    rax = t259;

    // 0x1811cf4c7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3924;

    // 0x1811cf4e7: add rcx, rdi
    rcx = v7840;

    // 0x1811cf4ee: sub rdi, rcx
    rdi = v7836;

    // 0x1811cf4fb: add rdx, rdi
    rdx = v7862;

    // 0x1811cf502: sub rdi, rdx
    rdi = v7854;

    // 0x1811cf50f: add rsi, rdi
    rsi = v7884;

    // 0x1811cf516: sub rdi, rsi
    rdi = v7876;

    // 0x1811cf519: mov r9, rdi
    r9 = v7898;

    // 0x1811cf526: add rdi, r9
    rdi = v7908;

    // 0x1811cf52d: add rax, r11
    rax = v7458;

    // 0x1811cf530: add rax, rcx
    rax = v7922;

    // 0x1811cf533: add rax, rdx
    rax = v7930;

    // 0x1811cf536: add rax, rsi
    rax = v7938;

    // 0x1811cf539: add rax, rdi
    rax = v7946;

    // 0x1811cf549: add rcx, qword ptr [rbp - 0x30]
    rcx = t260;

    // 0x1811cf554: pop rbp
    rbp = v2057;

    // 0x1803a7231: mov rsp, r12
    rsp = v7423;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6481;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6847;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6969;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7047;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7182;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v8020;

    // 0x18009c52c: mov r8, rdx
    r8 = v8022;

    // 0x18009c52f: imul r8, rax
    r8 = t261;

    // 0x18009c533: mov r15, r8
    r15 = v8184;

    // 0x18009c536: shr r15, 0x20
    r15 = t262;

    // 0x18009c53a: mov rcx, r8
    rcx = v8184;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t263;

    // 0x18009c541: shr r15, cl
    r15 = t264;

    // 0x18009c544: xor r15, r8
    r15 = t265;

    // 0x18009c547: imul r15, rax
    r15 = t266;

    // 0x18009c54b: xor r15, rdx
    r15 = t267;

    // 0x18009c569: imul rax, r15
    rax = t268;

    // 0x18009c577: xor rdi, rdx
    rdi = t269;

    // 0x18009c57a: xor rdi, rax
    rdi = t270;

    // 0x18009c587: imul rax, r15
    rax = t271;

    // 0x18009c595: xor rbx, rax
    rbx = t272;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t273;

    // 0x18009c5eb: sub rax, r15
    rax = t274;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v8263;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v8278;

    // 0x18009c5f8: pop rbx
    rbx = v8040;

    // 0x18009c5f9: pop rdi
    rdi = v8006;

    // 0x18009c5fa: pop rsi
    rsi = v8048;

    // 0x18009c5fb: pop r12
    r12 = v8042;

    // 0x18009c5fd: pop r13
    r13 = v8052;

    // 0x18009c5ff: pop r14
    r14 = v8032;

    // 0x18009c601: pop r15
    r15 = v8028;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t282;
    *(uint8_t*)0x7fff001fee7e = t283;
    *(uint8_t*)0x7fff001fee7d = t284;
    *(uint8_t*)0x7fff001fee7c = t285;
    *(uint8_t*)0x7fff001fee7b = t286;
    *(uint8_t*)0x7fff001fee7a = t287;
    *(uint8_t*)0x7fff001fee79 = t288;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t296;
    *(uint8_t*)0x7fff001feebe = t297;
    *(uint8_t*)0x7fff001feebd = t298;
    *(uint8_t*)0x7fff001feebc = t299;
    *(uint8_t*)0x7fff001feebb = t300;
    *(uint8_t*)0x7fff001feeba = t301;
    *(uint8_t*)0x7fff001feeb9 = t302;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t303;
    *(uint8_t*)0x7fff001feec6 = t304;
    *(uint8_t*)0x7fff001feec5 = t305;
    *(uint8_t*)0x7fff001feec4 = t306;
    *(uint8_t*)0x7fff001feec3 = t307;
    *(uint8_t*)0x7fff001feec2 = t308;
    *(uint8_t*)0x7fff001feec1 = t309;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t310;
    *(uint8_t*)0x7fff001feee6 = t311;
    *(uint8_t*)0x7fff001feee5 = t312;
    *(uint8_t*)0x7fff001feee4 = t313;
    *(uint8_t*)0x7fff001feee3 = t314;
    *(uint8_t*)0x7fff001feee2 = t315;
    *(uint8_t*)0x7fff001feee1 = t316;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t317;
    *(uint8_t*)0x7fff001feefe = t318;
    *(uint8_t*)0x7fff001feefd = t319;
    *(uint8_t*)0x7fff001feefc = t320;
    *(uint8_t*)0x7fff001feefb = t321;
    *(uint8_t*)0x7fff001feefa = t322;
    *(uint8_t*)0x7fff001feef9 = t323;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t324;
    *(uint8_t*)0x7fff001fef0e = t325;
    *(uint8_t*)0x7fff001fef0d = t326;
    *(uint8_t*)0x7fff001fef0c = t327;
    *(uint8_t*)0x7fff001fef0b = t328;
    *(uint8_t*)0x7fff001fef0a = t329;
    *(uint8_t*)0x7fff001fef09 = t330;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t331;
    *(uint8_t*)0x7fff001fef36 = t332;
    *(uint8_t*)0x7fff001fef35 = t333;
    *(uint8_t*)0x7fff001fef34 = t334;
    *(uint8_t*)0x7fff001fef33 = t335;
    *(uint8_t*)0x7fff001fef32 = t336;
    *(uint8_t*)0x7fff001fef31 = t337;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t345;
    *(uint8_t*)0x7fff001fef7e = t346;
    *(uint8_t*)0x7fff001fef7d = t347;
    *(uint8_t*)0x7fff001fef7c = t348;
    *(uint8_t*)0x7fff001fef7b = t349;
    *(uint8_t*)0x7fff001fef7a = t350;
    *(uint8_t*)0x7fff001fef79 = t351;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t352;
    *(uint8_t*)0x7fff001fefbe = t353;
    *(uint8_t*)0x7fff001fefbd = t354;
    *(uint8_t*)0x7fff001fefbc = t355;
    *(uint8_t*)0x7fff001fefbb = t356;
    *(uint8_t*)0x7fff001fefba = t357;
    *(uint8_t*)0x7fff001fefb9 = t358;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e421f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fd1ac3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fd1ad1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180fd1ae3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180fd1af5: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180fd1b0a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1811ce5e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811ce5f0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe9;
    *(uint8_t*)0x7fff001fed4e = 0x32;
    *(uint8_t*)0x7fff001fed4d = 0x6e;
    *(uint8_t*)0x7fff001fed4c = 0xac;
    *(uint8_t*)0x7fff001fed4b = 0x7c;
    *(uint8_t*)0x7fff001fed4a = 0xef;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1811ce601: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v2846;

    // 0x1811ce60d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x1811ce637: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd662949511a0cc95;

    // 0x1811ce63e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2903;

    // 0x1811ce651: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd662949511a0cc96;

    // 0x1811ce66c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x93;
    *(uint8_t*)0x7fff001fecae = 0x44;
    *(uint8_t*)0x7fff001fecad = 0xd0;
    *(uint8_t*)0x7fff001fecac = 0x5f;
    *(uint8_t*)0x7fff001fecab = 0x1f;
    *(uint8_t*)0x7fff001fecaa = 0xe;
    *(uint8_t*)0x7fff001feca9 = 0xf;
    *(uint64_t*)0x7fff001feca8 = v2943;

    // 0x1811ce682: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2970;

    // 0x1811ce68d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2989;

    // 0x1811ce6a2: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1811ce6b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v3025;

    // 0x1811ce6bd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v3038;

    // 0x1811ce6d1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v3053;

    // 0x1811ce6dd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t387;
    *(uint8_t*)0x7fff001fecce = t388;
    *(uint8_t*)0x7fff001feccd = t389;
    *(uint8_t*)0x7fff001feccc = t390;
    *(uint8_t*)0x7fff001feccb = t391;
    *(uint8_t*)0x7fff001fecca = t392;
    *(uint8_t*)0x7fff001fecc9 = t393;
    *(uint64_t*)0x7fff001fecc8 = v3066;

    // 0x1811ce6ec: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3079;

    // 0x1811ce703: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3094;

    // 0x1811ce712: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3107;

    // 0x1811ce721: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3120;

    // 0x1811ce738: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0xc1;
    *(uint8_t*)0x7fff001fedd5 = 0xac;
    *(uint8_t*)0x7fff001fedd4 = 0xec;
    *(uint8_t*)0x7fff001fedd3 = 0xf2;
    *(uint8_t*)0x7fff001fedd2 = 0x3a;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v3135;

    // 0x1811ce744: movdqu xmmword ptr [rax + r10], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1811ce75f: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t394;

    // 0x1811ce763: adc r10d, 0
    *(bytes<0>*)<sym> = t395;

    // 0x1811ce76e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v3211;

    // 0x1811ce775: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x359457;

    // 0x1811ce787: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t403;
    *(uint8_t*)0x7fff001fecd6 = t404;
    *(uint8_t*)0x7fff001fecd5 = t405;
    *(uint8_t*)0x7fff001fecd4 = t406;
    *(uint8_t*)0x7fff001fecd3 = t407;
    *(uint8_t*)0x7fff001fecd2 = t408;
    *(uint8_t*)0x7fff001fecd1 = t409;
    *(uint64_t*)0x7fff001fecd0 = v3051;

    // 0x1811ce7a1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2939;

    // 0x1811ce7a9: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3310;

    // 0x1811ce7bc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xab7e346c284f4344;

    // 0x1811ce7c2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3342;

    // 0x1811ce7d3: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x8c;
    *(uint8_t*)0x7fff001fede6 = 0x92;
    *(uint8_t*)0x7fff001fede5 = 0x17;
    *(uint8_t*)0x7fff001fede4 = 0x17;
    *(uint8_t*)0x7fff001fede3 = 0x2f;
    *(uint8_t*)0x7fff001fede2 = 0x25;
    *(uint8_t*)0x7fff001fede1 = 0xe3;
    *(uint64_t*)0x7fff001fede0 = v2884;

    // 0x1811ce7da: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0xd5;
    *(uint8_t*)0x7fff001fed54 = 0x79;
    *(uint8_t*)0x7fff001fed53 = 0x95;
    *(uint8_t*)0x7fff001fed52 = 0x2;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v3133;

    // 0x1811ce7eb: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3279;

    // 0x1811ce7ef: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x5d;
    *(uint8_t*)0x7fff001fecee = 0x56;
    *(uint8_t*)0x7fff001feced = 0x2a;
    *(uint8_t*)0x7fff001fecec = 0x86;
    *(uint8_t*)0x7fff001feceb = 0x6a;
    *(uint8_t*)0x7fff001fecea = 0xfd;
    *(uint8_t*)0x7fff001fece9 = 0x95;
    *(uint64_t*)0x7fff001fece8 = v3396;

    // 0x1811ce7f9: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3424;

    // 0x1811ce824: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3475;

    // 0x1811ce93a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t410;
    *(uint8_t*)0x7fff001fed76 = t411;
    *(uint8_t*)0x7fff001fed75 = t412;
    *(uint8_t*)0x7fff001fed74 = t413;
    *(uint8_t*)0x7fff001fed73 = t414;
    *(uint8_t*)0x7fff001fed72 = t415;
    *(uint8_t*)0x7fff001fed71 = t416;
    *(uint64_t*)0x7fff001fed70 = v3092;

    // 0x1811ce957: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3852;

    // 0x1811ce968: cmp rbx, rcx
    *(bytes<0>*)<sym> = t417;

    // 0x1811ce97b: and edx, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1811ce97d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t419;
    *(uint8_t*)0x7fff001fedbe = t420;
    *(uint8_t*)0x7fff001fedbd = t421;
    *(uint8_t*)0x7fff001fedbc = t422;
    *(uint8_t*)0x7fff001fedbb = t423;
    *(uint8_t*)0x7fff001fedba = t424;
    *(uint8_t*)0x7fff001fedb9 = t425;
    *(uint64_t*)0x7fff001fedb8 = v3898;

    // 0x1811ce992: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3924;

    // 0x1811cea1f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4095;

    // 0x1811cea37: cmp r9, rcx
    *(bytes<0>*)<sym> = t426;

    // 0x1811cea3e: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = t427;
    *(uint8_t*)0x7fff001fee2c = t427;

    // 0x1811cea7b: cmp r10, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x1811cea82: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t429;
    *(uint8_t*)0x7fff001fee2d = t429;

    // 0x1811ceabf: cmp r10, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1811ceac5: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t431;
    *(uint8_t*)0x7fff001fee2e = t431;

    // 0x1811ceaf4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t432;
    *(uint8_t*)0x7fff001fecde = t433;
    *(uint8_t*)0x7fff001fecdd = t434;
    *(uint8_t*)0x7fff001fecdc = t435;
    *(uint8_t*)0x7fff001fecdb = t436;
    *(uint8_t*)0x7fff001fecda = t437;
    *(uint8_t*)0x7fff001fecd9 = t438;
    *(uint64_t*)0x7fff001fecd8 = v4332;

    // 0x1811ceb73: movzx eax, r15b
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x1811ceb7a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4500;

    // 0x1811ceb96: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4535;

    // 0x1811cebae: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4560;

    // 0x1811cebc3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba36964e896257a6;

    // 0x1811cebca: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811cec09: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbe21439cd80b2f61;

    // 0x1811cec0f: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1811cec59: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfdc4870f9370d647;

    // 0x1811cec62: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1811cec97: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x9e;
    *(uint8_t*)0x7fff001fecf6 = 0x42;
    *(uint8_t*)0x7fff001fecf5 = 0xa5;
    *(uint8_t*)0x7fff001fecf4 = 0x79;
    *(uint8_t*)0x7fff001fecf3 = 0xae;
    *(uint8_t*)0x7fff001fecf2 = 0x5b;
    *(uint8_t*)0x7fff001fecf1 = 0x1f;
    *(uint64_t*)0x7fff001fecf0 = v4837;

    // 0x1811cecc6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x1811ced02: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5000;

    // 0x1811ced10: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t441;
    *(uint8_t*)0x7fff001fee06 = t442;
    *(uint8_t*)0x7fff001fee05 = t443;
    *(uint8_t*)0x7fff001fee04 = t444;
    *(uint8_t*)0x7fff001fee03 = t445;
    *(uint8_t*)0x7fff001fee02 = t446;
    *(uint8_t*)0x7fff001fee01 = t447;
    *(uint64_t*)0x7fff001fee00 = v5017;

    // 0x1811ced3d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t448;
    *(uint8_t*)0x7fff001fed1e = t449;
    *(uint8_t*)0x7fff001fed1d = t450;
    *(uint8_t*)0x7fff001fed1c = t451;
    *(uint8_t*)0x7fff001fed1b = t452;
    *(uint8_t*)0x7fff001fed1a = t453;
    *(uint8_t*)0x7fff001fed19 = t454;
    *(uint64_t*)0x7fff001fed18 = v5056;

    // 0x1811ced4d: inc esi
    *(bytes<0>*)<sym> = t455;

    // 0x1811ced53: and edx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1811ced69: sub edx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1811ced6f: add edx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x1811ceda6: or ebx, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x1811cedac: cmp r9, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x1811cedb6: cmp rax, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x1811cedc0: cmp rsi, r10
    *(bytes<0>*)<sym> = t462;

    // 0x1811cedc3: adc r9d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1811cedc6: add edx, r12d
    *(bytes<0>*)<sym> = t464;

    // 0x1811cedc9: cmp rsi, rax
    *(bytes<0>*)<sym> = t465;

    // 0x1811cedcc: adc edx, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x1811cedcf: sub edx, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x1811cedda: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t468;
    *(uint8_t*)0x7fff001fed86 = t469;
    *(uint8_t*)0x7fff001fed85 = t470;
    *(uint8_t*)0x7fff001fed84 = t471;
    *(uint8_t*)0x7fff001fed83 = t472;
    *(uint8_t*)0x7fff001fed82 = t473;
    *(uint8_t*)0x7fff001fed81 = t474;
    *(uint64_t*)0x7fff001fed80 = v5337;

    // 0x1811cedea: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v5366;

    // 0x1811cedf2: mov ecx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x1811cedf5: sub ecx, r13d
    *(bytes<0>*)<sym> = t483;

    // 0x1811cee00: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t484;

    // 0x1811cee0d: or esi, r15d
    *(bytes<0>*)<sym> = t485;

    // 0x1811cee10: lea edi, [r15 + rdx*2]
    *(bytes<0>*)<sym> = t486;

    // 0x1811cee14: sub edi, esi
    *(bytes<0>*)<sym> = t487;

    // 0x1811cee19: add edx, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x1811cee1e: sub edx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1811cee20: lea ebx, [rcx + r8]
    *(bytes<0>*)<sym> = t490;

    // 0x1811cee24: inc ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1811cee29: and edx, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x1811cee2b: inc edi
    *(bytes<0>*)<sym> = t493;

    // 0x1811cee30: sub edi, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1811cee40: sub r8d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1811cee47: add r8d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1811cee5d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5542;

    // 0x1811cee6b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v5562;

    // 0x1811cee76: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5583;

    // 0x1811cee8a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t504;
    *(uint8_t*)0x7fff001fed2e = t505;
    *(uint8_t*)0x7fff001fed2d = t506;
    *(uint8_t*)0x7fff001fed2c = t507;
    *(uint8_t*)0x7fff001fed2b = t508;
    *(uint8_t*)0x7fff001fed2a = t509;
    *(uint8_t*)0x7fff001fed29 = t510;
    *(uint64_t*)0x7fff001fed28 = v5608;

    // 0x1811cee99: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5629;

    // 0x1811ceea2: mov r11d, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x1811ceea5: and r11d, edx
    *(bytes<0>*)<sym> = t512;

    // 0x1811ceea8: and r13d, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1811ceeab: and eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1811ceead: and r14d, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1811ceeb0: and ebx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1811ceeb2: and r12d, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1811ceeb5: and edi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x1811ceebe: mov ecx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1811ceec1: and ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1811ceec3: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t521;
    *(uint8_t*)0x7fff001fed9a = t522;
    *(uint8_t*)0x7fff001fed99 = t523;
    *(uint8_t*)0x7fff001fed98 = t524;
    *(uint32_t*)0x7fff001fed98 = v5720;

    // 0x1811ceecc: or esi, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x1811ceed2: cmp r11d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1811ceed9: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5760;

    // 0x1811ceee2: cmp r14d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x1811ceee8: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t528;
    *(uint32_t*)0x7fff001fed94 = t529;

    // 0x1811ceeee: lea eax, [r8 + r15]
    *(bytes<0>*)<sym> = t530;

    // 0x1811ceef2: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint32_t*)0x7fff001fed9c = v5797;

    // 0x1811ceef8: add r9d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1811ceefe: and r11d, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1811cef01: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001feda7 = t537;
    *(uint8_t*)0x7fff001feda6 = t538;
    *(uint8_t*)0x7fff001feda5 = t539;
    *(uint8_t*)0x7fff001feda4 = t540;
    *(uint32_t*)0x7fff001feda4 = v5818;

    // 0x1811cef08: sub r9d, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1811cef0b: sub r9d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1811cef11: and eax, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1811cef13: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t544;
    *(uint8_t*)0x7fff001feda2 = t545;
    *(uint8_t*)0x7fff001feda1 = t546;
    *(uint8_t*)0x7fff001feda0 = t547;
    *(uint32_t*)0x7fff001feda0 = v5853;

    // 0x1811cef1b: cmp r13d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1811cef21: add ecx, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x1811cef24: and ecx, 0x7f
    *(bytes<0>*)<sym> = t550;

    // 0x1811cef2a: cmp r14d, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x1811cef31: lea eax, [rcx + r8]
    *(bytes<0>*)<sym> = t552;

    // 0x1811cef35: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t553;
    *(uint8_t*)0x7fff001fed46 = t554;
    *(uint8_t*)0x7fff001fed45 = t555;
    *(uint8_t*)0x7fff001fed44 = t556;
    *(uint8_t*)0x7fff001fed43 = t557;
    *(uint8_t*)0x7fff001fed42 = t558;
    *(uint8_t*)0x7fff001fed41 = t559;
    *(uint64_t*)0x7fff001fed40 = v5920;

    // 0x1811cef3c: and ecx, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1811cef3f: lea ebx, [rax + r9]
    *(bytes<0>*)<sym> = t561;

    // 0x1811cef46: and r9d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1811cef4c: cmp edi, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x1811cef61: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t564;
    *(uint8_t*)0x7fff001fee0e = t565;
    *(uint8_t*)0x7fff001fee0d = t566;
    *(uint8_t*)0x7fff001fee0c = t567;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v5975;

    // 0x1811cef65: add ecx, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x1811cef68: sub ebx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x1811cef6a: and edx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x1811cef83: sub ebx, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1811cef8a: add ebx, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x1811cef95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t576;
    *(uint8_t*)0x7fff001fedee = t577;
    *(uint8_t*)0x7fff001feded = t578;
    *(uint8_t*)0x7fff001fedec = t579;
    *(uint8_t*)0x7fff001fedeb = t580;
    *(uint8_t*)0x7fff001fedea = t581;
    *(uint8_t*)0x7fff001fede9 = t582;
    *(uint64_t*)0x7fff001fede8 = v6076;

    // 0x1811cef9c: or r14d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1811cefa1: cmp dword ptr [rbp - 0x98], r11d
    *(bytes<0>*)<sym> = t584;

    // 0x1811cefbd: mov qword ptr [r15 + r11], r12
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6121;

    // 0x1811cefc4: test dword ptr [rbp - 0x94], 0x1ffffff
    *(bytes<0>*)<sym> = t585;

    // 0x1811cefd2: and r12d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t586;

    // 0x1811cefd9: or r12d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x1811cefde: cmp dword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = t552;

    // 0x1811cefe8: and eax, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x1811ceff5: cmp r11d, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x1811ceffc: or r8d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x1811cf001: cmp r11d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t591;

    // 0x1811cf00b: mov r15d, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t529;

    // 0x1811cf012: add esi, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x1811cf015: neg esi
    *(bytes<0>*)<sym> = t593;

    // 0x1811cf01a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t594;

    // 0x1811cf024: and r11d, r15d
    *(bytes<0>*)<sym> = t595;

    // 0x1811cf027: or r11d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1811cf02c: cmp edx, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x1811cf034: test ecx, ecx
    *(bytes<0>*)<sym> = v5994;

    // 0x1811cf039: and edx, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x1811cf03c: or edx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1811cf03e: add r11d, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x1811cf041: add r11d, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1811cf044: add ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t602;

    // 0x1811cf047: add ebx, r12d
    *(bytes<0>*)<sym> = t603;

    // 0x1811cf04a: add ebx, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x1811cf04d: sub ebx, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x1811cf0a7: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t606;
    *(uint8_t*)0x7fff001fee46 = t607;
    *(uint8_t*)0x7fff001fee45 = t608;
    *(uint8_t*)0x7fff001fee44 = t609;
    *(uint8_t*)0x7fff001fee43 = t610;
    *(uint8_t*)0x7fff001fee42 = t611;
    *(uint8_t*)0x7fff001fee41 = t612;
    *(uint64_t*)0x7fff001fee40 = v6489;

    // 0x1811cf0ab: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v6481;

    // 0x1811cf10b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6584;

    // 0x1811cf14d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t620;
    *(uint8_t*)0x7fff001fedae = t621;
    *(uint8_t*)0x7fff001fedad = t622;
    *(uint8_t*)0x7fff001fedac = t623;
    *(uint8_t*)0x7fff001fedab = t624;
    *(uint8_t*)0x7fff001fedaa = t625;
    *(uint8_t*)0x7fff001feda9 = t626;
    *(uint64_t*)0x7fff001feda8 = v6665;

    // 0x1811cf1c5: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t627;
    *(uint8_t*)0x7fff001feec6 = t628;
    *(uint8_t*)0x7fff001feec5 = t629;
    *(uint8_t*)0x7fff001feec4 = t630;
    *(uint8_t*)0x7fff001feec3 = t631;
    *(uint8_t*)0x7fff001feec2 = t632;
    *(uint8_t*)0x7fff001feec1 = t633;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x1811cf223: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t634;
    *(uint8_t*)0x7fff001fef36 = t635;
    *(uint8_t*)0x7fff001fef35 = t636;
    *(uint8_t*)0x7fff001fef34 = t637;
    *(uint8_t*)0x7fff001fef33 = t638;
    *(uint8_t*)0x7fff001fef32 = t639;
    *(uint8_t*)0x7fff001fef31 = t640;
    *(uint64_t*)0x7fff001fef30 = v6969;

    // 0x1811cf25b: mov qword ptr [rsi + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t641;
    *(uint8_t*)0x7fff001fef3e = t642;
    *(uint8_t*)0x7fff001fef3d = t643;
    *(uint8_t*)0x7fff001fef3c = t644;
    *(uint8_t*)0x7fff001fef3b = t645;
    *(uint8_t*)0x7fff001fef3a = t646;
    *(uint8_t*)0x7fff001fef39 = t647;
    *(uint64_t*)0x7fff001fef38 = v7047;

    // 0x1811cf2b6: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v7182;

    // 0x1811cf335: movzx esi, sil
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1811cf36f: mov qword ptr [r11 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7407;

    // 0x1811cf376: mov qword ptr [r11 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v7415;

    // 0x1811cf431: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7647;

    // 0x1811cf499: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7778;

    // 0x1811cf4b5: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t657;
    *(uint8_t*)0x7fff001feff6 = t658;
    *(uint8_t*)0x7fff001feff5 = t659;
    *(uint8_t*)0x7fff001feff4 = t660;
    *(uint8_t*)0x7fff001feff3 = t661;
    *(uint8_t*)0x7fff001feff2 = t662;
    *(uint8_t*)0x7fff001feff1 = t663;
    *(uint64_t*)0x7fff001feff0 = v7807;

    // 0x1803a7234: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7239;

    // 0x1803a7241: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7246;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t664;
    *(uint8_t*)0x7fff001feff6 = t665;
    *(uint8_t*)0x7fff001feff5 = t666;
    *(uint8_t*)0x7fff001feff4 = t667;
    *(uint8_t*)0x7fff001feff3 = t668;
    *(uint8_t*)0x7fff001feff2 = t669;
    *(uint8_t*)0x7fff001feff1 = t670;
    *(uint64_t*)0x7fff001feff0 = v8028;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t671;
    *(uint8_t*)0x7fff001fefee = t672;
    *(uint8_t*)0x7fff001fefed = t673;
    *(uint8_t*)0x7fff001fefec = t674;
    *(uint8_t*)0x7fff001fefeb = t675;
    *(uint8_t*)0x7fff001fefea = t676;
    *(uint8_t*)0x7fff001fefe9 = t677;
    *(uint64_t*)0x7fff001fefe8 = v8032;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t678;
    *(uint8_t*)0x7fff001fefe6 = t679;
    *(uint8_t*)0x7fff001fefe5 = t680;
    *(uint8_t*)0x7fff001fefe4 = t681;
    *(uint8_t*)0x7fff001fefe3 = t682;
    *(uint8_t*)0x7fff001fefe2 = t683;
    *(uint8_t*)0x7fff001fefe1 = t684;
    *(uint64_t*)0x7fff001fefe0 = v8052;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = t685;
    *(uint8_t*)0x7fff001fefde = t686;
    *(uint8_t*)0x7fff001fefdd = t687;
    *(uint8_t*)0x7fff001fefdc = t688;
    *(uint8_t*)0x7fff001fefdb = t689;
    *(uint8_t*)0x7fff001fefda = t690;
    *(uint8_t*)0x7fff001fefd9 = t691;
    *(uint64_t*)0x7fff001fefd8 = v8042;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t692;
    *(uint8_t*)0x7fff001fefd6 = t693;
    *(uint8_t*)0x7fff001fefd5 = t694;
    *(uint8_t*)0x7fff001fefd4 = t695;
    *(uint8_t*)0x7fff001fefd3 = t696;
    *(uint8_t*)0x7fff001fefd2 = t697;
    *(uint8_t*)0x7fff001fefd1 = t698;
    *(uint64_t*)0x7fff001fefd0 = v8048;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t699;
    *(uint8_t*)0x7fff001fefce = t700;
    *(uint8_t*)0x7fff001fefcd = t701;
    *(uint8_t*)0x7fff001fefcc = t702;
    *(uint8_t*)0x7fff001fefcb = t703;
    *(uint8_t*)0x7fff001fefca = t704;
    *(uint8_t*)0x7fff001fefc9 = t705;
    *(uint64_t*)0x7fff001fefc8 = v8006;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t706;
    *(uint8_t*)0x7fff001fefc6 = t707;
    *(uint8_t*)0x7fff001fefc5 = t708;
    *(uint8_t*)0x7fff001fefc4 = t709;
    *(uint8_t*)0x7fff001fefc3 = t710;
    *(uint8_t*)0x7fff001fefc2 = t711;
    *(uint8_t*)0x7fff001fefc1 = t712;
    *(uint64_t*)0x7fff001fefc0 = v8040;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xb9ce34adf5787f70: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t713;
    *(uint8_t*)0xb9ce34adf5787f70 = t713;

    // 0xb9ce34adf5787f72: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t714;
    *(uint8_t*)0xb9ce34adf5787f70 = t714;

    // 0xb9ce34adf5787f74: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t715;
    *(uint8_t*)0xb9ce34adf5787f70 = t715;

    // 0xb9ce34adf5787f76: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t716;
    *(uint8_t*)0xb9ce34adf5787f70 = t716;

    // 0xb9ce34adf5787f78: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t717;
    *(uint8_t*)0xb9ce34adf5787f70 = t717;

    // 0xb9ce34adf5787f7a: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t718;
    *(uint8_t*)0xb9ce34adf5787f70 = t718;

    // 0xb9ce34adf5787f7c: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t719;
    *(uint8_t*)0xb9ce34adf5787f70 = t719;

    // 0xb9ce34adf5787f7e: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t720;
    *(uint8_t*)0xb9ce34adf5787f70 = t720;

    // 0xb9ce34adf5787f80: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t721;
    *(uint8_t*)0xb9ce34adf5787f70 = t721;

    // 0xb9ce34adf5787f82: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t722;
    *(uint8_t*)0xb9ce34adf5787f70 = t722;

    // 0xb9ce34adf5787f84: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t723;
    *(uint8_t*)0xb9ce34adf5787f70 = t723;

    // 0xb9ce34adf5787f86: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t724;
    *(uint8_t*)0xb9ce34adf5787f70 = t724;

    // 0xb9ce34adf5787f88: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t725;
    *(uint8_t*)0xb9ce34adf5787f70 = t725;

    // 0xb9ce34adf5787f8a: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t726;
    *(uint8_t*)0xb9ce34adf5787f70 = t726;

    // 0xb9ce34adf5787f8c: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t727;
    *(uint8_t*)0xb9ce34adf5787f70 = t727;

    // 0xb9ce34adf5787f8e: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t728;
    *(uint8_t*)0xb9ce34adf5787f70 = t728;

    // 0xb9ce34adf5787f90: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t729;
    *(uint8_t*)0xb9ce34adf5787f70 = t729;

    // 0xb9ce34adf5787f92: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t730;
    *(uint8_t*)0xb9ce34adf5787f70 = t730;

    // 0xb9ce34adf5787f94: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t731;
    *(uint8_t*)0xb9ce34adf5787f70 = t731;

    // 0xb9ce34adf5787f96: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t732;
    *(uint8_t*)0xb9ce34adf5787f70 = t732;

    // 0xb9ce34adf5787f98: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t733;
    *(uint8_t*)0xb9ce34adf5787f70 = t733;

    // 0xb9ce34adf5787f9a: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t734;
    *(uint8_t*)0xb9ce34adf5787f70 = t734;

    // 0xb9ce34adf5787f9c: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t735;
    *(uint8_t*)0xb9ce34adf5787f70 = t735;

    // 0xb9ce34adf5787f9e: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t736;
    *(uint8_t*)0xb9ce34adf5787f70 = t736;

    // 0xb9ce34adf5787fa0: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t737;
    *(uint8_t*)0xb9ce34adf5787f70 = t737;

    // 0xb9ce34adf5787fa2: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t738;
    *(uint8_t*)0xb9ce34adf5787f70 = t738;

    // 0xb9ce34adf5787fa4: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t739;
    *(uint8_t*)0xb9ce34adf5787f70 = t739;

    // 0xb9ce34adf5787fa6: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t740;
    *(uint8_t*)0xb9ce34adf5787f70 = t740;

    // 0xb9ce34adf5787fa8: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t741;
    *(uint8_t*)0xb9ce34adf5787f70 = t741;

    // 0xb9ce34adf5787faa: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t742;
    *(uint8_t*)0xb9ce34adf5787f70 = t742;

    // 0xb9ce34adf5787fac: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t743;
    *(uint8_t*)0xb9ce34adf5787f70 = t743;

    // 0xb9ce34adf5787fae: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t744;
    *(uint8_t*)0xb9ce34adf5787f70 = t744;

    // 0xb9ce34adf5787fb0: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t745;
    *(uint8_t*)0xb9ce34adf5787f70 = t745;

    // 0xb9ce34adf5787fb2: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t746;
    *(uint8_t*)0xb9ce34adf5787f70 = t746;

    // 0xb9ce34adf5787fb4: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t747;
    *(uint8_t*)0xb9ce34adf5787f70 = t747;

    // 0xb9ce34adf5787fb6: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t748;
    *(uint8_t*)0xb9ce34adf5787f70 = t748;

    // 0xb9ce34adf5787fb8: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t749;
    *(uint8_t*)0xb9ce34adf5787f70 = t749;

    // 0xb9ce34adf5787fba: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t750;
    *(uint8_t*)0xb9ce34adf5787f70 = t750;

    // 0xb9ce34adf5787fbc: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t751;
    *(uint8_t*)0xb9ce34adf5787f70 = t751;

    // 0xb9ce34adf5787fbe: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t752;
    *(uint8_t*)0xb9ce34adf5787f70 = t752;

    // 0xb9ce34adf5787fc0: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t753;
    *(uint8_t*)0xb9ce34adf5787f70 = t753;

    // 0xb9ce34adf5787fc2: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t754;
    *(uint8_t*)0xb9ce34adf5787f70 = t754;

    // 0xb9ce34adf5787fc4: add byte ptr [rax], al
    *(uint8_t*)0xb9ce34adf5787f70 = t755;
    *(uint8_t*)0xb9ce34adf5787f70 = t755;
```
