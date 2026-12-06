# Devirtualized pseudocode — chain driver_140462d94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462d94` |
| seed | `0xeb489149fd47f4ad` |
| insns_emulated | `3748` |
| expected_insns | `1045` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4f5e85eceef8f550` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1014 |
| raw mem_writes | 6446 |
| stmts after lifting | 2316 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 667 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xbe94b542faa37719
   rcx = 0xda55b97554299c6d
   rdx = 0x4f5e85eceef8e0e4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4f5e85eceef8f552
```

## CSE common sub-expressions

```
    t1 = (v4315 ^ v4311)
    t2 = (v4317 * v4311)
    t3 = (v4328 >> 0x3c)
    t4 = (v4337 >> 0x20)
    t5 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
    t6 = (v4346 ^ v4324)
    t7 = (v4371 * v4311)
    t8 = (v4384 ^ v4382)
    t9 = (v4386 * v4382)
   t10 = (v4397 >> 0x3c)
   t11 = (v4406 >> 0x20)
   t12 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t13 = (v4415 ^ v4393)
   t14 = (v4422 * v4382)
   t15 = (v4378 ^ v4429)
   t16 = (v4440 ^ v4433)
   t17 = (v4451 ^ v4449)
   t18 = (v4453 * v4449)
   t19 = (v4464 >> 0x3c)
   t20 = (v4473 >> 0x20)
   t21 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
   t22 = (v4482 ^ v4460)
   t23 = (v4489 * v4449)
   t24 = (v4496 ^ v4429)
   t25 = (v4509 ^ v4507)
   t26 = (v4511 * v4507)
   t27 = (v4522 >> 0x3c)
   t28 = (v4531 >> 0x20)
   t29 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t30 = (v4547 ^ v4500)
   t31 = (v4549 | v4442)
   t32 = (v4540 ^ v4518)
   t33 = (v4563 * v4507)
   t34 = (v4570 ^ v4429)
   t35 = (v4581 ^ v4574)
   t36 = (v4583 | v4556)
   t37 = concat(0x0, ((v4644 == 1) ? 0x1 : 0x0))
   t38 = (v4731 ^ v4729)
   t39 = (v4733 * v4729)
   t40 = (v4744 >> 0x3c)
   t41 = (v4753 >> 0x20)
   t42 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
   t43 = zext<?>(v4773)
   t44 = (v4762 ^ v4740)
   t45 = (v4792 * v4729)
   t46 = (v4799 ^ v4429)
   t47 = (v4829 - v4821)
   t48 = (v4839 + v4831)
   t49 = (v4841 * v4774)
   t50 = (v4849 + v4821)
   t51 = (v5074 - v4853)
   t52 = (v5301 - v4853)
   t53 = (v5303 - v5086)
   t54 = (v5319 + v5311)
   t55 = (v5331 ^ v5329)
   t56 = (v5333 * v5329)
   t57 = (v5344 >> 0x3c)
   t58 = (v5353 >> 0x20)
   t59 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t60 = (v5371 ^ v5369)
   t61 = (v5373 * v5369)
   t62 = (v5384 >> 0x3c)
   t63 = (v5393 >> 0x20)
   t64 = (v5395 >> (zext<64>(extract<7:0>(v5386)) & 0x3f))
   t65 = (v5362 ^ v5340)
   t66 = (v5409 * v5329)
   t67 = (v5402 ^ v5380)
   t68 = (v5420 * v5369)
   t69 = (v5427 ^ v5416)
   t70 = (v5438 ^ v5431)
   t71 = (v5449 ^ v5447)
   t72 = (v5451 * v5447)
   t73 = (v5462 >> 0x3c)
   t74 = (v5471 >> 0x20)
   t75 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t76 = (v5480 ^ v5458)
   t77 = (v5487 * v5447)
   t78 = (v5494 ^ v5416)
   t79 = (v5505 ^ v5498)
   t80 = (v5516 ^ v5514)
   t81 = (v5518 * v5514)
   t82 = (v5529 >> 0x3c)
   t83 = (v5538 >> 0x20)
   t84 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t85 = (v5507 | v5440)
   t86 = (v5547 ^ v5525)
   t87 = (v5561 * v5514)
   t88 = (v5568 ^ v5416)
   t89 = (v5579 ^ v5572)
   t90 = (v5603 + v4853)
   t91 = (v5613 - v5605)
   t92 = (v5581 | v5554)
   t93 = concat(0x0, ((v5645 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5651)
   t95 = (v4313 ^ v5659)
   t96 = (v5661 * v5659)
   t97 = (v5672 >> 0x3c)
   t98 = (v5681 >> 0x20)
   t99 = (v5683 >> (zext<64>(extract<7:0>(v5674)) & 0x3f))
  t100 = (v5690 ^ v5668)
  t101 = (v5697 * v5659)
  t102 = (v5704 ^ v5416)
  t103 = (v5708 - v4853)
  t104 = (v5715 - v5086)
  t105 = (v5731 - v5636)
  t106 = (v5747 + v5739)
  t107 = (v5605 + v3126)
  t108 = (v5757 + v5636)
  t109 = (v5749 * v5652)
  t110 = (v5765 + v5790)
  t111 = (v5792 + v5773)
  t112 = (v5868 * v5870)
  t113 = (v5870 - v5876)
  t114 = (v5841 ^ v5892)
  t115 = (v5901 * v5894)
  t116 = (v5894 - v5907)
  t117 = (v5878 - v5927)
  t118 = (v5903 - v5907)
  t119 = (v5943 - v5923)
  t120 = (v5872 - v5907)
  t121 = (v5959 - v5923)
  t122 = (v5860 ^ v5892)
  t123 = (v5975 - v5907)
  t124 = (v5982 - v5923)
  t125 = (v5923 + v5907)
  t126 = (v5951 * v4774)
  t127 = (v5967 - v6006)
  t128 = (v5990 - v6006)
  t129 = (v5935 - v6006)
  t130 = (v5998 + v6006)
  t131 = (v6018 - v6060)
  t132 = (v6026 - v6060)
  t133 = (v6034 + v6060)
  t134 = (v6072 - v6088)
  t135 = (v6080 + v6088)
  t136 = (v6092 * v5777)
  t137 = (v6100 + v6108)
  t138 = (v6692 - v6705)
  t139 = (v6701 - v6705)
  t140 = (v6719 - v6715)
  t141 = (v6727 * v6735)
  t142 = (v6737 + v6715)
  t143 = (v6749 * v6705)
  t144 = (v6705 + v6741)
  t145 = (v6751 - v6741)
  t146 = (v6755 + v6773)
  t147 = (v6773 + v6741)
  t148 = (v6793 | v5623)
  t149 = -(v6785)
  t150 = (v6802 * v6795)
  t151 = (v6810 + v6777)
  t152 = concat(extract<63:8>(v6741), 0x0)
  t153 = concat(extract<63:8>(v6741), 0xcc)
  t154 = (v6881 * v6853)
  t155 = (v6894 - v6888)
  t156 = (v6902 + v6851)
  t157 = (v6943 - v6888)
  t158 = (v6945 - v6939)
  t159 = (v6888 + v6920)
  t160 = (v6961 + v6939)
  t161 = (v6953 * v6795)
  t162 = (v6969 + v6977)
  t163 = concat(extract<63:8>(v6814), 0x1)
  t164 = concat(extract<63:8>(v6814), 0x0)
  t165 = (v6991 * v7100)
  t166 = (v7147 * v7100)
  t167 = (v7180 * v6831)
  t168 = (v7186 * v7182)
  t169 = (v7192 * v7182)
  t170 = (v7188 + v6831)
  t171 = (v7206 + v7194)
  t172 = (v7198 + v7216)
  t173 = (v7194 - v7216)
  t174 = (v7228 * v7107)
  t175 = (v7236 + v7220)
  t176 = zext<?>(v7263)
  t177 = -(v7264)
  t178 = (v7268 * v7100)
  t179 = (v7276 + v7264)
  t180 = (v7307 - v7305)
  t181 = (v7305 + v7319)
  t182 = (v7301 - v7334)
  t183 = (v7344 + v7336)
  t184 = (v7356 + v4803)
  t185 = (v7346 * v6735)
  t186 = (v7364 * v6735)
  t187 = (v7418 * v6735)
  t188 = (v7441 * v7261)
  t189 = (v7449 * v7445)
  t190 = (v7455 * v7445)
  t191 = (v7451 + v7443)
  t192 = (v7469 - v7443)
  t193 = (v7461 + v7489)
  t194 = (v7457 - v7489)
  t195 = (v7501 * v6795)
  t196 = (v7509 + v7493)
  t197 = -(v7534)
  t198 = (v7550 - v7546)
  t199 = (v7568 + v7546)
  t200 = (v7534 + v7572)
  t201 = -(v7572)
  t202 = (v7588 * v7596)
  t203 = (v7598 + v7580)
  t204 = (v7625 * v7100)
  t205 = (v7660 * v7100)
  t206 = (v7334 + v7392)
  t207 = (v7392 + v7319)
  t208 = (v7709 * v7711)
  t209 = (v7717 - v7701)
  t210 = (v7719 - v7711)
  t211 = (v7713 - v7701)
  t212 = (v7693 + v7743)
  t213 = (v7727 - v7743)
  t214 = (v7743 + v7701)
  t215 = (v7747 + v7771)
  t216 = (v7763 + v7771)
  t217 = -(v7783)
  t218 = (v7791 * v7596)
  t219 = (v7799 + v7775)
  t220 = -(v7396)
  t221 = (v7832 + v7824)
  t222 = (v7842 + v7396)
  t223 = (v7844 + v7852)
  t224 = (v7400 - v8008)
  t225 = (v8018 + v8010)
  t226 = (v8010 - v8028)
  t227 = (v8040 + v8032)
  t228 = (v8032 - v8050)
  t229 = (v8062 + v8054)
  t230 = (v8064 * v7596)
  t231 = (v8084 + v8008)
  t232 = (v8092 + v8028)
  t233 = (v8100 + v8050)
  t234 = (v8108 + v8072)
  t235 = (v8124 + v8116)
  t236 = (v8126 + v5800)
  t237 = (v8282 * v8280)
  t238 = (v8288 >> 0x20)
  t239 = (v8297 >> 0x3c)
  t240 = (v8290 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t241 = (v8306 ^ v8284)
  t242 = (v8313 * v8280)
  t243 = (v8320 ^ v8278)
  t244 = concat(extract<63:8>(v8218), 0x0)
  t245 = (v8335 * v8324)
  t246 = (v8341 ^ v8278)
  t247 = (v8343 ^ v8337)
  t248 = (v8357 * v8324)
  t249 = (v8363 - v8359)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v3139)
  t335 = extract<55:48>(v3139)
  t336 = extract<47:40>(v3139)
  t337 = extract<39:32>(v3139)
  t338 = extract<31:24>(v3139)
  t339 = extract<23:16>(v3139)
  t340 = extract<15:8>(v3139)
  t341 = extract<63:56>(v3152)
  t342 = extract<55:48>(v3152)
  t343 = extract<47:40>(v3152)
  t344 = extract<39:32>(v3152)
  t345 = extract<31:24>(v3152)
  t346 = extract<23:16>(v3152)
  t347 = extract<15:8>(v3152)
  t348 = extract<63:56>(v3165)
  t349 = extract<55:48>(v3165)
  t350 = extract<47:40>(v3165)
  t351 = extract<39:32>(v3165)
  t352 = extract<31:24>(v3165)
  t353 = extract<23:16>(v3165)
  t354 = extract<15:8>(v3165)
  t355 = extract<63:56>(v3178)
  t356 = extract<55:48>(v3178)
  t357 = extract<47:40>(v3178)
  t358 = extract<39:32>(v3178)
  t359 = extract<31:24>(v3178)
  t360 = extract<23:16>(v3178)
  t361 = extract<15:8>(v3178)
  t362 = extract<63:56>(v3217)
  t363 = extract<55:48>(v3217)
  t364 = extract<47:40>(v3217)
  t365 = extract<39:32>(v3217)
  t366 = extract<31:24>(v3217)
  t367 = extract<23:16>(v3217)
  t368 = extract<15:8>(v3217)
  t369 = extract<63:56>(v3230)
  t370 = extract<55:48>(v3230)
  t371 = extract<47:40>(v3230)
  t372 = extract<39:32>(v3230)
  t373 = extract<31:24>(v3230)
  t374 = extract<23:16>(v3230)
  t375 = extract<15:8>(v3230)
  t376 = extract<63:56>(v3243)
  t377 = extract<55:48>(v3243)
  t378 = extract<47:40>(v3243)
  t379 = extract<39:32>(v3243)
  t380 = extract<31:24>(v3243)
  t381 = extract<23:16>(v3243)
  t382 = extract<15:8>(v3243)
  t383 = extract<63:56>(v3256)
  t384 = extract<55:48>(v3256)
  t385 = extract<47:40>(v3256)
  t386 = extract<39:32>(v3256)
  t387 = extract<31:24>(v3256)
  t388 = extract<23:16>(v3256)
  t389 = extract<15:8>(v3256)
  t390 = extract<63:56>(v3269)
  t391 = extract<55:48>(v3269)
  t392 = extract<47:40>(v3269)
  t393 = extract<39:32>(v3269)
  t394 = extract<31:24>(v3269)
  t395 = extract<23:16>(v3269)
  t396 = extract<15:8>(v3269)
  t397 = extract<63:56>(v3282)
  t398 = extract<55:48>(v3282)
  t399 = extract<47:40>(v3282)
  t400 = extract<39:32>(v3282)
  t401 = extract<31:24>(v3282)
  t402 = extract<23:16>(v3282)
  t403 = extract<15:8>(v3282)
  t404 = (extract<31:0>(v4727) & 0x1)
  t405 = extract<63:56>(v4774)
  t406 = extract<55:48>(v4774)
  t407 = extract<47:40>(v4774)
  t408 = extract<39:32>(v4774)
  t409 = extract<31:24>(v4773)
  t410 = extract<23:16>(v4773)
  t411 = extract<15:8>(v4773)
  t412 = extract<63:56>(v4803)
  t413 = extract<55:48>(v4803)
  t414 = extract<47:40>(v4803)
  t415 = extract<39:32>(v4803)
  t416 = extract<31:24>(v4803)
  t417 = extract<23:16>(v4803)
  t418 = extract<15:8>(v4803)
  t419 = (extract<31:0>(v5649) & 0x1)
  t420 = extract<63:56>(v5652)
  t421 = extract<55:48>(v5652)
  t422 = extract<47:40>(v5652)
  t423 = extract<39:32>(v5652)
  t424 = extract<31:24>(v5651)
  t425 = extract<23:16>(v5651)
  t426 = extract<15:8>(v5651)
  t427 = extract<63:56>(v5800)
  t428 = extract<55:48>(v5800)
  t429 = extract<47:40>(v5800)
  t430 = extract<39:32>(v5800)
  t431 = extract<31:24>(v5800)
  t432 = extract<23:16>(v5800)
  t433 = extract<15:8>(v5800)
  t434 = extract<63:56>(v7036)
  t435 = extract<55:48>(v7036)
  t436 = extract<47:40>(v7036)
  t437 = extract<39:32>(v7036)
  t438 = extract<31:24>(v7036)
  t439 = extract<23:16>(v7036)
  t440 = extract<15:8>(v7036)
  t441 = extract<63:56>(v6112)
  t442 = extract<55:48>(v6112)
  t443 = extract<47:40>(v6112)
  t444 = extract<39:32>(v6112)
  t445 = extract<31:24>(v6112)
  t446 = extract<23:16>(v6112)
  t447 = extract<15:8>(v6112)
  t448 = extract<63:56>(v6814)
  t449 = extract<55:48>(v6814)
  t450 = extract<47:40>(v6814)
  t451 = extract<39:32>(v6814)
  t452 = extract<31:24>(v6814)
  t453 = extract<23:16>(v6814)
  t454 = extract<15:8>(v6814)
  t455 = extract<63:56>(v6981)
  t456 = extract<55:48>(v6981)
  t457 = extract<47:40>(v6981)
  t458 = extract<39:32>(v6981)
  t459 = extract<31:24>(v6981)
  t460 = extract<23:16>(v6981)
  t461 = extract<15:8>(v6981)
  t462 = extract<63:56>(v6795)
  t463 = extract<55:48>(v6795)
  t464 = extract<47:40>(v6795)
  t465 = extract<39:32>(v6795)
  t466 = extract<31:24>(v6795)
  t467 = extract<23:16>(v6795)
  t468 = extract<15:8>(v6795)
  t469 = extract<63:56>(v7124)
  t470 = extract<55:48>(v7124)
  t471 = extract<47:40>(v7124)
  t472 = extract<39:32>(v7124)
  t473 = extract<31:24>(v7124)
  t474 = extract<23:16>(v7124)
  t475 = extract<15:8>(v7124)
  t476 = extract<63:56>(v7159)
  t477 = extract<55:48>(v7159)
  t478 = extract<47:40>(v7159)
  t479 = extract<39:32>(v7159)
  t480 = extract<31:24>(v7159)
  t481 = extract<23:16>(v7159)
  t482 = extract<15:8>(v7159)
  t483 = extract<63:56>(v7240)
  t484 = extract<55:48>(v7240)
  t485 = extract<47:40>(v7240)
  t486 = extract<39:32>(v7240)
  t487 = extract<31:24>(v7240)
  t488 = extract<23:16>(v7240)
  t489 = extract<15:8>(v7240)
  t490 = (extract<31:0>(v7261) * 0xb44b50ef)
  t491 = extract<63:56>(v7280)
  t492 = extract<55:48>(v7280)
  t493 = extract<47:40>(v7280)
  t494 = extract<39:32>(v7280)
  t495 = extract<31:24>(v7280)
  t496 = extract<23:16>(v7280)
  t497 = extract<15:8>(v7280)
  t498 = extract<63:56>(v7319)
  t499 = extract<55:48>(v7319)
  t500 = extract<47:40>(v7319)
  t501 = extract<39:32>(v7319)
  t502 = extract<31:24>(v7319)
  t503 = extract<23:16>(v7319)
  t504 = extract<15:8>(v7319)
  t505 = extract<63:56>(v7426)
  t506 = extract<55:48>(v7426)
  t507 = extract<47:40>(v7426)
  t508 = extract<39:32>(v7426)
  t509 = extract<31:24>(v7426)
  t510 = extract<23:16>(v7426)
  t511 = extract<15:8>(v7426)
  t512 = extract<63:56>(v7513)
  t513 = extract<55:48>(v7513)
  t514 = extract<47:40>(v7513)
  t515 = extract<39:32>(v7513)
  t516 = extract<31:24>(v7513)
  t517 = extract<23:16>(v7513)
  t518 = extract<15:8>(v7513)
  t519 = extract<63:56>(v7602)
  t520 = extract<55:48>(v7602)
  t521 = extract<47:40>(v7602)
  t522 = extract<39:32>(v7602)
  t523 = extract<31:24>(v7602)
  t524 = extract<23:16>(v7602)
  t525 = extract<15:8>(v7602)
  t526 = extract<63:56>(v7637)
  t527 = extract<55:48>(v7637)
  t528 = extract<47:40>(v7637)
  t529 = extract<39:32>(v7637)
  t530 = extract<31:24>(v7637)
  t531 = extract<23:16>(v7637)
  t532 = extract<15:8>(v7637)
  t533 = extract<63:56>(v7672)
  t534 = extract<55:48>(v7672)
  t535 = extract<47:40>(v7672)
  t536 = extract<39:32>(v7672)
  t537 = extract<31:24>(v7672)
  t538 = extract<23:16>(v7672)
  t539 = extract<15:8>(v7672)
  t540 = extract<63:56>(v7803)
  t541 = extract<55:48>(v7803)
  t542 = extract<47:40>(v7803)
  t543 = extract<39:32>(v7803)
  t544 = extract<31:24>(v7803)
  t545 = extract<23:16>(v7803)
  t546 = extract<15:8>(v7803)
  t547 = extract<63:56>(v7856)
  t548 = extract<55:48>(v7856)
  t549 = extract<47:40>(v7856)
  t550 = extract<39:32>(v7856)
  t551 = extract<31:24>(v7856)
  t552 = extract<23:16>(v7856)
  t553 = extract<15:8>(v7856)
  t554 = extract<63:56>(v8188)
  t555 = extract<55:48>(v8188)
  t556 = extract<47:40>(v8188)
  t557 = extract<39:32>(v8188)
  t558 = extract<31:24>(v8188)
  t559 = extract<23:16>(v8188)
  t560 = extract<15:8>(v8188)
  t561 = extract<63:56>(v8218)
  t562 = extract<55:48>(v8218)
  t563 = extract<47:40>(v8218)
  t564 = extract<39:32>(v8218)
  t565 = extract<31:24>(v8218)
  t566 = extract<23:16>(v8218)
  t567 = extract<15:8>(v8218)
  t568 = extract<7:0>(v8359)
  t569 = (0x2 * extract<7:0>(v8359))
  t570 = (0x3 * extract<7:0>(v8359))
  t571 = (0x4 * extract<7:0>(v8359))
  t572 = (0x5 * extract<7:0>(v8359))
  t573 = (0x6 * extract<7:0>(v8359))
  t574 = (0x7 * extract<7:0>(v8359))
  t575 = (0x8 * extract<7:0>(v8359))
  t576 = (0x9 * extract<7:0>(v8359))
  t577 = (0xa * extract<7:0>(v8359))
  t578 = (0xb * extract<7:0>(v8359))
  t579 = (0xc * extract<7:0>(v8359))
  t580 = (0xd * extract<7:0>(v8359))
  t581 = (0xe * extract<7:0>(v8359))
  t582 = (0xf * extract<7:0>(v8359))
  t583 = (0x10 * extract<7:0>(v8359))
  t584 = (0x11 * extract<7:0>(v8359))
  t585 = (0x12 * extract<7:0>(v8359))
  t586 = (0x13 * extract<7:0>(v8359))
  t587 = (0x14 * extract<7:0>(v8359))
  t588 = (0x15 * extract<7:0>(v8359))
  t589 = (0x16 * extract<7:0>(v8359))
  t590 = (0x17 * extract<7:0>(v8359))
  t591 = (0x18 * extract<7:0>(v8359))
  t592 = (0x19 * extract<7:0>(v8359))
  t593 = (0x1a * extract<7:0>(v8359))
  t594 = (0x1b * extract<7:0>(v8359))
  t595 = (0x1c * extract<7:0>(v8359))
  t596 = (0x1d * extract<7:0>(v8359))
  t597 = (0x1e * extract<7:0>(v8359))
  t598 = (0x1f * extract<7:0>(v8359))
  t599 = (0x20 * extract<7:0>(v8359))
  t600 = (0x21 * extract<7:0>(v8359))
  t601 = (0x22 * extract<7:0>(v8359))
  t602 = (0x23 * extract<7:0>(v8359))
  t603 = (0x24 * extract<7:0>(v8359))
  t604 = (0x25 * extract<7:0>(v8359))
  t605 = (0x26 * extract<7:0>(v8359))
  t606 = (0x27 * extract<7:0>(v8359))
  t607 = (0x28 * extract<7:0>(v8359))
  t608 = (0x29 * extract<7:0>(v8359))
  t609 = (0x2a * extract<7:0>(v8359))
  t610 = (0x2b * extract<7:0>(v8359))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a15e18: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e11cd9: mov rbp, rsp
    rbp = v2770;

    // 0x140e11ce8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140e11cf0: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140e11d2c: imul rax, rcx
    rax = v2833;

    // 0x140e11d5a: imul rdi, rcx
    rdi = v2884;

    // 0x140e11d8b: mov r9, r8
    r9 = v2940;

    // 0x140e11db5: mov r8, r10
    r8 = v2794;

    // 0x140e11dc9: imul rsi, r9
    rsi = v2998;

    // 0x140e11dcd: mov r13, r9
    r13 = v2942;

    // 0x140e11de8: mov r15, r9
    r15 = v3040;

    // 0x140e11e11: imul r9, r15
    r9 = v3071;

    // 0x140e11e32: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140e11e3a: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140e11e43: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140e11e4c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e11e55: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140e11e64: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e11e73: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e11e7f: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140e11e8e: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140e11e9d: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140e11eac: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140e11ebb: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140e11eca: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140e11edd: mov rax, r8
    rax = v3191;

    // 0x140e11ee0: sub rax, r14
    rax = v3297;

    // 0x140e11ee6: imul rsi, rcx
    rsi = v3307;

    // 0x140e11ef7: sub r8, r14
    r8 = v3321;

    // 0x140e11f1d: lea rax, [rsi + r14]
    rax = v3315;

    // 0x140e11f21: imul r9, r13
    r9 = v3346;

    // 0x140e11f3c: imul r9, r15
    r9 = v3403;

    // 0x140e11f6f: mov rcx, rax
    rcx = v3453;

    // 0x140e11f92: imul r8, rcx
    r8 = v3482;

    // 0x140e11fad: mov r8, rax
    r8 = v3453;

    // 0x140e11fc0: imul r11, rcx
    r11 = v3564;

    // 0x140e11fdb: mov r8, rax
    r8 = v3453;

    // 0x140e11fee: imul r11, rcx
    r11 = v3624;

    // 0x140e12009: mov r8, rax
    r8 = v3453;

    // 0x140e1201c: imul r15, rcx
    r15 = v3684;

    // 0x140e12033: mov r15, rax
    r15 = v3453;

    // 0x140e1204d: imul r12, rcx
    r12 = v3744;

    // 0x140e12064: mov r12, rax
    r12 = v3453;

    // 0x140e12077: imul r13, rcx
    r13 = v3793;

    // 0x140e1208e: mov r12, rax
    r12 = v3453;

    // 0x140e120a1: imul r13, rcx
    r13 = v3842;

    // 0x140e120cf: imul r12, rcx
    r12 = v3900;

    // 0x140e120ea: mov r12, r14
    r12 = v3295;

    // 0x140e120ed: xor r12, r8
    r12 = v3939;

    // 0x140e120f4: mov rcx, r12
    rcx = v3950;

    // 0x140e120fb: mov rax, r12
    rax = v3950;

    // 0x140e1210f: mov rdx, r14
    rdx = v3295;

    // 0x140e12112: xor rdx, r13
    rdx = v3979;

    // 0x140e12119: mov rcx, rdx
    rcx = v3990;

    // 0x140e12120: mov rsi, rdx
    rsi = v3990;

    // 0x140e12131: mov r8, rax
    r8 = v4026;

    // 0x140e12145: mov r12, r14
    r12 = v3295;

    // 0x140e12148: xor r12, rdx
    r12 = v4043;

    // 0x140e1214f: mov rcx, r12
    rcx = v4054;

    // 0x140e12156: mov rax, r12
    rax = v4054;

    // 0x140e12174: mov r12, r14
    r12 = v3295;

    // 0x140e12177: xor r12, rdx
    r12 = v4101;

    // 0x140e1217e: mov rcx, r12
    rcx = v4112;

    // 0x140e12185: mov r13, r12
    r13 = v4112;

    // 0x140e121de: xor r14, rdx
    r14 = v4221;

    // 0x140e121e5: mov rcx, r14
    rcx = v4230;

    // 0x140e121ec: mov r13, r14
    r13 = v4230;

    // 0x140e12220: mov r8, rdx
    r8 = v4307;

    // 0x140e1222d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3165;

    // 0x140e12231: mov rsi, r13
    rsi = v4313;

    // 0x140e12234: xor rsi, rdx
    rsi = t1;

    // 0x140e12237: imul rsi, rdx
    rsi = t2;

    // 0x140e1223b: mov rcx, rsi
    rcx = v4324;

    // 0x140e1223e: shr rcx, 0x3c
    rcx = t3;

    // 0x140e12242: mov rdi, rsi
    rdi = v4324;

    // 0x140e12245: shr rdi, 0x20
    rdi = t4;

    // 0x140e12249: shr rdi, cl
    rdi = t5;

    // 0x140e12253: xor rdi, rsi
    rdi = t6;

    // 0x140e12256: imul rdi, rdx
    rdi = t7;

    // 0x140e12264: mov r9, r13
    r9 = v4313;

    // 0x140e12267: xor r9, rsi
    r9 = t8;

    // 0x140e1226a: imul r9, rsi
    r9 = t9;

    // 0x140e1226e: mov rcx, r9
    rcx = v4393;

    // 0x140e12271: shr rcx, 0x3c
    rcx = t10;

    // 0x140e12275: mov rdx, r9
    rdx = v4393;

    // 0x140e12278: shr rdx, 0x20
    rdx = t11;

    // 0x140e1227c: shr rdx, cl
    rdx = t12;

    // 0x140e1227f: xor rdx, r9
    rdx = t13;

    // 0x140e12282: imul rdx, rsi
    rdx = t14;

    // 0x140e12286: xor rdi, rdx
    rdi = t15;

    // 0x140e12293: xor rsi, rdi
    rsi = t16;

    // 0x140e122a0: mov r14, r13
    r14 = v4313;

    // 0x140e122a3: xor r14, r9
    r14 = t17;

    // 0x140e122a6: imul r14, r9
    r14 = t18;

    // 0x140e122aa: mov rcx, r14
    rcx = v4460;

    // 0x140e122ad: shr rcx, 0x3c
    rcx = t19;

    // 0x140e122b1: mov rdi, r14
    rdi = v4460;

    // 0x140e122b4: shr rdi, 0x20
    rdi = t20;

    // 0x140e122b8: shr rdi, cl
    rdi = t21;

    // 0x140e122bb: xor rdi, r14
    rdi = t22;

    // 0x140e122be: imul rdi, r9
    rdi = t23;

    // 0x140e122c2: xor rdi, rdx
    rdi = t24;

    // 0x140e122cf: mov r14, r13
    r14 = v4313;

    // 0x140e122d2: xor r14, r9
    r14 = t25;

    // 0x140e122d5: imul r14, r9
    r14 = t26;

    // 0x140e122d9: mov rcx, r14
    rcx = v4518;

    // 0x140e122dc: shr rcx, 0x3c
    rcx = t27;

    // 0x140e122e0: mov r12, r14
    r12 = v4518;

    // 0x140e122e3: shr r12, 0x20
    r12 = t28;

    // 0x140e122e7: shr r12, cl
    r12 = t29;

    // 0x140e122f4: xor rcx, rdi
    rcx = t30;

    // 0x140e122f7: or rcx, rsi
    rcx = t31;

    // 0x140e122fa: xor r12, r14
    r12 = t32;

    // 0x140e122fd: imul r12, r9
    r12 = t33;

    // 0x140e12301: xor r12, rdx
    r12 = t34;

    // 0x140e1230e: xor rdi, r12
    rdi = t35;

    // 0x140e12315: mov r14, qword ptr [rbp - 0x48]
    r14 = v2829;

    // 0x140e12329: sub rsi, rax
    rsi = v4605;

    // 0x140e12334: imul rsi, r8
    rsi = v4607;

    // 0x140e1233b: or rdi, rcx
    rdi = t36;

    // 0x140e12348: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3524;

    // 0x140e12361: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3584;

    // 0x140e1237a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3644;

    // 0x140e123b0: sete r9b
    r9 = t37;

    // 0x140e123be: mov r8, r13
    r8 = v4313;

    // 0x140e123c1: xor r8, rdi
    r8 = t38;

    // 0x140e123c4: imul r8, rdi
    r8 = t39;

    // 0x140e123c8: mov rcx, r8
    rcx = v4740;

    // 0x140e123cb: shr rcx, 0x3c
    rcx = t40;

    // 0x140e123cf: mov r10, r8
    r10 = v4740;

    // 0x140e123d2: shr r10, 0x20
    r10 = t41;

    // 0x140e123d6: shr r10, cl
    r10 = t42;

    // 0x140e123e7: and r9d, r14d
    r9 = t43;

    // 0x140e123ee: xor r10, r8
    r10 = t44;

    // 0x140e123f1: imul r10, rdi
    r10 = t45;

    // 0x140e123f5: xor r10, rdx
    r10 = t46;

    // 0x140e123ff: add rsi, rax
    rsi = v4628;

    // 0x140e12402: mov rax, r10
    rax = v4803;

    // 0x140e12405: sub rax, rsi
    rax = t47;

    // 0x140e12412: add r14, rax
    r14 = t48;

    // 0x140e12415: imul r14, r9
    r14 = t49;

    // 0x140e12419: add r14, rsi
    r14 = t50;

    // 0x140e12426: mov rdi, r11
    rdi = v4771;

    // 0x140e12429: xor rdi, rax
    rdi = v4861;

    // 0x140e12430: mov rcx, rdi
    rcx = v4872;

    // 0x140e12437: mov rsi, rdi
    rsi = v4872;

    // 0x140e1244b: mov r9, r11
    r9 = v4771;

    // 0x140e1244e: xor r9, r8
    r9 = v4901;

    // 0x140e12455: mov rcx, r9
    rcx = v4912;

    // 0x140e1245c: mov r10, r9
    r10 = v4912;

    // 0x140e1248e: mov r8, r11
    r8 = v4771;

    // 0x140e12491: xor r8, rdi
    r8 = v4979;

    // 0x140e12498: mov rcx, r8
    rcx = v4990;

    // 0x140e1249f: mov r9, r8
    r9 = v4990;

    // 0x140e124c0: mov rdi, rcx
    rdi = v5039;

    // 0x140e124cd: mov r12, rbx
    r12 = v2796;

    // 0x140e124d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2942;

    // 0x140e124e0: sub rbx, r14
    rbx = t51;

    // 0x140e124e7: imul rbx, r15
    rbx = v5076;

    // 0x140e12504: mov r8, r11
    r8 = v4771;

    // 0x140e1250e: xor r8, rdi
    r8 = v5117;

    // 0x140e12515: mov rcx, r8
    rcx = v5139;

    // 0x140e1251c: mov r9, r8
    r9 = v5139;

    // 0x140e12551: mov rdx, rcx
    rdx = v5212;

    // 0x140e12562: mov rdi, r11
    rdi = v4771;

    // 0x140e12565: xor rdi, rax
    rdi = v5232;

    // 0x140e1256c: mov rcx, rdi
    rcx = v5243;

    // 0x140e12573: mov r8, rdi
    r8 = v5243;

    // 0x140e1258e: mov rax, r8
    rax = v5283;

    // 0x140e12591: sub rax, r14
    rax = t52;

    // 0x140e12594: sub rax, rbx
    rax = t53;

    // 0x140e125a1: add rsi, rax
    rsi = t54;

    // 0x140e125ae: mov r8, r13
    r8 = v4313;

    // 0x140e125b1: xor r8, rdi
    r8 = t55;

    // 0x140e125b4: imul r8, rdi
    r8 = t56;

    // 0x140e125b8: mov rcx, r8
    rcx = v5340;

    // 0x140e125bb: shr rcx, 0x3c
    rcx = t57;

    // 0x140e125bf: mov rax, r8
    rax = v5340;

    // 0x140e125c2: shr rax, 0x20
    rax = t58;

    // 0x140e125c6: shr rax, cl
    rax = t59;

    // 0x140e125d3: mov r10, r13
    r10 = v4313;

    // 0x140e125d6: xor r10, r9
    r10 = t60;

    // 0x140e125d9: imul r10, r9
    r10 = t61;

    // 0x140e125dd: mov rcx, r10
    rcx = v5380;

    // 0x140e125e0: shr rcx, 0x3c
    rcx = t62;

    // 0x140e125e4: mov r11, r10
    r11 = v5380;

    // 0x140e125e7: shr r11, 0x20
    r11 = t63;

    // 0x140e125eb: shr r11, cl
    r11 = t64;

    // 0x140e125ee: xor rax, r8
    rax = t65;

    // 0x140e125f1: imul rax, rdi
    rax = t66;

    // 0x140e125f5: xor r11, r10
    r11 = t67;

    // 0x140e125f8: imul r11, r9
    r11 = t68;

    // 0x140e125fc: xor r11, rax
    r11 = t69;

    // 0x140e12609: xor rdi, r11
    rdi = t70;

    // 0x140e12616: mov r9, r13
    r9 = v4313;

    // 0x140e12619: xor r9, r8
    r9 = t71;

    // 0x140e1261c: imul r9, r8
    r9 = t72;

    // 0x140e12620: mov rcx, r9
    rcx = v5458;

    // 0x140e12623: shr rcx, 0x3c
    rcx = t73;

    // 0x140e12627: mov r10, r9
    r10 = v5458;

    // 0x140e1262a: shr r10, 0x20
    r10 = t74;

    // 0x140e1262e: shr r10, cl
    r10 = t75;

    // 0x140e12631: xor r10, r9
    r10 = t76;

    // 0x140e12634: imul r10, r8
    r10 = t77;

    // 0x140e12638: xor r10, rax
    r10 = t78;

    // 0x140e12645: xor r8, r10
    r8 = t79;

    // 0x140e12652: mov r10, r13
    r10 = v4313;

    // 0x140e12655: xor r10, r9
    r10 = t80;

    // 0x140e12658: imul r10, r9
    r10 = t81;

    // 0x140e1265c: mov rcx, r10
    rcx = v5525;

    // 0x140e1265f: shr rcx, 0x3c
    rcx = t82;

    // 0x140e12663: mov r11, r10
    r11 = v5525;

    // 0x140e12666: shr r11, 0x20
    r11 = t83;

    // 0x140e1266a: shr r11, cl
    r11 = t84;

    // 0x140e1266d: or r8, rdi
    r8 = t85;

    // 0x140e12670: xor r11, r10
    r11 = t86;

    // 0x140e12673: imul r11, r9
    r11 = t87;

    // 0x140e12677: xor r11, rax
    r11 = t88;

    // 0x140e12684: xor rcx, r11
    rcx = t89;

    // 0x140e1268e: mov r10, qword ptr [rbp - 0x50]
    r10 = v3042;

    // 0x140e12695: lea r11, [rbx + rsi]
    r11 = v5086;

    // 0x140e12699: add r11, r14
    r11 = t90;

    // 0x140e126a6: sub rdi, r11
    rdi = t91;

    // 0x140e126b1: imul rdi, rdx
    rdi = v5615;

    // 0x140e126b5: or rcx, r8
    rcx = t92;

    // 0x140e126bd: sete dl
    rdx = t93;

    // 0x140e126c0: and edx, r10d
    rdx = t94;

    // 0x140e126cd: xor r13, r8
    r13 = t95;

    // 0x140e126d0: imul r13, r8
    r13 = t96;

    // 0x140e126d4: mov rcx, r13
    rcx = v5668;

    // 0x140e126d7: shr rcx, 0x3c
    rcx = t97;

    // 0x140e126db: mov r10, r13
    r10 = v5668;

    // 0x140e126de: shr r10, 0x20
    r10 = t98;

    // 0x140e126e2: shr r10, cl
    r10 = t99;

    // 0x140e126e5: xor r10, r13
    r10 = t100;

    // 0x140e126e8: imul r10, r8
    r10 = t101;

    // 0x140e126ec: xor r10, rax
    r10 = t102;

    // 0x140e126ef: sub r10, r14
    r10 = t103;

    // 0x140e126f2: sub r10, rbx
    r10 = t104;

    // 0x140e126f5: sub r10, rsi
    r10 = v5723;

    // 0x140e126f8: sub r10, rdi
    r10 = t105;

    // 0x140e12705: add rax, r10
    rax = t106;

    // 0x140e12708: add r11, qword ptr [rbp - 0x78]
    r11 = t107;

    // 0x140e1270c: add r11, rdi
    r11 = t108;

    // 0x140e1270f: imul rax, rdx
    rax = t109;

    // 0x140e12713: mov r10, rdx
    r10 = v5652;

    // 0x140e12724: add r11, rcx
    r11 = t110;

    // 0x140e12727: add r11, rax
    r11 = t111;

    // 0x140e12773: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3139;

    // 0x140e12777: imul rdx, rcx
    rdx = t112;

    // 0x140e1277b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3230;

    // 0x140e12782: sub rcx, rdi
    rcx = t113;

    // 0x140e12785: mov r8, qword ptr [rbp - 0x68]
    r8 = v4353;

    // 0x140e1278d: mov r9, qword ptr [rbp - 0x98]
    r9 = v3256;

    // 0x140e12794: xor rbx, r9
    rbx = t114;

    // 0x140e127a1: imul rsi, rbx
    rsi = t115;

    // 0x140e127a5: add rdi, r8
    rdi = v5876;

    // 0x140e127a8: sub rbx, rdi
    rbx = t116;

    // 0x140e127ab: imul rbx, qword ptr [rbp - 0x20]
    rbx = v5915;

    // 0x140e127b0: add r8, rbx
    r8 = v5923;

    // 0x140e127b3: sub rcx, r8
    rcx = t117;

    // 0x140e127b6: sub rsi, rdi
    rsi = t118;

    // 0x140e127b9: sub rsi, rbx
    rsi = t119;

    // 0x140e127bc: sub rdx, rdi
    rdx = t120;

    // 0x140e127bf: sub rdx, rbx
    rdx = t121;

    // 0x140e127c2: xor rax, r9
    rax = t122;

    // 0x140e127c5: sub rax, rdi
    rax = t123;

    // 0x140e127c8: sub rax, rbx
    rax = t124;

    // 0x140e127cb: add rbx, rdi
    rbx = t125;

    // 0x140e127ce: imul rsi, qword ptr [rbp - 0x40]
    rsi = t126;

    // 0x140e127d3: sub rdx, rsi
    rdx = t127;

    // 0x140e127d6: sub rax, rsi
    rax = t128;

    // 0x140e127d9: sub rcx, rsi
    rcx = t129;

    // 0x140e127dc: add rbx, rsi
    rbx = t130;

    // 0x140e127df: or r15, qword ptr [rbp - 0x48]
    r15 = v5084;

    // 0x140e127e7: imul rdx, r15
    rdx = v6010;

    // 0x140e127eb: sub rax, rdx
    rax = t131;

    // 0x140e127ee: sub rcx, rdx
    rcx = t132;

    // 0x140e127f1: add rbx, rdx
    rbx = t133;

    // 0x140e127f4: imul rax, qword ptr [rbp - 0x18]
    rax = v6064;

    // 0x140e127f9: sub rcx, rax
    rcx = t134;

    // 0x140e127fc: add rbx, rax
    rbx = t135;

    // 0x140e127ff: imul rcx, r10
    rcx = t136;

    // 0x140e12803: add rbx, rcx
    rbx = t137;

    // 0x140e1280b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3204;

    // 0x140e1280f: mov r11, rcx
    r11 = v6122;

    // 0x140e12815: mov r9, rcx
    r9 = v6122;

    // 0x140e12818: mov rdi, rcx
    rdi = v6122;

    // 0x140e12829: mov rdx, rcx
    rdx = v6151;

    // 0x140e12837: mov rax, r10
    rax = v6164;

    // 0x140e1284c: add rax, rsi
    rax = v6177;

    // 0x140e1284f: mov r15, rax
    r15 = v6192;

    // 0x140e12852: add rax, rdx
    rax = v6157;

    // 0x140e1289d: mov r8, rsi
    r8 = v6219;

    // 0x140e128a8: mov rax, rdi
    rax = v6135;

    // 0x140e12970: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3862;

    // 0x140e129ac: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3152;

    // 0x140e129b0: sub rax, rdx
    rax = t138;

    // 0x140e129b3: imul rax, qword ptr [rbp - 0x20]
    rax = v6707;

    // 0x140e129b8: sub rcx, rdx
    rcx = t139;

    // 0x140e129bb: sub rcx, rax
    rcx = t140;

    // 0x140e129be: mov r14, qword ptr [rbp - 0x40]
    r14 = v4774;

    // 0x140e129c2: imul rcx, r14
    rcx = t141;

    // 0x140e129c6: add rcx, rax
    rcx = t142;

    // 0x140e129d3: imul rax, rdx
    rax = t143;

    // 0x140e129d7: add rdx, rcx
    rdx = t144;

    // 0x140e129da: sub rax, rcx
    rax = t145;

    // 0x140e129dd: mov r10, qword ptr [rbp - 0x28]
    r10 = v6042;

    // 0x140e129e1: imul rax, r10
    rax = v6763;

    // 0x140e129e5: add rdx, rax
    rdx = t146;

    // 0x140e129e8: add rax, rcx
    rax = t147;

    // 0x140e129eb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5652;

    // 0x140e129ef: or rsi, qword ptr [rbp - 0x18]
    rsi = t148;

    // 0x140e129f3: neg rax
    rax = t149;

    // 0x140e129f6: imul rax, rsi
    rax = t150;

    // 0x140e129fa: add rax, rdx
    rax = t151;

    // 0x140e12a0e: mov r13, qword ptr [rbp - 0x110]
    r13 = v2794;

    // 0x140e12a18: mov r8, qword ptr [rbp - 0x118]
    r8 = v2792;

    // 0x140e12a2f: mov cl, byte ptr [rbp - 0x10]
    rcx = t152;

    // 0x140e12a36: or cl, r12b
    rcx = t153;

    // 0x140e12a3f: or rcx, r14
    rcx = v6735;

    // 0x140e12a42: imul rcx, r8
    rcx = t154;

    // 0x140e12a46: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4714;

    // 0x140e12a50: sub r11, rcx
    r11 = t155;

    // 0x140e12a53: add r11, rdx
    r11 = t156;

    // 0x140e12a67: imul r11, r10
    r11 = v6910;

    // 0x140e12a6b: mov rdi, r8
    rdi = v6853;

    // 0x140e12a6e: sub rdi, rcx
    rdi = t157;

    // 0x140e12a71: sub rdi, r11
    rdi = t158;

    // 0x140e12a74: add rcx, rdx
    rcx = t159;

    // 0x140e12a77: add rcx, r11
    rcx = t160;

    // 0x140e12a7a: imul rdi, rsi
    rdi = t161;

    // 0x140e12a7e: add rcx, rdi
    rcx = t162;

    // 0x140e12a81: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3165;

    // 0x140e12a85: sub rdx, r9
    rdx = v6989;

    // 0x140e12a8f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5188;

    // 0x140e12aa7: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3920;

    // 0x140e12ab6: mov r15, qword ptr [rbp - 0x108]
    r15 = v2673;

    // 0x140e12abd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5800;

    // 0x140e12ad0: setne al
    rax = t163;

    // 0x140e12ad3: or al, r8b
    rax = t163;

    // 0x140e12ad6: and al, r12b
    rax = t164;

    // 0x140e12adc: or rcx, rsi
    rcx = v6795;

    // 0x140e12adf: mov r11, rsi
    r11 = v6795;

    // 0x140e12ae6: imul rdx, rcx
    rdx = t165;

    // 0x140e12aea: add rdx, r9
    rdx = v7120;

    // 0x140e12af1: mov rax, qword ptr [rbp - 0x128]
    rax = v3178;

    // 0x140e12af8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4699;

    // 0x140e12aff: sub rax, rsi
    rax = v7143;

    // 0x140e12b02: imul rax, rcx
    rax = t166;

    // 0x140e12b06: add rax, rsi
    rax = v7155;

    // 0x140e12b10: mov rdx, r15
    rdx = v7034;

    // 0x140e12b13: mov rax, r14
    rax = v6735;

    // 0x140e12b16: imul rax, r13
    rax = t167;

    // 0x140e12b24: imul rsi, rax
    rsi = t168;

    // 0x140e12b32: imul rdi, rax
    rdi = t169;

    // 0x140e12b36: add rsi, r13
    rsi = t170;

    // 0x140e12b39: mov rax, qword ptr [rbp - 0x138]
    rax = v2975;

    // 0x140e12b40: add rax, rdi
    rax = t171;

    // 0x140e12b43: imul rax, r10
    rax = v7208;

    // 0x140e12b47: add rsi, rax
    rsi = t172;

    // 0x140e12b4a: sub rdi, rax
    rdi = t173;

    // 0x140e12b4d: imul rdi, r11
    rdi = t174;

    // 0x140e12b51: add rdi, rsi
    rdi = t175;

    // 0x140e12b5b: mov rax, qword ptr [rbp - 0x70]
    rax = v3204;

    // 0x140e12b5f: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3217;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    rsi = t176;

    // 0x140e12b6c: sub rax, rsi
    rax = t177;

    // 0x140e12b6f: imul rax, rcx
    rax = t178;

    // 0x140e12b73: add rax, rsi
    rax = t179;

    // 0x140e12b8b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3282;

    // 0x140e12b92: mov r13, qword ptr [rbp - 0x10]
    r13 = v6920;

    // 0x140e12b96: sub r13, rsi
    r13 = t180;

    // 0x140e12b99: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4615;

    // 0x140e12b9d: imul r13, rdi
    r13 = v7309;

    // 0x140e12ba5: lea r8, [rsi + r13]
    r8 = t181;

    // 0x140e12ba9: sub rax, r8
    rax = t182;

    // 0x140e12bb6: add r13, rax
    r13 = t183;

    // 0x140e12bc7: add rsi, qword ptr [rbp - 0xe8]
    rsi = t184;

    // 0x140e12be7: add r11, r9
    r11 = v7378;

    // 0x140e12bea: imul r11, rdi
    r11 = v7380;

    // 0x140e12bee: imul r13, r14
    r13 = t185;

    // 0x140e12bf2: imul rsi, r14
    rsi = t186;

    // 0x140e12c0c: imul rax, r14
    rax = t187;

    // 0x140e12c14: mov r15, r14
    r15 = v6735;

    // 0x140e12c17: mov rax, rbx
    rax = v7261;

    // 0x140e12c1a: imul r15, rbx
    r15 = t188;

    // 0x140e12c28: imul rbx, r15
    rbx = t189;

    // 0x140e12c36: imul r14, r15
    r14 = t190;

    // 0x140e12c3a: add rbx, rax
    rbx = t191;

    // 0x140e12c3d: mov rdi, r14
    rdi = v7457;

    // 0x140e12c40: sub rdi, rax
    rdi = t192;

    // 0x140e12c43: add rdi, qword ptr [rbp - 0xd0]
    rdi = v7471;

    // 0x140e12c4a: mov r15, qword ptr [rbp - 0x28]
    r15 = v6042;

    // 0x140e12c4e: imul rdi, r15
    rdi = v7479;

    // 0x140e12c52: add rbx, rdi
    rbx = t193;

    // 0x140e12c55: sub r14, rdi
    r14 = t194;

    // 0x140e12c58: imul r14, qword ptr [rbp - 0x60]
    r14 = t195;

    // 0x140e12c5d: add r14, rbx
    r14 = t196;

    // 0x140e12c6a: mov r10, qword ptr [rbp - 0x140]
    r10 = v3243;

    // 0x140e12c71: mov rax, qword ptr [rbp - 0xf8]
    rax = v4667;

    // 0x140e12c78: sub rax, r10
    rax = t197;

    // 0x140e12c7b: imul rax, r15
    rax = v7538;

    // 0x140e12c7f: sub rdi, r10
    rdi = t197;

    // 0x140e12c82: sub rdi, rax
    rdi = t198;

    // 0x140e12c85: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5623;

    // 0x140e12c89: imul rdi, rbx
    rdi = v7558;

    // 0x140e12c8d: add rdi, rax
    rdi = t199;

    // 0x140e12c90: add r10, rdi
    r10 = t200;

    // 0x140e12c93: neg rdi
    rdi = t201;

    // 0x140e12c96: mov r14, qword ptr [rbp - 0x38]
    r14 = v5652;

    // 0x140e12c9a: imul rdi, r14
    rdi = t202;

    // 0x140e12c9e: add rdi, r10
    rdi = t203;

    // 0x140e12ca8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3256;

    // 0x140e12caf: mov rax, qword ptr [rbp - 0x100]
    rax = v4650;

    // 0x140e12cb6: sub rdi, rax
    rdi = v7621;

    // 0x140e12cb9: imul rdi, rcx
    rdi = t204;

    // 0x140e12cbd: add rdi, rax
    rdi = v7633;

    // 0x140e12cc7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3269;

    // 0x140e12cce: mov rax, qword ptr [rbp - 0x58]
    rax = v4684;

    // 0x140e12cd2: sub rdi, rax
    rdi = v7656;

    // 0x140e12cd5: imul rdi, rcx
    rdi = t205;

    // 0x140e12cd9: add rdi, rax
    rdi = v7668;

    // 0x140e12ce3: mov r12, rdx
    r12 = v7178;

    // 0x140e12ce6: add r8, r13
    r8 = t206;

    // 0x140e12ce9: add r13, qword ptr [rbp - 0x10]
    r13 = t207;

    // 0x140e12cf7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3282;

    // 0x140e12cfe: imul rcx, rax
    rcx = t208;

    // 0x140e12d02: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3230;

    // 0x140e12d09: sub rdx, r13
    rdx = t209;

    // 0x140e12d0c: sub rdx, rax
    rdx = t210;

    // 0x140e12d0f: sub rcx, r13
    rcx = t211;

    // 0x140e12d12: imul rcx, r15
    rcx = v7735;

    // 0x140e12d16: add r8, rcx
    r8 = t212;

    // 0x140e12d19: sub rdx, rcx
    rdx = t213;

    // 0x140e12d1c: add rcx, r13
    rcx = t214;

    // 0x140e12d1f: imul rdx, rbx
    rdx = v7755;

    // 0x140e12d23: add r8, rdx
    r8 = t215;

    // 0x140e12d26: add rcx, rdx
    rcx = t216;

    // 0x140e12d29: neg rcx
    rcx = t217;

    // 0x140e12d2c: imul rcx, r14
    rcx = t218;

    // 0x140e12d30: add rcx, r8
    rcx = t219;

    // 0x140e12d3b: mov rax, qword ptr [rbp - 0x30]
    rax = v7021;

    // 0x140e12d3f: sub rax, rsi
    rax = t220;

    // 0x140e12d4c: add rcx, rax
    rcx = t221;

    // 0x140e12d59: add rdx, rsi
    rdx = t222;

    // 0x140e12d5c: imul rcx, r15
    rcx = v7834;

    // 0x140e12d60: add rdx, rcx
    rdx = t223;

    // 0x140e12d7c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3126;

    // 0x140e12d80: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4177;

    // 0x140e12d8d: mov rsi, rcx
    rsi = v7888;

    // 0x140e12daa: imul rcx, r15
    rcx = v7908;

    // 0x140e12dcf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3191;

    // 0x140e12de6: add rcx, rax
    rcx = v7975;

    // 0x140e12e00: mov r8, qword ptr [rbp - 0x20]
    r8 = v7426;

    // 0x140e12e04: sub r9, r8
    r9 = t224;

    // 0x140e12e11: add rcx, r9
    rcx = t225;

    // 0x140e12e14: imul rcx, r15
    rcx = v8020;

    // 0x140e12e18: sub r9, rcx
    r9 = t226;

    // 0x140e12e25: add rdx, r9
    rdx = t227;

    // 0x140e12e28: imul rdx, rbx
    rdx = v8042;

    // 0x140e12e2c: sub r9, rdx
    r9 = t228;

    // 0x140e12e39: add rsi, r9
    rsi = t229;

    // 0x140e12e3c: imul rsi, r14
    rsi = t230;

    // 0x140e12e40: add rax, rdi
    rax = v7963;

    // 0x140e12e46: add rax, r8
    rax = t231;

    // 0x140e12e49: add rax, rcx
    rax = t232;

    // 0x140e12e4c: add rax, rdx
    rax = t233;

    // 0x140e12e4f: add rax, rsi
    rax = t234;

    // 0x140e12e5c: add rcx, rax
    rcx = t235;

    // 0x140e12e5f: add rcx, qword ptr [rbp - 0x50]
    rcx = t236;

    // 0x140e12e6a: pop rbp
    rbp = v2057;

    // 0x1404995b5: mov rsp, r12
    rsp = v7691;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6112;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6814;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6981;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7124;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7159;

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
    rax = v7280;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7513;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7602;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7637;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7672;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7803;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b972c: mov rax, rcx
    rax = v8168;

    // 0x1401b972f: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401b9739: mov r9, rcx
    r9 = v8168;

    // 0x1401b973c: imul r9, r8
    r9 = t237;

    // 0x1401b9740: mov r10, r9
    r10 = v8284;

    // 0x1401b9743: shr r10, 0x20
    r10 = t238;

    // 0x1401b9747: mov rcx, r9
    rcx = v8284;

    // 0x1401b974a: shr rcx, 0x3c
    rcx = t239;

    // 0x1401b974e: shr r10, cl
    r10 = t240;

    // 0x1401b9751: xor r10, r9
    r10 = t241;

    // 0x1401b9754: imul r10, r8
    r10 = t242;

    // 0x1401b9758: xor r10, rax
    r10 = t243;

    // 0x1401b975b: mov bl, byte ptr [rdx + 8]
    rbx = t244;

    // 0x1401b975e: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401b9771: imul rdx, r10
    rdx = t245;

    // 0x1401b977f: xor rcx, rax
    rcx = t246;

    // 0x1401b9782: xor rcx, rdx
    rcx = t247;

    // 0x1401b978f: imul rax, r10
    rax = t248;

    // 0x1401b979a: sub rdx, rax
    rdx = t249;

    // 0x1401b979d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x140462dab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a15e29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a15e3a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e11cd8: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e11d02: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x60c991efae870d29;

    // 0x140e11d15: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x60c991efae870d2a;

    // 0x140e11d25: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x140e11d5e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2829;

    // 0x140e11d6c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x4b048673b26d8ad7;

    // 0x140e11d73: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e11d84: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x4b048673b26d8ad8;

    // 0x140e11dbc: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x4a;
    *(uint8_t*)0x7fff001fecfe = 0xd2;
    *(uint8_t*)0x7fff001fecfd = 0x7e;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x93;
    *(uint8_t*)0x7fff001fecfa = 0xbc;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v2975;

    // 0x140e11dd0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2942;

    // 0x140e11de1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x2b652fa4e5f3c7ea;

    // 0x140e11e36: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xe8;
    *(uint8_t*)0x7fff001fedbd = 0x96;
    *(uint8_t*)0x7fff001fedbc = 0xfa;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0xc6;
    *(uint8_t*)0x7fff001fedb9 = 0x44;
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x140e11e3f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t334;
    *(uint8_t*)0x7fff001fee0e = t335;
    *(uint8_t*)0x7fff001fee0d = t336;
    *(uint8_t*)0x7fff001fee0c = t337;
    *(uint8_t*)0x7fff001fee0b = t338;
    *(uint8_t*)0x7fff001fee0a = t339;
    *(uint8_t*)0x7fff001fee09 = t340;
    *(uint64_t*)0x7fff001fee08 = v3139;

    // 0x140e11e48: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t341;
    *(uint8_t*)0x7fff001fedd6 = t342;
    *(uint8_t*)0x7fff001fedd5 = t343;
    *(uint8_t*)0x7fff001fedd4 = t344;
    *(uint8_t*)0x7fff001fedd3 = t345;
    *(uint8_t*)0x7fff001fedd2 = t346;
    *(uint8_t*)0x7fff001fedd1 = t347;
    *(uint64_t*)0x7fff001fedd0 = v3152;

    // 0x140e11e51: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t348;
    *(uint8_t*)0x7fff001fee06 = t349;
    *(uint8_t*)0x7fff001fee05 = t350;
    *(uint8_t*)0x7fff001fee04 = t351;
    *(uint8_t*)0x7fff001fee03 = t352;
    *(uint8_t*)0x7fff001fee02 = t353;
    *(uint8_t*)0x7fff001fee01 = t354;
    *(uint64_t*)0x7fff001fee00 = v3165;

    // 0x140e11e5d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t355;
    *(uint8_t*)0x7fff001fed0e = t356;
    *(uint8_t*)0x7fff001fed0d = t357;
    *(uint8_t*)0x7fff001fed0c = t358;
    *(uint8_t*)0x7fff001fed0b = t359;
    *(uint8_t*)0x7fff001fed0a = t360;
    *(uint8_t*)0x7fff001fed09 = t361;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x140e11e6c: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3191;

    // 0x140e11e7b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3204;

    // 0x140e11e87: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t362;
    *(uint8_t*)0x7fff001fed06 = t363;
    *(uint8_t*)0x7fff001fed05 = t364;
    *(uint8_t*)0x7fff001fed04 = t365;
    *(uint8_t*)0x7fff001fed03 = t366;
    *(uint8_t*)0x7fff001fed02 = t367;
    *(uint8_t*)0x7fff001fed01 = t368;
    *(uint64_t*)0x7fff001fed00 = v3217;

    // 0x140e11e96: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v3230;

    // 0x140e11ea5: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t376;
    *(uint8_t*)0x7fff001fecf6 = t377;
    *(uint8_t*)0x7fff001fecf5 = t378;
    *(uint8_t*)0x7fff001fecf4 = t379;
    *(uint8_t*)0x7fff001fecf3 = t380;
    *(uint8_t*)0x7fff001fecf2 = t381;
    *(uint8_t*)0x7fff001fecf1 = t382;
    *(uint64_t*)0x7fff001fecf0 = v3243;

    // 0x140e11eb4: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t383;
    *(uint8_t*)0x7fff001fed9e = t384;
    *(uint8_t*)0x7fff001fed9d = t385;
    *(uint8_t*)0x7fff001fed9c = t386;
    *(uint8_t*)0x7fff001fed9b = t387;
    *(uint8_t*)0x7fff001fed9a = t388;
    *(uint8_t*)0x7fff001fed99 = t389;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x140e11ec3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t390;
    *(uint8_t*)0x7fff001fecee = t391;
    *(uint8_t*)0x7fff001feced = t392;
    *(uint8_t*)0x7fff001fecec = t393;
    *(uint8_t*)0x7fff001feceb = t394;
    *(uint8_t*)0x7fff001fecea = t395;
    *(uint8_t*)0x7fff001fece9 = t396;
    *(uint64_t*)0x7fff001fece8 = v3269;

    // 0x140e11ed2: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t397;
    *(uint8_t*)0x7fff001fed96 = t398;
    *(uint8_t*)0x7fff001fed95 = t399;
    *(uint8_t*)0x7fff001fed94 = t400;
    *(uint8_t*)0x7fff001fed93 = t401;
    *(uint8_t*)0x7fff001fed92 = t402;
    *(uint8_t*)0x7fff001fed91 = t403;
    *(uint64_t*)0x7fff001fed90 = v3282;

    // 0x140e11f38: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x140e11f4d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x140e11f9c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3524;

    // 0x140e11fca: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3584;

    // 0x140e11ff8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3644;

    // 0x140e12039: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140e120ab: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0x3f;
    *(uint8_t*)0x7fff001fed54 = 0xae;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xfb;
    *(uint8_t*)0x7fff001fed51 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v3862;

    // 0x140e120d9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x96;
    *(uint8_t*)0x7fff001fed46 = 0x34;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x46;
    *(uint8_t*)0x7fff001fed42 = 0x96;
    *(uint8_t*)0x7fff001fed41 = 0x9d;
    *(uint64_t*)0x7fff001fed40 = v3920;

    // 0x140e121b6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xed;
    *(uint8_t*)0x7fff001fed16 = 0xb2;
    *(uint8_t*)0x7fff001fed15 = 0x1b;
    *(uint8_t*)0x7fff001fed14 = 0xda;
    *(uint8_t*)0x7fff001fed13 = 0x3c;
    *(uint8_t*)0x7fff001fed12 = 0x3d;
    *(uint8_t*)0x7fff001fed11 = 0x15;
    *(uint64_t*)0x7fff001fed10 = v4177;

    // 0x140e12200: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x97;
    *(uint64_t*)0x7fff001ff008 = v3426;

    // 0x140e1221a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfc23d77b11f5f2b2;

    // 0x140e1224f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4353;

    // 0x140e12330: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4615;

    // 0x140e12350: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4650;

    // 0x140e12369: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4667;

    // 0x140e12382: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4684;

    // 0x140e12394: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4699;

    // 0x140e123a9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4714;

    // 0x140e123e7: and r9d, r14d
    *(bytes<0>*)<sym> = t404;

    // 0x140e123ea: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t405;
    *(uint8_t*)0x7fff001fedf6 = t406;
    *(uint8_t*)0x7fff001fedf5 = t407;
    *(uint8_t*)0x7fff001fedf4 = t408;
    *(uint8_t*)0x7fff001fedf3 = t409;
    *(uint8_t*)0x7fff001fedf2 = t410;
    *(uint8_t*)0x7fff001fedf1 = t411;
    *(uint64_t*)0x7fff001fedf0 = v4774;

    // 0x140e123f8: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t412;
    *(uint8_t*)0x7fff001fed4e = t413;
    *(uint8_t*)0x7fff001fed4d = t414;
    *(uint8_t*)0x7fff001fed4c = t415;
    *(uint8_t*)0x7fff001fed4b = t416;
    *(uint8_t*)0x7fff001fed4a = t417;
    *(uint8_t*)0x7fff001fed49 = t418;
    *(uint64_t*)0x7fff001fed48 = v4803;

    // 0x140e124c8: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xcc;

    // 0x140e124ee: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0xbd;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v5090;

    // 0x140e12507: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4771;

    // 0x140e1253d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x65;
    *(uint8_t*)0x7fff001fed86 = 0x8;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xa0;
    *(uint8_t*)0x7fff001fed81 = 0xb4;
    *(uint64_t*)0x7fff001fed80 = v5188;

    // 0x140e12554: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5212;

    // 0x140e12587: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xe1;
    *(uint8_t*)0x7fff001fed5e = 0xd4;
    *(uint8_t*)0x7fff001fed5d = 0x49;
    *(uint8_t*)0x7fff001fed5c = 0x84;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v5283;

    // 0x140e126ad: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5623;

    // 0x140e126c0: and edx, r10d
    *(bytes<0>*)<sym> = t419;

    // 0x140e12716: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t420;
    *(uint8_t*)0x7fff001fedfe = t421;
    *(uint8_t*)0x7fff001fedfd = t422;
    *(uint8_t*)0x7fff001fedfc = t423;
    *(uint8_t*)0x7fff001fedfb = t424;
    *(uint8_t*)0x7fff001fedfa = t425;
    *(uint8_t*)0x7fff001fedf9 = t426;
    *(uint64_t*)0x7fff001fedf8 = v5652;

    // 0x140e1272a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t427;
    *(uint8_t*)0x7fff001fede6 = t428;
    *(uint8_t*)0x7fff001fede5 = t429;
    *(uint8_t*)0x7fff001fede4 = t430;
    *(uint8_t*)0x7fff001fede3 = t431;
    *(uint8_t*)0x7fff001fede2 = t432;
    *(uint8_t*)0x7fff001fede1 = t433;
    *(uint64_t*)0x7fff001fede0 = v5800;

    // 0x140e12738: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0x7b;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0x38;
    *(uint8_t*)0x7fff001fedab = 0x65;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0xa2;
    *(uint64_t*)0x7fff001feda8 = v5063;

    // 0x140e127e3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6042;

    // 0x140e12845: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6177;

    // 0x140e1288c: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140e12897: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e128c7: cmp qword ptr [rbp - 0xa8], r15
    *(bytes<0>*)<sym> = v6177;

    // 0x140e128f3: cmp rsi, r15
    *(bytes<0>*)<sym> = v6219;

    // 0x140e1291d: cmp r14d, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = 0x32efe44c;

    // 0x140e1294e: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e12963: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x58512d7;

    // 0x140e12a63: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6920;

    // 0x140e12ab2: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7021;

    // 0x140e12ac1: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v7036;

    // 0x140e12ac4: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v6112;

    // 0x140e12ac8: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
    *(uint64_t*)0x7fff001fee70 = v6814;

    // 0x140e12acc: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t455;
    *(uint8_t*)0x7fff001fee8e = t456;
    *(uint8_t*)0x7fff001fee8d = t457;
    *(uint8_t*)0x7fff001fee8c = t458;
    *(uint8_t*)0x7fff001fee8b = t459;
    *(uint8_t*)0x7fff001fee8a = t460;
    *(uint8_t*)0x7fff001fee89 = t461;
    *(uint64_t*)0x7fff001fee88 = v6981;

    // 0x140e12ae2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v6795;

    // 0x140e12aed: mov qword ptr [r15 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t469;
    *(uint8_t*)0x7fff001fee96 = t470;
    *(uint8_t*)0x7fff001fee95 = t471;
    *(uint8_t*)0x7fff001fee94 = t472;
    *(uint8_t*)0x7fff001fee93 = t473;
    *(uint8_t*)0x7fff001fee92 = t474;
    *(uint8_t*)0x7fff001fee91 = t475;
    *(uint64_t*)0x7fff001fee90 = v7124;

    // 0x140e12b09: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t476;
    *(uint8_t*)0x7fff001feece = t477;
    *(uint8_t*)0x7fff001feecd = t478;
    *(uint8_t*)0x7fff001feecc = t479;
    *(uint8_t*)0x7fff001feecb = t480;
    *(uint8_t*)0x7fff001feeca = t481;
    *(uint8_t*)0x7fff001feec9 = t482;
    *(uint64_t*)0x7fff001feec8 = v7159;

    // 0x140e12b54: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t483;
    *(uint8_t*)0x7fff001feeee = t484;
    *(uint8_t*)0x7fff001feeed = t485;
    *(uint8_t*)0x7fff001feeec = t486;
    *(uint8_t*)0x7fff001feeeb = t487;
    *(uint8_t*)0x7fff001feeea = t488;
    *(uint8_t*)0x7fff001feee9 = t489;
    *(uint64_t*)0x7fff001feee8 = v7240;

    // 0x140e12b66: imul esi, ebx, 0xb44b50ef
    *(bytes<0>*)<sym> = t490;

    // 0x140e12b76: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t491;
    *(uint8_t*)0x7fff001fef36 = t492;
    *(uint8_t*)0x7fff001fef35 = t493;
    *(uint8_t*)0x7fff001fef34 = t494;
    *(uint8_t*)0x7fff001fef33 = t495;
    *(uint8_t*)0x7fff001fef32 = t496;
    *(uint8_t*)0x7fff001fef31 = t497;
    *(uint64_t*)0x7fff001fef30 = v7280;

    // 0x140e12ba1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v7319;

    // 0x140e12c10: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v7426;

    // 0x140e12c60: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t512;
    *(uint8_t*)0x7fff001fef3e = t513;
    *(uint8_t*)0x7fff001fef3d = t514;
    *(uint8_t*)0x7fff001fef3c = t515;
    *(uint8_t*)0x7fff001fef3b = t516;
    *(uint8_t*)0x7fff001fef3a = t517;
    *(uint8_t*)0x7fff001fef39 = t518;
    *(uint64_t*)0x7fff001fef38 = v7513;

    // 0x140e12ca1: mov qword ptr [rdx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t519;
    *(uint8_t*)0x7fff001fef66 = t520;
    *(uint8_t*)0x7fff001fef65 = t521;
    *(uint8_t*)0x7fff001fef64 = t522;
    *(uint8_t*)0x7fff001fef63 = t523;
    *(uint8_t*)0x7fff001fef62 = t524;
    *(uint8_t*)0x7fff001fef61 = t525;
    *(uint64_t*)0x7fff001fef60 = v7602;

    // 0x140e12cc0: mov qword ptr [rdx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v7637;

    // 0x140e12cdc: mov qword ptr [rdx + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t533;
    *(uint8_t*)0x7fff001fef9e = t534;
    *(uint8_t*)0x7fff001fef9d = t535;
    *(uint8_t*)0x7fff001fef9c = t536;
    *(uint8_t*)0x7fff001fef9b = t537;
    *(uint8_t*)0x7fff001fef9a = t538;
    *(uint8_t*)0x7fff001fef99 = t539;
    *(uint64_t*)0x7fff001fef98 = v7672;

    // 0x140e12d33: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
    *(uint64_t*)0x7fff001fefb0 = v7803;

    // 0x140e12d63: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t547;
    *(uint8_t*)0x7fff001fefde = t548;
    *(uint8_t*)0x7fff001fefdd = t549;
    *(uint8_t*)0x7fff001fefdc = t550;
    *(uint8_t*)0x7fff001fefdb = t551;
    *(uint8_t*)0x7fff001fefda = t552;
    *(uint8_t*)0x7fff001fefd9 = t553;
    *(uint64_t*)0x7fff001fefd8 = v7856;

    // 0x140e12db1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xda;
    *(uint8_t*)0x7fff001fefe6 = 0xf3;
    *(uint8_t*)0x7fff001fefe5 = 0x45;
    *(uint8_t*)0x7fff001fefe4 = 0xea;
    *(uint8_t*)0x7fff001fefe3 = 0xb5;
    *(uint8_t*)0x7fff001fefe2 = 0x85;
    *(uint8_t*)0x7fff001fefe1 = 0x49;
    *(uint64_t*)0x7fff001fefe0 = v7930;

    // 0x140e12de9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7983;

    // 0x1404995b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x1404995bd;

    // 0x1404995c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1404995c9;

    // 0x1401b9726: push rsi
    *(uint8_t*)0x7fff001feff7 = t554;
    *(uint8_t*)0x7fff001feff6 = t555;
    *(uint8_t*)0x7fff001feff5 = t556;
    *(uint8_t*)0x7fff001feff4 = t557;
    *(uint8_t*)0x7fff001feff3 = t558;
    *(uint8_t*)0x7fff001feff2 = t559;
    *(uint8_t*)0x7fff001feff1 = t560;
    *(uint64_t*)0x7fff001feff0 = v8188;

    // 0x1401b9727: push rbx
    *(uint8_t*)0x7fff001fefef = t561;
    *(uint8_t*)0x7fff001fefee = t562;
    *(uint8_t*)0x7fff001fefed = t563;
    *(uint8_t*)0x7fff001fefec = t564;
    *(uint8_t*)0x7fff001fefeb = t565;
    *(uint8_t*)0x7fff001fefea = t566;
    *(uint8_t*)0x7fff001fefe9 = t567;
    *(uint64_t*)0x7fff001fefe8 = v8218;

    // 0x1401b979d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x97;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b979f;

    // 0x4f5e85eceef8e0e4: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t568;
    *(uint8_t*)0xbe94b542faa37719 = t568;

    // 0x4f5e85eceef8e0e6: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t569;
    *(uint8_t*)0xbe94b542faa37719 = t569;

    // 0x4f5e85eceef8e0e8: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t570;
    *(uint8_t*)0xbe94b542faa37719 = t570;

    // 0x4f5e85eceef8e0ea: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t571;
    *(uint8_t*)0xbe94b542faa37719 = t571;

    // 0x4f5e85eceef8e0ec: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t572;
    *(uint8_t*)0xbe94b542faa37719 = t572;

    // 0x4f5e85eceef8e0ee: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t573;
    *(uint8_t*)0xbe94b542faa37719 = t573;

    // 0x4f5e85eceef8e0f0: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t574;
    *(uint8_t*)0xbe94b542faa37719 = t574;

    // 0x4f5e85eceef8e0f2: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t575;
    *(uint8_t*)0xbe94b542faa37719 = t575;

    // 0x4f5e85eceef8e0f4: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t576;
    *(uint8_t*)0xbe94b542faa37719 = t576;

    // 0x4f5e85eceef8e0f6: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t577;
    *(uint8_t*)0xbe94b542faa37719 = t577;

    // 0x4f5e85eceef8e0f8: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t578;
    *(uint8_t*)0xbe94b542faa37719 = t578;

    // 0x4f5e85eceef8e0fa: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t579;
    *(uint8_t*)0xbe94b542faa37719 = t579;

    // 0x4f5e85eceef8e0fc: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t580;
    *(uint8_t*)0xbe94b542faa37719 = t580;

    // 0x4f5e85eceef8e0fe: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t581;
    *(uint8_t*)0xbe94b542faa37719 = t581;

    // 0x4f5e85eceef8e100: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t582;
    *(uint8_t*)0xbe94b542faa37719 = t582;

    // 0x4f5e85eceef8e102: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t583;
    *(uint8_t*)0xbe94b542faa37719 = t583;

    // 0x4f5e85eceef8e104: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t584;
    *(uint8_t*)0xbe94b542faa37719 = t584;

    // 0x4f5e85eceef8e106: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t585;
    *(uint8_t*)0xbe94b542faa37719 = t585;

    // 0x4f5e85eceef8e108: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t586;
    *(uint8_t*)0xbe94b542faa37719 = t586;

    // 0x4f5e85eceef8e10a: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t587;
    *(uint8_t*)0xbe94b542faa37719 = t587;

    // 0x4f5e85eceef8e10c: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t588;
    *(uint8_t*)0xbe94b542faa37719 = t588;

    // 0x4f5e85eceef8e10e: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t589;
    *(uint8_t*)0xbe94b542faa37719 = t589;

    // 0x4f5e85eceef8e110: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t590;
    *(uint8_t*)0xbe94b542faa37719 = t590;

    // 0x4f5e85eceef8e112: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t591;
    *(uint8_t*)0xbe94b542faa37719 = t591;

    // 0x4f5e85eceef8e114: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t592;
    *(uint8_t*)0xbe94b542faa37719 = t592;

    // 0x4f5e85eceef8e116: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t593;
    *(uint8_t*)0xbe94b542faa37719 = t593;

    // 0x4f5e85eceef8e118: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t594;
    *(uint8_t*)0xbe94b542faa37719 = t594;

    // 0x4f5e85eceef8e11a: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t595;
    *(uint8_t*)0xbe94b542faa37719 = t595;

    // 0x4f5e85eceef8e11c: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t596;
    *(uint8_t*)0xbe94b542faa37719 = t596;

    // 0x4f5e85eceef8e11e: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t597;
    *(uint8_t*)0xbe94b542faa37719 = t597;

    // 0x4f5e85eceef8e120: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t598;
    *(uint8_t*)0xbe94b542faa37719 = t598;

    // 0x4f5e85eceef8e122: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t599;
    *(uint8_t*)0xbe94b542faa37719 = t599;

    // 0x4f5e85eceef8e124: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t600;
    *(uint8_t*)0xbe94b542faa37719 = t600;

    // 0x4f5e85eceef8e126: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t601;
    *(uint8_t*)0xbe94b542faa37719 = t601;

    // 0x4f5e85eceef8e128: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t602;
    *(uint8_t*)0xbe94b542faa37719 = t602;

    // 0x4f5e85eceef8e12a: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t603;
    *(uint8_t*)0xbe94b542faa37719 = t603;

    // 0x4f5e85eceef8e12c: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t604;
    *(uint8_t*)0xbe94b542faa37719 = t604;

    // 0x4f5e85eceef8e12e: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t605;
    *(uint8_t*)0xbe94b542faa37719 = t605;

    // 0x4f5e85eceef8e130: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t606;
    *(uint8_t*)0xbe94b542faa37719 = t606;

    // 0x4f5e85eceef8e132: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t607;
    *(uint8_t*)0xbe94b542faa37719 = t607;

    // 0x4f5e85eceef8e134: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t608;
    *(uint8_t*)0xbe94b542faa37719 = t608;

    // 0x4f5e85eceef8e136: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t609;
    *(uint8_t*)0xbe94b542faa37719 = t609;

    // 0x4f5e85eceef8e138: add byte ptr [rax], al
    *(uint8_t*)0xbe94b542faa37719 = t610;
    *(uint8_t*)0xbe94b542faa37719 = t610;
```
