# Devirtualized pseudocode — chain bdll_1803fe8d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe8d9` |
| seed | `0xbe4fa1f1929470a7` |
| insns_emulated | `1553` |
| expected_insns | `1344` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1407 |
| raw mem_writes | 1378 |
| stmts after lifting | 2785 |
| constant-only writes before fold | 1545 |
| constant-only writes after fold  | 1545 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 960 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xfcf5b5687199eb9c
   r13 = 0x18f2e14
   rsp = 0x7fff001fef80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2811 & v2809)
    t2 = (v2828 & v2809)
    t3 = (v2926 & v2809)
    t4 = (v2935 + 0x8)
    t5 = (v2937 & v2809)
    t6 = (v2792 >> 0x2a)
    t7 = zext<?>(v2993)
    t8 = (v2794 >> 0x2a)
    t9 = zext<?>(v3027)
   t10 = zext<?>(v3043)
   t11 = zext<?>(v3060)
   t12 = zext<?>(v3069)
   t13 = zext<?>(v3077)
   t14 = zext<?>(v3103)
   t15 = zext<?>(v3111)
   t16 = (v3112 + v3093)
   t17 = zext<?>(v3138)
   t18 = zext<?>(v3160)
   t19 = (v3161 << 0x2a)
   t20 = (v3169 | v2945)
   t21 = zext<?>(v3230)
   t22 = zext<?>(v3233)
   t23 = zext<?>(v3252)
   t24 = zext<?>(v3261)
   t25 = (v3269 >> 0x1f)
   t26 = zext<?>(v3280)
   t27 = zext<?>(v3296)
   t28 = concat(0x0, ((v3320 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3328)
   t30 = (v3331 << 0x1f)
   t31 = (v3262 | v3333)
   t32 = (v3347 >> 0x3e)
   t33 = concat(0x7fffff, ((v3363 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v3320 == 1) ? 0x1 : 0x0) & ((v3363 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, ((((v3320 == 1) ? 0x1 : 0x0) & ((v3363 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3351)))
   t36 = zext<?>(v3394)
   t37 = (v3395 << 0x3e)
   t38 = (v3340 & v3404)
   t39 = (v3406 | v3397)
   t40 = (v3413 - v3176)
   t41 = (v3503 + v3349)
   t42 = (v3531 - v3510)
   t43 = -(v3565)
   t44 = (v3567 & v3543)
   t45 = -(v3497)
   t46 = (v3497 >> 0x2a)
   t47 = zext<?>(v3618)
   t48 = zext<?>(v3627)
   t49 = (v3584 & v3543)
   t50 = zext<?>(v3651)
   t51 = (v3652 << 0x2a)
   t52 = (v3660 | v3636)
   t53 = (v3676 ^ v3674)
   t54 = (v3680 * v3674)
   t55 = (v3691 >> 0x3c)
   t56 = (v3700 >> 0x20)
   t57 = (v3702 >> (zext<64>(extract<7:0>(v3693)) & 0x3f))
   t58 = (v3718 ^ v3716)
   t59 = (v3720 * v3716)
   t60 = (v3731 >> 0x3c)
   t61 = (v3751 >> 0x20)
   t62 = (v3753 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t63 = (v3709 ^ v3687)
   t64 = (v3767 * v3674)
   t65 = (v3760 ^ v3727)
   t66 = (v3778 * v3716)
   t67 = (v3785 ^ v3774)
   t68 = (v3796 ^ v3789)
   t69 = (v3818 ^ v3805)
   t70 = (v3820 * v3805)
   t71 = (v3831 >> 0x3c)
   t72 = (v3840 >> 0x20)
   t73 = (v3842 >> (zext<64>(extract<7:0>(v3833)) & 0x3f))
   t74 = (v3849 ^ v3827)
   t75 = (v3856 * v3805)
   t76 = (v3863 ^ v3774)
   t77 = (v3885 ^ v3878)
   t78 = (v3887 | v3798)
   t79 = concat(0x0, ((v3906 == 1) ? 0x1 : 0x0))
   t80 = (v3678 ^ v3910)
   t81 = (v3912 * v3910)
   t82 = (v3923 >> 0x3c)
   t83 = (v3932 >> 0x20)
   t84 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t85 = (v3941 ^ v3919)
   t86 = (v3948 * v3910)
   t87 = (v3955 ^ v3774)
   t88 = concat(0x0, ((v3981 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v3985)
   t90 = (v3533 + v3993)
   t91 = (v3995 * v3986)
   t92 = zext<?>(v4001)
   t93 = zext<?>(v4006)
   t94 = zext<?>(v4024)
   t95 = (v4025 << 0x1f)
   t96 = (v4007 | v4035)
   t97 = zext<?>(v4049)
   t98 = zext<?>(v4065)
   t99 = concat(extract<63:8>(v4066), (extract<7:0>(v3351) + zext<?>(v4059)))
  t100 = zext<?>(v4077)
  t101 = (v4078 << 0x3e)
  t102 = (v4042 & v4087)
  t103 = (v4089 | v4080)
  t104 = (v4407 - v4136)
  t105 = (v4136 + v3533)
  t106 = (v4417 + v4425)
  t107 = (v4429 - v3997)
  t108 = (v3997 + v3510)
  t109 = (v4445 + v4455)
  t110 = (v4541 * v3986)
  t111 = (v4532 + v4549)
  t112 = (v4557 - v4549)
  t113 = (v4630 * v3986)
  t114 = (v4638 + v4619)
  t115 = (v4655 - v4638)
  t116 = (v4679 << 0x2a)
  t117 = (v4681 + v2928)
  t118 = (v4696 - v4688)
  t119 = (v5133 | v4642)
  t120 = (v5151 * v4698)
  t121 = (v5365 - v4688)
  t122 = (v5391 - v5162)
  t123 = (v6299 + v6297)
  t124 = concat(extract<63:8>(v6299), 0x1)
  t125 = (v6364 + v5399)
  t126 = (v6854 ^ v6852)
  t127 = (v6856 * v6852)
  t128 = (v6867 >> 0x3c)
  t129 = (v6876 >> 0x20)
  t130 = (v6878 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t131 = (v6885 ^ v6863)
  t132 = (v6902 * v6852)
  t133 = (v6909 ^ v3774)
  t134 = (v6937 - v6935)
  t135 = (v6947 + v6939)
  t136 = (v6949 * v3986)
  t137 = (v6963 - v6957)
  t138 = (v7391 - v6957)
  t139 = (v7399 - v7221)
  t140 = (v7415 + v7407)
  t141 = (v7492 - v6957)
  t142 = (v7504 - v7221)
  t143 = (v7528 + v7520)
  t144 = (v7546 + v6957)
  t145 = (v7554 + v7221)
  t146 = (v7578 + v7570)
  t147 = (v7580 + v7588)
  t148 = (v7672 * v7674)
  t149 = (v7688 - v7684)
  t150 = (v7696 * v3986)
  t151 = (v7704 + v7684)
  t152 = -(v7708)
  t153 = (v7716 + v7982)
  t154 = (v7680 - v7708)
  t155 = (v8218 - v7982)
  t156 = (v8226 - v7982)
  t157 = (v7986 + v8272)
  t158 = (v8242 - v8272)
  t159 = (v8292 + v8276)
  t160 = (v8306 * v8314)
  t161 = (v8324 - v8331)
  t162 = (v8347 + v8339)
  t163 = zext<?>(v8500)
  t164 = zext<?>(v8505)
  t165 = concat(0x0, (((~(v8531) & ~(v8535)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v8539)
  t167 = zext<?>(v8550)
  t168 = (v8551 << 0x1f)
  t169 = (v8506 | v8561)
  t170 = concat(0x0, v3390)
  t171 = zext<?>(v8590)
  t172 = concat(extract<63:8>(v8610), (((~(v8602) & ~(v8606)) == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v8296), ((v8641 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, ((((~(v8531) & ~(v8535)) == 1) ? 0x1 : 0x0) & ((v8641 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((((~(v8531) & ~(v8535)) == 1) ? 0x1 : 0x0) & ((v8641 == 1) ? 0x1 : 0x0)) | (((~(v8602) & ~(v8606)) == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((((~(v8531) & ~(v8535)) == 1) ? 0x1 : 0x0) & ((v8641 == 1) ? 0x1 : 0x0)) | (((~(v8602) & ~(v8606)) == 1) ? 0x1 : 0x0)) + v3390))
  t177 = (v8494 + v8331)
  t178 = zext<?>(v8676)
  t179 = (v8677 << 0x3e)
  t180 = (v8568 & v8686)
  t181 = (v8688 - v8667)
  t182 = (v8695 + v8679)
  t183 = (v8711 + v8667)
  t184 = (v8314 * v8751)
  t185 = (v8757 * v8753)
  t186 = (v8809 * v8753)
  t187 = concat(extract<63:8>(v8753), 0x0)
  t188 = (v8811 - v8751)
  t189 = (v8841 + v8848)
  t190 = (v8924 + v8848)
  t191 = (v8914 - v8941)
  t192 = (v8931 - v8941)
  t193 = (v8957 - v8953)
  t194 = (v8973 + v8965)
  t195 = (v8759 + v8751)
  t196 = (v8983 + v8941)
  t197 = (v8991 + v8953)
  t198 = (v8999 + v9055)
  t199 = -(v9120)
  t200 = (v9141 + v9120)
  t201 = -(v9145)
  t202 = (v9145 + v9161)
  t203 = (v9165 - v9161)
  t204 = (v9189 + v9173)
  t205 = (v9212 << 0x2a)
  t206 = (v9231 * v9229)
  t207 = -(v9265)
  t208 = (v9277 * v9293)
  t209 = (v9269 + v9295)
  t210 = (v9285 - v9295)
  t211 = (v9322 + v9299)
  t212 = (v9389 * v9293)
  t213 = (v9399 + v9407)
  t214 = (v9430 * v9293)
  t215 = (v9436 + v9432)
  t216 = (v9459 - v9457)
  t217 = (v9469 + v9461)
  t218 = (v9471 * v9293)
  t219 = (v9491 + v9499)
  t220 = (v9554 * v9293)
  t221 = (v9544 - v9562)
  t222 = (v9574 + v9566)
  t223 = (v9566 - v9584)
  t224 = (v9596 + v9588)
  t225 = (v9618 + v9610)
  t226 = (v9632 + v9562)
  t227 = (v9640 + v9584)
  t228 = (v9656 + v9628)
  t229 = (v9672 + v9664)
  t230 = (v9674 + v7605)
  t231 = (v9894 * v9892)
  t232 = (v9900 >> 0x20)
  t233 = (v9909 >> 0x3c)
  t234 = (v9902 >> (zext<64>(extract<7:0>(v9911)) & 0x3f))
  t235 = (v9918 ^ v9896)
  t236 = (v9925 * v9892)
  t237 = (v9932 ^ v9734)
  t238 = (v9960 * v9936)
  t239 = (v9966 ^ v9734)
  t240 = (v9968 ^ v9962)
  t241 = (v9982 * v9936)
  t242 = (v9988 ^ v9984)
  t243 = (v9936 * v9890)
  t244 = (v10027 - v10023)
  t245 = (v10169 * v10167)
  t246 = (v10175 >> 0x20)
  t247 = (v10184 >> 0x3c)
  t248 = zext<?>(v10195)
  t249 = (v10193 >> (zext<64>(extract<7:0>(v10186)) & 0x3f))
  t250 = (v10198 ^ v10171)
  t251 = (v10205 * v10167)
  t252 = (v10212 ^ v10165)
  t253 = zext<?>(v10238)
  t254 = (v10177 >> (zext<64>(extract<7:0>(v10186)) & 0x3f))
  t255 = (v10171 ^ v10241)
  t256 = (v10248 * v10167)
  t257 = (v10255 ^ v10165)
  t258 = (v10266 * v10216)
  t259 = -(v10268)
  t260 = (v10284 * v10216)
  t261 = -(v10286)
  t262 = (v10302 * v10216)
  t263 = -(v10304)
  t264 = (v10320 * v10216)
  t265 = -(v10322)
  t266 = (v10338 * v10259)
  t267 = (v10344 ^ v10165)
  t268 = (v10346 ^ v10340)
  t269 = (v10360 * v10216)
  t270 = (v10366 - v10362)
  t271 = (v10430 * v10428)
  t272 = (v10436 >> 0x20)
  t273 = (v10445 >> 0x3c)
  t274 = (v10438 >> (zext<64>(extract<7:0>(v10447)) & 0x3f))
  t275 = (v10454 ^ v10432)
  t276 = (v10461 * v10428)
  t277 = (v10468 ^ v10353)
  t278 = (v10479 * v10472)
  t279 = (v10485 ^ v10481)
  t280 = (v10494 * v10472)
  t281 = (v10500 ^ v10496)
  t282 = (v10509 * v10472)
  t283 = (v10515 ^ v10511)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2051)
  t334 = extract<55:48>(v2051)
  t335 = extract<47:40>(v2051)
  t336 = extract<39:32>(v2051)
  t337 = extract<31:24>(v2051)
  t338 = extract<23:16>(v2051)
  t339 = extract<15:8>(v2051)
  t340 = extract<63:56>(v2247)
  t341 = extract<55:48>(v2247)
  t342 = extract<47:40>(v2247)
  t343 = extract<39:32>(v2247)
  t344 = extract<31:24>(v2247)
  t345 = extract<23:16>(v2247)
  t346 = extract<15:8>(v2247)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2792)
  t369 = extract<55:48>(v2792)
  t370 = extract<47:40>(v2792)
  t371 = extract<39:32>(v2792)
  t372 = extract<31:24>(v2792)
  t373 = extract<23:16>(v2792)
  t374 = extract<15:8>(v2792)
  t375 = extract<63:56>(v2928)
  t376 = extract<55:48>(v2928)
  t377 = extract<47:40>(v2928)
  t378 = extract<39:32>(v2928)
  t379 = extract<31:24>(v2928)
  t380 = extract<23:16>(v2928)
  t381 = extract<15:8>(v2928)
  t382 = (extract<31:0>(v2952) + zext<?>(v2961))
  t383 = extract<31:0>(v3011)
  t384 = (v2830 - v2813)
  t385 = (extract<31:0>(v3011) + zext<?>(v3037))
  t386 = (v3043 - (v3027 + zext<?>(v3054)))
  t387 = (0x1fffff & v3060)
  t388 = (v3069 << 0x4)
  t389 = (v3060 << 0x4)
  t390 = (v3103 & 0x2000000)
  t391 = extract<63:56>(v3119)
  t392 = extract<55:48>(v3119)
  t393 = extract<47:40>(v3119)
  t394 = extract<39:32>(v3119)
  t395 = extract<31:24>(v3119)
  t396 = extract<23:16>(v3119)
  t397 = extract<15:8>(v3119)
  t398 = extract<31:0>((v3119 + v2994))
  t399 = extract<63:56>(v3139)
  t400 = extract<55:48>(v3139)
  t401 = extract<47:40>(v3139)
  t402 = extract<39:32>(v3139)
  t403 = extract<31:24>((v3119 + v2994))
  t404 = extract<23:16>((v3119 + v2994))
  t405 = extract<15:8>((v3119 + v2994))
  t406 = (v2945 - v2967)
  t407 = ((v2993 + extract<31:0>(v3119)) + zext<?>(v3154))
  t408 = extract<31:0>(v3211)
  t409 = (v3230 & 0x7fffffff)
  t410 = extract<31:24>(v3233)
  t411 = extract<23:16>(v3233)
  t412 = extract<15:8>(v3233)
  t413 = extract<7:0>(v3233)
  t414 = (extract<31:0>(v3211) + 0xb8)
  t415 = (v3252 & 0x7fffffff)
  t416 = extract<31:0>(v3273)
  t417 = extract<63:56>(v3273)
  t418 = extract<55:48>(v3273)
  t419 = extract<47:40>(v3273)
  t420 = extract<39:32>(v3273)
  t421 = extract<31:24>(v3273)
  t422 = extract<23:16>(v3273)
  t423 = extract<15:8>(v3273)
  t424 = (v3280 & 0x7fffffff)
  t425 = extract<31:24>(v3296)
  t426 = extract<23:16>(v3296)
  t427 = extract<15:8>(v3296)
  t428 = extract<7:0>(v3296)
  t429 = (v3261 - 0xb8)
  t430 = extract<31:0>((v3326 + v3283))
  t431 = (v3328 & 0x7fffffff)
  t432 = extract<63:56>(v3351)
  t433 = extract<55:48>(v3351)
  t434 = extract<47:40>(v3351)
  t435 = extract<39:32>(v3351)
  t436 = extract<31:24>(v3351)
  t437 = extract<23:16>(v3351)
  t438 = extract<15:8>(v3351)
  t439 = ((((v3320 == 1) ? 0x1 : 0x0) & ((v3363 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3351))
  t440 = zext<?>(v3393)
  t441 = extract<63:56>(v3445)
  t442 = extract<55:48>(v3445)
  t443 = extract<47:40>(v3445)
  t444 = extract<39:32>(v3445)
  t445 = extract<31:24>(v3445)
  t446 = extract<23:16>(v3445)
  t447 = extract<15:8>(v3445)
  t448 = extract<63:56>(v3471)
  t449 = extract<55:48>(v3471)
  t450 = extract<47:40>(v3471)
  t451 = extract<39:32>(v3471)
  t452 = extract<31:24>(v3471)
  t453 = extract<23:16>(v3471)
  t454 = extract<15:8>(v3471)
  t455 = extract<63:56>(v3484)
  t456 = extract<55:48>(v3484)
  t457 = extract<47:40>(v3484)
  t458 = extract<39:32>(v3484)
  t459 = extract<31:24>(v3484)
  t460 = extract<23:16>(v3484)
  t461 = extract<15:8>(v3484)
  t462 = extract<63:56>(v3349)
  t463 = extract<55:48>(v3349)
  t464 = extract<47:40>(v3349)
  t465 = extract<39:32>(v3349)
  t466 = extract<31:24>(v3349)
  t467 = extract<23:16>(v3349)
  t468 = extract<15:8>(v3349)
  t469 = (v3575 - 0x1)
  t470 = (0xffffffff + zext<?>(v3610))
  t471 = (v3618 - extract<31:0>(v3601))
  t472 = (v3627 + zext<?>(v3645))
  t473 = extract<63:56>(v3678)
  t474 = extract<55:48>(v3678)
  t475 = extract<47:40>(v3678)
  t476 = extract<39:32>(v3678)
  t477 = extract<31:24>(v3678)
  t478 = extract<23:16>(v3678)
  t479 = extract<15:8>(v3678)
  t480 = extract<63:56>(v3774)
  t481 = extract<55:48>(v3774)
  t482 = extract<47:40>(v3774)
  t483 = extract<39:32>(v3774)
  t484 = extract<31:24>(v3774)
  t485 = extract<23:16>(v3774)
  t486 = extract<15:8>(v3774)
  t487 = (v3959 - v3966)
  t488 = (extract<31:0>(v3983) & extract<31:0>(v3908))
  t489 = extract<31:0>((0xc8 + v3518))
  t490 = (v4001 & 0x7fffffff)
  t491 = (v4006 - v3233)
  t492 = (extract<31:0>(v4022) + zext<?>(v4016))
  t493 = (v4024 & 0x7fffffff)
  t494 = (v4049 - v3296)
  t495 = extract<31:0>(v3351)
  t496 = (extract<7:0>(v3351) + zext<?>(v4059))
  t497 = zext<?>(v4076)
  t498 = extract<63:56>(v3986)
  t499 = extract<55:48>(v3986)
  t500 = extract<47:40>(v3986)
  t501 = extract<39:32>(v3986)
  t502 = extract<31:24>(v3985)
  t503 = extract<23:16>(v3985)
  t504 = extract<15:8>(v3985)
  t505 = extract<63:56>(v4688)
  t506 = extract<55:48>(v4688)
  t507 = extract<47:40>(v4688)
  t508 = extract<39:32>(v4688)
  t509 = extract<31:24>(v4688)
  t510 = extract<23:16>(v4688)
  t511 = extract<15:8>(v4688)
  t512 = extract<63:56>(v5158)
  t513 = extract<55:48>(v5158)
  t514 = extract<47:40>(v5158)
  t515 = extract<39:32>(v5158)
  t516 = extract<31:24>(v5158)
  t517 = extract<23:16>(v5158)
  t518 = extract<15:8>(v5158)
  t519 = extract<63:56>(v6913)
  t520 = extract<55:48>(v6913)
  t521 = extract<47:40>(v6913)
  t522 = extract<39:32>(v6913)
  t523 = extract<31:24>(v6913)
  t524 = extract<23:16>(v6913)
  t525 = extract<15:8>(v6913)
  t526 = extract<63:56>(v7605)
  t527 = extract<55:48>(v7605)
  t528 = extract<47:40>(v7605)
  t529 = extract<39:32>(v7605)
  t530 = extract<31:24>(v7605)
  t531 = extract<23:16>(v7605)
  t532 = extract<15:8>(v7605)
  t533 = extract<31:0>((v8477 + v8498))
  t534 = (v8500 & 0x7fffffff)
  t535 = (v3233 - v8505)
  t536 = extract<31:0>(v8537)
  t537 = (extract<31:0>(v8548) + v8539)
  t538 = (v8550 & 0x7fffffff)
  t539 = (v3296 - v8590)
  t540 = extract<63:56>(v8610)
  t541 = extract<55:48>(v8610)
  t542 = extract<47:40>(v8610)
  t543 = extract<39:32>(v8610)
  t544 = extract<31:24>(v8610)
  t545 = extract<23:16>(v8610)
  t546 = extract<15:8>(v8610)
  t547 = extract<63:56>(v8296)
  t548 = extract<55:48>(v8296)
  t549 = extract<47:40>(v8296)
  t550 = extract<39:32>(v8296)
  t551 = extract<31:24>(v8296)
  t552 = extract<23:16>(v8296)
  t553 = extract<15:8>(v8296)
  t554 = (v8539 & 0x7fffffff)
  t555 = ((((((~(v8531) & ~(v8535)) == 1) ? 0x1 : 0x0) & ((v8641 == 1) ? 0x1 : 0x0)) | (((~(v8602) & ~(v8606)) == 1) ? 0x1 : 0x0)) + v3390)
  t556 = zext<?>(v8675)
  t557 = extract<63:56>(v8715)
  t558 = extract<55:48>(v8715)
  t559 = extract<47:40>(v8715)
  t560 = extract<39:32>(v8715)
  t561 = extract<31:24>(v8715)
  t562 = extract<23:16>(v8715)
  t563 = extract<15:8>(v8715)
  t564 = extract<63:56>(v9101)
  t565 = extract<55:48>(v9101)
  t566 = extract<47:40>(v9101)
  t567 = extract<39:32>(v9101)
  t568 = extract<31:24>(v9101)
  t569 = extract<23:16>(v9101)
  t570 = extract<15:8>(v9101)
  t571 = extract<63:56>(v9193)
  t572 = extract<55:48>(v9193)
  t573 = extract<47:40>(v9193)
  t574 = extract<39:32>(v9193)
  t575 = extract<31:24>(v9193)
  t576 = extract<23:16>(v9193)
  t577 = extract<15:8>(v9193)
  t578 = extract<63:56>(v9326)
  t579 = extract<55:48>(v9326)
  t580 = extract<47:40>(v9326)
  t581 = extract<39:32>(v9326)
  t582 = extract<31:24>(v9326)
  t583 = extract<23:16>(v9326)
  t584 = extract<15:8>(v9326)
  t585 = extract<63:56>(v9411)
  t586 = extract<55:48>(v9411)
  t587 = extract<47:40>(v9411)
  t588 = extract<39:32>(v9411)
  t589 = extract<31:24>(v9411)
  t590 = extract<23:16>(v9411)
  t591 = extract<15:8>(v9411)
  t592 = extract<63:56>(v9438)
  t593 = extract<55:48>(v9438)
  t594 = extract<47:40>(v9438)
  t595 = extract<39:32>(v9438)
  t596 = extract<31:24>(v9438)
  t597 = extract<23:16>(v9438)
  t598 = extract<15:8>(v9438)
  t599 = extract<63:56>(v9503)
  t600 = extract<55:48>(v9503)
  t601 = extract<47:40>(v9503)
  t602 = extract<39:32>(v9503)
  t603 = extract<31:24>(v9503)
  t604 = extract<23:16>(v9503)
  t605 = extract<15:8>(v9503)
  t606 = extract<63:56>(v9740)
  t607 = extract<55:48>(v9740)
  t608 = extract<47:40>(v9740)
  t609 = extract<39:32>(v9740)
  t610 = extract<31:24>(v9740)
  t611 = extract<23:16>(v9740)
  t612 = extract<15:8>(v9740)
  t613 = extract<63:56>(v9744)
  t614 = extract<55:48>(v9744)
  t615 = extract<47:40>(v9744)
  t616 = extract<39:32>(v9744)
  t617 = extract<31:24>(v9744)
  t618 = extract<23:16>(v9744)
  t619 = extract<15:8>(v9744)
  t620 = extract<63:56>(v9764)
  t621 = extract<55:48>(v9764)
  t622 = extract<47:40>(v9764)
  t623 = extract<39:32>(v9764)
  t624 = extract<31:24>(v9764)
  t625 = extract<23:16>(v9764)
  t626 = extract<15:8>(v9764)
  t627 = extract<63:56>(v9760)
  t628 = extract<55:48>(v9760)
  t629 = extract<47:40>(v9760)
  t630 = extract<39:32>(v9760)
  t631 = extract<31:24>(v9760)
  t632 = extract<23:16>(v9760)
  t633 = extract<15:8>(v9760)
  t634 = extract<63:56>(v9718)
  t635 = extract<55:48>(v9718)
  t636 = extract<47:40>(v9718)
  t637 = extract<39:32>(v9718)
  t638 = extract<31:24>(v9718)
  t639 = extract<23:16>(v9718)
  t640 = extract<15:8>(v9718)
  t641 = extract<63:56>(v9752)
  t642 = extract<55:48>(v9752)
  t643 = extract<47:40>(v9752)
  t644 = extract<39:32>(v9752)
  t645 = extract<31:24>(v9752)
  t646 = extract<23:16>(v9752)
  t647 = extract<15:8>(v9752)
  t648 = extract<63:56>(v10067)
  t649 = extract<55:48>(v10067)
  t650 = extract<47:40>(v10067)
  t651 = extract<39:32>(v10067)
  t652 = extract<31:24>(v10067)
  t653 = extract<23:16>(v10067)
  t654 = extract<15:8>(v10067)
  t655 = extract<63:56>(v10064)
  t656 = extract<55:48>(v10064)
  t657 = extract<47:40>(v10064)
  t658 = extract<39:32>(v10064)
  t659 = extract<31:24>(v10064)
  t660 = extract<23:16>(v10064)
  t661 = extract<15:8>(v10064)
  t662 = extract<63:56>(v10061)
  t663 = extract<55:48>(v10061)
  t664 = extract<47:40>(v10061)
  t665 = extract<39:32>(v10061)
  t666 = extract<31:24>(v10061)
  t667 = extract<23:16>(v10061)
  t668 = extract<15:8>(v10061)
  t669 = extract<63:56>(v10055)
  t670 = extract<55:48>(v10055)
  t671 = extract<47:40>(v10055)
  t672 = extract<39:32>(v10055)
  t673 = extract<31:24>(v10055)
  t674 = extract<23:16>(v10055)
  t675 = extract<15:8>(v10055)
  t676 = extract<63:56>(v10052)
  t677 = extract<55:48>(v10052)
  t678 = extract<47:40>(v10052)
  t679 = extract<39:32>(v10052)
  t680 = extract<31:24>(v10052)
  t681 = extract<23:16>(v10052)
  t682 = extract<15:8>(v10052)
  t683 = extract<63:56>(v10049)
  t684 = extract<55:48>(v10049)
  t685 = extract<47:40>(v10049)
  t686 = extract<39:32>(v10049)
  t687 = extract<31:24>(v10049)
  t688 = extract<23:16>(v10049)
  t689 = extract<15:8>(v10049)
  t690 = extract<31:0>(v10186)
  t691 = extract<63:56>(v10165)
  t692 = extract<55:48>(v10165)
  t693 = extract<47:40>(v10165)
  t694 = extract<39:32>(v10165)
  t695 = extract<31:24>(v10165)
  t696 = extract<23:16>(v10165)
  t697 = extract<15:8>(v10165)
  t698 = (v10502 & v10487)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180222bad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18129481a: mov rbp, rsp
    rbp = v2770;

    // 0x181294824: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18129482c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181294834: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18129484d: mov r8, rcx
    r8 = v2794;

    // 0x181294850: and r8, r15
    r8 = t1;

    // 0x181294861: lea rax, [r14 + rcx]
    rax = v2794;

    // 0x181294865: mov r9, rax
    r9 = v2826;

    // 0x181294868: and r9, r15
    r9 = t2;

    // 0x18129486b: mov rsi, r14
    rsi = v2822;

    // 0x181294875: or rsi, rcx
    rsi = v2794;

    // 0x18129487b: mov rbx, rax
    rbx = v2857;

    // 0x1812948a1: or r11, r10
    r11 = v2885;

    // 0x1812948ab: lea rax, [r11 + rdx]
    rax = v2792;

    // 0x1812948af: and rax, r15
    rax = t3;

    // 0x1812948b2: lea rdi, [rdx + r11]
    rdi = v2792;

    // 0x1812948b6: add rdi, 8
    rdi = t4;

    // 0x1812948ba: and rdi, r15
    rdi = t5;

    // 0x1812948bd: shr rdx, 0x2a
    rdx = t6;

    // 0x1812948c4: mov r15, rax
    r15 = v2928;

    // 0x1812948cb: mov r13, r11
    r13 = v2908;

    // 0x1812948d5: adc edx, 0
    rdx = t7;

    // 0x1812948d8: mov r11, rbx
    r11 = v2867;

    // 0x1812948df: shr rcx, 0x2a
    rcx = t8;

    // 0x1812948ea: or eax, ecx
    rax = t9;

    // 0x1812948ef: adc r14d, ecx
    r14 = t10;

    // 0x1812948f5: sbb r14d, eax
    r14 = t11;

    // 0x1812948f8: and esi, r14d
    rsi = t12;

    // 0x1812948fb: shl esi, 4
    rsi = t13;

    // 0x181294901: adc rsi, r11
    rsi = v3078;

    // 0x181294904: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18129490c: shl r14d, 4
    r14 = t14;

    // 0x181294910: and r14d, 0x2000000
    r14 = t15;

    // 0x181294917: add r14, rsi
    r14 = t16;

    // 0x181294921: lea ecx, [r14 + rdx]
    rcx = t17;

    // 0x18129492c: adc edx, r14d
    rdx = t18;

    // 0x18129492f: shl rdx, 0x2a
    rdx = t19;

    // 0x181294933: or rdx, rdi
    rdx = t20;

    // 0x181294949: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181294955: mov r11, rsi
    r11 = v3213;

    // 0x181294961: mov eax, ecx
    rax = t21;

    // 0x181294963: and eax, ebx
    rax = t22;

    // 0x18129496d: mov rax, rcx
    rax = v3211;

    // 0x181294970: add ecx, esi
    rcx = t23;

    // 0x181294972: and ecx, ebx
    rcx = t24;

    // 0x181294974: mov rdi, rax
    rdi = v3250;

    // 0x181294977: mov r10, rax
    r10 = v3250;

    // 0x18129497a: shr rdi, 0x1f
    rdi = t25;

    // 0x18129497e: mov eax, edi
    rax = t26;

    // 0x181294980: mov r8, rdi
    r8 = v3273;

    // 0x18129498a: and eax, ebx
    rax = t27;

    // 0x181294993: setb dil
    rdi = t28;

    // 0x181294997: lea esi, [rdi + r8]
    rsi = t29;

    // 0x18129499b: mov r8, rsi
    r8 = v3329;

    // 0x18129499e: shl r8, 0x1f
    r8 = t30;

    // 0x1812949a2: or rcx, r8
    rcx = t31;

    // 0x1812949a5: mov r13, r10
    r13 = v3271;

    // 0x1812949a8: mov r14, r10
    r14 = v3271;

    // 0x1812949ab: shr r13, 0x3e
    r13 = t32;

    // 0x1812949b5: sete bl
    rbx = t33;

    // 0x1812949b8: and dil, bl
    rdi = t34;

    // 0x1812949bb: add dil, r13b
    rdi = t35;

    // 0x1812949c5: movzx esi, dil
    rsi = t36;

    // 0x1812949c9: shl rsi, 0x3e
    rsi = t37;

    // 0x1812949d7: and rcx, rax
    rcx = t38;

    // 0x1812949da: or rcx, rsi
    rcx = t39;

    // 0x1812949dd: sub rcx, rdx
    rcx = t40;

    // 0x1812949e0: imul rcx, r11
    rcx = v3420;

    // 0x1812949e4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812949ef: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1812949fb: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181294a07: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181294a13: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181294a22: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x181294a3b: add r8, r14
    r8 = t41;

    // 0x181294a3e: mov r9, r14
    r9 = v3349;

    // 0x181294a52: sub rbx, r8
    rbx = t42;

    // 0x181294a55: mov rax, r15
    rax = v3499;

    // 0x181294a65: mov rsi, rax
    rsi = v3545;

    // 0x181294a6c: mov rax, r10
    rax = v3497;

    // 0x181294a6f: neg rax
    rax = t43;

    // 0x181294a72: and rax, rdi
    rax = t44;

    // 0x181294a75: mov rcx, r15
    rcx = v3499;

    // 0x181294a78: sub rcx, r10
    rcx = t45;

    // 0x181294a7b: mov r11, r15
    r11 = v3499;

    // 0x181294a82: shr r10, 0x2a
    r10 = t46;

    // 0x181294a8d: adc edx, -1
    rdx = t47;

    // 0x181294a90: sub edx, r10d
    rdx = t48;

    // 0x181294a93: and rcx, rdi
    rcx = t49;

    // 0x181294a99: adc edx, 0
    rdx = t50;

    // 0x181294a9c: shl rdx, 0x2a
    rdx = t51;

    // 0x181294aa0: or rdx, rcx
    rdx = t52;

    // 0x181294aad: mov rsi, rdx
    rsi = v3667;

    // 0x181294ab0: mov rdi, rdx
    rdi = v3667;

    // 0x181294ab3: xor rsi, rax
    rsi = t53;

    // 0x181294ab6: imul rsi, rax
    rsi = t54;

    // 0x181294aba: mov rcx, rsi
    rcx = v3687;

    // 0x181294abd: shr rcx, 0x3c
    rcx = t55;

    // 0x181294ac1: mov rdx, rsi
    rdx = v3687;

    // 0x181294ac4: shr rdx, 0x20
    rdx = t56;

    // 0x181294ac8: shr rdx, cl
    rdx = t57;

    // 0x181294ad5: mov r14, rdi
    r14 = v3678;

    // 0x181294ad8: xor r14, r10
    r14 = t58;

    // 0x181294adb: imul r14, r10
    r14 = t59;

    // 0x181294adf: mov rcx, r14
    rcx = v3727;

    // 0x181294ae2: shr rcx, 0x3c
    rcx = t60;

    // 0x181294aed: mov r12, r14
    r12 = v3727;

    // 0x181294af0: shr r12, 0x20
    r12 = t61;

    // 0x181294af4: shr r12, cl
    r12 = t62;

    // 0x181294af7: xor rdx, rsi
    rdx = t63;

    // 0x181294afa: imul rdx, rax
    rdx = t64;

    // 0x181294afe: xor r12, r14
    r12 = t65;

    // 0x181294b01: imul r12, r10
    r12 = t66;

    // 0x181294b05: xor r12, rdx
    r12 = t67;

    // 0x181294b12: xor rsi, r12
    rsi = t68;

    // 0x181294b23: mov r10, rdi
    r10 = v3678;

    // 0x181294b26: xor r10, rax
    r10 = t69;

    // 0x181294b29: imul r10, rax
    r10 = t70;

    // 0x181294b2d: mov rcx, r10
    rcx = v3827;

    // 0x181294b30: shr rcx, 0x3c
    rcx = t71;

    // 0x181294b34: mov r14, r10
    r14 = v3827;

    // 0x181294b37: shr r14, 0x20
    r14 = t72;

    // 0x181294b3b: shr r14, cl
    r14 = t73;

    // 0x181294b3e: xor r14, r10
    r14 = t74;

    // 0x181294b41: imul r14, rax
    r14 = t75;

    // 0x181294b49: xor r14, rdx
    r14 = t76;

    // 0x181294b56: xor rcx, r14
    rcx = t77;

    // 0x181294b5b: or rcx, rsi
    rcx = t78;

    // 0x181294b5e: sete al
    rax = t79;

    // 0x181294b6b: xor rdi, rsi
    rdi = t80;

    // 0x181294b6e: imul rdi, rsi
    rdi = t81;

    // 0x181294b72: mov rcx, rdi
    rcx = v3919;

    // 0x181294b75: shr rcx, 0x3c
    rcx = t82;

    // 0x181294b79: mov r14, rdi
    r14 = v3919;

    // 0x181294b7c: shr r14, 0x20
    r14 = t83;

    // 0x181294b80: shr r14, cl
    r14 = t84;

    // 0x181294b83: xor r14, rdi
    r14 = t85;

    // 0x181294b86: imul r14, rsi
    r14 = t86;

    // 0x181294b8a: xor r14, rdx
    r14 = t87;

    // 0x181294b9c: sete dl
    rdx = t88;

    // 0x181294b9f: and edx, eax
    rdx = t89;

    // 0x181294ba8: lea r10, [rbx + rdi]
    r10 = t90;

    // 0x181294bac: imul r10, rdx
    r10 = t91;

    // 0x181294bb0: lea r14d, [r9 + 0xc8]
    r14 = t92;

    // 0x181294bbc: and r14d, esi
    r14 = t93;

    // 0x181294bc3: mov rax, qword ptr [rbp - 0xb8]
    rax = v3273;

    // 0x181294bca: adc eax, 0
    rax = t94;

    // 0x181294bcd: mov ecx, eax
    rcx = t94;

    // 0x181294bcf: shl rax, 0x1f
    rax = t95;

    // 0x181294bd3: or r14, rax
    r14 = t96;

    // 0x181294bd6: and ecx, esi
    rcx = t97;

    // 0x181294bdb: mov eax, r13d
    rax = t98;

    // 0x181294bde: adc al, 0
    rax = t99;

    // 0x181294be0: movzx esi, al
    rsi = t100;

    // 0x181294be3: shl rsi, 0x3e
    rsi = t101;

    // 0x181294bf1: and r14, rax
    r14 = t102;

    // 0x181294bfe: mov r13, r15
    r13 = v3499;

    // 0x181294c01: xor r13, r12
    r13 = v4096;

    // 0x181294c08: mov rcx, r13
    rcx = v4107;

    // 0x181294c0f: mov rax, r13
    rax = v4107;

    // 0x181294c16: shr rax, cl
    rax = v4122;

    // 0x181294c19: or r14, rsi
    r14 = t103;

    // 0x181294c2d: mov r12, r15
    r12 = v3499;

    // 0x181294c30: xor r12, rsi
    r12 = v4154;

    // 0x181294c37: mov rcx, r12
    rcx = v4165;

    // 0x181294c3e: mov r9, r12
    r9 = v4165;

    // 0x181294c69: mov r12, r15
    r12 = v3499;

    // 0x181294c6c: xor r12, rax
    r12 = v4221;

    // 0x181294c73: mov rcx, r12
    rcx = v4232;

    // 0x181294c7a: mov r13, r12
    r13 = v4232;

    // 0x181294ca4: or rcx, rsi
    rcx = v4214;

    // 0x181294cb4: mov r12, r15
    r12 = v3499;

    // 0x181294cb7: xor r12, rsi
    r12 = v4315;

    // 0x181294cbe: mov rcx, r12
    rcx = v4326;

    // 0x181294cc5: mov r13, r12
    r13 = v4326;

    // 0x181294cf4: mov r12, rdi
    r12 = v3993;

    // 0x181294cf7: mov rax, rdi
    rax = v3993;

    // 0x181294cfa: sub rax, r14
    rax = t104;

    // 0x181294cfd: add r14, rbx
    r14 = t105;

    // 0x181294d00: imul rax, rcx
    rax = v4409;

    // 0x181294d04: add r14, rax
    r14 = t106;

    // 0x181294d07: sub r14, r10
    r14 = t107;

    // 0x181294d0a: add r10, r8
    r10 = t108;

    // 0x181294d0d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3213;

    // 0x181294d11: imul r14, rdi
    r14 = v4437;

    // 0x181294d15: add r10, r14
    r10 = t109;

    // 0x181294d2a: mov rax, rsi
    rax = v4469;

    // 0x181294d4f: or rsi, rcx
    rsi = v4495;

    // 0x181294d52: mov rcx, r12
    rcx = v4405;

    // 0x181294d58: imul rcx, rdx
    rcx = t110;

    // 0x181294d63: mov r8, rax
    r8 = v4553;

    // 0x181294d69: add rsi, rcx
    rsi = t111;

    // 0x181294d6c: sub r8, rcx
    r8 = t112;

    // 0x181294d6f: imul r8, rdi
    r8 = v4573;

    // 0x181294d8a: or r11, rcx
    r11 = v4589;

    // 0x181294d8d: mov r9, r12
    r9 = v4405;

    // 0x181294d90: mov rcx, r12
    rcx = v4405;

    // 0x181294d96: imul rcx, rdx
    rcx = t113;

    // 0x181294d9a: mov rbx, rdx
    rbx = v3986;

    // 0x181294da4: lea rdx, [rcx + r11]
    rdx = t114;

    // 0x181294da8: sub rax, rcx
    rax = t115;

    // 0x181294dab: imul rax, rdi
    rax = v4665;

    // 0x181294db2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3139;

    // 0x181294db6: shl r10, 0x2a
    r10 = t116;

    // 0x181294dba: add r10, qword ptr [rbp - 0x28]
    r10 = t117;

    // 0x181294dbe: mov rdi, r12
    rdi = v4405;

    // 0x181294dc1: sub rdi, r10
    rdi = t118;

    // 0x181294dd3: mov r13, r8
    r13 = v4585;

    // 0x181294e0d: mov rdx, r13
    rdx = v4827;

    // 0x181294e10: xor rdx, rax
    rdx = v4834;

    // 0x181294e17: mov rcx, rdx
    rcx = v4845;

    // 0x181294e1e: mov rsi, rdx
    rsi = v4845;

    // 0x181294e2f: mov r8, rsi
    r8 = v4881;

    // 0x181294e3c: mov rdx, r13
    rdx = v4827;

    // 0x181294e3f: xor rdx, rax
    rdx = v4887;

    // 0x181294e46: mov rcx, rdx
    rcx = v4898;

    // 0x181294e4d: mov rsi, rdx
    rsi = v4898;

    // 0x181294e61: mov r11, r8
    r11 = v4885;

    // 0x181294e7b: mov rsi, r13
    rsi = v4827;

    // 0x181294e82: xor rsi, rax
    rsi = v4956;

    // 0x181294e89: mov rcx, rsi
    rcx = v4978;

    // 0x181294e90: mov r8, rsi
    r8 = v4978;

    // 0x181294eb7: or rcx, rdx
    rcx = v4949;

    // 0x181294ec7: mov rsi, r13
    rsi = v4827;

    // 0x181294eca: xor rsi, rdx
    rsi = v5061;

    // 0x181294ed1: mov rcx, rsi
    rcx = v5072;

    // 0x181294ed8: mov r8, rsi
    r8 = v5072;

    // 0x181294edf: shr r8, cl
    r8 = v5087;

    // 0x181294f07: or rcx, rbx
    rcx = t119;

    // 0x181294f0a: imul rcx, rdi
    rcx = t120;

    // 0x181294f0e: mov r8, rcx
    r8 = v5158;

    // 0x181294f33: mov rdx, r15
    rdx = v3499;

    // 0x181294f50: mov r13, rdx
    r13 = v5208;

    // 0x181294f56: mov rsi, rdx
    rsi = v5247;

    // 0x181294f60: mov rsi, r15
    rsi = v3499;

    // 0x181294f63: mov rbx, r15
    rbx = v3499;

    // 0x181294fb0: sub r12, r10
    r12 = t121;

    // 0x181294fb3: sub r12, r8
    r12 = t122;

    // 0x181294fb6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4469;

    // 0x181294fba: mov rax, rdx
    rax = v5407;

    // 0x181294fce: mov r11, rdx
    r11 = v5407;

    // 0x181295009: mov rsi, r13
    rsi = v5245;

    // 0x181295072: mov rax, qword ptr [rbp - 0x60]
    rax = v3499;

    // 0x181295081: mov r15, qword ptr [rbp - 0x68]
    r15 = v4469;

    // 0x1812950b4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5245;

    // 0x18129510b: or r9, r13
    r9 = v5962;

    // 0x181295123: or r9, rax
    r9 = v5978;

    // 0x181295130: mov rsi, r9
    rsi = v5994;

    // 0x181295133: xor rsi, rdx
    rsi = v6001;

    // 0x18129513a: mov rcx, rsi
    rcx = v6012;

    // 0x181295141: mov rax, rsi
    rax = v6012;

    // 0x181295155: mov r10, r9
    r10 = v5994;

    // 0x181295158: xor r10, r8
    r10 = v6041;

    // 0x18129515f: mov rcx, r10
    rcx = v6052;

    // 0x181295166: mov r11, r10
    r11 = v6052;

    // 0x181295198: mov r8, r9
    r8 = v5994;

    // 0x18129519b: xor r8, rsi
    r8 = v6119;

    // 0x1812951a2: mov rcx, r8
    rcx = v6130;

    // 0x1812951a9: mov r10, r8
    r10 = v6130;

    // 0x1812951d7: xor r9, rdx
    r9 = v6193;

    // 0x1812951de: mov rcx, r9
    rcx = v6202;

    // 0x1812951e5: mov rsi, r9
    rsi = v6202;

    // 0x181295219: mov rax, qword ptr [rbp - 0x10]
    rax = v4688;

    // 0x18129521d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5158;

    // 0x181295221: lea rax, [rsi + rax]
    rax = t123;

    // 0x181295227: setne sil
    rsi = t124;

    // 0x18129522b: and sil, dl
    rsi = t124;

    // 0x18129522e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3101;

    // 0x181295244: or rcx, qword ptr [rbp - 0x30]
    rcx = v6344;

    // 0x181295248: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5372;

    // 0x18129524d: add rcx, r12
    rcx = t125;

    // 0x181295250: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6368;

    // 0x181295263: mov rsi, rax
    rsi = v6380;

    // 0x181295266: mov r10, rax
    r10 = v6380;

    // 0x181295269: xor rsi, rdx
    rsi = v6382;

    // 0x181295270: mov rcx, rsi
    rcx = v6395;

    // 0x181295277: mov rax, rsi
    rax = v6395;

    // 0x18129528b: mov r8, r10
    r8 = v6386;

    // 0x18129528e: xor r8, rdi
    r8 = v6424;

    // 0x181295295: mov rcx, r8
    rcx = v6435;

    // 0x18129529c: mov r9, r8
    r9 = v6435;

    // 0x1812952be: mov rdi, r10
    rdi = v6386;

    // 0x1812952c1: xor rdi, rsi
    rdi = v6486;

    // 0x1812952c8: mov rcx, rdi
    rcx = v6497;

    // 0x1812952cf: mov rdx, rdi
    rdx = v6497;

    // 0x1812952ed: mov rdi, r10
    rdi = v6386;

    // 0x1812952f0: mov r11, r10
    r11 = v6386;

    // 0x1812952f7: xor rdi, rsi
    rdi = v6544;

    // 0x1812952fe: mov rcx, rdi
    rcx = v6568;

    // 0x181295305: mov r8, rdi
    r8 = v6568;

    // 0x18129535d: mov r8, r11
    r8 = v6548;

    // 0x181295360: xor r8, rsi
    r8 = v6677;

    // 0x181295367: mov rcx, r8
    rcx = v6688;

    // 0x18129536e: mov r9, r8
    r9 = v6688;

    // 0x181295399: mov rsi, rax
    rsi = v6749;

    // 0x1812953aa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4827;

    // 0x1812953ae: xor rdi, rax
    rdi = v6769;

    // 0x1812953b5: mov rcx, rdi
    rcx = v6780;

    // 0x1812953bc: mov rdx, rdi
    rdx = v6780;

    // 0x1812953dc: mov rax, rdx
    rax = v6820;

    // 0x1812953df: sub rax, r10
    rax = v6842;

    // 0x1812953ec: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3678;

    // 0x1812953f0: xor rdx, rsi
    rdx = t126;

    // 0x1812953f3: imul rdx, rsi
    rdx = t127;

    // 0x1812953f7: mov rcx, rdx
    rcx = v6863;

    // 0x1812953fa: shr rcx, 0x3c
    rcx = t128;

    // 0x1812953fe: mov rdi, rdx
    rdi = v6863;

    // 0x181295401: shr rdi, 0x20
    rdi = t129;

    // 0x181295405: shr rdi, cl
    rdi = t130;

    // 0x181295415: xor rdi, rdx
    rdi = t131;

    // 0x181295418: imul rdi, rsi
    rdi = t132;

    // 0x18129541c: xor rdi, qword ptr [rbp - 0x58]
    rdi = t133;

    // 0x181295424: imul rbx, qword ptr [rbp - 0x28]
    rbx = v6894;

    // 0x181295429: lea r15, [r10 + rbx]
    r15 = v6931;

    // 0x18129542d: mov rax, rdi
    rax = v6913;

    // 0x181295430: sub rax, r15
    rax = t134;

    // 0x18129543d: add rdi, rax
    rdi = t135;

    // 0x181295440: imul rdi, qword ptr [rbp - 0x70]
    rdi = t136;

    // 0x181295452: sub r8, rdi
    r8 = t137;

    // 0x18129545f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2796;

    // 0x181295466: mov r14, r9
    r14 = v6981;

    // 0x181295469: xor r14, r11
    r14 = v6979;

    // 0x181295470: mov rcx, r14
    rcx = v6992;

    // 0x181295477: mov rsi, r14
    rsi = v6992;

    // 0x18129548e: mov rax, r9
    rax = v6981;

    // 0x181295491: xor rax, r12
    rax = v7028;

    // 0x181295498: mov rcx, rax
    rcx = v7039;

    // 0x18129549f: mov r14, rax
    r14 = v7039;

    // 0x1812954c1: mov r11, r9
    r11 = v6981;

    // 0x1812954c4: xor r11, rax
    r11 = v7090;

    // 0x1812954cb: mov rcx, r11
    rcx = v7101;

    // 0x1812954d2: mov r12, r11
    r12 = v7101;

    // 0x181295500: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3101;

    // 0x181295507: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3213;

    // 0x18129550e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6344;

    // 0x18129551d: or r11, r14
    r11 = v7188;

    // 0x181295520: mov r13, r14
    r13 = v7172;

    // 0x181295527: imul r8, r11
    r8 = v6971;

    // 0x18129553b: mov r14, r9
    r14 = v6981;

    // 0x18129553e: xor r14, r11
    r14 = v7234;

    // 0x181295545: mov rcx, r14
    rcx = v7245;

    // 0x18129554c: mov r12, r14
    r12 = v7245;

    // 0x18129557c: mov r12, rcx
    r12 = v7315;

    // 0x18129558d: xor r9, rax
    r9 = v7335;

    // 0x181295594: mov rcx, r9
    rcx = v7344;

    // 0x18129559b: mov r14, r9
    r14 = v7344;

    // 0x1812955b2: sub r14, rdi
    r14 = t138;

    // 0x1812955b5: sub r14, r8
    r14 = t139;

    // 0x1812955c2: add rax, r14
    rax = t140;

    // 0x1812955c5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4387;

    // 0x1812955d5: mov r11, qword ptr [rbp - 0x60]
    r11 = v3499;

    // 0x1812955d9: xor r11, rdx
    r11 = v7434;

    // 0x1812955e0: mov rcx, r11
    rcx = v7445;

    // 0x1812955e7: mov r14, r11
    r14 = v7445;

    // 0x181295606: sub r14, rdi
    r14 = t141;

    // 0x181295609: sub r14, r8
    r14 = t142;

    // 0x18129560c: sub r14, rax
    r14 = v7512;

    // 0x181295619: add rcx, r14
    rcx = t143;

    // 0x18129561c: add r10, qword ptr [rbp - 0x98]
    r10 = v3432;

    // 0x181295626: add r10, rdi
    r10 = t144;

    // 0x181295629: add r10, r8
    r10 = t145;

    // 0x18129562c: add r10, rax
    r10 = v7562;

    // 0x181295639: add rax, r10
    rax = t146;

    // 0x18129563c: imul rcx, rsi
    rcx = v7530;

    // 0x181295640: mov r15, rsi
    r15 = v7427;

    // 0x181295647: add rax, rcx
    rax = t147;

    // 0x181295658: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4585;

    // 0x181295663: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6749;

    // 0x181295679: add rcx, rax
    rcx = v7628;

    // 0x181295698: add rdi, rax
    rdi = v7654;

    // 0x1812956a5: mov rax, qword ptr [rbp - 0xe0]
    rax = v3445;

    // 0x1812956ac: imul rdx, rax
    rdx = t148;

    // 0x1812956b0: lea rsi, [rdi + rax]
    rsi = v7674;

    // 0x1812956b4: mov r8, qword ptr [rbp - 0x28]
    r8 = v5133;

    // 0x1812956b8: imul r8, rsi
    r8 = v7680;

    // 0x1812956bc: add rdx, rdi
    rdx = v7676;

    // 0x1812956bf: sub rdx, r8
    rdx = t149;

    // 0x1812956c2: imul rdx, qword ptr [rbp - 0x70]
    rdx = t150;

    // 0x1812956c7: add rdx, r8
    rdx = t151;

    // 0x1812956ca: add rcx, rdx
    rcx = v7708;

    // 0x1812956cd: mov rax, qword ptr [rbp - 0x50]
    rax = v6386;

    // 0x181295703: mov rbx, rax
    rbx = v7724;

    // 0x181295721: mov r12, r14
    r12 = v7828;

    // 0x181295728: or r10, r12
    r10 = v7838;

    // 0x181295768: sub r10, rdx
    r10 = t152;

    // 0x18129576b: add r8, rdi
    r8 = v7664;

    // 0x18129576e: add r8, r10
    r8 = v7947;

    // 0x181295775: imul r8, r13
    r8 = v7963;

    // 0x181295779: add rcx, r8
    rcx = t153;

    // 0x18129577c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3499;

    // 0x18129579e: mov r13, r11
    r13 = v7994;

    // 0x1812957c2: mov r9, rax
    r9 = v8085;

    // 0x1812957c9: or r10, r9
    r10 = v8095;

    // 0x1812957cc: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5245;

    // 0x181295801: add r9, rdi
    r9 = v7664;

    // 0x181295807: sub r10, rdx
    r10 = t152;

    // 0x18129580a: add r9, r10
    r9 = v8210;

    // 0x18129580d: sub rsi, rdx
    rsi = t154;

    // 0x181295810: sub r9, r8
    r9 = t155;

    // 0x181295813: sub rsi, r8
    rsi = t156;

    // 0x181295816: mov r12, qword ptr [rbp - 0x48]
    r12 = v7315;

    // 0x18129581a: mov rax, qword ptr [rbp - 0x10]
    rax = v7188;

    // 0x18129581e: or rax, r12
    rax = v8252;

    // 0x181295825: imul r9, rax
    r9 = v8234;

    // 0x181295829: add rcx, r9
    rcx = t157;

    // 0x18129582c: sub rsi, r9
    rsi = t158;

    // 0x18129582f: imul rsi, r15
    rsi = v8284;

    // 0x181295833: add rsi, rcx
    rsi = t159;

    // 0x181295836: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3471;

    // 0x18129583d: sub rbx, r13
    rbx = v8304;

    // 0x181295840: mov r14, qword ptr [rbp - 0x70]
    r14 = v3986;

    // 0x181295844: imul rbx, r14
    rbx = t160;

    // 0x181295852: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3101;

    // 0x181295859: add rbx, r13
    rbx = v8316;

    // 0x18129585c: sub rax, rbx
    rax = t161;

    // 0x181295869: add rdi, rax
    rdi = t162;

    // 0x181295876: mov r10, r13
    r10 = v8040;

    // 0x181295879: mov r11, r13
    r11 = v8040;

    // 0x18129587c: xor r10, r8
    r10 = v8357;

    // 0x181295883: mov rcx, r10
    rcx = v8370;

    // 0x18129588a: mov r9, r10
    r9 = v8370;

    // 0x18129589e: xor r11, rax
    r11 = v8399;

    // 0x1812958a5: mov rcx, r11
    rcx = v8408;

    // 0x1812958ac: mov rdx, r11
    rdx = v8408;

    // 0x1812958e1: mov r13, qword ptr [rbp - 0x58]
    r13 = v7201;

    // 0x1812958e5: or r13, r12
    r13 = v8485;

    // 0x1812958e8: imul rdi, r13
    rdi = v8349;

    // 0x1812958ec: mov rax, qword ptr [rbp - 0xe8]
    rax = v3349;

    // 0x1812958f3: lea ecx, [r8 + rax]
    rcx = t163;

    // 0x1812958fd: and ecx, r9d
    rcx = t164;

    // 0x181295900: mov r11, r8
    r11 = v8477;

    // 0x18129590d: seta r10b
    r10 = t165;

    // 0x181295911: add r11d, r10d
    r11 = t166;

    // 0x181295914: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3273;

    // 0x18129591b: add r12d, r11d
    r12 = t167;

    // 0x18129591e: mov eax, r12d
    rax = t167;

    // 0x181295921: shl r12, 0x1f
    r12 = t168;

    // 0x181295925: or rcx, r12
    rcx = t169;

    // 0x18129592c: add r8b, byte ptr [rbp - 0xf0]
    r8 = t170;

    // 0x181295933: and eax, r9d
    rax = t171;

    // 0x18129593f: mov r9, qword ptr [rbp - 0x100]
    r9 = v2673;

    // 0x181295946: mov rax, qword ptr [rbp - 0x20]
    rax = v7605;

    // 0x181295951: seta al
    rax = t172;

    // 0x18129595b: sete sil
    rsi = t173;

    // 0x18129595f: and r10b, sil
    r10 = t174;

    // 0x181295962: or r10b, al
    r10 = t175;

    // 0x181295965: add r10b, r8b
    r10 = t176;

    // 0x181295968: add rdi, rbx
    rdi = t177;

    // 0x18129596b: movzx eax, r10b
    rax = t178;

    // 0x18129596f: shl rax, 0x3e
    rax = t179;

    // 0x18129597d: and rcx, r12
    rcx = t180;

    // 0x181295980: sub rcx, rdi
    rcx = t181;

    // 0x181295983: add rcx, rax
    rcx = t182;

    // 0x181295986: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8703;

    // 0x18129598b: add rcx, rdi
    rcx = t183;

    // 0x181295992: mov r11, qword ptr [rbp - 0x68]
    r11 = v5733;

    // 0x18129599d: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2792;

    // 0x1812959a4: imul r14, rdi
    r14 = t184;

    // 0x1812959b2: imul rax, r14
    rax = t185;

    // 0x1812959c1: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5837;

    // 0x1812959cc: mov rsi, rcx
    rsi = v8782;

    // 0x1812959d3: or r11, rsi
    r11 = v8744;

    // 0x1812959ea: imul rcx, r14
    rcx = t186;

    // 0x1812959f1: mov r14b, byte ptr [rbp - 1]
    r14 = t187;

    // 0x181295a03: sub rcx, rdi
    rcx = t188;

    // 0x181295a06: add r11, rcx
    r11 = t189;

    // 0x181295a09: add r11, rsi
    r11 = v8856;

    // 0x181295a0c: mov rsi, rbx
    rsi = v8780;

    // 0x181295a13: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5752;

    // 0x181295a1a: or r10, rsi
    r10 = v8874;

    // 0x181295a28: add r10, rcx
    r10 = v8848;

    // 0x181295a2b: add r10, rsi
    r10 = v8906;

    // 0x181295a3b: add rsi, rcx
    rsi = t190;

    // 0x181295a3e: mov rcx, r11
    rcx = v8864;

    // 0x181295a41: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8939;

    // 0x181295a46: sub r10, rcx
    r10 = t191;

    // 0x181295a49: imul r10, qword ptr [rbp - 0x10]
    r10 = v8945;

    // 0x181295a4e: sub rsi, rcx
    rsi = t192;

    // 0x181295a51: sub rsi, r10
    rsi = t193;

    // 0x181295a5e: add rdx, rsi
    rdx = t194;

    // 0x181295a61: add rax, rdi
    rax = t195;

    // 0x181295a64: add rax, rcx
    rax = t196;

    // 0x181295a67: add rax, r10
    rax = t197;

    // 0x181295a7b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6749;

    // 0x181295a9f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6386;

    // 0x181295ac3: mov r15, qword ptr [rbp - 0x30]
    r15 = v7427;

    // 0x181295ac7: imul rdx, r15
    rdx = v8975;

    // 0x181295acb: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3101;

    // 0x181295ad5: add r11, rsi
    r11 = v9035;

    // 0x181295ad8: sub r14, rsi
    r14 = v9049;

    // 0x181295ae0: add rax, rdx
    rax = t198;

    // 0x181295aea: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3484;

    // 0x181295af1: sub rsi, rdx
    rsi = t199;

    // 0x181295af4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3499;

    // 0x181295af8: mov rax, rdi
    rax = v9130;

    // 0x181295afe: imul rsi, qword ptr [rbp - 0x40]
    rsi = v9122;

    // 0x181295b03: add rsi, rdx
    rsi = t200;

    // 0x181295b06: sub rax, rsi
    rax = t201;

    // 0x181295b09: imul rax, qword ptr [rbp - 0x10]
    rax = v9153;

    // 0x181295b0e: sub rdi, rsi
    rdi = t201;

    // 0x181295b11: add rsi, rax
    rsi = t202;

    // 0x181295b14: sub rdi, rax
    rdi = t203;

    // 0x181295b17: imul rdi, r15
    rdi = v9181;

    // 0x181295b1b: add rdi, rsi
    rdi = t204;

    // 0x181295b25: mov rax, qword ptr [rbp - 0x120]
    rax = v3119;

    // 0x181295b2c: shl rax, 0x2a
    rax = t205;

    // 0x181295b30: add rax, qword ptr [rbp - 0x128]
    rax = v9214;

    // 0x181295b37: mov rcx, rax
    rcx = v9221;

    // 0x181295b44: imul rax, rcx
    rax = t206;

    // 0x181295b48: add rax, r14
    rax = v9233;

    // 0x181295b4b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2822;

    // 0x181295b52: add rcx, r14
    rcx = v9084;

    // 0x181295b55: add r14, qword ptr [rbp - 0xb0]
    r14 = v2796;

    // 0x181295b5c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5133;

    // 0x181295b60: imul rax, rdi
    rax = v9237;

    // 0x181295b64: add r11, rax
    r11 = v9265;

    // 0x181295b67: sub rcx, rax
    rcx = t207;

    // 0x181295b6a: sub r14, rax
    r14 = t207;

    // 0x181295b6d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3986;

    // 0x181295b71: imul rcx, rsi
    rcx = t208;

    // 0x181295b75: add r11, rcx
    r11 = t209;

    // 0x181295b78: sub r14, rcx
    r14 = t210;

    // 0x181295b7e: imul r13, r14
    r13 = v9307;

    // 0x181295b82: add r13, r11
    r13 = t211;

    // 0x181295b8c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6820;

    // 0x181295b93: sub rcx, r8
    rcx = v9345;

    // 0x181295ba3: imul rax, rdi
    rax = v9357;

    // 0x181295ba7: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3432;

    // 0x181295bae: add r8, rdx
    r8 = v9369;

    // 0x181295bce: imul rax, rsi
    rax = t212;

    // 0x181295bd2: add rcx, rax
    rcx = t213;

    // 0x181295be6: imul rax, rsi
    rax = t214;

    // 0x181295bf4: add rcx, rax
    rcx = t215;

    // 0x181295bfe: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6633;

    // 0x181295c05: mov r8, qword ptr [rbp - 0x80]
    r8 = v6913;

    // 0x181295c09: sub r8, rcx
    r8 = t216;

    // 0x181295c16: add rax, r8
    rax = t217;

    // 0x181295c1c: mov rdx, rcx
    rdx = v9479;

    // 0x181295c2c: imul rax, rsi
    rax = t218;

    // 0x181295c30: add rcx, rax
    rcx = t219;

    // 0x181295c3a: add r12, qword ptr [rbp - 0x118]
    r12 = v3458;

    // 0x181295c4b: add rax, r10
    rax = v9530;

    // 0x181295c4e: imul rax, rdi
    rax = v9532;

    // 0x181295c62: imul rcx, rsi
    rcx = t220;

    // 0x181295c66: sub r10, rcx
    r10 = t221;

    // 0x181295c73: add rdx, r10
    rdx = t222;

    // 0x181295c76: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9576;

    // 0x181295c7b: sub r10, rdx
    r10 = t223;

    // 0x181295c88: add rsi, r10
    rsi = t224;

    // 0x181295c90: sub r10, rsi
    r10 = v9588;

    // 0x181295c9d: add r8, r10
    r8 = t225;

    // 0x181295ca0: imul r8, r15
    r8 = v9620;

    // 0x181295ca7: add rax, rcx
    rax = t226;

    // 0x181295caa: add rax, rdx
    rax = t227;

    // 0x181295cad: add rax, rsi
    rax = v9648;

    // 0x181295cb0: add rax, r8
    rax = t228;

    // 0x181295cbd: add rcx, rax
    rcx = t229;

    // 0x181295cc0: add rcx, qword ptr [rbp - 0x20]
    rcx = t230;

    // 0x181295cc4: mov r12, r9
    r12 = v8608;

    // 0x181295cce: pop rbp
    rbp = v2057;

    // 0x1803c1b47: mov rsp, r12
    rsp = v9690;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8296;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8715;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9101;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9193;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v9326;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180142205: mov rsi, rcx
    rsi = v9732;

    // 0x18014221c: mov r8, rdx
    r8 = v9734;

    // 0x18014221f: imul r8, rax
    r8 = t231;

    // 0x180142223: mov r15, r8
    r15 = v9896;

    // 0x180142226: shr r15, 0x20
    r15 = t232;

    // 0x18014222a: mov rcx, r8
    rcx = v9896;

    // 0x18014222d: shr rcx, 0x3c
    rcx = t233;

    // 0x180142231: shr r15, cl
    r15 = t234;

    // 0x180142234: xor r15, r8
    r15 = t235;

    // 0x180142237: imul r15, rax
    r15 = t236;

    // 0x18014223b: xor r15, rdx
    r15 = t237;

    // 0x180142259: imul rax, r15
    rax = t238;

    // 0x180142267: xor rdi, rdx
    rdi = t239;

    // 0x18014226a: xor rdi, rax
    rdi = t240;

    // 0x180142277: imul rax, r15
    rax = t241;

    // 0x180142285: xor rbx, rax
    rbx = t242;

    // 0x1801422d0: imul r15, r14
    r15 = t243;

    // 0x1801422db: sub rax, r15
    rax = t244;

    // 0x1801422de: mov rcx, rdi
    rcx = v9975;

    // 0x1801422e1: mov rdx, rbx
    rdx = v9990;

    // 0x1801422e8: pop rbx
    rbx = v9752;

    // 0x1801422e9: pop rdi
    rdi = v9718;

    // 0x1801422ea: pop rsi
    rsi = v9760;

    // 0x1801422eb: pop r12
    r12 = v9754;

    // 0x1801422ed: pop r13
    r13 = v9764;

    // 0x1801422ef: pop r14
    r14 = v9744;

    // 0x1801422f1: pop r15
    r15 = v9740;

    // 0x180185f47: mov rsi, r9
    rsi = v10016;

    // 0x180185f4a: mov rdi, rcx
    rdi = v10037;

    // 0x180185f57: mov r15, rcx
    r15 = v10037;

    // 0x180185f5a: imul r15, r14
    r15 = t245;

    // 0x180185f5e: mov r13, r15
    r13 = v10171;

    // 0x180185f61: shr r13, 0x20
    r13 = t246;

    // 0x180185f65: mov rbx, r15
    rbx = v10171;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t247;

    // 0x180185f6c: mov r12, r13
    r12 = v10177;

    // 0x180185f6f: mov ecx, ebx
    rcx = t248;

    // 0x180185f71: shr r12, cl
    r12 = t249;

    // 0x180185f74: xor r12, r15
    r12 = t250;

    // 0x180185f77: imul r12, r14
    r12 = t251;

    // 0x180185f7b: xor r12, rdi
    r12 = t252;

    // 0x180185f82: or rsi, r8
    rsi = v10009;

    // 0x180185f97: mov ecx, ebx
    rcx = t253;

    // 0x180185f99: shr r13, cl
    r13 = t254;

    // 0x180185f9c: xor r15, r13
    r15 = t255;

    // 0x180185f9f: imul r15, r14
    r15 = t256;

    // 0x180185fa3: xor r15, rdi
    r15 = t257;

    // 0x180185fb0: imul rax, r12
    rax = t258;

    // 0x180185fbb: neg rax
    rax = t259;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t260;

    // 0x180185fd7: neg rax
    rax = t261;

    // 0x180185fe8: imul rax, r12
    rax = t262;

    // 0x180185ff3: neg rax
    rax = t263;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t264;

    // 0x18018600f: neg rax
    rax = t265;

    // 0x180186020: imul rax, r15
    rax = t266;

    // 0x18018602e: xor r8, rdi
    r8 = t267;

    // 0x180186031: xor r8, rax
    r8 = t268;

    // 0x18018603e: imul rax, r12
    rax = t269;

    // 0x180186049: sub r9, rax
    r9 = t270;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef80;

    // 0x18000fb79: mov r11, rdx
    r11 = v10336;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10300;

    // 0x18000fb89: mov rdx, r8
    rdx = v10353;

    // 0x18000fb8c: imul rdx, rax
    rdx = t271;

    // 0x18000fb90: mov r10, rdx
    r10 = v10432;

    // 0x18000fb93: shr r10, 0x20
    r10 = t272;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10432;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t273;

    // 0x18000fb9e: shr r10, cl
    r10 = t274;

    // 0x18000fba1: xor r10, rdx
    r10 = t275;

    // 0x18000fba4: imul r10, rax
    r10 = t276;

    // 0x18000fba8: xor r10, r8
    r10 = t277;

    // 0x18000fbb5: imul rax, r10
    rax = t278;

    // 0x18000fbc3: xor rcx, rax
    rcx = t279;

    // 0x18000fbd0: imul rax, r10
    rax = t280;

    // 0x18000fbde: xor r8, rax
    r8 = t281;

    // 0x18000fbeb: imul rax, r10
    rax = t282;

    // 0x18000fbf9: xor rsi, rax
    rsi = t283;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10487;

    // 0x18000fc04: mov rax, r10
    rax = v10524;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee7f = t291;
    *(uint8_t*)0x7fff001fee7e = t292;
    *(uint8_t*)0x7fff001fee7d = t293;
    *(uint8_t*)0x7fff001fee7c = t294;
    *(uint8_t*)0x7fff001fee7b = t295;
    *(uint8_t*)0x7fff001fee7a = t296;
    *(uint8_t*)0x7fff001fee79 = t297;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001feebf = t305;
    *(uint8_t*)0x7fff001feebe = t306;
    *(uint8_t*)0x7fff001feebd = t307;
    *(uint8_t*)0x7fff001feebc = t308;
    *(uint8_t*)0x7fff001feebb = t309;
    *(uint8_t*)0x7fff001feeba = t310;
    *(uint8_t*)0x7fff001feeb9 = t311;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t312;
    *(uint8_t*)0x7fff001feec6 = t313;
    *(uint8_t*)0x7fff001feec5 = t314;
    *(uint8_t*)0x7fff001feec4 = t315;
    *(uint8_t*)0x7fff001feec3 = t316;
    *(uint8_t*)0x7fff001feec2 = t317;
    *(uint8_t*)0x7fff001feec1 = t318;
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
    *(uint8_t*)0x7fff001feee7 = t319;
    *(uint8_t*)0x7fff001feee6 = t320;
    *(uint8_t*)0x7fff001feee5 = t321;
    *(uint8_t*)0x7fff001feee4 = t322;
    *(uint8_t*)0x7fff001feee3 = t323;
    *(uint8_t*)0x7fff001feee2 = t324;
    *(uint8_t*)0x7fff001feee1 = t325;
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
    *(uint8_t*)0x7fff001feeff = t326;
    *(uint8_t*)0x7fff001feefe = t327;
    *(uint8_t*)0x7fff001feefd = t328;
    *(uint8_t*)0x7fff001feefc = t329;
    *(uint8_t*)0x7fff001feefb = t330;
    *(uint8_t*)0x7fff001feefa = t331;
    *(uint8_t*)0x7fff001feef9 = t332;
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
    *(uint8_t*)0x7fff001fef0f = t333;
    *(uint8_t*)0x7fff001fef0e = t334;
    *(uint8_t*)0x7fff001fef0d = t335;
    *(uint8_t*)0x7fff001fef0c = t336;
    *(uint8_t*)0x7fff001fef0b = t337;
    *(uint8_t*)0x7fff001fef0a = t338;
    *(uint8_t*)0x7fff001fef09 = t339;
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
    *(uint8_t*)0x7fff001fef37 = t340;
    *(uint8_t*)0x7fff001fef36 = t341;
    *(uint8_t*)0x7fff001fef35 = t342;
    *(uint8_t*)0x7fff001fef34 = t343;
    *(uint8_t*)0x7fff001fef33 = t344;
    *(uint8_t*)0x7fff001fef32 = t345;
    *(uint8_t*)0x7fff001fef31 = t346;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef7f = t354;
    *(uint8_t*)0x7fff001fef7e = t355;
    *(uint8_t*)0x7fff001fef7d = t356;
    *(uint8_t*)0x7fff001fef7c = t357;
    *(uint8_t*)0x7fff001fef7b = t358;
    *(uint8_t*)0x7fff001fef7a = t359;
    *(uint8_t*)0x7fff001fef79 = t360;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t361;
    *(uint8_t*)0x7fff001fefbe = t362;
    *(uint8_t*)0x7fff001fefbd = t363;
    *(uint8_t*)0x7fff001fefbc = t364;
    *(uint8_t*)0x7fff001fefbb = t365;
    *(uint8_t*)0x7fff001fefba = t366;
    *(uint8_t*)0x7fff001fefb9 = t367;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fe8f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180222bbe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180222bcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181294819: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18129483c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x18129486e: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2822;

    // 0x1812948a4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t368;
    *(uint8_t*)0x7fff001fed2e = t369;
    *(uint8_t*)0x7fff001fed2d = t370;
    *(uint8_t*)0x7fff001fed2c = t371;
    *(uint8_t*)0x7fff001fed2b = t372;
    *(uint8_t*)0x7fff001fed2a = t373;
    *(uint8_t*)0x7fff001fed29 = t374;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1812948c1: cmp rax, r11
    *(bytes<0>*)<sym> = v2928;

    // 0x1812948c7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t375;
    *(uint8_t*)0x7fff001fee0e = t376;
    *(uint8_t*)0x7fff001fee0d = t377;
    *(uint8_t*)0x7fff001fee0c = t378;
    *(uint8_t*)0x7fff001fee0b = t379;
    *(uint8_t*)0x7fff001fee0a = t380;
    *(uint8_t*)0x7fff001fee09 = t381;
    *(uint64_t*)0x7fff001fee08 = v2928;

    // 0x1812948ce: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2908;

    // 0x1812948d5: adc edx, 0
    *(bytes<0>*)<sym> = t382;

    // 0x1812948ea: or eax, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x1812948ec: cmp r9, r8
    *(bytes<0>*)<sym> = t384;

    // 0x1812948ef: adc r14d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x1812948f2: cmp r9, rbx
    *(bytes<0>*)<sym> = v2830;

    // 0x1812948f5: sbb r14d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1812948f8: and esi, r14d
    *(bytes<0>*)<sym> = t387;

    // 0x1812948fb: shl esi, 4
    *(bytes<0>*)<sym> = t388;

    // 0x1812948fe: cmp r13, r10
    *(bytes<0>*)<sym> = v2980;

    // 0x18129490c: shl r14d, 4
    *(bytes<0>*)<sym> = t389;

    // 0x181294910: and r14d, 0x2000000
    *(bytes<0>*)<sym> = t390;

    // 0x18129491a: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t391;
    *(uint8_t*)0x7fff001fed16 = t392;
    *(uint8_t*)0x7fff001fed15 = t393;
    *(uint8_t*)0x7fff001fed14 = t394;
    *(uint8_t*)0x7fff001fed13 = t395;
    *(uint8_t*)0x7fff001fed12 = t396;
    *(uint8_t*)0x7fff001fed11 = t397;
    *(uint64_t*)0x7fff001fed10 = v3119;

    // 0x181294921: lea ecx, [r14 + rdx]
    *(bytes<0>*)<sym> = t398;

    // 0x181294925: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t399;
    *(uint8_t*)0x7fff001fee26 = t400;
    *(uint8_t*)0x7fff001fee25 = t401;
    *(uint8_t*)0x7fff001fee24 = t402;
    *(uint8_t*)0x7fff001fee23 = t403;
    *(uint8_t*)0x7fff001fee22 = t404;
    *(uint8_t*)0x7fff001fee21 = t405;
    *(uint64_t*)0x7fff001fee20 = v3139;

    // 0x181294929: cmp rdi, r15
    *(bytes<0>*)<sym> = t406;

    // 0x18129492c: adc edx, r14d
    *(bytes<0>*)<sym> = t407;

    // 0x181294942: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x717d19d71e6ee474;

    // 0x181294945: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xfe;
    *(uint8_t*)0x7fff001fedbe = 0x26;
    *(uint8_t*)0x7fff001fedbd = 0xb;
    *(uint8_t*)0x7fff001fedbc = 0x9;
    *(uint8_t*)0x7fff001fedbb = 0x8f;
    *(uint8_t*)0x7fff001fedba = 0x3a;
    *(uint8_t*)0x7fff001fedb9 = 0xb2;
    *(uint64_t*)0x7fff001fedb8 = v3101;

    // 0x181294958: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3213;

    // 0x181294961: mov eax, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x181294963: and eax, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x181294965: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint32_t*)0x7fff001fedfc = v3233;

    // 0x181294970: add ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x181294972: and ecx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x18129497e: mov eax, edi
    *(bytes<0>*)<sym> = t416;

    // 0x181294983: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t417;
    *(uint8_t*)0x7fff001fed7e = t418;
    *(uint8_t*)0x7fff001fed7d = t419;
    *(uint8_t*)0x7fff001fed7c = t420;
    *(uint8_t*)0x7fff001fed7b = t421;
    *(uint8_t*)0x7fff001fed7a = t422;
    *(uint8_t*)0x7fff001fed79 = t423;
    *(uint64_t*)0x7fff001fed78 = v3273;

    // 0x18129498a: and eax, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x18129498c: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint8_t*)0x7fff001fedf8 = t428;
    *(uint32_t*)0x7fff001fedf8 = v3296;

    // 0x181294991: cmp ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x181294997: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t430;

    // 0x1812949af: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t431;

    // 0x1812949be: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t432;
    *(uint8_t*)0x7fff001fed46 = t433;
    *(uint8_t*)0x7fff001fed45 = t434;
    *(uint8_t*)0x7fff001fed44 = t435;
    *(uint8_t*)0x7fff001fed43 = t436;
    *(uint8_t*)0x7fff001fed42 = t437;
    *(uint8_t*)0x7fff001fed41 = t438;
    *(uint64_t*)0x7fff001fed40 = v3351;

    // 0x1812949c5: movzx esi, dil
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x1812949e8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x7f;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x87;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0xa5;
    *(uint8_t*)0x7fff001fed99 = 0x45;
    *(uint64_t*)0x7fff001fed98 = v3432;

    // 0x1812949f4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t441;
    *(uint8_t*)0x7fff001fed56 = t442;
    *(uint8_t*)0x7fff001fed55 = t443;
    *(uint8_t*)0x7fff001fed54 = t444;
    *(uint8_t*)0x7fff001fed53 = t445;
    *(uint8_t*)0x7fff001fed52 = t446;
    *(uint8_t*)0x7fff001fed51 = t447;
    *(uint64_t*)0x7fff001fed50 = v3445;

    // 0x181294a00: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3458;

    // 0x181294a0c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t448;
    *(uint8_t*)0x7fff001fed3e = t449;
    *(uint8_t*)0x7fff001fed3d = t450;
    *(uint8_t*)0x7fff001fed3c = t451;
    *(uint8_t*)0x7fff001fed3b = t452;
    *(uint8_t*)0x7fff001fed3a = t453;
    *(uint8_t*)0x7fff001fed39 = t454;
    *(uint64_t*)0x7fff001fed38 = v3471;

    // 0x181294a1b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t455;
    *(uint8_t*)0x7fff001fed26 = t456;
    *(uint8_t*)0x7fff001fed25 = t457;
    *(uint8_t*)0x7fff001fed24 = t458;
    *(uint8_t*)0x7fff001fed23 = t459;
    *(uint8_t*)0x7fff001fed22 = t460;
    *(uint8_t*)0x7fff001fed21 = t461;
    *(uint64_t*)0x7fff001fed20 = v3484;

    // 0x181294a41: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t462;
    *(uint8_t*)0x7fff001fed4e = t463;
    *(uint8_t*)0x7fff001fed4d = t464;
    *(uint8_t*)0x7fff001fed4c = t465;
    *(uint8_t*)0x7fff001fed4b = t466;
    *(uint8_t*)0x7fff001fed4a = t467;
    *(uint8_t*)0x7fff001fed49 = t468;
    *(uint64_t*)0x7fff001fed48 = v3349;

    // 0x181294a68: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3545;

    // 0x181294a86: cmp rax, 1
    *(bytes<0>*)<sym> = t469;

    // 0x181294a8d: adc edx, -1
    *(bytes<0>*)<sym> = t470;

    // 0x181294a90: sub edx, r10d
    *(bytes<0>*)<sym> = t471;

    // 0x181294a96: cmp rcx, rsi
    *(bytes<0>*)<sym> = v3636;

    // 0x181294a99: adc edx, 0
    *(bytes<0>*)<sym> = t472;

    // 0x181294ae6: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x181294b1f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t473;
    *(uint8_t*)0x7fff001fedee = t474;
    *(uint8_t*)0x7fff001feded = t475;
    *(uint8_t*)0x7fff001fedec = t476;
    *(uint8_t*)0x7fff001fedeb = t477;
    *(uint8_t*)0x7fff001fedea = t478;
    *(uint8_t*)0x7fff001fede9 = t479;
    *(uint64_t*)0x7fff001fede8 = v3678;

    // 0x181294b45: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t480;
    *(uint8_t*)0x7fff001fedde = t481;
    *(uint8_t*)0x7fff001feddd = t482;
    *(uint8_t*)0x7fff001feddc = t483;
    *(uint8_t*)0x7fff001feddb = t484;
    *(uint8_t*)0x7fff001fedda = t485;
    *(uint8_t*)0x7fff001fedd9 = t486;
    *(uint64_t*)0x7fff001fedd8 = v3774;

    // 0x181294b99: cmp r14, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x181294b9f: and edx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x181294bb0: lea r14d, [r9 + 0xc8]
    *(bytes<0>*)<sym> = t489;

    // 0x181294bbc: and r14d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x181294bbf: cmp r14d, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t491;

    // 0x181294bca: adc eax, 0
    *(bytes<0>*)<sym> = t492;

    // 0x181294bd6: and ecx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x181294bd8: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t494;

    // 0x181294bdb: mov eax, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x181294be0: movzx esi, al
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x181294c8e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x70;
    *(uint8_t*)0x7fff001fed5e = 0xc2;
    *(uint8_t*)0x7fff001fed5d = 0xac;
    *(uint8_t*)0x7fff001fed5c = 0x88;
    *(uint8_t*)0x7fff001fed5b = 0xab;
    *(uint8_t*)0x7fff001fed5a = 0x18;
    *(uint8_t*)0x7fff001fed59 = 0x9b;
    *(uint64_t*)0x7fff001fed58 = v4201;

    // 0x181294ce3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294cf0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4387;

    // 0x181294d26: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4469;

    // 0x181294d45: cmp rcx, rax
    *(bytes<0>*)<sym> = v4495;

    // 0x181294d7e: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v4589;

    // 0x181294d9d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v3986;

    // 0x181294dc4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
    *(uint64_t*)0x7fff001fee20 = v4688;

    // 0x181294dd6: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4585;

    // 0x181294de9: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181294df2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294e7e: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4827;

    // 0x181294ea4: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4945;

    // 0x181294ef6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294f03: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5133;

    // 0x181294f11: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t512;
    *(uint8_t*)0x7fff001fede6 = t513;
    *(uint8_t*)0x7fff001fede5 = t514;
    *(uint8_t*)0x7fff001fede4 = t515;
    *(uint8_t*)0x7fff001fede3 = t516;
    *(uint8_t*)0x7fff001fede2 = t517;
    *(uint8_t*)0x7fff001fede1 = t518;
    *(uint64_t*)0x7fff001fede0 = v5158;

    // 0x181294f21: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x181294f47: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294f66: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3499;

    // 0x181294f6e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294f7b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294f86: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5280;

    // 0x181294fac: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5372;

    // 0x181294fc1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5411;

    // 0x181294fec: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181294ff5: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129500c: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5245;

    // 0x18129502a: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x181295034: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129503b: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129504a: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295062: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295088: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5733;

    // 0x18129508f: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5752;

    // 0x181295098: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812950a1: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812950af: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812950c1: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5837;

    // 0x1812950db: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812950e4: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295103: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181295240: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6344;

    // 0x1812952f3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6386;

    // 0x181295336: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xb8;
    *(uint8_t*)0x7fff001feda6 = 0x26;
    *(uint8_t*)0x7fff001feda5 = 0xc6;
    *(uint8_t*)0x7fff001feda4 = 0xfb;
    *(uint8_t*)0x7fff001feda3 = 0x86;
    *(uint8_t*)0x7fff001feda2 = 0xe0;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v6633;

    // 0x18129538c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x418c981dbb8af87a;

    // 0x18129539c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6749;

    // 0x1812953d1: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xcc;
    *(uint8_t*)0x7fff001fedae = 0x4f;
    *(uint8_t*)0x7fff001fedad = 0x93;
    *(uint8_t*)0x7fff001fedac = 0xe4;
    *(uint8_t*)0x7fff001fedab = 0xf2;
    *(uint8_t*)0x7fff001fedaa = 0x80;
    *(uint8_t*)0x7fff001feda9 = 0x6f;
    *(uint64_t*)0x7fff001feda8 = v6820;

    // 0x181295420: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t519;
    *(uint8_t*)0x7fff001fedb6 = t520;
    *(uint8_t*)0x7fff001fedb5 = t521;
    *(uint8_t*)0x7fff001fedb4 = t522;
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint64_t*)0x7fff001fedb0 = v6913;

    // 0x181295519: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7188;

    // 0x181295523: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7201;

    // 0x18129556c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x75d3ff75e39a85b6;

    // 0x18129557f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7315;

    // 0x181295643: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7427;

    // 0x18129564a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t526;
    *(uint8_t*)0x7fff001fee16 = t527;
    *(uint8_t*)0x7fff001fee15 = t528;
    *(uint8_t*)0x7fff001fee14 = t529;
    *(uint8_t*)0x7fff001fee13 = t530;
    *(uint8_t*)0x7fff001fee12 = t531;
    *(uint8_t*)0x7fff001fee11 = t532;
    *(uint64_t*)0x7fff001fee10 = v7605;

    // 0x18129570c: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181295715: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181295735: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129574c: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295771: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7208;

    // 0x1812957a7: cmp dword ptr [rbp - 0x9c], r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812957b5: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1812957d9: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812957ef: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295821: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8254;

    // 0x1812958f3: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t533;

    // 0x1812958fd: and ecx, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x18129590a: cmp dword ptr [rbp - 0x34], ecx
    *(bytes<0>*)<sym> = t535;

    // 0x181295911: add r11d, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x18129591b: add r12d, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x181295933: and eax, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x18129593c: cmp dword ptr [rbp - 0x38], eax
    *(bytes<0>*)<sym> = t539;

    // 0x18129594a: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v8610;

    // 0x18129594d: mov qword ptr [r9 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t547;
    *(uint8_t*)0x7fff001fee7e = t548;
    *(uint8_t*)0x7fff001fee7d = t549;
    *(uint8_t*)0x7fff001fee7c = t550;
    *(uint8_t*)0x7fff001fee7b = t551;
    *(uint8_t*)0x7fff001fee7a = t552;
    *(uint8_t*)0x7fff001fee79 = t553;
    *(uint64_t*)0x7fff001fee78 = v8296;

    // 0x181295954: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x18129596b: movzx eax, r10b
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x18129598e: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t557;
    *(uint8_t*)0x7fff001feebe = t558;
    *(uint8_t*)0x7fff001feebd = t559;
    *(uint8_t*)0x7fff001feebc = t560;
    *(uint8_t*)0x7fff001feebb = t561;
    *(uint8_t*)0x7fff001feeba = t562;
    *(uint8_t*)0x7fff001feeb9 = t563;
    *(uint64_t*)0x7fff001feeb8 = v8715;

    // 0x1812959b9: cmp r11d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812959d6: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181295ae3: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t564;
    *(uint8_t*)0x7fff001feec6 = t565;
    *(uint8_t*)0x7fff001feec5 = t566;
    *(uint8_t*)0x7fff001feec4 = t567;
    *(uint8_t*)0x7fff001feec3 = t568;
    *(uint8_t*)0x7fff001feec2 = t569;
    *(uint8_t*)0x7fff001feec1 = t570;
    *(uint64_t*)0x7fff001feec0 = v9101;

    // 0x181295b1e: mov qword ptr [r9 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t571;
    *(uint8_t*)0x7fff001fef0e = t572;
    *(uint8_t*)0x7fff001fef0d = t573;
    *(uint8_t*)0x7fff001fef0c = t574;
    *(uint8_t*)0x7fff001fef0b = t575;
    *(uint8_t*)0x7fff001fef0a = t576;
    *(uint8_t*)0x7fff001fef09 = t577;
    *(uint64_t*)0x7fff001fef08 = v9193;

    // 0x181295b85: mov qword ptr [r9 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v9326;

    // 0x181295bd5: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v9411;

    // 0x181295bf7: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v9438;

    // 0x181295c33: mov qword ptr [r9 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v9503;

    // 0x1803c1b4a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1b4f;

    // 0x1803c1b57: call 0x1801421f6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c1b5c;

    // 0x1801421f6: push r15
    *(uint8_t*)0x7fff001feff7 = t606;
    *(uint8_t*)0x7fff001feff6 = t607;
    *(uint8_t*)0x7fff001feff5 = t608;
    *(uint8_t*)0x7fff001feff4 = t609;
    *(uint8_t*)0x7fff001feff3 = t610;
    *(uint8_t*)0x7fff001feff2 = t611;
    *(uint8_t*)0x7fff001feff1 = t612;
    *(uint64_t*)0x7fff001feff0 = v9740;

    // 0x1801421f8: push r14
    *(uint8_t*)0x7fff001fefef = t613;
    *(uint8_t*)0x7fff001fefee = t614;
    *(uint8_t*)0x7fff001fefed = t615;
    *(uint8_t*)0x7fff001fefec = t616;
    *(uint8_t*)0x7fff001fefeb = t617;
    *(uint8_t*)0x7fff001fefea = t618;
    *(uint8_t*)0x7fff001fefe9 = t619;
    *(uint64_t*)0x7fff001fefe8 = v9744;

    // 0x1801421fa: push r13
    *(uint8_t*)0x7fff001fefe7 = t620;
    *(uint8_t*)0x7fff001fefe6 = t621;
    *(uint8_t*)0x7fff001fefe5 = t622;
    *(uint8_t*)0x7fff001fefe4 = t623;
    *(uint8_t*)0x7fff001fefe3 = t624;
    *(uint8_t*)0x7fff001fefe2 = t625;
    *(uint8_t*)0x7fff001fefe1 = t626;
    *(uint64_t*)0x7fff001fefe0 = v9764;

    // 0x1801421fc: push r12
    *(uint64_t*)0x7fff001fefd8 = v9754;

    // 0x1801421fe: push rsi
    *(uint8_t*)0x7fff001fefd7 = t627;
    *(uint8_t*)0x7fff001fefd6 = t628;
    *(uint8_t*)0x7fff001fefd5 = t629;
    *(uint8_t*)0x7fff001fefd4 = t630;
    *(uint8_t*)0x7fff001fefd3 = t631;
    *(uint8_t*)0x7fff001fefd2 = t632;
    *(uint8_t*)0x7fff001fefd1 = t633;
    *(uint64_t*)0x7fff001fefd0 = v9760;

    // 0x1801421ff: push rdi
    *(uint8_t*)0x7fff001fefcf = t634;
    *(uint8_t*)0x7fff001fefce = t635;
    *(uint8_t*)0x7fff001fefcd = t636;
    *(uint8_t*)0x7fff001fefcc = t637;
    *(uint8_t*)0x7fff001fefcb = t638;
    *(uint8_t*)0x7fff001fefca = t639;
    *(uint8_t*)0x7fff001fefc9 = t640;
    *(uint64_t*)0x7fff001fefc8 = v9718;

    // 0x180142200: push rbx
    *(uint8_t*)0x7fff001fefc7 = t641;
    *(uint8_t*)0x7fff001fefc6 = t642;
    *(uint8_t*)0x7fff001fefc5 = t643;
    *(uint8_t*)0x7fff001fefc4 = t644;
    *(uint8_t*)0x7fff001fefc3 = t645;
    *(uint8_t*)0x7fff001fefc2 = t646;
    *(uint8_t*)0x7fff001fefc1 = t647;
    *(uint64_t*)0x7fff001fefc0 = v9752;

    // 0x180142245: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x180142288: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v10067;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v10064;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v10061;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10058;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t669;
    *(uint8_t*)0x7fff001fefd6 = t670;
    *(uint8_t*)0x7fff001fefd5 = t671;
    *(uint8_t*)0x7fff001fefd4 = t672;
    *(uint8_t*)0x7fff001fefd3 = t673;
    *(uint8_t*)0x7fff001fefd2 = t674;
    *(uint8_t*)0x7fff001fefd1 = t675;
    *(uint64_t*)0x7fff001fefd0 = v10055;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t676;
    *(uint8_t*)0x7fff001fefce = t677;
    *(uint8_t*)0x7fff001fefcd = t678;
    *(uint8_t*)0x7fff001fefcc = t679;
    *(uint8_t*)0x7fff001fefcb = t680;
    *(uint8_t*)0x7fff001fefca = t681;
    *(uint8_t*)0x7fff001fefc9 = t682;
    *(uint64_t*)0x7fff001fefc8 = v10052;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t683;
    *(uint8_t*)0x7fff001fefc6 = t684;
    *(uint8_t*)0x7fff001fefc5 = t685;
    *(uint8_t*)0x7fff001fefc4 = t686;
    *(uint8_t*)0x7fff001fefc3 = t687;
    *(uint8_t*)0x7fff001fefc2 = t688;
    *(uint8_t*)0x7fff001fefc1 = t689;
    *(uint64_t*)0x7fff001fefc0 = v10049;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10230;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef8f = t691;
    *(uint8_t*)0x7fff001fef8e = t692;
    *(uint8_t*)0x7fff001fef8d = t693;
    *(uint8_t*)0x7fff001fef8c = t694;
    *(uint8_t*)0x7fff001fef8b = t695;
    *(uint8_t*)0x7fff001fef8a = t696;
    *(uint8_t*)0x7fff001fef89 = t697;
    *(uint64_t*)0x7fff001fef88 = v10165;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10282;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t698;
```
