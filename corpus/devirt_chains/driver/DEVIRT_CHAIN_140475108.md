# Devirtualized pseudocode — chain driver_140475108

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475108` |
| seed | `0x95274185d80a0f14` |
| insns_emulated | `3974` |
| expected_insns | `1264` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 6459 |
| stmts after lifting | 2562 |
| constant-only writes before fold | 1472 |
| constant-only writes after fold  | 1472 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 893 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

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
    t1 = (v3118 - v3089)
    t2 = (v3130 + v3120)
    t3 = (v3222 + v3089)
    t4 = (v3224 + v3107)
    t5 = (v3253 - v3089)
    t6 = (v3504 - v3497)
    t7 = (v3514 + v3506)
    t8 = (v3524 - v3251)
    t9 = (v3497 + v3526)
   t10 = (v3542 + v3534)
   t11 = zext<?>(v3552)
   t12 = (v3516 * v3553)
   t13 = (v3544 + v3571)
   t14 = (v3585 + v3526)
   t15 = (v3600 + v3592)
   t16 = (v3629 * v3449)
   t17 = (v3120 - v3661)
   t18 = (v3676 + v3668)
   t19 = (v4596 - v4598)
   t20 = (v4600 + v4071)
   t21 = (v4608 - v3661)
   t22 = (v4616 - v4428)
   t23 = (v4632 + v4624)
   t24 = (v3661 + v4598)
   t25 = (v4702 + v4428)
   t26 = (v4710 + v4720)
   t27 = (v4993 - v4893)
   t28 = (v4995 + v4986)
   t29 = (v5011 + v5003)
   t30 = (v5162 - v4893)
   t31 = concat(extract<63:8>(v6425), (extract<7:0>(v3552) & 0x1))
   t32 = zext<?>(v6455)
   t33 = -(v6591)
   t34 = (v6579 - v6591)
   t35 = (v6647 + v6653)
   t36 = (v6639 - v6653)
   t37 = (v6631 - v6653)
   t38 = (v6695 * v6456)
   t39 = (v6687 + v6711)
   t40 = (v6723 - v6711)
   t41 = (v6767 - v6758)
   t42 = (v6769 + v6777)
   t43 = (v6785 - v6758)
   t44 = (v6787 - v6781)
   t45 = (v6795 + v6777)
   t46 = (v6769 - v6781)
   t47 = (v6828 - v6813)
   t48 = (v6836 + v6777)
   t49 = (v6781 + v6758)
   t50 = (v6803 - v6813)
   t51 = (v6852 + v6813)
   t52 = (v6893 * v6456)
   t53 = (v6901 - v6917)
   t54 = (v6909 + v6917)
   t55 = (v6950 + v6942)
   t56 = (v6651 | v6921)
   t57 = (v7207 * v7266)
   t58 = (v7233 + v7273)
   t59 = (v7317 * v7310)
   t60 = (v7323 + v7319)
   t61 = (v7325 * v3371)
   t62 = (v7348 * v7310)
   t63 = (v7354 + v7350)
   t64 = (v7356 * v3384)
   t65 = (v7370 + v3089)
   t66 = (v7425 - v7385)
   t67 = (v7427 + v7446)
   t68 = -(v7876)
   t69 = (v7878 - v7450)
   t70 = (v7886 + v7894)
   t71 = (v7920 - v7450)
   t72 = (v7922 - v7916)
   t73 = (v7930 + v7894)
   t74 = (v7450 + v7876)
   t75 = (v7904 - v7916)
   t76 = (v7946 + v7916)
   t77 = (v7978 * v8002)
   t78 = (v7986 - v8004)
   t79 = (v7994 + v8004)
   t80 = (v8024 + v8016)
   t81 = (v8186 * v8188)
   t82 = (v8196 * v8188)
   t83 = (v8188 * v8194)
   t84 = (v8198 + v8206)
   t85 = (v8178 + v8214)
   t86 = (v8258 + v8206)
   t87 = (v8272 + v8206)
   t88 = (v8294 - v8290)
   t89 = (v8302 + v8206)
   t90 = (v8280 - v8290)
   t91 = (v8334 + v8290)
   t92 = (v8364 * v8002)
   t93 = (v8372 - v8388)
   t94 = (v8380 + v8388)
   t95 = (v8408 + v8400)
   t96 = (v8535 * v8537)
   t97 = (v8601 * v8537)
   t98 = (v8562 + v8597)
   t99 = (v8607 - v8597)
  t100 = (v8623 * v8631)
  t101 = (v8633 + v8615)
  t102 = (v8656 - v8537)
  t103 = -(v8537)
  t104 = (v8668 + v8537)
  t105 = (v8674 - v8668)
  t106 = (v8658 - v8668)
  t107 = (v8682 + v8702)
  t108 = (v8692 - v8702)
  t109 = (v8684 - v8702)
  t110 = (v8746 * v8631)
  t111 = (v8738 + v8762)
  t112 = (v8754 - v8762)
  t113 = (v9229 * v9227)
  t114 = (v9235 >> 0x20)
  t115 = (v9244 >> 0x3c)
  t116 = (v9237 >> (zext<64>(extract<7:0>(v9246)) & 0x3f))
  t117 = (v9253 ^ v9231)
  t118 = (v9262 * v9227)
  t119 = (v9269 ^ v9223)
  t120 = (v9225 << 0x30)
  t121 = (v9280 | v9119)
  t122 = (v9294 * v9273)
  t123 = -(v9296)
  t124 = (v9312 * v9273)
  t125 = (v9318 ^ v9223)
  t126 = (v9320 ^ v9314)
  t127 = (v9334 * v9273)
  t128 = (v9340 - v9336)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v3232)
  t214 = extract<55:48>(v3232)
  t215 = extract<47:40>(v3232)
  t216 = extract<39:32>(v3232)
  t217 = extract<31:24>(v3232)
  t218 = extract<23:16>(v3232)
  t219 = extract<15:8>(v3232)
  t220 = extract<63:56>(v3089)
  t221 = extract<55:48>(v3089)
  t222 = extract<47:40>(v3089)
  t223 = extract<39:32>(v3089)
  t224 = extract<31:24>(v3089)
  t225 = extract<23:16>(v3089)
  t226 = extract<15:8>(v3089)
  t227 = extract<63:56>(v3343)
  t228 = extract<55:48>(v3343)
  t229 = extract<47:40>(v3343)
  t230 = extract<39:32>(v3343)
  t231 = extract<31:24>(v3343)
  t232 = extract<23:16>(v3343)
  t233 = extract<15:8>(v3343)
  t234 = extract<63:56>(v3356)
  t235 = extract<55:48>(v3356)
  t236 = extract<47:40>(v3356)
  t237 = extract<39:32>(v3356)
  t238 = extract<31:24>(v3356)
  t239 = extract<23:16>(v3356)
  t240 = extract<15:8>(v3356)
  t241 = extract<63:56>(v3371)
  t242 = extract<55:48>(v3371)
  t243 = extract<47:40>(v3371)
  t244 = extract<39:32>(v3371)
  t245 = extract<31:24>(v3371)
  t246 = extract<23:16>(v3371)
  t247 = extract<15:8>(v3371)
  t248 = extract<63:56>(v3384)
  t249 = extract<55:48>(v3384)
  t250 = extract<47:40>(v3384)
  t251 = extract<39:32>(v3384)
  t252 = extract<31:24>(v3384)
  t253 = extract<23:16>(v3384)
  t254 = extract<15:8>(v3384)
  t255 = extract<63:56>(v3423)
  t256 = extract<55:48>(v3423)
  t257 = extract<47:40>(v3423)
  t258 = extract<39:32>(v3423)
  t259 = extract<31:24>(v3423)
  t260 = extract<23:16>(v3423)
  t261 = extract<15:8>(v3423)
  t262 = extract<63:56>(v3436)
  t263 = extract<55:48>(v3436)
  t264 = extract<47:40>(v3436)
  t265 = extract<39:32>(v3436)
  t266 = extract<31:24>(v3436)
  t267 = extract<23:16>(v3436)
  t268 = extract<15:8>(v3436)
  t269 = extract<63:56>(v3449)
  t270 = extract<55:48>(v3449)
  t271 = extract<47:40>(v3449)
  t272 = extract<39:32>(v3449)
  t273 = extract<31:24>(v3449)
  t274 = extract<23:16>(v3449)
  t275 = extract<15:8>(v3449)
  t276 = extract<63:56>(v3462)
  t277 = extract<55:48>(v3462)
  t278 = extract<47:40>(v3462)
  t279 = extract<39:32>(v3462)
  t280 = extract<31:24>(v3462)
  t281 = extract<23:16>(v3462)
  t282 = extract<15:8>(v3462)
  t283 = extract<63:56>(v3475)
  t284 = extract<55:48>(v3475)
  t285 = extract<47:40>(v3475)
  t286 = extract<39:32>(v3475)
  t287 = extract<31:24>(v3475)
  t288 = extract<23:16>(v3475)
  t289 = extract<15:8>(v3475)
  t290 = (extract<31:0>(v3436) >> 0x1f)
  t291 = extract<63:56>(v3553)
  t292 = extract<55:48>(v3553)
  t293 = extract<47:40>(v3553)
  t294 = extract<39:32>(v3553)
  t295 = extract<31:24>(v3552)
  t296 = extract<23:16>(v3552)
  t297 = extract<15:8>(v3552)
  t298 = extract<63:56>(v3640)
  t299 = extract<55:48>(v3640)
  t300 = extract<47:40>(v3640)
  t301 = extract<39:32>(v3640)
  t302 = extract<31:24>(v3640)
  t303 = extract<23:16>(v3640)
  t304 = extract<15:8>(v3640)
  t305 = extract<63:56>(v3678)
  t306 = extract<55:48>(v3678)
  t307 = extract<47:40>(v3678)
  t308 = extract<39:32>(v3678)
  t309 = extract<31:24>(v3678)
  t310 = extract<23:16>(v3678)
  t311 = extract<15:8>(v3678)
  t312 = (extract<7:0>(v3552) & 0x1)
  t313 = zext<?>(v6454)
  t314 = extract<63:56>(v6737)
  t315 = extract<55:48>(v6737)
  t316 = extract<47:40>(v6737)
  t317 = extract<39:32>(v6737)
  t318 = extract<31:24>(v6737)
  t319 = extract<23:16>(v6737)
  t320 = extract<15:8>(v6737)
  t321 = extract<63:56>(v6456)
  t322 = extract<55:48>(v6456)
  t323 = extract<47:40>(v6456)
  t324 = extract<39:32>(v6456)
  t325 = extract<31:24>(v6455)
  t326 = extract<23:16>(v6455)
  t327 = extract<15:8>(v6455)
  t328 = extract<63:56>(v7023)
  t329 = extract<55:48>(v7023)
  t330 = extract<47:40>(v7023)
  t331 = extract<39:32>(v7023)
  t332 = extract<31:24>(v7023)
  t333 = extract<23:16>(v7023)
  t334 = extract<15:8>(v7023)
  t335 = extract<63:56>(v7248)
  t336 = extract<55:48>(v7248)
  t337 = extract<47:40>(v7248)
  t338 = extract<39:32>(v7248)
  t339 = extract<31:24>(v7248)
  t340 = extract<23:16>(v7248)
  t341 = extract<15:8>(v7248)
  t342 = extract<63:56>(v7277)
  t343 = extract<55:48>(v7277)
  t344 = extract<47:40>(v7277)
  t345 = extract<39:32>(v7277)
  t346 = extract<31:24>(v7277)
  t347 = extract<23:16>(v7277)
  t348 = extract<15:8>(v7277)
  t349 = extract<63:56>(v7333)
  t350 = extract<55:48>(v7333)
  t351 = extract<47:40>(v7333)
  t352 = extract<39:32>(v7333)
  t353 = extract<31:24>(v7333)
  t354 = extract<23:16>(v7333)
  t355 = extract<15:8>(v7333)
  t356 = extract<63:56>(v7377)
  t357 = extract<55:48>(v7377)
  t358 = extract<47:40>(v7377)
  t359 = extract<39:32>(v7377)
  t360 = extract<31:24>(v7377)
  t361 = extract<23:16>(v7377)
  t362 = extract<15:8>(v7377)
  t363 = extract<63:56>(v7427)
  t364 = extract<55:48>(v7427)
  t365 = extract<47:40>(v7427)
  t366 = extract<39:32>(v7427)
  t367 = extract<31:24>(v7427)
  t368 = extract<23:16>(v7427)
  t369 = extract<15:8>(v7427)
  t370 = extract<63:56>(v7715)
  t371 = extract<55:48>(v7715)
  t372 = extract<47:40>(v7715)
  t373 = extract<39:32>(v7715)
  t374 = extract<31:24>(v7715)
  t375 = extract<23:16>(v7715)
  t376 = extract<15:8>(v7715)
  t377 = extract<63:56>(v7728)
  t378 = extract<55:48>(v7728)
  t379 = extract<47:40>(v7728)
  t380 = extract<39:32>(v7728)
  t381 = extract<31:24>(v7728)
  t382 = extract<23:16>(v7728)
  t383 = extract<15:8>(v7728)
  t384 = extract<63:56>(v7741)
  t385 = extract<55:48>(v7741)
  t386 = extract<47:40>(v7741)
  t387 = extract<39:32>(v7741)
  t388 = extract<31:24>(v7741)
  t389 = extract<23:16>(v7741)
  t390 = extract<15:8>(v7741)
  t391 = extract<63:56>(v7754)
  t392 = extract<55:48>(v7754)
  t393 = extract<47:40>(v7754)
  t394 = extract<39:32>(v7754)
  t395 = extract<31:24>(v7754)
  t396 = extract<23:16>(v7754)
  t397 = extract<15:8>(v7754)
  t398 = extract<63:56>(v7364)
  t399 = extract<55:48>(v7364)
  t400 = extract<47:40>(v7364)
  t401 = extract<39:32>(v7364)
  t402 = extract<31:24>(v7364)
  t403 = extract<23:16>(v7364)
  t404 = extract<15:8>(v7364)
  t405 = extract<63:56>(v8040)
  t406 = extract<55:48>(v8040)
  t407 = extract<47:40>(v8040)
  t408 = extract<39:32>(v8040)
  t409 = extract<31:24>(v8040)
  t410 = extract<23:16>(v8040)
  t411 = extract<15:8>(v8040)
  t412 = extract<63:56>(v8422)
  t413 = extract<55:48>(v8422)
  t414 = extract<47:40>(v8422)
  t415 = extract<39:32>(v8422)
  t416 = extract<31:24>(v8422)
  t417 = extract<23:16>(v8422)
  t418 = extract<15:8>(v8422)
  t419 = extract<63:56>(v8637)
  t420 = extract<55:48>(v8637)
  t421 = extract<47:40>(v8637)
  t422 = extract<39:32>(v8637)
  t423 = extract<31:24>(v8637)
  t424 = extract<23:16>(v8637)
  t425 = extract<15:8>(v8637)
  t426 = extract<63:56>(v8788)
  t427 = extract<55:48>(v8788)
  t428 = extract<47:40>(v8788)
  t429 = extract<39:32>(v8788)
  t430 = extract<31:24>(v8788)
  t431 = extract<23:16>(v8788)
  t432 = extract<15:8>(v8788)
  t433 = extract<63:56>(v9101)
  t434 = extract<55:48>(v9101)
  t435 = extract<47:40>(v9101)
  t436 = extract<39:32>(v9101)
  t437 = extract<31:24>(v9101)
  t438 = extract<23:16>(v9101)
  t439 = extract<15:8>(v9101)
  t440 = extract<63:56>(v9109)
  t441 = extract<55:48>(v9109)
  t442 = extract<47:40>(v9109)
  t443 = extract<39:32>(v9109)
  t444 = extract<31:24>(v9109)
  t445 = extract<23:16>(v9109)
  t446 = extract<15:8>(v9109)
  t447 = extract<63:56>(v9141)
  t448 = extract<55:48>(v9141)
  t449 = extract<47:40>(v9141)
  t450 = extract<39:32>(v9141)
  t451 = extract<31:24>(v9141)
  t452 = extract<23:16>(v9141)
  t453 = extract<15:8>(v9141)
  t454 = extract<63:56>(v9139)
  t455 = extract<55:48>(v9139)
  t456 = extract<47:40>(v9139)
  t457 = extract<39:32>(v9139)
  t458 = extract<31:24>(v9139)
  t459 = extract<23:16>(v9139)
  t460 = extract<15:8>(v9139)
  t461 = extract<7:0>(v9287)
  t462 = (0x2 * extract<7:0>(v9287))
  t463 = (0x3 * extract<7:0>(v9287))
  t464 = (0x4 * extract<7:0>(v9287))
  t465 = (0x5 * extract<7:0>(v9287))
  t466 = (0x6 * extract<7:0>(v9287))
  t467 = (0x7 * extract<7:0>(v9287))
  t468 = (0x8 * extract<7:0>(v9287))
  t469 = (0x9 * extract<7:0>(v9287))
  t470 = (0xa * extract<7:0>(v9287))
  t471 = (0xb * extract<7:0>(v9287))
  t472 = (0xc * extract<7:0>(v9287))
  t473 = (0xd * extract<7:0>(v9287))
  t474 = (0xe * extract<7:0>(v9287))
  t475 = (0xf * extract<7:0>(v9287))
  t476 = (0x10 * extract<7:0>(v9287))
  t477 = (0x11 * extract<7:0>(v9287))
  t478 = (0x12 * extract<7:0>(v9287))
  t479 = (0x13 * extract<7:0>(v9287))
  t480 = (0x14 * extract<7:0>(v9287))
  t481 = (0x15 * extract<7:0>(v9287))
  t482 = (0x16 * extract<7:0>(v9287))
  t483 = (0x17 * extract<7:0>(v9287))
  t484 = (0x18 * extract<7:0>(v9287))
  t485 = (0x19 * extract<7:0>(v9287))
  t486 = (0x1a * extract<7:0>(v9287))
  t487 = (0x1b * extract<7:0>(v9287))
  t488 = (0x1c * extract<7:0>(v9287))
  t489 = (0x1d * extract<7:0>(v9287))
  t490 = (0x1e * extract<7:0>(v9287))
  t491 = (0x1f * extract<7:0>(v9287))
  t492 = (0x20 * extract<7:0>(v9287))
  t493 = (0x21 * extract<7:0>(v9287))
  t494 = (0x22 * extract<7:0>(v9287))
  t495 = (0x23 * extract<7:0>(v9287))
  t496 = (0x24 * extract<7:0>(v9287))
  t497 = (0x25 * extract<7:0>(v9287))
  t498 = (0x26 * extract<7:0>(v9287))
  t499 = (0x27 * extract<7:0>(v9287))
  t500 = (0x28 * extract<7:0>(v9287))
  t501 = (0x29 * extract<7:0>(v9287))
  t502 = (0x2a * extract<7:0>(v9287))
  t503 = (0x2b * extract<7:0>(v9287))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140133abc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418cce33: mov rbp, rsp
    rbp = v2770;

    // 0x1418cce3d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1418cce4c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1418cce61: mov rdi, rax
    rdi = v2807;

    // 0x1418cce64: mov r10, rax
    r10 = v2807;

    // 0x1418cce67: xor rdi, rsi
    rdi = v2809;

    // 0x1418cce6e: mov rdx, rdi
    rdx = v2822;

    // 0x1418cce88: mov rax, rdi
    rax = v2822;

    // 0x1418ccea0: mov r9, r10
    r9 = v2813;

    // 0x1418ccea3: mov r11, r10
    r11 = v2813;

    // 0x1418ccea6: xor r9, r8
    r9 = v2877;

    // 0x1418ccead: mov rdx, r9
    rdx = v2890;

    // 0x1418cceb4: mov r10, r9
    r10 = v2890;

    // 0x1418ccee1: mov r8, r11
    r8 = v2881;

    // 0x1418ccee4: xor r8, rdi
    r8 = v2952;

    // 0x1418cceeb: mov rdx, r8
    rdx = v2974;

    // 0x1418ccef2: mov r9, r8
    r9 = v2974;

    // 0x1418ccf32: mov rdx, r11
    rdx = v2881;

    // 0x1418ccf35: xor rdx, rax
    rdx = v3054;

    // 0x1418ccf3c: mov r8, rdx
    r8 = v3065;

    // 0x1418ccf45: mov rcx, rdx
    rcx = v3065;

    // 0x1418ccf4c: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1418ccf72: sub rax, r11
    rax = t1;

    // 0x1418ccfab: lea rsi, [rcx + rax]
    rsi = t2;

    // 0x1418ccfc7: mov r9, r8
    r9 = v3216;

    // 0x1418ccfca: mov rdi, r12
    rdi = v2673;

    // 0x1418ccfd7: add r8, r11
    r8 = t3;

    // 0x1418ccfda: add r8, rdx
    r8 = t4;

    // 0x1418ccfeb: sub rcx, r11
    rcx = t5;

    // 0x1418ccff2: sub rcx, rsi
    rcx = v3261;

    // 0x1418ccff5: imul rcx, r9
    rcx = v3280;

    // 0x1418ccff9: mov r12, r9
    r12 = v3218;

    // 0x1418ccffc: add rsi, r8
    rsi = v3232;

    // 0x1418cd015: mov r8, qword ptr [rdi]
    r8 = v2710;

    // 0x1418cd01f: mov r8, qword ptr [rdi + 8]
    r8 = v2048;

    // 0x1418cd02a: mov r8, qword ptr [rdi + 0x30]
    r8 = v2050;

    // 0x1418cd036: mov r8, qword ptr [rdi + 0x50]
    r8 = v2054;

    // 0x1418cd041: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x1418cd04f: mov r8, qword ptr [rdi + 0xa8]
    r8 = v2315;

    // 0x1418cd05d: mov r8, qword ptr [rdi + 0xc0]
    r8 = v2390;

    // 0x1418cd06b: mov r8, qword ptr [rdi + 0xe8]
    r8 = v2051;

    // 0x1418cd076: mov r10, qword ptr [rdi + 0x100]
    r10 = v2055;

    // 0x1418cd084: mov r9, qword ptr [rdi + 0x150]
    r9 = v2403;

    // 0x1418cd092: mov r8, qword ptr [rdi + 0x158]
    r8 = v2059;

    // 0x1418cd09d: mov r8, qword ptr [rdi + 0x170]
    r8 = v2049;

    // 0x1418cd0bb: mov rdx, rax
    rdx = v3120;

    // 0x1418cd0be: sub rdx, rcx
    rdx = t6;

    // 0x1418cd0cb: add rsi, rdx
    rsi = t7;

    // 0x1418cd0ce: mov rdx, r11
    rdx = v3089;

    // 0x1418cd0d1: sub rdx, r15
    rdx = t8;

    // 0x1418cd0d4: add rcx, rdx
    rcx = t9;

    // 0x1418cd0e1: add rdi, rcx
    rdi = t10;

    // 0x1418cd0e4: shr r10d, 0x1f
    r10 = t11;

    // 0x1418cd0ec: imul rsi, r10
    rsi = t12;

    // 0x1418cd0f0: add rdi, rsi
    rdi = t13;

    // 0x1418cd100: add rcx, rdx
    rcx = t14;

    // 0x1418cd10d: add rsi, rcx
    rsi = t15;

    // 0x1418cd110: imul rdi, r12
    rdi = v3575;

    // 0x1418cd114: mov r11, r12
    r11 = v3292;

    // 0x1418cd12b: imul rcx, r9
    rcx = t16;

    // 0x1418cd12f: add rcx, qword ptr [rdi + r15]
    rcx = v3636;

    // 0x1418cd147: sub rax, r12
    rax = t17;

    // 0x1418cd154: add rcx, rax
    rcx = t18;

    // 0x1418cd165: mov r8, rbx
    r8 = v3369;

    // 0x1418cd168: mov rdi, rbx
    rdi = v3369;

    // 0x1418cd172: mov rdx, rdi
    rdx = v3710;

    // 0x1418cd179: mov r9, rdi
    r9 = v3710;

    // 0x1418cd18a: mov rbx, r9
    rbx = v3743;

    // 0x1418cd197: mov r10, r8
    r10 = v3699;

    // 0x1418cd19a: mov r9, r8
    r9 = v3699;

    // 0x1418cd1a4: mov rdx, r10
    rdx = v3765;

    // 0x1418cd1ab: mov r8, r10
    r8 = v3765;

    // 0x1418cd1d1: mov r10, r9
    r10 = v3756;

    // 0x1418cd1e2: mov rdx, r10
    rdx = v3842;

    // 0x1418cd1e9: mov r15, r10
    r15 = v3842;

    // 0x1418cd20f: imul rsi, r11
    rsi = v3602;

    // 0x1418cd23a: mov r10, r9
    r10 = v3756;

    // 0x1418cd244: mov rdx, r10
    rdx = v3964;

    // 0x1418cd24b: mov r15, r10
    r15 = v3964;

    // 0x1418cd256: shr r15, cl
    r15 = v3981;

    // 0x1418cd2a8: mov rax, r15
    rax = v4091;

    // 0x1418cd2d0: mov rdi, r9
    rdi = v4121;

    // 0x1418cd2d3: xor rdi, r8
    rdi = v4123;

    // 0x1418cd2da: mov rsi, rdi
    rsi = v4134;

    // 0x1418cd2ec: mov rax, rdi
    rax = v4134;

    // 0x1418cd307: mov rsi, r9
    rsi = v4121;

    // 0x1418cd30a: xor rsi, rdi
    rsi = v4191;

    // 0x1418cd311: mov rdx, rsi
    rdx = v4202;

    // 0x1418cd318: mov r13, rsi
    r13 = v4202;

    // 0x1418cd33e: mov rsi, r9
    rsi = v4121;

    // 0x1418cd341: xor rsi, r8
    rsi = v4257;

    // 0x1418cd348: mov rdi, rsi
    rdi = v4268;

    // 0x1418cd34f: mov rdx, rsi
    rdx = v4268;

    // 0x1418cd382: mov rsi, r9
    rsi = v4121;

    // 0x1418cd385: xor rsi, r11
    rsi = v4332;

    // 0x1418cd38c: mov rax, rsi
    rax = v4343;

    // 0x1418cd393: mov r8, rsi
    r8 = v4343;

    // 0x1418cd39e: shr r8, cl
    r8 = v4360;

    // 0x1418cd3c8: or rbx, qword ptr [rbp - 0x38]
    rbx = v4056;

    // 0x1418cd3cc: mov r13, qword ptr [rbp - 8]
    r13 = v3678;

    // 0x1418cd3d0: imul r13, rbx
    r13 = v4426;

    // 0x1418cd3da: mov rax, r9
    rax = v4121;

    // 0x1418cd3e1: mov rdx, r9
    rdx = v4121;

    // 0x1418cd420: mov rax, r9
    rax = v4121;

    // 0x1418cd427: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x1418cd43e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3410;

    // 0x1418cd445: mov rdi, r9
    rdi = v4594;

    // 0x1418cd448: mov r10, qword ptr [rbp - 0x58]
    r10 = v3089;

    // 0x1418cd44c: sub rdi, r10
    rdi = t19;

    // 0x1418cd44f: add rdi, qword ptr [rbp - 0x28]
    rdi = t20;

    // 0x1418cd453: sub rdi, r12
    rdi = t21;

    // 0x1418cd456: sub rdi, r13
    rdi = t22;

    // 0x1418cd463: add r8, rdi
    r8 = t23;

    // 0x1418cd480: add r8, r14
    r8 = v4634;

    // 0x1418cd483: add r12, r10
    r12 = t24;

    // 0x1418cd486: add r12, r13
    r12 = t25;

    // 0x1418cd489: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3292;

    // 0x1418cd490: imul r8, r13
    r8 = v4694;

    // 0x1418cd494: add r12, r8
    r12 = t26;

    // 0x1418cd4ad: mov rdx, rcx
    rdx = v4734;

    // 0x1418cd4b0: mov rdi, rcx
    rdi = v4734;

    // 0x1418cd4c5: mov rsi, rdx
    rsi = v4784;

    // 0x1418cd4cc: or rax, rsi
    rax = v4738;

    // 0x1418cd4cf: mov rsi, rdi
    rsi = v4747;

    // 0x1418cd4f8: or rdx, rax
    rdx = v4843;

    // 0x1418cd51f: mov rsi, rdi
    rsi = v4893;

    // 0x1418cd52c: imul rsi, rbx
    rsi = v4897;

    // 0x1418cd53c: mov r14, qword ptr [rbp - 8]
    r14 = v4677;

    // 0x1418cd54e: add rsi, rcx
    rsi = v4958;

    // 0x1418cd554: imul rsi, r13
    rsi = v4968;

    // 0x1418cd566: mov r8, r11
    r8 = v4560;

    // 0x1418cd56c: mov rcx, r10
    rcx = v4598;

    // 0x1418cd56f: sub rcx, rdi
    rcx = t27;

    // 0x1418cd572: add rcx, rax
    rcx = t28;

    // 0x1418cd57f: add rax, rcx
    rax = t29;

    // 0x1418cd582: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3175;

    // 0x1418cd594: mov rcx, rdx
    rcx = v5029;

    // 0x1418cd597: mov r11, rdx
    r11 = v5029;

    // 0x1418cd59a: sub rcx, rax
    rcx = v5037;

    // 0x1418cd59d: add rax, rdi
    rax = v4893;

    // 0x1418cd5a0: imul rcx, r13
    rcx = v5041;

    // 0x1418cd5bd: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3397;

    // 0x1418cd5c4: mov rcx, r10
    rcx = v5091;

    // 0x1418cd5e7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3940;

    // 0x1418cd5f5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3232;

    // 0x1418cd5f9: sub rcx, rdi
    rcx = t30;

    // 0x1418cd5fc: sub rcx, rax
    rcx = v5164;

    // 0x1418cd5ff: sub r11, rax
    r11 = v5039;

    // 0x1418cd602: add rax, rdi
    rax = v4893;

    // 0x1418cd605: mov rdx, rsi
    rdx = v5021;

    // 0x1418cd60c: add rax, rcx
    rax = v5188;

    // 0x1418cd60f: sub r11, rcx
    r11 = v5180;

    // 0x1418cd61b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2837;

    // 0x1418cd632: imul r11, r13
    r11 = v5210;

    // 0x1418cd647: mov rcx, rdi
    rcx = v4893;

    // 0x1418cd64d: mov rdx, rcx
    rdx = v5287;

    // 0x1418cd650: mov rdi, rcx
    rdi = v5287;

    // 0x1418cd680: imul rcx, rbx
    rcx = v5309;

    // 0x1418cd69b: add rdi, rsi
    rdi = v5366;

    // 0x1418cd6a4: imul rdi, r13
    rdi = v5378;

    // 0x1418cd6e5: imul rsi, r13
    rsi = v5442;

    // 0x1418cd6f6: mov rdi, r15
    rdi = v4980;

    // 0x1418cd6f9: xor rdi, rdx
    rdi = v5480;

    // 0x1418cd700: mov rsi, rdi
    rsi = v5491;

    // 0x1418cd707: mov r10, rdi
    r10 = v5491;

    // 0x1418cd726: mov r11, r15
    r11 = v4980;

    // 0x1418cd729: xor r11, rdi
    r11 = v5533;

    // 0x1418cd730: mov rsi, r11
    rsi = v5544;

    // 0x1418cd737: mov r8, r11
    r8 = v5544;

    // 0x1418cd75d: mov rbx, r15
    rbx = v4980;

    // 0x1418cd760: xor rbx, r11
    rbx = v5599;

    // 0x1418cd767: mov rsi, rbx
    rsi = v5610;

    // 0x1418cd76e: mov rdi, rbx
    rdi = v5610;

    // 0x1418cd79d: mov r11, r15
    r11 = v4980;

    // 0x1418cd7a0: xor r11, r8
    r11 = v5671;

    // 0x1418cd7a7: mov rsi, r11
    rsi = v5682;

    // 0x1418cd7ae: mov rbx, r11
    rbx = v5682;

    // 0x1418cd7b9: shr rbx, cl
    rbx = v5699;

    // 0x1418cd7f3: mov r11, r15
    r11 = v4980;

    // 0x1418cd7f6: xor r11, r8
    r11 = v5767;

    // 0x1418cd7fd: mov rsi, r11
    rsi = v5778;

    // 0x1418cd804: mov rbx, r11
    rbx = v5778;

    // 0x1418cd848: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3756;

    // 0x1418cd856: mov rsi, r9
    rsi = v5872;

    // 0x1418cd85d: mov rax, r9
    rax = v5872;

    // 0x1418cd881: sub rax, rdx
    rax = v5934;

    // 0x1418cd88e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2881;

    // 0x1418cd892: xor rcx, rdi
    rcx = v5953;

    // 0x1418cd899: mov rsi, rcx
    rsi = v5964;

    // 0x1418cd8a0: mov r9, rcx
    r9 = v5964;

    // 0x1418cd8a3: mov r8, rcx
    r8 = v5964;

    // 0x1418cd8d2: add rcx, rdx
    rcx = v5941;

    // 0x1418cd8d5: mov rax, r9
    rax = v6020;

    // 0x1418cd8d8: sub rax, rcx
    rax = v6050;

    // 0x1418cd8ed: add rdx, rcx
    rdx = v6042;

    // 0x1418cd8fa: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x1418cd901: mov rax, r8
    rax = v6084;

    // 0x1418cd904: xor rax, r14
    rax = v6082;

    // 0x1418cd90b: mov rsi, rax
    rsi = v6095;

    // 0x1418cd912: mov rdi, rax
    rdi = v6095;

    // 0x1418cd92f: mov r10, r8
    r10 = v6084;

    // 0x1418cd932: xor r10, r9
    r10 = v6137;

    // 0x1418cd939: mov rsi, r10
    rsi = v6148;

    // 0x1418cd940: mov rax, r10
    rax = v6148;

    // 0x1418cd965: mov r11, r8
    r11 = v6084;

    // 0x1418cd968: mov r14, r8
    r14 = v6084;

    // 0x1418cd96b: xor r11, r10
    r11 = v6203;

    // 0x1418cd972: mov rsi, r11
    rsi = v6216;

    // 0x1418cd979: mov r8, r11
    r8 = v6216;

    // 0x1418cd9a7: mov r10, r14
    r10 = v6207;

    // 0x1418cd9aa: xor r10, rdi
    r10 = v6276;

    // 0x1418cd9b1: mov rsi, r10
    rsi = v6287;

    // 0x1418cd9b8: mov r11, r10
    r11 = v6287;

    // 0x1418cd9ec: mov r8, r13
    r8 = v4718;

    // 0x1418cd9f2: mov r14, qword ptr [rbp - 0x90]
    r14 = v2805;

    // 0x1418cda06: mov rcx, rax
    rcx = v6376;

    // 0x1418cda09: sub rcx, rdx
    rcx = v6378;

    // 0x1418cda10: imul rcx, r9
    rcx = v6380;

    // 0x1418cda14: mov r11, r9
    r11 = v6388;

    // 0x1418cda1d: mov r12, qword ptr [rbp - 8]
    r12 = v4677;

    // 0x1418cda2a: mov r10, rsi
    r10 = v6416;

    // 0x1418cda2d: mov r9, qword ptr [rbp - 0x20]
    r9 = v3553;

    // 0x1418cda31: and r9b, r8b
    r9 = t31;

    // 0x1418cda34: lea rdi, [rdx + rcx]
    rdi = v6390;

    // 0x1418cda42: mov r8, rsi
    r8 = v6436;

    // 0x1418cda4c: mov rbx, r10
    rbx = v6423;

    // 0x1418cda4f: movzx r9d, r9b
    r9 = t32;

    // 0x1418cda53: add rdi, r8
    rdi = v6434;

    // 0x1418cda5d: add rdi, rax
    rdi = v6458;

    // 0x1418cda63: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3330;

    // 0x1418cda6d: add rdx, r8
    rdx = v6502;

    // 0x1418cda70: add rdx, rax
    rdx = v6510;

    // 0x1418cda87: add rax, rsi
    rax = v6528;

    // 0x1418cda95: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3343;

    // 0x1418cda9c: sub rsi, r15
    rsi = v6577;

    // 0x1418cda9f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4419;

    // 0x1418cdaa6: mov rdx, r10
    rdx = v6587;

    // 0x1418cdaa9: imul rdx, rsi
    rdx = v6579;

    // 0x1418cdaad: mov rdi, r14
    rdi = v6367;

    // 0x1418cdab8: mov rax, qword ptr [rbp - 0x28]
    rax = v4734;

    // 0x1418cdabf: sub rax, r15
    rax = v6616;

    // 0x1418cdac2: sub rax, rdx
    rax = t33;

    // 0x1418cdac5: sub rsi, rdx
    rsi = t34;

    // 0x1418cdac8: lea rcx, [rdx + r15]
    rcx = v6591;

    // 0x1418cdacc: mov rdx, rax
    rdx = v6631;

    // 0x1418cdacf: mov r14, r11
    r14 = v6394;

    // 0x1418cdad2: imul rdx, r11
    rdx = v6649;

    // 0x1418cdad6: add rcx, rdx
    rcx = t35;

    // 0x1418cdad9: sub rsi, rdx
    rsi = t36;

    // 0x1418cdadc: sub rax, rdx
    rax = t37;

    // 0x1418cdadf: mov rdx, rbx
    rdx = v6452;

    // 0x1418cdae6: add rcx, rdx
    rcx = v6657;

    // 0x1418cdae9: sub rax, rdx
    rax = v6673;

    // 0x1418cdaec: sub rsi, rdx
    rsi = v6665;

    // 0x1418cdaef: imul rax, r9
    rax = t38;

    // 0x1418cdaf3: add rcx, rax
    rcx = t39;

    // 0x1418cdaf6: mov rdx, rsi
    rdx = v6703;

    // 0x1418cdaf9: sub rdx, rax
    rdx = t40;

    // 0x1418cdb00: add rdx, rcx
    rdx = v6715;

    // 0x1418cdb17: mov r15, rdi
    r15 = v6595;

    // 0x1418cdb1a: mov r8, qword ptr [rbp - 0x80]
    r8 = v3356;

    // 0x1418cdb1e: sub r8, rcx
    r8 = t41;

    // 0x1418cdb2b: lea rax, [r8 + rdx]
    rax = t42;

    // 0x1418cdb2f: imul rax, r10
    rax = v6779;

    // 0x1418cdb33: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3462;

    // 0x1418cdb37: sub rdi, rcx
    rdi = t43;

    // 0x1418cdb3a: sub rdi, rax
    rdi = t44;

    // 0x1418cdb3d: add rdi, rdx
    rdi = t45;

    // 0x1418cdb40: mov rsi, rdi
    rsi = v6803;

    // 0x1418cdb43: imul rsi, r11
    rsi = v6811;

    // 0x1418cdb4b: sub r8, rax
    r8 = t46;

    // 0x1418cdb4e: sub r8, rsi
    r8 = t47;

    // 0x1418cdb51: add r8, rdx
    r8 = t48;

    // 0x1418cdb54: add rax, rcx
    rax = t49;

    // 0x1418cdb57: sub rdi, rsi
    rdi = t50;

    // 0x1418cdb5a: add rax, rsi
    rax = t51;

    // 0x1418cdb5d: mov rcx, rbx
    rcx = v6452;

    // 0x1418cdb68: sub rdi, rcx
    rdi = v6860;

    // 0x1418cdb6b: sub r8, rcx
    r8 = v6844;

    // 0x1418cdb6e: add rax, rcx
    rax = v6868;

    // 0x1418cdb71: imul rdi, r9
    rdi = t52;

    // 0x1418cdb75: mov r13, r9
    r13 = v6456;

    // 0x1418cdb7c: sub r8, rdi
    r8 = t53;

    // 0x1418cdb7f: add rax, rdi
    rax = t54;

    // 0x1418cdb8c: add rsi, rax
    rsi = t55;

    // 0x1418cdb99: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3756;

    // 0x1418cdba0: mov rdi, r9
    rdi = v6962;

    // 0x1418cdbaa: mov rdx, rdi
    rdx = v6973;

    // 0x1418cdbb1: mov rax, rdi
    rax = v6973;

    // 0x1418cdbcb: add rsi, r8
    rsi = v6952;

    // 0x1418cdbe3: mov rdi, r9
    rdi = v6962;

    // 0x1418cdbed: mov rdx, rdi
    rdx = v7064;

    // 0x1418cdbf4: mov r8, rdi
    r8 = v7064;

    // 0x1418cdc34: mov rdi, r9
    rdi = v6962;

    // 0x1418cdc48: mov r9, qword ptr [rbp - 0x10]
    r9 = v5905;

    // 0x1418cdc4c: mov rsi, r9
    rsi = v7163;

    // 0x1418cdc53: sub rdx, rsi
    rdx = v7149;

    // 0x1418cdc67: mov r8, qword ptr [rbp - 0x18]
    r8 = v5140;

    // 0x1418cdc6f: sub rax, rcx
    rax = v7155;

    // 0x1418cdc72: sub rax, rsi
    rax = v7199;

    // 0x1418cdc75: add rsi, rdx
    rsi = v7189;

    // 0x1418cdc78: add rsi, rcx
    rsi = v7215;

    // 0x1418cdc88: or r14, r13
    r14 = t56;

    // 0x1418cdc8b: or r14, rbx
    r14 = v7241;

    // 0x1418cdc92: or r14, qword ptr [rbp - 0x38]
    r14 = v7248;

    // 0x1418cdc96: imul rax, r14
    rax = t57;

    // 0x1418cdc9a: add rdx, rax
    rdx = t58;

    // 0x1418cdca1: or r14, r8
    r14 = v7266;

    // 0x1418cdca4: or r14, r12
    r14 = v7296;

    // 0x1418cdca7: or r14, r9
    r14 = v7303;

    // 0x1418cdcb4: imul rax, r14
    rax = t59;

    // 0x1418cdcc2: add rdx, rax
    rdx = t60;

    // 0x1418cdcc5: imul rdx, qword ptr [rbp - 0x88]
    rdx = t61;

    // 0x1418cdcde: imul rax, r14
    rax = t62;

    // 0x1418cdcec: add r13, rax
    r13 = t63;

    // 0x1418cdcef: imul r13, qword ptr [rbp - 0x100]
    r13 = t64;

    // 0x1418cdd04: add rax, qword ptr [rbp - 0x58]
    rax = t65;

    // 0x1418cdd08: mov rsi, rax
    rsi = v7377;

    // 0x1418cdd0f: mov rax, qword ptr [rbp - 0x28]
    rax = v4734;

    // 0x1418cdd15: mov r12, rdi
    r12 = v7147;

    // 0x1418cdd1f: mov r9, rax
    r9 = v7398;

    // 0x1418cdd28: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3423;

    // 0x1418cdd2c: sub rcx, rsi
    rcx = t66;

    // 0x1418cdd3d: lea r11, [rcx + rsi]
    r11 = t67;

    // 0x1418cdd41: imul r11, qword ptr [rbp - 0x98]
    r11 = v7448;

    // 0x1418cdd55: mov rcx, r12
    rcx = v7402;

    // 0x1418cdd68: mov rdx, r9
    rdx = v7413;

    // 0x1418cdd6b: mov rsi, r9
    rsi = v7413;

    // 0x1418cdd9f: or r8, r9
    r8 = v7591;

    // 0x1418cdda2: mov rax, rsi
    rax = v7499;

    // 0x1418cddd6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3220;

    // 0x1418cdddd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6547;

    // 0x1418cdde4: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6737;

    // 0x1418cddef: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7023;

    // 0x1418cddf7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7277;

    // 0x1418cddff: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7333;

    // 0x1418cde11: mov rdi, rsi
    rdi = v7700;

    // 0x1418cde49: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7377;

    // 0x1418cde4d: sub rcx, rsi
    rcx = t68;

    // 0x1418cde50: sub rcx, r11
    rcx = t69;

    // 0x1418cde5d: add rcx, r8
    rcx = t70;

    // 0x1418cde60: add rcx, rax
    rcx = v7896;

    // 0x1418cde63: mov rax, rcx
    rax = v7904;

    // 0x1418cde66: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6394;

    // 0x1418cde6a: imul rax, rbx
    rax = v7912;

    // 0x1418cde6e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7427;

    // 0x1418cde72: sub rdx, r11
    rdx = t71;

    // 0x1418cde75: sub rdx, rax
    rdx = t72;

    // 0x1418cde78: add rdx, r8
    rdx = t73;

    // 0x1418cde7b: add r11, rsi
    r11 = t74;

    // 0x1418cde7e: sub rcx, rax
    rcx = t75;

    // 0x1418cde81: add r11, rax
    r11 = t76;

    // 0x1418cde84: mov rax, rdx
    rax = v7938;

    // 0x1418cde87: mov r15, qword ptr [rbp - 0x48]
    r15 = v6452;

    // 0x1418cde8f: sub rcx, rax
    rcx = v7954;

    // 0x1418cde92: sub rdx, rax
    rdx = v7938;

    // 0x1418cde95: add r11, rax
    r11 = v7962;

    // 0x1418cde98: mov r14, qword ptr [rbp - 0x20]
    r14 = v6456;

    // 0x1418cde9c: imul rcx, r14
    rcx = t77;

    // 0x1418cdea0: sub rdx, rcx
    rdx = t78;

    // 0x1418cdea3: add r11, rcx
    r11 = t79;

    // 0x1418cdeb0: add rax, r11
    rax = t80;

    // 0x1418cdeb3: mov r12, qword ptr [rbp - 8]
    r12 = v6536;

    // 0x1418cdebb: add rax, rdx
    rax = v8026;

    // 0x1418cded6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x1418cdedd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4734;

    // 0x1418cdee1: sub rsi, rdx
    rsi = v8070;

    // 0x1418cdee4: mov r8, qword ptr [rbp - 0x18]
    r8 = v5140;

    // 0x1418cdeec: sub rax, rdx
    rax = v8061;

    // 0x1418cdeef: sub rax, rsi
    rax = v8086;

    // 0x1418cdeff: mov r11, qword ptr [rbp - 0x38]
    r11 = v3175;

    // 0x1418cdf07: add rcx, rsi
    rcx = v8082;

    // 0x1418cdf0a: add rdx, rcx
    rdx = v8118;

    // 0x1418cdf15: add rcx, rdx
    rcx = v8126;

    // 0x1418cdf1f: mov r13, rdi
    r13 = v7778;

    // 0x1418cdf47: mov r10, qword ptr [rbp - 0x110]
    r10 = v3436;

    // 0x1418cdf4e: imul rsi, r10
    rsi = t81;

    // 0x1418cdf60: imul rax, r10
    rax = t82;

    // 0x1418cdf64: imul r10, rdx
    r10 = t83;

    // 0x1418cdf72: lea rdx, [rax + r9]
    rdx = t84;

    // 0x1418cdf7b: sub rax, rdx
    rax = v8198;

    // 0x1418cdf7e: add rcx, rax
    rcx = t85;

    // 0x1418cdf85: sub r10, rdx
    r10 = v8202;

    // 0x1418cdf88: sub r10, rcx
    r10 = v8234;

    // 0x1418cdf8b: add r10, qword ptr [rbp - 0xf8]
    r10 = v8242;

    // 0x1418cdf92: sub rax, rcx
    rax = v8214;

    // 0x1418cdf95: lea rdi, [rax + r9]
    rdi = t86;

    // 0x1418cdf9d: sub r10, rdi
    r10 = v8250;

    // 0x1418cdfa0: add r10, r9
    r10 = t87;

    // 0x1418cdfa3: mov r8, r10
    r8 = v8280;

    // 0x1418cdfa6: imul r8, rbx
    r8 = v8288;

    // 0x1418cdfaa: sub rax, rdi
    rax = v8258;

    // 0x1418cdfad: sub rax, r8
    rax = t88;

    // 0x1418cdfb0: add rax, r9
    rax = t89;

    // 0x1418cdfb3: add rdx, rsi
    rdx = v8190;

    // 0x1418cdfb6: add rdx, rcx
    rdx = v8318;

    // 0x1418cdfb9: add rdx, rdi
    rdx = v8326;

    // 0x1418cdfbc: sub r10, r8
    r10 = t90;

    // 0x1418cdfbf: add rdx, r8
    rdx = t91;

    // 0x1418cdfc2: mov rcx, rax
    rcx = v8310;

    // 0x1418cdfc9: sub r10, rcx
    r10 = v8342;

    // 0x1418cdfcc: sub rax, rcx
    rax = v8310;

    // 0x1418cdfcf: add rdx, rcx
    rdx = v8350;

    // 0x1418cdfd2: imul r10, r14
    r10 = t92;

    // 0x1418cdfd6: sub rax, r10
    rax = t93;

    // 0x1418cdfd9: add rdx, r10
    rdx = t94;

    // 0x1418cdfe6: add rcx, rdx
    rcx = t95;

    // 0x1418cdfed: add rcx, rax
    rcx = v8410;

    // 0x1418cdff0: mov r8, r13
    r8 = v8165;

    // 0x1418ce004: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3330;

    // 0x1418ce012: mov rsi, r11
    rsi = v8112;

    // 0x1418ce023: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5905;

    // 0x1418ce035: add r13, rax
    r13 = v8477;

    // 0x1418ce038: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5140;

    // 0x1418ce040: sub rax, r13
    rax = v8473;

    // 0x1418ce04d: add rcx, rax
    rcx = v8501;

    // 0x1418ce058: or rsi, rdi
    rsi = v8487;

    // 0x1418ce069: mov r14, qword ptr [rbp - 0x118]
    r14 = v3449;

    // 0x1418ce070: imul r10, r14
    r10 = t96;

    // 0x1418ce074: or rsi, rdx
    rsi = v8471;

    // 0x1418ce07b: mov r11, rsi
    r11 = v8550;

    // 0x1418ce08c: add r11, r10
    r11 = v8539;

    // 0x1418ce093: mov r10, qword ptr [rbp - 0x120]
    r10 = v3640;

    // 0x1418ce09a: add r10, rsi
    r10 = v8574;

    // 0x1418ce09d: mov r12, qword ptr [rbp - 0x48]
    r12 = v6452;

    // 0x1418ce0a1: mov rdi, r12
    rdi = v8584;

    // 0x1418ce0a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6394;

    // 0x1418ce0a8: or rdi, rcx
    rdi = v8588;

    // 0x1418ce0ab: imul rdi, r10
    rdi = v8576;

    // 0x1418ce0af: mov r10, r15
    r10 = v8556;

    // 0x1418ce0b2: imul r10, r14
    r10 = t97;

    // 0x1418ce0b6: add r10, rsi
    r10 = v8603;

    // 0x1418ce0b9: add r11, rdi
    r11 = t98;

    // 0x1418ce0bc: sub r10, rdi
    r10 = t99;

    // 0x1418ce0bf: mov r15, qword ptr [rbp - 0x20]
    r15 = v6456;

    // 0x1418ce0c3: imul r10, r15
    r10 = t100;

    // 0x1418ce0c7: add r10, r11
    r10 = t101;

    // 0x1418ce0d1: mov r10, qword ptr [rbp - 0x128]
    r10 = v3475;

    // 0x1418ce0d8: sub r10, r14
    r10 = t102;

    // 0x1418ce0db: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4419;

    // 0x1418ce0e2: imul rdi, r10
    rdi = v8658;

    // 0x1418ce0e6: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4980;

    // 0x1418ce0ed: sub r11, r14
    r11 = t103;

    // 0x1418ce0f0: lea rsi, [rdi + r14]
    rsi = t104;

    // 0x1418ce0f4: sub r11, rdi
    r11 = t105;

    // 0x1418ce0f7: sub r10, rdi
    r10 = t106;

    // 0x1418ce0fa: mov rdi, r11
    rdi = v8684;

    // 0x1418ce0fd: imul rdi, rcx
    rdi = v8700;

    // 0x1418ce101: mov r14, rcx
    r14 = v8588;

    // 0x1418ce104: add rsi, rdi
    rsi = t107;

    // 0x1418ce107: sub r10, rdi
    r10 = t108;

    // 0x1418ce10a: sub r11, rdi
    r11 = t109;

    // 0x1418ce10d: mov rdi, r12
    rdi = v8584;

    // 0x1418ce114: add rsi, rdi
    rsi = v8708;

    // 0x1418ce117: sub r11, rdi
    r11 = v8724;

    // 0x1418ce11a: sub r10, rdi
    r10 = v8716;

    // 0x1418ce11d: imul r11, r15
    r11 = t110;

    // 0x1418ce121: add rsi, r11
    rsi = t111;

    // 0x1418ce124: sub r10, r11
    r10 = t112;

    // 0x1418ce127: mov rdx, qword ptr [rbp - 8]
    rdx = v6536;

    // 0x1418ce12f: add r10, rsi
    r10 = v8766;

    // 0x1418ce139: mov rcx, r8
    rcx = v8430;

    // 0x1418ce146: mov rsi, rbx
    rsi = v8445;

    // 0x1418ce14c: sub rsi, r9
    rsi = v8811;

    // 0x1418ce15c: mov r15, qword ptr [rbp - 0x30]
    r15 = v8511;

    // 0x1418ce160: sub rax, r15
    rax = v8493;

    // 0x1418ce16d: lea rdi, [rax + rsi]
    rdi = v8849;

    // 0x1418ce171: imul rdi, r14
    rdi = v8851;

    // 0x1418ce18a: or r12, rdx
    r12 = v8782;

    // 0x1418ce19b: add rbx, r9
    rbx = v8884;

    // 0x1418ce19e: add rbx, r12
    rbx = v8886;

    // 0x1418ce1a1: mov r8, rcx
    r8 = v8807;

    // 0x1418ce1d2: sub rax, r10
    rax = v8857;

    // 0x1418ce1dd: sub rax, rsi
    rax = v8945;

    // 0x1418ce1f1: add rcx, qword ptr [rbp - 0xa8]
    rcx = v3410;

    // 0x1418ce1f8: add rcx, r13
    rcx = v8987;

    // 0x1418ce1fb: add rcx, r15
    rcx = v8995;

    // 0x1418ce201: add rcx, r10
    rcx = v9011;

    // 0x1418ce204: add rcx, rsi
    rcx = v9019;

    // 0x1418ce207: add rcx, rax
    rcx = v9027;

    // 0x1418ce21b: mov r12, r8
    r12 = v8902;

    // 0x1418ce225: pop rbp
    rbp = v2057;

    // 0x140440cf0: mov rsp, r12
    rsp = v9061;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7715;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7728;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7741;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7754;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7364;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8040;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8146;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8422;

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
    rbx = v8637;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8788;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9095;

    // 0x14014ff7b: mov rax, rcx
    rax = v9089;

    // 0x14014ff88: mov r10, rsi
    r10 = v9223;

    // 0x14014ff8b: imul r10, r8
    r10 = t113;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9231;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t114;

    // 0x14014ff96: mov rcx, r10
    rcx = v9231;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t115;

    // 0x14014ff9d: shr rbx, cl
    rbx = t116;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9145;

    // 0x14014ffa3: xor rbx, r10
    rbx = t117;

    // 0x14014ffa6: imul rbx, r8
    rbx = t118;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t119;

    // 0x14014ffad: shl rax, 0x30
    rax = t120;

    // 0x14014ffb1: or rax, r9
    rax = t121;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t122;

    // 0x14014ffc9: neg rcx
    rcx = t123;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t124;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t125;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t126;

    // 0x14014fff8: imul rdx, rbx
    rdx = t127;

    // 0x140150003: sub r9, rdx
    r9 = t128;

    // 0x140150006: mov rdx, rax
    rdx = v9287;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x14047511f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140133acd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140133ade: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418cce32: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418cce45: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1418cce7d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x1418ccedd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2881;

    // 0x1418ccf17: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2941;

    // 0x1418ccf8f: cmp r8, r9
    *(bytes<0>*)<sym> = 0xefa60fbb1b454f9d;

    // 0x1418ccfa7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3175;

    // 0x1418ccfc0: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x523a57120014c90;

    // 0x1418ccfdd: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t213;
    *(uint8_t*)0x7fff001fedc6 = t214;
    *(uint8_t*)0x7fff001fedc5 = t215;
    *(uint8_t*)0x7fff001fedc4 = t216;
    *(uint8_t*)0x7fff001fedc3 = t217;
    *(uint8_t*)0x7fff001fedc2 = t218;
    *(uint8_t*)0x7fff001fedc1 = t219;
    *(uint64_t*)0x7fff001fedc0 = v3232;

    // 0x1418ccfee: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t220;
    *(uint8_t*)0x7fff001fedde = t221;
    *(uint8_t*)0x7fff001feddd = t222;
    *(uint8_t*)0x7fff001feddc = t223;
    *(uint8_t*)0x7fff001feddb = t224;
    *(uint8_t*)0x7fff001fedda = t225;
    *(uint8_t*)0x7fff001fedd9 = t226;
    *(uint64_t*)0x7fff001fedd8 = v3089;

    // 0x1418cd00e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3220;

    // 0x1418cd018: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x13;
    *(uint8_t*)0x7fff001fed76 = 0x2a;
    *(uint8_t*)0x7fff001fed75 = 0x44;
    *(uint8_t*)0x7fff001fed74 = 0x1c;
    *(uint8_t*)0x7fff001fed73 = 0xa4;
    *(uint8_t*)0x7fff001fed72 = 0x17;
    *(uint8_t*)0x7fff001fed71 = 0xc;
    *(uint64_t*)0x7fff001fed70 = v3330;

    // 0x1418cd023: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t227;
    *(uint8_t*)0x7fff001fed96 = t228;
    *(uint8_t*)0x7fff001fed95 = t229;
    *(uint8_t*)0x7fff001fed94 = t230;
    *(uint8_t*)0x7fff001fed93 = t231;
    *(uint8_t*)0x7fff001fed92 = t232;
    *(uint8_t*)0x7fff001fed91 = t233;
    *(uint64_t*)0x7fff001fed90 = v3343;

    // 0x1418cd02e: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t234;
    *(uint8_t*)0x7fff001fedb6 = t235;
    *(uint8_t*)0x7fff001fedb5 = t236;
    *(uint8_t*)0x7fff001fedb4 = t237;
    *(uint8_t*)0x7fff001fedb3 = t238;
    *(uint8_t*)0x7fff001fedb2 = t239;
    *(uint8_t*)0x7fff001fedb1 = t240;
    *(uint64_t*)0x7fff001fedb0 = v3356;

    // 0x1418cd03a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t241;
    *(uint8_t*)0x7fff001fedae = t242;
    *(uint8_t*)0x7fff001fedad = t243;
    *(uint8_t*)0x7fff001fedac = t244;
    *(uint8_t*)0x7fff001fedab = t245;
    *(uint8_t*)0x7fff001fedaa = t246;
    *(uint8_t*)0x7fff001feda9 = t247;
    *(uint64_t*)0x7fff001feda8 = v3371;

    // 0x1418cd048: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t248;
    *(uint8_t*)0x7fff001fed36 = t249;
    *(uint8_t*)0x7fff001fed35 = t250;
    *(uint8_t*)0x7fff001fed34 = t251;
    *(uint8_t*)0x7fff001fed33 = t252;
    *(uint8_t*)0x7fff001fed32 = t253;
    *(uint8_t*)0x7fff001fed31 = t254;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x1418cd056: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3397;

    // 0x1418cd064: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3410;

    // 0x1418cd072: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t255;
    *(uint8_t*)0x7fff001fee06 = t256;
    *(uint8_t*)0x7fff001fee05 = t257;
    *(uint8_t*)0x7fff001fee04 = t258;
    *(uint8_t*)0x7fff001fee03 = t259;
    *(uint8_t*)0x7fff001fee02 = t260;
    *(uint8_t*)0x7fff001fee01 = t261;
    *(uint64_t*)0x7fff001fee00 = v3423;

    // 0x1418cd07d: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t262;
    *(uint8_t*)0x7fff001fed26 = t263;
    *(uint8_t*)0x7fff001fed25 = t264;
    *(uint8_t*)0x7fff001fed24 = t265;
    *(uint8_t*)0x7fff001fed23 = t266;
    *(uint8_t*)0x7fff001fed22 = t267;
    *(uint8_t*)0x7fff001fed21 = t268;
    *(uint64_t*)0x7fff001fed20 = v3436;

    // 0x1418cd08b: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t269;
    *(uint8_t*)0x7fff001fed1e = t270;
    *(uint8_t*)0x7fff001fed1d = t271;
    *(uint8_t*)0x7fff001fed1c = t272;
    *(uint8_t*)0x7fff001fed1b = t273;
    *(uint8_t*)0x7fff001fed1a = t274;
    *(uint8_t*)0x7fff001fed19 = t275;
    *(uint64_t*)0x7fff001fed18 = v3449;

    // 0x1418cd099: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t276;
    *(uint8_t*)0x7fff001fedbe = t277;
    *(uint8_t*)0x7fff001fedbd = t278;
    *(uint8_t*)0x7fff001fedbc = t279;
    *(uint8_t*)0x7fff001fedbb = t280;
    *(uint8_t*)0x7fff001fedba = t281;
    *(uint8_t*)0x7fff001fedb9 = t282;
    *(uint64_t*)0x7fff001fedb8 = v3462;

    // 0x1418cd0a4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t283;
    *(uint8_t*)0x7fff001fed0e = t284;
    *(uint8_t*)0x7fff001fed0d = t285;
    *(uint8_t*)0x7fff001fed0c = t286;
    *(uint8_t*)0x7fff001fed0b = t287;
    *(uint8_t*)0x7fff001fed0a = t288;
    *(uint8_t*)0x7fff001fed09 = t289;
    *(uint64_t*)0x7fff001fed08 = v3475;

    // 0x1418cd0e4: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t290;

    // 0x1418cd0e8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t291;
    *(uint8_t*)0x7fff001fee16 = t292;
    *(uint8_t*)0x7fff001fee15 = t293;
    *(uint8_t*)0x7fff001fee14 = t294;
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint64_t*)0x7fff001fee10 = v3553;

    // 0x1418cd117: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3292;

    // 0x1418cd133: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t298;
    *(uint8_t*)0x7fff001fed16 = t299;
    *(uint8_t*)0x7fff001fed15 = t300;
    *(uint8_t*)0x7fff001fed14 = t301;
    *(uint8_t*)0x7fff001fed13 = t302;
    *(uint8_t*)0x7fff001fed12 = t303;
    *(uint8_t*)0x7fff001fed11 = t304;
    *(uint64_t*)0x7fff001fed10 = v3640;

    // 0x1418cd157: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2e = t306;
    *(uint8_t*)0x7fff001fee2d = t307;
    *(uint8_t*)0x7fff001fee2c = t308;
    *(uint8_t*)0x7fff001fee2b = t309;
    *(uint8_t*)0x7fff001fee2a = t310;
    *(uint8_t*)0x7fff001fee29 = t311;
    *(uint64_t*)0x7fff001fee28 = v3678;

    // 0x1418cd1d4: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x1418cd1ef: mov dword ptr [rbp - 0x50], r14d
    *(uint32_t*)0x7fff001fede0 = 0x8f888e4e;

    // 0x1418cd216: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3798;

    // 0x1418cd22c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3940;

    // 0x1418cd273: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x77;
    *(uint8_t*)0x7fff001fed56 = 0xfe;
    *(uint8_t*)0x7fff001fed55 = 0xfb;
    *(uint8_t*)0x7fff001fed54 = 0xfb;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0xc;
    *(uint64_t*)0x7fff001fed50 = v4024;

    // 0x1418cd28c: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xe9;
    *(uint8_t*)0x7fff001feda6 = 0x4a;
    *(uint8_t*)0x7fff001feda5 = 0xaa;
    *(uint8_t*)0x7fff001feda4 = 0x6a;
    *(uint8_t*)0x7fff001feda3 = 0x5e;
    *(uint8_t*)0x7fff001feda2 = 0x3d;
    *(uint8_t*)0x7fff001feda1 = 0xab;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1418cd296: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4071;

    // 0x1418cd3ec: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4121;

    // 0x1418cd3fc: cmp esi, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cd408: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cd478: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4677;

    // 0x1418cd4b3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4734;

    // 0x1418cd4bd: cmp eax, 0x68
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cd4d6: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cd525: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4419;

    // 0x1418cd5dc: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v4024;

    // 0x1418cd5ed: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5140;

    // 0x1418cd636: mov dword ptr [r11 + rax], ecx
    *(uint8_t*)0x7fff001fed63 = 0x8f;
    *(uint8_t*)0x7fff001fed62 = 0x88;
    *(uint8_t*)0x7fff001fed61 = 0x8e;
    *(uint8_t*)0x7fff001fed60 = 0x4e;
    *(uint32_t*)0x7fff001fed60 = 0x8f888e4e;

    // 0x1418cd81c: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5472;

    // 0x1418cd837: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xcccef55d59375949;

    // 0x1418cd86e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5905;

    // 0x1418cd8c9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xf9;
    *(uint8_t*)0x7fff001fedc6 = 0xce;
    *(uint8_t*)0x7fff001fedc5 = 0x50;
    *(uint8_t*)0x7fff001fedc4 = 0xe5;
    *(uint8_t*)0x7fff001fedc3 = 0xa2;
    *(uint8_t*)0x7fff001fedc2 = 0xdf;
    *(uint8_t*)0x7fff001fedc1 = 0xe7;
    *(uint64_t*)0x7fff001fedc0 = v6020;

    // 0x1418cda4f: movzx r9d, r9b
    *(bytes<0>*)<sym> = t312;
    *(bytes<0>*)<sym> = t313;

    // 0x1418cda8a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xd5;
    *(uint8_t*)0x7fff001fedd6 = 0x8c;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0xe3;
    *(uint8_t*)0x7fff001fedd3 = 0xe9;
    *(uint8_t*)0x7fff001fedd2 = 0x69;
    *(uint8_t*)0x7fff001fedd1 = 0x3c;
    *(uint64_t*)0x7fff001fedd0 = v6547;

    // 0x1418cda8e: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4980;

    // 0x1418cdb03: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t314;
    *(uint8_t*)0x7fff001fed96 = t315;
    *(uint8_t*)0x7fff001fed95 = t316;
    *(uint8_t*)0x7fff001fed94 = t317;
    *(uint8_t*)0x7fff001fed93 = t318;
    *(uint8_t*)0x7fff001fed92 = t319;
    *(uint8_t*)0x7fff001fed91 = t320;
    *(uint64_t*)0x7fff001fed90 = v6737;

    // 0x1418cdb47: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6394;

    // 0x1418cdb60: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6452;

    // 0x1418cdb78: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t321;
    *(uint8_t*)0x7fff001fee16 = t322;
    *(uint8_t*)0x7fff001fee15 = t323;
    *(uint8_t*)0x7fff001fee14 = t324;
    *(uint8_t*)0x7fff001fee13 = t325;
    *(uint8_t*)0x7fff001fee12 = t326;
    *(uint8_t*)0x7fff001fee11 = t327;
    *(uint64_t*)0x7fff001fee10 = v6456;

    // 0x1418cdbc3: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6536;

    // 0x1418cdbce: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t328;
    *(uint8_t*)0x7fff001fedbe = t329;
    *(uint8_t*)0x7fff001fedbd = t330;
    *(uint8_t*)0x7fff001fedbc = t331;
    *(uint8_t*)0x7fff001fedbb = t332;
    *(uint8_t*)0x7fff001fedba = t333;
    *(uint8_t*)0x7fff001fedb9 = t334;
    *(uint64_t*)0x7fff001fedb8 = v7023;

    // 0x1418cdc0c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x42;
    *(uint8_t*)0x7fff001fede6 = 0xa;
    *(uint8_t*)0x7fff001fede5 = 0x78;
    *(uint8_t*)0x7fff001fede4 = 0x25;
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0xfd;
    *(uint8_t*)0x7fff001fede1 = 0x68;
    *(uint64_t*)0x7fff001fede0 = v7108;

    // 0x1418cdc8e: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t335;
    *(uint8_t*)0x7fff001fedb6 = t336;
    *(uint8_t*)0x7fff001fedb5 = t337;
    *(uint8_t*)0x7fff001fedb4 = t338;
    *(uint8_t*)0x7fff001fedb3 = t339;
    *(uint8_t*)0x7fff001fedb2 = t340;
    *(uint8_t*)0x7fff001fedb1 = t341;
    *(uint64_t*)0x7fff001fedb0 = v7248;

    // 0x1418cdc9d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t342;
    *(uint8_t*)0x7fff001fedce = t343;
    *(uint8_t*)0x7fff001fedcd = t344;
    *(uint8_t*)0x7fff001fedcc = t345;
    *(uint8_t*)0x7fff001fedcb = t346;
    *(uint8_t*)0x7fff001fedca = t347;
    *(uint8_t*)0x7fff001fedc9 = t348;
    *(uint64_t*)0x7fff001fedc8 = v7277;

    // 0x1418cdccd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t349;
    *(uint8_t*)0x7fff001fedae = t350;
    *(uint8_t*)0x7fff001fedad = t351;
    *(uint8_t*)0x7fff001fedac = t352;
    *(uint8_t*)0x7fff001fedab = t353;
    *(uint8_t*)0x7fff001fedaa = t354;
    *(uint8_t*)0x7fff001feda9 = t355;
    *(uint64_t*)0x7fff001feda8 = v7333;

    // 0x1418cdd0b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t356;
    *(uint8_t*)0x7fff001fedde = t357;
    *(uint8_t*)0x7fff001feddd = t358;
    *(uint8_t*)0x7fff001feddc = t359;
    *(uint8_t*)0x7fff001feddb = t360;
    *(uint8_t*)0x7fff001fedda = t361;
    *(uint8_t*)0x7fff001fedd9 = t362;
    *(uint64_t*)0x7fff001fedd8 = v7377;

    // 0x1418cdd2f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v7427;

    // 0x1418cdd7a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cdd82: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1418cddb5: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cddc1: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cddd3: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x1418cdde1: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0xde;
    *(uint8_t*)0x7fff001fee44 = 0xe3;
    *(uint8_t*)0x7fff001fee43 = 0xe9;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x3c;
    *(uint64_t*)0x7fff001fee40 = v7702;

    // 0x1418cddeb: mov qword ptr [rsi + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v7715;

    // 0x1418cddf3: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v7728;

    // 0x1418cddfb: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t384;
    *(uint8_t*)0x7fff001fee8e = t385;
    *(uint8_t*)0x7fff001fee8d = t386;
    *(uint8_t*)0x7fff001fee8c = t387;
    *(uint8_t*)0x7fff001fee8b = t388;
    *(uint8_t*)0x7fff001fee8a = t389;
    *(uint8_t*)0x7fff001fee89 = t390;
    *(uint64_t*)0x7fff001fee88 = v7741;

    // 0x1418cde06: mov qword ptr [rsi + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t391;
    *(uint8_t*)0x7fff001fee96 = t392;
    *(uint8_t*)0x7fff001fee95 = t393;
    *(uint8_t*)0x7fff001fee94 = t394;
    *(uint8_t*)0x7fff001fee93 = t395;
    *(uint8_t*)0x7fff001fee92 = t396;
    *(uint8_t*)0x7fff001fee91 = t397;
    *(uint64_t*)0x7fff001fee90 = v7754;

    // 0x1418cde0a: mov qword ptr [rsi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t398;
    *(uint8_t*)0x7fff001feece = t399;
    *(uint8_t*)0x7fff001feecd = t400;
    *(uint8_t*)0x7fff001feecc = t401;
    *(uint8_t*)0x7fff001feecb = t402;
    *(uint8_t*)0x7fff001feeca = t403;
    *(uint8_t*)0x7fff001feec9 = t404;
    *(uint64_t*)0x7fff001feec8 = v7364;

    // 0x1418cde1e: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x1418cdebe: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v8040;

    // 0x1418cdf18: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8146;

    // 0x1418cdff3: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
    *(uint64_t*)0x7fff001fef40 = v8422;

    // 0x1418ce054: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8511;

    // 0x1418ce0ca: mov qword ptr [r8 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v8637;

    // 0x1418ce132: mov qword ptr [r8 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t426;
    *(uint8_t*)0x7fff001fefb6 = t427;
    *(uint8_t*)0x7fff001fefb5 = t428;
    *(uint8_t*)0x7fff001fefb4 = t429;
    *(uint8_t*)0x7fff001fefb3 = t430;
    *(uint8_t*)0x7fff001fefb2 = t431;
    *(uint8_t*)0x7fff001fefb1 = t432;
    *(uint64_t*)0x7fff001fefb0 = v8788;

    // 0x1418ce1a4: mov qword ptr [rcx + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v8894;

    // 0x1418ce1b5: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8915;

    // 0x1418ce1bc: mov qword ptr [r8 + 0x1a8], r11
    *(uint64_t*)0x7fff001fefe8 = v8813;

    // 0x140440cf3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140440cf8;

    // 0x140440d00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140440d04;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t433;
    *(uint8_t*)0x7fff001feff6 = t434;
    *(uint8_t*)0x7fff001feff5 = t435;
    *(uint8_t*)0x7fff001feff4 = t436;
    *(uint8_t*)0x7fff001feff3 = t437;
    *(uint8_t*)0x7fff001feff2 = t438;
    *(uint8_t*)0x7fff001feff1 = t439;
    *(uint64_t*)0x7fff001feff0 = v9101;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t440;
    *(uint8_t*)0x7fff001fefee = t441;
    *(uint8_t*)0x7fff001fefed = t442;
    *(uint8_t*)0x7fff001fefec = t443;
    *(uint8_t*)0x7fff001fefeb = t444;
    *(uint8_t*)0x7fff001fefea = t445;
    *(uint8_t*)0x7fff001fefe9 = t446;
    *(uint64_t*)0x7fff001fefe8 = v9109;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t447;
    *(uint8_t*)0x7fff001fefe6 = t448;
    *(uint8_t*)0x7fff001fefe5 = t449;
    *(uint8_t*)0x7fff001fefe4 = t450;
    *(uint8_t*)0x7fff001fefe3 = t451;
    *(uint8_t*)0x7fff001fefe2 = t452;
    *(uint8_t*)0x7fff001fefe1 = t453;
    *(uint64_t*)0x7fff001fefe0 = v9141;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t454;
    *(uint8_t*)0x7fff001fefde = t455;
    *(uint8_t*)0x7fff001fefdd = t456;
    *(uint8_t*)0x7fff001fefdc = t457;
    *(uint8_t*)0x7fff001fefdb = t458;
    *(uint8_t*)0x7fff001fefda = t459;
    *(uint8_t*)0x7fff001fefd9 = t460;
    *(uint64_t*)0x7fff001fefd8 = v9139;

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
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;
```
