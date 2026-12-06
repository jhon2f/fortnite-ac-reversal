# Devirtualized pseudocode — chain driver_14048d642

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048d642` |
| seed | `0x7e81ad87e2482fda` |
| insns_emulated | `3916` |
| expected_insns | `1096` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e20ee417b3f2d7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1087 |
| raw mem_writes | 6729 |
| stmts after lifting | 2476 |
| constant-only writes before fold | 1450 |
| constant-only writes after fold  | 1450 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 849 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e20ee417b3dda7
   rcx = 0xa991e937b476d3ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc3e20ee417b3f2d9
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2895)
    t2 = (v2940 - v2910)
    t3 = (v2950 + v2942)
    t4 = (v3304 - v3302)
    t5 = (v2910 + v3306)
    t6 = (v3322 + v3314)
    t7 = (v3371 + v3306)
    t8 = (v3380 - v3346)
    t9 = (v3396 + v3388)
   t10 = (v3346 + v3302)
   t11 = (v3638 + v3306)
   t12 = (v3647 - v3655)
   t13 = (v3667 + v3659)
   t14 = (v4058 + v4050)
   t15 = (v4189 - v4197)
   t16 = (v4041 + v4197)
   t17 = (v4227 + v4215)
   t18 = (v5248 * v3448)
   t19 = (v5256 ^ v5254)
   t20 = (v5258 * v5254)
   t21 = (v5269 >> 0x3c)
   t22 = (v5278 >> 0x28)
   t23 = zext<?>(v5291)
   t24 = (v5284 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t25 = (v5294 ^ v5265)
   t26 = (v5301 * v5254)
   t27 = (v5314 ^ v5312)
   t28 = (v5316 * v5312)
   t29 = (v5327 >> 0x3c)
   t30 = (v5336 >> 0x28)
   t31 = zext<?>(v5347)
   t32 = (v5340 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
   t33 = (v5350 ^ v5323)
   t34 = (v5357 * v5312)
   t35 = (v5308 ^ v5364)
   t36 = (v5375 ^ v5368)
   t37 = (v5386 ^ v5384)
   t38 = (v5388 * v5384)
   t39 = (v5399 >> 0x3c)
   t40 = (v5408 >> 0x28)
   t41 = zext<?>(v5419)
   t42 = (v5412 >> (zext<64>(extract<7:0>(v5401)) & 0x3f))
   t43 = (v5422 ^ v5395)
   t44 = (v5429 * v5384)
   t45 = (v5436 ^ v5364)
   t46 = (v5447 ^ v5440)
   t47 = (v5449 | v5377)
   t48 = concat(extract<63:8>(v5572), ((v5577 == 1) ? 0x1 : 0x0))
   t49 = (v5583 ^ v5581)
   t50 = (v5585 * v5581)
   t51 = (v5596 >> 0x3c)
   t52 = (v5605 >> 0x28)
   t53 = zext<?>(v5616)
   t54 = (v5609 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
   t55 = (v5619 ^ v5592)
   t56 = (v5626 * v5581)
   t57 = concat(0x0, (0x1 & ((v5577 == 1) ? 0x1 : 0x0)))
   t58 = (v5633 ^ v5364)
   t59 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5673)
   t61 = (v5250 ^ v5676)
   t62 = (v5678 * v5676)
   t63 = (v5689 >> 0x3c)
   t64 = (v5698 >> 0x28)
   t65 = zext<?>(v5709)
   t66 = (v5702 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
   t67 = zext<?>(v5719)
   t68 = (v5712 ^ v5685)
   t69 = (v5738 * v5676)
   t70 = (v5745 ^ v5364)
   t71 = (v5769 - v5488)
   t72 = (v5795 + v5787)
   t73 = (v5797 * v5720)
   t74 = (v5885 + v5512)
   t75 = (v5906 - v5898)
   t76 = (v6389 - v5870)
   t77 = (v6397 - v6093)
   t78 = (v6413 + v6405)
   t79 = (v6425 + v5885)
   t80 = (v6433 + v6093)
   t81 = (v6449 + v6441)
   t82 = (v6524 * v6526)
   t83 = (v6545 * v6526)
   t84 = (v6558 * v6556)
   t85 = (v6560 + v6528)
   t86 = (v6572 * v6526)
   t87 = (v6552 * v6522)
   t88 = (v6526 * v6556)
   t89 = (v6578 + v6586)
   t90 = (v6590 + v6586)
   t91 = (v6564 + v6612)
   t92 = (v6602 - v6612)
   t93 = -(v6661)
   t94 = (v6677 * v6661)
   t95 = (v6679 - v6673)
   t96 = (v6683 * v6538)
   t97 = (v6691 + v6673)
   t98 = (v6661 + v6695)
   t99 = -(v6695)
  t100 = (v6739 + v6703)
  t101 = (v6762 - v6764)
  t102 = (v6780 * v6764)
  t103 = (v6786 * v6764)
  t104 = (v6774 + v6764)
  t105 = (v6782 - v6774)
  t106 = (v6788 - v6806)
  t107 = (v6822 * v6536)
  t108 = (v6806 + v6830)
  t109 = (v6814 + v6830)
  t110 = -(v6834)
  t111 = (v6842 + v6858)
  t112 = (v6929 | v6538)
  t113 = (v6936 * v6889)
  t114 = (v6943 + v6949)
  t115 = -(v7187)
  t116 = (v7207 * v7187)
  t117 = (v7209 - v7203)
  t118 = (v7213 * v6538)
  t119 = (v7187 + v7203)
  t120 = (v7203 + v7221)
  t121 = (v7221 + v7225)
  t122 = (v7191 - v7233)
  t123 = (v7233 + v7257)
  t124 = (v7241 + v7257)
  t125 = -(v7261)
  t126 = (v5749 + v6329)
  t127 = (v7349 - v7321)
  t128 = (v7367 + v7359)
  t129 = (v7369 * v5720)
  t130 = (v7393 + v7409)
  t131 = (v7401 - v7409)
  t132 = (v7429 + v7421)
  t133 = (v7451 + v2895)
  t134 = (v7461 - v7453)
  t135 = (v7473 + v7463)
  t136 = (v7495 - v7487)
  t137 = (v7505 + v7487)
  t138 = (v7507 + v7515)
  t139 = (v8013 * v5720)
  t140 = (v8003 - v8021)
  t141 = (v8033 + v8025)
  t142 = (v8025 - v8043)
  t143 = (v8055 + v8047)
  t144 = (v8093 + v8021)
  t145 = (v8101 + v8043)
  t146 = (v8125 + v8117)
  t147 = (v8127 + v7640)
  t148 = (v8363 * v8361)
  t149 = (v8369 >> 0x20)
  t150 = (v8378 >> 0x3c)
  t151 = (v8371 >> (zext<64>(extract<7:0>(v8380)) & 0x3f))
  t152 = (v8387 ^ v8365)
  t153 = (v8394 * v8361)
  t154 = (v8401 ^ v8353)
  t155 = (v8359 * v8405)
  t156 = (v8353 ^ v8357)
  t157 = (v8426 ^ v8422)
  t158 = (v8405 * v8355)
  t159 = (v8444 - v8440)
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
  t244 = extract<63:56>(v2895)
  t245 = extract<55:48>(v2895)
  t246 = extract<47:40>(v2895)
  t247 = extract<39:32>(v2895)
  t248 = extract<31:24>(v2895)
  t249 = extract<23:16>(v2895)
  t250 = extract<15:8>(v2895)
  t251 = extract<63:56>(v2921)
  t252 = extract<55:48>(v2921)
  t253 = extract<47:40>(v2921)
  t254 = extract<39:32>(v2921)
  t255 = extract<31:24>(v2921)
  t256 = extract<23:16>(v2921)
  t257 = extract<15:8>(v2921)
  t258 = extract<63:56>(v3435)
  t259 = extract<55:48>(v3435)
  t260 = extract<47:40>(v3435)
  t261 = extract<39:32>(v3435)
  t262 = extract<31:24>(v3435)
  t263 = extract<23:16>(v3435)
  t264 = extract<15:8>(v3435)
  t265 = extract<63:56>(v3448)
  t266 = extract<55:48>(v3448)
  t267 = extract<47:40>(v3448)
  t268 = extract<39:32>(v3448)
  t269 = extract<31:24>(v3448)
  t270 = extract<23:16>(v3448)
  t271 = extract<15:8>(v3448)
  t272 = extract<63:56>(v3500)
  t273 = extract<55:48>(v3500)
  t274 = extract<47:40>(v3500)
  t275 = extract<39:32>(v3500)
  t276 = extract<31:24>(v3500)
  t277 = extract<23:16>(v3500)
  t278 = extract<15:8>(v3500)
  t279 = extract<63:56>(v3539)
  t280 = extract<55:48>(v3539)
  t281 = extract<47:40>(v3539)
  t282 = extract<39:32>(v3539)
  t283 = extract<31:24>(v3539)
  t284 = extract<23:16>(v3539)
  t285 = extract<15:8>(v3539)
  t286 = extract<63:56>(v4235)
  t287 = extract<55:48>(v4235)
  t288 = extract<47:40>(v4235)
  t289 = extract<39:32>(v4235)
  t290 = extract<31:24>(v4235)
  t291 = extract<23:16>(v4235)
  t292 = extract<15:8>(v4235)
  t293 = extract<31:0>(v5271)
  t294 = extract<31:0>(v5329)
  t295 = extract<31:0>(v5401)
  t296 = extract<31:0>(v5598)
  t297 = (v5644 - v5651)
  t298 = (0x1 & ((v5577 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v5672)
  t300 = extract<31:0>(v5691)
  t301 = (extract<31:0>(v5670) & v5673)
  t302 = extract<63:56>(v5720)
  t303 = extract<55:48>(v5720)
  t304 = extract<47:40>(v5720)
  t305 = extract<39:32>(v5720)
  t306 = extract<31:24>(v5719)
  t307 = extract<23:16>(v5719)
  t308 = extract<15:8>(v5719)
  t309 = extract<63:56>(v5749)
  t310 = extract<55:48>(v5749)
  t311 = extract<47:40>(v5749)
  t312 = extract<39:32>(v5749)
  t313 = extract<31:24>(v5749)
  t314 = extract<23:16>(v5749)
  t315 = extract<15:8>(v5749)
  t316 = extract<63:56>(v5870)
  t317 = extract<55:48>(v5870)
  t318 = extract<47:40>(v5870)
  t319 = extract<39:32>(v5870)
  t320 = extract<31:24>(v5870)
  t321 = extract<23:16>(v5870)
  t322 = extract<15:8>(v5870)
  t323 = extract<63:56>(v5885)
  t324 = extract<55:48>(v5885)
  t325 = extract<47:40>(v5885)
  t326 = extract<39:32>(v5885)
  t327 = extract<31:24>(v5885)
  t328 = extract<23:16>(v5885)
  t329 = extract<15:8>(v5885)
  t330 = extract<63:56>((v5749 + v6329))
  t331 = extract<55:48>((v5749 + v6329))
  t332 = extract<47:40>((v5749 + v6329))
  t333 = extract<39:32>((v5749 + v6329))
  t334 = extract<31:24>((v5749 + v6329))
  t335 = extract<23:16>((v5749 + v6329))
  t336 = extract<15:8>((v5749 + v6329))
  t337 = extract<63:56>(v6463)
  t338 = extract<55:48>(v6463)
  t339 = extract<47:40>(v6463)
  t340 = extract<39:32>(v6463)
  t341 = extract<31:24>(v6463)
  t342 = extract<23:16>(v6463)
  t343 = extract<15:8>(v6463)
  t344 = extract<63:56>(v6636)
  t345 = extract<55:48>(v6636)
  t346 = extract<47:40>(v6636)
  t347 = extract<39:32>(v6636)
  t348 = extract<31:24>(v6636)
  t349 = extract<23:16>(v6636)
  t350 = extract<15:8>(v6636)
  t351 = extract<63:56>(v6743)
  t352 = extract<55:48>(v6743)
  t353 = extract<47:40>(v6743)
  t354 = extract<39:32>(v6743)
  t355 = extract<31:24>(v6743)
  t356 = extract<23:16>(v6743)
  t357 = extract<15:8>(v6743)
  t358 = extract<63:56>(v6862)
  t359 = extract<55:48>(v6862)
  t360 = extract<47:40>(v6862)
  t361 = extract<39:32>(v6862)
  t362 = extract<31:24>(v6862)
  t363 = extract<23:16>(v6862)
  t364 = extract<15:8>(v6862)
  t365 = extract<63:56>(v7640)
  t366 = extract<55:48>(v7640)
  t367 = extract<47:40>(v7640)
  t368 = extract<39:32>(v7640)
  t369 = extract<31:24>(v7640)
  t370 = extract<23:16>(v7640)
  t371 = extract<15:8>(v7640)
  t372 = extract<63:56>(v7653)
  t373 = extract<55:48>(v7653)
  t374 = extract<47:40>(v7653)
  t375 = extract<39:32>(v7653)
  t376 = extract<31:24>(v7653)
  t377 = extract<23:16>(v7653)
  t378 = extract<15:8>(v7653)
  t379 = extract<63:56>(v7666)
  t380 = extract<55:48>(v7666)
  t381 = extract<47:40>(v7666)
  t382 = extract<39:32>(v7666)
  t383 = extract<31:24>(v7666)
  t384 = extract<23:16>(v7666)
  t385 = extract<15:8>(v7666)
  t386 = extract<63:56>(v7679)
  t387 = extract<55:48>(v7679)
  t388 = extract<47:40>(v7679)
  t389 = extract<39:32>(v7679)
  t390 = extract<31:24>(v7679)
  t391 = extract<23:16>(v7679)
  t392 = extract<15:8>(v7679)
  t393 = extract<63:56>(v6953)
  t394 = extract<55:48>(v6953)
  t395 = extract<47:40>(v6953)
  t396 = extract<39:32>(v6953)
  t397 = extract<31:24>(v6953)
  t398 = extract<23:16>(v6953)
  t399 = extract<15:8>(v6953)
  t400 = extract<63:56>(v7291)
  t401 = extract<55:48>(v7291)
  t402 = extract<47:40>(v7291)
  t403 = extract<39:32>(v7291)
  t404 = extract<31:24>(v7291)
  t405 = extract<23:16>(v7291)
  t406 = extract<15:8>(v7291)
  t407 = extract<63:56>(v7443)
  t408 = extract<55:48>(v7443)
  t409 = extract<47:40>(v7443)
  t410 = extract<39:32>(v7443)
  t411 = extract<31:24>(v7443)
  t412 = extract<23:16>(v7443)
  t413 = extract<15:8>(v7443)
  t414 = extract<63:56>(v7519)
  t415 = extract<55:48>(v7519)
  t416 = extract<47:40>(v7519)
  t417 = extract<39:32>(v7519)
  t418 = extract<31:24>(v7519)
  t419 = extract<23:16>(v7519)
  t420 = extract<15:8>(v7519)
  t421 = extract<63:56>(v8205)
  t422 = extract<55:48>(v8205)
  t423 = extract<47:40>(v8205)
  t424 = extract<39:32>(v8205)
  t425 = extract<31:24>(v8205)
  t426 = extract<23:16>(v8205)
  t427 = extract<15:8>(v8205)
  t428 = extract<63:56>(v8181)
  t429 = extract<55:48>(v8181)
  t430 = extract<47:40>(v8181)
  t431 = extract<39:32>(v8181)
  t432 = extract<31:24>(v8181)
  t433 = extract<23:16>(v8181)
  t434 = extract<15:8>(v8181)
  t435 = extract<63:56>(v8203)
  t436 = extract<55:48>(v8203)
  t437 = extract<47:40>(v8203)
  t438 = extract<39:32>(v8203)
  t439 = extract<31:24>(v8203)
  t440 = extract<23:16>(v8203)
  t441 = extract<15:8>(v8203)
  t442 = extract<63:56>(v8189)
  t443 = extract<55:48>(v8189)
  t444 = extract<47:40>(v8189)
  t445 = extract<39:32>(v8189)
  t446 = extract<31:24>(v8189)
  t447 = extract<23:16>(v8189)
  t448 = extract<15:8>(v8189)
  t449 = extract<63:56>(v8221)
  t450 = extract<55:48>(v8221)
  t451 = extract<47:40>(v8221)
  t452 = extract<39:32>(v8221)
  t453 = extract<31:24>(v8221)
  t454 = extract<23:16>(v8221)
  t455 = extract<15:8>(v8221)
  t456 = extract<63:56>(v8211)
  t457 = extract<55:48>(v8211)
  t458 = extract<47:40>(v8211)
  t459 = extract<39:32>(v8211)
  t460 = extract<31:24>(v8211)
  t461 = extract<23:16>(v8211)
  t462 = extract<15:8>(v8211)
  t463 = extract<63:56>(v8219)
  t464 = extract<55:48>(v8219)
  t465 = extract<47:40>(v8219)
  t466 = extract<39:32>(v8219)
  t467 = extract<31:24>(v8219)
  t468 = extract<23:16>(v8219)
  t469 = extract<15:8>(v8219)
  t470 = extract<7:0>(v8446)
  t471 = (0x2 * extract<7:0>(v8446))
  t472 = (0x3 * extract<7:0>(v8446))
  t473 = (0x4 * extract<7:0>(v8446))
  t474 = (0x5 * extract<7:0>(v8446))
  t475 = (0x6 * extract<7:0>(v8446))
  t476 = (0x7 * extract<7:0>(v8446))
  t477 = (0x8 * extract<7:0>(v8446))
  t478 = (0x9 * extract<7:0>(v8446))
  t479 = (0xa * extract<7:0>(v8446))
  t480 = (0xb * extract<7:0>(v8446))
  t481 = (0xc * extract<7:0>(v8446))
  t482 = (0xd * extract<7:0>(v8446))
  t483 = (0xe * extract<7:0>(v8446))
  t484 = (0xf * extract<7:0>(v8446))
  t485 = (0x10 * extract<7:0>(v8446))
  t486 = (0x11 * extract<7:0>(v8446))
  t487 = (0x12 * extract<7:0>(v8446))
  t488 = (0x13 * extract<7:0>(v8446))
  t489 = (0x14 * extract<7:0>(v8446))
  t490 = (0x15 * extract<7:0>(v8446))
  t491 = (0x16 * extract<7:0>(v8446))
  t492 = (0x17 * extract<7:0>(v8446))
  t493 = (0x18 * extract<7:0>(v8446))
  t494 = (0x19 * extract<7:0>(v8446))
  t495 = (0x1a * extract<7:0>(v8446))
  t496 = (0x1b * extract<7:0>(v8446))
  t497 = (0x1c * extract<7:0>(v8446))
  t498 = (0x1d * extract<7:0>(v8446))
  t499 = (0x1e * extract<7:0>(v8446))
  t500 = (0x1f * extract<7:0>(v8446))
  t501 = (0x20 * extract<7:0>(v8446))
  t502 = (0x21 * extract<7:0>(v8446))
  t503 = (0x22 * extract<7:0>(v8446))
  t504 = (0x23 * extract<7:0>(v8446))
  t505 = (0x24 * extract<7:0>(v8446))
  t506 = (0x25 * extract<7:0>(v8446))
  t507 = (0x26 * extract<7:0>(v8446))
  t508 = (0x27 * extract<7:0>(v8446))
  t509 = (0x28 * extract<7:0>(v8446))
  t510 = (0x29 * extract<7:0>(v8446))
  t511 = (0x2a * extract<7:0>(v8446))
  t512 = (0x2b * extract<7:0>(v8446))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14216163f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14169c33c: mov rbp, rsp
    rbp = v2809;

    // 0x14169c346: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14169c34e: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x14169c382: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14169c3a2: mov rcx, r10
    rcx = v2917;

    // 0x14169c3a5: sub rcx, rax
    rcx = t1;

    // 0x14169c3ac: mov rax, rcx
    rax = v2921;

    // 0x14169c3af: sub rax, rdi
    rax = t2;

    // 0x14169c3bc: add r11, rax
    r11 = t3;

    // 0x14169c3c9: mov r8, rsi
    r8 = v2831;

    // 0x14169c3cc: xor r8, r14
    r8 = v2960;

    // 0x14169c3d3: mov rdx, r8
    rdx = v2971;

    // 0x14169c3e4: mov rax, r9
    rax = v2833;

    // 0x14169c3ed: mov rbx, r8
    rbx = v2971;

    // 0x14169c408: mov r13, rsi
    r13 = v2831;

    // 0x14169c40b: xor r13, r15
    r13 = v3041;

    // 0x14169c412: mov rdx, r13
    rdx = v3052;

    // 0x14169c419: mov r8, r13
    r8 = v3052;

    // 0x14169c43f: mov r15, rsi
    r15 = v2831;

    // 0x14169c449: xor r15, r14
    r15 = v3107;

    // 0x14169c450: mov rdx, r15
    rdx = v3129;

    // 0x14169c457: mov r13, r15
    r13 = v3129;

    // 0x14169c49b: mov r15, rsi
    r15 = v2831;

    // 0x14169c49e: xor r15, r14
    r15 = v3214;

    // 0x14169c4a5: mov rdx, r15
    rdx = v3225;

    // 0x14169c4ac: mov r13, r15
    r13 = v3225;

    // 0x14169c4e2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2895;

    // 0x14169c4e6: sub rcx, r14
    rcx = t4;

    // 0x14169c4e9: add rdi, rcx
    rdi = t5;

    // 0x14169c4f6: add rdx, rdi
    rdx = t6;

    // 0x14169c4fd: add rdx, r11
    rdx = v3324;

    // 0x14169c500: mov r8, qword ptr [rbp - 8]
    r8 = v2882;

    // 0x14169c504: imul rdx, r8
    rdx = v3336;

    // 0x14169c529: mov r15, rax
    r15 = v2997;

    // 0x14169c52c: add rdi, rcx
    rdi = t7;

    // 0x14169c52f: sub rdi, rdx
    rdi = t8;

    // 0x14169c53c: add rbx, rdi
    rbx = t9;

    // 0x14169c53f: add rdx, r14
    rdx = t10;

    // 0x14169c542: imul rbx, r11
    rbx = v3398;

    // 0x14169c546: mov rdi, r11
    rdi = v3367;

    // 0x14169c549: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x14169c550: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x14169c55a: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x14169c562: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x14169c572: mov rsi, qword ptr [rax + 0xa8]
    rsi = v2315;

    // 0x14169c57d: mov rsi, qword ptr [rax + 0xc0]
    rsi = v2390;

    // 0x14169c58b: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x14169c5b5: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x14169c5c3: mov rsi, qword ptr [rax + 0x198]
    rsi = v2729;

    // 0x14169c5d1: mov rsi, qword ptr [rax + 0x1a0]
    rsi = v2742;

    // 0x14169c5df: mov rax, qword ptr [rax + 0x1a8]
    rax = v2755;

    // 0x14169c5f8: mov rdx, rax
    rdx = v3591;

    // 0x14169c5fe: mov rbx, r10
    rbx = v2917;

    // 0x14169c601: sub rbx, rax
    rbx = v3614;

    // 0x14169c608: add rbx, rdx
    rbx = v3606;

    // 0x14169c618: mov r11, r15
    r11 = v3378;

    // 0x14169c61b: add rdx, rcx
    rdx = t11;

    // 0x14169c61e: imul rbx, r8
    rbx = v3628;

    // 0x14169c622: sub rdx, rbx
    rdx = t12;

    // 0x14169c62f: add rcx, rdx
    rcx = t13;

    // 0x14169c639: imul rcx, rdi
    rcx = v3669;

    // 0x14169c659: mov rcx, rax
    rcx = v3700;

    // 0x14169c66b: or rcx, rdx
    rcx = v3717;

    // 0x14169c675: mov rdx, r14
    rdx = v3302;

    // 0x14169c67b: add rcx, r10
    rcx = v3756;

    // 0x14169c67e: sub rdx, r10
    rdx = v3777;

    // 0x14169c681: mov rax, qword ptr [rbp - 0x50]
    rax = v2852;

    // 0x14169c685: or rax, rdi
    rax = v3418;

    // 0x14169c68c: imul rdx, rax
    rdx = v3793;

    // 0x14169c69d: mov r15, rsi
    r15 = v3825;

    // 0x14169c6a0: xor r15, r14
    r15 = v3827;

    // 0x14169c6a7: mov rdx, r15
    rdx = v3838;

    // 0x14169c6ae: mov rbx, r15
    rbx = v3838;

    // 0x14169c6cd: mov r13, rsi
    r13 = v3825;

    // 0x14169c6d0: xor r13, r14
    r13 = v3882;

    // 0x14169c6d7: mov rdx, r13
    rdx = v3893;

    // 0x14169c6de: mov r15, r13
    r15 = v3893;

    // 0x14169c70d: mov rdx, rsi
    rdx = v3825;

    // 0x14169c717: xor rdx, r14
    rdx = v3953;

    // 0x14169c71e: mov rax, rdx
    rax = v3975;

    // 0x14169c725: mov r15, rdx
    r15 = v3975;

    // 0x14169c768: mov r8, qword ptr [rbp - 0x10]
    r8 = v2921;

    // 0x14169c76c: add r8, r14
    r8 = t14;

    // 0x14169c783: xor rsi, r10
    rsi = v4084;

    // 0x14169c78a: mov rax, rsi
    rax = v4093;

    // 0x14169c791: mov r13, rsi
    r13 = v4093;

    // 0x14169c7d6: mov rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x14169c7da: sub r14, rax
    r14 = t15;

    // 0x14169c7dd: sub r14, r8
    r14 = v4199;

    // 0x14169c7e0: imul r14, qword ptr [rbp - 0x38]
    r14 = v4207;

    // 0x14169c7e5: add rdi, rax
    rdi = t16;

    // 0x14169c7e8: add rdi, r8
    rdi = v4219;

    // 0x14169c7eb: add rdi, r14
    rdi = t17;

    // 0x14169c7ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3474;

    // 0x14169c816: mov rbx, rax
    rbx = v4283;

    // 0x14169c826: mov rdi, r11
    rdi = v3645;

    // 0x14169c84e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3461;

    // 0x14169c852: mov r9, r11
    r9 = v4335;

    // 0x14169c85c: mov rsi, r9
    rsi = v4346;

    // 0x14169c865: mov r13, rdi
    r13 = v4302;

    // 0x14169c86f: mov r8, r9
    r8 = v4346;

    // 0x14169c87c: xor r8, r9
    r8 = v4346;

    // 0x14169c88d: mov rax, r11
    rax = v4335;

    // 0x14169c897: mov rsi, rax
    rsi = v4423;

    // 0x14169c89e: mov rdi, rax
    rdi = v4423;

    // 0x14169c8b8: mov r9, r11
    r9 = v4335;

    // 0x14169c8bb: mov r14, r11
    r14 = v4335;

    // 0x14169c8c5: mov rsi, r9
    rsi = v4476;

    // 0x14169c8cc: mov r11, r9
    r11 = v4476;

    // 0x14169c8f1: mov r9, r14
    r9 = v4467;

    // 0x14169c8fb: mov rsi, r9
    rsi = v4542;

    // 0x14169c902: mov r10, r9
    r10 = v4542;

    // 0x14169c933: imul rbx, qword ptr [rbp - 0x18]
    rbx = v4291;

    // 0x14169c968: mov r9, r14
    r9 = v4467;

    // 0x14169c972: mov rsi, r9
    rsi = v4681;

    // 0x14169c979: mov r10, r9
    r10 = v4681;

    // 0x14169c9a7: mov r14, rax
    r14 = v4746;

    // 0x14169c9b8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3578;

    // 0x14169c9bf: mov rax, rdi
    rax = v4768;

    // 0x14169c9c9: mov rsi, rax
    rsi = v4779;

    // 0x14169c9d0: mov r8, rax
    r8 = v4779;

    // 0x14169c9ea: mov r9, rdi
    r9 = v4768;

    // 0x14169c9f4: mov rsi, r9
    rsi = v4830;

    // 0x14169c9fb: mov r10, r9
    r10 = v4830;

    // 0x14169ca3d: mov r8, rdi
    r8 = v4768;

    // 0x14169ca47: mov rsi, r8
    rsi = v4929;

    // 0x14169ca4e: mov r9, r8
    r9 = v4929;

    // 0x14169ca90: mov r8, rdi
    r8 = v4768;

    // 0x14169ca9a: mov rsi, r8
    rsi = v5036;

    // 0x14169caa1: mov r9, r8
    r9 = v5036;

    // 0x14169caae: xor r9, r8
    r9 = v5036;

    // 0x14169cadb: mov r8, rax
    r8 = v5121;

    // 0x14169caec: mov r9, rdi
    r9 = v4768;

    // 0x14169caf6: mov rsi, r9
    rsi = v5152;

    // 0x14169cafd: mov rdi, r9
    rdi = v5152;

    // 0x14169cb18: mov rax, rdi
    rax = v5196;

    // 0x14169cb1b: sub rax, r11
    rax = v5214;

    // 0x14169cb2f: add rdi, r11
    rdi = v4878;

    // 0x14169cb40: imul r14, qword ptr [rbp - 0x48]
    r14 = t18;

    // 0x14169cb4f: mov r9, r14
    r9 = v5250;

    // 0x14169cb52: xor r9, rax
    r9 = t19;

    // 0x14169cb55: imul r9, rax
    r9 = t20;

    // 0x14169cb59: mov rdx, r9
    rdx = v5265;

    // 0x14169cb5c: shr rdx, 0x3c
    rdx = t21;

    // 0x14169cb60: mov r15, r9
    r15 = v5265;

    // 0x14169cb6a: shr r15, cl
    r15 = t22;

    // 0x14169cb6d: mov ecx, edx
    rcx = t23;

    // 0x14169cb6f: shr r15, cl
    r15 = t24;

    // 0x14169cb72: xor r15, r9
    r15 = t25;

    // 0x14169cb75: imul r15, rax
    r15 = t26;

    // 0x14169cb83: mov r9, r14
    r9 = v5250;

    // 0x14169cb86: xor r9, rax
    r9 = t27;

    // 0x14169cb89: imul r9, rax
    r9 = t28;

    // 0x14169cb8d: mov rdx, r9
    rdx = v5323;

    // 0x14169cb90: shr rdx, 0x3c
    rdx = t29;

    // 0x14169cb94: mov r11, r9
    r11 = v5323;

    // 0x14169cb9a: shr r11, cl
    r11 = t30;

    // 0x14169cb9d: mov ecx, edx
    rcx = t31;

    // 0x14169cb9f: shr r11, cl
    r11 = t32;

    // 0x14169cba2: xor r11, r9
    r11 = t33;

    // 0x14169cba5: imul r11, rax
    r11 = t34;

    // 0x14169cba9: xor r15, r11
    r15 = t35;

    // 0x14169cbb6: xor rbx, r15
    rbx = t36;

    // 0x14169cbc3: mov r9, r14
    r9 = v5250;

    // 0x14169cbc6: xor r9, rax
    r9 = t37;

    // 0x14169cbc9: imul r9, rax
    r9 = t38;

    // 0x14169cbcd: mov rdx, r9
    rdx = v5395;

    // 0x14169cbd0: shr rdx, 0x3c
    rdx = t39;

    // 0x14169cbd4: mov r15, r9
    r15 = v5395;

    // 0x14169cbda: shr r15, cl
    r15 = t40;

    // 0x14169cbdd: mov ecx, edx
    rcx = t41;

    // 0x14169cbdf: shr r15, cl
    r15 = t42;

    // 0x14169cbe2: xor r15, r9
    r15 = t43;

    // 0x14169cbe5: imul r15, rax
    r15 = t44;

    // 0x14169cbe9: xor r15, r11
    r15 = t45;

    // 0x14169cbf6: xor rax, r15
    rax = t46;

    // 0x14169cbfc: mov r8, qword ptr [rbp - 8]
    r8 = v2882;

    // 0x14169cc14: sub r12, rdi
    r12 = v5478;

    // 0x14169cc17: imul r12, rcx
    r12 = v5480;

    // 0x14169cc1b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4165;

    // 0x14169cc26: lea r13, [rdi + r12]
    r13 = v5488;

    // 0x14169cc51: or rax, rbx
    rax = t47;

    // 0x14169cc54: sete al
    rax = t48;

    // 0x14169cc61: mov rbx, r14
    rbx = v5250;

    // 0x14169cc64: xor rbx, r9
    rbx = t49;

    // 0x14169cc67: imul rbx, r9
    rbx = t50;

    // 0x14169cc6b: mov rdx, rbx
    rdx = v5592;

    // 0x14169cc6e: shr rdx, 0x3c
    rdx = t51;

    // 0x14169cc72: mov r15, rbx
    r15 = v5592;

    // 0x14169cc78: shr r15, cl
    r15 = t52;

    // 0x14169cc7b: mov ecx, edx
    rcx = t53;

    // 0x14169cc7d: shr r15, cl
    r15 = t54;

    // 0x14169cc80: xor r15, rbx
    r15 = t55;

    // 0x14169cc83: imul r15, r9
    r15 = t56;

    // 0x14169cc87: and r8b, al
    r8 = t57;

    // 0x14169cc8a: xor r15, r11
    r15 = t58;

    // 0x14169cc9c: sete cl
    rcx = t59;

    // 0x14169cc9f: mov rsi, rcx
    rsi = v5668;

    // 0x14169cca2: movzx eax, r8b
    rax = t60;

    // 0x14169ccb0: xor r14, rbx
    r14 = t61;

    // 0x14169ccb3: imul r14, rbx
    r14 = t62;

    // 0x14169ccb7: mov rdx, r14
    rdx = v5685;

    // 0x14169ccba: shr rdx, 0x3c
    rdx = t63;

    // 0x14169ccbe: mov r8, r14
    r8 = v5685;

    // 0x14169ccc4: shr r8, cl
    r8 = t64;

    // 0x14169ccc7: mov ecx, edx
    rcx = t65;

    // 0x14169ccc9: shr r8, cl
    r8 = t66;

    // 0x14169cccc: and esi, eax
    rsi = t67;

    // 0x14169ccd2: xor r8, r14
    r8 = t68;

    // 0x14169ccd5: imul r8, rbx
    r8 = t69;

    // 0x14169ccd9: xor r8, r11
    r8 = t70;

    // 0x14169cce3: mov rax, r8
    rax = v5749;

    // 0x14169cce6: sub rax, rdi
    rax = v5767;

    // 0x14169cce9: sub rax, r12
    rax = t71;

    // 0x14169ccec: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5557;

    // 0x14169ccf0: sub rax, rdi
    rax = v5777;

    // 0x14169ccfd: add r9, rax
    r9 = t72;

    // 0x14169cd0a: mov r10, qword ptr [rbp - 0x28]
    r10 = v3461;

    // 0x14169cd0e: mov r14, r10
    r14 = v5807;

    // 0x14169cd18: mov rdx, r14
    rdx = v5818;

    // 0x14169cd1f: mov r8, qword ptr [rbp - 0x80]
    r8 = v4302;

    // 0x14169cd2a: mov rbx, r14
    rbx = v5818;

    // 0x14169cd37: imul r9, rsi
    r9 = t73;

    // 0x14169cd42: lea rcx, [rdi + r9]
    rcx = v5870;

    // 0x14169cd4d: add rcx, r13
    rcx = t74;

    // 0x14169cd5a: sub rdi, rcx
    rdi = t75;

    // 0x14169cd67: mov rdx, r10
    rdx = v5807;

    // 0x14169cd71: mov r12, rdx
    r12 = v5927;

    // 0x14169cd78: mov r15, rdx
    r15 = v5927;

    // 0x14169cda1: mov r11, r10
    r11 = v5807;

    // 0x14169cdab: mov rdx, r11
    rdx = v6000;

    // 0x14169cdb2: mov r14, r11
    r14 = v6000;

    // 0x14169cde3: mov r9, qword ptr [rbp - 0x18]
    r9 = v3418;

    // 0x14169cdf5: imul rdi, rsi
    rdi = v5908;

    // 0x14169ce0a: mov r14, r10
    r14 = v5807;

    // 0x14169ce14: mov rdx, r14
    rdx = v6117;

    // 0x14169ce1b: mov r15, r14
    r15 = v6117;

    // 0x14169ce25: shr r15, cl
    r15 = v6134;

    // 0x14169ce4f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4235;

    // 0x14169ce68: mov rcx, r10
    rcx = v5807;

    // 0x14169ce72: mov rdx, rcx
    rdx = v6222;

    // 0x14169ce79: mov r14, rcx
    r14 = v6222;

    // 0x14169ce7c: mov r8, rcx
    r8 = v6222;

    // 0x14169ce9a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3422;

    // 0x14169cea1: mov r13, rcx
    r13 = v6284;

    // 0x14169cec5: sub r13, rax
    r13 = v6288;

    // 0x14169ced6: sub r14, qword ptr [rbp - 0x58]
    r14 = v6277;

    // 0x14169cee1: sub r14, qword ptr [rbp - 0x30]
    r14 = v6381;

    // 0x14169cee5: sub r14, qword ptr [rbp - 0xd8]
    r14 = t76;

    // 0x14169ceec: sub r14, rdi
    r14 = t77;

    // 0x14169cef9: add rax, r14
    rax = t78;

    // 0x14169cefc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5512;

    // 0x14169cf06: add rdx, qword ptr [rbp - 0xe0]
    rdx = t79;

    // 0x14169cf0d: add rdx, rdi
    rdx = t80;

    // 0x14169cf1a: add rcx, rdx
    rcx = t81;

    // 0x14169cf21: add rcx, rax
    rcx = v6451;

    // 0x14169cf32: mov rax, qword ptr [rbp - 0x80]
    rax = v4302;

    // 0x14169cf45: or rax, qword ptr [rbp - 0x50]
    rax = v2852;

    // 0x14169cf57: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3435;

    // 0x14169cf5b: imul rdi, rcx
    rdi = t82;

    // 0x14169cf5f: mov r15, qword ptr [rbp - 0x10]
    r15 = v5494;

    // 0x14169cf63: mov r9, r15
    r9 = v6532;

    // 0x14169cf66: mov r10, qword ptr [rbp - 8]
    r10 = v5720;

    // 0x14169cf6a: or r9, r10
    r9 = v6536;

    // 0x14169cf6d: or rax, r9
    rax = v6538;

    // 0x14169cf70: imul rax, rcx
    rax = t83;

    // 0x14169cf7e: mov r14, rax
    r14 = v6552;

    // 0x14169cf81: imul r14, rbx
    r14 = t84;

    // 0x14169cf85: add r14, rdi
    r14 = t85;

    // 0x14169cf8c: imul rdi, rcx
    rdi = t86;

    // 0x14169cf90: add rdi, qword ptr [rbp - 0x128]
    rdi = v6574;

    // 0x14169cf97: imul rax, rsi
    rax = t87;

    // 0x14169cf9b: imul rcx, rbx
    rcx = t88;

    // 0x14169cf9f: add rdi, rax
    rdi = t89;

    // 0x14169cfa2: add rcx, rax
    rcx = t90;

    // 0x14169cfa5: mov r8, qword ptr [rbp - 0x20]
    r8 = v6080;

    // 0x14169cfa9: imul rdi, r8
    rdi = v6594;

    // 0x14169cfad: add r14, rdi
    r14 = t91;

    // 0x14169cfb0: sub rcx, rdi
    rcx = t92;

    // 0x14169cfb7: add rcx, r14
    rcx = v6616;

    // 0x14169cfd0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3448;

    // 0x14169cfd4: sub rax, rcx
    rax = t93;

    // 0x14169cfd7: mov r14, qword ptr [rbp - 0x88]
    r14 = v5460;

    // 0x14169cfde: imul rax, r14
    rax = v6663;

    // 0x14169cfec: imul rsi, rcx
    rsi = t94;

    // 0x14169cff0: sub rsi, rax
    rsi = t95;

    // 0x14169cff3: imul rsi, r9
    rsi = t96;

    // 0x14169cff7: add rsi, rax
    rsi = t97;

    // 0x14169cffa: add rcx, rsi
    rcx = t98;

    // 0x14169cffd: mov rdx, r12
    rdx = v6259;

    // 0x14169d004: or rdx, r8
    rdx = v6610;

    // 0x14169d007: neg rsi
    rsi = t99;

    // 0x14169d00a: imul rsi, rdx
    rsi = v6731;

    // 0x14169d00e: add rsi, rcx
    rsi = t100;

    // 0x14169d01f: mov rax, qword ptr [rbp - 0x130]
    rax = v3500;

    // 0x14169d026: sub rsi, rax
    rsi = t101;

    // 0x14169d029: imul rsi, r14
    rsi = v6766;

    // 0x14169d02d: mov rcx, r14
    rcx = v6671;

    // 0x14169d03a: imul r11, rax
    r11 = t102;

    // 0x14169d048: imul rdi, rax
    rdi = t103;

    // 0x14169d04c: lea r14, [rsi + rax]
    r14 = t104;

    // 0x14169d050: sub r11, rsi
    r11 = t105;

    // 0x14169d057: add rsi, r11
    rsi = v6774;

    // 0x14169d05a: add r11, r14
    r11 = v6792;

    // 0x14169d05d: sub rdi, rsi
    rdi = t106;

    // 0x14169d060: imul rdi, r10
    rdi = t107;

    // 0x14169d064: add rsi, rdi
    rsi = t108;

    // 0x14169d067: add r11, rdi
    r11 = t109;

    // 0x14169d06a: neg rsi
    rsi = t110;

    // 0x14169d06d: imul rsi, rdx
    rsi = v6850;

    // 0x14169d071: add r11, rsi
    r11 = t111;

    // 0x14169d082: mov rax, qword ptr [rbp - 0xb0]
    rax = v3565;

    // 0x14169d08d: add rsi, qword ptr [rbp - 0x158]
    rsi = v6885;

    // 0x14169d094: mov r14, r8
    r14 = v6610;

    // 0x14169d097: mov r8, rcx
    r8 = v6778;

    // 0x14169d09a: or r14, rcx
    r14 = v6897;

    // 0x14169d0a4: or r14, qword ptr [rbp - 0xf0]
    r14 = v6908;

    // 0x14169d0b2: or r14, r12
    r14 = v6922;

    // 0x14169d0b5: or r14, r9
    r14 = t112;

    // 0x14169d0b8: imul r14, rsi
    r14 = t113;

    // 0x14169d0ca: add r14, rsi
    r14 = t114;

    // 0x14169d0cd: mov rsi, rcx
    rsi = v6778;

    // 0x14169d0d0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3513;

    // 0x14169d0f7: add r12, rcx
    r12 = v6963;

    // 0x14169d116: add rdi, rax
    rdi = v6977;

    // 0x14169d119: mov r11, r15
    r11 = v6532;

    // 0x14169d120: sub rax, rdi
    rax = v6977;

    // 0x14169d123: add rdi, r12
    rdi = v6981;

    // 0x14169d126: add rsi, rax
    rsi = v7015;

    // 0x14169d12d: sub rax, rsi
    rax = v7015;

    // 0x14169d130: add rdi, rsi
    rdi = v7039;

    // 0x14169d137: add rdi, rax
    rdi = v7059;

    // 0x14169d149: mov r12, qword ptr [rbp - 0x148]
    r12 = v3526;

    // 0x14169d150: sub rax, r12
    rax = v7073;

    // 0x14169d173: add r12, rax
    r12 = v7087;

    // 0x14169d176: sub r15, rax
    r15 = v7093;

    // 0x14169d17d: add rax, r15
    rax = v7119;

    // 0x14169d180: sub rsi, rax
    rsi = v7099;

    // 0x14169d187: add rax, rsi
    rax = v7139;

    // 0x14169d191: add r15, r12
    r15 = v7103;

    // 0x14169d194: add r15, rsi
    r15 = v7139;

    // 0x14169d197: add r15, rax
    r15 = v7159;

    // 0x14169d19a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3539;

    // 0x14169d1a1: mov r12, qword ptr [rbp - 0x138]
    r12 = v3700;

    // 0x14169d1a8: sub r12, rsi
    r12 = t115;

    // 0x14169d1ab: mov rcx, r8
    rcx = v6899;

    // 0x14169d1ae: mov rbx, r8
    rbx = v6899;

    // 0x14169d1b1: imul rcx, r12
    rcx = v7191;

    // 0x14169d1bf: imul rax, rsi
    rax = t116;

    // 0x14169d1c3: sub rax, rcx
    rax = t117;

    // 0x14169d1c6: imul rax, r9
    rax = t118;

    // 0x14169d1ca: add rsi, rcx
    rsi = t119;

    // 0x14169d1cd: add rcx, rax
    rcx = t120;

    // 0x14169d1d0: add rax, rsi
    rax = t121;

    // 0x14169d1d3: sub r12, rcx
    r12 = t122;

    // 0x14169d1d6: imul r12, qword ptr [rbp - 0x20]
    r12 = v7249;

    // 0x14169d1db: add rcx, r12
    rcx = t123;

    // 0x14169d1de: add rax, r12
    rax = t124;

    // 0x14169d1e1: neg rcx
    rcx = t125;

    // 0x14169d1e4: mov r10, qword ptr [rbp - 0x18]
    r10 = v6259;

    // 0x14169d1ec: add rax, rcx
    rax = v7269;

    // 0x14169d1ef: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3552;

    // 0x14169d1f6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6314;

    // 0x14169d1fa: add rcx, r12
    rcx = v7299;

    // 0x14169d20a: imul rdx, r8
    rdx = v7313;

    // 0x14169d20e: mov r9, qword ptr [rbp - 0x28]
    r9 = v6329;

    // 0x14169d226: mov r9, qword ptr [rbp - 0x90]
    r9 = t126;

    // 0x14169d22d: sub r9, rdx
    r9 = t127;

    // 0x14169d230: sub r9, rsi
    r9 = v7351;

    // 0x14169d23d: add r11, r9
    r11 = t128;

    // 0x14169d246: add rcx, rsi
    rcx = v7377;

    // 0x14169d249: sub r13, rsi
    r13 = v7385;

    // 0x14169d24c: imul r11, qword ptr [rbp - 8]
    r11 = t129;

    // 0x14169d251: add rcx, r11
    rcx = t130;

    // 0x14169d254: sub r13, r11
    r13 = t131;

    // 0x14169d261: add rdx, r13
    rdx = t132;

    // 0x14169d268: add rdx, rcx
    rdx = v7413;

    // 0x14169d26b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6486;

    // 0x14169d26f: add rsi, qword ptr [rbp - 0x70]
    rsi = t133;

    // 0x14169d273: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3565;

    // 0x14169d27a: sub rcx, rsi
    rcx = t134;

    // 0x14169d27d: mov r8, rsi
    r8 = v7453;

    // 0x14169d28a: add rsi, rcx
    rsi = t135;

    // 0x14169d292: add rsi, r8
    rsi = v7471;

    // 0x14169d29f: sub r8, rsi
    r8 = t136;

    // 0x14169d2ac: add rcx, rsi
    rcx = t137;

    // 0x14169d2af: imul r8, rbx
    r8 = v7497;

    // 0x14169d2b3: add rcx, r8
    rcx = t138;

    // 0x14169d2bb: mov r11, r12
    r11 = v7299;

    // 0x14169d2cc: mov r10, r12
    r10 = v7299;

    // 0x14169d2cf: mov r13, r12
    r13 = v7299;

    // 0x14169d2ea: mov r12, qword ptr [rbp - 0x120]
    r12 = v4314;

    // 0x14169d2f1: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4611;

    // 0x14169d30d: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14169d314: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6463;

    // 0x14169d31c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6636;

    // 0x14169d325: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6743;

    // 0x14169d32e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6862;

    // 0x14169d382: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3578;

    // 0x14169d38c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4746;

    // 0x14169d394: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3422;

    // 0x14169d39b: mov rcx, rsi
    rcx = v7805;

    // 0x14169d3a1: add rax, rdx
    rax = v7782;

    // 0x14169d3a4: sub rcx, rdx
    rcx = v7809;

    // 0x14169d3b4: mov r8, qword ptr [rbp - 0x88]
    r8 = v5460;

    // 0x14169d3bb: imul rdx, r8
    rdx = v7835;

    // 0x14169d3ca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3487;

    // 0x14169d3d1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4626;

    // 0x14169d3e8: mov rdx, rsi
    rdx = v7805;

    // 0x14169d3ff: add rcx, rax
    rcx = v7902;

    // 0x14169d430: add rcx, rdx
    rcx = v7945;

    // 0x14169d438: sub rdx, rcx
    rdx = v7941;

    // 0x14169d445: add rsi, rdx
    rsi = v7967;

    // 0x14169d448: imul rsi, r8
    rsi = v7969;

    // 0x14169d461: sub rdx, rdi
    rdx = v7981;

    // 0x14169d471: imul r8, qword ptr [rbp - 8]
    r8 = t139;

    // 0x14169d476: sub rdx, r8
    rdx = t140;

    // 0x14169d483: add r9, rdx
    r9 = t141;

    // 0x14169d486: imul r9, qword ptr [rbp - 0x20]
    r9 = v8035;

    // 0x14169d48b: sub rdx, r9
    rdx = t142;

    // 0x14169d498: add r10, rdx
    r10 = t143;

    // 0x14169d4a0: add rax, r11
    rax = v7868;

    // 0x14169d4a3: add rax, rcx
    rax = v8069;

    // 0x14169d4a9: add rax, rdi
    rax = v8085;

    // 0x14169d4ac: add rax, r8
    rax = t144;

    // 0x14169d4af: add rax, r9
    rax = t145;

    // 0x14169d4b2: add rax, r10
    rax = v8109;

    // 0x14169d4bf: add rcx, rax
    rcx = t146;

    // 0x14169d4c2: add rcx, rbx
    rcx = t147;

    // 0x14169d4cc: pop rbp
    rbp = v2057;

    // 0x1403b56aa: mov rsp, r12
    rsp = v7638;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7653;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7666;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7679;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6953;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7063;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7179;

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
    rdx = v7291;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140088fcd: mov rsi, rdx
    rsi = v8225;

    // 0x140088fd0: mov rdi, rcx
    rdi = v8169;

    // 0x140088fdd: movabs r8, 0xa991e937b476d3ed
    r8 = 0xa991e937b476d3ed;

    // 0x140088ffb: mov r9, rcx
    r9 = v8169;

    // 0x140088ffe: imul r9, rax
    r9 = t148;

    // 0x140089002: mov r15, r9
    r15 = v8365;

    // 0x140089005: shr r15, 0x20
    r15 = t149;

    // 0x140089009: mov rcx, r9
    rcx = v8365;

    // 0x14008900c: shr rcx, 0x3c
    rcx = t150;

    // 0x140089010: shr r15, cl
    r15 = t151;

    // 0x140089013: xor r15, r9
    r15 = t152;

    // 0x140089016: imul r15, rax
    r15 = t153;

    // 0x14008901a: xor r15, rdi
    r15 = t154;

    // 0x14008909c: imul rdx, r15
    rdx = t155;

    // 0x1400890a0: xor rdi, r8
    rdi = t156;

    // 0x1400890a3: xor rdi, rdx
    rdi = t157;

    // 0x1400890a6: imul r15, r14
    r15 = t158;

    // 0x1400890b1: sub rax, r15
    rax = t159;

    // 0x1400890b4: mov rcx, rdi
    rcx = v8433;

    // 0x1400890b7: mov rdx, rsi
    rdx = v8351;

    // 0x1400890be: pop rbx
    rbx = v8219;

    // 0x1400890bf: pop rbp
    rbp = v8211;

    // 0x1400890c0: pop rdi
    rdi = v8221;

    // 0x1400890c1: pop rsi
    rsi = v8189;

    // 0x1400890c2: pop r12
    r12 = v8179;

    // 0x1400890c4: pop r13
    r13 = v8203;

    // 0x1400890c6: pop r14
    r14 = v8181;

    // 0x1400890c8: pop r15
    r15 = v8205;
    rsp = 0x7fff001feff8;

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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048d659: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142161650: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14216165e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142161670: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142161682: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142161697: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14169c33b: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14169c362: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89be432032819acd;

    // 0x14169c368: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2852;

    // 0x14169c378: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89be432032819ace;

    // 0x14169c37e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2882;

    // 0x14169c38a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t244;
    *(uint8_t*)0x7fff001fedc6 = t245;
    *(uint8_t*)0x7fff001fedc5 = t246;
    *(uint8_t*)0x7fff001fedc4 = t247;
    *(uint8_t*)0x7fff001fedc3 = t248;
    *(uint8_t*)0x7fff001fedc2 = t249;
    *(uint8_t*)0x7fff001fedc1 = t250;
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x14169c3a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x14169c3da: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14169c442: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2831;

    // 0x14169c4d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9f179e02f9880cdc;

    // 0x14169c515: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x18736b08411a1cf4;

    // 0x14169c553: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x8f;
    *(uint8_t*)0x7fff001fed96 = 0x34;
    *(uint8_t*)0x7fff001fed95 = 0x9c;
    *(uint8_t*)0x7fff001fed94 = 0xd2;
    *(uint8_t*)0x7fff001fed93 = 0xe1;
    *(uint8_t*)0x7fff001fed92 = 0x64;
    *(uint8_t*)0x7fff001fed91 = 0x2e;
    *(uint64_t*)0x7fff001fed90 = v3422;

    // 0x14169c55e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t258;
    *(uint8_t*)0x7fff001fedbe = t259;
    *(uint8_t*)0x7fff001fedbd = t260;
    *(uint8_t*)0x7fff001fedbc = t261;
    *(uint8_t*)0x7fff001fedbb = t262;
    *(uint8_t*)0x7fff001fedba = t263;
    *(uint8_t*)0x7fff001fedb9 = t264;
    *(uint64_t*)0x7fff001fedb8 = v3435;

    // 0x14169c566: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t265;
    *(uint8_t*)0x7fff001fedee = t266;
    *(uint8_t*)0x7fff001feded = t267;
    *(uint8_t*)0x7fff001fedec = t268;
    *(uint8_t*)0x7fff001fedeb = t269;
    *(uint8_t*)0x7fff001fedea = t270;
    *(uint8_t*)0x7fff001fede9 = t271;
    *(uint64_t*)0x7fff001fede8 = v3448;

    // 0x14169c56e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3461;

    // 0x14169c579: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3474;

    // 0x14169c584: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3487;

    // 0x14169c592: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t272;
    *(uint8_t*)0x7fff001fed06 = t273;
    *(uint8_t*)0x7fff001fed05 = t274;
    *(uint8_t*)0x7fff001fed04 = t275;
    *(uint8_t*)0x7fff001fed03 = t276;
    *(uint8_t*)0x7fff001fed02 = t277;
    *(uint8_t*)0x7fff001fed01 = t278;
    *(uint64_t*)0x7fff001fed00 = v3500;

    // 0x14169c5a0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3513;

    // 0x14169c5ae: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3526;

    // 0x14169c5bc: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t279;
    *(uint8_t*)0x7fff001fece6 = t280;
    *(uint8_t*)0x7fff001fece5 = t281;
    *(uint8_t*)0x7fff001fece4 = t282;
    *(uint8_t*)0x7fff001fece3 = t283;
    *(uint8_t*)0x7fff001fece2 = t284;
    *(uint8_t*)0x7fff001fece1 = t285;
    *(uint64_t*)0x7fff001fece0 = v3539;

    // 0x14169c5ca: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0x12;
    *(uint8_t*)0x7fff001fed7d = 0x95;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0x58;
    *(uint8_t*)0x7fff001fed79 = 0x39;
    *(uint64_t*)0x7fff001fed78 = v3552;

    // 0x14169c5d8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x94;
    *(uint8_t*)0x7fff001fed86 = 0x28;
    *(uint8_t*)0x7fff001fed85 = 0x26;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint8_t*)0x7fff001fed83 = 0x45;
    *(uint8_t*)0x7fff001fed82 = 0x4b;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v3565;

    // 0x14169c5e6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe6;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xdc;
    *(uint8_t*)0x7fff001fed9c = 0x6e;
    *(uint8_t*)0x7fff001fed9b = 0xca;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0xcf;
    *(uint64_t*)0x7fff001fed98 = v3578;

    // 0x14169c5f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3591;

    // 0x14169c635: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3418;

    // 0x14169c641: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3700;

    // 0x14169c660: cmp rdx, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x14169c688: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3803;

    // 0x14169c710: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3825;

    // 0x14169c7b3: cmp r13, rax
    *(bytes<0>*)<sym> = 0xaabaaae327f8ca4;

    // 0x14169c7c4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4165;

    // 0x14169c7ee: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t286;
    *(uint8_t*)0x7fff001fedce = t287;
    *(uint8_t*)0x7fff001fedcd = t288;
    *(uint8_t*)0x7fff001fedcc = t289;
    *(uint8_t*)0x7fff001fedcb = t290;
    *(uint8_t*)0x7fff001fedca = t291;
    *(uint8_t*)0x7fff001fedc9 = t292;
    *(uint64_t*)0x7fff001fedc8 = v4235;

    // 0x14169c83d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x8;
    *(uint8_t*)0x7fff001fed11 = 0x8f;
    *(uint64_t*)0x7fff001fed10 = v4314;

    // 0x14169c868: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xf6;
    *(uint8_t*)0x7fff001fedb6 = 0x39;
    *(uint8_t*)0x7fff001fedb5 = 0xf6;
    *(uint8_t*)0x7fff001fedb4 = 0x6f;
    *(uint8_t*)0x7fff001fedb3 = 0x62;
    *(uint8_t*)0x7fff001fedb2 = 0xaa;
    *(uint8_t*)0x7fff001fedb1 = 0x2a;
    *(uint64_t*)0x7fff001fedb0 = v4302;

    // 0x14169c938: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v4611;

    // 0x14169c942: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x90;
    *(uint8_t*)0x7fff001fed1e = 0x17;
    *(uint8_t*)0x7fff001fed1d = 0x38;
    *(uint8_t*)0x7fff001fed1c = 0x6e;
    *(uint8_t*)0x7fff001fed1b = 0xd4;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x54;
    *(uint64_t*)0x7fff001fed18 = v4626;

    // 0x14169c99a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6d1043969de628bd;

    // 0x14169c9aa: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4746;

    // 0x14169ca2c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4905;

    // 0x14169ca77: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4996;

    // 0x14169cac4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x27ddb013e4942ce6;

    // 0x14169caca: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5104;

    // 0x14169cade: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5121;

    // 0x14169cb14: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5196;

    // 0x14169cb6d: mov ecx, edx
    *(bytes<0>*)<sym> = t293;

    // 0x14169cb9d: mov ecx, edx
    *(bytes<0>*)<sym> = t294;

    // 0x14169cbdd: mov ecx, edx
    *(bytes<0>*)<sym> = t295;

    // 0x14169cc03: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5460;

    // 0x14169cc22: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5494;

    // 0x14169cc2a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xd5;
    *(uint8_t*)0x7fff001fed4d = 0x4e;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0x8b;
    *(uint8_t*)0x7fff001fed49 = 0xf4;
    *(uint64_t*)0x7fff001fed48 = v5488;

    // 0x14169cc31: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5238;

    // 0x14169cc42: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xd6;
    *(uint8_t*)0x7fff001fed66 = 0xd5;
    *(uint8_t*)0x7fff001fed65 = 0x4e;
    *(uint8_t*)0x7fff001fed64 = 0x9b;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x8b;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v5512;

    // 0x14169cc4d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5557;

    // 0x14169cc7b: mov ecx, edx
    *(bytes<0>*)<sym> = t296;

    // 0x14169cc99: cmp r15, rax
    *(bytes<0>*)<sym> = t297;

    // 0x14169cca2: movzx eax, r8b
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x14169ccc7: mov ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x14169cccc: and esi, eax
    *(bytes<0>*)<sym> = t301;

    // 0x14169ccce: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t302;
    *(uint8_t*)0x7fff001fee2e = t303;
    *(uint8_t*)0x7fff001fee2d = t304;
    *(uint8_t*)0x7fff001fee2c = t305;
    *(uint8_t*)0x7fff001fee2b = t306;
    *(uint8_t*)0x7fff001fee2a = t307;
    *(uint8_t*)0x7fff001fee29 = t308;
    *(uint64_t*)0x7fff001fee28 = v5720;

    // 0x14169ccdc: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t309;
    *(uint8_t*)0x7fff001feda6 = t310;
    *(uint8_t*)0x7fff001feda5 = t311;
    *(uint8_t*)0x7fff001feda4 = t312;
    *(uint8_t*)0x7fff001feda3 = t313;
    *(uint8_t*)0x7fff001feda2 = t314;
    *(uint8_t*)0x7fff001feda1 = t315;
    *(uint64_t*)0x7fff001feda0 = v5749;

    // 0x14169cd3b: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t316;
    *(uint8_t*)0x7fff001fed5e = t317;
    *(uint8_t*)0x7fff001fed5d = t318;
    *(uint8_t*)0x7fff001fed5c = t319;
    *(uint8_t*)0x7fff001fed5b = t320;
    *(uint8_t*)0x7fff001fed5a = t321;
    *(uint8_t*)0x7fff001fed59 = t322;
    *(uint64_t*)0x7fff001fed58 = v5870;

    // 0x14169cd46: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t323;
    *(uint8_t*)0x7fff001fed56 = t324;
    *(uint8_t*)0x7fff001fed55 = t325;
    *(uint8_t*)0x7fff001fed54 = t326;
    *(uint8_t*)0x7fff001fed53 = t327;
    *(uint8_t*)0x7fff001fed52 = t328;
    *(uint8_t*)0x7fff001fed51 = t329;
    *(uint64_t*)0x7fff001fed50 = v5885;

    // 0x14169cdf1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6080;

    // 0x14169ce42: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc0147ac25675b47d;

    // 0x14169ce56: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6196;

    // 0x14169cec1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6314;

    // 0x14169cec8: add qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t330;
    *(uint8_t*)0x7fff001feda6 = t331;
    *(uint8_t*)0x7fff001feda5 = t332;
    *(uint8_t*)0x7fff001feda4 = t333;
    *(uint8_t*)0x7fff001feda3 = t334;
    *(uint8_t*)0x7fff001feda2 = t335;
    *(uint8_t*)0x7fff001feda1 = t336;
    *(uint64_t*)0x7fff001feda0 = t126;

    // 0x14169cecf: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x18;
    *(uint8_t*)0x7fff001fee0e = 0x22;
    *(uint8_t*)0x7fff001fee0d = 0x7;
    *(uint8_t*)0x7fff001fee0c = 0x18;
    *(uint8_t*)0x7fff001fee0b = 0x90;
    *(uint8_t*)0x7fff001fee0a = 0xb;
    *(uint8_t*)0x7fff001fee09 = 0xf5;
    *(uint64_t*)0x7fff001fee08 = v6329;

    // 0x14169cf24: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t337;
    *(uint8_t*)0x7fff001fee06 = t338;
    *(uint8_t*)0x7fff001fee05 = t339;
    *(uint8_t*)0x7fff001fee04 = t340;
    *(uint8_t*)0x7fff001fee03 = t341;
    *(uint8_t*)0x7fff001fee02 = t342;
    *(uint8_t*)0x7fff001fee01 = t343;
    *(uint64_t*)0x7fff001fee00 = v6463;

    // 0x14169cf39: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xb7;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0xbe;
    *(uint8_t*)0x7fff001feddc = 0xd1;
    *(uint8_t*)0x7fff001feddb = 0x1c;
    *(uint8_t*)0x7fff001fedda = 0xd7;
    *(uint8_t*)0x7fff001fedd9 = 0x7f;
    *(uint64_t*)0x7fff001fedd8 = v6486;

    // 0x14169cfba: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t344;
    *(uint8_t*)0x7fff001fedbe = t345;
    *(uint8_t*)0x7fff001fedbd = t346;
    *(uint8_t*)0x7fff001fedbc = t347;
    *(uint8_t*)0x7fff001fedbb = t348;
    *(uint8_t*)0x7fff001fedba = t349;
    *(uint8_t*)0x7fff001fedb9 = t350;
    *(uint64_t*)0x7fff001fedb8 = v6636;

    // 0x14169d000: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6259;

    // 0x14169d011: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t351;
    *(uint8_t*)0x7fff001fede6 = t352;
    *(uint8_t*)0x7fff001fede5 = t353;
    *(uint8_t*)0x7fff001fede4 = t354;
    *(uint8_t*)0x7fff001fede3 = t355;
    *(uint8_t*)0x7fff001fede2 = t356;
    *(uint8_t*)0x7fff001fede1 = t357;
    *(uint64_t*)0x7fff001fede0 = v6743;

    // 0x14169d074: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v6862;

    // 0x14169d2dc: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x28;

    // 0x14169d2f8: mov qword ptr [rbx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v7587;

    // 0x14169d30a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14169d318: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v7640;

    // 0x14169d320: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v7653;

    // 0x14169d329: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t379;
    *(uint8_t*)0x7fff001fee76 = t380;
    *(uint8_t*)0x7fff001fee75 = t381;
    *(uint8_t*)0x7fff001fee74 = t382;
    *(uint8_t*)0x7fff001fee73 = t383;
    *(uint8_t*)0x7fff001fee72 = t384;
    *(uint8_t*)0x7fff001fee71 = t385;
    *(uint64_t*)0x7fff001fee70 = v7666;

    // 0x14169d332: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t386;
    *(uint8_t*)0x7fff001fef2e = t387;
    *(uint8_t*)0x7fff001fef2d = t388;
    *(uint8_t*)0x7fff001fef2c = t389;
    *(uint8_t*)0x7fff001fef2b = t390;
    *(uint8_t*)0x7fff001fef2a = t391;
    *(uint8_t*)0x7fff001fef29 = t392;
    *(uint64_t*)0x7fff001fef28 = v7679;

    // 0x14169d33a: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t393;
    *(uint8_t*)0x7fff001fef36 = t394;
    *(uint8_t*)0x7fff001fef35 = t395;
    *(uint8_t*)0x7fff001fef34 = t396;
    *(uint8_t*)0x7fff001fef33 = t397;
    *(uint8_t*)0x7fff001fef32 = t398;
    *(uint8_t*)0x7fff001fef31 = t399;
    *(uint64_t*)0x7fff001fef30 = v6953;

    // 0x14169d342: mov qword ptr [r12 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7063;

    // 0x14169d34a: mov qword ptr [r12 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7179;

    // 0x14169d352: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v7291;

    // 0x14169d35a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v7443;

    // 0x14169d362: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t414;
    *(uint8_t*)0x7fff001fefe6 = t415;
    *(uint8_t*)0x7fff001fefe5 = t416;
    *(uint8_t*)0x7fff001fefe4 = t417;
    *(uint8_t*)0x7fff001fefe3 = t418;
    *(uint8_t*)0x7fff001fefe2 = t419;
    *(uint8_t*)0x7fff001fefe1 = t420;
    *(uint64_t*)0x7fff001fefe0 = v7519;

    // 0x14169d3c2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7849;

    // 0x14169d402: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7914;

    // 0x1403b56ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x56;
    *(uint64_t*)0x7fff001fee38 = 0x1403b56b2;

    // 0x1403b56ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x56;
    *(uint64_t*)0x7fff001feff8 = 0x1403b56be;

    // 0x140088fbd: push r15
    *(uint8_t*)0x7fff001feff7 = t421;
    *(uint8_t*)0x7fff001feff6 = t422;
    *(uint8_t*)0x7fff001feff5 = t423;
    *(uint8_t*)0x7fff001feff4 = t424;
    *(uint8_t*)0x7fff001feff3 = t425;
    *(uint8_t*)0x7fff001feff2 = t426;
    *(uint8_t*)0x7fff001feff1 = t427;
    *(uint64_t*)0x7fff001feff0 = v8205;

    // 0x140088fbf: push r14
    *(uint8_t*)0x7fff001fefef = t428;
    *(uint8_t*)0x7fff001fefee = t429;
    *(uint8_t*)0x7fff001fefed = t430;
    *(uint8_t*)0x7fff001fefec = t431;
    *(uint8_t*)0x7fff001fefeb = t432;
    *(uint8_t*)0x7fff001fefea = t433;
    *(uint8_t*)0x7fff001fefe9 = t434;
    *(uint64_t*)0x7fff001fefe8 = v8181;

    // 0x140088fc1: push r13
    *(uint8_t*)0x7fff001fefe7 = t435;
    *(uint8_t*)0x7fff001fefe6 = t436;
    *(uint8_t*)0x7fff001fefe5 = t437;
    *(uint8_t*)0x7fff001fefe4 = t438;
    *(uint8_t*)0x7fff001fefe3 = t439;
    *(uint8_t*)0x7fff001fefe2 = t440;
    *(uint8_t*)0x7fff001fefe1 = t441;
    *(uint64_t*)0x7fff001fefe0 = v8203;

    // 0x140088fc3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8179;

    // 0x140088fc5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t442;
    *(uint8_t*)0x7fff001fefd6 = t443;
    *(uint8_t*)0x7fff001fefd5 = t444;
    *(uint8_t*)0x7fff001fefd4 = t445;
    *(uint8_t*)0x7fff001fefd3 = t446;
    *(uint8_t*)0x7fff001fefd2 = t447;
    *(uint8_t*)0x7fff001fefd1 = t448;
    *(uint64_t*)0x7fff001fefd0 = v8189;

    // 0x140088fc6: push rdi
    *(uint8_t*)0x7fff001fefcf = t449;
    *(uint8_t*)0x7fff001fefce = t450;
    *(uint8_t*)0x7fff001fefcd = t451;
    *(uint8_t*)0x7fff001fefcc = t452;
    *(uint8_t*)0x7fff001fefcb = t453;
    *(uint8_t*)0x7fff001fefca = t454;
    *(uint8_t*)0x7fff001fefc9 = t455;
    *(uint64_t*)0x7fff001fefc8 = v8221;

    // 0x140088fc7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t456;
    *(uint8_t*)0x7fff001fefc6 = t457;
    *(uint8_t*)0x7fff001fefc5 = t458;
    *(uint8_t*)0x7fff001fefc4 = t459;
    *(uint8_t*)0x7fff001fefc3 = t460;
    *(uint8_t*)0x7fff001fefc2 = t461;
    *(uint8_t*)0x7fff001fefc1 = t462;
    *(uint64_t*)0x7fff001fefc0 = v8211;

    // 0x140088fc8: push rbx
    *(uint8_t*)0x7fff001fefbf = t463;
    *(uint8_t*)0x7fff001fefbe = t464;
    *(uint8_t*)0x7fff001fefbd = t465;
    *(uint8_t*)0x7fff001fefbc = t466;
    *(uint8_t*)0x7fff001fefbb = t467;
    *(uint8_t*)0x7fff001fefba = t468;
    *(uint8_t*)0x7fff001fefb9 = t469;
    *(uint64_t*)0x7fff001fefb8 = v8219;

    // 0x14008901f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0xc3e20ee417b3dda7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t470;
    *(uint8_t*)0xc3e20ee417b3dda7 = t470;

    // 0xc3e20ee417b3dda9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t471;
    *(uint8_t*)0xc3e20ee417b3dda7 = t471;

    // 0xc3e20ee417b3ddab: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t472;
    *(uint8_t*)0xc3e20ee417b3dda7 = t472;

    // 0xc3e20ee417b3ddad: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t473;
    *(uint8_t*)0xc3e20ee417b3dda7 = t473;

    // 0xc3e20ee417b3ddaf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t474;
    *(uint8_t*)0xc3e20ee417b3dda7 = t474;

    // 0xc3e20ee417b3ddb1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t475;
    *(uint8_t*)0xc3e20ee417b3dda7 = t475;

    // 0xc3e20ee417b3ddb3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t476;
    *(uint8_t*)0xc3e20ee417b3dda7 = t476;

    // 0xc3e20ee417b3ddb5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t477;
    *(uint8_t*)0xc3e20ee417b3dda7 = t477;

    // 0xc3e20ee417b3ddb7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t478;
    *(uint8_t*)0xc3e20ee417b3dda7 = t478;

    // 0xc3e20ee417b3ddb9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t479;
    *(uint8_t*)0xc3e20ee417b3dda7 = t479;

    // 0xc3e20ee417b3ddbb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t480;
    *(uint8_t*)0xc3e20ee417b3dda7 = t480;

    // 0xc3e20ee417b3ddbd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t481;
    *(uint8_t*)0xc3e20ee417b3dda7 = t481;

    // 0xc3e20ee417b3ddbf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t482;
    *(uint8_t*)0xc3e20ee417b3dda7 = t482;

    // 0xc3e20ee417b3ddc1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t483;
    *(uint8_t*)0xc3e20ee417b3dda7 = t483;

    // 0xc3e20ee417b3ddc3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t484;
    *(uint8_t*)0xc3e20ee417b3dda7 = t484;

    // 0xc3e20ee417b3ddc5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t485;
    *(uint8_t*)0xc3e20ee417b3dda7 = t485;

    // 0xc3e20ee417b3ddc7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t486;
    *(uint8_t*)0xc3e20ee417b3dda7 = t486;

    // 0xc3e20ee417b3ddc9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t487;
    *(uint8_t*)0xc3e20ee417b3dda7 = t487;

    // 0xc3e20ee417b3ddcb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t488;
    *(uint8_t*)0xc3e20ee417b3dda7 = t488;

    // 0xc3e20ee417b3ddcd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t489;
    *(uint8_t*)0xc3e20ee417b3dda7 = t489;

    // 0xc3e20ee417b3ddcf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t490;
    *(uint8_t*)0xc3e20ee417b3dda7 = t490;

    // 0xc3e20ee417b3ddd1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t491;
    *(uint8_t*)0xc3e20ee417b3dda7 = t491;

    // 0xc3e20ee417b3ddd3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t492;
    *(uint8_t*)0xc3e20ee417b3dda7 = t492;

    // 0xc3e20ee417b3ddd5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t493;
    *(uint8_t*)0xc3e20ee417b3dda7 = t493;

    // 0xc3e20ee417b3ddd7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t494;
    *(uint8_t*)0xc3e20ee417b3dda7 = t494;

    // 0xc3e20ee417b3ddd9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t495;
    *(uint8_t*)0xc3e20ee417b3dda7 = t495;

    // 0xc3e20ee417b3dddb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t496;
    *(uint8_t*)0xc3e20ee417b3dda7 = t496;

    // 0xc3e20ee417b3dddd: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t497;
    *(uint8_t*)0xc3e20ee417b3dda7 = t497;

    // 0xc3e20ee417b3dddf: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t498;
    *(uint8_t*)0xc3e20ee417b3dda7 = t498;

    // 0xc3e20ee417b3dde1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t499;
    *(uint8_t*)0xc3e20ee417b3dda7 = t499;

    // 0xc3e20ee417b3dde3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t500;
    *(uint8_t*)0xc3e20ee417b3dda7 = t500;

    // 0xc3e20ee417b3dde5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t501;
    *(uint8_t*)0xc3e20ee417b3dda7 = t501;

    // 0xc3e20ee417b3dde7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t502;
    *(uint8_t*)0xc3e20ee417b3dda7 = t502;

    // 0xc3e20ee417b3dde9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t503;
    *(uint8_t*)0xc3e20ee417b3dda7 = t503;

    // 0xc3e20ee417b3ddeb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t504;
    *(uint8_t*)0xc3e20ee417b3dda7 = t504;

    // 0xc3e20ee417b3dded: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t505;
    *(uint8_t*)0xc3e20ee417b3dda7 = t505;

    // 0xc3e20ee417b3ddef: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t506;
    *(uint8_t*)0xc3e20ee417b3dda7 = t506;

    // 0xc3e20ee417b3ddf1: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t507;
    *(uint8_t*)0xc3e20ee417b3dda7 = t507;

    // 0xc3e20ee417b3ddf3: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t508;
    *(uint8_t*)0xc3e20ee417b3dda7 = t508;

    // 0xc3e20ee417b3ddf5: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t509;
    *(uint8_t*)0xc3e20ee417b3dda7 = t509;

    // 0xc3e20ee417b3ddf7: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t510;
    *(uint8_t*)0xc3e20ee417b3dda7 = t510;

    // 0xc3e20ee417b3ddf9: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t511;
    *(uint8_t*)0xc3e20ee417b3dda7 = t511;

    // 0xc3e20ee417b3ddfb: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = t512;
    *(uint8_t*)0xc3e20ee417b3dda7 = t512;
```
