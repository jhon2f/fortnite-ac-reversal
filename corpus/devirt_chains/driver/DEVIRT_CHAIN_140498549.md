# Devirtualized pseudocode — chain driver_140498549

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498549` |
| seed | `0x4af23a970327235a` |
| insns_emulated | `1185` |
| expected_insns | `1041` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1056 |
| raw mem_writes | 1376 |
| stmts after lifting | 2432 |
| constant-only writes before fold | 1354 |
| constant-only writes after fold  | 1354 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 805 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2837)
    t2 = (v2911 - v2798)
    t3 = (v2921 + v2913)
    t4 = (v2798 + v2837)
    t5 = (v2946 + v2931)
    t6 = (v2971 - v2964)
    t7 = (v2981 + v2973)
    t8 = (v2964 + v2837)
    t9 = (v2995 + v2991)
   t10 = (v3035 * v3022)
   t11 = zext<?>(v3041)
   t12 = zext<?>(v3044)
   t13 = (v3070 >> 0x1b)
   t14 = concat(0x0, (((~(v3088) & ~(v3092)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3274)
   t16 = zext<?>(v3291)
   t17 = (v3283 << 0x1b)
   t18 = (v3045 | v3299)
   t19 = (v3037 >> 0x36)
   t20 = zext<?>(v3327)
   t21 = concat(0x0, (((~(v3345) & ~(v3349)) == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((v3365 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3369)
   t24 = zext<?>(v3377)
   t25 = zext<?>(v3385)
   t26 = (v3394 & v3306)
   t27 = (v3386 << 0x36)
   t28 = (v3396 | v3403)
   t29 = (v2903 - v3612)
   t30 = (v3627 + v3619)
   t31 = (v3612 + v2837)
   t32 = (v3641 + v3637)
   t33 = (v2837 - v3475)
   t34 = (v3702 + v3695)
   t35 = (v3710 - v3668)
   t36 = (v3724 - v3720)
   t37 = (v3740 + v3732)
   t38 = zext<?>(v3814)
   t39 = (v3847 - v3608)
   t40 = (v3839 + v3849)
   t41 = (v3471 - v3608)
   t42 = (v3877 - v3865)
   t43 = (v3865 + v3608)
   t44 = (v3923 + v3849)
   t45 = (v3941 + v3849)
   t46 = (v3869 - v3956)
   t47 = (v3948 - v3956)
   t48 = (v3956 + v3608)
   t49 = (v3998 + v3990)
   t50 = (v4316 ^ v4312)
   t51 = (v4318 * v4312)
   t52 = (v4329 >> 0x3c)
   t53 = (v4338 >> 0x20)
   t54 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
   t55 = (v4347 ^ v4325)
   t56 = (v4363 ^ v4361)
   t57 = (v4367 * v4361)
   t58 = (v4378 >> 0x3c)
   t59 = (v4387 >> 0x20)
   t60 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t61 = (v4354 * v4312)
   t62 = (v4396 ^ v4374)
   t63 = (v4407 * v4361)
   t64 = (v4422 ^ v4420)
   t65 = (v4424 * v4420)
   t66 = (v4435 >> 0x3c)
   t67 = (v4444 >> 0x20)
   t68 = (v4446 >> (zext<64>(extract<7:0>(v4437)) & 0x3f))
   t69 = (v4453 ^ v4431)
   t70 = (v4460 * v4420)
   t71 = (v4467 ^ v4403)
   t72 = (v4478 ^ v4471)
   t73 = (v4489 ^ v4487)
   t74 = (v4491 * v4487)
   t75 = (v4502 >> 0x3c)
   t76 = (v4511 >> 0x20)
   t77 = (v4513 >> (zext<64>(extract<7:0>(v4504)) & 0x3f))
   t78 = (v4520 ^ v4498)
   t79 = (v4527 * v4487)
   t80 = (v4534 ^ v4403)
   t81 = (v4545 ^ v4538)
   t82 = (v4418 ^ v4403)
   t83 = (v4572 + v4554)
   t84 = (v4547 | v4480)
   t85 = concat(0x0, ((v4594 == 1) ? 0x1 : 0x0))
   t86 = (v4600 ^ v4598)
   t87 = (v4602 * v4598)
   t88 = (v4613 >> 0x3c)
   t89 = (v4622 >> 0x20)
   t90 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t91 = (v4631 ^ v4609)
   t92 = (v4638 * v4598)
   t93 = (v4645 ^ v4403)
   t94 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4670)
   t96 = (v4574 * v4678)
   t97 = (v4904 - v4878)
   t98 = (v4914 + v4878)
   t99 = (v5110 - v5102)
  t100 = (v5120 + v5112)
  t101 = (v5146 ^ v5142)
  t102 = (v5148 * v5142)
  t103 = (v5159 >> 0x3c)
  t104 = (v5168 >> 0x20)
  t105 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
  t106 = (v5177 ^ v5155)
  t107 = (v5193 ^ v5191)
  t108 = (v5195 * v5191)
  t109 = (v5206 >> 0x3c)
  t110 = (v5215 >> 0x20)
  t111 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
  t112 = (v5184 * v5142)
  t113 = (v5224 ^ v5202)
  t114 = (v5235 * v5191)
  t115 = (v5231 ^ v5242)
  t116 = (v5255 ^ v5253)
  t117 = (v5257 * v5253)
  t118 = (v5268 >> 0x3c)
  t119 = (v5277 >> 0x20)
  t120 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
  t121 = (v5293 ^ v5246)
  t122 = (v5286 ^ v5264)
  t123 = (v5302 * v5253)
  t124 = (v5309 ^ v5242)
  t125 = (v5320 ^ v5313)
  t126 = (v5340 - v5134)
  t127 = (v5322 | v5295)
  t128 = concat(extract<63:8>(v5367), ((v5372 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v5367), 0x0)
  t130 = (v5385 ^ v5383)
  t131 = (v5387 * v5383)
  t132 = (v5398 >> 0x3c)
  t133 = (v5407 >> 0x20)
  t134 = (v5409 >> (zext<64>(extract<7:0>(v5400)) & 0x3f))
  t135 = (v5416 ^ v5394)
  t136 = (v5423 * v5383)
  t137 = (v5430 ^ v5242)
  t138 = concat(0x0, ((v5456 == 1) ? 0x1 : 0x0))
  t139 = (v5462 ^ v5460)
  t140 = (v5464 * v5460)
  t141 = (v5475 >> 0x3c)
  t142 = (v5484 >> 0x20)
  t143 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t144 = (v5493 ^ v5471)
  t145 = (v5509 * v5460)
  t146 = (v5516 ^ v5242)
  t147 = (v5538 - v5134)
  t148 = (v5598 + v5548)
  t149 = (v5852 - v5844)
  t150 = (v5946 - v5134)
  t151 = (v5985 + v5977)
  t152 = (v5844 + v3107)
  t153 = (v6011 + v6003)
  t154 = (v6057 - v6055)
  t155 = (v6059 + v6048)
  t156 = (v6075 + v6067)
  t157 = (v6100 * v6055)
  t158 = (v6102 - v6094)
  t159 = (v6055 + v6120)
  t160 = -(v6120)
  t161 = (v6149 - v6055)
  t162 = (v6139 ^ v3211)
  t163 = (v6165 + v6173)
  t164 = (v6244 - v6246)
  t165 = (v6256 + v6246)
  t166 = (v6279 * v6281)
  t167 = (v6283 - v6271)
  t168 = (v6281 - v6271)
  t169 = (v6372 | v4671)
  t170 = (v6420 * v6402)
  t171 = (v6426 + v6422)
  t172 = (v6449 * v6242)
  t173 = (v6455 * v6242)
  t174 = (v6463 * v6461)
  t175 = (v6465 + v6451)
  t176 = (v6477 * v3410)
  t177 = (v6483 * v6242)
  t178 = (v6479 + v6485)
  t179 = (v6457 * v6447)
  t180 = (v6489 + v6497)
  t181 = (v6529 * v6242)
  t182 = (v6531 * v6461)
  t183 = (v6533 + v6521)
  t184 = (v6537 + v6521)
  t185 = (v6652 * v6645)
  t186 = (v6741 * v6402)
  t187 = (v6747 + v6743)
  t188 = (v6749 * v3198)
  t189 = (v6774 * v6776)
  t190 = (v6374 * v6776)
  t191 = (v6788 * v6786)
  t192 = (v6790 + v6778)
  t193 = (v6782 * v6772)
  t194 = (v6806 * v6776)
  t195 = (v6776 * v6786)
  t196 = (v6808 + v6802)
  t197 = (v6812 + v6802)
  t198 = (v6949 & v3237)
  t199 = (v6951 | v6643)
  t200 = (v6967 * v6958)
  t201 = (v6973 * v4671)
  t202 = (v6981 * v6975)
  t203 = (v6983 + v6969)
  t204 = (v6958 * v6979)
  t205 = (v6975 * v6965)
  t206 = (v7014 * v3159)
  t207 = (v7010 + v6995)
  t208 = (v7465 + v7472)
  t209 = (v7495 + v7488)
  t210 = (v7515 * v7517)
  t211 = (v7519 + v7472)
  t212 = (v7517 + v7472)
  t213 = (v7472 + v3159)
  t214 = (v6987 + v7511)
  t215 = (v7523 - v7511)
  t216 = (v7531 - v7511)
  t217 = (v7539 - v7511)
  t218 = (v7654 + v4554)
  t219 = (v7656 * v7664)
  t220 = (v7670 - v7666)
  t221 = (v7680 + v7672)
  t222 = (v7704 - v7696)
  t223 = (v7718 - v7696)
  t224 = (v7738 + v7736)
  t225 = (v7696 + v3107)
  t226 = (v7764 + v7756)
  t227 = (v7797 * v7664)
  t228 = (v7803 * v7664)
  t229 = (v7809 + v7805)
  t230 = (v7805 - v7819)
  t231 = (v7831 + v7823)
  t232 = (v7853 + v7845)
  t233 = (v7875 + v7867)
  t234 = (v7897 + v7889)
  t235 = (v7919 + v7911)
  t236 = (v7799 + v3185)
  t237 = (v7933 + v7819)
  t238 = (v7989 + v7981)
  t239 = (v7991 + v6025)
  t240 = (v8091 * v8306)
  t241 = (v8312 >> 0x20)
  t242 = (v8321 >> 0x3c)
  t243 = (v8314 >> (zext<64>(extract<7:0>(v8323)) & 0x3f))
  t244 = (v8330 ^ v8308)
  t245 = (v8339 * v8306)
  t246 = (v8346 ^ v8302)
  t247 = (v8357 * v8350)
  t248 = (v8363 ^ v8359)
  t249 = concat(extract<63:8>(v8365), 0x0)
  t250 = concat(extract<63:8>(v8365), 0x8)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2050)
  t259 = extract<55:48>(v2050)
  t260 = extract<47:40>(v2050)
  t261 = extract<39:32>(v2050)
  t262 = extract<31:24>(v2050)
  t263 = extract<23:16>(v2050)
  t264 = extract<15:8>(v2050)
  t265 = extract<63:56>(v2054)
  t266 = extract<55:48>(v2054)
  t267 = extract<47:40>(v2054)
  t268 = extract<39:32>(v2054)
  t269 = extract<31:24>(v2054)
  t270 = extract<23:16>(v2054)
  t271 = extract<15:8>(v2054)
  t272 = extract<63:56>(v2058)
  t273 = extract<55:48>(v2058)
  t274 = extract<47:40>(v2058)
  t275 = extract<39:32>(v2058)
  t276 = extract<31:24>(v2058)
  t277 = extract<23:16>(v2058)
  t278 = extract<15:8>(v2058)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2053)
  t294 = extract<55:48>(v2053)
  t295 = extract<47:40>(v2053)
  t296 = extract<39:32>(v2053)
  t297 = extract<31:24>(v2053)
  t298 = extract<23:16>(v2053)
  t299 = extract<15:8>(v2053)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<63:56>(v2403)
  t315 = extract<55:48>(v2403)
  t316 = extract<47:40>(v2403)
  t317 = extract<39:32>(v2403)
  t318 = extract<31:24>(v2403)
  t319 = extract<23:16>(v2403)
  t320 = extract<15:8>(v2403)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v3022)
  t336 = extract<55:48>(v3022)
  t337 = extract<47:40>(v3022)
  t338 = extract<39:32>(v3022)
  t339 = extract<31:24>(v3022)
  t340 = extract<23:16>(v3022)
  t341 = extract<15:8>(v3022)
  t342 = extract<31:0>(v3037)
  t343 = (v3041 & 0x7ffffff)
  t344 = -(v3044)
  t345 = extract<63:56>(v3120)
  t346 = extract<55:48>(v3120)
  t347 = extract<47:40>(v3120)
  t348 = extract<39:32>(v3120)
  t349 = extract<31:24>(v3120)
  t350 = extract<23:16>(v3120)
  t351 = extract<15:8>(v3120)
  t352 = extract<63:56>(v3133)
  t353 = extract<55:48>(v3133)
  t354 = extract<47:40>(v3133)
  t355 = extract<39:32>(v3133)
  t356 = extract<31:24>(v3133)
  t357 = extract<23:16>(v3133)
  t358 = extract<15:8>(v3133)
  t359 = extract<63:56>(v3159)
  t360 = extract<55:48>(v3159)
  t361 = extract<47:40>(v3159)
  t362 = extract<39:32>(v3159)
  t363 = extract<31:24>(v3159)
  t364 = extract<23:16>(v3159)
  t365 = extract<15:8>(v3159)
  t366 = extract<63:56>(v3198)
  t367 = extract<55:48>(v3198)
  t368 = extract<47:40>(v3198)
  t369 = extract<39:32>(v3198)
  t370 = extract<31:24>(v3198)
  t371 = extract<23:16>(v3198)
  t372 = extract<15:8>(v3198)
  t373 = extract<63:56>(v3211)
  t374 = extract<55:48>(v3211)
  t375 = extract<47:40>(v3211)
  t376 = extract<39:32>(v3211)
  t377 = extract<31:24>(v3211)
  t378 = extract<23:16>(v3211)
  t379 = extract<15:8>(v3211)
  t380 = extract<63:56>(v3237)
  t381 = extract<55:48>(v3237)
  t382 = extract<47:40>(v3237)
  t383 = extract<39:32>(v3237)
  t384 = extract<31:24>(v3237)
  t385 = extract<23:16>(v3237)
  t386 = extract<15:8>(v3237)
  t387 = (extract<31:0>(v3072) + extract<31:0>(v3094))
  t388 = (0x7ffffff & v3274)
  t389 = extract<31:0>(v3320)
  t390 = -(v3291)
  t391 = (v3274 & 0x7ffffff)
  t392 = (extract<31:0>(v3367) & extract<31:0>(v3094))
  t393 = (v3369 | extract<31:0>(v3351))
  t394 = (v3377 + v3327)
  t395 = extract<63:56>(v3410)
  t396 = extract<55:48>(v3410)
  t397 = extract<47:40>(v3410)
  t398 = extract<39:32>(v3410)
  t399 = extract<31:24>(v3410)
  t400 = extract<23:16>(v3410)
  t401 = extract<15:8>(v3410)
  t402 = extract<31:24>(v3608)
  t403 = extract<23:16>(v3608)
  t404 = extract<15:8>(v3608)
  t405 = extract<31:0>(v3608)
  t406 = zext<?>(v3663)
  t407 = extract<63:56>(v3815)
  t408 = extract<55:48>(v3815)
  t409 = extract<47:40>(v3815)
  t410 = extract<39:32>(v3815)
  t411 = extract<31:24>(v3814)
  t412 = extract<23:16>(v3814)
  t413 = extract<15:8>(v3814)
  t414 = extract<63:56>(v3608)
  t415 = extract<55:48>(v3608)
  t416 = extract<47:40>(v3608)
  t417 = extract<39:32>(v3608)
  t418 = extract<63:56>(v4554)
  t419 = extract<55:48>(v4554)
  t420 = extract<47:40>(v4554)
  t421 = extract<39:32>(v4554)
  t422 = extract<31:24>(v4554)
  t423 = extract<23:16>(v4554)
  t424 = extract<15:8>(v4554)
  t425 = (v4649 - v4656)
  t426 = (extract<31:0>(v4668) & extract<31:0>(v4596))
  t427 = extract<63:56>(v4671)
  t428 = extract<55:48>(v4671)
  t429 = extract<47:40>(v4671)
  t430 = extract<39:32>(v4671)
  t431 = extract<31:24>(v4670)
  t432 = extract<23:16>(v4670)
  t433 = extract<15:8>(v4670)
  t434 = (v5434 - v5441)
  t435 = extract<63:56>(v5520)
  t436 = extract<55:48>(v5520)
  t437 = extract<47:40>(v5520)
  t438 = extract<39:32>(v5520)
  t439 = extract<31:24>(v5520)
  t440 = extract<23:16>(v5520)
  t441 = extract<15:8>(v5520)
  t442 = extract<63:56>(v6025)
  t443 = extract<55:48>(v6025)
  t444 = extract<47:40>(v6025)
  t445 = extract<39:32>(v6025)
  t446 = extract<31:24>(v6025)
  t447 = extract<23:16>(v6025)
  t448 = extract<15:8>(v6025)
  t449 = extract<63:56>(v6353)
  t450 = extract<55:48>(v6353)
  t451 = extract<47:40>(v6353)
  t452 = extract<39:32>(v6353)
  t453 = extract<31:24>(v6353)
  t454 = extract<23:16>(v6353)
  t455 = extract<15:8>(v6353)
  t456 = extract<63:56>(v6428)
  t457 = extract<55:48>(v6428)
  t458 = extract<47:40>(v6428)
  t459 = extract<39:32>(v6428)
  t460 = extract<31:24>(v6428)
  t461 = extract<23:16>(v6428)
  t462 = extract<15:8>(v6428)
  t463 = extract<63:56>(v6581)
  t464 = extract<55:48>(v6581)
  t465 = extract<47:40>(v6581)
  t466 = extract<39:32>(v6581)
  t467 = extract<31:24>(v6581)
  t468 = extract<23:16>(v6581)
  t469 = extract<15:8>(v6581)
  t470 = extract<63:56>(v6757)
  t471 = extract<55:48>(v6757)
  t472 = extract<47:40>(v6757)
  t473 = extract<39:32>(v6757)
  t474 = extract<31:24>(v6757)
  t475 = extract<23:16>(v6757)
  t476 = extract<15:8>(v6757)
  t477 = extract<63:56>(v6858)
  t478 = extract<55:48>(v6858)
  t479 = extract<47:40>(v6858)
  t480 = extract<39:32>(v6858)
  t481 = extract<31:24>(v6858)
  t482 = extract<23:16>(v6858)
  t483 = extract<15:8>(v6858)
  t484 = extract<63:56>(v6995)
  t485 = extract<55:48>(v6995)
  t486 = extract<47:40>(v6995)
  t487 = extract<39:32>(v6995)
  t488 = extract<31:24>(v6995)
  t489 = extract<23:16>(v6995)
  t490 = extract<15:8>(v6995)
  t491 = extract<63:56>(v7016)
  t492 = extract<55:48>(v7016)
  t493 = extract<47:40>(v7016)
  t494 = extract<39:32>(v7016)
  t495 = extract<31:24>(v7016)
  t496 = extract<23:16>(v7016)
  t497 = extract<15:8>(v7016)
  t498 = extract<63:56>(v7318)
  t499 = extract<55:48>(v7318)
  t500 = extract<47:40>(v7318)
  t501 = extract<39:32>(v7318)
  t502 = extract<31:24>(v7318)
  t503 = extract<23:16>(v7318)
  t504 = extract<15:8>(v7318)
  t505 = extract<63:56>(v6234)
  t506 = extract<55:48>(v6234)
  t507 = extract<47:40>(v6234)
  t508 = extract<39:32>(v6234)
  t509 = extract<31:24>(v6234)
  t510 = extract<23:16>(v6234)
  t511 = extract<15:8>(v6234)
  t512 = extract<63:56>(v7342)
  t513 = extract<55:48>(v7342)
  t514 = extract<47:40>(v7342)
  t515 = extract<39:32>(v7342)
  t516 = extract<31:24>(v7342)
  t517 = extract<23:16>(v7342)
  t518 = extract<15:8>(v7342)
  t519 = extract<63:56>(v7355)
  t520 = extract<55:48>(v7355)
  t521 = extract<47:40>(v7355)
  t522 = extract<39:32>(v7355)
  t523 = extract<31:24>(v7355)
  t524 = extract<23:16>(v7355)
  t525 = extract<15:8>(v7355)
  t526 = extract<63:56>(v7368)
  t527 = extract<55:48>(v7368)
  t528 = extract<47:40>(v7368)
  t529 = extract<39:32>(v7368)
  t530 = extract<31:24>(v7368)
  t531 = extract<23:16>(v7368)
  t532 = extract<15:8>(v7368)
  t533 = extract<63:56>(v7394)
  t534 = extract<55:48>(v7394)
  t535 = extract<47:40>(v7394)
  t536 = extract<39:32>(v7394)
  t537 = extract<31:24>(v7394)
  t538 = extract<23:16>(v7394)
  t539 = extract<15:8>(v7394)
  t540 = extract<63:56>(v7407)
  t541 = extract<55:48>(v7407)
  t542 = extract<47:40>(v7407)
  t543 = extract<39:32>(v7407)
  t544 = extract<31:24>(v7407)
  t545 = extract<23:16>(v7407)
  t546 = extract<15:8>(v7407)
  t547 = extract<63:56>(v7635)
  t548 = extract<55:48>(v7635)
  t549 = extract<47:40>(v7635)
  t550 = extract<39:32>(v7635)
  t551 = extract<31:24>(v7635)
  t552 = extract<23:16>(v7635)
  t553 = extract<15:8>(v7635)
  t554 = extract<63:56>(v7778)
  t555 = extract<55:48>(v7778)
  t556 = extract<47:40>(v7778)
  t557 = extract<39:32>(v7778)
  t558 = extract<31:24>(v7778)
  t559 = extract<23:16>(v7778)
  t560 = extract<15:8>(v7778)
  t561 = extract<63:56>(v8071)
  t562 = extract<55:48>(v8071)
  t563 = extract<47:40>(v8071)
  t564 = extract<39:32>(v8071)
  t565 = extract<31:24>(v8071)
  t566 = extract<23:16>(v8071)
  t567 = extract<15:8>(v8071)
  t568 = extract<63:56>(v8047)
  t569 = extract<55:48>(v8047)
  t570 = extract<47:40>(v8047)
  t571 = extract<39:32>(v8047)
  t572 = extract<31:24>(v8047)
  t573 = extract<23:16>(v8047)
  t574 = extract<15:8>(v8047)
  t575 = extract<63:56>(v8069)
  t576 = extract<55:48>(v8069)
  t577 = extract<47:40>(v8069)
  t578 = extract<39:32>(v8069)
  t579 = extract<31:24>(v8069)
  t580 = extract<23:16>(v8069)
  t581 = extract<15:8>(v8069)
  t582 = extract<63:56>(v8055)
  t583 = extract<55:48>(v8055)
  t584 = extract<47:40>(v8055)
  t585 = extract<39:32>(v8055)
  t586 = extract<31:24>(v8055)
  t587 = extract<23:16>(v8055)
  t588 = extract<15:8>(v8055)
  t589 = extract<63:56>(v8087)
  t590 = extract<55:48>(v8087)
  t591 = extract<47:40>(v8087)
  t592 = extract<39:32>(v8087)
  t593 = extract<31:24>(v8087)
  t594 = extract<23:16>(v8087)
  t595 = extract<15:8>(v8087)
  t596 = extract<63:56>(v8085)
  t597 = extract<55:48>(v8085)
  t598 = extract<47:40>(v8085)
  t599 = extract<39:32>(v8085)
  t600 = extract<31:24>(v8085)
  t601 = extract<23:16>(v8085)
  t602 = extract<15:8>(v8085)
  t603 = (v8365 - 0x40)
  t604 = (v8365 - 0x320)
  t605 = extract<63:56>(v8304)
  t606 = extract<55:48>(v8304)
  t607 = extract<47:40>(v8304)
  t608 = extract<39:32>(v8304)
  t609 = extract<31:24>(v8304)
  t610 = extract<23:16>(v8304)
  t611 = extract<15:8>(v8304)
  t612 = extract<63:56>(v8365)
  t613 = extract<55:48>(v8365)
  t614 = extract<47:40>(v8365)
  t615 = extract<39:32>(v8365)
  t616 = extract<31:24>(v8365)
  t617 = extract<23:16>(v8365)
  t618 = extract<15:8>(v8365)
  t619 = extract<63:56>(v8302)
  t620 = extract<55:48>(v8302)
  t621 = extract<47:40>(v8302)
  t622 = extract<39:32>(v8302)
  t623 = extract<31:24>(v8302)
  t624 = extract<23:16>(v8302)
  t625 = extract<15:8>(v8302)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401958bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142053d8a: mov rbp, rsp
    rbp = v2770;

    // 0x142053d94: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142053d9c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142053dc4: mov r8, rdi
    r8 = v2822;

    // 0x142053dcb: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142053e10: sub r10, rdi
    r10 = t1;

    // 0x142053e13: mov rax, r10
    rax = v2903;

    // 0x142053e16: sub rax, rsi
    rax = t2;

    // 0x142053e23: add rdx, rax
    rdx = t3;

    // 0x142053e26: imul rdx, r8
    rdx = v2923;

    // 0x142053e2e: add rsi, rdi
    rsi = t4;

    // 0x142053e31: add rsi, rdx
    rsi = t5;

    // 0x142053e41: mov rax, r10
    rax = v2903;

    // 0x142053e44: sub rax, r9
    rax = t6;

    // 0x142053e51: add rdx, rax
    rdx = t7;

    // 0x142053e54: imul rdx, r8
    rdx = v2983;

    // 0x142053e58: add r9, rdi
    r9 = t8;

    // 0x142053e5b: add r9, rdx
    r9 = t9;

    // 0x142053e64: mov r8, rcx
    r8 = v2792;

    // 0x142053e6a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142053e80: imul rbx, rax
    rbx = t10;

    // 0x142053e84: lea r11d, [rbx + r8]
    r11 = t11;

    // 0x142053e88: and r11d, r14d
    r11 = t12;

    // 0x142053e8b: mov rax, r8
    rax = v3013;

    // 0x142053e97: mov r13, rbx
    r13 = v3037;

    // 0x142053e9a: shr r13, 0x1b
    r13 = t13;

    // 0x142053ea4: seta r15b
    r15 = t14;

    // 0x142053eaf: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142053eba: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142053ec3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142053ed8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142053ee1: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142053eed: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142053efc: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142053f08: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142053f20: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142053f41: add r13d, r15d
    r13 = t15;

    // 0x142053f44: add eax, r13d
    rax = t15;

    // 0x142053f47: and r14d, eax
    r14 = t16;

    // 0x142053f4a: shl rax, 0x1b
    rax = t17;

    // 0x142053f4e: or r11, rax
    r11 = t18;

    // 0x142053f55: shr rbx, 0x36
    rbx = t19;

    // 0x142053f59: add ebx, r8d
    rbx = t20;

    // 0x142053f61: seta al
    rax = t21;

    // 0x142053f6d: sete cl
    rcx = t22;

    // 0x142053f70: and ecx, r15d
    rcx = t23;

    // 0x142053f73: or ecx, eax
    rcx = t24;

    // 0x142053f75: add ecx, ebx
    rcx = t25;

    // 0x142053f81: and rax, r11
    rax = t26;

    // 0x142053f84: shl rcx, 0x36
    rcx = t27;

    // 0x142053f88: or rax, rcx
    rax = t28;

    // 0x142053f9c: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x142053fcf: mov r11, r12
    r11 = v3471;

    // 0x142053fd2: mov r13, qword ptr [rbp - 8]
    r13 = v3172;

    // 0x142053fd9: mov rdx, r11
    rdx = v3477;

    // 0x142053fec: mov rdx, rcx
    rdx = v3497;

    // 0x142053fef: imul rdx, r14
    rdx = v3505;

    // 0x14205401c: mov rax, qword ptr [rbp - 0x10]
    rax = v2856;

    // 0x142054024: sub rcx, r9
    rcx = v3546;

    // 0x142054027: add rbx, r9
    rbx = v3562;

    // 0x14205402a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2822;

    // 0x142054032: add rbx, rcx
    rbx = v3584;

    // 0x14205403f: mov rbx, qword ptr [rcx + rbx]
    rbx = v3410;

    // 0x142054050: sub r10, rcx
    r10 = t29;

    // 0x14205405d: add rdx, r10
    rdx = t30;

    // 0x142054060: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3629;

    // 0x142054065: add rcx, rdi
    rcx = t31;

    // 0x142054068: add rcx, rdx
    rcx = t32;

    // 0x1420540a2: sub rdi, r13
    rdi = t33;

    // 0x1420540a5: add rdi, rdx
    rdi = t34;

    // 0x1420540a8: mov rdx, rcx
    rdx = v3685;

    // 0x1420540ab: imul rdx, r14
    rdx = v3718;

    // 0x1420540af: sub rdi, rsi
    rdi = t35;

    // 0x1420540b2: sub rdi, rdx
    rdi = t36;

    // 0x1420540bf: add r8, rdi
    r8 = t37;

    // 0x1420540c8: mov rdi, r13
    rdi = v3475;

    // 0x1420540ce: mov r11, rax
    r11 = v3570;

    // 0x1420540d5: sub rcx, r8
    rcx = v3750;

    // 0x1420540d8: add rsi, r8
    rsi = v3768;

    // 0x1420540db: mov r13, r9
    r13 = v3592;

    // 0x1420540e2: add rsi, rcx
    rsi = v3790;

    // 0x1420540ef: movzx ecx, byte ptr [rcx + rsi]
    rcx = t38;

    // 0x142054114: mov rcx, rdi
    rcx = v3766;

    // 0x142054117: sub rcx, rbx
    rcx = t39;

    // 0x14205411a: add rdx, rcx
    rdx = t40;

    // 0x14205411d: imul rdx, r14
    rdx = v3857;

    // 0x142054121: sub r12, rbx
    r12 = t41;

    // 0x142054124: mov rsi, r12
    rsi = v3869;

    // 0x142054127: sub rsi, rdx
    rsi = t42;

    // 0x14205412a: add rdx, rbx
    rdx = t43;

    // 0x142054153: add rsi, rcx
    rsi = t44;

    // 0x142054163: add rdi, rcx
    rdi = t45;

    // 0x142054166: imul rsi, r14
    rsi = v3931;

    // 0x14205416a: sub r12, rsi
    r12 = t46;

    // 0x14205416d: sub rdi, rsi
    rdi = t47;

    // 0x142054170: lea rdx, [rsi + rbx]
    rdx = t48;

    // 0x142054178: add rdx, r12
    rdx = v3976;

    // 0x14205417b: sub rdi, r12
    rdi = v3968;

    // 0x142054188: add rcx, rdi
    rcx = t49;

    // 0x14205419a: mov r10, r8
    r10 = v3910;

    // 0x1420541ae: mov rsi, r8
    rsi = v4047;

    // 0x1420541b5: or r9, rsi
    r9 = v4014;

    // 0x1420541b8: mov rsi, r10
    rsi = v4021;

    // 0x1420541bb: mov r11, r10
    r11 = v4021;

    // 0x1420541f1: or rsi, r10
    rsi = v4126;

    // 0x1420541f4: mov r9, r11
    r9 = v4073;

    // 0x142054214: btr rsi, 0x3f
    rsi = v4147;

    // 0x142054219: or rsi, rdi
    rsi = v4196;

    // 0x142054236: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3185;

    // 0x142054253: imul r8, r14
    r8 = v4234;

    // 0x14205426e: add rdi, rsi
    rdi = v4263;

    // 0x14205427f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3159;

    // 0x142054283: mov rdi, r9
    rdi = v4314;

    // 0x142054286: xor rdi, rdx
    rdi = t50;

    // 0x142054289: imul rdi, rdx
    rdi = t51;

    // 0x14205428d: mov rcx, rdi
    rcx = v4325;

    // 0x142054290: shr rcx, 0x3c
    rcx = t52;

    // 0x142054294: mov rsi, rdi
    rsi = v4325;

    // 0x142054297: shr rsi, 0x20
    rsi = t53;

    // 0x14205429b: shr rsi, cl
    rsi = t54;

    // 0x14205429e: xor rsi, rdi
    rsi = t55;

    // 0x1420542ab: mov r8, r9
    r8 = v4314;

    // 0x1420542ae: mov r11, r9
    r11 = v4314;

    // 0x1420542b1: xor r8, rdi
    r8 = t56;

    // 0x1420542b4: imul r8, rdi
    r8 = t57;

    // 0x1420542b8: mov rcx, r8
    rcx = v4374;

    // 0x1420542bb: shr rcx, 0x3c
    rcx = t58;

    // 0x1420542bf: mov r9, r8
    r9 = v4374;

    // 0x1420542c2: shr r9, 0x20
    r9 = t59;

    // 0x1420542c6: shr r9, cl
    r9 = t60;

    // 0x1420542c9: imul rsi, rdx
    rsi = t61;

    // 0x1420542cd: xor r9, r8
    r9 = t62;

    // 0x1420542d0: imul r9, rdi
    r9 = t63;

    // 0x1420542d4: mov r10, r9
    r10 = v4414;

    // 0x1420542e1: mov rdi, r11
    rdi = v4365;

    // 0x1420542e4: xor rdi, rdx
    rdi = t64;

    // 0x1420542e7: imul rdi, rdx
    rdi = t65;

    // 0x1420542eb: mov rcx, rdi
    rcx = v4431;

    // 0x1420542ee: shr rcx, 0x3c
    rcx = t66;

    // 0x1420542f2: mov r9, rdi
    r9 = v4431;

    // 0x1420542f5: shr r9, 0x20
    r9 = t67;

    // 0x1420542f9: shr r9, cl
    r9 = t68;

    // 0x1420542fc: xor r9, rdi
    r9 = t69;

    // 0x1420542ff: imul r9, rdx
    r9 = t70;

    // 0x142054303: xor r9, rsi
    r9 = t71;

    // 0x142054310: xor r8, r9
    r8 = t72;

    // 0x14205431d: mov rdi, r11
    rdi = v4365;

    // 0x142054320: xor rdi, rdx
    rdi = t73;

    // 0x142054323: imul rdi, rdx
    rdi = t74;

    // 0x142054327: mov rcx, rdi
    rcx = v4498;

    // 0x14205432a: shr rcx, 0x3c
    rcx = t75;

    // 0x14205432e: mov r9, rdi
    r9 = v4498;

    // 0x142054331: shr r9, 0x20
    r9 = t76;

    // 0x142054335: shr r9, cl
    r9 = t77;

    // 0x142054338: xor r9, rdi
    r9 = t78;

    // 0x14205433b: imul r9, rdx
    r9 = t79;

    // 0x14205433f: xor r9, rsi
    r9 = t80;

    // 0x14205434c: xor rcx, r9
    rcx = t81;

    // 0x14205434f: xor r10, rsi
    r10 = t82;

    // 0x142054363: add rdx, r10
    rdx = t83;

    // 0x142054368: or rcx, r8
    rcx = t84;

    // 0x14205436b: sete dil
    rdi = t85;

    // 0x142054379: mov r9, r11
    r9 = v4365;

    // 0x14205437c: xor r9, r8
    r9 = t86;

    // 0x14205437f: imul r9, r8
    r9 = t87;

    // 0x142054383: mov rcx, r9
    rcx = v4609;

    // 0x142054386: shr rcx, 0x3c
    rcx = t88;

    // 0x14205438a: mov r10, r9
    r10 = v4609;

    // 0x14205438d: shr r10, 0x20
    r10 = t89;

    // 0x142054391: shr r10, cl
    r10 = t90;

    // 0x142054394: xor r10, r9
    r10 = t91;

    // 0x142054397: imul r10, r8
    r10 = t92;

    // 0x14205439b: xor r10, rsi
    r10 = t93;

    // 0x1420543b0: sete cl
    rcx = t94;

    // 0x1420543b3: and ecx, edi
    rcx = t95;

    // 0x1420543b5: mov r11, rcx
    r11 = v4671;

    // 0x1420543c6: mov r12, qword ptr [rbp - 0x38]
    r12 = v3013;

    // 0x1420543ca: mov rsi, r12
    rsi = v4693;

    // 0x1420543cd: xor rsi, r8
    rsi = v4691;

    // 0x1420543d4: mov rcx, rsi
    rcx = v4704;

    // 0x1420543db: mov rdi, rsi
    rdi = v4704;

    // 0x1420543f2: mov r10, r12
    r10 = v4693;

    // 0x1420543f5: xor r10, r9
    r10 = v4740;

    // 0x1420543fc: mov rcx, r10
    rcx = v4751;

    // 0x142054403: mov rsi, r10
    rsi = v4751;

    // 0x142054425: mov r9, r12
    r9 = v4693;

    // 0x142054428: xor r9, r8
    r9 = v4802;

    // 0x14205442f: mov rcx, r9
    rcx = v4813;

    // 0x142054436: mov r10, r9
    r10 = v4813;

    // 0x142054464: imul rdx, r11
    rdx = t96;

    // 0x142054468: mov r13, r15
    r13 = v3430;

    // 0x142054482: sub rdi, rdx
    rdi = t97;

    // 0x142054485: imul rdi, r9
    rdi = v4906;

    // 0x14205449a: mov r10, r12
    r10 = v4693;

    // 0x14205449d: xor r10, r9
    r10 = v4927;

    // 0x1420544a4: mov rcx, r10
    rcx = v4938;

    // 0x1420544ab: mov r11, r10
    r11 = v4938;

    // 0x1420544d6: mov r10, r8
    r10 = v5009;

    // 0x1420544e7: mov r9, r12
    r9 = v4693;

    // 0x1420544ea: xor r9, r8
    r9 = v5015;

    // 0x1420544f1: mov rcx, r9
    rcx = v5026;

    // 0x1420544f8: mov r11, r9
    r11 = v5026;

    // 0x14205451a: add rdi, rdx
    rdi = t98;

    // 0x14205451d: mov rcx, r11
    rcx = v5084;

    // 0x142054520: sub rcx, rdi
    rcx = t99;

    // 0x14205452d: add rbx, rcx
    rbx = t100;

    // 0x142054534: add rbx, rdi
    rbx = v5102;

    // 0x142054541: mov r14, qword ptr [rbp - 0x28]
    r14 = v3608;

    // 0x142054545: mov rdx, r14
    rdx = v5144;

    // 0x142054548: xor rdx, rdi
    rdx = t101;

    // 0x14205454b: imul rdx, rdi
    rdx = t102;

    // 0x14205454f: mov rcx, rdx
    rcx = v5155;

    // 0x142054552: shr rcx, 0x3c
    rcx = t103;

    // 0x142054556: mov rsi, rdx
    rsi = v5155;

    // 0x142054559: shr rsi, 0x20
    rsi = t104;

    // 0x14205455d: shr rsi, cl
    rsi = t105;

    // 0x142054560: xor rsi, rdx
    rsi = t106;

    // 0x14205456d: mov r9, r14
    r9 = v5144;

    // 0x142054570: xor r9, r8
    r9 = t107;

    // 0x142054573: imul r9, r8
    r9 = t108;

    // 0x142054577: mov rcx, r9
    rcx = v5202;

    // 0x14205457a: shr rcx, 0x3c
    rcx = t109;

    // 0x14205457e: mov rdx, r9
    rdx = v5202;

    // 0x142054581: shr rdx, 0x20
    rdx = t110;

    // 0x142054585: shr rdx, cl
    rdx = t111;

    // 0x142054588: imul rsi, rdi
    rsi = t112;

    // 0x14205458c: xor rdx, r9
    rdx = t113;

    // 0x14205458f: imul rdx, r8
    rdx = t114;

    // 0x142054593: xor rsi, rdx
    rsi = t115;

    // 0x1420545a0: mov r8, r14
    r8 = v5144;

    // 0x1420545a3: xor r8, rdi
    r8 = t116;

    // 0x1420545a6: imul r8, rdi
    r8 = t117;

    // 0x1420545aa: mov rcx, r8
    rcx = v5264;

    // 0x1420545ad: shr rcx, 0x3c
    rcx = t118;

    // 0x1420545b1: mov r9, r8
    r9 = v5264;

    // 0x1420545b4: shr r9, 0x20
    r9 = t119;

    // 0x1420545b8: shr r9, cl
    r9 = t120;

    // 0x1420545c5: xor rcx, rsi
    rcx = t121;

    // 0x1420545c8: xor r9, r8
    r9 = t122;

    // 0x1420545cb: imul r9, rdi
    r9 = t123;

    // 0x1420545cf: xor r9, rdx
    r9 = t124;

    // 0x1420545dc: xor rdi, r9
    rdi = t125;

    // 0x1420545e2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x1420545f3: sub rsi, rbx
    rsi = t126;

    // 0x142054602: or rdi, rcx
    rdi = t127;

    // 0x142054605: sete dil
    rdi = t128;

    // 0x142054609: and dil, r9b
    rdi = t129;

    // 0x142054616: mov r9, r14
    r9 = v5144;

    // 0x142054619: xor r9, r8
    r9 = t130;

    // 0x14205461c: imul r9, r8
    r9 = t131;

    // 0x142054620: mov rcx, r9
    rcx = v5394;

    // 0x142054623: shr rcx, 0x3c
    rcx = t132;

    // 0x142054627: mov r10, r9
    r10 = v5394;

    // 0x14205462a: shr r10, 0x20
    r10 = t133;

    // 0x14205462e: shr r10, cl
    r10 = t134;

    // 0x142054631: xor r10, r9
    r10 = t135;

    // 0x142054634: imul r10, r8
    r10 = t136;

    // 0x142054638: xor r10, rdx
    r10 = t137;

    // 0x14205464b: sete r12b
    r12 = t138;

    // 0x142054659: mov r9, r14
    r9 = v5144;

    // 0x14205465c: xor r9, r8
    r9 = t139;

    // 0x14205465f: imul r9, r8
    r9 = t140;

    // 0x142054663: mov rcx, r9
    rcx = v5471;

    // 0x142054666: shr rcx, 0x3c
    rcx = t141;

    // 0x14205466a: mov rax, r9
    rax = v5471;

    // 0x14205466d: shr rax, 0x20
    rax = t142;

    // 0x142054671: shr rax, cl
    rax = t143;

    // 0x14205467b: xor rax, r9
    rax = t144;

    // 0x14205467e: imul rax, r8
    rax = t145;

    // 0x142054682: xor rax, rdx
    rax = t146;

    // 0x14205468c: mov r8, rax
    r8 = v5520;

    // 0x14205468f: sub r8, rbx
    r8 = t147;

    // 0x142054692: sub r8, rsi
    r8 = v5540;

    // 0x14205469f: mov rax, qword ptr [rbp - 0x48]
    rax = v3146;

    // 0x1420546a3: mov r10, rax
    r10 = v5558;

    // 0x1420546ad: mov rcx, r10
    rcx = v5569;

    // 0x1420546b4: mov rdi, r10
    rdi = v5569;

    // 0x1420546c8: add rdx, r8
    rdx = t148;

    // 0x1420546dc: mov r9, rax
    r9 = v5558;

    // 0x1420546e6: mov rcx, r9
    rcx = v5630;

    // 0x1420546ed: mov r10, r9
    r10 = v5630;

    // 0x142054718: mov r11, rax
    r11 = v5558;

    // 0x142054722: mov rcx, r11
    rcx = v5697;

    // 0x142054729: mov r9, r11
    r9 = v5697;

    // 0x142054747: mov r11, rax
    r11 = v5558;

    // 0x142054751: mov rcx, r11
    rcx = v5755;

    // 0x142054758: mov r14, r11
    r14 = v5755;

    // 0x14205478d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2822;

    // 0x14205479b: add r8, rbx
    r8 = v5134;

    // 0x1420547a8: sub r9, r8
    r9 = t149;

    // 0x1420547d8: mov rcx, rax
    rcx = v5906;

    // 0x1420547df: mov r11, rax
    r11 = v5906;

    // 0x1420547f3: sub r11, rbx
    r11 = t150;

    // 0x1420547f6: sub r11, rsi
    r11 = v5953;

    // 0x1420547f9: sub r11, rdx
    r11 = v5961;

    // 0x1420547fc: sub r11, r9
    r11 = v5969;

    // 0x142054809: add rax, r11
    rax = t151;

    // 0x14205480c: add r8, qword ptr [rbp - 0x98]
    r8 = t152;

    // 0x142054813: add r8, r9
    r8 = v5995;

    // 0x142054820: add rcx, r8
    rcx = t153;

    // 0x142054827: add rcx, rax
    rcx = v6013;

    // 0x142054838: mov rdi, r13
    rdi = v4882;

    // 0x14205483e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3120;

    // 0x142054842: mov rdx, qword ptr [rbp - 8]
    rdx = v3172;

    // 0x142054846: sub rdx, rsi
    rdx = t154;

    // 0x142054849: add rdx, rax
    rdx = t155;

    // 0x142054856: add rax, rdx
    rax = t156;

    // 0x142054859: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5055;

    // 0x14205485d: or rdx, qword ptr [rbp - 0x88]
    rdx = v4886;

    // 0x142054864: imul rax, rdx
    rax = v6077;

    // 0x142054868: mov r8, rdx
    r8 = v6087;

    // 0x142054875: imul r13, rsi
    r13 = t157;

    // 0x142054879: sub r13, rax
    r13 = t158;

    // 0x14205487c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5350;

    // 0x142054884: add r13, rax
    r13 = v6094;

    // 0x1420548a1: lea rax, [rsi + r13]
    rax = t159;

    // 0x1420548a5: neg r13
    r13 = t160;

    // 0x1420548a8: mov r14, r12
    r14 = v5502;

    // 0x1420548ab: mov rdx, r12
    rdx = v5502;

    // 0x1420548b2: sub r13, rsi
    r13 = t161;

    // 0x1420548b5: xor rcx, qword ptr [rbp - 0x40]
    rcx = t162;

    // 0x1420548b9: add r13, rcx
    r13 = t163;

    // 0x1420548bc: add rax, rdx
    rax = v6147;

    // 0x1420548bf: sub r13, rdx
    r13 = v6180;

    // 0x1420548c2: mov rdi, r15
    rdi = v5890;

    // 0x1420548cc: mov rcx, r15
    rcx = v5890;

    // 0x1420548cf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5862;

    // 0x1420548d3: or rcx, rdx
    rcx = v6219;

    // 0x1420548da: mov r9, rcx
    r9 = v6221;

    // 0x1420548dd: add r13, rax
    r13 = v6188;

    // 0x1420548e0: mov r11, qword ptr [rbp - 0x68]
    r11 = v3022;

    // 0x1420548e4: mov rax, r11
    rax = v6242;

    // 0x1420548e7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3608;

    // 0x1420548eb: sub rax, rcx
    rax = t164;

    // 0x1420548ee: imul rax, r8
    rax = v6248;

    // 0x1420548f6: add rax, rcx
    rax = t165;

    // 0x142054903: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3133;

    // 0x14205490a: imul r10, rcx
    r10 = t166;

    // 0x14205490e: sub r10, rax
    r10 = t167;

    // 0x142054915: mov r12, rbx
    r12 = v6114;

    // 0x142054918: sub rcx, rax
    rcx = t168;

    // 0x14205491b: sub rcx, r10
    rcx = v6301;

    // 0x14205491e: add r10, rax
    r10 = v6271;

    // 0x142054921: mov rax, r14
    rax = v6157;

    // 0x142054924: mov r15, r14
    r15 = v6157;

    // 0x142054927: or r15, r9
    r15 = v6232;

    // 0x14205492a: mov r14, r9
    r14 = v6232;

    // 0x142054935: add r10, rcx
    r10 = v6317;

    // 0x14205493c: mov rcx, r8
    rcx = v6098;

    // 0x14205493f: or rcx, qword ptr [rbp - 0x20]
    rcx = t169;

    // 0x142054943: or rdx, rbx
    rdx = v6114;

    // 0x142054946: or rdx, rdi
    rdx = v6204;

    // 0x142054949: or rdx, rcx
    rdx = v6374;

    // 0x14205494c: or rdx, rax
    rdx = v6395;

    // 0x14205495d: imul rsi, rdx
    rsi = t170;

    // 0x14205496b: add rdi, rsi
    rdi = t171;

    // 0x142054980: imul r10, r11
    r10 = t172;

    // 0x142054984: mov rdi, rcx
    rdi = v6374;

    // 0x142054987: imul rdi, r11
    rdi = t173;

    // 0x142054995: mov rsi, rdi
    rsi = v6457;

    // 0x142054998: imul rsi, r8
    rsi = t174;

    // 0x14205499c: add rsi, r10
    rsi = t175;

    // 0x1420549a9: imul r10, qword ptr [rbp - 0xd8]
    r10 = t176;

    // 0x1420549b5: imul rbx, r11
    rbx = t177;

    // 0x1420549b9: add r10, rbx
    r10 = t178;

    // 0x1420549bc: imul rdi, r9
    rdi = t179;

    // 0x1420549c0: add r10, rdi
    r10 = t180;

    // 0x1420549c7: add rsi, r10
    rsi = v6469;

    // 0x1420549ca: sub rdi, r10
    rdi = v6497;

    // 0x1420549d7: mov r10, r11
    r10 = v6242;

    // 0x1420549da: imul r9, r11
    r9 = t181;

    // 0x1420549de: imul r10, r8
    r10 = t182;

    // 0x1420549e2: add r9, rdi
    r9 = t183;

    // 0x1420549e5: add r10, rdi
    r10 = t184;

    // 0x1420549ec: add rsi, r9
    rsi = v6513;

    // 0x1420549ef: sub r10, r9
    r10 = v6549;

    // 0x1420549f6: add r10, rsi
    r10 = v6561;

    // 0x142054a0b: mov r14, qword ptr [rbp - 0x38]
    r14 = v3013;

    // 0x142054a13: mov rdi, rcx
    rdi = v6374;

    // 0x142054a24: mov rsi, rdi
    rsi = v6612;

    // 0x142054a2b: add rsi, r10
    rsi = v6606;

    // 0x142054a35: mov r10, r14
    r10 = v6604;

    // 0x142054a3b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3815;

    // 0x142054a42: or r10, r11
    r10 = v6643;

    // 0x142054a4f: imul rbx, r10
    rbx = t185;

    // 0x142054a5b: add rbx, r10
    rbx = v6654;

    // 0x142054a62: mov rax, r14
    rax = v6604;

    // 0x142054a69: add rbx, rdi
    rbx = v6664;

    // 0x142054a6c: add rax, rdi
    rax = v6672;

    // 0x142054a73: add rsi, rbx
    rsi = v6698;

    // 0x142054a76: sub rax, rbx
    rax = v6690;

    // 0x142054a7d: add rax, rsi
    rax = v6702;

    // 0x142054a8e: imul rsi, rdx
    rsi = t186;

    // 0x142054a9c: add rax, rsi
    rax = t187;

    // 0x142054a9f: imul rax, qword ptr [rbp - 0x50]
    rax = t188;

    // 0x142054ab6: mov r9, qword ptr [rbp - 0x40]
    r9 = v3211;

    // 0x142054aba: imul rdi, r9
    rdi = t189;

    // 0x142054abe: imul rcx, r9
    rcx = t190;

    // 0x142054acc: mov rdx, rcx
    rdx = v6782;

    // 0x142054acf: imul rdx, r8
    rdx = t191;

    // 0x142054ad3: add rdx, rdi
    rdx = t192;

    // 0x142054ad6: imul rcx, rsi
    rcx = t193;

    // 0x142054ae4: imul rsi, r9
    rsi = t194;

    // 0x142054ae8: imul r9, r8
    r9 = t195;

    // 0x142054aec: add rsi, rcx
    rsi = t196;

    // 0x142054aef: add r9, rcx
    r9 = t197;

    // 0x142054af2: mov rax, r12
    rax = v6299;

    // 0x142054af9: add rdx, rsi
    rdx = v6794;

    // 0x142054afc: sub r9, rsi
    r9 = v6824;

    // 0x142054b03: add r9, rdx
    r9 = v6838;

    // 0x142054b0a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3224;

    // 0x142054b20: add rcx, rsi
    rcx = v6877;

    // 0x142054b3f: add rdx, r8
    rdx = v6905;

    // 0x142054b47: add rcx, rdx
    rcx = v6917;

    // 0x142054b4a: sub r8, rdx
    r8 = v6905;

    // 0x142054b52: add r8, rcx
    r8 = v6921;

    // 0x142054b5c: and rcx, qword ptr [rbp - 0x90]
    rcx = t198;

    // 0x142054b63: or rcx, r11
    rcx = t199;

    // 0x142054b74: imul rdx, rcx
    rdx = t200;

    // 0x142054b78: mov r12, rcx
    r12 = v6958;

    // 0x142054b7b: imul r12, qword ptr [rbp - 0x20]
    r12 = t201;

    // 0x142054b8e: imul r11, r12
    r11 = t202;

    // 0x142054b92: add r11, rdx
    r11 = t203;

    // 0x142054b95: imul rcx, rsi
    rcx = t204;

    // 0x142054b9d: imul r12, rax
    r12 = t205;

    // 0x142054ba1: mov rax, qword ptr [rbp - 8]
    rax = v6428;

    // 0x142054ba5: imul rax, qword ptr [rbp - 0x60]
    rax = t206;

    // 0x142054bae: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4021;

    // 0x142054be1: mov rax, r10
    rax = v7031;

    // 0x142054be8: mov rdx, r10
    rdx = v7031;

    // 0x142054c27: mov r15, r10
    r15 = v7031;

    // 0x142054c61: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2673;

    // 0x142054c68: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6025;

    // 0x142054c73: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6353;

    // 0x142054c7b: mov rdi, qword ptr [rbp - 8]
    rdi = v7016;

    // 0x142054c83: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6581;

    // 0x142054c8e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6722;

    // 0x142054c99: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6757;

    // 0x142054ca4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6858;

    // 0x142054cd0: add r12, qword ptr [rbp - 0x58]
    r12 = t207;

    // 0x142054cdd: add rdx, r12
    rdx = t208;

    // 0x142054ce0: add rdx, rax
    rdx = t209;

    // 0x142054ce3: imul rdx, qword ptr [rbp - 0x48]
    rdx = v7503;

    // 0x142054cf2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3237;

    // 0x142054cf9: imul rax, rcx
    rax = t210;

    // 0x142054cfd: add rax, r12
    rax = t211;

    // 0x142054d00: add rcx, r12
    rcx = t212;

    // 0x142054d03: add r12, qword ptr [rbp - 0x60]
    r12 = t213;

    // 0x142054d07: add r11, rdx
    r11 = t214;

    // 0x142054d0a: sub rax, rdx
    rax = t215;

    // 0x142054d0d: sub rcx, rdx
    rcx = t216;

    // 0x142054d10: sub r12, rdx
    r12 = t217;

    // 0x142054d13: mov r10, qword ptr [rbp - 0x70]
    r10 = v5350;

    // 0x142054d1b: add r11, rax
    r11 = v7547;

    // 0x142054d1e: sub rcx, rax
    rcx = v7563;

    // 0x142054d21: sub r12, rax
    r12 = v7571;

    // 0x142054d24: mov r9, qword ptr [rbp - 0x78]
    r9 = v6325;

    // 0x142054d2c: add r11, rcx
    r11 = v7585;

    // 0x142054d2f: sub r12, rcx
    r12 = v7601;

    // 0x142054d37: add r12, r11
    r12 = v7615;

    // 0x142054d4b: add rax, qword ptr [rbp - 0xe0]
    rax = t218;

    // 0x142054d52: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4671;

    // 0x142054d56: imul rax, rsi
    rax = t219;

    // 0x142054d5a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5084;

    // 0x142054d61: sub rdx, rax
    rdx = t220;

    // 0x142054d6e: add rcx, rdx
    rcx = t221;

    // 0x142054d71: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5055;

    // 0x142054d79: add rcx, rax
    rcx = v7666;

    // 0x142054d86: sub rax, rcx
    rax = t222;

    // 0x142054d8d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5520;

    // 0x142054d94: sub rdx, rcx
    rdx = t223;

    // 0x142054d97: sub rdx, rax
    rdx = v7720;

    // 0x142054d9a: mov r8, rdx
    r8 = v7728;

    // 0x142054da7: add rdx, r8
    rdx = t224;

    // 0x142054daa: add rcx, qword ptr [rbp - 0x98]
    rcx = t225;

    // 0x142054db1: add rcx, rax
    rcx = v7748;

    // 0x142054dbe: add rax, rcx
    rax = t226;

    // 0x142054dc5: add rax, rdx
    rax = v7766;

    // 0x142054dd9: imul rax, rsi
    rax = t227;

    // 0x142054de7: imul rdx, rsi
    rdx = t228;

    // 0x142054df5: add rcx, rdx
    rcx = t229;

    // 0x142054df8: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7811;

    // 0x142054e00: sub rdx, rcx
    rdx = t230;

    // 0x142054e0d: add rsi, rdx
    rsi = t231;

    // 0x142054e14: sub rdx, rsi
    rdx = v7823;

    // 0x142054e21: add rdi, rdx
    rdi = t232;

    // 0x142054e28: sub rdx, rdi
    rdx = v7845;

    // 0x142054e35: add r8, rdx
    r8 = t233;

    // 0x142054e3c: sub rdx, r8
    rdx = v7867;

    // 0x142054e49: add r9, rdx
    r9 = t234;

    // 0x142054e51: sub rdx, r9
    rdx = v7889;

    // 0x142054e5e: add r10, rdx
    r10 = t235;

    // 0x142054e69: add rax, qword ptr [rbp - 0xa0]
    rax = t236;

    // 0x142054e70: add rax, rcx
    rax = t237;

    // 0x142054e73: add rax, rsi
    rax = v7941;

    // 0x142054e76: add rax, rdi
    rax = v7949;

    // 0x142054e79: add rax, r8
    rax = v7957;

    // 0x142054e7c: add rax, r9
    rax = v7965;

    // 0x142054e7f: add rax, r10
    rax = v7973;

    // 0x142054e8c: add rcx, rax
    rcx = t238;

    // 0x142054e8f: add rcx, qword ptr [rbp - 0x18]
    rcx = t239;

    // 0x142054e93: mov r12, rbx
    r12 = v7316;

    // 0x142054e9d: pop rbp
    rbp = v2057;

    // 0x1404209b6: mov rsp, r12
    rsp = v8007;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6234;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7342;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7355;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7368;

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
    rax = v7381;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7394;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7407;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6941;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7635;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8041;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8091;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8035;

    // 0x14001ac3d: imul rdx, rax
    rdx = t240;

    // 0x14001ac41: mov r15, rdx
    r15 = v8308;

    // 0x14001ac44: shr r15, 0x20
    r15 = t241;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8308;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t242;

    // 0x14001ac4f: shr r15, cl
    r15 = t243;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t244;

    // 0x14001ac5f: imul r15, rax
    r15 = t245;

    // 0x14001ac63: xor r15, rbx
    r15 = t246;

    // 0x14001ac70: imul rax, r15
    rax = t247;

    // 0x14001ac7e: xor r8, rax
    r8 = t248;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8379;

    // 0x14027c200: mov rax, rcx
    rax = v8381;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t249;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t250;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t251;
    *(uint8_t*)0x7fff001fee4e = t252;
    *(uint8_t*)0x7fff001fee4d = t253;
    *(uint8_t*)0x7fff001fee4c = t254;
    *(uint8_t*)0x7fff001fee4b = t255;
    *(uint8_t*)0x7fff001fee4a = t256;
    *(uint8_t*)0x7fff001fee49 = t257;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t258;
    *(uint8_t*)0x7fff001fee76 = t259;
    *(uint8_t*)0x7fff001fee75 = t260;
    *(uint8_t*)0x7fff001fee74 = t261;
    *(uint8_t*)0x7fff001fee73 = t262;
    *(uint8_t*)0x7fff001fee72 = t263;
    *(uint8_t*)0x7fff001fee71 = t264;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t265;
    *(uint8_t*)0x7fff001fee96 = t266;
    *(uint8_t*)0x7fff001fee95 = t267;
    *(uint8_t*)0x7fff001fee94 = t268;
    *(uint8_t*)0x7fff001fee93 = t269;
    *(uint8_t*)0x7fff001fee92 = t270;
    *(uint8_t*)0x7fff001fee91 = t271;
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
    *(uint8_t*)0x7fff001feecf = t272;
    *(uint8_t*)0x7fff001feece = t273;
    *(uint8_t*)0x7fff001feecd = t274;
    *(uint8_t*)0x7fff001feecc = t275;
    *(uint8_t*)0x7fff001feecb = t276;
    *(uint8_t*)0x7fff001feeca = t277;
    *(uint8_t*)0x7fff001feec9 = t278;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001fef2f = t286;
    *(uint8_t*)0x7fff001fef2e = t287;
    *(uint8_t*)0x7fff001fef2d = t288;
    *(uint8_t*)0x7fff001fef2c = t289;
    *(uint8_t*)0x7fff001fef2b = t290;
    *(uint8_t*)0x7fff001fef2a = t291;
    *(uint8_t*)0x7fff001fef29 = t292;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t293;
    *(uint8_t*)0x7fff001fef3e = t294;
    *(uint8_t*)0x7fff001fef3d = t295;
    *(uint8_t*)0x7fff001fef3c = t296;
    *(uint8_t*)0x7fff001fef3b = t297;
    *(uint8_t*)0x7fff001fef3a = t298;
    *(uint8_t*)0x7fff001fef39 = t299;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t300;
    *(uint8_t*)0x7fff001fef46 = t301;
    *(uint8_t*)0x7fff001fef45 = t302;
    *(uint8_t*)0x7fff001fef44 = t303;
    *(uint8_t*)0x7fff001fef43 = t304;
    *(uint8_t*)0x7fff001fef42 = t305;
    *(uint8_t*)0x7fff001fef41 = t306;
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
    *(uint8_t*)0x7fff001fef67 = t307;
    *(uint8_t*)0x7fff001fef66 = t308;
    *(uint8_t*)0x7fff001fef65 = t309;
    *(uint8_t*)0x7fff001fef64 = t310;
    *(uint8_t*)0x7fff001fef63 = t311;
    *(uint8_t*)0x7fff001fef62 = t312;
    *(uint8_t*)0x7fff001fef61 = t313;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t314;
    *(uint8_t*)0x7fff001fef96 = t315;
    *(uint8_t*)0x7fff001fef95 = t316;
    *(uint8_t*)0x7fff001fef94 = t317;
    *(uint8_t*)0x7fff001fef93 = t318;
    *(uint8_t*)0x7fff001fef92 = t319;
    *(uint8_t*)0x7fff001fef91 = t320;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t321;
    *(uint8_t*)0x7fff001fef9e = t322;
    *(uint8_t*)0x7fff001fef9d = t323;
    *(uint8_t*)0x7fff001fef9c = t324;
    *(uint8_t*)0x7fff001fef9b = t325;
    *(uint8_t*)0x7fff001fef9a = t326;
    *(uint8_t*)0x7fff001fef99 = t327;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t328;
    *(uint8_t*)0x7fff001fefb6 = t329;
    *(uint8_t*)0x7fff001fefb5 = t330;
    *(uint8_t*)0x7fff001fefb4 = t331;
    *(uint8_t*)0x7fff001fefb3 = t332;
    *(uint8_t*)0x7fff001fefb2 = t333;
    *(uint8_t*)0x7fff001fefb1 = t334;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140498560: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401958cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401958dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142053d89: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142053dbd: cmp r11, rax
    *(bytes<0>*)<sym> = 0xad1f32bb1cac02b4;

    // 0x142053dc7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2822;

    // 0x142053de0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xef40abe187c1e218;

    // 0x142053de7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x142053df5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xef40abe187c1e217;

    // 0x142053df8: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0x1d;
    *(uint8_t*)0x7fff001fed8d = 0x8;
    *(uint8_t*)0x7fff001fed8c = 0xc8;
    *(uint8_t*)0x7fff001fed8b = 0x3c;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0x92;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x142053e2a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x142053e72: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t335;
    *(uint8_t*)0x7fff001fedce = t336;
    *(uint8_t*)0x7fff001fedcd = t337;
    *(uint8_t*)0x7fff001fedcc = t338;
    *(uint8_t*)0x7fff001fedcb = t339;
    *(uint8_t*)0x7fff001fedca = t340;
    *(uint8_t*)0x7fff001fedc9 = t341;
    *(uint64_t*)0x7fff001fedc8 = v3022;

    // 0x142053e84: lea r11d, [rbx + r8]
    *(bytes<0>*)<sym> = t342;

    // 0x142053e88: and r11d, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x142053ea1: cmp ecx, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x142053ea8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x142053eb3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbd;
    *(uint8_t*)0x7fff001fed9e = 0x3b;
    *(uint8_t*)0x7fff001fed9d = 0xb8;
    *(uint8_t*)0x7fff001fed9c = 0x33;
    *(uint8_t*)0x7fff001fed9b = 0x37;
    *(uint8_t*)0x7fff001fed9a = 0x11;
    *(uint8_t*)0x7fff001fed99 = 0x49;
    *(uint64_t*)0x7fff001fed98 = v3107;

    // 0x142053ebf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t345;
    *(uint8_t*)0x7fff001fee06 = t346;
    *(uint8_t*)0x7fff001fee05 = t347;
    *(uint8_t*)0x7fff001fee04 = t348;
    *(uint8_t*)0x7fff001fee03 = t349;
    *(uint8_t*)0x7fff001fee02 = t350;
    *(uint8_t*)0x7fff001fee01 = t351;
    *(uint64_t*)0x7fff001fee00 = v3120;

    // 0x142053ec8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t352;
    *(uint8_t*)0x7fff001fed4e = t353;
    *(uint8_t*)0x7fff001fed4d = t354;
    *(uint8_t*)0x7fff001fed4c = t355;
    *(uint8_t*)0x7fff001fed4b = t356;
    *(uint8_t*)0x7fff001fed4a = t357;
    *(uint8_t*)0x7fff001fed49 = t358;
    *(uint64_t*)0x7fff001fed48 = v3133;

    // 0x142053ed4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3146;

    // 0x142053edd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t359;
    *(uint8_t*)0x7fff001fedd6 = t360;
    *(uint8_t*)0x7fff001fedd5 = t361;
    *(uint8_t*)0x7fff001fedd4 = t362;
    *(uint8_t*)0x7fff001fedd3 = t363;
    *(uint8_t*)0x7fff001fedd2 = t364;
    *(uint8_t*)0x7fff001fedd1 = t365;
    *(uint64_t*)0x7fff001fedd0 = v3159;

    // 0x142053ee9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3172;

    // 0x142053ef5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3185;

    // 0x142053f04: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v3198;

    // 0x142053f10: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
    *(uint64_t*)0x7fff001fedf0 = v3211;

    // 0x142053f1c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3224;

    // 0x142053f28: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t380;
    *(uint8_t*)0x7fff001feda6 = t381;
    *(uint8_t*)0x7fff001feda5 = t382;
    *(uint8_t*)0x7fff001feda4 = t383;
    *(uint8_t*)0x7fff001feda3 = t384;
    *(uint8_t*)0x7fff001feda2 = t385;
    *(uint8_t*)0x7fff001feda1 = t386;
    *(uint64_t*)0x7fff001feda0 = v3237;

    // 0x142053f39: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x142053f3d: mov qword ptr [rcx + rsi], r8
    *(uint64_t*)0x7fff001fed38 = v3013;

    // 0x142053f41: add r13d, r15d
    *(bytes<0>*)<sym> = t387;

    // 0x142053f47: and r14d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x142053f59: add ebx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x142053f5e: cmp edx, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x142053f66: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t391;

    // 0x142053f70: and ecx, r15d
    *(bytes<0>*)<sym> = t392;

    // 0x142053f73: or ecx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x142053f75: add ecx, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x142053f8b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t395;
    *(uint8_t*)0x7fff001fed5e = t396;
    *(uint8_t*)0x7fff001fed5d = t397;
    *(uint8_t*)0x7fff001fed5c = t398;
    *(uint8_t*)0x7fff001fed5b = t399;
    *(uint8_t*)0x7fff001fed5a = t400;
    *(uint8_t*)0x7fff001fed59 = t401;
    *(uint64_t*)0x7fff001fed58 = v3410;

    // 0x142053fb3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6e4ba55484515b50;

    // 0x142053fc4: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fed3f = t395;
    *(uint8_t*)0x7fff001fed3e = t396;
    *(uint8_t*)0x7fff001fed3d = t397;
    *(uint8_t*)0x7fff001fed3c = t398;
    *(uint8_t*)0x7fff001fed3b = t399;
    *(uint8_t*)0x7fff001fed3a = t400;
    *(uint8_t*)0x7fff001fed39 = t401;
    *(uint64_t*)0x7fff001fed38 = v3410;

    // 0x142054075: mov dword ptr [rdx + rcx], ebx
    *(uint8_t*)0x7fff001fed3b = t402;
    *(uint8_t*)0x7fff001fed3a = t403;
    *(uint8_t*)0x7fff001fed39 = t404;
    *(uint32_t*)0x7fff001fed38 = t405;

    // 0x1420540ef: movzx ecx, byte ptr [rcx + rsi]
    *(bytes<0>*)<sym> = t406;

    // 0x1420540f3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t407;
    *(uint8_t*)0x7fff001fed6e = t408;
    *(uint8_t*)0x7fff001fed6d = t409;
    *(uint8_t*)0x7fff001fed6c = t410;
    *(uint8_t*)0x7fff001fed6b = t411;
    *(uint8_t*)0x7fff001fed6a = t412;
    *(uint8_t*)0x7fff001fed69 = t413;
    *(uint64_t*)0x7fff001fed68 = v3815;

    // 0x14205412d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v3608;

    // 0x1420541a3: cmp r9d, 0x45
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420541be: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4021;

    // 0x1420541cc: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420541fb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054271: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4293;

    // 0x142054352: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t418;
    *(uint8_t*)0x7fff001fed56 = t419;
    *(uint8_t*)0x7fff001fed55 = t420;
    *(uint8_t*)0x7fff001fed54 = t421;
    *(uint8_t*)0x7fff001fed53 = t422;
    *(uint8_t*)0x7fff001fed52 = t423;
    *(uint8_t*)0x7fff001fed51 = t424;
    *(uint64_t*)0x7fff001fed50 = v4554;

    // 0x1420543a8: cmp r10, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x1420543b3: and ecx, edi
    *(bytes<0>*)<sym> = t426;

    // 0x1420543b8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v4671;

    // 0x142054471: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4886;

    // 0x1420544cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5bd49dcd8718f99;

    // 0x142054505: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5055;

    // 0x142054513: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x7b;
    *(uint8_t*)0x7fff001fed76 = 0xc8;
    *(uint8_t*)0x7fff001fed75 = 0x47;
    *(uint8_t*)0x7fff001fed74 = 0xc;
    *(uint8_t*)0x7fff001fed73 = 0x48;
    *(uint8_t*)0x7fff001fed72 = 0x83;
    *(uint8_t*)0x7fff001fed71 = 0x8d;
    *(uint64_t*)0x7fff001fed70 = v5084;

    // 0x1420545fa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5350;

    // 0x142054648: cmp r10, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x142054685: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v5520;

    // 0x1420547af: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5862;

    // 0x14205482a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t442;
    *(uint8_t*)0x7fff001fee1e = t443;
    *(uint8_t*)0x7fff001fee1d = t444;
    *(uint8_t*)0x7fff001fee1c = t445;
    *(uint8_t*)0x7fff001fee1b = t446;
    *(uint8_t*)0x7fff001fee1a = t447;
    *(uint8_t*)0x7fff001fee19 = t448;
    *(uint64_t*)0x7fff001fee18 = v6025;

    // 0x1420548c5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5890;

    // 0x1420548f2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6098;

    // 0x14205492d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6232;

    // 0x142054938: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t449;
    *(uint8_t*)0x7fff001fee0e = t450;
    *(uint8_t*)0x7fff001fee0d = t451;
    *(uint8_t*)0x7fff001fee0c = t452;
    *(uint8_t*)0x7fff001fee0b = t453;
    *(uint8_t*)0x7fff001fee0a = t454;
    *(uint8_t*)0x7fff001fee09 = t455;
    *(uint64_t*)0x7fff001fee08 = v6353;

    // 0x14205494f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6325;

    // 0x14205496e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v6428;

    // 0x1420549f9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t463;
    *(uint8_t*)0x7fff001fedce = t464;
    *(uint8_t*)0x7fff001fedcd = t465;
    *(uint8_t*)0x7fff001fedcc = t466;
    *(uint8_t*)0x7fff001fedcb = t467;
    *(uint8_t*)0x7fff001fedca = t468;
    *(uint8_t*)0x7fff001fedc9 = t469;
    *(uint64_t*)0x7fff001fedc8 = v6581;

    // 0x142054a80: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6722;

    // 0x142054aa4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t470;
    *(uint8_t*)0x7fff001fede6 = t471;
    *(uint8_t*)0x7fff001fede5 = t472;
    *(uint8_t*)0x7fff001fede4 = t473;
    *(uint8_t*)0x7fff001fede3 = t474;
    *(uint8_t*)0x7fff001fede2 = t475;
    *(uint8_t*)0x7fff001fede1 = t476;
    *(uint64_t*)0x7fff001fede0 = v6757;

    // 0x142054b06: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t477;
    *(uint8_t*)0x7fff001fedf6 = t478;
    *(uint8_t*)0x7fff001fedf5 = t479;
    *(uint8_t*)0x7fff001fedf4 = t480;
    *(uint8_t*)0x7fff001fedf3 = t481;
    *(uint8_t*)0x7fff001fedf2 = t482;
    *(uint8_t*)0x7fff001fedf1 = t483;
    *(uint64_t*)0x7fff001fedf0 = v6858;

    // 0x142054b99: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t484;
    *(uint8_t*)0x7fff001fedde = t485;
    *(uint8_t*)0x7fff001feddd = t486;
    *(uint8_t*)0x7fff001feddc = t487;
    *(uint8_t*)0x7fff001feddb = t488;
    *(uint8_t*)0x7fff001fedda = t489;
    *(uint8_t*)0x7fff001fedd9 = t490;
    *(uint64_t*)0x7fff001fedd8 = v6995;

    // 0x142054baa: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t491;
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2d = t493;
    *(uint8_t*)0x7fff001fee2c = t494;
    *(uint8_t*)0x7fff001fee2b = t495;
    *(uint8_t*)0x7fff001fee2a = t496;
    *(uint8_t*)0x7fff001fee29 = t497;
    *(uint64_t*)0x7fff001fee28 = v7016;

    // 0x142054bf7: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054bff: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054c3b: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054c4c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054c5e: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142054c6c: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v7318;

    // 0x142054c6f: mov qword ptr [rbx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
    *(uint64_t*)0x7fff001fee48 = v6234;

    // 0x142054c77: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t512;
    *(uint8_t*)0x7fff001fee76 = t513;
    *(uint8_t*)0x7fff001fee75 = t514;
    *(uint8_t*)0x7fff001fee74 = t515;
    *(uint8_t*)0x7fff001fee73 = t516;
    *(uint8_t*)0x7fff001fee72 = t517;
    *(uint8_t*)0x7fff001fee71 = t518;
    *(uint64_t*)0x7fff001fee70 = v7342;

    // 0x142054c7f: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t519;
    *(uint8_t*)0x7fff001fee96 = t520;
    *(uint8_t*)0x7fff001fee95 = t521;
    *(uint8_t*)0x7fff001fee94 = t522;
    *(uint8_t*)0x7fff001fee93 = t523;
    *(uint8_t*)0x7fff001fee92 = t524;
    *(uint8_t*)0x7fff001fee91 = t525;
    *(uint64_t*)0x7fff001fee90 = v7355;

    // 0x142054c87: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t526;
    *(uint8_t*)0x7fff001feece = t527;
    *(uint8_t*)0x7fff001feecd = t528;
    *(uint8_t*)0x7fff001feecc = t529;
    *(uint8_t*)0x7fff001feecb = t530;
    *(uint8_t*)0x7fff001feeca = t531;
    *(uint8_t*)0x7fff001feec9 = t532;
    *(uint64_t*)0x7fff001feec8 = v7368;

    // 0x142054c92: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7381;

    // 0x142054c9d: mov qword ptr [rbx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t533;
    *(uint8_t*)0x7fff001fef46 = t534;
    *(uint8_t*)0x7fff001fef45 = t535;
    *(uint8_t*)0x7fff001fef44 = t536;
    *(uint8_t*)0x7fff001fef43 = t537;
    *(uint8_t*)0x7fff001fef42 = t538;
    *(uint8_t*)0x7fff001fef41 = t539;
    *(uint64_t*)0x7fff001fef40 = v7394;

    // 0x142054ca8: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t540;
    *(uint8_t*)0x7fff001fef66 = t541;
    *(uint8_t*)0x7fff001fef65 = t542;
    *(uint8_t*)0x7fff001fef64 = t543;
    *(uint8_t*)0x7fff001fef63 = t544;
    *(uint8_t*)0x7fff001fef62 = t545;
    *(uint8_t*)0x7fff001fef61 = t546;
    *(uint64_t*)0x7fff001fef60 = v7407;

    // 0x142054cb2: mov qword ptr [rbx + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6941;

    // 0x142054d3a: mov qword ptr [rbx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v7635;

    // 0x142054dc8: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t554;
    *(uint8_t*)0x7fff001fefde = t555;
    *(uint8_t*)0x7fff001fefdd = t556;
    *(uint8_t*)0x7fff001fefdc = t557;
    *(uint8_t*)0x7fff001fefdb = t558;
    *(uint8_t*)0x7fff001fefda = t559;
    *(uint8_t*)0x7fff001fefd9 = t560;
    *(uint64_t*)0x7fff001fefd8 = v7778;

    // 0x1404209b9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1404209be;

    // 0x1404209c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1404209ca;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t561;
    *(uint8_t*)0x7fff001feff6 = t562;
    *(uint8_t*)0x7fff001feff5 = t563;
    *(uint8_t*)0x7fff001feff4 = t564;
    *(uint8_t*)0x7fff001feff3 = t565;
    *(uint8_t*)0x7fff001feff2 = t566;
    *(uint8_t*)0x7fff001feff1 = t567;
    *(uint64_t*)0x7fff001feff0 = v8071;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t568;
    *(uint8_t*)0x7fff001fefee = t569;
    *(uint8_t*)0x7fff001fefed = t570;
    *(uint8_t*)0x7fff001fefec = t571;
    *(uint8_t*)0x7fff001fefeb = t572;
    *(uint8_t*)0x7fff001fefea = t573;
    *(uint8_t*)0x7fff001fefe9 = t574;
    *(uint64_t*)0x7fff001fefe8 = v8047;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t575;
    *(uint8_t*)0x7fff001fefe6 = t576;
    *(uint8_t*)0x7fff001fefe5 = t577;
    *(uint8_t*)0x7fff001fefe4 = t578;
    *(uint8_t*)0x7fff001fefe3 = t579;
    *(uint8_t*)0x7fff001fefe2 = t580;
    *(uint8_t*)0x7fff001fefe1 = t581;
    *(uint64_t*)0x7fff001fefe0 = v8069;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8045;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t582;
    *(uint8_t*)0x7fff001fefd6 = t583;
    *(uint8_t*)0x7fff001fefd5 = t584;
    *(uint8_t*)0x7fff001fefd4 = t585;
    *(uint8_t*)0x7fff001fefd3 = t586;
    *(uint8_t*)0x7fff001fefd2 = t587;
    *(uint8_t*)0x7fff001fefd1 = t588;
    *(uint64_t*)0x7fff001fefd0 = v8055;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t589;
    *(uint8_t*)0x7fff001fefce = t590;
    *(uint8_t*)0x7fff001fefcd = t591;
    *(uint8_t*)0x7fff001fefcc = t592;
    *(uint8_t*)0x7fff001fefcb = t593;
    *(uint8_t*)0x7fff001fefca = t594;
    *(uint8_t*)0x7fff001fefc9 = t595;
    *(uint64_t*)0x7fff001fefc8 = v8087;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t596;
    *(uint8_t*)0x7fff001fefc6 = t597;
    *(uint8_t*)0x7fff001fefc5 = t598;
    *(uint8_t*)0x7fff001fefc4 = t599;
    *(uint8_t*)0x7fff001fefc3 = t600;
    *(uint8_t*)0x7fff001fefc2 = t601;
    *(uint8_t*)0x7fff001fefc1 = t602;
    *(uint64_t*)0x7fff001fefc0 = v8085;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t603;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t604;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
    *(uint64_t*)0x7fff001fee90 = v8304;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8406;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t612;
    *(uint8_t*)0x7fff001fee7e = t613;
    *(uint8_t*)0x7fff001fee7d = t614;
    *(uint8_t*)0x7fff001fee7c = t615;
    *(uint8_t*)0x7fff001fee7b = t616;
    *(uint8_t*)0x7fff001fee7a = t617;
    *(uint8_t*)0x7fff001fee79 = t618;
    *(uint64_t*)0x7fff001fee78 = v8365;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8408;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8381;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8402;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t619;
    *(uint8_t*)0x7fff001fee26 = t620;
    *(uint8_t*)0x7fff001fee25 = t621;
    *(uint8_t*)0x7fff001fee24 = t622;
    *(uint8_t*)0x7fff001fee23 = t623;
    *(uint8_t*)0x7fff001fee22 = t624;
    *(uint8_t*)0x7fff001fee21 = t625;
    *(uint64_t*)0x7fff001fee20 = v8302;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
