# Devirtualized pseudocode — chain driver_140493fa0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140493fa0` |
| seed | `0x639a6121d9101659` |
| insns_emulated | `4000` |
| expected_insns | `1220` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe55239fff42cfb04` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6700 |
| stmts after lifting | 7880 |
| constant-only writes before fold | 6829 |
| constant-only writes after fold  | 6829 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6178 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xaa1e0a58b1dff52a
   rcx = 0xcad4c8937b46ffe2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe55239fff42cfb06
```

## CSE common sub-expressions

```
    t1 = (v3169 & v3167)
    t2 = (v3171 + v3171)
    t3 = (v3165 + v3167)
    t4 = (v3186 - v3178)
    t5 = (v3232 & v3217)
    t6 = (v3188 & v3217)
    t7 = (v3248 >> 0x27)
    t8 = (v3219 >> 0x26)
    t9 = zext<?>(v3264)
   t10 = zext<?>(v3267)
   t11 = (v3190 & v3217)
   t12 = concat(0x0, (((~(v3291) & ~(v3295)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3299)
   t14 = zext<?>(v3514)
   t15 = zext<?>(v3517)
   t16 = zext<?>(v3526)
   t17 = zext<?>(v3535)
   t18 = (v3536 << 0x27)
   t19 = (v3544 | v3275)
   t20 = (v3602 & v3598)
   t21 = (v3604 + v3604)
   t22 = (v3598 + v3600)
   t23 = (v3619 - v3611)
   t24 = (v3627 & v3637)
   t25 = (v3629 & v3637)
   t26 = zext<?>(v3659)
   t27 = concat(0x0, (((~(v3676) & ~(v3680)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3684)
   t29 = zext<?>(v3700)
   t30 = zext<?>(v3709)
   t31 = zext<?>(v3718)
   t32 = (v3719 << 0x27)
   t33 = (v3727 | v3646)
   t34 = (v5535 ^ v5533)
   t35 = (v5537 * v5533)
   t36 = (v5548 >> 0x3c)
   t37 = (v5557 >> 0x20)
   t38 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t39 = (v5566 ^ v5544)
   t40 = (v5581 * v5533)
   t41 = (v5594 ^ v5592)
   t42 = (v5596 * v5592)
   t43 = (v5607 >> 0x3c)
   t44 = (v5616 >> 0x20)
   t45 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t46 = (v5625 ^ v5603)
   t47 = (v5632 * v5592)
   t48 = (v5588 ^ v5639)
   t49 = (v5650 ^ v5643)
   t50 = (v5674 ^ v5672)
   t51 = (v5687 * v5672)
   t52 = (v5698 >> 0x3c)
   t53 = (v5707 >> 0x20)
   t54 = (v5709 >> (zext<64>(extract<7:0>(v5700)) & 0x3f))
   t55 = (v5716 ^ v5694)
   t56 = (v5723 * v5672)
   t57 = (v5730 ^ v5639)
   t58 = (v5743 ^ v5741)
   t59 = (v5745 * v5741)
   t60 = (v5756 >> 0x3c)
   t61 = (v5765 >> 0x20)
   t62 = (v5767 >> (zext<64>(extract<7:0>(v5758)) & 0x3f))
   t63 = (v5781 ^ v5734)
   t64 = (v5774 ^ v5752)
   t65 = (v5803 * v5741)
   t66 = (v5810 ^ v5639)
   t67 = (v5821 ^ v5814)
   t68 = (v5959 | v5659)
   t69 = (v5961 | v5830)
   t70 = concat(0x0, ((v5980 == 0) ? 0x1 : 0x0))
   t71 = (v6731 - v6733)
   t72 = (v6861 * v6729)
   t73 = (v6892 >> 0x16)
   t74 = (v6863 - v6749)
   t75 = (v6894 - v6749)
   t76 = (v6901 - v6869)
   t77 = (v6909 - v6869)
   t78 = (v6735 - v6975)
   t79 = (v7065 - v7072)
   t80 = (v7082 + v7074)
   t81 = (v7104 * v7106)
   t82 = (v7114 * v7112)
   t83 = (v7120 * v7106)
   t84 = (v7127 - v7133)
   t85 = (v7182 + v7116)
   t86 = (v7108 + v7133)
   t87 = (v7191 - v7133)
   t88 = (v7231 + v7223)
   t89 = (v7369 | v5783)
   t90 = (v7371 | v5652)
   t91 = concat(0x929613, ((v7390 == 1) ? 0x1 : 0x0))
   t92 = concat(0x929613, (((v7390 == 1) ? 0x1 : 0x0) | 0x1))
   t93 = zext<?>(v7404)
   t94 = zext<?>(v7407)
   t95 = (v7422 * v7415)
   t96 = (v7428 + v7424)
   t97 = (v7430 * v2794)
   t98 = zext<?>(v7446)
   t99 = zext<?>(v7449)
  t100 = (v7457 >> 0x1e)
  t101 = zext<?>(v7468)
  t102 = zext<?>(v7471)
  t103 = zext<?>(v7479)
  t104 = zext<?>(v7482)
  t105 = concat(0x0, ((v7503 == 0) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7524)
  t108 = zext<?>(v7533)
  t109 = zext<?>(v7538)
  t110 = zext<?>(v7546)
  t111 = zext<?>(v7555)
  t112 = zext<?>(v7564)
  t113 = (v7556 << 0x1e)
  t114 = zext<?>(v7579)
  t115 = (v7580 | v7572)
  t116 = concat(extract<63:8>(v7572), ((v7596 == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v7525), ((v7609 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((v7503 == 0) ? 0x1 : 0x0) & ((v7609 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((v7503 == 0) ? 0x1 : 0x0) & ((v7609 == 1) ? 0x1 : 0x0)) | ((v7596 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v7627)
  t121 = zext<?>(v7636)
  t122 = concat(extract<63:8>(v7637), ((v7650 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0) & ((v7650 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x7fff001fee, (((~(v7663) & ~(v7667)) == 1) ? 0x1 : 0x0))
  t125 = concat(0x7fff001fee, ((((~(v7663) & ~(v7667)) == 1) ? 0x1 : 0x0) | ((((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0) & ((v7650 == 1) ? 0x1 : 0x0))))
  t126 = (v7767 & v7587)
  t127 = concat(0x0, (((((v7503 == 0) ? 0x1 : 0x0) & ((v7609 == 1) ? 0x1 : 0x0)) | ((v7596 == 1) ? 0x1 : 0x0)) - ((((~(v7663) & ~(v7667)) == 1) ? 0x1 : 0x0) | ((((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0) & ((v7650 == 1) ? 0x1 : 0x0)))))
  t128 = zext<?>(v7785)
  t129 = (v7786 << 0x3c)
  t130 = (v7769 | v7788)
  t131 = (v7802 - v7795)
  t132 = (v7812 + v7795)
  t133 = (v7947 * v3734)
  t134 = (v8058 - v8065)
  t135 = (v8075 + v8067)
  t136 = -(v8112)
  t137 = (v8154 * v8156)
  t138 = (v8168 * v8166)
  t139 = (v8170 + v8158)
  t140 = (v8162 * v8152)
  t141 = (v8186 * v8156)
  t142 = (v8188 * v8166)
  t143 = (v8190 + v8182)
  t144 = (v8194 + v8182)
  t145 = (v8266 - v8259)
  t146 = (v8276 + v8268)
  t147 = (v8292 + v8286)
  t148 = (v8321 - v8328)
  t149 = (v8338 + v8330)
  t150 = (v8362 * v8328)
  t151 = (v8438 * v8328)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3165)
  t237 = extract<55:48>(v3165)
  t238 = extract<47:40>(v3165)
  t239 = extract<39:32>(v3165)
  t240 = extract<31:24>(v3165)
  t241 = extract<23:16>(v3165)
  t242 = extract<15:8>(v3165)
  t243 = extract<31:0>(v3257)
  t244 = (v3264 & 0x1680020)
  t245 = (v3275 - v3241)
  t246 = (extract<31:0>(v3297) | v3267)
  t247 = (v3241 - v3167)
  t248 = extract<63:56>(v3339)
  t249 = extract<55:48>(v3339)
  t250 = extract<47:40>(v3339)
  t251 = extract<39:32>(v3339)
  t252 = extract<31:24>(v3339)
  t253 = extract<23:16>(v3339)
  t254 = extract<15:8>(v3339)
  t255 = extract<63:56>(v3352)
  t256 = extract<55:48>(v3352)
  t257 = extract<47:40>(v3352)
  t258 = extract<39:32>(v3352)
  t259 = extract<31:24>(v3352)
  t260 = extract<23:16>(v3352)
  t261 = extract<15:8>(v3352)
  t262 = extract<63:56>(v3378)
  t263 = extract<55:48>(v3378)
  t264 = extract<47:40>(v3378)
  t265 = extract<39:32>(v3378)
  t266 = extract<31:24>(v3378)
  t267 = extract<23:16>(v3378)
  t268 = extract<15:8>(v3378)
  t269 = extract<63:56>(v3404)
  t270 = extract<55:48>(v3404)
  t271 = extract<47:40>(v3404)
  t272 = extract<39:32>(v3404)
  t273 = extract<31:24>(v3404)
  t274 = extract<23:16>(v3404)
  t275 = extract<15:8>(v3404)
  t276 = extract<63:56>(v3417)
  t277 = extract<55:48>(v3417)
  t278 = extract<47:40>(v3417)
  t279 = extract<39:32>(v3417)
  t280 = extract<31:24>(v3417)
  t281 = extract<23:16>(v3417)
  t282 = extract<15:8>(v3417)
  t283 = extract<63:56>(v3430)
  t284 = extract<55:48>(v3430)
  t285 = extract<47:40>(v3430)
  t286 = extract<39:32>(v3430)
  t287 = extract<31:24>(v3430)
  t288 = extract<23:16>(v3430)
  t289 = extract<15:8>(v3430)
  t290 = extract<63:56>(v3443)
  t291 = extract<55:48>(v3443)
  t292 = extract<47:40>(v3443)
  t293 = extract<39:32>(v3443)
  t294 = extract<31:24>(v3443)
  t295 = extract<23:16>(v3443)
  t296 = extract<15:8>(v3443)
  t297 = extract<63:56>(v3456)
  t298 = extract<55:48>(v3456)
  t299 = extract<47:40>(v3456)
  t300 = extract<39:32>(v3456)
  t301 = extract<31:24>(v3456)
  t302 = extract<23:16>(v3456)
  t303 = extract<15:8>(v3456)
  t304 = extract<63:56>(v3469)
  t305 = extract<55:48>(v3469)
  t306 = extract<47:40>(v3469)
  t307 = extract<39:32>(v3469)
  t308 = extract<31:24>(v3469)
  t309 = extract<23:16>(v3469)
  t310 = extract<15:8>(v3469)
  t311 = extract<63:56>(v3482)
  t312 = extract<55:48>(v3482)
  t313 = extract<47:40>(v3482)
  t314 = extract<39:32>(v3482)
  t315 = extract<31:24>(v3482)
  t316 = extract<23:16>(v3482)
  t317 = extract<15:8>(v3482)
  t318 = extract<31:0>(v3250)
  t319 = (v3514 + zext<?>(v3309))
  t320 = (v3517 - v3299)
  t321 = (v3526 + 0xb40010)
  t322 = extract<63:56>(v3551)
  t323 = extract<55:48>(v3551)
  t324 = extract<47:40>(v3551)
  t325 = extract<39:32>(v3551)
  t326 = extract<31:24>(v3551)
  t327 = extract<23:16>(v3551)
  t328 = extract<15:8>(v3551)
  t329 = (extract<31:0>(v3257) & 0x18c51ec)
  t330 = (v3646 - v3639)
  t331 = (extract<31:0>(v3682) | v3659)
  t332 = (v3639 - v3234)
  t333 = (extract<31:0>(v3250) + zext<?>(v3694))
  t334 = (v3700 - v3684)
  t335 = (v3709 + 0xc628f6)
  t336 = extract<63:56>(v3734)
  t337 = extract<55:48>(v3734)
  t338 = extract<47:40>(v3734)
  t339 = extract<39:32>(v3734)
  t340 = extract<31:24>(v3734)
  t341 = extract<23:16>(v3734)
  t342 = extract<15:8>(v3734)
  t343 = extract<63:56>(v5441)
  t344 = extract<55:48>(v5441)
  t345 = extract<47:40>(v5441)
  t346 = extract<39:32>(v5441)
  t347 = extract<31:24>(v5441)
  t348 = extract<23:16>(v5441)
  t349 = extract<15:8>(v5441)
  t350 = extract<63:56>(v5652)
  t351 = extract<55:48>(v5652)
  t352 = extract<47:40>(v5652)
  t353 = extract<39:32>(v5652)
  t354 = extract<31:24>(v5652)
  t355 = extract<23:16>(v5652)
  t356 = extract<15:8>(v5652)
  t357 = extract<63:56>(v5437)
  t358 = extract<55:48>(v5437)
  t359 = extract<47:40>(v5437)
  t360 = extract<39:32>(v5437)
  t361 = extract<31:24>(v5437)
  t362 = extract<23:16>(v5437)
  t363 = extract<15:8>(v5437)
  t364 = extract<63:56>(v5783)
  t365 = extract<55:48>(v5783)
  t366 = extract<47:40>(v5783)
  t367 = extract<39:32>(v5783)
  t368 = extract<31:24>(v5783)
  t369 = extract<23:16>(v5783)
  t370 = extract<15:8>(v5783)
  t371 = extract<63:56>(v5823)
  t372 = extract<55:48>(v5823)
  t373 = extract<47:40>(v5823)
  t374 = extract<39:32>(v5823)
  t375 = extract<31:24>(v5823)
  t376 = extract<23:16>(v5823)
  t377 = extract<15:8>(v5823)
  t378 = extract<63:56>(v7341)
  t379 = extract<55:48>(v7341)
  t380 = extract<47:40>(v7341)
  t381 = extract<39:32>(v7341)
  t382 = extract<31:24>(v7341)
  t383 = extract<23:16>(v7341)
  t384 = extract<15:8>(v7341)
  t385 = (((v7390 == 1) ? 0x1 : 0x0) | 0x1)
  t386 = zext<?>(v7403)
  t387 = (v7404 & 0x1)
  t388 = extract<31:0>(v7444)
  t389 = (v7446 & 0x3fffffff)
  t390 = extract<31:0>(v7459)
  t391 = (v7468 | 0x3ffff)
  t392 = extract<31:0>((0xffffffffffffffff + v7444))
  t393 = (v7479 & 0x3fffffff)
  t394 = (v7482 - 0x3fffffff)
  t395 = (v7449 - v7482)
  t396 = (extract<31:0>(v7459) + extract<31:0>(v7505))
  t397 = extract<31:0>((v7525 + v7466))
  t398 = (v7533 & 0x3fffffff)
  t399 = (v7533 - v7471)
  t400 = (v7546 - extract<31:0>(v7522))
  t401 = (0x3fffffff & v7555)
  t402 = (extract<31:0>(v7444) & 0x3fffffff)
  t403 = (v7538 - 0x3ffff)
  t404 = (v7524 & 0x3fffffff)
  t405 = (v7471 + extract<31:0>(v7522))
  t406 = -(v7627)
  t407 = (v7636 & 0x3ffc0001)
  t408 = (v7564 - v7538)
  t409 = extract<63:56>(v7710)
  t410 = extract<55:48>(v7710)
  t411 = extract<47:40>(v7710)
  t412 = extract<39:32>(v7710)
  t413 = extract<31:24>(v7710)
  t414 = extract<23:16>(v7710)
  t415 = extract<15:8>(v7710)
  t416 = extract<63:56>(v7096)
  t417 = extract<55:48>(v7096)
  t418 = extract<47:40>(v7096)
  t419 = extract<39:32>(v7096)
  t420 = extract<31:24>(v7096)
  t421 = extract<23:16>(v7096)
  t422 = extract<15:8>(v7096)
  t423 = extract<63:56>(v7247)
  t424 = extract<55:48>(v7247)
  t425 = extract<47:40>(v7247)
  t426 = extract<39:32>(v7247)
  t427 = extract<31:24>(v7247)
  t428 = extract<23:16>(v7247)
  t429 = extract<15:8>(v7247)
  t430 = extract<63:56>(v7438)
  t431 = extract<55:48>(v7438)
  t432 = extract<47:40>(v7438)
  t433 = extract<39:32>(v7438)
  t434 = extract<31:24>(v7438)
  t435 = extract<23:16>(v7438)
  t436 = extract<15:8>(v7438)
  t437 = (((((v7503 == 0) ? 0x1 : 0x0) & ((v7609 == 1) ? 0x1 : 0x0)) | ((v7596 == 1) ? 0x1 : 0x0)) - ((((~(v7663) & ~(v7667)) == 1) ? 0x1 : 0x0) | ((((~(v7516) & ~(v7520)) == 1) ? 0x1 : 0x0) & ((v7650 == 1) ? 0x1 : 0x0))))
  t438 = zext<?>(v7784)
  t439 = extract<63:56>(v7816)
  t440 = extract<55:48>(v7816)
  t441 = extract<47:40>(v7816)
  t442 = extract<39:32>(v7816)
  t443 = extract<31:24>(v7816)
  t444 = extract<23:16>(v7816)
  t445 = extract<15:8>(v7816)
  t446 = extract<63:56>(v8091)
  t447 = extract<55:48>(v8091)
  t448 = extract<47:40>(v8091)
  t449 = extract<39:32>(v8091)
  t450 = extract<31:24>(v8091)
  t451 = extract<23:16>(v8091)
  t452 = extract<15:8>(v8091)
  t453 = extract<63:56>(v8126)
  t454 = extract<55:48>(v8126)
  t455 = extract<47:40>(v8126)
  t456 = extract<39:32>(v8126)
  t457 = extract<31:24>(v8126)
  t458 = extract<23:16>(v8126)
  t459 = extract<15:8>(v8126)
  t460 = extract<63:56>(v8238)
  t461 = extract<55:48>(v8238)
  t462 = extract<47:40>(v8238)
  t463 = extract<39:32>(v8238)
  t464 = extract<31:24>(v8238)
  t465 = extract<23:16>(v8238)
  t466 = extract<15:8>(v8238)
  t467 = extract<63:56>(v8300)
  t468 = extract<55:48>(v8300)
  t469 = extract<47:40>(v8300)
  t470 = extract<39:32>(v8300)
  t471 = extract<31:24>(v8300)
  t472 = extract<23:16>(v8300)
  t473 = extract<15:8>(v8300)
  t474 = extract<63:56>(v8476)
  t475 = extract<55:48>(v8476)
  t476 = extract<47:40>(v8476)
  t477 = extract<39:32>(v8476)
  t478 = extract<31:24>(v8476)
  t479 = extract<23:16>(v8476)
  t480 = extract<15:8>(v8476)
  t481 = extract<63:56>(v9107)
  t482 = extract<55:48>(v9107)
  t483 = extract<47:40>(v9107)
  t484 = extract<39:32>(v9107)
  t485 = extract<31:24>(v9107)
  t486 = extract<23:16>(v9107)
  t487 = extract<15:8>(v9107)
  t488 = extract<63:56>(v9139)
  t489 = extract<55:48>(v9139)
  t490 = extract<47:40>(v9139)
  t491 = extract<39:32>(v9139)
  t492 = extract<31:24>(v9139)
  t493 = extract<23:16>(v9139)
  t494 = extract<15:8>(v9139)
  t495 = extract<63:56>(v9137)
  t496 = extract<55:48>(v9137)
  t497 = extract<47:40>(v9137)
  t498 = extract<39:32>(v9137)
  t499 = extract<31:24>(v9137)
  t500 = extract<23:16>(v9137)
  t501 = extract<15:8>(v9137)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d465c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1a225: mov rbp, rsp
    rbp = v2770;

    // 0x140a1a22f: mov rbx, r12
    rbx = v2673;

    // 0x140a1a232: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a1a23a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a1a246: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140a1a260: mov rsi, rcx
    rsi = v2822;

    // 0x140a1a2b6: mov r9, rsi
    r9 = v2932;

    // 0x140a1a2f3: mov rsi, r9
    rsi = v3000;

    // 0x140a1a2f6: mov r10, r9
    r10 = v3000;

    // 0x140a1a303: sub rax, rcx
    rax = v3025;

    // 0x140a1a30e: mov r9, rdx
    r9 = v2794;

    // 0x140a1a31b: add rdi, rcx
    rdi = v3060;

    // 0x140a1a31e: add rdi, rax
    rdi = v3068;

    // 0x140a1a371: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a1a383: mov rax, rcx
    rax = v3165;

    // 0x140a1a386: and rax, r12
    rax = t1;

    // 0x140a1a389: add rax, rax
    rax = t2;

    // 0x140a1a38c: lea r15, [rcx + r12]
    r15 = t3;

    // 0x140a1a390: mov rdx, r15
    rdx = v3186;

    // 0x140a1a393: sub r15, rax
    r15 = t4;

    // 0x140a1a3ac: mov rsi, rcx
    rsi = v3165;

    // 0x140a1a3b3: mov r14, rcx
    r14 = v3165;

    // 0x140a1a3b6: and r14, rax
    r14 = t5;

    // 0x140a1a3b9: and rdx, rax
    rdx = t6;

    // 0x140a1a3bc: mov r8, rcx
    r8 = v3165;

    // 0x140a1a3bf: shr r8, 0x27
    r8 = t7;

    // 0x140a1a3c3: shr rsi, 0x26
    rsi = t8;

    // 0x140a1a3c7: mov ecx, esi
    rcx = t9;

    // 0x140a1a3c9: and ecx, 0x1680020
    rcx = t10;

    // 0x140a1a3cf: and r15, rax
    r15 = t11;

    // 0x140a1a3d7: seta al
    rax = t12;

    // 0x140a1a3da: or eax, ecx
    rax = t13;

    // 0x140a1a3e6: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x140a1a3f0: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x140a1a3fb: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x140a1a411: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x140a1a41c: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x140a1a427: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x140a1a435: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x140a1a443: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x140a1a451: mov rcx, qword ptr [rbx + 0x120]
    rcx = v2057;

    // 0x140a1a45f: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x140a1a46d: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x140a1a47b: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x140a1a49d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2796;

    // 0x140a1a4a5: mov ecx, r8d
    rcx = t14;

    // 0x140a1a4a8: adc ecx, 0
    rcx = t15;

    // 0x140a1a4ab: sub ecx, eax
    rcx = t16;

    // 0x140a1a4ad: add ecx, 0xb40010
    rcx = t17;

    // 0x140a1a4b3: shl rcx, 0x27
    rcx = t18;

    // 0x140a1a4b7: or rcx, r15
    rcx = t19;

    // 0x140a1a4be: mov r15, rdx
    r15 = v3499;

    // 0x140a1a4e8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3165;

    // 0x140a1a4ec: mov rax, rcx
    rax = v3600;

    // 0x140a1a4ef: and rax, r10
    rax = t20;

    // 0x140a1a4f2: add rax, rax
    rax = t21;

    // 0x140a1a4f5: add r10, rcx
    r10 = t22;

    // 0x140a1a4f8: mov rcx, r10
    rcx = v3619;

    // 0x140a1a4fb: sub r10, rax
    r10 = t23;

    // 0x140a1a508: and rcx, rax
    rcx = t24;

    // 0x140a1a50b: and r10, rax
    r10 = t25;

    // 0x140a1a50e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3101;

    // 0x140a1a516: and esi, 0x18c51ec
    rsi = t26;

    // 0x140a1a521: seta al
    rax = t27;

    // 0x140a1a524: or eax, esi
    rax = t28;

    // 0x140a1a529: adc r8d, 0
    r8 = t29;

    // 0x140a1a52d: sub r8d, eax
    r8 = t30;

    // 0x140a1a530: add r8d, 0xc628f6
    r8 = t31;

    // 0x140a1a537: shl r8, 0x27
    r8 = t32;

    // 0x140a1a53b: or r8, r10
    r8 = t33;

    // 0x140a1a556: mov rax, qword ptr [rbp - 0x20]
    rax = v2844;

    // 0x140a1a57f: add rax, rdx
    rax = v3802;

    // 0x140a1a582: imul rax, qword ptr [rbp - 0x10]
    rax = v3814;

    // 0x140a1a5be: mov rax, qword ptr [rbp - 0x18]
    rax = v2932;

    // 0x140a1a5c6: add rdx, rsi
    rdx = v3886;

    // 0x140a1a5c9: sub rcx, rsi
    rcx = v3878;

    // 0x140a1a5d9: mov r8, rbx
    r8 = v3501;

    // 0x140a1a5e3: sub r8, rdi
    r8 = v3920;

    // 0x140a1a5ea: mov rax, r12
    rax = v3365;

    // 0x140a1a5ed: sub rax, rdi
    rax = v3945;

    // 0x140a1a5f0: sub rax, r8
    rax = v3947;

    // 0x140a1a5f3: add r8, rdi
    r8 = v3497;

    // 0x140a1a604: mov rdi, rbx
    rdi = v3501;

    // 0x140a1a607: xor rdi, rsi
    rdi = v3975;

    // 0x140a1a60e: mov rcx, rdi
    rcx = v3986;

    // 0x140a1a615: mov r10, rdi
    r10 = v3986;

    // 0x140a1a61f: add rax, r8
    rax = v3963;

    // 0x140a1a633: mov rdi, rbx
    rdi = v3501;

    // 0x140a1a636: mov r14, rbx
    r14 = v3501;

    // 0x140a1a639: xor rdi, rsi
    rdi = v4034;

    // 0x140a1a640: mov rcx, rdi
    rcx = v4047;

    // 0x140a1a647: mov rbx, rdi
    rbx = v4047;

    // 0x140a1a6a9: mov rdi, r14
    rdi = v4038;

    // 0x140a1a6ac: xor rdi, rsi
    rdi = v4156;

    // 0x140a1a6b3: mov rcx, rdi
    rcx = v4167;

    // 0x140a1a6ba: mov rbx, rdi
    rbx = v4167;

    // 0x140a1a6fb: mov rdx, r14
    rdx = v4038;

    // 0x140a1a6fe: xor rdx, rax
    rdx = v4267;

    // 0x140a1a705: mov rcx, rdx
    rcx = v4278;

    // 0x140a1a70c: mov rsi, rdx
    rsi = v4278;

    // 0x140a1a749: mov rcx, r12
    rcx = v4102;

    // 0x140a1a750: imul rax, rbx
    rax = v4381;

    // 0x140a1a754: mov r12, qword ptr [rbp - 0x58]
    r12 = v3391;

    // 0x140a1a765: mov rsi, rdx
    rsi = v4391;

    // 0x140a1a76b: mov rdx, r11
    rdx = v4093;

    // 0x140a1a774: mov rax, qword ptr [rbp - 0xb8]
    rax = v2902;

    // 0x140a1a77b: mov r11, qword ptr [rbp - 0x28]
    r11 = v3101;

    // 0x140a1a77f: or rax, r11
    rax = v4435;

    // 0x140a1a782: imul r8, rax
    r8 = v4409;

    // 0x140a1a7ad: imul rcx, rbx
    rcx = v4488;

    // 0x140a1a7b4: imul rdx, rax
    rdx = v4508;

    // 0x140a1a7ce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2844;

    // 0x140a1a7d2: mov rdx, rcx
    rdx = v4553;

    // 0x140a1a802: mov r8, qword ptr [rbp - 0x30]
    r8 = v2822;

    // 0x140a1a80a: add r14, rsi
    r14 = v4594;

    // 0x140a1a81a: mov rsi, rcx
    rsi = v4553;

    // 0x140a1a82d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2964;

    // 0x140a1a831: imul r14, r12
    r14 = v4608;

    // 0x140a1a848: imul rdi, rbx
    rdi = v4637;

    // 0x140a1a84f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2932;

    // 0x140a1a867: sub rax, rdx
    rax = v4704;

    // 0x140a1a877: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2794;

    // 0x140a1a881: add r14, rdx
    r14 = v4732;

    // 0x140a1a888: add r14, rsi
    r14 = v4740;

    // 0x140a1a898: mov rdx, rcx
    rdx = v4553;

    // 0x140a1a8cc: add rdx, rsi
    rdx = v4808;

    // 0x140a1a8ec: imul rsi, rbx
    rsi = v4847;

    // 0x140a1a8f0: imul rdx, r12
    rdx = v4820;

    // 0x140a1a90e: mov rax, qword ptr [rbp - 0x40]
    rax = v3006;

    // 0x140a1a915: sub rax, rcx
    rax = v4903;

    // 0x140a1a918: mov rsi, rax
    rsi = v4911;

    // 0x140a1a92b: add rdx, rcx
    rdx = v4931;

    // 0x140a1a932: add rdx, rax
    rdx = v4939;

    // 0x140a1a95f: imul rsi, r12
    rsi = v4987;

    // 0x140a1a99b: add rcx, rdi
    rcx = v5052;

    // 0x140a1a9ac: mov r12, qword ptr [rbp - 0x98]
    r12 = v3365;

    // 0x140a1a9b3: mov rdi, r12
    rdi = v5085;

    // 0x140a1a9bd: mov rcx, rdi
    rcx = v5096;

    // 0x140a1a9c4: mov rax, rdi
    rax = v5096;

    // 0x140a1a9d8: mov r9, r12
    r9 = v5085;

    // 0x140a1a9e2: mov rcx, r9
    rcx = v5136;

    // 0x140a1a9e9: mov rbx, r9
    rbx = v5136;

    // 0x140a1aa0b: mov r8, r12
    r8 = v5085;

    // 0x140a1aa15: mov rcx, r8
    rcx = v5198;

    // 0x140a1aa1c: mov rsi, r8
    rsi = v5198;

    // 0x140a1aa3a: mov r8, r12
    r8 = v5085;

    // 0x140a1aa44: mov rcx, r8
    rcx = v5256;

    // 0x140a1aa4b: mov r9, r8
    r9 = v5256;

    // 0x140a1aaa3: mov r9, r12
    r9 = v5085;

    // 0x140a1aaad: mov rcx, r9
    rcx = v5376;

    // 0x140a1aab4: mov rbx, r9
    rbx = v5376;

    // 0x140a1aadf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4450;

    // 0x140a1aae3: mov r11, qword ptr [rax + rcx]
    r11 = v3734;

    // 0x140a1aaf1: mov rax, qword ptr [rax + r15]
    rax = v3734;

    // 0x140a1ab23: mov r15, r13
    r15 = v2809;

    // 0x140a1ab29: mov r14, qword ptr [rbp - 0x10]
    r14 = v2964;

    // 0x140a1ab3e: sub rax, rsi
    rax = v5519;

    // 0x140a1ab41: imul rax, rcx
    rax = v5521;

    // 0x140a1ab4f: mov r9, r11
    r9 = v5437;

    // 0x140a1ab52: xor r9, r8
    r9 = t34;

    // 0x140a1ab55: imul r9, r8
    r9 = t35;

    // 0x140a1ab59: mov rcx, r9
    rcx = v5544;

    // 0x140a1ab5c: shr rcx, 0x3c
    rcx = t36;

    // 0x140a1ab60: mov rdi, r9
    rdi = v5544;

    // 0x140a1ab63: shr rdi, 0x20
    rdi = t37;

    // 0x140a1ab67: shr rdi, cl
    rdi = t38;

    // 0x140a1ab6a: add rax, rsi
    rax = v5529;

    // 0x140a1ab6d: xor rdi, r9
    rdi = t39;

    // 0x140a1ab70: imul rdi, r8
    rdi = t40;

    // 0x140a1ab7e: mov r9, r11
    r9 = v5437;

    // 0x140a1ab81: xor r9, r8
    r9 = t41;

    // 0x140a1ab84: imul r9, r8
    r9 = t42;

    // 0x140a1ab88: mov rcx, r9
    rcx = v5603;

    // 0x140a1ab8b: shr rcx, 0x3c
    rcx = t43;

    // 0x140a1ab8f: mov rsi, r9
    rsi = v5603;

    // 0x140a1ab92: shr rsi, 0x20
    rsi = t44;

    // 0x140a1ab96: shr rsi, cl
    rsi = t45;

    // 0x140a1ab99: xor rsi, r9
    rsi = t46;

    // 0x140a1ab9c: imul rsi, r8
    rsi = t47;

    // 0x140a1aba0: xor rdi, rsi
    rdi = t48;

    // 0x140a1abad: xor rcx, rdi
    rcx = t49;

    // 0x140a1abb0: mov r10, rcx
    r10 = v5652;

    // 0x140a1abc4: mov r9, r11
    r9 = v5437;

    // 0x140a1abce: xor r9, r8
    r9 = t50;

    // 0x140a1abd1: imul r9, r8
    r9 = t51;

    // 0x140a1abd5: mov rcx, r9
    rcx = v5694;

    // 0x140a1abd8: shr rcx, 0x3c
    rcx = t52;

    // 0x140a1abdc: mov rdi, r9
    rdi = v5694;

    // 0x140a1abdf: shr rdi, 0x20
    rdi = t53;

    // 0x140a1abe3: shr rdi, cl
    rdi = t54;

    // 0x140a1abe6: xor rdi, r9
    rdi = t55;

    // 0x140a1abe9: imul rdi, r8
    rdi = t56;

    // 0x140a1abed: xor rdi, rsi
    rdi = t57;

    // 0x140a1abfa: mov r9, r11
    r9 = v5437;

    // 0x140a1abfd: xor r9, r8
    r9 = t58;

    // 0x140a1ac00: imul r9, r8
    r9 = t59;

    // 0x140a1ac04: mov rcx, r9
    rcx = v5752;

    // 0x140a1ac07: shr rcx, 0x3c
    rcx = t60;

    // 0x140a1ac0b: mov r11, r9
    r11 = v5752;

    // 0x140a1ac0e: shr r11, 0x20
    r11 = t61;

    // 0x140a1ac12: shr r11, cl
    r11 = t62;

    // 0x140a1ac1f: xor rcx, rdi
    rcx = t63;

    // 0x140a1ac22: mov rbx, rcx
    rbx = v5783;

    // 0x140a1ac2c: xor r11, r9
    r11 = t64;

    // 0x140a1ac2f: imul r11, r8
    r11 = t65;

    // 0x140a1ac33: xor r11, rsi
    r11 = t66;

    // 0x140a1ac40: xor rcx, r11
    rcx = t67;

    // 0x140a1ac43: mov r9, rcx
    r9 = v5823;

    // 0x140a1ac4d: mov rcx, r14
    rcx = v5499;

    // 0x140a1ac7c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2932;

    // 0x140a1ac83: lea r8, [rax + rdi]
    r8 = v5573;

    // 0x140a1ac8b: mov rsi, r8
    rsi = v5909;

    // 0x140a1aca9: mov rcx, rbx
    rcx = v5790;

    // 0x140a1acac: or rcx, r10
    rcx = t68;

    // 0x140a1acb2: or rcx, r9
    rcx = t69;

    // 0x140a1acb5: setne r8b
    r8 = t70;

    // 0x140a1acb9: mov rbx, r8
    rbx = v5982;

    // 0x140a1acca: mov r9, qword ptr [rbp - 0x80]
    r9 = v2796;

    // 0x140a1acce: xor r9, r8
    r9 = v5993;

    // 0x140a1acd5: mov rcx, r9
    rcx = v6004;

    // 0x140a1acdc: mov r11, r9
    r11 = v6004;

    // 0x140a1ace6: mov rcx, r14
    rcx = v5986;

    // 0x140a1ad01: mov rcx, r11
    rcx = v6071;

    // 0x140a1ad07: sub rcx, rdi
    rcx = v6091;

    // 0x140a1ad0a: sub rcx, r13
    rcx = v6099;

    // 0x140a1ad1e: mov rdi, rsi
    rdi = v5924;

    // 0x140a1ad21: sub rdi, r13
    rdi = v6129;

    // 0x140a1ad24: sub rdi, r14
    rdi = v6131;

    // 0x140a1ad31: mov r12, qword ptr [rbp - 0x40]
    r12 = v5456;

    // 0x140a1ad35: mov r9, r12
    r9 = v6149;

    // 0x140a1ad38: xor r9, r8
    r9 = v6147;

    // 0x140a1ad3f: mov rcx, r9
    rcx = v6160;

    // 0x140a1ad46: mov rbx, r9
    rbx = v6160;

    // 0x140a1ad6e: mov r8, r12
    r8 = v6149;

    // 0x140a1ad71: xor r8, rdi
    r8 = v6210;

    // 0x140a1ad78: mov rcx, r8
    rcx = v6221;

    // 0x140a1ad7f: mov r9, r8
    r9 = v6221;

    // 0x140a1adaa: mov r9, r12
    r9 = v6149;

    // 0x140a1adad: xor r9, r8
    r9 = v6277;

    // 0x140a1adb4: mov rcx, r9
    rcx = v6288;

    // 0x140a1adbb: mov r11, r9
    r11 = v6288;

    // 0x140a1addf: mov rax, qword ptr [rbp - 0x28]
    rax = v3101;

    // 0x140a1ae03: mov r9, r12
    r9 = v6149;

    // 0x140a1ae06: xor r9, r8
    r9 = v6381;

    // 0x140a1ae0d: mov rcx, r9
    rcx = v6392;

    // 0x140a1ae14: mov r11, r9
    r11 = v6392;

    // 0x140a1ae28: mov r15, qword ptr [rbp - 0x60]
    r15 = v5064;

    // 0x140a1ae65: mov r9, r12
    r9 = v6149;

    // 0x140a1ae68: mov rdi, r12
    rdi = v6149;

    // 0x140a1ae6b: xor rdi, rdx
    rdi = v6484;

    // 0x140a1ae72: mov rcx, rdi
    rcx = v6497;

    // 0x140a1ae79: mov rax, rdi
    rax = v6497;

    // 0x140a1ae91: sub rsi, r13
    rsi = v5924;

    // 0x140a1ae97: sub rsi, r10
    rsi = v6563;

    // 0x140a1ae9a: sub rsi, r14
    rsi = v6571;

    // 0x140a1aeaa: mov r12, qword ptr [rbp - 0x38]
    r12 = v5909;

    // 0x140a1aeb5: add r12, r13
    r12 = v6599;

    // 0x140a1aeb8: add r12, r14
    r12 = v6607;

    // 0x140a1aebb: add r12, r10
    r12 = v6615;

    // 0x140a1aec6: add r12, rcx
    r12 = v6623;

    // 0x140a1aed7: mov r13, r9
    r13 = v6486;

    // 0x140a1aeda: mov rax, r9
    rax = v6486;

    // 0x140a1aee0: add rax, rax
    rax = v6671;

    // 0x140a1aee3: add rsi, r9
    rsi = v6665;

    // 0x140a1aee6: mov rcx, rsi
    rcx = v6686;

    // 0x140a1aee9: sub rsi, rax
    rsi = v6686;

    // 0x140a1aef6: mov rdx, r9
    rdx = v6486;

    // 0x140a1af02: mov r9, qword ptr [rbp - 0x108]
    r9 = v3339;

    // 0x140a1af09: mov r11, r9
    r11 = v6729;

    // 0x140a1af0c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3365;

    // 0x140a1af13: sub r11, r10
    r11 = t71;

    // 0x140a1af16: mov rax, qword ptr [rbp - 0xb0]
    rax = v5473;

    // 0x140a1af21: add r10, rax
    r10 = v6733;

    // 0x140a1af24: mov rdi, r13
    rdi = v6667;

    // 0x140a1af2b: mov r8, r13
    r8 = v6667;

    // 0x140a1af66: imul rdx, r9
    rdx = t72;

    // 0x140a1af6a: mov r12, qword ptr [rbp - 0x20]
    r12 = v5501;

    // 0x140a1af6e: imul rsi, r12
    rsi = v6853;

    // 0x140a1af72: mov r9, qword ptr [rbp - 0x90]
    r9 = v2809;

    // 0x140a1af82: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5437;

    // 0x140a1af89: shr rdi, cl
    rdi = t73;

    // 0x140a1af8c: sub rdx, r10
    rdx = t74;

    // 0x140a1af8f: sub rdi, r10
    rdi = t75;

    // 0x140a1af96: sub rdx, rsi
    rdx = t76;

    // 0x140a1af99: mov r8, rdx
    r8 = v6919;

    // 0x140a1af9c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5852;

    // 0x140a1afa4: sub rdi, rsi
    rdi = t77;

    // 0x140a1afa7: sub rdi, r8
    rdi = v6935;

    // 0x140a1afaa: mov r14, qword ptr [rbp - 0x78]
    r14 = v5942;

    // 0x140a1afb6: add rcx, r10
    rcx = v6917;

    // 0x140a1afb9: sub rdx, r10
    rdx = v6919;

    // 0x140a1afbc: add rsi, rax
    rsi = v6869;

    // 0x140a1afbf: sub r11, rsi
    r11 = t78;

    // 0x140a1afc2: sub r11, r8
    r11 = v6983;

    // 0x140a1afc5: sub r11, rdi
    r11 = v6991;

    // 0x140a1afc8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6042;

    // 0x140a1afd0: add rcx, rdx
    rcx = v6959;

    // 0x140a1afd3: sub r11, rdx
    r11 = v6999;

    // 0x140a1afd6: or r15, qword ptr [rbp - 0x18]
    r15 = v6355;

    // 0x140a1afde: mov rdx, r15
    rdx = v7029;

    // 0x140a1afe5: add r11, rcx
    r11 = v7013;

    // 0x140a1aff2: mov r8, r9
    r8 = v6873;

    // 0x140a1aff8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3378;

    // 0x140a1afff: sub rax, rcx
    rax = t79;

    // 0x140a1b00c: add r15, rax
    r15 = t80;

    // 0x140a1b013: add r15, rcx
    r15 = v7072;

    // 0x140a1b020: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3165;

    // 0x140a1b024: imul rax, rsi
    rax = t81;

    // 0x140a1b032: mov rdx, rsi
    rdx = v7106;

    // 0x140a1b035: imul rdx, rcx
    rdx = t82;

    // 0x140a1b03c: imul rcx, rsi
    rcx = t83;

    // 0x140a1b040: lea rsi, [rdx + r13]
    rsi = v7116;

    // 0x140a1b044: imul rsi, r12
    rsi = v7131;

    // 0x140a1b048: sub rcx, rsi
    rcx = t84;

    // 0x140a1b04b: mov r10, rdi
    r10 = v7007;

    // 0x140a1b04e: mov r9, rdi
    r9 = v7007;

    // 0x140a1b051: or r10, r14
    r10 = v6951;

    // 0x140a1b058: mov rdi, r10
    rdi = v7149;

    // 0x140a1b05b: or rdi, rbx
    rdi = v6929;

    // 0x140a1b06f: mov rbx, r8
    rbx = v7063;

    // 0x140a1b072: add rcx, rdx
    rcx = t85;

    // 0x140a1b075: add rax, rsi
    rax = t86;

    // 0x140a1b078: sub rcx, rsi
    rcx = t87;

    // 0x140a1b07b: add rax, rdi
    rax = v7199;

    // 0x140a1b07e: sub rcx, rdi
    rcx = v7207;

    // 0x140a1b08b: add r10, rcx
    r10 = t88;

    // 0x140a1b08e: mov r8, qword ptr [rbp - 0x28]
    r8 = v7029;

    // 0x140a1b096: add r10, rax
    r10 = v7215;

    // 0x140a1b099: mov rax, qword ptr [rbp - 0x30]
    rax = v2822;

    // 0x140a1b0a2: mov rcx, rax
    rcx = v7264;

    // 0x140a1b0aa: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4245;

    // 0x140a1b0b1: or rdi, qword ptr [rbp - 0x100]
    rdi = v4136;

    // 0x140a1b0bc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3352;

    // 0x140a1b0c3: sub rsi, r13
    rsi = v7295;

    // 0x140a1b0ce: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2902;

    // 0x140a1b0d5: or r12, rdx
    r12 = v7314;

    // 0x140a1b0d8: or r12, r9
    r12 = v7316;

    // 0x140a1b0db: or r12, r8
    r12 = v7323;

    // 0x140a1b0de: imul rsi, r12
    rsi = v7297;

    // 0x140a1b0e2: add rsi, r13
    rsi = v7337;

    // 0x140a1b0ec: or rdi, qword ptr [rbp - 0xe8]
    rdi = v4341;

    // 0x140a1b0f6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5823;

    // 0x140a1b0fd: or rsi, qword ptr [rbp - 0xd8]
    rsi = t89;

    // 0x140a1b106: or rsi, qword ptr [rbp - 0xe0]
    rsi = t90;

    // 0x140a1b10d: sete cl
    rcx = t91;

    // 0x140a1b110: or cl, dl
    rcx = t92;

    // 0x140a1b115: movzx ecx, cl
    rcx = t93;

    // 0x140a1b118: and ecx, eax
    rcx = t94;

    // 0x140a1b11a: or rcx, r8
    rcx = v7408;

    // 0x140a1b127: imul rax, rcx
    rax = t95;

    // 0x140a1b135: add r9, rax
    r9 = t96;

    // 0x140a1b138: imul r9, qword ptr [rbp - 0xa8]
    r9 = t97;

    // 0x140a1b146: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5437;

    // 0x140a1b14d: mov ebx, r8d
    rbx = t98;

    // 0x140a1b150: and ebx, r14d
    rbx = t99;

    // 0x140a1b153: mov rdx, r8
    rdx = v7444;

    // 0x140a1b156: shr rdx, 0x1e
    rdx = t100;

    // 0x140a1b160: mov ecx, edx
    rcx = t101;

    // 0x140a1b162: or ecx, r13d
    rcx = t102;

    // 0x140a1b165: lea eax, [r8 - 1]
    rax = t103;

    // 0x140a1b169: and eax, r14d
    rax = t104;

    // 0x140a1b171: setne sil
    rsi = t105;

    // 0x140a1b179: seta dil
    rdi = t106;

    // 0x140a1b17d: add edx, esi
    rdx = t107;

    // 0x140a1b17f: lea ebx, [rdx + r13]
    rbx = t108;

    // 0x140a1b183: mov eax, ebx
    rax = t108;

    // 0x140a1b185: and eax, r14d
    rax = t109;

    // 0x140a1b188: sub ebx, ecx
    rbx = t110;

    // 0x140a1b18a: sub ebx, edi
    rbx = t111;

    // 0x140a1b18c: and r14d, ebx
    r14 = t112;

    // 0x140a1b18f: shl rbx, 0x1e
    rbx = t113;

    // 0x140a1b193: and r8d, 0x3fffffff
    r8 = t114;

    // 0x140a1b19a: or r8, rbx
    r8 = t115;

    // 0x140a1b1a0: setb bl
    rbx = t116;

    // 0x140a1b1a9: sete dl
    rdx = t117;

    // 0x140a1b1ac: and sil, dl
    rsi = t118;

    // 0x140a1b1af: or sil, bl
    rsi = t119;

    // 0x140a1b1b2: add ecx, edi
    rcx = t120;

    // 0x140a1b1b4: neg ecx
    rcx = t121;

    // 0x140a1b1bc: sete cl
    rcx = t122;

    // 0x140a1b1bf: and dil, cl
    rdi = t123;

    // 0x140a1b1cf: mov rax, qword ptr [rbp - 0x38]
    rax = v6646;

    // 0x140a1b1df: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140a1b1ed: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7341;

    // 0x140a1b20a: mov r9, rax
    r9 = v7686;

    // 0x140a1b20d: seta al
    rax = t124;

    // 0x140a1b210: or al, dil
    rax = t125;

    // 0x140a1b21d: and rcx, r8
    rcx = t126;

    // 0x140a1b220: sub sil, al
    rsi = t127;

    // 0x140a1b223: movzx eax, sil
    rax = t128;

    // 0x140a1b227: shl rax, 0x3c
    rax = t129;

    // 0x140a1b22b: or rcx, rax
    rcx = t130;

    // 0x140a1b22e: mov rax, qword ptr [rbp - 0x130]
    rax = v3404;

    // 0x140a1b235: sub rax, rcx
    rax = t131;

    // 0x140a1b238: imul rax, r12
    rax = v7804;

    // 0x140a1b23c: add rax, rcx
    rax = t132;

    // 0x140a1b254: mov r10, qword ptr [rbp - 0x80]
    r10 = v2796;

    // 0x140a1b25c: mov rax, qword ptr [rbp - 0x10]
    rax = v5852;

    // 0x140a1b260: or rax, qword ptr [rbp - 0x20]
    rax = v5501;

    // 0x140a1b264: mov rcx, rax
    rcx = v7847;

    // 0x140a1b275: mov rdx, rcx
    rdx = v7856;

    // 0x140a1b27c: add rdx, rdi
    rdx = v7841;

    // 0x140a1b28d: mov r11, qword ptr [rbp - 0x90]
    r11 = v2809;

    // 0x140a1b2b0: add rdi, rcx
    rdi = v7876;

    // 0x140a1b2b3: add rsi, rdi
    rsi = v7893;

    // 0x140a1b2bb: sub rcx, rsi
    rcx = v7876;

    // 0x140a1b2be: add rcx, r10
    rcx = v7907;

    // 0x140a1b2cb: imul r8, qword ptr [rbp - 0x128]
    r8 = t133;

    // 0x140a1b2d3: add r8, rdi
    r8 = v7949;

    // 0x140a1b2d6: sub r8, rsi
    r8 = v7953;

    // 0x140a1b2d9: add rsi, rdx
    rsi = v7868;

    // 0x140a1b2dc: mov r10, qword ptr [rbp - 0x48]
    r10 = v6042;

    // 0x140a1b2e0: mov rdx, r10
    rdx = v7977;

    // 0x140a1b2e7: sub r8, rdx
    r8 = v7961;

    // 0x140a1b2ea: sub rcx, rdx
    rcx = v7939;

    // 0x140a1b2ed: add rsi, rdx
    rsi = v7981;

    // 0x140a1b2f0: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6355;

    // 0x140a1b2f8: sub rcx, r8
    rcx = v7993;

    // 0x140a1b2fb: add rsi, r8
    rsi = v8011;

    // 0x140a1b2fe: mov r15, qword ptr [rbp - 0x60]
    r15 = v6477;

    // 0x140a1b306: add rsi, rcx
    rsi = v8033;

    // 0x140a1b31d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3417;

    // 0x140a1b324: sub rcx, rsi
    rcx = t134;

    // 0x140a1b331: add rdx, rcx
    rdx = t135;

    // 0x140a1b334: mov r13, qword ptr [rbp - 0x28]
    r13 = v7029;

    // 0x140a1b33c: add rdx, rsi
    rdx = v8065;

    // 0x140a1b346: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5456;

    // 0x140a1b34a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3430;

    // 0x140a1b351: sub rcx, rdx
    rcx = t136;

    // 0x140a1b358: add rcx, rdx
    rcx = v8112;

    // 0x140a1b362: or rax, qword ptr [rbp - 0x50]
    rax = v7847;

    // 0x140a1b374: mov r8, qword ptr [rbp - 0x150]
    r8 = v3443;

    // 0x140a1b37b: imul rsi, r8
    rsi = t137;

    // 0x140a1b37f: imul rax, r8
    rax = v8156;

    // 0x140a1b38d: mov rcx, rax
    rcx = v8162;

    // 0x140a1b390: imul rcx, rdi
    rcx = t138;

    // 0x140a1b394: add rcx, rsi
    rcx = t139;

    // 0x140a1b397: imul rax, rdx
    rax = t140;

    // 0x140a1b3a5: mov rsi, r8
    rsi = v8156;

    // 0x140a1b3a8: imul rdx, r8
    rdx = t141;

    // 0x140a1b3ac: imul rsi, rdi
    rsi = t142;

    // 0x140a1b3b0: add rdx, rax
    rdx = t143;

    // 0x140a1b3b3: add rsi, rax
    rsi = t144;

    // 0x140a1b3ba: add rcx, rdx
    rcx = v8174;

    // 0x140a1b3bd: sub rsi, rdx
    rsi = v8206;

    // 0x140a1b3c4: add rsi, rcx
    rsi = v8218;

    // 0x140a1b3db: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3456;

    // 0x140a1b3e2: sub rdx, rax
    rdx = t145;

    // 0x140a1b3ef: add rcx, rdx
    rcx = t146;

    // 0x140a1b3f2: imul rcx, r12
    rcx = v8278;

    // 0x140a1b403: add rdx, rcx
    rdx = t147;

    // 0x140a1b41a: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3469;

    // 0x140a1b421: sub rax, rdi
    rax = t148;

    // 0x140a1b42e: add rdx, rax
    rdx = t149;

    // 0x140a1b431: mov r8, qword ptr [rbp - 0x10]
    r8 = v5852;

    // 0x140a1b435: mov rax, r8
    rax = v8348;

    // 0x140a1b458: add rax, rdi
    rax = v8328;

    // 0x140a1b45b: add rdx, rcx
    rdx = v8340;

    // 0x140a1b45e: mov r11, qword ptr [rbp - 0x78]
    r11 = v5942;

    // 0x140a1b466: add rax, rdx
    rax = v8368;

    // 0x140a1b469: sub rcx, rdx
    rcx = v8358;

    // 0x140a1b46c: imul rsi, rdi
    rsi = t150;

    // 0x140a1b470: add rsi, rcx
    rsi = v8406;

    // 0x140a1b477: add rax, rsi
    rax = v8390;

    // 0x140a1b47a: sub rcx, rsi
    rcx = v8398;

    // 0x140a1b487: imul rdx, rdi
    rdx = t151;

    // 0x140a1b48b: add rdx, rcx
    rdx = v8440;

    // 0x140a1b492: add rax, rcx
    rax = v8422;

    // 0x140a1b495: sub rdx, rcx
    rdx = v8444;

    // 0x140a1b49c: add rdx, rax
    rdx = v8456;

    // 0x140a1b49f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3497;

    // 0x140a1b4bb: or rsi, rax
    rsi = v8495;

    // 0x140a1b4d1: mov rax, qword ptr [rbp - 0x40]
    rax = v5456;

    // 0x140a1b4d5: sub rsi, rax
    rsi = v8516;

    // 0x140a1b4d8: add rsi, rcx
    rsi = v8551;

    // 0x140a1b4db: mov r12, qword ptr [rbp - 0x20]
    r12 = v5501;

    // 0x140a1b4e3: add rsi, rax
    rsi = v8558;

    // 0x140a1b4e6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3482;

    // 0x140a1b4ed: sub rcx, rsi
    rcx = v8590;

    // 0x140a1b4f0: mov rax, rcx
    rax = v8592;

    // 0x140a1b4f7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5441;

    // 0x140a1b4fe: sub rdx, rsi
    rdx = v8606;

    // 0x140a1b501: sub rdx, rax
    rdx = v8608;

    // 0x140a1b508: or r13, r10
    r13 = v7977;

    // 0x140a1b50b: sub rcx, rax
    rcx = v8592;

    // 0x140a1b50e: sub rcx, rdx
    rcx = v8635;

    // 0x140a1b515: add rax, rsi
    rax = v8582;

    // 0x140a1b518: add rax, rdx
    rax = v8624;

    // 0x140a1b51b: add rax, rcx
    rax = v8651;

    // 0x140a1b52f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5321;

    // 0x140a1b53d: add rax, rcx
    rax = v8692;

    // 0x140a1b540: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6071;

    // 0x140a1b565: sub rsi, rcx
    rsi = v8740;

    // 0x140a1b56c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6537;

    // 0x140a1b573: sub rdx, rcx
    rdx = v8762;

    // 0x140a1b576: sub rdx, rsi
    rdx = v8770;

    // 0x140a1b579: mov rdi, rdx
    rdi = v8778;

    // 0x140a1b590: add rax, rcx
    rax = v8798;

    // 0x140a1b593: add rax, rsi
    rax = v8806;

    // 0x140a1b5a7: add rcx, rdx
    rcx = v8824;

    // 0x140a1b5b1: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5473;

    // 0x140a1b5b8: mov rax, rdi
    rax = v8855;

    // 0x140a1b5d3: add rdx, rdi
    rdx = v8865;

    // 0x140a1b5d6: imul rdx, r12
    rdx = v8867;

    // 0x140a1b5ef: sub rdi, rsi
    rdi = v8881;

    // 0x140a1b607: sub rdi, r8
    rdi = v8895;

    // 0x140a1b611: sub rdi, rcx
    rdi = v8921;

    // 0x140a1b61b: sub rdi, r14
    rdi = v8941;

    // 0x140a1b61e: mov r10, rdi
    r10 = v8961;

    // 0x140a1b632: add rax, qword ptr [rbp - 0x58]
    rax = v3391;

    // 0x140a1b639: add rax, rsi
    rax = v8993;

    // 0x140a1b63c: add rax, r8
    rax = v9001;

    // 0x140a1b63f: add rax, rcx
    rax = v9009;

    // 0x140a1b642: add rax, r14
    rax = v9017;

    // 0x140a1b645: add rax, rdi
    rax = v9025;

    // 0x140a1b659: mov r12, r9
    r12 = v7756;

    // 0x140a1b663: pop rbp
    rbp = v2057;

    // 0x1403fd1d9: mov rsp, r12
    rsp = v9059;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7053;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7710;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7096;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7247;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7816;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8037;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8091;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8126;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8238;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8300;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8476;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8671;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9143;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9087;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9087;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9217;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9217;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0xfd0c74560bc66f71;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0xcad4c8937b46ffe2;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x7f6904dbae875c5e;

    // 0x1401b08fa: imul rax, rbx
    rax = 0xaa1e0a58b1dff52a;

    // 0x1401b0905: sub r9, rax
    r9 = 0xe55239fff42ce608;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x140493fb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d466d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d467e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a1a224: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1a242: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140a1a263: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x140a1a271: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x140a1a295: cmp r13, r8
    *(bytes<0>*)<sym> = 0xeef7dc0f89e8d78d;

    // 0x140a1a29c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2902;

    // 0x140a1a2af: cmp r13, r8
    *(bytes<0>*)<sym> = 0xeef7dc0f89e8d78e;

    // 0x140a1a2b9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x140a1a2c9: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa654a1911737010;

    // 0x140a1a2d0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2964;

    // 0x140a1a2de: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa654a191173700f;

    // 0x140a1a2e5: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a1a2fc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3006;

    // 0x140a1a311: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x140a1a32d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9dddbdb30ecf02b6;

    // 0x140a1a396: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3101;

    // 0x140a1a3af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t236;
    *(uint8_t*)0x7fff001fede6 = t237;
    *(uint8_t*)0x7fff001fede5 = t238;
    *(uint8_t*)0x7fff001fede4 = t239;
    *(uint8_t*)0x7fff001fede3 = t240;
    *(uint8_t*)0x7fff001fede2 = t241;
    *(uint8_t*)0x7fff001fede1 = t242;
    *(uint64_t*)0x7fff001fede0 = v3165;

    // 0x140a1a3c7: mov ecx, esi
    *(bytes<0>*)<sym> = t243;

    // 0x140a1a3c9: and ecx, 0x1680020
    *(bytes<0>*)<sym> = t244;

    // 0x140a1a3d4: cmp r15, rdx
    *(bytes<0>*)<sym> = t245;

    // 0x140a1a3da: or eax, ecx
    *(bytes<0>*)<sym> = t246;

    // 0x140a1a3dc: cmp rdx, r12
    *(bytes<0>*)<sym> = t247;

    // 0x140a1a3df: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140a1a3e9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x8e;
    *(uint8_t*)0x7fff001fed76 = 0x44;
    *(uint8_t*)0x7fff001fed75 = 0xeb;
    *(uint8_t*)0x7fff001fed74 = 0x2c;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0x8;
    *(uint8_t*)0x7fff001fed71 = 0xc4;
    *(uint64_t*)0x7fff001fed70 = v3326;

    // 0x140a1a3f4: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t248;
    *(uint8_t*)0x7fff001fed2e = t249;
    *(uint8_t*)0x7fff001fed2d = t250;
    *(uint8_t*)0x7fff001fed2c = t251;
    *(uint8_t*)0x7fff001fed2b = t252;
    *(uint8_t*)0x7fff001fed2a = t253;
    *(uint8_t*)0x7fff001fed29 = t254;
    *(uint64_t*)0x7fff001fed28 = v3339;

    // 0x140a1a3ff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t255;
    *(uint8_t*)0x7fff001fedae = t256;
    *(uint8_t*)0x7fff001fedad = t257;
    *(uint8_t*)0x7fff001fedac = t258;
    *(uint8_t*)0x7fff001fedab = t259;
    *(uint8_t*)0x7fff001fedaa = t260;
    *(uint8_t*)0x7fff001feda9 = t261;
    *(uint64_t*)0x7fff001feda8 = v3352;

    // 0x140a1a40a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3365;

    // 0x140a1a415: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t262;
    *(uint8_t*)0x7fff001fed1e = t263;
    *(uint8_t*)0x7fff001fed1d = t264;
    *(uint8_t*)0x7fff001fed1c = t265;
    *(uint8_t*)0x7fff001fed1b = t266;
    *(uint8_t*)0x7fff001fed1a = t267;
    *(uint8_t*)0x7fff001fed19 = t268;
    *(uint64_t*)0x7fff001fed18 = v3378;

    // 0x140a1a423: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3391;

    // 0x140a1a42e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t269;
    *(uint8_t*)0x7fff001fed06 = t270;
    *(uint8_t*)0x7fff001fed05 = t271;
    *(uint8_t*)0x7fff001fed04 = t272;
    *(uint8_t*)0x7fff001fed03 = t273;
    *(uint8_t*)0x7fff001fed02 = t274;
    *(uint8_t*)0x7fff001fed01 = t275;
    *(uint64_t*)0x7fff001fed00 = v3404;

    // 0x140a1a43c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t276;
    *(uint8_t*)0x7fff001fecfe = t277;
    *(uint8_t*)0x7fff001fecfd = t278;
    *(uint8_t*)0x7fff001fecfc = t279;
    *(uint8_t*)0x7fff001fecfb = t280;
    *(uint8_t*)0x7fff001fecfa = t281;
    *(uint8_t*)0x7fff001fecf9 = t282;
    *(uint64_t*)0x7fff001fecf8 = v3417;

    // 0x140a1a44a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t283;
    *(uint8_t*)0x7fff001fecee = t284;
    *(uint8_t*)0x7fff001feced = t285;
    *(uint8_t*)0x7fff001fecec = t286;
    *(uint8_t*)0x7fff001feceb = t287;
    *(uint8_t*)0x7fff001fecea = t288;
    *(uint8_t*)0x7fff001fece9 = t289;
    *(uint64_t*)0x7fff001fece8 = v3430;

    // 0x140a1a458: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t290;
    *(uint8_t*)0x7fff001fece6 = t291;
    *(uint8_t*)0x7fff001fece5 = t292;
    *(uint8_t*)0x7fff001fece4 = t293;
    *(uint8_t*)0x7fff001fece3 = t294;
    *(uint8_t*)0x7fff001fece2 = t295;
    *(uint8_t*)0x7fff001fece1 = t296;
    *(uint64_t*)0x7fff001fece0 = v3443;

    // 0x140a1a466: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t297;
    *(uint8_t*)0x7fff001fecde = t298;
    *(uint8_t*)0x7fff001fecdd = t299;
    *(uint8_t*)0x7fff001fecdc = t300;
    *(uint8_t*)0x7fff001fecdb = t301;
    *(uint8_t*)0x7fff001fecda = t302;
    *(uint8_t*)0x7fff001fecd9 = t303;
    *(uint64_t*)0x7fff001fecd8 = v3456;

    // 0x140a1a474: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t304;
    *(uint8_t*)0x7fff001fecd6 = t305;
    *(uint8_t*)0x7fff001fecd5 = t306;
    *(uint8_t*)0x7fff001fecd4 = t307;
    *(uint8_t*)0x7fff001fecd3 = t308;
    *(uint8_t*)0x7fff001fecd2 = t309;
    *(uint8_t*)0x7fff001fecd1 = t310;
    *(uint64_t*)0x7fff001fecd0 = v3469;

    // 0x140a1a482: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t311;
    *(uint8_t*)0x7fff001fecce = t312;
    *(uint8_t*)0x7fff001feccd = t313;
    *(uint8_t*)0x7fff001feccc = t314;
    *(uint8_t*)0x7fff001feccb = t315;
    *(uint8_t*)0x7fff001fecca = t316;
    *(uint8_t*)0x7fff001fecc9 = t317;
    *(uint64_t*)0x7fff001fecc8 = v3482;

    // 0x140a1a4a1: mov qword ptr [r11 + rdx], rbx
    *(uint64_t*)0x7fff001fed68 = v3501;

    // 0x140a1a4a5: mov ecx, r8d
    *(bytes<0>*)<sym> = t318;

    // 0x140a1a4a8: adc ecx, 0
    *(bytes<0>*)<sym> = t319;

    // 0x140a1a4ab: sub ecx, eax
    *(bytes<0>*)<sym> = t320;

    // 0x140a1a4ad: add ecx, 0xb40010
    *(bytes<0>*)<sym> = t321;

    // 0x140a1a4ba: mov qword ptr [r10 + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v3551;

    // 0x140a1a516: and esi, 0x18c51ec
    *(bytes<0>*)<sym> = t329;

    // 0x140a1a51e: cmp r10, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x140a1a524: or eax, esi
    *(bytes<0>*)<sym> = t331;

    // 0x140a1a526: cmp rcx, r14
    *(bytes<0>*)<sym> = t332;

    // 0x140a1a529: adc r8d, 0
    *(bytes<0>*)<sym> = t333;

    // 0x140a1a52d: sub r8d, eax
    *(bytes<0>*)<sym> = t334;

    // 0x140a1a530: add r8d, 0xc628f6
    *(bytes<0>*)<sym> = t335;

    // 0x140a1a53e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t336;
    *(uint8_t*)0x7fff001fed0e = t337;
    *(uint8_t*)0x7fff001fed0d = t338;
    *(uint8_t*)0x7fff001fed0c = t339;
    *(uint8_t*)0x7fff001fed0b = t340;
    *(uint8_t*)0x7fff001fed0a = t341;
    *(uint8_t*)0x7fff001fed09 = t342;
    *(uint64_t*)0x7fff001fed08 = v3734;

    // 0x140a1a545: mov qword ptr [rdx + r15], r8
    *(uint8_t*)0x7fff001fed6f = t336;
    *(uint8_t*)0x7fff001fed6e = t337;
    *(uint8_t*)0x7fff001fed6d = t338;
    *(uint8_t*)0x7fff001fed6c = t339;
    *(uint8_t*)0x7fff001fed6b = t340;
    *(uint8_t*)0x7fff001fed6a = t341;
    *(uint8_t*)0x7fff001fed69 = t342;
    *(uint64_t*)0x7fff001fed68 = v3734;

    // 0x140a1a5dc: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3497;

    // 0x140a1a694: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4136;

    // 0x140a1a6c4: mov qword ptr [r15 + rdx], rax
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v4015;

    // 0x140a1a6cf: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4030;

    // 0x140a1a6e5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4245;

    // 0x140a1a719: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x140a1a733: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4341;

    // 0x140a1a742: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x140a1a789: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4450;

    // 0x140a1a99e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5064;

    // 0x140a1aa7c: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x33;
    *(uint8_t*)0x7fff001fed26 = 0x71;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0xe8;
    *(uint8_t*)0x7fff001fed23 = 0xde;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x2d;
    *(uint64_t*)0x7fff001fed20 = v5321;

    // 0x140a1aad2: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc881239ec62ec81b;

    // 0x140a1aaf5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t343;
    *(uint8_t*)0x7fff001fed3e = t344;
    *(uint8_t*)0x7fff001fed3d = t345;
    *(uint8_t*)0x7fff001fed3c = t346;
    *(uint8_t*)0x7fff001fed3b = t347;
    *(uint8_t*)0x7fff001fed3a = t348;
    *(uint8_t*)0x7fff001fed39 = t349;
    *(uint64_t*)0x7fff001fed38 = v5441;

    // 0x140a1ab0a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5456;

    // 0x140a1ab18: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5473;

    // 0x140a1ab30: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x140a1abb3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t350;
    *(uint8_t*)0x7fff001fed56 = t351;
    *(uint8_t*)0x7fff001fed55 = t352;
    *(uint8_t*)0x7fff001fed54 = t353;
    *(uint8_t*)0x7fff001fed53 = t354;
    *(uint8_t*)0x7fff001fed52 = t355;
    *(uint8_t*)0x7fff001fed51 = t356;
    *(uint64_t*)0x7fff001fed50 = v5652;

    // 0x140a1abc7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t357;
    *(uint8_t*)0x7fff001fed96 = t358;
    *(uint8_t*)0x7fff001fed95 = t359;
    *(uint8_t*)0x7fff001fed94 = t360;
    *(uint8_t*)0x7fff001fed93 = t361;
    *(uint8_t*)0x7fff001fed92 = t362;
    *(uint8_t*)0x7fff001fed91 = t363;
    *(uint64_t*)0x7fff001fed90 = v5437;

    // 0x140a1ac25: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t364;
    *(uint8_t*)0x7fff001fed5e = t365;
    *(uint8_t*)0x7fff001fed5d = t366;
    *(uint8_t*)0x7fff001fed5c = t367;
    *(uint8_t*)0x7fff001fed5b = t368;
    *(uint8_t*)0x7fff001fed5a = t369;
    *(uint8_t*)0x7fff001fed59 = t370;
    *(uint64_t*)0x7fff001fed58 = v5783;

    // 0x140a1ac46: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t371;
    *(uint8_t*)0x7fff001fed66 = t372;
    *(uint8_t*)0x7fff001fed65 = t373;
    *(uint8_t*)0x7fff001fed64 = t374;
    *(uint8_t*)0x7fff001fed63 = t375;
    *(uint8_t*)0x7fff001fed62 = t376;
    *(uint8_t*)0x7fff001fed61 = t377;
    *(uint64_t*)0x7fff001fed60 = v5823;

    // 0x140a1ac56: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5852;

    // 0x140a1ac75: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x47;
    *(uint8_t*)0x7fff001feda6 = 0x13;
    *(uint8_t*)0x7fff001feda5 = 0xa7;
    *(uint8_t*)0x7fff001feda4 = 0xcc;
    *(uint8_t*)0x7fff001feda3 = 0x92;
    *(uint8_t*)0x7fff001feda2 = 0x96;
    *(uint8_t*)0x7fff001feda1 = 0x13;
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x140a1ac87: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5909;

    // 0x140a1aca1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5942;

    // 0x140a1acee: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6042;

    // 0x140a1acfd: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x6d;
    *(uint8_t*)0x7fff001fedc6 = 0x63;
    *(uint8_t*)0x7fff001fedc5 = 0x83;
    *(uint8_t*)0x7fff001fedc4 = 0x8a;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x8d;
    *(uint64_t*)0x7fff001fedc0 = v6071;

    // 0x140a1adea: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x140a1ae2c: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6423;

    // 0x140a1ae47: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x106ea8410192d61b;

    // 0x140a1ae8d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xb4;
    *(uint8_t*)0x7fff001fedcd = 0x4;
    *(uint8_t*)0x7fff001fedcc = 0xd2;
    *(uint8_t*)0x7fff001fedcb = 0xc9;
    *(uint8_t*)0x7fff001fedca = 0x58;
    *(uint8_t*)0x7fff001fedc9 = 0x9f;
    *(uint64_t*)0x7fff001fedc8 = v6537;

    // 0x140a1aec2: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6477;

    // 0x140a1aec9: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x2e;
    *(uint8_t*)0x7fff001fedfe = 0xd8;
    *(uint8_t*)0x7fff001fedfd = 0x12;
    *(uint8_t*)0x7fff001fedfc = 0xbf;
    *(uint8_t*)0x7fff001fedfb = 0x79;
    *(uint8_t*)0x7fff001fedfa = 0xfb;
    *(uint8_t*)0x7fff001fedf9 = 0xcc;
    *(uint64_t*)0x7fff001fedf8 = v6646;

    // 0x140a1af3b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1af44: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6715;

    // 0x140a1afe1: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7029;

    // 0x140a1b054: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7149;

    // 0x140a1b0e5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t378;
    *(uint8_t*)0x7fff001fedae = t379;
    *(uint8_t*)0x7fff001fedad = t380;
    *(uint8_t*)0x7fff001fedac = t381;
    *(uint8_t*)0x7fff001fedab = t382;
    *(uint8_t*)0x7fff001fedaa = t383;
    *(uint8_t*)0x7fff001feda9 = t384;
    *(uint64_t*)0x7fff001feda8 = v7341;

    // 0x140a1b115: movzx ecx, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x140a1b118: and ecx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x140a1b14d: mov ebx, r8d
    *(bytes<0>*)<sym> = t388;

    // 0x140a1b150: and ebx, r14d
    *(bytes<0>*)<sym> = t389;

    // 0x140a1b160: mov ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x140a1b162: or ecx, r13d
    *(bytes<0>*)<sym> = t391;

    // 0x140a1b165: lea eax, [r8 - 1]
    *(bytes<0>*)<sym> = t392;

    // 0x140a1b169: and eax, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x140a1b16e: cmp eax, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x140a1b177: cmp ebx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x140a1b17d: add edx, esi
    *(bytes<0>*)<sym> = t396;

    // 0x140a1b17f: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t397;

    // 0x140a1b185: and eax, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x140a1b188: sub ebx, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x140a1b18a: sub ebx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x140a1b18c: and r14d, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x140a1b193: and r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t402;

    // 0x140a1b19d: cmp eax, r13d
    *(bytes<0>*)<sym> = t403;

    // 0x140a1b1a3: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t404;

    // 0x140a1b1b2: add ecx, edi
    *(bytes<0>*)<sym> = t405;

    // 0x140a1b1b4: neg ecx
    *(bytes<0>*)<sym> = t406;

    // 0x140a1b1b6: test ecx, 0x3ffc0001
    *(bytes<0>*)<sym> = t407;

    // 0x140a1b1c2: cmp r14d, eax
    *(bytes<0>*)<sym> = t408;

    // 0x140a1b1db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa3;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0x37;
    *(uint8_t*)0x7fff001fee04 = 0x2b;
    *(uint8_t*)0x7fff001fee03 = 0x95;
    *(uint8_t*)0x7fff001fee02 = 0x58;
    *(uint8_t*)0x7fff001fee01 = 0xe4;
    *(uint64_t*)0x7fff001fee00 = v7673;

    // 0x140a1b1e6: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0x37;
    *(uint8_t*)0x7fff001fee44 = 0x2b;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x58;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v7673;

    // 0x140a1b1e9: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x8c;
    *(uint8_t*)0x7fff001fee4e = 0xad;
    *(uint8_t*)0x7fff001fee4d = 0xf1;
    *(uint8_t*)0x7fff001fee4c = 0x50;
    *(uint8_t*)0x7fff001fee4b = 0x31;
    *(uint8_t*)0x7fff001fee4a = 0x92;
    *(uint8_t*)0x7fff001fee49 = 0x6c;
    *(uint64_t*)0x7fff001fee48 = v7053;

    // 0x140a1b1f4: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t409;
    *(uint8_t*)0x7fff001fee76 = t410;
    *(uint8_t*)0x7fff001fee75 = t411;
    *(uint8_t*)0x7fff001fee74 = t412;
    *(uint8_t*)0x7fff001fee73 = t413;
    *(uint8_t*)0x7fff001fee72 = t414;
    *(uint8_t*)0x7fff001fee71 = t415;
    *(uint64_t*)0x7fff001fee70 = v7710;

    // 0x140a1b1f8: mov qword ptr [rax + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t416;
    *(uint8_t*)0x7fff001fee96 = t417;
    *(uint8_t*)0x7fff001fee95 = t418;
    *(uint8_t*)0x7fff001fee94 = t419;
    *(uint8_t*)0x7fff001fee93 = t420;
    *(uint8_t*)0x7fff001fee92 = t421;
    *(uint8_t*)0x7fff001fee91 = t422;
    *(uint64_t*)0x7fff001fee90 = v7096;

    // 0x140a1b1fc: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t423;
    *(uint8_t*)0x7fff001feece = t424;
    *(uint8_t*)0x7fff001feecd = t425;
    *(uint8_t*)0x7fff001feecc = t426;
    *(uint8_t*)0x7fff001feecb = t427;
    *(uint8_t*)0x7fff001feeca = t428;
    *(uint8_t*)0x7fff001feec9 = t429;
    *(uint64_t*)0x7fff001feec8 = v7247;

    // 0x140a1b203: mov qword ptr [rax + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t430;
    *(uint8_t*)0x7fff001feeee = t431;
    *(uint8_t*)0x7fff001feeed = t432;
    *(uint8_t*)0x7fff001feeec = t433;
    *(uint8_t*)0x7fff001feeeb = t434;
    *(uint8_t*)0x7fff001feeea = t435;
    *(uint8_t*)0x7fff001feee9 = t436;
    *(uint64_t*)0x7fff001feee8 = v7438;

    // 0x140a1b223: movzx eax, sil
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x140a1b23f: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t439;
    *(uint8_t*)0x7fff001fef2e = t440;
    *(uint8_t*)0x7fff001fef2d = t441;
    *(uint8_t*)0x7fff001fef2c = t442;
    *(uint8_t*)0x7fff001fef2b = t443;
    *(uint8_t*)0x7fff001fef2a = t444;
    *(uint8_t*)0x7fff001fef29 = t445;
    *(uint64_t*)0x7fff001fef28 = v7816;

    // 0x140a1b309: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8037;

    // 0x140a1b33f: mov qword ptr [r9 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t446;
    *(uint8_t*)0x7fff001fef3e = t447;
    *(uint8_t*)0x7fff001fef3d = t448;
    *(uint8_t*)0x7fff001fef3c = t449;
    *(uint8_t*)0x7fff001fef3b = t450;
    *(uint8_t*)0x7fff001fef3a = t451;
    *(uint8_t*)0x7fff001fef39 = t452;
    *(uint64_t*)0x7fff001fef38 = v8091;

    // 0x140a1b35b: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t453;
    *(uint8_t*)0x7fff001fef46 = t454;
    *(uint8_t*)0x7fff001fef45 = t455;
    *(uint8_t*)0x7fff001fef44 = t456;
    *(uint8_t*)0x7fff001fef43 = t457;
    *(uint8_t*)0x7fff001fef42 = t458;
    *(uint8_t*)0x7fff001fef41 = t459;
    *(uint64_t*)0x7fff001fef40 = v8126;

    // 0x140a1b3c7: mov qword ptr [r9 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v8238;

    // 0x140a1b406: mov qword ptr [r9 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v8300;

    // 0x140a1b4c0: cmp rax, rsi
    *(bytes<0>*)<sym> = v8495;

    // 0x140a1b4c6: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
    *(uint64_t*)0x7fff001fef98 = v8476;

    // 0x140a1b51e: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8671;

    // 0x140a1b5aa: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0xdf;
    *(uint8_t*)0x7fff001fefd9 = 0x8a;
    *(uint64_t*)0x7fff001fefd8 = v8836;

    // 0x1403fd1dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1403fd1e1;

    // 0x1403fd1e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x1403fd1ed;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t481;
    *(uint8_t*)0x7fff001feff6 = t482;
    *(uint8_t*)0x7fff001feff5 = t483;
    *(uint8_t*)0x7fff001feff4 = t484;
    *(uint8_t*)0x7fff001feff3 = t485;
    *(uint8_t*)0x7fff001feff2 = t486;
    *(uint8_t*)0x7fff001feff1 = t487;
    *(uint64_t*)0x7fff001feff0 = v9107;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t488;
    *(uint8_t*)0x7fff001fefee = t489;
    *(uint8_t*)0x7fff001fefed = t490;
    *(uint8_t*)0x7fff001fefec = t491;
    *(uint8_t*)0x7fff001fefeb = t492;
    *(uint8_t*)0x7fff001fefea = t493;
    *(uint8_t*)0x7fff001fefe9 = t494;
    *(uint64_t*)0x7fff001fefe8 = v9139;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t495;
    *(uint8_t*)0x7fff001fefe6 = t496;
    *(uint8_t*)0x7fff001fefe5 = t497;
    *(uint8_t*)0x7fff001fefe4 = t498;
    *(uint8_t*)0x7fff001fefe3 = t499;
    *(uint8_t*)0x7fff001fefe2 = t500;
    *(uint8_t*)0x7fff001fefe1 = t501;
    *(uint64_t*)0x7fff001fefe0 = v9137;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xe55239fff42cfb04: add byte ptr [rax], al
    *(uint8_t*)0xaa1e0a58b1dff52a = 0xd6;
```
