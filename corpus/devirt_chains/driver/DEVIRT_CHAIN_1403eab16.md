# Devirtualized pseudocode — chain driver_1403eab16

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eab16` |
| seed | `0x99c0f3c26716f6d9` |
| insns_emulated | `3653` |
| expected_insns | `1125` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf7b5cc74763f5bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 6270 |
| stmts after lifting | 2458 |
| constant-only writes before fold | 1255 |
| constant-only writes after fold  | 1255 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 567 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xf7b5cc74763e27b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf7b5cc74763f5c1
```

## CSE common sub-expressions

```
    t1 = (v2798 + v2867)
    t2 = (v2944 - v2936)
    t3 = (v2954 + v2946)
    t4 = (v2964 + v2936)
    t5 = (v3021 ^ v3017)
    t6 = (v3023 * v3017)
    t7 = (v3034 >> 0x3c)
    t8 = (v3043 >> 0x20)
    t9 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t10 = (v3052 ^ v3030)
   t11 = (v3059 * v3017)
   t12 = (v3072 ^ v3070)
   t13 = (v3074 * v3070)
   t14 = (v3085 >> 0x3c)
   t15 = (v3094 >> 0x20)
   t16 = (v3096 >> (zext<64>(extract<7:0>(v3087)) & 0x3f))
   t17 = (v3112 ^ v3110)
   t18 = (v3125 * v3110)
   t19 = (v3136 >> 0x3c)
   t20 = (v3145 >> 0x20)
   t21 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t22 = (v3103 ^ v3081)
   t23 = (v3161 * v3070)
   t24 = (v3154 ^ v3132)
   t25 = (v3172 * v3110)
   t26 = (v3185 ^ v3183)
   t27 = (v3187 * v3183)
   t28 = (v3198 >> 0x3c)
   t29 = (v3207 >> 0x20)
   t30 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t31 = (v3216 ^ v3194)
   t32 = (v3223 * v3183)
   t33 = (v3066 ^ v3168)
   t34 = zext<?>(v3241)
   t35 = (v3246 ^ v3244)
   t36 = (v3248 * v3244)
   t37 = (v3259 >> 0x3c)
   t38 = (v3268 >> 0x20)
   t39 = (v3270 >> (zext<64>(extract<7:0>(v3261)) & 0x3f))
   t40 = (v3179 ^ v3168)
   t41 = (v3230 ^ v3168)
   t42 = (v3277 ^ v3255)
   t43 = (v3298 * v3244)
   t44 = (v3311 ^ v3309)
   t45 = (v3313 * v3309)
   t46 = (v3324 >> 0x3c)
   t47 = (v3333 >> 0x20)
   t48 = (v3335 >> (zext<64>(extract<7:0>(v3326)) & 0x3f))
   t49 = (v3353 ^ v3351)
   t50 = (v3355 * v3351)
   t51 = (v3366 >> 0x3c)
   t52 = (v3375 >> 0x20)
   t53 = (v3377 >> (zext<64>(extract<7:0>(v3368)) & 0x3f))
   t54 = (v3342 ^ v3320)
   t55 = (v3391 * v3309)
   t56 = (v3384 ^ v3362)
   t57 = (v3402 * v3351)
   t58 = (v3242 ^ v3415)
   t59 = (v3417 * v3415)
   t60 = (v3428 >> 0x3c)
   t61 = (v3437 >> 0x20)
   t62 = (v3439 >> (zext<64>(extract<7:0>(v3430)) & 0x3f))
   t63 = (v3446 ^ v3424)
   t64 = (v3453 * v3415)
   t65 = (v3398 ^ v3305)
   t66 = (v3409 ^ v3305)
   t67 = (v3460 ^ v3305)
   t68 = zext<?>(v3485)
   t69 = (v3500 ^ v3478)
   t70 = concat(0x0, ((v3514 == 1) ? 0x1 : 0x0))
   t71 = (v3536 ^ v3471)
   t72 = concat(0x0, ((v3550 == 1) ? 0x1 : 0x0))
   t73 = (v3576 ^ v3464)
   t74 = (v3600 ^ v3291)
   t75 = concat(0x0, ((v3614 == 1) ? 0x1 : 0x0))
   t76 = (v3636 ^ v3284)
   t77 = (v3649 ^ v3234)
   t78 = concat(extract<63:8>(v3471), 0x0)
   t79 = (v4410 ^ v4406)
   t80 = (v4412 * v4406)
   t81 = (v4423 >> 0x3c)
   t82 = (v4432 >> 0x20)
   t83 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t84 = (v4441 ^ v4419)
   t85 = (v4448 * v4406)
   t86 = (v4463 ^ v4461)
   t87 = (v4465 * v4461)
   t88 = (v4476 >> 0x3c)
   t89 = (v4485 >> 0x20)
   t90 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t91 = (v4494 ^ v4472)
   t92 = (v4501 * v4461)
   t93 = (v4508 ^ v4459)
   t94 = (v4521 ^ v4519)
   t95 = (v4523 * v4519)
   t96 = (v4534 >> 0x3c)
   t97 = (v4543 >> 0x20)
   t98 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t99 = (v4559 ^ v4512)
  t100 = (v4552 ^ v4530)
  t101 = (v4568 * v4519)
  t102 = (v4575 ^ v4459)
  t103 = (v4597 ^ v4579)
  t104 = (v4599 | v4561)
  t105 = (v4408 ^ v4613)
  t106 = (v4615 * v4613)
  t107 = (v4626 >> 0x3c)
  t108 = (v4635 >> 0x20)
  t109 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
  t110 = (v4644 ^ v4622)
  t111 = (v4651 * v4613)
  t112 = (v4658 ^ v4459)
  t113 = (v4669 ^ v4662)
  t114 = (v4671 | v4606)
  t115 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
  t116 = (v3638 | v3609)
  t117 = (v4727 | v3651)
  t118 = concat(0x0, ((v4846 == 0) ? 0x1 : 0x0))
  t119 = (v4850 | v3509)
  t120 = zext<?>(v4859)
  t121 = (v4852 | v3545)
  t122 = concat(0x0, ((v4879 == 0) ? 0x1 : 0x0))
  t123 = zext<?>(v4883)
  t124 = (v4884 | v3796)
  t125 = (v4891 | v4821)
  t126 = (v4905 * v4898)
  t127 = (v4911 + v4907)
  t128 = (v4913 * v2055)
  t129 = (v5189 - v4979)
  t130 = (v5191 + v5178)
  t131 = (v5199 - v5117)
  t132 = (v5207 - v5142)
  t133 = (v5223 + v5215)
  t134 = concat(0x0, ((v3656 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((v3656 == 1) ? 0x1 : 0x0) & ((v3643 == 1) ? 0x1 : 0x0)))
  t136 = concat(extract<63:8>(v5886), (extract<7:0>(v3485) ^ 0x1))
  t137 = zext<?>(v5896)
  t138 = zext<?>(v5911)
  t139 = zext<?>(v5921)
  t140 = (v5922 | v5897)
  t141 = concat(0x0, (((v3550 == 1) ? 0x1 : 0x0) & ((v3583 == 1) ? 0x1 : 0x0)))
  t142 = zext<?>(v5957)
  t143 = zext<?>(v5967)
  t144 = (v5968 | v5929)
  t145 = (v5984 * v5982)
  t146 = (v5992 + v5988)
  t147 = (v5988 - v6002)
  t148 = (v6016 + v6006)
  t149 = (v6046 + v6038)
  t150 = (v6038 + v5864)
  t151 = (v6060 - v6056)
  t152 = (v6070 + v6062)
  t153 = (v6082 ^ v6080)
  t154 = (v6084 * v6080)
  t155 = (v6095 >> 0x3c)
  t156 = (v6104 >> 0x20)
  t157 = (v6106 >> (zext<64>(extract<7:0>(v6097)) & 0x3f))
  t158 = (v6113 ^ v6091)
  t159 = (v6120 * v6080)
  t160 = (v6127 ^ v4459)
  t161 = (v6131 + v6038)
  t162 = (v6038 - v6150)
  t163 = (v6160 + v6152)
  t164 = (v6142 - v6056)
  t165 = (v6198 + v6190)
  t166 = (v6212 * v5986)
  t167 = (v6220 + v4938)
  t168 = (v6237 + v6002)
  t169 = (v6253 + v6150)
  t170 = (v6277 + v6269)
  t171 = (v6422 - v6432)
  t172 = zext<?>(v6526)
  t173 = zext<?>(v6534)
  t174 = (v6549 - v6547)
  t175 = (v6577 + v6547)
  t176 = (v6224 * v6524)
  t177 = (v6615 * v6600)
  t178 = (v6617 + v6524)
  t179 = zext<?>(v6631)
  t180 = zext<?>(v6634)
  t181 = zext<?>(v6642)
  t182 = (v6657 >> 0x1a)
  t183 = zext<?>(v6668)
  t184 = zext<?>(v6671)
  t185 = zext<?>(v6688)
  t186 = zext<?>(v6691)
  t187 = concat(0x0, (((~(v6725) & ~(v6729)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6743)
  t189 = zext<?>(v6759)
  t190 = zext<?>(v6768)
  t191 = (v6760 << 0x1a)
  t192 = (v6659 >> 0x34)
  t193 = zext<?>(v6817)
  t194 = concat(0x0, (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6955)
  t196 = zext<?>(v6964)
  t197 = concat(0x0, ((v6985 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6989)
  t199 = zext<?>(v6997)
  t200 = zext<?>(v7005)
  t201 = zext<?>(v7016)
  t202 = zext<?>(v7033)
  t203 = (v7042 & v6783)
  t204 = (v7034 << 0x34)
  t205 = (v7044 | v7051)
  t206 = (v7065 * v6600)
  t207 = (v7071 - v3019)
  t208 = (v7073 + v7058)
  t209 = (v6621 + v7091)
  t210 = (v7067 - v7091)
  t211 = (v7111 + v7095)
  t212 = zext<?>(v7134)
  t213 = (v7137 * v7135)
  t214 = (v7143 * v7135)
  t215 = (v7149 * v7139)
  t216 = (v7151 + v7145)
  t217 = (v7155 - v7188)
  t218 = (v7200 + v7192)
  t219 = (v7319 - v7058)
  t220 = (v7331 + v7058)
  t221 = (v7354 * v7135)
  t222 = (v7360 * v7139)
  t223 = (v7362 + v7356)
  t224 = (v7212 - v7376)
  t225 = (v7188 + v7366)
  t226 = (v7392 + v7376)
  t227 = zext<?>(v7510)
  t228 = concat(extract<63:8>(v7511), (((v3614 == 1) ? 0x1 : 0x0) & v5918))
  t229 = concat(extract<63:8>(v7520), (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))
  t230 = zext<?>(v7529)
  t231 = concat(extract<63:8>(v7532), (v5956 & ((v3514 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v7532), ((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918))))
  t233 = concat(extract<63:16>(v7532), (zext<?>(((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))) * 0x4e))
  t234 = zext<?>(v7584)
  t235 = concat(extract<63:8>(v7585), (extract<7:0>((zext<?>(((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))) * 0x4e)) + 0x55))
  t236 = concat(extract<63:8>(v7580), 0xdd)
  t237 = concat(extract<63:8>(v7580), (0xdd - (extract<7:0>((zext<?>(((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))) * 0x4e)) + 0x55)))
  t238 = concat(extract<63:16>(v7532), 0x0)
  t239 = concat(0x1d426a, (0x7b - (extract<7:0>((zext<?>(((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))) * 0x4e)) + 0x55)))
  t240 = zext<?>(v7648)
  t241 = concat(0x0, (0xb4 - extract<7:0>((v7587 + v7616))))
  t242 = concat(extract<63:8>(v7649), extract<7:0>((v7587 + v7616)))
  t243 = concat(0x1d426a, ((0x7b - (extract<7:0>((zext<?>(((v5956 & ((v3514 == 1) ? 0x1 : 0x0)) | (v5895 | (((v3614 == 1) ? 0x1 : 0x0) & v5918)))) * 0x4e)) + 0x55)) + 0xf0))
  t244 = zext<?>(v7742)
  t245 = concat(extract<63:16>(v7743), 0x0)
  t246 = concat(extract<63:8>(v7747), extract<7:0>((v7587 + v7616)))
  t247 = concat(extract<63:8>(v7649), ((v3583 == 1) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v7649), (((v3583 == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0)))
  t249 = zext<?>(v7769)
  t250 = zext<?>(v7774)
  t251 = (v7775 | v5929)
  t252 = (v7782 * v7803)
  t253 = concat(extract<63:8>(v7770), 0x0)
  t254 = (v7811 + v7789)
  t255 = (v7866 - v7858)
  t256 = (v7893 - v7889)
  t257 = (v7915 - v7891)
  t258 = (v8012 >> 0x30)
  t259 = (v7998 >> 0x20)
  t260 = concat(extract<63:8>(v7891), 0xe1)
  t261 = concat(extract<63:8>(v7891), 0xbb)
  t262 = (v8268 * v8276)
  t263 = (v8276 * v8282)
  t264 = (v8288 + v8284)
  t265 = (v8284 - v8298)
  t266 = (v8310 + v8302)
  t267 = (v8332 + v8324)
  t268 = (v8324 - v8342)
  t269 = (v8354 + v8346)
  t270 = (v8376 + v8368)
  t271 = (v8398 + v8390)
  t272 = (v8278 + v8077)
  t273 = (v8412 + v8298)
  t274 = (v8428 + v8342)
  t275 = (v8468 + v8460)
  t276 = (v8470 + v6293)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2867)
  t362 = extract<55:48>(v2867)
  t363 = extract<47:40>(v2867)
  t364 = extract<39:32>(v2867)
  t365 = extract<31:24>(v2867)
  t366 = extract<23:16>(v2867)
  t367 = extract<15:8>(v2867)
  t368 = extract<63:56>(v2968)
  t369 = extract<55:48>(v2968)
  t370 = extract<47:40>(v2968)
  t371 = extract<39:32>(v2968)
  t372 = extract<31:24>(v2968)
  t373 = extract<23:16>(v2968)
  t374 = extract<15:8>(v2968)
  t375 = extract<63:56>(v3019)
  t376 = extract<55:48>(v3019)
  t377 = extract<47:40>(v3019)
  t378 = extract<39:32>(v3019)
  t379 = extract<31:24>(v3019)
  t380 = extract<23:16>(v3019)
  t381 = extract<15:8>(v3019)
  t382 = extract<31:0>(v2053)
  t383 = (v3241 >> 0x1f)
  t384 = extract<31:24>(v3485)
  t385 = extract<23:16>(v3485)
  t386 = extract<15:8>(v3485)
  t387 = extract<63:56>(v3509)
  t388 = extract<55:48>(v3509)
  t389 = extract<47:40>(v3509)
  t390 = extract<39:32>(v3509)
  t391 = extract<31:24>(v3509)
  t392 = extract<23:16>(v3509)
  t393 = extract<15:8>(v3509)
  t394 = ((v3514 == 1) ? 0x1 : 0x0)
  t395 = extract<31:0>(v3527)
  t396 = extract<63:56>(v3545)
  t397 = extract<55:48>(v3545)
  t398 = extract<47:40>(v3545)
  t399 = extract<39:32>(v3545)
  t400 = extract<31:24>(v3545)
  t401 = extract<23:16>(v3545)
  t402 = extract<15:8>(v3545)
  t403 = extract<63:56>(v3578)
  t404 = extract<55:48>(v3578)
  t405 = extract<47:40>(v3578)
  t406 = extract<39:32>(v3578)
  t407 = extract<31:24>(v3578)
  t408 = extract<23:16>(v3578)
  t409 = extract<15:8>(v3578)
  t410 = ((v3583 == 1) ? 0x1 : 0x0)
  t411 = extract<63:56>(v3609)
  t412 = extract<55:48>(v3609)
  t413 = extract<47:40>(v3609)
  t414 = extract<39:32>(v3609)
  t415 = extract<31:24>(v3609)
  t416 = extract<23:16>(v3609)
  t417 = extract<15:8>(v3609)
  t418 = ((v3614 == 1) ? 0x1 : 0x0)
  t419 = extract<31:0>(v3627)
  t420 = extract<63:56>(v3651)
  t421 = extract<55:48>(v3651)
  t422 = extract<47:40>(v3651)
  t423 = extract<39:32>(v3651)
  t424 = extract<31:24>(v3651)
  t425 = extract<23:16>(v3651)
  t426 = extract<15:8>(v3651)
  t427 = extract<63:56>(v4459)
  t428 = extract<55:48>(v4459)
  t429 = extract<47:40>(v4459)
  t430 = extract<39:32>(v4459)
  t431 = extract<31:24>(v4459)
  t432 = extract<23:16>(v4459)
  t433 = extract<15:8>(v4459)
  t434 = (extract<31:0>(v4848) & v3485)
  t435 = (extract<31:0>(v4881) & v4859)
  t436 = extract<63:56>(v4923)
  t437 = extract<55:48>(v4923)
  t438 = extract<47:40>(v4923)
  t439 = extract<39:32>(v4923)
  t440 = extract<31:24>(v4923)
  t441 = extract<23:16>(v4923)
  t442 = extract<15:8>(v4923)
  t443 = extract<63:56>(v4951)
  t444 = extract<55:48>(v4951)
  t445 = extract<47:40>(v4951)
  t446 = extract<39:32>(v4951)
  t447 = extract<31:24>(v4951)
  t448 = extract<23:16>(v4951)
  t449 = extract<15:8>(v4951)
  t450 = extract<63:56>(v4964)
  t451 = extract<55:48>(v4964)
  t452 = extract<47:40>(v4964)
  t453 = extract<39:32>(v4964)
  t454 = extract<31:24>(v4964)
  t455 = extract<23:16>(v4964)
  t456 = extract<15:8>(v4964)
  t457 = extract<63:56>(v4981)
  t458 = extract<55:48>(v4981)
  t459 = extract<47:40>(v4981)
  t460 = extract<39:32>(v4981)
  t461 = extract<31:24>(v4981)
  t462 = extract<23:16>(v4981)
  t463 = extract<15:8>(v4981)
  t464 = extract<63:56>(v4994)
  t465 = extract<55:48>(v4994)
  t466 = extract<47:40>(v4994)
  t467 = extract<39:32>(v4994)
  t468 = extract<31:24>(v4994)
  t469 = extract<23:16>(v4994)
  t470 = extract<15:8>(v4994)
  t471 = extract<63:56>(v5007)
  t472 = extract<55:48>(v5007)
  t473 = extract<47:40>(v5007)
  t474 = extract<39:32>(v5007)
  t475 = extract<31:24>(v5007)
  t476 = extract<23:16>(v5007)
  t477 = extract<15:8>(v5007)
  t478 = extract<63:56>(v5020)
  t479 = extract<55:48>(v5020)
  t480 = extract<47:40>(v5020)
  t481 = extract<39:32>(v5020)
  t482 = extract<31:24>(v5020)
  t483 = extract<23:16>(v5020)
  t484 = extract<15:8>(v5020)
  t485 = (extract<7:0>(v3485) ^ 0x1)
  t486 = zext<?>(v5895)
  t487 = extract<63:56>(v5897)
  t488 = extract<55:48>(v5897)
  t489 = extract<47:40>(v5897)
  t490 = extract<39:32>(v5897)
  t491 = extract<31:24>(v5896)
  t492 = extract<23:16>(v5896)
  t493 = extract<15:8>(v5896)
  t494 = (((v3656 == 1) ? 0x1 : 0x0) & ((v3643 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v5910)
  t496 = extract<31:24>(v5911)
  t497 = extract<23:16>(v5911)
  t498 = extract<15:8>(v5911)
  t499 = (v5911 & extract<31:0>(v3627))
  t500 = extract<63:56>(v5929)
  t501 = extract<55:48>(v5929)
  t502 = extract<47:40>(v5929)
  t503 = extract<39:32>(v5929)
  t504 = extract<31:24>(v5929)
  t505 = extract<23:16>(v5929)
  t506 = extract<15:8>(v5929)
  t507 = (((v3550 == 1) ? 0x1 : 0x0) & ((v3583 == 1) ? 0x1 : 0x0))
  t508 = zext<?>(v5956)
  t509 = extract<31:24>(v5957)
  t510 = extract<23:16>(v5957)
  t511 = extract<15:8>(v5957)
  t512 = (v5957 & extract<31:0>(v3527))
  t513 = extract<63:56>(v5986)
  t514 = extract<55:48>(v5986)
  t515 = extract<47:40>(v5986)
  t516 = extract<39:32>(v5986)
  t517 = extract<31:24>(v5986)
  t518 = extract<23:16>(v5986)
  t519 = extract<15:8>(v5986)
  t520 = extract<63:56>(v6293)
  t521 = extract<55:48>(v6293)
  t522 = extract<47:40>(v6293)
  t523 = extract<39:32>(v6293)
  t524 = extract<31:24>(v6293)
  t525 = extract<23:16>(v6293)
  t526 = extract<15:8>(v6293)
  t527 = extract<63:56>(v6503)
  t528 = extract<55:48>(v6503)
  t529 = extract<47:40>(v6503)
  t530 = extract<39:32>(v6503)
  t531 = extract<31:24>(v6503)
  t532 = extract<23:16>(v6503)
  t533 = extract<15:8>(v6503)
  t534 = extract<31:0>(v6524)
  t535 = extract<63:56>(v6581)
  t536 = extract<55:48>(v6581)
  t537 = extract<47:40>(v6581)
  t538 = extract<39:32>(v6581)
  t539 = extract<31:24>(v6581)
  t540 = extract<23:16>(v6581)
  t541 = extract<15:8>(v6581)
  t542 = extract<63:56>(v6600)
  t543 = extract<55:48>(v6600)
  t544 = extract<47:40>(v6600)
  t545 = extract<39:32>(v6600)
  t546 = extract<31:24>(v6600)
  t547 = extract<23:16>(v6600)
  t548 = extract<15:8>(v6600)
  t549 = (v6631 & 0x3ffffff)
  t550 = (v6534 & 0x3ffffff)
  t551 = extract<31:0>(v6661)
  t552 = (v6668 & 0x3ffffff)
  t553 = -(v6642)
  t554 = (v6688 & 0x3ffffff)
  t555 = -(extract<31:0>(v6731))
  t556 = (0x3ffffff & v6759)
  t557 = extract<31:0>(v6808)
  t558 = (v6768 - v6743)
  t559 = extract<63:56>(v6914)
  t560 = extract<55:48>(v6914)
  t561 = extract<47:40>(v6914)
  t562 = extract<39:32>(v6914)
  t563 = extract<31:24>(v6914)
  t564 = extract<23:16>(v6914)
  t565 = extract<15:8>(v6914)
  t566 = extract<63:56>(v6927)
  t567 = extract<55:48>(v6927)
  t568 = extract<47:40>(v6927)
  t569 = extract<39:32>(v6927)
  t570 = extract<31:24>(v6927)
  t571 = extract<23:16>(v6927)
  t572 = extract<15:8>(v6927)
  t573 = extract<63:56>(v6940)
  t574 = extract<55:48>(v6940)
  t575 = extract<47:40>(v6940)
  t576 = extract<39:32>(v6940)
  t577 = extract<31:24>(v6940)
  t578 = extract<23:16>(v6940)
  t579 = extract<15:8>(v6940)
  t580 = (v6691 + extract<31:0>(v6731))
  t581 = -(v6955)
  t582 = (v6964 & 0x3ffffff)
  t583 = (extract<31:0>(v6987) & extract<31:0>(v6731))
  t584 = (v6989 | extract<31:0>(v6953))
  t585 = (v6997 + v6817)
  t586 = (v7016 - v7005)
  t587 = extract<63:56>(v7115)
  t588 = extract<55:48>(v7115)
  t589 = extract<47:40>(v7115)
  t590 = extract<39:32>(v7115)
  t591 = extract<31:24>(v7115)
  t592 = extract<23:16>(v7115)
  t593 = extract<15:8>(v7115)
  t594 = extract<31:0>(v4994)
  t595 = extract<63:56>(v7335)
  t596 = extract<55:48>(v7335)
  t597 = extract<47:40>(v7335)
  t598 = extract<39:32>(v7335)
  t599 = extract<31:24>(v7335)
  t600 = extract<23:16>(v7335)
  t601 = extract<15:8>(v7335)
  t602 = extract<63:56>(v7408)
  t603 = extract<55:48>(v7408)
  t604 = extract<47:40>(v7408)
  t605 = extract<39:32>(v7408)
  t606 = extract<31:24>(v7408)
  t607 = extract<23:16>(v7408)
  t608 = extract<15:8>(v7408)
  t609 = extract<63:56>(v7427)
  t610 = extract<55:48>(v7427)
  t611 = extract<47:40>(v7427)
  t612 = extract<39:32>(v7427)
  t613 = extract<31:24>(v7427)
  t614 = extract<23:16>(v7427)
  t615 = extract<15:8>(v7427)
  t616 = extract<63:56>(v7456)
  t617 = extract<55:48>(v7456)
  t618 = extract<47:40>(v7456)
  t619 = extract<39:32>(v7456)
  t620 = extract<31:24>(v7456)
  t621 = extract<23:16>(v7456)
  t622 = extract<15:8>(v7456)
  t623 = extract<63:56>(v7491)
  t624 = extract<55:48>(v7491)
  t625 = extract<47:40>(v7491)
  t626 = extract<39:32>(v7491)
  t627 = extract<31:24>(v7491)
  t628 = extract<23:16>(v7491)
  t629 = extract<15:8>(v7491)
  t630 = extract<31:0>(v7580)
  t631 = extract<31:0>((v7587 + v7616))
  t632 = extract<31:0>(v7734)
  t633 = (((v3583 == 1) ? 0x1 : 0x0) & ((v3514 == 1) ? 0x1 : 0x0))
  t634 = zext<?>(v7768)
  t635 = (extract<31:0>(v7772) & v7769)
  t636 = extract<7:0>(v8014)
  t637 = extract<31:24>(v7998)
  t638 = extract<23:16>(v7998)
  t639 = extract<15:8>(v7998)
  t640 = extract<7:0>(v7998)
  t641 = extract<31:0>(v7998)
  t642 = extract<15:8>(v8032)
  t643 = extract<7:0>(v8032)
  t644 = extract<15:0>(v8032)
  t645 = extract<7:0>(v8544)
  t646 = (0x2 * extract<7:0>(v8544))
  t647 = (0x3 * extract<7:0>(v8544))
  t648 = (0x4 * extract<7:0>(v8544))
  t649 = (0x5 * extract<7:0>(v8544))
  t650 = (0x6 * extract<7:0>(v8544))
  t651 = (0x7 * extract<7:0>(v8544))
  t652 = (0x8 * extract<7:0>(v8544))
  t653 = (0x9 * extract<7:0>(v8544))
  t654 = (0xa * extract<7:0>(v8544))
  t655 = (0xb * extract<7:0>(v8544))
  t656 = (0xc * extract<7:0>(v8544))
  t657 = (0xd * extract<7:0>(v8544))
  t658 = (0xe * extract<7:0>(v8544))
  t659 = (0xf * extract<7:0>(v8544))
  t660 = (0x10 * extract<7:0>(v8544))
  t661 = (0x11 * extract<7:0>(v8544))
  t662 = (0x12 * extract<7:0>(v8544))
  t663 = (0x13 * extract<7:0>(v8544))
  t664 = (0x14 * extract<7:0>(v8544))
  t665 = (0x15 * extract<7:0>(v8544))
  t666 = (0x16 * extract<7:0>(v8544))
  t667 = (0x17 * extract<7:0>(v8544))
  t668 = (0x18 * extract<7:0>(v8544))
  t669 = (0x19 * extract<7:0>(v8544))
  t670 = (0x1a * extract<7:0>(v8544))
  t671 = (0x1b * extract<7:0>(v8544))
  t672 = (0x1c * extract<7:0>(v8544))
  t673 = (0x1d * extract<7:0>(v8544))
  t674 = (0x1e * extract<7:0>(v8544))
  t675 = (0x1f * extract<7:0>(v8544))
  t676 = (0x20 * extract<7:0>(v8544))
  t677 = (0x21 * extract<7:0>(v8544))
  t678 = (0x22 * extract<7:0>(v8544))
  t679 = (0x23 * extract<7:0>(v8544))
  t680 = (0x24 * extract<7:0>(v8544))
  t681 = (0x25 * extract<7:0>(v8544))
  t682 = (0x26 * extract<7:0>(v8544))
  t683 = (0x27 * extract<7:0>(v8544))
  t684 = (0x28 * extract<7:0>(v8544))
  t685 = (0x29 * extract<7:0>(v8544))
  t686 = (0x2a * extract<7:0>(v8544))
  t687 = (0x2b * extract<7:0>(v8544))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eef602: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411ecc5a: mov rbp, rsp
    rbp = v2770;

    // 0x1411ecc64: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1411ecc69: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1411ecc90: mov rsi, rdx
    rsi = v2822;

    // 0x1411eccb3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1411ecce2: or rcx, rsi
    rcx = v2824;

    // 0x1411ecce5: mov rdi, rcx
    rdi = v2916;

    // 0x1411eccef: add rax, rdx
    rax = t1;

    // 0x1411eccf9: sub rcx, rax
    rcx = t2;

    // 0x1411ecd06: add rdx, rcx
    rdx = t3;

    // 0x1411ecd09: imul rdx, rdi
    rdx = v2956;

    // 0x1411ecd0d: add rdx, rax
    rdx = t4;

    // 0x1411ecd3a: mov rdi, r10
    rdi = v2792;

    // 0x1411ecd3d: mov r8, r10
    r8 = v2792;

    // 0x1411ecd40: xor r8, rdx
    r8 = t5;

    // 0x1411ecd43: imul r8, rdx
    r8 = t6;

    // 0x1411ecd47: mov rcx, r8
    rcx = v3030;

    // 0x1411ecd4a: shr rcx, 0x3c
    rcx = t7;

    // 0x1411ecd4e: mov rax, r8
    rax = v3030;

    // 0x1411ecd51: shr rax, 0x20
    rax = t8;

    // 0x1411ecd55: shr rax, cl
    rax = t9;

    // 0x1411ecd58: xor rax, r8
    rax = t10;

    // 0x1411ecd5b: imul rax, rdx
    rax = t11;

    // 0x1411ecd69: mov r8, r10
    r8 = v2792;

    // 0x1411ecd6c: xor r8, rdx
    r8 = t12;

    // 0x1411ecd6f: imul r8, rdx
    r8 = t13;

    // 0x1411ecd73: mov rcx, r8
    rcx = v3081;

    // 0x1411ecd76: shr rcx, 0x3c
    rcx = t14;

    // 0x1411ecd7a: mov r10, r8
    r10 = v3081;

    // 0x1411ecd7d: shr r10, 0x20
    r10 = t15;

    // 0x1411ecd81: shr r10, cl
    r10 = t16;

    // 0x1411ecd8e: mov rbx, rdi
    rbx = v3019;

    // 0x1411ecd95: xor rbx, r11
    rbx = t17;

    // 0x1411ecd98: imul rbx, r11
    rbx = t18;

    // 0x1411ecd9c: mov rcx, rbx
    rcx = v3132;

    // 0x1411ecd9f: shr rcx, 0x3c
    rcx = t19;

    // 0x1411ecda3: mov r9, rbx
    r9 = v3132;

    // 0x1411ecda6: shr r9, 0x20
    r9 = t20;

    // 0x1411ecdaa: shr r9, cl
    r9 = t21;

    // 0x1411ecdad: xor r10, r8
    r10 = t22;

    // 0x1411ecdb0: imul r10, rdx
    r10 = t23;

    // 0x1411ecdb4: xor r9, rbx
    r9 = t24;

    // 0x1411ecdb7: imul r9, r11
    r9 = t25;

    // 0x1411ecdc5: mov r8, rdi
    r8 = v3019;

    // 0x1411ecdc8: xor r8, rdx
    r8 = t26;

    // 0x1411ecdcb: imul r8, rdx
    r8 = t27;

    // 0x1411ecdcf: mov rcx, r8
    rcx = v3194;

    // 0x1411ecdd2: shr rcx, 0x3c
    rcx = t28;

    // 0x1411ecdd6: mov r11, r8
    r11 = v3194;

    // 0x1411ecdd9: shr r11, 0x20
    r11 = t29;

    // 0x1411ecddd: shr r11, cl
    r11 = t30;

    // 0x1411ecde0: xor r11, r8
    r11 = t31;

    // 0x1411ecde3: imul r11, rdx
    r11 = t32;

    // 0x1411ecde7: xor rax, r10
    rax = t33;

    // 0x1411ecdea: mov edx, dword ptr [r12 + 0xf8]
    rdx = t34;

    // 0x1411ecdfc: mov r14, rdx
    r14 = v3242;

    // 0x1411ecdff: xor r14, rbx
    r14 = t35;

    // 0x1411ece02: imul r14, rbx
    r14 = t36;

    // 0x1411ece06: mov rcx, r14
    rcx = v3255;

    // 0x1411ece09: shr rcx, 0x3c
    rcx = t37;

    // 0x1411ece0d: mov r8, r14
    r8 = v3255;

    // 0x1411ece10: shr r8, 0x20
    r8 = t38;

    // 0x1411ece14: shr r8, cl
    r8 = t39;

    // 0x1411ece17: xor r9, r10
    r9 = t40;

    // 0x1411ece1a: xor r11, r10
    r11 = t41;

    // 0x1411ece1d: xor r8, r14
    r8 = t42;

    // 0x1411ece20: imul r8, rbx
    r8 = t43;

    // 0x1411ece2e: mov r15, rdx
    r15 = v3242;

    // 0x1411ece31: xor r15, rbx
    r15 = t44;

    // 0x1411ece34: imul r15, rbx
    r15 = t45;

    // 0x1411ece38: mov rcx, r15
    rcx = v3320;

    // 0x1411ece3b: shr rcx, 0x3c
    rcx = t46;

    // 0x1411ece3f: mov r14, r15
    r14 = v3320;

    // 0x1411ece42: shr r14, 0x20
    r14 = t47;

    // 0x1411ece46: shr r14, cl
    r14 = t48;

    // 0x1411ece49: mov rsi, r12
    rsi = v2673;

    // 0x1411ece56: mov r13, rdx
    r13 = v3242;

    // 0x1411ece59: xor r13, r12
    r13 = t49;

    // 0x1411ece5c: imul r13, r12
    r13 = t50;

    // 0x1411ece60: mov rcx, r13
    rcx = v3362;

    // 0x1411ece63: shr rcx, 0x3c
    rcx = t51;

    // 0x1411ece67: mov r10, r13
    r10 = v3362;

    // 0x1411ece6a: shr r10, 0x20
    r10 = t52;

    // 0x1411ece6e: shr r10, cl
    r10 = t53;

    // 0x1411ece71: xor r14, r15
    r14 = t54;

    // 0x1411ece74: imul r14, rbx
    r14 = t55;

    // 0x1411ece78: xor r10, r13
    r10 = t56;

    // 0x1411ece7b: imul r10, r12
    r10 = t57;

    // 0x1411ece7f: mov edi, edx
    rdi = t34;

    // 0x1411ece8b: xor rdx, rbx
    rdx = t58;

    // 0x1411ece8e: imul rdx, rbx
    rdx = t59;

    // 0x1411ece92: mov rcx, rdx
    rcx = v3424;

    // 0x1411ece95: shr rcx, 0x3c
    rcx = t60;

    // 0x1411ece99: mov r15, rdx
    r15 = v3424;

    // 0x1411ece9c: shr r15, 0x20
    r15 = t61;

    // 0x1411ecea0: shr r15, cl
    r15 = t62;

    // 0x1411ecea3: xor r15, rdx
    r15 = t63;

    // 0x1411ecea6: imul r15, rbx
    r15 = t64;

    // 0x1411eceaa: xor r14, r8
    r14 = t65;

    // 0x1411ecead: xor r10, r8
    r10 = t66;

    // 0x1411eceb0: xor r15, r8
    r15 = t67;

    // 0x1411eceb3: shr edi, 0x1f
    rdi = t68;

    // 0x1411ecec5: xor rdx, r15
    rdx = t69;

    // 0x1411ececc: sete cl
    rcx = t70;

    // 0x1411ecede: xor rdx, r10
    rdx = t71;

    // 0x1411ecee5: sete cl
    rcx = t72;

    // 0x1411ecef9: xor rcx, r14
    rcx = t73;

    // 0x1411ecf10: xor rdx, r11
    rdx = t74;

    // 0x1411ecf17: sete cl
    rcx = t75;

    // 0x1411ecf27: xor r13, r9
    r13 = t76;

    // 0x1411ecf38: xor rcx, rax
    rcx = t77;

    // 0x1411ecf4d: mov rcx, qword ptr [rsi + 0x90]
    rcx = v2267;

    // 0x1411ecf5e: mov rdx, rcx
    rdx = v3684;

    // 0x1411ecf61: mov rdi, rcx
    rdi = v3684;

    // 0x1411ecf6b: mov rcx, rdx
    rcx = v3699;

    // 0x1411ecf72: mov r8, rdx
    r8 = v3699;

    // 0x1411ecf8d: mov rdx, rdi
    rdx = v3690;

    // 0x1411ecf97: mov rcx, rdx
    rcx = v3750;

    // 0x1411ecf9e: mov r9, rdx
    r9 = v3750;

    // 0x1411ecfaf: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2794;

    // 0x1411ecfb9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2854;

    // 0x1411ecfca: mov r11, r8
    r11 = v3735;

    // 0x1411ecfda: sete r10b
    r10 = t78;

    // 0x1411ecfec: mov rdx, rdi
    rdx = v3690;

    // 0x1411ecffd: mov rcx, rdx
    rcx = v3861;

    // 0x1411ed004: mov r9, rdx
    r9 = v3861;

    // 0x1411ed03e: mov rdx, rdi
    rdx = v3690;

    // 0x1411ed048: mov rcx, rdx
    rcx = v3946;

    // 0x1411ed04f: mov r9, rdx
    r9 = v3946;

    // 0x1411ed076: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v2406;

    // 0x1411ed087: mov rdx, rsi
    rdx = v4009;

    // 0x1411ed08a: xor rdx, rdi
    rdx = v4011;

    // 0x1411ed091: mov rcx, rdx
    rcx = v4022;

    // 0x1411ed098: mov r11, rdx
    r11 = v4022;

    // 0x1411ed0ac: mov rax, rsi
    rax = v4009;

    // 0x1411ed0af: xor rax, r9
    rax = v4051;

    // 0x1411ed0b6: mov rcx, rax
    rcx = v4062;

    // 0x1411ed0bd: mov r14, rax
    r14 = v4062;

    // 0x1411ed0ce: mov rcx, r11
    rcx = v4098;

    // 0x1411ed0f2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2822;

    // 0x1411ed0ff: mov rdi, rcx
    rdi = v4102;

    // 0x1411ed11f: mov r8, rsi
    r8 = v4009;

    // 0x1411ed129: xor rsi, rax
    rsi = v4192;

    // 0x1411ed130: mov rcx, rsi
    rcx = v4214;

    // 0x1411ed137: mov r9, rsi
    r9 = v4214;

    // 0x1411ed161: mov r10, rcx
    r10 = v4289;

    // 0x1411ed175: mov rsi, r8
    rsi = v4194;

    // 0x1411ed178: xor rsi, rax
    rsi = v4304;

    // 0x1411ed17f: mov rcx, rsi
    rcx = v4315;

    // 0x1411ed186: mov r9, rsi
    r9 = v4315;

    // 0x1411ed19c: mov r10, rdx
    r10 = v4158;

    // 0x1411ed1c7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3019;

    // 0x1411ed1cb: mov r14, rdx
    r14 = v4408;

    // 0x1411ed1ce: xor r14, rsi
    r14 = t79;

    // 0x1411ed1d1: imul r14, rsi
    r14 = t80;

    // 0x1411ed1d5: mov rcx, r14
    rcx = v4419;

    // 0x1411ed1d8: shr rcx, 0x3c
    rcx = t81;

    // 0x1411ed1dc: mov rax, r14
    rax = v4419;

    // 0x1411ed1df: shr rax, 0x20
    rax = t82;

    // 0x1411ed1e3: shr rax, cl
    rax = t83;

    // 0x1411ed1e6: xor rax, r14
    rax = t84;

    // 0x1411ed1e9: imul rax, rsi
    rax = t85;

    // 0x1411ed1ed: mov rdi, rax
    rdi = v4455;

    // 0x1411ed1fa: mov rax, rdx
    rax = v4408;

    // 0x1411ed1fd: xor rax, rsi
    rax = t86;

    // 0x1411ed200: imul rax, rsi
    rax = t87;

    // 0x1411ed204: mov rcx, rax
    rcx = v4472;

    // 0x1411ed207: shr rcx, 0x3c
    rcx = t88;

    // 0x1411ed20b: mov r14, rax
    r14 = v4472;

    // 0x1411ed20e: shr r14, 0x20
    r14 = t89;

    // 0x1411ed212: shr r14, cl
    r14 = t90;

    // 0x1411ed215: xor r14, rax
    r14 = t91;

    // 0x1411ed218: imul r14, rsi
    r14 = t92;

    // 0x1411ed21c: xor r14, rdi
    r14 = t93;

    // 0x1411ed229: mov rax, rdx
    rax = v4408;

    // 0x1411ed22c: xor rax, r8
    rax = t94;

    // 0x1411ed22f: imul rax, r8
    rax = t95;

    // 0x1411ed233: mov rcx, rax
    rcx = v4530;

    // 0x1411ed236: shr rcx, 0x3c
    rcx = t96;

    // 0x1411ed23a: mov rsi, rax
    rsi = v4530;

    // 0x1411ed23d: shr rsi, 0x20
    rsi = t97;

    // 0x1411ed241: shr rsi, cl
    rsi = t98;

    // 0x1411ed24e: xor rcx, r14
    rcx = t99;

    // 0x1411ed251: xor rsi, rax
    rsi = t100;

    // 0x1411ed254: imul rsi, r8
    rsi = t101;

    // 0x1411ed258: xor rsi, rdi
    rsi = t102;

    // 0x1411ed269: xor r14, rsi
    r14 = t103;

    // 0x1411ed26c: or r14, rcx
    r14 = t104;

    // 0x1411ed279: xor rdx, rax
    rdx = t105;

    // 0x1411ed27c: imul rdx, rax
    rdx = t106;

    // 0x1411ed280: mov rcx, rdx
    rcx = v4622;

    // 0x1411ed283: shr rcx, 0x3c
    rcx = t107;

    // 0x1411ed287: mov rsi, rdx
    rsi = v4622;

    // 0x1411ed28a: shr rsi, 0x20
    rsi = t108;

    // 0x1411ed28e: shr rsi, cl
    rsi = t109;

    // 0x1411ed291: xor rsi, rdx
    rsi = t110;

    // 0x1411ed294: imul rsi, rax
    rsi = t111;

    // 0x1411ed298: xor rsi, rdi
    rsi = t112;

    // 0x1411ed2a5: xor rax, rsi
    rax = t113;

    // 0x1411ed2ae: mov r8, rcx
    r8 = v4680;

    // 0x1411ed2b8: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3004;

    // 0x1411ed2c6: or rax, r14
    rax = t114;

    // 0x1411ed2c9: sete sil
    rsi = t115;

    // 0x1411ed2cd: or r13, qword ptr [rbp - 0x10]
    r13 = t116;

    // 0x1411ed2da: mov rbx, rdx
    rbx = v4700;

    // 0x1411ed2e7: or r8, rax
    r8 = v4754;

    // 0x1411ed2f6: mov rcx, rax
    rcx = v4785;

    // 0x1411ed2f9: or rcx, qword ptr [rbp - 0x60]
    rcx = v4798;

    // 0x1411ed2fd: or rcx, r8
    rcx = v4800;

    // 0x1411ed300: or rcx, rsi
    rcx = v4807;

    // 0x1411ed303: mov rdx, rcx
    rdx = v4814;

    // 0x1411ed30f: or r13, qword ptr [rbp - 0x48]
    r13 = t117;

    // 0x1411ed313: setne al
    rax = t118;

    // 0x1411ed316: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3578;

    // 0x1411ed31a: or rsi, qword ptr [rbp - 0x28]
    rsi = t119;

    // 0x1411ed31e: and eax, dword ptr [rbp - 0x18]
    rax = t120;

    // 0x1411ed323: or rsi, qword ptr [rbp - 0x20]
    rsi = t121;

    // 0x1411ed327: setne cl
    rcx = t122;

    // 0x1411ed32a: and ecx, eax
    rcx = t123;

    // 0x1411ed32c: or rcx, qword ptr [rbp - 0x68]
    rcx = t124;

    // 0x1411ed330: or rcx, rdx
    rcx = t125;

    // 0x1411ed33d: imul rax, rcx
    rax = t126;

    // 0x1411ed34b: add rdx, rax
    rdx = t127;

    // 0x1411ed34e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3349;

    // 0x1411ed355: imul rdx, qword ptr [rcx + 0x100]
    rdx = t128;

    // 0x1411ed364: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1411ed36b: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1411ed373: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1411ed37b: mov rax, qword ptr [rcx + 0xa8]
    rax = v2315;

    // 0x1411ed382: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x1411ed389: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x1411ed397: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1411ed3a5: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1411ed3b0: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1411ed3c8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2968;

    // 0x1411ed3e4: mov r11, r12
    r11 = v3790;

    // 0x1411ed3f1: mov rdx, r12
    rdx = v5061;

    // 0x1411ed3f7: mov rcx, rdx
    rcx = v5065;

    // 0x1411ed40a: mov r9, qword ptr [rbp - 0x98]
    r9 = v2916;

    // 0x1411ed411: imul rdi, r9
    rdi = v5085;

    // 0x1411ed438: imul rcx, r9
    rcx = v5134;

    // 0x1411ed464: mov r9, r11
    r9 = v5052;

    // 0x1411ed467: mov r14, r8
    r14 = v4979;

    // 0x1411ed46a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2867;

    // 0x1411ed46e: sub rdi, r8
    rdi = t129;

    // 0x1411ed471: add rdi, rdx
    rdi = t130;

    // 0x1411ed474: sub rdi, r15
    rdi = t131;

    // 0x1411ed477: sub rdi, rcx
    rdi = t132;

    // 0x1411ed484: add rdx, rdi
    rdx = t133;

    // 0x1411ed494: mov r8, rbx
    r8 = v4752;

    // 0x1411ed49b: add r15, rdx
    r15 = v5252;

    // 0x1411ed4ce: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v5301;

    // 0x1411ed4e6: imul r12, r10
    r12 = v5340;

    // 0x1411ed4ed: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4009;

    // 0x1411ed4f4: mov rdi, r11
    rdi = v5360;

    // 0x1411ed505: mov rax, rdi
    rax = v5364;

    // 0x1411ed50b: mov rcx, rax
    rcx = v5375;

    // 0x1411ed520: mov rdx, r11
    rdx = v5360;

    // 0x1411ed569: add rax, rcx
    rax = v5380;

    // 0x1411ed589: add rsi, rsi
    rsi = v5512;

    // 0x1411ed596: lea rcx, [rax + rdi]
    rcx = v5527;

    // 0x1411ed59a: mov r11, rcx
    r11 = v5529;

    // 0x1411ed59d: sub rcx, rsi
    rcx = v5529;

    // 0x1411ed5a3: mov rsi, rax
    rsi = v5490;

    // 0x1411ed5f9: mov rcx, rsi
    rcx = v5656;

    // 0x1411ed619: mov r8, rcx
    r8 = v5704;

    // 0x1411ed61c: imul rax, r10
    rax = v5694;

    // 0x1411ed62a: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3690;

    // 0x1411ed638: mov rcx, rsi
    rcx = v5729;

    // 0x1411ed63f: mov rdi, rsi
    rdi = v5729;

    // 0x1411ed672: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4009;

    // 0x1411ed679: xor rdx, rax
    rdx = v5806;

    // 0x1411ed680: mov rcx, rdx
    rcx = v5817;

    // 0x1411ed687: mov rsi, rdx
    rsi = v5817;

    // 0x1411ed69c: mov r8, rsi
    r8 = v5857;

    // 0x1411ed6a6: mov cl, byte ptr [rbp - 0x90]
    rcx = t134;

    // 0x1411ed6ac: and cl, byte ptr [rbp - 0x40]
    rcx = t135;

    // 0x1411ed6af: mov eax, dword ptr [rbp - 0x18]
    rax = t68;

    // 0x1411ed6b2: xor al, 1
    rax = t136;

    // 0x1411ed6b4: movzx eax, al
    rax = t137;

    // 0x1411ed6be: movzx ecx, cl
    rcx = t138;

    // 0x1411ed6c7: and ecx, dword ptr [rbp - 0x2c]
    rcx = t139;

    // 0x1411ed6ca: or rcx, rax
    rcx = t140;

    // 0x1411ed6d4: mov rax, qword ptr [rbp - 0x118]
    rax = v3563;

    // 0x1411ed6db: and al, byte ptr [rbp - 1]
    rax = t141;

    // 0x1411ed6de: movzx eax, al
    rax = t142;

    // 0x1411ed6e4: and eax, dword ptr [rbp - 0x30]
    rax = t143;

    // 0x1411ed6e7: or rax, rcx
    rax = t144;

    // 0x1411ed6f4: mov rsi, rax
    rsi = v5975;

    // 0x1411ed6f7: mov r14, rax
    r14 = v5975;

    // 0x1411ed6fa: imul rsi, rcx
    rsi = t145;

    // 0x1411ed708: add rax, rsi
    rax = t146;

    // 0x1411ed70b: imul rax, qword ptr [rbp - 0x68]
    rax = v5994;

    // 0x1411ed710: sub rsi, rax
    rsi = t147;

    // 0x1411ed720: add rdx, rsi
    rdx = t148;

    // 0x1411ed723: mov r15, qword ptr [rbp - 0x60]
    r15 = v4138;

    // 0x1411ed72b: sub rsi, rdx
    rsi = v6006;

    // 0x1411ed738: add rdi, rsi
    rdi = t149;

    // 0x1411ed73b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v6048;

    // 0x1411ed740: lea rcx, [rsi + r8]
    rcx = t150;

    // 0x1411ed744: sub rcx, rdi
    rcx = t151;

    // 0x1411ed751: add r8, rcx
    r8 = t152;

    // 0x1411ed75e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3019;

    // 0x1411ed762: xor rbx, r11
    rbx = t153;

    // 0x1411ed765: imul rbx, r11
    rbx = t154;

    // 0x1411ed769: mov rcx, rbx
    rcx = v6091;

    // 0x1411ed76c: shr rcx, 0x3c
    rcx = t155;

    // 0x1411ed770: mov r10, rbx
    r10 = v6091;

    // 0x1411ed773: shr r10, 0x20
    r10 = t156;

    // 0x1411ed777: shr r10, cl
    r10 = t157;

    // 0x1411ed77a: xor r10, rbx
    r10 = t158;

    // 0x1411ed77d: imul r10, r11
    r10 = t159;

    // 0x1411ed781: xor r10, qword ptr [rbp - 0x70]
    r10 = t160;

    // 0x1411ed78d: add r10, rsi
    r10 = t161;

    // 0x1411ed790: lea rcx, [rdi + r8]
    rcx = v6056;

    // 0x1411ed794: sub rsi, rcx
    rsi = t162;

    // 0x1411ed7a1: add r9, rsi
    r9 = t163;

    // 0x1411ed7a4: sub r10, rdi
    r10 = t164;

    // 0x1411ed7a7: sub r10, r8
    r10 = v6170;

    // 0x1411ed7b2: sub r10, r9
    r10 = v6178;

    // 0x1411ed7bf: add rsi, r10
    rsi = t165;

    // 0x1411ed7d5: imul rdi, r14
    rdi = t166;

    // 0x1411ed7d9: mov r13, r14
    r13 = v5986;

    // 0x1411ed7e0: add rdi, qword ptr [rbp - 0x50]
    rdi = t167;

    // 0x1411ed7e4: add rdi, rax
    rdi = t168;

    // 0x1411ed7e7: add rdi, rdx
    rdi = v6245;

    // 0x1411ed7ea: add rdi, rcx
    rdi = t169;

    // 0x1411ed7ed: add rdi, r9
    rdi = v6261;

    // 0x1411ed7fa: add rax, rdi
    rax = t170;

    // 0x1411ed7fd: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4734;

    // 0x1411ed808: add rax, rsi
    rax = v6279;

    // 0x1411ed80f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x1411ed81e: mov rax, r12
    rax = v5508;

    // 0x1411ed828: mov r10, qword ptr [rbp - 0x20]
    r10 = v4951;

    // 0x1411ed82c: sub r10, rax
    r10 = v6344;

    // 0x1411ed839: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2903;

    // 0x1411ed840: or r8, rcx
    r8 = v6356;

    // 0x1411ed843: mov rcx, r8
    rcx = v6376;

    // 0x1411ed846: or rcx, r15
    rcx = v6032;

    // 0x1411ed84d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5007;

    // 0x1411ed851: sub rdx, rax
    rdx = v6396;

    // 0x1411ed854: add rax, rcx
    rax = v6392;

    // 0x1411ed857: sub rdx, rcx
    rdx = v6398;

    // 0x1411ed85a: sub r10, rcx
    r10 = v6346;

    // 0x1411ed85d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4785;

    // 0x1411ed861: imul rdx, rdi
    rdx = v6414;

    // 0x1411ed865: add rax, rdx
    rax = v6432;

    // 0x1411ed868: sub r10, rdx
    r10 = t171;

    // 0x1411ed86b: mov rcx, r8
    rcx = v6376;

    // 0x1411ed86e: or rcx, rdi
    rcx = v6430;

    // 0x1411ed871: or rcx, r15
    rcx = v6454;

    // 0x1411ed874: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4767;

    // 0x1411ed878: or rcx, rsi
    rcx = v6461;

    // 0x1411ed87b: mov r8, rcx
    r8 = v6470;

    // 0x1411ed87e: or rsi, r9
    rsi = v6287;

    // 0x1411ed885: mov rcx, r10
    rcx = v6444;

    // 0x1411ed88c: add rcx, rax
    rcx = v6436;

    // 0x1411ed896: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3019;

    // 0x1411ed89a: or eax, esi
    rax = t172;

    // 0x1411ed89c: lea ebx, [r12 + rsi]
    rbx = t173;

    // 0x1411ed8a0: mov ecx, ebx
    rcx = t173;

    // 0x1411ed8a4: mov rax, qword ptr [rbp - 0xe8]
    rax = v4994;

    // 0x1411ed8ab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4964;

    // 0x1411ed8af: sub rdi, rax
    rdi = t174;

    // 0x1411ed8b2: or r8, r9
    r8 = v6477;

    // 0x1411ed8bc: imul rdi, r8
    rdi = v6551;

    // 0x1411ed8c0: add rdi, rax
    rdi = t175;

    // 0x1411ed8c7: imul r13, rsi
    r13 = t176;

    // 0x1411ed8dc: imul r15, r13
    r15 = t177;

    // 0x1411ed8e0: add r15, rsi
    r15 = t178;

    // 0x1411ed8e8: mov edi, esi
    rdi = t179;

    // 0x1411ed8ea: and edi, edx
    rdi = t180;

    // 0x1411ed8ec: and ecx, edx
    rcx = t181;

    // 0x1411ed8f0: mov rax, rsi
    rax = v6524;

    // 0x1411ed8f3: mov r8, rsi
    r8 = v6524;

    // 0x1411ed8f6: shr rax, 0x1a
    rax = t182;

    // 0x1411ed8fa: mov r11d, eax
    r11 = t183;

    // 0x1411ed8fd: and r11d, edx
    r11 = t184;

    // 0x1411ed900: mov r10, r12
    r10 = v5508;

    // 0x1411ed907: lea r9d, [r10 + rax]
    r9 = t185;

    // 0x1411ed90b: or eax, r10d
    rax = t186;

    // 0x1411ed91b: seta r14b
    r14 = t187;

    // 0x1411ed91f: add r9d, esi
    r9 = t185;

    // 0x1411ed922: mov edi, r9d
    rdi = t185;

    // 0x1411ed925: and edi, edx
    rdi = t188;

    // 0x1411ed92a: sub r9d, r14d
    r9 = t189;

    // 0x1411ed92d: and edx, r9d
    rdx = t190;

    // 0x1411ed930: shl r9, 0x1a
    r9 = t191;

    // 0x1411ed934: or rbx, r9
    rbx = v6776;

    // 0x1411ed942: shr r8, 0x34
    r8 = t192;

    // 0x1411ed949: or r9d, r8d
    r9 = t193;

    // 0x1411ed954: mov r11, qword ptr [rbp - 0x148]
    r11 = v5439;

    // 0x1411ed95b: mov r13, qword ptr [rbp - 0x140]
    r13 = v5466;

    // 0x1411ed962: mov r12, qword ptr [rbp - 0x138]
    r12 = v5758;

    // 0x1411ed989: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3349;

    // 0x1411ed990: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6293;

    // 0x1411ed998: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6503;

    // 0x1411ed9a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6581;

    // 0x1411ed9a8: seta cl
    rcx = t194;

    // 0x1411ed9ab: add eax, r14d
    rax = t195;

    // 0x1411ed9ae: neg eax
    rax = t196;

    // 0x1411ed9b7: sete dl
    rdx = t197;

    // 0x1411ed9ba: and edx, r14d
    rdx = t198;

    // 0x1411ed9bd: or edx, ecx
    rdx = t199;

    // 0x1411ed9bf: add edx, r9d
    rdx = t200;

    // 0x1411ed9c2: mov rax, qword ptr [rbp - 0x128]
    rax = v6790;

    // 0x1411ed9c9: add eax, r8d
    rax = t201;

    // 0x1411ed9cc: add eax, r11d
    rax = t201;

    // 0x1411ed9cf: sub eax, edx
    rax = t202;

    // 0x1411ed9db: and rdi, rbx
    rdi = t203;

    // 0x1411ed9de: shl rax, 0x34
    rax = t204;

    // 0x1411ed9e2: or rdi, rax
    rdi = t205;

    // 0x1411ed9ef: imul rax, qword ptr [rbp - 0x130]
    rax = t206;

    // 0x1411ed9f7: mov rcx, rax
    rcx = v7067;

    // 0x1411ed9fa: sub rcx, qword ptr [rbp - 0x58]
    rcx = t207;

    // 0x1411ed9fe: add rcx, rdi
    rcx = t208;

    // 0x1411eda01: mov r9, qword ptr [rbp - 0x68]
    r9 = v3796;

    // 0x1411eda05: imul rcx, r9
    rcx = v7081;

    // 0x1411eda09: add r15, rcx
    r15 = t209;

    // 0x1411eda0c: sub rax, rcx
    rax = t210;

    // 0x1411eda0f: imul rax, qword ptr [rbp - 0x160]
    rax = v7103;

    // 0x1411eda17: add rax, r15
    rax = t211;

    // 0x1411eda1e: mov eax, dword ptr [rbp - 0xe8]
    rax = t212;

    // 0x1411eda24: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5986;

    // 0x1411eda28: imul rcx, rax
    rcx = t213;

    // 0x1411eda36: imul rsi, rax
    rsi = t214;

    // 0x1411eda44: imul rdx, rcx
    rdx = t215;

    // 0x1411eda48: add rdx, rsi
    rdx = t216;

    // 0x1411eda4b: mov r8, qword ptr [rbp - 0x60]
    r8 = v4138;

    // 0x1411eda4f: or r8, r9
    r8 = v7089;

    // 0x1411eda5c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4009;

    // 0x1411eda67: add rsi, rdx
    rsi = v7155;

    // 0x1411eda6a: imul rsi, r8
    rsi = v7180;

    // 0x1411eda6e: sub rdx, rsi
    rdx = t217;

    // 0x1411eda71: mov r11, qword ptr [rbp - 0x150]
    r11 = v5656;

    // 0x1411eda78: add r11, rdx
    r11 = t218;

    // 0x1411eda7b: mov r8, r9
    r8 = v7174;

    // 0x1411eda7e: add rdx, r9
    rdx = v7192;

    // 0x1411eda8a: mov r10, qword ptr [rbp - 0x110]
    r10 = v3690;

    // 0x1411eda9b: mov r9, r10
    r9 = v7236;

    // 0x1411edaa9: or r8, r9
    r8 = v7263;

    // 0x1411edaac: mov r9, qword ptr [rbp - 0x168]
    r9 = v5163;

    // 0x1411edab3: or r9, qword ptr [rbp - 0x70]
    r9 = v7272;

    // 0x1411edaba: or r9, qword ptr [rbp - 0xc0]
    r9 = v7274;

    // 0x1411edac5: add r9, r8
    r9 = v7265;

    // 0x1411edacf: mov r8, qword ptr [rbp - 0x170]
    r8 = v4981;

    // 0x1411edad6: sub r8, rdi
    r8 = t219;

    // 0x1411edad9: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6559;

    // 0x1411edae0: imul r8, r9
    r8 = v7321;

    // 0x1411edae4: add r8, rdi
    r8 = t220;

    // 0x1411edaf8: imul rdi, rax
    rdi = t221;

    // 0x1411edb06: imul rax, rcx
    rax = t222;

    // 0x1411edb0a: add rax, rdi
    rax = t223;

    // 0x1411edb0d: mov rcx, r11
    rcx = v7202;

    // 0x1411edb10: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7374;

    // 0x1411edb15: sub rdx, rcx
    rdx = t224;

    // 0x1411edb1d: add rsi, rax
    rsi = t225;

    // 0x1411edb20: add rsi, rcx
    rsi = t226;

    // 0x1411edb23: add rsi, rdx
    rsi = v7400;

    // 0x1411edb2d: mov rax, qword ptr [rbp - 0x178]
    rax = v4923;

    // 0x1411edb3b: mov rax, qword ptr [rbp - 0x48]
    rax = v5007;

    // 0x1411edb3f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5037;

    // 0x1411edb46: sub rax, rcx
    rax = v7440;

    // 0x1411edb49: imul rax, r9
    rax = v7444;

    // 0x1411edb4d: add rax, rcx
    rax = v7452;

    // 0x1411edb57: mov rax, qword ptr [rbp - 0x38]
    rax = v5628;

    // 0x1411edb5b: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5020;

    // 0x1411edb62: sub rcx, rax
    rcx = v7477;

    // 0x1411edb65: imul rcx, r9
    rcx = v7479;

    // 0x1411edb69: add rcx, rax
    rcx = v7487;

    // 0x1411edb73: mov eax, dword ptr [rbp - 0x2c]
    rax = t227;

    // 0x1411edb76: and al, byte ptr [rbp - 0xd4]
    rax = t228;

    // 0x1411edb7c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5897;

    // 0x1411edb83: or cl, al
    rcx = t229;

    // 0x1411edb85: mov r8d, dword ptr [rbp - 0x30]
    r8 = t230;

    // 0x1411edb89: mov eax, dword ptr [rbp - 0x78]
    rax = t142;

    // 0x1411edb8c: and al, r8b
    rax = t231;

    // 0x1411edb8f: or al, cl
    rax = t232;

    // 0x1411edb9b: mov r13, qword ptr [rbp - 0x50]
    r13 = v4938;

    // 0x1411edbb4: mul cl
    rax = t233;

    // 0x1411edbb6: mov ecx, eax
    rcx = t234;

    // 0x1411edbb8: add cl, sil
    rcx = t235;

    // 0x1411edbbb: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2854;

    // 0x1411edbcb: mov al, 0xdd
    rax = t236;

    // 0x1411edbcd: sub al, cl
    rax = t237;

    // 0x1411edbcf: mul dl
    rax = t238;

    // 0x1411edbd1: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3004;

    // 0x1411edbd8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2794;

    // 0x1411edbe7: sub bl, cl
    rbx = t239;

    // 0x1411edbe9: lea edx, [rcx + rax]
    rdx = t240;

    // 0x1411edbec: sub bl, al
    rbx = t239;

    // 0x1411edbff: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2822;

    // 0x1411edc0c: mov r11, qword ptr [rbp - 0x190]
    r11 = v4289;

    // 0x1411edc1a: sub al, dl
    rax = t241;

    // 0x1411edc1e: add dl, al
    rdx = t242;

    // 0x1411edc20: sub bl, al
    rbx = t239;

    // 0x1411edc22: add bl, 0xf0
    rbx = t243;

    // 0x1411edc25: mov eax, ebx
    rax = t244;

    // 0x1411edc27: mov r12, qword ptr [rbp - 0x108]
    r12 = v4754;

    // 0x1411edc2e: mul r12b
    rax = t245;

    // 0x1411edc31: add al, dl
    rax = t246;

    // 0x1411edc33: mov dl, byte ptr [rbp - 1]
    rdx = t247;

    // 0x1411edc36: and dl, r8b
    rdx = t248;

    // 0x1411edc39: movzx edx, dl
    rdx = t249;

    // 0x1411edc3c: mov r9, qword ptr [rbp - 0x118]
    r9 = v3563;

    // 0x1411edc43: and r9d, edx
    r9 = t250;

    // 0x1411edc46: or r9, qword ptr [rbp - 0x90]
    r9 = t251;

    // 0x1411edc58: imul r9, rdi
    r9 = t252;

    // 0x1411edc5c: mov dl, byte ptr [rbp - 4]
    rdx = t253;

    // 0x1411edc5f: and dl, byte ptr [rbp - 3]
    rdx = t253;

    // 0x1411edc62: and dl, byte ptr [rbp - 5]
    rdx = t253;

    // 0x1411edc7f: add r9, rsi
    r9 = t254;

    // 0x1411edc82: mov r8, rdx
    r8 = v7850;

    // 0x1411edc85: sub r8, r9
    r8 = t255;

    // 0x1411edc93: lea rdi, [r9 + r8]
    rdi = v7858;

    // 0x1411edc97: mov rbx, r9
    rbx = v7858;

    // 0x1411edca4: sub rsi, rdi
    rsi = t256;

    // 0x1411edcb1: mov r15, qword ptr [rbp - 0x38]
    r15 = v5628;

    // 0x1411edcb5: lea r10, [r15 + r9]
    r10 = v7907;

    // 0x1411edcd1: sub r11, rbx
    r11 = t257;

    // 0x1411edcd4: sub r11, r8
    r11 = v7945;

    // 0x1411edcd7: mov r8, r15
    r8 = v7937;

    // 0x1411edcde: add r11, r8
    r11 = v7953;

    // 0x1411edce1: sub r11, rsi
    r11 = v7970;

    // 0x1411edce4: add rsi, rdi
    rsi = v7889;

    // 0x1411edceb: add rsi, r11
    rsi = v7986;

    // 0x1411edcee: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3349;

    // 0x1411edcfc: mov rax, rsi
    rax = v7998;

    // 0x1411edcff: shr rax, 0x30
    rax = t258;

    // 0x1411edd11: shr rsi, 0x20
    rsi = t259;

    // 0x1411edd21: mov bl, 0xe1
    rbx = t260;

    // 0x1411edd23: sub bl, dl
    rbx = t261;

    // 0x1411edd2d: mov r9, qword ptr [rbp - 0x188]
    r9 = v4979;

    // 0x1411edd60: add rdi, rsi
    rdi = v8105;

    // 0x1411edd63: mov rax, r15
    rax = v7937;

    // 0x1411edd6b: mov rsi, r12
    rsi = v7745;

    // 0x1411edd7a: mov rax, rdi
    rax = v8107;

    // 0x1411eddb8: mov r8, r12
    r8 = v7745;

    // 0x1411eddbf: mov r12, r11
    r12 = v8006;

    // 0x1411eddff: mov r11, qword ptr [rbp - 0x40]
    r11 = v5986;

    // 0x1411ede03: imul r10, r11
    r10 = t262;

    // 0x1411ede11: imul r11, rax
    r11 = t263;

    // 0x1411ede1f: add rax, r11
    rax = t264;

    // 0x1411ede22: imul rax, qword ptr [rbp - 0x68]
    rax = v8290;

    // 0x1411ede27: sub r11, rax
    r11 = t265;

    // 0x1411ede34: add rcx, r11
    rcx = t266;

    // 0x1411ede3c: sub r11, rcx
    r11 = v8302;

    // 0x1411ede49: add rdx, r11
    rdx = t267;

    // 0x1411ede4c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8334;

    // 0x1411ede51: sub r11, rdx
    r11 = t268;

    // 0x1411ede5e: add rsi, r11
    rsi = t269;

    // 0x1411ede69: sub r11, rsi
    r11 = v8346;

    // 0x1411ede76: add rdi, r11
    rdi = t270;

    // 0x1411ede7d: sub r11, rdi
    r11 = v8368;

    // 0x1411ede8a: add r8, r11
    r8 = t271;

    // 0x1411ede95: add r10, r9
    r10 = t272;

    // 0x1411ede98: add r10, rax
    r10 = t273;

    // 0x1411ede9b: add r10, rcx
    r10 = v8420;

    // 0x1411ede9e: add r10, rdx
    r10 = t274;

    // 0x1411edea1: add r10, rsi
    r10 = v8436;

    // 0x1411edea4: add r10, rdi
    r10 = v8444;

    // 0x1411edea7: add r10, r8
    r10 = v8452;

    // 0x1411edeb4: add rax, r10
    rax = t275;

    // 0x1411edeb7: add rax, qword ptr [rbp - 0x18]
    rax = t276;

    // 0x1411edec2: pop rbp
    rbp = v2057;

    // 0x1403b32d0: mov rsp, r12
    rsp = v8231;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6927;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6940;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7115;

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
    r9 = v7335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7408;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7427;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7456;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7491;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b32e0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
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

    // 0x1403eab2d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eef613: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eef624: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411ecc59: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411ecc8a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x86778f37ad09b32;

    // 0x1411ecc93: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2822;

    // 0x1411ecca6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f0ea32400fdc82e;

    // 0x1411eccac: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2854;

    // 0x1411eccbb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t361;
    *(uint8_t*)0x7fff001fedfe = t362;
    *(uint8_t*)0x7fff001fedfd = t363;
    *(uint8_t*)0x7fff001fedfc = t364;
    *(uint8_t*)0x7fff001fedfb = t365;
    *(uint8_t*)0x7fff001fedfa = t366;
    *(uint8_t*)0x7fff001fedf9 = t367;
    *(uint64_t*)0x7fff001fedf8 = v2867;

    // 0x1411eccc9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f0ea32400fdc82d;

    // 0x1411ecccc: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0xb7;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0x1d;
    *(uint8_t*)0x7fff001fed82 = 0x42;
    *(uint8_t*)0x7fff001fed81 = 0x6a;
    *(uint64_t*)0x7fff001fed80 = v2794;

    // 0x1411eccdb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2903;

    // 0x1411ecce8: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2916;

    // 0x1411ecd10: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t368;
    *(uint8_t*)0x7fff001fed96 = t369;
    *(uint8_t*)0x7fff001fed95 = t370;
    *(uint8_t*)0x7fff001fed94 = t371;
    *(uint8_t*)0x7fff001fed93 = t372;
    *(uint8_t*)0x7fff001fed92 = t373;
    *(uint8_t*)0x7fff001fed91 = t374;
    *(uint64_t*)0x7fff001fed90 = v2968;

    // 0x1411ecd23: cmp r8, rax
    *(bytes<0>*)<sym> = 0xffa4a5545b887664;

    // 0x1411ecd29: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3004;

    // 0x1411ecd91: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t375;
    *(uint8_t*)0x7fff001fedde = t376;
    *(uint8_t*)0x7fff001feddd = t377;
    *(uint8_t*)0x7fff001feddc = t378;
    *(uint8_t*)0x7fff001feddb = t379;
    *(uint8_t*)0x7fff001fedda = t380;
    *(uint8_t*)0x7fff001fedd9 = t381;
    *(uint64_t*)0x7fff001fedd8 = v3019;

    // 0x1411ecdea: mov edx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t382;

    // 0x1411eceb3: shr edi, 0x1f
    *(bytes<0>*)<sym> = t383;

    // 0x1411eceb6: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint32_t*)0x7fff001fee18 = v3485;

    // 0x1411ecec8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v3509;

    // 0x1411ececf: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint8_t*)0x7fff001fee00 = t394;
    *(uint32_t*)0x7fff001fee00 = t395;

    // 0x1411ecee1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t396;
    *(uint8_t*)0x7fff001fee16 = t397;
    *(uint8_t*)0x7fff001fee15 = t398;
    *(uint8_t*)0x7fff001fee14 = t399;
    *(uint8_t*)0x7fff001fee13 = t400;
    *(uint8_t*)0x7fff001fee12 = t401;
    *(uint8_t*)0x7fff001fee11 = t402;
    *(uint64_t*)0x7fff001fee10 = v3545;

    // 0x1411ecee8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3563;

    // 0x1411ecefc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v3578;

    // 0x1411ecf00: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t410;
    *(uint8_t*)0x7fff001fee2f = t410;

    // 0x1411ecf13: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v3609;

    // 0x1411ecf1a: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint32_t*)0x7fff001fee04 = t419;

    // 0x1411ecf3b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v3651;

    // 0x1411ecf46: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v3349;

    // 0x1411ecfc3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3796;

    // 0x1411ecfd7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc4b0130caa006971;

    // 0x1411ecfde: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1411ecfef: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3690;

    // 0x1411ed018: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3735;

    // 0x1411ed029: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdd63c96f97dcf1cd;

    // 0x1411ed030: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1411ed06d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb47d908613d813cd;

    // 0x1411ed073: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411ed0e2: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1411ed0eb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4138;

    // 0x1411ed10c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x80f909dbc78271d4;

    // 0x1411ed112: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1411ed122: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4009;

    // 0x1411ed148: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0xb;
    *(uint8_t*)0x7fff001fedbd = 0x7;
    *(uint8_t*)0x7fff001fedbc = 0x8d;
    *(uint64_t*)0x7fff001fedb8 = v4174;

    // 0x1411ed15b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbd1adccfebd86b40;

    // 0x1411ed164: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4289;

    // 0x1411ed1ae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x68ee2c4967dc45b2;

    // 0x1411ed1b7: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1411ed25b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t427;
    *(uint8_t*)0x7fff001fedc6 = t428;
    *(uint8_t*)0x7fff001fedc5 = t429;
    *(uint8_t*)0x7fff001fedc4 = t430;
    *(uint8_t*)0x7fff001fedc3 = t431;
    *(uint8_t*)0x7fff001fedc2 = t432;
    *(uint8_t*)0x7fff001fedc1 = t433;
    *(uint64_t*)0x7fff001fedc0 = v4459;

    // 0x1411ed2b1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4680;

    // 0x1411ed2d3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4734;

    // 0x1411ed2e0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4754;

    // 0x1411ed2ea: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4767;

    // 0x1411ed2f2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4785;

    // 0x1411ed306: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4814;

    // 0x1411ed31e: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t434;

    // 0x1411ed32a: and ecx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1411ed35d: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t436;
    *(uint8_t*)0x7fff001fecbe = t437;
    *(uint8_t*)0x7fff001fecbd = t438;
    *(uint8_t*)0x7fff001fecbc = t439;
    *(uint8_t*)0x7fff001fecbb = t440;
    *(uint8_t*)0x7fff001fecba = t441;
    *(uint8_t*)0x7fff001fecb9 = t442;
    *(uint64_t*)0x7fff001fecb8 = v4923;

    // 0x1411ed367: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x80;
    *(uint8_t*)0x7fff001fede6 = 0xd9;
    *(uint8_t*)0x7fff001fede5 = 0xa;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x20;
    *(uint8_t*)0x7fff001fede2 = 0x2a;
    *(uint8_t*)0x7fff001fede1 = 0x6b;
    *(uint64_t*)0x7fff001fede0 = v4938;

    // 0x1411ed36f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v4951;

    // 0x1411ed377: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v4964;

    // 0x1411ed390: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t457;
    *(uint8_t*)0x7fff001fecc6 = t458;
    *(uint8_t*)0x7fff001fecc5 = t459;
    *(uint8_t*)0x7fff001fecc4 = t460;
    *(uint8_t*)0x7fff001fecc3 = t461;
    *(uint8_t*)0x7fff001fecc2 = t462;
    *(uint8_t*)0x7fff001fecc1 = t463;
    *(uint64_t*)0x7fff001fecc0 = v4981;

    // 0x1411ed39e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t464;
    *(uint8_t*)0x7fff001fed4e = t465;
    *(uint8_t*)0x7fff001fed4d = t466;
    *(uint8_t*)0x7fff001fed4c = t467;
    *(uint8_t*)0x7fff001fed4b = t468;
    *(uint8_t*)0x7fff001fed4a = t469;
    *(uint8_t*)0x7fff001fed49 = t470;
    *(uint64_t*)0x7fff001fed48 = v4994;

    // 0x1411ed3ac: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t471;
    *(uint8_t*)0x7fff001fedee = t472;
    *(uint8_t*)0x7fff001feded = t473;
    *(uint8_t*)0x7fff001fedec = t474;
    *(uint8_t*)0x7fff001fedeb = t475;
    *(uint8_t*)0x7fff001fedea = t476;
    *(uint8_t*)0x7fff001fede9 = t477;
    *(uint64_t*)0x7fff001fede8 = v5007;

    // 0x1411ed3b7: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t478;
    *(uint8_t*)0x7fff001fecb6 = t479;
    *(uint8_t*)0x7fff001fecb5 = t480;
    *(uint8_t*)0x7fff001fecb4 = t481;
    *(uint8_t*)0x7fff001fecb3 = t482;
    *(uint8_t*)0x7fff001fecb2 = t483;
    *(uint8_t*)0x7fff001fecb1 = t484;
    *(uint64_t*)0x7fff001fecb0 = v5020;

    // 0x1411ed3d3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5037;

    // 0x1411ed449: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xffa4a5545b887663;

    // 0x1411ed450: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5163;

    // 0x1411ed48a: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v4979;

    // 0x1411ed547: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v5439;

    // 0x1411ed555: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5466;

    // 0x1411ed5c2: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed5cb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed5de: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5628;

    // 0x1411ed5ef: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xf;
    *(uint8_t*)0x7fff001fece6 = 0x7b;
    *(uint8_t*)0x7fff001fece5 = 0x5c;
    *(uint8_t*)0x7fff001fece4 = 0xc7;
    *(uint8_t*)0x7fff001fece3 = 0x47;
    *(uint8_t*)0x7fff001fece2 = 0x63;
    *(uint8_t*)0x7fff001fece1 = 0xe2;
    *(uint64_t*)0x7fff001fece0 = v5656;

    // 0x1411ed64c: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xf;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0x5c;
    *(uint8_t*)0x7fff001fecfc = 0xc7;
    *(uint8_t*)0x7fff001fecfb = 0x47;
    *(uint8_t*)0x7fff001fecfa = 0x63;
    *(uint8_t*)0x7fff001fecf9 = 0xe2;
    *(uint64_t*)0x7fff001fecf8 = v5758;

    // 0x1411ed661: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xb0;
    *(uint8_t*)0x7fff001fedae = 0x56;
    *(uint8_t*)0x7fff001fedad = 0xe0;
    *(uint8_t*)0x7fff001fedac = 0xc3;
    *(uint8_t*)0x7fff001fedab = 0x83;
    *(uint8_t*)0x7fff001fedaa = 0xf6;
    *(uint8_t*)0x7fff001feda9 = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v5788;

    // 0x1411ed69f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x22;
    *(uint8_t*)0x7fff001fed9e = 0xb9;
    *(uint8_t*)0x7fff001fed9d = 0x1b;
    *(uint8_t*)0x7fff001fed9c = 0xe1;
    *(uint8_t*)0x7fff001fed9b = 0xa2;
    *(uint8_t*)0x7fff001fed9a = 0xae;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v5857;

    // 0x1411ed6b4: movzx eax, al
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x1411ed6b7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t487;
    *(uint8_t*)0x7fff001fecde = t488;
    *(uint8_t*)0x7fff001fecdd = t489;
    *(uint8_t*)0x7fff001fecdc = t490;
    *(uint8_t*)0x7fff001fecdb = t491;
    *(uint8_t*)0x7fff001fecda = t492;
    *(uint8_t*)0x7fff001fecd9 = t493;
    *(uint64_t*)0x7fff001fecd8 = v5897;

    // 0x1411ed6be: movzx ecx, cl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1411ed6c1: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = v5910;
    *(uint32_t*)0x7fff001fed5c = v5911;

    // 0x1411ed6c7: and ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t499;

    // 0x1411ed6cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t500;
    *(uint8_t*)0x7fff001feda6 = t501;
    *(uint8_t*)0x7fff001feda5 = t502;
    *(uint8_t*)0x7fff001feda4 = t503;
    *(uint8_t*)0x7fff001feda3 = t504;
    *(uint8_t*)0x7fff001feda2 = t505;
    *(uint8_t*)0x7fff001feda1 = t506;
    *(uint64_t*)0x7fff001feda0 = v5929;

    // 0x1411ed6de: movzx eax, al
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x1411ed6e1: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint32_t*)0x7fff001fedb8 = v5957;

    // 0x1411ed6e4: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t512;

    // 0x1411ed7dc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v5986;

    // 0x1411ed80b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t520;
    *(uint8_t*)0x7fff001fee1e = t521;
    *(uint8_t*)0x7fff001fee1d = t522;
    *(uint8_t*)0x7fff001fee1c = t523;
    *(uint8_t*)0x7fff001fee1b = t524;
    *(uint8_t*)0x7fff001fee1a = t525;
    *(uint8_t*)0x7fff001fee19 = t526;
    *(uint64_t*)0x7fff001fee18 = v6293;

    // 0x1411ed835: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6356;

    // 0x1411ed881: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6479;

    // 0x1411ed88f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v6503;

    // 0x1411ed89a: or eax, esi
    *(bytes<0>*)<sym> = t534;

    // 0x1411ed89c: lea ebx, [r12 + rsi]
    *(bytes<0>*)<sym> = t534;

    // 0x1411ed8b5: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6559;

    // 0x1411ed8c3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t535;
    *(uint8_t*)0x7fff001fee0e = t536;
    *(uint8_t*)0x7fff001fee0d = t537;
    *(uint8_t*)0x7fff001fee0c = t538;
    *(uint8_t*)0x7fff001fee0b = t539;
    *(uint8_t*)0x7fff001fee0a = t540;
    *(uint8_t*)0x7fff001fee09 = t541;
    *(uint64_t*)0x7fff001fee08 = v6581;

    // 0x1411ed8cb: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t542;
    *(uint8_t*)0x7fff001fed06 = t543;
    *(uint8_t*)0x7fff001fed05 = t544;
    *(uint8_t*)0x7fff001fed04 = t545;
    *(uint8_t*)0x7fff001fed03 = t546;
    *(uint8_t*)0x7fff001fed02 = t547;
    *(uint8_t*)0x7fff001fed01 = t548;
    *(uint64_t*)0x7fff001fed00 = v6600;

    // 0x1411ed8e8: mov edi, esi
    *(bytes<0>*)<sym> = t534;

    // 0x1411ed8ea: and edi, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1411ed8ec: and ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x1411ed8fa: mov r11d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x1411ed8fd: and r11d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1411ed907: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t551;

    // 0x1411ed90b: or eax, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x1411ed910: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed919: cmp ebx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x1411ed925: and edi, edx
    *(bytes<0>*)<sym> = t554;

    // 0x1411ed92a: sub r9d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1411ed92d: and edx, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1411ed93b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6790;

    // 0x1411ed949: or r9d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x1411ed94e: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed969: mov qword ptr [r13 + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0x5c;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xe2;
    *(uint64_t*)0x7fff001ff008 = v6846;

    // 0x1411ed974: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411ed987: cmp edx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x1411ed994: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v6914;

    // 0x1411ed99c: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v6927;

    // 0x1411ed9a4: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t573;
    *(uint8_t*)0x7fff001fee76 = t574;
    *(uint8_t*)0x7fff001fee75 = t575;
    *(uint8_t*)0x7fff001fee74 = t576;
    *(uint8_t*)0x7fff001fee73 = t577;
    *(uint8_t*)0x7fff001fee72 = t578;
    *(uint8_t*)0x7fff001fee71 = t579;
    *(uint64_t*)0x7fff001fee70 = v6940;

    // 0x1411ed9ab: add eax, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x1411ed9ae: neg eax
    *(bytes<0>*)<sym> = t581;

    // 0x1411ed9b2: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t582;

    // 0x1411ed9ba: and edx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x1411ed9bd: or edx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x1411ed9bf: add edx, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x1411ed9c9: add eax, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x1411ed9cf: sub eax, edx
    *(bytes<0>*)<sym> = t586;

    // 0x1411eda1a: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t587;
    *(uint8_t*)0x7fff001fee96 = t588;
    *(uint8_t*)0x7fff001fee95 = t589;
    *(uint8_t*)0x7fff001fee94 = t590;
    *(uint8_t*)0x7fff001fee93 = t591;
    *(uint8_t*)0x7fff001fee92 = t592;
    *(uint8_t*)0x7fff001fee91 = t593;
    *(uint64_t*)0x7fff001fee90 = v7115;

    // 0x1411eda1e: mov eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t594;

    // 0x1411edac8: mov qword ptr [r13 + 0x90], r9
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7300;

    // 0x1411edae7: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v7335;

    // 0x1411edb26: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t602;
    *(uint8_t*)0x7fff001fef36 = t603;
    *(uint8_t*)0x7fff001fef35 = t604;
    *(uint8_t*)0x7fff001fef34 = t605;
    *(uint8_t*)0x7fff001fef33 = t606;
    *(uint8_t*)0x7fff001fef32 = t607;
    *(uint8_t*)0x7fff001fef31 = t608;
    *(uint64_t*)0x7fff001fef30 = v7408;

    // 0x1411edb34: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t609;
    *(uint8_t*)0x7fff001fef46 = t610;
    *(uint8_t*)0x7fff001fef45 = t611;
    *(uint8_t*)0x7fff001fef44 = t612;
    *(uint8_t*)0x7fff001fef43 = t613;
    *(uint8_t*)0x7fff001fef42 = t614;
    *(uint8_t*)0x7fff001fef41 = t615;
    *(uint64_t*)0x7fff001fef40 = v7427;

    // 0x1411edb50: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t616;
    *(uint8_t*)0x7fff001fef9e = t617;
    *(uint8_t*)0x7fff001fef9d = t618;
    *(uint8_t*)0x7fff001fef9c = t619;
    *(uint8_t*)0x7fff001fef9b = t620;
    *(uint8_t*)0x7fff001fef9a = t621;
    *(uint8_t*)0x7fff001fef99 = t622;
    *(uint64_t*)0x7fff001fef98 = v7456;

    // 0x1411edb6c: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v7491;

    // 0x1411edb73: mov eax, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = t419;

    // 0x1411edb85: mov r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t395;

    // 0x1411edbb6: mov ecx, eax
    *(bytes<0>*)<sym> = t630;

    // 0x1411edbe9: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t631;

    // 0x1411edc25: mov eax, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x1411edc39: movzx edx, dl
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x1411edc43: and r9d, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1411edcca: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411edd03: mov byte ptr [r11 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t636;
    *(uint8_t*)0x7fff001fefdf = t636;

    // 0x1411edd0a: mov dword ptr [r11 + 0x199], esi
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint32_t*)0x7fff001fefd9 = t641;

    // 0x1411edd15: mov word ptr [r11 + 0x19d], si
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint16_t*)0x7fff001fefdd = t644;

    // 0x1411edd73: mov byte ptr [r11 + 0x1a0], al
    *(uint8_t*)0x7fff001fefe0 = 0x26;

    // 0x1411edd81: mov byte ptr [r11 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0xf3;

    // 0x1411edd88: mov dword ptr [r11 + 0x1a1], edi
    *(uint8_t*)0x7fff001fefe4 = 0x35;
    *(uint8_t*)0x7fff001fefe3 = 0x1d;
    *(uint8_t*)0x7fff001fefe2 = 0xe5;
    *(uint8_t*)0x7fff001fefe1 = 0x6e;
    *(uint32_t*)0x7fff001fefe1 = 0x351de56e;

    // 0x1411edd93: mov word ptr [r11 + 0x1a5], di
    *(uint8_t*)0x7fff001fefe6 = 0xb8;
    *(uint8_t*)0x7fff001fefe5 = 0xcd;
    *(uint16_t*)0x7fff001fefe5 = 0xb8cd;

    // 0x1411eddc2: mov byte ptr [r11 + 0x1a8], al
    *(uint8_t*)0x7fff001fefe8 = 0xc6;

    // 0x1411eddc9: mov byte ptr [r11 + 0x1af], 0x9c
    *(uint8_t*)0x7fff001fefef = 0x9c;

    // 0x1411eddd1: mov word ptr [r11 + 0x1ad], 0xd782
    *(uint8_t*)0x7fff001fefee = 0xd7;
    *(uint8_t*)0x7fff001fefed = 0x82;
    *(uint16_t*)0x7fff001fefed = 0xd782;

    // 0x1411edddb: mov dword ptr [r11 + 0x1a9], 0xd85623e7
    *(uint8_t*)0x7fff001fefec = 0xd8;
    *(uint8_t*)0x7fff001fefeb = 0x56;
    *(uint8_t*)0x7fff001fefea = 0x23;
    *(uint8_t*)0x7fff001fefe9 = 0xe7;
    *(uint32_t*)0x7fff001fefe9 = 0xd85623e7;

    // 0x1411edde6: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xb6;
    *(uint8_t*)0x7fff001feff6 = 0x5;
    *(uint8_t*)0x7fff001feff5 = 0xf0;
    *(uint8_t*)0x7fff001feff4 = 0xe8;
    *(uint8_t*)0x7fff001feff3 = 0xfe;
    *(uint8_t*)0x7fff001feff2 = 0x70;
    *(uint8_t*)0x7fff001feff1 = 0xbe;
    *(uint64_t*)0x7fff001feff0 = v8192;

    // 0x1403b32d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403b32d8;

    // 0x1403b32e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403b32e4;

    // 0xf7b5cc74763e27b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t645;
    *(uint8_t*)0xf7b5cc74763e27b = t645;

    // 0xf7b5cc74763e27d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t646;
    *(uint8_t*)0xf7b5cc74763e27b = t646;

    // 0xf7b5cc74763e27f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t647;
    *(uint8_t*)0xf7b5cc74763e27b = t647;

    // 0xf7b5cc74763e281: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t648;
    *(uint8_t*)0xf7b5cc74763e27b = t648;

    // 0xf7b5cc74763e283: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t649;
    *(uint8_t*)0xf7b5cc74763e27b = t649;

    // 0xf7b5cc74763e285: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t650;
    *(uint8_t*)0xf7b5cc74763e27b = t650;

    // 0xf7b5cc74763e287: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t651;
    *(uint8_t*)0xf7b5cc74763e27b = t651;

    // 0xf7b5cc74763e289: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t652;
    *(uint8_t*)0xf7b5cc74763e27b = t652;

    // 0xf7b5cc74763e28b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t653;
    *(uint8_t*)0xf7b5cc74763e27b = t653;

    // 0xf7b5cc74763e28d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t654;
    *(uint8_t*)0xf7b5cc74763e27b = t654;

    // 0xf7b5cc74763e28f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t655;
    *(uint8_t*)0xf7b5cc74763e27b = t655;

    // 0xf7b5cc74763e291: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t656;
    *(uint8_t*)0xf7b5cc74763e27b = t656;

    // 0xf7b5cc74763e293: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t657;
    *(uint8_t*)0xf7b5cc74763e27b = t657;

    // 0xf7b5cc74763e295: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t658;
    *(uint8_t*)0xf7b5cc74763e27b = t658;

    // 0xf7b5cc74763e297: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t659;
    *(uint8_t*)0xf7b5cc74763e27b = t659;

    // 0xf7b5cc74763e299: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t660;
    *(uint8_t*)0xf7b5cc74763e27b = t660;

    // 0xf7b5cc74763e29b: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t661;
    *(uint8_t*)0xf7b5cc74763e27b = t661;

    // 0xf7b5cc74763e29d: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t662;
    *(uint8_t*)0xf7b5cc74763e27b = t662;

    // 0xf7b5cc74763e29f: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t663;
    *(uint8_t*)0xf7b5cc74763e27b = t663;

    // 0xf7b5cc74763e2a1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t664;
    *(uint8_t*)0xf7b5cc74763e27b = t664;

    // 0xf7b5cc74763e2a3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t665;
    *(uint8_t*)0xf7b5cc74763e27b = t665;

    // 0xf7b5cc74763e2a5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t666;
    *(uint8_t*)0xf7b5cc74763e27b = t666;

    // 0xf7b5cc74763e2a7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t667;
    *(uint8_t*)0xf7b5cc74763e27b = t667;

    // 0xf7b5cc74763e2a9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t668;
    *(uint8_t*)0xf7b5cc74763e27b = t668;

    // 0xf7b5cc74763e2ab: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t669;
    *(uint8_t*)0xf7b5cc74763e27b = t669;

    // 0xf7b5cc74763e2ad: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t670;
    *(uint8_t*)0xf7b5cc74763e27b = t670;

    // 0xf7b5cc74763e2af: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t671;
    *(uint8_t*)0xf7b5cc74763e27b = t671;

    // 0xf7b5cc74763e2b1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t672;
    *(uint8_t*)0xf7b5cc74763e27b = t672;

    // 0xf7b5cc74763e2b3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t673;
    *(uint8_t*)0xf7b5cc74763e27b = t673;

    // 0xf7b5cc74763e2b5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t674;
    *(uint8_t*)0xf7b5cc74763e27b = t674;

    // 0xf7b5cc74763e2b7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t675;
    *(uint8_t*)0xf7b5cc74763e27b = t675;

    // 0xf7b5cc74763e2b9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t676;
    *(uint8_t*)0xf7b5cc74763e27b = t676;

    // 0xf7b5cc74763e2bb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t677;
    *(uint8_t*)0xf7b5cc74763e27b = t677;

    // 0xf7b5cc74763e2bd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t678;
    *(uint8_t*)0xf7b5cc74763e27b = t678;

    // 0xf7b5cc74763e2bf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t679;
    *(uint8_t*)0xf7b5cc74763e27b = t679;

    // 0xf7b5cc74763e2c1: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t680;
    *(uint8_t*)0xf7b5cc74763e27b = t680;

    // 0xf7b5cc74763e2c3: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t681;
    *(uint8_t*)0xf7b5cc74763e27b = t681;

    // 0xf7b5cc74763e2c5: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t682;
    *(uint8_t*)0xf7b5cc74763e27b = t682;

    // 0xf7b5cc74763e2c7: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t683;
    *(uint8_t*)0xf7b5cc74763e27b = t683;

    // 0xf7b5cc74763e2c9: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t684;
    *(uint8_t*)0xf7b5cc74763e27b = t684;

    // 0xf7b5cc74763e2cb: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t685;
    *(uint8_t*)0xf7b5cc74763e27b = t685;

    // 0xf7b5cc74763e2cd: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t686;
    *(uint8_t*)0xf7b5cc74763e27b = t686;

    // 0xf7b5cc74763e2cf: add byte ptr [rax], al
    *(uint8_t*)0xf7b5cc74763e27b = t687;
    *(uint8_t*)0xf7b5cc74763e27b = t687;
```
