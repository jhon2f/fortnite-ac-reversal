# Devirtualized pseudocode — chain driver_1403d2da6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2da6` |
| seed | `0xceb5cb99d7f590ae` |
| insns_emulated | `4000` |
| expected_insns | `2465` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b70929` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2160 |
| raw mem_writes | 5360 |
| stmts after lifting | 4654 |
| constant-only writes before fold | 3103 |
| constant-only writes after fold  | 3103 |
| byte-stores coalesced | 252 |
| stmts killed by DCE | 2079 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.04 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b7092b
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2805)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v2937 - v2867)
    t4 = (v2981 - v2867)
    t5 = (v3234 & v3232)
    t6 = (0x14c + v3083)
    t7 = (v3243 & v3232)
    t8 = (v3252 >> 0x26)
    t9 = zext<?>(v3269)
   t10 = (v3270 << 0x26)
   t11 = (v3278 | v3245)
   t12 = zext<?>(v3292)
   t13 = concat(extract<63:8>(v3293), 0x1)
   t14 = (v3302 - v3285)
   t15 = zext<?>(v3331)
   t16 = zext<?>(v3336)
   t17 = (v3344 >> 0x17)
   t18 = concat(0x0, ((v3373 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3381)
   t20 = (v3390 << 0x17)
   t21 = (v3337 | v3392)
   t22 = (v3406 >> 0x2e)
   t23 = concat(0x0, ((v3427 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3431)
   t25 = zext<?>(v3439)
   t26 = (v3440 << 0x2e)
   t27 = (v3399 & v3455)
   t28 = (v3457 - v3285)
   t29 = (v3464 + v3448)
   t30 = (v3285 + v3325)
   t31 = (v3472 - v3325)
   t32 = (v3612 & v3232)
   t33 = (0x8 + v2935)
   t34 = (v3621 & v3232)
   t35 = (v3630 >> 0x26)
   t36 = zext<?>(v3647)
   t37 = (v3648 << 0x26)
   t38 = (v3656 | v3623)
   t39 = (v3670 - v3663)
   t40 = zext<?>(v3684)
   t41 = zext<?>(v3689)
   t42 = (v3697 >> 0x17)
   t43 = concat(0x0, ((v3715 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3723)
   t45 = (v3732 << 0x17)
   t46 = (v3690 | v3734)
   t47 = (v2935 >> 0x2e)
   t48 = concat(0x0, ((v3767 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3771)
   t50 = zext<?>(v3779)
   t51 = (v3780 << 0x2e)
   t52 = (v3741 & v3795)
   t53 = (v3797 - v3663)
   t54 = (v3804 + v3788)
   t55 = (v3663 + v3680)
   t56 = (v3812 - v3680)
   t57 = zext<?>(v3842)
   t58 = zext<?>(v3845)
   t59 = zext<?>(v3862)
   t60 = zext<?>(v3865)
   t61 = (v3873 >> 0x1e)
   t62 = zext<?>(v3893)
   t63 = zext<?>(v3896)
   t64 = zext<?>(v3921)
   t65 = zext<?>(v3924)
   t66 = (v3925 << 0x1e)
   t67 = (v3866 | v3935)
   t68 = zext<?>(v3949)
   t69 = (v3083 >> 0x3c)
   t70 = zext<?>(v3983)
   t71 = concat(extract<63:8>(v3984), (extract<7:0>(v3957) + zext<?>(v3977)))
   t72 = zext<?>(v4008)
   t73 = (v4009 << 0x3c)
   t74 = (v3942 & v4018)
   t75 = (v4020 - v2867)
   t76 = (v4027 + v4011)
   t77 = (v4166 - v4168)
   t78 = (v4184 - v4168)
   t79 = (v4186 - v4180)
   t80 = (v4180 + v4168)
   t81 = (v5088 - v5090)
   t82 = (v5092 - v5079)
   t83 = (v5119 + v5111)
   t84 = (v5079 + v5090)
   t85 = (v5135 + v5131)
   t86 = zext<?>(v5164)
   t87 = zext<?>(v5169)
   t88 = zext<?>(v5185)
   t89 = (v5186 << 0x1e)
   t90 = (v5170 | v5196)
   t91 = zext<?>(v5210)
   t92 = concat(extract<63:8>(v5226), (extract<7:0>(v5226) + zext<?>(v5220)))
   t93 = zext<?>(v5237)
   t94 = (v5238 << 0x3c)
   t95 = (v5203 & v5247)
   t96 = (v5249 | v5240)
   t97 = (v5263 - v5256)
   t98 = (v5804 - v5797)
   t99 = (v5814 + v5806)
  t100 = (v5797 + v3165)
  t101 = (v5828 + v5824)
  t102 = (v8268 ^ v8264)
  t103 = (v8270 * v8264)
  t104 = (v8281 >> 0x3c)
  t105 = (v8290 >> 0x20)
  t106 = (v8292 >> (zext<64>(extract<7:0>(v8283)) & 0x3f))
  t107 = (v8299 ^ v8277)
  t108 = (v8317 ^ v8315)
  t109 = (v8319 * v8315)
  t110 = (v8330 >> 0x3c)
  t111 = (v8339 >> 0x20)
  t112 = (v8341 >> (zext<64>(extract<7:0>(v8332)) & 0x3f))
  t113 = (v8313 * v8264)
  t114 = (v8348 ^ v8326)
  t115 = (v8359 * v8315)
  t116 = (v8372 ^ v8370)
  t117 = (v8374 * v8370)
  t118 = (v8385 >> 0x3c)
  t119 = (v8394 >> 0x20)
  t120 = (v8396 >> (zext<64>(extract<7:0>(v8387)) & 0x3f))
  t121 = (v8403 ^ v8381)
  t122 = (v8410 * v8370)
  t123 = (v8355 ^ v8366)
  t124 = (v8439 + v8421)
  t125 = (v8417 ^ v8366)
  t126 = concat(0x0, ((v8464 == 1) ? 0x1 : 0x0))
  t127 = (v8474 ^ v8472)
  t128 = (v8476 * v8472)
  t129 = (v8487 >> 0x3c)
  t130 = (v8496 >> 0x20)
  t131 = (v8498 >> (zext<64>(extract<7:0>(v8489)) & 0x3f))
  t132 = (v8505 ^ v8483)
  t133 = (v8512 * v8472)
  t134 = (v8519 ^ v8366)
  t135 = concat(0x0, ((v8545 == 1) ? 0x1 : 0x0))
  t136 = (v8564 ^ v8562)
  t137 = (v8566 * v8562)
  t138 = (v8577 >> 0x3c)
  t139 = (v8573 >> 0x20)
  t140 = (v8588 >> (zext<64>(extract<7:0>(v8581)) & 0x3f))
  t141 = (v8595 ^ v8579)
  t142 = (v8602 * v8562)
  t143 = (v8609 ^ v8366)
  t144 = zext<?>(v8620)
  t145 = concat(extract<63:8>(v8621), (((v8545 == 1) ? 0x1 : 0x0) & ((v8464 == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, ((v8645 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v8649)
  t148 = zext<?>(v8766)
  t149 = zext<?>(v8769)
  t150 = (v8441 * v8770)
  t151 = (v8805 - v8788)
  t152 = concat(extract<63:8>(v8621), 0x0)
  t153 = zext<?>(v9031)
  t154 = concat(extract<63:8>(v9032), 0x0)
  t155 = (v9176 - v9168)
  t156 = (v9186 + v9178)
  t157 = -(v9367)
  t158 = (v9377 - v9260)
  t159 = concat(extract<63:8>(v9260), 0x1)
  t160 = (v10010 + v10000)
  t161 = (v10080 + v10072)
  t162 = (v10094 ^ v10090)
  t163 = (v10096 * v10090)
  t164 = (v10107 >> 0x3c)
  t165 = (v10116 >> 0x20)
  t166 = (v10118 >> (zext<64>(extract<7:0>(v10109)) & 0x3f))
  t167 = (v10134 ^ v10132)
  t168 = (v10136 * v10132)
  t169 = (v10147 >> 0x3c)
  t170 = (v10156 >> 0x20)
  t171 = (v10158 >> (zext<64>(extract<7:0>(v10149)) & 0x3f))
  t172 = (v10125 ^ v10103)
  t173 = (v10172 * v10090)
  t174 = (v10165 ^ v10143)
  t175 = (v10183 * v10132)
  t176 = (v10190 ^ v10179)
  t177 = (v10201 ^ v10194)
  t178 = (v10212 ^ v10210)
  t179 = (v10214 * v10210)
  t180 = (v10225 >> 0x3c)
  t181 = (v10234 >> 0x20)
  t182 = (v10236 >> (zext<64>(extract<7:0>(v10227)) & 0x3f))
  t183 = (v10243 ^ v10221)
  t184 = (v10250 * v10210)
  t185 = (v10257 ^ v10179)
  t186 = (v10268 ^ v10261)
  t187 = (v10279 ^ v10277)
  t188 = (v10281 * v10277)
  t189 = (v10292 >> 0x3c)
  t190 = (v10301 >> 0x20)
  t191 = (v10303 >> (zext<64>(extract<7:0>(v10294)) & 0x3f))
  t192 = (v10270 | v10203)
  t193 = (v10310 ^ v10288)
  t194 = (v10324 * v10277)
  t195 = (v10331 ^ v10179)
  t196 = (v10342 ^ v10335)
  t197 = (v10344 | v10317)
  t198 = concat(0x0, ((v10393 == 1) ? 0x1 : 0x0))
  t199 = (v10412 ^ v10410)
  t200 = (v10414 * v10410)
  t201 = (v10425 >> 0x3c)
  t202 = (v10434 >> 0x20)
  t203 = (v10436 >> (zext<64>(extract<7:0>(v10427)) & 0x3f))
  t204 = (v10443 ^ v10421)
  t205 = (v10450 * v10410)
  t206 = (v10457 ^ v10179)
  t207 = (v10479 - v10481)
  t208 = (v10515 + v10507)
  t209 = (v10525 + v3031)
  t210 = zext<?>(v10559)
  t211 = (v10607 * v10603)
  t212 = (v10609 - v10613)
  t213 = (v10615 * v8770)
  t214 = (v10623 + v10613)
  t215 = -(v10627)
  t216 = -(v10699)
  t217 = (v10605 - v10699)
  t218 = (v11019 - v11017)
  t219 = (v11170 & v11172)
  t220 = (v11160 & v11172)
  t221 = (v11197 >> 0x26)
  t222 = zext<?>(v11208)
  t223 = zext<?>(v11224)
  t224 = zext<?>(v11248)
  t225 = (v11249 << 0x26)
  t226 = (v11280 - v11264)
  t227 = concat(extract<63:8>(v11181), 0x1)
  t228 = zext<?>(v11355)
  t229 = zext<?>(v11363)
  t230 = zext<?>(v11387)
  t231 = (v11404 >> 0x17)
  t232 = zext<?>(v11433)
  t233 = zext<?>(v11436)
  t234 = concat(0x0, (((~(v11453) & ~(v11457)) == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v11470) & ~(v11474)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v11478)
  t237 = zext<?>(v11489)
  t238 = zext<?>(v11497)
  t239 = zext<?>(v11506)
  t240 = zext<?>(v11515)
  t241 = (v11507 << 0x17)
  t242 = (v11537 >> 0x2e)
  t243 = zext<?>(v11555)
  t244 = concat(0x0, (((~(v11572) & ~(v11576)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v11580)
  t246 = concat(0x0, ((v11601 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v11605)
  t248 = zext<?>(v11613)
  t249 = concat(0x0, (((~(v11630) & ~(v11634)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v11638)
  t251 = zext<?>(v11647)
  t252 = concat(0x0, ((v11668 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v11672)
  t254 = zext<?>(v11680)
  t255 = zext<?>(v11688)
  t256 = zext<?>(v11699)
  t257 = zext<?>(v11708)
  t258 = zext<?>(v11717)
  t259 = (v11530 & v11726)
  t260 = (v11718 << 0x2e)
  t261 = (v11728 | v11735)
  t262 = (v11760 - v11264)
  t263 = (v11762 - v11349)
  t264 = (v11782 + v11264)
  t265 = (v11819 * v8770)
  t266 = (v11827 + v11817)
  t267 = -(v11839)
  t268 = -(v14754)
  t269 = (v14857 - v14859)
  t270 = zext<?>(v14892)
  t271 = concat(extract<63:8>(v14893), (((v8645 == 1) ? 0x1 : 0x0) & ((v8464 == 1) ? 0x1 : 0x0)))
  t272 = zext<?>(v14903)
  t273 = zext<?>(v14908)
  t274 = (v15172 + v15174)
  t275 = (v15176 + 0xd1d70)
  t276 = concat(extract<63:8>(v15490), 0x1)
  t277 = zext<?>(v15609)
  t278 = (v15768 - v15766)
  t279 = (v15780 * v15770)
  t280 = -(v15766)
  t281 = (v15766 + v15782)
  t282 = (v15788 - v15782)
  t283 = (v15770 - v15782)
  t284 = (v15929 - v15927)
  t285 = (v15939 + v15931)
  t286 = (v15963 - v15955)
  t287 = (v15981 - v15979)
  t288 = (v15991 + v15983)
  t289 = (v16001 - v15955)
  t290 = (v16033 + v16025)
  t291 = (v15979 + v3031)
  t292 = (v16059 + v16051)
  t293 = (v16083 * v15778)
  t294 = (v16108 + v16093)
  t295 = (v16091 * v16122)
  t296 = (v16136 + v16128)
  t297 = (v16122 + v16150)
  t298 = (v16172 + v16180)
  t299 = (v16196 + v16188)
  t300 = (v16210 + v16180)
  t301 = (v16124 + v3098)
  t302 = (v16286 + v16278)
  t303 = (v16288 + v15184)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2792)
  t389 = extract<55:48>(v2792)
  t390 = extract<47:40>(v2792)
  t391 = extract<39:32>(v2792)
  t392 = extract<31:24>(v2792)
  t393 = extract<23:16>(v2792)
  t394 = extract<15:8>(v2792)
  t395 = extract<63:56>(v2981)
  t396 = extract<55:48>(v2981)
  t397 = extract<47:40>(v2981)
  t398 = extract<39:32>(v2981)
  t399 = extract<31:24>(v2981)
  t400 = extract<23:16>(v2981)
  t401 = extract<15:8>(v2981)
  t402 = extract<63:56>(v3044)
  t403 = extract<55:48>(v3044)
  t404 = extract<47:40>(v3044)
  t405 = extract<39:32>(v3044)
  t406 = extract<31:24>(v3044)
  t407 = extract<23:16>(v3044)
  t408 = extract<15:8>(v3044)
  t409 = extract<63:56>(v3057)
  t410 = extract<55:48>(v3057)
  t411 = extract<47:40>(v3057)
  t412 = extract<39:32>(v3057)
  t413 = extract<31:24>(v3057)
  t414 = extract<23:16>(v3057)
  t415 = extract<15:8>(v3057)
  t416 = extract<63:56>(v3126)
  t417 = extract<55:48>(v3126)
  t418 = extract<47:40>(v3126)
  t419 = extract<39:32>(v3126)
  t420 = extract<31:24>(v3126)
  t421 = extract<23:16>(v3126)
  t422 = extract<15:8>(v3126)
  t423 = extract<63:56>(v3152)
  t424 = extract<55:48>(v3152)
  t425 = extract<47:40>(v3152)
  t426 = extract<39:32>(v3152)
  t427 = extract<31:24>(v3152)
  t428 = extract<23:16>(v3152)
  t429 = extract<15:8>(v3152)
  t430 = extract<63:56>(v3165)
  t431 = extract<55:48>(v3165)
  t432 = extract<47:40>(v3165)
  t433 = extract<39:32>(v3165)
  t434 = extract<31:24>(v3165)
  t435 = extract<23:16>(v3165)
  t436 = extract<15:8>(v3165)
  t437 = extract<63:56>(v3178)
  t438 = extract<55:48>(v3178)
  t439 = extract<47:40>(v3178)
  t440 = extract<39:32>(v3178)
  t441 = extract<31:24>(v3178)
  t442 = extract<23:16>(v3178)
  t443 = extract<15:8>(v3178)
  t444 = extract<63:56>(v3217)
  t445 = extract<55:48>(v3217)
  t446 = extract<47:40>(v3217)
  t447 = extract<39:32>(v3217)
  t448 = extract<31:24>(v3217)
  t449 = extract<23:16>(v3217)
  t450 = extract<15:8>(v3217)
  t451 = (v3245 - v3236)
  t452 = (extract<31:0>(v3254) + zext<?>(v3263))
  t453 = extract<31:0>(v2827)
  t454 = extract<31:0>((v3083 + v3329))
  t455 = (v3331 & 0x7fffff)
  t456 = (v3336 - 0x2a4)
  t457 = (extract<31:0>(v3346) + extract<31:0>(v3379))
  t458 = (v3381 & 0x7fffff)
  t459 = (extract<31:0>(v3429) & extract<31:0>(v3379))
  t460 = (v3431 + extract<31:0>(v3408))
  t461 = (v3623 - v3614)
  t462 = (extract<31:0>(v3632) + zext<?>(v3641))
  t463 = extract<31:0>((0x10 + v2935))
  t464 = (v3684 & 0x7fffff)
  t465 = (v3689 - 0x10)
  t466 = (extract<31:0>(v3699) + extract<31:0>(v3721))
  t467 = (v3723 & 0x7fffff)
  t468 = (extract<31:0>(v3769) & extract<31:0>(v3721))
  t469 = (v3771 + extract<31:0>(v3748))
  t470 = extract<31:0>(v3083)
  t471 = (v3842 & 0x3fffffff)
  t472 = extract<31:24>(v3845)
  t473 = extract<23:16>(v3845)
  t474 = extract<15:8>(v3845)
  t475 = extract<31:0>((0x2b4 + v3083))
  t476 = (v3862 & 0x3fffffff)
  t477 = extract<63:56>(v3083)
  t478 = extract<55:48>(v3083)
  t479 = extract<47:40>(v3083)
  t480 = extract<39:32>(v3083)
  t481 = extract<31:24>(v3083)
  t482 = extract<23:16>(v3083)
  t483 = extract<15:8>(v3083)
  t484 = extract<31:0>(v3886)
  t485 = (v3893 & 0x3fffffff)
  t486 = extract<31:24>(v3896)
  t487 = extract<23:16>(v3896)
  t488 = extract<15:8>(v3896)
  t489 = (v3865 - v3845)
  t490 = (v3921 + zext<?>(v3915))
  t491 = (v3924 & 0x3fffffff)
  t492 = extract<63:56>(v3957)
  t493 = extract<55:48>(v3957)
  t494 = extract<47:40>(v3957)
  t495 = extract<39:32>(v3957)
  t496 = extract<31:24>(v3957)
  t497 = extract<23:16>(v3957)
  t498 = extract<15:8>(v3957)
  t499 = (v3949 - v3896)
  t500 = extract<31:0>(v3957)
  t501 = (extract<7:0>(v3957) + zext<?>(v3977))
  t502 = zext<?>(v4007)
  t503 = extract<63:56>(v5092)
  t504 = extract<55:48>(v5092)
  t505 = extract<47:40>(v5092)
  t506 = extract<39:32>(v5092)
  t507 = extract<31:24>(v5092)
  t508 = extract<23:16>(v5092)
  t509 = extract<15:8>(v5092)
  t510 = extract<63:56>(v5143)
  t511 = extract<55:48>(v5143)
  t512 = extract<47:40>(v5143)
  t513 = extract<39:32>(v5143)
  t514 = extract<31:24>(v5143)
  t515 = extract<23:16>(v5143)
  t516 = extract<15:8>(v5143)
  t517 = extract<31:0>((0x2c4 + v5162))
  t518 = (v5164 & 0x3fffffff)
  t519 = (v5169 - v3845)
  t520 = (extract<31:0>(v3886) + zext<?>(v5179))
  t521 = (v5185 & 0x3fffffff)
  t522 = (v5210 - v3896)
  t523 = (extract<7:0>(v5226) + zext<?>(v5220))
  t524 = zext<?>(v5236)
  t525 = extract<63:56>(v5256)
  t526 = extract<55:48>(v5256)
  t527 = extract<47:40>(v5256)
  t528 = extract<39:32>(v5256)
  t529 = extract<31:24>(v5256)
  t530 = extract<23:16>(v5256)
  t531 = extract<15:8>(v5256)
  t532 = extract<63:56>(v5284)
  t533 = extract<55:48>(v5284)
  t534 = extract<47:40>(v5284)
  t535 = extract<39:32>(v5284)
  t536 = extract<31:24>(v5284)
  t537 = extract<23:16>(v5284)
  t538 = extract<15:8>(v5284)
  t539 = extract<63:56>(v5836)
  t540 = extract<55:48>(v5836)
  t541 = extract<47:40>(v5836)
  t542 = extract<39:32>(v5836)
  t543 = extract<31:24>(v5836)
  t544 = extract<23:16>(v5836)
  t545 = extract<15:8>(v5836)
  t546 = extract<63:56>(v8421)
  t547 = extract<55:48>(v8421)
  t548 = extract<47:40>(v8421)
  t549 = extract<39:32>(v8421)
  t550 = extract<31:24>(v8421)
  t551 = extract<23:16>(v8421)
  t552 = extract<15:8>(v8421)
  t553 = (v8449 - v8456)
  t554 = ((v8464 == 1) ? 0x1 : 0x0)
  t555 = (v8523 - v8530)
  t556 = extract<31:0>(v8549)
  t557 = (v8613 - v8630)
  t558 = extract<31:0>(v8647)
  t559 = ((v8645 == 1) ? 0x1 : 0x0)
  t560 = (((v8545 == 1) ? 0x1 : 0x0) & ((v8464 == 1) ? 0x1 : 0x0))
  t561 = zext<?>(v8765)
  t562 = (v8766 & v8649)
  t563 = extract<63:56>(v8770)
  t564 = extract<55:48>(v8770)
  t565 = extract<47:40>(v8770)
  t566 = extract<39:32>(v8770)
  t567 = extract<31:24>(v8769)
  t568 = extract<23:16>(v8769)
  t569 = extract<15:8>(v8769)
  t570 = extract<31:0>(v8859)
  t571 = extract<63:56>(v9260)
  t572 = extract<55:48>(v9260)
  t573 = extract<47:40>(v9260)
  t574 = extract<39:32>(v9260)
  t575 = extract<31:24>(v9260)
  t576 = extract<23:16>(v9260)
  t577 = extract<15:8>(v9260)
  t578 = extract<63:56>(v10461)
  t579 = extract<55:48>(v10461)
  t580 = extract<47:40>(v10461)
  t581 = extract<39:32>(v10461)
  t582 = extract<31:24>(v10461)
  t583 = extract<23:16>(v10461)
  t584 = extract<15:8>(v10461)
  t585 = extract<31:0>(v10397)
  t586 = extract<63:56>(v10584)
  t587 = extract<55:48>(v10584)
  t588 = extract<47:40>(v10584)
  t589 = extract<39:32>(v10584)
  t590 = extract<31:24>(v10584)
  t591 = extract<23:16>(v10584)
  t592 = extract<15:8>(v10584)
  t593 = extract<63:56>(v10989)
  t594 = extract<55:48>(v10989)
  t595 = extract<47:40>(v10989)
  t596 = extract<39:32>(v10989)
  t597 = extract<31:24>(v10989)
  t598 = extract<23:16>(v10989)
  t599 = extract<15:8>(v10989)
  t600 = extract<63:56>(v11126)
  t601 = extract<55:48>(v11126)
  t602 = extract<47:40>(v11126)
  t603 = extract<39:32>(v11126)
  t604 = extract<31:24>(v11126)
  t605 = extract<23:16>(v11126)
  t606 = extract<15:8>(v11126)
  t607 = extract<31:0>(v11199)
  t608 = (v11181 - v11174)
  t609 = (extract<31:0>(v11199) + zext<?>(v11218))
  t610 = (v11224 - (v11208 + zext<?>(v11242)))
  t611 = extract<31:0>(v11149)
  t612 = (v11363 & 0x7fffff)
  t613 = extract<31:0>(v11408)
  t614 = -(v11387)
  t615 = (v11433 + extract<31:0>(v11459))
  t616 = (v11478 & 0x7fffff)
  t617 = (v11478 - v11436)
  t618 = (v11497 - extract<31:0>(v11476))
  t619 = (0x7fffff & v11506)
  t620 = extract<31:0>(v11539)
  t621 = -(v11489)
  t622 = (extract<31:0>(v11408) + extract<31:0>(v11459))
  t623 = (v11580 & 0x7fffff)
  t624 = (extract<31:0>(v11603) & extract<31:0>(v11459))
  t625 = (v11605 | extract<31:0>(v11578))
  t626 = (v11515 - v11489)
  t627 = (v11436 + extract<31:0>(v11476))
  t628 = -(v11638)
  t629 = (v11647 & 0x7fffff)
  t630 = (extract<31:0>(v11670) & extract<31:0>(v11476))
  t631 = (v11672 | extract<31:0>(v11636))
  t632 = (v11680 + v11555)
  t633 = (v11699 + v11613)
  t634 = (v11708 - v11688)
  t635 = extract<63:56>(v11742)
  t636 = extract<55:48>(v11742)
  t637 = extract<47:40>(v11742)
  t638 = extract<39:32>(v11742)
  t639 = extract<31:24>(v11742)
  t640 = extract<23:16>(v11742)
  t641 = extract<15:8>(v11742)
  t642 = extract<63:56>(v11790)
  t643 = extract<55:48>(v11790)
  t644 = extract<47:40>(v11790)
  t645 = extract<39:32>(v11790)
  t646 = extract<31:24>(v11790)
  t647 = extract<23:16>(v11790)
  t648 = extract<15:8>(v11790)
  t649 = extract<63:56>(v11831)
  t650 = extract<55:48>(v11831)
  t651 = extract<47:40>(v11831)
  t652 = extract<39:32>(v11831)
  t653 = extract<31:24>(v11831)
  t654 = extract<23:16>(v11831)
  t655 = extract<15:8>(v11831)
  t656 = extract<63:56>(v12469)
  t657 = extract<55:48>(v12469)
  t658 = extract<47:40>(v12469)
  t659 = extract<39:32>(v12469)
  t660 = extract<31:24>(v12469)
  t661 = extract<23:16>(v12469)
  t662 = extract<15:8>(v12469)
  t663 = extract<63:56>(v14838)
  t664 = extract<55:48>(v14838)
  t665 = extract<47:40>(v14838)
  t666 = extract<39:32>(v14838)
  t667 = extract<31:24>(v14838)
  t668 = extract<23:16>(v14838)
  t669 = extract<15:8>(v14838)
  t670 = extract<63:56>(v14873)
  t671 = extract<55:48>(v14873)
  t672 = extract<47:40>(v14873)
  t673 = extract<39:32>(v14873)
  t674 = extract<31:24>(v14873)
  t675 = extract<23:16>(v14873)
  t676 = extract<15:8>(v14873)
  t677 = (((v8645 == 1) ? 0x1 : 0x0) & ((v8464 == 1) ? 0x1 : 0x0))
  t678 = zext<?>(v14902)
  t679 = (extract<31:0>(v14906) & v14903)
  t680 = extract<63:56>(v15184)
  t681 = extract<55:48>(v15184)
  t682 = extract<47:40>(v15184)
  t683 = extract<39:32>(v15184)
  t684 = extract<31:24>(v15184)
  t685 = extract<23:16>(v15184)
  t686 = extract<15:8>(v15184)
  t687 = extract<63:56>(v15322)
  t688 = extract<55:48>(v15322)
  t689 = extract<47:40>(v15322)
  t690 = extract<39:32>(v15322)
  t691 = extract<31:24>(v15322)
  t692 = extract<23:16>(v15322)
  t693 = extract<15:8>(v15322)
  t694 = extract<63:56>(v15415)
  t695 = extract<55:48>(v15415)
  t696 = extract<47:40>(v15415)
  t697 = extract<39:32>(v15415)
  t698 = extract<31:24>(v15415)
  t699 = extract<23:16>(v15415)
  t700 = extract<15:8>(v15415)
  t701 = extract<63:56>(v15490)
  t702 = extract<55:48>(v15490)
  t703 = extract<47:40>(v15490)
  t704 = extract<39:32>(v15490)
  t705 = extract<31:24>(v15490)
  t706 = extract<23:16>(v15490)
  t707 = extract<15:8>(v15490)
  t708 = (extract<31:0>(v15607) | 0x4df57853)
  t709 = extract<63:56>(v15644)
  t710 = extract<55:48>(v15644)
  t711 = extract<47:40>(v15644)
  t712 = extract<39:32>(v15644)
  t713 = extract<31:24>(v15644)
  t714 = extract<23:16>(v15644)
  t715 = extract<15:8>(v15644)
  t716 = extract<63:56>(v15673)
  t717 = extract<55:48>(v15673)
  t718 = extract<47:40>(v15673)
  t719 = extract<39:32>(v15673)
  t720 = extract<31:24>(v15673)
  t721 = extract<23:16>(v15673)
  t722 = extract<15:8>(v15673)
  t723 = extract<63:56>(v15908)
  t724 = extract<55:48>(v15908)
  t725 = extract<47:40>(v15908)
  t726 = extract<39:32>(v15908)
  t727 = extract<31:24>(v15908)
  t728 = extract<23:16>(v15908)
  t729 = extract<15:8>(v15908)
  t730 = extract<63:56>(v16073)
  t731 = extract<55:48>(v16073)
  t732 = extract<47:40>(v16073)
  t733 = extract<39:32>(v16073)
  t734 = extract<31:24>(v16073)
  t735 = extract<23:16>(v16073)
  t736 = extract<15:8>(v16073)
  t737 = extract<7:0>(v16362)
  t738 = (0x2 * extract<7:0>(v16362))
  t739 = (0x3 * extract<7:0>(v16362))
  t740 = (0x4 * extract<7:0>(v16362))
  t741 = (0x5 * extract<7:0>(v16362))
  t742 = (0x6 * extract<7:0>(v16362))
  t743 = (0x7 * extract<7:0>(v16362))
  t744 = (0x8 * extract<7:0>(v16362))
  t745 = (0x9 * extract<7:0>(v16362))
  t746 = (0xa * extract<7:0>(v16362))
  t747 = (0xb * extract<7:0>(v16362))
  t748 = (0xc * extract<7:0>(v16362))
  t749 = (0xd * extract<7:0>(v16362))
  t750 = (0xe * extract<7:0>(v16362))
  t751 = (0xf * extract<7:0>(v16362))
  t752 = (0x10 * extract<7:0>(v16362))
  t753 = (0x11 * extract<7:0>(v16362))
  t754 = (0x12 * extract<7:0>(v16362))
  t755 = (0x13 * extract<7:0>(v16362))
  t756 = (0x14 * extract<7:0>(v16362))
  t757 = (0x15 * extract<7:0>(v16362))
  t758 = (0x16 * extract<7:0>(v16362))
  t759 = (0x17 * extract<7:0>(v16362))
  t760 = (0x18 * extract<7:0>(v16362))
  t761 = (0x19 * extract<7:0>(v16362))
  t762 = (0x1a * extract<7:0>(v16362))
  t763 = (0x1b * extract<7:0>(v16362))
  t764 = (0x1c * extract<7:0>(v16362))
  t765 = (0x1d * extract<7:0>(v16362))
  t766 = (0x1e * extract<7:0>(v16362))
  t767 = (0x1f * extract<7:0>(v16362))
  t768 = (0x20 * extract<7:0>(v16362))
  t769 = (0x21 * extract<7:0>(v16362))
  t770 = (0x22 * extract<7:0>(v16362))
  t771 = (0x23 * extract<7:0>(v16362))
  t772 = (0x24 * extract<7:0>(v16362))
  t773 = (0x25 * extract<7:0>(v16362))
  t774 = (0x26 * extract<7:0>(v16362))
  t775 = (0x27 * extract<7:0>(v16362))
  t776 = (0x28 * extract<7:0>(v16362))
  t777 = (0x29 * extract<7:0>(v16362))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14180b447: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14057c2a9: mov rbp, rsp
    rbp = v2770;

    // 0x14057c2b3: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14057c2c9: sub r9, r15
    r9 = t1;

    // 0x14057c2cc: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14057c2e1: setb bl
    rbx = t2;

    // 0x14057c307: add r9, r15
    r9 = v2805;

    // 0x14057c33c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14057c341: mov rcx, rax
    rcx = v2935;

    // 0x14057c344: sub rcx, r9
    rcx = t3;

    // 0x14057c34b: mov r8, rdx
    r8 = v2933;

    // 0x14057c364: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14057c37e: sub r11, r9
    r11 = t4;

    // 0x14057c381: mov rdx, r11
    rdx = v3007;

    // 0x14057c384: sub rdx, rcx
    rdx = v3015;

    // 0x14057c387: lea rsi, [r9 + rcx]
    rsi = v2867;

    // 0x14057c38f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14057c39a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14057c3a6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14057c3be: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14057c3c6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14057c3d2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14057c3f5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14057c404: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14057c413: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14057c422: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14057c42e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14057c45b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14057c479: mov rdx, r10
    rdx = v3083;

    // 0x14057c47c: and rdx, rcx
    rdx = t5;

    // 0x14057c47f: lea rdi, [r10 + 0x14c]
    rdi = t6;

    // 0x14057c486: and rdi, rcx
    rdi = t7;

    // 0x14057c489: mov rsi, r10
    rsi = v3083;

    // 0x14057c48c: shr rsi, 0x26
    rsi = t8;

    // 0x14057c493: adc esi, 0
    rsi = t9;

    // 0x14057c496: shl rsi, 0x26
    rsi = t10;

    // 0x14057c49a: or rsi, rdi
    rsi = t11;

    // 0x14057c49d: mov edx, ebx
    rdx = t12;

    // 0x14057c49f: or dl, r8b
    rdx = t13;

    // 0x14057c4a2: mov r8, r15
    r8 = v2805;

    // 0x14057c4a5: sub r8, rsi
    r8 = t14;

    // 0x14057c4af: imul r8, rdx
    r8 = v3304;

    // 0x14057c4b8: lea edx, [r10 + rbx]
    rdx = t15;

    // 0x14057c4c1: and edx, edi
    rdx = t16;

    // 0x14057c4c3: mov r15, r10
    r15 = v3083;

    // 0x14057c4c6: shr r15, 0x17
    r15 = t17;

    // 0x14057c4d6: setb r12b
    r12 = t18;

    // 0x14057c4da: add r15d, r12d
    r15 = t19;

    // 0x14057c4dd: mov rbx, r15
    rbx = v3382;

    // 0x14057c4e0: shl rbx, 0x17
    rbx = t20;

    // 0x14057c4e4: or rdx, rbx
    rdx = t21;

    // 0x14057c4e7: mov rbx, r10
    rbx = v3083;

    // 0x14057c4ea: shr rbx, 0x2e
    rbx = t22;

    // 0x14057c4f8: sete r13b
    r13 = t23;

    // 0x14057c4fc: and r13d, r12d
    r13 = t24;

    // 0x14057c4ff: add r13d, ebx
    r13 = t25;

    // 0x14057c502: shl r13, 0x2e
    r13 = t26;

    // 0x14057c510: and rdx, rbx
    rdx = t27;

    // 0x14057c513: sub rdx, rsi
    rdx = t28;

    // 0x14057c516: add rdx, r13
    rdx = t29;

    // 0x14057c519: add rsi, r8
    rsi = t30;

    // 0x14057c51c: sub rdx, r8
    rdx = t31;

    // 0x14057c529: mov r8, r12
    r8 = v3498;

    // 0x14057c545: or r15, rbx
    r15 = v3511;

    // 0x14057c565: or rbx, r15
    rbx = v3522;

    // 0x14057c56f: mov rdi, qword ptr [rbp - 0x168]
    rdi = v2994;

    // 0x14057c58d: mov rsi, rax
    rsi = v2935;

    // 0x14057c590: and rsi, rcx
    rsi = t32;

    // 0x14057c593: lea r8, [rax + 8]
    r8 = t33;

    // 0x14057c597: and r8, rcx
    r8 = t34;

    // 0x14057c59a: mov rdx, rax
    rdx = v2935;

    // 0x14057c59d: shr rdx, 0x26
    rdx = t35;

    // 0x14057c5a4: adc edx, 0
    rdx = t36;

    // 0x14057c5a7: shl rdx, 0x26
    rdx = t37;

    // 0x14057c5ab: or rdx, r8
    rdx = t38;

    // 0x14057c5b5: sub rsi, rdx
    rsi = t39;

    // 0x14057c5b8: imul rsi, qword ptr [rbp - 0x58]
    rsi = v3672;

    // 0x14057c5bd: lea r15d, [rax + 0x10]
    r15 = t40;

    // 0x14057c5c6: and r15d, ecx
    r15 = t41;

    // 0x14057c5c9: mov r8, rax
    r8 = v2935;

    // 0x14057c5cc: shr r8, 0x17
    r8 = t42;

    // 0x14057c5d6: setb bl
    rbx = t43;

    // 0x14057c5d9: add r8d, ebx
    r8 = t44;

    // 0x14057c5dc: mov r12, r8
    r12 = v3724;

    // 0x14057c5df: shl r12, 0x17
    r12 = t45;

    // 0x14057c5e3: or r15, r12
    r15 = t46;

    // 0x14057c5e6: shr rax, 0x2e
    rax = t47;

    // 0x14057c5f4: sete r12b
    r12 = t48;

    // 0x14057c5f8: and r12d, ebx
    r12 = t49;

    // 0x14057c5fb: add r12d, eax
    r12 = t50;

    // 0x14057c5fe: shl r12, 0x2e
    r12 = t51;

    // 0x14057c60c: and r15, rax
    r15 = t52;

    // 0x14057c60f: sub r15, rdx
    r15 = t53;

    // 0x14057c612: add r15, r12
    r15 = t54;

    // 0x14057c615: add rdx, rsi
    rdx = t55;

    // 0x14057c618: sub r15, rsi
    r15 = t56;

    // 0x14057c624: mov eax, r10d
    rax = t57;

    // 0x14057c627: and eax, esi
    rax = t58;

    // 0x14057c629: mov ebx, eax
    rbx = t58;

    // 0x14057c62e: lea eax, [r10 + 0x2b4]
    rax = t59;

    // 0x14057c635: and eax, esi
    rax = t60;

    // 0x14057c637: mov r13, r10
    r13 = v3083;

    // 0x14057c641: shr r13, 0x1e
    r13 = t61;

    // 0x14057c645: mov ecx, r13d
    rcx = t62;

    // 0x14057c648: and ecx, esi
    rcx = t63;

    // 0x14057c655: mov esi, r13d
    rsi = t64;

    // 0x14057c658: adc esi, 0
    rsi = t65;

    // 0x14057c65b: mov r12d, esi
    r12 = t65;

    // 0x14057c65e: shl rsi, 0x1e
    rsi = t66;

    // 0x14057c662: or rax, rsi
    rax = t67;

    // 0x14057c665: and r12d, r8d
    r12 = t68;

    // 0x14057c668: shr r10, 0x3c
    r10 = t69;

    // 0x14057c673: mov esi, r10d
    rsi = t70;

    // 0x14057c676: adc sil, 0
    rsi = t71;

    // 0x14057c685: movzx edx, sil
    rdx = t72;

    // 0x14057c689: shl rdx, 0x3c
    rdx = t73;

    // 0x14057c697: and rax, rsi
    rax = t74;

    // 0x14057c69a: sub rax, r9
    rax = t75;

    // 0x14057c69d: add rax, rdx
    rax = t76;

    // 0x14057c6a0: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2933;

    // 0x14057c6ab: add r9, rax
    r9 = v2867;

    // 0x14057c6ae: sub r11, rax
    r11 = v3007;

    // 0x14057c6b5: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3563;

    // 0x14057c6bc: sub r14, rsi
    r14 = v3124;

    // 0x14057c6bf: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3529;

    // 0x14057c6c6: mov r10, qword ptr [rbp - 0x10]
    r10 = v3111;

    // 0x14057c6ca: sbb r10, r8
    r10 = v4081;

    // 0x14057c6cd: mov rax, qword ptr [rbp - 0x170]
    rax = v2892;

    // 0x14057c6d7: mov r15, rdi
    r15 = v3581;

    // 0x14057c6e9: add r14, rsi
    r14 = v4069;

    // 0x14057c70a: mov rax, r8
    rax = v4164;

    // 0x14057c70d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2981;

    // 0x14057c714: sub rax, rsi
    rax = t77;

    // 0x14057c717: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3312;

    // 0x14057c71b: imul rax, rdi
    rax = v4170;

    // 0x14057c71f: mov rdx, qword ptr [rbp - 0x210]
    rdx = v2792;

    // 0x14057c726: sub rdx, rsi
    rdx = t78;

    // 0x14057c729: sub rdx, rax
    rdx = t79;

    // 0x14057c72c: add rax, rsi
    rax = t80;

    // 0x14057c741: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2815;

    // 0x14057c74b: mov rax, r8
    rax = v4164;

    // 0x14057c74e: mov rbx, r8
    rbx = v4164;

    // 0x14057c751: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3098;

    // 0x14057c75b: mov rsi, rax
    rsi = v4242;

    // 0x14057c76e: imul r9, rdi
    r9 = v4262;

    // 0x14057c79c: add rdx, r10
    rdx = v4317;

    // 0x14057c7a9: mov rdx, qword ptr [rsi + rdx]
    rdx = v3994;

    // 0x14057c7d1: imul rdx, rdi
    rdx = v4371;

    // 0x14057c7ff: add r9, rsi
    r9 = v4426;

    // 0x14057c834: add rdi, rax
    rdi = v4448;

    // 0x14057c837: mov rax, rbx
    rax = v4238;

    // 0x14057c83d: mov r8, qword ptr [rbp - 0x60]
    r8 = v3085;

    // 0x14057c865: sub rax, rdx
    rax = v4537;

    // 0x14057c878: add rdi, rdx
    rdi = v4563;

    // 0x14057c87f: add rdi, rsi
    rdi = v4571;

    // 0x14057c887: mov r11, qword ptr [rbp - 0x148]
    r11 = v3139;

    // 0x14057c88e: mov r12, r11
    r12 = v4593;

    // 0x14057c894: mov rcx, r11
    rcx = v4593;

    // 0x14057c8a5: mov r14, rsi
    r14 = v4620;

    // 0x14057c8b3: add r14, rbx
    r14 = v4633;

    // 0x14057c8bd: mov r15, rdx
    r15 = v4645;

    // 0x14057c8c4: add r15, r14
    r15 = v4637;

    // 0x14057c8d4: add rax, rax
    rax = v4668;

    // 0x14057c8e1: add r10, r15
    r10 = v4683;

    // 0x14057c8e4: mov r8, r10
    r8 = v4685;

    // 0x14057c8e7: sub r10, rax
    r10 = v4685;

    // 0x14057c932: mov r11, rax
    r11 = v4777;

    // 0x14057c950: mov rsi, qword ptr [rsi + r9]
    rsi = v3994;

    // 0x14057c995: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2815;

    // 0x14057c9ac: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3098;

    // 0x14057c9d8: sub rdx, rcx
    rdx = v5014;

    // 0x14057c9e8: add rcx, r11
    rcx = v4948;

    // 0x14057c9f3: add rax, rcx
    rax = v5044;

    // 0x14057ca18: mov rax, r8
    rax = v5086;

    // 0x14057ca1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3165;

    // 0x14057ca1f: sub rax, rsi
    rax = t81;

    // 0x14057ca29: sub rax, rdx
    rax = t82;

    // 0x14057ca36: add rcx, rax
    rcx = t83;

    // 0x14057ca39: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4102;

    // 0x14057ca3d: imul rcx, rdi
    rcx = v5121;

    // 0x14057ca41: add rdx, rsi
    rdx = t84;

    // 0x14057ca44: add rdx, rcx
    rdx = t85;

    // 0x14057ca4e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3083;

    // 0x14057ca55: lea esi, [rax + 0x2c4]
    rsi = t86;

    // 0x14057ca60: and esi, ecx
    rsi = t87;

    // 0x14057ca65: adc r13d, 0
    r13 = t88;

    // 0x14057ca69: mov eax, r13d
    rax = t88;

    // 0x14057ca6c: shl r13, 0x1e
    r13 = t89;

    // 0x14057ca70: or rsi, r13
    rsi = t90;

    // 0x14057ca73: and eax, ecx
    rax = t91;

    // 0x14057ca78: mov rax, qword ptr [rbp - 0x48]
    rax = v3957;

    // 0x14057ca7c: adc al, 0
    rax = t92;

    // 0x14057ca7e: movzx eax, al
    rax = t93;

    // 0x14057ca81: shl rax, 0x3c
    rax = t94;

    // 0x14057ca8f: and rsi, rcx
    rsi = t95;

    // 0x14057ca92: or rsi, rax
    rsi = t96;

    // 0x14057ca95: mov rcx, r8
    rcx = v5086;

    // 0x14057ca98: sub rcx, rsi
    rcx = t97;

    // 0x14057ca9f: imul rcx, rdi
    rcx = v5265;

    // 0x14057cab7: mov rdi, rax
    rdi = v5301;

    // 0x14057cadb: mov r15, rax
    r15 = v5325;

    // 0x14057cb46: mov rcx, rdi
    rcx = v5305;

    // 0x14057cb7a: mov r13, rcx
    r13 = v5501;

    // 0x14057cbb1: mov r9, rdx
    r9 = v5620;

    // 0x14057cbba: mov r15, r9
    r15 = v5680;

    // 0x14057cbe1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5284;

    // 0x14057cbe5: mov rax, qword ptr [rbp - 0x60]
    rax = v5256;

    // 0x14057cbfd: mov rax, qword ptr [rbp - 0x98]
    rax = v5092;

    // 0x14057cc04: sub rax, rcx
    rax = t98;

    // 0x14057cc11: add rdx, rax
    rdx = t99;

    // 0x14057cc14: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5816;

    // 0x14057cc19: add rcx, qword ptr [rbp - 0x28]
    rcx = t100;

    // 0x14057cc1d: add rcx, rdx
    rcx = t101;

    // 0x14057cc58: mov rax, rdi
    rax = v5861;

    // 0x14057cc99: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5422;

    // 0x14057cd02: mov rcx, rax
    rcx = v6193;

    // 0x14057cd7e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5284;

    // 0x14057cd82: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5256;

    // 0x14057cd89: mov rax, qword ptr [rbp - 0xc0]
    rax = v5307;

    // 0x14057cd90: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5861;

    // 0x14057cdad: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5836;

    // 0x14057cdba: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5879;

    // 0x14057cdd7: mov rsi, rax
    rsi = v6484;

    // 0x14057ce2d: mov r14, qword ptr [rbp - 0x98]
    r14 = v6071;

    // 0x14057ce79: mov rax, qword ptr [rbp - 0xc8]
    rax = v6234;

    // 0x14057cf04: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6193;

    // 0x14057cf3d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5284;

    // 0x14057cf41: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5256;

    // 0x14057cf52: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5836;

    // 0x14057cf6a: mov rdx, rax
    rdx = v7150;

    // 0x14057cffd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6769;

    // 0x14057d079: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6820;

    // 0x14057d0ca: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5284;

    // 0x14057d0ce: mov r9, qword ptr [rbp - 0x60]
    r9 = v5256;

    // 0x14057d0e0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5836;

    // 0x14057d1bb: mov rax, rcx
    rax = v8031;

    // 0x14057d20b: mov r15, rax
    r15 = v8255;

    // 0x14057d218: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3178;

    // 0x14057d21f: mov rdx, r10
    rdx = v8266;

    // 0x14057d222: xor rdx, rax
    rdx = t102;

    // 0x14057d225: imul rdx, rax
    rdx = t103;

    // 0x14057d229: mov rcx, rdx
    rcx = v8277;

    // 0x14057d22c: shr rcx, 0x3c
    rcx = t104;

    // 0x14057d230: mov rsi, rdx
    rsi = v8277;

    // 0x14057d233: shr rsi, 0x20
    rsi = t105;

    // 0x14057d237: shr rsi, cl
    rsi = t106;

    // 0x14057d23a: xor rsi, rdx
    rsi = t107;

    // 0x14057d23d: mov r8, rsi
    r8 = v8306;

    // 0x14057d24a: mov rdi, r10
    rdi = v8266;

    // 0x14057d24d: xor rdi, rdx
    rdi = t108;

    // 0x14057d250: imul rdi, rdx
    rdi = t109;

    // 0x14057d254: mov rcx, rdi
    rcx = v8326;

    // 0x14057d257: shr rcx, 0x3c
    rcx = t110;

    // 0x14057d25b: mov rsi, rdi
    rsi = v8326;

    // 0x14057d25e: shr rsi, 0x20
    rsi = t111;

    // 0x14057d262: shr rsi, cl
    rsi = t112;

    // 0x14057d265: imul r8, rax
    r8 = t113;

    // 0x14057d269: xor rsi, rdi
    rsi = t114;

    // 0x14057d26c: imul rsi, rdx
    rsi = t115;

    // 0x14057d27a: mov rdx, r10
    rdx = v8266;

    // 0x14057d27d: xor rdx, rax
    rdx = t116;

    // 0x14057d280: imul rdx, rax
    rdx = t117;

    // 0x14057d284: mov rcx, rdx
    rcx = v8381;

    // 0x14057d287: shr rcx, 0x3c
    rcx = t118;

    // 0x14057d28b: mov rdi, rdx
    rdi = v8381;

    // 0x14057d28e: shr rdi, 0x20
    rdi = t119;

    // 0x14057d292: shr rdi, cl
    rdi = t120;

    // 0x14057d295: xor rdi, rdx
    rdi = t121;

    // 0x14057d298: imul rdi, rax
    rdi = t122;

    // 0x14057d29c: xor r8, rsi
    r8 = t123;

    // 0x14057d2b0: add rax, r8
    rax = t124;

    // 0x14057d2b3: xor rdi, rsi
    rdi = t125;

    // 0x14057d2c3: sete r9b
    r9 = t126;

    // 0x14057d2d5: mov rdi, r10
    rdi = v8266;

    // 0x14057d2d8: xor rdi, rdx
    rdi = t127;

    // 0x14057d2db: imul rdi, rdx
    rdi = t128;

    // 0x14057d2df: mov rcx, rdi
    rcx = v8483;

    // 0x14057d2e2: shr rcx, 0x3c
    rcx = t129;

    // 0x14057d2e6: mov r8, rdi
    r8 = v8483;

    // 0x14057d2e9: shr r8, 0x20
    r8 = t130;

    // 0x14057d2ed: shr r8, cl
    r8 = t131;

    // 0x14057d2f0: xor r8, rdi
    r8 = t132;

    // 0x14057d2f3: imul r8, rdx
    r8 = t133;

    // 0x14057d2f7: xor r8, rsi
    r8 = t134;

    // 0x14057d309: sete dl
    rdx = t135;

    // 0x14057d30c: mov r8, rdx
    r8 = v8547;

    // 0x14057d320: mov rdi, r10
    rdi = v8266;

    // 0x14057d323: xor rdi, rdx
    rdi = t136;

    // 0x14057d326: imul rdi, rdx
    rdi = t137;

    // 0x14057d32a: mov rcx, rdi
    rcx = v8573;

    // 0x14057d32d: mov r10, rdi
    r10 = v8573;

    // 0x14057d330: shr rcx, 0x3c
    rcx = t138;

    // 0x14057d334: shr rdi, 0x20
    rdi = t139;

    // 0x14057d338: shr rdi, cl
    rdi = t140;

    // 0x14057d33b: xor rdi, r10
    rdi = t141;

    // 0x14057d33e: imul rdi, rdx
    rdi = t142;

    // 0x14057d342: xor rdi, rsi
    rdi = t143;

    // 0x14057d345: mov ebx, r8d
    rbx = t144;

    // 0x14057d348: and bl, r9b
    rbx = t145;

    // 0x14057d35a: sete dl
    rdx = t146;

    // 0x14057d35d: mov r10d, edx
    r10 = t147;

    // 0x14057d370: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4339;

    // 0x14057d377: mov rdi, r8
    rdi = v8661;

    // 0x14057d37a: xor rdi, rsi
    rdi = v8659;

    // 0x14057d381: mov rcx, rdi
    rcx = v8672;

    // 0x14057d388: mov rdx, rdi
    rdx = v8672;

    // 0x14057d39f: mov r9, r8
    r9 = v8661;

    // 0x14057d3a2: mov r11, r8
    r11 = v8661;

    // 0x14057d3a5: xor r9, rdi
    r9 = v8708;

    // 0x14057d3ac: mov rcx, r9
    rcx = v8721;

    // 0x14057d3b3: mov r8, r9
    r8 = v8721;

    // 0x14057d3c8: movzx ecx, bl
    rcx = t148;

    // 0x14057d3cb: and ecx, r10d
    rcx = t149;

    // 0x14057d3d2: imul rax, rcx
    rax = t150;

    // 0x14057d3d6: mov r10, qword ptr [rbp - 0x120]
    r10 = v2850;

    // 0x14057d3e0: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2815;

    // 0x14057d3f4: sub rdi, rax
    rdi = t151;

    // 0x14057d41c: sete bl
    rbx = t152;

    // 0x14057d42c: mov rsi, r11
    rsi = v8712;

    // 0x14057d42f: mov r12, r11
    r12 = v8712;

    // 0x14057d432: xor rsi, rdx
    rsi = v8865;

    // 0x14057d439: mov rcx, rsi
    rcx = v8878;

    // 0x14057d440: mov r9, rsi
    r9 = v8878;

    // 0x14057d46a: mov r11, rcx
    r11 = v8952;

    // 0x14057d47e: mov rsi, r12
    rsi = v8869;

    // 0x14057d481: mov r13, r12
    r13 = v8869;

    // 0x14057d484: xor rsi, rdx
    rsi = v8967;

    // 0x14057d48b: mov rcx, rsi
    rcx = v8980;

    // 0x14057d492: mov r9, rsi
    r9 = v8980;

    // 0x14057d49c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5284;

    // 0x14057d4a0: mov r12, qword ptr [rbp - 0x60]
    r12 = v5256;

    // 0x14057d4af: mov edx, ebx
    rdx = t153;

    // 0x14057d4b1: and dl, r11b
    rdx = t154;

    // 0x14057d4b4: and dl, r10b
    rdx = t154;

    // 0x14057d4e2: mov r11, r13
    r11 = v8971;

    // 0x14057d4e5: xor r11, r10
    r11 = v9093;

    // 0x14057d4ec: mov rcx, r11
    rcx = v9104;

    // 0x14057d4f3: mov rsi, r11
    rsi = v9104;

    // 0x14057d507: mov r9, qword ptr [rbp - 0x190]
    r9 = v5143;

    // 0x14057d524: add rdi, rax
    rdi = v8788;

    // 0x14057d527: mov rax, rsi
    rax = v9150;

    // 0x14057d52a: sub rax, rdi
    rax = t155;

    // 0x14057d537: add rsi, rax
    rsi = t156;

    // 0x14057d554: mov r8, r9
    r8 = v9137;

    // 0x14057d557: xor r8, rdx
    r8 = v9220;

    // 0x14057d55e: mov rcx, r8
    rcx = v9231;

    // 0x14057d565: mov rax, r8
    rax = v9231;

    // 0x14057d56f: add rsi, rdi
    rsi = v9168;

    // 0x14057d583: mov rdi, r9
    rdi = v9137;

    // 0x14057d586: xor rdi, rdx
    rdi = v9279;

    // 0x14057d58d: mov rcx, rdi
    rcx = v9290;

    // 0x14057d594: mov r12, rdi
    r12 = v9290;

    // 0x14057d5a5: mov rdx, r14
    rdx = v8796;

    // 0x14057d5b2: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2933;

    // 0x14057d5c0: mov rbx, rsi
    rbx = v9260;

    // 0x14057d5c3: neg rbx
    rbx = t157;

    // 0x14057d5d0: sub r11, rsi
    r11 = t158;

    // 0x14057d5f5: sete sil
    rsi = t159;

    // 0x14057d60a: mov rdx, r9
    rdx = v9137;

    // 0x14057d60d: xor rdx, rax
    rdx = v9437;

    // 0x14057d614: mov rcx, rdx
    rcx = v9448;

    // 0x14057d61b: mov r10, rdx
    r10 = v9448;

    // 0x14057d655: mov rdx, r9
    rdx = v9137;

    // 0x14057d658: xor rdx, rax
    rdx = v9521;

    // 0x14057d65f: mov rcx, rdx
    rcx = v9532;

    // 0x14057d666: mov r10, rdx
    r10 = v9532;

    // 0x14057d6a1: mov r8, qword ptr [rbp - 0x188]
    r8 = v7137;

    // 0x14057d6a8: mov r10, r8
    r10 = v9614;

    // 0x14057d6ab: xor r10, rax
    r10 = v9612;

    // 0x14057d6b2: mov rcx, r10
    rcx = v9625;

    // 0x14057d6b9: mov r14, r10
    r14 = v9625;

    // 0x14057d6d4: mov r10, r8
    r10 = v9614;

    // 0x14057d6d7: xor r10, rax
    r10 = v9665;

    // 0x14057d6de: mov rcx, r10
    rcx = v9676;

    // 0x14057d6e5: mov r15, r10
    r15 = v9676;

    // 0x14057d720: mov rax, r8
    rax = v9614;

    // 0x14057d723: xor rax, rsi
    rax = v9756;

    // 0x14057d72a: mov rcx, rax
    rcx = v9767;

    // 0x14057d731: mov r15, rax
    r15 = v9767;

    // 0x14057d76b: xor r8, rax
    r8 = v9840;

    // 0x14057d772: mov rcx, r8
    rcx = v9849;

    // 0x14057d779: mov r15, r8
    r15 = v9849;

    // 0x14057d7b7: xor r9, r15
    r9 = v9931;

    // 0x14057d7be: mov rcx, r9
    rcx = v9940;

    // 0x14057d7c5: mov rdx, r9
    rdx = v9940;

    // 0x14057d7e0: mov rcx, rbx
    rcx = v9369;

    // 0x14057d7e3: sub rcx, r11
    rcx = v9998;

    // 0x14057d7f3: add r9, rcx
    r9 = t160;

    // 0x14057d809: sub rbx, r11
    rbx = v9369;

    // 0x14057d80c: sub rbx, r9
    rbx = v10064;

    // 0x14057d819: add r12, rbx
    r12 = t161;

    // 0x14057d826: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3083;

    // 0x14057d82d: mov r13, rdi
    r13 = v10092;

    // 0x14057d830: xor r13, rsi
    r13 = t162;

    // 0x14057d833: imul r13, rsi
    r13 = t163;

    // 0x14057d837: mov rcx, r13
    rcx = v10103;

    // 0x14057d83a: shr rcx, 0x3c
    rcx = t164;

    // 0x14057d83e: mov rbx, r13
    rbx = v10103;

    // 0x14057d841: shr rbx, 0x20
    rbx = t165;

    // 0x14057d845: shr rbx, cl
    rbx = t166;

    // 0x14057d852: mov rdx, rdi
    rdx = v10092;

    // 0x14057d855: xor rdx, r15
    rdx = t167;

    // 0x14057d858: imul rdx, r15
    rdx = t168;

    // 0x14057d85c: mov rcx, rdx
    rcx = v10143;

    // 0x14057d85f: shr rcx, 0x3c
    rcx = t169;

    // 0x14057d863: mov rax, rdx
    rax = v10143;

    // 0x14057d866: shr rax, 0x20
    rax = t170;

    // 0x14057d86a: shr rax, cl
    rax = t171;

    // 0x14057d86d: xor rbx, r13
    rbx = t172;

    // 0x14057d870: imul rbx, rsi
    rbx = t173;

    // 0x14057d874: xor rax, rdx
    rax = t174;

    // 0x14057d877: imul rax, r15
    rax = t175;

    // 0x14057d87b: xor rax, rbx
    rax = t176;

    // 0x14057d888: xor rdx, rax
    rdx = t177;

    // 0x14057d895: mov rsi, rdi
    rsi = v10092;

    // 0x14057d898: xor rsi, rax
    rsi = t178;

    // 0x14057d89b: imul rsi, rax
    rsi = t179;

    // 0x14057d89f: mov rcx, rsi
    rcx = v10221;

    // 0x14057d8a2: shr rcx, 0x3c
    rcx = t180;

    // 0x14057d8a6: mov r15, rsi
    r15 = v10221;

    // 0x14057d8a9: shr r15, 0x20
    r15 = t181;

    // 0x14057d8ad: shr r15, cl
    r15 = t182;

    // 0x14057d8b0: xor r15, rsi
    r15 = t183;

    // 0x14057d8b3: imul r15, rax
    r15 = t184;

    // 0x14057d8b7: xor r15, rbx
    r15 = t185;

    // 0x14057d8c4: xor r13, r15
    r13 = t186;

    // 0x14057d8d1: mov rsi, rdi
    rsi = v10092;

    // 0x14057d8d4: xor rsi, rax
    rsi = t187;

    // 0x14057d8d7: imul rsi, rax
    rsi = t188;

    // 0x14057d8db: mov rcx, rsi
    rcx = v10288;

    // 0x14057d8de: shr rcx, 0x3c
    rcx = t189;

    // 0x14057d8e2: mov r15, rsi
    r15 = v10288;

    // 0x14057d8e5: shr r15, 0x20
    r15 = t190;

    // 0x14057d8e9: shr r15, cl
    r15 = t191;

    // 0x14057d8ec: or r13, rdx
    r13 = t192;

    // 0x14057d8ef: xor r15, rsi
    r15 = t193;

    // 0x14057d8f2: imul r15, rax
    r15 = t194;

    // 0x14057d8f6: xor r15, rbx
    r15 = t195;

    // 0x14057d903: xor rax, r15
    rax = t196;

    // 0x14057d906: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2815;

    // 0x14057d910: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2994;

    // 0x14057d929: or rax, r13
    rax = t197;

    // 0x14057d92c: sete cl
    rcx = t198;

    // 0x14057d92f: mov r15, rcx
    r15 = v10395;

    // 0x14057d943: mov rsi, rdi
    rsi = v10092;

    // 0x14057d946: xor rsi, rax
    rsi = t199;

    // 0x14057d949: imul rsi, rax
    rsi = t200;

    // 0x14057d94d: mov rcx, rsi
    rcx = v10421;

    // 0x14057d950: shr rcx, 0x3c
    rcx = t201;

    // 0x14057d954: mov rdi, rsi
    rdi = v10421;

    // 0x14057d957: shr rdi, 0x20
    rdi = t202;

    // 0x14057d95b: shr rdi, cl
    rdi = t203;

    // 0x14057d95e: xor rdi, rsi
    rdi = t204;

    // 0x14057d961: imul rdi, rax
    rdi = t205;

    // 0x14057d965: xor rdi, rbx
    rdi = t206;

    // 0x14057d96f: mov rax, rdi
    rax = v10461;

    // 0x14057d972: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9260;

    // 0x14057d976: sub rax, rsi
    rax = t207;

    // 0x14057d979: sub rax, r11
    rax = v10483;

    // 0x14057d97c: sub rax, r12
    rax = v10491;

    // 0x14057d97f: sub rax, r9
    rax = v10499;

    // 0x14057d98c: add rcx, rax
    rcx = t208;

    // 0x14057d98f: mov rax, rsi
    rax = v10481;

    // 0x14057d992: add rax, qword ptr [rbp - 0x218]
    rax = t209;

    // 0x14057d999: add rax, r11
    rax = v10527;

    // 0x14057d99c: add rax, r9
    rax = v10535;

    // 0x14057d99f: add rax, r12
    rax = v10543;

    // 0x14057d9a2: mov r10d, r15d
    r10 = t210;

    // 0x14057d9b3: add rax, rcx
    rax = v10551;

    // 0x14057d9c4: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3044;

    // 0x14057d9cb: mov rax, rdi
    rax = v10605;

    // 0x14057d9ce: imul rax, r14
    rax = t211;

    // 0x14057d9d2: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2981;

    // 0x14057d9d9: sub rax, rcx
    rax = t212;

    // 0x14057d9dc: imul rax, qword ptr [rbp - 0x48]
    rax = t213;

    // 0x14057d9e1: add rax, rcx
    rax = t214;

    // 0x14057d9e4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9198;

    // 0x14057d9eb: or rcx, qword ptr [rbp - 0x98]
    rcx = v8815;

    // 0x14057d9f2: mov rbx, rcx
    rbx = v10637;

    // 0x14057d9fe: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4339;

    // 0x14057da05: mov r9, r11
    r9 = v10663;

    // 0x14057da0b: sub r9, rax
    r9 = t215;

    // 0x14057da12: mov r13, rbx
    r13 = v10644;

    // 0x14057da1c: add r9, rax
    r9 = v10627;

    // 0x14057da60: mov rax, r15
    rax = v10759;

    // 0x14057da91: or rbx, rax
    rbx = v10840;

    // 0x14057da98: sub rbx, r9
    rbx = t216;

    // 0x14057da9b: mov r14, qword ptr [rbp - 0x60]
    r14 = v9387;

    // 0x14057daac: mov r12, r11
    r12 = v10663;

    // 0x14057daaf: mov rsi, r11
    rsi = v10663;

    // 0x14057dab5: sub rdi, r9
    rdi = t217;

    // 0x14057dab8: sub rsi, r9
    rsi = t216;

    // 0x14057dabb: lea rax, [r9 + rbx]
    rax = v10699;

    // 0x14057dabf: sub rdi, rbx
    rdi = v10909;

    // 0x14057dac2: sub rsi, rbx
    rsi = v10917;

    // 0x14057dac5: mov r15, qword ptr [rbp - 0x58]
    r15 = v10042;

    // 0x14057dacd: add rax, rdi
    rax = v10925;

    // 0x14057dad0: sub rsi, rdi
    rsi = v10935;

    // 0x14057dad3: or r10, qword ptr [rbp - 0xd0]
    r10 = v10364;

    // 0x14057dade: mov r8, r10
    r8 = v10965;

    // 0x14057dae8: add rsi, rax
    rsi = v10949;

    // 0x14057daf2: mov rdx, qword ptr [rbp - 0x238]
    rdx = v9907;

    // 0x14057db00: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3057;

    // 0x14057db07: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3070;

    // 0x14057db0e: sub r9, rdi
    r9 = t218;

    // 0x14057db18: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2892;

    // 0x14057db2e: mov r10, qword ptr [rbp - 0x250]
    r10 = v9588;

    // 0x14057db35: or r10, qword ptr [rbp - 0x180]
    r10 = v9413;

    // 0x14057db3e: or r10, qword ptr [rbp - 0x178]
    r10 = v9497;

    // 0x14057db4a: mov rcx, rsi
    rcx = v11033;

    // 0x14057db57: or rcx, r8
    rcx = v10976;

    // 0x14057db5e: add rcx, rdi
    rcx = v11017;

    // 0x14057db68: mov r13, r12
    r13 = v10898;

    // 0x14057db6b: mov rax, r12
    rax = v10898;

    // 0x14057db6e: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v3152;

    // 0x14057db75: or rax, r9
    rax = v11149;

    // 0x14057db78: lea rcx, [r12 + r9]
    rcx = v11149;

    // 0x14057db7c: mov rdx, rcx
    rdx = v11158;

    // 0x14057db82: mov rsi, r9
    rsi = v11149;

    // 0x14057db8f: and rsi, r8
    rsi = t219;

    // 0x14057db92: and rdx, r8
    rdx = t220;

    // 0x14057db95: mov r10, r12
    r10 = v10898;

    // 0x14057db9c: mov rdi, r9
    rdi = v11149;

    // 0x14057db9f: shr rdi, 0x26
    rdi = t221;

    // 0x14057dba6: or ebx, edi
    rbx = t222;

    // 0x14057dbab: adc r10d, edi
    r10 = t223;

    // 0x14057dbb4: sbb r10d, ebx
    r10 = t224;

    // 0x14057dbb7: shl r10, 0x26
    r10 = t225;

    // 0x14057dbbb: or r10, rcx
    r10 = v11257;

    // 0x14057dbbe: mov rax, qword ptr [rbp - 0x70]
    rax = v9064;

    // 0x14057dbc9: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3126;

    // 0x14057dbd0: sub rsi, r10
    rsi = t226;

    // 0x14057dbd3: or r15, r14
    r15 = v10875;

    // 0x14057dbdd: mov dl, byte ptr [rbp - 0x1c8]
    rdx = t227;

    // 0x14057dbf6: or r12, r15
    r12 = v11340;

    // 0x14057dbf9: imul r12, rsi
    r12 = v11282;

    // 0x14057dc00: or edx, r9d
    rdx = t228;

    // 0x14057dc03: lea eax, [r9 + r13]
    rax = t229;

    // 0x14057dc07: mov r8d, eax
    r8 = t229;

    // 0x14057dc16: and r8d, edx
    r8 = t230;

    // 0x14057dc21: mov rdi, r9
    rdi = v11149;

    // 0x14057dc24: mov r14, r9
    r14 = v11149;

    // 0x14057dc27: shr rdi, 0x17
    rdi = t231;

    // 0x14057dc2b: mov rdx, r13
    rdx = v11145;

    // 0x14057dc38: lea r11d, [rdx + rdi]
    r11 = t232;

    // 0x14057dc3c: or edx, edi
    rdx = t233;

    // 0x14057dc43: seta bl
    rbx = t234;

    // 0x14057dc4b: seta sil
    rsi = t235;

    // 0x14057dc4f: add r11d, ebx
    r11 = t236;

    // 0x14057dc52: mov ecx, r11d
    rcx = t236;

    // 0x14057dc55: and ecx, r15d
    rcx = t237;

    // 0x14057dc58: sub r11d, edx
    r11 = t238;

    // 0x14057dc5b: sub r11d, esi
    r11 = t239;

    // 0x14057dc5e: and r15d, r11d
    r15 = t240;

    // 0x14057dc61: shl r11, 0x17
    r11 = t241;

    // 0x14057dc65: or rax, r11
    rax = v11523;

    // 0x14057dc68: mov r8, r14
    r8 = v11406;

    // 0x14057dc6b: shr r8, 0x2e
    r8 = t242;

    // 0x14057dc76: or r11d, r8d
    r11 = t243;

    // 0x14057dc7f: seta r14b
    r14 = t244;

    // 0x14057dc83: add edi, ebx
    rdi = t245;

    // 0x14057dc8e: sete r9b
    r9 = t246;

    // 0x14057dc92: and r9d, ebx
    r9 = t247;

    // 0x14057dc95: or r9d, r14d
    r9 = t248;

    // 0x14057dc9d: seta dil
    rdi = t249;

    // 0x14057dca1: add edx, esi
    rdx = t250;

    // 0x14057dca3: neg edx
    rdx = t251;

    // 0x14057dcad: sete bl
    rbx = t252;

    // 0x14057dcb0: and ebx, esi
    rbx = t253;

    // 0x14057dcb2: or ebx, edi
    rbx = t254;

    // 0x14057dcb4: add ebx, r11d
    rbx = t255;

    // 0x14057dcb7: mov rsi, r13
    rsi = v11546;

    // 0x14057dcba: add esi, r8d
    rsi = t256;

    // 0x14057dcbd: add esi, r9d
    rsi = t257;

    // 0x14057dcc0: sub esi, ebx
    rsi = t258;

    // 0x14057dccc: and rax, rdx
    rax = t259;

    // 0x14057dccf: shl rsi, 0x2e
    rsi = t260;

    // 0x14057dcd3: or rax, rsi
    rax = t261;

    // 0x14057dcda: mov rdx, rax
    rdx = v11742;

    // 0x14057dcdd: sub rdx, r10
    rdx = t262;

    // 0x14057dce0: sub rdx, r12
    rdx = t263;

    // 0x14057dceb: add rdx, r12
    rdx = v11349;

    // 0x14057dcee: add rdx, r10
    rdx = t264;

    // 0x14057dd02: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3139;

    // 0x14057dd0d: mov rax, qword ptr [rbp - 0x130]
    rax = v4948;

    // 0x14057dd17: imul rcx, qword ptr [rbp - 0x48]
    rcx = t265;

    // 0x14057dd1c: add rcx, rax
    rcx = t266;

    // 0x14057dd1f: mov r9, rcx
    r9 = v11831;

    // 0x14057dd2e: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5349;

    // 0x14057dd5c: mov rax, qword ptr [rbp - 0xd8]
    rax = v5501;

    // 0x14057dd78: mov r8, qword ptr [rbp - 0x28]
    r8 = v5879;

    // 0x14057dd7f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7150;

    // 0x14057dd8c: mov rsi, qword ptr [rbp - 0x138]
    rsi = v6484;

    // 0x14057dda8: mov rsi, r8
    rsi = v12011;

    // 0x14057deb0: mov rax, qword ptr [rbp - 0x150]
    rax = v3994;

    // 0x14057deb7: sub rax, r9
    rax = t267;

    // 0x14057dec1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10644;

    // 0x14057ded8: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v5857;

    // 0x14057dee2: mov r10, qword ptr [rbp - 0x118]
    r10 = v5349;

    // 0x14057dfa0: mov rax, qword ptr [rbp - 0xa8]
    rax = v7150;

    // 0x14057dfaa: mov rax, qword ptr [rbp - 0xd8]
    rax = v11908;

    // 0x14057e0d4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12237;

    // 0x14057e114: mov rax, qword ptr [rbp - 0x118]
    rax = v12854;

    // 0x14057e138: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13100;

    // 0x14057e18b: mov r11, qword ptr [rbp - 0x30]
    r11 = v13207;

    // 0x14057e20a: mov rax, qword ptr [rbp - 0xd8]
    rax = v13554;

    // 0x14057e257: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12854;

    // 0x14057e2c2: mov r14, qword ptr [rbp - 0x30]
    r14 = v13207;

    // 0x14057e2e9: mov r8, qword ptr [rbp - 0xd8]
    r8 = v13554;

    // 0x14057e309: mov r11, qword ptr [rbp - 0x38]
    r11 = v13873;

    // 0x14057e346: mov r10, qword ptr [rbp - 0x88]
    r10 = v13845;

    // 0x14057e3b1: or r15, r14
    r15 = v14456;

    // 0x14057e423: mov r8, qword ptr [rbp - 0x268]
    r8 = v10827;

    // 0x14057e464: or r15, rax
    r15 = v14730;

    // 0x14057e475: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v11831;

    // 0x14057e47c: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v12490;

    // 0x14057e483: lea rax, [rdx + rsi]
    rax = v14750;

    // 0x14057e487: sub r15, rax
    r15 = t268;

    // 0x14057e48a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3139;

    // 0x14057e491: sub rcx, rax
    rcx = t268;

    // 0x14057e499: add rsi, r15
    rsi = v14774;

    // 0x14057e49c: sub rcx, r15
    rcx = v14766;

    // 0x14057e49f: add rdx, rsi
    rdx = v14750;

    // 0x14057e4a2: mov rax, qword ptr [rbp - 0x150]
    rax = v12469;

    // 0x14057e4a9: sub rax, rsi
    rax = v14802;

    // 0x14057e4b1: add rdx, rcx
    rdx = v14794;

    // 0x14057e4b4: sub rax, rcx
    rax = v14804;

    // 0x14057e4b7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10965;

    // 0x14057e4c2: add rax, rdx
    rax = v14816;

    // 0x14057e4cc: mov rax, qword ptr [rbp - 0x10]
    rax = v11742;

    // 0x14057e4d0: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3152;

    // 0x14057e4d7: sub rax, rdx
    rax = t269;

    // 0x14057e4de: add rax, rdx
    rax = v14859;

    // 0x14057e4e5: mov eax, dword ptr [rbp - 0x1f0]
    rax = t270;

    // 0x14057e4eb: and al, byte ptr [rbp - 0x64]
    rax = t271;

    // 0x14057e4ee: movzx ecx, al
    rcx = t272;

    // 0x14057e4f1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8547;

    // 0x14057e4f8: and edi, ecx
    rdi = t273;

    // 0x14057e4fa: mov r10, rdi
    r10 = v14909;

    // 0x14057e4fd: mov r11, qword ptr [rbp - 0x298]
    r11 = v3191;

    // 0x14057e512: mov rcx, rdi
    rcx = v14920;

    // 0x14057e523: mov rax, rdi
    rax = v14920;

    // 0x14057e529: add rdx, rcx
    rdx = v14928;

    // 0x14057e52c: mov r9, qword ptr [rbp - 0x2a0]
    r9 = v3204;

    // 0x14057e53b: add r8, rdx
    r8 = v14941;

    // 0x14057e53e: add rax, r11
    rax = v14918;

    // 0x14057e541: mov r15, rax
    r15 = v14967;

    // 0x14057e55f: mov rax, rdi
    rax = v14920;

    // 0x14057e565: mov r13, rax
    r13 = v14995;

    // 0x14057e56c: add rdx, rcx
    rdx = v14987;

    // 0x14057e573: add r10, rdx
    r10 = v15013;

    // 0x14057e576: mov r14, qword ptr [rbp - 0x120]
    r14 = v2850;

    // 0x14057e586: sub r13, r11
    r13 = v15000;

    // 0x14057e589: mov rcx, r10
    rcx = v15025;

    // 0x14057e58c: mov rbx, r10
    rbx = v15025;

    // 0x14057e58f: sbb rcx, r9
    rcx = v15052;

    // 0x14057e599: mov rax, r13
    rax = v15044;

    // 0x14057e59c: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3563;

    // 0x14057e5a3: add rax, rsi
    rax = v15077;

    // 0x14057e5aa: mov r10, rcx
    r10 = v15056;

    // 0x14057e5c0: mov r9, r15
    r9 = v14975;

    // 0x14057e5c3: add r9, rdi
    r9 = v15123;

    // 0x14057e5d8: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8952;

    // 0x14057e5eb: mov rax, qword ptr [rbp - 0x50]
    rax = v10584;

    // 0x14057e5ef: add r11, rax
    r11 = t274;

    // 0x14057e5f2: add r11, 0xd1d70
    r11 = t275;

    // 0x14057e5fd: mov rcx, qword ptr [rbp - 0x208]
    rcx = v2673;

    // 0x14057e60a: mov r14, rdi
    r14 = v15123;

    // 0x14057e616: sbb r15, r10
    r15 = v15233;

    // 0x14057e619: mov rax, qword ptr [rbp - 0x40]
    rax = v14995;

    // 0x14057e61d: sub rax, rdi
    rax = v15243;

    // 0x14057e624: sbb rbx, r10
    rbx = v15054;

    // 0x14057e62e: mov r11, rdx
    r11 = v15165;

    // 0x14057e639: add r9, rdx
    r9 = v15289;

    // 0x14057e643: mov rbx, rdx
    rbx = v15289;

    // 0x14057e649: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v10989;

    // 0x14057e654: mov rax, rsi
    rax = v15077;

    // 0x14057e66f: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3529;

    // 0x14057e67d: add rsi, rdx
    rsi = v15352;

    // 0x14057e680: add rsi, rcx
    rsi = v15339;

    // 0x14057e683: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2815;

    // 0x14057e690: mov rdx, rbx
    rdx = v15312;

    // 0x14057e696: sbb r12, r11
    r12 = v15216;

    // 0x14057e699: add rax, r13
    rax = v15044;

    // 0x14057e6a3: mov r13, qword ptr [rbp - 0x170]
    r13 = v11126;

    // 0x14057e6aa: mov r9, qword ptr [rbp - 0x208]
    r9 = v2673;

    // 0x14057e6b5: sub rax, rdi
    rax = v15399;

    // 0x14057e6b8: sbb rsi, r10
    rsi = v15407;

    // 0x14057e6bb: mov r10, rbx
    r10 = v15312;

    // 0x14057e6be: sub rax, rbx
    rax = v15430;

    // 0x14057e6c1: sbb rsi, r11
    rsi = v15438;

    // 0x14057e6cc: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v15293;

    // 0x14057e6d3: add rbx, rax
    rbx = v15468;

    // 0x14057e6d9: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v11790;

    // 0x14057e6e7: mov cl, byte ptr [rbp - 0x19]
    rcx = t276;

    // 0x14057e6ea: and cl, byte ptr [rbp - 0x1a]
    rcx = t276;

    // 0x14057e6ed: and cl, byte ptr [rbp - 0x190]
    rcx = t276;

    // 0x14057e70c: sub rdx, rax
    rdx = v15383;

    // 0x14057e70f: sbb r12, rsi
    r12 = v15391;

    // 0x14057e712: add rdx, qword ptr [rbp - 0x40]
    rdx = v15245;

    // 0x14057e725: add rbx, rdx
    rbx = v15587;

    // 0x14057e72b: mov rcx, qword ptr [rbp - 0x280]
    rcx = v10395;

    // 0x14057e732: or ecx, dword ptr [rbp - 0xe8]
    rcx = t277;

    // 0x14057e73e: mov rdi, rcx
    rdi = v15617;

    // 0x14057e741: sub r14, r10
    r14 = v15225;

    // 0x14057e744: sbb r15, r11
    r15 = v15235;

    // 0x14057e747: mov rcx, r9
    rcx = v15417;

    // 0x14057e74a: mov r9, qword ptr [rbp - 0x150]
    r9 = v14838;

    // 0x14057e758: add r14, qword ptr [rbp - 0x38]
    r14 = v15079;

    // 0x14057e760: mov r9, qword ptr [rbp - 0x10]
    r9 = v14873;

    // 0x14057e76b: sub r14, rax
    r14 = v15657;

    // 0x14057e76e: sbb r15, rsi
    r15 = v15665;

    // 0x14057e771: sub r14, rdx
    r14 = v15686;

    // 0x14057e774: sbb r15, r12
    r15 = v15694;

    // 0x14057e77f: add r14, rbx
    r14 = v15591;

    // 0x14057e785: mov r12, rcx
    r12 = v15642;

    // 0x14057e796: mov rax, qword ptr [rbp - 0x210]
    rax = v2792;

    // 0x14057e79d: mov rdx, qword ptr [rbp - 0x2a8]
    rdx = v3217;

    // 0x14057e7a4: sub rdx, rax
    rdx = t278;

    // 0x14057e7a7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8770;

    // 0x14057e7ab: mov rcx, rdi
    rcx = v15778;

    // 0x14057e7ae: imul rcx, rdx
    rcx = t279;

    // 0x14057e7b2: mov rsi, qword ptr [rbp - 0x290]
    rsi = v4844;

    // 0x14057e7b9: sub rsi, rax
    rsi = t280;

    // 0x14057e7bc: add rax, rcx
    rax = t281;

    // 0x14057e7bf: sub rsi, rcx
    rsi = t282;

    // 0x14057e7c2: sub rdx, rcx
    rdx = t283;

    // 0x14057e7c5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10644;

    // 0x14057e7d0: add rax, rcx
    rax = v15796;

    // 0x14057e7d3: sub rdx, rcx
    rdx = v15812;

    // 0x14057e7d6: sub rsi, rcx
    rsi = v15804;

    // 0x14057e7d9: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v11290;

    // 0x14057e7e4: add rax, rcx
    rax = v15826;

    // 0x14057e7e7: sub rsi, rcx
    rsi = v15842;

    // 0x14057e7ea: sub rdx, rcx
    rdx = v15834;

    // 0x14057e7ed: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v10364;

    // 0x14057e7f8: add rax, rsi
    rax = v15856;

    // 0x14057e7fb: sub rdx, rsi
    rdx = v15872;

    // 0x14057e7fe: mov r14, qword ptr [rbp - 0x278]
    r14 = v10562;

    // 0x14057e809: add rdx, rax
    rdx = v15886;

    // 0x14057e814: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8421;

    // 0x14057e81b: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9150;

    // 0x14057e822: sub rdx, rcx
    rdx = t284;

    // 0x14057e82f: add rax, rdx
    rax = t285;

    // 0x14057e832: mov r8, qword ptr [rbp - 0x90]
    r8 = v9198;

    // 0x14057e83d: add rax, rcx
    rax = v15927;

    // 0x14057e84a: sub rcx, rax
    rcx = t286;

    // 0x14057e84d: mov r10, qword ptr [rbp - 0x60]
    r10 = v9387;

    // 0x14057e855: lea rdx, [rax + rcx]
    rdx = v15955;

    // 0x14057e859: mov r9, qword ptr [rbp - 0x188]
    r9 = v9980;

    // 0x14057e860: sub r9, rdx
    r9 = t287;

    // 0x14057e86d: add rsi, r9
    rsi = t288;

    // 0x14057e870: mov r9, qword ptr [rbp - 0x288]
    r9 = v10461;

    // 0x14057e877: sub r9, rax
    r9 = t289;

    // 0x14057e87a: sub r9, rcx
    r9 = v16003;

    // 0x14057e87d: mov r11, qword ptr [rbp - 0x58]
    r11 = v10042;

    // 0x14057e885: sub r9, rsi
    r9 = v16011;

    // 0x14057e892: add rax, r9
    rax = t290;

    // 0x14057e895: add rdx, qword ptr [rbp - 0x218]
    rdx = t291;

    // 0x14057e89c: add rdx, rsi
    rdx = v16043;

    // 0x14057e8a9: add rcx, rdx
    rcx = t292;

    // 0x14057e8b0: add rcx, rax
    rcx = v16061;

    // 0x14057e8c4: mov rax, rdi
    rax = v15778;

    // 0x14057e8c7: imul r9, rdi
    r9 = t293;

    // 0x14057e8dd: add rcx, r9
    rcx = t294;

    // 0x14057e8f2: imul rax, rdx
    rax = t295;

    // 0x14057e8f6: sub r9, rcx
    r9 = v16093;

    // 0x14057e903: add rsi, r9
    rsi = t296;

    // 0x14057e90a: sub r9, rsi
    r9 = v16128;

    // 0x14057e90d: mov r15, rsi
    r15 = v16146;

    // 0x14057e910: add rdx, r9
    rdx = t297;

    // 0x14057e917: sub r9, rdx
    r9 = v16150;

    // 0x14057e924: lea rdi, [r9 + rsi]
    rdi = t298;

    // 0x14057e92c: sub r9, rdi
    r9 = v16172;

    // 0x14057e939: add r8, r9
    r8 = t299;

    // 0x14057e940: sub r9, r8
    r9 = v16188;

    // 0x14057e943: add r9, rsi
    r9 = t300;

    // 0x14057e94a: add rax, qword ptr [rbp - 0x1e0]
    rax = t301;

    // 0x14057e951: add rax, rcx
    rax = v16230;

    // 0x14057e954: add rax, r15
    rax = v16238;

    // 0x14057e957: add rax, rdx
    rax = v16246;

    // 0x14057e95a: add rax, rdi
    rax = v16254;

    // 0x14057e95d: add rax, r8
    rax = v16262;

    // 0x14057e960: add rax, r9
    rax = v16270;

    // 0x14057e96d: add rcx, rax
    rcx = t302;

    // 0x14057e970: add rcx, qword ptr [rbp - 0x50]
    rcx = t303;

    // 0x14057e97b: pop rbp
    rbp = v2057;

    // 0x140469203: mov rsp, r12
    rsp = v15742;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15322;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15415;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v15490;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15644;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15673;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v15908;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140469213: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403d2dbd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14180b458: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14180b469: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14057c2a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14057c2bb: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = t388;
    *(uint8_t*)0x7fff001fec26 = t389;
    *(uint8_t*)0x7fff001fec25 = t390;
    *(uint8_t*)0x7fff001fec24 = t391;
    *(uint8_t*)0x7fff001fec23 = t392;
    *(uint8_t*)0x7fff001fec22 = t393;
    *(uint8_t*)0x7fff001fec21 = t394;
    *(uint64_t*)0x7fff001fec20 = v2792;

    // 0x14057c2de: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe24bf98b7f175467;

    // 0x14057c2f6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe24bf98b7f175468;

    // 0x14057c2fc: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v2850;

    // 0x14057c316: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x949c356e602b589d;

    // 0x14057c31c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v2892;

    // 0x14057c32f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x949c356e602b589e;

    // 0x14057c332: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x2a;
    *(uint8_t*)0x7fff001fed4e = 0x3;
    *(uint8_t*)0x7fff001fed4d = 0x7d;
    *(uint8_t*)0x7fff001fed4c = 0xe9;
    *(uint8_t*)0x7fff001fed4b = 0x4d;
    *(uint8_t*)0x7fff001fed4a = 0xf5;
    *(uint8_t*)0x7fff001fed49 = 0x78;
    *(uint64_t*)0x7fff001fed48 = v2815;

    // 0x14057c34e: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2933;

    // 0x14057c361: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x45491822be5e3c9a;

    // 0x14057c36c: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t395;
    *(uint8_t*)0x7fff001fecf6 = t396;
    *(uint8_t*)0x7fff001fecf5 = t397;
    *(uint8_t*)0x7fff001fecf4 = t398;
    *(uint8_t*)0x7fff001fecf3 = t399;
    *(uint8_t*)0x7fff001fecf2 = t400;
    *(uint8_t*)0x7fff001fecf1 = t401;
    *(uint64_t*)0x7fff001fecf0 = v2981;

    // 0x14057c377: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2994;

    // 0x14057c393: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0xbe;
    *(uint8_t*)0x7fff001fec1e = 0x53;
    *(uint8_t*)0x7fff001fec1d = 0xf9;
    *(uint8_t*)0x7fff001fec1c = 0xda;
    *(uint8_t*)0x7fff001fec1b = 0xc6;
    *(uint8_t*)0x7fff001fec1a = 0xe5;
    *(uint8_t*)0x7fff001fec19 = 0x9;
    *(uint64_t*)0x7fff001fec18 = v3031;

    // 0x14057c39f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t402;
    *(uint8_t*)0x7fff001fec86 = t403;
    *(uint8_t*)0x7fff001fec85 = t404;
    *(uint8_t*)0x7fff001fec84 = t405;
    *(uint8_t*)0x7fff001fec83 = t406;
    *(uint8_t*)0x7fff001fec82 = t407;
    *(uint8_t*)0x7fff001fec81 = t408;
    *(uint64_t*)0x7fff001fec80 = v3044;

    // 0x14057c3ab: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t409;
    *(uint8_t*)0x7fff001fec76 = t410;
    *(uint8_t*)0x7fff001fec75 = t411;
    *(uint8_t*)0x7fff001fec74 = t412;
    *(uint8_t*)0x7fff001fec73 = t413;
    *(uint8_t*)0x7fff001fec72 = t414;
    *(uint8_t*)0x7fff001fec71 = t415;
    *(uint64_t*)0x7fff001fec70 = v3057;

    // 0x14057c3b7: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3070;

    // 0x14057c3ce: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3085;

    // 0x14057c3da: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x40;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x3d;
    *(uint64_t*)0x7fff001fec50 = v3098;

    // 0x14057c3e9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3111;

    // 0x14057c3fd: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t416;
    *(uint8_t*)0x7fff001fec66 = t417;
    *(uint8_t*)0x7fff001fec65 = t418;
    *(uint8_t*)0x7fff001fec64 = t419;
    *(uint8_t*)0x7fff001fec63 = t420;
    *(uint8_t*)0x7fff001fec62 = t421;
    *(uint8_t*)0x7fff001fec61 = t422;
    *(uint64_t*)0x7fff001fec60 = v3126;

    // 0x14057c40c: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3139;

    // 0x14057c41b: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t423;
    *(uint8_t*)0x7fff001fec3e = t424;
    *(uint8_t*)0x7fff001fec3d = t425;
    *(uint8_t*)0x7fff001fec3c = t426;
    *(uint8_t*)0x7fff001fec3b = t427;
    *(uint8_t*)0x7fff001fec3a = t428;
    *(uint8_t*)0x7fff001fec39 = t429;
    *(uint64_t*)0x7fff001fec38 = v3152;

    // 0x14057c42a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t430;
    *(uint8_t*)0x7fff001fee0e = t431;
    *(uint8_t*)0x7fff001fee0d = t432;
    *(uint8_t*)0x7fff001fee0c = t433;
    *(uint8_t*)0x7fff001fee0b = t434;
    *(uint8_t*)0x7fff001fee0a = t435;
    *(uint8_t*)0x7fff001fee09 = t436;
    *(uint64_t*)0x7fff001fee08 = v3165;

    // 0x14057c436: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t437;
    *(uint8_t*)0x7fff001fec8e = t438;
    *(uint8_t*)0x7fff001fec8d = t439;
    *(uint8_t*)0x7fff001fec8c = t440;
    *(uint8_t*)0x7fff001fec8b = t441;
    *(uint8_t*)0x7fff001fec8a = t442;
    *(uint8_t*)0x7fff001fec89 = t443;
    *(uint64_t*)0x7fff001fec88 = v3178;

    // 0x14057c445: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3191;

    // 0x14057c454: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3204;

    // 0x14057c463: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = t444;
    *(uint8_t*)0x7fff001feb8e = t445;
    *(uint8_t*)0x7fff001feb8d = t446;
    *(uint8_t*)0x7fff001feb8c = t447;
    *(uint8_t*)0x7fff001feb8b = t448;
    *(uint8_t*)0x7fff001feb8a = t449;
    *(uint8_t*)0x7fff001feb89 = t450;
    *(uint64_t*)0x7fff001feb88 = v3217;

    // 0x14057c490: cmp rdi, rdx
    *(bytes<0>*)<sym> = t451;

    // 0x14057c493: adc esi, 0
    *(bytes<0>*)<sym> = t452;

    // 0x14057c49d: mov edx, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x14057c4ab: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3312;

    // 0x14057c4b8: lea edx, [r10 + rbx]
    *(bytes<0>*)<sym> = t454;

    // 0x14057c4c1: and edx, edi
    *(bytes<0>*)<sym> = t455;

    // 0x14057c4ca: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v2673;

    // 0x14057c4d4: cmp edx, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x14057c4da: add r15d, r12d
    *(bytes<0>*)<sym> = t457;

    // 0x14057c4f1: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t458;

    // 0x14057c4fc: and r13d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x14057c4ff: add r13d, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x14057c54d: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3529;

    // 0x14057c568: mov qword ptr [rbp - 0x200], rbx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3563;

    // 0x14057c5a1: cmp r8, rsi
    *(bytes<0>*)<sym> = t461;

    // 0x14057c5a4: adc edx, 0
    *(bytes<0>*)<sym> = t462;

    // 0x14057c5bd: lea r15d, [rax + 0x10]
    *(bytes<0>*)<sym> = t463;

    // 0x14057c5c6: and r15d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14057c5d2: cmp r15d, 0x10
    *(bytes<0>*)<sym> = t465;

    // 0x14057c5d9: add r8d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x14057c5ed: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t467;

    // 0x14057c5f8: and r12d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x14057c5fb: add r12d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x14057c624: mov eax, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x14057c627: and eax, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14057c62b: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint32_t*)0x7fff001fede0 = v3845;

    // 0x14057c62e: lea eax, [r10 + 0x2b4]
    *(bytes<0>*)<sym> = t475;

    // 0x14057c635: and eax, esi
    *(bytes<0>*)<sym> = t476;

    // 0x14057c63a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t477;
    *(uint8_t*)0x7fff001fed86 = t478;
    *(uint8_t*)0x7fff001fed85 = t479;
    *(uint8_t*)0x7fff001fed84 = t480;
    *(uint8_t*)0x7fff001fed83 = t481;
    *(uint8_t*)0x7fff001fed82 = t482;
    *(uint8_t*)0x7fff001fed81 = t483;
    *(uint64_t*)0x7fff001fed80 = v3083;

    // 0x14057c645: mov ecx, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x14057c648: and ecx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14057c64a: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint32_t*)0x7fff001fedf0 = v3896;

    // 0x14057c653: cmp eax, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x14057c655: mov esi, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x14057c658: adc esi, 0
    *(bytes<0>*)<sym> = t490;

    // 0x14057c665: and r12d, r8d
    *(bytes<0>*)<sym> = t491;

    // 0x14057c66c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t492;
    *(uint8_t*)0x7fff001fedee = t493;
    *(uint8_t*)0x7fff001feded = t494;
    *(uint8_t*)0x7fff001fedec = t495;
    *(uint8_t*)0x7fff001fedeb = t496;
    *(uint8_t*)0x7fff001fedea = t497;
    *(uint8_t*)0x7fff001fede9 = t498;
    *(uint64_t*)0x7fff001fede8 = v3957;

    // 0x14057c670: cmp r12d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14057c673: mov esi, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x14057c67e: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v3994;

    // 0x14057c685: movzx edx, sil
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x14057c6dd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4102;

    // 0x14057c6fd: movdqu xmmword ptr [r11 + r9], xmm1
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint128_t*)0x7fff001fec00 = 0x0;

    // 0x14057c733: mov qword ptr [rdx + rax], rbx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3994;

    // 0x14057c7ad: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4339;

    // 0x14057c93b: cmp rbx, r14
    *(bytes<0>*)<sym> = v4633;

    // 0x14057c941: cmp rax, r14
    *(bytes<0>*)<sym> = v4777;

    // 0x14057c954: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v4844;

    // 0x14057c96e: cmp r8, r15
    *(bytes<0>*)<sym> = v4793;

    // 0x14057c977: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057c9b6: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xa5;
    *(uint8_t*)0x7fff001fed06 = 0xee;
    *(uint8_t*)0x7fff001fed05 = 0xb1;
    *(uint8_t*)0x7fff001fed04 = 0xd4;
    *(uint64_t*)0x7fff001fed00 = v4948;

    // 0x14057ca00: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v5056;

    // 0x14057ca22: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t503;
    *(uint8_t*)0x7fff001fed9e = t504;
    *(uint8_t*)0x7fff001fed9d = t505;
    *(uint8_t*)0x7fff001fed9c = t506;
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint64_t*)0x7fff001fed98 = v5092;

    // 0x14057ca47: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t510;
    *(uint8_t*)0x7fff001feca6 = t511;
    *(uint8_t*)0x7fff001feca5 = t512;
    *(uint8_t*)0x7fff001feca4 = t513;
    *(uint8_t*)0x7fff001feca3 = t514;
    *(uint8_t*)0x7fff001feca2 = t515;
    *(uint8_t*)0x7fff001feca1 = t516;
    *(uint64_t*)0x7fff001feca0 = v5143;

    // 0x14057ca55: lea esi, [rax + 0x2c4]
    *(bytes<0>*)<sym> = t517;

    // 0x14057ca60: and esi, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x14057ca62: cmp esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t519;

    // 0x14057ca65: adc r13d, 0
    *(bytes<0>*)<sym> = t520;

    // 0x14057ca73: and eax, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x14057ca75: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t522;

    // 0x14057ca7e: movzx eax, al
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x14057ca9b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t525;
    *(uint8_t*)0x7fff001fedd6 = t526;
    *(uint8_t*)0x7fff001fedd5 = t527;
    *(uint8_t*)0x7fff001fedd4 = t528;
    *(uint8_t*)0x7fff001fedd3 = t529;
    *(uint8_t*)0x7fff001fedd2 = t530;
    *(uint8_t*)0x7fff001fedd1 = t531;
    *(uint64_t*)0x7fff001fedd0 = v5256;

    // 0x14057caa3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t532;
    *(uint8_t*)0x7fff001fedde = t533;
    *(uint8_t*)0x7fff001feddd = t534;
    *(uint8_t*)0x7fff001feddc = t535;
    *(uint8_t*)0x7fff001feddb = t536;
    *(uint8_t*)0x7fff001fedda = t537;
    *(uint8_t*)0x7fff001fedd9 = t538;
    *(uint64_t*)0x7fff001fedd8 = v5284;

    // 0x14057cabd: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5307;

    // 0x14057cb1b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5422;

    // 0x14057cb29: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v5349;

    // 0x14057cb39: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14057cb56: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cb60: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14057cb6c: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xfffe0002;

    // 0x14057cb7d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5501;

    // 0x14057cb89: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cbad: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5660;

    // 0x14057cbce: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cc20: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t539;
    *(uint8_t*)0x7fff001fed26 = t540;
    *(uint8_t*)0x7fff001fed25 = t541;
    *(uint8_t*)0x7fff001fed24 = t542;
    *(uint8_t*)0x7fff001fed23 = t543;
    *(uint8_t*)0x7fff001fed22 = t544;
    *(uint8_t*)0x7fff001fed21 = t545;
    *(uint64_t*)0x7fff001fed20 = v5836;

    // 0x14057cc47: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5879;

    // 0x14057cc4b: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5857;

    // 0x14057cc5b: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5861;

    // 0x14057ccb2: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6051;

    // 0x14057ccbb: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6071;

    // 0x14057ccd5: cmp r8d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057ccdf: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x14057cce9: cmp dword ptr [rbp - 0xd0], edx
    *(bytes<0>*)<sym> = 0xfffe0003;

    // 0x14057ccfc: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cd05: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6193;

    // 0x14057cd0b: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffe0003;

    // 0x14057cd18: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v6234;

    // 0x14057cd38: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14057cd66: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cd6c: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14057cdda: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6484;

    // 0x14057ce4d: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6697;

    // 0x14057ce72: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x14057ce83: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6769;

    // 0x14057ce8d: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x14057ce95: cmp r12d, edi
    *(bytes<0>*)<sym> = 0xfffe0005;

    // 0x14057cea4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057ceb0: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xfffe0005;

    // 0x14057cee2: mov dword ptr [rbp - 0x90], r13d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14057ceec: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v6820;

    // 0x14057cf26: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057cf2c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7077;

    // 0x14057cf5c: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v7137;

    // 0x14057cf6d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7150;

    // 0x14057cfdd: mov qword ptr [rbp - 0x198], r10
    *(uint64_t*)0x7fff001fec98 = v7327;

    // 0x14057cff5: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057d00a: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xfffe0009;

    // 0x14057d026: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057d02c: mov dword ptr [rbp - 0x128], r13d
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14057d035: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xfffe0009;

    // 0x14057d043: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x14057d04c: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14057d05b: mov dword ptr [rbp - 0x64], r10d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14057d065: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14057d0b1: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057d0b7: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7682;

    // 0x14057d132: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7744;

    // 0x14057d15e: mov dword ptr [rbp - 0x48], r11d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14057d16e: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x14057d171: mov dword ptr [rbp - 0x10], r9d
    *(uint32_t*)0x7fff001fee20 = 0x10;

    // 0x14057d17c: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xfffe0011;

    // 0x14057d186: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xfffe0011;

    // 0x14057d190: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xfffffff0;

    // 0x14057d19d: mov dword ptr [rbp - 0x110], r12d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x14057d1b4: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057d1f9: cmp r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057d29f: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t546;
    *(uint8_t*)0x7fff001fecde = t547;
    *(uint8_t*)0x7fff001fecdd = t548;
    *(uint8_t*)0x7fff001fecdc = t549;
    *(uint8_t*)0x7fff001fecdb = t550;
    *(uint8_t*)0x7fff001fecda = t551;
    *(uint8_t*)0x7fff001fecd9 = t552;
    *(uint64_t*)0x7fff001fecd8 = v8421;

    // 0x14057d2c0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x14057d2c7: mov byte ptr [rbp - 0x64], r9b
    *(uint8_t*)0x7fff001fedcc = t554;
    *(uint8_t*)0x7fff001fedcc = t554;

    // 0x14057d306: cmp r8, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x14057d30f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8547;

    // 0x14057d345: mov ebx, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x14057d357: cmp rdi, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x14057d35d: mov r10d, edx
    *(bytes<0>*)<sym> = t558;

    // 0x14057d360: mov dword ptr [rbp - 0x1f0], edx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = t559;
    *(uint32_t*)0x7fff001fec40 = t558;

    // 0x14057d3c8: movzx ecx, bl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x14057d3cb: and ecx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x14057d3ce: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v8770;

    // 0x14057d3fa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8815;

    // 0x14057d415: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8841;

    // 0x14057d41f: mov byte ptr [rbp - 0x1b], bl
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x14057d463: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xf9;
    *(uint8_t*)0x7fff001fedbe = 0xf3;
    *(uint8_t*)0x7fff001fedbd = 0x94;
    *(uint8_t*)0x7fff001fedbc = 0xd;
    *(uint64_t*)0x7fff001fedb8 = v8934;

    // 0x14057d46d: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8952;

    // 0x14057d4a4: mov dword ptr [rcx + r12], r15d
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x14057d4af: mov edx, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x14057d4c9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x4c;
    *(uint8_t*)0x7fff001fedc6 = 0xf9;
    *(uint8_t*)0x7fff001fedc5 = 0x9f;
    *(uint8_t*)0x7fff001fedc4 = 0xe4;
    *(uint64_t*)0x7fff001fedc0 = v9064;

    // 0x14057d4d2: mov dword ptr [rbp - 0x1ec], ecx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x14057d51d: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x66;
    *(uint8_t*)0x7fff001fec8e = 0xb2;
    *(uint8_t*)0x7fff001fec8d = 0xa;
    *(uint8_t*)0x7fff001fec8c = 0x32;
    *(uint8_t*)0x7fff001fec8b = 0x1a;
    *(uint8_t*)0x7fff001fec8a = 0x5;
    *(uint8_t*)0x7fff001fec89 = 0x8b;
    *(uint64_t*)0x7fff001fec88 = v9150;

    // 0x14057d53f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9198;

    // 0x14057d5bc: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t571;
    *(uint8_t*)0x7fff001fede6 = t572;
    *(uint8_t*)0x7fff001fede5 = t573;
    *(uint8_t*)0x7fff001fede4 = t574;
    *(uint8_t*)0x7fff001fede3 = t575;
    *(uint8_t*)0x7fff001fede2 = t576;
    *(uint8_t*)0x7fff001fede1 = t577;
    *(uint64_t*)0x7fff001fede0 = v9260;

    // 0x14057d5d6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9387;

    // 0x14057d5ee: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9413;

    // 0x14057d63c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9497;

    // 0x14057d647: mov byte ptr [rbp - 0x1a], r13b
    *(uint8_t*)0x7fff001fee16 = 0x1;

    // 0x14057d68a: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9588;

    // 0x14057d694: mov byte ptr [rbp - 0x19], dl
    *(uint8_t*)0x7fff001fee17 = 0x1;

    // 0x14057d709: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0xb1;
    *(uint8_t*)0x7fff001febee = 0xb1;
    *(uint8_t*)0x7fff001febed = 0xfe;
    *(uint8_t*)0x7fff001febec = 0xc;
    *(uint8_t*)0x7fff001febeb = 0xee;
    *(uint8_t*)0x7fff001febea = 0x16;
    *(uint8_t*)0x7fff001febe9 = 0xc5;
    *(uint64_t*)0x7fff001febe8 = v9732;

    // 0x14057d713: mov byte ptr [rbp - 0x18], dl
    *(uint8_t*)0x7fff001fee18 = 0x0;

    // 0x14057d752: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x3b;
    *(uint8_t*)0x7fff001febf6 = 0x26;
    *(uint8_t*)0x7fff001febf5 = 0x4a;
    *(uint8_t*)0x7fff001febf4 = 0xd;
    *(uint8_t*)0x7fff001febf3 = 0x64;
    *(uint8_t*)0x7fff001febf2 = 0x6f;
    *(uint8_t*)0x7fff001febf1 = 0xad;
    *(uint64_t*)0x7fff001febf0 = v9816;

    // 0x14057d75d: mov byte ptr [rbp - 0x17], sil
    *(uint8_t*)0x7fff001fee19 = 0x0;

    // 0x14057d79e: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x7e;
    *(uint8_t*)0x7fff001febfe = 0x31;
    *(uint8_t*)0x7fff001febfd = 0xe5;
    *(uint8_t*)0x7fff001febfc = 0x64;
    *(uint8_t*)0x7fff001febfb = 0x84;
    *(uint8_t*)0x7fff001febfa = 0x4f;
    *(uint8_t*)0x7fff001febf9 = 0xb0;
    *(uint64_t*)0x7fff001febf8 = v9907;

    // 0x14057d7a9: mov byte ptr [rbp - 0x16], sil
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x14057d7d9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xee;
    *(uint8_t*)0x7fff001fecae = 0x30;
    *(uint8_t*)0x7fff001fecad = 0xf1;
    *(uint8_t*)0x7fff001fecac = 0xc3;
    *(uint8_t*)0x7fff001fecab = 0x66;
    *(uint8_t*)0x7fff001fecaa = 0x50;
    *(uint8_t*)0x7fff001feca9 = 0xcd;
    *(uint64_t*)0x7fff001feca8 = v9980;

    // 0x14057d801: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10042;

    // 0x14057d91c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10364;

    // 0x14057d932: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10395;

    // 0x14057d968: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = t578;
    *(uint8_t*)0x7fff001febae = t579;
    *(uint8_t*)0x7fff001febad = t580;
    *(uint8_t*)0x7fff001febac = t581;
    *(uint8_t*)0x7fff001febab = t582;
    *(uint8_t*)0x7fff001febaa = t583;
    *(uint8_t*)0x7fff001feba9 = t584;
    *(uint64_t*)0x7fff001feba8 = v10461;

    // 0x14057d9a2: mov r10d, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x14057d9ac: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10562;

    // 0x14057d9b6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v10584;

    // 0x14057da15: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10644;

    // 0x14057da2b: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10713;

    // 0x14057da34: cmp dword ptr [rbp - 0x10], 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057da41: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x14057da4e: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v10759;

    // 0x14057da5a: mov dword ptr [rbp - 0x1e8], ecx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14057da6b: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057da71: mov byte ptr [rbp - 0x15], al
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x14057da79: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10827;

    // 0x14057dae1: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10965;

    // 0x14057daeb: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t593;
    *(uint8_t*)0x7fff001fec86 = t594;
    *(uint8_t*)0x7fff001fec85 = t595;
    *(uint8_t*)0x7fff001fec84 = t596;
    *(uint8_t*)0x7fff001fec83 = t597;
    *(uint8_t*)0x7fff001fec82 = t598;
    *(uint8_t*)0x7fff001fec81 = t599;
    *(uint64_t*)0x7fff001fec80 = v10989;

    // 0x14057db61: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t600;
    *(uint8_t*)0x7fff001fecc6 = t601;
    *(uint8_t*)0x7fff001fecc5 = t602;
    *(uint8_t*)0x7fff001fecc4 = t603;
    *(uint8_t*)0x7fff001fecc3 = t604;
    *(uint8_t*)0x7fff001fecc2 = t605;
    *(uint8_t*)0x7fff001fecc1 = t606;
    *(uint64_t*)0x7fff001fecc0 = v11126;

    // 0x14057dba6: or ebx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x14057dba8: cmp rdx, rsi
    *(bytes<0>*)<sym> = t608;

    // 0x14057dbab: adc r10d, edi
    *(bytes<0>*)<sym> = t609;

    // 0x14057dbb1: cmp rdx, rcx
    *(bytes<0>*)<sym> = v11181;

    // 0x14057dbb4: sbb r10d, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x14057dbd6: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v11290;

    // 0x14057dc00: or edx, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x14057dc03: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t611;

    // 0x14057dc16: and r8d, edx
    *(bytes<0>*)<sym> = t612;

    // 0x14057dc38: lea r11d, [rdx + rdi]
    *(bytes<0>*)<sym> = t613;

    // 0x14057dc3c: or edx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x14057dc40: cmp esi, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x14057dc48: cmp eax, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x14057dc4f: add r11d, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x14057dc55: and ecx, r15d
    *(bytes<0>*)<sym> = t616;

    // 0x14057dc58: sub r11d, edx
    *(bytes<0>*)<sym> = t617;

    // 0x14057dc5b: sub r11d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14057dc5e: and r15d, r11d
    *(bytes<0>*)<sym> = t619;

    // 0x14057dc76: or r11d, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x14057dc7c: cmp r9d, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x14057dc83: add edi, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x14057dc88: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t623;

    // 0x14057dc92: and r9d, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x14057dc95: or r9d, r14d
    *(bytes<0>*)<sym> = t625;

    // 0x14057dc9a: cmp r15d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x14057dca1: add edx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x14057dca3: neg edx
    *(bytes<0>*)<sym> = t628;

    // 0x14057dca7: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t629;

    // 0x14057dcb0: and ebx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x14057dcb2: or ebx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x14057dcb4: add ebx, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x14057dcba: add esi, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x14057dcbd: add esi, r9d
    *(bytes<0>*)<sym> = t633;

    // 0x14057dcc0: sub esi, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x14057dcd6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v11742;

    // 0x14057dcf1: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t642;
    *(uint8_t*)0x7fff001fec6e = t643;
    *(uint8_t*)0x7fff001fec6d = t644;
    *(uint8_t*)0x7fff001fec6c = t645;
    *(uint8_t*)0x7fff001fec6b = t646;
    *(uint8_t*)0x7fff001fec6a = t647;
    *(uint8_t*)0x7fff001fec69 = t648;
    *(uint64_t*)0x7fff001fec68 = v11790;

    // 0x14057dd22: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t649;
    *(uint8_t*)0x7fff001fec76 = t650;
    *(uint8_t*)0x7fff001fec75 = t651;
    *(uint8_t*)0x7fff001fec74 = t652;
    *(uint8_t*)0x7fff001fec73 = t653;
    *(uint8_t*)0x7fff001fec72 = t654;
    *(uint8_t*)0x7fff001fec71 = t655;
    *(uint64_t*)0x7fff001fec70 = v11831;

    // 0x14057dd42: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x3f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint32_t*)0x7fff001fecb0 = 0x3ffffffe;

    // 0x14057dd65: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v11908;

    // 0x14057dddb: mov dword ptr [rbp - 0x178], ebx
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x80000002;

    // 0x14057de37: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12237;

    // 0x14057deba: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t656;
    *(uint8_t*)0x7fff001fece6 = t657;
    *(uint8_t*)0x7fff001fece5 = t658;
    *(uint8_t*)0x7fff001fece4 = t659;
    *(uint8_t*)0x7fff001fece3 = t660;
    *(uint8_t*)0x7fff001fece2 = t661;
    *(uint8_t*)0x7fff001fece1 = t662;
    *(uint64_t*)0x7fff001fece0 = v12469;

    // 0x14057decc: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12490;

    // 0x14057df00: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14057df0e: and dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14057df2a: and dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14057df39: mov dword ptr [rbp - 0xf0], r11d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14057df42: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14057df47: mov dword ptr [rbp - 0xf4], ebx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14057df50: mov dword ptr [rbp - 0x1a0], r13d
    *(uint8_t*)0x7fff001fec93 = 0x3f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint32_t*)0x7fff001fec90 = 0x3fffffef;

    // 0x14057df59: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14057df62: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x14057df70: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x3ffffffe;

    // 0x14057df82: cmp r12d, edi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x14057df8c: cmp dword ptr [rbp - 0x104], 0
    *(bytes<0>*)<sym> = 0x1;

    // 0x14057dfa7: cmp eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x14057dfb9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12854;

    // 0x14057dfc8: cmp dword ptr [rbp - 0x138], esi
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x14057dfda: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xc0000002;

    // 0x14057dfea: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057dff2: cmp dword ptr [rbp - 0xe0], edi
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x14057dffb: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14057e003: cmp dword ptr [rbp - 0x68], esi
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x14057e009: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14057e011: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e017: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14057e030: cmp dword ptr [rbp - 0x80], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e037: mov dword ptr [rbp - 0xe0], edi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14057e056: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e05b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13100;

    // 0x14057e061: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xc0000003;

    // 0x14057e06f: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x14057e090: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e096: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13207;

    // 0x14057e09c: cmp dword ptr [rbp - 0xa0], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e0a5: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x14057e0c1: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14057e0ca: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x40000003;

    // 0x14057e0ef: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e0fa: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xc0000005;

    // 0x14057e100: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14057e10d: mov dword ptr [rbp - 0xfc], r10d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x14057e11e: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xfd;
    *(uint32_t*)0x7fff001fed2c = 0x3ffffffd;

    // 0x14057e167: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xc0000009;

    // 0x14057e16d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14057e175: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e17b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13554;

    // 0x14057e19a: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x3;

    // 0x14057e1bf: cmp dword ptr [rbp - 0x38], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e1c7: mov dword ptr [rbp - 0x130], esi
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14057e1cf: cmp dword ptr [rbp - 0xf0], ebx
    *(bytes<0>*)<sym> = 0xc0000009;

    // 0x14057e1db: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14057e222: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x3;

    // 0x14057e237: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xc0000011;

    // 0x14057e23d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13845;

    // 0x14057e246: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e24c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13873;

    // 0x14057e27d: cmp dword ptr [rbp - 0x258], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e286: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14057e28b: cmp dword ptr [rbp - 0x100], r11d
    *(bytes<0>*)<sym> = 0xc0000011;

    // 0x14057e379: cmp r15d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e3c8: mov dword ptr [rbp - 0x28], r12d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14057e3d2: cmp dword ptr [rbp - 0x1e8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e3f1: cmp r10d, 0x3ffffff1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e402: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x14057e409: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffffffd;

    // 0x14057e41a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x3;

    // 0x14057e42d: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e439: cmp dword ptr [rbp - 0x28], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14057e4c5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t663;
    *(uint8_t*)0x7fff001fece6 = t664;
    *(uint8_t*)0x7fff001fece5 = t665;
    *(uint8_t*)0x7fff001fece4 = t666;
    *(uint8_t*)0x7fff001fece3 = t667;
    *(uint8_t*)0x7fff001fece2 = t668;
    *(uint8_t*)0x7fff001fece1 = t669;
    *(uint64_t*)0x7fff001fece0 = v14838;

    // 0x14057e4e1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v14873;

    // 0x14057e4e5: mov eax, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t558;

    // 0x14057e4ee: movzx ecx, al
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x14057e4f8: and edi, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x14057e568: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14995;

    // 0x14057e592: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15056;

    // 0x14057e5a6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15079;

    // 0x14057e5b4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15100;

    // 0x14057e5f9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t680;
    *(uint8_t*)0x7fff001fede6 = t681;
    *(uint8_t*)0x7fff001fede5 = t682;
    *(uint8_t*)0x7fff001fede4 = t683;
    *(uint8_t*)0x7fff001fede3 = t684;
    *(uint8_t*)0x7fff001fede2 = t685;
    *(uint8_t*)0x7fff001fede1 = t686;
    *(uint64_t*)0x7fff001fede0 = v15184;

    // 0x14057e604: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t680;
    *(uint8_t*)0x7fff001fee46 = t681;
    *(uint8_t*)0x7fff001fee45 = t682;
    *(uint8_t*)0x7fff001fee44 = t683;
    *(uint8_t*)0x7fff001fee43 = t684;
    *(uint8_t*)0x7fff001fee42 = t685;
    *(uint8_t*)0x7fff001fee41 = t686;
    *(uint64_t*)0x7fff001fee40 = v15184;

    // 0x14057e620: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15245;

    // 0x14057e627: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15264;

    // 0x14057e63c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15293;

    // 0x14057e650: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t687;
    *(uint8_t*)0x7fff001fee4e = t688;
    *(uint8_t*)0x7fff001fee4d = t689;
    *(uint8_t*)0x7fff001fee4c = t690;
    *(uint8_t*)0x7fff001fee4b = t691;
    *(uint8_t*)0x7fff001fee4a = t692;
    *(uint8_t*)0x7fff001fee49 = t693;
    *(uint64_t*)0x7fff001fee48 = v15322;

    // 0x14057e6b1: mov qword ptr [r9 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t694;
    *(uint8_t*)0x7fff001fee76 = t695;
    *(uint8_t*)0x7fff001fee75 = t696;
    *(uint8_t*)0x7fff001fee74 = t697;
    *(uint8_t*)0x7fff001fee73 = t698;
    *(uint8_t*)0x7fff001fee72 = t699;
    *(uint8_t*)0x7fff001fee71 = t700;
    *(uint64_t*)0x7fff001fee70 = v15415;

    // 0x14057e6e0: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t701;
    *(uint8_t*)0x7fff001fef2e = t702;
    *(uint8_t*)0x7fff001fef2d = t703;
    *(uint8_t*)0x7fff001fef2c = t704;
    *(uint8_t*)0x7fff001fef2b = t705;
    *(uint8_t*)0x7fff001fef2a = t706;
    *(uint8_t*)0x7fff001fef29 = t707;
    *(uint64_t*)0x7fff001fef28 = v15490;

    // 0x14057e732: or ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t708;

    // 0x14057e751: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v15644;

    // 0x14057e764: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t716;
    *(uint8_t*)0x7fff001fef46 = t717;
    *(uint8_t*)0x7fff001fef45 = t718;
    *(uint8_t*)0x7fff001fef44 = t719;
    *(uint8_t*)0x7fff001fef43 = t720;
    *(uint8_t*)0x7fff001fef42 = t721;
    *(uint8_t*)0x7fff001fef41 = t722;
    *(uint64_t*)0x7fff001fef40 = v15673;

    // 0x14057e788: mov qword ptr [rcx + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v15726;

    // 0x14057e78f: mov qword ptr [rcx + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15734;

    // 0x14057e80c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t723;
    *(uint8_t*)0x7fff001fefb6 = t724;
    *(uint8_t*)0x7fff001fefb5 = t725;
    *(uint8_t*)0x7fff001fefb4 = t726;
    *(uint8_t*)0x7fff001fefb3 = t727;
    *(uint8_t*)0x7fff001fefb2 = t728;
    *(uint8_t*)0x7fff001fefb1 = t729;
    *(uint64_t*)0x7fff001fefb0 = v15908;

    // 0x14057e8cb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t730;
    *(uint8_t*)0x7fff001fefde = t731;
    *(uint8_t*)0x7fff001fefdd = t732;
    *(uint8_t*)0x7fff001fefdc = t733;
    *(uint8_t*)0x7fff001fefdb = t734;
    *(uint8_t*)0x7fff001fefda = t735;
    *(uint8_t*)0x7fff001fefd9 = t736;
    *(uint64_t*)0x7fff001fefd8 = v16073;

    // 0x140469206: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x14046920b;

    // 0x140469213: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x140469217;

    // 0xa5eeb1d428b6fda7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t737;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t737;

    // 0xa5eeb1d428b6fda9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t738;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t738;

    // 0xa5eeb1d428b6fdab: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t739;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t739;

    // 0xa5eeb1d428b6fdad: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t740;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t740;

    // 0xa5eeb1d428b6fdaf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t741;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t741;

    // 0xa5eeb1d428b6fdb1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t742;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t742;

    // 0xa5eeb1d428b6fdb3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t743;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t743;

    // 0xa5eeb1d428b6fdb5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t744;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t744;

    // 0xa5eeb1d428b6fdb7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t745;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t745;

    // 0xa5eeb1d428b6fdb9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t746;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t746;

    // 0xa5eeb1d428b6fdbb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t747;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t747;

    // 0xa5eeb1d428b6fdbd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t748;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t748;

    // 0xa5eeb1d428b6fdbf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t749;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t749;

    // 0xa5eeb1d428b6fdc1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t750;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t750;

    // 0xa5eeb1d428b6fdc3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t751;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t751;

    // 0xa5eeb1d428b6fdc5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t752;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t752;

    // 0xa5eeb1d428b6fdc7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t753;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t753;

    // 0xa5eeb1d428b6fdc9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t754;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t754;

    // 0xa5eeb1d428b6fdcb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t755;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t755;

    // 0xa5eeb1d428b6fdcd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t756;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t756;

    // 0xa5eeb1d428b6fdcf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t757;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t757;

    // 0xa5eeb1d428b6fdd1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t758;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t758;

    // 0xa5eeb1d428b6fdd3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t759;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t759;

    // 0xa5eeb1d428b6fdd5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t760;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t760;

    // 0xa5eeb1d428b6fdd7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t761;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t761;

    // 0xa5eeb1d428b6fdd9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t762;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t762;

    // 0xa5eeb1d428b6fddb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t763;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t763;

    // 0xa5eeb1d428b6fddd: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t764;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t764;

    // 0xa5eeb1d428b6fddf: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t765;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t765;

    // 0xa5eeb1d428b6fde1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t766;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t766;

    // 0xa5eeb1d428b6fde3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t767;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t767;

    // 0xa5eeb1d428b6fde5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t768;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t768;

    // 0xa5eeb1d428b6fde7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t769;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t769;

    // 0xa5eeb1d428b6fde9: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t770;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t770;

    // 0xa5eeb1d428b6fdeb: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t771;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t771;

    // 0xa5eeb1d428b6fded: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t772;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t772;

    // 0xa5eeb1d428b6fdef: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t773;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t773;

    // 0xa5eeb1d428b6fdf1: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t774;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t774;

    // 0xa5eeb1d428b6fdf3: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t775;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t775;

    // 0xa5eeb1d428b6fdf5: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t776;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t776;

    // 0xa5eeb1d428b6fdf7: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = t777;
    *(uint8_t*)0xa5eeb1d428b6fda7 = t777;
```
