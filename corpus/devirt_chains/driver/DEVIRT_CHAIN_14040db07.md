# Devirtualized pseudocode — chain driver_14040db07

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040db07` |
| seed | `0x613605e5323253c8` |
| insns_emulated | `3877` |
| expected_insns | `1186` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x90460cb12896ceab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1140 |
| raw mem_writes | 6594 |
| stmts after lifting | 2620 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x90460cb12896ba5d
   rcx = 0xeae625f85a037608
   rdx = 0x524516c6350c1014
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x90460cb12896cead
```

## CSE common sub-expressions

```
    t1 = (v3357 ^ v3355)
    t2 = (v3359 * v3355)
    t3 = (v3370 >> 0x3c)
    t4 = (v3379 >> 0x20)
    t5 = (v3381 >> (zext<64>(extract<7:0>(v3372)) & 0x3f))
    t6 = (v3388 ^ v3366)
    t7 = (v3395 * v3355)
    t8 = (v3408 ^ v3406)
    t9 = (v3410 * v3406)
   t10 = (v3421 >> 0x3c)
   t11 = (v3430 >> 0x20)
   t12 = (v3432 >> (zext<64>(extract<7:0>(v3423)) & 0x3f))
   t13 = (v3439 ^ v3417)
   t14 = (v3446 * v3406)
   t15 = zext<?>(v3457)
   t16 = zext<?>(v3460)
   t17 = (v3402 ^ v3453)
   t18 = (v3486 ^ v3479)
   t19 = concat(0x0, ((v3500 == 0) ? 0x1 : 0x0))
   t20 = (v3528 ^ v3526)
   t21 = (v3541 * v3526)
   t22 = (v3552 >> 0x3c)
   t23 = (v3561 >> 0x20)
   t24 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t25 = (v3570 ^ v3548)
   t26 = (v3577 * v3526)
   t27 = (v3584 ^ v3453)
   t28 = (v3606 ^ v3588)
   t29 = concat(0x0, ((v3620 == 0) ? 0x1 : 0x0))
   t30 = (v3648 ^ v3646)
   t31 = (v3650 * v3646)
   t32 = (v3661 >> 0x3c)
   t33 = (v3670 >> 0x20)
   t34 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t35 = (v3679 ^ v3657)
   t36 = (v3686 * v3646)
   t37 = (v3693 ^ v3453)
   t38 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3726 == 0) ? 0x1 : 0x0))
   t40 = (v4119 * v4282)
   t41 = (v4234 * v4282)
   t42 = (v4274 * v4282)
   t43 = concat(extract<63:8>(v4282), 0x0)
   t44 = (v4367 | v3513)
   t45 = (v4374 | v3633)
   t46 = (v4395 * v4388)
   t47 = (v4401 + v4397)
   t48 = (v4411 * v4388)
   t49 = (v4403 * v2055)
   t50 = (v4434 + v4413)
   t51 = (v4436 * v2403)
   t52 = (v4717 + v4284)
   t53 = (v4725 - v4733)
   t54 = (v4745 + v4737)
   t55 = (v4851 + v4299)
   t56 = (v4859 - v4867)
   t57 = (v4879 + v4871)
   t58 = (v4981 + v4303)
   t59 = (v4989 - v4997)
   t60 = (v5009 + v5001)
   t61 = (v5716 | v3495)
   t62 = concat(0x0, ((v5723 == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, (0x1 & ((v5723 == 1) ? 0x1 : 0x0)))
   t64 = (v5770 ^ v5768)
   t65 = (v5772 * v5768)
   t66 = (v5783 >> 0x3c)
   t67 = (v5792 >> 0x20)
   t68 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t69 = zext<?>(v5809)
   t70 = zext<?>(v5814)
   t71 = (v5801 ^ v5779)
   t72 = (v5833 * v5768)
   t73 = (v5840 ^ v3453)
   t74 = (v5862 - v5674)
   t75 = (v5864 - v5712)
   t76 = (v5920 + v5872)
   t77 = (v5922 * v5815)
   t78 = (v5712 + v5948)
   t79 = (v5960 - v5948)
   t80 = (v5968 + v5674)
   t81 = (v5980 - v5978)
   t82 = (v6004 + v5996)
   t83 = (v6036 - v6028)
   t84 = (v6046 + v5968)
   t85 = (v6078 + v6070)
   t86 = (v6141 * v6143)
   t87 = (v6194 - v6165)
   t88 = (v6196 + v6204)
   t89 = (v6220 - v6165)
   t90 = (v6224 - v6214)
   t91 = (v6240 + v6232)
   t92 = (v6161 + v6214)
   t93 = (v6149 - v6276)
   t94 = -(v6165)
   t95 = (v6145 - v6165)
   t96 = (v6165 + v6214)
   t97 = (v6292 - v6214)
   t98 = (v6300 - v6214)
   t99 = (v6242 * v5815)
  t100 = (v6308 + v6332)
  t101 = (v6316 - v6332)
  t102 = (v6284 - v6332)
  t103 = (v6324 - v6332)
  t104 = (v6716 - v6729)
  t105 = (v6725 - v6729)
  t106 = (v6753 - v6729)
  t107 = (v6729 + v6741)
  t108 = (v6745 - v6741)
  t109 = (v6755 - v6741)
  t110 = (v6741 + v6532)
  t111 = (v6795 - v6787)
  t112 = (v6771 * v6805)
  t113 = (v6763 + v6807)
  t114 = (v6779 - v6807)
  t115 = (v6797 - v6807)
  t116 = (v6186 - v6900)
  t117 = (v6902 + v6910)
  t118 = (v6922 - v6900)
  t119 = (v6930 - v6926)
  t120 = (v6946 + v6938)
  t121 = (v6948 * v6805)
  t122 = (v6956 + v6926)
  t123 = (v6968 | v6739)
  t124 = (v6900 + v6960)
  t125 = -(v6960)
  t126 = zext<?>(v7064)
  t127 = zext<?>(v7072)
  t128 = (v7087 * v7097)
  t129 = zext<?>(v7149)
  t130 = (v7164 >> 0x1c)
  t131 = zext<?>(v7191)
  t132 = zext<?>(v7194)
  t133 = concat(0x0, (((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7236)
  t136 = zext<?>(v7247)
  t137 = zext<?>(v7255)
  t138 = zext<?>(v7264)
  t139 = zext<?>(v7273)
  t140 = (v7265 << 0x1c)
  t141 = (v7295 >> 0x38)
  t142 = concat(0x0, extract<7:0>(v7297))
  t143 = concat(0x0, (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7330)
  t145 = concat(extract<63:8>(v7331), ((v7344 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0)))
  t148 = concat(extract<63:8>(v7331), (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7389)
  t150 = zext<?>(v7398)
  t151 = concat(0x24ecec22787276, ((v7412 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (extract<7:0>(v7297) + (((((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))))
  t153 = concat(0x0, ((((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0) & ((v7412 == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, (((((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0) & ((v7412 == 1) ? 0x1 : 0x0)) | (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0x0, ((((((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0) & ((v7412 == 1) ? 0x1 : 0x0)) | (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297)))
  t156 = concat(0x0, ((extract<7:0>(v7297) + (((((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))) - ((((((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0) & ((v7412 == 1) ? 0x1 : 0x0)) | (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297))))
  t157 = (v7464 & v7288)
  t158 = zext<?>(v7474)
  t159 = (v7475 << 0x38)
  t160 = (v7466 | v7477)
  t161 = zext<?>(v7497)
  t162 = zext<?>(v7505)
  t163 = zext<?>(v7510)
  t164 = (v6970 | v3168)
  t165 = (v7526 - v7484)
  t166 = (v7519 * v7528)
  t167 = (v7484 + v7536)
  t168 = zext<?>(v7561)
  t169 = zext<?>(v7564)
  t170 = zext<?>(v7572)
  t171 = zext<?>(v7580)
  t172 = (v7597 >> 0x1d)
  t173 = zext<?>(v7606)
  t174 = zext<?>(v7609)
  t175 = zext<?>(v7617)
  t176 = zext<?>(v7620)
  t177 = concat(0x0, (((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7672)
  t179 = zext<?>(v7688)
  t180 = zext<?>(v7697)
  t181 = (v7689 << 0x1d)
  t182 = (v7581 | v7705)
  t183 = (v7726 >> 0x3a)
  t184 = concat(0x0, extract<7:0>(v7728))
  t185 = concat(extract<63:8>(v7610), 0x0)
  t186 = concat(0x0, (((~(v7787) & ~(v7791)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7795)
  t188 = zext<?>(v7804)
  t189 = concat(extract<63:8>(v7805), ((v7818 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, ((((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0) & ((v7818 == 1) ? 0x1 : 0x0)))
  t191 = concat(0x0, (((((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0) & ((v7818 == 1) ? 0x1 : 0x0)) | (((~(v7787) & ~(v7791)) == 1) ? 0x1 : 0x0)))
  t192 = concat(0x0, ((((((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0) & ((v7818 == 1) ? 0x1 : 0x0)) | (((~(v7787) & ~(v7791)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7728)))
  t193 = concat(0x0, (extract<7:0>(v7728) - ((((((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0) & ((v7818 == 1) ? 0x1 : 0x0)) | (((~(v7787) & ~(v7791)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7728))))
  t194 = (v7868 & v7712)
  t195 = zext<?>(v7878)
  t196 = (v7879 << 0x3a)
  t197 = (v7870 - v7551)
  t198 = (v7888 + v7881)
  t199 = (v7528 - v7912)
  t200 = (v7928 * v4537)
  t201 = (v7930 - v7551)
  t202 = (v7997 + v8112)
  t203 = (v8120 * v8112)
  t204 = (v8122 + v7997)
  t205 = (v8126 - v8116)
  t206 = (v8134 * v8142)
  t207 = (v8114 - v8116)
  t208 = (v8148 - v8144)
  t209 = (v8116 + v8170)
  t210 = (v8178 + v8144)
  t211 = (v7997 + v4563)
  t212 = (v8241 * v8226)
  t213 = (v8248 + v8170)
  t214 = (v8304 - v8298)
  t215 = (v8320 * v7097)
  t216 = (v8328 + v8312)
  t217 = zext<?>(v8353)
  t218 = zext<?>(v8356)
  t219 = zext<?>(v8364)
  t220 = (v8351 + v8373)
  t221 = (v8375 - v8365)
  t222 = (v8377 & v8413)
  t223 = (v8422 >> 0x22)
  t224 = (v8351 >> 0x21)
  t225 = zext<?>(v8438)
  t226 = zext<?>(v8454)
  t227 = (v8379 & v8413)
  t228 = zext<?>(v8478)
  t229 = zext<?>(v8487)
  t230 = (v8488 << 0x22)
  t231 = (v8496 | v8463)
  t232 = (v8510 * v8503)
  t233 = (v8503 - v8405)
  t234 = (v8512 - v8405)
  t235 = -(v8405)
  t236 = (v8405 + v8524)
  t237 = (v8528 - v8524)
  t238 = (v8538 - v8524)
  t239 = (v8524 + v8401)
  t240 = (v8578 - v8570)
  t241 = (v8554 * v8142)
  t242 = (v8546 + v8588)
  t243 = (v8600 - v8588)
  t244 = (v8580 - v8588)
  t245 = (v8695 - v8687)
  t246 = (v8705 + v8697)
  t247 = (v8707 * v8142)
  t248 = (v8715 + v8687)
  t249 = (v8729 - v8721)
  t250 = (v8721 + v4459)
  t251 = (v8747 + v8739)
  t252 = (v8842 * v8719)
  t253 = (v8832 - v8850)
  t254 = (v8862 + v8854)
  t255 = (v8884 + v8876)
  t256 = (v8906 + v8898)
  t257 = (v8936 + v8850)
  t258 = (v8976 + v8968)
  t259 = (v8978 + v6122)
  t260 = (v9160 * v9158)
  t261 = (v9166 >> 0x20)
  t262 = (v9175 >> 0x3c)
  t263 = (v9168 >> (zext<64>(extract<7:0>(v9177)) & 0x3f))
  t264 = (v9184 ^ v9162)
  t265 = (v9191 * v9158)
  t266 = (v9198 ^ v9076)
  t267 = (v9222 * v9202)
  t268 = (v9228 ^ v9076)
  t269 = (v9230 ^ v9224)
  t270 = (v9202 * v9156)
  t271 = (v9248 - v9244)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<31:0>(v3353)
  t357 = (v3457 >> 0x1f)
  t358 = extract<63:56>(v3461)
  t359 = extract<55:48>(v3461)
  t360 = extract<47:40>(v3461)
  t361 = extract<39:32>(v3461)
  t362 = extract<31:24>(v3460)
  t363 = extract<23:16>(v3460)
  t364 = extract<15:8>(v3460)
  t365 = extract<63:56>(v3495)
  t366 = extract<55:48>(v3495)
  t367 = extract<47:40>(v3495)
  t368 = extract<39:32>(v3495)
  t369 = extract<31:24>(v3495)
  t370 = extract<23:16>(v3495)
  t371 = extract<15:8>(v3495)
  t372 = extract<63:56>(v3353)
  t373 = extract<55:48>(v3353)
  t374 = extract<47:40>(v3353)
  t375 = extract<39:32>(v3353)
  t376 = extract<31:24>(v3353)
  t377 = extract<23:16>(v3353)
  t378 = extract<15:8>(v3353)
  t379 = extract<63:56>(v3453)
  t380 = extract<55:48>(v3453)
  t381 = extract<47:40>(v3453)
  t382 = extract<39:32>(v3453)
  t383 = extract<31:24>(v3453)
  t384 = extract<23:16>(v3453)
  t385 = extract<15:8>(v3453)
  t386 = extract<63:56>(v3615)
  t387 = extract<55:48>(v3615)
  t388 = extract<47:40>(v3615)
  t389 = extract<39:32>(v3615)
  t390 = extract<31:24>(v3615)
  t391 = extract<23:16>(v3615)
  t392 = extract<15:8>(v3615)
  t393 = (v3697 - v3704)
  t394 = extract<63:56>(v4284)
  t395 = extract<55:48>(v4284)
  t396 = extract<47:40>(v4284)
  t397 = extract<39:32>(v4284)
  t398 = extract<31:24>(v4284)
  t399 = extract<23:16>(v4284)
  t400 = extract<15:8>(v4284)
  t401 = extract<63:56>(v4419)
  t402 = extract<55:48>(v4419)
  t403 = extract<47:40>(v4419)
  t404 = extract<39:32>(v4419)
  t405 = extract<31:24>(v4419)
  t406 = extract<23:16>(v4419)
  t407 = extract<15:8>(v4419)
  t408 = extract<63:56>(v4444)
  t409 = extract<55:48>(v4444)
  t410 = extract<47:40>(v4444)
  t411 = extract<39:32>(v4444)
  t412 = extract<31:24>(v4444)
  t413 = extract<23:16>(v4444)
  t414 = extract<15:8>(v4444)
  t415 = extract<63:56>(v4472)
  t416 = extract<55:48>(v4472)
  t417 = extract<47:40>(v4472)
  t418 = extract<39:32>(v4472)
  t419 = extract<31:24>(v4472)
  t420 = extract<23:16>(v4472)
  t421 = extract<15:8>(v4472)
  t422 = extract<63:56>(v4485)
  t423 = extract<55:48>(v4485)
  t424 = extract<47:40>(v4485)
  t425 = extract<39:32>(v4485)
  t426 = extract<31:24>(v4485)
  t427 = extract<23:16>(v4485)
  t428 = extract<15:8>(v4485)
  t429 = extract<63:56>(v4511)
  t430 = extract<55:48>(v4511)
  t431 = extract<47:40>(v4511)
  t432 = extract<39:32>(v4511)
  t433 = extract<31:24>(v4511)
  t434 = extract<23:16>(v4511)
  t435 = extract<15:8>(v4511)
  t436 = extract<63:56>(v4524)
  t437 = extract<55:48>(v4524)
  t438 = extract<47:40>(v4524)
  t439 = extract<39:32>(v4524)
  t440 = extract<31:24>(v4524)
  t441 = extract<23:16>(v4524)
  t442 = extract<15:8>(v4524)
  t443 = extract<63:56>(v4537)
  t444 = extract<55:48>(v4537)
  t445 = extract<47:40>(v4537)
  t446 = extract<39:32>(v4537)
  t447 = extract<31:24>(v4537)
  t448 = extract<23:16>(v4537)
  t449 = extract<15:8>(v4537)
  t450 = extract<63:56>(v4550)
  t451 = extract<55:48>(v4550)
  t452 = extract<47:40>(v4550)
  t453 = extract<39:32>(v4550)
  t454 = extract<31:24>(v4550)
  t455 = extract<23:16>(v4550)
  t456 = extract<15:8>(v4550)
  t457 = extract<63:56>(v4563)
  t458 = extract<55:48>(v4563)
  t459 = extract<47:40>(v4563)
  t460 = extract<39:32>(v4563)
  t461 = extract<31:24>(v4563)
  t462 = extract<23:16>(v4563)
  t463 = extract<15:8>(v4563)
  t464 = extract<63:56>(v4576)
  t465 = extract<55:48>(v4576)
  t466 = extract<47:40>(v4576)
  t467 = extract<39:32>(v4576)
  t468 = extract<31:24>(v4576)
  t469 = extract<23:16>(v4576)
  t470 = extract<15:8>(v4576)
  t471 = (0x1 & ((v5723 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v5808)
  t473 = (extract<31:0>(v5812) & v5809)
  t474 = extract<63:56>(v5815)
  t475 = extract<55:48>(v5815)
  t476 = extract<47:40>(v5815)
  t477 = extract<39:32>(v5815)
  t478 = extract<31:24>(v5814)
  t479 = extract<23:16>(v5814)
  t480 = extract<15:8>(v5814)
  t481 = extract<63:56>(v5844)
  t482 = extract<55:48>(v5844)
  t483 = extract<47:40>(v5844)
  t484 = extract<39:32>(v5844)
  t485 = extract<31:24>(v5844)
  t486 = extract<23:16>(v5844)
  t487 = extract<15:8>(v5844)
  t488 = extract<63:56>(v6122)
  t489 = extract<55:48>(v6122)
  t490 = extract<47:40>(v6122)
  t491 = extract<39:32>(v6122)
  t492 = extract<31:24>(v6122)
  t493 = extract<23:16>(v6122)
  t494 = extract<15:8>(v6122)
  t495 = extract<63:56>(v6426)
  t496 = extract<55:48>(v6426)
  t497 = extract<47:40>(v6426)
  t498 = extract<39:32>(v6426)
  t499 = extract<31:24>(v6426)
  t500 = extract<23:16>(v6426)
  t501 = extract<15:8>(v6426)
  t502 = extract<63:56>(v6881)
  t503 = extract<55:48>(v6881)
  t504 = extract<47:40>(v6881)
  t505 = extract<39:32>(v6881)
  t506 = extract<31:24>(v6881)
  t507 = extract<23:16>(v6881)
  t508 = extract<15:8>(v6881)
  t509 = extract<63:56>(v6981)
  t510 = extract<55:48>(v6981)
  t511 = extract<47:40>(v6981)
  t512 = extract<39:32>(v6981)
  t513 = extract<31:24>(v6981)
  t514 = extract<23:16>(v6981)
  t515 = extract<15:8>(v6981)
  t516 = extract<63:56>(v7039)
  t517 = extract<55:48>(v7039)
  t518 = extract<47:40>(v7039)
  t519 = extract<39:32>(v7039)
  t520 = extract<31:24>(v7039)
  t521 = extract<23:16>(v7039)
  t522 = extract<15:8>(v7039)
  t523 = extract<31:0>(v7062)
  t524 = extract<63:56>(v7097)
  t525 = extract<55:48>(v7097)
  t526 = extract<47:40>(v7097)
  t527 = extract<39:32>(v7097)
  t528 = extract<31:24>(v7097)
  t529 = extract<23:16>(v7097)
  t530 = extract<15:8>(v7097)
  t531 = extract<63:56>(v7119)
  t532 = extract<55:48>(v7119)
  t533 = extract<47:40>(v7119)
  t534 = extract<39:32>(v7119)
  t535 = extract<31:24>(v7119)
  t536 = extract<23:16>(v7119)
  t537 = extract<15:8>(v7119)
  t538 = (v7072 & 0xfffffff)
  t539 = extract<31:0>(v7166)
  t540 = -(v7149)
  t541 = (v7191 + extract<31:0>(v7217))
  t542 = (v7236 & 0xfffffff)
  t543 = (v7236 - v7194)
  t544 = (v7255 - extract<31:0>(v7234))
  t545 = (0xfffffff & v7264)
  t546 = -(v7247)
  t547 = (extract<31:0>(v7166) + extract<31:0>(v7217))
  t548 = (v7330 & 0xfffffff)
  t549 = (v7273 - v7247)
  t550 = (v7194 + extract<31:0>(v7234))
  t551 = -(v7389)
  t552 = (v7398 & 0xfffffff)
  t553 = ((extract<7:0>(v7297) + (((((~(v7211) & ~(v7215)) == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)) | (((~(v7322) & ~(v7326)) == 1) ? 0x1 : 0x0))) - ((((((~(v7228) & ~(v7232)) == 1) ? 0x1 : 0x0) & ((v7412 == 1) ? 0x1 : 0x0)) | (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297)))
  t554 = zext<?>(v7473)
  t555 = extract<31:0>(v7495)
  t556 = (v7505 - v7497)
  t557 = extract<63:56>(v7536)
  t558 = extract<55:48>(v7536)
  t559 = extract<47:40>(v7536)
  t560 = extract<39:32>(v7536)
  t561 = extract<31:24>(v7536)
  t562 = extract<23:16>(v7536)
  t563 = extract<15:8>(v7536)
  t564 = (v7561 & 0x1fffffff)
  t565 = (v7505 & 0x1fffffff)
  t566 = (v7510 & 0x1fffffff)
  t567 = extract<31:0>(v7599)
  t568 = (v7606 & 0x1fffffff)
  t569 = (v7580 - v7572)
  t570 = (v7617 & 0x1fffffff)
  t571 = -(extract<31:0>(v7660))
  t572 = (0x1fffffff & v7688)
  t573 = (v7697 - v7672)
  t574 = (v7620 + extract<31:0>(v7660))
  t575 = -(v7795)
  t576 = (v7804 & 0x1fffffff)
  t577 = (extract<7:0>(v7728) - ((((((~(v7654) & ~(v7658)) == 1) ? 0x1 : 0x0) & ((v7818 == 1) ? 0x1 : 0x0)) | (((~(v7787) & ~(v7791)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7728)))
  t578 = zext<?>(v7877)
  t579 = extract<63:56>(v8023)
  t580 = extract<55:48>(v8023)
  t581 = extract<47:40>(v8023)
  t582 = extract<39:32>(v8023)
  t583 = extract<31:24>(v8023)
  t584 = extract<23:16>(v8023)
  t585 = extract<15:8>(v8023)
  t586 = extract<63:56>(v8036)
  t587 = extract<55:48>(v8036)
  t588 = extract<47:40>(v8036)
  t589 = extract<39:32>(v8036)
  t590 = extract<31:24>(v8036)
  t591 = extract<23:16>(v8036)
  t592 = extract<15:8>(v8036)
  t593 = extract<63:56>(v8049)
  t594 = extract<55:48>(v8049)
  t595 = extract<47:40>(v8049)
  t596 = extract<39:32>(v8049)
  t597 = extract<31:24>(v8049)
  t598 = extract<23:16>(v8049)
  t599 = extract<15:8>(v8049)
  t600 = extract<63:56>(v8062)
  t601 = extract<55:48>(v8062)
  t602 = extract<47:40>(v8062)
  t603 = extract<39:32>(v8062)
  t604 = extract<31:24>(v8062)
  t605 = extract<23:16>(v8062)
  t606 = extract<15:8>(v8062)
  t607 = extract<63:56>(v8075)
  t608 = extract<55:48>(v8075)
  t609 = extract<47:40>(v8075)
  t610 = extract<39:32>(v8075)
  t611 = extract<31:24>(v8075)
  t612 = extract<23:16>(v8075)
  t613 = extract<15:8>(v8075)
  t614 = extract<63:56>(v7978)
  t615 = extract<55:48>(v7978)
  t616 = extract<47:40>(v7978)
  t617 = extract<39:32>(v7978)
  t618 = extract<31:24>(v7978)
  t619 = extract<23:16>(v7978)
  t620 = extract<15:8>(v7978)
  t621 = extract<63:56>(v8194)
  t622 = extract<55:48>(v8194)
  t623 = extract<47:40>(v8194)
  t624 = extract<39:32>(v8194)
  t625 = extract<31:24>(v8194)
  t626 = extract<23:16>(v8194)
  t627 = extract<15:8>(v8194)
  t628 = extract<63:56>(v8213)
  t629 = extract<55:48>(v8213)
  t630 = extract<47:40>(v8213)
  t631 = extract<39:32>(v8213)
  t632 = extract<31:24>(v8213)
  t633 = extract<23:16>(v8213)
  t634 = extract<15:8>(v8213)
  t635 = extract<63:56>(v8252)
  t636 = extract<55:48>(v8252)
  t637 = extract<47:40>(v8252)
  t638 = extract<39:32>(v8252)
  t639 = extract<31:24>(v8252)
  t640 = extract<23:16>(v8252)
  t641 = extract<15:8>(v8252)
  t642 = extract<63:56>(v8271)
  t643 = extract<55:48>(v8271)
  t644 = extract<47:40>(v8271)
  t645 = extract<39:32>(v8271)
  t646 = extract<31:24>(v8271)
  t647 = extract<23:16>(v8271)
  t648 = extract<15:8>(v8271)
  t649 = extract<63:56>(v8332)
  t650 = extract<55:48>(v8332)
  t651 = extract<47:40>(v8332)
  t652 = extract<39:32>(v8332)
  t653 = extract<31:24>(v8332)
  t654 = extract<23:16>(v8332)
  t655 = extract<15:8>(v8332)
  t656 = extract<31:0>(v8351)
  t657 = (v8353 & 0x350c1014)
  t658 = (v8356 + v8356)
  t659 = (extract<31:0>(v8431) & 0x29228b63)
  t660 = (v8415 - v8373)
  t661 = (extract<31:0>(v8424) + zext<?>(v8448))
  t662 = (v8415 - v8463)
  t663 = (v8454 - (v8438 + zext<?>(v8472)))
  t664 = (v8478 + 0x149145b1)
  t665 = extract<63:56>(v8642)
  t666 = extract<55:48>(v8642)
  t667 = extract<47:40>(v8642)
  t668 = extract<39:32>(v8642)
  t669 = extract<31:24>(v8642)
  t670 = extract<23:16>(v8642)
  t671 = extract<15:8>(v8642)
  t672 = extract<63:56>(v8763)
  t673 = extract<55:48>(v8763)
  t674 = extract<47:40>(v8763)
  t675 = extract<39:32>(v8763)
  t676 = extract<31:24>(v8763)
  t677 = extract<23:16>(v8763)
  t678 = extract<15:8>(v8763)
  t679 = extract<63:56>(v9032)
  t680 = extract<55:48>(v9032)
  t681 = extract<47:40>(v9032)
  t682 = extract<39:32>(v9032)
  t683 = extract<31:24>(v9032)
  t684 = extract<23:16>(v9032)
  t685 = extract<15:8>(v9032)
  t686 = extract<63:56>(v9040)
  t687 = extract<55:48>(v9040)
  t688 = extract<47:40>(v9040)
  t689 = extract<39:32>(v9040)
  t690 = extract<31:24>(v9040)
  t691 = extract<23:16>(v9040)
  t692 = extract<15:8>(v9040)
  t693 = extract<63:56>(v9072)
  t694 = extract<55:48>(v9072)
  t695 = extract<47:40>(v9072)
  t696 = extract<39:32>(v9072)
  t697 = extract<31:24>(v9072)
  t698 = extract<23:16>(v9072)
  t699 = extract<15:8>(v9072)
  t700 = extract<63:56>(v9070)
  t701 = extract<55:48>(v9070)
  t702 = extract<47:40>(v9070)
  t703 = extract<39:32>(v9070)
  t704 = extract<31:24>(v9070)
  t705 = extract<23:16>(v9070)
  t706 = extract<15:8>(v9070)
  t707 = extract<63:56>(v9026)
  t708 = extract<55:48>(v9026)
  t709 = extract<47:40>(v9026)
  t710 = extract<39:32>(v9026)
  t711 = extract<31:24>(v9026)
  t712 = extract<23:16>(v9026)
  t713 = extract<15:8>(v9026)
  t714 = extract<7:0>(v9250)
  t715 = (0x2 * extract<7:0>(v9250))
  t716 = (0x3 * extract<7:0>(v9250))
  t717 = (0x4 * extract<7:0>(v9250))
  t718 = (0x5 * extract<7:0>(v9250))
  t719 = (0x6 * extract<7:0>(v9250))
  t720 = (0x7 * extract<7:0>(v9250))
  t721 = (0x8 * extract<7:0>(v9250))
  t722 = (0x9 * extract<7:0>(v9250))
  t723 = (0xa * extract<7:0>(v9250))
  t724 = (0xb * extract<7:0>(v9250))
  t725 = (0xc * extract<7:0>(v9250))
  t726 = (0xd * extract<7:0>(v9250))
  t727 = (0xe * extract<7:0>(v9250))
  t728 = (0xf * extract<7:0>(v9250))
  t729 = (0x10 * extract<7:0>(v9250))
  t730 = (0x11 * extract<7:0>(v9250))
  t731 = (0x12 * extract<7:0>(v9250))
  t732 = (0x13 * extract<7:0>(v9250))
  t733 = (0x14 * extract<7:0>(v9250))
  t734 = (0x15 * extract<7:0>(v9250))
  t735 = (0x16 * extract<7:0>(v9250))
  t736 = (0x17 * extract<7:0>(v9250))
  t737 = (0x18 * extract<7:0>(v9250))
  t738 = (0x19 * extract<7:0>(v9250))
  t739 = (0x1a * extract<7:0>(v9250))
  t740 = (0x1b * extract<7:0>(v9250))
  t741 = (0x1c * extract<7:0>(v9250))
  t742 = (0x1d * extract<7:0>(v9250))
  t743 = (0x1e * extract<7:0>(v9250))
  t744 = (0x1f * extract<7:0>(v9250))
  t745 = (0x20 * extract<7:0>(v9250))
  t746 = (0x21 * extract<7:0>(v9250))
  t747 = (0x22 * extract<7:0>(v9250))
  t748 = (0x23 * extract<7:0>(v9250))
  t749 = (0x24 * extract<7:0>(v9250))
  t750 = (0x25 * extract<7:0>(v9250))
  t751 = (0x26 * extract<7:0>(v9250))
  t752 = (0x27 * extract<7:0>(v9250))
  t753 = (0x28 * extract<7:0>(v9250))
  t754 = (0x29 * extract<7:0>(v9250))
  t755 = (0x2a * extract<7:0>(v9250))
  t756 = (0x2b * extract<7:0>(v9250))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14130bbea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416d93a4: mov rbp, rsp
    rbp = v2770;

    // 0x1416d93ae: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1416d93b6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416d93c2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1416d93e4: mov rsi, rax
    rsi = v2818;

    // 0x1416d93e7: mov rdi, rax
    rdi = v2818;

    // 0x1416d93ea: xor rsi, rdx
    rsi = v2820;

    // 0x1416d93f1: mov rcx, rsi
    rcx = v2833;

    // 0x1416d93f8: mov rax, rsi
    rax = v2833;

    // 0x1416d941a: mov rsi, rdi
    rsi = v2824;

    // 0x1416d941d: mov r11, rdi
    r11 = v2824;

    // 0x1416d9420: xor rsi, rdx
    rsi = v2875;

    // 0x1416d9427: mov rcx, rsi
    rcx = v2888;

    // 0x1416d942e: mov rdi, rsi
    rdi = v2888;

    // 0x1416d9442: mov r8, rdi
    r8 = v2924;

    // 0x1416d945c: mov rax, r11
    rax = v2879;

    // 0x1416d9463: xor rax, rdx
    rax = v2946;

    // 0x1416d946a: mov rcx, rax
    rcx = v2968;

    // 0x1416d9471: mov rdi, rax
    rdi = v2968;

    // 0x1416d947b: mov rcx, r14
    rcx = v2862;

    // 0x1416d9481: mov r13, rcx
    r13 = v2999;

    // 0x1416d949b: mov rbx, r8
    rbx = v2935;

    // 0x1416d94b1: or rcx, rsi
    rcx = v2939;

    // 0x1416d94c8: mov rdi, r11
    rdi = v2879;

    // 0x1416d94cb: xor rdi, rsi
    rdi = v3086;

    // 0x1416d94d2: mov rcx, rdi
    rcx = v3097;

    // 0x1416d94d9: mov r8, rdi
    r8 = v3097;

    // 0x1416d9514: mov rbx, r13
    rbx = v3007;

    // 0x1416d9517: imul rcx, rsi
    rcx = v3186;

    // 0x1416d953e: mov r11, r9
    r11 = v2807;

    // 0x1416d956d: imul rax, rsi
    rax = v3285;

    // 0x1416d958a: mov r15, rcx
    r15 = v3349;

    // 0x1416d958d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1416d959f: mov rsi, rdi
    rsi = v3353;

    // 0x1416d95a2: xor rsi, rdx
    rsi = t1;

    // 0x1416d95a5: imul rsi, rdx
    rsi = t2;

    // 0x1416d95a9: mov rcx, rsi
    rcx = v3366;

    // 0x1416d95ac: shr rcx, 0x3c
    rcx = t3;

    // 0x1416d95b0: mov rax, rsi
    rax = v3366;

    // 0x1416d95b3: shr rax, 0x20
    rax = t4;

    // 0x1416d95b7: shr rax, cl
    rax = t5;

    // 0x1416d95ba: xor rax, rsi
    rax = t6;

    // 0x1416d95bd: imul rax, rdx
    rax = t7;

    // 0x1416d95cb: mov rsi, rdi
    rsi = v3353;

    // 0x1416d95ce: xor rsi, rdx
    rsi = t8;

    // 0x1416d95d1: imul rsi, rdx
    rsi = t9;

    // 0x1416d95d5: mov rcx, rsi
    rcx = v3417;

    // 0x1416d95d8: shr rcx, 0x3c
    rcx = t10;

    // 0x1416d95dc: mov r8, rsi
    r8 = v3417;

    // 0x1416d95df: shr r8, 0x20
    r8 = t11;

    // 0x1416d95e3: shr r8, cl
    r8 = t12;

    // 0x1416d95e6: xor r8, rsi
    r8 = t13;

    // 0x1416d95e9: imul r8, rdx
    r8 = t14;

    // 0x1416d95ed: mov ecx, edi
    rcx = t15;

    // 0x1416d95ef: shr ecx, 0x1f
    rcx = t16;

    // 0x1416d95f6: xor rax, r8
    rax = t17;

    // 0x1416d9605: xor rcx, rax
    rcx = t18;

    // 0x1416d960c: setne dl
    rdx = t19;

    // 0x1416d961d: mov rdx, rdi
    rdx = v3353;

    // 0x1416d9627: xor rdx, rax
    rdx = t20;

    // 0x1416d962a: imul rdx, rax
    rdx = t21;

    // 0x1416d962e: mov rcx, rdx
    rcx = v3548;

    // 0x1416d9631: shr rcx, 0x3c
    rcx = t22;

    // 0x1416d9635: mov rsi, rdx
    rsi = v3548;

    // 0x1416d9638: shr rsi, 0x20
    rsi = t23;

    // 0x1416d963c: shr rsi, cl
    rsi = t24;

    // 0x1416d963f: xor rsi, rdx
    rsi = t25;

    // 0x1416d9642: imul rsi, rax
    rsi = t26;

    // 0x1416d9646: xor rsi, r8
    rsi = t27;

    // 0x1416d965c: xor rax, rsi
    rax = t28;

    // 0x1416d9663: setne cl
    rcx = t29;

    // 0x1416d9674: mov rdx, rdi
    rdx = v3353;

    // 0x1416d9677: xor rdx, rax
    rdx = t30;

    // 0x1416d967a: imul rdx, rax
    rdx = t31;

    // 0x1416d967e: mov rcx, rdx
    rcx = v3657;

    // 0x1416d9681: shr rcx, 0x3c
    rcx = t32;

    // 0x1416d9685: mov rsi, rdx
    rsi = v3657;

    // 0x1416d9688: shr rsi, 0x20
    rsi = t33;

    // 0x1416d968c: shr rsi, cl
    rsi = t34;

    // 0x1416d968f: xor rsi, rdx
    rsi = t35;

    // 0x1416d9692: imul rsi, rax
    rsi = t36;

    // 0x1416d9696: xor rsi, r8
    rsi = t37;

    // 0x1416d96aa: sete cl
    rcx = t38;

    // 0x1416d96b1: setne dl
    rdx = t39;

    // 0x1416d96c2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2794;

    // 0x1416d96c6: mov rdx, r8
    rdx = v3756;

    // 0x1416d96c9: xor rdx, rax
    rdx = v3754;

    // 0x1416d96d0: mov rcx, rdx
    rcx = v3767;

    // 0x1416d96d7: mov r9, rdx
    r9 = v3767;

    // 0x1416d96eb: mov rdi, r8
    rdi = v3756;

    // 0x1416d96ee: mov r10, r8
    r10 = v3756;

    // 0x1416d96f1: xor rdi, rsi
    rdi = v3796;

    // 0x1416d96f8: mov rcx, rdi
    rcx = v3809;

    // 0x1416d96ff: mov r8, rdi
    r8 = v3809;

    // 0x1416d9731: mov rsi, r10
    rsi = v3800;

    // 0x1416d9734: xor rsi, rdx
    rsi = v3876;

    // 0x1416d973b: mov rcx, rsi
    rcx = v3887;

    // 0x1416d9742: mov rdi, rsi
    rdi = v3887;

    // 0x1416d9783: mov rsi, r10
    rsi = v3800;

    // 0x1416d9786: xor rsi, rdx
    rsi = v3976;

    // 0x1416d978d: mov rcx, rsi
    rcx = v3987;

    // 0x1416d9794: mov rdi, rsi
    rdi = v3987;

    // 0x1416d97a8: mov rdx, r15
    rdx = v3351;

    // 0x1416d97cc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416d97eb: mov rax, r14
    rax = v4090;

    // 0x1416d9854: mov r15, r11
    r15 = v3230;

    // 0x1416d9883: mov rax, rbx
    rax = v3188;

    // 0x1416d989d: mov rax, qword ptr [rbp - 0x38]
    rax = v3461;

    // 0x1416d98a1: imul rcx, rax
    rcx = t40;

    // 0x1416d98ac: imul r10, rax
    r10 = t41;

    // 0x1416d98b0: imul rbx, rax
    rbx = t42;

    // 0x1416d98b4: and al, dl
    rax = t43;

    // 0x1416d98b6: mov r15, rdx
    r15 = v4034;

    // 0x1416d98ce: or rdx, rcx
    rdx = v4316;

    // 0x1416d98d5: or r13, rdx
    r13 = v4342;

    // 0x1416d98d8: or r13, qword ptr [rbp - 0x68]
    r13 = v3741;

    // 0x1416d98dc: or r13, qword ptr [rbp - 0x40]
    r13 = t44;

    // 0x1416d98e0: or r13, qword ptr [rbp - 0x20]
    r13 = t45;

    // 0x1416d98e4: or r13, qword ptr [rbp - 0x78]
    r13 = v4381;

    // 0x1416d98f2: imul rax, r13
    rax = t46;

    // 0x1416d9900: add rcx, rax
    rcx = t47;

    // 0x1416d990d: imul rax, r13
    rax = t48;

    // 0x1416d9911: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x1416d9918: imul rcx, qword ptr [r13 + 0x100]
    rcx = t49;

    // 0x1416d9931: add rcx, rax
    rcx = t50;

    // 0x1416d9934: imul rcx, qword ptr [r13 + 0x150]
    rcx = t51;

    // 0x1416d9943: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1416d994b: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1416d9953: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1416d9963: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x1416d996e: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1416d997c: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1416d998a: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1416d9995: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x1416d99a3: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x1416d99bb: mov rcx, qword ptr [rbp - 8]
    rcx = v3313;

    // 0x1416d99ca: mov r13, qword ptr [rbp - 0x70]
    r13 = v3168;

    // 0x1416d99ce: imul r11, r13
    r11 = v4220;

    // 0x1416d99d2: mov rax, qword ptr [rbp - 0xf8]
    rax = v4077;

    // 0x1416d99e6: mov rdx, rcx
    rdx = v4616;

    // 0x1416d99ef: mov rcx, rax
    rcx = v4612;

    // 0x1416d99f5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3232;

    // 0x1416d99fc: imul rsi, r11
    rsi = v4634;

    // 0x1416d9a18: imul r12, r13
    r12 = v4222;

    // 0x1416d9a29: add r9, qword ptr [rbp - 0x98]
    r9 = t52;

    // 0x1416d9a30: imul rdi, r11
    rdi = v4701;

    // 0x1416d9a34: sub r9, rdi
    r9 = t53;

    // 0x1416d9a41: add rax, r9
    rax = t54;

    // 0x1416d9a44: mov rsi, rcx
    rsi = v4650;

    // 0x1416d9a4d: mov rdi, r15
    rdi = v4314;

    // 0x1416d9a54: add r12, rax
    r12 = v4765;

    // 0x1416d9a68: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3230;

    // 0x1416d9a72: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3258;

    // 0x1416d9a89: mov rcx, rsi
    rcx = v4755;

    // 0x1416d9a8c: mov r8, rsi
    r8 = v4755;

    // 0x1416d9a8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2792;

    // 0x1416d9aa0: add rcx, r10
    rcx = t55;

    // 0x1416d9aa3: imul rax, r11
    rax = v4821;

    // 0x1416d9aa7: sub rcx, rax
    rcx = t56;

    // 0x1416d9ab4: add rsi, rcx
    rsi = t57;

    // 0x1416d9ac1: mov r10, rdi
    r10 = v4773;

    // 0x1416d9ac4: add r15, rsi
    r15 = v4897;

    // 0x1416d9ad4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3188;

    // 0x1416d9aeb: imul rax, r13
    rax = v4940;

    // 0x1416d9b13: add r14, rbx
    r14 = t58;

    // 0x1416d9b16: imul rdi, r11
    rdi = v4973;

    // 0x1416d9b1a: sub r14, rdi
    r14 = t59;

    // 0x1416d9b27: add rcx, r14
    rcx = t60;

    // 0x1416d9b37: add r9, rcx
    r9 = v5035;

    // 0x1416d9b5b: mov rdi, rdx
    rdi = v4800;

    // 0x1416d9b6e: imul rsi, r11
    rsi = v5096;

    // 0x1416d9b72: mov rdx, r11
    rdx = v4660;

    // 0x1416d9b82: mov r14, rdi
    r14 = v5084;

    // 0x1416d9baf: add rcx, rdi
    rcx = v5169;

    // 0x1416d9bc3: mov r10, qword ptr [rbp - 8]
    r10 = v4676;

    // 0x1416d9bc7: mov rdi, r10
    rdi = v5198;

    // 0x1416d9bca: xor rdi, rsi
    rdi = v5196;

    // 0x1416d9bd1: mov rcx, rdi
    rcx = v5209;

    // 0x1416d9bd8: mov rax, rdi
    rax = v5209;

    // 0x1416d9bec: mov r9, r10
    r9 = v5198;

    // 0x1416d9bef: mov rbx, r10
    rbx = v5198;

    // 0x1416d9bf2: xor r9, r8
    r9 = v5238;

    // 0x1416d9bf9: mov rcx, r9
    rcx = v5251;

    // 0x1416d9c00: mov r10, r9
    r10 = v5251;

    // 0x1416d9c22: mov rdi, rbx
    rdi = v5242;

    // 0x1416d9c25: xor rdi, rsi
    rdi = v5302;

    // 0x1416d9c2c: mov rcx, rdi
    rcx = v5313;

    // 0x1416d9c33: mov r8, rdi
    r8 = v5313;

    // 0x1416d9c51: mov rdi, rbx
    rdi = v5242;

    // 0x1416d9c54: xor rdi, rsi
    rdi = v5360;

    // 0x1416d9c5b: mov rcx, rdi
    rcx = v5371;

    // 0x1416d9c62: mov r9, rdi
    r9 = v5371;

    // 0x1416d9cba: mov r9, rbx
    r9 = v5242;

    // 0x1416d9cbd: xor r9, r8
    r9 = v5480;

    // 0x1416d9cc4: mov rcx, r9
    rcx = v5491;

    // 0x1416d9ccb: mov r10, r9
    r10 = v5491;

    // 0x1416d9cfd: mov r10, qword ptr [rbp - 0x10]
    r10 = v2879;

    // 0x1416d9d01: xor r10, rax
    r10 = v5557;

    // 0x1416d9d08: mov rcx, r10
    rcx = v5568;

    // 0x1416d9d0f: mov r9, r10
    r9 = v5568;

    // 0x1416d9d39: mov rcx, r9
    rcx = v5626;

    // 0x1416d9d3c: sub rcx, rsi
    rcx = v5648;

    // 0x1416d9d4c: mov r11, qword ptr [rbp - 0x70]
    r11 = v3168;

    // 0x1416d9d50: imul rax, r11
    rax = v5660;

    // 0x1416d9d54: add rax, rsi
    rax = v5670;

    // 0x1416d9d6d: imul rsi, rcx
    rsi = v5704;

    // 0x1416d9d71: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3615;

    // 0x1416d9d75: or rcx, qword ptr [rbp - 0x60]
    rcx = t61;

    // 0x1416d9d83: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4779;

    // 0x1416d9da4: sete cl
    rcx = t62;

    // 0x1416d9da7: and dl, cl
    rdx = t63;

    // 0x1416d9da9: mov r9, rdx
    r9 = v5759;

    // 0x1416d9db6: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3353;

    // 0x1416d9dbd: xor rdi, rdx
    rdi = t64;

    // 0x1416d9dc0: imul rdi, rdx
    rdi = t65;

    // 0x1416d9dc4: mov rcx, rdi
    rcx = v5779;

    // 0x1416d9dc7: shr rcx, 0x3c
    rcx = t66;

    // 0x1416d9dcb: mov r8, rdi
    r8 = v5779;

    // 0x1416d9dce: shr r8, 0x20
    r8 = t67;

    // 0x1416d9dd2: shr r8, cl
    r8 = t68;

    // 0x1416d9dd5: movzx ecx, r9b
    rcx = t69;

    // 0x1416d9dd9: mov r10, qword ptr [rbp - 0x50]
    r10 = v3728;

    // 0x1416d9ddd: and r10d, ecx
    r10 = t70;

    // 0x1416d9de4: xor r8, rdi
    r8 = t71;

    // 0x1416d9de7: imul r8, rdx
    r8 = t72;

    // 0x1416d9deb: xor r8, qword ptr [rbp - 0xa8]
    r8 = t73;

    // 0x1416d9df9: mov rdx, r8
    rdx = v5844;

    // 0x1416d9dfc: sub rdx, rax
    rdx = t74;

    // 0x1416d9dff: sub rdx, rsi
    rdx = t75;

    // 0x1416d9e0c: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x1416d9e10: xor r9, r8
    r9 = v5880;

    // 0x1416d9e17: mov rcx, r9
    rcx = v5891;

    // 0x1416d9e1e: mov rdi, r9
    rdi = v5891;

    // 0x1416d9e32: add rcx, rdx
    rcx = t76;

    // 0x1416d9e43: imul rcx, r10
    rcx = t77;

    // 0x1416d9e4d: lea rdx, [rsi + rcx]
    rdx = t78;

    // 0x1416d9e51: sub rdi, rcx
    rdi = t79;

    // 0x1416d9e54: lea rcx, [rdx + rax]
    rcx = t80;

    // 0x1416d9e62: sub rsi, rcx
    rsi = t81;

    // 0x1416d9e65: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4316;

    // 0x1416d9e70: sub rdi, rsi
    rdi = v5970;

    // 0x1416d9e7d: add r8, rdi
    r8 = t82;

    // 0x1416d9e80: mov r13, qword ptr [rbp - 0x78]
    r13 = v4059;

    // 0x1416d9e88: add rcx, rsi
    rcx = v5978;

    // 0x1416d9e8b: add rcx, r8
    rcx = v6020;

    // 0x1416d9e98: sub rdi, rcx
    rdi = t83;

    // 0x1416d9e9f: add rax, rdx
    rax = t84;

    // 0x1416d9ea2: add rax, rsi
    rax = v6054;

    // 0x1416d9ea5: add rax, r8
    rax = v6062;

    // 0x1416d9eb2: add rcx, rax
    rcx = t85;

    // 0x1416d9eb5: mov rdx, rcx
    rdx = v6080;

    // 0x1416d9ec1: mov rax, rbx
    rax = v5242;

    // 0x1416d9ec7: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4329;

    // 0x1416d9ed2: add rdx, rdi
    rdx = v6088;

    // 0x1416d9ee3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4472;

    // 0x1416d9ee7: imul r10, rdx
    r10 = t86;

    // 0x1416d9eeb: sub rdx, rax
    rdx = v6143;

    // 0x1416d9eee: mov rsi, rdx
    rsi = v6149;

    // 0x1416d9ef1: mov r15, r11
    r15 = v5668;

    // 0x1416d9ef4: imul rsi, r11
    rsi = v6157;

    // 0x1416d9ef8: add rax, rsi
    rax = v6161;

    // 0x1416d9f05: mov r9, r14
    r9 = v5119;

    // 0x1416d9f0b: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1416d9f12: mov rdi, r11
    rdi = v6186;

    // 0x1416d9f15: sub rdi, rax
    rdi = t87;

    // 0x1416d9f22: add rdi, rcx
    rdi = t88;

    // 0x1416d9f25: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6206;

    // 0x1416d9f38: sub rcx, rax
    rcx = t89;

    // 0x1416d9f3b: sub rcx, rdi
    rcx = t90;

    // 0x1416d9f48: add r8, rcx
    r8 = t91;

    // 0x1416d9f54: mov r9, qword ptr [rbp - 0x28]
    r9 = v5729;

    // 0x1416d9f5b: add rsi, rdi
    rsi = t92;

    // 0x1416d9f5e: sub rdx, rsi
    rdx = t93;

    // 0x1416d9f61: sub r9, rax
    r9 = t94;

    // 0x1416d9f64: sub r10, rax
    r10 = t95;

    // 0x1416d9f67: add rax, rdi
    rax = t96;

    // 0x1416d9f6a: sub r9, rdi
    r9 = t97;

    // 0x1416d9f6d: sub r10, rdi
    r10 = t98;

    // 0x1416d9f70: imul r8, qword ptr [rbp - 0x50]
    r8 = t99;

    // 0x1416d9f75: add rax, r8
    rax = t100;

    // 0x1416d9f78: sub r9, r8
    r9 = t101;

    // 0x1416d9f7b: sub rdx, r8
    rdx = t102;

    // 0x1416d9f7e: sub r10, r8
    r10 = t103;

    // 0x1416d9f85: mov r14, r12
    r14 = v5990;

    // 0x1416d9f88: add rax, r9
    rax = v6336;

    // 0x1416d9f8b: sub rdx, r9
    rdx = v6352;

    // 0x1416d9f8e: sub r10, r9
    r10 = v6360;

    // 0x1416d9f91: mov r9, r13
    r9 = v6014;

    // 0x1416d9f98: add rax, rdx
    rax = v6374;

    // 0x1416d9f9b: sub r10, rdx
    r10 = v6390;

    // 0x1416d9fa2: mov r12, rbx
    r12 = v6116;

    // 0x1416d9fa5: add r10, rax
    r10 = v6404;

    // 0x1416d9fb9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x1416d9fd5: mov rax, rsi
    rax = v6473;

    // 0x1416d9fdb: mov rdi, rax
    rdi = v6484;

    // 0x1416d9ff2: mov rax, rcx
    rax = v6449;

    // 0x1416d9ffa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4485;

    // 0x1416d9ffe: mov r13, qword ptr [rbp - 0x58]
    r13 = v5744;

    // 0x1416da002: sub rcx, r13
    rcx = v6520;

    // 0x1416da005: imul r15, rcx
    r15 = v6524;

    // 0x1416da009: mov r10, rcx
    r10 = v6524;

    // 0x1416da00c: add rax, rdi
    rax = v6489;

    // 0x1416da01f: add rcx, rax
    rcx = v6563;

    // 0x1416da022: add rdi, rdi
    rdi = v6556;

    // 0x1416da025: mov r8, rcx
    r8 = v6565;

    // 0x1416da028: sub rcx, rdi
    rcx = v6565;

    // 0x1416da02e: mov rdi, rax
    rdi = v6538;

    // 0x1416da041: mov rdx, rax
    rdx = v6538;

    // 0x1416da083: lea rcx, [r15 + r13]
    rcx = v6532;

    // 0x1416da087: sub rdi, rcx
    rdi = t104;

    // 0x1416da08a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5684;

    // 0x1416da08e: imul rdi, rbx
    rdi = v6731;

    // 0x1416da092: sub rax, rcx
    rax = t105;

    // 0x1416da095: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4563;

    // 0x1416da09c: sub rdx, rcx
    rdx = t106;

    // 0x1416da09f: add rcx, rdi
    rcx = t107;

    // 0x1416da0a2: sub rax, rdi
    rax = t108;

    // 0x1416da0a5: sub rdx, rdi
    rdx = t109;

    // 0x1416da0a8: add rdi, r15
    rdi = t110;

    // 0x1416da0ab: mov rsi, r10
    rsi = v6536;

    // 0x1416da0ae: sub rsi, rdi
    rsi = t111;

    // 0x1416da0b1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5815;

    // 0x1416da0b5: imul rax, rdi
    rax = t112;

    // 0x1416da0b9: add rcx, rax
    rcx = t113;

    // 0x1416da0bc: sub rdx, rax
    rdx = t114;

    // 0x1416da0bf: sub rsi, rax
    rsi = t115;

    // 0x1416da0c6: add rcx, rdx
    rcx = v6811;

    // 0x1416da0c9: sub rsi, rdx
    rsi = v6827;

    // 0x1416da0cc: mov rdx, r9
    rdx = v6398;

    // 0x1416da0cf: mov rax, r9
    rax = v6398;

    // 0x1416da0d2: or rax, r12
    rax = v6424;

    // 0x1416da0dd: add rsi, rcx
    rsi = v6839;

    // 0x1416da0e4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4511;

    // 0x1416da0eb: sub r11, rsi
    r11 = t116;

    // 0x1416da0f8: add r11, rax
    r11 = t117;

    // 0x1416da10a: imul r11, rbx
    r11 = v6912;

    // 0x1416da10e: sub rax, rsi
    rax = t118;

    // 0x1416da111: sub rax, r11
    rax = t119;

    // 0x1416da11e: add r10, rax
    r10 = t120;

    // 0x1416da121: imul r10, rdi
    r10 = t121;

    // 0x1416da125: add r10, r11
    r10 = t122;

    // 0x1416da128: mov r15, rdi
    r15 = v6805;

    // 0x1416da12b: or r15, rbx
    r15 = t123;

    // 0x1416da12e: mov rcx, r15
    rcx = v6970;

    // 0x1416da131: mov rax, qword ptr [rbp - 0x30]
    rax = v4342;

    // 0x1416da135: or rcx, rax
    rcx = v6977;

    // 0x1416da138: mov rdi, rcx
    rdi = v6981;

    // 0x1416da13f: add rsi, r10
    rsi = t124;

    // 0x1416da142: or rax, rdx
    rax = v6855;

    // 0x1416da149: neg r10
    r10 = t125;

    // 0x1416da150: add r10, rsi
    r10 = v7001;

    // 0x1416da15a: mov rbx, qword ptr [rbp - 8]
    rbx = v4676;

    // 0x1416da160: mov r11, qword ptr [rbp - 0x38]
    r11 = v4550;

    // 0x1416da164: or eax, r11d
    rax = t126;

    // 0x1416da167: lea r14d, [rbx + r11]
    r14 = t127;

    // 0x1416da16b: mov edx, r14d
    rdx = t127;

    // 0x1416da171: mov rax, qword ptr [rbp - 0x40]
    rax = v4498;

    // 0x1416da175: sub rax, r13
    rax = v7085;

    // 0x1416da178: mov r8, rdi
    r8 = v6988;

    // 0x1416da17b: or r8, r9
    r8 = v7095;

    // 0x1416da182: imul rax, r8
    rax = t128;

    // 0x1416da186: add rax, r13
    rax = v7115;

    // 0x1416da198: and edx, r13d
    rdx = t129;

    // 0x1416da19e: mov rax, r11
    rax = v7062;

    // 0x1416da1a1: shr rax, 0x1c
    rax = t130;

    // 0x1416da1a5: mov r9, rbx
    r9 = v7058;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    r8 = t131;

    // 0x1416da1b6: or r9d, eax
    r9 = t132;

    // 0x1416da1be: seta r10b
    r10 = t133;

    // 0x1416da1c8: seta r12b
    r12 = t134;

    // 0x1416da1cc: add r8d, r10d
    r8 = t135;

    // 0x1416da1cf: mov edi, r8d
    rdi = t135;

    // 0x1416da1d2: and edi, r13d
    rdi = t136;

    // 0x1416da1d5: sub r8d, r9d
    r8 = t137;

    // 0x1416da1d8: sub r8d, r12d
    r8 = t138;

    // 0x1416da1db: and r13d, r8d
    r13 = t139;

    // 0x1416da1de: shl r8, 0x1c
    r8 = t140;

    // 0x1416da1e2: or r14, r8
    r14 = v7281;

    // 0x1416da1e5: mov rdx, r11
    rdx = v7062;

    // 0x1416da1e8: shr rdx, 0x38
    rdx = t141;

    // 0x1416da1f2: or sil, dl
    rsi = t142;

    // 0x1416da1f7: seta cl
    rcx = t143;

    // 0x1416da1fa: add eax, r10d
    rax = t144;

    // 0x1416da202: sete al
    rax = t145;

    // 0x1416da205: and r10b, al
    r10 = t146;

    // 0x1416da208: or r10b, cl
    r10 = t147;

    // 0x1416da20e: seta al
    rax = t148;

    // 0x1416da21b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5047;

    // 0x1416da222: mov r8, qword ptr [rbp - 0x98]
    r8 = v5177;

    // 0x1416da22d: add r9d, r12d
    r9 = t149;

    // 0x1416da230: neg r9d
    r9 = t150;

    // 0x1416da23a: sete cl
    rcx = t151;

    // 0x1416da23d: mov rdi, rbx
    rdi = v7304;

    // 0x1416da240: add dil, dl
    rdi = t142;

    // 0x1416da243: add dil, r10b
    rdi = t152;

    // 0x1416da246: and r12b, cl
    r12 = t153;

    // 0x1416da249: or r12b, al
    r12 = t154;

    // 0x1416da24c: add r12b, sil
    r12 = t155;

    // 0x1416da24f: sub dil, r12b
    rdi = t156;

    // 0x1416da25c: and r10, r14
    r10 = t157;

    // 0x1416da25f: movzx eax, dil
    rax = t158;

    // 0x1416da263: shl rax, 0x38
    rax = t159;

    // 0x1416da267: or r10, rax
    r10 = t160;

    // 0x1416da26a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5729;

    // 0x1416da270: mov rcx, r11
    rcx = v7062;

    // 0x1416da273: or eax, ecx
    rax = t161;

    // 0x1416da275: lea r14d, [rdx + r11]
    r14 = t162;

    // 0x1416da279: mov ecx, r14d
    rcx = t162;

    // 0x1416da27c: sub r14d, eax
    r14 = t163;

    // 0x1416da27f: or r15, qword ptr [rbp - 0x70]
    r15 = t164;

    // 0x1416da283: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4537;

    // 0x1416da28a: sub r8, r10
    r8 = t165;

    // 0x1416da28d: imul r15, r8
    r15 = t166;

    // 0x1416da295: add r10, r15
    r10 = t167;

    // 0x1416da29e: mov esi, r11d
    rsi = t168;

    // 0x1416da2a1: and esi, r9d
    rsi = t169;

    // 0x1416da2a4: and ecx, r9d
    rcx = t170;

    // 0x1416da2a7: and r14d, r9d
    r14 = t171;

    // 0x1416da2aa: mov r15, rdx
    r15 = v7491;

    // 0x1416da2b1: mov rax, r11
    rax = v7062;

    // 0x1416da2b4: shr rax, 0x1d
    rax = t172;

    // 0x1416da2b8: mov r11d, eax
    r11 = t173;

    // 0x1416da2bb: and r11d, r9d
    r11 = t174;

    // 0x1416da2be: lea ebx, [rdx + rax]
    rbx = t175;

    // 0x1416da2c1: or eax, edx
    rax = t176;

    // 0x1416da2d2: seta r13b
    r13 = t177;

    // 0x1416da2d6: add ebx, r12d
    rbx = t175;

    // 0x1416da2d9: mov edi, ebx
    rdi = t175;

    // 0x1416da2db: and edi, r9d
    rdi = t178;

    // 0x1416da2e0: sub ebx, r13d
    rbx = t179;

    // 0x1416da2e3: and r9d, ebx
    r9 = t180;

    // 0x1416da2e6: shl rbx, 0x1d
    rbx = t181;

    // 0x1416da2ea: or r14, rbx
    r14 = t182;

    // 0x1416da2f1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4550;

    // 0x1416da2f5: shr rsi, 0x3a
    rsi = t183;

    // 0x1416da2fc: or bl, sil
    rbx = t184;

    // 0x1416da302: seta r11b
    r11 = t185;

    // 0x1416da31b: seta dl
    rdx = t186;

    // 0x1416da31e: add eax, r13d
    rax = t187;

    // 0x1416da321: neg eax
    rax = t188;

    // 0x1416da328: sete al
    rax = t189;

    // 0x1416da32b: add r15b, sil
    r15 = t184;

    // 0x1416da32e: add r15b, r12b
    r15 = t184;

    // 0x1416da331: and r13b, al
    r13 = t190;

    // 0x1416da334: or r13b, dl
    r13 = t191;

    // 0x1416da337: add r13b, bl
    r13 = t192;

    // 0x1416da33a: sub r15b, r13b
    r15 = t193;

    // 0x1416da347: and rax, r14
    rax = t194;

    // 0x1416da34a: movzx ecx, r15b
    rcx = t195;

    // 0x1416da34e: shl rcx, 0x3a
    rcx = t196;

    // 0x1416da352: sub rax, r10
    rax = t197;

    // 0x1416da355: add rax, rcx
    rax = t198;

    // 0x1416da358: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4316;

    // 0x1416da363: mov rcx, qword ptr [rbp - 8]
    rcx = v7536;

    // 0x1416da367: add rcx, rax
    rcx = v7910;

    // 0x1416da36a: sub r8, rcx
    r8 = t199;

    // 0x1416da377: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t200;

    // 0x1416da37f: sub rdx, r10
    rdx = t201;

    // 0x1416da382: lea rcx, [r10 + rax]
    rcx = v7551;

    // 0x1416da386: sub rdx, rax
    rdx = v7934;

    // 0x1416da389: mov r10, qword ptr [rbp - 0x78]
    r10 = v4059;

    // 0x1416da391: add rcx, r8
    rcx = v7942;

    // 0x1416da394: sub rdx, r8
    rdx = v7944;

    // 0x1416da39f: add rdx, rcx
    rdx = v7958;

    // 0x1416da3c3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3146;

    // 0x1416da3ca: or rsi, qword ptr [rbp - 0x148]
    rsi = v3066;

    // 0x1416da3d1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1416da3d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6122;

    // 0x1416da3e0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6426;

    // 0x1416da3ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6881;

    // 0x1416da3f5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7119;

    // 0x1416da3fe: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7039;

    // 0x1416da416: mov rdx, r9
    rdx = v8099;

    // 0x1416da419: mov r15, qword ptr [rbp - 0x10]
    r15 = v5684;

    // 0x1416da41d: or rdx, r15
    rdx = v8103;

    // 0x1416da420: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4550;

    // 0x1416da424: lea rsi, [rax + rbx]
    rsi = t202;

    // 0x1416da428: imul rdx, rsi
    rdx = v8114;

    // 0x1416da436: imul rdi, rbx
    rdi = t203;

    // 0x1416da43a: add rdi, rax
    rdi = t204;

    // 0x1416da43d: sub rdi, rdx
    rdi = t205;

    // 0x1416da440: mov r11, qword ptr [rbp - 0x50]
    r11 = v5815;

    // 0x1416da444: imul rdi, r11
    rdi = t206;

    // 0x1416da448: sub rsi, rdx
    rsi = t207;

    // 0x1416da44b: sub rsi, rdi
    rsi = t208;

    // 0x1416da460: add rdx, r8
    rdx = t209;

    // 0x1416da463: add rdx, rdi
    rdx = t210;

    // 0x1416da466: add rdx, rsi
    rdx = v8186;

    // 0x1416da471: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4419;

    // 0x1416da480: add rax, qword ptr [rbp - 0xf0]
    rax = t211;

    // 0x1416da487: or r9, r10
    r9 = v7952;

    // 0x1416da48a: or r9, qword ptr [rbp - 0x80]
    r9 = v6981;

    // 0x1416da48e: imul r9, rax
    r9 = t212;

    // 0x1416da492: add r9, r8
    r9 = t213;

    // 0x1416da49d: mov rax, qword ptr [rbp - 0x128]
    rax = v4444;

    // 0x1416da4ac: mov rsi, rbx
    rsi = v8112;

    // 0x1416da4af: mov rax, qword ptr [rbp - 0x118]
    rax = v4593;

    // 0x1416da4b6: sub rsi, rax
    rsi = v8284;

    // 0x1416da4b9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3168;

    // 0x1416da4bd: imul rsi, rbx
    rsi = v8288;

    // 0x1416da4c1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3353;

    // 0x1416da4c8: sub rcx, rax
    rcx = v8302;

    // 0x1416da4cb: add rax, rsi
    rax = v8298;

    // 0x1416da4ce: sub rcx, rsi
    rcx = t214;

    // 0x1416da4d1: imul rcx, qword ptr [rbp - 0x18]
    rcx = t215;

    // 0x1416da4d6: add rcx, rax
    rcx = t216;

    // 0x1416da4e1: mov r10, qword ptr [rbp - 0x130]
    r10 = v4524;

    // 0x1416da4e8: mov eax, r10d
    rax = t217;

    // 0x1416da4eb: and eax, 0x350c1014
    rax = t218;

    // 0x1416da4f0: add eax, eax
    rax = t219;

    // 0x1416da4fc: lea rcx, [r10 + r8]
    rcx = t220;

    // 0x1416da500: mov rdi, rcx
    rdi = v8375;

    // 0x1416da503: sub rcx, rax
    rcx = t221;

    // 0x1416da506: mov r9, qword ptr [rbp - 0x138]
    r9 = v4576;

    // 0x1416da50d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5729;

    // 0x1416da511: sub r9, rsi
    r9 = v8387;

    // 0x1416da514: mov rax, rbx
    rax = v8296;

    // 0x1416da517: imul rax, r9
    rax = v8391;

    // 0x1416da51b: add rsi, rax
    rsi = v8401;

    // 0x1416da528: and rdi, r13
    rdi = t222;

    // 0x1416da52b: mov rdx, r10
    rdx = v8351;

    // 0x1416da52e: shr rdx, 0x22
    rdx = t223;

    // 0x1416da532: shr r10, 0x21
    r10 = t224;

    // 0x1416da536: and r10d, 0x29228b63
    r10 = t225;

    // 0x1416da540: adc edx, 0
    rdx = t226;

    // 0x1416da543: and rcx, r13
    rcx = t227;

    // 0x1416da549: sbb edx, r10d
    rdx = t228;

    // 0x1416da54c: add edx, 0x149145b1
    rdx = t229;

    // 0x1416da552: shl rdx, 0x22
    rdx = t230;

    // 0x1416da556: or rdx, rcx
    rdx = t231;

    // 0x1416da563: imul rcx, rdx
    rcx = t232;

    // 0x1416da567: sub rdx, rsi
    rdx = t233;

    // 0x1416da56a: imul rdx, r15
    rdx = v8516;

    // 0x1416da56e: sub rcx, rsi
    rcx = t234;

    // 0x1416da571: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5744;

    // 0x1416da575: sub rdi, rsi
    rdi = t235;

    // 0x1416da578: add rsi, rdx
    rsi = t236;

    // 0x1416da57b: sub rcx, rdx
    rcx = t237;

    // 0x1416da57e: sub rdi, rdx
    rdi = t238;

    // 0x1416da581: add rdx, rax
    rdx = t239;

    // 0x1416da584: mov rax, r9
    rax = v8391;

    // 0x1416da587: sub rax, rdx
    rax = t240;

    // 0x1416da58a: imul rcx, r11
    rcx = t241;

    // 0x1416da58e: add rsi, rcx
    rsi = t242;

    // 0x1416da591: mov rdx, rdi
    rdx = v8562;

    // 0x1416da594: sub rdx, rcx
    rdx = t243;

    // 0x1416da597: sub rax, rcx
    rax = t244;

    // 0x1416da59e: add rsi, rdx
    rsi = v8592;

    // 0x1416da5a1: sub rax, rdx
    rax = v8610;

    // 0x1416da5a9: add rax, rsi
    rax = v8622;

    // 0x1416da5b4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5436;

    // 0x1416da5bb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5626;

    // 0x1416da5d2: imul rax, rbx
    rax = v8675;

    // 0x1416da5d9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5844;

    // 0x1416da5e0: sub rdx, rax
    rdx = t245;

    // 0x1416da5ed: add rcx, rdx
    rcx = t246;

    // 0x1416da5f0: imul rcx, r11
    rcx = t247;

    // 0x1416da5f4: mov r10, r11
    r10 = v8142;

    // 0x1416da5f7: add rcx, rax
    rcx = t248;

    // 0x1416da604: sub rax, rcx
    rax = t249;

    // 0x1416da607: add rcx, qword ptr [rbp - 0x68]
    rcx = t250;

    // 0x1416da615: add rdx, rcx
    rdx = t251;

    // 0x1416da618: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4329;

    // 0x1416da623: add rdx, rax
    rdx = v8749;

    // 0x1416da638: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5597;

    // 0x1416da65b: add rcx, rdx
    rcx = v8796;

    // 0x1416da65e: imul rcx, rbx
    rcx = v8798;

    // 0x1416da672: imul rsi, r15
    rsi = v8820;

    // 0x1416da686: imul rdi, r10
    rdi = t252;

    // 0x1416da68a: sub rdx, rdi
    rdx = t253;

    // 0x1416da697: add r8, rdx
    r8 = t254;

    // 0x1416da69e: sub rdx, r8
    rdx = v8854;

    // 0x1416da6ab: add r9, rdx
    r9 = t255;

    // 0x1416da6b3: sub rdx, r9
    rdx = v8876;

    // 0x1416da6c0: add r10, rdx
    r10 = t256;

    // 0x1416da6c7: add rax, qword ptr [rbp - 0xf8]
    rax = v4077;

    // 0x1416da6d4: add rax, rdi
    rax = t257;

    // 0x1416da6d7: add rax, r8
    rax = v8944;

    // 0x1416da6da: add rax, r9
    rax = v8952;

    // 0x1416da6dd: add rax, r10
    rax = v8960;

    // 0x1416da6ea: add rcx, rax
    rcx = t258;

    // 0x1416da6ed: add rcx, qword ptr [rbp - 0x60]
    rcx = t259;

    // 0x1416da6f8: pop rbp
    rbp = v2057;

    // 0x1403ebfae: mov rsp, r12
    rsp = v8021;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8036;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8049;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8062;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8075;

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
    r9 = v7978;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8194;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8213;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8252;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8271;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8332;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8642;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025f99: mov rsi, rcx
    rsi = v9020;

    // 0x140025fa6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025fb0: mov r10, rdx
    r10 = v9076;

    // 0x140025fb3: imul r10, r9
    r10 = t260;

    // 0x140025fb7: mov rbx, r10
    rbx = v9162;

    // 0x140025fba: shr rbx, 0x20
    rbx = t261;

    // 0x140025fbe: mov rcx, r10
    rcx = v9162;

    // 0x140025fc1: shr rcx, 0x3c
    rcx = t262;

    // 0x140025fc5: shr rbx, cl
    rbx = t263;

    // 0x140025fc8: xor rbx, r10
    rbx = t264;

    // 0x140025fcb: imul rbx, r9
    rbx = t265;

    // 0x140025fcf: xor rbx, rdx
    rbx = t266;

    // 0x140025fd5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025fe8: imul rcx, rbx
    rcx = t267;

    // 0x140025ff6: xor rdi, rdx
    rdi = t268;

    // 0x140025ff9: xor rdi, rcx
    rdi = t269;

    // 0x140025ffc: imul rbx, rax
    rbx = t270;

    // 0x140026007: sub rax, rbx
    rax = t271;

    // 0x14002600a: mov rcx, rdi
    rcx = v9237;

    // 0x14002600d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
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
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x14040db1e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14130bbfb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14130bc0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416d93a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416d93be: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x1416d945f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x1416d949e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2935;

    // 0x1416d94b4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3066;

    // 0x1416d94fa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3146;

    // 0x1416d950c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3168;

    // 0x1416d9528: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1953d2c0b6642267;

    // 0x1416d953b: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1953d2c0b6642268;

    // 0x1416d9545: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3232;

    // 0x1416d9553: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1416d955a: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3258;

    // 0x1416d9574: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3313;

    // 0x1416d9584: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed1e6d79558c8000;

    // 0x1416d95ed: mov ecx, edi
    *(bytes<0>*)<sym> = t356;

    // 0x1416d95ef: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t357;

    // 0x1416d95f2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v3461;

    // 0x1416d9608: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v3495;

    // 0x1416d960f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3513;

    // 0x1416d9620: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t372;
    *(uint8_t*)0x7fff001fed36 = t373;
    *(uint8_t*)0x7fff001fed35 = t374;
    *(uint8_t*)0x7fff001fed34 = t375;
    *(uint8_t*)0x7fff001fed33 = t376;
    *(uint8_t*)0x7fff001fed32 = t377;
    *(uint8_t*)0x7fff001fed31 = t378;
    *(uint64_t*)0x7fff001fed30 = v3353;

    // 0x1416d9649: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v3453;

    // 0x1416d965f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t386;
    *(uint8_t*)0x7fff001fedde = t387;
    *(uint8_t*)0x7fff001feddd = t388;
    *(uint8_t*)0x7fff001feddc = t389;
    *(uint8_t*)0x7fff001feddb = t390;
    *(uint8_t*)0x7fff001fedda = t391;
    *(uint8_t*)0x7fff001fedd9 = t392;
    *(uint64_t*)0x7fff001fedd8 = v3615;

    // 0x1416d9666: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x1416d96a7: cmp rsi, rax
    *(bytes<0>*)<sym> = t393;

    // 0x1416d96ad: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3728;

    // 0x1416d96b4: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3741;

    // 0x1416d9753: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3845;

    // 0x1416d97b8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x92220820735fb117;

    // 0x1416d97c8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4059;

    // 0x1416d97d4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v4077;

    // 0x1416d9825: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4148;

    // 0x1416d9839: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1416d984d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4189;

    // 0x1416d9857: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x99;
    *(uint8_t*)0x7fff001fed5e = 0x75;
    *(uint8_t*)0x7fff001fed5d = 0x6e;
    *(uint8_t*)0x7fff001fed5c = 0x4c;
    *(uint8_t*)0x7fff001fed5b = 0x6f;
    *(uint8_t*)0x7fff001fed5a = 0x40;
    *(uint8_t*)0x7fff001fed59 = 0xb;
    *(uint64_t*)0x7fff001fed58 = v3230;

    // 0x1416d9886: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3188;

    // 0x1416d98a5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t394;
    *(uint8_t*)0x7fff001fed9e = t395;
    *(uint8_t*)0x7fff001fed9d = t396;
    *(uint8_t*)0x7fff001fed9c = t397;
    *(uint8_t*)0x7fff001fed9b = t398;
    *(uint8_t*)0x7fff001fed9a = t399;
    *(uint8_t*)0x7fff001fed99 = t400;
    *(uint64_t*)0x7fff001fed98 = v4284;

    // 0x1416d98bd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4316;

    // 0x1416d98c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4329;

    // 0x1416d98d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4342;

    // 0x1416d9920: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t401;
    *(uint8_t*)0x7fff001fed16 = t402;
    *(uint8_t*)0x7fff001fed15 = t403;
    *(uint8_t*)0x7fff001fed14 = t404;
    *(uint8_t*)0x7fff001fed13 = t405;
    *(uint8_t*)0x7fff001fed12 = t406;
    *(uint8_t*)0x7fff001fed11 = t407;
    *(uint64_t*)0x7fff001fed10 = v4419;

    // 0x1416d993c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t408;
    *(uint8_t*)0x7fff001fed0e = t409;
    *(uint8_t*)0x7fff001fed0d = t410;
    *(uint8_t*)0x7fff001fed0c = t411;
    *(uint8_t*)0x7fff001fed0b = t412;
    *(uint8_t*)0x7fff001fed0a = t413;
    *(uint8_t*)0x7fff001fed09 = t414;
    *(uint64_t*)0x7fff001fed08 = v4444;

    // 0x1416d9947: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0xf8;
    *(uint8_t*)0x7fff001fedcd = 0xa4;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0xad;
    *(uint64_t*)0x7fff001fedc8 = v4459;

    // 0x1416d994f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t415;
    *(uint8_t*)0x7fff001fedb6 = t416;
    *(uint8_t*)0x7fff001fedb5 = t417;
    *(uint8_t*)0x7fff001fedb4 = t418;
    *(uint8_t*)0x7fff001fedb3 = t419;
    *(uint8_t*)0x7fff001fedb2 = t420;
    *(uint8_t*)0x7fff001fedb1 = t421;
    *(uint64_t*)0x7fff001fedb0 = v4472;

    // 0x1416d9957: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v4485;

    // 0x1416d995f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4498;

    // 0x1416d9967: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v4511;

    // 0x1416d9975: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t436;
    *(uint8_t*)0x7fff001fed06 = t437;
    *(uint8_t*)0x7fff001fed05 = t438;
    *(uint8_t*)0x7fff001fed04 = t439;
    *(uint8_t*)0x7fff001fed03 = t440;
    *(uint8_t*)0x7fff001fed02 = t441;
    *(uint8_t*)0x7fff001fed01 = t442;
    *(uint64_t*)0x7fff001fed00 = v4524;

    // 0x1416d9983: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t443;
    *(uint8_t*)0x7fff001fed56 = t444;
    *(uint8_t*)0x7fff001fed55 = t445;
    *(uint8_t*)0x7fff001fed54 = t446;
    *(uint8_t*)0x7fff001fed53 = t447;
    *(uint8_t*)0x7fff001fed52 = t448;
    *(uint8_t*)0x7fff001fed51 = t449;
    *(uint64_t*)0x7fff001fed50 = v4537;

    // 0x1416d9991: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v4550;

    // 0x1416d999c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t457;
    *(uint8_t*)0x7fff001fed46 = t458;
    *(uint8_t*)0x7fff001fed45 = t459;
    *(uint8_t*)0x7fff001fed44 = t460;
    *(uint8_t*)0x7fff001fed43 = t461;
    *(uint8_t*)0x7fff001fed42 = t462;
    *(uint8_t*)0x7fff001fed41 = t463;
    *(uint64_t*)0x7fff001fed40 = v4563;

    // 0x1416d99aa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t464;
    *(uint8_t*)0x7fff001fecfe = t465;
    *(uint8_t*)0x7fff001fecfd = t466;
    *(uint8_t*)0x7fff001fecfc = t467;
    *(uint8_t*)0x7fff001fecfb = t468;
    *(uint8_t*)0x7fff001fecfa = t469;
    *(uint8_t*)0x7fff001fecf9 = t470;
    *(uint64_t*)0x7fff001fecf8 = v4576;

    // 0x1416d99c3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4593;

    // 0x1416d9a11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4676;

    // 0x1416d9a57: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x53;
    *(uint8_t*)0x7fff001fed2e = 0xd9;
    *(uint8_t*)0x7fff001fed2d = 0x2;
    *(uint8_t*)0x7fff001fed2c = 0xfd;
    *(uint8_t*)0x7fff001fed2b = 0x31;
    *(uint8_t*)0x7fff001fed2a = 0xa2;
    *(uint8_t*)0x7fff001fed29 = 0x7b;
    *(uint64_t*)0x7fff001fed28 = v4779;

    // 0x1416d9b3a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xdb;
    *(uint8_t*)0x7fff001fed96 = 0x13;
    *(uint8_t*)0x7fff001fed95 = 0x93;
    *(uint8_t*)0x7fff001fed94 = 0xdc;
    *(uint8_t*)0x7fff001fed93 = 0x87;
    *(uint8_t*)0x7fff001fed92 = 0xad;
    *(uint8_t*)0x7fff001fed91 = 0x79;
    *(uint64_t*)0x7fff001fed90 = v5047;

    // 0x1416d9bb2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x2;
    *(uint8_t*)0x7fff001fed99 = 0x5f;
    *(uint64_t*)0x7fff001fed98 = v5177;

    // 0x1416d9c93: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x8b;
    *(uint8_t*)0x7fff001fed76 = 0x46;
    *(uint8_t*)0x7fff001fed75 = 0x23;
    *(uint8_t*)0x7fff001fed74 = 0x49;
    *(uint8_t*)0x7fff001fed73 = 0x1d;
    *(uint8_t*)0x7fff001fed72 = 0x52;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v5436;

    // 0x1416d9cec: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb565b2eac9bd5501;

    // 0x1416d9d1c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5597;

    // 0x1416d9d2e: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0xd0;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0x93;
    *(uint8_t*)0x7fff001fed83 = 0x15;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0xd7;
    *(uint64_t*)0x7fff001fed80 = v5626;

    // 0x1416d9d5c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5684;

    // 0x1416d9d8e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5729;

    // 0x1416d9da0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5744;

    // 0x1416d9dd5: movzx ecx, r9b
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x1416d9ddd: and r10d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1416d9de0: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t474;
    *(uint8_t*)0x7fff001fede6 = t475;
    *(uint8_t*)0x7fff001fede5 = t476;
    *(uint8_t*)0x7fff001fede4 = t477;
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint64_t*)0x7fff001fede0 = v5815;

    // 0x1416d9df2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t481;
    *(uint8_t*)0x7fff001fed8e = t482;
    *(uint8_t*)0x7fff001fed8d = t483;
    *(uint8_t*)0x7fff001fed8c = t484;
    *(uint8_t*)0x7fff001fed8b = t485;
    *(uint8_t*)0x7fff001fed8a = t486;
    *(uint8_t*)0x7fff001fed89 = t487;
    *(uint64_t*)0x7fff001fed88 = v5844;

    // 0x1416d9ed5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t488;
    *(uint8_t*)0x7fff001fedd6 = t489;
    *(uint8_t*)0x7fff001fedd5 = t490;
    *(uint8_t*)0x7fff001fedd4 = t491;
    *(uint8_t*)0x7fff001fedd3 = t492;
    *(uint8_t*)0x7fff001fedd2 = t493;
    *(uint8_t*)0x7fff001fedd1 = t494;
    *(uint64_t*)0x7fff001fedd0 = v6122;

    // 0x1416d9fa8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t495;
    *(uint8_t*)0x7fff001fedae = t496;
    *(uint8_t*)0x7fff001fedad = t497;
    *(uint8_t*)0x7fff001fedac = t498;
    *(uint8_t*)0x7fff001fedab = t499;
    *(uint8_t*)0x7fff001fedaa = t500;
    *(uint8_t*)0x7fff001feda9 = t501;
    *(uint64_t*)0x7fff001feda8 = v6426;

    // 0x1416da058: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da060: cmp r8, rdx
    *(bytes<0>*)<sym> = v6625;

    // 0x1416da0d5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6859;

    // 0x1416da0e0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v6881;

    // 0x1416da13b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t509;
    *(uint8_t*)0x7fff001fedb6 = t510;
    *(uint8_t*)0x7fff001fedb5 = t511;
    *(uint8_t*)0x7fff001fedb4 = t512;
    *(uint8_t*)0x7fff001fedb3 = t513;
    *(uint8_t*)0x7fff001fedb2 = t514;
    *(uint8_t*)0x7fff001fedb1 = t515;
    *(uint64_t*)0x7fff001fedb0 = v6981;

    // 0x1416da145: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7009;

    // 0x1416da153: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t516;
    *(uint8_t*)0x7fff001feda6 = t517;
    *(uint8_t*)0x7fff001feda5 = t518;
    *(uint8_t*)0x7fff001feda4 = t519;
    *(uint8_t*)0x7fff001feda3 = t520;
    *(uint8_t*)0x7fff001feda2 = t521;
    *(uint8_t*)0x7fff001feda1 = t522;
    *(uint64_t*)0x7fff001feda0 = v7039;

    // 0x1416da164: or eax, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1416da167: lea r14d, [rbx + r11]
    *(bytes<0>*)<sym> = t523;

    // 0x1416da17e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t524;
    *(uint8_t*)0x7fff001fee1e = t525;
    *(uint8_t*)0x7fff001fee1d = t526;
    *(uint8_t*)0x7fff001fee1c = t527;
    *(uint8_t*)0x7fff001fee1b = t528;
    *(uint8_t*)0x7fff001fee1a = t529;
    *(uint8_t*)0x7fff001fee19 = t530;
    *(uint64_t*)0x7fff001fee18 = v7097;

    // 0x1416da189: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t531;
    *(uint8_t*)0x7fff001fedf6 = t532;
    *(uint8_t*)0x7fff001fedf5 = t533;
    *(uint8_t*)0x7fff001fedf4 = t534;
    *(uint8_t*)0x7fff001fedf3 = t535;
    *(uint8_t*)0x7fff001fedf2 = t536;
    *(uint8_t*)0x7fff001fedf1 = t537;
    *(uint64_t*)0x7fff001fedf0 = v7119;

    // 0x1416da198: and edx, r13d
    *(bytes<0>*)<sym> = t538;

    // 0x1416da1b2: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t539;

    // 0x1416da1b6: or r9d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x1416da1bc: cmp esi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1416da1c5: cmp r14d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1416da1cc: add r8d, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x1416da1d2: and edi, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x1416da1d5: sub r8d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1416da1d8: sub r8d, r12d
    *(bytes<0>*)<sym> = t544;

    // 0x1416da1db: and r13d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x1416da1f5: cmp ecx, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1416da1fa: add eax, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x1416da1fd: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t548;

    // 0x1416da20b: cmp r13d, edi
    *(bytes<0>*)<sym> = t549;

    // 0x1416da229: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v7376;

    // 0x1416da22d: add r9d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x1416da230: neg r9d
    *(bytes<0>*)<sym> = t551;

    // 0x1416da233: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t552;

    // 0x1416da25f: movzx eax, dil
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x1416da273: or eax, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1416da275: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t523;

    // 0x1416da27c: sub r14d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x1416da291: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t557;
    *(uint8_t*)0x7fff001fee2e = t558;
    *(uint8_t*)0x7fff001fee2d = t559;
    *(uint8_t*)0x7fff001fee2c = t560;
    *(uint8_t*)0x7fff001fee2b = t561;
    *(uint8_t*)0x7fff001fee2a = t562;
    *(uint8_t*)0x7fff001fee29 = t563;
    *(uint64_t*)0x7fff001fee28 = v7536;

    // 0x1416da29e: mov esi, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x1416da2a1: and esi, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1416da2a4: and ecx, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x1416da2a7: and r14d, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x1416da2b8: mov r11d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1416da2bb: and r11d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x1416da2be: lea ebx, [rdx + rax]
    *(bytes<0>*)<sym> = t567;

    // 0x1416da2c1: or eax, edx
    *(bytes<0>*)<sym> = t567;

    // 0x1416da2c6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da2cf: cmp r14d, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x1416da2db: and edi, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x1416da2e0: sub ebx, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x1416da2e3: and r9d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x1416da2ff: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da309: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416da318: cmp r9d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1416da31e: add eax, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x1416da321: neg eax
    *(bytes<0>*)<sym> = t575;

    // 0x1416da323: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t576;

    // 0x1416da34a: movzx ecx, r15b
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x1416da3dc: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v8023;

    // 0x1416da3e7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t586;
    *(uint8_t*)0x7fff001fee4e = t587;
    *(uint8_t*)0x7fff001fee4d = t588;
    *(uint8_t*)0x7fff001fee4c = t589;
    *(uint8_t*)0x7fff001fee4b = t590;
    *(uint8_t*)0x7fff001fee4a = t591;
    *(uint8_t*)0x7fff001fee49 = t592;
    *(uint64_t*)0x7fff001fee48 = v8036;

    // 0x1416da3f0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t593;
    *(uint8_t*)0x7fff001fee76 = t594;
    *(uint8_t*)0x7fff001fee75 = t595;
    *(uint8_t*)0x7fff001fee74 = t596;
    *(uint8_t*)0x7fff001fee73 = t597;
    *(uint8_t*)0x7fff001fee72 = t598;
    *(uint8_t*)0x7fff001fee71 = t599;
    *(uint64_t*)0x7fff001fee70 = v8049;

    // 0x1416da3f9: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t600;
    *(uint8_t*)0x7fff001fee8e = t601;
    *(uint8_t*)0x7fff001fee8d = t602;
    *(uint8_t*)0x7fff001fee8c = t603;
    *(uint8_t*)0x7fff001fee8b = t604;
    *(uint8_t*)0x7fff001fee8a = t605;
    *(uint8_t*)0x7fff001fee89 = t606;
    *(uint64_t*)0x7fff001fee88 = v8062;

    // 0x1416da405: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v8075;

    // 0x1416da40a: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v7978;

    // 0x1416da469: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t621;
    *(uint8_t*)0x7fff001fef3e = t622;
    *(uint8_t*)0x7fff001fef3d = t623;
    *(uint8_t*)0x7fff001fef3c = t624;
    *(uint8_t*)0x7fff001fef3b = t625;
    *(uint8_t*)0x7fff001fef3a = t626;
    *(uint8_t*)0x7fff001fef39 = t627;
    *(uint64_t*)0x7fff001fef38 = v8194;

    // 0x1416da478: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t628;
    *(uint8_t*)0x7fff001fef46 = t629;
    *(uint8_t*)0x7fff001fef45 = t630;
    *(uint8_t*)0x7fff001fef44 = t631;
    *(uint8_t*)0x7fff001fef43 = t632;
    *(uint8_t*)0x7fff001fef42 = t633;
    *(uint8_t*)0x7fff001fef41 = t634;
    *(uint64_t*)0x7fff001fef40 = v8213;

    // 0x1416da495: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t635;
    *(uint8_t*)0x7fff001fef66 = t636;
    *(uint8_t*)0x7fff001fef65 = t637;
    *(uint8_t*)0x7fff001fef64 = t638;
    *(uint8_t*)0x7fff001fef63 = t639;
    *(uint8_t*)0x7fff001fef62 = t640;
    *(uint8_t*)0x7fff001fef61 = t641;
    *(uint64_t*)0x7fff001fef60 = v8252;

    // 0x1416da4a4: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t642;
    *(uint8_t*)0x7fff001fef96 = t643;
    *(uint8_t*)0x7fff001fef95 = t644;
    *(uint8_t*)0x7fff001fef94 = t645;
    *(uint8_t*)0x7fff001fef93 = t646;
    *(uint8_t*)0x7fff001fef92 = t647;
    *(uint8_t*)0x7fff001fef91 = t648;
    *(uint64_t*)0x7fff001fef90 = v8271;

    // 0x1416da4d9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t649;
    *(uint8_t*)0x7fff001fef9e = t650;
    *(uint8_t*)0x7fff001fef9d = t651;
    *(uint8_t*)0x7fff001fef9c = t652;
    *(uint8_t*)0x7fff001fef9b = t653;
    *(uint8_t*)0x7fff001fef9a = t654;
    *(uint8_t*)0x7fff001fef99 = t655;
    *(uint64_t*)0x7fff001fef98 = v8332;

    // 0x1416da4e8: mov eax, r10d
    *(bytes<0>*)<sym> = t656;

    // 0x1416da4eb: and eax, 0x350c1014
    *(bytes<0>*)<sym> = t657;

    // 0x1416da4f0: add eax, eax
    *(bytes<0>*)<sym> = t658;

    // 0x1416da536: and r10d, 0x29228b63
    *(bytes<0>*)<sym> = t659;

    // 0x1416da53d: cmp rdi, r8
    *(bytes<0>*)<sym> = t660;

    // 0x1416da540: adc edx, 0
    *(bytes<0>*)<sym> = t661;

    // 0x1416da546: cmp rdi, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x1416da549: sbb edx, r10d
    *(bytes<0>*)<sym> = t663;

    // 0x1416da54c: add edx, 0x149145b1
    *(bytes<0>*)<sym> = t664;

    // 0x1416da5ac: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v8642;

    // 0x1416da626: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v8763;

    // 0x1403ebfb1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x1403ebfb6;

    // 0x1403ebfbe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x1403ebfc2;

    // 0x140025f90: push r14
    *(uint8_t*)0x7fff001feff7 = t679;
    *(uint8_t*)0x7fff001feff6 = t680;
    *(uint8_t*)0x7fff001feff5 = t681;
    *(uint8_t*)0x7fff001feff4 = t682;
    *(uint8_t*)0x7fff001feff3 = t683;
    *(uint8_t*)0x7fff001feff2 = t684;
    *(uint8_t*)0x7fff001feff1 = t685;
    *(uint64_t*)0x7fff001feff0 = v9032;

    // 0x140025f92: push rsi
    *(uint8_t*)0x7fff001fefef = t686;
    *(uint8_t*)0x7fff001fefee = t687;
    *(uint8_t*)0x7fff001fefed = t688;
    *(uint8_t*)0x7fff001fefec = t689;
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint64_t*)0x7fff001fefe8 = v9040;

    // 0x140025f93: push rdi
    *(uint8_t*)0x7fff001fefe7 = t693;
    *(uint8_t*)0x7fff001fefe6 = t694;
    *(uint8_t*)0x7fff001fefe5 = t695;
    *(uint8_t*)0x7fff001fefe4 = t696;
    *(uint8_t*)0x7fff001fefe3 = t697;
    *(uint8_t*)0x7fff001fefe2 = t698;
    *(uint8_t*)0x7fff001fefe1 = t699;
    *(uint64_t*)0x7fff001fefe0 = v9072;

    // 0x140025f94: push rbx
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v9070;

    // 0x140025fd2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t707;
    *(uint8_t*)0x7fff001ff096 = t708;
    *(uint8_t*)0x7fff001ff095 = t709;
    *(uint8_t*)0x7fff001ff094 = t710;
    *(uint8_t*)0x7fff001ff093 = t711;
    *(uint8_t*)0x7fff001ff092 = t712;
    *(uint8_t*)0x7fff001ff091 = t713;
    *(uint64_t*)0x7fff001ff090 = v9026;

    // 0x14002600d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x14002600f;

    // 0x90460cb12896ba5d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t714;
    *(uint8_t*)0x90460cb12896ba5d = t714;

    // 0x90460cb12896ba5f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t715;
    *(uint8_t*)0x90460cb12896ba5d = t715;

    // 0x90460cb12896ba61: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t716;
    *(uint8_t*)0x90460cb12896ba5d = t716;

    // 0x90460cb12896ba63: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t717;
    *(uint8_t*)0x90460cb12896ba5d = t717;

    // 0x90460cb12896ba65: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t718;
    *(uint8_t*)0x90460cb12896ba5d = t718;

    // 0x90460cb12896ba67: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t719;
    *(uint8_t*)0x90460cb12896ba5d = t719;

    // 0x90460cb12896ba69: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t720;
    *(uint8_t*)0x90460cb12896ba5d = t720;

    // 0x90460cb12896ba6b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t721;
    *(uint8_t*)0x90460cb12896ba5d = t721;

    // 0x90460cb12896ba6d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t722;
    *(uint8_t*)0x90460cb12896ba5d = t722;

    // 0x90460cb12896ba6f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t723;
    *(uint8_t*)0x90460cb12896ba5d = t723;

    // 0x90460cb12896ba71: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t724;
    *(uint8_t*)0x90460cb12896ba5d = t724;

    // 0x90460cb12896ba73: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t725;
    *(uint8_t*)0x90460cb12896ba5d = t725;

    // 0x90460cb12896ba75: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t726;
    *(uint8_t*)0x90460cb12896ba5d = t726;

    // 0x90460cb12896ba77: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t727;
    *(uint8_t*)0x90460cb12896ba5d = t727;

    // 0x90460cb12896ba79: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t728;
    *(uint8_t*)0x90460cb12896ba5d = t728;

    // 0x90460cb12896ba7b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t729;
    *(uint8_t*)0x90460cb12896ba5d = t729;

    // 0x90460cb12896ba7d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t730;
    *(uint8_t*)0x90460cb12896ba5d = t730;

    // 0x90460cb12896ba7f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t731;
    *(uint8_t*)0x90460cb12896ba5d = t731;

    // 0x90460cb12896ba81: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t732;
    *(uint8_t*)0x90460cb12896ba5d = t732;

    // 0x90460cb12896ba83: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t733;
    *(uint8_t*)0x90460cb12896ba5d = t733;

    // 0x90460cb12896ba85: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t734;
    *(uint8_t*)0x90460cb12896ba5d = t734;

    // 0x90460cb12896ba87: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t735;
    *(uint8_t*)0x90460cb12896ba5d = t735;

    // 0x90460cb12896ba89: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t736;
    *(uint8_t*)0x90460cb12896ba5d = t736;

    // 0x90460cb12896ba8b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t737;
    *(uint8_t*)0x90460cb12896ba5d = t737;

    // 0x90460cb12896ba8d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t738;
    *(uint8_t*)0x90460cb12896ba5d = t738;

    // 0x90460cb12896ba8f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t739;
    *(uint8_t*)0x90460cb12896ba5d = t739;

    // 0x90460cb12896ba91: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t740;
    *(uint8_t*)0x90460cb12896ba5d = t740;

    // 0x90460cb12896ba93: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t741;
    *(uint8_t*)0x90460cb12896ba5d = t741;

    // 0x90460cb12896ba95: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t742;
    *(uint8_t*)0x90460cb12896ba5d = t742;

    // 0x90460cb12896ba97: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t743;
    *(uint8_t*)0x90460cb12896ba5d = t743;

    // 0x90460cb12896ba99: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t744;
    *(uint8_t*)0x90460cb12896ba5d = t744;

    // 0x90460cb12896ba9b: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t745;
    *(uint8_t*)0x90460cb12896ba5d = t745;

    // 0x90460cb12896ba9d: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t746;
    *(uint8_t*)0x90460cb12896ba5d = t746;

    // 0x90460cb12896ba9f: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t747;
    *(uint8_t*)0x90460cb12896ba5d = t747;

    // 0x90460cb12896baa1: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t748;
    *(uint8_t*)0x90460cb12896ba5d = t748;

    // 0x90460cb12896baa3: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t749;
    *(uint8_t*)0x90460cb12896ba5d = t749;

    // 0x90460cb12896baa5: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t750;
    *(uint8_t*)0x90460cb12896ba5d = t750;

    // 0x90460cb12896baa7: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t751;
    *(uint8_t*)0x90460cb12896ba5d = t751;

    // 0x90460cb12896baa9: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t752;
    *(uint8_t*)0x90460cb12896ba5d = t752;

    // 0x90460cb12896baab: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t753;
    *(uint8_t*)0x90460cb12896ba5d = t753;

    // 0x90460cb12896baad: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t754;
    *(uint8_t*)0x90460cb12896ba5d = t754;

    // 0x90460cb12896baaf: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t755;
    *(uint8_t*)0x90460cb12896ba5d = t755;

    // 0x90460cb12896bab1: add byte ptr [rax], al
    *(uint8_t*)0x90460cb12896ba5d = t756;
    *(uint8_t*)0x90460cb12896ba5d = t756;
```
