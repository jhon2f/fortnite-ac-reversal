# Devirtualized pseudocode — chain driver_1404202a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404202a9` |
| seed | `0x2519e6a52b15225f` |
| insns_emulated | `4000` |
| expected_insns | `1338` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1450` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 6838 |
| stmts after lifting | 8074 |
| constant-only writes before fold | 6969 |
| constant-only writes after fold  | 6969 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 6108 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff080
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1452
```

## CSE common sub-expressions

```
    t1 = (v2934 * v2048)
    t2 = (v2970 * v2049)
    t3 = zext<?>(v3296)
    t4 = (v3301 ^ v3299)
    t5 = (v3303 * v3299)
    t6 = (v3314 >> 0x3c)
    t7 = (v3323 >> 0x20)
    t8 = (v3325 >> (zext<64>(extract<7:0>(v3316)) & 0x3f))
    t9 = (v3332 ^ v3310)
   t10 = (v3360 * v3299)
   t11 = (v3373 ^ v3371)
   t12 = (v3375 * v3371)
   t13 = (v3386 >> 0x3c)
   t14 = (v3395 >> 0x20)
   t15 = (v3397 >> (zext<64>(extract<7:0>(v3388)) & 0x3f))
   t16 = (v3404 ^ v3382)
   t17 = (v3411 * v3371)
   t18 = (v3422 ^ v3367)
   t19 = (v3435 ^ v3433)
   t20 = (v3437 * v3433)
   t21 = (v3448 >> 0x3c)
   t22 = (v3457 >> 0x20)
   t23 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t24 = (v3473 ^ v3424)
   t25 = (v3466 ^ v3444)
   t26 = (v3482 * v3433)
   t27 = (v3489 ^ v3431)
   t28 = (v3513 ^ v3493)
   t29 = (v3515 | v3475)
   t30 = (v3531 ^ v3529)
   t31 = (v3533 * v3529)
   t32 = (v3544 >> 0x3c)
   t33 = (v3553 >> 0x20)
   t34 = (v3555 >> (zext<64>(extract<7:0>(v3546)) & 0x3f))
   t35 = (v3562 ^ v3540)
   t36 = (v3569 * v3529)
   t37 = (v3576 ^ v3500)
   t38 = (v3610 ^ v3603)
   t39 = concat(0x0, ((v3624 == 1) ? 0x1 : 0x0))
   t40 = (v3619 | v3522)
   t41 = concat(0x0, ((v3651 == 0) ? 0x1 : 0x0))
   t42 = (v3668 ^ v3666)
   t43 = (v3670 * v3666)
   t44 = (v3681 >> 0x3c)
   t45 = (v3690 >> 0x20)
   t46 = (v3692 >> (zext<64>(extract<7:0>(v3683)) & 0x3f))
   t47 = (v3699 ^ v3677)
   t48 = (v3712 * v3666)
   t49 = (v3418 ^ v3719)
   t50 = (v3732 ^ v3723)
   t51 = (v3754 ^ v3741)
   t52 = (v3756 * v3741)
   t53 = (v3767 >> 0x3c)
   t54 = (v3776 >> 0x20)
   t55 = (v3778 >> (zext<64>(extract<7:0>(v3769)) & 0x3f))
   t56 = (v3785 ^ v3763)
   t57 = (v3792 * v3741)
   t58 = (v3799 ^ v3730)
   t59 = (v3821 ^ v3814)
   t60 = (v3823 | v3734)
   t61 = concat(0x0, ((v3842 == 1) ? 0x1 : 0x0))
   t62 = (v3297 ^ v3846)
   t63 = (v3848 * v3846)
   t64 = (v3859 >> 0x3c)
   t65 = (v3868 >> 0x20)
   t66 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t67 = (v3877 ^ v3855)
   t68 = (v3884 * v3846)
   t69 = (v3891 ^ v3730)
   t70 = concat(0x0, ((v3910 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v3916)
   t72 = (v3924 | v3653)
   t73 = (v3939 * v3341)
   t74 = (v3960 + v3946)
   t75 = concat(0x0, ((v4455 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4461)
   t77 = zext<?>(v4498)
   t78 = (v4409 * v4499)
   t79 = (v4490 + v4506)
   t80 = (v4952 ^ v4948)
   t81 = (v4954 * v4948)
   t82 = (v4965 >> 0x3c)
   t83 = (v4974 >> 0x20)
   t84 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t85 = (v4992 ^ v4990)
   t86 = (v4996 * v4990)
   t87 = (v5007 >> 0x3c)
   t88 = (v5016 >> 0x20)
   t89 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t90 = (v4983 ^ v4961)
   t91 = (v5032 * v4948)
   t92 = (v5025 ^ v5003)
   t93 = (v5043 * v4990)
   t94 = (v5039 ^ v5050)
   t95 = (v5061 ^ v5054)
   t96 = (v5072 ^ v5070)
   t97 = (v5076 * v5070)
   t98 = (v5087 >> 0x3c)
   t99 = (v5096 >> 0x20)
  t100 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t101 = (v5105 ^ v5083)
  t102 = (v5112 * v5070)
  t103 = (v5119 ^ v5050)
  t104 = (v5130 ^ v5123)
  t105 = (v5132 | v5063)
  t106 = concat(0x0, ((v5151 == 1) ? 0x1 : 0x0))
  t107 = (v5074 ^ v5166)
  t108 = (v5168 * v5166)
  t109 = (v5179 >> 0x3c)
  t110 = (v5188 >> 0x20)
  t111 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
  t112 = (v5197 ^ v5175)
  t113 = (v5217 * v5166)
  t114 = (v5224 ^ v5050)
  t115 = (v5235 ^ v5228)
  t116 = concat(0x0, ((v5242 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5259)
  t118 = zext<?>(v5267)
  t119 = zext<?>(v5275)
  t120 = (v5276 * v4674)
  t121 = (v5299 + v5285)
  t122 = (v6151 ^ v6147)
  t123 = (v6153 * v6147)
  t124 = (v6164 >> 0x3c)
  t125 = (v6173 >> 0x20)
  t126 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t127 = (v6182 ^ v6160)
  t128 = (v6189 * v6147)
  t129 = (v6196 ^ v3431)
  t130 = (v6260 + v6268)
  t131 = (v6302 + v6294)
  t132 = (v6316 + v6268)
  t133 = (v6149 ^ v6332)
  t134 = (v6334 * v6332)
  t135 = (v6345 >> 0x3c)
  t136 = (v6354 >> 0x20)
  t137 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
  t138 = (v6363 ^ v6341)
  t139 = (v6379 * v6332)
  t140 = (v6386 ^ v3730)
  t141 = (v6462 + v6454)
  t142 = (v6586 - v6566)
  t143 = (v6733 * v6735)
  t144 = (v6741 * v6735)
  t145 = (v6737 + v6784)
  t146 = (v6786 + v6776)
  t147 = (v6743 + v6776)
  t148 = (v6816 + v6896)
  t149 = (v7046 | v5146)
  t150 = concat(0x0, ((v7053 == 0) ? 0x1 : 0x0))
  t151 = (v7127 * v7129)
  t152 = (v7135 * v7129)
  t153 = (v7131 + v7187)
  t154 = (v7137 + v7187)
  t155 = sext<?>(v3751)
  t156 = (v7269 * v7267)
  t157 = (v7271 - v7275)
  t158 = (v7285 + v7293)
  t159 = (v7351 * v7267)
  t160 = (v7384 - v7275)
  t161 = (v7400 + v7293)
  t162 = (v7203 + v7632)
  t163 = (v7653 + v7632)
  t164 = (v7960 - v7925)
  t165 = (v7978 + v7970)
  t166 = (v8011 + v8003)
  t167 = (v8046 + v8038)
  t168 = concat(0x0, (((v3651 == 0) ? 0x1 : 0x0) | 0x1))
  t169 = zext<?>(v8672)
  t170 = zext<?>(v8682)
  t171 = (v8699 * v8692)
  t172 = (v8705 + v8701)
  t173 = (v8707 * v3013)
  t174 = (v8732 + v8251)
  t175 = (v8251 + v7195)
  t176 = (v8844 ^ v8840)
  t177 = (v8846 * v8840)
  t178 = (v8857 >> 0x3c)
  t179 = (v8866 >> 0x20)
  t180 = (v8868 >> (zext<64>(extract<7:0>(v8859)) & 0x3f))
  t181 = (v8875 ^ v8853)
  t182 = (v8901 * v8840)
  t183 = (v8842 ^ v8912)
  t184 = (v8914 * v8912)
  t185 = (v8925 >> 0x3c)
  t186 = (v8934 >> 0x20)
  t187 = (v8936 >> (zext<64>(extract<7:0>(v8927)) & 0x3f))
  t188 = (v8943 ^ v8921)
  t189 = (v8950 * v8912)
  t190 = (v8957 ^ v8908)
  t191 = (v8968 ^ v8961)
  t192 = (v8970 * v8977)
  t193 = (v8983 - v4183)
  t194 = (v9049 + v9041)
  t195 = (v9503 - v7925)
  t196 = (v9555 + v9553)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2936)
  t282 = extract<55:48>(v2936)
  t283 = extract<47:40>(v2936)
  t284 = extract<39:32>(v2936)
  t285 = extract<31:24>(v2936)
  t286 = extract<23:16>(v2936)
  t287 = extract<15:8>(v2936)
  t288 = extract<63:56>(v2972)
  t289 = extract<55:48>(v2972)
  t290 = extract<47:40>(v2972)
  t291 = extract<39:32>(v2972)
  t292 = extract<31:24>(v2972)
  t293 = extract<23:16>(v2972)
  t294 = extract<15:8>(v2972)
  t295 = extract<63:56>(v2987)
  t296 = extract<55:48>(v2987)
  t297 = extract<47:40>(v2987)
  t298 = extract<39:32>(v2987)
  t299 = extract<31:24>(v2987)
  t300 = extract<23:16>(v2987)
  t301 = extract<15:8>(v2987)
  t302 = extract<63:56>(v3013)
  t303 = extract<55:48>(v3013)
  t304 = extract<47:40>(v3013)
  t305 = extract<39:32>(v3013)
  t306 = extract<31:24>(v3013)
  t307 = extract<23:16>(v3013)
  t308 = extract<15:8>(v3013)
  t309 = extract<63:56>(v3039)
  t310 = extract<55:48>(v3039)
  t311 = extract<47:40>(v3039)
  t312 = extract<39:32>(v3039)
  t313 = extract<31:24>(v3039)
  t314 = extract<23:16>(v3039)
  t315 = extract<15:8>(v3039)
  t316 = extract<63:56>(v3052)
  t317 = extract<55:48>(v3052)
  t318 = extract<47:40>(v3052)
  t319 = extract<39:32>(v3052)
  t320 = extract<31:24>(v3052)
  t321 = extract<23:16>(v3052)
  t322 = extract<15:8>(v3052)
  t323 = extract<7:0>(v2940)
  t324 = zext<?>(v3295)
  t325 = extract<63:56>(v3431)
  t326 = extract<55:48>(v3431)
  t327 = extract<47:40>(v3431)
  t328 = extract<39:32>(v3431)
  t329 = extract<31:24>(v3431)
  t330 = extract<23:16>(v3431)
  t331 = extract<15:8>(v3431)
  t332 = extract<63:56>(v3297)
  t333 = extract<55:48>(v3297)
  t334 = extract<47:40>(v3297)
  t335 = extract<39:32>(v3297)
  t336 = extract<31:24>(v3296)
  t337 = extract<23:16>(v3296)
  t338 = extract<15:8>(v3296)
  t339 = extract<63:56>(v3730)
  t340 = extract<55:48>(v3730)
  t341 = extract<47:40>(v3730)
  t342 = extract<39:32>(v3730)
  t343 = extract<31:24>(v3730)
  t344 = extract<23:16>(v3730)
  t345 = extract<15:8>(v3730)
  t346 = (v3895 - v3902)
  t347 = (extract<31:0>(v3914) & extract<31:0>(v3844))
  t348 = extract<63:56>(v3917)
  t349 = extract<55:48>(v3917)
  t350 = extract<47:40>(v3917)
  t351 = extract<39:32>(v3917)
  t352 = extract<31:24>(v3916)
  t353 = extract<23:16>(v3916)
  t354 = extract<15:8>(v3916)
  t355 = (extract<31:0>(v4459) & extract<31:0>(v4457))
  t356 = extract<63:56>(v4462)
  t357 = extract<55:48>(v4462)
  t358 = extract<47:40>(v4462)
  t359 = extract<39:32>(v4462)
  t360 = extract<31:24>(v4461)
  t361 = extract<23:16>(v4461)
  t362 = extract<15:8>(v4461)
  t363 = (v4461 | v3916)
  t364 = extract<63:56>(v5146)
  t365 = extract<55:48>(v5146)
  t366 = extract<47:40>(v5146)
  t367 = extract<39:32>(v5146)
  t368 = extract<31:24>(v5146)
  t369 = extract<23:16>(v5146)
  t370 = extract<15:8>(v5146)
  t371 = extract<63:56>(v5237)
  t372 = extract<55:48>(v5237)
  t373 = extract<47:40>(v5237)
  t374 = extract<39:32>(v5237)
  t375 = extract<31:24>(v5237)
  t376 = extract<23:16>(v5237)
  t377 = extract<15:8>(v5237)
  t378 = (extract<31:0>(v5257) & extract<31:0>(v5164))
  t379 = (v5259 | 0x1)
  t380 = (v4498 | v5267)
  t381 = extract<63:56>(v6200)
  t382 = extract<55:48>(v6200)
  t383 = extract<47:40>(v6200)
  t384 = extract<39:32>(v6200)
  t385 = extract<31:24>(v6200)
  t386 = extract<23:16>(v6200)
  t387 = extract<15:8>(v6200)
  t388 = extract<63:56>(v6390)
  t389 = extract<55:48>(v6390)
  t390 = extract<47:40>(v6390)
  t391 = extract<39:32>(v6390)
  t392 = extract<31:24>(v6390)
  t393 = extract<23:16>(v6390)
  t394 = extract<15:8>(v6390)
  t395 = extract<63:56>(v6687)
  t396 = extract<55:48>(v6687)
  t397 = extract<47:40>(v6687)
  t398 = extract<39:32>(v6687)
  t399 = extract<31:24>(v6687)
  t400 = extract<23:16>(v6687)
  t401 = extract<15:8>(v6687)
  t402 = extract<63:56>(v7195)
  t403 = extract<55:48>(v7195)
  t404 = extract<47:40>(v7195)
  t405 = extract<39:32>(v7195)
  t406 = extract<31:24>(v7195)
  t407 = extract<23:16>(v7195)
  t408 = extract<15:8>(v7195)
  t409 = extract<63:56>(v7408)
  t410 = extract<55:48>(v7408)
  t411 = extract<47:40>(v7408)
  t412 = extract<39:32>(v7408)
  t413 = extract<31:24>(v7408)
  t414 = extract<23:16>(v7408)
  t415 = extract<15:8>(v7408)
  t416 = extract<63:56>(v7435)
  t417 = extract<55:48>(v7435)
  t418 = extract<47:40>(v7435)
  t419 = extract<39:32>(v7435)
  t420 = extract<31:24>(v7435)
  t421 = extract<23:16>(v7435)
  t422 = extract<15:8>(v7435)
  t423 = extract<63:56>(v7653)
  t424 = extract<55:48>(v7653)
  t425 = extract<47:40>(v7653)
  t426 = extract<39:32>(v7653)
  t427 = extract<31:24>(v7653)
  t428 = extract<23:16>(v7653)
  t429 = extract<15:8>(v7653)
  t430 = extract<63:56>(v7777)
  t431 = extract<55:48>(v7777)
  t432 = extract<47:40>(v7777)
  t433 = extract<39:32>(v7777)
  t434 = extract<31:24>(v7777)
  t435 = extract<23:16>(v7777)
  t436 = extract<15:8>(v7777)
  t437 = extract<63:56>(v8048)
  t438 = extract<55:48>(v8048)
  t439 = extract<47:40>(v8048)
  t440 = extract<39:32>(v8048)
  t441 = extract<31:24>(v8048)
  t442 = extract<23:16>(v8048)
  t443 = extract<15:8>(v8048)
  t444 = (((v3651 == 0) ? 0x1 : 0x0) | 0x1)
  t445 = zext<?>(v8671)
  t446 = (v8672 & 0x1)
  t447 = extract<63:56>(v8715)
  t448 = extract<55:48>(v8715)
  t449 = extract<47:40>(v8715)
  t450 = extract<39:32>(v8715)
  t451 = extract<31:24>(v8715)
  t452 = extract<23:16>(v8715)
  t453 = extract<15:8>(v8715)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fece3e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab8982: mov rbp, rsp
    rbp = v2770;

    // 0x142ab898c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ab8997: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142ab899f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142ab89db: mov rsi, rdx
    rsi = v2861;

    // 0x142ab89e8: mov rcx, r9
    rcx = v2867;

    // 0x142ab89ff: mov r8, rsi
    r8 = v2863;

    // 0x142ab8a05: add rax, rdx
    rax = v2901;

    // 0x142ab8a1d: imul rcx, qword ptr [r12 + 8]
    rcx = t1;

    // 0x142ab8a23: mov rsi, rcx
    rsi = v2936;

    // 0x142ab8a4e: imul rcx, qword ptr [r12 + 0x170]
    rcx = t2;

    // 0x142ab8a5e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142ab8a70: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142ab8a7f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142ab8a8e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142ab8a9a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142ab8adf: mov rcx, r9
    rcx = v2867;

    // 0x142ab8afd: add rax, rdx
    rax = v3141;

    // 0x142ab8b3f: mov rax, r9
    rax = v2867;

    // 0x142ab8b59: add r12, rcx
    r12 = v3241;

    // 0x142ab8b7a: movzx r8d, sil
    r8 = t3;

    // 0x142ab8b88: mov r10, r8
    r10 = v3297;

    // 0x142ab8b8b: xor r10, rsi
    r10 = t4;

    // 0x142ab8b8e: imul r10, rsi
    r10 = t5;

    // 0x142ab8b92: mov rcx, r10
    rcx = v3310;

    // 0x142ab8b95: shr rcx, 0x3c
    rcx = t6;

    // 0x142ab8b99: mov rax, r10
    rax = v3310;

    // 0x142ab8b9c: shr rax, 0x20
    rax = t7;

    // 0x142ab8ba0: shr rax, cl
    rax = t8;

    // 0x142ab8bb4: xor rax, r10
    rax = t9;

    // 0x142ab8bb7: imul rax, rsi
    rax = t10;

    // 0x142ab8bc5: mov rsi, r8
    rsi = v3297;

    // 0x142ab8bc8: xor rsi, rdx
    rsi = t11;

    // 0x142ab8bcb: imul rsi, rdx
    rsi = t12;

    // 0x142ab8bcf: mov rcx, rsi
    rcx = v3382;

    // 0x142ab8bd2: shr rcx, 0x3c
    rcx = t13;

    // 0x142ab8bd6: mov r13, rsi
    r13 = v3382;

    // 0x142ab8bd9: shr r13, 0x20
    r13 = t14;

    // 0x142ab8bdd: shr r13, cl
    r13 = t15;

    // 0x142ab8be0: xor r13, rsi
    r13 = t16;

    // 0x142ab8be3: imul r13, rdx
    r13 = t17;

    // 0x142ab8be7: mov rdx, r13
    rdx = v3418;

    // 0x142ab8bea: xor rdx, rax
    rdx = t18;

    // 0x142ab8bed: mov r15, rax
    r15 = v3367;

    // 0x142ab8bfa: mov rax, r8
    rax = v3297;

    // 0x142ab8bfd: xor rax, rsi
    rax = t19;

    // 0x142ab8c00: imul rax, rsi
    rax = t20;

    // 0x142ab8c04: mov rcx, rax
    rcx = v3444;

    // 0x142ab8c07: shr rcx, 0x3c
    rcx = t21;

    // 0x142ab8c0b: mov r10, rax
    r10 = v3444;

    // 0x142ab8c0e: shr r10, 0x20
    r10 = t22;

    // 0x142ab8c12: shr r10, cl
    r10 = t23;

    // 0x142ab8c1f: xor rcx, rdx
    rcx = t24;

    // 0x142ab8c22: xor r10, rax
    r10 = t25;

    // 0x142ab8c25: imul r10, rsi
    r10 = t26;

    // 0x142ab8c29: xor r10, r15
    r10 = t27;

    // 0x142ab8c2c: mov rsi, r15
    rsi = v3431;

    // 0x142ab8c3d: xor r15, r10
    r15 = t28;

    // 0x142ab8c40: or r15, rcx
    r15 = t29;

    // 0x142ab8c4d: mov rdx, r8
    rdx = v3297;

    // 0x142ab8c50: xor rdx, rax
    rdx = t30;

    // 0x142ab8c53: imul rdx, rax
    rdx = t31;

    // 0x142ab8c57: mov rcx, rdx
    rcx = v3540;

    // 0x142ab8c5a: shr rcx, 0x3c
    rcx = t32;

    // 0x142ab8c5e: mov r10, rdx
    r10 = v3540;

    // 0x142ab8c61: shr r10, 0x20
    r10 = t33;

    // 0x142ab8c65: shr r10, cl
    r10 = t34;

    // 0x142ab8c68: xor r10, rdx
    r10 = t35;

    // 0x142ab8c6b: imul r10, rax
    r10 = t36;

    // 0x142ab8c6f: mov rax, rbx
    rax = v2805;

    // 0x142ab8c80: xor r10, rsi
    r10 = t37;

    // 0x142ab8c8f: xor rax, r10
    rax = t38;

    // 0x142ab8c92: sete cl
    rcx = t39;

    // 0x142ab8c9b: or rax, r15
    rax = t40;

    // 0x142ab8c9e: setne sil
    rsi = t41;

    // 0x142ab8cb3: mov rdx, r8
    rdx = v3297;

    // 0x142ab8cb6: xor rdx, rax
    rdx = t42;

    // 0x142ab8cb9: imul rdx, rax
    rdx = t43;

    // 0x142ab8cbd: mov rcx, rdx
    rcx = v3677;

    // 0x142ab8cc0: shr rcx, 0x3c
    rcx = t44;

    // 0x142ab8cc4: mov r10, rdx
    r10 = v3677;

    // 0x142ab8cc7: shr r10, 0x20
    r10 = t45;

    // 0x142ab8ccb: shr r10, cl
    r10 = t46;

    // 0x142ab8cdc: xor r10, rdx
    r10 = t47;

    // 0x142ab8cdf: imul r10, rax
    r10 = t48;

    // 0x142ab8ce3: xor r13, r10
    r13 = t49;

    // 0x142ab8ce6: mov r12, r10
    r12 = v3719;

    // 0x142ab8cf3: xor rax, r13
    rax = t50;

    // 0x142ab8d07: mov r10, r8
    r10 = v3297;

    // 0x142ab8d0a: xor r10, rdx
    r10 = t51;

    // 0x142ab8d0d: imul r10, rdx
    r10 = t52;

    // 0x142ab8d11: mov rcx, r10
    rcx = v3763;

    // 0x142ab8d14: shr rcx, 0x3c
    rcx = t53;

    // 0x142ab8d18: mov r14, r10
    r14 = v3763;

    // 0x142ab8d1b: shr r14, 0x20
    r14 = t54;

    // 0x142ab8d1f: shr r14, cl
    r14 = t55;

    // 0x142ab8d22: xor r14, r10
    r14 = t56;

    // 0x142ab8d25: imul r14, rdx
    r14 = t57;

    // 0x142ab8d30: xor r14, r12
    r14 = t58;

    // 0x142ab8d3d: xor rcx, r14
    rcx = t59;

    // 0x142ab8d42: or rcx, rax
    rcx = t60;

    // 0x142ab8d45: sete dl
    rdx = t61;

    // 0x142ab8d52: xor r8, rax
    r8 = t62;

    // 0x142ab8d55: imul r8, rax
    r8 = t63;

    // 0x142ab8d59: mov rcx, r8
    rcx = v3855;

    // 0x142ab8d5c: shr rcx, 0x3c
    rcx = t64;

    // 0x142ab8d60: mov r14, r8
    r14 = v3855;

    // 0x142ab8d63: shr r14, 0x20
    r14 = t65;

    // 0x142ab8d67: shr r14, cl
    r14 = t66;

    // 0x142ab8d6a: xor r14, r8
    r14 = t67;

    // 0x142ab8d6d: imul r14, rax
    r14 = t68;

    // 0x142ab8d71: xor r14, r12
    r14 = t69;

    // 0x142ab8d86: sete cl
    rcx = t70;

    // 0x142ab8d89: and ecx, edx
    rcx = t71;

    // 0x142ab8d8b: mov rax, rcx
    rax = v3917;

    // 0x142ab8d8e: mov r14, rcx
    r14 = v3917;

    // 0x142ab8d98: or rax, rsi
    rax = t72;

    // 0x142ab8d9b: imul rax, qword ptr [rbp - 0x70]
    rax = t73;

    // 0x142ab8db1: add rcx, rax
    rcx = t74;

    // 0x142ab8dc1: mov r10, qword ptr [rbp - 0x18]
    r10 = v3268;

    // 0x142ab8dc5: mov rdx, r10
    rdx = v3985;

    // 0x142ab8dd8: mov r12, qword ptr [rbp - 0x20]
    r12 = v2899;

    // 0x142ab8de3: add rax, r8
    rax = v4013;

    // 0x142ab8e14: mov rcx, r9
    rcx = v2867;

    // 0x142ab8e2e: add rax, rdx
    rax = v4085;

    // 0x142ab8e4c: mov rcx, r9
    rcx = v2867;

    // 0x142ab8e66: add rax, rdx
    rax = v4147;

    // 0x142ab8eb3: mov rcx, r9
    rcx = v2867;

    // 0x142ab8ecd: add rax, rdx
    rax = v4269;

    // 0x142ab8ef8: mov rcx, r9
    rcx = v2867;

    // 0x142ab8f12: add rax, rdx
    rax = v4344;

    // 0x142ab8f3d: mov rax, r10
    rax = v3985;

    // 0x142ab8f40: mov r13, r10
    r13 = v3985;

    // 0x142ab8f7b: sete r8b
    r8 = t75;

    // 0x142ab8f7f: mov r11, qword ptr [rbp - 0x28]
    r11 = v3626;

    // 0x142ab8f83: and r11d, r8d
    r11 = t76;

    // 0x142ab8f9a: or r11d, r14d
    r11 = t77;

    // 0x142ab8f9d: imul rcx, r11
    rcx = t78;

    // 0x142ab8fa1: add rsi, rcx
    rsi = t79;

    // 0x142ab8fa4: mov rdx, r12
    rdx = v4007;

    // 0x142ab8fb5: add rax, rsi
    rax = v4535;

    // 0x142ab8fee: add r12, rax
    r12 = v4597;

    // 0x142ab8ffe: mov rsi, r13
    rsi = v4397;

    // 0x142ab900e: mov rdi, r10
    rdi = v4553;

    // 0x142ab9011: xor rdi, rdx
    rdi = v4632;

    // 0x142ab9018: mov rcx, rdi
    rcx = v4643;

    // 0x142ab901f: mov rax, rdi
    rax = v4643;

    // 0x142ab9047: mov r8, r10
    r8 = v4553;

    // 0x142ab904a: xor r8, rdx
    r8 = v4693;

    // 0x142ab9051: mov rcx, r8
    rcx = v4704;

    // 0x142ab9058: mov rdi, r8
    rdi = v4704;

    // 0x142ab905f: shr rdi, cl
    rdi = v4719;

    // 0x142ab9083: mov r8, r10
    r8 = v4553;

    // 0x142ab9086: xor r8, rax
    r8 = v4760;

    // 0x142ab908d: mov rcx, r8
    rcx = v4771;

    // 0x142ab9094: mov r9, r8
    r9 = v4771;

    // 0x142ab90b7: or rcx, rdx
    rcx = v4753;

    // 0x142ab90ce: mov r8, r10
    r8 = v4553;

    // 0x142ab90d1: xor r8, rdx
    r8 = v4854;

    // 0x142ab90d8: mov rcx, r8
    rcx = v4865;

    // 0x142ab90df: mov r13, r8
    r13 = v4865;

    // 0x142ab911b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3297;

    // 0x142ab9122: mov rdx, rsi
    rdx = v4950;

    // 0x142ab9125: xor rdx, rdi
    rdx = t80;

    // 0x142ab9128: imul rdx, rdi
    rdx = t81;

    // 0x142ab912c: mov rcx, rdx
    rcx = v4961;

    // 0x142ab912f: shr rcx, 0x3c
    rcx = t82;

    // 0x142ab9133: mov rax, rdx
    rax = v4961;

    // 0x142ab9136: shr rax, 0x20
    rax = t83;

    // 0x142ab913a: shr rax, cl
    rax = t84;

    // 0x142ab9147: mov r13, rsi
    r13 = v4950;

    // 0x142ab914a: mov r15, rsi
    r15 = v4950;

    // 0x142ab914d: xor r13, r8
    r13 = t85;

    // 0x142ab9150: imul r13, r8
    r13 = t86;

    // 0x142ab9154: mov rcx, r13
    rcx = v5003;

    // 0x142ab9157: shr rcx, 0x3c
    rcx = t87;

    // 0x142ab915b: mov rsi, r13
    rsi = v5003;

    // 0x142ab915e: shr rsi, 0x20
    rsi = t88;

    // 0x142ab9162: shr rsi, cl
    rsi = t89;

    // 0x142ab9165: xor rax, rdx
    rax = t90;

    // 0x142ab9168: imul rax, rdi
    rax = t91;

    // 0x142ab916c: xor rsi, r13
    rsi = t92;

    // 0x142ab916f: imul rsi, r8
    rsi = t93;

    // 0x142ab9173: xor rax, rsi
    rax = t94;

    // 0x142ab9180: xor rdx, rax
    rdx = t95;

    // 0x142ab918d: mov rdi, r15
    rdi = v4994;

    // 0x142ab9190: mov r13, r15
    r13 = v4994;

    // 0x142ab9193: xor rdi, rax
    rdi = t96;

    // 0x142ab9196: imul rdi, rax
    rdi = t97;

    // 0x142ab919a: mov rcx, rdi
    rcx = v5083;

    // 0x142ab919d: shr rcx, 0x3c
    rcx = t98;

    // 0x142ab91a1: mov r8, rdi
    r8 = v5083;

    // 0x142ab91a4: shr r8, 0x20
    r8 = t99;

    // 0x142ab91a8: shr r8, cl
    r8 = t100;

    // 0x142ab91ab: xor r8, rdi
    r8 = t101;

    // 0x142ab91ae: imul r8, rax
    r8 = t102;

    // 0x142ab91b2: xor r8, rsi
    r8 = t103;

    // 0x142ab91bf: xor rcx, r8
    rcx = t104;

    // 0x142ab91c4: or rcx, rdx
    rcx = t105;

    // 0x142ab91ce: sete al
    rax = t106;

    // 0x142ab91db: xor r13, rdx
    r13 = t107;

    // 0x142ab91de: imul r13, rdx
    r13 = t108;

    // 0x142ab91e2: mov rcx, r13
    rcx = v5175;

    // 0x142ab91e5: shr rcx, 0x3c
    rcx = t109;

    // 0x142ab91e9: mov r8, r13
    r8 = v5175;

    // 0x142ab91ec: shr r8, 0x20
    r8 = t110;

    // 0x142ab91f0: shr r8, cl
    r8 = t111;

    // 0x142ab9201: xor r8, r13
    r8 = t112;

    // 0x142ab9204: imul r8, rdx
    r8 = t113;

    // 0x142ab9208: xor r8, rsi
    r8 = t114;

    // 0x142ab9215: xor rcx, r8
    rcx = t115;

    // 0x142ab9224: sete cl
    rcx = t116;

    // 0x142ab9227: and ecx, eax
    rcx = t117;

    // 0x142ab9229: or ecx, r9d
    rcx = t118;

    // 0x142ab922c: or r11d, ecx
    r11 = t119;

    // 0x142ab922f: mov r15, rcx
    r15 = v5268;

    // 0x142ab9232: imul r11, rbx
    r11 = t120;

    // 0x142ab9247: add rax, r11
    rax = t121;

    // 0x142ab9254: mov rsi, r10
    rsi = v4553;

    // 0x142ab9257: xor rsi, rdx
    rsi = v5315;

    // 0x142ab925e: mov rcx, rsi
    rcx = v5326;

    // 0x142ab9265: mov rbx, rsi
    rbx = v5326;

    // 0x142ab9279: mov r11, r10
    r11 = v4553;

    // 0x142ab927c: xor r11, r8
    r11 = v5355;

    // 0x142ab9283: mov rcx, r11
    rcx = v5366;

    // 0x142ab928a: mov r9, r11
    r9 = v5366;

    // 0x142ab92ac: mov r8, r10
    r8 = v4553;

    // 0x142ab92af: xor r8, rsi
    r8 = v5417;

    // 0x142ab92b6: mov rcx, r8
    rcx = v5428;

    // 0x142ab92bd: mov rdx, r8
    rdx = v5428;

    // 0x142ab92db: mov r8, r10
    r8 = v4553;

    // 0x142ab92de: xor r8, rsi
    r8 = v5475;

    // 0x142ab92e5: mov rcx, r8
    rcx = v5486;

    // 0x142ab92ec: mov r11, r8
    r11 = v5486;

    // 0x142ab931a: mov r14, qword ptr [rbp - 0x20]
    r14 = v2899;

    // 0x142ab934b: xor r10, rsi
    r10 = v5601;

    // 0x142ab9352: mov rcx, r10
    rcx = v5610;

    // 0x142ab9359: mov r8, r10
    r8 = v5610;

    // 0x142ab939c: mov rsi, rdi
    rsi = v5669;

    // 0x142ab939f: xor rsi, rdx
    rsi = v5693;

    // 0x142ab93a6: mov rcx, rsi
    rcx = v5704;

    // 0x142ab93ad: mov r9, rsi
    r9 = v5704;

    // 0x142ab93c4: mov r8, rdi
    r8 = v5669;

    // 0x142ab93c7: xor r8, rsi
    r8 = v5740;

    // 0x142ab93ce: mov rcx, r8
    rcx = v5751;

    // 0x142ab93d5: mov r10, r8
    r10 = v5751;

    // 0x142ab93f7: mov rsi, rdi
    rsi = v5669;

    // 0x142ab93fa: mov r12, rdi
    r12 = v5669;

    // 0x142ab93fd: xor rsi, rdx
    rsi = v5802;

    // 0x142ab9404: mov rcx, rsi
    rcx = v5815;

    // 0x142ab940b: mov r8, rsi
    r8 = v5815;

    // 0x142ab943d: mov rdi, r14
    rdi = v5551;

    // 0x142ab944f: sub r9, r11
    r9 = v5895;

    // 0x142ab946d: mov r8, r12
    r8 = v5806;

    // 0x142ab9477: xor r8, rsi
    r8 = v5931;

    // 0x142ab947e: mov rcx, r8
    rcx = v5953;

    // 0x142ab9485: mov rbx, r8
    rbx = v5953;

    // 0x142ab94c4: mov rsi, r12
    rsi = v5806;

    // 0x142ab94c7: xor rsi, rdx
    rsi = v6041;

    // 0x142ab94ce: mov rcx, rsi
    rcx = v6052;

    // 0x142ab94d5: mov r8, rsi
    r8 = v6052;

    // 0x142ab94e9: add r9, r11
    r9 = v5880;

    // 0x142ab94ec: sub r8, r9
    r8 = v6092;

    // 0x142ab950a: sub r11, r9
    r11 = v6129;

    // 0x142ab950d: sub r11, r10
    r11 = v6131;

    // 0x142ab951a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3297;

    // 0x142ab9521: mov rsi, r8
    rsi = v6149;

    // 0x142ab9524: xor rsi, rdx
    rsi = t122;

    // 0x142ab9527: imul rsi, rdx
    rsi = t123;

    // 0x142ab952b: mov rcx, rsi
    rcx = v6160;

    // 0x142ab952e: shr rcx, 0x3c
    rcx = t124;

    // 0x142ab9532: mov rax, rsi
    rax = v6160;

    // 0x142ab9535: shr rax, 0x20
    rax = t125;

    // 0x142ab9539: shr rax, cl
    rax = t126;

    // 0x142ab953c: xor rax, rsi
    rax = t127;

    // 0x142ab953f: imul rax, rdx
    rax = t128;

    // 0x142ab9543: xor rax, qword ptr [rbp - 0x68]
    rax = t129;

    // 0x142ab9547: mov rdx, rax
    rdx = v6200;

    // 0x142ab9551: mov r13d, r15d
    r13 = t118;

    // 0x142ab9554: mov rax, r14
    rax = v5551;

    // 0x142ab955e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4462;

    // 0x142ab9564: sub rdx, r9
    rdx = v6207;

    // 0x142ab9567: sub rdx, r10
    rdx = v6244;

    // 0x142ab956a: sub rdx, r11
    rdx = v6252;

    // 0x142ab9577: lea rbx, [rdx + rcx]
    rbx = t130;

    // 0x142ab9586: sub rdx, rbx
    rdx = v6260;

    // 0x142ab9593: add r14, rdx
    r14 = t131;

    // 0x142ab959a: sub rdx, r14
    rdx = v6294;

    // 0x142ab959d: add rdx, rcx
    rdx = t132;

    // 0x142ab95aa: xor r8, rsi
    r8 = t133;

    // 0x142ab95ad: imul r8, rsi
    r8 = t134;

    // 0x142ab95b1: mov rcx, r8
    rcx = v6341;

    // 0x142ab95b4: shr rcx, 0x3c
    rcx = t135;

    // 0x142ab95b8: mov r15, r8
    r15 = v6341;

    // 0x142ab95bb: shr r15, 0x20
    r15 = t136;

    // 0x142ab95bf: shr r15, cl
    r15 = t137;

    // 0x142ab95c2: mov r12, qword ptr [rbp - 0x100]
    r12 = v3917;

    // 0x142ab95cc: xor r15, r8
    r15 = t138;

    // 0x142ab95cf: imul r15, rsi
    r15 = t139;

    // 0x142ab95d3: xor r15, qword ptr [rbp - 0xc8]
    r15 = t140;

    // 0x142ab95e5: mov rcx, r15
    rcx = v6390;

    // 0x142ab95e8: sub rcx, r9
    rcx = v6412;

    // 0x142ab95eb: sub rcx, r10
    rcx = v6414;

    // 0x142ab95ee: sub rcx, r11
    rcx = v6422;

    // 0x142ab95f1: sub rcx, rbx
    rcx = v6430;

    // 0x142ab95f4: sub rcx, r14
    rcx = v6438;

    // 0x142ab95f7: sub rcx, rdx
    rcx = v6446;

    // 0x142ab9604: add rsi, rcx
    rsi = t141;

    // 0x142ab9607: add r9, qword ptr [rbp - 0x148]
    r9 = v2792;

    // 0x142ab960e: add r9, r10
    r9 = v6472;

    // 0x142ab9611: add r9, r11
    r9 = v6480;

    // 0x142ab9614: add r9, rbx
    r9 = v6488;

    // 0x142ab9617: add r9, r14
    r9 = v6496;

    // 0x142ab961a: add r9, rdx
    r9 = v6504;

    // 0x142ab9635: add rax, rsi
    rax = v6522;

    // 0x142ab963f: mov rdx, qword ptr [rbp - 8]
    rdx = v5675;

    // 0x142ab9643: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3052;

    // 0x142ab9659: add rsi, rcx
    rsi = v6566;

    // 0x142ab965c: mov r9, qword ptr [rbp - 0x38]
    r9 = v2936;

    // 0x142ab9660: sub r9, rcx
    r9 = t142;

    // 0x142ab9671: add rcx, r9
    rcx = v6588;

    // 0x142ab9674: mov r14, rdi
    r14 = v6237;

    // 0x142ab9677: mov rax, rdi
    rax = v6237;

    // 0x142ab967e: or r14, r12
    r14 = v6372;

    // 0x142ab9681: mov rdx, r14
    rdx = v6625;

    // 0x142ab968b: mov r11, qword ptr [rbp - 0x30]
    r11 = v5905;

    // 0x142ab968f: or rdx, r11
    rdx = v6645;

    // 0x142ab9692: mov rdi, r13
    rdi = v6224;

    // 0x142ab969c: or rdx, r13
    rdx = v6224;

    // 0x142ab969f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6023;

    // 0x142ab96a3: or rdx, r15
    rdx = v6674;

    // 0x142ab96aa: add rcx, rsi
    rcx = v6578;

    // 0x142ab96b7: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x142ab96e5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2987;

    // 0x142ab96e9: imul r8, rsi
    r8 = t143;

    // 0x142ab96f7: imul r10, rsi
    r10 = t144;

    // 0x142ab96fb: mov r12, rbx
    r12 = v6699;

    // 0x142ab9701: mov rsi, r9
    rsi = v6725;

    // 0x142ab9708: mov r11, r12
    r11 = v6749;

    // 0x142ab970f: sub r11, rsi
    r11 = v6763;

    // 0x142ab971c: add r8, r13
    r8 = t145;

    // 0x142ab971f: add r8, r11
    r8 = t146;

    // 0x142ab9722: add r10, r11
    r10 = t147;

    // 0x142ab9725: mov r11, r15
    r11 = v6674;

    // 0x142ab972c: sub r10, r11
    r10 = v6802;

    // 0x142ab972f: sub r9, rsi
    r9 = v6725;

    // 0x142ab9732: sub r9, r11
    r9 = v6824;

    // 0x142ab9735: sub r8, r11
    r8 = v6794;

    // 0x142ab9753: add rsi, r13
    rsi = v6861;

    // 0x142ab9756: add rsi, r11
    rsi = v6812;

    // 0x142ab9763: add r10, r15
    r10 = t148;

    // 0x142ab9766: mov r11, r10
    r11 = v6898;

    // 0x142ab976d: sub r9, r11
    r9 = v6832;

    // 0x142ab9770: sub r10, r11
    r10 = v6898;

    // 0x142ab9773: sub r8, r11
    r8 = v6840;

    // 0x142ab9776: add rsi, r11
    rsi = v6908;

    // 0x142ab977d: sub r10, r9
    r10 = v6920;

    // 0x142ab9780: sub r8, r9
    r8 = v6928;

    // 0x142ab9783: add rsi, r9
    rsi = v6944;

    // 0x142ab978b: sub r8, r10
    r8 = v6956;

    // 0x142ab978e: add rsi, r10
    rsi = v6972;

    // 0x142ab9795: add rsi, r8
    rsi = v6992;

    // 0x142ab9798: mov rax, qword ptr [rbp - 0x70]
    rax = v4039;

    // 0x142ab979c: mov r9, qword ptr [rbp - 0x58]
    r9 = v3000;

    // 0x142ab97a0: sub r9, rax
    r9 = v7006;

    // 0x142ab97a7: add r9, rax
    r9 = v7004;

    // 0x142ab97ac: mov rax, qword ptr [rbp - 0xb0]
    rax = v4921;

    // 0x142ab97b3: or rax, qword ptr [rbp - 0xc0]
    rax = v4834;

    // 0x142ab97bd: mov rax, qword ptr [rbp - 0x90]
    rax = v5237;

    // 0x142ab97c4: or rax, qword ptr [rbp - 0xa0]
    rax = t149;

    // 0x142ab97cb: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x142ab97d2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6545;

    // 0x142ab97ed: setne al
    rax = t150;

    // 0x142ab9814: mov rax, qword ptr [rbp - 0x60]
    rax = v3039;

    // 0x142ab9818: imul rcx, rax
    rcx = t151;

    // 0x142ab9826: imul r9, rax
    r9 = t152;

    // 0x142ab9834: mov r11, qword ptr [rbp - 0x30]
    r11 = v5905;

    // 0x142ab9843: mov rax, r12
    rax = v6749;

    // 0x142ab9846: sub rax, rdx
    rax = v7185;

    // 0x142ab9849: add rcx, rax
    rcx = t153;

    // 0x142ab984c: mov r12, rcx
    r12 = v7195;

    // 0x142ab9856: add r9, rax
    r9 = t154;

    // 0x142ab9863: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2805;

    // 0x142ab987f: mov r15, qword ptr [rbp - 8]
    r15 = v5675;

    // 0x142ab988e: movsx r10, byte ptr [rbp - 0xd0]
    r10 = t155;

    // 0x142ab98a0: imul rdi, r10
    rdi = t156;

    // 0x142ab98a4: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4183;

    // 0x142ab98ab: sub rdi, rsi
    rdi = t157;

    // 0x142ab98ae: sub rdi, rdx
    rdi = v7277;

    // 0x142ab98bb: add rdi, r8
    rdi = t158;

    // 0x142ab98be: mov rbx, rdi
    rbx = v7295;

    // 0x142ab98d7: mov rcx, r8
    rcx = v7293;

    // 0x142ab98da: sub rcx, rax
    rcx = v7333;

    // 0x142ab98ea: imul r14, r10
    r14 = t159;

    // 0x142ab98ee: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2955;

    // 0x142ab98f5: add rdx, rcx
    rdx = v7343;

    // 0x142ab98f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v6023;

    // 0x142ab9907: sub r14, rax
    r14 = v7353;

    // 0x142ab990a: sub r14, rsi
    r14 = t160;

    // 0x142ab990d: sub r14, rdx
    r14 = v7392;

    // 0x142ab9910: add r14, r8
    r14 = t161;

    // 0x142ab9917: sub rdi, rbx
    rdi = v7295;

    // 0x142ab991a: sub rdi, rdx
    rdi = v7427;

    // 0x142ab9921: add rcx, qword ptr [rbp - 0xb8]
    rcx = v7343;

    // 0x142ab994f: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3078;

    // 0x142ab997d: add rsi, rax
    rsi = v7521;

    // 0x142ab999a: sub rax, rsi
    rax = v7521;

    // 0x142ab999d: add r15, rax
    r15 = v7565;

    // 0x142ab99ae: add rsi, rax
    rsi = v7565;

    // 0x142ab99bf: mov rax, r13
    rax = v7226;

    // 0x142ab99e4: lea rsi, [r12 + rax]
    rsi = t162;

    // 0x142ab99e8: mov rcx, r10
    rcx = v7367;

    // 0x142ab99f6: sub r9, rsi
    r9 = v7216;

    // 0x142ab9a04: mov rdi, r11
    rdi = v7168;

    // 0x142ab9a07: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6749;

    // 0x142ab9a0b: sub rdx, rbx
    rdx = v7678;

    // 0x142ab9a0e: lea r11, [r9 + rax]
    r11 = t163;

    // 0x142ab9a12: mov rsi, rax
    rsi = v7632;

    // 0x142ab9a18: mov r9, rax
    r9 = v7692;

    // 0x142ab9a33: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x142ab9a44: mov rax, rcx
    rax = v7636;

    // 0x142ab9a47: or r10, rcx
    r10 = v7740;

    // 0x142ab9a4a: mov rcx, r15
    rcx = v7573;

    // 0x142ab9a58: mov r8, rax
    r8 = v7747;

    // 0x142ab9a5b: mov rax, qword ptr [rbp - 0x110]
    rax = v2972;

    // 0x142ab9a62: add rax, r9
    rax = v7775;

    // 0x142ab9a76: add rcx, r14
    rcx = v7796;

    // 0x142ab9a84: sub r14, rcx
    r14 = v7492;

    // 0x142ab9a95: add rcx, r14
    rcx = v7840;

    // 0x142ab9aae: sub r13, r8
    r13 = v7719;

    // 0x142ab9acc: mov rax, qword ptr [rbp - 0x98]
    rax = v5557;

    // 0x142ab9ada: add r8, rax
    r8 = v7911;

    // 0x142ab9aea: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6224;

    // 0x142ab9afc: mov rax, qword ptr [rbp - 0x88]
    rax = v6200;

    // 0x142ab9b03: sub rax, r8
    rax = t164;

    // 0x142ab9b06: sub rax, rdx
    rax = v7962;

    // 0x142ab9b13: add rdi, rax
    rdi = t165;

    // 0x142ab9b22: sub rax, rdi
    rax = v7970;

    // 0x142ab9b2f: add rdi, rax
    rdi = t166;

    // 0x142ab9b32: mov r13, qword ptr [rbp - 0x68]
    r13 = v6276;

    // 0x142ab9b41: sub rax, rdi
    rax = v8003;

    // 0x142ab9b4e: add rdi, rax
    rdi = t167;

    // 0x142ab9b55: mov rdx, r11
    rdx = v7688;

    // 0x142ab9b63: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7408;

    // 0x142ab9b67: mov rax, rdi
    rax = v8084;

    // 0x142ab9b75: mov rax, qword ptr [rbp - 0xe0]
    rax = v3065;

    // 0x142ab9b98: mov r12, r10
    r12 = v8105;

    // 0x142ab9b9f: add r11, r10
    r11 = v8119;

    // 0x142ab9ba2: mov r9, r11
    r9 = v8123;

    // 0x142ab9ba5: mov rax, rcx
    rax = v7943;

    // 0x142ab9bb3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7587;

    // 0x142ab9bb7: mov r14, qword ptr [rbp - 0x90]
    r14 = v7758;

    // 0x142ab9bbe: sub rcx, r14
    rcx = v8150;

    // 0x142ab9bcd: mov rcx, qword ptr [rbp - 8]
    rcx = v7890;

    // 0x142ab9bd9: mov r9, qword ptr [rbp - 0x10]
    r9 = v7821;

    // 0x142ab9bdd: sub r9, qword ptr [rbp - 0xb8]
    r9 = v8205;

    // 0x142ab9bf2: add rcx, r9
    rcx = v8226;

    // 0x142ab9bfd: sub rsi, rdx
    rsi = v7690;

    // 0x142ab9c00: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7141;

    // 0x142ab9c07: sub rcx, qword ptr [rbp - 0xc0]
    rcx = v8261;

    // 0x142ab9c0e: sub rcx, qword ptr [rbp - 0xa0]
    rcx = v8269;

    // 0x142ab9c15: mov r9, qword ptr [rbp - 0x28]
    r9 = v6237;

    // 0x142ab9c21: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7435;

    // 0x142ab9c25: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8088;

    // 0x142ab9c2c: sub rcx, rdx
    rcx = v8302;

    // 0x142ab9c37: mov rax, rdi
    rax = v8084;

    // 0x142ab9c3a: sub rax, rdx
    rax = v8329;

    // 0x142ab9c3d: sub rax, rcx
    rax = v8331;

    // 0x142ab9c48: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7454;

    // 0x142ab9c4c: sub rdi, qword ptr [rbp - 0xd8]
    rdi = v8362;

    // 0x142ab9c53: sub rdi, rdx
    rdi = v8364;

    // 0x142ab9c56: sub rdi, rcx
    rdi = v8372;

    // 0x142ab9c59: sub rdi, rax
    rdi = v8380;

    // 0x142ab9c72: mov rax, qword ptr [rbp - 0xe0]
    rax = v3065;

    // 0x142ab9c84: sub r10, qword ptr [rbp - 0x98]
    r10 = v8119;

    // 0x142ab9c99: add rax, r10
    rax = v8432;

    // 0x142ab9cae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7544;

    // 0x142ab9cb2: add rdx, r14
    rdx = v8152;

    // 0x142ab9cb9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7525;

    // 0x142ab9cbd: sub rcx, rdx
    rcx = v8501;

    // 0x142ab9cc0: sub rcx, qword ptr [rbp - 0x80]
    rcx = v8503;

    // 0x142ab9cdb: add rcx, qword ptr [rbp - 0xb0]
    rcx = v7692;

    // 0x142ab9ce2: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v8540;

    // 0x142ab9ce9: sub rcx, qword ptr [rbp - 8]
    rcx = v8548;

    // 0x142ab9cf8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8048;

    // 0x142ab9d04: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8207;

    // 0x142ab9d08: sub rdx, qword ptr [rbp - 0x30]
    rdx = v8596;

    // 0x142ab9d1a: add rcx, rdx
    rcx = v8617;

    // 0x142ab9d31: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3653;

    // 0x142ab9d38: or r13b, al
    r13 = t168;

    // 0x142ab9d44: movzx eax, r13b
    rax = t169;

    // 0x142ab9d48: or eax, ecx
    rax = t169;

    // 0x142ab9d4a: and eax, r10d
    rax = t170;

    // 0x142ab9d4d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6625;

    // 0x142ab9d54: or rax, rdi
    rax = v8683;

    // 0x142ab9d61: imul r10, rax
    r10 = t171;

    // 0x142ab9d6f: add rax, r10
    rax = t172;

    // 0x142ab9d72: imul rax, qword ptr [rbp - 0x1d0]
    rax = t173;

    // 0x142ab9d7a: mov r13, qword ptr [rbp - 0x108]
    r13 = v2673;

    // 0x142ab9d88: mov rcx, qword ptr [rbp - 0x170]
    rcx = v7653;

    // 0x142ab9d8f: add rcx, rsi
    rcx = t174;

    // 0x142ab9d92: add rsi, qword ptr [rbp - 0x178]
    rsi = t175;

    // 0x142ab9d99: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7638;

    // 0x142ab9da0: sub rsi, rdx
    rsi = v8742;

    // 0x142ab9da3: mov rax, qword ptr [rbp - 0xc0]
    rax = v7170;

    // 0x142ab9daa: add rax, qword ptr [rbp - 0x130]
    rax = v6861;

    // 0x142ab9db1: add rax, rdx
    rax = v8750;

    // 0x142ab9db4: add rax, qword ptr [rbp - 0x150]
    rax = v8069;

    // 0x142ab9dbb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8287;

    // 0x142ab9dbf: sub rcx, rdx
    rcx = v8734;

    // 0x142ab9dc2: sub rsi, rdx
    rsi = v8752;

    // 0x142ab9dc5: add rax, rdx
    rax = v8786;

    // 0x142ab9dc8: mov r9, qword ptr [rbp - 0x68]
    r9 = v6276;

    // 0x142ab9dd0: sub rsi, rcx
    rsi = v8796;

    // 0x142ab9dd3: add rax, rcx
    rax = v8814;

    // 0x142ab9dd6: mov rdx, rax
    rdx = v8826;

    // 0x142ab9de7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3297;

    // 0x142ab9dee: mov rax, rdi
    rax = v8842;

    // 0x142ab9df1: xor rax, r14
    rax = t176;

    // 0x142ab9df4: imul rax, r14
    rax = t177;

    // 0x142ab9df8: mov rcx, rax
    rcx = v8853;

    // 0x142ab9dfb: shr rcx, 0x3c
    rcx = t178;

    // 0x142ab9dff: mov r10, rax
    r10 = v8853;

    // 0x142ab9e02: shr r10, 0x20
    r10 = t179;

    // 0x142ab9e06: shr r10, cl
    r10 = t180;

    // 0x142ab9e09: add rdx, rsi
    rdx = v8836;

    // 0x142ab9e13: xor r10, rax
    r10 = t181;

    // 0x142ab9e16: imul r10, r14
    r10 = t182;

    // 0x142ab9e24: xor rdi, r13
    rdi = t183;

    // 0x142ab9e27: imul rdi, r13
    rdi = t184;

    // 0x142ab9e2b: mov rcx, rdi
    rcx = v8921;

    // 0x142ab9e2e: shr rcx, 0x3c
    rcx = t185;

    // 0x142ab9e32: mov rdx, rdi
    rdx = v8921;

    // 0x142ab9e35: shr rdx, 0x20
    rdx = t186;

    // 0x142ab9e39: shr rdx, cl
    rdx = t187;

    // 0x142ab9e3c: xor rdx, rdi
    rdx = t188;

    // 0x142ab9e3f: imul rdx, r13
    rdx = t189;

    // 0x142ab9e43: xor rdx, r10
    rdx = t190;

    // 0x142ab9e50: xor rax, rdx
    rax = t191;

    // 0x142ab9e5d: imul rax, rcx
    rax = t192;

    // 0x142ab9e61: sub rax, qword ptr [rbp - 0x1a8]
    rax = v8979;

    // 0x142ab9e68: sub rax, qword ptr [rbp - 0x138]
    rax = t193;

    // 0x142ab9e6f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7369;

    // 0x142ab9e76: sub rax, rdx
    rax = v8991;

    // 0x142ab9e79: mov r13, qword ptr [rbp - 0x88]
    r13 = v8088;

    // 0x142ab9e80: sub rax, r13
    rax = v9001;

    // 0x142ab9e83: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8314;

    // 0x142ab9e87: sub rax, rsi
    rax = v9011;

    // 0x142ab9e8a: mov r10, qword ptr [rbp - 0x50]
    r10 = v8347;

    // 0x142ab9e8e: sub rax, r10
    rax = v9021;

    // 0x142ab9e91: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8396;

    // 0x142ab9e95: sub rax, rdi
    rax = v9031;

    // 0x142ab9ea2: add rcx, rax
    rcx = t194;

    // 0x142ab9ea5: mov rax, qword ptr [rbp - 0xf0]
    rax = v7252;

    // 0x142ab9eac: add rax, qword ptr [rbp - 0x1c0]
    rax = v4204;

    // 0x142ab9eb3: add rax, qword ptr [rbp - 0x1b0]
    rax = v9061;

    // 0x142ab9eba: add rax, rdx
    rax = v9069;

    // 0x142ab9ebd: add rax, r13
    rax = v9077;

    // 0x142ab9ec0: add rax, rsi
    rax = v9085;

    // 0x142ab9ec3: add rax, r10
    rax = v9093;

    // 0x142ab9ec6: add rax, rdi
    rax = v9101;

    // 0x142ab9ec9: mov r10, qword ptr [rbp - 0x100]
    r10 = v6372;

    // 0x142ab9ed4: add rax, rcx
    rax = v9109;

    // 0x142ab9ed7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x142ab9ef3: add r12, qword ptr [rbp - 0x160]
    r12 = v8417;

    // 0x142ab9efa: mov rax, qword ptr [rbp - 0x98]
    rax = v8135;

    // 0x142ab9f01: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8465;

    // 0x142ab9f08: add rax, rdx
    rax = v9160;

    // 0x142ab9f0b: add r12, rax
    r12 = v9162;

    // 0x142ab9f0e: sub r11, rax
    r11 = v8123;

    // 0x142ab9f11: mov rax, qword ptr [rbp - 0xe0]
    rax = v8446;

    // 0x142ab9f18: sub rax, rdx
    rax = v9186;

    // 0x142ab9f1b: mov rdx, r9
    rdx = v8812;

    // 0x142ab9f22: add r12, r11
    r12 = v9198;

    // 0x142ab9f25: sub rax, r11
    rax = v9188;

    // 0x142ab9f28: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6625;

    // 0x142ab9f33: add rax, r12
    rax = v9202;

    // 0x142ab9f4f: add rax, qword ptr [rbp - 0x140]
    rax = v3078;

    // 0x142ab9f56: add rax, qword ptr [rbp - 0x38]
    rax = v8482;

    // 0x142ab9f5a: mov r12, qword ptr [rbp - 0x80]
    r12 = v8173;

    // 0x142ab9f5e: mov r11, qword ptr [rbp - 0x40]
    r11 = v8519;

    // 0x142ab9f66: add rax, rcx
    rax = v9269;

    // 0x142ab9f69: mov r9, qword ptr [rbp - 0x48]
    r9 = v8154;

    // 0x142ab9f6d: sub r9, rcx
    r9 = v9279;

    // 0x142ab9f70: add r12, qword ptr [rbp - 0x90]
    r12 = v7758;

    // 0x142ab9f77: sub r15, r12
    r15 = v7573;

    // 0x142ab9f7a: sub r15, r11
    r15 = v9297;

    // 0x142ab9f81: add rax, r9
    rax = v9313;

    // 0x142ab9f84: sub r15, r9
    r15 = v9305;

    // 0x142ab9f8b: add r15, rax
    r15 = v9317;

    // 0x142ab9f95: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4039;

    // 0x142ab9fa7: add rcx, qword ptr [rbp - 0xb0]
    rcx = v7692;

    // 0x142ab9fae: add rbx, qword ptr [rbp - 0x130]
    rbx = v6861;

    // 0x142ab9fb5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7865;

    // 0x142ab9fbc: sub rcx, r9
    rcx = v9364;

    // 0x142ab9fbf: mov rax, qword ptr [rbp - 0x110]
    rax = v7777;

    // 0x142ab9fc6: sub rax, r9
    rax = v9390;

    // 0x142ab9fc9: add rbx, r9
    rbx = v9380;

    // 0x142ab9fcc: mov r9, qword ptr [rbp - 8]
    r9 = v8190;

    // 0x142ab9fd0: sub rcx, r9
    rcx = v9382;

    // 0x142ab9fd3: sub rax, r9
    rax = v9392;

    // 0x142ab9fd6: add rbx, r9
    rbx = v9408;

    // 0x142ab9fd9: mov r9, qword ptr [rbp - 0x168]
    r9 = v8564;

    // 0x142ab9fe0: sub rcx, r9
    rcx = v9410;

    // 0x142ab9fe3: sub rax, r9
    rax = v9418;

    // 0x142ab9fe6: add rbx, r9
    rbx = v9434;

    // 0x142ab9fed: sub rax, rcx
    rax = v9444;

    // 0x142ab9ff0: add rbx, rcx
    rbx = v9460;

    // 0x142ab9ff7: add rbx, rax
    rbx = v9480;

    // 0x142aba001: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6390;

    // 0x142aba008: sub rax, r8
    rax = t195;

    // 0x142aba00b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7945;

    // 0x142aba012: sub rax, r9
    rax = v9505;

    // 0x142aba015: mov r11, qword ptr [rbp - 0x188]
    r11 = v7988;

    // 0x142aba01c: sub rax, r11
    rax = v9515;

    // 0x142aba01f: mov r14, qword ptr [rbp - 0x180]
    r14 = v8023;

    // 0x142aba026: sub rax, r14
    rax = v9525;

    // 0x142aba029: mov r15, qword ptr [rbp - 0x18]
    r15 = v8581;

    // 0x142aba02d: sub rax, r15
    rax = v9535;

    // 0x142aba030: mov rcx, rax
    rcx = v9545;

    // 0x142aba03d: add rax, rcx
    rax = t196;

    // 0x142aba04b: add r8, r9
    r8 = v9569;

    // 0x142aba04e: add r8, r11
    r8 = v9577;

    // 0x142aba051: add r8, r14
    r8 = v9585;

    // 0x142aba054: add r8, r15
    r8 = v9593;

    // 0x142aba064: add rcx, rax
    rcx = v9611;

    // 0x142aba06e: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7475;

    // 0x142aba075: add rax, qword ptr [rbp - 0x1d8]
    rax = v3026;

    // 0x142aba07c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8627;

    // 0x142aba083: mov r9, qword ptr [rbp - 0x10]
    r9 = v8598;

    // 0x142aba087: sub r9, r8
    r9 = v9650;

    // 0x142aba094: add rcx, r9
    rcx = v9660;

    // 0x142aba09b: sub r9, rcx
    r9 = v9652;

    // 0x142aba09e: mov rdx, rcx
    rdx = v9670;

    // 0x142aba0ab: add r9, rcx
    r9 = v9684;

    // 0x142aba0b2: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7806;

    // 0x142aba0b9: add rcx, rax
    rcx = v9640;

    // 0x142aba0bc: add rcx, qword ptr [rbp - 0xb8]
    rcx = v9700;

    // 0x142aba0c3: add rcx, qword ptr [rbp - 0x30]
    rcx = v9708;

    // 0x142aba0c7: add rcx, r8
    rcx = v9716;

    // 0x142aba0ca: add rcx, rdx
    rcx = v9724;

    // 0x142aba0cd: add rcx, r9
    rcx = v9732;

    // 0x142aba0e4: mov r12, rsi
    r12 = v9131;

    // 0x142aba0ee: pop rbp
    rbp = v2057;

    // 0x14046dd2b: mov rsp, r12
    rsp = v9766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6996;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7020;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8715;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8882;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9123;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9224;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9337;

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
    rdx = v9484;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046dd3b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x1404202c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fece4f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fece60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ab8981: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab8990: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x71;
    *(uint8_t*)0x7fff001fecee = 0x4;
    *(uint8_t*)0x7fff001feced = 0xd9;
    *(uint8_t*)0x7fff001fecec = 0x52;
    *(uint8_t*)0x7fff001feceb = 0xb4;
    *(uint8_t*)0x7fff001fecea = 0x70;
    *(uint8_t*)0x7fff001fece9 = 0x28;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x142ab89c0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf656f527a8cf9007;

    // 0x142ab89c6: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x142ab89d5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf656f527a8cf9008;

    // 0x142ab8a26: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t281;
    *(uint8_t*)0x7fff001fedfe = t282;
    *(uint8_t*)0x7fff001fedfd = t283;
    *(uint8_t*)0x7fff001fedfc = t284;
    *(uint8_t*)0x7fff001fedfb = t285;
    *(uint8_t*)0x7fff001fedfa = t286;
    *(uint8_t*)0x7fff001fedf9 = t287;
    *(uint64_t*)0x7fff001fedf8 = v2936;

    // 0x142ab8a3d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v2955;

    // 0x142ab8a57: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t288;
    *(uint8_t*)0x7fff001fed26 = t289;
    *(uint8_t*)0x7fff001fed25 = t290;
    *(uint8_t*)0x7fff001fed24 = t291;
    *(uint8_t*)0x7fff001fed23 = t292;
    *(uint8_t*)0x7fff001fed22 = t293;
    *(uint8_t*)0x7fff001fed21 = t294;
    *(uint64_t*)0x7fff001fed20 = v2972;

    // 0x142ab8a63: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t295;
    *(uint8_t*)0x7fff001fede6 = t296;
    *(uint8_t*)0x7fff001fede5 = t297;
    *(uint8_t*)0x7fff001fede4 = t298;
    *(uint8_t*)0x7fff001fede3 = t299;
    *(uint8_t*)0x7fff001fede2 = t300;
    *(uint8_t*)0x7fff001fede1 = t301;
    *(uint64_t*)0x7fff001fede0 = v2987;

    // 0x142ab8a6c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3000;

    // 0x142ab8a78: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t302;
    *(uint8_t*)0x7fff001fec66 = t303;
    *(uint8_t*)0x7fff001fec65 = t304;
    *(uint8_t*)0x7fff001fec64 = t305;
    *(uint8_t*)0x7fff001fec63 = t306;
    *(uint8_t*)0x7fff001fec62 = t307;
    *(uint8_t*)0x7fff001fec61 = t308;
    *(uint64_t*)0x7fff001fec60 = v3013;

    // 0x142ab8a87: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v3026;

    // 0x142ab8a96: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t309;
    *(uint8_t*)0x7fff001fedd6 = t310;
    *(uint8_t*)0x7fff001fedd5 = t311;
    *(uint8_t*)0x7fff001fedd4 = t312;
    *(uint8_t*)0x7fff001fedd3 = t313;
    *(uint8_t*)0x7fff001fedd2 = t314;
    *(uint8_t*)0x7fff001fedd1 = t315;
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x142ab8aa2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v3052;

    // 0x142ab8aae: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3065;

    // 0x142ab8abd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3078;

    // 0x142ab8ace: mov byte ptr [rcx + rax], r14b
    *(uint8_t*)0x7fff001ff050 = 0x0;

    // 0x142ab8af6: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x142ab8b27: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x7f;
    *(uint8_t*)0x7fff001ff04c = 0xff;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x1f;
    *(uint8_t*)0x7fff001ff049 = 0xf1;
    *(uint64_t*)0x7fff001ff048 = v3176;

    // 0x142ab8b2b: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x142ab8b73: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3268;

    // 0x142ab8b7a: movzx r8d, sil
    *(bytes<0>*)<sym> = t323;
    *(bytes<0>*)<sym> = t324;

    // 0x142ab8bb0: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3341;

    // 0x142ab8c2f: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v3431;

    // 0x142ab8c7c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3584;

    // 0x142ab8c95: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3626;

    // 0x142ab8ca2: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3653;

    // 0x142ab8cd8: mov byte ptr [rcx + r12], r14b
    *(uint8_t*)0x7fff001ff040 = 0x0;

    // 0x142ab8d00: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t332;
    *(uint8_t*)0x7fff001fed66 = t333;
    *(uint8_t*)0x7fff001fed65 = t334;
    *(uint8_t*)0x7fff001fed64 = t335;
    *(uint8_t*)0x7fff001fed63 = t336;
    *(uint8_t*)0x7fff001fed62 = t337;
    *(uint8_t*)0x7fff001fed61 = t338;
    *(uint64_t*)0x7fff001fed60 = v3297;

    // 0x142ab8d29: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t339;
    *(uint8_t*)0x7fff001fed6e = t340;
    *(uint8_t*)0x7fff001fed6d = t341;
    *(uint8_t*)0x7fff001fed6c = t342;
    *(uint8_t*)0x7fff001fed6b = t343;
    *(uint8_t*)0x7fff001fed6a = t344;
    *(uint8_t*)0x7fff001fed69 = t345;
    *(uint64_t*)0x7fff001fed68 = v3730;

    // 0x142ab8d7e: cmp r14, rax
    *(bytes<0>*)<sym> = t346;

    // 0x142ab8d89: and ecx, edx
    *(bytes<0>*)<sym> = t347;

    // 0x142ab8d91: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t348;
    *(uint8_t*)0x7fff001fed36 = t349;
    *(uint8_t*)0x7fff001fed35 = t350;
    *(uint8_t*)0x7fff001fed34 = t351;
    *(uint8_t*)0x7fff001fed33 = t352;
    *(uint8_t*)0x7fff001fed32 = t353;
    *(uint8_t*)0x7fff001fed31 = t354;
    *(uint64_t*)0x7fff001fed30 = v3917;

    // 0x142ab8e03: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4039;

    // 0x142ab8e3b: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4039;

    // 0x142ab8e76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4165;

    // 0x142ab8e7d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xf6;
    *(uint8_t*)0x7fff001fecfe = 0x12;
    *(uint8_t*)0x7fff001fecfd = 0x84;
    *(uint8_t*)0x7fff001fecfc = 0x27;
    *(uint8_t*)0x7fff001fecfb = 0x55;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0xf7;
    *(uint64_t*)0x7fff001fecf8 = v4183;

    // 0x142ab8e91: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v4204;

    // 0x142ab8ea2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4204;

    // 0x142ab8ee8: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x142ab8f2d: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x10;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x1000;

    // 0x142ab8f61: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4419;

    // 0x142ab8f78: test r15, r15
    *(bytes<0>*)<sym> = v3522;

    // 0x142ab8f83: and r11d, r8d
    *(bytes<0>*)<sym> = t355;

    // 0x142ab8f86: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v4462;

    // 0x142ab8f9a: or r11d, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x142ab8fab: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x142ab8fd0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x142ab90ba: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4834;

    // 0x142ab9103: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4921;

    // 0x142ab91c7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t364;
    *(uint8_t*)0x7fff001fed96 = t365;
    *(uint8_t*)0x7fff001fed95 = t366;
    *(uint8_t*)0x7fff001fed94 = t367;
    *(uint8_t*)0x7fff001fed93 = t368;
    *(uint8_t*)0x7fff001fed92 = t369;
    *(uint8_t*)0x7fff001fed91 = t370;
    *(uint64_t*)0x7fff001fed90 = v5146;

    // 0x142ab91fd: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4553;

    // 0x142ab9218: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t371;
    *(uint8_t*)0x7fff001feda6 = t372;
    *(uint8_t*)0x7fff001feda5 = t373;
    *(uint8_t*)0x7fff001feda4 = t374;
    *(uint8_t*)0x7fff001feda3 = t375;
    *(uint8_t*)0x7fff001feda2 = t376;
    *(uint8_t*)0x7fff001feda1 = t377;
    *(uint64_t*)0x7fff001feda0 = v5237;

    // 0x142ab9227: and ecx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x142ab9229: or ecx, r9d
    *(bytes<0>*)<sym> = t379;

    // 0x142ab922c: or r11d, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x142ab9325: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5557;

    // 0x142ab9377: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xea7dec1bb0b3adba;

    // 0x142ab938e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5675;

    // 0x142ab9455: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5905;

    // 0x142ab9470: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5806;

    // 0x142ab94a6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3560f22a4277b2bf;

    // 0x142ab94b6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6023;

    // 0x142ab954a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t381;
    *(uint8_t*)0x7fff001fedae = t382;
    *(uint8_t*)0x7fff001fedad = t383;
    *(uint8_t*)0x7fff001fedac = t384;
    *(uint8_t*)0x7fff001fedab = t385;
    *(uint8_t*)0x7fff001fedaa = t386;
    *(uint8_t*)0x7fff001feda9 = t387;
    *(uint64_t*)0x7fff001feda8 = v6200;

    // 0x142ab9582: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6276;

    // 0x142ab95da: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t388;
    *(uint8_t*)0x7fff001fec7e = t389;
    *(uint8_t*)0x7fff001fec7d = t390;
    *(uint8_t*)0x7fff001fec7c = t391;
    *(uint8_t*)0x7fff001fec7b = t392;
    *(uint8_t*)0x7fff001fec7a = t393;
    *(uint8_t*)0x7fff001fec79 = t394;
    *(uint64_t*)0x7fff001fec78 = v6390;

    // 0x142ab962a: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6372;

    // 0x142ab9638: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1b;
    *(uint8_t*)0x7fff001fed6e = 0xcf;
    *(uint8_t*)0x7fff001fed6d = 0x11;
    *(uint8_t*)0x7fff001fed6c = 0x5c;
    *(uint8_t*)0x7fff001fed6b = 0x6b;
    *(uint8_t*)0x7fff001fed6a = 0xd;
    *(uint8_t*)0x7fff001fed69 = 0xf8;
    *(uint64_t*)0x7fff001fed68 = v6545;

    // 0x142ab967a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6237;

    // 0x142ab9684: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6625;

    // 0x142ab9695: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v6224;

    // 0x142ab970b: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v6749;

    // 0x142ab9742: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v6699;

    // 0x142ab974c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6861;

    // 0x142ab97d9: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xcf;
    *(uint8_t*)0x7fff001fee45 = 0x11;
    *(uint8_t*)0x7fff001fee44 = 0x5c;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v7057;

    // 0x142ab97dc: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v6687;

    // 0x142ab97e0: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6996;

    // 0x142ab97e4: mov qword ptr [rax + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7020;

    // 0x142ab97f2: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x142ab982d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7141;

    // 0x142ab983c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7170;

    // 0x142ab984f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t402;
    *(uint8_t*)0x7fff001fecbe = t403;
    *(uint8_t*)0x7fff001fecbd = t404;
    *(uint8_t*)0x7fff001fecbc = t405;
    *(uint8_t*)0x7fff001fecbb = t406;
    *(uint8_t*)0x7fff001fecba = t407;
    *(uint8_t*)0x7fff001fecb9 = t408;
    *(uint64_t*)0x7fff001fecb8 = v7195;

    // 0x142ab9887: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7252;

    // 0x142ab98c9: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7305;

    // 0x142ab98d0: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7309;

    // 0x142ab9900: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7369;

    // 0x142ab9913: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t409;
    *(uint8_t*)0x7fff001fede6 = t410;
    *(uint8_t*)0x7fff001fede5 = t411;
    *(uint8_t*)0x7fff001fede4 = t412;
    *(uint8_t*)0x7fff001fede3 = t413;
    *(uint8_t*)0x7fff001fede2 = t414;
    *(uint8_t*)0x7fff001fede1 = t415;
    *(uint64_t*)0x7fff001fede0 = v7408;

    // 0x142ab991d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v7435;

    // 0x142ab9928: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7454;

    // 0x142ab993a: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7475;

    // 0x142ab995a: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7498;

    // 0x142ab9980: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7525;

    // 0x142ab9988: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7544;

    // 0x142ab99b1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7587;

    // 0x142ab99ef: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7638;

    // 0x142ab99f9: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t423;
    *(uint8_t*)0x7fff001fecc6 = t424;
    *(uint8_t*)0x7fff001fecc5 = t425;
    *(uint8_t*)0x7fff001fecc4 = t426;
    *(uint8_t*)0x7fff001fecc3 = t427;
    *(uint8_t*)0x7fff001fecc2 = t428;
    *(uint8_t*)0x7fff001fecc1 = t429;
    *(uint64_t*)0x7fff001fecc0 = v7653;

    // 0x142ab9a1b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7692;

    // 0x142ab9a51: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7758;

    // 0x142ab9a65: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t430;
    *(uint8_t*)0x7fff001fed26 = t431;
    *(uint8_t*)0x7fff001fed25 = t432;
    *(uint8_t*)0x7fff001fed24 = t433;
    *(uint8_t*)0x7fff001fed23 = t434;
    *(uint8_t*)0x7fff001fed22 = t435;
    *(uint8_t*)0x7fff001fed21 = t436;
    *(uint64_t*)0x7fff001fed20 = v7777;

    // 0x142ab9a7d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7806;

    // 0x142ab9a87: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7821;

    // 0x142ab9a9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7850;

    // 0x142ab9aa7: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7865;

    // 0x142ab9abe: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7890;

    // 0x142ab9af5: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7945;

    // 0x142ab9b1b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7988;

    // 0x142ab9b3a: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8023;

    // 0x142ab9b51: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v8048;

    // 0x142ab9b5c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8069;

    // 0x142ab9b6e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8088;

    // 0x142ab9bac: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8135;

    // 0x142ab9bc1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8154;

    // 0x142ab9bc9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8173;

    // 0x142ab9bd5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8190;

    // 0x142ab9be4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8207;

    // 0x142ab9bf9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8236;

    // 0x142ab9c1d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8287;

    // 0x142ab9c33: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8314;

    // 0x142ab9c44: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8347;

    // 0x142ab9c60: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8396;

    // 0x142ab9c7d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8417;

    // 0x142ab9c9c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8446;

    // 0x142ab9ca7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8465;

    // 0x142ab9cb5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8482;

    // 0x142ab9cc8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8519;

    // 0x142ab9cf1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8564;

    // 0x142ab9d00: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8581;

    // 0x142ab9d0c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8598;

    // 0x142ab9d21: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8627;

    // 0x142ab9d44: movzx eax, r13b
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x142ab9d4a: and eax, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x142ab9d81: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v8715;

    // 0x142ab9e0c: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8882;

    // 0x142ab9ede: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v9123;

    // 0x142ab9f36: mov qword ptr [rsi + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9224;

    // 0x142ab9f8e: mov qword ptr [rsi + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9337;

    // 0x142ab9ffa: mov qword ptr [rsi + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9484;

    // 0x142aba067: mov qword ptr [rsi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x87;
    *(uint8_t*)0x7fff001fefde = 0xd1;
    *(uint8_t*)0x7fff001fefdd = 0x8a;
    *(uint8_t*)0x7fff001fefdc = 0x3c;
    *(uint8_t*)0x7fff001fefdb = 0xca;
    *(uint8_t*)0x7fff001fefda = 0xa4;
    *(uint8_t*)0x7fff001fefd9 = 0x7a;
    *(uint64_t*)0x7fff001fefd8 = v9619;

    // 0x14046dd2e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14046dd33;

    // 0x14046dd3b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14046dd3f;

    // 0x1450: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = 0x80;
```
