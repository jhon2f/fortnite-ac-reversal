# Devirtualized pseudocode — chain driver_140462240

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462240` |
| seed | `0x6e3321543f510c4e` |
| insns_emulated | `3695` |
| expected_insns | `996` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 979 |
| raw mem_writes | 6317 |
| stmts after lifting | 2180 |
| constant-only writes before fold | 1220 |
| constant-only writes after fold  | 1220 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 640 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a64
```

## CSE common sub-expressions

```
    t1 = (v3012 ^ v3010)
    t2 = (v3014 * v3010)
    t3 = (v3025 >> 0x3c)
    t4 = (v3034 >> 0x20)
    t5 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
    t6 = (v3043 ^ v3021)
    t7 = (v3050 * v3010)
    t8 = (v3065 ^ v3063)
    t9 = (v3067 * v3063)
   t10 = (v3078 >> 0x3c)
   t11 = (v3087 >> 0x20)
   t12 = (v3089 >> (zext<64>(extract<7:0>(v3080)) & 0x3f))
   t13 = (v3096 ^ v3074)
   t14 = (v3103 * v3063)
   t15 = (v3110 ^ v3061)
   t16 = (v3123 ^ v3114)
   t17 = (v3134 ^ v3132)
   t18 = (v3136 * v3132)
   t19 = (v3147 >> 0x3c)
   t20 = (v3156 >> 0x20)
   t21 = (v3158 >> (zext<64>(extract<7:0>(v3149)) & 0x3f))
   t22 = (v3165 ^ v3143)
   t23 = (v3172 * v3132)
   t24 = (v3179 ^ v3121)
   t25 = (v3205 ^ v3203)
   t26 = (v3207 * v3203)
   t27 = (v3218 >> 0x3c)
   t28 = (v3227 >> 0x20)
   t29 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
   t30 = (v3243 ^ v3183)
   t31 = (v3245 | v3125)
   t32 = (v3236 ^ v3214)
   t33 = (v3259 * v3203)
   t34 = (v3266 ^ v3190)
   t35 = (v3277 ^ v3270)
   t36 = (v3279 | v3252)
   t37 = concat(0x0, ((v3307 == 1) ? 0x1 : 0x0))
   t38 = (v3315 ^ v3313)
   t39 = (v3317 * v3313)
   t40 = (v3328 >> 0x3c)
   t41 = (v3337 >> 0x20)
   t42 = (v3339 >> (zext<64>(extract<7:0>(v3330)) & 0x3f))
   t43 = (v3346 ^ v3324)
   t44 = (v3353 * v3313)
   t45 = (v3366 ^ v3364)
   t46 = (v3368 * v3364)
   t47 = (v3379 >> 0x3c)
   t48 = (v3388 >> 0x20)
   t49 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t50 = (v3397 ^ v3375)
   t51 = (v3404 * v3364)
   t52 = (v3411 ^ v3360)
   t53 = (v3422 ^ v3415)
   t54 = (v3433 ^ v3431)
   t55 = (v3446 * v3431)
   t56 = (v3457 >> 0x3c)
   t57 = (v3466 >> 0x20)
   t58 = (v3468 >> (zext<64>(extract<7:0>(v3459)) & 0x3f))
   t59 = (v3475 ^ v3453)
   t60 = (v3482 * v3431)
   t61 = (v3489 ^ v3360)
   t62 = (v2792 ^ v3511)
   t63 = (v3513 * v3511)
   t64 = (v3524 >> 0x3c)
   t65 = (v3533 >> 0x20)
   t66 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
   t67 = (v3549 ^ v3493)
   t68 = (v3551 | v3424)
   t69 = (v3542 ^ v3520)
   t70 = (v3565 * v3511)
   t71 = (v3572 ^ v3360)
   t72 = (v3583 ^ v3576)
   t73 = (v3585 | v3558)
   t74 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
   t75 = (v3995 & v4006)
   t76 = (v4006 >> 0x22)
   t77 = zext<?>(v4085)
   t78 = (v4098 >> 0x1b)
   t79 = zext<?>(v4169)
   t80 = zext<?>(v4177)
   t81 = (v4185 >> 0x1c)
   t82 = zext<?>(v4212)
   t83 = concat(0x0, (((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4255)
   t85 = zext<?>(v4266)
   t86 = zext<?>(v4290)
   t87 = (v4282 << 0x1c)
   t88 = (v4178 | v4298)
   t89 = (v4066 >> 0x38)
   t90 = concat(0x0, (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4380)
   t92 = concat(extract<63:8>(v4381), ((v4394 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v4267), 0x0)
   t96 = concat(extract<63:8>(v4473), (extract<7:0>(v4473) + (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))))
   t97 = (v4489 & v4305)
   t98 = zext<?>(v4507)
   t99 = (v4508 << 0x38)
  t100 = (v4491 | v4510)
  t101 = (v4524 + v4659)
  t102 = (v5982 ^ v5980)
  t103 = (v5984 * v5980)
  t104 = (v5995 >> 0x3c)
  t105 = (v6004 >> 0x20)
  t106 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
  t107 = (v6013 ^ v5991)
  t108 = (v6029 ^ v6027)
  t109 = (v6031 * v6027)
  t110 = (v6042 >> 0x3c)
  t111 = (v6051 >> 0x20)
  t112 = (v6053 >> (zext<64>(extract<7:0>(v6044)) & 0x3f))
  t113 = (v6020 * v5980)
  t114 = (v6060 ^ v6038)
  t115 = (v6071 * v6027)
  t116 = (v6078 ^ v6067)
  t117 = (v6091 ^ v6089)
  t118 = (v6093 * v6089)
  t119 = (v6104 >> 0x3c)
  t120 = (v6113 >> 0x20)
  t121 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
  t122 = (v6129 ^ v6082)
  t123 = (v6122 ^ v6100)
  t124 = (v6138 * v6089)
  t125 = (v6145 ^ v6067)
  t126 = (v6156 ^ v6149)
  t127 = (v6158 | v6131)
  t128 = concat(extract<63:8>(v6211), ((v6216 == 1) ? 0x1 : 0x0))
  t129 = (v6222 ^ v6220)
  t130 = (v6224 * v6220)
  t131 = (v6235 >> 0x3c)
  t132 = (v6244 >> 0x20)
  t133 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
  t134 = concat(extract<63:8>(v6211), 0x0)
  t135 = (v6253 ^ v6231)
  t136 = (v6267 * v6220)
  t137 = (v6274 ^ v6067)
  t138 = concat(0x0, ((v6293 == 1) ? 0x1 : 0x0))
  t139 = (v5206 - v5249)
  t140 = (v5249 ^ v6399)
  t141 = (v6401 * v6399)
  t142 = (v6412 >> 0x3c)
  t143 = (v6421 >> 0x20)
  t144 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t145 = (v6430 ^ v6408)
  t146 = (v6437 * v6399)
  t147 = (v6444 ^ v6067)
  t148 = (v6484 + v6476)
  t149 = (v6498 ^ v6494)
  t150 = (v6500 * v6494)
  t151 = (v6511 >> 0x3c)
  t152 = (v6520 >> 0x20)
  t153 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t154 = (v6529 ^ v6507)
  t155 = (v6548 * v6494)
  t156 = (v6555 ^ v3121)
  t157 = (v6611 ^ v6609)
  t158 = (v6613 * v6609)
  t159 = (v6624 >> 0x3c)
  t160 = (v6633 >> 0x20)
  t161 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t162 = (v6649 + v6601)
  t163 = (v6642 ^ v6620)
  t164 = (v6659 * v6609)
  t165 = (v6666 ^ v3360)
  t166 = (v6739 + v6731)
  t167 = (v6972 & v6982)
  t168 = (v6961 >> 0x29)
  t169 = zext<?>(v7016)
  t170 = zext<?>(v7032)
  t171 = zext<?>(v7056)
  t172 = (v7057 << 0x29)
  t173 = (v7079 - v7072)
  t174 = -(v7151)
  t175 = (v7161 + v7151)
  t176 = -(v7165)
  t177 = (v7219 - v7195)
  t178 = (v7221 - v7195)
  t179 = (v7481 - v7479)
  t180 = (v7491 + v7483)
  t181 = (v6559 - v7505)
  t182 = (v7543 + v7535)
  t183 = (v6670 - v7505)
  t184 = (v7581 + v7573)
  t185 = (v8028 * v8026)
  t186 = (v8034 >> 0x20)
  t187 = (v8043 >> 0x3c)
  t188 = (v8036 >> (zext<64>(extract<7:0>(v8045)) & 0x3f))
  t189 = (v8052 ^ v8030)
  t190 = (v8061 * v8026)
  t191 = (v8068 ^ v8022)
  t192 = (v8093 * v8072)
  t193 = -(v8095)
  t194 = (v8111 * v8072)
  t195 = (v8117 ^ v8022)
  t196 = (v8119 ^ v8113)
  t197 = (v8133 * v8072)
  t198 = (v8139 - v8135)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v3121)
  t284 = extract<55:48>(v3121)
  t285 = extract<47:40>(v3121)
  t286 = extract<39:32>(v3121)
  t287 = extract<31:24>(v3121)
  t288 = extract<23:16>(v3121)
  t289 = extract<15:8>(v3121)
  t290 = extract<63:56>(v2792)
  t291 = extract<55:48>(v2792)
  t292 = extract<47:40>(v2792)
  t293 = extract<39:32>(v2792)
  t294 = extract<31:24>(v2792)
  t295 = extract<23:16>(v2792)
  t296 = extract<15:8>(v2792)
  t297 = extract<63:56>(v3360)
  t298 = extract<55:48>(v3360)
  t299 = extract<47:40>(v3360)
  t300 = extract<39:32>(v3360)
  t301 = extract<31:24>(v3360)
  t302 = extract<23:16>(v3360)
  t303 = extract<15:8>(v3360)
  t304 = extract<31:0>(v4066)
  t305 = extract<63:56>(v4123)
  t306 = extract<55:48>(v4123)
  t307 = extract<47:40>(v4123)
  t308 = extract<39:32>(v4123)
  t309 = extract<31:24>(v4123)
  t310 = extract<23:16>(v4123)
  t311 = extract<15:8>(v4123)
  t312 = (v4085 & 0xfffffff)
  t313 = extract<31:0>(v4187)
  t314 = -(v4169)
  t315 = (v4212 + extract<31:0>(v4236))
  t316 = (v4255 & 0xfffffff)
  t317 = (0xfffffff & v4255)
  t318 = -(v4266)
  t319 = (extract<31:0>(v4187) + extract<31:0>(v4236))
  t320 = (v4380 & 0xfffffff)
  t321 = (extract<7:0>(v4473) + (((((~(v4230) & ~(v4234)) == 1) ? 0x1 : 0x0) & ((v4394 == 1) ? 0x1 : 0x0)) | (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0)))
  t322 = zext<?>(v4506)
  t323 = extract<63:56>(v4517)
  t324 = extract<55:48>(v4517)
  t325 = extract<47:40>(v4517)
  t326 = extract<39:32>(v4517)
  t327 = extract<31:24>(v4517)
  t328 = extract<23:16>(v4517)
  t329 = extract<15:8>(v4517)
  t330 = extract<63:56>(v5193)
  t331 = extract<55:48>(v5193)
  t332 = extract<47:40>(v5193)
  t333 = extract<39:32>(v5193)
  t334 = extract<31:24>(v5193)
  t335 = extract<23:16>(v5193)
  t336 = extract<15:8>(v5193)
  t337 = extract<63:56>(v5210)
  t338 = extract<55:48>(v5210)
  t339 = extract<47:40>(v5210)
  t340 = extract<39:32>(v5210)
  t341 = extract<31:24>(v5210)
  t342 = extract<23:16>(v5210)
  t343 = extract<15:8>(v5210)
  t344 = extract<63:56>(v5223)
  t345 = extract<55:48>(v5223)
  t346 = extract<47:40>(v5223)
  t347 = extract<39:32>(v5223)
  t348 = extract<31:24>(v5223)
  t349 = extract<23:16>(v5223)
  t350 = extract<15:8>(v5223)
  t351 = extract<63:56>(v5236)
  t352 = extract<55:48>(v5236)
  t353 = extract<47:40>(v5236)
  t354 = extract<39:32>(v5236)
  t355 = extract<31:24>(v5236)
  t356 = extract<23:16>(v5236)
  t357 = extract<15:8>(v5236)
  t358 = extract<63:56>(v5251)
  t359 = extract<55:48>(v5251)
  t360 = extract<47:40>(v5251)
  t361 = extract<39:32>(v5251)
  t362 = extract<31:24>(v5251)
  t363 = extract<23:16>(v5251)
  t364 = extract<15:8>(v5251)
  t365 = (v6278 - v6285)
  t366 = extract<63:56>(v6380)
  t367 = extract<55:48>(v6380)
  t368 = extract<47:40>(v6380)
  t369 = extract<39:32>(v6380)
  t370 = extract<31:24>(v6380)
  t371 = extract<23:16>(v6380)
  t372 = extract<15:8>(v6380)
  t373 = extract<63:56>(v6448)
  t374 = extract<55:48>(v6448)
  t375 = extract<47:40>(v6448)
  t376 = extract<39:32>(v6448)
  t377 = extract<31:24>(v6448)
  t378 = extract<23:16>(v6448)
  t379 = extract<15:8>(v6448)
  t380 = extract<63:56>(v6944)
  t381 = extract<55:48>(v6944)
  t382 = extract<47:40>(v6944)
  t383 = extract<39:32>(v6944)
  t384 = extract<31:24>(v6944)
  t385 = extract<23:16>(v6944)
  t386 = extract<15:8>(v6944)
  t387 = extract<31:0>(v7000)
  t388 = (extract<31:0>(v7000) + zext<?>(v7026))
  t389 = (v7032 - (v7016 + zext<?>(v7050)))
  t390 = extract<63:56>(v7093)
  t391 = extract<55:48>(v7093)
  t392 = extract<47:40>(v7093)
  t393 = extract<39:32>(v7093)
  t394 = extract<31:24>(v7093)
  t395 = extract<23:16>(v7093)
  t396 = extract<15:8>(v7093)
  t397 = extract<63:56>(v7291)
  t398 = extract<55:48>(v7291)
  t399 = extract<47:40>(v7291)
  t400 = extract<39:32>(v7291)
  t401 = extract<31:24>(v7291)
  t402 = extract<23:16>(v7291)
  t403 = extract<15:8>(v7291)
  t404 = extract<63:56>(v7326)
  t405 = extract<55:48>(v7326)
  t406 = extract<47:40>(v7326)
  t407 = extract<39:32>(v7326)
  t408 = extract<31:24>(v7326)
  t409 = extract<23:16>(v7326)
  t410 = extract<15:8>(v7326)
  t411 = extract<63:56>(v7341)
  t412 = extract<55:48>(v7341)
  t413 = extract<47:40>(v7341)
  t414 = extract<39:32>(v7341)
  t415 = extract<31:24>(v7341)
  t416 = extract<23:16>(v7341)
  t417 = extract<15:8>(v7341)
  t418 = extract<63:56>(v7900)
  t419 = extract<55:48>(v7900)
  t420 = extract<47:40>(v7900)
  t421 = extract<39:32>(v7900)
  t422 = extract<31:24>(v7900)
  t423 = extract<23:16>(v7900)
  t424 = extract<15:8>(v7900)
  t425 = extract<63:56>(v7908)
  t426 = extract<55:48>(v7908)
  t427 = extract<47:40>(v7908)
  t428 = extract<39:32>(v7908)
  t429 = extract<31:24>(v7908)
  t430 = extract<23:16>(v7908)
  t431 = extract<15:8>(v7908)
  t432 = extract<63:56>(v7940)
  t433 = extract<55:48>(v7940)
  t434 = extract<47:40>(v7940)
  t435 = extract<39:32>(v7940)
  t436 = extract<31:24>(v7940)
  t437 = extract<23:16>(v7940)
  t438 = extract<15:8>(v7940)
  t439 = extract<63:56>(v7938)
  t440 = extract<55:48>(v7938)
  t441 = extract<47:40>(v7938)
  t442 = extract<39:32>(v7938)
  t443 = extract<31:24>(v7938)
  t444 = extract<23:16>(v7938)
  t445 = extract<15:8>(v7938)
  t446 = extract<7:0>(v8086)
  t447 = (0x2 * extract<7:0>(v8086))
  t448 = (0x3 * extract<7:0>(v8086))
  t449 = (0x4 * extract<7:0>(v8086))
  t450 = (0x5 * extract<7:0>(v8086))
  t451 = (0x6 * extract<7:0>(v8086))
  t452 = (0x7 * extract<7:0>(v8086))
  t453 = (0x8 * extract<7:0>(v8086))
  t454 = (0x9 * extract<7:0>(v8086))
  t455 = (0xa * extract<7:0>(v8086))
  t456 = (0xb * extract<7:0>(v8086))
  t457 = (0xc * extract<7:0>(v8086))
  t458 = (0xd * extract<7:0>(v8086))
  t459 = (0xe * extract<7:0>(v8086))
  t460 = (0xf * extract<7:0>(v8086))
  t461 = (0x10 * extract<7:0>(v8086))
  t462 = (0x11 * extract<7:0>(v8086))
  t463 = (0x12 * extract<7:0>(v8086))
  t464 = (0x13 * extract<7:0>(v8086))
  t465 = (0x14 * extract<7:0>(v8086))
  t466 = (0x15 * extract<7:0>(v8086))
  t467 = (0x16 * extract<7:0>(v8086))
  t468 = (0x17 * extract<7:0>(v8086))
  t469 = (0x18 * extract<7:0>(v8086))
  t470 = (0x19 * extract<7:0>(v8086))
  t471 = (0x1a * extract<7:0>(v8086))
  t472 = (0x1b * extract<7:0>(v8086))
  t473 = (0x1c * extract<7:0>(v8086))
  t474 = (0x1d * extract<7:0>(v8086))
  t475 = (0x1e * extract<7:0>(v8086))
  t476 = (0x1f * extract<7:0>(v8086))
  t477 = (0x20 * extract<7:0>(v8086))
  t478 = (0x21 * extract<7:0>(v8086))
  t479 = (0x22 * extract<7:0>(v8086))
  t480 = (0x23 * extract<7:0>(v8086))
  t481 = (0x24 * extract<7:0>(v8086))
  t482 = (0x25 * extract<7:0>(v8086))
  t483 = (0x26 * extract<7:0>(v8086))
  t484 = (0x27 * extract<7:0>(v8086))
  t485 = (0x28 * extract<7:0>(v8086))
  t486 = (0x29 * extract<7:0>(v8086))
  t487 = (0x2a * extract<7:0>(v8086))
  t488 = (0x2b * extract<7:0>(v8086))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140227bef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e98694: mov rbp, rsp
    rbp = v2770;

    // 0x140e9869e: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140e986a6: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e986ae: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140e986e7: mov rax, rsi
    rax = v2838;

    // 0x140e986f5: mov rsi, rcx
    rsi = v2794;

    // 0x140e986ff: mov rcx, r10
    rcx = v2868;

    // 0x140e98719: add r8, rdx
    r8 = v2900;

    // 0x140e98748: mov r13, rdx
    r13 = v2974;

    // 0x140e9875b: mov rax, rdi
    rax = v2796;

    // 0x140e98770: mov rsi, r15
    rsi = v2792;

    // 0x140e98773: xor rsi, rdx
    rsi = t1;

    // 0x140e98776: imul rsi, rdx
    rsi = t2;

    // 0x140e9877a: mov rcx, rsi
    rcx = v3021;

    // 0x140e9877d: shr rcx, 0x3c
    rcx = t3;

    // 0x140e98781: mov rdi, rsi
    rdi = v3021;

    // 0x140e98784: shr rdi, 0x20
    rdi = t4;

    // 0x140e98788: shr rdi, cl
    rdi = t5;

    // 0x140e9878b: xor rdi, rsi
    rdi = t6;

    // 0x140e9878e: imul rdi, rdx
    rdi = t7;

    // 0x140e98792: mov r8, rdi
    r8 = v3057;

    // 0x140e9879f: mov rsi, r15
    rsi = v2792;

    // 0x140e987a2: xor rsi, rdx
    rsi = t8;

    // 0x140e987a5: imul rsi, rdx
    rsi = t9;

    // 0x140e987a9: mov rcx, rsi
    rcx = v3074;

    // 0x140e987ac: shr rcx, 0x3c
    rcx = t10;

    // 0x140e987b0: mov rdi, rsi
    rdi = v3074;

    // 0x140e987b3: shr rdi, 0x20
    rdi = t11;

    // 0x140e987b7: shr rdi, cl
    rdi = t12;

    // 0x140e987ba: xor rdi, rsi
    rdi = t13;

    // 0x140e987bd: imul rdi, rdx
    rdi = t14;

    // 0x140e987c1: xor rdi, r8
    rdi = t15;

    // 0x140e987c4: mov r9, r8
    r9 = v3061;

    // 0x140e987d1: xor rdx, rdi
    rdx = t16;

    // 0x140e987de: mov r8, r15
    r8 = v2792;

    // 0x140e987e1: xor r8, rdi
    r8 = t17;

    // 0x140e987e4: imul r8, rdi
    r8 = t18;

    // 0x140e987e8: mov rcx, r8
    rcx = v3143;

    // 0x140e987eb: shr rcx, 0x3c
    rcx = t19;

    // 0x140e987ef: mov rsi, r8
    rsi = v3143;

    // 0x140e987f2: shr rsi, 0x20
    rsi = t20;

    // 0x140e987f6: shr rsi, cl
    rsi = t21;

    // 0x140e987f9: xor rsi, r8
    rsi = t22;

    // 0x140e987fc: imul rsi, rdi
    rsi = t23;

    // 0x140e98800: xor rsi, r9
    rsi = t24;

    // 0x140e98803: mov rbx, r9
    rbx = v3121;

    // 0x140e98817: mov r8, r15
    r8 = v2792;

    // 0x140e9881a: xor r8, rdi
    r8 = t25;

    // 0x140e9881d: imul r8, rdi
    r8 = t26;

    // 0x140e98821: mov rcx, r8
    rcx = v3214;

    // 0x140e98824: shr rcx, 0x3c
    rcx = t27;

    // 0x140e98828: mov r9, r8
    r9 = v3214;

    // 0x140e9882b: shr r9, 0x20
    r9 = t28;

    // 0x140e9882f: shr r9, cl
    r9 = t29;

    // 0x140e9883c: xor rcx, rsi
    rcx = t30;

    // 0x140e9883f: or rcx, rdx
    rcx = t31;

    // 0x140e98842: xor r9, r8
    r9 = t32;

    // 0x140e98845: imul r9, rdi
    r9 = t33;

    // 0x140e98849: xor r9, rbx
    r9 = t34;

    // 0x140e98856: xor rdx, r9
    rdx = t35;

    // 0x140e98860: or rdx, rcx
    rdx = t36;

    // 0x140e98863: sete sil
    rsi = t37;

    // 0x140e98867: mov r14, rsi
    r14 = v3309;

    // 0x140e98874: mov rsi, r15
    rsi = v2792;

    // 0x140e98877: xor rsi, rdx
    rsi = t38;

    // 0x140e9887a: imul rsi, rdx
    rsi = t39;

    // 0x140e9887e: mov rcx, rsi
    rcx = v3324;

    // 0x140e98881: shr rcx, 0x3c
    rcx = t40;

    // 0x140e98885: mov rax, rsi
    rax = v3324;

    // 0x140e98888: shr rax, 0x20
    rax = t41;

    // 0x140e9888c: shr rax, cl
    rax = t42;

    // 0x140e9888f: xor rax, rsi
    rax = t43;

    // 0x140e98892: imul rax, rdx
    rax = t44;

    // 0x140e988a0: mov rsi, r15
    rsi = v2792;

    // 0x140e988a3: xor rsi, rdx
    rsi = t45;

    // 0x140e988a6: imul rsi, rdx
    rsi = t46;

    // 0x140e988aa: mov rcx, rsi
    rcx = v3375;

    // 0x140e988ad: shr rcx, 0x3c
    rcx = t47;

    // 0x140e988b1: mov rdi, rsi
    rdi = v3375;

    // 0x140e988b4: shr rdi, 0x20
    rdi = t48;

    // 0x140e988b8: shr rdi, cl
    rdi = t49;

    // 0x140e988bb: xor rdi, rsi
    rdi = t50;

    // 0x140e988be: imul rdi, rdx
    rdi = t51;

    // 0x140e988c2: xor rdi, rax
    rdi = t52;

    // 0x140e988cf: xor rdx, rdi
    rdx = t53;

    // 0x140e988dc: mov r8, r15
    r8 = v2792;

    // 0x140e988e6: xor r8, rdi
    r8 = t54;

    // 0x140e988e9: imul r8, rdi
    r8 = t55;

    // 0x140e988ed: mov rcx, r8
    rcx = v3453;

    // 0x140e988f0: shr rcx, 0x3c
    rcx = t56;

    // 0x140e988f4: mov rsi, r8
    rsi = v3453;

    // 0x140e988f7: shr rsi, 0x20
    rsi = t57;

    // 0x140e988fb: shr rsi, cl
    rsi = t58;

    // 0x140e988fe: xor rsi, r8
    rsi = t59;

    // 0x140e98901: imul rsi, rdi
    rsi = t60;

    // 0x140e98905: xor rsi, rax
    rsi = t61;

    // 0x140e98919: xor r15, rdi
    r15 = t62;

    // 0x140e9891c: imul r15, rdi
    r15 = t63;

    // 0x140e98920: mov rcx, r15
    rcx = v3520;

    // 0x140e98923: shr rcx, 0x3c
    rcx = t64;

    // 0x140e98927: mov r9, r15
    r9 = v3520;

    // 0x140e9892a: shr r9, 0x20
    r9 = t65;

    // 0x140e9892e: shr r9, cl
    r9 = t66;

    // 0x140e9893b: xor rcx, rsi
    rcx = t67;

    // 0x140e9893e: or rcx, rdx
    rcx = t68;

    // 0x140e98941: xor r9, r15
    r9 = t69;

    // 0x140e98944: imul r9, rdi
    r9 = t70;

    // 0x140e98948: xor r9, rax
    r9 = t71;

    // 0x140e98955: xor rdx, r9
    rdx = t72;

    // 0x140e98969: mov r15, qword ptr [rbp - 0x30]
    r15 = v2796;

    // 0x140e98970: or rdx, rcx
    rdx = t73;

    // 0x140e98978: sete cl
    rcx = t74;

    // 0x140e98991: mov rsi, rcx
    rsi = v3643;

    // 0x140e98994: or rsi, rdx
    rsi = v3672;

    // 0x140e989ab: or rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e989af: or rdx, r14
    rdx = v3725;

    // 0x140e989b2: or rdx, rsi
    rdx = v3732;

    // 0x140e989c6: imul rcx, rdx
    rcx = v3757;

    // 0x140e989d7: mov rdi, rdx
    rdi = v3765;

    // 0x140e989f7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2838;

    // 0x140e98a03: add rax, rcx
    rax = v3808;

    // 0x140e98a38: add rsi, rax
    rsi = v3837;

    // 0x140e98a45: mov r9, rsi
    r9 = v3875;

    // 0x140e98a48: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140e98a74: sub rax, rdx
    rax = v3928;

    // 0x140e98a87: add r9, rdx
    r9 = v3954;

    // 0x140e98a8e: add r9, rsi
    r9 = v3962;

    // 0x140e98a95: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140e98aa7: mov rcx, r13
    rcx = v3993;

    // 0x140e98aad: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e98ab5: and rax, rsi
    rax = t75;

    // 0x140e98abc: mov rcx, r13
    rcx = v3993;

    // 0x140e98ac6: shr rsi, 0x22
    rsi = t76;

    // 0x140e98ad4: add rsi, rax
    rsi = v4015;

    // 0x140e98ad7: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    r9 = t77;

    // 0x140e98aea: mov ebx, r9d
    rbx = t77;

    // 0x140e98aed: sub r9d, eax
    r9 = t77;

    // 0x140e98af0: mov rax, r8
    rax = v4066;

    // 0x140e98af3: shr rax, 0x1b
    rax = t78;

    // 0x140e98af7: mov rcx, rsi
    rcx = v4058;

    // 0x140e98b00: imul rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140e98b2a: and ebx, edi
    rbx = t79;

    // 0x140e98b2c: and r9d, edi
    r9 = t80;

    // 0x140e98b2f: mov r10, r8
    r10 = v4066;

    // 0x140e98b32: shr r10, 0x1c
    r10 = t81;

    // 0x140e98b36: mov r11, rsi
    r11 = v4058;

    // 0x140e98b43: add r11d, r10d
    r11 = t82;

    // 0x140e98b4a: seta dl
    rdx = t83;

    // 0x140e98b55: add r11d, edx
    r11 = t84;

    // 0x140e98b58: mov ebx, r11d
    rbx = t84;

    // 0x140e98b5b: and ebx, edi
    rbx = t85;

    // 0x140e98b5d: sub r11d, ecx
    r11 = t84;

    // 0x140e98b60: sub r11d, eax
    r11 = t84;

    // 0x140e98b63: and edi, r11d
    rdi = t86;

    // 0x140e98b66: shl r11, 0x1c
    r11 = t87;

    // 0x140e98b6a: or r9, r11
    r9 = t88;

    // 0x140e98b6d: mov r11, rsi
    r11 = v4058;

    // 0x140e98b86: shr r8, 0x38
    r8 = t89;

    // 0x140e98b91: seta r14b
    r14 = t90;

    // 0x140e98b95: add r10d, edx
    r10 = t91;

    // 0x140e98b9f: sete r10b
    r10 = t92;

    // 0x140e98ba3: and dl, r10b
    rdx = t93;

    // 0x140e98ba6: or dl, r14b
    rdx = t94;

    // 0x140e98bab: seta bl
    rbx = t95;

    // 0x140e98bc5: add r8b, r11b
    r8 = v4356;

    // 0x140e98bc8: add r8b, dl
    r8 = t96;

    // 0x140e98bd5: and rcx, r9
    rcx = t97;

    // 0x140e98bd8: add r8b, al
    r8 = t96;

    // 0x140e98bdb: movzx eax, r8b
    rax = t98;

    // 0x140e98bdf: shl rax, 0x38
    rax = t99;

    // 0x140e98be3: or rcx, rax
    rcx = t100;

    // 0x140e98be6: mov rdx, rcx
    rdx = v4517;

    // 0x140e98bf5: mov r9, r13
    r9 = v3993;

    // 0x140e98bfb: mov rdi, r13
    rdi = v3993;

    // 0x140e98bfe: mov rbx, r13
    rbx = v3993;

    // 0x140e98c13: mov rsi, rax
    rsi = v4577;

    // 0x140e98c21: mov rcx, r8
    rcx = v4590;

    // 0x140e98c33: add rcx, r10
    rcx = v4603;

    // 0x140e98c36: mov r10, rcx
    r10 = v4618;

    // 0x140e98c39: add rcx, rsi
    rcx = v4583;

    // 0x140e98c3c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4140;

    // 0x140e98c55: add rdx, r14
    rdx = t101;

    // 0x140e98cb3: mov rcx, rsi
    rcx = v4699;

    // 0x140e98cba: mov r11, rbx
    r11 = v4550;

    // 0x140e98d91: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140e98d95: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x140e98d9c: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x140e98da7: mov r15, qword ptr [rsi + 0x30]
    r15 = v2050;

    // 0x140e98daf: mov r8, qword ptr [rsi + 0x50]
    r8 = v2054;

    // 0x140e98dba: mov r8, qword ptr [rsi + 0xe8]
    r8 = v2051;

    // 0x140e98dc8: mov r8, qword ptr [rsi + 0x100]
    r8 = v2055;

    // 0x140e98dd6: mov r8, qword ptr [rsi + 0x150]
    r8 = v2403;

    // 0x140e98ddd: mov r9, qword ptr [rsi + 0x170]
    r9 = v2049;

    // 0x140e98df5: mov r9, qword ptr [rbp - 0x58]
    r9 = v2908;

    // 0x140e98e11: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3816;

    // 0x140e98e40: mov rdx, rcx
    rdx = v5354;

    // 0x140e98e47: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4675;

    // 0x140e98e4b: sub r14, rcx
    r14 = v4659;

    // 0x140e98e4e: add rcx, qword ptr [rbp - 0x10]
    rcx = v4638;

    // 0x140e98e52: mov rsi, rcx
    rsi = v5384;

    // 0x140e98e65: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3008;

    // 0x140e98e6d: add rcx, r14
    rcx = v5396;

    // 0x140e98e7a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3974;

    // 0x140e98e8b: mov rdi, rax
    rdi = v5208;

    // 0x140e98e9c: mov r9, rdi
    r9 = v5476;

    // 0x140e98ecb: or rax, rcx
    rax = v5533;

    // 0x140e98ece: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2944;

    // 0x140e98ed2: or rdx, rsi
    rdx = v5556;

    // 0x140e98edf: imul rcx, rdx
    rcx = v5567;

    // 0x140e98ee3: mov rdx, rcx
    rdx = v5575;

    // 0x140e98ee6: mov r14, qword ptr [rbp - 0x30]
    r14 = v2796;

    // 0x140e98f00: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3993;

    // 0x140e98f04: mov rax, rsi
    rax = v5606;

    // 0x140e98f07: xor rax, rdx
    rax = v5604;

    // 0x140e98f0e: mov rcx, rax
    rcx = v5617;

    // 0x140e98f15: mov rdi, rax
    rdi = v5617;

    // 0x140e98f22: mov r10, rdi
    r10 = v5646;

    // 0x140e98f2f: mov r9, rsi
    r9 = v5606;

    // 0x140e98f32: xor r9, rdi
    r9 = v5655;

    // 0x140e98f39: mov rcx, r9
    rcx = v5666;

    // 0x140e98f40: mov rax, r9
    rax = v5666;

    // 0x140e98f5f: mov rdi, rsi
    rdi = v5606;

    // 0x140e98f62: xor rdi, rdx
    rdi = v5710;

    // 0x140e98f69: mov rcx, rdi
    rcx = v5721;

    // 0x140e98f70: mov r9, rdi
    r9 = v5721;

    // 0x140e98f9b: mov r9, rsi
    r9 = v5606;

    // 0x140e98f9e: xor r9, rdx
    r9 = v5777;

    // 0x140e98fa5: mov rcx, r9
    rcx = v5788;

    // 0x140e98fac: mov r11, r9
    r11 = v5788;

    // 0x140e98ff3: mov r9, rsi
    r9 = v5606;

    // 0x140e98ff6: xor r9, rdi
    r9 = v5888;

    // 0x140e98ffd: mov rcx, r9
    rcx = v5899;

    // 0x140e99004: mov rbx, r9
    rbx = v5899;

    // 0x140e9902f: mov rsi, rax
    rsi = v5960;

    // 0x140e99040: mov rdi, r8
    rdi = v5249;

    // 0x140e99043: xor rdi, rdx
    rdi = t102;

    // 0x140e99046: imul rdi, rdx
    rdi = t103;

    // 0x140e9904a: mov rcx, rdi
    rcx = v5991;

    // 0x140e9904d: shr rcx, 0x3c
    rcx = t104;

    // 0x140e99051: mov rax, rdi
    rax = v5991;

    // 0x140e99054: shr rax, 0x20
    rax = t105;

    // 0x140e99058: shr rax, cl
    rax = t106;

    // 0x140e9905b: xor rax, rdi
    rax = t107;

    // 0x140e99068: mov rbx, r8
    rbx = v5249;

    // 0x140e9906b: xor rbx, r9
    rbx = t108;

    // 0x140e9906e: imul rbx, r9
    rbx = t109;

    // 0x140e99072: mov rcx, rbx
    rcx = v6038;

    // 0x140e99075: shr rcx, 0x3c
    rcx = t110;

    // 0x140e99079: mov rdi, rbx
    rdi = v6038;

    // 0x140e9907c: shr rdi, 0x20
    rdi = t111;

    // 0x140e99080: shr rdi, cl
    rdi = t112;

    // 0x140e99083: imul rax, rdx
    rax = t113;

    // 0x140e99087: xor rdi, rbx
    rdi = t114;

    // 0x140e9908a: imul rdi, r9
    rdi = t115;

    // 0x140e9908e: xor rdi, rax
    rdi = t116;

    // 0x140e9909b: mov r9, r8
    r9 = v5249;

    // 0x140e9909e: xor r9, rdx
    r9 = t117;

    // 0x140e990a1: imul r9, rdx
    r9 = t118;

    // 0x140e990a5: mov rcx, r9
    rcx = v6100;

    // 0x140e990a8: shr rcx, 0x3c
    rcx = t119;

    // 0x140e990ac: mov rbx, r9
    rbx = v6100;

    // 0x140e990af: shr rbx, 0x20
    rbx = t120;

    // 0x140e990b3: shr rbx, cl
    rbx = t121;

    // 0x140e990c0: xor rcx, rdi
    rcx = t122;

    // 0x140e990c3: xor rbx, r9
    rbx = t123;

    // 0x140e990c6: imul rbx, rdx
    rbx = t124;

    // 0x140e990ca: xor rbx, rax
    rbx = t125;

    // 0x140e990d7: xor rdx, rbx
    rdx = t126;

    // 0x140e990de: mov r10, qword ptr [rbp - 0x18]
    r10 = v2838;

    // 0x140e990e5: mov rsi, r14
    rsi = v5581;

    // 0x140e990f5: sub rdi, r11
    rdi = v6182;

    // 0x140e99100: mov r12, r9
    r12 = v6192;

    // 0x140e99107: or rdx, rcx
    rdx = t127;

    // 0x140e9910a: sete dl
    rdx = t128;

    // 0x140e99117: mov rbx, r8
    rbx = v5249;

    // 0x140e9911a: xor rbx, r9
    rbx = t129;

    // 0x140e9911d: imul rbx, r9
    rbx = t130;

    // 0x140e99121: mov rcx, rbx
    rcx = v6231;

    // 0x140e99124: shr rcx, 0x3c
    rcx = t131;

    // 0x140e99128: mov r14, rbx
    r14 = v6231;

    // 0x140e9912b: shr r14, 0x20
    r14 = t132;

    // 0x140e9912f: shr r14, cl
    r14 = t133;

    // 0x140e99132: and dl, r10b
    rdx = t134;

    // 0x140e99135: xor r14, rbx
    r14 = t135;

    // 0x140e99138: imul r14, r9
    r14 = t136;

    // 0x140e9913c: xor r14, rax
    r14 = t137;

    // 0x140e99152: sete r9b
    r9 = t138;

    // 0x140e9915c: mov rdx, r9
    rdx = v6301;

    // 0x140e9915f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2976;

    // 0x140e9916a: sub r15, r8
    r15 = t139;

    // 0x140e9916d: mov r9, r12
    r9 = v6198;

    // 0x140e99170: or r9, r13
    r9 = v6319;

    // 0x140e99173: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3603;

    // 0x140e9917a: or r9, rbx
    r9 = v6338;

    // 0x140e9917d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3687;

    // 0x140e99184: or r9, rsi
    r9 = v6347;

    // 0x140e99187: mov r12, rdx
    r12 = v6308;

    // 0x140e99191: or r9, rdx
    r9 = v6308;

    // 0x140e99198: add r15, r8
    r15 = v5249;

    // 0x140e991a9: xor r8, r15
    r8 = t140;

    // 0x140e991ac: imul r8, r15
    r8 = t141;

    // 0x140e991b0: mov rcx, r8
    rcx = v6408;

    // 0x140e991b3: shr rcx, 0x3c
    rcx = t142;

    // 0x140e991b7: mov rdx, r8
    rdx = v6408;

    // 0x140e991ba: shr rdx, 0x20
    rdx = t143;

    // 0x140e991be: shr rdx, cl
    rdx = t144;

    // 0x140e991c1: xor rdx, r8
    rdx = t145;

    // 0x140e991c4: imul rdx, r15
    rdx = t146;

    // 0x140e991c8: xor rdx, rax
    rdx = t147;

    // 0x140e991cf: add rdi, r11
    rdi = v6165;

    // 0x140e991d2: mov rax, rdx
    rax = v6448;

    // 0x140e991d5: sub rax, rdi
    rax = v6474;

    // 0x140e991e2: add r14, rax
    r14 = t148;

    // 0x140e991ef: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2792;

    // 0x140e991f6: mov r15, r10
    r15 = v6496;

    // 0x140e991f9: xor r15, rax
    r15 = t149;

    // 0x140e991fc: imul r15, rax
    r15 = t150;

    // 0x140e99200: mov rcx, r15
    rcx = v6507;

    // 0x140e99203: shr rcx, 0x3c
    rcx = t151;

    // 0x140e99207: mov r11, r15
    r11 = v6507;

    // 0x140e9920a: shr r11, 0x20
    r11 = t152;

    // 0x140e9920e: shr r11, cl
    r11 = t153;

    // 0x140e99215: add r14, rdi
    r14 = v6466;

    // 0x140e99218: xor r11, r15
    r11 = t154;

    // 0x140e9921b: imul r11, rax
    r11 = t155;

    // 0x140e9921f: xor r11, qword ptr [rbp - 0x108]
    r11 = t156;

    // 0x140e99230: sub rdi, r14
    rdi = v6566;

    // 0x140e9923b: mov r15, r11
    r15 = v6559;

    // 0x140e9923e: sub r15, r14
    r15 = v6591;

    // 0x140e99241: sub r15, rdi
    r15 = v6593;

    // 0x140e9924e: mov rax, r10
    rax = v6496;

    // 0x140e99251: xor rax, r12
    rax = t157;

    // 0x140e99254: imul rax, r12
    rax = t158;

    // 0x140e99258: mov rcx, rax
    rcx = v6620;

    // 0x140e9925b: shr rcx, 0x3c
    rcx = t159;

    // 0x140e9925f: mov r8, rax
    r8 = v6620;

    // 0x140e99262: shr r8, 0x20
    r8 = t160;

    // 0x140e99266: shr r8, cl
    r8 = t161;

    // 0x140e99273: add rcx, r15
    rcx = t162;

    // 0x140e99276: xor r8, rax
    r8 = t163;

    // 0x140e99279: imul r8, r12
    r8 = t164;

    // 0x140e9927d: xor r8, qword ptr [rbp - 0xf8]
    r8 = t165;

    // 0x140e9928c: add rax, r14
    rax = v6540;

    // 0x140e9928f: mov r15, r8
    r15 = v6670;

    // 0x140e99292: sub r15, r14
    r15 = v6691;

    // 0x140e99295: sub r15, rdi
    r15 = v6693;

    // 0x140e99298: sub r15, rcx
    r15 = v6701;

    // 0x140e992a5: sub rcx, rax
    rcx = v6717;

    // 0x140e992ad: sub r15, rcx
    r15 = v6709;

    // 0x140e992ba: add r14, r15
    r14 = t166;

    // 0x140e992bd: add rax, qword ptr [rbp - 0x28]
    rax = v5180;

    // 0x140e992c1: add rax, rcx
    rax = v6749;

    // 0x140e992d9: add rdx, r14
    rdx = v6767;

    // 0x140e992e0: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x140e992ec: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5268;

    // 0x140e992f3: mov rax, r15
    rax = v6817;

    // 0x140e992f9: mov r14, qword ptr [rbp - 0x88]
    r14 = v5236;

    // 0x140e99300: sub r14, rax
    r14 = v6828;

    // 0x140e99308: add r14, rax
    r14 = v6821;

    // 0x140e9930b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5193;

    // 0x140e99312: sub rcx, r14
    rcx = v6850;

    // 0x140e99315: mov rax, rbx
    rax = v6338;

    // 0x140e99318: or rax, r13
    rax = v6319;

    // 0x140e9931b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6308;

    // 0x140e99322: or rax, rdi
    rax = v6869;

    // 0x140e99329: mov r13, rax
    r13 = v6871;

    // 0x140e9932c: sub r10, r14
    r10 = v6496;

    // 0x140e9932f: add r14, rcx
    r14 = v6878;

    // 0x140e99332: sub r10, rcx
    r10 = v6884;

    // 0x140e99339: add r10, r14
    r10 = v6892;

    // 0x140e9933c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x140e99347: mov rax, qword ptr [rbp - 0x40]
    rax = v6380;

    // 0x140e9934f: mov rsi, r15
    rsi = v6817;

    // 0x140e99352: mov rax, r15
    rax = v6817;

    // 0x140e99355: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5210;

    // 0x140e9935c: or rax, r10
    rax = v6961;

    // 0x140e9935f: lea r14, [r15 + r10]
    r14 = v6961;

    // 0x140e99363: mov r15, r14
    r15 = v6970;

    // 0x140e99373: mov r12, rsi
    r12 = v6957;

    // 0x140e99379: and r15, rcx
    r15 = t167;

    // 0x140e9937c: shr r10, 0x29
    r10 = t168;

    // 0x140e99386: or eax, r10d
    rax = t169;

    // 0x140e9938c: adc esi, r10d
    rsi = t170;

    // 0x140e99395: sbb esi, eax
    rsi = t171;

    // 0x140e99397: shl rsi, 0x29
    rsi = t172;

    // 0x140e9939b: or rsi, r14
    rsi = v7065;

    // 0x140e9939e: mov rax, qword ptr [rbp - 0xd0]
    rax = v5223;

    // 0x140e993a5: sub rax, rsi
    rax = t173;

    // 0x140e993ac: add rax, rsi
    rax = v7072;

    // 0x140e993b6: mov rax, qword ptr [rbp - 0x100]
    rax = v3705;

    // 0x140e993c6: or rax, rdi
    rax = v7123;

    // 0x140e993d3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3993;

    // 0x140e993e9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4517;

    // 0x140e993f0: sub rsi, r10
    rsi = t174;

    // 0x140e993f3: imul rsi, rax
    rsi = v7153;

    // 0x140e993f7: add rsi, r10
    rsi = t175;

    // 0x140e993fa: sub rcx, rsi
    rcx = t176;

    // 0x140e993fd: mov r9, qword ptr [rbp - 0x38]
    r9 = v6319;

    // 0x140e99405: sub rdx, rsi
    rdx = t176;

    // 0x140e99408: add rsi, rcx
    rsi = v7165;

    // 0x140e9940b: sub rdx, rcx
    rdx = v7187;

    // 0x140e9940e: mov r15, qword ptr [rbp - 0x90]
    r15 = v3603;

    // 0x140e99423: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5354;

    // 0x140e9942b: sub rcx, rsi
    rcx = t177;

    // 0x140e9942e: sub rax, rsi
    rax = t178;

    // 0x140e99431: add rsi, rdx
    rsi = v7195;

    // 0x140e99434: sub rcx, rdx
    rcx = v7225;

    // 0x140e99437: sub rax, rdx
    rax = v7233;

    // 0x140e9943f: add rsi, rcx
    rsi = v7241;

    // 0x140e99442: sub rax, rcx
    rax = v7257;

    // 0x140e99445: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3643;

    // 0x140e99450: add rax, rsi
    rax = v7269;

    // 0x140e99464: imul rax, qword ptr [rbp - 0x110]
    rax = v7310;

    // 0x140e99479: imul rcx, qword ptr [rbp - 0x88]
    rcx = v5236;

    // 0x140e99488: mov rax, qword ptr [rbp - 0xf0]
    rax = v4123;

    // 0x140e994a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2796;

    // 0x140e994a7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5287;

    // 0x140e994ab: sub rax, rsi
    rax = v7358;

    // 0x140e994bb: mov r10, qword ptr [rbp - 0x10]
    r10 = v6192;

    // 0x140e994c3: add rcx, rsi
    rcx = v7365;

    // 0x140e994c6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5251;

    // 0x140e994cd: sub rsi, rcx
    rsi = v7399;

    // 0x140e994e1: sub rax, rcx
    rax = v7415;

    // 0x140e994e4: add rcx, rsi
    rcx = v7409;

    // 0x140e994e7: sub rax, rsi
    rax = v7422;

    // 0x140e994ff: add rdx, rcx
    rdx = v7430;

    // 0x140e99509: mov rax, qword ptr [rbp - 0x20]
    rax = v5844;

    // 0x140e9950d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6448;

    // 0x140e99511: sub rdx, rax
    rdx = t179;

    // 0x140e9951e: add rcx, rdx
    rcx = t180;

    // 0x140e99525: add rcx, rax
    rcx = v7479;

    // 0x140e99539: sub r11, rcx
    r11 = t181;

    // 0x140e9953c: sub r11, rax
    r11 = v7527;

    // 0x140e99549: add rdx, r11
    rdx = t182;

    // 0x140e99550: sub r8, rcx
    r8 = t183;

    // 0x140e99553: sub r8, rax
    r8 = v7557;

    // 0x140e99556: sub r8, rdx
    r8 = v7565;

    // 0x140e99563: add rsi, r8
    rsi = t184;

    // 0x140e9956a: add rcx, rax
    rcx = v7591;

    // 0x140e9956d: add rcx, rdx
    rcx = v7599;

    // 0x140e99581: add rax, rsi
    rax = v7617;

    // 0x140e99595: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5960;

    // 0x140e995b5: add rcx, rdx
    rcx = v7662;

    // 0x140e995bc: sub rdx, rcx
    rdx = v7658;

    // 0x140e995c9: add rsi, rdx
    rsi = v7684;

    // 0x140e995d0: sub rdx, rsi
    rdx = v7676;

    // 0x140e995dd: add r8, rdx
    r8 = v7706;

    // 0x140e995e4: sub rdx, r8
    rdx = v7698;

    // 0x140e995f1: add rdi, rdx
    rdi = v7728;

    // 0x140e995f8: sub rdx, rdi
    rdx = v7720;

    // 0x140e99605: add r9, rdx
    r9 = v7750;

    // 0x140e9960d: sub rdx, r9
    rdx = v7742;

    // 0x140e9961a: add r11, rdx
    r11 = v7772;

    // 0x140e99621: add rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140e99625: add rax, rcx
    rax = v7786;

    // 0x140e99628: add rax, rsi
    rax = v7794;

    // 0x140e9962b: add rax, r8
    rax = v7802;

    // 0x140e9962e: add rax, rdi
    rax = v7810;

    // 0x140e99631: add rax, r9
    rax = v7818;

    // 0x140e99634: add rax, r11
    rax = v7826;

    // 0x140e99648: mov r12, rbx
    r12 = v6920;

    // 0x140e99652: pop rbp
    rbp = v2057;

    // 0x14043cc00: mov rsp, r12
    rsp = v7860;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6912;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6944;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v7093;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7291;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7326;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7341;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7460;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7894;

    // 0x14014ff7b: mov rax, rcx
    rax = v7888;

    // 0x14014ff88: mov r10, rsi
    r10 = v8022;

    // 0x14014ff8b: imul r10, r8
    r10 = t185;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8030;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t186;

    // 0x14014ff96: mov rcx, r10
    rcx = v8030;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t187;

    // 0x14014ff9d: shr rbx, cl
    rbx = t188;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7944;

    // 0x14014ffa3: xor rbx, r10
    rbx = t189;

    // 0x14014ffa6: imul rbx, r8
    rbx = t190;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t191;

    // 0x14014ffb1: or rax, r9
    rax = v7918;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t192;

    // 0x14014ffc9: neg rcx
    rcx = t193;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t194;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t195;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t196;

    // 0x14014fff8: imul rdx, rbx
    rdx = t197;

    // 0x140150003: sub r9, rdx
    r9 = t198;

    // 0x140150006: mov rdx, rax
    rdx = v8086;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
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
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x140462257: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140227c00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140227c11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e98693: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e986cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad3d08dbc31e1ba1;

    // 0x140e986d0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140e986e0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xad3d08dbc31e1ba2;

    // 0x140e986ea: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140e986f8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140e9871c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2908;

    // 0x140e9872c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7a777f9bf411f5c1;

    // 0x140e98732: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2944;

    // 0x140e98742: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7a777f9bf411f5c2;

    // 0x140e98758: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6df980226ae2b0d2;

    // 0x140e9875e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x51;
    *(uint8_t*)0x7fff001fee06 = 0x72;
    *(uint8_t*)0x7fff001fee05 = 0x92;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x43;
    *(uint8_t*)0x7fff001fee02 = 0xca;
    *(uint8_t*)0x7fff001fee01 = 0x17;
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140e98806: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t283;
    *(uint8_t*)0x7fff001fed2e = t284;
    *(uint8_t*)0x7fff001fed2d = t285;
    *(uint8_t*)0x7fff001fed2c = t286;
    *(uint8_t*)0x7fff001fed2b = t287;
    *(uint8_t*)0x7fff001fed2a = t288;
    *(uint8_t*)0x7fff001fed29 = t289;
    *(uint64_t*)0x7fff001fed28 = v3121;

    // 0x140e988df: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t290;
    *(uint8_t*)0x7fff001fed4e = t291;
    *(uint8_t*)0x7fff001fed4d = t292;
    *(uint8_t*)0x7fff001fed4c = t293;
    *(uint8_t*)0x7fff001fed4b = t294;
    *(uint8_t*)0x7fff001fed4a = t295;
    *(uint8_t*)0x7fff001fed49 = t296;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140e98908: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t297;
    *(uint8_t*)0x7fff001fed3e = t298;
    *(uint8_t*)0x7fff001fed3d = t299;
    *(uint8_t*)0x7fff001fed3c = t300;
    *(uint8_t*)0x7fff001fed3b = t301;
    *(uint8_t*)0x7fff001fed3a = t302;
    *(uint8_t*)0x7fff001fed39 = t303;
    *(uint64_t*)0x7fff001fed38 = v3360;

    // 0x140e98958: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2976;

    // 0x140e9895f: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3603;

    // 0x140e9897e: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3008;

    // 0x140e98982: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3643;

    // 0x140e9898d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3672;

    // 0x140e98997: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3687;

    // 0x140e989a1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3705;

    // 0x140e989b5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3739;

    // 0x140e98a06: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3816;

    // 0x140e98a91: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3974;

    // 0x140e98ae6: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t304;

    // 0x140e98b09: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t305;
    *(uint8_t*)0x7fff001fed46 = t306;
    *(uint8_t*)0x7fff001fed45 = t307;
    *(uint8_t*)0x7fff001fed44 = t308;
    *(uint8_t*)0x7fff001fed43 = t309;
    *(uint8_t*)0x7fff001fed42 = t310;
    *(uint8_t*)0x7fff001fed41 = t311;
    *(uint64_t*)0x7fff001fed40 = v4123;

    // 0x140e98b1d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4140;

    // 0x140e98b2a: and ebx, edi
    *(bytes<0>*)<sym> = t312;

    // 0x140e98b2c: and r9d, edi
    *(bytes<0>*)<sym> = t312;

    // 0x140e98b43: add r11d, r10d
    *(bytes<0>*)<sym> = t313;

    // 0x140e98b48: cmp eax, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x140e98b4f: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98b55: add r11d, edx
    *(bytes<0>*)<sym> = t315;

    // 0x140e98b5b: and ebx, edi
    *(bytes<0>*)<sym> = t316;

    // 0x140e98b63: and edi, r11d
    *(bytes<0>*)<sym> = t317;

    // 0x140e98b74: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140e98b8e: cmp r14d, ebx
    *(bytes<0>*)<sym> = t318;

    // 0x140e98b95: add r10d, edx
    *(bytes<0>*)<sym> = t319;

    // 0x140e98b98: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t320;

    // 0x140e98ba9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bb2: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98bdb: movzx eax, r8b
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x140e98be9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t323;
    *(uint8_t*)0x7fff001fed56 = t324;
    *(uint8_t*)0x7fff001fed55 = t325;
    *(uint8_t*)0x7fff001fed54 = t326;
    *(uint8_t*)0x7fff001fed53 = t327;
    *(uint8_t*)0x7fff001fed52 = t328;
    *(uint8_t*)0x7fff001fed51 = t329;
    *(uint64_t*)0x7fff001fed50 = v4517;

    // 0x140e98c01: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3993;

    // 0x140e98c2f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x140e98c44: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4638;

    // 0x140e98c5d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4675;

    // 0x140e98ca2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98cac: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98ce0: cmp qword ptr [rbp - 0x28], r10
    *(bytes<0>*)<sym> = v4603;

    // 0x140e98d08: cmp rsi, r10
    *(bytes<0>*)<sym> = v4699;

    // 0x140e98d68: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d70: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d80: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d8e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e98d98: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x96;
    *(uint8_t*)0x7fff001fee0e = 0x19;
    *(uint8_t*)0x7fff001fee0d = 0xe7;
    *(uint8_t*)0x7fff001fee0c = 0xf4;
    *(uint8_t*)0x7fff001fee0b = 0x2b;
    *(uint8_t*)0x7fff001fee0a = 0x43;
    *(uint8_t*)0x7fff001fee09 = 0x24;
    *(uint64_t*)0x7fff001fee08 = v5180;

    // 0x140e98da0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t330;
    *(uint8_t*)0x7fff001fed76 = t331;
    *(uint8_t*)0x7fff001fed75 = t332;
    *(uint8_t*)0x7fff001fed74 = t333;
    *(uint8_t*)0x7fff001fed73 = t334;
    *(uint8_t*)0x7fff001fed72 = t335;
    *(uint8_t*)0x7fff001fed71 = t336;
    *(uint64_t*)0x7fff001fed70 = v5193;

    // 0x140e98db3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t337;
    *(uint8_t*)0x7fff001fed6e = t338;
    *(uint8_t*)0x7fff001fed6d = t339;
    *(uint8_t*)0x7fff001fed6c = t340;
    *(uint8_t*)0x7fff001fed6b = t341;
    *(uint8_t*)0x7fff001fed6a = t342;
    *(uint8_t*)0x7fff001fed69 = t343;
    *(uint64_t*)0x7fff001fed68 = v5210;

    // 0x140e98dc1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t344;
    *(uint8_t*)0x7fff001fed66 = t345;
    *(uint8_t*)0x7fff001fed65 = t346;
    *(uint8_t*)0x7fff001fed64 = t347;
    *(uint8_t*)0x7fff001fed63 = t348;
    *(uint8_t*)0x7fff001fed62 = t349;
    *(uint8_t*)0x7fff001fed61 = t350;
    *(uint64_t*)0x7fff001fed60 = v5223;

    // 0x140e98dcf: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t351;
    *(uint8_t*)0x7fff001fedae = t352;
    *(uint8_t*)0x7fff001fedad = t353;
    *(uint8_t*)0x7fff001fedac = t354;
    *(uint8_t*)0x7fff001fedab = t355;
    *(uint8_t*)0x7fff001fedaa = t356;
    *(uint8_t*)0x7fff001feda9 = t357;
    *(uint64_t*)0x7fff001feda8 = v5236;

    // 0x140e98de4: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t358;
    *(uint8_t*)0x7fff001fed5e = t359;
    *(uint8_t*)0x7fff001fed5d = t360;
    *(uint8_t*)0x7fff001fed5c = t361;
    *(uint8_t*)0x7fff001fed5b = t362;
    *(uint8_t*)0x7fff001fed5a = t363;
    *(uint8_t*)0x7fff001fed59 = t364;
    *(uint64_t*)0x7fff001fed58 = v5251;

    // 0x140e98dfd: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5268;

    // 0x140e98e19: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5287;

    // 0x140e98e43: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x88;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x3e;
    *(uint8_t*)0x7fff001fede3 = 0xae;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v5354;

    // 0x140e98e7e: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5418;

    // 0x140e98e94: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140e98eaa: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x140e98ef3: mov byte ptr [rdx + rax], cl
    *(uint8_t*)0x7fff001fed88 = 0x2;

    // 0x140e98fd0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x76;
    *(uint8_t*)0x7fff001fee16 = 0xab;
    *(uint8_t*)0x7fff001fee15 = 0x2d;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0x11;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x16;
    *(uint64_t*)0x7fff001fee10 = v5844;

    // 0x140e99022: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xce4e50972742b2e6;

    // 0x140e99032: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5960;

    // 0x140e99103: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6192;

    // 0x140e99149: cmp r14, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x140e9918a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6308;

    // 0x140e9919b: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v6380;

    // 0x140e991cb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v6448;

    // 0x140e99237: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6319;

    // 0x140e992dc: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xcb;
    *(uint8_t*)0x7fff001fee1e = 0x3a;
    *(uint8_t*)0x7fff001fee1d = 0x43;
    *(uint8_t*)0x7fff001fee1c = 0xa2;
    *(uint8_t*)0x7fff001fee1b = 0x9d;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0x6f;
    *(uint64_t*)0x7fff001fee18 = v6779;

    // 0x140e99340: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = 0xcb;
    *(uint8_t*)0x7fff001fee46 = 0x3a;
    *(uint8_t*)0x7fff001fee45 = 0x43;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0x4e;
    *(uint8_t*)0x7fff001fee41 = 0x6f;
    *(uint64_t*)0x7fff001fee40 = v6779;

    // 0x140e99343: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6912;

    // 0x140e9934b: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t380;
    *(uint8_t*)0x7fff001fee76 = t381;
    *(uint8_t*)0x7fff001fee75 = t382;
    *(uint8_t*)0x7fff001fee74 = t383;
    *(uint8_t*)0x7fff001fee73 = t384;
    *(uint8_t*)0x7fff001fee72 = t385;
    *(uint8_t*)0x7fff001fee71 = t386;
    *(uint64_t*)0x7fff001fee70 = v6944;

    // 0x140e99386: or eax, r10d
    *(bytes<0>*)<sym> = t387;

    // 0x140e99389: cmp r15, r12
    *(bytes<0>*)<sym> = v6993;

    // 0x140e9938c: adc esi, r10d
    *(bytes<0>*)<sym> = t388;

    // 0x140e99392: cmp r15, r14
    *(bytes<0>*)<sym> = v6993;

    // 0x140e99395: sbb esi, eax
    *(bytes<0>*)<sym> = t389;

    // 0x140e993af: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v7093;

    // 0x140e99453: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t397;
    *(uint8_t*)0x7fff001fef36 = t398;
    *(uint8_t*)0x7fff001fef35 = t399;
    *(uint8_t*)0x7fff001fef34 = t400;
    *(uint8_t*)0x7fff001fef33 = t401;
    *(uint8_t*)0x7fff001fef32 = t402;
    *(uint8_t*)0x7fff001fef31 = t403;
    *(uint64_t*)0x7fff001fef30 = v7291;

    // 0x140e99481: mov qword ptr [rbx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
    *(uint64_t*)0x7fff001fef40 = v7326;

    // 0x140e9948f: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
    *(uint64_t*)0x7fff001fef98 = v7341;

    // 0x140e99502: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7460;

    // 0x140e99584: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7629;

    // 0x14043cc03: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x14043cc08;

    // 0x14043cc10: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x14043cc14;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t418;
    *(uint8_t*)0x7fff001feff6 = t419;
    *(uint8_t*)0x7fff001feff5 = t420;
    *(uint8_t*)0x7fff001feff4 = t421;
    *(uint8_t*)0x7fff001feff3 = t422;
    *(uint8_t*)0x7fff001feff2 = t423;
    *(uint8_t*)0x7fff001feff1 = t424;
    *(uint64_t*)0x7fff001feff0 = v7900;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint8_t*)0x7fff001fefeb = t429;
    *(uint8_t*)0x7fff001fefea = t430;
    *(uint8_t*)0x7fff001fefe9 = t431;
    *(uint64_t*)0x7fff001fefe8 = v7908;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t432;
    *(uint8_t*)0x7fff001fefe6 = t433;
    *(uint8_t*)0x7fff001fefe5 = t434;
    *(uint8_t*)0x7fff001fefe4 = t435;
    *(uint8_t*)0x7fff001fefe3 = t436;
    *(uint8_t*)0x7fff001fefe2 = t437;
    *(uint8_t*)0x7fff001fefe1 = t438;
    *(uint64_t*)0x7fff001fefe0 = v7940;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t439;
    *(uint8_t*)0x7fff001fefde = t440;
    *(uint8_t*)0x7fff001fefdd = t441;
    *(uint8_t*)0x7fff001fefdc = t442;
    *(uint8_t*)0x7fff001fefdb = t443;
    *(uint8_t*)0x7fff001fefda = t444;
    *(uint8_t*)0x7fff001fefd9 = t445;
    *(uint64_t*)0x7fff001fefd8 = v7938;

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
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;
```
