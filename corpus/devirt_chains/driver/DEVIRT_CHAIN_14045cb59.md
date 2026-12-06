# Devirtualized pseudocode — chain driver_14045cb59

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045cb59` |
| seed | `0x636a401ae644f9cd` |
| insns_emulated | `3846` |
| expected_insns | `3762` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x376b75a00b494546` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1127 |
| raw mem_writes | 6438 |
| stmts after lifting | 2460 |
| constant-only writes before fold | 1302 |
| constant-only writes after fold  | 1302 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x5804ceb89ac3aa30
   rcx = 0x13744c6c386ef4f4
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x376b75a00b494548
```

## CSE common sub-expressions

```
    t1 = (v2798 ^ v2796)
    t2 = (v2800 * v2796)
    t3 = (v2811 >> 0x3c)
    t4 = (v2820 >> 0x20)
    t5 = (v2822 >> (zext<64>(extract<7:0>(v2813)) & 0x3f))
    t6 = (v2829 ^ v2807)
    t7 = (v2847 ^ v2845)
    t8 = (v2849 * v2845)
    t9 = (v2860 >> 0x3c)
   t10 = (v2869 >> 0x20)
   t11 = (v2871 >> (zext<64>(extract<7:0>(v2862)) & 0x3f))
   t12 = (v2843 * v2796)
   t13 = (v2878 ^ v2856)
   t14 = (v2889 * v2845)
   t15 = (v2896 ^ v2885)
   t16 = (v2909 ^ v2907)
   t17 = (v2922 * v2907)
   t18 = (v2933 >> 0x3c)
   t19 = (v2942 >> 0x20)
   t20 = (v2944 >> (zext<64>(extract<7:0>(v2935)) & 0x3f))
   t21 = (v2958 ^ v2900)
   t22 = (v2951 ^ v2929)
   t23 = (v2967 * v2907)
   t24 = (v2974 ^ v2885)
   t25 = (v2996 ^ v2978)
   t26 = (v2998 | v2960)
   t27 = (v3014 ^ v3012)
   t28 = (v3016 * v3012)
   t29 = (v3027 >> 0x3c)
   t30 = (v3036 >> 0x20)
   t31 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t32 = (v3045 ^ v3023)
   t33 = (v3052 * v3012)
   t34 = (v3059 ^ v2885)
   t35 = zext<?>(v3074)
   t36 = zext<?>(v3077)
   t37 = (v3085 >> 0x5)
   t38 = (v3105 & v3098)
   t39 = zext<?>(v3114)
   t40 = zext<?>(v3122)
   t41 = (v3123 | v3115)
   t42 = (v3107 | v3130)
   t43 = (v3130 << 0x24)
   t44 = zext<?>(v3162)
   t45 = zext<?>(v3165)
   t46 = (v3166 << 0x1f)
   t47 = (v3173 | v3155)
   t48 = (v3189 ^ v3187)
   t49 = (v3193 * v3187)
   t50 = (v3204 >> 0x3c)
   t51 = (v3213 >> 0x20)
   t52 = (v3215 >> (zext<64>(extract<7:0>(v3206)) & 0x3f))
   t53 = (v3070 ^ v3063)
   t54 = (v3229 | v3005)
   t55 = (v3222 ^ v3200)
   t56 = (v3254 ^ v3250)
   t57 = (v3256 * v3250)
   t58 = (v3267 >> 0x3c)
   t59 = (v3276 >> 0x20)
   t60 = (v3278 >> (zext<64>(extract<7:0>(v3269)) & 0x3f))
   t61 = (v3243 * v3187)
   t62 = (v3287 ^ v3263)
   t63 = (v3298 * v3250)
   t64 = (v3294 ^ v3305)
   t65 = (v3318 ^ v3309)
   t66 = (v3320 | v3236)
   t67 = (v3336 ^ v3334)
   t68 = (v3351 * v3334)
   t69 = (v3362 >> 0x3c)
   t70 = (v3371 >> 0x20)
   t71 = (v3373 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t72 = (v3382 ^ v3358)
   t73 = (v3389 * v3334)
   t74 = (v3405 ^ v3316)
   t75 = (v3427 ^ v3420)
   t76 = (v3429 | v3327)
   t77 = concat(0x0, ((v3481 == 1) ? 0x1 : 0x0))
   t78 = (v3338 ^ v3485)
   t79 = (v3487 * v3485)
   t80 = (v3498 >> 0x3c)
   t81 = (v3507 >> 0x20)
   t82 = (v3509 >> (zext<64>(extract<7:0>(v3500)) & 0x3f))
   t83 = (v3516 ^ v3494)
   t84 = (v3523 * v3485)
   t85 = (v3530 ^ v3316)
   t86 = concat(0x0, ((v3549 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v3555)
   t88 = (v3574 * v3556)
   t89 = (v3620 - v3576)
   t90 = (v3636 + v3576)
   t91 = (v3644 + v3652)
   t92 = (v4614 + v4704)
   t93 = (v4616 + v4881)
   t94 = (v5108 | v5034)
   t95 = (v4931 * v5110)
   t96 = (v4881 + v4549)
   t97 = (v5121 - v5117)
   t98 = (v5117 + v5141)
   t99 = (v5294 * v5259)
  t100 = (v5304 - v5296)
  t101 = (v5322 + v5296)
  t102 = (v5330 + v5340)
  t103 = (v5402 * v5110)
  t104 = (v5408 - v5404)
  t105 = (v5426 + v5404)
  t106 = (v5434 + v5442)
  t107 = (v5499 * v5110)
  t108 = (v5505 - v5501)
  t109 = (v5521 + v5501)
  t110 = (v5529 + v5537)
  t111 = (v5592 * v5110)
  t112 = (v5594 - v5602)
  t113 = (v5614 + v5602)
  t114 = (v5622 + v5630)
  t115 = (v5110 * v5685)
  t116 = (v5728 - v5724)
  t117 = (v5744 + v5724)
  t118 = (v5752 + v5760)
  t119 = (v6314 ^ v6312)
  t120 = (v6316 * v6312)
  t121 = (v6327 >> 0x3c)
  t122 = (v6336 >> 0x20)
  t123 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
  t124 = (v6345 ^ v6323)
  t125 = (v6362 * v6312)
  t126 = (v6369 ^ v2885)
  t127 = (v6393 ^ v6391)
  t128 = (v6395 * v6391)
  t129 = (v6406 >> 0x3c)
  t130 = (v6415 >> 0x20)
  t131 = (v6417 >> (zext<64>(extract<7:0>(v6408)) & 0x3f))
  t132 = (v6424 ^ v6402)
  t133 = (v6431 * v6391)
  t134 = (v6438 ^ v3316)
  t135 = (v6465 - v6453)
  t136 = (v6475 + v6461)
  t137 = (v6477 + v6467)
  t138 = (v6485 * v6562)
  t139 = (v6453 + v6564)
  t140 = (v6570 - v6568)
  t141 = (v6586 - v6564)
  t142 = (v6594 - v6580)
  t143 = (v6652 + v6602)
  t144 = (v6680 - v6564)
  t145 = (v6688 - v6580)
  t146 = (v6716 + v6708)
  t147 = (v6568 + v4536)
  t148 = (v6726 + v6580)
  t149 = (v6750 + v6742)
  t150 = (v6752 + v6762)
  t151 = zext<?>(v6808)
  t152 = (v6827 | v6809)
  t153 = (v6836 * v6829)
  t154 = (v7153 - v6838)
  t155 = (v7170 + v7163)
  t156 = (v7190 + v6838)
  t157 = (v7206 + v7198)
  t158 = (v7208 + v7216)
  t159 = (v7237 - v7230)
  t160 = (v7247 + v7239)
  t161 = (v7267 | v6760)
  t162 = (v7249 * v7269)
  t163 = (v7259 + v7276)
  t164 = (v7290 * v7269)
  t165 = (v7334 * v7336)
  t166 = (v7342 * v7338)
  t167 = (v7344 + v7188)
  t168 = (v7369 * v7338)
  t169 = (v7371 + v7365)
  t170 = (v7385 + v7348)
  t171 = (v7397 * v7399)
  t172 = (v7405 * v7401)
  t173 = (v7411 * v7401)
  t174 = (v7419 - v7417)
  t175 = (v7413 + v7421)
  t176 = (v7407 + v7417)
  t177 = (v7445 + v7437)
  t178 = (v7508 - v7506)
  t179 = (v7510 * v7269)
  t180 = (v7518 + v7506)
  t181 = (v7895 & v7897)
  t182 = (v7899 + v7899)
  t183 = (v7897 + v7914)
  t184 = (v7916 - v7906)
  t185 = (v7918 & v7928)
  t186 = (v7937 >> 0x25)
  t187 = (v7897 >> 0x24)
  t188 = zext<?>(v7953)
  t189 = zext<?>(v7969)
  t190 = (v7920 & v7928)
  t191 = zext<?>(v7993)
  t192 = zext<?>(v8015)
  t193 = (v8016 << 0x25)
  t194 = (v8024 | v7978)
  t195 = (v8040 - v8031)
  t196 = (v8055 + v8047)
  t197 = (v8057 * v6809)
  t198 = (v8069 - v8031)
  t199 = (v8071 - v8065)
  t200 = (v8065 + v8031)
  t201 = (v8087 + v8091)
  t202 = (v8118 * v8120)
  t203 = (v8122 + v5141)
  t204 = (v8134 & v8136)
  t205 = (v8136 + v8145)
  t206 = (v8136 & v8145)
  t207 = (v8147 - v8156)
  t208 = (v8158 & v7928)
  t209 = (v8145 >> 0x25)
  t210 = (v8182 >> 0x1)
  t211 = zext<?>(v8191)
  t212 = zext<?>(v8194)
  t213 = zext<?>(v8210)
  t214 = (v8160 & v7928)
  t215 = zext<?>(v8234)
  t216 = (v8235 << 0x25)
  t217 = (v8254 | v8219)
  t218 = (v8268 - v8261)
  t219 = (v8270 * v8120)
  t220 = (v8278 + v8261)
  t221 = (v8301 - v8031)
  t222 = (v8303 * v6829)
  t223 = -(v8031)
  t224 = (v8317 - v8311)
  t225 = (v8333 + v8311)
  t226 = (v8337 + v8031)
  t227 = (v6461 + v6373)
  t228 = (v8364 - v8372)
  t229 = (v8382 + v8374)
  t230 = (v8384 * v8392)
  t231 = (v8394 + v8372)
  t232 = (v8406 - v8398)
  t233 = (v8420 - v8398)
  t234 = (v8422 - v8416)
  t235 = (v8440 + v8438)
  t236 = (v8398 + v4536)
  t237 = (v8450 + v8416)
  t238 = (v8466 + v8458)
  t239 = (v8665 + v6766)
  t240 = (v8837 * v8835)
  t241 = (v8843 >> 0x20)
  t242 = (v8852 >> 0x3c)
  t243 = (v8845 >> (zext<64>(extract<7:0>(v8854)) & 0x3f))
  t244 = (v8861 ^ v8839)
  t245 = (v8868 * v8835)
  t246 = (v8875 ^ v8833)
  t247 = (v8886 * v8879)
  t248 = (v8892 ^ v8833)
  t249 = (v8894 ^ v8888)
  t250 = (v8908 * v8879)
  t251 = (v8914 ^ v8910)
  t252 = (v8923 * v8879)
  t253 = (v8929 - v8925)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v2792)
  t339 = extract<55:48>(v2792)
  t340 = extract<47:40>(v2792)
  t341 = extract<39:32>(v2792)
  t342 = extract<31:24>(v2792)
  t343 = extract<23:16>(v2792)
  t344 = extract<15:8>(v2792)
  t345 = extract<63:56>(v2885)
  t346 = extract<55:48>(v2885)
  t347 = extract<47:40>(v2885)
  t348 = extract<39:32>(v2885)
  t349 = extract<31:24>(v2885)
  t350 = extract<23:16>(v2885)
  t351 = extract<15:8>(v2885)
  t352 = extract<31:0>(v3072)
  t353 = (v3074 & 0x3ffe0)
  t354 = extract<63:56>(v2794)
  t355 = extract<55:48>(v2794)
  t356 = extract<47:40>(v2794)
  t357 = extract<39:32>(v2794)
  t358 = extract<31:24>(v2794)
  t359 = extract<23:16>(v2794)
  t360 = extract<15:8>(v2794)
  t361 = (extract<31:0>(v3098) & 0x7fffe000)
  t362 = (v3077 >> 0x5)
  t363 = extract<63:56>(v3137)
  t364 = extract<55:48>(v3137)
  t365 = extract<47:40>(v3137)
  t366 = extract<39:32>(v3137)
  t367 = extract<31:24>(v3137)
  t368 = extract<23:16>(v3137)
  t369 = extract<15:8>(v3137)
  t370 = extract<31:0>(v2794)
  t371 = (v3162 & 0x1f)
  t372 = extract<63:56>(v3252)
  t373 = extract<55:48>(v3252)
  t374 = extract<47:40>(v3252)
  t375 = extract<39:32>(v3252)
  t376 = extract<31:24>(v3252)
  t377 = extract<23:16>(v3252)
  t378 = extract<15:8>(v3252)
  t379 = extract<63:56>(v3316)
  t380 = extract<55:48>(v3316)
  t381 = extract<47:40>(v3316)
  t382 = extract<39:32>(v3316)
  t383 = extract<31:24>(v3316)
  t384 = extract<23:16>(v3316)
  t385 = extract<15:8>(v3316)
  t386 = (v3534 - v3541)
  t387 = (extract<31:0>(v3553) & extract<31:0>(v3483))
  t388 = extract<63:56>(v3556)
  t389 = extract<55:48>(v3556)
  t390 = extract<47:40>(v3556)
  t391 = extract<39:32>(v3556)
  t392 = extract<31:24>(v3555)
  t393 = extract<23:16>(v3555)
  t394 = extract<15:8>(v3555)
  t395 = extract<63:56>(v4506)
  t396 = extract<55:48>(v4506)
  t397 = extract<47:40>(v4506)
  t398 = extract<39:32>(v4506)
  t399 = extract<31:24>(v4506)
  t400 = extract<23:16>(v4506)
  t401 = extract<15:8>(v4506)
  t402 = extract<63:56>(v4521)
  t403 = extract<55:48>(v4521)
  t404 = extract<47:40>(v4521)
  t405 = extract<39:32>(v4521)
  t406 = extract<31:24>(v4521)
  t407 = extract<23:16>(v4521)
  t408 = extract<15:8>(v4521)
  t409 = extract<63:56>(v4549)
  t410 = extract<55:48>(v4549)
  t411 = extract<47:40>(v4549)
  t412 = extract<39:32>(v4549)
  t413 = extract<31:24>(v4549)
  t414 = extract<23:16>(v4549)
  t415 = extract<15:8>(v4549)
  t416 = extract<63:56>(v4562)
  t417 = extract<55:48>(v4562)
  t418 = extract<47:40>(v4562)
  t419 = extract<39:32>(v4562)
  t420 = extract<31:24>(v4562)
  t421 = extract<23:16>(v4562)
  t422 = extract<15:8>(v4562)
  t423 = extract<63:56>(v4575)
  t424 = extract<55:48>(v4575)
  t425 = extract<47:40>(v4575)
  t426 = extract<39:32>(v4575)
  t427 = extract<31:24>(v4575)
  t428 = extract<23:16>(v4575)
  t429 = extract<15:8>(v4575)
  t430 = extract<63:56>(v4588)
  t431 = extract<55:48>(v4588)
  t432 = extract<47:40>(v4588)
  t433 = extract<39:32>(v4588)
  t434 = extract<31:24>(v4588)
  t435 = extract<23:16>(v4588)
  t436 = extract<15:8>(v4588)
  t437 = extract<63:56>(v4601)
  t438 = extract<55:48>(v4601)
  t439 = extract<47:40>(v4601)
  t440 = extract<39:32>(v4601)
  t441 = extract<31:24>(v4601)
  t442 = extract<23:16>(v4601)
  t443 = extract<15:8>(v4601)
  t444 = extract<63:56>(v4862)
  t445 = extract<55:48>(v4862)
  t446 = extract<47:40>(v4862)
  t447 = extract<39:32>(v4862)
  t448 = extract<31:24>(v4862)
  t449 = extract<23:16>(v4862)
  t450 = extract<15:8>(v4862)
  t451 = extract<63:56>(v4883)
  t452 = extract<55:48>(v4883)
  t453 = extract<47:40>(v4883)
  t454 = extract<39:32>(v4883)
  t455 = extract<31:24>(v4883)
  t456 = extract<23:16>(v4883)
  t457 = extract<15:8>(v4883)
  t458 = extract<63:56>(v6373)
  t459 = extract<55:48>(v6373)
  t460 = extract<47:40>(v6373)
  t461 = extract<39:32>(v6373)
  t462 = extract<31:24>(v6373)
  t463 = extract<23:16>(v6373)
  t464 = extract<15:8>(v6373)
  t465 = extract<63:56>(v6766)
  t466 = extract<55:48>(v6766)
  t467 = extract<47:40>(v6766)
  t468 = extract<39:32>(v6766)
  t469 = extract<31:24>(v6766)
  t470 = extract<23:16>(v6766)
  t471 = extract<15:8>(v6766)
  t472 = (0x1 | v3555)
  t473 = extract<63:56>(v6809)
  t474 = extract<55:48>(v6809)
  t475 = extract<47:40>(v6809)
  t476 = extract<39:32>(v6809)
  t477 = extract<31:24>(v6808)
  t478 = extract<23:16>(v6808)
  t479 = extract<15:8>(v6808)
  t480 = extract<63:56>(v6829)
  t481 = extract<55:48>(v6829)
  t482 = extract<47:40>(v6829)
  t483 = extract<39:32>(v6829)
  t484 = extract<31:24>(v6829)
  t485 = extract<23:16>(v6829)
  t486 = extract<15:8>(v6829)
  t487 = extract<63:56>(v7269)
  t488 = extract<55:48>(v7269)
  t489 = extract<47:40>(v7269)
  t490 = extract<39:32>(v7269)
  t491 = extract<31:24>(v7269)
  t492 = extract<23:16>(v7269)
  t493 = extract<15:8>(v7269)
  t494 = extract<63:56>(v7313)
  t495 = extract<55:48>(v7313)
  t496 = extract<47:40>(v7313)
  t497 = extract<39:32>(v7313)
  t498 = extract<31:24>(v7313)
  t499 = extract<23:16>(v7313)
  t500 = extract<15:8>(v7313)
  t501 = extract<63:56>(v7637)
  t502 = extract<55:48>(v7637)
  t503 = extract<47:40>(v7637)
  t504 = extract<39:32>(v7637)
  t505 = extract<31:24>(v7637)
  t506 = extract<23:16>(v7637)
  t507 = extract<15:8>(v7637)
  t508 = extract<63:56>(v7220)
  t509 = extract<55:48>(v7220)
  t510 = extract<47:40>(v7220)
  t511 = extract<39:32>(v7220)
  t512 = extract<31:24>(v7220)
  t513 = extract<23:16>(v7220)
  t514 = extract<15:8>(v7220)
  t515 = extract<63:56>(v7280)
  t516 = extract<55:48>(v7280)
  t517 = extract<47:40>(v7280)
  t518 = extract<39:32>(v7280)
  t519 = extract<31:24>(v7280)
  t520 = extract<23:16>(v7280)
  t521 = extract<15:8>(v7280)
  t522 = extract<63:56>(v7672)
  t523 = extract<55:48>(v7672)
  t524 = extract<47:40>(v7672)
  t525 = extract<39:32>(v7672)
  t526 = extract<31:24>(v7672)
  t527 = extract<23:16>(v7672)
  t528 = extract<15:8>(v7672)
  t529 = extract<63:56>(v7685)
  t530 = extract<55:48>(v7685)
  t531 = extract<47:40>(v7685)
  t532 = extract<39:32>(v7685)
  t533 = extract<31:24>(v7685)
  t534 = extract<23:16>(v7685)
  t535 = extract<15:8>(v7685)
  t536 = extract<63:56>(v7522)
  t537 = extract<55:48>(v7522)
  t538 = extract<47:40>(v7522)
  t539 = extract<39:32>(v7522)
  t540 = extract<31:24>(v7522)
  t541 = extract<23:16>(v7522)
  t542 = extract<15:8>(v7522)
  t543 = extract<63:56>(v7389)
  t544 = extract<55:48>(v7389)
  t545 = extract<47:40>(v7389)
  t546 = extract<39:32>(v7389)
  t547 = extract<31:24>(v7389)
  t548 = extract<23:16>(v7389)
  t549 = extract<15:8>(v7389)
  t550 = extract<63:56>(v7449)
  t551 = extract<55:48>(v7449)
  t552 = extract<47:40>(v7449)
  t553 = extract<39:32>(v7449)
  t554 = extract<31:24>(v7449)
  t555 = extract<23:16>(v7449)
  t556 = extract<15:8>(v7449)
  t557 = (extract<31:0>(v7946) & 0x34f14a9)
  t558 = (v7930 - v7914)
  t559 = (extract<31:0>(v7939) + zext<?>(v7963))
  t560 = (v7930 - v7978)
  t561 = (v7969 - (v7953 + zext<?>(v7987)))
  t562 = extract<63:56>(v8002)
  t563 = extract<55:48>(v8002)
  t564 = extract<47:40>(v8002)
  t565 = extract<39:32>(v8002)
  t566 = extract<31:24>(v8002)
  t567 = extract<23:16>(v8002)
  t568 = extract<15:8>(v8002)
  t569 = (v7993 + 0x1a78a54)
  t570 = extract<63:56>(v8099)
  t571 = extract<55:48>(v8099)
  t572 = extract<47:40>(v8099)
  t573 = extract<39:32>(v8099)
  t574 = extract<31:24>(v8099)
  t575 = extract<23:16>(v8099)
  t576 = extract<15:8>(v8099)
  t577 = extract<31:0>(v8184)
  t578 = (v8191 & extract<31:0>(v8175))
  t579 = (v8168 - v8138)
  t580 = ((extract<31:0>(v8184) + extract<31:0>(v8175)) + zext<?>(v8204))
  t581 = (v8168 - v8219)
  t582 = (v8210 - (v8194 + zext<?>(v8228)))
  t583 = extract<63:56>(v8126)
  t584 = extract<55:48>(v8126)
  t585 = extract<47:40>(v8126)
  t586 = extract<39:32>(v8126)
  t587 = extract<31:24>(v8126)
  t588 = extract<23:16>(v8126)
  t589 = extract<15:8>(v8126)
  t590 = extract<63:56>(v8282)
  t591 = extract<55:48>(v8282)
  t592 = extract<47:40>(v8282)
  t593 = extract<39:32>(v8282)
  t594 = extract<31:24>(v8282)
  t595 = extract<23:16>(v8282)
  t596 = extract<15:8>(v8282)
  t597 = extract<63:56>(v8345)
  t598 = extract<55:48>(v8345)
  t599 = extract<47:40>(v8345)
  t600 = extract<39:32>(v8345)
  t601 = extract<31:24>(v8345)
  t602 = extract<23:16>(v8345)
  t603 = extract<15:8>(v8345)
  t604 = extract<63:56>(v8482)
  t605 = extract<55:48>(v8482)
  t606 = extract<47:40>(v8482)
  t607 = extract<39:32>(v8482)
  t608 = extract<31:24>(v8482)
  t609 = extract<23:16>(v8482)
  t610 = extract<15:8>(v8482)
  t611 = extract<63:56>(v8729)
  t612 = extract<55:48>(v8729)
  t613 = extract<47:40>(v8729)
  t614 = extract<39:32>(v8729)
  t615 = extract<31:24>(v8729)
  t616 = extract<23:16>(v8729)
  t617 = extract<15:8>(v8729)
  t618 = extract<63:56>(v8761)
  t619 = extract<55:48>(v8761)
  t620 = extract<47:40>(v8761)
  t621 = extract<39:32>(v8761)
  t622 = extract<31:24>(v8761)
  t623 = extract<23:16>(v8761)
  t624 = extract<15:8>(v8761)
  t625 = extract<63:56>(v8759)
  t626 = extract<55:48>(v8759)
  t627 = extract<47:40>(v8759)
  t628 = extract<39:32>(v8759)
  t629 = extract<31:24>(v8759)
  t630 = extract<23:16>(v8759)
  t631 = extract<15:8>(v8759)
  t632 = extract<7:0>(v8925)
  t633 = (0x2 * extract<7:0>(v8925))
  t634 = (0x3 * extract<7:0>(v8925))
  t635 = (0x4 * extract<7:0>(v8925))
  t636 = (0x5 * extract<7:0>(v8925))
  t637 = (0x6 * extract<7:0>(v8925))
  t638 = (0x7 * extract<7:0>(v8925))
  t639 = (0x8 * extract<7:0>(v8925))
  t640 = (0x9 * extract<7:0>(v8925))
  t641 = (0xa * extract<7:0>(v8925))
  t642 = (0xb * extract<7:0>(v8925))
  t643 = (0xc * extract<7:0>(v8925))
  t644 = (0xd * extract<7:0>(v8925))
  t645 = (0xe * extract<7:0>(v8925))
  t646 = (0xf * extract<7:0>(v8925))
  t647 = (0x10 * extract<7:0>(v8925))
  t648 = (0x11 * extract<7:0>(v8925))
  t649 = (0x12 * extract<7:0>(v8925))
  t650 = (0x13 * extract<7:0>(v8925))
  t651 = (0x14 * extract<7:0>(v8925))
  t652 = (0x15 * extract<7:0>(v8925))
  t653 = (0x16 * extract<7:0>(v8925))
  t654 = (0x17 * extract<7:0>(v8925))
  t655 = (0x18 * extract<7:0>(v8925))
  t656 = (0x19 * extract<7:0>(v8925))
  t657 = (0x1a * extract<7:0>(v8925))
  t658 = (0x1b * extract<7:0>(v8925))
  t659 = (0x1c * extract<7:0>(v8925))
  t660 = (0x1d * extract<7:0>(v8925))
  t661 = (0x1e * extract<7:0>(v8925))
  t662 = (0x1f * extract<7:0>(v8925))
  t663 = (0x20 * extract<7:0>(v8925))
  t664 = (0x21 * extract<7:0>(v8925))
  t665 = (0x22 * extract<7:0>(v8925))
  t666 = (0x23 * extract<7:0>(v8925))
  t667 = (0x24 * extract<7:0>(v8925))
  t668 = (0x25 * extract<7:0>(v8925))
  t669 = (0x26 * extract<7:0>(v8925))
  t670 = (0x27 * extract<7:0>(v8925))
  t671 = (0x28 * extract<7:0>(v8925))
  t672 = (0x29 * extract<7:0>(v8925))
  t673 = (0x2a * extract<7:0>(v8925))
  t674 = (0x2b * extract<7:0>(v8925))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402249ed: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141754319: mov rbp, rsp
    rbp = v2770;

    // 0x141754323: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141754328: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x14175433a: mov rdx, r8
    rdx = v2792;

    // 0x14175433d: xor rdx, rax
    rdx = t1;

    // 0x141754340: imul rdx, rax
    rdx = t2;

    // 0x141754344: mov rcx, rdx
    rcx = v2807;

    // 0x141754347: shr rcx, 0x3c
    rcx = t3;

    // 0x14175434b: mov rsi, rdx
    rsi = v2807;

    // 0x14175434e: shr rsi, 0x20
    rsi = t4;

    // 0x141754352: shr rsi, cl
    rsi = t5;

    // 0x141754355: xor rsi, rdx
    rsi = t6;

    // 0x141754358: mov r10, rsi
    r10 = v2836;

    // 0x141754365: mov rdi, r8
    rdi = v2792;

    // 0x141754368: xor rdi, rsi
    rdi = t7;

    // 0x14175436b: imul rdi, rsi
    rdi = t8;

    // 0x14175436f: mov rcx, rdi
    rcx = v2856;

    // 0x141754372: shr rcx, 0x3c
    rcx = t9;

    // 0x141754376: mov rdx, rdi
    rdx = v2856;

    // 0x141754379: shr rdx, 0x20
    rdx = t10;

    // 0x14175437d: shr rdx, cl
    rdx = t11;

    // 0x141754380: imul r10, rax
    r10 = t12;

    // 0x141754384: xor rdx, rdi
    rdx = t13;

    // 0x141754387: imul rdx, rsi
    rdx = t14;

    // 0x14175438b: xor rdx, r10
    rdx = t15;

    // 0x141754398: mov rsi, r8
    rsi = v2792;

    // 0x1417543a2: xor rsi, rax
    rsi = t16;

    // 0x1417543a5: imul rsi, rax
    rsi = t17;

    // 0x1417543a9: mov rcx, rsi
    rcx = v2929;

    // 0x1417543ac: shr rcx, 0x3c
    rcx = t18;

    // 0x1417543b0: mov rdi, rsi
    rdi = v2929;

    // 0x1417543b3: shr rdi, 0x20
    rdi = t19;

    // 0x1417543b7: shr rdi, cl
    rdi = t20;

    // 0x1417543c4: xor rcx, rdx
    rcx = t21;

    // 0x1417543c7: xor rdi, rsi
    rdi = t22;

    // 0x1417543ca: imul rdi, rax
    rdi = t23;

    // 0x1417543ce: xor rdi, r10
    rdi = t24;

    // 0x1417543df: xor rdx, rdi
    rdx = t25;

    // 0x1417543e2: or rdx, rcx
    rdx = t26;

    // 0x1417543ef: mov rdi, r8
    rdi = v2792;

    // 0x1417543f2: xor rdi, rax
    rdi = t27;

    // 0x1417543f5: imul rdi, rax
    rdi = t28;

    // 0x1417543f9: mov rcx, rdi
    rcx = v3023;

    // 0x1417543fc: shr rcx, 0x3c
    rcx = t29;

    // 0x141754400: mov rsi, rdi
    rsi = v3023;

    // 0x141754403: shr rsi, 0x20
    rsi = t30;

    // 0x141754407: shr rsi, cl
    rsi = t31;

    // 0x14175440a: xor rsi, rdi
    rsi = t32;

    // 0x14175440d: imul rsi, rax
    rsi = t33;

    // 0x141754411: xor rsi, r10
    rsi = t34;

    // 0x14175441e: mov r8, r9
    r8 = v2794;

    // 0x141754421: mov ecx, r8d
    rcx = t35;

    // 0x141754424: and ecx, 0x3ffe0
    rcx = t36;

    // 0x14175442a: mov rdi, r9
    rdi = v2794;

    // 0x141754434: shr rdi, 5
    rdi = t37;

    // 0x141754442: and r8, rdi
    r8 = t38;

    // 0x141754445: and edi, 0x7fffe000
    rdi = t39;

    // 0x14175444b: shr ecx, 5
    rcx = t40;

    // 0x14175444e: or rcx, rdi
    rcx = t41;

    // 0x141754451: or r8, rcx
    r8 = t42;

    // 0x14175445b: shl rcx, 0x24
    rcx = t43;

    // 0x14175445f: mov edi, r9d
    rdi = t44;

    // 0x141754462: and edi, 0x1f
    rdi = t45;

    // 0x141754465: shl rdi, 0x1f
    rdi = t46;

    // 0x141754469: or rdi, rcx
    rdi = t47;

    // 0x141754476: mov r9, rdi
    r9 = v3180;

    // 0x141754479: mov r10, rdi
    r10 = v3180;

    // 0x14175447c: xor r9, r8
    r9 = t48;

    // 0x14175447f: imul r9, r8
    r9 = t49;

    // 0x141754483: mov rcx, r9
    rcx = v3200;

    // 0x141754486: shr rcx, 0x3c
    rcx = t50;

    // 0x14175448a: mov rdi, r9
    rdi = v3200;

    // 0x14175448d: shr rdi, 0x20
    rdi = t51;

    // 0x141754491: shr rdi, cl
    rdi = t52;

    // 0x141754494: xor rax, rsi
    rax = t53;

    // 0x141754497: or rax, rdx
    rax = t54;

    // 0x14175449a: xor rdi, r9
    rdi = t55;

    // 0x1417544a7: mov r9, r10
    r9 = v3191;

    // 0x1417544aa: mov rsi, r10
    rsi = v3191;

    // 0x1417544ad: xor rsi, rdx
    rsi = t56;

    // 0x1417544b0: imul rsi, rdx
    rsi = t57;

    // 0x1417544b4: mov rcx, rsi
    rcx = v3263;

    // 0x1417544b7: shr rcx, 0x3c
    rcx = t58;

    // 0x1417544bb: mov r11, rsi
    r11 = v3263;

    // 0x1417544be: shr r11, 0x20
    r11 = t59;

    // 0x1417544c2: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1417544ca: shr r11, cl
    r11 = t60;

    // 0x1417544cd: imul rdi, r8
    rdi = t61;

    // 0x1417544d1: xor r11, rsi
    r11 = t62;

    // 0x1417544d4: imul r11, rdx
    r11 = t63;

    // 0x1417544d8: xor rdi, r11
    rdi = t64;

    // 0x1417544db: mov rbx, r11
    rbx = v3305;

    // 0x1417544e8: xor rsi, rdi
    rsi = t65;

    // 0x1417544eb: or rsi, rax
    rsi = t66;

    // 0x1417544f8: mov rax, r9
    rax = v3252;

    // 0x1417544fb: mov r8, r9
    r8 = v3252;

    // 0x141754502: xor rax, rdx
    rax = t67;

    // 0x141754505: imul rax, rdx
    rax = t68;

    // 0x141754509: mov rcx, rax
    rcx = v3358;

    // 0x14175450c: shr rcx, 0x3c
    rcx = t69;

    // 0x141754510: mov rdi, rax
    rdi = v3358;

    // 0x141754513: shr rdi, 0x20
    rdi = t70;

    // 0x141754517: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14175451f: shr rdi, cl
    rdi = t71;

    // 0x141754522: xor rdi, rax
    rdi = t72;

    // 0x141754532: imul rdi, rdx
    rdi = t73;

    // 0x14175453a: xor rdi, rbx
    rdi = t74;

    // 0x141754547: xor rcx, rdi
    rcx = t75;

    // 0x141754554: mov r14, rax
    r14 = v3438;

    // 0x14175456a: or rcx, rsi
    rcx = t76;

    // 0x14175456d: sete dil
    rdi = t77;

    // 0x14175457b: xor r8, rsi
    r8 = t78;

    // 0x14175457e: imul r8, rsi
    r8 = t79;

    // 0x141754582: mov rcx, r8
    rcx = v3494;

    // 0x141754585: shr rcx, 0x3c
    rcx = t80;

    // 0x141754589: mov r9, r8
    r9 = v3494;

    // 0x14175458c: shr r9, 0x20
    r9 = t81;

    // 0x141754590: shr r9, cl
    r9 = t82;

    // 0x141754593: xor r9, r8
    r9 = t83;

    // 0x141754596: imul r9, rsi
    r9 = t84;

    // 0x14175459a: xor r9, rbx
    r9 = t85;

    // 0x1417545af: sete al
    rax = t86;

    // 0x1417545b2: and eax, edi
    rax = t87;

    // 0x1417545bc: imul rcx, rax
    rcx = t88;

    // 0x1417545e5: sub rdx, rcx
    rdx = t89;

    // 0x1417545eb: add r11, rcx
    r11 = t90;

    // 0x1417545ee: imul rdx, r13
    rdx = v3628;

    // 0x1417545f2: add r11, rdx
    r11 = t91;

    // 0x1417545f5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14175460d: mov rsi, rax
    rsi = v3677;

    // 0x141754610: mov r9, rax
    r9 = v3677;

    // 0x141754613: xor rsi, rdx
    rsi = v3679;

    // 0x14175461a: mov rcx, rsi
    rcx = v3692;

    // 0x141754621: mov rax, rsi
    rax = v3692;

    // 0x141754635: mov r8, r9
    r8 = v3683;

    // 0x141754638: xor r8, rdi
    r8 = v3721;

    // 0x14175463f: mov rcx, r8
    rcx = v3732;

    // 0x141754646: mov r10, r8
    r10 = v3732;

    // 0x14175467f: mov rdi, r9
    rdi = v3683;

    // 0x141754682: xor rdi, rsi
    rdi = v3799;

    // 0x141754689: mov rcx, rdi
    rcx = v3821;

    // 0x141754690: mov r8, rdi
    r8 = v3821;

    // 0x1417546a4: mov r10, rax
    r10 = v3768;

    // 0x1417546c9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1417546f9: or rcx, rdx
    rcx = v3792;

    // 0x14175470a: mov r8, r9
    r8 = v3683;

    // 0x14175470d: xor r8, rdx
    r8 = v3966;

    // 0x141754714: mov rcx, r8
    rcx = v3977;

    // 0x14175471b: mov rbx, r8
    rbx = v3977;

    // 0x141754722: shr rbx, cl
    rbx = v3992;

    // 0x141754746: mov r14, rax
    r14 = v4038;

    // 0x14175475c: mov rdi, rax
    rdi = v4058;

    // 0x14175475f: mov r10, rax
    r10 = v4058;

    // 0x141754769: mov rcx, rdi
    rcx = v4073;

    // 0x141754770: mov rbx, rdi
    rbx = v4073;

    // 0x14175478b: mov rcx, rax
    rcx = v4111;

    // 0x141754792: mov r9, r12
    r9 = v2673;

    // 0x141754795: mov r12, rax
    r12 = v4111;

    // 0x1417547cb: mov rdi, r10
    rdi = v4064;

    // 0x1417547d5: mov rcx, rdi
    rcx = v4202;

    // 0x1417547dc: mov r8, rdi
    r8 = v4202;

    // 0x14175480e: mov r8, r10
    r8 = v4064;

    // 0x141754818: mov rcx, r8
    rcx = v4280;

    // 0x14175481f: mov r12, r8
    r12 = v4280;

    // 0x141754862: mov rdx, rax
    rdx = v4385;

    // 0x141754876: or rdx, rcx
    rdx = v4356;

    // 0x14175487d: mov rcx, rax
    rcx = v4407;

    // 0x141754880: or rcx, rdx
    rcx = v4443;

    // 0x141754894: imul rax, rcx
    rax = v4463;

    // 0x1417548af: imul rax, rcx
    rax = v4479;

    // 0x1417548c7: imul rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x1417548d3: imul rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x1417548e2: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1417548ec: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x1417548fa: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x141754908: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x141754916: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x141754924: mov rax, qword ptr [r9 + 0x170]
    rax = v2049;

    // 0x141754932: mov r14, qword ptr [r9 + 8]
    r14 = v2048;

    // 0x141754936: mov r8, qword ptr [r9 + 0x120]
    r8 = v2057;

    // 0x141754960: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3925;

    // 0x141754964: mov rdx, rbx
    rdx = v4642;

    // 0x141754974: mov r11, r13
    r11 = v4620;

    // 0x141754977: xor r11, rdi
    r11 = v4654;

    // 0x14175497e: mov rcx, r11
    rcx = v4665;

    // 0x141754985: mov rax, r11
    rax = v4665;

    // 0x14175499c: mov r9, rcx
    r9 = v4696;

    // 0x1417549b7: mov r11, r13
    r11 = v4620;

    // 0x1417549ba: xor r11, rdi
    r11 = v4728;

    // 0x1417549c1: mov rcx, r11
    rcx = v4739;

    // 0x1417549c8: mov rdx, r11
    rdx = v4739;

    // 0x1417549cf: shr rdx, cl
    rdx = v4754;

    // 0x1417549e6: mov r11, r13
    r11 = v4620;

    // 0x1417549e9: xor r11, rdi
    r11 = v4786;

    // 0x1417549f0: mov rcx, r11
    rcx = v4797;

    // 0x1417549f7: mov r12, r11
    r12 = v4797;

    // 0x141754a25: add r14, r9
    r14 = t92;

    // 0x141754a33: add r8, rax
    r8 = t93;

    // 0x141754a47: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3910;

    // 0x141754a69: or r11, rcx
    r11 = v4828;

    // 0x141754a7a: mov r9, r13
    r9 = v4620;

    // 0x141754a7d: xor r9, r11
    r9 = v4955;

    // 0x141754a84: mov rcx, r9
    rcx = v4966;

    // 0x141754a8b: mov r8, r9
    r8 = v4966;

    // 0x141754ab7: mov r9, rcx
    r9 = v5027;

    // 0x141754acc: mov r11, rcx
    r11 = v5049;

    // 0x141754ad8: mov r8, qword ptr [rbp - 0x78]
    r8 = v3664;

    // 0x141754ae6: mov r12, qword ptr [rbp - 8]
    r12 = v3597;

    // 0x141754af8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3556;

    // 0x141754afc: or rcx, r9
    rcx = t94;

    // 0x141754aff: imul rsi, rcx
    rsi = t95;

    // 0x141754b03: add rax, qword ptr [rbp - 0xc8]
    rax = t96;

    // 0x141754b0a: sub rax, rsi
    rax = t97;

    // 0x141754b0d: imul rax, r12
    rax = v5129;

    // 0x141754b18: add rsi, r11
    rsi = t98;

    // 0x141754b2c: mov r12, r14
    r12 = v4904;

    // 0x141754b50: mov r10, qword ptr [rbp - 0x10]
    r10 = v4038;

    // 0x141754b54: imul rax, r10
    rax = v5206;

    // 0x141754b68: mov r9, qword ptr [rbp - 0x40]
    r9 = v3438;

    // 0x141754b99: mov r9, rcx
    r9 = v5110;

    // 0x141754b9c: imul r9, r8
    r9 = t99;

    // 0x141754ba0: imul r11, r10
    r11 = v5286;

    // 0x141754ba7: sub r11, r9
    r11 = t100;

    // 0x141754baa: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3285;

    // 0x141754bb4: add rsi, r9
    rsi = t101;

    // 0x141754bb7: mov r10, qword ptr [rbp - 8]
    r10 = v3597;

    // 0x141754bbb: imul r11, r10
    r11 = v5312;

    // 0x141754bbf: add rsi, r11
    rsi = t102;

    // 0x141754bc2: imul rax, r10
    rax = v5230;

    // 0x141754c02: imul r9, rcx
    r9 = t103;

    // 0x141754c09: sub r8, r9
    r8 = t104;

    // 0x141754c0c: mov rax, qword ptr [rbp - 0x90]
    rax = v4906;

    // 0x141754c16: add rsi, r9
    rsi = t105;

    // 0x141754c19: imul r8, r10
    r8 = v5416;

    // 0x141754c1d: add rsi, r8
    rsi = t106;

    // 0x141754c5d: imul r9, rcx
    r9 = t107;

    // 0x141754c64: sub r8, r9
    r8 = t108;

    // 0x141754c6a: add rsi, r9
    rsi = t109;

    // 0x141754c6d: imul r8, r10
    r8 = v5513;

    // 0x141754c71: add rsi, r8
    rsi = t110;

    // 0x141754cb5: imul r9, rcx
    r9 = t111;

    // 0x141754cb9: sub r8, r9
    r8 = t112;

    // 0x141754cbf: add rsi, r9
    rsi = t113;

    // 0x141754cc2: imul r8, r10
    r8 = v5606;

    // 0x141754cc6: add rsi, r8
    rsi = t114;

    // 0x141754d23: imul r9, qword ptr [rbp - 0x10]
    r9 = v5712;

    // 0x141754d28: imul rcx, r8
    rcx = t115;

    // 0x141754d2f: sub r9, rcx
    r9 = t116;

    // 0x141754d35: add rsi, rcx
    rsi = t117;

    // 0x141754d38: imul r9, r10
    r9 = v5736;

    // 0x141754d3c: add rsi, r9
    rsi = t118;

    // 0x141754d70: imul r8, r10
    r8 = v5811;

    // 0x141754d91: xor r13, r8
    r13 = v5849;

    // 0x141754d98: mov rcx, r13
    rcx = v5858;

    // 0x141754d9f: mov rax, r13
    rax = v5858;

    // 0x141754dc8: mov r8, r11
    r8 = v5373;

    // 0x141754dcb: xor r8, rdi
    r8 = v5911;

    // 0x141754dd2: mov rcx, r8
    rcx = v5922;

    // 0x141754dd9: mov rsi, r8
    rsi = v5922;

    // 0x141754dfb: mov rdi, r11
    rdi = v5373;

    // 0x141754dfe: xor rdi, rdx
    rdi = v5980;

    // 0x141754e05: mov rcx, rdi
    rcx = v5991;

    // 0x141754e0c: mov r9, rdi
    r9 = v5991;

    // 0x141754e37: mov rdi, r11
    rdi = v5373;

    // 0x141754e3a: xor rdi, rdx
    rdi = v6047;

    // 0x141754e41: mov rcx, rdi
    rcx = v6058;

    // 0x141754e48: mov r9, rdi
    r9 = v6058;

    // 0x141754e76: imul r9, qword ptr [rbp - 0x68]
    r9 = v6116;

    // 0x141754e8d: mov rdi, r11
    rdi = v5373;

    // 0x141754e97: mov r10, r11
    r10 = v5373;

    // 0x141754e9a: xor r10, r8
    r10 = v6144;

    // 0x141754ea1: mov rcx, r10
    rcx = v6168;

    // 0x141754ea8: mov r11, r10
    r11 = v6168;

    // 0x141754ee4: mov r11, rdi
    r11 = v6146;

    // 0x141754ee7: xor r11, r10
    r11 = v6246;

    // 0x141754eee: mov rcx, r11
    rcx = v6257;

    // 0x141754ef5: mov rdx, r11
    rdx = v6257;

    // 0x141754f16: mov r11, qword ptr [rbp - 0x88]
    r11 = v2792;

    // 0x141754f1d: xor r11, r10
    r11 = t119;

    // 0x141754f20: imul r11, r10
    r11 = t120;

    // 0x141754f24: mov rcx, r11
    rcx = v6323;

    // 0x141754f27: shr rcx, 0x3c
    rcx = t121;

    // 0x141754f2b: mov rdi, r11
    rdi = v6323;

    // 0x141754f2e: shr rdi, 0x20
    rdi = t122;

    // 0x141754f32: shr rdi, cl
    rdi = t123;

    // 0x141754f42: xor rdi, r11
    rdi = t124;

    // 0x141754f45: imul rdi, r10
    rdi = t125;

    // 0x141754f49: xor rdi, qword ptr [rbp - 0x50]
    rdi = t126;

    // 0x141754f5b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3252;

    // 0x141754f5f: xor r10, rdx
    r10 = t127;

    // 0x141754f62: imul r10, rdx
    r10 = t128;

    // 0x141754f66: mov rcx, r10
    rcx = v6402;

    // 0x141754f69: shr rcx, 0x3c
    rcx = t129;

    // 0x141754f6d: mov r12, r10
    r12 = v6402;

    // 0x141754f70: shr r12, 0x20
    r12 = t130;

    // 0x141754f74: shr r12, cl
    r12 = t131;

    // 0x141754f77: xor r12, r10
    r12 = t132;

    // 0x141754f7a: imul r12, rdx
    r12 = t133;

    // 0x141754f7e: xor r12, qword ptr [rbp - 0x38]
    r12 = t134;

    // 0x141754f86: add rsi, r9
    rsi = v6124;

    // 0x141754f8c: mov rcx, rdi
    rcx = v6373;

    // 0x141754f8f: sub rcx, rsi
    rcx = t135;

    // 0x141754f9c: add rdx, r12
    rdx = t136;

    // 0x141754f9f: add rdx, rcx
    rdx = t137;

    // 0x141754fac: mov r11, qword ptr [rbp - 0x20]
    r11 = v4064;

    // 0x141754fb7: mov rcx, r11
    rcx = v6504;

    // 0x141754fbe: mov rax, r11
    rax = v6504;

    // 0x141754fda: mov r9, qword ptr [rbp - 0x60]
    r9 = v3556;

    // 0x141754fde: imul rdx, r9
    rdx = t138;

    // 0x141754fe2: lea r11, [rsi + rdx]
    r11 = t139;

    // 0x141754ff0: sub r10, r11
    r10 = t140;

    // 0x141754ff3: imul r10, qword ptr [rbp - 0xd0]
    r10 = v6572;

    // 0x141754ffb: mov rbx, rax
    rbx = v6544;

    // 0x141755001: sub rbx, rdx
    rbx = t141;

    // 0x141755004: sub rbx, r10
    rbx = t142;

    // 0x141755011: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3683;

    // 0x141755018: xor rdi, r14
    rdi = v6610;

    // 0x14175501f: mov rax, rdi
    rax = v6621;

    // 0x141755026: mov r13, rdi
    r13 = v6621;

    // 0x14175503c: add rcx, rbx
    rcx = t143;

    // 0x14175504d: sub r13, rdx
    r13 = t144;

    // 0x141755055: sub r13, r10
    r13 = t145;

    // 0x141755058: sub r13, rcx
    r13 = v6700;

    // 0x141755065: add rdx, r13
    rdx = t146;

    // 0x141755068: add r11, qword ptr [rbp - 0xd8]
    r11 = t147;

    // 0x14175506f: add r11, r10
    r11 = t148;

    // 0x141755072: add r11, rcx
    r11 = v6734;

    // 0x14175507f: add rcx, r11
    rcx = t149;

    // 0x141755082: mov rax, qword ptr [rbp - 0xa8]
    rax = v4407;

    // 0x141755089: imul rdx, rax
    rdx = v6718;

    // 0x14175508d: add rcx, rdx
    rcx = t150;

    // 0x14175509f: or edx, r9d
    rdx = t151;

    // 0x1417550a6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4425;

    // 0x1417550aa: or rcx, rdx
    rcx = t152;

    // 0x1417550ad: mov r9, qword ptr [rbp - 0x100]
    r9 = v4862;

    // 0x1417550b4: imul r9, rcx
    r9 = t153;

    // 0x1417550b8: mov r15, rcx
    r15 = v6829;

    // 0x1417550c4: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5373;

    // 0x1417550f4: mov rcx, r10
    rcx = v6857;

    // 0x141755104: mov r11, r10
    r11 = v6857;

    // 0x141755138: mov rbx, r10
    rbx = v6857;

    // 0x14175513f: mov r13, r10
    r13 = v6857;

    // 0x141755190: sub r8, r9
    r8 = t154;

    // 0x141755193: add r8, rcx
    r8 = t155;

    // 0x141755196: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4624;

    // 0x14175519d: mov r11, qword ptr [rbp - 0x90]
    r11 = v4906;

    // 0x1417551a7: add rcx, r9
    rcx = t156;

    // 0x1417551b4: add r14, rcx
    r14 = t157;

    // 0x1417551b7: imul r8, rax
    r8 = v7178;

    // 0x1417551bb: add r14, r8
    r14 = t158;

    // 0x1417551cf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x1417551d6: sub rdx, rcx
    rdx = t159;

    // 0x1417551e3: add rsi, rdx
    rsi = t160;

    // 0x1417551f3: mov rdi, r15
    rdi = v6842;

    // 0x1417551f6: or rdi, rax
    rdi = t161;

    // 0x1417551f9: imul rsi, rdi
    rsi = t162;

    // 0x1417551fd: add r13, rsi
    r13 = t163;

    // 0x141755200: mov rax, qword ptr [rbp - 0x20]
    rax = v4064;

    // 0x141755204: sub rax, r10
    rax = v7288;

    // 0x141755207: imul rax, rdi
    rax = t164;

    // 0x14175520f: add rax, r10
    rax = v7298;

    // 0x141755216: mov r10, qword ptr [rbp - 8]
    r10 = v6809;

    // 0x14175521a: mov rax, r10
    rax = v7332;

    // 0x14175521d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3910;

    // 0x141755224: imul rax, rsi
    rax = t165;

    // 0x141755232: imul rcx, rax
    rcx = t166;

    // 0x141755236: add rcx, r11
    rcx = t167;

    // 0x141755254: imul r8, rax
    r8 = t168;

    // 0x141755258: add r8, rdx
    r8 = t169;

    // 0x14175525b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4445;

    // 0x141755262: imul r8, r9
    r8 = v7375;

    // 0x141755266: add r8, rcx
    r8 = t170;

    // 0x141755269: mov rax, r10
    rax = v7332;

    // 0x14175526c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3252;

    // 0x141755270: imul rax, rdx
    rax = t171;

    // 0x14175527e: imul rcx, rax
    rcx = t172;

    // 0x14175528c: imul rsi, rax
    rsi = t173;

    // 0x141755290: mov rax, rdx
    rax = v7399;

    // 0x141755293: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2794;

    // 0x14175529a: sub rdx, rax
    rdx = t174;

    // 0x14175529d: add rsi, rdx
    rsi = t175;

    // 0x1417552a0: add rcx, rax
    rcx = t176;

    // 0x1417552a3: imul rsi, r9
    rsi = v7429;

    // 0x1417552a7: add rsi, rcx
    rsi = t177;

    // 0x1417552af: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3664;

    // 0x1417552d1: mov rax, qword ptr [rbp - 0xc0]
    rax = v4601;

    // 0x1417552d8: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4549;

    // 0x1417552df: sub r15, rax
    r15 = t178;

    // 0x1417552e2: imul r15, rdi
    r15 = t179;

    // 0x1417552e6: add r15, rax
    r15 = t180;

    // 0x141755301: mov r11, rcx
    r11 = v7459;

    // 0x141755324: mov rbx, r9
    rbx = v7587;

    // 0x14175532b: or rdx, rbx
    rdx = v7499;

    // 0x141755338: mov rax, qword ptr [rbp - 0x120]
    rax = v4124;

    // 0x14175533f: mov r9, qword ptr [rbp - 0x10]
    r9 = v6766;

    // 0x14175534e: mov r9, qword ptr [rbp - 0x20]
    r9 = v7313;

    // 0x141755356: mov r9, qword ptr [rbp - 0x128]
    r9 = v4506;

    // 0x141755376: mov r14, rax
    r14 = v7635;

    // 0x141755390: or rdx, rax
    rdx = v7743;

    // 0x1417553a9: add rax, r11
    rax = v7768;

    // 0x1417553b6: mov r9, qword ptr [rbp - 0x98]
    r9 = v3380;

    // 0x1417553c0: add rcx, r11
    rcx = v7795;

    // 0x1417553c3: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4356;

    // 0x1417553ca: imul rax, r13
    rax = v7783;

    // 0x1417553ce: add r10, rax
    r10 = v7812;

    // 0x1417553dc: add r10, rdi
    r10 = v7816;

    // 0x1417553df: sub rcx, rdi
    rcx = v7832;

    // 0x1417553ef: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4407;

    // 0x1417553f6: imul rax, r15
    rax = v7862;

    // 0x14175540e: mov r8, qword ptr [rbp - 0x138]
    r8 = v4588;

    // 0x141755415: and rax, r8
    rax = t181;

    // 0x141755418: add rax, rax
    rax = t182;

    // 0x141755425: lea rcx, [r8 + rsi]
    rcx = t183;

    // 0x141755429: mov rdi, rcx
    rdi = v7916;

    // 0x14175542c: sub rcx, rax
    rcx = t184;

    // 0x141755439: and rdi, rax
    rdi = t185;

    // 0x14175543c: mov rdx, r8
    rdx = v7897;

    // 0x14175543f: shr rdx, 0x25
    rdx = t186;

    // 0x141755443: shr r8, 0x24
    r8 = t187;

    // 0x141755447: and r8d, 0x34f14a9
    r8 = t188;

    // 0x141755451: adc edx, 0
    rdx = t189;

    // 0x141755454: and rcx, rax
    rcx = t190;

    // 0x14175545a: sbb edx, r8d
    rdx = t191;

    // 0x14175545d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4521;

    // 0x14175546b: add edx, 0x1a78a54
    rdx = t192;

    // 0x141755471: shl rdx, 0x25
    rdx = t193;

    // 0x141755475: or rdx, rcx
    rdx = t194;

    // 0x141755485: sub rcx, rdx
    rcx = t195;

    // 0x141755492: add rsi, rcx
    rsi = t196;

    // 0x141755495: imul rsi, qword ptr [rbp - 8]
    rsi = t197;

    // 0x14175549a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4562;

    // 0x1417554a1: sub rcx, rdx
    rcx = t198;

    // 0x1417554a4: sub rcx, rsi
    rcx = t199;

    // 0x1417554a7: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8079;

    // 0x1417554af: add rsi, rdx
    rsi = t200;

    // 0x1417554b2: add rcx, rsi
    rcx = t201;

    // 0x1417554bc: mov r10, qword ptr [rbp - 0x130]
    r10 = v4883;

    // 0x1417554c3: mov r11, qword ptr [rbp - 0x30]
    r11 = v7269;

    // 0x1417554c7: imul r10, r11
    r10 = t202;

    // 0x1417554cb: add r10, qword ptr [rbp - 0x48]
    r10 = t203;

    // 0x1417554d9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3252;

    // 0x1417554dd: and rsi, rdi
    rsi = t204;

    // 0x1417554e0: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x1417554e7: lea rcx, [rdi + r8]
    rcx = t205;

    // 0x1417554eb: and rdi, r8
    rdi = t206;

    // 0x1417554ee: mov r9, rdi
    r9 = v8149;

    // 0x1417554f1: mov rdi, rcx
    rdi = v8147;

    // 0x1417554f4: sub rcx, r9
    rcx = t207;

    // 0x1417554f7: and rdi, rax
    rdi = t208;

    // 0x1417554fa: shr r8, 0x25
    r8 = t209;

    // 0x1417554fe: mov r9, qword ptr [rbp - 0x160]
    r9 = v3137;

    // 0x141755505: shr r9, 1
    r9 = t210;

    // 0x141755508: mov ebx, r9d
    rbx = t211;

    // 0x14175550b: and ebx, r8d
    rbx = t212;

    // 0x141755511: adc r9d, r8d
    r9 = t213;

    // 0x141755514: and rcx, rax
    rcx = t214;

    // 0x14175551a: sbb r9d, ebx
    r9 = t215;

    // 0x141755524: shl r9, 0x25
    r9 = t216;

    // 0x141755528: or r9, rcx
    r9 = t217;

    // 0x14175552b: mov rax, qword ptr [rbp - 0x150]
    rax = v4575;

    // 0x141755532: sub rax, r9
    rax = t218;

    // 0x141755535: imul rax, r11
    rax = t219;

    // 0x141755539: add rax, r9
    rax = t220;

    // 0x141755543: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4601;

    // 0x14175554a: sub rcx, rdx
    rcx = t221;

    // 0x14175554d: imul rcx, qword ptr [rbp - 0x58]
    rcx = t222;

    // 0x141755552: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5358;

    // 0x141755556: sub rsi, rdx
    rsi = t223;

    // 0x141755559: sub rsi, rcx
    rsi = t224;

    // 0x14175555c: imul rsi, r15
    rsi = v8325;

    // 0x141755560: add rsi, rcx
    rsi = t225;

    // 0x141755563: add rsi, rdx
    rsi = t226;

    // 0x14175556d: add r12, qword ptr [rbp - 0x50]
    r12 = t227;

    // 0x141755571: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5951;

    // 0x141755575: sub r12, rcx
    r12 = t228;

    // 0x141755582: add rax, r12
    rax = t229;

    // 0x141755585: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3556;

    // 0x141755589: imul rax, rdi
    rax = t230;

    // 0x14175558d: add rax, rcx
    rax = t231;

    // 0x14175559a: sub rcx, rax
    rcx = t232;

    // 0x14175559d: imul rcx, r13
    rcx = v8408;

    // 0x1417555a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6544;

    // 0x1417555a5: sub rdx, rax
    rdx = t233;

    // 0x1417555a8: sub rdx, rcx
    rdx = t234;

    // 0x1417555ab: mov rsi, rdx
    rsi = v8430;

    // 0x1417555b8: add rdx, rsi
    rdx = t235;

    // 0x1417555bb: add rax, qword ptr [rbp - 0xd8]
    rax = t236;

    // 0x1417555c2: add rax, rcx
    rax = t237;

    // 0x1417555cf: add rcx, rax
    rcx = t238;

    // 0x1417555d2: mov r9, qword ptr [rbp - 0x70]
    r9 = v4385;

    // 0x1417555da: add rcx, rdx
    rcx = v8468;

    // 0x1417555ee: mov rax, qword ptr [rbp - 0x68]
    rax = v5027;

    // 0x1417555f2: imul rdx, rax
    rdx = v8501;

    // 0x141755615: imul rax, rsi
    rax = v8523;

    // 0x141755619: sub rdx, rcx
    rdx = v8505;

    // 0x141755623: sub rdx, rsi
    rdx = v8529;

    // 0x141755633: imul rdi, r13
    rdi = v8559;

    // 0x14175564b: sub rdx, r8
    rdx = v8571;

    // 0x14175565b: imul r9, r15
    r9 = v8603;

    // 0x141755666: add rax, rcx
    rax = v8615;

    // 0x141755669: add rax, rsi
    rax = v8623;

    // 0x14175566f: add rax, r8
    rax = v8639;

    // 0x141755682: add rcx, qword ptr [rbp - 0x10]
    rcx = t239;

    // 0x141755686: mov r12, r14
    r12 = v7731;

    // 0x141755690: pop rbp
    rbp = v2057;

    // 0x14040cfb1: mov rsp, r12
    rsp = v8681;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7220;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7280;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7672;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7685;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7522;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7449;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7876;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8002;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8099;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8126;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8282;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8345;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8765;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8709;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8709;

    // 0x1401b0898: imul rdx, rax
    rdx = t240;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8839;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t241;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8839;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t242;

    // 0x1401b08aa: shr rbx, cl
    rbx = t243;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t244;

    // 0x1401b08b0: imul rbx, rax
    rbx = t245;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t246;

    // 0x1401b08c1: imul rax, rbx
    rax = t247;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t248;

    // 0x1401b08d2: xor rcx, rax
    rcx = t249;

    // 0x1401b08df: imul rax, rbx
    rax = t250;

    // 0x1401b08ed: xor r8, rax
    r8 = t251;

    // 0x1401b08fa: imul rax, rbx
    rax = t252;

    // 0x1401b0905: sub r9, rax
    r9 = t253;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x14045cb70: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402249fe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140224a0f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141754318: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14175439b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t338;
    *(uint8_t*)0x7fff001fedae = t339;
    *(uint8_t*)0x7fff001fedad = t340;
    *(uint8_t*)0x7fff001fedac = t341;
    *(uint8_t*)0x7fff001fedab = t342;
    *(uint8_t*)0x7fff001fedaa = t343;
    *(uint8_t*)0x7fff001feda9 = t344;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1417543d1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t345;
    *(uint8_t*)0x7fff001fede6 = t346;
    *(uint8_t*)0x7fff001fede5 = t347;
    *(uint8_t*)0x7fff001fede4 = t348;
    *(uint8_t*)0x7fff001fede3 = t349;
    *(uint8_t*)0x7fff001fede2 = t350;
    *(uint8_t*)0x7fff001fede1 = t351;
    *(uint64_t*)0x7fff001fede0 = v2885;

    // 0x141754421: mov ecx, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x141754424: and ecx, 0x3ffe0
    *(bytes<0>*)<sym> = t353;

    // 0x14175442d: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t354;
    *(uint8_t*)0x7fff001fecde = t355;
    *(uint8_t*)0x7fff001fecdd = t356;
    *(uint8_t*)0x7fff001fecdc = t357;
    *(uint8_t*)0x7fff001fecdb = t358;
    *(uint8_t*)0x7fff001fecda = t359;
    *(uint8_t*)0x7fff001fecd9 = t360;
    *(uint64_t*)0x7fff001fecd8 = v2794;

    // 0x141754445: and edi, 0x7fffe000
    *(bytes<0>*)<sym> = t361;

    // 0x14175444b: shr ecx, 5
    *(bytes<0>*)<sym> = t362;

    // 0x141754454: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t363;
    *(uint8_t*)0x7fff001fecd6 = t364;
    *(uint8_t*)0x7fff001fecd5 = t365;
    *(uint8_t*)0x7fff001fecd4 = t366;
    *(uint8_t*)0x7fff001fecd3 = t367;
    *(uint8_t*)0x7fff001fecd2 = t368;
    *(uint8_t*)0x7fff001fecd1 = t369;
    *(uint64_t*)0x7fff001fecd0 = v3137;

    // 0x14175445f: mov edi, r9d
    *(bytes<0>*)<sym> = t370;

    // 0x141754462: and edi, 0x1f
    *(bytes<0>*)<sym> = t371;

    // 0x1417544fe: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v3252;

    // 0x141754536: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v3316;

    // 0x141754557: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3438;

    // 0x1417545a7: cmp r9, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1417545b2: and eax, edi
    *(bytes<0>*)<sym> = t387;

    // 0x1417545b4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t388;
    *(uint8_t*)0x7fff001fedd6 = t389;
    *(uint8_t*)0x7fff001fedd5 = t390;
    *(uint8_t*)0x7fff001fedd4 = t391;
    *(uint8_t*)0x7fff001fedd3 = t392;
    *(uint8_t*)0x7fff001fedd2 = t393;
    *(uint8_t*)0x7fff001fedd1 = t394;
    *(uint64_t*)0x7fff001fedd0 = v3556;

    // 0x1417545cd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x40e39f4e7b0645fa;

    // 0x1417545db: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3285;

    // 0x1417545fd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3664;

    // 0x141754678: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3683;

    // 0x1417546a7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3768;

    // 0x1417546c5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3892;

    // 0x1417546d1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3910;

    // 0x1417546e6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3925;

    // 0x141754739: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141754749: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4038;

    // 0x1417547c7: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4064;

    // 0x1417547f0: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0xee;
    *(uint8_t*)0x7fff001fed46 = 0x46;
    *(uint8_t*)0x7fff001fed45 = 0x4;
    *(uint8_t*)0x7fff001fed44 = 0x5c;
    *(uint8_t*)0x7fff001fed43 = 0xc;
    *(uint8_t*)0x7fff001fed42 = 0x35;
    *(uint8_t*)0x7fff001fed41 = 0x92;
    *(uint64_t*)0x7fff001fed40 = v4149;

    // 0x141754846: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3597;

    // 0x14175484d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4356;

    // 0x141754865: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4385;

    // 0x14175486f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4407;

    // 0x141754879: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4425;

    // 0x141754883: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4445;

    // 0x1417548c0: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v4124;

    // 0x1417548cc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t395;
    *(uint8_t*)0x7fff001fed0e = t396;
    *(uint8_t*)0x7fff001fed0d = t397;
    *(uint8_t*)0x7fff001fed0c = t398;
    *(uint8_t*)0x7fff001fed0b = t399;
    *(uint8_t*)0x7fff001fed0a = t400;
    *(uint8_t*)0x7fff001fed09 = t401;
    *(uint64_t*)0x7fff001fed08 = v4506;

    // 0x1417548db: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t402;
    *(uint8_t*)0x7fff001fecf6 = t403;
    *(uint8_t*)0x7fff001fecf5 = t404;
    *(uint8_t*)0x7fff001fecf4 = t405;
    *(uint8_t*)0x7fff001fecf3 = t406;
    *(uint8_t*)0x7fff001fecf2 = t407;
    *(uint8_t*)0x7fff001fecf1 = t408;
    *(uint64_t*)0x7fff001fecf0 = v4521;

    // 0x1417548e5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf6;
    *(uint8_t*)0x7fff001fed5e = 0x8f;
    *(uint8_t*)0x7fff001fed5d = 0xa7;
    *(uint8_t*)0x7fff001fed5c = 0xed;
    *(uint8_t*)0x7fff001fed5b = 0xc5;
    *(uint8_t*)0x7fff001fed5a = 0x89;
    *(uint8_t*)0x7fff001fed59 = 0xa;
    *(uint64_t*)0x7fff001fed58 = v4536;

    // 0x1417548f3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t409;
    *(uint8_t*)0x7fff001fed6e = t410;
    *(uint8_t*)0x7fff001fed6d = t411;
    *(uint8_t*)0x7fff001fed6c = t412;
    *(uint8_t*)0x7fff001fed6b = t413;
    *(uint8_t*)0x7fff001fed6a = t414;
    *(uint8_t*)0x7fff001fed69 = t415;
    *(uint64_t*)0x7fff001fed68 = v4549;

    // 0x141754901: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t416;
    *(uint8_t*)0x7fff001fecee = t417;
    *(uint8_t*)0x7fff001feced = t418;
    *(uint8_t*)0x7fff001fecec = t419;
    *(uint8_t*)0x7fff001feceb = t420;
    *(uint8_t*)0x7fff001fecea = t421;
    *(uint8_t*)0x7fff001fece9 = t422;
    *(uint64_t*)0x7fff001fece8 = v4562;

    // 0x14175490f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t423;
    *(uint8_t*)0x7fff001fece6 = t424;
    *(uint8_t*)0x7fff001fece5 = t425;
    *(uint8_t*)0x7fff001fece4 = t426;
    *(uint8_t*)0x7fff001fece3 = t427;
    *(uint8_t*)0x7fff001fece2 = t428;
    *(uint8_t*)0x7fff001fece1 = t429;
    *(uint64_t*)0x7fff001fece0 = v4575;

    // 0x14175491d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t430;
    *(uint8_t*)0x7fff001fecfe = t431;
    *(uint8_t*)0x7fff001fecfd = t432;
    *(uint8_t*)0x7fff001fecfc = t433;
    *(uint8_t*)0x7fff001fecfb = t434;
    *(uint8_t*)0x7fff001fecfa = t435;
    *(uint8_t*)0x7fff001fecf9 = t436;
    *(uint64_t*)0x7fff001fecf8 = v4588;

    // 0x14175492b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t437;
    *(uint8_t*)0x7fff001fed76 = t438;
    *(uint8_t*)0x7fff001fed75 = t439;
    *(uint8_t*)0x7fff001fed74 = t440;
    *(uint8_t*)0x7fff001fed73 = t441;
    *(uint8_t*)0x7fff001fed72 = t442;
    *(uint8_t*)0x7fff001fed71 = t443;
    *(uint64_t*)0x7fff001fed70 = v4601;

    // 0x141754959: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x98;
    *(uint8_t*)0x7fff001fed26 = 0x7c;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0xf9;
    *(uint8_t*)0x7fff001fed23 = 0x4d;
    *(uint8_t*)0x7fff001fed22 = 0xad;
    *(uint8_t*)0x7fff001fed21 = 0x3f;
    *(uint64_t*)0x7fff001fed20 = v4624;

    // 0x14175499f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x5e;
    *(uint8_t*)0x7fff001fed2e = 0x6;
    *(uint8_t*)0x7fff001fed2d = 0x14;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0xe1;
    *(uint8_t*)0x7fff001fed2a = 0x59;
    *(uint8_t*)0x7fff001fed29 = 0x78;
    *(uint64_t*)0x7fff001fed28 = v4696;

    // 0x141754a28: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t444;
    *(uint8_t*)0x7fff001fed36 = t445;
    *(uint8_t*)0x7fff001fed35 = t446;
    *(uint8_t*)0x7fff001fed34 = t447;
    *(uint8_t*)0x7fff001fed33 = t448;
    *(uint8_t*)0x7fff001fed32 = t449;
    *(uint8_t*)0x7fff001fed31 = t450;
    *(uint64_t*)0x7fff001fed30 = v4862;

    // 0x141754a36: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t451;
    *(uint8_t*)0x7fff001fed06 = t452;
    *(uint8_t*)0x7fff001fed05 = t453;
    *(uint8_t*)0x7fff001fed04 = t454;
    *(uint8_t*)0x7fff001fed03 = t455;
    *(uint8_t*)0x7fff001fed02 = t456;
    *(uint8_t*)0x7fff001fed01 = t457;
    *(uint64_t*)0x7fff001fed00 = v4883;

    // 0x141754a52: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x24;
    *(uint8_t*)0x7fff001feda6 = 0xd7;
    *(uint8_t*)0x7fff001feda5 = 0x43;
    *(uint8_t*)0x7fff001feda4 = 0xc0;
    *(uint8_t*)0x7fff001feda3 = 0x28;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v4906;

    // 0x141754aa9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141754aba: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5027;

    // 0x141754b14: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xa1;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0x1b;
    *(uint8_t*)0x7fff001fedec = 0xe3;
    *(uint8_t*)0x7fff001fedeb = 0x12;
    *(uint8_t*)0x7fff001fedea = 0xbb;
    *(uint8_t*)0x7fff001fede9 = 0x3a;
    *(uint64_t*)0x7fff001fede8 = v5141;

    // 0x141754b1b: mov dword ptr [rax + rsi], r8d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141754bcf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5358;

    // 0x141754c3b: mov dword ptr [r9 + rsi], r8d
    *(uint8_t*)0x7fff001fee1f = 0xf5;
    *(uint8_t*)0x7fff001fee1e = 0xea;
    *(uint32_t*)0x7fff001fee1c = 0xf5eaaa50;

    // 0x141754ce4: mov word ptr [r9 + rsi], r8w
    *(uint8_t*)0x7fff001fee1d = 0x92;
    *(uint8_t*)0x7fff001fee1c = 0x60;
    *(uint16_t*)0x7fff001fee1c = 0x9260;

    // 0x141754d49: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xca;
    *(uint8_t*)0x7fff001fed9e = 0xf8;
    *(uint8_t*)0x7fff001fed9d = 0xcb;
    *(uint8_t*)0x7fff001fed9c = 0xe6;
    *(uint8_t*)0x7fff001fed9b = 0xf0;
    *(uint8_t*)0x7fff001fed9a = 0xe5;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v3380;

    // 0x141754db3: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5841;

    // 0x141754de6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc;
    *(uint8_t*)0x7fff001fee0e = 0x1c;
    *(uint8_t*)0x7fff001fee0d = 0x96;
    *(uint8_t*)0x7fff001fee0c = 0xc7;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0x54;
    *(uint8_t*)0x7fff001fee09 = 0x5a;
    *(uint64_t*)0x7fff001fee08 = v5951;

    // 0x141754e90: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5373;

    // 0x141754ed3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6228;

    // 0x141754f4d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t458;
    *(uint8_t*)0x7fff001fede6 = t459;
    *(uint8_t*)0x7fff001fede5 = t460;
    *(uint8_t*)0x7fff001fede4 = t461;
    *(uint8_t*)0x7fff001fede3 = t462;
    *(uint8_t*)0x7fff001fede2 = t463;
    *(uint8_t*)0x7fff001fede1 = t464;
    *(uint64_t*)0x7fff001fede0 = v6373;

    // 0x141754fd6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xbd;
    *(uint8_t*)0x7fff001fedfe = 0x6b;
    *(uint8_t*)0x7fff001fedfd = 0x38;
    *(uint8_t*)0x7fff001fedfc = 0xf;
    *(uint8_t*)0x7fff001fedfb = 0xa5;
    *(uint8_t*)0x7fff001fedfa = 0x92;
    *(uint8_t*)0x7fff001fedf9 = 0x46;
    *(uint64_t*)0x7fff001fedf8 = v6544;

    // 0x141755090: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
    *(uint64_t*)0x7fff001fee20 = v6766;

    // 0x14175509f: or edx, r9d
    *(bytes<0>*)<sym> = t472;

    // 0x1417550a2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t473;
    *(uint8_t*)0x7fff001fee2e = t474;
    *(uint8_t*)0x7fff001fee2d = t475;
    *(uint8_t*)0x7fff001fee2c = t476;
    *(uint8_t*)0x7fff001fee2b = t477;
    *(uint8_t*)0x7fff001fee2a = t478;
    *(uint8_t*)0x7fff001fee29 = t479;
    *(uint64_t*)0x7fff001fee28 = v6809;

    // 0x1417550bb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t480;
    *(uint8_t*)0x7fff001fedde = t481;
    *(uint8_t*)0x7fff001feddd = t482;
    *(uint8_t*)0x7fff001feddc = t483;
    *(uint8_t*)0x7fff001feddb = t484;
    *(uint8_t*)0x7fff001fedda = t485;
    *(uint8_t*)0x7fff001fedd9 = t486;
    *(uint64_t*)0x7fff001fedd8 = v6829;

    // 0x141755114: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175511b: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x1beaed7c;

    // 0x14175514e: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175515c: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141755169: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x7b015e55;

    // 0x14175520b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v7269;

    // 0x141755212: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t494;
    *(uint8_t*)0x7fff001fee16 = t495;
    *(uint8_t*)0x7fff001fee15 = t496;
    *(uint8_t*)0x7fff001fee14 = t497;
    *(uint8_t*)0x7fff001fee13 = t498;
    *(uint8_t*)0x7fff001fee12 = t499;
    *(uint8_t*)0x7fff001fee11 = t500;
    *(uint64_t*)0x7fff001fee10 = v7313;

    // 0x14175530f: test ebx, 0x40000000
    *(bytes<0>*)<sym> = 0x40000000;

    // 0x14175531a: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175532e: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141755335: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141755343: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v7637;

    // 0x141755346: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t508;
    *(uint8_t*)0x7fff001fee4e = t509;
    *(uint8_t*)0x7fff001fee4d = t510;
    *(uint8_t*)0x7fff001fee4c = t511;
    *(uint8_t*)0x7fff001fee4b = t512;
    *(uint8_t*)0x7fff001fee4a = t513;
    *(uint8_t*)0x7fff001fee49 = t514;
    *(uint64_t*)0x7fff001fee48 = v7220;

    // 0x14175534a: mov qword ptr [rax + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v7280;

    // 0x141755352: mov qword ptr [rax + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t522;
    *(uint8_t*)0x7fff001fee8e = t523;
    *(uint8_t*)0x7fff001fee8d = t524;
    *(uint8_t*)0x7fff001fee8c = t525;
    *(uint8_t*)0x7fff001fee8b = t526;
    *(uint8_t*)0x7fff001fee8a = t527;
    *(uint8_t*)0x7fff001fee89 = t528;
    *(uint64_t*)0x7fff001fee88 = v7672;

    // 0x14175535d: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t529;
    *(uint8_t*)0x7fff001fee96 = t530;
    *(uint8_t*)0x7fff001fee95 = t531;
    *(uint8_t*)0x7fff001fee94 = t532;
    *(uint8_t*)0x7fff001fee93 = t533;
    *(uint8_t*)0x7fff001fee92 = t534;
    *(uint8_t*)0x7fff001fee91 = t535;
    *(uint64_t*)0x7fff001fee90 = v7685;

    // 0x141755361: mov qword ptr [rax + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
    *(uint64_t*)0x7fff001feec8 = v7522;

    // 0x141755368: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t543;
    *(uint8_t*)0x7fff001feeee = t544;
    *(uint8_t*)0x7fff001feeed = t545;
    *(uint8_t*)0x7fff001feeec = t546;
    *(uint8_t*)0x7fff001feeeb = t547;
    *(uint8_t*)0x7fff001feeea = t548;
    *(uint8_t*)0x7fff001feee9 = t549;
    *(uint64_t*)0x7fff001feee8 = v7389;

    // 0x14175536f: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v7449;

    // 0x1417553fd: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xfd;
    *(uint8_t*)0x7fff001fef36 = 0x80;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0x2a;
    *(uint8_t*)0x7fff001fef33 = 0x9b;
    *(uint8_t*)0x7fff001fef32 = 0xea;
    *(uint8_t*)0x7fff001fef31 = 0xed;
    *(uint64_t*)0x7fff001fef30 = v7876;

    // 0x141755447: and r8d, 0x34f14a9
    *(bytes<0>*)<sym> = t557;

    // 0x14175544e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t558;

    // 0x141755451: adc edx, 0
    *(bytes<0>*)<sym> = t559;

    // 0x141755457: cmp rdi, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x14175545a: sbb edx, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x141755464: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t562;
    *(uint8_t*)0x7fff001fef3e = t563;
    *(uint8_t*)0x7fff001fef3d = t564;
    *(uint8_t*)0x7fff001fef3c = t565;
    *(uint8_t*)0x7fff001fef3b = t566;
    *(uint8_t*)0x7fff001fef3a = t567;
    *(uint8_t*)0x7fff001fef39 = t568;
    *(uint64_t*)0x7fff001fef38 = v8002;

    // 0x14175546b: add edx, 0x1a78a54
    *(bytes<0>*)<sym> = t569;

    // 0x1417554b5: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t570;
    *(uint8_t*)0x7fff001fef46 = t571;
    *(uint8_t*)0x7fff001fef45 = t572;
    *(uint8_t*)0x7fff001fef44 = t573;
    *(uint8_t*)0x7fff001fef43 = t574;
    *(uint8_t*)0x7fff001fef42 = t575;
    *(uint8_t*)0x7fff001fef41 = t576;
    *(uint64_t*)0x7fff001fef40 = v8099;

    // 0x141755508: mov ebx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x14175550b: and ebx, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x14175550e: cmp rdi, rsi
    *(bytes<0>*)<sym> = t579;

    // 0x141755511: adc r9d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x141755517: cmp rdi, rcx
    *(bytes<0>*)<sym> = t581;

    // 0x14175551a: sbb r9d, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x14175551d: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t583;
    *(uint8_t*)0x7fff001fef66 = t584;
    *(uint8_t*)0x7fff001fef65 = t585;
    *(uint8_t*)0x7fff001fef64 = t586;
    *(uint8_t*)0x7fff001fef63 = t587;
    *(uint8_t*)0x7fff001fef62 = t588;
    *(uint8_t*)0x7fff001fef61 = t589;
    *(uint64_t*)0x7fff001fef60 = v8126;

    // 0x14175553c: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t590;
    *(uint8_t*)0x7fff001fef96 = t591;
    *(uint8_t*)0x7fff001fef95 = t592;
    *(uint8_t*)0x7fff001fef94 = t593;
    *(uint8_t*)0x7fff001fef93 = t594;
    *(uint8_t*)0x7fff001fef92 = t595;
    *(uint8_t*)0x7fff001fef91 = t596;
    *(uint64_t*)0x7fff001fef90 = v8282;

    // 0x141755566: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t597;
    *(uint8_t*)0x7fff001fefb6 = t598;
    *(uint8_t*)0x7fff001fefb5 = t599;
    *(uint8_t*)0x7fff001fefb4 = t600;
    *(uint8_t*)0x7fff001fefb3 = t601;
    *(uint8_t*)0x7fff001fefb2 = t602;
    *(uint8_t*)0x7fff001fefb1 = t603;
    *(uint64_t*)0x7fff001fefb0 = v8345;

    // 0x1417555dd: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t604;
    *(uint8_t*)0x7fff001fefde = t605;
    *(uint8_t*)0x7fff001fefdd = t606;
    *(uint8_t*)0x7fff001fefdc = t607;
    *(uint8_t*)0x7fff001fefdb = t608;
    *(uint8_t*)0x7fff001fefda = t609;
    *(uint8_t*)0x7fff001fefd9 = t610;
    *(uint64_t*)0x7fff001fefd8 = v8482;

    // 0x14040cfb4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14040cfb9;

    // 0x14040cfc1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14040cfc5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t611;
    *(uint8_t*)0x7fff001feff6 = t612;
    *(uint8_t*)0x7fff001feff5 = t613;
    *(uint8_t*)0x7fff001feff4 = t614;
    *(uint8_t*)0x7fff001feff3 = t615;
    *(uint8_t*)0x7fff001feff2 = t616;
    *(uint8_t*)0x7fff001feff1 = t617;
    *(uint64_t*)0x7fff001feff0 = v8729;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t618;
    *(uint8_t*)0x7fff001fefee = t619;
    *(uint8_t*)0x7fff001fefed = t620;
    *(uint8_t*)0x7fff001fefec = t621;
    *(uint8_t*)0x7fff001fefeb = t622;
    *(uint8_t*)0x7fff001fefea = t623;
    *(uint8_t*)0x7fff001fefe9 = t624;
    *(uint64_t*)0x7fff001fefe8 = v8761;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t625;
    *(uint8_t*)0x7fff001fefe6 = t626;
    *(uint8_t*)0x7fff001fefe5 = t627;
    *(uint8_t*)0x7fff001fefe4 = t628;
    *(uint8_t*)0x7fff001fefe3 = t629;
    *(uint8_t*)0x7fff001fefe2 = t630;
    *(uint8_t*)0x7fff001fefe1 = t631;
    *(uint64_t*)0x7fff001fefe0 = v8759;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x376b75a00b493102: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t632;
    *(uint8_t*)0x5804ceb89ac3aa30 = t632;

    // 0x376b75a00b493104: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t633;
    *(uint8_t*)0x5804ceb89ac3aa30 = t633;

    // 0x376b75a00b493106: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t634;
    *(uint8_t*)0x5804ceb89ac3aa30 = t634;

    // 0x376b75a00b493108: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t635;
    *(uint8_t*)0x5804ceb89ac3aa30 = t635;

    // 0x376b75a00b49310a: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t636;
    *(uint8_t*)0x5804ceb89ac3aa30 = t636;

    // 0x376b75a00b49310c: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t637;
    *(uint8_t*)0x5804ceb89ac3aa30 = t637;

    // 0x376b75a00b49310e: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t638;
    *(uint8_t*)0x5804ceb89ac3aa30 = t638;

    // 0x376b75a00b493110: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t639;
    *(uint8_t*)0x5804ceb89ac3aa30 = t639;

    // 0x376b75a00b493112: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t640;
    *(uint8_t*)0x5804ceb89ac3aa30 = t640;

    // 0x376b75a00b493114: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t641;
    *(uint8_t*)0x5804ceb89ac3aa30 = t641;

    // 0x376b75a00b493116: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t642;
    *(uint8_t*)0x5804ceb89ac3aa30 = t642;

    // 0x376b75a00b493118: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t643;
    *(uint8_t*)0x5804ceb89ac3aa30 = t643;

    // 0x376b75a00b49311a: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t644;
    *(uint8_t*)0x5804ceb89ac3aa30 = t644;

    // 0x376b75a00b49311c: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t645;
    *(uint8_t*)0x5804ceb89ac3aa30 = t645;

    // 0x376b75a00b49311e: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t646;
    *(uint8_t*)0x5804ceb89ac3aa30 = t646;

    // 0x376b75a00b493120: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t647;
    *(uint8_t*)0x5804ceb89ac3aa30 = t647;

    // 0x376b75a00b493122: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t648;
    *(uint8_t*)0x5804ceb89ac3aa30 = t648;

    // 0x376b75a00b493124: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t649;
    *(uint8_t*)0x5804ceb89ac3aa30 = t649;

    // 0x376b75a00b493126: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t650;
    *(uint8_t*)0x5804ceb89ac3aa30 = t650;

    // 0x376b75a00b493128: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t651;
    *(uint8_t*)0x5804ceb89ac3aa30 = t651;

    // 0x376b75a00b49312a: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t652;
    *(uint8_t*)0x5804ceb89ac3aa30 = t652;

    // 0x376b75a00b49312c: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t653;
    *(uint8_t*)0x5804ceb89ac3aa30 = t653;

    // 0x376b75a00b49312e: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t654;
    *(uint8_t*)0x5804ceb89ac3aa30 = t654;

    // 0x376b75a00b493130: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t655;
    *(uint8_t*)0x5804ceb89ac3aa30 = t655;

    // 0x376b75a00b493132: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t656;
    *(uint8_t*)0x5804ceb89ac3aa30 = t656;

    // 0x376b75a00b493134: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t657;
    *(uint8_t*)0x5804ceb89ac3aa30 = t657;

    // 0x376b75a00b493136: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t658;
    *(uint8_t*)0x5804ceb89ac3aa30 = t658;

    // 0x376b75a00b493138: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t659;
    *(uint8_t*)0x5804ceb89ac3aa30 = t659;

    // 0x376b75a00b49313a: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t660;
    *(uint8_t*)0x5804ceb89ac3aa30 = t660;

    // 0x376b75a00b49313c: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t661;
    *(uint8_t*)0x5804ceb89ac3aa30 = t661;

    // 0x376b75a00b49313e: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t662;
    *(uint8_t*)0x5804ceb89ac3aa30 = t662;

    // 0x376b75a00b493140: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t663;
    *(uint8_t*)0x5804ceb89ac3aa30 = t663;

    // 0x376b75a00b493142: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t664;
    *(uint8_t*)0x5804ceb89ac3aa30 = t664;

    // 0x376b75a00b493144: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t665;
    *(uint8_t*)0x5804ceb89ac3aa30 = t665;

    // 0x376b75a00b493146: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t666;
    *(uint8_t*)0x5804ceb89ac3aa30 = t666;

    // 0x376b75a00b493148: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t667;
    *(uint8_t*)0x5804ceb89ac3aa30 = t667;

    // 0x376b75a00b49314a: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t668;
    *(uint8_t*)0x5804ceb89ac3aa30 = t668;

    // 0x376b75a00b49314c: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t669;
    *(uint8_t*)0x5804ceb89ac3aa30 = t669;

    // 0x376b75a00b49314e: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t670;
    *(uint8_t*)0x5804ceb89ac3aa30 = t670;

    // 0x376b75a00b493150: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t671;
    *(uint8_t*)0x5804ceb89ac3aa30 = t671;

    // 0x376b75a00b493152: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t672;
    *(uint8_t*)0x5804ceb89ac3aa30 = t672;

    // 0x376b75a00b493154: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t673;
    *(uint8_t*)0x5804ceb89ac3aa30 = t673;

    // 0x376b75a00b493156: add byte ptr [rax], al
    *(uint8_t*)0x5804ceb89ac3aa30 = t674;
    *(uint8_t*)0x5804ceb89ac3aa30 = t674;
```
