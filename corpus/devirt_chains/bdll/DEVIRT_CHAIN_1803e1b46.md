# Devirtualized pseudocode — chain bdll_1803e1b46

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e1b46` |
| seed | `0x1deac3fb57c763eb` |
| insns_emulated | `3443` |
| expected_insns | `820` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcf359eec7bee4009` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 6370 |
| stmts after lifting | 2194 |
| constant-only writes before fold | 1212 |
| constant-only writes after fold  | 1212 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x67c4e80c98fdbd44
   rcx = 0x25850a47267d0c5a
   rdx = 0x17c0
   r12 = 0x600000000400
   r13 = 0xa911bcdc41ad7b88
   rsp = 0x7fff001fef58
   rip = 0xcf359eec7bee400b
```

## CSE common sub-expressions

```
    t1 = (v2920 - v2922)
    t2 = (v3302 ^ v3300)
    t3 = (v3304 * v3300)
    t4 = (v3315 >> 0x3c)
    t5 = (v3324 >> 0x20)
    t6 = (v3326 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
    t7 = (v3342 ^ v3340)
    t8 = (v3344 * v3340)
    t9 = (v3355 >> 0x3c)
   t10 = (v3364 >> 0x20)
   t11 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t12 = (v3333 ^ v3311)
   t13 = (v3380 * v3300)
   t14 = (v3373 ^ v3351)
   t15 = (v3391 * v3340)
   t16 = (v3398 ^ v3387)
   t17 = (v3409 + v3402)
   t18 = (v3421 ^ v3419)
   t19 = (v3423 * v3419)
   t20 = (v3434 >> 0x3c)
   t21 = (v3443 >> 0x20)
   t22 = (v3445 >> (zext<64>(extract<7:0>(v3436)) & 0x3f))
   t23 = (v3452 ^ v3430)
   t24 = (v3459 * v3419)
   t25 = (v3466 ^ v3387)
   t26 = (v3477 ^ v3470)
   t27 = (v3488 ^ v3486)
   t28 = (v3501 * v3486)
   t29 = (v3512 >> 0x3c)
   t30 = (v3521 >> 0x20)
   t31 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t32 = (v3530 ^ v3508)
   t33 = (v3537 * v3486)
   t34 = (v3544 ^ v3387)
   t35 = (v3555 ^ v3548)
   t36 = (v3557 | v3479)
   t37 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t38 = (v3755 ^ v3742)
   t39 = (v3757 * v3742)
   t40 = (v3768 >> 0x3c)
   t41 = (v3777 >> 0x20)
   t42 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t43 = (v3786 ^ v3764)
   t44 = (v3793 * v3742)
   t45 = (v3800 ^ v3387)
   t46 = concat(0x0, ((v3826 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3830)
   t48 = (v3831 * v3411)
   t49 = (v3865 ^ v3861)
   t50 = (v3867 * v3861)
   t51 = (v3878 >> 0x3c)
   t52 = (v3887 >> 0x20)
   t53 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t54 = (v3896 ^ v3874)
   t55 = (v3903 * v3861)
   t56 = (v3914 ^ v3916)
   t57 = (v3918 * v3916)
   t58 = (v3929 >> 0x3c)
   t59 = (v3938 >> 0x20)
   t60 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t61 = (v3947 ^ v3925)
   t62 = (v3954 * v3916)
   t63 = (v3961 ^ v3910)
   t64 = (v3972 ^ v3965)
   t65 = (v3981 ^ v3983)
   t66 = (v3985 * v3983)
   t67 = (v3996 >> 0x3c)
   t68 = (v4005 >> 0x20)
   t69 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t70 = (v4014 ^ v3992)
   t71 = (v4021 * v3983)
   t72 = (v4028 ^ v3910)
   t73 = (v4039 ^ v4041)
   t74 = (v4043 * v4041)
   t75 = (v4054 >> 0x3c)
   t76 = (v4063 >> 0x20)
   t77 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t78 = (v4079 ^ v4032)
   t79 = (v4081 | v3974)
   t80 = (v4072 ^ v4050)
   t81 = (v4095 * v4041)
   t82 = (v4102 ^ v3910)
   t83 = (v4113 ^ v4106)
   t84 = (v4144 - v3838)
   t85 = (v4146 + 0x4cb91)
   t86 = (v4115 | v4088)
   t87 = concat(0x0, ((v4171 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4177)
   t89 = (v4198 ^ v4200)
   t90 = (v4202 * v4200)
   t91 = (v4213 >> 0x3c)
   t92 = (v4222 >> 0x20)
   t93 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
   t94 = (v4231 ^ v4209)
   t95 = (v4238 * v4200)
   t96 = (v4245 ^ v3910)
   t97 = (v4256 + v3838)
   t98 = (v3838 + v4162)
   t99 = (v4249 - v4277)
  t100 = (v4295 + v4285)
  t101 = (v4297 * v4185)
  t102 = concat(extract<63:8>(v3910), 0x0)
  t103 = (v4293 + v4305)
  t104 = (v4547 - v4528)
  t105 = concat(extract<63:8>(v4305), 0x0)
  t106 = (v4819 - v4821)
  t107 = (v4839 + v4831)
  t108 = (v4927 - v4919)
  t109 = (v5500 - v4528)
  t110 = (v5578 + v5570)
  t111 = (v4162 + v4258)
  t112 = (v5588 + v4305)
  t113 = (v5620 + v5612)
  t114 = zext<?>(v5676)
  t115 = (v5668 ^ v5679)
  t116 = (v5681 - v5688)
  t117 = (v5698 | v5700)
  t118 = (v5690 * v5702)
  t119 = (v5713 - v5688)
  t120 = (v5688 + v5709)
  t121 = (v5753 - v5723)
  t122 = (v5715 - v5709)
  t123 = -(v5811)
  t124 = (v5863 + v5865)
  t125 = (v5865 - v5886)
  t126 = (v5888 + v5220)
  t127 = (v5904 + v5896)
  t128 = (v5906 * v5702)
  t129 = (v5886 + v5924)
  t130 = (v5938 - v5928)
  t131 = (v5916 + v5940)
  t132 = (v5958 ^ v5679)
  t133 = (v5980 - v5928)
  t134 = (v6013 - v6023)
  t135 = (v6025 + v5280)
  t136 = (v6041 + v6033)
  t137 = (v6043 * v5702)
  t138 = (v6099 * v4178)
  t139 = (v6124 - v6023)
  t140 = (v6126 + v5300)
  t141 = (v6134 - v6051)
  t142 = (v6093 - v6111)
  t143 = (v6164 + v6156)
  t144 = (v6189 + v6023)
  t145 = -(v6189)
  t146 = (v6234 + v6226)
  t147 = -(v5972)
  t148 = (v6344 - v2857)
  t149 = (v6346 + v5320)
  t150 = (v6354 - v6051)
  t151 = (v6447 - v3646)
  t152 = (v6457 + v6449)
  t153 = (v6467 + v3666)
  t154 = (v6492 ^ v2966)
  t155 = (v6507 - v6509)
  t156 = (v5677 - v6509)
  t157 = (v6500 - v6592)
  t158 = (v6683 - v6681)
  t159 = (v6685 + v5300)
  t160 = (v6705 - v6681)
  t161 = (v6858 + v4258)
  t162 = (v6895 + v6887)
  t163 = (v6917 + v6909)
  t164 = (v6931 + v6107)
  t165 = (v6979 + v6971)
  t166 = (v6981 + v5645)
  t167 = (v7222 * v7220)
  t168 = (v7228 >> 0x20)
  t169 = (v7237 >> 0x3c)
  t170 = (v7230 >> (zext<64>(extract<7:0>(v7239)) & 0x3f))
  t171 = (v7246 ^ v7224)
  t172 = (v7253 * v7220)
  t173 = (v7260 ^ v7029)
  t174 = (v7271 * v7264)
  t175 = (v7277 ^ v7029)
  t176 = (v7279 ^ v7273)
  t177 = (v7293 * v7264)
  t178 = (v7299 - v7295)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2247)
  t236 = extract<55:48>(v2247)
  t237 = extract<47:40>(v2247)
  t238 = extract<39:32>(v2247)
  t239 = extract<31:24>(v2247)
  t240 = extract<23:16>(v2247)
  t241 = extract<15:8>(v2247)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2053)
  t250 = extract<55:48>(v2053)
  t251 = extract<47:40>(v2053)
  t252 = extract<39:32>(v2053)
  t253 = extract<31:24>(v2053)
  t254 = extract<23:16>(v2053)
  t255 = extract<15:8>(v2053)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2805)
  t264 = extract<55:48>(v2805)
  t265 = extract<47:40>(v2805)
  t266 = extract<39:32>(v2805)
  t267 = extract<31:24>(v2805)
  t268 = extract<23:16>(v2805)
  t269 = extract<15:8>(v2805)
  t270 = extract<63:56>(v2818)
  t271 = extract<55:48>(v2818)
  t272 = extract<47:40>(v2818)
  t273 = extract<39:32>(v2818)
  t274 = extract<31:24>(v2818)
  t275 = extract<23:16>(v2818)
  t276 = extract<15:8>(v2818)
  t277 = extract<63:56>(v2844)
  t278 = extract<55:48>(v2844)
  t279 = extract<47:40>(v2844)
  t280 = extract<39:32>(v2844)
  t281 = extract<31:24>(v2844)
  t282 = extract<23:16>(v2844)
  t283 = extract<15:8>(v2844)
  t284 = extract<63:56>(v2857)
  t285 = extract<55:48>(v2857)
  t286 = extract<47:40>(v2857)
  t287 = extract<39:32>(v2857)
  t288 = extract<31:24>(v2857)
  t289 = extract<23:16>(v2857)
  t290 = extract<15:8>(v2857)
  t291 = extract<63:56>(v2870)
  t292 = extract<55:48>(v2870)
  t293 = extract<47:40>(v2870)
  t294 = extract<39:32>(v2870)
  t295 = extract<31:24>(v2870)
  t296 = extract<23:16>(v2870)
  t297 = extract<15:8>(v2870)
  t298 = extract<63:56>(v2940)
  t299 = extract<55:48>(v2940)
  t300 = extract<47:40>(v2940)
  t301 = extract<39:32>(v2940)
  t302 = extract<31:24>(v2940)
  t303 = extract<23:16>(v2940)
  t304 = extract<15:8>(v2940)
  t305 = extract<63:56>(v2966)
  t306 = extract<55:48>(v2966)
  t307 = extract<47:40>(v2966)
  t308 = extract<39:32>(v2966)
  t309 = extract<31:24>(v2966)
  t310 = extract<23:16>(v2966)
  t311 = extract<15:8>(v2966)
  t312 = extract<63:56>(v2979)
  t313 = extract<55:48>(v2979)
  t314 = extract<47:40>(v2979)
  t315 = extract<39:32>(v2979)
  t316 = extract<31:24>(v2979)
  t317 = extract<23:16>(v2979)
  t318 = extract<15:8>(v2979)
  t319 = extract<63:56>(v2938)
  t320 = extract<55:48>(v2938)
  t321 = extract<47:40>(v2938)
  t322 = extract<39:32>(v2938)
  t323 = extract<31:24>(v2938)
  t324 = extract<23:16>(v2938)
  t325 = extract<15:8>(v2938)
  t326 = (v3804 - v3811)
  t327 = (extract<31:0>(v3828) & extract<31:0>(v3740))
  t328 = (extract<31:0>(v4175) & 0x1)
  t329 = extract<63:56>(v4178)
  t330 = extract<55:48>(v4178)
  t331 = extract<47:40>(v4178)
  t332 = extract<39:32>(v4178)
  t333 = extract<31:24>(v4177)
  t334 = extract<23:16>(v4177)
  t335 = extract<15:8>(v4177)
  t336 = extract<63:56>(v4258)
  t337 = extract<55:48>(v4258)
  t338 = extract<47:40>(v4258)
  t339 = extract<39:32>(v4258)
  t340 = extract<31:24>(v4258)
  t341 = extract<23:16>(v4258)
  t342 = extract<15:8>(v4258)
  t343 = extract<63:56>(v4305)
  t344 = extract<55:48>(v4305)
  t345 = extract<47:40>(v4305)
  t346 = extract<39:32>(v4305)
  t347 = extract<31:24>(v4305)
  t348 = extract<23:16>(v4305)
  t349 = extract<15:8>(v4305)
  t350 = extract<63:56>(v4528)
  t351 = extract<55:48>(v4528)
  t352 = extract<47:40>(v4528)
  t353 = extract<39:32>(v4528)
  t354 = extract<31:24>(v4528)
  t355 = extract<23:16>(v4528)
  t356 = extract<15:8>(v4528)
  t357 = extract<63:56>(v5645)
  t358 = extract<55:48>(v5645)
  t359 = extract<47:40>(v5645)
  t360 = extract<39:32>(v5645)
  t361 = extract<31:24>(v5645)
  t362 = extract<23:16>(v5645)
  t363 = extract<15:8>(v5645)
  t364 = extract<31:0>(v2805)
  t365 = extract<63:56>(v5653)
  t366 = extract<55:48>(v5653)
  t367 = extract<47:40>(v5653)
  t368 = extract<39:32>(v5653)
  t369 = extract<31:24>(v5653)
  t370 = extract<23:16>(v5653)
  t371 = extract<15:8>(v5653)
  t372 = extract<63:56>(v5831)
  t373 = extract<55:48>(v5831)
  t374 = extract<47:40>(v5831)
  t375 = extract<39:32>(v5831)
  t376 = extract<31:24>(v5831)
  t377 = extract<23:16>(v5831)
  t378 = extract<15:8>(v5831)
  t379 = extract<63:56>(v5867)
  t380 = extract<55:48>(v5867)
  t381 = extract<47:40>(v5867)
  t382 = extract<39:32>(v5867)
  t383 = extract<31:24>(v5867)
  t384 = extract<23:16>(v5867)
  t385 = extract<15:8>(v5867)
  t386 = extract<63:56>(v6051)
  t387 = extract<55:48>(v6051)
  t388 = extract<47:40>(v6051)
  t389 = extract<39:32>(v6051)
  t390 = extract<31:24>(v6051)
  t391 = extract<23:16>(v6051)
  t392 = extract<15:8>(v6051)
  t393 = extract<63:56>(v6107)
  t394 = extract<55:48>(v6107)
  t395 = extract<47:40>(v6107)
  t396 = extract<39:32>(v6107)
  t397 = extract<31:24>(v6107)
  t398 = extract<23:16>(v6107)
  t399 = extract<15:8>(v6107)
  t400 = extract<63:56>(v6323)
  t401 = extract<55:48>(v6323)
  t402 = extract<47:40>(v6323)
  t403 = extract<39:32>(v6323)
  t404 = extract<31:24>(v6323)
  t405 = extract<23:16>(v6323)
  t406 = extract<15:8>(v6323)
  t407 = extract<63:56>(v6428)
  t408 = extract<55:48>(v6428)
  t409 = extract<47:40>(v6428)
  t410 = extract<39:32>(v6428)
  t411 = extract<31:24>(v6428)
  t412 = extract<23:16>(v6428)
  t413 = extract<15:8>(v6428)
  t414 = extract<63:56>(v6471)
  t415 = extract<55:48>(v6471)
  t416 = extract<47:40>(v6471)
  t417 = extract<39:32>(v6471)
  t418 = extract<31:24>(v6471)
  t419 = extract<23:16>(v6471)
  t420 = extract<15:8>(v6471)
  t421 = extract<63:56>(v6573)
  t422 = extract<55:48>(v6573)
  t423 = extract<47:40>(v6573)
  t424 = extract<39:32>(v6573)
  t425 = extract<31:24>(v6573)
  t426 = extract<23:16>(v6573)
  t427 = extract<15:8>(v6573)
  t428 = extract<63:56>(v6755)
  t429 = extract<55:48>(v6755)
  t430 = extract<47:40>(v6755)
  t431 = extract<39:32>(v6755)
  t432 = extract<31:24>(v6755)
  t433 = extract<23:16>(v6755)
  t434 = extract<15:8>(v6755)
  t435 = extract<63:56>(v6866)
  t436 = extract<55:48>(v6866)
  t437 = extract<47:40>(v6866)
  t438 = extract<39:32>(v6866)
  t439 = extract<31:24>(v6866)
  t440 = extract<23:16>(v6866)
  t441 = extract<15:8>(v6866)
  t442 = extract<63:56>(v7045)
  t443 = extract<55:48>(v7045)
  t444 = extract<47:40>(v7045)
  t445 = extract<39:32>(v7045)
  t446 = extract<31:24>(v7045)
  t447 = extract<23:16>(v7045)
  t448 = extract<15:8>(v7045)
  t449 = extract<63:56>(v7049)
  t450 = extract<55:48>(v7049)
  t451 = extract<47:40>(v7049)
  t452 = extract<39:32>(v7049)
  t453 = extract<31:24>(v7049)
  t454 = extract<23:16>(v7049)
  t455 = extract<15:8>(v7049)
  t456 = extract<63:56>(v7069)
  t457 = extract<55:48>(v7069)
  t458 = extract<47:40>(v7069)
  t459 = extract<39:32>(v7069)
  t460 = extract<31:24>(v7069)
  t461 = extract<23:16>(v7069)
  t462 = extract<15:8>(v7069)
  t463 = extract<63:56>(v7065)
  t464 = extract<55:48>(v7065)
  t465 = extract<47:40>(v7065)
  t466 = extract<39:32>(v7065)
  t467 = extract<31:24>(v7065)
  t468 = extract<23:16>(v7065)
  t469 = extract<15:8>(v7065)
  t470 = extract<63:56>(v7023)
  t471 = extract<55:48>(v7023)
  t472 = extract<47:40>(v7023)
  t473 = extract<39:32>(v7023)
  t474 = extract<31:24>(v7023)
  t475 = extract<23:16>(v7023)
  t476 = extract<15:8>(v7023)
  t477 = extract<63:56>(v7079)
  t478 = extract<55:48>(v7079)
  t479 = extract<47:40>(v7079)
  t480 = extract<39:32>(v7079)
  t481 = extract<31:24>(v7079)
  t482 = extract<23:16>(v7079)
  t483 = extract<15:8>(v7079)
  t484 = extract<63:56>(v7057)
  t485 = extract<55:48>(v7057)
  t486 = extract<47:40>(v7057)
  t487 = extract<39:32>(v7057)
  t488 = extract<31:24>(v7057)
  t489 = extract<23:16>(v7057)
  t490 = extract<15:8>(v7057)
  t491 = extract<63:56>(v7039)
  t492 = extract<55:48>(v7039)
  t493 = extract<47:40>(v7039)
  t494 = extract<39:32>(v7039)
  t495 = extract<31:24>(v7039)
  t496 = extract<23:16>(v7039)
  t497 = extract<15:8>(v7039)
  t498 = extract<7:0>(v7295)
  t499 = (0x2 * extract<7:0>(v7295))
  t500 = (0x3 * extract<7:0>(v7295))
  t501 = (0x4 * extract<7:0>(v7295))
  t502 = (0x5 * extract<7:0>(v7295))
  t503 = (0x6 * extract<7:0>(v7295))
  t504 = (0x7 * extract<7:0>(v7295))
  t505 = (0x8 * extract<7:0>(v7295))
  t506 = (0x9 * extract<7:0>(v7295))
  t507 = (0xa * extract<7:0>(v7295))
  t508 = (0xb * extract<7:0>(v7295))
  t509 = (0xc * extract<7:0>(v7295))
  t510 = (0xd * extract<7:0>(v7295))
  t511 = (0xe * extract<7:0>(v7295))
  t512 = (0xf * extract<7:0>(v7295))
  t513 = (0x10 * extract<7:0>(v7295))
  t514 = (0x11 * extract<7:0>(v7295))
  t515 = (0x12 * extract<7:0>(v7295))
  t516 = (0x13 * extract<7:0>(v7295))
  t517 = (0x14 * extract<7:0>(v7295))
  t518 = (0x15 * extract<7:0>(v7295))
  t519 = (0x16 * extract<7:0>(v7295))
  t520 = (0x17 * extract<7:0>(v7295))
  t521 = (0x18 * extract<7:0>(v7295))
  t522 = (0x19 * extract<7:0>(v7295))
  t523 = (0x1a * extract<7:0>(v7295))
  t524 = (0x1b * extract<7:0>(v7295))
  t525 = (0x1c * extract<7:0>(v7295))
  t526 = (0x1d * extract<7:0>(v7295))
  t527 = (0x1e * extract<7:0>(v7295))
  t528 = (0x1f * extract<7:0>(v7295))
  t529 = (0x20 * extract<7:0>(v7295))
  t530 = (0x21 * extract<7:0>(v7295))
  t531 = (0x22 * extract<7:0>(v7295))
  t532 = (0x23 * extract<7:0>(v7295))
  t533 = (0x24 * extract<7:0>(v7295))
  t534 = (0x25 * extract<7:0>(v7295))
  t535 = (0x26 * extract<7:0>(v7295))
  t536 = (0x27 * extract<7:0>(v7295))
  t537 = (0x28 * extract<7:0>(v7295))
  t538 = (0x29 * extract<7:0>(v7295))
  t539 = (0x2a * extract<7:0>(v7295))
  t540 = (0x2b * extract<7:0>(v7295))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d6ed7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18087c180: mov rbp, rsp
    rbp = v2770;

    // 0x18087c18a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18087c192: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18087c19b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18087c1a4: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18087c1b0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18087c1b9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18087c1c8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18087c1e0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18087c20d: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18087c21c: sub rax, r11
    rax = t1;

    // 0x18087c223: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18087c22b: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18087c233: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18087c24e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18087c25d: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18087c26c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18087c284: mov rdx, rcx
    rdx = v3005;

    // 0x18087c287: mov r9, rcx
    r9 = v3005;

    // 0x18087c29f: mov rdi, rdx
    rdi = v3055;

    // 0x18087c2a6: or rax, rdi
    rax = v3009;

    // 0x18087c2a9: mov rdi, r9
    rdi = v3018;

    // 0x18087c2d5: add r10, rax
    r10 = v3130;

    // 0x18087c2ef: mov rcx, r8
    rcx = v2936;

    // 0x18087c36f: mov rdi, rsi
    rdi = v2938;

    // 0x18087c372: xor rdi, rdx
    rdi = t2;

    // 0x18087c375: imul rdi, rdx
    rdi = t3;

    // 0x18087c379: mov rcx, rdi
    rcx = v3311;

    // 0x18087c37c: shr rcx, 0x3c
    rcx = t4;

    // 0x18087c380: mov rax, rdi
    rax = v3311;

    // 0x18087c383: shr rax, 0x20
    rax = t5;

    // 0x18087c387: shr rax, cl
    rax = t6;

    // 0x18087c394: mov r11, rsi
    r11 = v2938;

    // 0x18087c397: xor r11, r8
    r11 = t7;

    // 0x18087c39a: imul r11, r8
    r11 = t8;

    // 0x18087c39e: mov rcx, r11
    rcx = v3351;

    // 0x18087c3a1: shr rcx, 0x3c
    rcx = t9;

    // 0x18087c3a5: mov r14, r11
    r14 = v3351;

    // 0x18087c3a8: shr r14, 0x20
    r14 = t10;

    // 0x18087c3ac: shr r14, cl
    r14 = t11;

    // 0x18087c3af: xor rax, rdi
    rax = t12;

    // 0x18087c3b2: imul rax, rdx
    rax = t13;

    // 0x18087c3b6: xor r14, r11
    r14 = t14;

    // 0x18087c3b9: imul r14, r8
    r14 = t15;

    // 0x18087c3bd: xor r14, rax
    r14 = t16;

    // 0x18087c3ca: add rbx, r14
    rbx = t17;

    // 0x18087c3d7: mov rdi, rsi
    rdi = v2938;

    // 0x18087c3da: xor rdi, rdx
    rdi = t18;

    // 0x18087c3dd: imul rdi, rdx
    rdi = t19;

    // 0x18087c3e1: mov rcx, rdi
    rcx = v3430;

    // 0x18087c3e4: shr rcx, 0x3c
    rcx = t20;

    // 0x18087c3e8: mov r11, rdi
    r11 = v3430;

    // 0x18087c3eb: shr r11, 0x20
    r11 = t21;

    // 0x18087c3ef: shr r11, cl
    r11 = t22;

    // 0x18087c3f2: xor r11, rdi
    r11 = t23;

    // 0x18087c3f5: imul r11, rdx
    r11 = t24;

    // 0x18087c3f9: xor r11, rax
    r11 = t25;

    // 0x18087c406: xor r8, r11
    r8 = t26;

    // 0x18087c413: mov rdi, rsi
    rdi = v2938;

    // 0x18087c41d: xor rdi, rdx
    rdi = t27;

    // 0x18087c420: imul rdi, rdx
    rdi = t28;

    // 0x18087c424: mov rcx, rdi
    rcx = v3508;

    // 0x18087c427: shr rcx, 0x3c
    rcx = t29;

    // 0x18087c42b: mov r11, rdi
    r11 = v3508;

    // 0x18087c42e: shr r11, 0x20
    r11 = t30;

    // 0x18087c432: shr r11, cl
    r11 = t31;

    // 0x18087c435: xor r11, rdi
    r11 = t32;

    // 0x18087c438: imul r11, rdx
    r11 = t33;

    // 0x18087c43c: xor r11, rax
    r11 = t34;

    // 0x18087c449: xor rcx, r11
    rcx = t35;

    // 0x18087c464: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3178;

    // 0x18087c476: mov r11, rdi
    r11 = v3623;

    // 0x18087c4a9: mov rdx, qword ptr [rbp - 8]
    rdx = v3251;

    // 0x18087c4ca: or rcx, r8
    rcx = t36;

    // 0x18087c4cd: sete r14b
    r14 = t37;

    // 0x18087c4e2: mov r12, rsi
    r12 = v2938;

    // 0x18087c4e5: xor r12, r8
    r12 = t38;

    // 0x18087c4e8: imul r12, r8
    r12 = t39;

    // 0x18087c4ec: mov rcx, r12
    rcx = v3764;

    // 0x18087c4ef: shr rcx, 0x3c
    rcx = t40;

    // 0x18087c4f3: mov r13, r12
    r13 = v3764;

    // 0x18087c4f6: shr r13, 0x20
    r13 = t41;

    // 0x18087c4fa: shr r13, cl
    r13 = t42;

    // 0x18087c4fd: xor r13, r12
    r13 = t43;

    // 0x18087c500: imul r13, r8
    r13 = t44;

    // 0x18087c504: xor r13, rax
    r13 = t45;

    // 0x18087c517: sete r9b
    r9 = t46;

    // 0x18087c51b: and r9d, r14d
    r9 = t47;

    // 0x18087c51e: imul r9, rbx
    r9 = t48;

    // 0x18087c540: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x18087c544: mov r12, rsi
    r12 = v3863;

    // 0x18087c547: xor r12, rbx
    r12 = t49;

    // 0x18087c54a: imul r12, rbx
    r12 = t50;

    // 0x18087c54e: mov rcx, r12
    rcx = v3874;

    // 0x18087c551: shr rcx, 0x3c
    rcx = t51;

    // 0x18087c555: mov r14, r12
    r14 = v3874;

    // 0x18087c558: shr r14, 0x20
    r14 = t52;

    // 0x18087c55c: shr r14, cl
    r14 = t53;

    // 0x18087c55f: xor r14, r12
    r14 = t54;

    // 0x18087c562: imul r14, rbx
    r14 = t55;

    // 0x18087c566: mov rbx, rsi
    rbx = v3863;

    // 0x18087c573: xor rbx, r12
    rbx = t56;

    // 0x18087c576: imul rbx, r12
    rbx = t57;

    // 0x18087c57a: mov rcx, rbx
    rcx = v3925;

    // 0x18087c57d: shr rcx, 0x3c
    rcx = t58;

    // 0x18087c581: mov r13, rbx
    r13 = v3925;

    // 0x18087c584: shr r13, 0x20
    r13 = t59;

    // 0x18087c588: shr r13, cl
    r13 = t60;

    // 0x18087c58b: xor r13, rbx
    r13 = t61;

    // 0x18087c58e: imul r13, r12
    r13 = t62;

    // 0x18087c592: xor r13, r14
    r13 = t63;

    // 0x18087c59f: xor rbx, r13
    rbx = t64;

    // 0x18087c5a2: mov r13, rsi
    r13 = v3863;

    // 0x18087c5af: xor r13, rax
    r13 = t65;

    // 0x18087c5b2: imul r13, rax
    r13 = t66;

    // 0x18087c5b6: mov rcx, r13
    rcx = v3992;

    // 0x18087c5b9: shr rcx, 0x3c
    rcx = t67;

    // 0x18087c5bd: mov r12, r13
    r12 = v3992;

    // 0x18087c5c0: shr r12, 0x20
    r12 = t68;

    // 0x18087c5c4: shr r12, cl
    r12 = t69;

    // 0x18087c5c7: xor r12, r13
    r12 = t70;

    // 0x18087c5ca: imul r12, rax
    r12 = t71;

    // 0x18087c5ce: xor r12, r14
    r12 = t72;

    // 0x18087c5d1: mov rdx, rsi
    rdx = v3863;

    // 0x18087c5de: xor rdx, r13
    rdx = t73;

    // 0x18087c5e1: imul rdx, r13
    rdx = t74;

    // 0x18087c5e5: mov rcx, rdx
    rcx = v4050;

    // 0x18087c5e8: shr rcx, 0x3c
    rcx = t75;

    // 0x18087c5ec: mov rax, rdx
    rax = v4050;

    // 0x18087c5ef: shr rax, 0x20
    rax = t76;

    // 0x18087c5f3: shr rax, cl
    rax = t77;

    // 0x18087c600: xor rcx, r12
    rcx = t78;

    // 0x18087c603: or rcx, rbx
    rcx = t79;

    // 0x18087c606: xor rax, rdx
    rax = t80;

    // 0x18087c609: imul rax, r13
    rax = t81;

    // 0x18087c60d: xor rax, r14
    rax = t82;

    // 0x18087c61a: xor rdx, rax
    rdx = t83;

    // 0x18087c637: sub rbx, r9
    rbx = t84;

    // 0x18087c63a: add rbx, 0x4cb91
    rbx = t85;

    // 0x18087c641: imul rbx, rax
    rbx = v4154;

    // 0x18087c645: or rdx, rcx
    rdx = t86;

    // 0x18087c64d: sete al
    rax = t87;

    // 0x18087c650: and eax, r8d
    rax = t88;

    // 0x18087c653: mov rdi, rax
    rdi = v4178;

    // 0x18087c65a: mov rax, rsi
    rax = v3863;

    // 0x18087c667: xor rax, rdx
    rax = t89;

    // 0x18087c66a: imul rax, rdx
    rax = t90;

    // 0x18087c66e: mov rcx, rax
    rcx = v4209;

    // 0x18087c671: shr rcx, 0x3c
    rcx = t91;

    // 0x18087c675: mov rsi, rax
    rsi = v4209;

    // 0x18087c678: shr rsi, 0x20
    rsi = t92;

    // 0x18087c67c: shr rsi, cl
    rsi = t93;

    // 0x18087c67f: xor rsi, rax
    rsi = t94;

    // 0x18087c682: imul rsi, rdx
    rsi = t95;

    // 0x18087c686: xor rsi, r14
    rsi = t96;

    // 0x18087c689: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x18087c68d: add rax, r9
    rax = t97;

    // 0x18087c697: add r9, rbx
    r9 = t98;

    // 0x18087c69a: sub rsi, r9
    rsi = t99;

    // 0x18087c69d: mov r10, r9
    r10 = v4277;

    // 0x18087c6aa: add r9, rsi
    r9 = t100;

    // 0x18087c6ad: imul r9, rdi
    r9 = t101;

    // 0x18087c6c5: seta r14b
    r14 = t102;

    // 0x18087c6d3: mov r8, qword ptr [rbp - 0x50]
    r8 = v2992;

    // 0x18087c6d7: mov r13, r8
    r13 = v4334;

    // 0x18087c6da: xor r13, r12
    r13 = v4332;

    // 0x18087c6e1: mov rcx, r13
    rcx = v4345;

    // 0x18087c6e8: mov rdx, r13
    rdx = v4345;

    // 0x18087c6fc: mov rax, r8
    rax = v4334;

    // 0x18087c6ff: xor rax, rdi
    rax = v4374;

    // 0x18087c706: mov rcx, rax
    rcx = v4385;

    // 0x18087c70d: mov rsi, rax
    rsi = v4385;

    // 0x18087c73f: mov rsi, r8
    rsi = v4334;

    // 0x18087c742: xor rsi, rax
    rsi = v4452;

    // 0x18087c749: mov rcx, rsi
    rcx = v4463;

    // 0x18087c750: mov rdi, rsi
    rdi = v4463;

    // 0x18087c777: add r10, r9
    r10 = t103;

    // 0x18087c788: sub r13, r10
    r13 = t104;

    // 0x18087c7a3: mov rax, qword ptr [rbp - 0x28]
    rax = v3575;

    // 0x18087c7af: mov r10, r11
    r10 = v3627;

    // 0x18087c7b7: mov rax, qword ptr [rbp - 0x98]
    rax = v3666;

    // 0x18087c7be: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3629;

    // 0x18087c7c6: sete r9b
    r9 = t105;

    // 0x18087c7d4: mov rsi, r8
    rsi = v4334;

    // 0x18087c7d7: xor rsi, rax
    rsi = v4629;

    // 0x18087c7de: mov rcx, rsi
    rcx = v4640;

    // 0x18087c7e5: mov rdi, rsi
    rdi = v4640;

    // 0x18087c7ef: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3281;

    // 0x18087c7f6: mov r11, qword ptr [rbp - 8]
    r11 = v3687;

    // 0x18087c80d: and r9b, r14b
    r9 = t105;

    // 0x18087c82e: mov r9, rcx
    r9 = v4732;

    // 0x18087c83f: xor r8, rax
    r8 = v4752;

    // 0x18087c846: mov rcx, r8
    rcx = v4761;

    // 0x18087c84d: mov rdi, r8
    rdi = v4761;

    // 0x18087c865: mov rax, rdi
    rax = v4801;

    // 0x18087c868: mov r8, qword ptr [rbp - 0x20]
    r8 = v4528;

    // 0x18087c86c: sub rax, r8
    rax = t106;

    // 0x18087c86f: sub rax, r13
    rax = v4823;

    // 0x18087c87c: add rdx, rax
    rdx = t107;

    // 0x18087c889: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3005;

    // 0x18087c890: mov rdi, r14
    rdi = v4851;

    // 0x18087c893: xor rdi, rsi
    rdi = v4849;

    // 0x18087c89a: mov rcx, rdi
    rcx = v4862;

    // 0x18087c8a1: mov rax, rdi
    rax = v4862;

    // 0x18087c8be: add rcx, r8
    rcx = v4821;

    // 0x18087c8cb: sub r10, rcx
    r10 = t108;

    // 0x18087c8df: mov rdi, r14
    rdi = v4851;

    // 0x18087c8e2: xor rdi, rsi
    rdi = v4948;

    // 0x18087c8e9: mov rcx, rdi
    rcx = v4959;

    // 0x18087c8f0: mov r9, rdi
    r9 = v4959;

    // 0x18087c91b: mov r9, r14
    r9 = v4851;

    // 0x18087c91e: xor r9, rsi
    r9 = v5015;

    // 0x18087c925: mov rcx, r9
    rcx = v5026;

    // 0x18087c92c: mov r11, r9
    r11 = v5026;

    // 0x18087c950: mov r9, qword ptr [rbp - 0x30]
    r9 = v2918;

    // 0x18087c977: mov r9, r14
    r9 = v4851;

    // 0x18087c97a: xor r9, rdi
    r9 = v5126;

    // 0x18087c981: mov rcx, r9
    rcx = v5137;

    // 0x18087c988: mov r11, r9
    r11 = v5137;

    // 0x18087c9b8: mov r11, rdi
    r11 = v5200;

    // 0x18087ca70: or rdi, r11
    rdi = v5391;

    // 0x18087ca77: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2992;

    // 0x18087ca7b: mov rsi, r14
    rsi = v4851;

    // 0x18087ca7e: sub rcx, r14
    rcx = v5416;

    // 0x18087ca85: add rcx, r14
    rcx = v4851;

    // 0x18087ca96: xor rsi, rdi
    rsi = v5451;

    // 0x18087ca9d: mov rcx, rsi
    rcx = v5460;

    // 0x18087caa4: mov r9, rsi
    r9 = v5460;

    // 0x18087caab: shr r9, cl
    r9 = v5475;

    // 0x18087cab8: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x18087cad3: sub r9, qword ptr [rbp - 0x20]
    r9 = t109;

    // 0x18087cad7: sub r9, r13
    r9 = v5546;

    // 0x18087cada: sub r9, qword ptr [rbp - 0xf0]
    r9 = v5554;

    // 0x18087cae1: sub r9, r10
    r9 = v5562;

    // 0x18087caee: add rax, r9
    rax = t110;

    // 0x18087caf1: add rbx, qword ptr [rbp - 0x88]
    rbx = t111;

    // 0x18087caf8: add rbx, qword ptr [rbp - 0x100]
    rbx = t112;

    // 0x18087caff: add rbx, qword ptr [rbp - 0x60]
    rbx = v5596;

    // 0x18087cb03: add rbx, r10
    rbx = v5604;

    // 0x18087cb10: add rcx, rbx
    rcx = t113;

    // 0x18087cb1e: add rcx, rax
    rcx = v5622;

    // 0x18087cb21: mov r9, rcx
    r9 = v5645;

    // 0x18087cb35: mov r10d, dword ptr [rbp - 0x40]
    r10 = t114;

    // 0x18087cb39: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2966;

    // 0x18087cb40: xor rcx, r8
    rcx = t115;

    // 0x18087cb43: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2818;

    // 0x18087cb47: sub rcx, rdx
    rcx = t116;

    // 0x18087cb4a: mov rax, qword ptr [rbp - 0x48]
    rax = v4178;

    // 0x18087cb4e: mov r13, qword ptr [rbp - 0x110]
    r13 = v4131;

    // 0x18087cb55: or rax, r13
    rax = t117;

    // 0x18087cb58: imul rcx, rax
    rcx = t118;

    // 0x18087cb5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3178;

    // 0x18087cb60: sub rdi, rdx
    rdi = t119;

    // 0x18087cb63: add rdx, rcx
    rdx = t120;

    // 0x18087cb66: mov r14, qword ptr [rbp - 0x38]
    r14 = v4732;

    // 0x18087cb6a: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4557;

    // 0x18087cb71: or r14, rbx
    r14 = v5733;

    // 0x18087cb78: mov rsi, r10
    rsi = v5677;

    // 0x18087cb7b: sub rsi, rdx
    rsi = t121;

    // 0x18087cb82: add rdx, rsi
    rdx = v5723;

    // 0x18087cb85: sub rdi, rcx
    rdi = t122;

    // 0x18087cb88: sub rdi, rsi
    rdi = v5775;

    // 0x18087cb8b: add rsi, rcx
    rsi = v5709;

    // 0x18087cb93: add rdx, rdi
    rdx = v5767;

    // 0x18087cb96: add rsi, rdi
    rsi = v5791;

    // 0x18087cb99: neg rsi
    rsi = t123;

    // 0x18087cba0: add rsi, rdx
    rsi = v5803;

    // 0x18087cba3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x18087cbbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2940;

    // 0x18087cbbf: add rdx, rcx
    rdx = t124;

    // 0x18087cbc6: mov r11, qword ptr [rbp - 0x80]
    r11 = v2844;

    // 0x18087cbca: sub rcx, r11
    rcx = t125;

    // 0x18087cbcd: add rcx, qword ptr [rbp - 0xe8]
    rcx = t126;

    // 0x18087cbde: add rdi, rcx
    rdi = t127;

    // 0x18087cbf2: imul rdi, rax
    rdi = t128;

    // 0x18087cbf6: add r11, rdi
    r11 = t129;

    // 0x18087cbf9: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2936;

    // 0x18087cc00: mov rsi, rcx
    rsi = v5936;

    // 0x18087cc03: sub rsi, r11
    rsi = t130;

    // 0x18087cc06: add rdx, rsi
    rdx = t131;

    // 0x18087cc1e: mov r14, rbx
    r14 = v5733;

    // 0x18087cc21: add rdi, rdx
    rdi = v5924;

    // 0x18087cc24: xor r9, r8
    r9 = t132;

    // 0x18087cc27: sub r9, r11
    r9 = t133;

    // 0x18087cc2a: sub r9, rdx
    r9 = v5987;

    // 0x18087cc2d: add rdx, r11
    rdx = v5928;

    // 0x18087cc3a: mov r8, rcx
    r8 = v5936;

    // 0x18087cc40: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2857;

    // 0x18087cc47: sub r8, rcx
    r8 = t134;

    // 0x18087cc4a: add r8, qword ptr [rbp - 0xc8]
    r8 = t135;

    // 0x18087cc5b: add r11, r8
    r11 = t136;

    // 0x18087cc5e: imul r11, rax
    r11 = t137;

    // 0x18087cc78: imul rbx, r13
    rbx = v6085;

    // 0x18087cc86: imul r13, rax
    r13 = v6091;

    // 0x18087cc97: imul rax, qword ptr [rbp - 0x48]
    rax = t138;

    // 0x18087cc9c: mov r8, rax
    r8 = v6107;

    // 0x18087cca3: mov r15, qword ptr [rbp - 0x10]
    r15 = v5867;

    // 0x18087cca7: sub r15, rcx
    r15 = t139;

    // 0x18087ccaa: add r15, qword ptr [rbp - 0x30]
    r15 = t140;

    // 0x18087ccae: sub r15, r11
    r15 = t141;

    // 0x18087ccb1: mov rax, r14
    rax = v5970;

    // 0x18087ccb8: sub r13, r8
    r13 = t142;

    // 0x18087ccc5: add r14, r13
    r14 = t143;

    // 0x18087ccd0: lea rax, [r11 + r15]
    rax = v6051;

    // 0x18087ccd4: lea r11, [rax + rcx]
    r11 = t144;

    // 0x18087ccd8: neg rax
    rax = t145;

    // 0x18087ccdb: mov r8, rax
    r8 = v6193;

    // 0x18087ccde: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4732;

    // 0x18087cce6: mov r12, qword ptr [rbp - 8]
    r12 = v6066;

    // 0x18087ccf2: sub r13, r14
    r13 = v6156;

    // 0x18087ccff: add r14, r13
    r14 = t146;

    // 0x18087cd0a: neg rdi
    rdi = t147;

    // 0x18087cd11: sub r9, rcx
    r9 = v5995;

    // 0x18087cd14: sub rdi, rcx
    rdi = v6259;

    // 0x18087cd17: add rdx, rcx
    rdx = v6003;

    // 0x18087cd1a: mov r14, qword ptr [rbp - 0x18]
    r14 = v5093;

    // 0x18087cd22: sub rdi, r9
    rdi = v6279;

    // 0x18087cd25: add rdx, r9
    rdx = v6287;

    // 0x18087cd28: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5207;

    // 0x18087cd33: add rdx, rdi
    rdx = v6309;

    // 0x18087cd36: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x18087cd42: mov rcx, rsi
    rcx = v6015;

    // 0x18087cd45: sub rcx, qword ptr [rbp - 0xb0]
    rcx = t148;

    // 0x18087cd4c: add rcx, qword ptr [rbp - 0x28]
    rcx = t149;

    // 0x18087cd50: sub rcx, qword ptr [rbp - 0x70]
    rcx = t150;

    // 0x18087cd54: sub rcx, r15
    rcx = v6362;

    // 0x18087cd57: add r11, r8
    r11 = v6191;

    // 0x18087cd5a: sub rcx, r8
    rcx = v6370;

    // 0x18087cd5d: sub rax, r8
    rax = v6193;

    // 0x18087cd64: add r11, rcx
    r11 = v6378;

    // 0x18087cd67: sub rax, rcx
    rax = v6394;

    // 0x18087cd6e: mov r8, r9
    r8 = v6317;

    // 0x18087cd71: add rax, r11
    rax = v6406;

    // 0x18087cd7c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2870;

    // 0x18087cd83: sub rcx, qword ptr [rbp - 0x120]
    rcx = t151;

    // 0x18087cd94: add rax, rcx
    rax = t152;

    // 0x18087cd97: imul rax, qword ptr [rbp - 0x68]
    rax = v6459;

    // 0x18087cd9c: add rax, qword ptr [rbp - 0x98]
    rax = t153;

    // 0x18087cdbc: xor rax, qword ptr [rbp - 0xa0]
    rax = t154;

    // 0x18087cdc3: mov rcx, rax
    rcx = v6500;

    // 0x18087cdc6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2938;

    // 0x18087cdcd: sub rcx, rdx
    rcx = t155;

    // 0x18087cdd0: mov r9, qword ptr [rbp - 0x40]
    r9 = v5735;

    // 0x18087cdd8: sub r10, rdx
    r10 = t156;

    // 0x18087cddb: sub r10, rcx
    r10 = v6525;

    // 0x18087cde2: add r10, rcx
    r10 = v6521;

    // 0x18087cde5: add rdx, r10
    rdx = v6509;

    // 0x18087cdef: add r10, rdx
    r10 = v6553;

    // 0x18087cdfa: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2953;

    // 0x18087ce08: sub rax, rcx
    rax = t157;

    // 0x18087ce0f: sub rsi, rax
    rsi = v6602;

    // 0x18087ce16: add rsi, rax
    rsi = v6618;

    // 0x18087ce19: add rcx, rsi
    rcx = v6592;

    // 0x18087ce23: add rsi, rcx
    rsi = v6642;

    // 0x18087ce2e: mov rax, qword ptr [rbp - 0x140]
    rax = v2979;

    // 0x18087ce35: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5867;

    // 0x18087ce39: sub rsi, rax
    rsi = t158;

    // 0x18087ce3c: add rsi, qword ptr [rbp - 0x30]
    rsi = t159;

    // 0x18087ce44: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3281;

    // 0x18087ce4b: sub rcx, rax
    rcx = t160;

    // 0x18087ce4e: sub rcx, rsi
    rcx = v6707;

    // 0x18087ce55: add rcx, rsi
    rcx = v6701;

    // 0x18087ce58: add rax, rcx
    rax = v6681;

    // 0x18087ce62: add rcx, rax
    rcx = v6735;

    // 0x18087ce6d: mov rax, qword ptr [rbp - 0x50]
    rax = v5432;

    // 0x18087ce79: mov rcx, qword ptr [rbp - 8]
    rcx = v6211;

    // 0x18087ce7d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5527;

    // 0x18087ce81: sub rsi, rcx
    rsi = v6789;

    // 0x18087ce91: add rcx, qword ptr [rbp - 0xc0]
    rcx = v5360;

    // 0x18087ce98: mov rsi, rcx
    rsi = v6809;

    // 0x18087ceac: mov rsi, r8
    rsi = v6426;

    // 0x18087ceaf: add rcx, rax
    rcx = v6821;

    // 0x18087cec4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2831;

    // 0x18087cece: add rax, qword ptr [rbp - 0x88]
    rax = t161;

    // 0x18087cedd: mov r8, qword ptr [rbp - 0x78]
    r8 = v6244;

    // 0x18087cee1: sub r13, r8
    r13 = v6226;

    // 0x18087ceee: add rax, r13
    rax = t162;

    // 0x18087cef5: sub r13, rax
    r13 = v6887;

    // 0x18087cf02: add rcx, r13
    rcx = t163;

    // 0x18087cf0c: add rbx, qword ptr [rbp - 0x48]
    rbx = t164;

    // 0x18087cf10: add rbx, qword ptr [rbp - 0x80]
    rbx = v6939;

    // 0x18087cf14: add rbx, r8
    rbx = v6947;

    // 0x18087cf17: add rbx, rax
    rbx = v6955;

    // 0x18087cf1a: add rbx, rcx
    rbx = v6963;

    // 0x18087cf27: add rax, rbx
    rax = t165;

    // 0x18087cf2a: add rax, qword ptr [rbp - 0x20]
    rax = t166;

    // 0x18087cf35: pop rbp
    rbp = v2057;

    // 0x1803dd119: mov rsp, r12
    rsp = v6331;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5831;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6323;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6428;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6471;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6573;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6662;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6755;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6774;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800fc088: mov r13, r8
    r13 = v7029;

    // 0x1800fc090: mov rdi, rcx
    rdi = v7037;

    // 0x1800fc09d: mov rdx, r8
    rdx = v7029;

    // 0x1800fc0a0: imul rdx, rax
    rdx = t167;

    // 0x1800fc0a4: mov rsi, rdx
    rsi = v7224;

    // 0x1800fc0a7: shr rsi, 0x20
    rsi = t168;

    // 0x1800fc0ab: mov rcx, rdx
    rcx = v7224;

    // 0x1800fc0ae: shr rcx, 0x3c
    rcx = t169;

    // 0x1800fc0b2: shr rsi, cl
    rsi = t170;

    // 0x1800fc0b5: xor rsi, rdx
    rsi = t171;

    // 0x1800fc0b8: imul rsi, rax
    rsi = t172;

    // 0x1800fc0bc: xor rsi, r8
    rsi = t173;

    // 0x1800fc0c9: imul rax, rsi
    rax = t174;

    // 0x1800fc0d7: xor rcx, r8
    rcx = t175;

    // 0x1800fc0da: xor rcx, rax
    rcx = t176;

    // 0x1800fc0e7: imul rax, rsi
    rax = t177;

    // 0x1800fc0f2: sub r8, rax
    r8 = t178;

    // 0x1800fc0f5: mov rdx, rdi
    rdx = v7218;

    // 0x1800fc0f8: call r8
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee7f = t186;
    *(uint8_t*)0x7fff001fee7e = t187;
    *(uint8_t*)0x7fff001fee7d = t188;
    *(uint8_t*)0x7fff001fee7c = t189;
    *(uint8_t*)0x7fff001fee7b = t190;
    *(uint8_t*)0x7fff001fee7a = t191;
    *(uint8_t*)0x7fff001fee79 = t192;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001feebf = t200;
    *(uint8_t*)0x7fff001feebe = t201;
    *(uint8_t*)0x7fff001feebd = t202;
    *(uint8_t*)0x7fff001feebc = t203;
    *(uint8_t*)0x7fff001feebb = t204;
    *(uint8_t*)0x7fff001feeba = t205;
    *(uint8_t*)0x7fff001feeb9 = t206;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t207;
    *(uint8_t*)0x7fff001feec6 = t208;
    *(uint8_t*)0x7fff001feec5 = t209;
    *(uint8_t*)0x7fff001feec4 = t210;
    *(uint8_t*)0x7fff001feec3 = t211;
    *(uint8_t*)0x7fff001feec2 = t212;
    *(uint8_t*)0x7fff001feec1 = t213;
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
    *(uint8_t*)0x7fff001feee7 = t214;
    *(uint8_t*)0x7fff001feee6 = t215;
    *(uint8_t*)0x7fff001feee5 = t216;
    *(uint8_t*)0x7fff001feee4 = t217;
    *(uint8_t*)0x7fff001feee3 = t218;
    *(uint8_t*)0x7fff001feee2 = t219;
    *(uint8_t*)0x7fff001feee1 = t220;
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
    *(uint8_t*)0x7fff001feeff = t221;
    *(uint8_t*)0x7fff001feefe = t222;
    *(uint8_t*)0x7fff001feefd = t223;
    *(uint8_t*)0x7fff001feefc = t224;
    *(uint8_t*)0x7fff001feefb = t225;
    *(uint8_t*)0x7fff001feefa = t226;
    *(uint8_t*)0x7fff001feef9 = t227;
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
    *(uint8_t*)0x7fff001fef0f = t228;
    *(uint8_t*)0x7fff001fef0e = t229;
    *(uint8_t*)0x7fff001fef0d = t230;
    *(uint8_t*)0x7fff001fef0c = t231;
    *(uint8_t*)0x7fff001fef0b = t232;
    *(uint8_t*)0x7fff001fef0a = t233;
    *(uint8_t*)0x7fff001fef09 = t234;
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
    *(uint8_t*)0x7fff001fef37 = t235;
    *(uint8_t*)0x7fff001fef36 = t236;
    *(uint8_t*)0x7fff001fef35 = t237;
    *(uint8_t*)0x7fff001fef34 = t238;
    *(uint8_t*)0x7fff001fef33 = t239;
    *(uint8_t*)0x7fff001fef32 = t240;
    *(uint8_t*)0x7fff001fef31 = t241;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef7f = t249;
    *(uint8_t*)0x7fff001fef7e = t250;
    *(uint8_t*)0x7fff001fef7d = t251;
    *(uint8_t*)0x7fff001fef7c = t252;
    *(uint8_t*)0x7fff001fef7b = t253;
    *(uint8_t*)0x7fff001fef7a = t254;
    *(uint8_t*)0x7fff001fef79 = t255;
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
    *(uint8_t*)0x7fff001fefbf = t256;
    *(uint8_t*)0x7fff001fefbe = t257;
    *(uint8_t*)0x7fff001fefbd = t258;
    *(uint8_t*)0x7fff001fefbc = t259;
    *(uint8_t*)0x7fff001fefbb = t260;
    *(uint8_t*)0x7fff001fefba = t261;
    *(uint8_t*)0x7fff001fefb9 = t262;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e1b5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d6ed8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d6eda0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18087c17f: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18087c18e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18087c197: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t263;
    *(uint8_t*)0x7fff001fedf6 = t264;
    *(uint8_t*)0x7fff001fedf5 = t265;
    *(uint8_t*)0x7fff001fedf4 = t266;
    *(uint8_t*)0x7fff001fedf3 = t267;
    *(uint8_t*)0x7fff001fedf2 = t268;
    *(uint8_t*)0x7fff001fedf1 = t269;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x18087c1a0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t270;
    *(uint8_t*)0x7fff001fedbe = t271;
    *(uint8_t*)0x7fff001fedbd = t272;
    *(uint8_t*)0x7fff001fedbc = t273;
    *(uint8_t*)0x7fff001fedbb = t274;
    *(uint8_t*)0x7fff001fedba = t275;
    *(uint8_t*)0x7fff001fedb9 = t276;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x18087c1a9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v2831;

    // 0x18087c1b5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t277;
    *(uint8_t*)0x7fff001fedb6 = t278;
    *(uint8_t*)0x7fff001fedb5 = t279;
    *(uint8_t*)0x7fff001fedb4 = t280;
    *(uint8_t*)0x7fff001fedb3 = t281;
    *(uint8_t*)0x7fff001fedb2 = t282;
    *(uint8_t*)0x7fff001fedb1 = t283;
    *(uint64_t*)0x7fff001fedb0 = v2844;

    // 0x18087c1c1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t284;
    *(uint8_t*)0x7fff001fed86 = t285;
    *(uint8_t*)0x7fff001fed85 = t286;
    *(uint8_t*)0x7fff001fed84 = t287;
    *(uint8_t*)0x7fff001fed83 = t288;
    *(uint8_t*)0x7fff001fed82 = t289;
    *(uint8_t*)0x7fff001fed81 = t290;
    *(uint64_t*)0x7fff001fed80 = v2857;

    // 0x18087c1d0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t291;
    *(uint8_t*)0x7fff001fecfe = t292;
    *(uint8_t*)0x7fff001fecfd = t293;
    *(uint8_t*)0x7fff001fecfc = t294;
    *(uint8_t*)0x7fff001fecfb = t295;
    *(uint8_t*)0x7fff001fecfa = t296;
    *(uint8_t*)0x7fff001fecf9 = t297;
    *(uint64_t*)0x7fff001fecf8 = v2870;

    // 0x18087c1f2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x82ce382a175d3187;

    // 0x18087c206: cmp r15, rax
    *(bytes<0>*)<sym> = 0x82ce382a175d3188;

    // 0x18087c23b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t298;
    *(uint8_t*)0x7fff001fedc6 = t299;
    *(uint8_t*)0x7fff001fedc5 = t300;
    *(uint8_t*)0x7fff001fedc4 = t301;
    *(uint8_t*)0x7fff001fedc3 = t302;
    *(uint8_t*)0x7fff001fedc2 = t303;
    *(uint8_t*)0x7fff001fedc1 = t304;
    *(uint64_t*)0x7fff001fedc0 = v2940;

    // 0x18087c247: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2953;

    // 0x18087c256: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t305;
    *(uint8_t*)0x7fff001fed96 = t306;
    *(uint8_t*)0x7fff001fed95 = t307;
    *(uint8_t*)0x7fff001fed94 = t308;
    *(uint8_t*)0x7fff001fed93 = t309;
    *(uint8_t*)0x7fff001fed92 = t310;
    *(uint8_t*)0x7fff001fed91 = t311;
    *(uint64_t*)0x7fff001fed90 = v2966;

    // 0x18087c265: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t312;
    *(uint8_t*)0x7fff001fecf6 = t313;
    *(uint8_t*)0x7fff001fecf5 = t314;
    *(uint8_t*)0x7fff001fecf4 = t315;
    *(uint8_t*)0x7fff001fecf3 = t316;
    *(uint8_t*)0x7fff001fecf2 = t317;
    *(uint8_t*)0x7fff001fecf1 = t318;
    *(uint64_t*)0x7fff001fecf0 = v2979;

    // 0x18087c274: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2992;

    // 0x18087c28a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3005;

    // 0x18087c297: cmp eax, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087c2b0: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087c2f2: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2936;

    // 0x18087c2ff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3178;

    // 0x18087c340: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3251;

    // 0x18087c35e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0xaf;
    *(uint8_t*)0x7fff001fed8d = 0xee;
    *(uint8_t*)0x7fff001fed8c = 0xea;
    *(uint8_t*)0x7fff001fed8b = 0xea;
    *(uint8_t*)0x7fff001fed8a = 0x7c;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v3281;

    // 0x18087c416: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t319;
    *(uint8_t*)0x7fff001fed1e = t320;
    *(uint8_t*)0x7fff001fed1d = t321;
    *(uint8_t*)0x7fff001fed1c = t322;
    *(uint8_t*)0x7fff001fed1b = t323;
    *(uint8_t*)0x7fff001fed1a = t324;
    *(uint8_t*)0x7fff001fed19 = t325;
    *(uint64_t*)0x7fff001fed18 = v2938;

    // 0x18087c44c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2918;

    // 0x18087c454: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3575;

    // 0x18087c47d: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3629;

    // 0x18087c48e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x2f;
    *(uint8_t*)0x7fff001fed16 = 0x1f;
    *(uint8_t*)0x7fff001fed15 = 0xcd;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0x2d;
    *(uint8_t*)0x7fff001fed12 = 0xef;
    *(uint8_t*)0x7fff001fed11 = 0x10;
    *(uint64_t*)0x7fff001fed10 = v3646;

    // 0x18087c4a2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x72;
    *(uint8_t*)0x7fff001fed9e = 0x6f;
    *(uint8_t*)0x7fff001fed9d = 0xf0;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0x1a;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x9b;
    *(uint64_t*)0x7fff001fed98 = v3666;

    // 0x18087c4b1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3687;

    // 0x18087c4c4: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0xad8c16b4;

    // 0x18087c4db: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x18087c514: cmp r13, rax
    *(bytes<0>*)<sym> = t326;

    // 0x18087c51b: and r9d, r14d
    *(bytes<0>*)<sym> = t327;

    // 0x18087c52f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf3ae6db6e237b4a;

    // 0x18087c626: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4131;

    // 0x18087c650: and eax, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x18087c656: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t329;
    *(uint8_t*)0x7fff001fedee = t330;
    *(uint8_t*)0x7fff001feded = t331;
    *(uint8_t*)0x7fff001fedec = t332;
    *(uint8_t*)0x7fff001fedeb = t333;
    *(uint8_t*)0x7fff001fedea = t334;
    *(uint8_t*)0x7fff001fede9 = t335;
    *(uint64_t*)0x7fff001fede8 = v4178;

    // 0x18087c690: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v4258;

    // 0x18087c6b1: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t343;
    *(uint8_t*)0x7fff001fed36 = t344;
    *(uint8_t*)0x7fff001fed35 = t345;
    *(uint8_t*)0x7fff001fed34 = t346;
    *(uint8_t*)0x7fff001fed33 = t347;
    *(uint8_t*)0x7fff001fed32 = t348;
    *(uint8_t*)0x7fff001fed31 = t349;
    *(uint64_t*)0x7fff001fed30 = v4305;

    // 0x18087c6c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xafc82b3a4231c5f8;

    // 0x18087c77a: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t350;
    *(uint8_t*)0x7fff001fee16 = t351;
    *(uint8_t*)0x7fff001fee15 = t352;
    *(uint8_t*)0x7fff001fee14 = t353;
    *(uint8_t*)0x7fff001fee13 = t354;
    *(uint8_t*)0x7fff001fee12 = t355;
    *(uint8_t*)0x7fff001fee11 = t356;
    *(uint64_t*)0x7fff001fee10 = v4528;

    // 0x18087c78e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4557;

    // 0x18087c7b2: movups xmmword ptr [r11 + r12], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x18087c7c2: mov qword ptr [rsi + r12], rax
    *(uint64_t*)0x7fff001fecd0 = v4612;

    // 0x18087c7fa: mov qword ptr [r11 + r12], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x8f;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0xea;
    *(uint8_t*)0x7fff001fecd3 = 0xea;
    *(uint8_t*)0x7fff001fecd2 = 0x7c;
    *(uint64_t*)0x7fff001fecd0 = v4669;

    // 0x18087c801: mov word ptr [r10 + r12], cx
    *(uint8_t*)0x7fff001fecd1 = 0x16;
    *(uint16_t*)0x7fff001fecd0 = 0x16b4;

    // 0x18087c81d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5e650d88d930c4d0;

    // 0x18087c831: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4732;

    // 0x18087c861: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4801;

    // 0x18087c8af: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4891;

    // 0x18087c8ba: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4906;

    // 0x18087c95b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5093;

    // 0x18087c9a6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d657ef640367d0f;

    // 0x18087c9d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x75;
    *(uint8_t*)0x7fff001fed4e = 0xa6;
    *(uint8_t*)0x7fff001fed4d = 0x33;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x14;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v5220;

    // 0x18087c9e9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0x10;
    *(uint8_t*)0x7fff001fed55 = 0xf0;
    *(uint8_t*)0x7fff001fed54 = 0xdc;
    *(uint8_t*)0x7fff001fed53 = 0x98;
    *(uint8_t*)0x7fff001fed52 = 0xcb;
    *(uint8_t*)0x7fff001fed51 = 0x98;
    *(uint64_t*)0x7fff001fed50 = v5240;

    // 0x18087c9fd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd;
    *(uint8_t*)0x7fff001fed5e = 0x6a;
    *(uint8_t*)0x7fff001fed5d = 0xb5;
    *(uint8_t*)0x7fff001fed5c = 0xa5;
    *(uint8_t*)0x7fff001fed5b = 0xd2;
    *(uint8_t*)0x7fff001fed5a = 0x73;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v5260;

    // 0x18087ca11: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xbe;
    *(uint8_t*)0x7fff001fed6e = 0xe3;
    *(uint8_t*)0x7fff001fed6d = 0x68;
    *(uint8_t*)0x7fff001fed6c = 0x9f;
    *(uint8_t*)0x7fff001fed6b = 0x94;
    *(uint8_t*)0x7fff001fed6a = 0x8d;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v5280;

    // 0x18087ca25: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x46;
    *(uint8_t*)0x7fff001fee06 = 0x3e;
    *(uint8_t*)0x7fff001fee05 = 0x1d;
    *(uint8_t*)0x7fff001fee04 = 0xaf;
    *(uint8_t*)0x7fff001fee03 = 0x6f;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0x5c;
    *(uint64_t*)0x7fff001fee00 = v5300;

    // 0x18087ca36: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x53;
    *(uint8_t*)0x7fff001fee0e = 0x22;
    *(uint8_t*)0x7fff001fee0d = 0x68;
    *(uint8_t*)0x7fff001fee0c = 0xab;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0x6a;
    *(uint8_t*)0x7fff001fee09 = 0xc0;
    *(uint64_t*)0x7fff001fee08 = v5320;

    // 0x18087ca47: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1a;
    *(uint8_t*)0x7fff001fed66 = 0x42;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0xc;
    *(uint8_t*)0x7fff001fed63 = 0xc8;
    *(uint8_t*)0x7fff001fed62 = 0x96;
    *(uint8_t*)0x7fff001fed61 = 0x74;
    *(uint64_t*)0x7fff001fed60 = v5340;

    // 0x18087ca5b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf2;
    *(uint8_t*)0x7fff001fed76 = 0x7;
    *(uint8_t*)0x7fff001fed75 = 0x2b;
    *(uint8_t*)0x7fff001fed74 = 0xd0;
    *(uint8_t*)0x7fff001fed73 = 0xe1;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0x36;
    *(uint64_t*)0x7fff001fed70 = v5360;

    // 0x18087ca73: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5398;

    // 0x18087ca88: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5432;

    // 0x18087cacf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0xe7;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0x53;
    *(uint8_t*)0x7fff001feddb = 0x72;
    *(uint8_t*)0x7fff001fedda = 0xed;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v5527;

    // 0x18087cb13: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5207;

    // 0x18087cb24: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t357;
    *(uint8_t*)0x7fff001fee16 = t358;
    *(uint8_t*)0x7fff001fee15 = t359;
    *(uint8_t*)0x7fff001fee14 = t360;
    *(uint8_t*)0x7fff001fee13 = t361;
    *(uint8_t*)0x7fff001fee12 = t362;
    *(uint8_t*)0x7fff001fee11 = t363;
    *(uint64_t*)0x7fff001fee10 = v5645;

    // 0x18087cb35: mov r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t364;

    // 0x18087cb74: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5735;

    // 0x18087cbaa: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v5653;

    // 0x18087cbad: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t372;
    *(uint8_t*)0x7fff001fee7e = t373;
    *(uint8_t*)0x7fff001fee7d = t374;
    *(uint8_t*)0x7fff001fee7c = t375;
    *(uint8_t*)0x7fff001fee7b = t376;
    *(uint8_t*)0x7fff001fee7a = t377;
    *(uint8_t*)0x7fff001fee79 = t378;
    *(uint64_t*)0x7fff001fee78 = v5831;

    // 0x18087cbc2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v5867;

    // 0x18087cc62: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v6051;

    // 0x18087cc6a: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v6066;

    // 0x18087cc9f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v6107;

    // 0x18087cccc: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6174;

    // 0x18087ccee: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6211;

    // 0x18087cd06: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6244;

    // 0x18087cd3d: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t400;
    *(uint8_t*)0x7fff001feebe = t401;
    *(uint8_t*)0x7fff001feebd = t402;
    *(uint8_t*)0x7fff001feebc = t403;
    *(uint8_t*)0x7fff001feebb = t404;
    *(uint8_t*)0x7fff001feeba = t405;
    *(uint8_t*)0x7fff001feeb9 = t406;
    *(uint64_t*)0x7fff001feeb8 = v6323;

    // 0x18087cd74: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t407;
    *(uint8_t*)0x7fff001feec6 = t408;
    *(uint8_t*)0x7fff001feec5 = t409;
    *(uint8_t*)0x7fff001feec4 = t410;
    *(uint8_t*)0x7fff001feec3 = t411;
    *(uint8_t*)0x7fff001feec2 = t412;
    *(uint8_t*)0x7fff001feec1 = t413;
    *(uint64_t*)0x7fff001feec0 = v6428;

    // 0x18087cda3: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t414;
    *(uint8_t*)0x7fff001feee6 = t415;
    *(uint8_t*)0x7fff001feee5 = t416;
    *(uint8_t*)0x7fff001feee4 = t417;
    *(uint8_t*)0x7fff001feee3 = t418;
    *(uint8_t*)0x7fff001feee2 = t419;
    *(uint8_t*)0x7fff001feee1 = t420;
    *(uint64_t*)0x7fff001feee0 = v6471;

    // 0x18087cdf2: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t421;
    *(uint8_t*)0x7fff001fef0e = t422;
    *(uint8_t*)0x7fff001fef0d = t423;
    *(uint8_t*)0x7fff001fef0c = t424;
    *(uint8_t*)0x7fff001fef0b = t425;
    *(uint8_t*)0x7fff001fef0a = t426;
    *(uint8_t*)0x7fff001fef09 = t427;
    *(uint64_t*)0x7fff001fef08 = v6573;

    // 0x18087ce26: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6662;

    // 0x18087ce65: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
    *(uint64_t*)0x7fff001fef78 = v6755;

    // 0x18087ce71: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6774;

    // 0x18087ceb2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6835;

    // 0x18087ced5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t435;
    *(uint8_t*)0x7fff001fefe6 = t436;
    *(uint8_t*)0x7fff001fefe5 = t437;
    *(uint8_t*)0x7fff001fefe4 = t438;
    *(uint8_t*)0x7fff001fefe3 = t439;
    *(uint8_t*)0x7fff001fefe2 = t440;
    *(uint8_t*)0x7fff001fefe1 = t441;
    *(uint64_t*)0x7fff001fefe0 = v6866;

    // 0x1803dd11c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1803dd121;

    // 0x1803dd129: call 0x1800fc078
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x1803dd12e;

    // 0x1800fc078: push r15
    *(uint8_t*)0x7fff001feff7 = t442;
    *(uint8_t*)0x7fff001feff6 = t443;
    *(uint8_t*)0x7fff001feff5 = t444;
    *(uint8_t*)0x7fff001feff4 = t445;
    *(uint8_t*)0x7fff001feff3 = t446;
    *(uint8_t*)0x7fff001feff2 = t447;
    *(uint8_t*)0x7fff001feff1 = t448;
    *(uint64_t*)0x7fff001feff0 = v7045;

    // 0x1800fc07a: push r14
    *(uint8_t*)0x7fff001fefef = t449;
    *(uint8_t*)0x7fff001fefee = t450;
    *(uint8_t*)0x7fff001fefed = t451;
    *(uint8_t*)0x7fff001fefec = t452;
    *(uint8_t*)0x7fff001fefeb = t453;
    *(uint8_t*)0x7fff001fefea = t454;
    *(uint8_t*)0x7fff001fefe9 = t455;
    *(uint64_t*)0x7fff001fefe8 = v7049;

    // 0x1800fc07c: push r13
    *(uint8_t*)0x7fff001fefe7 = t456;
    *(uint8_t*)0x7fff001fefe6 = t457;
    *(uint8_t*)0x7fff001fefe5 = t458;
    *(uint8_t*)0x7fff001fefe4 = t459;
    *(uint8_t*)0x7fff001fefe3 = t460;
    *(uint8_t*)0x7fff001fefe2 = t461;
    *(uint8_t*)0x7fff001fefe1 = t462;
    *(uint64_t*)0x7fff001fefe0 = v7069;

    // 0x1800fc07e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7059;

    // 0x1800fc080: push rsi
    *(uint8_t*)0x7fff001fefd7 = t463;
    *(uint8_t*)0x7fff001fefd6 = t464;
    *(uint8_t*)0x7fff001fefd5 = t465;
    *(uint8_t*)0x7fff001fefd4 = t466;
    *(uint8_t*)0x7fff001fefd3 = t467;
    *(uint8_t*)0x7fff001fefd2 = t468;
    *(uint8_t*)0x7fff001fefd1 = t469;
    *(uint64_t*)0x7fff001fefd0 = v7065;

    // 0x1800fc081: push rdi
    *(uint8_t*)0x7fff001fefcf = t470;
    *(uint8_t*)0x7fff001fefce = t471;
    *(uint8_t*)0x7fff001fefcd = t472;
    *(uint8_t*)0x7fff001fefcc = t473;
    *(uint8_t*)0x7fff001fefcb = t474;
    *(uint8_t*)0x7fff001fefca = t475;
    *(uint8_t*)0x7fff001fefc9 = t476;
    *(uint64_t*)0x7fff001fefc8 = v7023;

    // 0x1800fc082: push rbp
    *(uint8_t*)0x7fff001fefc7 = t477;
    *(uint8_t*)0x7fff001fefc6 = t478;
    *(uint8_t*)0x7fff001fefc5 = t479;
    *(uint8_t*)0x7fff001fefc4 = t480;
    *(uint8_t*)0x7fff001fefc3 = t481;
    *(uint8_t*)0x7fff001fefc2 = t482;
    *(uint8_t*)0x7fff001fefc1 = t483;
    *(uint64_t*)0x7fff001fefc0 = v7079;

    // 0x1800fc083: push rbx
    *(uint8_t*)0x7fff001fefbf = t484;
    *(uint8_t*)0x7fff001fefbe = t485;
    *(uint8_t*)0x7fff001fefbd = t486;
    *(uint8_t*)0x7fff001fefbc = t487;
    *(uint8_t*)0x7fff001fefbb = t488;
    *(uint8_t*)0x7fff001fefba = t489;
    *(uint8_t*)0x7fff001fefb9 = t490;
    *(uint64_t*)0x7fff001fefb8 = v7057;

    // 0x1800fc08b: mov qword ptr [rsp + 0x50], rdx
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v7039;

    // 0x1800fc0f8: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0xf;
    *(uint8_t*)0x7fff001fef59 = 0xc0;
    *(uint64_t*)0x7fff001fef58 = 0x1800fc0fb;

    // 0xcf359eec7bee2c4b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t498;
    *(uint8_t*)0x67c4e80c98fdbd44 = t498;

    // 0xcf359eec7bee2c4d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t499;
    *(uint8_t*)0x67c4e80c98fdbd44 = t499;

    // 0xcf359eec7bee2c4f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t500;
    *(uint8_t*)0x67c4e80c98fdbd44 = t500;

    // 0xcf359eec7bee2c51: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t501;
    *(uint8_t*)0x67c4e80c98fdbd44 = t501;

    // 0xcf359eec7bee2c53: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t502;
    *(uint8_t*)0x67c4e80c98fdbd44 = t502;

    // 0xcf359eec7bee2c55: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t503;
    *(uint8_t*)0x67c4e80c98fdbd44 = t503;

    // 0xcf359eec7bee2c57: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t504;
    *(uint8_t*)0x67c4e80c98fdbd44 = t504;

    // 0xcf359eec7bee2c59: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t505;
    *(uint8_t*)0x67c4e80c98fdbd44 = t505;

    // 0xcf359eec7bee2c5b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t506;
    *(uint8_t*)0x67c4e80c98fdbd44 = t506;

    // 0xcf359eec7bee2c5d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t507;
    *(uint8_t*)0x67c4e80c98fdbd44 = t507;

    // 0xcf359eec7bee2c5f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t508;
    *(uint8_t*)0x67c4e80c98fdbd44 = t508;

    // 0xcf359eec7bee2c61: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t509;
    *(uint8_t*)0x67c4e80c98fdbd44 = t509;

    // 0xcf359eec7bee2c63: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t510;
    *(uint8_t*)0x67c4e80c98fdbd44 = t510;

    // 0xcf359eec7bee2c65: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t511;
    *(uint8_t*)0x67c4e80c98fdbd44 = t511;

    // 0xcf359eec7bee2c67: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t512;
    *(uint8_t*)0x67c4e80c98fdbd44 = t512;

    // 0xcf359eec7bee2c69: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t513;
    *(uint8_t*)0x67c4e80c98fdbd44 = t513;

    // 0xcf359eec7bee2c6b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t514;
    *(uint8_t*)0x67c4e80c98fdbd44 = t514;

    // 0xcf359eec7bee2c6d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t515;
    *(uint8_t*)0x67c4e80c98fdbd44 = t515;

    // 0xcf359eec7bee2c6f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t516;
    *(uint8_t*)0x67c4e80c98fdbd44 = t516;

    // 0xcf359eec7bee2c71: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t517;
    *(uint8_t*)0x67c4e80c98fdbd44 = t517;

    // 0xcf359eec7bee2c73: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t518;
    *(uint8_t*)0x67c4e80c98fdbd44 = t518;

    // 0xcf359eec7bee2c75: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t519;
    *(uint8_t*)0x67c4e80c98fdbd44 = t519;

    // 0xcf359eec7bee2c77: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t520;
    *(uint8_t*)0x67c4e80c98fdbd44 = t520;

    // 0xcf359eec7bee2c79: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t521;
    *(uint8_t*)0x67c4e80c98fdbd44 = t521;

    // 0xcf359eec7bee2c7b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t522;
    *(uint8_t*)0x67c4e80c98fdbd44 = t522;

    // 0xcf359eec7bee2c7d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t523;
    *(uint8_t*)0x67c4e80c98fdbd44 = t523;

    // 0xcf359eec7bee2c7f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t524;
    *(uint8_t*)0x67c4e80c98fdbd44 = t524;

    // 0xcf359eec7bee2c81: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t525;
    *(uint8_t*)0x67c4e80c98fdbd44 = t525;

    // 0xcf359eec7bee2c83: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t526;
    *(uint8_t*)0x67c4e80c98fdbd44 = t526;

    // 0xcf359eec7bee2c85: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t527;
    *(uint8_t*)0x67c4e80c98fdbd44 = t527;

    // 0xcf359eec7bee2c87: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t528;
    *(uint8_t*)0x67c4e80c98fdbd44 = t528;

    // 0xcf359eec7bee2c89: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t529;
    *(uint8_t*)0x67c4e80c98fdbd44 = t529;

    // 0xcf359eec7bee2c8b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t530;
    *(uint8_t*)0x67c4e80c98fdbd44 = t530;

    // 0xcf359eec7bee2c8d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t531;
    *(uint8_t*)0x67c4e80c98fdbd44 = t531;

    // 0xcf359eec7bee2c8f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t532;
    *(uint8_t*)0x67c4e80c98fdbd44 = t532;

    // 0xcf359eec7bee2c91: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t533;
    *(uint8_t*)0x67c4e80c98fdbd44 = t533;

    // 0xcf359eec7bee2c93: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t534;
    *(uint8_t*)0x67c4e80c98fdbd44 = t534;

    // 0xcf359eec7bee2c95: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t535;
    *(uint8_t*)0x67c4e80c98fdbd44 = t535;

    // 0xcf359eec7bee2c97: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t536;
    *(uint8_t*)0x67c4e80c98fdbd44 = t536;

    // 0xcf359eec7bee2c99: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t537;
    *(uint8_t*)0x67c4e80c98fdbd44 = t537;

    // 0xcf359eec7bee2c9b: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t538;
    *(uint8_t*)0x67c4e80c98fdbd44 = t538;

    // 0xcf359eec7bee2c9d: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t539;
    *(uint8_t*)0x67c4e80c98fdbd44 = t539;

    // 0xcf359eec7bee2c9f: add byte ptr [rax], al
    *(uint8_t*)0x67c4e80c98fdbd44 = t540;
    *(uint8_t*)0x67c4e80c98fdbd44 = t540;
```
