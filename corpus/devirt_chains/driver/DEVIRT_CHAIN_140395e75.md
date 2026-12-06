# Devirtualized pseudocode — chain driver_140395e75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140395e75` |
| seed | `0x551ec8fbb328248a` |
| insns_emulated | `3170` |
| expected_insns | `684` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c9dba1eee3889b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 684 |
| raw mem_writes | 5764 |
| stmts after lifting | 1738 |
| constant-only writes before fold | 931 |
| constant-only writes after fold  | 931 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 394 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x9e280634396166c7
   rcx = 0x35511a32e453125c
   rdx = 0x9c9dba1eee3876fb
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9c9dba1eee3889b7
```

## CSE common sub-expressions

```
    t1 = (v3156 ^ v3154)
    t2 = (v3158 * v3154)
    t3 = (v3169 >> 0x3c)
    t4 = (v3178 >> 0x20)
    t5 = (v3180 >> (zext<64>(extract<7:0>(v3171)) & 0x3f))
    t6 = (v3196 ^ v3194)
    t7 = (v3198 * v3194)
    t8 = (v3209 >> 0x3c)
    t9 = (v3218 >> 0x20)
   t10 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t11 = (v3187 ^ v3165)
   t12 = (v3234 * v3154)
   t13 = (v3227 ^ v3205)
   t14 = (v3245 * v3194)
   t15 = (v3252 ^ v3241)
   t16 = (v3263 + v3256)
   t17 = (v3275 ^ v3273)
   t18 = (v3277 * v3273)
   t19 = (v3288 >> 0x3c)
   t20 = (v3297 >> 0x20)
   t21 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t22 = (v3306 ^ v3284)
   t23 = (v3313 * v3273)
   t24 = (v3320 ^ v3241)
   t25 = (v3331 ^ v3324)
   t26 = (v3342 ^ v3340)
   t27 = (v3344 * v3340)
   t28 = (v3355 >> 0x3c)
   t29 = (v3364 >> 0x20)
   t30 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t31 = (v3373 ^ v3351)
   t32 = (v3380 * v3340)
   t33 = (v3387 ^ v3241)
   t34 = (v3398 ^ v3391)
   t35 = (v3400 | v3333)
   t36 = concat(0x0, ((v3434 == 1) ? 0x1 : 0x0))
   t37 = (v2820 ^ v3438)
   t38 = (v3440 * v3438)
   t39 = (v3451 >> 0x3c)
   t40 = (v3460 >> 0x20)
   t41 = (v3462 >> (zext<64>(extract<7:0>(v3453)) & 0x3f))
   t42 = (v3469 ^ v3447)
   t43 = (v3476 * v3438)
   t44 = (v3483 ^ v3241)
   t45 = concat(0x0, ((v3509 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3513)
   t47 = (v3514 * v3265)
   t48 = (v3548 ^ v3546)
   t49 = (v3550 * v3546)
   t50 = (v3561 >> 0x3c)
   t51 = (v3570 >> 0x20)
   t52 = (v3572 >> (zext<64>(extract<7:0>(v3563)) & 0x3f))
   t53 = (v3588 ^ v3586)
   t54 = (v3590 * v3586)
   t55 = (v3601 >> 0x3c)
   t56 = (v3610 >> 0x20)
   t57 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t58 = (v3579 ^ v3557)
   t59 = (v3626 * v3546)
   t60 = (v3619 ^ v3597)
   t61 = (v3637 * v3586)
   t62 = (v3644 ^ v3633)
   t63 = (v3655 ^ v3648)
   t64 = (v3666 ^ v3664)
   t65 = (v3668 * v3664)
   t66 = (v3679 >> 0x3c)
   t67 = (v3688 >> 0x20)
   t68 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t69 = (v3697 ^ v3675)
   t70 = (v3704 * v3664)
   t71 = (v3711 ^ v3633)
   t72 = (v3722 ^ v3715)
   t73 = (v3733 ^ v3731)
   t74 = (v3735 * v3731)
   t75 = (v3746 >> 0x3c)
   t76 = (v3755 >> 0x20)
   t77 = (v3757 >> (zext<64>(extract<7:0>(v3748)) & 0x3f))
   t78 = (v3724 | v3657)
   t79 = (v3764 ^ v3742)
   t80 = (v3778 * v3731)
   t81 = (v3785 ^ v3633)
   t82 = (v3796 ^ v3789)
   t83 = (v3840 - v3521)
   t84 = (v3798 | v3771)
   t85 = concat(0x0, ((v3866 == 1) ? 0x1 : 0x0))
   t86 = (v3542 ^ v4006)
   t87 = (v4008 * v4006)
   t88 = (v4019 >> 0x3c)
   t89 = (v4028 >> 0x20)
   t90 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t91 = zext<?>(v4044)
   t92 = (v4037 ^ v4015)
   t93 = (v4063 * v4006)
   t94 = (v4070 ^ v3633)
   t95 = (v3850 + v3521)
   t96 = (v4100 - v4092)
   t97 = (v4110 + v4102)
   t98 = (v4112 * v4045)
   t99 = (v4120 + v4092)
  t100 = (v4341 - v4124)
  t101 = (v4584 - v4124)
  t102 = (v4586 - v4364)
  t103 = (v4644 + v4594)
  t104 = (v4814 + v4124)
  t105 = (v4824 - v4816)
  t106 = (v5002 - v4124)
  t107 = (v5009 - v4364)
  t108 = (v5025 - v4847)
  t109 = (v5041 + v5033)
  t110 = (v4816 + v3868)
  t111 = (v5051 + v4847)
  t112 = (v5067 + v5059)
  t113 = -(v3881)
  t114 = zext<?>(v5140)
  t115 = zext<?>(v5143)
  t116 = zext<?>(v5151)
  t117 = zext<?>(v5154)
  t118 = zext<?>(v5162)
  t119 = zext<?>(v5171)
  t120 = zext<?>(v5174)
  t121 = zext<?>(v5182)
  t122 = zext<?>(v5191)
  t123 = zext<?>(v5194)
  t124 = zext<?>(v5203)
  t125 = (v5211 >> 0x16)
  t126 = zext<?>(v5220)
  t127 = zext<?>(v5223)
  t128 = (v5231 >> 0x15)
  t129 = zext<?>(v5240)
  t130 = concat(0x0, (((~(v5257) & ~(v5261)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5273)
  t132 = zext<?>(v5301)
  t133 = zext<?>(v5310)
  t134 = (v5311 << 0x16)
  t135 = (v5204 | v5321)
  t136 = zext<?>(v5335)
  t137 = zext<?>(v5343)
  t138 = (v5351 >> 0x2c)
  t139 = (v3920 >> 0x2b)
  t140 = zext<?>(v5367)
  t141 = zext<?>(v5375)
  t142 = zext<?>(v5384)
  t143 = concat(0x0, ((v5405 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5409)
  t145 = concat(0x0, (((~(v5426) & ~(v5430)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5434)
  t147 = zext<?>(v5442)
  t148 = zext<?>(v5459)
  t149 = zext<?>(v5468)
  t150 = (v5477 & v5328)
  t151 = zext<?>(v5486)
  t152 = (v5487 << 0x2c)
  t153 = (v5479 - v5502)
  t154 = (v5504 + v5495)
  t155 = (v5512 - v5520)
  t156 = (v5532 + v5520)
  t157 = (v5502 + v5536)
  t158 = -(v5536)
  t159 = (v5572 - v5574)
  t160 = (v5584 | v5586)
  t161 = (v5604 | v5588)
  t162 = (v5620 * v5576)
  t163 = (v5627 + v5574)
  t164 = concat(extract<63:8>(v5576), 0x0)
  t165 = concat(extract<63:8>(v5576), 0x98)
  t166 = concat(extract<63:8>(v5631), 0x1)
  t167 = (v5776 - v5774)
  t168 = (v5790 - v5774)
  t169 = (v5792 - v5786)
  t170 = (v5808 + v5786)
  t171 = (v5774 + v5812)
  t172 = -(v5812)
  t173 = (v5931 + v4074)
  t174 = (v5933 * v5586)
  t175 = (v5959 + v5941)
  t176 = (v5986 * v5588)
  t177 = (v5994 * v5588)
  t178 = (v6006 + v6002)
  t179 = (v6002 - v6016)
  t180 = (v6028 + v6020)
  t181 = (v6050 + v6042)
  t182 = (v6042 - v6060)
  t183 = (v6074 + v6072)
  t184 = (v5988 + v5945)
  t185 = (v6088 + v6016)
  t186 = (v6104 + v6060)
  t187 = (v6128 + v6120)
  t188 = (v6130 + v5689)
  t189 = (v6286 * v6284)
  t190 = (v6292 >> 0x20)
  t191 = (v6301 >> 0x3c)
  t192 = (v6294 >> (zext<64>(extract<7:0>(v6303)) & 0x3f))
  t193 = (v6310 ^ v6288)
  t194 = (v6317 * v6284)
  t195 = (v6324 ^ v6282)
  t196 = concat(extract<63:8>(v6222), 0x0)
  t197 = (v6339 * v6328)
  t198 = (v6345 ^ v6282)
  t199 = (v6347 ^ v6341)
  t200 = (v6361 * v6328)
  t201 = (v6367 - v6363)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = (v3487 - v3494)
  t287 = (extract<31:0>(v3511) & extract<31:0>(v3436))
  t288 = extract<63:56>(v3881)
  t289 = extract<55:48>(v3881)
  t290 = extract<47:40>(v3881)
  t291 = extract<39:32>(v3881)
  t292 = extract<31:24>(v3881)
  t293 = extract<23:16>(v3881)
  t294 = extract<15:8>(v3881)
  t295 = extract<63:56>(v3894)
  t296 = extract<55:48>(v3894)
  t297 = extract<47:40>(v3894)
  t298 = extract<39:32>(v3894)
  t299 = extract<31:24>(v3894)
  t300 = extract<23:16>(v3894)
  t301 = extract<15:8>(v3894)
  t302 = extract<63:56>(v3935)
  t303 = extract<55:48>(v3935)
  t304 = extract<47:40>(v3935)
  t305 = extract<39:32>(v3935)
  t306 = extract<31:24>(v3935)
  t307 = extract<23:16>(v3935)
  t308 = extract<15:8>(v3935)
  t309 = extract<63:56>(v3948)
  t310 = extract<55:48>(v3948)
  t311 = extract<47:40>(v3948)
  t312 = extract<39:32>(v3948)
  t313 = extract<31:24>(v3948)
  t314 = extract<23:16>(v3948)
  t315 = extract<15:8>(v3948)
  t316 = extract<63:56>(v3961)
  t317 = extract<55:48>(v3961)
  t318 = extract<47:40>(v3961)
  t319 = extract<39:32>(v3961)
  t320 = extract<31:24>(v3961)
  t321 = extract<23:16>(v3961)
  t322 = extract<15:8>(v3961)
  t323 = extract<63:56>(v3974)
  t324 = extract<55:48>(v3974)
  t325 = extract<47:40>(v3974)
  t326 = extract<39:32>(v3974)
  t327 = extract<31:24>(v3974)
  t328 = extract<23:16>(v3974)
  t329 = extract<15:8>(v3974)
  t330 = (extract<31:0>(v4004) & 0x1)
  t331 = extract<63:56>(v4045)
  t332 = extract<55:48>(v4045)
  t333 = extract<47:40>(v4045)
  t334 = extract<39:32>(v4045)
  t335 = extract<31:24>(v4044)
  t336 = extract<23:16>(v4044)
  t337 = extract<15:8>(v4044)
  t338 = extract<63:56>(v4074)
  t339 = extract<55:48>(v4074)
  t340 = extract<47:40>(v4074)
  t341 = extract<39:32>(v4074)
  t342 = extract<31:24>(v4074)
  t343 = extract<23:16>(v4074)
  t344 = extract<15:8>(v4074)
  t345 = extract<63:56>(v5081)
  t346 = extract<55:48>(v5081)
  t347 = extract<47:40>(v5081)
  t348 = extract<39:32>(v5081)
  t349 = extract<31:24>(v5081)
  t350 = extract<23:16>(v5081)
  t351 = extract<15:8>(v5081)
  t352 = extract<63:56>(v5123)
  t353 = extract<55:48>(v5123)
  t354 = extract<47:40>(v5123)
  t355 = extract<39:32>(v5123)
  t356 = extract<31:24>(v5123)
  t357 = extract<23:16>(v5123)
  t358 = extract<15:8>(v5123)
  t359 = extract<31:0>(v3920)
  t360 = (v5140 & 0x3fffff)
  t361 = (v5151 & 0xd926a)
  t362 = (v5154 + v5154)
  t363 = extract<31:0>((0x2d926a + v3920))
  t364 = (v5171 & 0x3fffff)
  t365 = -(v5162)
  t366 = extract<31:0>((v3920 + v5183))
  t367 = (v5191 + 0x2d926a)
  t368 = (v5194 & 0x3fffff)
  t369 = extract<31:0>(v5213)
  t370 = (v5220 & 0x3fffff)
  t371 = (extract<31:0>(v5233) & 0x37631f)
  t372 = (v5203 - v5174)
  t373 = (v5174 - v5143)
  t374 = ((extract<31:0>(v5213) + 0x3bb18f) + zext<?>(v5267))
  t375 = (v5273 - v5240)
  t376 = (v5301 - extract<31:0>(v5263))
  t377 = (v5310 & 0x3fffff)
  t378 = (v5273 & 0x3fffff)
  t379 = (extract<31:0>(v5360) & 0x5281f)
  t380 = (v5240 + extract<31:0>(v5263))
  t381 = -(v5375)
  t382 = (v5384 & 0x3fffff)
  t383 = (extract<31:0>(v5407) & extract<31:0>(v5263))
  t384 = (v5335 - v5343)
  t385 = (extract<31:0>(v5432) | v5409)
  t386 = (v5434 + v5367)
  t387 = (v5343 - v5223)
  t388 = (extract<31:0>(v5353) + zext<?>(v5453))
  t389 = (v5459 - v5442)
  t390 = (v5468 + 0xa940f)
  t391 = extract<63:56>(v5689)
  t392 = extract<55:48>(v5689)
  t393 = extract<47:40>(v5689)
  t394 = extract<39:32>(v5689)
  t395 = extract<31:24>(v5689)
  t396 = extract<23:16>(v5689)
  t397 = extract<15:8>(v5689)
  t398 = extract<63:56>(v5564)
  t399 = extract<55:48>(v5564)
  t400 = extract<47:40>(v5564)
  t401 = extract<39:32>(v5564)
  t402 = extract<31:24>(v5564)
  t403 = extract<23:16>(v5564)
  t404 = extract<15:8>(v5564)
  t405 = extract<63:56>(v5631)
  t406 = extract<55:48>(v5631)
  t407 = extract<47:40>(v5631)
  t408 = extract<39:32>(v5631)
  t409 = extract<31:24>(v5631)
  t410 = extract<23:16>(v5631)
  t411 = extract<15:8>(v5631)
  t412 = extract<63:56>(v5840)
  t413 = extract<55:48>(v5840)
  t414 = extract<47:40>(v5840)
  t415 = extract<39:32>(v5840)
  t416 = extract<31:24>(v5840)
  t417 = extract<23:16>(v5840)
  t418 = extract<15:8>(v5840)
  t419 = extract<63:56>(v5967)
  t420 = extract<55:48>(v5967)
  t421 = extract<47:40>(v5967)
  t422 = extract<39:32>(v5967)
  t423 = extract<31:24>(v5967)
  t424 = extract<23:16>(v5967)
  t425 = extract<15:8>(v5967)
  t426 = extract<63:56>(v6192)
  t427 = extract<55:48>(v6192)
  t428 = extract<47:40>(v6192)
  t429 = extract<39:32>(v6192)
  t430 = extract<31:24>(v6192)
  t431 = extract<23:16>(v6192)
  t432 = extract<15:8>(v6192)
  t433 = extract<63:56>(v6222)
  t434 = extract<55:48>(v6222)
  t435 = extract<47:40>(v6222)
  t436 = extract<39:32>(v6222)
  t437 = extract<31:24>(v6222)
  t438 = extract<23:16>(v6222)
  t439 = extract<15:8>(v6222)
  t440 = extract<7:0>(v6363)
  t441 = (0x2 * extract<7:0>(v6363))
  t442 = (0x3 * extract<7:0>(v6363))
  t443 = (0x4 * extract<7:0>(v6363))
  t444 = (0x5 * extract<7:0>(v6363))
  t445 = (0x6 * extract<7:0>(v6363))
  t446 = (0x7 * extract<7:0>(v6363))
  t447 = (0x8 * extract<7:0>(v6363))
  t448 = (0x9 * extract<7:0>(v6363))
  t449 = (0xa * extract<7:0>(v6363))
  t450 = (0xb * extract<7:0>(v6363))
  t451 = (0xc * extract<7:0>(v6363))
  t452 = (0xd * extract<7:0>(v6363))
  t453 = (0xe * extract<7:0>(v6363))
  t454 = (0xf * extract<7:0>(v6363))
  t455 = (0x10 * extract<7:0>(v6363))
  t456 = (0x11 * extract<7:0>(v6363))
  t457 = (0x12 * extract<7:0>(v6363))
  t458 = (0x13 * extract<7:0>(v6363))
  t459 = (0x14 * extract<7:0>(v6363))
  t460 = (0x15 * extract<7:0>(v6363))
  t461 = (0x16 * extract<7:0>(v6363))
  t462 = (0x17 * extract<7:0>(v6363))
  t463 = (0x18 * extract<7:0>(v6363))
  t464 = (0x19 * extract<7:0>(v6363))
  t465 = (0x1a * extract<7:0>(v6363))
  t466 = (0x1b * extract<7:0>(v6363))
  t467 = (0x1c * extract<7:0>(v6363))
  t468 = (0x1d * extract<7:0>(v6363))
  t469 = (0x1e * extract<7:0>(v6363))
  t470 = (0x1f * extract<7:0>(v6363))
  t471 = (0x20 * extract<7:0>(v6363))
  t472 = (0x21 * extract<7:0>(v6363))
  t473 = (0x22 * extract<7:0>(v6363))
  t474 = (0x23 * extract<7:0>(v6363))
  t475 = (0x24 * extract<7:0>(v6363))
  t476 = (0x25 * extract<7:0>(v6363))
  t477 = (0x26 * extract<7:0>(v6363))
  t478 = (0x27 * extract<7:0>(v6363))
  t479 = (0x28 * extract<7:0>(v6363))
  t480 = (0x29 * extract<7:0>(v6363))
  t481 = (0x2a * extract<7:0>(v6363))
  t482 = (0x2b * extract<7:0>(v6363))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141894e17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415834ad: mov rbp, rsp
    rbp = v2783;

    // 0x1415834b7: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1415834bf: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1415834ce: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1415834d6: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141583524: mov rbx, r10
    rbx = v2883;

    // 0x141583541: mov r11, r8
    r11 = v2864;

    // 0x141583551: mov r8, rdx
    r8 = v2933;

    // 0x141583554: mov r10, rdx
    r10 = v2933;

    // 0x141583567: imul rdx, rdi
    rdx = v2949;

    // 0x14158358e: imul rdi, rbx
    rdi = v2996;

    // 0x1415835bc: mov rbx, rcx
    rbx = v3054;

    // 0x1415835e9: imul rdi, r11
    rdi = v3092;

    // 0x1415835ed: mov r14, r11
    r14 = v2921;

    // 0x141583618: mov r8, rax
    r8 = v2820;

    // 0x14158361b: xor r8, rdi
    r8 = t1;

    // 0x14158361e: imul r8, rdi
    r8 = t2;

    // 0x141583622: mov rcx, r8
    rcx = v3165;

    // 0x141583625: shr rcx, 0x3c
    rcx = t3;

    // 0x141583629: mov rsi, r8
    rsi = v3165;

    // 0x14158362c: shr rsi, 0x20
    rsi = t4;

    // 0x141583630: shr rsi, cl
    rsi = t5;

    // 0x14158363d: mov r10, rax
    r10 = v2820;

    // 0x141583640: xor r10, r9
    r10 = t6;

    // 0x141583643: imul r10, r9
    r10 = t7;

    // 0x141583647: mov rcx, r10
    rcx = v3205;

    // 0x14158364a: shr rcx, 0x3c
    rcx = t8;

    // 0x14158364e: mov r11, r10
    r11 = v3205;

    // 0x141583651: shr r11, 0x20
    r11 = t9;

    // 0x141583655: shr r11, cl
    r11 = t10;

    // 0x141583658: xor rsi, r8
    rsi = t11;

    // 0x14158365b: imul rsi, rdi
    rsi = t12;

    // 0x14158365f: xor r11, r10
    r11 = t13;

    // 0x141583662: imul r11, r9
    r11 = t14;

    // 0x141583666: xor r11, rsi
    r11 = t15;

    // 0x141583673: add rdi, r11
    rdi = t16;

    // 0x141583680: mov r9, rax
    r9 = v2820;

    // 0x141583683: xor r9, r8
    r9 = t17;

    // 0x141583686: imul r9, r8
    r9 = t18;

    // 0x14158368a: mov rcx, r9
    rcx = v3284;

    // 0x14158368d: shr rcx, 0x3c
    rcx = t19;

    // 0x141583691: mov r10, r9
    r10 = v3284;

    // 0x141583694: shr r10, 0x20
    r10 = t20;

    // 0x141583698: shr r10, cl
    r10 = t21;

    // 0x14158369b: xor r10, r9
    r10 = t22;

    // 0x14158369e: imul r10, r8
    r10 = t23;

    // 0x1415836a2: xor r10, rsi
    r10 = t24;

    // 0x1415836af: xor r8, r10
    r8 = t25;

    // 0x1415836bc: mov r10, rax
    r10 = v2820;

    // 0x1415836bf: xor r10, r9
    r10 = t26;

    // 0x1415836c2: imul r10, r9
    r10 = t27;

    // 0x1415836c6: mov rcx, r10
    rcx = v3351;

    // 0x1415836c9: shr rcx, 0x3c
    rcx = t28;

    // 0x1415836cd: mov r11, r10
    r11 = v3351;

    // 0x1415836d0: shr r11, 0x20
    r11 = t29;

    // 0x1415836d4: shr r11, cl
    r11 = t30;

    // 0x1415836d7: xor r11, r10
    r11 = t31;

    // 0x1415836da: imul r11, r9
    r11 = t32;

    // 0x1415836de: xor r11, rsi
    r11 = t33;

    // 0x1415836eb: xor rcx, r11
    rcx = t34;

    // 0x1415836ee: imul rbx, r14
    rbx = v3062;

    // 0x1415836fb: or rcx, r8
    rcx = t35;

    // 0x1415836fe: sete bl
    rbx = t36;

    // 0x14158370b: xor rax, r8
    rax = t37;

    // 0x14158370e: imul rax, r8
    rax = t38;

    // 0x141583712: mov rcx, rax
    rcx = v3447;

    // 0x141583715: shr rcx, 0x3c
    rcx = t39;

    // 0x141583719: mov r9, rax
    r9 = v3447;

    // 0x14158371c: shr r9, 0x20
    r9 = t40;

    // 0x141583720: shr r9, cl
    r9 = t41;

    // 0x141583723: xor r9, rax
    r9 = t42;

    // 0x141583726: imul r9, r8
    r9 = t43;

    // 0x14158372a: xor r9, rsi
    r9 = t44;

    // 0x14158373c: sete al
    rax = t45;

    // 0x14158373f: and eax, ebx
    rax = t46;

    // 0x141583741: imul rax, rdi
    rax = t47;

    // 0x141583754: mov r14, qword ptr [r12 + 0x30]
    r14 = v2050;

    // 0x141583767: mov r8, r14
    r8 = v3542;

    // 0x14158376a: xor r8, rsi
    r8 = t48;

    // 0x14158376d: imul r8, rsi
    r8 = t49;

    // 0x141583771: mov rcx, r8
    rcx = v3557;

    // 0x141583774: shr rcx, 0x3c
    rcx = t50;

    // 0x141583778: mov r13, r8
    r13 = v3557;

    // 0x14158377b: shr r13, 0x20
    r13 = t51;

    // 0x14158377f: shr r13, cl
    r13 = t52;

    // 0x14158378c: mov r10, r14
    r10 = v3542;

    // 0x14158378f: xor r10, r9
    r10 = t53;

    // 0x141583792: imul r10, r9
    r10 = t54;

    // 0x141583796: mov rcx, r10
    rcx = v3597;

    // 0x141583799: shr rcx, 0x3c
    rcx = t55;

    // 0x14158379d: mov r11, r10
    r11 = v3597;

    // 0x1415837a0: shr r11, 0x20
    r11 = t56;

    // 0x1415837a4: shr r11, cl
    r11 = t57;

    // 0x1415837a7: xor r13, r8
    r13 = t58;

    // 0x1415837aa: imul r13, rsi
    r13 = t59;

    // 0x1415837ae: xor r11, r10
    r11 = t60;

    // 0x1415837b1: imul r11, r9
    r11 = t61;

    // 0x1415837b5: xor r11, r13
    r11 = t62;

    // 0x1415837c2: xor rsi, r11
    rsi = t63;

    // 0x1415837cf: mov r9, r14
    r9 = v3542;

    // 0x1415837d2: xor r9, r8
    r9 = t64;

    // 0x1415837d5: imul r9, r8
    r9 = t65;

    // 0x1415837d9: mov rcx, r9
    rcx = v3675;

    // 0x1415837dc: shr rcx, 0x3c
    rcx = t66;

    // 0x1415837e0: mov r10, r9
    r10 = v3675;

    // 0x1415837e3: shr r10, 0x20
    r10 = t67;

    // 0x1415837e7: shr r10, cl
    r10 = t68;

    // 0x1415837ea: xor r10, r9
    r10 = t69;

    // 0x1415837ed: imul r10, r8
    r10 = t70;

    // 0x1415837f1: xor r10, r13
    r10 = t71;

    // 0x1415837fe: xor r8, r10
    r8 = t72;

    // 0x14158380b: mov r10, r14
    r10 = v3542;

    // 0x14158380e: xor r10, r9
    r10 = t73;

    // 0x141583811: imul r10, r9
    r10 = t74;

    // 0x141583815: mov rcx, r10
    rcx = v3742;

    // 0x141583818: shr rcx, 0x3c
    rcx = t75;

    // 0x14158381c: mov r11, r10
    r11 = v3742;

    // 0x14158381f: shr r11, 0x20
    r11 = t76;

    // 0x141583823: shr r11, cl
    r11 = t77;

    // 0x141583826: or r8, rsi
    r8 = t78;

    // 0x141583829: xor r11, r10
    r11 = t79;

    // 0x14158382c: imul r11, r9
    r11 = t80;

    // 0x141583830: xor r11, r13
    r11 = t81;

    // 0x14158383d: xor rcx, r11
    rcx = t82;

    // 0x14158384c: mov r9, rsi
    r9 = v3818;

    // 0x141583863: sub rsi, rax
    rsi = t83;

    // 0x141583866: imul rsi, r9
    rsi = v3842;

    // 0x14158386d: or rcx, r8
    rcx = t84;

    // 0x141583870: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141583878: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141583881: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14158388d: mov rcx, r12
    rcx = v2673;

    // 0x141583897: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14158389f: mov r8, qword ptr [rcx + 0xf0]
    r8 = v2406;

    // 0x1415838aa: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x1415838b5: mov r8, qword ptr [rcx + 0x120]
    r8 = v2057;

    // 0x1415838c3: mov r8, qword ptr [rcx + 0x158]
    r8 = v2059;

    // 0x1415838d1: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1415838df: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x1415838f8: sete r9b
    r9 = t85;

    // 0x141583906: xor r14, rdx
    r14 = t86;

    // 0x141583909: imul r14, rdx
    r14 = t87;

    // 0x14158390d: mov rcx, r14
    rcx = v4015;

    // 0x141583910: shr rcx, 0x3c
    rcx = t88;

    // 0x141583914: mov r8, r14
    r8 = v4015;

    // 0x141583917: shr r8, 0x20
    r8 = t89;

    // 0x14158391b: shr r8, cl
    r8 = t90;

    // 0x14158391e: and r9d, edi
    r9 = t91;

    // 0x141583925: xor r8, r14
    r8 = t92;

    // 0x141583928: imul r8, rdx
    r8 = t93;

    // 0x14158392c: xor r8, r13
    r8 = t94;

    // 0x141583936: add rsi, rax
    rsi = t95;

    // 0x141583939: mov rax, r8
    rax = v4074;

    // 0x14158393c: sub rax, rsi
    rax = t96;

    // 0x141583949: add rbx, rax
    rbx = t97;

    // 0x14158394c: imul rbx, r9
    rbx = t98;

    // 0x141583950: add rbx, rsi
    rbx = t99;

    // 0x14158395d: mov rax, r11
    rax = v4002;

    // 0x141583960: xor rax, rsi
    rax = v4132;

    // 0x141583967: mov rcx, rax
    rcx = v4143;

    // 0x14158396e: mov rdx, rax
    rdx = v4143;

    // 0x141583985: mov r9, r11
    r9 = v4002;

    // 0x141583988: xor r9, rdi
    r9 = v4179;

    // 0x14158398f: mov rcx, r9
    rcx = v4190;

    // 0x141583996: mov rax, r9
    rax = v4190;

    // 0x1415839b8: mov rdi, r11
    rdi = v4002;

    // 0x1415839bb: xor rdi, rsi
    rdi = v4241;

    // 0x1415839c2: mov rcx, rdi
    rcx = v4252;

    // 0x1415839c9: mov r9, rdi
    r9 = v4252;

    // 0x1415839f7: mov r13, r15
    r13 = v2822;

    // 0x141583a01: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2883;

    // 0x141583a12: sub r15, rbx
    r15 = t100;

    // 0x141583a1c: imul r15, rdx
    r15 = v4343;

    // 0x141583a3b: mov rdi, r11
    rdi = v4002;

    // 0x141583a3e: xor rdi, rsi
    rdi = v4395;

    // 0x141583a45: mov rcx, rdi
    rcx = v4417;

    // 0x141583a4c: mov r10, rdi
    r10 = v4417;

    // 0x141583a76: mov r8, rcx
    r8 = v4491;

    // 0x141583a83: mov rdi, r11
    rdi = v4002;

    // 0x141583a86: xor rdi, rsi
    rdi = v4495;

    // 0x141583a8d: mov rcx, rdi
    rcx = v4506;

    // 0x141583a94: mov r9, rdi
    r9 = v4506;

    // 0x141583a9b: shr r9, cl
    r9 = v4521;

    // 0x141583ab6: mov rax, r9
    rax = v4566;

    // 0x141583ab9: sub rax, rbx
    rax = t101;

    // 0x141583abc: sub rax, r15
    rax = t102;

    // 0x141583ac9: mov r9, qword ptr [rbp - 0x28]
    r9 = v3922;

    // 0x141583acd: mov r10, r9
    r10 = v4604;

    // 0x141583ad0: xor r10, rsi
    r10 = v4602;

    // 0x141583ad7: mov rcx, r10
    rcx = v4615;

    // 0x141583ade: mov rdx, r10
    rdx = v4615;

    // 0x141583af2: add r11, rax
    r11 = t103;

    // 0x141583afc: mov rsi, r9
    rsi = v4604;

    // 0x141583b09: xor rsi, r10
    rsi = v4667;

    // 0x141583b10: mov rcx, rsi
    rcx = v4676;

    // 0x141583b17: mov rdi, rsi
    rdi = v4676;

    // 0x141583b38: mov rdx, r9
    rdx = v4604;

    // 0x141583b45: xor rdx, rsi
    rdx = v4734;

    // 0x141583b4c: mov rcx, rdx
    rcx = v4743;

    // 0x141583b53: mov r14, rdx
    r14 = v4743;

    // 0x141583b7b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2921;

    // 0x141583b82: lea rdx, [r15 + r11]
    rdx = v4364;

    // 0x141583b86: add rdx, rbx
    rdx = t104;

    // 0x141583b93: sub rsi, rdx
    rsi = t105;

    // 0x141583b9e: imul rsi, rax
    rsi = v4826;

    // 0x141583ba9: mov rax, r9
    rax = v4604;

    // 0x141583bb6: xor rax, r13
    rax = v4862;

    // 0x141583bbd: mov rcx, rax
    rcx = v4871;

    // 0x141583bc4: mov r10, rax
    r10 = v4871;

    // 0x141583c00: xor r9, r10
    r9 = v4953;

    // 0x141583c07: mov rcx, r9
    rcx = v4962;

    // 0x141583c0e: mov r14, r9
    r14 = v4962;

    // 0x141583c22: sub r14, rbx
    r14 = t106;

    // 0x141583c25: sub r14, r15
    r14 = t107;

    // 0x141583c28: sub r14, r11
    r14 = v5017;

    // 0x141583c2b: sub r14, rsi
    r14 = t108;

    // 0x141583c38: add rax, r14
    rax = t109;

    // 0x141583c3b: add rdx, qword ptr [rbp - 0x40]
    rdx = t110;

    // 0x141583c3f: add rdx, rsi
    rdx = t111;

    // 0x141583c4c: add rcx, rdx
    rcx = t112;

    // 0x141583c53: add rcx, rax
    rcx = v5069;

    // 0x141583c5a: mov rax, qword ptr [rbp - 0x20]
    rax = v4002;

    // 0x141583c5e: sub rax, qword ptr [rbp - 0x38]
    rax = t113;

    // 0x141583c62: mov r15, qword ptr [rbp - 0x48]
    r15 = v4537;

    // 0x141583c66: mov r10, r15
    r10 = v5110;

    // 0x141583c69: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4351;

    // 0x141583c6d: or r10, rbx
    r10 = v5114;

    // 0x141583c70: imul rax, r10
    rax = v5102;

    // 0x141583c7e: mov ecx, r12d
    rcx = t114;

    // 0x141583c81: and ecx, r8d
    rcx = t115;

    // 0x141583c84: mov eax, r12d
    rax = t116;

    // 0x141583c87: and eax, 0xd926a
    rax = t117;

    // 0x141583c8c: add eax, eax
    rax = t118;

    // 0x141583c8e: lea r11d, [r12 + 0x2d926a]
    r11 = t119;

    // 0x141583c96: and r11d, r8d
    r11 = t120;

    // 0x141583c99: neg eax
    rax = t121;

    // 0x141583c9b: lea edx, [r12 + rax]
    rdx = t122;

    // 0x141583c9f: add edx, 0x2d926a
    rdx = t123;

    // 0x141583ca5: and edx, r8d
    rdx = t124;

    // 0x141583ca8: mov rsi, r12
    rsi = v3920;

    // 0x141583cab: shr rsi, 0x16
    rsi = t125;

    // 0x141583caf: mov edi, esi
    rdi = t126;

    // 0x141583cb1: and edi, r8d
    rdi = t127;

    // 0x141583cb4: mov r9, r12
    r9 = v3920;

    // 0x141583cb7: shr r9, 0x15
    r9 = t128;

    // 0x141583cbb: and r9d, 0x37631f
    r9 = t129;

    // 0x141583cc7: seta al
    rax = t130;

    // 0x141583ccd: adc esi, 0x3bb18f
    rsi = t131;

    // 0x141583cd3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3008;

    // 0x141583cda: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3135;

    // 0x141583ce1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3407;

    // 0x141583cec: mov r11d, esi
    r11 = t131;

    // 0x141583cef: sub r11d, r9d
    r11 = t132;

    // 0x141583cf2: sub r11d, eax
    r11 = t133;

    // 0x141583cf5: mov ecx, r11d
    rcx = t133;

    // 0x141583cf8: shl r11, 0x16
    r11 = t134;

    // 0x141583cfc: or rdx, r11
    rdx = t135;

    // 0x141583cff: and ecx, r8d
    rcx = t136;

    // 0x141583d02: and esi, r8d
    rsi = t137;

    // 0x141583d05: mov r8, r12
    r8 = v3920;

    // 0x141583d08: shr r8, 0x2c
    r8 = t138;

    // 0x141583d0c: shr r12, 0x2b
    r12 = t139;

    // 0x141583d10: and r12d, 0x5281f
    r12 = t140;

    // 0x141583d17: add r9d, eax
    r9 = t141;

    // 0x141583d1a: neg r9d
    r9 = t142;

    // 0x141583d27: sete r11b
    r11 = t143;

    // 0x141583d2b: and r11d, eax
    r11 = t144;

    // 0x141583d32: seta al
    rax = t145;

    // 0x141583d35: or eax, r11d
    rax = t146;

    // 0x141583d38: add eax, r12d
    rax = t147;

    // 0x141583d3d: adc r8d, 0
    r8 = t148;

    // 0x141583d41: sub r8d, eax
    r8 = t149;

    // 0x141583d4e: and rsi, rdx
    rsi = t150;

    // 0x141583d51: add r8d, 0xa940f
    r8 = t151;

    // 0x141583d58: shl r8, 0x2c
    r8 = t152;

    // 0x141583d5c: mov rax, qword ptr [rbp - 0x38]
    rax = v3881;

    // 0x141583d60: sub rsi, rax
    rsi = t153;

    // 0x141583d63: add rsi, r8
    rsi = t154;

    // 0x141583d66: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5123;

    // 0x141583d6a: sub rsi, rcx
    rsi = t155;

    // 0x141583d6d: mov r11, qword ptr [rbp - 0x50]
    r11 = v4834;

    // 0x141583d71: imul rsi, r11
    rsi = v5522;

    // 0x141583d75: add rsi, rcx
    rsi = t156;

    // 0x141583d78: add rax, rsi
    rax = t157;

    // 0x141583d7b: neg rsi
    rsi = t158;

    // 0x141583d82: add rsi, rax
    rsi = v5544;

    // 0x141583d85: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3935;

    // 0x141583d89: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3987;

    // 0x141583d8d: sub rcx, rdx
    rcx = t159;

    // 0x141583d90: mov r9, qword ptr [rbp - 0x88]
    r9 = v3822;

    // 0x141583d97: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4045;

    // 0x141583d9b: or r9, rdi
    r9 = t160;

    // 0x141583d9e: mov rax, r11
    rax = v5530;

    // 0x141583da4: or rax, r13
    rax = v5597;

    // 0x141583da7: or rax, r9
    rax = t161;

    // 0x141583daa: mov r14, r15
    r14 = v5110;

    // 0x141583dad: or rax, r15
    rax = v5611;

    // 0x141583db0: imul rax, rcx
    rax = t162;

    // 0x141583db4: add rax, rdx
    rax = t163;

    // 0x141583db7: mov cl, byte ptr [rbp - 3]
    rcx = t164;

    // 0x141583dbd: or cl, bl
    rcx = t165;

    // 0x141583dc9: mov r8, qword ptr [rbp - 0x90]
    r8 = v3961;

    // 0x141583dd0: sub r8, rcx
    r8 = v5668;

    // 0x141583dd3: mov r12, qword ptr [rbp - 0x10]
    r12 = v4473;

    // 0x141583ddb: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x141583de2: mov r15, qword ptr [rbp - 0x18]
    r15 = v5081;

    // 0x141583df7: setne al
    rax = t166;

    // 0x141583dfa: or al, dl
    rax = t166;

    // 0x141583e0b: add rdx, rcx
    rdx = v5666;

    // 0x141583e16: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3974;

    // 0x141583e1d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3948;

    // 0x141583e24: sub rdx, rcx
    rdx = t167;

    // 0x141583e27: imul rdx, r10
    rdx = v5778;

    // 0x141583e2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3894;

    // 0x141583e32: sub rax, rcx
    rax = t168;

    // 0x141583e35: sub rax, rdx
    rax = t169;

    // 0x141583e38: imul rax, r11
    rax = v5800;

    // 0x141583e3c: add rax, rdx
    rax = t170;

    // 0x141583e3f: add rcx, rax
    rcx = t171;

    // 0x141583e42: neg rax
    rax = t172;

    // 0x141583e49: add rax, rcx
    rax = v5820;

    // 0x141583e62: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3868;

    // 0x141583e66: mov rcx, rsi
    rcx = v5868;

    // 0x141583e8e: add rcx, rdx
    rcx = v5900;

    // 0x141583ea3: add rax, qword ptr [rbp - 0xb0]
    rax = t173;

    // 0x141583eaa: imul rax, rdi
    rax = t174;

    // 0x141583eae: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2807;

    // 0x141583eb5: mov rdx, rsi
    rdx = v5868;

    // 0x141583ec8: add rcx, rax
    rcx = t175;

    // 0x141583edd: imul rax, r9
    rax = t176;

    // 0x141583ef2: imul rdi, r9
    rdi = t177;

    // 0x141583f00: add rcx, rdi
    rcx = t178;

    // 0x141583f03: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6008;

    // 0x141583f08: sub rdi, rcx
    rdi = t179;

    // 0x141583f15: add rdx, rdi
    rdx = t180;

    // 0x141583f1c: sub rdi, rdx
    rdi = v6020;

    // 0x141583f29: add rsi, rdi
    rsi = t181;

    // 0x141583f2c: imul rsi, r11
    rsi = v6052;

    // 0x141583f30: sub rdi, rsi
    rdi = t182;

    // 0x141583f33: mov r9, rdi
    r9 = v6064;

    // 0x141583f40: add rdi, r9
    rdi = t183;

    // 0x141583f47: add rax, r8
    rax = t184;

    // 0x141583f4a: add rax, rcx
    rax = t185;

    // 0x141583f4d: add rax, rdx
    rax = v6096;

    // 0x141583f50: add rax, rsi
    rax = t186;

    // 0x141583f53: add rax, rdi
    rax = v6112;

    // 0x141583f60: add rcx, rax
    rcx = t187;

    // 0x141583f63: add rcx, r15
    rcx = t188;

    // 0x141583f6d: pop rbp
    rbp = v2057;

    // 0x1404481bf: mov rsp, r12
    rsp = v5687;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5564;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5631;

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
    rdi = v5755;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fb5e: mov rax, rcx
    rax = v6172;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v6172;

    // 0x14008fb6e: imul r9, r8
    r9 = t189;

    // 0x14008fb72: mov r10, r9
    r10 = v6288;

    // 0x14008fb75: shr r10, 0x20
    r10 = t190;

    // 0x14008fb79: mov rcx, r9
    rcx = v6288;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t191;

    // 0x14008fb80: shr r10, cl
    r10 = t192;

    // 0x14008fb83: xor r10, r9
    r10 = t193;

    // 0x14008fb86: imul r10, r8
    r10 = t194;

    // 0x14008fb8a: xor r10, rax
    r10 = t195;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t196;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t197;

    // 0x14008fbb1: xor rcx, rax
    rcx = t198;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t199;

    // 0x14008fbc1: imul rax, r10
    rax = t200;

    // 0x14008fbcc: sub rdx, rax
    rdx = t201;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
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
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x140395e8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141894e28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141894e36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141894e4b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1415834ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415834c7: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x1415834f5: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x63d3e94aaaf583f7;

    // 0x1415834f8: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141583509: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x63d3e94aaaf583f8;

    // 0x14158351d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa0ace84fe8302398;

    // 0x141583527: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2883;

    // 0x141583535: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa0ace84fe8302397;

    // 0x14158353b: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141583595: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x6b;
    *(uint8_t*)0x7fff001fed66 = 0x5;
    *(uint8_t*)0x7fff001fed65 = 0xfa;
    *(uint8_t*)0x7fff001fed64 = 0xb9;
    *(uint8_t*)0x7fff001fed63 = 0x19;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0x9b;
    *(uint64_t*)0x7fff001fed60 = v3008;

    // 0x1415835f0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x141583607: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x8;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v3135;

    // 0x1415836f2: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x94;
    *(uint8_t*)0x7fff001fed76 = 0xfa;
    *(uint8_t*)0x7fff001fed75 = 0x85;
    *(uint8_t*)0x7fff001fed74 = 0x45;
    *(uint8_t*)0x7fff001fed73 = 0xe6;
    *(uint8_t*)0x7fff001fed72 = 0xac;
    *(uint8_t*)0x7fff001fed71 = 0x54;
    *(uint64_t*)0x7fff001fed70 = v3407;

    // 0x141583739: cmp r9, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x14158373f: and eax, ebx
    *(bytes<0>*)<sym> = t287;

    // 0x141583751: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbea101c2ff974412;

    // 0x141583846: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x98;

    // 0x141583852: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3822;

    // 0x141583874: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc5;
    *(uint8_t*)0x7fff001fedf6 = 0x54;
    *(uint8_t*)0x7fff001fedf5 = 0x42;
    *(uint8_t*)0x7fff001fedf4 = 0xdf;
    *(uint8_t*)0x7fff001fedf3 = 0xf;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xc3;
    *(uint64_t*)0x7fff001fedf0 = v3868;

    // 0x14158387d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t288;
    *(uint8_t*)0x7fff001fedfe = t289;
    *(uint8_t*)0x7fff001fedfd = t290;
    *(uint8_t*)0x7fff001fedfc = t291;
    *(uint8_t*)0x7fff001fedfb = t292;
    *(uint8_t*)0x7fff001fedfa = t293;
    *(uint8_t*)0x7fff001fedf9 = t294;
    *(uint64_t*)0x7fff001fedf8 = v3881;

    // 0x141583886: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v3894;

    // 0x141583890: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1415838a6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3922;

    // 0x1415838b1: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t302;
    *(uint8_t*)0x7fff001fedb6 = t303;
    *(uint8_t*)0x7fff001fedb5 = t304;
    *(uint8_t*)0x7fff001fedb4 = t305;
    *(uint8_t*)0x7fff001fedb3 = t306;
    *(uint8_t*)0x7fff001fedb2 = t307;
    *(uint8_t*)0x7fff001fedb1 = t308;
    *(uint64_t*)0x7fff001fedb0 = v3935;

    // 0x1415838bc: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t309;
    *(uint8_t*)0x7fff001fed8e = t310;
    *(uint8_t*)0x7fff001fed8d = t311;
    *(uint8_t*)0x7fff001fed8c = t312;
    *(uint8_t*)0x7fff001fed8b = t313;
    *(uint8_t*)0x7fff001fed8a = t314;
    *(uint8_t*)0x7fff001fed89 = t315;
    *(uint64_t*)0x7fff001fed88 = v3948;

    // 0x1415838ca: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t316;
    *(uint8_t*)0x7fff001feda6 = t317;
    *(uint8_t*)0x7fff001feda5 = t318;
    *(uint8_t*)0x7fff001feda4 = t319;
    *(uint8_t*)0x7fff001feda3 = t320;
    *(uint8_t*)0x7fff001feda2 = t321;
    *(uint8_t*)0x7fff001feda1 = t322;
    *(uint64_t*)0x7fff001feda0 = v3961;

    // 0x1415838d8: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t323;
    *(uint8_t*)0x7fff001fed96 = t324;
    *(uint8_t*)0x7fff001fed95 = t325;
    *(uint8_t*)0x7fff001fed94 = t326;
    *(uint8_t*)0x7fff001fed93 = t327;
    *(uint8_t*)0x7fff001fed92 = t328;
    *(uint8_t*)0x7fff001fed91 = t329;
    *(uint64_t*)0x7fff001fed90 = v3974;

    // 0x1415838e6: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0x39;
    *(uint8_t*)0x7fff001fedbd = 0xd6;
    *(uint8_t*)0x7fff001fedbc = 0x40;
    *(uint8_t*)0x7fff001fedbb = 0xb5;
    *(uint8_t*)0x7fff001fedba = 0xbe;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v3987;

    // 0x14158391e: and r9d, edi
    *(bytes<0>*)<sym> = t330;

    // 0x141583921: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v4045;

    // 0x14158392f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t338;
    *(uint8_t*)0x7fff001fed86 = t339;
    *(uint8_t*)0x7fff001fed85 = t340;
    *(uint8_t*)0x7fff001fed84 = t341;
    *(uint8_t*)0x7fff001fed83 = t342;
    *(uint8_t*)0x7fff001fed82 = t343;
    *(uint8_t*)0x7fff001fed81 = t344;
    *(uint64_t*)0x7fff001fed80 = v4074;

    // 0x1415839fa: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xf8;
    *(uint8_t*)0x7fff001fedd6 = 0x31;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0x11;
    *(uint8_t*)0x7fff001fedd3 = 0x69;
    *(uint8_t*)0x7fff001fedd2 = 0x5e;
    *(uint8_t*)0x7fff001fedd1 = 0x6f;
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x141583a18: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4351;

    // 0x141583a23: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0xfa;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x9f;
    *(uint8_t*)0x7fff001fedca = 0xeb;
    *(uint8_t*)0x7fff001fedc9 = 0xdb;
    *(uint64_t*)0x7fff001fedc8 = v4368;

    // 0x141583a37: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4002;

    // 0x141583a6f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x78;
    *(uint8_t*)0x7fff001fee26 = 0x1f;
    *(uint8_t*)0x7fff001fee25 = 0x84;
    *(uint8_t*)0x7fff001fee24 = 0x7f;
    *(uint8_t*)0x7fff001fee23 = 0x79;
    *(uint8_t*)0x7fff001fee22 = 0xb8;
    *(uint8_t*)0x7fff001fee21 = 0x24;
    *(uint64_t*)0x7fff001fee20 = v4473;

    // 0x141583aa4: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4537;

    // 0x141583ab2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x68;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0x34;
    *(uint8_t*)0x7fff001feddc = 0x3f;
    *(uint8_t*)0x7fff001feddb = 0x4b;
    *(uint8_t*)0x7fff001fedda = 0x6;
    *(uint8_t*)0x7fff001fedd9 = 0xa4;
    *(uint64_t*)0x7fff001fedd8 = v4566;

    // 0x141583b9a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4834;

    // 0x141583be8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb95cb66fbde287b2;

    // 0x141583c56: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t345;
    *(uint8_t*)0x7fff001fee1e = t346;
    *(uint8_t*)0x7fff001fee1d = t347;
    *(uint8_t*)0x7fff001fee1c = t348;
    *(uint8_t*)0x7fff001fee1b = t349;
    *(uint8_t*)0x7fff001fee1a = t350;
    *(uint8_t*)0x7fff001fee19 = t351;
    *(uint64_t*)0x7fff001fee18 = v5081;

    // 0x141583c74: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = v5123;

    // 0x141583c7e: mov ecx, r12d
    *(bytes<0>*)<sym> = t359;

    // 0x141583c81: and ecx, r8d
    *(bytes<0>*)<sym> = t360;

    // 0x141583c84: mov eax, r12d
    *(bytes<0>*)<sym> = t359;

    // 0x141583c87: and eax, 0xd926a
    *(bytes<0>*)<sym> = t361;

    // 0x141583c8c: add eax, eax
    *(bytes<0>*)<sym> = t362;

    // 0x141583c8e: lea r11d, [r12 + 0x2d926a]
    *(bytes<0>*)<sym> = t363;

    // 0x141583c96: and r11d, r8d
    *(bytes<0>*)<sym> = t364;

    // 0x141583c99: neg eax
    *(bytes<0>*)<sym> = t365;

    // 0x141583c9b: lea edx, [r12 + rax]
    *(bytes<0>*)<sym> = t366;

    // 0x141583c9f: add edx, 0x2d926a
    *(bytes<0>*)<sym> = t367;

    // 0x141583ca5: and edx, r8d
    *(bytes<0>*)<sym> = t368;

    // 0x141583caf: mov edi, esi
    *(bytes<0>*)<sym> = t369;

    // 0x141583cb1: and edi, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x141583cbb: and r9d, 0x37631f
    *(bytes<0>*)<sym> = t371;

    // 0x141583cc4: cmp edx, r11d
    *(bytes<0>*)<sym> = t372;

    // 0x141583cca: cmp r11d, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x141583ccd: adc esi, 0x3bb18f
    *(bytes<0>*)<sym> = t374;

    // 0x141583ce8: mov qword ptr [r14 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v5284;

    // 0x141583cef: sub r11d, r9d
    *(bytes<0>*)<sym> = t375;

    // 0x141583cf2: sub r11d, eax
    *(bytes<0>*)<sym> = t376;

    // 0x141583cff: and ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x141583d02: and esi, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x141583d10: and r12d, 0x5281f
    *(bytes<0>*)<sym> = t379;

    // 0x141583d17: add r9d, eax
    *(bytes<0>*)<sym> = t380;

    // 0x141583d1a: neg r9d
    *(bytes<0>*)<sym> = t381;

    // 0x141583d20: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = t382;

    // 0x141583d2b: and r11d, eax
    *(bytes<0>*)<sym> = t383;

    // 0x141583d30: cmp ecx, esi
    *(bytes<0>*)<sym> = t384;

    // 0x141583d35: or eax, r11d
    *(bytes<0>*)<sym> = t385;

    // 0x141583d38: add eax, r12d
    *(bytes<0>*)<sym> = t386;

    // 0x141583d3b: cmp esi, edi
    *(bytes<0>*)<sym> = t387;

    // 0x141583d3d: adc r8d, 0
    *(bytes<0>*)<sym> = t388;

    // 0x141583d41: sub r8d, eax
    *(bytes<0>*)<sym> = t389;

    // 0x141583d51: add r8d, 0xa940f
    *(bytes<0>*)<sym> = t390;

    // 0x141583de6: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t391;
    *(uint8_t*)0x7fff001fee46 = t392;
    *(uint8_t*)0x7fff001fee45 = t393;
    *(uint8_t*)0x7fff001fee44 = t394;
    *(uint8_t*)0x7fff001fee43 = t395;
    *(uint8_t*)0x7fff001fee42 = t396;
    *(uint8_t*)0x7fff001fee41 = t397;
    *(uint64_t*)0x7fff001fee40 = v5689;

    // 0x141583dea: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v5564;

    // 0x141583def: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
    *(uint64_t*)0x7fff001fef40 = v5631;

    // 0x141583e0e: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v5755;

    // 0x141583e4c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v5840;

    // 0x141583e91: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0x90;
    *(uint8_t*)0x7fff001fefdc = 0x47;
    *(uint8_t*)0x7fff001fefdb = 0x57;
    *(uint8_t*)0x7fff001fefda = 0x37;
    *(uint8_t*)0x7fff001fefd9 = 0x79;
    *(uint64_t*)0x7fff001fefd8 = v5912;

    // 0x141583ecb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t419;
    *(uint8_t*)0x7fff001fefe6 = t420;
    *(uint8_t*)0x7fff001fefe5 = t421;
    *(uint8_t*)0x7fff001fefe4 = t422;
    *(uint8_t*)0x7fff001fefe3 = t423;
    *(uint8_t*)0x7fff001fefe2 = t424;
    *(uint8_t*)0x7fff001fefe1 = t425;
    *(uint64_t*)0x7fff001fefe0 = v5967;

    // 0x1404481c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1404481c7;

    // 0x1404481cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1404481d3;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t426;
    *(uint8_t*)0x7fff001feff6 = t427;
    *(uint8_t*)0x7fff001feff5 = t428;
    *(uint8_t*)0x7fff001feff4 = t429;
    *(uint8_t*)0x7fff001feff3 = t430;
    *(uint8_t*)0x7fff001feff2 = t431;
    *(uint8_t*)0x7fff001feff1 = t432;
    *(uint64_t*)0x7fff001feff0 = v6192;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t433;
    *(uint8_t*)0x7fff001fefee = t434;
    *(uint8_t*)0x7fff001fefed = t435;
    *(uint8_t*)0x7fff001fefec = t436;
    *(uint8_t*)0x7fff001fefeb = t437;
    *(uint8_t*)0x7fff001fefea = t438;
    *(uint8_t*)0x7fff001fefe9 = t439;
    *(uint64_t*)0x7fff001fefe8 = v6222;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0x9c9dba1eee3876fb: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t440;
    *(uint8_t*)0x9e280634396166c7 = t440;

    // 0x9c9dba1eee3876fd: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t441;
    *(uint8_t*)0x9e280634396166c7 = t441;

    // 0x9c9dba1eee3876ff: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t442;
    *(uint8_t*)0x9e280634396166c7 = t442;

    // 0x9c9dba1eee387701: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t443;
    *(uint8_t*)0x9e280634396166c7 = t443;

    // 0x9c9dba1eee387703: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t444;
    *(uint8_t*)0x9e280634396166c7 = t444;

    // 0x9c9dba1eee387705: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t445;
    *(uint8_t*)0x9e280634396166c7 = t445;

    // 0x9c9dba1eee387707: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t446;
    *(uint8_t*)0x9e280634396166c7 = t446;

    // 0x9c9dba1eee387709: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t447;
    *(uint8_t*)0x9e280634396166c7 = t447;

    // 0x9c9dba1eee38770b: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t448;
    *(uint8_t*)0x9e280634396166c7 = t448;

    // 0x9c9dba1eee38770d: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t449;
    *(uint8_t*)0x9e280634396166c7 = t449;

    // 0x9c9dba1eee38770f: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t450;
    *(uint8_t*)0x9e280634396166c7 = t450;

    // 0x9c9dba1eee387711: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t451;
    *(uint8_t*)0x9e280634396166c7 = t451;

    // 0x9c9dba1eee387713: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t452;
    *(uint8_t*)0x9e280634396166c7 = t452;

    // 0x9c9dba1eee387715: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t453;
    *(uint8_t*)0x9e280634396166c7 = t453;

    // 0x9c9dba1eee387717: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t454;
    *(uint8_t*)0x9e280634396166c7 = t454;

    // 0x9c9dba1eee387719: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t455;
    *(uint8_t*)0x9e280634396166c7 = t455;

    // 0x9c9dba1eee38771b: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t456;
    *(uint8_t*)0x9e280634396166c7 = t456;

    // 0x9c9dba1eee38771d: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t457;
    *(uint8_t*)0x9e280634396166c7 = t457;

    // 0x9c9dba1eee38771f: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t458;
    *(uint8_t*)0x9e280634396166c7 = t458;

    // 0x9c9dba1eee387721: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t459;
    *(uint8_t*)0x9e280634396166c7 = t459;

    // 0x9c9dba1eee387723: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t460;
    *(uint8_t*)0x9e280634396166c7 = t460;

    // 0x9c9dba1eee387725: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t461;
    *(uint8_t*)0x9e280634396166c7 = t461;

    // 0x9c9dba1eee387727: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t462;
    *(uint8_t*)0x9e280634396166c7 = t462;

    // 0x9c9dba1eee387729: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t463;
    *(uint8_t*)0x9e280634396166c7 = t463;

    // 0x9c9dba1eee38772b: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t464;
    *(uint8_t*)0x9e280634396166c7 = t464;

    // 0x9c9dba1eee38772d: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t465;
    *(uint8_t*)0x9e280634396166c7 = t465;

    // 0x9c9dba1eee38772f: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t466;
    *(uint8_t*)0x9e280634396166c7 = t466;

    // 0x9c9dba1eee387731: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t467;
    *(uint8_t*)0x9e280634396166c7 = t467;

    // 0x9c9dba1eee387733: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t468;
    *(uint8_t*)0x9e280634396166c7 = t468;

    // 0x9c9dba1eee387735: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t469;
    *(uint8_t*)0x9e280634396166c7 = t469;

    // 0x9c9dba1eee387737: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t470;
    *(uint8_t*)0x9e280634396166c7 = t470;

    // 0x9c9dba1eee387739: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t471;
    *(uint8_t*)0x9e280634396166c7 = t471;

    // 0x9c9dba1eee38773b: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t472;
    *(uint8_t*)0x9e280634396166c7 = t472;

    // 0x9c9dba1eee38773d: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t473;
    *(uint8_t*)0x9e280634396166c7 = t473;

    // 0x9c9dba1eee38773f: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t474;
    *(uint8_t*)0x9e280634396166c7 = t474;

    // 0x9c9dba1eee387741: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t475;
    *(uint8_t*)0x9e280634396166c7 = t475;

    // 0x9c9dba1eee387743: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t476;
    *(uint8_t*)0x9e280634396166c7 = t476;

    // 0x9c9dba1eee387745: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t477;
    *(uint8_t*)0x9e280634396166c7 = t477;

    // 0x9c9dba1eee387747: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t478;
    *(uint8_t*)0x9e280634396166c7 = t478;

    // 0x9c9dba1eee387749: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t479;
    *(uint8_t*)0x9e280634396166c7 = t479;

    // 0x9c9dba1eee38774b: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t480;
    *(uint8_t*)0x9e280634396166c7 = t480;

    // 0x9c9dba1eee38774d: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t481;
    *(uint8_t*)0x9e280634396166c7 = t481;

    // 0x9c9dba1eee38774f: add byte ptr [rax], al
    *(uint8_t*)0x9e280634396166c7 = t482;
    *(uint8_t*)0x9e280634396166c7 = t482;
```
