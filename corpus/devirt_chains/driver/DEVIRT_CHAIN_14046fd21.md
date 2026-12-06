# Devirtualized pseudocode — chain driver_14046fd21

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046fd21` |
| seed | `0x2d4a7347f027faec` |
| insns_emulated | `3875` |
| expected_insns | `844` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa58138fe62a0b344` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1016 |
| raw mem_writes | 7566 |
| stmts after lifting | 3448 |
| constant-only writes before fold | 1933 |
| constant-only writes after fold  | 1933 |
| byte-stores coalesced | 255 |
| stmts killed by DCE | 1407 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9ea5db0b580d91c2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xa58138fe62a0b346
```

## CSE common sub-expressions

```
    t1 = (v2878 + v2051)
    t2 = (v3143 - v3076)
    t3 = (v3153 - v2963)
    t4 = (v3163 + v3155)
    t5 = (v3229 - v3184)
    t6 = (v3245 + v3237)
    t7 = (v2963 + v3076)
    t8 = (v3255 + v3184)
    t9 = (v3263 + v3271)
   t10 = (v3296 - v3289)
   t11 = (v3306 + v3298)
   t12 = (v3289 + v3076)
   t13 = (v3320 + v3316)
   t14 = (v3145 - v3425)
   t15 = (v3440 + v3432)
   t16 = (v3425 + v3328)
   t17 = (v3454 + v3450)
   t18 = (v3669 ^ v3665)
   t19 = (v3671 * v3665)
   t20 = (v3682 >> 0x3c)
   t21 = (v3708 >> 0x2c)
   t22 = zext<?>(v3719)
   t23 = (v3712 >> (zext<64>(extract<7:0>(v3684)) & 0x3f))
   t24 = (v3722 ^ v3678)
   t25 = (v3729 * v3665)
   t26 = (v3742 ^ v3740)
   t27 = (v3744 * v3740)
   t28 = (v3755 >> 0x3c)
   t29 = (v3764 >> 0x2c)
   t30 = zext<?>(v3775)
   t31 = (v3768 >> (zext<64>(extract<7:0>(v3757)) & 0x3f))
   t32 = (v3778 ^ v3751)
   t33 = (v3785 * v3740)
   t34 = (v3792 ^ v3736)
   t35 = (v3803 + v3796)
   t36 = (v3815 ^ v3813)
   t37 = (v3817 * v3813)
   t38 = (v3828 >> 0x3c)
   t39 = (v3837 >> 0x2c)
   t40 = zext<?>(v3848)
   t41 = (v3841 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t42 = (v3851 ^ v3824)
   t43 = (v3858 * v3813)
   t44 = (v3865 ^ v3736)
   t45 = (v3876 ^ v3869)
   t46 = (v3887 ^ v3885)
   t47 = (v3889 * v3885)
   t48 = (v3900 >> 0x3c)
   t49 = (v3909 >> 0x2c)
   t50 = zext<?>(v3920)
   t51 = (v3913 >> (zext<64>(extract<7:0>(v3902)) & 0x3f))
   t52 = (v3923 ^ v3896)
   t53 = (v3930 * v3885)
   t54 = (v3937 ^ v3736)
   t55 = (v3948 ^ v3941)
   t56 = (v3950 | v3878)
   t57 = concat(0x0, ((v3986 == 1) ? 0x1 : 0x0))
   t58 = (v3992 ^ v3990)
   t59 = (v3994 * v3990)
   t60 = (v4005 >> 0x3c)
   t61 = (v4014 >> 0x2c)
   t62 = zext<?>(v4025)
   t63 = (v4018 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t64 = (v4028 ^ v4001)
   t65 = (v4035 * v3990)
   t66 = (v4042 ^ v3736)
   t67 = concat(0x0, ((v4068 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4139)
   t69 = (v4224 * v4140)
   t70 = (v4267 - v4226)
   t71 = (v4279 + v4277)
   t72 = (v4562 - v4569)
   t73 = (v4585 + v4577)
   t74 = (v4599 ^ v4595)
   t75 = (v4601 * v4595)
   t76 = (v4612 >> 0x3c)
   t77 = (v4638 >> 0x18)
   t78 = zext<?>(v4649)
   t79 = (v4642 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t80 = (v4652 ^ v4608)
   t81 = (v4673 * v4595)
   t82 = (v4686 ^ v4684)
   t83 = (v4690 * v4684)
   t84 = (v4701 >> 0x3c)
   t85 = (v4710 >> 0x18)
   t86 = zext<?>(v4721)
   t87 = (v4714 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
   t88 = (v4724 ^ v4697)
   t89 = (v4731 * v4684)
   t90 = (v4738 ^ v4680)
   t91 = (v4749 ^ v4742)
   t92 = (v4760 ^ v4758)
   t93 = (v4762 * v4758)
   t94 = (v4773 >> 0x3c)
   t95 = (v4782 >> 0x18)
   t96 = zext<?>(v4793)
   t97 = (v4786 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t98 = (v4796 ^ v4769)
   t99 = (v4803 * v4758)
  t100 = (v4810 ^ v4680)
  t101 = (v4821 ^ v4814)
  t102 = (v4854 - v4671)
  t103 = (v4823 | v4751)
  t104 = concat(extract<63:8>(v4751), ((v4886 == 1) ? 0x1 : 0x0))
  t105 = (v4894 ^ v4890)
  t106 = (v4896 * v4890)
  t107 = (v4907 >> 0x3c)
  t108 = (v4916 >> 0x18)
  t109 = zext<?>(v4927)
  t110 = (v4920 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
  t111 = (v4930 ^ v4903)
  t112 = (v4966 * v4890)
  t113 = concat(extract<63:8>(v4751), (((v4886 == 1) ? 0x1 : 0x0) & 0x1))
  t114 = (v4973 ^ v4680)
  t115 = concat(0x0, ((v4999 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v5006)
  t117 = zext<?>(v5009)
  t118 = (v5030 ^ v5028)
  t119 = (v5032 * v5028)
  t120 = (v5043 >> 0x3c)
  t121 = (v5052 >> 0x18)
  t122 = zext<?>(v5063)
  t123 = (v5056 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
  t124 = (v5066 ^ v5039)
  t125 = (v5073 * v5028)
  t126 = (v5080 ^ v4680)
  t127 = (v5102 - v4671)
  t128 = (v5104 - v4877)
  t129 = (v5218 + v5125)
  t130 = (v5220 * v5010)
  t131 = (v4877 + v5296)
  t132 = (v5311 + v5112)
  t133 = (v5321 - v5313)
  t134 = concat(extract<63:8>(v4877), 0x0)
  t135 = zext<?>(v5537)
  t136 = concat(extract<63:8>(v5538), 0x0)
  t137 = (v5646 - v4671)
  t138 = (v5653 - v4877)
  t139 = (v5661 - v5296)
  t140 = (v5669 - v5344)
  t141 = (v5685 + v5677)
  t142 = (v5313 + v2998)
  t143 = (v5695 + v5344)
  t144 = (v5711 + v5703)
  t145 = concat(extract<63:8>(v5736), 0x1)
  t146 = concat(extract<63:8>(v5736), 0xac)
  t147 = concat(extract<63:8>(v5736), 0x0)
  t148 = zext<?>(v5798)
  t149 = (v5813 | v4864)
  t150 = (v5822 | v5835)
  t151 = (v5889 + v5896)
  t152 = (v5906 - v5898)
  t153 = (v5908 + v5916)
  t154 = (v5926 | v4140)
  t155 = (v5815 | v5928)
  t156 = (v5951 * v5918)
  t157 = -(v5898)
  t158 = (v5957 - v5953)
  t159 = (v5965 + v5916)
  t160 = (v5918 - v5953)
  t161 = (v5953 + v5898)
  t162 = (v5981 - v5997)
  t163 = (v5989 + v5997)
  t164 = (v6017 + v6009)
  t165 = (v5896 - v6074)
  t166 = (v6076 + v6067)
  t167 = (v6092 - v6074)
  t168 = (v6102 * v6094)
  t169 = (v6084 - v6104)
  t170 = (v6116 + v6108)
  t171 = (v6104 + v6074)
  t172 = (v6094 - v6104)
  t173 = (v6126 + v6136)
  t174 = (v6128 - v6136)
  t175 = (v5928 | v5837)
  t176 = (v6193 * v2934)
  t177 = (v6200 + v2894)
  t178 = zext<?>(v6325)
  t179 = (v6342 * v6240)
  t180 = extract<127:64>((zext<?>(v6342) * 0x8f9f97d92610b386))
  t181 = (v6252 * v6349)
  t182 = (v6352 + v6356)
  t183 = (v6351 + v6236)
  t184 = (v6360 + zext<?>(v6370))
  t185 = (v6406 - v6408)
  t186 = (v5944 * v6410)
  t187 = (v6422 - v6408)
  t188 = (v6408 + v6418)
  t189 = (v6424 - v6418)
  t190 = (v6410 - v6418)
  t191 = (v6432 + v6458)
  t192 = (v6448 - v6458)
  t193 = (v6512 * v6520)
  t194 = (v6526 + v6522)
  t195 = (v6563 * v6565)
  t196 = (v6567 + v6549)
  t197 = (v6589 + v5084)
  t198 = (v6597 * v6323)
  t199 = (v6619 + v6605)
  t200 = (v6646 * v6565)
  t201 = (v6652 + v6648)
  t202 = (v6648 - v6662)
  t203 = (v6674 + v6666)
  t204 = (v6696 + v6688)
  t205 = (v6698 * v6520)
  t206 = (v6688 - v6706)
  t207 = (v6718 + v6710)
  t208 = (v6710 - v6728)
  t209 = (v6740 + v6732)
  t210 = (v6571 + v6662)
  t211 = (v6762 + v6706)
  t212 = (v6770 + v6728)
  t213 = (v6794 + v6786)
  t214 = (v6796 + v5736)
  t215 = zext<?>(v6894)
  t216 = zext<?>(v7621)
  t217 = zext<?>(v7698)
  t218 = zext<?>(v7775)
  t219 = zext<?>(v7928)
  t220 = zext<?>(v8157)
  t221 = zext<?>(v8196)
  t222 = zext<?>(v8273)
  t223 = zext<?>(v8388)
  t224 = zext<?>(v8427)
  t225 = zext<?>(v8466)
  t226 = (0x20 + v8635)
  t227 = ((v8748 == 1) ? v8750 : v8741)
  t228 = concat(extract<63:8>(v8667), ((v8748 == 1) ? 0x1 : 0x0))
  t229 = concat(0x140400b, ((v8748 == 1) ? 0x1 : 0x0))
  t230 = (v8622 ^ v8788)
  t231 = ((v8802 == 0) ? v8754 : v8788)
  t232 = ((v8802 == 0) ? v8808 : v8806)
  t233 = ((v8802 == 0) ? v8825 : v8823)
  t234 = ((v8802 == 0) ? v8825 : v8829)
  t235 = ((v8802 == 1) ? v8635 : v8680)
  t236 = ((v8802 == 1) ? v8790 : v8682)
  t237 = ((v8802 == 0) ? v8684 : v8841)
  t238 = ((v8861 == 0) ? v8833 : v8790)
  t239 = ((v8861 == 0) ? v8637 : v8845)
  t240 = ((v8861 == 0) ? v8650 : v8684)
  t241 = ((v8861 == 0) ? v8667 : v8849)
  t242 = ((v8883 == 0) ? v8622 : v8871)
  t243 = ((v8892 == 0) ? v8896 : v8894)
  t244 = zext<?>(v9119)
  t245 = (v9206 * v9204)
  t246 = (v9212 >> 0x20)
  t247 = (v9221 >> 0x3c)
  t248 = (v9214 >> (zext<64>(extract<7:0>(v9223)) & 0x3f))
  t249 = (v9230 ^ v9208)
  t250 = (v9239 * v9204)
  t251 = (v9246 ^ v9200)
  t252 = (v9202 << 0x30)
  t253 = (v9257 | v9095)
  t254 = (v9271 * v9250)
  t255 = -(v9273)
  t256 = (v9289 * v9250)
  t257 = (v9295 ^ v9200)
  t258 = (v9297 ^ v9291)
  t259 = (v9311 * v9250)
  t260 = (v9317 - v9313)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2934)
  t346 = extract<55:48>(v2934)
  t347 = extract<47:40>(v2934)
  t348 = extract<39:32>(v2934)
  t349 = extract<31:24>(v2934)
  t350 = extract<23:16>(v2934)
  t351 = extract<15:8>(v2934)
  t352 = extract<63:56>(v3011)
  t353 = extract<55:48>(v3011)
  t354 = extract<47:40>(v3011)
  t355 = extract<39:32>(v3011)
  t356 = extract<31:24>(v3011)
  t357 = extract<23:16>(v3011)
  t358 = extract<15:8>(v3011)
  t359 = extract<63:56>(v3024)
  t360 = extract<55:48>(v3024)
  t361 = extract<47:40>(v3024)
  t362 = extract<39:32>(v3024)
  t363 = extract<31:24>(v3024)
  t364 = extract<23:16>(v3024)
  t365 = extract<15:8>(v3024)
  t366 = extract<63:56>(v3050)
  t367 = extract<55:48>(v3050)
  t368 = extract<47:40>(v3050)
  t369 = extract<39:32>(v3050)
  t370 = extract<31:24>(v3050)
  t371 = extract<23:16>(v3050)
  t372 = extract<15:8>(v3050)
  t373 = extract<63:56>(v3078)
  t374 = extract<55:48>(v3078)
  t375 = extract<47:40>(v3078)
  t376 = extract<39:32>(v3078)
  t377 = extract<31:24>(v3078)
  t378 = extract<23:16>(v3078)
  t379 = extract<15:8>(v3078)
  t380 = extract<63:56>(v3117)
  t381 = extract<55:48>(v3117)
  t382 = extract<47:40>(v3117)
  t383 = extract<39:32>(v3117)
  t384 = extract<31:24>(v3117)
  t385 = extract<23:16>(v3117)
  t386 = extract<15:8>(v3117)
  t387 = extract<63:56>(v3076)
  t388 = extract<55:48>(v3076)
  t389 = extract<47:40>(v3076)
  t390 = extract<39:32>(v3076)
  t391 = extract<31:24>(v3076)
  t392 = extract<23:16>(v3076)
  t393 = extract<15:8>(v3076)
  t394 = extract<63:56>(v3462)
  t395 = extract<55:48>(v3462)
  t396 = extract<47:40>(v3462)
  t397 = extract<39:32>(v3462)
  t398 = extract<31:24>(v3462)
  t399 = extract<23:16>(v3462)
  t400 = extract<15:8>(v3462)
  t401 = extract<31:0>(v3684)
  t402 = extract<31:0>(v3757)
  t403 = extract<31:0>(v3830)
  t404 = extract<31:0>(v3902)
  t405 = extract<31:0>(v4007)
  t406 = (v4046 - v4053)
  t407 = (extract<31:0>(v4076) & extract<31:0>(v3988))
  t408 = extract<63:56>(v4140)
  t409 = extract<55:48>(v4140)
  t410 = extract<47:40>(v4140)
  t411 = extract<39:32>(v4140)
  t412 = extract<31:24>(v4139)
  t413 = extract<23:16>(v4139)
  t414 = extract<15:8>(v4139)
  t415 = extract<31:0>(v4614)
  t416 = extract<31:0>(v4703)
  t417 = extract<31:0>(v4775)
  t418 = extract<31:0>(v4909)
  t419 = (v4984 - v4991)
  t420 = (((v4886 == 1) ? 0x1 : 0x0) & 0x1)
  t421 = zext<?>(v5005)
  t422 = (extract<31:0>(v5003) & v5006)
  t423 = extract<63:56>(v5010)
  t424 = extract<55:48>(v5010)
  t425 = extract<47:40>(v5010)
  t426 = extract<39:32>(v5010)
  t427 = extract<31:24>(v5009)
  t428 = extract<23:16>(v5009)
  t429 = extract<15:8>(v5009)
  t430 = extract<31:0>(v5045)
  t431 = extract<63:56>(v5084)
  t432 = extract<55:48>(v5084)
  t433 = extract<47:40>(v5084)
  t434 = extract<39:32>(v5084)
  t435 = extract<31:24>(v5084)
  t436 = extract<23:16>(v5084)
  t437 = extract<15:8>(v5084)
  t438 = extract<63:56>(v4671)
  t439 = extract<55:48>(v4671)
  t440 = extract<47:40>(v4671)
  t441 = extract<39:32>(v4671)
  t442 = extract<31:24>(v4671)
  t443 = extract<23:16>(v4671)
  t444 = extract<15:8>(v4671)
  t445 = extract<63:56>(v4877)
  t446 = extract<55:48>(v4877)
  t447 = extract<47:40>(v4877)
  t448 = extract<39:32>(v4877)
  t449 = extract<31:24>(v4877)
  t450 = extract<23:16>(v4877)
  t451 = extract<15:8>(v4877)
  t452 = extract<31:0>(v5365)
  t453 = extract<63:56>(v5736)
  t454 = extract<55:48>(v5736)
  t455 = extract<47:40>(v5736)
  t456 = extract<39:32>(v5736)
  t457 = extract<31:24>(v5736)
  t458 = extract<23:16>(v5736)
  t459 = extract<15:8>(v5736)
  t460 = extract<31:0>(v5791)
  t461 = extract<63:56>(v5815)
  t462 = extract<55:48>(v5815)
  t463 = extract<47:40>(v5815)
  t464 = extract<39:32>(v5815)
  t465 = extract<31:24>(v5815)
  t466 = extract<23:16>(v5815)
  t467 = extract<15:8>(v5815)
  t468 = extract<63:56>(v6041)
  t469 = extract<55:48>(v6041)
  t470 = extract<47:40>(v6041)
  t471 = extract<39:32>(v6041)
  t472 = extract<31:24>(v6041)
  t473 = extract<23:16>(v6041)
  t474 = extract<15:8>(v6041)
  t475 = extract<63:56>(v6031)
  t476 = extract<55:48>(v6031)
  t477 = extract<47:40>(v6031)
  t478 = extract<39:32>(v6031)
  t479 = extract<31:24>(v6031)
  t480 = extract<23:16>(v6031)
  t481 = extract<15:8>(v6031)
  t482 = extract<63:56>(v6160)
  t483 = extract<55:48>(v6160)
  t484 = extract<47:40>(v6160)
  t485 = extract<39:32>(v6160)
  t486 = extract<31:24>(v6160)
  t487 = extract<23:16>(v6160)
  t488 = extract<15:8>(v6160)
  t489 = extract<63:56>(v6204)
  t490 = extract<55:48>(v6204)
  t491 = extract<47:40>(v6204)
  t492 = extract<39:32>(v6204)
  t493 = extract<31:24>(v6204)
  t494 = extract<23:16>(v6204)
  t495 = extract<15:8>(v6204)
  t496 = (0x1 | v5009)
  t497 = extract<63:56>(v6368)
  t498 = extract<55:48>(v6368)
  t499 = extract<47:40>(v6368)
  t500 = extract<39:32>(v6368)
  t501 = extract<31:24>(v6368)
  t502 = extract<23:16>(v6368)
  t503 = extract<15:8>(v6368)
  t504 = extract<63:56>(v6376)
  t505 = extract<55:48>(v6376)
  t506 = extract<47:40>(v6376)
  t507 = extract<39:32>(v6376)
  t508 = extract<31:24>(v6376)
  t509 = extract<23:16>(v6376)
  t510 = extract<15:8>(v6376)
  t511 = extract<63:56>(v6482)
  t512 = extract<55:48>(v6482)
  t513 = extract<47:40>(v6482)
  t514 = extract<39:32>(v6482)
  t515 = extract<31:24>(v6482)
  t516 = extract<23:16>(v6482)
  t517 = extract<15:8>(v6482)
  t518 = extract<63:56>(v6528)
  t519 = extract<55:48>(v6528)
  t520 = extract<47:40>(v6528)
  t521 = extract<39:32>(v6528)
  t522 = extract<31:24>(v6528)
  t523 = extract<23:16>(v6528)
  t524 = extract<15:8>(v6528)
  t525 = extract<63:56>(v6627)
  t526 = extract<55:48>(v6627)
  t527 = extract<47:40>(v6627)
  t528 = extract<39:32>(v6627)
  t529 = extract<31:24>(v6627)
  t530 = extract<23:16>(v6627)
  t531 = extract<15:8>(v6627)
  t532 = concat(v6396, v6397, v6398, v6399, v6400, v6401, v6402, v6403, v6385, v6386, v6387, v6388, v6389, v6390, v6391, v6392)
  t533 = extract<63:56>(v6840)
  t534 = extract<55:48>(v6840)
  t535 = extract<47:40>(v6840)
  t536 = extract<39:32>(v6840)
  t537 = extract<31:24>(v6840)
  t538 = extract<23:16>(v6840)
  t539 = extract<15:8>(v6840)
  t540 = extract<63:56>(v6846)
  t541 = extract<55:48>(v6846)
  t542 = extract<47:40>(v6846)
  t543 = extract<39:32>(v6846)
  t544 = extract<31:24>(v6846)
  t545 = extract<23:16>(v6846)
  t546 = extract<15:8>(v6846)
  t547 = extract<63:56>(v6852)
  t548 = extract<55:48>(v6852)
  t549 = extract<47:40>(v6852)
  t550 = extract<39:32>(v6852)
  t551 = extract<31:24>(v6852)
  t552 = extract<23:16>(v6852)
  t553 = extract<15:8>(v6852)
  t554 = extract<63:56>(v6860)
  t555 = extract<55:48>(v6860)
  t556 = extract<47:40>(v6860)
  t557 = extract<39:32>(v6860)
  t558 = extract<31:24>(v6860)
  t559 = extract<23:16>(v6860)
  t560 = extract<15:8>(v6860)
  t561 = extract<63:56>(v6890)
  t562 = extract<55:48>(v6890)
  t563 = extract<47:40>(v6890)
  t564 = extract<39:32>(v6890)
  t565 = extract<31:24>(v6890)
  t566 = extract<23:16>(v6890)
  t567 = extract<15:8>(v6890)
  t568 = extract<63:56>(v6870)
  t569 = extract<55:48>(v6870)
  t570 = extract<47:40>(v6870)
  t571 = extract<39:32>(v6870)
  t572 = extract<31:24>(v6870)
  t573 = extract<23:16>(v6870)
  t574 = extract<15:8>(v6870)
  t575 = extract<63:56>(v6874)
  t576 = extract<55:48>(v6874)
  t577 = extract<47:40>(v6874)
  t578 = extract<39:32>(v6874)
  t579 = extract<31:24>(v6874)
  t580 = extract<23:16>(v6874)
  t581 = extract<15:8>(v6874)
  t582 = extract<63:56>(v6876)
  t583 = extract<55:48>(v6876)
  t584 = extract<47:40>(v6876)
  t585 = extract<39:32>(v6876)
  t586 = extract<31:24>(v6876)
  t587 = extract<23:16>(v6876)
  t588 = extract<15:8>(v6876)
  t589 = extract<63:56>(v6882)
  t590 = extract<55:48>(v6882)
  t591 = extract<47:40>(v6882)
  t592 = extract<39:32>(v6882)
  t593 = extract<31:24>(v6882)
  t594 = extract<23:16>(v6882)
  t595 = extract<15:8>(v6882)
  t596 = extract<63:56>(v7263)
  t597 = extract<55:48>(v7263)
  t598 = extract<47:40>(v7263)
  t599 = extract<39:32>(v7263)
  t600 = extract<31:24>(v7263)
  t601 = extract<23:16>(v7263)
  t602 = extract<15:8>(v7263)
  t603 = extract<63:56>(v6892)
  t604 = extract<55:48>(v6892)
  t605 = extract<47:40>(v6892)
  t606 = extract<39:32>(v6892)
  t607 = extract<31:24>(v6892)
  t608 = extract<23:16>(v6892)
  t609 = extract<15:8>(v6892)
  t610 = extract<63:56>(v6897)
  t611 = extract<55:48>(v6897)
  t612 = extract<47:40>(v6897)
  t613 = extract<39:32>(v6897)
  t614 = extract<31:24>(v6897)
  t615 = extract<23:16>(v6897)
  t616 = extract<15:8>(v6897)
  t617 = concat(v6954, v6955, v6956, v6957, v6958, v6959, v6960, v6961, v6935, v6936, v6937, v6938, v6939, v6940, v6941, v6942)
  t618 = concat(v6984, v6985, v6986, v6987, v6988, v6989, v6990, v6991, v6965, v6966, v6967, v6968, v6969, v6970, v6971, v6972)
  t619 = concat(v7025, v7026, v7027, v7028, v7029, v7030, v7031, v7032, v7014, v7015, v7016, v7017, v7018, v7019, v7020, v7021)
  t620 = concat(v7131, v7132, v7133, v7134, v7135, v7136, v7137, v7138, v7093, v7094, v7095, v7096, v7097, v7098, v7099, v7100)
  t621 = concat(v7321, v7322, v7323, v7324, v7325, v7326, v7327, v7328, v7310, v7311, v7312, v7313, v7314, v7315, v7316, v7317)
  t622 = concat(v7343, v7344, v7345, v7346, v7347, v7348, v7349, v7350, v7332, v7333, v7334, v7335, v7336, v7337, v7338, v7339)
  t623 = concat(v7384, v7385, v7386, v7387, v7388, v7389, v7390, v7391, v7365, v7366, v7367, v7368, v7369, v7370, v7371, v7372)
  t624 = concat(v7444, v7445, v7446, v7447, v7448, v7449, v7450, v7451, v7425, v7426, v7427, v7428, v7429, v7430, v7431, v7432)
  t625 = concat(v7474, v7475, v7476, v7477, v7478, v7479, v7480, v7481, v7455, v7456, v7457, v7458, v7459, v7460, v7461, v7462)
  t626 = concat(v7485, v7486, v7487, v7488, v7489, v7490, v7491, v7492, v7466, v7467, v7468, v7469, v7470, v7471, v7472, v7473)
  t627 = extract<63:56>(v8622)
  t628 = extract<55:48>(v8622)
  t629 = extract<47:40>(v8622)
  t630 = extract<39:32>(v8622)
  t631 = extract<31:24>(v8622)
  t632 = extract<23:16>(v8622)
  t633 = extract<15:8>(v8622)
  t634 = extract<63:56>(v8637)
  t635 = extract<55:48>(v8637)
  t636 = extract<47:40>(v8637)
  t637 = extract<39:32>(v8637)
  t638 = extract<31:24>(v8637)
  t639 = extract<23:16>(v8637)
  t640 = extract<15:8>(v8637)
  t641 = extract<63:56>(v8650)
  t642 = extract<55:48>(v8650)
  t643 = extract<47:40>(v8650)
  t644 = extract<39:32>(v8650)
  t645 = extract<31:24>(v8650)
  t646 = extract<23:16>(v8650)
  t647 = extract<15:8>(v8650)
  t648 = extract<63:56>(v8667)
  t649 = extract<55:48>(v8667)
  t650 = extract<47:40>(v8667)
  t651 = extract<39:32>(v8667)
  t652 = extract<31:24>(v8667)
  t653 = extract<23:16>(v8667)
  t654 = extract<15:8>(v8667)
  t655 = extract<63:56>(v8682)
  t656 = extract<55:48>(v8682)
  t657 = extract<47:40>(v8682)
  t658 = extract<39:32>(v8682)
  t659 = extract<31:24>(v8682)
  t660 = extract<23:16>(v8682)
  t661 = extract<15:8>(v8682)
  t662 = extract<63:56>(v8680)
  t663 = extract<55:48>(v8680)
  t664 = extract<47:40>(v8680)
  t665 = extract<39:32>(v8680)
  t666 = extract<31:24>(v8680)
  t667 = extract<23:16>(v8680)
  t668 = extract<15:8>(v8680)
  t669 = ((v8748 == 1) ? 0x1 : 0x0)
  t670 = extract<63:56>(v8810)
  t671 = extract<55:48>(v8810)
  t672 = extract<47:40>(v8810)
  t673 = extract<39:32>(v8810)
  t674 = extract<31:24>(v8810)
  t675 = extract<23:16>(v8810)
  t676 = extract<15:8>(v8810)
  t677 = extract<63:56>(v8885)
  t678 = extract<55:48>(v8885)
  t679 = extract<47:40>(v8885)
  t680 = extract<39:32>(v8885)
  t681 = extract<31:24>(v8885)
  t682 = extract<23:16>(v8885)
  t683 = extract<15:8>(v8885)
  t684 = extract<63:56>(v8863)
  t685 = extract<55:48>(v8863)
  t686 = extract<47:40>(v8863)
  t687 = extract<39:32>(v8863)
  t688 = extract<31:24>(v8863)
  t689 = extract<23:16>(v8863)
  t690 = extract<15:8>(v8863)
  t691 = extract<63:56>(v8865)
  t692 = extract<55:48>(v8865)
  t693 = extract<47:40>(v8865)
  t694 = extract<39:32>(v8865)
  t695 = extract<31:24>(v8865)
  t696 = extract<23:16>(v8865)
  t697 = extract<15:8>(v8865)
  t698 = extract<63:56>(v8867)
  t699 = extract<55:48>(v8867)
  t700 = extract<47:40>(v8867)
  t701 = extract<39:32>(v8867)
  t702 = extract<31:24>(v8867)
  t703 = extract<23:16>(v8867)
  t704 = extract<15:8>(v8867)
  t705 = extract<63:56>(v8869)
  t706 = extract<55:48>(v8869)
  t707 = extract<47:40>(v8869)
  t708 = extract<39:32>(v8869)
  t709 = extract<31:24>(v8869)
  t710 = extract<23:16>(v8869)
  t711 = extract<15:8>(v8869)
  t712 = extract<63:56>(v8804)
  t713 = extract<55:48>(v8804)
  t714 = extract<47:40>(v8804)
  t715 = extract<39:32>(v8804)
  t716 = extract<31:24>(v8804)
  t717 = extract<23:16>(v8804)
  t718 = extract<15:8>(v8804)
  t719 = extract<63:56>(v8835)
  t720 = extract<55:48>(v8835)
  t721 = extract<47:40>(v8835)
  t722 = extract<39:32>(v8835)
  t723 = extract<31:24>(v8835)
  t724 = extract<23:16>(v8835)
  t725 = extract<15:8>(v8835)
  t726 = extract<63:56>(v8839)
  t727 = extract<55:48>(v8839)
  t728 = extract<47:40>(v8839)
  t729 = extract<39:32>(v8839)
  t730 = extract<31:24>(v8839)
  t731 = extract<23:16>(v8839)
  t732 = extract<15:8>(v8839)
  t733 = extract<63:56>(v8843)
  t734 = extract<55:48>(v8843)
  t735 = extract<47:40>(v8843)
  t736 = extract<39:32>(v8843)
  t737 = extract<31:24>(v8843)
  t738 = extract<23:16>(v8843)
  t739 = extract<15:8>(v8843)
  t740 = concat(v8478, v8479, v8480, v8481, v8482, v8483, v8484, v8485, v8431, v8432, v8433, v8434, v8435, v8436, v8437, v8438)
  t741 = extract<63:56>(v9077)
  t742 = extract<55:48>(v9077)
  t743 = extract<47:40>(v9077)
  t744 = extract<39:32>(v9077)
  t745 = extract<31:24>(v9077)
  t746 = extract<23:16>(v9077)
  t747 = extract<15:8>(v9077)
  t748 = extract<63:56>(v9085)
  t749 = extract<55:48>(v9085)
  t750 = extract<47:40>(v9085)
  t751 = extract<39:32>(v9085)
  t752 = extract<31:24>(v9085)
  t753 = extract<23:16>(v9085)
  t754 = extract<15:8>(v9085)
  t755 = extract<63:56>(v9117)
  t756 = extract<55:48>(v9117)
  t757 = extract<47:40>(v9117)
  t758 = extract<39:32>(v9117)
  t759 = extract<31:24>(v9117)
  t760 = extract<23:16>(v9117)
  t761 = extract<15:8>(v9117)
  t762 = extract<63:56>(v9115)
  t763 = extract<55:48>(v9115)
  t764 = extract<47:40>(v9115)
  t765 = extract<39:32>(v9115)
  t766 = extract<31:24>(v9115)
  t767 = extract<23:16>(v9115)
  t768 = extract<15:8>(v9115)
  t769 = extract<7:0>(v9264)
  t770 = (0x2 * extract<7:0>(v9264))
  t771 = (0x3 * extract<7:0>(v9264))
  t772 = (0x4 * extract<7:0>(v9264))
  t773 = (0x5 * extract<7:0>(v9264))
  t774 = (0x6 * extract<7:0>(v9264))
  t775 = (0x7 * extract<7:0>(v9264))
  t776 = (0x8 * extract<7:0>(v9264))
  t777 = (0x9 * extract<7:0>(v9264))
  t778 = (0xa * extract<7:0>(v9264))
  t779 = (0xb * extract<7:0>(v9264))
  t780 = (0xc * extract<7:0>(v9264))
  t781 = (0xd * extract<7:0>(v9264))
  t782 = (0xe * extract<7:0>(v9264))
  t783 = (0xf * extract<7:0>(v9264))
  t784 = (0x10 * extract<7:0>(v9264))
  t785 = (0x11 * extract<7:0>(v9264))
  t786 = (0x12 * extract<7:0>(v9264))
  t787 = (0x13 * extract<7:0>(v9264))
  t788 = (0x14 * extract<7:0>(v9264))
  t789 = (0x15 * extract<7:0>(v9264))
  t790 = (0x16 * extract<7:0>(v9264))
  t791 = (0x17 * extract<7:0>(v9264))
  t792 = (0x18 * extract<7:0>(v9264))
  t793 = (0x19 * extract<7:0>(v9264))
  t794 = (0x1a * extract<7:0>(v9264))
  t795 = (0x1b * extract<7:0>(v9264))
  t796 = (0x1c * extract<7:0>(v9264))
  t797 = (0x1d * extract<7:0>(v9264))
  t798 = (0x1e * extract<7:0>(v9264))
  t799 = (0x1f * extract<7:0>(v9264))
  t800 = (0x20 * extract<7:0>(v9264))
  t801 = (0x21 * extract<7:0>(v9264))
  t802 = (0x22 * extract<7:0>(v9264))
  t803 = (0x23 * extract<7:0>(v9264))
  t804 = (0x24 * extract<7:0>(v9264))
  t805 = (0x25 * extract<7:0>(v9264))
  t806 = (0x26 * extract<7:0>(v9264))
  t807 = (0x27 * extract<7:0>(v9264))
  t808 = (0x28 * extract<7:0>(v9264))
  t809 = (0x29 * extract<7:0>(v9264))
  t810 = (0x2a * extract<7:0>(v9264))
  t811 = (0x2b * extract<7:0>(v9264))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fdb45b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140edbd04: mov rbp, rsp
    rbp = v2770;

    // 0x140edbd0e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140edbd16: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140edbd25: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140edbd7d: mov r8, rdi
    r8 = v2866;

    // 0x140edbd83: imul rcx, rax
    rcx = v2880;

    // 0x140edbd94: mov r9, rdi
    r9 = v2894;

    // 0x140edbdb8: add r8, qword ptr [r12 + 0xe8]
    r8 = t1;

    // 0x140edbdef: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140edbdfa: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140edbe06: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140edbe1b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140edbe2a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140edbe36: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x140edbe3e: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140edbe6b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140edbe82: mov rdx, r13
    rdx = v2874;

    // 0x140edbe85: sub rdx, rbx
    rdx = t2;

    // 0x140edbe88: mov rcx, rdx
    rcx = v3145;

    // 0x140edbe8b: sub rcx, rsi
    rcx = t3;

    // 0x140edbe98: add rdi, rcx
    rdi = t4;

    // 0x140edbea5: imul rdi, r10
    rdi = v3165;

    // 0x140edbebd: mov r11, r9
    r11 = v3205;

    // 0x140edbed4: sub r8, rdi
    r8 = t5;

    // 0x140edbee1: add r9, r8
    r9 = t6;

    // 0x140edbee4: add rsi, rbx
    rsi = t7;

    // 0x140edbee7: add rsi, rdi
    rsi = t8;

    // 0x140edbeea: imul r9, r11
    r9 = v3247;

    // 0x140edbeee: add rsi, r9
    rsi = t9;

    // 0x140edbf0c: mov rsi, rdx
    rsi = v3145;

    // 0x140edbf0f: sub rsi, r11
    rsi = t10;

    // 0x140edbf1c: add rdi, rsi
    rdi = t11;

    // 0x140edbf1f: imul rdi, r10
    rdi = v3308;

    // 0x140edbf23: add r11, rbx
    r11 = t12;

    // 0x140edbf26: mov r8, rbx
    r8 = v3076;

    // 0x140edbf30: add r11, rdi
    r11 = t13;

    // 0x140edbf33: mov rbx, r9
    rbx = v3285;

    // 0x140edbf5f: or rcx, rdi
    rcx = v3373;

    // 0x140edbf73: sub rdx, rax
    rdx = t14;

    // 0x140edbf80: add rdi, rdx
    rdi = t15;

    // 0x140edbf83: imul rdi, r10
    rdi = v3442;

    // 0x140edbf87: add rax, r8
    rax = t16;

    // 0x140edbf8a: add rax, rdi
    rax = t17;

    // 0x140edbf98: mov rax, r13
    rax = v2874;

    // 0x140edbf9e: imul rax, r10
    rax = v3492;

    // 0x140edbfb1: or rbx, rdx
    rbx = v3483;

    // 0x140edbfb8: mov rax, r13
    rax = v2874;

    // 0x140edbfbe: imul rax, r10
    rax = v3558;

    // 0x140edc019: mov r9, qword ptr [rbp - 0x88]
    r9 = v3050;

    // 0x140edc020: mov r8, r9
    r8 = v3667;

    // 0x140edc023: xor r8, rdi
    r8 = t18;

    // 0x140edc026: imul r8, rdi
    r8 = t19;

    // 0x140edc02a: mov rdx, r8
    rdx = v3678;

    // 0x140edc02d: shr rdx, 0x3c
    rdx = t20;

    // 0x140edc038: mov rsi, r8
    rsi = v3678;

    // 0x140edc03d: shr rsi, cl
    rsi = t21;

    // 0x140edc040: mov ecx, edx
    rcx = t22;

    // 0x140edc042: shr rsi, cl
    rsi = t23;

    // 0x140edc045: xor rsi, r8
    rsi = t24;

    // 0x140edc048: imul rsi, rdi
    rsi = t25;

    // 0x140edc056: mov r8, r9
    r8 = v3667;

    // 0x140edc059: xor r8, rdi
    r8 = t26;

    // 0x140edc05c: imul r8, rdi
    r8 = t27;

    // 0x140edc060: mov rdx, r8
    rdx = v3751;

    // 0x140edc063: shr rdx, 0x3c
    rdx = t28;

    // 0x140edc067: mov r14, r8
    r14 = v3751;

    // 0x140edc06c: shr r14, cl
    r14 = t29;

    // 0x140edc06f: mov ecx, edx
    rcx = t30;

    // 0x140edc071: shr r14, cl
    r14 = t31;

    // 0x140edc074: xor r14, r8
    r14 = t32;

    // 0x140edc077: imul r14, rdi
    r14 = t33;

    // 0x140edc07b: xor r14, rsi
    r14 = t34;

    // 0x140edc088: add r10, r14
    r10 = t35;

    // 0x140edc095: mov r8, r9
    r8 = v3667;

    // 0x140edc098: xor r8, rdi
    r8 = t36;

    // 0x140edc09b: imul r8, rdi
    r8 = t37;

    // 0x140edc09f: mov rdx, r8
    rdx = v3824;

    // 0x140edc0a2: shr rdx, 0x3c
    rdx = t38;

    // 0x140edc0a6: mov r14, r8
    r14 = v3824;

    // 0x140edc0ab: shr r14, cl
    r14 = t39;

    // 0x140edc0ae: mov ecx, edx
    rcx = t40;

    // 0x140edc0b0: shr r14, cl
    r14 = t41;

    // 0x140edc0b3: xor r14, r8
    r14 = t42;

    // 0x140edc0b6: imul r14, rdi
    r14 = t43;

    // 0x140edc0ba: xor r14, rsi
    r14 = t44;

    // 0x140edc0c7: xor r8, r14
    r8 = t45;

    // 0x140edc0d4: mov r14, r9
    r14 = v3667;

    // 0x140edc0d7: xor r14, rdi
    r14 = t46;

    // 0x140edc0da: imul r14, rdi
    r14 = t47;

    // 0x140edc0de: mov rdx, r14
    rdx = v3896;

    // 0x140edc0e1: shr rdx, 0x3c
    rdx = t48;

    // 0x140edc0e5: mov r13, r14
    r13 = v3896;

    // 0x140edc0ea: shr r13, cl
    r13 = t49;

    // 0x140edc0ed: mov ecx, edx
    rcx = t50;

    // 0x140edc0ef: shr r13, cl
    r13 = t51;

    // 0x140edc0f2: xor r13, r14
    r13 = t52;

    // 0x140edc0f5: imul r13, rdi
    r13 = t53;

    // 0x140edc0f9: xor r13, rsi
    r13 = t54;

    // 0x140edc106: xor rcx, r13
    rcx = t55;

    // 0x140edc109: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3608;

    // 0x140edc10d: imul rdx, qword ptr [rbp - 0x68]
    rdx = v3957;

    // 0x140edc118: or rcx, r8
    rcx = t56;

    // 0x140edc11b: sete dil
    rdi = t57;

    // 0x140edc129: mov r14, r9
    r14 = v3667;

    // 0x140edc12c: xor r14, r8
    r14 = t58;

    // 0x140edc12f: imul r14, r8
    r14 = t59;

    // 0x140edc133: mov rdx, r14
    rdx = v4001;

    // 0x140edc136: shr rdx, 0x3c
    rdx = t60;

    // 0x140edc13a: mov r13, r14
    r13 = v4001;

    // 0x140edc13f: shr r13, cl
    r13 = t61;

    // 0x140edc142: mov ecx, edx
    rcx = t62;

    // 0x140edc144: shr r13, cl
    r13 = t63;

    // 0x140edc147: xor r13, r14
    r13 = t64;

    // 0x140edc14a: imul r13, r8
    r13 = t65;

    // 0x140edc14e: xor r13, rsi
    r13 = t66;

    // 0x140edc16e: sete cl
    rcx = t67;

    // 0x140edc171: mov r9, rcx
    r9 = v4074;

    // 0x140edc17e: mov r8, r11
    r8 = v4072;

    // 0x140edc188: mov rdx, r8
    rdx = v4089;

    // 0x140edc196: mov r13, r8
    r13 = v4089;

    // 0x140edc1a3: and r9d, edi
    r9 = t68;

    // 0x140edc1bb: mov rdi, r11
    rdi = v4072;

    // 0x140edc1c5: mov rdx, rdi
    rdx = v4180;

    // 0x140edc1cc: mov r8, rdi
    r8 = v4180;

    // 0x140edc1e0: mov rdx, r10
    rdx = v3805;

    // 0x140edc1e3: imul rdx, r9
    rdx = t69;

    // 0x140edc1f3: mov rbx, r15
    rbx = v2807;

    // 0x140edc1f6: mov r10, qword ptr [rbp - 0x38]
    r10 = v2851;

    // 0x140edc20e: sub r14, rdx
    r14 = t70;

    // 0x140edc211: mov r15, rdx
    r15 = v4226;

    // 0x140edc214: imul r14, rcx
    r14 = v4269;

    // 0x140edc236: mov rdx, r11
    rdx = v4072;

    // 0x140edc240: mov rdi, rdx
    rdi = v4314;

    // 0x140edc247: mov r8, rdx
    r8 = v4314;

    // 0x140edc280: mov r8, r11
    r8 = v4072;

    // 0x140edc28a: mov rdx, r8
    rdx = v4398;

    // 0x140edc291: mov r9, r8
    r9 = v4398;

    // 0x140edc29e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3405;

    // 0x140edc2a2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3500;

    // 0x140edc2b1: mov rdi, r10
    rdi = v4247;

    // 0x140edc2d9: mov r10, rdx
    r10 = v4489;

    // 0x140edc2f1: mov rdx, r11
    rdx = v4518;

    // 0x140edc2f8: mov rdi, r11
    rdi = v4518;

    // 0x140edc30f: add r14, r15
    r14 = t71;

    // 0x140edc312: sub rdi, r14
    rdi = t72;

    // 0x140edc31f: add r11, rdi
    r11 = t73;

    // 0x140edc32c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3024;

    // 0x140edc330: mov rdi, r8
    rdi = v4597;

    // 0x140edc333: xor rdi, rsi
    rdi = t74;

    // 0x140edc336: imul rdi, rsi
    rdi = t75;

    // 0x140edc33a: mov rdx, rdi
    rdx = v4608;

    // 0x140edc33d: shr rdx, 0x3c
    rdx = t76;

    // 0x140edc347: mov r9, rdi
    r9 = v4608;

    // 0x140edc34c: shr r9, cl
    r9 = t77;

    // 0x140edc34f: mov ecx, edx
    rcx = t78;

    // 0x140edc351: shr r9, cl
    r9 = t79;

    // 0x140edc358: add r11, r14
    r11 = v4569;

    // 0x140edc35b: mov r15, r11
    r15 = v4663;

    // 0x140edc35e: xor r9, rdi
    r9 = t80;

    // 0x140edc361: imul r9, rsi
    r9 = t81;

    // 0x140edc36f: mov rdi, r8
    rdi = v4597;

    // 0x140edc372: mov r11, r8
    r11 = v4597;

    // 0x140edc375: xor rdi, rsi
    rdi = t82;

    // 0x140edc378: imul rdi, rsi
    rdi = t83;

    // 0x140edc37c: mov rdx, rdi
    rdx = v4697;

    // 0x140edc37f: shr rdx, 0x3c
    rdx = t84;

    // 0x140edc383: mov r8, rdi
    r8 = v4697;

    // 0x140edc388: shr r8, cl
    r8 = t85;

    // 0x140edc38b: mov ecx, edx
    rcx = t86;

    // 0x140edc38d: shr r8, cl
    r8 = t87;

    // 0x140edc390: xor r8, rdi
    r8 = t88;

    // 0x140edc393: imul r8, rsi
    r8 = t89;

    // 0x140edc397: xor r8, r9
    r8 = t90;

    // 0x140edc3a4: xor rsi, r8
    rsi = t91;

    // 0x140edc3b1: mov r8, r11
    r8 = v4688;

    // 0x140edc3b4: xor r8, rdi
    r8 = t92;

    // 0x140edc3b7: imul r8, rdi
    r8 = t93;

    // 0x140edc3bb: mov rdx, r8
    rdx = v4769;

    // 0x140edc3be: shr rdx, 0x3c
    rdx = t94;

    // 0x140edc3c2: mov r10, r8
    r10 = v4769;

    // 0x140edc3c7: shr r10, cl
    r10 = t95;

    // 0x140edc3ca: mov ecx, edx
    rcx = t96;

    // 0x140edc3cc: shr r10, cl
    r10 = t97;

    // 0x140edc3cf: xor r10, r8
    r10 = t98;

    // 0x140edc3d2: imul r10, rdi
    r10 = t99;

    // 0x140edc3d6: xor r10, r9
    r10 = t100;

    // 0x140edc3e3: xor rcx, r10
    rcx = t101;

    // 0x140edc3e8: mov r14, rbx
    r14 = v4245;

    // 0x140edc401: sub r12, r15
    r12 = t102;

    // 0x140edc40b: imul r12, rdx
    r12 = v4856;

    // 0x140edc40f: or rcx, rsi
    rcx = t103;

    // 0x140edc412: sete sil
    rsi = t104;

    // 0x140edc420: mov r8, r11
    r8 = v4688;

    // 0x140edc423: mov r10, r11
    r10 = v4688;

    // 0x140edc426: xor r10, rdi
    r10 = t105;

    // 0x140edc429: imul r10, rdi
    r10 = t106;

    // 0x140edc42d: mov rdx, r10
    rdx = v4903;

    // 0x140edc430: shr rdx, 0x3c
    rdx = t107;

    // 0x140edc434: mov r11, r10
    r11 = v4903;

    // 0x140edc439: shr r11, cl
    r11 = t108;

    // 0x140edc43c: mov ecx, edx
    rcx = t109;

    // 0x140edc43e: shr r11, cl
    r11 = t110;

    // 0x140edc44b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3462;

    // 0x140edc454: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3538;

    // 0x140edc458: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3566;

    // 0x140edc461: xor r11, r10
    r11 = t111;

    // 0x140edc464: imul r11, rdi
    r11 = t112;

    // 0x140edc468: and sil, bl
    rsi = t113;

    // 0x140edc46b: xor r11, r9
    r11 = t114;

    // 0x140edc480: sete dl
    rdx = t115;

    // 0x140edc483: movzx ecx, sil
    rcx = t116;

    // 0x140edc487: and edx, ecx
    rdx = t117;

    // 0x140edc497: mov rdi, r8
    rdi = v4892;

    // 0x140edc49a: xor rdi, rsi
    rdi = t118;

    // 0x140edc49d: imul rdi, rsi
    rdi = t119;

    // 0x140edc4a1: mov rdx, rdi
    rdx = v5039;

    // 0x140edc4a4: shr rdx, 0x3c
    rdx = t120;

    // 0x140edc4a8: mov r8, rdi
    r8 = v5039;

    // 0x140edc4ad: shr r8, cl
    r8 = t121;

    // 0x140edc4b0: mov ecx, edx
    rcx = t122;

    // 0x140edc4b2: shr r8, cl
    r8 = t123;

    // 0x140edc4b5: xor r8, rdi
    r8 = t124;

    // 0x140edc4b8: imul r8, rsi
    r8 = t125;

    // 0x140edc4bc: xor r8, r9
    r8 = t126;

    // 0x140edc4c3: mov rsi, r8
    rsi = v5084;

    // 0x140edc4c6: sub rsi, r15
    rsi = t127;

    // 0x140edc4c9: mov rax, r15
    rax = v4671;

    // 0x140edc4d3: sub rsi, r12
    rsi = t128;

    // 0x140edc4e7: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3285;

    // 0x140edc4ee: mov r10, r9
    r10 = v5146;

    // 0x140edc4f1: xor r10, rcx
    r10 = v5144;

    // 0x140edc4f8: mov rdx, r10
    rdx = v5157;

    // 0x140edc4ff: mov rbx, r14
    rbx = v4832;

    // 0x140edc511: mov rdi, r10
    rdi = v5157;

    // 0x140edc529: add r15, rsi
    r15 = t129;

    // 0x140edc536: mov r11, r9
    r11 = v5146;

    // 0x140edc539: xor r11, rsi
    r11 = v5228;

    // 0x140edc540: mov rdx, r11
    rdx = v5239;

    // 0x140edc547: mov r13, r11
    r13 = v5239;

    // 0x140edc56d: imul r15, qword ptr [rbp - 0x18]
    r15 = t130;

    // 0x140edc572: mov r8, qword ptr [rbp - 0x68]
    r8 = v3205;

    // 0x140edc57b: lea r11, [r12 + r15]
    r11 = t131;

    // 0x140edc57f: add r11, rax
    r11 = t132;

    // 0x140edc58c: sub rsi, r11
    rsi = t133;

    // 0x140edc596: imul rsi, rax
    rsi = v5323;

    // 0x140edc5aa: sete r12b
    r12 = t134;

    // 0x140edc5bc: mov rax, r9
    rax = v5146;

    // 0x140edc5bf: xor r9, rdi
    r9 = v5371;

    // 0x140edc5c6: mov rdx, r9
    rdx = v5382;

    // 0x140edc5cd: mov r10, r9
    r10 = v5382;

    // 0x140edc5e2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3959;

    // 0x140edc5e6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3646;

    // 0x140edc60a: mov r9, rdx
    r9 = v5467;

    // 0x140edc61b: mov rbx, rax
    rbx = v5373;

    // 0x140edc61e: xor rbx, rdi
    rbx = v5482;

    // 0x140edc625: mov rdx, rbx
    rdx = v5493;

    // 0x140edc62c: mov r10, rbx
    r10 = v5493;

    // 0x140edc641: mov edi, r12d
    rdi = t135;

    // 0x140edc644: and dil, r9b
    rdi = t136;

    // 0x140edc647: and dil, r8b
    rdi = t136;

    // 0x140edc66e: mov r10, rax
    r10 = v5373;

    // 0x140edc671: mov r12, rax
    r12 = v5373;

    // 0x140edc674: xor r10, r9
    r10 = v5589;

    // 0x140edc67b: mov r8, r10
    r8 = v5602;

    // 0x140edc682: mov rdx, r10
    rdx = v5602;

    // 0x140edc69b: sub rdx, qword ptr [rbp - 0xa8]
    rdx = t137;

    // 0x140edc6a2: sub rdx, qword ptr [rbp - 0xb0]
    rdx = t138;

    // 0x140edc6a9: sub rdx, r15
    rdx = t139;

    // 0x140edc6ac: sub rdx, rsi
    rdx = t140;

    // 0x140edc6b9: add rax, rdx
    rax = t141;

    // 0x140edc6bc: add r11, qword ptr [rbp - 0xa0]
    r11 = t142;

    // 0x140edc6c3: add r11, rsi
    r11 = t143;

    // 0x140edc6d0: add rcx, r11
    rcx = t144;

    // 0x140edc6dd: mov rsi, rdx
    rsi = v5723;

    // 0x140edc6e0: add rcx, rax
    rcx = v5713;

    // 0x140edc6f0: mov cl, byte ptr [rbp - 3]
    rcx = t145;

    // 0x140edc6f3: or cl, al
    rcx = t145;

    // 0x140edc6f7: mov cl, byte ptr [rbp - 4]
    rcx = t146;

    // 0x140edc6fa: or cl, al
    rcx = t146;

    // 0x140edc6fc: and cl, dl
    rcx = t147;

    // 0x140edc6fe: mov eax, ecx
    rax = t148;

    // 0x140edc700: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3063;

    // 0x140edc704: mov rdi, r12
    rdi = v5593;

    // 0x140edc707: sub rcx, r12
    rcx = v5801;

    // 0x140edc70a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5010;

    // 0x140edc70e: or r13, qword ptr [rbp - 0x38]
    r13 = t149;

    // 0x140edc712: mov r14, r13
    r14 = v5815;

    // 0x140edc719: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5331;

    // 0x140edc71d: or r14, rdx
    r14 = t150;

    // 0x140edc727: or rax, r14
    rax = v5837;

    // 0x140edc72a: mov r12, rsi
    r12 = v5734;

    // 0x140edc72d: or rax, rsi
    rax = v5857;

    // 0x140edc734: add rax, rdi
    rax = v5803;

    // 0x140edc741: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4832;

    // 0x140edc74b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3076;

    // 0x140edc752: add r9, r10
    r9 = t151;

    // 0x140edc755: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3011;

    // 0x140edc75c: sub rcx, r9
    rcx = t152;

    // 0x140edc769: add rcx, rbx
    rcx = t153;

    // 0x140edc76c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4249;

    // 0x140edc773: or rsi, qword ptr [rbp - 0x80]
    rsi = t154;

    // 0x140edc777: or r13, rsi
    r13 = t155;

    // 0x140edc77a: mov r11, qword ptr [rbp - 0x30]
    r11 = v4489;

    // 0x140edc77e: or r13, r11
    r13 = v5935;

    // 0x140edc781: mov r15, r13
    r15 = v5944;

    // 0x140edc784: imul r15, rcx
    r15 = t156;

    // 0x140edc788: sub rdi, r9
    rdi = t157;

    // 0x140edc78b: sub rdi, r15
    rdi = t158;

    // 0x140edc78e: add rdi, rbx
    rdi = t159;

    // 0x140edc791: sub rcx, r15
    rcx = t160;

    // 0x140edc794: add r15, r9
    r15 = t161;

    // 0x140edc797: imul rdi, rdx
    rdi = v5973;

    // 0x140edc79b: sub rcx, rdi
    rcx = t162;

    // 0x140edc79e: add r15, rdi
    r15 = t163;

    // 0x140edc7ab: add rdi, r15
    rdi = t164;

    // 0x140edc7b2: add rdi, rcx
    rdi = v6019;

    // 0x140edc7b5: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2673;

    // 0x140edc7bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5736;

    // 0x140edc7d4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3078;

    // 0x140edc7db: sub r10, rcx
    r10 = t165;

    // 0x140edc7de: add r10, rdi
    r10 = t166;

    // 0x140edc7e1: mov r15, qword ptr [rbp - 0x78]
    r15 = v3024;

    // 0x140edc7e5: sub r15, rcx
    r15 = t167;

    // 0x140edc7e8: mov rdi, r13
    rdi = v5944;

    // 0x140edc7eb: imul rdi, r15
    rdi = t168;

    // 0x140edc7ef: sub r10, rdi
    r10 = t169;

    // 0x140edc7fc: add r9, r10
    r9 = t170;

    // 0x140edc7ff: lea r10, [rdi + rcx]
    r10 = t171;

    // 0x140edc803: sub r15, rdi
    r15 = t172;

    // 0x140edc806: imul r9, rdx
    r9 = v6118;

    // 0x140edc80a: add r10, r9
    r10 = t173;

    // 0x140edc80d: sub r15, r9
    r15 = t174;

    // 0x140edc814: add r15, r10
    r15 = v6140;

    // 0x140edc81b: or rsi, r14
    rsi = t175;

    // 0x140edc81e: or rsi, r11
    rsi = v6179;

    // 0x140edc821: or rsi, r12
    rsi = v6186;

    // 0x140edc824: imul rsi, qword ptr [rbp - 0x100]
    rsi = t176;

    // 0x140edc82c: add rsi, qword ptr [rbp - 0xe8]
    rsi = t177;

    // 0x140edc84b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3104;

    // 0x140edc85a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3091;

    // 0x140edc86d: mov r14, r8
    r14 = v5887;

    // 0x140edc873: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3205;

    // 0x140edc888: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5467;

    // 0x140edc88e: mov r8, qword ptr [rbp - 0x18]
    r8 = v5010;

    // 0x140edc892: or r10d, r8d
    r10 = t178;

    // 0x140edc895: or ecx, r10d
    rcx = t178;

    // 0x140edc898: mov rax, qword ptr [rbp - 0x58]
    rax = v5844;

    // 0x140edc89c: or rax, rcx
    rax = v6333;

    // 0x140edc89f: mov rcx, rax
    rcx = v6342;

    // 0x140edc8a2: mul r15
    rax = t179;
    rdx = t180;

    // 0x140edc8a5: imul r9, rcx
    r9 = t181;

    // 0x140edc8a9: add rdx, r9
    rdx = t182;

    // 0x140edc8ac: add rax, rsi
    rax = t183;

    // 0x140edc8af: adc rdx, rdi
    rdx = t184;

    // 0x140edc8c0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3117;

    // 0x140edc8c7: mov rax, qword ptr [rbp - 0x88]
    rax = v3050;

    // 0x140edc8ce: sub rdx, rax
    rdx = t185;

    // 0x140edc8d1: imul r13, rdx
    r13 = t186;

    // 0x140edc8d5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3037;

    // 0x140edc8dc: sub rcx, rax
    rcx = t187;

    // 0x140edc8df: add rax, r13
    rax = t188;

    // 0x140edc8e2: sub rcx, r13
    rcx = t189;

    // 0x140edc8e5: sub rdx, r13
    rdx = t190;

    // 0x140edc8e8: mov r10, qword ptr [rbp - 0x28]
    r10 = v5331;

    // 0x140edc8ec: imul rcx, r10
    rcx = v6440;

    // 0x140edc8f0: add rax, rcx
    rax = t191;

    // 0x140edc8f3: sub rdx, rcx
    rdx = t192;

    // 0x140edc8fa: add rdx, rax
    rdx = v6462;

    // 0x140edc91e: mov r9, qword ptr [rbp - 0x60]
    r9 = v5815;

    // 0x140edc922: imul rcx, r9
    rcx = t193;

    // 0x140edc930: add rax, rcx
    rax = t194;

    // 0x140edc944: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2794;

    // 0x140edc94e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6551;

    // 0x140edc95d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4140;

    // 0x140edc961: imul rax, rdi
    rax = t195;

    // 0x140edc965: add rax, rdx
    rax = t196;

    // 0x140edc978: add rsi, qword ptr [rbp - 0x48]
    rsi = t197;

    // 0x140edc97c: imul rsi, r8
    rsi = t198;

    // 0x140edc994: add rdx, rsi
    rdx = t199;

    // 0x140edc9a8: imul rcx, rdi
    rcx = t200;

    // 0x140edc9b6: add rdx, rcx
    rdx = t201;

    // 0x140edc9b9: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6654;

    // 0x140edc9c1: sub rcx, rdx
    rcx = t202;

    // 0x140edc9ce: add rsi, rcx
    rsi = t203;

    // 0x140edc9d6: sub rcx, rsi
    rcx = v6666;

    // 0x140edc9e3: add rdi, rcx
    rdi = t204;

    // 0x140edc9e6: imul rdi, r9
    rdi = t205;

    // 0x140edc9ea: sub rcx, rdi
    rcx = t206;

    // 0x140edc9f7: add r9, rcx
    r9 = t207;

    // 0x140edc9fa: imul r9, r10
    r9 = v6720;

    // 0x140edc9fe: sub rcx, r9
    rcx = t208;

    // 0x140edca0b: add r10, rcx
    r10 = t209;

    // 0x140edca12: add rax, rdx
    rax = t210;

    // 0x140edca15: add rax, rsi
    rax = v6754;

    // 0x140edca18: add rax, rdi
    rax = t211;

    // 0x140edca1b: add rax, r9
    rax = t212;

    // 0x140edca1e: add rax, r10
    rax = v6778;

    // 0x140edca2b: add rcx, rax
    rcx = t213;

    // 0x140edca2e: add rcx, qword ptr [rbp - 0x10]
    rcx = t214;

    // 0x140edca32: mov r12, rbx
    r12 = v6039;

    // 0x140edca3c: pop rbp
    rbp = v2057;

    // 0x1403bde94: mov rsp, r12
    rsp = v6812;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6031;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6160;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6204;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5877;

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

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t215;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6482;

    // 0x14038d2f8: pop rax
    rax = v6872;

    // 0x14038d313: pop rax
    rax = v7141;

    // 0x14038d3d5: pop rbx
    rbx = v6890;

    // 0x14038d3d6: pop rax
    rax = v7188;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v7250;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7566;

    // 0x14038efcd: mov rsp, r12
    rsp = v7533;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;

    // 0x14038f004: mov r12, rsp
    r12 = v7606;

    // 0x141407120: mov rbp, rsp
    rbp = v8600;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v6840;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v6846;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6852;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v6860;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v6870;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v7263;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v6892;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v6897;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t226;

    // 0x1414071a0: cmove rax, rcx
    rax = t227;

    // 0x1414071b2: sete dl
    rdx = t228;

    // 0x1414071bc: or bl, dl
    rbx = t229;

    // 0x1414071c8: xor r8, r15
    r8 = t230;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t231;

    // 0x1414071df: cmovne rcx, rax
    rcx = t232;

    // 0x1414071f2: cmovne rax, rdx
    rax = t233;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t234;

    // 0x141407201: mov rdi, r10
    rdi = v8635;

    // 0x141407204: cmove r14, r10
    r14 = t235;

    // 0x14140720b: cmove r13, r8
    r13 = t236;

    // 0x141407212: cmovne r10, r11
    r10 = t237;

    // 0x141407220: mov rcx, rax
    rcx = v8837;

    // 0x141407228: cmovne r8, rdi
    r8 = t238;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t239;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t240;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t241;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t242;

    // 0x141407250: cmovne rbx, rdi
    rbx = t243;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v8810;

    // 0x1414072b0: pop rbp
    rbp = v6882;

    // 0x14040cf83: mov rsp, r12
    rsp = v8581;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8885;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8863;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8865;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8867;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8869;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8804;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6874;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6876;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6882;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8835;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8839;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t244;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8843;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9071;

    // 0x14014ff7b: mov rax, rcx
    rax = v9065;

    // 0x14014ff88: mov r10, rsi
    r10 = v9200;

    // 0x14014ff8b: imul r10, r8
    r10 = t245;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9208;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t246;

    // 0x14014ff96: mov rcx, r10
    rcx = v9208;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t247;

    // 0x14014ff9d: shr rbx, cl
    rbx = t248;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9122;

    // 0x14014ffa3: xor rbx, r10
    rbx = t249;

    // 0x14014ffa6: imul rbx, r8
    rbx = t250;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t251;

    // 0x14014ffad: shl rax, 0x30
    rax = t252;

    // 0x14014ffb1: or rax, r9
    rax = t253;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t254;

    // 0x14014ffc9: neg rcx
    rcx = t255;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t256;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t257;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t258;

    // 0x14014fff8: imul rdx, rbx
    rdx = t259;

    // 0x140150003: sub r9, rdx
    r9 = t260;

    // 0x140150006: mov rdx, rax
    rdx = v9264;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046fd38: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fdb46c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fdb47d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140edbd03: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140edbd1e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x140edbd44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5d1bda4ad79bade9;

    // 0x140edbd5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5d1bda4ad79badea;

    // 0x140edbd61: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2851;

    // 0x140edbd97: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x6f;
    *(uint8_t*)0x7fff001fed4e = 0x9f;
    *(uint8_t*)0x7fff001fed4d = 0x87;
    *(uint8_t*)0x7fff001fed4c = 0xa4;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0xee;
    *(uint8_t*)0x7fff001fed49 = 0x5c;
    *(uint64_t*)0x7fff001fed48 = v2894;

    // 0x140edbdc0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t345;
    *(uint8_t*)0x7fff001fed36 = t346;
    *(uint8_t*)0x7fff001fed35 = t347;
    *(uint8_t*)0x7fff001fed34 = t348;
    *(uint8_t*)0x7fff001fed33 = t349;
    *(uint8_t*)0x7fff001fed32 = t350;
    *(uint8_t*)0x7fff001fed31 = t351;
    *(uint64_t*)0x7fff001fed30 = v2934;

    // 0x140edbde3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x27aeaa737dba5610;

    // 0x140edbdec: mov dword ptr [rbp - 0x1c], ebx
    *(uint32_t*)0x7fff001fee14 = 0x1;

    // 0x140edbdf3: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v2998;

    // 0x140edbdff: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t352;
    *(uint8_t*)0x7fff001fed5e = t353;
    *(uint8_t*)0x7fff001fed5d = t354;
    *(uint8_t*)0x7fff001fed5c = t355;
    *(uint8_t*)0x7fff001fed5b = t356;
    *(uint8_t*)0x7fff001fed5a = t357;
    *(uint8_t*)0x7fff001fed59 = t358;
    *(uint64_t*)0x7fff001fed58 = v3011;

    // 0x140edbe0b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t359;
    *(uint8_t*)0x7fff001fedbe = t360;
    *(uint8_t*)0x7fff001fedbd = t361;
    *(uint8_t*)0x7fff001fedbc = t362;
    *(uint8_t*)0x7fff001fedbb = t363;
    *(uint8_t*)0x7fff001fedba = t364;
    *(uint8_t*)0x7fff001fedb9 = t365;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x140edbe14: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x140edbe23: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t366;
    *(uint8_t*)0x7fff001fedae = t367;
    *(uint8_t*)0x7fff001fedad = t368;
    *(uint8_t*)0x7fff001fedac = t369;
    *(uint8_t*)0x7fff001fedab = t370;
    *(uint8_t*)0x7fff001fedaa = t371;
    *(uint8_t*)0x7fff001feda9 = t372;
    *(uint64_t*)0x7fff001feda8 = v3050;

    // 0x140edbe32: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3063;

    // 0x140edbe46: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t373;
    *(uint8_t*)0x7fff001fed56 = t374;
    *(uint8_t*)0x7fff001fed55 = t375;
    *(uint8_t*)0x7fff001fed54 = t376;
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint64_t*)0x7fff001fed50 = v3078;

    // 0x140edbe55: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3091;

    // 0x140edbe64: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3104;

    // 0x140edbe73: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t380;
    *(uint8_t*)0x7fff001fed2e = t381;
    *(uint8_t*)0x7fff001fed2d = t382;
    *(uint8_t*)0x7fff001fed2c = t383;
    *(uint8_t*)0x7fff001fed2b = t384;
    *(uint8_t*)0x7fff001fed2a = t385;
    *(uint8_t*)0x7fff001fed29 = t386;
    *(uint64_t*)0x7fff001fed28 = v3117;

    // 0x140edbe7e: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001fed10 = v2953;

    // 0x140edbeb6: cmp r15, r8
    *(bytes<0>*)<sym> = 0x12e64cb3adbd9d50;

    // 0x140edbec0: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3205;

    // 0x140edbf29: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t387;
    *(uint8_t*)0x7fff001fed66 = t388;
    *(uint8_t*)0x7fff001fed65 = t389;
    *(uint8_t*)0x7fff001fed64 = t390;
    *(uint8_t*)0x7fff001fed63 = t391;
    *(uint8_t*)0x7fff001fed62 = t392;
    *(uint8_t*)0x7fff001fed61 = t393;
    *(uint64_t*)0x7fff001fed60 = v3076;

    // 0x140edbf3e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3285;

    // 0x140edbf52: cmp rdi, 0x74
    *(bytes<0>*)<sym> = 0x0;

    // 0x140edbf62: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3405;

    // 0x140edbf8d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t394;
    *(uint8_t*)0x7fff001fee1e = t395;
    *(uint8_t*)0x7fff001fee1d = t396;
    *(uint8_t*)0x7fff001fee1c = t397;
    *(uint8_t*)0x7fff001fee1b = t398;
    *(uint8_t*)0x7fff001fee1a = t399;
    *(uint8_t*)0x7fff001fee19 = t400;
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x140edbfa2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3500;

    // 0x140edbfa6: cmp rdx, 0x64
    *(bytes<0>*)<sym> = 0x0;

    // 0x140edbfb4: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3538;

    // 0x140edbfc2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3566;

    // 0x140edbfe6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3608;

    // 0x140edc00b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3646;

    // 0x140edc040: mov ecx, edx
    *(bytes<0>*)<sym> = t401;

    // 0x140edc06f: mov ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x140edc0ae: mov ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x140edc0ed: mov ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x140edc112: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3959;

    // 0x140edc142: mov ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x140edc15d: cmp r13, rax
    *(bytes<0>*)<sym> = t406;

    // 0x140edc1a3: and r9d, edi
    *(bytes<0>*)<sym> = t407;

    // 0x140edc1a6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v4140;

    // 0x140edc1fd: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4249;

    // 0x140edc2a6: mov dword ptr [rdx + rcx], r11d
    *(uint32_t*)0x7fff001fed10 = 0xd9ef4c7a;

    // 0x140edc2c4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x61af9da8bd36883a;

    // 0x140edc2dc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4489;

    // 0x140edc34f: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x140edc38b: mov ecx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140edc3ca: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140edc3f0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140edc407: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4864;

    // 0x140edc43c: mov ecx, edx
    *(bytes<0>*)<sym> = t418;

    // 0x140edc45c: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x70;
    *(uint8_t*)0x7fff001fed16 = 0x60;
    *(uint8_t*)0x7fff001fed15 = 0x68;
    *(uint8_t*)0x7fff001fed14 = 0x26;
    *(uint8_t*)0x7fff001fed13 = 0xd9;
    *(uint8_t*)0x7fff001fed12 = 0xef;
    *(uint8_t*)0x7fff001fed11 = 0x4c;
    *(uint128_t*)0x7fff001fed10 = 0x70606826d9ef4c7a;

    // 0x140edc478: cmp r11, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x140edc483: movzx ecx, sil
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x140edc487: and edx, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x140edc489: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v5010;

    // 0x140edc4b0: mov ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x140edc4bf: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v5084;

    // 0x140edc4cc: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v4671;

    // 0x140edc4d6: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v4877;

    // 0x140edc502: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x99;
    *(uint8_t*)0x7fff001fed7e = 0x63;
    *(uint8_t*)0x7fff001fed7d = 0xa1;
    *(uint8_t*)0x7fff001fed7c = 0x25;
    *(uint8_t*)0x7fff001fed7b = 0x42;
    *(uint8_t*)0x7fff001fed7a = 0x23;
    *(uint8_t*)0x7fff001fed79 = 0x7f;
    *(uint64_t*)0x7fff001fed78 = v4832;

    // 0x140edc592: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x140edc5a7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfbbff5d880294732;

    // 0x140edc5ea: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v5419;

    // 0x140edc604: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdfd141032b880a93;

    // 0x140edc60d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5467;

    // 0x140edc641: mov edi, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x140edc659: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x504177486d73e9a;

    // 0x140edc661: mov dword ptr [rbp - 0x6c], edx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140edc6e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v5736;

    // 0x140edc6fe: mov eax, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x140edc715: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t461;
    *(uint8_t*)0x7fff001fedd6 = t462;
    *(uint8_t*)0x7fff001fedd5 = t463;
    *(uint8_t*)0x7fff001fedd4 = t464;
    *(uint8_t*)0x7fff001fedd3 = t465;
    *(uint8_t*)0x7fff001fedd2 = t466;
    *(uint8_t*)0x7fff001fedd1 = t467;
    *(uint64_t*)0x7fff001fedd0 = v5815;

    // 0x140edc723: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5844;

    // 0x140edc7c0: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t468;
    *(uint8_t*)0x7fff001fee46 = t469;
    *(uint8_t*)0x7fff001fee45 = t470;
    *(uint8_t*)0x7fff001fee44 = t471;
    *(uint8_t*)0x7fff001fee43 = t472;
    *(uint8_t*)0x7fff001fee42 = t473;
    *(uint8_t*)0x7fff001fee41 = t474;
    *(uint64_t*)0x7fff001fee40 = v6041;

    // 0x140edc7c3: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t475;
    *(uint8_t*)0x7fff001fee4e = t476;
    *(uint8_t*)0x7fff001fee4d = t477;
    *(uint8_t*)0x7fff001fee4c = t478;
    *(uint8_t*)0x7fff001fee4b = t479;
    *(uint8_t*)0x7fff001fee4a = t480;
    *(uint8_t*)0x7fff001fee49 = t481;
    *(uint64_t*)0x7fff001fee48 = v6031;

    // 0x140edc817: mov qword ptr [rbx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t482;
    *(uint8_t*)0x7fff001fee76 = t483;
    *(uint8_t*)0x7fff001fee75 = t484;
    *(uint8_t*)0x7fff001fee74 = t485;
    *(uint8_t*)0x7fff001fee73 = t486;
    *(uint8_t*)0x7fff001fee72 = t487;
    *(uint8_t*)0x7fff001fee71 = t488;
    *(uint64_t*)0x7fff001fee70 = v6160;

    // 0x140edc833: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t489;
    *(uint8_t*)0x7fff001fef2e = t490;
    *(uint8_t*)0x7fff001fef2d = t491;
    *(uint8_t*)0x7fff001fef2c = t492;
    *(uint8_t*)0x7fff001fef2b = t493;
    *(uint8_t*)0x7fff001fef2a = t494;
    *(uint8_t*)0x7fff001fef29 = t495;
    *(uint64_t*)0x7fff001fef28 = v6204;

    // 0x140edc83a: mov qword ptr [rbx + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5877;

    // 0x140edc892: or r10d, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x140edc8b2: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t497;
    *(uint8_t*)0x7fff001fefa6 = t498;
    *(uint8_t*)0x7fff001fefa5 = t499;
    *(uint8_t*)0x7fff001fefa4 = t500;
    *(uint8_t*)0x7fff001fefa3 = t501;
    *(uint8_t*)0x7fff001fefa2 = t502;
    *(uint8_t*)0x7fff001fefa1 = t503;
    *(uint64_t*)0x7fff001fefa0 = v6368;

    // 0x140edc8b9: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t504;
    *(uint8_t*)0x7fff001fefae = t505;
    *(uint8_t*)0x7fff001fefad = t506;
    *(uint8_t*)0x7fff001fefac = t507;
    *(uint8_t*)0x7fff001fefab = t508;
    *(uint8_t*)0x7fff001fefaa = t509;
    *(uint8_t*)0x7fff001fefa9 = t510;
    *(uint64_t*)0x7fff001fefa8 = v6376;

    // 0x140edc8fd: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v6482;

    // 0x140edc933: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v6528;

    // 0x140edc997: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t525;
    *(uint8_t*)0x7fff001fefe6 = t526;
    *(uint8_t*)0x7fff001fefe5 = t527;
    *(uint8_t*)0x7fff001fefe4 = t528;
    *(uint8_t*)0x7fff001fefe3 = t529;
    *(uint8_t*)0x7fff001fefe2 = t530;
    *(uint8_t*)0x7fff001fefe1 = t531;
    *(uint64_t*)0x7fff001fefe0 = v6627;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t532;

    // 0x1403bdea4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x1403bdea8;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t533;
    *(uint8_t*)0x7fff001fee3e = t534;
    *(uint8_t*)0x7fff001fee3d = t535;
    *(uint8_t*)0x7fff001fee3c = t536;
    *(uint8_t*)0x7fff001fee3b = t537;
    *(uint8_t*)0x7fff001fee3a = t538;
    *(uint8_t*)0x7fff001fee39 = t539;
    *(uint64_t*)0x7fff001fee38 = v6840;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t540;
    *(uint8_t*)0x7fff001fee66 = t541;
    *(uint8_t*)0x7fff001fee65 = t542;
    *(uint8_t*)0x7fff001fee64 = t543;
    *(uint8_t*)0x7fff001fee63 = t544;
    *(uint8_t*)0x7fff001fee62 = t545;
    *(uint8_t*)0x7fff001fee61 = t546;
    *(uint64_t*)0x7fff001fee60 = v6846;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6850;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t547;
    *(uint8_t*)0x7fff001fee86 = t548;
    *(uint8_t*)0x7fff001fee85 = t549;
    *(uint8_t*)0x7fff001fee84 = t550;
    *(uint8_t*)0x7fff001fee83 = t551;
    *(uint8_t*)0x7fff001fee82 = t552;
    *(uint8_t*)0x7fff001fee81 = t553;
    *(uint64_t*)0x7fff001fee80 = v6852;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v6860;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v6872;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7127;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v7141;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7175;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v7188;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t561;
    *(uint8_t*)0x7fff001fee1e = t562;
    *(uint8_t*)0x7fff001fee1d = t563;
    *(uint8_t*)0x7fff001fee1c = t564;
    *(uint8_t*)0x7fff001fee1b = t565;
    *(uint8_t*)0x7fff001fee1a = t566;
    *(uint8_t*)0x7fff001fee19 = t567;
    *(uint64_t*)0x7fff001fee18 = v6890;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7250;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t568;
    *(uint8_t*)0x7fff001fef1e = t569;
    *(uint8_t*)0x7fff001fef1d = t570;
    *(uint8_t*)0x7fff001fef1c = t571;
    *(uint8_t*)0x7fff001fef1b = t572;
    *(uint8_t*)0x7fff001fef1a = t573;
    *(uint8_t*)0x7fff001fef19 = t574;
    *(uint64_t*)0x7fff001fef18 = v6870;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v7266;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v6874;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v6876;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6878;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t589;
    *(uint8_t*)0x7fff001fef56 = t590;
    *(uint8_t*)0x7fff001fef55 = t591;
    *(uint8_t*)0x7fff001fef54 = t592;
    *(uint8_t*)0x7fff001fef53 = t593;
    *(uint8_t*)0x7fff001fef52 = t594;
    *(uint8_t*)0x7fff001fef51 = t595;
    *(uint64_t*)0x7fff001fef50 = v6882;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6884;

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
    *(uint8_t*)0x7fff001fef87 = t596;
    *(uint8_t*)0x7fff001fef86 = t597;
    *(uint8_t*)0x7fff001fef85 = t598;
    *(uint8_t*)0x7fff001fef84 = t599;
    *(uint8_t*)0x7fff001fef83 = t600;
    *(uint8_t*)0x7fff001fef82 = t601;
    *(uint8_t*)0x7fff001fef81 = t602;
    *(uint64_t*)0x7fff001fef80 = v7263;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t603;
    *(uint8_t*)0x7fff001fef8e = t604;
    *(uint8_t*)0x7fff001fef8d = t605;
    *(uint8_t*)0x7fff001fef8c = t606;
    *(uint8_t*)0x7fff001fef8b = t607;
    *(uint8_t*)0x7fff001fef8a = t608;
    *(uint8_t*)0x7fff001fef89 = t609;
    *(uint64_t*)0x7fff001fef88 = v6892;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v6396;
    *(uint8_t*)0x7fff001fef9e = v6397;
    *(uint8_t*)0x7fff001fef9d = v6398;
    *(uint8_t*)0x7fff001fef9c = v6399;
    *(uint8_t*)0x7fff001fef9b = v6400;
    *(uint8_t*)0x7fff001fef9a = v6401;
    *(uint8_t*)0x7fff001fef99 = v6402;
    *(uint8_t*)0x7fff001fef97 = v6385;
    *(uint8_t*)0x7fff001fef96 = v6386;
    *(uint8_t*)0x7fff001fef95 = v6387;
    *(uint8_t*)0x7fff001fef94 = v6388;
    *(uint8_t*)0x7fff001fef93 = v6389;
    *(uint8_t*)0x7fff001fef92 = v6390;
    *(uint8_t*)0x7fff001fef91 = v6391;
    *(uint128_t*)0x7fff001fef90 = v6894;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t610;
    *(uint8_t*)0x7fff001fefa6 = t611;
    *(uint8_t*)0x7fff001fefa5 = t612;
    *(uint8_t*)0x7fff001fefa4 = t613;
    *(uint8_t*)0x7fff001fefa3 = t614;
    *(uint8_t*)0x7fff001fefa2 = t615;
    *(uint8_t*)0x7fff001fefa1 = t616;
    *(uint64_t*)0x7fff001fefa0 = v6897;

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
    *(uint64_t*)0x7fff001fefd0 = v7566;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7588;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t617;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6954;
    *(uint8_t*)0x7fff001fedde = v6955;
    *(uint8_t*)0x7fff001feddd = v6956;
    *(uint8_t*)0x7fff001feddc = v6957;
    *(uint8_t*)0x7fff001feddb = v6958;
    *(uint8_t*)0x7fff001fedda = v6959;
    *(uint8_t*)0x7fff001fedd9 = v6960;
    *(uint8_t*)0x7fff001fedd7 = v6935;
    *(uint8_t*)0x7fff001fedd6 = v6936;
    *(uint8_t*)0x7fff001fedd5 = v6937;
    *(uint8_t*)0x7fff001fedd4 = v6938;
    *(uint8_t*)0x7fff001fedd3 = v6939;
    *(uint8_t*)0x7fff001fedd2 = v6940;
    *(uint8_t*)0x7fff001fedd1 = v6941;
    *(uint128_t*)0x7fff001fedd0 = v7621;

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
    *(bytes<0>*)<sym> = t618;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v6984;
    *(uint8_t*)0x7fff001fedfe = v6985;
    *(uint8_t*)0x7fff001fedfd = v6986;
    *(uint8_t*)0x7fff001fedfc = v6987;
    *(uint8_t*)0x7fff001fedfb = v6988;
    *(uint8_t*)0x7fff001fedfa = v6989;
    *(uint8_t*)0x7fff001fedf9 = v6990;
    *(uint8_t*)0x7fff001fedf7 = v6965;
    *(uint8_t*)0x7fff001fedf6 = v6966;
    *(uint8_t*)0x7fff001fedf5 = v6967;
    *(uint8_t*)0x7fff001fedf4 = v6968;
    *(uint8_t*)0x7fff001fedf3 = v6969;
    *(uint8_t*)0x7fff001fedf2 = v6970;
    *(uint8_t*)0x7fff001fedf1 = v6971;
    *(uint128_t*)0x7fff001fedf0 = v7698;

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
    *(bytes<0>*)<sym> = t619;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7025;
    *(uint8_t*)0x7fff001fee1e = v7026;
    *(uint8_t*)0x7fff001fee1d = v7027;
    *(uint8_t*)0x7fff001fee1c = v7028;
    *(uint8_t*)0x7fff001fee1b = v7029;
    *(uint8_t*)0x7fff001fee1a = v7030;
    *(uint8_t*)0x7fff001fee19 = v7031;
    *(uint8_t*)0x7fff001fee17 = v7014;
    *(uint8_t*)0x7fff001fee16 = v7015;
    *(uint8_t*)0x7fff001fee15 = v7016;
    *(uint8_t*)0x7fff001fee14 = v7017;
    *(uint8_t*)0x7fff001fee13 = v7018;
    *(uint8_t*)0x7fff001fee12 = v7019;
    *(uint8_t*)0x7fff001fee11 = v7020;
    *(uint128_t*)0x7fff001fee10 = v7775;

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
    *(bytes<0>*)<sym> = t620;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v7131;
    *(uint8_t*)0x7fff001fee5e = v7132;
    *(uint8_t*)0x7fff001fee5d = v7133;
    *(uint8_t*)0x7fff001fee5c = v7134;
    *(uint8_t*)0x7fff001fee5b = v7135;
    *(uint8_t*)0x7fff001fee5a = v7136;
    *(uint8_t*)0x7fff001fee59 = v7137;
    *(uint8_t*)0x7fff001fee58 = v7138;
    *(uint8_t*)0x7fff001fee57 = v7093;
    *(uint8_t*)0x7fff001fee56 = v7094;
    *(uint8_t*)0x7fff001fee55 = v7095;
    *(uint8_t*)0x7fff001fee54 = v7096;
    *(uint8_t*)0x7fff001fee53 = v7097;
    *(uint8_t*)0x7fff001fee52 = v7098;
    *(uint8_t*)0x7fff001fee51 = v7099;
    *(uint128_t*)0x7fff001fee50 = v7928;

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
    *(bytes<0>*)<sym> = t621;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7321;
    *(uint8_t*)0x7fff001feebe = v7322;
    *(uint8_t*)0x7fff001feebd = v7323;
    *(uint8_t*)0x7fff001feebc = v7324;
    *(uint8_t*)0x7fff001feebb = v7325;
    *(uint8_t*)0x7fff001feeba = v7326;
    *(uint8_t*)0x7fff001feeb9 = v7327;
    *(uint8_t*)0x7fff001feeb7 = v7310;
    *(uint8_t*)0x7fff001feeb6 = v7311;
    *(uint8_t*)0x7fff001feeb5 = v7312;
    *(uint8_t*)0x7fff001feeb4 = v7313;
    *(uint8_t*)0x7fff001feeb3 = v7314;
    *(uint8_t*)0x7fff001feeb2 = v7315;
    *(uint8_t*)0x7fff001feeb1 = v7316;
    *(uint128_t*)0x7fff001feeb0 = v8157;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t622;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v7343;
    *(uint8_t*)0x7fff001feece = v7344;
    *(uint8_t*)0x7fff001feecd = v7345;
    *(uint8_t*)0x7fff001feecc = v7346;
    *(uint8_t*)0x7fff001feecb = v7347;
    *(uint8_t*)0x7fff001feeca = v7348;
    *(uint8_t*)0x7fff001feec9 = v7349;
    *(uint8_t*)0x7fff001feec7 = v7332;
    *(uint8_t*)0x7fff001feec6 = v7333;
    *(uint8_t*)0x7fff001feec5 = v7334;
    *(uint8_t*)0x7fff001feec4 = v7335;
    *(uint8_t*)0x7fff001feec3 = v7336;
    *(uint8_t*)0x7fff001feec2 = v7337;
    *(uint8_t*)0x7fff001feec1 = v7338;
    *(uint128_t*)0x7fff001feec0 = v8196;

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
    *(bytes<0>*)<sym> = t623;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7384;
    *(uint8_t*)0x7fff001feeee = v7385;
    *(uint8_t*)0x7fff001feeed = v7386;
    *(uint8_t*)0x7fff001feeec = v7387;
    *(uint8_t*)0x7fff001feeeb = v7388;
    *(uint8_t*)0x7fff001feeea = v7389;
    *(uint8_t*)0x7fff001feee9 = v7390;
    *(uint8_t*)0x7fff001feee7 = v7365;
    *(uint8_t*)0x7fff001feee6 = v7366;
    *(uint8_t*)0x7fff001feee5 = v7367;
    *(uint8_t*)0x7fff001feee4 = v7368;
    *(uint8_t*)0x7fff001feee3 = v7369;
    *(uint8_t*)0x7fff001feee2 = v7370;
    *(uint8_t*)0x7fff001feee1 = v7371;
    *(uint128_t*)0x7fff001feee0 = v8273;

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
    *(bytes<0>*)<sym> = t624;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v7444;
    *(uint8_t*)0x7fff001fef1e = v7445;
    *(uint8_t*)0x7fff001fef1d = v7446;
    *(uint8_t*)0x7fff001fef1c = v7447;
    *(uint8_t*)0x7fff001fef1b = v7448;
    *(uint8_t*)0x7fff001fef1a = v7449;
    *(uint8_t*)0x7fff001fef19 = v7450;
    *(uint8_t*)0x7fff001fef17 = v7425;
    *(uint8_t*)0x7fff001fef16 = v7426;
    *(uint8_t*)0x7fff001fef15 = v7427;
    *(uint8_t*)0x7fff001fef14 = v7428;
    *(uint8_t*)0x7fff001fef13 = v7429;
    *(uint8_t*)0x7fff001fef12 = v7430;
    *(uint8_t*)0x7fff001fef11 = v7431;
    *(uint128_t*)0x7fff001fef10 = v8388;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t625;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v7474;
    *(uint8_t*)0x7fff001fef2e = v7475;
    *(uint8_t*)0x7fff001fef2d = v7476;
    *(uint8_t*)0x7fff001fef2c = v7477;
    *(uint8_t*)0x7fff001fef2b = v7478;
    *(uint8_t*)0x7fff001fef2a = v7479;
    *(uint8_t*)0x7fff001fef29 = v7480;
    *(uint8_t*)0x7fff001fef27 = v7455;
    *(uint8_t*)0x7fff001fef26 = v7456;
    *(uint8_t*)0x7fff001fef25 = v7457;
    *(uint8_t*)0x7fff001fef24 = v7458;
    *(uint8_t*)0x7fff001fef23 = v7459;
    *(uint8_t*)0x7fff001fef22 = v7460;
    *(uint8_t*)0x7fff001fef21 = v7461;
    *(uint128_t*)0x7fff001fef20 = v8427;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t626;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v7485;
    *(uint8_t*)0x7fff001fef3e = v7486;
    *(uint8_t*)0x7fff001fef3d = v7487;
    *(uint8_t*)0x7fff001fef3c = v7488;
    *(uint8_t*)0x7fff001fef3b = v7489;
    *(uint8_t*)0x7fff001fef3a = v7490;
    *(uint8_t*)0x7fff001fef39 = v7491;
    *(uint8_t*)0x7fff001fef37 = v7466;
    *(uint8_t*)0x7fff001fef36 = v7467;
    *(uint8_t*)0x7fff001fef35 = v7468;
    *(uint8_t*)0x7fff001fef34 = v7469;
    *(uint8_t*)0x7fff001fef33 = v7470;
    *(uint8_t*)0x7fff001fef32 = v7471;
    *(uint8_t*)0x7fff001fef31 = v7472;
    *(uint128_t*)0x7fff001fef30 = v8466;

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
    *(uint8_t*)0x7fff001fedc7 = t589;
    *(uint8_t*)0x7fff001fedc6 = t590;
    *(uint8_t*)0x7fff001fedc5 = t591;
    *(uint8_t*)0x7fff001fedc4 = t592;
    *(uint8_t*)0x7fff001fedc3 = t593;
    *(uint8_t*)0x7fff001fedc2 = t594;
    *(uint8_t*)0x7fff001fedc1 = t595;
    *(uint64_t*)0x7fff001fedc0 = v6882;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t627;
    *(uint8_t*)0x7fff001fedae = t628;
    *(uint8_t*)0x7fff001fedad = t629;
    *(uint8_t*)0x7fff001fedac = t630;
    *(uint8_t*)0x7fff001fedab = t631;
    *(uint8_t*)0x7fff001fedaa = t632;
    *(uint8_t*)0x7fff001feda9 = t633;
    *(uint64_t*)0x7fff001feda8 = v8622;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t634;
    *(uint8_t*)0x7fff001feda6 = t635;
    *(uint8_t*)0x7fff001feda5 = t636;
    *(uint8_t*)0x7fff001feda4 = t637;
    *(uint8_t*)0x7fff001feda3 = t638;
    *(uint8_t*)0x7fff001feda2 = t639;
    *(uint8_t*)0x7fff001feda1 = t640;
    *(uint64_t*)0x7fff001feda0 = v8637;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t641;
    *(uint8_t*)0x7fff001fed9e = t642;
    *(uint8_t*)0x7fff001fed9d = t643;
    *(uint8_t*)0x7fff001fed9c = t644;
    *(uint8_t*)0x7fff001fed9b = t645;
    *(uint8_t*)0x7fff001fed9a = t646;
    *(uint8_t*)0x7fff001fed99 = t647;
    *(uint64_t*)0x7fff001fed98 = v8650;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t648;
    *(uint8_t*)0x7fff001fed96 = t649;
    *(uint8_t*)0x7fff001fed95 = t650;
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint8_t*)0x7fff001fed93 = t652;
    *(uint8_t*)0x7fff001fed92 = t653;
    *(uint8_t*)0x7fff001fed91 = t654;
    *(uint64_t*)0x7fff001fed90 = v8667;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v8637;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v8650;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t655;
    *(uint8_t*)0x7fff001fefe6 = t656;
    *(uint8_t*)0x7fff001fefe5 = t657;
    *(uint8_t*)0x7fff001fefe4 = t658;
    *(uint8_t*)0x7fff001fefe3 = t659;
    *(uint8_t*)0x7fff001fefe2 = t660;
    *(uint8_t*)0x7fff001fefe1 = t661;
    *(uint64_t*)0x7fff001fefe0 = v8682;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v8680;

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
    *(bytes<0>*)<sym> = v8684;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8754;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t669;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t670;
    *(uint8_t*)0x7fff001fedb6 = t671;
    *(uint8_t*)0x7fff001fedb5 = t672;
    *(uint8_t*)0x7fff001fedb4 = t673;
    *(uint8_t*)0x7fff001fedb3 = t674;
    *(uint8_t*)0x7fff001fedb2 = t675;
    *(uint8_t*)0x7fff001fedb1 = t676;
    *(uint64_t*)0x7fff001fedb0 = v8810;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t669;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t669;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t669;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v8900;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v8885;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t684;
    *(uint8_t*)0x7fff001fedfe = t685;
    *(uint8_t*)0x7fff001fedfd = t686;
    *(uint8_t*)0x7fff001fedfc = t687;
    *(uint8_t*)0x7fff001fedfb = t688;
    *(uint8_t*)0x7fff001fedfa = t689;
    *(uint8_t*)0x7fff001fedf9 = t690;
    *(uint64_t*)0x7fff001fedf8 = v8863;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t691;
    *(uint8_t*)0x7fff001fee1e = t692;
    *(uint8_t*)0x7fff001fee1d = t693;
    *(uint8_t*)0x7fff001fee1c = t694;
    *(uint8_t*)0x7fff001fee1b = t695;
    *(uint8_t*)0x7fff001fee1a = t696;
    *(uint8_t*)0x7fff001fee19 = t697;
    *(uint64_t*)0x7fff001fee18 = v8865;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t698;
    *(uint8_t*)0x7fff001fee56 = t699;
    *(uint8_t*)0x7fff001fee55 = t700;
    *(uint8_t*)0x7fff001fee54 = t701;
    *(uint8_t*)0x7fff001fee53 = t702;
    *(uint8_t*)0x7fff001fee52 = t703;
    *(uint8_t*)0x7fff001fee51 = t704;
    *(uint64_t*)0x7fff001fee50 = v8867;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v8963;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t705;
    *(uint8_t*)0x7fff001feeb6 = t706;
    *(uint8_t*)0x7fff001feeb5 = t707;
    *(uint8_t*)0x7fff001feeb4 = t708;
    *(uint8_t*)0x7fff001feeb3 = t709;
    *(uint8_t*)0x7fff001feeb2 = t710;
    *(uint8_t*)0x7fff001feeb1 = t711;
    *(uint64_t*)0x7fff001feeb0 = v8869;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t712;
    *(uint8_t*)0x7fff001feebe = t713;
    *(uint8_t*)0x7fff001feebd = t714;
    *(uint8_t*)0x7fff001feebc = t715;
    *(uint8_t*)0x7fff001feebb = t716;
    *(uint8_t*)0x7fff001feeba = t717;
    *(uint8_t*)0x7fff001feeb9 = t718;
    *(uint64_t*)0x7fff001feeb8 = v8804;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t719;
    *(uint8_t*)0x7fff001fef1e = t720;
    *(uint8_t*)0x7fff001fef1d = t721;
    *(uint8_t*)0x7fff001fef1c = t722;
    *(uint8_t*)0x7fff001fef1b = t723;
    *(uint8_t*)0x7fff001fef1a = t724;
    *(uint8_t*)0x7fff001fef19 = t725;
    *(uint64_t*)0x7fff001fef18 = v8835;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t726;
    *(uint8_t*)0x7fff001fef26 = t727;
    *(uint8_t*)0x7fff001fef25 = t728;
    *(uint8_t*)0x7fff001fef24 = t729;
    *(uint8_t*)0x7fff001fef23 = t730;
    *(uint8_t*)0x7fff001fef22 = t731;
    *(uint8_t*)0x7fff001fef21 = t732;
    *(uint64_t*)0x7fff001fef20 = v8839;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v8843;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t740;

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
    *(uint8_t*)0x7fff001fef87 = t741;
    *(uint8_t*)0x7fff001fef86 = t742;
    *(uint8_t*)0x7fff001fef85 = t743;
    *(uint8_t*)0x7fff001fef84 = t744;
    *(uint8_t*)0x7fff001fef83 = t745;
    *(uint8_t*)0x7fff001fef82 = t746;
    *(uint8_t*)0x7fff001fef81 = t747;
    *(uint64_t*)0x7fff001fef80 = v9077;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t748;
    *(uint8_t*)0x7fff001fef7e = t749;
    *(uint8_t*)0x7fff001fef7d = t750;
    *(uint8_t*)0x7fff001fef7c = t751;
    *(uint8_t*)0x7fff001fef7b = t752;
    *(uint8_t*)0x7fff001fef7a = t753;
    *(uint8_t*)0x7fff001fef79 = t754;
    *(uint64_t*)0x7fff001fef78 = v9085;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t755;
    *(uint8_t*)0x7fff001fef76 = t756;
    *(uint8_t*)0x7fff001fef75 = t757;
    *(uint8_t*)0x7fff001fef74 = t758;
    *(uint8_t*)0x7fff001fef73 = t759;
    *(uint8_t*)0x7fff001fef72 = t760;
    *(uint8_t*)0x7fff001fef71 = t761;
    *(uint64_t*)0x7fff001fef70 = v9117;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t762;
    *(uint8_t*)0x7fff001fef6e = t763;
    *(uint8_t*)0x7fff001fef6d = t764;
    *(uint8_t*)0x7fff001fef6c = t765;
    *(uint8_t*)0x7fff001fef6b = t766;
    *(uint8_t*)0x7fff001fef6a = t767;
    *(uint8_t*)0x7fff001fef69 = t768;
    *(uint64_t*)0x7fff001fef68 = v9115;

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
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xa58138fe62a09ee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xa58138fe62a09ee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xa58138fe62a09ee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xa58138fe62a09eea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xa58138fe62a09eec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xa58138fe62a09eee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xa58138fe62a09ef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xa58138fe62a09ef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xa58138fe62a09ef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xa58138fe62a09ef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xa58138fe62a09ef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xa58138fe62a09efa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xa58138fe62a09efc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xa58138fe62a09efe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xa58138fe62a09f00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xa58138fe62a09f02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xa58138fe62a09f04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xa58138fe62a09f06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xa58138fe62a09f08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xa58138fe62a09f0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xa58138fe62a09f0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xa58138fe62a09f0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xa58138fe62a09f10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xa58138fe62a09f12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xa58138fe62a09f14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xa58138fe62a09f16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xa58138fe62a09f18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xa58138fe62a09f1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xa58138fe62a09f1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xa58138fe62a09f1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xa58138fe62a09f20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xa58138fe62a09f22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xa58138fe62a09f24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xa58138fe62a09f26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xa58138fe62a09f28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa58138fe62a09f2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xa58138fe62a09f2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xa58138fe62a09f2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa58138fe62a09f30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xa58138fe62a09f32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xa58138fe62a09f34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xa58138fe62a09f36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;
```
