# Devirtualized pseudocode — chain bdll_1803c63eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c63eb` |
| seed | `0x8876f58ddbf50171` |
| insns_emulated | `3746` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681af7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6415 |
| stmts after lifting | 2389 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 794 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681af9
```

## CSE common sub-expressions

```
    t1 = -(v2849)
    t2 = (v2864 - v2798)
    t3 = (v2895 + v2883)
    t4 = concat(extract<63:8>(v2247), 0x0)
    t5 = (v2967 + v2974)
    t6 = (v2987 + v2883)
    t7 = (v2995 - v2913)
    t8 = (v3011 + v3003)
    t9 = (v2903 - v2913)
   t10 = (v2798 + v2851)
   t11 = (v3079 + v2913)
   t12 = (v3071 - v3021)
   t13 = (v3087 + v3021)
   t14 = (v3103 + v3111)
   t15 = zext<?>(v3346)
   t16 = concat(extract<63:8>(v3347), 0x1)
   t17 = zext<?>(v3398)
   t18 = (v3413 >> 0x14)
   t19 = zext<?>(v3440)
   t20 = zext<?>(v3443)
   t21 = zext<?>(v3451)
   t22 = zext<?>(v3459)
   t23 = (v3467 >> 0x15)
   t24 = zext<?>(v3485)
   t25 = zext<?>(v3488)
   t26 = (v3566 << 0x15)
   t27 = (v3460 | v3576)
   t28 = (v3610 >> 0x29)
   t29 = zext<?>(v3637)
   t30 = zext<?>(v3647)
   t31 = (v3675 >> 0x2a)
   t32 = zext<?>(v3684)
   t33 = zext<?>(v3693)
   t34 = concat(0x0, (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v3758)
   t36 = (v3817 & v3583)
   t37 = zext<?>(v3842)
   t38 = zext<?>(v3853)
   t39 = zext<?>(v3877)
   t40 = (v3869 << 0x2a)
   t41 = (v3819 | v3885)
   t42 = (v3899 >> 0x3f)
   t43 = zext<?>(v3919)
   t44 = (v3147 >> 0x3e)
   t45 = concat(extract<63:8>(v3920), (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, (((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, ((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901)))
   t50 = concat(extract<63:8>(v3920), 0x0)
   t51 = concat(extract<63:8>(v3979), 0x1)
   t52 = concat(extract<63:8>(v3979), 0x0)
   t53 = concat(extract<63:8>(v3979), (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901)))
   t54 = zext<?>(v4088)
   t55 = (v4089 << 0x3f)
   t56 = ((extract<0:0>((v3892 >> 0x3f)) == 0) ? v3892 : (v3892 & (v3892 - 0x8000000000000000)))
   t57 = (v4099 | v4091)
   t58 = (v4136 - v4134)
   t59 = (v4150 + v4138)
   t60 = (v4167 + v4157)
   t61 = (v4179 + v4165)
   t62 = (v4194 + v4186)
   t63 = (v4660 - v4653)
   t64 = (v4662 + v4670)
   t65 = (v4643 + v4672)
   t66 = (v4686 + v4672)
   t67 = (v4693 - v4703)
   t68 = (v4715 + v4707)
   t69 = (v4727 + v4734)
   t70 = (v4736 + v4674)
   t71 = (v4744 - v4703)
   t72 = (v4758 - v4754)
   t73 = (v4774 + v4766)
   t74 = (v4653 + v2792)
   t75 = (v4784 + v4703)
   t76 = (v4792 + v4754)
   t77 = (v4800 + v4810)
   t78 = (v4983 - v4976)
   t79 = (v4993 + v4985)
   t80 = (v5016 - v5003)
   t81 = (v5032 + v5024)
   t82 = (v5003 + v4976)
   t83 = (v5050 + v5042)
   t84 = (v5052 + v5060)
   t85 = (v6912 - v6910)
   t86 = (v6963 - v6910)
   t87 = (v6965 - v6946)
   t88 = (v6981 + v6946)
   t89 = (v6910 + v6985)
   t90 = (v6914 - v6985)
   t91 = (v6993 + v7009)
   t92 = (v7009 + v6985)
   t93 = -(v7021)
   t94 = concat(extract<63:8>(v7013), 0x0)
   t95 = zext<?>(v7071)
   t96 = concat(extract<63:8>(v7072), 0x26)
   t97 = concat(extract<63:8>(v7072), 0x1)
   t98 = concat(extract<63:8>(v7072), 0x0)
   t99 = (v7165 - v7167)
  t100 = (v7167 + v7177)
  t101 = (v7191 - v7181)
  t102 = (v7193 - v7181)
  t103 = (v7209 - v7205)
  t104 = (v7225 - v7181)
  t105 = (v7227 - v7205)
  t106 = (v7177 + v7205)
  t107 = (v7205 + v7181)
  t108 = (v7273 + v7291)
  t109 = (v7281 + v7291)
  t110 = -(v7295)
  t111 = (v7341 - v7339)
  t112 = (v7546 * v7548)
  t113 = (v7550 - v7570)
  t114 = -(v7570)
  t115 = (v7600 + v7624)
  t116 = (v7616 + v7624)
  t117 = -(v7638)
  t118 = (v7679 + v2792)
  t119 = (v7752 + v7744)
  t120 = (v7774 - v7762)
  t121 = (v7805 + v7782)
  t122 = (v8307 * v8305)
  t123 = (v8313 >> 0x20)
  t124 = (v8322 >> 0x3c)
  t125 = (v8315 >> (zext<64>(extract<7:0>(v8324)) & 0x3f))
  t126 = (v8309 ^ v8331)
  t127 = (v8369 * v8305)
  t128 = (v8376 ^ v8143)
  t129 = (v8431 * v8380)
  t130 = (v8437 ^ v8433)
  t131 = zext<?>(v8459)
  t132 = (v8469 * v8380)
  t133 = (v8475 ^ v8471)
  t134 = (((v8503 | v8507) == 1) ? v8421 : v8493)
  t135 = (((~(v8524) & ~(v8528)) == 1) ? v8477 : v8520)
  t136 = (v8532 * v8380)
  t137 = (v8538 ^ v8143)
  t138 = (v8551 ^ v8534)
  t139 = (v8565 * v8380)
  t140 = (v8571 - v8567)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2050)
  t149 = extract<55:48>(v2050)
  t150 = extract<47:40>(v2050)
  t151 = extract<39:32>(v2050)
  t152 = extract<31:24>(v2050)
  t153 = extract<23:16>(v2050)
  t154 = extract<15:8>(v2050)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2247)
  t198 = extract<55:48>(v2247)
  t199 = extract<47:40>(v2247)
  t200 = extract<39:32>(v2247)
  t201 = extract<31:24>(v2247)
  t202 = extract<23:16>(v2247)
  t203 = extract<15:8>(v2247)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2792)
  t226 = extract<55:48>(v2792)
  t227 = extract<47:40>(v2792)
  t228 = extract<39:32>(v2792)
  t229 = extract<31:24>(v2792)
  t230 = extract<23:16>(v2792)
  t231 = extract<15:8>(v2792)
  t232 = extract<63:56>(v2864)
  t233 = extract<55:48>(v2864)
  t234 = extract<47:40>(v2864)
  t235 = extract<39:32>(v2864)
  t236 = extract<31:24>(v2864)
  t237 = extract<23:16>(v2864)
  t238 = extract<15:8>(v2864)
  t239 = extract<63:56>(v2974)
  t240 = extract<55:48>(v2974)
  t241 = extract<47:40>(v2974)
  t242 = extract<39:32>(v2974)
  t243 = extract<31:24>(v2974)
  t244 = extract<23:16>(v2974)
  t245 = extract<15:8>(v2974)
  t246 = extract<63:56>(v3149)
  t247 = extract<55:48>(v3149)
  t248 = extract<47:40>(v3149)
  t249 = extract<39:32>(v3149)
  t250 = extract<31:24>(v3149)
  t251 = extract<23:16>(v3149)
  t252 = extract<15:8>(v3149)
  t253 = extract<63:56>(v3175)
  t254 = extract<55:48>(v3175)
  t255 = extract<47:40>(v3175)
  t256 = extract<39:32>(v3175)
  t257 = extract<31:24>(v3175)
  t258 = extract<23:16>(v3175)
  t259 = extract<15:8>(v3175)
  t260 = extract<63:56>(v3188)
  t261 = extract<55:48>(v3188)
  t262 = extract<47:40>(v3188)
  t263 = extract<39:32>(v3188)
  t264 = extract<31:24>(v3188)
  t265 = extract<23:16>(v3188)
  t266 = extract<15:8>(v3188)
  t267 = extract<63:56>(v3201)
  t268 = extract<55:48>(v3201)
  t269 = extract<47:40>(v3201)
  t270 = extract<39:32>(v3201)
  t271 = extract<31:24>(v3201)
  t272 = extract<23:16>(v3201)
  t273 = extract<15:8>(v3201)
  t274 = extract<63:56>(v3227)
  t275 = extract<55:48>(v3227)
  t276 = extract<47:40>(v3227)
  t277 = extract<39:32>(v3227)
  t278 = extract<31:24>(v3227)
  t279 = extract<23:16>(v3227)
  t280 = extract<15:8>(v3227)
  t281 = extract<63:56>(v3240)
  t282 = extract<55:48>(v3240)
  t283 = extract<47:40>(v3240)
  t284 = extract<39:32>(v3240)
  t285 = extract<31:24>(v3240)
  t286 = extract<23:16>(v3240)
  t287 = extract<15:8>(v3240)
  t288 = extract<63:56>(v3266)
  t289 = extract<55:48>(v3266)
  t290 = extract<47:40>(v3266)
  t291 = extract<39:32>(v3266)
  t292 = extract<31:24>(v3266)
  t293 = extract<23:16>(v3266)
  t294 = extract<15:8>(v3266)
  t295 = extract<63:56>(v3292)
  t296 = extract<55:48>(v3292)
  t297 = extract<47:40>(v3292)
  t298 = extract<39:32>(v3292)
  t299 = extract<31:24>(v3292)
  t300 = extract<23:16>(v3292)
  t301 = extract<15:8>(v3292)
  t302 = extract<31:0>(v2927)
  t303 = extract<31:0>(v3147)
  t304 = (v3440 & 0x1fffff)
  t305 = (v3398 & 0x1fffff)
  t306 = extract<31:0>(v3469)
  t307 = (extract<31:0>(v3469) & 0x1fffff)
  t308 = (v3485 & 0x1fffff)
  t309 = extract<31:0>(v3677)
  t310 = (extract<31:0>(v3677) & 0x1fffff)
  t311 = (v3488 - v3637)
  t312 = extract<31:0>(v3716)
  t313 = (v3684 + v3758)
  t314 = (v3842 & 0x1fffff)
  t315 = (0x1fffff & v3842)
  t316 = extract<31:0>(v3901)
  t317 = (v3693 - v3853)
  t318 = (v3758 & 0x1fffff)
  t319 = (((((v3992 == 1) ? 0x1 : 0x0) & (((~(v3710) & ~(v3714)) == 1) ? 0x1 : 0x0)) | (((~(v3957) & ~(v3961)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3901))
  t320 = zext<?>(v4087)
  t321 = extract<63:56>(v4101)
  t322 = extract<55:48>(v4101)
  t323 = extract<47:40>(v4101)
  t324 = extract<39:32>(v4101)
  t325 = extract<31:24>(v4101)
  t326 = extract<23:16>(v4101)
  t327 = extract<15:8>(v4101)
  t328 = extract<63:56>(v5066)
  t329 = extract<55:48>(v5066)
  t330 = extract<47:40>(v5066)
  t331 = extract<39:32>(v5066)
  t332 = extract<31:24>(v5066)
  t333 = extract<23:16>(v5066)
  t334 = extract<15:8>(v5066)
  t335 = extract<63:56>(v7041)
  t336 = extract<55:48>(v7041)
  t337 = extract<47:40>(v7041)
  t338 = extract<39:32>(v7041)
  t339 = extract<31:24>(v7041)
  t340 = extract<23:16>(v7041)
  t341 = extract<15:8>(v7041)
  t342 = extract<31:0>(v7069)
  t343 = extract<63:56>(v7375)
  t344 = extract<55:48>(v7375)
  t345 = extract<47:40>(v7375)
  t346 = extract<39:32>(v7375)
  t347 = extract<31:24>(v7375)
  t348 = extract<23:16>(v7375)
  t349 = extract<15:8>(v7375)
  t350 = extract<63:56>(v7323)
  t351 = extract<55:48>(v7323)
  t352 = extract<47:40>(v7323)
  t353 = extract<39:32>(v7323)
  t354 = extract<31:24>(v7323)
  t355 = extract<23:16>(v7323)
  t356 = extract<15:8>(v7323)
  t357 = extract<63:56>(v7448)
  t358 = extract<55:48>(v7448)
  t359 = extract<47:40>(v7448)
  t360 = extract<39:32>(v7448)
  t361 = extract<31:24>(v7448)
  t362 = extract<23:16>(v7448)
  t363 = extract<15:8>(v7448)
  t364 = extract<63:56>(v7527)
  t365 = extract<55:48>(v7527)
  t366 = extract<47:40>(v7527)
  t367 = extract<39:32>(v7527)
  t368 = extract<31:24>(v7527)
  t369 = extract<23:16>(v7527)
  t370 = extract<15:8>(v7527)
  t371 = extract<63:56>(v7658)
  t372 = extract<55:48>(v7658)
  t373 = extract<47:40>(v7658)
  t374 = extract<39:32>(v7658)
  t375 = extract<31:24>(v7658)
  t376 = extract<23:16>(v7658)
  t377 = extract<15:8>(v7658)
  t378 = extract<63:56>(v7809)
  t379 = extract<55:48>(v7809)
  t380 = extract<47:40>(v7809)
  t381 = extract<39:32>(v7809)
  t382 = extract<31:24>(v7809)
  t383 = extract<23:16>(v7809)
  t384 = extract<15:8>(v7809)
  t385 = extract<63:56>(v8137)
  t386 = extract<55:48>(v8137)
  t387 = extract<47:40>(v8137)
  t388 = extract<39:32>(v8137)
  t389 = extract<31:24>(v8137)
  t390 = extract<23:16>(v8137)
  t391 = extract<15:8>(v8137)
  t392 = extract<63:56>(v8141)
  t393 = extract<55:48>(v8141)
  t394 = extract<47:40>(v8141)
  t395 = extract<39:32>(v8141)
  t396 = extract<31:24>(v8141)
  t397 = extract<23:16>(v8141)
  t398 = extract<15:8>(v8141)
  t399 = extract<63:56>(v8161)
  t400 = extract<55:48>(v8161)
  t401 = extract<47:40>(v8161)
  t402 = extract<39:32>(v8161)
  t403 = extract<31:24>(v8161)
  t404 = extract<23:16>(v8161)
  t405 = extract<15:8>(v8161)
  t406 = extract<63:56>(v8157)
  t407 = extract<55:48>(v8157)
  t408 = extract<47:40>(v8157)
  t409 = extract<39:32>(v8157)
  t410 = extract<31:24>(v8157)
  t411 = extract<23:16>(v8157)
  t412 = extract<15:8>(v8157)
  t413 = extract<63:56>(v8115)
  t414 = extract<55:48>(v8115)
  t415 = extract<47:40>(v8115)
  t416 = extract<39:32>(v8115)
  t417 = extract<31:24>(v8115)
  t418 = extract<23:16>(v8115)
  t419 = extract<15:8>(v8115)
  t420 = extract<63:56>(v8171)
  t421 = extract<55:48>(v8171)
  t422 = extract<47:40>(v8171)
  t423 = extract<39:32>(v8171)
  t424 = extract<31:24>(v8171)
  t425 = extract<23:16>(v8171)
  t426 = extract<15:8>(v8171)
  t427 = extract<63:56>(v8149)
  t428 = extract<55:48>(v8149)
  t429 = extract<47:40>(v8149)
  t430 = extract<39:32>(v8149)
  t431 = extract<31:24>(v8149)
  t432 = extract<23:16>(v8149)
  t433 = extract<15:8>(v8149)
  t434 = extract<63:56>(v8297)
  t435 = extract<55:48>(v8297)
  t436 = extract<47:40>(v8297)
  t437 = extract<39:32>(v8297)
  t438 = extract<31:24>(v8297)
  t439 = extract<23:16>(v8297)
  t440 = extract<15:8>(v8297)
  t441 = extract<63:56>(v8299)
  t442 = extract<55:48>(v8299)
  t443 = extract<47:40>(v8299)
  t444 = extract<39:32>(v8299)
  t445 = extract<31:24>(v8299)
  t446 = extract<23:16>(v8299)
  t447 = extract<15:8>(v8299)
  t448 = extract<31:0>(v8439)
  t449 = -(v8421)
  t450 = extract<63:56>(v8421)
  t451 = extract<55:48>(v8421)
  t452 = extract<47:40>(v8421)
  t453 = extract<39:32>(v8421)
  t454 = extract<31:24>(v8421)
  t455 = extract<23:16>(v8421)
  t456 = extract<15:8>(v8421)
  t457 = -(v8486)
  t458 = extract<63:56>(v8143)
  t459 = extract<55:48>(v8143)
  t460 = extract<47:40>(v8143)
  t461 = extract<39:32>(v8143)
  t462 = extract<31:24>(v8143)
  t463 = extract<23:16>(v8143)
  t464 = extract<15:8>(v8143)
  t465 = extract<7:0>(v8567)
  t466 = (0x2 * extract<7:0>(v8567))
  t467 = (0x3 * extract<7:0>(v8567))
  t468 = (0x4 * extract<7:0>(v8567))
  t469 = (0x5 * extract<7:0>(v8567))
  t470 = (0x6 * extract<7:0>(v8567))
  t471 = (0x7 * extract<7:0>(v8567))
  t472 = (0x8 * extract<7:0>(v8567))
  t473 = (0x9 * extract<7:0>(v8567))
  t474 = (0xa * extract<7:0>(v8567))
  t475 = (0xb * extract<7:0>(v8567))
  t476 = (0xc * extract<7:0>(v8567))
  t477 = (0xd * extract<7:0>(v8567))
  t478 = (0xe * extract<7:0>(v8567))
  t479 = (0xf * extract<7:0>(v8567))
  t480 = (0x10 * extract<7:0>(v8567))
  t481 = (0x11 * extract<7:0>(v8567))
  t482 = (0x12 * extract<7:0>(v8567))
  t483 = (0x13 * extract<7:0>(v8567))
  t484 = (0x14 * extract<7:0>(v8567))
  t485 = (0x15 * extract<7:0>(v8567))
  t486 = (0x16 * extract<7:0>(v8567))
  t487 = (0x17 * extract<7:0>(v8567))
  t488 = (0x18 * extract<7:0>(v8567))
  t489 = (0x19 * extract<7:0>(v8567))
  t490 = (0x1a * extract<7:0>(v8567))
  t491 = (0x1b * extract<7:0>(v8567))
  t492 = (0x1c * extract<7:0>(v8567))
  t493 = (0x1d * extract<7:0>(v8567))
  t494 = (0x1e * extract<7:0>(v8567))
  t495 = (0x1f * extract<7:0>(v8567))
  t496 = (0x20 * extract<7:0>(v8567))
  t497 = (0x21 * extract<7:0>(v8567))
  t498 = (0x22 * extract<7:0>(v8567))
  t499 = (0x23 * extract<7:0>(v8567))
  t500 = (0x24 * extract<7:0>(v8567))
  t501 = (0x25 * extract<7:0>(v8567))
  t502 = (0x26 * extract<7:0>(v8567))
  t503 = (0x27 * extract<7:0>(v8567))
  t504 = (0x28 * extract<7:0>(v8567))
  t505 = (0x29 * extract<7:0>(v8567))
  t506 = (0x2a * extract<7:0>(v8567))
  t507 = (0x2b * extract<7:0>(v8567))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180038b2d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057957a: mov rbp, rsp
    rbp = v2770;

    // 0x180579584: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18057958c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1805795c9: mov rsi, rdx
    rsi = v2792;

    // 0x1805795cc: mov r8, rdx
    r8 = v2792;

    // 0x1805795d3: neg rsi
    rsi = t1;

    // 0x1805795da: sub rsi, rax
    rsi = t2;

    // 0x1805795f1: add rcx, rsi
    rcx = t3;

    // 0x1805795f4: mov rdx, rdi
    rdx = v2836;

    // 0x1805795f7: imul rdx, rcx
    rdx = v2903;

    // 0x180579608: setb bl
    rbx = t4;

    // 0x180579622: mov r10, r9
    r10 = v2950;

    // 0x180579636: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180579645: add rdi, r9
    rdi = t5;

    // 0x180579648: add rdi, rsi
    rdi = t6;

    // 0x18057964b: sub rdi, rdx
    rdi = t7;

    // 0x180579658: add rsi, rdi
    rsi = t8;

    // 0x18057965b: imul rsi, r10
    rsi = v3013;

    // 0x180579680: mov rdi, r11
    rdi = v2794;

    // 0x18057968e: sub rcx, rdx
    rcx = t9;

    // 0x180579691: add rax, r8
    rax = t10;

    // 0x180579694: add rax, rdx
    rax = t11;

    // 0x180579697: sub rcx, rsi
    rcx = t12;

    // 0x18057969a: add rax, rsi
    rax = t13;

    // 0x18057969d: imul rcx, r9
    rcx = v3095;

    // 0x1805796a5: add rax, rcx
    rax = t14;

    // 0x1805796a8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805796b3: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1805796b8: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1805796c4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1805796d0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1805796dc: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1805796eb: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1805796fa: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180579706: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180579715: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180579730: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18057973c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18057974b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180579778: mov rcx, r14
    rcx = v2891;

    // 0x18057978b: mov ecx, ebx
    rcx = t15;

    // 0x18057978d: or cl, r9b
    rcx = t16;

    // 0x180579793: imul rsi, rcx
    rsi = v3338;

    // 0x1805797a5: lea r14d, [rdx + r11]
    r14 = t17;

    // 0x1805797a9: mov rbx, rdx
    rbx = v3307;

    // 0x1805797ac: mov eax, r14d
    rax = t17;

    // 0x1805797af: sub r14d, ecx
    r14 = t17;

    // 0x1805797b2: mov rsi, r11
    rsi = v3147;

    // 0x1805797b5: shr rsi, 0x14
    rsi = t18;

    // 0x1805797b9: mov rcx, rdx
    rcx = v3307;

    // 0x1805797c8: mov edi, r11d
    rdi = t19;

    // 0x1805797cb: and edi, r8d
    rdi = t20;

    // 0x1805797ce: and eax, r8d
    rax = t21;

    // 0x1805797d1: and r14d, r8d
    r14 = t22;

    // 0x1805797d4: mov rdx, r11
    rdx = v3147;

    // 0x1805797d7: shr rdx, 0x15
    rdx = t23;

    // 0x1805797db: mov rcx, rbx
    rcx = v3401;

    // 0x1805797e2: lea r9d, [rcx + rdx]
    r9 = t24;

    // 0x1805797e6: and edx, r8d
    rdx = t25;

    // 0x180579805: add r9d, r12d
    r9 = t24;

    // 0x180579808: mov r10d, r9d
    r10 = t24;

    // 0x18057980b: sub r9d, esi
    r9 = t24;

    // 0x18057980e: sub r9d, edi
    r9 = t24;

    // 0x180579811: mov r15d, r9d
    r15 = t24;

    // 0x180579814: shl r9, 0x15
    r9 = t26;

    // 0x180579818: or r14, r9
    r14 = t27;

    // 0x18057981f: mov rax, rbx
    rax = v3401;

    // 0x180579826: mov rdi, r11
    rdi = v3147;

    // 0x180579829: shr rdi, 0x29
    rdi = t28;

    // 0x180579833: and r10d, r8d
    r10 = t29;

    // 0x180579836: mov r9d, r15d
    r9 = t24;

    // 0x180579839: and r9d, r8d
    r9 = t30;

    // 0x18057983c: mov rax, rbx
    rax = v3401;

    // 0x180579847: mov r15, r11
    r15 = v3147;

    // 0x18057984a: shr r15, 0x2a
    r15 = t31;

    // 0x18057984e: add eax, r15d
    rax = t32;

    // 0x180579851: and r15d, r8d
    r15 = t33;

    // 0x18057985a: seta r13b
    r13 = t34;

    // 0x180579876: or edx, r13d
    rdx = t35;

    // 0x18057989f: and r9, r14
    r9 = t36;

    // 0x1805798a9: add eax, edx
    rax = t37;

    // 0x1805798ab: mov r10d, eax
    r10 = t37;

    // 0x1805798ae: and r10d, r8d
    r10 = t38;

    // 0x1805798b1: sub eax, dword ptr [rbp - 0x30]
    rax = t37;

    // 0x1805798b4: sub eax, esi
    rax = t37;

    // 0x1805798b6: and r8d, eax
    r8 = t39;

    // 0x1805798b9: shl rax, 0x2a
    rax = t40;

    // 0x1805798bd: or r9, rax
    r9 = t41;

    // 0x1805798c0: mov rax, r11
    rax = v3147;

    // 0x1805798c3: shr rax, 0x3f
    rax = t42;

    // 0x1805798c7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3401;

    // 0x1805798cb: mov r14, rcx
    r14 = v3908;

    // 0x1805798d2: xor eax, r14d
    rax = t43;

    // 0x1805798d9: shr r11, 0x3e
    r11 = t44;

    // 0x1805798e0: xor r11d, eax
    r11 = t43;

    // 0x1805798e6: seta al
    rax = t45;

    // 0x1805798ed: or r13b, dil
    r13 = t34;

    // 0x1805798f0: add edx, dword ptr [rbp - 0x70]
    rdx = t35;

    // 0x1805798f9: sete cl
    rcx = t46;

    // 0x1805798fc: and cl, r13b
    rcx = t47;

    // 0x1805798ff: or cl, al
    rcx = t48;

    // 0x180579901: xor cl, r11b
    rcx = t49;

    // 0x180579907: seta al
    rax = t50;

    // 0x18057991b: sete dl
    rdx = t51;

    // 0x18057991e: and dl, r12b
    rdx = t52;

    // 0x180579921: or dl, al
    rdx = t52;

    // 0x180579923: xor dl, cl
    rdx = t53;

    // 0x180579925: movzx eax, dl
    rax = t54;

    // 0x180579928: shl rax, 0x3f
    rax = t55;

    // 0x18057992c: btr r9, 0x3f
    r9 = t56;

    // 0x180579931: or r9, rax
    r9 = t57;

    // 0x180579942: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3362;

    // 0x180579951: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3240;

    // 0x180579955: sub rcx, r12
    rcx = t58;

    // 0x180579962: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x18057996c: add rax, rcx
    rax = t59;

    // 0x18057996f: mov rdx, rcx
    rdx = v4138;

    // 0x18057997c: add rcx, rax
    rcx = t60;

    // 0x18057998c: add rax, rdx
    rax = t61;

    // 0x180579999: add rdx, rax
    rdx = t62;

    // 0x1805799be: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3069;

    // 0x1805799c2: imul rcx, rsi
    rcx = v4169;

    // 0x1805799ca: imul rdx, rsi
    rdx = v4196;

    // 0x1805799d2: mov rdx, rdi
    rdx = v4223;

    // 0x1805799d8: imul rdx, rsi
    rdx = v4258;

    // 0x1805799fd: mov rdi, r10
    rdi = v4254;

    // 0x180579a10: mov r14, rdi
    r14 = v4318;

    // 0x180579aae: add rcx, rax
    rcx = v4592;

    // 0x180579ac3: mov r14, r13
    r14 = v4148;

    // 0x180579ae3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2864;

    // 0x180579ae7: sub rdx, r15
    rdx = t63;

    // 0x180579aea: mov r10, qword ptr [rbp - 0x38]
    r10 = v3214;

    // 0x180579aee: lea rcx, [rdx + r10]
    rcx = t64;

    // 0x180579af2: mov rsi, rdx
    rsi = v4662;

    // 0x180579af5: add rax, rcx
    rax = t65;

    // 0x180579b05: add rdx, rcx
    rdx = t66;

    // 0x180579b08: mov r13, qword ptr [rbp - 0x40]
    r13 = v2836;

    // 0x180579b0c: imul rax, r13
    rax = v4676;

    // 0x180579b10: sub rdx, rax
    rdx = t67;

    // 0x180579b1d: add rcx, rdx
    rcx = t68;

    // 0x180579b2d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3266;

    // 0x180579b31: add rdx, rdi
    rdx = t69;

    // 0x180579b34: add rdx, rsi
    rdx = t70;

    // 0x180579b37: mov r11, qword ptr [rbp - 0x10]
    r11 = v2950;

    // 0x180579b3b: imul rcx, r11
    rcx = v4717;

    // 0x180579b3f: sub rdx, rax
    rdx = t71;

    // 0x180579b42: sub rdx, rcx
    rdx = t72;

    // 0x180579b4f: add rsi, rdx
    rsi = t73;

    // 0x180579b52: add r15, qword ptr [rbp - 0x80]
    r15 = t74;

    // 0x180579b56: add r15, rax
    r15 = t75;

    // 0x180579b59: add r15, rcx
    r15 = t76;

    // 0x180579b5c: mov r9, qword ptr [rbp - 0x18]
    r9 = v3069;

    // 0x180579b60: imul rsi, r9
    rsi = v4776;

    // 0x180579b64: add r15, rsi
    r15 = t77;

    // 0x180579b67: mov rcx, r10
    rcx = v4670;

    // 0x180579b7d: mov rsi, rcx
    rsi = v4824;

    // 0x180579b8d: imul rcx, r13
    rcx = v4853;

    // 0x180579bc7: imul rdx, r11
    rdx = v4892;

    // 0x180579bef: mov rcx, rdi
    rcx = v4734;

    // 0x180579bf2: sub rcx, rax
    rcx = t78;

    // 0x180579bff: add rsi, rcx
    rsi = t79;

    // 0x180579c02: imul rsi, r11
    rsi = v4995;

    // 0x180579c16: sub rcx, rsi
    rcx = t80;

    // 0x180579c23: add rdi, rcx
    rdi = t81;

    // 0x180579c26: add rsi, rax
    rsi = t82;

    // 0x180579c33: add r8, rsi
    r8 = t83;

    // 0x180579c36: imul rdi, r9
    rdi = v5034;

    // 0x180579c3a: mov rdx, r9
    rdx = v4808;

    // 0x180579c3d: add r8, rdi
    r8 = t84;

    // 0x180579c4a: mov r10, qword ptr [rbp - 0x78]
    r10 = v3401;

    // 0x180579c4e: mov rdi, r10
    rdi = v5076;

    // 0x180579c51: xor rdi, rax
    rdi = v5074;

    // 0x180579c58: mov rcx, rdi
    rcx = v5087;

    // 0x180579c5f: mov rsi, rdi
    rsi = v5087;

    // 0x180579c76: mov r9, r10
    r9 = v5076;

    // 0x180579c79: mov rbx, r10
    rbx = v5076;

    // 0x180579c7c: xor r9, rdi
    r9 = v5123;

    // 0x180579c83: mov rcx, r9
    rcx = v5136;

    // 0x180579c8a: mov r10, r9
    r10 = v5136;

    // 0x180579c9f: mov r11, r10
    r11 = v5176;

    // 0x180579cac: mov rdi, rbx
    rdi = v5127;

    // 0x180579caf: xor rdi, rax
    rdi = v5182;

    // 0x180579cb6: mov rcx, rdi
    rcx = v5193;

    // 0x180579cbd: mov r10, rdi
    r10 = v5193;

    // 0x180579ce8: mov rdi, rbx
    rdi = v5127;

    // 0x180579ceb: xor rdi, rax
    rdi = v5249;

    // 0x180579cf2: mov rcx, rdi
    rcx = v5260;

    // 0x180579cf9: mov r10, rdi
    r10 = v5260;

    // 0x180579d00: shr r10, cl
    r10 = v5275;

    // 0x180579d1a: imul r12, rdx
    r12 = v4966;

    // 0x180579d45: mov r10, rbx
    r10 = v5127;

    // 0x180579d48: xor r10, r9
    r10 = v5364;

    // 0x180579d4f: mov rcx, r10
    rcx = v5375;

    // 0x180579d56: mov r11, r10
    r11 = v5375;

    // 0x180579d7d: mov rbx, rsi
    rbx = v5439;

    // 0x180579d8a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3279;

    // 0x180579d91: mov r10, rdx
    r10 = v5445;

    // 0x180579d94: xor r10, r9
    r10 = v5443;

    // 0x180579d9b: mov rcx, r10
    rcx = v5456;

    // 0x180579da2: mov rsi, r10
    rsi = v5456;

    // 0x180579dc6: mov r10, rdx
    r10 = v5445;

    // 0x180579dc9: xor r10, r9
    r10 = v5514;

    // 0x180579dd0: mov rcx, r10
    rcx = v5525;

    // 0x180579dd7: mov rdi, r10
    rdi = v5525;

    // 0x180579dde: shr rdi, cl
    rdi = v5540;

    // 0x180579df5: mov r10, rdx
    r10 = v5445;

    // 0x180579df8: xor r10, r9
    r10 = v5572;

    // 0x180579dff: mov rcx, r10
    rcx = v5583;

    // 0x180579e06: mov r11, r10
    r11 = v5583;

    // 0x180579e0d: shr r11, cl
    r11 = v5598;

    // 0x180579e48: sub r9, rax
    r9 = v5661;

    // 0x180579e52: imul r9, rdi
    r9 = v5663;

    // 0x180579e6d: mov r10, rdx
    r10 = v5445;

    // 0x180579e70: xor r10, rdi
    r10 = v5708;

    // 0x180579e77: mov rcx, r10
    rcx = v5719;

    // 0x180579e7e: mov r11, r10
    r11 = v5719;

    // 0x180579ec9: mov rbx, rdi
    rbx = v5814;

    // 0x180579eda: mov r10, rdx
    r10 = v5445;

    // 0x180579edd: xor r10, rdi
    r10 = v5834;

    // 0x180579ee4: mov rcx, r10
    rcx = v5845;

    // 0x180579eeb: mov r11, r10
    r11 = v5845;

    // 0x180579eff: add r9, rax
    r9 = v5684;

    // 0x180579f16: add rax, r9
    rax = v5892;

    // 0x180579f19: mov r15, rax
    r15 = v5922;

    // 0x180579f26: mov r10, rdx
    r10 = v5445;

    // 0x180579f29: xor r10, r9
    r10 = v5932;

    // 0x180579f30: mov rcx, r10
    rcx = v5943;

    // 0x180579f37: mov rsi, r10
    rsi = v5943;

    // 0x180579f4b: mov rbx, rdx
    rbx = v5445;

    // 0x180579f4e: xor rbx, r11
    rbx = v5972;

    // 0x180579f55: mov rcx, rbx
    rcx = v5983;

    // 0x180579f5c: mov rax, rbx
    rax = v5983;

    // 0x180579f8e: mov r9, rdx
    r9 = v5445;

    // 0x180579f91: xor r9, rsi
    r9 = v6050;

    // 0x180579f98: mov rcx, r9
    rcx = v6061;

    // 0x180579f9f: mov r11, r9
    r11 = v6061;

    // 0x180579fc0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2950;

    // 0x180579fd6: mov r13, r15
    r13 = v5930;

    // 0x180579fe0: imul r9, rcx
    r9 = v6130;

    // 0x180579ffb: mov r11, rdx
    r11 = v5445;

    // 0x180579ffe: mov r10, rdx
    r10 = v5445;

    // 0x18057a001: xor r10, rsi
    r10 = v6177;

    // 0x18057a008: mov rcx, r10
    rcx = v6190;

    // 0x18057a00f: mov r15, r10
    r15 = v6190;

    // 0x18057a019: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4937;

    // 0x18057a04f: mov r10, rdx
    r10 = v6283;

    // 0x18057a060: mov rsi, r11
    rsi = v6179;

    // 0x18057a063: xor rsi, rdx
    rsi = v6303;

    // 0x18057a06a: mov rcx, rsi
    rcx = v6314;

    // 0x18057a071: mov rdi, rsi
    rdi = v6314;

    // 0x18057a089: mov rax, rdi
    rax = v6354;

    // 0x18057a0b0: mov r11, qword ptr [rbp - 0x20]
    r11 = v4318;

    // 0x18057a0b4: mov r8, r11
    r8 = v6413;

    // 0x18057a0b7: xor r8, rax
    r8 = v6411;

    // 0x18057a0be: mov rcx, r8
    rcx = v6424;

    // 0x18057a0c5: mov rdx, r8
    rdx = v6424;

    // 0x18057a0dc: mov r15, r11
    r15 = v6413;

    // 0x18057a0df: xor r15, rbx
    r15 = v6460;

    // 0x18057a0e6: mov rcx, r15
    rcx = v6471;

    // 0x18057a0ed: mov r8, r15
    r8 = v6471;

    // 0x18057a10f: mov rbx, r11
    rbx = v6413;

    // 0x18057a112: xor rbx, rax
    rbx = v6522;

    // 0x18057a119: mov rcx, rbx
    rcx = v6533;

    // 0x18057a120: mov r15, rbx
    r15 = v6533;

    // 0x18057a152: mov rax, r14
    rax = v4632;

    // 0x18057a15d: mov r15, qword ptr [rbp - 0x18]
    r15 = v3069;

    // 0x18057a164: lea r12, [r9 + rdi]
    r12 = v6153;

    // 0x18057a17c: imul r13, r10
    r13 = v6636;

    // 0x18057a197: mov rax, r11
    rax = v6413;

    // 0x18057a19a: xor rax, r8
    rax = v6670;

    // 0x18057a1a1: mov rcx, rax
    rcx = v6681;

    // 0x18057a1a8: mov r14, rax
    r14 = v6681;

    // 0x18057a1dd: xor r11, rax
    r11 = v6754;

    // 0x18057a1e4: mov rcx, r11
    rcx = v6763;

    // 0x18057a1eb: mov r14, r11
    r14 = v6763;

    // 0x18057a20f: sub r14, rdi
    r14 = v6827;

    // 0x18057a23d: add rcx, rax
    rcx = v6879;

    // 0x18057a244: mov rax, qword ptr [rbp - 0xd8]
    rax = v3149;

    // 0x18057a24b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3266;

    // 0x18057a24f: sub rcx, rax
    rcx = t85;

    // 0x18057a252: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5814;

    // 0x18057a256: or rdi, qword ptr [rbp - 0x38]
    rdi = v5671;

    // 0x18057a25a: mov rdx, rdi
    rdx = v6924;

    // 0x18057a25d: mov r8, rdi
    r8 = v6924;

    // 0x18057a264: imul rdx, rcx
    rdx = v6914;

    // 0x18057a268: mov r12, qword ptr [rbp - 0x10]
    r12 = v6283;

    // 0x18057a26c: mov r11, r12
    r11 = v6950;

    // 0x18057a26f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6140;

    // 0x18057a273: or r11, rdi
    r11 = v6954;

    // 0x18057a276: mov r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x18057a27a: sub r9, rax
    r9 = t86;

    // 0x18057a27d: sub r9, rdx
    r9 = t87;

    // 0x18057a280: imul r9, r11
    r9 = v6973;

    // 0x18057a284: add r9, rdx
    r9 = t88;

    // 0x18057a287: add rax, r9
    rax = t89;

    // 0x18057a28a: sub rcx, r9
    rcx = t90;

    // 0x18057a28d: imul rcx, r10
    rcx = v7001;

    // 0x18057a291: add rax, rcx
    rax = t91;

    // 0x18057a294: add rcx, r9
    rcx = t92;

    // 0x18057a297: neg rcx
    rcx = t93;

    // 0x18057a29e: add rcx, rax
    rcx = v7013;

    // 0x18057a2ab: mov al, byte ptr [rbp - 3]
    rax = t94;

    // 0x18057a2ae: mov edx, eax
    rdx = t95;

    // 0x18057a2b0: or dl, sil
    rdx = t96;

    // 0x18057a2ba: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3175;

    // 0x18057a2c1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5750;

    // 0x18057a2c5: sub r14, r10
    r14 = v7095;

    // 0x18057a2c8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5790;

    // 0x18057a2d6: setne dl
    rdx = t97;

    // 0x18057a2d9: or dl, al
    rdx = t97;

    // 0x18057a2db: and dl, sil
    rdx = t98;

    // 0x18057a2f4: mov r13, qword ptr [rbp - 0x100]
    r13 = v2974;

    // 0x18057a2fb: mov rbx, r13
    rbx = v7163;

    // 0x18057a2fe: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3188;

    // 0x18057a305: sub rbx, rcx
    rbx = t99;

    // 0x18057a308: imul rbx, r8
    rbx = v7169;

    // 0x18057a30c: add rcx, rbx
    rcx = t100;

    // 0x18057a319: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3253;

    // 0x18057a324: sub r12, rcx
    r12 = t101;

    // 0x18057a327: imul r12, rdi
    r12 = v7197;

    // 0x18057a32b: sub r14, rcx
    r14 = t102;

    // 0x18057a32e: sub r14, r12
    r14 = t103;

    // 0x18057a331: mov rax, qword ptr [rbp - 0x68]
    rax = v4223;

    // 0x18057a335: sub rax, rcx
    rax = t104;

    // 0x18057a338: sub rax, r12
    rax = t105;

    // 0x18057a33b: add rbx, r12
    rbx = t106;

    // 0x18057a33e: add r12, rcx
    r12 = t107;

    // 0x18057a341: mov r8, qword ptr [rbp - 0x10]
    r8 = v6283;

    // 0x18057a349: sub rax, r14
    rax = v7235;

    // 0x18057a34c: add rbx, r14
    rbx = v7243;

    // 0x18057a34f: add r12, r14
    r12 = v7251;

    // 0x18057a352: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6644;

    // 0x18057a359: imul rax, rcx
    rax = v7265;

    // 0x18057a35d: add rbx, rax
    rbx = t108;

    // 0x18057a360: add r12, rax
    r12 = t109;

    // 0x18057a363: neg rbx
    rbx = t110;

    // 0x18057a36a: add r12, rbx
    r12 = v7303;

    // 0x18057a36d: add r9, r10
    r9 = v7097;

    // 0x18057a370: mov r14, qword ptr [rbp - 0x110]
    r14 = v3201;

    // 0x18057a377: mov rax, qword ptr [rbp - 0x108]
    rax = v3227;

    // 0x18057a37e: sub rax, r14
    rax = t111;

    // 0x18057a381: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6259;

    // 0x18057a38f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2673;

    // 0x18057a396: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6891;

    // 0x18057a39d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7041;

    // 0x18057a3b0: mov r12, rbx
    r12 = v7360;

    // 0x18057a3ca: add r9, r14
    r9 = v7339;

    // 0x18057a3df: mov rax, qword ptr [rbp - 0x78]
    rax = v3401;

    // 0x18057a3f5: add rsi, r13
    rsi = v7163;

    // 0x18057a3fb: mov r9, r11
    r9 = v7489;

    // 0x18057a3fe: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6924;

    // 0x18057a405: or r9, r15
    r9 = v7500;

    // 0x18057a408: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5485;

    // 0x18057a40f: or r9, r14
    r9 = v7507;

    // 0x18057a412: imul r9, rsi
    r9 = v7481;

    // 0x18057a416: add r9, rdx
    r9 = v7523;

    // 0x18057a42b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4101;

    // 0x18057a42f: imul rdx, rsi
    rdx = t112;

    // 0x18057a433: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3279;

    // 0x18057a43a: sub rsi, rbx
    rsi = v7548;

    // 0x18057a43d: mov r10, qword ptr [rbp - 0x40]
    r10 = v6140;

    // 0x18057a441: imul rsi, r10
    rsi = v7556;

    // 0x18057a445: add rbx, rsi
    rbx = v7566;

    // 0x18057a448: sub rdx, rbx
    rdx = t113;

    // 0x18057a453: sub r9, rbx
    r9 = t114;

    // 0x18057a456: add rbx, rdx
    rbx = v7570;

    // 0x18057a459: sub r9, rdx
    r9 = v7592;

    // 0x18057a45c: add rdx, rsi
    rdx = v7566;

    // 0x18057a45f: imul r9, rcx
    r9 = v7608;

    // 0x18057a463: mov r8, rcx
    r8 = v7289;

    // 0x18057a466: add rbx, r9
    rbx = t115;

    // 0x18057a469: add rdx, r9
    rdx = t116;

    // 0x18057a46c: neg rdx
    rdx = t117;

    // 0x18057a473: add rdx, rbx
    rdx = v7630;

    // 0x18057a48f: add r9, qword ptr [rbp - 0x80]
    r9 = t118;

    // 0x18057a4a1: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3292;

    // 0x18057a4a8: mov rax, qword ptr [rbp - 0x28]
    rax = v5750;

    // 0x18057a4ac: sub rcx, rax
    rcx = v7704;

    // 0x18057a4d3: sub r9, rax
    r9 = v7686;

    // 0x18057a4d6: sub r9, r14
    r9 = v7736;

    // 0x18057a4e3: add r13, r9
    r13 = t119;

    // 0x18057a4e6: imul r13, rdi
    r13 = v7754;

    // 0x18057a4ea: add rax, r14
    rax = v7732;

    // 0x18057a4ed: sub rcx, r14
    rcx = v7708;

    // 0x18057a4f0: add rax, r13
    rax = v7762;

    // 0x18057a4f3: sub rcx, r13
    rcx = t120;

    // 0x18057a4f6: or r11, r15
    r11 = v7489;

    // 0x18057a4f9: imul rcx, r11
    rcx = v7790;

    // 0x18057a4fd: add rcx, rax
    rcx = t121;

    // 0x18057a508: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6354;

    // 0x18057a50c: sub rcx, rbx
    rcx = v7828;

    // 0x18057a51c: add rbx, qword ptr [rbp - 0x98]
    rbx = v3134;

    // 0x18057a530: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6283;

    // 0x18057a538: add rdi, rax
    rdi = v7858;

    // 0x18057a543: add rdx, qword ptr [rbp - 0x120]
    rdx = v3162;

    // 0x18057a554: add rax, rsi
    rax = v7899;

    // 0x18057a557: imul rax, qword ptr [rbp - 0x38]
    rax = v7901;

    // 0x18057a571: sub rsi, rdi
    rsi = v7913;

    // 0x18057a581: imul r9, r10
    r9 = v7945;

    // 0x18057a599: sub rsi, r10
    rsi = v7957;

    // 0x18057a5a9: imul r11, r8
    r11 = v7989;

    // 0x18057a5c4: add rax, rdi
    rax = v8023;

    // 0x18057a5ca: add rax, r10
    rax = v8039;

    // 0x18057a5d0: add rax, rbx
    rax = v8055;

    // 0x18057a5eb: pop rbp
    rbp = v2057;

    // 0x18039ba74: mov rsp, r12
    rsp = v7410;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7375;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7331;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7323;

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
    r9 = v7448;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7527;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7658;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7809;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8121;

    // 0x180019c53: mov rbp, rdx
    rbp = v8131;

    // 0x180019c56: mov rsi, rcx
    rsi = v8129;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5066;

    // 0x180019c6b: mov rdi, r9
    rdi = v8143;

    // 0x180019c6e: imul rdi, rdx
    rdi = t122;

    // 0x180019c72: mov r8, rdi
    r8 = v8309;

    // 0x180019c75: shr r8, 0x20
    r8 = t123;

    // 0x180019c79: mov rcx, rdi
    rcx = v8309;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t124;

    // 0x180019c80: shr r8, cl
    r8 = t125;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v8348;

    // 0x180019c97: sub rcx, r12
    rcx = v8350;

    // 0x180019ca3: xor rdi, r8
    rdi = t126;

    // 0x180019ca6: imul rdi, rdx
    rdi = t127;

    // 0x180019caa: xor rdi, r9
    rdi = t128;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v8346;

    // 0x180019cb8: sub rcx, r13
    rcx = v8400;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v8303;

    // 0x180019cc4: sub rax, r13
    rax = v8348;

    // 0x180019cd1: imul rcx, rdi
    rcx = t129;

    // 0x180019cdf: xor r15, rcx
    r15 = t130;

    // 0x180019ce7: mov rbp, rax
    rbp = v8423;

    // 0x180019cea: mov ecx, r15d
    rcx = t131;

    // 0x180019cfa: imul rcx, rdi
    rcx = t132;

    // 0x180019d08: xor rdx, rcx
    rdx = t133;

    // 0x180019d0b: mov rcx, rdx
    rcx = v8477;

    // 0x180019d0e: xor rcx, rbp
    rcx = v8484;

    // 0x180019d11: add rbp, rax
    rbp = v8423;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t134;

    // 0x180019d23: cmova rbp, rdx
    rbp = t135;

    // 0x180019d31: imul rax, rdi
    rax = t136;

    // 0x180019d44: xor rcx, r9
    rcx = t137;

    // 0x180019d47: xor rcx, rax
    rcx = t138;

    // 0x180019d54: imul rax, rdi
    rax = t139;

    // 0x180019d5f: sub r8, rax
    r8 = t140;

    // 0x180019d62: mov rdx, rbp
    rdx = v8530;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t141;
    *(uint8_t*)0x7fff001fee4e = t142;
    *(uint8_t*)0x7fff001fee4d = t143;
    *(uint8_t*)0x7fff001fee4c = t144;
    *(uint8_t*)0x7fff001fee4b = t145;
    *(uint8_t*)0x7fff001fee4a = t146;
    *(uint8_t*)0x7fff001fee49 = t147;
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
    *(uint8_t*)0x7fff001fee7f = t148;
    *(uint8_t*)0x7fff001fee7e = t149;
    *(uint8_t*)0x7fff001fee7d = t150;
    *(uint8_t*)0x7fff001fee7c = t151;
    *(uint8_t*)0x7fff001fee7b = t152;
    *(uint8_t*)0x7fff001fee7a = t153;
    *(uint8_t*)0x7fff001fee79 = t154;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001feebf = t162;
    *(uint8_t*)0x7fff001feebe = t163;
    *(uint8_t*)0x7fff001feebd = t164;
    *(uint8_t*)0x7fff001feebc = t165;
    *(uint8_t*)0x7fff001feebb = t166;
    *(uint8_t*)0x7fff001feeba = t167;
    *(uint8_t*)0x7fff001feeb9 = t168;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t169;
    *(uint8_t*)0x7fff001feec6 = t170;
    *(uint8_t*)0x7fff001feec5 = t171;
    *(uint8_t*)0x7fff001feec4 = t172;
    *(uint8_t*)0x7fff001feec3 = t173;
    *(uint8_t*)0x7fff001feec2 = t174;
    *(uint8_t*)0x7fff001feec1 = t175;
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
    *(uint8_t*)0x7fff001feee7 = t176;
    *(uint8_t*)0x7fff001feee6 = t177;
    *(uint8_t*)0x7fff001feee5 = t178;
    *(uint8_t*)0x7fff001feee4 = t179;
    *(uint8_t*)0x7fff001feee3 = t180;
    *(uint8_t*)0x7fff001feee2 = t181;
    *(uint8_t*)0x7fff001feee1 = t182;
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
    *(uint8_t*)0x7fff001feeff = t183;
    *(uint8_t*)0x7fff001feefe = t184;
    *(uint8_t*)0x7fff001feefd = t185;
    *(uint8_t*)0x7fff001feefc = t186;
    *(uint8_t*)0x7fff001feefb = t187;
    *(uint8_t*)0x7fff001feefa = t188;
    *(uint8_t*)0x7fff001feef9 = t189;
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
    *(uint8_t*)0x7fff001fef0f = t190;
    *(uint8_t*)0x7fff001fef0e = t191;
    *(uint8_t*)0x7fff001fef0d = t192;
    *(uint8_t*)0x7fff001fef0c = t193;
    *(uint8_t*)0x7fff001fef0b = t194;
    *(uint8_t*)0x7fff001fef0a = t195;
    *(uint8_t*)0x7fff001fef09 = t196;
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
    *(uint8_t*)0x7fff001fef37 = t197;
    *(uint8_t*)0x7fff001fef36 = t198;
    *(uint8_t*)0x7fff001fef35 = t199;
    *(uint8_t*)0x7fff001fef34 = t200;
    *(uint8_t*)0x7fff001fef33 = t201;
    *(uint8_t*)0x7fff001fef32 = t202;
    *(uint8_t*)0x7fff001fef31 = t203;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef7f = t211;
    *(uint8_t*)0x7fff001fef7e = t212;
    *(uint8_t*)0x7fff001fef7d = t213;
    *(uint8_t*)0x7fff001fef7c = t214;
    *(uint8_t*)0x7fff001fef7b = t215;
    *(uint8_t*)0x7fff001fef7a = t216;
    *(uint8_t*)0x7fff001fef79 = t217;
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
    *(uint8_t*)0x7fff001fefbf = t218;
    *(uint8_t*)0x7fff001fefbe = t219;
    *(uint8_t*)0x7fff001fefbd = t220;
    *(uint8_t*)0x7fff001fefbc = t221;
    *(uint8_t*)0x7fff001fefbb = t222;
    *(uint8_t*)0x7fff001fefba = t223;
    *(uint8_t*)0x7fff001fefb9 = t224;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c6402: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180038b3e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180038b4f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180579579: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805795ab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87a88e53fe96a447;

    // 0x1805795ae: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1805795be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87a88e53fe96a448;

    // 0x1805795c5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2836;

    // 0x1805795cf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t225;
    *(uint8_t*)0x7fff001fedb6 = t226;
    *(uint8_t*)0x7fff001fedb5 = t227;
    *(uint8_t*)0x7fff001fedb4 = t228;
    *(uint8_t*)0x7fff001fedb3 = t229;
    *(uint8_t*)0x7fff001fedb2 = t230;
    *(uint8_t*)0x7fff001fedb1 = t231;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1805795d6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t232;
    *(uint8_t*)0x7fff001fedde = t233;
    *(uint8_t*)0x7fff001feddd = t234;
    *(uint8_t*)0x7fff001feddc = t235;
    *(uint8_t*)0x7fff001feddb = t236;
    *(uint8_t*)0x7fff001fedda = t237;
    *(uint8_t*)0x7fff001fedd9 = t238;
    *(uint64_t*)0x7fff001fedd8 = v2864;

    // 0x180579605: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x3d67ba7c70b4f141;

    // 0x18057960b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18057961b: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x3d67ba7c70b4f142;

    // 0x180579625: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x18057963e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t239;
    *(uint8_t*)0x7fff001fed36 = t240;
    *(uint8_t*)0x7fff001fed35 = t241;
    *(uint8_t*)0x7fff001fed34 = t242;
    *(uint8_t*)0x7fff001fed33 = t243;
    *(uint8_t*)0x7fff001fed32 = t244;
    *(uint8_t*)0x7fff001fed31 = t245;
    *(uint64_t*)0x7fff001fed30 = v2974;

    // 0x180579669: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x23204ee560c6dd87;

    // 0x18057966c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18057967d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x23204ee560c6dd88;

    // 0x180579683: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0xe;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0x11;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0x9b;
    *(uint8_t*)0x7fff001feda9 = 0x41;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1805796a1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x1805796ac: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x4;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0xce;
    *(uint8_t*)0x7fff001fed9b = 0x51;
    *(uint8_t*)0x7fff001fed9a = 0x5b;
    *(uint8_t*)0x7fff001fed99 = 0x5f;
    *(uint64_t*)0x7fff001fed98 = v3134;

    // 0x1805796bd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t246;
    *(uint8_t*)0x7fff001fed5e = t247;
    *(uint8_t*)0x7fff001fed5d = t248;
    *(uint8_t*)0x7fff001fed5c = t249;
    *(uint8_t*)0x7fff001fed5b = t250;
    *(uint8_t*)0x7fff001fed5a = t251;
    *(uint8_t*)0x7fff001fed59 = t252;
    *(uint64_t*)0x7fff001fed58 = v3149;

    // 0x1805796c9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3162;

    // 0x1805796d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t253;
    *(uint8_t*)0x7fff001fed4e = t254;
    *(uint8_t*)0x7fff001fed4d = t255;
    *(uint8_t*)0x7fff001fed4c = t256;
    *(uint8_t*)0x7fff001fed4b = t257;
    *(uint8_t*)0x7fff001fed4a = t258;
    *(uint8_t*)0x7fff001fed49 = t259;
    *(uint64_t*)0x7fff001fed48 = v3175;

    // 0x1805796e4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t260;
    *(uint8_t*)0x7fff001fed46 = t261;
    *(uint8_t*)0x7fff001fed45 = t262;
    *(uint8_t*)0x7fff001fed44 = t263;
    *(uint8_t*)0x7fff001fed43 = t264;
    *(uint8_t*)0x7fff001fed42 = t265;
    *(uint8_t*)0x7fff001fed41 = t266;
    *(uint64_t*)0x7fff001fed40 = v3188;

    // 0x1805796f3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t267;
    *(uint8_t*)0x7fff001fed26 = t268;
    *(uint8_t*)0x7fff001fed25 = t269;
    *(uint8_t*)0x7fff001fed24 = t270;
    *(uint8_t*)0x7fff001fed23 = t271;
    *(uint8_t*)0x7fff001fed22 = t272;
    *(uint8_t*)0x7fff001fed21 = t273;
    *(uint64_t*)0x7fff001fed20 = v3201;

    // 0x180579702: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3214;

    // 0x18057970e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t274;
    *(uint8_t*)0x7fff001fed2e = t275;
    *(uint8_t*)0x7fff001fed2d = t276;
    *(uint8_t*)0x7fff001fed2c = t277;
    *(uint8_t*)0x7fff001fed2b = t278;
    *(uint8_t*)0x7fff001fed2a = t279;
    *(uint8_t*)0x7fff001fed29 = t280;
    *(uint64_t*)0x7fff001fed28 = v3227;

    // 0x18057971d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v3240;

    // 0x180579729: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3253;

    // 0x180579738: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t288;
    *(uint8_t*)0x7fff001fedee = t289;
    *(uint8_t*)0x7fff001feded = t290;
    *(uint8_t*)0x7fff001fedec = t291;
    *(uint8_t*)0x7fff001fedeb = t292;
    *(uint8_t*)0x7fff001fedea = t293;
    *(uint8_t*)0x7fff001fede9 = t294;
    *(uint64_t*)0x7fff001fede8 = v3266;

    // 0x180579744: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3279;

    // 0x180579753: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t295;
    *(uint8_t*)0x7fff001fed1e = t296;
    *(uint8_t*)0x7fff001fed1d = t297;
    *(uint8_t*)0x7fff001fed1c = t298;
    *(uint8_t*)0x7fff001fed1b = t299;
    *(uint8_t*)0x7fff001fed1a = t300;
    *(uint8_t*)0x7fff001fed19 = t301;
    *(uint64_t*)0x7fff001fed18 = v3292;

    // 0x18057978b: mov ecx, ebx
    *(bytes<0>*)<sym> = t302;

    // 0x18057979a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3362;

    // 0x1805797a5: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t303;

    // 0x1805797c8: mov edi, r11d
    *(bytes<0>*)<sym> = t303;

    // 0x1805797cb: and edi, r8d
    *(bytes<0>*)<sym> = t304;

    // 0x1805797ce: and eax, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x1805797d1: and r14d, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x1805797e2: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t306;

    // 0x1805797e6: and edx, r8d
    *(bytes<0>*)<sym> = t307;

    // 0x1805797e9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1805797f3: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805797fb: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579802: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18057981b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3401;

    // 0x18057982f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3619;

    // 0x180579833: and r10d, r8d
    *(bytes<0>*)<sym> = t308;

    // 0x180579839: and r9d, r8d
    *(bytes<0>*)<sym> = t308;

    // 0x180579843: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3657;

    // 0x18057984e: add eax, r15d
    *(bytes<0>*)<sym> = t309;

    // 0x180579851: and r15d, r8d
    *(bytes<0>*)<sym> = t310;

    // 0x180579857: cmp edx, r10d
    *(bytes<0>*)<sym> = t311;

    // 0x18057985e: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180579867: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579876: or edx, r13d
    *(bytes<0>*)<sym> = t312;

    // 0x18057987c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057988c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805798a9: add eax, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1805798ae: and r10d, r8d
    *(bytes<0>*)<sym> = t314;

    // 0x1805798b6: and r8d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x1805798d2: xor eax, r14d
    *(bytes<0>*)<sym> = t316;

    // 0x1805798e3: cmp r15d, r10d
    *(bytes<0>*)<sym> = t317;

    // 0x1805798f3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t318;

    // 0x180579904: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579915: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579925: movzx eax, dl
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x180579934: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t321;
    *(uint8_t*)0x7fff001fedc6 = t322;
    *(uint8_t*)0x7fff001fedc5 = t323;
    *(uint8_t*)0x7fff001fedc4 = t324;
    *(uint8_t*)0x7fff001fedc3 = t325;
    *(uint8_t*)0x7fff001fedc2 = t326;
    *(uint8_t*)0x7fff001fedc1 = t327;
    *(uint64_t*)0x7fff001fedc0 = v4101;

    // 0x180579946: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fed0f = t321;
    *(uint8_t*)0x7fff001fed0e = t322;
    *(uint8_t*)0x7fff001fed0d = t323;
    *(uint8_t*)0x7fff001fed0c = t324;
    *(uint8_t*)0x7fff001fed0b = t325;
    *(uint8_t*)0x7fff001fed0a = t326;
    *(uint8_t*)0x7fff001fed09 = t327;
    *(uint64_t*)0x7fff001fed08 = v4101;

    // 0x1805799ba: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v4223;

    // 0x180579a13: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4318;

    // 0x180579a1c: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579a27: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579a53: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579a5b: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579a6c: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180579ab1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4607;

    // 0x180579ab5: mov byte ptr [rdx + r12], cl
    *(uint8_t*)0x7fff001ff04f = 0x0;

    // 0x180579bce: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4937;

    // 0x180579d21: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x6e;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0x5f;
    *(uint8_t*)0x7fff001feddb = 0x14;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0x8b;
    *(uint64_t*)0x7fff001fedd8 = v5320;

    // 0x180579d76: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf93b995a2fd9b70a;

    // 0x180579dae: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5485;

    // 0x180579e4e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5671;

    // 0x180579e59: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x77;
    *(uint8_t*)0x7fff001fed6e = 0xd5;
    *(uint8_t*)0x7fff001fed6d = 0xbf;
    *(uint8_t*)0x7fff001fed6c = 0xdf;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x6b;
    *(uint8_t*)0x7fff001fed69 = 0xdf;
    *(uint64_t*)0x7fff001fed68 = v5688;

    // 0x180579e96: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5750;

    // 0x180579eb4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xc1;
    *(uint8_t*)0x7fff001fed76 = 0x7c;
    *(uint8_t*)0x7fff001fed75 = 0xc5;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0xb5;
    *(uint64_t*)0x7fff001fed70 = v5790;

    // 0x180579ecc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5814;

    // 0x180579fdc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6140;

    // 0x180579fe7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xb5;
    *(uint8_t*)0x7fff001fed7d = 0xdf;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xde;
    *(uint8_t*)0x7fff001fed79 = 0x69;
    *(uint64_t*)0x7fff001fed78 = v6157;

    // 0x18057a01d: mov qword ptr [r12 + rcx], r8
    *(uint8_t*)0x7fff001ff027 = t328;
    *(uint8_t*)0x7fff001ff026 = t329;
    *(uint8_t*)0x7fff001ff025 = t330;
    *(uint8_t*)0x7fff001ff024 = t331;
    *(uint8_t*)0x7fff001ff023 = t332;
    *(uint8_t*)0x7fff001ff022 = t333;
    *(uint8_t*)0x7fff001ff021 = t334;
    *(uint64_t*)0x7fff001ff020 = v5066;

    // 0x18057a03b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb7;
    *(uint8_t*)0x7fff001fed86 = 0x7b;
    *(uint8_t*)0x7fff001fed85 = 0xf0;
    *(uint8_t*)0x7fff001fed84 = 0x6d;
    *(uint8_t*)0x7fff001fed83 = 0xf4;
    *(uint8_t*)0x7fff001fed82 = 0xc2;
    *(uint8_t*)0x7fff001fed81 = 0x79;
    *(uint64_t*)0x7fff001fed80 = v6259;

    // 0x18057a052: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6283;

    // 0x18057a085: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xb5;
    *(uint8_t*)0x7fff001fede6 = 0xeb;
    *(uint8_t*)0x7fff001fede5 = 0x7a;
    *(uint8_t*)0x7fff001fede4 = 0x92;
    *(uint8_t*)0x7fff001fede3 = 0xb3;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v6354;

    // 0x18057a08f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xdc;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x97;
    *(uint8_t*)0x7fff001fed94 = 0xb;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0x20;
    *(uint8_t*)0x7fff001fed91 = 0x4d;
    *(uint64_t*)0x7fff001fed90 = v6138;

    // 0x18057a180: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6644;

    // 0x18057a1cc: cmp r14, rax
    *(bytes<0>*)<sym> = 0x46a5f9d7a6d52136;

    // 0x18057a240: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xb0;
    *(uint8_t*)0x7fff001fee1e = 0x29;
    *(uint8_t*)0x7fff001fee1d = 0xb9;
    *(uint8_t*)0x7fff001fee1c = 0x16;
    *(uint8_t*)0x7fff001fee1b = 0x27;
    *(uint8_t*)0x7fff001fee1a = 0x2d;
    *(uint8_t*)0x7fff001fee19 = 0xba;
    *(uint64_t*)0x7fff001fee18 = v6891;

    // 0x18057a260: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6924;

    // 0x18057a2a1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t335;
    *(uint8_t*)0x7fff001fedee = t336;
    *(uint8_t*)0x7fff001feded = t337;
    *(uint8_t*)0x7fff001fedec = t338;
    *(uint8_t*)0x7fff001fedeb = t339;
    *(uint8_t*)0x7fff001fedea = t340;
    *(uint8_t*)0x7fff001fede9 = t341;
    *(uint64_t*)0x7fff001fede8 = v7041;

    // 0x18057a2ae: mov edx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x18057a39a: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0xb9;
    *(uint8_t*)0x7fff001fee44 = 0x16;
    *(uint8_t*)0x7fff001fee43 = 0x27;
    *(uint8_t*)0x7fff001fee42 = 0x2d;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v7362;

    // 0x18057a3a1: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t343;
    *(uint8_t*)0x7fff001fee7e = t344;
    *(uint8_t*)0x7fff001fee7d = t345;
    *(uint8_t*)0x7fff001fee7c = t346;
    *(uint8_t*)0x7fff001fee7b = t347;
    *(uint8_t*)0x7fff001fee7a = t348;
    *(uint8_t*)0x7fff001fee79 = t349;
    *(uint64_t*)0x7fff001fee78 = v7375;

    // 0x18057a3a5: mov qword ptr [rbx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7331;

    // 0x18057a3a9: mov qword ptr [rbx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v7323;

    // 0x18057a3cd: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t357;
    *(uint8_t*)0x7fff001fef0e = t358;
    *(uint8_t*)0x7fff001fef0d = t359;
    *(uint8_t*)0x7fff001fef0c = t360;
    *(uint8_t*)0x7fff001fef0b = t361;
    *(uint8_t*)0x7fff001fef0a = t362;
    *(uint8_t*)0x7fff001fef09 = t363;
    *(uint64_t*)0x7fff001fef08 = v7448;

    // 0x18057a419: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t364;
    *(uint8_t*)0x7fff001fef7e = t365;
    *(uint8_t*)0x7fff001fef7d = t366;
    *(uint8_t*)0x7fff001fef7c = t367;
    *(uint8_t*)0x7fff001fef7b = t368;
    *(uint8_t*)0x7fff001fef7a = t369;
    *(uint8_t*)0x7fff001fef79 = t370;
    *(uint64_t*)0x7fff001fef78 = v7527;

    // 0x18057a476: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v7658;

    // 0x18057a500: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v7809;

    // 0x18057a53b: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7872;

    // 0x18039ba77: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x18039ba7c;

    // 0x18039ba84: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x18039ba89;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t385;
    *(uint8_t*)0x7fff001feff6 = t386;
    *(uint8_t*)0x7fff001feff5 = t387;
    *(uint8_t*)0x7fff001feff4 = t388;
    *(uint8_t*)0x7fff001feff3 = t389;
    *(uint8_t*)0x7fff001feff2 = t390;
    *(uint8_t*)0x7fff001feff1 = t391;
    *(uint64_t*)0x7fff001feff0 = v8137;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t392;
    *(uint8_t*)0x7fff001fefee = t393;
    *(uint8_t*)0x7fff001fefed = t394;
    *(uint8_t*)0x7fff001fefec = t395;
    *(uint8_t*)0x7fff001fefeb = t396;
    *(uint8_t*)0x7fff001fefea = t397;
    *(uint8_t*)0x7fff001fefe9 = t398;
    *(uint64_t*)0x7fff001fefe8 = v8141;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t399;
    *(uint8_t*)0x7fff001fefe6 = t400;
    *(uint8_t*)0x7fff001fefe5 = t401;
    *(uint8_t*)0x7fff001fefe4 = t402;
    *(uint8_t*)0x7fff001fefe3 = t403;
    *(uint8_t*)0x7fff001fefe2 = t404;
    *(uint8_t*)0x7fff001fefe1 = t405;
    *(uint64_t*)0x7fff001fefe0 = v8161;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8151;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t406;
    *(uint8_t*)0x7fff001fefd6 = t407;
    *(uint8_t*)0x7fff001fefd5 = t408;
    *(uint8_t*)0x7fff001fefd4 = t409;
    *(uint8_t*)0x7fff001fefd3 = t410;
    *(uint8_t*)0x7fff001fefd2 = t411;
    *(uint8_t*)0x7fff001fefd1 = t412;
    *(uint64_t*)0x7fff001fefd0 = v8157;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t413;
    *(uint8_t*)0x7fff001fefce = t414;
    *(uint8_t*)0x7fff001fefcd = t415;
    *(uint8_t*)0x7fff001fefcc = t416;
    *(uint8_t*)0x7fff001fefcb = t417;
    *(uint8_t*)0x7fff001fefca = t418;
    *(uint8_t*)0x7fff001fefc9 = t419;
    *(uint64_t*)0x7fff001fefc8 = v8115;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t420;
    *(uint8_t*)0x7fff001fefc6 = t421;
    *(uint8_t*)0x7fff001fefc5 = t422;
    *(uint8_t*)0x7fff001fefc4 = t423;
    *(uint8_t*)0x7fff001fefc3 = t424;
    *(uint8_t*)0x7fff001fefc2 = t425;
    *(uint8_t*)0x7fff001fefc1 = t426;
    *(uint64_t*)0x7fff001fefc0 = v8171;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t427;
    *(uint8_t*)0x7fff001fefbe = t428;
    *(uint8_t*)0x7fff001fefbd = t429;
    *(uint8_t*)0x7fff001fefbc = t430;
    *(uint8_t*)0x7fff001fefbb = t431;
    *(uint8_t*)0x7fff001fefba = t432;
    *(uint8_t*)0x7fff001fefb9 = t433;
    *(uint64_t*)0x7fff001fefb8 = v8149;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8303;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8303;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v8297;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8402;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t441;
    *(uint8_t*)0x7fff001fef86 = t442;
    *(uint8_t*)0x7fff001fef85 = t443;
    *(uint8_t*)0x7fff001fef84 = t444;
    *(uint8_t*)0x7fff001fef83 = t445;
    *(uint8_t*)0x7fff001fef82 = t446;
    *(uint8_t*)0x7fff001fef81 = t447;
    *(uint64_t*)0x7fff001fef80 = v8299;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t449;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t450;
    *(uint8_t*)0x7fff001fefae = t451;
    *(uint8_t*)0x7fff001fefad = t452;
    *(uint8_t*)0x7fff001fefac = t453;
    *(uint8_t*)0x7fff001fefab = t454;
    *(uint8_t*)0x7fff001fefaa = t455;
    *(uint8_t*)0x7fff001fefa9 = t456;
    *(uint64_t*)0x7fff001fefa8 = v8421;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t458;
    *(uint8_t*)0x7fff001fefa6 = t459;
    *(uint8_t*)0x7fff001fefa5 = t460;
    *(uint8_t*)0x7fff001fefa4 = t461;
    *(uint8_t*)0x7fff001fefa3 = t462;
    *(uint8_t*)0x7fff001fefa2 = t463;
    *(uint8_t*)0x7fff001fefa1 = t464;
    *(uint64_t*)0x7fff001fefa0 = v8143;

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
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;
```
