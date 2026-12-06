# Devirtualized pseudocode — chain driver_140468b30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468b30` |
| seed | `0xb80b20e7471be13e` |
| insns_emulated | `3771` |
| expected_insns | `1093` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc839ca009d0821cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 6489 |
| stmts after lifting | 2367 |
| constant-only writes before fold | 1146 |
| constant-only writes after fold  | 1146 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xc839ca009d080d5d
   rcx = 0x0
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc839ca009d0821cf
```

## CSE common sub-expressions

```
    t1 = (v2796 + v2053)
    t2 = (v2824 - v2803)
    t3 = (v2834 + v2826)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = concat(extract<63:8>(v2403), 0x1)
    t6 = (v2939 + v2803)
    t7 = (v2982 * v2811)
    t8 = (v2990 ^ v2988)
    t9 = (v2994 * v2988)
   t10 = (v3005 >> 0x3c)
   t11 = (v3014 >> 0x20)
   t12 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
   t13 = (v3023 ^ v3001)
   t14 = (v3030 * v2988)
   t15 = (v3043 ^ v3041)
   t16 = (v3047 * v3041)
   t17 = (v3058 >> 0x3c)
   t18 = (v3067 >> 0x20)
   t19 = (v3069 >> (zext<64>(extract<7:0>(v3060)) & 0x3f))
   t20 = (v3076 ^ v3054)
   t21 = (v3083 * v3041)
   t22 = (v3090 ^ v3037)
   t23 = (v3101 ^ v3094)
   t24 = (v3112 ^ v3110)
   t25 = (v3127 * v3110)
   t26 = (v3138 >> 0x3c)
   t27 = (v3147 >> 0x20)
   t28 = (v3149 >> (zext<64>(extract<7:0>(v3140)) & 0x3f))
   t29 = (v3156 ^ v3134)
   t30 = (v3163 * v3110)
   t31 = (v3170 ^ v3037)
   t32 = (v3192 ^ v3174)
   t33 = (v3194 | v3103)
   t34 = concat(0x0, ((v3213 == 1) ? 0x1 : 0x0))
   t35 = (v3219 ^ v3217)
   t36 = (v3221 * v3217)
   t37 = (v3232 >> 0x3c)
   t38 = (v3241 >> 0x20)
   t39 = (v3243 >> (zext<64>(extract<7:0>(v3234)) & 0x3f))
   t40 = (v3250 ^ v3228)
   t41 = (v3257 * v3217)
   t42 = (v3264 ^ v3037)
   t43 = concat(0x0, ((v3290 == 1) ? 0x1 : 0x0))
   t44 = (v3300 ^ v3298)
   t45 = (v3302 * v3298)
   t46 = (v3313 >> 0x3c)
   t47 = (v3322 >> 0x20)
   t48 = (v3324 >> (zext<64>(extract<7:0>(v3315)) & 0x3f))
   t49 = zext<?>(v3338)
   t50 = (v3331 ^ v3309)
   t51 = (v3357 * v3298)
   t52 = (v3370 ^ v3368)
   t53 = (v3372 * v3368)
   t54 = (v3383 >> 0x3c)
   t55 = (v3392 >> 0x20)
   t56 = (v3394 >> (zext<64>(extract<7:0>(v3385)) & 0x3f))
   t57 = (v3401 ^ v3379)
   t58 = (v3408 * v3368)
   t59 = (v3415 ^ v3364)
   t60 = (v3430 ^ v3428)
   t61 = (v3443 * v3428)
   t62 = (v3454 >> 0x3c)
   t63 = (v3463 >> 0x20)
   t64 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t65 = (v3479 ^ v3419)
   t66 = (v3472 ^ v3450)
   t67 = (v3488 * v3428)
   t68 = (v3495 ^ v3426)
   t69 = (v3517 ^ v3499)
   t70 = (v3519 | v3481)
   t71 = concat(extract<63:8>(v3526), ((v3531 == 1) ? 0x1 : 0x0))
   t72 = (v3537 ^ v3535)
   t73 = (v3539 * v3535)
   t74 = (v3550 >> 0x3c)
   t75 = (v3559 >> 0x20)
   t76 = (v3561 >> (zext<64>(extract<7:0>(v3552)) & 0x3f))
   t77 = (v3568 ^ v3546)
   t78 = (v3575 * v3535)
   t79 = concat(extract<63:8>(v3526), 0x0)
   t80 = (v3582 ^ v3426)
   t81 = concat(0x0, ((v3608 == 1) ? 0x1 : 0x0))
   t82 = (v3982 ^ v3821)
   t83 = (v4043 >> 0x1d)
   t84 = (v3821 - v4045)
   t85 = (v4075 + v4045)
   t86 = (v4109 & v4036)
   t87 = (v4206 - v4117)
   t88 = (v4221 + v4213)
   t89 = (v4231 + v4117)
   t90 = (v4745 * v4743)
   t91 = (v4781 * v4779)
   t92 = (v4787 + v4783)
   t93 = (v4808 * v4789)
   t94 = (v4783 - v4810)
   t95 = (v3862 + v4825)
   t96 = (v5701 ^ v5699)
   t97 = (v5703 * v5699)
   t98 = (v5714 >> 0x3c)
   t99 = (v5723 >> 0x20)
  t100 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t101 = (v5732 ^ v5710)
  t102 = (v5739 * v5699)
  t103 = (v5746 ^ v3037)
  t104 = (v5799 + v5750)
  t105 = (v5958 * (v3836 + v4747))
  t106 = (v5975 - v5960)
  t107 = (v5801 * v5956)
  t108 = (v6043 - v6015)
  t109 = (v6045 + 0x623a9)
  t110 = (v6061 + v6015)
  t111 = (v6231 - v6238)
  t112 = (v6254 + v6246)
  t113 = (v6280 ^ v6276)
  t114 = (v6282 * v6276)
  t115 = (v6293 >> 0x3c)
  t116 = (v6302 >> 0x20)
  t117 = (v6304 >> (zext<64>(extract<7:0>(v6295)) & 0x3f))
  t118 = (v6311 ^ v6289)
  t119 = (v6327 ^ v6325)
  t120 = (v6329 * v6325)
  t121 = (v6340 >> 0x3c)
  t122 = (v6349 >> 0x20)
  t123 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
  t124 = (v6318 * v6276)
  t125 = (v6358 ^ v6336)
  t126 = (v6369 * v6325)
  t127 = (v6376 ^ v6365)
  t128 = (v6389 ^ v6387)
  t129 = (v6391 * v6387)
  t130 = (v6402 >> 0x3c)
  t131 = (v6411 >> 0x20)
  t132 = (v6413 >> (zext<64>(extract<7:0>(v6404)) & 0x3f))
  t133 = (v6427 ^ v6380)
  t134 = (v6420 ^ v6398)
  t135 = (v6436 * v6387)
  t136 = (v6443 ^ v6365)
  t137 = (v6454 ^ v6447)
  t138 = (v6474 - v6268)
  t139 = (v6456 | v6429)
  t140 = concat(extract<63:8>(v6490), ((v6495 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v6490), (((v6495 == 1) ? 0x1 : 0x0) & 0x1))
  t142 = (v6508 ^ v6506)
  t143 = (v6510 * v6506)
  t144 = (v6521 >> 0x3c)
  t145 = (v6530 >> 0x20)
  t146 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
  t147 = (v6539 ^ v6517)
  t148 = (v6546 * v6506)
  t149 = (v6553 ^ v6365)
  t150 = concat(0x0, ((v6579 == 1) ? 0x1 : 0x0))
  t151 = (v6587 ^ v6585)
  t152 = (v6589 * v6585)
  t153 = (v6600 >> 0x3c)
  t154 = (v6609 >> 0x20)
  t155 = (v6611 >> (zext<64>(extract<7:0>(v6602)) & 0x3f))
  t156 = zext<?>(v6626)
  t157 = zext<?>(v6629)
  t158 = (v6618 ^ v6596)
  t159 = (v6637 * v6585)
  t160 = (v6644 ^ v6365)
  t161 = (v6668 * v6278)
  t162 = (v6687 * v6278)
  t163 = (v6655 - v6268)
  t164 = (v6711 - v6486)
  t165 = (v6709 ^ v6727)
  t166 = (v6729 * v6727)
  t167 = (v6740 >> 0x3c)
  t168 = (v6749 >> 0x20)
  t169 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
  t170 = (v6765 + v6719)
  t171 = (v6758 ^ v6736)
  t172 = (v6775 * v6727)
  t173 = (v6782 ^ v3426)
  t174 = (v6767 * v6630)
  t175 = (v6806 + v6486)
  t176 = (v6810 + v6268)
  t177 = (v6786 - v6268)
  t178 = (v6820 - v6486)
  t179 = (v6828 - v6806)
  t180 = (v6855 - v6812)
  t181 = (v6877 + v6869)
  t182 = (v6812 + v3767)
  t183 = (v6903 + v6895)
  t184 = (v6976 * v6978)
  t185 = (v6997 * v6978)
  t186 = (v6978 >> 0x10)
  t187 = (v6968 ^ v7019)
  t188 = (v7026 & v6949)
  t189 = (v7033 << 0x10)
  t190 = (v7064 + v7057)
  t191 = (v7066 + v5977)
  t192 = (v7099 + v7095)
  t193 = (v7109 - v7095)
  t194 = (v3836 + v4747)
  t195 = (v7119 - v7101)
  t196 = (v7101 + v6980)
  t197 = (v7129 + v7131)
  t198 = (v7121 - v7131)
  t199 = (v7171 | v7151)
  t200 = (v7143 * v7187)
  t201 = (v7194 + v7135)
  t202 = (v7236 + v4825)
  t203 = (v7257 + v7253)
  t204 = (v7243 - v7253)
  t205 = (v7275 + v7267)
  t206 = (v7285 - v7259)
  t207 = (v7295 + v7259)
  t208 = (v7297 + v7305)
  t209 = (v7287 - v7305)
  t210 = (v7319 * v7198)
  t211 = (v7327 + v7311)
  t212 = (v7399 + v4747)
  t213 = (v7419 - v7415)
  t214 = (v7421 * v7180)
  t215 = (v7180 | v7086)
  t216 = (v7460 * v2811)
  t217 = (v7467 * v7451)
  t218 = (v7471 + v3045)
  t219 = (v7397 - v7525)
  t220 = (v7527 + v7376)
  t221 = (v7558 - v7525)
  t222 = (v7568 + v7545)
  t223 = (v7576 - v7586)
  t224 = (v7598 + v7590)
  t225 = (v7608 + v7586)
  t226 = (v7525 + v7612)
  t227 = -(v7612)
  t228 = (v7628 * v7198)
  t229 = (v7636 + v7620)
  t230 = (v7742 - v7734)
  t231 = (v7714 - v7734)
  t232 = (v7734 + v7752)
  t233 = (v7730 + v7752)
  t234 = (v7758 - v7752)
  t235 = -(v7774)
  t236 = (v7798 * v7800)
  t237 = (v7766 + v7802)
  t238 = (v7782 - v7802)
  t239 = (v7790 - v7802)
  t240 = (v7903 + v7415)
  t241 = (v7913 + v7905)
  t242 = (v7934 * v7451)
  t243 = (v7936 + v6670)
  t244 = (v7959 * v7961)
  t245 = (v7967 + v7963)
  t246 = (v7971 * v7969)
  t247 = (v7967 & 0xffffffffffffff00)
  t248 = (v7963 - v7973)
  t249 = (v7984 + v7977)
  t250 = (v8033 + v8010)
  t251 = (v7973 + v8012)
  t252 = (v8035 - v8012)
  t253 = (v8059 + v8043)
  t254 = (v7969 - v8043)
  t255 = (v8061 + v8077)
  t256 = (v8069 - v8077)
  t257 = (v8089 * v7198)
  t258 = (v8097 + v8081)
  t259 = (v8120 - v8122)
  t260 = (v8122 + v3767)
  t261 = (v8142 + v8140)
  t262 = (v8229 * v7800)
  t263 = (v8219 - v8237)
  t264 = (v8249 + v8241)
  t265 = (v8273 + v8271)
  t266 = (v8295 + v8237)
  t267 = (v8327 + v8319)
  t268 = (v8329 + v6919)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v2811)
  t354 = extract<55:48>(v2811)
  t355 = extract<47:40>(v2811)
  t356 = extract<39:32>(v2811)
  t357 = extract<31:24>(v2811)
  t358 = extract<23:16>(v2811)
  t359 = extract<15:8>(v2811)
  t360 = extract<63:56>(v3045)
  t361 = extract<55:48>(v3045)
  t362 = extract<47:40>(v3045)
  t363 = extract<39:32>(v3045)
  t364 = extract<31:24>(v3045)
  t365 = extract<23:16>(v3045)
  t366 = extract<15:8>(v3045)
  t367 = extract<63:56>(v3037)
  t368 = extract<55:48>(v3037)
  t369 = extract<47:40>(v3037)
  t370 = extract<39:32>(v3037)
  t371 = extract<31:24>(v3037)
  t372 = extract<23:16>(v3037)
  t373 = extract<15:8>(v3037)
  t374 = (v3268 - v3275)
  t375 = (extract<31:0>(v3294) & extract<31:0>(v3215))
  t376 = extract<63:56>(v3339)
  t377 = extract<55:48>(v3339)
  t378 = extract<47:40>(v3339)
  t379 = extract<39:32>(v3339)
  t380 = extract<31:24>(v3338)
  t381 = extract<23:16>(v3338)
  t382 = extract<15:8>(v3338)
  t383 = extract<63:56>(v3296)
  t384 = extract<55:48>(v3296)
  t385 = extract<47:40>(v3296)
  t386 = extract<39:32>(v3296)
  t387 = extract<31:24>(v3296)
  t388 = extract<23:16>(v3296)
  t389 = extract<15:8>(v3296)
  t390 = extract<63:56>(v3426)
  t391 = extract<55:48>(v3426)
  t392 = extract<47:40>(v3426)
  t393 = extract<39:32>(v3426)
  t394 = extract<31:24>(v3426)
  t395 = extract<23:16>(v3426)
  t396 = extract<15:8>(v3426)
  t397 = (v3593 - v3600)
  t398 = extract<63:56>(v3722)
  t399 = extract<55:48>(v3722)
  t400 = extract<47:40>(v3722)
  t401 = extract<39:32>(v3722)
  t402 = extract<31:24>(v3722)
  t403 = extract<23:16>(v3722)
  t404 = extract<15:8>(v3722)
  t405 = extract<63:56>(v3737)
  t406 = extract<55:48>(v3737)
  t407 = extract<47:40>(v3737)
  t408 = extract<39:32>(v3737)
  t409 = extract<31:24>(v3737)
  t410 = extract<23:16>(v3737)
  t411 = extract<15:8>(v3737)
  t412 = extract<63:56>(v3752)
  t413 = extract<55:48>(v3752)
  t414 = extract<47:40>(v3752)
  t415 = extract<39:32>(v3752)
  t416 = extract<31:24>(v3752)
  t417 = extract<23:16>(v3752)
  t418 = extract<15:8>(v3752)
  t419 = extract<63:56>(v3795)
  t420 = extract<55:48>(v3795)
  t421 = extract<47:40>(v3795)
  t422 = extract<39:32>(v3795)
  t423 = extract<31:24>(v3795)
  t424 = extract<23:16>(v3795)
  t425 = extract<15:8>(v3795)
  t426 = extract<63:56>(v3823)
  t427 = extract<55:48>(v3823)
  t428 = extract<47:40>(v3823)
  t429 = extract<39:32>(v3823)
  t430 = extract<31:24>(v3823)
  t431 = extract<23:16>(v3823)
  t432 = extract<15:8>(v3823)
  t433 = extract<63:56>(v3836)
  t434 = extract<55:48>(v3836)
  t435 = extract<47:40>(v3836)
  t436 = extract<39:32>(v3836)
  t437 = extract<31:24>(v3836)
  t438 = extract<23:16>(v3836)
  t439 = extract<15:8>(v3836)
  t440 = extract<63:56>(v3849)
  t441 = extract<55:48>(v3849)
  t442 = extract<47:40>(v3849)
  t443 = extract<39:32>(v3849)
  t444 = extract<31:24>(v3849)
  t445 = extract<23:16>(v3849)
  t446 = extract<15:8>(v3849)
  t447 = extract<63:56>(v3821)
  t448 = extract<55:48>(v3821)
  t449 = extract<47:40>(v3821)
  t450 = extract<39:32>(v3821)
  t451 = extract<31:24>(v3821)
  t452 = extract<23:16>(v3821)
  t453 = extract<15:8>(v3821)
  t454 = extract<63:56>(v4045)
  t455 = extract<55:48>(v4045)
  t456 = extract<47:40>(v4045)
  t457 = extract<39:32>(v4045)
  t458 = extract<31:24>(v4045)
  t459 = extract<23:16>(v4045)
  t460 = extract<15:8>(v4045)
  t461 = extract<63:56>(v4079)
  t462 = extract<55:48>(v4079)
  t463 = extract<47:40>(v4079)
  t464 = extract<39:32>(v4079)
  t465 = extract<31:24>(v4079)
  t466 = extract<23:16>(v4079)
  t467 = extract<15:8>(v4079)
  t468 = extract<63:56>(v4246)
  t469 = extract<55:48>(v4246)
  t470 = extract<47:40>(v4246)
  t471 = extract<39:32>(v4246)
  t472 = extract<31:24>(v4246)
  t473 = extract<23:16>(v4246)
  t474 = extract<15:8>(v4246)
  t475 = extract<63:56>(v4747)
  t476 = extract<55:48>(v4747)
  t477 = extract<47:40>(v4747)
  t478 = extract<39:32>(v4747)
  t479 = extract<31:24>(v4747)
  t480 = extract<23:16>(v4747)
  t481 = extract<15:8>(v4747)
  t482 = extract<63:56>((v3836 + v4747))
  t483 = extract<55:48>((v3836 + v4747))
  t484 = extract<47:40>((v3836 + v4747))
  t485 = extract<39:32>((v3836 + v4747))
  t486 = extract<31:24>((v3836 + v4747))
  t487 = extract<23:16>((v3836 + v4747))
  t488 = extract<15:8>((v3836 + v4747))
  t489 = extract<63:56>(v4789)
  t490 = extract<55:48>(v4789)
  t491 = extract<47:40>(v4789)
  t492 = extract<39:32>(v4789)
  t493 = extract<31:24>(v4789)
  t494 = extract<23:16>(v4789)
  t495 = extract<15:8>(v4789)
  t496 = extract<63:56>(v4810)
  t497 = extract<55:48>(v4810)
  t498 = extract<47:40>(v4810)
  t499 = extract<39:32>(v4810)
  t500 = extract<31:24>(v4810)
  t501 = extract<23:16>(v4810)
  t502 = extract<15:8>(v4810)
  t503 = extract<63:56>(v4825)
  t504 = extract<55:48>(v4825)
  t505 = extract<47:40>(v4825)
  t506 = extract<39:32>(v4825)
  t507 = extract<31:24>(v4825)
  t508 = extract<23:16>(v4825)
  t509 = extract<15:8>(v4825)
  t510 = extract<63:56>(v4844)
  t511 = extract<55:48>(v4844)
  t512 = extract<47:40>(v4844)
  t513 = extract<39:32>(v4844)
  t514 = extract<31:24>(v4844)
  t515 = extract<23:16>(v4844)
  t516 = extract<15:8>(v4844)
  t517 = extract<63:56>(v5960)
  t518 = extract<55:48>(v5960)
  t519 = extract<47:40>(v5960)
  t520 = extract<39:32>(v5960)
  t521 = extract<31:24>(v5960)
  t522 = extract<23:16>(v5960)
  t523 = extract<15:8>(v5960)
  t524 = extract<63:56>(v5977)
  t525 = extract<55:48>(v5977)
  t526 = extract<47:40>(v5977)
  t527 = extract<39:32>(v5977)
  t528 = extract<31:24>(v5977)
  t529 = extract<23:16>(v5977)
  t530 = extract<15:8>(v5977)
  t531 = extract<63:56>(v5996)
  t532 = extract<55:48>(v5996)
  t533 = extract<47:40>(v5996)
  t534 = extract<39:32>(v5996)
  t535 = extract<31:24>(v5996)
  t536 = extract<23:16>(v5996)
  t537 = extract<15:8>(v5996)
  t538 = (v6557 - v6564)
  t539 = (((v6495 == 1) ? 0x1 : 0x0) & 0x1)
  t540 = zext<?>(v6625)
  t541 = (extract<31:0>(v6583) & v6626)
  t542 = extract<63:56>(v6648)
  t543 = extract<55:48>(v6648)
  t544 = extract<47:40>(v6648)
  t545 = extract<39:32>(v6648)
  t546 = extract<31:24>(v6648)
  t547 = extract<23:16>(v6648)
  t548 = extract<15:8>(v6648)
  t549 = extract<63:56>(v6670)
  t550 = extract<55:48>(v6670)
  t551 = extract<47:40>(v6670)
  t552 = extract<39:32>(v6670)
  t553 = extract<31:24>(v6670)
  t554 = extract<23:16>(v6670)
  t555 = extract<15:8>(v6670)
  t556 = extract<63:56>(v6694)
  t557 = extract<55:48>(v6694)
  t558 = extract<47:40>(v6694)
  t559 = extract<39:32>(v6694)
  t560 = extract<31:24>(v6694)
  t561 = extract<23:16>(v6694)
  t562 = extract<15:8>(v6694)
  t563 = extract<63:56>(v6630)
  t564 = extract<55:48>(v6630)
  t565 = extract<47:40>(v6630)
  t566 = extract<39:32>(v6630)
  t567 = extract<31:24>(v6629)
  t568 = extract<23:16>(v6629)
  t569 = extract<15:8>(v6629)
  t570 = extract<63:56>(v6919)
  t571 = extract<55:48>(v6919)
  t572 = extract<47:40>(v6919)
  t573 = extract<39:32>(v6919)
  t574 = extract<31:24>(v6919)
  t575 = extract<23:16>(v6919)
  t576 = extract<15:8>(v6919)
  t577 = extract<63:56>(v6980)
  t578 = extract<55:48>(v6980)
  t579 = extract<47:40>(v6980)
  t580 = extract<39:32>(v6980)
  t581 = extract<31:24>(v6980)
  t582 = extract<23:16>(v6980)
  t583 = extract<15:8>(v6980)
  t584 = extract<63:56>(v7004)
  t585 = extract<55:48>(v7004)
  t586 = extract<47:40>(v7004)
  t587 = extract<39:32>(v7004)
  t588 = extract<31:24>(v7004)
  t589 = extract<23:16>(v7004)
  t590 = extract<15:8>(v7004)
  t591 = extract<63:56>(v7200)
  t592 = extract<55:48>(v7200)
  t593 = extract<47:40>(v7200)
  t594 = extract<39:32>(v7200)
  t595 = extract<31:24>(v7200)
  t596 = extract<23:16>(v7200)
  t597 = extract<15:8>(v7200)
  t598 = extract<63:56>(v7198)
  t599 = extract<55:48>(v7198)
  t600 = extract<47:40>(v7198)
  t601 = extract<39:32>(v7198)
  t602 = extract<63:56>(v7342)
  t603 = extract<55:48>(v7342)
  t604 = extract<47:40>(v7342)
  t605 = extract<39:32>(v7342)
  t606 = extract<31:24>(v7342)
  t607 = extract<23:16>(v7342)
  t608 = extract<15:8>(v7342)
  t609 = extract<63:56>(v7361)
  t610 = extract<55:48>(v7361)
  t611 = extract<47:40>(v7361)
  t612 = extract<39:32>(v7361)
  t613 = extract<31:24>(v7361)
  t614 = extract<23:16>(v7361)
  t615 = extract<15:8>(v7361)
  t616 = extract<63:56>(v7429)
  t617 = extract<55:48>(v7429)
  t618 = extract<47:40>(v7429)
  t619 = extract<39:32>(v7429)
  t620 = extract<31:24>(v7429)
  t621 = extract<23:16>(v7429)
  t622 = extract<15:8>(v7429)
  t623 = extract<63:56>(v7475)
  t624 = extract<55:48>(v7475)
  t625 = extract<47:40>(v7475)
  t626 = extract<39:32>(v7475)
  t627 = extract<31:24>(v7475)
  t628 = extract<23:16>(v7475)
  t629 = extract<15:8>(v7475)
  t630 = extract<63:56>(v7640)
  t631 = extract<55:48>(v7640)
  t632 = extract<47:40>(v7640)
  t633 = extract<39:32>(v7640)
  t634 = extract<31:24>(v7640)
  t635 = extract<23:16>(v7640)
  t636 = extract<15:8>(v7640)
  t637 = extract<63:56>(v7858)
  t638 = extract<55:48>(v7858)
  t639 = extract<47:40>(v7858)
  t640 = extract<39:32>(v7858)
  t641 = extract<31:24>(v7858)
  t642 = extract<23:16>(v7858)
  t643 = extract<15:8>(v7858)
  t644 = extract<63:56>(v7877)
  t645 = extract<55:48>(v7877)
  t646 = extract<47:40>(v7877)
  t647 = extract<39:32>(v7877)
  t648 = extract<31:24>(v7877)
  t649 = extract<23:16>(v7877)
  t650 = extract<15:8>(v7877)
  t651 = extract<63:56>(v7890)
  t652 = extract<55:48>(v7890)
  t653 = extract<47:40>(v7890)
  t654 = extract<39:32>(v7890)
  t655 = extract<31:24>(v7890)
  t656 = extract<23:16>(v7890)
  t657 = extract<15:8>(v7890)
  t658 = extract<63:56>(v7915)
  t659 = extract<55:48>(v7915)
  t660 = extract<47:40>(v7915)
  t661 = extract<39:32>(v7915)
  t662 = extract<31:24>(v7915)
  t663 = extract<23:16>(v7915)
  t664 = extract<15:8>(v7915)
  t665 = extract<63:56>(v7940)
  t666 = extract<55:48>(v7940)
  t667 = extract<47:40>(v7940)
  t668 = extract<39:32>(v7940)
  t669 = extract<31:24>(v7940)
  t670 = extract<23:16>(v7940)
  t671 = extract<15:8>(v7940)
  t672 = extract<63:56>(v8101)
  t673 = extract<55:48>(v8101)
  t674 = extract<47:40>(v8101)
  t675 = extract<39:32>(v8101)
  t676 = extract<31:24>(v8101)
  t677 = extract<23:16>(v8101)
  t678 = extract<15:8>(v8101)
  t679 = extract<63:56>(v8156)
  t680 = extract<55:48>(v8156)
  t681 = extract<47:40>(v8156)
  t682 = extract<39:32>(v8156)
  t683 = extract<31:24>(v8156)
  t684 = extract<23:16>(v8156)
  t685 = extract<15:8>(v8156)
  t686 = extract<7:0>(v8405)
  t687 = (0x2 * extract<7:0>(v8405))
  t688 = (0x3 * extract<7:0>(v8405))
  t689 = (0x4 * extract<7:0>(v8405))
  t690 = (0x5 * extract<7:0>(v8405))
  t691 = (0x6 * extract<7:0>(v8405))
  t692 = (0x7 * extract<7:0>(v8405))
  t693 = (0x8 * extract<7:0>(v8405))
  t694 = (0x9 * extract<7:0>(v8405))
  t695 = (0xa * extract<7:0>(v8405))
  t696 = (0xb * extract<7:0>(v8405))
  t697 = (0xc * extract<7:0>(v8405))
  t698 = (0xd * extract<7:0>(v8405))
  t699 = (0xe * extract<7:0>(v8405))
  t700 = (0xf * extract<7:0>(v8405))
  t701 = (0x10 * extract<7:0>(v8405))
  t702 = (0x11 * extract<7:0>(v8405))
  t703 = (0x12 * extract<7:0>(v8405))
  t704 = (0x13 * extract<7:0>(v8405))
  t705 = (0x14 * extract<7:0>(v8405))
  t706 = (0x15 * extract<7:0>(v8405))
  t707 = (0x16 * extract<7:0>(v8405))
  t708 = (0x17 * extract<7:0>(v8405))
  t709 = (0x18 * extract<7:0>(v8405))
  t710 = (0x19 * extract<7:0>(v8405))
  t711 = (0x1a * extract<7:0>(v8405))
  t712 = (0x1b * extract<7:0>(v8405))
  t713 = (0x1c * extract<7:0>(v8405))
  t714 = (0x1d * extract<7:0>(v8405))
  t715 = (0x1e * extract<7:0>(v8405))
  t716 = (0x1f * extract<7:0>(v8405))
  t717 = (0x20 * extract<7:0>(v8405))
  t718 = (0x21 * extract<7:0>(v8405))
  t719 = (0x22 * extract<7:0>(v8405))
  t720 = (0x23 * extract<7:0>(v8405))
  t721 = (0x24 * extract<7:0>(v8405))
  t722 = (0x25 * extract<7:0>(v8405))
  t723 = (0x26 * extract<7:0>(v8405))
  t724 = (0x27 * extract<7:0>(v8405))
  t725 = (0x28 * extract<7:0>(v8405))
  t726 = (0x29 * extract<7:0>(v8405))
  t727 = (0x2a * extract<7:0>(v8405))
  t728 = (0x2b * extract<7:0>(v8405))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab5eac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413dc752: mov rbp, rsp
    rbp = v2770;

    // 0x1413dc75c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413dc771: add rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x1413dc779: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1413dc78c: sub rdx, rcx
    rdx = t2;

    // 0x1413dc799: add rdi, rdx
    rdi = t3;

    // 0x1413dc7e4: setb bl
    rbx = t4;

    // 0x1413dc7e7: or bl, r13b
    rbx = t5;

    // 0x1413dc7f1: imul rdi, rax
    rdi = v2836;

    // 0x1413dc7f5: add rdi, rcx
    rdi = t6;

    // 0x1413dc825: imul rcx, r8
    rcx = t7;

    // 0x1413dc833: mov r9, rcx
    r9 = v2984;

    // 0x1413dc836: mov r10, rcx
    r10 = v2984;

    // 0x1413dc839: xor r9, r8
    r9 = t8;

    // 0x1413dc83c: imul r9, r8
    r9 = t9;

    // 0x1413dc840: mov rcx, r9
    rcx = v3001;

    // 0x1413dc843: shr rcx, 0x3c
    rcx = t10;

    // 0x1413dc847: mov rax, r9
    rax = v3001;

    // 0x1413dc84a: shr rax, 0x20
    rax = t11;

    // 0x1413dc84e: shr rax, cl
    rax = t12;

    // 0x1413dc851: xor rax, r9
    rax = t13;

    // 0x1413dc854: imul rax, r8
    rax = t14;

    // 0x1413dc862: mov r9, r10
    r9 = v2992;

    // 0x1413dc865: mov r11, r10
    r11 = v2992;

    // 0x1413dc868: xor r9, r8
    r9 = t15;

    // 0x1413dc86b: imul r9, r8
    r9 = t16;

    // 0x1413dc86f: mov rcx, r9
    rcx = v3054;

    // 0x1413dc872: shr rcx, 0x3c
    rcx = t17;

    // 0x1413dc876: mov r10, r9
    r10 = v3054;

    // 0x1413dc879: shr r10, 0x20
    r10 = t18;

    // 0x1413dc87d: shr r10, cl
    r10 = t19;

    // 0x1413dc880: xor r10, r9
    r10 = t20;

    // 0x1413dc883: imul r10, r8
    r10 = t21;

    // 0x1413dc887: xor r10, rax
    r10 = t22;

    // 0x1413dc894: xor r9, r10
    r9 = t23;

    // 0x1413dc8a1: mov r10, r11
    r10 = v3045;

    // 0x1413dc8a4: mov rdx, r11
    rdx = v3045;

    // 0x1413dc8ae: xor r10, r8
    r10 = t24;

    // 0x1413dc8b1: imul r10, r8
    r10 = t25;

    // 0x1413dc8b5: mov rcx, r10
    rcx = v3134;

    // 0x1413dc8b8: shr rcx, 0x3c
    rcx = t26;

    // 0x1413dc8bc: mov r11, r10
    r11 = v3134;

    // 0x1413dc8bf: shr r11, 0x20
    r11 = t27;

    // 0x1413dc8c3: shr r11, cl
    r11 = t28;

    // 0x1413dc8c6: xor r11, r10
    r11 = t29;

    // 0x1413dc8c9: imul r11, r8
    r11 = t30;

    // 0x1413dc8cd: xor r11, rax
    r11 = t31;

    // 0x1413dc8de: xor rcx, r11
    rcx = t32;

    // 0x1413dc8e4: or rcx, r9
    rcx = t33;

    // 0x1413dc8e7: sete r8b
    r8 = t34;

    // 0x1413dc8f5: mov r10, rdx
    r10 = v3114;

    // 0x1413dc8f8: xor r10, r9
    r10 = t35;

    // 0x1413dc8fb: imul r10, r9
    r10 = t36;

    // 0x1413dc8ff: mov rcx, r10
    rcx = v3228;

    // 0x1413dc902: shr rcx, 0x3c
    rcx = t37;

    // 0x1413dc906: mov r11, r10
    r11 = v3228;

    // 0x1413dc909: shr r11, 0x20
    r11 = t38;

    // 0x1413dc90d: shr r11, cl
    r11 = t39;

    // 0x1413dc910: xor r11, r10
    r11 = t40;

    // 0x1413dc913: imul r11, r9
    r11 = t41;

    // 0x1413dc917: xor r11, rax
    r11 = t42;

    // 0x1413dc929: sete al
    rax = t43;

    // 0x1413dc92c: mov rdx, rax
    rdx = v3292;

    // 0x1413dc92f: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1413dc941: mov r10, rax
    r10 = v3296;

    // 0x1413dc944: xor r10, r9
    r10 = t44;

    // 0x1413dc947: imul r10, r9
    r10 = t45;

    // 0x1413dc94b: mov rcx, r10
    rcx = v3309;

    // 0x1413dc94e: shr rcx, 0x3c
    rcx = t46;

    // 0x1413dc952: mov r11, r10
    r11 = v3309;

    // 0x1413dc955: shr r11, 0x20
    r11 = t47;

    // 0x1413dc959: shr r11, cl
    r11 = t48;

    // 0x1413dc95c: and edx, r8d
    rdx = t49;

    // 0x1413dc966: xor r11, r10
    r11 = t50;

    // 0x1413dc969: imul r11, r9
    r11 = t51;

    // 0x1413dc977: mov r10, rax
    r10 = v3296;

    // 0x1413dc97a: xor r10, r9
    r10 = t52;

    // 0x1413dc97d: imul r10, r9
    r10 = t53;

    // 0x1413dc981: mov rcx, r10
    rcx = v3379;

    // 0x1413dc984: shr rcx, 0x3c
    rcx = t54;

    // 0x1413dc988: mov r8, r10
    r8 = v3379;

    // 0x1413dc98b: shr r8, 0x20
    r8 = t55;

    // 0x1413dc98f: shr r8, cl
    r8 = t56;

    // 0x1413dc992: xor r8, r10
    r8 = t57;

    // 0x1413dc995: imul r8, r9
    r8 = t58;

    // 0x1413dc999: xor r8, r11
    r8 = t59;

    // 0x1413dc99c: mov r14, r11
    r14 = v3364;

    // 0x1413dc9a9: mov r10, rax
    r10 = v3296;

    // 0x1413dc9b0: xor r10, r9
    r10 = t60;

    // 0x1413dc9b3: imul r10, r9
    r10 = t61;

    // 0x1413dc9b7: mov rcx, r10
    rcx = v3450;

    // 0x1413dc9ba: shr rcx, 0x3c
    rcx = t62;

    // 0x1413dc9be: mov r11, r10
    r11 = v3450;

    // 0x1413dc9c1: shr r11, 0x20
    r11 = t63;

    // 0x1413dc9c5: shr r11, cl
    r11 = t64;

    // 0x1413dc9d2: xor rcx, r8
    rcx = t65;

    // 0x1413dc9d5: xor r11, r10
    r11 = t66;

    // 0x1413dc9d8: imul r11, r9
    r11 = t67;

    // 0x1413dc9dc: xor r11, r14
    r11 = t68;

    // 0x1413dc9ed: xor r8, r11
    r8 = t69;

    // 0x1413dc9f0: or r8, rcx
    r8 = t70;

    // 0x1413dc9f3: sete r8b
    r8 = t71;

    // 0x1413dca01: mov r10, rax
    r10 = v3296;

    // 0x1413dca04: xor r10, r9
    r10 = t72;

    // 0x1413dca07: imul r10, r9
    r10 = t73;

    // 0x1413dca0b: mov rcx, r10
    rcx = v3546;

    // 0x1413dca0e: shr rcx, 0x3c
    rcx = t74;

    // 0x1413dca12: mov r11, r10
    r11 = v3546;

    // 0x1413dca15: shr r11, 0x20
    r11 = t75;

    // 0x1413dca19: shr r11, cl
    r11 = t76;

    // 0x1413dca1c: xor r11, r10
    r11 = t77;

    // 0x1413dca1f: imul r11, r9
    r11 = t78;

    // 0x1413dca23: and r8b, bl
    r8 = t79;

    // 0x1413dca26: xor r11, r14
    r11 = t80;

    // 0x1413dca3c: sete r9b
    r9 = t81;

    // 0x1413dca47: mov rdx, r9
    rdx = v3616;

    // 0x1413dca61: or r9, rdx
    r9 = v3649;

    // 0x1413dca75: imul rcx, r9
    rcx = v3674;

    // 0x1413dca90: imul rcx, r9
    rcx = v3690;

    // 0x1413dcaab: imul rcx, r9
    rcx = v3706;

    // 0x1413dcabc: imul rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1413dcac9: imul r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1413dcad9: imul r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1413dcae9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1413dcaf4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1413dcafc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413dcb0b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1413dcb1a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1413dcb29: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1413dcb31: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1413dcb40: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1413dcb49: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1413dcb6f: mov rdi, rsi
    rdi = v3780;

    // 0x1413dcb96: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2894;

    // 0x1413dcb9a: imul r8, rdx
    r8 = v3910;

    // 0x1413dcbbe: imul r9, r13
    r9 = v3951;

    // 0x1413dcbfa: xor r8, rax
    r8 = t82;

    // 0x1413dcbfd: mov r14, r8
    r14 = v4036;

    // 0x1413dcc00: shr r14, cl
    r14 = t83;

    // 0x1413dcc0e: sub rax, r14
    rax = t84;

    // 0x1413dcc11: imul rax, r13
    rax = v4067;

    // 0x1413dcc15: add rax, r14
    rax = t85;

    // 0x1413dcc36: and rcx, r8
    rcx = t86;

    // 0x1413dcc66: mov r14, rdx
    r14 = v3918;

    // 0x1413dcc69: imul r9, rdx
    r9 = v4143;

    // 0x1413dcc7d: imul rdi, r13
    rdi = v4184;

    // 0x1413dcc91: sub r8, rcx
    r8 = t87;

    // 0x1413dcc9e: add r9, r8
    r9 = t88;

    // 0x1413dcca1: imul r9, r13
    r9 = v4223;

    // 0x1413dcca9: add r9, rcx
    r9 = t89;

    // 0x1413dccd3: mov rcx, rax
    rcx = v4298;

    // 0x1413dcce6: imul rdi, qword ptr [rbp - 0x78]
    rdi = v4318;

    // 0x1413dccee: mov rdx, rsi
    rdx = v3780;

    // 0x1413dcd1a: mov r8, rbx
    r8 = v2980;

    // 0x1413dcd28: mov rdi, rdx
    rdi = v4338;

    // 0x1413dcd35: add rsi, rcx
    rsi = v4427;

    // 0x1413dcd66: imul rdx, r14
    rdx = v4482;

    // 0x1413dcd7d: mov rbx, rdx
    rbx = v4494;

    // 0x1413dcd9a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3782;

    // 0x1413dcda1: mov rdx, rsi
    rdx = v4540;

    // 0x1413dcdad: imul rcx, r13
    rcx = v4523;

    // 0x1413dcdcb: add rbx, rax
    rbx = v4598;

    // 0x1413dce03: imul rcx, r14
    rcx = v4668;

    // 0x1413dce0d: mov r14, rdx
    r14 = v4688;

    // 0x1413dce14: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3808;

    // 0x1413dce1b: mov rsi, r9
    rsi = v4709;

    // 0x1413dce2c: mov rax, rsi
    rax = v4713;

    // 0x1413dce32: mov rcx, rax
    rcx = v4724;

    // 0x1413dce47: mov rax, qword ptr [rbp - 0xb0]
    rax = v3821;

    // 0x1413dce4e: imul rax, rdx
    rax = t90;

    // 0x1413dce64: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3296;

    // 0x1413dce68: imul rdi, rax
    rdi = t91;

    // 0x1413dce6c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3849;

    // 0x1413dce73: add rax, rdi
    rax = t92;

    // 0x1413dce7d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3339;

    // 0x1413dce84: imul rdx, rax
    rdx = t93;

    // 0x1413dce8f: sub rdi, rdx
    rdi = t94;

    // 0x1413dce99: add r11, rdi
    r11 = t95;

    // 0x1413dced6: add rax, rcx
    rax = v4729;

    // 0x1413dcee3: add rdi, rdi
    rdi = v4932;

    // 0x1413dceec: lea rcx, [rax + r8]
    rcx = v4947;

    // 0x1413dcef0: mov rsi, rcx
    rsi = v4949;

    // 0x1413dcef3: sub rcx, rdi
    rcx = v4949;

    // 0x1413dcef6: mov rdi, rax
    rdi = v4914;

    // 0x1413dcf3b: mov rbx, rdx
    rbx = v5077;

    // 0x1413dcf42: mov rdi, r9
    rdi = v4709;

    // 0x1413dcf53: mov rax, rdi
    rax = v5099;

    // 0x1413dcf59: mov r11, rax
    r11 = v5110;

    // 0x1413dcf60: add r10, rdx
    r10 = v5111;

    // 0x1413dcf70: mov r9, rdi
    r9 = v5131;

    // 0x1413dcf81: mov rax, rdi
    rax = v5131;

    // 0x1413dcf87: mov rsi, rax
    rsi = v5151;

    // 0x1413dcf8a: mov r8, rdx
    r8 = v5152;

    // 0x1413dcf8d: sub r9, rdi
    r9 = v5140;

    // 0x1413dcf90: add r8, r9
    r8 = v5160;

    // 0x1413dcfa8: imul r14, qword ptr [rbp - 0x20]
    r14 = v5197;

    // 0x1413dcfad: add rsi, r11
    rsi = v5115;

    // 0x1413dcfd9: mov r11, rsi
    r11 = v5203;

    // 0x1413dcfe6: mov rcx, rsi
    rcx = v5203;

    // 0x1413dd02b: mov r12, qword ptr [rbp - 0x70]
    r12 = v4340;

    // 0x1413dd08e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x1413dd0d4: mov r14, qword ptr [rbp - 0x58]
    r14 = v2980;

    // 0x1413dd0dc: add rax, rdx
    rax = v5656;

    // 0x1413dd0e9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4435;

    // 0x1413dd0fb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4610;

    // 0x1413dd10d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3045;

    // 0x1413dd114: xor rsi, rax
    rsi = t96;

    // 0x1413dd117: imul rsi, rax
    rsi = t97;

    // 0x1413dd11b: mov rcx, rsi
    rcx = v5710;

    // 0x1413dd11e: shr rcx, 0x3c
    rcx = t98;

    // 0x1413dd122: mov rdx, rsi
    rdx = v5710;

    // 0x1413dd125: shr rdx, 0x20
    rdx = t99;

    // 0x1413dd129: shr rdx, cl
    rdx = t100;

    // 0x1413dd12c: xor rdx, rsi
    rdx = t101;

    // 0x1413dd12f: imul rdx, rax
    rdx = t102;

    // 0x1413dd133: xor rdx, qword ptr [rbp - 0x30]
    rdx = t103;

    // 0x1413dd141: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3866;

    // 0x1413dd148: mov r8, r9
    r8 = v5759;

    // 0x1413dd14b: xor r8, rdi
    r8 = v5757;

    // 0x1413dd152: mov rcx, r8
    rcx = v5770;

    // 0x1413dd159: mov rsi, r8
    rsi = v5770;

    // 0x1413dd16d: add rbx, rdx
    rbx = t104;

    // 0x1413dd181: mov r8, r9
    r8 = v5759;

    // 0x1413dd184: xor r8, rdi
    r8 = v5820;

    // 0x1413dd18b: mov rcx, r8
    rcx = v5831;

    // 0x1413dd192: mov rdx, r8
    rdx = v5831;

    // 0x1413dd1bd: mov r8, r9
    r8 = v5759;

    // 0x1413dd1c0: mov r11, r9
    r11 = v5759;

    // 0x1413dd1c3: xor r8, rsi
    r8 = v5887;

    // 0x1413dd1ca: mov rcx, r8
    rcx = v5900;

    // 0x1413dd1d1: mov r9, r8
    r9 = v5900;

    // 0x1413dd1f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3339;

    // 0x1413dd1f9: mov r8, rsi
    r8 = v5956;

    // 0x1413dd1fc: imul r8, qword ptr [rbp - 0x28]
    r8 = t105;

    // 0x1413dd208: mov rax, qword ptr [rbp - 0x38]
    rax = v4747;

    // 0x1413dd20c: sub rax, r8
    rax = t106;

    // 0x1413dd213: add r15, rax
    r15 = v5977;

    // 0x1413dd21a: imul rbx, rsi
    rbx = t107;

    // 0x1413dd221: mov r15, r10
    r15 = v5573;

    // 0x1413dd224: mov r10, qword ptr [rbp - 0x18]
    r10 = v2894;

    // 0x1413dd239: sub rsi, rbx
    rsi = t108;

    // 0x1413dd23c: add rsi, 0x623a9
    rsi = t109;

    // 0x1413dd243: imul rsi, rax
    rsi = v6053;

    // 0x1413dd258: mov r9, r11
    r9 = v5891;

    // 0x1413dd25b: mov rax, r11
    rax = v5891;

    // 0x1413dd25e: xor r9, r8
    r9 = v6074;

    // 0x1413dd265: mov rcx, r9
    rcx = v6087;

    // 0x1413dd26c: mov r11, r9
    r11 = v6087;

    // 0x1413dd296: mov r11, rdi
    r11 = v6158;

    // 0x1413dd2a3: xor rax, rdi
    rax = v6162;

    // 0x1413dd2aa: mov rcx, rax
    rcx = v6171;

    // 0x1413dd2b1: mov r9, rax
    r9 = v6171;

    // 0x1413dd2b8: shr r9, cl
    r9 = v6186;

    // 0x1413dd2d0: add rsi, rbx
    rsi = t110;

    // 0x1413dd2d3: sub r9, rsi
    r9 = t111;

    // 0x1413dd2e0: add rax, r9
    rax = t112;

    // 0x1413dd2e7: add rax, rsi
    rax = v6238;

    // 0x1413dd2f4: mov r10, qword ptr [rbp - 0x10]
    r10 = v3296;

    // 0x1413dd2f8: mov rdi, r10
    rdi = v6278;

    // 0x1413dd2fb: xor rdi, rsi
    rdi = t113;

    // 0x1413dd2fe: imul rdi, rsi
    rdi = t114;

    // 0x1413dd302: mov rcx, rdi
    rcx = v6289;

    // 0x1413dd305: shr rcx, 0x3c
    rcx = t115;

    // 0x1413dd309: mov rdx, rdi
    rdx = v6289;

    // 0x1413dd30c: shr rdx, 0x20
    rdx = t116;

    // 0x1413dd310: shr rdx, cl
    rdx = t117;

    // 0x1413dd313: xor rdx, rdi
    rdx = t118;

    // 0x1413dd320: mov r9, r10
    r9 = v6278;

    // 0x1413dd323: xor r9, r8
    r9 = t119;

    // 0x1413dd326: imul r9, r8
    r9 = t120;

    // 0x1413dd32a: mov rcx, r9
    rcx = v6336;

    // 0x1413dd32d: shr rcx, 0x3c
    rcx = t121;

    // 0x1413dd331: mov rdi, r9
    rdi = v6336;

    // 0x1413dd334: shr rdi, 0x20
    rdi = t122;

    // 0x1413dd338: shr rdi, cl
    rdi = t123;

    // 0x1413dd33b: imul rdx, rsi
    rdx = t124;

    // 0x1413dd33f: xor rdi, r9
    rdi = t125;

    // 0x1413dd342: imul rdi, r8
    rdi = t126;

    // 0x1413dd346: xor rdi, rdx
    rdi = t127;

    // 0x1413dd353: mov r8, r10
    r8 = v6278;

    // 0x1413dd356: xor r8, rsi
    r8 = t128;

    // 0x1413dd359: imul r8, rsi
    r8 = t129;

    // 0x1413dd35d: mov rcx, r8
    rcx = v6398;

    // 0x1413dd360: shr rcx, 0x3c
    rcx = t130;

    // 0x1413dd364: mov r9, r8
    r9 = v6398;

    // 0x1413dd367: shr r9, 0x20
    r9 = t131;

    // 0x1413dd36b: shr r9, cl
    r9 = t132;

    // 0x1413dd378: xor rcx, rdi
    rcx = t133;

    // 0x1413dd37b: xor r9, r8
    r9 = t134;

    // 0x1413dd37e: imul r9, rsi
    r9 = t135;

    // 0x1413dd382: xor r9, rdx
    r9 = t136;

    // 0x1413dd38f: xor rsi, r9
    rsi = t137;

    // 0x1413dd392: mov r9, qword ptr [rbp - 0x20]
    r9 = v2875;

    // 0x1413dd3a6: sub r13, rax
    r13 = t138;

    // 0x1413dd3ad: imul r13, rbx
    r13 = v6476;

    // 0x1413dd3b1: or rsi, rcx
    rsi = t139;

    // 0x1413dd3b4: sete sil
    rsi = t140;

    // 0x1413dd3b8: and sil, r9b
    rsi = t141;

    // 0x1413dd3c5: mov r9, r10
    r9 = v6278;

    // 0x1413dd3c8: xor r9, r8
    r9 = t142;

    // 0x1413dd3cb: imul r9, r8
    r9 = t143;

    // 0x1413dd3cf: mov rcx, r9
    rcx = v6517;

    // 0x1413dd3d2: shr rcx, 0x3c
    rcx = t144;

    // 0x1413dd3d6: mov r11, r9
    r11 = v6517;

    // 0x1413dd3d9: shr r11, 0x20
    r11 = t145;

    // 0x1413dd3dd: shr r11, cl
    r11 = t146;

    // 0x1413dd3e0: xor r11, r9
    r11 = t147;

    // 0x1413dd3e3: imul r11, r8
    r11 = t148;

    // 0x1413dd3e7: xor r11, rdx
    r11 = t149;

    // 0x1413dd3fa: sete r8b
    r8 = t150;

    // 0x1413dd3fe: mov r11, r8
    r11 = v6581;

    // 0x1413dd40b: mov r9, r10
    r9 = v6278;

    // 0x1413dd40e: xor r9, r8
    r9 = t151;

    // 0x1413dd411: imul r9, r8
    r9 = t152;

    // 0x1413dd415: mov rcx, r9
    rcx = v6596;

    // 0x1413dd418: shr rcx, 0x3c
    rcx = t153;

    // 0x1413dd41c: mov rdi, r9
    rdi = v6596;

    // 0x1413dd41f: shr rdi, 0x20
    rdi = t154;

    // 0x1413dd423: shr rdi, cl
    rdi = t155;

    // 0x1413dd426: movzx ecx, sil
    rcx = t156;

    // 0x1413dd42a: and r11d, ecx
    r11 = t157;

    // 0x1413dd42d: xor rdi, r9
    rdi = t158;

    // 0x1413dd430: imul rdi, r8
    rdi = t159;

    // 0x1413dd434: xor rdi, rdx
    rdi = t160;

    // 0x1413dd437: mov rsi, rdi
    rsi = v6648;

    // 0x1413dd448: imul rcx, r10
    rcx = t161;

    // 0x1413dd45d: imul rcx, r10
    rcx = t162;

    // 0x1413dd465: mov rdx, r10
    rdx = v6278;

    // 0x1413dd468: sub rsi, rax
    rsi = t163;

    // 0x1413dd46b: sub rsi, r13
    rsi = t164;

    // 0x1413dd478: xor rdx, r8
    rdx = t165;

    // 0x1413dd47b: imul rdx, r8
    rdx = t166;

    // 0x1413dd47f: mov rcx, rdx
    rcx = v6736;

    // 0x1413dd482: shr rcx, 0x3c
    rcx = t167;

    // 0x1413dd486: mov r9, rdx
    r9 = v6736;

    // 0x1413dd489: shr r9, 0x20
    r9 = t168;

    // 0x1413dd48d: shr r9, cl
    r9 = t169;

    // 0x1413dd49a: add rcx, rsi
    rcx = t170;

    // 0x1413dd49d: xor r9, rdx
    r9 = t171;

    // 0x1413dd4a0: imul r9, r8
    r9 = t172;

    // 0x1413dd4a4: xor r9, qword ptr [rbp - 0x80]
    r9 = t173;

    // 0x1413dd4a8: mov rdi, r11
    rdi = v6630;

    // 0x1413dd4b2: imul rcx, r11
    rcx = t174;

    // 0x1413dd4b6: lea rdx, [rcx + r13]
    rdx = t175;

    // 0x1413dd4ba: add rdx, rax
    rdx = t176;

    // 0x1413dd4bd: sub r9, rax
    r9 = t177;

    // 0x1413dd4c0: sub r9, r13
    r9 = t178;

    // 0x1413dd4c3: sub r9, rcx
    r9 = t179;

    // 0x1413dd4c6: mov rax, r14
    rax = v5664;

    // 0x1413dd4da: sub rax, rdx
    rax = t180;

    // 0x1413dd4e1: sub r9, rax
    r9 = v6836;

    // 0x1413dd4ee: add rcx, r9
    rcx = t181;

    // 0x1413dd4f1: add rdx, qword ptr [rbp - 0xd0]
    rdx = t182;

    // 0x1413dd4f8: add rdx, rax
    rdx = v6887;

    // 0x1413dd505: add r10, rdx
    r10 = t183;

    // 0x1413dd508: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3616;

    // 0x1413dd513: add r10, rcx
    r10 = v6905;

    // 0x1413dd558: mov rax, qword ptr [rbp - 0xb0]
    rax = v3821;

    // 0x1413dd55f: imul r8, rax
    r8 = t184;

    // 0x1413dd574: imul r9, rax
    r9 = t185;

    // 0x1413dd57c: shr rax, 0x10
    rax = t186;

    // 0x1413dd580: xor rdx, rax
    rdx = t187;

    // 0x1413dd583: and rdx, rcx
    rdx = t188;

    // 0x1413dd593: shl rdx, 0x10
    rdx = t189;

    // 0x1413dd59a: add rax, rdx
    rax = t190;

    // 0x1413dd59d: add rax, qword ptr [rbp - 0x60]
    rax = t191;

    // 0x1413dd5a1: mov r13, qword ptr [rbp - 0x18]
    r13 = v6202;

    // 0x1413dd5a5: mov r14, r13
    r14 = v7082;

    // 0x1413dd5a8: mov r11, qword ptr [rbp - 0x30]
    r11 = v6025;

    // 0x1413dd5ac: or r14, r11
    r14 = v7086;

    // 0x1413dd5af: imul rax, r14
    rax = v7074;

    // 0x1413dd5b3: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5960;

    // 0x1413dd5ba: add r9, rax
    r9 = t192;

    // 0x1413dd5bd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5996;

    // 0x1413dd5c1: sub rdx, rax
    rdx = t193;

    // 0x1413dd5c4: mov rcx, qword ptr [rbp - 0x28]
    rcx = t194;

    // 0x1413dd5c8: sub rcx, r9
    rcx = t195;

    // 0x1413dd5cb: lea rax, [r9 + r8]
    rax = t196;

    // 0x1413dd5cf: imul rdx, rbx
    rdx = v7111;

    // 0x1413dd5d3: add rax, rdx
    rax = t197;

    // 0x1413dd5d6: sub rcx, rdx
    rcx = t198;

    // 0x1413dd5d9: or rdi, rsi
    rdi = v6793;

    // 0x1413dd5e3: mov rsi, r12
    rsi = v6853;

    // 0x1413dd5e6: or rsi, rbx
    rsi = v6484;

    // 0x1413dd5e9: mov r8, rbx
    r8 = v6484;

    // 0x1413dd5ec: or rsi, rdi
    rsi = t199;

    // 0x1413dd5ef: or rdi, r12
    rdi = v7151;

    // 0x1413dd5f2: imul rcx, rdi
    rcx = t200;

    // 0x1413dd5f6: mov rbx, rdi
    rbx = v7187;

    // 0x1413dd5f9: add rcx, rax
    rcx = t201;

    // 0x1413dd5fc: mov r15, qword ptr [rbp - 0x100]
    r15 = v2673;

    // 0x1413dd614: mov r12, qword ptr [rbp - 0x88]
    r12 = v2792;

    // 0x1413dd61e: add rax, qword ptr [rbp - 0x108]
    rax = t202;

    // 0x1413dd625: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4844;

    // 0x1413dd62c: imul rcx, r14
    rcx = v7251;

    // 0x1413dd630: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4810;

    // 0x1413dd637: add rdi, rcx
    rdi = t203;

    // 0x1413dd63a: sub rax, rcx
    rax = t204;

    // 0x1413dd647: add rcx, rax
    rcx = t205;

    // 0x1413dd64a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4789;

    // 0x1413dd651: sub rdx, rdi
    rdx = t206;

    // 0x1413dd654: mov rax, qword ptr [rbp - 0x20]
    rax = v6670;

    // 0x1413dd658: add rax, rdi
    rax = t207;

    // 0x1413dd65b: imul rcx, r8
    rcx = v7277;

    // 0x1413dd65f: mov r10, r8
    r10 = v7178;

    // 0x1413dd662: add rax, rcx
    rax = t208;

    // 0x1413dd665: sub rdx, rcx
    rdx = t209;

    // 0x1413dd668: imul rdx, rbx
    rdx = t210;

    // 0x1413dd670: add rdx, rax
    rdx = t211;

    // 0x1413dd677: mov rax, qword ptr [rbp - 0x128]
    rax = v3722;

    // 0x1413dd68f: mov rdi, r12
    rdi = v7234;

    // 0x1413dd69c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4338;

    // 0x1413dd6a6: mov r9, rcx
    r9 = v7389;

    // 0x1413dd6ac: add rcx, qword ptr [rbp - 0x38]
    rcx = t212;

    // 0x1413dd6b0: imul rcx, r14
    rcx = v7407;

    // 0x1413dd6b4: mov r8, qword ptr [rbp - 0x10]
    r8 = v7004;

    // 0x1413dd6b8: sub r8, rcx
    r8 = t213;

    // 0x1413dd6bb: imul r8, rsi
    r8 = t214;

    // 0x1413dd6c3: or rsi, r11
    rsi = t215;

    // 0x1413dd6c6: or rsi, r13
    rsi = v7444;

    // 0x1413dd6d6: imul r8, qword ptr [rbp - 0xd8]
    r8 = t216;

    // 0x1413dd6de: imul r8, rsi
    r8 = t217;

    // 0x1413dd6e2: add r8, qword ptr [rbp - 0x90]
    r8 = t218;

    // 0x1413dd6fa: imul r8, qword ptr [rbp - 0x138]
    r8 = v7494;

    // 0x1413dd70f: imul r12, rdx
    r12 = v7387;

    // 0x1413dd71a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3795;

    // 0x1413dd721: sub r9, rdx
    r9 = t219;

    // 0x1413dd724: add r9, rax
    r9 = t220;

    // 0x1413dd73e: imul rax, r11
    rax = v7552;

    // 0x1413dd742: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3782;

    // 0x1413dd74c: sub r12, rdx
    r12 = t221;

    // 0x1413dd74f: add r12, r8
    r12 = t222;

    // 0x1413dd752: mov r13, r14
    r13 = v7088;

    // 0x1413dd755: imul r9, r14
    r9 = v7535;

    // 0x1413dd759: sub r12, r9
    r12 = t223;

    // 0x1413dd766: add r8, r12
    r8 = t224;

    // 0x1413dd769: imul r8, r10
    r8 = v7600;

    // 0x1413dd76d: add r8, r9
    r8 = t225;

    // 0x1413dd770: add rdx, r8
    rdx = t226;

    // 0x1413dd773: neg r8
    r8 = t227;

    // 0x1413dd776: imul r8, rbx
    r8 = t228;

    // 0x1413dd77a: add r8, rdx
    r8 = t229;

    // 0x1413dd784: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5498;

    // 0x1413dd78c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5361;

    // 0x1413dd7c1: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3808;

    // 0x1413dd7c8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4045;

    // 0x1413dd7cf: sub rdi, r8
    rdi = v7720;

    // 0x1413dd7d2: imul rdi, r14
    rdi = v7722;

    // 0x1413dd7d6: add r8, rdi
    r8 = v7730;

    // 0x1413dd7d9: mov r12, qword ptr [rbp - 0x78]
    r12 = v5077;

    // 0x1413dd7dd: sub r12, r8
    r12 = t230;

    // 0x1413dd7e0: imul r12, r10
    r12 = v7744;

    // 0x1413dd7e4: mov rbx, r10
    rbx = v7309;

    // 0x1413dd7e7: sub rdx, r8
    rdx = t231;

    // 0x1413dd7ea: add r8, r12
    r8 = t232;

    // 0x1413dd7ed: add rdi, r12
    rdi = t233;

    // 0x1413dd7f0: sub rdx, r12
    rdx = t234;

    // 0x1413dd7f3: neg rdi
    rdi = t235;

    // 0x1413dd7f6: mov r12, rdi
    r12 = v7790;

    // 0x1413dd7f9: mov r10, qword ptr [rbp - 0xe8]
    r10 = v6630;

    // 0x1413dd800: imul r12, r10
    r12 = t236;

    // 0x1413dd804: add r8, r12
    r8 = t237;

    // 0x1413dd807: sub rdx, r12
    rdx = t238;

    // 0x1413dd80a: sub rdi, r12
    rdi = t239;

    // 0x1413dd80d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6853;

    // 0x1413dd818: add r8, rdx
    r8 = v7806;

    // 0x1413dd81b: sub rdi, rdx
    rdi = v7822;

    // 0x1413dd81e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3616;

    // 0x1413dd829: add rdi, r8
    rdi = v7836;

    // 0x1413dd833: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3737;

    // 0x1413dd841: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3752;

    // 0x1413dd84f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6980;

    // 0x1413dd853: add rdx, rcx
    rdx = t240;

    // 0x1413dd856: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7429;

    // 0x1413dd85a: add rcx, rdx
    rcx = t241;

    // 0x1413dd864: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6694;

    // 0x1413dd868: imul rcx, rsi
    rcx = t242;

    // 0x1413dd86c: add rcx, qword ptr [rbp - 0x20]
    rcx = t243;

    // 0x1413dd877: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2811;

    // 0x1413dd888: imul rdx, rcx
    rdx = t244;

    // 0x1413dd88c: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3823;

    // 0x1413dd893: lea rcx, [rsi + rdx]
    rcx = t245;

    // 0x1413dd897: mov r8, qword ptr [rbp - 0x98]
    r8 = v3339;

    // 0x1413dd89e: imul r8, rcx
    r8 = t246;

    // 0x1413dd8a2: and rsi, 0xffffffffffffff00
    rsi = t247;

    // 0x1413dd8a9: sub rdx, r8
    rdx = t248;

    // 0x1413dd8ac: add rdx, rsi
    rdx = t249;

    // 0x1413dd8af: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3866;

    // 0x1413dd8b6: add r9, rdx
    r9 = v7992;

    // 0x1413dd8b9: mov rsi, rdx
    rsi = v7992;

    // 0x1413dd8bc: imul r9, r13
    r9 = v8002;

    // 0x1413dd8c0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x1413dd8d0: add rdx, rsi
    rdx = t250;

    // 0x1413dd8d3: add r8, r9
    r8 = t251;

    // 0x1413dd8d6: sub rdx, r9
    rdx = t252;

    // 0x1413dd8d9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3045;

    // 0x1413dd8e0: add rsi, r8
    rsi = t253;

    // 0x1413dd8e3: sub rcx, r8
    rcx = t254;

    // 0x1413dd8e6: imul rdx, rbx
    rdx = v8051;

    // 0x1413dd8ea: add rsi, rdx
    rsi = t255;

    // 0x1413dd8ed: sub rcx, rdx
    rcx = t256;

    // 0x1413dd8f0: imul rcx, qword ptr [rbp - 0x28]
    rcx = t257;

    // 0x1413dd8f5: add rcx, rsi
    rcx = t258;

    // 0x1413dd909: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6648;

    // 0x1413dd90d: sub rcx, rdx
    rcx = t259;

    // 0x1413dd910: add rdx, qword ptr [rbp - 0xd0]
    rdx = t260;

    // 0x1413dd917: mov rsi, rdx
    rsi = v8132;

    // 0x1413dd924: add rdx, rsi
    rdx = t261;

    // 0x1413dd92b: add rdx, rcx
    rdx = v8144;

    // 0x1413dd93f: mov r8, qword ptr [rbp - 0x30]
    r8 = v6025;

    // 0x1413dd943: imul r8, rcx
    r8 = v8175;

    // 0x1413dd959: sub r8, rcx
    r8 = v8179;

    // 0x1413dd969: imul rdx, rbx
    rdx = v8207;

    // 0x1413dd97d: imul rsi, r10
    rsi = t262;

    // 0x1413dd981: sub r8, rsi
    r8 = t263;

    // 0x1413dd98e: add rdi, r8
    rdi = t264;

    // 0x1413dd995: sub r8, rdi
    r8 = v8241;

    // 0x1413dd998: mov r9, r8
    r9 = v8263;

    // 0x1413dd9a5: add r8, r9
    r8 = t265;

    // 0x1413dd9ac: add rax, rcx
    rax = v7560;

    // 0x1413dd9b2: add rax, rsi
    rax = t266;

    // 0x1413dd9b5: add rax, rdi
    rax = v8303;

    // 0x1413dd9b8: add rax, r8
    rax = v8311;

    // 0x1413dd9c5: add rcx, rax
    rcx = t267;

    // 0x1413dd9c8: add rcx, qword ptr [rbp - 0x80]
    rcx = t268;

    // 0x1413dd9cc: mov r12, r15
    r12 = v7208;

    // 0x1413dd9d6: pop rbp
    rbp = v2057;

    // 0x1403a639a: mov rsp, r12
    rsp = v8345;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7200;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7342;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7361;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7475;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7640;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7858;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7877;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7890;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7915;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7940;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8101;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a63aa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x140468b47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab5ebd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab5ece: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413dc751: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413dc781: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t353;
    *(uint8_t*)0x7fff001fed5e = t354;
    *(uint8_t*)0x7fff001fed5d = t355;
    *(uint8_t*)0x7fff001fed5c = t356;
    *(uint8_t*)0x7fff001fed5b = t357;
    *(uint8_t*)0x7fff001fed5a = t358;
    *(uint8_t*)0x7fff001fed59 = t359;
    *(uint64_t*)0x7fff001fed58 = v2811;

    // 0x1413dc7a6: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x774e781392706d3;

    // 0x1413dc7ba: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x774e781392706d4;

    // 0x1413dc7cd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1dcf1407fb4fdffc;

    // 0x1413dc7d3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x1413dc7e1: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1dcf1407fb4fdffb;

    // 0x1413dc7ed: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2926;

    // 0x1413dc802: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdc66e5bf7c8a435d;

    // 0x1413dc815: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdc66e5bf7c8a435e;

    // 0x1413dc8a7: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v3045;

    // 0x1413dc8d0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t367;
    *(uint8_t*)0x7fff001fee06 = t368;
    *(uint8_t*)0x7fff001fee05 = t369;
    *(uint8_t*)0x7fff001fee04 = t370;
    *(uint8_t*)0x7fff001fee03 = t371;
    *(uint8_t*)0x7fff001fee02 = t372;
    *(uint8_t*)0x7fff001fee01 = t373;
    *(uint64_t*)0x7fff001fee00 = v3037;

    // 0x1413dc926: cmp r11, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1413dc95c: and edx, r8d
    *(bytes<0>*)<sym> = t375;

    // 0x1413dc95f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t376;
    *(uint8_t*)0x7fff001fed9e = t377;
    *(uint8_t*)0x7fff001fed9d = t378;
    *(uint8_t*)0x7fff001fed9c = t379;
    *(uint8_t*)0x7fff001fed9b = t380;
    *(uint8_t*)0x7fff001fed9a = t381;
    *(uint8_t*)0x7fff001fed99 = t382;
    *(uint64_t*)0x7fff001fed98 = v3339;

    // 0x1413dc9ac: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v3296;

    // 0x1413dc9df: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v3426;

    // 0x1413dca33: cmp r11, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x1413dca4a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3616;

    // 0x1413dca64: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3656;

    // 0x1413dcac2: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t398;
    *(uint8_t*)0x7fff001fed0e = t399;
    *(uint8_t*)0x7fff001fed0d = t400;
    *(uint8_t*)0x7fff001fed0c = t401;
    *(uint8_t*)0x7fff001fed0b = t402;
    *(uint8_t*)0x7fff001fed0a = t403;
    *(uint8_t*)0x7fff001fed09 = t404;
    *(uint64_t*)0x7fff001fed08 = v3722;

    // 0x1413dcad2: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t405;
    *(uint8_t*)0x7fff001fecde = t406;
    *(uint8_t*)0x7fff001fecdd = t407;
    *(uint8_t*)0x7fff001fecdc = t408;
    *(uint8_t*)0x7fff001fecdb = t409;
    *(uint8_t*)0x7fff001fecda = t410;
    *(uint8_t*)0x7fff001fecd9 = t411;
    *(uint64_t*)0x7fff001fecd8 = v3737;

    // 0x1413dcae2: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t412;
    *(uint8_t*)0x7fff001fecee = t413;
    *(uint8_t*)0x7fff001feced = t414;
    *(uint8_t*)0x7fff001fecec = t415;
    *(uint8_t*)0x7fff001feceb = t416;
    *(uint8_t*)0x7fff001fecea = t417;
    *(uint8_t*)0x7fff001fece9 = t418;
    *(uint64_t*)0x7fff001fece8 = v3752;

    // 0x1413dcaed: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xd6;
    *(uint8_t*)0x7fff001fed66 = 0xa0;
    *(uint8_t*)0x7fff001fed65 = 0xc7;
    *(uint8_t*)0x7fff001fed64 = 0xc5;
    *(uint8_t*)0x7fff001fed63 = 0xaf;
    *(uint8_t*)0x7fff001fed62 = 0xd1;
    *(uint8_t*)0x7fff001fed61 = 0x6f;
    *(uint64_t*)0x7fff001fed60 = v3767;

    // 0x1413dcb04: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3782;

    // 0x1413dcb13: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t419;
    *(uint8_t*)0x7fff001fed06 = t420;
    *(uint8_t*)0x7fff001fed05 = t421;
    *(uint8_t*)0x7fff001fed04 = t422;
    *(uint8_t*)0x7fff001fed03 = t423;
    *(uint8_t*)0x7fff001fed02 = t424;
    *(uint8_t*)0x7fff001fed01 = t425;
    *(uint64_t*)0x7fff001fed00 = v3795;

    // 0x1413dcb22: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3808;

    // 0x1413dcb39: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t426;
    *(uint8_t*)0x7fff001fece6 = t427;
    *(uint8_t*)0x7fff001fece5 = t428;
    *(uint8_t*)0x7fff001fece4 = t429;
    *(uint8_t*)0x7fff001fece3 = t430;
    *(uint8_t*)0x7fff001fece2 = t431;
    *(uint8_t*)0x7fff001fece1 = t432;
    *(uint64_t*)0x7fff001fece0 = v3823;

    // 0x1413dcb45: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t433;
    *(uint8_t*)0x7fff001fee0e = t434;
    *(uint8_t*)0x7fff001fee0d = t435;
    *(uint8_t*)0x7fff001fee0c = t436;
    *(uint8_t*)0x7fff001fee0b = t437;
    *(uint8_t*)0x7fff001fee0a = t438;
    *(uint8_t*)0x7fff001fee09 = t439;
    *(uint64_t*)0x7fff001fee08 = v3836;

    // 0x1413dcb4e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v3849;

    // 0x1413dcb68: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3866;

    // 0x1413dcbf3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t447;
    *(uint8_t*)0x7fff001fed86 = t448;
    *(uint8_t*)0x7fff001fed85 = t449;
    *(uint8_t*)0x7fff001fed84 = t450;
    *(uint8_t*)0x7fff001fed83 = t451;
    *(uint8_t*)0x7fff001fed82 = t452;
    *(uint8_t*)0x7fff001fed81 = t453;
    *(uint64_t*)0x7fff001fed80 = v3821;

    // 0x1413dcc03: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t454;
    *(uint8_t*)0x7fff001fecf6 = t455;
    *(uint8_t*)0x7fff001fecf5 = t456;
    *(uint8_t*)0x7fff001fecf4 = t457;
    *(uint8_t*)0x7fff001fecf3 = t458;
    *(uint8_t*)0x7fff001fecf2 = t459;
    *(uint8_t*)0x7fff001fecf1 = t460;
    *(uint64_t*)0x7fff001fecf0 = v4045;

    // 0x1413dcc18: mov qword ptr [r9 + r10], rax
    *(uint8_t*)0x7fff001ff027 = t461;
    *(uint8_t*)0x7fff001ff026 = t462;
    *(uint8_t*)0x7fff001ff025 = t463;
    *(uint8_t*)0x7fff001ff024 = t464;
    *(uint8_t*)0x7fff001ff023 = t465;
    *(uint8_t*)0x7fff001ff022 = t466;
    *(uint8_t*)0x7fff001ff021 = t467;
    *(uint64_t*)0x7fff001ff020 = v4079;

    // 0x1413dcca5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1413dccbb: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff02f = t468;
    *(uint8_t*)0x7fff001ff02e = t469;
    *(uint8_t*)0x7fff001ff02d = t470;
    *(uint8_t*)0x7fff001ff02c = t471;
    *(uint8_t*)0x7fff001ff02b = t472;
    *(uint8_t*)0x7fff001ff02a = t473;
    *(uint8_t*)0x7fff001ff029 = t474;
    *(uint64_t*)0x7fff001ff028 = v4246;

    // 0x1413dccf4: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4340;

    // 0x1413dcd1d: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2980;

    // 0x1413dcd2b: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4338;

    // 0x1413dcd38: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4435;

    // 0x1413dcdce: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4610;

    // 0x1413dcdec: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x73;
    *(uint8_t*)0x7fff001fedae = 0xa2;
    *(uint8_t*)0x7fff001fedad = 0xb1;
    *(uint8_t*)0x7fff001fedac = 0x7b;
    *(uint8_t*)0x7fff001fedab = 0x43;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0x65;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1413dce10: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4688;

    // 0x1413dce52: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t475;
    *(uint8_t*)0x7fff001fedfe = t476;
    *(uint8_t*)0x7fff001fedfd = t477;
    *(uint8_t*)0x7fff001fedfc = t478;
    *(uint8_t*)0x7fff001fedfb = t479;
    *(uint8_t*)0x7fff001fedfa = t480;
    *(uint8_t*)0x7fff001fedf9 = t481;
    *(uint64_t*)0x7fff001fedf8 = v4747;

    // 0x1413dce56: add qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = t194;

    // 0x1413dce76: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t489;
    *(uint8_t*)0x7fff001fed96 = t490;
    *(uint8_t*)0x7fff001fed95 = t491;
    *(uint8_t*)0x7fff001fed94 = t492;
    *(uint8_t*)0x7fff001fed93 = t493;
    *(uint8_t*)0x7fff001fed92 = t494;
    *(uint8_t*)0x7fff001fed91 = t495;
    *(uint64_t*)0x7fff001fed90 = v4789;

    // 0x1413dce88: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t496;
    *(uint8_t*)0x7fff001fed1e = t497;
    *(uint8_t*)0x7fff001fed1d = t498;
    *(uint8_t*)0x7fff001fed1c = t499;
    *(uint8_t*)0x7fff001fed1b = t500;
    *(uint8_t*)0x7fff001fed1a = t501;
    *(uint8_t*)0x7fff001fed19 = t502;
    *(uint64_t*)0x7fff001fed18 = v4810;

    // 0x1413dce92: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t503;
    *(uint8_t*)0x7fff001fed2e = t504;
    *(uint8_t*)0x7fff001fed2d = t505;
    *(uint8_t*)0x7fff001fed2c = t506;
    *(uint8_t*)0x7fff001fed2b = t507;
    *(uint8_t*)0x7fff001fed2a = t508;
    *(uint8_t*)0x7fff001fed29 = t509;
    *(uint64_t*)0x7fff001fed28 = v4825;

    // 0x1413dce9c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t510;
    *(uint8_t*)0x7fff001fed26 = t511;
    *(uint8_t*)0x7fff001fed25 = t512;
    *(uint8_t*)0x7fff001fed24 = t513;
    *(uint8_t*)0x7fff001fed23 = t514;
    *(uint8_t*)0x7fff001fed22 = t515;
    *(uint8_t*)0x7fff001fed21 = t516;
    *(uint64_t*)0x7fff001fed20 = v4844;

    // 0x1413dcea3: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1413dcf1d: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dcf26: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dcf3e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xc8;
    *(uint8_t*)0x7fff001fedbe = 0x39;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x9d;
    *(uint8_t*)0x7fff001fedba = 0x8;
    *(uint8_t*)0x7fff001fedb9 = 0xd;
    *(uint64_t*)0x7fff001fedb8 = v5077;

    // 0x1413dcfa0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5178;

    // 0x1413dd000: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x625dd613;

    // 0x1413dd014: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dd016: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x62;
    *(uint8_t*)0x7fff001fed3a = 0x5d;
    *(uint8_t*)0x7fff001fed39 = 0xd6;
    *(uint64_t*)0x7fff001fed38 = v5361;

    // 0x1413dd033: mov word ptr [rax + r12], r13w
    *(uint8_t*)0x7fff001fedf1 = 0x9a;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint16_t*)0x7fff001fedf0 = 0x9a00;

    // 0x1413dd03b: cmp edx, edi
    *(bytes<0>*)<sym> = 0xb27c66fd;

    // 0x1413dd064: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x169ad5a8;

    // 0x1413dd06d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x16;
    *(uint8_t*)0x7fff001fedc2 = 0x9a;
    *(uint8_t*)0x7fff001fedc1 = 0xd5;
    *(uint64_t*)0x7fff001fedc0 = v5498;

    // 0x1413dd079: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dd085: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dd098: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xf1d6989b;

    // 0x1413dd09e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x16;
    *(uint8_t*)0x7fff001fee2e = 0x9a;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x169a0000;

    // 0x1413dd0ff: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0xc8;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0xca;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v5670;

    // 0x1413dd201: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t517;
    *(uint8_t*)0x7fff001fed46 = t518;
    *(uint8_t*)0x7fff001fed45 = t519;
    *(uint8_t*)0x7fff001fed44 = t520;
    *(uint8_t*)0x7fff001fed43 = t521;
    *(uint8_t*)0x7fff001fed42 = t522;
    *(uint8_t*)0x7fff001fed41 = t523;
    *(uint64_t*)0x7fff001fed40 = v5960;

    // 0x1413dd20f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t524;
    *(uint8_t*)0x7fff001fedd6 = t525;
    *(uint8_t*)0x7fff001fedd5 = t526;
    *(uint8_t*)0x7fff001fedd4 = t527;
    *(uint8_t*)0x7fff001fedd3 = t528;
    *(uint8_t*)0x7fff001fedd2 = t529;
    *(uint8_t*)0x7fff001fedd1 = t530;
    *(uint64_t*)0x7fff001fedd0 = v5977;

    // 0x1413dd216: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t531;
    *(uint8_t*)0x7fff001fedce = t532;
    *(uint8_t*)0x7fff001fedcd = t533;
    *(uint8_t*)0x7fff001fedcc = t534;
    *(uint8_t*)0x7fff001fedcb = t535;
    *(uint8_t*)0x7fff001fedca = t536;
    *(uint8_t*)0x7fff001fedc9 = t537;
    *(uint64_t*)0x7fff001fedc8 = v5996;

    // 0x1413dd22b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6025;

    // 0x1413dd28f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5aec5a68dba18318;

    // 0x1413dd2c2: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6202;

    // 0x1413dd3f7: cmp r11, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x1413dd426: movzx ecx, sil
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1413dd42a: and r11d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1413dd43a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v6648;

    // 0x1413dd44c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t549;
    *(uint8_t*)0x7fff001fee16 = t550;
    *(uint8_t*)0x7fff001fee15 = t551;
    *(uint8_t*)0x7fff001fee14 = t552;
    *(uint8_t*)0x7fff001fee13 = t553;
    *(uint8_t*)0x7fff001fee12 = t554;
    *(uint8_t*)0x7fff001fee11 = t555;
    *(uint64_t*)0x7fff001fee10 = v6670;

    // 0x1413dd461: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v6694;

    // 0x1413dd4ab: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t563;
    *(uint8_t*)0x7fff001fed4e = t564;
    *(uint8_t*)0x7fff001fed4d = t565;
    *(uint8_t*)0x7fff001fed4c = t566;
    *(uint8_t*)0x7fff001fed4b = t567;
    *(uint8_t*)0x7fff001fed4a = t568;
    *(uint8_t*)0x7fff001fed49 = t569;
    *(uint64_t*)0x7fff001fed48 = v6630;

    // 0x1413dd516: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v6919;

    // 0x1413dd563: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v6980;

    // 0x1413dd578: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v7004;

    // 0x1413dd5dc: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6853;

    // 0x1413dd603: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t570;
    *(uint8_t*)0x7fff001fee46 = t571;
    *(uint8_t*)0x7fff001fee45 = t572;
    *(uint8_t*)0x7fff001fee44 = t573;
    *(uint8_t*)0x7fff001fee43 = t574;
    *(uint8_t*)0x7fff001fee42 = t575;
    *(uint8_t*)0x7fff001fee41 = t576;
    *(uint64_t*)0x7fff001fee40 = v6919;

    // 0x1413dd606: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v7200;

    // 0x1413dd66c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t567;
    *(uint8_t*)0x7fff001fee0a = t568;
    *(uint8_t*)0x7fff001fee09 = t569;
    *(uint64_t*)0x7fff001fee08 = v7198;

    // 0x1413dd673: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t602;
    *(uint8_t*)0x7fff001fee76 = t603;
    *(uint8_t*)0x7fff001fee75 = t604;
    *(uint8_t*)0x7fff001fee74 = t605;
    *(uint8_t*)0x7fff001fee73 = t606;
    *(uint8_t*)0x7fff001fee72 = t607;
    *(uint8_t*)0x7fff001fee71 = t608;
    *(uint64_t*)0x7fff001fee70 = v7342;

    // 0x1413dd67e: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t609;
    *(uint8_t*)0x7fff001fee96 = t610;
    *(uint8_t*)0x7fff001fee95 = t611;
    *(uint8_t*)0x7fff001fee94 = t612;
    *(uint8_t*)0x7fff001fee93 = t613;
    *(uint8_t*)0x7fff001fee92 = t614;
    *(uint8_t*)0x7fff001fee91 = t615;
    *(uint64_t*)0x7fff001fee90 = v7361;

    // 0x1413dd6bf: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v7429;

    // 0x1413dd6e9: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t623;
    *(uint8_t*)0x7fff001feece = t624;
    *(uint8_t*)0x7fff001feecd = t625;
    *(uint8_t*)0x7fff001feecc = t626;
    *(uint8_t*)0x7fff001feecb = t627;
    *(uint8_t*)0x7fff001feeca = t628;
    *(uint8_t*)0x7fff001feec9 = t629;
    *(uint64_t*)0x7fff001feec8 = v7475;

    // 0x1413dd713: mov qword ptr [r15 + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7510;

    // 0x1413dd77d: mov qword ptr [r15 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t630;
    *(uint8_t*)0x7fff001fef2e = t631;
    *(uint8_t*)0x7fff001fef2d = t632;
    *(uint8_t*)0x7fff001fef2c = t633;
    *(uint8_t*)0x7fff001fef2b = t634;
    *(uint8_t*)0x7fff001fef2a = t635;
    *(uint8_t*)0x7fff001fef29 = t636;
    *(uint64_t*)0x7fff001fef28 = v7640;

    // 0x1413dd82c: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v7858;

    // 0x1413dd83a: mov qword ptr [r15 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t644;
    *(uint8_t*)0x7fff001fef46 = t645;
    *(uint8_t*)0x7fff001fef45 = t646;
    *(uint8_t*)0x7fff001fef44 = t647;
    *(uint8_t*)0x7fff001fef43 = t648;
    *(uint8_t*)0x7fff001fef42 = t649;
    *(uint8_t*)0x7fff001fef41 = t650;
    *(uint64_t*)0x7fff001fef40 = v7877;

    // 0x1413dd848: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t651;
    *(uint8_t*)0x7fff001fef66 = t652;
    *(uint8_t*)0x7fff001fef65 = t653;
    *(uint8_t*)0x7fff001fef64 = t654;
    *(uint8_t*)0x7fff001fef63 = t655;
    *(uint8_t*)0x7fff001fef62 = t656;
    *(uint8_t*)0x7fff001fef61 = t657;
    *(uint64_t*)0x7fff001fef60 = v7890;

    // 0x1413dd85d: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t658;
    *(uint8_t*)0x7fff001fef96 = t659;
    *(uint8_t*)0x7fff001fef95 = t660;
    *(uint8_t*)0x7fff001fef94 = t661;
    *(uint8_t*)0x7fff001fef93 = t662;
    *(uint8_t*)0x7fff001fef92 = t663;
    *(uint8_t*)0x7fff001fef91 = t664;
    *(uint64_t*)0x7fff001fef90 = v7915;

    // 0x1413dd870: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t665;
    *(uint8_t*)0x7fff001fef9e = t666;
    *(uint8_t*)0x7fff001fef9d = t667;
    *(uint8_t*)0x7fff001fef9c = t668;
    *(uint8_t*)0x7fff001fef9b = t669;
    *(uint8_t*)0x7fff001fef9a = t670;
    *(uint8_t*)0x7fff001fef99 = t671;
    *(uint64_t*)0x7fff001fef98 = v7940;

    // 0x1413dd8f8: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v8101;

    // 0x1413dd92e: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v8156;

    // 0x1403a639d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1403a63a2;

    // 0x1403a63aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1403a63ae;

    // 0xc839ca009d080d5d: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t686;
    *(uint8_t*)0xc839ca009d080d5d = t686;

    // 0xc839ca009d080d5f: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t687;
    *(uint8_t*)0xc839ca009d080d5d = t687;

    // 0xc839ca009d080d61: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t688;
    *(uint8_t*)0xc839ca009d080d5d = t688;

    // 0xc839ca009d080d63: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t689;
    *(uint8_t*)0xc839ca009d080d5d = t689;

    // 0xc839ca009d080d65: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t690;
    *(uint8_t*)0xc839ca009d080d5d = t690;

    // 0xc839ca009d080d67: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t691;
    *(uint8_t*)0xc839ca009d080d5d = t691;

    // 0xc839ca009d080d69: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t692;
    *(uint8_t*)0xc839ca009d080d5d = t692;

    // 0xc839ca009d080d6b: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t693;
    *(uint8_t*)0xc839ca009d080d5d = t693;

    // 0xc839ca009d080d6d: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t694;
    *(uint8_t*)0xc839ca009d080d5d = t694;

    // 0xc839ca009d080d6f: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t695;
    *(uint8_t*)0xc839ca009d080d5d = t695;

    // 0xc839ca009d080d71: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t696;
    *(uint8_t*)0xc839ca009d080d5d = t696;

    // 0xc839ca009d080d73: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t697;
    *(uint8_t*)0xc839ca009d080d5d = t697;

    // 0xc839ca009d080d75: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t698;
    *(uint8_t*)0xc839ca009d080d5d = t698;

    // 0xc839ca009d080d77: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t699;
    *(uint8_t*)0xc839ca009d080d5d = t699;

    // 0xc839ca009d080d79: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t700;
    *(uint8_t*)0xc839ca009d080d5d = t700;

    // 0xc839ca009d080d7b: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t701;
    *(uint8_t*)0xc839ca009d080d5d = t701;

    // 0xc839ca009d080d7d: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t702;
    *(uint8_t*)0xc839ca009d080d5d = t702;

    // 0xc839ca009d080d7f: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t703;
    *(uint8_t*)0xc839ca009d080d5d = t703;

    // 0xc839ca009d080d81: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t704;
    *(uint8_t*)0xc839ca009d080d5d = t704;

    // 0xc839ca009d080d83: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t705;
    *(uint8_t*)0xc839ca009d080d5d = t705;

    // 0xc839ca009d080d85: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t706;
    *(uint8_t*)0xc839ca009d080d5d = t706;

    // 0xc839ca009d080d87: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t707;
    *(uint8_t*)0xc839ca009d080d5d = t707;

    // 0xc839ca009d080d89: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t708;
    *(uint8_t*)0xc839ca009d080d5d = t708;

    // 0xc839ca009d080d8b: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t709;
    *(uint8_t*)0xc839ca009d080d5d = t709;

    // 0xc839ca009d080d8d: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t710;
    *(uint8_t*)0xc839ca009d080d5d = t710;

    // 0xc839ca009d080d8f: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t711;
    *(uint8_t*)0xc839ca009d080d5d = t711;

    // 0xc839ca009d080d91: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t712;
    *(uint8_t*)0xc839ca009d080d5d = t712;

    // 0xc839ca009d080d93: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t713;
    *(uint8_t*)0xc839ca009d080d5d = t713;

    // 0xc839ca009d080d95: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t714;
    *(uint8_t*)0xc839ca009d080d5d = t714;

    // 0xc839ca009d080d97: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t715;
    *(uint8_t*)0xc839ca009d080d5d = t715;

    // 0xc839ca009d080d99: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t716;
    *(uint8_t*)0xc839ca009d080d5d = t716;

    // 0xc839ca009d080d9b: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t717;
    *(uint8_t*)0xc839ca009d080d5d = t717;

    // 0xc839ca009d080d9d: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t718;
    *(uint8_t*)0xc839ca009d080d5d = t718;

    // 0xc839ca009d080d9f: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t719;
    *(uint8_t*)0xc839ca009d080d5d = t719;

    // 0xc839ca009d080da1: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t720;
    *(uint8_t*)0xc839ca009d080d5d = t720;

    // 0xc839ca009d080da3: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t721;
    *(uint8_t*)0xc839ca009d080d5d = t721;

    // 0xc839ca009d080da5: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t722;
    *(uint8_t*)0xc839ca009d080d5d = t722;

    // 0xc839ca009d080da7: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t723;
    *(uint8_t*)0xc839ca009d080d5d = t723;

    // 0xc839ca009d080da9: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t724;
    *(uint8_t*)0xc839ca009d080d5d = t724;

    // 0xc839ca009d080dab: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t725;
    *(uint8_t*)0xc839ca009d080d5d = t725;

    // 0xc839ca009d080dad: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t726;
    *(uint8_t*)0xc839ca009d080d5d = t726;

    // 0xc839ca009d080daf: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t727;
    *(uint8_t*)0xc839ca009d080d5d = t727;

    // 0xc839ca009d080db1: add byte ptr [rax], al
    *(uint8_t*)0xc839ca009d080d5d = t728;
    *(uint8_t*)0xc839ca009d080d5d = t728;
```
