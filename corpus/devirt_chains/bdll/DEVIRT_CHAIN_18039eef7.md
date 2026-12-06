# Devirtualized pseudocode — chain bdll_18039eef7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039eef7` |
| seed | `0x8784a8b7c0c4c403` |
| insns_emulated | `3414` |
| expected_insns | `990` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6818c1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 5974 |
| stmts after lifting | 2458 |
| constant-only writes before fold | 1442 |
| constant-only writes after fold  | 1442 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 803 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6818c3
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(0x0, -(extract<7:0>(v3516)))
    t3 = concat(0x0, zext<16>(-(extract<7:0>(v3516))))
    t4 = concat(extract<63:8>(v3895), (-(extract<7:0>(v3516)) + extract<7:0>(v3516)))
    t5 = (v4180 - v4187)
    t6 = (v4197 + v4189)
    t7 = (v4207 + v4187)
    t8 = (v5536 ^ v5532)
    t9 = (v5538 * v5532)
   t10 = (v5549 >> 0x3c)
   t11 = (v5558 >> 0x20)
   t12 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
   t13 = (v5567 ^ v5545)
   t14 = (v5584 * v5532)
   t15 = (v5597 ^ v5595)
   t16 = (v5599 * v5595)
   t17 = (v5610 >> 0x3c)
   t18 = (v5619 >> 0x20)
   t19 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t20 = (v5628 ^ v5606)
   t21 = (v5635 * v5595)
   t22 = (v5591 ^ v5642)
   t23 = (v5655 ^ v5646)
   t24 = (v5666 ^ v5664)
   t25 = (v5668 * v5664)
   t26 = (v5679 >> 0x3c)
   t27 = (v5688 >> 0x20)
   t28 = (v5690 >> (zext<64>(extract<7:0>(v5681)) & 0x3f))
   t29 = (v5697 ^ v5675)
   t30 = (v5704 * v5664)
   t31 = (v5711 ^ v5653)
   t32 = (v5737 ^ v5735)
   t33 = (v5739 * v5735)
   t34 = (v5750 >> 0x3c)
   t35 = (v5759 >> 0x20)
   t36 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t37 = (v5775 ^ v5715)
   t38 = (v5777 | v5657)
   t39 = (v5768 ^ v5746)
   t40 = (v5791 * v5735)
   t41 = (v5798 ^ v5722)
   t42 = (v5809 ^ v5802)
   t43 = (v5811 | v5784)
   t44 = concat(0x0, ((v5910 == 1) ? 0x1 : 0x0))
   t45 = (v5994 - v5963)
   t46 = (v5996 - v5990)
   t47 = (v6004 + v5976)
   t48 = (v6068 ^ v6076)
   t49 = (v6087 + v6076)
   t50 = (v6094 - v6078)
   t51 = (v6110 + v6102)
   t52 = (v6120 + v6078)
   t53 = zext<?>(v6140)
   t54 = (v6229 * v6231)
   t55 = (v6233 - v6134)
   t56 = (v6251 - v6134)
   t57 = -(v6343)
   t58 = zext<?>(v6391)
   t59 = (v6392 + v6370)
   t60 = (v6576 - v6292)
   t61 = (v6586 - v6326)
   t62 = -(v6408)
   t63 = (v6687 - v6689)
   t64 = (v6689 ^ v6722)
   t65 = (v6724 * v6722)
   t66 = (v6735 >> 0x3c)
   t67 = (v6744 >> 0x20)
   t68 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
   t69 = (v6753 ^ v6731)
   t70 = (v6760 * v6722)
   t71 = (v6767 ^ v5653)
   t72 = (v6782 + v6771)
   t73 = (v6771 - v5117)
   t74 = (v6798 - v5321)
   t75 = (v6832 + v6824)
   t76 = (v6883 - v6876)
   t77 = (v6893 + v6885)
   t78 = (v6920 - v6910)
   t79 = (v6936 + v6928)
   t80 = (v6895 - v6910)
   t81 = (v6910 + v6876)
   t82 = (v6984 + v6976)
   t83 = (v7059 - v7061)
   t84 = (v7195 - v7197)
   t85 = (v7207 + v7197)
   t86 = (v7221 * v7219)
   t87 = (v7223 - v7227)
   t88 = (v7239 + v7255)
   t89 = (v7247 - v7255)
   t90 = (v7382 + v6370)
   t91 = (v7372 + v7397)
   t92 = (v7389 - v7397)
   t93 = (v7433 + v7425)
   t94 = (v8019 * v8017)
   t95 = (v8025 >> 0x20)
   t96 = (v8034 >> 0x3c)
   t97 = (v8027 >> (zext<64>(extract<7:0>(v8036)) & 0x3f))
   t98 = (v8021 ^ v8043)
   t99 = (v8081 * v8017)
  t100 = (v8088 ^ v7855)
  t101 = (v8143 * v8092)
  t102 = (v8149 ^ v8145)
  t103 = zext<?>(v8171)
  t104 = (v8181 * v8092)
  t105 = (v8187 ^ v8183)
  t106 = (((v8215 | v8219) == 1) ? v8133 : v8205)
  t107 = (((~(v8236) & ~(v8240)) == 1) ? v8189 : v8232)
  t108 = (v8244 * v8092)
  t109 = (v8250 ^ v7855)
  t110 = (v8263 ^ v8246)
  t111 = (v8277 * v8092)
  t112 = (v8283 - v8279)
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2247)
  t170 = extract<55:48>(v2247)
  t171 = extract<47:40>(v2247)
  t172 = extract<39:32>(v2247)
  t173 = extract<31:24>(v2247)
  t174 = extract<23:16>(v2247)
  t175 = extract<15:8>(v2247)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v3009)
  t198 = extract<55:48>(v3009)
  t199 = extract<47:40>(v3009)
  t200 = extract<39:32>(v3009)
  t201 = extract<31:24>(v3009)
  t202 = extract<23:16>(v3009)
  t203 = extract<15:8>(v3009)
  t204 = extract<63:56>(v3035)
  t205 = extract<55:48>(v3035)
  t206 = extract<47:40>(v3035)
  t207 = extract<39:32>(v3035)
  t208 = extract<31:24>(v3035)
  t209 = extract<23:16>(v3035)
  t210 = extract<15:8>(v3035)
  t211 = extract<63:56>(v3048)
  t212 = extract<55:48>(v3048)
  t213 = extract<47:40>(v3048)
  t214 = extract<39:32>(v3048)
  t215 = extract<31:24>(v3048)
  t216 = extract<23:16>(v3048)
  t217 = extract<15:8>(v3048)
  t218 = extract<63:56>(v3061)
  t219 = extract<55:48>(v3061)
  t220 = extract<47:40>(v3061)
  t221 = extract<39:32>(v3061)
  t222 = extract<31:24>(v3061)
  t223 = extract<23:16>(v3061)
  t224 = extract<15:8>(v3061)
  t225 = extract<63:56>(v3074)
  t226 = extract<55:48>(v3074)
  t227 = extract<47:40>(v3074)
  t228 = extract<39:32>(v3074)
  t229 = extract<31:24>(v3074)
  t230 = extract<23:16>(v3074)
  t231 = extract<15:8>(v3074)
  t232 = extract<63:56>(v3087)
  t233 = extract<55:48>(v3087)
  t234 = extract<47:40>(v3087)
  t235 = extract<39:32>(v3087)
  t236 = extract<31:24>(v3087)
  t237 = extract<23:16>(v3087)
  t238 = extract<15:8>(v3087)
  t239 = extract<63:56>(v3113)
  t240 = extract<55:48>(v3113)
  t241 = extract<47:40>(v3113)
  t242 = extract<39:32>(v3113)
  t243 = extract<31:24>(v3113)
  t244 = extract<23:16>(v3113)
  t245 = extract<15:8>(v3113)
  t246 = extract<63:56>(v3126)
  t247 = extract<55:48>(v3126)
  t248 = extract<47:40>(v3126)
  t249 = extract<39:32>(v3126)
  t250 = extract<31:24>(v3126)
  t251 = extract<23:16>(v3126)
  t252 = extract<15:8>(v3126)
  t253 = extract<63:56>(v3152)
  t254 = extract<55:48>(v3152)
  t255 = extract<47:40>(v3152)
  t256 = extract<39:32>(v3152)
  t257 = extract<31:24>(v3152)
  t258 = extract<23:16>(v3152)
  t259 = extract<15:8>(v3152)
  t260 = extract<63:56>(v2949)
  t261 = extract<55:48>(v2949)
  t262 = extract<47:40>(v2949)
  t263 = extract<39:32>(v2949)
  t264 = extract<31:24>(v2949)
  t265 = extract<23:16>(v2949)
  t266 = extract<15:8>(v2949)
  t267 = (-(extract<7:0>(v3516)) + extract<7:0>(v3516))
  t268 = extract<63:56>(v4211)
  t269 = extract<55:48>(v4211)
  t270 = extract<47:40>(v4211)
  t271 = extract<39:32>(v4211)
  t272 = extract<31:24>(v4211)
  t273 = extract<23:16>(v4211)
  t274 = extract<15:8>(v4211)
  t275 = extract<63:56>(v5653)
  t276 = extract<55:48>(v5653)
  t277 = extract<47:40>(v5653)
  t278 = extract<39:32>(v5653)
  t279 = extract<31:24>(v5653)
  t280 = extract<23:16>(v5653)
  t281 = extract<15:8>(v5653)
  t282 = extract<63:56>(v6025)
  t283 = extract<55:48>(v6025)
  t284 = extract<47:40>(v6025)
  t285 = extract<39:32>(v6025)
  t286 = extract<31:24>(v6025)
  t287 = extract<23:16>(v6025)
  t288 = extract<15:8>(v6025)
  t289 = -(extract<31:0>(v6136))
  t290 = extract<63:56>(v6134)
  t291 = extract<55:48>(v6134)
  t292 = extract<47:40>(v6134)
  t293 = extract<39:32>(v6134)
  t294 = extract<31:24>(v6134)
  t295 = extract<23:16>(v6134)
  t296 = extract<15:8>(v6134)
  t297 = extract<63:56>(v6326)
  t298 = extract<55:48>(v6326)
  t299 = extract<47:40>(v6326)
  t300 = extract<39:32>(v6326)
  t301 = extract<31:24>(v6326)
  t302 = extract<23:16>(v6326)
  t303 = extract<15:8>(v6326)
  t304 = extract<63:56>(v6370)
  t305 = extract<55:48>(v6370)
  t306 = extract<47:40>(v6370)
  t307 = extract<39:32>(v6370)
  t308 = extract<31:24>(v6370)
  t309 = extract<23:16>(v6370)
  t310 = extract<15:8>(v6370)
  t311 = (v6140 + extract<31:0>(v6136))
  t312 = extract<63:56>(v6408)
  t313 = extract<55:48>(v6408)
  t314 = extract<47:40>(v6408)
  t315 = extract<39:32>(v6408)
  t316 = extract<31:24>(v6408)
  t317 = extract<23:16>(v6408)
  t318 = extract<15:8>(v6408)
  t319 = extract<63:56>(v6703)
  t320 = extract<55:48>(v6703)
  t321 = extract<47:40>(v6703)
  t322 = extract<39:32>(v6703)
  t323 = extract<31:24>(v6703)
  t324 = extract<23:16>(v6703)
  t325 = extract<15:8>(v6703)
  t326 = extract<63:56>(v6998)
  t327 = extract<55:48>(v6998)
  t328 = extract<47:40>(v6998)
  t329 = extract<39:32>(v6998)
  t330 = extract<31:24>(v6998)
  t331 = extract<23:16>(v6998)
  t332 = extract<15:8>(v6998)
  t333 = extract<63:56>(v7075)
  t334 = extract<55:48>(v7075)
  t335 = extract<47:40>(v7075)
  t336 = extract<39:32>(v7075)
  t337 = extract<31:24>(v7075)
  t338 = extract<23:16>(v7075)
  t339 = extract<15:8>(v7075)
  t340 = extract<63:56>(v7321)
  t341 = extract<55:48>(v7321)
  t342 = extract<47:40>(v7321)
  t343 = extract<39:32>(v7321)
  t344 = extract<31:24>(v7321)
  t345 = extract<23:16>(v7321)
  t346 = extract<15:8>(v7321)
  t347 = extract<63:56>(v7340)
  t348 = extract<55:48>(v7340)
  t349 = extract<47:40>(v7340)
  t350 = extract<39:32>(v7340)
  t351 = extract<31:24>(v7340)
  t352 = extract<23:16>(v7340)
  t353 = extract<15:8>(v7340)
  t354 = extract<63:56>(v7447)
  t355 = extract<55:48>(v7447)
  t356 = extract<47:40>(v7447)
  t357 = extract<39:32>(v7447)
  t358 = extract<31:24>(v7447)
  t359 = extract<23:16>(v7447)
  t360 = extract<15:8>(v7447)
  t361 = extract<63:56>(v6790)
  t362 = extract<55:48>(v6790)
  t363 = extract<47:40>(v6790)
  t364 = extract<39:32>(v6790)
  t365 = extract<31:24>(v6790)
  t366 = extract<23:16>(v6790)
  t367 = extract<15:8>(v6790)
  t368 = extract<63:56>(v7849)
  t369 = extract<55:48>(v7849)
  t370 = extract<47:40>(v7849)
  t371 = extract<39:32>(v7849)
  t372 = extract<31:24>(v7849)
  t373 = extract<23:16>(v7849)
  t374 = extract<15:8>(v7849)
  t375 = extract<63:56>(v7853)
  t376 = extract<55:48>(v7853)
  t377 = extract<47:40>(v7853)
  t378 = extract<39:32>(v7853)
  t379 = extract<31:24>(v7853)
  t380 = extract<23:16>(v7853)
  t381 = extract<15:8>(v7853)
  t382 = extract<63:56>(v7873)
  t383 = extract<55:48>(v7873)
  t384 = extract<47:40>(v7873)
  t385 = extract<39:32>(v7873)
  t386 = extract<31:24>(v7873)
  t387 = extract<23:16>(v7873)
  t388 = extract<15:8>(v7873)
  t389 = extract<63:56>(v7869)
  t390 = extract<55:48>(v7869)
  t391 = extract<47:40>(v7869)
  t392 = extract<39:32>(v7869)
  t393 = extract<31:24>(v7869)
  t394 = extract<23:16>(v7869)
  t395 = extract<15:8>(v7869)
  t396 = extract<63:56>(v7827)
  t397 = extract<55:48>(v7827)
  t398 = extract<47:40>(v7827)
  t399 = extract<39:32>(v7827)
  t400 = extract<31:24>(v7827)
  t401 = extract<23:16>(v7827)
  t402 = extract<15:8>(v7827)
  t403 = extract<63:56>(v7883)
  t404 = extract<55:48>(v7883)
  t405 = extract<47:40>(v7883)
  t406 = extract<39:32>(v7883)
  t407 = extract<31:24>(v7883)
  t408 = extract<23:16>(v7883)
  t409 = extract<15:8>(v7883)
  t410 = extract<63:56>(v7861)
  t411 = extract<55:48>(v7861)
  t412 = extract<47:40>(v7861)
  t413 = extract<39:32>(v7861)
  t414 = extract<31:24>(v7861)
  t415 = extract<23:16>(v7861)
  t416 = extract<15:8>(v7861)
  t417 = extract<63:56>(v8009)
  t418 = extract<55:48>(v8009)
  t419 = extract<47:40>(v8009)
  t420 = extract<39:32>(v8009)
  t421 = extract<31:24>(v8009)
  t422 = extract<23:16>(v8009)
  t423 = extract<15:8>(v8009)
  t424 = extract<63:56>(v8011)
  t425 = extract<55:48>(v8011)
  t426 = extract<47:40>(v8011)
  t427 = extract<39:32>(v8011)
  t428 = extract<31:24>(v8011)
  t429 = extract<23:16>(v8011)
  t430 = extract<15:8>(v8011)
  t431 = extract<31:0>(v8151)
  t432 = -(v8133)
  t433 = extract<63:56>(v8133)
  t434 = extract<55:48>(v8133)
  t435 = extract<47:40>(v8133)
  t436 = extract<39:32>(v8133)
  t437 = extract<31:24>(v8133)
  t438 = extract<23:16>(v8133)
  t439 = extract<15:8>(v8133)
  t440 = -(v8198)
  t441 = extract<63:56>(v7855)
  t442 = extract<55:48>(v7855)
  t443 = extract<47:40>(v7855)
  t444 = extract<39:32>(v7855)
  t445 = extract<31:24>(v7855)
  t446 = extract<23:16>(v7855)
  t447 = extract<15:8>(v7855)
  t448 = extract<7:0>(v8279)
  t449 = (0x2 * extract<7:0>(v8279))
  t450 = (0x3 * extract<7:0>(v8279))
  t451 = (0x4 * extract<7:0>(v8279))
  t452 = (0x5 * extract<7:0>(v8279))
  t453 = (0x6 * extract<7:0>(v8279))
  t454 = (0x7 * extract<7:0>(v8279))
  t455 = (0x8 * extract<7:0>(v8279))
  t456 = (0x9 * extract<7:0>(v8279))
  t457 = (0xa * extract<7:0>(v8279))
  t458 = (0xb * extract<7:0>(v8279))
  t459 = (0xc * extract<7:0>(v8279))
  t460 = (0xd * extract<7:0>(v8279))
  t461 = (0xe * extract<7:0>(v8279))
  t462 = (0xf * extract<7:0>(v8279))
  t463 = (0x10 * extract<7:0>(v8279))
  t464 = (0x11 * extract<7:0>(v8279))
  t465 = (0x12 * extract<7:0>(v8279))
  t466 = (0x13 * extract<7:0>(v8279))
  t467 = (0x14 * extract<7:0>(v8279))
  t468 = (0x15 * extract<7:0>(v8279))
  t469 = (0x16 * extract<7:0>(v8279))
  t470 = (0x17 * extract<7:0>(v8279))
  t471 = (0x18 * extract<7:0>(v8279))
  t472 = (0x19 * extract<7:0>(v8279))
  t473 = (0x1a * extract<7:0>(v8279))
  t474 = (0x1b * extract<7:0>(v8279))
  t475 = (0x1c * extract<7:0>(v8279))
  t476 = (0x1d * extract<7:0>(v8279))
  t477 = (0x1e * extract<7:0>(v8279))
  t478 = (0x1f * extract<7:0>(v8279))
  t479 = (0x20 * extract<7:0>(v8279))
  t480 = (0x21 * extract<7:0>(v8279))
  t481 = (0x22 * extract<7:0>(v8279))
  t482 = (0x23 * extract<7:0>(v8279))
  t483 = (0x24 * extract<7:0>(v8279))
  t484 = (0x25 * extract<7:0>(v8279))
  t485 = (0x26 * extract<7:0>(v8279))
  t486 = (0x27 * extract<7:0>(v8279))
  t487 = (0x28 * extract<7:0>(v8279))
  t488 = (0x29 * extract<7:0>(v8279))
  t489 = (0x2a * extract<7:0>(v8279))
  t490 = (0x2b * extract<7:0>(v8279))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18022b3df: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180520e58: mov rbp, rsp
    rbp = v2809;

    // 0x180520e62: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180520e6d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180520e75: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x180520e94: mov rsi, rax
    rsi = v2859;

    // 0x180520eba: mov r9, rdi
    r9 = v2904;

    // 0x180520ed8: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x180520eea: setb bl
    rbx = t1;

    // 0x180520ef0: or bl, r9b
    rbx = t1;

    // 0x180520efb: mov rdi, rdx
    rdi = v2844;

    // 0x180520f05: add rcx, r8
    rcx = v2993;

    // 0x180520f08: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180520f14: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180520f20: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180520f29: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180520f38: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180520f44: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180520f53: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180520f6b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180520f7a: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180520f86: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180520f92: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180520fa1: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x180520fb0: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x180521000: add r8, rcx
    r8 = v3239;

    // 0x18052100d: mov rax, rdx
    rax = v3206;

    // 0x180521010: xor rax, r10
    rax = v3255;

    // 0x180521017: mov rcx, rax
    rcx = v3266;

    // 0x18052101e: mov r9, rax
    r9 = v3266;

    // 0x180521035: mov rbx, rdx
    rbx = v3206;

    // 0x180521038: xor rbx, r11
    rbx = v3302;

    // 0x18052103f: mov rcx, rbx
    rcx = v3313;

    // 0x180521046: mov rax, rbx
    rax = v3313;

    // 0x180521068: mov r11, rdx
    r11 = v3206;

    // 0x18052106b: xor r11, r10
    r11 = v3364;

    // 0x180521072: mov rcx, r11
    rcx = v3375;

    // 0x180521079: mov rbx, r11
    rbx = v3375;

    // 0x1805210b4: mov r11, rdx
    r11 = v3206;

    // 0x1805210b7: xor r11, r10
    r11 = v3447;

    // 0x1805210be: mov rcx, r11
    rcx = v3458;

    // 0x1805210c5: mov rbx, r11
    rbx = v3458;

    // 0x1805210e6: mov rcx, rdx
    rcx = v3206;

    // 0x1805210e9: mov rsi, r14
    rsi = v2949;

    // 0x1805210f0: sub dl, sil
    rdx = t2;

    // 0x1805210fa: mov rax, rcx
    rax = v3514;

    // 0x180521101: mov r10, rcx
    r10 = v3514;

    // 0x180521108: mov r9, rcx
    r9 = v3514;

    // 0x1805211d3: mul dl
    rax = t3;

    // 0x1805211d5: add al, sil
    rax = t4;

    // 0x180521209: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2844;

    // 0x180521234: imul r8, rax
    r8 = v3977;

    // 0x180521272: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2936;

    // 0x180521276: imul r10, rdx
    r10 = v4027;

    // 0x1805212ba: imul r10, rax
    r10 = v4119;

    // 0x1805212ce: imul r9, rdx
    r9 = v4158;

    // 0x1805212e2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3126;

    // 0x1805212e6: sub rcx, rsi
    rcx = t5;

    // 0x1805212f3: add r10, rcx
    r10 = t6;

    // 0x1805212f6: imul r10, rdx
    r10 = v4199;

    // 0x1805212fa: add r10, rsi
    r10 = t7;

    // 0x180521307: mov rax, qword ptr [rbp - 0x70]
    rax = v3139;

    // 0x18052130b: mov r11, rax
    r11 = v4221;

    // 0x18052130e: xor r11, rsi
    r11 = v4219;

    // 0x180521315: mov rcx, r11
    rcx = v4232;

    // 0x18052131c: mov rbx, r11
    rbx = v4232;

    // 0x180521333: mov r15, rax
    r15 = v4221;

    // 0x180521336: xor r15, r14
    r15 = v4268;

    // 0x18052133d: mov rcx, r15
    rcx = v4279;

    // 0x180521344: mov r11, r15
    r11 = v4279;

    // 0x180521366: mov r15, rax
    r15 = v4221;

    // 0x180521369: xor r15, r14
    r15 = v4330;

    // 0x180521370: mov rcx, r15
    rcx = v4341;

    // 0x18052137e: mov r12, r15
    r12 = v4341;

    // 0x1805213b6: mov r15, rax
    r15 = v4221;

    // 0x1805213b9: xor r15, rbx
    r15 = v4418;

    // 0x1805213c0: mov rcx, r15
    rcx = v4429;

    // 0x1805213c7: mov r12, r15
    r12 = v4429;

    // 0x1805213e8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2904;

    // 0x180521418: xor rax, rdx
    rax = v4531;

    // 0x18052141f: mov rcx, rax
    rcx = v4540;

    // 0x180521426: mov r14, rax
    r14 = v4540;

    // 0x180521450: mov rdi, rdx
    rdi = v4615;

    // 0x18052145d: mov r9, r12
    r9 = v4527;

    // 0x180521460: xor r9, r8
    r9 = v4619;

    // 0x180521467: mov rcx, r9
    rcx = v4630;

    // 0x18052146e: mov rdx, r9
    rdx = v4630;

    // 0x18052148f: mov r9, r12
    r9 = v4527;

    // 0x180521492: xor r9, r8
    r9 = v4688;

    // 0x180521499: mov rcx, r9
    rcx = v4699;

    // 0x1805214a0: mov r10, r9
    r10 = v4699;

    // 0x1805214cb: mov r10, r12
    r10 = v4527;

    // 0x1805214ce: xor r10, r8
    r10 = v4755;

    // 0x1805214d5: mov rcx, r10
    rcx = v4766;

    // 0x1805214dc: mov r11, r10
    r11 = v4766;

    // 0x180521501: mov rax, qword ptr [rbp - 0x28]
    rax = v3944;

    // 0x180521514: sub r8, rsi
    r8 = v4837;

    // 0x180521521: imul r8, rdi
    r8 = v4839;

    // 0x180521537: mov r9, r12
    r9 = v4527;

    // 0x18052153a: xor r9, rax
    r9 = v4880;

    // 0x180521541: mov rcx, r9
    rcx = v4891;

    // 0x180521548: mov r10, r9
    r10 = v4891;

    // 0x180521576: mov r10, rcx
    r10 = v4954;

    // 0x180521587: mov r9, r12
    r9 = v4527;

    // 0x18052158a: xor r9, rax
    r9 = v4974;

    // 0x180521591: mov rcx, r9
    rcx = v4985;

    // 0x180521598: mov rdi, r9
    rdi = v4985;

    // 0x1805215b3: add r8, rsi
    r8 = v4860;

    // 0x1805215b6: mov rax, rdi
    rax = v5025;

    // 0x1805215d3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3139;

    // 0x1805215d7: mov rsi, rdi
    rsi = v5073;

    // 0x1805215da: xor rsi, rdx
    rsi = v5071;

    // 0x1805215e1: mov rcx, rsi
    rcx = v5084;

    // 0x1805215e8: mov rax, rsi
    rax = v5084;

    // 0x1805215f6: add r14, r8
    r14 = v5043;

    // 0x18052160a: mov r8, rdi
    r8 = v5073;

    // 0x18052160d: xor r8, rsi
    r8 = v5136;

    // 0x180521614: mov rcx, r8
    rcx = v5147;

    // 0x18052161b: mov rdx, r8
    rdx = v5147;

    // 0x180521639: mov r8, rdi
    r8 = v5073;

    // 0x18052163c: xor r8, rsi
    r8 = v5194;

    // 0x180521643: mov rcx, r8
    rcx = v5205;

    // 0x18052164a: mov r9, r8
    r9 = v5205;

    // 0x180521651: shr r9, cl
    r9 = v5220;

    // 0x180521684: mov r11, qword ptr [rbp - 0x18]
    r11 = v2936;

    // 0x1805216a3: imul rsi, r8
    rsi = v5296;

    // 0x1805216a7: mov r9, rsi
    r9 = v5317;

    // 0x1805216ba: mov rsi, rdi
    rsi = v5073;

    // 0x1805216bd: xor rsi, rdx
    rsi = v5332;

    // 0x1805216c4: mov rcx, rsi
    rcx = v5343;

    // 0x1805216cb: mov r8, rsi
    r8 = v5343;

    // 0x180521700: xor rdi, rsi
    rdi = v5416;

    // 0x180521707: mov rcx, rdi
    rcx = v5425;

    // 0x18052170e: mov rdx, rdi
    rdx = v5425;

    // 0x18052173c: mov rbx, r9
    rbx = v5321;

    // 0x180521750: mov r10, qword ptr [rbp - 0x90]
    r10 = v3074;

    // 0x180521757: mov rdi, r10
    rdi = v5534;

    // 0x18052175a: xor rdi, rax
    rdi = t8;

    // 0x18052175d: imul rdi, rax
    rdi = t9;

    // 0x180521761: mov rcx, rdi
    rcx = v5545;

    // 0x180521764: shr rcx, 0x3c
    rcx = t10;

    // 0x180521768: mov rsi, rdi
    rsi = v5545;

    // 0x18052176b: shr rsi, 0x20
    rsi = t11;

    // 0x18052176f: shr rsi, cl
    rsi = t12;

    // 0x18052177f: xor rsi, rdi
    rsi = t13;

    // 0x180521782: imul rsi, rax
    rsi = t14;

    // 0x180521790: mov rdx, r10
    rdx = v5534;

    // 0x180521793: xor rdx, rax
    rdx = t15;

    // 0x180521796: imul rdx, rax
    rdx = t16;

    // 0x18052179a: mov rcx, rdx
    rcx = v5606;

    // 0x18052179d: shr rcx, 0x3c
    rcx = t17;

    // 0x1805217a1: mov rdi, rdx
    rdi = v5606;

    // 0x1805217a4: shr rdi, 0x20
    rdi = t18;

    // 0x1805217a8: shr rdi, cl
    rdi = t19;

    // 0x1805217ab: xor rdi, rdx
    rdi = t20;

    // 0x1805217ae: imul rdi, rax
    rdi = t21;

    // 0x1805217b2: xor rsi, rdi
    rsi = t22;

    // 0x1805217b5: mov r8, rdi
    r8 = v5642;

    // 0x1805217c2: xor rax, rsi
    rax = t23;

    // 0x1805217cf: mov rdi, r10
    rdi = v5534;

    // 0x1805217d2: xor rdi, rsi
    rdi = t24;

    // 0x1805217d5: imul rdi, rsi
    rdi = t25;

    // 0x1805217d9: mov rcx, rdi
    rcx = v5675;

    // 0x1805217dc: shr rcx, 0x3c
    rcx = t26;

    // 0x1805217e0: mov rdx, rdi
    rdx = v5675;

    // 0x1805217e3: shr rdx, 0x20
    rdx = t27;

    // 0x1805217e7: shr rdx, cl
    rdx = t28;

    // 0x1805217ea: xor rdx, rdi
    rdx = t29;

    // 0x1805217ed: imul rdx, rsi
    rdx = t30;

    // 0x1805217f1: xor rdx, r8
    rdx = t31;

    // 0x1805217f4: mov rsi, r8
    rsi = v5653;

    // 0x180521808: mov rdi, r10
    rdi = v5534;

    // 0x18052180b: xor rdi, r9
    rdi = t32;

    // 0x18052180e: imul rdi, r9
    rdi = t33;

    // 0x180521812: mov rcx, rdi
    rcx = v5746;

    // 0x180521815: shr rcx, 0x3c
    rcx = t34;

    // 0x180521819: mov r8, rdi
    r8 = v5746;

    // 0x18052181c: shr r8, 0x20
    r8 = t35;

    // 0x180521820: shr r8, cl
    r8 = t36;

    // 0x18052182d: xor rcx, rdx
    rcx = t37;

    // 0x180521830: or rcx, rax
    rcx = t38;

    // 0x180521833: xor r8, rdi
    r8 = t39;

    // 0x180521836: imul r8, r9
    r8 = t40;

    // 0x18052183a: xor r8, rsi
    r8 = t41;

    // 0x180521847: xor rax, r8
    rax = t42;

    // 0x180521858: mov r8, qword ptr [rbp - 0x20]
    r8 = v2904;

    // 0x18052185f: lea rsi, [rbx + r11]
    rsi = v5519;

    // 0x180521885: mov rdi, rdx
    rdi = v5875;

    // 0x18052188f: or rax, rcx
    rax = t43;

    // 0x180521897: sete al
    rax = t44;

    // 0x18052189d: mov r8, rax
    r8 = v5916;

    // 0x1805218b8: mov r9, r12
    r9 = v4527;

    // 0x1805218be: mov rdx, rax
    rdx = v5945;

    // 0x1805218d2: mov rsi, r9
    rsi = v5978;

    // 0x1805218d5: mov r15, qword ptr [rbp - 0x120]
    r15 = v4847;

    // 0x1805218dc: imul rsi, r15
    rsi = v5986;

    // 0x1805218e0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3035;

    // 0x1805218e4: sub rcx, rdx
    rcx = t45;

    // 0x1805218e7: sub rcx, rsi
    rcx = t46;

    // 0x1805218ea: mov r10, rsi
    r10 = v5990;

    // 0x1805218f4: add rcx, rax
    rcx = t47;

    // 0x1805218f7: mov r11, rcx
    r11 = v6025;

    // 0x18052191f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3061;

    // 0x180521923: xor rcx, rdx
    rcx = t48;

    // 0x180521933: add rax, rdx
    rax = t49;

    // 0x180521936: sub rax, rcx
    rax = t50;

    // 0x180521943: add rdx, rax
    rdx = t51;

    // 0x180521946: imul rdx, r15
    rdx = v6112;

    // 0x18052194a: mov rsi, r15
    rsi = v5988;

    // 0x18052194d: add rdx, rcx
    rdx = t52;

    // 0x180521950: mov r14, rdx
    r14 = v6126;

    // 0x180521953: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2949;

    // 0x180521957: mov rax, qword ptr [rbp - 0x48]
    rax = v3514;

    // 0x18052195b: sub eax, ecx
    rax = t53;

    // 0x180521961: imul edx, eax
    rdx = t53;

    // 0x180521964: mov rax, r8
    rax = v5923;

    // 0x180521967: or rax, rdi
    rax = v5892;

    // 0x18052196a: mov r8, rax
    r8 = v6157;

    // 0x180521971: mov rax, qword ptr [rbp - 0x28]
    rax = v4954;

    // 0x180521975: mov rdi, rax
    rdi = v6177;

    // 0x180521983: sub r9, rdi
    r9 = v6196;

    // 0x180521986: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5304;

    // 0x1805219a2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3048;

    // 0x1805219a9: imul r9, rbx
    r9 = t54;

    // 0x1805219ad: sub r9, r14
    r9 = t55;

    // 0x1805219b4: mov r11, rax
    r11 = v6177;

    // 0x1805219b7: mov r13, qword ptr [rbp - 0x60]
    r13 = v3100;

    // 0x1805219c2: add r12, r13
    r12 = v6251;

    // 0x1805219c9: sub r13, r14
    r13 = t56;

    // 0x1805219cc: mov r12, r14
    r12 = v6134;

    // 0x1805219d6: sub r13, r9
    r13 = v6284;

    // 0x1805219d9: mov r14, r9
    r14 = v6245;

    // 0x1805219e3: imul r13, rdi
    r13 = v6305;

    // 0x1805219ee: mov r9, rax
    r9 = v6177;

    // 0x1805219f1: mov rax, qword ptr [rbp - 0xa0]
    rax = v3113;

    // 0x180521a0e: mov r9, r8
    r9 = v6362;

    // 0x180521a11: mov r15, r8
    r15 = v6362;

    // 0x180521a14: sub r9, rax
    r9 = t57;

    // 0x180521a1b: mov r10, rdx
    r10 = v6151;

    // 0x180521a1e: add r10d, ecx
    r10 = t58;

    // 0x180521a21: add r10, r9
    r10 = t59;

    // 0x180521a24: imul r10, rdi
    r10 = v6400;

    // 0x180521a48: add rcx, r8
    rcx = v6429;

    // 0x180521a4b: mov rax, rsi
    rax = v6124;

    // 0x180521a4e: imul rcx, rsi
    rcx = v6431;

    // 0x180521a74: sub r8, rcx
    r8 = v6456;

    // 0x180521a84: imul rdx, rdi
    rdx = v6499;

    // 0x180521a8f: mov rsi, rdi
    rsi = v6212;

    // 0x180521aad: mov r11, qword ptr [rbp - 0x118]
    r11 = v5456;

    // 0x180521ab4: or rsi, r11
    rsi = v6524;

    // 0x180521ab7: mov rdi, rbx
    rdi = v6231;

    // 0x180521aba: sub rdi, r12
    rdi = t60;

    // 0x180521abd: sub rdi, r14
    rdi = v6578;

    // 0x180521ac0: sub rdi, r13
    rdi = t61;

    // 0x180521ac3: mov r14, rdi
    r14 = v6594;

    // 0x180521aca: sub r15, r10
    r15 = t62;

    // 0x180521aed: mov rbx, r11
    rbx = v6567;

    // 0x180521af0: or rbx, qword ptr [rbp - 0x10]
    rbx = v6157;

    // 0x180521af8: or r9, rbx
    r9 = v6666;

    // 0x180521afb: mov rax, qword ptr [rbp - 0x80]
    rax = v3087;

    // 0x180521aff: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3074;

    // 0x180521b06: sub rax, rdx
    rax = t63;

    // 0x180521b0d: add rax, rdx
    rax = v6689;

    // 0x180521b1e: xor rdx, r10
    rdx = t64;

    // 0x180521b21: imul rdx, r10
    rdx = t65;

    // 0x180521b25: mov rcx, rdx
    rcx = v6731;

    // 0x180521b28: shr rcx, 0x3c
    rcx = t66;

    // 0x180521b2c: mov rax, rdx
    rax = v6731;

    // 0x180521b2f: shr rax, 0x20
    rax = t67;

    // 0x180521b33: shr rax, cl
    rax = t68;

    // 0x180521b36: xor rax, rdx
    rax = t69;

    // 0x180521b39: imul rax, r10
    rax = t70;

    // 0x180521b3d: xor rax, qword ptr [rbp - 0x148]
    rax = t71;

    // 0x180521b4e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2831;

    // 0x180521b58: add r13, rax
    r13 = t72;

    // 0x180521b5b: sub rax, qword ptr [rbp - 0x138]
    rax = t73;

    // 0x180521b62: sub rax, qword ptr [rbp - 0x140]
    rax = t74;

    // 0x180521b69: sub rax, qword ptr [rbp - 0x150]
    rax = v6806;

    // 0x180521b70: mov r10, qword ptr [rbp - 0x130]
    r10 = v5877;

    // 0x180521b77: sub rax, r10
    rax = v6814;

    // 0x180521b84: add rdx, rax
    rdx = t75;

    // 0x180521b87: mov r12, qword ptr [rbp - 0x18]
    r12 = v5846;

    // 0x180521b8e: add r12, r10
    r12 = v6844;

    // 0x180521b91: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5916;

    // 0x180521b9c: add r12, rdx
    r12 = v6852;

    // 0x180521bb0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2949;

    // 0x180521bb4: sub rdx, rcx
    rdx = t76;

    // 0x180521bc1: add r10, rdx
    r10 = t77;

    // 0x180521bc4: or rsi, qword ptr [rbp - 0x28]
    rsi = v6569;

    // 0x180521bc8: imul rsi, r10
    rsi = v6895;

    // 0x180521be1: sub rdx, rsi
    rdx = t78;

    // 0x180521bee: add rax, rdx
    rax = t79;

    // 0x180521bf1: sub r10, rsi
    r10 = t80;

    // 0x180521bf4: add rsi, rcx
    rsi = t81;

    // 0x180521bf7: mov r15, qword ptr [rbp - 0x100]
    r15 = v5875;

    // 0x180521c02: sub r10, rax
    r10 = v6946;

    // 0x180521c05: add rsi, rax
    rsi = v6954;

    // 0x180521c12: add rax, rsi
    rax = t82;

    // 0x180521c19: add rax, r10
    rax = v6986;

    // 0x180521c34: mov r10, qword ptr [rbp - 0x160]
    r10 = v2673;

    // 0x180521c42: mov rax, qword ptr [rbp - 0x170]
    rax = v3009;

    // 0x180521c49: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3152;

    // 0x180521c50: sub rax, rcx
    rax = t83;

    // 0x180521c57: add rax, rcx
    rax = v7061;

    // 0x180521c5e: mov rax, qword ptr [rbp - 0x78]
    rax = v6025;

    // 0x180521c62: mov r9, qword ptr [rbp - 0x40]
    r9 = v6181;

    // 0x180521c66: sub rax, r9
    rax = v7094;

    // 0x180521c69: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6214;

    // 0x180521c70: sub rax, rsi
    rax = v7098;

    // 0x180521c77: mov rcx, rax
    rcx = v7116;

    // 0x180521c7a: mov rax, qword ptr [rbp - 0x110]
    rax = v5990;

    // 0x180521c85: add rax, r9
    rax = v7124;

    // 0x180521c88: add rax, rsi
    rax = v7132;

    // 0x180521c8b: mov rsi, rax
    rsi = v7140;

    // 0x180521c9b: add rax, rcx
    rax = v7120;

    // 0x180521ca2: mov r9, qword ptr [rbp - 0x178]
    r9 = v3191;

    // 0x180521cb1: mov rax, qword ptr [rbp - 0x98]
    rax = v3048;

    // 0x180521cb8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3178;

    // 0x180521cbf: sub rax, rcx
    rax = t84;

    // 0x180521cc2: imul rax, r9
    rax = v7199;

    // 0x180521cc6: add rax, rcx
    rax = t85;

    // 0x180521cc9: mov rcx, rax
    rcx = v7211;

    // 0x180521cd6: imul rax, rcx
    rax = t86;

    // 0x180521cda: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6134;

    // 0x180521ce1: sub rax, rcx
    rax = t87;

    // 0x180521ce4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6245;

    // 0x180521ceb: add rcx, rsi
    rcx = v7227;

    // 0x180521cee: sub rax, rsi
    rax = v7229;

    // 0x180521cf1: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6326;

    // 0x180521cf8: add rcx, rsi
    rcx = t88;

    // 0x180521cfb: sub rax, rsi
    rax = t89;

    // 0x180521cfe: add rcx, r14
    rcx = v7257;

    // 0x180521d01: sub rax, r14
    rax = v7265;

    // 0x180521d04: sub rdi, r14
    rdi = v6594;

    // 0x180521d0b: add rcx, rax
    rcx = v7273;

    // 0x180521d0e: sub rdi, rax
    rdi = v7289;

    // 0x180521d15: add rdi, rcx
    rdi = v7301;

    // 0x180521d1f: mov rax, qword ptr [rbp - 0x80]
    rax = v6703;

    // 0x180521d2a: mov rax, qword ptr [rbp - 0x50]
    rax = v6265;

    // 0x180521d44: add rax, qword ptr [rbp - 0xa0]
    rax = v3113;

    // 0x180521d5c: add rcx, qword ptr [rbp - 0x48]
    rcx = t90;

    // 0x180521d60: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6408;

    // 0x180521d67: add rax, rdx
    rax = t91;

    // 0x180521d6a: sub rcx, rdx
    rcx = t92;

    // 0x180521d6d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6616;

    // 0x180521d71: add rax, rdx
    rax = v7399;

    // 0x180521d74: sub rcx, rdx
    rcx = v7407;

    // 0x180521d81: add rdx, rcx
    rdx = t93;

    // 0x180521d89: add rdx, rax
    rdx = v7417;

    // 0x180521d93: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3139;

    // 0x180521d97: mov rax, rdi
    rax = v7466;

    // 0x180521d9a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3165;

    // 0x180521da4: imul rax, r9
    rax = v7472;

    // 0x180521dba: sub rsi, rdi
    rsi = v7470;

    // 0x180521dc0: sub rdx, rdi
    rdx = v7488;

    // 0x180521dc7: sub rsi, rdx
    rsi = v7500;

    // 0x180521dce: add rsi, rdx
    rsi = v7516;

    // 0x180521dd1: add rsi, rdi
    rsi = v7466;

    // 0x180521de5: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5025;

    // 0x180521dfa: add rcx, rax
    rcx = v7571;

    // 0x180521e0a: mov rdx, rcx
    rdx = v7583;

    // 0x180521e1e: add rcx, rax
    rcx = v7605;

    // 0x180521e51: mov r12, r10
    r12 = v7035;

    // 0x180521e63: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6649;

    // 0x180521e67: sub r8, rdx
    r8 = v6631;

    // 0x180521e7b: sub r8, rcx
    r8 = v7683;

    // 0x180521e8f: add rax, qword ptr [rbp - 0xb0]
    rax = v3022;

    // 0x180521e9d: add rax, qword ptr [rbp - 0xf0]
    rax = v7735;

    // 0x180521eab: add rax, rdx
    rax = v7751;

    // 0x180521eae: add rax, rcx
    rax = v7759;

    // 0x180521eb1: add rax, r8
    rax = v7767;

    // 0x180521ecc: pop rbp
    rbp = v2057;

    // 0x1803b9e2b: mov rsp, r12
    rsp = v7673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6998;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7075;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7160;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7321;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7340;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7353;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7447;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7540;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7833;

    // 0x180019c53: mov rbp, rdx
    rbp = v7843;

    // 0x180019c56: mov rsi, rcx
    rsi = v7841;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4211;

    // 0x180019c6b: mov rdi, r9
    rdi = v7855;

    // 0x180019c6e: imul rdi, rdx
    rdi = t94;

    // 0x180019c72: mov r8, rdi
    r8 = v8021;

    // 0x180019c75: shr r8, 0x20
    r8 = t95;

    // 0x180019c79: mov rcx, rdi
    rcx = v8021;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t96;

    // 0x180019c80: shr r8, cl
    r8 = t97;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8060;

    // 0x180019c97: sub rcx, r12
    rcx = v8062;

    // 0x180019ca3: xor rdi, r8
    rdi = t98;

    // 0x180019ca6: imul rdi, rdx
    rdi = t99;

    // 0x180019caa: xor rdi, r9
    rdi = t100;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8058;

    // 0x180019cb8: sub rcx, r13
    rcx = v8112;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8015;

    // 0x180019cc4: sub rax, r13
    rax = v8060;

    // 0x180019cd1: imul rcx, rdi
    rcx = t101;

    // 0x180019cdf: xor r15, rcx
    r15 = t102;

    // 0x180019ce7: mov rbp, rax
    rbp = v8135;

    // 0x180019cea: mov ecx, r15d
    rcx = t103;

    // 0x180019cfa: imul rcx, rdi
    rcx = t104;

    // 0x180019d08: xor rdx, rcx
    rdx = t105;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8189;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8196;

    // 0x180019d11: add rbp, rax
    rbp = v8135;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t106;

    // 0x180019d23: cmova rbp, rdx
    rbp = t107;

    // 0x180019d31: imul rax, rdi
    rax = t108;

    // 0x180019d44: xor rcx, r9
    rcx = t109;

    // 0x180019d47: xor rcx, rax
    rcx = t110;

    // 0x180019d54: imul rax, rdi
    rax = t111;

    // 0x180019d5f: sub r8, rax
    r8 = t112;

    // 0x180019d62: mov rdx, rbp
    rdx = v8242;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t120;
    *(uint8_t*)0x7fff001fee7e = t121;
    *(uint8_t*)0x7fff001fee7d = t122;
    *(uint8_t*)0x7fff001fee7c = t123;
    *(uint8_t*)0x7fff001fee7b = t124;
    *(uint8_t*)0x7fff001fee7a = t125;
    *(uint8_t*)0x7fff001fee79 = t126;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t134;
    *(uint8_t*)0x7fff001feebe = t135;
    *(uint8_t*)0x7fff001feebd = t136;
    *(uint8_t*)0x7fff001feebc = t137;
    *(uint8_t*)0x7fff001feebb = t138;
    *(uint8_t*)0x7fff001feeba = t139;
    *(uint8_t*)0x7fff001feeb9 = t140;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t141;
    *(uint8_t*)0x7fff001feec6 = t142;
    *(uint8_t*)0x7fff001feec5 = t143;
    *(uint8_t*)0x7fff001feec4 = t144;
    *(uint8_t*)0x7fff001feec3 = t145;
    *(uint8_t*)0x7fff001feec2 = t146;
    *(uint8_t*)0x7fff001feec1 = t147;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t148;
    *(uint8_t*)0x7fff001feee6 = t149;
    *(uint8_t*)0x7fff001feee5 = t150;
    *(uint8_t*)0x7fff001feee4 = t151;
    *(uint8_t*)0x7fff001feee3 = t152;
    *(uint8_t*)0x7fff001feee2 = t153;
    *(uint8_t*)0x7fff001feee1 = t154;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t155;
    *(uint8_t*)0x7fff001feefe = t156;
    *(uint8_t*)0x7fff001feefd = t157;
    *(uint8_t*)0x7fff001feefc = t158;
    *(uint8_t*)0x7fff001feefb = t159;
    *(uint8_t*)0x7fff001feefa = t160;
    *(uint8_t*)0x7fff001feef9 = t161;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t162;
    *(uint8_t*)0x7fff001fef0e = t163;
    *(uint8_t*)0x7fff001fef0d = t164;
    *(uint8_t*)0x7fff001fef0c = t165;
    *(uint8_t*)0x7fff001fef0b = t166;
    *(uint8_t*)0x7fff001fef0a = t167;
    *(uint8_t*)0x7fff001fef09 = t168;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t169;
    *(uint8_t*)0x7fff001fef36 = t170;
    *(uint8_t*)0x7fff001fef35 = t171;
    *(uint8_t*)0x7fff001fef34 = t172;
    *(uint8_t*)0x7fff001fef33 = t173;
    *(uint8_t*)0x7fff001fef32 = t174;
    *(uint8_t*)0x7fff001fef31 = t175;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t183;
    *(uint8_t*)0x7fff001fef7e = t184;
    *(uint8_t*)0x7fff001fef7d = t185;
    *(uint8_t*)0x7fff001fef7c = t186;
    *(uint8_t*)0x7fff001fef7b = t187;
    *(uint8_t*)0x7fff001fef7a = t188;
    *(uint8_t*)0x7fff001fef79 = t189;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t190;
    *(uint8_t*)0x7fff001fefbe = t191;
    *(uint8_t*)0x7fff001fefbd = t192;
    *(uint8_t*)0x7fff001fefbc = t193;
    *(uint8_t*)0x7fff001fefbb = t194;
    *(uint8_t*)0x7fff001fefba = t195;
    *(uint8_t*)0x7fff001fefb9 = t196;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039ef0e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18022b3f0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18022b3fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18022b410: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18022b422: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18022b437: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180520e57: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180520e66: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x98;
    *(uint8_t*)0x7fff001fed8e = 0x40;
    *(uint8_t*)0x7fff001fed8d = 0xd8;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0xb;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180520eb3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xd4500f913d87e6de;

    // 0x180520ebd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x180520ecd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xac57c2afc78b166;

    // 0x180520ed4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x180520ee7: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xac57c2afc78b165;

    // 0x180520efe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2844;

    // 0x180520f0d: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t197;
    *(uint8_t*)0x7fff001fecc6 = t198;
    *(uint8_t*)0x7fff001fecc5 = t199;
    *(uint8_t*)0x7fff001fecc4 = t200;
    *(uint8_t*)0x7fff001fecc3 = t201;
    *(uint8_t*)0x7fff001fecc2 = t202;
    *(uint8_t*)0x7fff001fecc1 = t203;
    *(uint64_t*)0x7fff001fecc0 = v3009;

    // 0x180520f19: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v3022;

    // 0x180520f25: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t204;
    *(uint8_t*)0x7fff001fedbe = t205;
    *(uint8_t*)0x7fff001fedbd = t206;
    *(uint8_t*)0x7fff001fedbc = t207;
    *(uint8_t*)0x7fff001fedbb = t208;
    *(uint8_t*)0x7fff001fedba = t209;
    *(uint8_t*)0x7fff001fedb9 = t210;
    *(uint64_t*)0x7fff001fedb8 = v3035;

    // 0x180520f31: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t211;
    *(uint8_t*)0x7fff001fed9e = t212;
    *(uint8_t*)0x7fff001fed9d = t213;
    *(uint8_t*)0x7fff001fed9c = t214;
    *(uint8_t*)0x7fff001fed9b = t215;
    *(uint8_t*)0x7fff001fed9a = t216;
    *(uint8_t*)0x7fff001fed99 = t217;
    *(uint64_t*)0x7fff001fed98 = v3048;

    // 0x180520f40: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t218;
    *(uint8_t*)0x7fff001fede6 = t219;
    *(uint8_t*)0x7fff001fede5 = t220;
    *(uint8_t*)0x7fff001fede4 = t221;
    *(uint8_t*)0x7fff001fede3 = t222;
    *(uint8_t*)0x7fff001fede2 = t223;
    *(uint8_t*)0x7fff001fede1 = t224;
    *(uint64_t*)0x7fff001fede0 = v3061;

    // 0x180520f4c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t225;
    *(uint8_t*)0x7fff001feda6 = t226;
    *(uint8_t*)0x7fff001feda5 = t227;
    *(uint8_t*)0x7fff001feda4 = t228;
    *(uint8_t*)0x7fff001feda3 = t229;
    *(uint8_t*)0x7fff001feda2 = t230;
    *(uint8_t*)0x7fff001feda1 = t231;
    *(uint64_t*)0x7fff001feda0 = v3074;

    // 0x180520f5b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t232;
    *(uint8_t*)0x7fff001fedb6 = t233;
    *(uint8_t*)0x7fff001fedb5 = t234;
    *(uint8_t*)0x7fff001fedb4 = t235;
    *(uint8_t*)0x7fff001fedb3 = t236;
    *(uint8_t*)0x7fff001fedb2 = t237;
    *(uint8_t*)0x7fff001fedb1 = t238;
    *(uint64_t*)0x7fff001fedb0 = v3087;

    // 0x180520f67: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3100;

    // 0x180520f73: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t239;
    *(uint8_t*)0x7fff001fed96 = t240;
    *(uint8_t*)0x7fff001fed95 = t241;
    *(uint8_t*)0x7fff001fed94 = t242;
    *(uint8_t*)0x7fff001fed93 = t243;
    *(uint8_t*)0x7fff001fed92 = t244;
    *(uint8_t*)0x7fff001fed91 = t245;
    *(uint64_t*)0x7fff001fed90 = v3113;

    // 0x180520f82: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t246;
    *(uint8_t*)0x7fff001fee06 = t247;
    *(uint8_t*)0x7fff001fee05 = t248;
    *(uint8_t*)0x7fff001fee04 = t249;
    *(uint8_t*)0x7fff001fee03 = t250;
    *(uint8_t*)0x7fff001fee02 = t251;
    *(uint8_t*)0x7fff001fee01 = t252;
    *(uint64_t*)0x7fff001fee00 = v3126;

    // 0x180520f8e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3139;

    // 0x180520f9a: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t253;
    *(uint8_t*)0x7fff001fecce = t254;
    *(uint8_t*)0x7fff001feccd = t255;
    *(uint8_t*)0x7fff001feccc = t256;
    *(uint8_t*)0x7fff001feccb = t257;
    *(uint8_t*)0x7fff001fecca = t258;
    *(uint8_t*)0x7fff001fecc9 = t259;
    *(uint64_t*)0x7fff001fecc8 = v3152;

    // 0x180520fa9: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xd8;
    *(uint8_t*)0x7fff001fecae = 0xcc;
    *(uint8_t*)0x7fff001fecad = 0xf5;
    *(uint8_t*)0x7fff001fecac = 0x5e;
    *(uint8_t*)0x7fff001fecab = 0x4e;
    *(uint8_t*)0x7fff001fecaa = 0xa8;
    *(uint8_t*)0x7fff001feca9 = 0xed;
    *(uint64_t*)0x7fff001feca8 = v3165;

    // 0x180520fb8: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x27;
    *(uint8_t*)0x7fff001fecb6 = 0xbf;
    *(uint8_t*)0x7fff001fecb5 = 0x55;
    *(uint8_t*)0x7fff001fecb4 = 0x33;
    *(uint8_t*)0x7fff001fecb3 = 0x60;
    *(uint8_t*)0x7fff001fecb2 = 0xcc;
    *(uint8_t*)0x7fff001fecb1 = 0x32;
    *(uint64_t*)0x7fff001fecb0 = v3178;

    // 0x180520fc7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0xe1;
    *(uint8_t*)0x7fff001fecba = 0x97;
    *(uint8_t*)0x7fff001fecb9 = 0xf9;
    *(uint64_t*)0x7fff001fecb8 = v3191;

    // 0x1805210ec: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t260;
    *(uint8_t*)0x7fff001fedfe = t261;
    *(uint8_t*)0x7fff001fedfd = t262;
    *(uint8_t*)0x7fff001fedfc = t263;
    *(uint8_t*)0x7fff001fedfb = t264;
    *(uint8_t*)0x7fff001fedfa = t265;
    *(uint8_t*)0x7fff001fedf9 = t266;
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x180521111: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3514;

    // 0x18052111a: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521132: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521158: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521189: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180521199: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805211ad: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805211cf: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3877;

    // 0x1805211e2: mov byte ptr [rcx + r8], al
    *(uint8_t*)0x7fff001ff02f = t267;
    *(uint8_t*)0x7fff001ff02f = t267;

    // 0x1805211f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4dca0b420a61401d;

    // 0x180521203: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4dca0b420a61401e;

    // 0x180521238: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3944;

    // 0x180521377: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180521430: mov qword ptr [r9 + r15], r10
    *(uint8_t*)0x7fff001ff027 = t268;
    *(uint8_t*)0x7fff001ff026 = t269;
    *(uint8_t*)0x7fff001ff025 = t270;
    *(uint8_t*)0x7fff001ff024 = t271;
    *(uint8_t*)0x7fff001ff023 = t272;
    *(uint8_t*)0x7fff001ff022 = t273;
    *(uint8_t*)0x7fff001ff021 = t274;
    *(uint64_t*)0x7fff001ff020 = v4211;

    // 0x18052144a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x840fefc49953e6ee;

    // 0x18052147a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x18052151a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4847;

    // 0x180521566: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5b42ca54253c2956;

    // 0x180521579: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4954;

    // 0x1805215ac: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xb2;
    *(uint8_t*)0x7fff001fecde = 0x36;
    *(uint8_t*)0x7fff001fecdd = 0x92;
    *(uint8_t*)0x7fff001fecdc = 0x36;
    *(uint8_t*)0x7fff001fecdb = 0x9e;
    *(uint8_t*)0x7fff001fecda = 0x57;
    *(uint8_t*)0x7fff001fecd9 = 0xca;
    *(uint64_t*)0x7fff001fecd8 = v5025;

    // 0x18052167e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x72;

    // 0x18052169c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5304;

    // 0x1805216ef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2cc5c5d2207a4cec;

    // 0x18052171e: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5456;

    // 0x180521732: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x88;
    *(uint8_t*)0x7fff001fecfe = 0x99;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0xd4;
    *(uint8_t*)0x7fff001fecfb = 0x6d;
    *(uint8_t*)0x7fff001fecfa = 0x82;
    *(uint8_t*)0x7fff001fecf9 = 0xea;
    *(uint64_t*)0x7fff001fecf8 = v5117;

    // 0x18052173f: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x20;
    *(uint8_t*)0x7fff001fecf6 = 0xca;
    *(uint8_t*)0x7fff001fecf5 = 0xb8;
    *(uint8_t*)0x7fff001fecf4 = 0x40;
    *(uint8_t*)0x7fff001fecf3 = 0xc7;
    *(uint8_t*)0x7fff001fecf2 = 0x86;
    *(uint8_t*)0x7fff001fecf1 = 0xc1;
    *(uint64_t*)0x7fff001fecf0 = v5321;

    // 0x1805217f7: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t275;
    *(uint8_t*)0x7fff001fecee = t276;
    *(uint8_t*)0x7fff001feced = t277;
    *(uint8_t*)0x7fff001fecec = t278;
    *(uint8_t*)0x7fff001feceb = t279;
    *(uint8_t*)0x7fff001fecea = t280;
    *(uint8_t*)0x7fff001fece9 = t281;
    *(uint64_t*)0x7fff001fece8 = v5653;

    // 0x18052184e: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5818;

    // 0x180521866: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0x63;
    *(uint8_t*)0x7fff001fee1d = 0xdc;
    *(uint8_t*)0x7fff001fee1c = 0x15;
    *(uint8_t*)0x7fff001fee1b = 0x35;
    *(uint8_t*)0x7fff001fee1a = 0x9;
    *(uint8_t*)0x7fff001fee19 = 0xac;
    *(uint64_t*)0x7fff001fee18 = v5846;

    // 0x18052187e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5877;

    // 0x180521888: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5875;

    // 0x1805218a0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5916;

    // 0x1805218c1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xad;
    *(uint8_t*)0x7fff001fee16 = 0xc9;
    *(uint8_t*)0x7fff001fee15 = 0xd7;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x75;
    *(uint8_t*)0x7fff001fee12 = 0xd5;
    *(uint8_t*)0x7fff001fee11 = 0xac;
    *(uint64_t*)0x7fff001fee10 = v5945;

    // 0x1805218ed: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x60;
    *(uint8_t*)0x7fff001fed26 = 0x3c;
    *(uint8_t*)0x7fff001fed25 = 0xcc;
    *(uint8_t*)0x7fff001fed24 = 0xf3;
    *(uint8_t*)0x7fff001fed23 = 0x55;
    *(uint8_t*)0x7fff001fed22 = 0x57;
    *(uint8_t*)0x7fff001fed21 = 0xac;
    *(uint64_t*)0x7fff001fed20 = v5990;

    // 0x1805218fa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t282;
    *(uint8_t*)0x7fff001fedbe = t283;
    *(uint8_t*)0x7fff001fedbd = t284;
    *(uint8_t*)0x7fff001fedbc = t285;
    *(uint8_t*)0x7fff001fedbb = t286;
    *(uint8_t*)0x7fff001fedba = t287;
    *(uint8_t*)0x7fff001fedb9 = t288;
    *(uint64_t*)0x7fff001fedb8 = v6025;

    // 0x18052190b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0xf9;
    *(uint8_t*)0x7fff001fedad = 0xa2;
    *(uint8_t*)0x7fff001fedac = 0x7b;
    *(uint8_t*)0x7fff001fedab = 0x23;
    *(uint8_t*)0x7fff001fedaa = 0xa6;
    *(uint8_t*)0x7fff001feda9 = 0xb8;
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x18052195b: sub eax, ecx
    *(bytes<0>*)<sym> = t289;

    // 0x18052196d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6157;

    // 0x18052197c: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6181;

    // 0x180521991: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6214;

    // 0x1805219c5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v6265;

    // 0x1805219cf: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t290;
    *(uint8_t*)0x7fff001fed76 = t291;
    *(uint8_t*)0x7fff001fed75 = t292;
    *(uint8_t*)0x7fff001fed74 = t293;
    *(uint8_t*)0x7fff001fed73 = t294;
    *(uint8_t*)0x7fff001fed72 = t295;
    *(uint8_t*)0x7fff001fed71 = t296;
    *(uint64_t*)0x7fff001fed70 = v6134;

    // 0x1805219dc: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6245;

    // 0x1805219e7: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t297;
    *(uint8_t*)0x7fff001fed66 = t298;
    *(uint8_t*)0x7fff001fed65 = t299;
    *(uint8_t*)0x7fff001fed64 = t300;
    *(uint8_t*)0x7fff001fed63 = t301;
    *(uint8_t*)0x7fff001fed62 = t302;
    *(uint8_t*)0x7fff001fed61 = t303;
    *(uint64_t*)0x7fff001fed60 = v6326;

    // 0x1805219fc: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6345;

    // 0x180521a17: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t304;
    *(uint8_t*)0x7fff001fedee = t305;
    *(uint8_t*)0x7fff001feded = t306;
    *(uint8_t*)0x7fff001fedec = t307;
    *(uint8_t*)0x7fff001fedeb = t308;
    *(uint8_t*)0x7fff001fedea = t309;
    *(uint8_t*)0x7fff001fede9 = t310;
    *(uint64_t*)0x7fff001fede8 = v6370;

    // 0x180521a1e: add r10d, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x180521a28: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t312;
    *(uint8_t*)0x7fff001fed5e = t313;
    *(uint8_t*)0x7fff001fed5d = t314;
    *(uint8_t*)0x7fff001fed5c = t315;
    *(uint8_t*)0x7fff001fed5b = t316;
    *(uint8_t*)0x7fff001fed5a = t317;
    *(uint8_t*)0x7fff001fed59 = t318;
    *(uint64_t*)0x7fff001fed58 = v6408;

    // 0x180521a52: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0x66;
    *(uint8_t*)0x7fff001fed3d = 0xdc;
    *(uint8_t*)0x7fff001fed3c = 0x2b;
    *(uint8_t*)0x7fff001fed3b = 0x92;
    *(uint8_t*)0x7fff001fed3a = 0x77;
    *(uint8_t*)0x7fff001fed39 = 0xf6;
    *(uint64_t*)0x7fff001fed38 = v6441;

    // 0x180521a6d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6474;

    // 0x180521a88: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xdf;
    *(uint8_t*)0x7fff001fed56 = 0x35;
    *(uint8_t*)0x7fff001fed55 = 0x47;
    *(uint8_t*)0x7fff001fed54 = 0xbf;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0x7a;
    *(uint8_t*)0x7fff001fed51 = 0xd6;
    *(uint64_t*)0x7fff001fed50 = v6507;

    // 0x180521ad1: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6616;

    // 0x180521ae9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6649;

    // 0x180521b10: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t319;
    *(uint8_t*)0x7fff001fedb6 = t320;
    *(uint8_t*)0x7fff001fedb5 = t321;
    *(uint8_t*)0x7fff001fedb4 = t322;
    *(uint8_t*)0x7fff001fedb3 = t323;
    *(uint8_t*)0x7fff001fedb2 = t324;
    *(uint8_t*)0x7fff001fedb1 = t325;
    *(uint64_t*)0x7fff001fedb0 = v6703;

    // 0x180521c30: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x3a;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0xb3;
    *(uint8_t*)0x7fff001fedfc = 0x65;
    *(uint8_t*)0x7fff001fedfb = 0x7d;
    *(uint8_t*)0x7fff001fedfa = 0x4d;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v7016;

    // 0x180521c3b: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0x92;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0x65;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0x4d;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x180521c3e: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v6998;

    // 0x180521c5a: mov qword ptr [r10 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t333;
    *(uint8_t*)0x7fff001fee7e = t334;
    *(uint8_t*)0x7fff001fee7d = t335;
    *(uint8_t*)0x7fff001fee7c = t336;
    *(uint8_t*)0x7fff001fee7b = t337;
    *(uint8_t*)0x7fff001fee7a = t338;
    *(uint8_t*)0x7fff001fee79 = t339;
    *(uint64_t*)0x7fff001fee78 = v7075;

    // 0x180521c9e: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7160;

    // 0x180521d18: mov qword ptr [r10 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
    *(uint64_t*)0x7fff001feec0 = v7321;

    // 0x180521d23: mov qword ptr [r10 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
    *(uint64_t*)0x7fff001fef08 = v7340;

    // 0x180521d2e: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7353;

    // 0x180521d8c: mov qword ptr [r10 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t354;
    *(uint8_t*)0x7fff001fef66 = t355;
    *(uint8_t*)0x7fff001fef65 = t356;
    *(uint8_t*)0x7fff001fef64 = t357;
    *(uint8_t*)0x7fff001fef63 = t358;
    *(uint8_t*)0x7fff001fef62 = t359;
    *(uint8_t*)0x7fff001fef61 = t360;
    *(uint64_t*)0x7fff001fef60 = v7447;

    // 0x180521dd4: mov qword ptr [r10 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7540;

    // 0x180521e21: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7617;

    // 0x180521e32: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7636;

    // 0x180521e43: mov qword ptr [r10 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7649;

    // 0x180521e4a: mov qword ptr [r10 + 0x1b0], r13
    *(uint8_t*)0x7fff001feff7 = t361;
    *(uint8_t*)0x7fff001feff6 = t362;
    *(uint8_t*)0x7fff001feff5 = t363;
    *(uint8_t*)0x7fff001feff4 = t364;
    *(uint8_t*)0x7fff001feff3 = t365;
    *(uint8_t*)0x7fff001feff2 = t366;
    *(uint8_t*)0x7fff001feff1 = t367;
    *(uint64_t*)0x7fff001feff0 = v6790;

    // 0x1803b9e2e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9e33;

    // 0x1803b9e3b: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9e40;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t368;
    *(uint8_t*)0x7fff001feff6 = t369;
    *(uint8_t*)0x7fff001feff5 = t370;
    *(uint8_t*)0x7fff001feff4 = t371;
    *(uint8_t*)0x7fff001feff3 = t372;
    *(uint8_t*)0x7fff001feff2 = t373;
    *(uint8_t*)0x7fff001feff1 = t374;
    *(uint64_t*)0x7fff001feff0 = v7849;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t375;
    *(uint8_t*)0x7fff001fefee = t376;
    *(uint8_t*)0x7fff001fefed = t377;
    *(uint8_t*)0x7fff001fefec = t378;
    *(uint8_t*)0x7fff001fefeb = t379;
    *(uint8_t*)0x7fff001fefea = t380;
    *(uint8_t*)0x7fff001fefe9 = t381;
    *(uint64_t*)0x7fff001fefe8 = v7853;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t382;
    *(uint8_t*)0x7fff001fefe6 = t383;
    *(uint8_t*)0x7fff001fefe5 = t384;
    *(uint8_t*)0x7fff001fefe4 = t385;
    *(uint8_t*)0x7fff001fefe3 = t386;
    *(uint8_t*)0x7fff001fefe2 = t387;
    *(uint8_t*)0x7fff001fefe1 = t388;
    *(uint64_t*)0x7fff001fefe0 = v7873;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7863;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t389;
    *(uint8_t*)0x7fff001fefd6 = t390;
    *(uint8_t*)0x7fff001fefd5 = t391;
    *(uint8_t*)0x7fff001fefd4 = t392;
    *(uint8_t*)0x7fff001fefd3 = t393;
    *(uint8_t*)0x7fff001fefd2 = t394;
    *(uint8_t*)0x7fff001fefd1 = t395;
    *(uint64_t*)0x7fff001fefd0 = v7869;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t396;
    *(uint8_t*)0x7fff001fefce = t397;
    *(uint8_t*)0x7fff001fefcd = t398;
    *(uint8_t*)0x7fff001fefcc = t399;
    *(uint8_t*)0x7fff001fefcb = t400;
    *(uint8_t*)0x7fff001fefca = t401;
    *(uint8_t*)0x7fff001fefc9 = t402;
    *(uint64_t*)0x7fff001fefc8 = v7827;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t403;
    *(uint8_t*)0x7fff001fefc6 = t404;
    *(uint8_t*)0x7fff001fefc5 = t405;
    *(uint8_t*)0x7fff001fefc4 = t406;
    *(uint8_t*)0x7fff001fefc3 = t407;
    *(uint8_t*)0x7fff001fefc2 = t408;
    *(uint8_t*)0x7fff001fefc1 = t409;
    *(uint64_t*)0x7fff001fefc0 = v7883;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
    *(uint64_t*)0x7fff001fefb8 = v7861;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8015;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8015;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
    *(uint64_t*)0x7fff001fefb0 = v8009;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8114;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t424;
    *(uint8_t*)0x7fff001fef86 = t425;
    *(uint8_t*)0x7fff001fef85 = t426;
    *(uint8_t*)0x7fff001fef84 = t427;
    *(uint8_t*)0x7fff001fef83 = t428;
    *(uint8_t*)0x7fff001fef82 = t429;
    *(uint8_t*)0x7fff001fef81 = t430;
    *(uint64_t*)0x7fff001fef80 = v8011;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t432;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t433;
    *(uint8_t*)0x7fff001fefae = t434;
    *(uint8_t*)0x7fff001fefad = t435;
    *(uint8_t*)0x7fff001fefac = t436;
    *(uint8_t*)0x7fff001fefab = t437;
    *(uint8_t*)0x7fff001fefaa = t438;
    *(uint8_t*)0x7fff001fefa9 = t439;
    *(uint64_t*)0x7fff001fefa8 = v8133;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t441;
    *(uint8_t*)0x7fff001fefa6 = t442;
    *(uint8_t*)0x7fff001fefa5 = t443;
    *(uint8_t*)0x7fff001fefa4 = t444;
    *(uint8_t*)0x7fff001fefa3 = t445;
    *(uint8_t*)0x7fff001fefa2 = t446;
    *(uint8_t*)0x7fff001fefa1 = t447;
    *(uint64_t*)0x7fff001fefa0 = v7855;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;
```
