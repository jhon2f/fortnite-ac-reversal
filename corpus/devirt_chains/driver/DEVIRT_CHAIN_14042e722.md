# Devirtualized pseudocode — chain driver_14042e722

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042e722` |
| seed | `0xf3b17ece0ed7548c` |
| insns_emulated | `3477` |
| expected_insns | `934` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cdf5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 873 |
| raw mem_writes | 6141 |
| stmts after lifting | 2136 |
| constant-only writes before fold | 1117 |
| constant-only writes after fold  | 1117 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 573 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cdf7
```

## CSE common sub-expressions

```
    t1 = (v3004 ^ v3000)
    t2 = (v3006 * v3000)
    t3 = (v3017 >> 0x3c)
    t4 = (v3026 >> 0x20)
    t5 = (v3028 >> (zext<64>(extract<7:0>(v3019)) & 0x3f))
    t6 = (v3044 ^ v3042)
    t7 = (v3048 * v3042)
    t8 = (v3059 >> 0x3c)
    t9 = (v3068 >> 0x20)
   t10 = (v3070 >> (zext<64>(extract<7:0>(v3061)) & 0x3f))
   t11 = (v3035 ^ v3013)
   t12 = (v3084 * v3000)
   t13 = (v3077 ^ v3055)
   t14 = (v3095 * v3042)
   t15 = (v3091 ^ v3102)
   t16 = (v3113 + v3106)
   t17 = (v3125 ^ v3123)
   t18 = (v3127 * v3123)
   t19 = (v3138 >> 0x3c)
   t20 = (v3147 >> 0x20)
   t21 = (v3149 >> (zext<64>(extract<7:0>(v3140)) & 0x3f))
   t22 = (v3156 ^ v3134)
   t23 = (v3163 * v3123)
   t24 = (v3170 ^ v3102)
   t25 = (v3181 ^ v3174)
   t26 = (v3192 ^ v3190)
   t27 = (v3205 * v3190)
   t28 = (v3216 >> 0x3c)
   t29 = (v3225 >> 0x20)
   t30 = (v3227 >> (zext<64>(extract<7:0>(v3218)) & 0x3f))
   t31 = (v3234 ^ v3212)
   t32 = (v3241 * v3190)
   t33 = (v3248 ^ v3102)
   t34 = (v3259 ^ v3252)
   t35 = (v3261 | v3183)
   t36 = concat(0x0, ((v3280 == 1) ? 0x1 : 0x0))
   t37 = (v3286 ^ v3284)
   t38 = (v3288 * v3284)
   t39 = (v3299 >> 0x3c)
   t40 = (v3308 >> 0x20)
   t41 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
   t42 = (v3317 ^ v3295)
   t43 = (v3324 * v3284)
   t44 = (v3331 ^ v3102)
   t45 = concat(0x0, ((v3350 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3356)
   t47 = (v3357 * v3115)
   t48 = (v3693 + v3368)
   t49 = (v4124 ^ v4122)
   t50 = (v4126 * v4122)
   t51 = (v4137 >> 0x3c)
   t52 = (v4146 >> 0x20)
   t53 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t54 = (v4155 ^ v4133)
   t55 = (v4171 ^ v4169)
   t56 = (v4173 * v4169)
   t57 = (v4184 >> 0x3c)
   t58 = (v4193 >> 0x20)
   t59 = (v4195 >> (zext<64>(extract<7:0>(v4186)) & 0x3f))
   t60 = (v4162 * v4122)
   t61 = (v4202 ^ v4180)
   t62 = (v4213 * v4169)
   t63 = (v4220 ^ v4209)
   t64 = (v4233 ^ v4231)
   t65 = (v4246 * v4231)
   t66 = (v4257 >> 0x3c)
   t67 = (v4266 >> 0x20)
   t68 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t69 = (v4282 ^ v4224)
   t70 = (v4275 ^ v4253)
   t71 = (v4291 * v4231)
   t72 = (v4298 ^ v4209)
   t73 = (v4320 ^ v4302)
   t74 = (v4322 | v4284)
   t75 = concat(extract<63:8>(v4253), ((v4347 == 1) ? 0x1 : 0x0))
   t76 = (v4120 ^ v4351)
   t77 = (v4353 * v4351)
   t78 = (v4364 >> 0x3c)
   t79 = (v4373 >> 0x20)
   t80 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t81 = (v4382 ^ v4360)
   t82 = (v4389 * v4351)
   t83 = concat(extract<63:8>(v4253), (((v4347 == 1) ? 0x1 : 0x0) & 0x1))
   t84 = (v4396 ^ v4209)
   t85 = concat(0x0, ((v4422 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4429)
   t87 = zext<?>(v4432)
   t88 = concat(extract<63:8>(v4360), 0x1)
   t89 = concat(extract<63:8>(v4360), 0x0)
   t90 = (v4534 | v4521)
   t91 = (v4556 | v4574)
   t92 = concat(extract<63:8>(v4209), 0x0)
   t93 = (v4662 * v4655)
   t94 = (v4668 + v4664)
   t95 = (v4678 * v4596)
   t96 = (v4684 + v4680)
   t97 = (v4670 * 0x600000000400)
   t98 = (v4686 * v2055)
   t99 = (v5634 - v5636)
  t100 = (v5638 + 0xa11f1)
  t101 = (v5636 + v5656)
  t102 = (v5752 - v5759)
  t103 = (v5815 + v5767)
  t104 = (v5866 - v5858)
  t105 = (v5836 - v5858)
  t106 = (v5880 - v5876)
  t107 = (v5896 + v5888)
  t108 = (v5912 - v5858)
  t109 = (v5914 - v5910)
  t110 = (v5932 ^ v5930)
  t111 = (v5934 * v5930)
  t112 = (v5945 >> 0x3c)
  t113 = (v5954 >> 0x20)
  t114 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
  t115 = (v5963 ^ v5941)
  t116 = (v5970 * v5930)
  t117 = (v5977 ^ v4209)
  t118 = (v5981 - v5858)
  t119 = (v5988 - v5876)
  t120 = (v6004 - v6012)
  t121 = (v6024 + v6016)
  t122 = (v5656 + v3695)
  t123 = (v6042 + v5910)
  t124 = (v6050 + v6012)
  t125 = (v6066 + v6058)
  t126 = (v6026 * v6076)
  t127 = (v6068 + v6078)
  t128 = (v6101 & v6103)
  t129 = (v6105 + v6105)
  t130 = (v6120 + v6103)
  t131 = (v6122 - v6112)
  t132 = -(v6170)
  t133 = (v6206 & v6204)
  t134 = (v6130 & v6204)
  t135 = (v6222 >> 0x23)
  t136 = (v6231 >> 0x22)
  t137 = zext<?>(v6242)
  t138 = zext<?>(v6258)
  t139 = (v6132 & v6204)
  t140 = zext<?>(v6282)
  t141 = zext<?>(v6308)
  t142 = (v6309 << 0x23)
  t143 = (v6317 | v6267)
  t144 = (v6331 + v6187)
  t145 = (v6341 - v6333)
  t146 = (v6187 + v6355)
  t147 = (v6367 - v6351)
  t148 = (v6369 - v6355)
  t149 = (v6355 + v6351)
  t150 = -(v6359)
  t151 = (v6415 - v6431)
  t152 = (v6423 + v6431)
  t153 = (v6435 * v6076)
  t154 = (v6443 + v6451)
  t155 = (v6463 - v6465)
  t156 = (v6467 * v4596)
  t157 = (v6475 + v6465)
  t158 = -(v6233)
  t159 = (v6324 - v6233)
  t160 = (v6512 - v6508)
  t161 = (v6528 + v6508)
  t162 = (v6233 + v6532)
  t163 = -(v6532)
  t164 = (v6548 * v4556)
  t165 = (v6556 + v6540)
  t166 = zext<?>(v6574)
  t167 = zext<?>(v6582)
  t168 = zext<?>(v6597)
  t169 = zext<?>(v6600)
  t170 = zext<?>(v6608)
  t171 = (v6623 >> 0x1d)
  t172 = zext<?>(v6632)
  t173 = zext<?>(v6635)
  t174 = zext<?>(v6652)
  t175 = zext<?>(v6655)
  t176 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6707)
  t178 = zext<?>(v6723)
  t179 = zext<?>(v6732)
  t180 = (v6724 << 0x1d)
  t181 = (v6572 >> 0x3a)
  t182 = concat(0x0, extract<7:0>(v6761))
  t183 = concat(extract<63:8>(v6636), 0x0)
  t184 = concat(extract<63:8>(v6865), (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6891)
  t186 = zext<?>(v6900)
  t187 = concat(extract<63:8>(v6901), ((v6914 == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v6914 == 1) ? 0x1 : 0x0)))
  t189 = concat(0x0, (((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v6914 == 1) ? 0x1 : 0x0)) | (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v6914 == 1) ? 0x1 : 0x0)) | (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6761)))
  t191 = concat(0x0, (extract<7:0>(v6761) - ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v6914 == 1) ? 0x1 : 0x0)) | (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6761))))
  t192 = (v6964 & v6747)
  t193 = zext<?>(v6974)
  t194 = (v6975 << 0x3a)
  t195 = (v6966 | v6977)
  t196 = (v6991 - v6984)
  t197 = (v6993 * v7001)
  t198 = (v7003 + v6984)
  t199 = -(v7026)
  t200 = (v7167 * v4433)
  t201 = (v7205 + v7175)
  t202 = (v7245 - v6984)
  t203 = (v7247 * v7001)
  t204 = (v7255 + v6984)
  t205 = (v7278 - v7026)
  t206 = (v7282 - v7040)
  t207 = (v7298 + v7040)
  t208 = (v7280 + v7302)
  t209 = -(v7302)
  t210 = (v7318 * v4556)
  t211 = (v7326 + v7310)
  t212 = (v7383 + v3695)
  t213 = (v7484 * v4536)
  t214 = (v7520 + v7492)
  t215 = (v7536 + v7528)
  t216 = (v7538 + v6082)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v3046)
  t302 = extract<55:48>(v3046)
  t303 = extract<47:40>(v3046)
  t304 = extract<39:32>(v3046)
  t305 = extract<31:24>(v3046)
  t306 = extract<23:16>(v3046)
  t307 = extract<15:8>(v3046)
  t308 = (v3335 - v3342)
  t309 = (extract<31:0>(v3354) & extract<31:0>(v3282))
  t310 = extract<63:56>(v3364)
  t311 = extract<55:48>(v3364)
  t312 = extract<47:40>(v3364)
  t313 = extract<39:32>(v3364)
  t314 = extract<31:24>(v3364)
  t315 = extract<23:16>(v3364)
  t316 = extract<15:8>(v3364)
  t317 = extract<63:56>(v3695)
  t318 = extract<55:48>(v3695)
  t319 = extract<47:40>(v3695)
  t320 = extract<39:32>(v3695)
  t321 = extract<31:24>(v3695)
  t322 = extract<23:16>(v3695)
  t323 = extract<15:8>(v3695)
  t324 = extract<63:56>(v4120)
  t325 = extract<55:48>(v4120)
  t326 = extract<47:40>(v4120)
  t327 = extract<39:32>(v4120)
  t328 = extract<31:24>(v4120)
  t329 = extract<23:16>(v4120)
  t330 = extract<15:8>(v4120)
  t331 = extract<63:56>(v4209)
  t332 = extract<55:48>(v4209)
  t333 = extract<47:40>(v4209)
  t334 = extract<39:32>(v4209)
  t335 = extract<31:24>(v4209)
  t336 = extract<23:16>(v4209)
  t337 = extract<15:8>(v4209)
  t338 = (v4407 - v4414)
  t339 = (((v4347 == 1) ? 0x1 : 0x0) & 0x1)
  t340 = zext<?>(v4428)
  t341 = (extract<31:0>(v4426) & v4429)
  t342 = extract<63:56>(v4433)
  t343 = extract<55:48>(v4433)
  t344 = extract<47:40>(v4433)
  t345 = extract<39:32>(v4433)
  t346 = extract<31:24>(v4432)
  t347 = extract<23:16>(v4432)
  t348 = extract<15:8>(v4432)
  t349 = extract<63:56>(v4536)
  t350 = extract<55:48>(v4536)
  t351 = extract<47:40>(v4536)
  t352 = extract<39:32>(v4536)
  t353 = extract<31:24>(v4536)
  t354 = extract<23:16>(v4536)
  t355 = extract<15:8>(v4536)
  t356 = extract<63:56>(v4556)
  t357 = extract<55:48>(v4556)
  t358 = extract<47:40>(v4556)
  t359 = extract<39:32>(v4556)
  t360 = extract<31:24>(v4556)
  t361 = extract<23:16>(v4556)
  t362 = extract<15:8>(v4556)
  t363 = extract<63:56>(v4596)
  t364 = extract<55:48>(v4596)
  t365 = extract<47:40>(v4596)
  t366 = extract<39:32>(v4596)
  t367 = extract<31:24>(v4596)
  t368 = extract<23:16>(v4596)
  t369 = extract<15:8>(v4596)
  t370 = extract<63:56>(v4696)
  t371 = extract<55:48>(v4696)
  t372 = extract<47:40>(v4696)
  t373 = extract<39:32>(v4696)
  t374 = extract<31:24>(v4696)
  t375 = extract<23:16>(v4696)
  t376 = extract<15:8>(v4696)
  t377 = extract<63:56>(v4711)
  t378 = extract<55:48>(v4711)
  t379 = extract<47:40>(v4711)
  t380 = extract<39:32>(v4711)
  t381 = extract<31:24>(v4711)
  t382 = extract<23:16>(v4711)
  t383 = extract<15:8>(v4711)
  t384 = extract<63:56>(v4726)
  t385 = extract<55:48>(v4726)
  t386 = extract<47:40>(v4726)
  t387 = extract<39:32>(v4726)
  t388 = extract<31:24>(v4726)
  t389 = extract<23:16>(v4726)
  t390 = extract<15:8>(v4726)
  t391 = extract<63:56>(v4739)
  t392 = extract<55:48>(v4739)
  t393 = extract<47:40>(v4739)
  t394 = extract<39:32>(v4739)
  t395 = extract<31:24>(v4739)
  t396 = extract<23:16>(v4739)
  t397 = extract<15:8>(v4739)
  t398 = extract<63:56>(v4752)
  t399 = extract<55:48>(v4752)
  t400 = extract<47:40>(v4752)
  t401 = extract<39:32>(v4752)
  t402 = extract<31:24>(v4752)
  t403 = extract<23:16>(v4752)
  t404 = extract<15:8>(v4752)
  t405 = extract<63:56>(v4767)
  t406 = extract<55:48>(v4767)
  t407 = extract<47:40>(v4767)
  t408 = extract<39:32>(v4767)
  t409 = extract<31:24>(v4767)
  t410 = extract<23:16>(v4767)
  t411 = extract<15:8>(v4767)
  t412 = extract<63:56>(v4780)
  t413 = extract<55:48>(v4780)
  t414 = extract<47:40>(v4780)
  t415 = extract<39:32>(v4780)
  t416 = extract<31:24>(v4780)
  t417 = extract<23:16>(v4780)
  t418 = extract<15:8>(v4780)
  t419 = extract<63:56>(v4793)
  t420 = extract<55:48>(v4793)
  t421 = extract<47:40>(v4793)
  t422 = extract<39:32>(v4793)
  t423 = extract<31:24>(v4793)
  t424 = extract<23:16>(v4793)
  t425 = extract<15:8>(v4793)
  t426 = extract<63:56>(v6082)
  t427 = extract<55:48>(v6082)
  t428 = extract<47:40>(v6082)
  t429 = extract<39:32>(v6082)
  t430 = extract<31:24>(v6082)
  t431 = extract<23:16>(v6082)
  t432 = extract<15:8>(v6082)
  t433 = (extract<31:0>(v6235) & 0x1c1548c9)
  t434 = (v6215 - v6208)
  t435 = (extract<31:0>(v6224) + zext<?>(v6252))
  t436 = (v6215 - v6267)
  t437 = (v6258 - (v6242 + zext<?>(v6276)))
  t438 = (v6282 + 0xe0aa464)
  t439 = extract<63:56>(v6479)
  t440 = extract<55:48>(v6479)
  t441 = extract<47:40>(v6479)
  t442 = extract<39:32>(v6479)
  t443 = extract<31:24>(v6479)
  t444 = extract<23:16>(v6479)
  t445 = extract<15:8>(v6479)
  t446 = extract<31:0>(v6572)
  t447 = (v6597 & 0x1fffffff)
  t448 = (v6582 & 0x1fffffff)
  t449 = extract<31:0>(v6625)
  t450 = (v6632 & 0x1fffffff)
  t451 = -(v6608)
  t452 = (v6652 & 0x1fffffff)
  t453 = -(extract<31:0>(v6695))
  t454 = (0x1fffffff & v6723)
  t455 = (v6732 - v6707)
  t456 = extract<63:56>(v6828)
  t457 = extract<55:48>(v6828)
  t458 = extract<47:40>(v6828)
  t459 = extract<39:32>(v6828)
  t460 = extract<31:24>(v6828)
  t461 = extract<23:16>(v6828)
  t462 = extract<15:8>(v6828)
  t463 = extract<63:56>(v6455)
  t464 = extract<55:48>(v6455)
  t465 = extract<47:40>(v6455)
  t466 = extract<39:32>(v6455)
  t467 = extract<31:24>(v6455)
  t468 = extract<23:16>(v6455)
  t469 = extract<15:8>(v6455)
  t470 = extract<63:56>(v6852)
  t471 = extract<55:48>(v6852)
  t472 = extract<47:40>(v6852)
  t473 = extract<39:32>(v6852)
  t474 = extract<31:24>(v6852)
  t475 = extract<23:16>(v6852)
  t476 = extract<15:8>(v6852)
  t477 = extract<63:56>(v6865)
  t478 = extract<55:48>(v6865)
  t479 = extract<47:40>(v6865)
  t480 = extract<39:32>(v6865)
  t481 = extract<31:24>(v6865)
  t482 = extract<23:16>(v6865)
  t483 = extract<15:8>(v6865)
  t484 = extract<63:56>(v6560)
  t485 = extract<55:48>(v6560)
  t486 = extract<47:40>(v6560)
  t487 = extract<39:32>(v6560)
  t488 = extract<31:24>(v6560)
  t489 = extract<23:16>(v6560)
  t490 = extract<15:8>(v6560)
  t491 = (v6655 + extract<31:0>(v6695))
  t492 = -(v6891)
  t493 = (v6900 & 0x1fffffff)
  t494 = (extract<7:0>(v6761) - ((((((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0) & ((v6914 == 1) ? 0x1 : 0x0)) | (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6761)))
  t495 = zext<?>(v6973)
  t496 = extract<63:56>(v7007)
  t497 = extract<55:48>(v7007)
  t498 = extract<47:40>(v7007)
  t499 = extract<39:32>(v7007)
  t500 = extract<31:24>(v7007)
  t501 = extract<23:16>(v7007)
  t502 = extract<15:8>(v7007)
  t503 = extract<63:56>(v7213)
  t504 = extract<55:48>(v7213)
  t505 = extract<47:40>(v7213)
  t506 = extract<39:32>(v7213)
  t507 = extract<31:24>(v7213)
  t508 = extract<23:16>(v7213)
  t509 = extract<15:8>(v7213)
  t510 = extract<63:56>(v7232)
  t511 = extract<55:48>(v7232)
  t512 = extract<47:40>(v7232)
  t513 = extract<39:32>(v7232)
  t514 = extract<31:24>(v7232)
  t515 = extract<23:16>(v7232)
  t516 = extract<15:8>(v7232)
  t517 = extract<63:56>(v7259)
  t518 = extract<55:48>(v7259)
  t519 = extract<47:40>(v7259)
  t520 = extract<39:32>(v7259)
  t521 = extract<31:24>(v7259)
  t522 = extract<23:16>(v7259)
  t523 = extract<15:8>(v7259)
  t524 = extract<63:56>(v7330)
  t525 = extract<55:48>(v7330)
  t526 = extract<47:40>(v7330)
  t527 = extract<39:32>(v7330)
  t528 = extract<31:24>(v7330)
  t529 = extract<23:16>(v7330)
  t530 = extract<15:8>(v7330)
  t531 = extract<63:56>(v7391)
  t532 = extract<55:48>(v7391)
  t533 = extract<47:40>(v7391)
  t534 = extract<39:32>(v7391)
  t535 = extract<31:24>(v7391)
  t536 = extract<23:16>(v7391)
  t537 = extract<15:8>(v7391)
  t538 = extract<7:0>(v7612)
  t539 = (0x2 * extract<7:0>(v7612))
  t540 = (0x3 * extract<7:0>(v7612))
  t541 = (0x4 * extract<7:0>(v7612))
  t542 = (0x5 * extract<7:0>(v7612))
  t543 = (0x6 * extract<7:0>(v7612))
  t544 = (0x7 * extract<7:0>(v7612))
  t545 = (0x8 * extract<7:0>(v7612))
  t546 = (0x9 * extract<7:0>(v7612))
  t547 = (0xa * extract<7:0>(v7612))
  t548 = (0xb * extract<7:0>(v7612))
  t549 = (0xc * extract<7:0>(v7612))
  t550 = (0xd * extract<7:0>(v7612))
  t551 = (0xe * extract<7:0>(v7612))
  t552 = (0xf * extract<7:0>(v7612))
  t553 = (0x10 * extract<7:0>(v7612))
  t554 = (0x11 * extract<7:0>(v7612))
  t555 = (0x12 * extract<7:0>(v7612))
  t556 = (0x13 * extract<7:0>(v7612))
  t557 = (0x14 * extract<7:0>(v7612))
  t558 = (0x15 * extract<7:0>(v7612))
  t559 = (0x16 * extract<7:0>(v7612))
  t560 = (0x17 * extract<7:0>(v7612))
  t561 = (0x18 * extract<7:0>(v7612))
  t562 = (0x19 * extract<7:0>(v7612))
  t563 = (0x1a * extract<7:0>(v7612))
  t564 = (0x1b * extract<7:0>(v7612))
  t565 = (0x1c * extract<7:0>(v7612))
  t566 = (0x1d * extract<7:0>(v7612))
  t567 = (0x1e * extract<7:0>(v7612))
  t568 = (0x1f * extract<7:0>(v7612))
  t569 = (0x20 * extract<7:0>(v7612))
  t570 = (0x21 * extract<7:0>(v7612))
  t571 = (0x22 * extract<7:0>(v7612))
  t572 = (0x23 * extract<7:0>(v7612))
  t573 = (0x24 * extract<7:0>(v7612))
  t574 = (0x25 * extract<7:0>(v7612))
  t575 = (0x26 * extract<7:0>(v7612))
  t576 = (0x27 * extract<7:0>(v7612))
  t577 = (0x28 * extract<7:0>(v7612))
  t578 = (0x29 * extract<7:0>(v7612))
  t579 = (0x2a * extract<7:0>(v7612))
  t580 = (0x2b * extract<7:0>(v7612))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f16e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422cdbbc: mov rbp, rsp
    rbp = v2770;

    // 0x1422cdbc6: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1422cdbcb: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422cdbd7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1422cdc2a: mov rbx, rdi
    rbx = v2877;

    // 0x1422cdc60: imul r8, rcx
    r8 = v2838;

    // 0x1422cdc8b: mov rax, rsi
    rax = v2792;

    // 0x1422cdc8e: mov rdi, rsi
    rdi = v2792;

    // 0x1422cdc91: xor rdi, rdx
    rdi = t1;

    // 0x1422cdc94: imul rdi, rdx
    rdi = t2;

    // 0x1422cdc98: mov rcx, rdi
    rcx = v3013;

    // 0x1422cdc9b: shr rcx, 0x3c
    rcx = t3;

    // 0x1422cdc9f: mov rsi, rdi
    rsi = v3013;

    // 0x1422cdca2: shr rsi, 0x20
    rsi = t4;

    // 0x1422cdca6: shr rsi, cl
    rsi = t5;

    // 0x1422cdcb3: mov r9, rax
    r9 = v3002;

    // 0x1422cdcb6: mov r10, rax
    r10 = v3002;

    // 0x1422cdcb9: xor r9, r8
    r9 = t6;

    // 0x1422cdcbc: imul r9, r8
    r9 = t7;

    // 0x1422cdcc0: mov rcx, r9
    rcx = v3055;

    // 0x1422cdcc3: shr rcx, 0x3c
    rcx = t8;

    // 0x1422cdcc7: mov rax, r9
    rax = v3055;

    // 0x1422cdcca: shr rax, 0x20
    rax = t9;

    // 0x1422cdcce: shr rax, cl
    rax = t10;

    // 0x1422cdcd1: xor rsi, rdi
    rsi = t11;

    // 0x1422cdcd4: imul rsi, rdx
    rsi = t12;

    // 0x1422cdcd8: xor rax, r9
    rax = t13;

    // 0x1422cdcdb: imul rax, r8
    rax = t14;

    // 0x1422cdcdf: xor rsi, rax
    rsi = t15;

    // 0x1422cdcec: add rdx, rsi
    rdx = t16;

    // 0x1422cdcf9: mov rdi, r10
    rdi = v3046;

    // 0x1422cdcfc: xor rdi, rsi
    rdi = t17;

    // 0x1422cdcff: imul rdi, rsi
    rdi = t18;

    // 0x1422cdd03: mov rcx, rdi
    rcx = v3134;

    // 0x1422cdd06: shr rcx, 0x3c
    rcx = t19;

    // 0x1422cdd0a: mov r8, rdi
    r8 = v3134;

    // 0x1422cdd0d: shr r8, 0x20
    r8 = t20;

    // 0x1422cdd11: shr r8, cl
    r8 = t21;

    // 0x1422cdd14: xor r8, rdi
    r8 = t22;

    // 0x1422cdd17: imul r8, rsi
    r8 = t23;

    // 0x1422cdd1b: xor r8, rax
    r8 = t24;

    // 0x1422cdd28: xor rdi, r8
    rdi = t25;

    // 0x1422cdd35: mov r8, r10
    r8 = v3046;

    // 0x1422cdd3f: xor r8, rsi
    r8 = t26;

    // 0x1422cdd42: imul r8, rsi
    r8 = t27;

    // 0x1422cdd46: mov rcx, r8
    rcx = v3212;

    // 0x1422cdd49: shr rcx, 0x3c
    rcx = t28;

    // 0x1422cdd4d: mov r9, r8
    r9 = v3212;

    // 0x1422cdd50: shr r9, 0x20
    r9 = t29;

    // 0x1422cdd54: shr r9, cl
    r9 = t30;

    // 0x1422cdd57: xor r9, r8
    r9 = t31;

    // 0x1422cdd5a: imul r9, rsi
    r9 = t32;

    // 0x1422cdd5e: xor r9, rax
    r9 = t33;

    // 0x1422cdd6b: xor rcx, r9
    rcx = t34;

    // 0x1422cdd70: or rcx, rdi
    rcx = t35;

    // 0x1422cdd73: sete sil
    rsi = t36;

    // 0x1422cdd81: mov r8, r10
    r8 = v3046;

    // 0x1422cdd84: xor r8, rdi
    r8 = t37;

    // 0x1422cdd87: imul r8, rdi
    r8 = t38;

    // 0x1422cdd8b: mov rcx, r8
    rcx = v3295;

    // 0x1422cdd8e: shr rcx, 0x3c
    rcx = t39;

    // 0x1422cdd92: mov r9, r8
    r9 = v3295;

    // 0x1422cdd95: shr r9, 0x20
    r9 = t40;

    // 0x1422cdd99: shr r9, cl
    r9 = t41;

    // 0x1422cdd9c: xor r9, r8
    r9 = t42;

    // 0x1422cdd9f: imul r9, rdi
    r9 = t43;

    // 0x1422cdda3: xor r9, rax
    r9 = t44;

    // 0x1422cddb8: sete al
    rax = t45;

    // 0x1422cddbb: and eax, esi
    rax = t46;

    // 0x1422cddbd: imul rax, rdx
    rax = t47;

    // 0x1422cddc1: mov r9, rax
    r9 = v3364;

    // 0x1422cddcb: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1422cddf5: mov rsi, rax
    rsi = v3392;

    // 0x1422cddf8: mov r8, rax
    r8 = v3392;

    // 0x1422cddfb: xor rsi, rdx
    rsi = v3407;

    // 0x1422cde02: mov rcx, rsi
    rcx = v3420;

    // 0x1422cde09: mov rax, rsi
    rax = v3420;

    // 0x1422cde20: mov rdi, r8
    rdi = v3411;

    // 0x1422cde23: mov r10, r8
    r10 = v3411;

    // 0x1422cde26: xor rdi, rsi
    rdi = v3456;

    // 0x1422cde2d: mov rcx, rdi
    rcx = v3469;

    // 0x1422cde34: mov r8, rdi
    r8 = v3469;

    // 0x1422cde5a: mov rsi, r10
    rsi = v3460;

    // 0x1422cde5d: xor rsi, rdx
    rsi = v3520;

    // 0x1422cde64: mov rcx, rsi
    rcx = v3542;

    // 0x1422cde6b: mov rdi, rsi
    rdi = v3542;

    // 0x1422cdeae: mov rdx, r10
    rdx = v3460;

    // 0x1422cdeb1: xor rdx, rax
    rdx = v3629;

    // 0x1422cdeb8: mov rcx, rdx
    rcx = v3640;

    // 0x1422cdebf: mov rdi, rdx
    rdi = v3640;

    // 0x1422cded0: mov rsi, r12
    rsi = v2673;

    // 0x1422cdeda: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422cdede: add rax, r9
    rax = t48;

    // 0x1422cdf20: mov rdi, rax
    rdi = v3770;

    // 0x1422cdf23: mov r9, rax
    r9 = v3770;

    // 0x1422cdf26: xor rdi, rdx
    rdi = v3774;

    // 0x1422cdf2d: mov rcx, rdi
    rcx = v3787;

    // 0x1422cdf34: mov rax, rdi
    rax = v3787;

    // 0x1422cdf3b: shr rax, cl
    rax = v3802;

    // 0x1422cdf4b: mov r8, r9
    r8 = v3778;

    // 0x1422cdf4e: mov r10, r9
    r10 = v3778;

    // 0x1422cdf51: xor r8, rdi
    r8 = v3823;

    // 0x1422cdf58: mov rcx, r8
    rcx = v3836;

    // 0x1422cdf5f: mov r9, r8
    r9 = v3836;

    // 0x1422cdf81: mov rdi, r10
    rdi = v3827;

    // 0x1422cdf8b: xor rdi, rdx
    rdi = v3887;

    // 0x1422cdf92: mov rcx, rdi
    rcx = v3909;

    // 0x1422cdf99: mov r8, rdi
    r8 = v3909;

    // 0x1422cdfa0: shr r8, cl
    r8 = v3924;

    // 0x1422cdfd1: mov rdx, rbx
    rdx = v2879;

    // 0x1422cdfdd: mov rax, r12
    rax = v3940;

    // 0x1422cdff0: mov rdi, r10
    rdi = v3827;

    // 0x1422cdff3: xor rdi, rax
    rdi = v4022;

    // 0x1422cdffa: mov rcx, rdi
    rcx = v4033;

    // 0x1422ce001: mov r10, rdi
    r10 = v4033;

    // 0x1422ce035: mov rsi, qword ptr [rsi + 0x158]
    rsi = v2059;

    // 0x1422ce046: mov r10, rsi
    r10 = v4120;

    // 0x1422ce049: xor r10, rdi
    r10 = t49;

    // 0x1422ce04c: imul r10, rdi
    r10 = t50;

    // 0x1422ce050: mov rcx, r10
    rcx = v4133;

    // 0x1422ce053: shr rcx, 0x3c
    rcx = t51;

    // 0x1422ce057: mov rdx, r10
    rdx = v4133;

    // 0x1422ce05a: shr rdx, 0x20
    rdx = t52;

    // 0x1422ce05e: shr rdx, cl
    rdx = t53;

    // 0x1422ce061: xor rdx, r10
    rdx = t54;

    // 0x1422ce06e: mov r15, rsi
    r15 = v4120;

    // 0x1422ce071: xor r15, rbx
    r15 = t55;

    // 0x1422ce074: imul r15, rbx
    r15 = t56;

    // 0x1422ce078: mov rcx, r15
    rcx = v4180;

    // 0x1422ce07b: shr rcx, 0x3c
    rcx = t57;

    // 0x1422ce07f: mov r10, r15
    r10 = v4180;

    // 0x1422ce082: shr r10, 0x20
    r10 = t58;

    // 0x1422ce086: shr r10, cl
    r10 = t59;

    // 0x1422ce089: imul rdx, rdi
    rdx = t60;

    // 0x1422ce08d: xor r10, r15
    r10 = t61;

    // 0x1422ce090: imul r10, rbx
    r10 = t62;

    // 0x1422ce094: xor r10, rdx
    r10 = t63;

    // 0x1422ce0a1: mov rbx, rsi
    rbx = v4120;

    // 0x1422ce0a8: xor rbx, rdi
    rbx = t64;

    // 0x1422ce0ab: imul rbx, rdi
    rbx = t65;

    // 0x1422ce0af: mov rcx, rbx
    rcx = v4253;

    // 0x1422ce0b2: shr rcx, 0x3c
    rcx = t66;

    // 0x1422ce0b6: mov r15, rbx
    r15 = v4253;

    // 0x1422ce0b9: shr r15, 0x20
    r15 = t67;

    // 0x1422ce0bd: shr r15, cl
    r15 = t68;

    // 0x1422ce0ca: xor rcx, r10
    rcx = t69;

    // 0x1422ce0cd: xor r15, rbx
    r15 = t70;

    // 0x1422ce0d0: imul r15, rdi
    r15 = t71;

    // 0x1422ce0d4: xor r15, rdx
    r15 = t72;

    // 0x1422ce0e8: xor r10, r15
    r10 = t73;

    // 0x1422ce0eb: mov rax, qword ptr [rbp - 0x28]
    rax = v2987;

    // 0x1422ce0f1: mov r8, r13
    r8 = v2807;

    // 0x1422ce0f7: or r10, rcx
    r10 = t74;

    // 0x1422ce0fa: sete bl
    rbx = t75;

    // 0x1422ce107: xor rsi, r10
    rsi = t76;

    // 0x1422ce10a: imul rsi, r10
    rsi = t77;

    // 0x1422ce10e: mov rcx, rsi
    rcx = v4360;

    // 0x1422ce111: shr rcx, 0x3c
    rcx = t78;

    // 0x1422ce115: mov r13, rsi
    r13 = v4360;

    // 0x1422ce118: shr r13, 0x20
    r13 = t79;

    // 0x1422ce11c: shr r13, cl
    r13 = t80;

    // 0x1422ce11f: xor r13, rsi
    r13 = t81;

    // 0x1422ce122: imul r13, r10
    r13 = t82;

    // 0x1422ce126: and bl, al
    rbx = t83;

    // 0x1422ce128: xor r13, rdx
    r13 = t84;

    // 0x1422ce13e: sete r10b
    r10 = t85;

    // 0x1422ce142: movzx ecx, bl
    rcx = t86;

    // 0x1422ce145: and r10d, ecx
    r10 = t87;

    // 0x1422ce16b: setne sil
    rsi = t88;

    // 0x1422ce16f: or sil, al
    rsi = t88;

    // 0x1422ce172: and sil, bl
    rsi = t89;

    // 0x1422ce17d: mov rdi, r10
    rdi = v4433;

    // 0x1422ce180: or rdi, rbx
    rdi = t90;

    // 0x1422ce183: mov r10, rdi
    r10 = v4536;

    // 0x1422ce18d: or r10, qword ptr [rbp - 0x40]
    r10 = v4543;

    // 0x1422ce19d: or r10, rax
    r10 = t91;

    // 0x1422ce1a4: or r10, rsi
    r10 = v4587;

    // 0x1422ce1b1: mov dl, byte ptr [rbp - 0x18]
    rdx = t92;

    // 0x1422ce1c3: or rax, rdi
    rax = v4536;

    // 0x1422ce1d0: imul rcx, rax
    rcx = t93;

    // 0x1422ce1de: add rdx, rcx
    rdx = t94;

    // 0x1422ce1eb: imul rax, r10
    rax = t95;

    // 0x1422ce1f9: add rcx, rax
    rcx = t96;

    // 0x1422ce1fc: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x1422ce203: imul rdx, qword ptr [rax + 0x48]
    rdx = t97;

    // 0x1422ce20f: imul rcx, qword ptr [rax + 0x100]
    rcx = t98;

    // 0x1422ce21e: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1422ce226: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1422ce231: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1422ce23f: mov rdi, qword ptr [rax + 0xc0]
    rdi = v2390;

    // 0x1422ce246: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1422ce254: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1422ce262: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1422ce27a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2951;

    // 0x1422ce290: mov r14, r8
    r14 = v4333;

    // 0x1422ce29d: mov rcx, r8
    rcx = v4834;

    // 0x1422ce2a3: mov rdx, rcx
    rdx = v4838;

    // 0x1422ce2b6: mov r9, qword ptr [rbp - 0x68]
    r9 = v2934;

    // 0x1422ce2ba: imul rsi, r9
    rsi = v4858;

    // 0x1422ce2ea: mov r11, r14
    r11 = v4825;

    // 0x1422ce2fd: imul rdx, r9
    rdx = v4935;

    // 0x1422ce319: mov rdx, r8
    rdx = v4834;

    // 0x1422ce31c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x1422ce333: mov rsi, rcx
    rsi = v4982;

    // 0x1422ce343: imul rcx, qword ptr [rbp - 8]
    rcx = v5011;

    // 0x1422ce37b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2879;

    // 0x1422ce37f: imul rcx, rsi
    rcx = v5058;

    // 0x1422ce3cb: imul rbx, rsi
    rbx = v5165;

    // 0x1422ce3d4: mov r10, qword ptr [rbp - 0x90]
    r10 = v3381;

    // 0x1422ce3db: mov rcx, r10
    rcx = v5179;

    // 0x1422ce3e1: mov rax, r10
    rax = v5179;

    // 0x1422ce3f2: mov rdi, r8
    rdi = v5206;

    // 0x1422ce400: add rdi, r12
    rdi = v5219;

    // 0x1422ce40a: mov r13, rsi
    r13 = v5231;

    // 0x1422ce411: add r13, rdi
    r13 = v5223;

    // 0x1422ce421: add r15, r15
    r15 = v5254;

    // 0x1422ce42e: add rdx, r13
    rdx = v5269;

    // 0x1422ce431: mov r11, rdx
    r11 = v5271;

    // 0x1422ce434: sub rdx, r15
    rdx = v5271;

    // 0x1422ce45f: mov r15, qword ptr [rbp - 0x28]
    r15 = v2987;

    // 0x1422ce463: imul r14, r15
    r14 = v5118;

    // 0x1422ce48b: mov r10, r8
    r10 = v5380;

    // 0x1422ce4dc: mov rax, r10
    rax = v5536;

    // 0x1422ce4ef: imul rcx, r15
    rcx = v5582;

    // 0x1422ce507: mov rsi, qword ptr [rbp - 8]
    rsi = v2898;

    // 0x1422ce51a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3364;

    // 0x1422ce521: sub rax, rdx
    rax = t99;

    // 0x1422ce524: add rax, 0xa11f1
    rax = t100;

    // 0x1422ce52d: imul rax, rcx
    rax = v5646;

    // 0x1422ce531: mov r15, rcx
    r15 = v5654;

    // 0x1422ce54c: mov r11, qword ptr [rbp - 0x78]
    r11 = v3748;

    // 0x1422ce55d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3460;

    // 0x1422ce561: xor r8, rdi
    r8 = v5701;

    // 0x1422ce568: mov rcx, r8
    rcx = v5712;

    // 0x1422ce56f: mov rsi, r8
    rsi = v5712;

    // 0x1422ce587: add rdx, rax
    rdx = t101;

    // 0x1422ce58a: sub rsi, rdx
    rsi = t102;

    // 0x1422ce597: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3827;

    // 0x1422ce59e: xor r10, rdi
    r10 = v5775;

    // 0x1422ce5a5: mov rcx, r10
    rcx = v5786;

    // 0x1422ce5ac: mov r8, r10
    r8 = v5786;

    // 0x1422ce5c0: add r12, rsi
    r12 = t103;

    // 0x1422ce5d9: add rdx, r12
    rdx = v5759;

    // 0x1422ce5e6: sub r9, rdx
    r9 = t104;

    // 0x1422ce5e9: imul r9, qword ptr [rbp - 0x10]
    r9 = v5868;

    // 0x1422ce5ee: sub r8, rdx
    r8 = t105;

    // 0x1422ce5f1: sub r8, r9
    r8 = t106;

    // 0x1422ce5fe: add r10, r8
    r10 = t107;

    // 0x1422ce606: lea rsi, [r9 + r10]
    rsi = v5876;

    // 0x1422ce614: sub r8, rdx
    r8 = t108;

    // 0x1422ce617: sub r8, rsi
    r8 = t109;

    // 0x1422ce624: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4120;

    // 0x1422ce628: xor rbx, rdi
    rbx = t110;

    // 0x1422ce62b: imul rbx, rdi
    rbx = t111;

    // 0x1422ce62f: mov rcx, rbx
    rcx = v5941;

    // 0x1422ce632: shr rcx, 0x3c
    rcx = t112;

    // 0x1422ce636: mov r13, rbx
    r13 = v5941;

    // 0x1422ce639: shr r13, 0x20
    r13 = t113;

    // 0x1422ce63d: shr r13, cl
    r13 = t114;

    // 0x1422ce640: xor r13, rbx
    r13 = t115;

    // 0x1422ce643: imul r13, rdi
    r13 = t116;

    // 0x1422ce647: xor r13, qword ptr [rbp - 0xd8]
    r13 = t117;

    // 0x1422ce64e: sub r13, rdx
    r13 = t118;

    // 0x1422ce651: sub r13, r9
    r13 = t119;

    // 0x1422ce654: sub r13, r10
    r13 = v5996;

    // 0x1422ce657: imul r8, qword ptr [rbp - 0x20]
    r8 = v5922;

    // 0x1422ce65c: sub r13, r8
    r13 = t120;

    // 0x1422ce669: add rcx, r13
    rcx = t121;

    // 0x1422ce66c: add rax, qword ptr [rbp - 0xa8]
    rax = t122;

    // 0x1422ce673: add rax, r12
    rax = v6034;

    // 0x1422ce676: add rax, rsi
    rax = t123;

    // 0x1422ce679: add rax, r8
    rax = t124;

    // 0x1422ce686: add rdx, rax
    rdx = t125;

    // 0x1422ce689: mov r14, qword ptr [rbp - 0x88]
    r14 = v4433;

    // 0x1422ce690: imul rcx, r14
    rcx = t126;

    // 0x1422ce694: add rdx, rcx
    rdx = t127;

    // 0x1422ce6a5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4752;

    // 0x1422ce6ac: and rax, rdx
    rax = t128;

    // 0x1422ce6af: add rax, rax
    rax = t129;

    // 0x1422ce6bc: add r9, rdx
    r9 = t130;

    // 0x1422ce6bf: mov rsi, r9
    rsi = v6122;

    // 0x1422ce6c2: sub r9, rax
    r9 = t131;

    // 0x1422ce6c5: mov rax, qword ptr [rbp - 0x70]
    rax = v4923;

    // 0x1422ce6d1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4901;

    // 0x1422ce6d8: mov rax, r12
    rax = v6159;

    // 0x1422ce6de: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3046;

    // 0x1422ce6e5: sub rax, rbx
    rax = t132;

    // 0x1422ce6e8: or r11, r15
    r11 = v5660;

    // 0x1422ce6eb: imul rax, r11
    rax = v6172;

    // 0x1422ce6ef: mov r13, r11
    r13 = v6180;

    // 0x1422ce700: mov rdi, rdx
    rdi = v6103;

    // 0x1422ce703: and rdi, rcx
    rdi = t133;

    // 0x1422ce706: and rsi, rcx
    rsi = t134;

    // 0x1422ce709: mov r8, rdx
    r8 = v6103;

    // 0x1422ce70c: shr r8, 0x23
    r8 = t135;

    // 0x1422ce710: mov r10, rdx
    r10 = v6103;

    // 0x1422ce713: mov r11, rdx
    r11 = v6103;

    // 0x1422ce716: shr r10, 0x22
    r10 = t136;

    // 0x1422ce71a: and r10d, 0x1c1548c9
    r10 = t137;

    // 0x1422ce724: adc r8d, 0
    r8 = t138;

    // 0x1422ce728: and r9, rcx
    r9 = t139;

    // 0x1422ce72e: sbb r8d, r10d
    r8 = t140;

    // 0x1422ce731: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5089;

    // 0x1422ce738: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5356;

    // 0x1422ce73c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5604;

    // 0x1422ce744: add r8d, 0xe0aa464
    r8 = t141;

    // 0x1422ce74b: shl r8, 0x23
    r8 = t142;

    // 0x1422ce74f: or r8, r9
    r8 = t143;

    // 0x1422ce752: mov rcx, rbx
    rcx = v6170;

    // 0x1422ce755: add rcx, rax
    rcx = t144;

    // 0x1422ce758: mov rdx, r8
    rdx = v6324;

    // 0x1422ce75b: sub rdx, rcx
    rdx = t145;

    // 0x1422ce75e: mov rsi, rcx
    rsi = v6333;

    // 0x1422ce761: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4574;

    // 0x1422ce765: imul rdx, rdi
    rdx = v6343;

    // 0x1422ce769: add rax, rdx
    rax = t146;

    // 0x1422ce76c: mov rcx, r11
    rcx = v6233;

    // 0x1422ce76f: sub rcx, rsi
    rcx = t147;

    // 0x1422ce772: sub rcx, rdx
    rcx = t148;

    // 0x1422ce775: add rdx, rsi
    rdx = t149;

    // 0x1422ce778: neg rax
    rax = t150;

    // 0x1422ce77b: mov rsi, rax
    rsi = v6393;

    // 0x1422ce783: sub rcx, rsi
    rcx = v6377;

    // 0x1422ce786: sub rax, rsi
    rax = v6393;

    // 0x1422ce789: add rdx, rsi
    rdx = v6385;

    // 0x1422ce78c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6407;

    // 0x1422ce791: sub rax, rcx
    rax = t151;

    // 0x1422ce794: add rdx, rcx
    rdx = t152;

    // 0x1422ce797: imul rax, r14
    rax = t153;

    // 0x1422ce79b: add rdx, rax
    rdx = t154;

    // 0x1422ce79e: mov rax, qword ptr [rbp - 0x18]
    rax = v4726;

    // 0x1422ce7a2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4780;

    // 0x1422ce7a9: sub rax, rcx
    rax = t155;

    // 0x1422ce7ac: imul rax, qword ptr [rbp - 0xa0]
    rax = t156;

    // 0x1422ce7b4: add rax, rcx
    rax = t157;

    // 0x1422ce7bb: mov rax, qword ptr [rbp - 0x50]
    rax = v4810;

    // 0x1422ce7bf: sub rax, r11
    rax = t158;

    // 0x1422ce7c2: imul rax, r13
    rax = v6500;

    // 0x1422ce7c6: sub r8, r11
    r8 = t159;

    // 0x1422ce7c9: sub r8, rax
    r8 = t160;

    // 0x1422ce7cc: imul r8, rdi
    r8 = v6520;

    // 0x1422ce7d0: add r8, rax
    r8 = t161;

    // 0x1422ce7d3: add r11, r8
    r11 = t162;

    // 0x1422ce7d6: neg r8
    r8 = t163;

    // 0x1422ce7d9: imul r8, qword ptr [rbp - 0x38]
    r8 = t164;

    // 0x1422ce7de: add r8, r11
    r8 = t165;

    // 0x1422ce7e1: mov r11, r12
    r11 = v6159;

    // 0x1422ce7e7: mov r15, qword ptr [rbp - 0x80]
    r15 = v4120;

    // 0x1422ce7eb: or eax, r15d
    rax = t166;

    // 0x1422ce7ee: lea r10d, [r12 + r15]
    r10 = t167;

    // 0x1422ce7f2: mov ecx, r10d
    rcx = t167;

    // 0x1422ce7fe: mov esi, r15d
    rsi = t168;

    // 0x1422ce801: and esi, r12d
    rsi = t169;

    // 0x1422ce804: and ecx, r12d
    rcx = t170;

    // 0x1422ce80a: mov rax, r15
    rax = v6572;

    // 0x1422ce80d: shr rax, 0x1d
    rax = t171;

    // 0x1422ce811: mov r13d, eax
    r13 = t172;

    // 0x1422ce814: and r13d, r12d
    r13 = t173;

    // 0x1422ce817: mov r9, r11
    r9 = v6568;

    // 0x1422ce81e: lea edi, [r9 + rax]
    rdi = t174;

    // 0x1422ce822: or eax, r9d
    rax = t175;

    // 0x1422ce832: seta r14b
    r14 = t176;

    // 0x1422ce836: add edi, ebx
    rdi = t174;

    // 0x1422ce838: mov ecx, edi
    rcx = t174;

    // 0x1422ce83a: and ecx, r12d
    rcx = t177;

    // 0x1422ce83f: sub edi, r14d
    rdi = t178;

    // 0x1422ce842: and r12d, edi
    r12 = t179;

    // 0x1422ce845: shl rdi, 0x1d
    rdi = t180;

    // 0x1422ce849: or r10, rdi
    r10 = v6740;

    // 0x1422ce850: shr r15, 0x3a
    r15 = t181;

    // 0x1422ce857: or dil, r15b
    rdi = t182;

    // 0x1422ce85d: seta r13b
    r13 = t183;

    // 0x1422ce878: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1422ce87f: mov rcx, qword ptr [rbp - 8]
    rcx = v6082;

    // 0x1422ce88c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6479;

    // 0x1422ce895: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4696;

    // 0x1422ce8a9: seta cl
    rcx = t184;

    // 0x1422ce8ac: add eax, r14d
    rax = t185;

    // 0x1422ce8af: neg eax
    rax = t186;

    // 0x1422ce8b6: sete al
    rax = t187;

    // 0x1422ce8b9: add r11b, r15b
    r11 = t182;

    // 0x1422ce8bc: add r11b, bl
    r11 = t182;

    // 0x1422ce8bf: and r14b, al
    r14 = t188;

    // 0x1422ce8c2: or r14b, cl
    r14 = t189;

    // 0x1422ce8c5: add r14b, dil
    r14 = t190;

    // 0x1422ce8c8: sub r11b, r14b
    r11 = t191;

    // 0x1422ce8d5: and rax, r10
    rax = t192;

    // 0x1422ce8d8: movzx ecx, r11b
    rcx = t193;

    // 0x1422ce8dc: shl rcx, 0x3a
    rcx = t194;

    // 0x1422ce8e0: or rax, rcx
    rax = t195;

    // 0x1422ce8e3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4767;

    // 0x1422ce8ea: sub rcx, rax
    rcx = t196;

    // 0x1422ce8ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4596;

    // 0x1422ce8f4: imul rcx, r15
    rcx = t197;

    // 0x1422ce8f8: add rcx, rax
    rcx = t198;

    // 0x1422ce903: mov r13, qword ptr [rbp - 0x118]
    r13 = v4793;

    // 0x1422ce90a: mov r10, qword ptr [rbp - 0x68]
    r10 = v4965;

    // 0x1422ce90e: sub r10, r13
    r10 = t199;

    // 0x1422ce911: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6180;

    // 0x1422ce915: imul r10, rcx
    r10 = v7030;

    // 0x1422ce919: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3381;

    // 0x1422ce94a: mov r11, qword ptr [rbp - 0x70]
    r11 = v4923;

    // 0x1422ce95e: mov rcx, rdx
    rcx = v7058;

    // 0x1422ce961: sub rcx, rdi
    rcx = v7083;

    // 0x1422ce964: add rsi, rcx
    rsi = v7075;

    // 0x1422ce967: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4574;

    // 0x1422ce96b: imul rsi, rbx
    rsi = v7093;

    // 0x1422ce980: add rcx, rdx
    rcx = v7113;

    // 0x1422ce983: mov r14, qword ptr [rbp - 0x40]
    r14 = v4102;

    // 0x1422ce98b: sub rdx, rcx
    rdx = v7113;

    // 0x1422ce98e: mov r9, rcx
    r9 = v7131;

    // 0x1422ce991: mov rcx, rdx
    rcx = v7135;

    // 0x1422ce994: sub rcx, rdi
    rcx = v7145;

    // 0x1422ce99b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7155;

    // 0x1422ce9a3: imul rdx, qword ptr [rbp - 0x88]
    rdx = t200;

    // 0x1422ce9ab: add r8, rdi
    r8 = v7044;

    // 0x1422ce9ae: add r8, rsi
    r8 = v7103;

    // 0x1422ce9b1: mov rsi, r8
    rsi = v7187;

    // 0x1422ce9b4: add rsi, r9
    rsi = v7195;

    // 0x1422ce9ba: add rsi, rdx
    rsi = t201;

    // 0x1422ce9c5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4711;

    // 0x1422ce9d4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4120;

    // 0x1422ce9d8: sub rcx, rax
    rcx = t202;

    // 0x1422ce9db: imul rcx, r15
    rcx = t203;

    // 0x1422ce9df: add rcx, rax
    rcx = t204;

    // 0x1422ce9ea: mov rax, qword ptr [rbp - 0x128]
    rax = v4739;

    // 0x1422ce9f1: mov rcx, r13
    rcx = v7026;

    // 0x1422ce9f4: sub rax, r13
    rax = t205;

    // 0x1422ce9f7: sub rax, r10
    rax = t206;

    // 0x1422ce9fa: imul rax, rbx
    rax = v7290;

    // 0x1422ce9fe: add rax, r10
    rax = t207;

    // 0x1422cea01: add rcx, rax
    rcx = t208;

    // 0x1422cea04: neg rax
    rax = t209;

    // 0x1422cea07: imul rax, qword ptr [rbp - 0x38]
    rax = t210;

    // 0x1422cea0c: add rax, rcx
    rax = t211;

    // 0x1422cea43: mov r8, qword ptr [rbp - 0x30]
    r8 = v4765;

    // 0x1422cea4a: add rax, qword ptr [rbp - 0xa8]
    rax = t212;

    // 0x1422cea59: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5654;

    // 0x1422cea60: mov rax, r9
    rax = v7410;

    // 0x1422cea6d: imul r9, rcx
    r9 = v7414;

    // 0x1422cea84: sub r9, rdx
    r9 = v7416;

    // 0x1422cea94: imul rsi, rbx
    rsi = v7438;

    // 0x1422ceaa2: imul rax, rdi
    rax = v7450;

    // 0x1422ceab0: sub r9, rdi
    r9 = v7456;

    // 0x1422ceab6: imul r9, qword ptr [rbp - 0x130]
    r9 = t213;

    // 0x1422ceac1: add rax, rdx
    rax = v7496;

    // 0x1422ceac7: add rax, rdi
    rax = v7512;

    // 0x1422ceaca: add rax, r9
    rax = t214;

    // 0x1422cead7: add rcx, rax
    rcx = t215;

    // 0x1422ceada: add rcx, qword ptr [rbp - 8]
    rcx = t216;

    // 0x1422ceae5: pop rbp
    rbp = v2057;

    // 0x1404920b4: mov rsp, r12
    rsp = v6826;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6455;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6852;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6865;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6560;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7007;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7213;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7232;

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
    rdi = v7259;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404920c4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x14042e739: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f16f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f1707: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422cdbbb: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422cdbd3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1422cdc10: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x35d98c01e9460525;

    // 0x1422cdc23: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x35d98c01e9460526;

    // 0x1422cdc39: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6936eac4b46f7ef0;

    // 0x1422cdc40: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2898;

    // 0x1422cdc4e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6936eac4b46f7eef;

    // 0x1422cdc5c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2934;

    // 0x1422cdc67: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2951;

    // 0x1422cdc77: cmp r13, rax
    *(bytes<0>*)<sym> = 0x424f23618b5af18;

    // 0x1422cdc7d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x1422cdd38: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t301;
    *(uint8_t*)0x7fff001fecfe = t302;
    *(uint8_t*)0x7fff001fecfd = t303;
    *(uint8_t*)0x7fff001fecfc = t304;
    *(uint8_t*)0x7fff001fecfb = t305;
    *(uint8_t*)0x7fff001fecfa = t306;
    *(uint8_t*)0x7fff001fecf9 = t307;
    *(uint64_t*)0x7fff001fecf8 = v3046;

    // 0x1422cddb0: cmp r9, rax
    *(bytes<0>*)<sym> = t308;

    // 0x1422cddbb: and eax, esi
    *(bytes<0>*)<sym> = t309;

    // 0x1422cddc4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t310;
    *(uint8_t*)0x7fff001fed3e = t311;
    *(uint8_t*)0x7fff001fed3d = t312;
    *(uint8_t*)0x7fff001fed3c = t313;
    *(uint8_t*)0x7fff001fed3b = t314;
    *(uint8_t*)0x7fff001fed3a = t315;
    *(uint8_t*)0x7fff001fed39 = t316;
    *(uint64_t*)0x7fff001fed38 = v3364;

    // 0x1422cdde4: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3381;

    // 0x1422cde56: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3460;

    // 0x1422cde82: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3573;

    // 0x1422cde8d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x72;
    *(uint8_t*)0x7fff001fed36 = 0x4a;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0x5a;
    *(uint8_t*)0x7fff001fed33 = 0x87;
    *(uint8_t*)0x7fff001fed32 = 0xb4;
    *(uint8_t*)0x7fff001fed31 = 0x4f;
    *(uint64_t*)0x7fff001fed30 = v3509;

    // 0x1422cded3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1422cdee1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v3695;

    // 0x1422cdefa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x1422cdf01: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x1422cdf84: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3827;

    // 0x1422cdfba: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xbd;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0xc6;
    *(uint8_t*)0x7fff001fed44 = 0x5d;
    *(uint8_t*)0x7fff001fed43 = 0x5c;
    *(uint8_t*)0x7fff001fed42 = 0x36;
    *(uint8_t*)0x7fff001fed41 = 0x38;
    *(uint64_t*)0x7fff001fed40 = v3876;

    // 0x1422cdfd4: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2879;

    // 0x1422ce031: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4102;

    // 0x1422ce0a4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t324;
    *(uint8_t*)0x7fff001fedb6 = t325;
    *(uint8_t*)0x7fff001fedb5 = t326;
    *(uint8_t*)0x7fff001fedb4 = t327;
    *(uint8_t*)0x7fff001fedb3 = t328;
    *(uint8_t*)0x7fff001fedb2 = t329;
    *(uint8_t*)0x7fff001fedb1 = t330;
    *(uint64_t*)0x7fff001fedb0 = v4120;

    // 0x1422ce0d7: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v4209;

    // 0x1422ce135: cmp r13, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x1422ce142: movzx ecx, bl
    *(bytes<0>*)<sym> = t339;
    *(bytes<0>*)<sym> = t340;

    // 0x1422ce145: and r10d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1422ce148: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v4433;

    // 0x1422ce153: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0x3d;
    *(uint8_t*)0x7fff001fed7a = 0xdd;
    *(uint8_t*)0x7fff001fed79 = 0xbf;
    *(uint64_t*)0x7fff001fed78 = v4451;

    // 0x1422ce179: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4521;

    // 0x1422ce186: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t349;
    *(uint8_t*)0x7fff001fed06 = t350;
    *(uint8_t*)0x7fff001fed05 = t351;
    *(uint8_t*)0x7fff001fed04 = t352;
    *(uint8_t*)0x7fff001fed03 = t353;
    *(uint8_t*)0x7fff001fed02 = t354;
    *(uint8_t*)0x7fff001fed01 = t355;
    *(uint64_t*)0x7fff001fed00 = v4536;

    // 0x1422ce191: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t356;
    *(uint8_t*)0x7fff001fedfe = t357;
    *(uint8_t*)0x7fff001fedfd = t358;
    *(uint8_t*)0x7fff001fedfc = t359;
    *(uint8_t*)0x7fff001fedfb = t360;
    *(uint8_t*)0x7fff001fedfa = t361;
    *(uint8_t*)0x7fff001fedf9 = t362;
    *(uint64_t*)0x7fff001fedf8 = v4556;

    // 0x1422ce199: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4574;

    // 0x1422ce1a7: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v4596;

    // 0x1422ce208: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v4696;

    // 0x1422ce217: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t377;
    *(uint8_t*)0x7fff001fed16 = t378;
    *(uint8_t*)0x7fff001fed15 = t379;
    *(uint8_t*)0x7fff001fed14 = t380;
    *(uint8_t*)0x7fff001fed13 = t381;
    *(uint8_t*)0x7fff001fed12 = t382;
    *(uint8_t*)0x7fff001fed11 = t383;
    *(uint64_t*)0x7fff001fed10 = v4711;

    // 0x1422ce222: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t384;
    *(uint8_t*)0x7fff001fee1e = t385;
    *(uint8_t*)0x7fff001fee1d = t386;
    *(uint8_t*)0x7fff001fee1c = t387;
    *(uint8_t*)0x7fff001fee1b = t388;
    *(uint8_t*)0x7fff001fee1a = t389;
    *(uint8_t*)0x7fff001fee19 = t390;
    *(uint64_t*)0x7fff001fee18 = v4726;

    // 0x1422ce22a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t391;
    *(uint8_t*)0x7fff001fed0e = t392;
    *(uint8_t*)0x7fff001fed0d = t393;
    *(uint8_t*)0x7fff001fed0c = t394;
    *(uint8_t*)0x7fff001fed0b = t395;
    *(uint8_t*)0x7fff001fed0a = t396;
    *(uint8_t*)0x7fff001fed09 = t397;
    *(uint64_t*)0x7fff001fed08 = v4739;

    // 0x1422ce238: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t398;
    *(uint8_t*)0x7fff001fed66 = t399;
    *(uint8_t*)0x7fff001fed65 = t400;
    *(uint8_t*)0x7fff001fed64 = t401;
    *(uint8_t*)0x7fff001fed63 = t402;
    *(uint8_t*)0x7fff001fed62 = t403;
    *(uint8_t*)0x7fff001fed61 = t404;
    *(uint64_t*)0x7fff001fed60 = v4752;

    // 0x1422ce24d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t405;
    *(uint8_t*)0x7fff001fed26 = t406;
    *(uint8_t*)0x7fff001fed25 = t407;
    *(uint8_t*)0x7fff001fed24 = t408;
    *(uint8_t*)0x7fff001fed23 = t409;
    *(uint8_t*)0x7fff001fed22 = t410;
    *(uint8_t*)0x7fff001fed21 = t411;
    *(uint64_t*)0x7fff001fed20 = v4767;

    // 0x1422ce25b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t412;
    *(uint8_t*)0x7fff001fed56 = t413;
    *(uint8_t*)0x7fff001fed55 = t414;
    *(uint8_t*)0x7fff001fed54 = t415;
    *(uint8_t*)0x7fff001fed53 = t416;
    *(uint8_t*)0x7fff001fed52 = t417;
    *(uint8_t*)0x7fff001fed51 = t418;
    *(uint64_t*)0x7fff001fed50 = v4780;

    // 0x1422ce269: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t419;
    *(uint8_t*)0x7fff001fed1e = t420;
    *(uint8_t*)0x7fff001fed1d = t421;
    *(uint8_t*)0x7fff001fed1c = t422;
    *(uint8_t*)0x7fff001fed1b = t423;
    *(uint8_t*)0x7fff001fed1a = t424;
    *(uint8_t*)0x7fff001fed19 = t425;
    *(uint64_t*)0x7fff001fed18 = v4793;

    // 0x1422ce282: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4810;

    // 0x1422ce2c1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v4765;

    // 0x1422ce2d6: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4901;

    // 0x1422ce315: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4965;

    // 0x1422ce386: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf5;
    *(uint8_t*)0x7fff001fed76 = 0x49;
    *(uint8_t*)0x7fff001fed75 = 0xcd;
    *(uint8_t*)0x7fff001fed74 = 0xb2;
    *(uint8_t*)0x7fff001fed73 = 0x65;
    *(uint8_t*)0x7fff001fed72 = 0x18;
    *(uint8_t*)0x7fff001fed71 = 0x2f;
    *(uint64_t*)0x7fff001fed70 = v5089;

    // 0x1422ce3a7: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xc3;
    *(uint8_t*)0x7fff001fedc6 = 0x25;
    *(uint8_t*)0x7fff001fedc5 = 0x51;
    *(uint8_t*)0x7fff001fedc4 = 0x67;
    *(uint8_t*)0x7fff001fedc3 = 0x2;
    *(uint8_t*)0x7fff001fedc2 = 0xac;
    *(uint8_t*)0x7fff001fedc1 = 0xab;
    *(uint64_t*)0x7fff001fedc0 = v4923;

    // 0x1422ce467: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xa;
    *(uint8_t*)0x7fff001fedee = 0xb6;
    *(uint8_t*)0x7fff001feded = 0xb2;
    *(uint8_t*)0x7fff001fedec = 0x4c;
    *(uint8_t*)0x7fff001fedeb = 0x9b;
    *(uint8_t*)0x7fff001fedea = 0x7;
    *(uint8_t*)0x7fff001fede9 = 0xc0;
    *(uint64_t*)0x7fff001fede8 = v5356;

    // 0x1422ce494: cmp r12, rdi
    *(bytes<0>*)<sym> = v5219;

    // 0x1422ce49a: cmp r8, rdi
    *(bytes<0>*)<sym> = v5380;

    // 0x1422ce4b4: cmp r11, r13
    *(bytes<0>*)<sym> = v5396;

    // 0x1422ce4bd: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce4d1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0x73;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v5536;

    // 0x1422ce503: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xb4;
    *(uint8_t*)0x7fff001fee0e = 0x73;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0x7a;
    *(uint8_t*)0x7fff001fee0b = 0xc7;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v5604;

    // 0x1422ce534: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5654;

    // 0x1422ce53b: cmp qword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = v4451;

    // 0x1422ce5d5: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5694;

    // 0x1422ce697: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v6082;

    // 0x1422ce6f2: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6180;

    // 0x1422ce71a: and r10d, 0x1c1548c9
    *(bytes<0>*)<sym> = t433;

    // 0x1422ce721: cmp rsi, rdi
    *(bytes<0>*)<sym> = t434;

    // 0x1422ce724: adc r8d, 0
    *(bytes<0>*)<sym> = t435;

    // 0x1422ce72b: cmp rsi, r9
    *(bytes<0>*)<sym> = t436;

    // 0x1422ce72e: sbb r8d, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x1422ce740: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6295;

    // 0x1422ce744: add r8d, 0xe0aa464
    *(bytes<0>*)<sym> = t438;

    // 0x1422ce7b7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t439;
    *(uint8_t*)0x7fff001fee1e = t440;
    *(uint8_t*)0x7fff001fee1d = t441;
    *(uint8_t*)0x7fff001fee1c = t442;
    *(uint8_t*)0x7fff001fee1b = t443;
    *(uint8_t*)0x7fff001fee1a = t444;
    *(uint8_t*)0x7fff001fee19 = t445;
    *(uint64_t*)0x7fff001fee18 = v6479;

    // 0x1422ce7eb: or eax, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1422ce7ee: lea r10d, [r12 + r15]
    *(bytes<0>*)<sym> = t446;

    // 0x1422ce7fe: mov esi, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1422ce801: and esi, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x1422ce804: and ecx, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x1422ce811: mov r13d, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1422ce814: and r13d, r12d
    *(bytes<0>*)<sym> = t450;

    // 0x1422ce81e: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t449;

    // 0x1422ce822: or eax, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x1422ce827: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce82f: cmp r10d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x1422ce83a: and ecx, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x1422ce83f: sub edi, r14d
    *(bytes<0>*)<sym> = t453;

    // 0x1422ce842: and r12d, edi
    *(bytes<0>*)<sym> = t454;

    // 0x1422ce85a: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce864: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ce875: cmp r12d, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1422ce883: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t456;
    *(uint8_t*)0x7fff001fee46 = t457;
    *(uint8_t*)0x7fff001fee45 = t458;
    *(uint8_t*)0x7fff001fee44 = t459;
    *(uint8_t*)0x7fff001fee43 = t460;
    *(uint8_t*)0x7fff001fee42 = t461;
    *(uint8_t*)0x7fff001fee41 = t462;
    *(uint64_t*)0x7fff001fee40 = v6828;

    // 0x1422ce887: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v6455;

    // 0x1422ce890: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
    *(uint64_t*)0x7fff001fee70 = v6852;

    // 0x1422ce89c: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t477;
    *(uint8_t*)0x7fff001fee8e = t478;
    *(uint8_t*)0x7fff001fee8d = t479;
    *(uint8_t*)0x7fff001fee8c = t480;
    *(uint8_t*)0x7fff001fee8b = t481;
    *(uint8_t*)0x7fff001fee8a = t482;
    *(uint8_t*)0x7fff001fee89 = t483;
    *(uint64_t*)0x7fff001fee88 = v6865;

    // 0x1422ce8a1: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
    *(uint64_t*)0x7fff001feec8 = v6560;

    // 0x1422ce8ac: add eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1422ce8af: neg eax
    *(bytes<0>*)<sym> = t492;

    // 0x1422ce8b1: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t493;

    // 0x1422ce8d8: movzx ecx, r11b
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1422ce8fb: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v7007;

    // 0x1422ce9bd: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v7213;

    // 0x1422ce9cc: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
    *(uint64_t*)0x7fff001fef40 = v7232;

    // 0x1422ce9e2: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v7259;

    // 0x1422cea0f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v7330;

    // 0x1422cea31: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0x52;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0xcf;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v7360;

    // 0x1422cea51: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v7391;

    // 0x1404920b7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x1404920bc;

    // 0x1404920c4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x1404920c8;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
```
