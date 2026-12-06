# Devirtualized pseudocode — chain driver_1403bac07

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bac07` |
| seed | `0x9858d75a56c3d915` |
| insns_emulated | `3509` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc03e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 5918 |
| stmts after lifting | 2339 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff034
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc040
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2829)
    t2 = (v2874 * v2837)
    t3 = (v2968 - v2882)
    t4 = (v2882 + v2949)
    t5 = (v3211 * v2886)
    t6 = (v3227 - v3213)
    t7 = (v3243 + v3213)
    t8 = zext<?>(v3286)
    t9 = zext<?>(v3289)
   t10 = zext<?>(v3317)
   t11 = zext<?>(v3320)
   t12 = (v3328 >> 0x17)
   t13 = zext<?>(v3337)
   t14 = zext<?>(v3340)
   t15 = concat(0x0, ((v3364 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3372)
   t17 = (v3375 << 0x17)
   t18 = (v3321 | v3377)
   t19 = (v3391 >> 0x2e)
   t20 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3416)
   t22 = zext<?>(v3424)
   t23 = (v3425 << 0x2e)
   t24 = (v3384 & v3440)
   t25 = (v3442 - v3225)
   t26 = (v3449 + v3433)
   t27 = zext<?>(v3533)
   t28 = (v3615 * v2837)
   t29 = zext<?>(v3638)
   t30 = zext<?>(v3654)
   t31 = zext<?>(v3663)
   t32 = (v3655 << 0x17)
   t33 = (v3639 | v3671)
   t34 = zext<?>(v3712)
   t35 = (v3678 & v3732)
   t36 = (v3713 << 0x2e)
   t37 = (v3734 | v3802)
   t38 = (v3986 - v3809)
   t39 = (v4114 - v4122)
   t40 = (v3809 + v4124)
   t41 = (v4148 + v4122)
   t42 = (v4124 + v3117)
   t43 = (v4248 * v4285)
   t44 = (v4287 + v4227)
   t45 = (v4258 - v4291)
   t46 = (v4307 + v4299)
   t47 = (v4335 - v4291)
   t48 = (v4358 + v4350)
   t49 = (v4291 + v2792)
   t50 = (v4663 * v4285)
   t51 = (v4720 + v4667)
   t52 = (v4722 + v4671)
   t53 = (v4665 * v4840)
   t54 = (v5096 + v5088)
   t55 = (v5088 + v5029)
   t56 = (v5128 ^ v5124)
   t57 = (v5130 * v5124)
   t58 = (v5141 >> 0x3c)
   t59 = (v5150 >> 0xe)
   t60 = zext<?>(v5161)
   t61 = (v5154 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
   t62 = (v5171 + v5114)
   t63 = (v5164 ^ v5137)
   t64 = (v5183 * v5124)
   t65 = (v5196 ^ v5194)
   t66 = (v5198 * v5194)
   t67 = (v5209 >> 0x3c)
   t68 = (v5218 >> 0xe)
   t69 = zext<?>(v5231)
   t70 = (v5224 >> (zext<64>(extract<7:0>(v5211)) & 0x3f))
   t71 = (v5234 ^ v5205)
   t72 = (v5241 * v5194)
   t73 = (v5248 ^ v5190)
   t74 = (v5259 ^ v5252)
   t75 = (v5270 ^ v5268)
   t76 = (v5272 * v5268)
   t77 = (v5283 >> 0x3c)
   t78 = (v5292 >> 0xe)
   t79 = zext<?>(v5303)
   t80 = (v5296 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
   t81 = (v5306 ^ v5279)
   t82 = (v5313 * v5268)
   t83 = (v5320 ^ v5190)
   t84 = (v5331 ^ v5324)
   t85 = (v5333 | v5261)
   t86 = concat(extract<63:8>(v5261), ((v5369 == 1) ? 0x1 : 0x0))
   t87 = (v5375 ^ v5373)
   t88 = (v5377 * v5373)
   t89 = (v5388 >> 0x3c)
   t90 = (v5397 >> 0xe)
   t91 = zext<?>(v5408)
   t92 = (v5401 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t93 = (v5411 ^ v5384)
   t94 = (v5418 * v5373)
   t95 = (v5425 ^ v5190)
   t96 = concat(0x0, ((v5453 == 1) ? 0x1 : 0x0))
   t97 = (v5483 ^ v5481)
   t98 = (v5485 * v5481)
   t99 = (v5496 >> 0x3c)
  t100 = (v5505 >> 0xe)
  t101 = zext<?>(v5516)
  t102 = (v5509 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
  t103 = (v5519 ^ v5492)
  t104 = (v5526 * v5481)
  t105 = (v5533 ^ v5190)
  t106 = (v5537 + v5112)
  t107 = (v5606 + v5598)
  t108 = (v5716 + v5643)
  t109 = (v6072 + v5112)
  t110 = (v6119 + v6111)
  t111 = (v6129 + v3009)
  t112 = (v6173 + v6171)
  t113 = (v6251 * v6253)
  t114 = (v6276 * v6259)
  t115 = -(v6295)
  t116 = (v6259 - v6319)
  t117 = (v6255 - v6295)
  t118 = (v6373 - v6295)
  t119 = (v6414 + v6406)
  t120 = (v6471 - v6473)
  t121 = (v6483 * v6475)
  t122 = (v6473 + v6485)
  t123 = (v6491 - v6498)
  t124 = (v6516 + v6506)
  t125 = (v6475 - v6530)
  t126 = (v6546 - v6514)
  t127 = (v6633 - v6635)
  t128 = zext<?>(v6672)
  t129 = zext<?>(v6680)
  t130 = zext<?>(v6706)
  t131 = (v6739 >> 0x1f)
  t132 = zext<?>(v6750)
  t133 = zext<?>(v6753)
  t134 = concat(0x0, (((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6795)
  t137 = zext<?>(v6806)
  t138 = zext<?>(v6814)
  t139 = zext<?>(v6823)
  t140 = zext<?>(v6832)
  t141 = (v6824 << 0x1f)
  t142 = (v6861 >> 0x3e)
  t143 = concat(0x0, extract<7:0>(v6863))
  t144 = zext<?>(v6912)
  t145 = concat(extract<63:8>(v6913), ((v6926 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0) & ((v6926 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0) & ((v6926 == 1) ? 0x1 : 0x0)) | (((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v6954), (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7004)
  t150 = zext<?>(v7013)
  t151 = concat(extract<63:8>(v6991), ((v7027 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (extract<7:0>(v6863) + (((((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0) & ((v6926 == 1) ? 0x1 : 0x0)) | (((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) | (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) | (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6863)))
  t156 = concat(0x0, ((extract<7:0>(v6863) + (((((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0) & ((v6926 == 1) ? 0x1 : 0x0)) | (((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0))) - ((((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) | (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6863))))
  t157 = (v7077 & v6847)
  t158 = zext<?>(v7087)
  t159 = (v7088 << 0x3e)
  t160 = (v7079 | v7090)
  t161 = (v7122 - v7097)
  t162 = (v7124 * v7115)
  t163 = (v7140 - v7097)
  t164 = (v7147 - v7132)
  t165 = (v7163 + v7155)
  t166 = (v7132 + v7097)
  t167 = (v7206 + v2805)
  t168 = (v7208 * v7223)
  t169 = (v7230 + v2949)
  t170 = (v7253 - v7097)
  t171 = (v7255 * v7223)
  t172 = (v7263 + v7097)
  t173 = (v7288 - v7295)
  t174 = (v7353 + v7297)
  t175 = (v7463 - v7453)
  t176 = (v7475 + v7467)
  t177 = (v7440 - v7453)
  t178 = (v7507 + v7499)
  t179 = (v7598 * v7590)
  t180 = (v7612 - v7604)
  t181 = (v7590 - v7628)
  t182 = (v7652 - v7604)
  t183 = (v7683 + v7675)
  t184 = (v7756 + v7748)
  t185 = (v7811 * v7819)
  t186 = (v7825 + v7821)
  t187 = (v7847 + v7839)
  t188 = (v7869 + v7861)
  t189 = (v7819 * v7883)
  t190 = (v7883 + v7889)
  t191 = (v7919 + v7909)
  t192 = (v7943 + v7941)
  t193 = (v7885 + v3087)
  t194 = (v8005 + v6232)
  t195 = (v8021 + v8013)
  t196 = (v8197 * v8195)
  t197 = (v8203 >> 0x20)
  t198 = (v8212 >> 0x3c)
  t199 = (v8205 >> (zext<64>(extract<7:0>(v8214)) & 0x3f))
  t200 = (v8221 ^ v8199)
  t201 = (v8230 * v8195)
  t202 = (v8237 ^ v8191)
  t203 = (v8193 << 0x30)
  t204 = (v8248 | v8087)
  t205 = (v8262 * v8241)
  t206 = -(v8264)
  t207 = (v8280 * v8241)
  t208 = (v8286 ^ v8191)
  t209 = (v8288 ^ v8282)
  t210 = (v8302 * v8241)
  t211 = (v8308 - v8304)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2805)
  t297 = extract<55:48>(v2805)
  t298 = extract<47:40>(v2805)
  t299 = extract<39:32>(v2805)
  t300 = extract<31:24>(v2805)
  t301 = extract<23:16>(v2805)
  t302 = extract<15:8>(v2805)
  t303 = (extract<31:0>(v2805) >> 0x1f)
  t304 = extract<63:56>(v2837)
  t305 = extract<55:48>(v2837)
  t306 = extract<47:40>(v2837)
  t307 = extract<39:32>(v2837)
  t308 = extract<31:24>(v2829)
  t309 = extract<23:16>(v2829)
  t310 = extract<15:8>(v2829)
  t311 = extract<63:56>(v3022)
  t312 = extract<55:48>(v3022)
  t313 = extract<47:40>(v3022)
  t314 = extract<39:32>(v3022)
  t315 = extract<31:24>(v3022)
  t316 = extract<23:16>(v3022)
  t317 = extract<15:8>(v3022)
  t318 = extract<63:56>(v3035)
  t319 = extract<55:48>(v3035)
  t320 = extract<47:40>(v3035)
  t321 = extract<39:32>(v3035)
  t322 = extract<31:24>(v3035)
  t323 = extract<23:16>(v3035)
  t324 = extract<15:8>(v3035)
  t325 = extract<63:56>(v3061)
  t326 = extract<55:48>(v3061)
  t327 = extract<47:40>(v3061)
  t328 = extract<39:32>(v3061)
  t329 = extract<31:24>(v3061)
  t330 = extract<23:16>(v3061)
  t331 = extract<15:8>(v3061)
  t332 = extract<63:56>(v3074)
  t333 = extract<55:48>(v3074)
  t334 = extract<47:40>(v3074)
  t335 = extract<39:32>(v3074)
  t336 = extract<31:24>(v3074)
  t337 = extract<23:16>(v3074)
  t338 = extract<15:8>(v3074)
  t339 = extract<63:56>(v3089)
  t340 = extract<55:48>(v3089)
  t341 = extract<47:40>(v3089)
  t342 = extract<39:32>(v3089)
  t343 = extract<31:24>(v3089)
  t344 = extract<23:16>(v3089)
  t345 = extract<15:8>(v3089)
  t346 = extract<63:56>(v3104)
  t347 = extract<55:48>(v3104)
  t348 = extract<47:40>(v3104)
  t349 = extract<39:32>(v3104)
  t350 = extract<31:24>(v3104)
  t351 = extract<23:16>(v3104)
  t352 = extract<15:8>(v3104)
  t353 = extract<63:56>(v3117)
  t354 = extract<55:48>(v3117)
  t355 = extract<47:40>(v3117)
  t356 = extract<39:32>(v3117)
  t357 = extract<31:24>(v3117)
  t358 = extract<23:16>(v3117)
  t359 = extract<15:8>(v3117)
  t360 = extract<63:56>(v3130)
  t361 = extract<55:48>(v3130)
  t362 = extract<47:40>(v3130)
  t363 = extract<39:32>(v3130)
  t364 = extract<31:24>(v3130)
  t365 = extract<23:16>(v3130)
  t366 = extract<15:8>(v3130)
  t367 = extract<63:56>(v3145)
  t368 = extract<55:48>(v3145)
  t369 = extract<47:40>(v3145)
  t370 = extract<39:32>(v3145)
  t371 = extract<31:24>(v3145)
  t372 = extract<23:16>(v3145)
  t373 = extract<15:8>(v3145)
  t374 = extract<31:0>(v3143)
  t375 = (v3286 & 0x7fffff)
  t376 = extract<31:24>(v3289)
  t377 = extract<23:16>(v3289)
  t378 = extract<15:8>(v3289)
  t379 = extract<31:0>((v3143 + v3304))
  t380 = (v3317 & 0x7fffff)
  t381 = extract<31:0>(v3330)
  t382 = (v3337 & 0x7fffff)
  t383 = extract<31:24>(v3340)
  t384 = extract<23:16>(v3340)
  t385 = extract<15:8>(v3340)
  t386 = extract<7:0>(v3340)
  t387 = (v3320 - 0x118)
  t388 = extract<31:0>((v3370 + v3330))
  t389 = (v3372 & 0x7fffff)
  t390 = (extract<31:0>(v3414) & extract<31:0>(v3370))
  t391 = (v3416 + extract<31:0>(v3393))
  t392 = (extract<31:0>(v3143) + 0x418)
  t393 = extract<63:56>(v3623)
  t394 = extract<55:48>(v3623)
  t395 = extract<47:40>(v3623)
  t396 = extract<39:32>(v3623)
  t397 = extract<31:24>(v3623)
  t398 = extract<23:16>(v3623)
  t399 = extract<15:8>(v3623)
  t400 = (v3533 & 0x7fffff)
  t401 = (v3638 - v3289)
  t402 = (extract<31:0>(v3330) + zext<?>(v3648))
  t403 = (0x7fffff & v3654)
  t404 = (v3663 - v3340)
  t405 = (extract<31:0>(v3393) + zext<?>(v3687))
  t406 = extract<63:56>(v4390)
  t407 = extract<55:48>(v4390)
  t408 = extract<47:40>(v4390)
  t409 = extract<39:32>(v4390)
  t410 = extract<31:24>(v4390)
  t411 = extract<23:16>(v4390)
  t412 = extract<15:8>(v4390)
  t413 = extract<63:56>(v4842)
  t414 = extract<55:48>(v4842)
  t415 = extract<47:40>(v4842)
  t416 = extract<39:32>(v4842)
  t417 = extract<31:24>(v4842)
  t418 = extract<23:16>(v4842)
  t419 = extract<15:8>(v4842)
  t420 = extract<31:0>(v5143)
  t421 = extract<31:0>(v5211)
  t422 = extract<31:0>(v5285)
  t423 = extract<31:0>(v5390)
  t424 = (v5438 - v5445)
  t425 = extract<31:0>(v5498)
  t426 = extract<63:56>(v5537)
  t427 = extract<55:48>(v5537)
  t428 = extract<47:40>(v5537)
  t429 = extract<39:32>(v5537)
  t430 = extract<31:24>(v5537)
  t431 = extract<23:16>(v5537)
  t432 = extract<15:8>(v5537)
  t433 = extract<63:56>(v5112)
  t434 = extract<55:48>(v5112)
  t435 = extract<47:40>(v5112)
  t436 = extract<39:32>(v5112)
  t437 = extract<31:24>(v5112)
  t438 = extract<23:16>(v5112)
  t439 = extract<15:8>(v5112)
  t440 = extract<63:56>(v6232)
  t441 = extract<55:48>(v6232)
  t442 = extract<47:40>(v6232)
  t443 = extract<39:32>(v6232)
  t444 = extract<31:24>(v6232)
  t445 = extract<23:16>(v6232)
  t446 = extract<15:8>(v6232)
  t447 = extract<63:56>(v6269)
  t448 = extract<55:48>(v6269)
  t449 = extract<47:40>(v6269)
  t450 = extract<39:32>(v6269)
  t451 = extract<63:56>(v6649)
  t452 = extract<55:48>(v6649)
  t453 = extract<47:40>(v6649)
  t454 = extract<39:32>(v6649)
  t455 = extract<31:24>(v6649)
  t456 = extract<23:16>(v6649)
  t457 = extract<15:8>(v6649)
  t458 = extract<31:0>(v6670)
  t459 = (v6680 & 0x7fffffff)
  t460 = extract<31:0>(v6743)
  t461 = -(v6706)
  t462 = (v6750 + extract<31:0>(v6776))
  t463 = (v6795 & 0x7fffffff)
  t464 = (v6795 - v6753)
  t465 = (v6814 - extract<31:0>(v6793))
  t466 = (0x7fffffff & v6823)
  t467 = -(v6806)
  t468 = (extract<31:0>(v6743) + extract<31:0>(v6776))
  t469 = (v6912 & 0x7fffffff)
  t470 = (v6832 - v6806)
  t471 = extract<63:56>(v6954)
  t472 = extract<55:48>(v6954)
  t473 = extract<47:40>(v6954)
  t474 = extract<39:32>(v6954)
  t475 = extract<31:24>(v6954)
  t476 = extract<23:16>(v6954)
  t477 = extract<15:8>(v6954)
  t478 = extract<63:56>(v6463)
  t479 = extract<55:48>(v6463)
  t480 = extract<47:40>(v6463)
  t481 = extract<39:32>(v6463)
  t482 = extract<31:24>(v6463)
  t483 = extract<23:16>(v6463)
  t484 = extract<15:8>(v6463)
  t485 = extract<63:56>(v6625)
  t486 = extract<55:48>(v6625)
  t487 = extract<47:40>(v6625)
  t488 = extract<39:32>(v6625)
  t489 = extract<31:24>(v6625)
  t490 = extract<23:16>(v6625)
  t491 = extract<15:8>(v6625)
  t492 = extract<63:56>(v6991)
  t493 = extract<55:48>(v6991)
  t494 = extract<47:40>(v6991)
  t495 = extract<39:32>(v6991)
  t496 = extract<31:24>(v6991)
  t497 = extract<23:16>(v6991)
  t498 = extract<15:8>(v6991)
  t499 = (v6753 + extract<31:0>(v6793))
  t500 = -(v7004)
  t501 = (v7013 & 0x7fffffff)
  t502 = ((extract<7:0>(v6863) + (((((~(v6770) & ~(v6774)) == 1) ? 0x1 : 0x0) & ((v6926 == 1) ? 0x1 : 0x0)) | (((~(v6885) & ~(v6889)) == 1) ? 0x1 : 0x0))) - ((((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)) | (((~(v6946) & ~(v6950)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6863)))
  t503 = zext<?>(v7086)
  t504 = extract<63:56>(v7187)
  t505 = extract<55:48>(v7187)
  t506 = extract<47:40>(v7187)
  t507 = extract<39:32>(v7187)
  t508 = extract<31:24>(v7187)
  t509 = extract<23:16>(v7187)
  t510 = extract<15:8>(v7187)
  t511 = extract<63:56>(v7234)
  t512 = extract<55:48>(v7234)
  t513 = extract<47:40>(v7234)
  t514 = extract<39:32>(v7234)
  t515 = extract<31:24>(v7234)
  t516 = extract<23:16>(v7234)
  t517 = extract<15:8>(v7234)
  t518 = extract<63:56>(v7267)
  t519 = extract<55:48>(v7267)
  t520 = extract<47:40>(v7267)
  t521 = extract<39:32>(v7267)
  t522 = extract<31:24>(v7267)
  t523 = extract<23:16>(v7267)
  t524 = extract<15:8>(v7267)
  t525 = extract<63:56>(v7567)
  t526 = extract<55:48>(v7567)
  t527 = extract<47:40>(v7567)
  t528 = extract<39:32>(v7567)
  t529 = extract<31:24>(v7567)
  t530 = extract<23:16>(v7567)
  t531 = extract<15:8>(v7567)
  t532 = extract<63:56>(v7713)
  t533 = extract<55:48>(v7713)
  t534 = extract<47:40>(v7713)
  t535 = extract<39:32>(v7713)
  t536 = extract<31:24>(v7713)
  t537 = extract<23:16>(v7713)
  t538 = extract<15:8>(v7713)
  t539 = extract<63:56>(v8069)
  t540 = extract<55:48>(v8069)
  t541 = extract<47:40>(v8069)
  t542 = extract<39:32>(v8069)
  t543 = extract<31:24>(v8069)
  t544 = extract<23:16>(v8069)
  t545 = extract<15:8>(v8069)
  t546 = extract<63:56>(v8077)
  t547 = extract<55:48>(v8077)
  t548 = extract<47:40>(v8077)
  t549 = extract<39:32>(v8077)
  t550 = extract<31:24>(v8077)
  t551 = extract<23:16>(v8077)
  t552 = extract<15:8>(v8077)
  t553 = extract<63:56>(v8109)
  t554 = extract<55:48>(v8109)
  t555 = extract<47:40>(v8109)
  t556 = extract<39:32>(v8109)
  t557 = extract<31:24>(v8109)
  t558 = extract<23:16>(v8109)
  t559 = extract<15:8>(v8109)
  t560 = extract<63:56>(v8107)
  t561 = extract<55:48>(v8107)
  t562 = extract<47:40>(v8107)
  t563 = extract<39:32>(v8107)
  t564 = extract<31:24>(v8107)
  t565 = extract<23:16>(v8107)
  t566 = extract<15:8>(v8107)
  t567 = extract<7:0>(v8255)
  t568 = (0x2 * extract<7:0>(v8255))
  t569 = (0x3 * extract<7:0>(v8255))
  t570 = (0x4 * extract<7:0>(v8255))
  t571 = (0x5 * extract<7:0>(v8255))
  t572 = (0x6 * extract<7:0>(v8255))
  t573 = (0x7 * extract<7:0>(v8255))
  t574 = (0x8 * extract<7:0>(v8255))
  t575 = (0x9 * extract<7:0>(v8255))
  t576 = (0xa * extract<7:0>(v8255))
  t577 = (0xb * extract<7:0>(v8255))
  t578 = (0xc * extract<7:0>(v8255))
  t579 = (0xd * extract<7:0>(v8255))
  t580 = (0xe * extract<7:0>(v8255))
  t581 = (0xf * extract<7:0>(v8255))
  t582 = (0x10 * extract<7:0>(v8255))
  t583 = (0x11 * extract<7:0>(v8255))
  t584 = (0x12 * extract<7:0>(v8255))
  t585 = (0x13 * extract<7:0>(v8255))
  t586 = (0x14 * extract<7:0>(v8255))
  t587 = (0x15 * extract<7:0>(v8255))
  t588 = (0x16 * extract<7:0>(v8255))
  t589 = (0x17 * extract<7:0>(v8255))
  t590 = (0x18 * extract<7:0>(v8255))
  t591 = (0x19 * extract<7:0>(v8255))
  t592 = (0x1a * extract<7:0>(v8255))
  t593 = (0x1b * extract<7:0>(v8255))
  t594 = (0x1c * extract<7:0>(v8255))
  t595 = (0x1d * extract<7:0>(v8255))
  t596 = (0x1e * extract<7:0>(v8255))
  t597 = (0x1f * extract<7:0>(v8255))
  t598 = (0x20 * extract<7:0>(v8255))
  t599 = (0x21 * extract<7:0>(v8255))
  t600 = (0x22 * extract<7:0>(v8255))
  t601 = (0x23 * extract<7:0>(v8255))
  t602 = (0x24 * extract<7:0>(v8255))
  t603 = (0x25 * extract<7:0>(v8255))
  t604 = (0x26 * extract<7:0>(v8255))
  t605 = (0x27 * extract<7:0>(v8255))
  t606 = (0x28 * extract<7:0>(v8255))
  t607 = (0x29 * extract<7:0>(v8255))
  t608 = (0x2a * extract<7:0>(v8255))
  t609 = (0x2b * extract<7:0>(v8255))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401329d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ba55c4: mov rbp, rsp
    rbp = v2770;

    // 0x142ba55ce: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142ba55da: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142ba55e9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142ba55fe: shr eax, 0x1f
    rax = t1;

    // 0x142ba5601: mov rdx, rax
    rdx = v2830;

    // 0x142ba560b: mov rax, rsi
    rax = v2839;

    // 0x142ba560e: mov r14, rsi
    r14 = v2839;

    // 0x142ba5628: imul rax, rdx
    rax = t2;

    // 0x142ba562c: mov r8, rdx
    r8 = v2837;

    // 0x142ba5672: sub rcx, rax
    rcx = t3;

    // 0x142ba5679: mov r11, rdi
    r11 = v2916;

    // 0x142ba567c: add rax, rdx
    rax = t4;

    // 0x142ba5687: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x142ba5692: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142ba569b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142ba56ad: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142ba56b9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142ba56c5: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142ba56cd: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142ba56dc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142ba56e4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142ba56f3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142ba5702: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142ba570e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142ba5716: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142ba5754: imul rcx, r8
    rcx = t5;

    // 0x142ba575b: mov rsi, r13
    rsi = v2937;

    // 0x142ba5761: sub rax, rcx
    rax = t6;

    // 0x142ba5767: add rdi, rcx
    rdi = t7;

    // 0x142ba576a: mov rdx, r11
    rdx = v2982;

    // 0x142ba5775: add rdi, rax
    rdi = v3251;

    // 0x142ba577e: mov eax, r10d
    rax = t8;

    // 0x142ba5781: and eax, r15d
    rax = t9;

    // 0x142ba5793: lea r12d, [r10 + rax]
    r12 = t10;

    // 0x142ba5797: and r12d, r15d
    r12 = t11;

    // 0x142ba579a: mov r13, r10
    r13 = v3143;

    // 0x142ba579d: shr r13, 0x17
    r13 = t12;

    // 0x142ba57a1: mov ecx, r13d
    rcx = t13;

    // 0x142ba57a4: and ecx, r15d
    rcx = t14;

    // 0x142ba57af: setb cl
    rcx = t15;

    // 0x142ba57b2: lea eax, [rcx + r13]
    rax = t16;

    // 0x142ba57b6: mov r11, rax
    r11 = v3373;

    // 0x142ba57b9: shl r11, 0x17
    r11 = t17;

    // 0x142ba57bd: or r12, r11
    r12 = t18;

    // 0x142ba57c0: mov r14, r10
    r14 = v3143;

    // 0x142ba57c3: shr r14, 0x2e
    r14 = t19;

    // 0x142ba57cf: sete r11b
    r11 = t20;

    // 0x142ba57d3: and r11d, ecx
    r11 = t21;

    // 0x142ba57d6: add r11d, r14d
    r11 = t22;

    // 0x142ba57d9: shl r11, 0x2e
    r11 = t23;

    // 0x142ba57e7: and r12, rax
    r12 = t24;

    // 0x142ba57ea: sub r12, rsi
    r12 = t25;

    // 0x142ba57ed: add r12, r11
    r12 = t26;

    // 0x142ba5813: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x142ba581d: sub r11, r12
    r11 = v3507;

    // 0x142ba582d: add r10d, 0x418
    r10 = t27;

    // 0x142ba583c: mov rax, qword ptr [rbp - 0x50]
    rax = v3074;

    // 0x142ba5840: mov r8, r9
    r8 = v3102;

    // 0x142ba5843: sub rax, r9
    rax = v3557;

    // 0x142ba584a: add rax, r9
    rax = v3102;

    // 0x142ba585a: mov r9, rbx
    r9 = v2818;

    // 0x142ba586e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3182;

    // 0x142ba5875: imul rdx, qword ptr [rbp - 0x58]
    rdx = t28;

    // 0x142ba587e: and r10d, r15d
    r10 = t29;

    // 0x142ba5885: adc r13d, 0
    r13 = t30;

    // 0x142ba5889: and r15d, r13d
    r15 = t31;

    // 0x142ba588c: shl r13, 0x17
    r13 = t32;

    // 0x142ba5890: or r10, r13
    r10 = t33;

    // 0x142ba58b3: lea rdx, [r12 + rdx]
    rdx = v3708;

    // 0x142ba58b7: adc r14d, 0
    r14 = t34;

    // 0x142ba58c9: and r10, rax
    r10 = t35;

    // 0x142ba58d6: mov rsi, r8
    rsi = v3559;

    // 0x142ba58d9: xor rsi, rax
    rsi = v3741;

    // 0x142ba58e0: mov rdx, rsi
    rdx = v3752;

    // 0x142ba58f0: mov r13, rsi
    r13 = v3752;

    // 0x142ba58fe: shl r14, 0x2e
    r14 = t36;

    // 0x142ba5902: or r10, r14
    r10 = t37;

    // 0x142ba5916: mov rsi, r8
    rsi = v3559;

    // 0x142ba5919: xor rsi, rax
    rsi = v3827;

    // 0x142ba5920: mov rdx, rsi
    rdx = v3838;

    // 0x142ba5927: mov rdi, rsi
    rdi = v3838;

    // 0x142ba5956: mov rdi, r8
    rdi = v3559;

    // 0x142ba5959: mov r9, r8
    r9 = v3559;

    // 0x142ba5963: xor rdi, rax
    rdi = v3898;

    // 0x142ba596a: mov rdx, rdi
    rdx = v3922;

    // 0x142ba5971: mov r14, rdi
    r14 = v3922;

    // 0x142ba59a1: sub r8, r10
    r8 = t38;

    // 0x142ba59b6: mov rdi, r9
    rdi = v3902;

    // 0x142ba59b9: xor rdi, rsi
    rdi = v4012;

    // 0x142ba59c0: mov rdx, rdi
    rdx = v4023;

    // 0x142ba59c7: mov r14, rdi
    r14 = v4023;

    // 0x142ba59f9: mov rdx, r8
    rdx = v3988;

    // 0x142ba5a04: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3087;

    // 0x142ba5a0e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3623;

    // 0x142ba5a12: sub rbx, rcx
    rbx = t39;

    // 0x142ba5a15: add r10, rbx
    r10 = t40;

    // 0x142ba5a18: add r10, rdx
    r10 = v4132;

    // 0x142ba5a1e: add r11, rcx
    r11 = t41;

    // 0x142ba5a21: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2982;

    // 0x142ba5a29: add rbx, qword ptr [rbp - 0xb0]
    rbx = t42;

    // 0x142ba5a30: sub rbx, r10
    rbx = v4170;

    // 0x142ba5a33: add r11, r10
    r11 = v4156;

    // 0x142ba5a36: mov r8, qword ptr [rbp - 0x28]
    r8 = v3486;

    // 0x142ba5a3e: add r11, rbx
    r11 = v4186;

    // 0x142ba5a60: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2818;

    // 0x142ba5a67: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2845;

    // 0x142ba5a6b: mov rcx, rdx
    rcx = v4234;

    // 0x142ba5a8e: mov r9, rdx
    r9 = v4265;

    // 0x142ba5a9e: mov r12, qword ptr [rbp - 0x58]
    r12 = v2837;

    // 0x142ba5aa2: imul rdi, r12
    rdi = t43;

    // 0x142ba5aa6: add rdi, rax
    rdi = t44;

    // 0x142ba5aa9: sub rcx, rdi
    rcx = t45;

    // 0x142ba5ab6: add rax, rcx
    rax = t46;

    // 0x142ba5abd: add rax, rdx
    rax = v4309;

    // 0x142ba5ad1: sub rcx, rdi
    rcx = t47;

    // 0x142ba5ad4: sub rcx, rax
    rcx = v4342;

    // 0x142ba5ae1: add rdx, rcx
    rdx = t48;

    // 0x142ba5ae4: add rdi, qword ptr [rbp - 0x30]
    rdi = t49;

    // 0x142ba5ae8: add rdi, rax
    rdi = v4368;

    // 0x142ba5aeb: mov r9, r8
    r9 = v4194;

    // 0x142ba5af2: add rdi, rdx
    rdi = v4376;

    // 0x142ba5b06: mov r8, rbx
    r8 = v4225;

    // 0x142ba5b30: mov rcx, r11
    rcx = v4210;

    // 0x142ba5b36: sub rcx, rdx
    rcx = v4461;

    // 0x142ba5b46: add rax, rdx
    rax = v4451;

    // 0x142ba5b5a: add rcx, rsi
    rcx = v4497;

    // 0x142ba5b6e: mov r11, qword ptr [rbp - 0x98]
    r11 = v3559;

    // 0x142ba5b75: mov rax, r11
    rax = v4530;

    // 0x142ba5b78: xor rax, rdi
    rax = v4528;

    // 0x142ba5b7f: mov rsi, rax
    rsi = v4541;

    // 0x142ba5b8f: mov r10, rax
    r10 = v4541;

    // 0x142ba5ba9: mov r9, r11
    r9 = v4530;

    // 0x142ba5bac: mov rbx, r11
    rbx = v4530;

    // 0x142ba5baf: xor r9, r8
    r9 = v4598;

    // 0x142ba5bb6: mov rsi, r9
    rsi = v4611;

    // 0x142ba5bbd: mov rax, r9
    rax = v4611;

    // 0x142ba5be8: mov rdi, r12
    rdi = v4285;

    // 0x142ba5beb: imul r15, r12
    r15 = t50;

    // 0x142ba5bfc: xor r11, r9
    r11 = v4678;

    // 0x142ba5c03: mov rsi, r11
    rsi = v4687;

    // 0x142ba5c0a: mov r8, r11
    r8 = v4687;

    // 0x142ba5c21: add rcx, r15
    rcx = t51;

    // 0x142ba5c24: add rcx, rax
    rcx = t52;

    // 0x142ba5c27: mov r12, rcx
    r12 = v4730;

    // 0x142ba5c3e: mov r9, rbx
    r9 = v4602;

    // 0x142ba5c41: mov r14, rbx
    r14 = v4602;

    // 0x142ba5c44: xor r9, rax
    r9 = v4758;

    // 0x142ba5c4b: mov rsi, r9
    rsi = v4771;

    // 0x142ba5c52: mov r11, r9
    r11 = v4771;

    // 0x142ba5c5c: shr r11, cl
    r11 = v4788;

    // 0x142ba5c8d: imul rdi, rsi
    rdi = t53;

    // 0x142ba5ca7: mov r8, r14
    r8 = v4762;

    // 0x142ba5caa: xor r8, rax
    r8 = v4873;

    // 0x142ba5cb1: mov rsi, r8
    rsi = v4884;

    // 0x142ba5cb8: mov r11, r8
    r11 = v4884;

    // 0x142ba5cec: mov rsi, r14
    rsi = v4762;

    // 0x142ba5cef: xor rsi, rax
    rsi = v4954;

    // 0x142ba5cf6: mov rdx, rsi
    rdx = v4965;

    // 0x142ba5cfd: mov r8, rsi
    r8 = v4965;

    // 0x142ba5d26: mov rcx, r12
    rcx = v4738;

    // 0x142ba5d34: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x142ba5d3b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2982;

    // 0x142ba5d46: sub r15, rcx
    r15 = v4667;

    // 0x142ba5d53: add rcx, r15
    rcx = t54;

    // 0x142ba5d5a: lea rax, [r15 + r8]
    rax = t55;

    // 0x142ba5d5e: mov r13, r15
    r13 = v5088;

    // 0x142ba5d61: sub rax, rcx
    rax = v5110;

    // 0x142ba5d64: mov r11, rcx
    r11 = v5106;

    // 0x142ba5d71: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3061;

    // 0x142ba5d78: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5d7b: xor rbx, r8
    rbx = t56;

    // 0x142ba5d7e: imul rbx, r8
    rbx = t57;

    // 0x142ba5d82: mov rdx, rbx
    rdx = v5137;

    // 0x142ba5d85: shr rdx, 0x3c
    rdx = t58;

    // 0x142ba5d89: mov rsi, rbx
    rsi = v5137;

    // 0x142ba5d8f: shr rsi, cl
    rsi = t59;

    // 0x142ba5d92: mov ecx, edx
    rcx = t60;

    // 0x142ba5d94: shr rsi, cl
    rsi = t61;

    // 0x142ba5da1: add rcx, rax
    rcx = t62;

    // 0x142ba5da4: mov r15, rcx
    r15 = v5173;

    // 0x142ba5da7: xor rsi, rbx
    rsi = t63;

    // 0x142ba5daa: imul rsi, r8
    rsi = t64;

    // 0x142ba5db8: mov r8, rdi
    r8 = v5126;

    // 0x142ba5dbb: xor r8, rax
    r8 = t65;

    // 0x142ba5dbe: imul r8, rax
    r8 = t66;

    // 0x142ba5dc2: mov rdx, r8
    rdx = v5205;

    // 0x142ba5dc5: shr rdx, 0x3c
    rdx = t67;

    // 0x142ba5dc9: mov rbx, r8
    rbx = v5205;

    // 0x142ba5dd2: shr rbx, cl
    rbx = t68;

    // 0x142ba5dd5: mov ecx, edx
    rcx = t69;

    // 0x142ba5dd7: shr rbx, cl
    rbx = t70;

    // 0x142ba5dda: xor rbx, r8
    rbx = t71;

    // 0x142ba5ddd: imul rbx, rax
    rbx = t72;

    // 0x142ba5de1: xor rbx, rsi
    rbx = t73;

    // 0x142ba5dee: xor rax, rbx
    rax = t74;

    // 0x142ba5dfb: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5dfe: xor rbx, r8
    rbx = t75;

    // 0x142ba5e01: imul rbx, r8
    rbx = t76;

    // 0x142ba5e05: mov rdx, rbx
    rdx = v5279;

    // 0x142ba5e08: shr rdx, 0x3c
    rdx = t77;

    // 0x142ba5e0c: mov r14, rbx
    r14 = v5279;

    // 0x142ba5e12: shr r14, cl
    r14 = t78;

    // 0x142ba5e15: mov ecx, edx
    rcx = t79;

    // 0x142ba5e17: shr r14, cl
    r14 = t80;

    // 0x142ba5e1a: xor r14, rbx
    r14 = t81;

    // 0x142ba5e1d: imul r14, r8
    r14 = t82;

    // 0x142ba5e21: xor r14, rsi
    r14 = t83;

    // 0x142ba5e2e: xor rcx, r14
    rcx = t84;

    // 0x142ba5e31: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4088;

    // 0x142ba5e40: or rcx, rax
    rcx = t85;

    // 0x142ba5e43: sete al
    rax = t86;

    // 0x142ba5e50: mov rbx, rdi
    rbx = v5126;

    // 0x142ba5e53: xor rbx, r8
    rbx = t87;

    // 0x142ba5e56: imul rbx, r8
    rbx = t88;

    // 0x142ba5e5a: mov rdx, rbx
    rdx = v5384;

    // 0x142ba5e5d: shr rdx, 0x3c
    rdx = t89;

    // 0x142ba5e61: mov r14, rbx
    r14 = v5384;

    // 0x142ba5e67: shr r14, cl
    r14 = t90;

    // 0x142ba5e6a: mov ecx, edx
    rcx = t91;

    // 0x142ba5e6c: shr r14, cl
    r14 = t92;

    // 0x142ba5e6f: xor r14, rbx
    r14 = t93;

    // 0x142ba5e72: imul r14, r8
    r14 = t94;

    // 0x142ba5e76: mov rcx, r10
    rcx = v5068;

    // 0x142ba5e7b: xor r14, rsi
    r14 = t95;

    // 0x142ba5e90: sete dl
    rdx = t96;

    // 0x142ba5e98: mov r10, rdx
    r10 = v5461;

    // 0x142ba5ea9: mov r8, rdi
    r8 = v5126;

    // 0x142ba5eac: xor r8, rax
    r8 = t97;

    // 0x142ba5eaf: imul r8, rax
    r8 = t98;

    // 0x142ba5eb3: mov rdx, r8
    rdx = v5492;

    // 0x142ba5eb6: shr rdx, 0x3c
    rdx = t99;

    // 0x142ba5eba: mov rdi, r8
    rdi = v5492;

    // 0x142ba5ec0: shr rdi, cl
    rdi = t100;

    // 0x142ba5ec3: mov ecx, edx
    rcx = t101;

    // 0x142ba5ec5: shr rdi, cl
    rdi = t102;

    // 0x142ba5ec8: xor rdi, r8
    rdi = t103;

    // 0x142ba5ecb: imul rdi, rax
    rdi = t104;

    // 0x142ba5ecf: xor rdi, rsi
    rdi = t105;

    // 0x142ba5ee0: lea rax, [rdi + r13]
    rax = t106;

    // 0x142ba5eeb: sub rax, r11
    rax = v5566;

    // 0x142ba5ef5: sub rax, r15
    rax = v5579;

    // 0x142ba5f02: add rbx, rax
    rbx = t107;

    // 0x142ba5f14: mov r15, r13
    r15 = v5112;

    // 0x142ba5f17: sub r15, rax
    r15 = v5633;

    // 0x142ba5f1a: sub r15, rbx
    r15 = v5635;

    // 0x142ba5f27: mov rax, qword ptr [rbp - 0x88]
    rax = v4210;

    // 0x142ba5f2e: mov r8, rax
    r8 = v5653;

    // 0x142ba5f31: xor r8, rdi
    r8 = v5651;

    // 0x142ba5f38: mov rsi, r8
    rsi = v5664;

    // 0x142ba5f42: mov r11, r9
    r11 = v5064;

    // 0x142ba5f4b: mov r13, r8
    r13 = v5664;

    // 0x142ba5f50: shr r13, cl
    r13 = v5696;

    // 0x142ba5f62: add r14, r15
    r14 = t108;

    // 0x142ba5f6f: mov rsi, rax
    rsi = v5653;

    // 0x142ba5f72: mov r9, rax
    r9 = v5653;

    // 0x142ba5f75: xor rsi, r12
    rsi = v5726;

    // 0x142ba5f7c: mov rax, rsi
    rax = v5739;

    // 0x142ba5f83: mov r15, rsi
    r15 = v5739;

    // 0x142ba5f88: shr r15, cl
    r15 = v5752;

    // 0x142ba5fab: mov rdi, r9
    rdi = v5730;

    // 0x142ba5fae: xor rdi, rax
    rdi = v5801;

    // 0x142ba5fb5: mov rsi, rdi
    rsi = v5812;

    // 0x142ba5fbc: mov r8, rdi
    r8 = v5812;

    // 0x142ba5fc1: shr r8, cl
    r8 = v5825;

    // 0x142ba5fed: mov r10, qword ptr [rbp - 0x28]
    r10 = v3486;

    // 0x142ba6014: mov r13, r9
    r13 = v5730;

    // 0x142ba6017: mov rdi, r9
    rdi = v5730;

    // 0x142ba601a: xor rdi, rax
    rdi = v5918;

    // 0x142ba6021: mov rsi, rdi
    rsi = v5931;

    // 0x142ba6028: mov r8, rdi
    r8 = v5931;

    // 0x142ba602d: shr r8, cl
    r8 = v5944;

    // 0x142ba6060: mov rdi, r9
    rdi = v5730;

    // 0x142ba6063: xor rdi, rax
    rdi = v6008;

    // 0x142ba606a: mov rsi, rdi
    rsi = v6019;

    // 0x142ba6071: mov r8, rdi
    r8 = v6019;

    // 0x142ba6076: shr r8, cl
    r8 = v6032;

    // 0x142ba608f: add r8, qword ptr [rbp - 0xc8]
    r8 = t109;

    // 0x142ba6096: sub r8, qword ptr [rbp - 0xd0]
    r8 = v6079;

    // 0x142ba609d: sub r8, qword ptr [rbp - 0xd8]
    r8 = v6087;

    // 0x142ba60a4: sub r8, rbx
    r8 = v6095;

    // 0x142ba60a7: sub r8, r14
    r8 = v6103;

    // 0x142ba60b4: add rax, r8
    rax = t110;

    // 0x142ba60b7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4842;

    // 0x142ba60bb: add rcx, qword ptr [rbp - 0xc0]
    rcx = t111;

    // 0x142ba60c2: add rcx, qword ptr [rbp - 0xe8]
    rcx = v6131;

    // 0x142ba60c9: add rcx, qword ptr [rbp - 0xe0]
    rcx = v6139;

    // 0x142ba60d0: add rcx, rbx
    rcx = v6147;

    // 0x142ba60d3: add rcx, r14
    rcx = v6155;

    // 0x142ba60d6: mov rdx, rcx
    rdx = v6163;

    // 0x142ba60e3: add rcx, rdx
    rcx = t112;

    // 0x142ba60e6: mov r8, rcx
    r8 = v6175;

    // 0x142ba60ed: mov r12, r10
    r12 = v6054;

    // 0x142ba60f4: mov rdi, r11
    rdi = v5679;

    // 0x142ba60ff: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3695;

    // 0x142ba6106: mov rdx, rsi
    rdx = v6221;

    // 0x142ba610c: add r8, rax
    r8 = v6183;

    // 0x142ba611d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3022;

    // 0x142ba6121: imul r9, r10
    r9 = t113;

    // 0x142ba6125: sub r10, rdx
    r10 = v6253;

    // 0x142ba6128: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5000;

    // 0x142ba612c: or rcx, qword ptr [rbp - 0x58]
    rcx = v2837;

    // 0x142ba6130: mov rax, rcx
    rax = v6269;

    // 0x142ba6133: mov r8, rcx
    r8 = v6269;

    // 0x142ba613a: imul rax, r10
    rax = t114;

    // 0x142ba613e: add rdx, rax
    rdx = v6291;

    // 0x142ba6141: mov r11, r13
    r11 = v5920;

    // 0x142ba6144: sub r11, rdx
    r11 = t115;

    // 0x142ba6147: mov r14, qword ptr [rbp - 0x48]
    r14 = v5070;

    // 0x142ba614f: add rax, r11
    rax = v6291;

    // 0x142ba6152: sub r10, rax
    r10 = t116;

    // 0x142ba6155: sub r9, rdx
    r9 = t117;

    // 0x142ba6158: sub r9, r11
    r9 = v6335;

    // 0x142ba615b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5342;

    // 0x142ba6163: sub r10, r9
    r10 = v6327;

    // 0x142ba6166: mov r15, qword ptr [rbp - 0x80]
    r15 = v5461;

    // 0x142ba617b: mov r13, rdi
    r13 = v6202;

    // 0x142ba617e: sub rax, rdx
    rax = t118;

    // 0x142ba6181: sub rax, r11
    rax = v6382;

    // 0x142ba6184: sub rax, r9
    rax = v6390;

    // 0x142ba6187: sub rax, r10
    rax = v6398;

    // 0x142ba6194: add rcx, rax
    rcx = t119;

    // 0x142ba6197: add r11, rdx
    r11 = v6295;

    // 0x142ba619a: add r11, r9
    r11 = v6424;

    // 0x142ba619d: add r11, r10
    r11 = v6432;

    // 0x142ba61a0: mov rax, r12
    rax = v6189;

    // 0x142ba61a3: or rax, qword ptr [rbp - 0x10]
    rax = v5892;

    // 0x142ba61ab: mov r9, rax
    r9 = v6450;

    // 0x142ba61ae: add r11, rcx
    r11 = v6440;

    // 0x142ba61b1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3035;

    // 0x142ba61b5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3048;

    // 0x142ba61b9: sub rdi, rdx
    rdi = t120;

    // 0x142ba61bc: mov rax, r8
    rax = v6278;

    // 0x142ba61bf: imul rax, rdi
    rax = t121;

    // 0x142ba61d0: add rdx, rax
    rdx = t122;

    // 0x142ba61d3: sub rcx, rdx
    rcx = t123;

    // 0x142ba61d6: mov r8, rdx
    r8 = v6498;

    // 0x142ba61e3: add rdx, rcx
    rdx = t124;

    // 0x142ba61ea: add rax, rdx
    rax = v6485;

    // 0x142ba61ed: sub rdi, rax
    rdi = t125;

    // 0x142ba61f0: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x142ba61f7: sub rax, r8
    rax = t126;

    // 0x142ba61fa: sub rax, rdx
    rax = v6548;

    // 0x142ba61fd: add rdx, r8
    rdx = v6514;

    // 0x142ba6200: or r15, rbx
    r15 = v6351;

    // 0x142ba620b: sub rax, rdi
    rax = v6556;

    // 0x142ba620e: add rdx, rdi
    rdx = v6564;

    // 0x142ba6219: add rdx, rax
    rdx = v6602;

    // 0x142ba621c: mov rax, qword ptr [rbp - 0x78]
    rax = v3130;

    // 0x142ba6220: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3074;

    // 0x142ba6224: sub rax, rcx
    rax = t127;

    // 0x142ba622b: add rax, rcx
    rax = v6635;

    // 0x142ba6234: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3104;

    // 0x142ba623b: or eax, ecx
    rax = t128;

    // 0x142ba623d: lea r9d, [rsi + rcx]
    r9 = t129;

    // 0x142ba6241: mov r14, rcx
    r14 = v6670;

    // 0x142ba6244: mov ecx, r9d
    rcx = t129;

    // 0x142ba6255: and ecx, r12d
    rcx = t130;

    // 0x142ba625b: mov rbx, rsi
    rbx = v6221;

    // 0x142ba6268: mov rax, r14
    rax = v6683;

    // 0x142ba626b: mov r13, r14
    r13 = v6683;

    // 0x142ba626e: shr rax, 0x1f
    rax = t131;

    // 0x142ba6272: lea r8d, [rbx + rax]
    r8 = t132;

    // 0x142ba6276: or ebx, eax
    rbx = t133;

    // 0x142ba627d: seta r14b
    r14 = t134;

    // 0x142ba6287: seta r15b
    r15 = t135;

    // 0x142ba628b: add r8d, r14d
    r8 = t136;

    // 0x142ba628e: mov ecx, r8d
    rcx = t136;

    // 0x142ba6291: and ecx, r12d
    rcx = t137;

    // 0x142ba6294: sub r8d, ebx
    r8 = t138;

    // 0x142ba6297: sub r8d, r15d
    r8 = t139;

    // 0x142ba629a: and r12d, r8d
    r12 = t140;

    // 0x142ba629d: shl r8, 0x1f
    r8 = t141;

    // 0x142ba62a1: or r9, r8
    r9 = v6840;

    // 0x142ba62a8: mov rdi, r13
    rdi = v6741;

    // 0x142ba62ab: shr rdi, 0x3e
    rdi = t142;

    // 0x142ba62b2: or r8b, dil
    r8 = t143;

    // 0x142ba62ca: mov r13, qword ptr [rbp - 0x108]
    r13 = v4390;

    // 0x142ba62d1: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4509;

    // 0x142ba62dc: add eax, r14d
    rax = t144;

    // 0x142ba62e4: sete al
    rax = t145;

    // 0x142ba62e7: and r14b, al
    r14 = t146;

    // 0x142ba62ea: or r14b, byte ptr [rbp - 0x68]
    r14 = t147;

    // 0x142ba62f1: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x142ba62f8: mov rax, qword ptr [rbp - 0x28]
    rax = v6232;

    // 0x142ba630a: seta al
    rax = t148;

    // 0x142ba630d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6649;

    // 0x142ba6319: add ebx, r15d
    rbx = t149;

    // 0x142ba631c: neg ebx
    rbx = t150;

    // 0x142ba6324: sete cl
    rcx = t151;

    // 0x142ba6327: add sil, dil
    rsi = t143;

    // 0x142ba632a: add sil, r14b
    rsi = t152;

    // 0x142ba632d: and r15b, cl
    r15 = t153;

    // 0x142ba6330: or r15b, al
    r15 = t154;

    // 0x142ba6333: add r15b, byte ptr [rbp - 0x50]
    r15 = t155;

    // 0x142ba6337: sub sil, r15b
    rsi = t156;

    // 0x142ba6344: and rcx, r9
    rcx = t157;

    // 0x142ba6347: movzx eax, sil
    rax = t158;

    // 0x142ba634b: shl rax, 0x3e
    rax = t159;

    // 0x142ba634f: or rcx, rax
    rcx = t160;

    // 0x142ba6352: mov rax, qword ptr [rbp - 0x38]
    rax = v6269;

    // 0x142ba6356: mov r15, qword ptr [rbp - 0x48]
    r15 = v5070;

    // 0x142ba635a: or rax, r15
    rax = v7104;

    // 0x142ba635d: or rax, qword ptr [rbp - 0x40]
    rax = v7108;

    // 0x142ba6361: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3089;

    // 0x142ba6368: sub rdi, rcx
    rdi = t161;

    // 0x142ba636b: imul rdi, rax
    rdi = t162;

    // 0x142ba6379: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2818;

    // 0x142ba6380: sub rdx, rcx
    rdx = t163;

    // 0x142ba6383: sub rdx, rdi
    rdx = t164;

    // 0x142ba6390: add rsi, rdx
    rsi = t165;

    // 0x142ba6393: add rdi, rcx
    rdi = t166;

    // 0x142ba6396: mov r13, qword ptr [rbp - 0x60]
    r13 = v6461;

    // 0x142ba639e: add rsi, rdi
    rsi = v7173;

    // 0x142ba63a9: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2918;

    // 0x142ba63b0: add rdx, qword ptr [rbp - 0xb8]
    rdx = t167;

    // 0x142ba63b7: or rax, qword ptr [rbp - 0x10]
    rax = v7115;

    // 0x142ba63bb: or rax, qword ptr [rbp - 0x20]
    rax = v7216;

    // 0x142ba63bf: imul rdx, rax
    rdx = t168;

    // 0x142ba63c3: add rdx, qword ptr [rbp - 0x130]
    rdx = t169;

    // 0x142ba63d2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3104;

    // 0x142ba63d9: sub rdx, rcx
    rdx = t170;

    // 0x142ba63dc: imul rdx, rax
    rdx = t171;

    // 0x142ba63e0: add rdx, rcx
    rdx = t172;

    // 0x142ba63f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3117;

    // 0x142ba63ff: sub rdi, r9
    rdi = t173;

    // 0x142ba640c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3559;

    // 0x142ba6413: mov r8, r10
    r8 = v7307;

    // 0x142ba6416: xor r8, rax
    r8 = v7305;

    // 0x142ba641d: mov rdx, r8
    rdx = v7318;

    // 0x142ba6424: mov rsi, r8
    rsi = v7318;

    // 0x142ba6440: add r11, rdi
    r11 = t174;

    // 0x142ba6450: mov rcx, r10
    rcx = v7307;

    // 0x142ba6453: xor rcx, rdi
    rcx = v7370;

    // 0x142ba645a: mov rdx, rcx
    rdx = v7381;

    // 0x142ba6461: mov r8, rcx
    r8 = v7381;

    // 0x142ba6464: mov r10, rcx
    r10 = v7381;

    // 0x142ba6491: mov rsi, r9
    rsi = v7295;

    // 0x142ba6494: add rsi, r11
    rsi = v7451;

    // 0x142ba64a5: sub rdx, rsi
    rdx = t175;

    // 0x142ba64b2: add rax, rdx
    rax = t176;

    // 0x142ba64b5: mov r14, qword ptr [rbp - 0x18]
    r14 = v5342;

    // 0x142ba64bd: sub rcx, rsi
    rcx = t177;

    // 0x142ba64c0: sub rcx, rax
    rcx = v7491;

    // 0x142ba64cd: add rdx, rcx
    rdx = t178;

    // 0x142ba64d0: add rsi, rax
    rsi = v7453;

    // 0x142ba64d3: add rax, r11
    rax = v7447;

    // 0x142ba64d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v5461;

    // 0x142ba64de: add rsi, rdx
    rsi = v7517;

    // 0x142ba64e1: add rax, rdx
    rax = v7535;

    // 0x142ba64eb: add rax, rsi
    rax = v7539;

    // 0x142ba64f6: mov rax, qword ptr [rbp - 0x138]
    rax = v3145;

    // 0x142ba64fd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4210;

    // 0x142ba6504: sub rax, rcx
    rax = v7586;

    // 0x142ba6507: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6269;

    // 0x142ba650b: imul rsi, rax
    rsi = t179;

    // 0x142ba650f: add rcx, rsi
    rcx = v7600;

    // 0x142ba6512: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3061;

    // 0x142ba6519: sub rdx, rcx
    rdx = t180;

    // 0x142ba651c: mov rdi, rcx
    rdi = v7604;

    // 0x142ba6523: add rsi, rdx
    rsi = v7600;

    // 0x142ba6526: sub rax, rsi
    rax = t181;

    // 0x142ba652e: mov rsi, rax
    rsi = v7644;

    // 0x142ba653e: sub rax, rcx
    rax = t182;

    // 0x142ba6541: sub rax, rdx
    rax = v7659;

    // 0x142ba6544: sub rax, rsi
    rax = v7667;

    // 0x142ba6551: add rcx, rax
    rcx = t183;

    // 0x142ba6558: add rdx, rdi
    rdx = v7622;

    // 0x142ba655b: add rdx, rsi
    rdx = v7697;

    // 0x142ba655e: add rdx, rcx
    rdx = v7705;

    // 0x142ba657e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5537;

    // 0x142ba6585: sub rdx, rax
    rdx = v7746;

    // 0x142ba6592: add rcx, rdx
    rcx = t184;

    // 0x142ba6595: add rax, qword ptr [rbp - 0xc0]
    rax = v3009;

    // 0x142ba65ad: add rdx, rcx
    rdx = v7776;

    // 0x142ba65ca: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2837;

    // 0x142ba65ce: imul r8, rcx
    r8 = t185;

    // 0x142ba65dc: add rax, r8
    rax = t186;

    // 0x142ba65e4: sub r8, rax
    r8 = v7821;

    // 0x142ba65f1: add rdx, r8
    rdx = t187;

    // 0x142ba65f8: sub r8, rdx
    r8 = v7839;

    // 0x142ba6605: add rsi, r8
    rsi = t188;

    // 0x142ba6616: imul rcx, rdi
    rcx = t189;

    // 0x142ba661a: sub r8, rsi
    r8 = v7861;

    // 0x142ba661d: add rdi, r8
    rdi = t190;

    // 0x142ba6624: sub r8, rdi
    r8 = v7889;

    // 0x142ba6627: mov r9, rdi
    r9 = v7905;

    // 0x142ba6634: add rdi, r8
    rdi = t191;

    // 0x142ba663c: sub r8, rdi
    r8 = v7909;

    // 0x142ba663f: mov r10, r8
    r10 = v7933;

    // 0x142ba664c: add r8, r10
    r8 = t192;

    // 0x142ba6654: add rcx, qword ptr [rbp - 0xa0]
    rcx = t193;

    // 0x142ba665b: add rcx, rax
    rcx = v7957;

    // 0x142ba665e: add rcx, rdx
    rcx = v7965;

    // 0x142ba6661: add rcx, rsi
    rcx = v7973;

    // 0x142ba6664: add rcx, r9
    rcx = v7981;

    // 0x142ba6667: add rcx, rdi
    rcx = v7989;

    // 0x142ba666a: add rcx, r8
    rcx = v7997;

    // 0x142ba666d: add rcx, qword ptr [rbp - 0x28]
    rcx = t194;

    // 0x142ba667b: add rax, rcx
    rax = t195;

    // 0x142ba6685: pop rbp
    rbp = v2057;

    // 0x1403c569f: mov rsp, r12
    rsp = v6952;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6625;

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
    rsi = v6991;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7187;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7234;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7267;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7567;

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
    rdx = v7713;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8063;

    // 0x14014ff7b: mov rax, rcx
    rax = v8057;

    // 0x14014ff88: mov r10, rsi
    r10 = v8191;

    // 0x14014ff8b: imul r10, r8
    r10 = t196;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8199;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t197;

    // 0x14014ff96: mov rcx, r10
    rcx = v8199;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t198;

    // 0x14014ff9d: shr rbx, cl
    rbx = t199;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8113;

    // 0x14014ffa3: xor rbx, r10
    rbx = t200;

    // 0x14014ffa6: imul rbx, r8
    rbx = t201;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t202;

    // 0x14014ffad: shl rax, 0x30
    rax = t203;

    // 0x14014ffb1: or rax, r9
    rax = t204;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t205;

    // 0x14014ffc9: neg rcx
    rcx = t206;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t207;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t208;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t209;

    // 0x14014fff8: imul rdx, rbx
    rdx = t210;

    // 0x140150003: sub r9, rdx
    r9 = t211;

    // 0x140150006: mov rdx, rax
    rdx = v8255;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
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

    // 0x1403bac1e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401329e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401329f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ba55c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ba55d6: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142ba55e2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t296;
    *(uint8_t*)0x7fff001fed7e = t297;
    *(uint8_t*)0x7fff001fed7d = t298;
    *(uint8_t*)0x7fff001fed7c = t299;
    *(uint8_t*)0x7fff001fed7b = t300;
    *(uint8_t*)0x7fff001fed7a = t301;
    *(uint8_t*)0x7fff001fed79 = t302;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x142ba55fe: shr eax, 0x1f
    *(bytes<0>*)<sym> = t303;

    // 0x142ba5614: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2845;

    // 0x142ba562f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x142ba563f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x735be245f6b386c2;

    // 0x142ba5649: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0x80;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xe0;
    *(uint8_t*)0x7fff001fed09 = 0xf;
    *(uint64_t*)0x7fff001fed08 = v2918;

    // 0x142ba5667: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v2949;

    // 0x142ba568b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0x26;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xee;
    *(uint8_t*)0x7fff001fed71 = 0xe5;
    *(uint64_t*)0x7fff001fed70 = v3009;

    // 0x142ba5697: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x142ba56a0: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t318;
    *(uint8_t*)0x7fff001fedf6 = t319;
    *(uint8_t*)0x7fff001fedf5 = t320;
    *(uint8_t*)0x7fff001fedf4 = t321;
    *(uint8_t*)0x7fff001fedf3 = t322;
    *(uint8_t*)0x7fff001fedf2 = t323;
    *(uint8_t*)0x7fff001fedf1 = t324;
    *(uint64_t*)0x7fff001fedf0 = v3035;

    // 0x142ba56a9: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v3048;

    // 0x142ba56b2: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t325;
    *(uint8_t*)0x7fff001feda6 = t326;
    *(uint8_t*)0x7fff001feda5 = t327;
    *(uint8_t*)0x7fff001feda4 = t328;
    *(uint8_t*)0x7fff001feda3 = t329;
    *(uint8_t*)0x7fff001feda2 = t330;
    *(uint8_t*)0x7fff001feda1 = t331;
    *(uint64_t*)0x7fff001feda0 = v3061;

    // 0x142ba56c1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t332;
    *(uint8_t*)0x7fff001fede6 = t333;
    *(uint8_t*)0x7fff001fede5 = t334;
    *(uint8_t*)0x7fff001fede4 = t335;
    *(uint8_t*)0x7fff001fede3 = t336;
    *(uint8_t*)0x7fff001fede2 = t337;
    *(uint8_t*)0x7fff001fede1 = t338;
    *(uint64_t*)0x7fff001fede0 = v3074;

    // 0x142ba56d5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t339;
    *(uint8_t*)0x7fff001fed16 = t340;
    *(uint8_t*)0x7fff001fed15 = t341;
    *(uint8_t*)0x7fff001fed14 = t342;
    *(uint8_t*)0x7fff001fed13 = t343;
    *(uint8_t*)0x7fff001fed12 = t344;
    *(uint8_t*)0x7fff001fed11 = t345;
    *(uint64_t*)0x7fff001fed10 = v3089;

    // 0x142ba56ec: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t346;
    *(uint8_t*)0x7fff001fed8e = t347;
    *(uint8_t*)0x7fff001fed8d = t348;
    *(uint8_t*)0x7fff001fed8c = t349;
    *(uint8_t*)0x7fff001fed8b = t350;
    *(uint8_t*)0x7fff001fed8a = t351;
    *(uint8_t*)0x7fff001fed89 = t352;
    *(uint64_t*)0x7fff001fed88 = v3104;

    // 0x142ba56fb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v3117;

    // 0x142ba570a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t360;
    *(uint8_t*)0x7fff001fedbe = t361;
    *(uint8_t*)0x7fff001fedbd = t362;
    *(uint8_t*)0x7fff001fedbc = t363;
    *(uint8_t*)0x7fff001fedbb = t364;
    *(uint8_t*)0x7fff001fedba = t365;
    *(uint8_t*)0x7fff001fedb9 = t366;
    *(uint64_t*)0x7fff001fedb8 = v3130;

    // 0x142ba571e: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t367;
    *(uint8_t*)0x7fff001fecfe = t368;
    *(uint8_t*)0x7fff001fecfd = t369;
    *(uint8_t*)0x7fff001fecfc = t370;
    *(uint8_t*)0x7fff001fecfb = t371;
    *(uint8_t*)0x7fff001fecfa = t372;
    *(uint8_t*)0x7fff001fecf9 = t373;
    *(uint64_t*)0x7fff001fecf8 = v3145;

    // 0x142ba5725: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001ff034 = 0x2d;

    // 0x142ba5735: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x142ba573f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3182;

    // 0x142ba576d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x142ba577e: mov eax, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x142ba5781: and eax, r15d
    *(bytes<0>*)<sym> = t375;

    // 0x142ba5784: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t376;
    *(uint8_t*)0x7fff001fee1a = t377;
    *(uint8_t*)0x7fff001fee19 = t378;
    *(uint32_t*)0x7fff001fee18 = v3289;

    // 0x142ba578c: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142ba5793: lea r12d, [r10 + rax]
    *(bytes<0>*)<sym> = t379;

    // 0x142ba5797: and r12d, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x142ba57a1: mov ecx, r13d
    *(bytes<0>*)<sym> = t381;

    // 0x142ba57a4: and ecx, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x142ba57a7: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = t383;
    *(uint8_t*)0x7fff001fee2e = t384;
    *(uint8_t*)0x7fff001fee2d = t385;
    *(uint8_t*)0x7fff001fee2c = t386;
    *(uint32_t*)0x7fff001fee2c = v3340;

    // 0x142ba57ac: cmp r12d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x142ba57b2: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t388;

    // 0x142ba57ca: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t389;

    // 0x142ba57d3: and r11d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x142ba57d6: add r11d, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x142ba5800: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x41ba9ec79a8c16c2;

    // 0x142ba582d: add r10d, 0x418
    *(bytes<0>*)<sym> = t392;

    // 0x142ba5834: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3486;

    // 0x142ba585d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x28;
    *(uint8_t*)0x7fff001fedc6 = 0xa8;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0x8a;
    *(uint8_t*)0x7fff001fedc3 = 0x13;
    *(uint8_t*)0x7fff001fedc2 = 0xe5;
    *(uint8_t*)0x7fff001fedc1 = 0xe6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x142ba587a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
    *(uint64_t*)0x7fff001fee20 = v3623;

    // 0x142ba587e: and r10d, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x142ba5881: cmp r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t401;

    // 0x142ba5885: adc r13d, 0
    *(bytes<0>*)<sym> = t402;

    // 0x142ba5889: and r15d, r13d
    *(bytes<0>*)<sym> = t403;

    // 0x142ba5893: cmp r15d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t404;

    // 0x142ba58a5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3695;

    // 0x142ba58b7: adc r14d, 0
    *(bytes<0>*)<sym> = t405;

    // 0x142ba58bb: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3573;

    // 0x142ba595c: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3559;

    // 0x142ba5977: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = 0x4e;

    // 0x142ba59e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9d579ffabda2334c;

    // 0x142ba5a00: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4088;

    // 0x142ba5a4f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4210;

    // 0x142ba5af5: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t406;
    *(uint8_t*)0x7fff001fed2e = t407;
    *(uint8_t*)0x7fff001fed2d = t408;
    *(uint8_t*)0x7fff001fed2c = t409;
    *(uint8_t*)0x7fff001fed2b = t410;
    *(uint8_t*)0x7fff001fed2a = t411;
    *(uint8_t*)0x7fff001fed29 = t412;
    *(uint64_t*)0x7fff001fed28 = v4390;

    // 0x142ba5b5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4509;

    // 0x142ba5c91: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t413;
    *(uint8_t*)0x7fff001fedd6 = t414;
    *(uint8_t*)0x7fff001fedd5 = t415;
    *(uint8_t*)0x7fff001fedd4 = t416;
    *(uint8_t*)0x7fff001fedd3 = t417;
    *(uint8_t*)0x7fff001fedd2 = t418;
    *(uint8_t*)0x7fff001fedd1 = t419;
    *(uint64_t*)0x7fff001fedd0 = v4842;

    // 0x142ba5cdb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x856db929ef54760b;

    // 0x142ba5d11: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5000;

    // 0x142ba5d1f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xc0;
    *(uint8_t*)0x7fff001fed36 = 0xe3;
    *(uint8_t*)0x7fff001fed35 = 0x3;
    *(uint8_t*)0x7fff001fed34 = 0x1e;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0xf4;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v5029;

    // 0x142ba5d2d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5049;

    // 0x142ba5d42: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5070;

    // 0x142ba5d92: mov ecx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x142ba5dd5: mov ecx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x142ba5e15: mov ecx, edx
    *(bytes<0>*)<sym> = t422;

    // 0x142ba5e38: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x142ba5e6a: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x142ba5e88: cmp r14, rax
    *(bytes<0>*)<sym> = t424;

    // 0x142ba5e9b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5461;

    // 0x142ba5ec3: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x142ba5ed2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t426;
    *(uint8_t*)0x7fff001fed46 = t427;
    *(uint8_t*)0x7fff001fed45 = t428;
    *(uint8_t*)0x7fff001fed44 = t429;
    *(uint8_t*)0x7fff001fed43 = t430;
    *(uint8_t*)0x7fff001fed42 = t431;
    *(uint8_t*)0x7fff001fed41 = t432;
    *(uint64_t*)0x7fff001fed40 = v5537;

    // 0x142ba5ed9: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t433;
    *(uint8_t*)0x7fff001fed6e = t434;
    *(uint8_t*)0x7fff001fed6d = t435;
    *(uint8_t*)0x7fff001fed6c = t436;
    *(uint8_t*)0x7fff001fed6b = t437;
    *(uint8_t*)0x7fff001fed6a = t438;
    *(uint8_t*)0x7fff001fed69 = t439;
    *(uint64_t*)0x7fff001fed68 = v5112;

    // 0x142ba5ee4: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5122;

    // 0x142ba5eee: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5360;

    // 0x142ba5f0d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5620;

    // 0x142ba5ffb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5892;

    // 0x142ba604f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x83ef530cf844c0a3;

    // 0x142ba60f0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6054;

    // 0x142ba610f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t440;
    *(uint8_t*)0x7fff001fee0e = t441;
    *(uint8_t*)0x7fff001fee0d = t442;
    *(uint8_t*)0x7fff001fee0c = t443;
    *(uint8_t*)0x7fff001fee0b = t444;
    *(uint8_t*)0x7fff001fee0a = t445;
    *(uint8_t*)0x7fff001fee09 = t446;
    *(uint64_t*)0x7fff001fee08 = v6232;

    // 0x142ba6136: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v6269;

    // 0x142ba6203: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6572;

    // 0x142ba6211: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6461;

    // 0x142ba622e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t451;
    *(uint8_t*)0x7fff001fedbe = t452;
    *(uint8_t*)0x7fff001fedbd = t453;
    *(uint8_t*)0x7fff001fedbc = t454;
    *(uint8_t*)0x7fff001fedbb = t455;
    *(uint8_t*)0x7fff001fedba = t456;
    *(uint8_t*)0x7fff001fedb9 = t457;
    *(uint64_t*)0x7fff001fedb8 = v6649;

    // 0x142ba623b: or eax, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x142ba623d: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x142ba6255: and ecx, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x142ba6272: lea r8d, [rbx + rax]
    *(bytes<0>*)<sym> = t460;

    // 0x142ba6276: or ebx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x142ba627b: cmp edi, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x142ba6284: cmp r9d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x142ba628b: add r8d, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x142ba6291: and ecx, r12d
    *(bytes<0>*)<sym> = t463;

    // 0x142ba6294: sub r8d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x142ba6297: sub r8d, r15d
    *(bytes<0>*)<sym> = t465;

    // 0x142ba629a: and r12d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x142ba62b9: cmp r10d, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x142ba62d8: mov qword ptr [r10 + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6899;

    // 0x142ba62dc: add eax, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x142ba62df: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t469;

    // 0x142ba62ee: cmp r12d, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x142ba62fc: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v6954;

    // 0x142ba6300: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v6463;

    // 0x142ba6305: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v6625;

    // 0x142ba6311: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t492;
    *(uint8_t*)0x7fff001feece = t493;
    *(uint8_t*)0x7fff001feecd = t494;
    *(uint8_t*)0x7fff001feecc = t495;
    *(uint8_t*)0x7fff001feecb = t496;
    *(uint8_t*)0x7fff001feeca = t497;
    *(uint8_t*)0x7fff001feec9 = t498;
    *(uint64_t*)0x7fff001feec8 = v6991;

    // 0x142ba6319: add ebx, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x142ba631c: neg ebx
    *(bytes<0>*)<sym> = t500;

    // 0x142ba631e: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t501;

    // 0x142ba6347: movzx eax, sil
    *(bytes<0>*)<sym> = t502;
    *(bytes<0>*)<sym> = t503;

    // 0x142ba63a1: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t504;
    *(uint8_t*)0x7fff001fef2e = t505;
    *(uint8_t*)0x7fff001fef2d = t506;
    *(uint8_t*)0x7fff001fef2c = t507;
    *(uint8_t*)0x7fff001fef2b = t508;
    *(uint8_t*)0x7fff001fef2a = t509;
    *(uint8_t*)0x7fff001fef29 = t510;
    *(uint64_t*)0x7fff001fef28 = v7187;

    // 0x142ba63ca: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t511;
    *(uint8_t*)0x7fff001fef3e = t512;
    *(uint8_t*)0x7fff001fef3d = t513;
    *(uint8_t*)0x7fff001fef3c = t514;
    *(uint8_t*)0x7fff001fef3b = t515;
    *(uint8_t*)0x7fff001fef3a = t516;
    *(uint8_t*)0x7fff001fef39 = t517;
    *(uint64_t*)0x7fff001fef38 = v7234;

    // 0x142ba63e3: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t518;
    *(uint8_t*)0x7fff001fef46 = t519;
    *(uint8_t*)0x7fff001fef45 = t520;
    *(uint8_t*)0x7fff001fef44 = t521;
    *(uint8_t*)0x7fff001fef43 = t522;
    *(uint8_t*)0x7fff001fef42 = t523;
    *(uint8_t*)0x7fff001fef41 = t524;
    *(uint64_t*)0x7fff001fef40 = v7267;

    // 0x142ba64ee: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v7567;

    // 0x142ba6561: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v7713;

    // 0x142ba65b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7788;

    // 0x1403c56a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1403c56a7;

    // 0x1403c56af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1403c56b3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t539;
    *(uint8_t*)0x7fff001feff6 = t540;
    *(uint8_t*)0x7fff001feff5 = t541;
    *(uint8_t*)0x7fff001feff4 = t542;
    *(uint8_t*)0x7fff001feff3 = t543;
    *(uint8_t*)0x7fff001feff2 = t544;
    *(uint8_t*)0x7fff001feff1 = t545;
    *(uint64_t*)0x7fff001feff0 = v8069;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t546;
    *(uint8_t*)0x7fff001fefee = t547;
    *(uint8_t*)0x7fff001fefed = t548;
    *(uint8_t*)0x7fff001fefec = t549;
    *(uint8_t*)0x7fff001fefeb = t550;
    *(uint8_t*)0x7fff001fefea = t551;
    *(uint8_t*)0x7fff001fefe9 = t552;
    *(uint64_t*)0x7fff001fefe8 = v8077;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t553;
    *(uint8_t*)0x7fff001fefe6 = t554;
    *(uint8_t*)0x7fff001fefe5 = t555;
    *(uint8_t*)0x7fff001fefe4 = t556;
    *(uint8_t*)0x7fff001fefe3 = t557;
    *(uint8_t*)0x7fff001fefe2 = t558;
    *(uint8_t*)0x7fff001fefe1 = t559;
    *(uint64_t*)0x7fff001fefe0 = v8109;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v8107;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;
```
