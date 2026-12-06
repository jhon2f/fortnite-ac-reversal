# Devirtualized pseudocode — chain driver_1403c04d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c04d6` |
| seed | `0xd79bb2a7c21aef75` |
| insns_emulated | `3480` |
| expected_insns | `996` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb884b3eae5367e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 5921 |
| stmts after lifting | 2103 |
| constant-only writes before fold | 1060 |
| constant-only writes after fold  | 1060 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.11 |

## Final register state (meta.final_regs)

```
   rax = 0xeb884b3eae5354f6
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb884b3eae5367e4
```

## CSE common sub-expressions

```
    t1 = (v3012 ^ v3010)
    t2 = (v3014 * v3010)
    t3 = (v3025 >> 0x3c)
    t4 = (v3034 >> 0x20)
    t5 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
    t6 = (v3043 ^ v3021)
    t7 = (v3050 * v3010)
    t8 = (v3065 ^ v3063)
    t9 = (v3067 * v3063)
   t10 = (v3078 >> 0x3c)
   t11 = (v3087 >> 0x20)
   t12 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t13 = (v3096 ^ v3074)
   t14 = (v3103 * v3063)
   t15 = (v3110 ^ v3061)
   t16 = (v3123 ^ v3114)
   t17 = (v3134 ^ v3132)
   t18 = (v3136 * v3132)
   t19 = (v3147 >> 0x3c)
   t20 = (v3156 >> 0x20)
   t21 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t22 = (v3165 ^ v3143)
   t23 = (v3172 * v3132)
   t24 = (v3179 ^ v3121)
   t25 = (v3205 ^ v3203)
   t26 = (v3207 * v3203)
   t27 = (v3218 >> 0x3c)
   t28 = (v3227 >> 0x20)
   t29 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
   t30 = (v3243 ^ v3183)
   t31 = (v3245 | v3125)
   t32 = (v3236 ^ v3214)
   t33 = (v3259 * v3203)
   t34 = (v3266 ^ v3190)
   t35 = (v3277 ^ v3270)
   t36 = (v3279 | v3252)
   t37 = concat(0x0, ((v3307 == 1) ? 0x1 : 0x0))
   t38 = (v3315 ^ v3313)
   t39 = (v3317 * v3313)
   t40 = (v3328 >> 0x3c)
   t41 = (v3337 >> 0x20)
   t42 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t43 = (v3346 ^ v3324)
   t44 = (v3353 * v3313)
   t45 = (v3366 ^ v3364)
   t46 = (v3368 * v3364)
   t47 = (v3379 >> 0x3c)
   t48 = (v3388 >> 0x20)
   t49 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t50 = (v3397 ^ v3375)
   t51 = (v3404 * v3364)
   t52 = (v3411 ^ v3360)
   t53 = (v3422 ^ v3415)
   t54 = (v3433 ^ v3431)
   t55 = (v3446 * v3431)
   t56 = (v3457 >> 0x3c)
   t57 = (v3466 >> 0x20)
   t58 = (v3468 >> (zext<64>(extract<7:0>(v3459)) & 0x3f))
   t59 = (v3475 ^ v3453)
   t60 = (v3482 * v3431)
   t61 = (v3489 ^ v3360)
   t62 = (v2792 ^ v3511)
   t63 = (v3513 * v3511)
   t64 = (v3524 >> 0x3c)
   t65 = (v3533 >> 0x20)
   t66 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
   t67 = (v3549 ^ v3493)
   t68 = (v3551 | v3424)
   t69 = (v3542 ^ v3520)
   t70 = (v3565 * v3511)
   t71 = (v3572 ^ v3360)
   t72 = (v3583 ^ v3576)
   t73 = zext<?>(v3603)
   t74 = (v3585 | v3558)
   t75 = concat(0x0, ((v3638 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3644)
   t77 = (v3687 | v3674)
   t78 = (v3734 | v3689)
   t79 = (v3759 * v3741)
   t80 = (v3765 + v3761)
   t81 = (v3997 & v4008)
   t82 = (v4008 >> 0x22)
   t83 = zext<?>(v4087)
   t84 = (v4100 >> 0x1b)
   t85 = (v3775 * v2059)
   t86 = zext<?>(v4171)
   t87 = zext<?>(v4179)
   t88 = (v4187 >> 0x1c)
   t89 = zext<?>(v4214)
   t90 = concat(0x0, (((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4257)
   t92 = zext<?>(v4268)
   t93 = zext<?>(v4292)
   t94 = (v4284 << 0x1c)
   t95 = (v4180 | v4300)
   t96 = (v4068 >> 0x38)
   t97 = concat(0x0, (((~(v4374) & ~(v4378)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4382)
   t99 = concat(extract<63:8>(v4383), ((v4396 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0)) | (((~(v4374) & ~(v4378)) == 1) ? 0x1 : 0x0)))
  t102 = concat(extract<63:8>(v4269), 0x0)
  t103 = concat(extract<63:8>(v4475), (extract<7:0>(v4475) + (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0)) | (((~(v4374) & ~(v4378)) == 1) ? 0x1 : 0x0))))
  t104 = (v4491 & v4307)
  t105 = zext<?>(v4509)
  t106 = (v4510 << 0x38)
  t107 = (v4493 | v4512)
  t108 = (v4526 + v4661)
  t109 = (v4661 - v5376)
  t110 = (v5376 + v4640)
  t111 = (v5396 + v5394)
  t112 = (v5378 + v5363)
  t113 = (v5398 + v5416)
  t114 = (v5984 ^ v5982)
  t115 = (v5986 * v5982)
  t116 = (v5997 >> 0x3c)
  t117 = (v6006 >> 0x20)
  t118 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t119 = (v6015 ^ v5993)
  t120 = (v6031 ^ v6029)
  t121 = (v6033 * v6029)
  t122 = (v6044 >> 0x3c)
  t123 = (v6053 >> 0x20)
  t124 = (v6055 >> (zext<64>(extract<7:0>(v6046)) & 0x3f))
  t125 = (v6022 * v5982)
  t126 = (v6062 ^ v6040)
  t127 = (v6073 * v6029)
  t128 = (v6080 ^ v6069)
  t129 = (v6093 ^ v6091)
  t130 = (v6095 * v6091)
  t131 = (v6106 >> 0x3c)
  t132 = (v6115 >> 0x20)
  t133 = (v6117 >> (zext<64>(extract<7:0>(v6108)) & 0x3f))
  t134 = (v6131 ^ v6084)
  t135 = (v6124 ^ v6102)
  t136 = (v6140 * v6091)
  t137 = (v6147 ^ v6069)
  t138 = (v6158 ^ v6151)
  t139 = (v6160 | v6133)
  t140 = concat(extract<63:8>(v6213), ((v6218 == 1) ? 0x1 : 0x0))
  t141 = (v6224 ^ v6222)
  t142 = (v6226 * v6222)
  t143 = (v6237 >> 0x3c)
  t144 = (v6246 >> 0x20)
  t145 = (v6248 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t146 = concat(extract<63:8>(v6213), (((v6218 == 1) ? 0x1 : 0x0) & 0x1))
  t147 = (v6255 ^ v6233)
  t148 = (v6269 * v6222)
  t149 = (v6276 ^ v6069)
  t150 = concat(0x0, ((v6295 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v6302)
  t152 = zext<?>(v6305)
  t153 = (v5208 - v5251)
  t154 = (v6336 | v6343)
  t155 = (v6345 | v6352)
  t156 = (v6354 | v6313)
  t157 = (v6326 * v6374)
  t158 = (v6381 + v5251)
  t159 = (v5251 ^ v6404)
  t160 = (v6406 * v6404)
  t161 = (v6417 >> 0x3c)
  t162 = (v6426 >> 0x20)
  t163 = (v6428 >> (zext<64>(extract<7:0>(v6419)) & 0x3f))
  t164 = (v6435 ^ v6413)
  t165 = (v6442 * v6404)
  t166 = (v6449 ^ v6069)
  t167 = (v6479 - v6471)
  t168 = (v6489 + v6481)
  t169 = (v6503 ^ v6499)
  t170 = (v6505 * v6499)
  t171 = (v6516 >> 0x3c)
  t172 = (v6525 >> 0x20)
  t173 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t174 = (v6491 * v6361)
  t175 = (v6541 + v6471)
  t176 = (v6534 ^ v6512)
  t177 = (v6553 * v6499)
  t178 = (v6560 ^ v3121)
  t179 = (v6571 - v6545)
  t180 = (v6596 - v6545)
  t181 = (v6598 - v6581)
  t182 = (v6616 ^ v6614)
  t183 = (v6618 * v6614)
  t184 = (v6629 >> 0x3c)
  t185 = (v6638 >> 0x20)
  t186 = (v6640 >> (zext<64>(extract<7:0>(v6631)) & 0x3f))
  t187 = (v6654 + v6606)
  t188 = (v6647 ^ v6625)
  t189 = (v6664 * v6614)
  t190 = (v6671 ^ v3360)
  t191 = (v6656 * v6343)
  t192 = (v6581 + v6682)
  t193 = (v6686 + v6545)
  t194 = (v6696 - v6545)
  t195 = (v6698 - v6581)
  t196 = (v6706 - v6682)
  t197 = (v6722 - v6688)
  t198 = (v6714 - v6732)
  t199 = (v6744 + v6736)
  t200 = (v6688 + v5182)
  t201 = (v6754 + v6732)
  t202 = (v6770 + v6762)
  t203 = (v6746 * v3645)
  t204 = (v6772 + v6780)
  t205 = (v6855 - v6847)
  t206 = (v6865 | v6324)
  t207 = (v6867 | v6874)
  t208 = (v6857 * v6876)
  t209 = (v6501 - v6847)
  t210 = (v6847 + v6883)
  t211 = (v6889 - v6883)
  t212 = (v6905 * v6352)
  t213 = (v6913 + v6897)
  t214 = (v6977 & v6987)
  t215 = (v6966 >> 0x29)
  t216 = zext<?>(v7021)
  t217 = zext<?>(v7037)
  t218 = zext<?>(v7061)
  t219 = (v7062 << 0x29)
  t220 = (v7084 - v7077)
  t221 = (v7086 * v6374)
  t222 = (v7094 + v7077)
  t223 = -(v7156)
  t224 = (v7158 * v7135)
  t225 = (v7166 + v7156)
  t226 = -(v7170)
  t227 = (v7170 + v7188)
  t228 = (v7192 - v7188)
  t229 = (v7208 * v7216)
  t230 = (v7224 - v7200)
  t231 = (v7226 - v7200)
  t232 = (v7200 + v7218)
  t233 = (v7230 - v7218)
  t234 = (v7238 - v7218)
  t235 = (v7246 + v7270)
  t236 = (v7262 - v7270)
  t237 = (v7282 * v7290)
  t238 = (v7292 + v7274)
  t239 = (v7315 * v3741)
  t240 = (v7321 + v7317)
  t241 = (v7323 * v5238)
  t242 = (v7404 - v7396)
  t243 = (v7406 * v6887)
  t244 = (v7396 + v7414)
  t245 = (v7427 - v7414)
  t246 = (v7451 + v7443)
  t247 = (v7453 * v3689)
  t248 = (v7461 + v7435)
  t249 = (v7486 - v7484)
  t250 = (v7496 + v7488)
  t251 = (v7498 * v6874)
  t252 = (v7506 + v7484)
  t253 = (v7518 - v7510)
  t254 = (v6564 - v7510)
  t255 = (v7532 - v7528)
  t256 = (v7548 + v7540)
  t257 = (v7550 * v7216)
  t258 = (v6675 - v7510)
  t259 = (v7562 - v7528)
  t260 = (v7570 - v7558)
  t261 = (v7586 + v7578)
  t262 = (v7510 + v5182)
  t263 = (v7596 + v7528)
  t264 = (v7604 + v7558)
  t265 = (v7620 + v7612)
  t266 = (v7588 * v7290)
  t267 = (v7622 + v7630)
  t268 = (v7691 * v6874)
  t269 = (v7681 - v7699)
  t270 = (v7711 + v7703)
  t271 = (v7703 - v7721)
  t272 = (v7733 + v7725)
  t273 = (v7735 * v7216)
  t274 = (v7725 - v7743)
  t275 = (v7755 + v7747)
  t276 = (v7747 - v7765)
  t277 = (v7777 + v7769)
  t278 = (v7779 * v7290)
  t279 = (v7799 + v7699)
  t280 = (v7807 + v7721)
  t281 = (v7815 + v7743)
  t282 = (v7823 + v7765)
  t283 = (v7831 + v7787)
  t284 = (v7847 + v7839)
  t285 = (v7849 + v6784)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v3121)
  t371 = extract<55:48>(v3121)
  t372 = extract<47:40>(v3121)
  t373 = extract<39:32>(v3121)
  t374 = extract<31:24>(v3121)
  t375 = extract<23:16>(v3121)
  t376 = extract<15:8>(v3121)
  t377 = extract<63:56>(v2792)
  t378 = extract<55:48>(v2792)
  t379 = extract<47:40>(v2792)
  t380 = extract<39:32>(v2792)
  t381 = extract<31:24>(v2792)
  t382 = extract<23:16>(v2792)
  t383 = extract<15:8>(v2792)
  t384 = extract<63:56>(v3360)
  t385 = extract<55:48>(v3360)
  t386 = extract<47:40>(v3360)
  t387 = extract<39:32>(v3360)
  t388 = extract<31:24>(v3360)
  t389 = extract<23:16>(v3360)
  t390 = extract<15:8>(v3360)
  t391 = (extract<31:0>(v3311) & 0x1)
  t392 = extract<63:56>(v3604)
  t393 = extract<55:48>(v3604)
  t394 = extract<47:40>(v3604)
  t395 = extract<39:32>(v3604)
  t396 = extract<31:24>(v3603)
  t397 = extract<23:16>(v3603)
  t398 = extract<15:8>(v3603)
  t399 = (extract<31:0>(v3642) & 0x1)
  t400 = extract<63:56>(v3645)
  t401 = extract<55:48>(v3645)
  t402 = extract<47:40>(v3645)
  t403 = extract<39:32>(v3645)
  t404 = extract<31:24>(v3644)
  t405 = extract<23:16>(v3644)
  t406 = extract<15:8>(v3644)
  t407 = extract<63:56>(v3689)
  t408 = extract<55:48>(v3689)
  t409 = extract<47:40>(v3689)
  t410 = extract<39:32>(v3689)
  t411 = extract<31:24>(v3689)
  t412 = extract<23:16>(v3689)
  t413 = extract<15:8>(v3689)
  t414 = extract<63:56>(v3741)
  t415 = extract<55:48>(v3741)
  t416 = extract<47:40>(v3741)
  t417 = extract<39:32>(v3741)
  t418 = extract<31:24>(v3741)
  t419 = extract<23:16>(v3741)
  t420 = extract<15:8>(v3741)
  t421 = extract<31:0>(v4068)
  t422 = extract<63:56>(v4125)
  t423 = extract<55:48>(v4125)
  t424 = extract<47:40>(v4125)
  t425 = extract<39:32>(v4125)
  t426 = extract<31:24>(v4125)
  t427 = extract<23:16>(v4125)
  t428 = extract<15:8>(v4125)
  t429 = (v4087 & 0xfffffff)
  t430 = extract<31:0>(v4189)
  t431 = -(v4171)
  t432 = (v4214 + extract<31:0>(v4238))
  t433 = (v4257 & 0xfffffff)
  t434 = (0xfffffff & v4257)
  t435 = -(v4268)
  t436 = (extract<31:0>(v4189) + extract<31:0>(v4238))
  t437 = (v4382 & 0xfffffff)
  t438 = (extract<7:0>(v4475) + (((((~(v4232) & ~(v4236)) == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0)) | (((~(v4374) & ~(v4378)) == 1) ? 0x1 : 0x0)))
  t439 = zext<?>(v4508)
  t440 = extract<63:56>(v4519)
  t441 = extract<55:48>(v4519)
  t442 = extract<47:40>(v4519)
  t443 = extract<39:32>(v4519)
  t444 = extract<31:24>(v4519)
  t445 = extract<23:16>(v4519)
  t446 = extract<15:8>(v4519)
  t447 = extract<63:56>(v4677)
  t448 = extract<55:48>(v4677)
  t449 = extract<47:40>(v4677)
  t450 = extract<39:32>(v4677)
  t451 = extract<31:24>(v4677)
  t452 = extract<23:16>(v4677)
  t453 = extract<15:8>(v4677)
  t454 = extract<63:56>(v5195)
  t455 = extract<55:48>(v5195)
  t456 = extract<47:40>(v5195)
  t457 = extract<39:32>(v5195)
  t458 = extract<31:24>(v5195)
  t459 = extract<23:16>(v5195)
  t460 = extract<15:8>(v5195)
  t461 = extract<63:56>(v5212)
  t462 = extract<55:48>(v5212)
  t463 = extract<47:40>(v5212)
  t464 = extract<39:32>(v5212)
  t465 = extract<31:24>(v5212)
  t466 = extract<23:16>(v5212)
  t467 = extract<15:8>(v5212)
  t468 = extract<63:56>(v5225)
  t469 = extract<55:48>(v5225)
  t470 = extract<47:40>(v5225)
  t471 = extract<39:32>(v5225)
  t472 = extract<31:24>(v5225)
  t473 = extract<23:16>(v5225)
  t474 = extract<15:8>(v5225)
  t475 = extract<63:56>(v5238)
  t476 = extract<55:48>(v5238)
  t477 = extract<47:40>(v5238)
  t478 = extract<39:32>(v5238)
  t479 = extract<31:24>(v5238)
  t480 = extract<23:16>(v5238)
  t481 = extract<15:8>(v5238)
  t482 = extract<63:56>(v5253)
  t483 = extract<55:48>(v5253)
  t484 = extract<47:40>(v5253)
  t485 = extract<39:32>(v5253)
  t486 = extract<31:24>(v5253)
  t487 = extract<23:16>(v5253)
  t488 = extract<15:8>(v5253)
  t489 = extract<63:56>(v5420)
  t490 = extract<55:48>(v5420)
  t491 = extract<47:40>(v5420)
  t492 = extract<39:32>(v5420)
  t493 = extract<31:24>(v5420)
  t494 = extract<23:16>(v5420)
  t495 = extract<15:8>(v5420)
  t496 = (v6280 - v6287)
  t497 = (((v6218 == 1) ? 0x1 : 0x0) & 0x1)
  t498 = zext<?>(v6301)
  t499 = (extract<31:0>(v6299) & v6302)
  t500 = extract<63:56>(v6313)
  t501 = extract<55:48>(v6313)
  t502 = extract<47:40>(v6313)
  t503 = extract<39:32>(v6313)
  t504 = extract<31:24>(v6305)
  t505 = extract<23:16>(v6305)
  t506 = extract<15:8>(v6305)
  t507 = extract<63:56>(v6385)
  t508 = extract<55:48>(v6385)
  t509 = extract<47:40>(v6385)
  t510 = extract<39:32>(v6385)
  t511 = extract<31:24>(v6385)
  t512 = extract<23:16>(v6385)
  t513 = extract<15:8>(v6385)
  t514 = extract<63:56>(v6453)
  t515 = extract<55:48>(v6453)
  t516 = extract<47:40>(v6453)
  t517 = extract<39:32>(v6453)
  t518 = extract<31:24>(v6453)
  t519 = extract<23:16>(v6453)
  t520 = extract<15:8>(v6453)
  t521 = extract<63:56>(v6784)
  t522 = extract<55:48>(v6784)
  t523 = extract<47:40>(v6784)
  t524 = extract<39:32>(v6784)
  t525 = extract<31:24>(v6784)
  t526 = extract<23:16>(v6784)
  t527 = extract<15:8>(v6784)
  t528 = extract<63:56>(v6917)
  t529 = extract<55:48>(v6917)
  t530 = extract<47:40>(v6917)
  t531 = extract<39:32>(v6917)
  t532 = extract<31:24>(v6917)
  t533 = extract<23:16>(v6917)
  t534 = extract<15:8>(v6917)
  t535 = extract<63:56>(v6949)
  t536 = extract<55:48>(v6949)
  t537 = extract<47:40>(v6949)
  t538 = extract<39:32>(v6949)
  t539 = extract<31:24>(v6949)
  t540 = extract<23:16>(v6949)
  t541 = extract<15:8>(v6949)
  t542 = extract<31:0>(v7005)
  t543 = (extract<31:0>(v7005) + zext<?>(v7031))
  t544 = (v7037 - (v7021 + zext<?>(v7055)))
  t545 = extract<63:56>(v7098)
  t546 = extract<55:48>(v7098)
  t547 = extract<47:40>(v7098)
  t548 = extract<39:32>(v7098)
  t549 = extract<31:24>(v7098)
  t550 = extract<23:16>(v7098)
  t551 = extract<15:8>(v7098)
  t552 = extract<63:56>(v7296)
  t553 = extract<55:48>(v7296)
  t554 = extract<47:40>(v7296)
  t555 = extract<39:32>(v7296)
  t556 = extract<31:24>(v7296)
  t557 = extract<23:16>(v7296)
  t558 = extract<15:8>(v7296)
  t559 = extract<63:56>(v7331)
  t560 = extract<55:48>(v7331)
  t561 = extract<47:40>(v7331)
  t562 = extract<39:32>(v7331)
  t563 = extract<31:24>(v7331)
  t564 = extract<23:16>(v7331)
  t565 = extract<15:8>(v7331)
  t566 = extract<63:56>(v7346)
  t567 = extract<55:48>(v7346)
  t568 = extract<47:40>(v7346)
  t569 = extract<39:32>(v7346)
  t570 = extract<31:24>(v7346)
  t571 = extract<23:16>(v7346)
  t572 = extract<15:8>(v7346)
  t573 = extract<63:56>(v7465)
  t574 = extract<55:48>(v7465)
  t575 = extract<47:40>(v7465)
  t576 = extract<39:32>(v7465)
  t577 = extract<31:24>(v7465)
  t578 = extract<23:16>(v7465)
  t579 = extract<15:8>(v7465)
  t580 = extract<63:56>(v7634)
  t581 = extract<55:48>(v7634)
  t582 = extract<47:40>(v7634)
  t583 = extract<39:32>(v7634)
  t584 = extract<31:24>(v7634)
  t585 = extract<23:16>(v7634)
  t586 = extract<15:8>(v7634)
  t587 = extract<7:0>(v7925)
  t588 = (0x2 * extract<7:0>(v7925))
  t589 = (0x3 * extract<7:0>(v7925))
  t590 = (0x4 * extract<7:0>(v7925))
  t591 = (0x5 * extract<7:0>(v7925))
  t592 = (0x6 * extract<7:0>(v7925))
  t593 = (0x7 * extract<7:0>(v7925))
  t594 = (0x8 * extract<7:0>(v7925))
  t595 = (0x9 * extract<7:0>(v7925))
  t596 = (0xa * extract<7:0>(v7925))
  t597 = (0xb * extract<7:0>(v7925))
  t598 = (0xc * extract<7:0>(v7925))
  t599 = (0xd * extract<7:0>(v7925))
  t600 = (0xe * extract<7:0>(v7925))
  t601 = (0xf * extract<7:0>(v7925))
  t602 = (0x10 * extract<7:0>(v7925))
  t603 = (0x11 * extract<7:0>(v7925))
  t604 = (0x12 * extract<7:0>(v7925))
  t605 = (0x13 * extract<7:0>(v7925))
  t606 = (0x14 * extract<7:0>(v7925))
  t607 = (0x15 * extract<7:0>(v7925))
  t608 = (0x16 * extract<7:0>(v7925))
  t609 = (0x17 * extract<7:0>(v7925))
  t610 = (0x18 * extract<7:0>(v7925))
  t611 = (0x19 * extract<7:0>(v7925))
  t612 = (0x1a * extract<7:0>(v7925))
  t613 = (0x1b * extract<7:0>(v7925))
  t614 = (0x1c * extract<7:0>(v7925))
  t615 = (0x1d * extract<7:0>(v7925))
  t616 = (0x1e * extract<7:0>(v7925))
  t617 = (0x1f * extract<7:0>(v7925))
  t618 = (0x20 * extract<7:0>(v7925))
  t619 = (0x21 * extract<7:0>(v7925))
  t620 = (0x22 * extract<7:0>(v7925))
  t621 = (0x23 * extract<7:0>(v7925))
  t622 = (0x24 * extract<7:0>(v7925))
  t623 = (0x25 * extract<7:0>(v7925))
  t624 = (0x26 * extract<7:0>(v7925))
  t625 = (0x27 * extract<7:0>(v7925))
  t626 = (0x28 * extract<7:0>(v7925))
  t627 = (0x29 * extract<7:0>(v7925))
  t628 = (0x2a * extract<7:0>(v7925))
  t629 = (0x2b * extract<7:0>(v7925))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f68e96: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e98694: mov rbp, rsp
    rbp = v2770;

    // 0x140e9869e: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140e986a6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e986ae: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140e986e7: mov rax, rsi
    rax = v2838;

    // 0x140e986f5: mov rsi, rcx
    rsi = v2794;

    // 0x140e986ff: mov rcx, r10
    rcx = v2868;

    // 0x140e98712: imul rdx, rax
    rdx = v2888;

    // 0x140e98748: mov r13, rdx
    r13 = v2974;

    // 0x140e9875b: mov rax, rdi
    rax = v2796;

    // 0x140e98770: mov rsi, r15
    rsi = v2792;

    // 0x140e98773: xor rsi, rdx
    rsi = t1;

    // 0x140e98776: imul rsi, rdx
    rsi = t2;

    // 0x140e9877a: mov rcx, rsi
    rcx = v3021;

    // 0x140e9877d: shr rcx, 0x3c
    rcx = t3;

    // 0x140e98781: mov rdi, rsi
    rdi = v3021;

    // 0x140e98784: shr rdi, 0x20
    rdi = t4;

    // 0x140e98788: shr rdi, cl
    rdi = t5;

    // 0x140e9878b: xor rdi, rsi
    rdi = t6;

    // 0x140e9878e: imul rdi, rdx
    rdi = t7;

    // 0x140e98792: mov r8, rdi
    r8 = v3057;

    // 0x140e9879f: mov rsi, r15
    rsi = v2792;

    // 0x140e987a2: xor rsi, rdx
    rsi = t8;

    // 0x140e987a5: imul rsi, rdx
    rsi = t9;

    // 0x140e987a9: mov rcx, rsi
    rcx = v3074;

    // 0x140e987ac: shr rcx, 0x3c
    rcx = t10;

    // 0x140e987b0: mov rdi, rsi
    rdi = v3074;

    // 0x140e987b3: shr rdi, 0x20
    rdi = t11;

    // 0x140e987b7: shr rdi, cl
    rdi = t12;

    // 0x140e987ba: xor rdi, rsi
    rdi = t13;

    // 0x140e987bd: imul rdi, rdx
    rdi = t14;

    // 0x140e987c1: xor rdi, r8
    rdi = t15;

    // 0x140e987c4: mov r9, r8
    r9 = v3061;

    // 0x140e987d1: xor rdx, rdi
    rdx = t16;

    // 0x140e987de: mov r8, r15
    r8 = v2792;

    // 0x140e987e1: xor r8, rdi
    r8 = t17;

    // 0x140e987e4: imul r8, rdi
    r8 = t18;

    // 0x140e987e8: mov rcx, r8
    rcx = v3143;

    // 0x140e987eb: shr rcx, 0x3c
    rcx = t19;

    // 0x140e987ef: mov rsi, r8
    rsi = v3143;

    // 0x140e987f2: shr rsi, 0x20
    rsi = t20;

    // 0x140e987f6: shr rsi, cl
    rsi = t21;

    // 0x140e987f9: xor rsi, r8
    rsi = t22;

    // 0x140e987fc: imul rsi, rdi
    rsi = t23;

    // 0x140e98800: xor rsi, r9
    rsi = t24;

    // 0x140e98803: mov rbx, r9
    rbx = v3121;

    // 0x140e98817: mov r8, r15
    r8 = v2792;

    // 0x140e9881a: xor r8, rdi
    r8 = t25;

    // 0x140e9881d: imul r8, rdi
    r8 = t26;

    // 0x140e98821: mov rcx, r8
    rcx = v3214;

    // 0x140e98824: shr rcx, 0x3c
    rcx = t27;

    // 0x140e98828: mov r9, r8
    r9 = v3214;

    // 0x140e9882b: shr r9, 0x20
    r9 = t28;

    // 0x140e9882f: shr r9, cl
    r9 = t29;

    // 0x140e9883c: xor rcx, rsi
    rcx = t30;

    // 0x140e9883f: or rcx, rdx
    rcx = t31;

    // 0x140e98842: xor r9, r8
    r9 = t32;

    // 0x140e98845: imul r9, rdi
    r9 = t33;

    // 0x140e98849: xor r9, rbx
    r9 = t34;

    // 0x140e98856: xor rdx, r9
    rdx = t35;

    // 0x140e98860: or rdx, rcx
    rdx = t36;

    // 0x140e98863: sete sil
    rsi = t37;

    // 0x140e98867: mov r14, rsi
    r14 = v3309;

    // 0x140e98874: mov rsi, r15
    rsi = v2792;

    // 0x140e98877: xor rsi, rdx
    rsi = t38;

    // 0x140e9887a: imul rsi, rdx
    rsi = t39;

    // 0x140e9887e: mov rcx, rsi
    rcx = v3324;

    // 0x140e98881: shr rcx, 0x3c
    rcx = t40;

    // 0x140e98885: mov rax, rsi
    rax = v3324;

    // 0x140e98888: shr rax, 0x20
    rax = t41;

    // 0x140e9888c: shr rax, cl
    rax = t42;

    // 0x140e9888f: xor rax, rsi
    rax = t43;

    // 0x140e98892: imul rax, rdx
    rax = t44;

    // 0x140e988a0: mov rsi, r15
    rsi = v2792;

    // 0x140e988a3: xor rsi, rdx
    rsi = t45;

    // 0x140e988a6: imul rsi, rdx
    rsi = t46;

    // 0x140e988aa: mov rcx, rsi
    rcx = v3375;

    // 0x140e988ad: shr rcx, 0x3c
    rcx = t47;

    // 0x140e988b1: mov rdi, rsi
    rdi = v3375;

    // 0x140e988b4: shr rdi, 0x20
    rdi = t48;

    // 0x140e988b8: shr rdi, cl
    rdi = t49;

    // 0x140e988bb: xor rdi, rsi
    rdi = t50;

    // 0x140e988be: imul rdi, rdx
    rdi = t51;

    // 0x140e988c2: xor rdi, rax
    rdi = t52;

    // 0x140e988cf: xor rdx, rdi
    rdx = t53;

    // 0x140e988dc: mov r8, r15
    r8 = v2792;

    // 0x140e988e6: xor r8, rdi
    r8 = t54;

    // 0x140e988e9: imul r8, rdi
    r8 = t55;

    // 0x140e988ed: mov rcx, r8
    rcx = v3453;

    // 0x140e988f0: shr rcx, 0x3c
    rcx = t56;

    // 0x140e988f4: mov rsi, r8
    rsi = v3453;

    // 0x140e988f7: shr rsi, 0x20
    rsi = t57;

    // 0x140e988fb: shr rsi, cl
    rsi = t58;

    // 0x140e988fe: xor rsi, r8
    rsi = t59;

    // 0x140e98901: imul rsi, rdi
    rsi = t60;

    // 0x140e98905: xor rsi, rax
    rsi = t61;

    // 0x140e98919: xor r15, rdi
    r15 = t62;

    // 0x140e9891c: imul r15, rdi
    r15 = t63;

    // 0x140e98920: mov rcx, r15
    rcx = v3520;

    // 0x140e98923: shr rcx, 0x3c
    rcx = t64;

    // 0x140e98927: mov r9, r15
    r9 = v3520;

    // 0x140e9892a: shr r9, 0x20
    r9 = t65;

    // 0x140e9892e: shr r9, cl
    r9 = t66;

    // 0x140e9893b: xor rcx, rsi
    rcx = t67;

    // 0x140e9893e: or rcx, rdx
    rcx = t68;

    // 0x140e98941: xor r9, r15
    r9 = t69;

    // 0x140e98944: imul r9, rdi
    r9 = t70;

    // 0x140e98948: xor r9, rax
    r9 = t71;

    // 0x140e98955: xor rdx, r9
    rdx = t72;

    // 0x140e9895c: and r14d, r13d
    r14 = t73;

    // 0x140e98969: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140e98970: or rdx, rcx
    rdx = t74;

    // 0x140e98978: sete cl
    rcx = t75;

    // 0x140e9897b: and ecx, r11d
    rcx = t76;

    // 0x140e98991: mov rsi, rcx
    rsi = v3645;

    // 0x140e98994: or rsi, rdx
    rsi = t77;

    // 0x140e989ab: or rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e989af: or rdx, r14
    rdx = v3604;

    // 0x140e989b2: or rdx, rsi
    rdx = t78;

    // 0x140e989c6: imul rcx, rdx
    rcx = t79;

    // 0x140e989d4: add rdx, rcx
    rdx = t80;

    // 0x140e989d7: mov rdi, rdx
    rdi = v3767;

    // 0x140e989f7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2838;

    // 0x140e989fb: imul rcx, rdx
    rcx = v3796;

    // 0x140e98a34: imul rsi, rdx
    rsi = v3865;

    // 0x140e98a45: mov r9, rsi
    r9 = v3877;

    // 0x140e98a48: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e98a60: imul rdx, r13
    rdx = v3909;

    // 0x140e98a8a: imul rsi, r11
    rsi = v3948;

    // 0x140e98a95: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140e98aa7: mov rcx, r13
    rcx = v3995;

    // 0x140e98aad: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e98ab5: and rax, rsi
    rax = t81;

    // 0x140e98abc: mov rcx, r13
    rcx = v3995;

    // 0x140e98ac6: shr rsi, 0x22
    rsi = t82;

    // 0x140e98ad4: add rsi, rax
    rsi = v4017;

    // 0x140e98ad7: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    r9 = t83;

    // 0x140e98aea: mov ebx, r9d
    rbx = t83;

    // 0x140e98aed: sub r9d, eax
    r9 = t83;

    // 0x140e98af0: mov rax, r8
    rax = v4068;

    // 0x140e98af3: shr rax, 0x1b
    rax = t84;

    // 0x140e98af7: mov rcx, rsi
    rcx = v4060;

    // 0x140e98b00: imul rdi, qword ptr [r12 + 0x158]
    rdi = t85;

    // 0x140e98b2a: and ebx, edi
    rbx = t86;

    // 0x140e98b2c: and r9d, edi
    r9 = t87;

    // 0x140e98b2f: mov r10, r8
    r10 = v4068;

    // 0x140e98b32: shr r10, 0x1c
    r10 = t88;

    // 0x140e98b36: mov r11, rsi
    r11 = v4060;

    // 0x140e98b43: add r11d, r10d
    r11 = t89;

    // 0x140e98b4a: seta dl
    rdx = t90;

    // 0x140e98b55: add r11d, edx
    r11 = t91;

    // 0x140e98b58: mov ebx, r11d
    rbx = t91;

    // 0x140e98b5b: and ebx, edi
    rbx = t92;

    // 0x140e98b5d: sub r11d, ecx
    r11 = t91;

    // 0x140e98b60: sub r11d, eax
    r11 = t91;

    // 0x140e98b63: and edi, r11d
    rdi = t93;

    // 0x140e98b66: shl r11, 0x1c
    r11 = t94;

    // 0x140e98b6a: or r9, r11
    r9 = t95;

    // 0x140e98b6d: mov r11, rsi
    r11 = v4060;

    // 0x140e98b86: shr r8, 0x38
    r8 = t96;

    // 0x140e98b91: seta r14b
    r14 = t97;

    // 0x140e98b95: add r10d, edx
    r10 = t98;

    // 0x140e98b9f: sete r10b
    r10 = t99;

    // 0x140e98ba3: and dl, r10b
    rdx = t100;

    // 0x140e98ba6: or dl, r14b
    rdx = t101;

    // 0x140e98bab: seta bl
    rbx = t102;

    // 0x140e98bc5: add r8b, r11b
    r8 = v4358;

    // 0x140e98bc8: add r8b, dl
    r8 = t103;

    // 0x140e98bd5: and rcx, r9
    rcx = t104;

    // 0x140e98bd8: add r8b, al
    r8 = t103;

    // 0x140e98bdb: movzx eax, r8b
    rax = t105;

    // 0x140e98bdf: shl rax, 0x38
    rax = t106;

    // 0x140e98be3: or rcx, rax
    rcx = t107;

    // 0x140e98be6: mov rdx, rcx
    rdx = v4519;

    // 0x140e98bf5: mov r9, r13
    r9 = v3995;

    // 0x140e98bfb: mov rdi, r13
    rdi = v3995;

    // 0x140e98bfe: mov rbx, r13
    rbx = v3995;

    // 0x140e98c13: mov rsi, rax
    rsi = v4579;

    // 0x140e98c21: mov rcx, r8
    rcx = v4592;

    // 0x140e98c33: add rcx, r10
    rcx = v4605;

    // 0x140e98c36: mov r10, rcx
    r10 = v4620;

    // 0x140e98c39: add rcx, rsi
    rcx = v4585;

    // 0x140e98c3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4142;

    // 0x140e98c55: add rdx, r14
    rdx = t108;

    // 0x140e98c58: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4669;

    // 0x140e98cb3: mov rcx, rsi
    rcx = v4701;

    // 0x140e98cba: mov r11, rbx
    r11 = v4552;

    // 0x140e98d91: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140e98d95: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140e98d9c: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x140e98da7: mov r15, qword ptr [rsi + 0x30]
    r15 = v2050;

    // 0x140e98daf: mov r8, qword ptr [rsi + 0x50]
    r8 = v2054;

    // 0x140e98dba: mov r8, qword ptr [rsi + 0xe8]
    r8 = v2051;

    // 0x140e98dc8: mov r8, qword ptr [rsi + 0x100]
    r8 = v2055;

    // 0x140e98dd6: mov r8, qword ptr [rsi + 0x150]
    r8 = v2403;

    // 0x140e98ddd: mov r9, qword ptr [rsi + 0x170]
    r9 = v2049;

    // 0x140e98df5: mov r9, qword ptr [rbp - 0x58]
    r9 = v2908;

    // 0x140e98e11: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3818;

    // 0x140e98e40: mov rdx, rcx
    rdx = v5356;

    // 0x140e98e47: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4677;

    // 0x140e98e4b: sub r14, rcx
    r14 = t109;

    // 0x140e98e4e: add rcx, qword ptr [rbp - 0x10]
    rcx = t110;

    // 0x140e98e52: mov rsi, rcx
    rsi = v5386;

    // 0x140e98e5f: add rcx, rsi
    rcx = t111;

    // 0x140e98e62: add r14, rdx
    r14 = t112;

    // 0x140e98e65: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3008;

    // 0x140e98e69: imul r14, rsi
    r14 = v5406;

    // 0x140e98e6d: add rcx, r14
    rcx = t113;

    // 0x140e98e7a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3976;

    // 0x140e98e8b: mov rdi, rax
    rdi = v5210;

    // 0x140e98e9c: mov r9, rdi
    r9 = v5478;

    // 0x140e98ecb: or rax, rcx
    rax = v5535;

    // 0x140e98ece: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e98ed2: or rdx, rsi
    rdx = v5414;

    // 0x140e98edf: imul rcx, rdx
    rcx = v5569;

    // 0x140e98ee3: mov rdx, rcx
    rdx = v5577;

    // 0x140e98ee6: mov r14, qword ptr [rbp - 0x30]
    r14 = v2796;

    // 0x140e98f00: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3995;

    // 0x140e98f04: mov rax, rsi
    rax = v5608;

    // 0x140e98f07: xor rax, rdx
    rax = v5606;

    // 0x140e98f0e: mov rcx, rax
    rcx = v5619;

    // 0x140e98f15: mov rdi, rax
    rdi = v5619;

    // 0x140e98f22: mov r10, rdi
    r10 = v5648;

    // 0x140e98f2f: mov r9, rsi
    r9 = v5608;

    // 0x140e98f32: xor r9, rdi
    r9 = v5657;

    // 0x140e98f39: mov rcx, r9
    rcx = v5668;

    // 0x140e98f40: mov rax, r9
    rax = v5668;

    // 0x140e98f5f: mov rdi, rsi
    rdi = v5608;

    // 0x140e98f62: xor rdi, rdx
    rdi = v5712;

    // 0x140e98f69: mov rcx, rdi
    rcx = v5723;

    // 0x140e98f70: mov r9, rdi
    r9 = v5723;

    // 0x140e98f9b: mov r9, rsi
    r9 = v5608;

    // 0x140e98f9e: xor r9, rdx
    r9 = v5779;

    // 0x140e98fa5: mov rcx, r9
    rcx = v5790;

    // 0x140e98fac: mov r11, r9
    r11 = v5790;

    // 0x140e98ff3: mov r9, rsi
    r9 = v5608;

    // 0x140e98ff6: xor r9, rdi
    r9 = v5890;

    // 0x140e98ffd: mov rcx, r9
    rcx = v5901;

    // 0x140e99004: mov rbx, r9
    rbx = v5901;

    // 0x140e9902f: mov rsi, rax
    rsi = v5962;

    // 0x140e99040: mov rdi, r8
    rdi = v5251;

    // 0x140e99043: xor rdi, rdx
    rdi = t114;

    // 0x140e99046: imul rdi, rdx
    rdi = t115;

    // 0x140e9904a: mov rcx, rdi
    rcx = v5993;

    // 0x140e9904d: shr rcx, 0x3c
    rcx = t116;

    // 0x140e99051: mov rax, rdi
    rax = v5993;

    // 0x140e99054: shr rax, 0x20
    rax = t117;

    // 0x140e99058: shr rax, cl
    rax = t118;

    // 0x140e9905b: xor rax, rdi
    rax = t119;

    // 0x140e99068: mov rbx, r8
    rbx = v5251;

    // 0x140e9906b: xor rbx, r9
    rbx = t120;

    // 0x140e9906e: imul rbx, r9
    rbx = t121;

    // 0x140e99072: mov rcx, rbx
    rcx = v6040;

    // 0x140e99075: shr rcx, 0x3c
    rcx = t122;

    // 0x140e99079: mov rdi, rbx
    rdi = v6040;

    // 0x140e9907c: shr rdi, 0x20
    rdi = t123;

    // 0x140e99080: shr rdi, cl
    rdi = t124;

    // 0x140e99083: imul rax, rdx
    rax = t125;

    // 0x140e99087: xor rdi, rbx
    rdi = t126;

    // 0x140e9908a: imul rdi, r9
    rdi = t127;

    // 0x140e9908e: xor rdi, rax
    rdi = t128;

    // 0x140e9909b: mov r9, r8
    r9 = v5251;

    // 0x140e9909e: xor r9, rdx
    r9 = t129;

    // 0x140e990a1: imul r9, rdx
    r9 = t130;

    // 0x140e990a5: mov rcx, r9
    rcx = v6102;

    // 0x140e990a8: shr rcx, 0x3c
    rcx = t131;

    // 0x140e990ac: mov rbx, r9
    rbx = v6102;

    // 0x140e990af: shr rbx, 0x20
    rbx = t132;

    // 0x140e990b3: shr rbx, cl
    rbx = t133;

    // 0x140e990c0: xor rcx, rdi
    rcx = t134;

    // 0x140e990c3: xor rbx, r9
    rbx = t135;

    // 0x140e990c6: imul rbx, rdx
    rbx = t136;

    // 0x140e990ca: xor rbx, rax
    rbx = t137;

    // 0x140e990d7: xor rdx, rbx
    rdx = t138;

    // 0x140e990de: mov r10, qword ptr [rbp - 0x18]
    r10 = v2838;

    // 0x140e990e5: mov rsi, r14
    rsi = v5583;

    // 0x140e990f5: sub rdi, r11
    rdi = v6184;

    // 0x140e990fc: imul rdi, r9
    rdi = v6186;

    // 0x140e99100: mov r12, r9
    r12 = v6194;

    // 0x140e99107: or rdx, rcx
    rdx = t139;

    // 0x140e9910a: sete dl
    rdx = t140;

    // 0x140e99117: mov rbx, r8
    rbx = v5251;

    // 0x140e9911a: xor rbx, r9
    rbx = t141;

    // 0x140e9911d: imul rbx, r9
    rbx = t142;

    // 0x140e99121: mov rcx, rbx
    rcx = v6233;

    // 0x140e99124: shr rcx, 0x3c
    rcx = t143;

    // 0x140e99128: mov r14, rbx
    r14 = v6233;

    // 0x140e9912b: shr r14, 0x20
    r14 = t144;

    // 0x140e9912f: shr r14, cl
    r14 = t145;

    // 0x140e99132: and dl, r10b
    rdx = t146;

    // 0x140e99135: xor r14, rbx
    r14 = t147;

    // 0x140e99138: imul r14, r9
    r14 = t148;

    // 0x140e9913c: xor r14, rax
    r14 = t149;

    // 0x140e99152: sete r9b
    r9 = t150;

    // 0x140e99156: movzx ecx, dl
    rcx = t151;

    // 0x140e99159: and r9d, ecx
    r9 = t152;

    // 0x140e9915c: mov rdx, r9
    rdx = v6306;

    // 0x140e9915f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2976;

    // 0x140e9916a: sub r15, r8
    r15 = t153;

    // 0x140e9916d: mov r9, r12
    r9 = v6200;

    // 0x140e99173: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3604;

    // 0x140e9917a: or r9, rbx
    r9 = t154;

    // 0x140e9917d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3689;

    // 0x140e99184: or r9, rsi
    r9 = t155;

    // 0x140e99187: mov r12, rdx
    r12 = v6313;

    // 0x140e99191: or r9, rdx
    r9 = t156;

    // 0x140e99194: imul r15, r9
    r15 = t157;

    // 0x140e99198: add r15, r8
    r15 = t158;

    // 0x140e991a9: xor r8, r15
    r8 = t159;

    // 0x140e991ac: imul r8, r15
    r8 = t160;

    // 0x140e991b0: mov rcx, r8
    rcx = v6413;

    // 0x140e991b3: shr rcx, 0x3c
    rcx = t161;

    // 0x140e991b7: mov rdx, r8
    rdx = v6413;

    // 0x140e991ba: shr rdx, 0x20
    rdx = t162;

    // 0x140e991be: shr rdx, cl
    rdx = t163;

    // 0x140e991c1: xor rdx, r8
    rdx = t164;

    // 0x140e991c4: imul rdx, r15
    rdx = t165;

    // 0x140e991c8: xor rdx, rax
    rdx = t166;

    // 0x140e991cf: add rdi, r11
    rdi = v6196;

    // 0x140e991d2: mov rax, rdx
    rax = v6453;

    // 0x140e991d5: sub rax, rdi
    rax = t167;

    // 0x140e991e2: add r14, rax
    r14 = t168;

    // 0x140e991ef: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2792;

    // 0x140e991f6: mov r15, r10
    r15 = v6501;

    // 0x140e991f9: xor r15, rax
    r15 = t169;

    // 0x140e991fc: imul r15, rax
    r15 = t170;

    // 0x140e99200: mov rcx, r15
    rcx = v6512;

    // 0x140e99203: shr rcx, 0x3c
    rcx = t171;

    // 0x140e99207: mov r11, r15
    r11 = v6512;

    // 0x140e9920a: shr r11, 0x20
    r11 = t172;

    // 0x140e9920e: shr r11, cl
    r11 = t173;

    // 0x140e99211: imul r14, r12
    r14 = t174;

    // 0x140e99215: add r14, rdi
    r14 = t175;

    // 0x140e99218: xor r11, r15
    r11 = t176;

    // 0x140e9921b: imul r11, rax
    r11 = t177;

    // 0x140e9921f: xor r11, qword ptr [rbp - 0x108]
    r11 = t178;

    // 0x140e99230: sub rdi, r14
    rdi = t179;

    // 0x140e99233: imul rdi, r13
    rdi = v6573;

    // 0x140e9923b: mov r15, r11
    r15 = v6564;

    // 0x140e9923e: sub r15, r14
    r15 = t180;

    // 0x140e99241: sub r15, rdi
    r15 = t181;

    // 0x140e9924e: mov rax, r10
    rax = v6501;

    // 0x140e99251: xor rax, r12
    rax = t182;

    // 0x140e99254: imul rax, r12
    rax = t183;

    // 0x140e99258: mov rcx, rax
    rcx = v6625;

    // 0x140e9925b: shr rcx, 0x3c
    rcx = t184;

    // 0x140e9925f: mov r8, rax
    r8 = v6625;

    // 0x140e99262: shr r8, 0x20
    r8 = t185;

    // 0x140e99266: shr r8, cl
    r8 = t186;

    // 0x140e99273: add rcx, r15
    rcx = t187;

    // 0x140e99276: xor r8, rax
    r8 = t188;

    // 0x140e99279: imul r8, r12
    r8 = t189;

    // 0x140e9927d: xor r8, qword ptr [rbp - 0xf8]
    r8 = t190;

    // 0x140e99284: imul rcx, rbx
    rcx = t191;

    // 0x140e99288: lea rax, [rdi + rcx]
    rax = t192;

    // 0x140e9928c: add rax, r14
    rax = t193;

    // 0x140e9928f: mov r15, r8
    r15 = v6675;

    // 0x140e99292: sub r15, r14
    r15 = t194;

    // 0x140e99295: sub r15, rdi
    r15 = t195;

    // 0x140e99298: sub r15, rcx
    r15 = t196;

    // 0x140e992a5: sub rcx, rax
    rcx = t197;

    // 0x140e992a8: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6724;

    // 0x140e992ad: sub r15, rcx
    r15 = t198;

    // 0x140e992ba: add r14, r15
    r14 = t199;

    // 0x140e992bd: add rax, qword ptr [rbp - 0x28]
    rax = t200;

    // 0x140e992c1: add rax, rcx
    rax = t201;

    // 0x140e992ce: add rdx, rax
    rdx = t202;

    // 0x140e992d1: imul r14, qword ptr [rbp - 0xa0]
    r14 = t203;

    // 0x140e992d9: add rdx, r14
    rdx = t204;

    // 0x140e992e0: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x140e992ec: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5270;

    // 0x140e992f3: mov rax, r15
    rax = v6822;

    // 0x140e992f9: mov r14, qword ptr [rbp - 0x88]
    r14 = v5238;

    // 0x140e99300: sub r14, rax
    r14 = v6833;

    // 0x140e99303: imul r14, qword ptr [rbp - 0x10]
    r14 = v6835;

    // 0x140e99308: add r14, rax
    r14 = v6843;

    // 0x140e9930b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5195;

    // 0x140e99312: sub rcx, r14
    rcx = t205;

    // 0x140e99315: mov rax, rbx
    rax = v6343;

    // 0x140e99318: or rax, r13
    rax = t206;

    // 0x140e9931b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6313;

    // 0x140e99322: or rax, rdi
    rax = t207;

    // 0x140e99325: imul rcx, rax
    rcx = t208;

    // 0x140e99329: mov r13, rax
    r13 = v6876;

    // 0x140e9932c: sub r10, r14
    r10 = t209;

    // 0x140e9932f: add r14, rcx
    r14 = t210;

    // 0x140e99332: sub r10, rcx
    r10 = t211;

    // 0x140e99335: imul r10, rsi
    r10 = t212;

    // 0x140e99339: add r10, r14
    r10 = t213;

    // 0x140e9933c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x140e99347: mov rax, qword ptr [rbp - 0x40]
    rax = v6385;

    // 0x140e9934f: mov rsi, r15
    rsi = v6822;

    // 0x140e99352: mov rax, r15
    rax = v6822;

    // 0x140e99355: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5212;

    // 0x140e9935c: or rax, r10
    rax = v6966;

    // 0x140e9935f: lea r14, [r15 + r10]
    r14 = v6966;

    // 0x140e99363: mov r15, r14
    r15 = v6975;

    // 0x140e99373: mov r12, rsi
    r12 = v6962;

    // 0x140e99379: and r15, rcx
    r15 = t214;

    // 0x140e9937c: shr r10, 0x29
    r10 = t215;

    // 0x140e99386: or eax, r10d
    rax = t216;

    // 0x140e9938c: adc esi, r10d
    rsi = t217;

    // 0x140e99395: sbb esi, eax
    rsi = t218;

    // 0x140e99397: shl rsi, 0x29
    rsi = t219;

    // 0x140e9939b: or rsi, r14
    rsi = v7070;

    // 0x140e9939e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5225;

    // 0x140e993a5: sub rax, rsi
    rax = t220;

    // 0x140e993a8: imul rax, r9
    rax = t221;

    // 0x140e993ac: add rax, rsi
    rax = t222;

    // 0x140e993b6: mov rax, qword ptr [rbp - 0x100]
    rax = v3707;

    // 0x140e993c6: or rax, rdi
    rax = v6874;

    // 0x140e993d3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3995;

    // 0x140e993e9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4519;

    // 0x140e993f0: sub rsi, r10
    rsi = t223;

    // 0x140e993f3: imul rsi, rax
    rsi = t224;

    // 0x140e993f7: add rsi, r10
    rsi = t225;

    // 0x140e993fa: sub rcx, rsi
    rcx = t226;

    // 0x140e993fd: mov r9, qword ptr [rbp - 0x38]
    r9 = v6324;

    // 0x140e99401: imul rcx, r9
    rcx = v7178;

    // 0x140e99405: sub rdx, rsi
    rdx = t226;

    // 0x140e99408: add rsi, rcx
    rsi = t227;

    // 0x140e9940b: sub rdx, rcx
    rdx = t228;

    // 0x140e9940e: mov r15, qword ptr [rbp - 0x90]
    r15 = v3604;

    // 0x140e99415: imul rdx, r15
    rdx = t229;

    // 0x140e99423: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5356;

    // 0x140e9942b: sub rcx, rsi
    rcx = t230;

    // 0x140e9942e: sub rax, rsi
    rax = t231;

    // 0x140e99431: add rsi, rdx
    rsi = t232;

    // 0x140e99434: sub rcx, rdx
    rcx = t233;

    // 0x140e99437: sub rax, rdx
    rax = t234;

    // 0x140e9943a: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7254;

    // 0x140e9943f: add rsi, rcx
    rsi = t235;

    // 0x140e99442: sub rax, rcx
    rax = t236;

    // 0x140e99445: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3645;

    // 0x140e9944c: imul rax, r14
    rax = t237;

    // 0x140e99450: add rax, rsi
    rax = t238;

    // 0x140e99464: imul rax, qword ptr [rbp - 0x110]
    rax = t239;

    // 0x140e99476: add rcx, rax
    rcx = t240;

    // 0x140e99479: imul rcx, qword ptr [rbp - 0x88]
    rcx = t241;

    // 0x140e99488: mov rax, qword ptr [rbp - 0xf0]
    rax = v4125;

    // 0x140e994a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2796;

    // 0x140e994a7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5289;

    // 0x140e994ab: sub rax, rsi
    rax = v7363;

    // 0x140e994bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6194;

    // 0x140e994bf: imul rcx, r10
    rcx = v7382;

    // 0x140e994c3: add rcx, rsi
    rcx = v7392;

    // 0x140e994c6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5253;

    // 0x140e994cd: sub rsi, rcx
    rsi = t242;

    // 0x140e994d0: imul rsi, r13
    rsi = t243;

    // 0x140e994e4: add rcx, rsi
    rcx = t244;

    // 0x140e994e7: sub rax, rsi
    rax = t245;

    // 0x140e994f4: add rdx, rax
    rdx = t246;

    // 0x140e994f7: imul rdx, qword ptr [rbp - 0x98]
    rdx = t247;

    // 0x140e994ff: add rdx, rcx
    rdx = t248;

    // 0x140e99509: mov rax, qword ptr [rbp - 0x20]
    rax = v5846;

    // 0x140e9950d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6453;

    // 0x140e99511: sub rdx, rax
    rdx = t249;

    // 0x140e9951e: add rcx, rdx
    rcx = t250;

    // 0x140e99521: imul rcx, rdi
    rcx = t251;

    // 0x140e99525: add rcx, rax
    rcx = t252;

    // 0x140e99532: sub rax, rcx
    rax = t253;

    // 0x140e99535: imul rax, r9
    rax = v7520;

    // 0x140e99539: sub r11, rcx
    r11 = t254;

    // 0x140e9953c: sub r11, rax
    r11 = t255;

    // 0x140e99549: add rdx, r11
    rdx = t256;

    // 0x140e9954c: imul rdx, r15
    rdx = t257;

    // 0x140e99550: sub r8, rcx
    r8 = t258;

    // 0x140e99553: sub r8, rax
    r8 = t259;

    // 0x140e99556: sub r8, rdx
    r8 = t260;

    // 0x140e99563: add rsi, r8
    rsi = t261;

    // 0x140e99566: add rcx, qword ptr [rbp - 0x28]
    rcx = t262;

    // 0x140e9956a: add rcx, rax
    rcx = t263;

    // 0x140e9956d: add rcx, rdx
    rcx = t264;

    // 0x140e9957a: add rax, rcx
    rax = t265;

    // 0x140e9957d: imul rsi, r14
    rsi = t266;

    // 0x140e99581: add rax, rsi
    rax = t267;

    // 0x140e99595: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5962;

    // 0x140e995b5: add rcx, rdx
    rcx = v7667;

    // 0x140e995b8: imul rcx, r10
    rcx = v7669;

    // 0x140e995cc: imul rsi, rdi
    rsi = t268;

    // 0x140e995d0: sub rdx, rsi
    rdx = t269;

    // 0x140e995dd: add r8, rdx
    r8 = t270;

    // 0x140e995e0: imul r8, r9
    r8 = v7713;

    // 0x140e995e4: sub rdx, r8
    rdx = t271;

    // 0x140e995f1: add rdi, rdx
    rdi = t272;

    // 0x140e995f4: imul rdi, r15
    rdi = t273;

    // 0x140e995f8: sub rdx, rdi
    rdx = t274;

    // 0x140e99605: add r9, rdx
    r9 = t275;

    // 0x140e99608: imul r9, qword ptr [rbp - 0x70]
    r9 = v7757;

    // 0x140e9960d: sub rdx, r9
    rdx = t276;

    // 0x140e9961a: add r11, rdx
    r11 = t277;

    // 0x140e9961d: imul r11, r14
    r11 = t278;

    // 0x140e99621: add rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140e99628: add rax, rsi
    rax = t279;

    // 0x140e9962b: add rax, r8
    rax = t280;

    // 0x140e9962e: add rax, rdi
    rax = t281;

    // 0x140e99631: add rax, r9
    rax = t282;

    // 0x140e99634: add rax, r11
    rax = t283;

    // 0x140e99641: add rcx, rax
    rcx = t284;

    // 0x140e99644: add rcx, qword ptr [rbp - 0x18]
    rcx = t285;

    // 0x140e99648: mov r12, rbx
    r12 = v6925;

    // 0x140e99652: pop rbp
    rbp = v2057;

    // 0x1403e10e6: mov rsp, r12
    rsp = v7865;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6917;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6949;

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
    r9 = v7098;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7296;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7331;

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
    rdi = v7346;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e10f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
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
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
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

    // 0x1403c04ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f68ea7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f68eb8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e98693: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e986cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4ee2863debe8899f;

    // 0x140e986d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e986e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4ee2863debe889a0;

    // 0x140e986ea: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140e986f8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140e9871c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2908;

    // 0x140e9872c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1c1cfcfe1cdc63bf;

    // 0x140e98732: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x140e98742: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1c1cfcfe1cdc63c0;

    // 0x140e98758: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf9efd8493ad1ed0;

    // 0x140e9875e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xf3;
    *(uint8_t*)0x7fff001fee06 = 0x18;
    *(uint8_t*)0x7fff001fee05 = 0xf;
    *(uint8_t*)0x7fff001fee04 = 0xf8;
    *(uint8_t*)0x7fff001fee03 = 0x6c;
    *(uint8_t*)0x7fff001fee02 = 0x94;
    *(uint8_t*)0x7fff001fee01 = 0x85;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140e98806: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v3121;

    // 0x140e988df: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140e98908: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t384;
    *(uint8_t*)0x7fff001fed3e = t385;
    *(uint8_t*)0x7fff001fed3d = t386;
    *(uint8_t*)0x7fff001fed3c = t387;
    *(uint8_t*)0x7fff001fed3b = t388;
    *(uint8_t*)0x7fff001fed3a = t389;
    *(uint8_t*)0x7fff001fed39 = t390;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x140e98958: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2976;

    // 0x140e9895c: and r14d, r13d
    *(bytes<0>*)<sym> = t391;

    // 0x140e9895f: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t392;
    *(uint8_t*)0x7fff001feda6 = t393;
    *(uint8_t*)0x7fff001feda5 = t394;
    *(uint8_t*)0x7fff001feda4 = t395;
    *(uint8_t*)0x7fff001feda3 = t396;
    *(uint8_t*)0x7fff001feda2 = t397;
    *(uint8_t*)0x7fff001feda1 = t398;
    *(uint64_t*)0x7fff001feda0 = v3604;

    // 0x140e9897b: and ecx, r11d
    *(bytes<0>*)<sym> = t399;

    // 0x140e9897e: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3008;

    // 0x140e98982: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t400;
    *(uint8_t*)0x7fff001fed96 = t401;
    *(uint8_t*)0x7fff001fed95 = t402;
    *(uint8_t*)0x7fff001fed94 = t403;
    *(uint8_t*)0x7fff001fed93 = t404;
    *(uint8_t*)0x7fff001fed92 = t405;
    *(uint8_t*)0x7fff001fed91 = t406;
    *(uint64_t*)0x7fff001fed90 = v3645;

    // 0x140e9898d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3674;

    // 0x140e98997: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t407;
    *(uint8_t*)0x7fff001fed9e = t408;
    *(uint8_t*)0x7fff001fed9d = t409;
    *(uint8_t*)0x7fff001fed9c = t410;
    *(uint8_t*)0x7fff001fed9b = t411;
    *(uint8_t*)0x7fff001fed9a = t412;
    *(uint8_t*)0x7fff001fed99 = t413;
    *(uint64_t*)0x7fff001fed98 = v3689;

    // 0x140e989a1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3707;

    // 0x140e989b5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t414;
    *(uint8_t*)0x7fff001fed26 = t415;
    *(uint8_t*)0x7fff001fed25 = t416;
    *(uint8_t*)0x7fff001fed24 = t417;
    *(uint8_t*)0x7fff001fed23 = t418;
    *(uint8_t*)0x7fff001fed22 = t419;
    *(uint8_t*)0x7fff001fed21 = t420;
    *(uint64_t*)0x7fff001fed20 = v3741;

    // 0x140e98a06: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3818;

    // 0x140e98a91: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3976;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t421;

    // 0x140e98b09: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t422;
    *(uint8_t*)0x7fff001fed46 = t423;
    *(uint8_t*)0x7fff001fed45 = t424;
    *(uint8_t*)0x7fff001fed44 = t425;
    *(uint8_t*)0x7fff001fed43 = t426;
    *(uint8_t*)0x7fff001fed42 = t427;
    *(uint8_t*)0x7fff001fed41 = t428;
    *(uint64_t*)0x7fff001fed40 = v4125;

    // 0x140e98b1d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4142;

    // 0x140e98b2a: and ebx, edi
    *(bytes<0>*)<sym> = t429;

    // 0x140e98b2c: and r9d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x140e98b43: add r11d, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x140e98b48: cmp eax, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x140e98b4f: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98b55: add r11d, edx
    *(bytes<0>*)<sym> = t432;

    // 0x140e98b5b: and ebx, edi
    *(bytes<0>*)<sym> = t433;

    // 0x140e98b63: and edi, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x140e98b74: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140e98b8e: cmp r14d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x140e98b95: add r10d, edx
    *(bytes<0>*)<sym> = t436;

    // 0x140e98b98: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t437;

    // 0x140e98ba9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bb2: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bdb: movzx eax, r8b
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x140e98be9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t440;
    *(uint8_t*)0x7fff001fed56 = t441;
    *(uint8_t*)0x7fff001fed55 = t442;
    *(uint8_t*)0x7fff001fed54 = t443;
    *(uint8_t*)0x7fff001fed53 = t444;
    *(uint8_t*)0x7fff001fed52 = t445;
    *(uint8_t*)0x7fff001fed51 = t446;
    *(uint64_t*)0x7fff001fed50 = v4519;

    // 0x140e98c01: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3995;

    // 0x140e98c2f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4605;

    // 0x140e98c44: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4640;

    // 0x140e98c5d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t451;
    *(uint8_t*)0x7fff001fedfa = t452;
    *(uint8_t*)0x7fff001fedf9 = t453;
    *(uint64_t*)0x7fff001fedf8 = v4677;

    // 0x140e98ca2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98cac: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98ce0: cmp qword ptr [rbp - 0x28], r10
    *(bytes<0>*)<sym> = v4605;

    // 0x140e98d08: cmp rsi, r10
    *(bytes<0>*)<sym> = v4701;

    // 0x140e98d68: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d70: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d80: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d8e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d98: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x96;
    *(uint8_t*)0x7fff001fee0e = 0x19;
    *(uint8_t*)0x7fff001fee0d = 0xe7;
    *(uint8_t*)0x7fff001fee0c = 0xf4;
    *(uint8_t*)0x7fff001fee0b = 0x2b;
    *(uint8_t*)0x7fff001fee0a = 0x43;
    *(uint8_t*)0x7fff001fee09 = 0x24;
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x140e98da0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t454;
    *(uint8_t*)0x7fff001fed76 = t455;
    *(uint8_t*)0x7fff001fed75 = t456;
    *(uint8_t*)0x7fff001fed74 = t457;
    *(uint8_t*)0x7fff001fed73 = t458;
    *(uint8_t*)0x7fff001fed72 = t459;
    *(uint8_t*)0x7fff001fed71 = t460;
    *(uint64_t*)0x7fff001fed70 = v5195;

    // 0x140e98db3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t461;
    *(uint8_t*)0x7fff001fed6e = t462;
    *(uint8_t*)0x7fff001fed6d = t463;
    *(uint8_t*)0x7fff001fed6c = t464;
    *(uint8_t*)0x7fff001fed6b = t465;
    *(uint8_t*)0x7fff001fed6a = t466;
    *(uint8_t*)0x7fff001fed69 = t467;
    *(uint64_t*)0x7fff001fed68 = v5212;

    // 0x140e98dc1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v5225;

    // 0x140e98dcf: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t475;
    *(uint8_t*)0x7fff001fedae = t476;
    *(uint8_t*)0x7fff001fedad = t477;
    *(uint8_t*)0x7fff001fedac = t478;
    *(uint8_t*)0x7fff001fedab = t479;
    *(uint8_t*)0x7fff001fedaa = t480;
    *(uint8_t*)0x7fff001feda9 = t481;
    *(uint64_t*)0x7fff001feda8 = v5238;

    // 0x140e98de4: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t482;
    *(uint8_t*)0x7fff001fed5e = t483;
    *(uint8_t*)0x7fff001fed5d = t484;
    *(uint8_t*)0x7fff001fed5c = t485;
    *(uint8_t*)0x7fff001fed5b = t486;
    *(uint8_t*)0x7fff001fed5a = t487;
    *(uint8_t*)0x7fff001fed59 = t488;
    *(uint64_t*)0x7fff001fed58 = v5253;

    // 0x140e98dfd: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5270;

    // 0x140e98e19: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5289;

    // 0x140e98e43: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x88;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x3e;
    *(uint8_t*)0x7fff001fede3 = 0xae;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v5356;

    // 0x140e98e7e: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = t489;
    *(uint8_t*)0x7fff001ff00e = t490;
    *(uint8_t*)0x7fff001ff00d = t491;
    *(uint8_t*)0x7fff001ff00c = t492;
    *(uint8_t*)0x7fff001ff00b = t493;
    *(uint8_t*)0x7fff001ff00a = t494;
    *(uint8_t*)0x7fff001ff009 = t495;
    *(uint64_t*)0x7fff001ff008 = v5420;

    // 0x140e98e94: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140e98eaa: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x140e98ef3: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001fed88 = 0xf4;

    // 0x140e98fd0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x76;
    *(uint8_t*)0x7fff001fee16 = 0xab;
    *(uint8_t*)0x7fff001fee15 = 0x2d;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0x11;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x16;
    *(uint64_t*)0x7fff001fee10 = v5846;

    // 0x140e99022: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xce4e50972742b2e6;

    // 0x140e99032: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5962;

    // 0x140e99103: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6194;

    // 0x140e99149: cmp r14, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x140e99156: movzx ecx, dl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x140e99159: and r9d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x140e9918a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t500;
    *(uint8_t*)0x7fff001fed86 = t501;
    *(uint8_t*)0x7fff001fed85 = t502;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint8_t*)0x7fff001fed83 = t504;
    *(uint8_t*)0x7fff001fed82 = t505;
    *(uint8_t*)0x7fff001fed81 = t506;
    *(uint64_t*)0x7fff001fed80 = v6313;

    // 0x140e9919b: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t507;
    *(uint8_t*)0x7fff001fedf6 = t508;
    *(uint8_t*)0x7fff001fedf5 = t509;
    *(uint8_t*)0x7fff001fedf4 = t510;
    *(uint8_t*)0x7fff001fedf3 = t511;
    *(uint8_t*)0x7fff001fedf2 = t512;
    *(uint8_t*)0x7fff001fedf1 = t513;
    *(uint64_t*)0x7fff001fedf0 = v6385;

    // 0x140e991cb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t514;
    *(uint8_t*)0x7fff001fedd6 = t515;
    *(uint8_t*)0x7fff001fedd5 = t516;
    *(uint8_t*)0x7fff001fedd4 = t517;
    *(uint8_t*)0x7fff001fedd3 = t518;
    *(uint8_t*)0x7fff001fedd2 = t519;
    *(uint8_t*)0x7fff001fedd1 = t520;
    *(uint64_t*)0x7fff001fedd0 = v6453;

    // 0x140e99237: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6324;

    // 0x140e992dc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t521;
    *(uint8_t*)0x7fff001fee1e = t522;
    *(uint8_t*)0x7fff001fee1d = t523;
    *(uint8_t*)0x7fff001fee1c = t524;
    *(uint8_t*)0x7fff001fee1b = t525;
    *(uint8_t*)0x7fff001fee1a = t526;
    *(uint8_t*)0x7fff001fee19 = t527;
    *(uint64_t*)0x7fff001fee18 = v6784;

    // 0x140e99340: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t521;
    *(uint8_t*)0x7fff001fee46 = t522;
    *(uint8_t*)0x7fff001fee45 = t523;
    *(uint8_t*)0x7fff001fee44 = t524;
    *(uint8_t*)0x7fff001fee43 = t525;
    *(uint8_t*)0x7fff001fee42 = t526;
    *(uint8_t*)0x7fff001fee41 = t527;
    *(uint64_t*)0x7fff001fee40 = v6784;

    // 0x140e99343: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t528;
    *(uint8_t*)0x7fff001fee4e = t529;
    *(uint8_t*)0x7fff001fee4d = t530;
    *(uint8_t*)0x7fff001fee4c = t531;
    *(uint8_t*)0x7fff001fee4b = t532;
    *(uint8_t*)0x7fff001fee4a = t533;
    *(uint8_t*)0x7fff001fee49 = t534;
    *(uint64_t*)0x7fff001fee48 = v6917;

    // 0x140e9934b: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t535;
    *(uint8_t*)0x7fff001fee76 = t536;
    *(uint8_t*)0x7fff001fee75 = t537;
    *(uint8_t*)0x7fff001fee74 = t538;
    *(uint8_t*)0x7fff001fee73 = t539;
    *(uint8_t*)0x7fff001fee72 = t540;
    *(uint8_t*)0x7fff001fee71 = t541;
    *(uint64_t*)0x7fff001fee70 = v6949;

    // 0x140e99386: or eax, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x140e99389: cmp r15, r12
    *(bytes<0>*)<sym> = v6998;

    // 0x140e9938c: adc esi, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x140e99392: cmp r15, r14
    *(bytes<0>*)<sym> = v6998;

    // 0x140e99395: sbb esi, eax
    *(bytes<0>*)<sym> = t544;

    // 0x140e993af: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t545;
    *(uint8_t*)0x7fff001fef2e = t546;
    *(uint8_t*)0x7fff001fef2d = t547;
    *(uint8_t*)0x7fff001fef2c = t548;
    *(uint8_t*)0x7fff001fef2b = t549;
    *(uint8_t*)0x7fff001fef2a = t550;
    *(uint8_t*)0x7fff001fef29 = t551;
    *(uint64_t*)0x7fff001fef28 = v7098;

    // 0x140e99453: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t552;
    *(uint8_t*)0x7fff001fef36 = t553;
    *(uint8_t*)0x7fff001fef35 = t554;
    *(uint8_t*)0x7fff001fef34 = t555;
    *(uint8_t*)0x7fff001fef33 = t556;
    *(uint8_t*)0x7fff001fef32 = t557;
    *(uint8_t*)0x7fff001fef31 = t558;
    *(uint64_t*)0x7fff001fef30 = v7296;

    // 0x140e99481: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t559;
    *(uint8_t*)0x7fff001fef46 = t560;
    *(uint8_t*)0x7fff001fef45 = t561;
    *(uint8_t*)0x7fff001fef44 = t562;
    *(uint8_t*)0x7fff001fef43 = t563;
    *(uint8_t*)0x7fff001fef42 = t564;
    *(uint8_t*)0x7fff001fef41 = t565;
    *(uint64_t*)0x7fff001fef40 = v7331;

    // 0x140e9948f: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t566;
    *(uint8_t*)0x7fff001fef9e = t567;
    *(uint8_t*)0x7fff001fef9d = t568;
    *(uint8_t*)0x7fff001fef9c = t569;
    *(uint8_t*)0x7fff001fef9b = t570;
    *(uint8_t*)0x7fff001fef9a = t571;
    *(uint8_t*)0x7fff001fef99 = t572;
    *(uint64_t*)0x7fff001fef98 = v7346;

    // 0x140e99502: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
    *(uint64_t*)0x7fff001fefb0 = v7465;

    // 0x140e99584: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v7634;

    // 0x1403e10e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x10;
    *(uint64_t*)0x7fff001fee38 = 0x1403e10ee;

    // 0x1403e10f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x10;
    *(uint64_t*)0x7fff001feff8 = 0x1403e10fa;

    // 0xeb884b3eae5354f6: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t587;
    *(uint8_t*)0xeb884b3eae5354f6 = t587;

    // 0xeb884b3eae5354f8: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t588;
    *(uint8_t*)0xeb884b3eae5354f6 = t588;

    // 0xeb884b3eae5354fa: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t589;
    *(uint8_t*)0xeb884b3eae5354f6 = t589;

    // 0xeb884b3eae5354fc: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t590;
    *(uint8_t*)0xeb884b3eae5354f6 = t590;

    // 0xeb884b3eae5354fe: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t591;
    *(uint8_t*)0xeb884b3eae5354f6 = t591;

    // 0xeb884b3eae535500: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t592;
    *(uint8_t*)0xeb884b3eae5354f6 = t592;

    // 0xeb884b3eae535502: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t593;
    *(uint8_t*)0xeb884b3eae5354f6 = t593;

    // 0xeb884b3eae535504: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t594;
    *(uint8_t*)0xeb884b3eae5354f6 = t594;

    // 0xeb884b3eae535506: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t595;
    *(uint8_t*)0xeb884b3eae5354f6 = t595;

    // 0xeb884b3eae535508: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t596;
    *(uint8_t*)0xeb884b3eae5354f6 = t596;

    // 0xeb884b3eae53550a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t597;
    *(uint8_t*)0xeb884b3eae5354f6 = t597;

    // 0xeb884b3eae53550c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t598;
    *(uint8_t*)0xeb884b3eae5354f6 = t598;

    // 0xeb884b3eae53550e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t599;
    *(uint8_t*)0xeb884b3eae5354f6 = t599;

    // 0xeb884b3eae535510: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t600;
    *(uint8_t*)0xeb884b3eae5354f6 = t600;

    // 0xeb884b3eae535512: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t601;
    *(uint8_t*)0xeb884b3eae5354f6 = t601;

    // 0xeb884b3eae535514: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t602;
    *(uint8_t*)0xeb884b3eae5354f6 = t602;

    // 0xeb884b3eae535516: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t603;
    *(uint8_t*)0xeb884b3eae5354f6 = t603;

    // 0xeb884b3eae535518: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t604;
    *(uint8_t*)0xeb884b3eae5354f6 = t604;

    // 0xeb884b3eae53551a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t605;
    *(uint8_t*)0xeb884b3eae5354f6 = t605;

    // 0xeb884b3eae53551c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t606;
    *(uint8_t*)0xeb884b3eae5354f6 = t606;

    // 0xeb884b3eae53551e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t607;
    *(uint8_t*)0xeb884b3eae5354f6 = t607;

    // 0xeb884b3eae535520: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t608;
    *(uint8_t*)0xeb884b3eae5354f6 = t608;

    // 0xeb884b3eae535522: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t609;
    *(uint8_t*)0xeb884b3eae5354f6 = t609;

    // 0xeb884b3eae535524: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t610;
    *(uint8_t*)0xeb884b3eae5354f6 = t610;

    // 0xeb884b3eae535526: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t611;
    *(uint8_t*)0xeb884b3eae5354f6 = t611;

    // 0xeb884b3eae535528: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t612;
    *(uint8_t*)0xeb884b3eae5354f6 = t612;

    // 0xeb884b3eae53552a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t613;
    *(uint8_t*)0xeb884b3eae5354f6 = t613;

    // 0xeb884b3eae53552c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t614;
    *(uint8_t*)0xeb884b3eae5354f6 = t614;

    // 0xeb884b3eae53552e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t615;
    *(uint8_t*)0xeb884b3eae5354f6 = t615;

    // 0xeb884b3eae535530: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t616;
    *(uint8_t*)0xeb884b3eae5354f6 = t616;

    // 0xeb884b3eae535532: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t617;
    *(uint8_t*)0xeb884b3eae5354f6 = t617;

    // 0xeb884b3eae535534: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t618;
    *(uint8_t*)0xeb884b3eae5354f6 = t618;

    // 0xeb884b3eae535536: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t619;
    *(uint8_t*)0xeb884b3eae5354f6 = t619;

    // 0xeb884b3eae535538: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t620;
    *(uint8_t*)0xeb884b3eae5354f6 = t620;

    // 0xeb884b3eae53553a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t621;
    *(uint8_t*)0xeb884b3eae5354f6 = t621;

    // 0xeb884b3eae53553c: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t622;
    *(uint8_t*)0xeb884b3eae5354f6 = t622;

    // 0xeb884b3eae53553e: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t623;
    *(uint8_t*)0xeb884b3eae5354f6 = t623;

    // 0xeb884b3eae535540: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t624;
    *(uint8_t*)0xeb884b3eae5354f6 = t624;

    // 0xeb884b3eae535542: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t625;
    *(uint8_t*)0xeb884b3eae5354f6 = t625;

    // 0xeb884b3eae535544: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t626;
    *(uint8_t*)0xeb884b3eae5354f6 = t626;

    // 0xeb884b3eae535546: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t627;
    *(uint8_t*)0xeb884b3eae5354f6 = t627;

    // 0xeb884b3eae535548: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t628;
    *(uint8_t*)0xeb884b3eae5354f6 = t628;

    // 0xeb884b3eae53554a: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = t629;
    *(uint8_t*)0xeb884b3eae5354f6 = t629;
```
