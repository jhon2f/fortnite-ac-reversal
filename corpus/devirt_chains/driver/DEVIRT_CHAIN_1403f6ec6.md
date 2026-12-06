# Devirtualized pseudocode — chain driver_1403f6ec6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f6ec6` |
| seed | `0xb3287447b7b0da4c` |
| insns_emulated | `3559` |
| expected_insns | `996` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x138a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6077 |
| stmts after lifting | 2101 |
| constant-only writes before fold | 1113 |
| constant-only writes after fold  | 1113 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 582 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x138c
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
   t73 = (v3585 | v3558)
   t74 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
   t75 = (v3995 & v4006)
   t76 = (v4006 >> 0x22)
   t77 = zext<?>(v4085)
   t78 = (v4098 >> 0x1b)
   t79 = zext<?>(v4169)
   t80 = zext<?>(v4177)
   t81 = (v4185 >> 0x1c)
   t82 = zext<?>(v4212)
   t83 = concat(0x0, (((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4255)
   t85 = zext<?>(v4266)
   t86 = zext<?>(v4290)
   t87 = (v4282 << 0x1c)
   t88 = (v4178 | v4298)
   t89 = (v4066 >> 0x38)
   t90 = concat(0x0, (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4380)
   t92 = concat(extract<63:8>(v4381), ((v4394 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v4267), 0x0)
   t96 = concat(extract<63:8>(v4473), (extract<7:0>(v4473) + (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))))
   t97 = (v4489 & v4305)
   t98 = zext<?>(v4507)
   t99 = (v4508 << 0x38)
  t100 = (v4491 | v4510)
  t101 = (v4524 + v4659)
  t102 = (v4659 - v5374)
  t103 = (v5374 + v4638)
  t104 = (v5394 + v5392)
  t105 = (v5376 + v5361)
  t106 = (v5982 ^ v5980)
  t107 = (v5984 * v5980)
  t108 = (v5995 >> 0x3c)
  t109 = (v6004 >> 0x20)
  t110 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
  t111 = (v6013 ^ v5991)
  t112 = (v6029 ^ v6027)
  t113 = (v6031 * v6027)
  t114 = (v6042 >> 0x3c)
  t115 = (v6051 >> 0x20)
  t116 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t117 = (v6020 * v5980)
  t118 = (v6060 ^ v6038)
  t119 = (v6071 * v6027)
  t120 = (v6078 ^ v6067)
  t121 = (v6091 ^ v6089)
  t122 = (v6093 * v6089)
  t123 = (v6104 >> 0x3c)
  t124 = (v6113 >> 0x20)
  t125 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
  t126 = (v6129 ^ v6082)
  t127 = (v6122 ^ v6100)
  t128 = (v6138 * v6089)
  t129 = (v6145 ^ v6067)
  t130 = (v6156 ^ v6149)
  t131 = (v6158 | v6131)
  t132 = concat(extract<63:8>(v6211), ((v6216 == 1) ? 0x1 : 0x0))
  t133 = (v6222 ^ v6220)
  t134 = (v6224 * v6220)
  t135 = (v6235 >> 0x3c)
  t136 = (v6244 >> 0x20)
  t137 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t138 = concat(extract<63:8>(v6211), (((v6216 == 1) ? 0x1 : 0x0) & 0x1))
  t139 = (v6253 ^ v6231)
  t140 = (v6267 * v6220)
  t141 = (v6274 ^ v6067)
  t142 = concat(0x0, ((v6293 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v6300)
  t144 = zext<?>(v6303)
  t145 = (v5206 - v5249)
  t146 = (v6352 | v6311)
  t147 = (v6324 * v6372)
  t148 = (v6379 + v5249)
  t149 = (v5249 ^ v6402)
  t150 = (v6404 * v6402)
  t151 = (v6415 >> 0x3c)
  t152 = (v6424 >> 0x20)
  t153 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
  t154 = (v6433 ^ v6411)
  t155 = (v6440 * v6402)
  t156 = (v6447 ^ v6067)
  t157 = (v6477 - v6469)
  t158 = (v6487 + v6479)
  t159 = (v6501 ^ v6497)
  t160 = (v6503 * v6497)
  t161 = (v6514 >> 0x3c)
  t162 = (v6523 >> 0x20)
  t163 = (v6525 >> (zext<64>(extract<7:0>(v6516)) & 0x3f))
  t164 = (v6489 * v6359)
  t165 = (v6539 + v6469)
  t166 = (v6532 ^ v6510)
  t167 = (v6551 * v6497)
  t168 = (v6558 ^ v3121)
  t169 = (v6569 - v6543)
  t170 = (v6594 - v6543)
  t171 = (v6614 ^ v6612)
  t172 = (v6616 * v6612)
  t173 = (v6627 >> 0x3c)
  t174 = (v6636 >> 0x20)
  t175 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
  t176 = (v6652 + v6604)
  t177 = (v6645 ^ v6623)
  t178 = (v6662 * v6612)
  t179 = (v6669 ^ v3360)
  t180 = (v6694 - v6543)
  t181 = (v6720 - v6686)
  t182 = (v6742 + v6734)
  t183 = (v6686 + v5180)
  t184 = (v6768 + v6760)
  t185 = (v6853 - v6845)
  t186 = (v6855 * v6874)
  t187 = (v6499 - v6845)
  t188 = (v6845 + v6881)
  t189 = (v6887 - v6881)
  t190 = (v6975 & v6985)
  t191 = (v6964 >> 0x29)
  t192 = zext<?>(v7019)
  t193 = zext<?>(v7035)
  t194 = zext<?>(v7059)
  t195 = (v7060 << 0x29)
  t196 = (v7082 - v7075)
  t197 = (v7084 * v6372)
  t198 = (v7092 + v7075)
  t199 = -(v7154)
  t200 = (v7156 * v7133)
  t201 = (v7164 + v7154)
  t202 = -(v7168)
  t203 = (v7222 - v7198)
  t204 = (v7224 - v7198)
  t205 = (v7402 - v7394)
  t206 = (v7404 * v6885)
  t207 = (v7394 + v7412)
  t208 = (v7425 - v7412)
  t209 = (v7449 + v7441)
  t210 = (v7484 - v7482)
  t211 = (v7494 + v7486)
  t212 = (v7496 * v6872)
  t213 = (v7504 + v7482)
  t214 = (v7516 - v7508)
  t215 = (v6562 - v7508)
  t216 = (v7546 + v7538)
  t217 = (v6673 - v7508)
  t218 = (v7584 + v7576)
  t219 = (v7508 + v5180)
  t220 = (v7618 + v7610)
  t221 = (v7689 * v6872)
  t222 = (v7679 - v7697)
  t223 = (v7709 + v7701)
  t224 = (v7731 + v7723)
  t225 = (v7753 + v7745)
  t226 = (v7775 + v7767)
  t227 = (v7797 + v7697)
  t228 = (v7845 + v7837)
  t229 = (v7847 + v6782)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3121)
  t315 = extract<55:48>(v3121)
  t316 = extract<47:40>(v3121)
  t317 = extract<39:32>(v3121)
  t318 = extract<31:24>(v3121)
  t319 = extract<23:16>(v3121)
  t320 = extract<15:8>(v3121)
  t321 = extract<63:56>(v2792)
  t322 = extract<55:48>(v2792)
  t323 = extract<47:40>(v2792)
  t324 = extract<39:32>(v2792)
  t325 = extract<31:24>(v2792)
  t326 = extract<23:16>(v2792)
  t327 = extract<15:8>(v2792)
  t328 = extract<63:56>(v3360)
  t329 = extract<55:48>(v3360)
  t330 = extract<47:40>(v3360)
  t331 = extract<39:32>(v3360)
  t332 = extract<31:24>(v3360)
  t333 = extract<23:16>(v3360)
  t334 = extract<15:8>(v3360)
  t335 = extract<31:0>(v4066)
  t336 = extract<63:56>(v4123)
  t337 = extract<55:48>(v4123)
  t338 = extract<47:40>(v4123)
  t339 = extract<39:32>(v4123)
  t340 = extract<31:24>(v4123)
  t341 = extract<23:16>(v4123)
  t342 = extract<15:8>(v4123)
  t343 = (v4085 & 0xfffffff)
  t344 = extract<31:0>(v4187)
  t345 = -(v4169)
  t346 = (v4212 + extract<31:0>(v4236))
  t347 = (v4255 & 0xfffffff)
  t348 = (0xfffffff & v4255)
  t349 = -(v4266)
  t350 = (extract<31:0>(v4187) + extract<31:0>(v4236))
  t351 = (v4380 & 0xfffffff)
  t352 = (extract<7:0>(v4473) + (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
  t353 = zext<?>(v4506)
  t354 = extract<63:56>(v4517)
  t355 = extract<55:48>(v4517)
  t356 = extract<47:40>(v4517)
  t357 = extract<39:32>(v4517)
  t358 = extract<31:24>(v4517)
  t359 = extract<23:16>(v4517)
  t360 = extract<15:8>(v4517)
  t361 = extract<63:56>(v4675)
  t362 = extract<55:48>(v4675)
  t363 = extract<47:40>(v4675)
  t364 = extract<39:32>(v4675)
  t365 = extract<31:24>(v4675)
  t366 = extract<23:16>(v4675)
  t367 = extract<15:8>(v4675)
  t368 = extract<63:56>(v5193)
  t369 = extract<55:48>(v5193)
  t370 = extract<47:40>(v5193)
  t371 = extract<39:32>(v5193)
  t372 = extract<31:24>(v5193)
  t373 = extract<23:16>(v5193)
  t374 = extract<15:8>(v5193)
  t375 = extract<63:56>(v5210)
  t376 = extract<55:48>(v5210)
  t377 = extract<47:40>(v5210)
  t378 = extract<39:32>(v5210)
  t379 = extract<31:24>(v5210)
  t380 = extract<23:16>(v5210)
  t381 = extract<15:8>(v5210)
  t382 = extract<63:56>(v5223)
  t383 = extract<55:48>(v5223)
  t384 = extract<47:40>(v5223)
  t385 = extract<39:32>(v5223)
  t386 = extract<31:24>(v5223)
  t387 = extract<23:16>(v5223)
  t388 = extract<15:8>(v5223)
  t389 = extract<63:56>(v5236)
  t390 = extract<55:48>(v5236)
  t391 = extract<47:40>(v5236)
  t392 = extract<39:32>(v5236)
  t393 = extract<31:24>(v5236)
  t394 = extract<23:16>(v5236)
  t395 = extract<15:8>(v5236)
  t396 = extract<63:56>(v5251)
  t397 = extract<55:48>(v5251)
  t398 = extract<47:40>(v5251)
  t399 = extract<39:32>(v5251)
  t400 = extract<31:24>(v5251)
  t401 = extract<23:16>(v5251)
  t402 = extract<15:8>(v5251)
  t403 = extract<63:56>(v5418)
  t404 = extract<55:48>(v5418)
  t405 = extract<47:40>(v5418)
  t406 = extract<39:32>(v5418)
  t407 = extract<31:24>(v5418)
  t408 = extract<23:16>(v5418)
  t409 = extract<15:8>(v5418)
  t410 = (v6278 - v6285)
  t411 = (((v6216 == 1) ? 0x1 : 0x0) & 0x1)
  t412 = zext<?>(v6299)
  t413 = (extract<31:0>(v6297) & v6300)
  t414 = extract<63:56>(v6311)
  t415 = extract<55:48>(v6311)
  t416 = extract<47:40>(v6311)
  t417 = extract<39:32>(v6311)
  t418 = extract<31:24>(v6303)
  t419 = extract<23:16>(v6303)
  t420 = extract<15:8>(v6303)
  t421 = extract<63:56>(v6383)
  t422 = extract<55:48>(v6383)
  t423 = extract<47:40>(v6383)
  t424 = extract<39:32>(v6383)
  t425 = extract<31:24>(v6383)
  t426 = extract<23:16>(v6383)
  t427 = extract<15:8>(v6383)
  t428 = extract<63:56>(v6451)
  t429 = extract<55:48>(v6451)
  t430 = extract<47:40>(v6451)
  t431 = extract<39:32>(v6451)
  t432 = extract<31:24>(v6451)
  t433 = extract<23:16>(v6451)
  t434 = extract<15:8>(v6451)
  t435 = extract<63:56>(v6782)
  t436 = extract<55:48>(v6782)
  t437 = extract<47:40>(v6782)
  t438 = extract<39:32>(v6782)
  t439 = extract<31:24>(v6782)
  t440 = extract<23:16>(v6782)
  t441 = extract<15:8>(v6782)
  t442 = extract<63:56>(v6915)
  t443 = extract<55:48>(v6915)
  t444 = extract<47:40>(v6915)
  t445 = extract<39:32>(v6915)
  t446 = extract<31:24>(v6915)
  t447 = extract<23:16>(v6915)
  t448 = extract<15:8>(v6915)
  t449 = extract<63:56>(v6947)
  t450 = extract<55:48>(v6947)
  t451 = extract<47:40>(v6947)
  t452 = extract<39:32>(v6947)
  t453 = extract<31:24>(v6947)
  t454 = extract<23:16>(v6947)
  t455 = extract<15:8>(v6947)
  t456 = extract<31:0>(v7003)
  t457 = (extract<31:0>(v7003) + zext<?>(v7029))
  t458 = (v7035 - (v7019 + zext<?>(v7053)))
  t459 = extract<63:56>(v7096)
  t460 = extract<55:48>(v7096)
  t461 = extract<47:40>(v7096)
  t462 = extract<39:32>(v7096)
  t463 = extract<31:24>(v7096)
  t464 = extract<23:16>(v7096)
  t465 = extract<15:8>(v7096)
  t466 = extract<63:56>(v7294)
  t467 = extract<55:48>(v7294)
  t468 = extract<47:40>(v7294)
  t469 = extract<39:32>(v7294)
  t470 = extract<31:24>(v7294)
  t471 = extract<23:16>(v7294)
  t472 = extract<15:8>(v7294)
  t473 = extract<63:56>(v7329)
  t474 = extract<55:48>(v7329)
  t475 = extract<47:40>(v7329)
  t476 = extract<39:32>(v7329)
  t477 = extract<31:24>(v7329)
  t478 = extract<23:16>(v7329)
  t479 = extract<15:8>(v7329)
  t480 = extract<63:56>(v7344)
  t481 = extract<55:48>(v7344)
  t482 = extract<47:40>(v7344)
  t483 = extract<39:32>(v7344)
  t484 = extract<31:24>(v7344)
  t485 = extract<23:16>(v7344)
  t486 = extract<15:8>(v7344)
  t487 = extract<63:56>(v7463)
  t488 = extract<55:48>(v7463)
  t489 = extract<47:40>(v7463)
  t490 = extract<39:32>(v7463)
  t491 = extract<31:24>(v7463)
  t492 = extract<23:16>(v7463)
  t493 = extract<15:8>(v7463)
  t494 = extract<63:56>(v7632)
  t495 = extract<55:48>(v7632)
  t496 = extract<47:40>(v7632)
  t497 = extract<39:32>(v7632)
  t498 = extract<31:24>(v7632)
  t499 = extract<23:16>(v7632)
  t500 = extract<15:8>(v7632)
  t501 = extract<7:0>(v7923)
  t502 = (0x2 * extract<7:0>(v7923))
  t503 = (0x3 * extract<7:0>(v7923))
  t504 = (0x4 * extract<7:0>(v7923))
  t505 = (0x5 * extract<7:0>(v7923))
  t506 = (0x6 * extract<7:0>(v7923))
  t507 = (0x7 * extract<7:0>(v7923))
  t508 = (0x8 * extract<7:0>(v7923))
  t509 = (0x9 * extract<7:0>(v7923))
  t510 = (0xa * extract<7:0>(v7923))
  t511 = (0xb * extract<7:0>(v7923))
  t512 = (0xc * extract<7:0>(v7923))
  t513 = (0xd * extract<7:0>(v7923))
  t514 = (0xe * extract<7:0>(v7923))
  t515 = (0xf * extract<7:0>(v7923))
  t516 = (0x10 * extract<7:0>(v7923))
  t517 = (0x11 * extract<7:0>(v7923))
  t518 = (0x12 * extract<7:0>(v7923))
  t519 = (0x13 * extract<7:0>(v7923))
  t520 = (0x14 * extract<7:0>(v7923))
  t521 = (0x15 * extract<7:0>(v7923))
  t522 = (0x16 * extract<7:0>(v7923))
  t523 = (0x17 * extract<7:0>(v7923))
  t524 = (0x18 * extract<7:0>(v7923))
  t525 = (0x19 * extract<7:0>(v7923))
  t526 = (0x1a * extract<7:0>(v7923))
  t527 = (0x1b * extract<7:0>(v7923))
  t528 = (0x1c * extract<7:0>(v7923))
  t529 = (0x1d * extract<7:0>(v7923))
  t530 = (0x1e * extract<7:0>(v7923))
  t531 = (0x1f * extract<7:0>(v7923))
  t532 = (0x20 * extract<7:0>(v7923))
  t533 = (0x21 * extract<7:0>(v7923))
  t534 = (0x22 * extract<7:0>(v7923))
  t535 = (0x23 * extract<7:0>(v7923))
  t536 = (0x24 * extract<7:0>(v7923))
  t537 = (0x25 * extract<7:0>(v7923))
  t538 = (0x26 * extract<7:0>(v7923))
  t539 = (0x27 * extract<7:0>(v7923))
  t540 = (0x28 * extract<7:0>(v7923))
  t541 = (0x29 * extract<7:0>(v7923))
  t542 = (0x2a * extract<7:0>(v7923))
  t543 = (0x2b * extract<7:0>(v7923))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142740930: mov rax, qword ptr [r12]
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

    // 0x140e98969: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140e98970: or rdx, rcx
    rdx = t73;

    // 0x140e98978: sete cl
    rcx = t74;

    // 0x140e98991: mov rsi, rcx
    rsi = v3643;

    // 0x140e98994: or rsi, rdx
    rsi = v3672;

    // 0x140e989ab: or rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e989af: or rdx, r14
    rdx = v3725;

    // 0x140e989b2: or rdx, rsi
    rdx = v3732;

    // 0x140e989c6: imul rcx, rdx
    rcx = v3757;

    // 0x140e989d7: mov rdi, rdx
    rdi = v3765;

    // 0x140e989f7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2838;

    // 0x140e989fb: imul rcx, rdx
    rcx = v3794;

    // 0x140e98a34: imul rsi, rdx
    rsi = v3863;

    // 0x140e98a45: mov r9, rsi
    r9 = v3875;

    // 0x140e98a48: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e98a74: sub rax, rdx
    rax = v3928;

    // 0x140e98a87: add r9, rdx
    r9 = v3954;

    // 0x140e98a8e: add r9, rsi
    r9 = v3962;

    // 0x140e98a95: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140e98aa7: mov rcx, r13
    rcx = v3993;

    // 0x140e98aad: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e98ab5: and rax, rsi
    rax = t75;

    // 0x140e98abc: mov rcx, r13
    rcx = v3993;

    // 0x140e98ac6: shr rsi, 0x22
    rsi = t76;

    // 0x140e98ad4: add rsi, rax
    rsi = v4015;

    // 0x140e98ad7: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    r9 = t77;

    // 0x140e98aea: mov ebx, r9d
    rbx = t77;

    // 0x140e98aed: sub r9d, eax
    r9 = t77;

    // 0x140e98af0: mov rax, r8
    rax = v4066;

    // 0x140e98af3: shr rax, 0x1b
    rax = t78;

    // 0x140e98af7: mov rcx, rsi
    rcx = v4058;

    // 0x140e98b00: imul rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140e98b2a: and ebx, edi
    rbx = t79;

    // 0x140e98b2c: and r9d, edi
    r9 = t80;

    // 0x140e98b2f: mov r10, r8
    r10 = v4066;

    // 0x140e98b32: shr r10, 0x1c
    r10 = t81;

    // 0x140e98b36: mov r11, rsi
    r11 = v4058;

    // 0x140e98b43: add r11d, r10d
    r11 = t82;

    // 0x140e98b4a: seta dl
    rdx = t83;

    // 0x140e98b55: add r11d, edx
    r11 = t84;

    // 0x140e98b58: mov ebx, r11d
    rbx = t84;

    // 0x140e98b5b: and ebx, edi
    rbx = t85;

    // 0x140e98b5d: sub r11d, ecx
    r11 = t84;

    // 0x140e98b60: sub r11d, eax
    r11 = t84;

    // 0x140e98b63: and edi, r11d
    rdi = t86;

    // 0x140e98b66: shl r11, 0x1c
    r11 = t87;

    // 0x140e98b6a: or r9, r11
    r9 = t88;

    // 0x140e98b6d: mov r11, rsi
    r11 = v4058;

    // 0x140e98b86: shr r8, 0x38
    r8 = t89;

    // 0x140e98b91: seta r14b
    r14 = t90;

    // 0x140e98b95: add r10d, edx
    r10 = t91;

    // 0x140e98b9f: sete r10b
    r10 = t92;

    // 0x140e98ba3: and dl, r10b
    rdx = t93;

    // 0x140e98ba6: or dl, r14b
    rdx = t94;

    // 0x140e98bab: seta bl
    rbx = t95;

    // 0x140e98bc5: add r8b, r11b
    r8 = v4356;

    // 0x140e98bc8: add r8b, dl
    r8 = t96;

    // 0x140e98bd5: and rcx, r9
    rcx = t97;

    // 0x140e98bd8: add r8b, al
    r8 = t96;

    // 0x140e98bdb: movzx eax, r8b
    rax = t98;

    // 0x140e98bdf: shl rax, 0x38
    rax = t99;

    // 0x140e98be3: or rcx, rax
    rcx = t100;

    // 0x140e98be6: mov rdx, rcx
    rdx = v4517;

    // 0x140e98bf5: mov r9, r13
    r9 = v3993;

    // 0x140e98bfb: mov rdi, r13
    rdi = v3993;

    // 0x140e98bfe: mov rbx, r13
    rbx = v3993;

    // 0x140e98c13: mov rsi, rax
    rsi = v4577;

    // 0x140e98c21: mov rcx, r8
    rcx = v4590;

    // 0x140e98c33: add rcx, r10
    rcx = v4603;

    // 0x140e98c36: mov r10, rcx
    r10 = v4618;

    // 0x140e98c39: add rcx, rsi
    rcx = v4583;

    // 0x140e98c3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4140;

    // 0x140e98c55: add rdx, r14
    rdx = t101;

    // 0x140e98c58: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4667;

    // 0x140e98cb3: mov rcx, rsi
    rcx = v4699;

    // 0x140e98cba: mov r11, rbx
    r11 = v4550;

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
    rsi = v3816;

    // 0x140e98e40: mov rdx, rcx
    rdx = v5354;

    // 0x140e98e47: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4675;

    // 0x140e98e4b: sub r14, rcx
    r14 = t102;

    // 0x140e98e4e: add rcx, qword ptr [rbp - 0x10]
    rcx = t103;

    // 0x140e98e52: mov rsi, rcx
    rsi = v5384;

    // 0x140e98e5f: add rcx, rsi
    rcx = t104;

    // 0x140e98e62: add r14, rdx
    r14 = t105;

    // 0x140e98e65: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3008;

    // 0x140e98e6d: add rcx, r14
    rcx = v5396;

    // 0x140e98e7a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3974;

    // 0x140e98e8b: mov rdi, rax
    rdi = v5208;

    // 0x140e98e9c: mov r9, rdi
    r9 = v5476;

    // 0x140e98ecb: or rax, rcx
    rax = v5533;

    // 0x140e98ece: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e98ed2: or rdx, rsi
    rdx = v5556;

    // 0x140e98edf: imul rcx, rdx
    rcx = v5567;

    // 0x140e98ee3: mov rdx, rcx
    rdx = v5575;

    // 0x140e98ee6: mov r14, qword ptr [rbp - 0x30]
    r14 = v2796;

    // 0x140e98f00: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3993;

    // 0x140e98f04: mov rax, rsi
    rax = v5606;

    // 0x140e98f07: xor rax, rdx
    rax = v5604;

    // 0x140e98f0e: mov rcx, rax
    rcx = v5617;

    // 0x140e98f15: mov rdi, rax
    rdi = v5617;

    // 0x140e98f22: mov r10, rdi
    r10 = v5646;

    // 0x140e98f2f: mov r9, rsi
    r9 = v5606;

    // 0x140e98f32: xor r9, rdi
    r9 = v5655;

    // 0x140e98f39: mov rcx, r9
    rcx = v5666;

    // 0x140e98f40: mov rax, r9
    rax = v5666;

    // 0x140e98f5f: mov rdi, rsi
    rdi = v5606;

    // 0x140e98f62: xor rdi, rdx
    rdi = v5710;

    // 0x140e98f69: mov rcx, rdi
    rcx = v5721;

    // 0x140e98f70: mov r9, rdi
    r9 = v5721;

    // 0x140e98f9b: mov r9, rsi
    r9 = v5606;

    // 0x140e98f9e: xor r9, rdx
    r9 = v5777;

    // 0x140e98fa5: mov rcx, r9
    rcx = v5788;

    // 0x140e98fac: mov r11, r9
    r11 = v5788;

    // 0x140e98ff3: mov r9, rsi
    r9 = v5606;

    // 0x140e98ff6: xor r9, rdi
    r9 = v5888;

    // 0x140e98ffd: mov rcx, r9
    rcx = v5899;

    // 0x140e99004: mov rbx, r9
    rbx = v5899;

    // 0x140e9902f: mov rsi, rax
    rsi = v5960;

    // 0x140e99040: mov rdi, r8
    rdi = v5249;

    // 0x140e99043: xor rdi, rdx
    rdi = t106;

    // 0x140e99046: imul rdi, rdx
    rdi = t107;

    // 0x140e9904a: mov rcx, rdi
    rcx = v5991;

    // 0x140e9904d: shr rcx, 0x3c
    rcx = t108;

    // 0x140e99051: mov rax, rdi
    rax = v5991;

    // 0x140e99054: shr rax, 0x20
    rax = t109;

    // 0x140e99058: shr rax, cl
    rax = t110;

    // 0x140e9905b: xor rax, rdi
    rax = t111;

    // 0x140e99068: mov rbx, r8
    rbx = v5249;

    // 0x140e9906b: xor rbx, r9
    rbx = t112;

    // 0x140e9906e: imul rbx, r9
    rbx = t113;

    // 0x140e99072: mov rcx, rbx
    rcx = v6038;

    // 0x140e99075: shr rcx, 0x3c
    rcx = t114;

    // 0x140e99079: mov rdi, rbx
    rdi = v6038;

    // 0x140e9907c: shr rdi, 0x20
    rdi = t115;

    // 0x140e99080: shr rdi, cl
    rdi = t116;

    // 0x140e99083: imul rax, rdx
    rax = t117;

    // 0x140e99087: xor rdi, rbx
    rdi = t118;

    // 0x140e9908a: imul rdi, r9
    rdi = t119;

    // 0x140e9908e: xor rdi, rax
    rdi = t120;

    // 0x140e9909b: mov r9, r8
    r9 = v5249;

    // 0x140e9909e: xor r9, rdx
    r9 = t121;

    // 0x140e990a1: imul r9, rdx
    r9 = t122;

    // 0x140e990a5: mov rcx, r9
    rcx = v6100;

    // 0x140e990a8: shr rcx, 0x3c
    rcx = t123;

    // 0x140e990ac: mov rbx, r9
    rbx = v6100;

    // 0x140e990af: shr rbx, 0x20
    rbx = t124;

    // 0x140e990b3: shr rbx, cl
    rbx = t125;

    // 0x140e990c0: xor rcx, rdi
    rcx = t126;

    // 0x140e990c3: xor rbx, r9
    rbx = t127;

    // 0x140e990c6: imul rbx, rdx
    rbx = t128;

    // 0x140e990ca: xor rbx, rax
    rbx = t129;

    // 0x140e990d7: xor rdx, rbx
    rdx = t130;

    // 0x140e990de: mov r10, qword ptr [rbp - 0x18]
    r10 = v2838;

    // 0x140e990e5: mov rsi, r14
    rsi = v5581;

    // 0x140e990f5: sub rdi, r11
    rdi = v6182;

    // 0x140e990fc: imul rdi, r9
    rdi = v6184;

    // 0x140e99100: mov r12, r9
    r12 = v6192;

    // 0x140e99107: or rdx, rcx
    rdx = t131;

    // 0x140e9910a: sete dl
    rdx = t132;

    // 0x140e99117: mov rbx, r8
    rbx = v5249;

    // 0x140e9911a: xor rbx, r9
    rbx = t133;

    // 0x140e9911d: imul rbx, r9
    rbx = t134;

    // 0x140e99121: mov rcx, rbx
    rcx = v6231;

    // 0x140e99124: shr rcx, 0x3c
    rcx = t135;

    // 0x140e99128: mov r14, rbx
    r14 = v6231;

    // 0x140e9912b: shr r14, 0x20
    r14 = t136;

    // 0x140e9912f: shr r14, cl
    r14 = t137;

    // 0x140e99132: and dl, r10b
    rdx = t138;

    // 0x140e99135: xor r14, rbx
    r14 = t139;

    // 0x140e99138: imul r14, r9
    r14 = t140;

    // 0x140e9913c: xor r14, rax
    r14 = t141;

    // 0x140e99152: sete r9b
    r9 = t142;

    // 0x140e99156: movzx ecx, dl
    rcx = t143;

    // 0x140e99159: and r9d, ecx
    r9 = t144;

    // 0x140e9915c: mov rdx, r9
    rdx = v6304;

    // 0x140e9915f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2976;

    // 0x140e9916a: sub r15, r8
    r15 = t145;

    // 0x140e9916d: mov r9, r12
    r9 = v6198;

    // 0x140e99170: or r9, r13
    r9 = v6332;

    // 0x140e99173: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3603;

    // 0x140e9917a: or r9, rbx
    r9 = v6334;

    // 0x140e9917d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3687;

    // 0x140e99184: or r9, rsi
    r9 = v6343;

    // 0x140e99187: mov r12, rdx
    r12 = v6311;

    // 0x140e99191: or r9, rdx
    r9 = t146;

    // 0x140e99194: imul r15, r9
    r15 = t147;

    // 0x140e99198: add r15, r8
    r15 = t148;

    // 0x140e991a9: xor r8, r15
    r8 = t149;

    // 0x140e991ac: imul r8, r15
    r8 = t150;

    // 0x140e991b0: mov rcx, r8
    rcx = v6411;

    // 0x140e991b3: shr rcx, 0x3c
    rcx = t151;

    // 0x140e991b7: mov rdx, r8
    rdx = v6411;

    // 0x140e991ba: shr rdx, 0x20
    rdx = t152;

    // 0x140e991be: shr rdx, cl
    rdx = t153;

    // 0x140e991c1: xor rdx, r8
    rdx = t154;

    // 0x140e991c4: imul rdx, r15
    rdx = t155;

    // 0x140e991c8: xor rdx, rax
    rdx = t156;

    // 0x140e991cf: add rdi, r11
    rdi = v6194;

    // 0x140e991d2: mov rax, rdx
    rax = v6451;

    // 0x140e991d5: sub rax, rdi
    rax = t157;

    // 0x140e991e2: add r14, rax
    r14 = t158;

    // 0x140e991ef: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2792;

    // 0x140e991f6: mov r15, r10
    r15 = v6499;

    // 0x140e991f9: xor r15, rax
    r15 = t159;

    // 0x140e991fc: imul r15, rax
    r15 = t160;

    // 0x140e99200: mov rcx, r15
    rcx = v6510;

    // 0x140e99203: shr rcx, 0x3c
    rcx = t161;

    // 0x140e99207: mov r11, r15
    r11 = v6510;

    // 0x140e9920a: shr r11, 0x20
    r11 = t162;

    // 0x140e9920e: shr r11, cl
    r11 = t163;

    // 0x140e99211: imul r14, r12
    r14 = t164;

    // 0x140e99215: add r14, rdi
    r14 = t165;

    // 0x140e99218: xor r11, r15
    r11 = t166;

    // 0x140e9921b: imul r11, rax
    r11 = t167;

    // 0x140e9921f: xor r11, qword ptr [rbp - 0x108]
    r11 = t168;

    // 0x140e99230: sub rdi, r14
    rdi = t169;

    // 0x140e9923b: mov r15, r11
    r15 = v6562;

    // 0x140e9923e: sub r15, r14
    r15 = t170;

    // 0x140e99241: sub r15, rdi
    r15 = v6596;

    // 0x140e9924e: mov rax, r10
    rax = v6499;

    // 0x140e99251: xor rax, r12
    rax = t171;

    // 0x140e99254: imul rax, r12
    rax = t172;

    // 0x140e99258: mov rcx, rax
    rcx = v6623;

    // 0x140e9925b: shr rcx, 0x3c
    rcx = t173;

    // 0x140e9925f: mov r8, rax
    r8 = v6623;

    // 0x140e99262: shr r8, 0x20
    r8 = t174;

    // 0x140e99266: shr r8, cl
    r8 = t175;

    // 0x140e99273: add rcx, r15
    rcx = t176;

    // 0x140e99276: xor r8, rax
    r8 = t177;

    // 0x140e99279: imul r8, r12
    r8 = t178;

    // 0x140e9927d: xor r8, qword ptr [rbp - 0xf8]
    r8 = t179;

    // 0x140e9928c: add rax, r14
    rax = v6543;

    // 0x140e9928f: mov r15, r8
    r15 = v6673;

    // 0x140e99292: sub r15, r14
    r15 = t180;

    // 0x140e99295: sub r15, rdi
    r15 = v6696;

    // 0x140e99298: sub r15, rcx
    r15 = v6704;

    // 0x140e992a5: sub rcx, rax
    rcx = t181;

    // 0x140e992ad: sub r15, rcx
    r15 = v6712;

    // 0x140e992ba: add r14, r15
    r14 = t182;

    // 0x140e992bd: add rax, qword ptr [rbp - 0x28]
    rax = t183;

    // 0x140e992c1: add rax, rcx
    rax = v6752;

    // 0x140e992ce: add rdx, rax
    rdx = t184;

    // 0x140e992d9: add rdx, r14
    rdx = v6770;

    // 0x140e992e0: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x140e992ec: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5268;

    // 0x140e992f3: mov rax, r15
    rax = v6820;

    // 0x140e992f9: mov r14, qword ptr [rbp - 0x88]
    r14 = v5236;

    // 0x140e99300: sub r14, rax
    r14 = v6831;

    // 0x140e99303: imul r14, qword ptr [rbp - 0x10]
    r14 = v6833;

    // 0x140e99308: add r14, rax
    r14 = v6841;

    // 0x140e9930b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5193;

    // 0x140e99312: sub rcx, r14
    rcx = t185;

    // 0x140e99315: mov rax, rbx
    rax = v6341;

    // 0x140e99318: or rax, r13
    rax = v6322;

    // 0x140e9931b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6311;

    // 0x140e99322: or rax, rdi
    rax = v6872;

    // 0x140e99325: imul rcx, rax
    rcx = t186;

    // 0x140e99329: mov r13, rax
    r13 = v6874;

    // 0x140e9932c: sub r10, r14
    r10 = t187;

    // 0x140e9932f: add r14, rcx
    r14 = t188;

    // 0x140e99332: sub r10, rcx
    r10 = t189;

    // 0x140e99339: add r10, r14
    r10 = v6895;

    // 0x140e9933c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x140e99347: mov rax, qword ptr [rbp - 0x40]
    rax = v6383;

    // 0x140e9934f: mov rsi, r15
    rsi = v6820;

    // 0x140e99352: mov rax, r15
    rax = v6820;

    // 0x140e99355: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5210;

    // 0x140e9935c: or rax, r10
    rax = v6964;

    // 0x140e9935f: lea r14, [r15 + r10]
    r14 = v6964;

    // 0x140e99363: mov r15, r14
    r15 = v6973;

    // 0x140e99373: mov r12, rsi
    r12 = v6960;

    // 0x140e99379: and r15, rcx
    r15 = t190;

    // 0x140e9937c: shr r10, 0x29
    r10 = t191;

    // 0x140e99386: or eax, r10d
    rax = t192;

    // 0x140e9938c: adc esi, r10d
    rsi = t193;

    // 0x140e99395: sbb esi, eax
    rsi = t194;

    // 0x140e99397: shl rsi, 0x29
    rsi = t195;

    // 0x140e9939b: or rsi, r14
    rsi = v7068;

    // 0x140e9939e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5223;

    // 0x140e993a5: sub rax, rsi
    rax = t196;

    // 0x140e993a8: imul rax, r9
    rax = t197;

    // 0x140e993ac: add rax, rsi
    rax = t198;

    // 0x140e993b6: mov rax, qword ptr [rbp - 0x100]
    rax = v3705;

    // 0x140e993c6: or rax, rdi
    rax = v6872;

    // 0x140e993d3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3993;

    // 0x140e993e9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4517;

    // 0x140e993f0: sub rsi, r10
    rsi = t199;

    // 0x140e993f3: imul rsi, rax
    rsi = t200;

    // 0x140e993f7: add rsi, r10
    rsi = t201;

    // 0x140e993fa: sub rcx, rsi
    rcx = t202;

    // 0x140e993fd: mov r9, qword ptr [rbp - 0x38]
    r9 = v6322;

    // 0x140e99405: sub rdx, rsi
    rdx = t202;

    // 0x140e99408: add rsi, rcx
    rsi = v7168;

    // 0x140e9940b: sub rdx, rcx
    rdx = v7190;

    // 0x140e9940e: mov r15, qword ptr [rbp - 0x90]
    r15 = v3603;

    // 0x140e99423: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5354;

    // 0x140e9942b: sub rcx, rsi
    rcx = t203;

    // 0x140e9942e: sub rax, rsi
    rax = t204;

    // 0x140e99431: add rsi, rdx
    rsi = v7198;

    // 0x140e99434: sub rcx, rdx
    rcx = v7228;

    // 0x140e99437: sub rax, rdx
    rax = v7236;

    // 0x140e9943f: add rsi, rcx
    rsi = v7244;

    // 0x140e99442: sub rax, rcx
    rax = v7260;

    // 0x140e99445: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3643;

    // 0x140e99450: add rax, rsi
    rax = v7272;

    // 0x140e99464: imul rax, qword ptr [rbp - 0x110]
    rax = v7313;

    // 0x140e99479: imul rcx, qword ptr [rbp - 0x88]
    rcx = v5236;

    // 0x140e99488: mov rax, qword ptr [rbp - 0xf0]
    rax = v4123;

    // 0x140e994a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2796;

    // 0x140e994a7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5287;

    // 0x140e994ab: sub rax, rsi
    rax = v7361;

    // 0x140e994bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6192;

    // 0x140e994bf: imul rcx, r10
    rcx = v7380;

    // 0x140e994c3: add rcx, rsi
    rcx = v7390;

    // 0x140e994c6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5251;

    // 0x140e994cd: sub rsi, rcx
    rsi = t205;

    // 0x140e994d0: imul rsi, r13
    rsi = t206;

    // 0x140e994e4: add rcx, rsi
    rcx = t207;

    // 0x140e994e7: sub rax, rsi
    rax = t208;

    // 0x140e994f4: add rdx, rax
    rdx = t209;

    // 0x140e994ff: add rdx, rcx
    rdx = v7433;

    // 0x140e99509: mov rax, qword ptr [rbp - 0x20]
    rax = v5844;

    // 0x140e9950d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6451;

    // 0x140e99511: sub rdx, rax
    rdx = t210;

    // 0x140e9951e: add rcx, rdx
    rcx = t211;

    // 0x140e99521: imul rcx, rdi
    rcx = t212;

    // 0x140e99525: add rcx, rax
    rcx = t213;

    // 0x140e99532: sub rax, rcx
    rax = t214;

    // 0x140e99539: sub r11, rcx
    r11 = t215;

    // 0x140e9953c: sub r11, rax
    r11 = v7530;

    // 0x140e99549: add rdx, r11
    rdx = t216;

    // 0x140e99550: sub r8, rcx
    r8 = t217;

    // 0x140e99553: sub r8, rax
    r8 = v7560;

    // 0x140e99556: sub r8, rdx
    r8 = v7568;

    // 0x140e99563: add rsi, r8
    rsi = t218;

    // 0x140e99566: add rcx, qword ptr [rbp - 0x28]
    rcx = t219;

    // 0x140e9956a: add rcx, rax
    rcx = v7594;

    // 0x140e9956d: add rcx, rdx
    rcx = v7602;

    // 0x140e9957a: add rax, rcx
    rax = t220;

    // 0x140e99581: add rax, rsi
    rax = v7620;

    // 0x140e99595: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5960;

    // 0x140e995b5: add rcx, rdx
    rcx = v7665;

    // 0x140e995b8: imul rcx, r10
    rcx = v7667;

    // 0x140e995cc: imul rsi, rdi
    rsi = t221;

    // 0x140e995d0: sub rdx, rsi
    rdx = t222;

    // 0x140e995dd: add r8, rdx
    r8 = t223;

    // 0x140e995e4: sub rdx, r8
    rdx = v7701;

    // 0x140e995f1: add rdi, rdx
    rdi = t224;

    // 0x140e995f8: sub rdx, rdi
    rdx = v7723;

    // 0x140e99605: add r9, rdx
    r9 = t225;

    // 0x140e9960d: sub rdx, r9
    rdx = v7745;

    // 0x140e9961a: add r11, rdx
    r11 = t226;

    // 0x140e99621: add rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140e99628: add rax, rsi
    rax = t227;

    // 0x140e9962b: add rax, r8
    rax = v7805;

    // 0x140e9962e: add rax, rdi
    rax = v7813;

    // 0x140e99631: add rax, r9
    rax = v7821;

    // 0x140e99634: add rax, r11
    rax = v7829;

    // 0x140e99641: add rcx, rax
    rcx = t228;

    // 0x140e99644: add rcx, qword ptr [rbp - 0x18]
    rcx = t229;

    // 0x140e99648: mov r12, rbx
    r12 = v6923;

    // 0x140e99652: pop rbp
    rbp = v2057;

    // 0x140469407: mov rsp, r12
    rsp = v7863;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6915;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6947;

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
    r9 = v7096;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7294;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7329;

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
    rdi = v7344;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7463;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140469417: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403f6edd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142740941: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142740952: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e98693: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e986cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x20f956a5bded81c1;

    // 0x140e986d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e986e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x20f956a5bded81c2;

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
    *(bytes<0>*)<sym> = 0xee33cd65eee15be1;

    // 0x140e98732: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x140e98742: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xee33cd65eee15be2;

    // 0x140e98758: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe1b5cdec65b216f2;

    // 0x140e9875e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xc5;
    *(uint8_t*)0x7fff001fee06 = 0x2e;
    *(uint8_t*)0x7fff001fee05 = 0xe0;
    *(uint8_t*)0x7fff001fee04 = 0x60;
    *(uint8_t*)0x7fff001fee03 = 0x3e;
    *(uint8_t*)0x7fff001fee02 = 0x99;
    *(uint8_t*)0x7fff001fee01 = 0x7d;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140e98806: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t314;
    *(uint8_t*)0x7fff001fed2e = t315;
    *(uint8_t*)0x7fff001fed2d = t316;
    *(uint8_t*)0x7fff001fed2c = t317;
    *(uint8_t*)0x7fff001fed2b = t318;
    *(uint8_t*)0x7fff001fed2a = t319;
    *(uint8_t*)0x7fff001fed29 = t320;
    *(uint64_t*)0x7fff001fed28 = v3121;

    // 0x140e988df: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140e98908: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t328;
    *(uint8_t*)0x7fff001fed3e = t329;
    *(uint8_t*)0x7fff001fed3d = t330;
    *(uint8_t*)0x7fff001fed3c = t331;
    *(uint8_t*)0x7fff001fed3b = t332;
    *(uint8_t*)0x7fff001fed3a = t333;
    *(uint8_t*)0x7fff001fed39 = t334;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x140e98958: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2976;

    // 0x140e9895f: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3603;

    // 0x140e9897e: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3008;

    // 0x140e98982: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3643;

    // 0x140e9898d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3672;

    // 0x140e98997: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3687;

    // 0x140e989a1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3705;

    // 0x140e989b5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3739;

    // 0x140e98a06: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3816;

    // 0x140e98a91: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3974;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t335;

    // 0x140e98b09: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t336;
    *(uint8_t*)0x7fff001fed46 = t337;
    *(uint8_t*)0x7fff001fed45 = t338;
    *(uint8_t*)0x7fff001fed44 = t339;
    *(uint8_t*)0x7fff001fed43 = t340;
    *(uint8_t*)0x7fff001fed42 = t341;
    *(uint8_t*)0x7fff001fed41 = t342;
    *(uint64_t*)0x7fff001fed40 = v4123;

    // 0x140e98b1d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4140;

    // 0x140e98b2a: and ebx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x140e98b2c: and r9d, edi
    *(bytes<0>*)<sym> = t343;

    // 0x140e98b43: add r11d, r10d
    *(bytes<0>*)<sym> = t344;

    // 0x140e98b48: cmp eax, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x140e98b4f: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98b55: add r11d, edx
    *(bytes<0>*)<sym> = t346;

    // 0x140e98b5b: and ebx, edi
    *(bytes<0>*)<sym> = t347;

    // 0x140e98b63: and edi, r11d
    *(bytes<0>*)<sym> = t348;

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
    *(bytes<0>*)<sym> = t349;

    // 0x140e98b95: add r10d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x140e98b98: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t351;

    // 0x140e98ba9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bb2: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bdb: movzx eax, r8b
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x140e98be9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t354;
    *(uint8_t*)0x7fff001fed56 = t355;
    *(uint8_t*)0x7fff001fed55 = t356;
    *(uint8_t*)0x7fff001fed54 = t357;
    *(uint8_t*)0x7fff001fed53 = t358;
    *(uint8_t*)0x7fff001fed52 = t359;
    *(uint8_t*)0x7fff001fed51 = t360;
    *(uint64_t*)0x7fff001fed50 = v4517;

    // 0x140e98c01: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3993;

    // 0x140e98c2f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x140e98c44: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4638;

    // 0x140e98c5d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t361;
    *(uint8_t*)0x7fff001fedfe = t362;
    *(uint8_t*)0x7fff001fedfd = t363;
    *(uint8_t*)0x7fff001fedfc = t364;
    *(uint8_t*)0x7fff001fedfb = t365;
    *(uint8_t*)0x7fff001fedfa = t366;
    *(uint8_t*)0x7fff001fedf9 = t367;
    *(uint64_t*)0x7fff001fedf8 = v4675;

    // 0x140e98ca2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98cac: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98ce0: cmp qword ptr [rbp - 0x28], r10
    *(bytes<0>*)<sym> = v4603;

    // 0x140e98d08: cmp rsi, r10
    *(bytes<0>*)<sym> = v4699;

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
    *(uint64_t*)0x7fff001fee08 = v5180;

    // 0x140e98da0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t368;
    *(uint8_t*)0x7fff001fed76 = t369;
    *(uint8_t*)0x7fff001fed75 = t370;
    *(uint8_t*)0x7fff001fed74 = t371;
    *(uint8_t*)0x7fff001fed73 = t372;
    *(uint8_t*)0x7fff001fed72 = t373;
    *(uint8_t*)0x7fff001fed71 = t374;
    *(uint64_t*)0x7fff001fed70 = v5193;

    // 0x140e98db3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v5210;

    // 0x140e98dc1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t382;
    *(uint8_t*)0x7fff001fed66 = t383;
    *(uint8_t*)0x7fff001fed65 = t384;
    *(uint8_t*)0x7fff001fed64 = t385;
    *(uint8_t*)0x7fff001fed63 = t386;
    *(uint8_t*)0x7fff001fed62 = t387;
    *(uint8_t*)0x7fff001fed61 = t388;
    *(uint64_t*)0x7fff001fed60 = v5223;

    // 0x140e98dcf: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t389;
    *(uint8_t*)0x7fff001fedae = t390;
    *(uint8_t*)0x7fff001fedad = t391;
    *(uint8_t*)0x7fff001fedac = t392;
    *(uint8_t*)0x7fff001fedab = t393;
    *(uint8_t*)0x7fff001fedaa = t394;
    *(uint8_t*)0x7fff001feda9 = t395;
    *(uint64_t*)0x7fff001feda8 = v5236;

    // 0x140e98de4: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t400;
    *(uint8_t*)0x7fff001fed5a = t401;
    *(uint8_t*)0x7fff001fed59 = t402;
    *(uint64_t*)0x7fff001fed58 = v5251;

    // 0x140e98dfd: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5268;

    // 0x140e98e19: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5287;

    // 0x140e98e43: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x88;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x3e;
    *(uint8_t*)0x7fff001fede3 = 0xae;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v5354;

    // 0x140e98e7e: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = t403;
    *(uint8_t*)0x7fff001ff00e = t404;
    *(uint8_t*)0x7fff001ff00d = t405;
    *(uint8_t*)0x7fff001ff00c = t406;
    *(uint8_t*)0x7fff001ff00b = t407;
    *(uint8_t*)0x7fff001ff00a = t408;
    *(uint8_t*)0x7fff001ff009 = t409;
    *(uint64_t*)0x7fff001ff008 = v5418;

    // 0x140e98e94: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140e98eaa: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x140e98ef3: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001fed88 = 0x22;

    // 0x140e98fd0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x76;
    *(uint8_t*)0x7fff001fee16 = 0xab;
    *(uint8_t*)0x7fff001fee15 = 0x2d;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0x11;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x16;
    *(uint64_t*)0x7fff001fee10 = v5844;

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
    *(uint64_t*)0x7fff001fede8 = v5960;

    // 0x140e99103: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6192;

    // 0x140e99149: cmp r14, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x140e99156: movzx ecx, dl
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x140e99159: and r9d, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x140e9918a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t414;
    *(uint8_t*)0x7fff001fed86 = t415;
    *(uint8_t*)0x7fff001fed85 = t416;
    *(uint8_t*)0x7fff001fed84 = t417;
    *(uint8_t*)0x7fff001fed83 = t418;
    *(uint8_t*)0x7fff001fed82 = t419;
    *(uint8_t*)0x7fff001fed81 = t420;
    *(uint64_t*)0x7fff001fed80 = v6311;

    // 0x140e9919b: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t421;
    *(uint8_t*)0x7fff001fedf6 = t422;
    *(uint8_t*)0x7fff001fedf5 = t423;
    *(uint8_t*)0x7fff001fedf4 = t424;
    *(uint8_t*)0x7fff001fedf3 = t425;
    *(uint8_t*)0x7fff001fedf2 = t426;
    *(uint8_t*)0x7fff001fedf1 = t427;
    *(uint64_t*)0x7fff001fedf0 = v6383;

    // 0x140e991cb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t428;
    *(uint8_t*)0x7fff001fedd6 = t429;
    *(uint8_t*)0x7fff001fedd5 = t430;
    *(uint8_t*)0x7fff001fedd4 = t431;
    *(uint8_t*)0x7fff001fedd3 = t432;
    *(uint8_t*)0x7fff001fedd2 = t433;
    *(uint8_t*)0x7fff001fedd1 = t434;
    *(uint64_t*)0x7fff001fedd0 = v6451;

    // 0x140e99237: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6322;

    // 0x140e992dc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v6782;

    // 0x140e99340: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v6782;

    // 0x140e99343: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v6915;

    // 0x140e9934b: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v6947;

    // 0x140e99386: or eax, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x140e99389: cmp r15, r12
    *(bytes<0>*)<sym> = v6996;

    // 0x140e9938c: adc esi, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x140e99392: cmp r15, r14
    *(bytes<0>*)<sym> = v6996;

    // 0x140e99395: sbb esi, eax
    *(bytes<0>*)<sym> = t458;

    // 0x140e993af: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v7096;

    // 0x140e99453: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
    *(uint64_t*)0x7fff001fef30 = v7294;

    // 0x140e99481: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t473;
    *(uint8_t*)0x7fff001fef46 = t474;
    *(uint8_t*)0x7fff001fef45 = t475;
    *(uint8_t*)0x7fff001fef44 = t476;
    *(uint8_t*)0x7fff001fef43 = t477;
    *(uint8_t*)0x7fff001fef42 = t478;
    *(uint8_t*)0x7fff001fef41 = t479;
    *(uint64_t*)0x7fff001fef40 = v7329;

    // 0x140e9948f: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v7344;

    // 0x140e99502: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v7463;

    // 0x140e99584: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t494;
    *(uint8_t*)0x7fff001fefde = t495;
    *(uint8_t*)0x7fff001fefdd = t496;
    *(uint8_t*)0x7fff001fefdc = t497;
    *(uint8_t*)0x7fff001fefdb = t498;
    *(uint8_t*)0x7fff001fefda = t499;
    *(uint8_t*)0x7fff001fefd9 = t500;
    *(uint64_t*)0x7fff001fefd8 = v7632;

    // 0x14046940a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x14046940f;

    // 0x140469417: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x14046941b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;
```
