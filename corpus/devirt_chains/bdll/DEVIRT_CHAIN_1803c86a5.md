# Devirtualized pseudocode — chain bdll_1803c86a5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c86a5` |
| seed | `0x52555017bcaf4bb1` |
| insns_emulated | `1056` |
| expected_insns | `631` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 2155 |
| stmts after lifting | 2998 |
| constant-only writes before fold | 1831 |
| constant-only writes after fold  | 1831 |
| byte-stores coalesced | 218 |
| stmts killed by DCE | 1085 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feda0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2839 + v2833)
    t2 = (v2856 - v2846)
    t3 = (v2866 + v2858)
    t4 = concat(extract<63:8>(v2059), 0x0)
    t5 = (v2940 + v2846)
    t6 = (v3142 ^ v3140)
    t7 = (v3144 * v3140)
    t8 = (v3155 >> 0x3c)
    t9 = (v3164 >> 0x20)
   t10 = (v3166 >> (zext<64>(extract<7:0>(v3157)) & 0x3f))
   t11 = (v2831 ^ v3180)
   t12 = (v3184 * v3180)
   t13 = (v3195 >> 0x3c)
   t14 = (v3204 >> 0x20)
   t15 = (v3206 >> (zext<64>(extract<7:0>(v3197)) & 0x3f))
   t16 = (v3173 ^ v3151)
   t17 = (v3220 * v3140)
   t18 = (v3213 ^ v3191)
   t19 = (v3231 * v3180)
   t20 = (v3227 ^ v3238)
   t21 = (v3249 + v3242)
   t22 = (v3261 ^ v3259)
   t23 = (v3263 * v3259)
   t24 = (v3274 >> 0x3c)
   t25 = (v3283 >> 0x20)
   t26 = (v3285 >> (zext<64>(extract<7:0>(v3276)) & 0x3f))
   t27 = (v3292 ^ v3270)
   t28 = (v3299 * v3259)
   t29 = (v3306 ^ v3238)
   t30 = (v3317 ^ v3310)
   t31 = (v3328 ^ v3326)
   t32 = (v3341 * v3326)
   t33 = (v3352 >> 0x3c)
   t34 = (v3361 >> 0x20)
   t35 = (v3363 >> (zext<64>(extract<7:0>(v3354)) & 0x3f))
   t36 = (v3370 ^ v3348)
   t37 = (v3377 * v3326)
   t38 = (v3384 ^ v3238)
   t39 = (v3395 ^ v3388)
   t40 = (v3397 | v3319)
   t41 = concat(0x0, ((v3416 == 1) ? 0x1 : 0x0))
   t42 = (v3422 ^ v3420)
   t43 = (v3424 * v3420)
   t44 = (v3435 >> 0x3c)
   t45 = (v3444 >> 0x20)
   t46 = (v3446 >> (zext<64>(extract<7:0>(v3437)) & 0x3f))
   t47 = (v3453 ^ v3431)
   t48 = (v3460 * v3420)
   t49 = (v3467 ^ v3238)
   t50 = concat(0x0, ((v3493 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3497)
   t52 = (v3498 * v3251)
   t53 = (v3530 ^ v3528)
   t54 = (v3532 * v3528)
   t55 = (v3543 >> 0x3c)
   t56 = (v3552 >> 0x20)
   t57 = (v3554 >> (zext<64>(extract<7:0>(v3545)) & 0x3f))
   t58 = (v3561 ^ v3539)
   t59 = (v3568 * v3528)
   t60 = (v3581 ^ v3579)
   t61 = (v3583 * v3579)
   t62 = (v3594 >> 0x3c)
   t63 = (v3603 >> 0x20)
   t64 = (v3605 >> (zext<64>(extract<7:0>(v3596)) & 0x3f))
   t65 = (v3612 ^ v3590)
   t66 = (v3619 * v3579)
   t67 = (v3626 ^ v3575)
   t68 = (v3637 ^ v3630)
   t69 = (v3648 ^ v3646)
   t70 = (v3650 * v3646)
   t71 = (v3661 >> 0x3c)
   t72 = (v3670 >> 0x20)
   t73 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t74 = (v3679 ^ v3657)
   t75 = (v3686 * v3646)
   t76 = (v3693 ^ v3575)
   t77 = (v3704 ^ v3697)
   t78 = (v3733 - v3505)
   t79 = (v3505 + v2792)
   t80 = -(v3746)
   t81 = (v3748 + 0x23e9)
   t82 = (v3706 | v3639)
   t83 = concat(extract<63:8>(v3505), ((v3818 == 1) ? 0x1 : 0x0))
   t84 = (v3835 ^ v3822)
   t85 = (v3837 * v3822)
   t86 = (v3848 >> 0x3c)
   t87 = (v3857 >> 0x20)
   t88 = (v3859 >> (zext<64>(extract<7:0>(v3850)) & 0x3f))
   t89 = (v3866 ^ v3844)
   t90 = (v3873 * v3822)
   t91 = concat(0x0, (0x1 & ((v3818 == 1) ? 0x1 : 0x0)))
   t92 = (v3880 ^ v3575)
   t93 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t94 = (v3921 ^ v3919)
   t95 = (v3923 * v3919)
   t96 = (v3934 >> 0x3c)
   t97 = (v3943 >> 0x20)
   t98 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t99 = zext<?>(v3960)
  t100 = zext<?>(v3963)
  t101 = (v3952 ^ v3930)
  t102 = (v3982 * v3919)
  t103 = (v3989 ^ v3575)
  t104 = (v3769 - v3800)
  t105 = (v4206 + v4040)
  t106 = (v4208 + v4198)
  t107 = (v4216 * v3964)
  t108 = (v4198 - v4224)
  t109 = (v4258 + v4250)
  t110 = (v4446 + v4250)
  t111 = (v4469 + v4461)
  t112 = (v4546 + v4498)
  t113 = (v4250 + v4888)
  t114 = (v4927 + v4919)
  t115 = (v4937 + v3756)
  t116 = (v4939 + v4224)
  t117 = (v4963 + v4988)
  t118 = (v5021 - v5028)
  t119 = (v5038 + v5030)
  t120 = (v5050 | v5052)
  t121 = (v5040 * v5054)
  t122 = -(v5028)
  t123 = (v5065 - v5061)
  t124 = (v5156 + v5087)
  t125 = (v5168 * v5048)
  t126 = (v5152 - v5176)
  t127 = (v5199 + v5191)
  t128 = (v5223 + v5215)
  t129 = -(v5087)
  t130 = (v5310 - v5308)
  t131 = (v5312 * v5054)
  t132 = (v5097 - v5308)
  t133 = (v5324 - v5320)
  t134 = (v5342 + v5334)
  t135 = (v5332 + v5356)
  t136 = -(v5356)
  t137 = (v5403 * v5405)
  t138 = (v5425 - v5421)
  t139 = (v5478 * v5486)
  t140 = (v5488 + v5476)
  t141 = (v5500 - v5492)
  t142 = (v5510 + v5502)
  t143 = (v5532 - v5524)
  t144 = (v5542 + v5524)
  t145 = (v5575 + v4033)
  t146 = (v5587 - v5585)
  t147 = (v5577 + v5589)
  t148 = (v5597 * v5486)
  t149 = (v5589 + v4888)
  t150 = (v5609 - v5605)
  t151 = (v5625 + v5617)
  t152 = (v5635 + v5585)
  t153 = (v5637 + v5605)
  t154 = (v5653 + v5645)
  t155 = (v5694 + v5686)
  t156 = (v5696 + 0x39584)
  t157 = (v5716 + v5724)
  t158 = (v5738 + v5176)
  t159 = (v5786 + v5778)
  t160 = (v5788 + v4998)
  t161 = zext<?>(v6610)
  t162 = zext<?>(v6725)
  t163 = zext<?>(v6878)
  t164 = zext<?>(v6955)
  t165 = zext<?>(v7032)
  t166 = zext<?>(v7071)
  t167 = zext<?>(v7148)
  t168 = zext<?>(v7263)
  t169 = zext<?>(v7340)
  t170 = zext<?>(v7493)
  t171 = (v7782 ^ v7591)
  t172 = (v8079 * v8077)
  t173 = (v8085 >> 0x20)
  t174 = (v8094 >> 0x3c)
  t175 = (v8087 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t176 = (v8103 ^ v8081)
  t177 = (v8110 * v8077)
  t178 = (v8117 ^ v8075)
  t179 = (v8128 * v8121)
  t180 = -(v8130)
  t181 = (v8146 * v8121)
  t182 = -(v8148)
  t183 = (v8164 * v8121)
  t184 = -(v8166)
  t185 = (v8182 * v8121)
  t186 = -(v8184)
  t187 = (v8200 * v8121)
  t188 = (v8206 ^ v8075)
  t189 = (v8208 ^ v8202)
  t190 = (v8222 * v8121)
  t191 = (v8228 - v8224)
  t192 = (v8292 * v8290)
  t193 = (v8298 >> 0x20)
  t194 = (v8307 >> 0x3c)
  t195 = (v8300 >> (zext<64>(extract<7:0>(v8309)) & 0x3f))
  t196 = (v8316 ^ v8294)
  t197 = (v8323 * v8290)
  t198 = (v8330 ^ v8215)
  t199 = (v8341 * v8334)
  t200 = (v8347 ^ v8343)
  t201 = (v8356 * v8334)
  t202 = (v8362 ^ v8358)
  t203 = (v8371 * v8334)
  t204 = (v8377 ^ v8373)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2247)
  t262 = extract<55:48>(v2247)
  t263 = extract<47:40>(v2247)
  t264 = extract<39:32>(v2247)
  t265 = extract<31:24>(v2247)
  t266 = extract<23:16>(v2247)
  t267 = extract<15:8>(v2247)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2818)
  t290 = extract<55:48>(v2818)
  t291 = extract<47:40>(v2818)
  t292 = extract<39:32>(v2818)
  t293 = extract<31:24>(v2818)
  t294 = extract<23:16>(v2818)
  t295 = extract<15:8>(v2818)
  t296 = extract<63:56>(v2952)
  t297 = extract<55:48>(v2952)
  t298 = extract<47:40>(v2952)
  t299 = extract<39:32>(v2952)
  t300 = extract<31:24>(v2952)
  t301 = extract<23:16>(v2952)
  t302 = extract<15:8>(v2952)
  t303 = extract<63:56>(v3182)
  t304 = extract<55:48>(v3182)
  t305 = extract<47:40>(v3182)
  t306 = extract<39:32>(v3182)
  t307 = extract<31:24>(v3182)
  t308 = extract<23:16>(v3182)
  t309 = extract<15:8>(v3182)
  t310 = (v3471 - v3478)
  t311 = (extract<31:0>(v3495) & extract<31:0>(v3418))
  t312 = extract<63:56>(v3756)
  t313 = extract<55:48>(v3756)
  t314 = extract<47:40>(v3756)
  t315 = extract<39:32>(v3756)
  t316 = extract<31:24>(v3756)
  t317 = extract<23:16>(v3756)
  t318 = extract<15:8>(v3756)
  t319 = extract<63:56>(v3769)
  t320 = extract<55:48>(v3769)
  t321 = extract<47:40>(v3769)
  t322 = extract<39:32>(v3769)
  t323 = extract<31:24>(v3769)
  t324 = extract<23:16>(v3769)
  t325 = extract<15:8>(v3769)
  t326 = extract<63:56>(v3796)
  t327 = extract<55:48>(v3796)
  t328 = extract<47:40>(v3796)
  t329 = extract<39:32>(v3796)
  t330 = extract<31:24>(v3796)
  t331 = extract<23:16>(v3796)
  t332 = extract<15:8>(v3796)
  t333 = extract<63:56>(v2833)
  t334 = extract<55:48>(v2833)
  t335 = extract<47:40>(v2833)
  t336 = extract<39:32>(v2833)
  t337 = extract<31:24>(v2833)
  t338 = extract<23:16>(v2833)
  t339 = extract<15:8>(v2833)
  t340 = (v3891 - v3898)
  t341 = (0x1 & ((v3818 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v3959)
  t343 = (extract<31:0>(v3917) & v3960)
  t344 = extract<63:56>(v3964)
  t345 = extract<55:48>(v3964)
  t346 = extract<47:40>(v3964)
  t347 = extract<39:32>(v3964)
  t348 = extract<31:24>(v3963)
  t349 = extract<23:16>(v3963)
  t350 = extract<15:8>(v3963)
  t351 = extract<63:56>(v4033)
  t352 = extract<55:48>(v4033)
  t353 = extract<47:40>(v4033)
  t354 = extract<39:32>(v4033)
  t355 = extract<31:24>(v4033)
  t356 = extract<23:16>(v4033)
  t357 = extract<15:8>(v4033)
  t358 = extract<63:56>(v4998)
  t359 = extract<55:48>(v4998)
  t360 = extract<47:40>(v4998)
  t361 = extract<39:32>(v4998)
  t362 = extract<31:24>(v4998)
  t363 = extract<23:16>(v4998)
  t364 = extract<15:8>(v4998)
  t365 = extract<63:56>(v5176)
  t366 = extract<55:48>(v5176)
  t367 = extract<47:40>(v5176)
  t368 = extract<39:32>(v5176)
  t369 = extract<31:24>(v5176)
  t370 = extract<23:16>(v5176)
  t371 = extract<15:8>(v5176)
  t372 = extract<63:56>(v5284)
  t373 = extract<55:48>(v5284)
  t374 = extract<47:40>(v5284)
  t375 = extract<39:32>(v5284)
  t376 = extract<31:24>(v5284)
  t377 = extract<23:16>(v5284)
  t378 = extract<15:8>(v5284)
  t379 = extract<63:56>(v5274)
  t380 = extract<55:48>(v5274)
  t381 = extract<47:40>(v5274)
  t382 = extract<39:32>(v5274)
  t383 = extract<31:24>(v5274)
  t384 = extract<23:16>(v5274)
  t385 = extract<15:8>(v5274)
  t386 = extract<63:56>(v5384)
  t387 = extract<55:48>(v5384)
  t388 = extract<47:40>(v5384)
  t389 = extract<39:32>(v5384)
  t390 = extract<31:24>(v5384)
  t391 = extract<23:16>(v5384)
  t392 = extract<15:8>(v5384)
  t393 = extract<63:56>(v5455)
  t394 = extract<55:48>(v5455)
  t395 = extract<47:40>(v5455)
  t396 = extract<39:32>(v5455)
  t397 = extract<31:24>(v5455)
  t398 = extract<23:16>(v5455)
  t399 = extract<15:8>(v5455)
  t400 = extract<63:56>(v5556)
  t401 = extract<55:48>(v5556)
  t402 = extract<47:40>(v5556)
  t403 = extract<39:32>(v5556)
  t404 = extract<31:24>(v5556)
  t405 = extract<23:16>(v5556)
  t406 = extract<15:8>(v5556)
  t407 = extract<63:56>(v5667)
  t408 = extract<55:48>(v5667)
  t409 = extract<47:40>(v5667)
  t410 = extract<39:32>(v5667)
  t411 = extract<31:24>(v5667)
  t412 = extract<23:16>(v5667)
  t413 = extract<15:8>(v5667)
  t414 = extract<63:56>(v5830)
  t415 = extract<55:48>(v5830)
  t416 = extract<47:40>(v5830)
  t417 = extract<39:32>(v5830)
  t418 = extract<31:24>(v5830)
  t419 = extract<23:16>(v5830)
  t420 = extract<15:8>(v5830)
  t421 = extract<63:56>(v5836)
  t422 = extract<55:48>(v5836)
  t423 = extract<47:40>(v5836)
  t424 = extract<39:32>(v5836)
  t425 = extract<31:24>(v5836)
  t426 = extract<23:16>(v5836)
  t427 = extract<15:8>(v5836)
  t428 = extract<63:56>(v5864)
  t429 = extract<55:48>(v5864)
  t430 = extract<47:40>(v5864)
  t431 = extract<39:32>(v5864)
  t432 = extract<31:24>(v5864)
  t433 = extract<23:16>(v5864)
  t434 = extract<15:8>(v5864)
  t435 = extract<63:56>(v5844)
  t436 = extract<55:48>(v5844)
  t437 = extract<47:40>(v5844)
  t438 = extract<39:32>(v5844)
  t439 = extract<31:24>(v5844)
  t440 = extract<23:16>(v5844)
  t441 = extract<15:8>(v5844)
  t442 = extract<63:56>(v5846)
  t443 = extract<55:48>(v5846)
  t444 = extract<47:40>(v5846)
  t445 = extract<39:32>(v5846)
  t446 = extract<31:24>(v5846)
  t447 = extract<23:16>(v5846)
  t448 = extract<15:8>(v5846)
  t449 = extract<63:56>(v5852)
  t450 = extract<55:48>(v5852)
  t451 = extract<47:40>(v5852)
  t452 = extract<39:32>(v5852)
  t453 = extract<31:24>(v5852)
  t454 = extract<23:16>(v5852)
  t455 = extract<15:8>(v5852)
  t456 = extract<63:56>(v5856)
  t457 = extract<55:48>(v5856)
  t458 = extract<47:40>(v5856)
  t459 = extract<39:32>(v5856)
  t460 = extract<31:24>(v5856)
  t461 = extract<23:16>(v5856)
  t462 = extract<15:8>(v5856)
  t463 = extract<63:56>(v5858)
  t464 = extract<55:48>(v5858)
  t465 = extract<47:40>(v5858)
  t466 = extract<39:32>(v5858)
  t467 = extract<31:24>(v5858)
  t468 = extract<23:16>(v5858)
  t469 = extract<15:8>(v5858)
  t470 = extract<63:56>(v6096)
  t471 = extract<55:48>(v6096)
  t472 = extract<47:40>(v6096)
  t473 = extract<39:32>(v6096)
  t474 = extract<31:24>(v6096)
  t475 = extract<23:16>(v6096)
  t476 = extract<15:8>(v6096)
  t477 = extract<63:56>(v5872)
  t478 = extract<55:48>(v5872)
  t479 = extract<47:40>(v5872)
  t480 = extract<39:32>(v5872)
  t481 = extract<31:24>(v5872)
  t482 = extract<23:16>(v5872)
  t483 = extract<15:8>(v5872)
  t484 = extract<63:56>(v5876)
  t485 = extract<55:48>(v5876)
  t486 = extract<47:40>(v5876)
  t487 = extract<39:32>(v5876)
  t488 = extract<31:24>(v5876)
  t489 = extract<23:16>(v5876)
  t490 = extract<15:8>(v5876)
  t491 = extract<63:56>(v5886)
  t492 = extract<55:48>(v5886)
  t493 = extract<47:40>(v5886)
  t494 = extract<39:32>(v5886)
  t495 = extract<31:24>(v5886)
  t496 = extract<23:16>(v5886)
  t497 = extract<15:8>(v5886)
  t498 = concat(v5962, v5963, v5964, v5965, v5966, v5967, v5968, v5969, v5924, v5925, v5926, v5927, v5928, v5929, v5930, v5931)
  t499 = concat(v6033, v6034, v6035, v6036, v6037, v6038, v6039, v6040, v6014, v6015, v6016, v6017, v6018, v6019, v6020, v6021)
  t500 = concat(v6154, v6155, v6156, v6157, v6158, v6159, v6160, v6161, v6143, v6144, v6145, v6146, v6147, v6148, v6149, v6150)
  t501 = concat(v6195, v6196, v6197, v6198, v6199, v6200, v6201, v6202, v6176, v6177, v6178, v6179, v6180, v6181, v6182, v6183)
  t502 = concat(v6250, v6251, v6252, v6253, v6254, v6255, v6256, v6257, v6225, v6226, v6227, v6228, v6229, v6230, v6231, v6232)
  t503 = concat(v6283, v6284, v6285, v6286, v6287, v6288, v6289, v6290, v6264, v6265, v6266, v6267, v6268, v6269, v6270, v6271)
  t504 = concat(v6313, v6314, v6315, v6316, v6317, v6318, v6319, v6320, v6294, v6295, v6296, v6297, v6298, v6299, v6300, v6301)
  t505 = concat(v6373, v6374, v6375, v6376, v6377, v6378, v6379, v6380, v6354, v6355, v6356, v6357, v6358, v6359, v6360, v6361)
  t506 = concat(v6422, v6423, v6424, v6425, v6426, v6427, v6428, v6429, v6403, v6404, v6405, v6406, v6407, v6408, v6409, v6410)
  t507 = concat(v6501, v6502, v6503, v6504, v6505, v6506, v6507, v6508, v6482, v6483, v6484, v6485, v6486, v6487, v6488, v6489)
  t508 = extract<63:56>(v7595)
  t509 = extract<55:48>(v7595)
  t510 = extract<47:40>(v7595)
  t511 = extract<39:32>(v7595)
  t512 = extract<31:24>(v7595)
  t513 = extract<23:16>(v7595)
  t514 = extract<15:8>(v7595)
  t515 = extract<63:56>(v7597)
  t516 = extract<55:48>(v7597)
  t517 = extract<47:40>(v7597)
  t518 = extract<39:32>(v7597)
  t519 = extract<31:24>(v7597)
  t520 = extract<23:16>(v7597)
  t521 = extract<15:8>(v7597)
  t522 = extract<63:56>(v7607)
  t523 = extract<55:48>(v7607)
  t524 = extract<47:40>(v7607)
  t525 = extract<39:32>(v7607)
  t526 = extract<31:24>(v7607)
  t527 = extract<23:16>(v7607)
  t528 = extract<15:8>(v7607)
  t529 = extract<63:56>(v7605)
  t530 = extract<55:48>(v7605)
  t531 = extract<47:40>(v7605)
  t532 = extract<39:32>(v7605)
  t533 = extract<31:24>(v7605)
  t534 = extract<23:16>(v7605)
  t535 = extract<15:8>(v7605)
  t536 = extract<63:56>(v7589)
  t537 = extract<55:48>(v7589)
  t538 = extract<47:40>(v7589)
  t539 = extract<39:32>(v7589)
  t540 = extract<31:24>(v7589)
  t541 = extract<23:16>(v7589)
  t542 = extract<15:8>(v7589)
  t543 = extract<63:56>(v7611)
  t544 = extract<55:48>(v7611)
  t545 = extract<47:40>(v7611)
  t546 = extract<39:32>(v7611)
  t547 = extract<31:24>(v7611)
  t548 = extract<23:16>(v7611)
  t549 = extract<15:8>(v7611)
  t550 = extract<63:56>(v7601)
  t551 = extract<55:48>(v7601)
  t552 = extract<47:40>(v7601)
  t553 = extract<39:32>(v7601)
  t554 = extract<31:24>(v7601)
  t555 = extract<23:16>(v7601)
  t556 = extract<15:8>(v7601)
  t557 = extract<63:56>(v7784)
  t558 = extract<55:48>(v7784)
  t559 = extract<47:40>(v7784)
  t560 = extract<39:32>(v7784)
  t561 = extract<31:24>(v7784)
  t562 = extract<23:16>(v7784)
  t563 = extract<15:8>(v7784)
  t564 = extract<63:56>(v7593)
  t565 = extract<55:48>(v7593)
  t566 = extract<47:40>(v7593)
  t567 = extract<39:32>(v7593)
  t568 = extract<31:24>(v7593)
  t569 = extract<23:16>(v7593)
  t570 = extract<15:8>(v7593)
  t571 = extract<63:56>(v7591)
  t572 = extract<55:48>(v7591)
  t573 = extract<47:40>(v7591)
  t574 = extract<39:32>(v7591)
  t575 = extract<31:24>(v7591)
  t576 = extract<23:16>(v7591)
  t577 = extract<15:8>(v7591)
  t578 = extract<63:56>(v7937)
  t579 = extract<55:48>(v7937)
  t580 = extract<47:40>(v7937)
  t581 = extract<39:32>(v7937)
  t582 = extract<31:24>(v7937)
  t583 = extract<23:16>(v7937)
  t584 = extract<15:8>(v7937)
  t585 = extract<63:56>(v7941)
  t586 = extract<55:48>(v7941)
  t587 = extract<47:40>(v7941)
  t588 = extract<39:32>(v7941)
  t589 = extract<31:24>(v7941)
  t590 = extract<23:16>(v7941)
  t591 = extract<15:8>(v7941)
  t592 = extract<63:56>(v7949)
  t593 = extract<55:48>(v7949)
  t594 = extract<47:40>(v7949)
  t595 = extract<39:32>(v7949)
  t596 = extract<31:24>(v7949)
  t597 = extract<23:16>(v7949)
  t598 = extract<15:8>(v7949)
  t599 = extract<63:56>(v8075)
  t600 = extract<55:48>(v8075)
  t601 = extract<47:40>(v8075)
  t602 = extract<39:32>(v8075)
  t603 = extract<31:24>(v8075)
  t604 = extract<23:16>(v8075)
  t605 = extract<15:8>(v8075)
  t606 = (v8364 & v8349)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a4ff0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cda845: mov rbp, rsp
    rbp = v2770;

    // 0x180cda84f: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x180cda85a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180cda866: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180cda872: mov r9, qword ptr [r12 + 0x80]
    r9 = v2049;

    // 0x180cda87a: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x180cda882: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180cda897: add rcx, r11
    rcx = t1;

    // 0x180cda8a1: mov rax, rbx
    rax = v2854;

    // 0x180cda8a4: sub rax, rcx
    rax = t2;

    // 0x180cda8b1: add rdx, rax
    rdx = t3;

    // 0x180cda8c1: seta dil
    rdi = t4;

    // 0x180cda8f9: imul rdx, rax
    rdx = v2868;

    // 0x180cda8fd: add rdx, rcx
    rdx = t5;

    // 0x180cda900: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180cda90f: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180cda92e: mov rdx, rsi
    rdx = v2969;

    // 0x180cda931: mov r8, rsi
    r8 = v2969;

    // 0x180cda94a: mov rdi, rdx
    rdi = v3019;

    // 0x180cda951: or rcx, rdi
    rcx = v2973;

    // 0x180cda954: mov rdi, r8
    rdi = v2982;

    // 0x180cda97f: or rdx, r8
    rdx = v3085;

    // 0x180cda989: imul rbx, rax
    rbx = v3117;

    // 0x180cda99b: mov rdi, r9
    rdi = v2831;

    // 0x180cda99e: xor rdi, rdx
    rdi = t6;

    // 0x180cda9a1: imul rdi, rdx
    rdi = t7;

    // 0x180cda9a5: mov rcx, rdi
    rcx = v3151;

    // 0x180cda9a8: shr rcx, 0x3c
    rcx = t8;

    // 0x180cda9ac: mov rsi, rdi
    rsi = v3151;

    // 0x180cda9af: shr rsi, 0x20
    rsi = t9;

    // 0x180cda9b3: shr rsi, cl
    rsi = t10;

    // 0x180cda9c0: mov rbx, r9
    rbx = v2831;

    // 0x180cda9c3: xor r9, r8
    r9 = t11;

    // 0x180cda9c6: imul r9, r8
    r9 = t12;

    // 0x180cda9ca: mov rcx, r9
    rcx = v3191;

    // 0x180cda9cd: shr rcx, 0x3c
    rcx = t13;

    // 0x180cda9d1: mov rax, r9
    rax = v3191;

    // 0x180cda9d4: shr rax, 0x20
    rax = t14;

    // 0x180cda9d8: shr rax, cl
    rax = t15;

    // 0x180cda9db: xor rsi, rdi
    rsi = t16;

    // 0x180cda9de: imul rsi, rdx
    rsi = t17;

    // 0x180cda9e2: xor rax, r9
    rax = t18;

    // 0x180cda9e5: imul rax, r8
    rax = t19;

    // 0x180cda9e9: xor rsi, rax
    rsi = t20;

    // 0x180cda9f6: add rdx, rsi
    rdx = t21;

    // 0x180cdaa03: mov rdi, rbx
    rdi = v3182;

    // 0x180cdaa06: xor rdi, rsi
    rdi = t22;

    // 0x180cdaa09: imul rdi, rsi
    rdi = t23;

    // 0x180cdaa0d: mov rcx, rdi
    rcx = v3270;

    // 0x180cdaa10: shr rcx, 0x3c
    rcx = t24;

    // 0x180cdaa14: mov r8, rdi
    r8 = v3270;

    // 0x180cdaa17: shr r8, 0x20
    r8 = t25;

    // 0x180cdaa1b: shr r8, cl
    r8 = t26;

    // 0x180cdaa1e: xor r8, rdi
    r8 = t27;

    // 0x180cdaa21: imul r8, rsi
    r8 = t28;

    // 0x180cdaa25: xor r8, rax
    r8 = t29;

    // 0x180cdaa32: xor rdi, r8
    rdi = t30;

    // 0x180cdaa3f: mov r8, rbx
    r8 = v3182;

    // 0x180cdaa49: xor r8, rsi
    r8 = t31;

    // 0x180cdaa4c: imul r8, rsi
    r8 = t32;

    // 0x180cdaa50: mov rcx, r8
    rcx = v3348;

    // 0x180cdaa53: shr rcx, 0x3c
    rcx = t33;

    // 0x180cdaa57: mov r9, r8
    r9 = v3348;

    // 0x180cdaa5a: shr r9, 0x20
    r9 = t34;

    // 0x180cdaa5e: shr r9, cl
    r9 = t35;

    // 0x180cdaa61: xor r9, r8
    r9 = t36;

    // 0x180cdaa64: imul r9, rsi
    r9 = t37;

    // 0x180cdaa68: xor r9, rax
    r9 = t38;

    // 0x180cdaa75: xor rcx, r9
    rcx = t39;

    // 0x180cdaa7a: or rcx, rdi
    rcx = t40;

    // 0x180cdaa7d: sete sil
    rsi = t41;

    // 0x180cdaa8b: mov r8, rbx
    r8 = v3182;

    // 0x180cdaa8e: xor r8, rdi
    r8 = t42;

    // 0x180cdaa91: imul r8, rdi
    r8 = t43;

    // 0x180cdaa95: mov rcx, r8
    rcx = v3431;

    // 0x180cdaa98: shr rcx, 0x3c
    rcx = t44;

    // 0x180cdaa9c: mov r9, r8
    r9 = v3431;

    // 0x180cdaa9f: shr r9, 0x20
    r9 = t45;

    // 0x180cdaaa3: shr r9, cl
    r9 = t46;

    // 0x180cdaaa6: xor r9, r8
    r9 = t47;

    // 0x180cdaaa9: imul r9, rdi
    r9 = t48;

    // 0x180cdaaad: xor r9, rax
    r9 = t49;

    // 0x180cdaabf: sete bl
    rbx = t50;

    // 0x180cdaac2: and ebx, esi
    rbx = t51;

    // 0x180cdaac4: imul rbx, rdx
    rbx = t52;

    // 0x180cdaae4: mov rdi, r11
    rdi = v2833;

    // 0x180cdaae7: xor rdi, rsi
    rdi = t53;

    // 0x180cdaaea: imul rdi, rsi
    rdi = t54;

    // 0x180cdaaee: mov rcx, rdi
    rcx = v3539;

    // 0x180cdaaf1: shr rcx, 0x3c
    rcx = t55;

    // 0x180cdaaf5: mov rax, rdi
    rax = v3539;

    // 0x180cdaaf8: shr rax, 0x20
    rax = t56;

    // 0x180cdaafc: shr rax, cl
    rax = t57;

    // 0x180cdaaff: xor rax, rdi
    rax = t58;

    // 0x180cdab02: imul rax, rsi
    rax = t59;

    // 0x180cdab10: mov rdi, r11
    rdi = v2833;

    // 0x180cdab13: xor rdi, rsi
    rdi = t60;

    // 0x180cdab16: imul rdi, rsi
    rdi = t61;

    // 0x180cdab1a: mov rcx, rdi
    rcx = v3590;

    // 0x180cdab1d: shr rcx, 0x3c
    rcx = t62;

    // 0x180cdab21: mov r8, rdi
    r8 = v3590;

    // 0x180cdab24: shr r8, 0x20
    r8 = t63;

    // 0x180cdab28: shr r8, cl
    r8 = t64;

    // 0x180cdab2b: xor r8, rdi
    r8 = t65;

    // 0x180cdab2e: imul r8, rsi
    r8 = t66;

    // 0x180cdab32: xor r8, rax
    r8 = t67;

    // 0x180cdab3f: xor rsi, r8
    rsi = t68;

    // 0x180cdab4c: mov r8, r11
    r8 = v2833;

    // 0x180cdab4f: xor r8, rdi
    r8 = t69;

    // 0x180cdab52: imul r8, rdi
    r8 = t70;

    // 0x180cdab56: mov rcx, r8
    rcx = v3657;

    // 0x180cdab59: shr rcx, 0x3c
    rcx = t71;

    // 0x180cdab5d: mov r9, r8
    r9 = v3657;

    // 0x180cdab60: shr r9, 0x20
    r9 = t72;

    // 0x180cdab64: shr r9, cl
    r9 = t73;

    // 0x180cdab67: xor r9, r8
    r9 = t74;

    // 0x180cdab6a: imul r9, rdi
    r9 = t75;

    // 0x180cdab6e: xor r9, rax
    r9 = t76;

    // 0x180cdab7b: xor rcx, r9
    rcx = t77;

    // 0x180cdab99: mov r14, rbx
    r14 = v3505;

    // 0x180cdab9c: sub r8, rbx
    r8 = t78;

    // 0x180cdab9f: lea rdi, [rbx + r10]
    rdi = t79;

    // 0x180cdaba7: neg r14
    r14 = t80;

    // 0x180cdabae: add r8, 0x23e9
    r8 = t81;

    // 0x180cdabb5: imul r8, r9
    r8 = v3788;

    // 0x180cdabb9: mov r9, r8
    r9 = v3796;

    // 0x180cdabc0: or rcx, rsi
    rcx = t82;

    // 0x180cdabc3: sete bl
    rbx = t83;

    // 0x180cdabd4: mov rdi, r11
    rdi = v2833;

    // 0x180cdabd7: xor rdi, rsi
    rdi = t84;

    // 0x180cdabda: imul rdi, rsi
    rdi = t85;

    // 0x180cdabde: mov rcx, rdi
    rcx = v3844;

    // 0x180cdabe1: shr rcx, 0x3c
    rcx = t86;

    // 0x180cdabe5: mov r8, rdi
    r8 = v3844;

    // 0x180cdabe8: shr r8, 0x20
    r8 = t87;

    // 0x180cdabec: shr r8, cl
    r8 = t88;

    // 0x180cdabef: xor r8, rdi
    r8 = t89;

    // 0x180cdabf2: imul r8, rsi
    r8 = t90;

    // 0x180cdabf6: and dl, bl
    rdx = t91;

    // 0x180cdabf8: xor r8, rax
    r8 = t92;

    // 0x180cdac0a: sete sil
    rsi = t93;

    // 0x180cdac0e: mov r10, rsi
    r10 = v3915;

    // 0x180cdac1b: mov rdi, r11
    rdi = v2833;

    // 0x180cdac1e: xor rdi, rsi
    rdi = t94;

    // 0x180cdac21: imul rdi, rsi
    rdi = t95;

    // 0x180cdac25: mov rcx, rdi
    rcx = v3930;

    // 0x180cdac28: shr rcx, 0x3c
    rcx = t96;

    // 0x180cdac2c: mov r8, rdi
    r8 = v3930;

    // 0x180cdac2f: shr r8, 0x20
    r8 = t97;

    // 0x180cdac33: shr r8, cl
    r8 = t98;

    // 0x180cdac36: movzx ecx, dl
    rcx = t99;

    // 0x180cdac39: and r10d, ecx
    r10 = t100;

    // 0x180cdac40: xor r8, rdi
    r8 = t101;

    // 0x180cdac43: imul r8, rsi
    r8 = t102;

    // 0x180cdac51: mov rdi, r15
    rdi = v2965;

    // 0x180cdac54: xor rdi, rsi
    rdi = v3993;

    // 0x180cdac5b: mov rcx, rdi
    rcx = v4004;

    // 0x180cdac62: mov rdx, rdi
    rdx = v4004;

    // 0x180cdac6c: xor r8, rax
    r8 = t103;

    // 0x180cdac6f: mov r11, r8
    r11 = v4033;

    // 0x180cdac87: mov rsi, r15
    rsi = v2965;

    // 0x180cdac8a: xor rsi, rax
    rsi = v4064;

    // 0x180cdac91: mov rcx, rsi
    rcx = v4075;

    // 0x180cdac98: mov rdi, rsi
    rdi = v4075;

    // 0x180cdacc3: mov rdi, r15
    rdi = v2965;

    // 0x180cdacc6: xor rdi, rsi
    rdi = v4131;

    // 0x180cdaccd: mov rcx, rdi
    rcx = v4142;

    // 0x180cdacd4: mov r8, rdi
    r8 = v4142;

    // 0x180cdacf5: sub r14, r9
    r14 = t104;

    // 0x180cdad02: add r9, r11
    r9 = t105;

    // 0x180cdad05: add r9, r14
    r9 = t106;

    // 0x180cdad08: imul r9, r10
    r9 = t107;

    // 0x180cdad1a: sub r14, r9
    r14 = t108;

    // 0x180cdad27: add r12, r14
    r12 = t109;

    // 0x180cdad45: mov rdi, r15
    rdi = v2965;

    // 0x180cdad48: xor rdi, rsi
    rdi = v4294;

    // 0x180cdad4f: mov rcx, rdi
    rcx = v4305;

    // 0x180cdad56: mov r10, rdi
    r10 = v4305;

    // 0x180cdad87: mov rdi, rcx
    rdi = v4375;

    // 0x180cdad98: mov rsi, r15
    rsi = v2965;

    // 0x180cdad9b: xor rsi, rax
    rsi = v4395;

    // 0x180cdada2: mov rcx, rsi
    rcx = v4406;

    // 0x180cdada9: mov r10, rsi
    r10 = v4406;

    // 0x180cdadbd: add r10, r14
    r10 = t110;

    // 0x180cdadc0: sub r10, r12
    r10 = v4453;

    // 0x180cdadcd: add r8, r10
    r8 = t111;

    // 0x180cdaddc: mov rax, r14
    rax = v4250;

    // 0x180cdaddf: sub rax, rcx
    rax = v4496;

    // 0x180cdadec: mov r11, r15
    r11 = v2965;

    // 0x180cdadef: xor r11, r10
    r11 = v4506;

    // 0x180cdadf6: mov rcx, r11
    rcx = v4517;

    // 0x180cdadfd: mov rdx, r11
    rdx = v4517;

    // 0x180cdae11: add rdi, rax
    rdi = t112;

    // 0x180cdae25: mov r11, r15
    r11 = v2965;

    // 0x180cdae28: xor r11, r10
    r11 = v4567;

    // 0x180cdae2f: mov rcx, r11
    rcx = v4578;

    // 0x180cdae36: mov rax, r11
    rax = v4578;

    // 0x180cdae61: mov r11, r15
    r11 = v2965;

    // 0x180cdae64: xor r11, rdx
    r11 = v4634;

    // 0x180cdae6b: mov rcx, r11
    rcx = v4645;

    // 0x180cdae72: mov rbx, r11
    rbx = v4645;

    // 0x180cdaeb8: mov r10, r15
    r10 = v2965;

    // 0x180cdaebb: xor r10, rdx
    r10 = v4738;

    // 0x180cdaec2: mov rcx, r10
    rcx = v4749;

    // 0x180cdaec9: mov r11, r10
    r11 = v4749;

    // 0x180cdaeef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3099;

    // 0x180cdaef3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3125;

    // 0x180cdaeff: mov r11, rsi
    r11 = v4826;

    // 0x180cdaf0c: xor r15, rsi
    r15 = v4830;

    // 0x180cdaf13: mov rcx, r15
    rcx = v4839;

    // 0x180cdaf1a: mov r13, r15
    r13 = v4839;

    // 0x180cdaf34: add r14, r13
    r14 = t113;

    // 0x180cdaf37: sub r14, r12
    r14 = v4895;

    // 0x180cdaf3a: sub r14, r8
    r14 = v4903;

    // 0x180cdaf3d: sub r14, rdi
    r14 = v4911;

    // 0x180cdaf4a: add rax, r14
    rax = t114;

    // 0x180cdaf4d: mov rcx, qword ptr [rbp - 8]
    rcx = v3796;

    // 0x180cdaf51: add rcx, qword ptr [rbp - 0x38]
    rcx = t115;

    // 0x180cdaf55: add rcx, r9
    rcx = t116;

    // 0x180cdaf58: add rcx, qword ptr [rbp - 0x48]
    rcx = v4947;

    // 0x180cdaf5c: add rcx, rdi
    rcx = v4955;

    // 0x180cdaf63: mov r12, r11
    r12 = v4870;

    // 0x180cdaf74: add rcx, rsi
    rcx = t117;

    // 0x180cdaf77: add rcx, rax
    rcx = v4990;

    // 0x180cdaf88: mov r8, qword ptr [rbp - 0x40]
    r8 = v2835;

    // 0x180cdaf8f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2818;

    // 0x180cdaf96: sub rax, r9
    rax = t118;

    // 0x180cdafa3: add rcx, rax
    rcx = t119;

    // 0x180cdafa6: mov r14, qword ptr [rbp - 0x30]
    r14 = v3964;

    // 0x180cdafaa: mov rsi, r14
    rsi = v5048;

    // 0x180cdafad: mov r10, qword ptr [rbp - 0x60]
    r10 = v3715;

    // 0x180cdafb1: or rsi, r10
    rsi = t120;

    // 0x180cdafb4: imul rcx, rsi
    rcx = t121;

    // 0x180cdafb8: sub rdx, r9
    rdx = t122;

    // 0x180cdafbb: sub rdx, rcx
    rdx = t123;

    // 0x180cdafbe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4268;

    // 0x180cdafc6: add rdx, rcx
    rdx = v5061;

    // 0x180cdafd6: mov rax, r8
    rax = v5019;

    // 0x180cdaff2: or rbx, qword ptr [rbp - 0x28]
    rbx = v2918;

    // 0x180cdb000: imul r8, r10
    r8 = v5144;

    // 0x180cdb00e: imul r10, rax
    r10 = v5150;

    // 0x180cdb012: mov rax, r9
    rax = v5028;

    // 0x180cdb015: add rax, rdx
    rax = t124;

    // 0x180cdb025: imul rcx, r14
    rcx = t125;

    // 0x180cdb02d: sub r10, rcx
    r10 = t126;

    // 0x180cdb03a: add r14, r10
    r14 = t127;

    // 0x180cdb03d: mov rcx, rdi
    rcx = v5081;

    // 0x180cdb044: sub r10, r14
    r10 = v5191;

    // 0x180cdb051: add rdi, r10
    rdi = t128;

    // 0x180cdb054: mov r15, qword ptr [rbp - 0x10]
    r15 = v4375;

    // 0x180cdb05c: mov r9, qword ptr [rbp - 0x58]
    r9 = v4712;

    // 0x180cdb060: or r15, r9
    r15 = v5239;

    // 0x180cdb063: or rbx, r15
    rbx = v5137;

    // 0x180cdb066: or r15, r12
    r15 = v4975;

    // 0x180cdb069: neg rdx
    rdx = t129;

    // 0x180cdb070: add rdx, rax
    rdx = v5158;

    // 0x180cdb073: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x180cdb07a: mov rax, qword ptr [rbp - 8]
    rax = v4998;

    // 0x180cdb087: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3182;

    // 0x180cdb08e: mov rax, qword ptr [rbp - 0x78]
    rax = v2833;

    // 0x180cdb092: sub rax, rdx
    rax = t130;

    // 0x180cdb095: imul rax, rsi
    rax = t131;

    // 0x180cdb099: sub r11, rdx
    r11 = t132;

    // 0x180cdb09c: mov rsi, rdx
    rsi = v5308;

    // 0x180cdb09f: sub r11, rax
    r11 = t133;

    // 0x180cdb0ac: add rdx, r11
    rdx = t134;

    // 0x180cdb0b3: add rdx, rax
    rdx = v5320;

    // 0x180cdb0b6: add rsi, rdx
    rsi = t135;

    // 0x180cdb0b9: neg rdx
    rdx = t136;

    // 0x180cdb0c0: add rdx, rsi
    rdx = v5364;

    // 0x180cdb0d5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2952;

    // 0x180cdb0dc: imul rdx, rsi
    rdx = t137;

    // 0x180cdb0e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v2969;

    // 0x180cdb0e7: sub rsi, rax
    rsi = v5405;

    // 0x180cdb0ea: imul rbx, rsi
    rbx = v5413;

    // 0x180cdb0ee: sub rdx, rax
    rdx = v5407;

    // 0x180cdb0f1: sub rdx, rbx
    rdx = t138;

    // 0x180cdb0f4: mov r15, qword ptr [rbp - 0x18]
    r15 = v4870;

    // 0x180cdb0fc: add rdx, rbx
    rdx = v5421;

    // 0x180cdb0ff: add rdx, rax
    rdx = v5447;

    // 0x180cdb114: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5108;

    // 0x180cdb11b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3964;

    // 0x180cdb11f: imul rdx, rbx
    rdx = t139;

    // 0x180cdb123: add rdx, rcx
    rdx = t140;

    // 0x180cdb126: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2792;

    // 0x180cdb12d: sub rsi, rdx
    rsi = t141;

    // 0x180cdb13a: add rcx, rsi
    rcx = t142;

    // 0x180cdb141: add rcx, rdx
    rcx = v5492;

    // 0x180cdb14e: sub rdx, rcx
    rdx = t143;

    // 0x180cdb15b: add rsi, rcx
    rsi = t144;

    // 0x180cdb162: add rsi, rdx
    rsi = v5544;

    // 0x180cdb177: add rcx, qword ptr [rbp - 0x68]
    rcx = t145;

    // 0x180cdb17b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2805;

    // 0x180cdb182: mov rax, qword ptr [rbp - 0x70]
    rax = v3769;

    // 0x180cdb186: sub rax, rsi
    rax = t146;

    // 0x180cdb189: add rcx, rax
    rcx = t147;

    // 0x180cdb18c: imul rcx, rbx
    rcx = t148;

    // 0x180cdb190: add rax, r13
    rax = t149;

    // 0x180cdb193: sub rax, rcx
    rax = t150;

    // 0x180cdb1a0: add rdx, rax
    rdx = t151;

    // 0x180cdb1a3: mov rax, qword ptr [rbp - 0x38]
    rax = v3756;

    // 0x180cdb1a7: add rax, rsi
    rax = t152;

    // 0x180cdb1aa: add rax, rcx
    rax = t153;

    // 0x180cdb1b7: add rcx, rax
    rcx = t154;

    // 0x180cdb1be: add rcx, rdx
    rcx = v5655;

    // 0x180cdb1c9: sub r10, rdi
    r10 = v5215;

    // 0x180cdb1d6: add rcx, r10
    rcx = t155;

    // 0x180cdb1d9: add rcx, 0x39584
    rcx = t156;

    // 0x180cdb1e4: sub r10, rcx
    r10 = v5686;

    // 0x180cdb1f1: add r10, rdx
    r10 = t157;

    // 0x180cdb1fb: add r8, qword ptr [rbp - 0x28]
    r8 = t158;

    // 0x180cdb1ff: add r8, r14
    r8 = v5746;

    // 0x180cdb202: add r8, rdi
    r8 = v5754;

    // 0x180cdb205: add r8, rcx
    r8 = v5762;

    // 0x180cdb208: add r8, r10
    r8 = v5770;

    // 0x180cdb215: add rax, r8
    rax = t159;

    // 0x180cdb218: add rax, qword ptr [rbp - 8]
    rax = t160;

    // 0x180cdb223: pop rbp
    rbp = v2057;

    // 0x180392971: mov rsp, r12
    rsp = v5282;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5274;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5384;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5455;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1803902ea: pop rax
    rax = v5884;

    // 0x180390402: pop rbx
    rbx = v5864;

    // 0x180390403: pop rax
    rax = v5972;

    // 0x180390358: pop rax
    rax = v6099;

    // 0x18022a48a: mov rax, qword ptr [r12 + 0x48]
    rax = v6083;

    // 0x18039394a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6555;

    // 0x180393959: mov rsp, r12
    rsp = v6522;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t161;
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;

    // 0x180393990: mov r12, rsp
    r12 = v6595;

    // 0x181425a82: mov rsi, qword ptr [r12]
    rsi = v5830;

    // 0x181425a86: mov rax, qword ptr [r12 + 0x70]
    rax = v5844;

    // 0x181425a8b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5846;

    // 0x181425a90: mov rdi, qword ptr [r12 + 0x98]
    rdi = v5852;

    // 0x181425a98: mov r8, qword ptr [r12 + 0xb0]
    r8 = v5856;

    // 0x181425aa8: mov r10, qword ptr [r12 + 0xe8]
    r10 = v6096;

    // 0x181425ab8: mov rbx, qword ptr [r12 + 0x118]
    rbx = v5872;

    // 0x181425ac0: mov r14, qword ptr [r12 + 0x130]
    r14 = v5876;

    // 0x181425ad1: mov r15, qword ptr [r12 + 0x170]
    r15 = v5886;

    // 0x181425b34: xor r8, rax
    r8 = t171;

    // 0x1803b1cf6: mov rsp, r12
    rsp = v7570;

    // 0x180390405: mov rdi, qword ptr [rsp + 8]
    rdi = v7802;

    // 0x18039040a: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x18039040f: movups xmm3, xmmword ptr [rsp + 0x28]
    zmm3 = 0x0;

    // 0x180390414: mov r8, qword ptr [rsp + 0x38]
    r8 = v5836;

    // 0x180390419: movups xmm11, xmmword ptr [rsp + 0x40]
    zmm11 = 0x0;

    // 0x18039041f: movups xmm8, xmmword ptr [rsp + 0x58]
    zmm8 = 0x0;

    // 0x180390425: movups xmm7, xmmword ptr [rsp + 0x68]
    zmm7 = 0x0;

    // 0x18039042a: mov rcx, qword ptr [rsp + 0x78]
    rcx = v7784;

    // 0x18039043f: movups xmm10, xmmword ptr [rsp + 0x90]
    zmm10 = 0x0;

    // 0x180390448: mov r15, qword ptr [rsp + 0xa0]
    r15 = v7593;

    // 0x180390450: movups xmm13, xmmword ptr [rsp + 0xa8]
    zmm13 = 0x0;

    // 0x180390459: mov r14, qword ptr [rsp + 0xb8]
    r14 = v5856;

    // 0x180390461: mov r9, qword ptr [rsp + 0xc8]
    r9 = v5858;

    // 0x180390469: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x180390472: movups xmm4, xmmword ptr [rsp + 0xe0]
    zmm4 = 0x0;

    // 0x18039047a: mov rbx, qword ptr [rsp + 0xf0]
    rbx = v7591;

    // 0x180390482: mov r12, qword ptr [rsp + 0xf8]
    r12 = 0x600000000400;

    // 0x18039048a: movups xmm15, xmmword ptr [rsp + 0x100]
    zmm15 = 0x0;

    // 0x180390493: movups xmm5, xmmword ptr [rsp + 0x110]
    zmm5 = 0x0;

    // 0x18039049b: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7730;

    // 0x1803904a3: movups xmm9, xmmword ptr [rsp + 0x128]
    zmm9 = 0x0;

    // 0x1803904ac: mov r13, qword ptr [rsp + 0x138]
    r13 = v5876;

    // 0x1803904b4: movups xmm1, xmmword ptr [rsp + 0x140]
    zmm1 = 0x0;

    // 0x1803904bc: movups xmm6, xmmword ptr [rsp + 0x150]
    zmm6 = 0x0;

    // 0x1803904c4: movups xmm12, xmmword ptr [rsp + 0x160]
    zmm12 = 0x0;

    // 0x1803904cd: mov rax, qword ptr [rsp + 0x170]
    rax = v7753;

    // 0x1803904d5: mov rbp, qword ptr [rsp + 0x178]
    rbp = v5886;

    // 0x1803904dd: movups xmm0, xmmword ptr [rsp + 0x180]
    zmm0 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7931;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7929;

    // 0x180185aad: mov rdx, rcx
    rdx = v7929;

    // 0x180185ab0: imul rdx, rax
    rdx = t172;

    // 0x180185ab4: mov r15, rdx
    r15 = v8081;

    // 0x180185ab7: shr r15, 0x20
    r15 = t173;

    // 0x180185abb: mov rcx, rdx
    rcx = v8081;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t174;

    // 0x180185ac2: shr r15, cl
    r15 = t175;

    // 0x180185ac5: xor r15, rdx
    r15 = t176;

    // 0x180185ac8: imul r15, rax
    r15 = t177;

    // 0x180185acc: xor r15, rbx
    r15 = t178;

    // 0x180185ad9: imul rax, r15
    rax = t179;

    // 0x180185ae4: neg rax
    rax = t180;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t181;

    // 0x180185b00: neg rax
    rax = t182;

    // 0x180185b11: imul rax, r15
    rax = t183;

    // 0x180185b1c: neg rax
    rax = t184;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t185;

    // 0x180185b38: neg rax
    rax = t186;

    // 0x180185b49: imul rax, r15
    rax = t187;

    // 0x180185b57: xor r8, rbx
    r8 = t188;

    // 0x180185b5a: xor r8, rax
    r8 = t189;

    // 0x180185b67: imul rax, r15
    rax = t190;

    // 0x180185b72: sub r9, rax
    r9 = t191;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feda0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8198;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8162;

    // 0x18000fb89: mov rdx, r8
    rdx = v8215;

    // 0x18000fb8c: imul rdx, rax
    rdx = t192;

    // 0x18000fb90: mov r10, rdx
    r10 = v8294;

    // 0x18000fb93: shr r10, 0x20
    r10 = t193;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8294;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t194;

    // 0x18000fb9e: shr r10, cl
    r10 = t195;

    // 0x18000fba1: xor r10, rdx
    r10 = t196;

    // 0x18000fba4: imul r10, rax
    r10 = t197;

    // 0x18000fba8: xor r10, r8
    r10 = t198;

    // 0x18000fbb5: imul rax, r10
    rax = t199;

    // 0x18000fbc3: xor rcx, rax
    rcx = t200;

    // 0x18000fbd0: imul rax, r10
    rax = t201;

    // 0x18000fbde: xor r8, rax
    r8 = t202;

    // 0x18000fbeb: imul rax, r10
    rax = t203;

    // 0x18000fbf9: xor rsi, rax
    rsi = t204;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8349;

    // 0x18000fc04: mov rax, r10
    rax = v8386;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t226;
    *(uint8_t*)0x7fff001feebe = t227;
    *(uint8_t*)0x7fff001feebd = t228;
    *(uint8_t*)0x7fff001feebc = t229;
    *(uint8_t*)0x7fff001feebb = t230;
    *(uint8_t*)0x7fff001feeba = t231;
    *(uint8_t*)0x7fff001feeb9 = t232;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t233;
    *(uint8_t*)0x7fff001feec6 = t234;
    *(uint8_t*)0x7fff001feec5 = t235;
    *(uint8_t*)0x7fff001feec4 = t236;
    *(uint8_t*)0x7fff001feec3 = t237;
    *(uint8_t*)0x7fff001feec2 = t238;
    *(uint8_t*)0x7fff001feec1 = t239;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t240;
    *(uint8_t*)0x7fff001feee6 = t241;
    *(uint8_t*)0x7fff001feee5 = t242;
    *(uint8_t*)0x7fff001feee4 = t243;
    *(uint8_t*)0x7fff001feee3 = t244;
    *(uint8_t*)0x7fff001feee2 = t245;
    *(uint8_t*)0x7fff001feee1 = t246;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t247;
    *(uint8_t*)0x7fff001feefe = t248;
    *(uint8_t*)0x7fff001feefd = t249;
    *(uint8_t*)0x7fff001feefc = t250;
    *(uint8_t*)0x7fff001feefb = t251;
    *(uint8_t*)0x7fff001feefa = t252;
    *(uint8_t*)0x7fff001feef9 = t253;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t254;
    *(uint8_t*)0x7fff001fef0e = t255;
    *(uint8_t*)0x7fff001fef0d = t256;
    *(uint8_t*)0x7fff001fef0c = t257;
    *(uint8_t*)0x7fff001fef0b = t258;
    *(uint8_t*)0x7fff001fef0a = t259;
    *(uint8_t*)0x7fff001fef09 = t260;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t261;
    *(uint8_t*)0x7fff001fef36 = t262;
    *(uint8_t*)0x7fff001fef35 = t263;
    *(uint8_t*)0x7fff001fef34 = t264;
    *(uint8_t*)0x7fff001fef33 = t265;
    *(uint8_t*)0x7fff001fef32 = t266;
    *(uint8_t*)0x7fff001fef31 = t267;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t275;
    *(uint8_t*)0x7fff001fef7e = t276;
    *(uint8_t*)0x7fff001fef7d = t277;
    *(uint8_t*)0x7fff001fef7c = t278;
    *(uint8_t*)0x7fff001fef7b = t279;
    *(uint8_t*)0x7fff001fef7a = t280;
    *(uint8_t*)0x7fff001fef79 = t281;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t282;
    *(uint8_t*)0x7fff001fefbe = t283;
    *(uint8_t*)0x7fff001fefbd = t284;
    *(uint8_t*)0x7fff001fefbc = t285;
    *(uint8_t*)0x7fff001fefbb = t286;
    *(uint8_t*)0x7fff001fefba = t287;
    *(uint8_t*)0x7fff001fefb9 = t288;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c86bc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a5001: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a5012: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cda844: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cda853: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x180cda85f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x180cda86b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t289;
    *(uint8_t*)0x7fff001fed96 = t290;
    *(uint8_t*)0x7fff001fed95 = t291;
    *(uint8_t*)0x7fff001fed94 = t292;
    *(uint8_t*)0x7fff001fed93 = t293;
    *(uint8_t*)0x7fff001fed92 = t294;
    *(uint8_t*)0x7fff001fed91 = t295;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x180cda8be: cmp r13, rax
    *(bytes<0>*)<sym> = 0x98d2a5b27c191dee;

    // 0x180cda8d3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd509c9bb574a0846;

    // 0x180cda8e4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd509c9bb574a0845;

    // 0x180cda8ef: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2918;

    // 0x180cda908: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v2952;

    // 0x180cda934: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2969;

    // 0x180cda941: cmp ecx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cda95e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cda982: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3099;

    // 0x180cda98d: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3125;

    // 0x180cdaa42: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t303;
    *(uint8_t*)0x7fff001fed9e = t304;
    *(uint8_t*)0x7fff001fed9d = t305;
    *(uint8_t*)0x7fff001fed9c = t306;
    *(uint8_t*)0x7fff001fed9b = t307;
    *(uint8_t*)0x7fff001fed9a = t308;
    *(uint8_t*)0x7fff001fed99 = t309;
    *(uint64_t*)0x7fff001fed98 = v3182;

    // 0x180cdaabc: cmp r9, rax
    *(bytes<0>*)<sym> = t310;

    // 0x180cdaac2: and ebx, esi
    *(bytes<0>*)<sym> = t311;

    // 0x180cdaad4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd968aca83127b4;

    // 0x180cdab84: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3715;

    // 0x180cdab92: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x180cdaba3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t312;
    *(uint8_t*)0x7fff001fedfe = t313;
    *(uint8_t*)0x7fff001fedfd = t314;
    *(uint8_t*)0x7fff001fedfc = t315;
    *(uint8_t*)0x7fff001fedfb = t316;
    *(uint8_t*)0x7fff001fedfa = t317;
    *(uint8_t*)0x7fff001fedf9 = t318;
    *(uint64_t*)0x7fff001fedf8 = v3756;

    // 0x180cdabaa: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t319;
    *(uint8_t*)0x7fff001fedc6 = t320;
    *(uint8_t*)0x7fff001fedc5 = t321;
    *(uint8_t*)0x7fff001fedc4 = t322;
    *(uint8_t*)0x7fff001fedc3 = t323;
    *(uint8_t*)0x7fff001fedc2 = t324;
    *(uint8_t*)0x7fff001fedc1 = t325;
    *(uint64_t*)0x7fff001fedc0 = v3769;

    // 0x180cdabbc: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t326;
    *(uint8_t*)0x7fff001fee2e = t327;
    *(uint8_t*)0x7fff001fee2d = t328;
    *(uint8_t*)0x7fff001fee2c = t329;
    *(uint8_t*)0x7fff001fee2b = t330;
    *(uint8_t*)0x7fff001fee2a = t331;
    *(uint8_t*)0x7fff001fee29 = t332;
    *(uint64_t*)0x7fff001fee28 = v3796;

    // 0x180cdabd0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t333;
    *(uint8_t*)0x7fff001fedbe = t334;
    *(uint8_t*)0x7fff001fedbd = t335;
    *(uint8_t*)0x7fff001fedbc = t336;
    *(uint8_t*)0x7fff001fedbb = t337;
    *(uint8_t*)0x7fff001fedba = t338;
    *(uint8_t*)0x7fff001fedb9 = t339;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x180cdac07: cmp r8, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x180cdac36: movzx ecx, dl
    *(bytes<0>*)<sym> = t341;
    *(bytes<0>*)<sym> = t342;

    // 0x180cdac39: and r10d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x180cdac3c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v3964;

    // 0x180cdac72: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v4033;

    // 0x180cdad0c: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2835;

    // 0x180cdad2d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4268;

    // 0x180cdad77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd14126506b423a6b;

    // 0x180cdad8a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4375;

    // 0x180cdadd8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4483;

    // 0x180cdaea0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4712;

    // 0x180cdaeec: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xca932536425caf75;

    // 0x180cdaf66: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4870;

    // 0x180cdaf7a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t358;
    *(uint8_t*)0x7fff001fee2e = t359;
    *(uint8_t*)0x7fff001fee2d = t360;
    *(uint8_t*)0x7fff001fee2c = t361;
    *(uint8_t*)0x7fff001fee2b = t362;
    *(uint8_t*)0x7fff001fee2a = t363;
    *(uint8_t*)0x7fff001fee29 = t364;
    *(uint64_t*)0x7fff001fee28 = v4998;

    // 0x180cdafe6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5108;

    // 0x180cdb029: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v5176;

    // 0x180cdb07e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t372;
    *(uint8_t*)0x7fff001fee46 = t373;
    *(uint8_t*)0x7fff001fee45 = t374;
    *(uint8_t*)0x7fff001fee44 = t375;
    *(uint8_t*)0x7fff001fee43 = t376;
    *(uint8_t*)0x7fff001fee42 = t377;
    *(uint8_t*)0x7fff001fee41 = t378;
    *(uint64_t*)0x7fff001fee40 = v5284;

    // 0x180cdb082: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v5274;

    // 0x180cdb0c3: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
    *(uint64_t*)0x7fff001feec0 = v5384;

    // 0x180cdb102: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
    *(uint64_t*)0x7fff001feee0 = v5455;

    // 0x180cdb165: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t400;
    *(uint8_t*)0x7fff001fefde = t401;
    *(uint8_t*)0x7fff001fefdd = t402;
    *(uint8_t*)0x7fff001fefdc = t403;
    *(uint8_t*)0x7fff001fefdb = t404;
    *(uint8_t*)0x7fff001fefda = t405;
    *(uint8_t*)0x7fff001fefd9 = t406;
    *(uint64_t*)0x7fff001fefd8 = v5556;

    // 0x180cdb1c1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t407;
    *(uint8_t*)0x7fff001fefe6 = t408;
    *(uint8_t*)0x7fff001fefe5 = t409;
    *(uint8_t*)0x7fff001fefe4 = t410;
    *(uint8_t*)0x7fff001fefe3 = t411;
    *(uint8_t*)0x7fff001fefe2 = t412;
    *(uint8_t*)0x7fff001fefe1 = t413;
    *(uint64_t*)0x7fff001fefe0 = v5667;

    // 0x180392981: call 0x1801e16b2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x180392986;

    // 0x1803cecef: call 0x1803902dd
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3c;
    *(uint8_t*)0x7fff001fee31 = 0xec;
    *(uint64_t*)0x7fff001fee30 = 0x1803cecf4;

    // 0x1803902dd: mov qword ptr [rsp + 8], rdi
    *(uint8_t*)0x7fff001fee3f = t414;
    *(uint8_t*)0x7fff001fee3e = t415;
    *(uint8_t*)0x7fff001fee3d = t416;
    *(uint8_t*)0x7fff001fee3c = t417;
    *(uint8_t*)0x7fff001fee3b = t418;
    *(uint8_t*)0x7fff001fee3a = t419;
    *(uint8_t*)0x7fff001fee39 = t420;
    *(uint64_t*)0x7fff001fee38 = v5830;

    // 0x1803902e2: push rax
    *(uint64_t*)0x7fff001fee28 = v5884;

    // 0x1803902e5: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v5958;

    // 0x1803902eb: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803902f0: movups xmmword ptr [rsp + 0x28], xmm3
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

    // 0x1803902f5: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t421;
    *(uint8_t*)0x7fff001fee6e = t422;
    *(uint8_t*)0x7fff001fee6d = t423;
    *(uint8_t*)0x7fff001fee6c = t424;
    *(uint8_t*)0x7fff001fee6b = t425;
    *(uint8_t*)0x7fff001fee6a = t426;
    *(uint8_t*)0x7fff001fee69 = t427;
    *(uint64_t*)0x7fff001fee68 = v5836;

    // 0x1803902fa: movups xmmword ptr [rsp + 0x40], xmm11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x1803903eb: push rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5972;

    // 0x1803903ec: push rbx
    *(uint8_t*)0x7fff001fee1f = t428;
    *(uint8_t*)0x7fff001fee1e = t429;
    *(uint8_t*)0x7fff001fee1d = t430;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint8_t*)0x7fff001fee1b = t432;
    *(uint8_t*)0x7fff001fee1a = t433;
    *(uint8_t*)0x7fff001fee19 = t434;
    *(uint64_t*)0x7fff001fee18 = v5864;

    // 0x1803903fd: mov qword ptr [rsp + 0x68], rbx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x7f;
    *(uint8_t*)0x7fff001fee82 = 0xff;
    *(uint8_t*)0x7fff001fee81 = 0xb6;
    *(uint64_t*)0x7fff001fee80 = v6083;

    // 0x180390305: movups xmmword ptr [rsp + 0x58], xmm8
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x18039030b: movups xmmword ptr [rsp + 0x68], xmm7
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

    // 0x180390310: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t435;
    *(uint8_t*)0x7fff001feeae = t436;
    *(uint8_t*)0x7fff001feead = t437;
    *(uint8_t*)0x7fff001feeac = t438;
    *(uint8_t*)0x7fff001feeab = t439;
    *(uint8_t*)0x7fff001feeaa = t440;
    *(uint8_t*)0x7fff001feea9 = t441;
    *(uint64_t*)0x7fff001feea8 = v5844;

    // 0x180390315: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001feeb7 = t442;
    *(uint8_t*)0x7fff001feeb6 = t443;
    *(uint8_t*)0x7fff001feeb5 = t444;
    *(uint8_t*)0x7fff001feeb4 = t445;
    *(uint8_t*)0x7fff001feeb3 = t446;
    *(uint8_t*)0x7fff001feeb2 = t447;
    *(uint8_t*)0x7fff001feeb1 = t448;
    *(uint64_t*)0x7fff001feeb0 = v5846;

    // 0x18039031d: mov qword ptr [rsp + 0x88], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5848;

    // 0x180390325: movups xmmword ptr [rsp + 0x90], xmm10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18039032e: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001feed7 = t449;
    *(uint8_t*)0x7fff001feed6 = t450;
    *(uint8_t*)0x7fff001feed5 = t451;
    *(uint8_t*)0x7fff001feed4 = t452;
    *(uint8_t*)0x7fff001feed3 = t453;
    *(uint8_t*)0x7fff001feed2 = t454;
    *(uint8_t*)0x7fff001feed1 = t455;
    *(uint64_t*)0x7fff001feed0 = v5852;

    // 0x180390336: movups xmmword ptr [rsp + 0xa8], xmm13
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x18039033f: mov qword ptr [rsp + 0xb8], r14
    *(uint8_t*)0x7fff001feeef = t456;
    *(uint8_t*)0x7fff001feeee = t457;
    *(uint8_t*)0x7fff001feeed = t458;
    *(uint8_t*)0x7fff001feeec = t459;
    *(uint8_t*)0x7fff001feeeb = t460;
    *(uint8_t*)0x7fff001feeea = t461;
    *(uint8_t*)0x7fff001feee9 = t462;
    *(uint64_t*)0x7fff001feee8 = v5856;

    // 0x180390347: push rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6099;

    // 0x180390350: mov qword ptr [rsp + 0xc8], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x7f;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1f;
    *(uint8_t*)0x7fff001feef1 = 0xef;
    *(uint64_t*)0x7fff001feef0 = v6247;

    // 0x180390359: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001feeff = t463;
    *(uint8_t*)0x7fff001feefe = t464;
    *(uint8_t*)0x7fff001feefd = t465;
    *(uint8_t*)0x7fff001feefc = t466;
    *(uint8_t*)0x7fff001feefb = t467;
    *(uint8_t*)0x7fff001feefa = t468;
    *(uint8_t*)0x7fff001feef9 = t469;
    *(uint64_t*)0x7fff001feef8 = v5858;

    // 0x180390361: movups xmmword ptr [rsp + 0xd0], xmm14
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

    // 0x18039036a: movups xmmword ptr [rsp + 0xe0], xmm4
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

    // 0x180390372: mov qword ptr [rsp + 0xf0], rbx
    *(uint8_t*)0x7fff001fef27 = t470;
    *(uint8_t*)0x7fff001fef26 = t471;
    *(uint8_t*)0x7fff001fef25 = t472;
    *(uint8_t*)0x7fff001fef24 = t473;
    *(uint8_t*)0x7fff001fef23 = t474;
    *(uint8_t*)0x7fff001fef22 = t475;
    *(uint8_t*)0x7fff001fef21 = t476;
    *(uint64_t*)0x7fff001fef20 = v6096;

    // 0x18039037a: mov qword ptr [rsp + 0xf8], r12
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x60;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x4;
    *(uint64_t*)0x7fff001fef28 = v5866;

    // 0x180390382: movups xmmword ptr [rsp + 0x100], xmm15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18039038b: movups xmmword ptr [rsp + 0x110], xmm5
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

    // 0x180390393: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef57 = t477;
    *(uint8_t*)0x7fff001fef56 = t478;
    *(uint8_t*)0x7fff001fef55 = t479;
    *(uint8_t*)0x7fff001fef54 = t480;
    *(uint8_t*)0x7fff001fef53 = t481;
    *(uint8_t*)0x7fff001fef52 = t482;
    *(uint8_t*)0x7fff001fef51 = t483;
    *(uint64_t*)0x7fff001fef50 = v5872;

    // 0x18039039b: movups xmmword ptr [rsp + 0x128], xmm9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803903a4: mov qword ptr [rsp + 0x138], r13
    *(uint8_t*)0x7fff001fef6f = t484;
    *(uint8_t*)0x7fff001fef6e = t485;
    *(uint8_t*)0x7fff001fef6d = t486;
    *(uint8_t*)0x7fff001fef6c = t487;
    *(uint8_t*)0x7fff001fef6b = t488;
    *(uint8_t*)0x7fff001fef6a = t489;
    *(uint8_t*)0x7fff001fef69 = t490;
    *(uint64_t*)0x7fff001fef68 = v5876;

    // 0x1803903ac: movups xmmword ptr [rsp + 0x140], xmm1
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1803903b4: movups xmmword ptr [rsp + 0x150], xmm6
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

    // 0x1803903bc: movups xmmword ptr [rsp + 0x160], xmm12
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

    // 0x1803903c5: mov qword ptr [rsp + 0x170], rax
    *(uint64_t*)0x7fff001fefa0 = v6260;

    // 0x1803903cd: mov qword ptr [rsp + 0x178], rbp
    *(uint8_t*)0x7fff001fefaf = t491;
    *(uint8_t*)0x7fff001fefae = t492;
    *(uint8_t*)0x7fff001fefad = t493;
    *(uint8_t*)0x7fff001fefac = t494;
    *(uint8_t*)0x7fff001fefab = t495;
    *(uint8_t*)0x7fff001fefaa = t496;
    *(uint8_t*)0x7fff001fefa9 = t497;
    *(uint64_t*)0x7fff001fefa8 = v5886;

    // 0x1803903d5: movups xmmword ptr [rsp + 0x180], xmm0
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1803903dd: mov qword ptr [rsp + 0x190], r10
    *(uint64_t*)0x7fff001fefc0 = v5890;

    // 0x18022a4a2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v6555;

    // 0x180393960: test rax, rax
    *(bytes<0>*)<sym> = v6577;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t498;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = v5962;
    *(uint8_t*)0x7fff001fec6e = v5963;
    *(uint8_t*)0x7fff001fec6d = v5964;
    *(uint8_t*)0x7fff001fec6c = v5965;
    *(uint8_t*)0x7fff001fec6b = v5966;
    *(uint8_t*)0x7fff001fec6a = v5967;
    *(uint8_t*)0x7fff001fec69 = v5968;
    *(uint8_t*)0x7fff001fec68 = v5969;
    *(uint8_t*)0x7fff001fec67 = v5924;
    *(uint8_t*)0x7fff001fec66 = v5925;
    *(uint8_t*)0x7fff001fec65 = v5926;
    *(uint8_t*)0x7fff001fec64 = v5927;
    *(uint8_t*)0x7fff001fec63 = v5928;
    *(uint8_t*)0x7fff001fec62 = v5929;
    *(uint8_t*)0x7fff001fec61 = v5930;
    *(uint128_t*)0x7fff001fec60 = v6610;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t499;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = v6033;
    *(uint8_t*)0x7fff001fec9e = v6034;
    *(uint8_t*)0x7fff001fec9d = v6035;
    *(uint8_t*)0x7fff001fec9c = v6036;
    *(uint8_t*)0x7fff001fec9b = v6037;
    *(uint8_t*)0x7fff001fec9a = v6038;
    *(uint8_t*)0x7fff001fec99 = v6039;
    *(uint8_t*)0x7fff001fec98 = v6040;
    *(uint8_t*)0x7fff001fec97 = v6014;
    *(uint8_t*)0x7fff001fec96 = v6015;
    *(uint8_t*)0x7fff001fec95 = v6016;
    *(uint8_t*)0x7fff001fec94 = v6017;
    *(uint8_t*)0x7fff001fec93 = v6018;
    *(uint8_t*)0x7fff001fec92 = v6019;
    *(uint8_t*)0x7fff001fec91 = v6020;
    *(uint128_t*)0x7fff001fec90 = v6725;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint8_t*)0x7fff001feca8 = 0x69;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x17fffb6690000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t500;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = v6154;
    *(uint8_t*)0x7fff001fecde = v6155;
    *(uint8_t*)0x7fff001fecdd = v6156;
    *(uint8_t*)0x7fff001fecdc = v6157;
    *(uint8_t*)0x7fff001fecdb = v6158;
    *(uint8_t*)0x7fff001fecda = v6159;
    *(uint8_t*)0x7fff001fecd9 = v6160;
    *(uint8_t*)0x7fff001fecd7 = v6143;
    *(uint8_t*)0x7fff001fecd6 = v6144;
    *(uint8_t*)0x7fff001fecd5 = v6145;
    *(uint8_t*)0x7fff001fecd4 = v6146;
    *(uint8_t*)0x7fff001fecd3 = v6147;
    *(uint8_t*)0x7fff001fecd2 = v6148;
    *(uint8_t*)0x7fff001fecd1 = v6149;
    *(uint128_t*)0x7fff001fecd0 = v6878;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t501;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = v6195;
    *(uint8_t*)0x7fff001fecfe = v6196;
    *(uint8_t*)0x7fff001fecfd = v6197;
    *(uint8_t*)0x7fff001fecfc = v6198;
    *(uint8_t*)0x7fff001fecfb = v6199;
    *(uint8_t*)0x7fff001fecfa = v6200;
    *(uint8_t*)0x7fff001fecf9 = v6201;
    *(uint8_t*)0x7fff001fecf7 = v6176;
    *(uint8_t*)0x7fff001fecf6 = v6177;
    *(uint8_t*)0x7fff001fecf5 = v6178;
    *(uint8_t*)0x7fff001fecf4 = v6179;
    *(uint8_t*)0x7fff001fecf3 = v6180;
    *(uint8_t*)0x7fff001fecf2 = v6181;
    *(uint8_t*)0x7fff001fecf1 = v6182;
    *(uint128_t*)0x7fff001fecf0 = v6955;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t502;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v6250;
    *(uint8_t*)0x7fff001fed1e = v6251;
    *(uint8_t*)0x7fff001fed1d = v6252;
    *(uint8_t*)0x7fff001fed1c = v6253;
    *(uint8_t*)0x7fff001fed1b = v6254;
    *(uint8_t*)0x7fff001fed1a = v6255;
    *(uint8_t*)0x7fff001fed19 = v6256;
    *(uint8_t*)0x7fff001fed18 = v6257;
    *(uint8_t*)0x7fff001fed17 = v6225;
    *(uint8_t*)0x7fff001fed16 = v6226;
    *(uint8_t*)0x7fff001fed15 = v6227;
    *(uint8_t*)0x7fff001fed14 = v6228;
    *(uint8_t*)0x7fff001fed13 = v6229;
    *(uint8_t*)0x7fff001fed12 = v6230;
    *(uint8_t*)0x7fff001fed11 = v6231;
    *(uint128_t*)0x7fff001fed10 = v7032;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t503;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v6283;
    *(uint8_t*)0x7fff001fed2e = v6284;
    *(uint8_t*)0x7fff001fed2d = v6285;
    *(uint8_t*)0x7fff001fed2c = v6286;
    *(uint8_t*)0x7fff001fed2b = v6287;
    *(uint8_t*)0x7fff001fed2a = v6288;
    *(uint8_t*)0x7fff001fed29 = v6289;
    *(uint8_t*)0x7fff001fed28 = v6290;
    *(uint8_t*)0x7fff001fed27 = v6264;
    *(uint8_t*)0x7fff001fed26 = v6265;
    *(uint8_t*)0x7fff001fed25 = v6266;
    *(uint8_t*)0x7fff001fed24 = v6267;
    *(uint8_t*)0x7fff001fed23 = v6268;
    *(uint8_t*)0x7fff001fed22 = v6269;
    *(uint8_t*)0x7fff001fed21 = v6270;
    *(uint128_t*)0x7fff001fed20 = v7071;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t504;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v6313;
    *(uint8_t*)0x7fff001fed4e = v6314;
    *(uint8_t*)0x7fff001fed4d = v6315;
    *(uint8_t*)0x7fff001fed4c = v6316;
    *(uint8_t*)0x7fff001fed4b = v6317;
    *(uint8_t*)0x7fff001fed4a = v6318;
    *(uint8_t*)0x7fff001fed49 = v6319;
    *(uint8_t*)0x7fff001fed47 = v6294;
    *(uint8_t*)0x7fff001fed46 = v6295;
    *(uint8_t*)0x7fff001fed45 = v6296;
    *(uint8_t*)0x7fff001fed44 = v6297;
    *(uint8_t*)0x7fff001fed43 = v6298;
    *(uint8_t*)0x7fff001fed42 = v6299;
    *(uint8_t*)0x7fff001fed41 = v6300;
    *(uint128_t*)0x7fff001fed40 = v7148;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint128_t*)0x7fff001fed50 = 0x600000000400;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t505;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v6373;
    *(uint8_t*)0x7fff001fed7e = v6374;
    *(uint8_t*)0x7fff001fed7d = v6375;
    *(uint8_t*)0x7fff001fed7c = v6376;
    *(uint8_t*)0x7fff001fed7b = v6377;
    *(uint8_t*)0x7fff001fed7a = v6378;
    *(uint8_t*)0x7fff001fed79 = v6379;
    *(uint8_t*)0x7fff001fed77 = v6354;
    *(uint8_t*)0x7fff001fed76 = v6355;
    *(uint8_t*)0x7fff001fed75 = v6356;
    *(uint8_t*)0x7fff001fed74 = v6357;
    *(uint8_t*)0x7fff001fed73 = v6358;
    *(uint8_t*)0x7fff001fed72 = v6359;
    *(uint8_t*)0x7fff001fed71 = v6360;
    *(uint128_t*)0x7fff001fed70 = v7263;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t506;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v6422;
    *(uint8_t*)0x7fff001fed9e = v6423;
    *(uint8_t*)0x7fff001fed9d = v6424;
    *(uint8_t*)0x7fff001fed9c = v6425;
    *(uint8_t*)0x7fff001fed9b = v6426;
    *(uint8_t*)0x7fff001fed9a = v6427;
    *(uint8_t*)0x7fff001fed99 = v6428;
    *(uint8_t*)0x7fff001fed97 = v6403;
    *(uint8_t*)0x7fff001fed96 = v6404;
    *(uint8_t*)0x7fff001fed95 = v6405;
    *(uint8_t*)0x7fff001fed94 = v6406;
    *(uint8_t*)0x7fff001fed93 = v6407;
    *(uint8_t*)0x7fff001fed92 = v6408;
    *(uint8_t*)0x7fff001fed91 = v6409;
    *(uint128_t*)0x7fff001fed90 = v7340;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t507;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6501;
    *(uint8_t*)0x7fff001fedde = v6502;
    *(uint8_t*)0x7fff001feddd = v6503;
    *(uint8_t*)0x7fff001feddc = v6504;
    *(uint8_t*)0x7fff001feddb = v6505;
    *(uint8_t*)0x7fff001fedda = v6506;
    *(uint8_t*)0x7fff001fedd9 = v6507;
    *(uint8_t*)0x7fff001fedd7 = v6482;
    *(uint8_t*)0x7fff001fedd6 = v6483;
    *(uint8_t*)0x7fff001fedd5 = v6484;
    *(uint8_t*)0x7fff001fedd4 = v6485;
    *(uint8_t*)0x7fff001fedd3 = v6486;
    *(uint8_t*)0x7fff001fedd2 = v6487;
    *(uint8_t*)0x7fff001fedd1 = v6488;
    *(uint128_t*)0x7fff001fedd0 = v7493;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181425ae3: mov qword ptr [r9 - 8], rdi
    *(uint8_t*)0x7fff001feff7 = t508;
    *(uint8_t*)0x7fff001feff6 = t509;
    *(uint8_t*)0x7fff001feff5 = t510;
    *(uint8_t*)0x7fff001feff4 = t511;
    *(uint8_t*)0x7fff001feff3 = t512;
    *(uint8_t*)0x7fff001feff2 = t513;
    *(uint8_t*)0x7fff001feff1 = t514;
    *(uint64_t*)0x7fff001feff0 = v7595;

    // 0x181425ae7: mov qword ptr [r9 - 0x10], r8
    *(uint8_t*)0x7fff001fefef = t515;
    *(uint8_t*)0x7fff001fefee = t516;
    *(uint8_t*)0x7fff001fefed = t517;
    *(uint8_t*)0x7fff001fefec = t518;
    *(uint8_t*)0x7fff001fefeb = t519;
    *(uint8_t*)0x7fff001fefea = t520;
    *(uint8_t*)0x7fff001fefe9 = t521;
    *(uint64_t*)0x7fff001fefe8 = v7597;

    // 0x181425aeb: mov qword ptr [r9 - 0x18], r14
    *(uint8_t*)0x7fff001fefe7 = t522;
    *(uint8_t*)0x7fff001fefe6 = t523;
    *(uint8_t*)0x7fff001fefe5 = t524;
    *(uint8_t*)0x7fff001fefe4 = t525;
    *(uint8_t*)0x7fff001fefe3 = t526;
    *(uint8_t*)0x7fff001fefe2 = t527;
    *(uint8_t*)0x7fff001fefe1 = t528;
    *(uint64_t*)0x7fff001fefe0 = v7607;

    // 0x181425aef: mov qword ptr [r9 - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7603;

    // 0x181425af3: mov qword ptr [r9 - 0x28], rbx
    *(uint8_t*)0x7fff001fefd7 = t529;
    *(uint8_t*)0x7fff001fefd6 = t530;
    *(uint8_t*)0x7fff001fefd5 = t531;
    *(uint8_t*)0x7fff001fefd4 = t532;
    *(uint8_t*)0x7fff001fefd3 = t533;
    *(uint8_t*)0x7fff001fefd2 = t534;
    *(uint8_t*)0x7fff001fefd1 = t535;
    *(uint64_t*)0x7fff001fefd0 = v7605;

    // 0x181425af7: mov qword ptr [r9 - 0x30], rsi
    *(uint8_t*)0x7fff001fefcf = t536;
    *(uint8_t*)0x7fff001fefce = t537;
    *(uint8_t*)0x7fff001fefcd = t538;
    *(uint8_t*)0x7fff001fefcc = t539;
    *(uint8_t*)0x7fff001fefcb = t540;
    *(uint8_t*)0x7fff001fefca = t541;
    *(uint8_t*)0x7fff001fefc9 = t542;
    *(uint64_t*)0x7fff001fefc8 = v7589;

    // 0x181425afb: mov qword ptr [r9 - 0x38], r15
    *(uint8_t*)0x7fff001fefc7 = t543;
    *(uint8_t*)0x7fff001fefc6 = t544;
    *(uint8_t*)0x7fff001fefc5 = t545;
    *(uint8_t*)0x7fff001fefc4 = t546;
    *(uint8_t*)0x7fff001fefc3 = t547;
    *(uint8_t*)0x7fff001fefc2 = t548;
    *(uint8_t*)0x7fff001fefc1 = t549;
    *(uint64_t*)0x7fff001fefc0 = v7611;

    // 0x181425aff: mov qword ptr [r9 - 0x40], r10
    *(uint8_t*)0x7fff001fefbf = t550;
    *(uint8_t*)0x7fff001fefbe = t551;
    *(uint8_t*)0x7fff001fefbd = t552;
    *(uint8_t*)0x7fff001fefbc = t553;
    *(uint8_t*)0x7fff001fefbb = t554;
    *(uint8_t*)0x7fff001fefba = t555;
    *(uint8_t*)0x7fff001fefb9 = t556;
    *(uint64_t*)0x7fff001fefb8 = v7601;

    // 0x181425b03: movups xmmword ptr [r9 - 0x58], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x181425b12: movups xmmword ptr [r9 - 0x98], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x181425b1c: mov qword ptr [r9 - 0x88], rdi
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v7753;

    // 0x181425b23: mov qword ptr [r9 - 0x170], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7753;

    // 0x181425b37: mov qword ptr [r9 - 0x118], r8
    *(uint8_t*)0x7fff001feee7 = t557;
    *(uint8_t*)0x7fff001feee6 = t558;
    *(uint8_t*)0x7fff001feee5 = t559;
    *(uint8_t*)0x7fff001feee4 = t560;
    *(uint8_t*)0x7fff001feee3 = t561;
    *(uint8_t*)0x7fff001feee2 = t562;
    *(uint8_t*)0x7fff001feee1 = t563;
    *(uint64_t*)0x7fff001feee0 = v7784;

    // 0x181425b48: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fec67 = 0xbd;
    *(uint8_t*)0x7fff001fec66 = 0xcb;
    *(uint8_t*)0x7fff001fec65 = 0x6;
    *(uint8_t*)0x7fff001fec64 = 0x43;
    *(uint8_t*)0x7fff001fec63 = 0x9;
    *(uint8_t*)0x7fff001fec62 = 0xe7;
    *(uint8_t*)0x7fff001fec61 = 0x60;
    *(uint64_t*)0x7fff001fec60 = v7802;

    // 0x181425b4c: mov qword ptr [r12 + 0x70], r8
    *(uint8_t*)0x7fff001fecd7 = t557;
    *(uint8_t*)0x7fff001fecd6 = t558;
    *(uint8_t*)0x7fff001fecd5 = t559;
    *(uint8_t*)0x7fff001fecd4 = t560;
    *(uint8_t*)0x7fff001fecd3 = t561;
    *(uint8_t*)0x7fff001fecd2 = t562;
    *(uint8_t*)0x7fff001fecd1 = t563;
    *(uint64_t*)0x7fff001fecd0 = v7784;

    // 0x181425b51: mov qword ptr [r12 + 0x78], 0x38
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = 0x38;

    // 0x181425b5a: mov qword ptr [r12 + 0x98], rcx
    *(uint8_t*)0x7fff001fecff = t564;
    *(uint8_t*)0x7fff001fecfe = t565;
    *(uint8_t*)0x7fff001fecfd = t566;
    *(uint8_t*)0x7fff001fecfc = t567;
    *(uint8_t*)0x7fff001fecfb = t568;
    *(uint8_t*)0x7fff001fecfa = t569;
    *(uint8_t*)0x7fff001fecf9 = t570;
    *(uint64_t*)0x7fff001fecf8 = v7593;

    // 0x181425b62: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t571;
    *(uint8_t*)0x7fff001fed4e = t572;
    *(uint8_t*)0x7fff001fed4d = t573;
    *(uint8_t*)0x7fff001fed4c = t574;
    *(uint8_t*)0x7fff001fed4b = t575;
    *(uint8_t*)0x7fff001fed4a = t576;
    *(uint8_t*)0x7fff001fed49 = t577;
    *(uint64_t*)0x7fff001fed48 = v7591;

    // 0x181425b6a: mov qword ptr [r12 + 0x118], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xef;
    *(uint64_t*)0x7fff001fed78 = v7730;

    // 0x181425b72: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7753;

    // 0x181425b7a: movups xmmword ptr [r12 + 0x178], xmm0
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x1803b1cf9: call 0x180390405
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x80;
    *(uint8_t*)0x7fff001fec5a = 0x3b;
    *(uint8_t*)0x7fff001fec59 = 0x1c;
    *(uint64_t*)0x7fff001fec58 = 0x1803b1cfe;

    // 0x1803b1d06: call 0x180185a90
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0x3b;
    *(uint8_t*)0x7fff001fee19 = 0x1d;
    *(uint64_t*)0x7fff001fee18 = 0x1803b1d0b;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fee17 = t578;
    *(uint8_t*)0x7fff001fee16 = t579;
    *(uint8_t*)0x7fff001fee15 = t580;
    *(uint8_t*)0x7fff001fee14 = t581;
    *(uint8_t*)0x7fff001fee13 = t582;
    *(uint8_t*)0x7fff001fee12 = t583;
    *(uint8_t*)0x7fff001fee11 = t584;
    *(uint64_t*)0x7fff001fee10 = v7937;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fee0f = t585;
    *(uint8_t*)0x7fff001fee0e = t586;
    *(uint8_t*)0x7fff001fee0d = t587;
    *(uint8_t*)0x7fff001fee0c = t588;
    *(uint8_t*)0x7fff001fee0b = t589;
    *(uint8_t*)0x7fff001fee0a = t590;
    *(uint8_t*)0x7fff001fee09 = t591;
    *(uint64_t*)0x7fff001fee08 = v7941;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v7951;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xef;
    *(uint64_t*)0x7fff001fedf8 = v7957;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fedf7 = 0xbd;
    *(uint8_t*)0x7fff001fedf6 = 0xcb;
    *(uint8_t*)0x7fff001fedf5 = 0x6;
    *(uint8_t*)0x7fff001fedf4 = 0x43;
    *(uint8_t*)0x7fff001fedf3 = 0x9;
    *(uint8_t*)0x7fff001fedf2 = 0xe7;
    *(uint8_t*)0x7fff001fedf1 = 0x60;
    *(uint64_t*)0x7fff001fedf0 = v7915;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fedef = t592;
    *(uint8_t*)0x7fff001fedee = t593;
    *(uint8_t*)0x7fff001feded = t594;
    *(uint8_t*)0x7fff001fedec = t595;
    *(uint8_t*)0x7fff001fedeb = t596;
    *(uint8_t*)0x7fff001fedea = t597;
    *(uint8_t*)0x7fff001fede9 = t598;
    *(uint64_t*)0x7fff001fede8 = v7949;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0x5b;
    *(uint64_t*)0x7fff001fedb8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8073;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8144;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feda7 = t599;
    *(uint8_t*)0x7fff001feda6 = t600;
    *(uint8_t*)0x7fff001feda5 = t601;
    *(uint8_t*)0x7fff001feda4 = t602;
    *(uint8_t*)0x7fff001feda3 = t603;
    *(uint8_t*)0x7fff001feda2 = t604;
    *(uint8_t*)0x7fff001feda1 = t605;
    *(uint64_t*)0x7fff001feda0 = v8075;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t606;
```
