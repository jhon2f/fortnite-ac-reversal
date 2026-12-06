# Devirtualized pseudocode — chain driver_140489e7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140489e7f` |
| seed | `0xc2875d186b15b476` |
| insns_emulated | `3558` |
| expected_insns | `848` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 846 |
| raw mem_writes | 6352 |
| stmts after lifting | 2060 |
| constant-only writes before fold | 1138 |
| constant-only writes after fold  | 1138 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 572 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7a
```

## CSE common sub-expressions

```
    t1 = (v3187 * v3200)
    t2 = (v3217 & v3094)
    t3 = (v3237 & v3094)
    t4 = (v3262 >> 0x25)
    t5 = zext<?>(v3279)
    t6 = (v3280 << 0x25)
    t7 = (v3288 | v3239)
    t8 = (v3304 ^ v3302)
    t9 = (v3306 * v3302)
   t10 = (v3317 >> 0x3c)
   t11 = (v3326 >> 0x20)
   t12 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t13 = (v3344 ^ v3342)
   t14 = (v3346 * v3342)
   t15 = (v3357 >> 0x3c)
   t16 = (v3366 >> 0x20)
   t17 = (v3368 >> (zext<64>(extract<7:0>(v3359)) & 0x3f))
   t18 = (v3335 ^ v3313)
   t19 = (v3382 * v3302)
   t20 = (v3375 ^ v3353)
   t21 = (v3393 * v3342)
   t22 = (v3389 ^ v3400)
   t23 = (v3411 ^ v3404)
   t24 = (v3422 ^ v3420)
   t25 = (v3424 * v3420)
   t26 = (v3435 >> 0x3c)
   t27 = (v3444 >> 0x20)
   t28 = (v3446 >> (zext<64>(extract<7:0>(v3437)) & 0x3f))
   t29 = (v3453 ^ v3431)
   t30 = (v3460 * v3420)
   t31 = (v3467 ^ v3400)
   t32 = (v3478 ^ v3471)
   t33 = (v3480 | v3413)
   t34 = concat(0x0, ((v3499 == 1) ? 0x1 : 0x0))
   t35 = (v3516 ^ v3514)
   t36 = (v3518 * v3514)
   t37 = (v3529 >> 0x3c)
   t38 = (v3538 >> 0x20)
   t39 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t40 = (v3547 ^ v3525)
   t41 = (v3554 * v3514)
   t42 = (v3561 ^ v3400)
   t43 = (v3572 ^ v3565)
   t44 = concat(0x0, ((v3579 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3596)
   t46 = (v3254 * v3597)
   t47 = (v3161 + v3615)
   t48 = (v3657 - v3615)
   t49 = (v3673 + v3665)
   t50 = (v3726 - v3619)
   t51 = (v3716 + v3728)
   t52 = (v3619 + v3744)
   t53 = (v3736 - v3744)
   t54 = (v3764 + v3756)
   t55 = (v3295 ^ v4007)
   t56 = (v4009 * v4007)
   t57 = (v4020 >> 0x3c)
   t58 = (v4029 >> 0x20)
   t59 = (v4031 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
   t60 = (v4038 ^ v4016)
   t61 = (v4064 * v4007)
   t62 = (v4071 ^ v3400)
   t63 = (v4299 + v4075)
   t64 = (v4301 * v3597)
   t65 = (v4511 - v4309)
   t66 = (v4521 + v4513)
   t67 = (v4752 - v4535)
   t68 = (v4952 - v4535)
   t69 = (v4954 - v4766)
   t70 = (v5021 + v4962)
   t71 = (v5191 + v4535)
   t72 = (v5206 - v5204)
   t73 = (v5422 - v4535)
   t74 = (v5424 - v4766)
   t75 = (v5440 - v5229)
   t76 = (v5456 + v5448)
   t77 = (v5204 + v5229)
   t78 = (v5508 - v5500)
   t79 = (v4535 + v3776)
   t80 = (v5518 + v5191)
   t81 = (v5526 + v5229)
   t82 = (v5542 + v5558)
   t83 = (v5601 * v5591)
   t84 = (v5616 - v5623)
   t85 = (v5633 + v5625)
   t86 = (v5608 + v5645)
   t87 = (v5591 - v5677)
   t88 = -(v5623)
   t89 = (v5693 - v5645)
   t90 = (v5645 + v5623)
   t91 = (v5735 - v5751)
   t92 = (v5743 + v5751)
   t93 = (v5834 - v5836)
   t94 = (v6009 | v3494)
   t95 = concat(0x0, ((v6016 == 0) ? 0x1 : 0x0))
   t96 = zext<?>(v6081)
   t97 = (v6089 | v6082)
   t98 = (v6218 - v6211)
   t99 = (v6228 + v6220)
  t100 = (v6259 + v4075)
  t101 = (v6261 * v6269)
  t102 = (v6275 + v6271)
  t103 = (v6279 - v6277)
  t104 = (v6289 + v6281)
  t105 = (v6318 * v6269)
  t106 = (v6324 + v6320)
  t107 = (v6365 - v6357)
  t108 = (v6387 + v6379)
  t109 = (v6417 | v6082)
  t110 = (v6424 * v6230)
  t111 = (v6437 + v6431)
  t112 = (v6501 * v6503)
  t113 = (v6511 * v6503)
  t114 = (v6505 + v6353)
  t115 = (v6518 - v6353)
  t116 = (v6251 - v6353)
  t117 = (v6548 - v6357)
  t118 = -(v6357)
  t119 = (v6566 - v3776)
  t120 = (v6568 - v6375)
  t121 = (v6584 + v6576)
  t122 = (v6379 - v6397)
  t123 = (v6606 + v6598)
  t124 = (v6624 + v6648)
  t125 = (v6640 - v6648)
  t126 = (v6550 - v6375)
  t127 = (v6709 + v6701)
  t128 = (v6558 - v6719)
  t129 = (v6749 + v6741)
  t130 = (v6271 + v6759)
  t131 = (v6763 + v6761)
  t132 = (v6779 + v6719)
  t133 = (v6803 + v6795)
  t134 = (v6867 * v3597)
  t135 = (v6881 + v6873)
  t136 = (v6873 - v6891)
  t137 = (v6903 + v6895)
  t138 = (v6905 + 0x1917c)
  t139 = (v6933 + v6925)
  t140 = (v6869 + v6761)
  t141 = (v6955 + v6397)
  t142 = (v6971 + v6891)
  t143 = (v7003 + v6995)
  t144 = (v7005 + v5568)
  t145 = (v7187 * v7185)
  t146 = (v7193 >> 0x20)
  t147 = (v7202 >> 0x3c)
  t148 = (v7195 >> (zext<64>(extract<7:0>(v7204)) & 0x3f))
  t149 = (v7211 ^ v7189)
  t150 = (v7220 * v7185)
  t151 = (v7227 ^ v7181)
  t152 = (v7183 << 0x30)
  t153 = (v7252 * v7231)
  t154 = -(v7254)
  t155 = (v7270 * v7231)
  t156 = (v7276 ^ v7181)
  t157 = (v7278 ^ v7272)
  t158 = (v7292 * v7231)
  t159 = (v7298 - v7294)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v3187)
  t245 = extract<55:48>(v3187)
  t246 = extract<47:40>(v3187)
  t247 = extract<39:32>(v3187)
  t248 = extract<31:24>(v3187)
  t249 = extract<23:16>(v3187)
  t250 = extract<15:8>(v3187)
  t251 = extract<63:56>(v3202)
  t252 = extract<55:48>(v3202)
  t253 = extract<47:40>(v3202)
  t254 = extract<39:32>(v3202)
  t255 = extract<31:24>(v3202)
  t256 = extract<23:16>(v3202)
  t257 = extract<15:8>(v3202)
  t258 = extract<31:0>(v3264)
  t259 = extract<63:56>(v3494)
  t260 = extract<55:48>(v3494)
  t261 = extract<47:40>(v3494)
  t262 = extract<39:32>(v3494)
  t263 = extract<31:24>(v3494)
  t264 = extract<23:16>(v3494)
  t265 = extract<15:8>(v3494)
  t266 = extract<63:56>(v3574)
  t267 = extract<55:48>(v3574)
  t268 = extract<47:40>(v3574)
  t269 = extract<39:32>(v3574)
  t270 = extract<31:24>(v3574)
  t271 = extract<23:16>(v3574)
  t272 = extract<15:8>(v3574)
  t273 = (extract<31:0>(v3594) & extract<31:0>(v3512))
  t274 = extract<63:56>(v3597)
  t275 = extract<55:48>(v3597)
  t276 = extract<47:40>(v3597)
  t277 = extract<39:32>(v3597)
  t278 = extract<31:24>(v3596)
  t279 = extract<23:16>(v3596)
  t280 = extract<15:8>(v3596)
  t281 = extract<63:56>(v3789)
  t282 = extract<55:48>(v3789)
  t283 = extract<47:40>(v3789)
  t284 = extract<39:32>(v3789)
  t285 = extract<31:24>(v3789)
  t286 = extract<23:16>(v3789)
  t287 = extract<15:8>(v3789)
  t288 = extract<63:56>(v3802)
  t289 = extract<55:48>(v3802)
  t290 = extract<47:40>(v3802)
  t291 = extract<39:32>(v3802)
  t292 = extract<31:24>(v3802)
  t293 = extract<23:16>(v3802)
  t294 = extract<15:8>(v3802)
  t295 = extract<63:56>(v3828)
  t296 = extract<55:48>(v3828)
  t297 = extract<47:40>(v3828)
  t298 = extract<39:32>(v3828)
  t299 = extract<31:24>(v3828)
  t300 = extract<23:16>(v3828)
  t301 = extract<15:8>(v3828)
  t302 = extract<63:56>(v3841)
  t303 = extract<55:48>(v3841)
  t304 = extract<47:40>(v3841)
  t305 = extract<39:32>(v3841)
  t306 = extract<31:24>(v3841)
  t307 = extract<23:16>(v3841)
  t308 = extract<15:8>(v3841)
  t309 = extract<63:56>(v3854)
  t310 = extract<55:48>(v3854)
  t311 = extract<47:40>(v3854)
  t312 = extract<39:32>(v3854)
  t313 = extract<31:24>(v3854)
  t314 = extract<23:16>(v3854)
  t315 = extract<15:8>(v3854)
  t316 = extract<63:56>(v3867)
  t317 = extract<55:48>(v3867)
  t318 = extract<47:40>(v3867)
  t319 = extract<39:32>(v3867)
  t320 = extract<31:24>(v3867)
  t321 = extract<23:16>(v3867)
  t322 = extract<15:8>(v3867)
  t323 = extract<63:56>(v4075)
  t324 = extract<55:48>(v4075)
  t325 = extract<47:40>(v4075)
  t326 = extract<39:32>(v4075)
  t327 = extract<31:24>(v4075)
  t328 = extract<23:16>(v4075)
  t329 = extract<15:8>(v4075)
  t330 = extract<63:56>(v4766)
  t331 = extract<55:48>(v4766)
  t332 = extract<47:40>(v4766)
  t333 = extract<39:32>(v4766)
  t334 = extract<31:24>(v4766)
  t335 = extract<23:16>(v4766)
  t336 = extract<15:8>(v4766)
  t337 = extract<63:56>(v5191)
  t338 = extract<55:48>(v5191)
  t339 = extract<47:40>(v5191)
  t340 = extract<39:32>(v5191)
  t341 = extract<31:24>(v5191)
  t342 = extract<23:16>(v5191)
  t343 = extract<15:8>(v5191)
  t344 = extract<63:56>(v5568)
  t345 = extract<55:48>(v5568)
  t346 = extract<47:40>(v5568)
  t347 = extract<39:32>(v5568)
  t348 = extract<31:24>(v5568)
  t349 = extract<23:16>(v5568)
  t350 = extract<15:8>(v5568)
  t351 = extract<63:56>(v6020)
  t352 = extract<55:48>(v6020)
  t353 = extract<47:40>(v6020)
  t354 = extract<39:32>(v6020)
  t355 = extract<31:24>(v6020)
  t356 = extract<23:16>(v6020)
  t357 = extract<15:8>(v6020)
  t358 = extract<63:56>(v5806)
  t359 = extract<55:48>(v5806)
  t360 = extract<47:40>(v5806)
  t361 = extract<39:32>(v5806)
  t362 = extract<31:24>(v5806)
  t363 = extract<23:16>(v5806)
  t364 = extract<15:8>(v5806)
  t365 = extract<63:56>(v5857)
  t366 = extract<55:48>(v5857)
  t367 = extract<47:40>(v5857)
  t368 = extract<39:32>(v5857)
  t369 = extract<31:24>(v5857)
  t370 = extract<23:16>(v5857)
  t371 = extract<15:8>(v5857)
  t372 = (0x1 & extract<31:0>(v6079))
  t373 = extract<63:56>(v6230)
  t374 = extract<55:48>(v6230)
  t375 = extract<47:40>(v6230)
  t376 = extract<39:32>(v6230)
  t377 = extract<31:24>(v6230)
  t378 = extract<23:16>(v6230)
  t379 = extract<15:8>(v6230)
  t380 = extract<63:56>(v6445)
  t381 = extract<55:48>(v6445)
  t382 = extract<47:40>(v6445)
  t383 = extract<39:32>(v6445)
  t384 = extract<31:24>(v6445)
  t385 = extract<23:16>(v6445)
  t386 = extract<15:8>(v6445)
  t387 = extract<63:56>(v6672)
  t388 = extract<55:48>(v6672)
  t389 = extract<47:40>(v6672)
  t390 = extract<39:32>(v6672)
  t391 = extract<31:24>(v6672)
  t392 = extract<23:16>(v6672)
  t393 = extract<15:8>(v6672)
  t394 = extract<63:56>(v6819)
  t395 = extract<55:48>(v6819)
  t396 = extract<47:40>(v6819)
  t397 = extract<39:32>(v6819)
  t398 = extract<31:24>(v6819)
  t399 = extract<23:16>(v6819)
  t400 = extract<15:8>(v6819)
  t401 = extract<63:56>(v7059)
  t402 = extract<55:48>(v7059)
  t403 = extract<47:40>(v7059)
  t404 = extract<39:32>(v7059)
  t405 = extract<31:24>(v7059)
  t406 = extract<23:16>(v7059)
  t407 = extract<15:8>(v7059)
  t408 = extract<63:56>(v7067)
  t409 = extract<55:48>(v7067)
  t410 = extract<47:40>(v7067)
  t411 = extract<39:32>(v7067)
  t412 = extract<31:24>(v7067)
  t413 = extract<23:16>(v7067)
  t414 = extract<15:8>(v7067)
  t415 = extract<63:56>(v7099)
  t416 = extract<55:48>(v7099)
  t417 = extract<47:40>(v7099)
  t418 = extract<39:32>(v7099)
  t419 = extract<31:24>(v7099)
  t420 = extract<23:16>(v7099)
  t421 = extract<15:8>(v7099)
  t422 = extract<63:56>(v7097)
  t423 = extract<55:48>(v7097)
  t424 = extract<47:40>(v7097)
  t425 = extract<39:32>(v7097)
  t426 = extract<31:24>(v7097)
  t427 = extract<23:16>(v7097)
  t428 = extract<15:8>(v7097)
  t429 = extract<7:0>(v7245)
  t430 = (0x2 * extract<7:0>(v7245))
  t431 = (0x3 * extract<7:0>(v7245))
  t432 = (0x4 * extract<7:0>(v7245))
  t433 = (0x5 * extract<7:0>(v7245))
  t434 = (0x6 * extract<7:0>(v7245))
  t435 = (0x7 * extract<7:0>(v7245))
  t436 = (0x8 * extract<7:0>(v7245))
  t437 = (0x9 * extract<7:0>(v7245))
  t438 = (0xa * extract<7:0>(v7245))
  t439 = (0xb * extract<7:0>(v7245))
  t440 = (0xc * extract<7:0>(v7245))
  t441 = (0xd * extract<7:0>(v7245))
  t442 = (0xe * extract<7:0>(v7245))
  t443 = (0xf * extract<7:0>(v7245))
  t444 = (0x10 * extract<7:0>(v7245))
  t445 = (0x11 * extract<7:0>(v7245))
  t446 = (0x12 * extract<7:0>(v7245))
  t447 = (0x13 * extract<7:0>(v7245))
  t448 = (0x14 * extract<7:0>(v7245))
  t449 = (0x15 * extract<7:0>(v7245))
  t450 = (0x16 * extract<7:0>(v7245))
  t451 = (0x17 * extract<7:0>(v7245))
  t452 = (0x18 * extract<7:0>(v7245))
  t453 = (0x19 * extract<7:0>(v7245))
  t454 = (0x1a * extract<7:0>(v7245))
  t455 = (0x1b * extract<7:0>(v7245))
  t456 = (0x1c * extract<7:0>(v7245))
  t457 = (0x1d * extract<7:0>(v7245))
  t458 = (0x1e * extract<7:0>(v7245))
  t459 = (0x1f * extract<7:0>(v7245))
  t460 = (0x20 * extract<7:0>(v7245))
  t461 = (0x21 * extract<7:0>(v7245))
  t462 = (0x22 * extract<7:0>(v7245))
  t463 = (0x23 * extract<7:0>(v7245))
  t464 = (0x24 * extract<7:0>(v7245))
  t465 = (0x25 * extract<7:0>(v7245))
  t466 = (0x26 * extract<7:0>(v7245))
  t467 = (0x27 * extract<7:0>(v7245))
  t468 = (0x28 * extract<7:0>(v7245))
  t469 = (0x29 * extract<7:0>(v7245))
  t470 = (0x2a * extract<7:0>(v7245))
  t471 = (0x2b * extract<7:0>(v7245))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ee3d0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427181d1: mov rbp, rsp
    rbp = v2770;

    // 0x1427181db: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1427181e3: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142718218: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142718234: mov rcx, r9
    rcx = v2856;

    // 0x142718252: mov rcx, r15
    rcx = v2792;

    // 0x142718275: mov rbx, rax
    rbx = v2940;

    // 0x14271827c: add rdi, r8
    rdi = v2930;

    // 0x14271828c: mov r13, r14
    r13 = v2794;

    // 0x142718293: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1427182a2: mov rcx, r9
    rcx = v3007;

    // 0x1427182b5: mov rcx, rdx
    rcx = v2994;

    // 0x1427182cf: add r11, r8
    r11 = v3055;

    // 0x1427182d6: imul rdi, r10
    rdi = v2964;

    // 0x1427182da: imul r11, r10
    r11 = v3067;

    // 0x1427182e8: mov rax, rsi
    rax = v2845;

    // 0x1427182f5: mov rcx, rsi
    rcx = v2845;

    // 0x1427182f8: mov r14, rsi
    r14 = v2845;

    // 0x142718311: or r8, rbx
    r8 = v3107;

    // 0x14271832e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142718347: imul rsi, rax
    rsi = t1;

    // 0x142718352: mov rbx, rsi
    rbx = v3202;

    // 0x142718355: and rbx, r10
    rbx = t2;

    // 0x14271835c: lea r12, [rsi + r14]
    r12 = v3202;

    // 0x142718360: and r12, r10
    r12 = t3;

    // 0x142718369: mov rax, rsi
    rax = v3202;

    // 0x14271836c: shr rax, 0x25
    rax = t4;

    // 0x142718373: adc eax, ecx
    rax = t5;

    // 0x142718375: shl rax, 0x25
    rax = t6;

    // 0x142718379: or rax, r12
    rax = t7;

    // 0x142718386: mov r12, rax
    r12 = v3295;

    // 0x142718389: xor r12, rbx
    r12 = t8;

    // 0x14271838c: imul r12, rbx
    r12 = t9;

    // 0x142718390: mov rcx, r12
    rcx = v3313;

    // 0x142718393: shr rcx, 0x3c
    rcx = t10;

    // 0x142718397: mov r10, r12
    r10 = v3313;

    // 0x14271839a: shr r10, 0x20
    r10 = t11;

    // 0x14271839e: shr r10, cl
    r10 = t12;

    // 0x1427183ab: mov r14, rax
    r14 = v3295;

    // 0x1427183ae: xor r14, rsi
    r14 = t13;

    // 0x1427183b1: imul r14, rsi
    r14 = t14;

    // 0x1427183b5: mov rcx, r14
    rcx = v3353;

    // 0x1427183b8: shr rcx, 0x3c
    rcx = t15;

    // 0x1427183bc: mov r13, r14
    r13 = v3353;

    // 0x1427183bf: shr r13, 0x20
    r13 = t16;

    // 0x1427183c3: shr r13, cl
    r13 = t17;

    // 0x1427183c6: xor r10, r12
    r10 = t18;

    // 0x1427183c9: imul r10, rbx
    r10 = t19;

    // 0x1427183cd: xor r13, r14
    r13 = t20;

    // 0x1427183d0: imul r13, rsi
    r13 = t21;

    // 0x1427183d4: xor r10, r13
    r10 = t22;

    // 0x1427183e1: xor rsi, r10
    rsi = t23;

    // 0x1427183ee: mov rbx, rax
    rbx = v3295;

    // 0x1427183f1: xor rbx, r10
    rbx = t24;

    // 0x1427183f4: imul rbx, r10
    rbx = t25;

    // 0x1427183f8: mov rcx, rbx
    rcx = v3431;

    // 0x1427183fb: shr rcx, 0x3c
    rcx = t26;

    // 0x1427183ff: mov r14, rbx
    r14 = v3431;

    // 0x142718402: shr r14, 0x20
    r14 = t27;

    // 0x142718406: shr r14, cl
    r14 = t28;

    // 0x142718409: xor r14, rbx
    r14 = t29;

    // 0x14271840c: imul r14, r10
    r14 = t30;

    // 0x142718410: xor r14, r13
    r14 = t31;

    // 0x14271841d: xor rcx, r14
    rcx = t32;

    // 0x142718422: or rcx, rsi
    rcx = t33;

    // 0x14271842c: sete bl
    rbx = t34;

    // 0x142718439: mov r10, rax
    r10 = v3295;

    // 0x14271843c: xor r10, rsi
    r10 = t35;

    // 0x14271843f: imul r10, rsi
    r10 = t36;

    // 0x142718443: mov rcx, r10
    rcx = v3525;

    // 0x142718446: shr rcx, 0x3c
    rcx = t37;

    // 0x14271844a: mov r14, r10
    r14 = v3525;

    // 0x14271844d: shr r14, 0x20
    r14 = t38;

    // 0x142718451: shr r14, cl
    r14 = t39;

    // 0x142718454: xor r14, r10
    r14 = t40;

    // 0x142718457: imul r14, rsi
    r14 = t41;

    // 0x14271845b: xor r14, r13
    r14 = t42;

    // 0x142718468: xor rcx, r14
    rcx = t43;

    // 0x142718477: sete cl
    rcx = t44;

    // 0x14271847a: and ecx, ebx
    rcx = t45;

    // 0x142718480: imul rdx, rcx
    rdx = t46;

    // 0x142718484: add r8, rdx
    r8 = t47;

    // 0x142718493: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x1427184ad: sub rcx, rdx
    rcx = t48;

    // 0x1427184ba: add rdx, rcx
    rdx = t49;

    // 0x1427184da: mov r9, qword ptr [rbp - 0x10]
    r9 = v2940;

    // 0x1427184e2: add rsi, rcx
    rsi = v3685;

    // 0x1427184e5: mov r10, qword ptr [rbp - 0x60]
    r10 = v2994;

    // 0x1427184e9: mov rcx, r10
    rcx = v3724;

    // 0x1427184ec: sub rcx, r8
    rcx = t50;

    // 0x1427184ef: add rsi, rcx
    rsi = t51;

    // 0x1427184f2: imul rdx, rbx
    rdx = v3675;

    // 0x1427184f6: add r8, rdx
    r8 = t52;

    // 0x1427184f9: sub rsi, rdx
    rsi = t53;

    // 0x142718506: add rcx, rsi
    rcx = t54;

    // 0x142718509: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2673;

    // 0x14271850d: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x142718514: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x14271851c: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x142718532: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x142718540: mov rsi, qword ptr [rdx + 0xf8]
    rsi = v2053;

    // 0x14271854e: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x14271855c: mov rdx, qword ptr [rdx + 0x150]
    rdx = v2403;

    // 0x142718584: mov r15, qword ptr [rbp - 0x48]
    r15 = v2843;

    // 0x142718588: imul rcx, r15
    rcx = v3766;

    // 0x1427185a4: mov rsi, qword ptr [rbp - 8]
    rsi = v2860;

    // 0x1427185cd: add r8, rdx
    r8 = v3966;

    // 0x1427185ea: mov r9, rcx
    r9 = v3997;

    // 0x1427185f7: xor rax, rdi
    rax = t55;

    // 0x1427185fa: imul rax, rdi
    rax = t56;

    // 0x1427185fe: mov rcx, rax
    rcx = v4016;

    // 0x142718601: shr rcx, 0x3c
    rcx = t57;

    // 0x142718605: mov rsi, rax
    rsi = v4016;

    // 0x142718608: shr rsi, 0x20
    rsi = t58;

    // 0x14271860c: shr rsi, cl
    rsi = t59;

    // 0x142718616: xor rsi, rax
    rsi = t60;

    // 0x142718619: imul rsi, rdi
    rsi = t61;

    // 0x14271861d: xor rsi, r13
    rsi = t62;

    // 0x142718631: mov r13, qword ptr [rbp - 0x30]
    r13 = v2845;

    // 0x142718635: mov rdi, r13
    rdi = v4095;

    // 0x142718638: xor rdi, rdx
    rdi = v4093;

    // 0x14271863f: mov rcx, rdi
    rcx = v4106;

    // 0x142718646: mov rax, rdi
    rax = v4106;

    // 0x14271865a: mov r11, r13
    r11 = v4095;

    // 0x14271865d: xor r11, r10
    r11 = v4135;

    // 0x142718664: mov rcx, r11
    rcx = v4146;

    // 0x14271866b: mov r14, r11
    r14 = v4146;

    // 0x14271869d: mov r9, r13
    r9 = v4095;

    // 0x1427186a0: mov rdi, r13
    rdi = v4095;

    // 0x1427186a3: xor rdi, rdx
    rdi = v4213;

    // 0x1427186aa: mov rcx, rdi
    rcx = v4226;

    // 0x1427186b1: mov r11, rdi
    r11 = v4226;

    // 0x1427186d2: imul r8, r15
    r8 = v3978;

    // 0x1427186da: mov r13, r15
    r13 = v3908;

    // 0x1427186e7: add rdx, rsi
    rdx = t63;

    // 0x1427186ea: imul rdx, qword ptr [rbp - 0x38]
    rdx = t64;

    // 0x142718709: mov r11, r9
    r11 = v4215;

    // 0x14271870c: xor r11, r10
    r11 = v4340;

    // 0x142718713: mov rcx, r11
    rcx = v4351;

    // 0x14271871a: mov r14, r11
    r14 = v4351;

    // 0x14271874c: mov rsi, rcx
    rsi = v4422;

    // 0x14271875d: mov r11, r9
    r11 = v4215;

    // 0x142718760: xor r11, r10
    r11 = v4442;

    // 0x142718767: mov rcx, r11
    rcx = v4453;

    // 0x14271876e: mov rdi, r11
    rdi = v4453;

    // 0x142718789: mov rax, rdi
    rax = v4493;

    // 0x14271878c: sub rax, rdx
    rax = t65;

    // 0x142718799: add rdi, rax
    rdi = t66;

    // 0x1427187a0: add rdi, rdx
    rdi = v4309;

    // 0x1427187ad: mov r12, qword ptr [rbp - 0x98]
    r12 = v3914;

    // 0x1427187b4: mov r10, r12
    r10 = v4545;

    // 0x1427187b7: xor r10, rdx
    r10 = v4543;

    // 0x1427187be: mov rcx, r10
    rcx = v4556;

    // 0x1427187c5: mov rax, r10
    rax = v4556;

    // 0x1427187d9: mov r14, r12
    r14 = v4545;

    // 0x1427187dc: xor r14, r11
    r14 = v4585;

    // 0x1427187e3: mov rcx, r14
    rcx = v4596;

    // 0x1427187ea: mov r15, r14
    r15 = v4596;

    // 0x14271881c: mov r11, r12
    r11 = v4545;

    // 0x14271881f: xor r11, rdx
    r11 = v4663;

    // 0x142718826: mov rcx, r11
    rcx = v4674;

    // 0x14271882d: mov r14, r11
    r14 = v4674;

    // 0x14271884e: mov r8, qword ptr [rbp - 0x18]
    r8 = v2794;

    // 0x142718865: sub rsi, rdi
    rsi = t67;

    // 0x142718868: imul rsi, rdx
    rsi = v4754;

    // 0x14271886c: mov r9, rsi
    r9 = v4762;

    // 0x142718880: mov r14, r12
    r14 = v4545;

    // 0x142718883: xor r14, r11
    r14 = v4777;

    // 0x14271888a: mov rcx, r14
    rcx = v4788;

    // 0x142718891: mov r15, r14
    r15 = v4788;

    // 0x1427188ba: mov rsi, rdx
    rsi = v4859;

    // 0x1427188ca: mov r11, r12
    r11 = v4545;

    // 0x1427188cd: xor r11, r10
    r11 = v4865;

    // 0x1427188d4: mov rcx, r11
    rcx = v4876;

    // 0x1427188db: mov rdx, r11
    rdx = v4876;

    // 0x1427188fc: mov r10, rdx
    r10 = v4934;

    // 0x1427188ff: sub r10, rdi
    r10 = t68;

    // 0x142718902: sub r10, r9
    r10 = t69;

    // 0x142718916: mov r14, r12
    r14 = v4545;

    // 0x142718919: xor r14, r11
    r14 = v4981;

    // 0x142718920: mov rcx, r14
    rcx = v4992;

    // 0x142718927: mov rdx, r14
    rdx = v4992;

    // 0x14271893b: add rbx, r10
    rbx = t70;

    // 0x14271894f: mov r11, r12
    r11 = v4545;

    // 0x142718952: xor r11, r10
    r11 = v5042;

    // 0x142718959: mov rcx, r11
    rcx = v5053;

    // 0x142718960: mov r14, r11
    r14 = v5053;

    // 0x14271898b: mov r14, r12
    r14 = v4545;

    // 0x14271898e: xor r14, r11
    r14 = v5109;

    // 0x142718995: mov rcx, r14
    rcx = v5120;

    // 0x14271899c: mov r15, r14
    r15 = v5120;

    // 0x1427189a3: shr r15, cl
    r15 = v5135;

    // 0x1427189c4: mov rsi, r13
    rsi = v4297;

    // 0x1427189ca: lea rax, [r9 + rbx]
    rax = v4766;

    // 0x1427189d5: lea r14, [rax + rdi]
    r14 = t71;

    // 0x1427189e3: sub r11, r14
    r11 = t72;

    // 0x1427189ee: imul r11, rax
    r11 = v5208;

    // 0x142718a03: mov rax, r12
    rax = v4545;

    // 0x142718a06: mov r9, r12
    r9 = v4545;

    // 0x142718a09: xor rax, r15
    rax = v5242;

    // 0x142718a10: mov rcx, rax
    rcx = v5255;

    // 0x142718a17: mov r8, rax
    r8 = v5255;

    // 0x142718a25: mov r13, qword ptr [rbp - 0x58]
    r13 = v4045;

    // 0x142718a29: mov r12, qword ptr [rbp - 0x50]
    r12 = v4282;

    // 0x142718a3b: mov r15, rsi
    r15 = v5182;

    // 0x142718a5c: mov rsi, rcx
    rsi = v5344;

    // 0x142718a69: mov r8, r9
    r8 = v5246;

    // 0x142718a6c: xor r8, rax
    r8 = v5353;

    // 0x142718a73: mov rcx, r8
    rcx = v5364;

    // 0x142718a7a: mov r10, r8
    r10 = v5364;

    // 0x142718a92: mov rax, r10
    rax = v5404;

    // 0x142718a95: sub rax, rdi
    rax = t73;

    // 0x142718a98: sub rax, qword ptr [rbp - 0x88]
    rax = t74;

    // 0x142718a9f: sub rax, rbx
    rax = v5432;

    // 0x142718aa2: sub rax, r11
    rax = t75;

    // 0x142718aaf: add rcx, rax
    rcx = t76;

    // 0x142718ab2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2940;

    // 0x142718abd: mov r15, rsi
    r15 = v5351;

    // 0x142718ac4: add r14, r11
    r14 = t77;

    // 0x142718ac7: add r14, rcx
    r14 = v5492;

    // 0x142718ad4: sub rax, r14
    rax = t78;

    // 0x142718ad7: add rdi, qword ptr [rbp - 0x68]
    rdi = t79;

    // 0x142718adb: add rdi, qword ptr [rbp - 0x90]
    rdi = t80;

    // 0x142718ae2: add rdi, r11
    rdi = t81;

    // 0x142718ae5: add rdi, rcx
    rdi = v5534;

    // 0x142718aef: mov r14, rcx
    r14 = v5550;

    // 0x142718afc: add rdi, rcx
    rdi = t82;

    // 0x142718aff: add rdi, rax
    rdi = v5560;

    // 0x142718b06: mov r10, r9
    r10 = v5246;

    // 0x142718b09: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3789;

    // 0x142718b0d: sub rbx, r9
    rbx = v5589;

    // 0x142718b10: mov r11, qword ptr [rbp - 0x38]
    r11 = v3597;

    // 0x142718b14: or r11, qword ptr [rbp - 8]
    r11 = v5599;

    // 0x142718b18: imul r11, rbx
    r11 = t83;

    // 0x142718b26: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x142718b2d: lea rax, [r10 + r11]
    rax = v5608;

    // 0x142718b31: sub rcx, rax
    rcx = t84;

    // 0x142718b3e: add rdx, rcx
    rdx = t85;

    // 0x142718b41: mov r12, qword ptr [rbp - 0x78]
    r12 = v4734;

    // 0x142718b45: imul rdx, r12
    rdx = v5635;

    // 0x142718b52: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3895;

    // 0x142718b59: mov rsi, r8
    rsi = v5666;

    // 0x142718b5f: add r11, rdx
    r11 = t86;

    // 0x142718b62: sub rbx, r11
    rbx = t87;

    // 0x142718b65: sub rsi, rax
    rsi = t88;

    // 0x142718b68: sub rsi, rdx
    rsi = t89;

    // 0x142718b6b: add rdx, rax
    rdx = t90;

    // 0x142718b6e: mov rcx, rbx
    rcx = v5685;

    // 0x142718b71: mov rax, rbx
    rax = v5685;

    // 0x142718b74: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4905;

    // 0x142718b7c: sub rsi, rax
    rsi = v5701;

    // 0x142718b7f: sub rcx, rax
    rcx = v5717;

    // 0x142718b82: add rdx, rax
    rdx = v5709;

    // 0x142718b85: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5727;

    // 0x142718b8a: sub rcx, rsi
    rcx = t91;

    // 0x142718b8d: add rdx, rsi
    rdx = t92;

    // 0x142718b90: mov rsi, r14
    rsi = v5556;

    // 0x142718b97: or r15, r14
    r15 = v5556;

    // 0x142718ba2: add rdx, rcx
    rdx = v5763;

    // 0x142718bb2: or r11, qword ptr [rbp - 0x108]
    r11 = v2813;

    // 0x142718bb9: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3802;

    // 0x142718bc0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3867;

    // 0x142718bc7: sub r14, rax
    r14 = t93;

    // 0x142718bca: or r11, r15
    r11 = v5784;

    // 0x142718bd1: add r14, rax
    r14 = v5836;

    // 0x142718bde: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3815;

    // 0x142718bed: add rax, rcx
    rax = v5867;

    // 0x142718bfa: mov rsi, r8
    rsi = v5666;

    // 0x142718c18: or rcx, rsi
    rcx = v5936;

    // 0x142718c1b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3828;

    // 0x142718c22: sub rsi, rcx
    rsi = v5950;

    // 0x142718c29: add rsi, rcx
    rsi = v5943;

    // 0x142718c2c: mov r8, rsi
    r8 = v5964;

    // 0x142718c2f: mov r13, qword ptr [rbp - 0x30]
    r13 = v2845;

    // 0x142718c33: sub r13, r10
    r13 = v5974;

    // 0x142718c38: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4400;

    // 0x142718c4b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3574;

    // 0x142718c52: or rsi, qword ptr [rbp - 0x100]
    rsi = t94;

    // 0x142718c59: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x142718c5d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5568;

    // 0x142718c77: mov r14, rsi
    r14 = v6018;

    // 0x142718c7a: setne cl
    rcx = t95;

    // 0x142718c7d: and ebx, ecx
    rbx = t96;

    // 0x142718c7f: mov rax, r12
    rax = v5643;

    // 0x142718c82: or rax, rbx
    rax = t97;

    // 0x142718c85: or rax, rdi
    rax = v6091;

    // 0x142718c99: sub rcx, r10
    rcx = v6111;

    // 0x142718c9c: sub rcx, rax
    rcx = v6118;

    // 0x142718cac: mov rcx, r13
    rcx = v5976;

    // 0x142718caf: sub rcx, rax
    rcx = v6144;

    // 0x142718cb2: add rax, r10
    rax = v5587;

    // 0x142718cb5: mov r15, qword ptr [rbp - 0x28]
    r15 = v5216;

    // 0x142718cb9: imul rdx, r15
    rdx = v6136;

    // 0x142718cbd: add rax, rdx
    rax = v6164;

    // 0x142718cc3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5784;

    // 0x142718ccb: add rcx, rax
    rcx = v6168;

    // 0x142718ce2: mov rax, qword ptr [rbp - 0xf0]
    rax = v3841;

    // 0x142718ce9: sub rax, r14
    rax = t98;

    // 0x142718cf6: add rcx, rax
    rcx = t99;

    // 0x142718cfd: mov r8, qword ptr [rbp - 0x120]
    r8 = v3202;

    // 0x142718d04: add r8, r10
    r8 = v6249;

    // 0x142718d11: add r10, qword ptr [rbp - 0xe8]
    r10 = t100;

    // 0x142718d18: mov r12, qword ptr [rbp - 0x38]
    r12 = v3597;

    // 0x142718d1c: imul r10, r12
    r10 = t101;

    // 0x142718d20: mov rax, qword ptr [rbp - 0x60]
    rax = v2994;

    // 0x142718d24: lea r9, [rax + r10]
    r9 = t102;

    // 0x142718d28: mov rax, qword ptr [rbp - 0xb8]
    rax = v4493;

    // 0x142718d2f: sub rax, r9
    rax = t103;

    // 0x142718d3c: add rcx, rax
    rcx = t104;

    // 0x142718d3f: mov rax, qword ptr [rbp - 8]
    rax = v4422;

    // 0x142718d47: mov rdi, rcx
    rdi = v6301;

    // 0x142718d58: imul rdx, r12
    rdx = t105;

    // 0x142718d66: add r12, rdx
    r12 = t106;

    // 0x142718d71: mov rcx, r8
    rcx = v6251;

    // 0x142718d74: mov rax, qword ptr [rbp - 0x78]
    rax = v4734;

    // 0x142718d78: imul rcx, rax
    rcx = v6349;

    // 0x142718d7c: add r9, rdi
    r9 = v6277;

    // 0x142718d89: sub rdi, r9
    rdi = t107;

    // 0x142718d8c: imul rdi, rax
    rdi = v6367;

    // 0x142718d90: sub rdx, r12
    rdx = v6320;

    // 0x142718d9d: add r13, rdx
    r13 = t108;

    // 0x142718da0: imul r13, rax
    r13 = v6389;

    // 0x142718da4: or rax, r15
    rax = v6351;

    // 0x142718da7: mov r12, qword ptr [rbp - 0x70]
    r12 = v4905;

    // 0x142718dab: or rax, r12
    rax = v6401;

    // 0x142718dae: or rax, rsi
    rax = v6410;

    // 0x142718db1: or rax, rbx
    rax = t109;

    // 0x142718db4: imul rax, qword ptr [rbp - 0x18]
    rax = t110;

    // 0x142718dc6: add rbx, rax
    rbx = t111;

    // 0x142718dc9: mov r14, qword ptr [rbp - 0x40]
    r14 = v2673;

    // 0x142718dd4: mov rax, qword ptr [rbp - 0x118]
    rax = v3854;

    // 0x142718ddb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3882;

    // 0x142718de2: sub rax, rsi
    rax = v6466;

    // 0x142718de9: add rax, rsi
    rax = v6468;

    // 0x142718dfd: mov rax, qword ptr [rbp - 0x128]
    rax = v3187;

    // 0x142718e04: imul r14, rax
    r14 = t112;

    // 0x142718e15: imul rsi, rax
    rsi = t113;

    // 0x142718e19: add r14, rcx
    r14 = t114;

    // 0x142718e1c: sub rsi, rcx
    rsi = t115;

    // 0x142718e1f: sub r8, rcx
    r8 = t116;

    // 0x142718e22: mov rcx, r8
    rcx = v6538;

    // 0x142718e25: mov r8, qword ptr [rbp - 0x58]
    r8 = v5404;

    // 0x142718e29: sub r8, r9
    r8 = t117;

    // 0x142718e2c: neg r9
    r9 = t118;

    // 0x142718e2f: mov rax, r9
    rax = v6558;

    // 0x142718e32: sub rax, qword ptr [rbp - 0x68]
    rax = t119;

    // 0x142718e36: sub rax, rdi
    rax = t120;

    // 0x142718e43: add r11, rax
    r11 = t121;

    // 0x142718e4a: sub rdx, r13
    rdx = t122;

    // 0x142718e57: add rbx, rdx
    rbx = t123;

    // 0x142718e62: add r14, r12
    r14 = v6522;

    // 0x142718e65: sub rcx, r12
    rcx = v6546;

    // 0x142718e68: sub rsi, r12
    rsi = v6530;

    // 0x142718e6b: imul rcx, r15
    rcx = v6632;

    // 0x142718e6f: add r14, rcx
    r14 = t124;

    // 0x142718e72: sub rsi, rcx
    rsi = t125;

    // 0x142718e7a: add rsi, r14
    rsi = v6652;

    // 0x142718e7d: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x142718e89: sub r8, rdi
    r8 = t126;

    // 0x142718e8c: sub r8, r11
    r8 = v6693;

    // 0x142718e99: add rax, r8
    rax = t127;

    // 0x142718e9c: add r11, rdi
    r11 = v6375;

    // 0x142718e9f: mov r14, qword ptr [rbp - 0x50]
    r14 = v5351;

    // 0x142718ea7: sub r9, r11
    r9 = t128;

    // 0x142718eaa: sub r9, rax
    r9 = v6733;

    // 0x142718eb7: add rcx, r9
    rcx = t129;

    // 0x142718eba: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3776;

    // 0x142718ebe: mov r9, qword ptr [rbp - 0x60]
    r9 = v2994;

    // 0x142718ec2: add r10, rdi
    r10 = t130;

    // 0x142718ec5: add r10, r9
    r10 = t131;

    // 0x142718ec8: add r10, qword ptr [rbp - 0x30]
    r10 = v6771;

    // 0x142718ecc: add r10, r11
    r10 = t132;

    // 0x142718ecf: add r10, rax
    r10 = v6787;

    // 0x142718edc: add rax, r10
    rax = t133;

    // 0x142718edf: mov r10, qword ptr [rbp - 0x48]
    r10 = v5556;

    // 0x142718ee7: add rax, rcx
    rax = v6805;

    // 0x142718f18: imul rcx, qword ptr [rbp - 0x38]
    rcx = t134;

    // 0x142718f1d: sub rdx, rbx
    rdx = v6598;

    // 0x142718f2a: add rax, rdx
    rax = t135;

    // 0x142718f2d: imul rax, r15
    rax = v6883;

    // 0x142718f31: sub rdx, rax
    rdx = t136;

    // 0x142718f3e: add rsi, rdx
    rsi = t137;

    // 0x142718f41: add rsi, 0x1917c
    rsi = t138;

    // 0x142718f4c: sub rdx, rsi
    rdx = v6895;

    // 0x142718f59: add r8, rdx
    r8 = t139;

    // 0x142718f60: add rcx, r9
    rcx = t140;

    // 0x142718f63: add rcx, qword ptr [rbp - 8]
    rcx = v6947;

    // 0x142718f67: add rcx, r13
    rcx = t141;

    // 0x142718f6a: add rcx, rbx
    rcx = v6963;

    // 0x142718f6d: add rcx, rax
    rcx = t142;

    // 0x142718f70: add rcx, rsi
    rcx = v6979;

    // 0x142718f73: add rcx, r8
    rcx = v6987;

    // 0x142718f80: add rax, rcx
    rax = t143;

    // 0x142718f83: add rax, qword ptr [rbp - 0x10]
    rax = t144;

    // 0x142718f8e: pop rbp
    rbp = v2057;

    // 0x140462e91: mov rsp, r12
    rsp = v6680;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5806;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5857;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5877;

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
    r9 = v5972;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6190;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6445;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6482;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6672;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7053;

    // 0x14014ff7b: mov rax, rcx
    rax = v7047;

    // 0x14014ff88: mov r10, rsi
    r10 = v7181;

    // 0x14014ff8b: imul r10, r8
    r10 = t145;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7189;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t146;

    // 0x14014ff96: mov rcx, r10
    rcx = v7189;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t147;

    // 0x14014ff9d: shr rbx, cl
    rbx = t148;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7103;

    // 0x14014ffa3: xor rbx, r10
    rbx = t149;

    // 0x14014ffa6: imul rbx, r8
    rbx = t150;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t151;

    // 0x14014ffad: shl rax, 0x30
    rax = t152;

    // 0x14014ffb1: or rax, r9
    rax = v7238;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t153;

    // 0x14014ffc9: neg rcx
    rcx = t154;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t155;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t156;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t157;

    // 0x14014fff8: imul rdx, rbx
    rdx = t158;

    // 0x140150003: sub r9, rdx
    r9 = t159;

    // 0x140150006: mov rdx, rax
    rdx = v7245;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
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

    // 0x140489e96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ee3e1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ee3f2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427181d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427181f7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x143b00512025a1fb;

    // 0x1427181fd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2813;

    // 0x142718211: cmp r14, rax
    *(bytes<0>*)<sym> = 0x143b00512025a1fc;

    // 0x14271823a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2860;

    // 0x142718258: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2901;

    // 0x142718278: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x14271828f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x14271829b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2994;

    // 0x1427182d2: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2843;

    // 0x1427182fb: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2845;

    // 0x142718303: cmp rbx, rax
    *(bytes<0>*)<sym> = v3107;

    // 0x142718336: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t244;
    *(uint8_t*)0x7fff001fed0e = t245;
    *(uint8_t*)0x7fff001fed0d = t246;
    *(uint8_t*)0x7fff001fed0c = t247;
    *(uint8_t*)0x7fff001fed0b = t248;
    *(uint8_t*)0x7fff001fed0a = t249;
    *(uint8_t*)0x7fff001fed09 = t250;
    *(uint64_t*)0x7fff001fed08 = v3187;

    // 0x14271834b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t251;
    *(uint8_t*)0x7fff001fed16 = t252;
    *(uint8_t*)0x7fff001fed15 = t253;
    *(uint8_t*)0x7fff001fed14 = t254;
    *(uint8_t*)0x7fff001fed13 = t255;
    *(uint8_t*)0x7fff001fed12 = t256;
    *(uint8_t*)0x7fff001fed11 = t257;
    *(uint64_t*)0x7fff001fed10 = v3202;

    // 0x142718358: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x142718370: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142718373: adc eax, ecx
    *(bytes<0>*)<sym> = t258;

    // 0x142718425: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t259;
    *(uint8_t*)0x7fff001fed36 = t260;
    *(uint8_t*)0x7fff001fed35 = t261;
    *(uint8_t*)0x7fff001fed34 = t262;
    *(uint8_t*)0x7fff001fed33 = t263;
    *(uint8_t*)0x7fff001fed32 = t264;
    *(uint8_t*)0x7fff001fed31 = t265;
    *(uint64_t*)0x7fff001fed30 = v3494;

    // 0x14271846b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t266;
    *(uint8_t*)0x7fff001fed3e = t267;
    *(uint8_t*)0x7fff001fed3d = t268;
    *(uint8_t*)0x7fff001fed3c = t269;
    *(uint8_t*)0x7fff001fed3b = t270;
    *(uint8_t*)0x7fff001fed3a = t271;
    *(uint8_t*)0x7fff001fed39 = t272;
    *(uint64_t*)0x7fff001fed38 = v3574;

    // 0x14271847a: and ecx, ebx
    *(bytes<0>*)<sym> = t273;

    // 0x14271847c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t274;
    *(uint8_t*)0x7fff001fedfe = t275;
    *(uint8_t*)0x7fff001fedfd = t276;
    *(uint8_t*)0x7fff001fedfc = t277;
    *(uint8_t*)0x7fff001fedfb = t278;
    *(uint8_t*)0x7fff001fedfa = t279;
    *(uint8_t*)0x7fff001fedf9 = t280;
    *(uint64_t*)0x7fff001fedf8 = v3597;

    // 0x142718497: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x61e9c5e4d060324c;

    // 0x142718510: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x97;
    *(uint8_t*)0x7fff001fedce = 0xf2;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0x15;
    *(uint8_t*)0x7fff001fedcb = 0xcc;
    *(uint8_t*)0x7fff001fedca = 0x34;
    *(uint8_t*)0x7fff001fedc9 = 0xd7;
    *(uint64_t*)0x7fff001fedc8 = v3776;

    // 0x142718518: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t281;
    *(uint8_t*)0x7fff001fee16 = t282;
    *(uint8_t*)0x7fff001fee15 = t283;
    *(uint8_t*)0x7fff001fee14 = t284;
    *(uint8_t*)0x7fff001fee13 = t285;
    *(uint8_t*)0x7fff001fee12 = t286;
    *(uint8_t*)0x7fff001fee11 = t287;
    *(uint64_t*)0x7fff001fee10 = v3789;

    // 0x142718520: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t288;
    *(uint8_t*)0x7fff001fed6e = t289;
    *(uint8_t*)0x7fff001fed6d = t290;
    *(uint8_t*)0x7fff001fed6c = t291;
    *(uint8_t*)0x7fff001fed6b = t292;
    *(uint8_t*)0x7fff001fed6a = t293;
    *(uint8_t*)0x7fff001fed69 = t294;
    *(uint64_t*)0x7fff001fed68 = v3802;

    // 0x14271852b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3815;

    // 0x142718539: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t295;
    *(uint8_t*)0x7fff001fed56 = t296;
    *(uint8_t*)0x7fff001fed55 = t297;
    *(uint8_t*)0x7fff001fed54 = t298;
    *(uint8_t*)0x7fff001fed53 = t299;
    *(uint8_t*)0x7fff001fed52 = t300;
    *(uint8_t*)0x7fff001fed51 = t301;
    *(uint64_t*)0x7fff001fed50 = v3828;

    // 0x142718547: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t302;
    *(uint8_t*)0x7fff001fed46 = t303;
    *(uint8_t*)0x7fff001fed45 = t304;
    *(uint8_t*)0x7fff001fed44 = t305;
    *(uint8_t*)0x7fff001fed43 = t306;
    *(uint8_t*)0x7fff001fed42 = t307;
    *(uint8_t*)0x7fff001fed41 = t308;
    *(uint64_t*)0x7fff001fed40 = v3841;

    // 0x142718555: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t309;
    *(uint8_t*)0x7fff001fed1e = t310;
    *(uint8_t*)0x7fff001fed1d = t311;
    *(uint8_t*)0x7fff001fed1c = t312;
    *(uint8_t*)0x7fff001fed1b = t313;
    *(uint8_t*)0x7fff001fed1a = t314;
    *(uint8_t*)0x7fff001fed19 = t315;
    *(uint64_t*)0x7fff001fed18 = v3854;

    // 0x142718563: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t316;
    *(uint8_t*)0x7fff001fed76 = t317;
    *(uint8_t*)0x7fff001fed75 = t318;
    *(uint8_t*)0x7fff001fed74 = t319;
    *(uint8_t*)0x7fff001fed73 = t320;
    *(uint8_t*)0x7fff001fed72 = t321;
    *(uint8_t*)0x7fff001fed71 = t322;
    *(uint64_t*)0x7fff001fed70 = v3867;

    // 0x142718572: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3882;

    // 0x14271857d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3895;

    // 0x142718590: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3914;

    // 0x142718612: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4045;

    // 0x142718620: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t323;
    *(uint8_t*)0x7fff001fed4e = t324;
    *(uint8_t*)0x7fff001fed4d = t325;
    *(uint8_t*)0x7fff001fed4c = t326;
    *(uint8_t*)0x7fff001fed4b = t327;
    *(uint8_t*)0x7fff001fed4a = t328;
    *(uint8_t*)0x7fff001fed49 = t329;
    *(uint64_t*)0x7fff001fed48 = v4075;

    // 0x1427186d6: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4282;

    // 0x1427186f4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0xfe;
    *(uint8_t*)0x7fff001fed8d = 0xb7;
    *(uint8_t*)0x7fff001fed8c = 0x77;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0xee;
    *(uint8_t*)0x7fff001fed89 = 0xad;
    *(uint64_t*)0x7fff001fed88 = v4320;

    // 0x14271873b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x90;
    *(uint8_t*)0x7fff001fed96 = 0x46;
    *(uint8_t*)0x7fff001fed95 = 0x7b;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0xfb;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0x86;
    *(uint64_t*)0x7fff001fed90 = v4400;

    // 0x14271874f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4422;

    // 0x142718782: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x32;
    *(uint8_t*)0x7fff001fed7e = 0xf7;
    *(uint8_t*)0x7fff001fed7d = 0xba;
    *(uint8_t*)0x7fff001fed7c = 0xf3;
    *(uint8_t*)0x7fff001fed7b = 0xcd;
    *(uint8_t*)0x7fff001fed7a = 0x6;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint64_t*)0x7fff001fed78 = v4493;

    // 0x142718857: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4734;

    // 0x1427188b4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb71565d1cceb502c;

    // 0x1427188e7: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4905;

    // 0x1427188f5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb7;
    *(uint8_t*)0x7fff001fed5e = 0xc0;
    *(uint8_t*)0x7fff001fed5d = 0x4e;
    *(uint8_t*)0x7fff001fed5c = 0xa5;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0xb3;
    *(uint8_t*)0x7fff001fed59 = 0x5a;
    *(uint64_t*)0x7fff001fed58 = v4934;

    // 0x142718905: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t330;
    *(uint8_t*)0x7fff001fedae = t331;
    *(uint8_t*)0x7fff001fedad = t332;
    *(uint8_t*)0x7fff001fedac = t333;
    *(uint8_t*)0x7fff001fedab = t334;
    *(uint8_t*)0x7fff001fedaa = t335;
    *(uint8_t*)0x7fff001feda9 = t336;
    *(uint64_t*)0x7fff001feda8 = v4766;

    // 0x1427189ce: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v5191;

    // 0x1427189ea: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5216;

    // 0x142718a2d: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5286;

    // 0x142718a4b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x47c29aee08680bef;

    // 0x142718a8e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x99;
    *(uint8_t*)0x7fff001fedde = 0x11;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0x3b;
    *(uint8_t*)0x7fff001feddb = 0x47;
    *(uint8_t*)0x7fff001fedda = 0xbe;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v5404;

    // 0x142718ac0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5351;

    // 0x142718b02: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
    *(uint64_t*)0x7fff001fee20 = v5568;

    // 0x142718b93: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5556;

    // 0x142718b9e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5784;

    // 0x142718c61: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t351;
    *(uint8_t*)0x7fff001fee46 = t352;
    *(uint8_t*)0x7fff001fee45 = t353;
    *(uint8_t*)0x7fff001fee44 = t354;
    *(uint8_t*)0x7fff001fee43 = t355;
    *(uint8_t*)0x7fff001fee42 = t356;
    *(uint8_t*)0x7fff001fee41 = t357;
    *(uint64_t*)0x7fff001fee40 = v6020;

    // 0x142718c64: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v5806;

    // 0x142718c68: mov qword ptr [rsi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
    *(uint64_t*)0x7fff001fee70 = v5857;

    // 0x142718c6c: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5877;

    // 0x142718c70: mov qword ptr [rsi + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v5972;

    // 0x142718c7d: and ebx, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x142718cce: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v6190;

    // 0x142718cf9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v6230;

    // 0x142718d4a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6301;

    // 0x142718d6d: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6334;

    // 0x142718dcd: mov qword ptr [r14 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t380;
    *(uint8_t*)0x7fff001fef3e = t381;
    *(uint8_t*)0x7fff001fef3d = t382;
    *(uint8_t*)0x7fff001fef3c = t383;
    *(uint8_t*)0x7fff001fef3b = t384;
    *(uint8_t*)0x7fff001fef3a = t385;
    *(uint8_t*)0x7fff001fef39 = t386;
    *(uint64_t*)0x7fff001fef38 = v6445;

    // 0x142718dec: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v6482;

    // 0x142718e81: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
    *(uint64_t*)0x7fff001fefb0 = v6672;

    // 0x142718eea: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t394;
    *(uint8_t*)0x7fff001fefde = t395;
    *(uint8_t*)0x7fff001fefdd = t396;
    *(uint8_t*)0x7fff001fefdc = t397;
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint64_t*)0x7fff001fefd8 = v6819;

    // 0x142718f06: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6848;

    // 0x140462e94: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140462e99;

    // 0x140462ea1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x140462ea5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t401;
    *(uint8_t*)0x7fff001feff6 = t402;
    *(uint8_t*)0x7fff001feff5 = t403;
    *(uint8_t*)0x7fff001feff4 = t404;
    *(uint8_t*)0x7fff001feff3 = t405;
    *(uint8_t*)0x7fff001feff2 = t406;
    *(uint8_t*)0x7fff001feff1 = t407;
    *(uint64_t*)0x7fff001feff0 = v7059;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t408;
    *(uint8_t*)0x7fff001fefee = t409;
    *(uint8_t*)0x7fff001fefed = t410;
    *(uint8_t*)0x7fff001fefec = t411;
    *(uint8_t*)0x7fff001fefeb = t412;
    *(uint8_t*)0x7fff001fefea = t413;
    *(uint8_t*)0x7fff001fefe9 = t414;
    *(uint64_t*)0x7fff001fefe8 = v7067;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v7099;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t422;
    *(uint8_t*)0x7fff001fefde = t423;
    *(uint8_t*)0x7fff001fefdd = t424;
    *(uint8_t*)0x7fff001fefdc = t425;
    *(uint8_t*)0x7fff001fefdb = t426;
    *(uint8_t*)0x7fff001fefda = t427;
    *(uint8_t*)0x7fff001fefd9 = t428;
    *(uint64_t*)0x7fff001fefd8 = v7097;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;
```
