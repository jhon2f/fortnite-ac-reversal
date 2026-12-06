# Devirtualized pseudocode — chain bdll_1803e2789

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2789` |
| seed | `0x7e178f208bb1191a` |
| insns_emulated | `2164` |
| expected_insns | `2103` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18039d2b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1880 |
| raw mem_writes | 2305 |
| stmts after lifting | 4185 |
| constant-only writes before fold | 2478 |
| constant-only writes after fold  | 2478 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 1683 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff110
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x28 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x24)
    t5 = zext<?>(v2833)
    t6 = (v2834 << 0x24)
    t7 = (v2842 | v2809)
    t8 = (v2905 - v2849)
    t9 = (v2915 + v2849)
   t10 = zext<?>(v2988)
   t11 = zext<?>(v2991)
   t12 = (v2999 >> 0x18)
   t13 = concat(0x0, ((v3019 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3027)
   t15 = (v3036 << 0x18)
   t16 = (v2992 | v3038)
   t17 = (v3052 >> 0x30)
   t18 = concat(0x0, ((v3073 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3077)
   t20 = zext<?>(v3085)
   t21 = (v3086 << 0x30)
   t22 = (v3101 & v3045)
   t23 = (v3103 - v2940)
   t24 = (v3110 + v3094)
   t25 = (v3220 ^ v3218)
   t26 = (v3222 * v3218)
   t27 = (v3233 >> 0x3c)
   t28 = (v3242 >> 0x20)
   t29 = (v3244 >> (zext<64>(extract<7:0>(v3235)) & 0x3f))
   t30 = (v3251 ^ v3229)
   t31 = (v3258 * v3218)
   t32 = (v3271 ^ v3269)
   t33 = (v3273 * v3269)
   t34 = (v3284 >> 0x3c)
   t35 = (v3293 >> 0x20)
   t36 = (v3295 >> (zext<64>(extract<7:0>(v3286)) & 0x3f))
   t37 = (v3302 ^ v3280)
   t38 = (v3309 * v3269)
   t39 = (v3316 ^ v3265)
   t40 = (v3327 ^ v3320)
   t41 = (v3338 ^ v3336)
   t42 = (v3340 * v3336)
   t43 = (v3351 >> 0x3c)
   t44 = (v3360 >> 0x20)
   t45 = (v3362 >> (zext<64>(extract<7:0>(v3353)) & 0x3f))
   t46 = (v3369 ^ v3347)
   t47 = (v3376 * v3336)
   t48 = (v3383 ^ v3265)
   t49 = (v3405 ^ v3387)
   t50 = (v3425 - v3118)
   t51 = (v3427 - v3143)
   t52 = (v3407 | v3329)
   t53 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t54 = (v3476 ^ v3474)
   t55 = (v3478 * v3474)
   t56 = (v3489 >> 0x3c)
   t57 = (v3498 >> 0x20)
   t58 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t59 = (v3507 ^ v3485)
   t60 = (v3514 * v3474)
   t61 = (v3521 ^ v3265)
   t62 = concat(0x0, ((v3547 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v3595)
   t64 = (v3854 ^ v3852)
   t65 = (v3856 * v3852)
   t66 = (v3867 >> 0x3c)
   t67 = (v3876 >> 0x20)
   t68 = (v3878 >> (zext<64>(extract<7:0>(v3869)) & 0x3f))
   t69 = (v3885 ^ v3863)
   t70 = (v3912 * v3852)
   t71 = (v3925 ^ v3923)
   t72 = (v3927 * v3923)
   t73 = (v3938 >> 0x3c)
   t74 = (v3947 >> 0x20)
   t75 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t76 = (v3956 ^ v3934)
   t77 = (v3963 * v3923)
   t78 = (v3919 ^ v3970)
   t79 = (v3983 ^ v3981)
   t80 = (v3996 * v3981)
   t81 = (v4007 >> 0x3c)
   t82 = (v4016 >> 0x20)
   t83 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
   t84 = (v4032 ^ v3974)
   t85 = (v4025 ^ v4003)
   t86 = (v4041 * v3981)
   t87 = (v4048 ^ v3970)
   t88 = (v4059 ^ v4052)
   t89 = (v4061 | v4034)
   t90 = (v4077 ^ v4075)
   t91 = (v4079 * v4075)
   t92 = (v4090 >> 0x3c)
   t93 = (v4099 >> 0x20)
   t94 = (v4101 >> (zext<64>(extract<7:0>(v4092)) & 0x3f))
   t95 = (v4108 ^ v4086)
   t96 = (v4115 * v4075)
   t97 = (v4122 ^ v3970)
   t98 = (v4133 ^ v4126)
   t99 = (v4135 | v4068)
  t100 = concat(0x0, ((v4169 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v4175)
  t102 = (v4595 | v4176)
  t103 = (v4602 | v4555)
  t104 = (v4636 * v4618)
  t105 = (v4642 + v4638)
  t106 = (v4644 * v2055)
  t107 = (v4669 + v4671)
  t108 = (v4685 * v4681)
  t109 = (v4687 + v2234)
  t110 = (v4848 ^ v4844)
  t111 = (v4850 * v4844)
  t112 = (v4861 >> 0x3c)
  t113 = (v4870 >> 0x20)
  t114 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
  t115 = (v4879 ^ v4857)
  t116 = (v4903 * v4844)
  t117 = (v4910 ^ v3265)
  t118 = (v4921 + v4914)
  t119 = (v4923 * v4683)
  t120 = (v5017 - v5000)
  t121 = (v5027 + v5000)
  t122 = (v5039 - v5031)
  t123 = (v5049 + v5041)
  t124 = (v5073 ^ v5071)
  t125 = (v5075 * v5071)
  t126 = (v5086 >> 0x3c)
  t127 = (v5095 >> 0x20)
  t128 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t129 = (v5104 ^ v5082)
  t130 = (v5111 * v5071)
  t131 = (v5118 ^ v3970)
  t132 = (v5129 - v5063)
  t133 = (v5122 - v5063)
  t134 = (v5143 - v5139)
  t135 = (v5199 + v5151)
  t136 = (v5201 * v4176)
  t137 = (v5139 + v5227)
  t138 = (v5231 + v5063)
  t139 = (v5241 - v5063)
  t140 = (v5243 - v5139)
  t141 = (v5251 - v5227)
  t142 = (v5267 - v5233)
  t143 = (v5259 - v5277)
  t144 = (v5289 + v5281)
  t145 = (v5233 + v4710)
  t146 = (v5299 + v5277)
  t147 = (v5315 + v5307)
  t148 = zext<?>(v5350)
  t149 = zext<?>(v5353)
  t150 = (v5361 >> 0x16)
  t151 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5387)
  t153 = (v5396 << 0x16)
  t154 = (v5354 | v5398)
  t155 = (v5412 >> 0x2c)
  t156 = concat(0x0, ((v5433 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5437)
  t158 = zext<?>(v5445)
  t159 = (v5454 & v5405)
  t160 = (v5446 << 0x2c)
  t161 = (v5456 | v5463)
  t162 = (v5477 * v5470)
  t163 = (v5483 * v5470)
  t164 = (v5485 + v4846)
  t165 = (v5489 * v4618)
  t166 = (v5497 + v5479)
  t167 = (v5542 * v5544)
  t168 = zext<?>(v5552)
  t169 = zext<?>(v5571)
  t170 = (v5579 + v5546)
  t171 = (v5546 - v5589)
  t172 = (v5601 + v5593)
  t173 = (v5623 + v5615)
  t174 = (v5615 - v5633)
  t175 = (v5645 + v5637)
  t176 = (v5647 * v5655)
  t177 = (v5637 - v5657)
  t178 = (v5680 + v5672)
  t179 = (v5690 - v5692)
  t180 = (v5702 | v5655)
  t181 = (v5708 | v5572)
  t182 = (v5694 * v5715)
  t183 = (v5722 + v5692)
  t184 = (v5749 * v5715)
  t185 = (v5572 | v5655)
  t186 = (v5793 - v5795)
  t187 = (v5784 * v5797)
  t188 = (v5805 + v5795)
  t189 = (v5791 * v5817)
  t190 = -(v5809)
  t191 = (v5825 - v5809)
  t192 = (v5843 - v5839)
  t193 = (v5839 + v5809)
  t194 = (v5589 + v4691)
  t195 = (v6065 + v5633)
  t196 = (v6073 + v5657)
  t197 = (v6081 + v5704)
  t198 = (v6097 + v6089)
  t199 = (v6099 + v5331)
  t200 = (v7451 * v6290)
  t201 = (v8876 + v8868)
  t202 = (v8953 - v8955)
  t203 = concat(extract<63:8>(v8969), 0x1)
  t204 = concat(extract<63:8>(v8969), 0x0)
  t205 = (v8812 + v6152)
  t206 = (v9306 + v9298)
  t207 = (v9361 * v6290)
  t208 = (v9363 + v9367)
  t209 = (v9653 + v8849)
  t210 = (v9724 + v8890)
  t211 = zext<?>(v10168)
  t212 = zext<?>(v10229)
  t213 = zext<?>(v10290)
  t214 = zext<?>(v10441)
  t215 = zext<?>(v10532)
  t216 = (v10585 + v10583)
  t217 = (v10606 + v10583)
  t218 = (v10587 + 0x17fffb669)
  t219 = (v10635 + v10627)
  t220 = (v10675 ^ v10673)
  t221 = (v10684 - v10669)
  t222 = (v10694 - v10677)
  t223 = (v10704 + v10696)
  t224 = concat(0x0, (((~(v10739) & ~(v10743)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, (((~(v10769) & ~(v10773)) == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, ((v10788 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((v10788 == 1) ? 0x1 : 0x0) | (((~(v10739) & ~(v10743)) == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v10817)
  t229 = (v10706 * v10818)
  t230 = (v10677 + v10669)
  t231 = (v10824 + v10820)
  t232 = (v11135 ^ v10673)
  t233 = (v10686 - v11137)
  t234 = (v11152 + v11144)
  t235 = (v11154 * v10818)
  t236 = (v11137 + v10832)
  t237 = (v11166 + v11162)
  t238 = concat(0x0, (((~(v11313) & ~(v11317)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v11614)
  t240 = concat(extract<63:8>(v11615), (extract<7:0>(v10673) ^ 0x1))
  t241 = zext<?>(v11628)
  t242 = zext<?>(v11642)
  t243 = (v11663 * v11643)
  t244 = concat(extract<63:8>(v11643), 0x0)
  t245 = (v11851 - v11858)
  t246 = (v11874 + v11866)
  t247 = zext<?>(v12083)
  t248 = zext<?>(v12086)
  t249 = zext<?>(v12089)
  t250 = zext<?>(v12098)
  t251 = (v12112 - v11888)
  t252 = (v12133 * v12099)
  t253 = concat(extract<63:8>(v12087), 0x0)
  t254 = zext<?>(v12217)
  t255 = (v12328 - v11888)
  t256 = (v12330 - v12135)
  t257 = (v12388 + v12338)
  t258 = concat(extract<63:8>(v12621), (extract<7:0>(v12621) & (((~(v10739) & ~(v10743)) == 1) ? 0x1 : 0x0)))
  t259 = (v12114 - v12135)
  t260 = zext<?>(v12649)
  t261 = (v12640 * v12650)
  t262 = (v12748 - v11888)
  t263 = (v12750 - v12135)
  t264 = (v12766 - v12663)
  t265 = (v12782 + v12774)
  t266 = (v11888 + v11363)
  t267 = (v12792 + v12135)
  t268 = (v12808 + v12663)
  t269 = (v12824 + v12816)
  t270 = (v13070 | v12099)
  t271 = (v13079 | v13045)
  t272 = (v13090 * v13035)
  t273 = (v13097 + v13011)
  t274 = zext<?>(v13122)
  t275 = zext<?>(v13127)
  t276 = concat(extract<63:8>(v13045), ((v11292 == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v13135), (v13121 | ((v11292 == 1) ? 0x1 : 0x0)))
  t278 = concat(extract<63:8>(v13101), 0x1)
  t279 = concat(extract<63:8>(v13101), (0x1 | ((v11292 == 1) ? 0x1 : 0x0)))
  t280 = concat(extract<63:8>(v13101), ((0x1 | ((v11292 == 1) ? 0x1 : 0x0)) & (v13121 | ((v11292 == 1) ? 0x1 : 0x0))))
  t281 = zext<?>(v13196)
  t282 = (v13197 | v13072)
  t283 = (v13206 * v13113)
  t284 = concat(extract<63:8>(v13072), ((v10718 == 1) ? 0x1 : 0x0))
  t285 = concat(extract<63:8>(v13072), (((v10718 == 1) ? 0x1 : 0x0) | v13121))
  t286 = (v13128 | v10796)
  t287 = zext<?>(v13264)
  t288 = zext<?>(v13267)
  t289 = zext<?>(v13275)
  t290 = (v13292 * v13285)
  t291 = (v13298 + v13294)
  t292 = (v13375 ^ v10673)
  t293 = (v13367 * v13408)
  t294 = (v13400 - v13410)
  t295 = (v13430 + v13422)
  t296 = (v13463 * v13285)
  t297 = (v13469 + v13465)
  t298 = (v13245 | v13063)
  t299 = (v13543 * v13545)
  t300 = (v13551 + v13547)
  t301 = (v13553 + v12321)
  t302 = (v13577 * v13045)
  t303 = -(v13585)
  t304 = (v13589 + v13597)
  t305 = (v13599 * v13545)
  t306 = (v13545 * v13605)
  t307 = (v13605 + v13615)
  t308 = (v13615 + v12741)
  t309 = (v13623 * v13408)
  t310 = (v13631 - v13639)
  t311 = (v13651 + v13643)
  t312 = (v13607 + v11363)
  t313 = (v13669 + v13639)
  t314 = (v13685 + v13677)
  t315 = (v13589 - v13601)
  t316 = (v13728 + v13720)
  t317 = (v13597 + v13742)
  t318 = (v13750 * v13408)
  t319 = (v13742 - v13758)
  t320 = (v13770 + v13762)
  t321 = (v13585 + v11248)
  t322 = (v13784 + v13601)
  t323 = (v13800 + v13758)
  t324 = (v13824 + v13816)
  t325 = (v13826 + v12849)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2048)
  t348 = extract<55:48>(v2048)
  t349 = extract<47:40>(v2048)
  t350 = extract<39:32>(v2048)
  t351 = extract<31:24>(v2048)
  t352 = extract<23:16>(v2048)
  t353 = extract<15:8>(v2048)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2247)
  t383 = extract<55:48>(v2247)
  t384 = extract<47:40>(v2247)
  t385 = extract<39:32>(v2247)
  t386 = extract<31:24>(v2247)
  t387 = extract<23:16>(v2247)
  t388 = extract<15:8>(v2247)
  t389 = extract<63:56>(v2058)
  t390 = extract<55:48>(v2058)
  t391 = extract<47:40>(v2058)
  t392 = extract<39:32>(v2058)
  t393 = extract<31:24>(v2058)
  t394 = extract<23:16>(v2058)
  t395 = extract<15:8>(v2058)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2057)
  t404 = extract<55:48>(v2057)
  t405 = extract<47:40>(v2057)
  t406 = extract<39:32>(v2057)
  t407 = extract<31:24>(v2057)
  t408 = extract<23:16>(v2057)
  t409 = extract<15:8>(v2057)
  t410 = (v2809 - v2800)
  t411 = (extract<31:0>(v2818) + zext<?>(v2827))
  t412 = extract<31:0>((0x28 + v2792))
  t413 = (v2988 & 0xffffff)
  t414 = (v2991 - 0x28)
  t415 = (extract<31:0>(v3003) + extract<31:0>(v3025))
  t416 = (v3027 & 0xffffff)
  t417 = (extract<31:0>(v3075) & extract<31:0>(v3025))
  t418 = (v3077 + extract<31:0>(v3054))
  t419 = extract<63:56>(v2940)
  t420 = extract<55:48>(v2940)
  t421 = extract<47:40>(v2940)
  t422 = extract<39:32>(v2940)
  t423 = extract<31:24>(v2940)
  t424 = extract<23:16>(v2940)
  t425 = extract<15:8>(v2940)
  t426 = extract<63:56>(v3139)
  t427 = extract<55:48>(v3139)
  t428 = extract<47:40>(v3139)
  t429 = extract<39:32>(v3139)
  t430 = extract<31:24>(v3139)
  t431 = extract<23:16>(v3139)
  t432 = extract<15:8>(v3139)
  t433 = extract<63:56>(v3265)
  t434 = extract<55:48>(v3265)
  t435 = extract<47:40>(v3265)
  t436 = extract<39:32>(v3265)
  t437 = extract<31:24>(v3265)
  t438 = extract<23:16>(v3265)
  t439 = extract<15:8>(v3265)
  t440 = extract<63:56>(v3443)
  t441 = extract<55:48>(v3443)
  t442 = extract<47:40>(v3443)
  t443 = extract<39:32>(v3443)
  t444 = extract<31:24>(v3443)
  t445 = extract<23:16>(v3443)
  t446 = extract<15:8>(v3443)
  t447 = (v3525 - v3532)
  t448 = (extract<31:0>(v3551) & extract<31:0>(v3472))
  t449 = extract<63:56>(v3596)
  t450 = extract<55:48>(v3596)
  t451 = extract<47:40>(v3596)
  t452 = extract<39:32>(v3596)
  t453 = extract<31:24>(v3595)
  t454 = extract<23:16>(v3595)
  t455 = extract<15:8>(v3595)
  t456 = extract<63:56>(v3001)
  t457 = extract<55:48>(v3001)
  t458 = extract<47:40>(v3001)
  t459 = extract<39:32>(v3001)
  t460 = extract<31:24>(v3001)
  t461 = extract<23:16>(v3001)
  t462 = extract<15:8>(v3001)
  t463 = (extract<31:0>(v4173) & 0x1)
  t464 = extract<63:56>(v4176)
  t465 = extract<55:48>(v4176)
  t466 = extract<47:40>(v4176)
  t467 = extract<39:32>(v4176)
  t468 = extract<31:24>(v4175)
  t469 = extract<23:16>(v4175)
  t470 = extract<15:8>(v4175)
  t471 = extract<63:56>(v4618)
  t472 = extract<55:48>(v4618)
  t473 = extract<47:40>(v4618)
  t474 = extract<39:32>(v4618)
  t475 = extract<31:24>(v4618)
  t476 = extract<23:16>(v4618)
  t477 = extract<15:8>(v4618)
  t478 = extract<63:56>(v4654)
  t479 = extract<55:48>(v4654)
  t480 = extract<47:40>(v4654)
  t481 = extract<39:32>(v4654)
  t482 = extract<31:24>(v4654)
  t483 = extract<23:16>(v4654)
  t484 = extract<15:8>(v4654)
  t485 = extract<63:56>(v4691)
  t486 = extract<55:48>(v4691)
  t487 = extract<47:40>(v4691)
  t488 = extract<39:32>(v4691)
  t489 = extract<31:24>(v4691)
  t490 = extract<23:16>(v4691)
  t491 = extract<15:8>(v4691)
  t492 = extract<63:56>(v4723)
  t493 = extract<55:48>(v4723)
  t494 = extract<47:40>(v4723)
  t495 = extract<39:32>(v4723)
  t496 = extract<31:24>(v4723)
  t497 = extract<23:16>(v4723)
  t498 = extract<15:8>(v4723)
  t499 = extract<63:56>(v4736)
  t500 = extract<55:48>(v4736)
  t501 = extract<47:40>(v4736)
  t502 = extract<39:32>(v4736)
  t503 = extract<31:24>(v4736)
  t504 = extract<23:16>(v4736)
  t505 = extract<15:8>(v4736)
  t506 = extract<63:56>(v4749)
  t507 = extract<55:48>(v4749)
  t508 = extract<47:40>(v4749)
  t509 = extract<39:32>(v4749)
  t510 = extract<31:24>(v4749)
  t511 = extract<23:16>(v4749)
  t512 = extract<15:8>(v4749)
  t513 = extract<63:56>(v4762)
  t514 = extract<55:48>(v4762)
  t515 = extract<47:40>(v4762)
  t516 = extract<39:32>(v4762)
  t517 = extract<31:24>(v4762)
  t518 = extract<23:16>(v4762)
  t519 = extract<15:8>(v4762)
  t520 = extract<63:56>(v4777)
  t521 = extract<55:48>(v4777)
  t522 = extract<47:40>(v4777)
  t523 = extract<39:32>(v4777)
  t524 = extract<31:24>(v4777)
  t525 = extract<23:16>(v4777)
  t526 = extract<15:8>(v4777)
  t527 = extract<63:56>(v5331)
  t528 = extract<55:48>(v5331)
  t529 = extract<47:40>(v5331)
  t530 = extract<39:32>(v5331)
  t531 = extract<31:24>(v5331)
  t532 = extract<23:16>(v5331)
  t533 = extract<15:8>(v5331)
  t534 = extract<31:0>((0x30 + v4846))
  t535 = (v5350 & 0x3fffff)
  t536 = (v5353 - 0x30)
  t537 = (extract<31:0>(v5363) + extract<31:0>(v5385))
  t538 = (v5387 & 0x3fffff)
  t539 = (extract<31:0>(v5435) & extract<31:0>(v5385))
  t540 = (v5437 + extract<31:0>(v5414))
  t541 = extract<63:56>(v5501)
  t542 = extract<55:48>(v5501)
  t543 = extract<47:40>(v5501)
  t544 = extract<39:32>(v5501)
  t545 = extract<31:24>(v5501)
  t546 = extract<23:16>(v5501)
  t547 = extract<15:8>(v5501)
  t548 = (v3595 | 0x1)
  t549 = (0x20 & v5552)
  t550 = extract<63:56>(v5657)
  t551 = extract<55:48>(v5657)
  t552 = extract<47:40>(v5657)
  t553 = extract<39:32>(v5657)
  t554 = extract<31:24>(v5657)
  t555 = extract<23:16>(v5657)
  t556 = extract<15:8>(v5657)
  t557 = extract<63:56>(v5726)
  t558 = extract<55:48>(v5726)
  t559 = extract<47:40>(v5726)
  t560 = extract<39:32>(v5726)
  t561 = extract<31:24>(v5726)
  t562 = extract<23:16>(v5726)
  t563 = extract<15:8>(v5726)
  t564 = extract<63:56>(v5769)
  t565 = extract<55:48>(v5769)
  t566 = extract<47:40>(v5769)
  t567 = extract<39:32>(v5769)
  t568 = extract<31:24>(v5769)
  t569 = extract<23:16>(v5769)
  t570 = extract<15:8>(v5769)
  t571 = extract<63:56>(v5871)
  t572 = extract<55:48>(v5871)
  t573 = extract<47:40>(v5871)
  t574 = extract<39:32>(v5871)
  t575 = extract<31:24>(v5871)
  t576 = extract<23:16>(v5871)
  t577 = extract<15:8>(v5871)
  t578 = extract<63:56>(v5890)
  t579 = extract<55:48>(v5890)
  t580 = extract<47:40>(v5890)
  t581 = extract<39:32>(v5890)
  t582 = extract<31:24>(v5890)
  t583 = extract<23:16>(v5890)
  t584 = extract<15:8>(v5890)
  t585 = extract<63:56>(v6125)
  t586 = extract<55:48>(v6125)
  t587 = extract<47:40>(v6125)
  t588 = extract<39:32>(v6125)
  t589 = extract<31:24>(v6125)
  t590 = extract<23:16>(v6125)
  t591 = extract<15:8>(v6125)
  t592 = extract<63:56>(v6152)
  t593 = extract<55:48>(v6152)
  t594 = extract<47:40>(v6152)
  t595 = extract<39:32>(v6152)
  t596 = extract<31:24>(v6152)
  t597 = extract<23:16>(v6152)
  t598 = extract<15:8>(v6152)
  t599 = extract<63:56>(v6165)
  t600 = extract<55:48>(v6165)
  t601 = extract<47:40>(v6165)
  t602 = extract<39:32>(v6165)
  t603 = extract<31:24>(v6165)
  t604 = extract<23:16>(v6165)
  t605 = extract<15:8>(v6165)
  t606 = extract<63:56>(v6178)
  t607 = extract<55:48>(v6178)
  t608 = extract<47:40>(v6178)
  t609 = extract<39:32>(v6178)
  t610 = extract<31:24>(v6178)
  t611 = extract<23:16>(v6178)
  t612 = extract<15:8>(v6178)
  t613 = extract<63:56>(v6290)
  t614 = extract<55:48>(v6290)
  t615 = extract<47:40>(v6290)
  t616 = extract<39:32>(v6290)
  t617 = extract<31:24>(v6290)
  t618 = extract<23:16>(v6290)
  t619 = extract<15:8>(v6290)
  t620 = extract<63:56>(v6347)
  t621 = extract<55:48>(v6347)
  t622 = extract<47:40>(v6347)
  t623 = extract<39:32>(v6347)
  t624 = extract<31:24>(v6347)
  t625 = extract<23:16>(v6347)
  t626 = extract<15:8>(v6347)
  t627 = extract<63:56>(v6360)
  t628 = extract<55:48>(v6360)
  t629 = extract<47:40>(v6360)
  t630 = extract<39:32>(v6360)
  t631 = extract<31:24>(v6360)
  t632 = extract<23:16>(v6360)
  t633 = extract<15:8>(v6360)
  t634 = extract<63:56>(v6386)
  t635 = extract<55:48>(v6386)
  t636 = extract<47:40>(v6386)
  t637 = extract<39:32>(v6386)
  t638 = extract<31:24>(v6386)
  t639 = extract<23:16>(v6386)
  t640 = extract<15:8>(v6386)
  t641 = extract<63:56>(v6399)
  t642 = extract<55:48>(v6399)
  t643 = extract<47:40>(v6399)
  t644 = extract<39:32>(v6399)
  t645 = extract<31:24>(v6399)
  t646 = extract<23:16>(v6399)
  t647 = extract<15:8>(v6399)
  t648 = extract<63:56>(v6414)
  t649 = extract<55:48>(v6414)
  t650 = extract<47:40>(v6414)
  t651 = extract<39:32>(v6414)
  t652 = extract<31:24>(v6414)
  t653 = extract<23:16>(v6414)
  t654 = extract<15:8>(v6414)
  t655 = extract<63:56>(v7453)
  t656 = extract<55:48>(v7453)
  t657 = extract<47:40>(v7453)
  t658 = extract<39:32>(v7453)
  t659 = extract<31:24>(v7453)
  t660 = extract<23:16>(v7453)
  t661 = extract<15:8>(v7453)
  t662 = extract<7:0>(v7453)
  t663 = extract<15:0>(v7453)
  t664 = extract<63:56>(v8849)
  t665 = extract<55:48>(v8849)
  t666 = extract<47:40>(v8849)
  t667 = extract<39:32>(v8849)
  t668 = extract<31:24>(v8849)
  t669 = extract<23:16>(v8849)
  t670 = extract<15:8>(v8849)
  t671 = extract<63:56>(v8890)
  t672 = extract<55:48>(v8890)
  t673 = extract<47:40>(v8890)
  t674 = extract<39:32>(v8890)
  t675 = extract<31:24>(v8890)
  t676 = extract<23:16>(v8890)
  t677 = extract<15:8>(v8890)
  t678 = extract<63:56>(v9178)
  t679 = extract<55:48>(v9178)
  t680 = extract<47:40>(v9178)
  t681 = extract<39:32>(v9178)
  t682 = extract<31:24>(v9178)
  t683 = extract<23:16>(v9178)
  t684 = extract<15:8>(v9178)
  t685 = extract<63:56>(v8969)
  t686 = extract<55:48>(v8969)
  t687 = extract<47:40>(v8969)
  t688 = extract<39:32>(v8969)
  t689 = extract<31:24>(v8969)
  t690 = extract<23:16>(v8969)
  t691 = extract<15:8>(v8969)
  t692 = extract<63:56>(v9381)
  t693 = extract<55:48>(v9381)
  t694 = extract<47:40>(v9381)
  t695 = extract<39:32>(v9381)
  t696 = extract<31:24>(v9381)
  t697 = extract<23:16>(v9381)
  t698 = extract<15:8>(v9381)
  t699 = extract<63:56>(v9661)
  t700 = extract<55:48>(v9661)
  t701 = extract<47:40>(v9661)
  t702 = extract<39:32>(v9661)
  t703 = extract<31:24>(v9661)
  t704 = extract<23:16>(v9661)
  t705 = extract<15:8>(v9661)
  t706 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t707 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v5893, v5894, v5895, v5896, v5897, v5898, v5899, v5900)
  t708 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v9390, v9391, v9392, v9393, v9394, v9395, v9396, v9397)
  t709 = concat(v9207, v9208, v9209, v9210, v9211, v9212, v9213, v9214, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t710 = concat(v9194, v9195, v9196, v9197, v9198, v9199, v9200, v9201, v9181, v9182, v9183, v9184, v9185, v9186, v9187, v9188)
  t711 = extract<63:56>(v10587)
  t712 = extract<55:48>(v10587)
  t713 = extract<47:40>(v10587)
  t714 = extract<39:32>(v10587)
  t715 = extract<31:24>(v10587)
  t716 = extract<23:16>(v10587)
  t717 = extract<15:8>(v10587)
  t718 = extract<63:56>(v10608)
  t719 = extract<55:48>(v10608)
  t720 = extract<47:40>(v10608)
  t721 = extract<39:32>(v10608)
  t722 = extract<31:24>(v10608)
  t723 = extract<23:16>(v10608)
  t724 = extract<15:8>(v10608)
  t725 = extract<63:56>(v9748)
  t726 = extract<55:48>(v9748)
  t727 = extract<47:40>(v9748)
  t728 = extract<39:32>(v9748)
  t729 = extract<31:24>(v9748)
  t730 = extract<23:16>(v9748)
  t731 = extract<15:8>(v9748)
  t732 = (v10673 - v10714)
  t733 = ((v10718 == 1) ? 0x1 : 0x0)
  t734 = (v10673 - v10728)
  t735 = (v10673 - v10758)
  t736 = extract<31:0>(v10775)
  t737 = (v10673 - v10784)
  t738 = (((v10788 == 1) ? 0x1 : 0x0) | (((~(v10739) & ~(v10743)) == 1) ? 0x1 : 0x0))
  t739 = zext<?>(v10816)
  t740 = extract<63:56>(v10669)
  t741 = extract<55:48>(v10669)
  t742 = extract<47:40>(v10669)
  t743 = extract<39:32>(v10669)
  t744 = extract<31:24>(v10669)
  t745 = extract<23:16>(v10669)
  t746 = extract<15:8>(v10669)
  t747 = (v10673 - v11288)
  t748 = ((v11292 == 1) ? 0x1 : 0x0)
  t749 = (v10673 - v11302)
  t750 = extract<63:56>(v11363)
  t751 = extract<55:48>(v11363)
  t752 = extract<47:40>(v11363)
  t753 = extract<39:32>(v11363)
  t754 = extract<31:24>(v11363)
  t755 = extract<23:16>(v11363)
  t756 = extract<15:8>(v11363)
  t757 = extract<31:0>(v10673)
  t758 = (extract<7:0>(v10673) ^ 0x1)
  t759 = extract<63:56>(v10673)
  t760 = extract<55:48>(v10673)
  t761 = extract<47:40>(v10673)
  t762 = extract<39:32>(v10673)
  t763 = extract<31:24>(v10673)
  t764 = extract<23:16>(v10673)
  t765 = extract<15:8>(v10673)
  t766 = (v11628 & extract<31:0>(v11319))
  t767 = extract<63:56>(v11643)
  t768 = extract<55:48>(v11643)
  t769 = extract<47:40>(v11643)
  t770 = extract<39:32>(v11643)
  t771 = extract<31:24>(v11642)
  t772 = extract<23:16>(v11642)
  t773 = extract<15:8>(v11642)
  t774 = (v12083 & v12086)
  t775 = extract<7:0>(v12089)
  t776 = zext<?>(v12097)
  t777 = extract<63:56>(v12099)
  t778 = extract<55:48>(v12099)
  t779 = extract<47:40>(v12099)
  t780 = extract<39:32>(v12099)
  t781 = extract<31:24>(v12098)
  t782 = extract<23:16>(v12098)
  t783 = extract<15:8>(v12098)
  t784 = extract<31:0>(v12210)
  t785 = (extract<7:0>(v12621) & (((~(v10739) & ~(v10743)) == 1) ? 0x1 : 0x0))
  t786 = zext<?>(v12648)
  t787 = extract<63:56>(v12650)
  t788 = extract<55:48>(v12650)
  t789 = extract<47:40>(v12650)
  t790 = extract<39:32>(v12650)
  t791 = extract<31:24>(v12649)
  t792 = extract<23:16>(v12649)
  t793 = extract<15:8>(v12649)
  t794 = extract<63:56>(v12849)
  t795 = extract<55:48>(v12849)
  t796 = extract<47:40>(v12849)
  t797 = extract<39:32>(v12849)
  t798 = extract<31:24>(v12849)
  t799 = extract<23:16>(v12849)
  t800 = extract<15:8>(v12849)
  t801 = extract<63:56>(v13045)
  t802 = extract<55:48>(v13045)
  t803 = extract<47:40>(v13045)
  t804 = extract<39:32>(v13045)
  t805 = zext<?>(v13121)
  t806 = (v13122 & 0x1)
  t807 = extract<63:56>(v12857)
  t808 = extract<55:48>(v12857)
  t809 = extract<47:40>(v12857)
  t810 = extract<39:32>(v12857)
  t811 = extract<31:24>(v12857)
  t812 = extract<23:16>(v12857)
  t813 = extract<15:8>(v12857)
  t814 = extract<63:56>(v13101)
  t815 = extract<55:48>(v13101)
  t816 = extract<47:40>(v13101)
  t817 = extract<39:32>(v13101)
  t818 = extract<31:24>(v13101)
  t819 = extract<23:16>(v13101)
  t820 = extract<15:8>(v13101)
  t821 = ((0x1 | ((v11292 == 1) ? 0x1 : 0x0)) & (v13121 | ((v11292 == 1) ? 0x1 : 0x0)))
  t822 = zext<?>(v13195)
  t823 = extract<63:56>(v13217)
  t824 = extract<55:48>(v13217)
  t825 = extract<47:40>(v13217)
  t826 = extract<39:32>(v13217)
  t827 = extract<31:24>(v13217)
  t828 = extract<23:16>(v13217)
  t829 = extract<15:8>(v13217)
  t830 = (((v10718 == 1) ? 0x1 : 0x0) | v13121)
  t831 = zext<?>(v13263)
  t832 = (v13264 & extract<31:0>(v13256))
  t833 = (v13267 & 0x1)
  t834 = extract<63:56>(v13444)
  t835 = extract<55:48>(v13444)
  t836 = extract<47:40>(v13444)
  t837 = extract<39:32>(v13444)
  t838 = extract<31:24>(v13444)
  t839 = extract<23:16>(v13444)
  t840 = extract<15:8>(v13444)
  t841 = extract<63:56>(v13701)
  t842 = extract<55:48>(v13701)
  t843 = extract<47:40>(v13701)
  t844 = extract<39:32>(v13701)
  t845 = extract<31:24>(v13701)
  t846 = extract<23:16>(v13701)
  t847 = extract<15:8>(v13701)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18120d12e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805bb1ac: mov rbp, rsp
    rbp = v2770;

    // 0x1805bb1b6: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805bb1bb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1805bb1cd: mov rcx, rsi
    rcx = v2792;

    // 0x1805bb1d0: and rcx, rax
    rcx = t1;

    // 0x1805bb1d3: lea rdx, [rsi + 0x28]
    rdx = t2;

    // 0x1805bb1d7: and rdx, rax
    rdx = t3;

    // 0x1805bb1da: mov rax, rsi
    rax = v2792;

    // 0x1805bb1dd: shr rax, 0x24
    rax = t4;

    // 0x1805bb1e4: adc eax, 0
    rax = t5;

    // 0x1805bb1e7: shl rax, 0x24
    rax = t6;

    // 0x1805bb1eb: or rax, rdx
    rax = t7;

    // 0x1805bb21d: sub rcx, rax
    rcx = t8;

    // 0x1805bb220: imul rcx, rdx
    rcx = v2907;

    // 0x1805bb224: mov r14, rdx
    r14 = v2903;

    // 0x1805bb22e: add rcx, rax
    rcx = t9;

    // 0x1805bb231: mov r10, rcx
    r10 = v2932;

    // 0x1805bb257: mov rbx, rcx
    rbx = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    rax = t10;

    // 0x1805bb261: and eax, 0xffffff
    rax = t11;

    // 0x1805bb266: mov rcx, rsi
    rcx = v2792;

    // 0x1805bb269: mov r9, rsi
    r9 = v2792;

    // 0x1805bb26c: shr rcx, 0x18
    rcx = t12;

    // 0x1805bb275: setb dl
    rdx = t13;

    // 0x1805bb278: add ecx, edx
    rcx = t14;

    // 0x1805bb27a: mov rsi, rcx
    rsi = v3028;

    // 0x1805bb27d: shl rsi, 0x18
    rsi = t15;

    // 0x1805bb281: or rax, rsi
    rax = t16;

    // 0x1805bb284: mov rsi, r9
    rsi = v3001;

    // 0x1805bb287: shr rsi, 0x30
    rsi = t17;

    // 0x1805bb294: sete r8b
    r8 = t18;

    // 0x1805bb298: and r8d, edx
    r8 = t19;

    // 0x1805bb29b: add r8d, esi
    r8 = t20;

    // 0x1805bb29e: shl r8, 0x30
    r8 = t21;

    // 0x1805bb2ac: and rcx, rax
    rcx = t22;

    // 0x1805bb2af: sub rcx, r10
    rcx = t23;

    // 0x1805bb2b2: mov r11, r10
    r11 = v2940;

    // 0x1805bb2b9: add rcx, r8
    rcx = t24;

    // 0x1805bb2bc: imul rcx, rbx
    rcx = v3131;

    // 0x1805bb2c0: mov rbx, rcx
    rbx = v3139;

    // 0x1805bb2f2: mov r15, rcx
    r15 = v3203;

    // 0x1805bb303: mov rsi, r9
    rsi = v3001;

    // 0x1805bb306: xor rsi, rdx
    rsi = t25;

    // 0x1805bb309: imul rsi, rdx
    rsi = t26;

    // 0x1805bb30d: mov rcx, rsi
    rcx = v3229;

    // 0x1805bb310: shr rcx, 0x3c
    rcx = t27;

    // 0x1805bb314: mov rax, rsi
    rax = v3229;

    // 0x1805bb317: shr rax, 0x20
    rax = t28;

    // 0x1805bb31b: shr rax, cl
    rax = t29;

    // 0x1805bb31e: xor rax, rsi
    rax = t30;

    // 0x1805bb321: imul rax, rdx
    rax = t31;

    // 0x1805bb32f: mov rsi, r9
    rsi = v3001;

    // 0x1805bb332: xor rsi, rdx
    rsi = t32;

    // 0x1805bb335: imul rsi, rdx
    rsi = t33;

    // 0x1805bb339: mov rcx, rsi
    rcx = v3280;

    // 0x1805bb33c: shr rcx, 0x3c
    rcx = t34;

    // 0x1805bb340: mov r8, rsi
    r8 = v3280;

    // 0x1805bb343: shr r8, 0x20
    r8 = t35;

    // 0x1805bb347: shr r8, cl
    r8 = t36;

    // 0x1805bb34a: xor r8, rsi
    r8 = t37;

    // 0x1805bb34d: imul r8, rdx
    r8 = t38;

    // 0x1805bb351: xor r8, rax
    r8 = t39;

    // 0x1805bb35e: xor rsi, r8
    rsi = t40;

    // 0x1805bb36b: mov r8, r9
    r8 = v3001;

    // 0x1805bb36e: xor r8, rdx
    r8 = t41;

    // 0x1805bb371: imul r8, rdx
    r8 = t42;

    // 0x1805bb375: mov rcx, r8
    rcx = v3347;

    // 0x1805bb378: shr rcx, 0x3c
    rcx = t43;

    // 0x1805bb37c: mov r10, r8
    r10 = v3347;

    // 0x1805bb37f: shr r10, 0x20
    r10 = t44;

    // 0x1805bb383: shr r10, cl
    r10 = t45;

    // 0x1805bb386: xor r10, r8
    r10 = t46;

    // 0x1805bb389: imul r10, rdx
    r10 = t47;

    // 0x1805bb38d: xor r10, rax
    r10 = t48;

    // 0x1805bb39e: xor rcx, r10
    rcx = t49;

    // 0x1805bb3a5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1805bb3ad: sub rdx, r11
    rdx = t50;

    // 0x1805bb3b0: sub rdx, rbx
    rdx = t51;

    // 0x1805bb3b3: imul rdx, r15
    rdx = v3435;

    // 0x1805bb3bd: or rcx, rsi
    rcx = t52;

    // 0x1805bb3c0: sete dl
    rdx = t53;

    // 0x1805bb3cd: mov r8, r9
    r8 = v3001;

    // 0x1805bb3d0: xor r8, rsi
    r8 = t54;

    // 0x1805bb3d3: imul r8, rsi
    r8 = t55;

    // 0x1805bb3d7: mov rcx, r8
    rcx = v3485;

    // 0x1805bb3da: shr rcx, 0x3c
    rcx = t56;

    // 0x1805bb3de: mov r10, r8
    r10 = v3485;

    // 0x1805bb3e1: shr r10, 0x20
    r10 = t57;

    // 0x1805bb3e5: shr r10, cl
    r10 = t58;

    // 0x1805bb3e8: xor r10, r8
    r10 = t59;

    // 0x1805bb3eb: imul r10, rsi
    r10 = t60;

    // 0x1805bb3ef: xor r10, rax
    r10 = t61;

    // 0x1805bb401: sete al
    rax = t62;

    // 0x1805bb404: mov rsi, rax
    rsi = v3549;

    // 0x1805bb407: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1805bb419: mov r10, rax
    r10 = v3553;

    // 0x1805bb41c: xor r10, r8
    r10 = v3555;

    // 0x1805bb423: mov rcx, r10
    rcx = v3566;

    // 0x1805bb42a: mov r15, r10
    r15 = v3566;

    // 0x1805bb434: and esi, edx
    rsi = t63;

    // 0x1805bb44b: mov r10, rax
    r10 = v3553;

    // 0x1805bb44e: xor r10, r8
    r10 = v3625;

    // 0x1805bb455: mov rcx, r10
    rcx = v3636;

    // 0x1805bb45c: mov rdx, r10
    rdx = v3636;

    // 0x1805bb47a: mov r10, rax
    r10 = v3553;

    // 0x1805bb47d: xor r10, r8
    r10 = v3683;

    // 0x1805bb484: mov rcx, r10
    rcx = v3694;

    // 0x1805bb48b: mov rbx, r10
    rbx = v3694;

    // 0x1805bb4c9: mov r10, rax
    r10 = v3553;

    // 0x1805bb4cc: xor r10, r8
    r10 = v3768;

    // 0x1805bb4d3: mov rcx, r10
    rcx = v3779;

    // 0x1805bb4da: mov rbx, r10
    rbx = v3779;

    // 0x1805bb50e: mov rbx, r9
    rbx = v3001;

    // 0x1805bb511: xor rbx, r8
    rbx = t64;

    // 0x1805bb514: imul rbx, r8
    rbx = t65;

    // 0x1805bb518: mov rcx, rbx
    rcx = v3863;

    // 0x1805bb51b: shr rcx, 0x3c
    rcx = t66;

    // 0x1805bb51f: mov r10, rbx
    r10 = v3863;

    // 0x1805bb522: shr r10, 0x20
    r10 = t67;

    // 0x1805bb526: shr r10, cl
    r10 = t68;

    // 0x1805bb532: xor r10, rbx
    r10 = t69;

    // 0x1805bb535: imul r10, r8
    r10 = t70;

    // 0x1805bb543: mov rbx, r9
    rbx = v3001;

    // 0x1805bb546: xor rbx, r8
    rbx = t71;

    // 0x1805bb549: imul rbx, r8
    rbx = t72;

    // 0x1805bb54d: mov rcx, rbx
    rcx = v3934;

    // 0x1805bb550: shr rcx, 0x3c
    rcx = t73;

    // 0x1805bb554: mov r13, rbx
    r13 = v3934;

    // 0x1805bb557: shr r13, 0x20
    r13 = t74;

    // 0x1805bb55b: shr r13, cl
    r13 = t75;

    // 0x1805bb55e: xor r13, rbx
    r13 = t76;

    // 0x1805bb561: imul r13, r8
    r13 = t77;

    // 0x1805bb565: xor r10, r13
    r10 = t78;

    // 0x1805bb572: mov rbx, r9
    rbx = v3001;

    // 0x1805bb579: xor rbx, r8
    rbx = t79;

    // 0x1805bb57c: imul rbx, r8
    rbx = t80;

    // 0x1805bb580: mov rcx, rbx
    rcx = v4003;

    // 0x1805bb583: shr rcx, 0x3c
    rcx = t81;

    // 0x1805bb587: mov r14, rbx
    r14 = v4003;

    // 0x1805bb58a: shr r14, 0x20
    r14 = t82;

    // 0x1805bb58e: shr r14, cl
    r14 = t83;

    // 0x1805bb59b: xor rcx, r10
    rcx = t84;

    // 0x1805bb59e: xor r14, rbx
    r14 = t85;

    // 0x1805bb5a1: imul r14, r8
    r14 = t86;

    // 0x1805bb5a5: xor r14, r13
    r14 = t87;

    // 0x1805bb5b2: xor r10, r14
    r10 = t88;

    // 0x1805bb5b5: or r10, rcx
    r10 = t89;

    // 0x1805bb5c2: mov rbx, r9
    rbx = v3001;

    // 0x1805bb5c5: xor rbx, r8
    rbx = t90;

    // 0x1805bb5c8: imul rbx, r8
    rbx = t91;

    // 0x1805bb5cc: mov rcx, rbx
    rcx = v4086;

    // 0x1805bb5cf: shr rcx, 0x3c
    rcx = t92;

    // 0x1805bb5d3: mov r14, rbx
    r14 = v4086;

    // 0x1805bb5d6: shr r14, 0x20
    r14 = t93;

    // 0x1805bb5da: shr r14, cl
    r14 = t94;

    // 0x1805bb5dd: xor r14, rbx
    r14 = t95;

    // 0x1805bb5e0: imul r14, r8
    r14 = t96;

    // 0x1805bb5e4: xor r14, r13
    r14 = t97;

    // 0x1805bb5f1: xor rcx, r14
    rcx = t98;

    // 0x1805bb5f4: mov r12, rdi
    r12 = v2794;

    // 0x1805bb5fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2973;

    // 0x1805bb607: or rcx, r10
    rcx = t99;

    // 0x1805bb60f: sete cl
    rcx = t100;

    // 0x1805bb612: and ecx, edx
    rcx = t101;

    // 0x1805bb622: mov r9, rax
    r9 = v3553;

    // 0x1805bb625: mov rdi, rax
    rdi = v3553;

    // 0x1805bb628: xor rdi, r10
    rdi = v4194;

    // 0x1805bb62f: mov rcx, rdi
    rcx = v4207;

    // 0x1805bb636: mov r11, rdi
    r11 = v4207;

    // 0x1805bb64a: mov rdx, rax
    rdx = v3553;

    // 0x1805bb64d: xor rdx, rsi
    rdx = v4236;

    // 0x1805bb654: mov rcx, rdx
    rcx = v4247;

    // 0x1805bb65b: mov rax, rdx
    rax = v4247;

    // 0x1805bb68d: mov rsi, r9
    rsi = v4196;

    // 0x1805bb694: xor rsi, rax
    rsi = v4314;

    // 0x1805bb69b: mov rcx, rsi
    rcx = v4336;

    // 0x1805bb6a2: mov rdi, rsi
    rdi = v4336;

    // 0x1805bb6c6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3203;

    // 0x1805bb6dd: xor r9, r8
    r9 = v4412;

    // 0x1805bb6e4: mov rcx, r9
    rcx = v4421;

    // 0x1805bb6eb: mov rdi, r9
    rdi = v4421;

    // 0x1805bb73e: mov rsi, rcx
    rsi = v4491;

    // 0x1805bb741: or rsi, rax
    rsi = v4540;

    // 0x1805bb74b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2873;

    // 0x1805bb74f: or rcx, rdx
    rcx = v4522;

    // 0x1805bb75a: or rcx, rax
    rcx = v4582;

    // 0x1805bb75d: or rcx, qword ptr [rbp - 0x10]
    rcx = t102;

    // 0x1805bb761: or rcx, rsi
    rcx = t103;

    // 0x1805bb764: mov r9, qword ptr [rbp - 0x48]
    r9 = v3894;

    // 0x1805bb768: or rcx, r9
    rcx = v4609;

    // 0x1805bb779: imul rax, rcx
    rax = t104;

    // 0x1805bb787: add rcx, rax
    rcx = t105;

    // 0x1805bb78a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2673;

    // 0x1805bb78e: imul rcx, qword ptr [rsi + 0xa0]
    rcx = t106;

    // 0x1805bb79d: mov rax, qword ptr [rbp - 0x28]
    rax = v2940;

    // 0x1805bb7a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3139;

    // 0x1805bb7a5: add rax, rcx
    rax = t107;

    // 0x1805bb7b2: mov r8, qword ptr [rbp - 0x58]
    r8 = v3596;

    // 0x1805bb7b6: mov rcx, r8
    rcx = v4683;

    // 0x1805bb7b9: imul rcx, rdx
    rcx = t108;

    // 0x1805bb7bd: add rcx, qword ptr [rsi + 0x50]
    rcx = t109;

    // 0x1805bb7c5: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1805bb7cc: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x1805bb7d7: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1805bb7e2: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1805bb7f0: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x1805bb7fe: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2398;

    // 0x1805bb805: mov rdx, qword ptr [rsi + 0x138]
    rdx = v2053;

    // 0x1805bb813: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3443;

    // 0x1805bb829: mov rbx, r12
    rbx = v4142;

    // 0x1805bb853: mov r12, qword ptr [rbp - 0x80]
    r12 = v3001;

    // 0x1805bb857: mov rsi, r12
    rsi = v4846;

    // 0x1805bb85a: xor rsi, rdx
    rsi = t110;

    // 0x1805bb85d: imul rsi, rdx
    rsi = t111;

    // 0x1805bb861: mov rcx, rsi
    rcx = v4857;

    // 0x1805bb864: shr rcx, 0x3c
    rcx = t112;

    // 0x1805bb868: mov rdi, rsi
    rdi = v4857;

    // 0x1805bb86b: shr rdi, 0x20
    rdi = t113;

    // 0x1805bb86f: shr rdi, cl
    rdi = t114;

    // 0x1805bb872: imul rax, qword ptr [rbp - 0x20]
    rax = v4836;

    // 0x1805bb87f: xor rdi, rsi
    rdi = t115;

    // 0x1805bb882: imul rdi, rdx
    rdi = t116;

    // 0x1805bb886: xor rdi, qword ptr [rbp - 0x38]
    rdi = t117;

    // 0x1805bb894: add rax, rdi
    rax = t118;

    // 0x1805bb897: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2903;

    // 0x1805bb8ab: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4196;

    // 0x1805bb8af: mov rsi, rbx
    rsi = v4942;

    // 0x1805bb8b2: xor rsi, rdx
    rsi = v4940;

    // 0x1805bb8b9: mov rcx, rsi
    rcx = v4953;

    // 0x1805bb8c0: mov r14, rsi
    r14 = v4953;

    // 0x1805bb8d4: imul rax, r8
    rax = t119;

    // 0x1805bb8ea: sub rcx, rax
    rcx = t120;

    // 0x1805bb8ed: imul rcx, rdx
    rcx = v5019;

    // 0x1805bb8f1: add rcx, rax
    rcx = t121;

    // 0x1805bb8f4: mov rax, r14
    rax = v4993;

    // 0x1805bb8f7: sub rax, rcx
    rax = t122;

    // 0x1805bb904: add r15, rax
    r15 = t123;

    // 0x1805bb90b: add r15, rcx
    r15 = v5031;

    // 0x1805bb918: mov rsi, r12
    rsi = v4846;

    // 0x1805bb91b: xor rsi, rdx
    rsi = t124;

    // 0x1805bb91e: imul rsi, rdx
    rsi = t125;

    // 0x1805bb922: mov rcx, rsi
    rcx = v5082;

    // 0x1805bb925: shr rcx, 0x3c
    rcx = t126;

    // 0x1805bb929: mov rax, rsi
    rax = v5082;

    // 0x1805bb92c: shr rax, 0x20
    rax = t127;

    // 0x1805bb930: shr rax, cl
    rax = t128;

    // 0x1805bb933: xor rax, rsi
    rax = t129;

    // 0x1805bb936: imul rax, rdx
    rax = t130;

    // 0x1805bb93a: xor rax, r13
    rax = t131;

    // 0x1805bb947: sub rdx, r15
    rdx = t132;

    // 0x1805bb94a: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5131;

    // 0x1805bb94f: sub rax, r15
    rax = t133;

    // 0x1805bb952: sub rax, rdx
    rax = t134;

    // 0x1805bb95f: mov r9, rbx
    r9 = v4942;

    // 0x1805bb962: xor r9, rdi
    r9 = v5159;

    // 0x1805bb969: mov rcx, r9
    rcx = v5170;

    // 0x1805bb970: mov rbx, r9
    rbx = v5170;

    // 0x1805bb984: add rcx, rax
    rcx = t135;

    // 0x1805bb991: imul rcx, qword ptr [rbp - 0x10]
    rcx = t136;

    // 0x1805bb996: lea rdi, [rdx + rcx]
    rdi = t137;

    // 0x1805bb99a: add rdi, r15
    rdi = t138;

    // 0x1805bb99d: mov rax, rbx
    rax = v5220;

    // 0x1805bb9a0: sub rax, r15
    rax = t139;

    // 0x1805bb9a3: sub rax, rdx
    rax = t140;

    // 0x1805bb9a6: sub rax, rcx
    rax = t141;

    // 0x1805bb9b3: sub rcx, rdi
    rcx = t142;

    // 0x1805bb9b6: imul rcx, qword ptr [rbp - 0x70]
    rcx = v5269;

    // 0x1805bb9bb: sub rax, rcx
    rax = t143;

    // 0x1805bb9c8: add rdx, rax
    rdx = t144;

    // 0x1805bb9cb: add rdi, qword ptr [rbp - 0x28]
    rdi = t145;

    // 0x1805bb9cf: add rdi, rcx
    rdi = t146;

    // 0x1805bb9dc: add rax, rdi
    rax = t147;

    // 0x1805bb9df: mov r11, qword ptr [rbp - 0x88]
    r11 = v4491;

    // 0x1805bb9ea: add rax, rdx
    rax = v5317;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    rcx = t148;

    // 0x1805bb9f6: and ecx, 0x3fffff
    rcx = t149;

    // 0x1805bb9fc: mov rdx, r12
    rdx = v4846;

    // 0x1805bb9ff: shr rdx, 0x16
    rdx = t150;

    // 0x1805bba08: setb dil
    rdi = t151;

    // 0x1805bba0c: add edx, edi
    rdx = t152;

    // 0x1805bba0e: mov r8, rdx
    r8 = v5388;

    // 0x1805bba11: shl r8, 0x16
    r8 = t153;

    // 0x1805bba15: or rcx, r8
    rcx = t154;

    // 0x1805bba18: mov r8, r12
    r8 = v4846;

    // 0x1805bba1b: shr r8, 0x2c
    r8 = t155;

    // 0x1805bba28: sete r9b
    r9 = t156;

    // 0x1805bba2c: and r9d, edi
    r9 = t157;

    // 0x1805bba2f: add r9d, r8d
    r9 = t158;

    // 0x1805bba3c: and rdx, rcx
    rdx = t159;

    // 0x1805bba3f: shl r9, 0x2c
    r9 = t160;

    // 0x1805bba43: or rdx, r9
    rdx = t161;

    // 0x1805bba50: imul rcx, rdx
    rcx = t162;

    // 0x1805bba5e: imul rdi, rdx
    rdi = t163;

    // 0x1805bba62: add rdi, r12
    rdi = t164;

    // 0x1805bba65: imul rdi, qword ptr [rbp - 0x18]
    rdi = t165;

    // 0x1805bba6a: add rdi, rcx
    rdi = t166;

    // 0x1805bba6d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x1805bba78: mov rax, qword ptr [rbp - 0x90]
    rax = v4509;

    // 0x1805bba8c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3596;

    // 0x1805bba90: imul rdx, rcx
    rdx = t167;

    // 0x1805bba94: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5004;

    // 0x1805bba98: or ecx, esi
    rcx = t168;

    // 0x1805bba9a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3894;

    // 0x1805bba9e: or ecx, r12d
    rcx = t168;

    // 0x1805bbaa5: and r13d, ecx
    r13 = t169;

    // 0x1805bbab2: add rcx, rdx
    rcx = t170;

    // 0x1805bbab5: imul rcx, rsi
    rcx = v5581;

    // 0x1805bbab9: sub rdx, rcx
    rdx = t171;

    // 0x1805bbac6: add rdi, rdx
    rdi = t172;

    // 0x1805bbacd: sub rdx, rdi
    rdx = v5593;

    // 0x1805bbada: add r9, rdx
    r9 = t173;

    // 0x1805bbadd: imul r9, qword ptr [rbp - 0x68]
    r9 = v5625;

    // 0x1805bbae2: sub rdx, r9
    rdx = t174;

    // 0x1805bbaef: add rax, rdx
    rax = t175;

    // 0x1805bbaf2: mov r8, qword ptr [rbp - 0x10]
    r8 = v4176;

    // 0x1805bbaf6: imul rax, r8
    rax = t176;

    // 0x1805bbafe: sub rdx, rax
    rdx = t177;

    // 0x1805bbb0b: add r15, rdx
    r15 = t178;

    // 0x1805bbb0e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4723;

    // 0x1805bbb15: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4777;

    // 0x1805bbb1c: sub rax, rsi
    rax = t179;

    // 0x1805bbb1f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4555;

    // 0x1805bbb26: imul r15, rdx
    r15 = v5682;

    // 0x1805bbb2a: or rdx, r8
    rdx = t180;

    // 0x1805bbb2d: or rdx, r13
    rdx = t181;

    // 0x1805bbb30: imul rax, rdx
    rax = t182;

    // 0x1805bbb34: add rax, rsi
    rax = t183;

    // 0x1805bbb3b: mov rax, qword ptr [rbp - 0x30]
    rax = v4792;

    // 0x1805bbb3f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4736;

    // 0x1805bbb46: sub rsi, rax
    rsi = v5747;

    // 0x1805bbb49: imul rsi, rdx
    rsi = t184;

    // 0x1805bbb4d: add rsi, rax
    rsi = v5757;

    // 0x1805bbb50: mov rdx, rsi
    rdx = v5761;

    // 0x1805bbb53: mov rsi, rax
    rsi = v5745;

    // 0x1805bbb5a: or r13, r8
    r13 = t185;

    // 0x1805bbb5d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4749;

    // 0x1805bbb64: mov rdx, r8
    rdx = v5791;

    // 0x1805bbb67: mov rax, qword ptr [rbp - 0xb8]
    rax = v4762;

    // 0x1805bbb6e: sub rdx, rax
    rdx = t186;

    // 0x1805bbb71: imul r13, rdx
    r13 = t187;

    // 0x1805bbb75: add r13, rax
    r13 = t188;

    // 0x1805bbb82: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4890;

    // 0x1805bbb8a: imul r8, rax
    r8 = t189;

    // 0x1805bbb8e: sub rdx, r13
    rdx = t190;

    // 0x1805bbb91: mov rax, qword ptr [rbp - 0x70]
    rax = v4540;

    // 0x1805bbb95: imul rdx, rax
    rdx = v5829;

    // 0x1805bbb99: sub r8, r13
    r8 = t191;

    // 0x1805bbb9c: sub r8, rdx
    r8 = t192;

    // 0x1805bbb9f: add rdx, r13
    rdx = t193;

    // 0x1805bbba6: add rdx, r8
    rdx = v5859;

    // 0x1805bbbb0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4654;

    // 0x1805bbbbe: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3173;

    // 0x1805bbbc5: or rdx, qword ptr [rbp - 0xd8]
    rdx = v4522;

    // 0x1805bbbcc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4196;

    // 0x1805bbbd0: sub r8, rsi
    r8 = v5912;

    // 0x1805bbbd3: or rdx, r11
    rdx = v5325;

    // 0x1805bbbda: add rdx, rsi
    rdx = v5771;

    // 0x1805bbbe4: mov r13, r10
    r13 = v5509;

    // 0x1805bbc02: sub r8, rdx
    r8 = v5968;

    // 0x1805bbc05: imul r8, rax
    r8 = v5970;

    // 0x1805bbc09: sub rbx, rdx
    rbx = v5220;

    // 0x1805bbc20: add rdx, qword ptr [rbp - 0x28]
    rdx = v4710;

    // 0x1805bbc34: add rsi, r10
    rsi = v6030;

    // 0x1805bbc3e: add rcx, qword ptr [rbp - 0x40]
    rcx = t194;

    // 0x1805bbc42: add rcx, rdi
    rcx = v6057;

    // 0x1805bbc45: add rcx, r9
    rcx = t195;

    // 0x1805bbc48: add rcx, qword ptr [rbp - 0x18]
    rcx = t196;

    // 0x1805bbc4c: add rcx, r15
    rcx = t197;

    // 0x1805bbc59: add rdx, rcx
    rdx = t198;

    // 0x1805bbc5c: add rdx, qword ptr [rbp - 0x38]
    rdx = t199;

    // 0x1805bbc60: mov r12, r13
    r12 = v5952;

    // 0x1805bbc6a: pop rbp
    rbp = v2057;

    // 0x1805d0738: mov rbp, rsp
    rbp = v6130;

    // 0x1805d0742: mov rax, qword ptr [r12]
    rax = v5331;

    // 0x1805d074d: mov rax, qword ptr [r12 + 8]
    rax = v5501;

    // 0x1805d0756: mov rax, qword ptr [r12 + 0x38]
    rax = v5726;

    // 0x1805d0762: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805d076e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1805d0776: mov r8, qword ptr [r12 + 0x198]
    r8 = v6038;

    // 0x1805d07ac: mov rcx, rdx
    rcx = v6249;

    // 0x1805d07af: mov r9, rdx
    r9 = v6249;

    // 0x1805d07c6: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5871;

    // 0x1805d07d9: mov r11, rsi
    r11 = v6245;

    // 0x1805d07ea: add rax, rdx
    rax = v6320;

    // 0x1805d07ed: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1805d07fc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1805d081a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1805d0829: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1805d0838: mov r13, qword ptr [r12 + 0x170]
    r13 = v5933;

    // 0x1805d0840: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1805d086a: mov rcx, r9
    rcx = v6259;

    // 0x1805d0884: add rax, rdx
    rax = v6464;

    // 0x1805d08a1: mov rdx, rsi
    rdx = v6429;

    // 0x1805d08b8: mov r10, rax
    r10 = v6482;

    // 0x1805d08be: mov rax, r13
    rax = v6412;

    // 0x1805d08c9: mov rdi, rdx
    rdi = v6495;

    // 0x1805d08cc: mov r14, rdx
    r14 = v6495;

    // 0x1805d08e1: mov r9, r10
    r9 = v6533;

    // 0x1805d092d: or r8, rcx
    r8 = v6746;

    // 0x1805d0952: mov r14, r10
    r14 = v6533;

    // 0x1805d096a: mov rax, qword ptr [rbp - 0x70]
    rax = v6577;

    // 0x1805d09cc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6800;

    // 0x1805d09d0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6782;

    // 0x1805d09f6: or r8, rdx
    r8 = v7095;

    // 0x1805d0a05: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6412;

    // 0x1805d0a0d: mov rax, qword ptr [rbp - 0x80]
    rax = v6495;

    // 0x1805d0a11: xor rax, qword ptr [rbp - 0x78]
    rax = v7151;

    // 0x1805d0a37: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6782;

    // 0x1805d0aa1: btr r8, 0x3f
    r8 = v7111;

    // 0x1805d0aa6: or r8, rax
    r8 = v7416;

    // 0x1805d0ab0: sub rax, r8
    rax = v7433;

    // 0x1805d0ab3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6245;

    // 0x1805d0abe: mov rcx, rax
    rcx = v7445;

    // 0x1805d0acb: imul rax, qword ptr [rbp - 0x90]
    rax = t200;

    // 0x1805d0ae6: mov r13, qword ptr [rbp - 0x68]
    r13 = v6206;

    // 0x1805d0aed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6249;

    // 0x1805d0af1: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0b08: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6204;

    // 0x1805d0b0f: add rax, rdx
    rax = v7512;

    // 0x1805d0b47: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0b61: add rax, rdx
    rax = v7593;

    // 0x1805d0b83: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0b9d: add rax, rdx
    rax = v7657;

    // 0x1805d0bbf: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0bd9: add rax, rdx
    rax = v7721;

    // 0x1805d0bfe: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0c18: add rax, rdx
    rax = v7785;

    // 0x1805d0c3a: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0c54: add rax, rdx
    rax = v7849;

    // 0x1805d0c79: mov rcx, rsi
    rcx = v7484;

    // 0x1805d0c93: add rax, rdx
    rax = v7913;

    // 0x1805d0cb8: mov rdx, rsi
    rdx = v7484;

    // 0x1805d0ccf: mov rdx, rdi
    rdx = v7510;

    // 0x1805d0cd5: add rax, rcx
    rax = v7979;

    // 0x1805d0cf3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6373;

    // 0x1805d0d24: add rdi, rax
    rdi = v8053;

    // 0x1805d0d31: mov rsi, r11
    rsi = v7997;

    // 0x1805d0d34: xor rsi, rdx
    rsi = v8073;

    // 0x1805d0d3b: mov rcx, rsi
    rcx = v8084;

    // 0x1805d0d42: mov rax, rsi
    rax = v8084;

    // 0x1805d0d49: shr rax, cl
    rax = v8099;

    // 0x1805d0d56: mov r9, r11
    r9 = v7997;

    // 0x1805d0d59: mov rbx, r11
    rbx = v7997;

    // 0x1805d0d5c: xor r9, r8
    r9 = v8113;

    // 0x1805d0d63: mov rcx, r9
    rcx = v8126;

    // 0x1805d0d6a: mov r11, r9
    r11 = v8126;

    // 0x1805d0d9c: mov r8, rbx
    r8 = v8117;

    // 0x1805d0d9f: xor r8, rsi
    r8 = v8194;

    // 0x1805d0da6: mov rcx, r8
    rcx = v8205;

    // 0x1805d0dad: mov r9, r8
    r9 = v8205;

    // 0x1805d0db4: shr r9, cl
    r9 = v8220;

    // 0x1805d0dd8: mov r9, rbx
    r9 = v8117;

    // 0x1805d0ddf: xor r9, rsi
    r9 = v8261;

    // 0x1805d0de6: mov rcx, r9
    rcx = v8283;

    // 0x1805d0ded: mov r11, r9
    r11 = v8283;

    // 0x1805d0e21: mov r9, rbx
    r9 = v8117;

    // 0x1805d0e24: xor r9, r8
    r9 = v8355;

    // 0x1805d0e2b: mov rcx, r9
    rcx = v8366;

    // 0x1805d0e32: mov r11, r9
    r11 = v8366;

    // 0x1805d0e68: mov r12, qword ptr [rbp - 0x10]
    r12 = v6412;

    // 0x1805d0e6c: mov rsi, r12
    rsi = v8445;

    // 0x1805d0e6f: xor rsi, rdx
    rsi = v8443;

    // 0x1805d0e76: mov rcx, rsi
    rcx = v8456;

    // 0x1805d0e7d: mov r8, rsi
    r8 = v8456;

    // 0x1805d0e94: mov r11, r12
    r11 = v8445;

    // 0x1805d0e97: xor r11, r9
    r11 = v8492;

    // 0x1805d0e9e: mov rcx, r11
    rcx = v8503;

    // 0x1805d0ea5: mov rsi, r11
    rsi = v8503;

    // 0x1805d0ec7: mov r9, r12
    r9 = v8445;

    // 0x1805d0eca: xor r9, rdx
    r9 = v8554;

    // 0x1805d0ed1: mov rcx, r9
    rcx = v8565;

    // 0x1805d0ed8: mov r11, r9
    r11 = v8565;

    // 0x1805d0edf: shr r11, cl
    r11 = v8580;

    // 0x1805d0f13: sub r9, rax
    r9 = v8637;

    // 0x1805d0f31: mov rbx, r12
    rbx = v8445;

    // 0x1805d0f34: xor rbx, rsi
    rbx = v8668;

    // 0x1805d0f3b: mov rcx, rbx
    rcx = v8679;

    // 0x1805d0f42: mov r14, rbx
    r14 = v8679;

    // 0x1805d0f7e: mov rdx, r12
    rdx = v8445;

    // 0x1805d0f81: xor rdx, rbx
    rdx = v8761;

    // 0x1805d0f88: mov rcx, rdx
    rcx = v8772;

    // 0x1805d0f8f: mov rsi, rdx
    rsi = v8772;

    // 0x1805d0fa3: mov rcx, rsi
    rcx = v8812;

    // 0x1805d0fa6: sub rcx, rax
    rcx = v8819;

    // 0x1805d0fa9: sub rcx, r9
    rcx = v8821;

    // 0x1805d0fb9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6152;

    // 0x1805d0fc0: add rax, rcx
    rax = v8847;

    // 0x1805d0fc7: add r9, rax
    r9 = v8849;

    // 0x1805d0fd4: add rax, r9
    rax = t201;

    // 0x1805d0fdb: add rax, r8
    rax = v8878;

    // 0x1805d0fe2: mov rax, qword ptr [rbp - 0x50]
    rax = v6165;

    // 0x1805d0fe6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7739;

    // 0x1805d0fed: sub rax, rcx
    rax = v8909;

    // 0x1805d0ff0: mov r10, r11
    r10 = v8754;

    // 0x1805d0ff3: or r10, r13
    r10 = v8630;

    // 0x1805d0ffa: add rax, rcx
    rax = v8911;

    // 0x1805d1001: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6399;

    // 0x1805d1008: mov rax, qword ptr [rbp - 0xe0]
    rax = v6178;

    // 0x1805d100f: sub r8, rax
    r8 = t202;

    // 0x1805d1016: add r8, rax
    r8 = v8955;

    // 0x1805d1019: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6495;

    // 0x1805d1031: mov rax, qword ptr [rbp - 0x70]
    rax = v6577;

    // 0x1805d1049: or rdx, rax
    rdx = v9035;

    // 0x1805d106c: mov rax, qword ptr [rbp - 0x48]
    rax = v6782;

    // 0x1805d1093: or rdx, rax
    rdx = v9141;

    // 0x1805d1096: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7160;

    // 0x1805d10b2: mov rax, qword ptr [rbp - 0x88]
    rax = v6115;

    // 0x1805d10b9: mov r12, qword ptr [rbp - 0x10]
    r12 = v8890;

    // 0x1805d10c0: mov r12, qword ptr [rbp - 0x50]
    r12 = v8934;

    // 0x1805d10e1: sete r8b
    r8 = t203;

    // 0x1805d10e5: and r8b, bl
    r8 = t204;

    // 0x1805d10e8: or r8b, r12b
    r8 = t204;

    // 0x1805d10eb: xor r8b, cl
    r8 = t204;

    // 0x1805d10f6: btr rdx, 0x3f
    rdx = v9148;

    // 0x1805d10fb: or rdx, r8
    rdx = v9273;

    // 0x1805d10fe: add rsi, qword ptr [rbp - 0xa8]
    rsi = t205;

    // 0x1805d1105: sub rsi, rdi
    rsi = v9290;

    // 0x1805d1112: add r8, rsi
    r8 = t206;

    // 0x1805d1119: add r8, rdi
    r8 = v9174;

    // 0x1805d111c: sub rdi, rdx
    rdi = v9174;

    // 0x1805d1123: add rdi, rdx
    rdi = v9283;

    // 0x1805d1126: mov r12, qword ptr [rbp - 0x88]
    r12 = v6115;

    // 0x1805d113c: imul rsi, qword ptr [rbp - 0x90]
    rsi = t207;

    // 0x1805d1144: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6347;

    // 0x1805d114b: add rsi, rdi
    rsi = t208;

    // 0x1805d1152: add rsi, qword ptr [rbp - 0x20]
    rsi = v7453;

    // 0x1805d115e: mov rax, qword ptr [rbp - 0x30]
    rax = v8117;

    // 0x1805d1162: sub rdi, rax
    rdi = v9367;

    // 0x1805d1169: add rdi, rax
    rdi = v9400;

    // 0x1805d1174: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6360;

    // 0x1805d117b: mov rax, qword ptr [rbp - 0x18]
    rax = v7611;

    // 0x1805d117f: sub rsi, rax
    rsi = v9433;

    // 0x1805d1186: add rsi, rax
    rsi = v9435;

    // 0x1805d1191: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6373;

    // 0x1805d1198: mov rax, qword ptr [rbp - 0xc8]
    rax = v7867;

    // 0x1805d119f: sub rsi, rax
    rsi = v9468;

    // 0x1805d11a6: add rsi, rax
    rsi = v9470;

    // 0x1805d11b1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6386;

    // 0x1805d11b8: mov rax, qword ptr [rbp - 0x38]
    rax = v7803;

    // 0x1805d11bc: sub rsi, rax
    rsi = v9503;

    // 0x1805d11c3: add rsi, rax
    rsi = v9505;

    // 0x1805d11ce: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6399;

    // 0x1805d11d5: mov rax, qword ptr [rbp - 0xc0]
    rax = v7931;

    // 0x1805d11dc: sub rsi, rax
    rsi = v9538;

    // 0x1805d11e3: add rsi, rax
    rsi = v9540;

    // 0x1805d11ee: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6414;

    // 0x1805d11f5: mov rax, qword ptr [rbp - 0x40]
    rax = v7675;

    // 0x1805d11f9: sub rsi, rax
    rsi = v9573;

    // 0x1805d1200: add rsi, rax
    rsi = v9575;

    // 0x1805d1240: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6191;

    // 0x1805d124a: add rax, qword ptr [rbp - 0x28]
    rax = t209;

    // 0x1805d127c: add rsi, r13
    rsi = v9692;

    // 0x1805d1283: add rax, rdi
    rax = v9651;

    // 0x1805d1286: add rax, rsi
    rax = v9706;

    // 0x1805d1296: add rdx, qword ptr [rbp - 0x10]
    rdx = t210;

    // 0x1805d12a1: pop rbp
    rbp = v6125;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9630;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9661;

    // 0x180390c4e: mov rsp, r12
    rsp = v9348;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;

    // 0x180390c85: mov r12, rsp
    r12 = v10555;

    // 0x1809727a1: mov rax, qword ptr [r12]
    rax = v9178;

    // 0x1809727af: add rcx, rax
    rcx = t216;

    // 0x1809727c0: add rdx, rax
    rdx = t217;

    // 0x1809727cb: add rcx, qword ptr [r12 + 0x50]
    rcx = t218;

    // 0x1809727da: add rax, rcx
    rax = t219;

    // 0x180b49450: mov rbp, rsp
    rbp = v10647;

    // 0x180b4945a: mov r10, qword ptr [r12 + 0xa0]
    r10 = v5890;

    // 0x180b4946a: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v10608;

    // 0x180b4947c: xor rax, r14
    rax = t220;

    // 0x180b49486: sub rdi, r10
    rdi = t221;

    // 0x180b49489: mov rcx, rdi
    rcx = v10686;

    // 0x180b4948c: sub rcx, rax
    rcx = t222;

    // 0x180b49499: add rsi, rcx
    rsi = t223;

    // 0x180b494bd: seta r8b
    r8 = t224;

    // 0x180b494d4: seta bl
    rbx = t225;

    // 0x180b494ec: setb cl
    rcx = t226;

    // 0x180b494f6: or cl, r8b
    rcx = t227;

    // 0x180b494f9: movzx r9d, cl
    r9 = t228;

    // 0x180b494fd: imul rsi, r9
    rsi = t229;

    // 0x180b49501: add rax, r10
    rax = t230;

    // 0x180b49504: mov r15, r10
    r15 = v10669;

    // 0x180b49518: mov r11, rdx
    r11 = v10671;

    // 0x180b4951b: xor r11, r10
    r11 = v10845;

    // 0x180b49522: mov rcx, r11
    rcx = v10856;

    // 0x180b49529: mov r8, r11
    r8 = v10856;

    // 0x180b49533: add rax, rsi
    rax = t231;

    // 0x180b49547: mov r10, rdx
    r10 = v10671;

    // 0x180b4954a: xor r10, rsi
    r10 = v10904;

    // 0x180b49551: mov rcx, r10
    rcx = v10915;

    // 0x180b49558: mov r11, r10
    r11 = v10915;

    // 0x180b49583: mov r11, rdx
    r11 = v10671;

    // 0x180b49586: xor r11, rsi
    r11 = v10971;

    // 0x180b4958d: mov rcx, r11
    rcx = v10982;

    // 0x180b49594: mov rbx, r11
    rbx = v10982;

    // 0x180b495c8: mov r11, rdx
    r11 = v10671;

    // 0x180b495cb: xor r11, r10
    r11 = v11054;

    // 0x180b495d2: mov rcx, r11
    rcx = v11065;

    // 0x180b495d9: mov rbx, r11
    rbx = v11065;

    // 0x180b49604: mov r11, rcx
    r11 = v11126;

    // 0x180b49611: xor rsi, r14
    rsi = t232;

    // 0x180b49614: sub rdi, rsi
    rdi = t233;

    // 0x180b49621: add r10, rdi
    r10 = t234;

    // 0x180b49624: imul r10, r9
    r10 = t235;

    // 0x180b49628: add rsi, r15
    rsi = t236;

    // 0x180b49635: xor rdx, rdi
    rdx = v11174;

    // 0x180b4963c: mov rcx, rdx
    rcx = v11183;

    // 0x180b49643: mov r9, rdx
    r9 = v11183;

    // 0x180b4964d: add rsi, r10
    rsi = t237;

    // 0x180b496a9: seta dil
    rdi = t238;

    // 0x180b496bf: mov r11, r8
    r11 = v11321;

    // 0x180b496c2: xor r11, r10
    r11 = v11323;

    // 0x180b496c9: mov rcx, r11
    rcx = v11334;

    // 0x180b496d0: mov r9, r11
    r9 = v11334;

    // 0x180b496da: mov rcx, qword ptr [r12]
    rcx = v10587;

    // 0x180b49759: mov r11, r8
    r11 = v11321;

    // 0x180b4975c: xor r11, r10
    r11 = v11480;

    // 0x180b49763: mov rcx, r11
    rcx = v11491;

    // 0x180b4976a: mov rax, r11
    rax = v11491;

    // 0x180b49788: mov r11, r8
    r11 = v11321;

    // 0x180b4978b: xor r11, r10
    r11 = v11538;

    // 0x180b49792: mov rcx, r11
    rcx = v11549;

    // 0x180b49799: mov r15, r11
    r15 = v11549;

    // 0x180b497a0: shr r15, cl
    r15 = v11564;

    // 0x180b497c7: mov ebx, r14d
    rbx = t239;

    // 0x180b497ca: xor bl, 1
    rbx = t240;

    // 0x180b497d0: mov r10d, r14d
    r10 = t241;

    // 0x180b497d7: and r10d, edi
    r10 = t242;

    // 0x180b497e8: sub r9, rdx
    r9 = v11661;

    // 0x180b497eb: imul r9, r10
    r9 = t243;

    // 0x180b497f6: sete r10b
    r10 = t244;

    // 0x180b49804: mov r13, r8
    r13 = v11321;

    // 0x180b49807: xor r13, r11
    r13 = v11695;

    // 0x180b4980e: mov rcx, r13
    rcx = v11706;

    // 0x180b49815: mov r15, r13
    r15 = v11706;

    // 0x180b4985c: xor r8, rsi
    r8 = v11793;

    // 0x180b49863: mov rcx, r8
    rcx = v11802;

    // 0x180b4986a: mov r10, r8
    r10 = v11802;

    // 0x180b49885: add r9, rdx
    r9 = v11671;

    // 0x180b49888: sub r10, r9
    r10 = t245;

    // 0x180b49895: add rsi, r10
    rsi = t246;

    // 0x180b4989c: add rsi, r9
    rsi = v11858;

    // 0x180b498a9: mov rdi, rbx
    rdi = v11737;

    // 0x180b498ac: xor rdi, rax
    rdi = v11896;

    // 0x180b498b3: mov rcx, rdi
    rcx = v11907;

    // 0x180b498ba: mov rdx, rdi
    rdx = v11907;

    // 0x180b498d1: mov r9, rbx
    r9 = v11737;

    // 0x180b498d4: xor r9, r8
    r9 = v11943;

    // 0x180b498db: mov rcx, r9
    rcx = v11954;

    // 0x180b498e2: mov rdi, r9
    rdi = v11954;

    // 0x180b49904: mov r8, rbx
    r8 = v11737;

    // 0x180b49907: mov r11, rbx
    r11 = v11737;

    // 0x180b4990a: xor r8, rax
    r8 = v12005;

    // 0x180b49911: mov rcx, r8
    rcx = v12018;

    // 0x180b49918: mov r9, r8
    r9 = v12018;

    // 0x180b49946: mov edi, r14d
    rdi = t247;

    // 0x180b49949: mov ebx, dword ptr [rbp - 0x10]
    rbx = t248;

    // 0x180b4994c: and edi, ebx
    rdi = t249;

    // 0x180b4994e: movzx edi, dil
    rdi = t250;

    // 0x180b49960: sub r8, rsi
    r8 = t251;

    // 0x180b49967: mov r12, r8
    r12 = v12114;

    // 0x180b4996a: imul r12, rdi
    r12 = t252;

    // 0x180b4997e: mov r9, r11
    r9 = v12009;

    // 0x180b49985: xor r9, rdi
    r9 = v12148;

    // 0x180b4998c: mov rcx, r9
    rcx = v12170;

    // 0x180b49993: mov r15, r9
    r15 = v12170;

    // 0x180b499a4: and bl, al
    rbx = t253;

    // 0x180b499a6: mov r9d, ebx
    r9 = t254;

    // 0x180b499be: mov r10, rcx
    r10 = v12244;

    // 0x180b499cb: mov rdi, r11
    rdi = v12009;

    // 0x180b499ce: xor rdi, rax
    rdi = v12248;

    // 0x180b499d5: mov rcx, rdi
    rcx = v12259;

    // 0x180b499dc: mov rbx, rdi
    rbx = v12259;

    // 0x180b499ed: mov r11, r10
    r11 = v12290;

    // 0x180b499fe: mov r9, rbx
    r9 = v12321;

    // 0x180b49a01: sub r9, rsi
    r9 = t255;

    // 0x180b49a04: sub r9, r12
    r9 = t256;

    // 0x180b49a11: mov r10, qword ptr [rbp - 0x58]
    r10 = v11376;

    // 0x180b49a15: mov rdi, r10
    rdi = v12348;

    // 0x180b49a18: xor rdi, r15
    rdi = v12346;

    // 0x180b49a1f: mov rcx, rdi
    rcx = v12359;

    // 0x180b49a26: mov rax, rdi
    rax = v12359;

    // 0x180b49a3a: add rdx, r9
    rdx = t257;

    // 0x180b49a4e: mov r15, r10
    r15 = v12348;

    // 0x180b49a51: xor r15, rdi
    r15 = v12409;

    // 0x180b49a58: mov rcx, r15
    rcx = v12420;

    // 0x180b49a5f: mov r9, r15
    r9 = v12420;

    // 0x180b49a7d: mov r14, r10
    r14 = v12348;

    // 0x180b49a80: xor r14, rdi
    r14 = v12467;

    // 0x180b49a87: mov rcx, r14
    rcx = v12478;

    // 0x180b49a8e: mov r15, r14
    r15 = v12478;

    // 0x180b49ac9: mov r14, r10
    r14 = v12348;

    // 0x180b49acc: xor r14, rax
    r14 = v12550;

    // 0x180b49ad3: mov rcx, r14
    rcx = v12561;

    // 0x180b49ada: mov r15, r14
    r15 = v12561;

    // 0x180b49aff: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10673;

    // 0x180b49b03: mov r11, qword ptr [rbp - 0x18]
    r11 = v10745;

    // 0x180b49b07: and cl, r11b
    rcx = t258;

    // 0x180b49b0a: sub r8, r12
    r8 = t259;

    // 0x180b49b0d: sub r8, rdx
    r8 = v12632;

    // 0x180b49b10: movzx ecx, cl
    rcx = t260;

    // 0x180b49b17: imul r8, rcx
    r8 = t261;

    // 0x180b49b30: mov r14, r10
    r14 = v12348;

    // 0x180b49b33: xor r14, rax
    r14 = v12690;

    // 0x180b49b3a: mov rcx, r14
    rcx = v12701;

    // 0x180b49b41: mov rdi, r14
    rdi = v12701;

    // 0x180b49b55: mov rax, rdi
    rax = v12741;

    // 0x180b49b58: sub rax, rsi
    rax = t262;

    // 0x180b49b5b: sub rax, r12
    rax = t263;

    // 0x180b49b5e: sub rax, rdx
    rax = v12758;

    // 0x180b49b61: sub rax, r8
    rax = t264;

    // 0x180b49b6e: add r9, rax
    r9 = t265;

    // 0x180b49b71: add rsi, qword ptr [rbp - 0x38]
    rsi = t266;

    // 0x180b49b75: add rsi, r12
    rsi = t267;

    // 0x180b49b78: add rsi, rdx
    rsi = v12800;

    // 0x180b49b7b: add rsi, r8
    rsi = t268;

    // 0x180b49b88: add rax, rsi
    rax = t269;

    // 0x180b49b93: add rax, r9
    rax = v12826;

    // 0x180b49b96: mov r15, rax
    r15 = v12849;

    // 0x180b49ba6: mov rsi, r10
    rsi = v12348;

    // 0x180b49ba9: mov rcx, r10
    rcx = v12348;

    // 0x180b49bba: mov r8, rsi
    r8 = v12907;

    // 0x180b49bc1: or rax, r8
    rax = v12872;

    // 0x180b49bc4: mov r8, r10
    r8 = v12348;

    // 0x180b49bef: or rsi, rax
    rsi = v12966;

    // 0x180b49c04: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11133;

    // 0x180b49c1e: add r8, r9
    r8 = v12993;

    // 0x180b49c25: add rsi, rcx
    rsi = v13019;

    // 0x180b49c2c: add rdx, rsi
    rdx = v13023;

    // 0x180b49c2f: mov rax, qword ptr [rbp - 0x20]
    rax = v11643;

    // 0x180b49c33: or rax, r13
    rax = v13043;

    // 0x180b49c3a: or r11, qword ptr [rbp - 0x10]
    r11 = v12650;

    // 0x180b49c3e: mov rsi, r11
    rsi = v13063;

    // 0x180b49c41: or rsi, qword ptr [rbp - 0x30]
    rsi = t270;

    // 0x180b49c45: mov r9, rsi
    r9 = v13072;

    // 0x180b49c48: or r9, rax
    r9 = t271;

    // 0x180b49c4b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12290;

    // 0x180b49c4f: or r9, rcx
    r9 = v13081;

    // 0x180b49c52: imul r9, rdx
    r9 = t272;

    // 0x180b49c56: add r9, r8
    r9 = t273;

    // 0x180b49c59: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10669;

    // 0x180b49c60: mov r13, qword ptr [rbp - 0x80]
    r13 = v11441;

    // 0x180b49c64: sub r14, r13
    r14 = v13109;

    // 0x180b49c67: movzx r8d, byte ptr [rbp - 1]
    r8 = t274;

    // 0x180b49c6c: mov edx, r8d
    rdx = t274;

    // 0x180b49c6f: and edx, 1
    rdx = t275;

    // 0x180b49c72: mov r10d, r8d
    r10 = t274;

    // 0x180b49c75: mov al, byte ptr [rbp - 2]
    rax = t276;

    // 0x180b49c78: or r10b, al
    r10 = t277;

    // 0x180b49c7b: mov r12, qword ptr [rbp - 0x70]
    r12 = v11773;

    // 0x180b49c83: mov r12, qword ptr [rbp - 0x60]
    r12 = v10564;

    // 0x180b49c90: setne r9b
    r9 = t278;

    // 0x180b49c94: or r9b, al
    r9 = t279;

    // 0x180b49c97: and r9b, r10b
    r9 = t280;

    // 0x180b49c9a: movzx r9d, r9b
    r9 = t281;

    // 0x180b49c9e: or r9, rsi
    r9 = t282;

    // 0x180b49ca1: or r9, rcx
    r9 = v13199;

    // 0x180b49ca4: imul r9, r14
    r9 = t283;

    // 0x180b49ca8: add r9, r13
    r9 = v13213;

    // 0x180b49cb3: mov sil, byte ptr [rbp - 3]
    rsi = t284;

    // 0x180b49cb7: or sil, r8b
    rsi = t285;

    // 0x180b49cba: or rdx, qword ptr [rbp - 0xb8]
    rdx = t286;

    // 0x180b49cc1: mov r8, rcx
    r8 = v13088;

    // 0x180b49cc4: mov r15, rcx
    r15 = v13088;

    // 0x180b49cc7: or r8, rdx
    r8 = v13245;

    // 0x180b49cca: movzx esi, sil
    rsi = t287;

    // 0x180b49cce: and esi, r8d
    rsi = t288;

    // 0x180b49cd1: and esi, 1
    rsi = t289;

    // 0x180b49cd4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12683;

    // 0x180b49cd8: or esi, ecx
    rsi = t289;

    // 0x180b49ce4: imul r9, rsi
    r9 = t290;

    // 0x180b49cf2: add r10, r9
    r10 = t291;

    // 0x180b49d0f: mov r10, qword ptr [rbp - 0x90]
    r10 = v11456;

    // 0x180b49d28: mov rax, qword ptr [rbp - 0x98]
    rax = v11402;

    // 0x180b49d37: add rax, r9
    rax = v13327;

    // 0x180b49d3e: sub rax, r8
    rax = v13345;

    // 0x180b49d4b: add r9, rax
    r9 = v13365;

    // 0x180b49d58: xor r14, qword ptr [rbp - 0x28]
    r14 = t292;

    // 0x180b49d5c: add r14, r13
    r14 = v13377;

    // 0x180b49d5f: add r10, r8
    r10 = v13353;

    // 0x180b49d62: sub r14, r8
    r14 = v13384;

    // 0x180b49d65: mov r13, qword ptr [rbp - 0x10]
    r13 = v12650;

    // 0x180b49d69: imul r9, r13
    r9 = t293;

    // 0x180b49d6d: add r10, r9
    r10 = v13410;

    // 0x180b49d70: sub r14, r9
    r14 = t294;

    // 0x180b49d7d: add r8, r14
    r8 = t295;

    // 0x180b49d84: add r8, r10
    r8 = v13414;

    // 0x180b49d99: imul r8, rsi
    r8 = t296;

    // 0x180b49da7: add rsi, r8
    rsi = t297;

    // 0x180b49dba: or rdx, r11
    rdx = t298;

    // 0x180b49dbd: mov rax, qword ptr [rbp - 0xb0]
    rax = v11428;

    // 0x180b49dc4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v12009;

    // 0x180b49dc8: sub rax, rcx
    rax = v13501;

    // 0x180b49dcb: or rdx, r15
    rdx = v13494;

    // 0x180b49dd2: add rdx, rcx
    rdx = v13503;

    // 0x180b49de7: mov r11, qword ptr [rbp - 0x30]
    r11 = v12099;

    // 0x180b49deb: imul rdx, r11
    rdx = t299;

    // 0x180b49df9: add rsi, rdx
    rsi = t300;

    // 0x180b49dfc: add rsi, rbx
    rsi = t301;

    // 0x180b49e18: add rax, r8
    rax = v13575;

    // 0x180b49e1b: imul rax, qword ptr [rbp - 0x20]
    rax = t302;

    // 0x180b49e20: sub r8, rax
    r8 = t303;

    // 0x180b49e2d: lea r10, [r8 + r9]
    r10 = t304;

    // 0x180b49e31: imul r10, r11
    r10 = t305;

    // 0x180b49e3f: imul r11, r14
    r11 = t306;

    // 0x180b49e47: sub rdx, rsi
    rdx = v13547;

    // 0x180b49e4a: add r14, rdx
    r14 = t307;

    // 0x180b49e4d: add rdx, rdi
    rdx = t308;

    // 0x180b49e50: imul r14, r13
    r14 = t309;

    // 0x180b49e54: sub rdx, r14
    rdx = t310;

    // 0x180b49e61: add rdi, rdx
    rdi = t311;

    // 0x180b49e64: add r11, qword ptr [rbp - 0x38]
    r11 = t312;

    // 0x180b49e68: add r11, rsi
    r11 = v13661;

    // 0x180b49e6b: add r11, r14
    r11 = t313;

    // 0x180b49e78: add rdx, r11
    rdx = t314;

    // 0x180b49e7b: mov r11, qword ptr [rbp - 0x18]
    r11 = v12683;

    // 0x180b49e83: add rdx, rdi
    rdx = v13687;

    // 0x180b49e8e: sub r8, r10
    r8 = t315;

    // 0x180b49e9b: add rdx, r8
    rdx = t316;

    // 0x180b49ea2: sub r8, rdx
    r8 = v13720;

    // 0x180b49ea5: add r9, r8
    r9 = t317;

    // 0x180b49ea8: imul r9, r13
    r9 = t318;

    // 0x180b49eac: sub r8, r9
    r8 = t319;

    // 0x180b49eb9: add rsi, r8
    rsi = t320;

    // 0x180b49ec0: add rax, qword ptr [rbp - 0xc0]
    rax = t321;

    // 0x180b49ec7: add rax, r10
    rax = t322;

    // 0x180b49eca: add rax, rdx
    rax = v13792;

    // 0x180b49ecd: add rax, r9
    rax = t323;

    // 0x180b49ed0: add rax, rsi
    rax = v13808;

    // 0x180b49edd: add rdx, rax
    rdx = t324;

    // 0x180b49ee0: add rdx, qword ptr [rbp - 0x50]
    rdx = t325;

    // 0x180b49eeb: pop rbp
    rbp = v9748;

    // 0x18039d2a7: mov rsp, r12
    rsp = v13155;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13101;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8969;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = 0x0;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9381;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13217;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13308;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13444;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13479;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13524;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18039d2b7: ret
    rsp = 0x7fff001ff110;

    // 0x1803e2791: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1803e2796;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t347;
    *(uint8_t*)0x7fff001feebe = t348;
    *(uint8_t*)0x7fff001feebd = t349;
    *(uint8_t*)0x7fff001feebc = t350;
    *(uint8_t*)0x7fff001feebb = t351;
    *(uint8_t*)0x7fff001feeba = t352;
    *(uint8_t*)0x7fff001feeb9 = t353;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t354;
    *(uint8_t*)0x7fff001feec6 = t355;
    *(uint8_t*)0x7fff001feec5 = t356;
    *(uint8_t*)0x7fff001feec4 = t357;
    *(uint8_t*)0x7fff001feec3 = t358;
    *(uint8_t*)0x7fff001feec2 = t359;
    *(uint8_t*)0x7fff001feec1 = t360;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t361;
    *(uint8_t*)0x7fff001feee6 = t362;
    *(uint8_t*)0x7fff001feee5 = t363;
    *(uint8_t*)0x7fff001feee4 = t364;
    *(uint8_t*)0x7fff001feee3 = t365;
    *(uint8_t*)0x7fff001feee2 = t366;
    *(uint8_t*)0x7fff001feee1 = t367;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t368;
    *(uint8_t*)0x7fff001feefe = t369;
    *(uint8_t*)0x7fff001feefd = t370;
    *(uint8_t*)0x7fff001feefc = t371;
    *(uint8_t*)0x7fff001feefb = t372;
    *(uint8_t*)0x7fff001feefa = t373;
    *(uint8_t*)0x7fff001feef9 = t374;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t375;
    *(uint8_t*)0x7fff001fef0e = t376;
    *(uint8_t*)0x7fff001fef0d = t377;
    *(uint8_t*)0x7fff001fef0c = t378;
    *(uint8_t*)0x7fff001fef0b = t379;
    *(uint8_t*)0x7fff001fef0a = t380;
    *(uint8_t*)0x7fff001fef09 = t381;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t382;
    *(uint8_t*)0x7fff001fef36 = t383;
    *(uint8_t*)0x7fff001fef35 = t384;
    *(uint8_t*)0x7fff001fef34 = t385;
    *(uint8_t*)0x7fff001fef33 = t386;
    *(uint8_t*)0x7fff001fef32 = t387;
    *(uint8_t*)0x7fff001fef31 = t388;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t396;
    *(uint8_t*)0x7fff001fef7e = t397;
    *(uint8_t*)0x7fff001fef7d = t398;
    *(uint8_t*)0x7fff001fef7c = t399;
    *(uint8_t*)0x7fff001fef7b = t400;
    *(uint8_t*)0x7fff001fef7a = t401;
    *(uint8_t*)0x7fff001fef79 = t402;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t403;
    *(uint8_t*)0x7fff001fefbe = t404;
    *(uint8_t*)0x7fff001fefbd = t405;
    *(uint8_t*)0x7fff001fefbc = t406;
    *(uint8_t*)0x7fff001fefbb = t407;
    *(uint8_t*)0x7fff001fefba = t408;
    *(uint8_t*)0x7fff001fefb9 = t409;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e27a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18120d13f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18120d150: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805bb1ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t403;
    *(uint8_t*)0x7fff001fee36 = t404;
    *(uint8_t*)0x7fff001fee35 = t405;
    *(uint8_t*)0x7fff001fee34 = t406;
    *(uint8_t*)0x7fff001fee33 = t407;
    *(uint8_t*)0x7fff001fee32 = t408;
    *(uint8_t*)0x7fff001fee31 = t409;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805bb1e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1805bb1e4: adc eax, 0
    *(bytes<0>*)<sym> = t411;

    // 0x1805bb1fa: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x477649f24c55ada5;

    // 0x1805bb200: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1805bb210: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x477649f24c55ada6;

    // 0x1805bb227: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2903;

    // 0x1805bb23e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe676d7e0c412ccf;

    // 0x1805bb251: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe676d7e0c412cd0;

    // 0x1805bb25a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x1805bb25e: lea eax, [rsi + 0x28]
    *(bytes<0>*)<sym> = t412;

    // 0x1805bb261: and eax, 0xffffff
    *(bytes<0>*)<sym> = t413;

    // 0x1805bb272: cmp eax, 0x28
    *(bytes<0>*)<sym> = t414;

    // 0x1805bb278: add ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1805bb28e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t416;

    // 0x1805bb298: and r8d, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1805bb29b: add r8d, esi
    *(bytes<0>*)<sym> = t418;

    // 0x1805bb2b5: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v2940;

    // 0x1805bb2c3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t426;
    *(uint8_t*)0x7fff001fedf6 = t427;
    *(uint8_t*)0x7fff001fedf5 = t428;
    *(uint8_t*)0x7fff001fedf4 = t429;
    *(uint8_t*)0x7fff001fedf3 = t430;
    *(uint8_t*)0x7fff001fedf2 = t431;
    *(uint8_t*)0x7fff001fedf1 = t432;
    *(uint64_t*)0x7fff001fedf0 = v3139;

    // 0x1805bb2d3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa519e3d498d072f;

    // 0x1805bb2d9: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3173;

    // 0x1805bb2ec: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa519e3d498d0730;

    // 0x1805bb2f5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x1805bb390: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v3265;

    // 0x1805bb3a1: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1805bb3b7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t440;
    *(uint8_t*)0x7fff001fee06 = t441;
    *(uint8_t*)0x7fff001fee05 = t442;
    *(uint8_t*)0x7fff001fee04 = t443;
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint64_t*)0x7fff001fee00 = v3443;

    // 0x1805bb3fe: cmp r10, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x1805bb434: and esi, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1805bb436: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t449;
    *(uint8_t*)0x7fff001fedde = t450;
    *(uint8_t*)0x7fff001feddd = t451;
    *(uint8_t*)0x7fff001feddc = t452;
    *(uint8_t*)0x7fff001feddb = t453;
    *(uint8_t*)0x7fff001fedda = t454;
    *(uint8_t*)0x7fff001fedd9 = t455;
    *(uint64_t*)0x7fff001fedd8 = v3596;

    // 0x1805bb4fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c69a83743f57db5;

    // 0x1805bb52e: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3894;

    // 0x1805bb575: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t456;
    *(uint8_t*)0x7fff001fedb6 = t457;
    *(uint8_t*)0x7fff001fedb5 = t458;
    *(uint8_t*)0x7fff001fedb4 = t459;
    *(uint8_t*)0x7fff001fedb3 = t460;
    *(uint8_t*)0x7fff001fedb2 = t461;
    *(uint8_t*)0x7fff001fedb1 = t462;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x1805bb612: and ecx, edx
    *(bytes<0>*)<sym> = t463;

    // 0x1805bb614: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v4176;

    // 0x1805bb690: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4196;

    // 0x1805bb70b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1320243b5af0d110;

    // 0x1805bb71b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4491;

    // 0x1805bb725: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4509;

    // 0x1805bb72f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4522;

    // 0x1805bb73a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4540;

    // 0x1805bb744: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4555;

    // 0x1805bb756: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4582;

    // 0x1805bb76b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t471;
    *(uint8_t*)0x7fff001fee1e = t472;
    *(uint8_t*)0x7fff001fee1d = t473;
    *(uint8_t*)0x7fff001fee1c = t474;
    *(uint8_t*)0x7fff001fee1b = t475;
    *(uint8_t*)0x7fff001fee1a = t476;
    *(uint8_t*)0x7fff001fee19 = t477;
    *(uint64_t*)0x7fff001fee18 = v4618;

    // 0x1805bb796: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v4654;

    // 0x1805bb7c1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t485;
    *(uint8_t*)0x7fff001fedf6 = t486;
    *(uint8_t*)0x7fff001fedf5 = t487;
    *(uint8_t*)0x7fff001fedf4 = t488;
    *(uint8_t*)0x7fff001fedf3 = t489;
    *(uint8_t*)0x7fff001fedf2 = t490;
    *(uint8_t*)0x7fff001fedf1 = t491;
    *(uint64_t*)0x7fff001fedf0 = v4691;

    // 0x1805bb7c8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4710;

    // 0x1805bb7d0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t492;
    *(uint8_t*)0x7fff001fed8e = t493;
    *(uint8_t*)0x7fff001fed8d = t494;
    *(uint8_t*)0x7fff001fed8c = t495;
    *(uint8_t*)0x7fff001fed8b = t496;
    *(uint8_t*)0x7fff001fed8a = t497;
    *(uint8_t*)0x7fff001fed89 = t498;
    *(uint64_t*)0x7fff001fed88 = v4723;

    // 0x1805bb7db: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t499;
    *(uint8_t*)0x7fff001fed86 = t500;
    *(uint8_t*)0x7fff001fed85 = t501;
    *(uint8_t*)0x7fff001fed84 = t502;
    *(uint8_t*)0x7fff001fed83 = t503;
    *(uint8_t*)0x7fff001fed82 = t504;
    *(uint8_t*)0x7fff001fed81 = t505;
    *(uint64_t*)0x7fff001fed80 = v4736;

    // 0x1805bb7e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v4749;

    // 0x1805bb7f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v4762;

    // 0x1805bb80c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t520;
    *(uint8_t*)0x7fff001fed96 = t521;
    *(uint8_t*)0x7fff001fed95 = t522;
    *(uint8_t*)0x7fff001fed94 = t523;
    *(uint8_t*)0x7fff001fed93 = t524;
    *(uint8_t*)0x7fff001fed92 = t525;
    *(uint8_t*)0x7fff001fed91 = t526;
    *(uint64_t*)0x7fff001fed90 = v4777;

    // 0x1805bb81b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4792;

    // 0x1805bb87b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4890;

    // 0x1805bb8dc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x1805bb9ed: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t527;
    *(uint8_t*)0x7fff001fedfe = t528;
    *(uint8_t*)0x7fff001fedfd = t529;
    *(uint8_t*)0x7fff001fedfc = t530;
    *(uint8_t*)0x7fff001fedfb = t531;
    *(uint8_t*)0x7fff001fedfa = t532;
    *(uint8_t*)0x7fff001fedf9 = t533;
    *(uint64_t*)0x7fff001fedf8 = v5331;

    // 0x1805bb9f1: lea ecx, [r12 + 0x30]
    *(bytes<0>*)<sym> = t534;

    // 0x1805bb9f6: and ecx, 0x3fffff
    *(bytes<0>*)<sym> = t535;

    // 0x1805bba05: cmp ecx, 0x30
    *(bytes<0>*)<sym> = t536;

    // 0x1805bba0c: add edx, edi
    *(bytes<0>*)<sym> = t537;

    // 0x1805bba22: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t538;

    // 0x1805bba2c: and r9d, edi
    *(bytes<0>*)<sym> = t539;

    // 0x1805bba2f: add r9d, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x1805bba71: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v5331;

    // 0x1805bba74: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v5501;

    // 0x1805bba98: or ecx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x1805bbaa5: and r13d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1805bbafa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t550;
    *(uint8_t*)0x7fff001fee1e = t551;
    *(uint8_t*)0x7fff001fee1d = t552;
    *(uint8_t*)0x7fff001fee1c = t553;
    *(uint8_t*)0x7fff001fee1b = t554;
    *(uint8_t*)0x7fff001fee1a = t555;
    *(uint8_t*)0x7fff001fee19 = t556;
    *(uint64_t*)0x7fff001fee18 = v5657;

    // 0x1805bbb37: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t557;
    *(uint8_t*)0x7fff001fee7e = t558;
    *(uint8_t*)0x7fff001fee7d = t559;
    *(uint8_t*)0x7fff001fee7c = t560;
    *(uint8_t*)0x7fff001fee7b = t561;
    *(uint8_t*)0x7fff001fee7a = t562;
    *(uint8_t*)0x7fff001fee79 = t563;
    *(uint64_t*)0x7fff001fee78 = v5726;

    // 0x1805bbb56: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t564;
    *(uint8_t*)0x7fff001feebe = t565;
    *(uint8_t*)0x7fff001feebd = t566;
    *(uint8_t*)0x7fff001feebc = t567;
    *(uint8_t*)0x7fff001feebb = t568;
    *(uint8_t*)0x7fff001feeba = t569;
    *(uint8_t*)0x7fff001feeb9 = t570;
    *(uint64_t*)0x7fff001feeb8 = v5769;

    // 0x1805bbba9: mov qword ptr [r10 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t571;
    *(uint8_t*)0x7fff001feec6 = t572;
    *(uint8_t*)0x7fff001feec5 = t573;
    *(uint8_t*)0x7fff001feec4 = t574;
    *(uint8_t*)0x7fff001feec3 = t575;
    *(uint8_t*)0x7fff001feec2 = t576;
    *(uint8_t*)0x7fff001feec1 = t577;
    *(uint64_t*)0x7fff001feec0 = v5871;

    // 0x1805bbbb7: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t578;
    *(uint8_t*)0x7fff001feee6 = t579;
    *(uint8_t*)0x7fff001feee5 = t580;
    *(uint8_t*)0x7fff001feee4 = t581;
    *(uint8_t*)0x7fff001feee3 = t582;
    *(uint8_t*)0x7fff001feee2 = t583;
    *(uint8_t*)0x7fff001feee1 = t584;
    *(uint64_t*)0x7fff001feee0 = v5890;

    // 0x1805bbbdd: mov qword ptr [r10 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v5933;

    // 0x1805bbc37: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6038;

    // 0x1805d0737: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v6125;

    // 0x1805d0746: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t592;
    *(uint8_t*)0x7fff001fed8e = t593;
    *(uint8_t*)0x7fff001fed8d = t594;
    *(uint8_t*)0x7fff001fed8c = t595;
    *(uint8_t*)0x7fff001fed8b = t596;
    *(uint8_t*)0x7fff001fed8a = t597;
    *(uint8_t*)0x7fff001fed89 = t598;
    *(uint64_t*)0x7fff001fed88 = v6152;

    // 0x1805d0752: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t599;
    *(uint8_t*)0x7fff001fede6 = t600;
    *(uint8_t*)0x7fff001fede5 = t601;
    *(uint8_t*)0x7fff001fede4 = t602;
    *(uint8_t*)0x7fff001fede3 = t603;
    *(uint8_t*)0x7fff001fede2 = t604;
    *(uint8_t*)0x7fff001fede1 = t605;
    *(uint64_t*)0x7fff001fede0 = v6165;

    // 0x1805d075b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t606;
    *(uint8_t*)0x7fff001fed56 = t607;
    *(uint8_t*)0x7fff001fed55 = t608;
    *(uint8_t*)0x7fff001fed54 = t609;
    *(uint8_t*)0x7fff001fed53 = t610;
    *(uint8_t*)0x7fff001fed52 = t611;
    *(uint8_t*)0x7fff001fed51 = t612;
    *(uint64_t*)0x7fff001fed50 = v6178;

    // 0x1805d0767: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v6191;

    // 0x1805d0797: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7c736b1ce7003f1e;

    // 0x1805d079a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x3f;
    *(uint8_t*)0x7fff001fedce = 0x30;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x75;
    *(uint8_t*)0x7fff001fedcb = 0xa6;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0xcd;
    *(uint64_t*)0x7fff001fedc8 = v6206;

    // 0x1805d07b2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6249;

    // 0x1805d07ce: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t613;
    *(uint8_t*)0x7fff001feda6 = t614;
    *(uint8_t*)0x7fff001feda5 = t615;
    *(uint8_t*)0x7fff001feda4 = t616;
    *(uint8_t*)0x7fff001feda3 = t617;
    *(uint8_t*)0x7fff001feda2 = t618;
    *(uint8_t*)0x7fff001feda1 = t619;
    *(uint64_t*)0x7fff001feda0 = v6290;

    // 0x1805d07dc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6245;

    // 0x1805d07e6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6204;

    // 0x1805d07f5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t620;
    *(uint8_t*)0x7fff001fed4e = t621;
    *(uint8_t*)0x7fff001fed4d = t622;
    *(uint8_t*)0x7fff001fed4c = t623;
    *(uint8_t*)0x7fff001fed4b = t624;
    *(uint8_t*)0x7fff001fed4a = t625;
    *(uint8_t*)0x7fff001fed49 = t626;
    *(uint64_t*)0x7fff001fed48 = v6347;

    // 0x1805d0804: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t627;
    *(uint8_t*)0x7fff001fed46 = t628;
    *(uint8_t*)0x7fff001fed45 = t629;
    *(uint8_t*)0x7fff001fed44 = t630;
    *(uint8_t*)0x7fff001fed43 = t631;
    *(uint8_t*)0x7fff001fed42 = t632;
    *(uint8_t*)0x7fff001fed41 = t633;
    *(uint64_t*)0x7fff001fed40 = v6360;

    // 0x1805d0813: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v6373;

    // 0x1805d0822: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v6386;

    // 0x1805d0831: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t641;
    *(uint8_t*)0x7fff001fed96 = t642;
    *(uint8_t*)0x7fff001fed95 = t643;
    *(uint8_t*)0x7fff001fed94 = t644;
    *(uint8_t*)0x7fff001fed93 = t645;
    *(uint8_t*)0x7fff001fed92 = t646;
    *(uint8_t*)0x7fff001fed91 = t647;
    *(uint64_t*)0x7fff001fed90 = v6399;

    // 0x1805d0848: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t648;
    *(uint8_t*)0x7fff001fed36 = t649;
    *(uint8_t*)0x7fff001fed35 = t650;
    *(uint8_t*)0x7fff001fed34 = t651;
    *(uint8_t*)0x7fff001fed33 = t652;
    *(uint8_t*)0x7fff001fed32 = t653;
    *(uint8_t*)0x7fff001fed31 = t654;
    *(uint64_t*)0x7fff001fed30 = v6414;

    // 0x1805d08c1: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6412;

    // 0x1805d08cf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6495;

    // 0x1805d08d7: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6577;

    // 0x1805d08e4: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6533;

    // 0x1805d08ec: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v6115;

    // 0x1805d08f6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d08fe: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1805d0901: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0906: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1805d090b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d091a: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6699;

    // 0x1805d093d: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6782;

    // 0x1805d0945: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6800;

    // 0x1805d094f: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1805d0964: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0973: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0988: mov dword ptr [rbp - 0x5c], r9d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1805d098c: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0995: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1805d099d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d09b6: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d09da: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1805d0a19: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7160;

    // 0x1805d0a2b: cmp dword ptr [rbp - 0x40], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a3e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a4e: mov dword ptr [rbp - 0x54], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1805d0a51: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a6c: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1805d0a71: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a86: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d0a93: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1805d0ad3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t655;
    *(uint8_t*)0x7fff001fee16 = t656;
    *(uint8_t*)0x7fff001fee15 = t657;
    *(uint8_t*)0x7fff001fee14 = t658;
    *(uint8_t*)0x7fff001fee13 = t659;
    *(uint8_t*)0x7fff001fee12 = t660;
    *(uint8_t*)0x7fff001fee11 = t661;
    *(uint64_t*)0x7fff001fee10 = v7453;

    // 0x1805d0ad7: mov word ptr [rcx + r8], ax
    *(uint8_t*)0x1 = t661;
    *(uint8_t*)0x0 = t662;
    *(uint16_t*)0x0 = t663;

    // 0x1805d0b36: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff0c0 = v7539;

    // 0x1805d0b72: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7611;

    // 0x1805d0bae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7675;

    // 0x1805d0bea: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7739;

    // 0x1805d0c29: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7803;

    // 0x1805d0c65: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7867;

    // 0x1805d0ca4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7931;

    // 0x1805d0ddb: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8117;

    // 0x1805d0e52: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd419481642e73dbc;

    // 0x1805d0f66: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd03431bcdc109eff;

    // 0x1805d0fc3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t664;
    *(uint8_t*)0x7fff001fee0e = t665;
    *(uint8_t*)0x7fff001fee0d = t666;
    *(uint8_t*)0x7fff001fee0c = t667;
    *(uint8_t*)0x7fff001fee0b = t668;
    *(uint8_t*)0x7fff001fee0a = t669;
    *(uint8_t*)0x7fff001fee09 = t670;
    *(uint64_t*)0x7fff001fee08 = v8849;

    // 0x1805d0fde: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v8890;

    // 0x1805d0ffd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8934;

    // 0x1805d102a: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d1057: cmp dword ptr [rbp - 0x5c], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d1061: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d10a0: cmp dword ptr [rbp - 0x54], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d10bd: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t678;
    *(uint8_t*)0x7fff001fee46 = t679;
    *(uint8_t*)0x7fff001fee45 = t680;
    *(uint8_t*)0x7fff001fee44 = t681;
    *(uint8_t*)0x7fff001fee43 = t682;
    *(uint8_t*)0x7fff001fee42 = t683;
    *(uint8_t*)0x7fff001fee41 = t684;
    *(uint64_t*)0x7fff001fee40 = v9178;

    // 0x1805d10c4: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9191;

    // 0x1805d10cc: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t685;
    *(uint8_t*)0x7fff001fee7e = t686;
    *(uint8_t*)0x7fff001fee7d = t687;
    *(uint8_t*)0x7fff001fee7c = t688;
    *(uint8_t*)0x7fff001fee7b = t689;
    *(uint8_t*)0x7fff001fee7a = t690;
    *(uint8_t*)0x7fff001fee79 = t691;
    *(uint64_t*)0x7fff001fee78 = v8969;

    // 0x1805d10dc: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805d112d: mov qword ptr [r12 + 0x78], rdi
    *(uint64_t*)0x7fff001feeb8 = v9340;

    // 0x1805d1156: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t692;
    *(uint8_t*)0x7fff001feec6 = t693;
    *(uint8_t*)0x7fff001feec5 = t694;
    *(uint8_t*)0x7fff001feec4 = t695;
    *(uint8_t*)0x7fff001feec3 = t696;
    *(uint8_t*)0x7fff001feec2 = t697;
    *(uint8_t*)0x7fff001feec1 = t698;
    *(uint64_t*)0x7fff001feec0 = v9381;

    // 0x1805d116c: mov qword ptr [r12 + 0xb8], rdi
    *(uint64_t*)0x7fff001feef8 = v9414;

    // 0x1805d1189: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9449;

    // 0x1805d11a9: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9484;

    // 0x1805d11c6: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v9519;

    // 0x1805d11e6: mov qword ptr [r12 + 0x138], rsi
    *(uint64_t*)0x7fff001fef78 = v9554;

    // 0x1805d1203: mov qword ptr [r12 + 0x178], rsi
    *(uint64_t*)0x7fff001fefb8 = v9589;

    // 0x1805d120b: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v9320;

    // 0x1805d122e: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v9630;

    // 0x1805d124e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t699;
    *(uint8_t*)0x7fff001fefee = t700;
    *(uint8_t*)0x7fff001fefed = t701;
    *(uint8_t*)0x7fff001fefec = t702;
    *(uint8_t*)0x7fff001fefeb = t703;
    *(uint8_t*)0x7fff001fefea = t704;
    *(uint8_t*)0x7fff001fefe9 = t705;
    *(uint64_t*)0x7fff001fefe8 = v9661;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9752;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2415;
    *(uint8_t*)0x7fff001ff016 = v2416;
    *(uint8_t*)0x7fff001ff015 = v2417;
    *(uint8_t*)0x7fff001ff014 = v2418;
    *(uint8_t*)0x7fff001ff013 = v2419;
    *(uint8_t*)0x7fff001ff012 = v2420;
    *(uint8_t*)0x7fff001ff011 = v2421;
    *(uint8_t*)0x7fff001ff010 = v2422;
    *(uint8_t*)0x7fff001ff00f = v2401;
    *(uint8_t*)0x7fff001ff00e = v2402;
    *(uint8_t*)0x7fff001ff00d = v2403;
    *(uint8_t*)0x7fff001ff00c = v2404;
    *(uint8_t*)0x7fff001ff00b = v2405;
    *(uint8_t*)0x7fff001ff00a = v2406;
    *(uint8_t*)0x7fff001ff009 = v2407;
    *(uint128_t*)0x7fff001ff008 = v10168;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2365;
    *(uint8_t*)0x7fff001feff6 = v2366;
    *(uint8_t*)0x7fff001feff5 = v2367;
    *(uint8_t*)0x7fff001feff4 = v2368;
    *(uint8_t*)0x7fff001feff3 = v2369;
    *(uint8_t*)0x7fff001feff2 = v2370;
    *(uint8_t*)0x7fff001feff1 = v2371;
    *(uint8_t*)0x7fff001feff0 = v2372;
    *(uint8_t*)0x7fff001fefef = v5893;
    *(uint8_t*)0x7fff001fefee = v5894;
    *(uint8_t*)0x7fff001fefed = v5895;
    *(uint8_t*)0x7fff001fefec = v5896;
    *(uint8_t*)0x7fff001fefeb = v5897;
    *(uint8_t*)0x7fff001fefea = v5898;
    *(uint8_t*)0x7fff001fefe9 = v5899;
    *(uint128_t*)0x7fff001fefe8 = v10229;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2316;
    *(uint8_t*)0x7fff001fefd6 = v2317;
    *(uint8_t*)0x7fff001fefd5 = v2318;
    *(uint8_t*)0x7fff001fefd4 = v2319;
    *(uint8_t*)0x7fff001fefd3 = v2320;
    *(uint8_t*)0x7fff001fefd2 = v2321;
    *(uint8_t*)0x7fff001fefd1 = v2322;
    *(uint8_t*)0x7fff001fefcf = v9390;
    *(uint8_t*)0x7fff001fefce = v9391;
    *(uint8_t*)0x7fff001fefcd = v9392;
    *(uint8_t*)0x7fff001fefcc = v9393;
    *(uint8_t*)0x7fff001fefcb = v9394;
    *(uint8_t*)0x7fff001fefca = v9395;
    *(uint8_t*)0x7fff001fefc9 = v9396;
    *(uint128_t*)0x7fff001fefc8 = v10290;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x7f;
    *(uint8_t*)0x7fff001fef9a = 0xff;
    *(uint8_t*)0x7fff001fef99 = 0xb6;
    *(uint128_t*)0x7fff001fef98 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v9207;
    *(uint8_t*)0x7fff001fef86 = v9208;
    *(uint8_t*)0x7fff001fef85 = v9209;
    *(uint8_t*)0x7fff001fef84 = v9210;
    *(uint8_t*)0x7fff001fef83 = v9211;
    *(uint8_t*)0x7fff001fef82 = v9212;
    *(uint8_t*)0x7fff001fef81 = v9213;
    *(uint8_t*)0x7fff001fef7f = v2146;
    *(uint8_t*)0x7fff001fef7e = v2147;
    *(uint8_t*)0x7fff001fef7d = v2148;
    *(uint8_t*)0x7fff001fef7c = v2149;
    *(uint8_t*)0x7fff001fef7b = v2150;
    *(uint8_t*)0x7fff001fef7a = v2151;
    *(uint8_t*)0x7fff001fef79 = v2152;
    *(uint128_t*)0x7fff001fef78 = v10441;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v9194;
    *(uint8_t*)0x7fff001fef56 = v9195;
    *(uint8_t*)0x7fff001fef55 = v9196;
    *(uint8_t*)0x7fff001fef54 = v9197;
    *(uint8_t*)0x7fff001fef53 = v9198;
    *(uint8_t*)0x7fff001fef52 = v9199;
    *(uint8_t*)0x7fff001fef51 = v9200;
    *(uint8_t*)0x7fff001fef4f = v9181;
    *(uint8_t*)0x7fff001fef4e = v9182;
    *(uint8_t*)0x7fff001fef4d = v9183;
    *(uint8_t*)0x7fff001fef4c = v9184;
    *(uint8_t*)0x7fff001fef4b = v9185;
    *(uint8_t*)0x7fff001fef4a = v9186;
    *(uint8_t*)0x7fff001fef49 = v9187;
    *(uint128_t*)0x7fff001fef48 = v10532;

    // 0x1809727b2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef4f = t711;
    *(uint8_t*)0x7fff001fef4e = t712;
    *(uint8_t*)0x7fff001fef4d = t713;
    *(uint8_t*)0x7fff001fef4c = t714;
    *(uint8_t*)0x7fff001fef4b = t715;
    *(uint8_t*)0x7fff001fef4a = t716;
    *(uint8_t*)0x7fff001fef49 = t717;
    *(uint64_t*)0x7fff001fef48 = v10587;

    // 0x1809727c3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0ef = t718;
    *(uint8_t*)0x7fff001ff0ee = t719;
    *(uint8_t*)0x7fff001ff0ed = t720;
    *(uint8_t*)0x7fff001ff0ec = t721;
    *(uint8_t*)0x7fff001ff0eb = t722;
    *(uint8_t*)0x7fff001ff0ea = t723;
    *(uint8_t*)0x7fff001ff0e9 = t724;
    *(uint64_t*)0x7fff001ff0e8 = v10608;

    // 0x180b4944f: push rbp
    *(uint8_t*)0x7fff001fef37 = t725;
    *(uint8_t*)0x7fff001fef36 = t726;
    *(uint8_t*)0x7fff001fef35 = t727;
    *(uint8_t*)0x7fff001fef34 = t728;
    *(uint8_t*)0x7fff001fef33 = t729;
    *(uint8_t*)0x7fff001fef32 = t730;
    *(uint8_t*)0x7fff001fef31 = t731;
    *(uint64_t*)0x7fff001fef30 = v9748;

    // 0x180b494a6: cmp r14, rcx
    *(bytes<0>*)<sym> = t732;

    // 0x180b494a9: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef2d = t733;
    *(uint8_t*)0x7fff001fef2d = t733;

    // 0x180b494ba: cmp r14, rcx
    *(bytes<0>*)<sym> = t734;

    // 0x180b494c1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fef18 = v10745;

    // 0x180b494d1: cmp r14, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x180b494d7: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fef20 = t736;

    // 0x180b494e4: cmp r14, rcx
    *(bytes<0>*)<sym> = t737;

    // 0x180b494ef: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v10796;

    // 0x180b494f9: movzx r9d, cl
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x180b49507: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fee97 = t740;
    *(uint8_t*)0x7fff001fee96 = t741;
    *(uint8_t*)0x7fff001fee95 = t742;
    *(uint8_t*)0x7fff001fee94 = t743;
    *(uint8_t*)0x7fff001fee93 = t744;
    *(uint8_t*)0x7fff001fee92 = t745;
    *(uint8_t*)0x7fff001fee91 = t746;
    *(uint64_t*)0x7fff001fee90 = v10669;

    // 0x180b495f7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x740d081935949f80;

    // 0x180b49661: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v11133;

    // 0x180b4966e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x7f;
    *(uint8_t*)0x7fff001fee72 = 0xff;
    *(uint8_t*)0x7fff001fee71 = 0xb6;
    *(uint64_t*)0x7fff001fee70 = v11248;

    // 0x180b49693: cmp r14, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x180b49696: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef2e = t748;
    *(uint8_t*)0x7fff001fef2e = t748;

    // 0x180b496a6: cmp r14, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x180b496de: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feeff = t750;
    *(uint8_t*)0x7fff001feefe = t751;
    *(uint8_t*)0x7fff001feefd = t752;
    *(uint8_t*)0x7fff001feefc = t753;
    *(uint8_t*)0x7fff001feefb = t754;
    *(uint8_t*)0x7fff001feefa = t755;
    *(uint8_t*)0x7fff001feef9 = t756;
    *(uint64_t*)0x7fff001feef8 = v11363;

    // 0x180b496e7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v11376;

    // 0x180b496f3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v11389;

    // 0x180b49702: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v11402;

    // 0x180b49711: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11415;

    // 0x180b49720: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v11428;

    // 0x180b4972f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v11441;

    // 0x180b49741: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v11456;

    // 0x180b497c7: mov ebx, r14d
    *(bytes<0>*)<sym> = t757;

    // 0x180b497cd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2f = t758;

    // 0x180b497d0: mov r10d, r14d
    *(bytes<0>*)<sym> = t757;

    // 0x180b497d3: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fef0f = t759;
    *(uint8_t*)0x7fff001fef0e = t760;
    *(uint8_t*)0x7fff001fef0d = t761;
    *(uint8_t*)0x7fff001fef0c = t762;
    *(uint8_t*)0x7fff001fef0b = t763;
    *(uint8_t*)0x7fff001fef0a = t764;
    *(uint8_t*)0x7fff001fef09 = t765;
    *(uint64_t*)0x7fff001fef08 = v10673;

    // 0x180b497d7: and r10d, edi
    *(bytes<0>*)<sym> = t766;

    // 0x180b497da: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fef17 = t767;
    *(uint8_t*)0x7fff001fef16 = t768;
    *(uint8_t*)0x7fff001fef15 = t769;
    *(uint8_t*)0x7fff001fef14 = t770;
    *(uint8_t*)0x7fff001fef13 = t771;
    *(uint8_t*)0x7fff001fef12 = t772;
    *(uint8_t*)0x7fff001fef11 = t773;
    *(uint64_t*)0x7fff001fef10 = v11643;

    // 0x180b497f2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0xca;
    *(uint8_t*)0x7fff001feebe = 0x53;
    *(uint8_t*)0x7fff001feebd = 0xaf;
    *(uint8_t*)0x7fff001feebc = 0xed;
    *(uint8_t*)0x7fff001feebb = 0x57;
    *(uint8_t*)0x7fff001feeba = 0x7d;
    *(uint8_t*)0x7fff001feeb9 = 0xe7;
    *(uint64_t*)0x7fff001feeb8 = v11675;

    // 0x180b4984a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001feec7 = 0x19;
    *(uint8_t*)0x7fff001feec6 = 0x4f;
    *(uint8_t*)0x7fff001feec5 = 0x59;
    *(uint8_t*)0x7fff001feec4 = 0x2d;
    *(uint8_t*)0x7fff001feec3 = 0xb2;
    *(uint8_t*)0x7fff001feec2 = 0x12;
    *(uint8_t*)0x7fff001feec1 = 0x3d;
    *(uint64_t*)0x7fff001feec0 = v11773;

    // 0x180b49946: mov edi, r14d
    *(bytes<0>*)<sym> = t757;

    // 0x180b49949: mov ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t736;

    // 0x180b4994c: and edi, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x180b4994e: movzx edi, dil
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x180b49952: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fef07 = t777;
    *(uint8_t*)0x7fff001fef06 = t778;
    *(uint8_t*)0x7fff001fef05 = t779;
    *(uint8_t*)0x7fff001fef04 = t780;
    *(uint8_t*)0x7fff001fef03 = t781;
    *(uint8_t*)0x7fff001fef02 = t782;
    *(uint8_t*)0x7fff001fef01 = t783;
    *(uint64_t*)0x7fff001fef00 = v12099;

    // 0x180b49963: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x7f;
    *(uint8_t*)0x7fff001feed4 = 0xff;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x1f;
    *(uint8_t*)0x7fff001feed1 = 0xef;
    *(uint64_t*)0x7fff001feed0 = v10564;

    // 0x180b49981: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12009;

    // 0x180b499a6: mov r9d, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x180b499b8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4d9f2693c1ae5fd5;

    // 0x180b499f0: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v12290;

    // 0x180b49b10: movzx ecx, cl
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x180b49b13: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef27 = t787;
    *(uint8_t*)0x7fff001fef26 = t788;
    *(uint8_t*)0x7fff001fef25 = t789;
    *(uint8_t*)0x7fff001fef24 = t790;
    *(uint8_t*)0x7fff001fef23 = t791;
    *(uint8_t*)0x7fff001fef22 = t792;
    *(uint8_t*)0x7fff001fef21 = t793;
    *(uint64_t*)0x7fff001fef20 = v12650;

    // 0x180b49b8b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v12683;

    // 0x180b49b99: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001feee7 = t794;
    *(uint8_t*)0x7fff001feee6 = t795;
    *(uint8_t*)0x7fff001feee5 = t796;
    *(uint8_t*)0x7fff001feee4 = t797;
    *(uint8_t*)0x7fff001feee3 = t798;
    *(uint8_t*)0x7fff001feee2 = t799;
    *(uint8_t*)0x7fff001feee1 = t800;
    *(uint64_t*)0x7fff001feee0 = v12849;

    // 0x180b49bb2: cmp eax, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b49bcb: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b49c36: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef17 = t801;
    *(uint8_t*)0x7fff001fef16 = t802;
    *(uint8_t*)0x7fff001fef15 = t803;
    *(uint8_t*)0x7fff001fef14 = t804;
    *(uint8_t*)0x7fff001fef13 = t771;
    *(uint8_t*)0x7fff001fef12 = t772;
    *(uint8_t*)0x7fff001fef11 = t773;
    *(uint64_t*)0x7fff001fef10 = v13045;

    // 0x180b49c67: movzx r8d, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t758;
    *(bytes<0>*)<sym> = t805;

    // 0x180b49c6f: and edx, 1
    *(bytes<0>*)<sym> = t806;

    // 0x180b49c87: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fef4f = t807;
    *(uint8_t*)0x7fff001fef4e = t808;
    *(uint8_t*)0x7fff001fef4d = t809;
    *(uint8_t*)0x7fff001fef4c = t810;
    *(uint8_t*)0x7fff001fef4b = t811;
    *(uint8_t*)0x7fff001fef4a = t812;
    *(uint8_t*)0x7fff001fef49 = t813;
    *(uint64_t*)0x7fff001fef48 = v12857;

    // 0x180b49c8b: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fef57 = t814;
    *(uint8_t*)0x7fff001fef56 = t815;
    *(uint8_t*)0x7fff001fef55 = t816;
    *(uint8_t*)0x7fff001fef54 = t817;
    *(uint8_t*)0x7fff001fef53 = t818;
    *(uint8_t*)0x7fff001fef52 = t819;
    *(uint8_t*)0x7fff001fef51 = t820;
    *(uint64_t*)0x7fff001fef50 = v13101;

    // 0x180b49c9a: movzx r9d, r9b
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x180b49cab: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001fefef = t823;
    *(uint8_t*)0x7fff001fefee = t824;
    *(uint8_t*)0x7fff001fefed = t825;
    *(uint8_t*)0x7fff001fefec = t826;
    *(uint8_t*)0x7fff001fefeb = t827;
    *(uint8_t*)0x7fff001fefea = t828;
    *(uint8_t*)0x7fff001fefe9 = t829;
    *(uint64_t*)0x7fff001fefe8 = v13217;

    // 0x180b49cca: movzx esi, sil
    *(bytes<0>*)<sym> = t830;
    *(bytes<0>*)<sym> = t831;

    // 0x180b49cce: and esi, r8d
    *(bytes<0>*)<sym> = t832;

    // 0x180b49cd1: and esi, 1
    *(bytes<0>*)<sym> = t833;

    // 0x180b49cfd: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v13308;

    // 0x180b49d87: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001ff047 = t834;
    *(uint8_t*)0x7fff001ff046 = t835;
    *(uint8_t*)0x7fff001ff045 = t836;
    *(uint8_t*)0x7fff001ff044 = t837;
    *(uint8_t*)0x7fff001ff043 = t838;
    *(uint8_t*)0x7fff001ff042 = t839;
    *(uint8_t*)0x7fff001ff041 = t840;
    *(uint64_t*)0x7fff001ff040 = v13444;

    // 0x180b49db2: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v13479;

    // 0x180b49dd5: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v13524;

    // 0x180b49e86: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff0e7 = t841;
    *(uint8_t*)0x7fff001ff0e6 = t842;
    *(uint8_t*)0x7fff001ff0e5 = t843;
    *(uint8_t*)0x7fff001ff0e4 = t844;
    *(uint8_t*)0x7fff001ff0e3 = t845;
    *(uint8_t*)0x7fff001ff0e2 = t846;
    *(uint8_t*)0x7fff001ff0e1 = t847;
    *(uint64_t*)0x7fff001ff0e0 = v13701;

    // 0x18039d2aa: call 0x180390039
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x1;
    *(uint8_t*)0x7fff001fef43 = 0x80;
    *(uint8_t*)0x7fff001fef42 = 0x39;
    *(uint8_t*)0x7fff001fef41 = 0xd2;
    *(uint64_t*)0x7fff001fef40 = 0x18039d2af;
```
