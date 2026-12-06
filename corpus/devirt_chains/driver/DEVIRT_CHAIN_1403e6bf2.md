# Devirtualized pseudocode — chain driver_1403e6bf2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6bf2` |
| seed | `0x6074b82426032e76` |
| insns_emulated | `4000` |
| expected_insns | `2581` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a254f3c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2392 |
| raw mem_writes | 4617 |
| stmts after lifting | 4375 |
| constant-only writes before fold | 2940 |
| constant-only writes after fold  | 2940 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1929 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.89 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a254f3c2
```

## CSE common sub-expressions

```
    t1 = (v3316 ^ v3314)
    t2 = (v3318 * v3314)
    t3 = (v3329 >> 0x3c)
    t4 = (v3338 >> 0x20)
    t5 = (v3340 >> (zext<64>(extract<7:0>(v3331)) & 0x3f))
    t6 = (v3347 ^ v3325)
    t7 = (v3374 * v3314)
    t8 = (v3387 ^ v3385)
    t9 = (v3389 * v3385)
   t10 = (v3400 >> 0x3c)
   t11 = (v3409 >> 0x20)
   t12 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t13 = (v3418 ^ v3396)
   t14 = (v3425 * v3385)
   t15 = (v3432 ^ v3381)
   t16 = (v3443 ^ v3436)
   t17 = (v3454 ^ v3452)
   t18 = (v3467 * v3452)
   t19 = (v3478 >> 0x3c)
   t20 = (v3487 >> 0x20)
   t21 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t22 = (v3496 ^ v3474)
   t23 = (v3503 * v3452)
   t24 = (v3510 ^ v3381)
   t25 = (v3532 ^ v3525)
   t26 = (v3534 | v3445)
   t27 = concat(0x0, ((v3553 == 1) ? 0x1 : 0x0))
   t28 = (v3559 ^ v3557)
   t29 = (v3561 * v3557)
   t30 = (v3572 >> 0x3c)
   t31 = (v3581 >> 0x20)
   t32 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
   t33 = (v3590 ^ v3568)
   t34 = (v3597 * v3557)
   t35 = (v3604 ^ v3381)
   t36 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3629)
   t38 = (v3648 * v3630)
   t39 = (v3650 + v2390)
   t40 = zext<?>(v3963)
   t41 = (v3927 * v3964)
   t42 = (v3955 + v3971)
   t43 = (v4016 * v3964)
   t44 = (v4024 + v4004)
   t45 = concat(extract<63:8>(v3381), 0x1)
   t46 = (v4178 * v4028)
   t47 = (v4196 + v4188)
   t48 = concat(0x0, (0x1 | extract<7:0>(v3963)))
   t49 = zext<?>(v4859)
   t50 = (v4862 * v4248)
   t51 = (v4877 + v4798)
   t52 = (v4903 * v4864)
   t53 = (v4919 + v4911)
   t54 = concat(0x0, (0x1 | v4858))
   t55 = zext<?>(v6816)
   t56 = (v6817 | v6075)
   t57 = (v6841 * v5242)
   t58 = (v6861 + v5250)
   t59 = concat(0x497e0b195e76a5, (0x1 | v4858))
   t60 = concat(0x5fa85fa7e8076a, (0x1 | (0x1 | v4858)))
   t61 = zext<?>(v7315)
   t62 = zext<?>(v7318)
   t63 = (v7319 | v7326)
   t64 = (v7344 * v7120)
   t65 = (v7351 + v7128)
   t66 = concat(0xdb9c1de0acc4ab, (0x1 | v4874))
   t67 = concat(0x5150a4ba61243d, (0x1 | (0x1 | v4874)))
   t68 = zext<?>(v7854)
   t69 = zext<?>(v7857)
   t70 = (v7858 | v7326)
   t71 = (v7646 * v7865)
   t72 = (v7872 + v7654)
   t73 = (v7865 | v9062)
   t74 = (v7991 * v9076)
   t75 = (v9096 + v7999)
   t76 = (v9229 * v9076)
   t77 = (v9237 + v9243)
   t78 = concat(0x0, (0x1 | v4874))
   t79 = concat(0xa6877b32746516, (0x1 | (0x1 | v4874)))
   t80 = zext<?>(v9725)
   t81 = zext<?>(v9728)
   t82 = (v9703 | v9729)
   t83 = (v9736 * v4248)
   t84 = (v9743 + v4798)
   t85 = (v9759 ^ v9757)
   t86 = (v9761 * v9757)
   t87 = (v9772 >> 0x3c)
   t88 = (v9781 >> 0x20)
   t89 = (v9783 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
   t90 = (v9790 ^ v9768)
   t91 = (v9797 * v9757)
   t92 = (v9804 ^ v3381)
   t93 = (v9815 + v9808)
   t94 = (v9817 * v3630)
   t95 = (v9887 - v9883)
   t96 = (v9908 + v9900)
   t97 = (v10662 - v10561)
   t98 = (v10672 + v10664)
   t99 = (v10674 + v10541)
  t100 = (v10664 + v10994)
  t101 = (v11249 + v11241)
  t102 = (v11440 - v11462)
  t103 = (v11489 + v11481)
  t104 = (v11530 + v11522)
  t105 = (v12583 - v12575)
  t106 = (v12593 + v3673)
  t107 = (v12637 + v12635)
  t108 = (v12771 * v12777)
  t109 = (v12783 * v12777)
  t110 = (v12777 - v12789)
  t111 = (v12799 * v12791)
  t112 = (v12789 + v12801)
  t113 = -(v12825)
  t114 = (v12849 - v12825)
  t115 = (v12872 + v12864)
  t116 = (v12791 - v12882)
  t117 = (v12779 - v12825)
  t118 = (v12785 - v12825)
  t119 = -(v13628)
  t120 = (v13612 - v13628)
  t121 = (v14063 * v14065)
  t122 = -(v14075)
  t123 = (v14071 - v14101)
  t124 = (v14067 - v14101)
  t125 = (v14199 * v3630)
  t126 = (v14207 + v14197)
  t127 = -(v14211)
  t128 = -(v14256)
  t129 = (v14734 + v14468)
  t130 = (v14930 - v14937)
  t131 = (v14947 + v14939)
  t132 = (v15062 - v15055)
  t133 = (v15072 + v15064)
  t134 = (v15088 + v15082)
  t135 = -(v15502)
  t136 = (v15498 - v15528)
  t137 = (v15496 & 0xffffffffffffff00)
  t138 = (v15574 | v15567)
  t139 = (v15583 * v15576)
  t140 = (v15585 - v15544)
  t141 = (v15907 * v3630)
  t142 = (v15909 + v15913)
  t143 = (v15929 + v15921)
  t144 = (v15951 + v15943)
  t145 = (v15973 + v15965)
  t146 = (v15987 + v15913)
  t147 = (v16047 + v16039)
  t148 = (v16049 + v12697)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v3276)
  t234 = extract<55:48>(v3276)
  t235 = extract<47:40>(v3276)
  t236 = extract<39:32>(v3276)
  t237 = extract<31:24>(v3276)
  t238 = extract<23:16>(v3276)
  t239 = extract<15:8>(v3276)
  t240 = extract<63:56>(v3381)
  t241 = extract<55:48>(v3381)
  t242 = extract<47:40>(v3381)
  t243 = extract<39:32>(v3381)
  t244 = extract<31:24>(v3381)
  t245 = extract<23:16>(v3381)
  t246 = extract<15:8>(v3381)
  t247 = (v3608 - v3615)
  t248 = (extract<31:0>(v3627) & extract<31:0>(v3555))
  t249 = extract<63:56>(v3630)
  t250 = extract<55:48>(v3630)
  t251 = extract<47:40>(v3630)
  t252 = extract<39:32>(v3630)
  t253 = extract<31:24>(v3629)
  t254 = extract<23:16>(v3629)
  t255 = extract<15:8>(v3629)
  t256 = extract<63:56>(v3654)
  t257 = extract<55:48>(v3654)
  t258 = extract<47:40>(v3654)
  t259 = extract<39:32>(v3654)
  t260 = extract<31:24>(v3654)
  t261 = extract<23:16>(v3654)
  t262 = extract<15:8>(v3654)
  t263 = extract<63:56>(v3686)
  t264 = extract<55:48>(v3686)
  t265 = extract<47:40>(v3686)
  t266 = extract<39:32>(v3686)
  t267 = extract<31:24>(v3686)
  t268 = extract<23:16>(v3686)
  t269 = extract<15:8>(v3686)
  t270 = extract<63:56>(v3725)
  t271 = extract<55:48>(v3725)
  t272 = extract<47:40>(v3725)
  t273 = extract<39:32>(v3725)
  t274 = extract<31:24>(v3725)
  t275 = extract<23:16>(v3725)
  t276 = extract<15:8>(v3725)
  t277 = extract<63:56>(v3751)
  t278 = extract<55:48>(v3751)
  t279 = extract<47:40>(v3751)
  t280 = extract<39:32>(v3751)
  t281 = extract<31:24>(v3751)
  t282 = extract<23:16>(v3751)
  t283 = extract<15:8>(v3751)
  t284 = extract<63:56>(v3764)
  t285 = extract<55:48>(v3764)
  t286 = extract<47:40>(v3764)
  t287 = extract<39:32>(v3764)
  t288 = extract<31:24>(v3764)
  t289 = extract<23:16>(v3764)
  t290 = extract<15:8>(v3764)
  t291 = extract<63:56>(v3777)
  t292 = extract<55:48>(v3777)
  t293 = extract<47:40>(v3777)
  t294 = extract<39:32>(v3777)
  t295 = extract<31:24>(v3777)
  t296 = extract<23:16>(v3777)
  t297 = extract<15:8>(v3777)
  t298 = extract<63:56>(v3790)
  t299 = extract<55:48>(v3790)
  t300 = extract<47:40>(v3790)
  t301 = extract<39:32>(v3790)
  t302 = extract<31:24>(v3790)
  t303 = extract<23:16>(v3790)
  t304 = extract<15:8>(v3790)
  t305 = extract<63:56>(v3803)
  t306 = extract<55:48>(v3803)
  t307 = extract<47:40>(v3803)
  t308 = extract<39:32>(v3803)
  t309 = extract<31:24>(v3803)
  t310 = extract<23:16>(v3803)
  t311 = extract<15:8>(v3803)
  t312 = extract<63:56>(v3855)
  t313 = extract<55:48>(v3855)
  t314 = extract<47:40>(v3855)
  t315 = extract<39:32>(v3855)
  t316 = extract<31:24>(v3855)
  t317 = extract<23:16>(v3855)
  t318 = extract<15:8>(v3855)
  t319 = (extract<31:0>(v3803) >> 0x1f)
  t320 = extract<63:56>(v4028)
  t321 = extract<55:48>(v4028)
  t322 = extract<47:40>(v4028)
  t323 = extract<39:32>(v4028)
  t324 = extract<31:24>(v3963)
  t325 = extract<23:16>(v3963)
  t326 = extract<15:8>(v3963)
  t327 = (0x1 | extract<7:0>(v3963))
  t328 = zext<?>(v4858)
  t329 = extract<63:56>(v4860)
  t330 = extract<55:48>(v4860)
  t331 = extract<47:40>(v4860)
  t332 = extract<39:32>(v4860)
  t333 = extract<31:24>(v4859)
  t334 = extract<23:16>(v4859)
  t335 = extract<15:8>(v4859)
  t336 = (0x1 | v4858)
  t337 = zext<?>(v6815)
  t338 = (0x1 | (0x1 | v4858))
  t339 = zext<?>(v7314)
  t340 = (v7315 & 0x1)
  t341 = (0x1 | (0x1 | v4874))
  t342 = zext<?>(v7853)
  t343 = (v7854 & 0x1)
  t344 = zext<?>(v9724)
  t345 = (v9725 & 0x1)
  t346 = extract<63:56>(v10561)
  t347 = extract<55:48>(v10561)
  t348 = extract<47:40>(v10561)
  t349 = extract<39:32>(v10561)
  t350 = extract<31:24>(v10561)
  t351 = extract<23:16>(v10561)
  t352 = extract<15:8>(v10561)
  t353 = extract<63:56>(v11462)
  t354 = extract<55:48>(v11462)
  t355 = extract<47:40>(v11462)
  t356 = extract<39:32>(v11462)
  t357 = extract<31:24>(v11462)
  t358 = extract<23:16>(v11462)
  t359 = extract<15:8>(v11462)
  t360 = extract<63:56>(v12697)
  t361 = extract<55:48>(v12697)
  t362 = extract<47:40>(v12697)
  t363 = extract<39:32>(v12697)
  t364 = extract<31:24>(v12697)
  t365 = extract<23:16>(v12697)
  t366 = extract<15:8>(v12697)
  t367 = extract<63:56>(v13112)
  t368 = extract<55:48>(v13112)
  t369 = extract<47:40>(v13112)
  t370 = extract<39:32>(v13112)
  t371 = extract<31:24>(v13112)
  t372 = extract<23:16>(v13112)
  t373 = extract<15:8>(v13112)
  t374 = extract<63:56>(v14026)
  t375 = extract<55:48>(v14026)
  t376 = extract<47:40>(v14026)
  t377 = extract<39:32>(v14026)
  t378 = extract<31:24>(v14026)
  t379 = extract<23:16>(v14026)
  t380 = extract<15:8>(v14026)
  t381 = extract<63:56>(v14227)
  t382 = extract<55:48>(v14227)
  t383 = extract<47:40>(v14227)
  t384 = extract<39:32>(v14227)
  t385 = extract<31:24>(v14227)
  t386 = extract<23:16>(v14227)
  t387 = extract<15:8>(v14227)
  t388 = extract<63:56>(v14608)
  t389 = extract<55:48>(v14608)
  t390 = extract<47:40>(v14608)
  t391 = extract<39:32>(v14608)
  t392 = extract<31:24>(v14608)
  t393 = extract<23:16>(v14608)
  t394 = extract<15:8>(v14608)
  t395 = extract<63:56>(v14621)
  t396 = extract<55:48>(v14621)
  t397 = extract<47:40>(v14621)
  t398 = extract<39:32>(v14621)
  t399 = extract<31:24>(v14621)
  t400 = extract<23:16>(v14621)
  t401 = extract<15:8>(v14621)
  t402 = extract<63:56>(v13713)
  t403 = extract<55:48>(v13713)
  t404 = extract<47:40>(v13713)
  t405 = extract<39:32>(v13713)
  t406 = extract<31:24>(v13713)
  t407 = extract<23:16>(v13713)
  t408 = extract<15:8>(v13713)
  t409 = extract<63:56>(v14671)
  t410 = extract<55:48>(v14671)
  t411 = extract<47:40>(v14671)
  t412 = extract<39:32>(v14671)
  t413 = extract<31:24>(v14671)
  t414 = extract<23:16>(v14671)
  t415 = extract<15:8>(v14671)
  t416 = extract<63:56>(v14185)
  t417 = extract<55:48>(v14185)
  t418 = extract<47:40>(v14185)
  t419 = extract<39:32>(v14185)
  t420 = extract<31:24>(v14185)
  t421 = extract<23:16>(v14185)
  t422 = extract<15:8>(v14185)
  t423 = extract<63:56>(v14907)
  t424 = extract<55:48>(v14907)
  t425 = extract<47:40>(v14907)
  t426 = extract<39:32>(v14907)
  t427 = extract<31:24>(v14907)
  t428 = extract<23:16>(v14907)
  t429 = extract<15:8>(v14907)
  t430 = extract<63:56>(v14997)
  t431 = extract<55:48>(v14997)
  t432 = extract<47:40>(v14997)
  t433 = extract<39:32>(v14997)
  t434 = extract<31:24>(v14997)
  t435 = extract<23:16>(v14997)
  t436 = extract<15:8>(v14997)
  t437 = extract<63:56>(v15034)
  t438 = extract<55:48>(v15034)
  t439 = extract<47:40>(v15034)
  t440 = extract<39:32>(v15034)
  t441 = extract<31:24>(v15034)
  t442 = extract<23:16>(v15034)
  t443 = extract<15:8>(v15034)
  t444 = extract<63:56>(v15096)
  t445 = extract<55:48>(v15096)
  t446 = extract<47:40>(v15096)
  t447 = extract<39:32>(v15096)
  t448 = extract<31:24>(v15096)
  t449 = extract<23:16>(v15096)
  t450 = extract<15:8>(v15096)
  t451 = extract<63:56>(v15633)
  t452 = extract<55:48>(v15633)
  t453 = extract<47:40>(v15633)
  t454 = extract<39:32>(v15633)
  t455 = extract<31:24>(v15633)
  t456 = extract<23:16>(v15633)
  t457 = extract<15:8>(v15633)
  t458 = extract<7:0>(v16123)
  t459 = (0x2 * extract<7:0>(v16123))
  t460 = (0x3 * extract<7:0>(v16123))
  t461 = (0x4 * extract<7:0>(v16123))
  t462 = (0x5 * extract<7:0>(v16123))
  t463 = (0x6 * extract<7:0>(v16123))
  t464 = (0x7 * extract<7:0>(v16123))
  t465 = (0x8 * extract<7:0>(v16123))
  t466 = (0x9 * extract<7:0>(v16123))
  t467 = (0xa * extract<7:0>(v16123))
  t468 = (0xb * extract<7:0>(v16123))
  t469 = (0xc * extract<7:0>(v16123))
  t470 = (0xd * extract<7:0>(v16123))
  t471 = (0xe * extract<7:0>(v16123))
  t472 = (0xf * extract<7:0>(v16123))
  t473 = (0x10 * extract<7:0>(v16123))
  t474 = (0x11 * extract<7:0>(v16123))
  t475 = (0x12 * extract<7:0>(v16123))
  t476 = (0x13 * extract<7:0>(v16123))
  t477 = (0x14 * extract<7:0>(v16123))
  t478 = (0x15 * extract<7:0>(v16123))
  t479 = (0x16 * extract<7:0>(v16123))
  t480 = (0x17 * extract<7:0>(v16123))
  t481 = (0x18 * extract<7:0>(v16123))
  t482 = (0x19 * extract<7:0>(v16123))
  t483 = (0x1a * extract<7:0>(v16123))
  t484 = (0x1b * extract<7:0>(v16123))
  t485 = (0x1c * extract<7:0>(v16123))
  t486 = (0x1d * extract<7:0>(v16123))
  t487 = (0x1e * extract<7:0>(v16123))
  t488 = (0x1f * extract<7:0>(v16123))
  t489 = (0x20 * extract<7:0>(v16123))
  t490 = (0x21 * extract<7:0>(v16123))
  t491 = (0x22 * extract<7:0>(v16123))
  t492 = (0x23 * extract<7:0>(v16123))
  t493 = (0x24 * extract<7:0>(v16123))
  t494 = (0x25 * extract<7:0>(v16123))
  t495 = (0x26 * extract<7:0>(v16123))
  t496 = (0x27 * extract<7:0>(v16123))
  t497 = (0x28 * extract<7:0>(v16123))
  t498 = (0x29 * extract<7:0>(v16123))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f9ac2c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140add7b9: mov rbp, rsp
    rbp = v2770;

    // 0x140add7c3: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140add7cb: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140add7da: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140add840: add rax, rsi
    rax = v2910;

    // 0x140add850: mov rcx, rdi
    rcx = v2794;

    // 0x140add873: add rcx, rdi
    rcx = v2946;

    // 0x140add8a2: mov rdi, rcx
    rdi = v2956;

    // 0x140add8ae: mov r9, rcx
    r9 = v2956;

    // 0x140add8e8: mov r8, rcx
    r8 = v2956;

    // 0x140add937: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140add95f: mov r9, rcx
    r9 = v3305;

    // 0x140add96c: mov r8, r11
    r8 = v3276;

    // 0x140add96f: xor r8, rsi
    r8 = t1;

    // 0x140add972: imul r8, rsi
    r8 = t2;

    // 0x140add976: mov rcx, r8
    rcx = v3325;

    // 0x140add979: shr rcx, 0x3c
    rcx = t3;

    // 0x140add97d: mov rbx, r8
    rbx = v3325;

    // 0x140add980: shr rbx, 0x20
    rbx = t4;

    // 0x140add984: shr rbx, cl
    rbx = t5;

    // 0x140add98a: mov r10, r9
    r10 = v3354;

    // 0x140add994: xor rbx, r8
    rbx = t6;

    // 0x140add997: imul rbx, rsi
    rbx = t7;

    // 0x140add9a5: mov rdi, r11
    rdi = v3276;

    // 0x140add9a8: xor rdi, rsi
    rdi = t8;

    // 0x140add9ab: imul rdi, rsi
    rdi = t9;

    // 0x140add9af: mov rcx, rdi
    rcx = v3396;

    // 0x140add9b2: shr rcx, 0x3c
    rcx = t10;

    // 0x140add9b6: mov r8, rdi
    r8 = v3396;

    // 0x140add9b9: shr r8, 0x20
    r8 = t11;

    // 0x140add9bd: shr r8, cl
    r8 = t12;

    // 0x140add9c0: xor r8, rdi
    r8 = t13;

    // 0x140add9c3: imul r8, rsi
    r8 = t14;

    // 0x140add9c7: xor r8, rbx
    r8 = t15;

    // 0x140add9d4: xor rdi, r8
    rdi = t16;

    // 0x140add9e1: mov r8, r11
    r8 = v3276;

    // 0x140add9e8: xor r8, rsi
    r8 = t17;

    // 0x140add9eb: imul r8, rsi
    r8 = t18;

    // 0x140add9ef: mov rcx, r8
    rcx = v3474;

    // 0x140add9f2: shr rcx, 0x3c
    rcx = t19;

    // 0x140add9f6: mov r9, r8
    r9 = v3474;

    // 0x140add9f9: shr r9, 0x20
    r9 = t20;

    // 0x140add9fd: shr r9, cl
    r9 = t21;

    // 0x140adda00: xor r9, r8
    r9 = t22;

    // 0x140adda03: imul r9, rsi
    r9 = t23;

    // 0x140adda0e: xor r9, rbx
    r9 = t24;

    // 0x140adda1b: xor rcx, r9
    rcx = t25;

    // 0x140adda20: or rcx, rdi
    rcx = t26;

    // 0x140adda23: sete sil
    rsi = t27;

    // 0x140adda31: mov r8, r11
    r8 = v3276;

    // 0x140adda34: xor r8, rdi
    r8 = t28;

    // 0x140adda37: imul r8, rdi
    r8 = t29;

    // 0x140adda3b: mov rcx, r8
    rcx = v3568;

    // 0x140adda3e: shr rcx, 0x3c
    rcx = t30;

    // 0x140adda42: mov r9, r8
    r9 = v3568;

    // 0x140adda45: shr r9, 0x20
    r9 = t31;

    // 0x140adda49: shr r9, cl
    r9 = t32;

    // 0x140adda4c: xor r9, r8
    r9 = t33;

    // 0x140adda4f: imul r9, rdi
    r9 = t34;

    // 0x140adda53: xor r9, rbx
    r9 = t35;

    // 0x140adda68: sete dil
    rdi = t36;

    // 0x140adda6c: and edi, esi
    rdi = t37;

    // 0x140adda7f: imul rcx, rdi
    rcx = t38;

    // 0x140adda83: add rcx, qword ptr [r12 + 0xc0]
    rcx = t39;

    // 0x140adda92: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140adda9d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140addac1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140addad6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140addae5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140addaf4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140addb03: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140addb12: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140addb4e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140addb86: mov rax, rsi
    rax = v3901;

    // 0x140addb89: mov r10, rsi
    r10 = v3901;

    // 0x140addb8f: mov rsi, rax
    rsi = v3907;

    // 0x140addbb9: shr r8d, 0x1f
    r8 = t40;

    // 0x140addbbd: imul rdi, r8
    rdi = t41;

    // 0x140addbc1: add rsi, rdi
    rsi = t42;

    // 0x140addbc4: mov r15, qword ptr [rbp - 0x20]
    r15 = v2865;

    // 0x140addbd7: mov rcx, rdi
    rcx = v3989;

    // 0x140addbdd: mov rsi, r10
    rsi = v3905;

    // 0x140addbe0: mov r11, r10
    r11 = v3905;

    // 0x140addbe3: sub rsi, rdi
    rsi = v4012;

    // 0x140addbe6: imul rsi, r8
    rsi = t43;

    // 0x140addbea: mov r10, r8
    r10 = v3964;

    // 0x140addbed: add rsi, rcx
    rsi = t44;

    // 0x140addc02: mov rsi, rdi
    rsi = v4042;

    // 0x140addc05: mov r9, rdi
    r9 = v4042;

    // 0x140addc1e: mov r8, rsi
    r8 = v4094;

    // 0x140addc25: or rcx, r8
    rcx = v4048;

    // 0x140addc28: mov r8, r9
    r8 = v4057;

    // 0x140addc35: sete bl
    rbx = t45;

    // 0x140addc53: or rcx, rsi
    rcx = v4162;

    // 0x140addc56: mov rsi, r11
    rsi = v4014;

    // 0x140addc5c: mov rdi, r14
    rdi = v3935;

    // 0x140addc62: imul rsi, r10
    rsi = t46;

    // 0x140addc66: mov r14, r10
    r14 = v4028;

    // 0x140addc70: add rsi, rcx
    rsi = t47;

    // 0x140addcac: mov rdi, rbx
    rdi = v4271;

    // 0x140addcaf: xor rdi, rsi
    rdi = v4273;

    // 0x140addcb6: mov rcx, rdi
    rcx = v4284;

    // 0x140addcbd: mov r8, rdi
    r8 = v4284;

    // 0x140addcd1: mov r10, rbx
    r10 = v4271;

    // 0x140addcd4: xor r10, r9
    r10 = v4313;

    // 0x140addcdb: mov rcx, r10
    rcx = v4324;

    // 0x140addce2: mov rax, r10
    rax = v4324;

    // 0x140addd14: mov r8, rbx
    r8 = v4271;

    // 0x140addd17: xor r8, rdi
    r8 = v4391;

    // 0x140addd1e: mov rcx, r8
    rcx = v4402;

    // 0x140addd25: mov r9, r8
    r9 = v4402;

    // 0x140addd50: mov r9, rbx
    r9 = v4271;

    // 0x140addd53: xor r9, r8
    r9 = v4458;

    // 0x140addd5a: mov rcx, r9
    rcx = v4469;

    // 0x140addd61: mov r10, r9
    r10 = v4469;

    // 0x140addd8b: mov rsi, rbx
    rsi = v4271;

    // 0x140addd8e: mov rcx, rbx
    rcx = v4271;

    // 0x140addd95: mov rdi, rbx
    rdi = v4271;

    // 0x140addd9f: mov r8, rbx
    r8 = v4271;

    // 0x140adddb7: mov r9, rdi
    r9 = v4591;

    // 0x140adde4c: or al, r14b
    rax = t48;

    // 0x140adde4f: movzx ecx, al
    rcx = t49;

    // 0x140adde52: mov rax, rcx
    rax = v4860;

    // 0x140adde55: mov rdi, rcx
    rdi = v4860;

    // 0x140adde5c: imul rax, r11
    rax = t50;

    // 0x140adde60: add rax, rsi
    rax = t51;

    // 0x140adde63: mov rdx, r15
    rdx = v3983;

    // 0x140adde79: mov rax, r15
    rax = v4899;

    // 0x140adde7c: sub rax, rcx
    rax = v4901;

    // 0x140adde82: imul rax, rdi
    rax = t52;

    // 0x140adde86: add rax, rcx
    rax = t53;

    // 0x140adde8d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3738;

    // 0x140addead: mov rsi, rdx
    rsi = v4935;

    // 0x140addeb0: mov rdi, rdx
    rdi = v4935;

    // 0x140addede: mov rcx, rdi
    rcx = v4968;

    // 0x140addf02: or r11, rcx
    r11 = v5096;

    // 0x140addf0a: mov r9, r10
    r9 = v4895;

    // 0x140addf1f: mov rdx, rcx
    rdx = v5123;

    // 0x140addf22: mov r14, rcx
    r14 = v5123;

    // 0x140addf25: xor rdx, rax
    rdx = v5125;

    // 0x140addf2c: mov rcx, rdx
    rcx = v5138;

    // 0x140addf33: mov r10, rdx
    r10 = v5138;

    // 0x140addf47: mov rdi, r14
    rdi = v5129;

    // 0x140addf4a: xor rdi, rsi
    rdi = v5167;

    // 0x140addf51: mov rcx, rdi
    rcx = v5178;

    // 0x140addf58: mov r8, rdi
    r8 = v5178;

    // 0x140addf77: mov r12, r15
    r12 = v4899;

    // 0x140addfad: mov rdx, r14
    rdx = v5129;

    // 0x140addfb0: xor rdx, rax
    rdx = v5301;

    // 0x140addfb7: mov rcx, rdx
    rcx = v5323;

    // 0x140addfbe: mov rsi, rdx
    rsi = v5323;

    // 0x140addfff: mov rdx, r14
    rdx = v5129;

    // 0x140ade002: xor rdx, rax
    rdx = v5417;

    // 0x140ade009: mov rcx, rdx
    rcx = v5428;

    // 0x140ade010: mov rsi, rdx
    rsi = v5428;

    // 0x140ade055: mov rsi, r8
    rsi = v5517;

    // 0x140ade058: xor rsi, r10
    rsi = v5524;

    // 0x140ade05f: mov rcx, rsi
    rcx = v5535;

    // 0x140ade066: mov rax, rsi
    rax = v5535;

    // 0x140ade06d: shr rax, cl
    rax = v5550;

    // 0x140ade07a: mov rdx, r8
    rdx = v5517;

    // 0x140ade07d: xor rdx, r9
    rdx = v5564;

    // 0x140ade084: mov rcx, rdx
    rcx = v5575;

    // 0x140ade08b: mov rdi, rdx
    rdi = v5575;

    // 0x140ade0cf: mov rdx, r8
    rdx = v5517;

    // 0x140ade0d2: xor rdx, rax
    rdx = v5659;

    // 0x140ade0d9: mov rcx, rdx
    rcx = v5670;

    // 0x140ade0e0: mov rsi, rdx
    rsi = v5670;

    // 0x140ade121: xor r8, rax
    r8 = v5749;

    // 0x140ade128: mov rcx, r8
    rcx = v5758;

    // 0x140ade12f: mov rdx, r8
    rdx = v5758;

    // 0x140ade173: mov r9, rsi
    r9 = v5847;

    // 0x140ade180: mov r14, rbx
    r14 = v5110;

    // 0x140ade1e9: mov r10, rax
    r10 = v6068;

    // 0x140ade227: mov rsi, rcx
    rsi = v6139;

    // 0x140ade29d: mov r14, rdx
    r14 = v6287;

    // 0x140ade2e8: or rax, rdx
    rax = v6424;

    // 0x140ade300: or rax, rcx
    rax = v6440;

    // 0x140ade30d: mov rdi, rax
    rdi = v6456;

    // 0x140ade310: xor rdi, rdx
    rdi = v6463;

    // 0x140ade317: mov rcx, rdi
    rcx = v6474;

    // 0x140ade31e: mov r14, rdi
    r14 = v6474;

    // 0x140ade335: mov r9, rax
    r9 = v6456;

    // 0x140ade338: xor r9, r8
    r9 = v6510;

    // 0x140ade33f: mov rcx, r9
    rcx = v6521;

    // 0x140ade346: mov rdi, r9
    rdi = v6521;

    // 0x140ade368: mov r8, rax
    r8 = v6456;

    // 0x140ade36b: xor r8, rdx
    r8 = v6572;

    // 0x140ade372: mov rcx, r8
    rcx = v6583;

    // 0x140ade379: mov r9, r8
    r9 = v6583;

    // 0x140ade3a7: or rdx, rcx
    rdx = v6614;

    // 0x140ade3b4: xor rax, rdi
    rax = v6655;

    // 0x140ade3bb: mov rcx, rax
    rcx = v6664;

    // 0x140ade3c2: mov r8, rax
    r8 = v6664;

    // 0x140ade3ea: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4762;

    // 0x140ade3f6: or rax, rdx
    rax = v6648;

    // 0x140ade415: mov r13, qword ptr [rbp - 0x40]
    r13 = v4860;

    // 0x140ade419: or al, r13b
    rax = t54;

    // 0x140ade41c: movzx ecx, al
    rcx = t55;

    // 0x140ade41f: mov r14, r10
    r14 = v6075;

    // 0x140ade429: or rcx, r10
    rcx = t56;

    // 0x140ade42f: or rcx, rax
    rcx = v6832;

    // 0x140ade432: mov r15, rax
    r15 = v6839;

    // 0x140ade43c: imul rcx, r12
    rcx = t57;

    // 0x140ade440: add rcx, r11
    rcx = t58;

    // 0x140ade448: mov rax, qword ptr [rbp - 0x30]
    rax = v3738;

    // 0x140ade45e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4970;

    // 0x140ade473: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5051;

    // 0x140ade484: or rax, rdx
    rax = v6964;

    // 0x140ade492: mov r12, qword ptr [rbp - 0x70]
    r12 = v5129;

    // 0x140ade4af: mov rdi, rsi
    rdi = v7009;

    // 0x140ade4b2: xor rdi, rdx
    rdi = v7016;

    // 0x140ade4b9: mov rcx, rdi
    rcx = v7027;

    // 0x140ade4c0: mov r9, rdi
    r9 = v7027;

    // 0x140ade4d4: mov r11, rsi
    r11 = v7009;

    // 0x140ade4d7: xor r11, r10
    r11 = v7056;

    // 0x140ade4de: mov rcx, r11
    rcx = v7067;

    // 0x140ade4e5: mov r8, r11
    r8 = v7067;

    // 0x140ade528: mov r10, rsi
    r10 = v7009;

    // 0x140ade52b: xor r10, rdi
    r10 = v7155;

    // 0x140ade532: mov rcx, r10
    rcx = v7166;

    // 0x140ade539: mov r11, r10
    r11 = v7166;

    // 0x140ade567: xor rsi, rdi
    rsi = v7225;

    // 0x140ade56e: mov rcx, rsi
    rcx = v7234;

    // 0x140ade575: mov r10, rsi
    r10 = v7234;

    // 0x140ade57c: shr r10, cl
    r10 = v7249;

    // 0x140ade59b: or r9b, r13b
    r9 = t59;

    // 0x140ade59e: or cl, r9b
    rcx = t60;

    // 0x140ade5a1: movzx ecx, cl
    rcx = t61;

    // 0x140ade5a4: and ecx, 1
    rcx = t62;

    // 0x140ade5a7: or r14, r15
    r14 = v6819;

    // 0x140ade5ae: or rcx, r14
    rcx = t63;

    // 0x140ade5b1: imul rcx, rdx
    rcx = t64;

    // 0x140ade5b5: add rcx, rax
    rcx = t65;

    // 0x140ade5b8: mov r8, qword ptr [rbp - 0x20]
    r8 = v2865;

    // 0x140ade5c0: mov r13, qword ptr [rbp - 0x30]
    r13 = v3738;

    // 0x140ade5da: mov r15, qword ptr [rbp - 0x38]
    r15 = v4970;

    // 0x140ade5f2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5051;

    // 0x140ade64c: mov rdi, r12
    rdi = v7528;

    // 0x140ade64f: xor rdi, rsi
    rdi = v7535;

    // 0x140ade656: mov rcx, rdi
    rcx = v7546;

    // 0x140ade65d: mov r9, rdi
    r9 = v7546;

    // 0x140ade667: or r14, rax
    r14 = v7521;

    // 0x140ade67b: mov rdi, r12
    rdi = v7528;

    // 0x140ade67e: xor rdi, rsi
    rdi = v7593;

    // 0x140ade685: mov rcx, rdi
    rcx = v7604;

    // 0x140ade68c: mov rax, rdi
    rax = v7604;

    // 0x140ade6c8: mov r10, r12
    r10 = v7528;

    // 0x140ade6d2: xor r10, rdi
    r10 = v7681;

    // 0x140ade6d9: mov rcx, r10
    rcx = v7703;

    // 0x140ade6e0: mov r11, r10
    r11 = v7703;

    // 0x140ade6e7: shr r11, cl
    r11 = v7718;

    // 0x140ade70e: mov r10, r12
    r10 = v7528;

    // 0x140ade711: xor r10, rdi
    r10 = v7762;

    // 0x140ade718: mov rcx, r10
    rcx = v7773;

    // 0x140ade71f: mov r11, r10
    r11 = v7773;

    // 0x140ade745: or r9b, byte ptr [rbp - 0x40]
    r9 = t66;

    // 0x140ade749: or al, r9b
    rax = t67;

    // 0x140ade74c: movzx r11d, al
    r11 = t68;

    // 0x140ade750: and r11d, 1
    r11 = t69;

    // 0x140ade754: or r11, qword ptr [rbp - 0x48]
    r11 = t70;

    // 0x140ade758: imul rsi, r11
    rsi = t71;

    // 0x140ade75c: add rsi, r14
    rsi = t72;

    // 0x140ade780: mov rdi, rax
    rdi = v7918;

    // 0x140ade7aa: or r12, rax
    r12 = v7971;

    // 0x140ade803: mov r8, rcx
    r8 = v8086;

    // 0x140ade826: or rsi, rcx
    rsi = v8163;

    // 0x140ade833: or rsi, rcx
    rsi = v8179;

    // 0x140ade844: mov r10, rsi
    r10 = v8193;

    // 0x140ade847: xor r10, rdi
    r10 = v8214;

    // 0x140ade84e: mov rcx, r10
    rcx = v8225;

    // 0x140ade855: mov r13, r10
    r13 = v8225;

    // 0x140ade85f: mov r9, qword ptr [rbp - 0x10]
    r9 = v4762;

    // 0x140ade87b: mov r10, rsi
    r10 = v8193;

    // 0x140ade87e: xor r10, rdi
    r10 = v8283;

    // 0x140ade885: mov rcx, r10
    rcx = v8294;

    // 0x140ade88c: mov rax, r10
    rax = v8294;

    // 0x140ade8aa: mov r15, rsi
    r15 = v8193;

    // 0x140ade8ad: xor r15, r10
    r15 = v8341;

    // 0x140ade8b4: mov rcx, r15
    rcx = v8352;

    // 0x140ade8bb: mov rdi, r15
    rdi = v8352;

    // 0x140ade8e6: xor rsi, r10
    rsi = v8408;

    // 0x140ade8ed: mov rcx, rsi
    rcx = v8417;

    // 0x140ade8f4: mov r15, rsi
    r15 = v8417;

    // 0x140ade90b: or rcx, rdx
    rcx = v8383;

    // 0x140ade925: or rax, rcx
    rax = v8455;

    // 0x140ade92f: mov rcx, r9
    rcx = v8254;

    // 0x140ade94f: mov rax, qword ptr [rbp - 0xa8]
    rax = v6216;

    // 0x140ade979: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6287;

    // 0x140ade9c7: mov rax, r10
    rax = v8731;

    // 0x140ade9d1: mov rcx, rax
    rcx = v8749;

    // 0x140ade9d8: mov rdx, rax
    rdx = v8749;

    // 0x140ade9ec: mov rsi, r10
    rsi = v8731;

    // 0x140ade9f6: mov rcx, rsi
    rcx = v8789;

    // 0x140ade9fd: mov r15, rsi
    r15 = v8789;

    // 0x140adea2f: mov rdi, r10
    rdi = v8731;

    // 0x140adea39: mov rcx, rdi
    rcx = v8867;

    // 0x140adea40: mov r8, rdi
    r8 = v8867;

    // 0x140adea75: mov rcx, r10
    rcx = v8939;

    // 0x140adea7c: mov rdi, r10
    rdi = v8939;

    // 0x140adeacd: or r11, r15
    r11 = t73;

    // 0x140adead0: or r11, rdx
    r11 = v9069;

    // 0x140adead3: mov r13, rdx
    r13 = v9047;

    // 0x140adeadd: imul r14, r11
    r14 = t74;

    // 0x140adeae1: add r14, r12
    r14 = t75;

    // 0x140adeae9: mov rax, qword ptr [rbp - 0x30]
    rax = v3738;

    // 0x140adeaef: mov r12, qword ptr [rbp - 0x20]
    r12 = v2865;

    // 0x140adeb05: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4970;

    // 0x140adeb0b: mov rcx, rsi
    rcx = v9154;

    // 0x140adeb37: or rax, rcx
    rax = v9213;

    // 0x140adeb44: imul rdx, r11
    rdx = t76;

    // 0x140adeb4f: add rdx, rax
    rdx = t77;

    // 0x140adeb61: mov rsi, r12
    rsi = v9120;

    // 0x140adeb6d: mov rcx, r14
    rcx = v9282;

    // 0x140adeb74: add rcx, qword ptr [rbp - 0x110]
    rcx = v7528;

    // 0x140adebae: mov rcx, r8
    rcx = v9386;

    // 0x140adebb5: or rax, rcx
    rax = v9405;

    // 0x140adebcf: mov rdx, rdi
    rdx = v9421;

    // 0x140adebd2: xor rdx, r9
    rdx = v9428;

    // 0x140adebd9: mov rcx, rdx
    rcx = v9439;

    // 0x140adebe0: mov rax, rdx
    rax = v9439;

    // 0x140adebf7: mov r10, rdi
    r10 = v9421;

    // 0x140adebfa: xor r10, rdx
    r10 = v9475;

    // 0x140adec01: mov rcx, r10
    rcx = v9486;

    // 0x140adec08: mov r11, r10
    r11 = v9486;

    // 0x140adec3a: mov r9, rdi
    r9 = v9421;

    // 0x140adec3d: xor r9, rdx
    r9 = v9549;

    // 0x140adec44: mov rcx, r9
    rcx = v9560;

    // 0x140adec4b: mov r10, r9
    r10 = v9560;

    // 0x140adec7a: xor rdi, rdx
    rdi = v9619;

    // 0x140adec81: mov rcx, rdi
    rcx = v9628;

    // 0x140adec88: mov r10, rdi
    r10 = v9628;

    // 0x140adecac: or bl, byte ptr [rbp - 0x40]
    rbx = t78;

    // 0x140adecaf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7326;

    // 0x140adecb3: or rcx, r13
    rcx = v9694;

    // 0x140adecbc: or al, bl
    rax = t79;

    // 0x140adecbe: movzx eax, al
    rax = t80;

    // 0x140adecc1: and eax, 1
    rax = t81;

    // 0x140adecc4: or rcx, rax
    rcx = t82;

    // 0x140adecc7: imul rcx, qword ptr [rbp - 0x128]
    rcx = t83;

    // 0x140adeccf: add rcx, qword ptr [rbp - 0x120]
    rcx = t84;

    // 0x140adecd6: mov r15, rcx
    r15 = v9747;

    // 0x140adece3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3276;

    // 0x140adece7: xor rdi, rax
    rdi = t85;

    // 0x140adecea: imul rdi, rax
    rdi = t86;

    // 0x140adecee: mov rcx, rdi
    rcx = v9768;

    // 0x140adecf1: shr rcx, 0x3c
    rcx = t87;

    // 0x140adecf5: mov rdx, rdi
    rdx = v9768;

    // 0x140adecf8: shr rdx, 0x20
    rdx = t88;

    // 0x140adecfc: shr rdx, cl
    rdx = t89;

    // 0x140adecff: xor rdx, rdi
    rdx = t90;

    // 0x140aded02: imul rdx, rax
    rdx = t91;

    // 0x140aded06: xor rdx, qword ptr [rbp - 0x140]
    rdx = t92;

    // 0x140aded17: add r9, rdx
    r9 = t93;

    // 0x140aded24: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5129;

    // 0x140aded28: xor rdi, rax
    rdi = v9825;

    // 0x140aded2f: mov rcx, rdi
    rcx = v9836;

    // 0x140aded36: mov r13, rdi
    r13 = v9836;

    // 0x140aded4e: imul r9, qword ptr [rbp - 0x108]
    r9 = t94;

    // 0x140aded56: mov rax, r13
    rax = v9876;

    // 0x140aded60: sub rax, r9
    rax = t95;

    // 0x140aded6d: add r12, rax
    r12 = t96;

    // 0x140aded9a: mov rdi, r10
    rdi = v9958;

    // 0x140aded9d: xor rdi, rdx
    rdi = v9965;

    // 0x140adeda4: mov rcx, rdi
    rcx = v9976;

    // 0x140adedab: mov rax, rdi
    rax = v9976;

    // 0x140adedc2: mov r11, r10
    r11 = v9958;

    // 0x140adedc5: xor r11, rdi
    r11 = v10012;

    // 0x140adedcc: mov rcx, r11
    rcx = v10023;

    // 0x140adedd3: mov rbx, r11
    rbx = v10023;

    // 0x140adedf0: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2807;

    // 0x140adee37: mov rdi, r10
    rdi = v9958;

    // 0x140adee3a: xor rdi, rdx
    rdi = v10164;

    // 0x140adee41: mov rcx, rdi
    rcx = v10175;

    // 0x140adee48: mov r11, rdi
    r11 = v10175;

    // 0x140adee82: mov rdi, r10
    rdi = v9958;

    // 0x140adee85: xor rdi, rbx
    rdi = v10258;

    // 0x140adee8c: mov rcx, rdi
    rcx = v10269;

    // 0x140adee93: mov r11, rdi
    r11 = v10269;

    // 0x140adeee0: mov r11, r13
    r11 = v10387;

    // 0x140adeeee: or r14, r10
    r14 = v9958;

    // 0x140adeefb: xor r10, rdx
    r10 = v10418;

    // 0x140adef02: mov rcx, r10
    rcx = v10427;

    // 0x140adef09: mov rdi, r10
    rdi = v10427;

    // 0x140adef1a: mov r10, rdi
    r10 = v10463;

    // 0x140adef2e: or rcx, r8
    rcx = v10478;

    // 0x140adef48: mov rdi, r8
    rdi = v10494;

    // 0x140adef4b: xor rdi, rsi
    rdi = v10501;

    // 0x140adef52: mov rcx, rdi
    rcx = v10512;

    // 0x140adef59: mov rdx, rdi
    rdx = v10512;

    // 0x140adef60: shr rdx, cl
    rdx = v10527;

    // 0x140adef6d: mov r13, qword ptr [rbp - 0x10]
    r13 = v10104;

    // 0x140adef71: add r13, r9
    r13 = v9883;

    // 0x140adef89: mov rdi, r8
    rdi = v10494;

    // 0x140adef8c: xor rdi, rsi
    rdi = v10591;

    // 0x140adef93: mov rcx, rdi
    rcx = v10602;

    // 0x140adef9a: mov rax, rdi
    rax = v10602;

    // 0x140adefb5: mov rsi, r11
    rsi = v10391;

    // 0x140adefb8: sub rsi, r13
    rsi = t97;

    // 0x140adefc5: add r13, rsi
    r13 = t98;

    // 0x140adefc8: add r13, r10
    r13 = t99;

    // 0x140adefcf: mov r12, rcx
    r12 = v10690;

    // 0x140adeff0: mov r9, r8
    r9 = v10494;

    // 0x140adeff3: xor r9, rdx
    r9 = v10716;

    // 0x140adeffa: mov rcx, r9
    rcx = v10727;

    // 0x140adf001: mov r10, r9
    r10 = v10727;

    // 0x140adf03e: mov r9, r8
    r9 = v10494;

    // 0x140adf041: xor r9, rdi
    r9 = v10812;

    // 0x140adf048: mov rcx, r9
    rcx = v10823;

    // 0x140adf04f: mov r10, r9
    r10 = v10823;

    // 0x140adf060: mov r15, qword ptr [rbp - 0x20]
    r15 = v2865;

    // 0x140adf093: xor r8, rdi
    r8 = v10918;

    // 0x140adf09a: mov rcx, r8
    rcx = v10927;

    // 0x140adf0a1: mov r10, r8
    r10 = v10927;

    // 0x140adf0bf: mov r11, r10
    r11 = v10987;

    // 0x140adf0d3: mov rax, qword ptr [rbp - 0x188]
    rax = v5881;

    // 0x140adf0da: mov r9, rax
    r9 = v11009;

    // 0x140adf0dd: xor r9, r8
    r9 = v11007;

    // 0x140adf0e4: mov rcx, r9
    rcx = v11020;

    // 0x140adf0eb: mov rdx, r9
    rdx = v11020;

    // 0x140adf0f5: mov rdi, rax
    rdi = v11009;

    // 0x140adf0f8: mov rbx, rax
    rbx = v11009;

    // 0x140adf105: xor rdi, r10
    rdi = v11053;

    // 0x140adf10c: mov rcx, rdi
    rcx = v11062;

    // 0x140adf113: mov rax, rdi
    rax = v11062;

    // 0x140adf13b: mov r10, rcx
    r10 = v11122;

    // 0x140adf145: mov r9, rbx
    r9 = v11051;

    // 0x140adf148: mov rdx, rbx
    rdx = v11051;

    // 0x140adf155: xor rdx, rdi
    rdx = v11146;

    // 0x140adf15c: mov rcx, rdx
    rcx = v11155;

    // 0x140adf163: mov r8, rdx
    r8 = v11155;

    // 0x140adf18b: add rsi, r11
    rsi = t100;

    // 0x140adf192: sub rsi, r12
    rsi = v11222;

    // 0x140adf19f: add rcx, rsi
    rcx = t101;

    // 0x140adf1a6: mov rbx, rcx
    rbx = v11259;

    // 0x140adf1a9: mov rcx, r10
    rcx = v11129;

    // 0x140adf1b2: mov rdi, r9
    rdi = v11142;

    // 0x140adf1b5: mov r11, r9
    r11 = v11142;

    // 0x140adf1c2: xor rdi, r9
    rdi = v11280;

    // 0x140adf1c9: mov rcx, rdi
    rcx = v11289;

    // 0x140adf1d0: mov r10, rdi
    r10 = v11289;

    // 0x140adf209: mov r8, rdi
    r8 = v11369;

    // 0x140adf210: mov rdx, r11
    rdx = v11278;

    // 0x140adf21d: xor rdx, rdi
    rdx = v11391;

    // 0x140adf224: mov rcx, rdx
    rcx = v11400;

    // 0x140adf22b: mov r9, rdx
    r9 = v11400;

    // 0x140adf24a: mov rax, qword ptr [rbp - 0x10]
    rax = v10561;

    // 0x140adf24e: add rax, rcx
    rax = v11460;

    // 0x140adf258: sub r9, rax
    r9 = t102;

    // 0x140adf265: add r10, r9
    r10 = t103;

    // 0x140adf26c: add rbx, r10
    rbx = v11499;

    // 0x140adf276: sub rsi, rbx
    rsi = v11241;

    // 0x140adf283: add r15, rsi
    r15 = t104;

    // 0x140adf294: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6216;

    // 0x140adf29b: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v8125;

    // 0x140adf2bd: mov rax, qword ptr [rbp - 0xb8]
    rax = v6287;

    // 0x140adf303: mov r8, qword ptr [rbp - 0x200]
    r8 = v6139;

    // 0x140adf363: mov r9, rdx
    r9 = v11838;

    // 0x140adf3aa: or rdi, rcx
    rdi = v11956;

    // 0x140adf3c1: or rdi, rax
    rdi = v11972;

    // 0x140adf3ce: mov rax, rdi
    rax = v11988;

    // 0x140adf3d1: xor rax, r8
    rax = v11995;

    // 0x140adf3d8: mov rcx, rax
    rcx = v12006;

    // 0x140adf3df: mov rsi, rax
    rsi = v12006;

    // 0x140adf3f6: mov r12, rdi
    r12 = v11988;

    // 0x140adf3f9: xor r12, rdx
    r12 = v12042;

    // 0x140adf400: mov rcx, r12
    rcx = v12053;

    // 0x140adf407: mov rax, r12
    rax = v12053;

    // 0x140adf429: mov r8, rdi
    r8 = v11988;

    // 0x140adf42c: xor r8, rdx
    r8 = v12104;

    // 0x140adf433: mov rcx, r8
    rcx = v12115;

    // 0x140adf43a: mov r12, r8
    r12 = v12115;

    // 0x140adf475: xor rdi, rsi
    rdi = v12187;

    // 0x140adf47c: mov rcx, rdi
    rcx = v12196;

    // 0x140adf483: mov r8, rdi
    r8 = v12196;

    // 0x140adf48a: shr r8, cl
    r8 = v12211;

    // 0x140adf4aa: sub r13, qword ptr [rbp - 0x1a8]
    r13 = v10682;

    // 0x140adf4c5: mov rax, qword ptr [rbp - 0x98]
    rax = v5502;

    // 0x140adf4d4: mov rdi, rax
    rdi = v12305;

    // 0x140adf4f7: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6839;

    // 0x140adf500: mov rax, qword ptr [rbp - 0x20]
    rax = v2865;

    // 0x140adf506: mov r8, rdi
    r8 = v12366;

    // 0x140adf51e: sub r13, r10
    r13 = v12261;

    // 0x140adf521: add r10, qword ptr [rbp - 0x1b0]
    r10 = v11462;

    // 0x140adf53b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10958;

    // 0x140adf549: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9047;

    // 0x140adf550: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10644;

    // 0x140adf55f: mov r11, rcx
    r11 = v12491;

    // 0x140adf562: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9049;

    // 0x140adf573: mov rcx, rdi
    rcx = v12517;

    // 0x140adf576: or rcx, rdx
    rcx = v12493;

    // 0x140adf57d: sub r13, r15
    r13 = v12417;

    // 0x140adf584: add r10, r15
    r10 = v12425;

    // 0x140adf587: add r10, r13
    r10 = v12567;

    // 0x140adf594: sub rcx, r10
    rcx = t105;

    // 0x140adf597: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10561;

    // 0x140adf59b: add rdx, qword ptr [rbp - 0x1a0]
    rdx = t106;

    // 0x140adf5a2: add rdx, qword ptr [rbp - 0x28]
    rdx = v12595;

    // 0x140adf5a6: add rdx, qword ptr [rbp - 0x1b8]
    rdx = v12603;

    // 0x140adf5ad: add rdx, r15
    rdx = v12611;

    // 0x140adf5b0: add rdx, r13
    rdx = v12619;

    // 0x140adf5b3: mov rdi, rdx
    rdi = v12627;

    // 0x140adf5c0: add rdx, rdi
    rdx = t107;

    // 0x140adf5ca: mov rax, r8
    rax = v12373;

    // 0x140adf5cd: mov rdi, r8
    rdi = v12373;

    // 0x140adf5d7: or rax, rsi
    rax = v12647;

    // 0x140adf5e2: add rdx, rcx
    rdx = v12639;

    // 0x140adf5ec: mov rax, qword ptr [rbp - 0xb8]
    rax = v6287;

    // 0x140adf5f7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6239;

    // 0x140adf5fe: add rax, rcx
    rax = v12725;

    // 0x140adf620: or rax, rcx
    rax = v12748;

    // 0x140adf631: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3686;

    // 0x140adf638: imul rcx, rdx
    rcx = t108;

    // 0x140adf646: imul rsi, rdx
    rsi = t109;

    // 0x140adf64a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3751;

    // 0x140adf651: sub rdx, r9
    rdx = t110;

    // 0x140adf654: mov r8, qword ptr [rbp - 0x108]
    r8 = v3630;

    // 0x140adf65b: imul r8, rdx
    r8 = t111;

    // 0x140adf65f: mov r13, qword ptr [rbp - 0x50]
    r13 = v10086;

    // 0x140adf663: or r11, r13
    r11 = v12805;

    // 0x140adf66d: add r9, r8
    r9 = t112;

    // 0x140adf670: sub rax, r9
    rax = t113;

    // 0x140adf673: mov r10, rax
    r10 = v12833;

    // 0x140adf68b: sub r11, r9
    r11 = t114;

    // 0x140adf68e: sub r11, r10
    r11 = v12856;

    // 0x140adf69b: add r14, r11
    r14 = t115;

    // 0x140adf69e: add r8, r10
    r8 = v12801;

    // 0x140adf6a1: sub rdx, r8
    rdx = t116;

    // 0x140adf6a4: mov r8, r14
    r8 = v12874;

    // 0x140adf6ab: sub rdx, r8
    rdx = v12890;

    // 0x140adf6b3: lea r11, [r9 + r10]
    r11 = v12825;

    // 0x140adf6bb: add r11, r15
    r11 = v12916;

    // 0x140adf6be: sub r14, r15
    r14 = v12874;

    // 0x140adf6c1: sub rax, r10
    rax = v12833;

    // 0x140adf6c4: sub rax, r8
    rax = v12936;

    // 0x140adf6c7: sub rcx, r9
    rcx = t117;

    // 0x140adf6ca: sub rsi, r9
    rsi = t118;

    // 0x140adf6cd: sub rcx, r10
    rcx = v12952;

    // 0x140adf6d0: sub rsi, r10
    rsi = v12960;

    // 0x140adf6d3: sub rcx, r8
    rcx = v12968;

    // 0x140adf6d6: sub rsi, r8
    rsi = v12976;

    // 0x140adf6d9: sub rax, rdx
    rax = v12944;

    // 0x140adf6dc: sub rcx, rdx
    rcx = v12984;

    // 0x140adf6df: sub rsi, rdx
    rsi = v12992;

    // 0x140adf6e7: add r11, r14
    r11 = v12920;

    // 0x140adf6ea: sub rax, r14
    rax = v13000;

    // 0x140adf6ed: sub rcx, r14
    rcx = v13008;

    // 0x140adf6f0: sub rsi, r14
    rsi = v13016;

    // 0x140adf6f8: add r11, rax
    r11 = v13028;

    // 0x140adf6fb: sub rcx, rax
    rcx = v13044;

    // 0x140adf6fe: sub rsi, rax
    rsi = v13052;

    // 0x140adf705: add r11, rcx
    r11 = v13064;

    // 0x140adf708: sub rsi, rcx
    rsi = v13080;

    // 0x140adf710: add rsi, r11
    rsi = v13092;

    // 0x140adf729: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v11345;

    // 0x140adf737: mov rax, qword ptr [rbp - 0x88]
    rax = v9047;

    // 0x140adf757: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2835;

    // 0x140adf76b: mov r14, qword ptr [rbp - 0x40]
    r14 = v10903;

    // 0x140adf772: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v10790;

    // 0x140adf78b: mov rax, rdi
    rax = v13197;

    // 0x140adf794: mov rcx, rax
    rcx = v13273;

    // 0x140adf797: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3712;

    // 0x140adf7a2: mov r15, qword ptr [rbp - 0x160]
    r15 = v3699;

    // 0x140adf7ac: mov r11, rax
    r11 = v13301;

    // 0x140adf7af: mov r8, rdx
    r8 = v13302;

    // 0x140adf7b2: add r8, rcx
    r8 = v13295;

    // 0x140adf7bf: mov rdi, r8
    rdi = v13310;

    // 0x140adf7d7: mov r10, rax
    r10 = v13332;

    // 0x140adf7da: mov r9, rdx
    r9 = v13333;

    // 0x140adf7dd: add r9, r13
    r9 = v13328;

    // 0x140adf7e0: add r9, rdi
    r9 = v13322;

    // 0x140adf7eb: mov rax, r15
    rax = v13299;

    // 0x140adf7ee: add r10, r15
    r10 = v13299;

    // 0x140adf80f: mov rdi, rax
    rdi = v13399;

    // 0x140adf812: add rdx, rcx
    rdx = v13393;

    // 0x140adf819: add rsi, rdx
    rsi = v13406;

    // 0x140adf838: mov rax, r11
    rax = v13306;

    // 0x140adf83e: add rdx, r13
    rdx = v13434;

    // 0x140adf841: add rdx, r8
    rdx = v13428;

    // 0x140adf844: mov rcx, rax
    rcx = v13440;

    // 0x140adf847: add rcx, rdi
    rcx = v13404;

    // 0x140adf84d: mov rax, qword ptr [rbp - 0x28]
    rax = v12647;

    // 0x140adf859: add rcx, r10
    rcx = v13375;

    // 0x140adf86d: mov rax, qword ptr [rbp - 0x130]
    rax = v11838;

    // 0x140adf878: mov r13, qword ptr [rbp - 0x138]
    r13 = v11810;

    // 0x140adf87f: or r13, rax
    r13 = v13529;

    // 0x140adf897: or r13, rax
    r13 = v13547;

    // 0x140adf89a: mov r11, qword ptr [rbp - 0x30]
    r11 = v11369;

    // 0x140adf89e: or r14, r11
    r14 = v13229;

    // 0x140adf8bd: add r8, qword ptr [rbp - 0x250]
    r8 = v3725;

    // 0x140adf8d2: mov rcx, r8
    rcx = v13612;

    // 0x140adf8d5: imul rcx, r14
    rcx = v13626;

    // 0x140adf8d9: add rax, rcx
    rax = v13628;

    // 0x140adf8ea: sub rdi, rcx
    rdi = t119;

    // 0x140adf8ed: sub r8, rcx
    r8 = t120;

    // 0x140adf8f5: add rax, rdi
    rax = v13632;

    // 0x140adf8f8: sub r8, rdi
    r8 = v13654;

    // 0x140adf8fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12675;

    // 0x140adf8ff: or rcx, qword ptr [rbp - 0xe8]
    rcx = v12517;

    // 0x140adf906: or rcx, qword ptr [rbp - 0xf0]
    rcx = v12493;

    // 0x140adf915: add r8, rax
    r8 = v13666;

    // 0x140adf918: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v10231;

    // 0x140adf926: mov r12, qword ptr [rbp - 0x248]
    r12 = v3989;

    // 0x140adf934: mov rax, qword ptr [rbp - 0xc0]
    rax = v2807;

    // 0x140adf940: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2835;

    // 0x140adf957: mov rax, qword ptr [rbp - 0x88]
    rax = v9047;

    // 0x140adf967: mov rax, qword ptr [rbp - 0xa0]
    rax = v9049;

    // 0x140adf989: mov rsi, qword ptr [rbp - 0x230]
    rsi = v5484;

    // 0x140adf9b2: mov rcx, qword ptr [rbp - 0x218]
    rcx = v5816;

    // 0x140adf9c4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10067;

    // 0x140adf9cc: mov rcx, qword ptr [rbp - 0x220]
    rcx = v6148;

    // 0x140adf9d7: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5881;

    // 0x140adf9fc: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6839;

    // 0x140adfa19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12647;

    // 0x140adfa1d: or rdx, rsi
    rdx = v13993;

    // 0x140adfa27: mov rax, qword ptr [rbp - 0xc8]
    rax = v3751;

    // 0x140adfa2e: imul rax, rdx
    rax = v14020;

    // 0x140adfa32: add rax, r12
    rax = v14022;

    // 0x140adfa70: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3764;

    // 0x140adfa77: imul r10, rdx
    r10 = t121;

    // 0x140adfa7b: lea r14, [rcx + rdx]
    r14 = v14065;

    // 0x140adfa7f: mov rbx, r14
    rbx = v14071;

    // 0x140adfa82: imul rbx, qword ptr [rbp - 0x40]
    rbx = v14073;

    // 0x140adfa87: add rax, rbx
    rax = v14075;

    // 0x140adfa8a: sub r12, rbx
    r12 = t122;

    // 0x140adfa8d: mov r15, qword ptr [rbp - 0x20]
    r15 = v12467;

    // 0x140adfa95: add rbx, r12
    rbx = v14075;

    // 0x140adfa98: sub r14, rbx
    r14 = t123;

    // 0x140adfa9b: sub r10, rbx
    r10 = t124;

    // 0x140adfa9e: add r10, rcx
    r10 = v14117;

    // 0x140adfaa1: add r12, rax
    r12 = v14079;

    // 0x140adfaa4: mov rax, qword ptr [rbp - 0x78]
    rax = v12537;

    // 0x140adfaa8: or rax, qword ptr [rbp - 0x98]
    rax = v12373;

    // 0x140adfab7: sub r10, r14
    r10 = v14125;

    // 0x140adfaba: add r12, r14
    r12 = v14133;

    // 0x140adfac1: add r12, r10
    r12 = v14173;

    // 0x140adfac4: mov rbx, qword ptr [rbp - 0x288]
    rbx = v2794;

    // 0x140adfacb: mov r10, rbx
    r10 = v14193;

    // 0x140adface: mov rax, qword ptr [rbp - 0x260]
    rax = v3354;

    // 0x140adfad8: imul r10, qword ptr [rbp - 0x108]
    r10 = t125;

    // 0x140adfae0: add r10, rax
    r10 = t126;

    // 0x140adfaed: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4563;

    // 0x140adfaf8: sub rdx, r10
    rdx = t127;

    // 0x140adfb07: mov rax, qword ptr [rbp - 0x90]
    rax = v9259;

    // 0x140adfb12: lea r14, [r10 + rdx]
    r14 = v14211;

    // 0x140adfb16: sub rax, r14
    rax = t128;

    // 0x140adfb25: add rdx, rax
    rdx = v14266;

    // 0x140adfb28: add r10, rdx
    r10 = v14211;

    // 0x140adfb33: mov r13, r9
    r13 = v13913;

    // 0x140adfb46: mov rax, qword ptr [rbp - 0xb8]
    rax = v6287;

    // 0x140adfb58: or r11, rax
    r11 = v14357;

    // 0x140adfb9a: or r11, rax
    r11 = v14446;

    // 0x140adfb9d: neg r14
    r14 = t128;

    // 0x140adfba0: sub r14, qword ptr [rbp - 0x90]
    r14 = v14460;

    // 0x140adfba7: mov rcx, qword ptr [rbp - 0x208]
    rcx = v8621;

    // 0x140adfbae: mov rax, rcx
    rax = v14476;

    // 0x140adfbb5: mov rsi, qword ptr [rbp - 0x210]
    rsi = v8582;

    // 0x140adfbbc: or rsi, rax
    rsi = v14487;

    // 0x140adfbcd: add r9, r14
    r9 = v14468;

    // 0x140adfbd5: add r10, r9
    r10 = v14289;

    // 0x140adfbe6: add r13, r14
    r13 = v14468;

    // 0x140adfbe9: sub r13, r9
    r13 = v14528;

    // 0x140adfbf1: add r10, r13
    r10 = v14514;

    // 0x140adfc02: add rax, r14
    rax = v14468;

    // 0x140adfc05: sub rax, r9
    rax = v14562;

    // 0x140adfc08: sub rax, r13
    rax = v14570;

    // 0x140adfc0f: add r10, rax
    r10 = v14548;

    // 0x140adfc18: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2673;

    // 0x140adfc1f: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12697;

    // 0x140adfc29: mov r15, qword ptr [rbp - 0x148]
    r15 = v13112;

    // 0x140adfc34: mov r15, qword ptr [rbp - 0x158]
    r15 = v13508;

    // 0x140adfc3f: mov r15, qword ptr [rbp - 0x160]
    r15 = v13489;

    // 0x140adfc4e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v14026;

    // 0x140adfc5c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v12735;

    // 0x140adfc6e: mov r15, rcx
    r15 = v14606;

    // 0x140adfc86: or rsi, rcx
    rsi = v14709;

    // 0x140adfc97: add rsi, r14
    rsi = t129;

    // 0x140adfc9a: sub rsi, r9
    rsi = v14738;

    // 0x140adfc9d: sub rsi, r13
    rsi = v14746;

    // 0x140adfca0: sub rsi, rax
    rsi = v14754;

    // 0x140adfcab: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14227;

    // 0x140adfcb2: sub rcx, rdx
    rcx = v14774;

    // 0x140adfcb5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v12493;

    // 0x140adfcbc: or rdx, qword ptr [rbp - 0x98]
    rdx = v12373;

    // 0x140adfcc3: sub rcx, r9
    rcx = v14776;

    // 0x140adfcc6: sub rcx, r13
    rcx = v14793;

    // 0x140adfcc9: sub rcx, rax
    rcx = v14801;

    // 0x140adfccc: sub rcx, rsi
    rcx = v14809;

    // 0x140adfcd3: mov rdx, rcx
    rdx = v14825;

    // 0x140adfce4: add rcx, r14
    rcx = v14468;

    // 0x140adfce7: sub rcx, r9
    rcx = v14837;

    // 0x140adfcea: sub rcx, r13
    rcx = v14845;

    // 0x140adfced: sub rcx, rax
    rcx = v14853;

    // 0x140adfcf0: add r10, rsi
    r10 = v14590;

    // 0x140adfcf3: sub rcx, rsi
    rcx = v14861;

    // 0x140adfcf6: add r10, rdx
    r10 = v14869;

    // 0x140adfcf9: sub rcx, rdx
    rcx = v14877;

    // 0x140adfcfc: mov r13, qword ptr [rbp - 0x28]
    r13 = v12647;

    // 0x140adfd04: add rcx, r10
    rcx = v14885;

    // 0x140adfd18: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2807;

    // 0x140adfd22: mov rsi, qword ptr [rbp - 0x278]
    rsi = v3777;

    // 0x140adfd29: sub rax, rsi
    rax = t130;

    // 0x140adfd36: add rcx, rax
    rcx = t131;

    // 0x140adfd39: mov rax, qword ptr [rbp - 0xb0]
    rax = v12807;

    // 0x140adfd40: mov r10, qword ptr [rbp - 0x38]
    r10 = v10958;

    // 0x140adfd4d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13691;

    // 0x140adfd51: mov r8, qword ptr [rbp - 0x20]
    r8 = v12467;

    // 0x140adfd55: or rdx, r8
    rdx = v14977;

    // 0x140adfd58: or rdx, rax
    rdx = v14968;

    // 0x140adfd5f: add rdx, rsi
    rdx = v14937;

    // 0x140adfd69: mov rax, qword ptr [rbp - 0x280]
    rax = v3790;

    // 0x140adfd70: mov rcx, qword ptr [rbp - 0x268]
    rcx = v4042;

    // 0x140adfd77: sub rax, rcx
    rax = v15016;

    // 0x140adfd7a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v14002;

    // 0x140adfd81: imul rax, rsi
    rax = v15020;

    // 0x140adfd85: add rax, rcx
    rax = v15030;

    // 0x140adfd9c: mov rdx, qword ptr [rbp - 0x270]
    rdx = v3803;

    // 0x140adfda3: sub rdx, rax
    rdx = t132;

    // 0x140adfdb0: add rcx, rdx
    rcx = t133;

    // 0x140adfdb3: imul rcx, rsi
    rcx = v15074;

    // 0x140adfdc4: add rdx, rcx
    rdx = t134;

    // 0x140adfddc: mov rbx, qword ptr [rbp - 0x290]
    rbx = v3816;

    // 0x140adfde7: or rdi, qword ptr [rbp - 0x30]
    rdi = v13835;

    // 0x140adfdeb: or rdi, r10
    rdi = v15125;

    // 0x140adfdfc: mov rax, rdi
    rax = v15139;

    // 0x140adfe03: add rax, rdx
    rax = v15121;

    // 0x140adfe18: add rcx, rdi
    rcx = v15159;

    // 0x140adfe1f: add rax, rcx
    rax = v15177;

    // 0x140adfe22: sub rdi, rcx
    rdi = v15159;

    // 0x140adfe29: add rbx, rdi
    rbx = v15189;

    // 0x140adfe2c: mov r14, qword ptr [rbp - 0x48]
    r14 = v14143;

    // 0x140adfe34: add rax, rdi
    rax = v15211;

    // 0x140adfe37: sub rbx, rdi
    rbx = v15201;

    // 0x140adfe3e: add rbx, rax
    rbx = v15215;

    // 0x140adfe41: mov rax, qword ptr [rbp - 0x68]
    rax = v13273;

    // 0x140adfe45: mov rsi, rax
    rsi = v15243;

    // 0x140adfe48: mov r12, qword ptr [rbp - 0x298]
    r12 = v3829;

    // 0x140adfe52: mov r9, rax
    r9 = v15249;

    // 0x140adfe55: mov rcx, rdx
    rcx = v15250;

    // 0x140adfe58: mov r15, qword ptr [rbp - 0x2a0]
    r15 = v3842;

    // 0x140adfe63: add rcx, rsi
    rcx = v15260;

    // 0x140adfe70: mov rsi, rcx
    rsi = v15264;

    // 0x140adfe88: mov r8, rax
    r8 = v15286;

    // 0x140adfe8b: mov rdi, rdx
    rdi = v15287;

    // 0x140adfe8e: add rdi, r10
    rdi = v15282;

    // 0x140adfe91: add rdi, rsi
    rdi = v15276;

    // 0x140adfe94: mov rax, r12
    rax = v15247;

    // 0x140adfe97: add r8, r12
    r8 = v15247;

    // 0x140adfeaa: mov r10, rax
    r10 = v15331;

    // 0x140adfebb: add rdx, rax
    rdx = v15340;

    // 0x140adfebe: mov rax, r15
    rax = v15258;

    // 0x140adfec5: add rax, rdx
    rax = v15344;

    // 0x140adfec8: mov r15, rax
    r15 = v15358;

    // 0x140adfed9: mov rax, r9
    rax = v15254;

    // 0x140adfeed: add rdx, rsi
    rdx = v15383;

    // 0x140adfef0: add rdx, rcx
    rdx = v15370;

    // 0x140adfef3: add rax, r10
    rax = v15336;

    // 0x140adfef9: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x140adff10: add rax, r8
    rax = v15313;

    // 0x140adff50: mov r8, qword ptr [rbp - 0x2a8]
    r8 = v3855;

    // 0x140adff57: lea rsi, [rdx + r8]
    rsi = v15496;

    // 0x140adff5b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13588;

    // 0x140adff5f: imul rdi, rsi
    rdi = v15498;

    // 0x140adff63: add rax, rdi
    rax = v15502;

    // 0x140adff66: sub rcx, rdi
    rcx = t135;

    // 0x140adff69: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12467;

    // 0x140adff71: add rdi, rcx
    rdi = v15502;

    // 0x140adff74: sub rsi, rdi
    rsi = t136;

    // 0x140adff77: mov r9, rdi
    r9 = v15528;

    // 0x140adff7e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2807;

    // 0x140adff8d: and r8, 0xffffffffffffff00
    r8 = t137;

    // 0x140adff98: or rdi, r8
    rdi = t138;

    // 0x140adffa5: imul r8, rdi
    r8 = t139;

    // 0x140adffa9: sub r8, r9
    r8 = t140;

    // 0x140adffac: add r8, rdx
    r8 = v15589;

    // 0x140adffaf: add rcx, rax
    rcx = v15506;

    // 0x140adffb2: sub r8, rsi
    r8 = v15597;

    // 0x140adffb5: add rcx, rsi
    rcx = v15605;

    // 0x140adffbc: add rcx, r8
    rcx = v15621;

    // 0x140adffc7: mov r9, qword ptr [rbp - 0x140]
    r9 = v9876;

    // 0x140adffce: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10387;

    // 0x140adfff3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10644;

    // 0x140adfffb: sub rdx, rcx
    rdx = v15682;

    // 0x140adfffe: mov rdi, rcx
    rdi = v15692;

    // 0x140ae000e: mov r11, qword ptr [rbp - 0x38]
    r11 = v10958;

    // 0x140ae0016: sub rdx, rcx
    rdx = v15696;

    // 0x140ae0019: mov rsi, rdx
    rsi = v15722;

    // 0x140ae002d: sub rax, rdi
    rax = v15674;

    // 0x140ae0030: sub rax, rcx
    rax = v15746;

    // 0x140ae0033: sub rax, rdx
    rax = v15754;

    // 0x140ae003b: add rcx, rdi
    rcx = v15704;

    // 0x140ae003e: lea rsi, [rcx + r9]
    rsi = v15652;

    // 0x140ae0042: add rsi, rdx
    rsi = v15782;

    // 0x140ae0045: add rsi, rax
    rsi = v15784;

    // 0x140ae005d: add rsi, rdi
    rsi = v15792;

    // 0x140ae0071: mov rsi, r9
    rsi = v15652;

    // 0x140ae007b: add rsi, rcx
    rsi = v15838;

    // 0x140ae007e: add rsi, rdx
    rsi = v15846;

    // 0x140ae0081: add rsi, rax
    rsi = v15854;

    // 0x140ae0084: add rsi, rdi
    rsi = v15862;

    // 0x140ae0094: add rax, r8
    rax = v15880;

    // 0x140ae00a9: imul rax, qword ptr [rbp - 0x108]
    rax = t141;

    // 0x140ae00bb: lea rcx, [rax + rdx]
    rcx = t142;

    // 0x140ae00c7: sub rax, rcx
    rax = v15909;

    // 0x140ae00d4: add rsi, rax
    rsi = t143;

    // 0x140ae00db: sub rax, rsi
    rax = v15921;

    // 0x140ae00e8: add rdi, rax
    rdi = t144;

    // 0x140ae00f0: sub rax, rdi
    rax = v15943;

    // 0x140ae00fd: add r8, rax
    r8 = t145;

    // 0x140ae0104: sub rax, r8
    rax = v15965;

    // 0x140ae0107: add rax, rdx
    rax = t146;

    // 0x140ae010f: add rcx, qword ptr [rbp - 0x2b0]
    rcx = v3654;

    // 0x140ae0116: add rcx, rsi
    rcx = v16007;

    // 0x140ae0119: add rcx, rdi
    rcx = v16015;

    // 0x140ae011c: add rcx, r8
    rcx = v16023;

    // 0x140ae011f: add rcx, rax
    rcx = v16031;

    // 0x140ae012c: add rax, rcx
    rax = t147;

    // 0x140ae012f: add rax, qword ptr [rbp - 0xa8]
    rax = t148;

    // 0x140ae013d: pop rbp
    rbp = v2057;

    // 0x14046222c: mov rsp, r12
    rsp = v15419;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14621;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13713;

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
    rsi = v14671;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14185;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14907;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14997;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15034;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15096;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15235;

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
    rdx = v15633;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046223c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x1403e6c09: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f9ac3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f9ac4e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140add7b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140add7d3: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v2794;

    // 0x140add7fc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x79250a718339082b;

    // 0x140add803: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v2835;

    // 0x140add817: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x79250a718339082c;

    // 0x140add81e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140add8bf: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140add8c6: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x54e926;

    // 0x140add913: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140add924: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140add935: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x49f7a2;

    // 0x140add98d: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x33;
    *(uint8_t*)0x7fff001febd6 = 0x3b;
    *(uint8_t*)0x7fff001febd5 = 0x49;
    *(uint8_t*)0x7fff001febd4 = 0xf7;
    *(uint8_t*)0x7fff001febd3 = 0xa2;
    *(uint8_t*)0x7fff001febd2 = 0x54;
    *(uint8_t*)0x7fff001febd1 = 0xe9;
    *(uint64_t*)0x7fff001febd0 = v3354;

    // 0x140add9e4: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t233;
    *(uint8_t*)0x7fff001fedce = t234;
    *(uint8_t*)0x7fff001fedcd = t235;
    *(uint8_t*)0x7fff001fedcc = t236;
    *(uint8_t*)0x7fff001fedcb = t237;
    *(uint8_t*)0x7fff001fedca = t238;
    *(uint8_t*)0x7fff001fedc9 = t239;
    *(uint64_t*)0x7fff001fedc8 = v3276;

    // 0x140adda07: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t240;
    *(uint8_t*)0x7fff001fecf6 = t241;
    *(uint8_t*)0x7fff001fecf5 = t242;
    *(uint8_t*)0x7fff001fecf4 = t243;
    *(uint8_t*)0x7fff001fecf3 = t244;
    *(uint8_t*)0x7fff001fecf2 = t245;
    *(uint8_t*)0x7fff001fecf1 = t246;
    *(uint64_t*)0x7fff001fecf0 = v3381;

    // 0x140adda60: cmp r9, rcx
    *(bytes<0>*)<sym> = t247;

    // 0x140adda6c: and edi, esi
    *(bytes<0>*)<sym> = t248;

    // 0x140adda6e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t249;
    *(uint8_t*)0x7fff001fed2e = t250;
    *(uint8_t*)0x7fff001fed2d = t251;
    *(uint8_t*)0x7fff001fed2c = t252;
    *(uint8_t*)0x7fff001fed2b = t253;
    *(uint8_t*)0x7fff001fed2a = t254;
    *(uint8_t*)0x7fff001fed29 = t255;
    *(uint64_t*)0x7fff001fed28 = v3630;

    // 0x140adda8b: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t256;
    *(uint8_t*)0x7fff001feb86 = t257;
    *(uint8_t*)0x7fff001feb85 = t258;
    *(uint8_t*)0x7fff001feb84 = t259;
    *(uint8_t*)0x7fff001feb83 = t260;
    *(uint8_t*)0x7fff001feb82 = t261;
    *(uint8_t*)0x7fff001feb81 = t262;
    *(uint64_t*)0x7fff001feb80 = v3654;

    // 0x140adda96: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xfd;
    *(uint8_t*)0x7fff001fec96 = 0xf0;
    *(uint8_t*)0x7fff001fec95 = 0x32;
    *(uint8_t*)0x7fff001fec94 = 0x8f;
    *(uint8_t*)0x7fff001fec93 = 0xf6;
    *(uint8_t*)0x7fff001fec92 = 0x26;
    *(uint8_t*)0x7fff001fec91 = 0x6f;
    *(uint64_t*)0x7fff001fec90 = v3673;

    // 0x140addaa2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t263;
    *(uint8_t*)0x7fff001fece6 = t264;
    *(uint8_t*)0x7fff001fece5 = t265;
    *(uint8_t*)0x7fff001fece4 = t266;
    *(uint8_t*)0x7fff001fece3 = t267;
    *(uint8_t*)0x7fff001fece2 = t268;
    *(uint8_t*)0x7fff001fece1 = t269;
    *(uint64_t*)0x7fff001fece0 = v3686;

    // 0x140addaae: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3699;

    // 0x140addaba: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3712;

    // 0x140addac6: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t270;
    *(uint8_t*)0x7fff001febe6 = t271;
    *(uint8_t*)0x7fff001febe5 = t272;
    *(uint8_t*)0x7fff001febe4 = t273;
    *(uint8_t*)0x7fff001febe3 = t274;
    *(uint8_t*)0x7fff001febe2 = t275;
    *(uint8_t*)0x7fff001febe1 = t276;
    *(uint64_t*)0x7fff001febe0 = v3725;

    // 0x140addad2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3738;

    // 0x140addade: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t277;
    *(uint8_t*)0x7fff001fed6e = t278;
    *(uint8_t*)0x7fff001fed6d = t279;
    *(uint8_t*)0x7fff001fed6c = t280;
    *(uint8_t*)0x7fff001fed6b = t281;
    *(uint8_t*)0x7fff001fed6a = t282;
    *(uint8_t*)0x7fff001fed69 = t283;
    *(uint64_t*)0x7fff001fed68 = v3751;

    // 0x140addaed: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t284;
    *(uint8_t*)0x7fff001febde = t285;
    *(uint8_t*)0x7fff001febdd = t286;
    *(uint8_t*)0x7fff001febdc = t287;
    *(uint8_t*)0x7fff001febdb = t288;
    *(uint8_t*)0x7fff001febda = t289;
    *(uint8_t*)0x7fff001febd9 = t290;
    *(uint64_t*)0x7fff001febd8 = v3764;

    // 0x140addafc: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t291;
    *(uint8_t*)0x7fff001febbe = t292;
    *(uint8_t*)0x7fff001febbd = t293;
    *(uint8_t*)0x7fff001febbc = t294;
    *(uint8_t*)0x7fff001febbb = t295;
    *(uint8_t*)0x7fff001febba = t296;
    *(uint8_t*)0x7fff001febb9 = t297;
    *(uint64_t*)0x7fff001febb8 = v3777;

    // 0x140addb0b: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t298;
    *(uint8_t*)0x7fff001febb6 = t299;
    *(uint8_t*)0x7fff001febb5 = t300;
    *(uint8_t*)0x7fff001febb4 = t301;
    *(uint8_t*)0x7fff001febb3 = t302;
    *(uint8_t*)0x7fff001febb2 = t303;
    *(uint8_t*)0x7fff001febb1 = t304;
    *(uint64_t*)0x7fff001febb0 = v3790;

    // 0x140addb1a: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = t305;
    *(uint8_t*)0x7fff001febc6 = t306;
    *(uint8_t*)0x7fff001febc5 = t307;
    *(uint8_t*)0x7fff001febc4 = t308;
    *(uint8_t*)0x7fff001febc3 = t309;
    *(uint8_t*)0x7fff001febc2 = t310;
    *(uint8_t*)0x7fff001febc1 = t311;
    *(uint64_t*)0x7fff001febc0 = v3803;

    // 0x140addb29: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3816;

    // 0x140addb38: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3829;

    // 0x140addb47: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3842;

    // 0x140addb56: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t312;
    *(uint8_t*)0x7fff001feb8e = t313;
    *(uint8_t*)0x7fff001feb8d = t314;
    *(uint8_t*)0x7fff001feb8c = t315;
    *(uint8_t*)0x7fff001feb8b = t316;
    *(uint8_t*)0x7fff001feb8a = t317;
    *(uint8_t*)0x7fff001feb89 = t318;
    *(uint64_t*)0x7fff001feb88 = v3855;

    // 0x140addb67: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x33;
    *(uint8_t*)0x7fff001ff00e = 0x3b;
    *(uint8_t*)0x7fff001ff00d = 0x49;
    *(uint8_t*)0x7fff001ff00c = 0xf7;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v3361;

    // 0x140addb75: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x4a;
    *(uint8_t*)0x7fff001fed76 = 0x40;
    *(uint8_t*)0x7fff001fed75 = 0x56;
    *(uint8_t*)0x7fff001fed74 = 0x8e;
    *(uint8_t*)0x7fff001fed73 = 0xe4;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x73;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x140addbb9: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t319;

    // 0x140addbd0: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3989;

    // 0x140addc08: mov qword ptr [rbp - 0x268], rdi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4042;

    // 0x140addc15: cmp ecx, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x140addc2f: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140addc69: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t320;
    *(uint8_t*)0x7fff001fed46 = t321;
    *(uint8_t*)0x7fff001fed45 = t322;
    *(uint8_t*)0x7fff001fed44 = t323;
    *(uint8_t*)0x7fff001fed43 = t324;
    *(uint8_t*)0x7fff001fed42 = t325;
    *(uint8_t*)0x7fff001fed41 = t326;
    *(uint64_t*)0x7fff001fed40 = v4028;

    // 0x140addc93: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v4248;

    // 0x140adddba: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4591;

    // 0x140adddc6: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140adddd9: mov dword ptr [rbp - 0x88], ebx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140addde4: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4563;

    // 0x140adddf3: cmp ecx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adddff: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adde1c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4762;

    // 0x140adde33: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4798;

    // 0x140adde4f: movzx ecx, al
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x140adde58: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v4860;

    // 0x140adde9d: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x400;

    // 0x140addeb7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4970;

    // 0x140addeca: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xe5;

    // 0x140addee5: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5051;

    // 0x140addee9: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140addf70: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x140addf92: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0xb;
    *(uint8_t*)0x7fff001febf6 = 0x8c;
    *(uint8_t*)0x7fff001febf5 = 0xe1;
    *(uint8_t*)0x7fff001febf4 = 0x46;
    *(uint8_t*)0x7fff001febf3 = 0xe6;
    *(uint8_t*)0x7fff001febf2 = 0x7e;
    *(uint8_t*)0x7fff001febf1 = 0xb1;
    *(uint64_t*)0x7fff001febf0 = v5274;

    // 0x140addf9c: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140addfa9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5129;

    // 0x140addfcf: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v5214;

    // 0x140addfe8: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0xdf;
    *(uint8_t*)0x7fff001febfe = 0x1d;
    *(uint8_t*)0x7fff001febfd = 0x80;
    *(uint8_t*)0x7fff001febfc = 0x4;
    *(uint8_t*)0x7fff001febfb = 0x57;
    *(uint8_t*)0x7fff001febfa = 0xa8;
    *(uint8_t*)0x7fff001febf9 = 0x2e;
    *(uint64_t*)0x7fff001febf8 = v5390;

    // 0x140ade033: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x62;
    *(uint8_t*)0x7fff001fec06 = 0xb;
    *(uint8_t*)0x7fff001fec05 = 0x33;
    *(uint8_t*)0x7fff001fec04 = 0xe0;
    *(uint8_t*)0x7fff001fec03 = 0xf;
    *(uint8_t*)0x7fff001fec02 = 0xb9;
    *(uint8_t*)0x7fff001fec01 = 0xb1;
    *(uint64_t*)0x7fff001fec00 = v5484;

    // 0x140ade03d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5502;

    // 0x140ade0b3: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x55;
    *(uint8_t*)0x7fff001fec0e = 0xd8;
    *(uint8_t*)0x7fff001fec0d = 0x27;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x35;
    *(uint8_t*)0x7fff001fec0a = 0x3d;
    *(uint8_t*)0x7fff001fec09 = 0x81;
    *(uint64_t*)0x7fff001fec08 = v5635;

    // 0x140ade100: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa2cbb14a7706f31e;

    // 0x140ade106: mov dword ptr [rbp - 0x17c], ecx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x140ade155: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x6c;
    *(uint8_t*)0x7fff001fec1e = 0x7d;
    *(uint8_t*)0x7fff001fec1d = 0x40;
    *(uint8_t*)0x7fff001fec1c = 0xdb;
    *(uint8_t*)0x7fff001fec1b = 0x16;
    *(uint8_t*)0x7fff001fec1a = 0x1e;
    *(uint8_t*)0x7fff001fec19 = 0x1a;
    *(uint64_t*)0x7fff001fec18 = v5816;

    // 0x140ade179: cmp cl, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140ade194: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x140ade1c5: cmp dl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x140ade1d5: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ade1de: mov dword ptr [rbp - 0x174], ecx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint32_t*)0x7fff001fecbc = 0x1;

    // 0x140ade1ec: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5881;

    // 0x140ade1fd: cmp edx, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade213: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v5860;

    // 0x140ade22a: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v6139;

    // 0x140ade231: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6148;

    // 0x140ade24b: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade254: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v6216;

    // 0x140ade266: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6239;

    // 0x140ade26d: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffffffc4;

    // 0x140ade278: mov dword ptr [rbp - 0x138], esi
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140ade281: mov dword ptr [rbp - 0x170], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x140ade294: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x140ade2a0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6287;

    // 0x140ade2b3: cmp dword ptr [rbp - 0x48], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade2b9: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade2c4: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade412: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140ade41c: movzx ecx, al
    *(bytes<0>*)<sym> = t336;
    *(bytes<0>*)<sym> = t337;

    // 0x140ade422: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6075;

    // 0x140ade435: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6839;

    // 0x140ade458: cmp eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0xe2;

    // 0x140ade470: cmp esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade48f: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140ade517: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7cc52fd245b8492a;

    // 0x140ade557: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa6b177093a5ebb0c;

    // 0x140ade593: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd41cbe96cf2db144;

    // 0x140ade5a1: movzx ecx, cl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x140ade5a4: and ecx, 1
    *(bytes<0>*)<sym> = t340;

    // 0x140ade5aa: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7326;

    // 0x140ade5d3: cmp r14d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0xde;

    // 0x140ade5ef: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade603: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140ade6b7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x219df8821f04f020;

    // 0x140ade6cb: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v7528;

    // 0x140ade6fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb0282d77f1c32596;

    // 0x140ade73d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd4499779cc5536b0;

    // 0x140ade74c: movzx r11d, al
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x140ade750: and r11d, 1
    *(bytes<0>*)<sym> = t343;

    // 0x140ade776: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x140ade78a: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x140ade7d9: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade7e6: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x140ade801: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade811: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ade936: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8516;

    // 0x140ade93a: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8125;

    // 0x140ade965: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v8582;

    // 0x140ade973: cmp esi, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x8;

    // 0x140ade98d: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ade997: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140adeaa9: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8621;

    // 0x140adeac2: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9049;

    // 0x140adead6: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9047;

    // 0x140adeb00: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x140adeb15: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x140adeb56: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v9259;

    // 0x140adeb90: cmp edi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140adeb97: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adec2a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d48debf510d8936;

    // 0x140adec69: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x578e23062534ea1d;

    // 0x140adeca6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x38ebc9ed160a9240;

    // 0x140adecbe: movzx eax, al
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t344;

    // 0x140adecc1: and eax, 1
    *(bytes<0>*)<sym> = t345;

    // 0x140aded59: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0xdf;
    *(uint8_t*)0x7fff001fecf6 = 0xfb;
    *(uint8_t*)0x7fff001fecf5 = 0x81;
    *(uint8_t*)0x7fff001fecf4 = 0x52;
    *(uint8_t*)0x7fff001fecf3 = 0xc2;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0x9a;
    *(uint64_t*)0x7fff001fecf0 = v9876;

    // 0x140adedec: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v10067;

    // 0x140adedfc: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10086;

    // 0x140adee04: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v10104;

    // 0x140adee1a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf2;
    *(uint8_t*)0x7fff001fed26 = 0x2e;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0xd9;
    *(uint8_t*)0x7fff001fed23 = 0x66;
    *(uint8_t*)0x7fff001fed22 = 0xe5;
    *(uint8_t*)0x7fff001fed21 = 0xcf;
    *(uint64_t*)0x7fff001fed20 = v10135;

    // 0x140adee27: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140adee6b: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x5d;
    *(uint8_t*)0x7fff001fec46 = 0x46;
    *(uint8_t*)0x7fff001fec45 = 0xf4;
    *(uint8_t*)0x7fff001fec44 = 0x4d;
    *(uint8_t*)0x7fff001fec43 = 0x8;
    *(uint8_t*)0x7fff001fec42 = 0xc1;
    *(uint8_t*)0x7fff001fec41 = 0x57;
    *(uint64_t*)0x7fff001fec40 = v10231;

    // 0x140adeebe: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x81;
    *(uint8_t*)0x7fff001fec4e = 0x64;
    *(uint8_t*)0x7fff001fec4d = 0x3e;
    *(uint8_t*)0x7fff001fec4c = 0x43;
    *(uint8_t*)0x7fff001fec4b = 0xc7;
    *(uint8_t*)0x7fff001fec4a = 0x9c;
    *(uint8_t*)0x7fff001fec49 = 0xcd;
    *(uint64_t*)0x7fff001fec48 = v10341;

    // 0x140adeecb: mov dword ptr [rbp - 0x164], edx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x140adeee3: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x58;
    *(uint8_t*)0x7fff001fed16 = 0x44;
    *(uint8_t*)0x7fff001fed15 = 0x93;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0x70;
    *(uint64_t*)0x7fff001fed10 = v10387;

    // 0x140adef66: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x2c;
    *(uint8_t*)0x7fff001fed0e = 0x53;
    *(uint8_t*)0x7fff001fed0d = 0x78;
    *(uint8_t*)0x7fff001fed0c = 0xcf;
    *(uint8_t*)0x7fff001fed0b = 0x9;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xce;
    *(uint64_t*)0x7fff001fed08 = v10541;

    // 0x140adef74: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v10561;

    // 0x140adefb1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10644;

    // 0x140adf027: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10790;

    // 0x140adf07a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65b7876f622ea3d9;

    // 0x140adf081: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10903;

    // 0x140adf0b1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10958;

    // 0x140adf0c2: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x89;
    *(uint8_t*)0x7fff001fed1e = 0x96;
    *(uint8_t*)0x7fff001fed1d = 0xba;
    *(uint8_t*)0x7fff001fed1c = 0x2b;
    *(uint8_t*)0x7fff001fed1b = 0x9a;
    *(uint8_t*)0x7fff001fed1a = 0x57;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v10987;

    // 0x140adf13e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x6;
    *(uint8_t*)0x7fff001fec66 = 0xee;
    *(uint8_t*)0x7fff001fec65 = 0x75;
    *(uint8_t*)0x7fff001fec64 = 0x28;
    *(uint8_t*)0x7fff001fec63 = 0x45;
    *(uint8_t*)0x7fff001fec62 = 0xa7;
    *(uint8_t*)0x7fff001fec61 = 0x72;
    *(uint64_t*)0x7fff001fec60 = v11122;

    // 0x140adf184: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0xa0;
    *(uint8_t*)0x7fff001fec6e = 0x2a;
    *(uint8_t*)0x7fff001fec6d = 0x31;
    *(uint8_t*)0x7fff001fec6c = 0x8;
    *(uint8_t*)0x7fff001fec6b = 0x33;
    *(uint8_t*)0x7fff001fec6a = 0xca;
    *(uint8_t*)0x7fff001fec69 = 0x58;
    *(uint64_t*)0x7fff001fec68 = v11204;

    // 0x140adf18e: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v10694;

    // 0x140adf1f4: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x52;
    *(uint8_t*)0x7fff001fec76 = 0x8c;
    *(uint8_t*)0x7fff001fec75 = 0x8f;
    *(uint8_t*)0x7fff001fec74 = 0x21;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x82;
    *(uint8_t*)0x7fff001fec71 = 0xef;
    *(uint64_t*)0x7fff001fec70 = v11345;

    // 0x140adf20c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11369;

    // 0x140adf243: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v11447;

    // 0x140adf251: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t353;
    *(uint8_t*)0x7fff001fec86 = t354;
    *(uint8_t*)0x7fff001fec85 = t355;
    *(uint8_t*)0x7fff001fec84 = t356;
    *(uint8_t*)0x7fff001fec83 = t357;
    *(uint8_t*)0x7fff001fec82 = t358;
    *(uint8_t*)0x7fff001fec81 = t359;
    *(uint64_t*)0x7fff001fec80 = v11462;

    // 0x140adf26f: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11503;

    // 0x140adf288: cmp word ptr [rbp - 0x16c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf2b4: cmp dword ptr [rbp - 0xf8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf2ca: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf2cf: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf2f4: cmp r8d, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf353: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11810;

    // 0x140adf35a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf366: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11838;

    // 0x140adf36d: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf384: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adf390: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140adf4bd: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x140adf509: and dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140adf515: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140adf541: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12467;

    // 0x140adf556: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12493;

    // 0x140adf56c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12517;

    // 0x140adf579: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12537;

    // 0x140adf5c6: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12647;

    // 0x140adf5d0: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12373;

    // 0x140adf5da: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12675;

    // 0x140adf5e5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t360;
    *(uint8_t*)0x7fff001fed8e = t361;
    *(uint8_t*)0x7fff001fed8d = t362;
    *(uint8_t*)0x7fff001fed8c = t363;
    *(uint8_t*)0x7fff001fed8b = t364;
    *(uint8_t*)0x7fff001fed8a = t365;
    *(uint8_t*)0x7fff001fed89 = t366;
    *(uint64_t*)0x7fff001fed88 = v12697;

    // 0x140adf608: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12735;

    // 0x140adf666: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12807;

    // 0x140adf713: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t367;
    *(uint8_t*)0x7fff001fecee = t368;
    *(uint8_t*)0x7fff001feced = t369;
    *(uint8_t*)0x7fff001fecec = t370;
    *(uint8_t*)0x7fff001feceb = t371;
    *(uint8_t*)0x7fff001fecea = t372;
    *(uint8_t*)0x7fff001fece9 = t373;
    *(uint64_t*)0x7fff001fece8 = v13112;

    // 0x140adf763: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x140adf790: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13273;

    // 0x140adf7e8: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x140adf85c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13489;

    // 0x140adf866: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13508;

    // 0x140adf8ab: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13588;

    // 0x140adf90d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13691;

    // 0x140adf92d: sub qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t277;
    *(uint8_t*)0x7fff001fed6e = t278;
    *(uint8_t*)0x7fff001fed6d = t279;
    *(uint8_t*)0x7fff001fed6c = t280;
    *(uint8_t*)0x7fff001fed6b = t281;
    *(uint8_t*)0x7fff001fed6a = t282;
    *(uint8_t*)0x7fff001fed69 = t283;
    *(uint64_t*)0x7fff001fed68 = v3751;

    // 0x140adfa20: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14002;

    // 0x140adfa35: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t374;
    *(uint8_t*)0x7fff001fed6e = t375;
    *(uint8_t*)0x7fff001fed6d = t376;
    *(uint8_t*)0x7fff001fed6c = t377;
    *(uint8_t*)0x7fff001fed6b = t378;
    *(uint8_t*)0x7fff001fed6a = t379;
    *(uint8_t*)0x7fff001fed69 = t380;
    *(uint64_t*)0x7fff001fed68 = v14026;

    // 0x140adfaaf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14143;

    // 0x140adfafb: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t381;
    *(uint8_t*)0x7fff001fed66 = t382;
    *(uint8_t*)0x7fff001fed65 = t383;
    *(uint8_t*)0x7fff001fed64 = t384;
    *(uint8_t*)0x7fff001fed63 = t385;
    *(uint8_t*)0x7fff001fed62 = t386;
    *(uint8_t*)0x7fff001fed61 = t387;
    *(uint64_t*)0x7fff001fed60 = v14227;

    // 0x140adfb1e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14266;

    // 0x140adfb3c: cmp dword ptr [rbp - 0xf8], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adfb5f: cmp dword ptr [rbp - 0x178], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adfb6b: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adfc12: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140adfc26: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t388;
    *(uint8_t*)0x7fff001fee46 = t389;
    *(uint8_t*)0x7fff001fee45 = t390;
    *(uint8_t*)0x7fff001fee44 = t391;
    *(uint8_t*)0x7fff001fee43 = t392;
    *(uint8_t*)0x7fff001fee42 = t393;
    *(uint8_t*)0x7fff001fee41 = t394;
    *(uint64_t*)0x7fff001fee40 = v14608;

    // 0x140adfc30: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v14621;

    // 0x140adfc3b: mov qword ptr [rcx + 0x18], r15
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v14634;

    // 0x140adfc46: mov qword ptr [rcx + 0x10], r15
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14647;

    // 0x140adfc4a: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t402;
    *(uint8_t*)0x7fff001fee76 = t403;
    *(uint8_t*)0x7fff001fee75 = t404;
    *(uint8_t*)0x7fff001fee74 = t405;
    *(uint8_t*)0x7fff001fee73 = t406;
    *(uint8_t*)0x7fff001fee72 = t407;
    *(uint8_t*)0x7fff001fee71 = t408;
    *(uint64_t*)0x7fff001fee70 = v13713;

    // 0x140adfc55: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
    *(uint64_t*)0x7fff001feec8 = v14671;

    // 0x140adfc67: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v14185;

    // 0x140adfd07: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t423;
    *(uint8_t*)0x7fff001fef36 = t424;
    *(uint8_t*)0x7fff001fef35 = t425;
    *(uint8_t*)0x7fff001fef34 = t426;
    *(uint8_t*)0x7fff001fef33 = t427;
    *(uint8_t*)0x7fff001fef32 = t428;
    *(uint8_t*)0x7fff001fef31 = t429;
    *(uint64_t*)0x7fff001fef30 = v14907;

    // 0x140adfd62: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v14997;

    // 0x140adfd88: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v15034;

    // 0x140adfdc7: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v15096;

    // 0x140adff00: mov qword ptr [r12 + 0x128], rbx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15235;

    // 0x140adff16: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v15448;

    // 0x140adff1e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v15440;

    // 0x140adffbf: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v15633;

    // 0x140ae0097: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0x5e;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x89;
    *(uint8_t*)0x7fff001fefdb = 0xea;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15888;

    // 0x14046222f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x140462234;

    // 0x14046223c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x140462240;

    // 0x333b49f7a254e926: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t458;
    *(uint8_t*)0x333b49f7a254e926 = t458;

    // 0x333b49f7a254e928: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t459;
    *(uint8_t*)0x333b49f7a254e926 = t459;

    // 0x333b49f7a254e92a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t460;
    *(uint8_t*)0x333b49f7a254e926 = t460;

    // 0x333b49f7a254e92c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t461;
    *(uint8_t*)0x333b49f7a254e926 = t461;

    // 0x333b49f7a254e92e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t462;
    *(uint8_t*)0x333b49f7a254e926 = t462;

    // 0x333b49f7a254e930: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t463;
    *(uint8_t*)0x333b49f7a254e926 = t463;

    // 0x333b49f7a254e932: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t464;
    *(uint8_t*)0x333b49f7a254e926 = t464;

    // 0x333b49f7a254e934: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t465;
    *(uint8_t*)0x333b49f7a254e926 = t465;

    // 0x333b49f7a254e936: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t466;
    *(uint8_t*)0x333b49f7a254e926 = t466;

    // 0x333b49f7a254e938: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t467;
    *(uint8_t*)0x333b49f7a254e926 = t467;

    // 0x333b49f7a254e93a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t468;
    *(uint8_t*)0x333b49f7a254e926 = t468;

    // 0x333b49f7a254e93c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t469;
    *(uint8_t*)0x333b49f7a254e926 = t469;

    // 0x333b49f7a254e93e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t470;
    *(uint8_t*)0x333b49f7a254e926 = t470;

    // 0x333b49f7a254e940: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t471;
    *(uint8_t*)0x333b49f7a254e926 = t471;

    // 0x333b49f7a254e942: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t472;
    *(uint8_t*)0x333b49f7a254e926 = t472;

    // 0x333b49f7a254e944: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t473;
    *(uint8_t*)0x333b49f7a254e926 = t473;

    // 0x333b49f7a254e946: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t474;
    *(uint8_t*)0x333b49f7a254e926 = t474;

    // 0x333b49f7a254e948: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t475;
    *(uint8_t*)0x333b49f7a254e926 = t475;

    // 0x333b49f7a254e94a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t476;
    *(uint8_t*)0x333b49f7a254e926 = t476;

    // 0x333b49f7a254e94c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t477;
    *(uint8_t*)0x333b49f7a254e926 = t477;

    // 0x333b49f7a254e94e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t478;
    *(uint8_t*)0x333b49f7a254e926 = t478;

    // 0x333b49f7a254e950: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t479;
    *(uint8_t*)0x333b49f7a254e926 = t479;

    // 0x333b49f7a254e952: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t480;
    *(uint8_t*)0x333b49f7a254e926 = t480;

    // 0x333b49f7a254e954: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t481;
    *(uint8_t*)0x333b49f7a254e926 = t481;

    // 0x333b49f7a254e956: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t482;
    *(uint8_t*)0x333b49f7a254e926 = t482;

    // 0x333b49f7a254e958: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t483;
    *(uint8_t*)0x333b49f7a254e926 = t483;

    // 0x333b49f7a254e95a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t484;
    *(uint8_t*)0x333b49f7a254e926 = t484;

    // 0x333b49f7a254e95c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t485;
    *(uint8_t*)0x333b49f7a254e926 = t485;

    // 0x333b49f7a254e95e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t486;
    *(uint8_t*)0x333b49f7a254e926 = t486;

    // 0x333b49f7a254e960: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t487;
    *(uint8_t*)0x333b49f7a254e926 = t487;

    // 0x333b49f7a254e962: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t488;
    *(uint8_t*)0x333b49f7a254e926 = t488;

    // 0x333b49f7a254e964: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t489;
    *(uint8_t*)0x333b49f7a254e926 = t489;

    // 0x333b49f7a254e966: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t490;
    *(uint8_t*)0x333b49f7a254e926 = t490;

    // 0x333b49f7a254e968: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t491;
    *(uint8_t*)0x333b49f7a254e926 = t491;

    // 0x333b49f7a254e96a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t492;
    *(uint8_t*)0x333b49f7a254e926 = t492;

    // 0x333b49f7a254e96c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t493;
    *(uint8_t*)0x333b49f7a254e926 = t493;

    // 0x333b49f7a254e96e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t494;
    *(uint8_t*)0x333b49f7a254e926 = t494;

    // 0x333b49f7a254e970: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t495;
    *(uint8_t*)0x333b49f7a254e926 = t495;

    // 0x333b49f7a254e972: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t496;
    *(uint8_t*)0x333b49f7a254e926 = t496;

    // 0x333b49f7a254e974: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t497;
    *(uint8_t*)0x333b49f7a254e926 = t497;

    // 0x333b49f7a254e976: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t498;
    *(uint8_t*)0x333b49f7a254e926 = t498;
```
